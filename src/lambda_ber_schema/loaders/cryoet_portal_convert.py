"""
Turn the CryoET Data Portal's records of one run into the tables of a Dataset.

Nothing here uses the network: :class:`RunBuilder` takes the rows that
:meth:`~lambda_ber_schema.loaders.cryoet_portal.CryoETPortalLoader.fetch` returned. What each field
becomes is written in ``cryoet_portal_field_map.yaml``.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from collections import defaultdict
from typing import Any, Iterable

from lambda_ber_schema.loaders.cryoet_portal_fields import field_map, schema_name

SITE_URL = "https://cryoetdataportal.czscience.com"

#: Text the portal's records use to say that nothing was recorded.
_ABSENT = {"", "0", "none", "unknown", "not_reported", "not reported", "undefined", "required", "n/a"}

_SAMPLE_TYPES = {"primary_cell_culture": "cell", "cell_line": "cell"}

#: Which ontologies fit each Sample slot. Anything else stays in additional_properties.
_SAMPLE_TERMS = (
    ("tissueId", "anatomy", {"UBERON", "BTO", "WBbt"}),
    ("cellTypeId", "cell_type", {"CL"}),
    ("cellStrainId", "strain_or_cell_line", {"NCBITaxon", "CVCL"}),
    ("cellComponentId", "cellular_component", {"GO"}),
    ("developmentStageOntologyId", "development_stage", {"HsapDv", "MmusDv", "WBls", "UBERON"}),
    ("diseaseOntologyId", "condition", {"MONDO", "PATO"}),
)

_ORCID = re.compile(r"\d{4}-\d{4}-\d{4}-\d{3}[0-9X]")
_ROR = re.compile(r"^(?:https?://)?(?:ror\.org/)?(0[a-z0-9]{8})$")
_DOI = re.compile(r"^(?:doi:|https?://(?:dx\.)?doi\.org/)?(10\.\d{4,9}/\S+)$", re.IGNORECASE)


# ---- small conversions -----------------------------------------------------------------------


def _text(value: Any) -> str | None:
    """Text as given, or None where the portal's words mean nothing was recorded."""
    if value is None or str(value).strip().lower() in _ABSENT:
        return None
    return str(value).strip()


def _day(value: str | None) -> str | None:
    """The date of a timestamp; the portal records days, with the time always midnight."""
    return value[:10] if value else None


def _slug(text: str) -> str:
    """A name as part of an identifier; names with no Latin letters get a digest instead."""
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^A-Za-z0-9]+", "-", plain).strip("-").lower()
    return slug or hashlib.sha256(text.encode()).hexdigest()[:8]


def _split(value: Any) -> list[str]:
    return [part for part in (_text(p) for p in str(value or "").split(",")) if part]


# ---- one run ---------------------------------------------------------------------------------


