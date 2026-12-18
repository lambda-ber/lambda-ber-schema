"""
The CryoET Data Portal loader. Its field map is tested in test_cryoet_portal_fields.py.

Two saved runs back these tests (scripts/import_cryoet_portal_examples.py refreshes them):

- 241 is TS_026, which Dataset-cryoet-pombe-ts026.yaml describes by hand from the portal's
  metadata files. The loader reads the API instead, so the two are compared value by value.
- 36766 has two alignments and eight tomograms at two voxel spacings, so an annotation file fits
  some of its tomograms and not others.
"""

import copy
import hashlib
import json
from pathlib import Path

import pytest
import requests
import responses
import yaml
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from typer.testing import CliRunner

from lambda_ber_schema.cli import app
from lambda_ber_schema.loaders import CryoETPortalLoader
from lambda_ber_schema.loaders.base import dataset_to_dict
from lambda_ber_schema.loaders.cryoet_portal import API_URL, FETCH_PLAN
from lambda_ber_schema.loaders.cryoet_portal_convert import object_curie
from lambda_ber_schema.loaders.cryoet_portal_fields import field_map
from lambda_ber_schema.pydantic import Dataset

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).parent / "fixtures/cryoet_portal"
SCHEMA = ROOT / "src/lambda_ber_schema/schema/lambda_ber_schema.yaml"
CURATED = ROOT / "tests/data/valid/Dataset-cryoet-pombe-ts026.yaml"
EXAMPLE = ROOT / "tests/data/valid/Dataset-cryoet-portal-multi-tomogram.yaml"
RUNS = (241, 36766)
BASE = "lambda:cryoet_portal"


def saved(run: int) -> dict:
    return json.loads((FIXTURES / f"RN-{run}.json").read_text())


def convert(raw: dict) -> dict:
    return dataset_to_dict(CryoETPortalLoader().convert(raw).dataset)


@pytest.fixture(scope="module")
def loaded() -> dict[int, dict]:
    return {run: convert(saved(run)) for run in RUNS}


@pytest.fixture(scope="module")
def validator() -> Validator:
    return Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


def one(rows: list[dict], **match) -> dict:
    [row] = [r for r in rows if all(r.get(k) == v for k, v in match.items())]
    return row


def properties(row: dict) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for item in row.get("additional_properties", []):
        found.setdefault(item["attribute"]["label"], []).append(item["value"])
    return found


def scalars(value) -> set:
    """Every single value anywhere in a nested structure."""
    if isinstance(value, dict):
        return set().union(*map(scalars, value.values())) if value else set()
    if isinstance(value, list):
        return set().union(*map(scalars, value)) if value else set()
    return {value}


# ---- the saved runs ----------------------------------------------------------------------------


def test_the_example_is_what_the_loader_writes(loaded):
    assert loaded[36766] == yaml.safe_load(EXAMPLE.read_text())


@pytest.mark.parametrize("run", RUNS)
def test_saved_records_match_the_manifest_and_are_not_changed_by_converting(run):
    raw = saved(run)
    before = copy.deepcopy(raw)
    result = CryoETPortalLoader().convert(raw)
    assert raw == before
    entry = json.loads((FIXTURES / "manifest.json").read_text())["runs"][str(run)]
    assert hashlib.sha256((FIXTURES / f"RN-{run}.json").read_bytes()).hexdigest() == entry["sha256"]
    assert (result.warnings, result.source_url) == (entry["warnings"], entry["url"])


@pytest.mark.parametrize("run", RUNS)
def test_output_passes_the_schema_rules(validator, loaded, run):
    """The Pydantic models do not check rules such as the voxel spacing one, so validate too."""
    assert [r.message for r in validator.validate(loaded[run], target_class="Dataset").results] == []


@pytest.mark.parametrize("run", RUNS)
def test_every_reference_points_at_a_row_and_ids_are_unique(loaded, run):
    rows = [row for table in loaded[run].values() if isinstance(table, list) for row in table if isinstance(row, dict)]
    ids = [row["id"] for row in rows if "id" in row]
    assert len(ids) == len(set(ids))
    for row in rows:
        for key, value in row.items():
            if key.endswith("_id") and key not in ("database_id",):
                assert value in ids, (key, value)
            if key in ("file_ids",):
                assert set(value) <= set(ids)


