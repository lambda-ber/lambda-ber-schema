# lambda-ber-schema

lambda-ber-schema is a comprehensive schema for representing multimodal structural biology imaging data, 
from atomic-resolution structures to tissue-level organization. It supports diverse experimental 
techniques including cryo-EM, X-ray crystallography, SAXS/SANS, fluorescence microscopy, and 
spectroscopic imaging.

## Schema Organization

The schema follows a **relational design** with flat entity collections and explicit association
tables for many-to-many relationships. This maps cleanly to SQL databases while supporting
flexible data reuse across studies.

The top-level entity is a [Dataset](Dataset.md), which serves as a container for related research.
A dataset might represent all data from a specific grant, collaboration, or publication.

### Entity Tables

All entities are stored in flat collections at the Dataset level:

**Biological Materials**
- [Proteins](Protein.md): The protein as a biological entity - sequence, source organism, gene,
  and the functional and structural annotations that hold for it in every preparation. Identified
  by UniProt accession as a CURIE (`uniprot:P69905`) wherever one exists. One record serves every
  sample that contains the protein; what varies between preparations lives on the sample and on
  the sample-protein association.

- [Nucleic Acids](NucleicAcid.md): The DNA or RNA strand as a molecular entity - sequence, type,
  source organism, gene - shared by every sample that contains it, as Protein is for proteins.
  Identified by RNAcentral, RefSeq or INSDC accession where one exists; a synthetic
  oligonucleotide, which is most of what structural biology sees, gets a local id.

- [Samples](Sample.md): The physical specimens being studied (proteins, nucleic acids, complexes,
  cells, tissues). Each sample records the preparation-specific facts - buffer conditions,
  concentration, storage, purity - and links to the proteins and nucleic acids it contains through
  [SampleProteinAssociation](SampleProteinAssociation.md) and
  [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md).

- [Protein Constructs](ProteinConstruct.md): How a protein was cloned and expressed - vector,
  tags, cleavage sites, codon optimization. A construct realizes one protein and may feed many samples.

- [Sample Preparations](SamplePreparation.md): How samples were prepared for specific techniques.
  This includes cryo-EM grid preparation (vitrification parameters), crystallization conditions for
  X-ray studies, or staining protocols for fluorescence microscopy.

**Data Collection**
- [Instruments](Instrument.md): The equipment used, from Titan Krios microscopes to synchrotron
  beamlines. Each instrument type ([CryoEMInstrument](CryoEMInstrument.md),
  [XRayInstrument](XRayInstrument.md), [SANSInstrument](SANSInstrument.md),
  [SAXSInstrument](SAXSInstrument.md)) has specific parameters like accelerating voltage,
  detector type, or beam energy.

- [Experiment Runs](ExperimentRun.md): Individual data collection sessions. An experiment run
  captures when, how, and under what conditions data was collected, including quality metrics
  like resolution and completeness.

**Data Processing**
- [Workflow Runs](WorkflowRun.md): Computational processing steps applied to raw data. This includes
  motion correction for cryo-EM movies, 3D reconstruction, model building, or phase determination
  for crystallography. Each workflow tracks the software used, parameters, and computational resources.

**Data Products**
- [Data Files](DataFile.md): Any files generated or used, from raw data to final models. Each file
  is tracked with checksums for data integrity and typed (micrograph, particles, volume, model).

- [Images](Image.md): Specialized classes for different imaging modalities:
  - [Image2D](Image2D.md): Micrographs, diffraction patterns
  - [Image3D](Image3D.md): 3D reconstructions, tomograms
  - [FTIRImage](FTIRImage.md): Molecular composition maps from infrared spectroscopy
  - [FluorescenceImage](FluorescenceImage.md): Fluorophore-labeled cellular components
  - [OpticalImage](OpticalImage.md): Brightfield/phase contrast microscopy
  - [XRFImage](XRFImage.md): Elemental distribution maps

- [Spatial Annotations](SpatialAnnotation.md): What was located in a tomogram and how: the kind of
  object, the method, its confidence and its authors. The geometry stays in the annotation's files,
  reached through [AnnotationShape](AnnotationShape.md).

**Logical Groupings**
- [Studies](Study.md): Lightweight groupings representing focused investigations of specific
  biological questions. For example, a study might investigate "Heat stress response in Arabidopsis"
  or "Structure of the human ribosome under different conditions."

**People and organizations**
- [Persons](Person.md): People involved in producing, processing or publishing the data - principal
  investigators, beamline operators, analysts, curators. Identified by ORCID where available. Which
  work a person is attached to, and in what capacity, is carried by the person association tables,
  so one record serves every role a person holds across the dataset.

- [Organizations](Organization.md): Institutions, facilities and funding bodies, identified by ROR.
  The structured home for organizational identity that would otherwise live as free text on
  instruments, on people, and in FacilityEnum's annotations - so a parent institution is stated
  once rather than restated by everything that refers to it.

### Association Tables

Many-to-many relationships are represented via explicit association tables, which can carry
relationship metadata (e.g., the role of a sample in an experiment):

- **StudySampleAssociation**: Links samples to studies (with role: target, control, reference)
- **StudyExperimentAssociation**: Links experiments to studies
- **StudyWorkflowAssociation**: Links workflows to studies
- **ExperimentSampleAssociation**: Links samples to experiments (with role and preparation used)
- **SampleProteinAssociation**: Links proteins to samples (with role, copy number, residue range,
  modifications, observed mass, and the construct used)
- **SampleNucleicAcidAssociation**: Links nucleic acids to samples (with role, copy number,
  structural form, how the strand was made, modifications, and observed mass)
- **ExperimentInstrumentAssociation**: Links instruments to experiments (with role: primary, detector)
- **WorkflowExperimentAssociation**: Links source experiments to workflows
- **WorkflowInputAssociation**: Links input files to workflows
- **WorkflowOutputAssociation**: Links output files to workflows
- **StudyPersonAssociation**: Links people to studies (with role, author position, corresponding flag)
- **ExperimentPersonAssociation**: Links people to experiment runs (with role: operator, local contact)
- **WorkflowPersonAssociation**: Links people to workflow runs (with role: analyst, reviewer)
- **SpatialAnnotationPersonAssociation**: Links people to spatial annotations (with role, author position)
- **AnnotationShapeFileAssociation**: Links annotation shapes to the files that hold their geometry
- **AnnotationFileReconstructionAssociation**: Links annotation files to the tomograms, or the alignment, whose coordinates they use
- **StudyOrganizationAssociation**: Links organizations to studies (with role and award number)
- **PersonOrganizationAssociation**: Links people to organizations (with role and affiliation dates)

This relational design enables:
- **Sample reuse**: The same sample can be used in multiple studies and experiments
- **Protein reuse**: The same protein is described once and linked from every sample that contains it
- **Nucleic acid reuse**: Likewise for a DNA or RNA strand - one record, linked from every sample it is in
- **Multi-instrument experiments**: An experiment can use multiple instruments with different roles
- **Integrative workflows**: A workflow can combine data from multiple experiments

## Example Usage

A typical cryo-EM study of a protein complex would include:
1. Sample records for the purified complex with molecular weight and buffer composition
2. Grid preparation details with vitrification parameters
3. Microscope specifications and data collection parameters
4. Processing workflows from motion correction through 3D refinement
5. Final reconstructed volumes and fitted atomic models

A multimodal plant imaging study might combine:
1. Whole plant optical imaging for morphology
2. XRF imaging to map nutrient distribution
3. FTIR spectroscopy to identify stress-related molecular changes
4. Fluorescence microscopy to track specific protein responses
5. Cryo-EM of isolated organelles for ultrastructural details

## Key Features

- **Relational design**: Flat entity tables with explicit association tables for M:N relationships
- **SQL-friendly**: Maps directly to normalized database tables
- **Technique-agnostic core**: The same schema handles data from any structural biology method
- **Rich metadata**: Comprehensive tracking from sample to structure
- **Workflow provenance**: Complete computational reproducibility
- **Multimodal support**: Seamlessly integrate data across scales and techniques
- **Standards-compliant**: Follows FAIR principles and integrates with existing ontologies


URI: http://w3id.org/lambda/

Name: lambda-ber-schema



## Classes

| Class | Description |
| --- | --- |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | M:N link between an annotation's DataFile and the reconstruction whose coordi... |
| [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) | M:N link between AnnotationShape and the DataFile that holds its geometry |
| [Any](Any.md) |  |
| [Attribute](Attribute.md) | A domain, measurement, attribute, property, or any descriptor for additional ... |
| [AttributeGroup](AttributeGroup.md) | A grouping of related data attributes that form a logical unit |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AnnotationMethodLink](AnnotationMethodLink.md) | A link to a resource for an annotation method: its code, trained model, docum... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[BeamCenterPixels](BeamCenterPixels.md) | Combined beam center coordinates in detector pixel units |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[BiophysicalProperty](BiophysicalProperty.md) | Measured or calculated biophysical properties |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[BufferComposition](BufferComposition.md) | Buffer composition for sample storage |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ComputeResources](ComputeResources.md) | Computational resources used |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ConformationalState](ConformationalState.md) | Individual conformational state |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CryoEMQualityMetrics](CryoEMQualityMetrics.md) | Cryo-EM specific quality assessments recorded during or after data collection |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CrystallizationConditions](CrystallizationConditions.md) | Crystal growth conditions for X-ray crystallography (NSLS2 Crystallization ma... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CTFEstimationParameters](CTFEstimationParameters.md) | Parameters specific to CTF estimation workflows |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DatabaseCrossReference](DatabaseCrossReference.md) | Cross-references to external databases |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DataCollectionStrategy](DataCollectionStrategy.md) | Strategy for data collection |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ExperimentalConditions](ExperimentalConditions.md) | Environmental and experimental conditions |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FSCCurve](FSCCurve.md) | Fourier Shell Correlation curve data |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ImageFeature](ImageFeature.md) | Semantic annotations describing features identified in images using controlle... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[LigandInteraction](LigandInteraction.md) | Small molecule/ligand interactions with proteins |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MDSimulationParameters](MDSimulationParameters.md) | Parameters for a molecular dynamics simulation workflow |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MolecularComposition](MolecularComposition.md) | Molecular composition of a sample |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MotionCorrectionParameters](MotionCorrectionParameters.md) | Parameters specific to motion correction workflows |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ParticlePickingParameters](ParticlePickingParameters.md) | Parameters specific to particle picking workflows |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[QualityMetrics](QualityMetrics.md) | Quality metrics for experiments |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[RefinementParameters](RefinementParameters.md) | Parameters specific to 3D refinement workflows |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ResolutionShell](ResolutionShell.md) | Data statistics within one resolution shell |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SANSConfiguration](SANSConfiguration.md) | Experimental configuration for a SANS instrument |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SANSDetector](SANSDetector.md) | Description of a detector used in a SANS instrument |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SANSSource](SANSSource.md) | Beam source parameters for a SANS instrument |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[StorageConditions](StorageConditions.md) | Storage conditions for samples |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TechniqueSpecificPreparation](TechniqueSpecificPreparation.md) | Base class for technique-specific preparation details |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CryoEMPreparation](CryoEMPreparation.md) | Cryo-EM specific sample preparation |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SAXSPreparation](SAXSPreparation.md) | SAXS/WAXS specific preparation |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[XRayPreparation](XRayPreparation.md) | X-ray crystallography specific preparation |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TiltSeriesAcquisition](TiltSeriesAcquisition.md) | How one electron tilt series was collected: the tilt range, increment, scheme... |
| [AttributeValue](AttributeValue.md) | The value for any attribute of an entity |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DateTimeValue](DateTimeValue.md) | A date or date and time value |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[QuantityValue](QuantityValue.md) | A simple quantity value, representing a measurement with a numeric value and ... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TextValue](TextValue.md) | A value described using a text string, optionally with a controlled vocabular... |
| [ExperimentInstrumentAssociation](ExperimentInstrumentAssociation.md) | M:N link between ExperimentRun and Instrument |
| [ExperimentPersonAssociation](ExperimentPersonAssociation.md) | M:N link between ExperimentRun and Person with role metadata - who actually c... |
| [ExperimentSampleAssociation](ExperimentSampleAssociation.md) | M:N link between ExperimentRun and Sample with role metadata |
| [Matrix2x2](Matrix2x2.md) | A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first row, m21... |
| [Matrix4x4](Matrix4x4.md) | A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12 is row... |
| [NamedThing](NamedThing.md) | A named thing |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AggregatedProteinView](AggregatedProteinView.md) | Aggregated view of all structural and functional data for a protein |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AnnotationShape](AnnotationShape.md) | One geometric representation of a spatial annotation |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ConformationalEnsemble](ConformationalEnsemble.md) | Ensemble of conformational states for a protein |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[DataFile](DataFile.md) | A data file generated or used in the study |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Dataset](Dataset.md) | Root container holding flat entity collections and association tables |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ExperimentRun](ExperimentRun.md) | An experimental data collection session |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Image](Image.md) | An image file from structural biology experiments |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FTIRImage](FTIRImage.md) | Fourier Transform Infrared (FTIR) spectroscopy image capturing molecular comp... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Image2D](Image2D.md) | A 2D image (micrograph, diffraction pattern) |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FluorescenceImage](FluorescenceImage.md) | Fluorescence microscopy image capturing specific molecular targets through fl... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Movie](Movie.md) | Raw cryo-EM movie with frame-by-frame metadata for motion correction |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[OpticalImage](OpticalImage.md) | Visible light optical microscopy or photography image |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[XRFImage](XRFImage.md) | X-ray fluorescence (XRF) image showing elemental distribution |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Image3D](Image3D.md) | A 3D volume or tomogram |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Instrument](Instrument.md) | An instrument used to collect data |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[BeamlineInstrument](BeamlineInstrument.md) | Multi-technique synchrotron beamline that supports multiple experimental meth... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[NMRInstrument](NMRInstrument.md) | An NMR spectrometer |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SANSInstrument](SANSInstrument.md) | Small-angle neutron scattering (SANS) instrument specifications |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SAXSInstrument](SAXSInstrument.md) | SAXS/WAXS instrument specifications |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[XRayInstrument](XRayInstrument.md) | X-ray diffractometer or synchrotron beamline specifications |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MeasurementConditions](MeasurementConditions.md) | Conditions under which biophysical measurements were made |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[NucleicAcid](NucleicAcid.md) | A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[OntologyTerm](OntologyTerm.md) | A term from a controlled vocabulary or ontology |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Organization](Organization.md) | An institution, facility, laboratory or funding body - a national laboratory,... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Person](Person.md) | A person involved in producing, processing or publishing data - a principal i... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Protein](Protein.md) | A protein as a biological entity: its sequence, source organism, gene, and th... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProteinAnnotation](ProteinAnnotation.md) | Base class for all protein-related functional and structural annotations |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[EvolutionaryConservation](EvolutionaryConservation.md) | Evolutionary conservation information |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FunctionalSite](FunctionalSite.md) | Functional sites including catalytic, binding, and regulatory sites |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[MutationEffect](MutationEffect.md) | Effects of mutations and variants on protein structure and function |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[PostTranslationalModification](PostTranslationalModification.md) | Post-translational modifications observed or predicted |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProteinProteinInteraction](ProteinProteinInteraction.md) | Protein-protein interactions and interfaces |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[StructuralFeature](StructuralFeature.md) | Structural features and properties of protein regions |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProteinConstruct](ProteinConstruct.md) | Detailed information about a protein construct including cloning and sequence... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Publication](Publication.md) | A journal article, book chapter or preprint describing a study |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Sample](Sample.md) | A physical biological sample used in structural biology experiments |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SamplePreparation](SamplePreparation.md) | A process that prepares a sample for imaging |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Study](Study.md) | A logical grouping of related experiments investigating a research question |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |
| [PersonOrganizationAssociation](PersonOrganizationAssociation.md) | M:N link between Person and Organization with role metadata |
| [SampleComponentInteraction](SampleComponentInteraction.md) | A relationship between two components of one sample: this ligand binds that p... |
| [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md) | M:N link between Sample and NucleicAcid |
| [SampleProteinAssociation](SampleProteinAssociation.md) | M:N link between Sample and Protein |
| [SpatialAnnotationPersonAssociation](SpatialAnnotationPersonAssociation.md) | M:N link between SpatialAnnotation and Person with role metadata - who made t... |
| [StudyExperimentAssociation](StudyExperimentAssociation.md) | M:N link between Study and ExperimentRun |
| [StudyOrganizationAssociation](StudyOrganizationAssociation.md) | M:N link between Study and Organization with role metadata - the host institu... |
| [StudyPersonAssociation](StudyPersonAssociation.md) | M:N link between Study and Person with role metadata |
| [StudyPublicationAssociation](StudyPublicationAssociation.md) | Links a study to a publication that describes it |
| [StudySampleAssociation](StudySampleAssociation.md) | M:N link between Study and Sample with role metadata |
| [StudyWorkflowAssociation](StudyWorkflowAssociation.md) | M:N link between Study and WorkflowRun |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |
| [WorkflowExperimentAssociation](WorkflowExperimentAssociation.md) | M:N link between WorkflowRun and source ExperimentRuns |
| [WorkflowInputAssociation](WorkflowInputAssociation.md) | Links input DataFiles to WorkflowRun |
| [WorkflowOutputAssociation](WorkflowOutputAssociation.md) | Links output DataFiles to WorkflowRun |
| [WorkflowPersonAssociation](WorkflowPersonAssociation.md) | M:N link between WorkflowRun and Person with role metadata - who ran the proc... |



