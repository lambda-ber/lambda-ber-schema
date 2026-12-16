"""Spatial annotations (issue #153).

``SpatialAnnotation`` says what was located in a tomogram and how, ``AnnotationShape`` what geometry
represents it, and the link tables which files hold that geometry and which reconstruction their
coordinates belong to. These tests pin that split and check the TS_026 example against the Biohub
CryoET Data Portal's own annotation metadata, copied in ``src/docs/background/czi-cryoet-examples/``.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView
from pydantic import ValidationError

from lambda_ber_schema import pydantic as model
from lambda_ber_schema.loaders.base import dataset_to_dict

REPO = Path(__file__).resolve().parent.parent
SCHEMA = REPO / "src" / "lambda_ber_schema" / "schema" / "lambda_ber_schema.yaml"
TS026 = REPO / "tests" / "data" / "valid" / "Dataset-cryoet-pombe-ts026.yaml"
PORTAL = REPO / "src" / "docs" / "background" / "czi-cryoet-examples"

ANNOTATIONS = [("lambdaber:annotation_ts026_ribosome", "ribosome.yaml"),
               ("lambdaber:annotation_ts026_membrane", "membrane.yaml")]
LINK_TABLES = ["SpatialAnnotationPersonAssociation", "AnnotationShapeFileAssociation",
               "AnnotationFileReconstructionAssociation"]


def ts026() -> dict:
    return yaml.safe_load(TS026.read_text(encoding="utf-8"))


def portal(name: str) -> dict:
    return yaml.safe_load((PORTAL / name).read_text(encoding="utf-8"))


def by_id(rows: list[dict]) -> dict[str, dict]:
    return {row["id"]: row for row in rows}


# --------------------------------------------------------------------------------------
# schema shape
# --------------------------------------------------------------------------------------


@pytest.mark.parametrize("class_name", LINK_TABLES)
def test_link_tables_have_no_id(class_name):
    assert "id" not in SchemaView(str(SCHEMA)).class_slots(class_name)


@pytest.mark.parametrize("enum_name, portal_values", [
    ("AnnotationShapeTypeEnum", ["SegmentationMask", "OrientedPoint", "Point",
                                 "InstanceSegmentation", "InstanceSegmentationMask", "Mesh",
                                 "GlobalCaption", "AnnotationCaption"]),
    ("AnnotationMethodTypeEnum", ["manual", "automated", "hybrid", "simulated"]),
    ("AnnotationMethodLinkTypeEnum", ["documentation", "models_weights", "other", "source_code",
                                      "website"]),
])
def test_enums_carry_every_portal_value(enum_name, portal_values):
    """A loader turns CamelCase into snake_case and needs no other table."""
    ours = set(SchemaView(str(SCHEMA)).get_enum(enum_name).permissible_values)
    # Put an underscore before each capital and lower-case it, then drop the leading one:
    # OrientedPoint -> _oriented_point -> oriented_point. Values already in snake_case are unchanged.
    snake = {"".join(f"_{c.lower()}" if c.isupper() else c for c in v).removeprefix("_")
             for v in portal_values}
    assert ours == snake


# --------------------------------------------------------------------------------------
# TS_026 against the portal's annotation metadata
# --------------------------------------------------------------------------------------


@pytest.mark.parametrize("annotation_id, sidecar", ANNOTATIONS)
def test_ts026_annotations_match_the_portal(annotation_id, sidecar):
    record, source = ts026(), portal(sidecar)
    annotation = by_id(record["spatial_annotations"])[annotation_id]
    workflow = by_id(record["workflow_runs"])[annotation["workflow_id"]]

    assert annotation["annotated_object"] == source["annotation_object"]["id"]
    assert annotation["object_name"] == source["annotation_object"]["name"]
    assert annotation["method_type"] == source["method_type"]
    assert annotation["method_description"] == source["annotation_method"]
    assert annotation["ground_truth_status"] == source["ground_truth_status"]
    assert annotation["annotation_version"] == str(source["version"])
    assert workflow["software_name"] == source["annotation_software"]
    assert [
        {"link": m["link_url"], "link_type": m["link_type"], "custom_name": m["link_name"]}
        for m in annotation["method_links"]
    ] == source["method_links"]
    # The portal's 0 for a mask is read as not counted, so it is left out.
    assert annotation.get("object_count", 0) == source["object_count"]
    # Neither sidecar reports a precision or recall.
    assert "confidence_precision" not in annotation and "confidence_recall" not in annotation


@pytest.mark.parametrize("annotation_id, sidecar", ANNOTATIONS)
def test_ts026_annotation_authors_match_the_portal(annotation_id, sidecar):
    record = ts026()
    persons = by_id(record["persons"])
    rows = [r for r in record["spatial_annotation_person_associations"]
            if r["annotation_id"] == annotation_id]
    authors = portal(sidecar)["authors"]
    assert [r["author_position"] for r in rows] == list(range(1, len(authors) + 1))
    for row, author in zip(rows, authors, strict=True):
        person = persons[row["person_id"]]
        assert person["title"] == author["name"]
        orcid = author.get("ORCID")
        assert person.get("orcid") == (f"https://orcid.org/{orcid}" if orcid else None)
        assert row.get("primary_author", False) == author.get("primary_author_status", False)
        assert row.get("corresponding", False) == author.get("corresponding_author_status", False)


@pytest.mark.parametrize("annotation_id, sidecar", ANNOTATIONS)
def test_ts026_shapes_and_files_match_the_portal(annotation_id, sidecar):
    record = ts026()
    files = by_id(record["data_files"])
    (shape,) = [s for s in record["annotation_shapes"] if s["annotation_id"] == annotation_id]
    linked = [files[a["file_id"]] for a in record["annotation_shape_file_associations"]
              if a["shape_id"] == shape["id"]]

    shape_names = {"Point": "point", "SegmentationMask": "segmentation_mask"}
    formats = {"ndjson": "ndjson", "mrc": "mrc", "zarr": "ome_zarr"}
    assert {(shape["shape_type"], f["file_format"], f["storage_uri"]) for f in linked} == {
        (shape_names[f["shape"]], formats[f["format"]], f"s3://cryoet-data-portal-public/{f['path']}")
        for f in portal(sidecar)["files"]
    }


def test_ts026_annotation_files_can_be_placed_in_the_tomogram():
    """From a file alone, a reader reaches the coordinate frame and the voxel spacing, and the two
    ways of naming the reconstruction agree."""
    record = ts026()
    images = by_id(record["images"])
    rows = record["annotation_file_reconstruction_associations"]
    shape_files = {a["file_id"] for a in record["annotation_shape_file_associations"]}
    assert {r["file_id"] for r in rows} == shape_files
    for row in rows:
        tomogram = images[row["tomogram_id"]]
        assert tomogram["image_type"] == "Tomogram"
        assert row["alignment_id"] == tomogram["alignment_id"]
        assert row["voxel_spacing"] == tomogram["voxel_size"]


def test_ts026_ribosome_points_are_voxels_of_the_tomogram():
    """838 points, as object_count says, all inside the tomogram's 960 x 928 x 1000 voxels."""
    record = ts026()
    annotation = by_id(record["spatial_annotations"])["lambdaber:annotation_ts026_ribosome"]
    tomogram = by_id(record["images"])["lambdaber:tomogram_ts026_raw"]
    points = [json.loads(line)["location"] for line in
              (PORTAL / "ribosome-points.ndjson").read_text(encoding="utf-8").splitlines()]
    assert len(points) == annotation["object_count"]
    for axis in "xyz":
        size = tomogram[f"dimensions_{axis}"]["numeric_value"]
        assert all(0 <= point[axis] < size for point in points)