@pytest.mark.parametrize("run", RUNS)
def test_no_email_address_is_saved_or_written(loaded, run):
    assert "@" not in (FIXTURES / f"RN-{run}.json").read_text()
    assert not any("email" in person for person in loaded[run]["persons"])


@pytest.mark.parametrize("run", RUNS)
def test_carried_values_appear_in_the_output(loaded, run):
    """A field cannot be marked carried, with no conversion named, and then be dropped."""
    output = scalars(loaded[run])
    absent = {None, "", "not_reported", "unknown", "none", "None"}
    for record, rows in saved(run).items():
        for name, rule in field_map()[record].items():
            # Tomogram authors are joined into one property, so no single name is a value there.
            if rule.disposition not in ("to", "property") or rule.transformed or record == "TomogramAuthor":
                continue
            for row in rows:
                value = row[name]
                if value in absent:
                    continue
                if rule.disposition == "property":
                    value = str(value).lower() if isinstance(value, bool) else str(value)
                elif isinstance(value, str):
                    value = value.strip()
                assert value in output, (record, name, value)


def test_every_property_is_named_after_a_portal_field(loaded, portal_fields):
    for dataset in loaded.values():
        for table in dataset.values():
            for row in table if isinstance(table, list) else []:
                for label in properties(row) if isinstance(row, dict) else []:
                    record, _, name = label.partition(".")
                    assert name in portal_fields["schema_classes"][record], label


# ---- agreement with the hand-made TS_026 -----------------------------------------------------------


#: Where the hand-made file and the loader differ, and why.
KNOWN_DIFFERENCES = {
    ("instruments", "detector_model"): "the API writes K2 SUMMIT, the metadata file K2 Summit",
    ("instruments", "energy_filter_make"): "split out of the filter's name by hand",
    ("instruments", "instrument_code"): "each file makes its own code",
    ("samples", "description"): "written by hand",
    ("samples", "sample_code"): "each file makes its own code",
    ("samples", "organism"): "the portal gives the strain's taxon; the species was chosen by hand",
    ("experiment_runs", "calibrated_pixel_size"): "the loader gives the pixel size on the tilt series only",
    ("tilt_series", "acquisition"): "the API rounds the tilt range; compared separately",
    ("tilt_series_alignments", "software_name"): "in the alignment's metadata file, not in the API",
    ("tilt_series_alignments", "workflow_id"): "the portal names software, not runs of it",
    ("tilt_series_alignments", "file_ids"): "the API names the alignment's metadata file, not the files in it",
    ("spatial_annotations", "workflow_id"): "the portal names software, not runs of it",
    ("spatial_annotations", "sample_component_id"): "added by hand; the portal has no equivalent",
    ("spatial_annotations", "annotation_version"): "in the annotation's metadata file, not in the API",
}


def paired_rows(hand: dict, ours: dict):
    """Rows of the two datasets that describe the same thing."""
    for table in ("instruments", "samples", "experiment_runs", "tilt_series", "tilt_series_alignments"):
        [a], [b] = hand[table], ours[table]
        yield table, a, b
    for row in hand["tilt_series_alignment_parameters"]:
        yield "tilt_series_alignment_parameters", row, one(
            ours["tilt_series_alignment_parameters"], tilt_index=row["tilt_index"])
    for row in hand["images"]:
        match = {k: row[k] for k in ("image_type", "tilt_index") if k in row}
        yield "images", row, one(ours["images"], **match)
    for row in hand["persons"]:
        yield "persons", row, one(ours["persons"], title=row["title"])

    # An annotation is recognized by its files, since a run can have several of one object.
    def annotation_of_file(data: dict) -> dict[str, dict]:
        uris = {f["id"]: f["storage_uri"] for f in data["data_files"]}
        shapes = {s["id"]: s["annotation_id"] for s in data["annotation_shapes"]}
        rows = {a["id"]: a for a in data["spatial_annotations"]}
        return {uris[link["file_id"]]: rows[shapes[link["shape_id"]]]
                for link in data["annotation_shape_file_associations"]}
    theirs = annotation_of_file(ours)
    for uri, row in annotation_of_file(hand).items():
        yield "spatial_annotations", row, theirs[uri]


