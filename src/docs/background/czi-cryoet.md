# Biohub CryoET Data Portal schema: research and LAMBDA alignment

LAMBDA focuses on structural biology: connecting proteins and complexes to samples, experiments, and the workflows used to determine their structures. Cryo-electron tomography (cryoET) adds three-dimensional cellular context, imaging structures such as ribosomes, membranes, mitochondria, microtubules, and RubisCO complexes within frozen specimens. Linking LAMBDA's molecular and experimental records to cryoET images and spatial annotations could connect what a structure is with where it occurs and how it is organized in a cell. The [yeast](https://cryoetdataportal.czscience.com/datasets/10000) and [algal](https://cryoetdataportal.czscience.com/datasets/10301) examples below illustrate this opportunity.

Research date: 2026-09-15. Scope: the Biohub CryoET Data Portal metadata and API schemas, compared with this repository's current schema. This began as a design assessment. The crosswalk and loader since built from it ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)) are described in [CryoET Data Portal import](../examples/cryoet-portal-import.md). Selected public metadata and small assets were inspected as described below.

## Findings

For the separate CZII-funded interchange effort, see [TomoBabel / CETS](tomobabel-cets.md), which covers coordinate systems, processing-tool converters, spatial annotations, and their relationship to LAMBDA and the portal. How the two fit together, and which one LAMBDA follows for what, is summarized in [Relationship to TomoBabel / CETS](#relationship-to-tomobabel-cets).

The portal is a useful reference for extending LAMBDA's cryoET support. Both projects use LinkML. LAMBDA already represents acquisition parameters, instruments, preparation, workflows, movies, 3D images and, since [#151](https://github.com/lambda-ber/lambda-ber-schema/issues/151), tilt series, alignments and tomograms as their own records, and since [#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152) the alignment's volume, matrix and per-tilt parameters, and since [#153](https://github.com/lambda-ber/lambda-ber-schema/issues/153) spatial annotations. The biggest remaining opportunities are coordinate-frame conventions and a loader.

The portal's source has several distinct schema layers; “the Biohub schema” does not identify a single interchangeable serialization. The backend snapshot inspected was `a991047558b09decf1a3f323adc6b24a8e8eef54`. The local schema baseline was `cdb7221a57c7439cf371847fd6a2989d7cb71678`.

## Authoritative sources and versions

| Source | Purpose |
| --- | --- |
| [Core metadata v2.0.0](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/metadata.yaml) | LinkML classes for biological context, acquisition, reconstruction, annotations, and alignment |
| [Common definitions v2.0.0](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml) | Shared fields, units, constraints, identifier patterns, and enumerations |
| [Metadata files v2.0.0](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/metadata_files/v2.0.0/metadata_files.yaml) | JSON sidecar structures, paths, and per-section/per-movie metadata |
| [API schema](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/apiv2/schema/schema.yaml) | Relational query model; its YAML declares version 1.1.0 despite living under `apiv2` |
| [Schema README](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/README.md) | Object-store directory layout and generation workflow |
| [Portal data organization](https://chanzuckerberg.github.io/cryoet-data-portal/stable/cryoet_data_portal_docsite_data.html) | User-facing meanings of datasets, runs, depositions, and annotations |

The repository also contains core v1.1.0 and ingestion-configuration v1.0.0. Keep schema-layer versions, API generation, and client package versions distinct. Pinned source links above support reproducible inspection; this review does not establish which commit the public service currently deploys.

## Main entities and relationships

A portal **Dataset** groups data acquired from one sample type under common preparation conditions. A **Run** groups data for one physical imaging location, typically one tilt series, although mosaics can involve more. A **Deposition** records data submitted together and can include contributions to existing data. Consequently, deposition should not be treated as a strict parent folder enclosing every dataset. These are portal concepts, not exact equivalents of LAMBDA's Dataset container or a facility acquisition session. [Data organization](https://chanzuckerberg.github.io/cryoet-data-portal/stable/cryoet_data_portal_docsite_data.html)

The following is a simplified relationship view of the [API source](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/apiv2/schema/schema.yaml). Arrows indicate references/grouping, not exhaustive cardinality constraints.

```mermaid
flowchart TD
    Dataset --> Run
    Run --> Frame
    Run --> TiltSeries
    Run --> Alignment
    Run --> TomogramVoxelSpacing
    Run --> Annotation
    TiltSeries --> Alignment
    Alignment --> Tomogram
    TomogramVoxelSpacing --> Tomogram
    TomogramVoxelSpacing --> Annotation
    Annotation --> AnnotationShape
    AnnotationShape --> AnnotationFile
    AnnotationFile --> Alignment
    AnnotationFile --> TomogramVoxelSpacing
```

Supporting records include gain files, frame-acquisition files, per-section acquisition and alignment parameters, identified objects, authors, funding, and annotation-method links. `Frame` relates to movie-stack metadata; do not assume it denotes one detector exposure within a movie. The file schema explicitly describes `PerFrameMetadata` as per-movie-stack metadata. [API](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/apiv2/schema/schema.yaml), [metadata files](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/metadata_files/v2.0.0/metadata_files.yaml)

### Acquisition, reconstruction, and coordinates

- **TiltSeries**: microscope and camera configuration; accelerating voltage; pixel spacing; tilt axis, range, step, and scheme; total exposure dose (`total_flux`); binning; acquisition/alignment software; quality; and alignment status.
- **Per-section parameters**: raw tilt angle, defocus components, astigmatic angle, phase shift, and section index.
- **Alignment**: alignment type/method, reconstruction-volume dimensions and offsets, rotations, a 4×4 affine transformation, and portal-standard status. Per-section alignment includes projection offsets and an in-plane rotation matrix.
- **Tomogram**: voxel spacing, dimensions, offsets, reconstruction and processing methods/software, CTF correction, fiducial alignment status, authorship, dates, and transformation metadata.

These concepts are defined in the [core schema](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/metadata.yaml) and [common fields](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml). Preserve their relationship graph: equal voxel spacing alone does not establish that two volumes or annotation files share coordinates.

### Annotations

The schema separates the annotation's scientific meaning and provenance from its geometric representation and stored files. It records object identity/state, method, software, authors, object count, confidence, and ground-truth status. API records separate `Annotation`, `AnnotationShape`, and `AnnotationFile`; annotation files reference alignment and voxel-spacing records. A forced one-annotation-to-one-tomogram conversion could therefore lose applicability information. [Core](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/metadata.yaml), [API](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/apiv2/schema/schema.yaml)

Current shape enum values are `SegmentationMask`, `OrientedPoint`, `Point`, `InstanceSegmentation`, `InstanceSegmentationMask`, `Mesh`, `GlobalCaption`, and `AnnotationCaption`. Method types include `manual`, `automated`, `hybrid`, and `simulated`. Source formats vary by shape, including MRC/Zarr masks, STAR and other point formats, and mesh formats such as OBJ/STL/VTK/GLB. Do not interpret all source formats as uniform portal download formats. [Common definitions](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml)

Object identifiers can use GO, UniProtKB, UBERON, CHEBI, CDPO, CL, or PDB. This is broader than a protein entity: membranes, cellular structures, chemicals, and artifacts can be targets. CDPO supplies terms for support materials, contamination, fiducials, and image artifacts; its identifiers do not resolve (see [Spatial annotations](#spatial-annotations-153)). [Identifier definitions](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml), [CDPO documentation](https://chanzuckerberg.github.io/cryoet-data-portal/stable/cdpo.html)

## Real YAML examples and associated image data

### What is available in YAML?

**Yes: the backend publishes real dataset ingestion configurations in YAML.** These combine descriptive metadata with instructions for finding and converting source images and annotations. They are different from the LinkML schema definitions and from the published JSON metadata sidecars.

| Example | What it demonstrates | Browse the images |
| --- | --- | --- |
| [10000.yaml](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10000.yaml) | S. pombe cryo-FIB lamellae imaged with defocus; ribosome and fatty-acid-synthase points plus GO-labeled organelle/membrane masks | [DS-10000](https://cryoetdataportal.czscience.com/datasets/10000) |
| [10001.yaml](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10001.yaml) | Related S. pombe data acquired with a Volta phase plate; useful comparison of acquisition conditions | [DS-10001](https://cryoetdataportal.czscience.com/datasets/10001) |
| [10301.yaml](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10301.yaml) | Chlamydomonas reinhardtii lamellae; oriented points for ATP synthase, ribosomes, nucleosomes, RubisCO, and microtubules | [DS-10301](https://cryoetdataportal.czscience.com/datasets/10301) |
| [template.yaml](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/template.yaml) | Starting point for authoring ingestion configuration | Configuration template, not a biological dataset |

For instance, the following **abridged excerpt** preserves the structure and values of the ribosome entry in `10000.yaml`. Authors, dates, method details, and other required context are omitted here; use the linked full configuration for ingestion.

```yaml
annotations:
- metadata:
    annotation_ingest_id: cytosolic-ribosome-1
    annotation_object:
      id: GO:0022626
      name: cytosolic ribosome
    annotation_software: pyTOM + Keras
    ground_truth_status: true
    method_type: hybrid
    version: 1.0
  sources:
  - Point:
      columns: xyz
      file_format: csv
      glob_string: particle_lists/{run_name}_cyto_ribosomes.csv
      is_visualization_default: true
```

The same configuration uses `SemanticSegmentationMask` source entries with `file_format: mrc` and a `mask_label` to extract individual classes from a labeled volume. For example, mitochondrion (`GO:0005739`) uses label 2 and microtubule (`GO:0005874`) uses label 4. These are **source-volume labels**, not GO numeric identifiers or universal label values. Ingestion can publish an extracted object mask with shape `SegmentationMask`. The source CSV/glob paths are ingestion inputs, not public download URLs. [Full configuration](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10000.yaml)

### A concrete run: yeast TS_026, with images and annotations

Start at [run RN-241 / TS_026](https://cryoetdataportal.czscience.com/runs/241) in DS-10000. The inspected reconstruction is 960 × 928 × 1000 voxels, with metadata voxel spacing 13.48 Å, reconstructed by IMOD using weighted back projection (WBP). Its ribosome annotation reports **838 objects**; the public NDJSON file contains exactly 838 point records. The membrane annotation provides segmentation volumes. Both annotation sidecars reference the same alignment metadata as the tomogram. [Tomogram metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Tomograms/100/tomogram_metadata.json), [ribosome metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/101/cytosolic_ribosome-1.0.json), [membrane metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/114/membrane-1.0.json)

![Portal preview of yeast run TS_026, showing cryoET image data with green point overlays](czi-cryoet-examples/TS_026-preview.png)

*Unmodified portal preview for TS_026, credited to the dataset contributors. This is a representative 2D preview with selected overlays; use the linked volumes for quantitative analysis.* [Original preview](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Images/100/key-photo-snapshot.png)

| Asset | Public data | Local readable metadata |
| --- | --- | --- |
| Dataset | [JSON](https://files.cryoetdataportal.cziscience.com/10000/dataset_metadata.json) | [dataset.yaml](czi-cryoet-examples/dataset.yaml) |
| Reconstruction | [MRC, 1.78 GB](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Tomograms/100/TS_026.mrc); [OME-Zarr metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Tomograms/100/TS_026.zarr/.zattrs) | [tomogram.yaml](czi-cryoet-examples/tomogram.yaml) |
| Ribosome points | [NDJSON, 56.9 kB](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/101/cytosolic_ribosome-1.0_point.ndjson) | [ribosome.yaml](czi-cryoet-examples/ribosome.yaml) |
| Membrane mask | [MRC, 891 MB](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/114/membrane-1.0_segmentationmask.mrc); [OME-Zarr metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/114/membrane-1.0_segmentationmask.zarr/.zattrs) | [membrane.yaml](czi-cryoet-examples/membrane.yaml) |
| Alignment | [JSON](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Alignments/100/alignment_metadata.json) | [alignment.yaml](czi-cryoet-examples/alignment.yaml) |

Sizes above are decimal and rounded. **The local YAML files are complete JSON-to-YAML reserializations made for this report**, not native upstream YAML examples. Field values are unchanged, including author attribution and dates. [Provenance and checksums](czi-cryoet-examples/provenance.yaml) identify the exact retrieved payloads. The complete [point file](czi-cryoet-examples/ribosome-points.ndjson) is also included locally.

This is a reduced YAML view of the published ribosome sidecar, showing how biological identity connects to a geometry file and an alignment:

```yaml
annotation_object:
  id: GO:0022626
  name: cytosolic ribosome
method_type: hybrid
ground_truth_status: true
object_count: 838
files:
- format: ndjson
  path: 10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/101/cytosolic_ribosome-1.0_point.ndjson
  shape: Point
  is_visualization_default: true
alignment_metadata_path: 10000/TS_026/Alignments/100/alignment_metadata.json
```

The first geometry record is:

```json
{"type": "point", "location": {"x": 517.0, "y": 261.0, "z": 469.0}}
```

Thus the GO identifier is carried once in the annotation metadata, and the separate file supplies its spatial instances. The coordinate record itself does not include units or a GO identifier; interpret it with its parent metadata and coordinate convention. OME-Zarr explicitly stores array axes as `z, y, x`, whereas the point record names `x, y, z` individually.

A useful real-data wrinkle: the tomogram JSON and membrane OME-Zarr metadata report **13.48 Å**, while the tomogram's OME-Zarr scale reports **13.481 Å**. Preserve that source precision and establish a conversion/tolerance policy before asserting exact coordinate equivalence. The MRC headers and finest Zarr shape agree on 960 × 928 × 1000 voxels. [Tomogram Zarr metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Tomograms/100/TS_026.zarr/.zattrs), [array shape](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Tomograms/100/TS_026.zarr/0/.zarray), [membrane Zarr metadata](https://files.cryoetdataportal.cziscience.com/10000/TS_026/Reconstructions/VoxelSpacing13.480/Annotations/114/membrane-1.0_segmentationmask.zarr/.zattrs)

### GO cellular-component terms: actual usage

Yes—these are actual **GO Cellular Component** identifiers used to name the imaged objects, including molecular complexes as well as cellular compartments. Their GO aspect was checked using the [QuickGO ontology service](https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0022626,GO:0016020,GO:0005739,GO:0005874,GO:0048492,GO:0045259).

| GO term | Object | Example source representation |
| --- | --- | --- |
| [GO:0022626](https://www.ebi.ac.uk/QuickGO/term/GO:0022626) | Cytosolic ribosome | Yeast points; algal oriented points |
| [GO:0016020](https://www.ebi.ac.uk/QuickGO/term/GO:0016020) | Membrane | Yeast segmentation masks |
| [GO:0005739](https://www.ebi.ac.uk/QuickGO/term/GO:0005739) | Mitochondrion | Yeast segmentation source label 2 |
| [GO:0005874](https://www.ebi.ac.uk/QuickGO/term/GO:0005874) | Microtubule | Yeast masks; algal oriented points |
| [GO:0048492](https://www.ebi.ac.uk/QuickGO/term/GO:0048492) | Ribulose bisphosphate carboxylase complex (RubisCO) | Algal oriented points |
| [GO:0045259](https://www.ebi.ac.uk/QuickGO/term/GO:0045259) | Proton-transporting ATP synthase complex | Algal oriented points, labeled “F1-F0 complex” by the contributor |

Representation evidence: [yeast configuration](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10000.yaml) and [algal configuration](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/ingestion_tools/dataset_configs/10301.yaml). Dataset-wide configuration does not mean every target occurs in every run.

Three distinct meanings should remain separate in a LAMBDA integration:

- **Sample context:** a dataset's `cell_component` describes the sampled cellular component. In the inspected DS-10000 sidecar it is `not_reported`, even though individual annotations have precise GO identifiers.
- **Spatial object identity:** `annotation_object.id: GO:0022626` classifies the structures whose locations are in the annotation file. It does not identify the particular protein sequences comprising each ribosome.
- **Protein functional/localization annotation:** a GO assertion about a Protein is a different relationship. A ribosome point alone does not establish the identity, function, or localization of every constituent protein.

This suggests a useful synergy: connect GO-classified image objects to explicitly supported molecular entities and experimental provenance, while keeping the spatial observation and the biological assertion separately traceable. The algal RubisCO example is particularly relevant to connecting molecular structure with organization in photosynthetic cells.

## Relationship to TomoBabel / CETS

The portal and CETS solve different problems and are maintained by different groups:

- **The Biohub CryoET Data Portal** publishes cryoET data for discovery and reuse. Its schemas (core metadata, metadata files, API) describe what is deposited: biological context, acquisition, reconstructions, annotations and who made them, laid out in a public object store.
- **CETS** (Cryo Electron Tomography Standard), from [TomoBabel](tomobabel-cets.md#what-is-tomobabel), is an interchange format for moving tilt series, alignments, tomograms and annotations between processing tools and archives. Its strength is geometry: named coordinate systems and the transforms between them.

They meet in TomoBabel's [portal converter](https://github.com/TomoBabel/cets-cryoet-data-portal/tree/1162528d8f96f5616d88fb759472dffcc440165b), which exports a portal run to CETS and drafts portal ingestion files from CETS. What core CETS cannot hold, such as GO object identifiers, annotation methods, authorship and confidence, travels in companion files. The converter pins an unmerged CETS revision ([PR #34](https://github.com/TomoBabel/cets-data-models/pull/34)). At inspection the portal had not replaced its own schemas with CETS, so the two remain separate references. Details: [TomoBabel / CETS: versions](tomobabel-cets.md#versions-distinguish-core-from-converter-profiles) and [converter ecosystem](tomobabel-cets.md#converter-ecosystem).

For LAMBDA, the practical rule is: **follow the portal for what was imaged and who said what about it, and CETS for where things are.**

| Concern | Portal | CETS | LAMBDA follows |
| --- | --- | --- | --- |
| Sample and biological context | Dataset organism, tissue, cell type, strain, cellular component, disease, development stage | Not in core | Portal; `Sample` fields added in [PR #155](https://github.com/lambda-ber/lambda-ber-schema/pull/155) |
| Per-tilt acquisition | `PerSectionParameters`, `Frame` | Tilt images and movie stacks; `accumulated_dose` is pre-exposure | Both; they agree, and `Image2D.accumulated_dose` uses the same pre-exposure meaning |
| Alignment and coordinates | `Alignment` with a 4 × 4 affine, per-tilt offsets and rotation | Coordinate systems and transform sequences; core `Affine` is 3 × 3, conventions set by profiles | Portal fields for what is recorded ([#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152)); CETS for frame conventions, still to map |
| Annotations | Object identity (GO, UniProtKB, CL, ...), method, software, authors, confidence, shape | Geometry types (points, oriented points, masks, meshes, ...); no ontology or provenance fields | Portal for meaning, provenance and shape types ([#153](https://github.com/lambda-ber/lambda-ber-schema/issues/153)); CETS geometry types still to map |
| Files | MRC and multiscale OME-Zarr, S3 and HTTPS paths | Paths to external files; no checksum or OME-Zarr multiscale model | LAMBDA `DataFile` |
| Grouping | Deposition, Dataset, Run | Nested Dataset, Region, Average | LAMBDA's flat Dataset with association tables; map each explicitly ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)) |

Where the two disagree, as with the 4 × 4 versus 3 × 3 affine, a LAMBDA record should say which source and convention it follows and not assume they are interchangeable. Mappings to both should pin the upstream version: the portal backend commit, and the CETS core commit plus any converter profile.

## Proposed mapping to lambda-ber-schema

These are design recommendations inferred from comparison with `src/lambda_ber_schema/schema/lambda_ber_schema.yaml`, not upstream equivalence assertions.

| Portal concept | Existing LAMBDA coverage | Mapping assessment |
| --- | --- | --- |
| Dataset | Study, Sample, SamplePreparation | Split grouping from specimen and preparation metadata; do not equate it with LAMBDA's Dataset serialization container. |
| Run | ExperimentRun, TiltSeries.run_name | Settled in [#151](https://github.com/lambda-ber/lambda-ber-schema/issues/151): an `ExperimentRun` is the session, and each imaging location is a `TiltSeries` under it, with the portal run name in `run_name`. |
| Microscope/camera | CryoEMInstrument, ExperimentInstrumentAssociation | Reuse instrument records and preserve per-acquisition settings. |
| TiltSeries | TiltSeries, TiltSeriesAcquisition, DataFile | Covered since #151; see below. |
| Frame and gain/acquisition files | Movie, DataFile | Partial fit; tilt-series membership (`Image2D.tilt_series_id`) and tilt order exist, gain-reference relationships still need design. |
| Tomogram | Tomogram (`is_a: Image3D`), WorkflowRun, DataFile | Covered since #151, including its alignment and processing variant; see below. |
| Alignment and per-section parameters | TiltSeriesAlignment, WorkflowRun | Covered since [#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152): `TiltSeriesAlignment` records what was aligned, how, in which files, the volume, offsets and affine matrix; `TiltSeriesAlignmentParameters` holds the per-section rows. See below. |
| Annotation/Shape/File | SpatialAnnotation, AnnotationShape, DataFile and their link tables | Covered since [#153](https://github.com/lambda-ber/lambda-ber-schema/issues/153); see below. |
| Deposition | Study and generic metadata | No dedicated deposition entity; retain independent submission provenance. |

`ExperimentRun` has `tilting_scheme`, `tilt_angle_min`, `tilt_angle_max`, `tilt_angle_increment`, `tilt_axis_angle`, `number_of_tilt_images`, `dose_per_tilt`, and `total_dose`. Since #151 the same fields also sit on `TiltSeriesAcquisition`, and ownership is defined: for a run with `TiltSeries` rows, the values go on each tilt series's `acquisition`. A run with one tilt series may repeat them, and then the two must agree; a run with several leaves its own tilt fields unset. The flat run fields remain for a run described without tilt-series rows.

## What LAMBDA now covers

The first, additive step toward this alignment ([PR #155](https://github.com/lambda-ber/lambda-ber-schema/pull/155)) added the fields and vocabulary that need no new entities. Correspondences below are to the portal's API schema; since [#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154) they are recorded in the schema as `exact_mappings` and `close_mappings` under the `cdp:` prefix.

| LAMBDA | Portal | Notes |
| --- | --- | --- |
| `Image2D.tilt_angle` | `PerSectionParameters.raw_angle` | Nominal angle from the microscope; the refined angle belongs with the alignment |
| `Image2D.tilt_index` | `PerSectionParameters.z_index` | Zero-based position in the stack |
| `Image2D.acquisition_order` | `Frame.acquisition_order` | Differs from `tilt_index` in dose-symmetric schemes |
| `Image2D.accumulated_dose` | `Frame.accumulated_dose` | Dose before the image (mdoc `PriorRecordDose`) in both. The portal's wording is ambiguous, but its data are not; see [the import page](../examples/cryoet-portal-import.md#conversion-rules) |
| `Micrograph.phase_shift` | `PerSectionParameters.phase_shift` | Portal unit is radians |
| `Micrograph.resolution_fit_limit` | `PerSectionParameters.max_resolution` | Already present |
| `Sample.strain_or_cell_line` | `Dataset.cell_strain_id` | The imaged material, not an expression host |
| `Sample.cellular_component` | `Dataset.cell_component_id` | A property of the whole sample, not of anything located in an image |
| `Sample.development_stage`, `Sample.condition` | `Dataset.development_stage_ontology_id`, `Dataset.disease_ontology_id` | `condition` was `disease` until [#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154) |
| `DetectorModeEnum.correlated_double_sampling` | `cds` camera acquire mode | Already present |

Vocabulary added at the same time: tomography workflow types (`tilt_series_alignment`, `tomogram_reconstruction`, `ctf_correction`, `denoising`, `segmentation`, `template_matching`, `subtomogram_averaging`); file formats for OME-Zarr, IMOD and AreTomo alignment files, NDJSON point annotations and meshes; and data, input and output types for tilt series, alignments, tomograms, segmentations and meshes.

[`tests/data/valid/Dataset-cryoet-pombe-ts026.yaml`](https://github.com/lambda-ber/lambda-ber-schema/blob/main/tests/data/valid/Dataset-cryoet-pombe-ts026.yaml) expresses run TS_026 from the examples above in LAMBDA, with its acquisition values, the IMOD alignment and reconstruction as workflow runs, and their files; `Micrograph-cryoet-tilt-image.yaml` is its zero-degree tilt.

### Tilt series, alignments and tomograms (#151)

The second step ([#151](https://github.com/lambda-ber/lambda-ber-schema/issues/151)) added the entities:

| LAMBDA | Portal | Notes |
| --- | --- | --- |
| `TiltSeries` (in `Dataset.tilt_series`) | `Tiltseries` | Points at its `ExperimentRun` with `experiment_id`; the portal Run name goes in `run_name` |
| `TiltSeries.acquisition` (`TiltSeriesAcquisition`) | `tilt_min`, `tilt_max`, `tilt_step`, `tilting_scheme`, `tilt_axis`, `total_flux` | The portal's `tilting_scheme` is free text; LAMBDA uses `TiltingSchemeEnum` |
| `TiltSeries.pixel_size`, `dimensions_x/y/z` | `pixel_spacing`, `size_x/y/z` | |
| `TiltSeries.tilt_series_quality`, `is_aligned`, `binning_from_frames`, `aligned_tilt_series_binning`, `microscope_image_corrector`, `related_empiar_entry` | same names (`aligned_tiltseries_binning`) | |
| `Image2D.tilt_series_id` | `PerSectionParameters.tiltseries` | Each tilt image names its tilt series |
| `TiltSeriesAlignment` (in `Dataset.tilt_series_alignments`) | `Alignment` | `alignment_type` (`global_alignment`, `local_alignment`), `alignment_method`, software, producing workflow and files. Volume, offsets, matrix and per-section parameters since [#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152); see below |
| `Tomogram` (`is_a: Image3D`, in `Dataset.images` with `image_type: Tomogram`) | `Tomogram` | `tilt_series_id`, `alignment_id`, `reconstruction_method` (enum), `reconstruction_software`, `fiducial_alignment_status`, `processing`, `processing_software`, `ctf_corrected`, `offset_x/y/z`, `is_author_submitted`. Size and voxel spacing are the inherited `dimensions_x/y/z` and `voxel_size` |

`Dataset.images` now takes an `image_type` designator, as `Dataset.instruments` takes `instrument_type`, so a `Tomogram` or `Micrograph` in it keeps its own fields. The TS_026 example now carries its tilt series, alignment, tomogram and zero-degree tilt image, with the tilt values on the tilt series rather than the run.

### Alignment parameters (#152)

The third step ([#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152)) completed the alignment record:

| LAMBDA | Portal | Notes |
| --- | --- | --- |
| `TiltSeriesAlignment.volume_dimension_x/y/z`, `volume_offset_x/y/z` | `volume_x_dimension` … `volume_z_offset` | `QuantityValue`, in Å. The portal's class text says voxels, but its fields and data are Å: TS_026's 12940.8 is 960 voxels × 13.48 Å |
| `TiltSeriesAlignment.x_rotation_offset`, `tilt_offset` | same names | `QuantityValue`, in degrees |
| `TiltSeriesAlignment.affine_transformation_matrix` (`Matrix4x4`) | `affine_transformation_matrix` | Copied as given; neither schema fixes its direction, axis order, origin or handedness |
| `TiltSeriesAlignmentParameters` (in `Dataset.tilt_series_alignment_parameters`) | `PerSectionAlignmentParameters` | One row per image, keyed by `alignment_id` and `tilt_index` (the portal's `z_index`); no `id`, like the association tables |
| `TiltSeriesAlignmentParameters.x_offset`, `y_offset`, `volume_x_rotation` | same names | Å and degrees |
| `TiltSeriesAlignmentParameters.in_plane_rotation` (`Matrix2x2`) | `in_plane_rotation` | A 2 × 2 matrix, as in the portal's core schema and data; its API slot text calls it an angle in degrees |
| `TiltSeriesAlignmentParameters.alignment_tilt_angle` | `tilt_angle` | The angle the alignment used, kept apart from the nominal `Image2D.tilt_angle` |

Matrices are `Matrix4x4` and `Matrix2x2`, with one required float slot per cell (`m11` … `m44`, row then column). A flat list of floats would be compact, but the Turtle output turns it into an unordered set (an identity matrix becomes {0, 1}) and the SQL output cannot store repeated values. The LinkML array extension (`array:`, the NDArray form), which the portal's core schema uses, loads in the generated Pydantic models but not in the Python dataclasses that `make test` uses (tried at LinkML 1.9.4 and 1.12.1; reported as [linkml/linkml#4375](https://github.com/linkml/linkml/issues/4375)). The portal's API schema gives the 4 × 4 matrix `range: string` as a placeholder, and the 2 × 2 a custom `Array2dFloat` type based on `float`, which rejects a nested list when validated.

The portal sidecar's `format` (e.g., `IMOD`) and the core schema's per-section `beam_tilt` are not carried: the first is `software_name` plus the file formats of the alignment files, and the second is in neither the portal's API nor the TS_026 data. `is_portal_standard` has no named slot; the loader keeps it in `additional_properties`. The TS_026 example carries its alignment's values and all 44 per-section rows.

### Spatial annotations (#153)

The fourth step ([#153](https://github.com/lambda-ber/lambda-ber-schema/issues/153)) added the annotation records, keeping the portal's split of meaning, geometry and storage:

| LAMBDA | Portal | Notes |
| --- | --- | --- |
| `SpatialAnnotation` (in `Dataset.spatial_annotations`) | `Annotation` | What was located, how, and how far to trust it |
| `annotated_object`, `object_name`, `object_description`, `object_state`, `object_count` | `object_id`, then the same names | `annotated_object` is the CURIE of an `OntologyTerm`. Leave `object_count` out for a mask the portal gives 0 |
| `method_type`, `method_links` (`AnnotationMethodLink`) | same names | |
| `method_description` | `annotation_method` | |
| `workflow_id`, or `software_name` | `annotation_software` | Prefer a `WorkflowRun` (`segmentation`, `template_matching`, `particle_picking`) |
| `ground_truth_status`, `confidence_precision`, `confidence_recall`, `ground_truth_used` | same names | Precision and recall are `QuantityValue`, in percent |
| `annotation_version` | `version` in the metadata file | |
| `sample_component_id` | none | What LAMBDA adds: the `SampleComponent` the located object is |
| `SpatialAnnotationPersonAssociation` | `AnnotationAuthor` | `author_position`, `corresponding`, and `primary_author`, which can be true of several people |
| `AnnotationShape` | `AnnotationShape` | `shape_type` values are the portal's in snake_case |
| `AnnotationShapeFileAssociation` | `AnnotationFile` (`annotation_shape`) | Optional `mask_label`, for a mask file that labels several kinds of object |
| `AnnotationFileReconstructionAssociation` | `AnnotationFile` (`alignment`, `tomogram_voxel_spacing`) | Which tomogram, or which alignment and voxel spacing, the file's coordinates use |

**Which coordinates a file uses.** TS_026's ribosome points are voxel positions: all 838 fit the tomogram's 960 × 928 × 1000 voxels, and the records carry no unit. Reading them needs a frame, which the alignment gives, and a voxel spacing. A `tomogram_id` gives both. Where the dataset has no tomogram at the annotation's spacing, use `alignment_id` with `voxel_spacing`. `linkml-validate` and `make test` require a `tomogram_id`, or both of the other two; the Pydantic models do not.

**Identifiers.** Normalize the portal's object identifiers to this schema's prefixes: `UniProtKB:P03630` to `uniprot:P03630`, and `PDB-7BLG`, which is not a CURIE, to `pdb:7BLG`. GO, UBERON, CHEBI, CL and CDPO stay as they are. Where the source's own spelling has to be kept, put it in `additional_properties`. On 2026-12-16 the portal's annotations used GO (124,903), PDB (36,249), UniProtKB (17,894), CDPO (657), CHEBI (101) and CL (10).

**CDPO.** The `CDPO` prefix expands to `http://purl.obolibrary.org/obo/CDPO_`, the base its [own OWL file](https://github.com/uermel/cdpo) uses. Those addresses do not resolve, and neither the OBO Foundry's PURL server nor the Bioregistry knew the prefix on 2026-12-16. The portal used one CDPO term then, `CDPO:0000001` (sample), for its meshes.

**What the portal publishes, as opposed to what it defines.** Its API on 2026-12-16 held NDJSON files for points, oriented points and instance segmentations, MRC and OME-Zarr pairs for masks, and GLB for meshes. It held no `GlobalCaption` or `AnnotationCaption` shape, so LAMBDA carries those two shape types but does not settle how a caption's text is stored. `ground_truth_used` is defined as a filename, but its published values are text such as "author estimation".

**No named slot, so kept in `additional_properties` by the loader ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)):** the curator's recommendation (`is_curator_recommended`), the file's `source` (author, community or portal), and the per-annotation dates, deposition and publication list.

**Not carried:** which annotation the portal's viewer opens first (`is_visualization_default`), and the ingestion settings (binning, axis order, thresholds), which are portal bookkeeping.

The TS_026 example carries its cytosolic ribosome points and one of its membrane masks, with their 14 authors, files and workflows. Its ribosome annotation points at a `SampleComponent` that LAMBDA adds; the portal has no equivalent.

### Crosswalk and loader (#154)

The fifth step ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)) added the mappings and `CryoETPortalLoader`; [CryoET Data Portal import](../examples/cryoet-portal-import.md) has the commands and conversion rules. The schema gained:

| LAMBDA | Why |
| --- | --- |
| `cdp:` prefix and mappings on classes, slots and enum values | The portal gives its classes no web addresses, so the prefix points at its API schema file on GitHub |
| `SampleTypeEnum`: `organism`, `organoid`, `in_vitro`, `in_silico`, `other` | Portal sample types with no equivalent |
| `TiltingSchemeEnum.bidirectional` | Used by 9,945 of the portal's 35,695 tilt series on 2026-12-16 |
| `Sample.condition`, in place of `disease` | Most of the portal's values say the sample was normal (`PATO:0000461`), which is a state of health but not a disease |
| `StudyPersonAssociation.primary_author` | The portal marks primary authors of datasets as well as of annotations |
| `additional_metrics` and `additional_properties` on `TiltSeries`, `TiltSeriesAlignment` and `Tomogram` | Portal values with no named slot |
| `DatabaseNameEnum.cryoet_portal` | Cross-references to portal datasets and depositions |

A deposition has no class of its own: rows keep its number.

What still needs new work is tracked in issues. A probe-neutral acquisition group shared with X-ray micro-CT is [#146](https://github.com/lambda-ber/lambda-ber-schema/issues/146).

## Conversion pitfalls

1. **Units:** portal accelerating voltage is in volts; pixel/voxel spacing uses angstroms; total flux is electrons per square angstrom. Convert explicitly into LAMBDA `QuantityValue` values and units. Portal precision/recall are percentages on 0–100. [Common definitions](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml)
2. **Tilt range:** file metadata uses a structured min/max range, while the API has a scalar total-range field. A scalar range cannot recover asymmetric endpoints. The API has since gained `tilt_min` and `tilt_max`, which the loader uses; they are rounded (TS_026's -43.9991 is -44.0). [Core](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/metadata.yaml), [API](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/apiv2/schema/schema.yaml)
3. **Identity:** portal UniProt identifiers use `UniProtKB:`; this repository requires `uniprot:` for Protein identifiers. Its PDB identifiers (`PDB-7BLG`) are not CURIEs. Normalize deliberately, as in [Spatial annotations](#spatial-annotations-153), and only create Protein records for protein targets. [Identifier patterns](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml)
4. **Dates:** portal date fields need explicit serialization into LAMBDA's intentionally string-based date fields. [Core](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/metadata.yaml)
5. **Storage:** the portal has MRC files and multiscale OME-Zarr directories. `FileFormatEnum` now has `ome_zarr`, documented as a directory: point `file_path` or `storage_uri` at the top-level directory and do not expect a single-file checksum to cover it. [Storage layout](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/README.md)
6. **Source consistency:** common shape enums include captions, while the inspected `AnnotationFileMetadata.format.any_of` does not list the caption-format enum. No caption shape had been published by 2026-12-16, so caption files remain unverified. [Common](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/core/v2.0.0/common.yaml), [metadata files](https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/a991047558b09decf1a3f323adc6b24a8e8eef54/schema/metadata_files/v2.0.0/metadata_files.yaml)

## Recommended next steps

1. ~~Define a small cryoET profile reusing existing instruments, preparation, acquisition quantities, workflows, and files.~~ Done for fields and vocabulary; see [What LAMBDA now covers](#what-lambda-now-covers).
2. ~~Add explicit tilt-series records~~ Done ([#151](https://github.com/lambda-ber/lambda-ber-schema/issues/151)); see [Tilt series, alignments and tomograms](#tilt-series-alignments-and-tomograms-151). ~~Complete the alignment records~~ Done ([#152](https://github.com/lambda-ber/lambda-ber-schema/issues/152)). ~~Add spatial annotation records with object identifiers, shapes, provenance, and file applicability~~ Done ([#153](https://github.com/lambda-ber/lambda-ber-schema/issues/153)); see [Spatial annotations](#spatial-annotations-153).
3. Keep new entity collections flat in Dataset; use association tables for M:N relationships, consistent with this repository's design.
4. ~~Add OME-Zarr support; write down explicit units/identifier conversion rules~~ Done ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)); see [CryoET Data Portal import](../examples/cryoet-portal-import.md#conversion-rules).
5. ~~Validate a crosswalk against one real run with multiple reconstruction variants and annotations, checking transforms, spacing, dose units, and source provenance~~ Done ([#154](https://github.com/lambda-ber/lambda-ber-schema/issues/154)) with run 36766. The upstream schema commit is recorded in `cryoet_portal_fields.json`; the portal's Python client is not used.

The research itself made no schema changes or adapter implementation; the schema work since is listed above. Verification covered public JSON metadata, lossless YAML reserialization, all 838 ribosome point records, the preview image, OME-Zarr metadata, and 1,024-byte HTTP range reads of the image/mask MRC headers. Full volumes were not downloaded, and no full upstream-schema or image-overlay validation was performed.
