# Auto generated from lambda_ber_schema.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-12-16T17:06:09
# Schema: lambda-ber-schema
#
# id: http://w3id.org/lambda/
# description: lambda-ber-schema is a comprehensive schema for representing multimodal structural biology imaging data,
#   from atomic-resolution structures to tissue-level organization. It supports diverse experimental
#   techniques including cryo-EM, X-ray crystallography, SAXS/SANS, fluorescence microscopy, and
#   spectroscopic imaging.
#
#   ## Schema Organization
#
#   The schema follows a **relational design** with flat entity collections and explicit association
#   tables for many-to-many relationships. This maps cleanly to SQL databases while supporting
#   flexible data reuse across studies.
#
#   The top-level entity is a [Dataset](Dataset.md), which serves as a container for related research.
#   A dataset might represent all data from a specific grant, collaboration, or publication.
#
#   ### Entity Tables
#
#   All entities are stored in flat collections at the Dataset level:
#
#   **Biological Materials**
#   - [Proteins](Protein.md): The protein as a biological entity - sequence, source organism, gene,
#     and the functional and structural annotations that hold for it in every preparation. Identified
#     by UniProt accession as a CURIE (`uniprot:P69905`) wherever one exists. One record serves every
#     sample that contains the protein; what varies between preparations lives on the sample and on
#     the sample-protein association.
#
#   - [Nucleic Acids](NucleicAcid.md): The DNA or RNA strand as a molecular entity - sequence, type,
#     source organism, gene - shared by every sample that contains it, as Protein is for proteins.
#     Identified by RNAcentral, RefSeq or INSDC accession where one exists; a synthetic
#     oligonucleotide, which is most of what structural biology sees, gets a local id.
#
#   - [Samples](Sample.md): The physical specimens being studied (proteins, nucleic acids, complexes,
#     cells, tissues). Each sample records the preparation-specific facts - buffer conditions,
#     concentration, storage, purity - and links to the proteins and nucleic acids it contains through
#     [SampleProteinAssociation](SampleProteinAssociation.md) and
#     [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md).
#
#   - [Protein Constructs](ProteinConstruct.md): How a protein was cloned and expressed - vector,
#     tags, cleavage sites, codon optimization. A construct realizes one protein and may feed many samples.
#
#   - [Sample Preparations](SamplePreparation.md): How samples were prepared for specific techniques.
#     This includes cryo-EM grid preparation (vitrification parameters), crystallization conditions for
#     X-ray studies, or staining protocols for fluorescence microscopy.
#
#   **Data Collection**
#   - [Instruments](Instrument.md): The equipment used, from Titan Krios microscopes to synchrotron
#     beamlines. Each instrument type ([CryoEMInstrument](CryoEMInstrument.md),
#     [XRayInstrument](XRayInstrument.md), [SANSInstrument](SANSInstrument.md),
#     [SAXSInstrument](SAXSInstrument.md)) has specific parameters like accelerating voltage,
#     detector type, or beam energy.
#
#   - [Experiment Runs](ExperimentRun.md): Individual data collection sessions. An experiment run
#     captures when, how, and under what conditions data was collected, including quality metrics
#     like resolution and completeness.
#
#   **Data Processing**
#   - [Workflow Runs](WorkflowRun.md): Computational processing steps applied to raw data. This includes
#     motion correction for cryo-EM movies, 3D reconstruction, model building, or phase determination
#     for crystallography. Each workflow tracks the software used, parameters, and computational resources.
#
#   **Data Products**
#   - [Data Files](DataFile.md): Any files generated or used, from raw data to final models. Each file
#     is tracked with checksums for data integrity and typed (micrograph, particles, volume, model).
#
#   - [Images](Image.md): Specialized classes for different imaging modalities:
#     - [Image2D](Image2D.md): Micrographs, diffraction patterns
#     - [Image3D](Image3D.md): 3D reconstructions, tomograms
#     - [FTIRImage](FTIRImage.md): Molecular composition maps from infrared spectroscopy
#     - [FluorescenceImage](FluorescenceImage.md): Fluorophore-labeled cellular components
#     - [OpticalImage](OpticalImage.md): Brightfield/phase contrast microscopy
#     - [XRFImage](XRFImage.md): Elemental distribution maps
#
#   - [Spatial Annotations](SpatialAnnotation.md): What was located in a tomogram and how: the kind of
#     object, the method, its confidence and its authors. The geometry stays in the annotation's files,
#     reached through [AnnotationShape](AnnotationShape.md).
#
#   **Logical Groupings**
#   - [Studies](Study.md): Lightweight groupings representing focused investigations of specific
#     biological questions. For example, a study might investigate "Heat stress response in Arabidopsis"
#     or "Structure of the human ribosome under different conditions."
#
#   **People and organizations**
#   - [Persons](Person.md): People involved in producing, processing or publishing the data - principal
#     investigators, beamline operators, analysts, curators. Identified by ORCID where available. Which
#     work a person is attached to, and in what capacity, is carried by the person association tables,
#     so one record serves every role a person holds across the dataset.
#
#   - [Organizations](Organization.md): Institutions, facilities and funding bodies, identified by ROR.
#     The structured home for organizational identity that would otherwise live as free text on
#     instruments, on people, and in FacilityEnum's annotations - so a parent institution is stated
#     once rather than restated by everything that refers to it.
#
#   ### Association Tables
#
#   Many-to-many relationships are represented via explicit association tables, which can carry
#   relationship metadata (e.g., the role of a sample in an experiment):
#
#   - **StudySampleAssociation**: Links samples to studies (with role: target, control, reference)
#   - **StudyExperimentAssociation**: Links experiments to studies
#   - **StudyWorkflowAssociation**: Links workflows to studies
#   - **ExperimentSampleAssociation**: Links samples to experiments (with role and preparation used)
#   - **SampleProteinAssociation**: Links proteins to samples (with role, copy number, residue range,
#     modifications, observed mass, and the construct used)
#   - **SampleNucleicAcidAssociation**: Links nucleic acids to samples (with role, copy number,
#     structural form, how the strand was made, modifications, and observed mass)
#   - **ExperimentInstrumentAssociation**: Links instruments to experiments (with role: primary, detector)
#   - **WorkflowExperimentAssociation**: Links source experiments to workflows
#   - **WorkflowInputAssociation**: Links input files to workflows
#   - **WorkflowOutputAssociation**: Links output files to workflows
#   - **StudyPersonAssociation**: Links people to studies (with role, author position, corresponding flag)
#   - **ExperimentPersonAssociation**: Links people to experiment runs (with role: operator, local contact)
#   - **WorkflowPersonAssociation**: Links people to workflow runs (with role: analyst, reviewer)
#   - **SpatialAnnotationPersonAssociation**: Links people to spatial annotations (with role, author position)
#   - **AnnotationShapeFileAssociation**: Links annotation shapes to the files that hold their geometry
#   - **AnnotationFileReconstructionAssociation**: Links annotation files to the tomograms, or the alignment, whose coordinates they use
#   - **StudyOrganizationAssociation**: Links organizations to studies (with role and award number)
#   - **PersonOrganizationAssociation**: Links people to organizations (with role and affiliation dates)
#
#   This relational design enables:
#   - **Sample reuse**: The same sample can be used in multiple studies and experiments
#   - **Protein reuse**: The same protein is described once and linked from every sample that contains it
#   - **Nucleic acid reuse**: Likewise for a DNA or RNA strand - one record, linked from every sample it is in
#   - **Multi-instrument experiments**: An experiment can use multiple instruments with different roles
#   - **Integrative workflows**: A workflow can combine data from multiple experiments
#
#   ## Example Usage
#
#   A typical cryo-EM study of a protein complex would include:
#   1. Sample records for the purified complex with molecular weight and buffer composition
#   2. Grid preparation details with vitrification parameters
#   3. Microscope specifications and data collection parameters
#   4. Processing workflows from motion correction through 3D refinement
#   5. Final reconstructed volumes and fitted atomic models
#
#   A multimodal plant imaging study might combine:
#   1. Whole plant optical imaging for morphology
#   2. XRF imaging to map nutrient distribution
#   3. FTIR spectroscopy to identify stress-related molecular changes
#   4. Fluorescence microscopy to track specific protein responses
#   5. Cryo-EM of isolated organelles for ultrastructural details
#
#   ## Key Features
#
#   - **Relational design**: Flat entity tables with explicit association tables for M:N relationships
#   - **SQL-friendly**: Maps directly to normalized database tables
#   - **Technique-agnostic core**: The same schema handles data from any structural biology method
#   - **Rich metadata**: Comprehensive tracking from sample to structure
#   - **Workflow provenance**: Complete computational reproducibility
#   - **Multimodal support**: Seamlessly integrate data across scales and techniques
#   - **Standards-compliant**: Follows FAIR principles and integrates with existing ontologies
#
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Curie, Date, Float, Integer, String, Uri, Uriorcurie
from linkml_runtime.utils.metamodelcore import Bool, Curie, URI, URIorCURIE, XSDDate

metamodel_version = "1.7.0"
version = "0.1.2.post450.dev0+4d15a93b"

# Namespaces
BTO = CurieNamespace('BTO', 'http://purl.obolibrary.org/obo/BTO_')
CDPO = CurieNamespace('CDPO', 'http://purl.obolibrary.org/obo/CDPO_')
CHEBI = CurieNamespace('CHEBI', 'http://purl.obolibrary.org/obo/CHEBI_')
CHMO = CurieNamespace('CHMO', 'http://purl.obolibrary.org/obo/CHMO_')
CL = CurieNamespace('CL', 'http://purl.obolibrary.org/obo/CL_')
CVCL = CurieNamespace('CVCL', 'https://www.cellosaurus.org/CVCL_')
GO = CurieNamespace('GO', 'http://purl.obolibrary.org/obo/GO_')
HSAPDV = CurieNamespace('HsapDv', 'http://purl.obolibrary.org/obo/HsapDv_')
IHMCIF = CurieNamespace('IHMCIF', 'https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Items/')
MONDO = CurieNamespace('MONDO', 'http://purl.obolibrary.org/obo/MONDO_')
MMUSDV = CurieNamespace('MmusDv', 'http://purl.obolibrary.org/obo/MmusDv_')
NCBITAXON = CurieNamespace('NCBITaxon', 'http://purl.obolibrary.org/obo/NCBITaxon_')
PATO = CurieNamespace('PATO', 'http://purl.obolibrary.org/obo/PATO_')
PANET = CurieNamespace('PaNET', 'http://purl.org/pan-science/PaNET/PaNET')
ROR = CurieNamespace('ROR', 'https://ror.org/')
UBERON = CurieNamespace('UBERON', 'http://purl.obolibrary.org/obo/UBERON_')
UO = CurieNamespace('UO', 'http://purl.obolibrary.org/obo/UO_')
WBBT = CurieNamespace('WBbt', 'http://purl.obolibrary.org/obo/WBbt_')
WBLS = CurieNamespace('WBls', 'http://purl.obolibrary.org/obo/WBls_')
ANL_LAMBDA = CurieNamespace('anl-lambda', 'https://sg.bio.anl.gov/lambda/')
BMRB = CurieNamespace('bmrb', 'https://bmrb.io/data_library/summary/index.php?bmrbId=')
CDP = CurieNamespace('cdp', 'https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/main/apiv2/schema/schema.yaml#')
CHEMBL_COMPOUND = CurieNamespace('chembl_compound', 'https://www.ebi.ac.uk/chembl/compound_report_card/')
DCTERMS = CurieNamespace('dcterms', 'http://purl.org/dc/terms/')
DOI = CurieNamespace('doi', 'https://doi.org/')
DRUGBANK = CurieNamespace('drugbank', 'https://go.drugbank.com/drugs/')
EMDB = CurieNamespace('emdb', 'https://www.ebi.ac.uk/emdb/')
EMSL = CurieNamespace('emsl', 'https://api.emsl.pnnl.gov/external/')
GLYTOUCAN = CurieNamespace('glytoucan', 'https://glytoucan.org/Structures/Glycans/')
IMGCIF = CurieNamespace('imgCIF', 'https://github.com/dials/cbflib/blob/main/doc/cif_img_1.8.6.dic#')
INSDC = CurieNamespace('insdc', 'https://www.ebi.ac.uk/ena/data/view/')
ISPYB = CurieNamespace('ispyb', 'https://ispyb.github.io/ISPyB/')
LAMBDA = CurieNamespace('lambda', 'http://w3id.org/lambda/')
LAMBDABER = CurieNamespace('lambdaber', 'http://w3id.org/lambda/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
MMCIF = CurieNamespace('mmCIF', 'http://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/')
NMDC = CurieNamespace('nmdc', 'https://w3id.org/nmdc/')
NSLS2 = CurieNamespace('nsls2', 'https://github.com/NSLS2/BER-LAMBDA/')
PDB = CurieNamespace('pdb', 'https://www.rcsb.org/structure/')
PDB_LIGAND = CurieNamespace('pdb_ligand', 'https://www.rcsb.org/ligand/')
PMID = CurieNamespace('pmid', 'https://pubmed.ncbi.nlm.nih.gov/')
PROV = CurieNamespace('prov', 'http://www.w3.org/ns/prov#')
PUBCHEM_COMPOUND = CurieNamespace('pubchem_compound', 'https://pubchem.ncbi.nlm.nih.gov/compound/')
QUD = CurieNamespace('qud', 'http://qudt.org/1.1/schema/qudt#')
RCSB = CurieNamespace('rcsb', 'https://data.rcsb.org/data-attributes.html#')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
REFSEQ = CurieNamespace('refseq', 'https://www.ncbi.nlm.nih.gov/nuccore/')
RFAM = CurieNamespace('rfam', 'https://rfam.org/family/')
RNACENTRAL = CurieNamespace('rnacentral', 'https://rnacentral.org/rna/')
SASBDB = CurieNamespace('sasbdb', 'https://www.sasbdb.org/data/')
SCHEMA = CurieNamespace('schema', 'https://schema.org/')
SIMPLESCATTERING = CurieNamespace('simplescattering', 'https://www.simplescattering.com/open_dataset/')
SIO = CurieNamespace('sio', 'http://semanticscience.org/resource/')
SKOS = CurieNamespace('skos', 'http://www.w3.org/2004/02/skos/core#')
SSRL_MX = CurieNamespace('ssrl-mx', 'https://smb.slac.stanford.edu/dev/lims/lambda/')
UNIPROT = CurieNamespace('uniprot', 'http://purl.uniprot.org/uniprot/')
WIKIDATA = CurieNamespace('wikidata', 'http://www.wikidata.org/entity/')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = LAMBDA


# Types
class DecimalDegree(float):
    """ A decimal degree expresses latitude or longitude as decimal fractions. """
    type_class_uri = XSD["decimal"]
    type_class_curie = "xsd:decimal"
    type_name = "decimal degree"
    type_model_uri = LAMBDA.DecimalDegree


class SmilesString(String):
    """ A SMILES representation of a chemical structure """
    type_class_uri = XSD["string"]
    type_class_curie = "xsd:string"
    type_name = "smiles_string"
    type_model_uri = LAMBDA.SmilesString


# Class references
class NamedThingId(URIorCURIE):
    pass


class DatasetId(NamedThingId):
    pass


class StudyId(NamedThingId):
    pass


class PublicationId(NamedThingId):
    pass


class PersonId(NamedThingId):
    pass


class OrganizationId(NamedThingId):
    pass


class SampleId(NamedThingId):
    pass


class ProteinId(NamedThingId):
    pass


class ProteinConstructId(NamedThingId):
    pass


class NucleicAcidId(NamedThingId):
    pass


class SmallMoleculeId(NamedThingId):
    pass


class SampleComponentId(NamedThingId):
    pass


class SamplePreparationId(NamedThingId):
    pass


class InstrumentId(NamedThingId):
    pass


class CryoEMInstrumentId(InstrumentId):
    pass


class XRayInstrumentId(InstrumentId):
    pass


class SANSInstrumentId(InstrumentId):
    pass


class NMRInstrumentId(InstrumentId):
    pass


class SAXSInstrumentId(InstrumentId):
    pass


class BeamlineInstrumentId(InstrumentId):
    pass


class ExperimentRunId(NamedThingId):
    pass


class WorkflowRunId(NamedThingId):
    pass


class DataFileId(NamedThingId):
    pass


class TiltSeriesId(NamedThingId):
    pass


class TiltSeriesAlignmentId(NamedThingId):
    pass


class ImageId(NamedThingId):
    pass


class Image2DId(ImageId):
    pass


class Image3DId(ImageId):
    pass


class MovieId(Image2DId):
    pass


class MicrographId(Image2DId):
    pass


class TomogramId(Image3DId):
    pass


class FTIRImageId(ImageId):
    pass


class FluorescenceImageId(Image2DId):
    pass


class OpticalImageId(Image2DId):
    pass


class XRFImageId(Image2DId):
    pass


class SpatialAnnotationId(NamedThingId):
    pass


class AnnotationShapeId(NamedThingId):
    pass


class OntologyTermId(NamedThingId):
    pass


class ProteinAnnotationId(NamedThingId):
    pass


class FunctionalSiteId(ProteinAnnotationId):
    pass


class StructuralFeatureId(ProteinAnnotationId):
    pass


class ProteinProteinInteractionId(ProteinAnnotationId):
    pass


class MutationEffectId(ProteinAnnotationId):
    pass


class ConformationalEnsembleId(NamedThingId):
    pass


class PostTranslationalModificationId(ProteinAnnotationId):
    pass


class EvolutionaryConservationId(ProteinAnnotationId):
    pass


class AggregatedProteinViewId(NamedThingId):
    pass


class MeasurementConditionsId(NamedThingId):
    pass


@dataclass(repr=False)
class NamedThing(YAMLRoot):
    """
    A named thing
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["NamedThing"]
    class_class_curie: ClassVar[str] = "lambda:NamedThing"
    class_name: ClassVar[str] = "NamedThing"
    class_model_uri: ClassVar[URIRef] = LAMBDA.NamedThing

    id: Union[str, NamedThingId] = None
    title: Optional[str] = None
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NamedThingId):
            self.id = NamedThingId(self.id)

        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AttributeGroup(YAMLRoot):
    """
    A grouping of related data attributes that form a logical unit
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["AttributeGroup"]
    class_class_curie: ClassVar[str] = "lambda:AttributeGroup"
    class_name: ClassVar[str] = "AttributeGroup"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AttributeGroup

    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Dataset(NamedThing):
    """
    Root container holding flat entity collections and association tables. Follows relational database design patterns
    for structural biology data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Dataset"]
    class_class_curie: ClassVar[str] = "lambda:Dataset"
    class_name: ClassVar[str] = "Dataset"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Dataset

    id: Union[str, DatasetId] = None
    keywords: Optional[Union[str, list[str]]] = empty_list()
    deposition_date: Optional[str] = None
    release_date: Optional[str] = None
    last_revision_date: Optional[str] = None
    revision: Optional[str] = None
    studies: Optional[Union[dict[Union[str, StudyId], Union[dict, "Study"]], list[Union[dict, "Study"]]]] = empty_dict()
    persons: Optional[Union[dict[Union[str, PersonId], Union[dict, "Person"]], list[Union[dict, "Person"]]]] = empty_dict()
    organizations: Optional[Union[dict[Union[str, OrganizationId], Union[dict, "Organization"]], list[Union[dict, "Organization"]]]] = empty_dict()
    publications: Optional[Union[dict[Union[str, PublicationId], Union[dict, "Publication"]], list[Union[dict, "Publication"]]]] = empty_dict()
    instruments: Optional[Union[dict[Union[str, InstrumentId], Union[dict, "Instrument"]], list[Union[dict, "Instrument"]]]] = empty_dict()
    proteins: Optional[Union[dict[Union[str, ProteinId], Union[dict, "Protein"]], list[Union[dict, "Protein"]]]] = empty_dict()
    protein_constructs: Optional[Union[dict[Union[str, ProteinConstructId], Union[dict, "ProteinConstruct"]], list[Union[dict, "ProteinConstruct"]]]] = empty_dict()
    nucleic_acids: Optional[Union[dict[Union[str, NucleicAcidId], Union[dict, "NucleicAcid"]], list[Union[dict, "NucleicAcid"]]]] = empty_dict()
    small_molecules: Optional[Union[dict[Union[str, SmallMoleculeId], Union[dict, "SmallMolecule"]], list[Union[dict, "SmallMolecule"]]]] = empty_dict()
    samples: Optional[Union[dict[Union[str, SampleId], Union[dict, "Sample"]], list[Union[dict, "Sample"]]]] = empty_dict()
    sample_components: Optional[Union[dict[Union[str, SampleComponentId], Union[dict, "SampleComponent"]], list[Union[dict, "SampleComponent"]]]] = empty_dict()
    sample_preparations: Optional[Union[dict[Union[str, SamplePreparationId], Union[dict, "SamplePreparation"]], list[Union[dict, "SamplePreparation"]]]] = empty_dict()
    experiment_runs: Optional[Union[dict[Union[str, ExperimentRunId], Union[dict, "ExperimentRun"]], list[Union[dict, "ExperimentRun"]]]] = empty_dict()
    tilt_series: Optional[Union[dict[Union[str, TiltSeriesId], Union[dict, "TiltSeries"]], list[Union[dict, "TiltSeries"]]]] = empty_dict()
    tilt_series_alignments: Optional[Union[dict[Union[str, TiltSeriesAlignmentId], Union[dict, "TiltSeriesAlignment"]], list[Union[dict, "TiltSeriesAlignment"]]]] = empty_dict()
    tilt_series_alignment_parameters: Optional[Union[Union[dict, "TiltSeriesAlignmentParameters"], list[Union[dict, "TiltSeriesAlignmentParameters"]]]] = empty_list()
    workflow_runs: Optional[Union[dict[Union[str, WorkflowRunId], Union[dict, "WorkflowRun"]], list[Union[dict, "WorkflowRun"]]]] = empty_dict()
    data_files: Optional[Union[dict[Union[str, DataFileId], Union[dict, "DataFile"]], list[Union[dict, "DataFile"]]]] = empty_dict()
    images: Optional[Union[dict[Union[str, ImageId], Union[dict, "Image"]], list[Union[dict, "Image"]]]] = empty_dict()
    spatial_annotations: Optional[Union[dict[Union[str, SpatialAnnotationId], Union[dict, "SpatialAnnotation"]], list[Union[dict, "SpatialAnnotation"]]]] = empty_dict()
    annotation_shapes: Optional[Union[dict[Union[str, AnnotationShapeId], Union[dict, "AnnotationShape"]], list[Union[dict, "AnnotationShape"]]]] = empty_dict()
    study_sample_associations: Optional[Union[Union[dict, "StudySampleAssociation"], list[Union[dict, "StudySampleAssociation"]]]] = empty_list()
    study_experiment_associations: Optional[Union[Union[dict, "StudyExperimentAssociation"], list[Union[dict, "StudyExperimentAssociation"]]]] = empty_list()
    study_workflow_associations: Optional[Union[Union[dict, "StudyWorkflowAssociation"], list[Union[dict, "StudyWorkflowAssociation"]]]] = empty_list()
    experiment_sample_associations: Optional[Union[Union[dict, "ExperimentSampleAssociation"], list[Union[dict, "ExperimentSampleAssociation"]]]] = empty_list()
    experiment_instrument_associations: Optional[Union[Union[dict, "ExperimentInstrumentAssociation"], list[Union[dict, "ExperimentInstrumentAssociation"]]]] = empty_list()
    sample_protein_associations: Optional[Union[Union[dict, "SampleProteinAssociation"], list[Union[dict, "SampleProteinAssociation"]]]] = empty_list()
    sample_nucleic_acid_associations: Optional[Union[Union[dict, "SampleNucleicAcidAssociation"], list[Union[dict, "SampleNucleicAcidAssociation"]]]] = empty_list()
    sample_component_interactions: Optional[Union[Union[dict, "SampleComponentInteraction"], list[Union[dict, "SampleComponentInteraction"]]]] = empty_list()
    workflow_experiment_associations: Optional[Union[Union[dict, "WorkflowExperimentAssociation"], list[Union[dict, "WorkflowExperimentAssociation"]]]] = empty_list()
    workflow_input_associations: Optional[Union[Union[dict, "WorkflowInputAssociation"], list[Union[dict, "WorkflowInputAssociation"]]]] = empty_list()
    workflow_output_associations: Optional[Union[Union[dict, "WorkflowOutputAssociation"], list[Union[dict, "WorkflowOutputAssociation"]]]] = empty_list()
    study_person_associations: Optional[Union[Union[dict, "StudyPersonAssociation"], list[Union[dict, "StudyPersonAssociation"]]]] = empty_list()
    experiment_person_associations: Optional[Union[Union[dict, "ExperimentPersonAssociation"], list[Union[dict, "ExperimentPersonAssociation"]]]] = empty_list()
    workflow_person_associations: Optional[Union[Union[dict, "WorkflowPersonAssociation"], list[Union[dict, "WorkflowPersonAssociation"]]]] = empty_list()
    spatial_annotation_person_associations: Optional[Union[Union[dict, "SpatialAnnotationPersonAssociation"], list[Union[dict, "SpatialAnnotationPersonAssociation"]]]] = empty_list()
    annotation_shape_file_associations: Optional[Union[Union[dict, "AnnotationShapeFileAssociation"], list[Union[dict, "AnnotationShapeFileAssociation"]]]] = empty_list()
    annotation_file_reconstruction_associations: Optional[Union[Union[dict, "AnnotationFileReconstructionAssociation"], list[Union[dict, "AnnotationFileReconstructionAssociation"]]]] = empty_list()
    study_organization_associations: Optional[Union[Union[dict, "StudyOrganizationAssociation"], list[Union[dict, "StudyOrganizationAssociation"]]]] = empty_list()
    study_publication_associations: Optional[Union[Union[dict, "StudyPublicationAssociation"], list[Union[dict, "StudyPublicationAssociation"]]]] = empty_list()
    person_organization_associations: Optional[Union[Union[dict, "PersonOrganizationAssociation"], list[Union[dict, "PersonOrganizationAssociation"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DatasetId):
            self.id = DatasetId(self.id)

        if not isinstance(self.keywords, list):
            self.keywords = [self.keywords] if self.keywords is not None else []
        self.keywords = [v if isinstance(v, str) else str(v) for v in self.keywords]

        if self.deposition_date is not None and not isinstance(self.deposition_date, str):
            self.deposition_date = str(self.deposition_date)

        if self.release_date is not None and not isinstance(self.release_date, str):
            self.release_date = str(self.release_date)

        if self.last_revision_date is not None and not isinstance(self.last_revision_date, str):
            self.last_revision_date = str(self.last_revision_date)

        if self.revision is not None and not isinstance(self.revision, str):
            self.revision = str(self.revision)

        self._normalize_inlined_as_list(slot_name="studies", slot_type=Study, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="persons", slot_type=Person, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="organizations", slot_type=Organization, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="publications", slot_type=Publication, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="instruments", slot_type=Instrument, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="proteins", slot_type=Protein, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="protein_constructs", slot_type=ProteinConstruct, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="nucleic_acids", slot_type=NucleicAcid, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="small_molecules", slot_type=SmallMolecule, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="samples", slot_type=Sample, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="sample_components", slot_type=SampleComponent, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="sample_preparations", slot_type=SamplePreparation, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="experiment_runs", slot_type=ExperimentRun, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="tilt_series", slot_type=TiltSeries, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="tilt_series_alignments", slot_type=TiltSeriesAlignment, key_name="id", keyed=True)

        if not isinstance(self.tilt_series_alignment_parameters, list):
            self.tilt_series_alignment_parameters = [self.tilt_series_alignment_parameters] if self.tilt_series_alignment_parameters is not None else []
        self.tilt_series_alignment_parameters = [v if isinstance(v, TiltSeriesAlignmentParameters) else TiltSeriesAlignmentParameters(**as_dict(v)) for v in self.tilt_series_alignment_parameters]

        self._normalize_inlined_as_list(slot_name="workflow_runs", slot_type=WorkflowRun, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="data_files", slot_type=DataFile, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="images", slot_type=Image, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="spatial_annotations", slot_type=SpatialAnnotation, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="annotation_shapes", slot_type=AnnotationShape, key_name="id", keyed=True)

        if not isinstance(self.study_sample_associations, list):
            self.study_sample_associations = [self.study_sample_associations] if self.study_sample_associations is not None else []
        self.study_sample_associations = [v if isinstance(v, StudySampleAssociation) else StudySampleAssociation(**as_dict(v)) for v in self.study_sample_associations]

        if not isinstance(self.study_experiment_associations, list):
            self.study_experiment_associations = [self.study_experiment_associations] if self.study_experiment_associations is not None else []
        self.study_experiment_associations = [v if isinstance(v, StudyExperimentAssociation) else StudyExperimentAssociation(**as_dict(v)) for v in self.study_experiment_associations]

        if not isinstance(self.study_workflow_associations, list):
            self.study_workflow_associations = [self.study_workflow_associations] if self.study_workflow_associations is not None else []
        self.study_workflow_associations = [v if isinstance(v, StudyWorkflowAssociation) else StudyWorkflowAssociation(**as_dict(v)) for v in self.study_workflow_associations]

        if not isinstance(self.experiment_sample_associations, list):
            self.experiment_sample_associations = [self.experiment_sample_associations] if self.experiment_sample_associations is not None else []
        self.experiment_sample_associations = [v if isinstance(v, ExperimentSampleAssociation) else ExperimentSampleAssociation(**as_dict(v)) for v in self.experiment_sample_associations]

        if not isinstance(self.experiment_instrument_associations, list):
            self.experiment_instrument_associations = [self.experiment_instrument_associations] if self.experiment_instrument_associations is not None else []
        self.experiment_instrument_associations = [v if isinstance(v, ExperimentInstrumentAssociation) else ExperimentInstrumentAssociation(**as_dict(v)) for v in self.experiment_instrument_associations]

        if not isinstance(self.sample_protein_associations, list):
            self.sample_protein_associations = [self.sample_protein_associations] if self.sample_protein_associations is not None else []
        self.sample_protein_associations = [v if isinstance(v, SampleProteinAssociation) else SampleProteinAssociation(**as_dict(v)) for v in self.sample_protein_associations]

        if not isinstance(self.sample_nucleic_acid_associations, list):
            self.sample_nucleic_acid_associations = [self.sample_nucleic_acid_associations] if self.sample_nucleic_acid_associations is not None else []
        self.sample_nucleic_acid_associations = [v if isinstance(v, SampleNucleicAcidAssociation) else SampleNucleicAcidAssociation(**as_dict(v)) for v in self.sample_nucleic_acid_associations]

        if not isinstance(self.sample_component_interactions, list):
            self.sample_component_interactions = [self.sample_component_interactions] if self.sample_component_interactions is not None else []
        self.sample_component_interactions = [v if isinstance(v, SampleComponentInteraction) else SampleComponentInteraction(**as_dict(v)) for v in self.sample_component_interactions]

        if not isinstance(self.workflow_experiment_associations, list):
            self.workflow_experiment_associations = [self.workflow_experiment_associations] if self.workflow_experiment_associations is not None else []
        self.workflow_experiment_associations = [v if isinstance(v, WorkflowExperimentAssociation) else WorkflowExperimentAssociation(**as_dict(v)) for v in self.workflow_experiment_associations]

        if not isinstance(self.workflow_input_associations, list):
            self.workflow_input_associations = [self.workflow_input_associations] if self.workflow_input_associations is not None else []
        self.workflow_input_associations = [v if isinstance(v, WorkflowInputAssociation) else WorkflowInputAssociation(**as_dict(v)) for v in self.workflow_input_associations]

        if not isinstance(self.workflow_output_associations, list):
            self.workflow_output_associations = [self.workflow_output_associations] if self.workflow_output_associations is not None else []
        self.workflow_output_associations = [v if isinstance(v, WorkflowOutputAssociation) else WorkflowOutputAssociation(**as_dict(v)) for v in self.workflow_output_associations]

        if not isinstance(self.study_person_associations, list):
            self.study_person_associations = [self.study_person_associations] if self.study_person_associations is not None else []
        self.study_person_associations = [v if isinstance(v, StudyPersonAssociation) else StudyPersonAssociation(**as_dict(v)) for v in self.study_person_associations]

        if not isinstance(self.experiment_person_associations, list):
            self.experiment_person_associations = [self.experiment_person_associations] if self.experiment_person_associations is not None else []
        self.experiment_person_associations = [v if isinstance(v, ExperimentPersonAssociation) else ExperimentPersonAssociation(**as_dict(v)) for v in self.experiment_person_associations]

        if not isinstance(self.workflow_person_associations, list):
            self.workflow_person_associations = [self.workflow_person_associations] if self.workflow_person_associations is not None else []
        self.workflow_person_associations = [v if isinstance(v, WorkflowPersonAssociation) else WorkflowPersonAssociation(**as_dict(v)) for v in self.workflow_person_associations]

        if not isinstance(self.spatial_annotation_person_associations, list):
            self.spatial_annotation_person_associations = [self.spatial_annotation_person_associations] if self.spatial_annotation_person_associations is not None else []
        self.spatial_annotation_person_associations = [v if isinstance(v, SpatialAnnotationPersonAssociation) else SpatialAnnotationPersonAssociation(**as_dict(v)) for v in self.spatial_annotation_person_associations]

        if not isinstance(self.annotation_shape_file_associations, list):
            self.annotation_shape_file_associations = [self.annotation_shape_file_associations] if self.annotation_shape_file_associations is not None else []
        self.annotation_shape_file_associations = [v if isinstance(v, AnnotationShapeFileAssociation) else AnnotationShapeFileAssociation(**as_dict(v)) for v in self.annotation_shape_file_associations]

        if not isinstance(self.annotation_file_reconstruction_associations, list):
            self.annotation_file_reconstruction_associations = [self.annotation_file_reconstruction_associations] if self.annotation_file_reconstruction_associations is not None else []
        self.annotation_file_reconstruction_associations = [v if isinstance(v, AnnotationFileReconstructionAssociation) else AnnotationFileReconstructionAssociation(**as_dict(v)) for v in self.annotation_file_reconstruction_associations]

        if not isinstance(self.study_organization_associations, list):
            self.study_organization_associations = [self.study_organization_associations] if self.study_organization_associations is not None else []
        self.study_organization_associations = [v if isinstance(v, StudyOrganizationAssociation) else StudyOrganizationAssociation(**as_dict(v)) for v in self.study_organization_associations]

        if not isinstance(self.study_publication_associations, list):
            self.study_publication_associations = [self.study_publication_associations] if self.study_publication_associations is not None else []
        self.study_publication_associations = [v if isinstance(v, StudyPublicationAssociation) else StudyPublicationAssociation(**as_dict(v)) for v in self.study_publication_associations]

        if not isinstance(self.person_organization_associations, list):
            self.person_organization_associations = [self.person_organization_associations] if self.person_organization_associations is not None else []
        self.person_organization_associations = [v if isinstance(v, PersonOrganizationAssociation) else PersonOrganizationAssociation(**as_dict(v)) for v in self.person_organization_associations]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Study(NamedThing):
    """
    A logical grouping of related experiments investigating a research question. In the relational model, Study is
    lightweight - all relationships are via association tables.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Study"]
    class_class_curie: ClassVar[str] = "lambda:Study"
    class_name: ClassVar[str] = "Study"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Study

    id: Union[str, StudyId] = None
    proposal_id: Optional[str] = None
    keywords: Optional[Union[str, list[str]]] = empty_list()
    database_cross_references: Optional[Union[Union[dict, "DatabaseCrossReference"], list[Union[dict, "DatabaseCrossReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StudyId):
            self.id = StudyId(self.id)

        if self.proposal_id is not None and not isinstance(self.proposal_id, str):
            self.proposal_id = str(self.proposal_id)

        if not isinstance(self.keywords, list):
            self.keywords = [self.keywords] if self.keywords is not None else []
        self.keywords = [v if isinstance(v, str) else str(v) for v in self.keywords]

        if not isinstance(self.database_cross_references, list):
            self.database_cross_references = [self.database_cross_references] if self.database_cross_references is not None else []
        self.database_cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.database_cross_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Publication(NamedThing):
    """
    A journal article, book chapter or preprint describing a study. Identified by DOI (doi:10.1038/s41422-022-00680-4)
    where one exists, else by PubMed id (pmid:35726088), else by an id local to the source. The inherited title is the
    article title.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Publication"]
    class_class_curie: ClassVar[str] = "lambda:Publication"
    class_name: ClassVar[str] = "Publication"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Publication

    id: Union[str, PublicationId] = None
    doi: Optional[Union[str, URIorCURIE]] = None
    pubmed_id: Optional[Union[str, URIorCURIE]] = None
    authors: Optional[Union[str, list[str]]] = empty_list()
    journal: Optional[str] = None
    journal_abbreviation: Optional[str] = None
    journal_issn: Optional[str] = None
    journal_country: Optional[str] = None
    volume: Optional[str] = None
    issue: Optional[str] = None
    page_first: Optional[str] = None
    page_last: Optional[str] = None
    year: Optional[int] = None
    language: Optional[str] = None
    book_title: Optional[str] = None
    book_publisher: Optional[str] = None
    book_publisher_city: Optional[str] = None
    book_isbn: Optional[str] = None
    unpublished: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PublicationId):
            self.id = PublicationId(self.id)

        if self.doi is not None and not isinstance(self.doi, URIorCURIE):
            self.doi = URIorCURIE(self.doi)

        if self.pubmed_id is not None and not isinstance(self.pubmed_id, URIorCURIE):
            self.pubmed_id = URIorCURIE(self.pubmed_id)

        if not isinstance(self.authors, list):
            self.authors = [self.authors] if self.authors is not None else []
        self.authors = [v if isinstance(v, str) else str(v) for v in self.authors]

        if self.journal is not None and not isinstance(self.journal, str):
            self.journal = str(self.journal)

        if self.journal_abbreviation is not None and not isinstance(self.journal_abbreviation, str):
            self.journal_abbreviation = str(self.journal_abbreviation)

        if self.journal_issn is not None and not isinstance(self.journal_issn, str):
            self.journal_issn = str(self.journal_issn)

        if self.journal_country is not None and not isinstance(self.journal_country, str):
            self.journal_country = str(self.journal_country)

        if self.volume is not None and not isinstance(self.volume, str):
            self.volume = str(self.volume)

        if self.issue is not None and not isinstance(self.issue, str):
            self.issue = str(self.issue)

        if self.page_first is not None and not isinstance(self.page_first, str):
            self.page_first = str(self.page_first)

        if self.page_last is not None and not isinstance(self.page_last, str):
            self.page_last = str(self.page_last)

        if self.year is not None and not isinstance(self.year, int):
            self.year = int(self.year)

        if self.language is not None and not isinstance(self.language, str):
            self.language = str(self.language)

        if self.book_title is not None and not isinstance(self.book_title, str):
            self.book_title = str(self.book_title)

        if self.book_publisher is not None and not isinstance(self.book_publisher, str):
            self.book_publisher = str(self.book_publisher)

        if self.book_publisher_city is not None and not isinstance(self.book_publisher_city, str):
            self.book_publisher_city = str(self.book_publisher_city)

        if self.book_isbn is not None and not isinstance(self.book_isbn, str):
            self.book_isbn = str(self.book_isbn)

        if self.unpublished is not None and not isinstance(self.unpublished, Bool):
            self.unpublished = Bool(self.unpublished)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyPublicationAssociation(YAMLRoot):
    """
    Links a study to a publication that describes it
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudyPublicationAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudyPublicationAssociation"
    class_name: ClassVar[str] = "StudyPublicationAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudyPublicationAssociation

    study_id: Union[str, StudyId] = None
    publication_id: Union[str, PublicationId] = None
    is_primary: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.publication_id):
            self.MissingRequiredField("publication_id")
        if not isinstance(self.publication_id, PublicationId):
            self.publication_id = PublicationId(self.publication_id)

        if self.is_primary is not None and not isinstance(self.is_primary, Bool):
            self.is_primary = Bool(self.is_primary)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Person(NamedThing):
    """
    A person involved in producing, processing or publishing data - a principal investigator, beamline operator, data
    analyst or curator. In the relational model, Person is lightweight: which study, experiment or workflow a person
    is attached to, and in what capacity, is carried by the person association tables in Dataset, so one person record
    serves every role they hold across a dataset.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Person"]
    class_class_curie: ClassVar[str] = "lambda:Person"
    class_name: ClassVar[str] = "Person"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Person

    id: Union[str, PersonId] = None
    orcid: Optional[Union[str, URIorCURIE]] = None
    full_name: Optional[str] = None
    given_name: Optional[str] = None
    family_name: Optional[str] = None
    email: Optional[str] = None
    affiliation: Optional[str] = None
    affiliation_ror: Optional[Union[str, URIorCURIE]] = None
    person_local_id: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PersonId):
            self.id = PersonId(self.id)

        if self.orcid is not None and not isinstance(self.orcid, URIorCURIE):
            self.orcid = URIorCURIE(self.orcid)

        if self.full_name is not None and not isinstance(self.full_name, str):
            self.full_name = str(self.full_name)

        if self.given_name is not None and not isinstance(self.given_name, str):
            self.given_name = str(self.given_name)

        if self.family_name is not None and not isinstance(self.family_name, str):
            self.family_name = str(self.family_name)

        if self.email is not None and not isinstance(self.email, str):
            self.email = str(self.email)

        if self.affiliation is not None and not isinstance(self.affiliation, str):
            self.affiliation = str(self.affiliation)

        if self.affiliation_ror is not None and not isinstance(self.affiliation_ror, URIorCURIE):
            self.affiliation_ror = URIorCURIE(self.affiliation_ror)

        if self.person_local_id is not None and not isinstance(self.person_local_id, str):
            self.person_local_id = str(self.person_local_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Organization(NamedThing):
    """
    An institution, facility, laboratory or funding body - a national laboratory, a university, a light source, an
    agency that funded the work.
    This is the structured home for organizational identity that the schema otherwise carries as unvalidated free text
    in three places: the annotations on FacilityEnum permissible values (`parent_organization`, `parent_ror`,
    `location`, `country`, `doe_office`, `website`, `wikidata_id`), Instrument's `facility_name` / `facility_ror`
    pair, and Person's `affiliation` / `affiliation_ror` pair. FacilityEnum remains the controlled vocabulary that
    says *which* facility something is; Organization is the record that says what that facility is, where, and who
    runs it - and lets a parent institution be stated once rather than restated by every entity that refers to it.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Organization"]
    class_class_curie: ClassVar[str] = "lambda:Organization"
    class_name: ClassVar[str] = "Organization"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Organization

    id: Union[str, OrganizationId] = None
    ror: Optional[Union[str, URIorCURIE]] = None
    acronym: Optional[str] = None
    organization_type: Optional[Union[str, "OrganizationTypeEnum"]] = None
    facility_code: Optional[Union[str, "FacilityEnum"]] = None
    facility_type: Optional[Union[str, "FacilityTypeEnum"]] = None
    parent_organization_id: Optional[Union[str, OrganizationId]] = None
    location: Optional[str] = None
    country: Optional[str] = None
    website: Optional[Union[str, URIorCURIE]] = None
    wikidata_id: Optional[str] = None
    is_doe_facility: Optional[Union[bool, Bool]] = None
    doe_office: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OrganizationId):
            self.id = OrganizationId(self.id)

        if self.ror is not None and not isinstance(self.ror, URIorCURIE):
            self.ror = URIorCURIE(self.ror)

        if self.acronym is not None and not isinstance(self.acronym, str):
            self.acronym = str(self.acronym)

        if self.organization_type is not None and not isinstance(self.organization_type, OrganizationTypeEnum):
            self.organization_type = OrganizationTypeEnum(self.organization_type)

        if self.facility_code is not None and not isinstance(self.facility_code, FacilityEnum):
            self.facility_code = FacilityEnum(self.facility_code)

        if self.facility_type is not None and not isinstance(self.facility_type, FacilityTypeEnum):
            self.facility_type = FacilityTypeEnum(self.facility_type)

        if self.parent_organization_id is not None and not isinstance(self.parent_organization_id, OrganizationId):
            self.parent_organization_id = OrganizationId(self.parent_organization_id)

        if self.location is not None and not isinstance(self.location, str):
            self.location = str(self.location)

        if self.country is not None and not isinstance(self.country, str):
            self.country = str(self.country)

        if self.website is not None and not isinstance(self.website, URIorCURIE):
            self.website = URIorCURIE(self.website)

        if self.wikidata_id is not None and not isinstance(self.wikidata_id, str):
            self.wikidata_id = str(self.wikidata_id)

        if self.is_doe_facility is not None and not isinstance(self.is_doe_facility, Bool):
            self.is_doe_facility = Bool(self.is_doe_facility)

        if self.doe_office is not None and not isinstance(self.doe_office, str):
            self.doe_office = str(self.doe_office)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Sample(NamedThing):
    """
    A physical biological sample used in structural biology experiments. Records what is true of this preparation -
    buffer, concentration, storage, purity, the construct and tags used. The identity of the protein(s) it contains
    belongs on Protein, linked through SampleProteinAssociation, so a protein studied in ten preparations is described
    once. The nucleic acid(s) it contains belong on NucleicAcid in the same way, linked through
    SampleNucleicAcidAssociation; a protein-DNA complex is one sample with one row in each. Everything else it
    contains - ligands, ions, lipids, detergents, virus particles, organelles - and the full inventory of what is in
    it, one row per constituent with its role, lives in SampleComponent; what acts on what within the sample lives in
    SampleComponentInteraction.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Sample"]
    class_class_curie: ClassVar[str] = "lambda:Sample"
    class_name: ClassVar[str] = "Sample"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Sample

    id: Union[str, SampleId] = None
    sample_code: str = None
    sample_type: Union[str, "SampleTypeEnum"] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    molecular_composition: Optional[Union[dict, "MolecularComposition"]] = None
    molecular_weight: Optional[Union[dict, "QuantityValue"]] = None
    concentration: Optional[Union[dict, "QuantityValue"]] = None
    buffer_composition: Optional[Union[dict, "BufferComposition"]] = None
    preparation_method: Optional[str] = None
    storage_conditions: Optional[Union[dict, "StorageConditions"]] = None
    organism: Optional[Union[str, OntologyTermId]] = None
    anatomy: Optional[Union[str, OntologyTermId]] = None
    cell_type: Optional[Union[str, OntologyTermId]] = None
    strain_or_cell_line: Optional[Union[str, OntologyTermId]] = None
    cellular_component: Optional[Union[str, OntologyTermId]] = None
    development_stage: Optional[Union[str, OntologyTermId]] = None
    condition: Optional[Union[str, OntologyTermId]] = None
    parent_sample_id: Optional[Union[str, SampleId]] = None
    purity_percentage: Optional[Union[dict, "QuantityValue"]] = None
    quality_metrics: Optional[str] = None
    functional_sites: Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, "FunctionalSite"]], list[Union[dict, "FunctionalSite"]]]] = empty_dict()
    structural_features: Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, "StructuralFeature"]], list[Union[dict, "StructuralFeature"]]]] = empty_dict()
    protein_interactions: Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, "ProteinProteinInteraction"]], list[Union[dict, "ProteinProteinInteraction"]]]] = empty_dict()
    ligand_interactions: Optional[Union[Union[dict, "LigandInteraction"], list[Union[dict, "LigandInteraction"]]]] = empty_list()
    mutation_effects: Optional[Union[dict[Union[str, MutationEffectId], Union[dict, "MutationEffect"]], list[Union[dict, "MutationEffect"]]]] = empty_dict()
    ptm_annotations: Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, "PostTranslationalModification"]], list[Union[dict, "PostTranslationalModification"]]]] = empty_dict()
    biophysical_properties: Optional[Union[Union[dict, "BiophysicalProperty"], list[Union[dict, "BiophysicalProperty"]]]] = empty_list()
    evolutionary_conservation: Optional[Union[dict, "EvolutionaryConservation"]] = None
    conformational_ensemble: Optional[Union[dict, "ConformationalEnsemble"]] = None
    database_cross_references: Optional[Union[Union[dict, "DatabaseCrossReference"], list[Union[dict, "DatabaseCrossReference"]]]] = empty_list()
    protein_name: Optional[str] = None
    construct: Optional[str] = None
    tag: Optional[str] = None
    mutations: Optional[str] = None
    expression_system: Optional[str] = None
    ligand: Optional[str] = None
    oligomeric_state: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SampleId):
            self.id = SampleId(self.id)

        if self._is_empty(self.sample_code):
            self.MissingRequiredField("sample_code")
        if not isinstance(self.sample_code, str):
            self.sample_code = str(self.sample_code)

        if self._is_empty(self.sample_type):
            self.MissingRequiredField("sample_type")
        if not isinstance(self.sample_type, SampleTypeEnum):
            self.sample_type = SampleTypeEnum(self.sample_type)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.molecular_composition is not None and not isinstance(self.molecular_composition, MolecularComposition):
            self.molecular_composition = MolecularComposition(**as_dict(self.molecular_composition))

        if self.molecular_weight is not None and not isinstance(self.molecular_weight, QuantityValue):
            self.molecular_weight = QuantityValue(**as_dict(self.molecular_weight))

        if self.concentration is not None and not isinstance(self.concentration, QuantityValue):
            self.concentration = QuantityValue(**as_dict(self.concentration))

        if self.buffer_composition is not None and not isinstance(self.buffer_composition, BufferComposition):
            self.buffer_composition = BufferComposition(**as_dict(self.buffer_composition))

        if self.preparation_method is not None and not isinstance(self.preparation_method, str):
            self.preparation_method = str(self.preparation_method)

        if self.storage_conditions is not None and not isinstance(self.storage_conditions, StorageConditions):
            self.storage_conditions = StorageConditions(**as_dict(self.storage_conditions))

        if self.organism is not None and not isinstance(self.organism, OntologyTermId):
            self.organism = OntologyTermId(self.organism)

        if self.anatomy is not None and not isinstance(self.anatomy, OntologyTermId):
            self.anatomy = OntologyTermId(self.anatomy)

        if self.cell_type is not None and not isinstance(self.cell_type, OntologyTermId):
            self.cell_type = OntologyTermId(self.cell_type)

        if self.strain_or_cell_line is not None and not isinstance(self.strain_or_cell_line, OntologyTermId):
            self.strain_or_cell_line = OntologyTermId(self.strain_or_cell_line)

        if self.cellular_component is not None and not isinstance(self.cellular_component, OntologyTermId):
            self.cellular_component = OntologyTermId(self.cellular_component)

        if self.development_stage is not None and not isinstance(self.development_stage, OntologyTermId):
            self.development_stage = OntologyTermId(self.development_stage)

        if self.condition is not None and not isinstance(self.condition, OntologyTermId):
            self.condition = OntologyTermId(self.condition)

        if self.parent_sample_id is not None and not isinstance(self.parent_sample_id, SampleId):
            self.parent_sample_id = SampleId(self.parent_sample_id)

        if self.purity_percentage is not None and not isinstance(self.purity_percentage, QuantityValue):
            self.purity_percentage = QuantityValue(**as_dict(self.purity_percentage))

        if self.quality_metrics is not None and not isinstance(self.quality_metrics, str):
            self.quality_metrics = str(self.quality_metrics)

        self._normalize_inlined_as_list(slot_name="functional_sites", slot_type=FunctionalSite, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="structural_features", slot_type=StructuralFeature, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="protein_interactions", slot_type=ProteinProteinInteraction, key_name="id", keyed=True)

        if not isinstance(self.ligand_interactions, list):
            self.ligand_interactions = [self.ligand_interactions] if self.ligand_interactions is not None else []
        self.ligand_interactions = [v if isinstance(v, LigandInteraction) else LigandInteraction(**as_dict(v)) for v in self.ligand_interactions]

        self._normalize_inlined_as_list(slot_name="mutation_effects", slot_type=MutationEffect, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="ptm_annotations", slot_type=PostTranslationalModification, key_name="id", keyed=True)

        if not isinstance(self.biophysical_properties, list):
            self.biophysical_properties = [self.biophysical_properties] if self.biophysical_properties is not None else []
        self.biophysical_properties = [v if isinstance(v, BiophysicalProperty) else BiophysicalProperty(**as_dict(v)) for v in self.biophysical_properties]

        if self.evolutionary_conservation is not None and not isinstance(self.evolutionary_conservation, EvolutionaryConservation):
            self.evolutionary_conservation = EvolutionaryConservation(**as_dict(self.evolutionary_conservation))

        if self.conformational_ensemble is not None and not isinstance(self.conformational_ensemble, ConformationalEnsemble):
            self.conformational_ensemble = ConformationalEnsemble(**as_dict(self.conformational_ensemble))

        if not isinstance(self.database_cross_references, list):
            self.database_cross_references = [self.database_cross_references] if self.database_cross_references is not None else []
        self.database_cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.database_cross_references]

        if self.protein_name is not None and not isinstance(self.protein_name, str):
            self.protein_name = str(self.protein_name)

        if self.construct is not None and not isinstance(self.construct, str):
            self.construct = str(self.construct)

        if self.tag is not None and not isinstance(self.tag, str):
            self.tag = str(self.tag)

        if self.mutations is not None and not isinstance(self.mutations, str):
            self.mutations = str(self.mutations)

        if self.expression_system is not None and not isinstance(self.expression_system, str):
            self.expression_system = str(self.expression_system)

        if self.ligand is not None and not isinstance(self.ligand, str):
            self.ligand = str(self.ligand)

        if self.oligomeric_state is not None and not isinstance(self.oligomeric_state, str):
            self.oligomeric_state = str(self.oligomeric_state)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Protein(NamedThing):
    """
    A protein as a biological entity: its sequence, source organism, gene, and the functional and structural
    annotations that hold for it regardless of any one preparation. One Protein record is shared by every Sample that
    contains it, through SampleProteinAssociation. Facts about a particular preparation - buffer, concentration, tags
    left on, the residue range actually present, the mass actually measured - stay on Sample and on the association.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Protein"]
    class_class_curie: ClassVar[str] = "lambda:Protein"
    class_name: ClassVar[str] = "Protein"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Protein

    id: Union[str, ProteinId] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    uniprot_id: Optional[Union[str, URIorCURIE]] = None
    protein_name: Optional[str] = None
    gene_name: Optional[str] = None
    organism: Optional[Union[str, OntologyTermId]] = None
    organism_name: Optional[str] = None
    amino_acid_sequence: Optional[str] = None
    sequence_length: Optional[int] = None
    molecular_weight_theoretical: Optional[Union[dict, "QuantityValue"]] = None
    ec_numbers: Optional[Union[str, list[str]]] = empty_list()
    function_description: Optional[str] = None
    go_terms: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    pdb_entries: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    functional_sites: Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, "FunctionalSite"]], list[Union[dict, "FunctionalSite"]]]] = empty_dict()
    structural_features: Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, "StructuralFeature"]], list[Union[dict, "StructuralFeature"]]]] = empty_dict()
    protein_interactions: Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, "ProteinProteinInteraction"]], list[Union[dict, "ProteinProteinInteraction"]]]] = empty_dict()
    ligand_interactions: Optional[Union[Union[dict, "LigandInteraction"], list[Union[dict, "LigandInteraction"]]]] = empty_list()
    mutation_effects: Optional[Union[dict[Union[str, MutationEffectId], Union[dict, "MutationEffect"]], list[Union[dict, "MutationEffect"]]]] = empty_dict()
    ptm_annotations: Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, "PostTranslationalModification"]], list[Union[dict, "PostTranslationalModification"]]]] = empty_dict()
    biophysical_properties: Optional[Union[Union[dict, "BiophysicalProperty"], list[Union[dict, "BiophysicalProperty"]]]] = empty_list()
    evolutionary_conservation: Optional[Union[dict, "EvolutionaryConservation"]] = None
    conformational_ensemble: Optional[Union[dict, "ConformationalEnsemble"]] = None
    cross_references: Optional[Union[Union[dict, "DatabaseCrossReference"], list[Union[dict, "DatabaseCrossReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProteinId):
            self.id = ProteinId(self.id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.uniprot_id is not None and not isinstance(self.uniprot_id, URIorCURIE):
            self.uniprot_id = URIorCURIE(self.uniprot_id)

        if self.protein_name is not None and not isinstance(self.protein_name, str):
            self.protein_name = str(self.protein_name)

        if self.gene_name is not None and not isinstance(self.gene_name, str):
            self.gene_name = str(self.gene_name)

        if self.organism is not None and not isinstance(self.organism, OntologyTermId):
            self.organism = OntologyTermId(self.organism)

        if self.organism_name is not None and not isinstance(self.organism_name, str):
            self.organism_name = str(self.organism_name)

        if self.amino_acid_sequence is not None and not isinstance(self.amino_acid_sequence, str):
            self.amino_acid_sequence = str(self.amino_acid_sequence)

        if self.sequence_length is not None and not isinstance(self.sequence_length, int):
            self.sequence_length = int(self.sequence_length)

        if self.molecular_weight_theoretical is not None and not isinstance(self.molecular_weight_theoretical, QuantityValue):
            self.molecular_weight_theoretical = QuantityValue(**as_dict(self.molecular_weight_theoretical))

        if not isinstance(self.ec_numbers, list):
            self.ec_numbers = [self.ec_numbers] if self.ec_numbers is not None else []
        self.ec_numbers = [v if isinstance(v, str) else str(v) for v in self.ec_numbers]

        if self.function_description is not None and not isinstance(self.function_description, str):
            self.function_description = str(self.function_description)

        if not isinstance(self.go_terms, list):
            self.go_terms = [self.go_terms] if self.go_terms is not None else []
        self.go_terms = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.go_terms]

        if not isinstance(self.pdb_entries, list):
            self.pdb_entries = [self.pdb_entries] if self.pdb_entries is not None else []
        self.pdb_entries = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.pdb_entries]

        self._normalize_inlined_as_list(slot_name="functional_sites", slot_type=FunctionalSite, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="structural_features", slot_type=StructuralFeature, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="protein_interactions", slot_type=ProteinProteinInteraction, key_name="id", keyed=True)

        if not isinstance(self.ligand_interactions, list):
            self.ligand_interactions = [self.ligand_interactions] if self.ligand_interactions is not None else []
        self.ligand_interactions = [v if isinstance(v, LigandInteraction) else LigandInteraction(**as_dict(v)) for v in self.ligand_interactions]

        self._normalize_inlined_as_list(slot_name="mutation_effects", slot_type=MutationEffect, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="ptm_annotations", slot_type=PostTranslationalModification, key_name="id", keyed=True)

        if not isinstance(self.biophysical_properties, list):
            self.biophysical_properties = [self.biophysical_properties] if self.biophysical_properties is not None else []
        self.biophysical_properties = [v if isinstance(v, BiophysicalProperty) else BiophysicalProperty(**as_dict(v)) for v in self.biophysical_properties]

        if self.evolutionary_conservation is not None and not isinstance(self.evolutionary_conservation, EvolutionaryConservation):
            self.evolutionary_conservation = EvolutionaryConservation(**as_dict(self.evolutionary_conservation))

        if self.conformational_ensemble is not None and not isinstance(self.conformational_ensemble, ConformationalEnsemble):
            self.conformational_ensemble = ConformationalEnsemble(**as_dict(self.conformational_ensemble))

        if not isinstance(self.cross_references, list):
            self.cross_references = [self.cross_references] if self.cross_references is not None else []
        self.cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.cross_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProteinConstruct(NamedThing):
    """
    Detailed information about a protein construct including cloning and sequence design
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ProteinConstruct"]
    class_class_curie: ClassVar[str] = "lambda:ProteinConstruct"
    class_name: ClassVar[str] = "ProteinConstruct"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ProteinConstruct

    id: Union[str, ProteinConstructId] = None
    construct_id: str = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    protein_id: Optional[Union[str, ProteinId]] = None
    uniprot_id: Optional[Union[str, URIorCURIE]] = None
    gene_name: Optional[str] = None
    ncbi_taxid: Optional[str] = None
    sequence_length_aa: Optional[Union[dict, "QuantityValue"]] = None
    construct_description: Optional[str] = None
    gene_synthesis_provider: Optional[str] = None
    codon_optimization_organism: Optional[str] = None
    vector_backbone: Optional[str] = None
    vector_name: Optional[str] = None
    promoter: Optional[str] = None
    tag_nterm: Optional[str] = None
    tag_cterm: Optional[str] = None
    cleavage_site: Optional[str] = None
    signal_peptide: Optional[str] = None
    selectable_marker: Optional[str] = None
    cloning_method: Optional[str] = None
    insert_boundaries: Optional[str] = None
    sequence_file_path: Optional[str] = None
    sequence_verified_by: Optional[str] = None
    verification_notes: Optional[str] = None
    amino_acid_sequence: Optional[str] = None
    mutations: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProteinConstructId):
            self.id = ProteinConstructId(self.id)

        if self._is_empty(self.construct_id):
            self.MissingRequiredField("construct_id")
        if not isinstance(self.construct_id, str):
            self.construct_id = str(self.construct_id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.protein_id is not None and not isinstance(self.protein_id, ProteinId):
            self.protein_id = ProteinId(self.protein_id)

        if self.uniprot_id is not None and not isinstance(self.uniprot_id, URIorCURIE):
            self.uniprot_id = URIorCURIE(self.uniprot_id)

        if self.gene_name is not None and not isinstance(self.gene_name, str):
            self.gene_name = str(self.gene_name)

        if self.ncbi_taxid is not None and not isinstance(self.ncbi_taxid, str):
            self.ncbi_taxid = str(self.ncbi_taxid)

        if self.sequence_length_aa is not None and not isinstance(self.sequence_length_aa, QuantityValue):
            self.sequence_length_aa = QuantityValue(**as_dict(self.sequence_length_aa))

        if self.construct_description is not None and not isinstance(self.construct_description, str):
            self.construct_description = str(self.construct_description)

        if self.gene_synthesis_provider is not None and not isinstance(self.gene_synthesis_provider, str):
            self.gene_synthesis_provider = str(self.gene_synthesis_provider)

        if self.codon_optimization_organism is not None and not isinstance(self.codon_optimization_organism, str):
            self.codon_optimization_organism = str(self.codon_optimization_organism)

        if self.vector_backbone is not None and not isinstance(self.vector_backbone, str):
            self.vector_backbone = str(self.vector_backbone)

        if self.vector_name is not None and not isinstance(self.vector_name, str):
            self.vector_name = str(self.vector_name)

        if self.promoter is not None and not isinstance(self.promoter, str):
            self.promoter = str(self.promoter)

        if self.tag_nterm is not None and not isinstance(self.tag_nterm, str):
            self.tag_nterm = str(self.tag_nterm)

        if self.tag_cterm is not None and not isinstance(self.tag_cterm, str):
            self.tag_cterm = str(self.tag_cterm)

        if self.cleavage_site is not None and not isinstance(self.cleavage_site, str):
            self.cleavage_site = str(self.cleavage_site)

        if self.signal_peptide is not None and not isinstance(self.signal_peptide, str):
            self.signal_peptide = str(self.signal_peptide)

        if self.selectable_marker is not None and not isinstance(self.selectable_marker, str):
            self.selectable_marker = str(self.selectable_marker)

        if self.cloning_method is not None and not isinstance(self.cloning_method, str):
            self.cloning_method = str(self.cloning_method)

        if self.insert_boundaries is not None and not isinstance(self.insert_boundaries, str):
            self.insert_boundaries = str(self.insert_boundaries)

        if self.sequence_file_path is not None and not isinstance(self.sequence_file_path, str):
            self.sequence_file_path = str(self.sequence_file_path)

        if self.sequence_verified_by is not None and not isinstance(self.sequence_verified_by, str):
            self.sequence_verified_by = str(self.sequence_verified_by)

        if self.verification_notes is not None and not isinstance(self.verification_notes, str):
            self.verification_notes = str(self.verification_notes)

        if self.amino_acid_sequence is not None and not isinstance(self.amino_acid_sequence, str):
            self.amino_acid_sequence = str(self.amino_acid_sequence)

        if self.mutations is not None and not isinstance(self.mutations, str):
            self.mutations = str(self.mutations)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class NucleicAcid(NamedThing):
    """
    A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its sequence, type, source and the
    annotations that hold for it regardless of any one preparation. The counterpart of Protein for the other
    biopolymer. One NucleicAcid record is shared by every Sample that contains it, through
    SampleNucleicAcidAssociation. A duplex of two different strands is two records; a self-complementary duplex is one
    record with copy_number 2 on the association. Whether the strand is paired in a given sample, how it was made, and
    which chemical modifications it carries are preparation facts and live on the association.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["NucleicAcid"]
    class_class_curie: ClassVar[str] = "lambda:NucleicAcid"
    class_name: ClassVar[str] = "NucleicAcid"
    class_model_uri: ClassVar[URIRef] = LAMBDA.NucleicAcid

    id: Union[str, NucleicAcidId] = None
    nucleic_acid_type: Union[str, "NucleicAcidTypeEnum"] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    nucleic_acid_name: Optional[str] = None
    rnacentral_id: Optional[Union[str, URIorCURIE]] = None
    sequence_accession: Optional[Union[str, URIorCURIE]] = None
    rfam_families: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    gene_name: Optional[str] = None
    organism: Optional[Union[str, OntologyTermId]] = None
    organism_name: Optional[str] = None
    nucleotide_sequence: Optional[str] = None
    sequence_length: Optional[int] = None
    molecular_weight_theoretical: Optional[Union[dict, "QuantityValue"]] = None
    function_description: Optional[str] = None
    go_terms: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    pdb_entries: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    cross_references: Optional[Union[Union[dict, "DatabaseCrossReference"], list[Union[dict, "DatabaseCrossReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NucleicAcidId):
            self.id = NucleicAcidId(self.id)

        if self._is_empty(self.nucleic_acid_type):
            self.MissingRequiredField("nucleic_acid_type")
        if not isinstance(self.nucleic_acid_type, NucleicAcidTypeEnum):
            self.nucleic_acid_type = NucleicAcidTypeEnum(self.nucleic_acid_type)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.nucleic_acid_name is not None and not isinstance(self.nucleic_acid_name, str):
            self.nucleic_acid_name = str(self.nucleic_acid_name)

        if self.rnacentral_id is not None and not isinstance(self.rnacentral_id, URIorCURIE):
            self.rnacentral_id = URIorCURIE(self.rnacentral_id)

        if self.sequence_accession is not None and not isinstance(self.sequence_accession, URIorCURIE):
            self.sequence_accession = URIorCURIE(self.sequence_accession)

        if not isinstance(self.rfam_families, list):
            self.rfam_families = [self.rfam_families] if self.rfam_families is not None else []
        self.rfam_families = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.rfam_families]

        if self.gene_name is not None and not isinstance(self.gene_name, str):
            self.gene_name = str(self.gene_name)

        if self.organism is not None and not isinstance(self.organism, OntologyTermId):
            self.organism = OntologyTermId(self.organism)

        if self.organism_name is not None and not isinstance(self.organism_name, str):
            self.organism_name = str(self.organism_name)

        if self.nucleotide_sequence is not None and not isinstance(self.nucleotide_sequence, str):
            self.nucleotide_sequence = str(self.nucleotide_sequence)

        if self.sequence_length is not None and not isinstance(self.sequence_length, int):
            self.sequence_length = int(self.sequence_length)

        if self.molecular_weight_theoretical is not None and not isinstance(self.molecular_weight_theoretical, QuantityValue):
            self.molecular_weight_theoretical = QuantityValue(**as_dict(self.molecular_weight_theoretical))

        if self.function_description is not None and not isinstance(self.function_description, str):
            self.function_description = str(self.function_description)

        if not isinstance(self.go_terms, list):
            self.go_terms = [self.go_terms] if self.go_terms is not None else []
        self.go_terms = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.go_terms]

        if not isinstance(self.pdb_entries, list):
            self.pdb_entries = [self.pdb_entries] if self.pdb_entries is not None else []
        self.pdb_entries = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.pdb_entries]

        if not isinstance(self.cross_references, list):
            self.cross_references = [self.cross_references] if self.cross_references is not None else []
        self.cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.cross_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SmallMolecule(NamedThing):
    """
    A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, metal ion, lipid, detergent, sugar or
    crystallization additive, with its structure and identifiers. The counterpart of Protein and NucleicAcid for
    everything in a sample that is not a biopolymer. One SmallMolecule record is shared by every Sample that contains
    it, through SampleComponent. Facts about a particular preparation - how much was added, what it was added for,
    what it is bound to - stay on SampleComponent and SampleComponentInteraction.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SmallMolecule"]
    class_class_curie: ClassVar[str] = "lambda:SmallMolecule"
    class_name: ClassVar[str] = "SmallMolecule"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SmallMolecule

    id: Union[str, SmallMoleculeId] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    small_molecule_name: Optional[str] = None
    chebi_id: Optional[Union[str, URIorCURIE]] = None
    pdb_ligand_id: Optional[Union[str, URIorCURIE]] = None
    chemical_class: Optional[Union[str, "ChemicalClassEnum"]] = None
    molecular_formula: Optional[str] = None
    smiles: Optional[Union[str, SmilesString]] = None
    inchi: Optional[str] = None
    inchikey: Optional[str] = None
    molecular_weight_theoretical: Optional[Union[dict, "QuantityValue"]] = None
    cross_references: Optional[Union[Union[dict, "DatabaseCrossReference"], list[Union[dict, "DatabaseCrossReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SmallMoleculeId):
            self.id = SmallMoleculeId(self.id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.small_molecule_name is not None and not isinstance(self.small_molecule_name, str):
            self.small_molecule_name = str(self.small_molecule_name)

        if self.chebi_id is not None and not isinstance(self.chebi_id, URIorCURIE):
            self.chebi_id = URIorCURIE(self.chebi_id)

        if self.pdb_ligand_id is not None and not isinstance(self.pdb_ligand_id, URIorCURIE):
            self.pdb_ligand_id = URIorCURIE(self.pdb_ligand_id)

        if self.chemical_class is not None and not isinstance(self.chemical_class, ChemicalClassEnum):
            self.chemical_class = ChemicalClassEnum(self.chemical_class)

        if self.molecular_formula is not None and not isinstance(self.molecular_formula, str):
            self.molecular_formula = str(self.molecular_formula)

        if self.smiles is not None and not isinstance(self.smiles, SmilesString):
            self.smiles = SmilesString(self.smiles)

        if self.inchi is not None and not isinstance(self.inchi, str):
            self.inchi = str(self.inchi)

        if self.inchikey is not None and not isinstance(self.inchikey, str):
            self.inchikey = str(self.inchikey)

        if self.molecular_weight_theoretical is not None and not isinstance(self.molecular_weight_theoretical, QuantityValue):
            self.molecular_weight_theoretical = QuantityValue(**as_dict(self.molecular_weight_theoretical))

        if not isinstance(self.cross_references, list):
            self.cross_references = [self.cross_references] if self.cross_references is not None else []
        self.cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.cross_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SampleComponent(NamedThing):
    """
    One constituent of one sample: a protein, a nucleic acid, a small molecule, a virus particle, an organelle, a
    cell, a membrane mimetic. The inventory of what a sample contains, one row per kind of thing in it, so that a
    sample can hold any mixture and each thing in it can be named, given a role, counted and pointed at.
    SampleComponentInteraction rows say which components are expected or observed to act on which. Sample.sample_type
    remains the one-word summary; this table is the detail behind it.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SampleComponent"]
    class_class_curie: ClassVar[str] = "lambda:SampleComponent"
    class_name: ClassVar[str] = "SampleComponent"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SampleComponent

    id: Union[str, SampleComponentId] = None
    sample_id: Union[str, SampleId] = None
    component_type: Union[str, "SampleComponentTypeEnum"] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    protein_id: Optional[Union[str, ProteinId]] = None
    nucleic_acid_id: Optional[Union[str, NucleicAcidId]] = None
    small_molecule_id: Optional[Union[str, SmallMoleculeId]] = None
    ontology_term: Optional[Union[str, OntologyTermId]] = None
    role: Optional[Union[str, "SampleComponentRoleEnum"]] = None
    copy_number: Optional[int] = None
    concentration: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SampleComponentId):
            self.id = SampleComponentId(self.id)

        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self._is_empty(self.component_type):
            self.MissingRequiredField("component_type")
        if not isinstance(self.component_type, SampleComponentTypeEnum):
            self.component_type = SampleComponentTypeEnum(self.component_type)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.protein_id is not None and not isinstance(self.protein_id, ProteinId):
            self.protein_id = ProteinId(self.protein_id)

        if self.nucleic_acid_id is not None and not isinstance(self.nucleic_acid_id, NucleicAcidId):
            self.nucleic_acid_id = NucleicAcidId(self.nucleic_acid_id)

        if self.small_molecule_id is not None and not isinstance(self.small_molecule_id, SmallMoleculeId):
            self.small_molecule_id = SmallMoleculeId(self.small_molecule_id)

        if self.ontology_term is not None and not isinstance(self.ontology_term, OntologyTermId):
            self.ontology_term = OntologyTermId(self.ontology_term)

        if self.role is not None and not isinstance(self.role, SampleComponentRoleEnum):
            self.role = SampleComponentRoleEnum(self.role)

        if self.copy_number is not None and not isinstance(self.copy_number, int):
            self.copy_number = int(self.copy_number)

        if self.concentration is not None and not isinstance(self.concentration, QuantityValue):
            self.concentration = QuantityValue(**as_dict(self.concentration))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SamplePreparation(NamedThing):
    """
    A process that prepares a sample for imaging
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SamplePreparation"]
    class_class_curie: ClassVar[str] = "lambda:SamplePreparation"
    class_name: ClassVar[str] = "SamplePreparation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SamplePreparation

    id: Union[str, SamplePreparationId] = None
    preparation_type: Union[str, "PreparationTypeEnum"] = None
    sample_id: str = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    preparation_date: Optional[str] = None
    operator_id: Optional[str] = None
    protocol_description: Optional[str] = None
    protocol_references: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    expression_system: Optional[Union[str, "ExpressionSystemEnum"]] = None
    host_strain_or_cell_line: Optional[str] = None
    culture_volume_l: Optional[Union[dict, "QuantityValue"]] = None
    medium: Optional[str] = None
    antibiotic_selection: Optional[str] = None
    growth_temperature_c: Optional[Union[dict, "QuantityValue"]] = None
    induction_agent: Optional[str] = None
    inducer_concentration: Optional[str] = None
    induction_temperature_c: Optional[Union[dict, "QuantityValue"]] = None
    induction_time_h: Optional[Union[dict, "QuantityValue"]] = None
    od600_at_induction: Optional[Union[dict, "QuantityValue"]] = None
    harvest_timepoint: Optional[str] = None
    lysis_method: Optional[str] = None
    protease_inhibitors: Optional[str] = None
    purification_steps: Optional[Union[Union[str, "PurificationStepEnum"], list[Union[str, "PurificationStepEnum"]]]] = empty_list()
    affinity_type: Optional[str] = None
    affinity_column: Optional[str] = None
    lysis_buffer: Optional[str] = None
    wash_buffer: Optional[str] = None
    elution_buffer: Optional[str] = None
    tag_removal: Optional[Union[bool, Bool]] = None
    protease: Optional[str] = None
    protease_ratio: Optional[str] = None
    cleavage_time_h: Optional[Union[dict, "QuantityValue"]] = None
    cleavage_temperature_c: Optional[Union[dict, "QuantityValue"]] = None
    second_affinity_reverse: Optional[str] = None
    iex_column: Optional[str] = None
    hic_column: Optional[str] = None
    sec_column: Optional[str] = None
    sec_buffer: Optional[str] = None
    concentration_method: Optional[str] = None
    final_buffer: Optional[str] = None
    final_concentration_mg_per_ml: Optional[Union[dict, "QuantityValue"]] = None
    yield_mg: Optional[Union[dict, "QuantityValue"]] = None
    purity_by_sds_page_percent: Optional[Union[dict, "QuantityValue"]] = None
    aggregation_assessment: Optional[str] = None
    aliquoting: Optional[str] = None
    cryoem_preparation: Optional[Union[dict, "CryoEMPreparation"]] = None
    xray_preparation: Optional[Union[dict, "XRayPreparation"]] = None
    saxs_preparation: Optional[Union[dict, "SAXSPreparation"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SamplePreparationId):
            self.id = SamplePreparationId(self.id)

        if self._is_empty(self.preparation_type):
            self.MissingRequiredField("preparation_type")
        if not isinstance(self.preparation_type, PreparationTypeEnum):
            self.preparation_type = PreparationTypeEnum(self.preparation_type)

        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, str):
            self.sample_id = str(self.sample_id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.preparation_date is not None and not isinstance(self.preparation_date, str):
            self.preparation_date = str(self.preparation_date)

        if self.operator_id is not None and not isinstance(self.operator_id, str):
            self.operator_id = str(self.operator_id)

        if self.protocol_description is not None and not isinstance(self.protocol_description, str):
            self.protocol_description = str(self.protocol_description)

        if not isinstance(self.protocol_references, list):
            self.protocol_references = [self.protocol_references] if self.protocol_references is not None else []
        self.protocol_references = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.protocol_references]

        if self.expression_system is not None and not isinstance(self.expression_system, ExpressionSystemEnum):
            self.expression_system = ExpressionSystemEnum(self.expression_system)

        if self.host_strain_or_cell_line is not None and not isinstance(self.host_strain_or_cell_line, str):
            self.host_strain_or_cell_line = str(self.host_strain_or_cell_line)

        if self.culture_volume_l is not None and not isinstance(self.culture_volume_l, QuantityValue):
            self.culture_volume_l = QuantityValue(**as_dict(self.culture_volume_l))

        if self.medium is not None and not isinstance(self.medium, str):
            self.medium = str(self.medium)

        if self.antibiotic_selection is not None and not isinstance(self.antibiotic_selection, str):
            self.antibiotic_selection = str(self.antibiotic_selection)

        if self.growth_temperature_c is not None and not isinstance(self.growth_temperature_c, QuantityValue):
            self.growth_temperature_c = QuantityValue(**as_dict(self.growth_temperature_c))

        if self.induction_agent is not None and not isinstance(self.induction_agent, str):
            self.induction_agent = str(self.induction_agent)

        if self.inducer_concentration is not None and not isinstance(self.inducer_concentration, str):
            self.inducer_concentration = str(self.inducer_concentration)

        if self.induction_temperature_c is not None and not isinstance(self.induction_temperature_c, QuantityValue):
            self.induction_temperature_c = QuantityValue(**as_dict(self.induction_temperature_c))

        if self.induction_time_h is not None and not isinstance(self.induction_time_h, QuantityValue):
            self.induction_time_h = QuantityValue(**as_dict(self.induction_time_h))

        if self.od600_at_induction is not None and not isinstance(self.od600_at_induction, QuantityValue):
            self.od600_at_induction = QuantityValue(**as_dict(self.od600_at_induction))

        if self.harvest_timepoint is not None and not isinstance(self.harvest_timepoint, str):
            self.harvest_timepoint = str(self.harvest_timepoint)

        if self.lysis_method is not None and not isinstance(self.lysis_method, str):
            self.lysis_method = str(self.lysis_method)

        if self.protease_inhibitors is not None and not isinstance(self.protease_inhibitors, str):
            self.protease_inhibitors = str(self.protease_inhibitors)

        if not isinstance(self.purification_steps, list):
            self.purification_steps = [self.purification_steps] if self.purification_steps is not None else []
        self.purification_steps = [v if isinstance(v, PurificationStepEnum) else PurificationStepEnum(v) for v in self.purification_steps]

        if self.affinity_type is not None and not isinstance(self.affinity_type, str):
            self.affinity_type = str(self.affinity_type)

        if self.affinity_column is not None and not isinstance(self.affinity_column, str):
            self.affinity_column = str(self.affinity_column)

        if self.lysis_buffer is not None and not isinstance(self.lysis_buffer, str):
            self.lysis_buffer = str(self.lysis_buffer)

        if self.wash_buffer is not None and not isinstance(self.wash_buffer, str):
            self.wash_buffer = str(self.wash_buffer)

        if self.elution_buffer is not None and not isinstance(self.elution_buffer, str):
            self.elution_buffer = str(self.elution_buffer)

        if self.tag_removal is not None and not isinstance(self.tag_removal, Bool):
            self.tag_removal = Bool(self.tag_removal)

        if self.protease is not None and not isinstance(self.protease, str):
            self.protease = str(self.protease)

        if self.protease_ratio is not None and not isinstance(self.protease_ratio, str):
            self.protease_ratio = str(self.protease_ratio)

        if self.cleavage_time_h is not None and not isinstance(self.cleavage_time_h, QuantityValue):
            self.cleavage_time_h = QuantityValue(**as_dict(self.cleavage_time_h))

        if self.cleavage_temperature_c is not None and not isinstance(self.cleavage_temperature_c, QuantityValue):
            self.cleavage_temperature_c = QuantityValue(**as_dict(self.cleavage_temperature_c))

        if self.second_affinity_reverse is not None and not isinstance(self.second_affinity_reverse, str):
            self.second_affinity_reverse = str(self.second_affinity_reverse)

        if self.iex_column is not None and not isinstance(self.iex_column, str):
            self.iex_column = str(self.iex_column)

        if self.hic_column is not None and not isinstance(self.hic_column, str):
            self.hic_column = str(self.hic_column)

        if self.sec_column is not None and not isinstance(self.sec_column, str):
            self.sec_column = str(self.sec_column)

        if self.sec_buffer is not None and not isinstance(self.sec_buffer, str):
            self.sec_buffer = str(self.sec_buffer)

        if self.concentration_method is not None and not isinstance(self.concentration_method, str):
            self.concentration_method = str(self.concentration_method)

        if self.final_buffer is not None and not isinstance(self.final_buffer, str):
            self.final_buffer = str(self.final_buffer)

        if self.final_concentration_mg_per_ml is not None and not isinstance(self.final_concentration_mg_per_ml, QuantityValue):
            self.final_concentration_mg_per_ml = QuantityValue(**as_dict(self.final_concentration_mg_per_ml))

        if self.yield_mg is not None and not isinstance(self.yield_mg, QuantityValue):
            self.yield_mg = QuantityValue(**as_dict(self.yield_mg))

        if self.purity_by_sds_page_percent is not None and not isinstance(self.purity_by_sds_page_percent, QuantityValue):
            self.purity_by_sds_page_percent = QuantityValue(**as_dict(self.purity_by_sds_page_percent))

        if self.aggregation_assessment is not None and not isinstance(self.aggregation_assessment, str):
            self.aggregation_assessment = str(self.aggregation_assessment)

        if self.aliquoting is not None and not isinstance(self.aliquoting, str):
            self.aliquoting = str(self.aliquoting)

        if self.cryoem_preparation is not None and not isinstance(self.cryoem_preparation, CryoEMPreparation):
            self.cryoem_preparation = CryoEMPreparation(**as_dict(self.cryoem_preparation))

        if self.xray_preparation is not None and not isinstance(self.xray_preparation, XRayPreparation):
            self.xray_preparation = XRayPreparation(**as_dict(self.xray_preparation))

        if self.saxs_preparation is not None and not isinstance(self.saxs_preparation, SAXSPreparation):
            self.saxs_preparation = SAXSPreparation(**as_dict(self.saxs_preparation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Instrument(NamedThing):
    """
    An instrument used to collect data
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Instrument"]
    class_class_curie: ClassVar[str] = "lambda:Instrument"
    class_name: ClassVar[str] = "Instrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Instrument

    id: Union[str, InstrumentId] = None
    instrument_code: str = None
    instrument_type: Optional[str] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    instrument_registry_id: Optional[str] = None
    instrument_category: Optional[Union[str, "InstrumentCategoryEnum"]] = None
    facility_name: Optional[Union[str, "FacilityEnum"]] = None
    facility_ror: Optional[Union[str, URIorCURIE]] = None
    facility_organization_id: Optional[Union[str, OrganizationId]] = None
    beamline_id: Optional[str] = None
    manufacturer: Optional[str] = None
    model: Optional[str] = None
    installation_date: Optional[str] = None
    current_status: Optional[Union[str, "InstrumentStatusEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, InstrumentId):
            self.id = InstrumentId(self.id)

        if self._is_empty(self.instrument_code):
            self.MissingRequiredField("instrument_code")
        if not isinstance(self.instrument_code, str):
            self.instrument_code = str(self.instrument_code)

        self.instrument_type = str(self.class_name)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.instrument_registry_id is not None and not isinstance(self.instrument_registry_id, str):
            self.instrument_registry_id = str(self.instrument_registry_id)

        if self.instrument_category is not None and not isinstance(self.instrument_category, InstrumentCategoryEnum):
            self.instrument_category = InstrumentCategoryEnum(self.instrument_category)

        if self.facility_name is not None and not isinstance(self.facility_name, FacilityEnum):
            self.facility_name = FacilityEnum(self.facility_name)

        if self.facility_ror is not None and not isinstance(self.facility_ror, URIorCURIE):
            self.facility_ror = URIorCURIE(self.facility_ror)

        if self.facility_organization_id is not None and not isinstance(self.facility_organization_id, OrganizationId):
            self.facility_organization_id = OrganizationId(self.facility_organization_id)

        if self.beamline_id is not None and not isinstance(self.beamline_id, str):
            self.beamline_id = str(self.beamline_id)

        if self.manufacturer is not None and not isinstance(self.manufacturer, str):
            self.manufacturer = str(self.manufacturer)

        if self.model is not None and not isinstance(self.model, str):
            self.model = str(self.model)

        if self.installation_date is not None and not isinstance(self.installation_date, str):
            self.installation_date = str(self.installation_date)

        if self.current_status is not None and not isinstance(self.current_status, InstrumentStatusEnum):
            self.current_status = InstrumentStatusEnum(self.current_status)

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "instrument_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class CryoEMInstrument(Instrument):
    """
    Cryo-EM microscope specifications
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["CryoEMInstrument"]
    class_class_curie: ClassVar[str] = "lambda:CryoEMInstrument"
    class_name: ClassVar[str] = "CryoEMInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.CryoEMInstrument

    id: Union[str, CryoEMInstrumentId] = None
    instrument_code: str = None
    accelerating_voltage: Optional[Union[dict, "QuantityValue"]] = None
    cs_corrector: Optional[Union[bool, Bool]] = None
    phase_plate: Optional[Union[bool, Bool]] = None
    detector_technology: Optional[Union[str, "DetectorTechnologyEnum"]] = None
    detector_manufacturer: Optional[str] = None
    detector_model: Optional[str] = None
    detector_mode: Optional[Union[str, "DetectorModeEnum"]] = None
    detector_position: Optional[str] = None
    detector_dimensions: Optional[str] = None
    pixel_size_physical_um: Optional[Union[dict, "QuantityValue"]] = None
    autoloader_capacity: Optional[Union[dict, "QuantityValue"]] = None
    cs: Optional[Union[dict, "QuantityValue"]] = None
    c2_aperture: Optional[Union[dict, "QuantityValue"]] = None
    objective_aperture: Optional[Union[dict, "QuantityValue"]] = None
    phase_plate_type: Optional[str] = None
    energy_filter_present: Optional[Union[bool, Bool]] = None
    energy_filter_make: Optional[str] = None
    energy_filter_model: Optional[str] = None
    energy_filter_slit_width: Optional[Union[dict, "QuantityValue"]] = None
    pixel_size_physical: Optional[Union[dict, "QuantityValue"]] = None
    microscope_software: Optional[str] = None
    microscope_software_version: Optional[str] = None
    spotsize: Optional[Union[dict, "QuantityValue"]] = None
    gunlens: Optional[Union[dict, "QuantityValue"]] = None
    imaging_mode: Optional[Union[str, "ImagingModeEnum"]] = None
    tem_beam_diameter: Optional[Union[dict, "QuantityValue"]] = None
    electron_source: Optional[str] = None
    illumination_mode: Optional[str] = None
    specimen_holder_model: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, CryoEMInstrumentId):
            self.id = CryoEMInstrumentId(self.id)

        if self.accelerating_voltage is not None and not isinstance(self.accelerating_voltage, QuantityValue):
            self.accelerating_voltage = QuantityValue(**as_dict(self.accelerating_voltage))

        if self.cs_corrector is not None and not isinstance(self.cs_corrector, Bool):
            self.cs_corrector = Bool(self.cs_corrector)

        if self.phase_plate is not None and not isinstance(self.phase_plate, Bool):
            self.phase_plate = Bool(self.phase_plate)

        if self.detector_technology is not None and not isinstance(self.detector_technology, DetectorTechnologyEnum):
            self.detector_technology = DetectorTechnologyEnum(self.detector_technology)

        if self.detector_manufacturer is not None and not isinstance(self.detector_manufacturer, str):
            self.detector_manufacturer = str(self.detector_manufacturer)

        if self.detector_model is not None and not isinstance(self.detector_model, str):
            self.detector_model = str(self.detector_model)

        if self.detector_mode is not None and not isinstance(self.detector_mode, DetectorModeEnum):
            self.detector_mode = DetectorModeEnum(self.detector_mode)

        if self.detector_position is not None and not isinstance(self.detector_position, str):
            self.detector_position = str(self.detector_position)

        if self.detector_dimensions is not None and not isinstance(self.detector_dimensions, str):
            self.detector_dimensions = str(self.detector_dimensions)

        if self.pixel_size_physical_um is not None and not isinstance(self.pixel_size_physical_um, QuantityValue):
            self.pixel_size_physical_um = QuantityValue(**as_dict(self.pixel_size_physical_um))

        if self.autoloader_capacity is not None and not isinstance(self.autoloader_capacity, QuantityValue):
            self.autoloader_capacity = QuantityValue(**as_dict(self.autoloader_capacity))

        if self.cs is not None and not isinstance(self.cs, QuantityValue):
            self.cs = QuantityValue(**as_dict(self.cs))

        if self.c2_aperture is not None and not isinstance(self.c2_aperture, QuantityValue):
            self.c2_aperture = QuantityValue(**as_dict(self.c2_aperture))

        if self.objective_aperture is not None and not isinstance(self.objective_aperture, QuantityValue):
            self.objective_aperture = QuantityValue(**as_dict(self.objective_aperture))

        if self.phase_plate_type is not None and not isinstance(self.phase_plate_type, str):
            self.phase_plate_type = str(self.phase_plate_type)

        if self.energy_filter_present is not None and not isinstance(self.energy_filter_present, Bool):
            self.energy_filter_present = Bool(self.energy_filter_present)

        if self.energy_filter_make is not None and not isinstance(self.energy_filter_make, str):
            self.energy_filter_make = str(self.energy_filter_make)

        if self.energy_filter_model is not None and not isinstance(self.energy_filter_model, str):
            self.energy_filter_model = str(self.energy_filter_model)

        if self.energy_filter_slit_width is not None and not isinstance(self.energy_filter_slit_width, QuantityValue):
            self.energy_filter_slit_width = QuantityValue(**as_dict(self.energy_filter_slit_width))

        if self.pixel_size_physical is not None and not isinstance(self.pixel_size_physical, QuantityValue):
            self.pixel_size_physical = QuantityValue(**as_dict(self.pixel_size_physical))

        if self.microscope_software is not None and not isinstance(self.microscope_software, str):
            self.microscope_software = str(self.microscope_software)

        if self.microscope_software_version is not None and not isinstance(self.microscope_software_version, str):
            self.microscope_software_version = str(self.microscope_software_version)

        if self.spotsize is not None and not isinstance(self.spotsize, QuantityValue):
            self.spotsize = QuantityValue(**as_dict(self.spotsize))

        if self.gunlens is not None and not isinstance(self.gunlens, QuantityValue):
            self.gunlens = QuantityValue(**as_dict(self.gunlens))

        if self.imaging_mode is not None and not isinstance(self.imaging_mode, ImagingModeEnum):
            self.imaging_mode = ImagingModeEnum(self.imaging_mode)

        if self.tem_beam_diameter is not None and not isinstance(self.tem_beam_diameter, QuantityValue):
            self.tem_beam_diameter = QuantityValue(**as_dict(self.tem_beam_diameter))

        if self.electron_source is not None and not isinstance(self.electron_source, str):
            self.electron_source = str(self.electron_source)

        if self.illumination_mode is not None and not isinstance(self.illumination_mode, str):
            self.illumination_mode = str(self.illumination_mode)

        if self.specimen_holder_model is not None and not isinstance(self.specimen_holder_model, str):
            self.specimen_holder_model = str(self.specimen_holder_model)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class XRayInstrument(Instrument):
    """
    X-ray diffractometer or synchrotron beamline specifications
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["XRayInstrument"]
    class_class_curie: ClassVar[str] = "lambda:XRayInstrument"
    class_name: ClassVar[str] = "XRayInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.XRayInstrument

    id: Union[str, XRayInstrumentId] = None
    instrument_code: str = None
    source_type: Optional[Union[str, "XRaySourceTypeEnum"]] = None
    detector_technology: Optional[Union[str, "DetectorTechnologyEnum"]] = None
    detector_manufacturer: Optional[str] = None
    detector_model: Optional[str] = None
    energy_min: Optional[Union[dict, "QuantityValue"]] = None
    energy_max: Optional[Union[dict, "QuantityValue"]] = None
    beam_size_min: Optional[Union[dict, "QuantityValue"]] = None
    beam_size_max: Optional[Union[dict, "QuantityValue"]] = None
    flux_density: Optional[Union[dict, "QuantityValue"]] = None
    monochromator_type: Optional[str] = None
    goniometer_type: Optional[str] = None
    crystal_cooling_capability: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, XRayInstrumentId):
            self.id = XRayInstrumentId(self.id)

        if self.source_type is not None and not isinstance(self.source_type, XRaySourceTypeEnum):
            self.source_type = XRaySourceTypeEnum(self.source_type)

        if self.detector_technology is not None and not isinstance(self.detector_technology, DetectorTechnologyEnum):
            self.detector_technology = DetectorTechnologyEnum(self.detector_technology)

        if self.detector_manufacturer is not None and not isinstance(self.detector_manufacturer, str):
            self.detector_manufacturer = str(self.detector_manufacturer)

        if self.detector_model is not None and not isinstance(self.detector_model, str):
            self.detector_model = str(self.detector_model)

        if self.energy_min is not None and not isinstance(self.energy_min, QuantityValue):
            self.energy_min = QuantityValue(**as_dict(self.energy_min))

        if self.energy_max is not None and not isinstance(self.energy_max, QuantityValue):
            self.energy_max = QuantityValue(**as_dict(self.energy_max))

        if self.beam_size_min is not None and not isinstance(self.beam_size_min, QuantityValue):
            self.beam_size_min = QuantityValue(**as_dict(self.beam_size_min))

        if self.beam_size_max is not None and not isinstance(self.beam_size_max, QuantityValue):
            self.beam_size_max = QuantityValue(**as_dict(self.beam_size_max))

        if self.flux_density is not None and not isinstance(self.flux_density, QuantityValue):
            self.flux_density = QuantityValue(**as_dict(self.flux_density))

        if self.monochromator_type is not None and not isinstance(self.monochromator_type, str):
            self.monochromator_type = str(self.monochromator_type)

        if self.goniometer_type is not None and not isinstance(self.goniometer_type, str):
            self.goniometer_type = str(self.goniometer_type)

        if self.crystal_cooling_capability is not None and not isinstance(self.crystal_cooling_capability, Bool):
            self.crystal_cooling_capability = Bool(self.crystal_cooling_capability)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class SANSDetector(AttributeGroup):
    """
    Description of a detector used in a SANS instrument
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SANSDetector"]
    class_class_curie: ClassVar[str] = "lambda:SANSDetector"
    class_name: ClassVar[str] = "SANSDetector"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SANSDetector

    detector_name: Optional[str] = None
    detector_type: Optional[str] = None
    detector_description: Optional[str] = None
    pixel_size_x: Optional[Union[dict, "QuantityValue"]] = None
    pixel_size_y: Optional[Union[dict, "QuantityValue"]] = None
    sample_detector_distance: Optional[Union[dict, "QuantityValue"]] = None
    rotation_angle: Optional[Union[dict, "QuantityValue"]] = None
    beam_trap_type: Optional[str] = None
    beam_trap_position_x: Optional[Union[dict, "QuantityValue"]] = None
    beam_trap_position_y: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.detector_name is not None and not isinstance(self.detector_name, str):
            self.detector_name = str(self.detector_name)

        if self.detector_type is not None and not isinstance(self.detector_type, str):
            self.detector_type = str(self.detector_type)

        if self.detector_description is not None and not isinstance(self.detector_description, str):
            self.detector_description = str(self.detector_description)

        if self.pixel_size_x is not None and not isinstance(self.pixel_size_x, QuantityValue):
            self.pixel_size_x = QuantityValue(**as_dict(self.pixel_size_x))

        if self.pixel_size_y is not None and not isinstance(self.pixel_size_y, QuantityValue):
            self.pixel_size_y = QuantityValue(**as_dict(self.pixel_size_y))

        if self.sample_detector_distance is not None and not isinstance(self.sample_detector_distance, QuantityValue):
            self.sample_detector_distance = QuantityValue(**as_dict(self.sample_detector_distance))

        if self.rotation_angle is not None and not isinstance(self.rotation_angle, QuantityValue):
            self.rotation_angle = QuantityValue(**as_dict(self.rotation_angle))

        if self.beam_trap_type is not None and not isinstance(self.beam_trap_type, str):
            self.beam_trap_type = str(self.beam_trap_type)

        if self.beam_trap_position_x is not None and not isinstance(self.beam_trap_position_x, QuantityValue):
            self.beam_trap_position_x = QuantityValue(**as_dict(self.beam_trap_position_x))

        if self.beam_trap_position_y is not None and not isinstance(self.beam_trap_position_y, QuantityValue):
            self.beam_trap_position_y = QuantityValue(**as_dict(self.beam_trap_position_y))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SANSSource(AttributeGroup):
    """
    Beam source parameters for a SANS instrument
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SANSSource"]
    class_class_curie: ClassVar[str] = "lambda:SANSSource"
    class_name: ClassVar[str] = "SANSSource"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SANSSource

    source_type: Optional[str] = None
    source_description: Optional[str] = None
    wavelength: Optional[Union[dict, "QuantityValue"]] = None
    wavelength_spread: Optional[Union[dict, "QuantityValue"]] = None
    wavelength_selection_method: Optional[str] = None
    energy: Optional[Union[dict, "QuantityValue"]] = None
    flux: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.source_type is not None and not isinstance(self.source_type, str):
            self.source_type = str(self.source_type)

        if self.source_description is not None and not isinstance(self.source_description, str):
            self.source_description = str(self.source_description)

        if self.wavelength is not None and not isinstance(self.wavelength, QuantityValue):
            self.wavelength = QuantityValue(**as_dict(self.wavelength))

        if self.wavelength_spread is not None and not isinstance(self.wavelength_spread, QuantityValue):
            self.wavelength_spread = QuantityValue(**as_dict(self.wavelength_spread))

        if self.wavelength_selection_method is not None and not isinstance(self.wavelength_selection_method, str):
            self.wavelength_selection_method = str(self.wavelength_selection_method)

        if self.energy is not None and not isinstance(self.energy, QuantityValue):
            self.energy = QuantityValue(**as_dict(self.energy))

        if self.flux is not None and not isinstance(self.flux, QuantityValue):
            self.flux = QuantityValue(**as_dict(self.flux))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SANSConfiguration(AttributeGroup):
    """
    Experimental configuration for a SANS instrument
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SANSConfiguration"]
    class_class_curie: ClassVar[str] = "lambda:SANSConfiguration"
    class_name: ClassVar[str] = "SANSConfiguration"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SANSConfiguration

    q_min: Optional[Union[dict, "QuantityValue"]] = None
    q_max: Optional[Union[dict, "QuantityValue"]] = None
    number_of_guides: Optional[int] = None
    attenuator: Optional[str] = None
    source_aperature_diameter: Optional[Union[dict, "QuantityValue"]] = None
    sample_aperature_diameter: Optional[Union[dict, "QuantityValue"]] = None
    siwindow_to_main_distance: Optional[Union[dict, "QuantityValue"]] = None
    sample_ap_to_si_distance: Optional[Union[dict, "QuantityValue"]] = None
    sample_ap_to_main_distance: Optional[Union[dict, "QuantityValue"]] = None
    sample_ap_to_sample_distance: Optional[Union[dict, "QuantityValue"]] = None
    source_ap_to_siwindow_distance: Optional[Union[dict, "QuantityValue"]] = None
    source_ap_to_sample_ap_distance: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.q_min is not None and not isinstance(self.q_min, QuantityValue):
            self.q_min = QuantityValue(**as_dict(self.q_min))

        if self.q_max is not None and not isinstance(self.q_max, QuantityValue):
            self.q_max = QuantityValue(**as_dict(self.q_max))

        if self.number_of_guides is not None and not isinstance(self.number_of_guides, int):
            self.number_of_guides = int(self.number_of_guides)

        if self.attenuator is not None and not isinstance(self.attenuator, str):
            self.attenuator = str(self.attenuator)

        if self.source_aperature_diameter is not None and not isinstance(self.source_aperature_diameter, QuantityValue):
            self.source_aperature_diameter = QuantityValue(**as_dict(self.source_aperature_diameter))

        if self.sample_aperature_diameter is not None and not isinstance(self.sample_aperature_diameter, QuantityValue):
            self.sample_aperature_diameter = QuantityValue(**as_dict(self.sample_aperature_diameter))

        if self.siwindow_to_main_distance is not None and not isinstance(self.siwindow_to_main_distance, QuantityValue):
            self.siwindow_to_main_distance = QuantityValue(**as_dict(self.siwindow_to_main_distance))

        if self.sample_ap_to_si_distance is not None and not isinstance(self.sample_ap_to_si_distance, QuantityValue):
            self.sample_ap_to_si_distance = QuantityValue(**as_dict(self.sample_ap_to_si_distance))

        if self.sample_ap_to_main_distance is not None and not isinstance(self.sample_ap_to_main_distance, QuantityValue):
            self.sample_ap_to_main_distance = QuantityValue(**as_dict(self.sample_ap_to_main_distance))

        if self.sample_ap_to_sample_distance is not None and not isinstance(self.sample_ap_to_sample_distance, QuantityValue):
            self.sample_ap_to_sample_distance = QuantityValue(**as_dict(self.sample_ap_to_sample_distance))

        if self.source_ap_to_siwindow_distance is not None and not isinstance(self.source_ap_to_siwindow_distance, QuantityValue):
            self.source_ap_to_siwindow_distance = QuantityValue(**as_dict(self.source_ap_to_siwindow_distance))

        if self.source_ap_to_sample_ap_distance is not None and not isinstance(self.source_ap_to_sample_ap_distance, QuantityValue):
            self.source_ap_to_sample_ap_distance = QuantityValue(**as_dict(self.source_ap_to_sample_ap_distance))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SANSInstrument(Instrument):
    """
    Small-angle neutron scattering (SANS) instrument specifications
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SANSInstrument"]
    class_class_curie: ClassVar[str] = "lambda:SANSInstrument"
    class_name: ClassVar[str] = "SANSInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SANSInstrument

    id: Union[str, SANSInstrumentId] = None
    instrument_code: str = None
    technique: Optional[Union[str, "TechniqueEnum"]] = 'sans'
    q_range_min: Optional[Union[dict, "QuantityValue"]] = None
    q_range_max: Optional[Union[dict, "QuantityValue"]] = None
    detectors: Optional[Union[Union[dict, SANSDetector], list[Union[dict, SANSDetector]]]] = empty_list()
    source: Optional[Union[dict, SANSSource]] = None
    configuration: Optional[Union[dict, SANSConfiguration]] = None
    environment: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SANSInstrumentId):
            self.id = SANSInstrumentId(self.id)

        if self.technique is not None and not isinstance(self.technique, TechniqueEnum):
            self.technique = getattr(TechniqueEnum, self.technique)

        if self.q_range_min is not None and not isinstance(self.q_range_min, QuantityValue):
            self.q_range_min = QuantityValue(**as_dict(self.q_range_min))

        if self.q_range_max is not None and not isinstance(self.q_range_max, QuantityValue):
            self.q_range_max = QuantityValue(**as_dict(self.q_range_max))

        if not isinstance(self.detectors, list):
            self.detectors = [self.detectors] if self.detectors is not None else []
        self.detectors = [v if isinstance(v, SANSDetector) else SANSDetector(**as_dict(v)) for v in self.detectors]

        if self.source is not None and not isinstance(self.source, SANSSource):
            self.source = SANSSource(**as_dict(self.source))

        if self.configuration is not None and not isinstance(self.configuration, SANSConfiguration):
            self.configuration = SANSConfiguration(**as_dict(self.configuration))

        if self.environment is not None and not isinstance(self.environment, str):
            self.environment = str(self.environment)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class NMRInstrument(Instrument):
    """
    An NMR spectrometer
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["NMRInstrument"]
    class_class_curie: ClassVar[str] = "lambda:NMRInstrument"
    class_name: ClassVar[str] = "NMRInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.NMRInstrument

    id: Union[str, NMRInstrumentId] = None
    instrument_code: str = None
    field_strength: Optional[Union[dict, "QuantityValue"]] = None
    spectrometer_type: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, NMRInstrumentId):
            self.id = NMRInstrumentId(self.id)

        if self.field_strength is not None and not isinstance(self.field_strength, QuantityValue):
            self.field_strength = QuantityValue(**as_dict(self.field_strength))

        if self.spectrometer_type is not None and not isinstance(self.spectrometer_type, str):
            self.spectrometer_type = str(self.spectrometer_type)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class SAXSInstrument(Instrument):
    """
    SAXS/WAXS instrument specifications
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SAXSInstrument"]
    class_class_curie: ClassVar[str] = "lambda:SAXSInstrument"
    class_name: ClassVar[str] = "SAXSInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SAXSInstrument

    id: Union[str, SAXSInstrumentId] = None
    instrument_code: str = None
    q_range_min: Optional[Union[dict, "QuantityValue"]] = None
    q_range_max: Optional[Union[dict, "QuantityValue"]] = None
    detector_distance_min: Optional[Union[dict, "QuantityValue"]] = None
    detector_distance_max: Optional[Union[dict, "QuantityValue"]] = None
    sample_changer_capacity: Optional[Union[dict, "QuantityValue"]] = None
    temperature_control_range: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SAXSInstrumentId):
            self.id = SAXSInstrumentId(self.id)

        if self.q_range_min is not None and not isinstance(self.q_range_min, QuantityValue):
            self.q_range_min = QuantityValue(**as_dict(self.q_range_min))

        if self.q_range_max is not None and not isinstance(self.q_range_max, QuantityValue):
            self.q_range_max = QuantityValue(**as_dict(self.q_range_max))

        if self.detector_distance_min is not None and not isinstance(self.detector_distance_min, QuantityValue):
            self.detector_distance_min = QuantityValue(**as_dict(self.detector_distance_min))

        if self.detector_distance_max is not None and not isinstance(self.detector_distance_max, QuantityValue):
            self.detector_distance_max = QuantityValue(**as_dict(self.detector_distance_max))

        if self.sample_changer_capacity is not None and not isinstance(self.sample_changer_capacity, QuantityValue):
            self.sample_changer_capacity = QuantityValue(**as_dict(self.sample_changer_capacity))

        if self.temperature_control_range is not None and not isinstance(self.temperature_control_range, str):
            self.temperature_control_range = str(self.temperature_control_range)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class BeamlineInstrument(Instrument):
    """
    Multi-technique synchrotron beamline that supports multiple experimental methods
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["BeamlineInstrument"]
    class_class_curie: ClassVar[str] = "lambda:BeamlineInstrument"
    class_name: ClassVar[str] = "BeamlineInstrument"
    class_model_uri: ClassVar[URIRef] = LAMBDA.BeamlineInstrument

    id: Union[str, BeamlineInstrumentId] = None
    instrument_code: str = None
    techniques_supported: Union[Union[str, "TechniqueEnum"], list[Union[str, "TechniqueEnum"]]] = None
    source_type: Optional[Union[str, "XRaySourceTypeEnum"]] = None
    energy_min: Optional[Union[dict, "QuantityValue"]] = None
    energy_max: Optional[Union[dict, "QuantityValue"]] = None
    q_range_min: Optional[Union[dict, "QuantityValue"]] = None
    q_range_max: Optional[Union[dict, "QuantityValue"]] = None
    sample_changer_capacity: Optional[Union[dict, "QuantityValue"]] = None
    mail_in_service: Optional[Union[bool, Bool]] = None
    website: Optional[Union[str, URI]] = None
    lims_system: Optional[Union[str, "LIMSSystemEnum"]] = None
    daq_system: Optional[Union[str, "DataAcquisitionSystemEnum"]] = None
    control_system: Optional[Union[str, "ControlSystemEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, BeamlineInstrumentId):
            self.id = BeamlineInstrumentId(self.id)

        if self._is_empty(self.techniques_supported):
            self.MissingRequiredField("techniques_supported")
        if not isinstance(self.techniques_supported, list):
            self.techniques_supported = [self.techniques_supported] if self.techniques_supported is not None else []
        self.techniques_supported = [v if isinstance(v, TechniqueEnum) else TechniqueEnum(v) for v in self.techniques_supported]

        if self.source_type is not None and not isinstance(self.source_type, XRaySourceTypeEnum):
            self.source_type = XRaySourceTypeEnum(self.source_type)

        if self.energy_min is not None and not isinstance(self.energy_min, QuantityValue):
            self.energy_min = QuantityValue(**as_dict(self.energy_min))

        if self.energy_max is not None and not isinstance(self.energy_max, QuantityValue):
            self.energy_max = QuantityValue(**as_dict(self.energy_max))

        if self.q_range_min is not None and not isinstance(self.q_range_min, QuantityValue):
            self.q_range_min = QuantityValue(**as_dict(self.q_range_min))

        if self.q_range_max is not None and not isinstance(self.q_range_max, QuantityValue):
            self.q_range_max = QuantityValue(**as_dict(self.q_range_max))

        if self.sample_changer_capacity is not None and not isinstance(self.sample_changer_capacity, QuantityValue):
            self.sample_changer_capacity = QuantityValue(**as_dict(self.sample_changer_capacity))

        if self.mail_in_service is not None and not isinstance(self.mail_in_service, Bool):
            self.mail_in_service = Bool(self.mail_in_service)

        if self.website is not None and not isinstance(self.website, URI):
            self.website = URI(self.website)

        if self.lims_system is not None and not isinstance(self.lims_system, LIMSSystemEnum):
            self.lims_system = LIMSSystemEnum(self.lims_system)

        if self.daq_system is not None and not isinstance(self.daq_system, DataAcquisitionSystemEnum):
            self.daq_system = DataAcquisitionSystemEnum(self.daq_system)

        if self.control_system is not None and not isinstance(self.control_system, ControlSystemEnum):
            self.control_system = ControlSystemEnum(self.control_system)

        super().__post_init__(**kwargs)
        self.instrument_type = str(self.class_name)


@dataclass(repr=False)
class ExperimentRun(NamedThing):
    """
    An experimental data collection session
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ExperimentRun"]
    class_class_curie: ClassVar[str] = "lambda:ExperimentRun"
    class_name: ClassVar[str] = "ExperimentRun"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ExperimentRun

    id: Union[str, ExperimentRunId] = None
    experiment_code: str = None
    technique: Union[str, "TechniqueEnum"] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    experiment_date: Optional[str] = None
    operator_id: Optional[str] = None
    experimental_method: Optional[Union[str, "ExperimentalMethodEnum"]] = None
    experimental_conditions: Optional[Union[dict, "ExperimentalConditions"]] = None
    data_collection_strategy: Optional[Union[dict, "DataCollectionStrategy"]] = None
    quality_metrics: Optional[Union[dict, "QualityMetrics"]] = None
    raw_data_location: Optional[str] = None
    processing_status: Optional[Union[str, "ProcessingStatusEnum"]] = None
    daq_system: Optional[Union[str, "DataAcquisitionSystemEnum"]] = None
    accelerating_voltage: Optional[Union[dict, "QuantityValue"]] = None
    cs: Optional[Union[dict, "QuantityValue"]] = None
    magnification: Optional[Union[dict, "QuantityValue"]] = None
    nominal_pixel_size: Optional[Union[dict, "QuantityValue"]] = None
    calibrated_pixel_size: Optional[Union[dict, "QuantityValue"]] = None
    camera_binning: Optional[Union[dict, "QuantityValue"]] = None
    exposure_time_per_frame: Optional[Union[dict, "QuantityValue"]] = None
    frames_per_movie: Optional[Union[dict, "QuantityValue"]] = None
    total_exposure_time: Optional[Union[dict, "QuantityValue"]] = None
    total_dose: Optional[Union[dict, "QuantityValue"]] = None
    dose_rate: Optional[Union[dict, "QuantityValue"]] = None
    spot_size: Optional[Union[dict, "QuantityValue"]] = None
    c2_aperture: Optional[Union[dict, "QuantityValue"]] = None
    beam_diameter: Optional[Union[dict, "QuantityValue"]] = None
    energy_filter_slit_width: Optional[Union[dict, "QuantityValue"]] = None
    phase_plate_used: Optional[Union[bool, Bool]] = None
    defocus_target: Optional[Union[dict, "QuantityValue"]] = None
    defocus_range_min: Optional[Union[dict, "QuantityValue"]] = None
    defocus_range_max: Optional[Union[dict, "QuantityValue"]] = None
    defocus_range_increment: Optional[Union[dict, "QuantityValue"]] = None
    astigmatism_target: Optional[Union[dict, "QuantityValue"]] = None
    coma: Optional[Union[dict, "QuantityValue"]] = None
    stage_tilt: Optional[Union[dict, "QuantityValue"]] = None
    tilting_scheme: Optional[Union[str, "TiltingSchemeEnum"]] = None
    tilt_angle_min: Optional[Union[dict, "QuantityValue"]] = None
    tilt_angle_max: Optional[Union[dict, "QuantityValue"]] = None
    tilt_angle_increment: Optional[Union[dict, "QuantityValue"]] = None
    tilt_axis_angle: Optional[Union[dict, "QuantityValue"]] = None
    number_of_tilt_images: Optional[Union[dict, "QuantityValue"]] = None
    dose_per_tilt: Optional[Union[dict, "QuantityValue"]] = None
    dual_tilt_axis_rotation: Optional[Union[dict, "QuantityValue"]] = None
    fiducial_size: Optional[Union[dict, "QuantityValue"]] = None
    rotation_rate: Optional[Union[dict, "QuantityValue"]] = None
    camera_length: Optional[Union[dict, "QuantityValue"]] = None
    frames_per_second: Optional[Union[dict, "QuantityValue"]] = None
    autoloader_slot: Optional[str] = None
    shots_per_hole: Optional[Union[dict, "QuantityValue"]] = None
    holes_per_group: Optional[Union[dict, "QuantityValue"]] = None
    acquisition_software: Optional[str] = None
    acquisition_software_version: Optional[str] = None
    detector: Optional[str] = None
    wavelength: Optional[Union[dict, "QuantityValue"]] = None
    energy: Optional[Union[dict, "QuantityValue"]] = None
    oscillation_angle: Optional[Union[dict, "QuantityValue"]] = None
    start_angle: Optional[Union[dict, "QuantityValue"]] = None
    sweep_start: Optional[Union[dict, "QuantityValue"]] = None
    sweep_end: Optional[Union[dict, "QuantityValue"]] = None
    number_of_images: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_x: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_y: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_pixels: Optional[Union[dict, "BeamCenterPixels"]] = None
    detector_distance: Optional[Union[dict, "QuantityValue"]] = None
    pixel_size_x: Optional[Union[dict, "QuantityValue"]] = None
    pixel_size_y: Optional[Union[dict, "QuantityValue"]] = None
    total_rotation: Optional[Union[dict, "QuantityValue"]] = None
    transmission: Optional[Union[dict, "QuantityValue"]] = None
    flux: Optional[Union[dict, "QuantityValue"]] = None
    flux_end: Optional[Union[dict, "QuantityValue"]] = None
    slit_gap_horizontal: Optional[Union[dict, "QuantityValue"]] = None
    slit_gap_vertical: Optional[Union[dict, "QuantityValue"]] = None
    undulator_gap: Optional[Union[dict, "QuantityValue"]] = None
    synchrotron_mode: Optional[str] = None
    exposure_time: Optional[Union[dict, "QuantityValue"]] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    resolution: Optional[Union[dict, "QuantityValue"]] = None
    resolution_at_corner: Optional[Union[dict, "QuantityValue"]] = None
    ispyb_data_collection_id: Optional[Union[dict, "QuantityValue"]] = None
    ispyb_session_id: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ExperimentRunId):
            self.id = ExperimentRunId(self.id)

        if self._is_empty(self.experiment_code):
            self.MissingRequiredField("experiment_code")
        if not isinstance(self.experiment_code, str):
            self.experiment_code = str(self.experiment_code)

        if self._is_empty(self.technique):
            self.MissingRequiredField("technique")
        if not isinstance(self.technique, TechniqueEnum):
            self.technique = TechniqueEnum(self.technique)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.experiment_date is not None and not isinstance(self.experiment_date, str):
            self.experiment_date = str(self.experiment_date)

        if self.operator_id is not None and not isinstance(self.operator_id, str):
            self.operator_id = str(self.operator_id)

        if self.experimental_method is not None and not isinstance(self.experimental_method, ExperimentalMethodEnum):
            self.experimental_method = ExperimentalMethodEnum(self.experimental_method)

        if self.experimental_conditions is not None and not isinstance(self.experimental_conditions, ExperimentalConditions):
            self.experimental_conditions = ExperimentalConditions(**as_dict(self.experimental_conditions))

        if self.data_collection_strategy is not None and not isinstance(self.data_collection_strategy, DataCollectionStrategy):
            self.data_collection_strategy = DataCollectionStrategy(**as_dict(self.data_collection_strategy))

        if self.quality_metrics is not None and not isinstance(self.quality_metrics, QualityMetrics):
            self.quality_metrics = QualityMetrics(**as_dict(self.quality_metrics))

        if self.raw_data_location is not None and not isinstance(self.raw_data_location, str):
            self.raw_data_location = str(self.raw_data_location)

        if self.processing_status is not None and not isinstance(self.processing_status, ProcessingStatusEnum):
            self.processing_status = ProcessingStatusEnum(self.processing_status)

        if self.daq_system is not None and not isinstance(self.daq_system, DataAcquisitionSystemEnum):
            self.daq_system = DataAcquisitionSystemEnum(self.daq_system)

        if self.accelerating_voltage is not None and not isinstance(self.accelerating_voltage, QuantityValue):
            self.accelerating_voltage = QuantityValue(**as_dict(self.accelerating_voltage))

        if self.cs is not None and not isinstance(self.cs, QuantityValue):
            self.cs = QuantityValue(**as_dict(self.cs))

        if self.magnification is not None and not isinstance(self.magnification, QuantityValue):
            self.magnification = QuantityValue(**as_dict(self.magnification))

        if self.nominal_pixel_size is not None and not isinstance(self.nominal_pixel_size, QuantityValue):
            self.nominal_pixel_size = QuantityValue(**as_dict(self.nominal_pixel_size))

        if self.calibrated_pixel_size is not None and not isinstance(self.calibrated_pixel_size, QuantityValue):
            self.calibrated_pixel_size = QuantityValue(**as_dict(self.calibrated_pixel_size))

        if self.camera_binning is not None and not isinstance(self.camera_binning, QuantityValue):
            self.camera_binning = QuantityValue(**as_dict(self.camera_binning))

        if self.exposure_time_per_frame is not None and not isinstance(self.exposure_time_per_frame, QuantityValue):
            self.exposure_time_per_frame = QuantityValue(**as_dict(self.exposure_time_per_frame))

        if self.frames_per_movie is not None and not isinstance(self.frames_per_movie, QuantityValue):
            self.frames_per_movie = QuantityValue(**as_dict(self.frames_per_movie))

        if self.total_exposure_time is not None and not isinstance(self.total_exposure_time, QuantityValue):
            self.total_exposure_time = QuantityValue(**as_dict(self.total_exposure_time))

        if self.total_dose is not None and not isinstance(self.total_dose, QuantityValue):
            self.total_dose = QuantityValue(**as_dict(self.total_dose))

        if self.dose_rate is not None and not isinstance(self.dose_rate, QuantityValue):
            self.dose_rate = QuantityValue(**as_dict(self.dose_rate))

        if self.spot_size is not None and not isinstance(self.spot_size, QuantityValue):
            self.spot_size = QuantityValue(**as_dict(self.spot_size))

        if self.c2_aperture is not None and not isinstance(self.c2_aperture, QuantityValue):
            self.c2_aperture = QuantityValue(**as_dict(self.c2_aperture))

        if self.beam_diameter is not None and not isinstance(self.beam_diameter, QuantityValue):
            self.beam_diameter = QuantityValue(**as_dict(self.beam_diameter))

        if self.energy_filter_slit_width is not None and not isinstance(self.energy_filter_slit_width, QuantityValue):
            self.energy_filter_slit_width = QuantityValue(**as_dict(self.energy_filter_slit_width))

        if self.phase_plate_used is not None and not isinstance(self.phase_plate_used, Bool):
            self.phase_plate_used = Bool(self.phase_plate_used)

        if self.defocus_target is not None and not isinstance(self.defocus_target, QuantityValue):
            self.defocus_target = QuantityValue(**as_dict(self.defocus_target))

        if self.defocus_range_min is not None and not isinstance(self.defocus_range_min, QuantityValue):
            self.defocus_range_min = QuantityValue(**as_dict(self.defocus_range_min))

        if self.defocus_range_max is not None and not isinstance(self.defocus_range_max, QuantityValue):
            self.defocus_range_max = QuantityValue(**as_dict(self.defocus_range_max))

        if self.defocus_range_increment is not None and not isinstance(self.defocus_range_increment, QuantityValue):
            self.defocus_range_increment = QuantityValue(**as_dict(self.defocus_range_increment))

        if self.astigmatism_target is not None and not isinstance(self.astigmatism_target, QuantityValue):
            self.astigmatism_target = QuantityValue(**as_dict(self.astigmatism_target))

        if self.coma is not None and not isinstance(self.coma, QuantityValue):
            self.coma = QuantityValue(**as_dict(self.coma))

        if self.stage_tilt is not None and not isinstance(self.stage_tilt, QuantityValue):
            self.stage_tilt = QuantityValue(**as_dict(self.stage_tilt))

        if self.tilting_scheme is not None and not isinstance(self.tilting_scheme, TiltingSchemeEnum):
            self.tilting_scheme = TiltingSchemeEnum(self.tilting_scheme)

        if self.tilt_angle_min is not None and not isinstance(self.tilt_angle_min, QuantityValue):
            self.tilt_angle_min = QuantityValue(**as_dict(self.tilt_angle_min))

        if self.tilt_angle_max is not None and not isinstance(self.tilt_angle_max, QuantityValue):
            self.tilt_angle_max = QuantityValue(**as_dict(self.tilt_angle_max))

        if self.tilt_angle_increment is not None and not isinstance(self.tilt_angle_increment, QuantityValue):
            self.tilt_angle_increment = QuantityValue(**as_dict(self.tilt_angle_increment))

        if self.tilt_axis_angle is not None and not isinstance(self.tilt_axis_angle, QuantityValue):
            self.tilt_axis_angle = QuantityValue(**as_dict(self.tilt_axis_angle))

        if self.number_of_tilt_images is not None and not isinstance(self.number_of_tilt_images, QuantityValue):
            self.number_of_tilt_images = QuantityValue(**as_dict(self.number_of_tilt_images))

        if self.dose_per_tilt is not None and not isinstance(self.dose_per_tilt, QuantityValue):
            self.dose_per_tilt = QuantityValue(**as_dict(self.dose_per_tilt))

        if self.dual_tilt_axis_rotation is not None and not isinstance(self.dual_tilt_axis_rotation, QuantityValue):
            self.dual_tilt_axis_rotation = QuantityValue(**as_dict(self.dual_tilt_axis_rotation))

        if self.fiducial_size is not None and not isinstance(self.fiducial_size, QuantityValue):
            self.fiducial_size = QuantityValue(**as_dict(self.fiducial_size))

        if self.rotation_rate is not None and not isinstance(self.rotation_rate, QuantityValue):
            self.rotation_rate = QuantityValue(**as_dict(self.rotation_rate))

        if self.camera_length is not None and not isinstance(self.camera_length, QuantityValue):
            self.camera_length = QuantityValue(**as_dict(self.camera_length))

        if self.frames_per_second is not None and not isinstance(self.frames_per_second, QuantityValue):
            self.frames_per_second = QuantityValue(**as_dict(self.frames_per_second))

        if self.autoloader_slot is not None and not isinstance(self.autoloader_slot, str):
            self.autoloader_slot = str(self.autoloader_slot)

        if self.shots_per_hole is not None and not isinstance(self.shots_per_hole, QuantityValue):
            self.shots_per_hole = QuantityValue(**as_dict(self.shots_per_hole))

        if self.holes_per_group is not None and not isinstance(self.holes_per_group, QuantityValue):
            self.holes_per_group = QuantityValue(**as_dict(self.holes_per_group))

        if self.acquisition_software is not None and not isinstance(self.acquisition_software, str):
            self.acquisition_software = str(self.acquisition_software)

        if self.acquisition_software_version is not None and not isinstance(self.acquisition_software_version, str):
            self.acquisition_software_version = str(self.acquisition_software_version)

        if self.detector is not None and not isinstance(self.detector, str):
            self.detector = str(self.detector)

        if self.wavelength is not None and not isinstance(self.wavelength, QuantityValue):
            self.wavelength = QuantityValue(**as_dict(self.wavelength))

        if self.energy is not None and not isinstance(self.energy, QuantityValue):
            self.energy = QuantityValue(**as_dict(self.energy))

        if self.oscillation_angle is not None and not isinstance(self.oscillation_angle, QuantityValue):
            self.oscillation_angle = QuantityValue(**as_dict(self.oscillation_angle))

        if self.start_angle is not None and not isinstance(self.start_angle, QuantityValue):
            self.start_angle = QuantityValue(**as_dict(self.start_angle))

        if self.sweep_start is not None and not isinstance(self.sweep_start, QuantityValue):
            self.sweep_start = QuantityValue(**as_dict(self.sweep_start))

        if self.sweep_end is not None and not isinstance(self.sweep_end, QuantityValue):
            self.sweep_end = QuantityValue(**as_dict(self.sweep_end))

        if self.number_of_images is not None and not isinstance(self.number_of_images, QuantityValue):
            self.number_of_images = QuantityValue(**as_dict(self.number_of_images))

        if self.beam_center_x is not None and not isinstance(self.beam_center_x, QuantityValue):
            self.beam_center_x = QuantityValue(**as_dict(self.beam_center_x))

        if self.beam_center_y is not None and not isinstance(self.beam_center_y, QuantityValue):
            self.beam_center_y = QuantityValue(**as_dict(self.beam_center_y))

        if self.beam_center_pixels is not None and not isinstance(self.beam_center_pixels, BeamCenterPixels):
            self.beam_center_pixels = BeamCenterPixels(**as_dict(self.beam_center_pixels))

        if self.detector_distance is not None and not isinstance(self.detector_distance, QuantityValue):
            self.detector_distance = QuantityValue(**as_dict(self.detector_distance))

        if self.pixel_size_x is not None and not isinstance(self.pixel_size_x, QuantityValue):
            self.pixel_size_x = QuantityValue(**as_dict(self.pixel_size_x))

        if self.pixel_size_y is not None and not isinstance(self.pixel_size_y, QuantityValue):
            self.pixel_size_y = QuantityValue(**as_dict(self.pixel_size_y))

        if self.total_rotation is not None and not isinstance(self.total_rotation, QuantityValue):
            self.total_rotation = QuantityValue(**as_dict(self.total_rotation))

        if self.transmission is not None and not isinstance(self.transmission, QuantityValue):
            self.transmission = QuantityValue(**as_dict(self.transmission))

        if self.flux is not None and not isinstance(self.flux, QuantityValue):
            self.flux = QuantityValue(**as_dict(self.flux))

        if self.flux_end is not None and not isinstance(self.flux_end, QuantityValue):
            self.flux_end = QuantityValue(**as_dict(self.flux_end))

        if self.slit_gap_horizontal is not None and not isinstance(self.slit_gap_horizontal, QuantityValue):
            self.slit_gap_horizontal = QuantityValue(**as_dict(self.slit_gap_horizontal))

        if self.slit_gap_vertical is not None and not isinstance(self.slit_gap_vertical, QuantityValue):
            self.slit_gap_vertical = QuantityValue(**as_dict(self.slit_gap_vertical))

        if self.undulator_gap is not None and not isinstance(self.undulator_gap, QuantityValue):
            self.undulator_gap = QuantityValue(**as_dict(self.undulator_gap))

        if self.synchrotron_mode is not None and not isinstance(self.synchrotron_mode, str):
            self.synchrotron_mode = str(self.synchrotron_mode)

        if self.exposure_time is not None and not isinstance(self.exposure_time, QuantityValue):
            self.exposure_time = QuantityValue(**as_dict(self.exposure_time))

        if self.start_time is not None and not isinstance(self.start_time, str):
            self.start_time = str(self.start_time)

        if self.end_time is not None and not isinstance(self.end_time, str):
            self.end_time = str(self.end_time)

        if self.resolution is not None and not isinstance(self.resolution, QuantityValue):
            self.resolution = QuantityValue(**as_dict(self.resolution))

        if self.resolution_at_corner is not None and not isinstance(self.resolution_at_corner, QuantityValue):
            self.resolution_at_corner = QuantityValue(**as_dict(self.resolution_at_corner))

        if self.ispyb_data_collection_id is not None and not isinstance(self.ispyb_data_collection_id, QuantityValue):
            self.ispyb_data_collection_id = QuantityValue(**as_dict(self.ispyb_data_collection_id))

        if self.ispyb_session_id is not None and not isinstance(self.ispyb_session_id, QuantityValue):
            self.ispyb_session_id = QuantityValue(**as_dict(self.ispyb_session_id))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkflowRun(NamedThing):
    """
    A computational processing workflow execution
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["WorkflowRun"]
    class_class_curie: ClassVar[str] = "lambda:WorkflowRun"
    class_name: ClassVar[str] = "WorkflowRun"
    class_model_uri: ClassVar[URIRef] = LAMBDA.WorkflowRun

    id: Union[str, WorkflowRunId] = None
    workflow_code: str = None
    workflow_type: Union[str, "WorkflowTypeEnum"] = None
    software_name: str = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    processing_level: Optional[Union[dict, "QuantityValue"]] = None
    software_version: Optional[str] = None
    additional_software: Optional[str] = None
    processing_parameters: Optional[str] = None
    parameters_file_path: Optional[str] = None
    indexer_module: Optional[str] = None
    integrator_module: Optional[str] = None
    scaler_module: Optional[str] = None
    outlier_rejection_method: Optional[str] = None
    phasing_method: Optional[Union[str, "PhasingMethodEnum"]] = None
    search_model_pdb_id: Optional[str] = None
    tls_used: Optional[Union[bool, Bool]] = None
    ncs_used: Optional[Union[bool, Bool]] = None
    restraints_other: Optional[str] = None
    ligands_cofactors: Optional[str] = None
    number_of_waters: Optional[Union[dict, "QuantityValue"]] = None
    refinement_resolution_a: Optional[Union[dict, "QuantityValue"]] = None
    deposited_to_pdb: Optional[Union[bool, Bool]] = None
    pdb_id: Optional[str] = None
    validation_report_path: Optional[str] = None
    space_group: Optional[str] = None
    unit_cell_a: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_b: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_c: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_alpha: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_beta: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_gamma: Optional[Union[dict, "QuantityValue"]] = None
    resolution_high: Optional[Union[dict, "QuantityValue"]] = None
    resolution_low: Optional[Union[dict, "QuantityValue"]] = None
    rmerge: Optional[Union[dict, "QuantityValue"]] = None
    rpim: Optional[Union[dict, "QuantityValue"]] = None
    cc_half: Optional[Union[dict, "QuantityValue"]] = None
    completeness_percent: Optional[Union[dict, "QuantityValue"]] = None
    i_over_sigma: Optional[Union[dict, "QuantityValue"]] = None
    wilson_b_factor: Optional[Union[dict, "QuantityValue"]] = None
    multiplicity: Optional[Union[dict, "QuantityValue"]] = None
    anomalous_completeness: Optional[Union[dict, "QuantityValue"]] = None
    anomalous_multiplicity: Optional[Union[dict, "QuantityValue"]] = None
    cc_anomalous: Optional[Union[dict, "QuantityValue"]] = None
    r_anomalous: Optional[Union[dict, "QuantityValue"]] = None
    sig_anomalous: Optional[Union[dict, "QuantityValue"]] = None
    n_total_observations: Optional[Union[dict, "QuantityValue"]] = None
    n_total_unique: Optional[Union[dict, "QuantityValue"]] = None
    ispyb_auto_proc_program_id: Optional[Union[dict, "QuantityValue"]] = None
    ispyb_auto_proc_scaling_id: Optional[Union[dict, "QuantityValue"]] = None
    rwork: Optional[Union[dict, "QuantityValue"]] = None
    rfree: Optional[Union[dict, "QuantityValue"]] = None
    rmsd_bonds: Optional[Union[dict, "QuantityValue"]] = None
    rmsd_angles: Optional[Union[dict, "QuantityValue"]] = None
    ramachandran_favored: Optional[Union[dict, "QuantityValue"]] = None
    ramachandran_outliers: Optional[Union[dict, "QuantityValue"]] = None
    clashscore: Optional[Union[dict, "QuantityValue"]] = None
    processing_notes: Optional[str] = None
    compute_resources: Optional[Union[dict, "ComputeResources"]] = None
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    motion_correction_params: Optional[Union[dict, "MotionCorrectionParameters"]] = None
    ctf_estimation_params: Optional[Union[dict, "CTFEstimationParameters"]] = None
    particle_picking_params: Optional[Union[dict, "ParticlePickingParameters"]] = None
    md_simulation_params: Optional[Union[dict, "MDSimulationParameters"]] = None
    refinement_params: Optional[Union[dict, "RefinementParameters"]] = None
    fsc_curve: Optional[Union[dict, "FSCCurve"]] = None
    number_of_particles: Optional[int] = None
    output_files: Optional[Union[Union[str, DataFileId], list[Union[str, DataFileId]]]] = empty_list()
    resolution_shells: Optional[Union[Union[dict, "ResolutionShell"], list[Union[dict, "ResolutionShell"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, WorkflowRunId):
            self.id = WorkflowRunId(self.id)

        if self._is_empty(self.workflow_code):
            self.MissingRequiredField("workflow_code")
        if not isinstance(self.workflow_code, str):
            self.workflow_code = str(self.workflow_code)

        if self._is_empty(self.workflow_type):
            self.MissingRequiredField("workflow_type")
        if not isinstance(self.workflow_type, WorkflowTypeEnum):
            self.workflow_type = WorkflowTypeEnum(self.workflow_type)

        if self._is_empty(self.software_name):
            self.MissingRequiredField("software_name")
        if not isinstance(self.software_name, str):
            self.software_name = str(self.software_name)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.processing_level is not None and not isinstance(self.processing_level, QuantityValue):
            self.processing_level = QuantityValue(**as_dict(self.processing_level))

        if self.software_version is not None and not isinstance(self.software_version, str):
            self.software_version = str(self.software_version)

        if self.additional_software is not None and not isinstance(self.additional_software, str):
            self.additional_software = str(self.additional_software)

        if self.processing_parameters is not None and not isinstance(self.processing_parameters, str):
            self.processing_parameters = str(self.processing_parameters)

        if self.parameters_file_path is not None and not isinstance(self.parameters_file_path, str):
            self.parameters_file_path = str(self.parameters_file_path)

        if self.indexer_module is not None and not isinstance(self.indexer_module, str):
            self.indexer_module = str(self.indexer_module)

        if self.integrator_module is not None and not isinstance(self.integrator_module, str):
            self.integrator_module = str(self.integrator_module)

        if self.scaler_module is not None and not isinstance(self.scaler_module, str):
            self.scaler_module = str(self.scaler_module)

        if self.outlier_rejection_method is not None and not isinstance(self.outlier_rejection_method, str):
            self.outlier_rejection_method = str(self.outlier_rejection_method)

        if self.phasing_method is not None and not isinstance(self.phasing_method, PhasingMethodEnum):
            self.phasing_method = PhasingMethodEnum(self.phasing_method)

        if self.search_model_pdb_id is not None and not isinstance(self.search_model_pdb_id, str):
            self.search_model_pdb_id = str(self.search_model_pdb_id)

        if self.tls_used is not None and not isinstance(self.tls_used, Bool):
            self.tls_used = Bool(self.tls_used)

        if self.ncs_used is not None and not isinstance(self.ncs_used, Bool):
            self.ncs_used = Bool(self.ncs_used)

        if self.restraints_other is not None and not isinstance(self.restraints_other, str):
            self.restraints_other = str(self.restraints_other)

        if self.ligands_cofactors is not None and not isinstance(self.ligands_cofactors, str):
            self.ligands_cofactors = str(self.ligands_cofactors)

        if self.number_of_waters is not None and not isinstance(self.number_of_waters, QuantityValue):
            self.number_of_waters = QuantityValue(**as_dict(self.number_of_waters))

        if self.refinement_resolution_a is not None and not isinstance(self.refinement_resolution_a, QuantityValue):
            self.refinement_resolution_a = QuantityValue(**as_dict(self.refinement_resolution_a))

        if self.deposited_to_pdb is not None and not isinstance(self.deposited_to_pdb, Bool):
            self.deposited_to_pdb = Bool(self.deposited_to_pdb)

        if self.pdb_id is not None and not isinstance(self.pdb_id, str):
            self.pdb_id = str(self.pdb_id)

        if self.validation_report_path is not None and not isinstance(self.validation_report_path, str):
            self.validation_report_path = str(self.validation_report_path)

        if self.space_group is not None and not isinstance(self.space_group, str):
            self.space_group = str(self.space_group)

        if self.unit_cell_a is not None and not isinstance(self.unit_cell_a, QuantityValue):
            self.unit_cell_a = QuantityValue(**as_dict(self.unit_cell_a))

        if self.unit_cell_b is not None and not isinstance(self.unit_cell_b, QuantityValue):
            self.unit_cell_b = QuantityValue(**as_dict(self.unit_cell_b))

        if self.unit_cell_c is not None and not isinstance(self.unit_cell_c, QuantityValue):
            self.unit_cell_c = QuantityValue(**as_dict(self.unit_cell_c))

        if self.unit_cell_alpha is not None and not isinstance(self.unit_cell_alpha, QuantityValue):
            self.unit_cell_alpha = QuantityValue(**as_dict(self.unit_cell_alpha))

        if self.unit_cell_beta is not None and not isinstance(self.unit_cell_beta, QuantityValue):
            self.unit_cell_beta = QuantityValue(**as_dict(self.unit_cell_beta))

        if self.unit_cell_gamma is not None and not isinstance(self.unit_cell_gamma, QuantityValue):
            self.unit_cell_gamma = QuantityValue(**as_dict(self.unit_cell_gamma))

        if self.resolution_high is not None and not isinstance(self.resolution_high, QuantityValue):
            self.resolution_high = QuantityValue(**as_dict(self.resolution_high))

        if self.resolution_low is not None and not isinstance(self.resolution_low, QuantityValue):
            self.resolution_low = QuantityValue(**as_dict(self.resolution_low))

        if self.rmerge is not None and not isinstance(self.rmerge, QuantityValue):
            self.rmerge = QuantityValue(**as_dict(self.rmerge))

        if self.rpim is not None and not isinstance(self.rpim, QuantityValue):
            self.rpim = QuantityValue(**as_dict(self.rpim))

        if self.cc_half is not None and not isinstance(self.cc_half, QuantityValue):
            self.cc_half = QuantityValue(**as_dict(self.cc_half))

        if self.completeness_percent is not None and not isinstance(self.completeness_percent, QuantityValue):
            self.completeness_percent = QuantityValue(**as_dict(self.completeness_percent))

        if self.i_over_sigma is not None and not isinstance(self.i_over_sigma, QuantityValue):
            self.i_over_sigma = QuantityValue(**as_dict(self.i_over_sigma))

        if self.wilson_b_factor is not None and not isinstance(self.wilson_b_factor, QuantityValue):
            self.wilson_b_factor = QuantityValue(**as_dict(self.wilson_b_factor))

        if self.multiplicity is not None and not isinstance(self.multiplicity, QuantityValue):
            self.multiplicity = QuantityValue(**as_dict(self.multiplicity))

        if self.anomalous_completeness is not None and not isinstance(self.anomalous_completeness, QuantityValue):
            self.anomalous_completeness = QuantityValue(**as_dict(self.anomalous_completeness))

        if self.anomalous_multiplicity is not None and not isinstance(self.anomalous_multiplicity, QuantityValue):
            self.anomalous_multiplicity = QuantityValue(**as_dict(self.anomalous_multiplicity))

        if self.cc_anomalous is not None and not isinstance(self.cc_anomalous, QuantityValue):
            self.cc_anomalous = QuantityValue(**as_dict(self.cc_anomalous))

        if self.r_anomalous is not None and not isinstance(self.r_anomalous, QuantityValue):
            self.r_anomalous = QuantityValue(**as_dict(self.r_anomalous))

        if self.sig_anomalous is not None and not isinstance(self.sig_anomalous, QuantityValue):
            self.sig_anomalous = QuantityValue(**as_dict(self.sig_anomalous))

        if self.n_total_observations is not None and not isinstance(self.n_total_observations, QuantityValue):
            self.n_total_observations = QuantityValue(**as_dict(self.n_total_observations))

        if self.n_total_unique is not None and not isinstance(self.n_total_unique, QuantityValue):
            self.n_total_unique = QuantityValue(**as_dict(self.n_total_unique))

        if self.ispyb_auto_proc_program_id is not None and not isinstance(self.ispyb_auto_proc_program_id, QuantityValue):
            self.ispyb_auto_proc_program_id = QuantityValue(**as_dict(self.ispyb_auto_proc_program_id))

        if self.ispyb_auto_proc_scaling_id is not None and not isinstance(self.ispyb_auto_proc_scaling_id, QuantityValue):
            self.ispyb_auto_proc_scaling_id = QuantityValue(**as_dict(self.ispyb_auto_proc_scaling_id))

        if self.rwork is not None and not isinstance(self.rwork, QuantityValue):
            self.rwork = QuantityValue(**as_dict(self.rwork))

        if self.rfree is not None and not isinstance(self.rfree, QuantityValue):
            self.rfree = QuantityValue(**as_dict(self.rfree))

        if self.rmsd_bonds is not None and not isinstance(self.rmsd_bonds, QuantityValue):
            self.rmsd_bonds = QuantityValue(**as_dict(self.rmsd_bonds))

        if self.rmsd_angles is not None and not isinstance(self.rmsd_angles, QuantityValue):
            self.rmsd_angles = QuantityValue(**as_dict(self.rmsd_angles))

        if self.ramachandran_favored is not None and not isinstance(self.ramachandran_favored, QuantityValue):
            self.ramachandran_favored = QuantityValue(**as_dict(self.ramachandran_favored))

        if self.ramachandran_outliers is not None and not isinstance(self.ramachandran_outliers, QuantityValue):
            self.ramachandran_outliers = QuantityValue(**as_dict(self.ramachandran_outliers))

        if self.clashscore is not None and not isinstance(self.clashscore, QuantityValue):
            self.clashscore = QuantityValue(**as_dict(self.clashscore))

        if self.processing_notes is not None and not isinstance(self.processing_notes, str):
            self.processing_notes = str(self.processing_notes)

        if self.compute_resources is not None and not isinstance(self.compute_resources, ComputeResources):
            self.compute_resources = ComputeResources(**as_dict(self.compute_resources))

        if self.started_at is not None and not isinstance(self.started_at, str):
            self.started_at = str(self.started_at)

        if self.completed_at is not None and not isinstance(self.completed_at, str):
            self.completed_at = str(self.completed_at)

        if self.motion_correction_params is not None and not isinstance(self.motion_correction_params, MotionCorrectionParameters):
            self.motion_correction_params = MotionCorrectionParameters(**as_dict(self.motion_correction_params))

        if self.ctf_estimation_params is not None and not isinstance(self.ctf_estimation_params, CTFEstimationParameters):
            self.ctf_estimation_params = CTFEstimationParameters(**as_dict(self.ctf_estimation_params))

        if self.particle_picking_params is not None and not isinstance(self.particle_picking_params, ParticlePickingParameters):
            self.particle_picking_params = ParticlePickingParameters(**as_dict(self.particle_picking_params))

        if self.md_simulation_params is not None and not isinstance(self.md_simulation_params, MDSimulationParameters):
            self.md_simulation_params = MDSimulationParameters(**as_dict(self.md_simulation_params))

        if self.refinement_params is not None and not isinstance(self.refinement_params, RefinementParameters):
            self.refinement_params = RefinementParameters(**as_dict(self.refinement_params))

        if self.fsc_curve is not None and not isinstance(self.fsc_curve, FSCCurve):
            self.fsc_curve = FSCCurve(**as_dict(self.fsc_curve))

        if self.number_of_particles is not None and not isinstance(self.number_of_particles, int):
            self.number_of_particles = int(self.number_of_particles)

        if not isinstance(self.output_files, list):
            self.output_files = [self.output_files] if self.output_files is not None else []
        self.output_files = [v if isinstance(v, DataFileId) else DataFileId(v) for v in self.output_files]

        if not isinstance(self.resolution_shells, list):
            self.resolution_shells = [self.resolution_shells] if self.resolution_shells is not None else []
        self.resolution_shells = [v if isinstance(v, ResolutionShell) else ResolutionShell(**as_dict(v)) for v in self.resolution_shells]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataFile(NamedThing):
    """
    A data file generated or used in the study
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["DataFile"]
    class_class_curie: ClassVar[str] = "lambda:DataFile"
    class_name: ClassVar[str] = "DataFile"
    class_model_uri: ClassVar[URIRef] = LAMBDA.DataFile

    id: Union[str, DataFileId] = None
    file_name: str = None
    file_format: Union[str, "FileFormatEnum"] = None
    file_path: Optional[str] = None
    file_size_bytes: Optional[Union[dict, "QuantityValue"]] = None
    checksum: Optional[str] = None
    creation_date: Optional[str] = None
    data_type: Optional[Union[str, "DataTypeEnum"]] = None
    storage_uri: Optional[str] = None
    related_entity: Optional[str] = None
    file_role: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, DataFileId):
            self.id = DataFileId(self.id)

        if self._is_empty(self.file_name):
            self.MissingRequiredField("file_name")
        if not isinstance(self.file_name, str):
            self.file_name = str(self.file_name)

        if self._is_empty(self.file_format):
            self.MissingRequiredField("file_format")
        if not isinstance(self.file_format, FileFormatEnum):
            self.file_format = FileFormatEnum(self.file_format)

        if self.file_path is not None and not isinstance(self.file_path, str):
            self.file_path = str(self.file_path)

        if self.file_size_bytes is not None and not isinstance(self.file_size_bytes, QuantityValue):
            self.file_size_bytes = QuantityValue(**as_dict(self.file_size_bytes))

        if self.checksum is not None and not isinstance(self.checksum, str):
            self.checksum = str(self.checksum)

        if self.creation_date is not None and not isinstance(self.creation_date, str):
            self.creation_date = str(self.creation_date)

        if self.data_type is not None and not isinstance(self.data_type, DataTypeEnum):
            self.data_type = DataTypeEnum(self.data_type)

        if self.storage_uri is not None and not isinstance(self.storage_uri, str):
            self.storage_uri = str(self.storage_uri)

        if self.related_entity is not None and not isinstance(self.related_entity, str):
            self.related_entity = str(self.related_entity)

        if self.file_role is not None and not isinstance(self.file_role, str):
            self.file_role = str(self.file_role)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TiltSeries(NamedThing):
    """
    One tilt series: the stack of images of one specimen area recorded over a range of stage tilts, from which a
    tomogram is reconstructed. An experiment run (a session) can hold several. The images in it point back with
    Image2D.tilt_series_id.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["TiltSeries"]
    class_class_curie: ClassVar[str] = "lambda:TiltSeries"
    class_name: ClassVar[str] = "TiltSeries"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TiltSeries

    id: Union[str, TiltSeriesId] = None
    experiment_id: Union[str, ExperimentRunId] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    run_name: Optional[str] = None
    acquisition: Optional[Union[dict, "TiltSeriesAcquisition"]] = None
    file_id: Optional[Union[str, DataFileId]] = None
    pixel_size: Optional[Union[dict, "QuantityValue"]] = None
    dimensions_x: Optional[Union[dict, "QuantityValue"]] = None
    dimensions_y: Optional[Union[dict, "QuantityValue"]] = None
    dimensions_z: Optional[Union[dict, "QuantityValue"]] = None
    binning_from_frames: Optional[float] = None
    aligned_tilt_series_binning: Optional[int] = None
    is_aligned: Optional[Union[bool, Bool]] = None
    tilt_series_quality: Optional[int] = None
    microscope_image_corrector: Optional[str] = None
    related_empiar_entry: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TiltSeriesId):
            self.id = TiltSeriesId(self.id)

        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.run_name is not None and not isinstance(self.run_name, str):
            self.run_name = str(self.run_name)

        if self.acquisition is not None and not isinstance(self.acquisition, TiltSeriesAcquisition):
            self.acquisition = TiltSeriesAcquisition(**as_dict(self.acquisition))

        if self.file_id is not None and not isinstance(self.file_id, DataFileId):
            self.file_id = DataFileId(self.file_id)

        if self.pixel_size is not None and not isinstance(self.pixel_size, QuantityValue):
            self.pixel_size = QuantityValue(**as_dict(self.pixel_size))

        if self.dimensions_x is not None and not isinstance(self.dimensions_x, QuantityValue):
            self.dimensions_x = QuantityValue(**as_dict(self.dimensions_x))

        if self.dimensions_y is not None and not isinstance(self.dimensions_y, QuantityValue):
            self.dimensions_y = QuantityValue(**as_dict(self.dimensions_y))

        if self.dimensions_z is not None and not isinstance(self.dimensions_z, QuantityValue):
            self.dimensions_z = QuantityValue(**as_dict(self.dimensions_z))

        if self.binning_from_frames is not None and not isinstance(self.binning_from_frames, float):
            self.binning_from_frames = float(self.binning_from_frames)

        if self.aligned_tilt_series_binning is not None and not isinstance(self.aligned_tilt_series_binning, int):
            self.aligned_tilt_series_binning = int(self.aligned_tilt_series_binning)

        if self.is_aligned is not None and not isinstance(self.is_aligned, Bool):
            self.is_aligned = Bool(self.is_aligned)

        if self.tilt_series_quality is not None and not isinstance(self.tilt_series_quality, int):
            self.tilt_series_quality = int(self.tilt_series_quality)

        if self.microscope_image_corrector is not None and not isinstance(self.microscope_image_corrector, str):
            self.microscope_image_corrector = str(self.microscope_image_corrector)

        if self.related_empiar_entry is not None and not isinstance(self.related_empiar_entry, str):
            self.related_empiar_entry = str(self.related_empiar_entry)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TiltSeriesAcquisition(AttributeGroup):
    """
    How one electron tilt series was collected: the tilt range, increment, scheme and axis, and the dose. The same
    fields sit on ExperimentRun for a run described without TiltSeries rows.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["TiltSeriesAcquisition"]
    class_class_curie: ClassVar[str] = "lambda:TiltSeriesAcquisition"
    class_name: ClassVar[str] = "TiltSeriesAcquisition"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TiltSeriesAcquisition

    tilting_scheme: Optional[Union[str, "TiltingSchemeEnum"]] = None
    tilt_angle_min: Optional[Union[dict, "QuantityValue"]] = None
    tilt_angle_max: Optional[Union[dict, "QuantityValue"]] = None
    tilt_angle_increment: Optional[Union[dict, "QuantityValue"]] = None
    tilt_axis_angle: Optional[Union[dict, "QuantityValue"]] = None
    number_of_tilt_images: Optional[Union[dict, "QuantityValue"]] = None
    dose_per_tilt: Optional[Union[dict, "QuantityValue"]] = None
    total_dose: Optional[Union[dict, "QuantityValue"]] = None
    dual_tilt_axis_rotation: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.tilting_scheme is not None and not isinstance(self.tilting_scheme, TiltingSchemeEnum):
            self.tilting_scheme = TiltingSchemeEnum(self.tilting_scheme)

        if self.tilt_angle_min is not None and not isinstance(self.tilt_angle_min, QuantityValue):
            self.tilt_angle_min = QuantityValue(**as_dict(self.tilt_angle_min))

        if self.tilt_angle_max is not None and not isinstance(self.tilt_angle_max, QuantityValue):
            self.tilt_angle_max = QuantityValue(**as_dict(self.tilt_angle_max))

        if self.tilt_angle_increment is not None and not isinstance(self.tilt_angle_increment, QuantityValue):
            self.tilt_angle_increment = QuantityValue(**as_dict(self.tilt_angle_increment))

        if self.tilt_axis_angle is not None and not isinstance(self.tilt_axis_angle, QuantityValue):
            self.tilt_axis_angle = QuantityValue(**as_dict(self.tilt_axis_angle))

        if self.number_of_tilt_images is not None and not isinstance(self.number_of_tilt_images, QuantityValue):
            self.number_of_tilt_images = QuantityValue(**as_dict(self.number_of_tilt_images))

        if self.dose_per_tilt is not None and not isinstance(self.dose_per_tilt, QuantityValue):
            self.dose_per_tilt = QuantityValue(**as_dict(self.dose_per_tilt))

        if self.total_dose is not None and not isinstance(self.total_dose, QuantityValue):
            self.total_dose = QuantityValue(**as_dict(self.total_dose))

        if self.dual_tilt_axis_rotation is not None and not isinstance(self.dual_tilt_axis_rotation, QuantityValue):
            self.dual_tilt_axis_rotation = QuantityValue(**as_dict(self.dual_tilt_axis_rotation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TiltSeriesAlignment(NamedThing):
    """
    One alignment of a tilt series: the transforms that register its images to a common frame so a tomogram can be
    reconstructed. A tilt series can have several, and each tomogram names the one it was reconstructed from in
    Tomogram.alignment_id.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["TiltSeriesAlignment"]
    class_class_curie: ClassVar[str] = "lambda:TiltSeriesAlignment"
    class_name: ClassVar[str] = "TiltSeriesAlignment"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TiltSeriesAlignment

    id: Union[str, TiltSeriesAlignmentId] = None
    tilt_series_id: Union[str, TiltSeriesId] = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    alignment_type: Optional[Union[str, "AlignmentTypeEnum"]] = None
    alignment_method: Optional[Union[str, "AlignmentMethodEnum"]] = None
    software_name: Optional[str] = None
    workflow_id: Optional[Union[str, WorkflowRunId]] = None
    file_ids: Optional[Union[Union[str, DataFileId], list[Union[str, DataFileId]]]] = empty_list()
    volume_dimension_x: Optional[Union[dict, "QuantityValue"]] = None
    volume_dimension_y: Optional[Union[dict, "QuantityValue"]] = None
    volume_dimension_z: Optional[Union[dict, "QuantityValue"]] = None
    volume_offset_x: Optional[Union[dict, "QuantityValue"]] = None
    volume_offset_y: Optional[Union[dict, "QuantityValue"]] = None
    volume_offset_z: Optional[Union[dict, "QuantityValue"]] = None
    x_rotation_offset: Optional[Union[dict, "QuantityValue"]] = None
    tilt_offset: Optional[Union[dict, "QuantityValue"]] = None
    affine_transformation_matrix: Optional[Union[dict, "Matrix4x4"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TiltSeriesAlignmentId):
            self.id = TiltSeriesAlignmentId(self.id)

        if self._is_empty(self.tilt_series_id):
            self.MissingRequiredField("tilt_series_id")
        if not isinstance(self.tilt_series_id, TiltSeriesId):
            self.tilt_series_id = TiltSeriesId(self.tilt_series_id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.alignment_type is not None and not isinstance(self.alignment_type, AlignmentTypeEnum):
            self.alignment_type = AlignmentTypeEnum(self.alignment_type)

        if self.alignment_method is not None and not isinstance(self.alignment_method, AlignmentMethodEnum):
            self.alignment_method = AlignmentMethodEnum(self.alignment_method)

        if self.software_name is not None and not isinstance(self.software_name, str):
            self.software_name = str(self.software_name)

        if self.workflow_id is not None and not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if not isinstance(self.file_ids, list):
            self.file_ids = [self.file_ids] if self.file_ids is not None else []
        self.file_ids = [v if isinstance(v, DataFileId) else DataFileId(v) for v in self.file_ids]

        if self.volume_dimension_x is not None and not isinstance(self.volume_dimension_x, QuantityValue):
            self.volume_dimension_x = QuantityValue(**as_dict(self.volume_dimension_x))

        if self.volume_dimension_y is not None and not isinstance(self.volume_dimension_y, QuantityValue):
            self.volume_dimension_y = QuantityValue(**as_dict(self.volume_dimension_y))

        if self.volume_dimension_z is not None and not isinstance(self.volume_dimension_z, QuantityValue):
            self.volume_dimension_z = QuantityValue(**as_dict(self.volume_dimension_z))

        if self.volume_offset_x is not None and not isinstance(self.volume_offset_x, QuantityValue):
            self.volume_offset_x = QuantityValue(**as_dict(self.volume_offset_x))

        if self.volume_offset_y is not None and not isinstance(self.volume_offset_y, QuantityValue):
            self.volume_offset_y = QuantityValue(**as_dict(self.volume_offset_y))

        if self.volume_offset_z is not None and not isinstance(self.volume_offset_z, QuantityValue):
            self.volume_offset_z = QuantityValue(**as_dict(self.volume_offset_z))

        if self.x_rotation_offset is not None and not isinstance(self.x_rotation_offset, QuantityValue):
            self.x_rotation_offset = QuantityValue(**as_dict(self.x_rotation_offset))

        if self.tilt_offset is not None and not isinstance(self.tilt_offset, QuantityValue):
            self.tilt_offset = QuantityValue(**as_dict(self.tilt_offset))

        if self.affine_transformation_matrix is not None and not isinstance(self.affine_transformation_matrix, Matrix4x4):
            self.affine_transformation_matrix = Matrix4x4(**as_dict(self.affine_transformation_matrix))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TiltSeriesAlignmentParameters(YAMLRoot):
    """
    The alignment parameters for one image of an aligned tilt series: its in-plane shift and rotation, and the tilt
    angle the alignment used. One row per image, keyed by the alignment and the image's tilt_index.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["TiltSeriesAlignmentParameters"]
    class_class_curie: ClassVar[str] = "lambda:TiltSeriesAlignmentParameters"
    class_name: ClassVar[str] = "TiltSeriesAlignmentParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TiltSeriesAlignmentParameters

    alignment_id: Union[str, TiltSeriesAlignmentId] = None
    tilt_index: int = None
    x_offset: Optional[Union[dict, "QuantityValue"]] = None
    y_offset: Optional[Union[dict, "QuantityValue"]] = None
    in_plane_rotation: Optional[Union[dict, "Matrix2x2"]] = None
    volume_x_rotation: Optional[Union[dict, "QuantityValue"]] = None
    alignment_tilt_angle: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.alignment_id):
            self.MissingRequiredField("alignment_id")
        if not isinstance(self.alignment_id, TiltSeriesAlignmentId):
            self.alignment_id = TiltSeriesAlignmentId(self.alignment_id)

        if self._is_empty(self.tilt_index):
            self.MissingRequiredField("tilt_index")
        if not isinstance(self.tilt_index, int):
            self.tilt_index = int(self.tilt_index)

        if self.x_offset is not None and not isinstance(self.x_offset, QuantityValue):
            self.x_offset = QuantityValue(**as_dict(self.x_offset))

        if self.y_offset is not None and not isinstance(self.y_offset, QuantityValue):
            self.y_offset = QuantityValue(**as_dict(self.y_offset))

        if self.in_plane_rotation is not None and not isinstance(self.in_plane_rotation, Matrix2x2):
            self.in_plane_rotation = Matrix2x2(**as_dict(self.in_plane_rotation))

        if self.volume_x_rotation is not None and not isinstance(self.volume_x_rotation, QuantityValue):
            self.volume_x_rotation = QuantityValue(**as_dict(self.volume_x_rotation))

        if self.alignment_tilt_angle is not None and not isinstance(self.alignment_tilt_angle, QuantityValue):
            self.alignment_tilt_angle = QuantityValue(**as_dict(self.alignment_tilt_angle))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Matrix4x4(YAMLRoot):
    """
    A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12 is row 1, column 2, and so on to m44. A
    source's nested list [[a, b, c, d], ...] fills m11, m12, m13, m14 from its first row.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Matrix4x4"]
    class_class_curie: ClassVar[str] = "lambda:Matrix4x4"
    class_name: ClassVar[str] = "Matrix4x4"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Matrix4x4

    m11: float = None
    m12: float = None
    m13: float = None
    m14: float = None
    m21: float = None
    m22: float = None
    m23: float = None
    m24: float = None
    m31: float = None
    m32: float = None
    m33: float = None
    m34: float = None
    m41: float = None
    m42: float = None
    m43: float = None
    m44: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.m11):
            self.MissingRequiredField("m11")
        if not isinstance(self.m11, float):
            self.m11 = float(self.m11)

        if self._is_empty(self.m12):
            self.MissingRequiredField("m12")
        if not isinstance(self.m12, float):
            self.m12 = float(self.m12)

        if self._is_empty(self.m13):
            self.MissingRequiredField("m13")
        if not isinstance(self.m13, float):
            self.m13 = float(self.m13)

        if self._is_empty(self.m14):
            self.MissingRequiredField("m14")
        if not isinstance(self.m14, float):
            self.m14 = float(self.m14)

        if self._is_empty(self.m21):
            self.MissingRequiredField("m21")
        if not isinstance(self.m21, float):
            self.m21 = float(self.m21)

        if self._is_empty(self.m22):
            self.MissingRequiredField("m22")
        if not isinstance(self.m22, float):
            self.m22 = float(self.m22)

        if self._is_empty(self.m23):
            self.MissingRequiredField("m23")
        if not isinstance(self.m23, float):
            self.m23 = float(self.m23)

        if self._is_empty(self.m24):
            self.MissingRequiredField("m24")
        if not isinstance(self.m24, float):
            self.m24 = float(self.m24)

        if self._is_empty(self.m31):
            self.MissingRequiredField("m31")
        if not isinstance(self.m31, float):
            self.m31 = float(self.m31)

        if self._is_empty(self.m32):
            self.MissingRequiredField("m32")
        if not isinstance(self.m32, float):
            self.m32 = float(self.m32)

        if self._is_empty(self.m33):
            self.MissingRequiredField("m33")
        if not isinstance(self.m33, float):
            self.m33 = float(self.m33)

        if self._is_empty(self.m34):
            self.MissingRequiredField("m34")
        if not isinstance(self.m34, float):
            self.m34 = float(self.m34)

        if self._is_empty(self.m41):
            self.MissingRequiredField("m41")
        if not isinstance(self.m41, float):
            self.m41 = float(self.m41)

        if self._is_empty(self.m42):
            self.MissingRequiredField("m42")
        if not isinstance(self.m42, float):
            self.m42 = float(self.m42)

        if self._is_empty(self.m43):
            self.MissingRequiredField("m43")
        if not isinstance(self.m43, float):
            self.m43 = float(self.m43)

        if self._is_empty(self.m44):
            self.MissingRequiredField("m44")
        if not isinstance(self.m44, float):
            self.m44 = float(self.m44)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Matrix2x2(YAMLRoot):
    """
    A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first row, m21 and m22 the second. A source's
    nested list [[a, b], [c, d]] is m11: a, m12: b, m21: c, m22: d.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Matrix2x2"]
    class_class_curie: ClassVar[str] = "lambda:Matrix2x2"
    class_name: ClassVar[str] = "Matrix2x2"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Matrix2x2

    m11: float = None
    m12: float = None
    m21: float = None
    m22: float = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.m11):
            self.MissingRequiredField("m11")
        if not isinstance(self.m11, float):
            self.m11 = float(self.m11)

        if self._is_empty(self.m12):
            self.MissingRequiredField("m12")
        if not isinstance(self.m12, float):
            self.m12 = float(self.m12)

        if self._is_empty(self.m21):
            self.MissingRequiredField("m21")
        if not isinstance(self.m21, float):
            self.m21 = float(self.m21)

        if self._is_empty(self.m22):
            self.MissingRequiredField("m22")
        if not isinstance(self.m22, float):
            self.m22 = float(self.m22)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Image(NamedThing):
    """
    An image file from structural biology experiments
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Image"]
    class_class_curie: ClassVar[str] = "lambda:Image"
    class_name: ClassVar[str] = "Image"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Image

    id: Union[str, ImageId] = None
    file_name: str = None
    image_type: Optional[str] = None
    acquisition_date: Optional[str] = None
    pixel_size: Optional[Union[dict, "QuantityValue"]] = None
    dimensions_x: Optional[Union[dict, "QuantityValue"]] = None
    dimensions_y: Optional[Union[dict, "QuantityValue"]] = None
    exposure_time: Optional[Union[dict, "QuantityValue"]] = None
    dose: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ImageId):
            self.id = ImageId(self.id)

        if self._is_empty(self.file_name):
            self.MissingRequiredField("file_name")
        if not isinstance(self.file_name, str):
            self.file_name = str(self.file_name)

        self.image_type = str(self.class_name)

        if self.acquisition_date is not None and not isinstance(self.acquisition_date, str):
            self.acquisition_date = str(self.acquisition_date)

        if self.pixel_size is not None and not isinstance(self.pixel_size, QuantityValue):
            self.pixel_size = QuantityValue(**as_dict(self.pixel_size))

        if self.dimensions_x is not None and not isinstance(self.dimensions_x, QuantityValue):
            self.dimensions_x = QuantityValue(**as_dict(self.dimensions_x))

        if self.dimensions_y is not None and not isinstance(self.dimensions_y, QuantityValue):
            self.dimensions_y = QuantityValue(**as_dict(self.dimensions_y))

        if self.exposure_time is not None and not isinstance(self.exposure_time, QuantityValue):
            self.exposure_time = QuantityValue(**as_dict(self.exposure_time))

        if self.dose is not None and not isinstance(self.dose, QuantityValue):
            self.dose = QuantityValue(**as_dict(self.dose))

        super().__post_init__(**kwargs)


    def __new__(cls, *args, **kwargs):

        type_designator = "image_type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class Image2D(Image):
    """
    A 2D image (micrograph, diffraction pattern)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Image2D"]
    class_class_curie: ClassVar[str] = "lambda:Image2D"
    class_name: ClassVar[str] = "Image2D"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Image2D

    id: Union[str, Image2DId] = None
    file_name: str = None
    defocus: Optional[Union[dict, "QuantityValue"]] = None
    astigmatism: Optional[Union[dict, "QuantityValue"]] = None
    tilt_series_id: Optional[Union[str, TiltSeriesId]] = None
    tilt_angle: Optional[Union[dict, "QuantityValue"]] = None
    tilt_index: Optional[int] = None
    acquisition_order: Optional[int] = None
    accumulated_dose: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, Image2DId):
            self.id = Image2DId(self.id)

        if self.defocus is not None and not isinstance(self.defocus, QuantityValue):
            self.defocus = QuantityValue(**as_dict(self.defocus))

        if self.astigmatism is not None and not isinstance(self.astigmatism, QuantityValue):
            self.astigmatism = QuantityValue(**as_dict(self.astigmatism))

        if self.tilt_series_id is not None and not isinstance(self.tilt_series_id, TiltSeriesId):
            self.tilt_series_id = TiltSeriesId(self.tilt_series_id)

        if self.tilt_angle is not None and not isinstance(self.tilt_angle, QuantityValue):
            self.tilt_angle = QuantityValue(**as_dict(self.tilt_angle))

        if self.tilt_index is not None and not isinstance(self.tilt_index, int):
            self.tilt_index = int(self.tilt_index)

        if self.acquisition_order is not None and not isinstance(self.acquisition_order, int):
            self.acquisition_order = int(self.acquisition_order)

        if self.accumulated_dose is not None and not isinstance(self.accumulated_dose, QuantityValue):
            self.accumulated_dose = QuantityValue(**as_dict(self.accumulated_dose))

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class Image3D(Image):
    """
    A 3D volume or tomogram
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Image3D"]
    class_class_curie: ClassVar[str] = "lambda:Image3D"
    class_name: ClassVar[str] = "Image3D"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Image3D

    id: Union[str, Image3DId] = None
    file_name: str = None
    dimensions_z: Optional[Union[dict, "QuantityValue"]] = None
    voxel_size: Optional[Union[dict, "QuantityValue"]] = None
    reconstruction_method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, Image3DId):
            self.id = Image3DId(self.id)

        if self.dimensions_z is not None and not isinstance(self.dimensions_z, QuantityValue):
            self.dimensions_z = QuantityValue(**as_dict(self.dimensions_z))

        if self.voxel_size is not None and not isinstance(self.voxel_size, QuantityValue):
            self.voxel_size = QuantityValue(**as_dict(self.voxel_size))

        if self.reconstruction_method is not None and not isinstance(self.reconstruction_method, str):
            self.reconstruction_method = str(self.reconstruction_method)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class Movie(Image2D):
    """
    Raw cryo-EM movie with frame-by-frame metadata for motion correction
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Movie"]
    class_class_curie: ClassVar[str] = "lambda:Movie"
    class_name: ClassVar[str] = "Movie"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Movie

    id: Union[str, MovieId] = None
    file_name: str = None
    frames: Optional[Union[dict, "QuantityValue"]] = None
    super_resolution: Optional[Union[bool, Bool]] = None
    pixel_size_unbinned: Optional[Union[dict, "QuantityValue"]] = None
    timestamp: Optional[str] = None
    stage_position_x: Optional[Union[dict, "QuantityValue"]] = None
    stage_position_y: Optional[Union[dict, "QuantityValue"]] = None
    stage_position_z: Optional[Union[dict, "QuantityValue"]] = None
    nominal_defocus: Optional[Union[dict, "QuantityValue"]] = None
    dose_per_frame: Optional[Union[dict, "QuantityValue"]] = None
    beam_shift_x: Optional[Union[dict, "QuantityValue"]] = None
    beam_shift_y: Optional[Union[dict, "QuantityValue"]] = None
    ice_thickness_estimate: Optional[Union[dict, "QuantityValue"]] = None
    grid_square_id: Optional[str] = None
    hole_id: Optional[str] = None
    acquisition_group: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MovieId):
            self.id = MovieId(self.id)

        if self.frames is not None and not isinstance(self.frames, QuantityValue):
            self.frames = QuantityValue(**as_dict(self.frames))

        if self.super_resolution is not None and not isinstance(self.super_resolution, Bool):
            self.super_resolution = Bool(self.super_resolution)

        if self.pixel_size_unbinned is not None and not isinstance(self.pixel_size_unbinned, QuantityValue):
            self.pixel_size_unbinned = QuantityValue(**as_dict(self.pixel_size_unbinned))

        if self.timestamp is not None and not isinstance(self.timestamp, str):
            self.timestamp = str(self.timestamp)

        if self.stage_position_x is not None and not isinstance(self.stage_position_x, QuantityValue):
            self.stage_position_x = QuantityValue(**as_dict(self.stage_position_x))

        if self.stage_position_y is not None and not isinstance(self.stage_position_y, QuantityValue):
            self.stage_position_y = QuantityValue(**as_dict(self.stage_position_y))

        if self.stage_position_z is not None and not isinstance(self.stage_position_z, QuantityValue):
            self.stage_position_z = QuantityValue(**as_dict(self.stage_position_z))

        if self.nominal_defocus is not None and not isinstance(self.nominal_defocus, QuantityValue):
            self.nominal_defocus = QuantityValue(**as_dict(self.nominal_defocus))

        if self.dose_per_frame is not None and not isinstance(self.dose_per_frame, QuantityValue):
            self.dose_per_frame = QuantityValue(**as_dict(self.dose_per_frame))

        if self.beam_shift_x is not None and not isinstance(self.beam_shift_x, QuantityValue):
            self.beam_shift_x = QuantityValue(**as_dict(self.beam_shift_x))

        if self.beam_shift_y is not None and not isinstance(self.beam_shift_y, QuantityValue):
            self.beam_shift_y = QuantityValue(**as_dict(self.beam_shift_y))

        if self.ice_thickness_estimate is not None and not isinstance(self.ice_thickness_estimate, QuantityValue):
            self.ice_thickness_estimate = QuantityValue(**as_dict(self.ice_thickness_estimate))

        if self.grid_square_id is not None and not isinstance(self.grid_square_id, str):
            self.grid_square_id = str(self.grid_square_id)

        if self.hole_id is not None and not isinstance(self.hole_id, str):
            self.hole_id = str(self.hole_id)

        if self.acquisition_group is not None and not isinstance(self.acquisition_group, str):
            self.acquisition_group = str(self.acquisition_group)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class Micrograph(Image2D):
    """
    Motion-corrected micrograph derived from movie
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Micrograph"]
    class_class_curie: ClassVar[str] = "lambda:Micrograph"
    class_name: ClassVar[str] = "Micrograph"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Micrograph

    id: Union[str, MicrographId] = None
    file_name: str = None
    dose: Optional[Union[dict, "QuantityValue"]] = None
    origin_movie_id: Optional[str] = None
    defocus_u: Optional[Union[dict, "QuantityValue"]] = None
    defocus_v: Optional[Union[dict, "QuantityValue"]] = None
    astigmatism_angle: Optional[Union[dict, "QuantityValue"]] = None
    resolution_fit_limit: Optional[Union[dict, "QuantityValue"]] = None
    ctf_quality_score: Optional[Union[dict, "QuantityValue"]] = None
    phase_shift: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MicrographId):
            self.id = MicrographId(self.id)

        if self.dose is not None and not isinstance(self.dose, QuantityValue):
            self.dose = QuantityValue(**as_dict(self.dose))

        if self.origin_movie_id is not None and not isinstance(self.origin_movie_id, str):
            self.origin_movie_id = str(self.origin_movie_id)

        if self.defocus_u is not None and not isinstance(self.defocus_u, QuantityValue):
            self.defocus_u = QuantityValue(**as_dict(self.defocus_u))

        if self.defocus_v is not None and not isinstance(self.defocus_v, QuantityValue):
            self.defocus_v = QuantityValue(**as_dict(self.defocus_v))

        if self.astigmatism_angle is not None and not isinstance(self.astigmatism_angle, QuantityValue):
            self.astigmatism_angle = QuantityValue(**as_dict(self.astigmatism_angle))

        if self.resolution_fit_limit is not None and not isinstance(self.resolution_fit_limit, QuantityValue):
            self.resolution_fit_limit = QuantityValue(**as_dict(self.resolution_fit_limit))

        if self.ctf_quality_score is not None and not isinstance(self.ctf_quality_score, QuantityValue):
            self.ctf_quality_score = QuantityValue(**as_dict(self.ctf_quality_score))

        if self.phase_shift is not None and not isinstance(self.phase_shift, QuantityValue):
            self.phase_shift = QuantityValue(**as_dict(self.phase_shift))

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class Tomogram(Image3D):
    """
    A 3D volume reconstructed from an aligned tilt series. One tilt series can yield several, such as a raw and a
    denoised tomogram, or tomograms from its even and odd frames.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Tomogram"]
    class_class_curie: ClassVar[str] = "lambda:Tomogram"
    class_name: ClassVar[str] = "Tomogram"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Tomogram

    id: Union[str, TomogramId] = None
    file_name: str = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    tilt_series_id: Optional[Union[str, TiltSeriesId]] = None
    alignment_id: Optional[Union[str, TiltSeriesAlignmentId]] = None
    reconstruction_method: Optional[Union[str, "TomogramReconstructionMethodEnum"]] = None
    reconstruction_software: Optional[str] = None
    fiducial_alignment_status: Optional[Union[str, "FiducialAlignmentStatusEnum"]] = None
    processing: Optional[Union[str, "TomogramProcessingEnum"]] = None
    processing_software: Optional[str] = None
    ctf_corrected: Optional[Union[bool, Bool]] = None
    offset_x: Optional[Union[dict, "QuantityValue"]] = None
    offset_y: Optional[Union[dict, "QuantityValue"]] = None
    offset_z: Optional[Union[dict, "QuantityValue"]] = None
    is_author_submitted: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, TomogramId):
            self.id = TomogramId(self.id)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.tilt_series_id is not None and not isinstance(self.tilt_series_id, TiltSeriesId):
            self.tilt_series_id = TiltSeriesId(self.tilt_series_id)

        if self.alignment_id is not None and not isinstance(self.alignment_id, TiltSeriesAlignmentId):
            self.alignment_id = TiltSeriesAlignmentId(self.alignment_id)

        if self.reconstruction_method is not None and not isinstance(self.reconstruction_method, TomogramReconstructionMethodEnum):
            self.reconstruction_method = TomogramReconstructionMethodEnum(self.reconstruction_method)

        if self.reconstruction_software is not None and not isinstance(self.reconstruction_software, str):
            self.reconstruction_software = str(self.reconstruction_software)

        if self.fiducial_alignment_status is not None and not isinstance(self.fiducial_alignment_status, FiducialAlignmentStatusEnum):
            self.fiducial_alignment_status = FiducialAlignmentStatusEnum(self.fiducial_alignment_status)

        if self.processing is not None and not isinstance(self.processing, TomogramProcessingEnum):
            self.processing = TomogramProcessingEnum(self.processing)

        if self.processing_software is not None and not isinstance(self.processing_software, str):
            self.processing_software = str(self.processing_software)

        if self.ctf_corrected is not None and not isinstance(self.ctf_corrected, Bool):
            self.ctf_corrected = Bool(self.ctf_corrected)

        if self.offset_x is not None and not isinstance(self.offset_x, QuantityValue):
            self.offset_x = QuantityValue(**as_dict(self.offset_x))

        if self.offset_y is not None and not isinstance(self.offset_y, QuantityValue):
            self.offset_y = QuantityValue(**as_dict(self.offset_y))

        if self.offset_z is not None and not isinstance(self.offset_z, QuantityValue):
            self.offset_z = QuantityValue(**as_dict(self.offset_z))

        if self.is_author_submitted is not None and not isinstance(self.is_author_submitted, Bool):
            self.is_author_submitted = Bool(self.is_author_submitted)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class FTIRImage(Image):
    """
    Fourier Transform Infrared (FTIR) spectroscopy image capturing molecular composition through vibrational
    spectroscopy
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["FTIRImage"]
    class_class_curie: ClassVar[str] = "lambda:FTIRImage"
    class_name: ClassVar[str] = "FTIRImage"
    class_model_uri: ClassVar[URIRef] = LAMBDA.FTIRImage

    id: Union[str, FTIRImageId] = None
    file_name: str = None
    wavenumber_min: Optional[Union[dict, "QuantityValue"]] = None
    wavenumber_max: Optional[Union[dict, "QuantityValue"]] = None
    spectral_resolution: Optional[Union[dict, "QuantityValue"]] = None
    number_of_scans: Optional[Union[dict, "QuantityValue"]] = None
    apodization_function: Optional[str] = None
    molecular_signatures: Optional[Union[str, list[str]]] = empty_list()
    background_correction: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FTIRImageId):
            self.id = FTIRImageId(self.id)

        if self.wavenumber_min is not None and not isinstance(self.wavenumber_min, QuantityValue):
            self.wavenumber_min = QuantityValue(**as_dict(self.wavenumber_min))

        if self.wavenumber_max is not None and not isinstance(self.wavenumber_max, QuantityValue):
            self.wavenumber_max = QuantityValue(**as_dict(self.wavenumber_max))

        if self.spectral_resolution is not None and not isinstance(self.spectral_resolution, QuantityValue):
            self.spectral_resolution = QuantityValue(**as_dict(self.spectral_resolution))

        if self.number_of_scans is not None and not isinstance(self.number_of_scans, QuantityValue):
            self.number_of_scans = QuantityValue(**as_dict(self.number_of_scans))

        if self.apodization_function is not None and not isinstance(self.apodization_function, str):
            self.apodization_function = str(self.apodization_function)

        if not isinstance(self.molecular_signatures, list):
            self.molecular_signatures = [self.molecular_signatures] if self.molecular_signatures is not None else []
        self.molecular_signatures = [v if isinstance(v, str) else str(v) for v in self.molecular_signatures]

        if self.background_correction is not None and not isinstance(self.background_correction, str):
            self.background_correction = str(self.background_correction)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class FluorescenceImage(Image2D):
    """
    Fluorescence microscopy image capturing specific molecular targets through fluorescent labeling
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["FluorescenceImage"]
    class_class_curie: ClassVar[str] = "lambda:FluorescenceImage"
    class_name: ClassVar[str] = "FluorescenceImage"
    class_model_uri: ClassVar[URIRef] = LAMBDA.FluorescenceImage

    id: Union[str, FluorescenceImageId] = None
    file_name: str = None
    excitation_wavelength: Optional[Union[dict, "QuantityValue"]] = None
    emission_wavelength: Optional[Union[dict, "QuantityValue"]] = None
    excitation_filter: Optional[str] = None
    emission_filter: Optional[str] = None
    fluorophore: Optional[str] = None
    channel_name: Optional[str] = None
    laser_power: Optional[Union[dict, "QuantityValue"]] = None
    pinhole_size: Optional[Union[dict, "QuantityValue"]] = None
    quantum_yield: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FluorescenceImageId):
            self.id = FluorescenceImageId(self.id)

        if self.excitation_wavelength is not None and not isinstance(self.excitation_wavelength, QuantityValue):
            self.excitation_wavelength = QuantityValue(**as_dict(self.excitation_wavelength))

        if self.emission_wavelength is not None and not isinstance(self.emission_wavelength, QuantityValue):
            self.emission_wavelength = QuantityValue(**as_dict(self.emission_wavelength))

        if self.excitation_filter is not None and not isinstance(self.excitation_filter, str):
            self.excitation_filter = str(self.excitation_filter)

        if self.emission_filter is not None and not isinstance(self.emission_filter, str):
            self.emission_filter = str(self.emission_filter)

        if self.fluorophore is not None and not isinstance(self.fluorophore, str):
            self.fluorophore = str(self.fluorophore)

        if self.channel_name is not None and not isinstance(self.channel_name, str):
            self.channel_name = str(self.channel_name)

        if self.laser_power is not None and not isinstance(self.laser_power, QuantityValue):
            self.laser_power = QuantityValue(**as_dict(self.laser_power))

        if self.pinhole_size is not None and not isinstance(self.pinhole_size, QuantityValue):
            self.pinhole_size = QuantityValue(**as_dict(self.pinhole_size))

        if self.quantum_yield is not None and not isinstance(self.quantum_yield, QuantityValue):
            self.quantum_yield = QuantityValue(**as_dict(self.quantum_yield))

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class OpticalImage(Image2D):
    """
    Visible light optical microscopy or photography image
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["OpticalImage"]
    class_class_curie: ClassVar[str] = "lambda:OpticalImage"
    class_name: ClassVar[str] = "OpticalImage"
    class_model_uri: ClassVar[URIRef] = LAMBDA.OpticalImage

    id: Union[str, OpticalImageId] = None
    file_name: str = None
    illumination_type: Optional[Union[str, "IlluminationTypeEnum"]] = None
    magnification: Optional[Union[dict, "QuantityValue"]] = None
    numerical_aperture: Optional[Union[dict, "QuantityValue"]] = None
    color_channels: Optional[Union[str, list[str]]] = empty_list()
    white_balance: Optional[str] = None
    contrast_method: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OpticalImageId):
            self.id = OpticalImageId(self.id)

        if self.illumination_type is not None and not isinstance(self.illumination_type, IlluminationTypeEnum):
            self.illumination_type = IlluminationTypeEnum(self.illumination_type)

        if self.magnification is not None and not isinstance(self.magnification, QuantityValue):
            self.magnification = QuantityValue(**as_dict(self.magnification))

        if self.numerical_aperture is not None and not isinstance(self.numerical_aperture, QuantityValue):
            self.numerical_aperture = QuantityValue(**as_dict(self.numerical_aperture))

        if not isinstance(self.color_channels, list):
            self.color_channels = [self.color_channels] if self.color_channels is not None else []
        self.color_channels = [v if isinstance(v, str) else str(v) for v in self.color_channels]

        if self.white_balance is not None and not isinstance(self.white_balance, str):
            self.white_balance = str(self.white_balance)

        if self.contrast_method is not None and not isinstance(self.contrast_method, str):
            self.contrast_method = str(self.contrast_method)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class XRFImage(Image2D):
    """
    X-ray fluorescence (XRF) image showing elemental distribution
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["XRFImage"]
    class_class_curie: ClassVar[str] = "lambda:XRFImage"
    class_name: ClassVar[str] = "XRFImage"
    class_model_uri: ClassVar[URIRef] = LAMBDA.XRFImage

    id: Union[str, XRFImageId] = None
    file_name: str = None
    beam_energy: Optional[Union[dict, "QuantityValue"]] = None
    beam_size: Optional[Union[dict, "QuantityValue"]] = None
    dwell_time: Optional[Union[dict, "QuantityValue"]] = None
    elements_measured: Optional[Union[str, list[str]]] = empty_list()
    source_type: Optional[Union[str, "XRaySourceTypeEnum"]] = None
    detector_technology: Optional[Union[str, "DetectorTechnologyEnum"]] = None
    detector_model: Optional[str] = None
    flux: Optional[Union[dict, "QuantityValue"]] = None
    calibration_standard: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, XRFImageId):
            self.id = XRFImageId(self.id)

        if self.beam_energy is not None and not isinstance(self.beam_energy, QuantityValue):
            self.beam_energy = QuantityValue(**as_dict(self.beam_energy))

        if self.beam_size is not None and not isinstance(self.beam_size, QuantityValue):
            self.beam_size = QuantityValue(**as_dict(self.beam_size))

        if self.dwell_time is not None and not isinstance(self.dwell_time, QuantityValue):
            self.dwell_time = QuantityValue(**as_dict(self.dwell_time))

        if not isinstance(self.elements_measured, list):
            self.elements_measured = [self.elements_measured] if self.elements_measured is not None else []
        self.elements_measured = [v if isinstance(v, str) else str(v) for v in self.elements_measured]

        if self.source_type is not None and not isinstance(self.source_type, XRaySourceTypeEnum):
            self.source_type = XRaySourceTypeEnum(self.source_type)

        if self.detector_technology is not None and not isinstance(self.detector_technology, DetectorTechnologyEnum):
            self.detector_technology = DetectorTechnologyEnum(self.detector_technology)

        if self.detector_model is not None and not isinstance(self.detector_model, str):
            self.detector_model = str(self.detector_model)

        if self.flux is not None and not isinstance(self.flux, QuantityValue):
            self.flux = QuantityValue(**as_dict(self.flux))

        if self.calibration_standard is not None and not isinstance(self.calibration_standard, str):
            self.calibration_standard = str(self.calibration_standard)

        super().__post_init__(**kwargs)
        self.image_type = str(self.class_name)


@dataclass(repr=False)
class ImageFeature(AttributeGroup):
    """
    Semantic annotations describing features identified in images using controlled vocabulary terms
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ImageFeature"]
    class_class_curie: ClassVar[str] = "lambda:ImageFeature"
    class_name: ClassVar[str] = "ImageFeature"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ImageFeature

    terms: Optional[Union[dict[Union[str, OntologyTermId], Union[dict, "OntologyTerm"]], list[Union[dict, "OntologyTerm"]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="terms", slot_type=OntologyTerm, key_name="id", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SpatialAnnotation(NamedThing):
    """
    A statement that objects of one kind were located in a tomogram: what they are, how they were found, how far to
    trust it, and who did it. The geometry is elsewhere. Each AnnotationShape gives one representation (points, a
    mask, a mesh), and the shape's files hold the coordinates or voxels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SpatialAnnotation"]
    class_class_curie: ClassVar[str] = "lambda:SpatialAnnotation"
    class_name: ClassVar[str] = "SpatialAnnotation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SpatialAnnotation

    id: Union[str, SpatialAnnotationId] = None
    object_name: str = None
    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    additional_properties: Optional[Union[Union[dict, "TextValue"], list[Union[dict, "TextValue"]]]] = empty_list()
    annotated_object: Optional[Union[str, OntologyTermId]] = None
    object_description: Optional[str] = None
    object_state: Optional[str] = None
    object_count: Optional[int] = None
    sample_component_id: Optional[Union[str, SampleComponentId]] = None
    method_type: Optional[Union[str, "AnnotationMethodTypeEnum"]] = None
    method_description: Optional[str] = None
    software_name: Optional[str] = None
    workflow_id: Optional[Union[str, WorkflowRunId]] = None
    method_links: Optional[Union[Union[dict, "AnnotationMethodLink"], list[Union[dict, "AnnotationMethodLink"]]]] = empty_list()
    ground_truth_status: Optional[Union[bool, Bool]] = None
    confidence_precision: Optional[Union[dict, "QuantityValue"]] = None
    confidence_recall: Optional[Union[dict, "QuantityValue"]] = None
    ground_truth_used: Optional[str] = None
    annotation_version: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, SpatialAnnotationId):
            self.id = SpatialAnnotationId(self.id)

        if self._is_empty(self.object_name):
            self.MissingRequiredField("object_name")
        if not isinstance(self.object_name, str):
            self.object_name = str(self.object_name)

        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if not isinstance(self.additional_properties, list):
            self.additional_properties = [self.additional_properties] if self.additional_properties is not None else []
        self.additional_properties = [v if isinstance(v, TextValue) else TextValue(**as_dict(v)) for v in self.additional_properties]

        if self.annotated_object is not None and not isinstance(self.annotated_object, OntologyTermId):
            self.annotated_object = OntologyTermId(self.annotated_object)

        if self.object_description is not None and not isinstance(self.object_description, str):
            self.object_description = str(self.object_description)

        if self.object_state is not None and not isinstance(self.object_state, str):
            self.object_state = str(self.object_state)

        if self.object_count is not None and not isinstance(self.object_count, int):
            self.object_count = int(self.object_count)

        if self.sample_component_id is not None and not isinstance(self.sample_component_id, SampleComponentId):
            self.sample_component_id = SampleComponentId(self.sample_component_id)

        if self.method_type is not None and not isinstance(self.method_type, AnnotationMethodTypeEnum):
            self.method_type = AnnotationMethodTypeEnum(self.method_type)

        if self.method_description is not None and not isinstance(self.method_description, str):
            self.method_description = str(self.method_description)

        if self.software_name is not None and not isinstance(self.software_name, str):
            self.software_name = str(self.software_name)

        if self.workflow_id is not None and not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if not isinstance(self.method_links, list):
            self.method_links = [self.method_links] if self.method_links is not None else []
        self.method_links = [v if isinstance(v, AnnotationMethodLink) else AnnotationMethodLink(**as_dict(v)) for v in self.method_links]

        if self.ground_truth_status is not None and not isinstance(self.ground_truth_status, Bool):
            self.ground_truth_status = Bool(self.ground_truth_status)

        if self.confidence_precision is not None and not isinstance(self.confidence_precision, QuantityValue):
            self.confidence_precision = QuantityValue(**as_dict(self.confidence_precision))

        if self.confidence_recall is not None and not isinstance(self.confidence_recall, QuantityValue):
            self.confidence_recall = QuantityValue(**as_dict(self.confidence_recall))

        if self.ground_truth_used is not None and not isinstance(self.ground_truth_used, str):
            self.ground_truth_used = str(self.ground_truth_used)

        if self.annotation_version is not None and not isinstance(self.annotation_version, str):
            self.annotation_version = str(self.annotation_version)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnnotationMethodLink(AttributeGroup):
    """
    A link to a resource for an annotation method: its code, trained model, documentation or website
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["AnnotationMethodLink"]
    class_class_curie: ClassVar[str] = "lambda:AnnotationMethodLink"
    class_name: ClassVar[str] = "AnnotationMethodLink"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AnnotationMethodLink

    link_url: Union[str, URI] = None
    link_type: Optional[Union[str, "AnnotationMethodLinkTypeEnum"]] = None
    link_name: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.link_url):
            self.MissingRequiredField("link_url")
        if not isinstance(self.link_url, URI):
            self.link_url = URI(self.link_url)

        if self.link_type is not None and not isinstance(self.link_type, AnnotationMethodLinkTypeEnum):
            self.link_type = AnnotationMethodLinkTypeEnum(self.link_type)

        if self.link_name is not None and not isinstance(self.link_name, str):
            self.link_name = str(self.link_name)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnnotationShape(NamedThing):
    """
    One geometric representation of a spatial annotation. An annotation can have several, such as the same ribosomes
    as oriented points and as an instance mask. The coordinates or voxels are in the files linked by
    AnnotationShapeFileAssociation.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["AnnotationShape"]
    class_class_curie: ClassVar[str] = "lambda:AnnotationShape"
    class_name: ClassVar[str] = "AnnotationShape"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AnnotationShape

    id: Union[str, AnnotationShapeId] = None
    annotation_id: Union[str, SpatialAnnotationId] = None
    shape_type: Union[str, "AnnotationShapeTypeEnum"] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AnnotationShapeId):
            self.id = AnnotationShapeId(self.id)

        if self._is_empty(self.annotation_id):
            self.MissingRequiredField("annotation_id")
        if not isinstance(self.annotation_id, SpatialAnnotationId):
            self.annotation_id = SpatialAnnotationId(self.annotation_id)

        if self._is_empty(self.shape_type):
            self.MissingRequiredField("shape_type")
        if not isinstance(self.shape_type, AnnotationShapeTypeEnum):
            self.shape_type = AnnotationShapeTypeEnum(self.shape_type)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OntologyTerm(NamedThing):
    """
    A term from a controlled vocabulary or ontology
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["OntologyTerm"]
    class_class_curie: ClassVar[str] = "lambda:OntologyTerm"
    class_name: ClassVar[str] = "OntologyTerm"
    class_model_uri: ClassVar[URIRef] = LAMBDA.OntologyTerm

    id: Union[str, OntologyTermId] = None
    terms: Optional[Union[dict[Union[str, OntologyTermId], Union[dict, "OntologyTerm"]], list[Union[dict, "OntologyTerm"]]]] = empty_dict()
    label: Optional[str] = None
    definition: Optional[str] = None
    ontology: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OntologyTermId):
            self.id = OntologyTermId(self.id)

        self._normalize_inlined_as_list(slot_name="terms", slot_type=OntologyTerm, key_name="id", keyed=True)

        if self.label is not None and not isinstance(self.label, str):
            self.label = str(self.label)

        if self.definition is not None and not isinstance(self.definition, str):
            self.definition = str(self.definition)

        if self.ontology is not None and not isinstance(self.ontology, str):
            self.ontology = str(self.ontology)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MolecularComposition(AttributeGroup):
    """
    Molecular composition of a sample
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["MolecularComposition"]
    class_class_curie: ClassVar[str] = "lambda:MolecularComposition"
    class_name: ClassVar[str] = "MolecularComposition"
    class_model_uri: ClassVar[URIRef] = LAMBDA.MolecularComposition

    sequences: Optional[Union[str, list[str]]] = empty_list()
    modifications: Optional[Union[str, list[str]]] = empty_list()
    ligands: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.sequences, list):
            self.sequences = [self.sequences] if self.sequences is not None else []
        self.sequences = [v if isinstance(v, str) else str(v) for v in self.sequences]

        if not isinstance(self.modifications, list):
            self.modifications = [self.modifications] if self.modifications is not None else []
        self.modifications = [v if isinstance(v, str) else str(v) for v in self.modifications]

        if not isinstance(self.ligands, list):
            self.ligands = [self.ligands] if self.ligands is not None else []
        self.ligands = [v if isinstance(v, str) else str(v) for v in self.ligands]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BufferComposition(AttributeGroup):
    """
    Buffer composition for sample storage
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["BufferComposition"]
    class_class_curie: ClassVar[str] = "lambda:BufferComposition"
    class_name: ClassVar[str] = "BufferComposition"
    class_model_uri: ClassVar[URIRef] = LAMBDA.BufferComposition

    ph: Optional[Union[dict, "QuantityValue"]] = None
    components: Optional[Union[str, list[str]]] = empty_list()
    additives: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.ph is not None and not isinstance(self.ph, QuantityValue):
            self.ph = QuantityValue(**as_dict(self.ph))

        if not isinstance(self.components, list):
            self.components = [self.components] if self.components is not None else []
        self.components = [v if isinstance(v, str) else str(v) for v in self.components]

        if not isinstance(self.additives, list):
            self.additives = [self.additives] if self.additives is not None else []
        self.additives = [v if isinstance(v, str) else str(v) for v in self.additives]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StorageConditions(AttributeGroup):
    """
    Storage conditions for samples
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StorageConditions"]
    class_class_curie: ClassVar[str] = "lambda:StorageConditions"
    class_name: ClassVar[str] = "StorageConditions"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StorageConditions

    temperature: Optional[Union[dict, "QuantityValue"]] = None
    duration: Optional[str] = None
    atmosphere: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.temperature is not None and not isinstance(self.temperature, QuantityValue):
            self.temperature = QuantityValue(**as_dict(self.temperature))

        if self.duration is not None and not isinstance(self.duration, str):
            self.duration = str(self.duration)

        if self.atmosphere is not None and not isinstance(self.atmosphere, str):
            self.atmosphere = str(self.atmosphere)

        super().__post_init__(**kwargs)


class TechniqueSpecificPreparation(AttributeGroup):
    """
    Base class for technique-specific preparation details
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["TechniqueSpecificPreparation"]
    class_class_curie: ClassVar[str] = "lambda:TechniqueSpecificPreparation"
    class_name: ClassVar[str] = "TechniqueSpecificPreparation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TechniqueSpecificPreparation


@dataclass(repr=False)
class CryoEMPreparation(TechniqueSpecificPreparation):
    """
    Cryo-EM specific sample preparation
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["CryoEMPreparation"]
    class_class_curie: ClassVar[str] = "lambda:CryoEMPreparation"
    class_name: ClassVar[str] = "CryoEMPreparation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.CryoEMPreparation

    grid_type: Optional[Union[str, "GridTypeEnum"]] = None
    support_film: Optional[str] = None
    hole_size: Optional[Union[dict, "QuantityValue"]] = None
    vitrification_method: Optional[Union[str, "VitrificationMethodEnum"]] = None
    blot_time: Optional[Union[dict, "QuantityValue"]] = None
    blot_force: Optional[Union[dict, "QuantityValue"]] = None
    humidity_percentage: Optional[Union[dict, "QuantityValue"]] = None
    chamber_temperature: Optional[Union[dict, "QuantityValue"]] = None
    grid_material: Optional[Union[str, "GridMaterialEnum"]] = None
    glow_discharge_applied: Optional[Union[bool, Bool]] = None
    glow_discharge_time: Optional[Union[dict, "QuantityValue"]] = None
    glow_discharge_current: Optional[Union[dict, "QuantityValue"]] = None
    glow_discharge_atmosphere: Optional[str] = None
    glow_discharge_pressure: Optional[Union[dict, "QuantityValue"]] = None
    vitrification_instrument: Optional[str] = None
    blot_number: Optional[Union[dict, "QuantityValue"]] = None
    wait_time: Optional[Union[dict, "QuantityValue"]] = None
    blotter_height: Optional[Union[dict, "QuantityValue"]] = None
    blotter_setting: Optional[Union[dict, "QuantityValue"]] = None
    sample_applied_volume: Optional[Union[dict, "QuantityValue"]] = None
    ethane_temperature: Optional[Union[dict, "QuantityValue"]] = None
    plasma_treatment: Optional[str] = None
    cryogen: Optional[str] = None
    stain_material: Optional[str] = None
    stain_type: Optional[str] = None
    embedding_material: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.grid_type is not None and not isinstance(self.grid_type, GridTypeEnum):
            self.grid_type = GridTypeEnum(self.grid_type)

        if self.support_film is not None and not isinstance(self.support_film, str):
            self.support_film = str(self.support_film)

        if self.hole_size is not None and not isinstance(self.hole_size, QuantityValue):
            self.hole_size = QuantityValue(**as_dict(self.hole_size))

        if self.vitrification_method is not None and not isinstance(self.vitrification_method, VitrificationMethodEnum):
            self.vitrification_method = VitrificationMethodEnum(self.vitrification_method)

        if self.blot_time is not None and not isinstance(self.blot_time, QuantityValue):
            self.blot_time = QuantityValue(**as_dict(self.blot_time))

        if self.blot_force is not None and not isinstance(self.blot_force, QuantityValue):
            self.blot_force = QuantityValue(**as_dict(self.blot_force))

        if self.humidity_percentage is not None and not isinstance(self.humidity_percentage, QuantityValue):
            self.humidity_percentage = QuantityValue(**as_dict(self.humidity_percentage))

        if self.chamber_temperature is not None and not isinstance(self.chamber_temperature, QuantityValue):
            self.chamber_temperature = QuantityValue(**as_dict(self.chamber_temperature))

        if self.grid_material is not None and not isinstance(self.grid_material, GridMaterialEnum):
            self.grid_material = GridMaterialEnum(self.grid_material)

        if self.glow_discharge_applied is not None and not isinstance(self.glow_discharge_applied, Bool):
            self.glow_discharge_applied = Bool(self.glow_discharge_applied)

        if self.glow_discharge_time is not None and not isinstance(self.glow_discharge_time, QuantityValue):
            self.glow_discharge_time = QuantityValue(**as_dict(self.glow_discharge_time))

        if self.glow_discharge_current is not None and not isinstance(self.glow_discharge_current, QuantityValue):
            self.glow_discharge_current = QuantityValue(**as_dict(self.glow_discharge_current))

        if self.glow_discharge_atmosphere is not None and not isinstance(self.glow_discharge_atmosphere, str):
            self.glow_discharge_atmosphere = str(self.glow_discharge_atmosphere)

        if self.glow_discharge_pressure is not None and not isinstance(self.glow_discharge_pressure, QuantityValue):
            self.glow_discharge_pressure = QuantityValue(**as_dict(self.glow_discharge_pressure))

        if self.vitrification_instrument is not None and not isinstance(self.vitrification_instrument, str):
            self.vitrification_instrument = str(self.vitrification_instrument)

        if self.blot_number is not None and not isinstance(self.blot_number, QuantityValue):
            self.blot_number = QuantityValue(**as_dict(self.blot_number))

        if self.wait_time is not None and not isinstance(self.wait_time, QuantityValue):
            self.wait_time = QuantityValue(**as_dict(self.wait_time))

        if self.blotter_height is not None and not isinstance(self.blotter_height, QuantityValue):
            self.blotter_height = QuantityValue(**as_dict(self.blotter_height))

        if self.blotter_setting is not None and not isinstance(self.blotter_setting, QuantityValue):
            self.blotter_setting = QuantityValue(**as_dict(self.blotter_setting))

        if self.sample_applied_volume is not None and not isinstance(self.sample_applied_volume, QuantityValue):
            self.sample_applied_volume = QuantityValue(**as_dict(self.sample_applied_volume))

        if self.ethane_temperature is not None and not isinstance(self.ethane_temperature, QuantityValue):
            self.ethane_temperature = QuantityValue(**as_dict(self.ethane_temperature))

        if self.plasma_treatment is not None and not isinstance(self.plasma_treatment, str):
            self.plasma_treatment = str(self.plasma_treatment)

        if self.cryogen is not None and not isinstance(self.cryogen, str):
            self.cryogen = str(self.cryogen)

        if self.stain_material is not None and not isinstance(self.stain_material, str):
            self.stain_material = str(self.stain_material)

        if self.stain_type is not None and not isinstance(self.stain_type, str):
            self.stain_type = str(self.stain_type)

        if self.embedding_material is not None and not isinstance(self.embedding_material, str):
            self.embedding_material = str(self.embedding_material)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CrystallizationConditions(AttributeGroup):
    """
    Crystal growth conditions for X-ray crystallography (NSLS2 Crystallization mapping)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["CrystallizationConditions"]
    class_class_curie: ClassVar[str] = "lambda:CrystallizationConditions"
    class_name: ClassVar[str] = "CrystallizationConditions"
    class_model_uri: ClassVar[URIRef] = LAMBDA.CrystallizationConditions

    method: Optional[Union[str, "CrystallizationMethodEnum"]] = None
    crystallization_conditions: Optional[str] = None
    drop_volume: Optional[Union[dict, "QuantityValue"]] = None
    protein_concentration: Optional[Union[dict, "QuantityValue"]] = None
    crystal_size_um: Optional[str] = None
    cryo_protectant: Optional[str] = None
    crystal_id: Optional[str] = None
    screen_name: Optional[str] = None
    temperature_c: Optional[Union[dict, "QuantityValue"]] = None
    drop_ratio_protein_to_reservoir: Optional[str] = None
    reservoir_volume_ul: Optional[Union[dict, "QuantityValue"]] = None
    seeding_type: Optional[str] = None
    seed_stock_dilution: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.method is not None and not isinstance(self.method, CrystallizationMethodEnum):
            self.method = CrystallizationMethodEnum(self.method)

        if self.crystallization_conditions is not None and not isinstance(self.crystallization_conditions, str):
            self.crystallization_conditions = str(self.crystallization_conditions)

        if self.drop_volume is not None and not isinstance(self.drop_volume, QuantityValue):
            self.drop_volume = QuantityValue(**as_dict(self.drop_volume))

        if self.protein_concentration is not None and not isinstance(self.protein_concentration, QuantityValue):
            self.protein_concentration = QuantityValue(**as_dict(self.protein_concentration))

        if self.crystal_size_um is not None and not isinstance(self.crystal_size_um, str):
            self.crystal_size_um = str(self.crystal_size_um)

        if self.cryo_protectant is not None and not isinstance(self.cryo_protectant, str):
            self.cryo_protectant = str(self.cryo_protectant)

        if self.crystal_id is not None and not isinstance(self.crystal_id, str):
            self.crystal_id = str(self.crystal_id)

        if self.screen_name is not None and not isinstance(self.screen_name, str):
            self.screen_name = str(self.screen_name)

        if self.temperature_c is not None and not isinstance(self.temperature_c, QuantityValue):
            self.temperature_c = QuantityValue(**as_dict(self.temperature_c))

        if self.drop_ratio_protein_to_reservoir is not None and not isinstance(self.drop_ratio_protein_to_reservoir, str):
            self.drop_ratio_protein_to_reservoir = str(self.drop_ratio_protein_to_reservoir)

        if self.reservoir_volume_ul is not None and not isinstance(self.reservoir_volume_ul, QuantityValue):
            self.reservoir_volume_ul = QuantityValue(**as_dict(self.reservoir_volume_ul))

        if self.seeding_type is not None and not isinstance(self.seeding_type, str):
            self.seeding_type = str(self.seeding_type)

        if self.seed_stock_dilution is not None and not isinstance(self.seed_stock_dilution, str):
            self.seed_stock_dilution = str(self.seed_stock_dilution)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class XRayPreparation(TechniqueSpecificPreparation):
    """
    X-ray crystallography specific preparation
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["XRayPreparation"]
    class_class_curie: ClassVar[str] = "lambda:XRayPreparation"
    class_name: ClassVar[str] = "XRayPreparation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.XRayPreparation

    protein_concentration_mg_per_ml: Optional[Union[dict, "QuantityValue"]] = None
    protein_buffer: Optional[str] = None
    additives: Optional[str] = None
    crystallization_method: Optional[Union[str, "CrystallizationMethodEnum"]] = None
    crystallization_conditions: Optional[Union[dict, CrystallizationConditions]] = None
    screen_name: Optional[str] = None
    temperature_c: Optional[Union[dict, "QuantityValue"]] = None
    drop_ratio_protein_to_reservoir: Optional[str] = None
    drop_volume_nl: Optional[Union[dict, "QuantityValue"]] = None
    reservoir_volume_ul: Optional[Union[dict, "QuantityValue"]] = None
    seeding_type: Optional[str] = None
    seed_stock_dilution: Optional[str] = None
    initial_hit_condition: Optional[str] = None
    optimization_strategy: Optional[str] = None
    optimized_condition: Optional[str] = None
    crystal_size_um: Optional[str] = None
    cryoprotectant: Optional[str] = None
    cryoprotectant_concentration: Optional[Union[dict, "QuantityValue"]] = None
    soak_compound: Optional[str] = None
    soak_conditions: Optional[str] = None
    mounting_method: Optional[str] = None
    flash_cooling_method: Optional[str] = None
    crystal_notes: Optional[str] = None
    loop_size: Optional[Union[dict, "QuantityValue"]] = None
    mounting_temperature: Optional[Union[dict, "QuantityValue"]] = None
    crystallization_ph: Optional[float] = None
    matthews_coefficient: Optional[Union[dict, "QuantityValue"]] = None
    solvent_content_percent: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.protein_concentration_mg_per_ml is not None and not isinstance(self.protein_concentration_mg_per_ml, QuantityValue):
            self.protein_concentration_mg_per_ml = QuantityValue(**as_dict(self.protein_concentration_mg_per_ml))

        if self.protein_buffer is not None and not isinstance(self.protein_buffer, str):
            self.protein_buffer = str(self.protein_buffer)

        if self.additives is not None and not isinstance(self.additives, str):
            self.additives = str(self.additives)

        if self.crystallization_method is not None and not isinstance(self.crystallization_method, CrystallizationMethodEnum):
            self.crystallization_method = CrystallizationMethodEnum(self.crystallization_method)

        if self.crystallization_conditions is not None and not isinstance(self.crystallization_conditions, CrystallizationConditions):
            self.crystallization_conditions = CrystallizationConditions(**as_dict(self.crystallization_conditions))

        if self.screen_name is not None and not isinstance(self.screen_name, str):
            self.screen_name = str(self.screen_name)

        if self.temperature_c is not None and not isinstance(self.temperature_c, QuantityValue):
            self.temperature_c = QuantityValue(**as_dict(self.temperature_c))

        if self.drop_ratio_protein_to_reservoir is not None and not isinstance(self.drop_ratio_protein_to_reservoir, str):
            self.drop_ratio_protein_to_reservoir = str(self.drop_ratio_protein_to_reservoir)

        if self.drop_volume_nl is not None and not isinstance(self.drop_volume_nl, QuantityValue):
            self.drop_volume_nl = QuantityValue(**as_dict(self.drop_volume_nl))

        if self.reservoir_volume_ul is not None and not isinstance(self.reservoir_volume_ul, QuantityValue):
            self.reservoir_volume_ul = QuantityValue(**as_dict(self.reservoir_volume_ul))

        if self.seeding_type is not None and not isinstance(self.seeding_type, str):
            self.seeding_type = str(self.seeding_type)

        if self.seed_stock_dilution is not None and not isinstance(self.seed_stock_dilution, str):
            self.seed_stock_dilution = str(self.seed_stock_dilution)

        if self.initial_hit_condition is not None and not isinstance(self.initial_hit_condition, str):
            self.initial_hit_condition = str(self.initial_hit_condition)

        if self.optimization_strategy is not None and not isinstance(self.optimization_strategy, str):
            self.optimization_strategy = str(self.optimization_strategy)

        if self.optimized_condition is not None and not isinstance(self.optimized_condition, str):
            self.optimized_condition = str(self.optimized_condition)

        if self.crystal_size_um is not None and not isinstance(self.crystal_size_um, str):
            self.crystal_size_um = str(self.crystal_size_um)

        if self.cryoprotectant is not None and not isinstance(self.cryoprotectant, str):
            self.cryoprotectant = str(self.cryoprotectant)

        if self.cryoprotectant_concentration is not None and not isinstance(self.cryoprotectant_concentration, QuantityValue):
            self.cryoprotectant_concentration = QuantityValue(**as_dict(self.cryoprotectant_concentration))

        if self.soak_compound is not None and not isinstance(self.soak_compound, str):
            self.soak_compound = str(self.soak_compound)

        if self.soak_conditions is not None and not isinstance(self.soak_conditions, str):
            self.soak_conditions = str(self.soak_conditions)

        if self.mounting_method is not None and not isinstance(self.mounting_method, str):
            self.mounting_method = str(self.mounting_method)

        if self.flash_cooling_method is not None and not isinstance(self.flash_cooling_method, str):
            self.flash_cooling_method = str(self.flash_cooling_method)

        if self.crystal_notes is not None and not isinstance(self.crystal_notes, str):
            self.crystal_notes = str(self.crystal_notes)

        if self.loop_size is not None and not isinstance(self.loop_size, QuantityValue):
            self.loop_size = QuantityValue(**as_dict(self.loop_size))

        if self.mounting_temperature is not None and not isinstance(self.mounting_temperature, QuantityValue):
            self.mounting_temperature = QuantityValue(**as_dict(self.mounting_temperature))

        if self.crystallization_ph is not None and not isinstance(self.crystallization_ph, float):
            self.crystallization_ph = float(self.crystallization_ph)

        if self.matthews_coefficient is not None and not isinstance(self.matthews_coefficient, QuantityValue):
            self.matthews_coefficient = QuantityValue(**as_dict(self.matthews_coefficient))

        if self.solvent_content_percent is not None and not isinstance(self.solvent_content_percent, float):
            self.solvent_content_percent = float(self.solvent_content_percent)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SAXSPreparation(TechniqueSpecificPreparation):
    """
    SAXS/WAXS specific preparation
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SAXSPreparation"]
    class_class_curie: ClassVar[str] = "lambda:SAXSPreparation"
    class_name: ClassVar[str] = "SAXSPreparation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SAXSPreparation

    concentration_series: Optional[Union[dict, "QuantityValue"]] = None
    buffer_matching_protocol: Optional[str] = None
    sample_cell_type: Optional[str] = None
    cell_path_length: Optional[Union[dict, "QuantityValue"]] = None
    temperature_control: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.concentration_series is not None and not isinstance(self.concentration_series, QuantityValue):
            self.concentration_series = QuantityValue(**as_dict(self.concentration_series))

        if self.buffer_matching_protocol is not None and not isinstance(self.buffer_matching_protocol, str):
            self.buffer_matching_protocol = str(self.buffer_matching_protocol)

        if self.sample_cell_type is not None and not isinstance(self.sample_cell_type, str):
            self.sample_cell_type = str(self.sample_cell_type)

        if self.cell_path_length is not None and not isinstance(self.cell_path_length, QuantityValue):
            self.cell_path_length = QuantityValue(**as_dict(self.cell_path_length))

        if self.temperature_control is not None and not isinstance(self.temperature_control, str):
            self.temperature_control = str(self.temperature_control)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExperimentalConditions(AttributeGroup):
    """
    Environmental and experimental conditions
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ExperimentalConditions"]
    class_class_curie: ClassVar[str] = "lambda:ExperimentalConditions"
    class_name: ClassVar[str] = "ExperimentalConditions"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ExperimentalConditions

    temperature: Optional[Union[dict, "QuantityValue"]] = None
    humidity: Optional[Union[dict, "QuantityValue"]] = None
    pressure: Optional[Union[dict, "QuantityValue"]] = None
    atmosphere: Optional[str] = None
    beam_energy: Optional[Union[dict, "QuantityValue"]] = None
    exposure_time: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.temperature is not None and not isinstance(self.temperature, QuantityValue):
            self.temperature = QuantityValue(**as_dict(self.temperature))

        if self.humidity is not None and not isinstance(self.humidity, QuantityValue):
            self.humidity = QuantityValue(**as_dict(self.humidity))

        if self.pressure is not None and not isinstance(self.pressure, QuantityValue):
            self.pressure = QuantityValue(**as_dict(self.pressure))

        if self.atmosphere is not None and not isinstance(self.atmosphere, str):
            self.atmosphere = str(self.atmosphere)

        if self.beam_energy is not None and not isinstance(self.beam_energy, QuantityValue):
            self.beam_energy = QuantityValue(**as_dict(self.beam_energy))

        if self.exposure_time is not None and not isinstance(self.exposure_time, QuantityValue):
            self.exposure_time = QuantityValue(**as_dict(self.exposure_time))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DataCollectionStrategy(AttributeGroup):
    """
    Strategy for data collection
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["DataCollectionStrategy"]
    class_class_curie: ClassVar[str] = "lambda:DataCollectionStrategy"
    class_name: ClassVar[str] = "DataCollectionStrategy"
    class_model_uri: ClassVar[URIRef] = LAMBDA.DataCollectionStrategy

    collection_mode: Optional[Union[str, "CollectionModeEnum"]] = None
    total_frames: Optional[Union[dict, "QuantityValue"]] = None
    frame_rate: Optional[Union[dict, "QuantityValue"]] = None
    total_dose: Optional[Union[dict, "QuantityValue"]] = None
    dose_per_frame: Optional[Union[dict, "QuantityValue"]] = None
    wavelength_a: Optional[Union[dict, "QuantityValue"]] = None
    detector_mode: Optional[Union[str, "DetectorModeEnum"]] = None
    pixel_size_calibrated: Optional[Union[dict, "QuantityValue"]] = None
    detector_distance_mm: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_x_px: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_y_px: Optional[Union[dict, "QuantityValue"]] = None
    beam_center_pixels: Optional[Union[dict, "BeamCenterPixels"]] = None
    beam_size_um: Optional[Union[dict, "QuantityValue"]] = None
    energy: Optional[Union[dict, "QuantityValue"]] = None
    flux_photons_per_s: Optional[Union[dict, "QuantityValue"]] = None
    transmission_percent: Optional[Union[dict, "QuantityValue"]] = None
    attenuator: Optional[str] = None
    temperature_k: Optional[Union[dict, "QuantityValue"]] = None
    oscillation_per_image_deg: Optional[Union[dict, "QuantityValue"]] = None
    sweep_start: Optional[Union[dict, "QuantityValue"]] = None
    sweep_end: Optional[Union[dict, "QuantityValue"]] = None
    total_rotation_deg: Optional[Union[dict, "QuantityValue"]] = None
    exposure_time: Optional[Union[dict, "QuantityValue"]] = None
    strategy_notes: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.collection_mode is not None and not isinstance(self.collection_mode, CollectionModeEnum):
            self.collection_mode = CollectionModeEnum(self.collection_mode)

        if self.total_frames is not None and not isinstance(self.total_frames, QuantityValue):
            self.total_frames = QuantityValue(**as_dict(self.total_frames))

        if self.frame_rate is not None and not isinstance(self.frame_rate, QuantityValue):
            self.frame_rate = QuantityValue(**as_dict(self.frame_rate))

        if self.total_dose is not None and not isinstance(self.total_dose, QuantityValue):
            self.total_dose = QuantityValue(**as_dict(self.total_dose))

        if self.dose_per_frame is not None and not isinstance(self.dose_per_frame, QuantityValue):
            self.dose_per_frame = QuantityValue(**as_dict(self.dose_per_frame))

        if self.wavelength_a is not None and not isinstance(self.wavelength_a, QuantityValue):
            self.wavelength_a = QuantityValue(**as_dict(self.wavelength_a))

        if self.detector_mode is not None and not isinstance(self.detector_mode, DetectorModeEnum):
            self.detector_mode = DetectorModeEnum(self.detector_mode)

        if self.pixel_size_calibrated is not None and not isinstance(self.pixel_size_calibrated, QuantityValue):
            self.pixel_size_calibrated = QuantityValue(**as_dict(self.pixel_size_calibrated))

        if self.detector_distance_mm is not None and not isinstance(self.detector_distance_mm, QuantityValue):
            self.detector_distance_mm = QuantityValue(**as_dict(self.detector_distance_mm))

        if self.beam_center_x_px is not None and not isinstance(self.beam_center_x_px, QuantityValue):
            self.beam_center_x_px = QuantityValue(**as_dict(self.beam_center_x_px))

        if self.beam_center_y_px is not None and not isinstance(self.beam_center_y_px, QuantityValue):
            self.beam_center_y_px = QuantityValue(**as_dict(self.beam_center_y_px))

        if self.beam_center_pixels is not None and not isinstance(self.beam_center_pixels, BeamCenterPixels):
            self.beam_center_pixels = BeamCenterPixels(**as_dict(self.beam_center_pixels))

        if self.beam_size_um is not None and not isinstance(self.beam_size_um, QuantityValue):
            self.beam_size_um = QuantityValue(**as_dict(self.beam_size_um))

        if self.energy is not None and not isinstance(self.energy, QuantityValue):
            self.energy = QuantityValue(**as_dict(self.energy))

        if self.flux_photons_per_s is not None and not isinstance(self.flux_photons_per_s, QuantityValue):
            self.flux_photons_per_s = QuantityValue(**as_dict(self.flux_photons_per_s))

        if self.transmission_percent is not None and not isinstance(self.transmission_percent, QuantityValue):
            self.transmission_percent = QuantityValue(**as_dict(self.transmission_percent))

        if self.attenuator is not None and not isinstance(self.attenuator, str):
            self.attenuator = str(self.attenuator)

        if self.temperature_k is not None and not isinstance(self.temperature_k, QuantityValue):
            self.temperature_k = QuantityValue(**as_dict(self.temperature_k))

        if self.oscillation_per_image_deg is not None and not isinstance(self.oscillation_per_image_deg, QuantityValue):
            self.oscillation_per_image_deg = QuantityValue(**as_dict(self.oscillation_per_image_deg))

        if self.sweep_start is not None and not isinstance(self.sweep_start, QuantityValue):
            self.sweep_start = QuantityValue(**as_dict(self.sweep_start))

        if self.sweep_end is not None and not isinstance(self.sweep_end, QuantityValue):
            self.sweep_end = QuantityValue(**as_dict(self.sweep_end))

        if self.total_rotation_deg is not None and not isinstance(self.total_rotation_deg, QuantityValue):
            self.total_rotation_deg = QuantityValue(**as_dict(self.total_rotation_deg))

        if self.exposure_time is not None and not isinstance(self.exposure_time, QuantityValue):
            self.exposure_time = QuantityValue(**as_dict(self.exposure_time))

        if self.strategy_notes is not None and not isinstance(self.strategy_notes, str):
            self.strategy_notes = str(self.strategy_notes)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BeamCenterPixels(AttributeGroup):
    """
    Combined beam center coordinates in detector pixel units
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["BeamCenterPixels"]
    class_class_curie: ClassVar[str] = "lambda:BeamCenterPixels"
    class_name: ClassVar[str] = "BeamCenterPixels"
    class_model_uri: ClassVar[URIRef] = LAMBDA.BeamCenterPixels

    xbeam: Optional[Union[dict, "QuantityValue"]] = None
    ybeam: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.xbeam is not None and not isinstance(self.xbeam, QuantityValue):
            self.xbeam = QuantityValue(**as_dict(self.xbeam))

        if self.ybeam is not None and not isinstance(self.ybeam, QuantityValue):
            self.ybeam = QuantityValue(**as_dict(self.ybeam))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QualityMetrics(AttributeGroup):
    """
    Quality metrics for experiments
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["QualityMetrics"]
    class_class_curie: ClassVar[str] = "lambda:QualityMetrics"
    class_name: ClassVar[str] = "QualityMetrics"
    class_model_uri: ClassVar[URIRef] = LAMBDA.QualityMetrics

    resolution: Optional[Union[dict, "QuantityValue"]] = None
    resolution_high_shell_a: Optional[Union[dict, "QuantityValue"]] = None
    resolution_low_a: Optional[Union[dict, "QuantityValue"]] = None
    completeness: Optional[Union[dict, "QuantityValue"]] = None
    completeness_high_res_shell_percent: Optional[Union[dict, "QuantityValue"]] = None
    signal_to_noise: Optional[Union[dict, "QuantityValue"]] = None
    mean_i_over_sigma_i: Optional[Union[dict, "QuantityValue"]] = None
    space_group: Optional[str] = None
    unit_cell_a: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_b: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_c: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_alpha: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_beta: Optional[Union[dict, "QuantityValue"]] = None
    unit_cell_gamma: Optional[Union[dict, "QuantityValue"]] = None
    multiplicity: Optional[Union[dict, "QuantityValue"]] = None
    cc_half: Optional[Union[dict, "QuantityValue"]] = None
    r_merge: Optional[Union[dict, "QuantityValue"]] = None
    r_pim: Optional[Union[dict, "QuantityValue"]] = None
    wilson_b_factor_a2: Optional[Union[dict, "QuantityValue"]] = None
    anomalous_used: Optional[Union[bool, Bool]] = None
    anom_corr: Optional[Union[dict, "QuantityValue"]] = None
    anom_sig_ano: Optional[Union[dict, "QuantityValue"]] = None
    r_work: Optional[Union[dict, "QuantityValue"]] = None
    r_free: Optional[Union[dict, "QuantityValue"]] = None
    ramachandran_favored_percent: Optional[Union[dict, "QuantityValue"]] = None
    ramachandran_outliers_percent: Optional[Union[dict, "QuantityValue"]] = None
    clashscore: Optional[Union[dict, "QuantityValue"]] = None
    molprobity_score: Optional[Union[dict, "QuantityValue"]] = None
    average_b_factor_a2: Optional[Union[dict, "QuantityValue"]] = None
    i_zero: Optional[Union[dict, "QuantityValue"]] = None
    rg: Optional[Union[dict, "QuantityValue"]] = None
    grid_quality: Optional[Union[dict, "CryoEMQualityMetrics"]] = None
    r_factor: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.resolution is not None and not isinstance(self.resolution, QuantityValue):
            self.resolution = QuantityValue(**as_dict(self.resolution))

        if self.resolution_high_shell_a is not None and not isinstance(self.resolution_high_shell_a, QuantityValue):
            self.resolution_high_shell_a = QuantityValue(**as_dict(self.resolution_high_shell_a))

        if self.resolution_low_a is not None and not isinstance(self.resolution_low_a, QuantityValue):
            self.resolution_low_a = QuantityValue(**as_dict(self.resolution_low_a))

        if self.completeness is not None and not isinstance(self.completeness, QuantityValue):
            self.completeness = QuantityValue(**as_dict(self.completeness))

        if self.completeness_high_res_shell_percent is not None and not isinstance(self.completeness_high_res_shell_percent, QuantityValue):
            self.completeness_high_res_shell_percent = QuantityValue(**as_dict(self.completeness_high_res_shell_percent))

        if self.signal_to_noise is not None and not isinstance(self.signal_to_noise, QuantityValue):
            self.signal_to_noise = QuantityValue(**as_dict(self.signal_to_noise))

        if self.mean_i_over_sigma_i is not None and not isinstance(self.mean_i_over_sigma_i, QuantityValue):
            self.mean_i_over_sigma_i = QuantityValue(**as_dict(self.mean_i_over_sigma_i))

        if self.space_group is not None and not isinstance(self.space_group, str):
            self.space_group = str(self.space_group)

        if self.unit_cell_a is not None and not isinstance(self.unit_cell_a, QuantityValue):
            self.unit_cell_a = QuantityValue(**as_dict(self.unit_cell_a))

        if self.unit_cell_b is not None and not isinstance(self.unit_cell_b, QuantityValue):
            self.unit_cell_b = QuantityValue(**as_dict(self.unit_cell_b))

        if self.unit_cell_c is not None and not isinstance(self.unit_cell_c, QuantityValue):
            self.unit_cell_c = QuantityValue(**as_dict(self.unit_cell_c))

        if self.unit_cell_alpha is not None and not isinstance(self.unit_cell_alpha, QuantityValue):
            self.unit_cell_alpha = QuantityValue(**as_dict(self.unit_cell_alpha))

        if self.unit_cell_beta is not None and not isinstance(self.unit_cell_beta, QuantityValue):
            self.unit_cell_beta = QuantityValue(**as_dict(self.unit_cell_beta))

        if self.unit_cell_gamma is not None and not isinstance(self.unit_cell_gamma, QuantityValue):
            self.unit_cell_gamma = QuantityValue(**as_dict(self.unit_cell_gamma))

        if self.multiplicity is not None and not isinstance(self.multiplicity, QuantityValue):
            self.multiplicity = QuantityValue(**as_dict(self.multiplicity))

        if self.cc_half is not None and not isinstance(self.cc_half, QuantityValue):
            self.cc_half = QuantityValue(**as_dict(self.cc_half))

        if self.r_merge is not None and not isinstance(self.r_merge, QuantityValue):
            self.r_merge = QuantityValue(**as_dict(self.r_merge))

        if self.r_pim is not None and not isinstance(self.r_pim, QuantityValue):
            self.r_pim = QuantityValue(**as_dict(self.r_pim))

        if self.wilson_b_factor_a2 is not None and not isinstance(self.wilson_b_factor_a2, QuantityValue):
            self.wilson_b_factor_a2 = QuantityValue(**as_dict(self.wilson_b_factor_a2))

        if self.anomalous_used is not None and not isinstance(self.anomalous_used, Bool):
            self.anomalous_used = Bool(self.anomalous_used)

        if self.anom_corr is not None and not isinstance(self.anom_corr, QuantityValue):
            self.anom_corr = QuantityValue(**as_dict(self.anom_corr))

        if self.anom_sig_ano is not None and not isinstance(self.anom_sig_ano, QuantityValue):
            self.anom_sig_ano = QuantityValue(**as_dict(self.anom_sig_ano))

        if self.r_work is not None and not isinstance(self.r_work, QuantityValue):
            self.r_work = QuantityValue(**as_dict(self.r_work))

        if self.r_free is not None and not isinstance(self.r_free, QuantityValue):
            self.r_free = QuantityValue(**as_dict(self.r_free))

        if self.ramachandran_favored_percent is not None and not isinstance(self.ramachandran_favored_percent, QuantityValue):
            self.ramachandran_favored_percent = QuantityValue(**as_dict(self.ramachandran_favored_percent))

        if self.ramachandran_outliers_percent is not None and not isinstance(self.ramachandran_outliers_percent, QuantityValue):
            self.ramachandran_outliers_percent = QuantityValue(**as_dict(self.ramachandran_outliers_percent))

        if self.clashscore is not None and not isinstance(self.clashscore, QuantityValue):
            self.clashscore = QuantityValue(**as_dict(self.clashscore))

        if self.molprobity_score is not None and not isinstance(self.molprobity_score, QuantityValue):
            self.molprobity_score = QuantityValue(**as_dict(self.molprobity_score))

        if self.average_b_factor_a2 is not None and not isinstance(self.average_b_factor_a2, QuantityValue):
            self.average_b_factor_a2 = QuantityValue(**as_dict(self.average_b_factor_a2))

        if self.i_zero is not None and not isinstance(self.i_zero, QuantityValue):
            self.i_zero = QuantityValue(**as_dict(self.i_zero))

        if self.rg is not None and not isinstance(self.rg, QuantityValue):
            self.rg = QuantityValue(**as_dict(self.rg))

        if self.grid_quality is not None and not isinstance(self.grid_quality, CryoEMQualityMetrics):
            self.grid_quality = CryoEMQualityMetrics(**as_dict(self.grid_quality))

        if self.r_factor is not None and not isinstance(self.r_factor, QuantityValue):
            self.r_factor = QuantityValue(**as_dict(self.r_factor))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ComputeResources(AttributeGroup):
    """
    Computational resources used
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ComputeResources"]
    class_class_curie: ClassVar[str] = "lambda:ComputeResources"
    class_name: ClassVar[str] = "ComputeResources"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ComputeResources

    cpu_hours: Optional[Union[dict, "QuantityValue"]] = None
    gpu_hours: Optional[Union[dict, "QuantityValue"]] = None
    memory_gb: Optional[Union[dict, "QuantityValue"]] = None
    storage_gb: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.cpu_hours is not None and not isinstance(self.cpu_hours, QuantityValue):
            self.cpu_hours = QuantityValue(**as_dict(self.cpu_hours))

        if self.gpu_hours is not None and not isinstance(self.gpu_hours, QuantityValue):
            self.gpu_hours = QuantityValue(**as_dict(self.gpu_hours))

        if self.memory_gb is not None and not isinstance(self.memory_gb, QuantityValue):
            self.memory_gb = QuantityValue(**as_dict(self.memory_gb))

        if self.storage_gb is not None and not isinstance(self.storage_gb, QuantityValue):
            self.storage_gb = QuantityValue(**as_dict(self.storage_gb))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CryoEMQualityMetrics(AttributeGroup):
    """
    Cryo-EM specific quality assessments recorded during or after data collection
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["CryoEMQualityMetrics"]
    class_class_curie: ClassVar[str] = "lambda:CryoEMQualityMetrics"
    class_name: ClassVar[str] = "CryoEMQualityMetrics"
    class_model_uri: ClassVar[URIRef] = LAMBDA.CryoEMQualityMetrics

    ice_contamination: Optional[Union[str, "IceContaminationEnum"]] = None
    ice_quality: Optional[Union[str, "IceQualityEnum"]] = None
    particle_concentration: Optional[Union[str, "ParticleConcentrationEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.ice_contamination is not None and not isinstance(self.ice_contamination, IceContaminationEnum):
            self.ice_contamination = IceContaminationEnum(self.ice_contamination)

        if self.ice_quality is not None and not isinstance(self.ice_quality, IceQualityEnum):
            self.ice_quality = IceQualityEnum(self.ice_quality)

        if self.particle_concentration is not None and not isinstance(self.particle_concentration, ParticleConcentrationEnum):
            self.particle_concentration = ParticleConcentrationEnum(self.particle_concentration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MotionCorrectionParameters(AttributeGroup):
    """
    Parameters specific to motion correction workflows
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["MotionCorrectionParameters"]
    class_class_curie: ClassVar[str] = "lambda:MotionCorrectionParameters"
    class_name: ClassVar[str] = "MotionCorrectionParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.MotionCorrectionParameters

    patch_size: Optional[Union[dict, "QuantityValue"]] = None
    binning: Optional[Union[dict, "QuantityValue"]] = None
    dose_weighting: Optional[Union[bool, Bool]] = None
    bfactor_dose_weighting: Optional[Union[dict, "QuantityValue"]] = None
    anisotropic_correction: Optional[Union[bool, Bool]] = None
    frame_grouping: Optional[Union[dict, "QuantityValue"]] = None
    output_binning: Optional[Union[dict, "QuantityValue"]] = None
    drift_total: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.patch_size is not None and not isinstance(self.patch_size, QuantityValue):
            self.patch_size = QuantityValue(**as_dict(self.patch_size))

        if self.binning is not None and not isinstance(self.binning, QuantityValue):
            self.binning = QuantityValue(**as_dict(self.binning))

        if self.dose_weighting is not None and not isinstance(self.dose_weighting, Bool):
            self.dose_weighting = Bool(self.dose_weighting)

        if self.bfactor_dose_weighting is not None and not isinstance(self.bfactor_dose_weighting, QuantityValue):
            self.bfactor_dose_weighting = QuantityValue(**as_dict(self.bfactor_dose_weighting))

        if self.anisotropic_correction is not None and not isinstance(self.anisotropic_correction, Bool):
            self.anisotropic_correction = Bool(self.anisotropic_correction)

        if self.frame_grouping is not None and not isinstance(self.frame_grouping, QuantityValue):
            self.frame_grouping = QuantityValue(**as_dict(self.frame_grouping))

        if self.output_binning is not None and not isinstance(self.output_binning, QuantityValue):
            self.output_binning = QuantityValue(**as_dict(self.output_binning))

        if self.drift_total is not None and not isinstance(self.drift_total, QuantityValue):
            self.drift_total = QuantityValue(**as_dict(self.drift_total))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CTFEstimationParameters(AttributeGroup):
    """
    Parameters specific to CTF estimation workflows
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["CTFEstimationParameters"]
    class_class_curie: ClassVar[str] = "lambda:CTFEstimationParameters"
    class_name: ClassVar[str] = "CTFEstimationParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.CTFEstimationParameters

    defocus_search_min: Optional[Union[dict, "QuantityValue"]] = None
    defocus_search_max: Optional[Union[dict, "QuantityValue"]] = None
    defocus_step: Optional[Union[dict, "QuantityValue"]] = None
    amplitude_contrast: Optional[Union[dict, "QuantityValue"]] = None
    cs_used_in_estimation: Optional[Union[dict, "QuantityValue"]] = None
    voltage_used_in_estimation: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.defocus_search_min is not None and not isinstance(self.defocus_search_min, QuantityValue):
            self.defocus_search_min = QuantityValue(**as_dict(self.defocus_search_min))

        if self.defocus_search_max is not None and not isinstance(self.defocus_search_max, QuantityValue):
            self.defocus_search_max = QuantityValue(**as_dict(self.defocus_search_max))

        if self.defocus_step is not None and not isinstance(self.defocus_step, QuantityValue):
            self.defocus_step = QuantityValue(**as_dict(self.defocus_step))

        if self.amplitude_contrast is not None and not isinstance(self.amplitude_contrast, QuantityValue):
            self.amplitude_contrast = QuantityValue(**as_dict(self.amplitude_contrast))

        if self.cs_used_in_estimation is not None and not isinstance(self.cs_used_in_estimation, QuantityValue):
            self.cs_used_in_estimation = QuantityValue(**as_dict(self.cs_used_in_estimation))

        if self.voltage_used_in_estimation is not None and not isinstance(self.voltage_used_in_estimation, QuantityValue):
            self.voltage_used_in_estimation = QuantityValue(**as_dict(self.voltage_used_in_estimation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ParticlePickingParameters(AttributeGroup):
    """
    Parameters specific to particle picking workflows
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ParticlePickingParameters"]
    class_class_curie: ClassVar[str] = "lambda:ParticlePickingParameters"
    class_name: ClassVar[str] = "ParticlePickingParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ParticlePickingParameters

    picking_method: Optional[str] = None
    box_size: Optional[Union[dict, "QuantityValue"]] = None
    threshold: Optional[Union[dict, "QuantityValue"]] = None
    power_score: Optional[Union[dict, "QuantityValue"]] = None
    ncc_score: Optional[Union[dict, "QuantityValue"]] = None
    model_name: Optional[str] = None
    model_file_path: Optional[str] = None
    model_source: Optional[str] = None
    number_of_particles_selected: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.picking_method is not None and not isinstance(self.picking_method, str):
            self.picking_method = str(self.picking_method)

        if self.box_size is not None and not isinstance(self.box_size, QuantityValue):
            self.box_size = QuantityValue(**as_dict(self.box_size))

        if self.threshold is not None and not isinstance(self.threshold, QuantityValue):
            self.threshold = QuantityValue(**as_dict(self.threshold))

        if self.power_score is not None and not isinstance(self.power_score, QuantityValue):
            self.power_score = QuantityValue(**as_dict(self.power_score))

        if self.ncc_score is not None and not isinstance(self.ncc_score, QuantityValue):
            self.ncc_score = QuantityValue(**as_dict(self.ncc_score))

        if self.model_name is not None and not isinstance(self.model_name, str):
            self.model_name = str(self.model_name)

        if self.model_file_path is not None and not isinstance(self.model_file_path, str):
            self.model_file_path = str(self.model_file_path)

        if self.model_source is not None and not isinstance(self.model_source, str):
            self.model_source = str(self.model_source)

        if self.number_of_particles_selected is not None and not isinstance(self.number_of_particles_selected, int):
            self.number_of_particles_selected = int(self.number_of_particles_selected)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RefinementParameters(AttributeGroup):
    """
    Parameters specific to 3D refinement workflows
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["RefinementParameters"]
    class_class_curie: ClassVar[str] = "lambda:RefinementParameters"
    class_name: ClassVar[str] = "RefinementParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.RefinementParameters

    symmetry: Optional[Union[str, "SymmetryEnum"]] = None
    pixel_size: Optional[Union[dict, "QuantityValue"]] = None
    box_size: Optional[Union[dict, "QuantityValue"]] = None
    gold_standard: Optional[Union[bool, Bool]] = None
    split_strategy: Optional[str] = None
    resolution_0_143: Optional[Union[dict, "QuantityValue"]] = None
    resolution_0_5: Optional[Union[dict, "QuantityValue"]] = None
    map_sharpening_bfactor: Optional[Union[dict, "QuantityValue"]] = None
    helical_rise: Optional[Union[dict, "QuantityValue"]] = None
    helical_twist: Optional[Union[dict, "QuantityValue"]] = None
    axial_symmetry: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.symmetry is not None and not isinstance(self.symmetry, SymmetryEnum):
            self.symmetry = SymmetryEnum(self.symmetry)

        if self.pixel_size is not None and not isinstance(self.pixel_size, QuantityValue):
            self.pixel_size = QuantityValue(**as_dict(self.pixel_size))

        if self.box_size is not None and not isinstance(self.box_size, QuantityValue):
            self.box_size = QuantityValue(**as_dict(self.box_size))

        if self.gold_standard is not None and not isinstance(self.gold_standard, Bool):
            self.gold_standard = Bool(self.gold_standard)

        if self.split_strategy is not None and not isinstance(self.split_strategy, str):
            self.split_strategy = str(self.split_strategy)

        if self.resolution_0_143 is not None and not isinstance(self.resolution_0_143, QuantityValue):
            self.resolution_0_143 = QuantityValue(**as_dict(self.resolution_0_143))

        if self.resolution_0_5 is not None and not isinstance(self.resolution_0_5, QuantityValue):
            self.resolution_0_5 = QuantityValue(**as_dict(self.resolution_0_5))

        if self.map_sharpening_bfactor is not None and not isinstance(self.map_sharpening_bfactor, QuantityValue):
            self.map_sharpening_bfactor = QuantityValue(**as_dict(self.map_sharpening_bfactor))

        if self.helical_rise is not None and not isinstance(self.helical_rise, QuantityValue):
            self.helical_rise = QuantityValue(**as_dict(self.helical_rise))

        if self.helical_twist is not None and not isinstance(self.helical_twist, QuantityValue):
            self.helical_twist = QuantityValue(**as_dict(self.helical_twist))

        if self.axial_symmetry is not None and not isinstance(self.axial_symmetry, str):
            self.axial_symmetry = str(self.axial_symmetry)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ResolutionShell(AttributeGroup):
    """
    Data statistics within one resolution shell
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ResolutionShell"]
    class_class_curie: ClassVar[str] = "lambda:ResolutionShell"
    class_name: ClassVar[str] = "ResolutionShell"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ResolutionShell

    additional_metrics: Optional[Union[Union[dict, "QuantityValue"], list[Union[dict, "QuantityValue"]]]] = empty_list()
    resolution_high: Optional[Union[dict, "QuantityValue"]] = None
    resolution_low: Optional[Union[dict, "QuantityValue"]] = None
    completeness_percent: Optional[Union[dict, "QuantityValue"]] = None
    multiplicity: Optional[Union[dict, "QuantityValue"]] = None
    i_over_sigma: Optional[Union[dict, "QuantityValue"]] = None
    rmerge: Optional[Union[dict, "QuantityValue"]] = None
    rpim: Optional[Union[dict, "QuantityValue"]] = None
    cc_half: Optional[Union[dict, "QuantityValue"]] = None
    n_unique: Optional[Union[dict, "QuantityValue"]] = None
    n_observations: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if not isinstance(self.additional_metrics, list):
            self.additional_metrics = [self.additional_metrics] if self.additional_metrics is not None else []
        self.additional_metrics = [v if isinstance(v, QuantityValue) else QuantityValue(**as_dict(v)) for v in self.additional_metrics]

        if self.resolution_high is not None and not isinstance(self.resolution_high, QuantityValue):
            self.resolution_high = QuantityValue(**as_dict(self.resolution_high))

        if self.resolution_low is not None and not isinstance(self.resolution_low, QuantityValue):
            self.resolution_low = QuantityValue(**as_dict(self.resolution_low))

        if self.completeness_percent is not None and not isinstance(self.completeness_percent, QuantityValue):
            self.completeness_percent = QuantityValue(**as_dict(self.completeness_percent))

        if self.multiplicity is not None and not isinstance(self.multiplicity, QuantityValue):
            self.multiplicity = QuantityValue(**as_dict(self.multiplicity))

        if self.i_over_sigma is not None and not isinstance(self.i_over_sigma, QuantityValue):
            self.i_over_sigma = QuantityValue(**as_dict(self.i_over_sigma))

        if self.rmerge is not None and not isinstance(self.rmerge, QuantityValue):
            self.rmerge = QuantityValue(**as_dict(self.rmerge))

        if self.rpim is not None and not isinstance(self.rpim, QuantityValue):
            self.rpim = QuantityValue(**as_dict(self.rpim))

        if self.cc_half is not None and not isinstance(self.cc_half, QuantityValue):
            self.cc_half = QuantityValue(**as_dict(self.cc_half))

        if self.n_unique is not None and not isinstance(self.n_unique, QuantityValue):
            self.n_unique = QuantityValue(**as_dict(self.n_unique))

        if self.n_observations is not None and not isinstance(self.n_observations, QuantityValue):
            self.n_observations = QuantityValue(**as_dict(self.n_observations))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MDSimulationParameters(AttributeGroup):
    """
    Parameters for a molecular dynamics simulation workflow. Captures force field selection, simulation conditions,
    integration settings, solvation setup, and the multi-stage pipeline (minimization, heating, equilibration,
    production).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["MDSimulationParameters"]
    class_class_curie: ClassVar[str] = "lambda:MDSimulationParameters"
    class_name: ClassVar[str] = "MDSimulationParameters"
    class_model_uri: ClassVar[URIRef] = LAMBDA.MDSimulationParameters

    simulation_engine: Optional[str] = None
    simulation_engine_version: Optional[str] = None
    protein_force_field: Optional[str] = None
    ligand_force_field: Optional[str] = None
    water_model: Optional[str] = None
    charge_method: Optional[str] = None
    box_padding: Optional[Union[dict, "QuantityValue"]] = None
    box_shape: Optional[str] = None
    ion_neutralization: Optional[Union[bool, Bool]] = None
    ion_species: Optional[Union[str, list[str]]] = empty_list()
    net_charge: Optional[Union[dict, "QuantityValue"]] = None
    hydrogen_mass_repartitioning: Optional[Union[bool, Bool]] = None
    ensemble: Optional[Union[str, "MDEnsembleEnum"]] = None
    thermostat: Optional[str] = None
    thermostat_coupling: Optional[Union[dict, "QuantityValue"]] = None
    barostat: Optional[str] = None
    barostat_coupling: Optional[Union[dict, "QuantityValue"]] = None
    temperature: Optional[Union[dict, "QuantityValue"]] = None
    pressure: Optional[Union[dict, "QuantityValue"]] = None
    timestep: Optional[Union[dict, "QuantityValue"]] = None
    constraint_algorithm: Optional[str] = None
    nonbonded_cutoff: Optional[Union[dict, "QuantityValue"]] = None
    simulation_stage: Optional[Union[str, "MDStageEnum"]] = None
    duration_ns: Optional[Union[dict, "QuantityValue"]] = None
    total_steps: Optional[Union[dict, "QuantityValue"]] = None
    trajectory_output_interval: Optional[Union[dict, "QuantityValue"]] = None
    restraint_mask: Optional[str] = None
    restraint_force_constant: Optional[Union[dict, "QuantityValue"]] = None
    minimization_max_cycles: Optional[Union[dict, "QuantityValue"]] = None
    minimization_steepest_descent_cycles: Optional[Union[dict, "QuantityValue"]] = None
    initial_temperature: Optional[Union[dict, "QuantityValue"]] = None
    heat_duration_ns: Optional[Union[dict, "QuantityValue"]] = None
    equil_restrained_duration_ns: Optional[Union[dict, "QuantityValue"]] = None
    equil_free_duration_ns: Optional[Union[dict, "QuantityValue"]] = None
    production_duration_ns: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.simulation_engine is not None and not isinstance(self.simulation_engine, str):
            self.simulation_engine = str(self.simulation_engine)

        if self.simulation_engine_version is not None and not isinstance(self.simulation_engine_version, str):
            self.simulation_engine_version = str(self.simulation_engine_version)

        if self.protein_force_field is not None and not isinstance(self.protein_force_field, str):
            self.protein_force_field = str(self.protein_force_field)

        if self.ligand_force_field is not None and not isinstance(self.ligand_force_field, str):
            self.ligand_force_field = str(self.ligand_force_field)

        if self.water_model is not None and not isinstance(self.water_model, str):
            self.water_model = str(self.water_model)

        if self.charge_method is not None and not isinstance(self.charge_method, str):
            self.charge_method = str(self.charge_method)

        if self.box_padding is not None and not isinstance(self.box_padding, QuantityValue):
            self.box_padding = QuantityValue(**as_dict(self.box_padding))

        if self.box_shape is not None and not isinstance(self.box_shape, str):
            self.box_shape = str(self.box_shape)

        if self.ion_neutralization is not None and not isinstance(self.ion_neutralization, Bool):
            self.ion_neutralization = Bool(self.ion_neutralization)

        if not isinstance(self.ion_species, list):
            self.ion_species = [self.ion_species] if self.ion_species is not None else []
        self.ion_species = [v if isinstance(v, str) else str(v) for v in self.ion_species]

        if self.net_charge is not None and not isinstance(self.net_charge, QuantityValue):
            self.net_charge = QuantityValue(**as_dict(self.net_charge))

        if self.hydrogen_mass_repartitioning is not None and not isinstance(self.hydrogen_mass_repartitioning, Bool):
            self.hydrogen_mass_repartitioning = Bool(self.hydrogen_mass_repartitioning)

        if self.ensemble is not None and not isinstance(self.ensemble, MDEnsembleEnum):
            self.ensemble = MDEnsembleEnum(self.ensemble)

        if self.thermostat is not None and not isinstance(self.thermostat, str):
            self.thermostat = str(self.thermostat)

        if self.thermostat_coupling is not None and not isinstance(self.thermostat_coupling, QuantityValue):
            self.thermostat_coupling = QuantityValue(**as_dict(self.thermostat_coupling))

        if self.barostat is not None and not isinstance(self.barostat, str):
            self.barostat = str(self.barostat)

        if self.barostat_coupling is not None and not isinstance(self.barostat_coupling, QuantityValue):
            self.barostat_coupling = QuantityValue(**as_dict(self.barostat_coupling))

        if self.temperature is not None and not isinstance(self.temperature, QuantityValue):
            self.temperature = QuantityValue(**as_dict(self.temperature))

        if self.pressure is not None and not isinstance(self.pressure, QuantityValue):
            self.pressure = QuantityValue(**as_dict(self.pressure))

        if self.timestep is not None and not isinstance(self.timestep, QuantityValue):
            self.timestep = QuantityValue(**as_dict(self.timestep))

        if self.constraint_algorithm is not None and not isinstance(self.constraint_algorithm, str):
            self.constraint_algorithm = str(self.constraint_algorithm)

        if self.nonbonded_cutoff is not None and not isinstance(self.nonbonded_cutoff, QuantityValue):
            self.nonbonded_cutoff = QuantityValue(**as_dict(self.nonbonded_cutoff))

        if self.simulation_stage is not None and not isinstance(self.simulation_stage, MDStageEnum):
            self.simulation_stage = MDStageEnum(self.simulation_stage)

        if self.duration_ns is not None and not isinstance(self.duration_ns, QuantityValue):
            self.duration_ns = QuantityValue(**as_dict(self.duration_ns))

        if self.total_steps is not None and not isinstance(self.total_steps, QuantityValue):
            self.total_steps = QuantityValue(**as_dict(self.total_steps))

        if self.trajectory_output_interval is not None and not isinstance(self.trajectory_output_interval, QuantityValue):
            self.trajectory_output_interval = QuantityValue(**as_dict(self.trajectory_output_interval))

        if self.restraint_mask is not None and not isinstance(self.restraint_mask, str):
            self.restraint_mask = str(self.restraint_mask)

        if self.restraint_force_constant is not None and not isinstance(self.restraint_force_constant, QuantityValue):
            self.restraint_force_constant = QuantityValue(**as_dict(self.restraint_force_constant))

        if self.minimization_max_cycles is not None and not isinstance(self.minimization_max_cycles, QuantityValue):
            self.minimization_max_cycles = QuantityValue(**as_dict(self.minimization_max_cycles))

        if self.minimization_steepest_descent_cycles is not None and not isinstance(self.minimization_steepest_descent_cycles, QuantityValue):
            self.minimization_steepest_descent_cycles = QuantityValue(**as_dict(self.minimization_steepest_descent_cycles))

        if self.initial_temperature is not None and not isinstance(self.initial_temperature, QuantityValue):
            self.initial_temperature = QuantityValue(**as_dict(self.initial_temperature))

        if self.heat_duration_ns is not None and not isinstance(self.heat_duration_ns, QuantityValue):
            self.heat_duration_ns = QuantityValue(**as_dict(self.heat_duration_ns))

        if self.equil_restrained_duration_ns is not None and not isinstance(self.equil_restrained_duration_ns, QuantityValue):
            self.equil_restrained_duration_ns = QuantityValue(**as_dict(self.equil_restrained_duration_ns))

        if self.equil_free_duration_ns is not None and not isinstance(self.equil_free_duration_ns, QuantityValue):
            self.equil_free_duration_ns = QuantityValue(**as_dict(self.equil_free_duration_ns))

        if self.production_duration_ns is not None and not isinstance(self.production_duration_ns, QuantityValue):
            self.production_duration_ns = QuantityValue(**as_dict(self.production_duration_ns))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FSCCurve(AttributeGroup):
    """
    Fourier Shell Correlation curve data.

    The `resolution_angstrom` and `fsc_value` arrays must be of equal length, with each value at index i in
    `resolution_angstrom`
    corresponding to the value at index i in `fsc_value`. Both arrays should not exceed 10,000 elements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["FSCCurve"]
    class_class_curie: ClassVar[str] = "lambda:FSCCurve"
    class_name: ClassVar[str] = "FSCCurve"
    class_model_uri: ClassVar[URIRef] = LAMBDA.FSCCurve

    resolution_angstrom: Optional[Union[dict, "QuantityValue"]] = None
    fsc_value: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.resolution_angstrom is not None and not isinstance(self.resolution_angstrom, QuantityValue):
            self.resolution_angstrom = QuantityValue(**as_dict(self.resolution_angstrom))

        if self.fsc_value is not None and not isinstance(self.fsc_value, QuantityValue):
            self.fsc_value = QuantityValue(**as_dict(self.fsc_value))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudySampleAssociation(YAMLRoot):
    """
    M:N link between Study and Sample with role metadata
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudySampleAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudySampleAssociation"
    class_name: ClassVar[str] = "StudySampleAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudySampleAssociation

    study_id: Union[str, StudyId] = None
    sample_id: Union[str, SampleId] = None
    role: Optional[Union[str, "SampleRoleEnum"]] = None
    date_added: Optional[Union[str, XSDDate]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self.role is not None and not isinstance(self.role, SampleRoleEnum):
            self.role = SampleRoleEnum(self.role)

        if self.date_added is not None and not isinstance(self.date_added, XSDDate):
            self.date_added = XSDDate(self.date_added)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyExperimentAssociation(YAMLRoot):
    """
    M:N link between Study and ExperimentRun
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudyExperimentAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudyExperimentAssociation"
    class_name: ClassVar[str] = "StudyExperimentAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudyExperimentAssociation

    study_id: Union[str, StudyId] = None
    experiment_id: Union[str, ExperimentRunId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyWorkflowAssociation(YAMLRoot):
    """
    M:N link between Study and WorkflowRun
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudyWorkflowAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudyWorkflowAssociation"
    class_name: ClassVar[str] = "StudyWorkflowAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudyWorkflowAssociation

    study_id: Union[str, StudyId] = None
    workflow_id: Union[str, WorkflowRunId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.workflow_id):
            self.MissingRequiredField("workflow_id")
        if not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExperimentSampleAssociation(YAMLRoot):
    """
    M:N link between ExperimentRun and Sample with role metadata
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ExperimentSampleAssociation"]
    class_class_curie: ClassVar[str] = "lambda:ExperimentSampleAssociation"
    class_name: ClassVar[str] = "ExperimentSampleAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ExperimentSampleAssociation

    experiment_id: Union[str, ExperimentRunId] = None
    sample_id: Union[str, SampleId] = None
    role: Optional[Union[str, "ExperimentSampleRoleEnum"]] = None
    preparation_id: Optional[Union[str, SamplePreparationId]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self.role is not None and not isinstance(self.role, ExperimentSampleRoleEnum):
            self.role = ExperimentSampleRoleEnum(self.role)

        if self.preparation_id is not None and not isinstance(self.preparation_id, SamplePreparationId):
            self.preparation_id = SamplePreparationId(self.preparation_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SampleProteinAssociation(YAMLRoot):
    """
    M:N link between Sample and Protein. A sample may hold several proteins - the subunits of a complex, a target with
    its chaperone, a fusion partner - and one protein turns up in many samples. What changes from preparation to
    preparation lives here: the role, the copy number, the residue range actually present, the modifications carried,
    the mass actually measured, and the construct it was made from.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SampleProteinAssociation"]
    class_class_curie: ClassVar[str] = "lambda:SampleProteinAssociation"
    class_name: ClassVar[str] = "SampleProteinAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SampleProteinAssociation

    sample_id: Union[str, SampleId] = None
    protein_id: Union[str, ProteinId] = None
    role: Optional[Union[str, "SampleProteinRoleEnum"]] = None
    construct_id: Optional[Union[str, ProteinConstructId]] = None
    copy_number: Optional[int] = None
    residue_range: Optional[str] = None
    sequence_coverage: Optional[float] = None
    chain_ids: Optional[Union[str, list[str]]] = empty_list()
    modifications: Optional[Union[str, list[str]]] = empty_list()
    observed_molecular_weight: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self._is_empty(self.protein_id):
            self.MissingRequiredField("protein_id")
        if not isinstance(self.protein_id, ProteinId):
            self.protein_id = ProteinId(self.protein_id)

        if self.role is not None and not isinstance(self.role, SampleProteinRoleEnum):
            self.role = SampleProteinRoleEnum(self.role)

        if self.construct_id is not None and not isinstance(self.construct_id, ProteinConstructId):
            self.construct_id = ProteinConstructId(self.construct_id)

        if self.copy_number is not None and not isinstance(self.copy_number, int):
            self.copy_number = int(self.copy_number)

        if self.residue_range is not None and not isinstance(self.residue_range, str):
            self.residue_range = str(self.residue_range)

        if self.sequence_coverage is not None and not isinstance(self.sequence_coverage, float):
            self.sequence_coverage = float(self.sequence_coverage)

        if not isinstance(self.chain_ids, list):
            self.chain_ids = [self.chain_ids] if self.chain_ids is not None else []
        self.chain_ids = [v if isinstance(v, str) else str(v) for v in self.chain_ids]

        if not isinstance(self.modifications, list):
            self.modifications = [self.modifications] if self.modifications is not None else []
        self.modifications = [v if isinstance(v, str) else str(v) for v in self.modifications]

        if self.observed_molecular_weight is not None and not isinstance(self.observed_molecular_weight, QuantityValue):
            self.observed_molecular_weight = QuantityValue(**as_dict(self.observed_molecular_weight))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SampleNucleicAcidAssociation(YAMLRoot):
    """
    M:N link between Sample and NucleicAcid. A sample may hold several strands - the two strands of a duplex, a guide
    RNA with its target DNA, a primer with its template - and one strand turns up in many samples. What changes from
    preparation to preparation lives here: the role, the copy number, the form the strand takes (single, duplex,
    hairpin, quadruplex), how it was made, the modifications it carries, and the mass actually measured.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SampleNucleicAcidAssociation"]
    class_class_curie: ClassVar[str] = "lambda:SampleNucleicAcidAssociation"
    class_name: ClassVar[str] = "SampleNucleicAcidAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SampleNucleicAcidAssociation

    sample_id: Union[str, SampleId] = None
    nucleic_acid_id: Union[str, NucleicAcidId] = None
    role: Optional[Union[str, "SampleNucleicAcidRoleEnum"]] = None
    copy_number: Optional[int] = None
    residue_range: Optional[str] = None
    sequence_coverage: Optional[float] = None
    chain_ids: Optional[Union[str, list[str]]] = empty_list()
    structural_form: Optional[Union[str, "NucleicAcidFormEnum"]] = None
    source_method: Optional[Union[str, "NucleicAcidSourceEnum"]] = None
    modifications: Optional[Union[str, list[str]]] = empty_list()
    observed_molecular_weight: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self._is_empty(self.nucleic_acid_id):
            self.MissingRequiredField("nucleic_acid_id")
        if not isinstance(self.nucleic_acid_id, NucleicAcidId):
            self.nucleic_acid_id = NucleicAcidId(self.nucleic_acid_id)

        if self.role is not None and not isinstance(self.role, SampleNucleicAcidRoleEnum):
            self.role = SampleNucleicAcidRoleEnum(self.role)

        if self.copy_number is not None and not isinstance(self.copy_number, int):
            self.copy_number = int(self.copy_number)

        if self.residue_range is not None and not isinstance(self.residue_range, str):
            self.residue_range = str(self.residue_range)

        if self.sequence_coverage is not None and not isinstance(self.sequence_coverage, float):
            self.sequence_coverage = float(self.sequence_coverage)

        if not isinstance(self.chain_ids, list):
            self.chain_ids = [self.chain_ids] if self.chain_ids is not None else []
        self.chain_ids = [v if isinstance(v, str) else str(v) for v in self.chain_ids]

        if self.structural_form is not None and not isinstance(self.structural_form, NucleicAcidFormEnum):
            self.structural_form = NucleicAcidFormEnum(self.structural_form)

        if self.source_method is not None and not isinstance(self.source_method, NucleicAcidSourceEnum):
            self.source_method = NucleicAcidSourceEnum(self.source_method)

        if not isinstance(self.modifications, list):
            self.modifications = [self.modifications] if self.modifications is not None else []
        self.modifications = [v if isinstance(v, str) else str(v) for v in self.modifications]

        if self.observed_molecular_weight is not None and not isinstance(self.observed_molecular_weight, QuantityValue):
            self.observed_molecular_weight = QuantityValue(**as_dict(self.observed_molecular_weight))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SampleComponentInteraction(YAMLRoot):
    """
    A relationship between two components of one sample: this ligand binds that protein, this metal is coordinated by
    that enzyme, this guide RNA pairs with that DNA strand, this membrane protein sits in that nanodisc. One row per
    ordered pair and relationship, read subject to object as interaction_type is worded. Rows can say what the sample
    was made to test as well as what the data showed: interaction_status separates the design from the result, so a
    ligand soaked in and not seen in the density is recorded rather than silently dropped.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SampleComponentInteraction"]
    class_class_curie: ClassVar[str] = "lambda:SampleComponentInteraction"
    class_name: ClassVar[str] = "SampleComponentInteraction"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SampleComponentInteraction

    sample_id: Union[str, SampleId] = None
    subject_id: Union[str, SampleComponentId] = None
    object_id: Union[str, SampleComponentId] = None
    interaction_type: Union[str, "ComponentInteractionTypeEnum"] = None
    interaction_status: Optional[Union[str, "InteractionStatusEnum"]] = None
    stoichiometry: Optional[str] = None
    subject_site: Optional[str] = None
    object_site: Optional[str] = None
    affinity: Optional[Union[dict, "QuantityValue"]] = None
    affinity_type: Optional[Union[str, "BindingAffinityTypeEnum"]] = None
    evidence: Optional[Union[Union[str, "InteractionEvidenceEnum"], list[Union[str, "InteractionEvidenceEnum"]]]] = empty_list()
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.sample_id):
            self.MissingRequiredField("sample_id")
        if not isinstance(self.sample_id, SampleId):
            self.sample_id = SampleId(self.sample_id)

        if self._is_empty(self.subject_id):
            self.MissingRequiredField("subject_id")
        if not isinstance(self.subject_id, SampleComponentId):
            self.subject_id = SampleComponentId(self.subject_id)

        if self._is_empty(self.object_id):
            self.MissingRequiredField("object_id")
        if not isinstance(self.object_id, SampleComponentId):
            self.object_id = SampleComponentId(self.object_id)

        if self._is_empty(self.interaction_type):
            self.MissingRequiredField("interaction_type")
        if not isinstance(self.interaction_type, ComponentInteractionTypeEnum):
            self.interaction_type = ComponentInteractionTypeEnum(self.interaction_type)

        if self.interaction_status is not None and not isinstance(self.interaction_status, InteractionStatusEnum):
            self.interaction_status = InteractionStatusEnum(self.interaction_status)

        if self.stoichiometry is not None and not isinstance(self.stoichiometry, str):
            self.stoichiometry = str(self.stoichiometry)

        if self.subject_site is not None and not isinstance(self.subject_site, str):
            self.subject_site = str(self.subject_site)

        if self.object_site is not None and not isinstance(self.object_site, str):
            self.object_site = str(self.object_site)

        if self.affinity is not None and not isinstance(self.affinity, QuantityValue):
            self.affinity = QuantityValue(**as_dict(self.affinity))

        if self.affinity_type is not None and not isinstance(self.affinity_type, BindingAffinityTypeEnum):
            self.affinity_type = BindingAffinityTypeEnum(self.affinity_type)

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, InteractionEvidenceEnum) else InteractionEvidenceEnum(v) for v in self.evidence]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExperimentInstrumentAssociation(YAMLRoot):
    """
    M:N link between ExperimentRun and Instrument
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ExperimentInstrumentAssociation"]
    class_class_curie: ClassVar[str] = "lambda:ExperimentInstrumentAssociation"
    class_name: ClassVar[str] = "ExperimentInstrumentAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ExperimentInstrumentAssociation

    experiment_id: Union[str, ExperimentRunId] = None
    instrument_id: Union[str, InstrumentId] = None
    role: Optional[Union[str, "InstrumentRoleEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        if self._is_empty(self.instrument_id):
            self.MissingRequiredField("instrument_id")
        if not isinstance(self.instrument_id, InstrumentId):
            self.instrument_id = InstrumentId(self.instrument_id)

        if self.role is not None and not isinstance(self.role, InstrumentRoleEnum):
            self.role = InstrumentRoleEnum(self.role)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkflowExperimentAssociation(YAMLRoot):
    """
    M:N link between WorkflowRun and source ExperimentRuns
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["WorkflowExperimentAssociation"]
    class_class_curie: ClassVar[str] = "lambda:WorkflowExperimentAssociation"
    class_name: ClassVar[str] = "WorkflowExperimentAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.WorkflowExperimentAssociation

    workflow_id: Union[str, WorkflowRunId] = None
    experiment_id: Union[str, ExperimentRunId] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.workflow_id):
            self.MissingRequiredField("workflow_id")
        if not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkflowInputAssociation(YAMLRoot):
    """
    Links input DataFiles to WorkflowRun
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["WorkflowInputAssociation"]
    class_class_curie: ClassVar[str] = "lambda:WorkflowInputAssociation"
    class_name: ClassVar[str] = "WorkflowInputAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.WorkflowInputAssociation

    workflow_id: Union[str, WorkflowRunId] = None
    file_id: Union[str, DataFileId] = None
    input_type: Optional[Union[str, "InputTypeEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.workflow_id):
            self.MissingRequiredField("workflow_id")
        if not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if self._is_empty(self.file_id):
            self.MissingRequiredField("file_id")
        if not isinstance(self.file_id, DataFileId):
            self.file_id = DataFileId(self.file_id)

        if self.input_type is not None and not isinstance(self.input_type, InputTypeEnum):
            self.input_type = InputTypeEnum(self.input_type)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkflowOutputAssociation(YAMLRoot):
    """
    Links output DataFiles to WorkflowRun
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["WorkflowOutputAssociation"]
    class_class_curie: ClassVar[str] = "lambda:WorkflowOutputAssociation"
    class_name: ClassVar[str] = "WorkflowOutputAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.WorkflowOutputAssociation

    workflow_id: Union[str, WorkflowRunId] = None
    file_id: Union[str, DataFileId] = None
    output_type: Optional[Union[str, "OutputTypeEnum"]] = None
    conformational_state: Optional[str] = None
    number_of_particles: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.workflow_id):
            self.MissingRequiredField("workflow_id")
        if not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if self._is_empty(self.file_id):
            self.MissingRequiredField("file_id")
        if not isinstance(self.file_id, DataFileId):
            self.file_id = DataFileId(self.file_id)

        if self.output_type is not None and not isinstance(self.output_type, OutputTypeEnum):
            self.output_type = OutputTypeEnum(self.output_type)

        if self.conformational_state is not None and not isinstance(self.conformational_state, str):
            self.conformational_state = str(self.conformational_state)

        if self.number_of_particles is not None and not isinstance(self.number_of_particles, int):
            self.number_of_particles = int(self.number_of_particles)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyPersonAssociation(YAMLRoot):
    """
    M:N link between Study and Person with role metadata. This is where authorship and responsibility for a body of
    work live - principal investigator, author, curator.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudyPersonAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudyPersonAssociation"
    class_name: ClassVar[str] = "StudyPersonAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudyPersonAssociation

    study_id: Union[str, StudyId] = None
    person_id: Union[str, PersonId] = None
    role: Optional[Union[str, "PersonRoleEnum"]] = None
    author_position: Optional[int] = None
    corresponding: Optional[Union[bool, Bool]] = None
    primary_author: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.person_id):
            self.MissingRequiredField("person_id")
        if not isinstance(self.person_id, PersonId):
            self.person_id = PersonId(self.person_id)

        if self.role is not None and not isinstance(self.role, PersonRoleEnum):
            self.role = PersonRoleEnum(self.role)

        if self.author_position is not None and not isinstance(self.author_position, int):
            self.author_position = int(self.author_position)

        if self.corresponding is not None and not isinstance(self.corresponding, Bool):
            self.corresponding = Bool(self.corresponding)

        if self.primary_author is not None and not isinstance(self.primary_author, Bool):
            self.primary_author = Bool(self.primary_author)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExperimentPersonAssociation(YAMLRoot):
    """
    M:N link between ExperimentRun and Person with role metadata - who actually collected the data, and who was the
    local contact.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["ExperimentPersonAssociation"]
    class_class_curie: ClassVar[str] = "lambda:ExperimentPersonAssociation"
    class_name: ClassVar[str] = "ExperimentPersonAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ExperimentPersonAssociation

    experiment_id: Union[str, ExperimentRunId] = None
    person_id: Union[str, PersonId] = None
    role: Optional[Union[str, "PersonRoleEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.experiment_id):
            self.MissingRequiredField("experiment_id")
        if not isinstance(self.experiment_id, ExperimentRunId):
            self.experiment_id = ExperimentRunId(self.experiment_id)

        if self._is_empty(self.person_id):
            self.MissingRequiredField("person_id")
        if not isinstance(self.person_id, PersonId):
            self.person_id = PersonId(self.person_id)

        if self.role is not None and not isinstance(self.role, PersonRoleEnum):
            self.role = PersonRoleEnum(self.role)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class WorkflowPersonAssociation(YAMLRoot):
    """
    M:N link between WorkflowRun and Person with role metadata - who ran the processing, and who made the judgement
    calls it required.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["WorkflowPersonAssociation"]
    class_class_curie: ClassVar[str] = "lambda:WorkflowPersonAssociation"
    class_name: ClassVar[str] = "WorkflowPersonAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.WorkflowPersonAssociation

    workflow_id: Union[str, WorkflowRunId] = None
    person_id: Union[str, PersonId] = None
    role: Optional[Union[str, "PersonRoleEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.workflow_id):
            self.MissingRequiredField("workflow_id")
        if not isinstance(self.workflow_id, WorkflowRunId):
            self.workflow_id = WorkflowRunId(self.workflow_id)

        if self._is_empty(self.person_id):
            self.MissingRequiredField("person_id")
        if not isinstance(self.person_id, PersonId):
            self.person_id = PersonId(self.person_id)

        if self.role is not None and not isinstance(self.role, PersonRoleEnum):
            self.role = PersonRoleEnum(self.role)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SpatialAnnotationPersonAssociation(YAMLRoot):
    """
    M:N link between SpatialAnnotation and Person with role metadata - who made the annotation. Annotations are often
    made by different people from those who collected the data.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["SpatialAnnotationPersonAssociation"]
    class_class_curie: ClassVar[str] = "lambda:SpatialAnnotationPersonAssociation"
    class_name: ClassVar[str] = "SpatialAnnotationPersonAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.SpatialAnnotationPersonAssociation

    annotation_id: Union[str, SpatialAnnotationId] = None
    person_id: Union[str, PersonId] = None
    role: Optional[Union[str, "PersonRoleEnum"]] = None
    author_position: Optional[int] = None
    corresponding: Optional[Union[bool, Bool]] = None
    primary_author: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.annotation_id):
            self.MissingRequiredField("annotation_id")
        if not isinstance(self.annotation_id, SpatialAnnotationId):
            self.annotation_id = SpatialAnnotationId(self.annotation_id)

        if self._is_empty(self.person_id):
            self.MissingRequiredField("person_id")
        if not isinstance(self.person_id, PersonId):
            self.person_id = PersonId(self.person_id)

        if self.role is not None and not isinstance(self.role, PersonRoleEnum):
            self.role = PersonRoleEnum(self.role)

        if self.author_position is not None and not isinstance(self.author_position, int):
            self.author_position = int(self.author_position)

        if self.corresponding is not None and not isinstance(self.corresponding, Bool):
            self.corresponding = Bool(self.corresponding)

        if self.primary_author is not None and not isinstance(self.primary_author, Bool):
            self.primary_author = Bool(self.primary_author)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnnotationShapeFileAssociation(YAMLRoot):
    """
    M:N link between AnnotationShape and the DataFile that holds its geometry. A shape can have several files with the
    same content, such as a mask as both MRC and OME-Zarr, and one mask file can serve several shapes under different
    labels.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["AnnotationShapeFileAssociation"]
    class_class_curie: ClassVar[str] = "lambda:AnnotationShapeFileAssociation"
    class_name: ClassVar[str] = "AnnotationShapeFileAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AnnotationShapeFileAssociation

    shape_id: Union[str, AnnotationShapeId] = None
    file_id: Union[str, DataFileId] = None
    mask_label: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.shape_id):
            self.MissingRequiredField("shape_id")
        if not isinstance(self.shape_id, AnnotationShapeId):
            self.shape_id = AnnotationShapeId(self.shape_id)

        if self._is_empty(self.file_id):
            self.MissingRequiredField("file_id")
        if not isinstance(self.file_id, DataFileId):
            self.file_id = DataFileId(self.file_id)

        if self.mask_label is not None and not isinstance(self.mask_label, int):
            self.mask_label = int(self.mask_label)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AnnotationFileReconstructionAssociation(YAMLRoot):
    """
    M:N link between an annotation's DataFile and the reconstruction whose coordinates it uses: a tomogram, or an
    alignment and voxel spacing that every tomogram made from them shares.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["AnnotationFileReconstructionAssociation"]
    class_class_curie: ClassVar[str] = "lambda:AnnotationFileReconstructionAssociation"
    class_name: ClassVar[str] = "AnnotationFileReconstructionAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AnnotationFileReconstructionAssociation

    file_id: Union[str, DataFileId] = None
    tomogram_id: Optional[Union[str, TomogramId]] = None
    alignment_id: Optional[Union[str, TiltSeriesAlignmentId]] = None
    voxel_spacing: Optional[Union[dict, "QuantityValue"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.file_id):
            self.MissingRequiredField("file_id")
        if not isinstance(self.file_id, DataFileId):
            self.file_id = DataFileId(self.file_id)

        if self.tomogram_id is not None and not isinstance(self.tomogram_id, TomogramId):
            self.tomogram_id = TomogramId(self.tomogram_id)

        if self.alignment_id is not None and not isinstance(self.alignment_id, TiltSeriesAlignmentId):
            self.alignment_id = TiltSeriesAlignmentId(self.alignment_id)

        if self.voxel_spacing is not None and not isinstance(self.voxel_spacing, QuantityValue):
            self.voxel_spacing = QuantityValue(**as_dict(self.voxel_spacing))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StudyOrganizationAssociation(YAMLRoot):
    """
    M:N link between Study and Organization with role metadata - the host institution, the collaborating institutions,
    and who funded the work.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["StudyOrganizationAssociation"]
    class_class_curie: ClassVar[str] = "lambda:StudyOrganizationAssociation"
    class_name: ClassVar[str] = "StudyOrganizationAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StudyOrganizationAssociation

    study_id: Union[str, StudyId] = None
    organization_id: Union[str, OrganizationId] = None
    role: Optional[Union[str, "OrganizationRoleEnum"]] = None
    award_number: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.study_id):
            self.MissingRequiredField("study_id")
        if not isinstance(self.study_id, StudyId):
            self.study_id = StudyId(self.study_id)

        if self._is_empty(self.organization_id):
            self.MissingRequiredField("organization_id")
        if not isinstance(self.organization_id, OrganizationId):
            self.organization_id = OrganizationId(self.organization_id)

        if self.role is not None and not isinstance(self.role, OrganizationRoleEnum):
            self.role = OrganizationRoleEnum(self.role)

        if self.award_number is not None and not isinstance(self.award_number, str):
            self.award_number = str(self.award_number)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PersonOrganizationAssociation(YAMLRoot):
    """
    M:N link between Person and Organization with role metadata. An association table rather than a slot on Person
    because people hold several affiliations at once and move between them, and a dataset's provenance may need to say
    which affiliation applied at the time.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["PersonOrganizationAssociation"]
    class_class_curie: ClassVar[str] = "lambda:PersonOrganizationAssociation"
    class_name: ClassVar[str] = "PersonOrganizationAssociation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.PersonOrganizationAssociation

    person_id: Union[str, PersonId] = None
    organization_id: Union[str, OrganizationId] = None
    role: Optional[Union[str, "OrganizationRoleEnum"]] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.person_id):
            self.MissingRequiredField("person_id")
        if not isinstance(self.person_id, PersonId):
            self.person_id = PersonId(self.person_id)

        if self._is_empty(self.organization_id):
            self.MissingRequiredField("organization_id")
        if not isinstance(self.organization_id, OrganizationId):
            self.organization_id = OrganizationId(self.organization_id)

        if self.role is not None and not isinstance(self.role, OrganizationRoleEnum):
            self.role = OrganizationRoleEnum(self.role)

        if self.start_date is not None and not isinstance(self.start_date, str):
            self.start_date = str(self.start_date)

        if self.end_date is not None and not isinstance(self.end_date, str):
            self.end_date = str(self.end_date)

        super().__post_init__(**kwargs)


Any = Any

@dataclass(repr=False)
class AttributeValue(YAMLRoot):
    """
    The value for any attribute of an entity. This object can hold both the un-normalized atomic value and the
    structured value.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMDC["AttributeValue"]
    class_class_curie: ClassVar[str] = "nmdc:AttributeValue"
    class_name: ClassVar[str] = "AttributeValue"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AttributeValue

    attribute: Optional[Union[dict, "Attribute"]] = None
    raw_value: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.attribute is not None and not isinstance(self.attribute, Attribute):
            self.attribute = Attribute(**as_dict(self.attribute))

        if self.raw_value is not None and not isinstance(self.raw_value, str):
            self.raw_value = str(self.raw_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Attribute(YAMLRoot):
    """
    A domain, measurement, attribute, property, or any descriptor for additional properties to be added to an entity.
    Where available, please use OBO Foundry ontologies or other controlled vocabularies for attributes; the label
    should be the term name from the ontology and the id should be the fully-qualified CURIE.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["Attribute"]
    class_class_curie: ClassVar[str] = "lambda:Attribute"
    class_name: ClassVar[str] = "Attribute"
    class_model_uri: ClassVar[URIRef] = LAMBDA.Attribute

    label: str = None
    id: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.label):
            self.MissingRequiredField("label")
        if not isinstance(self.label, str):
            self.label = str(self.label)

        if self.id is not None and not isinstance(self.id, str):
            self.id = str(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class QuantityValue(AttributeValue):
    """
    A simple quantity value, representing a measurement with a numeric value and unit. This allows data providers to
    specify measurements in their preferred unit while enabling standardized interpretation. For example, a pixel size
    could be specified as 1.5 micrometers or 15 Angstroms, with the unit clearly specified.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMDC["QuantityValue"]
    class_class_curie: ClassVar[str] = "nmdc:QuantityValue"
    class_name: ClassVar[str] = "QuantityValue"
    class_model_uri: ClassVar[URIRef] = LAMBDA.QuantityValue

    unit: str = None
    maximum_numeric_value: Optional[float] = None
    minimum_numeric_value: Optional[float] = None
    numeric_value: Optional[float] = None
    unit_cv_id: Optional[Union[str, Curie]] = None
    raw_value: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.unit):
            self.MissingRequiredField("unit")
        if not isinstance(self.unit, str):
            self.unit = str(self.unit)

        if self.maximum_numeric_value is not None and not isinstance(self.maximum_numeric_value, float):
            self.maximum_numeric_value = float(self.maximum_numeric_value)

        if self.minimum_numeric_value is not None and not isinstance(self.minimum_numeric_value, float):
            self.minimum_numeric_value = float(self.minimum_numeric_value)

        if self.numeric_value is not None and not isinstance(self.numeric_value, float):
            self.numeric_value = float(self.numeric_value)

        if self.unit_cv_id is not None and not isinstance(self.unit_cv_id, Curie):
            self.unit_cv_id = Curie(self.unit_cv_id)

        if self.raw_value is not None and not isinstance(self.raw_value, str):
            self.raw_value = str(self.raw_value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TextValue(AttributeValue):
    """
    A value described using a text string, optionally with a controlled vocabulary ID.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMDC["TextValue"]
    class_class_curie: ClassVar[str] = "nmdc:TextValue"
    class_name: ClassVar[str] = "TextValue"
    class_model_uri: ClassVar[URIRef] = LAMBDA.TextValue

    value: str = None
    value_cv_id: Optional[Union[str, Curie]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, str):
            self.value = str(self.value)

        if self.value_cv_id is not None and not isinstance(self.value_cv_id, Curie):
            self.value_cv_id = Curie(self.value_cv_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DateTimeValue(AttributeValue):
    """
    A date or date and time value.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = NMDC["DateTimeValue"]
    class_class_curie: ClassVar[str] = "nmdc:DateTimeValue"
    class_name: ClassVar[str] = "DateTimeValue"
    class_model_uri: ClassVar[URIRef] = LAMBDA.DateTimeValue

    value: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, str):
            self.value = str(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProteinAnnotation(NamedThing):
    """
    Base class for all protein-related functional and structural annotations
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/ProteinAnnotation"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/ProteinAnnotation"
    class_name: ClassVar[str] = "ProteinAnnotation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ProteinAnnotation

    id: Union[str, ProteinAnnotationId] = None
    protein_id: str = None
    pdb_entry: Optional[str] = None
    chain_id: Optional[str] = None
    residue_range: Optional[str] = None
    confidence_score: Optional[float] = None
    evidence_type: Optional[Union[str, "EvidenceTypeEnum"]] = None
    evidence_code: Optional[Union[str, URIorCURIE]] = None
    source_database: Optional[Union[str, "AnnotationSourceEnum"]] = None
    annotation_method: Optional[str] = None
    publication_ids: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProteinAnnotationId):
            self.id = ProteinAnnotationId(self.id)

        if self._is_empty(self.protein_id):
            self.MissingRequiredField("protein_id")
        if not isinstance(self.protein_id, str):
            self.protein_id = str(self.protein_id)

        if self.pdb_entry is not None and not isinstance(self.pdb_entry, str):
            self.pdb_entry = str(self.pdb_entry)

        if self.chain_id is not None and not isinstance(self.chain_id, str):
            self.chain_id = str(self.chain_id)

        if self.residue_range is not None and not isinstance(self.residue_range, str):
            self.residue_range = str(self.residue_range)

        if self.confidence_score is not None and not isinstance(self.confidence_score, float):
            self.confidence_score = float(self.confidence_score)

        if self.evidence_type is not None and not isinstance(self.evidence_type, EvidenceTypeEnum):
            self.evidence_type = EvidenceTypeEnum(self.evidence_type)

        if self.evidence_code is not None and not isinstance(self.evidence_code, URIorCURIE):
            self.evidence_code = URIorCURIE(self.evidence_code)

        if self.source_database is not None and not isinstance(self.source_database, AnnotationSourceEnum):
            self.source_database = AnnotationSourceEnum(self.source_database)

        if self.annotation_method is not None and not isinstance(self.annotation_method, str):
            self.annotation_method = str(self.annotation_method)

        if not isinstance(self.publication_ids, list):
            self.publication_ids = [self.publication_ids] if self.publication_ids is not None else []
        self.publication_ids = [v if isinstance(v, str) else str(v) for v in self.publication_ids]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FunctionalSite(ProteinAnnotation):
    """
    Functional sites including catalytic, binding, and regulatory sites
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/FunctionalSite"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/FunctionalSite"
    class_name: ClassVar[str] = "FunctionalSite"
    class_model_uri: ClassVar[URIRef] = LAMBDA.FunctionalSite

    id: Union[str, FunctionalSiteId] = None
    protein_id: str = None
    site_type: Union[str, "FunctionalSiteTypeEnum"] = None
    site_name: Optional[str] = None
    residues: Optional[Union[str, list[str]]] = empty_list()
    ligand_interactions: Optional[Union[Union[dict, "LigandInteraction"], list[Union[dict, "LigandInteraction"]]]] = empty_list()
    conservation_score: Optional[float] = None
    functional_importance: Optional[str] = None
    go_terms: Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]] = empty_list()
    ec_number: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, FunctionalSiteId):
            self.id = FunctionalSiteId(self.id)

        if self._is_empty(self.site_type):
            self.MissingRequiredField("site_type")
        if not isinstance(self.site_type, FunctionalSiteTypeEnum):
            self.site_type = FunctionalSiteTypeEnum(self.site_type)

        if self.site_name is not None and not isinstance(self.site_name, str):
            self.site_name = str(self.site_name)

        if not isinstance(self.residues, list):
            self.residues = [self.residues] if self.residues is not None else []
        self.residues = [v if isinstance(v, str) else str(v) for v in self.residues]

        if not isinstance(self.ligand_interactions, list):
            self.ligand_interactions = [self.ligand_interactions] if self.ligand_interactions is not None else []
        self.ligand_interactions = [v if isinstance(v, LigandInteraction) else LigandInteraction(**as_dict(v)) for v in self.ligand_interactions]

        if self.conservation_score is not None and not isinstance(self.conservation_score, float):
            self.conservation_score = float(self.conservation_score)

        if self.functional_importance is not None and not isinstance(self.functional_importance, str):
            self.functional_importance = str(self.functional_importance)

        if not isinstance(self.go_terms, list):
            self.go_terms = [self.go_terms] if self.go_terms is not None else []
        self.go_terms = [v if isinstance(v, URIorCURIE) else URIorCURIE(v) for v in self.go_terms]

        if self.ec_number is not None and not isinstance(self.ec_number, str):
            self.ec_number = str(self.ec_number)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class StructuralFeature(ProteinAnnotation):
    """
    Structural features and properties of protein regions
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/StructuralFeature"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/StructuralFeature"
    class_name: ClassVar[str] = "StructuralFeature"
    class_model_uri: ClassVar[URIRef] = LAMBDA.StructuralFeature

    id: Union[str, StructuralFeatureId] = None
    protein_id: str = None
    feature_type: Union[str, "StructuralFeatureTypeEnum"] = None
    secondary_structure: Optional[Union[str, "SecondaryStructureEnum"]] = None
    solvent_accessibility: Optional[float] = None
    backbone_flexibility: Optional[float] = None
    disorder_probability: Optional[float] = None
    conformational_state: Optional[Union[str, "ConformationalStateEnum"]] = None
    structural_motif: Optional[str] = None
    domain_assignment: Optional[str] = None
    domain_id: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StructuralFeatureId):
            self.id = StructuralFeatureId(self.id)

        if self._is_empty(self.feature_type):
            self.MissingRequiredField("feature_type")
        if not isinstance(self.feature_type, StructuralFeatureTypeEnum):
            self.feature_type = StructuralFeatureTypeEnum(self.feature_type)

        if self.secondary_structure is not None and not isinstance(self.secondary_structure, SecondaryStructureEnum):
            self.secondary_structure = SecondaryStructureEnum(self.secondary_structure)

        if self.solvent_accessibility is not None and not isinstance(self.solvent_accessibility, float):
            self.solvent_accessibility = float(self.solvent_accessibility)

        if self.backbone_flexibility is not None and not isinstance(self.backbone_flexibility, float):
            self.backbone_flexibility = float(self.backbone_flexibility)

        if self.disorder_probability is not None and not isinstance(self.disorder_probability, float):
            self.disorder_probability = float(self.disorder_probability)

        if self.conformational_state is not None and not isinstance(self.conformational_state, ConformationalStateEnum):
            self.conformational_state = ConformationalStateEnum(self.conformational_state)

        if self.structural_motif is not None and not isinstance(self.structural_motif, str):
            self.structural_motif = str(self.structural_motif)

        if self.domain_assignment is not None and not isinstance(self.domain_assignment, str):
            self.domain_assignment = str(self.domain_assignment)

        if self.domain_id is not None and not isinstance(self.domain_id, str):
            self.domain_id = str(self.domain_id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LigandInteraction(AttributeGroup):
    """
    Small molecule/ligand interactions with proteins
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/LigandInteraction"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/LigandInteraction"
    class_name: ClassVar[str] = "LigandInteraction"
    class_model_uri: ClassVar[URIRef] = LAMBDA.LigandInteraction

    ligand_id: Union[str, URIorCURIE] = None
    ligand_name: str = None
    ligand_smiles: Optional[Union[str, SmilesString]] = None
    binding_affinity: Optional[float] = None
    binding_affinity_type: Optional[Union[str, "BindingAffinityTypeEnum"]] = None
    binding_affinity_unit: Optional[Union[str, "AffinityUnitEnum"]] = None
    interaction_type: Optional[Union[str, "InteractionTypeEnum"]] = None
    binding_site_residues: Optional[Union[str, list[str]]] = empty_list()
    is_cofactor: Optional[Union[bool, Bool]] = None
    is_drug_like: Optional[Union[bool, Bool]] = None
    druggability_score: Optional[float] = None
    interaction_distance: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.ligand_id):
            self.MissingRequiredField("ligand_id")
        if not isinstance(self.ligand_id, URIorCURIE):
            self.ligand_id = URIorCURIE(self.ligand_id)

        if self._is_empty(self.ligand_name):
            self.MissingRequiredField("ligand_name")
        if not isinstance(self.ligand_name, str):
            self.ligand_name = str(self.ligand_name)

        if self.ligand_smiles is not None and not isinstance(self.ligand_smiles, SmilesString):
            self.ligand_smiles = SmilesString(self.ligand_smiles)

        if self.binding_affinity is not None and not isinstance(self.binding_affinity, float):
            self.binding_affinity = float(self.binding_affinity)

        if self.binding_affinity_type is not None and not isinstance(self.binding_affinity_type, BindingAffinityTypeEnum):
            self.binding_affinity_type = BindingAffinityTypeEnum(self.binding_affinity_type)

        if self.binding_affinity_unit is not None and not isinstance(self.binding_affinity_unit, AffinityUnitEnum):
            self.binding_affinity_unit = AffinityUnitEnum(self.binding_affinity_unit)

        if self.interaction_type is not None and not isinstance(self.interaction_type, InteractionTypeEnum):
            self.interaction_type = InteractionTypeEnum(self.interaction_type)

        if not isinstance(self.binding_site_residues, list):
            self.binding_site_residues = [self.binding_site_residues] if self.binding_site_residues is not None else []
        self.binding_site_residues = [v if isinstance(v, str) else str(v) for v in self.binding_site_residues]

        if self.is_cofactor is not None and not isinstance(self.is_cofactor, Bool):
            self.is_cofactor = Bool(self.is_cofactor)

        if self.is_drug_like is not None and not isinstance(self.is_drug_like, Bool):
            self.is_drug_like = Bool(self.is_drug_like)

        if self.druggability_score is not None and not isinstance(self.druggability_score, float):
            self.druggability_score = float(self.druggability_score)

        if self.interaction_distance is not None and not isinstance(self.interaction_distance, float):
            self.interaction_distance = float(self.interaction_distance)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProteinProteinInteraction(ProteinAnnotation):
    """
    Protein-protein interactions and interfaces
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/ProteinProteinInteraction"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/ProteinProteinInteraction"
    class_name: ClassVar[str] = "ProteinProteinInteraction"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ProteinProteinInteraction

    id: Union[str, ProteinProteinInteractionId] = None
    protein_id: str = None
    partner_protein_id: str = None
    partner_chain_id: Optional[str] = None
    interface_residues: Optional[Union[str, list[str]]] = empty_list()
    partner_interface_residues: Optional[Union[str, list[str]]] = empty_list()
    interface_area: Optional[float] = None
    binding_energy: Optional[float] = None
    dissociation_constant: Optional[float] = None
    complex_stability: Optional[Union[str, "ComplexStabilityEnum"]] = None
    biological_assembly: Optional[Union[bool, Bool]] = None
    interaction_evidence: Optional[Union[Union[str, "InteractionEvidenceEnum"], list[Union[str, "InteractionEvidenceEnum"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ProteinProteinInteractionId):
            self.id = ProteinProteinInteractionId(self.id)

        if self._is_empty(self.partner_protein_id):
            self.MissingRequiredField("partner_protein_id")
        if not isinstance(self.partner_protein_id, str):
            self.partner_protein_id = str(self.partner_protein_id)

        if self.partner_chain_id is not None and not isinstance(self.partner_chain_id, str):
            self.partner_chain_id = str(self.partner_chain_id)

        if not isinstance(self.interface_residues, list):
            self.interface_residues = [self.interface_residues] if self.interface_residues is not None else []
        self.interface_residues = [v if isinstance(v, str) else str(v) for v in self.interface_residues]

        if not isinstance(self.partner_interface_residues, list):
            self.partner_interface_residues = [self.partner_interface_residues] if self.partner_interface_residues is not None else []
        self.partner_interface_residues = [v if isinstance(v, str) else str(v) for v in self.partner_interface_residues]

        if self.interface_area is not None and not isinstance(self.interface_area, float):
            self.interface_area = float(self.interface_area)

        if self.binding_energy is not None and not isinstance(self.binding_energy, float):
            self.binding_energy = float(self.binding_energy)

        if self.dissociation_constant is not None and not isinstance(self.dissociation_constant, float):
            self.dissociation_constant = float(self.dissociation_constant)

        if self.complex_stability is not None and not isinstance(self.complex_stability, ComplexStabilityEnum):
            self.complex_stability = ComplexStabilityEnum(self.complex_stability)

        if self.biological_assembly is not None and not isinstance(self.biological_assembly, Bool):
            self.biological_assembly = Bool(self.biological_assembly)

        if not isinstance(self.interaction_evidence, list):
            self.interaction_evidence = [self.interaction_evidence] if self.interaction_evidence is not None else []
        self.interaction_evidence = [v if isinstance(v, InteractionEvidenceEnum) else InteractionEvidenceEnum(v) for v in self.interaction_evidence]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MutationEffect(ProteinAnnotation):
    """
    Effects of mutations and variants on protein structure and function
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/MutationEffect"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/MutationEffect"
    class_name: ClassVar[str] = "MutationEffect"
    class_model_uri: ClassVar[URIRef] = LAMBDA.MutationEffect

    id: Union[str, MutationEffectId] = None
    protein_id: str = None
    mutation: str = None
    mutation_type: Optional[Union[str, "MutationTypeEnum"]] = None
    effect_on_stability: Optional[Union[str, "StabilityEffectEnum"]] = None
    delta_delta_g: Optional[float] = None
    effect_on_function: Optional[Union[str, "FunctionalEffectEnum"]] = None
    functional_impact_description: Optional[str] = None
    disease_association: Optional[str] = None
    omim_id: Optional[str] = None
    clinical_significance: Optional[Union[str, "ClinicalSignificanceEnum"]] = None
    allele_frequency: Optional[float] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MutationEffectId):
            self.id = MutationEffectId(self.id)

        if self._is_empty(self.mutation):
            self.MissingRequiredField("mutation")
        if not isinstance(self.mutation, str):
            self.mutation = str(self.mutation)

        if self.mutation_type is not None and not isinstance(self.mutation_type, MutationTypeEnum):
            self.mutation_type = MutationTypeEnum(self.mutation_type)

        if self.effect_on_stability is not None and not isinstance(self.effect_on_stability, StabilityEffectEnum):
            self.effect_on_stability = StabilityEffectEnum(self.effect_on_stability)

        if self.delta_delta_g is not None and not isinstance(self.delta_delta_g, float):
            self.delta_delta_g = float(self.delta_delta_g)

        if self.effect_on_function is not None and not isinstance(self.effect_on_function, FunctionalEffectEnum):
            self.effect_on_function = FunctionalEffectEnum(self.effect_on_function)

        if self.functional_impact_description is not None and not isinstance(self.functional_impact_description, str):
            self.functional_impact_description = str(self.functional_impact_description)

        if self.disease_association is not None and not isinstance(self.disease_association, str):
            self.disease_association = str(self.disease_association)

        if self.omim_id is not None and not isinstance(self.omim_id, str):
            self.omim_id = str(self.omim_id)

        if self.clinical_significance is not None and not isinstance(self.clinical_significance, ClinicalSignificanceEnum):
            self.clinical_significance = ClinicalSignificanceEnum(self.clinical_significance)

        if self.allele_frequency is not None and not isinstance(self.allele_frequency, float):
            self.allele_frequency = float(self.allele_frequency)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class BiophysicalProperty(AttributeGroup):
    """
    Measured or calculated biophysical properties
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/BiophysicalProperty"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/BiophysicalProperty"
    class_name: ClassVar[str] = "BiophysicalProperty"
    class_model_uri: ClassVar[URIRef] = LAMBDA.BiophysicalProperty

    property_type: Union[str, "BiophysicalPropertyEnum"] = None
    value: float = None
    unit: str = None
    error: Optional[float] = None
    measurement_conditions: Optional[Union[dict[Union[str, MeasurementConditionsId], Union[dict, "MeasurementConditions"]], list[Union[dict, "MeasurementConditions"]]]] = empty_dict()
    experimental_method: Optional[Union[str, "BiophysicalMethodEnum"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.property_type):
            self.MissingRequiredField("property_type")
        if not isinstance(self.property_type, BiophysicalPropertyEnum):
            self.property_type = BiophysicalPropertyEnum(self.property_type)

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        if self._is_empty(self.unit):
            self.MissingRequiredField("unit")
        if not isinstance(self.unit, str):
            self.unit = str(self.unit)

        if self.error is not None and not isinstance(self.error, float):
            self.error = float(self.error)

        self._normalize_inlined_as_list(slot_name="measurement_conditions", slot_type=MeasurementConditions, key_name="id", keyed=True)

        if self.experimental_method is not None and not isinstance(self.experimental_method, BiophysicalMethodEnum):
            self.experimental_method = BiophysicalMethodEnum(self.experimental_method)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConformationalEnsemble(NamedThing):
    """
    Ensemble of conformational states for a protein
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/ConformationalEnsemble"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/ConformationalEnsemble"
    class_name: ClassVar[str] = "ConformationalEnsemble"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ConformationalEnsemble

    id: Union[str, ConformationalEnsembleId] = None
    protein_id: str = None
    conformational_states: Optional[Union[Union[dict, "ConformationalState"], list[Union[dict, "ConformationalState"]]]] = empty_list()
    clustering_method: Optional[str] = None
    rmsd_threshold: Optional[float] = None
    transition_pathways: Optional[str] = None
    energy_landscape: Optional[str] = None
    principal_motions: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, ConformationalEnsembleId):
            self.id = ConformationalEnsembleId(self.id)

        if self._is_empty(self.protein_id):
            self.MissingRequiredField("protein_id")
        if not isinstance(self.protein_id, str):
            self.protein_id = str(self.protein_id)

        if not isinstance(self.conformational_states, list):
            self.conformational_states = [self.conformational_states] if self.conformational_states is not None else []
        self.conformational_states = [v if isinstance(v, ConformationalState) else ConformationalState(**as_dict(v)) for v in self.conformational_states]

        if self.clustering_method is not None and not isinstance(self.clustering_method, str):
            self.clustering_method = str(self.clustering_method)

        if self.rmsd_threshold is not None and not isinstance(self.rmsd_threshold, float):
            self.rmsd_threshold = float(self.rmsd_threshold)

        if self.transition_pathways is not None and not isinstance(self.transition_pathways, str):
            self.transition_pathways = str(self.transition_pathways)

        if self.energy_landscape is not None and not isinstance(self.energy_landscape, str):
            self.energy_landscape = str(self.energy_landscape)

        if not isinstance(self.principal_motions, list):
            self.principal_motions = [self.principal_motions] if self.principal_motions is not None else []
        self.principal_motions = [v if isinstance(v, str) else str(v) for v in self.principal_motions]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ConformationalState(AttributeGroup):
    """
    Individual conformational state
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/ConformationalState"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/ConformationalState"
    class_name: ClassVar[str] = "ConformationalState"
    class_model_uri: ClassVar[URIRef] = LAMBDA.ConformationalState

    state_id: str = None
    state_name: Optional[str] = None
    pdb_entries: Optional[Union[str, list[str]]] = empty_list()
    population: Optional[float] = None
    free_energy: Optional[float] = None
    rmsd_from_reference: Optional[float] = None
    characteristic_features: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.state_id):
            self.MissingRequiredField("state_id")
        if not isinstance(self.state_id, str):
            self.state_id = str(self.state_id)

        if self.state_name is not None and not isinstance(self.state_name, str):
            self.state_name = str(self.state_name)

        if not isinstance(self.pdb_entries, list):
            self.pdb_entries = [self.pdb_entries] if self.pdb_entries is not None else []
        self.pdb_entries = [v if isinstance(v, str) else str(v) for v in self.pdb_entries]

        if self.population is not None and not isinstance(self.population, float):
            self.population = float(self.population)

        if self.free_energy is not None and not isinstance(self.free_energy, float):
            self.free_energy = float(self.free_energy)

        if self.rmsd_from_reference is not None and not isinstance(self.rmsd_from_reference, float):
            self.rmsd_from_reference = float(self.rmsd_from_reference)

        if not isinstance(self.characteristic_features, list):
            self.characteristic_features = [self.characteristic_features] if self.characteristic_features is not None else []
        self.characteristic_features = [v if isinstance(v, str) else str(v) for v in self.characteristic_features]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PostTranslationalModification(ProteinAnnotation):
    """
    Post-translational modifications observed or predicted
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/PostTranslationalModification"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/PostTranslationalModification"
    class_name: ClassVar[str] = "PostTranslationalModification"
    class_model_uri: ClassVar[URIRef] = LAMBDA.PostTranslationalModification

    id: Union[str, PostTranslationalModificationId] = None
    protein_id: str = None
    modification_type: Union[str, "PTMTypeEnum"] = None
    modified_residue: str = None
    modification_group: Optional[str] = None
    mass_shift: Optional[float] = None
    functional_effect: Optional[str] = None
    regulatory_role: Optional[str] = None
    enzyme: Optional[str] = None
    removal_enzyme: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PostTranslationalModificationId):
            self.id = PostTranslationalModificationId(self.id)

        if self._is_empty(self.modification_type):
            self.MissingRequiredField("modification_type")
        if not isinstance(self.modification_type, PTMTypeEnum):
            self.modification_type = PTMTypeEnum(self.modification_type)

        if self._is_empty(self.modified_residue):
            self.MissingRequiredField("modified_residue")
        if not isinstance(self.modified_residue, str):
            self.modified_residue = str(self.modified_residue)

        if self.modification_group is not None and not isinstance(self.modification_group, str):
            self.modification_group = str(self.modification_group)

        if self.mass_shift is not None and not isinstance(self.mass_shift, float):
            self.mass_shift = float(self.mass_shift)

        if self.functional_effect is not None and not isinstance(self.functional_effect, str):
            self.functional_effect = str(self.functional_effect)

        if self.regulatory_role is not None and not isinstance(self.regulatory_role, str):
            self.regulatory_role = str(self.regulatory_role)

        if self.enzyme is not None and not isinstance(self.enzyme, str):
            self.enzyme = str(self.enzyme)

        if self.removal_enzyme is not None and not isinstance(self.removal_enzyme, str):
            self.removal_enzyme = str(self.removal_enzyme)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DatabaseCrossReference(AttributeGroup):
    """
    Cross-references to external databases
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/DatabaseCrossReference"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/DatabaseCrossReference"
    class_name: ClassVar[str] = "DatabaseCrossReference"
    class_model_uri: ClassVar[URIRef] = LAMBDA.DatabaseCrossReference

    database_name: Union[str, "DatabaseNameEnum"] = None
    database_id: str = None
    database_url: Optional[Union[str, URI]] = None
    last_updated: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.database_name):
            self.MissingRequiredField("database_name")
        if not isinstance(self.database_name, DatabaseNameEnum):
            self.database_name = DatabaseNameEnum(self.database_name)

        if self._is_empty(self.database_id):
            self.MissingRequiredField("database_id")
        if not isinstance(self.database_id, str):
            self.database_id = str(self.database_id)

        if self.database_url is not None and not isinstance(self.database_url, URI):
            self.database_url = URI(self.database_url)

        if self.last_updated is not None and not isinstance(self.last_updated, str):
            self.last_updated = str(self.last_updated)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EvolutionaryConservation(ProteinAnnotation):
    """
    Evolutionary conservation information
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/EvolutionaryConservation"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/EvolutionaryConservation"
    class_name: ClassVar[str] = "EvolutionaryConservation"
    class_model_uri: ClassVar[URIRef] = LAMBDA.EvolutionaryConservation

    id: Union[str, EvolutionaryConservationId] = None
    protein_id: str = None
    conservation_score: Optional[float] = None
    conserved_residues: Optional[Union[str, list[str]]] = empty_list()
    variable_residues: Optional[Union[str, list[str]]] = empty_list()
    conservation_method: Optional[str] = None
    alignment_depth: Optional[int] = None
    taxonomic_range: Optional[str] = None
    coevolved_residues: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EvolutionaryConservationId):
            self.id = EvolutionaryConservationId(self.id)

        if self.conservation_score is not None and not isinstance(self.conservation_score, float):
            self.conservation_score = float(self.conservation_score)

        if not isinstance(self.conserved_residues, list):
            self.conserved_residues = [self.conserved_residues] if self.conserved_residues is not None else []
        self.conserved_residues = [v if isinstance(v, str) else str(v) for v in self.conserved_residues]

        if not isinstance(self.variable_residues, list):
            self.variable_residues = [self.variable_residues] if self.variable_residues is not None else []
        self.variable_residues = [v if isinstance(v, str) else str(v) for v in self.variable_residues]

        if self.conservation_method is not None and not isinstance(self.conservation_method, str):
            self.conservation_method = str(self.conservation_method)

        if self.alignment_depth is not None and not isinstance(self.alignment_depth, int):
            self.alignment_depth = int(self.alignment_depth)

        if self.taxonomic_range is not None and not isinstance(self.taxonomic_range, str):
            self.taxonomic_range = str(self.taxonomic_range)

        if not isinstance(self.coevolved_residues, list):
            self.coevolved_residues = [self.coevolved_residues] if self.coevolved_residues is not None else []
        self.coevolved_residues = [v if isinstance(v, str) else str(v) for v in self.coevolved_residues]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AggregatedProteinView(NamedThing):
    """
    Aggregated view of all structural and functional data for a protein
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/AggregatedProteinView"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/AggregatedProteinView"
    class_name: ClassVar[str] = "AggregatedProteinView"
    class_model_uri: ClassVar[URIRef] = LAMBDA.AggregatedProteinView

    id: Union[str, AggregatedProteinViewId] = None
    uniprot_id: str = None
    protein_name: str = None
    organism: Optional[str] = None
    organism_id: Optional[int] = None
    pdb_entries: Optional[Union[str, list[str]]] = empty_list()
    functional_sites: Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, FunctionalSite]], list[Union[dict, FunctionalSite]]]] = empty_dict()
    structural_features: Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, StructuralFeature]], list[Union[dict, StructuralFeature]]]] = empty_dict()
    protein_interactions: Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, ProteinProteinInteraction]], list[Union[dict, ProteinProteinInteraction]]]] = empty_dict()
    ligand_interactions: Optional[Union[Union[dict, LigandInteraction], list[Union[dict, LigandInteraction]]]] = empty_list()
    mutations: Optional[Union[dict[Union[str, MutationEffectId], Union[dict, MutationEffect]], list[Union[dict, MutationEffect]]]] = empty_dict()
    ptms: Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, PostTranslationalModification]], list[Union[dict, PostTranslationalModification]]]] = empty_dict()
    biophysical_properties: Optional[Union[Union[dict, BiophysicalProperty], list[Union[dict, BiophysicalProperty]]]] = empty_list()
    conformational_ensemble: Optional[Union[dict, ConformationalEnsemble]] = None
    evolutionary_conservation: Optional[Union[dict, EvolutionaryConservation]] = None
    cross_references: Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, AggregatedProteinViewId):
            self.id = AggregatedProteinViewId(self.id)

        if self._is_empty(self.uniprot_id):
            self.MissingRequiredField("uniprot_id")
        if not isinstance(self.uniprot_id, str):
            self.uniprot_id = str(self.uniprot_id)

        if self._is_empty(self.protein_name):
            self.MissingRequiredField("protein_name")
        if not isinstance(self.protein_name, str):
            self.protein_name = str(self.protein_name)

        if self.organism is not None and not isinstance(self.organism, str):
            self.organism = str(self.organism)

        if self.organism_id is not None and not isinstance(self.organism_id, int):
            self.organism_id = int(self.organism_id)

        if not isinstance(self.pdb_entries, list):
            self.pdb_entries = [self.pdb_entries] if self.pdb_entries is not None else []
        self.pdb_entries = [v if isinstance(v, str) else str(v) for v in self.pdb_entries]

        self._normalize_inlined_as_list(slot_name="functional_sites", slot_type=FunctionalSite, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="structural_features", slot_type=StructuralFeature, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="protein_interactions", slot_type=ProteinProteinInteraction, key_name="id", keyed=True)

        if not isinstance(self.ligand_interactions, list):
            self.ligand_interactions = [self.ligand_interactions] if self.ligand_interactions is not None else []
        self.ligand_interactions = [v if isinstance(v, LigandInteraction) else LigandInteraction(**as_dict(v)) for v in self.ligand_interactions]

        self._normalize_inlined_as_list(slot_name="mutations", slot_type=MutationEffect, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="ptms", slot_type=PostTranslationalModification, key_name="id", keyed=True)

        if not isinstance(self.biophysical_properties, list):
            self.biophysical_properties = [self.biophysical_properties] if self.biophysical_properties is not None else []
        self.biophysical_properties = [v if isinstance(v, BiophysicalProperty) else BiophysicalProperty(**as_dict(v)) for v in self.biophysical_properties]

        if self.conformational_ensemble is not None and not isinstance(self.conformational_ensemble, ConformationalEnsemble):
            self.conformational_ensemble = ConformationalEnsemble(**as_dict(self.conformational_ensemble))

        if self.evolutionary_conservation is not None and not isinstance(self.evolutionary_conservation, EvolutionaryConservation):
            self.evolutionary_conservation = EvolutionaryConservation(**as_dict(self.evolutionary_conservation))

        if not isinstance(self.cross_references, list):
            self.cross_references = [self.cross_references] if self.cross_references is not None else []
        self.cross_references = [v if isinstance(v, DatabaseCrossReference) else DatabaseCrossReference(**as_dict(v)) for v in self.cross_references]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MeasurementConditions(NamedThing):
    """
    Conditions under which biophysical measurements were made
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = LAMBDA["functional_annotation/MeasurementConditions"]
    class_class_curie: ClassVar[str] = "lambda:functional_annotation/MeasurementConditions"
    class_name: ClassVar[str] = "MeasurementConditions"
    class_model_uri: ClassVar[URIRef] = LAMBDA.MeasurementConditions

    id: Union[str, MeasurementConditionsId] = None
    buffer_composition: Optional[Union[dict, BufferComposition]] = None
    ph: Optional[Union[dict, QuantityValue]] = None
    ionic_strength: Optional[Union[dict, QuantityValue]] = None
    temperature: Optional[Union[dict, QuantityValue]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, MeasurementConditionsId):
            self.id = MeasurementConditionsId(self.id)

        if self.buffer_composition is not None and not isinstance(self.buffer_composition, BufferComposition):
            self.buffer_composition = BufferComposition(**as_dict(self.buffer_composition))

        if self.ph is not None and not isinstance(self.ph, QuantityValue):
            self.ph = QuantityValue(**as_dict(self.ph))

        if self.ionic_strength is not None and not isinstance(self.ionic_strength, QuantityValue):
            self.ionic_strength = QuantityValue(**as_dict(self.ionic_strength))

        if self.temperature is not None and not isinstance(self.temperature, QuantityValue):
            self.temperature = QuantityValue(**as_dict(self.temperature))

        super().__post_init__(**kwargs)


# Enumerations
class FacilityEnum(EnumDefinitionImpl):
    """
    Major synchrotron and structural biology research facilities worldwide
    """
    NSLS_II = PermissibleValue(
        text="NSLS_II",
        title="National Synchrotron Light Source II",
        description="Fourth-generation synchrotron light source at Brookhaven National Laboratory, Upton, NY, USA",
        meaning=ROR["01q47ea17"])
    ALS = PermissibleValue(
        text="ALS",
        title="Advanced Light Source",
        description="""Third-generation synchrotron light source at Lawrence Berkeley National Laboratory, Berkeley, CA, USA""",
        meaning=ROR["02jbv0t02"])
    SSRL = PermissibleValue(
        text="SSRL",
        title="Stanford Synchrotron Radiation Lightsource",
        description="Synchrotron radiation facility at SLAC National Accelerator Laboratory, Menlo Park, CA, USA",
        meaning=ROR["05gzmn429"])
    ESRF = PermissibleValue(
        text="ESRF",
        title="European Synchrotron Radiation Facility",
        description="High-energy synchrotron facility in Grenoble, France - world's most intense X-ray source",
        meaning=ROR["02550n020"])
    DIAMOND = PermissibleValue(
        text="DIAMOND",
        title="Diamond Light Source",
        description="""UK's national synchrotron science facility at Harwell Science and Innovation Campus, Oxfordshire, UK""",
        meaning=ROR["05etxs293"])
    PHOTON_FACTORY = PermissibleValue(
        text="PHOTON_FACTORY",
        title="Photon Factory",
        description="""Synchrotron radiation facility at KEK (High Energy Accelerator Research Organization), Tsukuba, Japan""",
        meaning=ROR["01g5y5k24"])
    APS = PermissibleValue(
        text="APS",
        title="Advanced Photon Source",
        description="High-energy synchrotron at Argonne National Laboratory, Lemont, IL, USA",
        meaning=ROR["04qxsr837"])
    SPRING8 = PermissibleValue(
        text="SPRING8",
        title="SPring-8",
        description="Large-scale synchrotron radiation facility in Harima Science Park City, Hyogo, Japan",
        meaning=ROR["01xjv7358"])
    PETRA_III = PermissibleValue(
        text="PETRA_III",
        title="PETRA III",
        description="High-brilliance synchrotron radiation source at DESY, Hamburg, Germany",
        meaning=ROR["01js2sh04"])
    SOLEIL = PermissibleValue(
        text="SOLEIL",
        title="Synchrotron SOLEIL",
        description="French national synchrotron facility near Paris, France",
        meaning=ROR["01ydb3330"])
    AUSTRALIAN_SYNCHROTRON = PermissibleValue(
        text="AUSTRALIAN_SYNCHROTRON",
        title="Australian Synchrotron",
        description="Australia's national synchrotron facility in Melbourne, Victoria",
        meaning=ROR["03vk18a84"])
    EMSL = PermissibleValue(
        text="EMSL",
        title="Environmental Molecular Sciences Laboratory",
        description="DOE Office of Science user facility at PNNL with cryo-EM capabilities",
        meaning=ROR["05h992307"])
    SNS = PermissibleValue(
        text="SNS",
        title="Spallation Neutron Source",
        description="Accelerator-based pulsed neutron source at ORNL providing intense neutron beams",
        meaning=ROR["01qz5mb56"])
    HFIR = PermissibleValue(
        text="HFIR",
        title="High Flux Isotope Reactor",
        description="Reactor-based neutron source at ORNL with dedicated biology beamlines",
        meaning=ROR["01qz5mb56"])

    _defn = EnumDefinition(
        name="FacilityEnum",
        description="Major synchrotron and structural biology research facilities worldwide",
    )

class SampleTypeEnum(EnumDefinitionImpl):
    """
    Coarse kind of a sample, a one-word summary for search. What the sample actually contains - which proteins,
    strands, ligands and particles, in what roles, and which acts on which - is recorded in SampleComponent and
    SampleComponentInteraction.
    """
    protein = PermissibleValue(
        text="protein",
        description="Protein sample")
    nucleic_acid = PermissibleValue(
        text="nucleic_acid",
        description="Nucleic acid sample (DNA or RNA)")
    complex = PermissibleValue(
        text="complex",
        description="""A complex of two or more macromolecules, or of a macromolecule with its ligands; the components say which""")
    membrane_protein = PermissibleValue(
        text="membrane_protein",
        description="Membrane protein sample")
    virus = PermissibleValue(
        text="virus",
        description="Viral particle")
    organelle = PermissibleValue(
        text="organelle",
        description="Cellular organelle")
    cell = PermissibleValue(
        text="cell",
        description="Whole cell, as for cryo-electron tomography of a lamella")
    tissue = PermissibleValue(
        text="tissue",
        description="Tissue or tissue section")
    organism = PermissibleValue(
        text="organism",
        description="Whole small multicellular organism, or sections through one")
    organoid = PermissibleValue(
        text="organoid",
        description="Organoid, or sections through one")
    in_vitro = PermissibleValue(
        text="in_vitro",
        description="""Reconstituted system or mixture made outside a cell, such as purified proteins added to a lysate""")
    in_silico = PermissibleValue(
        text="in_silico",
        description="Simulated specimen that never existed physically")
    other = PermissibleValue(
        text="other",
        description="Any other kind of sample; say what it is in the description")

    _defn = EnumDefinition(
        name="SampleTypeEnum",
        description="""Coarse kind of a sample, a one-word summary for search. What the sample actually contains - which proteins, strands, ligands and particles, in what roles, and which acts on which - is recorded in SampleComponent and SampleComponentInteraction.""",
    )

class PreparationTypeEnum(EnumDefinitionImpl):
    """
    Types of sample preparation
    """
    cryo_em = PermissibleValue(
        text="cryo_em",
        description="Cryo-EM preparation")
    xray_crystallography = PermissibleValue(
        text="xray_crystallography",
        description="X-ray crystallography preparation")
    saxs = PermissibleValue(
        text="saxs",
        description="SAXS/WAXS preparation")
    sans = PermissibleValue(
        text="sans",
        description="SANS preparation")
    protein_expression = PermissibleValue(
        text="protein_expression",
        description="Protein expression in host cells")
    protein_purification = PermissibleValue(
        text="protein_purification",
        description="Protein purification")
    negative_stain = PermissibleValue(
        text="negative_stain",
        description="Negative stain EM preparation")

    _defn = EnumDefinition(
        name="PreparationTypeEnum",
        description="Types of sample preparation",
    )

class GridTypeEnum(EnumDefinitionImpl):
    """
    Types of EM grids
    """
    c_flat = PermissibleValue(
        text="c_flat",
        description="C-flat holey carbon grid")
    quantifoil = PermissibleValue(
        text="quantifoil",
        description="Quantifoil holey carbon grid")
    lacey_carbon = PermissibleValue(
        text="lacey_carbon",
        description="Lacey carbon grid")
    ultrathin_carbon = PermissibleValue(
        text="ultrathin_carbon",
        description="Ultrathin carbon film")
    gold = PermissibleValue(
        text="gold",
        description="Gold grid")

    _defn = EnumDefinition(
        name="GridTypeEnum",
        description="Types of EM grids",
    )

class GridMaterialEnum(EnumDefinitionImpl):
    """
    Materials used for EM grids
    """
    carbon = PermissibleValue(
        text="carbon",
        description="Carbon grid")
    gold = PermissibleValue(
        text="gold",
        description="Gold grid")
    graphene = PermissibleValue(
        text="graphene",
        description="Graphene grid")
    silicon_nitride = PermissibleValue(
        text="silicon_nitride",
        description="Silicon nitride grid")

    _defn = EnumDefinition(
        name="GridMaterialEnum",
        description="Materials used for EM grids",
    )

class VitrificationMethodEnum(EnumDefinitionImpl):
    """
    Methods for vitrification
    """
    plunge_freezing = PermissibleValue(
        text="plunge_freezing",
        description="Plunge freezing in liquid ethane")
    high_pressure_freezing = PermissibleValue(
        text="high_pressure_freezing",
        description="High pressure freezing")
    slam_freezing = PermissibleValue(
        text="slam_freezing",
        description="Slam freezing")

    _defn = EnumDefinition(
        name="VitrificationMethodEnum",
        description="Methods for vitrification",
    )

class SymmetryEnum(EnumDefinitionImpl):
    """
    Crystallographic and non-crystallographic symmetry groups for cryo-EM
    """
    C1 = PermissibleValue(
        text="C1",
        description="C1 symmetry (no symmetry)")
    C2 = PermissibleValue(
        text="C2",
        description="C2 cyclic symmetry (2-fold)")
    C3 = PermissibleValue(
        text="C3",
        description="C3 cyclic symmetry (3-fold)")
    C4 = PermissibleValue(
        text="C4",
        description="C4 cyclic symmetry (4-fold)")
    C5 = PermissibleValue(
        text="C5",
        description="C5 cyclic symmetry (5-fold)")
    C6 = PermissibleValue(
        text="C6",
        description="C6 cyclic symmetry (6-fold)")
    C7 = PermissibleValue(
        text="C7",
        description="C7 cyclic symmetry (7-fold)")
    C8 = PermissibleValue(
        text="C8",
        description="C8 cyclic symmetry (8-fold)")
    C9 = PermissibleValue(
        text="C9",
        description="C9 cyclic symmetry (9-fold)")
    C10 = PermissibleValue(
        text="C10",
        description="C10 cyclic symmetry (10-fold)")
    D2 = PermissibleValue(
        text="D2",
        description="D2 dihedral symmetry (2-fold)")
    D3 = PermissibleValue(
        text="D3",
        description="D3 dihedral symmetry (3-fold)")
    D4 = PermissibleValue(
        text="D4",
        description="D4 dihedral symmetry (4-fold)")
    D5 = PermissibleValue(
        text="D5",
        description="D5 dihedral symmetry (5-fold)")
    D6 = PermissibleValue(
        text="D6",
        description="D6 dihedral symmetry (6-fold)")
    D7 = PermissibleValue(
        text="D7",
        description="D7 dihedral symmetry (7-fold)")
    D8 = PermissibleValue(
        text="D8",
        description="D8 dihedral symmetry (8-fold)")
    D9 = PermissibleValue(
        text="D9",
        description="D9 dihedral symmetry (9-fold)")
    D10 = PermissibleValue(
        text="D10",
        description="D10 dihedral symmetry (10-fold)")
    T = PermissibleValue(
        text="T",
        description="Tetrahedral symmetry")
    O = PermissibleValue(
        text="O",
        description="Octahedral symmetry")
    I = PermissibleValue(
        text="I",
        description="Icosahedral symmetry")

    _defn = EnumDefinition(
        name="SymmetryEnum",
        description="Crystallographic and non-crystallographic symmetry groups for cryo-EM",
    )

class CrystallizationMethodEnum(EnumDefinitionImpl):
    """
    Methods for protein crystallization
    """
    vapor_diffusion_hanging = PermissibleValue(
        text="vapor_diffusion_hanging",
        description="Vapor diffusion hanging drop")
    vapor_diffusion_sitting = PermissibleValue(
        text="vapor_diffusion_sitting",
        description="Vapor diffusion sitting drop")
    batch = PermissibleValue(
        text="batch",
        description="Batch crystallization")
    microbatch = PermissibleValue(
        text="microbatch",
        description="Microbatch under oil")
    lcp = PermissibleValue(
        text="lcp",
        description="Lipidic cubic phase (LCP)")
    dialysis = PermissibleValue(
        text="dialysis",
        description="Dialysis method")
    free_interface_diffusion = PermissibleValue(
        text="free_interface_diffusion",
        description="Free interface diffusion")

    _defn = EnumDefinition(
        name="CrystallizationMethodEnum",
        description="Methods for protein crystallization",
    )

class InstrumentStatusEnum(EnumDefinitionImpl):
    """
    Operational status of instruments
    """
    operational = PermissibleValue(
        text="operational",
        description="Instrument is operational")
    maintenance = PermissibleValue(
        text="maintenance",
        description="Instrument under maintenance")
    offline = PermissibleValue(
        text="offline",
        description="Instrument is offline")
    commissioning = PermissibleValue(
        text="commissioning",
        description="Instrument being commissioned")

    _defn = EnumDefinition(
        name="InstrumentStatusEnum",
        description="Operational status of instruments",
    )

class InstrumentCategoryEnum(EnumDefinitionImpl):
    """
    Categories of instruments based on their nature and location
    """
    SYNCHROTRON_BEAMLINE = PermissibleValue(
        text="SYNCHROTRON_BEAMLINE",
        description="Beamline at a synchrotron light source",
        meaning=CHMO["0001084"])
    NEUTRON_BEAMLINE = PermissibleValue(
        text="NEUTRON_BEAMLINE",
        description="Beamline at a neutron source")
    XFEL_BEAMLINE = PermissibleValue(
        text="XFEL_BEAMLINE",
        description="Beamline at a free electron laser (X-ray FEL)")
    ELECTRON_MICROSCOPE = PermissibleValue(
        text="ELECTRON_MICROSCOPE",
        description="Electron microscope (TEM, SEM, cryo-EM)")
    BENCHTOP_XRAY = PermissibleValue(
        text="BENCHTOP_XRAY",
        description="Benchtop X-ray diffractometer or other laboratory X-ray source")
    OPTICAL_MICROSCOPE = PermissibleValue(
        text="OPTICAL_MICROSCOPE",
        description="Optical or fluorescence microscope")
    SPECTROMETER = PermissibleValue(
        text="SPECTROMETER",
        description="Spectroscopy instrument (FTIR, Raman, mass spec, etc.)")

    _defn = EnumDefinition(
        name="InstrumentCategoryEnum",
        description="Categories of instruments based on their nature and location",
    )

class FacilityTypeEnum(EnumDefinitionImpl):
    """
    Types of research facilities
    """
    SYNCHROTRON = PermissibleValue(
        text="SYNCHROTRON",
        description="Synchrotron light source facility")
    NEUTRON_SOURCE = PermissibleValue(
        text="NEUTRON_SOURCE",
        description="Neutron scattering facility (reactor or spallation source)")
    FREE_ELECTRON_LASER = PermissibleValue(
        text="FREE_ELECTRON_LASER",
        description="Free electron laser facility (XFEL)")
    CRYOEM_CENTER = PermissibleValue(
        text="CRYOEM_CENTER",
        description="Dedicated cryo-electron microscopy center")

    _defn = EnumDefinition(
        name="FacilityTypeEnum",
        description="Types of research facilities",
    )

class BeamlineEnum(EnumDefinitionImpl):
    """
    Specific beamline instances at DOE and other major structural biology facilities
    """
    ALS_SIBYLS = PermissibleValue(
        text="ALS_SIBYLS",
        title="SIBYLS (BL12.3.1)",
        description="""Structurally Integrated Biology for Life Sciences - dual SAXS/WAXS and macromolecular crystallography beamline""")
    ALS_BL501 = PermissibleValue(
        text="ALS_BL501",
        title="ALS BL5.0.1",
        description="Protein crystallography beamline at the Advanced Light Source")
    ALS_BL502 = PermissibleValue(
        text="ALS_BL502",
        title="ALS BL5.0.2",
        description="Protein crystallography beamline at the Advanced Light Source")
    ALS_BL821 = PermissibleValue(
        text="ALS_BL821",
        title="ALS BL8.2.1",
        description="Protein crystallography beamline at the Advanced Light Source")
    ALS_BL822 = PermissibleValue(
        text="ALS_BL822",
        title="ALS BL8.2.2",
        description="Protein crystallography beamline at the Advanced Light Source")
    ALS_BL831 = PermissibleValue(
        text="ALS_BL831",
        title="ALS BL8.3.1",
        description="High-throughput macromolecular crystallography beamline")
    ALS_BL832 = PermissibleValue(
        text="ALS_BL832",
        title="ALS BL8.3.2",
        description="""Hard X-ray micro-tomography beamline for non-destructive 3D imaging. Provides high-resolution micro-CT capabilities for biological, geological, and materials samples. Supports absorption and phase contrast imaging modes.""")
    ALS_BL1222 = PermissibleValue(
        text="ALS_BL1222",
        title="ALS BL12.2.2",
        description="High-throughput macromolecular crystallography beamline")
    NSLS2_FMX = PermissibleValue(
        text="NSLS2_FMX",
        title="FMX (17-ID-1)",
        description="Frontier Microfocus Macromolecular Crystallography beamline for challenging small crystals")
    NSLS2_AMX = PermissibleValue(
        text="NSLS2_AMX",
        title="AMX (17-ID-2)",
        description="Automated Macromolecular Crystallography beamline for high-throughput structure determination")
    NSLS2_NYX = PermissibleValue(
        text="NSLS2_NYX",
        title="NYX (19-ID)",
        description="Newest crystallography beamline for rapid data collection")
    NSLS2_LIX = PermissibleValue(
        text="NSLS2_LIX",
        title="LiX (16-ID)",
        description="Life Science X-ray Scattering beamline for solution SAXS/WAXS")
    APS_GMCA_23IDB = PermissibleValue(
        text="APS_GMCA_23IDB",
        title="GM/CA 23-ID-B",
        description="General Medical Sciences and Cancer Institutes Collaborative Access Team - microfocus beamline")
    APS_GMCA_23IDD = PermissibleValue(
        text="APS_GMCA_23IDD",
        title="GM/CA 23-ID-D",
        description="General Medical Sciences and Cancer Institutes Collaborative Access Team - standard beamline")
    APS_LSCAT_21ID = PermissibleValue(
        text="APS_LSCAT_21ID",
        title="LS-CAT (21-ID)",
        description="Life Sciences Collaborative Access Team beamline")
    APS_LSCAT_21IDD = PermissibleValue(
        text="APS_LSCAT_21IDD",
        title="LS-CAT 21-ID-D",
        description="""Life Sciences Collaborative Access Team - undulator station D for macromolecular crystallography""")
    APS_LSCAT_21IDF = PermissibleValue(
        text="APS_LSCAT_21IDF",
        title="LS-CAT 21-ID-F",
        description="""Life Sciences Collaborative Access Team - undulator station F for macromolecular crystallography""")
    APS_LSCAT_21IDG = PermissibleValue(
        text="APS_LSCAT_21IDG",
        title="LS-CAT 21-ID-G",
        description="""Life Sciences Collaborative Access Team - undulator station G for macromolecular crystallography""")
    APS_NECAT_24IDC = PermissibleValue(
        text="APS_NECAT_24IDC",
        title="NE-CAT 24-ID-C",
        description="Northeastern Collaborative Access Team - microfocus beamline")
    APS_NECAT_24IDE = PermissibleValue(
        text="APS_NECAT_24IDE",
        title="NE-CAT 24-ID-E",
        description="Northeastern Collaborative Access Team - standard beamline")
    APS_SERCAT_22ID = PermissibleValue(
        text="APS_SERCAT_22ID",
        title="SER-CAT (22-ID)",
        description="Southeast Regional Collaborative Access Team - insertion device beamline")
    APS_SERCAT_22BM = PermissibleValue(
        text="APS_SERCAT_22BM",
        title="SER-CAT (22-BM)",
        description="Southeast Regional Collaborative Access Team - bending magnet beamline")
    APS_SBCCAT_19ID = PermissibleValue(
        text="APS_SBCCAT_19ID",
        title="SBC-CAT (19-ID)",
        description="Structural Biology Center Collaborative Access Team beamline")
    APS_SBCCAT_19BM = PermissibleValue(
        text="APS_SBCCAT_19BM",
        title="SBC-CAT (19-BM)",
        description="""Structural Biology Center Collaborative Access Team - bending magnet beamline for macromolecular crystallography""")
    APS_BIOCARS_14ID = PermissibleValue(
        text="APS_BIOCARS_14ID",
        title="BioCARS (14-ID)",
        description="Center for Advanced Radiation Sources - time-resolved crystallography")
    APS_BIOCAT_18ID = PermissibleValue(
        text="APS_BIOCAT_18ID",
        title="BioCAT (18-ID)",
        description="Biophysics Collaborative Access Team - fiber diffraction and SAXS")
    APS_IMCACAT_17ID = PermissibleValue(
        text="APS_IMCACAT_17ID",
        title="IMCA-CAT (17-ID)",
        description="Industrial Macromolecular Crystallography Association Collaborative Access Team")
    SSRL_BL92 = PermissibleValue(
        text="SSRL_BL92",
        title="SSRL BL9-2",
        description="Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource")
    SSRL_BL121 = PermissibleValue(
        text="SSRL_BL121",
        title="SSRL BL12-1",
        description="""Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource with full remote access for MAD, SAD, and monochromatic data collection""")
    SSRL_BL122 = PermissibleValue(
        text="SSRL_BL122",
        title="SSRL BL12-2",
        description="Solution scattering beamline for SAXS/WAXS at Stanford Synchrotron Radiation Lightsource")
    SSRL_BL141 = PermissibleValue(
        text="SSRL_BL141",
        title="SSRL BL14-1",
        description="Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource")
    SNS_MANDI = PermissibleValue(
        text="SNS_MANDI",
        title="MaNDi",
        description="Macromolecular Neutron Diffractometer for neutron protein crystallography")
    HFIR_IMAGINE = PermissibleValue(
        text="HFIR_IMAGINE",
        title="IMAGINE",
        description="Image plate single crystal diffractometer for neutron protein crystallography")
    SNS_BIOSANS = PermissibleValue(
        text="SNS_BIOSANS",
        title="Bio-SANS",
        description="Biological Small-Angle Neutron Scattering instrument")
    SNS_EQSANS = PermissibleValue(
        text="SNS_EQSANS",
        title="EQ-SANS",
        description="Extended Q-Range Small-Angle Neutron Scattering instrument")

    _defn = EnumDefinition(
        name="BeamlineEnum",
        description="Specific beamline instances at DOE and other major structural biology facilities",
    )

class ImagingModeEnum(EnumDefinitionImpl):
    """
    Imaging modes for electron microscopy
    """
    EFTEM = PermissibleValue(
        text="EFTEM",
        description="Energy-filtered transmission electron microscopy")
    TEM = PermissibleValue(
        text="TEM",
        description="Transmission electron microscopy")
    STEM = PermissibleValue(
        text="STEM",
        description="Scanning transmission electron microscopy")

    _defn = EnumDefinition(
        name="ImagingModeEnum",
        description="Imaging modes for electron microscopy",
    )

class DetectorTypeEnum(EnumDefinitionImpl):
    """
    DEPRECATED: Use DetectorTechnologyEnum instead. Legacy enum mixing technologies and brands.
    """
    direct_electron = PermissibleValue(
        text="direct_electron",
        description="Direct electron detector")
    ccd = PermissibleValue(
        text="ccd",
        description="CCD camera")
    cmos = PermissibleValue(
        text="cmos",
        description="CMOS detector")
    hybrid_pixel = PermissibleValue(
        text="hybrid_pixel",
        description="Hybrid pixel detector")
    eiger = PermissibleValue(
        text="eiger",
        description="Dectris EIGER detector (hybrid photon counting)")
    pilatus = PermissibleValue(
        text="pilatus",
        description="Dectris PILATUS detector")
    rayonix = PermissibleValue(
        text="rayonix",
        description="Rayonix CCD detector")
    adsc = PermissibleValue(
        text="adsc",
        description="ADSC CCD detector")
    mar = PermissibleValue(
        text="mar",
        description="MAR CCD or imaging plate detector")

    _defn = EnumDefinition(
        name="DetectorTypeEnum",
        description="DEPRECATED: Use DetectorTechnologyEnum instead. Legacy enum mixing technologies and brands.",
    )

class DetectorTechnologyEnum(EnumDefinitionImpl):
    """
    Generic detector technologies for structural biology imaging
    """
    direct_electron_detector = PermissibleValue(
        text="direct_electron_detector",
        description="""Direct electron detector for cryo-EM (e.g., Gatan K2/K3, ThermoFisher Falcon, DirectElectron DE-64)""")
    ccd = PermissibleValue(
        text="ccd",
        description="Charge-coupled device camera")
    cmos = PermissibleValue(
        text="cmos",
        description="Complementary metal-oxide-semiconductor detector")
    hybrid_photon_counting = PermissibleValue(
        text="hybrid_photon_counting",
        description="Hybrid pixel photon counting detector for X-ray crystallography")
    scintillator_coupled = PermissibleValue(
        text="scintillator_coupled",
        description="Scintillator-coupled indirect detection")
    imaging_plate = PermissibleValue(
        text="imaging_plate",
        description="Imaging plate detector")
    film = PermissibleValue(
        text="film",
        description="Photographic film")

    _defn = EnumDefinition(
        name="DetectorTechnologyEnum",
        description="Generic detector technologies for structural biology imaging",
    )

class DetectorModeEnum(EnumDefinitionImpl):
    """
    Operating modes for detectors during data collection
    """
    counting = PermissibleValue(
        text="counting",
        description="Electron/photon counting mode")
    integrating = PermissibleValue(
        text="integrating",
        description="Integrating mode (analog)")
    super_resolution = PermissibleValue(
        text="super_resolution",
        description="Super-resolution mode with oversampling")
    linear = PermissibleValue(
        text="linear",
        description="Linear response mode")
    correlated_double_sampling = PermissibleValue(
        text="correlated_double_sampling",
        description="Correlated double sampling mode")

    _defn = EnumDefinition(
        name="DetectorModeEnum",
        description="Operating modes for detectors during data collection",
    )

class XRaySourceTypeEnum(EnumDefinitionImpl):
    """
    Types of X-ray sources
    """
    synchrotron = PermissibleValue(
        text="synchrotron",
        description="Synchrotron radiation source")
    rotating_anode = PermissibleValue(
        text="rotating_anode",
        description="Rotating anode generator")
    microfocus = PermissibleValue(
        text="microfocus",
        description="Microfocus sealed tube")
    metal_jet = PermissibleValue(
        text="metal_jet",
        description="Liquid metal jet source")

    _defn = EnumDefinition(
        name="XRaySourceTypeEnum",
        description="Types of X-ray sources",
    )

class TechniqueEnum(EnumDefinitionImpl):
    """
    Structural biology techniques
    """
    cryo_em = PermissibleValue(
        text="cryo_em",
        description="Cryo-electron microscopy",
        meaning=CHMO["0002413"])
    xray_crystallography = PermissibleValue(
        text="xray_crystallography",
        description="X-ray crystallography",
        meaning=CHMO["0000156"])
    saxs = PermissibleValue(
        text="saxs",
        description="Small-angle X-ray scattering",
        meaning=CHMO["0000204"])
    waxs = PermissibleValue(
        text="waxs",
        description="Wide-angle X-ray scattering",
        meaning=CHMO["0000207"])
    sans = PermissibleValue(
        text="sans",
        description="Small-angle neutron scattering",
        meaning=CHMO["0000184"])
    cryo_et = PermissibleValue(
        text="cryo_et",
        description="Cryo-electron tomography",
        meaning=CHMO["0002413"])
    electron_microscopy = PermissibleValue(
        text="electron_microscopy",
        description="General electron microscopy",
        meaning=CHMO["0000068"])
    mass_spectrometry = PermissibleValue(
        text="mass_spectrometry",
        description="Mass spectrometry",
        meaning=CHMO["0000470"])
    xas = PermissibleValue(
        text="xas",
        description="X-ray absorption spectroscopy",
        meaning=CHMO["0000298"])
    xanes = PermissibleValue(
        text="xanes",
        description="X-ray absorption near edge structure spectroscopy",
        meaning=CHMO["0000305"])
    exafs = PermissibleValue(
        text="exafs",
        description="Extended X-ray absorption fine structure spectroscopy",
        meaning=CHMO["0000300"])
    xmcd = PermissibleValue(
        text="xmcd",
        description="X-ray magnetic circular dichroism")
    neutron_crystallography = PermissibleValue(
        text="neutron_crystallography",
        description="Neutron macromolecular crystallography",
        meaning=CHMO["0000182"])
    fiber_diffraction = PermissibleValue(
        text="fiber_diffraction",
        description="Fiber diffraction for structural analysis of fibrous samples",
        meaning=CHMO["0000156"])
    time_resolved_crystallography = PermissibleValue(
        text="time_resolved_crystallography",
        description="Time-resolved macromolecular crystallography",
        meaning=CHMO["0000156"])
    xray_tomography = PermissibleValue(
        text="xray_tomography",
        description="X-ray computed tomography (micro-CT) for 3D imaging",
        meaning=CHMO["0002743"])
    microed = PermissibleValue(
        text="microed",
        description="Micro-electron diffraction for atomic-resolution structure determination from microcrystals")
    solution_nmr = PermissibleValue(
        text="solution_nmr",
        description="""Solution-state nuclear magnetic resonance spectroscopy for structure determination of molecules in solution""",
        meaning=CHMO["0002397"])
    solid_state_nmr = PermissibleValue(
        text="solid_state_nmr",
        description="Solid-state nuclear magnetic resonance spectroscopy")
    powder_diffraction = PermissibleValue(
        text="powder_diffraction",
        description="Powder diffraction")
    epr = PermissibleValue(
        text="epr",
        description="Electron paramagnetic resonance spectroscopy")
    fluorescence_transfer = PermissibleValue(
        text="fluorescence_transfer",
        description="Fluorescence resonance energy transfer as a structural restraint")
    infrared_spectroscopy = PermissibleValue(
        text="infrared_spectroscopy",
        description="Infrared spectroscopy")
    integrative_modeling = PermissibleValue(
        text="integrative_modeling",
        description="Integrative or hybrid modelling from several kinds of data")
    molecular_dynamics = PermissibleValue(
        text="molecular_dynamics",
        description="Molecular dynamics simulation",
        meaning=SIO["000983"])

    _defn = EnumDefinition(
        name="TechniqueEnum",
        description="Structural biology techniques",
    )

class MDEnsembleEnum(EnumDefinitionImpl):
    """
    Thermodynamic ensemble for MD simulation
    """
    nve = PermissibleValue(
        text="nve",
        description="Microcanonical ensemble (constant energy, volume, particle number)")
    nvt = PermissibleValue(
        text="nvt",
        description="Canonical ensemble (constant temperature, volume, particle number)")
    npt = PermissibleValue(
        text="npt",
        description="Isothermal-isobaric ensemble (constant temperature, pressure, particle number)")

    _defn = EnumDefinition(
        name="MDEnsembleEnum",
        description="Thermodynamic ensemble for MD simulation",
    )

class MDStageEnum(EnumDefinitionImpl):
    """
    Stage within a multi-step MD simulation pipeline
    """
    parameterization = PermissibleValue(
        text="parameterization",
        description="Ligand parameterization and charge assignment (e.g., antechamber, parmchk2)")
    topology_building = PermissibleValue(
        text="topology_building",
        description="System topology construction and solvation (e.g., tleap, pdb2gmx)")
    hydrogen_mass_repartitioning = PermissibleValue(
        text="hydrogen_mass_repartitioning",
        description="Hydrogen mass repartitioning for larger timesteps (parmed HMR)")
    minimization_restrained = PermissibleValue(
        text="minimization_restrained",
        description="Energy minimization with positional restraints on solute")
    minimization_unrestrained = PermissibleValue(
        text="minimization_unrestrained",
        description="Energy minimization without restraints")
    heating = PermissibleValue(
        text="heating",
        description="Gradual heating from low temperature to target temperature (NVT)")
    equilibration_restrained = PermissibleValue(
        text="equilibration_restrained",
        description="NPT equilibration with positional restraints")
    equilibration_unrestrained = PermissibleValue(
        text="equilibration_unrestrained",
        description="NPT equilibration without restraints")
    production = PermissibleValue(
        text="production",
        description="Production MD data collection")

    _defn = EnumDefinition(
        name="MDStageEnum",
        description="Stage within a multi-step MD simulation pipeline",
    )

class ProcessingStatusEnum(EnumDefinitionImpl):
    """
    Processing status
    """
    collected = PermissibleValue(
        text="collected",
        description="Data has been collected but not yet processed")
    raw = PermissibleValue(
        text="raw",
        description="Raw data")
    preprocessing = PermissibleValue(
        text="preprocessing",
        description="Being preprocessed")
    processing = PermissibleValue(
        text="processing",
        description="Being processed")
    completed = PermissibleValue(
        text="completed",
        description="Processing completed")
    failed = PermissibleValue(
        text="failed",
        description="Processing failed")

    _defn = EnumDefinition(
        name="ProcessingStatusEnum",
        description="Processing status",
    )

class WorkflowTypeEnum(EnumDefinitionImpl):
    """
    Types of processing workflows
    """
    motion_correction = PermissibleValue(
        text="motion_correction",
        description="Motion correction for cryo-EM")
    ctf_estimation = PermissibleValue(
        text="ctf_estimation",
        description="CTF estimation")
    particle_picking = PermissibleValue(
        text="particle_picking",
        description="Particle picking")
    classification_2d = PermissibleValue(
        text="classification_2d",
        description="2D classification")
    classification_3d = PermissibleValue(
        text="classification_3d",
        description="3D classification")
    refinement = PermissibleValue(
        text="refinement",
        description="3D refinement")
    model_building = PermissibleValue(
        text="model_building",
        description="Atomic model building")
    phasing = PermissibleValue(
        text="phasing",
        description="Phase determination")
    integration = PermissibleValue(
        text="integration",
        description="Data integration")
    scaling = PermissibleValue(
        text="scaling",
        description="Data scaling")
    saxs_analysis = PermissibleValue(
        text="saxs_analysis",
        description="SAXS data analysis")
    xas_normalization = PermissibleValue(
        text="xas_normalization",
        description="XAS data normalization and background subtraction")
    xanes_analysis = PermissibleValue(
        text="xanes_analysis",
        description="XANES spectral analysis and edge fitting")
    exafs_analysis = PermissibleValue(
        text="exafs_analysis",
        description="EXAFS data analysis and shell fitting")
    em_2d_classification = PermissibleValue(
        text="em_2d_classification",
        description="EM 2D classification")
    mass_spec_deconvolution = PermissibleValue(
        text="mass_spec_deconvolution",
        description="Mass spectrometry deconvolution")
    particle_extraction = PermissibleValue(
        text="particle_extraction",
        description="Particle extraction from micrographs")
    ab_initio = PermissibleValue(
        text="ab_initio",
        description="Ab initio 3D reconstruction")
    postprocessing = PermissibleValue(
        text="postprocessing",
        description="Map post-processing and sharpening")
    map_validation = PermissibleValue(
        text="map_validation",
        description="3D map validation")
    model_refinement = PermissibleValue(
        text="model_refinement",
        description="Atomic model refinement")
    model_validation = PermissibleValue(
        text="model_validation",
        description="Model validation and quality assessment")
    structure_prediction = PermissibleValue(
        text="structure_prediction",
        description="""Prediction of an atomic model from sequence, with no experimental data (e.g., AlphaFold, RoseTTAFold, Boltz)""")
    heterogeneity_analysis = PermissibleValue(
        text="heterogeneity_analysis",
        description="""Analysis of conformational or compositional heterogeneity across particles, discrete or continuous, that assigns particles to states or places them on a latent space (e.g., cryoDRGN, RECOVAR, 3DVA)""")
    particle_to_model_inference = PermissibleValue(
        text="particle_to_model_inference",
        description="""An atomic model inferred directly from particle images, with no reconstructed map in between, usually guided by a structure-prediction prior and refining particle poses as it goes (e.g., Fold'EM)""")
    tilt_series_alignment = PermissibleValue(
        text="tilt_series_alignment",
        description="""Alignment of the images of a tilt series to a common tilt axis, by fiducial tracking, patch tracking or projection matching (e.g., IMOD etomo, AreTomo)""")
    tomogram_reconstruction = PermissibleValue(
        text="tomogram_reconstruction",
        description="""Reconstruction of a tomogram from an aligned tilt series (e.g., weighted back-projection, SART, SIRT)""")
    ctf_correction = PermissibleValue(
        text="ctf_correction",
        description="""Correction of images or a tomogram for the contrast transfer function, as distinct from estimating it (e.g., phase flipping, 3D CTF correction in novaCTF)""")
    denoising = PermissibleValue(
        text="denoising",
        description="""Noise reduction of images or volumes, often by a trained network (e.g., cryoCARE, Topaz-Denoise, IsoNet)""")
    segmentation = PermissibleValue(
        text="segmentation",
        description="""Labelling voxels of a tomogram or map as belonging to a structure such as a membrane, filament or organelle (e.g., MemBrain, Amira, membrain-seg)""")
    template_matching = PermissibleValue(
        text="template_matching",
        description="""Locating copies of a known structure in a tomogram or micrograph by cross-correlation with a template (e.g., pytom-match-pick, GAPSTOP, 2DTM)""")
    subtomogram_averaging = PermissibleValue(
        text="subtomogram_averaging",
        description="""Alignment and averaging of subvolumes extracted from tomograms to obtain a higher-resolution map of a repeated structure (e.g., RELION, Warp/M, Dynamo, emClarity)""")
    md_system_setup = PermissibleValue(
        text="md_system_setup",
        description="MD system preparation - parameterization, solvation, topology building")
    md_minimization = PermissibleValue(
        text="md_minimization",
        description="Energy minimization prior to MD simulation")
    md_equilibration = PermissibleValue(
        text="md_equilibration",
        description="MD equilibration - heating and NPT/NVT equilibration phases")
    md_production = PermissibleValue(
        text="md_production",
        description="Production molecular dynamics simulation")
    md_analysis = PermissibleValue(
        text="md_analysis",
        description="Post-simulation trajectory analysis (RMSD, RMSF, clustering, etc.)")

    _defn = EnumDefinition(
        name="WorkflowTypeEnum",
        description="Types of processing workflows",
    )

class FileFormatEnum(EnumDefinitionImpl):
    """
    File formats
    """
    mrc = PermissibleValue(
        text="mrc",
        description="MRC format for EM data")
    tiff = PermissibleValue(
        text="tiff",
        description="TIFF image format")
    hdf5 = PermissibleValue(
        text="hdf5",
        description="HDF5 hierarchical data format")
    star = PermissibleValue(
        text="star",
        description="STAR format for metadata")
    pdb = PermissibleValue(
        text="pdb",
        description="PDB coordinate format")
    mmcif = PermissibleValue(
        text="mmcif",
        description="mmCIF format")
    mtz = PermissibleValue(
        text="mtz",
        description="MTZ reflection format")
    cbf = PermissibleValue(
        text="cbf",
        description="Crystallographic Binary Format")
    cbf_zst = PermissibleValue(
        text="cbf_zst",
        description="Zstandard-compressed CBF format")
    img = PermissibleValue(
        text="img",
        description="Generic diffraction image format")
    h5 = PermissibleValue(
        text="h5",
        description="HDF5 format (alternative extension)")
    ascii = PermissibleValue(
        text="ascii",
        description="ASCII text format")
    thermo_raw = PermissibleValue(
        text="thermo_raw",
        description="Thermo Fisher RAW format")
    zip = PermissibleValue(
        text="zip",
        description="ZIP compressed archive")
    tar = PermissibleValue(
        text="tar",
        description="TAR archive format")
    mrcs = PermissibleValue(
        text="mrcs",
        description="MRC stack format for particle stacks")
    eer = PermissibleValue(
        text="eer",
        description="EER format for electron counting")
    cs = PermissibleValue(
        text="cs",
        description="CryoSPARC format")
    json = PermissibleValue(
        text="json",
        description="JSON data format")
    csv = PermissibleValue(
        text="csv",
        description="Comma-separated values format")
    ccp4 = PermissibleValue(
        text="ccp4",
        description="CCP4 map format")
    gz = PermissibleValue(
        text="gz",
        description="Gzip compressed format")
    pdf = PermissibleValue(
        text="pdf",
        description="Portable Document Format, as for a validation report")
    nmr_star = PermissibleValue(
        text="nmr_star",
        description="""NMR-STAR format for NMR data (chemical shifts, restraints, sample conditions), as distributed by BMRB""")
    other = PermissibleValue(
        text="other",
        description="A format with no value of its own here; DataFile.description names it")
    yaml = PermissibleValue(
        text="yaml",
        description="YAML text format (e.g., a facility acquisition protocol sheet)")
    mdoc = PermissibleValue(
        text="mdoc",
        description="""SerialEM autodoc metadata sidecar (.mdoc): per-image or per-tile acquisition parameters for an MRC or TIFF file""")
    nav = PermissibleValue(
        text="nav",
        description="""SerialEM navigator file (.nav): acquisition targets with stage coordinates and the maps they were picked from""")
    dm4 = PermissibleValue(
        text="dm4",
        description="Gatan DigitalMicrograph 4 image format (.dm4), commonly used for K2/K3 gain references")
    mol2 = PermissibleValue(
        text="mol2",
        description="Tripos MOL2 format for parameterized small molecules")
    sdf = PermissibleValue(
        text="sdf",
        description="Structure-Data File format for chemical structures")
    frcmod = PermissibleValue(
        text="frcmod",
        description="Amber force field modification file")
    prmtop = PermissibleValue(
        text="prmtop",
        description="Amber topology (parameter/topology) file")
    inpcrd = PermissibleValue(
        text="inpcrd",
        description="Amber initial coordinates file")
    rst7 = PermissibleValue(
        text="rst7",
        description="Amber restart file (ASCII coordinates/velocities)")
    netcdf = PermissibleValue(
        text="netcdf",
        description="NetCDF trajectory format (Amber mdcrd binary)")
    dcd = PermissibleValue(
        text="dcd",
        description="DCD trajectory format (CHARMM/NAMD)")
    xtc = PermissibleValue(
        text="xtc",
        description="XTC compressed trajectory format (GROMACS)")
    trr = PermissibleValue(
        text="trr",
        description="TRR full-precision trajectory format (GROMACS)")
    gro = PermissibleValue(
        text="gro",
        description="GROMACS coordinate file format")
    top = PermissibleValue(
        text="top",
        description="GROMACS topology file format")
    tpr = PermissibleValue(
        text="tpr",
        description="GROMACS portable binary run input (topology and simulation parameters)")
    itp = PermissibleValue(
        text="itp",
        description="GROMACS include topology file")
    mdp = PermissibleValue(
        text="mdp",
        description="GROMACS molecular dynamics parameter file")
    cpt = PermissibleValue(
        text="cpt",
        description="GROMACS checkpoint file")
    edr = PermissibleValue(
        text="edr",
        description="GROMACS binary energy file")
    mdc = PermissibleValue(
        text="mdc",
        description="MDCompress compressed molecular dynamics trajectory")
    toml = PermissibleValue(
        text="toml",
        description="TOML configuration or metadata file")
    png = PermissibleValue(
        text="png",
        description="Portable Network Graphics image")
    lib = PermissibleValue(
        text="lib",
        description="Amber residue library file")
    ome_zarr = PermissibleValue(
        text="ome_zarr",
        description="OME-Zarr (OME-NGFF) chunked, multiscale array, as used for tomograms and segmentation masks")
    tlt = PermissibleValue(
        text="tlt",
        description="""Tilt angle list with one angle per line, as written by IMOD (.tlt for refined angles, .rawtlt for nominal)""")
    xf = PermissibleValue(
        text="xf",
        description="IMOD linear transform file, one 2D transform per tilt image (.xf)")
    aln = PermissibleValue(
        text="aln",
        description="AreTomo tilt-series alignment file (.aln)")
    ndjson = PermissibleValue(
        text="ndjson",
        description="Newline-delimited JSON, one record per line, as used for point and oriented-point annotations")
    imod_model = PermissibleValue(
        text="imod_model",
        description="IMOD model file (.mod), holding points, contours or meshes")
    obj = PermissibleValue(
        text="obj",
        description="Wavefront OBJ mesh")
    stl = PermissibleValue(
        text="stl",
        description="STL triangle mesh")
    vtk = PermissibleValue(
        text="vtk",
        description="VTK mesh or data file")
    glb = PermissibleValue(
        text="glb",
        description="glTF binary mesh (.glb)")

    _defn = EnumDefinition(
        name="FileFormatEnum",
        description="File formats",
    )

class DataTypeEnum(EnumDefinitionImpl):
    """
    Types of data
    """
    micrograph = PermissibleValue(
        text="micrograph",
        description="Electron micrograph")
    diffraction = PermissibleValue(
        text="diffraction",
        description="Diffraction pattern")
    scattering = PermissibleValue(
        text="scattering",
        description="Scattering data")
    particles = PermissibleValue(
        text="particles",
        description="Particle stack")
    volume = PermissibleValue(
        text="volume",
        description="3D volume")
    model = PermissibleValue(
        text="model",
        description="Atomic model")
    metadata = PermissibleValue(
        text="metadata",
        description="Metadata file")
    raw_data = PermissibleValue(
        text="raw_data",
        description="Raw experimental data")
    processed_data = PermissibleValue(
        text="processed_data",
        description="Processed data")
    movie = PermissibleValue(
        text="movie",
        description="Raw cryo-EM movie")
    motion_corrected = PermissibleValue(
        text="motion_corrected",
        description="Motion-corrected micrograph")
    ctf_estimation = PermissibleValue(
        text="ctf_estimation",
        description="CTF estimation results")
    particle_coordinates = PermissibleValue(
        text="particle_coordinates",
        description="Particle picking coordinates")
    class_averages = PermissibleValue(
        text="class_averages",
        description="2D or 3D class averages")
    fsc_curve = PermissibleValue(
        text="fsc_curve",
        description="Fourier Shell Correlation data")
    map_half = PermissibleValue(
        text="map_half",
        description="Half-map for gold-standard refinement")
    validation_report = PermissibleValue(
        text="validation_report",
        description="Validation report")
    predicted_model = PermissibleValue(
        text="predicted_model",
        description="Atomic model predicted from sequence and not fitted to experimental data")
    particle_assignments = PermissibleValue(
        text="particle_assignments",
        description="Per-particle poses, state or class assignments, and confidence scores")
    gain_reference = PermissibleValue(
        text="gain_reference",
        description="Detector gain reference image, used to normalise per-pixel sensitivity of raw movie frames")
    defect_map = PermissibleValue(
        text="defect_map",
        description="Detector defect map listing bad pixels, columns or rows to exclude or interpolate over")
    atlas = PermissibleValue(
        text="atlas",
        description="""Low-magnification grid or grid-square map (often a montage) used to navigate and choose targets, not for reconstruction""")
    screening_image = PermissibleValue(
        text="screening_image",
        description="""Medium- or high-magnification image taken to choose targets or assess ice and particle quality, not for reconstruction""")
    topology = PermissibleValue(
        text="topology",
        description="MD system topology (atom types, bonds, charges, force field parameters)")
    trajectory = PermissibleValue(
        text="trajectory",
        description="MD trajectory (time series of atomic coordinates)")
    restart = PermissibleValue(
        text="restart",
        description="MD restart/checkpoint file for resuming simulations")
    force_field_params = PermissibleValue(
        text="force_field_params",
        description="Force field parameter or modification file")
    solvated_structure = PermissibleValue(
        text="solvated_structure",
        description="Solvated system structure (protein + solvent + ions)")
    parameterized_ligand = PermissibleValue(
        text="parameterized_ligand",
        description="Small molecule with assigned force field parameters")
    md_rmsd = PermissibleValue(
        text="md_rmsd",
        description="Root mean square deviation time series")
    md_rmsf = PermissibleValue(
        text="md_rmsf",
        description="Root mean square fluctuation per atom or residue")
    md_clustering = PermissibleValue(
        text="md_clustering",
        description="Trajectory pose clustering results")
    md_hbond = PermissibleValue(
        text="md_hbond",
        description="Hydrogen bond analysis results")
    md_interaction_fingerprint = PermissibleValue(
        text="md_interaction_fingerprint",
        description="Protein-ligand interaction fingerprint (e.g. ProLIF)")
    md_event_detection = PermissibleValue(
        text="md_event_detection",
        description="Change-point or event detection results from trajectory analysis")
    md_dihedral_entropy = PermissibleValue(
        text="md_dihedral_entropy",
        description="Configurational (dihedral) entropy analysis")
    md_energy = PermissibleValue(
        text="md_energy",
        description="Energy terms from MD simulation output")
    tilt_series = PermissibleValue(
        text="tilt_series",
        description="Stack of images of one specimen area collected over a range of tilt angles")
    tomogram = PermissibleValue(
        text="tomogram",
        description="3D volume reconstructed from a tilt series")
    tilt_series_alignment = PermissibleValue(
        text="tilt_series_alignment",
        description="""Per-tilt shifts, rotations and refined angles that align a tilt series, as in IMOD .xf/.tlt or AreTomo .aln files""")
    segmentation = PermissibleValue(
        text="segmentation",
        description="Voxel labels marking structures in a tomogram or map, as a mask or instance segmentation")
    mesh = PermissibleValue(
        text="mesh",
        description="Surface mesh of a segmented structure")

    _defn = EnumDefinition(
        name="DataTypeEnum",
        description="Types of data",
    )

class CollectionModeEnum(EnumDefinitionImpl):
    """
    Data collection modes
    """
    counting = PermissibleValue(
        text="counting",
        description="Counting mode")
    super_resolution = PermissibleValue(
        text="super_resolution",
        description="Super-resolution mode")
    continuous = PermissibleValue(
        text="continuous",
        description="Continuous collection")
    oscillation = PermissibleValue(
        text="oscillation",
        description="Oscillation method")
    still = PermissibleValue(
        text="still",
        description="Still images")
    batch = PermissibleValue(
        text="batch",
        description="Batch mode collection")
    sec_saxs = PermissibleValue(
        text="sec_saxs",
        description="SEC-SAXS collection mode")
    single_particle = PermissibleValue(
        text="single_particle",
        description="Single particle analysis mode")

    _defn = EnumDefinition(
        name="CollectionModeEnum",
        description="Data collection modes",
    )

class IlluminationTypeEnum(EnumDefinitionImpl):
    """
    Types of illumination for optical microscopy
    """
    brightfield = PermissibleValue(
        text="brightfield",
        description="Brightfield illumination")
    darkfield = PermissibleValue(
        text="darkfield",
        description="Darkfield illumination")
    phase_contrast = PermissibleValue(
        text="phase_contrast",
        description="Phase contrast microscopy")
    dic = PermissibleValue(
        text="dic",
        description="Differential interference contrast (DIC/Nomarski)")
    fluorescence = PermissibleValue(
        text="fluorescence",
        description="Fluorescence illumination")
    confocal = PermissibleValue(
        text="confocal",
        description="Confocal laser scanning")
    polarized = PermissibleValue(
        text="polarized",
        description="Polarized light microscopy")
    oblique = PermissibleValue(
        text="oblique",
        description="Oblique illumination")

    _defn = EnumDefinition(
        name="IlluminationTypeEnum",
        description="Types of illumination for optical microscopy",
    )

class ExpressionSystemEnum(EnumDefinitionImpl):
    """
    Expression systems for recombinant protein production
    """
    bacteria = PermissibleValue(
        text="bacteria",
        description="Bacterial expression (e.g., E. coli)")
    yeast = PermissibleValue(
        text="yeast",
        description="Yeast expression (e.g., S. cerevisiae, P. pastoris)")
    insect = PermissibleValue(
        text="insect",
        description="Insect cell expression (e.g., Sf9, High Five)")
    mammalian = PermissibleValue(
        text="mammalian",
        description="Mammalian cell expression (e.g., HEK293, CHO)")
    cell_free = PermissibleValue(
        text="cell_free",
        description="Cell-free expression system")

    _defn = EnumDefinition(
        name="ExpressionSystemEnum",
        description="Expression systems for recombinant protein production",
    )

class PurificationStepEnum(EnumDefinitionImpl):
    """
    Protein purification steps and methods
    """
    affinity_ni_nta = PermissibleValue(
        text="affinity_ni_nta",
        description="Affinity chromatography using Ni-NTA resin")
    affinity_co_nta = PermissibleValue(
        text="affinity_co_nta",
        description="Affinity chromatography using Co-NTA resin")
    affinity_strep = PermissibleValue(
        text="affinity_strep",
        description="Affinity chromatography using Strep-tag")
    affinity_mbp = PermissibleValue(
        text="affinity_mbp",
        description="Affinity chromatography using maltose-binding protein (MBP)")
    affinity_gst = PermissibleValue(
        text="affinity_gst",
        description="Affinity chromatography using glutathione S-transferase (GST)")
    tag_cleavage = PermissibleValue(
        text="tag_cleavage",
        description="Proteolytic cleavage of purification tags")
    ion_exchange = PermissibleValue(
        text="ion_exchange",
        description="Ion-exchange chromatography (IEX)")
    hydrophobic_interaction = PermissibleValue(
        text="hydrophobic_interaction",
        description="Hydrophobic interaction chromatography (HIC)")
    size_exclusion = PermissibleValue(
        text="size_exclusion",
        description="Size-exclusion chromatography (SEC)")
    dialysis = PermissibleValue(
        text="dialysis",
        description="Dialysis or buffer exchange")

    _defn = EnumDefinition(
        name="PurificationStepEnum",
        description="Protein purification steps and methods",
    )

class PhasingMethodEnum(EnumDefinitionImpl):
    """
    Methods for phase determination in X-ray crystallography
    """
    molecular_replacement = PermissibleValue(
        text="molecular_replacement",
        description="Molecular replacement (MR)")
    sad = PermissibleValue(
        text="sad",
        description="Single-wavelength anomalous diffraction (SAD)")
    mad = PermissibleValue(
        text="mad",
        description="Multi-wavelength anomalous diffraction (MAD)")
    sir = PermissibleValue(
        text="sir",
        description="Single isomorphous replacement (SIR)")
    mir = PermissibleValue(
        text="mir",
        description="Multiple isomorphous replacement (MIR)")
    siras = PermissibleValue(
        text="siras",
        description="Single isomorphous replacement with anomalous scattering (SIRAS)")
    miras = PermissibleValue(
        text="miras",
        description="Multiple isomorphous replacement with anomalous scattering (MIRAS)")
    fragile_mr = PermissibleValue(
        text="fragile_mr",
        description="Fragile molecular replacement or ensemble-based MR")

    _defn = EnumDefinition(
        name="PhasingMethodEnum",
        description="Methods for phase determination in X-ray crystallography",
    )

class ExperimentalMethodEnum(EnumDefinitionImpl):
    """
    Experimental methods for structure determination
    """
    x_ray_diffraction = PermissibleValue(
        text="x_ray_diffraction",
        description="X-ray diffraction",
        meaning=CHMO["0000156"])
    neutron_diffraction = PermissibleValue(
        text="neutron_diffraction",
        description="Neutron diffraction")
    electron_diffraction = PermissibleValue(
        text="electron_diffraction",
        description="Electron diffraction (e.g., microED)")
    fiber_diffraction = PermissibleValue(
        text="fiber_diffraction",
        description="Fiber diffraction")
    single_particle_analysis = PermissibleValue(
        text="single_particle_analysis",
        description="Single-particle cryo-EM reconstruction")
    helical_reconstruction = PermissibleValue(
        text="helical_reconstruction",
        description="Helical reconstruction of filaments")
    subtomogram_averaging = PermissibleValue(
        text="subtomogram_averaging",
        description="Averaging of subvolumes extracted from electron tomograms")
    electron_tomography = PermissibleValue(
        text="electron_tomography",
        description="Electron tomography of a unique object, without averaging")
    electron_crystallography = PermissibleValue(
        text="electron_crystallography",
        description="Structure from 2D or 3D crystals by electron diffraction or imaging")

    _defn = EnumDefinition(
        name="ExperimentalMethodEnum",
        description="Experimental methods for structure determination",
    )

class LIMSSystemEnum(EnumDefinitionImpl):
    """
    Laboratory Information Management Systems (LIMS) used at structural biology facilities to manage samples,
    experiments, and data workflows. These systems track samples from shipment through data collection and processing.
    """
    ispyb = PermissibleValue(
        text="ispyb",
        title="ISPyB (Community)",
        description="""Information System for Protein crystallography Beamlines - the community-maintained variant developed collaboratively by ESRF, MAX IV, SOLEIL, ALBA, and other facilities. Provides comprehensive tracking of samples, data collections, and processing results for macromolecular crystallography. The py-ispyb Python API targets this variant.""")
    ispyb_diamond = PermissibleValue(
        text="ispyb_diamond",
        title="ISPyB (Diamond)",
        description="""Diamond Light Source variant of ISPyB, the original reference implementation. Tightly integrated with Diamond's infrastructure and SynchWeb web interface. Shares core schema with community ISPyB but has diverged in extensions and APIs.""")
    icat = PermissibleValue(
        text="icat",
        title="ICAT",
        description="""ICAT is a metadata catalogue and data management system designed to support large facility experimental data. Used primarily at neutron and photon sources for cataloging experimental data with rich metadata and providing data access APIs.""")
    mxlive = PermissibleValue(
        text="mxlive",
        title="MXLive",
        description="""Web-based LIMS developed at the Canadian Light Source for macromolecular crystallography beamlines. Provides sample tracking, data collection scheduling, and integration with automated data processing pipelines.""")
    mxcube_lims = PermissibleValue(
        text="mxcube_lims",
        title="MXCuBE (LIMS)",
        description="""Macromolecular Crystallography Beamline Control Unit Environment - a unified beamline control and experiment management system. Originally developed at ESRF, now a collaborative project. MXCuBE3 is the modern web-based version.""")
    user_office = PermissibleValue(
        text="user_office",
        title="User Office System",
        description="""Generic facility user office or proposal management system for tracking beam time proposals, user access, and administrative metadata.""")

    _defn = EnumDefinition(
        name="LIMSSystemEnum",
        description="""Laboratory Information Management Systems (LIMS) used at structural biology facilities to manage samples, experiments, and data workflows. These systems track samples from shipment through data collection and processing.""",
    )

class DataAcquisitionSystemEnum(EnumDefinitionImpl):
    """
    Data acquisition (DAQ) systems for orchestrating experimental data collection at facilities. These systems
    coordinate hardware, execute scan sequences, and stream data and metadata during experiments.
    """
    bluesky = PermissibleValue(
        text="bluesky",
        title="Bluesky",
        description="""Event-based data acquisition framework developed at NSLS-II (Brookhaven National Laboratory). Uses a streaming document model with RunStart, Event, and RunStop documents. Built on Python with ophyd for hardware abstraction and databroker for data access. Increasingly adopted at ALS, APS, and international facilities.""")
    spec = PermissibleValue(
        text="spec",
        title="SPEC",
        description="""Legacy macro-based data acquisition system from Certified Scientific Software. Long-standing standard at synchrotron beamlines, using a command-line interface with macro scripting. Still in use at many facilities but being replaced by modern alternatives.""")
    sardana = PermissibleValue(
        text="sardana",
        title="Sardana",
        description="""Tango-based data acquisition and control system developed at ALBA. Provides a modular framework for beamline control with macro execution, scan management, and integration with Tango device servers.""")
    gda = PermissibleValue(
        text="gda",
        title="GDA",
        description="""Generic Data Acquisition - Java-based data acquisition framework developed at Diamond Light Source. Provides beamline control, scan execution, and integration with EPICS and other control systems.""")
    mxcube_daq = PermissibleValue(
        text="mxcube_daq",
        title="MXCuBE (Data Collection)",
        description="""MXCuBE used as data collection interface for macromolecular crystallography. Provides automated data collection strategies, sample centering, and integration with processing pipelines. See also mxcube_lims in LIMSSystemEnum for sample management.""")
    blu_ice = PermissibleValue(
        text="blu_ice",
        title="Blu-Ice",
        description="""Data collection software developed at SSRL (Stanford Synchrotron Radiation Lightsource) for macromolecular crystallography. Provides graphical interface for sample positioning, data collection strategy, and beamline control.""")
    jblue_ice = PermissibleValue(
        text="jblue_ice",
        title="JBluIce",
        description="""Java-based variant of Blu-Ice deployed at GM/CA (General Medicine and Cancer Institutes Collaborative Access Team) and SER-CAT beamlines at APS.""")

    _defn = EnumDefinition(
        name="DataAcquisitionSystemEnum",
        description="""Data acquisition (DAQ) systems for orchestrating experimental data collection at facilities. These systems coordinate hardware, execute scan sequences, and stream data and metadata during experiments.""",
    )

class ControlSystemEnum(EnumDefinitionImpl):
    """
    Low-level control systems and middleware frameworks for device communication and hardware abstraction at
    experimental facilities. These provide the foundation layer that data acquisition systems build upon.
    """
    epics = PermissibleValue(
        text="epics",
        title="EPICS",
        description="""Experimental Physics and Industrial Control System - open-source control system framework widely used at accelerators and large experimental facilities worldwide. Provides distributed control with Channel Access protocol, IOCs (Input/Output Controllers), and extensive tool ecosystem.""")
    tango = PermissibleValue(
        text="tango",
        title="Tango Controls",
        description="""Object-oriented distributed control system developed at ESRF. Provides device servers, a naming service, and tools for building control applications. Widely adopted at European synchrotrons and other facilities.""")
    labview = PermissibleValue(
        text="labview",
        title="LabVIEW",
        description="""Graphical programming environment from National Instruments for instrument control and data acquisition. Used at some laboratory and smaller-scale facilities for custom instrument integration.""")
    opi = PermissibleValue(
        text="opi",
        title="OPI",
        description="""Operator Interface - legacy control system used at ALS before EPICS adoption. Historical reference for older beamline configurations.""")

    _defn = EnumDefinition(
        name="ControlSystemEnum",
        description="""Low-level control systems and middleware frameworks for device communication and hardware abstraction at experimental facilities. These provide the foundation layer that data acquisition systems build upon.""",
    )

class PersonRoleEnum(EnumDefinitionImpl):
    """
    Capacity in which a person is attached to a study, experiment run, workflow run or spatial annotation. One
    vocabulary rather than one per association, because these roles belong to the person's relationship to the work
    and travel across all of them - a principal investigator who also collects the data holds two roles, not two
    differently-named ones.
    """
    principal_investigator = PermissibleValue(
        text="principal_investigator",
        description="Scientifically responsible for the work; the PI on the proposal")
    co_investigator = PermissibleValue(
        text="co_investigator",
        description="Shares scientific responsibility with the principal investigator")
    author = PermissibleValue(
        text="author",
        description="Credited author of the dataset or its associated publication")
    operator = PermissibleValue(
        text="operator",
        description="Collected the data at the instrument")
    local_contact = PermissibleValue(
        text="local_contact",
        description="Facility staff member supporting the collection session")
    analyst = PermissibleValue(
        text="analyst",
        description="Performed the computational processing or analysis")
    reviewer = PermissibleValue(
        text="reviewer",
        description="Reviewed or validated the data or its processing")
    data_curator = PermissibleValue(
        text="data_curator",
        description="Prepared, described or deposited the data")
    submitter = PermissibleValue(
        text="submitter",
        description="Submitted the data to a facility, archive or repository")
    contact = PermissibleValue(
        text="contact",
        description="Point of contact for enquiries about the data")

    _defn = EnumDefinition(
        name="PersonRoleEnum",
        description="""Capacity in which a person is attached to a study, experiment run, workflow run or spatial annotation. One vocabulary rather than one per association, because these roles belong to the person's relationship to the work and travel across all of them - a principal investigator who also collects the data holds two roles, not two differently-named ones.""",
    )

class OrganizationTypeEnum(EnumDefinitionImpl):
    """
    Kind of organization. Distinct from FacilityTypeEnum, which says what kind of *facility* something is - the
    Advanced Light Source is a SYNCHROTRON facility and part of a national_laboratory, and both statements are worth
    keeping.
    """
    national_laboratory = PermissibleValue(
        text="national_laboratory",
        description="National laboratory, e.g. a DOE national lab")
    university = PermissibleValue(
        text="university",
        description="University or college")
    research_institute = PermissibleValue(
        text="research_institute",
        description="Independent or institute-level research organization")
    government_agency = PermissibleValue(
        text="government_agency",
        description="Government department or agency")
    funding_agency = PermissibleValue(
        text="funding_agency",
        description="Body that funds research")
    company = PermissibleValue(
        text="company",
        description="Commercial organization")
    hospital = PermissibleValue(
        text="hospital",
        description="Hospital or clinical research centre")
    consortium = PermissibleValue(
        text="consortium",
        description="Collaboration or consortium of member organizations")
    other = PermissibleValue(
        text="other",
        description="Organization that fits none of the above")

    _defn = EnumDefinition(
        name="OrganizationTypeEnum",
        description="""Kind of organization. Distinct from FacilityTypeEnum, which says what kind of *facility* something is - the Advanced Light Source is a SYNCHROTRON facility and part of a national_laboratory, and both statements are worth keeping.""",
    )

class OrganizationRoleEnum(EnumDefinitionImpl):
    """
    Capacity in which an organization is attached to a study, or a person to an organization. One vocabulary rather
    than one per association, matching PersonRoleEnum: these are roles in a relationship, and the same organization is
    often attached in more than one way.
    """
    host_institution = PermissibleValue(
        text="host_institution",
        description="Institution where the work was carried out")
    operating_institution = PermissibleValue(
        text="operating_institution",
        description="Institution that operates the facility used")
    funder = PermissibleValue(
        text="funder",
        description="Funded the work; pair with an award number on the association")
    collaborating_institution = PermissibleValue(
        text="collaborating_institution",
        description="Contributed to the work without hosting it")
    depositor = PermissibleValue(
        text="depositor",
        description="Deposited the data to an archive or repository")
    primary_affiliation = PermissibleValue(
        text="primary_affiliation",
        description="A person's main institutional affiliation")
    secondary_affiliation = PermissibleValue(
        text="secondary_affiliation",
        description="A further current affiliation held by a person")
    former_affiliation = PermissibleValue(
        text="former_affiliation",
        description="An affiliation a person held previously")

    _defn = EnumDefinition(
        name="OrganizationRoleEnum",
        description="""Capacity in which an organization is attached to a study, or a person to an organization. One vocabulary rather than one per association, matching PersonRoleEnum: these are roles in a relationship, and the same organization is often attached in more than one way.""",
    )

class SampleRoleEnum(EnumDefinitionImpl):
    """
    Role of a sample in a study
    """
    target = PermissibleValue(
        text="target",
        description="Primary sample under investigation")
    control = PermissibleValue(
        text="control",
        description="Control sample for comparison")
    reference = PermissibleValue(
        text="reference",
        description="Reference standard or calibrant")
    blank = PermissibleValue(
        text="blank",
        description="Buffer blank or negative control")

    _defn = EnumDefinition(
        name="SampleRoleEnum",
        description="Role of a sample in a study",
    )

class ExperimentSampleRoleEnum(EnumDefinitionImpl):
    """
    Role of a sample in an experiment
    """
    target = PermissibleValue(
        text="target",
        description="Primary target of measurement")
    buffer_blank = PermissibleValue(
        text="buffer_blank",
        description="Buffer-only measurement for subtraction")
    standard = PermissibleValue(
        text="standard",
        description="Calibration or reference standard")
    size_marker = PermissibleValue(
        text="size_marker",
        description="Molecular weight marker")

    _defn = EnumDefinition(
        name="ExperimentSampleRoleEnum",
        description="Role of a sample in an experiment",
    )

class SampleProteinRoleEnum(EnumDefinitionImpl):
    """
    Part a protein plays in a sample
    """
    target = PermissibleValue(
        text="target",
        description="The protein under investigation")
    subunit = PermissibleValue(
        text="subunit",
        description="One subunit of a complex that is the target as a whole")
    binding_partner = PermissibleValue(
        text="binding_partner",
        description="""A protein present for its interaction with the target, such as a substrate, inhibitor or antibody""")
    fusion_partner = PermissibleValue(
        text="fusion_partner",
        description="A solubility or affinity fusion partner left attached (e.g., MBP, GST, GFP)")
    chaperone = PermissibleValue(
        text="chaperone",
        description="A chaperone or scaffold added to stabilize or reconstitute the target")
    carrier = PermissibleValue(
        text="carrier",
        description="""A membrane scaffold protein or other protein that forms the host a membrane protein target sits in, as MSP1D1 does for a nanodisc""")
    contaminant = PermissibleValue(
        text="contaminant",
        description="A protein present unintentionally and identified after the fact")
    standard = PermissibleValue(
        text="standard",
        description="A reference protein added for calibration or as a size marker")

    _defn = EnumDefinition(
        name="SampleProteinRoleEnum",
        description="Part a protein plays in a sample",
    )

class SampleNucleicAcidRoleEnum(EnumDefinitionImpl):
    """
    Part a nucleic acid plays in a sample
    """
    target = PermissibleValue(
        text="target",
        description="The nucleic acid under investigation")
    subunit = PermissibleValue(
        text="subunit",
        description="One strand of a duplex, or one chain of an assembly, that is the target as a whole")
    binding_partner = PermissibleValue(
        text="binding_partner",
        description="""A nucleic acid present for its interaction with the target, such as the DNA site a transcription factor binds, an aptamer, or an enzyme substrate""")
    template = PermissibleValue(
        text="template",
        description="The strand a polymerase or reverse transcriptase reads")
    primer = PermissibleValue(
        text="primer",
        description="The strand a polymerase extends")
    guide = PermissibleValue(
        text="guide",
        description="""A guide RNA or DNA that directs a nuclease or other effector to its target (e.g., sgRNA, crRNA)""")
    scaffold = PermissibleValue(
        text="scaffold",
        description="A nucleic acid used as a structural scaffold, as in DNA origami or a nanoparticle assembly")
    contaminant = PermissibleValue(
        text="contaminant",
        description="""A nucleic acid present unintentionally and identified after the fact, such as host DNA co-purified with a protein""")
    standard = PermissibleValue(
        text="standard",
        description="A reference nucleic acid added for calibration or as a size marker")

    _defn = EnumDefinition(
        name="SampleNucleicAcidRoleEnum",
        description="Part a nucleic acid plays in a sample",
    )

class NucleicAcidTypeEnum(EnumDefinitionImpl):
    """
    Chemical type of a nucleic acid polymer. The mmCIF _entity_poly.type value is given for each.
    """
    dna = PermissibleValue(
        text="dna",
        description="Deoxyribonucleic acid (mmCIF: polydeoxyribonucleotide)")
    rna = PermissibleValue(
        text="rna",
        description="Ribonucleic acid (mmCIF: polyribonucleotide)")
    dna_rna_hybrid = PermissibleValue(
        text="dna_rna_hybrid",
        description="""A single strand containing both deoxyribo- and ribonucleotides (mmCIF: polydeoxyribonucleotide/polyribonucleotide hybrid)""")
    peptide_nucleic_acid = PermissibleValue(
        text="peptide_nucleic_acid",
        description="""Peptide nucleic acid, a synthetic analogue with a peptide-like backbone (mmCIF: peptide nucleic acid)""")
    other = PermissibleValue(
        text="other",
        description="""Another nucleic acid analogue, such as a locked nucleic acid, morpholino or threose nucleic acid""")

    _defn = EnumDefinition(
        name="NucleicAcidTypeEnum",
        description="Chemical type of a nucleic acid polymer. The mmCIF _entity_poly.type value is given for each.",
    )

class NucleicAcidFormEnum(EnumDefinitionImpl):
    """
    Form a nucleic acid strand takes in a sample
    """
    single_stranded = PermissibleValue(
        text="single_stranded",
        description="Unpaired, or with no defined secondary structure")
    double_stranded = PermissibleValue(
        text="double_stranded",
        description="""Paired with a complementary strand in a duplex, including a self-complementary strand paired with a second copy of itself""")
    hairpin = PermissibleValue(
        text="hairpin",
        description="Folded back on itself to form a stem-loop")
    triplex = PermissibleValue(
        text="triplex",
        description="Three strands, a third strand bound in the major groove of a duplex")
    quadruplex = PermissibleValue(
        text="quadruplex",
        description="Four-stranded, such as a G-quadruplex or i-motif")
    junction = PermissibleValue(
        text="junction",
        description="A three- or four-way junction, such as a Holliday junction")
    circular = PermissibleValue(
        text="circular",
        description="Covalently closed circle, such as a plasmid or a circular RNA")
    other = PermissibleValue(
        text="other",
        description="A form not listed, described in the association's description")

    _defn = EnumDefinition(
        name="NucleicAcidFormEnum",
        description="Form a nucleic acid strand takes in a sample",
    )

class NucleicAcidSourceEnum(EnumDefinitionImpl):
    """
    How a nucleic acid strand was produced for a preparation
    """
    chemical_synthesis = PermissibleValue(
        text="chemical_synthesis",
        description="Solid-phase chemical synthesis, as for most oligonucleotides")
    in_vitro_transcription = PermissibleValue(
        text="in_vitro_transcription",
        description="Transcribed in vitro, typically by T7 RNA polymerase from a DNA template")
    pcr_amplification = PermissibleValue(
        text="pcr_amplification",
        description="Amplified by PCR")
    plasmid_preparation = PermissibleValue(
        text="plasmid_preparation",
        description="Purified as plasmid DNA from a host")
    isolated_from_organism = PermissibleValue(
        text="isolated_from_organism",
        description="""Purified from cells, tissue or virions without amplification, as for native tRNA or genomic DNA""")
    other = PermissibleValue(
        text="other",
        description="A method not listed, described in the association's description")

    _defn = EnumDefinition(
        name="NucleicAcidSourceEnum",
        description="How a nucleic acid strand was produced for a preparation",
    )

class SampleComponentTypeEnum(EnumDefinitionImpl):
    """
    Kinds of thing a sample may contain. The first three are described by an entity record; the rest are named by
    title and an ontology term.
    """
    protein = PermissibleValue(
        text="protein",
        description="A protein or peptide, described by a Protein record")
    nucleic_acid = PermissibleValue(
        text="nucleic_acid",
        description="A DNA or RNA strand, described by a NucleicAcid record")
    small_molecule = PermissibleValue(
        text="small_molecule",
        description="""A ligand, cofactor, metal ion, lipid, detergent, sugar or additive, described by a SmallMolecule record""")
    virus_particle = PermissibleValue(
        text="virus_particle",
        description="A virion or virus-like particle, named by its NCBI Taxonomy term")
    organelle = PermissibleValue(
        text="organelle",
        description="""An organelle or other cellular substructure such as a ribosome, a proteasome or a mitochondrion, named by its GO cellular component term""")
    cell = PermissibleValue(
        text="cell",
        description="A whole cell, named by its Cell Ontology or NCBI Taxonomy term")
    tissue = PermissibleValue(
        text="tissue",
        description="A tissue or tissue section, named by its UBERON term")
    membrane_mimetic = PermissibleValue(
        text="membrane_mimetic",
        description="A nanodisc, liposome, bicelle, micelle or amphipol that hosts a membrane protein")
    nanoparticle = PermissibleValue(
        text="nanoparticle",
        description="A synthetic nanoparticle or scaffold")
    other = PermissibleValue(
        text="other",
        description="A component of a kind not listed, described in title and description")

    _defn = EnumDefinition(
        name="SampleComponentTypeEnum",
        description="""Kinds of thing a sample may contain. The first three are described by an entity record; the rest are named by title and an ontology term.""",
    )

class SampleComponentRoleEnum(EnumDefinitionImpl):
    """
    Part a component plays in a sample. A superset of SampleProteinRoleEnum and SampleNucleicAcidRoleEnum, so a role
    given on an association can be repeated on the component without translation.
    """
    target = PermissibleValue(
        text="target",
        description="The thing under investigation")
    subunit = PermissibleValue(
        text="subunit",
        description="One subunit or strand of a complex that is the target as a whole")
    binding_partner = PermissibleValue(
        text="binding_partner",
        description="""A macromolecule present for its interaction with the target: an antibody, a substrate protein, the DNA site a transcription factor binds""")
    ligand = PermissibleValue(
        text="ligand",
        description="""A small molecule present for its binding to the target, where a more specific role does not apply""")
    substrate = PermissibleValue(
        text="substrate",
        description="A substrate of an enzyme in the sample, including a non-hydrolysable analogue")
    product = PermissibleValue(
        text="product",
        description="A product of an enzyme in the sample")
    inhibitor = PermissibleValue(
        text="inhibitor",
        description="A small molecule or macromolecule that inhibits the target")
    activator = PermissibleValue(
        text="activator",
        description="A small molecule or macromolecule that activates the target")
    cofactor = PermissibleValue(
        text="cofactor",
        description="A cofactor, coenzyme, prosthetic group or structural metal ion of the target")
    fusion_partner = PermissibleValue(
        text="fusion_partner",
        description="A solubility or affinity fusion partner left attached (e.g., MBP, GST, GFP)")
    chaperone = PermissibleValue(
        text="chaperone",
        description="A chaperone or scaffold added to stabilize or reconstitute the target")
    template = PermissibleValue(
        text="template",
        description="The strand a polymerase or reverse transcriptase reads")
    primer = PermissibleValue(
        text="primer",
        description="The strand a polymerase extends")
    guide = PermissibleValue(
        text="guide",
        description="A guide RNA or DNA that directs a nuclease or other effector to its target")
    scaffold = PermissibleValue(
        text="scaffold",
        description="A structural scaffold, as in DNA origami or a nanoparticle assembly")
    carrier = PermissibleValue(
        text="carrier",
        description="A nanodisc, micelle, liposome or other host that holds a membrane protein")
    additive = PermissibleValue(
        text="additive",
        description="""A cryoprotectant, precipitant, reducing agent or other additive that is part of the sample rather than of the buffer""")
    contaminant = PermissibleValue(
        text="contaminant",
        description="Present unintentionally and identified after the fact")
    standard = PermissibleValue(
        text="standard",
        description="A reference added for calibration or as a size marker")

    _defn = EnumDefinition(
        name="SampleComponentRoleEnum",
        description="""Part a component plays in a sample. A superset of SampleProteinRoleEnum and SampleNucleicAcidRoleEnum, so a role given on an association can be repeated on the component without translation.""",
    )

class ComponentInteractionTypeEnum(EnumDefinitionImpl):
    """
    What the subject of a SampleComponentInteraction does to its object. Each term reads in the direction subject to
    object. Some relationships are symmetric - base_pairs_with, crosslinked_to, forms_complex_with, competes_with,
    no_interaction - and the row is still ordered: write one row, not two, and put the target or the larger partner as
    the object where there is a choice.
    """
    binds = PermissibleValue(
        text="binds",
        description="Subject binds object non-covalently, where a more specific term does not apply")
    inhibits = PermissibleValue(
        text="inhibits",
        description="Subject inhibits object")
    activates = PermissibleValue(
        text="activates",
        description="Subject activates object")
    is_substrate_of = PermissibleValue(
        text="is_substrate_of",
        description="Subject is a substrate of object, an enzyme")
    is_product_of = PermissibleValue(
        text="is_product_of",
        description="Subject is a product of object, an enzyme")
    is_cofactor_of = PermissibleValue(
        text="is_cofactor_of",
        description="Subject is a cofactor, coenzyme or prosthetic group of object")
    is_coordinated_by = PermissibleValue(
        text="is_coordinated_by",
        description="Subject, a metal ion, is coordinated by object")
    cleaves = PermissibleValue(
        text="cleaves",
        description="Subject cleaves object, as a nuclease cleaves its target strand or a protease its substrate")
    covalently_modifies = PermissibleValue(
        text="covalently_modifies",
        description="Subject adds a covalent modification to object, as a kinase phosphorylates its substrate")
    covalently_linked_to = PermissibleValue(
        text="covalently_linked_to",
        description="Subject is covalently bonded to object: a covalent inhibitor, a glycan, a lipid anchor")
    crosslinked_to = PermissibleValue(
        text="crosslinked_to",
        description="Subject is joined to object by a chemical crosslinker")
    base_pairs_with = PermissibleValue(
        text="base_pairs_with",
        description="""Subject, a nucleic acid, is base-paired with object: the two strands of a duplex, a guide with its target""")
    embedded_in = PermissibleValue(
        text="embedded_in",
        description="Subject, a membrane protein, sits in object, a membrane mimetic")
    solubilized_by = PermissibleValue(
        text="solubilized_by",
        description="Subject is kept in solution by object, a detergent or amphipol")
    encapsulated_in = PermissibleValue(
        text="encapsulated_in",
        description="Subject is enclosed by object: a genome in a capsid, a cargo in a liposome")
    forms_complex_with = PermissibleValue(
        text="forms_complex_with",
        description="""Subject and object are parts of one assembly, where the nature of the contact is not specified. Symmetric; one row, target as object""")
    competes_with = PermissibleValue(
        text="competes_with",
        description="Subject competes with object for the same site on a third component")
    no_interaction = PermissibleValue(
        text="no_interaction",
        description="Subject is expected not to interact with object: a negative control pairing")

    _defn = EnumDefinition(
        name="ComponentInteractionTypeEnum",
        description="""What the subject of a SampleComponentInteraction does to its object. Each term reads in the direction subject to object. Some relationships are symmetric - base_pairs_with, crosslinked_to, forms_complex_with, competes_with, no_interaction - and the row is still ordered: write one row, not two, and put the target or the larger partner as the object where there is a choice.""",
    )

class InteractionStatusEnum(EnumDefinitionImpl):
    """
    Standing of an interaction claim: the sample's design, prior knowledge, or this dataset's result
    """
    designed = PermissibleValue(
        text="designed",
        description="The pairing the sample was made to test or to capture")
    expected = PermissibleValue(
        text="expected",
        description="Known or predicted from prior work, and assumed to hold in this sample")
    observed = PermissibleValue(
        text="observed",
        description="""Seen in this dataset's data: density for the ligand, a shift in the scattering curve, a crosslink""")
    not_observed = PermissibleValue(
        text="not_observed",
        description="Designed or expected, and not seen in this dataset's data")

    _defn = EnumDefinition(
        name="InteractionStatusEnum",
        description="Standing of an interaction claim: the sample's design, prior knowledge, or this dataset's result",
    )

class ChemicalClassEnum(EnumDefinitionImpl):
    """
    Broad chemical kind of a SmallMolecule
    """
    ion = PermissibleValue(
        text="ion",
        description="A metal or other inorganic ion: Zn2+, Mg2+, Ca2+, Cl-")
    lipid = PermissibleValue(
        text="lipid",
        description="A lipid: a phospholipid, sterol, fatty acid or lipid anchor")
    detergent = PermissibleValue(
        text="detergent",
        description="A detergent or amphipol used to solubilize a membrane protein")
    carbohydrate = PermissibleValue(
        text="carbohydrate",
        description="A sugar, glycan or glycan fragment")
    nucleotide = PermissibleValue(
        text="nucleotide",
        description="A free nucleotide or nucleotide analogue: ATP, GDP, AMP-PNP, NAD")
    amino_acid = PermissibleValue(
        text="amino_acid",
        description="A free amino acid or amino acid derivative")
    organic = PermissibleValue(
        text="organic",
        description="""An organic small molecule in no more specific class: a drug, a fragment, a natural product, a dye""")
    polymer = PermissibleValue(
        text="polymer",
        description="A synthetic polymer such as PEG")
    other = PermissibleValue(
        text="other",
        description="A compound in no class listed")

    _defn = EnumDefinition(
        name="ChemicalClassEnum",
        description="Broad chemical kind of a SmallMolecule",
    )

class InstrumentRoleEnum(EnumDefinitionImpl):
    """
    Role of an instrument in an experiment
    """
    primary = PermissibleValue(
        text="primary",
        description="Primary data collection instrument")
    detector = PermissibleValue(
        text="detector",
        description="Secondary detector or detection component")
    sample_handler = PermissibleValue(
        text="sample_handler",
        description="Automated sample handling or positioning")

    _defn = EnumDefinition(
        name="InstrumentRoleEnum",
        description="Role of an instrument in an experiment",
    )

class InputTypeEnum(EnumDefinitionImpl):
    """
    Type of input for a workflow
    """
    raw_data = PermissibleValue(
        text="raw_data",
        description="Raw experimental data")
    reference = PermissibleValue(
        text="reference",
        description="Reference data (e.g., PDB model, database)")
    parameters = PermissibleValue(
        text="parameters",
        description="Processing parameters file")
    mask = PermissibleValue(
        text="mask",
        description="Mask or selection file")
    particles = PermissibleValue(
        text="particles",
        description="Particle images, with or without poses, that the workflow fits or reconstructs from")
    structure_prior = PermissibleValue(
        text="structure_prior",
        description="""A predicted or previously determined structure the workflow starts from and lets the data move, as opposed to a fixed reference it is compared or aligned against""")
    particle_assignments = PermissibleValue(
        text="particle_assignments",
        description="""Per-particle poses, state or class assignments, or confidence scores produced by an earlier run, used to select or split particles""")
    tilt_series = PermissibleValue(
        text="tilt_series",
        description="Tilt series to be aligned or reconstructed into a tomogram")
    tilt_series_alignment = PermissibleValue(
        text="tilt_series_alignment",
        description="""Per-tilt shifts, rotations and refined angles from an earlier alignment, applied during reconstruction""")
    tomogram = PermissibleValue(
        text="tomogram",
        description="Tomogram to be denoised, segmented, searched or averaged from")

    _defn = EnumDefinition(
        name="InputTypeEnum",
        description="Type of input for a workflow",
    )

class OutputTypeEnum(EnumDefinitionImpl):
    """
    Types of outputs from computational workflows
    """
    map = PermissibleValue(
        text="map",
        description="Density map or reconstructed volume")
    model = PermissibleValue(
        text="model",
        description="Atomic model or coordinates")
    particles = PermissibleValue(
        text="particles",
        description="Particle stack or extracted particles")
    micrographs = PermissibleValue(
        text="micrographs",
        description="Motion-corrected micrographs")
    ctf_estimates = PermissibleValue(
        text="ctf_estimates",
        description="CTF estimation results")
    metadata = PermissibleValue(
        text="metadata",
        description="Metadata or parameter files")
    statistics = PermissibleValue(
        text="statistics",
        description="Processing statistics or quality metrics")
    processed_data = PermissibleValue(
        text="processed_data",
        description="Processed or derived data files")
    log = PermissibleValue(
        text="log",
        description="Processing log files")
    particle_coordinates = PermissibleValue(
        text="particle_coordinates",
        description="Positions of particles or other objects picked in a micrograph or tomogram")
    particle_assignments = PermissibleValue(
        text="particle_assignments",
        description="Per-particle poses, state or class assignments, and confidence scores")
    tilt_series_alignment = PermissibleValue(
        text="tilt_series_alignment",
        description="Per-tilt shifts, rotations and refined angles that align a tilt series")
    tomogram = PermissibleValue(
        text="tomogram",
        description="""Tomogram reconstructed from a tilt series, or a processed version of one (denoised, filtered, or an even or odd half)""")
    segmentation = PermissibleValue(
        text="segmentation",
        description="Voxel labels marking structures in a tomogram or map, as a mask or instance segmentation")
    mesh = PermissibleValue(
        text="mesh",
        description="Surface mesh of a segmented structure")

    _defn = EnumDefinition(
        name="OutputTypeEnum",
        description="Types of outputs from computational workflows",
    )

class IceContaminationEnum(EnumDefinitionImpl):
    """
    Assessment of ice contamination level on a cryo-EM grid
    """
    none = PermissibleValue(
        text="none",
        description="No ice contamination observed")
    limited = PermissibleValue(
        text="limited",
        description="Limited ice contamination that does not significantly affect data quality")
    severe = PermissibleValue(
        text="severe",
        description="Severe ice contamination that significantly degrades data quality")

    _defn = EnumDefinition(
        name="IceContaminationEnum",
        description="Assessment of ice contamination level on a cryo-EM grid",
    )

class IceQualityEnum(EnumDefinitionImpl):
    """
    Assessment of vitreous ice thickness/quality for cryo-EM data collection
    """
    ideal = PermissibleValue(
        text="ideal",
        description="Ice thickness is ideal for data collection")
    too_thin = PermissibleValue(
        text="too_thin",
        description="Ice is too thin, risk of air exposure or beam damage")
    too_thick = PermissibleValue(
        text="too_thick",
        description="Ice is too thick, reducing contrast and signal quality")

    _defn = EnumDefinition(
        name="IceQualityEnum",
        description="Assessment of vitreous ice thickness/quality for cryo-EM data collection",
    )

class ParticleConcentrationEnum(EnumDefinitionImpl):
    """
    Assessment of particle concentration on a cryo-EM grid
    """
    optimal = PermissibleValue(
        text="optimal",
        description="Particle concentration is suitable for data collection")
    too_low = PermissibleValue(
        text="too_low",
        description="Particle concentration is too low for efficient data collection")
    too_high = PermissibleValue(
        text="too_high",
        description="Particle concentration is too high, causing overlapping particles")

    _defn = EnumDefinition(
        name="ParticleConcentrationEnum",
        description="Assessment of particle concentration on a cryo-EM grid",
    )

class AlignmentTypeEnum(EnumDefinitionImpl):
    """
    Whether a tilt-series alignment is global or local
    """
    global_alignment = PermissibleValue(
        text="global_alignment",
        description="Only a rigid alignment of each image is available")
    local_alignment = PermissibleValue(
        text="local_alignment",
        description="A non-rigid alignment of each image is available")

    _defn = EnumDefinition(
        name="AlignmentTypeEnum",
        description="Whether a tilt-series alignment is global or local",
    )

class AlignmentMethodEnum(EnumDefinitionImpl):
    """
    What a tilt-series alignment was computed from
    """
    fiducial_based = PermissibleValue(
        text="fiducial_based",
        description="Computed from fiducial markers")
    patch_tracking = PermissibleValue(
        text="patch_tracking",
        description="Computed by tracking patches of the specimen, without fiducials, as IMOD does")
    projection_matching = PermissibleValue(
        text="projection_matching",
        description="Computed by matching the images to projections of a reconstruction, as AreTomo does")
    simulated = PermissibleValue(
        text="simulated",
        description="Derived from the known geometry of a simulated tilt series")

    _defn = EnumDefinition(
        name="AlignmentMethodEnum",
        description="What a tilt-series alignment was computed from",
    )

class FiducialAlignmentStatusEnum(EnumDefinitionImpl):
    """
    Whether a tomogram's alignment used fiducial markers
    """
    fiducial = PermissibleValue(
        text="fiducial",
        description="Aligned with fiducial markers")
    non_fiducial = PermissibleValue(
        text="non_fiducial",
        description="Aligned without fiducial markers")

    _defn = EnumDefinition(
        name="FiducialAlignmentStatusEnum",
        description="Whether a tomogram's alignment used fiducial markers",
    )

class TomogramProcessingEnum(EnumDefinitionImpl):
    """
    Processing applied to a tomogram after reconstruction
    """
    raw = PermissibleValue(
        text="raw",
        description="Not processed after reconstruction")
    denoised = PermissibleValue(
        text="denoised",
        description="Denoised")
    filtered = PermissibleValue(
        text="filtered",
        description="Filtered")
    filtered_even = PermissibleValue(
        text="filtered_even",
        description="Filtered, and created from the even frames only")
    filtered_odd = PermissibleValue(
        text="filtered_odd",
        description="Filtered, and created from the odd frames only")

    _defn = EnumDefinition(
        name="TomogramProcessingEnum",
        description="Processing applied to a tomogram after reconstruction",
    )

class TomogramReconstructionMethodEnum(EnumDefinitionImpl):
    """
    Algorithm used to reconstruct a tomogram
    """
    wbp = PermissibleValue(
        text="wbp",
        description="Weighted back-projection")
    sart = PermissibleValue(
        text="sart",
        description="Simultaneous algebraic reconstruction technique")
    sirt = PermissibleValue(
        text="sirt",
        description="Simultaneous iterative reconstruction technique")
    fourier_space = PermissibleValue(
        text="fourier_space",
        description="Fourier-space reconstruction")
    unknown = PermissibleValue(
        text="unknown",
        description="""The source states that the method is not known; leave the field unset when the source says nothing""")

    _defn = EnumDefinition(
        name="TomogramReconstructionMethodEnum",
        description="Algorithm used to reconstruct a tomogram",
    )

class AnnotationMethodTypeEnum(EnumDefinitionImpl):
    """
    How far a spatial annotation was made by hand or by software
    """
    manual = PermissibleValue(
        text="manual",
        description="Made by hand")
    automated = PermissibleValue(
        text="automated",
        description="Made by software, with no manual step")
    hybrid = PermissibleValue(
        text="hybrid",
        description="Made by software and by hand together, such as a network's prediction that a person corrected")
    simulated = PermissibleValue(
        text="simulated",
        description="Known from a simulation rather than found in an image")

    _defn = EnumDefinition(
        name="AnnotationMethodTypeEnum",
        description="How far a spatial annotation was made by hand or by software",
    )

class AnnotationMethodLinkTypeEnum(EnumDefinitionImpl):
    """
    What a link to an annotation method points at
    """
    source_code = PermissibleValue(
        text="source_code",
        description="Source code of the method")
    models_weights = PermissibleValue(
        text="models_weights",
        description="Weights of the trained model used")
    documentation = PermissibleValue(
        text="documentation",
        description="Documentation of the method")
    website = PermissibleValue(
        text="website",
        description="Website of the method or tool")
    other = PermissibleValue(
        text="other",
        description="Any other resource")

    _defn = EnumDefinition(
        name="AnnotationMethodLinkTypeEnum",
        description="What a link to an annotation method points at",
    )

class AnnotationShapeTypeEnum(EnumDefinitionImpl):
    """
    Kind of geometry that represents a spatial annotation
    """
    point = PermissibleValue(
        text="point",
        description="A list of positions")
    oriented_point = PermissibleValue(
        text="oriented_point",
        description="A list of positions, each with an orientation")
    segmentation_mask = PermissibleValue(
        text="segmentation_mask",
        description="A volume marking which voxels belong to the object")
    instance_segmentation_mask = PermissibleValue(
        text="instance_segmentation_mask",
        description="A volume in which each instance of the object has its own label")
    instance_segmentation = PermissibleValue(
        text="instance_segmentation",
        description="A list of points, each labelled with the instance it belongs to")
    mesh = PermissibleValue(
        text="mesh",
        description="A surface mesh")
    global_caption = PermissibleValue(
        text="global_caption",
        description="A text caption for the whole tomogram")
    annotation_caption = PermissibleValue(
        text="annotation_caption",
        description="A text caption for each instance of another shape")

    _defn = EnumDefinition(
        name="AnnotationShapeTypeEnum",
        description="Kind of geometry that represents a spatial annotation",
    )

class TiltingSchemeEnum(EnumDefinitionImpl):
    """
    Stage tilting scheme used during data collection, including `none` for untilted acquisitions
    """
    none = PermissibleValue(
        text="none",
        description="No tilting performed (single exposure or non-tilt acquisition)")
    dose_symmetric = PermissibleValue(
        text="dose_symmetric",
        description="""Dose-symmetric tilt scheme alternating around zero tilt to minimize accumulated dose at low tilt angles""")
    linear = PermissibleValue(
        text="linear",
        description="Linear tilt scheme collecting images in a single sweep from minimum to maximum tilt")
    continuous = PermissibleValue(
        text="continuous",
        description="Continuous rotation data collection (e.g., used in MicroED/3DED)")
    bidirectional = PermissibleValue(
        text="bidirectional",
        description="""Two sweeps from a starting tilt: out to one end of the range, then back to the start and out to the other end""")

    _defn = EnumDefinition(
        name="TiltingSchemeEnum",
        description="Stage tilting scheme used during data collection, including `none` for untilted acquisitions",
    )

class FunctionalSiteTypeEnum(EnumDefinitionImpl):
    """
    Types of functional sites in proteins
    """
    active_site = PermissibleValue(
        text="active_site",
        description="Enzyme active site")
    catalytic_site = PermissibleValue(
        text="catalytic_site",
        description="Catalytic residues")
    binding_site = PermissibleValue(
        text="binding_site",
        description="General binding site")
    allosteric_site = PermissibleValue(
        text="allosteric_site",
        description="Allosteric regulation site")
    substrate_binding = PermissibleValue(
        text="substrate_binding",
        description="Substrate binding site")
    cofactor_binding = PermissibleValue(
        text="cofactor_binding",
        description="Cofactor binding site")
    inhibitor_binding = PermissibleValue(
        text="inhibitor_binding",
        description="Inhibitor binding site")
    metal_binding = PermissibleValue(
        text="metal_binding",
        description="Metal ion binding site")
    nucleotide_binding = PermissibleValue(
        text="nucleotide_binding",
        description="Nucleotide binding site")
    phosphorylation_site = PermissibleValue(
        text="phosphorylation_site",
        description="Phosphorylation site")
    glycosylation_site = PermissibleValue(
        text="glycosylation_site",
        description="Glycosylation site")
    ubiquitination_site = PermissibleValue(
        text="ubiquitination_site",
        description="Ubiquitination site")
    sumoylation_site = PermissibleValue(
        text="sumoylation_site",
        description="SUMOylation site")
    acetylation_site = PermissibleValue(
        text="acetylation_site",
        description="Acetylation site")
    methylation_site = PermissibleValue(
        text="methylation_site",
        description="Methylation site")
    protein_binding = PermissibleValue(
        text="protein_binding",
        description="Protein-protein interaction site")
    dna_binding = PermissibleValue(
        text="dna_binding",
        description="DNA binding site")
    rna_binding = PermissibleValue(
        text="rna_binding",
        description="RNA binding site")
    lipid_binding = PermissibleValue(
        text="lipid_binding",
        description="Lipid binding site")

    _defn = EnumDefinition(
        name="FunctionalSiteTypeEnum",
        description="Types of functional sites in proteins",
    )

class StructuralFeatureTypeEnum(EnumDefinitionImpl):
    """
    Types of structural features
    """
    alpha_helix = PermissibleValue(
        text="alpha_helix",
        description="Alpha helix")
    beta_sheet = PermissibleValue(
        text="beta_sheet",
        description="Beta sheet")
    beta_strand = PermissibleValue(
        text="beta_strand",
        description="Beta strand")
    turn = PermissibleValue(
        text="turn",
        description="Turn structure")
    coil = PermissibleValue(
        text="coil",
        description="Random coil")
    disordered_region = PermissibleValue(
        text="disordered_region",
        description="Intrinsically disordered region")
    transmembrane_helix = PermissibleValue(
        text="transmembrane_helix",
        description="Transmembrane helix")
    signal_peptide = PermissibleValue(
        text="signal_peptide",
        description="Signal peptide")
    transit_peptide = PermissibleValue(
        text="transit_peptide",
        description="Transit peptide")
    domain = PermissibleValue(
        text="domain",
        description="Protein domain")
    repeat = PermissibleValue(
        text="repeat",
        description="Sequence repeat")
    zinc_finger = PermissibleValue(
        text="zinc_finger",
        description="Zinc finger motif")
    zinc_binding = PermissibleValue(
        text="zinc_binding",
        description="Zinc binding site")
    coiled_coil = PermissibleValue(
        text="coiled_coil",
        description="Coiled coil")
    motif = PermissibleValue(
        text="motif",
        description="Structural motif")
    cavity = PermissibleValue(
        text="cavity",
        description="Structural cavity")
    channel = PermissibleValue(
        text="channel",
        description="Molecular channel")
    pore = PermissibleValue(
        text="pore",
        description="Molecular pore")
    hinge = PermissibleValue(
        text="hinge",
        description="Hinge region")
    linker = PermissibleValue(
        text="linker",
        description="Linker region")

    _defn = EnumDefinition(
        name="StructuralFeatureTypeEnum",
        description="Types of structural features",
    )

class SecondaryStructureEnum(EnumDefinitionImpl):
    """
    Secondary structure types
    """
    helix = PermissibleValue(
        text="helix",
        description="Helix structure")
    sheet = PermissibleValue(
        text="sheet",
        description="Beta sheet")
    turn = PermissibleValue(
        text="turn",
        description="Turn")
    coil = PermissibleValue(
        text="coil",
        description="Random coil")
    helix_310 = PermissibleValue(
        text="helix_310",
        description="3-10 helix")
    helix_pi = PermissibleValue(
        text="helix_pi",
        description="Pi helix")
    bend = PermissibleValue(
        text="bend",
        description="Bend")
    bridge = PermissibleValue(
        text="bridge",
        description="Beta bridge")

    _defn = EnumDefinition(
        name="SecondaryStructureEnum",
        description="Secondary structure types",
    )

class ConformationalStateEnum(EnumDefinitionImpl):
    """
    Conformational states
    """
    open = PermissibleValue(
        text="open",
        description="Open conformation")
    closed = PermissibleValue(
        text="closed",
        description="Closed conformation")
    intermediate = PermissibleValue(
        text="intermediate",
        description="Intermediate state")
    active = PermissibleValue(
        text="active",
        description="Active conformation")
    inactive = PermissibleValue(
        text="inactive",
        description="Inactive conformation")
    apo = PermissibleValue(
        text="apo",
        description="Apo form")
    holo = PermissibleValue(
        text="holo",
        description="Holo form")
    substrate_bound = PermissibleValue(
        text="substrate_bound",
        description="Substrate-bound")
    product_bound = PermissibleValue(
        text="product_bound",
        description="Product-bound")
    inhibitor_bound = PermissibleValue(
        text="inhibitor_bound",
        description="Inhibitor-bound")
    partially_open = PermissibleValue(
        text="partially_open",
        description="Partially open")
    partially_closed = PermissibleValue(
        text="partially_closed",
        description="Partially closed")
    disordered = PermissibleValue(
        text="disordered",
        description="Disordered state")

    _defn = EnumDefinition(
        name="ConformationalStateEnum",
        description="Conformational states",
    )

class InteractionTypeEnum(EnumDefinitionImpl):
    """
    Types of molecular interactions
    """
    covalent = PermissibleValue(
        text="covalent",
        description="Covalent bond")
    hydrogen_bond = PermissibleValue(
        text="hydrogen_bond",
        description="Hydrogen bond")
    ionic = PermissibleValue(
        text="ionic",
        description="Ionic interaction")
    van_der_waals = PermissibleValue(
        text="van_der_waals",
        description="Van der Waals interaction")
    hydrophobic = PermissibleValue(
        text="hydrophobic",
        description="Hydrophobic interaction")
    aromatic = PermissibleValue(
        text="aromatic",
        description="Aromatic interaction")
    pi_stacking = PermissibleValue(
        text="pi_stacking",
        description="Pi-pi stacking")
    cation_pi = PermissibleValue(
        text="cation_pi",
        description="Cation-pi interaction")
    metal_coordination = PermissibleValue(
        text="metal_coordination",
        description="Metal coordination")
    disulfide = PermissibleValue(
        text="disulfide",
        description="Disulfide bond")

    _defn = EnumDefinition(
        name="InteractionTypeEnum",
        description="Types of molecular interactions",
    )

class BindingAffinityTypeEnum(EnumDefinitionImpl):
    """
    Types of binding affinity measurements
    """
    kd = PermissibleValue(
        text="kd",
        description="Dissociation constant")
    ki = PermissibleValue(
        text="ki",
        description="Inhibition constant")
    ic50 = PermissibleValue(
        text="ic50",
        description="Half maximal inhibitory concentration")
    ec50 = PermissibleValue(
        text="ec50",
        description="Half maximal effective concentration")
    ka = PermissibleValue(
        text="ka",
        description="Association constant")
    km = PermissibleValue(
        text="km",
        description="Michaelis constant")

    _defn = EnumDefinition(
        name="BindingAffinityTypeEnum",
        description="Types of binding affinity measurements",
    )

class AffinityUnitEnum(EnumDefinitionImpl):
    """
    Units for affinity measurements
    """
    molar = PermissibleValue(
        text="molar",
        description="Molar (M)")
    millimolar = PermissibleValue(
        text="millimolar",
        description="Millimolar (mM)")
    micromolar = PermissibleValue(
        text="micromolar",
        description="Micromolar (µM)")
    nanomolar = PermissibleValue(
        text="nanomolar",
        description="Nanomolar (nM)")
    picomolar = PermissibleValue(
        text="picomolar",
        description="Picomolar (pM)")

    _defn = EnumDefinition(
        name="AffinityUnitEnum",
        description="Units for affinity measurements",
    )

class ComplexStabilityEnum(EnumDefinitionImpl):
    """
    Stability of protein complexes
    """
    stable = PermissibleValue(
        text="stable",
        description="Stable complex")
    transient = PermissibleValue(
        text="transient",
        description="Transient interaction")
    weak = PermissibleValue(
        text="weak",
        description="Weak interaction")
    strong = PermissibleValue(
        text="strong",
        description="Strong interaction")
    obligate = PermissibleValue(
        text="obligate",
        description="Obligate complex")
    non_obligate = PermissibleValue(
        text="non_obligate",
        description="Non-obligate complex")

    _defn = EnumDefinition(
        name="ComplexStabilityEnum",
        description="Stability of protein complexes",
    )

class InteractionEvidenceEnum(EnumDefinitionImpl):
    """
    Evidence for interactions
    """
    experimental = PermissibleValue(
        text="experimental",
        description="Experimental evidence")
    predicted = PermissibleValue(
        text="predicted",
        description="Computational prediction")
    homology = PermissibleValue(
        text="homology",
        description="Homology-based")
    coexpression = PermissibleValue(
        text="coexpression",
        description="Co-expression data")
    colocalization = PermissibleValue(
        text="colocalization",
        description="Co-localization")
    genetic = PermissibleValue(
        text="genetic",
        description="Genetic evidence")
    physical = PermissibleValue(
        text="physical",
        description="Physical interaction")
    functional = PermissibleValue(
        text="functional",
        description="Functional association")

    _defn = EnumDefinition(
        name="InteractionEvidenceEnum",
        description="Evidence for interactions",
    )

class MutationTypeEnum(EnumDefinitionImpl):
    """
    Types of mutations
    """
    missense = PermissibleValue(
        text="missense",
        description="Missense mutation")
    nonsense = PermissibleValue(
        text="nonsense",
        description="Nonsense mutation")
    frameshift = PermissibleValue(
        text="frameshift",
        description="Frameshift mutation")
    deletion = PermissibleValue(
        text="deletion",
        description="Deletion")
    insertion = PermissibleValue(
        text="insertion",
        description="Insertion")
    duplication = PermissibleValue(
        text="duplication",
        description="Duplication")
    substitution = PermissibleValue(
        text="substitution",
        description="Substitution")

    _defn = EnumDefinition(
        name="MutationTypeEnum",
        description="Types of mutations",
    )

class StabilityEffectEnum(EnumDefinitionImpl):
    """
    Effect on protein stability
    """
    stabilizing = PermissibleValue(
        text="stabilizing",
        description="Increases stability")
    destabilizing = PermissibleValue(
        text="destabilizing",
        description="Decreases stability")
    neutral = PermissibleValue(
        text="neutral",
        description="No significant effect")
    highly_stabilizing = PermissibleValue(
        text="highly_stabilizing",
        description="Strongly increases stability")
    highly_destabilizing = PermissibleValue(
        text="highly_destabilizing",
        description="Strongly decreases stability")

    _defn = EnumDefinition(
        name="StabilityEffectEnum",
        description="Effect on protein stability",
    )

class FunctionalEffectEnum(EnumDefinitionImpl):
    """
    Effect on protein function
    """
    loss_of_function = PermissibleValue(
        text="loss_of_function",
        description="Loss of function")
    gain_of_function = PermissibleValue(
        text="gain_of_function",
        description="Gain of function")
    altered_function = PermissibleValue(
        text="altered_function",
        description="Altered function")
    no_effect = PermissibleValue(
        text="no_effect",
        description="No functional effect")
    partial_loss = PermissibleValue(
        text="partial_loss",
        description="Partial loss of function")
    enhanced_function = PermissibleValue(
        text="enhanced_function",
        description="Enhanced function")

    _defn = EnumDefinition(
        name="FunctionalEffectEnum",
        description="Effect on protein function",
    )

class ClinicalSignificanceEnum(EnumDefinitionImpl):
    """
    Clinical significance of variants
    """
    pathogenic = PermissibleValue(
        text="pathogenic",
        description="Pathogenic")
    likely_pathogenic = PermissibleValue(
        text="likely_pathogenic",
        description="Likely pathogenic")
    benign = PermissibleValue(
        text="benign",
        description="Benign")
    likely_benign = PermissibleValue(
        text="likely_benign",
        description="Likely benign")
    uncertain_significance = PermissibleValue(
        text="uncertain_significance",
        description="Uncertain significance")

    _defn = EnumDefinition(
        name="ClinicalSignificanceEnum",
        description="Clinical significance of variants",
    )

class BiophysicalPropertyEnum(EnumDefinitionImpl):
    """
    Types of biophysical properties
    """
    melting_temperature = PermissibleValue(
        text="melting_temperature",
        description="Melting temperature (Tm)")
    stability = PermissibleValue(
        text="stability",
        description="Thermodynamic stability")
    folding_rate = PermissibleValue(
        text="folding_rate",
        description="Folding rate")
    unfolding_rate = PermissibleValue(
        text="unfolding_rate",
        description="Unfolding rate")
    aggregation_propensity = PermissibleValue(
        text="aggregation_propensity",
        description="Aggregation propensity")
    solubility = PermissibleValue(
        text="solubility",
        description="Solubility")
    hydrophobicity = PermissibleValue(
        text="hydrophobicity",
        description="Hydrophobicity")
    isoelectric_point = PermissibleValue(
        text="isoelectric_point",
        description="Isoelectric point (pI)")
    extinction_coefficient = PermissibleValue(
        text="extinction_coefficient",
        description="Extinction coefficient")
    molecular_weight = PermissibleValue(
        text="molecular_weight",
        description="Molecular weight")
    diffusion_coefficient = PermissibleValue(
        text="diffusion_coefficient",
        description="Diffusion coefficient")
    sedimentation_coefficient = PermissibleValue(
        text="sedimentation_coefficient",
        description="Sedimentation coefficient")
    radius_of_gyration = PermissibleValue(
        text="radius_of_gyration",
        description="Radius of gyration")
    hydrodynamic_radius = PermissibleValue(
        text="hydrodynamic_radius",
        description="Hydrodynamic radius")

    _defn = EnumDefinition(
        name="BiophysicalPropertyEnum",
        description="Types of biophysical properties",
    )

class BiophysicalMethodEnum(EnumDefinitionImpl):
    """
    Methods for biophysical measurements
    """
    differential_scanning_calorimetry = PermissibleValue(
        text="differential_scanning_calorimetry",
        description="DSC")
    isothermal_titration_calorimetry = PermissibleValue(
        text="isothermal_titration_calorimetry",
        description="ITC")
    circular_dichroism = PermissibleValue(
        text="circular_dichroism",
        description="CD spectroscopy")
    fluorescence_spectroscopy = PermissibleValue(
        text="fluorescence_spectroscopy",
        description="Fluorescence")
    surface_plasmon_resonance = PermissibleValue(
        text="surface_plasmon_resonance",
        description="SPR")
    dynamic_light_scattering = PermissibleValue(
        text="dynamic_light_scattering",
        description="DLS")
    analytical_ultracentrifugation = PermissibleValue(
        text="analytical_ultracentrifugation",
        description="AUC")
    nuclear_magnetic_resonance = PermissibleValue(
        text="nuclear_magnetic_resonance",
        description="NMR")
    mass_spectrometry = PermissibleValue(
        text="mass_spectrometry",
        description="MS")

    _defn = EnumDefinition(
        name="BiophysicalMethodEnum",
        description="Methods for biophysical measurements",
    )

class PTMTypeEnum(EnumDefinitionImpl):
    """
    Types of post-translational modifications
    """
    acetylation = PermissibleValue(
        text="acetylation",
        description="protein acetylation",
        meaning=GO["0006473"])
    acylation = PermissibleValue(
        text="acylation",
        description="protein acylation",
        meaning=GO["0043543"])
    adp_ribosylation = PermissibleValue(
        text="adp_ribosylation",
        description="ADP-ribosylation")
    alkylation = PermissibleValue(
        text="alkylation",
        description="protein alkylation",
        meaning=GO["0008213"])
    arginylation = PermissibleValue(
        text="arginylation",
        description="protein arginylation",
        meaning=GO["0016598"])
    carbamoylation = PermissibleValue(
        text="carbamoylation",
        description="protein carbamoylation",
        meaning=GO["0046944"])
    carboxylation = PermissibleValue(
        text="carboxylation",
        description="protein carboxylation",
        meaning=GO["0018214"])
    deacylation = PermissibleValue(
        text="deacylation",
        description="protein deacylation",
        meaning=GO["0035601"])
    dealkylation = PermissibleValue(
        text="dealkylation",
        description="protein dealkylation",
        meaning=GO["0008214"])
    deamidation = PermissibleValue(
        text="deamidation",
        description="deamidation")
    deamination = PermissibleValue(
        text="deamination",
        description="protein deamination",
        meaning=GO["0018277"])
    deglutathionylation = PermissibleValue(
        text="deglutathionylation",
        description="protein deglutathionylation",
        meaning=GO["0080058"])
    deglycation = PermissibleValue(
        text="deglycation",
        description="protein deglycation",
        meaning=GO["0036525"])
    deglycosylation = PermissibleValue(
        text="deglycosylation",
        description="protein deglycosylation",
        meaning=GO["0006517"])
    dephosphorylation = PermissibleValue(
        text="dephosphorylation",
        description="protein dephosphorylation",
        meaning=GO["0006470"])
    flavinylation = PermissibleValue(
        text="flavinylation",
        description="protein flavinylation",
        meaning=GO["0017013"])
    glutathionylation = PermissibleValue(
        text="glutathionylation",
        description="protein glutathionylation",
        meaning=GO["0010731"])
    glycosylation = PermissibleValue(
        text="glycosylation",
        description="protein glycosylation")
    hydroxylation = PermissibleValue(
        text="hydroxylation",
        description="protein hydroxylation",
        meaning=GO["0018126"])
    lipidation = PermissibleValue(
        text="lipidation",
        description="protein lipidation",
        meaning=GO["0006497"])
    methylation = PermissibleValue(
        text="methylation",
        description="protein methylation",
        meaning=GO["0006479"])
    myristoylation = PermissibleValue(
        text="myristoylation",
        description="protein myristoylation",
        meaning=GO["0018377"])
    nitrosylation = PermissibleValue(
        text="nitrosylation",
        description="protein nitrosylation",
        meaning=GO["0017014"])
    oxidation = PermissibleValue(
        text="oxidation",
        description="protein oxidation",
        meaning=GO["0018158"])
    palmitoylation = PermissibleValue(
        text="palmitoylation",
        description="protein palmitoylation",
        meaning=GO["0018345"])
    peptidyl_amino_acid_modification = PermissibleValue(
        text="peptidyl_amino_acid_modification",
        description="peptidyl-amino acid modification",
        meaning=GO["0018193"])
    phosphorylation = PermissibleValue(
        text="phosphorylation",
        description="protein phosphorylation",
        meaning=GO["0006468"])
    post_translational_protein_modification = PermissibleValue(
        text="post_translational_protein_modification",
        description="post-translational protein modification",
        meaning=GO["0043687"])
    prenylation = PermissibleValue(
        text="prenylation",
        description="protein prenylation",
        meaning=GO["0018342"])
    proteolysis = PermissibleValue(
        text="proteolysis",
        description="proteolysis",
        meaning=GO["0006508"])
    sulfation = PermissibleValue(
        text="sulfation",
        description="protein sulfation",
        meaning=GO["0006477"])
    sulfhydration = PermissibleValue(
        text="sulfhydration",
        description="protein sulfhydration",
        meaning=GO["0044524"])
    sumoylation = PermissibleValue(
        text="sumoylation",
        description="protein sumoylation",
        meaning=GO["0016925"])
    ubiquitination = PermissibleValue(
        text="ubiquitination",
        description="protein ubiquitination",
        meaning=GO["0016567"])

    _defn = EnumDefinition(
        name="PTMTypeEnum",
        description="Types of post-translational modifications",
    )

class EvidenceTypeEnum(EnumDefinitionImpl):
    """
    Types of evidence
    """
    experimental = PermissibleValue(
        text="experimental",
        description="Direct experimental evidence")
    predicted = PermissibleValue(
        text="predicted",
        description="Computational prediction")
    inferred = PermissibleValue(
        text="inferred",
        description="Inferred from homology")
    literature = PermissibleValue(
        text="literature",
        description="Literature curation")
    author_statement = PermissibleValue(
        text="author_statement",
        description="Author statement")
    curator_inference = PermissibleValue(
        text="curator_inference",
        description="Curator inference")

    _defn = EnumDefinition(
        name="EvidenceTypeEnum",
        description="Types of evidence",
    )

class AnnotationSourceEnum(EnumDefinitionImpl):
    """
    Sources of functional annotations
    """
    pdbe = PermissibleValue(
        text="pdbe",
        description="PDBe")
    pdbe_kb = PermissibleValue(
        text="pdbe_kb",
        description="PDBe-KB")
    uniprot = PermissibleValue(
        text="uniprot",
        description="UniProt")
    pfam = PermissibleValue(
        text="pfam",
        description="Pfam")
    cath = PermissibleValue(
        text="cath",
        description="CATH")
    scop = PermissibleValue(
        text="scop",
        description="SCOP")
    interpro = PermissibleValue(
        text="interpro",
        description="InterPro")
    channelsdb = PermissibleValue(
        text="channelsdb",
        description="ChannelsDB")
    dynamine = PermissibleValue(
        text="dynamine",
        description="DynaMine")
    foldx = PermissibleValue(
        text="foldx",
        description="FoldX")
    p2rank = PermissibleValue(
        text="p2rank",
        description="P2rank")
    arpeggio = PermissibleValue(
        text="arpeggio",
        description="Arpeggio")
    covalentizer = PermissibleValue(
        text="covalentizer",
        description="Covalentizer")
    depth = PermissibleValue(
        text="depth",
        description="DEPTH")
    elmpdb = PermissibleValue(
        text="elmpdb",
        description="ELM-PDB")
    frustration = PermissibleValue(
        text="frustration",
        description="Frustration")
    kincore = PermissibleValue(
        text="kincore",
        description="KinCore")
    membranome = PermissibleValue(
        text="membranome",
        description="Membranome")
    missense3d = PermissibleValue(
        text="missense3d",
        description="Missense3D")
    mobi = PermissibleValue(
        text="mobi",
        description="MobiDB")
    nucleos = PermissibleValue(
        text="nucleos",
        description="Nucleos")
    akid = PermissibleValue(
        text="akid",
        description="AKID")
    camkinet = PermissibleValue(
        text="camkinet",
        description="CamKiNet")
    cansar = PermissibleValue(
        text="cansar",
        description="canSAR")
    credo = PermissibleValue(
        text="credo",
        description="CREDO")
    klifs = PermissibleValue(
        text="klifs",
        description="KLIFS")
    m_csm = PermissibleValue(
        text="m_csm",
        description="mCSM")
    moondb = PermissibleValue(
        text="moondb",
        description="MoonDB")
    pocketome = PermissibleValue(
        text="pocketome",
        description="Pocketome")
    propka = PermissibleValue(
        text="propka",
        description="PROPKA")
    proteins_api = PermissibleValue(
        text="proteins_api",
        description="Proteins API")
    validation = PermissibleValue(
        text="validation",
        description="Validation")
    alphafold = PermissibleValue(
        text="alphafold",
        description="AlphaFold")
    modbase = PermissibleValue(
        text="modbase",
        description="ModBase")
    swiss_model = PermissibleValue(
        text="swiss_model",
        description="SWISS-MODEL")
    intact = PermissibleValue(
        text="intact",
        description="IntAct")
    cosmic = PermissibleValue(
        text="cosmic",
        description="COSMIC")
    clinvar = PermissibleValue(
        text="clinvar",
        description="ClinVar")

    _defn = EnumDefinition(
        name="AnnotationSourceEnum",
        description="Sources of functional annotations",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "3dligandsite",
            PermissibleValue(
                text="3dligandsite",
                description="3D-LigandSite"))
        setattr(cls, "14_3_3_pred",
            PermissibleValue(
                text="14_3_3_pred",
                description="14-3-3-Pred"))

class DatabaseNameEnum(EnumDefinitionImpl):
    """
    External database names
    """
    uniprot = PermissibleValue(
        text="uniprot",
        description="UniProt")
    pdb = PermissibleValue(
        text="pdb",
        description="Protein Data Bank")
    pfam = PermissibleValue(
        text="pfam",
        description="Pfam")
    cath = PermissibleValue(
        text="cath",
        description="CATH")
    scop = PermissibleValue(
        text="scop",
        description="SCOP")
    interpro = PermissibleValue(
        text="interpro",
        description="InterPro")
    chembl = PermissibleValue(
        text="chembl",
        description="ChEMBL")
    chebi = PermissibleValue(
        text="chebi",
        description="ChEBI")
    pubchem = PermissibleValue(
        text="pubchem",
        description="PubChem")
    drugbank = PermissibleValue(
        text="drugbank",
        description="DrugBank")
    omim = PermissibleValue(
        text="omim",
        description="OMIM")
    clinvar = PermissibleValue(
        text="clinvar",
        description="ClinVar")
    cosmic = PermissibleValue(
        text="cosmic",
        description="COSMIC")
    gnomad = PermissibleValue(
        text="gnomad",
        description="gnomAD")
    intact = PermissibleValue(
        text="intact",
        description="IntAct")
    string = PermissibleValue(
        text="string",
        description="STRING")
    biogrid = PermissibleValue(
        text="biogrid",
        description="BioGRID")
    reactome = PermissibleValue(
        text="reactome",
        description="Reactome")
    kegg = PermissibleValue(
        text="kegg",
        description="KEGG")
    go = PermissibleValue(
        text="go",
        description="Gene Ontology")
    rnacentral = PermissibleValue(
        text="rnacentral",
        description="RNAcentral")
    rfam = PermissibleValue(
        text="rfam",
        description="Rfam")
    refseq = PermissibleValue(
        text="refseq",
        description="NCBI RefSeq")
    insdc = PermissibleValue(
        text="insdc",
        description="INSDC (GenBank, ENA, DDBJ)")
    mirbase = PermissibleValue(
        text="mirbase",
        description="miRBase")
    gtrnadb = PermissibleValue(
        text="gtrnadb",
        description="GtRNAdb")
    ndb = PermissibleValue(
        text="ndb",
        description="Nucleic Acid Database")
    modomics = PermissibleValue(
        text="modomics",
        description="MODOMICS, modified RNA nucleosides")
    emdb = PermissibleValue(
        text="emdb",
        description="Electron Microscopy Data Bank")
    empiar = PermissibleValue(
        text="empiar",
        description="Electron Microscopy Public Image Archive")
    cryoet_portal = PermissibleValue(
        text="cryoet_portal",
        description="Biohub CryoET Data Portal: datasets (DS-10000), depositions (CZCDP-10310) and runs (RN-241)")
    bmrb = PermissibleValue(
        text="bmrb",
        description="Biological Magnetic Resonance Data Bank")
    sasbdb = PermissibleValue(
        text="sasbdb",
        description="Small Angle Scattering Biological Data Bank")
    pdb_ihm = PermissibleValue(
        text="pdb_ihm",
        description="PDB-IHM, the archive of integrative structures")
    nakb = PermissibleValue(
        text="nakb",
        description="Nucleic Acid Knowledgebase")
    sbgrid = PermissibleValue(
        text="sbgrid",
        description="SBGrid Data Bank")
    proteindiffraction = PermissibleValue(
        text="proteindiffraction",
        description="""Integrated Resource for Reproducibility in Macromolecular Crystallography (proteindiffraction.org)""")
    olderado = PermissibleValue(
        text="olderado",
        description="OLDERADO, representative models of NMR ensembles")
    ecod = PermissibleValue(
        text="ecod",
        description="ECOD, Evolutionary Classification of Protein Domains")
    scop2 = PermissibleValue(
        text="scop2",
        description="SCOP2")
    mpstruc = PermissibleValue(
        text="mpstruc",
        description="Membrane Proteins of Known 3D Structure")
    opm = PermissibleValue(
        text="opm",
        description="Orientations of Proteins in Membranes")
    pdbtm = PermissibleValue(
        text="pdbtm",
        description="Protein Data Bank of Transmembrane Proteins")
    memprotmd = PermissibleValue(
        text="memprotmd",
        description="MemProtMD")
    glytoucan = PermissibleValue(
        text="glytoucan",
        description="GlyTouCan glycan structure repository")
    glygen = PermissibleValue(
        text="glygen",
        description="GlyGen")
    bindingdb = PermissibleValue(
        text="bindingdb",
        description="BindingDB")
    binding_moad = PermissibleValue(
        text="binding_moad",
        description="Binding MOAD")
    pdbbind = PermissibleValue(
        text="pdbbind",
        description="PDBbind-CN")
    atc = PermissibleValue(
        text="atc",
        description="WHO Anatomical Therapeutic Chemical classification")
    other = PermissibleValue(
        text="other",
        description="A database with no value of its own here; DatabaseCrossReference.description names it")

    _defn = EnumDefinition(
        name="DatabaseNameEnum",
        description="External database names",
    )

# Slots
class slots:
    pass

slots.instrument_type = Slot(uri=LAMBDA.instrument_type, name="instrument_type", curie=LAMBDA.curie('instrument_type'),
                   model_uri=LAMBDA.instrument_type, domain=None, range=Optional[str])

slots.additional_metrics = Slot(uri=LAMBDA.additional_metrics, name="additional_metrics", curie=LAMBDA.curie('additional_metrics'),
                   model_uri=LAMBDA.additional_metrics, domain=None, range=Optional[Union[Union[dict, QuantityValue], list[Union[dict, QuantityValue]]]])

slots.additional_properties = Slot(uri=LAMBDA.additional_properties, name="additional_properties", curie=LAMBDA.curie('additional_properties'),
                   model_uri=LAMBDA.additional_properties, domain=None, range=Optional[Union[Union[dict, TextValue], list[Union[dict, TextValue]]]])

slots.image_type = Slot(uri=LAMBDA.image_type, name="image_type", curie=LAMBDA.curie('image_type'),
                   model_uri=LAMBDA.image_type, domain=None, range=Optional[str])

slots.attribute = Slot(uri=LAMBDA.attribute, name="attribute", curie=LAMBDA.curie('attribute'),
                   model_uri=LAMBDA.attribute, domain=None, range=Union[dict, Attribute])

slots.numeric_value = Slot(uri=LAMBDA.numeric_value, name="numeric_value", curie=LAMBDA.curie('numeric_value'),
                   model_uri=LAMBDA.numeric_value, domain=None, range=Optional[float], mappings = [NMDC["numeric_value"], QUD["quantityValue"], SCHEMA["value"]])

slots.minimum_numeric_value = Slot(uri=LAMBDA.minimum_numeric_value, name="minimum_numeric_value", curie=LAMBDA.curie('minimum_numeric_value'),
                   model_uri=LAMBDA.minimum_numeric_value, domain=None, range=Optional[float], mappings = [NMDC["minimum_numeric_value"]])

slots.maximum_numeric_value = Slot(uri=LAMBDA.maximum_numeric_value, name="maximum_numeric_value", curie=LAMBDA.curie('maximum_numeric_value'),
                   model_uri=LAMBDA.maximum_numeric_value, domain=None, range=Optional[float], mappings = [NMDC["maximum_numeric_value"]])

slots.raw_value = Slot(uri=LAMBDA.raw_value, name="raw_value", curie=LAMBDA.curie('raw_value'),
                   model_uri=LAMBDA.raw_value, domain=None, range=Optional[str], mappings = [NMDC["raw_value"]])

slots.unit = Slot(uri=LAMBDA.unit, name="unit", curie=LAMBDA.curie('unit'),
                   model_uri=LAMBDA.unit, domain=None, range=Optional[str], mappings = [NMDC["unit"], QUD["unit"], SCHEMA["unitCode"], UO["0000000"]])

slots.unit_cv_id = Slot(uri=LAMBDA.unit_cv_id, name="unit_cv_id", curie=LAMBDA.curie('unit_cv_id'),
                   model_uri=LAMBDA.unit_cv_id, domain=None, range=Optional[Union[str, Curie]])

slots.value = Slot(uri=LAMBDA.value, name="value", curie=LAMBDA.curie('value'),
                   model_uri=LAMBDA.value, domain=None, range=Optional[str])

slots.value_cv_id = Slot(uri=LAMBDA.value_cv_id, name="value_cv_id", curie=LAMBDA.curie('value_cv_id'),
                   model_uri=LAMBDA.value_cv_id, domain=None, range=Optional[Union[str, Curie]])

slots.namedThing__id = Slot(uri=LAMBDA.id, name="namedThing__id", curie=LAMBDA.curie('id'),
                   model_uri=LAMBDA.namedThing__id, domain=None, range=URIRef)

slots.namedThing__title = Slot(uri=DCTERMS.title, name="namedThing__title", curie=DCTERMS.curie('title'),
                   model_uri=LAMBDA.namedThing__title, domain=None, range=Optional[str])

slots.namedThing__description = Slot(uri=LAMBDA.description, name="namedThing__description", curie=LAMBDA.curie('description'),
                   model_uri=LAMBDA.namedThing__description, domain=None, range=Optional[str])

slots.attributeGroup__description = Slot(uri=LAMBDA.description, name="attributeGroup__description", curie=LAMBDA.curie('description'),
                   model_uri=LAMBDA.attributeGroup__description, domain=None, range=Optional[str])

slots.dataset__keywords = Slot(uri=LAMBDA.keywords, name="dataset__keywords", curie=LAMBDA.curie('keywords'),
                   model_uri=LAMBDA.dataset__keywords, domain=None, range=Optional[Union[str, list[str]]])

slots.dataset__deposition_date = Slot(uri=LAMBDA.deposition_date, name="dataset__deposition_date", curie=LAMBDA.curie('deposition_date'),
                   model_uri=LAMBDA.dataset__deposition_date, domain=None, range=Optional[str])

slots.dataset__release_date = Slot(uri=LAMBDA.release_date, name="dataset__release_date", curie=LAMBDA.curie('release_date'),
                   model_uri=LAMBDA.dataset__release_date, domain=None, range=Optional[str])

slots.dataset__last_revision_date = Slot(uri=LAMBDA.last_revision_date, name="dataset__last_revision_date", curie=LAMBDA.curie('last_revision_date'),
                   model_uri=LAMBDA.dataset__last_revision_date, domain=None, range=Optional[str])

slots.dataset__revision = Slot(uri=LAMBDA.revision, name="dataset__revision", curie=LAMBDA.curie('revision'),
                   model_uri=LAMBDA.dataset__revision, domain=None, range=Optional[str])

slots.dataset__studies = Slot(uri=LAMBDA.studies, name="dataset__studies", curie=LAMBDA.curie('studies'),
                   model_uri=LAMBDA.dataset__studies, domain=None, range=Optional[Union[dict[Union[str, StudyId], Union[dict, Study]], list[Union[dict, Study]]]])

slots.dataset__persons = Slot(uri=LAMBDA.persons, name="dataset__persons", curie=LAMBDA.curie('persons'),
                   model_uri=LAMBDA.dataset__persons, domain=None, range=Optional[Union[dict[Union[str, PersonId], Union[dict, Person]], list[Union[dict, Person]]]])

slots.dataset__organizations = Slot(uri=LAMBDA.organizations, name="dataset__organizations", curie=LAMBDA.curie('organizations'),
                   model_uri=LAMBDA.dataset__organizations, domain=None, range=Optional[Union[dict[Union[str, OrganizationId], Union[dict, Organization]], list[Union[dict, Organization]]]])

slots.dataset__publications = Slot(uri=LAMBDA.publications, name="dataset__publications", curie=LAMBDA.curie('publications'),
                   model_uri=LAMBDA.dataset__publications, domain=None, range=Optional[Union[dict[Union[str, PublicationId], Union[dict, Publication]], list[Union[dict, Publication]]]])

slots.dataset__instruments = Slot(uri=LAMBDA.instruments, name="dataset__instruments", curie=LAMBDA.curie('instruments'),
                   model_uri=LAMBDA.dataset__instruments, domain=None, range=Optional[Union[dict[Union[str, InstrumentId], Union[dict, Instrument]], list[Union[dict, Instrument]]]])

slots.dataset__proteins = Slot(uri=LAMBDA.proteins, name="dataset__proteins", curie=LAMBDA.curie('proteins'),
                   model_uri=LAMBDA.dataset__proteins, domain=None, range=Optional[Union[dict[Union[str, ProteinId], Union[dict, Protein]], list[Union[dict, Protein]]]])

slots.dataset__protein_constructs = Slot(uri=LAMBDA.protein_constructs, name="dataset__protein_constructs", curie=LAMBDA.curie('protein_constructs'),
                   model_uri=LAMBDA.dataset__protein_constructs, domain=None, range=Optional[Union[dict[Union[str, ProteinConstructId], Union[dict, ProteinConstruct]], list[Union[dict, ProteinConstruct]]]])

slots.dataset__nucleic_acids = Slot(uri=LAMBDA.nucleic_acids, name="dataset__nucleic_acids", curie=LAMBDA.curie('nucleic_acids'),
                   model_uri=LAMBDA.dataset__nucleic_acids, domain=None, range=Optional[Union[dict[Union[str, NucleicAcidId], Union[dict, NucleicAcid]], list[Union[dict, NucleicAcid]]]])

slots.dataset__small_molecules = Slot(uri=LAMBDA.small_molecules, name="dataset__small_molecules", curie=LAMBDA.curie('small_molecules'),
                   model_uri=LAMBDA.dataset__small_molecules, domain=None, range=Optional[Union[dict[Union[str, SmallMoleculeId], Union[dict, SmallMolecule]], list[Union[dict, SmallMolecule]]]])

slots.dataset__samples = Slot(uri=LAMBDA.samples, name="dataset__samples", curie=LAMBDA.curie('samples'),
                   model_uri=LAMBDA.dataset__samples, domain=None, range=Optional[Union[dict[Union[str, SampleId], Union[dict, Sample]], list[Union[dict, Sample]]]])

slots.dataset__sample_components = Slot(uri=LAMBDA.sample_components, name="dataset__sample_components", curie=LAMBDA.curie('sample_components'),
                   model_uri=LAMBDA.dataset__sample_components, domain=None, range=Optional[Union[dict[Union[str, SampleComponentId], Union[dict, SampleComponent]], list[Union[dict, SampleComponent]]]])

slots.dataset__sample_preparations = Slot(uri=LAMBDA.sample_preparations, name="dataset__sample_preparations", curie=LAMBDA.curie('sample_preparations'),
                   model_uri=LAMBDA.dataset__sample_preparations, domain=None, range=Optional[Union[dict[Union[str, SamplePreparationId], Union[dict, SamplePreparation]], list[Union[dict, SamplePreparation]]]])

slots.dataset__experiment_runs = Slot(uri=LAMBDA.experiment_runs, name="dataset__experiment_runs", curie=LAMBDA.curie('experiment_runs'),
                   model_uri=LAMBDA.dataset__experiment_runs, domain=None, range=Optional[Union[dict[Union[str, ExperimentRunId], Union[dict, ExperimentRun]], list[Union[dict, ExperimentRun]]]])

slots.dataset__tilt_series = Slot(uri=LAMBDA.tilt_series, name="dataset__tilt_series", curie=LAMBDA.curie('tilt_series'),
                   model_uri=LAMBDA.dataset__tilt_series, domain=None, range=Optional[Union[dict[Union[str, TiltSeriesId], Union[dict, TiltSeries]], list[Union[dict, TiltSeries]]]])

slots.dataset__tilt_series_alignments = Slot(uri=LAMBDA.tilt_series_alignments, name="dataset__tilt_series_alignments", curie=LAMBDA.curie('tilt_series_alignments'),
                   model_uri=LAMBDA.dataset__tilt_series_alignments, domain=None, range=Optional[Union[dict[Union[str, TiltSeriesAlignmentId], Union[dict, TiltSeriesAlignment]], list[Union[dict, TiltSeriesAlignment]]]])

slots.dataset__tilt_series_alignment_parameters = Slot(uri=LAMBDA.tilt_series_alignment_parameters, name="dataset__tilt_series_alignment_parameters", curie=LAMBDA.curie('tilt_series_alignment_parameters'),
                   model_uri=LAMBDA.dataset__tilt_series_alignment_parameters, domain=None, range=Optional[Union[Union[dict, TiltSeriesAlignmentParameters], list[Union[dict, TiltSeriesAlignmentParameters]]]])

slots.dataset__workflow_runs = Slot(uri=LAMBDA.workflow_runs, name="dataset__workflow_runs", curie=LAMBDA.curie('workflow_runs'),
                   model_uri=LAMBDA.dataset__workflow_runs, domain=None, range=Optional[Union[dict[Union[str, WorkflowRunId], Union[dict, WorkflowRun]], list[Union[dict, WorkflowRun]]]])

slots.dataset__data_files = Slot(uri=LAMBDA.data_files, name="dataset__data_files", curie=LAMBDA.curie('data_files'),
                   model_uri=LAMBDA.dataset__data_files, domain=None, range=Optional[Union[dict[Union[str, DataFileId], Union[dict, DataFile]], list[Union[dict, DataFile]]]])

slots.dataset__images = Slot(uri=LAMBDA.images, name="dataset__images", curie=LAMBDA.curie('images'),
                   model_uri=LAMBDA.dataset__images, domain=None, range=Optional[Union[dict[Union[str, ImageId], Union[dict, Image]], list[Union[dict, Image]]]])

slots.dataset__spatial_annotations = Slot(uri=LAMBDA.spatial_annotations, name="dataset__spatial_annotations", curie=LAMBDA.curie('spatial_annotations'),
                   model_uri=LAMBDA.dataset__spatial_annotations, domain=None, range=Optional[Union[dict[Union[str, SpatialAnnotationId], Union[dict, SpatialAnnotation]], list[Union[dict, SpatialAnnotation]]]])

slots.dataset__annotation_shapes = Slot(uri=LAMBDA.annotation_shapes, name="dataset__annotation_shapes", curie=LAMBDA.curie('annotation_shapes'),
                   model_uri=LAMBDA.dataset__annotation_shapes, domain=None, range=Optional[Union[dict[Union[str, AnnotationShapeId], Union[dict, AnnotationShape]], list[Union[dict, AnnotationShape]]]])

slots.dataset__study_sample_associations = Slot(uri=LAMBDA.study_sample_associations, name="dataset__study_sample_associations", curie=LAMBDA.curie('study_sample_associations'),
                   model_uri=LAMBDA.dataset__study_sample_associations, domain=None, range=Optional[Union[Union[dict, StudySampleAssociation], list[Union[dict, StudySampleAssociation]]]])

slots.dataset__study_experiment_associations = Slot(uri=LAMBDA.study_experiment_associations, name="dataset__study_experiment_associations", curie=LAMBDA.curie('study_experiment_associations'),
                   model_uri=LAMBDA.dataset__study_experiment_associations, domain=None, range=Optional[Union[Union[dict, StudyExperimentAssociation], list[Union[dict, StudyExperimentAssociation]]]])

slots.dataset__study_workflow_associations = Slot(uri=LAMBDA.study_workflow_associations, name="dataset__study_workflow_associations", curie=LAMBDA.curie('study_workflow_associations'),
                   model_uri=LAMBDA.dataset__study_workflow_associations, domain=None, range=Optional[Union[Union[dict, StudyWorkflowAssociation], list[Union[dict, StudyWorkflowAssociation]]]])

slots.dataset__experiment_sample_associations = Slot(uri=LAMBDA.experiment_sample_associations, name="dataset__experiment_sample_associations", curie=LAMBDA.curie('experiment_sample_associations'),
                   model_uri=LAMBDA.dataset__experiment_sample_associations, domain=None, range=Optional[Union[Union[dict, ExperimentSampleAssociation], list[Union[dict, ExperimentSampleAssociation]]]])

slots.dataset__experiment_instrument_associations = Slot(uri=LAMBDA.experiment_instrument_associations, name="dataset__experiment_instrument_associations", curie=LAMBDA.curie('experiment_instrument_associations'),
                   model_uri=LAMBDA.dataset__experiment_instrument_associations, domain=None, range=Optional[Union[Union[dict, ExperimentInstrumentAssociation], list[Union[dict, ExperimentInstrumentAssociation]]]])

slots.dataset__sample_protein_associations = Slot(uri=LAMBDA.sample_protein_associations, name="dataset__sample_protein_associations", curie=LAMBDA.curie('sample_protein_associations'),
                   model_uri=LAMBDA.dataset__sample_protein_associations, domain=None, range=Optional[Union[Union[dict, SampleProteinAssociation], list[Union[dict, SampleProteinAssociation]]]])

slots.dataset__sample_nucleic_acid_associations = Slot(uri=LAMBDA.sample_nucleic_acid_associations, name="dataset__sample_nucleic_acid_associations", curie=LAMBDA.curie('sample_nucleic_acid_associations'),
                   model_uri=LAMBDA.dataset__sample_nucleic_acid_associations, domain=None, range=Optional[Union[Union[dict, SampleNucleicAcidAssociation], list[Union[dict, SampleNucleicAcidAssociation]]]])

slots.dataset__sample_component_interactions = Slot(uri=LAMBDA.sample_component_interactions, name="dataset__sample_component_interactions", curie=LAMBDA.curie('sample_component_interactions'),
                   model_uri=LAMBDA.dataset__sample_component_interactions, domain=None, range=Optional[Union[Union[dict, SampleComponentInteraction], list[Union[dict, SampleComponentInteraction]]]])

slots.dataset__workflow_experiment_associations = Slot(uri=LAMBDA.workflow_experiment_associations, name="dataset__workflow_experiment_associations", curie=LAMBDA.curie('workflow_experiment_associations'),
                   model_uri=LAMBDA.dataset__workflow_experiment_associations, domain=None, range=Optional[Union[Union[dict, WorkflowExperimentAssociation], list[Union[dict, WorkflowExperimentAssociation]]]])

slots.dataset__workflow_input_associations = Slot(uri=LAMBDA.workflow_input_associations, name="dataset__workflow_input_associations", curie=LAMBDA.curie('workflow_input_associations'),
                   model_uri=LAMBDA.dataset__workflow_input_associations, domain=None, range=Optional[Union[Union[dict, WorkflowInputAssociation], list[Union[dict, WorkflowInputAssociation]]]])

slots.dataset__workflow_output_associations = Slot(uri=LAMBDA.workflow_output_associations, name="dataset__workflow_output_associations", curie=LAMBDA.curie('workflow_output_associations'),
                   model_uri=LAMBDA.dataset__workflow_output_associations, domain=None, range=Optional[Union[Union[dict, WorkflowOutputAssociation], list[Union[dict, WorkflowOutputAssociation]]]])

slots.dataset__study_person_associations = Slot(uri=LAMBDA.study_person_associations, name="dataset__study_person_associations", curie=LAMBDA.curie('study_person_associations'),
                   model_uri=LAMBDA.dataset__study_person_associations, domain=None, range=Optional[Union[Union[dict, StudyPersonAssociation], list[Union[dict, StudyPersonAssociation]]]])

slots.dataset__experiment_person_associations = Slot(uri=LAMBDA.experiment_person_associations, name="dataset__experiment_person_associations", curie=LAMBDA.curie('experiment_person_associations'),
                   model_uri=LAMBDA.dataset__experiment_person_associations, domain=None, range=Optional[Union[Union[dict, ExperimentPersonAssociation], list[Union[dict, ExperimentPersonAssociation]]]])

slots.dataset__workflow_person_associations = Slot(uri=LAMBDA.workflow_person_associations, name="dataset__workflow_person_associations", curie=LAMBDA.curie('workflow_person_associations'),
                   model_uri=LAMBDA.dataset__workflow_person_associations, domain=None, range=Optional[Union[Union[dict, WorkflowPersonAssociation], list[Union[dict, WorkflowPersonAssociation]]]])

slots.dataset__spatial_annotation_person_associations = Slot(uri=LAMBDA.spatial_annotation_person_associations, name="dataset__spatial_annotation_person_associations", curie=LAMBDA.curie('spatial_annotation_person_associations'),
                   model_uri=LAMBDA.dataset__spatial_annotation_person_associations, domain=None, range=Optional[Union[Union[dict, SpatialAnnotationPersonAssociation], list[Union[dict, SpatialAnnotationPersonAssociation]]]])

slots.dataset__annotation_shape_file_associations = Slot(uri=LAMBDA.annotation_shape_file_associations, name="dataset__annotation_shape_file_associations", curie=LAMBDA.curie('annotation_shape_file_associations'),
                   model_uri=LAMBDA.dataset__annotation_shape_file_associations, domain=None, range=Optional[Union[Union[dict, AnnotationShapeFileAssociation], list[Union[dict, AnnotationShapeFileAssociation]]]])

slots.dataset__annotation_file_reconstruction_associations = Slot(uri=LAMBDA.annotation_file_reconstruction_associations, name="dataset__annotation_file_reconstruction_associations", curie=LAMBDA.curie('annotation_file_reconstruction_associations'),
                   model_uri=LAMBDA.dataset__annotation_file_reconstruction_associations, domain=None, range=Optional[Union[Union[dict, AnnotationFileReconstructionAssociation], list[Union[dict, AnnotationFileReconstructionAssociation]]]])

slots.dataset__study_organization_associations = Slot(uri=LAMBDA.study_organization_associations, name="dataset__study_organization_associations", curie=LAMBDA.curie('study_organization_associations'),
                   model_uri=LAMBDA.dataset__study_organization_associations, domain=None, range=Optional[Union[Union[dict, StudyOrganizationAssociation], list[Union[dict, StudyOrganizationAssociation]]]])

slots.dataset__study_publication_associations = Slot(uri=LAMBDA.study_publication_associations, name="dataset__study_publication_associations", curie=LAMBDA.curie('study_publication_associations'),
                   model_uri=LAMBDA.dataset__study_publication_associations, domain=None, range=Optional[Union[Union[dict, StudyPublicationAssociation], list[Union[dict, StudyPublicationAssociation]]]])

slots.dataset__person_organization_associations = Slot(uri=LAMBDA.person_organization_associations, name="dataset__person_organization_associations", curie=LAMBDA.curie('person_organization_associations'),
                   model_uri=LAMBDA.dataset__person_organization_associations, domain=None, range=Optional[Union[Union[dict, PersonOrganizationAssociation], list[Union[dict, PersonOrganizationAssociation]]]])

slots.study__proposal_id = Slot(uri=LAMBDA.proposal_id, name="study__proposal_id", curie=LAMBDA.curie('proposal_id'),
                   model_uri=LAMBDA.study__proposal_id, domain=None, range=Optional[str])

slots.study__keywords = Slot(uri=LAMBDA.keywords, name="study__keywords", curie=LAMBDA.curie('keywords'),
                   model_uri=LAMBDA.study__keywords, domain=None, range=Optional[Union[str, list[str]]])

slots.study__database_cross_references = Slot(uri=LAMBDA.database_cross_references, name="study__database_cross_references", curie=LAMBDA.curie('database_cross_references'),
                   model_uri=LAMBDA.study__database_cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.publication__doi = Slot(uri=LAMBDA.doi, name="publication__doi", curie=LAMBDA.curie('doi'),
                   model_uri=LAMBDA.publication__doi, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.publication__pubmed_id = Slot(uri=LAMBDA.pubmed_id, name="publication__pubmed_id", curie=LAMBDA.curie('pubmed_id'),
                   model_uri=LAMBDA.publication__pubmed_id, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.publication__authors = Slot(uri=LAMBDA.authors, name="publication__authors", curie=LAMBDA.curie('authors'),
                   model_uri=LAMBDA.publication__authors, domain=None, range=Optional[Union[str, list[str]]])

slots.publication__journal = Slot(uri=LAMBDA.journal, name="publication__journal", curie=LAMBDA.curie('journal'),
                   model_uri=LAMBDA.publication__journal, domain=None, range=Optional[str])

slots.publication__journal_abbreviation = Slot(uri=LAMBDA.journal_abbreviation, name="publication__journal_abbreviation", curie=LAMBDA.curie('journal_abbreviation'),
                   model_uri=LAMBDA.publication__journal_abbreviation, domain=None, range=Optional[str])

slots.publication__journal_issn = Slot(uri=LAMBDA.journal_issn, name="publication__journal_issn", curie=LAMBDA.curie('journal_issn'),
                   model_uri=LAMBDA.publication__journal_issn, domain=None, range=Optional[str])

slots.publication__journal_country = Slot(uri=LAMBDA.journal_country, name="publication__journal_country", curie=LAMBDA.curie('journal_country'),
                   model_uri=LAMBDA.publication__journal_country, domain=None, range=Optional[str])

slots.publication__volume = Slot(uri=LAMBDA.volume, name="publication__volume", curie=LAMBDA.curie('volume'),
                   model_uri=LAMBDA.publication__volume, domain=None, range=Optional[str])

slots.publication__issue = Slot(uri=LAMBDA.issue, name="publication__issue", curie=LAMBDA.curie('issue'),
                   model_uri=LAMBDA.publication__issue, domain=None, range=Optional[str])

slots.publication__page_first = Slot(uri=LAMBDA.page_first, name="publication__page_first", curie=LAMBDA.curie('page_first'),
                   model_uri=LAMBDA.publication__page_first, domain=None, range=Optional[str])

slots.publication__page_last = Slot(uri=LAMBDA.page_last, name="publication__page_last", curie=LAMBDA.curie('page_last'),
                   model_uri=LAMBDA.publication__page_last, domain=None, range=Optional[str])

slots.publication__year = Slot(uri=LAMBDA.year, name="publication__year", curie=LAMBDA.curie('year'),
                   model_uri=LAMBDA.publication__year, domain=None, range=Optional[int])

slots.publication__language = Slot(uri=LAMBDA.language, name="publication__language", curie=LAMBDA.curie('language'),
                   model_uri=LAMBDA.publication__language, domain=None, range=Optional[str])

slots.publication__book_title = Slot(uri=LAMBDA.book_title, name="publication__book_title", curie=LAMBDA.curie('book_title'),
                   model_uri=LAMBDA.publication__book_title, domain=None, range=Optional[str])

slots.publication__book_publisher = Slot(uri=LAMBDA.book_publisher, name="publication__book_publisher", curie=LAMBDA.curie('book_publisher'),
                   model_uri=LAMBDA.publication__book_publisher, domain=None, range=Optional[str])

slots.publication__book_publisher_city = Slot(uri=LAMBDA.book_publisher_city, name="publication__book_publisher_city", curie=LAMBDA.curie('book_publisher_city'),
                   model_uri=LAMBDA.publication__book_publisher_city, domain=None, range=Optional[str])

slots.publication__book_isbn = Slot(uri=LAMBDA.book_isbn, name="publication__book_isbn", curie=LAMBDA.curie('book_isbn'),
                   model_uri=LAMBDA.publication__book_isbn, domain=None, range=Optional[str])

slots.publication__unpublished = Slot(uri=LAMBDA.unpublished, name="publication__unpublished", curie=LAMBDA.curie('unpublished'),
                   model_uri=LAMBDA.publication__unpublished, domain=None, range=Optional[Union[bool, Bool]])

slots.studyPublicationAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studyPublicationAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studyPublicationAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studyPublicationAssociation__publication_id = Slot(uri=LAMBDA.publication_id, name="studyPublicationAssociation__publication_id", curie=LAMBDA.curie('publication_id'),
                   model_uri=LAMBDA.studyPublicationAssociation__publication_id, domain=None, range=Union[str, PublicationId])

slots.studyPublicationAssociation__is_primary = Slot(uri=LAMBDA.is_primary, name="studyPublicationAssociation__is_primary", curie=LAMBDA.curie('is_primary'),
                   model_uri=LAMBDA.studyPublicationAssociation__is_primary, domain=None, range=Optional[Union[bool, Bool]])

slots.person__orcid = Slot(uri=LAMBDA.orcid, name="person__orcid", curie=LAMBDA.curie('orcid'),
                   model_uri=LAMBDA.person__orcid, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^https://orcid\.org/\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$'))

slots.person__full_name = Slot(uri=LAMBDA.full_name, name="person__full_name", curie=LAMBDA.curie('full_name'),
                   model_uri=LAMBDA.person__full_name, domain=None, range=Optional[str])

slots.person__given_name = Slot(uri=LAMBDA.given_name, name="person__given_name", curie=LAMBDA.curie('given_name'),
                   model_uri=LAMBDA.person__given_name, domain=None, range=Optional[str])

slots.person__family_name = Slot(uri=LAMBDA.family_name, name="person__family_name", curie=LAMBDA.curie('family_name'),
                   model_uri=LAMBDA.person__family_name, domain=None, range=Optional[str])

slots.person__email = Slot(uri=LAMBDA.email, name="person__email", curie=LAMBDA.curie('email'),
                   model_uri=LAMBDA.person__email, domain=None, range=Optional[str])

slots.person__affiliation = Slot(uri=LAMBDA.affiliation, name="person__affiliation", curie=LAMBDA.curie('affiliation'),
                   model_uri=LAMBDA.person__affiliation, domain=None, range=Optional[str])

slots.person__affiliation_ror = Slot(uri=LAMBDA.affiliation_ror, name="person__affiliation_ror", curie=LAMBDA.curie('affiliation_ror'),
                   model_uri=LAMBDA.person__affiliation_ror, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^https://ror\.org/\w+$'))

slots.person__person_local_id = Slot(uri=LAMBDA.person_local_id, name="person__person_local_id", curie=LAMBDA.curie('person_local_id'),
                   model_uri=LAMBDA.person__person_local_id, domain=None, range=Optional[str])

slots.organization__ror = Slot(uri=LAMBDA.ror, name="organization__ror", curie=LAMBDA.curie('ror'),
                   model_uri=LAMBDA.organization__ror, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^https://ror\.org/\w+$'))

slots.organization__acronym = Slot(uri=LAMBDA.acronym, name="organization__acronym", curie=LAMBDA.curie('acronym'),
                   model_uri=LAMBDA.organization__acronym, domain=None, range=Optional[str])

slots.organization__organization_type = Slot(uri=LAMBDA.organization_type, name="organization__organization_type", curie=LAMBDA.curie('organization_type'),
                   model_uri=LAMBDA.organization__organization_type, domain=None, range=Optional[Union[str, "OrganizationTypeEnum"]])

slots.organization__facility_code = Slot(uri=LAMBDA.facility_code, name="organization__facility_code", curie=LAMBDA.curie('facility_code'),
                   model_uri=LAMBDA.organization__facility_code, domain=None, range=Optional[Union[str, "FacilityEnum"]])

slots.organization__facility_type = Slot(uri=LAMBDA.facility_type, name="organization__facility_type", curie=LAMBDA.curie('facility_type'),
                   model_uri=LAMBDA.organization__facility_type, domain=None, range=Optional[Union[str, "FacilityTypeEnum"]])

slots.organization__parent_organization_id = Slot(uri=LAMBDA.parent_organization_id, name="organization__parent_organization_id", curie=LAMBDA.curie('parent_organization_id'),
                   model_uri=LAMBDA.organization__parent_organization_id, domain=None, range=Optional[Union[str, OrganizationId]])

slots.organization__location = Slot(uri=LAMBDA.location, name="organization__location", curie=LAMBDA.curie('location'),
                   model_uri=LAMBDA.organization__location, domain=None, range=Optional[str])

slots.organization__country = Slot(uri=LAMBDA.country, name="organization__country", curie=LAMBDA.curie('country'),
                   model_uri=LAMBDA.organization__country, domain=None, range=Optional[str])

slots.organization__website = Slot(uri=LAMBDA.website, name="organization__website", curie=LAMBDA.curie('website'),
                   model_uri=LAMBDA.organization__website, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.organization__wikidata_id = Slot(uri=LAMBDA.wikidata_id, name="organization__wikidata_id", curie=LAMBDA.curie('wikidata_id'),
                   model_uri=LAMBDA.organization__wikidata_id, domain=None, range=Optional[str])

slots.organization__is_doe_facility = Slot(uri=LAMBDA.is_doe_facility, name="organization__is_doe_facility", curie=LAMBDA.curie('is_doe_facility'),
                   model_uri=LAMBDA.organization__is_doe_facility, domain=None, range=Optional[Union[bool, Bool]])

slots.organization__doe_office = Slot(uri=LAMBDA.doe_office, name="organization__doe_office", curie=LAMBDA.curie('doe_office'),
                   model_uri=LAMBDA.organization__doe_office, domain=None, range=Optional[str])

slots.sample__sample_code = Slot(uri=LAMBDA.sample_code, name="sample__sample_code", curie=LAMBDA.curie('sample_code'),
                   model_uri=LAMBDA.sample__sample_code, domain=None, range=str)

slots.sample__sample_type = Slot(uri=LAMBDA.sample_type, name="sample__sample_type", curie=LAMBDA.curie('sample_type'),
                   model_uri=LAMBDA.sample__sample_type, domain=None, range=Union[str, "SampleTypeEnum"])

slots.sample__molecular_composition = Slot(uri=LAMBDA.molecular_composition, name="sample__molecular_composition", curie=LAMBDA.curie('molecular_composition'),
                   model_uri=LAMBDA.sample__molecular_composition, domain=None, range=Optional[Union[dict, MolecularComposition]])

slots.sample__molecular_weight = Slot(uri=LAMBDA.molecular_weight, name="sample__molecular_weight", curie=LAMBDA.curie('molecular_weight'),
                   model_uri=LAMBDA.sample__molecular_weight, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sample__concentration = Slot(uri=LAMBDA.concentration, name="sample__concentration", curie=LAMBDA.curie('concentration'),
                   model_uri=LAMBDA.sample__concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sample__buffer_composition = Slot(uri=LAMBDA.buffer_composition, name="sample__buffer_composition", curie=LAMBDA.curie('buffer_composition'),
                   model_uri=LAMBDA.sample__buffer_composition, domain=None, range=Optional[Union[dict, BufferComposition]])

slots.sample__preparation_method = Slot(uri=LAMBDA.preparation_method, name="sample__preparation_method", curie=LAMBDA.curie('preparation_method'),
                   model_uri=LAMBDA.sample__preparation_method, domain=None, range=Optional[str])

slots.sample__storage_conditions = Slot(uri=LAMBDA.storage_conditions, name="sample__storage_conditions", curie=LAMBDA.curie('storage_conditions'),
                   model_uri=LAMBDA.sample__storage_conditions, domain=None, range=Optional[Union[dict, StorageConditions]])

slots.sample__organism = Slot(uri=LAMBDA.organism, name="sample__organism", curie=LAMBDA.curie('organism'),
                   model_uri=LAMBDA.sample__organism, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__anatomy = Slot(uri=LAMBDA.anatomy, name="sample__anatomy", curie=LAMBDA.curie('anatomy'),
                   model_uri=LAMBDA.sample__anatomy, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__cell_type = Slot(uri=LAMBDA.cell_type, name="sample__cell_type", curie=LAMBDA.curie('cell_type'),
                   model_uri=LAMBDA.sample__cell_type, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__strain_or_cell_line = Slot(uri=LAMBDA.strain_or_cell_line, name="sample__strain_or_cell_line", curie=LAMBDA.curie('strain_or_cell_line'),
                   model_uri=LAMBDA.sample__strain_or_cell_line, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__cellular_component = Slot(uri=LAMBDA.cellular_component, name="sample__cellular_component", curie=LAMBDA.curie('cellular_component'),
                   model_uri=LAMBDA.sample__cellular_component, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__development_stage = Slot(uri=LAMBDA.development_stage, name="sample__development_stage", curie=LAMBDA.curie('development_stage'),
                   model_uri=LAMBDA.sample__development_stage, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__condition = Slot(uri=LAMBDA.condition, name="sample__condition", curie=LAMBDA.curie('condition'),
                   model_uri=LAMBDA.sample__condition, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sample__parent_sample_id = Slot(uri=LAMBDA.parent_sample_id, name="sample__parent_sample_id", curie=LAMBDA.curie('parent_sample_id'),
                   model_uri=LAMBDA.sample__parent_sample_id, domain=None, range=Optional[Union[str, SampleId]])

slots.sample__purity_percentage = Slot(uri=LAMBDA.purity_percentage, name="sample__purity_percentage", curie=LAMBDA.curie('purity_percentage'),
                   model_uri=LAMBDA.sample__purity_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sample__quality_metrics = Slot(uri=LAMBDA.quality_metrics, name="sample__quality_metrics", curie=LAMBDA.curie('quality_metrics'),
                   model_uri=LAMBDA.sample__quality_metrics, domain=None, range=Optional[str])

slots.sample__functional_sites = Slot(uri=LAMBDA.functional_sites, name="sample__functional_sites", curie=LAMBDA.curie('functional_sites'),
                   model_uri=LAMBDA.sample__functional_sites, domain=None, range=Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, FunctionalSite]], list[Union[dict, FunctionalSite]]]])

slots.sample__structural_features = Slot(uri=LAMBDA.structural_features, name="sample__structural_features", curie=LAMBDA.curie('structural_features'),
                   model_uri=LAMBDA.sample__structural_features, domain=None, range=Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, StructuralFeature]], list[Union[dict, StructuralFeature]]]])

slots.sample__protein_interactions = Slot(uri=LAMBDA.protein_interactions, name="sample__protein_interactions", curie=LAMBDA.curie('protein_interactions'),
                   model_uri=LAMBDA.sample__protein_interactions, domain=None, range=Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, ProteinProteinInteraction]], list[Union[dict, ProteinProteinInteraction]]]])

slots.sample__ligand_interactions = Slot(uri=LAMBDA.ligand_interactions, name="sample__ligand_interactions", curie=LAMBDA.curie('ligand_interactions'),
                   model_uri=LAMBDA.sample__ligand_interactions, domain=None, range=Optional[Union[Union[dict, LigandInteraction], list[Union[dict, LigandInteraction]]]])

slots.sample__mutation_effects = Slot(uri=LAMBDA.mutation_effects, name="sample__mutation_effects", curie=LAMBDA.curie('mutation_effects'),
                   model_uri=LAMBDA.sample__mutation_effects, domain=None, range=Optional[Union[dict[Union[str, MutationEffectId], Union[dict, MutationEffect]], list[Union[dict, MutationEffect]]]])

slots.sample__ptm_annotations = Slot(uri=LAMBDA.ptm_annotations, name="sample__ptm_annotations", curie=LAMBDA.curie('ptm_annotations'),
                   model_uri=LAMBDA.sample__ptm_annotations, domain=None, range=Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, PostTranslationalModification]], list[Union[dict, PostTranslationalModification]]]])

slots.sample__biophysical_properties = Slot(uri=LAMBDA.biophysical_properties, name="sample__biophysical_properties", curie=LAMBDA.curie('biophysical_properties'),
                   model_uri=LAMBDA.sample__biophysical_properties, domain=None, range=Optional[Union[Union[dict, BiophysicalProperty], list[Union[dict, BiophysicalProperty]]]])

slots.sample__evolutionary_conservation = Slot(uri=LAMBDA.evolutionary_conservation, name="sample__evolutionary_conservation", curie=LAMBDA.curie('evolutionary_conservation'),
                   model_uri=LAMBDA.sample__evolutionary_conservation, domain=None, range=Optional[Union[dict, EvolutionaryConservation]])

slots.sample__conformational_ensemble = Slot(uri=LAMBDA.conformational_ensemble, name="sample__conformational_ensemble", curie=LAMBDA.curie('conformational_ensemble'),
                   model_uri=LAMBDA.sample__conformational_ensemble, domain=None, range=Optional[Union[dict, ConformationalEnsemble]])

slots.sample__database_cross_references = Slot(uri=LAMBDA.database_cross_references, name="sample__database_cross_references", curie=LAMBDA.curie('database_cross_references'),
                   model_uri=LAMBDA.sample__database_cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.sample__protein_name = Slot(uri=LAMBDA.protein_name, name="sample__protein_name", curie=LAMBDA.curie('protein_name'),
                   model_uri=LAMBDA.sample__protein_name, domain=None, range=Optional[str])

slots.sample__construct = Slot(uri=LAMBDA.construct, name="sample__construct", curie=LAMBDA.curie('construct'),
                   model_uri=LAMBDA.sample__construct, domain=None, range=Optional[str])

slots.sample__tag = Slot(uri=LAMBDA.tag, name="sample__tag", curie=LAMBDA.curie('tag'),
                   model_uri=LAMBDA.sample__tag, domain=None, range=Optional[str])

slots.sample__mutations = Slot(uri=LAMBDA.mutations, name="sample__mutations", curie=LAMBDA.curie('mutations'),
                   model_uri=LAMBDA.sample__mutations, domain=None, range=Optional[str])

slots.sample__expression_system = Slot(uri=LAMBDA.expression_system, name="sample__expression_system", curie=LAMBDA.curie('expression_system'),
                   model_uri=LAMBDA.sample__expression_system, domain=None, range=Optional[str])

slots.sample__ligand = Slot(uri=LAMBDA.ligand, name="sample__ligand", curie=LAMBDA.curie('ligand'),
                   model_uri=LAMBDA.sample__ligand, domain=None, range=Optional[str])

slots.sample__oligomeric_state = Slot(uri=LAMBDA.oligomeric_state, name="sample__oligomeric_state", curie=LAMBDA.curie('oligomeric_state'),
                   model_uri=LAMBDA.sample__oligomeric_state, domain=None, range=Optional[str])

slots.protein__uniprot_id = Slot(uri=LAMBDA.uniprot_id, name="protein__uniprot_id", curie=LAMBDA.curie('uniprot_id'),
                   model_uri=LAMBDA.protein__uniprot_id, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^uniprot:([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$'))

slots.protein__protein_name = Slot(uri=LAMBDA.protein_name, name="protein__protein_name", curie=LAMBDA.curie('protein_name'),
                   model_uri=LAMBDA.protein__protein_name, domain=None, range=Optional[str])

slots.protein__gene_name = Slot(uri=LAMBDA.gene_name, name="protein__gene_name", curie=LAMBDA.curie('gene_name'),
                   model_uri=LAMBDA.protein__gene_name, domain=None, range=Optional[str])

slots.protein__organism = Slot(uri=LAMBDA.organism, name="protein__organism", curie=LAMBDA.curie('organism'),
                   model_uri=LAMBDA.protein__organism, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.protein__organism_name = Slot(uri=LAMBDA.organism_name, name="protein__organism_name", curie=LAMBDA.curie('organism_name'),
                   model_uri=LAMBDA.protein__organism_name, domain=None, range=Optional[str])

slots.protein__amino_acid_sequence = Slot(uri=LAMBDA.amino_acid_sequence, name="protein__amino_acid_sequence", curie=LAMBDA.curie('amino_acid_sequence'),
                   model_uri=LAMBDA.protein__amino_acid_sequence, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$'))

slots.protein__sequence_length = Slot(uri=LAMBDA.sequence_length, name="protein__sequence_length", curie=LAMBDA.curie('sequence_length'),
                   model_uri=LAMBDA.protein__sequence_length, domain=None, range=Optional[int])

slots.protein__molecular_weight_theoretical = Slot(uri=LAMBDA.molecular_weight_theoretical, name="protein__molecular_weight_theoretical", curie=LAMBDA.curie('molecular_weight_theoretical'),
                   model_uri=LAMBDA.protein__molecular_weight_theoretical, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.protein__ec_numbers = Slot(uri=LAMBDA.ec_numbers, name="protein__ec_numbers", curie=LAMBDA.curie('ec_numbers'),
                   model_uri=LAMBDA.protein__ec_numbers, domain=None, range=Optional[Union[str, list[str]]],
                   pattern=re.compile(r'^([0-9]+|-)\.([0-9]+|-)\.([0-9]+|-)\.([0-9]+|n[0-9]*|-)$'))

slots.protein__function_description = Slot(uri=LAMBDA.function_description, name="protein__function_description", curie=LAMBDA.curie('function_description'),
                   model_uri=LAMBDA.protein__function_description, domain=None, range=Optional[str])

slots.protein__go_terms = Slot(uri=LAMBDA.go_terms, name="protein__go_terms", curie=LAMBDA.curie('go_terms'),
                   model_uri=LAMBDA.protein__go_terms, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.protein__pdb_entries = Slot(uri=LAMBDA.pdb_entries, name="protein__pdb_entries", curie=LAMBDA.curie('pdb_entries'),
                   model_uri=LAMBDA.protein__pdb_entries, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.protein__functional_sites = Slot(uri=LAMBDA.functional_sites, name="protein__functional_sites", curie=LAMBDA.curie('functional_sites'),
                   model_uri=LAMBDA.protein__functional_sites, domain=None, range=Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, FunctionalSite]], list[Union[dict, FunctionalSite]]]])

slots.protein__structural_features = Slot(uri=LAMBDA.structural_features, name="protein__structural_features", curie=LAMBDA.curie('structural_features'),
                   model_uri=LAMBDA.protein__structural_features, domain=None, range=Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, StructuralFeature]], list[Union[dict, StructuralFeature]]]])

slots.protein__protein_interactions = Slot(uri=LAMBDA.protein_interactions, name="protein__protein_interactions", curie=LAMBDA.curie('protein_interactions'),
                   model_uri=LAMBDA.protein__protein_interactions, domain=None, range=Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, ProteinProteinInteraction]], list[Union[dict, ProteinProteinInteraction]]]])

slots.protein__ligand_interactions = Slot(uri=LAMBDA.ligand_interactions, name="protein__ligand_interactions", curie=LAMBDA.curie('ligand_interactions'),
                   model_uri=LAMBDA.protein__ligand_interactions, domain=None, range=Optional[Union[Union[dict, LigandInteraction], list[Union[dict, LigandInteraction]]]])

slots.protein__mutation_effects = Slot(uri=LAMBDA.mutation_effects, name="protein__mutation_effects", curie=LAMBDA.curie('mutation_effects'),
                   model_uri=LAMBDA.protein__mutation_effects, domain=None, range=Optional[Union[dict[Union[str, MutationEffectId], Union[dict, MutationEffect]], list[Union[dict, MutationEffect]]]])

slots.protein__ptm_annotations = Slot(uri=LAMBDA.ptm_annotations, name="protein__ptm_annotations", curie=LAMBDA.curie('ptm_annotations'),
                   model_uri=LAMBDA.protein__ptm_annotations, domain=None, range=Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, PostTranslationalModification]], list[Union[dict, PostTranslationalModification]]]])

slots.protein__biophysical_properties = Slot(uri=LAMBDA.biophysical_properties, name="protein__biophysical_properties", curie=LAMBDA.curie('biophysical_properties'),
                   model_uri=LAMBDA.protein__biophysical_properties, domain=None, range=Optional[Union[Union[dict, BiophysicalProperty], list[Union[dict, BiophysicalProperty]]]])

slots.protein__evolutionary_conservation = Slot(uri=LAMBDA.evolutionary_conservation, name="protein__evolutionary_conservation", curie=LAMBDA.curie('evolutionary_conservation'),
                   model_uri=LAMBDA.protein__evolutionary_conservation, domain=None, range=Optional[Union[dict, EvolutionaryConservation]])

slots.protein__conformational_ensemble = Slot(uri=LAMBDA.conformational_ensemble, name="protein__conformational_ensemble", curie=LAMBDA.curie('conformational_ensemble'),
                   model_uri=LAMBDA.protein__conformational_ensemble, domain=None, range=Optional[Union[dict, ConformationalEnsemble]])

slots.protein__cross_references = Slot(uri=LAMBDA.cross_references, name="protein__cross_references", curie=LAMBDA.curie('cross_references'),
                   model_uri=LAMBDA.protein__cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.proteinConstruct__construct_id = Slot(uri=LAMBDA.construct_id, name="proteinConstruct__construct_id", curie=LAMBDA.curie('construct_id'),
                   model_uri=LAMBDA.proteinConstruct__construct_id, domain=None, range=str)

slots.proteinConstruct__protein_id = Slot(uri=LAMBDA.protein_id, name="proteinConstruct__protein_id", curie=LAMBDA.curie('protein_id'),
                   model_uri=LAMBDA.proteinConstruct__protein_id, domain=None, range=Optional[Union[str, ProteinId]])

slots.proteinConstruct__uniprot_id = Slot(uri=LAMBDA.uniprot_id, name="proteinConstruct__uniprot_id", curie=LAMBDA.curie('uniprot_id'),
                   model_uri=LAMBDA.proteinConstruct__uniprot_id, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.proteinConstruct__gene_name = Slot(uri=LAMBDA.gene_name, name="proteinConstruct__gene_name", curie=LAMBDA.curie('gene_name'),
                   model_uri=LAMBDA.proteinConstruct__gene_name, domain=None, range=Optional[str])

slots.proteinConstruct__ncbi_taxid = Slot(uri=LAMBDA.ncbi_taxid, name="proteinConstruct__ncbi_taxid", curie=LAMBDA.curie('ncbi_taxid'),
                   model_uri=LAMBDA.proteinConstruct__ncbi_taxid, domain=None, range=Optional[str])

slots.proteinConstruct__sequence_length_aa = Slot(uri=LAMBDA.sequence_length_aa, name="proteinConstruct__sequence_length_aa", curie=LAMBDA.curie('sequence_length_aa'),
                   model_uri=LAMBDA.proteinConstruct__sequence_length_aa, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.proteinConstruct__construct_description = Slot(uri=LAMBDA.construct_description, name="proteinConstruct__construct_description", curie=LAMBDA.curie('construct_description'),
                   model_uri=LAMBDA.proteinConstruct__construct_description, domain=None, range=Optional[str])

slots.proteinConstruct__gene_synthesis_provider = Slot(uri=LAMBDA.gene_synthesis_provider, name="proteinConstruct__gene_synthesis_provider", curie=LAMBDA.curie('gene_synthesis_provider'),
                   model_uri=LAMBDA.proteinConstruct__gene_synthesis_provider, domain=None, range=Optional[str])

slots.proteinConstruct__codon_optimization_organism = Slot(uri=LAMBDA.codon_optimization_organism, name="proteinConstruct__codon_optimization_organism", curie=LAMBDA.curie('codon_optimization_organism'),
                   model_uri=LAMBDA.proteinConstruct__codon_optimization_organism, domain=None, range=Optional[str])

slots.proteinConstruct__vector_backbone = Slot(uri=LAMBDA.vector_backbone, name="proteinConstruct__vector_backbone", curie=LAMBDA.curie('vector_backbone'),
                   model_uri=LAMBDA.proteinConstruct__vector_backbone, domain=None, range=Optional[str])

slots.proteinConstruct__vector_name = Slot(uri=LAMBDA.vector_name, name="proteinConstruct__vector_name", curie=LAMBDA.curie('vector_name'),
                   model_uri=LAMBDA.proteinConstruct__vector_name, domain=None, range=Optional[str])

slots.proteinConstruct__promoter = Slot(uri=LAMBDA.promoter, name="proteinConstruct__promoter", curie=LAMBDA.curie('promoter'),
                   model_uri=LAMBDA.proteinConstruct__promoter, domain=None, range=Optional[str])

slots.proteinConstruct__tag_nterm = Slot(uri=LAMBDA.tag_nterm, name="proteinConstruct__tag_nterm", curie=LAMBDA.curie('tag_nterm'),
                   model_uri=LAMBDA.proteinConstruct__tag_nterm, domain=None, range=Optional[str])

slots.proteinConstruct__tag_cterm = Slot(uri=LAMBDA.tag_cterm, name="proteinConstruct__tag_cterm", curie=LAMBDA.curie('tag_cterm'),
                   model_uri=LAMBDA.proteinConstruct__tag_cterm, domain=None, range=Optional[str])

slots.proteinConstruct__cleavage_site = Slot(uri=LAMBDA.cleavage_site, name="proteinConstruct__cleavage_site", curie=LAMBDA.curie('cleavage_site'),
                   model_uri=LAMBDA.proteinConstruct__cleavage_site, domain=None, range=Optional[str])

slots.proteinConstruct__signal_peptide = Slot(uri=LAMBDA.signal_peptide, name="proteinConstruct__signal_peptide", curie=LAMBDA.curie('signal_peptide'),
                   model_uri=LAMBDA.proteinConstruct__signal_peptide, domain=None, range=Optional[str])

slots.proteinConstruct__selectable_marker = Slot(uri=LAMBDA.selectable_marker, name="proteinConstruct__selectable_marker", curie=LAMBDA.curie('selectable_marker'),
                   model_uri=LAMBDA.proteinConstruct__selectable_marker, domain=None, range=Optional[str])

slots.proteinConstruct__cloning_method = Slot(uri=LAMBDA.cloning_method, name="proteinConstruct__cloning_method", curie=LAMBDA.curie('cloning_method'),
                   model_uri=LAMBDA.proteinConstruct__cloning_method, domain=None, range=Optional[str])

slots.proteinConstruct__insert_boundaries = Slot(uri=LAMBDA.insert_boundaries, name="proteinConstruct__insert_boundaries", curie=LAMBDA.curie('insert_boundaries'),
                   model_uri=LAMBDA.proteinConstruct__insert_boundaries, domain=None, range=Optional[str])

slots.proteinConstruct__sequence_file_path = Slot(uri=LAMBDA.sequence_file_path, name="proteinConstruct__sequence_file_path", curie=LAMBDA.curie('sequence_file_path'),
                   model_uri=LAMBDA.proteinConstruct__sequence_file_path, domain=None, range=Optional[str])

slots.proteinConstruct__sequence_verified_by = Slot(uri=LAMBDA.sequence_verified_by, name="proteinConstruct__sequence_verified_by", curie=LAMBDA.curie('sequence_verified_by'),
                   model_uri=LAMBDA.proteinConstruct__sequence_verified_by, domain=None, range=Optional[str])

slots.proteinConstruct__verification_notes = Slot(uri=LAMBDA.verification_notes, name="proteinConstruct__verification_notes", curie=LAMBDA.curie('verification_notes'),
                   model_uri=LAMBDA.proteinConstruct__verification_notes, domain=None, range=Optional[str])

slots.proteinConstruct__amino_acid_sequence = Slot(uri=LAMBDA.amino_acid_sequence, name="proteinConstruct__amino_acid_sequence", curie=LAMBDA.curie('amino_acid_sequence'),
                   model_uri=LAMBDA.proteinConstruct__amino_acid_sequence, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$'))

slots.proteinConstruct__mutations = Slot(uri=LAMBDA.mutations, name="proteinConstruct__mutations", curie=LAMBDA.curie('mutations'),
                   model_uri=LAMBDA.proteinConstruct__mutations, domain=None, range=Optional[str])

slots.nucleicAcid__nucleic_acid_type = Slot(uri=LAMBDA.nucleic_acid_type, name="nucleicAcid__nucleic_acid_type", curie=LAMBDA.curie('nucleic_acid_type'),
                   model_uri=LAMBDA.nucleicAcid__nucleic_acid_type, domain=None, range=Union[str, "NucleicAcidTypeEnum"])

slots.nucleicAcid__nucleic_acid_name = Slot(uri=LAMBDA.nucleic_acid_name, name="nucleicAcid__nucleic_acid_name", curie=LAMBDA.curie('nucleic_acid_name'),
                   model_uri=LAMBDA.nucleicAcid__nucleic_acid_name, domain=None, range=Optional[str])

slots.nucleicAcid__rnacentral_id = Slot(uri=LAMBDA.rnacentral_id, name="nucleicAcid__rnacentral_id", curie=LAMBDA.curie('rnacentral_id'),
                   model_uri=LAMBDA.nucleicAcid__rnacentral_id, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^rnacentral:URS[0-9A-F]{10}(_[0-9]+)?$'))

slots.nucleicAcid__sequence_accession = Slot(uri=LAMBDA.sequence_accession, name="nucleicAcid__sequence_accession", curie=LAMBDA.curie('sequence_accession'),
                   model_uri=LAMBDA.nucleicAcid__sequence_accession, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^(refseq|insdc):[A-Z][A-Z0-9_]*[0-9](\.[0-9]+)?$'))

slots.nucleicAcid__rfam_families = Slot(uri=LAMBDA.rfam_families, name="nucleicAcid__rfam_families", curie=LAMBDA.curie('rfam_families'),
                   model_uri=LAMBDA.nucleicAcid__rfam_families, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]],
                   pattern=re.compile(r'^rfam:RF[0-9]{5}$'))

slots.nucleicAcid__gene_name = Slot(uri=LAMBDA.gene_name, name="nucleicAcid__gene_name", curie=LAMBDA.curie('gene_name'),
                   model_uri=LAMBDA.nucleicAcid__gene_name, domain=None, range=Optional[str])

slots.nucleicAcid__organism = Slot(uri=LAMBDA.organism, name="nucleicAcid__organism", curie=LAMBDA.curie('organism'),
                   model_uri=LAMBDA.nucleicAcid__organism, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.nucleicAcid__organism_name = Slot(uri=LAMBDA.organism_name, name="nucleicAcid__organism_name", curie=LAMBDA.curie('organism_name'),
                   model_uri=LAMBDA.nucleicAcid__organism_name, domain=None, range=Optional[str])

slots.nucleicAcid__nucleotide_sequence = Slot(uri=LAMBDA.nucleotide_sequence, name="nucleicAcid__nucleotide_sequence", curie=LAMBDA.curie('nucleotide_sequence'),
                   model_uri=LAMBDA.nucleicAcid__nucleotide_sequence, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[ACGTURYKMSWBDHVNI]+$'))

slots.nucleicAcid__sequence_length = Slot(uri=LAMBDA.sequence_length, name="nucleicAcid__sequence_length", curie=LAMBDA.curie('sequence_length'),
                   model_uri=LAMBDA.nucleicAcid__sequence_length, domain=None, range=Optional[int])

slots.nucleicAcid__molecular_weight_theoretical = Slot(uri=LAMBDA.molecular_weight_theoretical, name="nucleicAcid__molecular_weight_theoretical", curie=LAMBDA.curie('molecular_weight_theoretical'),
                   model_uri=LAMBDA.nucleicAcid__molecular_weight_theoretical, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.nucleicAcid__function_description = Slot(uri=LAMBDA.function_description, name="nucleicAcid__function_description", curie=LAMBDA.curie('function_description'),
                   model_uri=LAMBDA.nucleicAcid__function_description, domain=None, range=Optional[str])

slots.nucleicAcid__go_terms = Slot(uri=LAMBDA.go_terms, name="nucleicAcid__go_terms", curie=LAMBDA.curie('go_terms'),
                   model_uri=LAMBDA.nucleicAcid__go_terms, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.nucleicAcid__pdb_entries = Slot(uri=LAMBDA.pdb_entries, name="nucleicAcid__pdb_entries", curie=LAMBDA.curie('pdb_entries'),
                   model_uri=LAMBDA.nucleicAcid__pdb_entries, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.nucleicAcid__cross_references = Slot(uri=LAMBDA.cross_references, name="nucleicAcid__cross_references", curie=LAMBDA.curie('cross_references'),
                   model_uri=LAMBDA.nucleicAcid__cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.smallMolecule__small_molecule_name = Slot(uri=LAMBDA.small_molecule_name, name="smallMolecule__small_molecule_name", curie=LAMBDA.curie('small_molecule_name'),
                   model_uri=LAMBDA.smallMolecule__small_molecule_name, domain=None, range=Optional[str])

slots.smallMolecule__chebi_id = Slot(uri=LAMBDA.chebi_id, name="smallMolecule__chebi_id", curie=LAMBDA.curie('chebi_id'),
                   model_uri=LAMBDA.smallMolecule__chebi_id, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^CHEBI:[0-9]+$'))

slots.smallMolecule__pdb_ligand_id = Slot(uri=LAMBDA.pdb_ligand_id, name="smallMolecule__pdb_ligand_id", curie=LAMBDA.curie('pdb_ligand_id'),
                   model_uri=LAMBDA.smallMolecule__pdb_ligand_id, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^pdb\.ligand:[A-Z0-9]{1,5}$'))

slots.smallMolecule__chemical_class = Slot(uri=LAMBDA.chemical_class, name="smallMolecule__chemical_class", curie=LAMBDA.curie('chemical_class'),
                   model_uri=LAMBDA.smallMolecule__chemical_class, domain=None, range=Optional[Union[str, "ChemicalClassEnum"]])

slots.smallMolecule__molecular_formula = Slot(uri=LAMBDA.molecular_formula, name="smallMolecule__molecular_formula", curie=LAMBDA.curie('molecular_formula'),
                   model_uri=LAMBDA.smallMolecule__molecular_formula, domain=None, range=Optional[str])

slots.smallMolecule__smiles = Slot(uri=LAMBDA.smiles, name="smallMolecule__smiles", curie=LAMBDA.curie('smiles'),
                   model_uri=LAMBDA.smallMolecule__smiles, domain=None, range=Optional[Union[str, SmilesString]])

slots.smallMolecule__inchi = Slot(uri=LAMBDA.inchi, name="smallMolecule__inchi", curie=LAMBDA.curie('inchi'),
                   model_uri=LAMBDA.smallMolecule__inchi, domain=None, range=Optional[str],
                   pattern=re.compile(r'^InChI=1S?/'))

slots.smallMolecule__inchikey = Slot(uri=LAMBDA.inchikey, name="smallMolecule__inchikey", curie=LAMBDA.curie('inchikey'),
                   model_uri=LAMBDA.smallMolecule__inchikey, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[A-Z]{14}-[A-Z]{10}-[A-Z]$'))

slots.smallMolecule__molecular_weight_theoretical = Slot(uri=LAMBDA.molecular_weight_theoretical, name="smallMolecule__molecular_weight_theoretical", curie=LAMBDA.curie('molecular_weight_theoretical'),
                   model_uri=LAMBDA.smallMolecule__molecular_weight_theoretical, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.smallMolecule__cross_references = Slot(uri=LAMBDA.cross_references, name="smallMolecule__cross_references", curie=LAMBDA.curie('cross_references'),
                   model_uri=LAMBDA.smallMolecule__cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.sampleComponent__sample_id = Slot(uri=LAMBDA.sample_id, name="sampleComponent__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.sampleComponent__sample_id, domain=None, range=Union[str, SampleId])

slots.sampleComponent__component_type = Slot(uri=LAMBDA.component_type, name="sampleComponent__component_type", curie=LAMBDA.curie('component_type'),
                   model_uri=LAMBDA.sampleComponent__component_type, domain=None, range=Union[str, "SampleComponentTypeEnum"])

slots.sampleComponent__protein_id = Slot(uri=LAMBDA.protein_id, name="sampleComponent__protein_id", curie=LAMBDA.curie('protein_id'),
                   model_uri=LAMBDA.sampleComponent__protein_id, domain=None, range=Optional[Union[str, ProteinId]])

slots.sampleComponent__nucleic_acid_id = Slot(uri=LAMBDA.nucleic_acid_id, name="sampleComponent__nucleic_acid_id", curie=LAMBDA.curie('nucleic_acid_id'),
                   model_uri=LAMBDA.sampleComponent__nucleic_acid_id, domain=None, range=Optional[Union[str, NucleicAcidId]])

slots.sampleComponent__small_molecule_id = Slot(uri=LAMBDA.small_molecule_id, name="sampleComponent__small_molecule_id", curie=LAMBDA.curie('small_molecule_id'),
                   model_uri=LAMBDA.sampleComponent__small_molecule_id, domain=None, range=Optional[Union[str, SmallMoleculeId]])

slots.sampleComponent__ontology_term = Slot(uri=LAMBDA.ontology_term, name="sampleComponent__ontology_term", curie=LAMBDA.curie('ontology_term'),
                   model_uri=LAMBDA.sampleComponent__ontology_term, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.sampleComponent__role = Slot(uri=LAMBDA.role, name="sampleComponent__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.sampleComponent__role, domain=None, range=Optional[Union[str, "SampleComponentRoleEnum"]])

slots.sampleComponent__copy_number = Slot(uri=LAMBDA.copy_number, name="sampleComponent__copy_number", curie=LAMBDA.curie('copy_number'),
                   model_uri=LAMBDA.sampleComponent__copy_number, domain=None, range=Optional[int])

slots.sampleComponent__concentration = Slot(uri=LAMBDA.concentration, name="sampleComponent__concentration", curie=LAMBDA.curie('concentration'),
                   model_uri=LAMBDA.sampleComponent__concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__preparation_type = Slot(uri=LAMBDA.preparation_type, name="samplePreparation__preparation_type", curie=LAMBDA.curie('preparation_type'),
                   model_uri=LAMBDA.samplePreparation__preparation_type, domain=None, range=Union[str, "PreparationTypeEnum"])

slots.samplePreparation__sample_id = Slot(uri=LAMBDA.sample_id, name="samplePreparation__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.samplePreparation__sample_id, domain=None, range=str)

slots.samplePreparation__preparation_date = Slot(uri=LAMBDA.preparation_date, name="samplePreparation__preparation_date", curie=LAMBDA.curie('preparation_date'),
                   model_uri=LAMBDA.samplePreparation__preparation_date, domain=None, range=Optional[str])

slots.samplePreparation__operator_id = Slot(uri=LAMBDA.operator_id, name="samplePreparation__operator_id", curie=LAMBDA.curie('operator_id'),
                   model_uri=LAMBDA.samplePreparation__operator_id, domain=None, range=Optional[str])

slots.samplePreparation__protocol_description = Slot(uri=LAMBDA.protocol_description, name="samplePreparation__protocol_description", curie=LAMBDA.curie('protocol_description'),
                   model_uri=LAMBDA.samplePreparation__protocol_description, domain=None, range=Optional[str])

slots.samplePreparation__protocol_references = Slot(uri=LAMBDA.protocol_references, name="samplePreparation__protocol_references", curie=LAMBDA.curie('protocol_references'),
                   model_uri=LAMBDA.samplePreparation__protocol_references, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.samplePreparation__expression_system = Slot(uri=LAMBDA.expression_system, name="samplePreparation__expression_system", curie=LAMBDA.curie('expression_system'),
                   model_uri=LAMBDA.samplePreparation__expression_system, domain=None, range=Optional[Union[str, "ExpressionSystemEnum"]])

slots.samplePreparation__host_strain_or_cell_line = Slot(uri=LAMBDA.host_strain_or_cell_line, name="samplePreparation__host_strain_or_cell_line", curie=LAMBDA.curie('host_strain_or_cell_line'),
                   model_uri=LAMBDA.samplePreparation__host_strain_or_cell_line, domain=None, range=Optional[str])

slots.samplePreparation__culture_volume_l = Slot(uri=LAMBDA.culture_volume_l, name="samplePreparation__culture_volume_l", curie=LAMBDA.curie('culture_volume_l'),
                   model_uri=LAMBDA.samplePreparation__culture_volume_l, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__medium = Slot(uri=LAMBDA.medium, name="samplePreparation__medium", curie=LAMBDA.curie('medium'),
                   model_uri=LAMBDA.samplePreparation__medium, domain=None, range=Optional[str])

slots.samplePreparation__antibiotic_selection = Slot(uri=LAMBDA.antibiotic_selection, name="samplePreparation__antibiotic_selection", curie=LAMBDA.curie('antibiotic_selection'),
                   model_uri=LAMBDA.samplePreparation__antibiotic_selection, domain=None, range=Optional[str])

slots.samplePreparation__growth_temperature_c = Slot(uri=LAMBDA.growth_temperature_c, name="samplePreparation__growth_temperature_c", curie=LAMBDA.curie('growth_temperature_c'),
                   model_uri=LAMBDA.samplePreparation__growth_temperature_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__induction_agent = Slot(uri=LAMBDA.induction_agent, name="samplePreparation__induction_agent", curie=LAMBDA.curie('induction_agent'),
                   model_uri=LAMBDA.samplePreparation__induction_agent, domain=None, range=Optional[str])

slots.samplePreparation__inducer_concentration = Slot(uri=LAMBDA.inducer_concentration, name="samplePreparation__inducer_concentration", curie=LAMBDA.curie('inducer_concentration'),
                   model_uri=LAMBDA.samplePreparation__inducer_concentration, domain=None, range=Optional[str])

slots.samplePreparation__induction_temperature_c = Slot(uri=LAMBDA.induction_temperature_c, name="samplePreparation__induction_temperature_c", curie=LAMBDA.curie('induction_temperature_c'),
                   model_uri=LAMBDA.samplePreparation__induction_temperature_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__induction_time_h = Slot(uri=LAMBDA.induction_time_h, name="samplePreparation__induction_time_h", curie=LAMBDA.curie('induction_time_h'),
                   model_uri=LAMBDA.samplePreparation__induction_time_h, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__od600_at_induction = Slot(uri=LAMBDA.od600_at_induction, name="samplePreparation__od600_at_induction", curie=LAMBDA.curie('od600_at_induction'),
                   model_uri=LAMBDA.samplePreparation__od600_at_induction, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__harvest_timepoint = Slot(uri=LAMBDA.harvest_timepoint, name="samplePreparation__harvest_timepoint", curie=LAMBDA.curie('harvest_timepoint'),
                   model_uri=LAMBDA.samplePreparation__harvest_timepoint, domain=None, range=Optional[str])

slots.samplePreparation__lysis_method = Slot(uri=LAMBDA.lysis_method, name="samplePreparation__lysis_method", curie=LAMBDA.curie('lysis_method'),
                   model_uri=LAMBDA.samplePreparation__lysis_method, domain=None, range=Optional[str])

slots.samplePreparation__protease_inhibitors = Slot(uri=LAMBDA.protease_inhibitors, name="samplePreparation__protease_inhibitors", curie=LAMBDA.curie('protease_inhibitors'),
                   model_uri=LAMBDA.samplePreparation__protease_inhibitors, domain=None, range=Optional[str])

slots.samplePreparation__purification_steps = Slot(uri=LAMBDA.purification_steps, name="samplePreparation__purification_steps", curie=LAMBDA.curie('purification_steps'),
                   model_uri=LAMBDA.samplePreparation__purification_steps, domain=None, range=Optional[Union[Union[str, "PurificationStepEnum"], list[Union[str, "PurificationStepEnum"]]]])

slots.samplePreparation__affinity_type = Slot(uri=LAMBDA.affinity_type, name="samplePreparation__affinity_type", curie=LAMBDA.curie('affinity_type'),
                   model_uri=LAMBDA.samplePreparation__affinity_type, domain=None, range=Optional[str])

slots.samplePreparation__affinity_column = Slot(uri=LAMBDA.affinity_column, name="samplePreparation__affinity_column", curie=LAMBDA.curie('affinity_column'),
                   model_uri=LAMBDA.samplePreparation__affinity_column, domain=None, range=Optional[str])

slots.samplePreparation__lysis_buffer = Slot(uri=LAMBDA.lysis_buffer, name="samplePreparation__lysis_buffer", curie=LAMBDA.curie('lysis_buffer'),
                   model_uri=LAMBDA.samplePreparation__lysis_buffer, domain=None, range=Optional[str])

slots.samplePreparation__wash_buffer = Slot(uri=LAMBDA.wash_buffer, name="samplePreparation__wash_buffer", curie=LAMBDA.curie('wash_buffer'),
                   model_uri=LAMBDA.samplePreparation__wash_buffer, domain=None, range=Optional[str])

slots.samplePreparation__elution_buffer = Slot(uri=LAMBDA.elution_buffer, name="samplePreparation__elution_buffer", curie=LAMBDA.curie('elution_buffer'),
                   model_uri=LAMBDA.samplePreparation__elution_buffer, domain=None, range=Optional[str])

slots.samplePreparation__tag_removal = Slot(uri=LAMBDA.tag_removal, name="samplePreparation__tag_removal", curie=LAMBDA.curie('tag_removal'),
                   model_uri=LAMBDA.samplePreparation__tag_removal, domain=None, range=Optional[Union[bool, Bool]])

slots.samplePreparation__protease = Slot(uri=LAMBDA.protease, name="samplePreparation__protease", curie=LAMBDA.curie('protease'),
                   model_uri=LAMBDA.samplePreparation__protease, domain=None, range=Optional[str])

slots.samplePreparation__protease_ratio = Slot(uri=LAMBDA.protease_ratio, name="samplePreparation__protease_ratio", curie=LAMBDA.curie('protease_ratio'),
                   model_uri=LAMBDA.samplePreparation__protease_ratio, domain=None, range=Optional[str])

slots.samplePreparation__cleavage_time_h = Slot(uri=LAMBDA.cleavage_time_h, name="samplePreparation__cleavage_time_h", curie=LAMBDA.curie('cleavage_time_h'),
                   model_uri=LAMBDA.samplePreparation__cleavage_time_h, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__cleavage_temperature_c = Slot(uri=LAMBDA.cleavage_temperature_c, name="samplePreparation__cleavage_temperature_c", curie=LAMBDA.curie('cleavage_temperature_c'),
                   model_uri=LAMBDA.samplePreparation__cleavage_temperature_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__second_affinity_reverse = Slot(uri=LAMBDA.second_affinity_reverse, name="samplePreparation__second_affinity_reverse", curie=LAMBDA.curie('second_affinity_reverse'),
                   model_uri=LAMBDA.samplePreparation__second_affinity_reverse, domain=None, range=Optional[str])

slots.samplePreparation__iex_column = Slot(uri=LAMBDA.iex_column, name="samplePreparation__iex_column", curie=LAMBDA.curie('iex_column'),
                   model_uri=LAMBDA.samplePreparation__iex_column, domain=None, range=Optional[str])

slots.samplePreparation__hic_column = Slot(uri=LAMBDA.hic_column, name="samplePreparation__hic_column", curie=LAMBDA.curie('hic_column'),
                   model_uri=LAMBDA.samplePreparation__hic_column, domain=None, range=Optional[str])

slots.samplePreparation__sec_column = Slot(uri=LAMBDA.sec_column, name="samplePreparation__sec_column", curie=LAMBDA.curie('sec_column'),
                   model_uri=LAMBDA.samplePreparation__sec_column, domain=None, range=Optional[str])

slots.samplePreparation__sec_buffer = Slot(uri=LAMBDA.sec_buffer, name="samplePreparation__sec_buffer", curie=LAMBDA.curie('sec_buffer'),
                   model_uri=LAMBDA.samplePreparation__sec_buffer, domain=None, range=Optional[str])

slots.samplePreparation__concentration_method = Slot(uri=LAMBDA.concentration_method, name="samplePreparation__concentration_method", curie=LAMBDA.curie('concentration_method'),
                   model_uri=LAMBDA.samplePreparation__concentration_method, domain=None, range=Optional[str])

slots.samplePreparation__final_buffer = Slot(uri=LAMBDA.final_buffer, name="samplePreparation__final_buffer", curie=LAMBDA.curie('final_buffer'),
                   model_uri=LAMBDA.samplePreparation__final_buffer, domain=None, range=Optional[str])

slots.samplePreparation__final_concentration_mg_per_ml = Slot(uri=LAMBDA.final_concentration_mg_per_ml, name="samplePreparation__final_concentration_mg_per_ml", curie=LAMBDA.curie('final_concentration_mg_per_ml'),
                   model_uri=LAMBDA.samplePreparation__final_concentration_mg_per_ml, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__yield_mg = Slot(uri=LAMBDA.yield_mg, name="samplePreparation__yield_mg", curie=LAMBDA.curie('yield_mg'),
                   model_uri=LAMBDA.samplePreparation__yield_mg, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__purity_by_sds_page_percent = Slot(uri=LAMBDA.purity_by_sds_page_percent, name="samplePreparation__purity_by_sds_page_percent", curie=LAMBDA.curie('purity_by_sds_page_percent'),
                   model_uri=LAMBDA.samplePreparation__purity_by_sds_page_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.samplePreparation__aggregation_assessment = Slot(uri=LAMBDA.aggregation_assessment, name="samplePreparation__aggregation_assessment", curie=LAMBDA.curie('aggregation_assessment'),
                   model_uri=LAMBDA.samplePreparation__aggregation_assessment, domain=None, range=Optional[str])

slots.samplePreparation__aliquoting = Slot(uri=LAMBDA.aliquoting, name="samplePreparation__aliquoting", curie=LAMBDA.curie('aliquoting'),
                   model_uri=LAMBDA.samplePreparation__aliquoting, domain=None, range=Optional[str])

slots.samplePreparation__cryoem_preparation = Slot(uri=LAMBDA.cryoem_preparation, name="samplePreparation__cryoem_preparation", curie=LAMBDA.curie('cryoem_preparation'),
                   model_uri=LAMBDA.samplePreparation__cryoem_preparation, domain=None, range=Optional[Union[dict, CryoEMPreparation]])

slots.samplePreparation__xray_preparation = Slot(uri=LAMBDA.xray_preparation, name="samplePreparation__xray_preparation", curie=LAMBDA.curie('xray_preparation'),
                   model_uri=LAMBDA.samplePreparation__xray_preparation, domain=None, range=Optional[Union[dict, XRayPreparation]])

slots.samplePreparation__saxs_preparation = Slot(uri=LAMBDA.saxs_preparation, name="samplePreparation__saxs_preparation", curie=LAMBDA.curie('saxs_preparation'),
                   model_uri=LAMBDA.samplePreparation__saxs_preparation, domain=None, range=Optional[Union[dict, SAXSPreparation]])

slots.instrument__instrument_code = Slot(uri=LAMBDA.instrument_code, name="instrument__instrument_code", curie=LAMBDA.curie('instrument_code'),
                   model_uri=LAMBDA.instrument__instrument_code, domain=None, range=str)

slots.instrument__instrument_registry_id = Slot(uri=LAMBDA.instrument_registry_id, name="instrument__instrument_registry_id", curie=LAMBDA.curie('instrument_registry_id'),
                   model_uri=LAMBDA.instrument__instrument_registry_id, domain=None, range=Optional[str])

slots.instrument__instrument_category = Slot(uri=LAMBDA.instrument_category, name="instrument__instrument_category", curie=LAMBDA.curie('instrument_category'),
                   model_uri=LAMBDA.instrument__instrument_category, domain=None, range=Optional[Union[str, "InstrumentCategoryEnum"]])

slots.instrument__facility_name = Slot(uri=LAMBDA.facility_name, name="instrument__facility_name", curie=LAMBDA.curie('facility_name'),
                   model_uri=LAMBDA.instrument__facility_name, domain=None, range=Optional[Union[str, "FacilityEnum"]])

slots.instrument__facility_ror = Slot(uri=LAMBDA.facility_ror, name="instrument__facility_ror", curie=LAMBDA.curie('facility_ror'),
                   model_uri=LAMBDA.instrument__facility_ror, domain=None, range=Optional[Union[str, URIorCURIE]],
                   pattern=re.compile(r'^https://ror\.org/\w+$'))

slots.instrument__facility_organization_id = Slot(uri=LAMBDA.facility_organization_id, name="instrument__facility_organization_id", curie=LAMBDA.curie('facility_organization_id'),
                   model_uri=LAMBDA.instrument__facility_organization_id, domain=None, range=Optional[Union[str, OrganizationId]])

slots.instrument__beamline_id = Slot(uri=LAMBDA.beamline_id, name="instrument__beamline_id", curie=LAMBDA.curie('beamline_id'),
                   model_uri=LAMBDA.instrument__beamline_id, domain=None, range=Optional[str])

slots.instrument__manufacturer = Slot(uri=LAMBDA.manufacturer, name="instrument__manufacturer", curie=LAMBDA.curie('manufacturer'),
                   model_uri=LAMBDA.instrument__manufacturer, domain=None, range=Optional[str])

slots.instrument__model = Slot(uri=LAMBDA.model, name="instrument__model", curie=LAMBDA.curie('model'),
                   model_uri=LAMBDA.instrument__model, domain=None, range=Optional[str])

slots.instrument__installation_date = Slot(uri=LAMBDA.installation_date, name="instrument__installation_date", curie=LAMBDA.curie('installation_date'),
                   model_uri=LAMBDA.instrument__installation_date, domain=None, range=Optional[str])

slots.instrument__current_status = Slot(uri=LAMBDA.current_status, name="instrument__current_status", curie=LAMBDA.curie('current_status'),
                   model_uri=LAMBDA.instrument__current_status, domain=None, range=Optional[Union[str, "InstrumentStatusEnum"]])

slots.cryoEMInstrument__accelerating_voltage = Slot(uri=LAMBDA.accelerating_voltage, name="cryoEMInstrument__accelerating_voltage", curie=LAMBDA.curie('accelerating_voltage'),
                   model_uri=LAMBDA.cryoEMInstrument__accelerating_voltage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__cs_corrector = Slot(uri=LAMBDA.cs_corrector, name="cryoEMInstrument__cs_corrector", curie=LAMBDA.curie('cs_corrector'),
                   model_uri=LAMBDA.cryoEMInstrument__cs_corrector, domain=None, range=Optional[Union[bool, Bool]])

slots.cryoEMInstrument__phase_plate = Slot(uri=LAMBDA.phase_plate, name="cryoEMInstrument__phase_plate", curie=LAMBDA.curie('phase_plate'),
                   model_uri=LAMBDA.cryoEMInstrument__phase_plate, domain=None, range=Optional[Union[bool, Bool]])

slots.cryoEMInstrument__detector_technology = Slot(uri=LAMBDA.detector_technology, name="cryoEMInstrument__detector_technology", curie=LAMBDA.curie('detector_technology'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_technology, domain=None, range=Optional[Union[str, "DetectorTechnologyEnum"]])

slots.cryoEMInstrument__detector_manufacturer = Slot(uri=LAMBDA.detector_manufacturer, name="cryoEMInstrument__detector_manufacturer", curie=LAMBDA.curie('detector_manufacturer'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_manufacturer, domain=None, range=Optional[str])

slots.cryoEMInstrument__detector_model = Slot(uri=LAMBDA.detector_model, name="cryoEMInstrument__detector_model", curie=LAMBDA.curie('detector_model'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_model, domain=None, range=Optional[str])

slots.cryoEMInstrument__detector_mode = Slot(uri=LAMBDA.detector_mode, name="cryoEMInstrument__detector_mode", curie=LAMBDA.curie('detector_mode'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_mode, domain=None, range=Optional[Union[str, "DetectorModeEnum"]])

slots.cryoEMInstrument__detector_position = Slot(uri=LAMBDA.detector_position, name="cryoEMInstrument__detector_position", curie=LAMBDA.curie('detector_position'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_position, domain=None, range=Optional[str])

slots.cryoEMInstrument__detector_dimensions = Slot(uri=LAMBDA.detector_dimensions, name="cryoEMInstrument__detector_dimensions", curie=LAMBDA.curie('detector_dimensions'),
                   model_uri=LAMBDA.cryoEMInstrument__detector_dimensions, domain=None, range=Optional[str])

slots.cryoEMInstrument__pixel_size_physical_um = Slot(uri=LAMBDA.pixel_size_physical_um, name="cryoEMInstrument__pixel_size_physical_um", curie=LAMBDA.curie('pixel_size_physical_um'),
                   model_uri=LAMBDA.cryoEMInstrument__pixel_size_physical_um, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__autoloader_capacity = Slot(uri=LAMBDA.autoloader_capacity, name="cryoEMInstrument__autoloader_capacity", curie=LAMBDA.curie('autoloader_capacity'),
                   model_uri=LAMBDA.cryoEMInstrument__autoloader_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__cs = Slot(uri=LAMBDA.cs, name="cryoEMInstrument__cs", curie=LAMBDA.curie('cs'),
                   model_uri=LAMBDA.cryoEMInstrument__cs, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__c2_aperture = Slot(uri=LAMBDA.c2_aperture, name="cryoEMInstrument__c2_aperture", curie=LAMBDA.curie('c2_aperture'),
                   model_uri=LAMBDA.cryoEMInstrument__c2_aperture, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__objective_aperture = Slot(uri=LAMBDA.objective_aperture, name="cryoEMInstrument__objective_aperture", curie=LAMBDA.curie('objective_aperture'),
                   model_uri=LAMBDA.cryoEMInstrument__objective_aperture, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__phase_plate_type = Slot(uri=LAMBDA.phase_plate_type, name="cryoEMInstrument__phase_plate_type", curie=LAMBDA.curie('phase_plate_type'),
                   model_uri=LAMBDA.cryoEMInstrument__phase_plate_type, domain=None, range=Optional[str])

slots.cryoEMInstrument__energy_filter_present = Slot(uri=LAMBDA.energy_filter_present, name="cryoEMInstrument__energy_filter_present", curie=LAMBDA.curie('energy_filter_present'),
                   model_uri=LAMBDA.cryoEMInstrument__energy_filter_present, domain=None, range=Optional[Union[bool, Bool]])

slots.cryoEMInstrument__energy_filter_make = Slot(uri=LAMBDA.energy_filter_make, name="cryoEMInstrument__energy_filter_make", curie=LAMBDA.curie('energy_filter_make'),
                   model_uri=LAMBDA.cryoEMInstrument__energy_filter_make, domain=None, range=Optional[str])

slots.cryoEMInstrument__energy_filter_model = Slot(uri=LAMBDA.energy_filter_model, name="cryoEMInstrument__energy_filter_model", curie=LAMBDA.curie('energy_filter_model'),
                   model_uri=LAMBDA.cryoEMInstrument__energy_filter_model, domain=None, range=Optional[str])

slots.cryoEMInstrument__energy_filter_slit_width = Slot(uri=LAMBDA.energy_filter_slit_width, name="cryoEMInstrument__energy_filter_slit_width", curie=LAMBDA.curie('energy_filter_slit_width'),
                   model_uri=LAMBDA.cryoEMInstrument__energy_filter_slit_width, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__pixel_size_physical = Slot(uri=LAMBDA.pixel_size_physical, name="cryoEMInstrument__pixel_size_physical", curie=LAMBDA.curie('pixel_size_physical'),
                   model_uri=LAMBDA.cryoEMInstrument__pixel_size_physical, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__microscope_software = Slot(uri=LAMBDA.microscope_software, name="cryoEMInstrument__microscope_software", curie=LAMBDA.curie('microscope_software'),
                   model_uri=LAMBDA.cryoEMInstrument__microscope_software, domain=None, range=Optional[str])

slots.cryoEMInstrument__microscope_software_version = Slot(uri=LAMBDA.microscope_software_version, name="cryoEMInstrument__microscope_software_version", curie=LAMBDA.curie('microscope_software_version'),
                   model_uri=LAMBDA.cryoEMInstrument__microscope_software_version, domain=None, range=Optional[str])

slots.cryoEMInstrument__spotsize = Slot(uri=LAMBDA.spotsize, name="cryoEMInstrument__spotsize", curie=LAMBDA.curie('spotsize'),
                   model_uri=LAMBDA.cryoEMInstrument__spotsize, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__gunlens = Slot(uri=LAMBDA.gunlens, name="cryoEMInstrument__gunlens", curie=LAMBDA.curie('gunlens'),
                   model_uri=LAMBDA.cryoEMInstrument__gunlens, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__imaging_mode = Slot(uri=LAMBDA.imaging_mode, name="cryoEMInstrument__imaging_mode", curie=LAMBDA.curie('imaging_mode'),
                   model_uri=LAMBDA.cryoEMInstrument__imaging_mode, domain=None, range=Optional[Union[str, "ImagingModeEnum"]])

slots.cryoEMInstrument__tem_beam_diameter = Slot(uri=LAMBDA.tem_beam_diameter, name="cryoEMInstrument__tem_beam_diameter", curie=LAMBDA.curie('tem_beam_diameter'),
                   model_uri=LAMBDA.cryoEMInstrument__tem_beam_diameter, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMInstrument__electron_source = Slot(uri=LAMBDA.electron_source, name="cryoEMInstrument__electron_source", curie=LAMBDA.curie('electron_source'),
                   model_uri=LAMBDA.cryoEMInstrument__electron_source, domain=None, range=Optional[str])

slots.cryoEMInstrument__illumination_mode = Slot(uri=LAMBDA.illumination_mode, name="cryoEMInstrument__illumination_mode", curie=LAMBDA.curie('illumination_mode'),
                   model_uri=LAMBDA.cryoEMInstrument__illumination_mode, domain=None, range=Optional[str])

slots.cryoEMInstrument__specimen_holder_model = Slot(uri=LAMBDA.specimen_holder_model, name="cryoEMInstrument__specimen_holder_model", curie=LAMBDA.curie('specimen_holder_model'),
                   model_uri=LAMBDA.cryoEMInstrument__specimen_holder_model, domain=None, range=Optional[str])

slots.xRayInstrument__source_type = Slot(uri=LAMBDA.source_type, name="xRayInstrument__source_type", curie=LAMBDA.curie('source_type'),
                   model_uri=LAMBDA.xRayInstrument__source_type, domain=None, range=Optional[Union[str, "XRaySourceTypeEnum"]])

slots.xRayInstrument__detector_technology = Slot(uri=LAMBDA.detector_technology, name="xRayInstrument__detector_technology", curie=LAMBDA.curie('detector_technology'),
                   model_uri=LAMBDA.xRayInstrument__detector_technology, domain=None, range=Optional[Union[str, "DetectorTechnologyEnum"]])

slots.xRayInstrument__detector_manufacturer = Slot(uri=LAMBDA.detector_manufacturer, name="xRayInstrument__detector_manufacturer", curie=LAMBDA.curie('detector_manufacturer'),
                   model_uri=LAMBDA.xRayInstrument__detector_manufacturer, domain=None, range=Optional[str])

slots.xRayInstrument__detector_model = Slot(uri=LAMBDA.detector_model, name="xRayInstrument__detector_model", curie=LAMBDA.curie('detector_model'),
                   model_uri=LAMBDA.xRayInstrument__detector_model, domain=None, range=Optional[str])

slots.xRayInstrument__energy_min = Slot(uri=LAMBDA.energy_min, name="xRayInstrument__energy_min", curie=LAMBDA.curie('energy_min'),
                   model_uri=LAMBDA.xRayInstrument__energy_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayInstrument__energy_max = Slot(uri=LAMBDA.energy_max, name="xRayInstrument__energy_max", curie=LAMBDA.curie('energy_max'),
                   model_uri=LAMBDA.xRayInstrument__energy_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayInstrument__beam_size_min = Slot(uri=LAMBDA.beam_size_min, name="xRayInstrument__beam_size_min", curie=LAMBDA.curie('beam_size_min'),
                   model_uri=LAMBDA.xRayInstrument__beam_size_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayInstrument__beam_size_max = Slot(uri=LAMBDA.beam_size_max, name="xRayInstrument__beam_size_max", curie=LAMBDA.curie('beam_size_max'),
                   model_uri=LAMBDA.xRayInstrument__beam_size_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayInstrument__flux_density = Slot(uri=LAMBDA.flux_density, name="xRayInstrument__flux_density", curie=LAMBDA.curie('flux_density'),
                   model_uri=LAMBDA.xRayInstrument__flux_density, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayInstrument__monochromator_type = Slot(uri=LAMBDA.monochromator_type, name="xRayInstrument__monochromator_type", curie=LAMBDA.curie('monochromator_type'),
                   model_uri=LAMBDA.xRayInstrument__monochromator_type, domain=None, range=Optional[str])

slots.xRayInstrument__goniometer_type = Slot(uri=LAMBDA.goniometer_type, name="xRayInstrument__goniometer_type", curie=LAMBDA.curie('goniometer_type'),
                   model_uri=LAMBDA.xRayInstrument__goniometer_type, domain=None, range=Optional[str])

slots.xRayInstrument__crystal_cooling_capability = Slot(uri=LAMBDA.crystal_cooling_capability, name="xRayInstrument__crystal_cooling_capability", curie=LAMBDA.curie('crystal_cooling_capability'),
                   model_uri=LAMBDA.xRayInstrument__crystal_cooling_capability, domain=None, range=Optional[Union[bool, Bool]])

slots.sANSDetector__detector_name = Slot(uri=LAMBDA.detector_name, name="sANSDetector__detector_name", curie=LAMBDA.curie('detector_name'),
                   model_uri=LAMBDA.sANSDetector__detector_name, domain=None, range=Optional[str])

slots.sANSDetector__detector_type = Slot(uri=LAMBDA.detector_type, name="sANSDetector__detector_type", curie=LAMBDA.curie('detector_type'),
                   model_uri=LAMBDA.sANSDetector__detector_type, domain=None, range=Optional[str])

slots.sANSDetector__detector_description = Slot(uri=LAMBDA.detector_description, name="sANSDetector__detector_description", curie=LAMBDA.curie('detector_description'),
                   model_uri=LAMBDA.sANSDetector__detector_description, domain=None, range=Optional[str])

slots.sANSDetector__pixel_size_x = Slot(uri=LAMBDA.pixel_size_x, name="sANSDetector__pixel_size_x", curie=LAMBDA.curie('pixel_size_x'),
                   model_uri=LAMBDA.sANSDetector__pixel_size_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSDetector__pixel_size_y = Slot(uri=LAMBDA.pixel_size_y, name="sANSDetector__pixel_size_y", curie=LAMBDA.curie('pixel_size_y'),
                   model_uri=LAMBDA.sANSDetector__pixel_size_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSDetector__sample_detector_distance = Slot(uri=LAMBDA.sample_detector_distance, name="sANSDetector__sample_detector_distance", curie=LAMBDA.curie('sample_detector_distance'),
                   model_uri=LAMBDA.sANSDetector__sample_detector_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSDetector__rotation_angle = Slot(uri=LAMBDA.rotation_angle, name="sANSDetector__rotation_angle", curie=LAMBDA.curie('rotation_angle'),
                   model_uri=LAMBDA.sANSDetector__rotation_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSDetector__beam_trap_type = Slot(uri=LAMBDA.beam_trap_type, name="sANSDetector__beam_trap_type", curie=LAMBDA.curie('beam_trap_type'),
                   model_uri=LAMBDA.sANSDetector__beam_trap_type, domain=None, range=Optional[str])

slots.sANSDetector__beam_trap_position_x = Slot(uri=LAMBDA.beam_trap_position_x, name="sANSDetector__beam_trap_position_x", curie=LAMBDA.curie('beam_trap_position_x'),
                   model_uri=LAMBDA.sANSDetector__beam_trap_position_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSDetector__beam_trap_position_y = Slot(uri=LAMBDA.beam_trap_position_y, name="sANSDetector__beam_trap_position_y", curie=LAMBDA.curie('beam_trap_position_y'),
                   model_uri=LAMBDA.sANSDetector__beam_trap_position_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSSource__source_type = Slot(uri=LAMBDA.source_type, name="sANSSource__source_type", curie=LAMBDA.curie('source_type'),
                   model_uri=LAMBDA.sANSSource__source_type, domain=None, range=Optional[str])

slots.sANSSource__source_description = Slot(uri=LAMBDA.source_description, name="sANSSource__source_description", curie=LAMBDA.curie('source_description'),
                   model_uri=LAMBDA.sANSSource__source_description, domain=None, range=Optional[str])

slots.sANSSource__wavelength = Slot(uri=LAMBDA.wavelength, name="sANSSource__wavelength", curie=LAMBDA.curie('wavelength'),
                   model_uri=LAMBDA.sANSSource__wavelength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSSource__wavelength_spread = Slot(uri=LAMBDA.wavelength_spread, name="sANSSource__wavelength_spread", curie=LAMBDA.curie('wavelength_spread'),
                   model_uri=LAMBDA.sANSSource__wavelength_spread, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSSource__wavelength_selection_method = Slot(uri=LAMBDA.wavelength_selection_method, name="sANSSource__wavelength_selection_method", curie=LAMBDA.curie('wavelength_selection_method'),
                   model_uri=LAMBDA.sANSSource__wavelength_selection_method, domain=None, range=Optional[str])

slots.sANSSource__energy = Slot(uri=LAMBDA.energy, name="sANSSource__energy", curie=LAMBDA.curie('energy'),
                   model_uri=LAMBDA.sANSSource__energy, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSSource__flux = Slot(uri=LAMBDA.flux, name="sANSSource__flux", curie=LAMBDA.curie('flux'),
                   model_uri=LAMBDA.sANSSource__flux, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__q_min = Slot(uri=LAMBDA.q_min, name="sANSConfiguration__q_min", curie=LAMBDA.curie('q_min'),
                   model_uri=LAMBDA.sANSConfiguration__q_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__q_max = Slot(uri=LAMBDA.q_max, name="sANSConfiguration__q_max", curie=LAMBDA.curie('q_max'),
                   model_uri=LAMBDA.sANSConfiguration__q_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__number_of_guides = Slot(uri=LAMBDA.number_of_guides, name="sANSConfiguration__number_of_guides", curie=LAMBDA.curie('number_of_guides'),
                   model_uri=LAMBDA.sANSConfiguration__number_of_guides, domain=None, range=Optional[int])

slots.sANSConfiguration__attenuator = Slot(uri=LAMBDA.attenuator, name="sANSConfiguration__attenuator", curie=LAMBDA.curie('attenuator'),
                   model_uri=LAMBDA.sANSConfiguration__attenuator, domain=None, range=Optional[str])

slots.sANSConfiguration__source_aperature_diameter = Slot(uri=LAMBDA.source_aperature_diameter, name="sANSConfiguration__source_aperature_diameter", curie=LAMBDA.curie('source_aperature_diameter'),
                   model_uri=LAMBDA.sANSConfiguration__source_aperature_diameter, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__sample_aperature_diameter = Slot(uri=LAMBDA.sample_aperature_diameter, name="sANSConfiguration__sample_aperature_diameter", curie=LAMBDA.curie('sample_aperature_diameter'),
                   model_uri=LAMBDA.sANSConfiguration__sample_aperature_diameter, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__siwindow_to_main_distance = Slot(uri=LAMBDA.siwindow_to_main_distance, name="sANSConfiguration__siwindow_to_main_distance", curie=LAMBDA.curie('siwindow_to_main_distance'),
                   model_uri=LAMBDA.sANSConfiguration__siwindow_to_main_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__sample_ap_to_si_distance = Slot(uri=LAMBDA.sample_ap_to_si_distance, name="sANSConfiguration__sample_ap_to_si_distance", curie=LAMBDA.curie('sample_ap_to_si_distance'),
                   model_uri=LAMBDA.sANSConfiguration__sample_ap_to_si_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__sample_ap_to_main_distance = Slot(uri=LAMBDA.sample_ap_to_main_distance, name="sANSConfiguration__sample_ap_to_main_distance", curie=LAMBDA.curie('sample_ap_to_main_distance'),
                   model_uri=LAMBDA.sANSConfiguration__sample_ap_to_main_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__sample_ap_to_sample_distance = Slot(uri=LAMBDA.sample_ap_to_sample_distance, name="sANSConfiguration__sample_ap_to_sample_distance", curie=LAMBDA.curie('sample_ap_to_sample_distance'),
                   model_uri=LAMBDA.sANSConfiguration__sample_ap_to_sample_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__source_ap_to_siwindow_distance = Slot(uri=LAMBDA.source_ap_to_siwindow_distance, name="sANSConfiguration__source_ap_to_siwindow_distance", curie=LAMBDA.curie('source_ap_to_siwindow_distance'),
                   model_uri=LAMBDA.sANSConfiguration__source_ap_to_siwindow_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSConfiguration__source_ap_to_sample_ap_distance = Slot(uri=LAMBDA.source_ap_to_sample_ap_distance, name="sANSConfiguration__source_ap_to_sample_ap_distance", curie=LAMBDA.curie('source_ap_to_sample_ap_distance'),
                   model_uri=LAMBDA.sANSConfiguration__source_ap_to_sample_ap_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSInstrument__technique = Slot(uri=LAMBDA.technique, name="sANSInstrument__technique", curie=LAMBDA.curie('technique'),
                   model_uri=LAMBDA.sANSInstrument__technique, domain=None, range=Optional[Union[str, "TechniqueEnum"]])

slots.sANSInstrument__q_range_min = Slot(uri=LAMBDA.q_range_min, name="sANSInstrument__q_range_min", curie=LAMBDA.curie('q_range_min'),
                   model_uri=LAMBDA.sANSInstrument__q_range_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSInstrument__q_range_max = Slot(uri=LAMBDA.q_range_max, name="sANSInstrument__q_range_max", curie=LAMBDA.curie('q_range_max'),
                   model_uri=LAMBDA.sANSInstrument__q_range_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sANSInstrument__detectors = Slot(uri=LAMBDA.detectors, name="sANSInstrument__detectors", curie=LAMBDA.curie('detectors'),
                   model_uri=LAMBDA.sANSInstrument__detectors, domain=None, range=Optional[Union[Union[dict, SANSDetector], list[Union[dict, SANSDetector]]]])

slots.sANSInstrument__source = Slot(uri=LAMBDA.source, name="sANSInstrument__source", curie=LAMBDA.curie('source'),
                   model_uri=LAMBDA.sANSInstrument__source, domain=None, range=Optional[Union[dict, SANSSource]])

slots.sANSInstrument__configuration = Slot(uri=LAMBDA.configuration, name="sANSInstrument__configuration", curie=LAMBDA.curie('configuration'),
                   model_uri=LAMBDA.sANSInstrument__configuration, domain=None, range=Optional[Union[dict, SANSConfiguration]])

slots.sANSInstrument__environment = Slot(uri=LAMBDA.environment, name="sANSInstrument__environment", curie=LAMBDA.curie('environment'),
                   model_uri=LAMBDA.sANSInstrument__environment, domain=None, range=Optional[str])

slots.nMRInstrument__field_strength = Slot(uri=LAMBDA.field_strength, name="nMRInstrument__field_strength", curie=LAMBDA.curie('field_strength'),
                   model_uri=LAMBDA.nMRInstrument__field_strength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.nMRInstrument__spectrometer_type = Slot(uri=LAMBDA.spectrometer_type, name="nMRInstrument__spectrometer_type", curie=LAMBDA.curie('spectrometer_type'),
                   model_uri=LAMBDA.nMRInstrument__spectrometer_type, domain=None, range=Optional[str])

slots.sAXSInstrument__q_range_min = Slot(uri=LAMBDA.q_range_min, name="sAXSInstrument__q_range_min", curie=LAMBDA.curie('q_range_min'),
                   model_uri=LAMBDA.sAXSInstrument__q_range_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSInstrument__q_range_max = Slot(uri=LAMBDA.q_range_max, name="sAXSInstrument__q_range_max", curie=LAMBDA.curie('q_range_max'),
                   model_uri=LAMBDA.sAXSInstrument__q_range_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSInstrument__detector_distance_min = Slot(uri=LAMBDA.detector_distance_min, name="sAXSInstrument__detector_distance_min", curie=LAMBDA.curie('detector_distance_min'),
                   model_uri=LAMBDA.sAXSInstrument__detector_distance_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSInstrument__detector_distance_max = Slot(uri=LAMBDA.detector_distance_max, name="sAXSInstrument__detector_distance_max", curie=LAMBDA.curie('detector_distance_max'),
                   model_uri=LAMBDA.sAXSInstrument__detector_distance_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSInstrument__sample_changer_capacity = Slot(uri=LAMBDA.sample_changer_capacity, name="sAXSInstrument__sample_changer_capacity", curie=LAMBDA.curie('sample_changer_capacity'),
                   model_uri=LAMBDA.sAXSInstrument__sample_changer_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSInstrument__temperature_control_range = Slot(uri=LAMBDA.temperature_control_range, name="sAXSInstrument__temperature_control_range", curie=LAMBDA.curie('temperature_control_range'),
                   model_uri=LAMBDA.sAXSInstrument__temperature_control_range, domain=None, range=Optional[str])

slots.beamlineInstrument__techniques_supported = Slot(uri=LAMBDA.techniques_supported, name="beamlineInstrument__techniques_supported", curie=LAMBDA.curie('techniques_supported'),
                   model_uri=LAMBDA.beamlineInstrument__techniques_supported, domain=None, range=Union[Union[str, "TechniqueEnum"], list[Union[str, "TechniqueEnum"]]])

slots.beamlineInstrument__source_type = Slot(uri=LAMBDA.source_type, name="beamlineInstrument__source_type", curie=LAMBDA.curie('source_type'),
                   model_uri=LAMBDA.beamlineInstrument__source_type, domain=None, range=Optional[Union[str, "XRaySourceTypeEnum"]])

slots.beamlineInstrument__energy_min = Slot(uri=LAMBDA.energy_min, name="beamlineInstrument__energy_min", curie=LAMBDA.curie('energy_min'),
                   model_uri=LAMBDA.beamlineInstrument__energy_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamlineInstrument__energy_max = Slot(uri=LAMBDA.energy_max, name="beamlineInstrument__energy_max", curie=LAMBDA.curie('energy_max'),
                   model_uri=LAMBDA.beamlineInstrument__energy_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamlineInstrument__q_range_min = Slot(uri=LAMBDA.q_range_min, name="beamlineInstrument__q_range_min", curie=LAMBDA.curie('q_range_min'),
                   model_uri=LAMBDA.beamlineInstrument__q_range_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamlineInstrument__q_range_max = Slot(uri=LAMBDA.q_range_max, name="beamlineInstrument__q_range_max", curie=LAMBDA.curie('q_range_max'),
                   model_uri=LAMBDA.beamlineInstrument__q_range_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamlineInstrument__sample_changer_capacity = Slot(uri=LAMBDA.sample_changer_capacity, name="beamlineInstrument__sample_changer_capacity", curie=LAMBDA.curie('sample_changer_capacity'),
                   model_uri=LAMBDA.beamlineInstrument__sample_changer_capacity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamlineInstrument__mail_in_service = Slot(uri=LAMBDA.mail_in_service, name="beamlineInstrument__mail_in_service", curie=LAMBDA.curie('mail_in_service'),
                   model_uri=LAMBDA.beamlineInstrument__mail_in_service, domain=None, range=Optional[Union[bool, Bool]])

slots.beamlineInstrument__website = Slot(uri=LAMBDA.website, name="beamlineInstrument__website", curie=LAMBDA.curie('website'),
                   model_uri=LAMBDA.beamlineInstrument__website, domain=None, range=Optional[Union[str, URI]])

slots.beamlineInstrument__lims_system = Slot(uri=LAMBDA.lims_system, name="beamlineInstrument__lims_system", curie=LAMBDA.curie('lims_system'),
                   model_uri=LAMBDA.beamlineInstrument__lims_system, domain=None, range=Optional[Union[str, "LIMSSystemEnum"]])

slots.beamlineInstrument__daq_system = Slot(uri=LAMBDA.daq_system, name="beamlineInstrument__daq_system", curie=LAMBDA.curie('daq_system'),
                   model_uri=LAMBDA.beamlineInstrument__daq_system, domain=None, range=Optional[Union[str, "DataAcquisitionSystemEnum"]])

slots.beamlineInstrument__control_system = Slot(uri=LAMBDA.control_system, name="beamlineInstrument__control_system", curie=LAMBDA.curie('control_system'),
                   model_uri=LAMBDA.beamlineInstrument__control_system, domain=None, range=Optional[Union[str, "ControlSystemEnum"]])

slots.experimentRun__experiment_code = Slot(uri=LAMBDA.experiment_code, name="experimentRun__experiment_code", curie=LAMBDA.curie('experiment_code'),
                   model_uri=LAMBDA.experimentRun__experiment_code, domain=None, range=str)

slots.experimentRun__experiment_date = Slot(uri=LAMBDA.experiment_date, name="experimentRun__experiment_date", curie=LAMBDA.curie('experiment_date'),
                   model_uri=LAMBDA.experimentRun__experiment_date, domain=None, range=Optional[str])

slots.experimentRun__operator_id = Slot(uri=LAMBDA.operator_id, name="experimentRun__operator_id", curie=LAMBDA.curie('operator_id'),
                   model_uri=LAMBDA.experimentRun__operator_id, domain=None, range=Optional[str])

slots.experimentRun__technique = Slot(uri=LAMBDA.technique, name="experimentRun__technique", curie=LAMBDA.curie('technique'),
                   model_uri=LAMBDA.experimentRun__technique, domain=None, range=Union[str, "TechniqueEnum"])

slots.experimentRun__experimental_method = Slot(uri=LAMBDA.experimental_method, name="experimentRun__experimental_method", curie=LAMBDA.curie('experimental_method'),
                   model_uri=LAMBDA.experimentRun__experimental_method, domain=None, range=Optional[Union[str, "ExperimentalMethodEnum"]])

slots.experimentRun__experimental_conditions = Slot(uri=LAMBDA.experimental_conditions, name="experimentRun__experimental_conditions", curie=LAMBDA.curie('experimental_conditions'),
                   model_uri=LAMBDA.experimentRun__experimental_conditions, domain=None, range=Optional[Union[dict, ExperimentalConditions]])

slots.experimentRun__data_collection_strategy = Slot(uri=LAMBDA.data_collection_strategy, name="experimentRun__data_collection_strategy", curie=LAMBDA.curie('data_collection_strategy'),
                   model_uri=LAMBDA.experimentRun__data_collection_strategy, domain=None, range=Optional[Union[dict, DataCollectionStrategy]])

slots.experimentRun__quality_metrics = Slot(uri=LAMBDA.quality_metrics, name="experimentRun__quality_metrics", curie=LAMBDA.curie('quality_metrics'),
                   model_uri=LAMBDA.experimentRun__quality_metrics, domain=None, range=Optional[Union[dict, QualityMetrics]])

slots.experimentRun__raw_data_location = Slot(uri=LAMBDA.raw_data_location, name="experimentRun__raw_data_location", curie=LAMBDA.curie('raw_data_location'),
                   model_uri=LAMBDA.experimentRun__raw_data_location, domain=None, range=Optional[str])

slots.experimentRun__processing_status = Slot(uri=LAMBDA.processing_status, name="experimentRun__processing_status", curie=LAMBDA.curie('processing_status'),
                   model_uri=LAMBDA.experimentRun__processing_status, domain=None, range=Optional[Union[str, "ProcessingStatusEnum"]])

slots.experimentRun__daq_system = Slot(uri=LAMBDA.daq_system, name="experimentRun__daq_system", curie=LAMBDA.curie('daq_system'),
                   model_uri=LAMBDA.experimentRun__daq_system, domain=None, range=Optional[Union[str, "DataAcquisitionSystemEnum"]])

slots.experimentRun__accelerating_voltage = Slot(uri=LAMBDA.accelerating_voltage, name="experimentRun__accelerating_voltage", curie=LAMBDA.curie('accelerating_voltage'),
                   model_uri=LAMBDA.experimentRun__accelerating_voltage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__cs = Slot(uri=LAMBDA.cs, name="experimentRun__cs", curie=LAMBDA.curie('cs'),
                   model_uri=LAMBDA.experimentRun__cs, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__magnification = Slot(uri=LAMBDA.magnification, name="experimentRun__magnification", curie=LAMBDA.curie('magnification'),
                   model_uri=LAMBDA.experimentRun__magnification, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__nominal_pixel_size = Slot(uri=LAMBDA.nominal_pixel_size, name="experimentRun__nominal_pixel_size", curie=LAMBDA.curie('nominal_pixel_size'),
                   model_uri=LAMBDA.experimentRun__nominal_pixel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__calibrated_pixel_size = Slot(uri=LAMBDA.calibrated_pixel_size, name="experimentRun__calibrated_pixel_size", curie=LAMBDA.curie('calibrated_pixel_size'),
                   model_uri=LAMBDA.experimentRun__calibrated_pixel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__camera_binning = Slot(uri=LAMBDA.camera_binning, name="experimentRun__camera_binning", curie=LAMBDA.curie('camera_binning'),
                   model_uri=LAMBDA.experimentRun__camera_binning, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__exposure_time_per_frame = Slot(uri=LAMBDA.exposure_time_per_frame, name="experimentRun__exposure_time_per_frame", curie=LAMBDA.curie('exposure_time_per_frame'),
                   model_uri=LAMBDA.experimentRun__exposure_time_per_frame, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__frames_per_movie = Slot(uri=LAMBDA.frames_per_movie, name="experimentRun__frames_per_movie", curie=LAMBDA.curie('frames_per_movie'),
                   model_uri=LAMBDA.experimentRun__frames_per_movie, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__total_exposure_time = Slot(uri=LAMBDA.total_exposure_time, name="experimentRun__total_exposure_time", curie=LAMBDA.curie('total_exposure_time'),
                   model_uri=LAMBDA.experimentRun__total_exposure_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__total_dose = Slot(uri=LAMBDA.total_dose, name="experimentRun__total_dose", curie=LAMBDA.curie('total_dose'),
                   model_uri=LAMBDA.experimentRun__total_dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__dose_rate = Slot(uri=LAMBDA.dose_rate, name="experimentRun__dose_rate", curie=LAMBDA.curie('dose_rate'),
                   model_uri=LAMBDA.experimentRun__dose_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__spot_size = Slot(uri=LAMBDA.spot_size, name="experimentRun__spot_size", curie=LAMBDA.curie('spot_size'),
                   model_uri=LAMBDA.experimentRun__spot_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__c2_aperture = Slot(uri=LAMBDA.c2_aperture, name="experimentRun__c2_aperture", curie=LAMBDA.curie('c2_aperture'),
                   model_uri=LAMBDA.experimentRun__c2_aperture, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__beam_diameter = Slot(uri=LAMBDA.beam_diameter, name="experimentRun__beam_diameter", curie=LAMBDA.curie('beam_diameter'),
                   model_uri=LAMBDA.experimentRun__beam_diameter, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__energy_filter_slit_width = Slot(uri=LAMBDA.energy_filter_slit_width, name="experimentRun__energy_filter_slit_width", curie=LAMBDA.curie('energy_filter_slit_width'),
                   model_uri=LAMBDA.experimentRun__energy_filter_slit_width, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__phase_plate_used = Slot(uri=LAMBDA.phase_plate_used, name="experimentRun__phase_plate_used", curie=LAMBDA.curie('phase_plate_used'),
                   model_uri=LAMBDA.experimentRun__phase_plate_used, domain=None, range=Optional[Union[bool, Bool]])

slots.experimentRun__defocus_target = Slot(uri=LAMBDA.defocus_target, name="experimentRun__defocus_target", curie=LAMBDA.curie('defocus_target'),
                   model_uri=LAMBDA.experimentRun__defocus_target, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__defocus_range_min = Slot(uri=LAMBDA.defocus_range_min, name="experimentRun__defocus_range_min", curie=LAMBDA.curie('defocus_range_min'),
                   model_uri=LAMBDA.experimentRun__defocus_range_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__defocus_range_max = Slot(uri=LAMBDA.defocus_range_max, name="experimentRun__defocus_range_max", curie=LAMBDA.curie('defocus_range_max'),
                   model_uri=LAMBDA.experimentRun__defocus_range_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__defocus_range_increment = Slot(uri=LAMBDA.defocus_range_increment, name="experimentRun__defocus_range_increment", curie=LAMBDA.curie('defocus_range_increment'),
                   model_uri=LAMBDA.experimentRun__defocus_range_increment, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__astigmatism_target = Slot(uri=LAMBDA.astigmatism_target, name="experimentRun__astigmatism_target", curie=LAMBDA.curie('astigmatism_target'),
                   model_uri=LAMBDA.experimentRun__astigmatism_target, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__coma = Slot(uri=LAMBDA.coma, name="experimentRun__coma", curie=LAMBDA.curie('coma'),
                   model_uri=LAMBDA.experimentRun__coma, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__stage_tilt = Slot(uri=LAMBDA.stage_tilt, name="experimentRun__stage_tilt", curie=LAMBDA.curie('stage_tilt'),
                   model_uri=LAMBDA.experimentRun__stage_tilt, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__tilting_scheme = Slot(uri=LAMBDA.tilting_scheme, name="experimentRun__tilting_scheme", curie=LAMBDA.curie('tilting_scheme'),
                   model_uri=LAMBDA.experimentRun__tilting_scheme, domain=None, range=Optional[Union[str, "TiltingSchemeEnum"]])

slots.experimentRun__tilt_angle_min = Slot(uri=LAMBDA.tilt_angle_min, name="experimentRun__tilt_angle_min", curie=LAMBDA.curie('tilt_angle_min'),
                   model_uri=LAMBDA.experimentRun__tilt_angle_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__tilt_angle_max = Slot(uri=LAMBDA.tilt_angle_max, name="experimentRun__tilt_angle_max", curie=LAMBDA.curie('tilt_angle_max'),
                   model_uri=LAMBDA.experimentRun__tilt_angle_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__tilt_angle_increment = Slot(uri=LAMBDA.tilt_angle_increment, name="experimentRun__tilt_angle_increment", curie=LAMBDA.curie('tilt_angle_increment'),
                   model_uri=LAMBDA.experimentRun__tilt_angle_increment, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__tilt_axis_angle = Slot(uri=LAMBDA.tilt_axis_angle, name="experimentRun__tilt_axis_angle", curie=LAMBDA.curie('tilt_axis_angle'),
                   model_uri=LAMBDA.experimentRun__tilt_axis_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__number_of_tilt_images = Slot(uri=LAMBDA.number_of_tilt_images, name="experimentRun__number_of_tilt_images", curie=LAMBDA.curie('number_of_tilt_images'),
                   model_uri=LAMBDA.experimentRun__number_of_tilt_images, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__dose_per_tilt = Slot(uri=LAMBDA.dose_per_tilt, name="experimentRun__dose_per_tilt", curie=LAMBDA.curie('dose_per_tilt'),
                   model_uri=LAMBDA.experimentRun__dose_per_tilt, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__dual_tilt_axis_rotation = Slot(uri=LAMBDA.dual_tilt_axis_rotation, name="experimentRun__dual_tilt_axis_rotation", curie=LAMBDA.curie('dual_tilt_axis_rotation'),
                   model_uri=LAMBDA.experimentRun__dual_tilt_axis_rotation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__fiducial_size = Slot(uri=LAMBDA.fiducial_size, name="experimentRun__fiducial_size", curie=LAMBDA.curie('fiducial_size'),
                   model_uri=LAMBDA.experimentRun__fiducial_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__rotation_rate = Slot(uri=LAMBDA.rotation_rate, name="experimentRun__rotation_rate", curie=LAMBDA.curie('rotation_rate'),
                   model_uri=LAMBDA.experimentRun__rotation_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__camera_length = Slot(uri=LAMBDA.camera_length, name="experimentRun__camera_length", curie=LAMBDA.curie('camera_length'),
                   model_uri=LAMBDA.experimentRun__camera_length, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__frames_per_second = Slot(uri=LAMBDA.frames_per_second, name="experimentRun__frames_per_second", curie=LAMBDA.curie('frames_per_second'),
                   model_uri=LAMBDA.experimentRun__frames_per_second, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__autoloader_slot = Slot(uri=LAMBDA.autoloader_slot, name="experimentRun__autoloader_slot", curie=LAMBDA.curie('autoloader_slot'),
                   model_uri=LAMBDA.experimentRun__autoloader_slot, domain=None, range=Optional[str])

slots.experimentRun__shots_per_hole = Slot(uri=LAMBDA.shots_per_hole, name="experimentRun__shots_per_hole", curie=LAMBDA.curie('shots_per_hole'),
                   model_uri=LAMBDA.experimentRun__shots_per_hole, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__holes_per_group = Slot(uri=LAMBDA.holes_per_group, name="experimentRun__holes_per_group", curie=LAMBDA.curie('holes_per_group'),
                   model_uri=LAMBDA.experimentRun__holes_per_group, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__acquisition_software = Slot(uri=LAMBDA.acquisition_software, name="experimentRun__acquisition_software", curie=LAMBDA.curie('acquisition_software'),
                   model_uri=LAMBDA.experimentRun__acquisition_software, domain=None, range=Optional[str])

slots.experimentRun__acquisition_software_version = Slot(uri=LAMBDA.acquisition_software_version, name="experimentRun__acquisition_software_version", curie=LAMBDA.curie('acquisition_software_version'),
                   model_uri=LAMBDA.experimentRun__acquisition_software_version, domain=None, range=Optional[str])

slots.experimentRun__detector = Slot(uri=LAMBDA.detector, name="experimentRun__detector", curie=LAMBDA.curie('detector'),
                   model_uri=LAMBDA.experimentRun__detector, domain=None, range=Optional[str])

slots.experimentRun__wavelength = Slot(uri=LAMBDA.wavelength, name="experimentRun__wavelength", curie=LAMBDA.curie('wavelength'),
                   model_uri=LAMBDA.experimentRun__wavelength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__energy = Slot(uri=LAMBDA.energy, name="experimentRun__energy", curie=LAMBDA.curie('energy'),
                   model_uri=LAMBDA.experimentRun__energy, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__oscillation_angle = Slot(uri=LAMBDA.oscillation_angle, name="experimentRun__oscillation_angle", curie=LAMBDA.curie('oscillation_angle'),
                   model_uri=LAMBDA.experimentRun__oscillation_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__start_angle = Slot(uri=LAMBDA.start_angle, name="experimentRun__start_angle", curie=LAMBDA.curie('start_angle'),
                   model_uri=LAMBDA.experimentRun__start_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__sweep_start = Slot(uri=LAMBDA.sweep_start, name="experimentRun__sweep_start", curie=LAMBDA.curie('sweep_start'),
                   model_uri=LAMBDA.experimentRun__sweep_start, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__sweep_end = Slot(uri=LAMBDA.sweep_end, name="experimentRun__sweep_end", curie=LAMBDA.curie('sweep_end'),
                   model_uri=LAMBDA.experimentRun__sweep_end, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__number_of_images = Slot(uri=LAMBDA.number_of_images, name="experimentRun__number_of_images", curie=LAMBDA.curie('number_of_images'),
                   model_uri=LAMBDA.experimentRun__number_of_images, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__beam_center_x = Slot(uri=LAMBDA.beam_center_x, name="experimentRun__beam_center_x", curie=LAMBDA.curie('beam_center_x'),
                   model_uri=LAMBDA.experimentRun__beam_center_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__beam_center_y = Slot(uri=LAMBDA.beam_center_y, name="experimentRun__beam_center_y", curie=LAMBDA.curie('beam_center_y'),
                   model_uri=LAMBDA.experimentRun__beam_center_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__beam_center_pixels = Slot(uri=LAMBDA.beam_center_pixels, name="experimentRun__beam_center_pixels", curie=LAMBDA.curie('beam_center_pixels'),
                   model_uri=LAMBDA.experimentRun__beam_center_pixels, domain=None, range=Optional[Union[dict, BeamCenterPixels]])

slots.experimentRun__detector_distance = Slot(uri=LAMBDA.detector_distance, name="experimentRun__detector_distance", curie=LAMBDA.curie('detector_distance'),
                   model_uri=LAMBDA.experimentRun__detector_distance, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__pixel_size_x = Slot(uri=LAMBDA.pixel_size_x, name="experimentRun__pixel_size_x", curie=LAMBDA.curie('pixel_size_x'),
                   model_uri=LAMBDA.experimentRun__pixel_size_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__pixel_size_y = Slot(uri=LAMBDA.pixel_size_y, name="experimentRun__pixel_size_y", curie=LAMBDA.curie('pixel_size_y'),
                   model_uri=LAMBDA.experimentRun__pixel_size_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__total_rotation = Slot(uri=LAMBDA.total_rotation, name="experimentRun__total_rotation", curie=LAMBDA.curie('total_rotation'),
                   model_uri=LAMBDA.experimentRun__total_rotation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__transmission = Slot(uri=LAMBDA.transmission, name="experimentRun__transmission", curie=LAMBDA.curie('transmission'),
                   model_uri=LAMBDA.experimentRun__transmission, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__flux = Slot(uri=LAMBDA.flux, name="experimentRun__flux", curie=LAMBDA.curie('flux'),
                   model_uri=LAMBDA.experimentRun__flux, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__flux_end = Slot(uri=LAMBDA.flux_end, name="experimentRun__flux_end", curie=LAMBDA.curie('flux_end'),
                   model_uri=LAMBDA.experimentRun__flux_end, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__slit_gap_horizontal = Slot(uri=LAMBDA.slit_gap_horizontal, name="experimentRun__slit_gap_horizontal", curie=LAMBDA.curie('slit_gap_horizontal'),
                   model_uri=LAMBDA.experimentRun__slit_gap_horizontal, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__slit_gap_vertical = Slot(uri=LAMBDA.slit_gap_vertical, name="experimentRun__slit_gap_vertical", curie=LAMBDA.curie('slit_gap_vertical'),
                   model_uri=LAMBDA.experimentRun__slit_gap_vertical, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__undulator_gap = Slot(uri=LAMBDA.undulator_gap, name="experimentRun__undulator_gap", curie=LAMBDA.curie('undulator_gap'),
                   model_uri=LAMBDA.experimentRun__undulator_gap, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__synchrotron_mode = Slot(uri=LAMBDA.synchrotron_mode, name="experimentRun__synchrotron_mode", curie=LAMBDA.curie('synchrotron_mode'),
                   model_uri=LAMBDA.experimentRun__synchrotron_mode, domain=None, range=Optional[str])

slots.experimentRun__exposure_time = Slot(uri=LAMBDA.exposure_time, name="experimentRun__exposure_time", curie=LAMBDA.curie('exposure_time'),
                   model_uri=LAMBDA.experimentRun__exposure_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__start_time = Slot(uri=LAMBDA.start_time, name="experimentRun__start_time", curie=LAMBDA.curie('start_time'),
                   model_uri=LAMBDA.experimentRun__start_time, domain=None, range=Optional[str])

slots.experimentRun__end_time = Slot(uri=LAMBDA.end_time, name="experimentRun__end_time", curie=LAMBDA.curie('end_time'),
                   model_uri=LAMBDA.experimentRun__end_time, domain=None, range=Optional[str])

slots.experimentRun__resolution = Slot(uri=LAMBDA.resolution, name="experimentRun__resolution", curie=LAMBDA.curie('resolution'),
                   model_uri=LAMBDA.experimentRun__resolution, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__resolution_at_corner = Slot(uri=LAMBDA.resolution_at_corner, name="experimentRun__resolution_at_corner", curie=LAMBDA.curie('resolution_at_corner'),
                   model_uri=LAMBDA.experimentRun__resolution_at_corner, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__ispyb_data_collection_id = Slot(uri=LAMBDA.ispyb_data_collection_id, name="experimentRun__ispyb_data_collection_id", curie=LAMBDA.curie('ispyb_data_collection_id'),
                   model_uri=LAMBDA.experimentRun__ispyb_data_collection_id, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentRun__ispyb_session_id = Slot(uri=LAMBDA.ispyb_session_id, name="experimentRun__ispyb_session_id", curie=LAMBDA.curie('ispyb_session_id'),
                   model_uri=LAMBDA.experimentRun__ispyb_session_id, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__workflow_code = Slot(uri=LAMBDA.workflow_code, name="workflowRun__workflow_code", curie=LAMBDA.curie('workflow_code'),
                   model_uri=LAMBDA.workflowRun__workflow_code, domain=None, range=str)

slots.workflowRun__workflow_type = Slot(uri=LAMBDA.workflow_type, name="workflowRun__workflow_type", curie=LAMBDA.curie('workflow_type'),
                   model_uri=LAMBDA.workflowRun__workflow_type, domain=None, range=Union[str, "WorkflowTypeEnum"])

slots.workflowRun__processing_level = Slot(uri=LAMBDA.processing_level, name="workflowRun__processing_level", curie=LAMBDA.curie('processing_level'),
                   model_uri=LAMBDA.workflowRun__processing_level, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__software_name = Slot(uri=LAMBDA.software_name, name="workflowRun__software_name", curie=LAMBDA.curie('software_name'),
                   model_uri=LAMBDA.workflowRun__software_name, domain=None, range=str)

slots.workflowRun__software_version = Slot(uri=LAMBDA.software_version, name="workflowRun__software_version", curie=LAMBDA.curie('software_version'),
                   model_uri=LAMBDA.workflowRun__software_version, domain=None, range=Optional[str])

slots.workflowRun__additional_software = Slot(uri=LAMBDA.additional_software, name="workflowRun__additional_software", curie=LAMBDA.curie('additional_software'),
                   model_uri=LAMBDA.workflowRun__additional_software, domain=None, range=Optional[str])

slots.workflowRun__processing_parameters = Slot(uri=LAMBDA.processing_parameters, name="workflowRun__processing_parameters", curie=LAMBDA.curie('processing_parameters'),
                   model_uri=LAMBDA.workflowRun__processing_parameters, domain=None, range=Optional[str])

slots.workflowRun__parameters_file_path = Slot(uri=LAMBDA.parameters_file_path, name="workflowRun__parameters_file_path", curie=LAMBDA.curie('parameters_file_path'),
                   model_uri=LAMBDA.workflowRun__parameters_file_path, domain=None, range=Optional[str])

slots.workflowRun__indexer_module = Slot(uri=LAMBDA.indexer_module, name="workflowRun__indexer_module", curie=LAMBDA.curie('indexer_module'),
                   model_uri=LAMBDA.workflowRun__indexer_module, domain=None, range=Optional[str])

slots.workflowRun__integrator_module = Slot(uri=LAMBDA.integrator_module, name="workflowRun__integrator_module", curie=LAMBDA.curie('integrator_module'),
                   model_uri=LAMBDA.workflowRun__integrator_module, domain=None, range=Optional[str])

slots.workflowRun__scaler_module = Slot(uri=LAMBDA.scaler_module, name="workflowRun__scaler_module", curie=LAMBDA.curie('scaler_module'),
                   model_uri=LAMBDA.workflowRun__scaler_module, domain=None, range=Optional[str])

slots.workflowRun__outlier_rejection_method = Slot(uri=LAMBDA.outlier_rejection_method, name="workflowRun__outlier_rejection_method", curie=LAMBDA.curie('outlier_rejection_method'),
                   model_uri=LAMBDA.workflowRun__outlier_rejection_method, domain=None, range=Optional[str])

slots.workflowRun__phasing_method = Slot(uri=LAMBDA.phasing_method, name="workflowRun__phasing_method", curie=LAMBDA.curie('phasing_method'),
                   model_uri=LAMBDA.workflowRun__phasing_method, domain=None, range=Optional[Union[str, "PhasingMethodEnum"]])

slots.workflowRun__search_model_pdb_id = Slot(uri=LAMBDA.search_model_pdb_id, name="workflowRun__search_model_pdb_id", curie=LAMBDA.curie('search_model_pdb_id'),
                   model_uri=LAMBDA.workflowRun__search_model_pdb_id, domain=None, range=Optional[str])

slots.workflowRun__tls_used = Slot(uri=LAMBDA.tls_used, name="workflowRun__tls_used", curie=LAMBDA.curie('tls_used'),
                   model_uri=LAMBDA.workflowRun__tls_used, domain=None, range=Optional[Union[bool, Bool]])

slots.workflowRun__ncs_used = Slot(uri=LAMBDA.ncs_used, name="workflowRun__ncs_used", curie=LAMBDA.curie('ncs_used'),
                   model_uri=LAMBDA.workflowRun__ncs_used, domain=None, range=Optional[Union[bool, Bool]])

slots.workflowRun__restraints_other = Slot(uri=LAMBDA.restraints_other, name="workflowRun__restraints_other", curie=LAMBDA.curie('restraints_other'),
                   model_uri=LAMBDA.workflowRun__restraints_other, domain=None, range=Optional[str])

slots.workflowRun__ligands_cofactors = Slot(uri=LAMBDA.ligands_cofactors, name="workflowRun__ligands_cofactors", curie=LAMBDA.curie('ligands_cofactors'),
                   model_uri=LAMBDA.workflowRun__ligands_cofactors, domain=None, range=Optional[str])

slots.workflowRun__number_of_waters = Slot(uri=LAMBDA.number_of_waters, name="workflowRun__number_of_waters", curie=LAMBDA.curie('number_of_waters'),
                   model_uri=LAMBDA.workflowRun__number_of_waters, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__refinement_resolution_a = Slot(uri=LAMBDA.refinement_resolution_a, name="workflowRun__refinement_resolution_a", curie=LAMBDA.curie('refinement_resolution_a'),
                   model_uri=LAMBDA.workflowRun__refinement_resolution_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__deposited_to_pdb = Slot(uri=LAMBDA.deposited_to_pdb, name="workflowRun__deposited_to_pdb", curie=LAMBDA.curie('deposited_to_pdb'),
                   model_uri=LAMBDA.workflowRun__deposited_to_pdb, domain=None, range=Optional[Union[bool, Bool]])

slots.workflowRun__pdb_id = Slot(uri=LAMBDA.pdb_id, name="workflowRun__pdb_id", curie=LAMBDA.curie('pdb_id'),
                   model_uri=LAMBDA.workflowRun__pdb_id, domain=None, range=Optional[str])

slots.workflowRun__validation_report_path = Slot(uri=LAMBDA.validation_report_path, name="workflowRun__validation_report_path", curie=LAMBDA.curie('validation_report_path'),
                   model_uri=LAMBDA.workflowRun__validation_report_path, domain=None, range=Optional[str])

slots.workflowRun__space_group = Slot(uri=LAMBDA.space_group, name="workflowRun__space_group", curie=LAMBDA.curie('space_group'),
                   model_uri=LAMBDA.workflowRun__space_group, domain=None, range=Optional[str])

slots.workflowRun__unit_cell_a = Slot(uri=LAMBDA.unit_cell_a, name="workflowRun__unit_cell_a", curie=LAMBDA.curie('unit_cell_a'),
                   model_uri=LAMBDA.workflowRun__unit_cell_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__unit_cell_b = Slot(uri=LAMBDA.unit_cell_b, name="workflowRun__unit_cell_b", curie=LAMBDA.curie('unit_cell_b'),
                   model_uri=LAMBDA.workflowRun__unit_cell_b, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__unit_cell_c = Slot(uri=LAMBDA.unit_cell_c, name="workflowRun__unit_cell_c", curie=LAMBDA.curie('unit_cell_c'),
                   model_uri=LAMBDA.workflowRun__unit_cell_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__unit_cell_alpha = Slot(uri=LAMBDA.unit_cell_alpha, name="workflowRun__unit_cell_alpha", curie=LAMBDA.curie('unit_cell_alpha'),
                   model_uri=LAMBDA.workflowRun__unit_cell_alpha, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__unit_cell_beta = Slot(uri=LAMBDA.unit_cell_beta, name="workflowRun__unit_cell_beta", curie=LAMBDA.curie('unit_cell_beta'),
                   model_uri=LAMBDA.workflowRun__unit_cell_beta, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__unit_cell_gamma = Slot(uri=LAMBDA.unit_cell_gamma, name="workflowRun__unit_cell_gamma", curie=LAMBDA.curie('unit_cell_gamma'),
                   model_uri=LAMBDA.workflowRun__unit_cell_gamma, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__resolution_high = Slot(uri=LAMBDA.resolution_high, name="workflowRun__resolution_high", curie=LAMBDA.curie('resolution_high'),
                   model_uri=LAMBDA.workflowRun__resolution_high, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__resolution_low = Slot(uri=LAMBDA.resolution_low, name="workflowRun__resolution_low", curie=LAMBDA.curie('resolution_low'),
                   model_uri=LAMBDA.workflowRun__resolution_low, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rmerge = Slot(uri=LAMBDA.rmerge, name="workflowRun__rmerge", curie=LAMBDA.curie('rmerge'),
                   model_uri=LAMBDA.workflowRun__rmerge, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rpim = Slot(uri=LAMBDA.rpim, name="workflowRun__rpim", curie=LAMBDA.curie('rpim'),
                   model_uri=LAMBDA.workflowRun__rpim, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__cc_half = Slot(uri=LAMBDA.cc_half, name="workflowRun__cc_half", curie=LAMBDA.curie('cc_half'),
                   model_uri=LAMBDA.workflowRun__cc_half, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__completeness_percent = Slot(uri=LAMBDA.completeness_percent, name="workflowRun__completeness_percent", curie=LAMBDA.curie('completeness_percent'),
                   model_uri=LAMBDA.workflowRun__completeness_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__i_over_sigma = Slot(uri=LAMBDA.i_over_sigma, name="workflowRun__i_over_sigma", curie=LAMBDA.curie('i_over_sigma'),
                   model_uri=LAMBDA.workflowRun__i_over_sigma, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__wilson_b_factor = Slot(uri=LAMBDA.wilson_b_factor, name="workflowRun__wilson_b_factor", curie=LAMBDA.curie('wilson_b_factor'),
                   model_uri=LAMBDA.workflowRun__wilson_b_factor, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__multiplicity = Slot(uri=LAMBDA.multiplicity, name="workflowRun__multiplicity", curie=LAMBDA.curie('multiplicity'),
                   model_uri=LAMBDA.workflowRun__multiplicity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__anomalous_completeness = Slot(uri=LAMBDA.anomalous_completeness, name="workflowRun__anomalous_completeness", curie=LAMBDA.curie('anomalous_completeness'),
                   model_uri=LAMBDA.workflowRun__anomalous_completeness, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__anomalous_multiplicity = Slot(uri=LAMBDA.anomalous_multiplicity, name="workflowRun__anomalous_multiplicity", curie=LAMBDA.curie('anomalous_multiplicity'),
                   model_uri=LAMBDA.workflowRun__anomalous_multiplicity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__cc_anomalous = Slot(uri=LAMBDA.cc_anomalous, name="workflowRun__cc_anomalous", curie=LAMBDA.curie('cc_anomalous'),
                   model_uri=LAMBDA.workflowRun__cc_anomalous, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__r_anomalous = Slot(uri=LAMBDA.r_anomalous, name="workflowRun__r_anomalous", curie=LAMBDA.curie('r_anomalous'),
                   model_uri=LAMBDA.workflowRun__r_anomalous, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__sig_anomalous = Slot(uri=LAMBDA.sig_anomalous, name="workflowRun__sig_anomalous", curie=LAMBDA.curie('sig_anomalous'),
                   model_uri=LAMBDA.workflowRun__sig_anomalous, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__n_total_observations = Slot(uri=LAMBDA.n_total_observations, name="workflowRun__n_total_observations", curie=LAMBDA.curie('n_total_observations'),
                   model_uri=LAMBDA.workflowRun__n_total_observations, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__n_total_unique = Slot(uri=LAMBDA.n_total_unique, name="workflowRun__n_total_unique", curie=LAMBDA.curie('n_total_unique'),
                   model_uri=LAMBDA.workflowRun__n_total_unique, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__ispyb_auto_proc_program_id = Slot(uri=LAMBDA.ispyb_auto_proc_program_id, name="workflowRun__ispyb_auto_proc_program_id", curie=LAMBDA.curie('ispyb_auto_proc_program_id'),
                   model_uri=LAMBDA.workflowRun__ispyb_auto_proc_program_id, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__ispyb_auto_proc_scaling_id = Slot(uri=LAMBDA.ispyb_auto_proc_scaling_id, name="workflowRun__ispyb_auto_proc_scaling_id", curie=LAMBDA.curie('ispyb_auto_proc_scaling_id'),
                   model_uri=LAMBDA.workflowRun__ispyb_auto_proc_scaling_id, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rwork = Slot(uri=LAMBDA.rwork, name="workflowRun__rwork", curie=LAMBDA.curie('rwork'),
                   model_uri=LAMBDA.workflowRun__rwork, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rfree = Slot(uri=LAMBDA.rfree, name="workflowRun__rfree", curie=LAMBDA.curie('rfree'),
                   model_uri=LAMBDA.workflowRun__rfree, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rmsd_bonds = Slot(uri=LAMBDA.rmsd_bonds, name="workflowRun__rmsd_bonds", curie=LAMBDA.curie('rmsd_bonds'),
                   model_uri=LAMBDA.workflowRun__rmsd_bonds, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__rmsd_angles = Slot(uri=LAMBDA.rmsd_angles, name="workflowRun__rmsd_angles", curie=LAMBDA.curie('rmsd_angles'),
                   model_uri=LAMBDA.workflowRun__rmsd_angles, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__ramachandran_favored = Slot(uri=LAMBDA.ramachandran_favored, name="workflowRun__ramachandran_favored", curie=LAMBDA.curie('ramachandran_favored'),
                   model_uri=LAMBDA.workflowRun__ramachandran_favored, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__ramachandran_outliers = Slot(uri=LAMBDA.ramachandran_outliers, name="workflowRun__ramachandran_outliers", curie=LAMBDA.curie('ramachandran_outliers'),
                   model_uri=LAMBDA.workflowRun__ramachandran_outliers, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__clashscore = Slot(uri=LAMBDA.clashscore, name="workflowRun__clashscore", curie=LAMBDA.curie('clashscore'),
                   model_uri=LAMBDA.workflowRun__clashscore, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.workflowRun__processing_notes = Slot(uri=LAMBDA.processing_notes, name="workflowRun__processing_notes", curie=LAMBDA.curie('processing_notes'),
                   model_uri=LAMBDA.workflowRun__processing_notes, domain=None, range=Optional[str])

slots.workflowRun__compute_resources = Slot(uri=LAMBDA.compute_resources, name="workflowRun__compute_resources", curie=LAMBDA.curie('compute_resources'),
                   model_uri=LAMBDA.workflowRun__compute_resources, domain=None, range=Optional[Union[dict, ComputeResources]])

slots.workflowRun__started_at = Slot(uri=LAMBDA.started_at, name="workflowRun__started_at", curie=LAMBDA.curie('started_at'),
                   model_uri=LAMBDA.workflowRun__started_at, domain=None, range=Optional[str])

slots.workflowRun__completed_at = Slot(uri=LAMBDA.completed_at, name="workflowRun__completed_at", curie=LAMBDA.curie('completed_at'),
                   model_uri=LAMBDA.workflowRun__completed_at, domain=None, range=Optional[str])

slots.workflowRun__motion_correction_params = Slot(uri=LAMBDA.motion_correction_params, name="workflowRun__motion_correction_params", curie=LAMBDA.curie('motion_correction_params'),
                   model_uri=LAMBDA.workflowRun__motion_correction_params, domain=None, range=Optional[Union[dict, MotionCorrectionParameters]])

slots.workflowRun__ctf_estimation_params = Slot(uri=LAMBDA.ctf_estimation_params, name="workflowRun__ctf_estimation_params", curie=LAMBDA.curie('ctf_estimation_params'),
                   model_uri=LAMBDA.workflowRun__ctf_estimation_params, domain=None, range=Optional[Union[dict, CTFEstimationParameters]])

slots.workflowRun__particle_picking_params = Slot(uri=LAMBDA.particle_picking_params, name="workflowRun__particle_picking_params", curie=LAMBDA.curie('particle_picking_params'),
                   model_uri=LAMBDA.workflowRun__particle_picking_params, domain=None, range=Optional[Union[dict, ParticlePickingParameters]])

slots.workflowRun__md_simulation_params = Slot(uri=LAMBDA.md_simulation_params, name="workflowRun__md_simulation_params", curie=LAMBDA.curie('md_simulation_params'),
                   model_uri=LAMBDA.workflowRun__md_simulation_params, domain=None, range=Optional[Union[dict, MDSimulationParameters]])

slots.workflowRun__refinement_params = Slot(uri=LAMBDA.refinement_params, name="workflowRun__refinement_params", curie=LAMBDA.curie('refinement_params'),
                   model_uri=LAMBDA.workflowRun__refinement_params, domain=None, range=Optional[Union[dict, RefinementParameters]])

slots.workflowRun__fsc_curve = Slot(uri=LAMBDA.fsc_curve, name="workflowRun__fsc_curve", curie=LAMBDA.curie('fsc_curve'),
                   model_uri=LAMBDA.workflowRun__fsc_curve, domain=None, range=Optional[Union[dict, FSCCurve]])

slots.workflowRun__number_of_particles = Slot(uri=LAMBDA.number_of_particles, name="workflowRun__number_of_particles", curie=LAMBDA.curie('number_of_particles'),
                   model_uri=LAMBDA.workflowRun__number_of_particles, domain=None, range=Optional[int])

slots.workflowRun__output_files = Slot(uri=LAMBDA.output_files, name="workflowRun__output_files", curie=LAMBDA.curie('output_files'),
                   model_uri=LAMBDA.workflowRun__output_files, domain=None, range=Optional[Union[Union[str, DataFileId], list[Union[str, DataFileId]]]])

slots.workflowRun__resolution_shells = Slot(uri=LAMBDA.resolution_shells, name="workflowRun__resolution_shells", curie=LAMBDA.curie('resolution_shells'),
                   model_uri=LAMBDA.workflowRun__resolution_shells, domain=None, range=Optional[Union[Union[dict, ResolutionShell], list[Union[dict, ResolutionShell]]]])

slots.dataFile__file_name = Slot(uri=LAMBDA.file_name, name="dataFile__file_name", curie=LAMBDA.curie('file_name'),
                   model_uri=LAMBDA.dataFile__file_name, domain=None, range=str)

slots.dataFile__file_path = Slot(uri=LAMBDA.file_path, name="dataFile__file_path", curie=LAMBDA.curie('file_path'),
                   model_uri=LAMBDA.dataFile__file_path, domain=None, range=Optional[str])

slots.dataFile__file_format = Slot(uri=LAMBDA.file_format, name="dataFile__file_format", curie=LAMBDA.curie('file_format'),
                   model_uri=LAMBDA.dataFile__file_format, domain=None, range=Union[str, "FileFormatEnum"])

slots.dataFile__file_size_bytes = Slot(uri=LAMBDA.file_size_bytes, name="dataFile__file_size_bytes", curie=LAMBDA.curie('file_size_bytes'),
                   model_uri=LAMBDA.dataFile__file_size_bytes, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataFile__checksum = Slot(uri=LAMBDA.checksum, name="dataFile__checksum", curie=LAMBDA.curie('checksum'),
                   model_uri=LAMBDA.dataFile__checksum, domain=None, range=Optional[str])

slots.dataFile__creation_date = Slot(uri=LAMBDA.creation_date, name="dataFile__creation_date", curie=LAMBDA.curie('creation_date'),
                   model_uri=LAMBDA.dataFile__creation_date, domain=None, range=Optional[str])

slots.dataFile__data_type = Slot(uri=LAMBDA.data_type, name="dataFile__data_type", curie=LAMBDA.curie('data_type'),
                   model_uri=LAMBDA.dataFile__data_type, domain=None, range=Optional[Union[str, "DataTypeEnum"]])

slots.dataFile__storage_uri = Slot(uri=LAMBDA.storage_uri, name="dataFile__storage_uri", curie=LAMBDA.curie('storage_uri'),
                   model_uri=LAMBDA.dataFile__storage_uri, domain=None, range=Optional[str])

slots.dataFile__related_entity = Slot(uri=LAMBDA.related_entity, name="dataFile__related_entity", curie=LAMBDA.curie('related_entity'),
                   model_uri=LAMBDA.dataFile__related_entity, domain=None, range=Optional[str])

slots.dataFile__file_role = Slot(uri=LAMBDA.file_role, name="dataFile__file_role", curie=LAMBDA.curie('file_role'),
                   model_uri=LAMBDA.dataFile__file_role, domain=None, range=Optional[str])

slots.tiltSeries__experiment_id = Slot(uri=LAMBDA.experiment_id, name="tiltSeries__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.tiltSeries__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.tiltSeries__run_name = Slot(uri=LAMBDA.run_name, name="tiltSeries__run_name", curie=LAMBDA.curie('run_name'),
                   model_uri=LAMBDA.tiltSeries__run_name, domain=None, range=Optional[str])

slots.tiltSeries__acquisition = Slot(uri=LAMBDA.acquisition, name="tiltSeries__acquisition", curie=LAMBDA.curie('acquisition'),
                   model_uri=LAMBDA.tiltSeries__acquisition, domain=None, range=Optional[Union[dict, TiltSeriesAcquisition]])

slots.tiltSeries__file_id = Slot(uri=LAMBDA.file_id, name="tiltSeries__file_id", curie=LAMBDA.curie('file_id'),
                   model_uri=LAMBDA.tiltSeries__file_id, domain=None, range=Optional[Union[str, DataFileId]])

slots.tiltSeries__pixel_size = Slot(uri=LAMBDA.pixel_size, name="tiltSeries__pixel_size", curie=LAMBDA.curie('pixel_size'),
                   model_uri=LAMBDA.tiltSeries__pixel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeries__dimensions_x = Slot(uri=LAMBDA.dimensions_x, name="tiltSeries__dimensions_x", curie=LAMBDA.curie('dimensions_x'),
                   model_uri=LAMBDA.tiltSeries__dimensions_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeries__dimensions_y = Slot(uri=LAMBDA.dimensions_y, name="tiltSeries__dimensions_y", curie=LAMBDA.curie('dimensions_y'),
                   model_uri=LAMBDA.tiltSeries__dimensions_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeries__dimensions_z = Slot(uri=LAMBDA.dimensions_z, name="tiltSeries__dimensions_z", curie=LAMBDA.curie('dimensions_z'),
                   model_uri=LAMBDA.tiltSeries__dimensions_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeries__binning_from_frames = Slot(uri=LAMBDA.binning_from_frames, name="tiltSeries__binning_from_frames", curie=LAMBDA.curie('binning_from_frames'),
                   model_uri=LAMBDA.tiltSeries__binning_from_frames, domain=None, range=Optional[float])

slots.tiltSeries__aligned_tilt_series_binning = Slot(uri=LAMBDA.aligned_tilt_series_binning, name="tiltSeries__aligned_tilt_series_binning", curie=LAMBDA.curie('aligned_tilt_series_binning'),
                   model_uri=LAMBDA.tiltSeries__aligned_tilt_series_binning, domain=None, range=Optional[int])

slots.tiltSeries__is_aligned = Slot(uri=LAMBDA.is_aligned, name="tiltSeries__is_aligned", curie=LAMBDA.curie('is_aligned'),
                   model_uri=LAMBDA.tiltSeries__is_aligned, domain=None, range=Optional[Union[bool, Bool]])

slots.tiltSeries__tilt_series_quality = Slot(uri=LAMBDA.tilt_series_quality, name="tiltSeries__tilt_series_quality", curie=LAMBDA.curie('tilt_series_quality'),
                   model_uri=LAMBDA.tiltSeries__tilt_series_quality, domain=None, range=Optional[int])

slots.tiltSeries__microscope_image_corrector = Slot(uri=LAMBDA.microscope_image_corrector, name="tiltSeries__microscope_image_corrector", curie=LAMBDA.curie('microscope_image_corrector'),
                   model_uri=LAMBDA.tiltSeries__microscope_image_corrector, domain=None, range=Optional[str])

slots.tiltSeries__related_empiar_entry = Slot(uri=LAMBDA.related_empiar_entry, name="tiltSeries__related_empiar_entry", curie=LAMBDA.curie('related_empiar_entry'),
                   model_uri=LAMBDA.tiltSeries__related_empiar_entry, domain=None, range=Optional[str],
                   pattern=re.compile(r'^EMPIAR-\d+$'))

slots.tiltSeriesAcquisition__tilting_scheme = Slot(uri=LAMBDA.tilting_scheme, name="tiltSeriesAcquisition__tilting_scheme", curie=LAMBDA.curie('tilting_scheme'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__tilting_scheme, domain=None, range=Optional[Union[str, "TiltingSchemeEnum"]])

slots.tiltSeriesAcquisition__tilt_angle_min = Slot(uri=LAMBDA.tilt_angle_min, name="tiltSeriesAcquisition__tilt_angle_min", curie=LAMBDA.curie('tilt_angle_min'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__tilt_angle_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__tilt_angle_max = Slot(uri=LAMBDA.tilt_angle_max, name="tiltSeriesAcquisition__tilt_angle_max", curie=LAMBDA.curie('tilt_angle_max'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__tilt_angle_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__tilt_angle_increment = Slot(uri=LAMBDA.tilt_angle_increment, name="tiltSeriesAcquisition__tilt_angle_increment", curie=LAMBDA.curie('tilt_angle_increment'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__tilt_angle_increment, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__tilt_axis_angle = Slot(uri=LAMBDA.tilt_axis_angle, name="tiltSeriesAcquisition__tilt_axis_angle", curie=LAMBDA.curie('tilt_axis_angle'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__tilt_axis_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__number_of_tilt_images = Slot(uri=LAMBDA.number_of_tilt_images, name="tiltSeriesAcquisition__number_of_tilt_images", curie=LAMBDA.curie('number_of_tilt_images'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__number_of_tilt_images, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__dose_per_tilt = Slot(uri=LAMBDA.dose_per_tilt, name="tiltSeriesAcquisition__dose_per_tilt", curie=LAMBDA.curie('dose_per_tilt'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__dose_per_tilt, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__total_dose = Slot(uri=LAMBDA.total_dose, name="tiltSeriesAcquisition__total_dose", curie=LAMBDA.curie('total_dose'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__total_dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAcquisition__dual_tilt_axis_rotation = Slot(uri=LAMBDA.dual_tilt_axis_rotation, name="tiltSeriesAcquisition__dual_tilt_axis_rotation", curie=LAMBDA.curie('dual_tilt_axis_rotation'),
                   model_uri=LAMBDA.tiltSeriesAcquisition__dual_tilt_axis_rotation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__tilt_series_id = Slot(uri=LAMBDA.tilt_series_id, name="tiltSeriesAlignment__tilt_series_id", curie=LAMBDA.curie('tilt_series_id'),
                   model_uri=LAMBDA.tiltSeriesAlignment__tilt_series_id, domain=None, range=Union[str, TiltSeriesId])

slots.tiltSeriesAlignment__alignment_type = Slot(uri=LAMBDA.alignment_type, name="tiltSeriesAlignment__alignment_type", curie=LAMBDA.curie('alignment_type'),
                   model_uri=LAMBDA.tiltSeriesAlignment__alignment_type, domain=None, range=Optional[Union[str, "AlignmentTypeEnum"]])

slots.tiltSeriesAlignment__alignment_method = Slot(uri=LAMBDA.alignment_method, name="tiltSeriesAlignment__alignment_method", curie=LAMBDA.curie('alignment_method'),
                   model_uri=LAMBDA.tiltSeriesAlignment__alignment_method, domain=None, range=Optional[Union[str, "AlignmentMethodEnum"]])

slots.tiltSeriesAlignment__software_name = Slot(uri=LAMBDA.software_name, name="tiltSeriesAlignment__software_name", curie=LAMBDA.curie('software_name'),
                   model_uri=LAMBDA.tiltSeriesAlignment__software_name, domain=None, range=Optional[str])

slots.tiltSeriesAlignment__workflow_id = Slot(uri=LAMBDA.workflow_id, name="tiltSeriesAlignment__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.tiltSeriesAlignment__workflow_id, domain=None, range=Optional[Union[str, WorkflowRunId]])

slots.tiltSeriesAlignment__file_ids = Slot(uri=LAMBDA.file_ids, name="tiltSeriesAlignment__file_ids", curie=LAMBDA.curie('file_ids'),
                   model_uri=LAMBDA.tiltSeriesAlignment__file_ids, domain=None, range=Optional[Union[Union[str, DataFileId], list[Union[str, DataFileId]]]])

slots.tiltSeriesAlignment__volume_dimension_x = Slot(uri=LAMBDA.volume_dimension_x, name="tiltSeriesAlignment__volume_dimension_x", curie=LAMBDA.curie('volume_dimension_x'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_dimension_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__volume_dimension_y = Slot(uri=LAMBDA.volume_dimension_y, name="tiltSeriesAlignment__volume_dimension_y", curie=LAMBDA.curie('volume_dimension_y'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_dimension_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__volume_dimension_z = Slot(uri=LAMBDA.volume_dimension_z, name="tiltSeriesAlignment__volume_dimension_z", curie=LAMBDA.curie('volume_dimension_z'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_dimension_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__volume_offset_x = Slot(uri=LAMBDA.volume_offset_x, name="tiltSeriesAlignment__volume_offset_x", curie=LAMBDA.curie('volume_offset_x'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_offset_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__volume_offset_y = Slot(uri=LAMBDA.volume_offset_y, name="tiltSeriesAlignment__volume_offset_y", curie=LAMBDA.curie('volume_offset_y'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_offset_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__volume_offset_z = Slot(uri=LAMBDA.volume_offset_z, name="tiltSeriesAlignment__volume_offset_z", curie=LAMBDA.curie('volume_offset_z'),
                   model_uri=LAMBDA.tiltSeriesAlignment__volume_offset_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__x_rotation_offset = Slot(uri=LAMBDA.x_rotation_offset, name="tiltSeriesAlignment__x_rotation_offset", curie=LAMBDA.curie('x_rotation_offset'),
                   model_uri=LAMBDA.tiltSeriesAlignment__x_rotation_offset, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__tilt_offset = Slot(uri=LAMBDA.tilt_offset, name="tiltSeriesAlignment__tilt_offset", curie=LAMBDA.curie('tilt_offset'),
                   model_uri=LAMBDA.tiltSeriesAlignment__tilt_offset, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignment__affine_transformation_matrix = Slot(uri=LAMBDA.affine_transformation_matrix, name="tiltSeriesAlignment__affine_transformation_matrix", curie=LAMBDA.curie('affine_transformation_matrix'),
                   model_uri=LAMBDA.tiltSeriesAlignment__affine_transformation_matrix, domain=None, range=Optional[Union[dict, Matrix4x4]])

slots.tiltSeriesAlignmentParameters__alignment_id = Slot(uri=LAMBDA.alignment_id, name="tiltSeriesAlignmentParameters__alignment_id", curie=LAMBDA.curie('alignment_id'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__alignment_id, domain=None, range=Union[str, TiltSeriesAlignmentId])

slots.tiltSeriesAlignmentParameters__tilt_index = Slot(uri=LAMBDA.tilt_index, name="tiltSeriesAlignmentParameters__tilt_index", curie=LAMBDA.curie('tilt_index'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__tilt_index, domain=None, range=int)

slots.tiltSeriesAlignmentParameters__x_offset = Slot(uri=LAMBDA.x_offset, name="tiltSeriesAlignmentParameters__x_offset", curie=LAMBDA.curie('x_offset'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__x_offset, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignmentParameters__y_offset = Slot(uri=LAMBDA.y_offset, name="tiltSeriesAlignmentParameters__y_offset", curie=LAMBDA.curie('y_offset'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__y_offset, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignmentParameters__in_plane_rotation = Slot(uri=LAMBDA.in_plane_rotation, name="tiltSeriesAlignmentParameters__in_plane_rotation", curie=LAMBDA.curie('in_plane_rotation'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__in_plane_rotation, domain=None, range=Optional[Union[dict, Matrix2x2]])

slots.tiltSeriesAlignmentParameters__volume_x_rotation = Slot(uri=LAMBDA.volume_x_rotation, name="tiltSeriesAlignmentParameters__volume_x_rotation", curie=LAMBDA.curie('volume_x_rotation'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__volume_x_rotation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tiltSeriesAlignmentParameters__alignment_tilt_angle = Slot(uri=LAMBDA.alignment_tilt_angle, name="tiltSeriesAlignmentParameters__alignment_tilt_angle", curie=LAMBDA.curie('alignment_tilt_angle'),
                   model_uri=LAMBDA.tiltSeriesAlignmentParameters__alignment_tilt_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.matrix4x4__m11 = Slot(uri=LAMBDA.m11, name="matrix4x4__m11", curie=LAMBDA.curie('m11'),
                   model_uri=LAMBDA.matrix4x4__m11, domain=None, range=float)

slots.matrix4x4__m12 = Slot(uri=LAMBDA.m12, name="matrix4x4__m12", curie=LAMBDA.curie('m12'),
                   model_uri=LAMBDA.matrix4x4__m12, domain=None, range=float)

slots.matrix4x4__m13 = Slot(uri=LAMBDA.m13, name="matrix4x4__m13", curie=LAMBDA.curie('m13'),
                   model_uri=LAMBDA.matrix4x4__m13, domain=None, range=float)

slots.matrix4x4__m14 = Slot(uri=LAMBDA.m14, name="matrix4x4__m14", curie=LAMBDA.curie('m14'),
                   model_uri=LAMBDA.matrix4x4__m14, domain=None, range=float)

slots.matrix4x4__m21 = Slot(uri=LAMBDA.m21, name="matrix4x4__m21", curie=LAMBDA.curie('m21'),
                   model_uri=LAMBDA.matrix4x4__m21, domain=None, range=float)

slots.matrix4x4__m22 = Slot(uri=LAMBDA.m22, name="matrix4x4__m22", curie=LAMBDA.curie('m22'),
                   model_uri=LAMBDA.matrix4x4__m22, domain=None, range=float)

slots.matrix4x4__m23 = Slot(uri=LAMBDA.m23, name="matrix4x4__m23", curie=LAMBDA.curie('m23'),
                   model_uri=LAMBDA.matrix4x4__m23, domain=None, range=float)

slots.matrix4x4__m24 = Slot(uri=LAMBDA.m24, name="matrix4x4__m24", curie=LAMBDA.curie('m24'),
                   model_uri=LAMBDA.matrix4x4__m24, domain=None, range=float)

slots.matrix4x4__m31 = Slot(uri=LAMBDA.m31, name="matrix4x4__m31", curie=LAMBDA.curie('m31'),
                   model_uri=LAMBDA.matrix4x4__m31, domain=None, range=float)

slots.matrix4x4__m32 = Slot(uri=LAMBDA.m32, name="matrix4x4__m32", curie=LAMBDA.curie('m32'),
                   model_uri=LAMBDA.matrix4x4__m32, domain=None, range=float)

slots.matrix4x4__m33 = Slot(uri=LAMBDA.m33, name="matrix4x4__m33", curie=LAMBDA.curie('m33'),
                   model_uri=LAMBDA.matrix4x4__m33, domain=None, range=float)

slots.matrix4x4__m34 = Slot(uri=LAMBDA.m34, name="matrix4x4__m34", curie=LAMBDA.curie('m34'),
                   model_uri=LAMBDA.matrix4x4__m34, domain=None, range=float)

slots.matrix4x4__m41 = Slot(uri=LAMBDA.m41, name="matrix4x4__m41", curie=LAMBDA.curie('m41'),
                   model_uri=LAMBDA.matrix4x4__m41, domain=None, range=float)

slots.matrix4x4__m42 = Slot(uri=LAMBDA.m42, name="matrix4x4__m42", curie=LAMBDA.curie('m42'),
                   model_uri=LAMBDA.matrix4x4__m42, domain=None, range=float)

slots.matrix4x4__m43 = Slot(uri=LAMBDA.m43, name="matrix4x4__m43", curie=LAMBDA.curie('m43'),
                   model_uri=LAMBDA.matrix4x4__m43, domain=None, range=float)

slots.matrix4x4__m44 = Slot(uri=LAMBDA.m44, name="matrix4x4__m44", curie=LAMBDA.curie('m44'),
                   model_uri=LAMBDA.matrix4x4__m44, domain=None, range=float)

slots.matrix2x2__m11 = Slot(uri=LAMBDA.m11, name="matrix2x2__m11", curie=LAMBDA.curie('m11'),
                   model_uri=LAMBDA.matrix2x2__m11, domain=None, range=float)

slots.matrix2x2__m12 = Slot(uri=LAMBDA.m12, name="matrix2x2__m12", curie=LAMBDA.curie('m12'),
                   model_uri=LAMBDA.matrix2x2__m12, domain=None, range=float)

slots.matrix2x2__m21 = Slot(uri=LAMBDA.m21, name="matrix2x2__m21", curie=LAMBDA.curie('m21'),
                   model_uri=LAMBDA.matrix2x2__m21, domain=None, range=float)

slots.matrix2x2__m22 = Slot(uri=LAMBDA.m22, name="matrix2x2__m22", curie=LAMBDA.curie('m22'),
                   model_uri=LAMBDA.matrix2x2__m22, domain=None, range=float)

slots.image__file_name = Slot(uri=LAMBDA.file_name, name="image__file_name", curie=LAMBDA.curie('file_name'),
                   model_uri=LAMBDA.image__file_name, domain=None, range=str)

slots.image__acquisition_date = Slot(uri=LAMBDA.acquisition_date, name="image__acquisition_date", curie=LAMBDA.curie('acquisition_date'),
                   model_uri=LAMBDA.image__acquisition_date, domain=None, range=Optional[str])

slots.image__pixel_size = Slot(uri=LAMBDA.pixel_size, name="image__pixel_size", curie=LAMBDA.curie('pixel_size'),
                   model_uri=LAMBDA.image__pixel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image__dimensions_x = Slot(uri=LAMBDA.dimensions_x, name="image__dimensions_x", curie=LAMBDA.curie('dimensions_x'),
                   model_uri=LAMBDA.image__dimensions_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image__dimensions_y = Slot(uri=LAMBDA.dimensions_y, name="image__dimensions_y", curie=LAMBDA.curie('dimensions_y'),
                   model_uri=LAMBDA.image__dimensions_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image__exposure_time = Slot(uri=LAMBDA.exposure_time, name="image__exposure_time", curie=LAMBDA.curie('exposure_time'),
                   model_uri=LAMBDA.image__exposure_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image__dose = Slot(uri=LAMBDA.dose, name="image__dose", curie=LAMBDA.curie('dose'),
                   model_uri=LAMBDA.image__dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image2D__defocus = Slot(uri=LAMBDA.defocus, name="image2D__defocus", curie=LAMBDA.curie('defocus'),
                   model_uri=LAMBDA.image2D__defocus, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image2D__astigmatism = Slot(uri=LAMBDA.astigmatism, name="image2D__astigmatism", curie=LAMBDA.curie('astigmatism'),
                   model_uri=LAMBDA.image2D__astigmatism, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image2D__tilt_series_id = Slot(uri=LAMBDA.tilt_series_id, name="image2D__tilt_series_id", curie=LAMBDA.curie('tilt_series_id'),
                   model_uri=LAMBDA.image2D__tilt_series_id, domain=None, range=Optional[Union[str, TiltSeriesId]])

slots.image2D__tilt_angle = Slot(uri=LAMBDA.tilt_angle, name="image2D__tilt_angle", curie=LAMBDA.curie('tilt_angle'),
                   model_uri=LAMBDA.image2D__tilt_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image2D__tilt_index = Slot(uri=LAMBDA.tilt_index, name="image2D__tilt_index", curie=LAMBDA.curie('tilt_index'),
                   model_uri=LAMBDA.image2D__tilt_index, domain=None, range=Optional[int])

slots.image2D__acquisition_order = Slot(uri=LAMBDA.acquisition_order, name="image2D__acquisition_order", curie=LAMBDA.curie('acquisition_order'),
                   model_uri=LAMBDA.image2D__acquisition_order, domain=None, range=Optional[int])

slots.image2D__accumulated_dose = Slot(uri=LAMBDA.accumulated_dose, name="image2D__accumulated_dose", curie=LAMBDA.curie('accumulated_dose'),
                   model_uri=LAMBDA.image2D__accumulated_dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image3D__dimensions_z = Slot(uri=LAMBDA.dimensions_z, name="image3D__dimensions_z", curie=LAMBDA.curie('dimensions_z'),
                   model_uri=LAMBDA.image3D__dimensions_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image3D__voxel_size = Slot(uri=LAMBDA.voxel_size, name="image3D__voxel_size", curie=LAMBDA.curie('voxel_size'),
                   model_uri=LAMBDA.image3D__voxel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.image3D__reconstruction_method = Slot(uri=LAMBDA.reconstruction_method, name="image3D__reconstruction_method", curie=LAMBDA.curie('reconstruction_method'),
                   model_uri=LAMBDA.image3D__reconstruction_method, domain=None, range=Optional[str])

slots.movie__frames = Slot(uri=LAMBDA.frames, name="movie__frames", curie=LAMBDA.curie('frames'),
                   model_uri=LAMBDA.movie__frames, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__super_resolution = Slot(uri=LAMBDA.super_resolution, name="movie__super_resolution", curie=LAMBDA.curie('super_resolution'),
                   model_uri=LAMBDA.movie__super_resolution, domain=None, range=Optional[Union[bool, Bool]])

slots.movie__pixel_size_unbinned = Slot(uri=LAMBDA.pixel_size_unbinned, name="movie__pixel_size_unbinned", curie=LAMBDA.curie('pixel_size_unbinned'),
                   model_uri=LAMBDA.movie__pixel_size_unbinned, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__timestamp = Slot(uri=LAMBDA.timestamp, name="movie__timestamp", curie=LAMBDA.curie('timestamp'),
                   model_uri=LAMBDA.movie__timestamp, domain=None, range=Optional[str])

slots.movie__stage_position_x = Slot(uri=LAMBDA.stage_position_x, name="movie__stage_position_x", curie=LAMBDA.curie('stage_position_x'),
                   model_uri=LAMBDA.movie__stage_position_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__stage_position_y = Slot(uri=LAMBDA.stage_position_y, name="movie__stage_position_y", curie=LAMBDA.curie('stage_position_y'),
                   model_uri=LAMBDA.movie__stage_position_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__stage_position_z = Slot(uri=LAMBDA.stage_position_z, name="movie__stage_position_z", curie=LAMBDA.curie('stage_position_z'),
                   model_uri=LAMBDA.movie__stage_position_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__nominal_defocus = Slot(uri=LAMBDA.nominal_defocus, name="movie__nominal_defocus", curie=LAMBDA.curie('nominal_defocus'),
                   model_uri=LAMBDA.movie__nominal_defocus, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__dose_per_frame = Slot(uri=LAMBDA.dose_per_frame, name="movie__dose_per_frame", curie=LAMBDA.curie('dose_per_frame'),
                   model_uri=LAMBDA.movie__dose_per_frame, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__beam_shift_x = Slot(uri=LAMBDA.beam_shift_x, name="movie__beam_shift_x", curie=LAMBDA.curie('beam_shift_x'),
                   model_uri=LAMBDA.movie__beam_shift_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__beam_shift_y = Slot(uri=LAMBDA.beam_shift_y, name="movie__beam_shift_y", curie=LAMBDA.curie('beam_shift_y'),
                   model_uri=LAMBDA.movie__beam_shift_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__ice_thickness_estimate = Slot(uri=LAMBDA.ice_thickness_estimate, name="movie__ice_thickness_estimate", curie=LAMBDA.curie('ice_thickness_estimate'),
                   model_uri=LAMBDA.movie__ice_thickness_estimate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.movie__grid_square_id = Slot(uri=LAMBDA.grid_square_id, name="movie__grid_square_id", curie=LAMBDA.curie('grid_square_id'),
                   model_uri=LAMBDA.movie__grid_square_id, domain=None, range=Optional[str])

slots.movie__hole_id = Slot(uri=LAMBDA.hole_id, name="movie__hole_id", curie=LAMBDA.curie('hole_id'),
                   model_uri=LAMBDA.movie__hole_id, domain=None, range=Optional[str])

slots.movie__acquisition_group = Slot(uri=LAMBDA.acquisition_group, name="movie__acquisition_group", curie=LAMBDA.curie('acquisition_group'),
                   model_uri=LAMBDA.movie__acquisition_group, domain=None, range=Optional[str])

slots.micrograph__dose = Slot(uri=LAMBDA.dose, name="micrograph__dose", curie=LAMBDA.curie('dose'),
                   model_uri=LAMBDA.micrograph__dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__origin_movie_id = Slot(uri=LAMBDA.origin_movie_id, name="micrograph__origin_movie_id", curie=LAMBDA.curie('origin_movie_id'),
                   model_uri=LAMBDA.micrograph__origin_movie_id, domain=None, range=Optional[str])

slots.micrograph__defocus_u = Slot(uri=LAMBDA.defocus_u, name="micrograph__defocus_u", curie=LAMBDA.curie('defocus_u'),
                   model_uri=LAMBDA.micrograph__defocus_u, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__defocus_v = Slot(uri=LAMBDA.defocus_v, name="micrograph__defocus_v", curie=LAMBDA.curie('defocus_v'),
                   model_uri=LAMBDA.micrograph__defocus_v, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__astigmatism_angle = Slot(uri=LAMBDA.astigmatism_angle, name="micrograph__astigmatism_angle", curie=LAMBDA.curie('astigmatism_angle'),
                   model_uri=LAMBDA.micrograph__astigmatism_angle, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__resolution_fit_limit = Slot(uri=LAMBDA.resolution_fit_limit, name="micrograph__resolution_fit_limit", curie=LAMBDA.curie('resolution_fit_limit'),
                   model_uri=LAMBDA.micrograph__resolution_fit_limit, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__ctf_quality_score = Slot(uri=LAMBDA.ctf_quality_score, name="micrograph__ctf_quality_score", curie=LAMBDA.curie('ctf_quality_score'),
                   model_uri=LAMBDA.micrograph__ctf_quality_score, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.micrograph__phase_shift = Slot(uri=LAMBDA.phase_shift, name="micrograph__phase_shift", curie=LAMBDA.curie('phase_shift'),
                   model_uri=LAMBDA.micrograph__phase_shift, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tomogram__tilt_series_id = Slot(uri=LAMBDA.tilt_series_id, name="tomogram__tilt_series_id", curie=LAMBDA.curie('tilt_series_id'),
                   model_uri=LAMBDA.tomogram__tilt_series_id, domain=None, range=Optional[Union[str, TiltSeriesId]])

slots.tomogram__alignment_id = Slot(uri=LAMBDA.alignment_id, name="tomogram__alignment_id", curie=LAMBDA.curie('alignment_id'),
                   model_uri=LAMBDA.tomogram__alignment_id, domain=None, range=Optional[Union[str, TiltSeriesAlignmentId]])

slots.tomogram__reconstruction_method = Slot(uri=LAMBDA.reconstruction_method, name="tomogram__reconstruction_method", curie=LAMBDA.curie('reconstruction_method'),
                   model_uri=LAMBDA.tomogram__reconstruction_method, domain=None, range=Optional[Union[str, "TomogramReconstructionMethodEnum"]])

slots.tomogram__reconstruction_software = Slot(uri=LAMBDA.reconstruction_software, name="tomogram__reconstruction_software", curie=LAMBDA.curie('reconstruction_software'),
                   model_uri=LAMBDA.tomogram__reconstruction_software, domain=None, range=Optional[str])

slots.tomogram__fiducial_alignment_status = Slot(uri=LAMBDA.fiducial_alignment_status, name="tomogram__fiducial_alignment_status", curie=LAMBDA.curie('fiducial_alignment_status'),
                   model_uri=LAMBDA.tomogram__fiducial_alignment_status, domain=None, range=Optional[Union[str, "FiducialAlignmentStatusEnum"]])

slots.tomogram__processing = Slot(uri=LAMBDA.processing, name="tomogram__processing", curie=LAMBDA.curie('processing'),
                   model_uri=LAMBDA.tomogram__processing, domain=None, range=Optional[Union[str, "TomogramProcessingEnum"]])

slots.tomogram__processing_software = Slot(uri=LAMBDA.processing_software, name="tomogram__processing_software", curie=LAMBDA.curie('processing_software'),
                   model_uri=LAMBDA.tomogram__processing_software, domain=None, range=Optional[str])

slots.tomogram__ctf_corrected = Slot(uri=LAMBDA.ctf_corrected, name="tomogram__ctf_corrected", curie=LAMBDA.curie('ctf_corrected'),
                   model_uri=LAMBDA.tomogram__ctf_corrected, domain=None, range=Optional[Union[bool, Bool]])

slots.tomogram__offset_x = Slot(uri=LAMBDA.offset_x, name="tomogram__offset_x", curie=LAMBDA.curie('offset_x'),
                   model_uri=LAMBDA.tomogram__offset_x, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tomogram__offset_y = Slot(uri=LAMBDA.offset_y, name="tomogram__offset_y", curie=LAMBDA.curie('offset_y'),
                   model_uri=LAMBDA.tomogram__offset_y, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tomogram__offset_z = Slot(uri=LAMBDA.offset_z, name="tomogram__offset_z", curie=LAMBDA.curie('offset_z'),
                   model_uri=LAMBDA.tomogram__offset_z, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.tomogram__is_author_submitted = Slot(uri=LAMBDA.is_author_submitted, name="tomogram__is_author_submitted", curie=LAMBDA.curie('is_author_submitted'),
                   model_uri=LAMBDA.tomogram__is_author_submitted, domain=None, range=Optional[Union[bool, Bool]])

slots.fTIRImage__wavenumber_min = Slot(uri=LAMBDA.wavenumber_min, name="fTIRImage__wavenumber_min", curie=LAMBDA.curie('wavenumber_min'),
                   model_uri=LAMBDA.fTIRImage__wavenumber_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fTIRImage__wavenumber_max = Slot(uri=LAMBDA.wavenumber_max, name="fTIRImage__wavenumber_max", curie=LAMBDA.curie('wavenumber_max'),
                   model_uri=LAMBDA.fTIRImage__wavenumber_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fTIRImage__spectral_resolution = Slot(uri=LAMBDA.spectral_resolution, name="fTIRImage__spectral_resolution", curie=LAMBDA.curie('spectral_resolution'),
                   model_uri=LAMBDA.fTIRImage__spectral_resolution, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fTIRImage__number_of_scans = Slot(uri=LAMBDA.number_of_scans, name="fTIRImage__number_of_scans", curie=LAMBDA.curie('number_of_scans'),
                   model_uri=LAMBDA.fTIRImage__number_of_scans, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fTIRImage__apodization_function = Slot(uri=LAMBDA.apodization_function, name="fTIRImage__apodization_function", curie=LAMBDA.curie('apodization_function'),
                   model_uri=LAMBDA.fTIRImage__apodization_function, domain=None, range=Optional[str])

slots.fTIRImage__molecular_signatures = Slot(uri=LAMBDA.molecular_signatures, name="fTIRImage__molecular_signatures", curie=LAMBDA.curie('molecular_signatures'),
                   model_uri=LAMBDA.fTIRImage__molecular_signatures, domain=None, range=Optional[Union[str, list[str]]])

slots.fTIRImage__background_correction = Slot(uri=LAMBDA.background_correction, name="fTIRImage__background_correction", curie=LAMBDA.curie('background_correction'),
                   model_uri=LAMBDA.fTIRImage__background_correction, domain=None, range=Optional[str])

slots.fluorescenceImage__excitation_wavelength = Slot(uri=LAMBDA.excitation_wavelength, name="fluorescenceImage__excitation_wavelength", curie=LAMBDA.curie('excitation_wavelength'),
                   model_uri=LAMBDA.fluorescenceImage__excitation_wavelength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fluorescenceImage__emission_wavelength = Slot(uri=LAMBDA.emission_wavelength, name="fluorescenceImage__emission_wavelength", curie=LAMBDA.curie('emission_wavelength'),
                   model_uri=LAMBDA.fluorescenceImage__emission_wavelength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fluorescenceImage__excitation_filter = Slot(uri=LAMBDA.excitation_filter, name="fluorescenceImage__excitation_filter", curie=LAMBDA.curie('excitation_filter'),
                   model_uri=LAMBDA.fluorescenceImage__excitation_filter, domain=None, range=Optional[str])

slots.fluorescenceImage__emission_filter = Slot(uri=LAMBDA.emission_filter, name="fluorescenceImage__emission_filter", curie=LAMBDA.curie('emission_filter'),
                   model_uri=LAMBDA.fluorescenceImage__emission_filter, domain=None, range=Optional[str])

slots.fluorescenceImage__fluorophore = Slot(uri=LAMBDA.fluorophore, name="fluorescenceImage__fluorophore", curie=LAMBDA.curie('fluorophore'),
                   model_uri=LAMBDA.fluorescenceImage__fluorophore, domain=None, range=Optional[str])

slots.fluorescenceImage__channel_name = Slot(uri=LAMBDA.channel_name, name="fluorescenceImage__channel_name", curie=LAMBDA.curie('channel_name'),
                   model_uri=LAMBDA.fluorescenceImage__channel_name, domain=None, range=Optional[str])

slots.fluorescenceImage__laser_power = Slot(uri=LAMBDA.laser_power, name="fluorescenceImage__laser_power", curie=LAMBDA.curie('laser_power'),
                   model_uri=LAMBDA.fluorescenceImage__laser_power, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fluorescenceImage__pinhole_size = Slot(uri=LAMBDA.pinhole_size, name="fluorescenceImage__pinhole_size", curie=LAMBDA.curie('pinhole_size'),
                   model_uri=LAMBDA.fluorescenceImage__pinhole_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fluorescenceImage__quantum_yield = Slot(uri=LAMBDA.quantum_yield, name="fluorescenceImage__quantum_yield", curie=LAMBDA.curie('quantum_yield'),
                   model_uri=LAMBDA.fluorescenceImage__quantum_yield, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.opticalImage__illumination_type = Slot(uri=LAMBDA.illumination_type, name="opticalImage__illumination_type", curie=LAMBDA.curie('illumination_type'),
                   model_uri=LAMBDA.opticalImage__illumination_type, domain=None, range=Optional[Union[str, "IlluminationTypeEnum"]])

slots.opticalImage__magnification = Slot(uri=LAMBDA.magnification, name="opticalImage__magnification", curie=LAMBDA.curie('magnification'),
                   model_uri=LAMBDA.opticalImage__magnification, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.opticalImage__numerical_aperture = Slot(uri=LAMBDA.numerical_aperture, name="opticalImage__numerical_aperture", curie=LAMBDA.curie('numerical_aperture'),
                   model_uri=LAMBDA.opticalImage__numerical_aperture, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.opticalImage__color_channels = Slot(uri=LAMBDA.color_channels, name="opticalImage__color_channels", curie=LAMBDA.curie('color_channels'),
                   model_uri=LAMBDA.opticalImage__color_channels, domain=None, range=Optional[Union[str, list[str]]])

slots.opticalImage__white_balance = Slot(uri=LAMBDA.white_balance, name="opticalImage__white_balance", curie=LAMBDA.curie('white_balance'),
                   model_uri=LAMBDA.opticalImage__white_balance, domain=None, range=Optional[str])

slots.opticalImage__contrast_method = Slot(uri=LAMBDA.contrast_method, name="opticalImage__contrast_method", curie=LAMBDA.curie('contrast_method'),
                   model_uri=LAMBDA.opticalImage__contrast_method, domain=None, range=Optional[str])

slots.xRFImage__beam_energy = Slot(uri=LAMBDA.beam_energy, name="xRFImage__beam_energy", curie=LAMBDA.curie('beam_energy'),
                   model_uri=LAMBDA.xRFImage__beam_energy, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRFImage__beam_size = Slot(uri=LAMBDA.beam_size, name="xRFImage__beam_size", curie=LAMBDA.curie('beam_size'),
                   model_uri=LAMBDA.xRFImage__beam_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRFImage__dwell_time = Slot(uri=LAMBDA.dwell_time, name="xRFImage__dwell_time", curie=LAMBDA.curie('dwell_time'),
                   model_uri=LAMBDA.xRFImage__dwell_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRFImage__elements_measured = Slot(uri=LAMBDA.elements_measured, name="xRFImage__elements_measured", curie=LAMBDA.curie('elements_measured'),
                   model_uri=LAMBDA.xRFImage__elements_measured, domain=None, range=Optional[Union[str, list[str]]])

slots.xRFImage__source_type = Slot(uri=LAMBDA.source_type, name="xRFImage__source_type", curie=LAMBDA.curie('source_type'),
                   model_uri=LAMBDA.xRFImage__source_type, domain=None, range=Optional[Union[str, "XRaySourceTypeEnum"]])

slots.xRFImage__detector_technology = Slot(uri=LAMBDA.detector_technology, name="xRFImage__detector_technology", curie=LAMBDA.curie('detector_technology'),
                   model_uri=LAMBDA.xRFImage__detector_technology, domain=None, range=Optional[Union[str, "DetectorTechnologyEnum"]])

slots.xRFImage__detector_model = Slot(uri=LAMBDA.detector_model, name="xRFImage__detector_model", curie=LAMBDA.curie('detector_model'),
                   model_uri=LAMBDA.xRFImage__detector_model, domain=None, range=Optional[str])

slots.xRFImage__flux = Slot(uri=LAMBDA.flux, name="xRFImage__flux", curie=LAMBDA.curie('flux'),
                   model_uri=LAMBDA.xRFImage__flux, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRFImage__calibration_standard = Slot(uri=LAMBDA.calibration_standard, name="xRFImage__calibration_standard", curie=LAMBDA.curie('calibration_standard'),
                   model_uri=LAMBDA.xRFImage__calibration_standard, domain=None, range=Optional[str])

slots.imageFeature__terms = Slot(uri=LAMBDA.terms, name="imageFeature__terms", curie=LAMBDA.curie('terms'),
                   model_uri=LAMBDA.imageFeature__terms, domain=None, range=Optional[Union[dict[Union[str, OntologyTermId], Union[dict, OntologyTerm]], list[Union[dict, OntologyTerm]]]])

slots.spatialAnnotation__annotated_object = Slot(uri=LAMBDA.annotated_object, name="spatialAnnotation__annotated_object", curie=LAMBDA.curie('annotated_object'),
                   model_uri=LAMBDA.spatialAnnotation__annotated_object, domain=None, range=Optional[Union[str, OntologyTermId]])

slots.spatialAnnotation__object_name = Slot(uri=LAMBDA.object_name, name="spatialAnnotation__object_name", curie=LAMBDA.curie('object_name'),
                   model_uri=LAMBDA.spatialAnnotation__object_name, domain=None, range=str)

slots.spatialAnnotation__object_description = Slot(uri=LAMBDA.object_description, name="spatialAnnotation__object_description", curie=LAMBDA.curie('object_description'),
                   model_uri=LAMBDA.spatialAnnotation__object_description, domain=None, range=Optional[str])

slots.spatialAnnotation__object_state = Slot(uri=LAMBDA.object_state, name="spatialAnnotation__object_state", curie=LAMBDA.curie('object_state'),
                   model_uri=LAMBDA.spatialAnnotation__object_state, domain=None, range=Optional[str])

slots.spatialAnnotation__object_count = Slot(uri=LAMBDA.object_count, name="spatialAnnotation__object_count", curie=LAMBDA.curie('object_count'),
                   model_uri=LAMBDA.spatialAnnotation__object_count, domain=None, range=Optional[int])

slots.spatialAnnotation__sample_component_id = Slot(uri=LAMBDA.sample_component_id, name="spatialAnnotation__sample_component_id", curie=LAMBDA.curie('sample_component_id'),
                   model_uri=LAMBDA.spatialAnnotation__sample_component_id, domain=None, range=Optional[Union[str, SampleComponentId]])

slots.spatialAnnotation__method_type = Slot(uri=LAMBDA.method_type, name="spatialAnnotation__method_type", curie=LAMBDA.curie('method_type'),
                   model_uri=LAMBDA.spatialAnnotation__method_type, domain=None, range=Optional[Union[str, "AnnotationMethodTypeEnum"]])

slots.spatialAnnotation__method_description = Slot(uri=LAMBDA.method_description, name="spatialAnnotation__method_description", curie=LAMBDA.curie('method_description'),
                   model_uri=LAMBDA.spatialAnnotation__method_description, domain=None, range=Optional[str])

slots.spatialAnnotation__software_name = Slot(uri=LAMBDA.software_name, name="spatialAnnotation__software_name", curie=LAMBDA.curie('software_name'),
                   model_uri=LAMBDA.spatialAnnotation__software_name, domain=None, range=Optional[str])

slots.spatialAnnotation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="spatialAnnotation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.spatialAnnotation__workflow_id, domain=None, range=Optional[Union[str, WorkflowRunId]])

slots.spatialAnnotation__method_links = Slot(uri=LAMBDA.method_links, name="spatialAnnotation__method_links", curie=LAMBDA.curie('method_links'),
                   model_uri=LAMBDA.spatialAnnotation__method_links, domain=None, range=Optional[Union[Union[dict, AnnotationMethodLink], list[Union[dict, AnnotationMethodLink]]]])

slots.spatialAnnotation__ground_truth_status = Slot(uri=LAMBDA.ground_truth_status, name="spatialAnnotation__ground_truth_status", curie=LAMBDA.curie('ground_truth_status'),
                   model_uri=LAMBDA.spatialAnnotation__ground_truth_status, domain=None, range=Optional[Union[bool, Bool]])

slots.spatialAnnotation__confidence_precision = Slot(uri=LAMBDA.confidence_precision, name="spatialAnnotation__confidence_precision", curie=LAMBDA.curie('confidence_precision'),
                   model_uri=LAMBDA.spatialAnnotation__confidence_precision, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.spatialAnnotation__confidence_recall = Slot(uri=LAMBDA.confidence_recall, name="spatialAnnotation__confidence_recall", curie=LAMBDA.curie('confidence_recall'),
                   model_uri=LAMBDA.spatialAnnotation__confidence_recall, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.spatialAnnotation__ground_truth_used = Slot(uri=LAMBDA.ground_truth_used, name="spatialAnnotation__ground_truth_used", curie=LAMBDA.curie('ground_truth_used'),
                   model_uri=LAMBDA.spatialAnnotation__ground_truth_used, domain=None, range=Optional[str])

slots.spatialAnnotation__annotation_version = Slot(uri=LAMBDA.annotation_version, name="spatialAnnotation__annotation_version", curie=LAMBDA.curie('annotation_version'),
                   model_uri=LAMBDA.spatialAnnotation__annotation_version, domain=None, range=Optional[str])

slots.annotationMethodLink__link_url = Slot(uri=LAMBDA.link_url, name="annotationMethodLink__link_url", curie=LAMBDA.curie('link_url'),
                   model_uri=LAMBDA.annotationMethodLink__link_url, domain=None, range=Union[str, URI])

slots.annotationMethodLink__link_type = Slot(uri=LAMBDA.link_type, name="annotationMethodLink__link_type", curie=LAMBDA.curie('link_type'),
                   model_uri=LAMBDA.annotationMethodLink__link_type, domain=None, range=Optional[Union[str, "AnnotationMethodLinkTypeEnum"]])

slots.annotationMethodLink__link_name = Slot(uri=LAMBDA.link_name, name="annotationMethodLink__link_name", curie=LAMBDA.curie('link_name'),
                   model_uri=LAMBDA.annotationMethodLink__link_name, domain=None, range=Optional[str])

slots.annotationShape__annotation_id = Slot(uri=LAMBDA.annotation_id, name="annotationShape__annotation_id", curie=LAMBDA.curie('annotation_id'),
                   model_uri=LAMBDA.annotationShape__annotation_id, domain=None, range=Union[str, SpatialAnnotationId])

slots.annotationShape__shape_type = Slot(uri=LAMBDA.shape_type, name="annotationShape__shape_type", curie=LAMBDA.curie('shape_type'),
                   model_uri=LAMBDA.annotationShape__shape_type, domain=None, range=Union[str, "AnnotationShapeTypeEnum"])

slots.ontologyTerm__terms = Slot(uri=LAMBDA.terms, name="ontologyTerm__terms", curie=LAMBDA.curie('terms'),
                   model_uri=LAMBDA.ontologyTerm__terms, domain=None, range=Optional[Union[dict[Union[str, OntologyTermId], Union[dict, OntologyTerm]], list[Union[dict, OntologyTerm]]]])

slots.ontologyTerm__label = Slot(uri=LAMBDA.label, name="ontologyTerm__label", curie=LAMBDA.curie('label'),
                   model_uri=LAMBDA.ontologyTerm__label, domain=None, range=Optional[str])

slots.ontologyTerm__definition = Slot(uri=LAMBDA.definition, name="ontologyTerm__definition", curie=LAMBDA.curie('definition'),
                   model_uri=LAMBDA.ontologyTerm__definition, domain=None, range=Optional[str])

slots.ontologyTerm__ontology = Slot(uri=LAMBDA.ontology, name="ontologyTerm__ontology", curie=LAMBDA.curie('ontology'),
                   model_uri=LAMBDA.ontologyTerm__ontology, domain=None, range=Optional[str])

slots.molecularComposition__sequences = Slot(uri=LAMBDA.sequences, name="molecularComposition__sequences", curie=LAMBDA.curie('sequences'),
                   model_uri=LAMBDA.molecularComposition__sequences, domain=None, range=Optional[Union[str, list[str]]])

slots.molecularComposition__modifications = Slot(uri=LAMBDA.modifications, name="molecularComposition__modifications", curie=LAMBDA.curie('modifications'),
                   model_uri=LAMBDA.molecularComposition__modifications, domain=None, range=Optional[Union[str, list[str]]])

slots.molecularComposition__ligands = Slot(uri=LAMBDA.ligands, name="molecularComposition__ligands", curie=LAMBDA.curie('ligands'),
                   model_uri=LAMBDA.molecularComposition__ligands, domain=None, range=Optional[Union[str, list[str]]])

slots.bufferComposition__ph = Slot(uri=LAMBDA.ph, name="bufferComposition__ph", curie=LAMBDA.curie('ph'),
                   model_uri=LAMBDA.bufferComposition__ph, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.bufferComposition__components = Slot(uri=LAMBDA.components, name="bufferComposition__components", curie=LAMBDA.curie('components'),
                   model_uri=LAMBDA.bufferComposition__components, domain=None, range=Optional[Union[str, list[str]]])

slots.bufferComposition__additives = Slot(uri=LAMBDA.additives, name="bufferComposition__additives", curie=LAMBDA.curie('additives'),
                   model_uri=LAMBDA.bufferComposition__additives, domain=None, range=Optional[Union[str, list[str]]])

slots.storageConditions__temperature = Slot(uri=LAMBDA.temperature, name="storageConditions__temperature", curie=LAMBDA.curie('temperature'),
                   model_uri=LAMBDA.storageConditions__temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.storageConditions__duration = Slot(uri=LAMBDA.duration, name="storageConditions__duration", curie=LAMBDA.curie('duration'),
                   model_uri=LAMBDA.storageConditions__duration, domain=None, range=Optional[str])

slots.storageConditions__atmosphere = Slot(uri=LAMBDA.atmosphere, name="storageConditions__atmosphere", curie=LAMBDA.curie('atmosphere'),
                   model_uri=LAMBDA.storageConditions__atmosphere, domain=None, range=Optional[str])

slots.cryoEMPreparation__grid_type = Slot(uri=LAMBDA.grid_type, name="cryoEMPreparation__grid_type", curie=LAMBDA.curie('grid_type'),
                   model_uri=LAMBDA.cryoEMPreparation__grid_type, domain=None, range=Optional[Union[str, "GridTypeEnum"]])

slots.cryoEMPreparation__support_film = Slot(uri=LAMBDA.support_film, name="cryoEMPreparation__support_film", curie=LAMBDA.curie('support_film'),
                   model_uri=LAMBDA.cryoEMPreparation__support_film, domain=None, range=Optional[str])

slots.cryoEMPreparation__hole_size = Slot(uri=LAMBDA.hole_size, name="cryoEMPreparation__hole_size", curie=LAMBDA.curie('hole_size'),
                   model_uri=LAMBDA.cryoEMPreparation__hole_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__vitrification_method = Slot(uri=LAMBDA.vitrification_method, name="cryoEMPreparation__vitrification_method", curie=LAMBDA.curie('vitrification_method'),
                   model_uri=LAMBDA.cryoEMPreparation__vitrification_method, domain=None, range=Optional[Union[str, "VitrificationMethodEnum"]])

slots.cryoEMPreparation__blot_time = Slot(uri=LAMBDA.blot_time, name="cryoEMPreparation__blot_time", curie=LAMBDA.curie('blot_time'),
                   model_uri=LAMBDA.cryoEMPreparation__blot_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__blot_force = Slot(uri=LAMBDA.blot_force, name="cryoEMPreparation__blot_force", curie=LAMBDA.curie('blot_force'),
                   model_uri=LAMBDA.cryoEMPreparation__blot_force, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__humidity_percentage = Slot(uri=LAMBDA.humidity_percentage, name="cryoEMPreparation__humidity_percentage", curie=LAMBDA.curie('humidity_percentage'),
                   model_uri=LAMBDA.cryoEMPreparation__humidity_percentage, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__chamber_temperature = Slot(uri=LAMBDA.chamber_temperature, name="cryoEMPreparation__chamber_temperature", curie=LAMBDA.curie('chamber_temperature'),
                   model_uri=LAMBDA.cryoEMPreparation__chamber_temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__grid_material = Slot(uri=LAMBDA.grid_material, name="cryoEMPreparation__grid_material", curie=LAMBDA.curie('grid_material'),
                   model_uri=LAMBDA.cryoEMPreparation__grid_material, domain=None, range=Optional[Union[str, "GridMaterialEnum"]])

slots.cryoEMPreparation__glow_discharge_applied = Slot(uri=LAMBDA.glow_discharge_applied, name="cryoEMPreparation__glow_discharge_applied", curie=LAMBDA.curie('glow_discharge_applied'),
                   model_uri=LAMBDA.cryoEMPreparation__glow_discharge_applied, domain=None, range=Optional[Union[bool, Bool]])

slots.cryoEMPreparation__glow_discharge_time = Slot(uri=LAMBDA.glow_discharge_time, name="cryoEMPreparation__glow_discharge_time", curie=LAMBDA.curie('glow_discharge_time'),
                   model_uri=LAMBDA.cryoEMPreparation__glow_discharge_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__glow_discharge_current = Slot(uri=LAMBDA.glow_discharge_current, name="cryoEMPreparation__glow_discharge_current", curie=LAMBDA.curie('glow_discharge_current'),
                   model_uri=LAMBDA.cryoEMPreparation__glow_discharge_current, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__glow_discharge_atmosphere = Slot(uri=LAMBDA.glow_discharge_atmosphere, name="cryoEMPreparation__glow_discharge_atmosphere", curie=LAMBDA.curie('glow_discharge_atmosphere'),
                   model_uri=LAMBDA.cryoEMPreparation__glow_discharge_atmosphere, domain=None, range=Optional[str])

slots.cryoEMPreparation__glow_discharge_pressure = Slot(uri=LAMBDA.glow_discharge_pressure, name="cryoEMPreparation__glow_discharge_pressure", curie=LAMBDA.curie('glow_discharge_pressure'),
                   model_uri=LAMBDA.cryoEMPreparation__glow_discharge_pressure, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__vitrification_instrument = Slot(uri=LAMBDA.vitrification_instrument, name="cryoEMPreparation__vitrification_instrument", curie=LAMBDA.curie('vitrification_instrument'),
                   model_uri=LAMBDA.cryoEMPreparation__vitrification_instrument, domain=None, range=Optional[str])

slots.cryoEMPreparation__blot_number = Slot(uri=LAMBDA.blot_number, name="cryoEMPreparation__blot_number", curie=LAMBDA.curie('blot_number'),
                   model_uri=LAMBDA.cryoEMPreparation__blot_number, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__wait_time = Slot(uri=LAMBDA.wait_time, name="cryoEMPreparation__wait_time", curie=LAMBDA.curie('wait_time'),
                   model_uri=LAMBDA.cryoEMPreparation__wait_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__blotter_height = Slot(uri=LAMBDA.blotter_height, name="cryoEMPreparation__blotter_height", curie=LAMBDA.curie('blotter_height'),
                   model_uri=LAMBDA.cryoEMPreparation__blotter_height, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__blotter_setting = Slot(uri=LAMBDA.blotter_setting, name="cryoEMPreparation__blotter_setting", curie=LAMBDA.curie('blotter_setting'),
                   model_uri=LAMBDA.cryoEMPreparation__blotter_setting, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__sample_applied_volume = Slot(uri=LAMBDA.sample_applied_volume, name="cryoEMPreparation__sample_applied_volume", curie=LAMBDA.curie('sample_applied_volume'),
                   model_uri=LAMBDA.cryoEMPreparation__sample_applied_volume, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__ethane_temperature = Slot(uri=LAMBDA.ethane_temperature, name="cryoEMPreparation__ethane_temperature", curie=LAMBDA.curie('ethane_temperature'),
                   model_uri=LAMBDA.cryoEMPreparation__ethane_temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMPreparation__plasma_treatment = Slot(uri=LAMBDA.plasma_treatment, name="cryoEMPreparation__plasma_treatment", curie=LAMBDA.curie('plasma_treatment'),
                   model_uri=LAMBDA.cryoEMPreparation__plasma_treatment, domain=None, range=Optional[str])

slots.cryoEMPreparation__cryogen = Slot(uri=LAMBDA.cryogen, name="cryoEMPreparation__cryogen", curie=LAMBDA.curie('cryogen'),
                   model_uri=LAMBDA.cryoEMPreparation__cryogen, domain=None, range=Optional[str])

slots.cryoEMPreparation__stain_material = Slot(uri=LAMBDA.stain_material, name="cryoEMPreparation__stain_material", curie=LAMBDA.curie('stain_material'),
                   model_uri=LAMBDA.cryoEMPreparation__stain_material, domain=None, range=Optional[str])

slots.cryoEMPreparation__stain_type = Slot(uri=LAMBDA.stain_type, name="cryoEMPreparation__stain_type", curie=LAMBDA.curie('stain_type'),
                   model_uri=LAMBDA.cryoEMPreparation__stain_type, domain=None, range=Optional[str])

slots.cryoEMPreparation__embedding_material = Slot(uri=LAMBDA.embedding_material, name="cryoEMPreparation__embedding_material", curie=LAMBDA.curie('embedding_material'),
                   model_uri=LAMBDA.cryoEMPreparation__embedding_material, domain=None, range=Optional[str])

slots.crystallizationConditions__method = Slot(uri=LAMBDA.method, name="crystallizationConditions__method", curie=LAMBDA.curie('method'),
                   model_uri=LAMBDA.crystallizationConditions__method, domain=None, range=Optional[Union[str, "CrystallizationMethodEnum"]])

slots.crystallizationConditions__crystallization_conditions = Slot(uri=LAMBDA.crystallization_conditions, name="crystallizationConditions__crystallization_conditions", curie=LAMBDA.curie('crystallization_conditions'),
                   model_uri=LAMBDA.crystallizationConditions__crystallization_conditions, domain=None, range=Optional[str])

slots.crystallizationConditions__drop_volume = Slot(uri=LAMBDA.drop_volume, name="crystallizationConditions__drop_volume", curie=LAMBDA.curie('drop_volume'),
                   model_uri=LAMBDA.crystallizationConditions__drop_volume, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.crystallizationConditions__protein_concentration = Slot(uri=LAMBDA.protein_concentration, name="crystallizationConditions__protein_concentration", curie=LAMBDA.curie('protein_concentration'),
                   model_uri=LAMBDA.crystallizationConditions__protein_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.crystallizationConditions__crystal_size_um = Slot(uri=LAMBDA.crystal_size_um, name="crystallizationConditions__crystal_size_um", curie=LAMBDA.curie('crystal_size_um'),
                   model_uri=LAMBDA.crystallizationConditions__crystal_size_um, domain=None, range=Optional[str])

slots.crystallizationConditions__cryo_protectant = Slot(uri=LAMBDA.cryo_protectant, name="crystallizationConditions__cryo_protectant", curie=LAMBDA.curie('cryo_protectant'),
                   model_uri=LAMBDA.crystallizationConditions__cryo_protectant, domain=None, range=Optional[str])

slots.crystallizationConditions__crystal_id = Slot(uri=LAMBDA.crystal_id, name="crystallizationConditions__crystal_id", curie=LAMBDA.curie('crystal_id'),
                   model_uri=LAMBDA.crystallizationConditions__crystal_id, domain=None, range=Optional[str])

slots.crystallizationConditions__screen_name = Slot(uri=LAMBDA.screen_name, name="crystallizationConditions__screen_name", curie=LAMBDA.curie('screen_name'),
                   model_uri=LAMBDA.crystallizationConditions__screen_name, domain=None, range=Optional[str])

slots.crystallizationConditions__temperature_c = Slot(uri=LAMBDA.temperature_c, name="crystallizationConditions__temperature_c", curie=LAMBDA.curie('temperature_c'),
                   model_uri=LAMBDA.crystallizationConditions__temperature_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.crystallizationConditions__drop_ratio_protein_to_reservoir = Slot(uri=LAMBDA.drop_ratio_protein_to_reservoir, name="crystallizationConditions__drop_ratio_protein_to_reservoir", curie=LAMBDA.curie('drop_ratio_protein_to_reservoir'),
                   model_uri=LAMBDA.crystallizationConditions__drop_ratio_protein_to_reservoir, domain=None, range=Optional[str])

slots.crystallizationConditions__reservoir_volume_ul = Slot(uri=LAMBDA.reservoir_volume_ul, name="crystallizationConditions__reservoir_volume_ul", curie=LAMBDA.curie('reservoir_volume_ul'),
                   model_uri=LAMBDA.crystallizationConditions__reservoir_volume_ul, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.crystallizationConditions__seeding_type = Slot(uri=LAMBDA.seeding_type, name="crystallizationConditions__seeding_type", curie=LAMBDA.curie('seeding_type'),
                   model_uri=LAMBDA.crystallizationConditions__seeding_type, domain=None, range=Optional[str])

slots.crystallizationConditions__seed_stock_dilution = Slot(uri=LAMBDA.seed_stock_dilution, name="crystallizationConditions__seed_stock_dilution", curie=LAMBDA.curie('seed_stock_dilution'),
                   model_uri=LAMBDA.crystallizationConditions__seed_stock_dilution, domain=None, range=Optional[str])

slots.xRayPreparation__protein_concentration_mg_per_ml = Slot(uri=LAMBDA.protein_concentration_mg_per_ml, name="xRayPreparation__protein_concentration_mg_per_ml", curie=LAMBDA.curie('protein_concentration_mg_per_ml'),
                   model_uri=LAMBDA.xRayPreparation__protein_concentration_mg_per_ml, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__protein_buffer = Slot(uri=LAMBDA.protein_buffer, name="xRayPreparation__protein_buffer", curie=LAMBDA.curie('protein_buffer'),
                   model_uri=LAMBDA.xRayPreparation__protein_buffer, domain=None, range=Optional[str])

slots.xRayPreparation__additives = Slot(uri=LAMBDA.additives, name="xRayPreparation__additives", curie=LAMBDA.curie('additives'),
                   model_uri=LAMBDA.xRayPreparation__additives, domain=None, range=Optional[str])

slots.xRayPreparation__crystallization_method = Slot(uri=LAMBDA.crystallization_method, name="xRayPreparation__crystallization_method", curie=LAMBDA.curie('crystallization_method'),
                   model_uri=LAMBDA.xRayPreparation__crystallization_method, domain=None, range=Optional[Union[str, "CrystallizationMethodEnum"]])

slots.xRayPreparation__crystallization_conditions = Slot(uri=LAMBDA.crystallization_conditions, name="xRayPreparation__crystallization_conditions", curie=LAMBDA.curie('crystallization_conditions'),
                   model_uri=LAMBDA.xRayPreparation__crystallization_conditions, domain=None, range=Optional[Union[dict, CrystallizationConditions]])

slots.xRayPreparation__screen_name = Slot(uri=LAMBDA.screen_name, name="xRayPreparation__screen_name", curie=LAMBDA.curie('screen_name'),
                   model_uri=LAMBDA.xRayPreparation__screen_name, domain=None, range=Optional[str])

slots.xRayPreparation__temperature_c = Slot(uri=LAMBDA.temperature_c, name="xRayPreparation__temperature_c", curie=LAMBDA.curie('temperature_c'),
                   model_uri=LAMBDA.xRayPreparation__temperature_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__drop_ratio_protein_to_reservoir = Slot(uri=LAMBDA.drop_ratio_protein_to_reservoir, name="xRayPreparation__drop_ratio_protein_to_reservoir", curie=LAMBDA.curie('drop_ratio_protein_to_reservoir'),
                   model_uri=LAMBDA.xRayPreparation__drop_ratio_protein_to_reservoir, domain=None, range=Optional[str])

slots.xRayPreparation__drop_volume_nl = Slot(uri=LAMBDA.drop_volume_nl, name="xRayPreparation__drop_volume_nl", curie=LAMBDA.curie('drop_volume_nl'),
                   model_uri=LAMBDA.xRayPreparation__drop_volume_nl, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__reservoir_volume_ul = Slot(uri=LAMBDA.reservoir_volume_ul, name="xRayPreparation__reservoir_volume_ul", curie=LAMBDA.curie('reservoir_volume_ul'),
                   model_uri=LAMBDA.xRayPreparation__reservoir_volume_ul, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__seeding_type = Slot(uri=LAMBDA.seeding_type, name="xRayPreparation__seeding_type", curie=LAMBDA.curie('seeding_type'),
                   model_uri=LAMBDA.xRayPreparation__seeding_type, domain=None, range=Optional[str])

slots.xRayPreparation__seed_stock_dilution = Slot(uri=LAMBDA.seed_stock_dilution, name="xRayPreparation__seed_stock_dilution", curie=LAMBDA.curie('seed_stock_dilution'),
                   model_uri=LAMBDA.xRayPreparation__seed_stock_dilution, domain=None, range=Optional[str])

slots.xRayPreparation__initial_hit_condition = Slot(uri=LAMBDA.initial_hit_condition, name="xRayPreparation__initial_hit_condition", curie=LAMBDA.curie('initial_hit_condition'),
                   model_uri=LAMBDA.xRayPreparation__initial_hit_condition, domain=None, range=Optional[str])

slots.xRayPreparation__optimization_strategy = Slot(uri=LAMBDA.optimization_strategy, name="xRayPreparation__optimization_strategy", curie=LAMBDA.curie('optimization_strategy'),
                   model_uri=LAMBDA.xRayPreparation__optimization_strategy, domain=None, range=Optional[str])

slots.xRayPreparation__optimized_condition = Slot(uri=LAMBDA.optimized_condition, name="xRayPreparation__optimized_condition", curie=LAMBDA.curie('optimized_condition'),
                   model_uri=LAMBDA.xRayPreparation__optimized_condition, domain=None, range=Optional[str])

slots.xRayPreparation__crystal_size_um = Slot(uri=LAMBDA.crystal_size_um, name="xRayPreparation__crystal_size_um", curie=LAMBDA.curie('crystal_size_um'),
                   model_uri=LAMBDA.xRayPreparation__crystal_size_um, domain=None, range=Optional[str])

slots.xRayPreparation__cryoprotectant = Slot(uri=LAMBDA.cryoprotectant, name="xRayPreparation__cryoprotectant", curie=LAMBDA.curie('cryoprotectant'),
                   model_uri=LAMBDA.xRayPreparation__cryoprotectant, domain=None, range=Optional[str])

slots.xRayPreparation__cryoprotectant_concentration = Slot(uri=LAMBDA.cryoprotectant_concentration, name="xRayPreparation__cryoprotectant_concentration", curie=LAMBDA.curie('cryoprotectant_concentration'),
                   model_uri=LAMBDA.xRayPreparation__cryoprotectant_concentration, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__soak_compound = Slot(uri=LAMBDA.soak_compound, name="xRayPreparation__soak_compound", curie=LAMBDA.curie('soak_compound'),
                   model_uri=LAMBDA.xRayPreparation__soak_compound, domain=None, range=Optional[str])

slots.xRayPreparation__soak_conditions = Slot(uri=LAMBDA.soak_conditions, name="xRayPreparation__soak_conditions", curie=LAMBDA.curie('soak_conditions'),
                   model_uri=LAMBDA.xRayPreparation__soak_conditions, domain=None, range=Optional[str])

slots.xRayPreparation__mounting_method = Slot(uri=LAMBDA.mounting_method, name="xRayPreparation__mounting_method", curie=LAMBDA.curie('mounting_method'),
                   model_uri=LAMBDA.xRayPreparation__mounting_method, domain=None, range=Optional[str])

slots.xRayPreparation__flash_cooling_method = Slot(uri=LAMBDA.flash_cooling_method, name="xRayPreparation__flash_cooling_method", curie=LAMBDA.curie('flash_cooling_method'),
                   model_uri=LAMBDA.xRayPreparation__flash_cooling_method, domain=None, range=Optional[str])

slots.xRayPreparation__crystal_notes = Slot(uri=LAMBDA.crystal_notes, name="xRayPreparation__crystal_notes", curie=LAMBDA.curie('crystal_notes'),
                   model_uri=LAMBDA.xRayPreparation__crystal_notes, domain=None, range=Optional[str])

slots.xRayPreparation__loop_size = Slot(uri=LAMBDA.loop_size, name="xRayPreparation__loop_size", curie=LAMBDA.curie('loop_size'),
                   model_uri=LAMBDA.xRayPreparation__loop_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__mounting_temperature = Slot(uri=LAMBDA.mounting_temperature, name="xRayPreparation__mounting_temperature", curie=LAMBDA.curie('mounting_temperature'),
                   model_uri=LAMBDA.xRayPreparation__mounting_temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__crystallization_ph = Slot(uri=LAMBDA.crystallization_ph, name="xRayPreparation__crystallization_ph", curie=LAMBDA.curie('crystallization_ph'),
                   model_uri=LAMBDA.xRayPreparation__crystallization_ph, domain=None, range=Optional[float])

slots.xRayPreparation__matthews_coefficient = Slot(uri=LAMBDA.matthews_coefficient, name="xRayPreparation__matthews_coefficient", curie=LAMBDA.curie('matthews_coefficient'),
                   model_uri=LAMBDA.xRayPreparation__matthews_coefficient, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.xRayPreparation__solvent_content_percent = Slot(uri=LAMBDA.solvent_content_percent, name="xRayPreparation__solvent_content_percent", curie=LAMBDA.curie('solvent_content_percent'),
                   model_uri=LAMBDA.xRayPreparation__solvent_content_percent, domain=None, range=Optional[float])

slots.sAXSPreparation__concentration_series = Slot(uri=LAMBDA.concentration_series, name="sAXSPreparation__concentration_series", curie=LAMBDA.curie('concentration_series'),
                   model_uri=LAMBDA.sAXSPreparation__concentration_series, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSPreparation__buffer_matching_protocol = Slot(uri=LAMBDA.buffer_matching_protocol, name="sAXSPreparation__buffer_matching_protocol", curie=LAMBDA.curie('buffer_matching_protocol'),
                   model_uri=LAMBDA.sAXSPreparation__buffer_matching_protocol, domain=None, range=Optional[str])

slots.sAXSPreparation__sample_cell_type = Slot(uri=LAMBDA.sample_cell_type, name="sAXSPreparation__sample_cell_type", curie=LAMBDA.curie('sample_cell_type'),
                   model_uri=LAMBDA.sAXSPreparation__sample_cell_type, domain=None, range=Optional[str])

slots.sAXSPreparation__cell_path_length = Slot(uri=LAMBDA.cell_path_length, name="sAXSPreparation__cell_path_length", curie=LAMBDA.curie('cell_path_length'),
                   model_uri=LAMBDA.sAXSPreparation__cell_path_length, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sAXSPreparation__temperature_control = Slot(uri=LAMBDA.temperature_control, name="sAXSPreparation__temperature_control", curie=LAMBDA.curie('temperature_control'),
                   model_uri=LAMBDA.sAXSPreparation__temperature_control, domain=None, range=Optional[str])

slots.experimentalConditions__temperature = Slot(uri=LAMBDA.temperature, name="experimentalConditions__temperature", curie=LAMBDA.curie('temperature'),
                   model_uri=LAMBDA.experimentalConditions__temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentalConditions__humidity = Slot(uri=LAMBDA.humidity, name="experimentalConditions__humidity", curie=LAMBDA.curie('humidity'),
                   model_uri=LAMBDA.experimentalConditions__humidity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentalConditions__pressure = Slot(uri=LAMBDA.pressure, name="experimentalConditions__pressure", curie=LAMBDA.curie('pressure'),
                   model_uri=LAMBDA.experimentalConditions__pressure, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentalConditions__atmosphere = Slot(uri=LAMBDA.atmosphere, name="experimentalConditions__atmosphere", curie=LAMBDA.curie('atmosphere'),
                   model_uri=LAMBDA.experimentalConditions__atmosphere, domain=None, range=Optional[str])

slots.experimentalConditions__beam_energy = Slot(uri=LAMBDA.beam_energy, name="experimentalConditions__beam_energy", curie=LAMBDA.curie('beam_energy'),
                   model_uri=LAMBDA.experimentalConditions__beam_energy, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.experimentalConditions__exposure_time = Slot(uri=LAMBDA.exposure_time, name="experimentalConditions__exposure_time", curie=LAMBDA.curie('exposure_time'),
                   model_uri=LAMBDA.experimentalConditions__exposure_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__collection_mode = Slot(uri=LAMBDA.collection_mode, name="dataCollectionStrategy__collection_mode", curie=LAMBDA.curie('collection_mode'),
                   model_uri=LAMBDA.dataCollectionStrategy__collection_mode, domain=None, range=Optional[Union[str, "CollectionModeEnum"]])

slots.dataCollectionStrategy__total_frames = Slot(uri=LAMBDA.total_frames, name="dataCollectionStrategy__total_frames", curie=LAMBDA.curie('total_frames'),
                   model_uri=LAMBDA.dataCollectionStrategy__total_frames, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__frame_rate = Slot(uri=LAMBDA.frame_rate, name="dataCollectionStrategy__frame_rate", curie=LAMBDA.curie('frame_rate'),
                   model_uri=LAMBDA.dataCollectionStrategy__frame_rate, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__total_dose = Slot(uri=LAMBDA.total_dose, name="dataCollectionStrategy__total_dose", curie=LAMBDA.curie('total_dose'),
                   model_uri=LAMBDA.dataCollectionStrategy__total_dose, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__dose_per_frame = Slot(uri=LAMBDA.dose_per_frame, name="dataCollectionStrategy__dose_per_frame", curie=LAMBDA.curie('dose_per_frame'),
                   model_uri=LAMBDA.dataCollectionStrategy__dose_per_frame, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__wavelength_a = Slot(uri=LAMBDA.wavelength_a, name="dataCollectionStrategy__wavelength_a", curie=LAMBDA.curie('wavelength_a'),
                   model_uri=LAMBDA.dataCollectionStrategy__wavelength_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__detector_mode = Slot(uri=LAMBDA.detector_mode, name="dataCollectionStrategy__detector_mode", curie=LAMBDA.curie('detector_mode'),
                   model_uri=LAMBDA.dataCollectionStrategy__detector_mode, domain=None, range=Optional[Union[str, "DetectorModeEnum"]])

slots.dataCollectionStrategy__pixel_size_calibrated = Slot(uri=LAMBDA.pixel_size_calibrated, name="dataCollectionStrategy__pixel_size_calibrated", curie=LAMBDA.curie('pixel_size_calibrated'),
                   model_uri=LAMBDA.dataCollectionStrategy__pixel_size_calibrated, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__detector_distance_mm = Slot(uri=LAMBDA.detector_distance_mm, name="dataCollectionStrategy__detector_distance_mm", curie=LAMBDA.curie('detector_distance_mm'),
                   model_uri=LAMBDA.dataCollectionStrategy__detector_distance_mm, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__beam_center_x_px = Slot(uri=LAMBDA.beam_center_x_px, name="dataCollectionStrategy__beam_center_x_px", curie=LAMBDA.curie('beam_center_x_px'),
                   model_uri=LAMBDA.dataCollectionStrategy__beam_center_x_px, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__beam_center_y_px = Slot(uri=LAMBDA.beam_center_y_px, name="dataCollectionStrategy__beam_center_y_px", curie=LAMBDA.curie('beam_center_y_px'),
                   model_uri=LAMBDA.dataCollectionStrategy__beam_center_y_px, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__beam_center_pixels = Slot(uri=LAMBDA.beam_center_pixels, name="dataCollectionStrategy__beam_center_pixels", curie=LAMBDA.curie('beam_center_pixels'),
                   model_uri=LAMBDA.dataCollectionStrategy__beam_center_pixels, domain=None, range=Optional[Union[dict, BeamCenterPixels]])

slots.dataCollectionStrategy__beam_size_um = Slot(uri=LAMBDA.beam_size_um, name="dataCollectionStrategy__beam_size_um", curie=LAMBDA.curie('beam_size_um'),
                   model_uri=LAMBDA.dataCollectionStrategy__beam_size_um, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__energy = Slot(uri=LAMBDA.energy, name="dataCollectionStrategy__energy", curie=LAMBDA.curie('energy'),
                   model_uri=LAMBDA.dataCollectionStrategy__energy, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__flux_photons_per_s = Slot(uri=LAMBDA.flux_photons_per_s, name="dataCollectionStrategy__flux_photons_per_s", curie=LAMBDA.curie('flux_photons_per_s'),
                   model_uri=LAMBDA.dataCollectionStrategy__flux_photons_per_s, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__transmission_percent = Slot(uri=LAMBDA.transmission_percent, name="dataCollectionStrategy__transmission_percent", curie=LAMBDA.curie('transmission_percent'),
                   model_uri=LAMBDA.dataCollectionStrategy__transmission_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__attenuator = Slot(uri=LAMBDA.attenuator, name="dataCollectionStrategy__attenuator", curie=LAMBDA.curie('attenuator'),
                   model_uri=LAMBDA.dataCollectionStrategy__attenuator, domain=None, range=Optional[str])

slots.dataCollectionStrategy__temperature_k = Slot(uri=LAMBDA.temperature_k, name="dataCollectionStrategy__temperature_k", curie=LAMBDA.curie('temperature_k'),
                   model_uri=LAMBDA.dataCollectionStrategy__temperature_k, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__oscillation_per_image_deg = Slot(uri=LAMBDA.oscillation_per_image_deg, name="dataCollectionStrategy__oscillation_per_image_deg", curie=LAMBDA.curie('oscillation_per_image_deg'),
                   model_uri=LAMBDA.dataCollectionStrategy__oscillation_per_image_deg, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__sweep_start = Slot(uri=LAMBDA.sweep_start, name="dataCollectionStrategy__sweep_start", curie=LAMBDA.curie('sweep_start'),
                   model_uri=LAMBDA.dataCollectionStrategy__sweep_start, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__sweep_end = Slot(uri=LAMBDA.sweep_end, name="dataCollectionStrategy__sweep_end", curie=LAMBDA.curie('sweep_end'),
                   model_uri=LAMBDA.dataCollectionStrategy__sweep_end, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__total_rotation_deg = Slot(uri=LAMBDA.total_rotation_deg, name="dataCollectionStrategy__total_rotation_deg", curie=LAMBDA.curie('total_rotation_deg'),
                   model_uri=LAMBDA.dataCollectionStrategy__total_rotation_deg, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__exposure_time = Slot(uri=LAMBDA.exposure_time, name="dataCollectionStrategy__exposure_time", curie=LAMBDA.curie('exposure_time'),
                   model_uri=LAMBDA.dataCollectionStrategy__exposure_time, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.dataCollectionStrategy__strategy_notes = Slot(uri=LAMBDA.strategy_notes, name="dataCollectionStrategy__strategy_notes", curie=LAMBDA.curie('strategy_notes'),
                   model_uri=LAMBDA.dataCollectionStrategy__strategy_notes, domain=None, range=Optional[str])

slots.beamCenterPixels__xbeam = Slot(uri=LAMBDA.xbeam, name="beamCenterPixels__xbeam", curie=LAMBDA.curie('xbeam'),
                   model_uri=LAMBDA.beamCenterPixels__xbeam, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.beamCenterPixels__ybeam = Slot(uri=LAMBDA.ybeam, name="beamCenterPixels__ybeam", curie=LAMBDA.curie('ybeam'),
                   model_uri=LAMBDA.beamCenterPixels__ybeam, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__resolution = Slot(uri=LAMBDA.resolution, name="qualityMetrics__resolution", curie=LAMBDA.curie('resolution'),
                   model_uri=LAMBDA.qualityMetrics__resolution, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__resolution_high_shell_a = Slot(uri=LAMBDA.resolution_high_shell_a, name="qualityMetrics__resolution_high_shell_a", curie=LAMBDA.curie('resolution_high_shell_a'),
                   model_uri=LAMBDA.qualityMetrics__resolution_high_shell_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__resolution_low_a = Slot(uri=LAMBDA.resolution_low_a, name="qualityMetrics__resolution_low_a", curie=LAMBDA.curie('resolution_low_a'),
                   model_uri=LAMBDA.qualityMetrics__resolution_low_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__completeness = Slot(uri=LAMBDA.completeness, name="qualityMetrics__completeness", curie=LAMBDA.curie('completeness'),
                   model_uri=LAMBDA.qualityMetrics__completeness, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__completeness_high_res_shell_percent = Slot(uri=LAMBDA.completeness_high_res_shell_percent, name="qualityMetrics__completeness_high_res_shell_percent", curie=LAMBDA.curie('completeness_high_res_shell_percent'),
                   model_uri=LAMBDA.qualityMetrics__completeness_high_res_shell_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__signal_to_noise = Slot(uri=LAMBDA.signal_to_noise, name="qualityMetrics__signal_to_noise", curie=LAMBDA.curie('signal_to_noise'),
                   model_uri=LAMBDA.qualityMetrics__signal_to_noise, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__mean_i_over_sigma_i = Slot(uri=LAMBDA.mean_i_over_sigma_i, name="qualityMetrics__mean_i_over_sigma_i", curie=LAMBDA.curie('mean_i_over_sigma_i'),
                   model_uri=LAMBDA.qualityMetrics__mean_i_over_sigma_i, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__space_group = Slot(uri=LAMBDA.space_group, name="qualityMetrics__space_group", curie=LAMBDA.curie('space_group'),
                   model_uri=LAMBDA.qualityMetrics__space_group, domain=None, range=Optional[str])

slots.qualityMetrics__unit_cell_a = Slot(uri=LAMBDA.unit_cell_a, name="qualityMetrics__unit_cell_a", curie=LAMBDA.curie('unit_cell_a'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_a, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__unit_cell_b = Slot(uri=LAMBDA.unit_cell_b, name="qualityMetrics__unit_cell_b", curie=LAMBDA.curie('unit_cell_b'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_b, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__unit_cell_c = Slot(uri=LAMBDA.unit_cell_c, name="qualityMetrics__unit_cell_c", curie=LAMBDA.curie('unit_cell_c'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_c, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__unit_cell_alpha = Slot(uri=LAMBDA.unit_cell_alpha, name="qualityMetrics__unit_cell_alpha", curie=LAMBDA.curie('unit_cell_alpha'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_alpha, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__unit_cell_beta = Slot(uri=LAMBDA.unit_cell_beta, name="qualityMetrics__unit_cell_beta", curie=LAMBDA.curie('unit_cell_beta'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_beta, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__unit_cell_gamma = Slot(uri=LAMBDA.unit_cell_gamma, name="qualityMetrics__unit_cell_gamma", curie=LAMBDA.curie('unit_cell_gamma'),
                   model_uri=LAMBDA.qualityMetrics__unit_cell_gamma, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__multiplicity = Slot(uri=LAMBDA.multiplicity, name="qualityMetrics__multiplicity", curie=LAMBDA.curie('multiplicity'),
                   model_uri=LAMBDA.qualityMetrics__multiplicity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__cc_half = Slot(uri=LAMBDA.cc_half, name="qualityMetrics__cc_half", curie=LAMBDA.curie('cc_half'),
                   model_uri=LAMBDA.qualityMetrics__cc_half, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__r_merge = Slot(uri=LAMBDA.r_merge, name="qualityMetrics__r_merge", curie=LAMBDA.curie('r_merge'),
                   model_uri=LAMBDA.qualityMetrics__r_merge, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__r_pim = Slot(uri=LAMBDA.r_pim, name="qualityMetrics__r_pim", curie=LAMBDA.curie('r_pim'),
                   model_uri=LAMBDA.qualityMetrics__r_pim, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__wilson_b_factor_a2 = Slot(uri=LAMBDA.wilson_b_factor_a2, name="qualityMetrics__wilson_b_factor_a2", curie=LAMBDA.curie('wilson_b_factor_a2'),
                   model_uri=LAMBDA.qualityMetrics__wilson_b_factor_a2, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__anomalous_used = Slot(uri=LAMBDA.anomalous_used, name="qualityMetrics__anomalous_used", curie=LAMBDA.curie('anomalous_used'),
                   model_uri=LAMBDA.qualityMetrics__anomalous_used, domain=None, range=Optional[Union[bool, Bool]])

slots.qualityMetrics__anom_corr = Slot(uri=LAMBDA.anom_corr, name="qualityMetrics__anom_corr", curie=LAMBDA.curie('anom_corr'),
                   model_uri=LAMBDA.qualityMetrics__anom_corr, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__anom_sig_ano = Slot(uri=LAMBDA.anom_sig_ano, name="qualityMetrics__anom_sig_ano", curie=LAMBDA.curie('anom_sig_ano'),
                   model_uri=LAMBDA.qualityMetrics__anom_sig_ano, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__r_work = Slot(uri=LAMBDA.r_work, name="qualityMetrics__r_work", curie=LAMBDA.curie('r_work'),
                   model_uri=LAMBDA.qualityMetrics__r_work, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__r_free = Slot(uri=LAMBDA.r_free, name="qualityMetrics__r_free", curie=LAMBDA.curie('r_free'),
                   model_uri=LAMBDA.qualityMetrics__r_free, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__ramachandran_favored_percent = Slot(uri=LAMBDA.ramachandran_favored_percent, name="qualityMetrics__ramachandran_favored_percent", curie=LAMBDA.curie('ramachandran_favored_percent'),
                   model_uri=LAMBDA.qualityMetrics__ramachandran_favored_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__ramachandran_outliers_percent = Slot(uri=LAMBDA.ramachandran_outliers_percent, name="qualityMetrics__ramachandran_outliers_percent", curie=LAMBDA.curie('ramachandran_outliers_percent'),
                   model_uri=LAMBDA.qualityMetrics__ramachandran_outliers_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__clashscore = Slot(uri=LAMBDA.clashscore, name="qualityMetrics__clashscore", curie=LAMBDA.curie('clashscore'),
                   model_uri=LAMBDA.qualityMetrics__clashscore, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__molprobity_score = Slot(uri=LAMBDA.molprobity_score, name="qualityMetrics__molprobity_score", curie=LAMBDA.curie('molprobity_score'),
                   model_uri=LAMBDA.qualityMetrics__molprobity_score, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__average_b_factor_a2 = Slot(uri=LAMBDA.average_b_factor_a2, name="qualityMetrics__average_b_factor_a2", curie=LAMBDA.curie('average_b_factor_a2'),
                   model_uri=LAMBDA.qualityMetrics__average_b_factor_a2, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__i_zero = Slot(uri=LAMBDA.i_zero, name="qualityMetrics__i_zero", curie=LAMBDA.curie('i_zero'),
                   model_uri=LAMBDA.qualityMetrics__i_zero, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__rg = Slot(uri=LAMBDA.rg, name="qualityMetrics__rg", curie=LAMBDA.curie('rg'),
                   model_uri=LAMBDA.qualityMetrics__rg, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.qualityMetrics__grid_quality = Slot(uri=LAMBDA.grid_quality, name="qualityMetrics__grid_quality", curie=LAMBDA.curie('grid_quality'),
                   model_uri=LAMBDA.qualityMetrics__grid_quality, domain=None, range=Optional[Union[dict, CryoEMQualityMetrics]])

slots.qualityMetrics__r_factor = Slot(uri=LAMBDA.r_factor, name="qualityMetrics__r_factor", curie=LAMBDA.curie('r_factor'),
                   model_uri=LAMBDA.qualityMetrics__r_factor, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.computeResources__cpu_hours = Slot(uri=LAMBDA.cpu_hours, name="computeResources__cpu_hours", curie=LAMBDA.curie('cpu_hours'),
                   model_uri=LAMBDA.computeResources__cpu_hours, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.computeResources__gpu_hours = Slot(uri=LAMBDA.gpu_hours, name="computeResources__gpu_hours", curie=LAMBDA.curie('gpu_hours'),
                   model_uri=LAMBDA.computeResources__gpu_hours, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.computeResources__memory_gb = Slot(uri=LAMBDA.memory_gb, name="computeResources__memory_gb", curie=LAMBDA.curie('memory_gb'),
                   model_uri=LAMBDA.computeResources__memory_gb, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.computeResources__storage_gb = Slot(uri=LAMBDA.storage_gb, name="computeResources__storage_gb", curie=LAMBDA.curie('storage_gb'),
                   model_uri=LAMBDA.computeResources__storage_gb, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cryoEMQualityMetrics__ice_contamination = Slot(uri=LAMBDA.ice_contamination, name="cryoEMQualityMetrics__ice_contamination", curie=LAMBDA.curie('ice_contamination'),
                   model_uri=LAMBDA.cryoEMQualityMetrics__ice_contamination, domain=None, range=Optional[Union[str, "IceContaminationEnum"]])

slots.cryoEMQualityMetrics__ice_quality = Slot(uri=LAMBDA.ice_quality, name="cryoEMQualityMetrics__ice_quality", curie=LAMBDA.curie('ice_quality'),
                   model_uri=LAMBDA.cryoEMQualityMetrics__ice_quality, domain=None, range=Optional[Union[str, "IceQualityEnum"]])

slots.cryoEMQualityMetrics__particle_concentration = Slot(uri=LAMBDA.particle_concentration, name="cryoEMQualityMetrics__particle_concentration", curie=LAMBDA.curie('particle_concentration'),
                   model_uri=LAMBDA.cryoEMQualityMetrics__particle_concentration, domain=None, range=Optional[Union[str, "ParticleConcentrationEnum"]])

slots.motionCorrectionParameters__patch_size = Slot(uri=LAMBDA.patch_size, name="motionCorrectionParameters__patch_size", curie=LAMBDA.curie('patch_size'),
                   model_uri=LAMBDA.motionCorrectionParameters__patch_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.motionCorrectionParameters__binning = Slot(uri=LAMBDA.binning, name="motionCorrectionParameters__binning", curie=LAMBDA.curie('binning'),
                   model_uri=LAMBDA.motionCorrectionParameters__binning, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.motionCorrectionParameters__dose_weighting = Slot(uri=LAMBDA.dose_weighting, name="motionCorrectionParameters__dose_weighting", curie=LAMBDA.curie('dose_weighting'),
                   model_uri=LAMBDA.motionCorrectionParameters__dose_weighting, domain=None, range=Optional[Union[bool, Bool]])

slots.motionCorrectionParameters__bfactor_dose_weighting = Slot(uri=LAMBDA.bfactor_dose_weighting, name="motionCorrectionParameters__bfactor_dose_weighting", curie=LAMBDA.curie('bfactor_dose_weighting'),
                   model_uri=LAMBDA.motionCorrectionParameters__bfactor_dose_weighting, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.motionCorrectionParameters__anisotropic_correction = Slot(uri=LAMBDA.anisotropic_correction, name="motionCorrectionParameters__anisotropic_correction", curie=LAMBDA.curie('anisotropic_correction'),
                   model_uri=LAMBDA.motionCorrectionParameters__anisotropic_correction, domain=None, range=Optional[Union[bool, Bool]])

slots.motionCorrectionParameters__frame_grouping = Slot(uri=LAMBDA.frame_grouping, name="motionCorrectionParameters__frame_grouping", curie=LAMBDA.curie('frame_grouping'),
                   model_uri=LAMBDA.motionCorrectionParameters__frame_grouping, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.motionCorrectionParameters__output_binning = Slot(uri=LAMBDA.output_binning, name="motionCorrectionParameters__output_binning", curie=LAMBDA.curie('output_binning'),
                   model_uri=LAMBDA.motionCorrectionParameters__output_binning, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.motionCorrectionParameters__drift_total = Slot(uri=LAMBDA.drift_total, name="motionCorrectionParameters__drift_total", curie=LAMBDA.curie('drift_total'),
                   model_uri=LAMBDA.motionCorrectionParameters__drift_total, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__defocus_search_min = Slot(uri=LAMBDA.defocus_search_min, name="cTFEstimationParameters__defocus_search_min", curie=LAMBDA.curie('defocus_search_min'),
                   model_uri=LAMBDA.cTFEstimationParameters__defocus_search_min, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__defocus_search_max = Slot(uri=LAMBDA.defocus_search_max, name="cTFEstimationParameters__defocus_search_max", curie=LAMBDA.curie('defocus_search_max'),
                   model_uri=LAMBDA.cTFEstimationParameters__defocus_search_max, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__defocus_step = Slot(uri=LAMBDA.defocus_step, name="cTFEstimationParameters__defocus_step", curie=LAMBDA.curie('defocus_step'),
                   model_uri=LAMBDA.cTFEstimationParameters__defocus_step, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__amplitude_contrast = Slot(uri=LAMBDA.amplitude_contrast, name="cTFEstimationParameters__amplitude_contrast", curie=LAMBDA.curie('amplitude_contrast'),
                   model_uri=LAMBDA.cTFEstimationParameters__amplitude_contrast, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__cs_used_in_estimation = Slot(uri=LAMBDA.cs_used_in_estimation, name="cTFEstimationParameters__cs_used_in_estimation", curie=LAMBDA.curie('cs_used_in_estimation'),
                   model_uri=LAMBDA.cTFEstimationParameters__cs_used_in_estimation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.cTFEstimationParameters__voltage_used_in_estimation = Slot(uri=LAMBDA.voltage_used_in_estimation, name="cTFEstimationParameters__voltage_used_in_estimation", curie=LAMBDA.curie('voltage_used_in_estimation'),
                   model_uri=LAMBDA.cTFEstimationParameters__voltage_used_in_estimation, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particlePickingParameters__picking_method = Slot(uri=LAMBDA.picking_method, name="particlePickingParameters__picking_method", curie=LAMBDA.curie('picking_method'),
                   model_uri=LAMBDA.particlePickingParameters__picking_method, domain=None, range=Optional[str])

slots.particlePickingParameters__box_size = Slot(uri=LAMBDA.box_size, name="particlePickingParameters__box_size", curie=LAMBDA.curie('box_size'),
                   model_uri=LAMBDA.particlePickingParameters__box_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particlePickingParameters__threshold = Slot(uri=LAMBDA.threshold, name="particlePickingParameters__threshold", curie=LAMBDA.curie('threshold'),
                   model_uri=LAMBDA.particlePickingParameters__threshold, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particlePickingParameters__power_score = Slot(uri=LAMBDA.power_score, name="particlePickingParameters__power_score", curie=LAMBDA.curie('power_score'),
                   model_uri=LAMBDA.particlePickingParameters__power_score, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particlePickingParameters__ncc_score = Slot(uri=LAMBDA.ncc_score, name="particlePickingParameters__ncc_score", curie=LAMBDA.curie('ncc_score'),
                   model_uri=LAMBDA.particlePickingParameters__ncc_score, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.particlePickingParameters__model_name = Slot(uri=LAMBDA.model_name, name="particlePickingParameters__model_name", curie=LAMBDA.curie('model_name'),
                   model_uri=LAMBDA.particlePickingParameters__model_name, domain=None, range=Optional[str])

slots.particlePickingParameters__model_file_path = Slot(uri=LAMBDA.model_file_path, name="particlePickingParameters__model_file_path", curie=LAMBDA.curie('model_file_path'),
                   model_uri=LAMBDA.particlePickingParameters__model_file_path, domain=None, range=Optional[str])

slots.particlePickingParameters__model_source = Slot(uri=LAMBDA.model_source, name="particlePickingParameters__model_source", curie=LAMBDA.curie('model_source'),
                   model_uri=LAMBDA.particlePickingParameters__model_source, domain=None, range=Optional[str])

slots.particlePickingParameters__number_of_particles_selected = Slot(uri=LAMBDA.number_of_particles_selected, name="particlePickingParameters__number_of_particles_selected", curie=LAMBDA.curie('number_of_particles_selected'),
                   model_uri=LAMBDA.particlePickingParameters__number_of_particles_selected, domain=None, range=Optional[int])

slots.refinementParameters__symmetry = Slot(uri=LAMBDA.symmetry, name="refinementParameters__symmetry", curie=LAMBDA.curie('symmetry'),
                   model_uri=LAMBDA.refinementParameters__symmetry, domain=None, range=Optional[Union[str, "SymmetryEnum"]])

slots.refinementParameters__pixel_size = Slot(uri=LAMBDA.pixel_size, name="refinementParameters__pixel_size", curie=LAMBDA.curie('pixel_size'),
                   model_uri=LAMBDA.refinementParameters__pixel_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__box_size = Slot(uri=LAMBDA.box_size, name="refinementParameters__box_size", curie=LAMBDA.curie('box_size'),
                   model_uri=LAMBDA.refinementParameters__box_size, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__gold_standard = Slot(uri=LAMBDA.gold_standard, name="refinementParameters__gold_standard", curie=LAMBDA.curie('gold_standard'),
                   model_uri=LAMBDA.refinementParameters__gold_standard, domain=None, range=Optional[Union[bool, Bool]])

slots.refinementParameters__split_strategy = Slot(uri=LAMBDA.split_strategy, name="refinementParameters__split_strategy", curie=LAMBDA.curie('split_strategy'),
                   model_uri=LAMBDA.refinementParameters__split_strategy, domain=None, range=Optional[str])

slots.refinementParameters__resolution_0_143 = Slot(uri=LAMBDA.resolution_0_143, name="refinementParameters__resolution_0_143", curie=LAMBDA.curie('resolution_0_143'),
                   model_uri=LAMBDA.refinementParameters__resolution_0_143, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__resolution_0_5 = Slot(uri=LAMBDA.resolution_0_5, name="refinementParameters__resolution_0_5", curie=LAMBDA.curie('resolution_0_5'),
                   model_uri=LAMBDA.refinementParameters__resolution_0_5, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__map_sharpening_bfactor = Slot(uri=LAMBDA.map_sharpening_bfactor, name="refinementParameters__map_sharpening_bfactor", curie=LAMBDA.curie('map_sharpening_bfactor'),
                   model_uri=LAMBDA.refinementParameters__map_sharpening_bfactor, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__helical_rise = Slot(uri=LAMBDA.helical_rise, name="refinementParameters__helical_rise", curie=LAMBDA.curie('helical_rise'),
                   model_uri=LAMBDA.refinementParameters__helical_rise, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__helical_twist = Slot(uri=LAMBDA.helical_twist, name="refinementParameters__helical_twist", curie=LAMBDA.curie('helical_twist'),
                   model_uri=LAMBDA.refinementParameters__helical_twist, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.refinementParameters__axial_symmetry = Slot(uri=LAMBDA.axial_symmetry, name="refinementParameters__axial_symmetry", curie=LAMBDA.curie('axial_symmetry'),
                   model_uri=LAMBDA.refinementParameters__axial_symmetry, domain=None, range=Optional[str])

slots.resolutionShell__resolution_high = Slot(uri=LAMBDA.resolution_high, name="resolutionShell__resolution_high", curie=LAMBDA.curie('resolution_high'),
                   model_uri=LAMBDA.resolutionShell__resolution_high, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__resolution_low = Slot(uri=LAMBDA.resolution_low, name="resolutionShell__resolution_low", curie=LAMBDA.curie('resolution_low'),
                   model_uri=LAMBDA.resolutionShell__resolution_low, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__completeness_percent = Slot(uri=LAMBDA.completeness_percent, name="resolutionShell__completeness_percent", curie=LAMBDA.curie('completeness_percent'),
                   model_uri=LAMBDA.resolutionShell__completeness_percent, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__multiplicity = Slot(uri=LAMBDA.multiplicity, name="resolutionShell__multiplicity", curie=LAMBDA.curie('multiplicity'),
                   model_uri=LAMBDA.resolutionShell__multiplicity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__i_over_sigma = Slot(uri=LAMBDA.i_over_sigma, name="resolutionShell__i_over_sigma", curie=LAMBDA.curie('i_over_sigma'),
                   model_uri=LAMBDA.resolutionShell__i_over_sigma, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__rmerge = Slot(uri=LAMBDA.rmerge, name="resolutionShell__rmerge", curie=LAMBDA.curie('rmerge'),
                   model_uri=LAMBDA.resolutionShell__rmerge, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__rpim = Slot(uri=LAMBDA.rpim, name="resolutionShell__rpim", curie=LAMBDA.curie('rpim'),
                   model_uri=LAMBDA.resolutionShell__rpim, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__cc_half = Slot(uri=LAMBDA.cc_half, name="resolutionShell__cc_half", curie=LAMBDA.curie('cc_half'),
                   model_uri=LAMBDA.resolutionShell__cc_half, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__n_unique = Slot(uri=LAMBDA.n_unique, name="resolutionShell__n_unique", curie=LAMBDA.curie('n_unique'),
                   model_uri=LAMBDA.resolutionShell__n_unique, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.resolutionShell__n_observations = Slot(uri=LAMBDA.n_observations, name="resolutionShell__n_observations", curie=LAMBDA.curie('n_observations'),
                   model_uri=LAMBDA.resolutionShell__n_observations, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__simulation_engine = Slot(uri=LAMBDA.simulation_engine, name="mDSimulationParameters__simulation_engine", curie=LAMBDA.curie('simulation_engine'),
                   model_uri=LAMBDA.mDSimulationParameters__simulation_engine, domain=None, range=Optional[str])

slots.mDSimulationParameters__simulation_engine_version = Slot(uri=LAMBDA.simulation_engine_version, name="mDSimulationParameters__simulation_engine_version", curie=LAMBDA.curie('simulation_engine_version'),
                   model_uri=LAMBDA.mDSimulationParameters__simulation_engine_version, domain=None, range=Optional[str])

slots.mDSimulationParameters__protein_force_field = Slot(uri=LAMBDA.protein_force_field, name="mDSimulationParameters__protein_force_field", curie=LAMBDA.curie('protein_force_field'),
                   model_uri=LAMBDA.mDSimulationParameters__protein_force_field, domain=None, range=Optional[str])

slots.mDSimulationParameters__ligand_force_field = Slot(uri=LAMBDA.ligand_force_field, name="mDSimulationParameters__ligand_force_field", curie=LAMBDA.curie('ligand_force_field'),
                   model_uri=LAMBDA.mDSimulationParameters__ligand_force_field, domain=None, range=Optional[str])

slots.mDSimulationParameters__water_model = Slot(uri=LAMBDA.water_model, name="mDSimulationParameters__water_model", curie=LAMBDA.curie('water_model'),
                   model_uri=LAMBDA.mDSimulationParameters__water_model, domain=None, range=Optional[str])

slots.mDSimulationParameters__charge_method = Slot(uri=LAMBDA.charge_method, name="mDSimulationParameters__charge_method", curie=LAMBDA.curie('charge_method'),
                   model_uri=LAMBDA.mDSimulationParameters__charge_method, domain=None, range=Optional[str])

slots.mDSimulationParameters__box_padding = Slot(uri=LAMBDA.box_padding, name="mDSimulationParameters__box_padding", curie=LAMBDA.curie('box_padding'),
                   model_uri=LAMBDA.mDSimulationParameters__box_padding, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__box_shape = Slot(uri=LAMBDA.box_shape, name="mDSimulationParameters__box_shape", curie=LAMBDA.curie('box_shape'),
                   model_uri=LAMBDA.mDSimulationParameters__box_shape, domain=None, range=Optional[str])

slots.mDSimulationParameters__ion_neutralization = Slot(uri=LAMBDA.ion_neutralization, name="mDSimulationParameters__ion_neutralization", curie=LAMBDA.curie('ion_neutralization'),
                   model_uri=LAMBDA.mDSimulationParameters__ion_neutralization, domain=None, range=Optional[Union[bool, Bool]])

slots.mDSimulationParameters__ion_species = Slot(uri=LAMBDA.ion_species, name="mDSimulationParameters__ion_species", curie=LAMBDA.curie('ion_species'),
                   model_uri=LAMBDA.mDSimulationParameters__ion_species, domain=None, range=Optional[Union[str, list[str]]])

slots.mDSimulationParameters__net_charge = Slot(uri=LAMBDA.net_charge, name="mDSimulationParameters__net_charge", curie=LAMBDA.curie('net_charge'),
                   model_uri=LAMBDA.mDSimulationParameters__net_charge, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__hydrogen_mass_repartitioning = Slot(uri=LAMBDA.hydrogen_mass_repartitioning, name="mDSimulationParameters__hydrogen_mass_repartitioning", curie=LAMBDA.curie('hydrogen_mass_repartitioning'),
                   model_uri=LAMBDA.mDSimulationParameters__hydrogen_mass_repartitioning, domain=None, range=Optional[Union[bool, Bool]])

slots.mDSimulationParameters__ensemble = Slot(uri=LAMBDA.ensemble, name="mDSimulationParameters__ensemble", curie=LAMBDA.curie('ensemble'),
                   model_uri=LAMBDA.mDSimulationParameters__ensemble, domain=None, range=Optional[Union[str, "MDEnsembleEnum"]])

slots.mDSimulationParameters__thermostat = Slot(uri=LAMBDA.thermostat, name="mDSimulationParameters__thermostat", curie=LAMBDA.curie('thermostat'),
                   model_uri=LAMBDA.mDSimulationParameters__thermostat, domain=None, range=Optional[str])

slots.mDSimulationParameters__thermostat_coupling = Slot(uri=LAMBDA.thermostat_coupling, name="mDSimulationParameters__thermostat_coupling", curie=LAMBDA.curie('thermostat_coupling'),
                   model_uri=LAMBDA.mDSimulationParameters__thermostat_coupling, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__barostat = Slot(uri=LAMBDA.barostat, name="mDSimulationParameters__barostat", curie=LAMBDA.curie('barostat'),
                   model_uri=LAMBDA.mDSimulationParameters__barostat, domain=None, range=Optional[str])

slots.mDSimulationParameters__barostat_coupling = Slot(uri=LAMBDA.barostat_coupling, name="mDSimulationParameters__barostat_coupling", curie=LAMBDA.curie('barostat_coupling'),
                   model_uri=LAMBDA.mDSimulationParameters__barostat_coupling, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__temperature = Slot(uri=LAMBDA.temperature, name="mDSimulationParameters__temperature", curie=LAMBDA.curie('temperature'),
                   model_uri=LAMBDA.mDSimulationParameters__temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__pressure = Slot(uri=LAMBDA.pressure, name="mDSimulationParameters__pressure", curie=LAMBDA.curie('pressure'),
                   model_uri=LAMBDA.mDSimulationParameters__pressure, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__timestep = Slot(uri=LAMBDA.timestep, name="mDSimulationParameters__timestep", curie=LAMBDA.curie('timestep'),
                   model_uri=LAMBDA.mDSimulationParameters__timestep, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__constraint_algorithm = Slot(uri=LAMBDA.constraint_algorithm, name="mDSimulationParameters__constraint_algorithm", curie=LAMBDA.curie('constraint_algorithm'),
                   model_uri=LAMBDA.mDSimulationParameters__constraint_algorithm, domain=None, range=Optional[str])

slots.mDSimulationParameters__nonbonded_cutoff = Slot(uri=LAMBDA.nonbonded_cutoff, name="mDSimulationParameters__nonbonded_cutoff", curie=LAMBDA.curie('nonbonded_cutoff'),
                   model_uri=LAMBDA.mDSimulationParameters__nonbonded_cutoff, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__simulation_stage = Slot(uri=LAMBDA.simulation_stage, name="mDSimulationParameters__simulation_stage", curie=LAMBDA.curie('simulation_stage'),
                   model_uri=LAMBDA.mDSimulationParameters__simulation_stage, domain=None, range=Optional[Union[str, "MDStageEnum"]])

slots.mDSimulationParameters__duration_ns = Slot(uri=LAMBDA.duration_ns, name="mDSimulationParameters__duration_ns", curie=LAMBDA.curie('duration_ns'),
                   model_uri=LAMBDA.mDSimulationParameters__duration_ns, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__total_steps = Slot(uri=LAMBDA.total_steps, name="mDSimulationParameters__total_steps", curie=LAMBDA.curie('total_steps'),
                   model_uri=LAMBDA.mDSimulationParameters__total_steps, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__trajectory_output_interval = Slot(uri=LAMBDA.trajectory_output_interval, name="mDSimulationParameters__trajectory_output_interval", curie=LAMBDA.curie('trajectory_output_interval'),
                   model_uri=LAMBDA.mDSimulationParameters__trajectory_output_interval, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__restraint_mask = Slot(uri=LAMBDA.restraint_mask, name="mDSimulationParameters__restraint_mask", curie=LAMBDA.curie('restraint_mask'),
                   model_uri=LAMBDA.mDSimulationParameters__restraint_mask, domain=None, range=Optional[str])

slots.mDSimulationParameters__restraint_force_constant = Slot(uri=LAMBDA.restraint_force_constant, name="mDSimulationParameters__restraint_force_constant", curie=LAMBDA.curie('restraint_force_constant'),
                   model_uri=LAMBDA.mDSimulationParameters__restraint_force_constant, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__minimization_max_cycles = Slot(uri=LAMBDA.minimization_max_cycles, name="mDSimulationParameters__minimization_max_cycles", curie=LAMBDA.curie('minimization_max_cycles'),
                   model_uri=LAMBDA.mDSimulationParameters__minimization_max_cycles, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__minimization_steepest_descent_cycles = Slot(uri=LAMBDA.minimization_steepest_descent_cycles, name="mDSimulationParameters__minimization_steepest_descent_cycles", curie=LAMBDA.curie('minimization_steepest_descent_cycles'),
                   model_uri=LAMBDA.mDSimulationParameters__minimization_steepest_descent_cycles, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__initial_temperature = Slot(uri=LAMBDA.initial_temperature, name="mDSimulationParameters__initial_temperature", curie=LAMBDA.curie('initial_temperature'),
                   model_uri=LAMBDA.mDSimulationParameters__initial_temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__heat_duration_ns = Slot(uri=LAMBDA.heat_duration_ns, name="mDSimulationParameters__heat_duration_ns", curie=LAMBDA.curie('heat_duration_ns'),
                   model_uri=LAMBDA.mDSimulationParameters__heat_duration_ns, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__equil_restrained_duration_ns = Slot(uri=LAMBDA.equil_restrained_duration_ns, name="mDSimulationParameters__equil_restrained_duration_ns", curie=LAMBDA.curie('equil_restrained_duration_ns'),
                   model_uri=LAMBDA.mDSimulationParameters__equil_restrained_duration_ns, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__equil_free_duration_ns = Slot(uri=LAMBDA.equil_free_duration_ns, name="mDSimulationParameters__equil_free_duration_ns", curie=LAMBDA.curie('equil_free_duration_ns'),
                   model_uri=LAMBDA.mDSimulationParameters__equil_free_duration_ns, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.mDSimulationParameters__production_duration_ns = Slot(uri=LAMBDA.production_duration_ns, name="mDSimulationParameters__production_duration_ns", curie=LAMBDA.curie('production_duration_ns'),
                   model_uri=LAMBDA.mDSimulationParameters__production_duration_ns, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fSCCurve__resolution_angstrom = Slot(uri=LAMBDA.resolution_angstrom, name="fSCCurve__resolution_angstrom", curie=LAMBDA.curie('resolution_angstrom'),
                   model_uri=LAMBDA.fSCCurve__resolution_angstrom, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.fSCCurve__fsc_value = Slot(uri=LAMBDA.fsc_value, name="fSCCurve__fsc_value", curie=LAMBDA.curie('fsc_value'),
                   model_uri=LAMBDA.fSCCurve__fsc_value, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.studySampleAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studySampleAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studySampleAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studySampleAssociation__sample_id = Slot(uri=LAMBDA.sample_id, name="studySampleAssociation__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.studySampleAssociation__sample_id, domain=None, range=Union[str, SampleId])

slots.studySampleAssociation__role = Slot(uri=LAMBDA.role, name="studySampleAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.studySampleAssociation__role, domain=None, range=Optional[Union[str, "SampleRoleEnum"]])

slots.studySampleAssociation__date_added = Slot(uri=LAMBDA.date_added, name="studySampleAssociation__date_added", curie=LAMBDA.curie('date_added'),
                   model_uri=LAMBDA.studySampleAssociation__date_added, domain=None, range=Optional[Union[str, XSDDate]])

slots.studyExperimentAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studyExperimentAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studyExperimentAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studyExperimentAssociation__experiment_id = Slot(uri=LAMBDA.experiment_id, name="studyExperimentAssociation__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.studyExperimentAssociation__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.studyWorkflowAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studyWorkflowAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studyWorkflowAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studyWorkflowAssociation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="studyWorkflowAssociation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.studyWorkflowAssociation__workflow_id, domain=None, range=Union[str, WorkflowRunId])

slots.experimentSampleAssociation__experiment_id = Slot(uri=LAMBDA.experiment_id, name="experimentSampleAssociation__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.experimentSampleAssociation__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.experimentSampleAssociation__sample_id = Slot(uri=LAMBDA.sample_id, name="experimentSampleAssociation__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.experimentSampleAssociation__sample_id, domain=None, range=Union[str, SampleId])

slots.experimentSampleAssociation__role = Slot(uri=LAMBDA.role, name="experimentSampleAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.experimentSampleAssociation__role, domain=None, range=Optional[Union[str, "ExperimentSampleRoleEnum"]])

slots.experimentSampleAssociation__preparation_id = Slot(uri=LAMBDA.preparation_id, name="experimentSampleAssociation__preparation_id", curie=LAMBDA.curie('preparation_id'),
                   model_uri=LAMBDA.experimentSampleAssociation__preparation_id, domain=None, range=Optional[Union[str, SamplePreparationId]])

slots.sampleProteinAssociation__sample_id = Slot(uri=LAMBDA.sample_id, name="sampleProteinAssociation__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.sampleProteinAssociation__sample_id, domain=None, range=Union[str, SampleId])

slots.sampleProteinAssociation__protein_id = Slot(uri=LAMBDA.protein_id, name="sampleProteinAssociation__protein_id", curie=LAMBDA.curie('protein_id'),
                   model_uri=LAMBDA.sampleProteinAssociation__protein_id, domain=None, range=Union[str, ProteinId])

slots.sampleProteinAssociation__role = Slot(uri=LAMBDA.role, name="sampleProteinAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.sampleProteinAssociation__role, domain=None, range=Optional[Union[str, "SampleProteinRoleEnum"]])

slots.sampleProteinAssociation__construct_id = Slot(uri=LAMBDA.construct_id, name="sampleProteinAssociation__construct_id", curie=LAMBDA.curie('construct_id'),
                   model_uri=LAMBDA.sampleProteinAssociation__construct_id, domain=None, range=Optional[Union[str, ProteinConstructId]])

slots.sampleProteinAssociation__copy_number = Slot(uri=LAMBDA.copy_number, name="sampleProteinAssociation__copy_number", curie=LAMBDA.curie('copy_number'),
                   model_uri=LAMBDA.sampleProteinAssociation__copy_number, domain=None, range=Optional[int])

slots.sampleProteinAssociation__residue_range = Slot(uri=LAMBDA.residue_range, name="sampleProteinAssociation__residue_range", curie=LAMBDA.curie('residue_range'),
                   model_uri=LAMBDA.sampleProteinAssociation__residue_range, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$'))

slots.sampleProteinAssociation__sequence_coverage = Slot(uri=LAMBDA.sequence_coverage, name="sampleProteinAssociation__sequence_coverage", curie=LAMBDA.curie('sequence_coverage'),
                   model_uri=LAMBDA.sampleProteinAssociation__sequence_coverage, domain=None, range=Optional[float])

slots.sampleProteinAssociation__chain_ids = Slot(uri=LAMBDA.chain_ids, name="sampleProteinAssociation__chain_ids", curie=LAMBDA.curie('chain_ids'),
                   model_uri=LAMBDA.sampleProteinAssociation__chain_ids, domain=None, range=Optional[Union[str, list[str]]])

slots.sampleProteinAssociation__modifications = Slot(uri=LAMBDA.modifications, name="sampleProteinAssociation__modifications", curie=LAMBDA.curie('modifications'),
                   model_uri=LAMBDA.sampleProteinAssociation__modifications, domain=None, range=Optional[Union[str, list[str]]])

slots.sampleProteinAssociation__observed_molecular_weight = Slot(uri=LAMBDA.observed_molecular_weight, name="sampleProteinAssociation__observed_molecular_weight", curie=LAMBDA.curie('observed_molecular_weight'),
                   model_uri=LAMBDA.sampleProteinAssociation__observed_molecular_weight, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sampleNucleicAcidAssociation__sample_id = Slot(uri=LAMBDA.sample_id, name="sampleNucleicAcidAssociation__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__sample_id, domain=None, range=Union[str, SampleId])

slots.sampleNucleicAcidAssociation__nucleic_acid_id = Slot(uri=LAMBDA.nucleic_acid_id, name="sampleNucleicAcidAssociation__nucleic_acid_id", curie=LAMBDA.curie('nucleic_acid_id'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__nucleic_acid_id, domain=None, range=Union[str, NucleicAcidId])

slots.sampleNucleicAcidAssociation__role = Slot(uri=LAMBDA.role, name="sampleNucleicAcidAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__role, domain=None, range=Optional[Union[str, "SampleNucleicAcidRoleEnum"]])

slots.sampleNucleicAcidAssociation__copy_number = Slot(uri=LAMBDA.copy_number, name="sampleNucleicAcidAssociation__copy_number", curie=LAMBDA.curie('copy_number'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__copy_number, domain=None, range=Optional[int])

slots.sampleNucleicAcidAssociation__residue_range = Slot(uri=LAMBDA.residue_range, name="sampleNucleicAcidAssociation__residue_range", curie=LAMBDA.curie('residue_range'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__residue_range, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$'))

slots.sampleNucleicAcidAssociation__sequence_coverage = Slot(uri=LAMBDA.sequence_coverage, name="sampleNucleicAcidAssociation__sequence_coverage", curie=LAMBDA.curie('sequence_coverage'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__sequence_coverage, domain=None, range=Optional[float])

slots.sampleNucleicAcidAssociation__chain_ids = Slot(uri=LAMBDA.chain_ids, name="sampleNucleicAcidAssociation__chain_ids", curie=LAMBDA.curie('chain_ids'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__chain_ids, domain=None, range=Optional[Union[str, list[str]]])

slots.sampleNucleicAcidAssociation__structural_form = Slot(uri=LAMBDA.structural_form, name="sampleNucleicAcidAssociation__structural_form", curie=LAMBDA.curie('structural_form'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__structural_form, domain=None, range=Optional[Union[str, "NucleicAcidFormEnum"]])

slots.sampleNucleicAcidAssociation__source_method = Slot(uri=LAMBDA.source_method, name="sampleNucleicAcidAssociation__source_method", curie=LAMBDA.curie('source_method'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__source_method, domain=None, range=Optional[Union[str, "NucleicAcidSourceEnum"]])

slots.sampleNucleicAcidAssociation__modifications = Slot(uri=LAMBDA.modifications, name="sampleNucleicAcidAssociation__modifications", curie=LAMBDA.curie('modifications'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__modifications, domain=None, range=Optional[Union[str, list[str]]])

slots.sampleNucleicAcidAssociation__observed_molecular_weight = Slot(uri=LAMBDA.observed_molecular_weight, name="sampleNucleicAcidAssociation__observed_molecular_weight", curie=LAMBDA.curie('observed_molecular_weight'),
                   model_uri=LAMBDA.sampleNucleicAcidAssociation__observed_molecular_weight, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sampleComponentInteraction__sample_id = Slot(uri=LAMBDA.sample_id, name="sampleComponentInteraction__sample_id", curie=LAMBDA.curie('sample_id'),
                   model_uri=LAMBDA.sampleComponentInteraction__sample_id, domain=None, range=Union[str, SampleId])

slots.sampleComponentInteraction__subject_id = Slot(uri=LAMBDA.subject_id, name="sampleComponentInteraction__subject_id", curie=LAMBDA.curie('subject_id'),
                   model_uri=LAMBDA.sampleComponentInteraction__subject_id, domain=None, range=Union[str, SampleComponentId])

slots.sampleComponentInteraction__object_id = Slot(uri=LAMBDA.object_id, name="sampleComponentInteraction__object_id", curie=LAMBDA.curie('object_id'),
                   model_uri=LAMBDA.sampleComponentInteraction__object_id, domain=None, range=Union[str, SampleComponentId])

slots.sampleComponentInteraction__interaction_type = Slot(uri=LAMBDA.interaction_type, name="sampleComponentInteraction__interaction_type", curie=LAMBDA.curie('interaction_type'),
                   model_uri=LAMBDA.sampleComponentInteraction__interaction_type, domain=None, range=Union[str, "ComponentInteractionTypeEnum"])

slots.sampleComponentInteraction__interaction_status = Slot(uri=LAMBDA.interaction_status, name="sampleComponentInteraction__interaction_status", curie=LAMBDA.curie('interaction_status'),
                   model_uri=LAMBDA.sampleComponentInteraction__interaction_status, domain=None, range=Optional[Union[str, "InteractionStatusEnum"]])

slots.sampleComponentInteraction__stoichiometry = Slot(uri=LAMBDA.stoichiometry, name="sampleComponentInteraction__stoichiometry", curie=LAMBDA.curie('stoichiometry'),
                   model_uri=LAMBDA.sampleComponentInteraction__stoichiometry, domain=None, range=Optional[str],
                   pattern=re.compile(r'^([0-9]+(\.[0-9]+)?|n):([0-9]+(\.[0-9]+)?|n)$'))

slots.sampleComponentInteraction__subject_site = Slot(uri=LAMBDA.subject_site, name="sampleComponentInteraction__subject_site", curie=LAMBDA.curie('subject_site'),
                   model_uri=LAMBDA.sampleComponentInteraction__subject_site, domain=None, range=Optional[str])

slots.sampleComponentInteraction__object_site = Slot(uri=LAMBDA.object_site, name="sampleComponentInteraction__object_site", curie=LAMBDA.curie('object_site'),
                   model_uri=LAMBDA.sampleComponentInteraction__object_site, domain=None, range=Optional[str])

slots.sampleComponentInteraction__affinity = Slot(uri=LAMBDA.affinity, name="sampleComponentInteraction__affinity", curie=LAMBDA.curie('affinity'),
                   model_uri=LAMBDA.sampleComponentInteraction__affinity, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.sampleComponentInteraction__affinity_type = Slot(uri=LAMBDA.affinity_type, name="sampleComponentInteraction__affinity_type", curie=LAMBDA.curie('affinity_type'),
                   model_uri=LAMBDA.sampleComponentInteraction__affinity_type, domain=None, range=Optional[Union[str, "BindingAffinityTypeEnum"]])

slots.sampleComponentInteraction__evidence = Slot(uri=LAMBDA.evidence, name="sampleComponentInteraction__evidence", curie=LAMBDA.curie('evidence'),
                   model_uri=LAMBDA.sampleComponentInteraction__evidence, domain=None, range=Optional[Union[Union[str, "InteractionEvidenceEnum"], list[Union[str, "InteractionEvidenceEnum"]]]])

slots.sampleComponentInteraction__description = Slot(uri=LAMBDA.description, name="sampleComponentInteraction__description", curie=LAMBDA.curie('description'),
                   model_uri=LAMBDA.sampleComponentInteraction__description, domain=None, range=Optional[str])

slots.experimentInstrumentAssociation__experiment_id = Slot(uri=LAMBDA.experiment_id, name="experimentInstrumentAssociation__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.experimentInstrumentAssociation__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.experimentInstrumentAssociation__instrument_id = Slot(uri=LAMBDA.instrument_id, name="experimentInstrumentAssociation__instrument_id", curie=LAMBDA.curie('instrument_id'),
                   model_uri=LAMBDA.experimentInstrumentAssociation__instrument_id, domain=None, range=Union[str, InstrumentId])

slots.experimentInstrumentAssociation__role = Slot(uri=LAMBDA.role, name="experimentInstrumentAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.experimentInstrumentAssociation__role, domain=None, range=Optional[Union[str, "InstrumentRoleEnum"]])

slots.workflowExperimentAssociation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="workflowExperimentAssociation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.workflowExperimentAssociation__workflow_id, domain=None, range=Union[str, WorkflowRunId])

slots.workflowExperimentAssociation__experiment_id = Slot(uri=LAMBDA.experiment_id, name="workflowExperimentAssociation__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.workflowExperimentAssociation__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.workflowInputAssociation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="workflowInputAssociation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.workflowInputAssociation__workflow_id, domain=None, range=Union[str, WorkflowRunId])

slots.workflowInputAssociation__file_id = Slot(uri=LAMBDA.file_id, name="workflowInputAssociation__file_id", curie=LAMBDA.curie('file_id'),
                   model_uri=LAMBDA.workflowInputAssociation__file_id, domain=None, range=Union[str, DataFileId])

slots.workflowInputAssociation__input_type = Slot(uri=LAMBDA.input_type, name="workflowInputAssociation__input_type", curie=LAMBDA.curie('input_type'),
                   model_uri=LAMBDA.workflowInputAssociation__input_type, domain=None, range=Optional[Union[str, "InputTypeEnum"]])

slots.workflowOutputAssociation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="workflowOutputAssociation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.workflowOutputAssociation__workflow_id, domain=None, range=Union[str, WorkflowRunId])

slots.workflowOutputAssociation__file_id = Slot(uri=LAMBDA.file_id, name="workflowOutputAssociation__file_id", curie=LAMBDA.curie('file_id'),
                   model_uri=LAMBDA.workflowOutputAssociation__file_id, domain=None, range=Union[str, DataFileId])

slots.workflowOutputAssociation__output_type = Slot(uri=LAMBDA.output_type, name="workflowOutputAssociation__output_type", curie=LAMBDA.curie('output_type'),
                   model_uri=LAMBDA.workflowOutputAssociation__output_type, domain=None, range=Optional[Union[str, "OutputTypeEnum"]])

slots.workflowOutputAssociation__conformational_state = Slot(uri=LAMBDA.conformational_state, name="workflowOutputAssociation__conformational_state", curie=LAMBDA.curie('conformational_state'),
                   model_uri=LAMBDA.workflowOutputAssociation__conformational_state, domain=None, range=Optional[str])

slots.workflowOutputAssociation__number_of_particles = Slot(uri=LAMBDA.number_of_particles, name="workflowOutputAssociation__number_of_particles", curie=LAMBDA.curie('number_of_particles'),
                   model_uri=LAMBDA.workflowOutputAssociation__number_of_particles, domain=None, range=Optional[int])

slots.studyPersonAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studyPersonAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studyPersonAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studyPersonAssociation__person_id = Slot(uri=LAMBDA.person_id, name="studyPersonAssociation__person_id", curie=LAMBDA.curie('person_id'),
                   model_uri=LAMBDA.studyPersonAssociation__person_id, domain=None, range=Union[str, PersonId])

slots.studyPersonAssociation__role = Slot(uri=LAMBDA.role, name="studyPersonAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.studyPersonAssociation__role, domain=None, range=Optional[Union[str, "PersonRoleEnum"]])

slots.studyPersonAssociation__author_position = Slot(uri=LAMBDA.author_position, name="studyPersonAssociation__author_position", curie=LAMBDA.curie('author_position'),
                   model_uri=LAMBDA.studyPersonAssociation__author_position, domain=None, range=Optional[int])

slots.studyPersonAssociation__corresponding = Slot(uri=LAMBDA.corresponding, name="studyPersonAssociation__corresponding", curie=LAMBDA.curie('corresponding'),
                   model_uri=LAMBDA.studyPersonAssociation__corresponding, domain=None, range=Optional[Union[bool, Bool]])

slots.studyPersonAssociation__primary_author = Slot(uri=LAMBDA.primary_author, name="studyPersonAssociation__primary_author", curie=LAMBDA.curie('primary_author'),
                   model_uri=LAMBDA.studyPersonAssociation__primary_author, domain=None, range=Optional[Union[bool, Bool]])

slots.experimentPersonAssociation__experiment_id = Slot(uri=LAMBDA.experiment_id, name="experimentPersonAssociation__experiment_id", curie=LAMBDA.curie('experiment_id'),
                   model_uri=LAMBDA.experimentPersonAssociation__experiment_id, domain=None, range=Union[str, ExperimentRunId])

slots.experimentPersonAssociation__person_id = Slot(uri=LAMBDA.person_id, name="experimentPersonAssociation__person_id", curie=LAMBDA.curie('person_id'),
                   model_uri=LAMBDA.experimentPersonAssociation__person_id, domain=None, range=Union[str, PersonId])

slots.experimentPersonAssociation__role = Slot(uri=LAMBDA.role, name="experimentPersonAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.experimentPersonAssociation__role, domain=None, range=Optional[Union[str, "PersonRoleEnum"]])

slots.workflowPersonAssociation__workflow_id = Slot(uri=LAMBDA.workflow_id, name="workflowPersonAssociation__workflow_id", curie=LAMBDA.curie('workflow_id'),
                   model_uri=LAMBDA.workflowPersonAssociation__workflow_id, domain=None, range=Union[str, WorkflowRunId])

slots.workflowPersonAssociation__person_id = Slot(uri=LAMBDA.person_id, name="workflowPersonAssociation__person_id", curie=LAMBDA.curie('person_id'),
                   model_uri=LAMBDA.workflowPersonAssociation__person_id, domain=None, range=Union[str, PersonId])

slots.workflowPersonAssociation__role = Slot(uri=LAMBDA.role, name="workflowPersonAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.workflowPersonAssociation__role, domain=None, range=Optional[Union[str, "PersonRoleEnum"]])

slots.spatialAnnotationPersonAssociation__annotation_id = Slot(uri=LAMBDA.annotation_id, name="spatialAnnotationPersonAssociation__annotation_id", curie=LAMBDA.curie('annotation_id'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__annotation_id, domain=None, range=Union[str, SpatialAnnotationId])

slots.spatialAnnotationPersonAssociation__person_id = Slot(uri=LAMBDA.person_id, name="spatialAnnotationPersonAssociation__person_id", curie=LAMBDA.curie('person_id'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__person_id, domain=None, range=Union[str, PersonId])

slots.spatialAnnotationPersonAssociation__role = Slot(uri=LAMBDA.role, name="spatialAnnotationPersonAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__role, domain=None, range=Optional[Union[str, "PersonRoleEnum"]])

slots.spatialAnnotationPersonAssociation__author_position = Slot(uri=LAMBDA.author_position, name="spatialAnnotationPersonAssociation__author_position", curie=LAMBDA.curie('author_position'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__author_position, domain=None, range=Optional[int])

slots.spatialAnnotationPersonAssociation__corresponding = Slot(uri=LAMBDA.corresponding, name="spatialAnnotationPersonAssociation__corresponding", curie=LAMBDA.curie('corresponding'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__corresponding, domain=None, range=Optional[Union[bool, Bool]])

slots.spatialAnnotationPersonAssociation__primary_author = Slot(uri=LAMBDA.primary_author, name="spatialAnnotationPersonAssociation__primary_author", curie=LAMBDA.curie('primary_author'),
                   model_uri=LAMBDA.spatialAnnotationPersonAssociation__primary_author, domain=None, range=Optional[Union[bool, Bool]])

slots.annotationShapeFileAssociation__shape_id = Slot(uri=LAMBDA.shape_id, name="annotationShapeFileAssociation__shape_id", curie=LAMBDA.curie('shape_id'),
                   model_uri=LAMBDA.annotationShapeFileAssociation__shape_id, domain=None, range=Union[str, AnnotationShapeId])

slots.annotationShapeFileAssociation__file_id = Slot(uri=LAMBDA.file_id, name="annotationShapeFileAssociation__file_id", curie=LAMBDA.curie('file_id'),
                   model_uri=LAMBDA.annotationShapeFileAssociation__file_id, domain=None, range=Union[str, DataFileId])

slots.annotationShapeFileAssociation__mask_label = Slot(uri=LAMBDA.mask_label, name="annotationShapeFileAssociation__mask_label", curie=LAMBDA.curie('mask_label'),
                   model_uri=LAMBDA.annotationShapeFileAssociation__mask_label, domain=None, range=Optional[int])

slots.annotationFileReconstructionAssociation__file_id = Slot(uri=LAMBDA.file_id, name="annotationFileReconstructionAssociation__file_id", curie=LAMBDA.curie('file_id'),
                   model_uri=LAMBDA.annotationFileReconstructionAssociation__file_id, domain=None, range=Union[str, DataFileId])

slots.annotationFileReconstructionAssociation__tomogram_id = Slot(uri=LAMBDA.tomogram_id, name="annotationFileReconstructionAssociation__tomogram_id", curie=LAMBDA.curie('tomogram_id'),
                   model_uri=LAMBDA.annotationFileReconstructionAssociation__tomogram_id, domain=None, range=Optional[Union[str, TomogramId]])

slots.annotationFileReconstructionAssociation__alignment_id = Slot(uri=LAMBDA.alignment_id, name="annotationFileReconstructionAssociation__alignment_id", curie=LAMBDA.curie('alignment_id'),
                   model_uri=LAMBDA.annotationFileReconstructionAssociation__alignment_id, domain=None, range=Optional[Union[str, TiltSeriesAlignmentId]])

slots.annotationFileReconstructionAssociation__voxel_spacing = Slot(uri=LAMBDA.voxel_spacing, name="annotationFileReconstructionAssociation__voxel_spacing", curie=LAMBDA.curie('voxel_spacing'),
                   model_uri=LAMBDA.annotationFileReconstructionAssociation__voxel_spacing, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.studyOrganizationAssociation__study_id = Slot(uri=LAMBDA.study_id, name="studyOrganizationAssociation__study_id", curie=LAMBDA.curie('study_id'),
                   model_uri=LAMBDA.studyOrganizationAssociation__study_id, domain=None, range=Union[str, StudyId])

slots.studyOrganizationAssociation__organization_id = Slot(uri=LAMBDA.organization_id, name="studyOrganizationAssociation__organization_id", curie=LAMBDA.curie('organization_id'),
                   model_uri=LAMBDA.studyOrganizationAssociation__organization_id, domain=None, range=Union[str, OrganizationId])

slots.studyOrganizationAssociation__role = Slot(uri=LAMBDA.role, name="studyOrganizationAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.studyOrganizationAssociation__role, domain=None, range=Optional[Union[str, "OrganizationRoleEnum"]])

slots.studyOrganizationAssociation__award_number = Slot(uri=LAMBDA.award_number, name="studyOrganizationAssociation__award_number", curie=LAMBDA.curie('award_number'),
                   model_uri=LAMBDA.studyOrganizationAssociation__award_number, domain=None, range=Optional[str])

slots.personOrganizationAssociation__person_id = Slot(uri=LAMBDA.person_id, name="personOrganizationAssociation__person_id", curie=LAMBDA.curie('person_id'),
                   model_uri=LAMBDA.personOrganizationAssociation__person_id, domain=None, range=Union[str, PersonId])

slots.personOrganizationAssociation__organization_id = Slot(uri=LAMBDA.organization_id, name="personOrganizationAssociation__organization_id", curie=LAMBDA.curie('organization_id'),
                   model_uri=LAMBDA.personOrganizationAssociation__organization_id, domain=None, range=Union[str, OrganizationId])

slots.personOrganizationAssociation__role = Slot(uri=LAMBDA.role, name="personOrganizationAssociation__role", curie=LAMBDA.curie('role'),
                   model_uri=LAMBDA.personOrganizationAssociation__role, domain=None, range=Optional[Union[str, "OrganizationRoleEnum"]])

slots.personOrganizationAssociation__start_date = Slot(uri=LAMBDA.start_date, name="personOrganizationAssociation__start_date", curie=LAMBDA.curie('start_date'),
                   model_uri=LAMBDA.personOrganizationAssociation__start_date, domain=None, range=Optional[str])

slots.personOrganizationAssociation__end_date = Slot(uri=LAMBDA.end_date, name="personOrganizationAssociation__end_date", curie=LAMBDA.curie('end_date'),
                   model_uri=LAMBDA.personOrganizationAssociation__end_date, domain=None, range=Optional[str])

slots.attributeValue__attribute = Slot(uri=LAMBDA.attribute, name="attributeValue__attribute", curie=LAMBDA.curie('attribute'),
                   model_uri=LAMBDA.attributeValue__attribute, domain=None, range=Optional[Union[dict, Attribute]])

slots.attributeValue__raw_value = Slot(uri=LAMBDA.raw_value, name="attributeValue__raw_value", curie=LAMBDA.curie('raw_value'),
                   model_uri=LAMBDA.attributeValue__raw_value, domain=None, range=Optional[str])

slots.attribute__id = Slot(uri=LAMBDA.id, name="attribute__id", curie=LAMBDA.curie('id'),
                   model_uri=LAMBDA.attribute__id, domain=None, range=Optional[str])

slots.attribute__label = Slot(uri=LAMBDA.label, name="attribute__label", curie=LAMBDA.curie('label'),
                   model_uri=LAMBDA.attribute__label, domain=None, range=str)

slots.textValue__value = Slot(uri=LAMBDA.value, name="textValue__value", curie=LAMBDA.curie('value'),
                   model_uri=LAMBDA.textValue__value, domain=None, range=str)

slots.textValue__value_cv_id = Slot(uri=LAMBDA.value_cv_id, name="textValue__value_cv_id", curie=LAMBDA.curie('value_cv_id'),
                   model_uri=LAMBDA.textValue__value_cv_id, domain=None, range=Optional[Union[str, Curie]])

slots.dateTimeValue__value = Slot(uri=LAMBDA.value, name="dateTimeValue__value", curie=LAMBDA.curie('value'),
                   model_uri=LAMBDA.dateTimeValue__value, domain=None, range=str)

slots.proteinAnnotation__protein_id = Slot(uri=LAMBDA['functional_annotation/protein_id'], name="proteinAnnotation__protein_id", curie=LAMBDA.curie('functional_annotation/protein_id'),
                   model_uri=LAMBDA.proteinAnnotation__protein_id, domain=None, range=str,
                   pattern=re.compile(r'^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$'))

slots.proteinAnnotation__pdb_entry = Slot(uri=LAMBDA['functional_annotation/pdb_entry'], name="proteinAnnotation__pdb_entry", curie=LAMBDA.curie('functional_annotation/pdb_entry'),
                   model_uri=LAMBDA.proteinAnnotation__pdb_entry, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9][A-Za-z0-9]{3}$'))

slots.proteinAnnotation__chain_id = Slot(uri=LAMBDA['functional_annotation/chain_id'], name="proteinAnnotation__chain_id", curie=LAMBDA.curie('functional_annotation/chain_id'),
                   model_uri=LAMBDA.proteinAnnotation__chain_id, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[A-Za-z0-9]+$'))

slots.proteinAnnotation__residue_range = Slot(uri=LAMBDA['functional_annotation/residue_range'], name="proteinAnnotation__residue_range", curie=LAMBDA.curie('functional_annotation/residue_range'),
                   model_uri=LAMBDA.proteinAnnotation__residue_range, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$'))

slots.proteinAnnotation__confidence_score = Slot(uri=LAMBDA['functional_annotation/confidence_score'], name="proteinAnnotation__confidence_score", curie=LAMBDA.curie('functional_annotation/confidence_score'),
                   model_uri=LAMBDA.proteinAnnotation__confidence_score, domain=None, range=Optional[float])

slots.proteinAnnotation__evidence_type = Slot(uri=LAMBDA['functional_annotation/evidence_type'], name="proteinAnnotation__evidence_type", curie=LAMBDA.curie('functional_annotation/evidence_type'),
                   model_uri=LAMBDA.proteinAnnotation__evidence_type, domain=None, range=Optional[Union[str, "EvidenceTypeEnum"]])

slots.proteinAnnotation__evidence_code = Slot(uri=LAMBDA['functional_annotation/evidence_code'], name="proteinAnnotation__evidence_code", curie=LAMBDA.curie('functional_annotation/evidence_code'),
                   model_uri=LAMBDA.proteinAnnotation__evidence_code, domain=None, range=Optional[Union[str, URIorCURIE]])

slots.proteinAnnotation__source_database = Slot(uri=LAMBDA['functional_annotation/source_database'], name="proteinAnnotation__source_database", curie=LAMBDA.curie('functional_annotation/source_database'),
                   model_uri=LAMBDA.proteinAnnotation__source_database, domain=None, range=Optional[Union[str, "AnnotationSourceEnum"]])

slots.proteinAnnotation__annotation_method = Slot(uri=LAMBDA['functional_annotation/annotation_method'], name="proteinAnnotation__annotation_method", curie=LAMBDA.curie('functional_annotation/annotation_method'),
                   model_uri=LAMBDA.proteinAnnotation__annotation_method, domain=None, range=Optional[str])

slots.proteinAnnotation__publication_ids = Slot(uri=LAMBDA['functional_annotation/publication_ids'], name="proteinAnnotation__publication_ids", curie=LAMBDA.curie('functional_annotation/publication_ids'),
                   model_uri=LAMBDA.proteinAnnotation__publication_ids, domain=None, range=Optional[Union[str, list[str]]],
                   pattern=re.compile(r'^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$'))

slots.functionalSite__site_type = Slot(uri=LAMBDA['functional_annotation/site_type'], name="functionalSite__site_type", curie=LAMBDA.curie('functional_annotation/site_type'),
                   model_uri=LAMBDA.functionalSite__site_type, domain=None, range=Union[str, "FunctionalSiteTypeEnum"])

slots.functionalSite__site_name = Slot(uri=LAMBDA['functional_annotation/site_name'], name="functionalSite__site_name", curie=LAMBDA.curie('functional_annotation/site_name'),
                   model_uri=LAMBDA.functionalSite__site_name, domain=None, range=Optional[str])

slots.functionalSite__residues = Slot(uri=LAMBDA['functional_annotation/residues'], name="functionalSite__residues", curie=LAMBDA.curie('functional_annotation/residues'),
                   model_uri=LAMBDA.functionalSite__residues, domain=None, range=Optional[Union[str, list[str]]])

slots.functionalSite__ligand_interactions = Slot(uri=LAMBDA['functional_annotation/ligand_interactions'], name="functionalSite__ligand_interactions", curie=LAMBDA.curie('functional_annotation/ligand_interactions'),
                   model_uri=LAMBDA.functionalSite__ligand_interactions, domain=None, range=Optional[Union[Union[dict, LigandInteraction], list[Union[dict, LigandInteraction]]]])

slots.functionalSite__conservation_score = Slot(uri=LAMBDA['functional_annotation/conservation_score'], name="functionalSite__conservation_score", curie=LAMBDA.curie('functional_annotation/conservation_score'),
                   model_uri=LAMBDA.functionalSite__conservation_score, domain=None, range=Optional[float])

slots.functionalSite__functional_importance = Slot(uri=LAMBDA['functional_annotation/functional_importance'], name="functionalSite__functional_importance", curie=LAMBDA.curie('functional_annotation/functional_importance'),
                   model_uri=LAMBDA.functionalSite__functional_importance, domain=None, range=Optional[str])

slots.functionalSite__go_terms = Slot(uri=LAMBDA['functional_annotation/go_terms'], name="functionalSite__go_terms", curie=LAMBDA.curie('functional_annotation/go_terms'),
                   model_uri=LAMBDA.functionalSite__go_terms, domain=None, range=Optional[Union[Union[str, URIorCURIE], list[Union[str, URIorCURIE]]]])

slots.functionalSite__ec_number = Slot(uri=LAMBDA['functional_annotation/ec_number'], name="functionalSite__ec_number", curie=LAMBDA.curie('functional_annotation/ec_number'),
                   model_uri=LAMBDA.functionalSite__ec_number, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$'))

slots.structuralFeature__feature_type = Slot(uri=LAMBDA['functional_annotation/feature_type'], name="structuralFeature__feature_type", curie=LAMBDA.curie('functional_annotation/feature_type'),
                   model_uri=LAMBDA.structuralFeature__feature_type, domain=None, range=Union[str, "StructuralFeatureTypeEnum"])

slots.structuralFeature__secondary_structure = Slot(uri=LAMBDA['functional_annotation/secondary_structure'], name="structuralFeature__secondary_structure", curie=LAMBDA.curie('functional_annotation/secondary_structure'),
                   model_uri=LAMBDA.structuralFeature__secondary_structure, domain=None, range=Optional[Union[str, "SecondaryStructureEnum"]])

slots.structuralFeature__solvent_accessibility = Slot(uri=LAMBDA['functional_annotation/solvent_accessibility'], name="structuralFeature__solvent_accessibility", curie=LAMBDA.curie('functional_annotation/solvent_accessibility'),
                   model_uri=LAMBDA.structuralFeature__solvent_accessibility, domain=None, range=Optional[float])

slots.structuralFeature__backbone_flexibility = Slot(uri=LAMBDA['functional_annotation/backbone_flexibility'], name="structuralFeature__backbone_flexibility", curie=LAMBDA.curie('functional_annotation/backbone_flexibility'),
                   model_uri=LAMBDA.structuralFeature__backbone_flexibility, domain=None, range=Optional[float])

slots.structuralFeature__disorder_probability = Slot(uri=LAMBDA['functional_annotation/disorder_probability'], name="structuralFeature__disorder_probability", curie=LAMBDA.curie('functional_annotation/disorder_probability'),
                   model_uri=LAMBDA.structuralFeature__disorder_probability, domain=None, range=Optional[float])

slots.structuralFeature__conformational_state = Slot(uri=LAMBDA['functional_annotation/conformational_state'], name="structuralFeature__conformational_state", curie=LAMBDA.curie('functional_annotation/conformational_state'),
                   model_uri=LAMBDA.structuralFeature__conformational_state, domain=None, range=Optional[Union[str, "ConformationalStateEnum"]])

slots.structuralFeature__structural_motif = Slot(uri=LAMBDA['functional_annotation/structural_motif'], name="structuralFeature__structural_motif", curie=LAMBDA.curie('functional_annotation/structural_motif'),
                   model_uri=LAMBDA.structuralFeature__structural_motif, domain=None, range=Optional[str])

slots.structuralFeature__domain_assignment = Slot(uri=LAMBDA['functional_annotation/domain_assignment'], name="structuralFeature__domain_assignment", curie=LAMBDA.curie('functional_annotation/domain_assignment'),
                   model_uri=LAMBDA.structuralFeature__domain_assignment, domain=None, range=Optional[str])

slots.structuralFeature__domain_id = Slot(uri=LAMBDA['functional_annotation/domain_id'], name="structuralFeature__domain_id", curie=LAMBDA.curie('functional_annotation/domain_id'),
                   model_uri=LAMBDA.structuralFeature__domain_id, domain=None, range=Optional[str])

slots.ligandInteraction__ligand_id = Slot(uri=LAMBDA['functional_annotation/ligand_id'], name="ligandInteraction__ligand_id", curie=LAMBDA.curie('functional_annotation/ligand_id'),
                   model_uri=LAMBDA.ligandInteraction__ligand_id, domain=None, range=Union[str, URIorCURIE])

slots.ligandInteraction__ligand_name = Slot(uri=LAMBDA['functional_annotation/ligand_name'], name="ligandInteraction__ligand_name", curie=LAMBDA.curie('functional_annotation/ligand_name'),
                   model_uri=LAMBDA.ligandInteraction__ligand_name, domain=None, range=str)

slots.ligandInteraction__ligand_smiles = Slot(uri=LAMBDA['functional_annotation/ligand_smiles'], name="ligandInteraction__ligand_smiles", curie=LAMBDA.curie('functional_annotation/ligand_smiles'),
                   model_uri=LAMBDA.ligandInteraction__ligand_smiles, domain=None, range=Optional[Union[str, SmilesString]])

slots.ligandInteraction__binding_affinity = Slot(uri=LAMBDA['functional_annotation/binding_affinity'], name="ligandInteraction__binding_affinity", curie=LAMBDA.curie('functional_annotation/binding_affinity'),
                   model_uri=LAMBDA.ligandInteraction__binding_affinity, domain=None, range=Optional[float])

slots.ligandInteraction__binding_affinity_type = Slot(uri=LAMBDA['functional_annotation/binding_affinity_type'], name="ligandInteraction__binding_affinity_type", curie=LAMBDA.curie('functional_annotation/binding_affinity_type'),
                   model_uri=LAMBDA.ligandInteraction__binding_affinity_type, domain=None, range=Optional[Union[str, "BindingAffinityTypeEnum"]])

slots.ligandInteraction__binding_affinity_unit = Slot(uri=LAMBDA['functional_annotation/binding_affinity_unit'], name="ligandInteraction__binding_affinity_unit", curie=LAMBDA.curie('functional_annotation/binding_affinity_unit'),
                   model_uri=LAMBDA.ligandInteraction__binding_affinity_unit, domain=None, range=Optional[Union[str, "AffinityUnitEnum"]])

slots.ligandInteraction__interaction_type = Slot(uri=LAMBDA['functional_annotation/interaction_type'], name="ligandInteraction__interaction_type", curie=LAMBDA.curie('functional_annotation/interaction_type'),
                   model_uri=LAMBDA.ligandInteraction__interaction_type, domain=None, range=Optional[Union[str, "InteractionTypeEnum"]])

slots.ligandInteraction__binding_site_residues = Slot(uri=LAMBDA['functional_annotation/binding_site_residues'], name="ligandInteraction__binding_site_residues", curie=LAMBDA.curie('functional_annotation/binding_site_residues'),
                   model_uri=LAMBDA.ligandInteraction__binding_site_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.ligandInteraction__is_cofactor = Slot(uri=LAMBDA['functional_annotation/is_cofactor'], name="ligandInteraction__is_cofactor", curie=LAMBDA.curie('functional_annotation/is_cofactor'),
                   model_uri=LAMBDA.ligandInteraction__is_cofactor, domain=None, range=Optional[Union[bool, Bool]])

slots.ligandInteraction__is_drug_like = Slot(uri=LAMBDA['functional_annotation/is_drug_like'], name="ligandInteraction__is_drug_like", curie=LAMBDA.curie('functional_annotation/is_drug_like'),
                   model_uri=LAMBDA.ligandInteraction__is_drug_like, domain=None, range=Optional[Union[bool, Bool]])

slots.ligandInteraction__druggability_score = Slot(uri=LAMBDA['functional_annotation/druggability_score'], name="ligandInteraction__druggability_score", curie=LAMBDA.curie('functional_annotation/druggability_score'),
                   model_uri=LAMBDA.ligandInteraction__druggability_score, domain=None, range=Optional[float])

slots.ligandInteraction__interaction_distance = Slot(uri=LAMBDA['functional_annotation/interaction_distance'], name="ligandInteraction__interaction_distance", curie=LAMBDA.curie('functional_annotation/interaction_distance'),
                   model_uri=LAMBDA.ligandInteraction__interaction_distance, domain=None, range=Optional[float])

slots.proteinProteinInteraction__partner_protein_id = Slot(uri=LAMBDA['functional_annotation/partner_protein_id'], name="proteinProteinInteraction__partner_protein_id", curie=LAMBDA.curie('functional_annotation/partner_protein_id'),
                   model_uri=LAMBDA.proteinProteinInteraction__partner_protein_id, domain=None, range=str)

slots.proteinProteinInteraction__partner_chain_id = Slot(uri=LAMBDA['functional_annotation/partner_chain_id'], name="proteinProteinInteraction__partner_chain_id", curie=LAMBDA.curie('functional_annotation/partner_chain_id'),
                   model_uri=LAMBDA.proteinProteinInteraction__partner_chain_id, domain=None, range=Optional[str])

slots.proteinProteinInteraction__interface_residues = Slot(uri=LAMBDA['functional_annotation/interface_residues'], name="proteinProteinInteraction__interface_residues", curie=LAMBDA.curie('functional_annotation/interface_residues'),
                   model_uri=LAMBDA.proteinProteinInteraction__interface_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.proteinProteinInteraction__partner_interface_residues = Slot(uri=LAMBDA['functional_annotation/partner_interface_residues'], name="proteinProteinInteraction__partner_interface_residues", curie=LAMBDA.curie('functional_annotation/partner_interface_residues'),
                   model_uri=LAMBDA.proteinProteinInteraction__partner_interface_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.proteinProteinInteraction__interface_area = Slot(uri=LAMBDA['functional_annotation/interface_area'], name="proteinProteinInteraction__interface_area", curie=LAMBDA.curie('functional_annotation/interface_area'),
                   model_uri=LAMBDA.proteinProteinInteraction__interface_area, domain=None, range=Optional[float])

slots.proteinProteinInteraction__binding_energy = Slot(uri=LAMBDA['functional_annotation/binding_energy'], name="proteinProteinInteraction__binding_energy", curie=LAMBDA.curie('functional_annotation/binding_energy'),
                   model_uri=LAMBDA.proteinProteinInteraction__binding_energy, domain=None, range=Optional[float])

slots.proteinProteinInteraction__dissociation_constant = Slot(uri=LAMBDA['functional_annotation/dissociation_constant'], name="proteinProteinInteraction__dissociation_constant", curie=LAMBDA.curie('functional_annotation/dissociation_constant'),
                   model_uri=LAMBDA.proteinProteinInteraction__dissociation_constant, domain=None, range=Optional[float])

slots.proteinProteinInteraction__complex_stability = Slot(uri=LAMBDA['functional_annotation/complex_stability'], name="proteinProteinInteraction__complex_stability", curie=LAMBDA.curie('functional_annotation/complex_stability'),
                   model_uri=LAMBDA.proteinProteinInteraction__complex_stability, domain=None, range=Optional[Union[str, "ComplexStabilityEnum"]])

slots.proteinProteinInteraction__biological_assembly = Slot(uri=LAMBDA['functional_annotation/biological_assembly'], name="proteinProteinInteraction__biological_assembly", curie=LAMBDA.curie('functional_annotation/biological_assembly'),
                   model_uri=LAMBDA.proteinProteinInteraction__biological_assembly, domain=None, range=Optional[Union[bool, Bool]])

slots.proteinProteinInteraction__interaction_evidence = Slot(uri=LAMBDA['functional_annotation/interaction_evidence'], name="proteinProteinInteraction__interaction_evidence", curie=LAMBDA.curie('functional_annotation/interaction_evidence'),
                   model_uri=LAMBDA.proteinProteinInteraction__interaction_evidence, domain=None, range=Optional[Union[Union[str, "InteractionEvidenceEnum"], list[Union[str, "InteractionEvidenceEnum"]]]])

slots.mutationEffect__mutation = Slot(uri=LAMBDA['functional_annotation/mutation'], name="mutationEffect__mutation", curie=LAMBDA.curie('functional_annotation/mutation'),
                   model_uri=LAMBDA.mutationEffect__mutation, domain=None, range=str,
                   pattern=re.compile(r'^[A-Z][0-9]+[A-Z]$'))

slots.mutationEffect__mutation_type = Slot(uri=LAMBDA['functional_annotation/mutation_type'], name="mutationEffect__mutation_type", curie=LAMBDA.curie('functional_annotation/mutation_type'),
                   model_uri=LAMBDA.mutationEffect__mutation_type, domain=None, range=Optional[Union[str, "MutationTypeEnum"]])

slots.mutationEffect__effect_on_stability = Slot(uri=LAMBDA['functional_annotation/effect_on_stability'], name="mutationEffect__effect_on_stability", curie=LAMBDA.curie('functional_annotation/effect_on_stability'),
                   model_uri=LAMBDA.mutationEffect__effect_on_stability, domain=None, range=Optional[Union[str, "StabilityEffectEnum"]])

slots.mutationEffect__delta_delta_g = Slot(uri=LAMBDA['functional_annotation/delta_delta_g'], name="mutationEffect__delta_delta_g", curie=LAMBDA.curie('functional_annotation/delta_delta_g'),
                   model_uri=LAMBDA.mutationEffect__delta_delta_g, domain=None, range=Optional[float])

slots.mutationEffect__effect_on_function = Slot(uri=LAMBDA['functional_annotation/effect_on_function'], name="mutationEffect__effect_on_function", curie=LAMBDA.curie('functional_annotation/effect_on_function'),
                   model_uri=LAMBDA.mutationEffect__effect_on_function, domain=None, range=Optional[Union[str, "FunctionalEffectEnum"]])

slots.mutationEffect__functional_impact_description = Slot(uri=LAMBDA['functional_annotation/functional_impact_description'], name="mutationEffect__functional_impact_description", curie=LAMBDA.curie('functional_annotation/functional_impact_description'),
                   model_uri=LAMBDA.mutationEffect__functional_impact_description, domain=None, range=Optional[str])

slots.mutationEffect__disease_association = Slot(uri=LAMBDA['functional_annotation/disease_association'], name="mutationEffect__disease_association", curie=LAMBDA.curie('functional_annotation/disease_association'),
                   model_uri=LAMBDA.mutationEffect__disease_association, domain=None, range=Optional[str])

slots.mutationEffect__omim_id = Slot(uri=LAMBDA['functional_annotation/omim_id'], name="mutationEffect__omim_id", curie=LAMBDA.curie('functional_annotation/omim_id'),
                   model_uri=LAMBDA.mutationEffect__omim_id, domain=None, range=Optional[str],
                   pattern=re.compile(r'^[0-9]{6}$'))

slots.mutationEffect__clinical_significance = Slot(uri=LAMBDA['functional_annotation/clinical_significance'], name="mutationEffect__clinical_significance", curie=LAMBDA.curie('functional_annotation/clinical_significance'),
                   model_uri=LAMBDA.mutationEffect__clinical_significance, domain=None, range=Optional[Union[str, "ClinicalSignificanceEnum"]])

slots.mutationEffect__allele_frequency = Slot(uri=LAMBDA['functional_annotation/allele_frequency'], name="mutationEffect__allele_frequency", curie=LAMBDA.curie('functional_annotation/allele_frequency'),
                   model_uri=LAMBDA.mutationEffect__allele_frequency, domain=None, range=Optional[float])

slots.biophysicalProperty__property_type = Slot(uri=LAMBDA['functional_annotation/property_type'], name="biophysicalProperty__property_type", curie=LAMBDA.curie('functional_annotation/property_type'),
                   model_uri=LAMBDA.biophysicalProperty__property_type, domain=None, range=Union[str, "BiophysicalPropertyEnum"])

slots.biophysicalProperty__value = Slot(uri=LAMBDA['functional_annotation/value'], name="biophysicalProperty__value", curie=LAMBDA.curie('functional_annotation/value'),
                   model_uri=LAMBDA.biophysicalProperty__value, domain=None, range=float)

slots.biophysicalProperty__unit = Slot(uri=LAMBDA['functional_annotation/unit'], name="biophysicalProperty__unit", curie=LAMBDA.curie('functional_annotation/unit'),
                   model_uri=LAMBDA.biophysicalProperty__unit, domain=None, range=str)

slots.biophysicalProperty__error = Slot(uri=LAMBDA['functional_annotation/error'], name="biophysicalProperty__error", curie=LAMBDA.curie('functional_annotation/error'),
                   model_uri=LAMBDA.biophysicalProperty__error, domain=None, range=Optional[float])

slots.biophysicalProperty__measurement_conditions = Slot(uri=LAMBDA['functional_annotation/measurement_conditions'], name="biophysicalProperty__measurement_conditions", curie=LAMBDA.curie('functional_annotation/measurement_conditions'),
                   model_uri=LAMBDA.biophysicalProperty__measurement_conditions, domain=None, range=Optional[Union[dict[Union[str, MeasurementConditionsId], Union[dict, MeasurementConditions]], list[Union[dict, MeasurementConditions]]]])

slots.biophysicalProperty__experimental_method = Slot(uri=LAMBDA['functional_annotation/experimental_method'], name="biophysicalProperty__experimental_method", curie=LAMBDA.curie('functional_annotation/experimental_method'),
                   model_uri=LAMBDA.biophysicalProperty__experimental_method, domain=None, range=Optional[Union[str, "BiophysicalMethodEnum"]])

slots.conformationalEnsemble__protein_id = Slot(uri=LAMBDA['functional_annotation/protein_id'], name="conformationalEnsemble__protein_id", curie=LAMBDA.curie('functional_annotation/protein_id'),
                   model_uri=LAMBDA.conformationalEnsemble__protein_id, domain=None, range=str)

slots.conformationalEnsemble__conformational_states = Slot(uri=LAMBDA['functional_annotation/conformational_states'], name="conformationalEnsemble__conformational_states", curie=LAMBDA.curie('functional_annotation/conformational_states'),
                   model_uri=LAMBDA.conformationalEnsemble__conformational_states, domain=None, range=Optional[Union[Union[dict, ConformationalState], list[Union[dict, ConformationalState]]]])

slots.conformationalEnsemble__clustering_method = Slot(uri=LAMBDA['functional_annotation/clustering_method'], name="conformationalEnsemble__clustering_method", curie=LAMBDA.curie('functional_annotation/clustering_method'),
                   model_uri=LAMBDA.conformationalEnsemble__clustering_method, domain=None, range=Optional[str])

slots.conformationalEnsemble__rmsd_threshold = Slot(uri=LAMBDA['functional_annotation/rmsd_threshold'], name="conformationalEnsemble__rmsd_threshold", curie=LAMBDA.curie('functional_annotation/rmsd_threshold'),
                   model_uri=LAMBDA.conformationalEnsemble__rmsd_threshold, domain=None, range=Optional[float])

slots.conformationalEnsemble__transition_pathways = Slot(uri=LAMBDA['functional_annotation/transition_pathways'], name="conformationalEnsemble__transition_pathways", curie=LAMBDA.curie('functional_annotation/transition_pathways'),
                   model_uri=LAMBDA.conformationalEnsemble__transition_pathways, domain=None, range=Optional[str])

slots.conformationalEnsemble__energy_landscape = Slot(uri=LAMBDA['functional_annotation/energy_landscape'], name="conformationalEnsemble__energy_landscape", curie=LAMBDA.curie('functional_annotation/energy_landscape'),
                   model_uri=LAMBDA.conformationalEnsemble__energy_landscape, domain=None, range=Optional[str])

slots.conformationalEnsemble__principal_motions = Slot(uri=LAMBDA['functional_annotation/principal_motions'], name="conformationalEnsemble__principal_motions", curie=LAMBDA.curie('functional_annotation/principal_motions'),
                   model_uri=LAMBDA.conformationalEnsemble__principal_motions, domain=None, range=Optional[Union[str, list[str]]])

slots.conformationalState__state_id = Slot(uri=LAMBDA['functional_annotation/state_id'], name="conformationalState__state_id", curie=LAMBDA.curie('functional_annotation/state_id'),
                   model_uri=LAMBDA.conformationalState__state_id, domain=None, range=str)

slots.conformationalState__state_name = Slot(uri=LAMBDA['functional_annotation/state_name'], name="conformationalState__state_name", curie=LAMBDA.curie('functional_annotation/state_name'),
                   model_uri=LAMBDA.conformationalState__state_name, domain=None, range=Optional[str])

slots.conformationalState__pdb_entries = Slot(uri=LAMBDA['functional_annotation/pdb_entries'], name="conformationalState__pdb_entries", curie=LAMBDA.curie('functional_annotation/pdb_entries'),
                   model_uri=LAMBDA.conformationalState__pdb_entries, domain=None, range=Optional[Union[str, list[str]]])

slots.conformationalState__population = Slot(uri=LAMBDA['functional_annotation/population'], name="conformationalState__population", curie=LAMBDA.curie('functional_annotation/population'),
                   model_uri=LAMBDA.conformationalState__population, domain=None, range=Optional[float])

slots.conformationalState__free_energy = Slot(uri=LAMBDA['functional_annotation/free_energy'], name="conformationalState__free_energy", curie=LAMBDA.curie('functional_annotation/free_energy'),
                   model_uri=LAMBDA.conformationalState__free_energy, domain=None, range=Optional[float])

slots.conformationalState__rmsd_from_reference = Slot(uri=LAMBDA['functional_annotation/rmsd_from_reference'], name="conformationalState__rmsd_from_reference", curie=LAMBDA.curie('functional_annotation/rmsd_from_reference'),
                   model_uri=LAMBDA.conformationalState__rmsd_from_reference, domain=None, range=Optional[float])

slots.conformationalState__characteristic_features = Slot(uri=LAMBDA['functional_annotation/characteristic_features'], name="conformationalState__characteristic_features", curie=LAMBDA.curie('functional_annotation/characteristic_features'),
                   model_uri=LAMBDA.conformationalState__characteristic_features, domain=None, range=Optional[Union[str, list[str]]])

slots.postTranslationalModification__modification_type = Slot(uri=LAMBDA['functional_annotation/modification_type'], name="postTranslationalModification__modification_type", curie=LAMBDA.curie('functional_annotation/modification_type'),
                   model_uri=LAMBDA.postTranslationalModification__modification_type, domain=None, range=Union[str, "PTMTypeEnum"])

slots.postTranslationalModification__modified_residue = Slot(uri=LAMBDA['functional_annotation/modified_residue'], name="postTranslationalModification__modified_residue", curie=LAMBDA.curie('functional_annotation/modified_residue'),
                   model_uri=LAMBDA.postTranslationalModification__modified_residue, domain=None, range=str)

slots.postTranslationalModification__modification_group = Slot(uri=LAMBDA['functional_annotation/modification_group'], name="postTranslationalModification__modification_group", curie=LAMBDA.curie('functional_annotation/modification_group'),
                   model_uri=LAMBDA.postTranslationalModification__modification_group, domain=None, range=Optional[str])

slots.postTranslationalModification__mass_shift = Slot(uri=LAMBDA['functional_annotation/mass_shift'], name="postTranslationalModification__mass_shift", curie=LAMBDA.curie('functional_annotation/mass_shift'),
                   model_uri=LAMBDA.postTranslationalModification__mass_shift, domain=None, range=Optional[float])

slots.postTranslationalModification__functional_effect = Slot(uri=LAMBDA['functional_annotation/functional_effect'], name="postTranslationalModification__functional_effect", curie=LAMBDA.curie('functional_annotation/functional_effect'),
                   model_uri=LAMBDA.postTranslationalModification__functional_effect, domain=None, range=Optional[str])

slots.postTranslationalModification__regulatory_role = Slot(uri=LAMBDA['functional_annotation/regulatory_role'], name="postTranslationalModification__regulatory_role", curie=LAMBDA.curie('functional_annotation/regulatory_role'),
                   model_uri=LAMBDA.postTranslationalModification__regulatory_role, domain=None, range=Optional[str])

slots.postTranslationalModification__enzyme = Slot(uri=LAMBDA['functional_annotation/enzyme'], name="postTranslationalModification__enzyme", curie=LAMBDA.curie('functional_annotation/enzyme'),
                   model_uri=LAMBDA.postTranslationalModification__enzyme, domain=None, range=Optional[str])

slots.postTranslationalModification__removal_enzyme = Slot(uri=LAMBDA['functional_annotation/removal_enzyme'], name="postTranslationalModification__removal_enzyme", curie=LAMBDA.curie('functional_annotation/removal_enzyme'),
                   model_uri=LAMBDA.postTranslationalModification__removal_enzyme, domain=None, range=Optional[str])

slots.databaseCrossReference__database_name = Slot(uri=LAMBDA['functional_annotation/database_name'], name="databaseCrossReference__database_name", curie=LAMBDA.curie('functional_annotation/database_name'),
                   model_uri=LAMBDA.databaseCrossReference__database_name, domain=None, range=Union[str, "DatabaseNameEnum"])

slots.databaseCrossReference__database_id = Slot(uri=LAMBDA['functional_annotation/database_id'], name="databaseCrossReference__database_id", curie=LAMBDA.curie('functional_annotation/database_id'),
                   model_uri=LAMBDA.databaseCrossReference__database_id, domain=None, range=str)

slots.databaseCrossReference__database_url = Slot(uri=LAMBDA['functional_annotation/database_url'], name="databaseCrossReference__database_url", curie=LAMBDA.curie('functional_annotation/database_url'),
                   model_uri=LAMBDA.databaseCrossReference__database_url, domain=None, range=Optional[Union[str, URI]])

slots.databaseCrossReference__last_updated = Slot(uri=LAMBDA['functional_annotation/last_updated'], name="databaseCrossReference__last_updated", curie=LAMBDA.curie('functional_annotation/last_updated'),
                   model_uri=LAMBDA.databaseCrossReference__last_updated, domain=None, range=Optional[str])

slots.evolutionaryConservation__conservation_score = Slot(uri=LAMBDA['functional_annotation/conservation_score'], name="evolutionaryConservation__conservation_score", curie=LAMBDA.curie('functional_annotation/conservation_score'),
                   model_uri=LAMBDA.evolutionaryConservation__conservation_score, domain=None, range=Optional[float])

slots.evolutionaryConservation__conserved_residues = Slot(uri=LAMBDA['functional_annotation/conserved_residues'], name="evolutionaryConservation__conserved_residues", curie=LAMBDA.curie('functional_annotation/conserved_residues'),
                   model_uri=LAMBDA.evolutionaryConservation__conserved_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.evolutionaryConservation__variable_residues = Slot(uri=LAMBDA['functional_annotation/variable_residues'], name="evolutionaryConservation__variable_residues", curie=LAMBDA.curie('functional_annotation/variable_residues'),
                   model_uri=LAMBDA.evolutionaryConservation__variable_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.evolutionaryConservation__conservation_method = Slot(uri=LAMBDA['functional_annotation/conservation_method'], name="evolutionaryConservation__conservation_method", curie=LAMBDA.curie('functional_annotation/conservation_method'),
                   model_uri=LAMBDA.evolutionaryConservation__conservation_method, domain=None, range=Optional[str])

slots.evolutionaryConservation__alignment_depth = Slot(uri=LAMBDA['functional_annotation/alignment_depth'], name="evolutionaryConservation__alignment_depth", curie=LAMBDA.curie('functional_annotation/alignment_depth'),
                   model_uri=LAMBDA.evolutionaryConservation__alignment_depth, domain=None, range=Optional[int])

slots.evolutionaryConservation__taxonomic_range = Slot(uri=LAMBDA['functional_annotation/taxonomic_range'], name="evolutionaryConservation__taxonomic_range", curie=LAMBDA.curie('functional_annotation/taxonomic_range'),
                   model_uri=LAMBDA.evolutionaryConservation__taxonomic_range, domain=None, range=Optional[str])

slots.evolutionaryConservation__coevolved_residues = Slot(uri=LAMBDA['functional_annotation/coevolved_residues'], name="evolutionaryConservation__coevolved_residues", curie=LAMBDA.curie('functional_annotation/coevolved_residues'),
                   model_uri=LAMBDA.evolutionaryConservation__coevolved_residues, domain=None, range=Optional[Union[str, list[str]]])

slots.aggregatedProteinView__uniprot_id = Slot(uri=LAMBDA['functional_annotation/uniprot_id'], name="aggregatedProteinView__uniprot_id", curie=LAMBDA.curie('functional_annotation/uniprot_id'),
                   model_uri=LAMBDA.aggregatedProteinView__uniprot_id, domain=None, range=str)

slots.aggregatedProteinView__protein_name = Slot(uri=LAMBDA['functional_annotation/protein_name'], name="aggregatedProteinView__protein_name", curie=LAMBDA.curie('functional_annotation/protein_name'),
                   model_uri=LAMBDA.aggregatedProteinView__protein_name, domain=None, range=str)

slots.aggregatedProteinView__organism = Slot(uri=LAMBDA['functional_annotation/organism'], name="aggregatedProteinView__organism", curie=LAMBDA.curie('functional_annotation/organism'),
                   model_uri=LAMBDA.aggregatedProteinView__organism, domain=None, range=Optional[str])

slots.aggregatedProteinView__organism_id = Slot(uri=LAMBDA['functional_annotation/organism_id'], name="aggregatedProteinView__organism_id", curie=LAMBDA.curie('functional_annotation/organism_id'),
                   model_uri=LAMBDA.aggregatedProteinView__organism_id, domain=None, range=Optional[int])

slots.aggregatedProteinView__pdb_entries = Slot(uri=LAMBDA['functional_annotation/pdb_entries'], name="aggregatedProteinView__pdb_entries", curie=LAMBDA.curie('functional_annotation/pdb_entries'),
                   model_uri=LAMBDA.aggregatedProteinView__pdb_entries, domain=None, range=Optional[Union[str, list[str]]])

slots.aggregatedProteinView__functional_sites = Slot(uri=LAMBDA['functional_annotation/functional_sites'], name="aggregatedProteinView__functional_sites", curie=LAMBDA.curie('functional_annotation/functional_sites'),
                   model_uri=LAMBDA.aggregatedProteinView__functional_sites, domain=None, range=Optional[Union[dict[Union[str, FunctionalSiteId], Union[dict, FunctionalSite]], list[Union[dict, FunctionalSite]]]])

slots.aggregatedProteinView__structural_features = Slot(uri=LAMBDA['functional_annotation/structural_features'], name="aggregatedProteinView__structural_features", curie=LAMBDA.curie('functional_annotation/structural_features'),
                   model_uri=LAMBDA.aggregatedProteinView__structural_features, domain=None, range=Optional[Union[dict[Union[str, StructuralFeatureId], Union[dict, StructuralFeature]], list[Union[dict, StructuralFeature]]]])

slots.aggregatedProteinView__protein_interactions = Slot(uri=LAMBDA['functional_annotation/protein_interactions'], name="aggregatedProteinView__protein_interactions", curie=LAMBDA.curie('functional_annotation/protein_interactions'),
                   model_uri=LAMBDA.aggregatedProteinView__protein_interactions, domain=None, range=Optional[Union[dict[Union[str, ProteinProteinInteractionId], Union[dict, ProteinProteinInteraction]], list[Union[dict, ProteinProteinInteraction]]]])

slots.aggregatedProteinView__ligand_interactions = Slot(uri=LAMBDA['functional_annotation/ligand_interactions'], name="aggregatedProteinView__ligand_interactions", curie=LAMBDA.curie('functional_annotation/ligand_interactions'),
                   model_uri=LAMBDA.aggregatedProteinView__ligand_interactions, domain=None, range=Optional[Union[Union[dict, LigandInteraction], list[Union[dict, LigandInteraction]]]])

slots.aggregatedProteinView__mutations = Slot(uri=LAMBDA['functional_annotation/mutations'], name="aggregatedProteinView__mutations", curie=LAMBDA.curie('functional_annotation/mutations'),
                   model_uri=LAMBDA.aggregatedProteinView__mutations, domain=None, range=Optional[Union[dict[Union[str, MutationEffectId], Union[dict, MutationEffect]], list[Union[dict, MutationEffect]]]])

slots.aggregatedProteinView__ptms = Slot(uri=LAMBDA['functional_annotation/ptms'], name="aggregatedProteinView__ptms", curie=LAMBDA.curie('functional_annotation/ptms'),
                   model_uri=LAMBDA.aggregatedProteinView__ptms, domain=None, range=Optional[Union[dict[Union[str, PostTranslationalModificationId], Union[dict, PostTranslationalModification]], list[Union[dict, PostTranslationalModification]]]])

slots.aggregatedProteinView__biophysical_properties = Slot(uri=LAMBDA['functional_annotation/biophysical_properties'], name="aggregatedProteinView__biophysical_properties", curie=LAMBDA.curie('functional_annotation/biophysical_properties'),
                   model_uri=LAMBDA.aggregatedProteinView__biophysical_properties, domain=None, range=Optional[Union[Union[dict, BiophysicalProperty], list[Union[dict, BiophysicalProperty]]]])

slots.aggregatedProteinView__conformational_ensemble = Slot(uri=LAMBDA['functional_annotation/conformational_ensemble'], name="aggregatedProteinView__conformational_ensemble", curie=LAMBDA.curie('functional_annotation/conformational_ensemble'),
                   model_uri=LAMBDA.aggregatedProteinView__conformational_ensemble, domain=None, range=Optional[Union[dict, ConformationalEnsemble]])

slots.aggregatedProteinView__evolutionary_conservation = Slot(uri=LAMBDA['functional_annotation/evolutionary_conservation'], name="aggregatedProteinView__evolutionary_conservation", curie=LAMBDA.curie('functional_annotation/evolutionary_conservation'),
                   model_uri=LAMBDA.aggregatedProteinView__evolutionary_conservation, domain=None, range=Optional[Union[dict, EvolutionaryConservation]])

slots.aggregatedProteinView__cross_references = Slot(uri=LAMBDA['functional_annotation/cross_references'], name="aggregatedProteinView__cross_references", curie=LAMBDA.curie('functional_annotation/cross_references'),
                   model_uri=LAMBDA.aggregatedProteinView__cross_references, domain=None, range=Optional[Union[Union[dict, DatabaseCrossReference], list[Union[dict, DatabaseCrossReference]]]])

slots.measurementConditions__buffer_composition = Slot(uri=LAMBDA['functional_annotation/buffer_composition'], name="measurementConditions__buffer_composition", curie=LAMBDA.curie('functional_annotation/buffer_composition'),
                   model_uri=LAMBDA.measurementConditions__buffer_composition, domain=None, range=Optional[Union[dict, BufferComposition]])

slots.measurementConditions__ph = Slot(uri=LAMBDA['functional_annotation/ph'], name="measurementConditions__ph", curie=LAMBDA.curie('functional_annotation/ph'),
                   model_uri=LAMBDA.measurementConditions__ph, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.measurementConditions__ionic_strength = Slot(uri=LAMBDA['functional_annotation/ionic_strength'], name="measurementConditions__ionic_strength", curie=LAMBDA.curie('functional_annotation/ionic_strength'),
                   model_uri=LAMBDA.measurementConditions__ionic_strength, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.measurementConditions__temperature = Slot(uri=LAMBDA['functional_annotation/temperature'], name="measurementConditions__temperature", curie=LAMBDA.curie('functional_annotation/temperature'),
                   model_uri=LAMBDA.measurementConditions__temperature, domain=None, range=Optional[Union[dict, QuantityValue]])

slots.QuantityValue_numeric_value = Slot(uri=LAMBDA.numeric_value, name="QuantityValue_numeric_value", curie=LAMBDA.curie('numeric_value'),
                   model_uri=LAMBDA.QuantityValue_numeric_value, domain=QuantityValue, range=Optional[float], mappings = [NMDC["numeric_value"], QUD["quantityValue"], SCHEMA["value"]])

slots.QuantityValue_unit = Slot(uri=LAMBDA.unit, name="QuantityValue_unit", curie=LAMBDA.curie('unit'),
                   model_uri=LAMBDA.QuantityValue_unit, domain=QuantityValue, range=str, mappings = [NMDC["unit"], QUD["unit"], SCHEMA["unitCode"], UO["0000000"]])

slots.QuantityValue_raw_value = Slot(uri=LAMBDA.raw_value, name="QuantityValue_raw_value", curie=LAMBDA.curie('raw_value'),
                   model_uri=LAMBDA.QuantityValue_raw_value, domain=QuantityValue, range=Optional[str], mappings = [NMDC["raw_value"]])