class RunBuilder:
    """Builds the tables of one Dataset from one run's rows."""

    base = "lambda:cryoet_portal"

    def __init__(self, raw: dict[str, list[dict]]):
        self.raw = raw
        self.run = raw["Run"][0]
        self.source = raw["Dataset"][0]
        self.run_id = f"{self.base}/run/{self.run['id']}"
        self.study_id = f"{self.base}/dataset/{self.source['id']}"
        self.sample_id = f"{self.study_id}/sample"
        self.code = f"DS-{self.source['id']}"
        self.tables: dict[str, list[dict]] = defaultdict(list)
        self.warnings: list[str] = []

    # ---- helpers -------------------------------------------------------------------------

    def rows(self, record: str, **match: Any) -> list[dict]:
        return [r for r in self.raw.get(record) or [] if all(r.get(k) == v for k, v in match.items())]

    @staticmethod
    def property(target: dict, record: str, name: str, value: Any) -> None:
        """Keep a value with no named slot, keyed by the portal's name for it."""
        text = str(value).lower() if isinstance(value, bool) else _day(value) if name.endswith("Date") else _text(value)
        if text is None:
            return
        label = f"{record}.{schema_name(name)}"
        target.setdefault("additional_properties", []).append(
            {"attribute": {"id": f"cdp:{label}", "label": label}, "value": text}
        )

    def properties(self, target: dict, record: str, row: dict) -> None:
        """Keep every field the map sends to additional_properties."""
        for name, rule in field_map()[record].items():
            if rule.disposition == "property":
                self.property(target, record, name, row.get(name))

    def person(self, row: dict) -> str:
        """The id of the Person for an author row, adding the person the first time they appear."""
        name = row["name"].strip()
        match = _ORCID.search(row.get("orcid") or "")
        orcid = match[0] if match else self.orcids.get(name)
        person_id = f"{self.base}/person/{orcid}" if orcid else f"{self.study_id}/person/{_slug(name)}"
        if not any(p["id"] == person_id for p in self.tables["persons"]):
            ror = _ROR.match(_text(row.get("affiliationIdentifier")) or "")
            self.tables["persons"].append({
                "id": person_id,
                "title": name,
                "full_name": name,
                "orcid": f"https://orcid.org/{orcid}" if orcid else None,
                "affiliation": _text(row.get("affiliationName")),
                "affiliation_ror": f"https://ror.org/{ror[1]}" if ror else None,
            })
        return person_id

    def authors(self, table: str, key: str, owner: str, rows: Iterable[dict]) -> None:
        for row in sorted(rows, key=lambda r: (r["authorListOrder"] is None, r["authorListOrder"])):
            self.tables[table].append({
                key: owner,
                "person_id": self.person(row),
                "role": "author",
                "author_position": row["authorListOrder"],
                "corresponding": row["correspondingAuthorStatus"],
                "primary_author": row["primaryAuthorStatus"],
            })

    # ---- the whole dataset -----------------------------------------------------------------

    def build(self) -> dict:
        self.orcids = {
            row["name"].strip(): match[0]
            for row in self.rows("DatasetAuthor")
            if (match := _ORCID.search(row.get("orcid") or ""))
        }
        self.study()
        self.sample()
        organism = _text(self.source["organismName"])
        return {
            "id": self.run_id,
            "title": f"{self.source['title']}, run {self.run['name']}",
            "description": f"Metadata of one run of the Biohub CryoET Data Portal, {SITE_URL}/runs/{self.run['id']}",
            "keywords": ["cryo-electron tomography", "CryoET Data Portal", *([organism] if organism else [])],
            "deposition_date": _day(self.source["depositionDate"]),
            "release_date": _day(self.source["releaseDate"]),
            "last_revision_date": _day(self.source["lastModifiedDate"]),
            **self.tables,
        }

    def study(self) -> None:
        references = [{
            "database_name": "cryoet_portal",
            "database_id": self.code,
            "database_url": f"{SITE_URL}/datasets/{self.source['id']}",
            "description": "Portal dataset",
        }]
        if deposition := self.source["depositionId"]:
            references.append({
                "database_name": "cryoet_portal",
                "database_id": f"CZCDP-{deposition}",
                "database_url": f"{SITE_URL}/depositions/{deposition}",
                "description": "Portal deposition that added the dataset",
            })
        entries = _split(self.source["relatedDatabaseEntries"])
        for item in _split(self.source["datasetPublications"]):
            if not (match := _DOI.match(item)):
                entries.append(item)
                continue
            doi = f"doi:{match[1]}"
            if not any(p["id"] == doi for p in self.tables["publications"]):
                self.tables["publications"].append({"id": doi, "doi": doi})
                self.tables["study_publication_associations"].append(
                    {"study_id": self.study_id, "publication_id": doi})
        for entry in dict.fromkeys(entries):
            prefix, _, local = entry.partition("-")
            name = {"EMPIAR": "empiar", "EMD": "emdb", "PDB": "pdb"}.get(prefix.upper(), "other")
            references.append({"database_name": name, "database_id": local if name == "pdb" else entry})
        self.tables["studies"].append({
            "id": self.study_id,
            "title": self.source["title"],
            "description": _text(self.source["description"]),
            "database_cross_references": references,
        })
        self.authors("study_person_associations", "study_id", self.study_id, self.rows("DatasetAuthor"))
        for row in self.rows("DatasetFunding"):
            if not (name := _text(row["fundingAgencyName"])):
                continue
            organization = f"{self.base}/organization/{_slug(name)}"
            if not any(o["id"] == organization for o in self.tables["organizations"]):
                self.tables["organizations"].append(
                    {"id": organization, "title": name, "organization_type": "funding_agency"})
            self.tables["study_organization_associations"].append({
                "study_id": self.study_id, "organization_id": organization,
                "role": "funder", "award_number": _text(row["grantId"]),
            })

    def sample(self) -> None:
        source = self.source
        kind = source["sampleType"] or "other"
        sample: dict[str, Any] = {
            "id": self.sample_id,
            "title": f"Sample of portal dataset {self.code}",
            "sample_code": self.code,
            "sample_type": _SAMPLE_TYPES.get(kind, kind),
            "organism": f"NCBITaxon:{source['organismTaxid']}" if source["organismTaxid"] else None,
        }
        if sample["sample_type"] != source["sampleType"]:
            self.property(sample, "Dataset", "sampleType", source["sampleType"])
        self.properties(sample, "Dataset", source)
        for name, slot, prefixes in _SAMPLE_TERMS:
            term = _text(source[name])
            if term and term.startswith("CVCL_"):
                term = term.replace("_", ":", 1)
            if term and term.partition(":")[0] in prefixes:
                sample[slot] = term
            else:
                self.property(sample, "Dataset", name, source[name])
        self.tables["samples"].append(sample)
        self.tables["study_sample_associations"].append(
            {"study_id": self.study_id, "sample_id": self.sample_id})
        protocol = [
            f"{heading}: {source[name].strip()}"
            for name, heading in (("samplePreparation", "Sample preparation"),
                                  ("gridPreparation", "Grid preparation"), ("otherSetup", "Other setup"))
            if _text(source[name])
        ]
        if protocol:
            self.tables["sample_preparations"].append({
                "id": f"{self.sample_id}/preparation",
                "preparation_type": "cryo_em",
                "sample_id": self.sample_id,
                "protocol_description": "\n\n".join(protocol),
            })
