"""Image subclasses in collections typed Image, and the cryo-ET entities (issue #151).

``Dataset.images`` is typed ``Image``. The ``image_type`` designator is what lets an entry there be
a ``Tomogram`` or ``Micrograph`` and keep that subclass's fields, as ``instrument_type`` does for
``Dataset.instruments`` (#128). These tests pin it in the Pydantic models the loaders build and in
the Python dataclasses plus RDF dump that ``linkml-run-examples`` (``make test``) uses, and check
how the TS_026 example ties a tilt series, its alignment and its tomogram together.
"""

from __future__ import annotations

import typing
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView
from pydantic import ValidationError

from lambda_ber_schema import pydantic as model

REPO = Path(__file__).resolve().parent.parent
SCHEMA = REPO / "src" / "lambda_ber_schema" / "schema" / "lambda_ber_schema.yaml"
TS026 = REPO / "tests" / "data" / "valid" / "Dataset-cryoet-pombe-ts026.yaml"

#: Image and every subclass, read from the schema so a new subclass is covered automatically.
IMAGE_CLASSES = sorted(SchemaView(str(SCHEMA)).class_descendants("Image"))


def ts026() -> dict:
    return yaml.safe_load(TS026.read_text(encoding="utf-8"))


def tomogram_record(record: dict) -> dict:
    (tomogram,) = [i for i in record["images"] if i.get("image_type") == "Tomogram"]
    return tomogram


# --------------------------------------------------------------------------------------
# schema shape
# --------------------------------------------------------------------------------------


def test_designator_is_a_schema_wide_slot():
    """Kept out of Image's attributes for the reason instrument_type is (linkml/linkml#2107)."""
    view = SchemaView(str(SCHEMA))
    assert "image_type" in view.schema.slots
    assert view.get_slot("image_type").designates_type
    assert "image_type" not in (view.get_class("Image").attributes or {})
    assert "image_type" in view.get_class("Image").slots


def test_tomogram_narrows_reconstruction_method_to_the_enum():
    view = SchemaView(str(SCHEMA))
    assert view.induced_slot("reconstruction_method", "Image3D").range == "string"
    assert (
        view.induced_slot("reconstruction_method", "Tomogram").range
        == "TomogramReconstructionMethodEnum"
    )


# --------------------------------------------------------------------------------------
# Pydantic, as the loaders use it
# --------------------------------------------------------------------------------------


@pytest.mark.parametrize("class_name", IMAGE_CLASSES)
def test_objects_built_in_code_name_their_own_class(class_name):
    image = getattr(model, class_name)(id=f"lambdaber:{class_name}", file_name="x.mrc")
    assert image.image_type == class_name


def test_pydantic_dataset_images_admits_every_subclass():
    """Stale only if pydantic.py was not rebuilt after adding an Image subclass."""

    def class_names(annotation) -> set[str]:
        args = typing.get_args(annotation)
        if not args:
            return {annotation.__name__} if isinstance(annotation, type) else set()
        return set().union(*(class_names(a) for a in args))

    admitted = class_names(model.Dataset.model_fields["images"].annotation)
    missing = sorted(set(IMAGE_CLASSES) - admitted)
    assert not missing, (
        f"Dataset.images does not admit {missing}; regenerate src/lambda_ber_schema/pydantic.py"
    )


def test_ts026_loads_its_tomogram_and_tilt_image_with_their_classes():
    dataset = model.Dataset(**ts026())
    by_class = {type(i).__name__: i for i in dataset.images}
    assert set(by_class) == {"Tomogram", "Micrograph"}

    tomogram = by_class["Tomogram"]
    assert tomogram.reconstruction_method == model.TomogramReconstructionMethodEnum.wbp
    assert tomogram.processing == model.TomogramProcessingEnum.raw
    assert tomogram.voxel_size.numeric_value == 13.48

    assert by_class["Micrograph"].tilt_index == 22