def test_ts026_located_ribosome_is_a_component_of_the_imaged_sample():
    """annotation -> component -> sample, and annotation -> file -> tomogram -> tilt series -> run ->
    sample, end at the same sample. The schema does not check this; the example has to hold it."""
    record = ts026()
    annotation = by_id(record["spatial_annotations"])["lambdaber:annotation_ts026_ribosome"]
    component = by_id(record["sample_components"])[annotation["sample_component_id"]]
    assert component["ontology_term"] == annotation["annotated_object"]

    shapes = {s["id"] for s in record["annotation_shapes"]
              if s["annotation_id"] == annotation["id"]}
    files = {a["file_id"] for a in record["annotation_shape_file_associations"]
             if a["shape_id"] in shapes}
    tomograms = {r["tomogram_id"] for r in record["annotation_file_reconstruction_associations"]
                 if r["file_id"] in files}
    series = {by_id(record["images"])[t]["tilt_series_id"] for t in tomograms}
    runs = {by_id(record["tilt_series"])[s]["experiment_id"] for s in series}
    imaged = {a["sample_id"] for a in record["experiment_sample_associations"]
              if a["experiment_id"] in runs}
    assert imaged == {component["sample_id"]}


# --------------------------------------------------------------------------------------
# validation
# --------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def validate():
    from linkml.validator import Validator
    from linkml.validator.plugins import JsonschemaValidationPlugin

    validator = Validator(str(SCHEMA), validation_plugins=[JsonschemaValidationPlugin(closed=True)])
    return lambda record: [r.message for r in validator.validate(record, "Dataset").results]


