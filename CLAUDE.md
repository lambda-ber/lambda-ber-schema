# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

lambda-ber-schema is a LinkML schema project for representing structural biological imaging data and experiments. It provides a unified data model for cryo-EM, X-ray crystallography, SAXS/WAXS, and SANS techniques with rich biological context annotations.

## Key Technologies

- **LinkML**: Schema modeling language for biomedical data
- **Python**: Primary implementation language  
- **uv**: Package manager for Python dependencies

## Core Architecture

### Schema Structure
The main schema definition is located at `src/lambda_ber_schema/schema/lambda_ber_schema.yaml`. This LinkML schema uses a **relational design** with flat entity collections and explicit association tables for M:N relationships.

**Entity Tables** (flat collections in Dataset):
- **Study**: Lightweight grouping for related experiments; `database_cross_references` names its records in other archives
- **Publication**: An article describing a study, identified by DOI CURIE (`doi:10.1038/...`); linked by StudyPublicationAssociation
- **Protein**: The protein as a biological entity, identified by UniProt CURIE (`uniprot:P69905`); sequence, organism, gene, functional annotations. One row shared by every sample containing it
- **NucleicAcid**: The DNA or RNA strand as a molecular entity; `nucleic_acid_type` required. Identified by RNAcentral, RefSeq or INSDC CURIE where one exists (`rnacentral:URS000011107D`), else a `lambda:` or `pdb:` id, since most strands in structural biology are synthetic oligos. One row shared by every sample containing it
- **SmallMolecule**: The ligand, cofactor, metal ion, lipid or detergent as a chemical entity, identified by ChEBI CURIE (`CHEBI:30616`) where one exists, else `chembl.compound:`, `pubchem.compound:`, `drugbank:`, the wwPDB ligand code (`pdb.ligand:ATP`) or `lambda:`. One row shared by every sample containing it
- **Sample**: Physical samples with buffer conditions, concentration, storage details. `sample_type` is a one-word summary. Protein identity lives on Protein via SampleProteinAssociation; nucleic acid identity on NucleicAcid via SampleNucleicAcidAssociation; the full inventory lives on SampleComponent
- **SampleComponent**: One constituent of one sample, of any kind: `component_type` required, then exactly one of `protein_id`, `nucleic_acid_id`, `small_molecule_id` where an entity row exists, or `ontology_term` plus `title` for a virus particle, organelle, cell, tissue or membrane mimetic. Carries role, copy number, concentration. Has an id, so SampleComponentInteraction rows can point at it
- **ProteinConstruct**: Cloning and expression detail for one protein; links to Protein
- **SamplePreparation**: Technique-specific preparation protocols
- **Instrument**: Equipment specifications for CryoEM, XRay, SAXS instruments
- **ExperimentRun**: Data collection sessions with quality metrics
- **TiltSeries**: One cryo-ET tilt series, pointing at its ExperimentRun (`experiment_id`); a session can hold several. Tilt range, scheme, axis and dose go in its inlined `acquisition` (TiltSeriesAcquisition). Tilt images point at it with `Image2D.tilt_series_id`
- **TiltSeriesAlignment**: One alignment of a tilt series (type, method, software, producing workflow, files), with the reconstruction volume's dimensions and offsets, `x_rotation_offset`, `tilt_offset` and a 4×4 `affine_transformation_matrix`. Tomograms name theirs in `Tomogram.alignment_id`
- **SpatialAnnotation**: What was located in a tomogram and how: `annotated_object` (an ontology CURIE such as `GO:0022626`), `object_name`, method, confidence, and an optional `sample_component_id` saying which constituent of the sample it is
- **AnnotationShape**: One geometric representation of a SpatialAnnotation (points, mask, mesh); the coordinates themselves stay in its files
- **WorkflowRun**: Computational processing workflows
- **DataFile**: File metadata with checksums
- **Image/Image2D/Image3D**: Image acquisition data. **Tomogram** (`is_a: Image3D`) is a reconstruction from a tilt series, with `tilt_series_id`, `alignment_id`, `processing` and an enum `reconstruction_method`