## Slots

| Slot | Description |
| --- | --- |
| [accelerating_voltage](accelerating_voltage.md) | Accelerating voltage in kV |
| [accumulated_dose](accumulated_dose.md) | Electron dose the specimen had received before this image was acquired, typic... |
| [acquisition](acquisition.md) | How the tilt series was collected: tilt range, increment, scheme, axis and do... |
| [acquisition_date](acquisition_date.md) | Date image was acquired |
| [acquisition_group](acquisition_group.md) | Acquisition group identifier (e |
| [acquisition_order](acquisition_order.md) | Position of this image in the order of acquisition within its tilt series, st... |
| [acquisition_software](acquisition_software.md) | Acquisition software used (e |
| [acquisition_software_version](acquisition_software_version.md) | Version of acquisition software |
| [acronym](acronym.md) | Short name or acronym, e |
| [additional_metrics](additional_metrics.md) | Numeric values the source reports that have no named slot on this class, each... |
| [additional_properties](additional_properties.md) | Text values the source reports that have no named slot on this class, each a ... |
| [additional_software](additional_software.md) | Additional software used in pipeline |
| [additives](additives.md) | Additional additives in the buffer |
| [affiliation](affiliation.md) | Institution the person is affiliated with |
| [affiliation_ror](affiliation_ror.md) | Research Organization Registry (ROR) identifier for the affiliated institutio... |
| [affine_transformation_matrix](affine_transformation_matrix.md) | A 4x4 homogeneous affine transformation of the volume, such as the flip or ro... |
| [affinity](affinity.md) | Binding affinity as a quantity with its unit (e |
| [affinity_column](affinity_column.md) | Affinity column specifications |
| [affinity_type](affinity_type.md) | Type of affinity chromatography |
| [aggregation_assessment](aggregation_assessment.md) | Assessment of protein aggregation state |
| [aligned_tilt_series_binning](aligned_tilt_series_binning.md) | Binning factor of the aligned tilt series derived from this one, where the so... |
| [alignment_depth](alignment_depth.md) | Number of sequences in alignment |
| [alignment_id](alignment_id.md) | The alignment these parameters belong to |
| [alignment_method](alignment_method.md) | What the alignment was computed from |
| [alignment_tilt_angle](alignment_tilt_angle.md) | Tilt angle of this image as the alignment used it, refined or as given to the... |
| [alignment_type](alignment_type.md) | Whether only a rigid alignment of each image is available (global_alignment) ... |
| [aliquoting](aliquoting.md) | How the protein was aliquoted for storage |
| [allele_frequency](allele_frequency.md) | Population allele frequency (range: 0-1) |
| [amino_acid_sequence](amino_acid_sequence.md) | Canonical one-letter amino acid sequence of the protein, without tags or othe... |
| [amplitude_contrast](amplitude_contrast.md) | Amplitude contrast value |
| [anatomy](anatomy.md) | Anatomical part or tissue (e |
| [anisotropic_correction](anisotropic_correction.md) | Whether anisotropic motion correction was applied |
| [annotated_object](annotated_object.md) | Ontology or database term for the kind of object located, as a CURIE: GO for ... |
| [annotation_file_reconstruction_associations](annotation_file_reconstruction_associations.md) | Links between annotation files and the tomograms or alignments whose coordina... |
| [annotation_id](annotation_id.md) | The spatial annotation this shape represents |
| [annotation_method](annotation_method.md) | Computational or experimental method used |
| [annotation_shape_file_associations](annotation_shape_file_associations.md) | Links between annotation shapes and the files that hold their geometry (M:N) |
| [annotation_shapes](annotation_shapes.md) | The geometric representations of the spatial annotations (points, masks, mesh... |
| [annotation_version](annotation_version.md) | Version of the annotation, as its source gives it (e |
| [anom_corr](anom_corr.md) | Anomalous correlation |
| [anom_sig_ano](anom_sig_ano.md) | Anomalous signal strength |
| [anomalous_completeness](anomalous_completeness.md) | Completeness of anomalous data as a percentage (0-100) |
| [anomalous_multiplicity](anomalous_multiplicity.md) | Multiplicity of anomalous data |
| [anomalous_used](anomalous_used.md) | Whether anomalous signal was used |
| [antibiotic_selection](antibiotic_selection.md) | Antibiotic or selection agent used |
| [apodization_function](apodization_function.md) | Mathematical function used for apodization |
| [astigmatism](astigmatism.md) | Astigmatism value, typically specified in Angstroms |
| [astigmatism_angle](astigmatism_angle.md) | Astigmatism angle, typically specified in degrees |
| [astigmatism_target](astigmatism_target.md) | Target astigmatism, typically specified in Angstroms |
| [atmosphere](atmosphere.md) | Storage atmosphere conditions |
| [attenuator](attenuator.md) | Attenuator setting |
| [attribute](attribute.md) | The attribute being represented |
| [author_position](author_position.md) | Position in the author list, where authorship order is meaningful |
| [authors](authors.md) | Author names in publication order, as the source writes them ('Liu, H |
| [autoloader_capacity](autoloader_capacity.md) | Number of grids the autoloader can hold |
| [autoloader_slot](autoloader_slot.md) | Autoloader slot identifier |
| [average_b_factor_a2](average_b_factor_a2.md) | Average B-factor in Angstroms squared |
| [award_number](award_number.md) | Grant or award number, where the organization is a funder |
| [axial_symmetry](axial_symmetry.md) | Point symmetry about the helical axis (C1, C3, D2) |
| [backbone_flexibility](backbone_flexibility.md) | B-factor or flexibility measure |
| [background_correction](background_correction.md) | Method used for background correction |
| [barostat](barostat.md) | Barostat algorithm (e |
| [barostat_coupling](barostat_coupling.md) | Barostat coupling constant (taup), typically in ps |
| [beam_center_pixels](beam_center_pixels.md) | Combined beam center pixel coordinates as reported by systems such as NSLS-II... |
| [beam_center_x](beam_center_x.md) | Beam center X coordinate, typically specified in pixels ([px]) |
| [beam_center_x_px](beam_center_x_px.md) | Beam center X coordinate in pixels |
| [beam_center_y](beam_center_y.md) | Beam center Y coordinate, typically specified in pixels ([px]) |
| [beam_center_y_px](beam_center_y_px.md) | Beam center Y coordinate in pixels |
| [beam_diameter](beam_diameter.md) | Illuminated beam diameter at the specimen used for this session, typically sp... |
| [beam_energy](beam_energy.md) | X-ray beam energy, typically specified in kiloelectronvolts (keV) |
| [beam_shift_x](beam_shift_x.md) | Beam shift X in microradians |
| [beam_shift_y](beam_shift_y.md) | Beam shift Y in microradians |
| [beam_size](beam_size.md) | X-ray beam size, typically specified in micrometers |
| [beam_size_max](beam_size_max.md) | Maximum beam size in micrometers |
| [beam_size_min](beam_size_min.md) | Minimum beam size in micrometers |
| [beam_size_um](beam_size_um.md) | Beam size, typically specified in micrometers |
| [beam_trap_position_x](beam_trap_position_x.md) | X coordinate of beam trap |
| [beam_trap_position_y](beam_trap_position_y.md) | Y coordinate of beam trap |
| [beam_trap_type](beam_trap_type.md) | Type of beam trap (if any) |
| [beamline_id](beamline_id.md) | Beamline identifier at synchrotron/neutron facility |
| [bfactor_dose_weighting](bfactor_dose_weighting.md) | B-factor for dose weighting, typically specified in Angstroms squared |
| [binding_affinity](binding_affinity.md) | Binding affinity value |
| [binding_affinity_type](binding_affinity_type.md) | Type of binding measurement (Kd, Ki, IC50) |
| [binding_affinity_unit](binding_affinity_unit.md) | Unit of binding affinity |
| [binding_energy](binding_energy.md) | Calculated binding energy (kcal/mol) |
| [binding_site_residues](binding_site_residues.md) | Residues involved in ligand binding |
| [binning](binning.md) | Binning factor applied during motion correction |
| [binning_from_frames](binning_from_frames.md) | Binning factor applied going from the recorded movie frames to the images in ... |
| [biological_assembly](biological_assembly.md) | Whether this represents a biological assembly |
| [biophysical_properties](biophysical_properties.md) | Measured or predicted biophysical properties |
| [blot_force](blot_force.md) | Blotting force setting |
| [blot_number](blot_number.md) | Number of blots applied |
| [blot_time](blot_time.md) | Blotting time, typically specified in seconds (range: 0 |
| [blotter_height](blotter_height.md) | Blotter height setting |
| [blotter_setting](blotter_setting.md) | Blotter setting value |
| [book_isbn](book_isbn.md) |  |
| [book_publisher](book_publisher.md) |  |
| [book_publisher_city](book_publisher_city.md) |  |
| [book_title](book_title.md) | For a chapter, the title of the book |
| [box_padding](box_padding.md) | Minimum distance from solute to box edge, typically in Angstroms |
| [box_shape](box_shape.md) | Simulation box geometry (e |
| [box_size](box_size.md) | Particle box size in pixels |
| [buffer_composition](buffer_composition.md) | Buffer composition including pH, salts, additives |
| [buffer_matching_protocol](buffer_matching_protocol.md) | Protocol for buffer matching |
| [c2_aperture](c2_aperture.md) | C2 aperture size in micrometers |
| [calibrated_pixel_size](calibrated_pixel_size.md) | Calibrated pixel size, typically specified in Angstroms per pixel |
| [calibration_standard](calibration_standard.md) | Reference standard used for calibration |
| [camera_binning](camera_binning.md) | Camera binning factor |
| [camera_length](camera_length.md) | Camera length for electron diffraction (e |
| [cc_anomalous](cc_anomalous.md) | Anomalous correlation coefficient |
| [cc_half](cc_half.md) | Half-set correlation coefficient CC(1/2) |
| [cell_path_length](cell_path_length.md) | Path length, typically specified in millimeters (mm) |
| [cell_type](cell_type.md) | Cell type if applicable (e |
| [cellular_component](cellular_component.md) | The part of the cell this sample consists of or was prepared to target, as a ... |
| [chain_id](chain_id.md) | Chain identifier in the PDB structure |
| [chain_ids](chain_ids.md) | Chain identifiers this protein occupies in the deposited structure, where the... |
| [chamber_temperature](chamber_temperature.md) | Chamber temperature, typically specified in degrees Celsius |
| [channel_name](channel_name.md) | Name of the fluorescence channel (e |
| [characteristic_features](characteristic_features.md) | Key features of this conformation |
| [charge_method](charge_method.md) | Method used to assign partial charges to the ligand (e |
| [chebi_id](chebi_id.md) | ChEBI identifier as a CURIE (CHEBI:30616) |
| [checksum](checksum.md) | SHA-256 checksum for data integrity |
| [chemical_class](chemical_class.md) | Broad chemical kind: ion, lipid, detergent, carbohydrate, nucleotide,  |
| [clashscore](clashscore.md) | MolProbity clashscore |
| [cleavage_site](cleavage_site.md) | Protease cleavage site sequence |
| [cleavage_temperature_c](cleavage_temperature_c.md) | Temperature during cleavage in Celsius |
| [cleavage_time_h](cleavage_time_h.md) | Duration of protease cleavage in hours |
| [clinical_significance](clinical_significance.md) | Clinical significance |
| [cloning_method](cloning_method.md) | Method used for cloning (e |
| [clustering_method](clustering_method.md) | Method used for conformational clustering |
| [codon_optimization_organism](codon_optimization_organism.md) | Organism for which codons were optimized |
| [coevolved_residues](coevolved_residues.md) | Pairs of coevolved residues |
| [collection_mode](collection_mode.md) | Mode of data collection |
| [color_channels](color_channels.md) | Color channels present (e |
| [coma](coma.md) | Coma aberration, typically specified in nanometers |
| [completed_at](completed_at.md) | Workflow completion time |
| [completeness](completeness.md) | Data completeness, typically specified as a percentage (0-100) |
| [completeness_high_res_shell_percent](completeness_high_res_shell_percent.md) | Completeness in highest resolution shell, typically specified as a percentage... |
| [completeness_percent](completeness_percent.md) | Data completeness as a percentage (0-100) |
| [complex_stability](complex_stability.md) | Stability assessment of the complex |
| [component_type](component_type.md) | What kind of thing this component is |
| [components](components.md) | Buffer components and their concentrations |
| [compute_resources](compute_resources.md) | Computational resources used |
| [concentration](concentration.md) | Sample concentration, typically specified in mg/mL or µM |
| [concentration_method](concentration_method.md) | Method used to concentrate protein |
| [concentration_series](concentration_series.md) | Concentration values for series measurements |
| [condition](condition.md) | State of health of the organism or cells the sample was taken from: a disease... |
| [confidence_precision](confidence_precision.md) | Share of the located objects that are truly the object, typically specified a... |
| [confidence_recall](confidence_recall.md) | Share of the true objects that were located, typically specified as a percent... |
| [confidence_score](confidence_score.md) | Confidence score for the annotation (range: 0-1) |
| [configuration](configuration.md) | Optical/mechanical configuration details |
| [conformational_ensemble](conformational_ensemble.md) | Conformational states and dynamics |
| [conformational_state](conformational_state.md) | Label of the conformational state or class this output describes, for a workf... |
| [conformational_states](conformational_states.md) | Individual conformational states |
| [conservation_method](conservation_method.md) | Method used for conservation analysis |
| [conservation_score](conservation_score.md) | Evolutionary conservation score (range: 0-1) |
| [conserved_residues](conserved_residues.md) | Highly conserved residues |
| [constraint_algorithm](constraint_algorithm.md) | Bond constraint algorithm (e |
| [construct](construct.md) | Construct description (e |
| [construct_description](construct_description.md) | Human-readable description of the construct |
| [construct_id](construct_id.md) | Unique identifier for this construct |
| [contrast_method](contrast_method.md) | Contrast enhancement method used |
| [control_system](control_system.md) | Low-level control system for device communication |
| [copy_number](copy_number.md) | Copies of this component per assembly in the sample (4 for the subunits of a ... |
| [corresponding](corresponding.md) | Whether this person is a corresponding author for the study |
| [country](country.md) | Country the organization is located in |
| [cpu_hours](cpu_hours.md) | CPU hours used, measured in hours |
| [creation_date](creation_date.md) | File creation date |
| [cross_references](cross_references.md) | Cross-references to external databases other than UniProt (Pfam, InterPro, Ch... |
| [cryo_protectant](cryo_protectant.md) | Cryoprotectant used for crystal cooling |
| [cryoem_preparation](cryoem_preparation.md) | Grid, vitrification, staining and embedding detail, where preparation_type is... |
| [cryogen](cryogen.md) | Cryogen the grid was plunged into (ETHANE, ETHANE-PROPANE, NITROGEN) |
| [cryoprotectant](cryoprotectant.md) | Cryoprotectant used |
| [cryoprotectant_concentration](cryoprotectant_concentration.md) | Cryoprotectant concentration, typically specified as a percentage |
| [crystal_cooling_capability](crystal_cooling_capability.md) | Crystal cooling system available |
| [crystal_id](crystal_id.md) | Identifier for the specific crystal used |
| [crystal_notes](crystal_notes.md) | Additional notes about crystal quality and handling |
| [crystal_size_um](crystal_size_um.md) | Crystal dimensions in micrometers (length x width x height) |
| [crystallization_conditions](crystallization_conditions.md) | Complete description of crystallization conditions including precipitant, pH,... |
| [crystallization_method](crystallization_method.md) | Method used for crystallization |
| [crystallization_ph](crystallization_ph.md) | pH of the crystallization condition |
| [cs](cs.md) | Spherical aberration (Cs) in millimeters |
| [cs_corrector](cs_corrector.md) | Spherical aberration corrector present |
| [cs_used_in_estimation](cs_used_in_estimation.md) | Spherical aberration (Cs) value used during CTF estimation, typically specifi... |
| [ctf_corrected](ctf_corrected.md) | Whether the tomogram was corrected for the contrast transfer function |
| [ctf_estimation_params](ctf_estimation_params.md) | CTF estimation specific parameters |
| [ctf_quality_score](ctf_quality_score.md) | CTF estimation quality score |
| [culture_volume_l](culture_volume_l.md) | Culture volume, typically specified in liters (L) |
| [current_status](current_status.md) | Current operational status |
| [daq_system](daq_system.md) | Data acquisition system used for experiment orchestration |
| [data_collection_strategy](data_collection_strategy.md) | Strategy for data collection |
| [data_files](data_files.md) | All data files |
| [data_type](data_type.md) | Type of data in the file |
| [database_cross_references](database_cross_references.md) | Records for this study in other archives: the PDB entry and its DOI, the EMDB... |
| [database_id](database_id.md) | Identifier in the external database |
| [database_name](database_name.md) | Name of the external database |
| [database_url](database_url.md) | URL to the database entry |
| [date_added](date_added.md) | Date when sample was added to study |
| [definition](definition.md) | The formal definition or meaning of the ontology term |
| [defocus](defocus.md) | Defocus value, typically specified in micrometers |
| [defocus_range_increment](defocus_range_increment.md) | Defocus range increment, typically specified in micrometers |
| [defocus_range_max](defocus_range_max.md) | Maximum defocus range, typically specified in micrometers |
| [defocus_range_min](defocus_range_min.md) | Minimum defocus range, typically specified in micrometers |
| [defocus_search_max](defocus_search_max.md) | Maximum defocus search range, typically specified in micrometers |
| [defocus_search_min](defocus_search_min.md) | Minimum defocus search range, typically specified in micrometers |
| [defocus_step](defocus_step.md) | Defocus search step, typically specified in micrometers |
| [defocus_target](defocus_target.md) | Target defocus value, typically specified in micrometers |
| [defocus_u](defocus_u.md) | Defocus U, typically specified in micrometers |
| [defocus_v](defocus_v.md) | Defocus V, typically specified in micrometers |
| [delta_delta_g](delta_delta_g.md) | Change in folding free energy (kcal/mol) |
| [deposited_to_pdb](deposited_to_pdb.md) | Whether structure was deposited to PDB |
| [deposition_date](deposition_date.md) | Date the dataset was first deposited with the archive it was loaded from (YYY... |
| [description](description.md) | A detailed textual description of this entity |
| [detector](detector.md) | Run-specific detector identifier or detector component used for data collecti... |
| [detector_description](detector_description.md) | Free-text description of the detector |
| [detector_dimensions](detector_dimensions.md) | Detector dimensions in pixels (e |
| [detector_distance](detector_distance.md) | Distance from sample to detector, typically specified in millimeters (mm) |
| [detector_distance_max](detector_distance_max.md) | Maximum detector distance in mm |
| [detector_distance_min](detector_distance_min.md) | Minimum detector distance in mm |
| [detector_distance_mm](detector_distance_mm.md) | Detector distance, typically specified in millimeters |
| [detector_manufacturer](detector_manufacturer.md) | Detector manufacturer (e |
| [detector_mode](detector_mode.md) | Supported or default detector operating mode |
| [detector_model](detector_model.md) | Detector model (e |
| [detector_name](detector_name.md) | User-assigned detector name |
| [detector_position](detector_position.md) | Physical position of detector in microscope (e |
| [detector_technology](detector_technology.md) | Generic detector technology type |
| [detector_type](detector_type.md) | Type of detector |
| [detectors](detectors.md) | List of detectors associated with the instrument |
| [development_stage](development_stage.md) | Developmental stage of the organism the sample was taken from (e |
| [dimensions_x](dimensions_x.md) | Width of each image in the stack, typically specified in pixels |
| [dimensions_y](dimensions_y.md) | Height of each image in the stack, typically specified in pixels |
| [dimensions_z](dimensions_z.md) | Number of images in the stack file, typically specified in images |
| [disease_association](disease_association.md) | Associated disease or phenotype |
| [disorder_probability](disorder_probability.md) | Probability of disorder (range: 0-1) |
| [dissociation_constant](dissociation_constant.md) | Experimental Kd if available |
| [doe_office](doe_office.md) | Sponsoring DOE office, e |
| [doi](doi.md) | DOI as a CURIE (doi:10 |
| [domain_assignment](domain_assignment.md) | Domain database assignment (CATH, SCOP, Pfam) |
| [domain_id](domain_id.md) | Domain identifier from domain database |
| [dose](dose.md) | Electron dose in e-/Å² |
| [dose_per_frame](dose_per_frame.md) | Electron dose per frame in e-/Angstrom^2 |
| [dose_per_tilt](dose_per_tilt.md) | Electron dose applied at each tilt step, typically specified in e-/Angstrom^2 |
| [dose_rate](dose_rate.md) | Dose rate, typically specified in e-/pixel/s or e-/Angstrom^2/s |
| [dose_weighting](dose_weighting.md) | Whether dose weighting was applied |
| [drift_total](drift_total.md) | Total drift, typically specified in Angstroms |
| [drop_ratio_protein_to_reservoir](drop_ratio_protein_to_reservoir.md) | Ratio of protein to reservoir solution in drop (e |
| [drop_volume](drop_volume.md) | Total drop volume, typically specified in nanoliters |
| [drop_volume_nl](drop_volume_nl.md) | Total drop volume, typically specified in nanoliters |
| [druggability_score](druggability_score.md) | Druggability score of the binding site (range: 0-1) |
| [dual_tilt_axis_rotation](dual_tilt_axis_rotation.md) | Rotation between the two tilt axes in a dual-axis tomography acquisition, typ... |
| [duration](duration.md) | Storage duration |
| [duration_ns](duration_ns.md) | Duration of this simulation stage in nanoseconds |
| [dwell_time](dwell_time.md) | Dwell time per pixel, typically specified in milliseconds |
| [ec_number](ec_number.md) | Enzyme Commission number for catalytic sites |
| [ec_numbers](ec_numbers.md) | Enzyme Commission numbers, where the protein is an enzyme (e |
| [effect_on_function](effect_on_function.md) | Effect on protein function |
| [effect_on_stability](effect_on_stability.md) | Effect on protein stability |
| [electron_source](electron_source.md) | Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN) |
| [elements_measured](elements_measured.md) | Elements detected and measured |
| [elution_buffer](elution_buffer.md) | Buffer composition for elution |
| [email](email.md) | Contact email address |
| [embedding_material](embedding_material.md) | Embedding medium (trehalose, glucose, tannin, vitreous ice is not embedding) |
| [emission_filter](emission_filter.md) | Specifications of the emission filter |
| [emission_wavelength](emission_wavelength.md) | Emission wavelength, typically specified in nanometers |
| [end_date](end_date.md) | Date the affiliation ended, where known and ended |
| [end_time](end_time.md) | Data collection end timestamp |
| [energy](energy.md) | Beam energy |
| [energy_filter_make](energy_filter_make.md) | Energy filter manufacturer |
| [energy_filter_model](energy_filter_model.md) | Energy filter model |
| [energy_filter_present](energy_filter_present.md) | Whether energy filter is present |
| [energy_filter_slit_width](energy_filter_slit_width.md) | Energy filter slit width in eV |
| [energy_landscape](energy_landscape.md) | Description of the energy landscape |
| [energy_max](energy_max.md) | Maximum X-ray energy in keV |
| [energy_min](energy_min.md) | Minimum X-ray energy in keV |
| [ensemble](ensemble.md) | Thermodynamic ensemble for the simulation stage |
| [environment](environment.md) | Textual description of environmental conditions |
| [enzyme](enzyme.md) | Enzyme responsible for modification |
| [equil_free_duration_ns](equil_free_duration_ns.md) | Duration of unrestrained equilibration in nanoseconds |
| [equil_restrained_duration_ns](equil_restrained_duration_ns.md) | Duration of restrained equilibration in nanoseconds |
| [error](error.md) | Experimental error or uncertainty |
| [ethane_temperature](ethane_temperature.md) | Ethane temperature, typically specified in degrees Celsius |
| [evidence](evidence.md) | Kind of evidence for the interaction |
| [evidence_code](evidence_code.md) | Evidence and Conclusion Ontology (ECO) code |
| [evidence_type](evidence_type.md) | Type of evidence supporting this annotation |
| [evolutionary_conservation](evolutionary_conservation.md) | Evolutionary conservation data |
| [excitation_filter](excitation_filter.md) | Specifications of the excitation filter |
| [excitation_wavelength](excitation_wavelength.md) | Excitation wavelength, typically specified in nanometers |
| [experiment_code](experiment_code.md) | Human-friendly laboratory or facility identifier for the experiment (e |
| [experiment_date](experiment_date.md) | Date of the experiment |
| [experiment_id](experiment_id.md) | The experiment run (data collection session) during which this tilt series wa... |
| [experiment_instrument_associations](experiment_instrument_associations.md) | Links between experiments and instruments (M:N) |
| [experiment_person_associations](experiment_person_associations.md) | Links between experiment runs and people (M:N with role) |
| [experiment_runs](experiment_runs.md) | All experiment runs (data collection sessions) |
| [experiment_sample_associations](experiment_sample_associations.md) | Links between experiments and samples (M:N with role) |
| [experimental_conditions](experimental_conditions.md) | Environmental and experimental conditions |
| [experimental_method](experimental_method.md) | Specific experimental method for structure determination (particularly for di... |
| [exposure_time](exposure_time.md) | Exposure time per image, typically specified in seconds (s) |
| [exposure_time_per_frame](exposure_time_per_frame.md) | Exposure time per frame, typically specified in milliseconds |
| [expression_system](expression_system.md) | Expression system used |
| [facility_code](facility_code.md) | The FacilityEnum term this organization corresponds to, where it is one of th... |
| [facility_name](facility_name.md) | Name of the research facility where the instrument is located |
| [facility_organization_id](facility_organization_id.md) | The Organization that operates this instrument's facility |
| [facility_ror](facility_ror.md) | Research Organization Registry (ROR) identifier for the facility |
| [facility_type](facility_type.md) | For a research facility, the kind of facility it is |
| [family_name](family_name.md) | Family name, where the name has been parsed into parts |
| [feature_type](feature_type.md) | Type of structural feature |
| [fiducial_alignment_status](fiducial_alignment_status.md) | Whether the alignment the tomogram was reconstructed from used fiducial marke... |
| [fiducial_size](fiducial_size.md) | Size of fiducial markers used for tomographic alignment |
| [field_strength](field_strength.md) | Magnetic field strength, as the proton frequency in MHz |
| [file_format](file_format.md) | File format |
| [file_id](file_id.md) | The file holding the image stack of this tilt series |
| [file_ids](file_ids.md) | Files holding the alignment, such as IMOD  |
| [file_name](file_name.md) | Name of the file |
| [file_path](file_path.md) | Path to the file |
| [file_role](file_role.md) | Role of the file (raw, intermediate, final, diagnostic, metadata) |
| [file_size_bytes](file_size_bytes.md) | File size in bytes |
| [final_buffer](final_buffer.md) | Final buffer composition after purification |
| [final_concentration_mg_per_ml](final_concentration_mg_per_ml.md) | Final protein concentration in mg/mL |
| [flash_cooling_method](flash_cooling_method.md) | Flash cooling protocol |
| [fluorophore](fluorophore.md) | Name or type of fluorophore used |
| [flux](flux.md) | Beam flux |
| [flux_density](flux_density.md) | Photon flux density in photons/s/mm² |
| [flux_end](flux_end.md) | Photon flux at end of data collection, typically specified in photons per sec... |
| [flux_photons_per_s](flux_photons_per_s.md) | Photon flux, typically specified in photons per second |
| [frame_grouping](frame_grouping.md) | Number of frames grouped together |
| [frame_rate](frame_rate.md) | Frame rate, typically specified in frames per second |
| [frames](frames.md) | Number of frames in the movie |
| [frames_per_movie](frames_per_movie.md) | Number of frames per movie |
| [frames_per_second](frames_per_second.md) | Frame acquisition rate |
| [free_energy](free_energy.md) | Relative free energy (kcal/mol) |
| [fsc_curve](fsc_curve.md) | Fourier Shell Correlation curve data |
| [fsc_value](fsc_value.md) | FSC values corresponding to each resolution |
| [full_name](full_name.md) | Full formal name of the person, as they write it in publications |
| [function_description](function_description.md) | Free-text summary of molecular function, typically from UniProt |
| [functional_effect](functional_effect.md) | Known functional effect of this PTM |
| [functional_impact_description](functional_impact_description.md) | Description of functional impact |
| [functional_importance](functional_importance.md) | Description of functional importance |
| [functional_sites](functional_sites.md) | Functional site annotations for proteins in the sample |
| [gene_name](gene_name.md) | Primary gene symbol (e |
| [gene_synthesis_provider](gene_synthesis_provider.md) | Company or facility that synthesized the gene |
| [given_name](given_name.md) | Given (personal) name, where the name has been parsed into parts |
| [glow_discharge_applied](glow_discharge_applied.md) | Whether glow discharge treatment was applied |
| [glow_discharge_atmosphere](glow_discharge_atmosphere.md) | Glow discharge atmosphere (air, amylamine) |
| [glow_discharge_current](glow_discharge_current.md) | Glow discharge current, typically specified in milliamperes |
| [glow_discharge_pressure](glow_discharge_pressure.md) | Glow discharge pressure, typically specified in millibars |
| [glow_discharge_time](glow_discharge_time.md) | Glow discharge time, typically specified in seconds |
| [go_terms](go_terms.md) | Gene Ontology annotations as CURIEs (e |
| [gold_standard](gold_standard.md) | Whether gold-standard refinement was used |
| [goniometer_type](goniometer_type.md) | Type of goniometer |
| [gpu_hours](gpu_hours.md) | GPU hours used, measured in hours |
| [grid_material](grid_material.md) | Grid material |
| [grid_quality](grid_quality.md) | Cryo-EM specific quality assessments of the imaged grid (ice contamination, i... |
| [grid_square_id](grid_square_id.md) | Grid square identifier |
| [grid_type](grid_type.md) | Type of EM grid used |
| [ground_truth_status](ground_truth_status.md) | Whether the annotator considers this annotation ground truth |
| [ground_truth_used](ground_truth_used.md) | What the precision and recall were measured against: another annotation, a fi... |
| [growth_temperature_c](growth_temperature_c.md) | Growth temperature, typically specified in degrees Celsius |
| [gunlens](gunlens.md) | Gun lens setting |
| [harvest_timepoint](harvest_timepoint.md) | Time point when cells were harvested |
| [heat_duration_ns](heat_duration_ns.md) | Duration of the heating phase in nanoseconds |
| [helical_rise](helical_rise.md) | Axial rise per subunit for a helical reconstruction, in angstroms |
| [helical_twist](helical_twist.md) | Angular rotation per subunit for a helical reconstruction, in degrees |
| [hic_column](hic_column.md) | Hydrophobic interaction column used |
| [hole_id](hole_id.md) | Hole identifier within grid square |
| [hole_size](hole_size.md) | Hole size, typically specified in micrometers (range: 0 |
| [holes_per_group](holes_per_group.md) | Number of holes per group |
| [host_strain_or_cell_line](host_strain_or_cell_line.md) | Specific strain or cell line used (e |
| [humidity](humidity.md) | Humidity, typically specified as a percentage (0-100) |
| [humidity_percentage](humidity_percentage.md) | Chamber humidity during vitrification (range: 0-100), typically specified as ... |
| [hydrogen_mass_repartitioning](hydrogen_mass_repartitioning.md) | Whether hydrogen mass repartitioning (HMR) was applied to enable larger times... |
| [i_over_sigma](i_over_sigma.md) | Mean I/sigma(I) - signal to noise ratio |
| [i_zero](i_zero.md) | Forward scattering intensity I(0) |
| [ice_contamination](ice_contamination.md) | Assessment of ice contamination level on the cryo-EM grid |
| [ice_quality](ice_quality.md) | Assessment of vitreous ice thickness/quality for data collection |
| [ice_thickness_estimate](ice_thickness_estimate.md) | Estimated ice thickness, typically specified in nanometers |
| [id](id.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... |
| [iex_column](iex_column.md) | Ion-exchange column used |
| [illumination_mode](illumination_mode.md) | Illumination mode (FLOOD BEAM, SPOT SCAN) |
| [illumination_type](illumination_type.md) | Type of illumination (brightfield, darkfield, phase contrast, DIC) |
| [image_type](image_type.md) | Which Image class this record is: `Image` or the name of one of its subclasse... |
| [images](images.md) | All images |
| [imaging_mode](imaging_mode.md) | Imaging mode for electron microscopy |
| [in_plane_rotation](in_plane_rotation.md) | In-plane rotation of this image, as a 2x2 rotation matrix |
| [inchi](inchi.md) | IUPAC InChI string for the structure |
| [inchikey](inchikey.md) | InChIKey hash of the InChI, the 27-character form used for exact-structure lo... |
| [indexer_module](indexer_module.md) | Indexing module used (e |
| [inducer_concentration](inducer_concentration.md) | Concentration of induction agent |
| [induction_agent](induction_agent.md) | Agent used to induce expression (e |
| [induction_temperature_c](induction_temperature_c.md) | Temperature during induction, typically specified in degrees Celsius |
| [induction_time_h](induction_time_h.md) | Duration of induction, typically specified in hours |
| [initial_hit_condition](initial_hit_condition.md) | Description of initial crystallization hit condition |
| [initial_temperature](initial_temperature.md) | Starting temperature for heating stage in Kelvin |
| [input_type](input_type.md) | Type of input for the workflow |
| [insert_boundaries](insert_boundaries.md) | Start and end positions of insert in vector |
| [installation_date](installation_date.md) | Date of instrument installation |
| [instrument_category](instrument_category.md) | Category distinguishing beamlines from laboratory equipment |
| [instrument_code](instrument_code.md) | Human-friendly facility or laboratory identifier for the instrument (e |
| [instrument_id](instrument_id.md) | Reference to the instrument |
| [instrument_registry_id](instrument_registry_id.md) | Controlled-vocabulary identifier linking this instrument to its canonical ent... |
| [instrument_type](instrument_type.md) | Which Instrument class this record is: `Instrument` or the name of one of its... |
| [instruments](instruments.md) | All instruments used across studies |
| [integrator_module](integrator_module.md) | Integration module used |
| [interaction_distance](interaction_distance.md) | Distance criteria for interaction (Angstroms) |
| [interaction_evidence](interaction_evidence.md) | Evidence for this interaction |
| [interaction_status](interaction_status.md) | Whether the interaction is the design of the sample, expected from prior work... |
| [interaction_type](interaction_type.md) | What the subject does to the object |
| [interface_area](interface_area.md) | Buried surface area at interface (Ų) |
| [interface_residues](interface_residues.md) | Residues at the interaction interface |
| [ion_neutralization](ion_neutralization.md) | Whether counterions were added to neutralize the system |
| [ion_species](ion_species.md) | Ion species added (e |
| [ionic_strength](ionic_strength.md) | Ionic strength, typically specified in molar (mol/L) |
| [is_aligned](is_aligned.md) | Whether the images in this stack have already been aligned to one another |
| [is_author_submitted](is_author_submitted.md) | Whether the dataset's authors deposited this tomogram, as opposed to an archi... |
| [is_cofactor](is_cofactor.md) | Whether the ligand is a cofactor |
| [is_doe_facility](is_doe_facility.md) | Whether this is a US Department of Energy facility |
| [is_drug_like](is_drug_like.md) | Whether the ligand has drug-like properties |
| [is_primary](is_primary.md) | Whether this is the study's primary citation |
| [ispyb_auto_proc_program_id](ispyb_auto_proc_program_id.md) | ISPyB AutoProcProgram |
| [ispyb_auto_proc_scaling_id](ispyb_auto_proc_scaling_id.md) | ISPyB AutoProcScaling |
| [ispyb_data_collection_id](ispyb_data_collection_id.md) | ISPyB DataCollection |
| [ispyb_session_id](ispyb_session_id.md) | ISPyB BLSession |
| [issue](issue.md) |  |
| [journal](journal.md) | Full journal name |
| [journal_abbreviation](journal_abbreviation.md) | Journal abbreviation as the source gives it ('Cell Res |
| [journal_country](journal_country.md) | Country of the journal's publisher, as the source records it |
| [journal_issn](journal_issn.md) | Journal ISSN |
| [keywords](keywords.md) | Keywords or tags describing the dataset for search and categorization |
| [label](label.md) | The human-readable label or name of the ontology term |
| [language](language.md) |  |
| [laser_power](laser_power.md) | Laser power, typically specified in milliwatts |
| [last_revision_date](last_revision_date.md) | Date of the archive's most recent revision of the dataset (YYYY-MM-DD) |
| [last_updated](last_updated.md) | Date of last update |
| [ligand](ligand.md) | Ligand or small molecule bound to sample, as the facility recorded it |
| [ligand_force_field](ligand_force_field.md) | Force field for small-molecule ligand (e |
| [ligand_id](ligand_id.md) | Ligand identifier (ChEMBL, ChEBI, PubChem) |
| [ligand_interactions](ligand_interactions.md) | Small molecule interaction annotations |
| [ligand_name](ligand_name.md) | Common name of the ligand |
| [ligand_smiles](ligand_smiles.md) | SMILES representation of the ligand |
| [ligands](ligands.md) | Bound ligands or cofactors, as free text |
| [ligands_cofactors](ligands_cofactors.md) | Ligands or cofactors modeled in the structure |
| [lims_system](lims_system.md) | Laboratory Information Management System used at this beamline |
| [link_name](link_name.md) | Readable name for the link (e |
| [link_type](link_type.md) | What the link points at |
| [link_url](link_url.md) | Address of the resource |
| [location](location.md) | Free-text location, e |
| [loop_size](loop_size.md) | Loop size, typically specified in micrometers |
| [lysis_buffer](lysis_buffer.md) | Buffer composition for lysis |
| [lysis_method](lysis_method.md) | Method used for cell lysis |
| [m11](m11.md) | Row 1, column 1 |
| [m12](m12.md) | Row 1, column 2 |
| [m13](m13.md) | Row 1, column 3 |
| [m14](m14.md) | Row 1, column 4 |
| [m21](m21.md) | Row 2, column 1 |
| [m22](m22.md) | Row 2, column 2 |
| [m23](m23.md) | Row 2, column 3 |
| [m24](m24.md) | Row 2, column 4 |
| [m31](m31.md) | Row 3, column 1 |
| [m32](m32.md) | Row 3, column 2 |
| [m33](m33.md) | Row 3, column 3 |
| [m34](m34.md) | Row 3, column 4 |
| [m41](m41.md) | Row 4, column 1 |
| [m42](m42.md) | Row 4, column 2 |
| [m43](m43.md) | Row 4, column 3 |
| [m44](m44.md) | Row 4, column 4 |
| [magnification](magnification.md) | Magnification used during data collection |
| [mail_in_service](mail_in_service.md) | Whether mail-in sample service is available |
| [manufacturer](manufacturer.md) | Instrument manufacturer |
| [map_sharpening_bfactor](map_sharpening_bfactor.md) | B-factor used for map sharpening, typically specified in Angstroms squared (Å... |
| [mask_label](mask_label.md) | Voxel value that marks the annotated object, for a mask file that labels seve... |
| [mass_shift](mass_shift.md) | Mass change due to modification (Da) |
| [matthews_coefficient](matthews_coefficient.md) | Matthews coefficient V_M of the crystal, in cubic angstroms per dalton |
| [maximum_numeric_value](maximum_numeric_value.md) | The maximum value part, expressed as a number, of the quantity value when the... |
| [md_simulation_params](md_simulation_params.md) | Molecular dynamics simulation parameters |
| [mean_i_over_sigma_i](mean_i_over_sigma_i.md) | Mean I/sigma(I) |
| [measurement_conditions](measurement_conditions.md) | Conditions under which measurement was made |
| [medium](medium.md) | Growth medium used |
| [memory_gb](memory_gb.md) | Maximum memory used, typically specified in gigabytes (GB) |
| [method](method.md) | Crystallization method used |
| [method_description](method_description.md) | How the annotation was made, in words (e |
| [method_links](method_links.md) | Links to the method's source code, model weights, documentation or website |
| [method_type](method_type.md) | How far the annotation was made by hand or by software |
| [microscope_image_corrector](microscope_image_corrector.md) | Image corrector setup used for this tilt series, where there was one |
| [microscope_software](microscope_software.md) | Microscope control software (e |
| [microscope_software_version](microscope_software_version.md) | Software version |
| [minimization_max_cycles](minimization_max_cycles.md) | Maximum number of minimization cycles |
| [minimization_steepest_descent_cycles](minimization_steepest_descent_cycles.md) | Number of initial steepest-descent cycles before switching to conjugate gradi... |
| [minimum_numeric_value](minimum_numeric_value.md) | The minimum value part, expressed as a number, of the quantity value when the... |
| [model](model.md) | Instrument model |
| [model_file_path](model_file_path.md) | Path to deep learning model file if using a local or custom trained model fil... |
| [model_name](model_name.md) | Name or identifier of the deep learning model (e |
| [model_source](model_source.md) | Source or software associated with the model (e |
| [modification_group](modification_group.md) | Chemical group added (e |
| [modification_type](modification_type.md) | Type of PTM |
| [modifications](modifications.md) | Post-translational modifications or chemical modifications |
| [modified_residue](modified_residue.md) | Residue that is modified |
| [molecular_composition](molecular_composition.md) | Free-text description of molecular composition including sequences, modificat... |
| [molecular_formula](molecular_formula.md) | Molecular formula (e |
| [molecular_signatures](molecular_signatures.md) | Identified molecular signatures or peaks |
| [molecular_weight](molecular_weight.md) | Molecular weight, typically specified in kilodaltons (kDa) |
| [molecular_weight_theoretical](molecular_weight_theoretical.md) | Mass computed from the canonical sequence, typically in kDa |
| [molprobity_score](molprobity_score.md) | Overall MolProbity score |
| [monochromator_type](monochromator_type.md) | Type of monochromator |
| [motion_correction_params](motion_correction_params.md) | Motion correction specific parameters |
| [mounting_method](mounting_method.md) | Crystal mounting method |
| [mounting_temperature](mounting_temperature.md) | Temperature during mounting, typically specified in Kelvin |
| [multiplicity](multiplicity.md) | Data multiplicity (redundancy) |
| [mutation](mutation.md) | Mutation in standard notation (e |
| [mutation_effects](mutation_effects.md) | Effects of mutations present in the sample |
| [mutation_type](mutation_type.md) | Type of mutation |
| [mutations](mutations.md) | Mutations present in the sample |
| [n_observations](n_observations.md) | Number of observations in the shell before merging |
| [n_total_observations](n_total_observations.md) | Total number of observations (before merging) |
| [n_total_unique](n_total_unique.md) | Total number of unique reflections |
| [n_unique](n_unique.md) | Number of unique reflections in the shell |
| [ncbi_taxid](ncbi_taxid.md) | NCBI Taxonomy ID for source organism |
| [ncc_score](ncc_score.md) | Normalized cross-correlation score threshold |
| [ncs_used](ncs_used.md) | Whether Non-Crystallographic Symmetry restraints were used |
| [net_charge](net_charge.md) | Target net charge of the system after ion addition |
| [nominal_defocus](nominal_defocus.md) | Nominal defocus value, typically specified in micrometers |
| [nominal_pixel_size](nominal_pixel_size.md) | Nominal pixel size at the specimen for the chosen magnification and binning, ... |
| [nonbonded_cutoff](nonbonded_cutoff.md) | Cutoff for non-bonded interactions, typically in Angstroms |
| [nucleic_acid_id](nucleic_acid_id.md) | The NucleicAcid record, where component_type is nucleic_acid |
| [nucleic_acid_name](nucleic_acid_name.md) | Name as the depositor or database gives it (e |
| [nucleic_acid_type](nucleic_acid_type.md) | Chemical type of the polymer: DNA, RNA, a DNA/RNA hybrid, or an analogue |
| [nucleic_acids](nucleic_acids.md) | All nucleic acids referenced by samples in this dataset, one record per stran... |
| [nucleotide_sequence](nucleotide_sequence.md) | Sequence in one-letter code, written 5' to 3' |
| [number_of_guides](number_of_guides.md) | Number of neutron guides |
| [number_of_images](number_of_images.md) | Total number of diffraction images collected |
| [number_of_particles](number_of_particles.md) | Number of particle images the workflow used |
| [number_of_particles_selected](number_of_particles_selected.md) | Number of particles the picking step selected |
| [number_of_scans](number_of_scans.md) | Number of scans averaged for the spectrum |
| [number_of_tilt_images](number_of_tilt_images.md) | Number of images collected in the tilt series |
| [number_of_waters](number_of_waters.md) | Number of water molecules modeled |
| [numeric_value](numeric_value.md) | The numerical part of a quantity value, expressed as a number |
| [numerical_aperture](numerical_aperture.md) | Numerical aperture of the objective lens |
| [object_count](object_count.md) | Number of objects located |
| [object_description](object_description.md) | Anything about the located objects that the name and state do not say |
| [object_id](object_id.md) | The component acted on, bound or hosting |
| [object_name](object_name.md) | Name of the kind of object located, as the annotator gave it (e |
| [object_site](object_site.md) | Where on the object the interaction takes place, in the same form as subject_... |
| [object_state](object_state.md) | State of the located objects, where the annotation distinguishes one (e |
| [objective_aperture](objective_aperture.md) | Objective aperture size in micrometers |
| [observed_molecular_weight](observed_molecular_weight.md) | Mass as measured for this preparation (mass spectrometry, SEC-MALS, SAXS), ty... |
| [od600_at_induction](od600_at_induction.md) | Optical density at 600nm when induction was started |
| [offset_x](offset_x.md) | Offset along x of this tomogram relative to the canonical tomogram of its til... |
| [offset_y](offset_y.md) | Offset along y of this tomogram relative to the canonical tomogram of its til... |
| [offset_z](offset_z.md) | Offset along z of this tomogram relative to the canonical tomogram of its til... |
| [oligomeric_state](oligomeric_state.md) | Oligomeric state of the sample (e |
| [omim_id](omim_id.md) | OMIM database identifier |
| [ontology](ontology.md) | The ontology or controlled vocabulary this term comes from (e |
| [ontology_term](ontology_term.md) | Ontology term naming a component that has no entity table: the NCBI Taxonomy ... |
| [operator_id](operator_id.md) | Identifier or name of the person who performed the sample preparation (e |
| [optimization_strategy](optimization_strategy.md) | Strategy used to optimize crystals |
| [optimized_condition](optimized_condition.md) | Final optimized crystallization condition |
| [orcid](orcid.md) | ORCID identifier for the person |
| [organism](organism.md) | Source organism for the sample (e |
| [organism_id](organism_id.md) | NCBI taxonomy ID |
| [organism_name](organism_name.md) | Scientific name of the source organism |
| [organization_id](organization_id.md) | Reference to the organization |
| [organization_type](organization_type.md) | What kind of organization this is |
| [organizations](organizations.md) | All organizations referenced anywhere in this dataset |
| [origin_movie_id](origin_movie_id.md) | Reference to original movie file |
| [oscillation_angle](oscillation_angle.md) | Oscillation angle per image, typically specified in degrees |
| [oscillation_per_image_deg](oscillation_per_image_deg.md) | Oscillation angle per image, typically specified in degrees |
| [outlier_rejection_method](outlier_rejection_method.md) | Method for rejecting outlier reflections |
| [output_binning](output_binning.md) | Output binning factor |
| [output_files](output_files.md) | Output files generated |
| [output_type](output_type.md) | Type of output from the workflow |
| [page_first](page_first.md) |  |
| [page_last](page_last.md) |  |
| [parameters_file_path](parameters_file_path.md) | Path to parameters file or text of key parameters |
| [parent_organization_id](parent_organization_id.md) | The organization this one belongs to - a light source's national laboratory, ... |
| [parent_sample_id](parent_sample_id.md) | Reference to parent sample for derivation tracking |
| [particle_concentration](particle_concentration.md) | Assessment of particle concentration on the cryo-EM grid |
| [particle_picking_params](particle_picking_params.md) | Particle picking specific parameters |
| [partner_chain_id](partner_chain_id.md) | Chain ID of interacting partner |
| [partner_interface_residues](partner_interface_residues.md) | Partner residues at the interaction interface |
| [partner_protein_id](partner_protein_id.md) | UniProt ID of interacting partner |
| [patch_size](patch_size.md) | Patch size for local motion correction |
| [pdb_entries](pdb_entries.md) | PDB entries containing this protein, as CURIEs (e |
| [pdb_entry](pdb_entry.md) | PDB identifier |
| [pdb_id](pdb_id.md) | PDB accession code if deposited |
| [pdb_ligand_id](pdb_ligand_id.md) | wwPDB Chemical Component Dictionary code as a CURIE (pdb |
| [person_id](person_id.md) | Reference to the person |
| [person_local_id](person_local_id.md) | Facility-local user or badge identifier, where one exists |
| [person_organization_associations](person_organization_associations.md) | Links between people and organizations (M:N with role and dates) |
| [persons](persons.md) | All people referenced anywhere in this dataset |
| [ph](ph.md) | pH of the buffer (range: 0-14) |
| [phase_plate](phase_plate.md) | Phase plate available |
| [phase_plate_type](phase_plate_type.md) | Type of phase plate if present |
| [phase_plate_used](phase_plate_used.md) | Whether a phase plate was in the beam path for this session |
| [phase_shift](phase_shift.md) | Additional phase shift estimated during CTF fitting, as from a phase plate, t... |
| [phasing_method](phasing_method.md) | Phasing method used for X-ray crystallography structure determination |
| [picking_method](picking_method.md) | Method used (manual, template_matching, deep_learning, LoG, Topaz, other) |
| [pinhole_size](pinhole_size.md) | Pinhole size, typically specified in Airy units for confocal microscopy |
| [pixel_size](pixel_size.md) | Pixel size of the tilt series stack, typically specified in Angstroms |
| [pixel_size_calibrated](pixel_size_calibrated.md) | Calibrated pixel size for this experiment, typically specified in Angstroms (... |
| [pixel_size_physical](pixel_size_physical.md) | Physical pixel size in micrometers |
| [pixel_size_physical_um](pixel_size_physical_um.md) | Physical pixel size of the detector in micrometers |
| [pixel_size_unbinned](pixel_size_unbinned.md) | Unbinned pixel size, typically specified in Angstroms per pixel |
| [pixel_size_x](pixel_size_x.md) | Pixel size in x-direction |
| [pixel_size_y](pixel_size_y.md) | Pixel size in y-direction |
| [plasma_treatment](plasma_treatment.md) | Plasma treatment details |
| [population](population.md) | Relative population of this state (range: 0-1) |
| [power_score](power_score.md) | Power score threshold |
| [preparation_date](preparation_date.md) | Date of sample preparation |
| [preparation_id](preparation_id.md) | Specific preparation used for this sample in this experiment |
| [preparation_method](preparation_method.md) | Method used to prepare the sample |
| [preparation_type](preparation_type.md) | Type of sample preparation |
| [pressure](pressure.md) | Pressure, typically specified in kilopascals (kPa) |
| [primary_author](primary_author.md) | Whether the source names this person as one of the main contributors to the s... |
| [principal_motions](principal_motions.md) | Description of principal motions |
| [processing](processing.md) | Processing applied after reconstruction |
| [processing_level](processing_level.md) | Processing level (0=raw, 1=corrected, 2=derived, 3=model) |
| [processing_notes](processing_notes.md) | Additional notes about processing |
| [processing_parameters](processing_parameters.md) | Parameters used in processing |
| [processing_software](processing_software.md) | Software used for that processing, where there was any |
| [processing_status](processing_status.md) | Current processing status |
| [production_duration_ns](production_duration_ns.md) | Duration of production MD in nanoseconds |
| [promoter](promoter.md) | Promoter used for expression |
| [property_type](property_type.md) | Type of biophysical property |
| [proposal_id](proposal_id.md) | Facility proposal or project identifier associated with this study (e |
| [protease](protease.md) | Protease used for tag cleavage |
| [protease_inhibitors](protease_inhibitors.md) | Protease inhibitors added |
| [protease_ratio](protease_ratio.md) | Ratio of protease to protein |
| [protein_buffer](protein_buffer.md) | Buffer composition for protein solution |
| [protein_concentration](protein_concentration.md) | Protein concentration for crystallization in mg/mL |
| [protein_concentration_mg_per_ml](protein_concentration_mg_per_ml.md) | Protein concentration for crystallization in mg/mL |
| [protein_constructs](protein_constructs.md) | All protein constructs |
| [protein_force_field](protein_force_field.md) | Force field for protein (e |
| [protein_id](protein_id.md) | The protein this construct expresses |
| [protein_interactions](protein_interactions.md) | Protein-protein interaction annotations |
| [protein_name](protein_name.md) | Name of the protein as the facility or depositor recorded it |
| [proteins](proteins.md) | All proteins referenced by samples in this dataset, one record per protein |
| [protocol_description](protocol_description.md) | Detailed protocol description |
| [protocol_references](protocol_references.md) | Where the protocol this preparation followed is published or hosted, as a DOI... |
| [ptm_annotations](ptm_annotations.md) | Post-translational modification annotations |
| [ptms](ptms.md) | All post-translational modifications |
| [publication_id](publication_id.md) |  |
| [publication_ids](publication_ids.md) | IDs of one or more publications supporting this annotation |
| [publications](publications.md) | All publications describing studies in this dataset |
| [pubmed_id](pubmed_id.md) | PubMed id as a CURIE (pmid:35726088) |
| [purification_steps](purification_steps.md) | Ordered list of purification steps performed |
| [purity_by_sds_page_percent](purity_by_sds_page_percent.md) | Purity percentage by SDS-PAGE |
| [purity_percentage](purity_percentage.md) | Sample purity, typically specified as a percentage (range: 0-100) |
| [q_max](q_max.md) | Maximum q value |
| [q_min](q_min.md) | Minimum q value |
| [q_range_max](q_range_max.md) | Maximum q value in inverse Angstroms |
| [q_range_min](q_range_min.md) | Minimum q value in inverse Angstroms |
| [quality_metrics](quality_metrics.md) | Quality control metrics for the sample |
| [quantum_yield](quantum_yield.md) | Quantum yield of the fluorophore |
| [r_anomalous](r_anomalous.md) | Anomalous R-factor |
| [r_factor](r_factor.md) | R-factor for crystallography (deprecated, use r_work) |
| [r_free](r_free.md) | R-free (test set) |
| [r_merge](r_merge.md) | Rmerge - merge R-factor |
| [r_pim](r_pim.md) | Rpim - precision-indicating merging R-factor |
| [r_work](r_work.md) | Refinement R-factor (working set) |
| [ramachandran_favored](ramachandran_favored.md) | Percentage of residues in favored Ramachandran regions (0-100) |
| [ramachandran_favored_percent](ramachandran_favored_percent.md) | Percentage of residues in favored Ramachandran regions |
| [ramachandran_outliers](ramachandran_outliers.md) | Percentage of Ramachandran outliers (0-100) |
| [ramachandran_outliers_percent](ramachandran_outliers_percent.md) | Percentage of Ramachandran outliers |
| [raw_data_location](raw_data_location.md) | Location of raw data files |
| [raw_value](raw_value.md) | The value that was specified in raw form, i |
| [reconstruction_method](reconstruction_method.md) | Method used for 3D reconstruction |
| [reconstruction_software](reconstruction_software.md) | Software used for reconstruction (e |
| [refinement_params](refinement_params.md) | 3D refinement specific parameters |
| [refinement_resolution_a](refinement_resolution_a.md) | Resolution cutoff used for refinement in Angstroms |
| [regulatory_role](regulatory_role.md) | Role in regulation |
| [related_empiar_entry](related_empiar_entry.md) | EMPIAR entry the raw data for this tilt series was deposited in (e |
| [related_entity](related_entity.md) | ID of the entity that owns this file |
| [release_date](release_date.md) | Date the archive first made the dataset public (YYYY-MM-DD) |
| [removal_enzyme](removal_enzyme.md) | Enzyme that removes modification |
| [reservoir_volume_ul](reservoir_volume_ul.md) | Reservoir volume, typically specified in microliters |
| [residue_range](residue_range.md) | Residues of the canonical sequence present in this sample (e |
| [residues](residues.md) | List of residues forming the functional site |
| [resolution](resolution.md) | Resolution at edge of detector, typically specified in Angstroms (Å) |
| [resolution_0_143](resolution_0_143.md) | Resolution at FSC=0 |
| [resolution_0_5](resolution_0_5.md) | Resolution at FSC=0 |
| [resolution_angstrom](resolution_angstrom.md) | Resolution values in Angstroms |
| [resolution_at_corner](resolution_at_corner.md) | Resolution at corner of detector, typically specified in Angstroms (Å) |
| [resolution_fit_limit](resolution_fit_limit.md) | Resolution fit limit, typically specified in Angstroms |
| [resolution_high](resolution_high.md) | High resolution limit, typically specified in Angstroms (Å) |
| [resolution_high_shell_a](resolution_high_shell_a.md) | High resolution shell limit, typically specified in Angstroms |
| [resolution_low](resolution_low.md) | Low resolution limit, typically specified in Angstroms (Å) |
| [resolution_low_a](resolution_low_a.md) | Low resolution limit, typically specified in Angstroms |
| [resolution_shells](resolution_shells.md) | Statistics per resolution shell, as the data-reduction or scaling program rep... |
| [restraint_force_constant](restraint_force_constant.md) | Restraint force constant, typically in kcal/mol/A^2 |
| [restraint_mask](restraint_mask.md) | Atom selection mask for positional restraints (Amber mask syntax or equivalen... |
| [restraints_other](restraints_other.md) | Other restraints applied during refinement |
| [revision](revision.md) | The archive's version label for the dataset as loaded, so a reload can tell w... |
| [rfam_families](rfam_families.md) | Rfam families the RNA belongs to, as CURIEs (rfam:RF00005 for tRNA) |
| [rfree](rfree.md) | R-free (test set) |
| [rg](rg.md) | Radius of gyration, typically specified in Angstroms |
| [rmerge](rmerge.md) | Rmerge - merge R-factor |
| [rmsd_angles](rmsd_angles.md) | RMSD from ideal bond angles, typically specified in degrees |
| [rmsd_bonds](rmsd_bonds.md) | RMSD from ideal bond lengths, typically specified in Angstroms (Å) |
| [rmsd_from_reference](rmsd_from_reference.md) | RMSD from reference structure |
| [rmsd_threshold](rmsd_threshold.md) | RMSD threshold for clustering (Angstroms) |
| [rnacentral_id](rnacentral_id.md) | RNAcentral identifier as a Bioregistry CURIE (rnacentral:URS0000759CF4), opti... |
| [role](role.md) | Part this component plays in the sample |
| [ror](ror.md) | Research Organization Registry (ROR) identifier for the organization |
| [rotation_angle](rotation_angle.md) | Rotation angle of the detector |
| [rotation_rate](rotation_rate.md) | Continuous rotation rate during data collection (e |
| [rpim](rpim.md) | Rpim - precision-indicating merging R-factor |
| [run_name](run_name.md) | Name the source gives the imaging location or run this tilt series belongs to... |
| [rwork](rwork.md) | Refinement R-factor (working set) |
| [sample_ap_to_main_distance](sample_ap_to_main_distance.md) | Sample aperture to main instrument distance |
| [sample_ap_to_sample_distance](sample_ap_to_sample_distance.md) | Sample aperture to sample distance |
| [sample_ap_to_si_distance](sample_ap_to_si_distance.md) | Sample aperture to silicon window distance |
| [sample_aperature_diameter](sample_aperature_diameter.md) | Sample aperture diameter |
| [sample_applied_volume](sample_applied_volume.md) | Volume of sample applied, typically specified in microliters |
| [sample_cell_type](sample_cell_type.md) | Type of sample cell used |
| [sample_changer_capacity](sample_changer_capacity.md) | Number of samples in automatic sample changer |
| [sample_code](sample_code.md) | Human-friendly laboratory identifier or facility code for the sample (e |
| [sample_component_id](sample_component_id.md) | The constituent of the sample that the located objects are, where the sample'... |
| [sample_component_interactions](sample_component_interactions.md) | Relationships between the components of a sample: which binds, inhibits, pair... |
| [sample_components](sample_components.md) | What each sample contains, one row per constituent: the inventory behind samp... |
| [sample_detector_distance](sample_detector_distance.md) | Distance from sample to detector |
| [sample_id](sample_id.md) | The sample this component is part of |
| [sample_nucleic_acid_associations](sample_nucleic_acid_associations.md) | Links between samples and the nucleic acids they contain (M:N with role, copy... |
| [sample_preparations](sample_preparations.md) | All sample preparations |
| [sample_protein_associations](sample_protein_associations.md) | Links between samples and the proteins they contain (M:N with role, copy numb... |
| [sample_type](sample_type.md) | Coarse kind of sample, a one-word summary |
| [samples](samples.md) | All samples across all studies |
| [saxs_preparation](saxs_preparation.md) | Solution scattering sample detail, where preparation_type is saxs or sans |
| [scaler_module](scaler_module.md) | Scaling module used (e |
| [screen_name](screen_name.md) | Name of crystallization screen used |
| [search_model_pdb_id](search_model_pdb_id.md) | PDB ID of search model for molecular replacement |
| [sec_buffer](sec_buffer.md) | Buffer for size-exclusion chromatography |
| [sec_column](sec_column.md) | Size-exclusion column used |
| [second_affinity_reverse](second_affinity_reverse.md) | Second affinity or reverse affinity step |
| [secondary_structure](secondary_structure.md) | Secondary structure assignment |
| [seed_stock_dilution](seed_stock_dilution.md) | Dilution factor for seed stock |
| [seeding_type](seeding_type.md) | Type of seeding used (micro, macro, streak) |
| [selectable_marker](selectable_marker.md) | Antibiotic resistance or other selectable marker |
| [sequence_accession](sequence_accession.md) | Accession of the reference nucleotide sequence as a CURIE: RefSeq (refseq:NM_... |
| [sequence_coverage](sequence_coverage.md) | Fraction of the canonical sequence present in this sample (range: 0-1) |
| [sequence_file_path](sequence_file_path.md) | Path to sequence file |
| [sequence_length](sequence_length.md) | Length of the canonical sequence in residues |
| [sequence_length_aa](sequence_length_aa.md) | Length of the protein sequence in amino acids |
| [sequence_verified_by](sequence_verified_by.md) | Method or person who verified the sequence |
| [sequences](sequences.md) | Amino acid or nucleotide sequences |
| [shape_id](shape_id.md) | Reference to the annotation shape |
| [shape_type](shape_type.md) | Kind of geometry |
| [shots_per_hole](shots_per_hole.md) | Number of shots taken per hole |
| [sig_anomalous](sig_anomalous.md) | Mean anomalous difference signal |
| [signal_peptide](signal_peptide.md) | Signal peptide sequence if present |
| [signal_to_noise](signal_to_noise.md) | Signal to noise ratio |
| [simulation_engine](simulation_engine.md) | MD simulation engine used (e |
| [simulation_engine_version](simulation_engine_version.md) | Version of the simulation engine |
| [simulation_stage](simulation_stage.md) | Stage of the MD workflow this run represents |
| [site_name](site_name.md) | Common name for this site |
| [site_type](site_type.md) | Type of functional site |
| [siwindow_to_main_distance](siwindow_to_main_distance.md) | Silicon window to main instrument distance |
| [slit_gap_horizontal](slit_gap_horizontal.md) | Horizontal slit gap aperture, typically specified in micrometers (µm) |
| [slit_gap_vertical](slit_gap_vertical.md) | Vertical slit gap aperture, typically specified in micrometers (µm) |
| [small_molecule_id](small_molecule_id.md) | The SmallMolecule record, where component_type is small_molecule |
| [small_molecule_name](small_molecule_name.md) | Name as ChEBI, the depositor or the supplier gives it (e |
| [small_molecules](small_molecules.md) | All small molecules referenced by samples in this dataset, one record per com... |
| [smiles](smiles.md) | SMILES string for the structure |
| [soak_compound](soak_compound.md) | Compound used for soaking (ligand, heavy atom) |
| [soak_conditions](soak_conditions.md) | Conditions for crystal soaking |
| [software_name](software_name.md) | Software used for processing |
| [software_version](software_version.md) | Software version |
| [solvent_accessibility](solvent_accessibility.md) | Relative solvent accessible surface area (range: 0-1) |
| [solvent_content_percent](solvent_content_percent.md) | Solvent content of the crystal, as a percentage of its volume |
| [source](source.md) | Source parameters for the instrument |
| [source_ap_to_sample_ap_distance](source_ap_to_sample_ap_distance.md) | Source aperture to sample aperture distance |
| [source_ap_to_siwindow_distance](source_ap_to_siwindow_distance.md) | Source aperture to silicon window distance |
| [source_aperature_diameter](source_aperature_diameter.md) | Source aperture diameter |
| [source_database](source_database.md) | Source database or resource that provided this annotation |
| [source_description](source_description.md) | Free-text description of the source |
| [source_method](source_method.md) | How this strand was made for this preparation: chemical synthesis, in vitro t... |
| [source_type](source_type.md) | Type of X-ray source |
| [space_group](space_group.md) | Crystallographic space group |
| [spatial_annotation_person_associations](spatial_annotation_person_associations.md) | Links between spatial annotations and people (M:N with role) |
| [spatial_annotations](spatial_annotations.md) | All spatial annotations: what was located in a tomogram, how, and by whom |
| [specimen_holder_model](specimen_holder_model.md) | Specimen holder model, or the autoloader for a microscope that has one |
| [spectral_resolution](spectral_resolution.md) | Spectral resolution, typically specified in inverse centimeters (cm⁻¹) |
| [spectrometer_type](spectrometer_type.md) | Spectrometer type as the source records it |
| [split_strategy](split_strategy.md) | Strategy for data splitting |
| [spot_size](spot_size.md) | Condenser spot size setting used for this session (a dimensionless index on t... |
| [spotsize](spotsize.md) | Electron beam spot size setting |
| [stage_position_x](stage_position_x.md) | Stage X position, typically specified in micrometers |
| [stage_position_y](stage_position_y.md) | Stage Y position, typically specified in micrometers |
| [stage_position_z](stage_position_z.md) | Stage Z position, typically specified in micrometers |
| [stage_tilt](stage_tilt.md) | Fixed stage tilt angle for a single-orientation acquisition, typically specif... |
| [stain_material](stain_material.md) | Negative stain or other stain applied (uranyl acetate, ammonium molybdate) |
| [stain_type](stain_type.md) | Kind of staining: NEGATIVE or POSITIVE |
| [start_angle](start_angle.md) | Starting rotation angle, typically specified in degrees |
| [start_date](start_date.md) | Date the affiliation began, where known |
| [start_time](start_time.md) | Data collection start timestamp |
| [started_at](started_at.md) | Workflow start time |
| [state_id](state_id.md) | Identifier for this state |
| [state_name](state_name.md) | Descriptive name (e |
| [stoichiometry](stoichiometry.md) | Copies of subject to copies of object per assembly, written 'subject:object':... |
| [storage_conditions](storage_conditions.md) | Storage conditions for the sample |
| [storage_gb](storage_gb.md) | Storage used, typically specified in gigabytes (GB) |
| [storage_uri](storage_uri.md) | Storage URI (S3, Globus, etc |
| [strain_or_cell_line](strain_or_cell_line.md) | Strain or cell line the sample itself was taken from, for a cellular or tissu... |
| [strategy_notes](strategy_notes.md) | Notes about data collection strategy |
| [structural_features](structural_features.md) | Structural feature annotations |
| [structural_form](structural_form.md) | Form the strand takes in this sample: single-stranded, paired in a duplex, fo... |
| [structural_motif](structural_motif.md) | Known structural motif |
| [studies](studies.md) | All studies in this dataset |
| [study_experiment_associations](study_experiment_associations.md) | Links between studies and experiments (M:N) |
| [study_id](study_id.md) |  |
| [study_organization_associations](study_organization_associations.md) | Links between studies and organizations (M:N with role, award number) |
| [study_person_associations](study_person_associations.md) | Links between studies and people (M:N with role) - where authorship lives |
| [study_publication_associations](study_publication_associations.md) | Links between studies and the publications that describe them (M:N, marking t... |
| [study_sample_associations](study_sample_associations.md) | Links between studies and samples (M:N) |
| [study_workflow_associations](study_workflow_associations.md) | Links between studies and workflows (M:N) |
| [subject_id](subject_id.md) | The component that acts on, binds to or sits in the object |
| [subject_site](subject_site.md) | Where on the subject the interaction takes place: residues or positions as 'D... |
| [super_resolution](super_resolution.md) | Whether super-resolution mode was used |
| [support_film](support_film.md) | Support film type |
| [sweep_end](sweep_end.md) | Ending angle of an X-ray oscillation sweep, typically specified in degrees |
| [sweep_start](sweep_start.md) | Starting angle of an X-ray oscillation sweep, typically specified in degrees |
| [symmetry](symmetry.md) | Symmetry applied (C1, Cn, Dn, T, O, I) |
| [synchrotron_mode](synchrotron_mode.md) | Synchrotron storage ring fill mode |
| [tag](tag.md) | Affinity tag (e |
| [tag_cterm](tag_cterm.md) | C-terminal tag |
| [tag_nterm](tag_nterm.md) | N-terminal tag (e |
| [tag_removal](tag_removal.md) | Whether and how affinity tag was removed |
| [taxonomic_range](taxonomic_range.md) | Taxonomic range of conservation |
| [technique](technique.md) | Primary technique (should always be sans for this class) |
| [techniques_supported](techniques_supported.md) | Experimental techniques available at this beamline |
| [tem_beam_diameter](tem_beam_diameter.md) | TEM beam diameter in micrometers |
| [temperature](temperature.md) | Storage temperature, typically specified in degrees Celsius |
| [temperature_c](temperature_c.md) | Crystallization temperature, typically specified in degrees Celsius |
| [temperature_control](temperature_control.md) | Temperature control settings |
| [temperature_control_range](temperature_control_range.md) | Temperature control range in Celsius |
| [temperature_k](temperature_k.md) | Data collection temperature, typically specified in Kelvin |
| [terms](terms.md) | Ontology terms describing features identified in the image |
| [thermostat](thermostat.md) | Thermostat algorithm (e |
| [thermostat_coupling](thermostat_coupling.md) | Thermostat coupling constant (gamma_ln for Langevin), typically in 1/ps |
| [threshold](threshold.md) | Picking threshold |
| [tilt_angle](tilt_angle.md) | Nominal stage tilt angle at which this image was acquired, as reported by the... |
| [tilt_angle_increment](tilt_angle_increment.md) | Tilt angle increment between successive tilt steps |
| [tilt_angle_max](tilt_angle_max.md) | Highest (most positive) tilt angle in the tilt series, typically specified in... |
| [tilt_angle_min](tilt_angle_min.md) | Lowest (most negative) tilt angle in the tilt series, typically specified in ... |
| [tilt_axis_angle](tilt_axis_angle.md) | In-plane azimuth of the tilt axis relative to the detector x-axis, typically ... |
| [tilt_index](tilt_index.md) | Zero-based position of the image in the tilt-series stack, as ordered in the ... |
| [tilt_offset](tilt_offset.md) | Additional tilt offset, typically specified in degrees |
| [tilt_series](tilt_series.md) | All tilt series, each acquired during one experiment run |
| [tilt_series_alignment_parameters](tilt_series_alignment_parameters.md) | Per-tilt parameters of tilt-series alignments, one row per image of the align... |
| [tilt_series_alignments](tilt_series_alignments.md) | All tilt-series alignments |
| [tilt_series_id](tilt_series_id.md) | The tilt series this alignment registers |
| [tilt_series_quality](tilt_series_quality.md) | The authors' rating of this tilt series relative to others in the same datase... |
| [tilting_scheme](tilting_scheme.md) | Stage tilting scheme used during data collection |
| [timestamp](timestamp.md) | Acquisition timestamp |
| [timestep](timestep.md) | Integration timestep, typically in femtoseconds |
| [title](title.md) | A human-readable name or title for this entity |
| [tls_used](tls_used.md) | Whether TLS (Translation/Libration/Screw) refinement was used |
| [tomogram_id](tomogram_id.md) | A tomogram the file's coordinates or voxels can be read against directly |
| [total_dose](total_dose.md) | Total electron dose, typically specified in e-/Angstrom^2 |
| [total_exposure_time](total_exposure_time.md) | Total exposure time |
| [total_frames](total_frames.md) | Total number of frames/images |
| [total_rotation](total_rotation.md) | Total rotation range collected, typically specified in degrees |
| [total_rotation_deg](total_rotation_deg.md) | Total rotation range, typically specified in degrees |
| [total_steps](total_steps.md) | Total number of integration steps |
| [trajectory_output_interval](trajectory_output_interval.md) | Interval between saved trajectory frames in steps |
| [transition_pathways](transition_pathways.md) | Description of transition pathways between states |
| [transmission](transmission.md) | X-ray beam transmission as a percentage (0-100) |
| [transmission_percent](transmission_percent.md) | Beam transmission, typically specified as a percentage (0-100) |
| [undulator_gap](undulator_gap.md) | Undulator gap setting, typically specified in millimeters (mm) |
| [uniprot_id](uniprot_id.md) | UniProt accession as a Bioregistry CURIE (e |
| [unit](unit.md) | The unit of measurement |
| [unit_cell_a](unit_cell_a.md) | Unit cell parameter a, typically specified in Angstroms (Å) |
| [unit_cell_alpha](unit_cell_alpha.md) | Unit cell angle alpha, typically specified in degrees |
| [unit_cell_b](unit_cell_b.md) | Unit cell parameter b, typically specified in Angstroms (Å) |
| [unit_cell_beta](unit_cell_beta.md) | Unit cell angle beta, typically specified in degrees |
| [unit_cell_c](unit_cell_c.md) | Unit cell parameter c, typically specified in Angstroms (Å) |
| [unit_cell_gamma](unit_cell_gamma.md) | Unit cell angle gamma, typically specified in degrees |
| [unit_cv_id](unit_cv_id.md) | The unit of the quantity, expressed as a CURIE from the Unit Ontology (e |
| [unpublished](unpublished.md) | True when the source records the publication as not yet published ('To be pub... |
| [validation_report_path](validation_report_path.md) | Path to validation report |
| [value](value.md) | The value, as a text string |
| [value_cv_id](value_cv_id.md) | For values that are in a controlled vocabulary (CV), this attribute should ca... |
| [variable_residues](variable_residues.md) | Highly variable residues |
| [vector_backbone](vector_backbone.md) | Base plasmid backbone used |
| [vector_name](vector_name.md) | Complete vector name |
| [verification_notes](verification_notes.md) | Notes from sequence verification |
| [vitrification_instrument](vitrification_instrument.md) | Vitrification instrument used (e |
| [vitrification_method](vitrification_method.md) | Method used for vitrification |
| [voltage_used_in_estimation](voltage_used_in_estimation.md) | Accelerating voltage value used during CTF estimation, typically specified in... |
| [volume](volume.md) |  |
| [volume_dimension_x](volume_dimension_x.md) | Size along x of the volume this alignment reconstructs into, typically specif... |
| [volume_dimension_y](volume_dimension_y.md) | Size along y of the volume this alignment reconstructs into, typically specif... |
| [volume_dimension_z](volume_dimension_z.md) | Size along z of the volume this alignment reconstructs into, typically specif... |
| [volume_offset_x](volume_offset_x.md) | Shift along x of the reconstruction volume, typically specified in Angstroms |
| [volume_offset_y](volume_offset_y.md) | Shift along y of the reconstruction volume, typically specified in Angstroms |
| [volume_offset_z](volume_offset_z.md) | Shift along z of the reconstruction volume, typically specified in Angstroms |
| [volume_x_rotation](volume_x_rotation.md) | Rotation about the x-axis for this image, typically specified in degrees |
| [voxel_size](voxel_size.md) | Voxel size, typically specified in Angstroms |
| [voxel_spacing](voxel_spacing.md) | Voxel spacing of the grid the file's coordinates or voxels are on, typically ... |
| [wait_time](wait_time.md) | Wait time before blotting, typically specified in seconds |
| [wash_buffer](wash_buffer.md) | Buffer composition for washing |
| [water_model](water_model.md) | Explicit solvent water model (e |
| [wavelength](wavelength.md) | Neutron wavelength |
| [wavelength_a](wavelength_a.md) | X-ray wavelength, typically specified in Angstroms |
| [wavelength_selection_method](wavelength_selection_method.md) | Method used to select wavelength |
| [wavelength_spread](wavelength_spread.md) | Wavelength spread |
| [wavenumber_max](wavenumber_max.md) | Maximum wavenumber, typically specified in inverse centimeters (cm⁻¹) |
| [wavenumber_min](wavenumber_min.md) | Minimum wavenumber, typically specified in inverse centimeters (cm⁻¹) |
| [website](website.md) | Organization or facility website |
| [white_balance](white_balance.md) | White balance settings |
| [wikidata_id](wikidata_id.md) | Wikidata entity identifier, where one exists |
| [wilson_b_factor](wilson_b_factor.md) | Wilson B-factor, typically specified in Angstroms squared (Ų) |
| [wilson_b_factor_a2](wilson_b_factor_a2.md) | Wilson B-factor in Angstroms squared |
| [workflow_code](workflow_code.md) | Human-friendly identifier for the computational workflow run (e |
| [workflow_experiment_associations](workflow_experiment_associations.md) | Links between workflows and source experiments (M:N) |
| [workflow_id](workflow_id.md) | The workflow run that produced this alignment |
| [workflow_input_associations](workflow_input_associations.md) | Links between workflows and input files |
| [workflow_output_associations](workflow_output_associations.md) | Links between workflows and output files |
| [workflow_person_associations](workflow_person_associations.md) | Links between workflow runs and people (M:N with role) |
| [workflow_runs](workflow_runs.md) | All workflow runs (computational processing) |
| [workflow_type](workflow_type.md) | Type of processing workflow |
| [x_offset](x_offset.md) | In-plane shift along x of this image, typically specified in Angstroms |
| [x_rotation_offset](x_rotation_offset.md) | Additional rotation of the reconstruction volume about its x-axis, typically ... |
| [xbeam](xbeam.md) | Beam center X coordinate in pixels |
| [xray_preparation](xray_preparation.md) | Crystallization, crystal and mounting detail, where preparation_type is xray_... |
| [y_offset](y_offset.md) | In-plane shift along y of this image, typically specified in Angstroms |
| [ybeam](ybeam.md) | Beam center Y coordinate in pixels |
| [year](year.md) |  |
| [yield_mg](yield_mg.md) | Total yield in milligrams |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [AffinityUnitEnum](AffinityUnitEnum.md) | Units for affinity measurements |
| [AlignmentMethodEnum](AlignmentMethodEnum.md) | What a tilt-series alignment was computed from |
| [AlignmentTypeEnum](AlignmentTypeEnum.md) | Whether a tilt-series alignment is global or local |
| [AnnotationMethodLinkTypeEnum](AnnotationMethodLinkTypeEnum.md) | What a link to an annotation method points at |
| [AnnotationMethodTypeEnum](AnnotationMethodTypeEnum.md) | How far a spatial annotation was made by hand or by software |
| [AnnotationShapeTypeEnum](AnnotationShapeTypeEnum.md) | Kind of geometry that represents a spatial annotation |
| [AnnotationSourceEnum](AnnotationSourceEnum.md) | Sources of functional annotations |
| [BeamlineEnum](BeamlineEnum.md) | Specific beamline instances at DOE and other major structural biology facilit... |
| [BindingAffinityTypeEnum](BindingAffinityTypeEnum.md) | Types of binding affinity measurements |
| [BiophysicalMethodEnum](BiophysicalMethodEnum.md) | Methods for biophysical measurements |
| [BiophysicalPropertyEnum](BiophysicalPropertyEnum.md) | Types of biophysical properties |
| [ChemicalClassEnum](ChemicalClassEnum.md) | Broad chemical kind of a SmallMolecule |
| [ClinicalSignificanceEnum](ClinicalSignificanceEnum.md) | Clinical significance of variants |
| [CollectionModeEnum](CollectionModeEnum.md) | Data collection modes |
| [ComplexStabilityEnum](ComplexStabilityEnum.md) | Stability of protein complexes |
| [ComponentInteractionTypeEnum](ComponentInteractionTypeEnum.md) | What the subject of a SampleComponentInteraction does to its object |
| [ConformationalStateEnum](ConformationalStateEnum.md) | Conformational states |
| [ControlSystemEnum](ControlSystemEnum.md) | Low-level control systems and middleware frameworks for device communication ... |
| [CrystallizationMethodEnum](CrystallizationMethodEnum.md) | Methods for protein crystallization |
| [DataAcquisitionSystemEnum](DataAcquisitionSystemEnum.md) | Data acquisition (DAQ) systems for orchestrating experimental data collection... |
| [DatabaseNameEnum](DatabaseNameEnum.md) | External database names |
| [DataTypeEnum](DataTypeEnum.md) | Types of data |
| [DetectorModeEnum](DetectorModeEnum.md) | Operating modes for detectors during data collection |
| [DetectorTechnologyEnum](DetectorTechnologyEnum.md) | Generic detector technologies for structural biology imaging |
| [DetectorTypeEnum](DetectorTypeEnum.md) | DEPRECATED: Use DetectorTechnologyEnum instead |
| [EvidenceTypeEnum](EvidenceTypeEnum.md) | Types of evidence |
| [ExperimentalMethodEnum](ExperimentalMethodEnum.md) | Experimental methods for structure determination |
| [ExperimentSampleRoleEnum](ExperimentSampleRoleEnum.md) | Role of a sample in an experiment |
| [ExpressionSystemEnum](ExpressionSystemEnum.md) | Expression systems for recombinant protein production |
| [FacilityEnum](FacilityEnum.md) | Major synchrotron and structural biology research facilities worldwide |
| [FacilityTypeEnum](FacilityTypeEnum.md) | Types of research facilities |
| [FiducialAlignmentStatusEnum](FiducialAlignmentStatusEnum.md) | Whether a tomogram's alignment used fiducial markers |
| [FileFormatEnum](FileFormatEnum.md) | File formats |
| [FunctionalEffectEnum](FunctionalEffectEnum.md) | Effect on protein function |
| [FunctionalSiteTypeEnum](FunctionalSiteTypeEnum.md) | Types of functional sites in proteins |
| [GridMaterialEnum](GridMaterialEnum.md) | Materials used for EM grids |
| [GridTypeEnum](GridTypeEnum.md) | Types of EM grids |
| [IceContaminationEnum](IceContaminationEnum.md) | Assessment of ice contamination level on a cryo-EM grid |
| [IceQualityEnum](IceQualityEnum.md) | Assessment of vitreous ice thickness/quality for cryo-EM data collection |
| [IlluminationTypeEnum](IlluminationTypeEnum.md) | Types of illumination for optical microscopy |
| [ImagingModeEnum](ImagingModeEnum.md) | Imaging modes for electron microscopy |
| [InputTypeEnum](InputTypeEnum.md) | Type of input for a workflow |
| [InstrumentCategoryEnum](InstrumentCategoryEnum.md) | Categories of instruments based on their nature and location |
| [InstrumentRoleEnum](InstrumentRoleEnum.md) | Role of an instrument in an experiment |
| [InstrumentStatusEnum](InstrumentStatusEnum.md) | Operational status of instruments |
| [InteractionEvidenceEnum](InteractionEvidenceEnum.md) | Evidence for interactions |
| [InteractionStatusEnum](InteractionStatusEnum.md) | Standing of an interaction claim: the sample's design, prior knowledge, or th... |
| [InteractionTypeEnum](InteractionTypeEnum.md) | Types of molecular interactions |
| [LIMSSystemEnum](LIMSSystemEnum.md) | Laboratory Information Management Systems (LIMS) used at structural biology f... |
| [MDEnsembleEnum](MDEnsembleEnum.md) | Thermodynamic ensemble for MD simulation |
| [MDStageEnum](MDStageEnum.md) | Stage within a multi-step MD simulation pipeline |
| [MutationTypeEnum](MutationTypeEnum.md) | Types of mutations |
| [NucleicAcidFormEnum](NucleicAcidFormEnum.md) | Form a nucleic acid strand takes in a sample |
| [NucleicAcidSourceEnum](NucleicAcidSourceEnum.md) | How a nucleic acid strand was produced for a preparation |
| [NucleicAcidTypeEnum](NucleicAcidTypeEnum.md) | Chemical type of a nucleic acid polymer |
| [OrganizationRoleEnum](OrganizationRoleEnum.md) | Capacity in which an organization is attached to a study, or a person to an o... |
| [OrganizationTypeEnum](OrganizationTypeEnum.md) | Kind of organization |
| [OutputTypeEnum](OutputTypeEnum.md) | Types of outputs from computational workflows |
| [ParticleConcentrationEnum](ParticleConcentrationEnum.md) | Assessment of particle concentration on a cryo-EM grid |
| [PersonRoleEnum](PersonRoleEnum.md) | Capacity in which a person is attached to a study, experiment run, workflow r... |
| [PhasingMethodEnum](PhasingMethodEnum.md) | Methods for phase determination in X-ray crystallography |
| [PreparationTypeEnum](PreparationTypeEnum.md) | Types of sample preparation |
| [ProcessingStatusEnum](ProcessingStatusEnum.md) | Processing status |
| [PTMTypeEnum](PTMTypeEnum.md) | Types of post-translational modifications |
| [PurificationStepEnum](PurificationStepEnum.md) | Protein purification steps and methods |
| [SampleComponentRoleEnum](SampleComponentRoleEnum.md) | Part a component plays in a sample |
| [SampleComponentTypeEnum](SampleComponentTypeEnum.md) | Kinds of thing a sample may contain |
| [SampleNucleicAcidRoleEnum](SampleNucleicAcidRoleEnum.md) | Part a nucleic acid plays in a sample |
| [SampleProteinRoleEnum](SampleProteinRoleEnum.md) | Part a protein plays in a sample |
| [SampleRoleEnum](SampleRoleEnum.md) | Role of a sample in a study |
| [SampleTypeEnum](SampleTypeEnum.md) | Coarse kind of a sample, a one-word summary for search |
| [SecondaryStructureEnum](SecondaryStructureEnum.md) | Secondary structure types |
| [StabilityEffectEnum](StabilityEffectEnum.md) | Effect on protein stability |
| [StructuralFeatureTypeEnum](StructuralFeatureTypeEnum.md) | Types of structural features |
| [SymmetryEnum](SymmetryEnum.md) | Crystallographic and non-crystallographic symmetry groups for cryo-EM |
| [TechniqueEnum](TechniqueEnum.md) | Structural biology techniques |
| [TiltingSchemeEnum](TiltingSchemeEnum.md) | Stage tilting scheme used during data collection, including `none` for untilt... |
| [TomogramProcessingEnum](TomogramProcessingEnum.md) | Processing applied to a tomogram after reconstruction |
| [TomogramReconstructionMethodEnum](TomogramReconstructionMethodEnum.md) | Algorithm used to reconstruct a tomogram |
| [VitrificationMethodEnum](VitrificationMethodEnum.md) | Methods for vitrification |
| [WorkflowTypeEnum](WorkflowTypeEnum.md) | Types of processing workflows |
| [XRaySourceTypeEnum](XRaySourceTypeEnum.md) | Types of X-ray sources |


## Types

| Type | Description |
| --- | --- |
| [Boolean](Boolean.md) | A binary (true or false) value |
| [Curie](Curie.md) | a compact URI |
| [Date](Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](Datetime.md) | The combination of a date and time |
| [Decimal](Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal speci... |
| [DecimalDegree](DecimalDegree.md) | A decimal degree expresses latitude or longitude as decimal fractions |
| [Double](Double.md) | A real number that conforms to the xsd:double specification |
| [Float](Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](Integer.md) | An integer |
| [Jsonpath](Jsonpath.md) | A string encoding a JSON Path |
| [Jsonpointer](Jsonpointer.md) | A string encoding a JSON Pointer |
| [Ncname](Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model |
| [Objectidentifier](Objectidentifier.md) | A URI or CURIE that represents an object in the model |
| [SmilesString](SmilesString.md) | A SMILES representation of a chemical structure |
| [Sparqlpath](Sparqlpath.md) | A string encoding a SPARQL Property Path |
| [String](String.md) | A character string |
| [Time](Time.md) | A time object represents a (local) time of day, independent of any particular... |
| [Uri](Uri.md) | a complete URI |
| [Uriorcurie](Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
