"""Rebuild the CryoET Data Portal example offline, or refresh what was saved from the portal.

Run from the repository:

    uv run python scripts/import_cryoet_portal_examples.py                  rebuild the example
    uv run python scripts/import_cryoet_portal_examples.py --refresh        fetch the runs again
    uv run python scripts/import_cryoet_portal_examples.py --refresh-fields list the API's fields again

Metadata only: no image or annotation payload is downloaded.
"""

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import requests
import yaml

from lambda_ber_schema.loaders.base import dataset_to_dict
from lambda_ber_schema.loaders.cryoet_portal import API_URL, CryoETPortalLoader
from lambda_ber_schema.loaders.cryoet_portal_fields import field_map, records_not_loaded

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests/loaders/fixtures/cryoet_portal"
FIELDS = ROOT / "src/lambda_ber_schema/loaders/cryoet_portal_fields.json"
# Run 241 is the hand-checked TS_026 example, which the tests compare with; it gets no second file.
RUNS = {241: None, 36766: "tests/data/valid/Dataset-cryoet-portal-multi-tomogram.yaml"}
BACKEND = "chanzuckerberg/cryoet-data-portal-backend"
SCHEMA_FILE = "apiv2/schema/schema.yaml"


def today() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def value_fields(item: dict) -> list[str]:
    """Fields of an API type that hold values; the rest lead to other records."""
    def kind(of: dict) -> str:
        return of["ofType"]["kind"] if of["kind"] == "NON_NULL" else of["kind"]
    return sorted(f["name"] for f in item["fields"]
                  if f["name"] != "_id" and kind(f["type"]) in ("SCALAR", "ENUM", "LIST"))


def refresh_fields() -> None:
    """Record the API's fields and the names in the schema file behind it."""
    commit = requests.get(f"https://api.github.com/repos/{BACKEND}/commits/main", timeout=30)
    commit.raise_for_status()
    sha = commit.json()["sha"]
    source = requests.get(f"https://raw.githubusercontent.com/{BACKEND}/{sha}/{SCHEMA_FILE}", timeout=30)
    source.raise_for_status()
    schema = yaml.safe_load(source.text)

    def attributes(name: str) -> list[str]:
        definition = schema["classes"][name] or {}
        own = list(definition.get("attributes") or {})
        for parent in [*(definition.get("mixins") or []), *filter(None, [definition.get("is_a")])]:
            own += attributes(parent)
        return sorted(set(own))

    types = CryoETPortalLoader().query(
        "{ __schema { types { name fields { name type { kind name ofType { kind name } } } } } }"
    )["__schema"]["types"]
    records = {}
    for item in types:
        if item["name"] not in {**field_map(), **records_not_loaded()}:
            continue
        records[item["name"]] = value_fields(item)
    FIELDS.write_text(json.dumps({
        "api": API_URL,
        "schema_file": f"https://github.com/{BACKEND}/blob/{sha}/{SCHEMA_FILE}",
        "checked": today(),
        "records": dict(sorted(records.items())),
        "schema_classes": {n: attributes(n) for n in sorted(schema["classes"]) if not n.endswith("Mixin")},
        "schema_enums": {n: sorted(e["permissible_values"]) for n, e in sorted(schema["enums"].items())},
    }, indent=1) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--refresh", action="store_true", help="Fetch the runs' metadata from the portal")
    parser.add_argument("--refresh-fields", action="store_true", help="List the API's fields again")
    args = parser.parse_args()
    if args.refresh_fields:
        refresh_fields()
    FIXTURES.mkdir(parents=True, exist_ok=True)
    manifest_path = FIXTURES / "manifest.json"
    previous = json.loads(manifest_path.read_text())["runs"] if manifest_path.exists() else {}
    loader, runs = CryoETPortalLoader(), {}
    for run, output in RUNS.items():
        path = FIXTURES / f"RN-{run}.json"
        retrieved = previous.get(str(run), {}).get("retrieved")
        if args.refresh:
            # One row per line keeps the file small and its differences readable.
            text = json.dumps(loader.fetch(run), ensure_ascii=False)
            path.write_text(re.sub(r"(\}, |\[)(\{)", r"\1\n\2", text) + "\n")
            retrieved = today()
        result = loader.convert(json.loads(path.read_text()))
        if output:
            text = yaml.safe_dump(dataset_to_dict(result.dataset), sort_keys=False, allow_unicode=True, width=100)
            header = (f"# Run {run} of the Biohub CryoET Data Portal (CC0), as the loader writes it.\n"
                      "# Made by scripts/import_cryoet_portal_examples.py; do not edit by hand.\n")
            (ROOT / output).write_text(header + text)
        runs[run] = {"url": result.source_url, "retrieved": retrieved, "example": output,
                     "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "warnings": result.warnings}
        print(run, {k: len(v) for k, v in dataset_to_dict(result.dataset).items() if isinstance(v, list)})
        print("  " + "\n  ".join(result.warnings))
    manifest_path.write_text(json.dumps(
        {"source": "Biohub CryoET Data Portal", "license": "CC0-1.0", "api": API_URL, "runs": runs}, indent=2) + "\n")


if __name__ == "__main__":
    main()
