"""
Load one run of the Biohub CryoET Data Portal as a Dataset.

The portal (https://cryoetdataportal.czscience.com) publishes cryo-electron tomography as
datasets of runs. A run is one imaged location: at most one tilt series so far, its alignments,
the tomograms reconstructed from it and the annotations made on them. This loader reads the
metadata from the portal's public GraphQL API, which needs no login, and downloads no images.

This module asks the portal for the records, ``cryoet_portal_convert`` converts them, and
``cryoet_portal_fields`` reads the map that says which fields to ask for and what they become.

Example:
    >>> CryoETPortalLoader.parse_id("RN-241")
    (241, None)
    >>> CryoETPortalLoader.parse_id("DS-10000/TS_026")
    (10000, 'TS_026')
"""

from __future__ import annotations

import re
from typing import Any

import requests

from lambda_ber_schema.loaders.base import BaseLoader, LoaderResult
from lambda_ber_schema.loaders.cache import ResponseCache
from lambda_ber_schema.loaders.cryoet_portal_convert import SITE_URL, RunBuilder
from lambda_ber_schema.loaders.cryoet_portal_fields import field_map
from lambda_ber_schema.pydantic import Dataset

API_URL = "https://graphql.cryoetdataportal.czscience.com/graphql"
PAGE_SIZE = 1000
#: Seconds to connect and to wait for an answer. Connections to the portal sometimes took a minute to
#: open, so the first is short.
TIMEOUT = (10, 60)

#: (record, query name, filter field, record whose ids it is filtered by, that record's field)
FETCH_PLAN = (
    ("Run", "runs", "id", None, None),
    ("Dataset", "datasets", "id", "Run", "datasetId"),
    ("DatasetAuthor", "datasetAuthors", "datasetId", "Run", "datasetId"),
    ("DatasetFunding", "datasetFunding", "datasetId", "Run", "datasetId"),
    ("Tiltseries", "tiltseries", "runId", "Run", "id"),
    ("PerSectionParameters", "perSectionParameters", "runId", "Run", "id"),
    ("Frame", "frames", "runId", "Run", "id"),
    ("GainFile", "gainFiles", "runId", "Run", "id"),
    ("FrameAcquisitionFile", "frameAcquisitionFiles", "runId", "Run", "id"),
    ("Alignment", "alignments", "runId", "Run", "id"),
    ("PerSectionAlignmentParameters", "perSectionAlignmentParameters", "alignmentId", "Alignment", "id"),
    ("TomogramVoxelSpacing", "tomogramVoxelSpacings", "runId", "Run", "id"),
    ("Tomogram", "tomograms", "runId", "Run", "id"),
    ("TomogramAuthor", "tomogramAuthors", "tomogramId", "Tomogram", "id"),
    ("Annotation", "annotations", "runId", "Run", "id"),
    ("AnnotationAuthor", "annotationAuthors", "annotationId", "Annotation", "id"),
    ("AnnotationMethodLink", "annotationMethodLinks", "annotationId", "Annotation", "id"),
    ("AnnotationShape", "annotationShapes", "annotationId", "Annotation", "id"),
    ("AnnotationFile", "annotationFiles", "annotationShapeId", "AnnotationShape", "id"),
    ("IdentifiedObject", "identifiedObjects", "runId", "Run", "id"),
)


