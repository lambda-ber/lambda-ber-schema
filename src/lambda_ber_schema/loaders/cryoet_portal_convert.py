"""
Turn the CryoET Data Portal's records of one run into the tables of a Dataset.

Nothing here uses the network: :class:`RunBuilder` takes the rows that
:meth:`~lambda_ber_schema.loaders.cryoet_portal.CryoETPortalLoader.fetch` returned. What each field
becomes is written in ``cryoet_portal_field_map.yaml``.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any

SITE_URL = "https://cryoetdataportal.czscience.com"

#: Text the portal's records use to say that nothing was recorded.
_ABSENT = {"", "0", "none", "unknown", "not_reported", "not reported", "undefined", "required", "n/a"}


# ---- small conversions -----------------------------------------------------------------------


def _text(value: Any) -> str | None:
    """Text as given, or None where the portal's words mean nothing was recorded."""
    if value is None or str(value).strip().lower() in _ABSENT:
        return None
    return str(value).strip()


def _day(value: str | None) -> str | None:
    """The date of a timestamp; the portal records days, with the time always midnight."""
    return value[:10] if value else None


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
        self.code = f"DS-{self.source['id']}"
        self.tables: dict[str, list[dict]] = defaultdict(list)
        self.warnings: list[str] = []

    # ---- helpers -------------------------------------------------------------------------

    def rows(self, record: str, **match: Any) -> list[dict]:
        return [r for r in self.raw.get(record) or [] if all(r.get(k) == v for k, v in match.items())]

    # ---- the whole dataset -----------------------------------------------------------------

    def build(self) -> dict:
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
