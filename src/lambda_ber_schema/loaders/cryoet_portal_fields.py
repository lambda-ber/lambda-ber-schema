"""
Read the CryoET Data Portal field map.

``cryoet_portal_field_map.yaml`` says what each field of the portal's API becomes.
``cryoet_portal_fields.json`` records the fields the API and its schema file had when the map was
written; the tests compare the two.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from functools import cache
from importlib import resources
from types import MappingProxyType
from typing import Mapping

import yaml

DISPOSITIONS = ("to", "property", "join", "not_carried")


@dataclass(frozen=True)
class FieldRule:
    """What the field map says about one API field."""

    disposition: str
    targets: tuple[str, ...]
    transformed: str | None = None


@cache
def field_map() -> Mapping[str, Mapping[str, FieldRule]]:
    """
    The rules for every record the loader fetches: record -> field -> rule.

    Every caller gets the same one, so it is read-only.

    Example:
        >>> field_map()["Tiltseries"]["tiltAxis"].targets
        ('TiltSeriesAcquisition.tilt_axis_angle',)
        >>> field_map()["DatasetAuthor"]["email"].disposition
        'not_carried'
    """
    text = resources.files(__package__).joinpath("cryoet_portal_field_map.yaml").read_text()
    rules: dict[str, dict[str, FieldRule]] = {}
    for record, fields in yaml.safe_load(text).items():
        if "not_loaded" in fields:
            continue
        rules[record] = {}
        for name, rule in fields.items():
            if rule is None:
                continue
            found = [key for key in DISPOSITIONS if key in rule]
            if len(found) != 1:
                raise ValueError(f"{record}.{name} in the field map needs one of {DISPOSITIONS}, and has {found}")
            [disposition] = found
            value = rule[disposition]
            targets = tuple(value) if isinstance(value, list) else (value,)
            rules[record][name] = FieldRule(disposition, targets, rule.get("as"))
    return MappingProxyType({record: MappingProxyType(fields) for record, fields in rules.items()})


def records_not_loaded() -> dict[str, str]:
    """The API records the loader never fetches, each with the reason."""
    text = resources.files(__package__).joinpath("cryoet_portal_field_map.yaml").read_text()
    return {k: v["not_loaded"] for k, v in yaml.safe_load(text).items() if "not_loaded" in v}


def schema_name(api_name: str) -> str:
    """
    An API field name in the spelling of the portal's schema file.

    Example:
        >>> schema_name("s3OmezarrDir"), schema_name("depositionId"), schema_name("objectId")
        ('s3_omezarr_dir', 'deposition', 'object_id')
    """
    snake = re.sub(r"(?<!^)([A-Z])", r"_\1", api_name).lower()
    return "deposition" if snake == "deposition_id" else snake