class CryoETPortalLoader(BaseLoader):
    """
    Load a run of the CryoET Data Portal, or convert a saved API response offline.

    A run is named by its number (``241`` or ``RN-241``) or by its dataset and name
    (``10000/TS_026``). Rows that several runs share - the study, sample, instrument and people -
    get ids built from the portal's own values, so two runs of a dataset can be merged by id. Only a
    person's name can differ between two rows with one id, where the portal spells it two ways.
    """

    source_name = "cryoet-portal"
    base_url = API_URL

    def __init__(self, cache: ResponseCache | None = None):
        self.cache = cache or ResponseCache(enabled=False)
        self.session = requests.Session()

    @staticmethod
    def parse_id(identifier: str) -> tuple[int, str | None]:
        """(run id, None), or (dataset id, run name) for a dataset/name identifier."""
        text = identifier.strip()
        if match := re.fullmatch(r"(?:RN-)?([1-9][0-9]*)", text, re.IGNORECASE):
            return int(match[1]), None
        if match := re.fullmatch(r"(?:DS-)?([1-9][0-9]*)/(\S.*)", text, re.IGNORECASE):
            return int(match[1]), match[2]
        raise ValueError(
            f"Not a CryoET Data Portal run: {identifier!r}. Use 241, RN-241 or 10000/TS_026."
        )

    def query(self, query: str, **variables: Any) -> dict[str, Any]:
        """Run one GraphQL query; the API reports a bad query in a 200 response, so check for that."""
        try:
            response = self.session.post(
                self.base_url, json={"query": query, "variables": variables}, timeout=TIMEOUT
            )
        except requests.ConnectTimeout as error:
            raise requests.ConnectTimeout(
                f"No connection to the CryoET Data Portal within {TIMEOUT[0]} seconds; try again"
            ) from error
        response.raise_for_status()
        body = response.json()
        if body.get("errors"):
            raise ValueError(f"CryoET Data Portal API: {body['errors'][0].get('message')}")
        return body["data"]

    def _rows(self, record: str, query_name: str, key: str, ids: list[int]) -> list[dict]:
        """Every row of one record for the given ids, paged, and checked against the API's count."""
        if not ids:
            return []
        wanted = [name for name, rule in field_map()[record].items() if rule.disposition != "not_carried"]
        text = (
            f"query($ids: [Int!], $limit: Int!, $offset: Int!) {{"
            f" rows: {query_name}(where: {{{key}: {{_in: $ids}}}}, orderBy: {{id: asc}},"
            f" limitOffset: {{limit: $limit, offset: $offset}}) {{ {' '.join(wanted)} }}"
            f" total: {query_name}Aggregate(where: {{{key}: {{_in: $ids}}}}) {{ aggregate {{ count }} }} }}"
        )
        rows: list[dict] = []
        counted = 0
        while True:
            data = self.query(text, ids=ids, limit=PAGE_SIZE, offset=len(rows))
            rows.extend(data["rows"])
            # Each page brings a new count. Rows the portal adds meanwhile raise it, and the next
            # page fetches them, so that is not an error.
            aggregate = data["total"]["aggregate"]
            total = aggregate[0]["count"] if aggregate else 0
            if total < counted:
                # Later rows have moved up, so this page may have skipped one.
                raise ValueError(f"The CryoET Data Portal removed {record} rows during the fetch; try again")
            counted = total
            if len(rows) == total:
                return rows
            if len(rows) > total or not data["rows"]:
                raise ValueError(f"CryoET Data Portal API returned {len(rows)} of {total} {record} rows")

    def fetch(self, run_id: int) -> dict[str, list[dict]]:
        """Every record of one run, as lists of rows keyed by the API's name for the record."""
        raw: dict[str, list[dict]] = {}
        for record, query_name, key, parent, parent_key in FETCH_PLAN:
            ids = [run_id] if parent is None else [row[parent_key] for row in raw[parent]]
            raw[record] = self._rows(record, query_name, key, ids)
            if record == "Run" and not raw["Run"]:
                raise ValueError(f"The CryoET Data Portal has no run {run_id}")
        return raw

    def load(self, identifier: str) -> LoaderResult:
        number, name = self.parse_id(identifier)
        if name is not None:
            data = self.query(
                "query($dataset: Int!, $name: String!) {"
                " runs(where: {datasetId: {_eq: $dataset}, name: {_eq: $name}}) { id } }",
                dataset=number, name=name,
            )
            found = [row["id"] for row in data["runs"]]
            if len(found) != 1:
                raise ValueError(f"Portal dataset {number} has {len(found)} runs named {name!r}")
            number = found[0]
        return self.convert(self.cache.get_or_fetch(f"cryoet-portal/{number}", lambda: self.fetch(number)))

    def list_entries(self, limit: int = 100, dataset_id: int | None = None, **filters: Any) -> list[str]:
        """List run ids (RN-241), of one portal dataset when dataset_id is given; a limit of 0 lists none."""
        if limit < 0:
            raise ValueError("limit must be non-negative")
        if filters:
            raise ValueError(f"Unknown filters: {', '.join(sorted(filters))}")
        where = "{datasetId: {_eq: $dataset}}" if dataset_id is not None else "{}"
        declared = "$limit: Int!, $offset: Int!" + (", $dataset: Int!" if dataset_id is not None else "")
        extra = {"dataset": dataset_id} if dataset_id is not None else {}
        entries: list[str] = []
        while len(entries) < limit:
            size = min(PAGE_SIZE, limit - len(entries))
            data = self.query(
                f"query({declared}) {{ runs(where: {where}, orderBy: {{id: asc}},"
                " limitOffset: {limit: $limit, offset: $offset}) { id } }",
                limit=size, offset=len(entries), **extra,
            )
            entries.extend(f"RN-{row['id']}" for row in data["runs"])
            if not data["runs"]:
                break
        return entries

    def convert(self, raw: dict[str, list[dict]]) -> LoaderResult:
        """Convert the rows :meth:`fetch` returned, without network access."""
        if len(raw.get("Run", [])) != 1 or len(raw.get("Dataset", [])) != 1:
            raise ValueError("Expected the records of exactly one run and its dataset")
        builder = RunBuilder(raw)
        return LoaderResult(
            dataset=Dataset.model_validate(builder.build()),
            warnings=builder.warnings,
            source_url=f"{SITE_URL}/runs/{raw['Run'][0]['id']}",
            raw_data=raw,
        )