def test_loader_agrees_with_the_hand_made_example(loaded):
    hand = dataset_to_dict(Dataset.model_validate(yaml.safe_load(CURATED.read_text())))
    references = {"id", "title", "experiment_id", "tilt_series_id", "alignment_id", "file_id"}
    differences = set()
    for table, theirs, ours in paired_rows(hand, loaded[241]):
        for slot in theirs.keys() - references:
            if theirs[slot] != ours.get(slot):
                differences.add((table, slot))
    assert differences == set(KNOWN_DIFFERENCES)

    [theirs], [ours] = hand["tilt_series"], loaded[241]["tilt_series"]
    assert theirs["acquisition"].keys() == ours["acquisition"].keys()
    for slot, value in theirs["acquisition"].items():
        if isinstance(value, dict):
            assert ours["acquisition"][slot]["unit"] == value["unit"]
            assert ours["acquisition"][slot]["numeric_value"] == pytest.approx(value["numeric_value"], abs=0.001)
        else:
            assert ours["acquisition"][slot] == value

    uris = {f["storage_uri"] for f in loaded[241]["data_files"]}
    missing = {f["file_name"] for f in hand["data_files"] if f["storage_uri"] not in uris}
    assert missing == {"TS_026.xf", "TS_026.tlt"}  # listed in the alignment's metadata file only


# ---- conversion rules --------------------------------------------------------------------------------


def test_dose_is_what_the_specimen_had_received_before_each_image(loaded):
    for dataset in loaded.values():
        images = sorted((i for i in dataset["images"] if "acquisition_order" in i), key=lambda i: i["acquisition_order"])
        assert images[0]["accumulated_dose"]["numeric_value"] == 0
        for before, image in zip(images, images[1:]):
            if image["acquisition_order"] == before["acquisition_order"] + 1:
                assert image["accumulated_dose"]["numeric_value"] == pytest.approx(
                    before["accumulated_dose"]["numeric_value"] + before["dose"]["numeric_value"], abs=0.01)


def test_tilt_series_with_no_file_is_reported():
    raw = saved(241)
    raw["Tiltseries"][0].update(s3MrcFile=None, s3OmezarrDir=None)
    result = CryoETPortalLoader().convert(raw)
    assert {i.file_name for i in result.dataset.images if i.image_type == "Micrograph"} == {"TS_026"}
    assert any("has no file; its images give the run's name" in w for w in result.warnings)


def test_movies_left_out_of_the_stack_are_kept(loaded):
    images = loaded[241]["images"]
    micrographs = [i for i in images if i["image_type"] == "Micrograph"]
    movies = [i for i in images if i["image_type"] == "Movie"]
    assert (len(micrographs), len(movies)) == (44, 7)
    assert len(saved(241)["Frame"]) == 51
    assert sorted(i["acquisition_order"] for i in micrographs + movies) == list(range(51))


def test_files_of_an_unknown_type_are_kept_and_counted():
    raw = saved(241)
    for frame in raw["Frame"][:2]:
        frame["s3FramePath"] += ".bz2"
    result = CryoETPortalLoader().convert(raw)
    assert sum(f.file_format == "other" for f in result.dataset.data_files) == 2
    assert "Files of a type the schema has no format for (.bz2), kept as other: 2" in result.warnings


def test_annotation_files_fit_tomograms_by_alignment_and_spacing(loaded):
    dataset = loaded[36766]
    tomograms = {t["id"]: t for t in dataset["images"] if t["image_type"] == "Tomogram"}
    assert len(tomograms) == 8
    links = dataset["annotation_file_reconstruction_associations"]
    per_file: dict[str, set] = {}
    for link in links:
        tomogram = tomograms[link["tomogram_id"]]
        assert link["alignment_id"] == tomogram["alignment_id"]
        assert link["voxel_spacing"] == tomogram["voxel_size"]
        per_file.setdefault(link["file_id"], set()).add(link["tomogram_id"])
    # Two tomograms have the mask's voxel spacing but another alignment, so the mask misses them.
    mask = per_file[f"{BASE}/annotation_shape/300469/file/373840"]
    assert mask == {f"{BASE}/tomogram/{n}" for n in range(64654, 64659)}
    same_spacing = {i for i, t in tomograms.items() if t["voxel_size"]["numeric_value"] == 10.403}
    assert {f"{BASE}/tomogram/64652", f"{BASE}/tomogram/64653"} == same_spacing - mask