def test_validator_accepts_either_way_of_naming_the_reconstruction(validate):
    record = ts026()
    assert validate(record) == []
    first, second = record["annotation_file_reconstruction_associations"][:2]
    del first["alignment_id"], first["voxel_spacing"]
    del second["tomogram_id"]
    assert validate(record) == []


def test_validator_rejects_an_alignment_with_no_voxel_spacing(validate):
    """The alignment gives the frame but not the size of a voxel, so the points could not be placed."""
    record = ts026()
    row = record["annotation_file_reconstruction_associations"][0]
    del row["tomogram_id"], row["voxel_spacing"]
    assert any("voxel_spacing" in message for message in validate(record))


def test_a_null_tomogram_passes_the_rule_until_nulls_are_dropped(validate):
    """The rule asks whether tomogram_id is present, and a null is. dataset_to_dict leaves unset
    fields out, so a Dataset written that way is checked properly."""
    record = ts026()
    row = record["annotation_file_reconstruction_associations"][0]
    row["tomogram_id"] = None
    del row["alignment_id"], row["voxel_spacing"]
    assert validate(record) == []
    messages = validate(dataset_to_dict(model.Dataset(**record)))
    assert any("alignment_id" in message for message in messages)


def test_validator_rejects_a_file_with_no_reconstruction(validate):
    record = ts026()
    row = record["annotation_file_reconstruction_associations"][0]
    del row["tomogram_id"], row["alignment_id"]
    assert any("alignment_id" in message for message in validate(record))
    # The Pydantic models do not carry the schema's rules, so they let the same record through.
    model.Dataset(**record)


@pytest.mark.parametrize("collection, slot", [
    ("spatial_annotations", "id"),
    ("spatial_annotations", "object_name"),
    ("annotation_shapes", "id"),
    ("annotation_shapes", "annotation_id"),
    ("annotation_shapes", "shape_type"),
    ("annotation_shape_file_associations", "shape_id"),
    ("annotation_shape_file_associations", "file_id"),
    ("annotation_file_reconstruction_associations", "file_id"),
    ("spatial_annotation_person_associations", "annotation_id"),
    ("spatial_annotation_person_associations", "person_id"),
])
def test_pydantic_requires(collection, slot):
    record = ts026()
    del record[collection][0][slot]
    with pytest.raises(ValidationError, match=rf"{collection}\.0\.{slot}\n  Field required"):
        model.Dataset(**record)


def test_a_method_link_requires_its_address(validate):
    """link_url is on an object inside the annotation, so it is not in the list above."""
    record = ts026()
    del record["spatial_annotations"][0]["method_links"][0]["link_url"]
    assert any("link_url" in message for message in validate(record))
    with pytest.raises(ValidationError, match="link_url"):
        model.Dataset(**record)