def test_ts026_links_tilt_series_alignment_and_tomogram():
    """Every reference in the cryo-ET chain resolves to a row in the same dataset."""
    dataset = model.Dataset(**ts026())
    runs = {r.id for r in dataset.experiment_runs}
    files = {f.id for f in dataset.data_files}
    workflows = {w.id for w in dataset.workflow_runs}

    (series,) = dataset.tilt_series
    assert series.experiment_id in runs
    assert series.file_id in files
    assert series.dimensions_z.numeric_value == 44

    (alignment,) = dataset.tilt_series_alignments
    assert alignment.tilt_series_id == series.id
    assert alignment.workflow_id in workflows
    assert set(alignment.file_ids) <= files

    tilt_series_images = {"lambdaber:tomogram_ts026_raw", "lambdaber:tilt_ts026_z22"}
    checked = {i.id for i in dataset.images} & tilt_series_images
    assert checked == tilt_series_images, "the example's tilt-series images were renamed"
    for image in dataset.images:
        if image.id in tilt_series_images:
            assert image.tilt_series_id == series.id
    assert tomogram_record(ts026())["alignment_id"] == alignment.id


def test_ts026_records_tilt_values_once():
    """With a TiltSeries row, the tilt values live on its acquisition, not also on the run."""
    record = ts026()
    (run,) = record["experiment_runs"]
    tilt_fields = set(model.TiltSeriesAcquisition.model_fields) - {"description"}
    assert not tilt_fields & set(run)


def test_dataset_round_trips_the_tomogram():
    dumped = model.Dataset(**ts026()).model_dump(exclude_none=True, mode="json")
    assert tomogram_record(dumped)["processing"] == "raw"
    reloaded = model.Dataset(**dumped)
    assert {type(i).__name__ for i in reloaded.images} == {"Tomogram", "Micrograph"}


def test_pydantic_without_the_designator_picks_a_class_by_fit():
    """Pydantic does not reject a record without image_type; it picks a class the fields fit.

    Dataset.images is a plain union (no discriminator), so a tomogram with tomogram-only fields
    still loads as a Tomogram, but the tilt image, whose fields all exist on Image2D, comes back
    as an Image2D rather than a Micrograph. Only the dataclass layer (make test) rejects such
    records. This pins that behaviour so a change to it is noticed.
    """
    record = ts026()
    for image in record["images"]:
        del image["image_type"]
    classes = {i.id: type(i).__name__ for i in model.Dataset(**record).images}
    assert classes == {
        "lambdaber:tomogram_ts026_raw": "Tomogram",
        "lambdaber:tilt_ts026_z22": "Image2D",
    }


def test_pydantic_rejects_a_free_text_reconstruction_method_on_a_tomogram():
    record = ts026()
    tomogram_record(record)["reconstruction_method"] = "weighted back-projection"
    with pytest.raises(ValidationError, match="reconstruction_method"):
        model.Dataset(**record)


@pytest.mark.parametrize("quality", [0, 6])
def test_tilt_series_quality_is_one_to_five(quality):
    record = ts026()
    record["tilt_series"][0]["tilt_series_quality"] = quality
    with pytest.raises(ValidationError, match="tilt_series_quality"):
        model.Dataset(**record)


def test_tilt_series_requires_its_experiment_run():
    record = ts026()
    del record["tilt_series"][0]["experiment_id"]
    with pytest.raises(ValidationError, match="experiment_id"):
        model.Dataset(**record)


# --------------------------------------------------------------------------------------
# Python dataclasses and RDF, as linkml-run-examples uses them
# --------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def dataclasses():
    from linkml.generators.pythongen import PythonGenerator

    return PythonGenerator(str(SCHEMA)).compile_module()


def test_dataclasses_load_and_dump_rdf_without_a_stray_slot(dataclasses):
    from linkml_runtime.dumpers import rdflib_dumper
    from linkml_runtime.loaders import yaml_loader

    dataset = yaml_loader.load(str(TS026), target_class=dataclasses.Dataset)
    classes = sorted(type(i).__name__ for i in dataset.images)
    assert classes == ["Micrograph", "Tomogram"]
    assert not any(hasattr(i, "unknown_image_type") for i in dataset.images)

    turtle = rdflib_dumper.dumps(dataset, SchemaView(str(SCHEMA)))
    assert "Tomogram" in turtle
    assert "fiducial_alignment_status" in turtle


def test_dataclasses_reject_tomogram_fields_without_the_designator(dataclasses):
    from linkml_runtime.loaders import yaml_loader

    # The dataclass layer loads the entry as a plain Image, whose generated __init__ has no
    # parameter for a Tomogram field, so Python raises TypeError; that is what makes
    # linkml-run-examples (make test) reject a record that forgot to name its class.
    record = ts026()
    del tomogram_record(record)["image_type"]
    with pytest.raises(TypeError, match="unexpected keyword argument"):
        yaml_loader.load_any(record, target_class=dataclasses.Dataset)