def test_annotation_file_with_no_matching_tomogram_names_the_alignment_and_spacing(validator):
    raw = saved(36766)
    raw["Tomogram"] = [t for t in raw["Tomogram"] if t["alignmentId"] != 38140]
    dataset = convert(raw)
    link = next(l for l in dataset["annotation_file_reconstruction_associations"]
                if l["file_id"].endswith("/373840"))
    assert link == {
        "file_id": f"{BASE}/annotation_shape/300469/file/373840",
        "alignment_id": f"{BASE}/alignment/38140",
        "voxel_spacing": {"numeric_value": 10.403, "unit": "Angstroms"},
    }
    assert not validator.validate(dataset, target_class="Dataset").results


@pytest.mark.parametrize("missing,what", [("TomogramVoxelSpacing", "voxel spacing"), ("Alignment", "alignment")])
def test_annotation_files_with_no_spacing_or_alignment_record_are_not_placed(validator, missing, what):
    raw = saved(36766)
    raw[missing] = []
    result = CryoETPortalLoader().convert(raw)
    dataset = dataset_to_dict(result.dataset)
    assert not dataset.get("annotation_file_reconstruction_associations")
    files = len(raw["AnnotationFile"])
    assert len(dataset["annotation_shape_file_associations"]) == files
    assert (f"Annotation files not placed, since their {what} is not given or was not loaded: {files}"
            in result.warnings)
    assert not validator.validate(dataset, target_class="Dataset").results


def test_annotation_files_of_an_alignment_that_is_left_out_are_not_placed(validator):
    """With two tilt series in the run, an alignment that names neither is left out."""
    raw = saved(36766)
    raw["Tiltseries"].append({**raw["Tiltseries"][0], "id": 99})
    assert one(raw["Alignment"], id=38140)["tiltseriesId"] is None
    result = CryoETPortalLoader().convert(raw)
    dataset = dataset_to_dict(result.dataset)
    assert [a["id"] for a in dataset["tilt_series_alignments"]] == [f"{BASE}/alignment/38139"]
    assert ({a["alignment_id"] for a in dataset["annotation_file_reconstruction_associations"]}
            == {f"{BASE}/alignment/38139"})
    files = sum(f["alignmentId"] == 38140 for f in raw["AnnotationFile"])
    assert (f"Annotation files not placed, since their alignment is not given or was not loaded: {files}"
            in result.warnings)
    assert not validator.validate(dataset, target_class="Dataset").results


def test_phase_shift_is_kept_only_where_there_was_a_phase_plate(loaded):
    def shifts(run):
        return [i["phase_shift"]["numeric_value"] for i in loaded[run]["images"] if "phase_shift" in i]
    assert {s["phaseShift"] for s in saved(241)["PerSectionParameters"]} == {0.0}
    assert shifts(241) == []
    assert sorted(shifts(36766)) == sorted(s["phaseShift"] for s in saved(36766)["PerSectionParameters"])


def test_tissue_that_repeats_the_cell_type_is_not_called_an_anatomical_part(loaded):
    [sample] = loaded[36766]["samples"]
    assert sample["cell_type"] == "CL:0000520"
    assert "anatomy" not in sample
    assert properties(sample)["Dataset.tissue_id"] == ["CL:0000520"]


def test_a_normal_sample_has_a_condition_that_is_not_a_disease(loaded):
    [sample] = loaded[36766]["samples"]
    assert sample["condition"] == "PATO:0000461"
    raw = saved(36766)
    raw["Dataset"][0].update(diseaseName="HIV infectious disease", diseaseOntologyId="MONDO:0005109")
    assert convert(raw)["samples"][0]["condition"] == "MONDO:0005109"
    raw["Dataset"][0].update(diseaseName="not_reported", diseaseOntologyId="not_reported")
    assert "condition" not in convert(raw)["samples"][0]


