"""Tilt-series alignment parameters (issue #152).

``TiltSeriesAlignment`` carries the volume, offsets and 4x4 affine matrix of a Biohub CryoET Data
Portal ``Alignment``, and ``TiltSeriesAlignmentParameters`` its per-section parameters, one row per
image. Matrices are ``Matrix4x4`` / ``Matrix2x2`` with one named slot per cell, because a list of
floats loses order and repeated values in the Turtle and SQL outputs. These tests pin that design and
check the TS_026 example against the portal's own alignment metadata, copied in
``src/docs/background/czi-cryoet-examples/alignment.yaml``.
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView
from pydantic import ValidationError

from lambda_ber_schema import pydantic as model

REPO = Path(__file__).resolve().parent.parent
SCHEMA = REPO / "src" / "lambda_ber_schema" / "schema" / "lambda_ber_schema.yaml"
TS026 = REPO / "tests" / "data" / "valid" / "Dataset-cryoet-pombe-ts026.yaml"
PORTAL_ALIGNMENT = (
    REPO / "src" / "docs" / "background" / "czi-cryoet-examples" / "alignment.yaml"
)


def ts026() -> dict:
    return yaml.safe_load(TS026.read_text(encoding="utf-8"))


def portal() -> dict:
    return yaml.safe_load(PORTAL_ALIGNMENT.read_text(encoding="utf-8"))


def cells(matrix: dict, size: int) -> list[list[float]]:
    """A Matrix4x4 / Matrix2x2 record back as the nested row lists the portal writes."""
    return [[matrix[f"m{i}{j}"] for j in range(1, size + 1)] for i in range(1, size + 1)]


# --------------------------------------------------------------------------------------
# schema shape
# --------------------------------------------------------------------------------------


@pytest.mark.parametrize("class_name, size", [("Matrix4x4", 4), ("Matrix2x2", 2)])
def test_matrix_has_one_required_float_per_cell(class_name, size):
    view = SchemaView(str(SCHEMA))
    expected = {f"m{i}{j}" for i in range(1, size + 1) for j in range(1, size + 1)}
    assert set(view.class_slots(class_name)) == expected
    for name in expected:
        slot = view.induced_slot(name, class_name)
        assert slot.range == "float"
        assert slot.required
        assert not slot.multivalued


def test_per_tilt_rows_have_no_id_and_are_keyed_by_alignment_and_tilt_index():
    view = SchemaView(str(SCHEMA))
    slots = view.class_slots("TiltSeriesAlignmentParameters")
    assert "id" not in slots
    for key in ("alignment_id", "tilt_index"):
        assert view.induced_slot(key, "TiltSeriesAlignmentParameters").required
    assert view.induced_slot("alignment_id", "TiltSeriesAlignmentParameters").range == (
        "TiltSeriesAlignment"
    )


def test_alignment_tilt_angle_is_not_the_image_tilt_angle_slot():
    """The refined or alignment angle must not share a slot, and so an RDF predicate, with the
    nominal Image2D.tilt_angle."""
    view = SchemaView(str(SCHEMA))
    assert "tilt_angle" not in view.class_slots("TiltSeriesAlignmentParameters")
    assert "alignment_tilt_angle" in view.class_slots("TiltSeriesAlignmentParameters")


# --------------------------------------------------------------------------------------
# TS_026 against the portal's alignment metadata
# --------------------------------------------------------------------------------------


def test_ts026_alignment_values_match_the_portal():
    (alignment,) = ts026()["tilt_series_alignments"]
    source = portal()
    for axis in "xyz":
        assert alignment[f"volume_dimension_{axis}"] == {
            "numeric_value": source["volume_dimension"][axis],
            "unit": "Angstroms",
        }
        assert alignment[f"volume_offset_{axis}"]["numeric_value"] == source["volume_offset"][axis]
    assert alignment["x_rotation_offset"]["numeric_value"] == source["x_rotation_offset"]
    assert alignment["tilt_offset"]["numeric_value"] == source["tilt_offset"]
    assert cells(alignment["affine_transformation_matrix"], 4) == source[
        "affine_transformation_matrix"
    ]


def test_ts026_volume_dimensions_are_angstroms():
    """The portal's class text says voxels; the values are the tomogram's voxels times its spacing."""
    record = ts026()
    (alignment,) = record["tilt_series_alignments"]
    (tomogram,) = [i for i in record["images"] if i.get("image_type") == "Tomogram"]
    spacing = tomogram["voxel_size"]["numeric_value"]
    for axis in "xyz":
        voxels = tomogram[f"dimensions_{axis}"]["numeric_value"]
        assert alignment[f"volume_dimension_{axis}"]["numeric_value"] == pytest.approx(
            voxels * spacing
        )


def test_ts026_per_tilt_rows_match_the_portal_row_for_row():
    """Compared with a tolerance far below the portal's printed precision, so that rewriting a number
    (7.8234459018999996 as 7.8234459019) does not fail the test but a changed value does."""

    def same(value):
        return pytest.approx(value, rel=1e-12, abs=1e-12)

    rows = ts026()["tilt_series_alignment_parameters"]
    sections = portal()["per_section_alignment_parameters"]
    assert len(rows) == len(sections)
    for row, section in zip(rows, sections, strict=True):
        assert row["tilt_index"] == section["z_index"]
        for slot, source, unit in [
            ("x_offset", "x_offset", "Angstroms"),
            ("y_offset", "y_offset", "Angstroms"),
            ("volume_x_rotation", "volume_x_rotation", "degrees"),
            ("alignment_tilt_angle", "tilt_angle", "degrees"),
        ]:
            assert row[slot]["numeric_value"] == same(section[source]), (row["tilt_index"], slot)
            assert row[slot]["unit"] == unit
        rotation = cells(row["in_plane_rotation"], 2)
        for ours, theirs in zip(rotation, section["in_plane_rotation"], strict=True):
            assert ours == same(theirs), (row["tilt_index"], "in_plane_rotation")


def test_ts026_has_one_row_per_stack_image_and_every_row_resolves():
    dataset = model.Dataset(**ts026())
    (series,) = dataset.tilt_series
    alignments = {a.id for a in dataset.tilt_series_alignments}
    rows = dataset.tilt_series_alignment_parameters

    indexes = [r.tilt_index for r in rows]
    assert len(indexes) == len(set(indexes)), "two rows for one (alignment, tilt_index)"
    # TiltSeries.dimensions_z is the depth of the image stack, 44 images here (not the tomogram's
    # 1000 voxels). The portal's z_index is the zero-based position in that stack, and its alignment
    # has one section per image, so the indexes run 0-43 with no gaps.
    assert sorted(indexes) == list(range(int(series.dimensions_z.numeric_value)))
    assert {r.alignment_id for r in rows} <= alignments


def test_ts026_alignment_angle_differs_from_the_nominal_angle():
    """Row 22 is the 0-degree image: the alignment used 0.0, the microscope reported -0.00499939."""
    dataset = model.Dataset(**ts026())
    (row,) = [r for r in dataset.tilt_series_alignment_parameters if r.tilt_index == 22]
    (image,) = [
        i for i in dataset.images if getattr(i, "tilt_index", None) == 22 and i.tilt_series_id
    ]
    assert row.alignment_tilt_angle.numeric_value == 0.0
    assert image.tilt_angle.numeric_value == -0.00499939


# --------------------------------------------------------------------------------------
# validation, Pydantic and dataclasses
# --------------------------------------------------------------------------------------


def test_pydantic_rejects_a_matrix_missing_a_cell():
    record = ts026()
    del record["tilt_series_alignments"][0]["affine_transformation_matrix"]["m44"]
    with pytest.raises(ValidationError, match="m44"):
        model.Dataset(**record)


def test_pydantic_rejects_a_flat_list_for_a_matrix():
    record = ts026()
    record["tilt_series_alignment_parameters"][0]["in_plane_rotation"] = [1.0, 0.0, 0.0, 1.0]
    with pytest.raises(ValidationError, match="in_plane_rotation"):
        model.Dataset(**record)


@pytest.mark.parametrize("key", ["alignment_id", "tilt_index"])
def test_pydantic_requires_the_row_key(key):
    record = ts026()
    del record["tilt_series_alignment_parameters"][0][key]
    with pytest.raises(ValidationError, match=key):
        model.Dataset(**record)


def test_pydantic_rejects_a_negative_tilt_index():
    record = ts026()
    record["tilt_series_alignment_parameters"][0]["tilt_index"] = -1
    with pytest.raises(ValidationError, match="tilt_index"):
        model.Dataset(**record)


@pytest.fixture(scope="module")
def dataclasses():
    from linkml.generators.pythongen import PythonGenerator

    return PythonGenerator(str(SCHEMA)).compile_module()


def test_dataclasses_reject_a_matrix_missing_a_cell(dataclasses):
    from linkml_runtime.loaders import yaml_loader

    record = ts026()
    del record["tilt_series_alignment_parameters"][0]["in_plane_rotation"]["m22"]
    with pytest.raises(ValueError, match="m22"):
        yaml_loader.load_any(record, target_class=dataclasses.Dataset)


def test_turtle_keeps_every_cell_including_repeated_values(dataclasses):
    """The reason for named cells: an identity matrix repeats 0.0 and 1.0, and a rotation matrix
    repeats its cosine. A list slot would come out of the RDF dump as a set of distinct values."""
    import rdflib
    from linkml_runtime.dumpers import rdflib_dumper
    from linkml_runtime.loaders import yaml_loader

    record = ts026()
    record["tilt_series_alignment_parameters"] = record["tilt_series_alignment_parameters"][:1]
    dataset = yaml_loader.load_any(copy.deepcopy(record), target_class=dataclasses.Dataset)
    graph = rdflib.Graph().parse(
        data=rdflib_dumper.dumps(dataset, SchemaView(str(SCHEMA))), format="turtle"
    )

    def local(term) -> str:
        return str(term).rsplit("/", 1)[-1].rsplit("#", 1)[-1]

    def matrix_cells(slot: str) -> dict[str, float]:
        matrices = [o for _, p, o in graph if local(p) == slot]
        assert len(matrices) == 1, f"expected one {slot} in the graph, found {len(matrices)}"
        return {
            local(p): float(v)
            for p, v in graph.predicate_objects(matrices[0])
            if isinstance(v, rdflib.Literal)
        }

    affine = matrix_cells("affine_transformation_matrix")
    assert len(affine) == 16
    assert cells(affine, 4) == portal()["affine_transformation_matrix"]

    rotation = matrix_cells("in_plane_rotation")
    assert len(rotation) == 4
    assert rotation["m11"] == rotation["m22"]


def test_two_alignments_of_one_tilt_series_keep_their_own_rows(dataclasses):
    """tilt_index repeats across alignments, so a row is found by alignment_id and tilt_index
    together. Both loaders and the Turtle output must keep the two sets apart."""
    import rdflib
    from linkml_runtime.dumpers import rdflib_dumper
    from linkml_runtime.loaders import yaml_loader

    record = ts026()
    first = record["tilt_series_alignments"][0]
    second = copy.deepcopy(first)
    second["id"] = "lambdaber:alignment_ts026_second"
    record["tilt_series_alignments"].append(second)

    first_rows = record["tilt_series_alignment_parameters"][:3]
    second_rows = copy.deepcopy(first_rows)
    for row in second_rows:
        row["alignment_id"] = second["id"]
        row["x_offset"]["numeric_value"] += 1.0
    record["tilt_series_alignment_parameters"] = first_rows + second_rows
    expected = {
        (row["alignment_id"], row["tilt_index"]): row["x_offset"]["numeric_value"]
        for row in first_rows + second_rows
    }
    assert len(expected) == 6

    dataset = yaml_loader.load_any(copy.deepcopy(record), target_class=dataclasses.Dataset)
    for loaded in (model.Dataset(**record), dataset):
        assert len(loaded.tilt_series_alignments) == 2
        assert {a.tilt_series_id for a in loaded.tilt_series_alignments} == {
            first["tilt_series_id"]
        }
        rows = loaded.tilt_series_alignment_parameters
        assert len(rows) == 6
        assert {
            (str(r.alignment_id), r.tilt_index): r.x_offset.numeric_value for r in rows
        } == expected

    view = SchemaView(str(SCHEMA))
    graph = rdflib.Graph().parse(data=rdflib_dumper.dumps(dataset, view), format="turtle")
    row_class = rdflib.URIRef(view.get_uri("TiltSeriesAlignmentParameters", expand=True))
    in_graph = {}
    for row in graph.subjects(rdflib.RDF.type, row_class):
        values = {str(p).rsplit("/", 1)[-1]: o for p, o in graph.predicate_objects(row)}
        offset = {
            str(p).rsplit("/", 1)[-1]: o for p, o in graph.predicate_objects(values["x_offset"])
        }
        key = (str(values["alignment_id"]), int(values["tilt_index"]))
        in_graph[key] = float(offset["numeric_value"])
    assert in_graph == {
        (view.expand_curie(alignment), index): offset
        for (alignment, index), offset in expected.items()
    }


def test_a_row_naming_a_missing_alignment_still_loads(dataclasses):
    """The schema does not check that alignment_id names a row in the dataset, as it does not for
    any other reference between tables. Whoever writes the rows has to keep them consistent. This
    pins that behaviour so a change to it is noticed."""
    from linkml_runtime.loaders import yaml_loader

    record = ts026()
    missing = "lambdaber:no_such_alignment"
    record["tilt_series_alignment_parameters"][0]["alignment_id"] = missing
    assert missing not in {a["id"] for a in record["tilt_series_alignments"]}

    loaded = yaml_loader.load_any(copy.deepcopy(record), target_class=dataclasses.Dataset)
    for dataset in (model.Dataset(**record), loaded):
        assert str(dataset.tilt_series_alignment_parameters[0].alignment_id) == missing