**Association Tables** (M:N relationships):
- **StudySampleAssociation**, **StudyExperimentAssociation**, **StudyWorkflowAssociation**
- **ExperimentSampleAssociation**, **ExperimentInstrumentAssociation**, **SampleProteinAssociation** (role, copy number, residue range, observed mass, construct), **SampleNucleicAcidAssociation** (role, copy number, structural form, source method, modifications, observed mass)
- **SampleComponentInteraction**: subject component → object component within one sample, with `interaction_type` (binds, inhibits, is_coordinated_by, base_pairs_with, embedded_in, ...), `interaction_status` (designed, expected, observed, not_observed), stoichiometry, sites, affinity, evidence. Both ends are SampleComponent rows
- **WorkflowExperimentAssociation**, **WorkflowInputAssociation**, **WorkflowOutputAssociation**
- **TiltSeriesAlignmentParameters**: the per-tilt rows of one alignment (in-plane shift, `in_plane_rotation`, `volume_x_rotation`, `alignment_tilt_angle`), keyed by `alignment_id` and `tilt_index` (the same numbering as `Image2D.tilt_index`). No `id`
- **SpatialAnnotationPersonAssociation** (role, author position, `primary_author`), **AnnotationShapeFileAssociation** (shape → file, with `mask_label`), **AnnotationFileReconstructionAssociation** (annotation file → the tomogram, or the alignment and voxel spacing, whose coordinates it uses)

**Supporting classes**: MolecularComposition, BufferComposition, StorageConditions, ExperimentalConditions, etc.