@pytest.mark.parametrize("identifier,slot,expected", [
    ("CVCL_0063", "strain_or_cell_line", "CVCL:0063"),
    ("NCBITaxon:562", "strain_or_cell_line", "NCBITaxon:562"),
    ("WBStrain00050783", "strain_or_cell_line", None),
    ("not_reported", "strain_or_cell_line", None),
])
def test_strain_identifiers(identifier, slot, expected):
    raw = saved(36766)
    raw["Dataset"][0]["cellStrainId"] = identifier
    [sample] = convert(raw)["samples"]
    assert sample.get(slot) == expected
    kept = properties(sample).get("Dataset.cell_strain_id")
    assert kept == ([identifier] if identifier.startswith("WB") else None)


@pytest.mark.parametrize("theirs,ours", [
    ("primary_cell_culture", "cell"), ("cell_line", "cell"), ("in_vitro", "in_vitro"),
    ("in_silico", "in_silico"), ("organism", "organism"), ("organoid", "organoid"),
    ("other", "other"), ("tissue", "tissue"), ("virus", "virus"), ("organelle", "organelle"), ("cell", "cell"),
])
def test_every_portal_sample_type_has_a_place(portal_fields, theirs, ours):
    assert theirs in portal_fields["schema_enums"]["sample_type_enum"]
    raw = saved(36766)
    raw["Dataset"][0]["sampleType"] = theirs
    [sample] = convert(raw)["samples"]
    assert sample["sample_type"] == ours
    assert properties(sample).get("Dataset.sample_type") == (None if theirs == ours else [theirs])


def test_portal_enum_values_all_load(portal_fields):
    """Each value the portal's schema allows converts to one of ours."""
    enums = portal_fields["schema_enums"]
    for record, field, enum in (
        ("Alignment", "alignmentType", "alignment_type_enum"),
        ("Alignment", "alignmentMethod", "alignment_method_type_enum"),
        ("Tomogram", "reconstructionMethod", "tomogram_reconstruction_method_enum"),
        ("Tomogram", "processing", "tomogram_processing_enum"),
        ("Tomogram", "fiducialAlignmentStatus", "fiducial_alignment_status_enum"),
        ("Annotation", "methodType", "annotation_method_type_enum"),
        ("AnnotationMethodLink", "linkType", "annotation_method_link_type_enum"),
        ("AnnotationShape", "shapeType", "annotation_file_shape_type_enum"),
    ):
        for value in enums[enum]:
            raw = saved(36766)
            raw[record][0][field] = value.replace(" ", "_")  # GraphQL spells Fourier Space with one
            convert(raw)


def test_object_identifiers_keep_the_portals_spelling_when_changed():
    raw = saved(36766)
    raw["Annotation"][0]["objectId"] = "UniProtKB:P10537"
    annotation = convert(raw)["spatial_annotations"][0]
    assert annotation["annotated_object"] == "uniprot:P10537"
    assert properties(annotation)["Annotation.object_id"] == ["UniProtKB:P10537"]
    assert object_curie("CC-3994") is None


def test_people_without_an_orcid_are_counted():
    raw = saved(36766)
    raw["DatasetAuthor"][0].update(name="Somebody New", orcid=None)
    before = CryoETPortalLoader().convert(saved(36766)).warnings
    [warning] = set(CryoETPortalLoader().convert(raw).warnings) - set(before)
    assert warning.startswith("People with no ORCID")


@pytest.mark.parametrize("orcid,same_person", [("0000-0002-8402-0134", True), (None, False)])
def test_a_person_whose_name_is_spelled_two_ways(orcid, same_person):
    """The ORCID makes them one person. Without it they become two, and the warning says so."""
    raw = saved(36766)
    first = raw["AnnotationAuthor"][0]
    assert (first["name"], first["orcid"]) == ("Mohammadreza Paraan", "0000-0002-8402-0134")
    first.update(name="M. Paraan", orcid=orcid)
    before, after = (CryoETPortalLoader().convert(r) for r in (saved(36766), raw))
    assert len(after.dataset.persons) == len(before.dataset.persons) + (not same_person)
    assert any(w.startswith("People with no ORCID") for w in after.warnings) is not same_person


def test_two_runs_of_a_dataset_share_their_study_level_rows(loaded):
    raw = saved(36766)
    raw["Run"][0].update(id=99, name="another")
    other = convert(raw)
    for table in ("studies", "samples", "sample_preparations", "instruments", "organizations",
                  "study_person_associations", "study_organization_associations"):
        assert other[table] == loaded[36766][table], table
    assert other["experiment_runs"][0]["id"] != loaded[36766]["experiment_runs"][0]["id"]