def test_slots_ts026_does_not_use(validate):
    """Neither TS_026 annotation gives a state, a description or a measured confidence. The values
    here are made up to exercise the slots."""
    record = ts026()
    values = {
        "object_state": "apo",
        "object_description": "Ribosomes next to the nuclear envelope",
        "confidence_precision": {"numeric_value": 91.5, "unit": "percent"},
        "confidence_recall": {"numeric_value": 80, "unit": "percent"},
        "ground_truth_used": "author estimation",
    }
    assert not values.keys() & record["spatial_annotations"][0].keys()
    record["spatial_annotations"][0].update(values)
    assert validate(record) == []
    annotation = model.Dataset(**record).spatial_annotations[0].model_dump(exclude_none=True)
    assert {slot: annotation[slot] for slot in values} == values

    record["spatial_annotations"][0]["confidence_precision"] = 91.5
    assert any("91.5" in message for message in validate(record))


def test_one_mask_file_can_serve_two_shapes(validate):
    """Two kinds of object in one mask file, told apart by mask_label. The second shape is made up;
    TS_026 has no such file."""
    record = ts026()
    shape = {"id": "lambdaber:shape_second", "shape_type": "segmentation_mask",
             "annotation_id": "lambdaber:annotation_ts026_ribosome"}
    record["annotation_shapes"].append(shape)
    file_id = "lambdaber:file_ts026_membrane_mask_mrc"
    rows = [{"shape_id": "lambdaber:shape_ts026_membrane_mask", "file_id": file_id, "mask_label": 1},
            {"shape_id": shape["id"], "file_id": file_id, "mask_label": 2}]
    record["annotation_shape_file_associations"] = rows
    assert validate(record) == []
    written = dataset_to_dict(model.Dataset(**record))["annotation_shape_file_associations"]
    assert written == rows

    rows[1]["mask_label"] = "mitochondrion"
    assert any("mask_label" in message for message in validate(record))
    with pytest.raises(ValidationError, match="mask_label"):
        model.Dataset(**record)


@pytest.mark.parametrize("count, accepted", [(0, True), (-1, False)])
def test_object_count_may_be_zero(validate, count, accepted):
    """0 is a finding, that none were there, so it stays allowed. Not counted is no value at all."""
    record = ts026()
    record["spatial_annotations"][0]["object_count"] = count
    assert (validate(record) == []) is accepted


def test_an_annotation_may_name_a_component_of_another_sample(validate):
    """Nothing in the schema follows sample_component_id to its sample, as for any other reference
    between tables. This pins that behaviour so a change to it is noticed."""
    record = ts026()
    other = copy.deepcopy(record["samples"][0])
    other["id"] = "lambdaber:another_sample"
    record["samples"].append(other)
    record["sample_components"][0]["sample_id"] = other["id"]
    assert validate(record) == []
    model.Dataset(**record)


# --------------------------------------------------------------------------------------
# Turtle
# --------------------------------------------------------------------------------------


def test_turtle_expands_object_identifiers():
    """annotated_object comes out as the ontology's own address, for GO and for CDPO."""
    import rdflib
    from linkml.generators.pythongen import PythonGenerator
    from linkml_runtime.dumpers import rdflib_dumper
    from linkml_runtime.loaders import yaml_loader

    record = ts026()
    record["spatial_annotations"][1]["annotated_object"] = "CDPO:0000001"
    dataclasses = PythonGenerator(str(SCHEMA)).compile_module()
    dataset = yaml_loader.load_any(record, target_class=dataclasses.Dataset)
    graph = rdflib.Graph().parse(
        data=rdflib_dumper.dumps(dataset, SchemaView(str(SCHEMA))), format="turtle"
    )
    objects = {str(o) for _, p, o in graph if str(p).endswith("annotated_object")}
    assert objects == {
        "http://purl.obolibrary.org/obo/GO_0022626",
        "http://purl.obolibrary.org/obo/CDPO_0000001",
    }