### PDB loader coverage
`src/lambda_ber_schema/loaders/pdb_field_map.yaml` gives every field the RCSB Data API can return (listed in `pdb_rcsb_fields.json`, from RCSB's own JSON schemas) a disposition: the schema slot it goes to, a generic metric, or why it is not carried (derived, reference data, bookkeeping, ...). `tests/loaders/test_pdb_coverage.py` fails if a field is unclassified or if a value marked as carried is missing from the loader's output for the captured entries in `tests/loaders/fixtures/pdb/`. When RCSB adds fields, refresh `pdb_rcsb_fields.json` and classify them. `uv run lambda-ber-schema etl pdb-coverage <entry>` reports coverage for a live entry.

### CryoET Data Portal loader coverage
`src/lambda_ber_schema/loaders/cryoet_portal_field_map.yaml` does the same for the Biohub CryoET Data Portal's API, whose fields and schema names are listed in `cryoet_portal_fields.json`. The loader builds its queries and its `additional_properties` from the map. `tests/loaders/test_cryoet_portal.py` fails if a field has no entry, if a `cdp:` mapping in the schema names something the portal's schema lacks, or if a mapping and the map disagree. Refresh with `uv run python scripts/import_cryoet_portal_examples.py --refresh-fields`. `Dataset-cryoet-pombe-ts026.yaml` is hand-made and is compared with the loader's output: do not overwrite it with the loader's.

### Generated Assets
The `assets/` directory contains auto-generated outputs from the LinkML schema:
- Python dataclasses (`lambda_ber_schema.py`)
- JSON Schema validation (`jsonschema/`)
- Documentation (`docs/`)
- Multiple serialization formats (GraphQL, OWL, SHACL, etc.)

## Development Commands

### Schema Generation
Generate all downstream artifacts from the LinkML schema:
```bash
make gen-project
```
Use the `make` (or `just`) target rather than calling `gen-project` directly: it also reads `config.yaml`, and runs `scripts/rename_duplicate_sql_columns.py`, which renames the parent-link columns LinkML adds where they clash with one of ours (`Protein_id` and `protein_id`, linkml/linkml#4389). Without that step the SQL does not load into SQLite.

### Testing
Run all tests including schema validation and example validation:
```bash
make test
```
This runs:
1. `gen-project` to regenerate artifacts
2. `linkml-run-examples` to validate all examples in `tests/data/valid/`

### Schema Validation
Validate the schema against LinkML metamodel:
```bash
uv run linkml-lint src/lambda_ber_schema/schema/lambda_ber_schema.yaml
```

### Data Validation
Validate data files against the schema:
```bash
uv run linkml-validate -s src/lambda_ber_schema/schema/lambda_ber_schema.yaml <data_file>
```

### RO-Crate Validation
Validate an `ro-crate-metadata.json` (or a crate directory) against the LAMBDA Core RO-Crate profile:
```bash
uv run lambda-ber-schema rocrate validate <crate_or_metadata_file>
# or: make validate-rocrate CRATE=<crate_or_metadata_file>
```
`linkml-validate` does not work on a crate. The checker lives in `src/lambda_ber_schema/rocrate/validation.py` and runs three layers: document shape (JSON Schema), per-entity closed-class checks dispatched on `@type`, and cross-entity graph rules. `tests/test_rocrate_profile.py` runs the same checker over the fixtures in `tests/data/rocrate/` and over any `tests/data/raw/*/ro-crate-metadata.json` that ships beside its payload. The JSON Schema it needs is generated by `make gen-rocrate`, which writes it to both `assets/rocrate/jsonschema/` and `src/lambda_ber_schema/schema/` so an installed package works without the `linkml` generators.

### Python Environment
Install development dependencies:
```bash
uv sync --dev
```

Run the main entry point:
```bash
uv run lambda-ber-schema
```

## Project Structure

- `src/lambda_ber_schema/schema/lambda_ber_schema.yaml` - Main LinkML schema definition
- `assets/` - Generated artifacts (Python, docs, JSON Schema, etc.)
- `docs/spec.md` - Comprehensive specification for BER structural biology data
- `docs/background.md` - Research on current structural biology data systems
- `tests/data/valid/` - Valid example files for testing
- `pyproject.toml` - Python project configuration with LinkML dependencies
- `Makefile` - Build automation with test targets

## Important Schema Design Decisions

### Date/Time Handling
All date and datetime fields use `string` type rather than strict date/datetime types to avoid validation issues with different formats. This is more forgiving for real-world data.

### Required Fields
Each major class has minimal required fields to ensure data integrity:
- **Protein**: `id` only (use the UniProt CURIE); `uniprot_id` and `protein_name` are recommended, not required, so a row seeded from an accession can be enriched later
- **ProteinConstruct**: `construct_id`. Set `protein_id` whenever the dataset carries the Protein row; use `uniprot_id` alone only when it does not. Where both are set they must agree, and `protein_id` is the join key
- **NucleicAcid**: `id` and `nucleic_acid_type`; `nucleic_acid_name` is recommended. A duplex of two different strands is two rows; a self-complementary duplex is one row with `copy_number: 2` on the association
- **SmallMolecule**: `id` only (use the ChEBI CURIE); `small_molecule_name` is recommended
- **SampleComponent**: `id`, `sample_id`, `component_type`. Exactly one of `protein_id`, `nucleic_acid_id`, `small_molecule_id` when the type has an entity table
- **SampleComponentInteraction**: `sample_id`, `subject_id`, `object_id`, `interaction_type`. Read subject to object as the type is worded. No `id`: it is an association table like the others, so nothing can point at an interaction row; giving it one later would be a breaking change
- **Sample**: `sample_code`, `sample_type`
- **SamplePreparation**: `preparation_type`, `sample_id`
- **Instrument**: `instrument_code`
- **ExperimentRun**: `experiment_code`, `technique`
- **TiltSeries**: `id`, `experiment_id`
- **TiltSeriesAlignment**: `id`, `tilt_series_id`
- **TiltSeriesAlignmentParameters**: `alignment_id`, `tilt_index`. One row per pair
- **SpatialAnnotation**: `id`, `object_name`; `annotated_object` is recommended
- **AnnotationShape**: `id`, `annotation_id`, `shape_type`
- **AnnotationFileReconstructionAssociation**: `file_id` and at least one of `tomogram_id`, `alignment_id`; with no `tomogram_id`, `voxel_spacing` is required too
- **WorkflowRun**: `workflow_code`, `workflow_type`, `software_name`
- **DataFile**: `file_name`, `file_format`
- **Image** (and Tomogram): `file_name`

Note: Relationships (sample↔experiment, experiment↔instrument, etc.) are handled via association tables, not direct FK fields on entities.

### Relational Design
All entity collections live directly in Dataset as flat lists (`inlined_as_list: true`). M:N relationships are modeled via explicit association tables that can carry relationship metadata (e.g., sample's role in an experiment).

### Numeric Types
Scientific notation in YAML (e.g., `2.0e12`) must be written as plain numbers (e.g., `2000000000000`) due to LinkML's JSON Schema generation.

### Enumerations
The schema includes comprehensive enums for controlled vocabularies:
- Sample types, concentration units, temperature units
- Preparation types, grid types, vitrification methods
- Instrument status, detector types, X-ray sources
- Techniques, processing status, workflow types
- File formats, data types, collection modes

## Testing Examples

The `tests/data/valid/` directory contains comprehensive examples covering all schema classes:
- Full datasets with complete workflows (Dataset-berkeley-tfiid.yaml, Dataset-integrative.yaml)
- Individual class examples for all major entities
- Berkeley Lab / ALS beamline-specific examples
- Examples demonstrating association tables for M:N relationships

## Common Pitfalls to Avoid

1. **Don't use scientific notation** in YAML files - write out full numbers
2. **Don't use strict datetime formats** - use strings for dates
3. **Use association tables** for M:N relationships (not direct FK fields on entities)
4. **Include all required fields** even in minimal examples
5. **Use proper enum values** from the defined permissible_values
6. **Write UniProt accessions as CURIEs** (`uniprot:P69905`) for `Protein.id`, `Protein.uniprot_id`, and new `protein_id` values in functional annotations; the bare form is only tolerated in `ProteinAnnotation.protein_id` for older data
7. **Keep per-preparation nucleic acid facts on the association**: whether a strand is paired (`structural_form`), how it was made (`source_method`), and labels or backbone chemistry (`modifications`) belong on `SampleNucleicAcidAssociation`, not on `NucleicAcid`
8. **SampleComponent and the biopolymer associations coexist**: a protein or strand in a sample may have both a SampleComponent row (the inventory entry and the handle an interaction points at) and an association row (the per-preparation detail). Where `role` or `copy_number` is set on both, they must agree. A dataset with no interactions may carry the associations alone
9. **Ligands are SmallMolecule rows, not strings**: `Sample.ligand` and `MolecularComposition.ligands` remain as facility display text; the structured form is a SampleComponent of type `small_molecule` pointing at a SmallMolecule, with a SampleComponentInteraction saying what it binds
10. **Name an instrument's class when it uses subclass fields**: an entry in `Dataset.instruments` with `CryoEMInstrument`, `XRayInstrument`, `NMRInstrument`, `SAXSInstrument`, `SANSInstrument` or `BeamlineInstrument` fields needs `instrument_type: <ClassName>`, or it loads as a plain `Instrument` and `make test` rejects the fields. Code building the objects need not set it. Keep `instrument_type` a schema-wide slot, not an attribute: LinkML's Python generator mishandles attribute type designators (linkml/linkml#2107). After adding an Instrument subclass, regenerate `src/lambda_ber_schema/pydantic.py`: `Dataset.instruments` is a union of the subclasses generated from the schema, and `tests/test_instrument_subclasses.py` fails until the committed copy includes the new one. The RO-Crate profile accepts each subclass as an instrument `@type` (`lambda:CryoEMInstrument`): add the new one to `INSTRUMENT_KINDS` in `src/lambda_ber_schema/rocrate/validation.py`, or `tests/test_rocrate_profile.py` fails. Serialize a Dataset with `dataset_to_dict()` from `loaders/base.py`, which keeps subclass fields
11. **Values with no named slot go in `additional_metrics` / `additional_properties`**, each keyed by the source item it came from (`mmCIF:_refine.B_iso_max`). Use them only after checking no named slot fits
12. **Name an image's class when it uses subclass fields**: an entry in `Dataset.images` with `Micrograph`, `Movie`, `Tomogram` or other subclass fields needs `image_type: <ClassName>`, the same rule and the same reasons as `instrument_type` in pitfall 10. After adding an Image subclass, regenerate `src/lambda_ber_schema/pydantic.py` (`make gen-pydantic`); `tests/test_image_subclasses.py` fails until `Dataset.images` admits it
13. **Tilt values live in one place**: for a run with TiltSeries rows, put tilt range, scheme, axis and dose on `TiltSeries.acquisition`, not on the ExperimentRun as well. The flat ExperimentRun tilt fields are for a run described without TiltSeries rows. A run with one tilt series may repeat them, and then the two must agree; a run with several tilt series leaves them unset, since no single value fits
14. **Matrices are named cells, not lists**: write a matrix as an inlined `Matrix4x4` or `Matrix2x2` with every cell set (`m11`, `m12`, … row then column), converting a source's nested list row by row. Don't model a new matrix as a multivalued float slot or with the LinkML `array:` extension: the Turtle and SQL outputs lose a list's order and repeated values, and `make test`'s dataclass loader rejects arrays (linkml/linkml#4375). Revisit once that is fixed
15. **A located object is not a protein annotation**: the GO term in `SpatialAnnotation.annotated_object` classifies what was found in the image. Don't copy it into `ProteinAnnotation`, and don't create a Protein row unless the object is a protein. Use `sample_component_id` to tie the object to the sample's inventory; the component must belong to the imaged sample, which nothing in the schema checks
16. **The Pydantic models do not enforce a class's `rules:`**: they check required slots, types and enum values, but build a `SampleComponent` of type `protein` with no `protein_id`, or an `AnnotationFileReconstructionAssociation` with neither `tomogram_id` nor `alignment_id`, without complaint. Before trusting data built in Python, serialize it with `dataset_to_dict()` and run `linkml-validate` on the result. Don't write unset fields out as null: the rules count a null `tomogram_id` as present
