# CryoET Data Portal import

`CryoETPortalLoader` loads one run of the [Biohub CryoET Data Portal](https://cryoetdataportal.czscience.com)
as a LAMBDA Dataset. It reads metadata from the portal's public API, needs no login, and downloads no
images. Portal data are CC0.

## Run the import

```bash
# One run, by number (241, RN-241) or by dataset and name
uv run lambda-ber-schema etl cryoet-portal --run 10000/TS_026 --output dataset.yaml

# Keep the portal's own records too, and convert them again later without the network
uv run lambda-ber-schema etl cryoet-portal --run 241 --output dataset.yaml --raw-output run-241.json
uv run lambda-ber-schema etl cryoet-portal --metadata run-241.json --output dataset.yaml

# The runs of a portal dataset
uv run lambda-ber-schema etl list cryoet-portal --dataset 10000 --limit 50
```

```python
from lambda_ber_schema.loaders import CryoETPortalLoader

result = CryoETPortalLoader().load("10000/TS_026")
result.dataset    # the LAMBDA Dataset
result.warnings   # what was left out or assumed for this run
result.raw_data   # the portal's records, for convert()
```

The portal held 36,130 runs and 1.8 million movie frames on 2026-12-16, so the loader takes one run at a
time and there is no bulk download command.

## What becomes what

| Portal | LAMBDA |
| --- | --- |
| Dataset | `Study`, one `Sample` and its `SamplePreparation`; authors, funders and publications through the study's link tables |
| Run | The `Dataset`, its one `ExperimentRun`, and `TiltSeries.run_name` |
| Tiltseries | `TiltSeries`; the microscope and camera become a `CryoEMInstrument` |
| PerSectionParameters and Frame | One `Micrograph` per image in the stack. A movie that matches no image is kept as a `Movie` |
| Alignment, PerSectionAlignmentParameters | `TiltSeriesAlignment`, `TiltSeriesAlignmentParameters` |
| Tomogram | `Tomogram` |
| Annotation, AnnotationShape, AnnotationFile | `SpatialAnnotation`, `AnnotationShape`, `DataFile` and their link tables |
| IdentifiedObject (seen in a tomogram but not located) | `ExperimentRun.additional_properties` |
| Deposition | Not a record of its own; see below |

Every field the API can return is listed in `src/lambda_ber_schema/loaders/cryoet_portal_field_map.yaml`
with the slot it goes to or the reason it is left out, and a test fails if one is missing from it. Values
with no named slot go in `additional_properties`, keyed by the portal's name for them
(`cdp:Tomogram.tomogram_version`).

## Conversion rules

- **Units.** Voltage is in volts in the portal and kV here. Defocus, resolution limits, alignment shifts
  and volume sizes stay in Angstroms, phase shift in radians, precision and recall in percent.
- **Dose.** `accumulated_dose` is the dose before the image. The portal's schema calls its own field the
  "total accumulated dose", which could mean either. Its data mean the dose before: in the first run of
  each of 117 datasets that have frames, the values are 0 for the first frame or fit frame order × exposure.
- **Zeros that mean nothing was measured.** A phase shift of 0 is left out unless a phase plate is named,
  a resolution limit of 0 is always left out, and an object count of 0 is left out when the annotation has
  no points. Each is counted in the warnings.
- **Words that mean nothing was recorded** (`not_reported`, `unknown`, `none`, `REQUIRED`, `0`) are left out
  of text fields. For the energy filter and phase plate, `none` is recorded as not present.
- **Identifiers.** `UniProtKB:P10537` becomes `uniprot:P10537`, `PDB-7BLG` becomes `pdb:7BLG`, and `CVCL_0063`
  becomes `CVCL:0063`. The portal's spelling of an object's identifier is kept beside it. An identifier that
  does not fit its slot stays in `additional_properties`. This matters for tissue: 343 of 392 portal
  datasets give a cell type there, which is not an `anatomy`.
- **Condition.** The portal's disease field goes in `Sample.condition`, because for 361 of its 392 datasets it
  holds `PATO:0000461` (normal). The rest hold a MONDO term.
- **Organism** is the portal's taxon, which can be a strain (`NCBITaxon:284812` for TS_026's yeast).
- **People.** An annotation author listed without an ORCID is taken to be the dataset author of exactly the
  same name, where that author has one.
- **Sample type.** `primary_cell_culture` and `cell_line` become `cell`, with the portal's word kept. The rest
  have the same name here.
- **Tilt scheme.** The portal's is free text, and becomes `dose_symmetric`, `bidirectional` or `linear`. The
  original words are always kept.
- **Preparation** is prose, kept as labelled paragraphs in `SamplePreparation.protocol_description`.
- **Annotation files and tomograms.** The portal ties an annotation file to an alignment and a voxel
  spacing. The loader links it to the tomograms that have both. Where there are none, it records the
  alignment and spacing.

## Depositions

A portal deposition is one submission, which can add tomograms or annotations to somebody else's dataset.
It is not a parent of the data, so it gets no record. The dataset's own deposition is listed in
`Study.database_cross_references`. Tilt series, alignments, tomograms and annotations each keep their
deposition number in `additional_properties`, and tomograms and annotations their dates and publications.

## What is not carried

- **Email addresses** of authors. The loader does not ask the API for them.
- **What only the metadata files have**: the software and file list of an alignment, and an annotation's
  version number.
- **Processing runs.** The portal names software, not runs of it, so the loader writes the names on the
  tomogram and annotation and makes no `WorkflowRun`.
- **Links between people and tomograms.** There is no table for them, so tomogram authors are kept as names.

## Shared rows and ids

Ids are built from the portal's numbers (`lambda:cryoet_portal/tomogram/621`). The study, sample,
instrument and funder rows come out the same for every run of a portal dataset, so they can be merged by id.
People are identified by ORCID where there is one. The portal sometimes spells one person's name two ways
(`Utz Ermel`, `Utz Heinrich Ermel`), so two rows with one id can differ in the name. The portal says its
numbers may change, so keep the run's name and paths when citing it.

## Saved examples and versions

`tests/data/valid/Dataset-cryoet-portal-multi-tomogram.yaml` is run 36766 as the loader writes it: two
alignments and eight tomograms at two voxel spacings. `Dataset-cryoet-pombe-ts026.yaml` is run 241 written by
hand from the portal's metadata files. A test compares the loader's version of run 241 with it and lists
every difference.

```bash
uv run python scripts/import_cryoet_portal_examples.py                  # rebuild offline
uv run python scripts/import_cryoet_portal_examples.py --refresh        # fetch both runs again
uv run python scripts/import_cryoet_portal_examples.py --refresh-fields # list the API's fields again
```

`src/lambda_ber_schema/loaders/cryoet_portal_fields.json` records the API's fields, the names in the schema
file behind it, the commit that file was read from, and the date. The schema's `cdp:` mappings are checked
against it. LinkML's SSSOM and OWL outputs leave out mappings on enum values, so those 50 of the 156 are in the
schema file and the JSON-LD output only. The loader calls the API directly and does not use the portal's `cryoet-data-portal` Python
package, so there is no package version to pin.