@pytest.mark.parametrize("text", ['{"m": [[1,2],[3,4]]}', "{{1,0},{0,1}}", "identity"])
def test_a_matrix_in_another_form_is_refused(text):
    raw = saved(36766)
    raw["Alignment"][0]["affineTransformationMatrix"] = text
    with pytest.raises(ValueError, match="Expected a .*matrix"):
        convert(raw)


def test_alignment_that_names_no_tilt_series():
    raw = saved(36766)
    assert one(raw["Alignment"], id=38140)["tiltseriesId"] is None
    result = CryoETPortalLoader().convert(raw)
    assert {a.tilt_series_id for a in result.dataset.tilt_series_alignments} == {f"{BASE}/tilt_series/36352"}
    assert any("38140 names no tilt series" in w for w in result.warnings)


def test_run_with_no_tilt_series_record(validator):
    raw = saved(36766)
    for record in ("Tiltseries", "PerSectionParameters"):
        raw[record] = []
    for alignment in raw["Alignment"]:
        alignment["tiltseriesId"] = None
    result = CryoETPortalLoader().convert(raw)
    dataset = dataset_to_dict(result.dataset)
    assert [s["id"] for s in dataset["tilt_series"]] == [f"{BASE}/run/36766/tilt_series"]
    assert not any(i["image_type"] == "Micrograph" for i in dataset["images"])
    assert any("no tilt series record" in w for w in result.warnings)
    assert not validator.validate(dataset, target_class="Dataset").results


def test_alignment_that_names_a_tilt_series_the_run_lacks(validator):
    raw = saved(36766)
    one(raw["Alignment"], id=38140)["tiltseriesId"] = 99
    result = CryoETPortalLoader().convert(raw)
    dataset = dataset_to_dict(result.dataset)
    assert [s["id"] for s in dataset["tilt_series"]] == [f"{BASE}/tilt_series/36352", f"{BASE}/tilt_series/99"]
    assert one(dataset["tilt_series_alignments"], id=f"{BASE}/alignment/38140")["tilt_series_id"] == f"{BASE}/tilt_series/99"
    assert any("no tilt series 99 record, which alignment 38140 names" in w for w in result.warnings)
    assert not validator.validate(dataset, target_class="Dataset").results


# ---- fetching ----------------------------------------------------------------------------------------


def test_the_loader_fetches_exactly_the_mapped_records():
    assert {record for record, *_ in FETCH_PLAN} == set(field_map())
    for record, _, key, parent, parent_key in FETCH_PLAN:
        # The loader can only filter and join by fields it asks for.
        assert field_map()[record][key].disposition != "not_carried"
        assert parent is None or field_map()[parent][parent_key].disposition != "not_carried"


def serve(records: dict[str, list[dict]], short_by: int = 0):
    """Answer GraphQL queries from saved records, as the API pages them."""
    names = {query: (record, key) for record, query, key, *_ in FETCH_PLAN}

    def answer(request):
        body = json.loads(request.body)
        variables = body["variables"]
        query_name = body["query"].split("rows: ")[1].split("(")[0]
        record, key = names[query_name]
        rows = [r for r in records[record] if r.get(key) in variables["ids"]]
        page = rows[variables["offset"]:variables["offset"] + variables["limit"]]
        aggregate = [{"count": len(rows) + (short_by if record == "Frame" else 0)}] if rows else []
        return 200, {}, json.dumps({"data": {"rows": page, "total": {"aggregate": aggregate}}})
    responses.add_callback(responses.POST, API_URL, callback=answer)


@responses.activate
def test_load_pages_through_every_record(monkeypatch):
    monkeypatch.setattr("lambda_ber_schema.loaders.cryoet_portal.PAGE_SIZE", 100)
    raw = saved(241)
    serve(raw)
    result = CryoETPortalLoader().load("RN-241")
    assert result.raw_data == raw
    assert len(raw["AnnotationAuthor"]) > 100  # so at least one record took two pages
    asked = [json.loads(call.request.body)["query"] for call in responses.calls]
    assert not any("email" in query.lower() for query in asked)


@responses.activate
def test_load_refuses_an_incomplete_answer():
    serve(saved(241), short_by=1)
    with pytest.raises(ValueError, match="51 of 52 Frame rows"):
        CryoETPortalLoader().load("241")


@responses.activate
def test_rows_the_portal_adds_during_a_fetch_are_fetched_too(monkeypatch):
    monkeypatch.setattr("lambda_ber_schema.loaders.cryoet_portal.PAGE_SIZE", 2)
    for page, count in (([1, 2], 3), ([3, 4], 5), ([5], 5)):
        responses.add(responses.POST, API_URL, json={"data": {
            "rows": [{"id": i} for i in page], "total": {"aggregate": [{"count": count}]}}})
    # The count grows from 3 to 5 after the first page. That is not an error: all 5 come back.
    rows = CryoETPortalLoader()._rows("Frame", "frames", "runId", [1])
    assert [row["id"] for row in rows] == [1, 2, 3, 4, 5]


@responses.activate
def test_rows_the_portal_removes_during_a_fetch_are_an_error(monkeypatch):
    """Of rows 1 to 4, row 1 goes after the first page. Row 3 is then missed, though 3 rows match a count of 3."""
    monkeypatch.setattr("lambda_ber_schema.loaders.cryoet_portal.PAGE_SIZE", 2)
    for page, count in (([1, 2], 4), ([4], 3)):
        responses.add(responses.POST, API_URL, json={"data": {
            "rows": [{"id": i} for i in page], "total": {"aggregate": [{"count": count}]}}})
    with pytest.raises(ValueError, match="removed Frame rows during the fetch"):
        CryoETPortalLoader()._rows("Frame", "frames", "runId", [1])


@responses.activate
def test_load_by_dataset_and_name_and_missing_runs():
    responses.add(responses.POST, API_URL, json={"data": {"runs": []}})
    with pytest.raises(ValueError, match="dataset 10000 has 0 runs named 'nope'"):
        CryoETPortalLoader().load("10000/nope")


@responses.activate
def test_api_errors_in_a_200_response_are_raised():
    responses.add(responses.POST, API_URL, json={"errors": [{"message": "Cannot query field"}]})
    with pytest.raises(ValueError, match="Cannot query field"):
        CryoETPortalLoader().load("241")


@responses.activate
def test_a_connection_that_does_not_open_is_explained():
    responses.add(responses.POST, API_URL, body=requests.ConnectTimeout("timed out"))
    with pytest.raises(requests.ConnectTimeout, match="within 10 seconds; try again"):
        CryoETPortalLoader().load("241")


@pytest.mark.parametrize("identifier", ["", "0", "TS_026", "RN-", "10000/", "-5"])
def test_identifiers_that_are_not_runs(identifier):
    with pytest.raises(ValueError):
        CryoETPortalLoader.parse_id(identifier)


@responses.activate
def test_list_entries_pages_and_stops():
    for page in ([1, 2], []):
        responses.add(responses.POST, API_URL, json={"data": {"runs": [{"id": i} for i in page]}})
    assert CryoETPortalLoader().list_entries(limit=5, dataset_id=10000) == ["RN-1", "RN-2"]
    sent = json.loads(responses.calls[0].request.body)["variables"]
    assert sent == {"limit": 5, "offset": 0, "dataset": 10000}


def test_list_entries_limits():
    assert CryoETPortalLoader().list_entries(limit=0) == []
    with pytest.raises(ValueError, match="non-negative"):
        CryoETPortalLoader().list_entries(limit=-1)


def test_command_converts_a_saved_run_offline(tmp_path):
    output = tmp_path / "out.yaml"
    result = CliRunner().invoke(app, [
        "etl", "cryoet-portal", "--metadata", str(FIXTURES / "RN-36766.json"), "--output", str(output)])
    assert result.exit_code == 0, result.output
    assert yaml.safe_load(output.read_text()) == yaml.safe_load(EXAMPLE.read_text())
    assert CliRunner().invoke(app, ["etl", "cryoet-portal"]).exit_code == 2


@pytest.mark.integration
def test_live_portal_still_answers_as_saved():
    raw = CryoETPortalLoader().fetch(36766)
    assert {k: len(v) for k, v in raw.items()} == {k: len(v) for k, v in saved(36766).items()}
