from __future__ import annotations 

import re
import sys
from datetime import (
    date,
    datetime,
    time
)
from decimal import Decimal 
from enum import Enum 
from typing import (
    Any,
    ClassVar,
    Literal,
    Optional,
    Union
)

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    RootModel,
    field_validator
)


metamodel_version = "None"
version = "0.1.2.post450.dev0+4d15a93b"


class ConfiguredBaseModel(BaseModel):
    model_config = ConfigDict(
        validate_assignment = True,
        validate_default = True,
        extra = "forbid",
        arbitrary_types_allowed = True,
        use_enum_values = True,
        strict = False,
    )
    pass




class LinkMLMeta(RootModel):
    root: dict[str, Any] = {}
    model_config = ConfigDict(frozen=True)

    def __getattr__(self, key:str):
        return getattr(self.root, key)

    def __getitem__(self, key:str):
        return self.root[key]

    def __setitem__(self, key:str, value):
        self.root[key] = value

    def __contains__(self, key:str) -> bool:
        return key in self.root


linkml_meta = LinkMLMeta({'default_prefix': 'lambda',
     'default_range': 'string',
     'description': 'lambda-ber-schema is a comprehensive schema for representing '
                    'multimodal structural biology imaging data, \n'
                    'from atomic-resolution structures to tissue-level '
                    'organization. It supports diverse experimental \n'
                    'techniques including cryo-EM, X-ray crystallography, '
                    'SAXS/SANS, fluorescence microscopy, and \n'
                    'spectroscopic imaging.\n'
                    '\n'
                    '## Schema Organization\n'
                    '\n'
                    'The schema follows a **relational design** with flat entity '
                    'collections and explicit association\n'
                    'tables for many-to-many relationships. This maps cleanly to '
                    'SQL databases while supporting\n'
                    'flexible data reuse across studies.\n'
                    '\n'
                    'The top-level entity is a [Dataset](Dataset.md), which serves '
                    'as a container for related research.\n'
                    'A dataset might represent all data from a specific grant, '
                    'collaboration, or publication.\n'
                    '\n'
                    '### Entity Tables\n'
                    '\n'
                    'All entities are stored in flat collections at the Dataset '
                    'level:\n'
                    '\n'
                    '**Biological Materials**\n'
                    '- [Proteins](Protein.md): The protein as a biological entity '
                    '- sequence, source organism, gene,\n'
                    '  and the functional and structural annotations that hold for '
                    'it in every preparation. Identified\n'
                    '  by UniProt accession as a CURIE (`uniprot:P69905`) wherever '
                    'one exists. One record serves every\n'
                    '  sample that contains the protein; what varies between '
                    'preparations lives on the sample and on\n'
                    '  the sample-protein association.\n'
                    '\n'
                    '- [Nucleic Acids](NucleicAcid.md): The DNA or RNA strand as a '
                    'molecular entity - sequence, type,\n'
                    '  source organism, gene - shared by every sample that '
                    'contains it, as Protein is for proteins.\n'
                    '  Identified by RNAcentral, RefSeq or INSDC accession where '
                    'one exists; a synthetic\n'
                    '  oligonucleotide, which is most of what structural biology '
                    'sees, gets a local id.\n'
                    '\n'
                    '- [Samples](Sample.md): The physical specimens being studied '
                    '(proteins, nucleic acids, complexes,\n'
                    '  cells, tissues). Each sample records the '
                    'preparation-specific facts - buffer conditions,\n'
                    '  concentration, storage, purity - and links to the proteins '
                    'and nucleic acids it contains through\n'
                    '  [SampleProteinAssociation](SampleProteinAssociation.md) '
                    'and\n'
                    '  '
                    '[SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md).\n'
                    '\n'
                    '- [Protein Constructs](ProteinConstruct.md): How a protein '
                    'was cloned and expressed - vector,\n'
                    '  tags, cleavage sites, codon optimization. A construct '
                    'realizes one protein and may feed many samples.\n'
                    '\n'
                    '- [Sample Preparations](SamplePreparation.md): How samples '
                    'were prepared for specific techniques.\n'
                    '  This includes cryo-EM grid preparation (vitrification '
                    'parameters), crystallization conditions for\n'
                    '  X-ray studies, or staining protocols for fluorescence '
                    'microscopy.\n'
                    '\n'
                    '**Data Collection**\n'
                    '- [Instruments](Instrument.md): The equipment used, from '
                    'Titan Krios microscopes to synchrotron\n'
                    '  beamlines. Each instrument type '
                    '([CryoEMInstrument](CryoEMInstrument.md),\n'
                    '  [XRayInstrument](XRayInstrument.md), '
                    '[SANSInstrument](SANSInstrument.md),\n'
                    '  [SAXSInstrument](SAXSInstrument.md)) has specific '
                    'parameters like accelerating voltage,\n'
                    '  detector type, or beam energy.\n'
                    '\n'
                    '- [Experiment Runs](ExperimentRun.md): Individual data '
                    'collection sessions. An experiment run\n'
                    '  captures when, how, and under what conditions data was '
                    'collected, including quality metrics\n'
                    '  like resolution and completeness.\n'
                    '\n'
                    '**Data Processing**\n'
                    '- [Workflow Runs](WorkflowRun.md): Computational processing '
                    'steps applied to raw data. This includes\n'
                    '  motion correction for cryo-EM movies, 3D reconstruction, '
                    'model building, or phase determination\n'
                    '  for crystallography. Each workflow tracks the software '
                    'used, parameters, and computational resources.\n'
                    '\n'
                    '**Data Products**\n'
                    '- [Data Files](DataFile.md): Any files generated or used, '
                    'from raw data to final models. Each file\n'
                    '  is tracked with checksums for data integrity and typed '
                    '(micrograph, particles, volume, model).\n'
                    '\n'
                    '- [Images](Image.md): Specialized classes for different '
                    'imaging modalities:\n'
                    '  - [Image2D](Image2D.md): Micrographs, diffraction patterns\n'
                    '  - [Image3D](Image3D.md): 3D reconstructions, tomograms\n'
                    '  - [FTIRImage](FTIRImage.md): Molecular composition maps '
                    'from infrared spectroscopy\n'
                    '  - [FluorescenceImage](FluorescenceImage.md): '
                    'Fluorophore-labeled cellular components\n'
                    '  - [OpticalImage](OpticalImage.md): Brightfield/phase '
                    'contrast microscopy\n'
                    '  - [XRFImage](XRFImage.md): Elemental distribution maps\n'
                    '\n'
                    '- [Spatial Annotations](SpatialAnnotation.md): What was '
                    'located in a tomogram and how: the kind of\n'
                    '  object, the method, its confidence and its authors. The '
                    "geometry stays in the annotation's files,\n"
                    '  reached through [AnnotationShape](AnnotationShape.md).\n'
                    '\n'
                    '**Logical Groupings**\n'
                    '- [Studies](Study.md): Lightweight groupings representing '
                    'focused investigations of specific\n'
                    '  biological questions. For example, a study might '
                    'investigate "Heat stress response in Arabidopsis"\n'
                    '  or "Structure of the human ribosome under different '
                    'conditions."\n'
                    '\n'
                    '**People and organizations**\n'
                    '- [Persons](Person.md): People involved in producing, '
                    'processing or publishing the data - principal\n'
                    '  investigators, beamline operators, analysts, curators. '
                    'Identified by ORCID where available. Which\n'
                    '  work a person is attached to, and in what capacity, is '
                    'carried by the person association tables,\n'
                    '  so one record serves every role a person holds across the '
                    'dataset.\n'
                    '\n'
                    '- [Organizations](Organization.md): Institutions, facilities '
                    'and funding bodies, identified by ROR.\n'
                    '  The structured home for organizational identity that would '
                    'otherwise live as free text on\n'
                    "  instruments, on people, and in FacilityEnum's annotations - "
                    'so a parent institution is stated\n'
                    '  once rather than restated by everything that refers to it.\n'
                    '\n'
                    '### Association Tables\n'
                    '\n'
                    'Many-to-many relationships are represented via explicit '
                    'association tables, which can carry\n'
                    'relationship metadata (e.g., the role of a sample in an '
                    'experiment):\n'
                    '\n'
                    '- **StudySampleAssociation**: Links samples to studies (with '
                    'role: target, control, reference)\n'
                    '- **StudyExperimentAssociation**: Links experiments to '
                    'studies\n'
                    '- **StudyWorkflowAssociation**: Links workflows to studies\n'
                    '- **ExperimentSampleAssociation**: Links samples to '
                    'experiments (with role and preparation used)\n'
                    '- **SampleProteinAssociation**: Links proteins to samples '
                    '(with role, copy number, residue range,\n'
                    '  modifications, observed mass, and the construct used)\n'
                    '- **SampleNucleicAcidAssociation**: Links nucleic acids to '
                    'samples (with role, copy number,\n'
                    '  structural form, how the strand was made, modifications, '
                    'and observed mass)\n'
                    '- **ExperimentInstrumentAssociation**: Links instruments to '
                    'experiments (with role: primary, detector)\n'
                    '- **WorkflowExperimentAssociation**: Links source experiments '
                    'to workflows\n'
                    '- **WorkflowInputAssociation**: Links input files to '
                    'workflows\n'
                    '- **WorkflowOutputAssociation**: Links output files to '
                    'workflows\n'
                    '- **StudyPersonAssociation**: Links people to studies (with '
                    'role, author position, corresponding flag)\n'
                    '- **ExperimentPersonAssociation**: Links people to experiment '
                    'runs (with role: operator, local contact)\n'
                    '- **WorkflowPersonAssociation**: Links people to workflow '
                    'runs (with role: analyst, reviewer)\n'
                    '- **SpatialAnnotationPersonAssociation**: Links people to '
                    'spatial annotations (with role, author position)\n'
                    '- **AnnotationShapeFileAssociation**: Links annotation shapes '
                    'to the files that hold their geometry\n'
                    '- **AnnotationFileReconstructionAssociation**: Links '
                    'annotation files to the tomograms, or the alignment, whose '
                    'coordinates they use\n'
                    '- **StudyOrganizationAssociation**: Links organizations to '
                    'studies (with role and award number)\n'
                    '- **PersonOrganizationAssociation**: Links people to '
                    'organizations (with role and affiliation dates)\n'
                    '\n'
                    'This relational design enables:\n'
                    '- **Sample reuse**: The same sample can be used in multiple '
                    'studies and experiments\n'
                    '- **Protein reuse**: The same protein is described once and '
                    'linked from every sample that contains it\n'
                    '- **Nucleic acid reuse**: Likewise for a DNA or RNA strand - '
                    'one record, linked from every sample it is in\n'
                    '- **Multi-instrument experiments**: An experiment can use '
                    'multiple instruments with different roles\n'
                    '- **Integrative workflows**: A workflow can combine data from '
                    'multiple experiments\n'
                    '\n'
                    '## Example Usage\n'
                    '\n'
                    'A typical cryo-EM study of a protein complex would include:\n'
                    '1. Sample records for the purified complex with molecular '
                    'weight and buffer composition\n'
                    '2. Grid preparation details with vitrification parameters\n'
                    '3. Microscope specifications and data collection parameters\n'
                    '4. Processing workflows from motion correction through 3D '
                    'refinement\n'
                    '5. Final reconstructed volumes and fitted atomic models\n'
                    '\n'
                    'A multimodal plant imaging study might combine:\n'
                    '1. Whole plant optical imaging for morphology\n'
                    '2. XRF imaging to map nutrient distribution\n'
                    '3. FTIR spectroscopy to identify stress-related molecular '
                    'changes\n'
                    '4. Fluorescence microscopy to track specific protein '
                    'responses\n'
                    '5. Cryo-EM of isolated organelles for ultrastructural '
                    'details\n'
                    '\n'
                    '## Key Features\n'
                    '\n'
                    '- **Relational design**: Flat entity tables with explicit '
                    'association tables for M:N relationships\n'
                    '- **SQL-friendly**: Maps directly to normalized database '
                    'tables\n'
                    '- **Technique-agnostic core**: The same schema handles data '
                    'from any structural biology method\n'
                    '- **Rich metadata**: Comprehensive tracking from sample to '
                    'structure\n'
                    '- **Workflow provenance**: Complete computational '
                    'reproducibility\n'
                    '- **Multimodal support**: Seamlessly integrate data across '
                    'scales and techniques\n'
                    '- **Standards-compliant**: Follows FAIR principles and '
                    'integrates with existing ontologies\n',
     'id': 'http://w3id.org/lambda/',
     'imports': ['linkml:types', 'lambda_ber_types', 'functional_annotation'],
     'name': 'lambda-ber-schema',
     'prefixes': {'BTO': {'prefix_prefix': 'BTO',
                          'prefix_reference': 'http://purl.obolibrary.org/obo/BTO_'},
                  'CDPO': {'prefix_prefix': 'CDPO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/CDPO_'},
                  'CHEBI': {'prefix_prefix': 'CHEBI',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/CHEBI_'},
                  'CHMO': {'prefix_prefix': 'CHMO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/CHMO_'},
                  'CL': {'prefix_prefix': 'CL',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/CL_'},
                  'CVCL': {'prefix_prefix': 'CVCL',
                           'prefix_reference': 'https://www.cellosaurus.org/CVCL_'},
                  'GO': {'prefix_prefix': 'GO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/GO_'},
                  'HsapDv': {'prefix_prefix': 'HsapDv',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/HsapDv_'},
                  'IHMCIF': {'prefix_prefix': 'IHMCIF',
                             'prefix_reference': 'https://mmcif.wwpdb.org/dictionaries/mmcif_ihm_ext.dic/Items/'},
                  'MONDO': {'prefix_prefix': 'MONDO',
                            'prefix_reference': 'http://purl.obolibrary.org/obo/MONDO_'},
                  'MmusDv': {'prefix_prefix': 'MmusDv',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/MmusDv_'},
                  'NCBITaxon': {'prefix_prefix': 'NCBITaxon',
                                'prefix_reference': 'http://purl.obolibrary.org/obo/NCBITaxon_'},
                  'PATO': {'prefix_prefix': 'PATO',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/PATO_'},
                  'PaNET': {'prefix_prefix': 'PaNET',
                            'prefix_reference': 'http://purl.org/pan-science/PaNET/PaNET'},
                  'ROR': {'prefix_prefix': 'ROR',
                          'prefix_reference': 'https://ror.org/'},
                  'UBERON': {'prefix_prefix': 'UBERON',
                             'prefix_reference': 'http://purl.obolibrary.org/obo/UBERON_'},
                  'UO': {'prefix_prefix': 'UO',
                         'prefix_reference': 'http://purl.obolibrary.org/obo/UO_'},
                  'WBbt': {'prefix_prefix': 'WBbt',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/WBbt_'},
                  'WBls': {'prefix_prefix': 'WBls',
                           'prefix_reference': 'http://purl.obolibrary.org/obo/WBls_'},
                  'anl-lambda': {'prefix_prefix': 'anl-lambda',
                                 'prefix_reference': 'https://sg.bio.anl.gov/lambda/'},
                  'bmrb': {'prefix_prefix': 'bmrb',
                           'prefix_reference': 'https://bmrb.io/data_library/summary/index.php?bmrbId='},
                  'cdp': {'prefix_prefix': 'cdp',
                          'prefix_reference': 'https://github.com/chanzuckerberg/cryoet-data-portal-backend/blob/main/apiv2/schema/schema.yaml#'},
                  'chembl.compound': {'prefix_prefix': 'chembl.compound',
                                      'prefix_reference': 'https://www.ebi.ac.uk/chembl/compound_report_card/'},
                  'dcterms': {'prefix_prefix': 'dcterms',
                              'prefix_reference': 'http://purl.org/dc/terms/'},
                  'doi': {'prefix_prefix': 'doi',
                          'prefix_reference': 'https://doi.org/'},
                  'drugbank': {'prefix_prefix': 'drugbank',
                               'prefix_reference': 'https://go.drugbank.com/drugs/'},
                  'emdb': {'prefix_prefix': 'emdb',
                           'prefix_reference': 'https://www.ebi.ac.uk/emdb/'},
                  'emsl': {'prefix_prefix': 'emsl',
                           'prefix_reference': 'https://api.emsl.pnnl.gov/external/'},
                  'glytoucan': {'prefix_prefix': 'glytoucan',
                                'prefix_reference': 'https://glytoucan.org/Structures/Glycans/'},
                  'imgCIF': {'prefix_prefix': 'imgCIF',
                             'prefix_reference': 'https://github.com/dials/cbflib/blob/main/doc/cif_img_1.8.6.dic#'},
                  'insdc': {'prefix_prefix': 'insdc',
                            'prefix_reference': 'https://www.ebi.ac.uk/ena/data/view/'},
                  'ispyb': {'prefix_prefix': 'ispyb',
                            'prefix_reference': 'https://ispyb.github.io/ISPyB/'},
                  'lambda': {'prefix_prefix': 'lambda',
                             'prefix_reference': 'http://w3id.org/lambda/'},
                  'lambdaber': {'prefix_prefix': 'lambdaber',
                                'prefix_reference': 'http://w3id.org/lambda/'},
                  'linkml': {'prefix_prefix': 'linkml',
                             'prefix_reference': 'https://w3id.org/linkml/'},
                  'mmCIF': {'prefix_prefix': 'mmCIF',
                            'prefix_reference': 'http://mmcif.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/'},
                  'nmdc': {'prefix_prefix': 'nmdc',
                           'prefix_reference': 'https://w3id.org/nmdc/'},
                  'nsls2': {'prefix_prefix': 'nsls2',
                            'prefix_reference': 'https://github.com/NSLS2/BER-LAMBDA/'},
                  'pdb': {'prefix_prefix': 'pdb',
                          'prefix_reference': 'https://www.rcsb.org/structure/'},
                  'pdb.ligand': {'prefix_prefix': 'pdb.ligand',
                                 'prefix_reference': 'https://www.rcsb.org/ligand/'},
                  'pmid': {'prefix_prefix': 'pmid',
                           'prefix_reference': 'https://pubmed.ncbi.nlm.nih.gov/'},
                  'prov': {'prefix_prefix': 'prov',
                           'prefix_reference': 'http://www.w3.org/ns/prov#'},
                  'pubchem.compound': {'prefix_prefix': 'pubchem.compound',
                                       'prefix_reference': 'https://pubchem.ncbi.nlm.nih.gov/compound/'},
                  'rcsb': {'prefix_prefix': 'rcsb',
                           'prefix_reference': 'https://data.rcsb.org/data-attributes.html#'},
                  'rdfs': {'prefix_prefix': 'rdfs',
                           'prefix_reference': 'http://www.w3.org/2000/01/rdf-schema#'},
                  'refseq': {'prefix_prefix': 'refseq',
                             'prefix_reference': 'https://www.ncbi.nlm.nih.gov/nuccore/'},
                  'rfam': {'prefix_prefix': 'rfam',
                           'prefix_reference': 'https://rfam.org/family/'},
                  'rnacentral': {'prefix_prefix': 'rnacentral',
                                 'prefix_reference': 'https://rnacentral.org/rna/'},
                  'sasbdb': {'prefix_prefix': 'sasbdb',
                             'prefix_reference': 'https://www.sasbdb.org/data/'},
                  'simplescattering': {'prefix_prefix': 'simplescattering',
                                       'prefix_reference': 'https://www.simplescattering.com/open_dataset/'},
                  'sio': {'prefix_prefix': 'sio',
                          'prefix_reference': 'http://semanticscience.org/resource/'},
                  'skos': {'prefix_prefix': 'skos',
                           'prefix_reference': 'http://www.w3.org/2004/02/skos/core#'},
                  'ssrl-mx': {'prefix_prefix': 'ssrl-mx',
                              'prefix_reference': 'https://smb.slac.stanford.edu/dev/lims/lambda/'},
                  'uniprot': {'prefix_prefix': 'uniprot',
                              'prefix_reference': 'http://purl.uniprot.org/uniprot/'},
                  'wikidata': {'prefix_prefix': 'wikidata',
                               'prefix_reference': 'http://www.wikidata.org/entity/'}},
     'source_file': 'src/lambda_ber_schema/schema/lambda_ber_schema.yaml'} )

class FunctionalSiteTypeEnum(str, Enum):
    """
    Types of functional sites in proteins
    """
    active_site = "active_site"
    """
    Enzyme active site
    """
    catalytic_site = "catalytic_site"
    """
    Catalytic residues
    """
    binding_site = "binding_site"
    """
    General binding site
    """
    allosteric_site = "allosteric_site"
    """
    Allosteric regulation site
    """
    substrate_binding = "substrate_binding"
    """
    Substrate binding site
    """
    cofactor_binding = "cofactor_binding"
    """
    Cofactor binding site
    """
    inhibitor_binding = "inhibitor_binding"
    """
    Inhibitor binding site
    """
    metal_binding = "metal_binding"
    """
    Metal ion binding site
    """
    nucleotide_binding = "nucleotide_binding"
    """
    Nucleotide binding site
    """
    phosphorylation_site = "phosphorylation_site"
    """
    Phosphorylation site
    """
    glycosylation_site = "glycosylation_site"
    """
    Glycosylation site
    """
    ubiquitination_site = "ubiquitination_site"
    """
    Ubiquitination site
    """
    sumoylation_site = "sumoylation_site"
    """
    SUMOylation site
    """
    acetylation_site = "acetylation_site"
    """
    Acetylation site
    """
    methylation_site = "methylation_site"
    """
    Methylation site
    """
    protein_binding = "protein_binding"
    """
    Protein-protein interaction site
    """
    dna_binding = "dna_binding"
    """
    DNA binding site
    """
    rna_binding = "rna_binding"
    """
    RNA binding site
    """
    lipid_binding = "lipid_binding"
    """
    Lipid binding site
    """


class StructuralFeatureTypeEnum(str, Enum):
    """
    Types of structural features
    """
    alpha_helix = "alpha_helix"
    """
    Alpha helix
    """
    beta_sheet = "beta_sheet"
    """
    Beta sheet
    """
    beta_strand = "beta_strand"
    """
    Beta strand
    """
    turn = "turn"
    """
    Turn structure
    """
    coil = "coil"
    """
    Random coil
    """
    disordered_region = "disordered_region"
    """
    Intrinsically disordered region
    """
    transmembrane_helix = "transmembrane_helix"
    """
    Transmembrane helix
    """
    signal_peptide = "signal_peptide"
    """
    Signal peptide
    """
    transit_peptide = "transit_peptide"
    """
    Transit peptide
    """
    domain = "domain"
    """
    Protein domain
    """
    repeat = "repeat"
    """
    Sequence repeat
    """
    zinc_finger = "zinc_finger"
    """
    Zinc finger motif
    """
    zinc_binding = "zinc_binding"
    """
    Zinc binding site
    """
    coiled_coil = "coiled_coil"
    """
    Coiled coil
    """
    motif = "motif"
    """
    Structural motif
    """
    cavity = "cavity"
    """
    Structural cavity
    """
    channel = "channel"
    """
    Molecular channel
    """
    pore = "pore"
    """
    Molecular pore
    """
    hinge = "hinge"
    """
    Hinge region
    """
    linker = "linker"
    """
    Linker region
    """


class SecondaryStructureEnum(str, Enum):
    """
    Secondary structure types
    """
    helix = "helix"
    """
    Helix structure
    """
    sheet = "sheet"
    """
    Beta sheet
    """
    turn = "turn"
    """
    Turn
    """
    coil = "coil"
    """
    Random coil
    """
    helix_310 = "helix_310"
    """
    3-10 helix
    """
    helix_pi = "helix_pi"
    """
    Pi helix
    """
    bend = "bend"
    """
    Bend
    """
    bridge = "bridge"
    """
    Beta bridge
    """


class ConformationalStateEnum(str, Enum):
    """
    Conformational states
    """
    open = "open"
    """
    Open conformation
    """
    closed = "closed"
    """
    Closed conformation
    """
    intermediate = "intermediate"
    """
    Intermediate state
    """
    active = "active"
    """
    Active conformation
    """
    inactive = "inactive"
    """
    Inactive conformation
    """
    apo = "apo"
    """
    Apo form
    """
    holo = "holo"
    """
    Holo form
    """
    substrate_bound = "substrate_bound"
    """
    Substrate-bound
    """
    product_bound = "product_bound"
    """
    Product-bound
    """
    inhibitor_bound = "inhibitor_bound"
    """
    Inhibitor-bound
    """
    partially_open = "partially_open"
    """
    Partially open
    """
    partially_closed = "partially_closed"
    """
    Partially closed
    """
    disordered = "disordered"
    """
    Disordered state
    """


class InteractionTypeEnum(str, Enum):
    """
    Types of molecular interactions
    """
    covalent = "covalent"
    """
    Covalent bond
    """
    hydrogen_bond = "hydrogen_bond"
    """
    Hydrogen bond
    """
    ionic = "ionic"
    """
    Ionic interaction
    """
    van_der_waals = "van_der_waals"
    """
    Van der Waals interaction
    """
    hydrophobic = "hydrophobic"
    """
    Hydrophobic interaction
    """
    aromatic = "aromatic"
    """
    Aromatic interaction
    """
    pi_stacking = "pi_stacking"
    """
    Pi-pi stacking
    """
    cation_pi = "cation_pi"
    """
    Cation-pi interaction
    """
    metal_coordination = "metal_coordination"
    """
    Metal coordination
    """
    disulfide = "disulfide"
    """
    Disulfide bond
    """


class BindingAffinityTypeEnum(str, Enum):
    """
    Types of binding affinity measurements
    """
    kd = "kd"
    """
    Dissociation constant
    """
    ki = "ki"
    """
    Inhibition constant
    """
    ic50 = "ic50"
    """
    Half maximal inhibitory concentration
    """
    ec50 = "ec50"
    """
    Half maximal effective concentration
    """
    ka = "ka"
    """
    Association constant
    """
    km = "km"
    """
    Michaelis constant
    """


class AffinityUnitEnum(str, Enum):
    """
    Units for affinity measurements
    """
    molar = "molar"
    """
    Molar (M)
    """
    millimolar = "millimolar"
    """
    Millimolar (mM)
    """
    micromolar = "micromolar"
    """
    Micromolar (µM)
    """
    nanomolar = "nanomolar"
    """
    Nanomolar (nM)
    """
    picomolar = "picomolar"
    """
    Picomolar (pM)
    """


class ComplexStabilityEnum(str, Enum):
    """
    Stability of protein complexes
    """
    stable = "stable"
    """
    Stable complex
    """
    transient = "transient"
    """
    Transient interaction
    """
    weak = "weak"
    """
    Weak interaction
    """
    strong = "strong"
    """
    Strong interaction
    """
    obligate = "obligate"
    """
    Obligate complex
    """
    non_obligate = "non_obligate"
    """
    Non-obligate complex
    """


class InteractionEvidenceEnum(str, Enum):
    """
    Evidence for interactions
    """
    experimental = "experimental"
    """
    Experimental evidence
    """
    predicted = "predicted"
    """
    Computational prediction
    """
    homology = "homology"
    """
    Homology-based
    """
    coexpression = "coexpression"
    """
    Co-expression data
    """
    colocalization = "colocalization"
    """
    Co-localization
    """
    genetic = "genetic"
    """
    Genetic evidence
    """
    physical = "physical"
    """
    Physical interaction
    """
    functional = "functional"
    """
    Functional association
    """


class MutationTypeEnum(str, Enum):
    """
    Types of mutations
    """
    missense = "missense"
    """
    Missense mutation
    """
    nonsense = "nonsense"
    """
    Nonsense mutation
    """
    frameshift = "frameshift"
    """
    Frameshift mutation
    """
    deletion = "deletion"
    """
    Deletion
    """
    insertion = "insertion"
    """
    Insertion
    """
    duplication = "duplication"
    """
    Duplication
    """
    substitution = "substitution"
    """
    Substitution
    """


class StabilityEffectEnum(str, Enum):
    """
    Effect on protein stability
    """
    stabilizing = "stabilizing"
    """
    Increases stability
    """
    destabilizing = "destabilizing"
    """
    Decreases stability
    """
    neutral = "neutral"
    """
    No significant effect
    """
    highly_stabilizing = "highly_stabilizing"
    """
    Strongly increases stability
    """
    highly_destabilizing = "highly_destabilizing"
    """
    Strongly decreases stability
    """


class FunctionalEffectEnum(str, Enum):
    """
    Effect on protein function
    """
    loss_of_function = "loss_of_function"
    """
    Loss of function
    """
    gain_of_function = "gain_of_function"
    """
    Gain of function
    """
    altered_function = "altered_function"
    """
    Altered function
    """
    no_effect = "no_effect"
    """
    No functional effect
    """
    partial_loss = "partial_loss"
    """
    Partial loss of function
    """
    enhanced_function = "enhanced_function"
    """
    Enhanced function
    """


class ClinicalSignificanceEnum(str, Enum):
    """
    Clinical significance of variants
    """
    pathogenic = "pathogenic"
    """
    Pathogenic
    """
    likely_pathogenic = "likely_pathogenic"
    """
    Likely pathogenic
    """
    benign = "benign"
    """
    Benign
    """
    likely_benign = "likely_benign"
    """
    Likely benign
    """
    uncertain_significance = "uncertain_significance"
    """
    Uncertain significance
    """


class BiophysicalPropertyEnum(str, Enum):
    """
    Types of biophysical properties
    """
    melting_temperature = "melting_temperature"
    """
    Melting temperature (Tm)
    """
    stability = "stability"
    """
    Thermodynamic stability
    """
    folding_rate = "folding_rate"
    """
    Folding rate
    """
    unfolding_rate = "unfolding_rate"
    """
    Unfolding rate
    """
    aggregation_propensity = "aggregation_propensity"
    """
    Aggregation propensity
    """
    solubility = "solubility"
    """
    Solubility
    """
    hydrophobicity = "hydrophobicity"
    """
    Hydrophobicity
    """
    isoelectric_point = "isoelectric_point"
    """
    Isoelectric point (pI)
    """
    extinction_coefficient = "extinction_coefficient"
    """
    Extinction coefficient
    """
    molecular_weight = "molecular_weight"
    """
    Molecular weight
    """
    diffusion_coefficient = "diffusion_coefficient"
    """
    Diffusion coefficient
    """
    sedimentation_coefficient = "sedimentation_coefficient"
    """
    Sedimentation coefficient
    """
    radius_of_gyration = "radius_of_gyration"
    """
    Radius of gyration
    """
    hydrodynamic_radius = "hydrodynamic_radius"
    """
    Hydrodynamic radius
    """


class BiophysicalMethodEnum(str, Enum):
    """
    Methods for biophysical measurements
    """
    differential_scanning_calorimetry = "differential_scanning_calorimetry"
    """
    DSC
    """
    isothermal_titration_calorimetry = "isothermal_titration_calorimetry"
    """
    ITC
    """
    circular_dichroism = "circular_dichroism"
    """
    CD spectroscopy
    """
    fluorescence_spectroscopy = "fluorescence_spectroscopy"
    """
    Fluorescence
    """
    surface_plasmon_resonance = "surface_plasmon_resonance"
    """
    SPR
    """
    dynamic_light_scattering = "dynamic_light_scattering"
    """
    DLS
    """
    analytical_ultracentrifugation = "analytical_ultracentrifugation"
    """
    AUC
    """
    nuclear_magnetic_resonance = "nuclear_magnetic_resonance"
    """
    NMR
    """
    mass_spectrometry = "mass_spectrometry"
    """
    MS
    """


class PTMTypeEnum(str, Enum):
    """
    Types of post-translational modifications
    """
    acetylation = "acetylation"
    """
    protein acetylation
    """
    acylation = "acylation"
    """
    protein acylation
    """
    adp_ribosylation = "adp_ribosylation"
    """
    ADP-ribosylation
    """
    alkylation = "alkylation"
    """
    protein alkylation
    """
    arginylation = "arginylation"
    """
    protein arginylation
    """
    carbamoylation = "carbamoylation"
    """
    protein carbamoylation
    """
    carboxylation = "carboxylation"
    """
    protein carboxylation
    """
    deacylation = "deacylation"
    """
    protein deacylation
    """
    dealkylation = "dealkylation"
    """
    protein dealkylation
    """
    deamidation = "deamidation"
    """
    deamidation
    """
    deamination = "deamination"
    """
    protein deamination
    """
    deglutathionylation = "deglutathionylation"
    """
    protein deglutathionylation
    """
    deglycation = "deglycation"
    """
    protein deglycation
    """
    deglycosylation = "deglycosylation"
    """
    protein deglycosylation
    """
    dephosphorylation = "dephosphorylation"
    """
    protein dephosphorylation
    """
    flavinylation = "flavinylation"
    """
    protein flavinylation
    """
    glutathionylation = "glutathionylation"
    """
    protein glutathionylation
    """
    glycosylation = "glycosylation"
    """
    protein glycosylation
    """
    hydroxylation = "hydroxylation"
    """
    protein hydroxylation
    """
    lipidation = "lipidation"
    """
    protein lipidation
    """
    methylation = "methylation"
    """
    protein methylation
    """
    myristoylation = "myristoylation"
    """
    protein myristoylation
    """
    nitrosylation = "nitrosylation"
    """
    protein nitrosylation
    """
    oxidation = "oxidation"
    """
    protein oxidation
    """
    palmitoylation = "palmitoylation"
    """
    protein palmitoylation
    """
    peptidyl_amino_acid_modification = "peptidyl_amino_acid_modification"
    """
    peptidyl-amino acid modification
    """
    phosphorylation = "phosphorylation"
    """
    protein phosphorylation
    """
    post_translational_protein_modification = "post_translational_protein_modification"
    """
    post-translational protein modification
    """
    prenylation = "prenylation"
    """
    protein prenylation
    """
    proteolysis = "proteolysis"
    """
    proteolysis
    """
    sulfation = "sulfation"
    """
    protein sulfation
    """
    sulfhydration = "sulfhydration"
    """
    protein sulfhydration
    """
    sumoylation = "sumoylation"
    """
    protein sumoylation
    """
    ubiquitination = "ubiquitination"
    """
    protein ubiquitination
    """


class EvidenceTypeEnum(str, Enum):
    """
    Types of evidence
    """
    experimental = "experimental"
    """
    Direct experimental evidence
    """
    predicted = "predicted"
    """
    Computational prediction
    """
    inferred = "inferred"
    """
    Inferred from homology
    """
    literature = "literature"
    """
    Literature curation
    """
    author_statement = "author_statement"
    """
    Author statement
    """
    curator_inference = "curator_inference"
    """
    Curator inference
    """


class AnnotationSourceEnum(str, Enum):
    """
    Sources of functional annotations
    """
    pdbe = "pdbe"
    """
    PDBe
    """
    pdbe_kb = "pdbe_kb"
    """
    PDBe-KB
    """
    uniprot = "uniprot"
    """
    UniProt
    """
    pfam = "pfam"
    """
    Pfam
    """
    cath = "cath"
    """
    CATH
    """
    scop = "scop"
    """
    SCOP
    """
    interpro = "interpro"
    """
    InterPro
    """
    channelsdb = "channelsdb"
    """
    ChannelsDB
    """
    dynamine = "dynamine"
    """
    DynaMine
    """
    foldx = "foldx"
    """
    FoldX
    """
    p2rank = "p2rank"
    """
    P2rank
    """
    number_3dligandsite = "3dligandsite"
    """
    3D-LigandSite
    """
    arpeggio = "arpeggio"
    """
    Arpeggio
    """
    covalentizer = "covalentizer"
    """
    Covalentizer
    """
    depth = "depth"
    """
    DEPTH
    """
    elmpdb = "elmpdb"
    """
    ELM-PDB
    """
    frustration = "frustration"
    """
    Frustration
    """
    kincore = "kincore"
    """
    KinCore
    """
    membranome = "membranome"
    """
    Membranome
    """
    missense3d = "missense3d"
    """
    Missense3D
    """
    mobi = "mobi"
    """
    MobiDB
    """
    nucleos = "nucleos"
    """
    Nucleos
    """
    number_14_3_3_pred = "14_3_3_pred"
    """
    14-3-3-Pred
    """
    akid = "akid"
    """
    AKID
    """
    camkinet = "camkinet"
    """
    CamKiNet
    """
    cansar = "cansar"
    """
    canSAR
    """
    credo = "credo"
    """
    CREDO
    """
    klifs = "klifs"
    """
    KLIFS
    """
    m_csm = "m_csm"
    """
    mCSM
    """
    moondb = "moondb"
    """
    MoonDB
    """
    pocketome = "pocketome"
    """
    Pocketome
    """
    propka = "propka"
    """
    PROPKA
    """
    proteins_api = "proteins_api"
    """
    Proteins API
    """
    validation = "validation"
    """
    Validation
    """
    alphafold = "alphafold"
    """
    AlphaFold
    """
    modbase = "modbase"
    """
    ModBase
    """
    swiss_model = "swiss_model"
    """
    SWISS-MODEL
    """
    intact = "intact"
    """
    IntAct
    """
    cosmic = "cosmic"
    """
    COSMIC
    """
    clinvar = "clinvar"
    """
    ClinVar
    """


class DatabaseNameEnum(str, Enum):
    """
    External database names
    """
    uniprot = "uniprot"
    """
    UniProt
    """
    pdb = "pdb"
    """
    Protein Data Bank
    """
    pfam = "pfam"
    """
    Pfam
    """
    cath = "cath"
    """
    CATH
    """
    scop = "scop"
    """
    SCOP
    """
    interpro = "interpro"
    """
    InterPro
    """
    chembl = "chembl"
    """
    ChEMBL
    """
    chebi = "chebi"
    """
    ChEBI
    """
    pubchem = "pubchem"
    """
    PubChem
    """
    drugbank = "drugbank"
    """
    DrugBank
    """
    omim = "omim"
    """
    OMIM
    """
    clinvar = "clinvar"
    """
    ClinVar
    """
    cosmic = "cosmic"
    """
    COSMIC
    """
    gnomad = "gnomad"
    """
    gnomAD
    """
    intact = "intact"
    """
    IntAct
    """
    string = "string"
    """
    STRING
    """
    biogrid = "biogrid"
    """
    BioGRID
    """
    reactome = "reactome"
    """
    Reactome
    """
    kegg = "kegg"
    """
    KEGG
    """
    go = "go"
    """
    Gene Ontology
    """
    rnacentral = "rnacentral"
    """
    RNAcentral
    """
    rfam = "rfam"
    """
    Rfam
    """
    refseq = "refseq"
    """
    NCBI RefSeq
    """
    insdc = "insdc"
    """
    INSDC (GenBank, ENA, DDBJ)
    """
    mirbase = "mirbase"
    """
    miRBase
    """
    gtrnadb = "gtrnadb"
    """
    GtRNAdb
    """
    ndb = "ndb"
    """
    Nucleic Acid Database
    """
    modomics = "modomics"
    """
    MODOMICS, modified RNA nucleosides
    """
    emdb = "emdb"
    """
    Electron Microscopy Data Bank
    """
    empiar = "empiar"
    """
    Electron Microscopy Public Image Archive
    """
    cryoet_portal = "cryoet_portal"
    """
    Biohub CryoET Data Portal: datasets (DS-10000), depositions (CZCDP-10310) and runs (RN-241)
    """
    bmrb = "bmrb"
    """
    Biological Magnetic Resonance Data Bank
    """
    sasbdb = "sasbdb"
    """
    Small Angle Scattering Biological Data Bank
    """
    pdb_ihm = "pdb_ihm"
    """
    PDB-IHM, the archive of integrative structures
    """
    nakb = "nakb"
    """
    Nucleic Acid Knowledgebase
    """
    sbgrid = "sbgrid"
    """
    SBGrid Data Bank
    """
    proteindiffraction = "proteindiffraction"
    """
    Integrated Resource for Reproducibility in Macromolecular Crystallography (proteindiffraction.org)
    """
    olderado = "olderado"
    """
    OLDERADO, representative models of NMR ensembles
    """
    ecod = "ecod"
    """
    ECOD, Evolutionary Classification of Protein Domains
    """
    scop2 = "scop2"
    """
    SCOP2
    """
    mpstruc = "mpstruc"
    """
    Membrane Proteins of Known 3D Structure
    """
    opm = "opm"
    """
    Orientations of Proteins in Membranes
    """
    pdbtm = "pdbtm"
    """
    Protein Data Bank of Transmembrane Proteins
    """
    memprotmd = "memprotmd"
    """
    MemProtMD
    """
    glytoucan = "glytoucan"
    """
    GlyTouCan glycan structure repository
    """
    glygen = "glygen"
    """
    GlyGen
    """
    bindingdb = "bindingdb"
    """
    BindingDB
    """
    binding_moad = "binding_moad"
    """
    Binding MOAD
    """
    pdbbind = "pdbbind"
    """
    PDBbind-CN
    """
    atc = "atc"
    """
    WHO Anatomical Therapeutic Chemical classification
    """
    other = "other"
    """
    A database with no value of its own here; DatabaseCrossReference.description names it
    """


class FacilityEnum(str, Enum):
    """
    Major synchrotron and structural biology research facilities worldwide
    """
    National_Synchrotron_Light_Source_II = "NSLS_II"
    """
    Fourth-generation synchrotron light source at Brookhaven National Laboratory, Upton, NY, USA
    """
    Advanced_Light_Source = "ALS"
    """
    Third-generation synchrotron light source at Lawrence Berkeley National Laboratory, Berkeley, CA, USA
    """
    Stanford_Synchrotron_Radiation_Lightsource = "SSRL"
    """
    Synchrotron radiation facility at SLAC National Accelerator Laboratory, Menlo Park, CA, USA
    """
    European_Synchrotron_Radiation_Facility = "ESRF"
    """
    High-energy synchrotron facility in Grenoble, France - world's most intense X-ray source
    """
    Diamond_Light_Source = "DIAMOND"
    """
    UK's national synchrotron science facility at Harwell Science and Innovation Campus, Oxfordshire, UK
    """
    Photon_Factory = "PHOTON_FACTORY"
    """
    Synchrotron radiation facility at KEK (High Energy Accelerator Research Organization), Tsukuba, Japan
    """
    Advanced_Photon_Source = "APS"
    """
    High-energy synchrotron at Argonne National Laboratory, Lemont, IL, USA
    """
    SPring_8 = "SPRING8"
    """
    Large-scale synchrotron radiation facility in Harima Science Park City, Hyogo, Japan
    """
    PETRA_III = "PETRA_III"
    """
    High-brilliance synchrotron radiation source at DESY, Hamburg, Germany
    """
    Synchrotron_SOLEIL = "SOLEIL"
    """
    French national synchrotron facility near Paris, France
    """
    Australian_Synchrotron = "AUSTRALIAN_SYNCHROTRON"
    """
    Australia's national synchrotron facility in Melbourne, Victoria
    """
    Environmental_Molecular_Sciences_Laboratory = "EMSL"
    """
    DOE Office of Science user facility at PNNL with cryo-EM capabilities
    """
    Spallation_Neutron_Source = "SNS"
    """
    Accelerator-based pulsed neutron source at ORNL providing intense neutron beams
    """
    High_Flux_Isotope_Reactor = "HFIR"
    """
    Reactor-based neutron source at ORNL with dedicated biology beamlines
    """


class SampleTypeEnum(str, Enum):
    """
    Coarse kind of a sample, a one-word summary for search. What the sample actually contains - which proteins, strands, ligands and particles, in what roles, and which acts on which - is recorded in SampleComponent and SampleComponentInteraction.
    """
    protein = "protein"
    """
    Protein sample
    """
    nucleic_acid = "nucleic_acid"
    """
    Nucleic acid sample (DNA or RNA)
    """
    complex = "complex"
    """
    A complex of two or more macromolecules, or of a macromolecule with its ligands; the components say which
    """
    membrane_protein = "membrane_protein"
    """
    Membrane protein sample
    """
    virus = "virus"
    """
    Viral particle
    """
    organelle = "organelle"
    """
    Cellular organelle
    """
    cell = "cell"
    """
    Whole cell, as for cryo-electron tomography of a lamella
    """
    tissue = "tissue"
    """
    Tissue or tissue section
    """
    organism = "organism"
    """
    Whole small multicellular organism, or sections through one
    """
    organoid = "organoid"
    """
    Organoid, or sections through one
    """
    in_vitro = "in_vitro"
    """
    Reconstituted system or mixture made outside a cell, such as purified proteins added to a lysate
    """
    in_silico = "in_silico"
    """
    Simulated specimen that never existed physically
    """
    other = "other"
    """
    Any other kind of sample; say what it is in the description
    """


class PreparationTypeEnum(str, Enum):
    """
    Types of sample preparation
    """
    cryo_em = "cryo_em"
    """
    Cryo-EM preparation
    """
    xray_crystallography = "xray_crystallography"
    """
    X-ray crystallography preparation
    """
    saxs = "saxs"
    """
    SAXS/WAXS preparation
    """
    sans = "sans"
    """
    SANS preparation
    """
    protein_expression = "protein_expression"
    """
    Protein expression in host cells
    """
    protein_purification = "protein_purification"
    """
    Protein purification
    """
    negative_stain = "negative_stain"
    """
    Negative stain EM preparation
    """


class GridTypeEnum(str, Enum):
    """
    Types of EM grids
    """
    c_flat = "c_flat"
    """
    C-flat holey carbon grid
    """
    quantifoil = "quantifoil"
    """
    Quantifoil holey carbon grid
    """
    lacey_carbon = "lacey_carbon"
    """
    Lacey carbon grid
    """
    ultrathin_carbon = "ultrathin_carbon"
    """
    Ultrathin carbon film
    """
    gold = "gold"
    """
    Gold grid
    """


class GridMaterialEnum(str, Enum):
    """
    Materials used for EM grids
    """
    carbon = "carbon"
    """
    Carbon grid
    """
    gold = "gold"
    """
    Gold grid
    """
    graphene = "graphene"
    """
    Graphene grid
    """
    silicon_nitride = "silicon_nitride"
    """
    Silicon nitride grid
    """


class VitrificationMethodEnum(str, Enum):
    """
    Methods for vitrification
    """
    plunge_freezing = "plunge_freezing"
    """
    Plunge freezing in liquid ethane
    """
    high_pressure_freezing = "high_pressure_freezing"
    """
    High pressure freezing
    """
    slam_freezing = "slam_freezing"
    """
    Slam freezing
    """


class SymmetryEnum(str, Enum):
    """
    Crystallographic and non-crystallographic symmetry groups for cryo-EM
    """
    C1 = "C1"
    """
    C1 symmetry (no symmetry)
    """
    C2 = "C2"
    """
    C2 cyclic symmetry (2-fold)
    """
    C3 = "C3"
    """
    C3 cyclic symmetry (3-fold)
    """
    C4 = "C4"
    """
    C4 cyclic symmetry (4-fold)
    """
    C5 = "C5"
    """
    C5 cyclic symmetry (5-fold)
    """
    C6 = "C6"
    """
    C6 cyclic symmetry (6-fold)
    """
    C7 = "C7"
    """
    C7 cyclic symmetry (7-fold)
    """
    C8 = "C8"
    """
    C8 cyclic symmetry (8-fold)
    """
    C9 = "C9"
    """
    C9 cyclic symmetry (9-fold)
    """
    C10 = "C10"
    """
    C10 cyclic symmetry (10-fold)
    """
    D2 = "D2"
    """
    D2 dihedral symmetry (2-fold)
    """
    D3 = "D3"
    """
    D3 dihedral symmetry (3-fold)
    """
    D4 = "D4"
    """
    D4 dihedral symmetry (4-fold)
    """
    D5 = "D5"
    """
    D5 dihedral symmetry (5-fold)
    """
    D6 = "D6"
    """
    D6 dihedral symmetry (6-fold)
    """
    D7 = "D7"
    """
    D7 dihedral symmetry (7-fold)
    """
    D8 = "D8"
    """
    D8 dihedral symmetry (8-fold)
    """
    D9 = "D9"
    """
    D9 dihedral symmetry (9-fold)
    """
    D10 = "D10"
    """
    D10 dihedral symmetry (10-fold)
    """
    T = "T"
    """
    Tetrahedral symmetry
    """
    O = "O"
    """
    Octahedral symmetry
    """
    I = "I"
    """
    Icosahedral symmetry
    """


class CrystallizationMethodEnum(str, Enum):
    """
    Methods for protein crystallization
    """
    vapor_diffusion_hanging = "vapor_diffusion_hanging"
    """
    Vapor diffusion hanging drop
    """
    vapor_diffusion_sitting = "vapor_diffusion_sitting"
    """
    Vapor diffusion sitting drop
    """
    batch = "batch"
    """
    Batch crystallization
    """
    microbatch = "microbatch"
    """
    Microbatch under oil
    """
    lcp = "lcp"
    """
    Lipidic cubic phase (LCP)
    """
    dialysis = "dialysis"
    """
    Dialysis method
    """
    free_interface_diffusion = "free_interface_diffusion"
    """
    Free interface diffusion
    """


class InstrumentStatusEnum(str, Enum):
    """
    Operational status of instruments
    """
    operational = "operational"
    """
    Instrument is operational
    """
    maintenance = "maintenance"
    """
    Instrument under maintenance
    """
    offline = "offline"
    """
    Instrument is offline
    """
    commissioning = "commissioning"
    """
    Instrument being commissioned
    """


class InstrumentCategoryEnum(str, Enum):
    """
    Categories of instruments based on their nature and location
    """
    SYNCHROTRON_BEAMLINE = "SYNCHROTRON_BEAMLINE"
    """
    Beamline at a synchrotron light source
    """
    NEUTRON_BEAMLINE = "NEUTRON_BEAMLINE"
    """
    Beamline at a neutron source
    """
    XFEL_BEAMLINE = "XFEL_BEAMLINE"
    """
    Beamline at a free electron laser (X-ray FEL)
    """
    ELECTRON_MICROSCOPE = "ELECTRON_MICROSCOPE"
    """
    Electron microscope (TEM, SEM, cryo-EM)
    """
    BENCHTOP_XRAY = "BENCHTOP_XRAY"
    """
    Benchtop X-ray diffractometer or other laboratory X-ray source
    """
    OPTICAL_MICROSCOPE = "OPTICAL_MICROSCOPE"
    """
    Optical or fluorescence microscope
    """
    SPECTROMETER = "SPECTROMETER"
    """
    Spectroscopy instrument (FTIR, Raman, mass spec, etc.)
    """


class FacilityTypeEnum(str, Enum):
    """
    Types of research facilities
    """
    SYNCHROTRON = "SYNCHROTRON"
    """
    Synchrotron light source facility
    """
    NEUTRON_SOURCE = "NEUTRON_SOURCE"
    """
    Neutron scattering facility (reactor or spallation source)
    """
    FREE_ELECTRON_LASER = "FREE_ELECTRON_LASER"
    """
    Free electron laser facility (XFEL)
    """
    CRYOEM_CENTER = "CRYOEM_CENTER"
    """
    Dedicated cryo-electron microscopy center
    """


class BeamlineEnum(str, Enum):
    """
    Specific beamline instances at DOE and other major structural biology facilities
    """
    SIBYLS_LEFT_PARENTHESISBL12FULL_STOP3FULL_STOP1RIGHT_PARENTHESIS = "ALS_SIBYLS"
    """
    Structurally Integrated Biology for Life Sciences - dual SAXS/WAXS and macromolecular crystallography beamline
    """
    ALS_BL5FULL_STOP0FULL_STOP1 = "ALS_BL501"
    """
    Protein crystallography beamline at the Advanced Light Source
    """
    ALS_BL5FULL_STOP0FULL_STOP2 = "ALS_BL502"
    """
    Protein crystallography beamline at the Advanced Light Source
    """
    ALS_BL8FULL_STOP2FULL_STOP1 = "ALS_BL821"
    """
    Protein crystallography beamline at the Advanced Light Source
    """
    ALS_BL8FULL_STOP2FULL_STOP2 = "ALS_BL822"
    """
    Protein crystallography beamline at the Advanced Light Source
    """
    ALS_BL8FULL_STOP3FULL_STOP1 = "ALS_BL831"
    """
    High-throughput macromolecular crystallography beamline
    """
    ALS_BL8FULL_STOP3FULL_STOP2 = "ALS_BL832"
    """
    Hard X-ray micro-tomography beamline for non-destructive 3D imaging. Provides high-resolution micro-CT capabilities for biological, geological, and materials samples. Supports absorption and phase contrast imaging modes.
    """
    ALS_BL12FULL_STOP2FULL_STOP2 = "ALS_BL1222"
    """
    High-throughput macromolecular crystallography beamline
    """
    FMX_LEFT_PARENTHESIS17_ID_1RIGHT_PARENTHESIS = "NSLS2_FMX"
    """
    Frontier Microfocus Macromolecular Crystallography beamline for challenging small crystals
    """
    AMX_LEFT_PARENTHESIS17_ID_2RIGHT_PARENTHESIS = "NSLS2_AMX"
    """
    Automated Macromolecular Crystallography beamline for high-throughput structure determination
    """
    NYX_LEFT_PARENTHESIS19_IDRIGHT_PARENTHESIS = "NSLS2_NYX"
    """
    Newest crystallography beamline for rapid data collection
    """
    LiX_LEFT_PARENTHESIS16_IDRIGHT_PARENTHESIS = "NSLS2_LIX"
    """
    Life Science X-ray Scattering beamline for solution SAXS/WAXS
    """
    GMSOLIDUSCA_23_ID_B = "APS_GMCA_23IDB"
    """
    General Medical Sciences and Cancer Institutes Collaborative Access Team - microfocus beamline
    """
    GMSOLIDUSCA_23_ID_D = "APS_GMCA_23IDD"
    """
    General Medical Sciences and Cancer Institutes Collaborative Access Team - standard beamline
    """
    LS_CAT_LEFT_PARENTHESIS21_IDRIGHT_PARENTHESIS = "APS_LSCAT_21ID"
    """
    Life Sciences Collaborative Access Team beamline
    """
    LS_CAT_21_ID_D = "APS_LSCAT_21IDD"
    """
    Life Sciences Collaborative Access Team - undulator station D for macromolecular crystallography
    """
    LS_CAT_21_ID_F = "APS_LSCAT_21IDF"
    """
    Life Sciences Collaborative Access Team - undulator station F for macromolecular crystallography
    """
    LS_CAT_21_ID_G = "APS_LSCAT_21IDG"
    """
    Life Sciences Collaborative Access Team - undulator station G for macromolecular crystallography
    """
    NE_CAT_24_ID_C = "APS_NECAT_24IDC"
    """
    Northeastern Collaborative Access Team - microfocus beamline
    """
    NE_CAT_24_ID_E = "APS_NECAT_24IDE"
    """
    Northeastern Collaborative Access Team - standard beamline
    """
    SER_CAT_LEFT_PARENTHESIS22_IDRIGHT_PARENTHESIS = "APS_SERCAT_22ID"
    """
    Southeast Regional Collaborative Access Team - insertion device beamline
    """
    SER_CAT_LEFT_PARENTHESIS22_BMRIGHT_PARENTHESIS = "APS_SERCAT_22BM"
    """
    Southeast Regional Collaborative Access Team - bending magnet beamline
    """
    SBC_CAT_LEFT_PARENTHESIS19_IDRIGHT_PARENTHESIS = "APS_SBCCAT_19ID"
    """
    Structural Biology Center Collaborative Access Team beamline
    """
    SBC_CAT_LEFT_PARENTHESIS19_BMRIGHT_PARENTHESIS = "APS_SBCCAT_19BM"
    """
    Structural Biology Center Collaborative Access Team - bending magnet beamline for macromolecular crystallography
    """
    BioCARS_LEFT_PARENTHESIS14_IDRIGHT_PARENTHESIS = "APS_BIOCARS_14ID"
    """
    Center for Advanced Radiation Sources - time-resolved crystallography
    """
    BioCAT_LEFT_PARENTHESIS18_IDRIGHT_PARENTHESIS = "APS_BIOCAT_18ID"
    """
    Biophysics Collaborative Access Team - fiber diffraction and SAXS
    """
    IMCA_CAT_LEFT_PARENTHESIS17_IDRIGHT_PARENTHESIS = "APS_IMCACAT_17ID"
    """
    Industrial Macromolecular Crystallography Association Collaborative Access Team
    """
    SSRL_BL9_2 = "SSRL_BL92"
    """
    Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource
    """
    SSRL_BL12_1 = "SSRL_BL121"
    """
    Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource with full remote access for MAD, SAD, and monochromatic data collection
    """
    SSRL_BL12_2 = "SSRL_BL122"
    """
    Solution scattering beamline for SAXS/WAXS at Stanford Synchrotron Radiation Lightsource
    """
    SSRL_BL14_1 = "SSRL_BL141"
    """
    Macromolecular crystallography beamline at Stanford Synchrotron Radiation Lightsource
    """
    MaNDi = "SNS_MANDI"
    """
    Macromolecular Neutron Diffractometer for neutron protein crystallography
    """
    IMAGINE = "HFIR_IMAGINE"
    """
    Image plate single crystal diffractometer for neutron protein crystallography
    """
    Bio_SANS = "SNS_BIOSANS"
    """
    Biological Small-Angle Neutron Scattering instrument
    """
    EQ_SANS = "SNS_EQSANS"
    """
    Extended Q-Range Small-Angle Neutron Scattering instrument
    """


class ImagingModeEnum(str, Enum):
    """
    Imaging modes for electron microscopy
    """
    EFTEM = "EFTEM"
    """
    Energy-filtered transmission electron microscopy
    """
    TEM = "TEM"
    """
    Transmission electron microscopy
    """
    STEM = "STEM"
    """
    Scanning transmission electron microscopy
    """


class DetectorTypeEnum(str, Enum):
    """
    DEPRECATED: Use DetectorTechnologyEnum instead. Legacy enum mixing technologies and brands.
    """
    direct_electron = "direct_electron"
    """
    Direct electron detector
    """
    ccd = "ccd"
    """
    CCD camera
    """
    cmos = "cmos"
    """
    CMOS detector
    """
    hybrid_pixel = "hybrid_pixel"
    """
    Hybrid pixel detector
    """
    eiger = "eiger"
    """
    Dectris EIGER detector (hybrid photon counting)
    """
    pilatus = "pilatus"
    """
    Dectris PILATUS detector
    """
    rayonix = "rayonix"
    """
    Rayonix CCD detector
    """
    adsc = "adsc"
    """
    ADSC CCD detector
    """
    mar = "mar"
    """
    MAR CCD or imaging plate detector
    """


class DetectorTechnologyEnum(str, Enum):
    """
    Generic detector technologies for structural biology imaging
    """
    direct_electron_detector = "direct_electron_detector"
    """
    Direct electron detector for cryo-EM (e.g., Gatan K2/K3, ThermoFisher Falcon, DirectElectron DE-64)
    """
    ccd = "ccd"
    """
    Charge-coupled device camera
    """
    cmos = "cmos"
    """
    Complementary metal-oxide-semiconductor detector
    """
    hybrid_photon_counting = "hybrid_photon_counting"
    """
    Hybrid pixel photon counting detector for X-ray crystallography
    """
    scintillator_coupled = "scintillator_coupled"
    """
    Scintillator-coupled indirect detection
    """
    imaging_plate = "imaging_plate"
    """
    Imaging plate detector
    """
    film = "film"
    """
    Photographic film
    """


class DetectorModeEnum(str, Enum):
    """
    Operating modes for detectors during data collection
    """
    counting = "counting"
    """
    Electron/photon counting mode
    """
    integrating = "integrating"
    """
    Integrating mode (analog)
    """
    super_resolution = "super_resolution"
    """
    Super-resolution mode with oversampling
    """
    linear = "linear"
    """
    Linear response mode
    """
    correlated_double_sampling = "correlated_double_sampling"
    """
    Correlated double sampling mode
    """


class XRaySourceTypeEnum(str, Enum):
    """
    Types of X-ray sources
    """
    synchrotron = "synchrotron"
    """
    Synchrotron radiation source
    """
    rotating_anode = "rotating_anode"
    """
    Rotating anode generator
    """
    microfocus = "microfocus"
    """
    Microfocus sealed tube
    """
    metal_jet = "metal_jet"
    """
    Liquid metal jet source
    """


class TechniqueEnum(str, Enum):
    """
    Structural biology techniques
    """
    cryo_em = "cryo_em"
    """
    Cryo-electron microscopy
    """
    xray_crystallography = "xray_crystallography"
    """
    X-ray crystallography
    """
    saxs = "saxs"
    """
    Small-angle X-ray scattering
    """
    waxs = "waxs"
    """
    Wide-angle X-ray scattering
    """
    sans = "sans"
    """
    Small-angle neutron scattering
    """
    cryo_et = "cryo_et"
    """
    Cryo-electron tomography
    """
    electron_microscopy = "electron_microscopy"
    """
    General electron microscopy
    """
    mass_spectrometry = "mass_spectrometry"
    """
    Mass spectrometry
    """
    xas = "xas"
    """
    X-ray absorption spectroscopy
    """
    xanes = "xanes"
    """
    X-ray absorption near edge structure spectroscopy
    """
    exafs = "exafs"
    """
    Extended X-ray absorption fine structure spectroscopy
    """
    xmcd = "xmcd"
    """
    X-ray magnetic circular dichroism
    """
    neutron_crystallography = "neutron_crystallography"
    """
    Neutron macromolecular crystallography
    """
    fiber_diffraction = "fiber_diffraction"
    """
    Fiber diffraction for structural analysis of fibrous samples
    """
    time_resolved_crystallography = "time_resolved_crystallography"
    """
    Time-resolved macromolecular crystallography
    """
    xray_tomography = "xray_tomography"
    """
    X-ray computed tomography (micro-CT) for 3D imaging
    """
    microed = "microed"
    """
    Micro-electron diffraction for atomic-resolution structure determination from microcrystals
    """
    solution_nmr = "solution_nmr"
    """
    Solution-state nuclear magnetic resonance spectroscopy for structure determination of molecules in solution
    """
    solid_state_nmr = "solid_state_nmr"
    """
    Solid-state nuclear magnetic resonance spectroscopy
    """
    powder_diffraction = "powder_diffraction"
    """
    Powder diffraction
    """
    epr = "epr"
    """
    Electron paramagnetic resonance spectroscopy
    """
    fluorescence_transfer = "fluorescence_transfer"
    """
    Fluorescence resonance energy transfer as a structural restraint
    """
    infrared_spectroscopy = "infrared_spectroscopy"
    """
    Infrared spectroscopy
    """
    integrative_modeling = "integrative_modeling"
    """
    Integrative or hybrid modelling from several kinds of data
    """
    molecular_dynamics = "molecular_dynamics"
    """
    Molecular dynamics simulation
    """


class MDEnsembleEnum(str, Enum):
    """
    Thermodynamic ensemble for MD simulation
    """
    nve = "nve"
    """
    Microcanonical ensemble (constant energy, volume, particle number)
    """
    nvt = "nvt"
    """
    Canonical ensemble (constant temperature, volume, particle number)
    """
    npt = "npt"
    """
    Isothermal-isobaric ensemble (constant temperature, pressure, particle number)
    """


class MDStageEnum(str, Enum):
    """
    Stage within a multi-step MD simulation pipeline
    """
    parameterization = "parameterization"
    """
    Ligand parameterization and charge assignment (e.g., antechamber, parmchk2)
    """
    topology_building = "topology_building"
    """
    System topology construction and solvation (e.g., tleap, pdb2gmx)
    """
    hydrogen_mass_repartitioning = "hydrogen_mass_repartitioning"
    """
    Hydrogen mass repartitioning for larger timesteps (parmed HMR)
    """
    minimization_restrained = "minimization_restrained"
    """
    Energy minimization with positional restraints on solute
    """
    minimization_unrestrained = "minimization_unrestrained"
    """
    Energy minimization without restraints
    """
    heating = "heating"
    """
    Gradual heating from low temperature to target temperature (NVT)
    """
    equilibration_restrained = "equilibration_restrained"
    """
    NPT equilibration with positional restraints
    """
    equilibration_unrestrained = "equilibration_unrestrained"
    """
    NPT equilibration without restraints
    """
    production = "production"
    """
    Production MD data collection
    """


class ProcessingStatusEnum(str, Enum):
    """
    Processing status
    """
    collected = "collected"
    """
    Data has been collected but not yet processed
    """
    raw = "raw"
    """
    Raw data
    """
    preprocessing = "preprocessing"
    """
    Being preprocessed
    """
    processing = "processing"
    """
    Being processed
    """
    completed = "completed"
    """
    Processing completed
    """
    failed = "failed"
    """
    Processing failed
    """


class WorkflowTypeEnum(str, Enum):
    """
    Types of processing workflows
    """
    motion_correction = "motion_correction"
    """
    Motion correction for cryo-EM
    """
    ctf_estimation = "ctf_estimation"
    """
    CTF estimation
    """
    particle_picking = "particle_picking"
    """
    Particle picking
    """
    classification_2d = "classification_2d"
    """
    2D classification
    """
    classification_3d = "classification_3d"
    """
    3D classification
    """
    refinement = "refinement"
    """
    3D refinement
    """
    model_building = "model_building"
    """
    Atomic model building
    """
    phasing = "phasing"
    """
    Phase determination
    """
    integration = "integration"
    """
    Data integration
    """
    scaling = "scaling"
    """
    Data scaling
    """
    saxs_analysis = "saxs_analysis"
    """
    SAXS data analysis
    """
    xas_normalization = "xas_normalization"
    """
    XAS data normalization and background subtraction
    """
    xanes_analysis = "xanes_analysis"
    """
    XANES spectral analysis and edge fitting
    """
    exafs_analysis = "exafs_analysis"
    """
    EXAFS data analysis and shell fitting
    """
    em_2d_classification = "em_2d_classification"
    """
    EM 2D classification
    """
    mass_spec_deconvolution = "mass_spec_deconvolution"
    """
    Mass spectrometry deconvolution
    """
    particle_extraction = "particle_extraction"
    """
    Particle extraction from micrographs
    """
    ab_initio = "ab_initio"
    """
    Ab initio 3D reconstruction
    """
    postprocessing = "postprocessing"
    """
    Map post-processing and sharpening
    """
    map_validation = "map_validation"
    """
    3D map validation
    """
    model_refinement = "model_refinement"
    """
    Atomic model refinement
    """
    model_validation = "model_validation"
    """
    Model validation and quality assessment
    """
    structure_prediction = "structure_prediction"
    """
    Prediction of an atomic model from sequence, with no experimental data (e.g., AlphaFold, RoseTTAFold, Boltz)
    """
    heterogeneity_analysis = "heterogeneity_analysis"
    """
    Analysis of conformational or compositional heterogeneity across particles, discrete or continuous, that assigns particles to states or places them on a latent space (e.g., cryoDRGN, RECOVAR, 3DVA)
    """
    particle_to_model_inference = "particle_to_model_inference"
    """
    An atomic model inferred directly from particle images, with no reconstructed map in between, usually guided by a structure-prediction prior and refining particle poses as it goes (e.g., Fold'EM)
    """
    tilt_series_alignment = "tilt_series_alignment"
    """
    Alignment of the images of a tilt series to a common tilt axis, by fiducial tracking, patch tracking or projection matching (e.g., IMOD etomo, AreTomo)
    """
    tomogram_reconstruction = "tomogram_reconstruction"
    """
    Reconstruction of a tomogram from an aligned tilt series (e.g., weighted back-projection, SART, SIRT)
    """
    ctf_correction = "ctf_correction"
    """
    Correction of images or a tomogram for the contrast transfer function, as distinct from estimating it (e.g., phase flipping, 3D CTF correction in novaCTF)
    """
    denoising = "denoising"
    """
    Noise reduction of images or volumes, often by a trained network (e.g., cryoCARE, Topaz-Denoise, IsoNet)
    """
    segmentation = "segmentation"
    """
    Labelling voxels of a tomogram or map as belonging to a structure such as a membrane, filament or organelle (e.g., MemBrain, Amira, membrain-seg)
    """
    template_matching = "template_matching"
    """
    Locating copies of a known structure in a tomogram or micrograph by cross-correlation with a template (e.g., pytom-match-pick, GAPSTOP, 2DTM)
    """
    subtomogram_averaging = "subtomogram_averaging"
    """
    Alignment and averaging of subvolumes extracted from tomograms to obtain a higher-resolution map of a repeated structure (e.g., RELION, Warp/M, Dynamo, emClarity)
    """
    md_system_setup = "md_system_setup"
    """
    MD system preparation - parameterization, solvation, topology building
    """
    md_minimization = "md_minimization"
    """
    Energy minimization prior to MD simulation
    """
    md_equilibration = "md_equilibration"
    """
    MD equilibration - heating and NPT/NVT equilibration phases
    """
    md_production = "md_production"
    """
    Production molecular dynamics simulation
    """
    md_analysis = "md_analysis"
    """
    Post-simulation trajectory analysis (RMSD, RMSF, clustering, etc.)
    """


class FileFormatEnum(str, Enum):
    """
    File formats
    """
    mrc = "mrc"
    """
    MRC format for EM data
    """
    tiff = "tiff"
    """
    TIFF image format
    """
    hdf5 = "hdf5"
    """
    HDF5 hierarchical data format
    """
    star = "star"
    """
    STAR format for metadata
    """
    pdb = "pdb"
    """
    PDB coordinate format
    """
    mmcif = "mmcif"
    """
    mmCIF format
    """
    mtz = "mtz"
    """
    MTZ reflection format
    """
    cbf = "cbf"
    """
    Crystallographic Binary Format
    """
    cbf_zst = "cbf_zst"
    """
    Zstandard-compressed CBF format
    """
    img = "img"
    """
    Generic diffraction image format
    """
    h5 = "h5"
    """
    HDF5 format (alternative extension)
    """
    ascii = "ascii"
    """
    ASCII text format
    """
    thermo_raw = "thermo_raw"
    """
    Thermo Fisher RAW format
    """
    zip = "zip"
    """
    ZIP compressed archive
    """
    tar = "tar"
    """
    TAR archive format
    """
    mrcs = "mrcs"
    """
    MRC stack format for particle stacks
    """
    eer = "eer"
    """
    EER format for electron counting
    """
    cs = "cs"
    """
    CryoSPARC format
    """
    json = "json"
    """
    JSON data format
    """
    csv = "csv"
    """
    Comma-separated values format
    """
    ccp4 = "ccp4"
    """
    CCP4 map format
    """
    gz = "gz"
    """
    Gzip compressed format
    """
    pdf = "pdf"
    """
    Portable Document Format, as for a validation report
    """
    nmr_star = "nmr_star"
    """
    NMR-STAR format for NMR data (chemical shifts, restraints, sample conditions), as distributed by BMRB
    """
    other = "other"
    """
    A format with no value of its own here; DataFile.description names it
    """
    yaml = "yaml"
    """
    YAML text format (e.g., a facility acquisition protocol sheet)
    """
    mdoc = "mdoc"
    """
    SerialEM autodoc metadata sidecar (.mdoc): per-image or per-tile acquisition parameters for an MRC or TIFF file
    """
    nav = "nav"
    """
    SerialEM navigator file (.nav): acquisition targets with stage coordinates and the maps they were picked from
    """
    dm4 = "dm4"
    """
    Gatan DigitalMicrograph 4 image format (.dm4), commonly used for K2/K3 gain references
    """
    mol2 = "mol2"
    """
    Tripos MOL2 format for parameterized small molecules
    """
    sdf = "sdf"
    """
    Structure-Data File format for chemical structures
    """
    frcmod = "frcmod"
    """
    Amber force field modification file
    """
    prmtop = "prmtop"
    """
    Amber topology (parameter/topology) file
    """
    inpcrd = "inpcrd"
    """
    Amber initial coordinates file
    """
    rst7 = "rst7"
    """
    Amber restart file (ASCII coordinates/velocities)
    """
    netcdf = "netcdf"
    """
    NetCDF trajectory format (Amber mdcrd binary)
    """
    dcd = "dcd"
    """
    DCD trajectory format (CHARMM/NAMD)
    """
    xtc = "xtc"
    """
    XTC compressed trajectory format (GROMACS)
    """
    trr = "trr"
    """
    TRR full-precision trajectory format (GROMACS)
    """
    gro = "gro"
    """
    GROMACS coordinate file format
    """
    top = "top"
    """
    GROMACS topology file format
    """
    tpr = "tpr"
    """
    GROMACS portable binary run input (topology and simulation parameters)
    """
    itp = "itp"
    """
    GROMACS include topology file
    """
    mdp = "mdp"
    """
    GROMACS molecular dynamics parameter file
    """
    cpt = "cpt"
    """
    GROMACS checkpoint file
    """
    edr = "edr"
    """
    GROMACS binary energy file
    """
    mdc = "mdc"
    """
    MDCompress compressed molecular dynamics trajectory
    """
    toml = "toml"
    """
    TOML configuration or metadata file
    """
    png = "png"
    """
    Portable Network Graphics image
    """
    lib = "lib"
    """
    Amber residue library file
    """
    ome_zarr = "ome_zarr"
    """
    OME-Zarr (OME-NGFF) chunked, multiscale array, as used for tomograms and segmentation masks
    """
    tlt = "tlt"
    """
    Tilt angle list with one angle per line, as written by IMOD (.tlt for refined angles, .rawtlt for nominal)
    """
    xf = "xf"
    """
    IMOD linear transform file, one 2D transform per tilt image (.xf)
    """
    aln = "aln"
    """
    AreTomo tilt-series alignment file (.aln)
    """
    ndjson = "ndjson"
    """
    Newline-delimited JSON, one record per line, as used for point and oriented-point annotations
    """
    imod_model = "imod_model"
    """
    IMOD model file (.mod), holding points, contours or meshes
    """
    obj = "obj"
    """
    Wavefront OBJ mesh
    """
    stl = "stl"
    """
    STL triangle mesh
    """
    vtk = "vtk"
    """
    VTK mesh or data file
    """
    glb = "glb"
    """
    glTF binary mesh (.glb)
    """


class DataTypeEnum(str, Enum):
    """
    Types of data
    """
    micrograph = "micrograph"
    """
    Electron micrograph
    """
    diffraction = "diffraction"
    """
    Diffraction pattern
    """
    scattering = "scattering"
    """
    Scattering data
    """
    particles = "particles"
    """
    Particle stack
    """
    volume = "volume"
    """
    3D volume
    """
    model = "model"
    """
    Atomic model
    """
    metadata = "metadata"
    """
    Metadata file
    """
    raw_data = "raw_data"
    """
    Raw experimental data
    """
    processed_data = "processed_data"
    """
    Processed data
    """
    movie = "movie"
    """
    Raw cryo-EM movie
    """
    motion_corrected = "motion_corrected"
    """
    Motion-corrected micrograph
    """
    ctf_estimation = "ctf_estimation"
    """
    CTF estimation results
    """
    particle_coordinates = "particle_coordinates"
    """
    Particle picking coordinates
    """
    class_averages = "class_averages"
    """
    2D or 3D class averages
    """
    fsc_curve = "fsc_curve"
    """
    Fourier Shell Correlation data
    """
    map_half = "map_half"
    """
    Half-map for gold-standard refinement
    """
    validation_report = "validation_report"
    """
    Validation report
    """
    predicted_model = "predicted_model"
    """
    Atomic model predicted from sequence and not fitted to experimental data
    """
    particle_assignments = "particle_assignments"
    """
    Per-particle poses, state or class assignments, and confidence scores
    """
    gain_reference = "gain_reference"
    """
    Detector gain reference image, used to normalise per-pixel sensitivity of raw movie frames
    """
    defect_map = "defect_map"
    """
    Detector defect map listing bad pixels, columns or rows to exclude or interpolate over
    """
    atlas = "atlas"
    """
    Low-magnification grid or grid-square map (often a montage) used to navigate and choose targets, not for reconstruction
    """
    screening_image = "screening_image"
    """
    Medium- or high-magnification image taken to choose targets or assess ice and particle quality, not for reconstruction
    """
    topology = "topology"
    """
    MD system topology (atom types, bonds, charges, force field parameters)
    """
    trajectory = "trajectory"
    """
    MD trajectory (time series of atomic coordinates)
    """
    restart = "restart"
    """
    MD restart/checkpoint file for resuming simulations
    """
    force_field_params = "force_field_params"
    """
    Force field parameter or modification file
    """
    solvated_structure = "solvated_structure"
    """
    Solvated system structure (protein + solvent + ions)
    """
    parameterized_ligand = "parameterized_ligand"
    """
    Small molecule with assigned force field parameters
    """
    md_rmsd = "md_rmsd"
    """
    Root mean square deviation time series
    """
    md_rmsf = "md_rmsf"
    """
    Root mean square fluctuation per atom or residue
    """
    md_clustering = "md_clustering"
    """
    Trajectory pose clustering results
    """
    md_hbond = "md_hbond"
    """
    Hydrogen bond analysis results
    """
    md_interaction_fingerprint = "md_interaction_fingerprint"
    """
    Protein-ligand interaction fingerprint (e.g. ProLIF)
    """
    md_event_detection = "md_event_detection"
    """
    Change-point or event detection results from trajectory analysis
    """
    md_dihedral_entropy = "md_dihedral_entropy"
    """
    Configurational (dihedral) entropy analysis
    """
    md_energy = "md_energy"
    """
    Energy terms from MD simulation output
    """
    tilt_series = "tilt_series"
    """
    Stack of images of one specimen area collected over a range of tilt angles
    """
    tomogram = "tomogram"
    """
    3D volume reconstructed from a tilt series
    """
    tilt_series_alignment = "tilt_series_alignment"
    """
    Per-tilt shifts, rotations and refined angles that align a tilt series, as in IMOD .xf/.tlt or AreTomo .aln files
    """
    segmentation = "segmentation"
    """
    Voxel labels marking structures in a tomogram or map, as a mask or instance segmentation
    """
    mesh = "mesh"
    """
    Surface mesh of a segmented structure
    """


class CollectionModeEnum(str, Enum):
    """
    Data collection modes
    """
    counting = "counting"
    """
    Counting mode
    """
    super_resolution = "super_resolution"
    """
    Super-resolution mode
    """
    continuous = "continuous"
    """
    Continuous collection
    """
    oscillation = "oscillation"
    """
    Oscillation method
    """
    still = "still"
    """
    Still images
    """
    batch = "batch"
    """
    Batch mode collection
    """
    sec_saxs = "sec_saxs"
    """
    SEC-SAXS collection mode
    """
    single_particle = "single_particle"
    """
    Single particle analysis mode
    """


class IlluminationTypeEnum(str, Enum):
    """
    Types of illumination for optical microscopy
    """
    brightfield = "brightfield"
    """
    Brightfield illumination
    """
    darkfield = "darkfield"
    """
    Darkfield illumination
    """
    phase_contrast = "phase_contrast"
    """
    Phase contrast microscopy
    """
    dic = "dic"
    """
    Differential interference contrast (DIC/Nomarski)
    """
    fluorescence = "fluorescence"
    """
    Fluorescence illumination
    """
    confocal = "confocal"
    """
    Confocal laser scanning
    """
    polarized = "polarized"
    """
    Polarized light microscopy
    """
    oblique = "oblique"
    """
    Oblique illumination
    """


class ExpressionSystemEnum(str, Enum):
    """
    Expression systems for recombinant protein production
    """
    bacteria = "bacteria"
    """
    Bacterial expression (e.g., E. coli)
    """
    yeast = "yeast"
    """
    Yeast expression (e.g., S. cerevisiae, P. pastoris)
    """
    insect = "insect"
    """
    Insect cell expression (e.g., Sf9, High Five)
    """
    mammalian = "mammalian"
    """
    Mammalian cell expression (e.g., HEK293, CHO)
    """
    cell_free = "cell_free"
    """
    Cell-free expression system
    """


class PurificationStepEnum(str, Enum):
    """
    Protein purification steps and methods
    """
    affinity_ni_nta = "affinity_ni_nta"
    """
    Affinity chromatography using Ni-NTA resin
    """
    affinity_co_nta = "affinity_co_nta"
    """
    Affinity chromatography using Co-NTA resin
    """
    affinity_strep = "affinity_strep"
    """
    Affinity chromatography using Strep-tag
    """
    affinity_mbp = "affinity_mbp"
    """
    Affinity chromatography using maltose-binding protein (MBP)
    """
    affinity_gst = "affinity_gst"
    """
    Affinity chromatography using glutathione S-transferase (GST)
    """
    tag_cleavage = "tag_cleavage"
    """
    Proteolytic cleavage of purification tags
    """
    ion_exchange = "ion_exchange"
    """
    Ion-exchange chromatography (IEX)
    """
    hydrophobic_interaction = "hydrophobic_interaction"
    """
    Hydrophobic interaction chromatography (HIC)
    """
    size_exclusion = "size_exclusion"
    """
    Size-exclusion chromatography (SEC)
    """
    dialysis = "dialysis"
    """
    Dialysis or buffer exchange
    """


class PhasingMethodEnum(str, Enum):
    """
    Methods for phase determination in X-ray crystallography
    """
    molecular_replacement = "molecular_replacement"
    """
    Molecular replacement (MR)
    """
    sad = "sad"
    """
    Single-wavelength anomalous diffraction (SAD)
    """
    mad = "mad"
    """
    Multi-wavelength anomalous diffraction (MAD)
    """
    sir = "sir"
    """
    Single isomorphous replacement (SIR)
    """
    mir = "mir"
    """
    Multiple isomorphous replacement (MIR)
    """
    siras = "siras"
    """
    Single isomorphous replacement with anomalous scattering (SIRAS)
    """
    miras = "miras"
    """
    Multiple isomorphous replacement with anomalous scattering (MIRAS)
    """
    fragile_mr = "fragile_mr"
    """
    Fragile molecular replacement or ensemble-based MR
    """


class ExperimentalMethodEnum(str, Enum):
    """
    Experimental methods for structure determination
    """
    x_ray_diffraction = "x_ray_diffraction"
    """
    X-ray diffraction
    """
    neutron_diffraction = "neutron_diffraction"
    """
    Neutron diffraction
    """
    electron_diffraction = "electron_diffraction"
    """
    Electron diffraction (e.g., microED)
    """
    fiber_diffraction = "fiber_diffraction"
    """
    Fiber diffraction
    """
    single_particle_analysis = "single_particle_analysis"
    """
    Single-particle cryo-EM reconstruction
    """
    helical_reconstruction = "helical_reconstruction"
    """
    Helical reconstruction of filaments
    """
    subtomogram_averaging = "subtomogram_averaging"
    """
    Averaging of subvolumes extracted from electron tomograms
    """
    electron_tomography = "electron_tomography"
    """
    Electron tomography of a unique object, without averaging
    """
    electron_crystallography = "electron_crystallography"
    """
    Structure from 2D or 3D crystals by electron diffraction or imaging
    """


class LIMSSystemEnum(str, Enum):
    """
    Laboratory Information Management Systems (LIMS) used at structural biology facilities to manage samples, experiments, and data workflows. These systems track samples from shipment through data collection and processing.
    """
    ISPyB_LEFT_PARENTHESISCommunityRIGHT_PARENTHESIS = "ispyb"
    """
    Information System for Protein crystallography Beamlines - the community-maintained variant developed collaboratively by ESRF, MAX IV, SOLEIL, ALBA, and other facilities. Provides comprehensive tracking of samples, data collections, and processing results for macromolecular crystallography. The py-ispyb Python API targets this variant.
    """
    ISPyB_LEFT_PARENTHESISDiamondRIGHT_PARENTHESIS = "ispyb_diamond"
    """
    Diamond Light Source variant of ISPyB, the original reference implementation. Tightly integrated with Diamond's infrastructure and SynchWeb web interface. Shares core schema with community ISPyB but has diverged in extensions and APIs.
    """
    ICAT = "icat"
    """
    ICAT is a metadata catalogue and data management system designed to support large facility experimental data. Used primarily at neutron and photon sources for cataloging experimental data with rich metadata and providing data access APIs.
    """
    MXLive = "mxlive"
    """
    Web-based LIMS developed at the Canadian Light Source for macromolecular crystallography beamlines. Provides sample tracking, data collection scheduling, and integration with automated data processing pipelines.
    """
    MXCuBE_LEFT_PARENTHESISLIMSRIGHT_PARENTHESIS = "mxcube_lims"
    """
    Macromolecular Crystallography Beamline Control Unit Environment - a unified beamline control and experiment management system. Originally developed at ESRF, now a collaborative project. MXCuBE3 is the modern web-based version.
    """
    User_Office_System = "user_office"
    """
    Generic facility user office or proposal management system for tracking beam time proposals, user access, and administrative metadata.
    """


class DataAcquisitionSystemEnum(str, Enum):
    """
    Data acquisition (DAQ) systems for orchestrating experimental data collection at facilities. These systems coordinate hardware, execute scan sequences, and stream data and metadata during experiments.
    """
    Bluesky = "bluesky"
    """
    Event-based data acquisition framework developed at NSLS-II (Brookhaven National Laboratory). Uses a streaming document model with RunStart, Event, and RunStop documents. Built on Python with ophyd for hardware abstraction and databroker for data access. Increasingly adopted at ALS, APS, and international facilities.
    """
    SPEC = "spec"
    """
    Legacy macro-based data acquisition system from Certified Scientific Software. Long-standing standard at synchrotron beamlines, using a command-line interface with macro scripting. Still in use at many facilities but being replaced by modern alternatives.
    """
    Sardana = "sardana"
    """
    Tango-based data acquisition and control system developed at ALBA. Provides a modular framework for beamline control with macro execution, scan management, and integration with Tango device servers.
    """
    GDA = "gda"
    """
    Generic Data Acquisition - Java-based data acquisition framework developed at Diamond Light Source. Provides beamline control, scan execution, and integration with EPICS and other control systems.
    """
    MXCuBE_LEFT_PARENTHESISData_CollectionRIGHT_PARENTHESIS = "mxcube_daq"
    """
    MXCuBE used as data collection interface for macromolecular crystallography. Provides automated data collection strategies, sample centering, and integration with processing pipelines. See also mxcube_lims in LIMSSystemEnum for sample management.
    """
    Blu_Ice = "blu_ice"
    """
    Data collection software developed at SSRL (Stanford Synchrotron Radiation Lightsource) for macromolecular crystallography. Provides graphical interface for sample positioning, data collection strategy, and beamline control.
    """
    JBluIce = "jblue_ice"
    """
    Java-based variant of Blu-Ice deployed at GM/CA (General Medicine and Cancer Institutes Collaborative Access Team) and SER-CAT beamlines at APS.
    """


class ControlSystemEnum(str, Enum):
    """
    Low-level control systems and middleware frameworks for device communication and hardware abstraction at experimental facilities. These provide the foundation layer that data acquisition systems build upon.
    """
    EPICS = "epics"
    """
    Experimental Physics and Industrial Control System - open-source control system framework widely used at accelerators and large experimental facilities worldwide. Provides distributed control with Channel Access protocol, IOCs (Input/Output Controllers), and extensive tool ecosystem.
    """
    Tango_Controls = "tango"
    """
    Object-oriented distributed control system developed at ESRF. Provides device servers, a naming service, and tools for building control applications. Widely adopted at European synchrotrons and other facilities.
    """
    LabVIEW = "labview"
    """
    Graphical programming environment from National Instruments for instrument control and data acquisition. Used at some laboratory and smaller-scale facilities for custom instrument integration.
    """
    OPI = "opi"
    """
    Operator Interface - legacy control system used at ALS before EPICS adoption. Historical reference for older beamline configurations.
    """


class PersonRoleEnum(str, Enum):
    """
    Capacity in which a person is attached to a study, experiment run, workflow run or spatial annotation. One vocabulary rather than one per association, because these roles belong to the person's relationship to the work and travel across all of them - a principal investigator who also collects the data holds two roles, not two differently-named ones.
    """
    principal_investigator = "principal_investigator"
    """
    Scientifically responsible for the work; the PI on the proposal
    """
    co_investigator = "co_investigator"
    """
    Shares scientific responsibility with the principal investigator
    """
    author = "author"
    """
    Credited author of the dataset or its associated publication
    """
    operator = "operator"
    """
    Collected the data at the instrument
    """
    local_contact = "local_contact"
    """
    Facility staff member supporting the collection session
    """
    analyst = "analyst"
    """
    Performed the computational processing or analysis
    """
    reviewer = "reviewer"
    """
    Reviewed or validated the data or its processing
    """
    data_curator = "data_curator"
    """
    Prepared, described or deposited the data
    """
    submitter = "submitter"
    """
    Submitted the data to a facility, archive or repository
    """
    contact = "contact"
    """
    Point of contact for enquiries about the data
    """


class OrganizationTypeEnum(str, Enum):
    """
    Kind of organization. Distinct from FacilityTypeEnum, which says what kind of *facility* something is - the Advanced Light Source is a SYNCHROTRON facility and part of a national_laboratory, and both statements are worth keeping.
    """
    national_laboratory = "national_laboratory"
    """
    National laboratory, e.g. a DOE national lab
    """
    university = "university"
    """
    University or college
    """
    research_institute = "research_institute"
    """
    Independent or institute-level research organization
    """
    government_agency = "government_agency"
    """
    Government department or agency
    """
    funding_agency = "funding_agency"
    """
    Body that funds research
    """
    company = "company"
    """
    Commercial organization
    """
    hospital = "hospital"
    """
    Hospital or clinical research centre
    """
    consortium = "consortium"
    """
    Collaboration or consortium of member organizations
    """
    other = "other"
    """
    Organization that fits none of the above
    """


class OrganizationRoleEnum(str, Enum):
    """
    Capacity in which an organization is attached to a study, or a person to an organization. One vocabulary rather than one per association, matching PersonRoleEnum: these are roles in a relationship, and the same organization is often attached in more than one way.
    """
    host_institution = "host_institution"
    """
    Institution where the work was carried out
    """
    operating_institution = "operating_institution"
    """
    Institution that operates the facility used
    """
    funder = "funder"
    """
    Funded the work; pair with an award number on the association
    """
    collaborating_institution = "collaborating_institution"
    """
    Contributed to the work without hosting it
    """
    depositor = "depositor"
    """
    Deposited the data to an archive or repository
    """
    primary_affiliation = "primary_affiliation"
    """
    A person's main institutional affiliation
    """
    secondary_affiliation = "secondary_affiliation"
    """
    A further current affiliation held by a person
    """
    former_affiliation = "former_affiliation"
    """
    An affiliation a person held previously
    """


class SampleRoleEnum(str, Enum):
    """
    Role of a sample in a study
    """
    target = "target"
    """
    Primary sample under investigation
    """
    control = "control"
    """
    Control sample for comparison
    """
    reference = "reference"
    """
    Reference standard or calibrant
    """
    blank = "blank"
    """
    Buffer blank or negative control
    """


class ExperimentSampleRoleEnum(str, Enum):
    """
    Role of a sample in an experiment
    """
    target = "target"
    """
    Primary target of measurement
    """
    buffer_blank = "buffer_blank"
    """
    Buffer-only measurement for subtraction
    """
    standard = "standard"
    """
    Calibration or reference standard
    """
    size_marker = "size_marker"
    """
    Molecular weight marker
    """


class SampleProteinRoleEnum(str, Enum):
    """
    Part a protein plays in a sample
    """
    target = "target"
    """
    The protein under investigation
    """
    subunit = "subunit"
    """
    One subunit of a complex that is the target as a whole
    """
    binding_partner = "binding_partner"
    """
    A protein present for its interaction with the target, such as a substrate, inhibitor or antibody
    """
    fusion_partner = "fusion_partner"
    """
    A solubility or affinity fusion partner left attached (e.g., MBP, GST, GFP)
    """
    chaperone = "chaperone"
    """
    A chaperone or scaffold added to stabilize or reconstitute the target
    """
    carrier = "carrier"
    """
    A membrane scaffold protein or other protein that forms the host a membrane protein target sits in, as MSP1D1 does for a nanodisc
    """
    contaminant = "contaminant"
    """
    A protein present unintentionally and identified after the fact
    """
    standard = "standard"
    """
    A reference protein added for calibration or as a size marker
    """


class SampleNucleicAcidRoleEnum(str, Enum):
    """
    Part a nucleic acid plays in a sample
    """
    target = "target"
    """
    The nucleic acid under investigation
    """
    subunit = "subunit"
    """
    One strand of a duplex, or one chain of an assembly, that is the target as a whole
    """
    binding_partner = "binding_partner"
    """
    A nucleic acid present for its interaction with the target, such as the DNA site a transcription factor binds, an aptamer, or an enzyme substrate
    """
    template = "template"
    """
    The strand a polymerase or reverse transcriptase reads
    """
    primer = "primer"
    """
    The strand a polymerase extends
    """
    guide = "guide"
    """
    A guide RNA or DNA that directs a nuclease or other effector to its target (e.g., sgRNA, crRNA)
    """
    scaffold = "scaffold"
    """
    A nucleic acid used as a structural scaffold, as in DNA origami or a nanoparticle assembly
    """
    contaminant = "contaminant"
    """
    A nucleic acid present unintentionally and identified after the fact, such as host DNA co-purified with a protein
    """
    standard = "standard"
    """
    A reference nucleic acid added for calibration or as a size marker
    """


class NucleicAcidTypeEnum(str, Enum):
    """
    Chemical type of a nucleic acid polymer. The mmCIF _entity_poly.type value is given for each.
    """
    dna = "dna"
    """
    Deoxyribonucleic acid (mmCIF: polydeoxyribonucleotide)
    """
    rna = "rna"
    """
    Ribonucleic acid (mmCIF: polyribonucleotide)
    """
    dna_rna_hybrid = "dna_rna_hybrid"
    """
    A single strand containing both deoxyribo- and ribonucleotides (mmCIF: polydeoxyribonucleotide/polyribonucleotide hybrid)
    """
    peptide_nucleic_acid = "peptide_nucleic_acid"
    """
    Peptide nucleic acid, a synthetic analogue with a peptide-like backbone (mmCIF: peptide nucleic acid)
    """
    other = "other"
    """
    Another nucleic acid analogue, such as a locked nucleic acid, morpholino or threose nucleic acid
    """


class NucleicAcidFormEnum(str, Enum):
    """
    Form a nucleic acid strand takes in a sample
    """
    single_stranded = "single_stranded"
    """
    Unpaired, or with no defined secondary structure
    """
    double_stranded = "double_stranded"
    """
    Paired with a complementary strand in a duplex, including a self-complementary strand paired with a second copy of itself
    """
    hairpin = "hairpin"
    """
    Folded back on itself to form a stem-loop
    """
    triplex = "triplex"
    """
    Three strands, a third strand bound in the major groove of a duplex
    """
    quadruplex = "quadruplex"
    """
    Four-stranded, such as a G-quadruplex or i-motif
    """
    junction = "junction"
    """
    A three- or four-way junction, such as a Holliday junction
    """
    circular = "circular"
    """
    Covalently closed circle, such as a plasmid or a circular RNA
    """
    other = "other"
    """
    A form not listed, described in the association's description
    """


class NucleicAcidSourceEnum(str, Enum):
    """
    How a nucleic acid strand was produced for a preparation
    """
    chemical_synthesis = "chemical_synthesis"
    """
    Solid-phase chemical synthesis, as for most oligonucleotides
    """
    in_vitro_transcription = "in_vitro_transcription"
    """
    Transcribed in vitro, typically by T7 RNA polymerase from a DNA template
    """
    pcr_amplification = "pcr_amplification"
    """
    Amplified by PCR
    """
    plasmid_preparation = "plasmid_preparation"
    """
    Purified as plasmid DNA from a host
    """
    isolated_from_organism = "isolated_from_organism"
    """
    Purified from cells, tissue or virions without amplification, as for native tRNA or genomic DNA
    """
    other = "other"
    """
    A method not listed, described in the association's description
    """


class SampleComponentTypeEnum(str, Enum):
    """
    Kinds of thing a sample may contain. The first three are described by an entity record; the rest are named by title and an ontology term.
    """
    protein = "protein"
    """
    A protein or peptide, described by a Protein record
    """
    nucleic_acid = "nucleic_acid"
    """
    A DNA or RNA strand, described by a NucleicAcid record
    """
    small_molecule = "small_molecule"
    """
    A ligand, cofactor, metal ion, lipid, detergent, sugar or additive, described by a SmallMolecule record
    """
    virus_particle = "virus_particle"
    """
    A virion or virus-like particle, named by its NCBI Taxonomy term
    """
    organelle = "organelle"
    """
    An organelle or other cellular substructure such as a ribosome, a proteasome or a mitochondrion, named by its GO cellular component term
    """
    cell = "cell"
    """
    A whole cell, named by its Cell Ontology or NCBI Taxonomy term
    """
    tissue = "tissue"
    """
    A tissue or tissue section, named by its UBERON term
    """
    membrane_mimetic = "membrane_mimetic"
    """
    A nanodisc, liposome, bicelle, micelle or amphipol that hosts a membrane protein
    """
    nanoparticle = "nanoparticle"
    """
    A synthetic nanoparticle or scaffold
    """
    other = "other"
    """
    A component of a kind not listed, described in title and description
    """


class SampleComponentRoleEnum(str, Enum):
    """
    Part a component plays in a sample. A superset of SampleProteinRoleEnum and SampleNucleicAcidRoleEnum, so a role given on an association can be repeated on the component without translation.
    """
    target = "target"
    """
    The thing under investigation
    """
    subunit = "subunit"
    """
    One subunit or strand of a complex that is the target as a whole
    """
    binding_partner = "binding_partner"
    """
    A macromolecule present for its interaction with the target: an antibody, a substrate protein, the DNA site a transcription factor binds
    """
    ligand = "ligand"
    """
    A small molecule present for its binding to the target, where a more specific role does not apply
    """
    substrate = "substrate"
    """
    A substrate of an enzyme in the sample, including a non-hydrolysable analogue
    """
    product = "product"
    """
    A product of an enzyme in the sample
    """
    inhibitor = "inhibitor"
    """
    A small molecule or macromolecule that inhibits the target
    """
    activator = "activator"
    """
    A small molecule or macromolecule that activates the target
    """
    cofactor = "cofactor"
    """
    A cofactor, coenzyme, prosthetic group or structural metal ion of the target
    """
    fusion_partner = "fusion_partner"
    """
    A solubility or affinity fusion partner left attached (e.g., MBP, GST, GFP)
    """
    chaperone = "chaperone"
    """
    A chaperone or scaffold added to stabilize or reconstitute the target
    """
    template = "template"
    """
    The strand a polymerase or reverse transcriptase reads
    """
    primer = "primer"
    """
    The strand a polymerase extends
    """
    guide = "guide"
    """
    A guide RNA or DNA that directs a nuclease or other effector to its target
    """
    scaffold = "scaffold"
    """
    A structural scaffold, as in DNA origami or a nanoparticle assembly
    """
    carrier = "carrier"
    """
    A nanodisc, micelle, liposome or other host that holds a membrane protein
    """
    additive = "additive"
    """
    A cryoprotectant, precipitant, reducing agent or other additive that is part of the sample rather than of the buffer
    """
    contaminant = "contaminant"
    """
    Present unintentionally and identified after the fact
    """
    standard = "standard"
    """
    A reference added for calibration or as a size marker
    """


class ComponentInteractionTypeEnum(str, Enum):
    """
    What the subject of a SampleComponentInteraction does to its object. Each term reads in the direction subject to object. Some relationships are symmetric - base_pairs_with, crosslinked_to, forms_complex_with, competes_with, no_interaction - and the row is still ordered: write one row, not two, and put the target or the larger partner as the object where there is a choice.
    """
    binds = "binds"
    """
    Subject binds object non-covalently, where a more specific term does not apply
    """
    inhibits = "inhibits"
    """
    Subject inhibits object
    """
    activates = "activates"
    """
    Subject activates object
    """
    is_substrate_of = "is_substrate_of"
    """
    Subject is a substrate of object, an enzyme
    """
    is_product_of = "is_product_of"
    """
    Subject is a product of object, an enzyme
    """
    is_cofactor_of = "is_cofactor_of"
    """
    Subject is a cofactor, coenzyme or prosthetic group of object
    """
    is_coordinated_by = "is_coordinated_by"
    """
    Subject, a metal ion, is coordinated by object
    """
    cleaves = "cleaves"
    """
    Subject cleaves object, as a nuclease cleaves its target strand or a protease its substrate
    """
    covalently_modifies = "covalently_modifies"
    """
    Subject adds a covalent modification to object, as a kinase phosphorylates its substrate
    """
    covalently_linked_to = "covalently_linked_to"
    """
    Subject is covalently bonded to object: a covalent inhibitor, a glycan, a lipid anchor
    """
    crosslinked_to = "crosslinked_to"
    """
    Subject is joined to object by a chemical crosslinker
    """
    base_pairs_with = "base_pairs_with"
    """
    Subject, a nucleic acid, is base-paired with object: the two strands of a duplex, a guide with its target
    """
    embedded_in = "embedded_in"
    """
    Subject, a membrane protein, sits in object, a membrane mimetic
    """
    solubilized_by = "solubilized_by"
    """
    Subject is kept in solution by object, a detergent or amphipol
    """
    encapsulated_in = "encapsulated_in"
    """
    Subject is enclosed by object: a genome in a capsid, a cargo in a liposome
    """
    forms_complex_with = "forms_complex_with"
    """
    Subject and object are parts of one assembly, where the nature of the contact is not specified. Symmetric; one row, target as object
    """
    competes_with = "competes_with"
    """
    Subject competes with object for the same site on a third component
    """
    no_interaction = "no_interaction"
    """
    Subject is expected not to interact with object: a negative control pairing
    """


class InteractionStatusEnum(str, Enum):
    """
    Standing of an interaction claim: the sample's design, prior knowledge, or this dataset's result
    """
    designed = "designed"
    """
    The pairing the sample was made to test or to capture
    """
    expected = "expected"
    """
    Known or predicted from prior work, and assumed to hold in this sample
    """
    observed = "observed"
    """
    Seen in this dataset's data: density for the ligand, a shift in the scattering curve, a crosslink
    """
    not_observed = "not_observed"
    """
    Designed or expected, and not seen in this dataset's data
    """


class ChemicalClassEnum(str, Enum):
    """
    Broad chemical kind of a SmallMolecule
    """
    ion = "ion"
    """
    A metal or other inorganic ion: Zn2+, Mg2+, Ca2+, Cl-
    """
    lipid = "lipid"
    """
    A lipid: a phospholipid, sterol, fatty acid or lipid anchor
    """
    detergent = "detergent"
    """
    A detergent or amphipol used to solubilize a membrane protein
    """
    carbohydrate = "carbohydrate"
    """
    A sugar, glycan or glycan fragment
    """
    nucleotide = "nucleotide"
    """
    A free nucleotide or nucleotide analogue: ATP, GDP, AMP-PNP, NAD
    """
    amino_acid = "amino_acid"
    """
    A free amino acid or amino acid derivative
    """
    organic = "organic"
    """
    An organic small molecule in no more specific class: a drug, a fragment, a natural product, a dye
    """
    polymer = "polymer"
    """
    A synthetic polymer such as PEG
    """
    other = "other"
    """
    A compound in no class listed
    """


class InstrumentRoleEnum(str, Enum):
    """
    Role of an instrument in an experiment
    """
    primary = "primary"
    """
    Primary data collection instrument
    """
    detector = "detector"
    """
    Secondary detector or detection component
    """
    sample_handler = "sample_handler"
    """
    Automated sample handling or positioning
    """


class InputTypeEnum(str, Enum):
    """
    Type of input for a workflow
    """
    raw_data = "raw_data"
    """
    Raw experimental data
    """
    reference = "reference"
    """
    Reference data (e.g., PDB model, database)
    """
    parameters = "parameters"
    """
    Processing parameters file
    """
    mask = "mask"
    """
    Mask or selection file
    """
    particles = "particles"
    """
    Particle images, with or without poses, that the workflow fits or reconstructs from
    """
    structure_prior = "structure_prior"
    """
    A predicted or previously determined structure the workflow starts from and lets the data move, as opposed to a fixed reference it is compared or aligned against
    """
    particle_assignments = "particle_assignments"
    """
    Per-particle poses, state or class assignments, or confidence scores produced by an earlier run, used to select or split particles
    """
    tilt_series = "tilt_series"
    """
    Tilt series to be aligned or reconstructed into a tomogram
    """
    tilt_series_alignment = "tilt_series_alignment"
    """
    Per-tilt shifts, rotations and refined angles from an earlier alignment, applied during reconstruction
    """
    tomogram = "tomogram"
    """
    Tomogram to be denoised, segmented, searched or averaged from
    """


class OutputTypeEnum(str, Enum):
    """
    Types of outputs from computational workflows
    """
    map = "map"
    """
    Density map or reconstructed volume
    """
    model = "model"
    """
    Atomic model or coordinates
    """
    particles = "particles"
    """
    Particle stack or extracted particles
    """
    micrographs = "micrographs"
    """
    Motion-corrected micrographs
    """
    ctf_estimates = "ctf_estimates"
    """
    CTF estimation results
    """
    metadata = "metadata"
    """
    Metadata or parameter files
    """
    statistics = "statistics"
    """
    Processing statistics or quality metrics
    """
    processed_data = "processed_data"
    """
    Processed or derived data files
    """
    log = "log"
    """
    Processing log files
    """
    particle_coordinates = "particle_coordinates"
    """
    Positions of particles or other objects picked in a micrograph or tomogram
    """
    particle_assignments = "particle_assignments"
    """
    Per-particle poses, state or class assignments, and confidence scores
    """
    tilt_series_alignment = "tilt_series_alignment"
    """
    Per-tilt shifts, rotations and refined angles that align a tilt series
    """
    tomogram = "tomogram"
    """
    Tomogram reconstructed from a tilt series, or a processed version of one (denoised, filtered, or an even or odd half)
    """
    segmentation = "segmentation"
    """
    Voxel labels marking structures in a tomogram or map, as a mask or instance segmentation
    """
    mesh = "mesh"
    """
    Surface mesh of a segmented structure
    """


class IceContaminationEnum(str, Enum):
    """
    Assessment of ice contamination level on a cryo-EM grid
    """
    none = "none"
    """
    No ice contamination observed
    """
    limited = "limited"
    """
    Limited ice contamination that does not significantly affect data quality
    """
    severe = "severe"
    """
    Severe ice contamination that significantly degrades data quality
    """


class IceQualityEnum(str, Enum):
    """
    Assessment of vitreous ice thickness/quality for cryo-EM data collection
    """
    ideal = "ideal"
    """
    Ice thickness is ideal for data collection
    """
    too_thin = "too_thin"
    """
    Ice is too thin, risk of air exposure or beam damage
    """
    too_thick = "too_thick"
    """
    Ice is too thick, reducing contrast and signal quality
    """


class ParticleConcentrationEnum(str, Enum):
    """
    Assessment of particle concentration on a cryo-EM grid
    """
    optimal = "optimal"
    """
    Particle concentration is suitable for data collection
    """
    too_low = "too_low"
    """
    Particle concentration is too low for efficient data collection
    """
    too_high = "too_high"
    """
    Particle concentration is too high, causing overlapping particles
    """


class AlignmentTypeEnum(str, Enum):
    """
    Whether a tilt-series alignment is global or local
    """
    global_alignment = "global_alignment"
    """
    Only a rigid alignment of each image is available
    """
    local_alignment = "local_alignment"
    """
    A non-rigid alignment of each image is available
    """


class AlignmentMethodEnum(str, Enum):
    """
    What a tilt-series alignment was computed from
    """
    fiducial_based = "fiducial_based"
    """
    Computed from fiducial markers
    """
    patch_tracking = "patch_tracking"
    """
    Computed by tracking patches of the specimen, without fiducials, as IMOD does
    """
    projection_matching = "projection_matching"
    """
    Computed by matching the images to projections of a reconstruction, as AreTomo does
    """
    simulated = "simulated"
    """
    Derived from the known geometry of a simulated tilt series
    """


class FiducialAlignmentStatusEnum(str, Enum):
    """
    Whether a tomogram's alignment used fiducial markers
    """
    fiducial = "fiducial"
    """
    Aligned with fiducial markers
    """
    non_fiducial = "non_fiducial"
    """
    Aligned without fiducial markers
    """


class TomogramProcessingEnum(str, Enum):
    """
    Processing applied to a tomogram after reconstruction
    """
    raw = "raw"
    """
    Not processed after reconstruction
    """
    denoised = "denoised"
    """
    Denoised
    """
    filtered = "filtered"
    """
    Filtered
    """
    filtered_even = "filtered_even"
    """
    Filtered, and created from the even frames only
    """
    filtered_odd = "filtered_odd"
    """
    Filtered, and created from the odd frames only
    """


class TomogramReconstructionMethodEnum(str, Enum):
    """
    Algorithm used to reconstruct a tomogram
    """
    wbp = "wbp"
    """
    Weighted back-projection
    """
    sart = "sart"
    """
    Simultaneous algebraic reconstruction technique
    """
    sirt = "sirt"
    """
    Simultaneous iterative reconstruction technique
    """
    fourier_space = "fourier_space"
    """
    Fourier-space reconstruction
    """
    unknown = "unknown"
    """
    The source states that the method is not known; leave the field unset when the source says nothing
    """


class AnnotationMethodTypeEnum(str, Enum):
    """
    How far a spatial annotation was made by hand or by software
    """
    manual = "manual"
    """
    Made by hand
    """
    automated = "automated"
    """
    Made by software, with no manual step
    """
    hybrid = "hybrid"
    """
    Made by software and by hand together, such as a network's prediction that a person corrected
    """
    simulated = "simulated"
    """
    Known from a simulation rather than found in an image
    """


class AnnotationMethodLinkTypeEnum(str, Enum):
    """
    What a link to an annotation method points at
    """
    source_code = "source_code"
    """
    Source code of the method
    """
    models_weights = "models_weights"
    """
    Weights of the trained model used
    """
    documentation = "documentation"
    """
    Documentation of the method
    """
    website = "website"
    """
    Website of the method or tool
    """
    other = "other"
    """
    Any other resource
    """


class AnnotationShapeTypeEnum(str, Enum):
    """
    Kind of geometry that represents a spatial annotation
    """
    point = "point"
    """
    A list of positions
    """
    oriented_point = "oriented_point"
    """
    A list of positions, each with an orientation
    """
    segmentation_mask = "segmentation_mask"
    """
    A volume marking which voxels belong to the object
    """
    instance_segmentation_mask = "instance_segmentation_mask"
    """
    A volume in which each instance of the object has its own label
    """
    instance_segmentation = "instance_segmentation"
    """
    A list of points, each labelled with the instance it belongs to
    """
    mesh = "mesh"
    """
    A surface mesh
    """
    global_caption = "global_caption"
    """
    A text caption for the whole tomogram
    """
    annotation_caption = "annotation_caption"
    """
    A text caption for each instance of another shape
    """


class TiltingSchemeEnum(str, Enum):
    """
    Stage tilting scheme used during data collection, including `none` for untilted acquisitions
    """
    none = "none"
    """
    No tilting performed (single exposure or non-tilt acquisition)
    """
    dose_symmetric = "dose_symmetric"
    """
    Dose-symmetric tilt scheme alternating around zero tilt to minimize accumulated dose at low tilt angles
    """
    linear = "linear"
    """
    Linear tilt scheme collecting images in a single sweep from minimum to maximum tilt
    """
    continuous = "continuous"
    """
    Continuous rotation data collection (e.g., used in MicroED/3DED)
    """
    bidirectional = "bidirectional"
    """
    Two sweeps from a starting tilt: out to one end of the range, then back to the start and out to the other end
    """



class AttributeValue(ConfiguredBaseModel):
    """
    The value for any attribute of an entity. This object can hold both the un-normalized atomic value and the structured value.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True,
         'class_uri': 'nmdc:AttributeValue',
         'from_schema': 'http://w3id.org/lambda/types'})

    attribute: Optional[Attribute] = Field(default=None, description="""The attribute being represented.""", json_schema_extra = { "linkml_meta": {'alias': 'attribute', 'domain_of': ['AttributeValue']} })
    raw_value: Optional[str] = Field(default=None, description="""Unnormalized atomic string representation, suggested syntax {number} {unit}""", json_schema_extra = { "linkml_meta": {'alias': 'raw_value', 'domain_of': ['AttributeValue']} })


class Attribute(ConfiguredBaseModel):
    """
    A domain, measurement, attribute, property, or any descriptor for additional properties to be added to an entity. Where available, please use OBO Foundry ontologies or other controlled vocabularies for attributes; the label should be the term name from the ontology and the id should be the fully-qualified CURIE.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/types'})

    id: Optional[str] = Field(default=None, description="""A CURIE for the attribute, should one exist. Where available, please use OBO Foundry ontologies or other controlled vocabularies for labelling attributes; the id should be the term ID from the ontology.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing'], 'recommended': True} })
    label: str = Field(default=..., description="""Text string to describe the attribute. Where available, please use OBO Foundry ontologies or other controlled vocabularies for labelling attributes; the label should be the term name from the ontology.""", json_schema_extra = { "linkml_meta": {'alias': 'label',
         'aliases': ['name', 'title'],
         'domain_of': ['Attribute', 'OntologyTerm']} })


class QuantityValue(AttributeValue):
    """
    A simple quantity value, representing a measurement with a numeric value and unit. This allows data providers to specify measurements in their preferred unit while enabling standardized interpretation. For example, a pixel size could be specified as 1.5 micrometers or 15 Angstroms, with the unit clearly specified.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nmdc:QuantityValue',
         'from_schema': 'http://w3id.org/lambda/types',
         'mappings': ['schema:QuantityValue'],
         'slot_usage': {'numeric_value': {'description': 'The numerical value of the '
                                                         'quantity. May be null if the '
                                                         'value is unknown or not '
                                                         'measured.',
                                          'name': 'numeric_value',
                                          'required': False},
                        'raw_value': {'description': 'Unnormalized atomic string '
                                                     'representation, suggested syntax '
                                                     '{number} {unit}',
                                      'examples': [{'value': '1.5 micrometers'},
                                                   {'value': '50 Angstroms'}],
                                      'name': 'raw_value'},
                        'unit': {'description': 'The unit of measurement (e.g., '
                                                '"Angstroms", "micrometers", '
                                                '"kilodaltons"). Should match the UCUM '
                                                'standard notation or Unit Ontology.',
                                 'name': 'unit',
                                 'required': True}}})

    maximum_numeric_value: Optional[float] = Field(default=None, description="""The maximum value part, expressed as a number, of the quantity value when the value covers a range.""", json_schema_extra = { "linkml_meta": {'alias': 'maximum_numeric_value',
         'domain_of': ['QuantityValue'],
         'is_a': 'numeric_value',
         'mappings': ['nmdc:maximum_numeric_value']} })
    minimum_numeric_value: Optional[float] = Field(default=None, description="""The minimum value part, expressed as a number, of the quantity value when the value covers a range.""", json_schema_extra = { "linkml_meta": {'alias': 'minimum_numeric_value',
         'domain_of': ['QuantityValue'],
         'is_a': 'numeric_value',
         'mappings': ['nmdc:minimum_numeric_value']} })
    numeric_value: Optional[float] = Field(default=None, description="""The numerical value of the quantity. May be null if the value is unknown or not measured.""", json_schema_extra = { "linkml_meta": {'alias': 'numeric_value',
         'domain_of': ['QuantityValue'],
         'mappings': ['nmdc:numeric_value', 'qud:quantityValue', 'schema:value']} })
    unit: str = Field(default=..., description="""The unit of measurement (e.g., \"Angstroms\", \"micrometers\", \"kilodaltons\"). Should match the UCUM standard notation or Unit Ontology.""", json_schema_extra = { "linkml_meta": {'alias': 'unit',
         'aliases': ['scale'],
         'domain_of': ['QuantityValue', 'BiophysicalProperty'],
         'mappings': ['nmdc:unit', 'qud:unit', 'schema:unitCode', 'UO:0000000']} })
    unit_cv_id: Optional[str] = Field(default=None, description="""The unit of the quantity, expressed as a CURIE from the Unit Ontology (e.g., UO:0000016 for micrometer).""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cv_id', 'domain_of': ['QuantityValue']} })
    attribute: Optional[Attribute] = Field(default=None, description="""The attribute being represented.""", json_schema_extra = { "linkml_meta": {'alias': 'attribute', 'domain_of': ['AttributeValue']} })
    raw_value: Optional[str] = Field(default=None, description="""Unnormalized atomic string representation, suggested syntax {number} {unit}""", json_schema_extra = { "linkml_meta": {'alias': 'raw_value',
         'domain_of': ['AttributeValue'],
         'examples': [{'value': '1.5 micrometers'}, {'value': '50 Angstroms'}]} })


class TextValue(AttributeValue):
    """
    A value described using a text string, optionally with a controlled vocabulary ID.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nmdc:TextValue', 'from_schema': 'http://w3id.org/lambda/types'})

    value: str = Field(default=..., description="""The text value""", json_schema_extra = { "linkml_meta": {'alias': 'value',
         'domain_of': ['TextValue', 'DateTimeValue', 'BiophysicalProperty']} })
    value_cv_id: Optional[str] = Field(default=None, description="""For values in a controlled vocabulary, the CV ID for the value.""", json_schema_extra = { "linkml_meta": {'alias': 'value_cv_id', 'domain_of': ['TextValue']} })
    attribute: Optional[Attribute] = Field(default=None, description="""The attribute being represented.""", json_schema_extra = { "linkml_meta": {'alias': 'attribute', 'domain_of': ['AttributeValue']} })
    raw_value: Optional[str] = Field(default=None, description="""Unnormalized atomic string representation, suggested syntax {number} {unit}""", json_schema_extra = { "linkml_meta": {'alias': 'raw_value', 'domain_of': ['AttributeValue']} })


class DateTimeValue(AttributeValue):
    """
    A date or date and time value.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'class_uri': 'nmdc:DateTimeValue',
         'from_schema': 'http://w3id.org/lambda/types'})

    value: str = Field(default=..., description="""The date or date/time value, expressed in ISO 8601-compatible form. Dates should be expressed as YYYY-MM-DD; times should be expressed as HH:MM:SS with optional milliseconds and an indication of the timezone.""", json_schema_extra = { "linkml_meta": {'alias': 'value',
         'domain_of': ['TextValue', 'DateTimeValue', 'BiophysicalProperty'],
         'examples': [{'value': '2025-11-09'}, {'value': '2025-09-16T22:48:54Z'}]} })
    attribute: Optional[Attribute] = Field(default=None, description="""The attribute being represented.""", json_schema_extra = { "linkml_meta": {'alias': 'attribute', 'domain_of': ['AttributeValue']} })
    raw_value: Optional[str] = Field(default=None, description="""Unnormalized atomic string representation, suggested syntax {number} {unit}""", json_schema_extra = { "linkml_meta": {'alias': 'raw_value', 'domain_of': ['AttributeValue']} })


class NamedThing(ConfiguredBaseModel):
    """
    A named thing
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True, 'from_schema': 'http://w3id.org/lambda/'})

    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ProteinAnnotation(NamedThing):
    """
    Base class for all protein-related functional and structural annotations
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class FunctionalSite(ProteinAnnotation):
    """
    Functional sites including catalytic, binding, and regulatory sites
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    site_type: FunctionalSiteTypeEnum = Field(default=..., description="""Type of functional site""", json_schema_extra = { "linkml_meta": {'alias': 'site_type', 'domain_of': ['FunctionalSite']} })
    site_name: Optional[str] = Field(default=None, description="""Common name for this site""", json_schema_extra = { "linkml_meta": {'alias': 'site_name', 'domain_of': ['FunctionalSite']} })
    residues: Optional[list[str]] = Field(default=None, description="""List of residues forming the functional site. Each should be specified as a string (e.g., \"45\", \"120A\").""", json_schema_extra = { "linkml_meta": {'alias': 'residues', 'domain_of': ['FunctionalSite']} })
    ligand_interactions: Optional[list[LigandInteraction]] = Field(default=None, description="""Ligands that interact with this site""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_interactions',
         'domain_of': ['FunctionalSite', 'AggregatedProteinView', 'Sample', 'Protein']} })
    conservation_score: Optional[float] = Field(default=None, description="""Evolutionary conservation score (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'conservation_score',
         'domain_of': ['FunctionalSite', 'EvolutionaryConservation']} })
    functional_importance: Optional[str] = Field(default=None, description="""Description of functional importance""", json_schema_extra = { "linkml_meta": {'alias': 'functional_importance', 'domain_of': ['FunctionalSite']} })
    go_terms: Optional[list[str]] = Field(default=None, description="""Associated Gene Ontology terms""", json_schema_extra = { "linkml_meta": {'alias': 'go_terms', 'domain_of': ['FunctionalSite', 'Protein', 'NucleicAcid']} })
    ec_number: Optional[str] = Field(default=None, description="""Enzyme Commission number for catalytic sites""", json_schema_extra = { "linkml_meta": {'alias': 'ec_number', 'domain_of': ['FunctionalSite']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('ec_number')
    def pattern_ec_number(cls, v):
        pattern=re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid ec_number format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid ec_number format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class StructuralFeature(ProteinAnnotation):
    """
    Structural features and properties of protein regions
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    feature_type: StructuralFeatureTypeEnum = Field(default=..., description="""Type of structural feature""", json_schema_extra = { "linkml_meta": {'alias': 'feature_type', 'domain_of': ['StructuralFeature']} })
    secondary_structure: Optional[SecondaryStructureEnum] = Field(default=None, description="""Secondary structure assignment""", json_schema_extra = { "linkml_meta": {'alias': 'secondary_structure', 'domain_of': ['StructuralFeature']} })
    solvent_accessibility: Optional[float] = Field(default=None, description="""Relative solvent accessible surface area (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'solvent_accessibility', 'domain_of': ['StructuralFeature']} })
    backbone_flexibility: Optional[float] = Field(default=None, description="""B-factor or flexibility measure""", json_schema_extra = { "linkml_meta": {'alias': 'backbone_flexibility', 'domain_of': ['StructuralFeature']} })
    disorder_probability: Optional[float] = Field(default=None, description="""Probability of disorder (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'disorder_probability', 'domain_of': ['StructuralFeature']} })
    conformational_state: Optional[ConformationalStateEnum] = Field(default=None, description="""Conformational state descriptor""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_state',
         'domain_of': ['StructuralFeature', 'WorkflowOutputAssociation']} })
    structural_motif: Optional[str] = Field(default=None, description="""Known structural motif""", json_schema_extra = { "linkml_meta": {'alias': 'structural_motif', 'domain_of': ['StructuralFeature']} })
    domain_assignment: Optional[str] = Field(default=None, description="""Domain database assignment (CATH, SCOP, Pfam)""", json_schema_extra = { "linkml_meta": {'alias': 'domain_assignment', 'domain_of': ['StructuralFeature']} })
    domain_id: Optional[str] = Field(default=None, description="""Domain identifier from domain database""", json_schema_extra = { "linkml_meta": {'alias': 'domain_id', 'domain_of': ['StructuralFeature']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class ProteinProteinInteraction(ProteinAnnotation):
    """
    Protein-protein interactions and interfaces
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    partner_protein_id: str = Field(default=..., description="""UniProt ID of interacting partner""", json_schema_extra = { "linkml_meta": {'alias': 'partner_protein_id', 'domain_of': ['ProteinProteinInteraction']} })
    partner_chain_id: Optional[str] = Field(default=None, description="""Chain ID of interacting partner""", json_schema_extra = { "linkml_meta": {'alias': 'partner_chain_id', 'domain_of': ['ProteinProteinInteraction']} })
    interface_residues: Optional[list[str]] = Field(default=None, description="""Residues at the interaction interface""", json_schema_extra = { "linkml_meta": {'alias': 'interface_residues', 'domain_of': ['ProteinProteinInteraction']} })
    partner_interface_residues: Optional[list[str]] = Field(default=None, description="""Partner residues at the interaction interface""", json_schema_extra = { "linkml_meta": {'alias': 'partner_interface_residues',
         'domain_of': ['ProteinProteinInteraction']} })
    interface_area: Optional[float] = Field(default=None, description="""Buried surface area at interface (Ų)""", json_schema_extra = { "linkml_meta": {'alias': 'interface_area',
         'domain_of': ['ProteinProteinInteraction'],
         'unit': {'ucum_code': 'Angstrom2'}} })
    binding_energy: Optional[float] = Field(default=None, description="""Calculated binding energy (kcal/mol)""", json_schema_extra = { "linkml_meta": {'alias': 'binding_energy',
         'domain_of': ['ProteinProteinInteraction'],
         'unit': {'ucum_code': 'kcal/mol'}} })
    dissociation_constant: Optional[float] = Field(default=None, description="""Experimental Kd if available""", json_schema_extra = { "linkml_meta": {'alias': 'dissociation_constant', 'domain_of': ['ProteinProteinInteraction']} })
    complex_stability: Optional[ComplexStabilityEnum] = Field(default=None, description="""Stability assessment of the complex""", json_schema_extra = { "linkml_meta": {'alias': 'complex_stability', 'domain_of': ['ProteinProteinInteraction']} })
    biological_assembly: Optional[bool] = Field(default=None, description="""Whether this represents a biological assembly""", json_schema_extra = { "linkml_meta": {'alias': 'biological_assembly', 'domain_of': ['ProteinProteinInteraction']} })
    interaction_evidence: Optional[list[InteractionEvidenceEnum]] = Field(default=None, description="""Evidence for this interaction""", json_schema_extra = { "linkml_meta": {'alias': 'interaction_evidence', 'domain_of': ['ProteinProteinInteraction']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class MutationEffect(ProteinAnnotation):
    """
    Effects of mutations and variants on protein structure and function
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    mutation: str = Field(default=..., description="""Mutation in standard notation (e.g., 'A123V')""", json_schema_extra = { "linkml_meta": {'alias': 'mutation', 'domain_of': ['MutationEffect']} })
    mutation_type: Optional[MutationTypeEnum] = Field(default=None, description="""Type of mutation""", json_schema_extra = { "linkml_meta": {'alias': 'mutation_type', 'domain_of': ['MutationEffect']} })
    effect_on_stability: Optional[StabilityEffectEnum] = Field(default=None, description="""Effect on protein stability""", json_schema_extra = { "linkml_meta": {'alias': 'effect_on_stability', 'domain_of': ['MutationEffect']} })
    delta_delta_g: Optional[float] = Field(default=None, description="""Change in folding free energy (kcal/mol)""", json_schema_extra = { "linkml_meta": {'alias': 'delta_delta_g',
         'domain_of': ['MutationEffect'],
         'unit': {'ucum_code': 'kcal/mol'}} })
    effect_on_function: Optional[FunctionalEffectEnum] = Field(default=None, description="""Effect on protein function""", json_schema_extra = { "linkml_meta": {'alias': 'effect_on_function', 'domain_of': ['MutationEffect']} })
    functional_impact_description: Optional[str] = Field(default=None, description="""Description of functional impact""", json_schema_extra = { "linkml_meta": {'alias': 'functional_impact_description', 'domain_of': ['MutationEffect']} })
    disease_association: Optional[str] = Field(default=None, description="""Associated disease or phenotype""", json_schema_extra = { "linkml_meta": {'alias': 'disease_association', 'domain_of': ['MutationEffect']} })
    omim_id: Optional[str] = Field(default=None, description="""OMIM database identifier""", json_schema_extra = { "linkml_meta": {'alias': 'omim_id', 'domain_of': ['MutationEffect']} })
    clinical_significance: Optional[ClinicalSignificanceEnum] = Field(default=None, description="""Clinical significance""", json_schema_extra = { "linkml_meta": {'alias': 'clinical_significance', 'domain_of': ['MutationEffect']} })
    allele_frequency: Optional[float] = Field(default=None, description="""Population allele frequency (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'allele_frequency', 'domain_of': ['MutationEffect']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('mutation')
    def pattern_mutation(cls, v):
        pattern=re.compile(r"^[A-Z][0-9]+[A-Z]$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid mutation format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid mutation format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('omim_id')
    def pattern_omim_id(cls, v):
        pattern=re.compile(r"^[0-9]{6}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid omim_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid omim_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class ConformationalEnsemble(NamedThing):
    """
    Ensemble of conformational states for a protein
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    protein_id: str = Field(default=..., description="""UniProt accession""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    conformational_states: Optional[list[ConformationalState]] = Field(default=None, description="""Individual conformational states""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_states', 'domain_of': ['ConformationalEnsemble']} })
    clustering_method: Optional[str] = Field(default=None, description="""Method used for conformational clustering""", json_schema_extra = { "linkml_meta": {'alias': 'clustering_method', 'domain_of': ['ConformationalEnsemble']} })
    rmsd_threshold: Optional[float] = Field(default=None, description="""RMSD threshold for clustering (Angstroms)""", json_schema_extra = { "linkml_meta": {'alias': 'rmsd_threshold',
         'domain_of': ['ConformationalEnsemble'],
         'unit': {'ucum_code': 'Angstrom'}} })
    transition_pathways: Optional[str] = Field(default=None, description="""Description of transition pathways between states""", json_schema_extra = { "linkml_meta": {'alias': 'transition_pathways', 'domain_of': ['ConformationalEnsemble']} })
    energy_landscape: Optional[str] = Field(default=None, description="""Description of the energy landscape""", json_schema_extra = { "linkml_meta": {'alias': 'energy_landscape', 'domain_of': ['ConformationalEnsemble']} })
    principal_motions: Optional[list[str]] = Field(default=None, description="""Description of principal motions""", json_schema_extra = { "linkml_meta": {'alias': 'principal_motions', 'domain_of': ['ConformationalEnsemble']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class PostTranslationalModification(ProteinAnnotation):
    """
    Post-translational modifications observed or predicted
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    modification_type: PTMTypeEnum = Field(default=..., description="""Type of PTM""", json_schema_extra = { "linkml_meta": {'alias': 'modification_type', 'domain_of': ['PostTranslationalModification']} })
    modified_residue: str = Field(default=..., description="""Residue that is modified""", json_schema_extra = { "linkml_meta": {'alias': 'modified_residue', 'domain_of': ['PostTranslationalModification']} })
    modification_group: Optional[str] = Field(default=None, description="""Chemical group added (e.g., 'phosphate', 'methyl')""", json_schema_extra = { "linkml_meta": {'alias': 'modification_group', 'domain_of': ['PostTranslationalModification']} })
    mass_shift: Optional[float] = Field(default=None, description="""Mass change due to modification (Da)""", json_schema_extra = { "linkml_meta": {'alias': 'mass_shift',
         'domain_of': ['PostTranslationalModification'],
         'unit': {'ucum_code': 'Da'}} })
    functional_effect: Optional[str] = Field(default=None, description="""Known functional effect of this PTM""", json_schema_extra = { "linkml_meta": {'alias': 'functional_effect', 'domain_of': ['PostTranslationalModification']} })
    regulatory_role: Optional[str] = Field(default=None, description="""Role in regulation""", json_schema_extra = { "linkml_meta": {'alias': 'regulatory_role', 'domain_of': ['PostTranslationalModification']} })
    enzyme: Optional[str] = Field(default=None, description="""Enzyme responsible for modification""", json_schema_extra = { "linkml_meta": {'alias': 'enzyme', 'domain_of': ['PostTranslationalModification']} })
    removal_enzyme: Optional[str] = Field(default=None, description="""Enzyme that removes modification""", json_schema_extra = { "linkml_meta": {'alias': 'removal_enzyme', 'domain_of': ['PostTranslationalModification']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class EvolutionaryConservation(ProteinAnnotation):
    """
    Evolutionary conservation information
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    conservation_score: Optional[float] = Field(default=None, description="""Overall conservation score (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'conservation_score',
         'domain_of': ['FunctionalSite', 'EvolutionaryConservation']} })
    conserved_residues: Optional[list[str]] = Field(default=None, description="""Highly conserved residues""", json_schema_extra = { "linkml_meta": {'alias': 'conserved_residues', 'domain_of': ['EvolutionaryConservation']} })
    variable_residues: Optional[list[str]] = Field(default=None, description="""Highly variable residues""", json_schema_extra = { "linkml_meta": {'alias': 'variable_residues', 'domain_of': ['EvolutionaryConservation']} })
    conservation_method: Optional[str] = Field(default=None, description="""Method used for conservation analysis""", json_schema_extra = { "linkml_meta": {'alias': 'conservation_method', 'domain_of': ['EvolutionaryConservation']} })
    alignment_depth: Optional[int] = Field(default=None, description="""Number of sequences in alignment""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_depth', 'domain_of': ['EvolutionaryConservation']} })
    taxonomic_range: Optional[str] = Field(default=None, description="""Taxonomic range of conservation""", json_schema_extra = { "linkml_meta": {'alias': 'taxonomic_range', 'domain_of': ['EvolutionaryConservation']} })
    coevolved_residues: Optional[list[str]] = Field(default=None, description="""Pairs of coevolved residues""", json_schema_extra = { "linkml_meta": {'alias': 'coevolved_residues', 'domain_of': ['EvolutionaryConservation']} })
    protein_id: str = Field(default=..., description="""UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    pdb_entry: Optional[str] = Field(default=None, description="""PDB identifier""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entry', 'domain_of': ['ProteinAnnotation']} })
    chain_id: Optional[str] = Field(default=None, description="""Chain identifier in the PDB structure""", json_schema_extra = { "linkml_meta": {'alias': 'chain_id', 'domain_of': ['ProteinAnnotation']} })
    residue_range: Optional[str] = Field(default=None, description="""Range of residues (e.g., '1-100', '25,27,30-35')""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    confidence_score: Optional[float] = Field(default=None, description="""Confidence score for the annotation (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'confidence_score', 'domain_of': ['ProteinAnnotation']} })
    evidence_type: Optional[EvidenceTypeEnum] = Field(default=None, description="""Type of evidence supporting this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_type', 'domain_of': ['ProteinAnnotation']} })
    evidence_code: Optional[str] = Field(default=None, description="""Evidence and Conclusion Ontology (ECO) code""", json_schema_extra = { "linkml_meta": {'alias': 'evidence_code', 'domain_of': ['ProteinAnnotation']} })
    source_database: Optional[AnnotationSourceEnum] = Field(default=None, description="""Source database or resource that provided this annotation""", json_schema_extra = { "linkml_meta": {'alias': 'source_database', 'domain_of': ['ProteinAnnotation']} })
    annotation_method: Optional[str] = Field(default=None, description="""Computational or experimental method used""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_method', 'domain_of': ['ProteinAnnotation']} })
    publication_ids: Optional[list[str]] = Field(default=None, description="""IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.""", json_schema_extra = { "linkml_meta": {'alias': 'publication_ids', 'domain_of': ['ProteinAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('protein_id')
    def pattern_protein_id(cls, v):
        pattern=re.compile(r"^(uniprot:)?([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid protein_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid protein_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_entry')
    def pattern_pdb_entry(cls, v):
        pattern=re.compile(r"^[0-9][A-Za-z0-9]{3}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_entry format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('chain_id')
    def pattern_chain_id(cls, v):
        pattern=re.compile(r"^[A-Za-z0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chain_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chain_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('publication_ids')
    def pattern_publication_ids(cls, v):
        pattern=re.compile(r"^(PMID:[0-9]+|DOI:10\.[0-9]{4,}/[-._;()/:A-Za-z0-9]+)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid publication_ids format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid publication_ids format: {v}"
            raise ValueError(err_msg)
        return v


class AggregatedProteinView(NamedThing):
    """
    Aggregated view of all structural and functional data for a protein
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'deprecated': 'Superseded by Protein in the core schema, which carries the '
                       'same annotation collections, uses a CURIE for the UniProt '
                       'accession, and lives in Dataset.proteins where samples can '
                       'link to it. Retained so existing data keeps validating.',
         'deprecated_element_has_exact_replacement': 'lambda:Protein',
         'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    uniprot_id: str = Field(default=..., description="""UniProt accession""", json_schema_extra = { "linkml_meta": {'alias': 'uniprot_id',
         'domain_of': ['AggregatedProteinView', 'Protein', 'ProteinConstruct']} })
    protein_name: str = Field(default=..., description="""Protein name""", json_schema_extra = { "linkml_meta": {'alias': 'protein_name',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    organism: Optional[str] = Field(default=None, description="""Source organism""", json_schema_extra = { "linkml_meta": {'alias': 'organism',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein', 'NucleicAcid']} })
    organism_id: Optional[int] = Field(default=None, description="""NCBI taxonomy ID""", json_schema_extra = { "linkml_meta": {'alias': 'organism_id', 'domain_of': ['AggregatedProteinView']} })
    pdb_entries: Optional[list[str]] = Field(default=None, description="""All PDB entries for this protein""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entries',
         'domain_of': ['ConformationalState',
                       'AggregatedProteinView',
                       'Protein',
                       'NucleicAcid']} })
    functional_sites: Optional[list[FunctionalSite]] = Field(default=None, description="""All functional site annotations""", json_schema_extra = { "linkml_meta": {'alias': 'functional_sites',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    structural_features: Optional[list[StructuralFeature]] = Field(default=None, description="""All structural feature annotations""", json_schema_extra = { "linkml_meta": {'alias': 'structural_features',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    protein_interactions: Optional[list[ProteinProteinInteraction]] = Field(default=None, description="""All protein-protein interactions""", json_schema_extra = { "linkml_meta": {'alias': 'protein_interactions',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    ligand_interactions: Optional[list[LigandInteraction]] = Field(default=None, description="""All ligand interactions""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_interactions',
         'domain_of': ['FunctionalSite', 'AggregatedProteinView', 'Sample', 'Protein']} })
    mutations: Optional[list[MutationEffect]] = Field(default=None, description="""All mutation annotations""", json_schema_extra = { "linkml_meta": {'alias': 'mutations',
         'domain_of': ['AggregatedProteinView', 'Sample', 'ProteinConstruct']} })
    ptms: Optional[list[PostTranslationalModification]] = Field(default=None, description="""All post-translational modifications""", json_schema_extra = { "linkml_meta": {'alias': 'ptms', 'domain_of': ['AggregatedProteinView']} })
    biophysical_properties: Optional[list[BiophysicalProperty]] = Field(default=None, description="""All biophysical properties""", json_schema_extra = { "linkml_meta": {'alias': 'biophysical_properties',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    conformational_ensemble: Optional[ConformationalEnsemble] = Field(default=None, description="""Conformational ensemble data""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_ensemble',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    evolutionary_conservation: Optional[EvolutionaryConservation] = Field(default=None, description="""Conservation analysis""", json_schema_extra = { "linkml_meta": {'alias': 'evolutionary_conservation',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Database cross-references""", json_schema_extra = { "linkml_meta": {'alias': 'cross_references',
         'domain_of': ['AggregatedProteinView',
                       'Protein',
                       'NucleicAcid',
                       'SmallMolecule']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class MeasurementConditions(NamedThing):
    """
    Conditions under which biophysical measurements were made
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    buffer_composition: Optional[BufferComposition] = Field(default=None, description="""Composition of the buffer used""", json_schema_extra = { "linkml_meta": {'alias': 'buffer_composition',
         'domain_of': ['MeasurementConditions', 'Sample']} })
    ph: Optional[QuantityValue] = Field(default=None, description="""pH value of the solution during measurement (range: 0-14), typically expressed in pH units. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ph', 'domain_of': ['MeasurementConditions', 'BufferComposition']} })
    ionic_strength: Optional[QuantityValue] = Field(default=None, description="""Ionic strength, typically specified in molar (mol/L). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ionic_strength', 'domain_of': ['MeasurementConditions']} })
    temperature: Optional[QuantityValue] = Field(default=None, description="""Temperature during measurement, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature',
         'domain_of': ['MeasurementConditions',
                       'StorageConditions',
                       'ExperimentalConditions',
                       'MDSimulationParameters']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class AttributeGroup(ConfiguredBaseModel):
    """
    A grouping of related data attributes that form a logical unit
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True, 'from_schema': 'http://w3id.org/lambda/'})

    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class LigandInteraction(AttributeGroup):
    """
    Small molecule/ligand interactions with proteins
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    ligand_id: str = Field(default=..., description="""Ligand identifier (ChEMBL, ChEBI, PubChem)""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_id', 'domain_of': ['LigandInteraction']} })
    ligand_name: str = Field(default=..., description="""Common name of the ligand""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_name', 'domain_of': ['LigandInteraction']} })
    ligand_smiles: Optional[str] = Field(default=None, description="""SMILES representation of the ligand""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_smiles', 'domain_of': ['LigandInteraction']} })
    binding_affinity: Optional[float] = Field(default=None, description="""Binding affinity value""", json_schema_extra = { "linkml_meta": {'alias': 'binding_affinity', 'domain_of': ['LigandInteraction']} })
    binding_affinity_type: Optional[BindingAffinityTypeEnum] = Field(default=None, description="""Type of binding measurement (Kd, Ki, IC50)""", json_schema_extra = { "linkml_meta": {'alias': 'binding_affinity_type', 'domain_of': ['LigandInteraction']} })
    binding_affinity_unit: Optional[AffinityUnitEnum] = Field(default=None, description="""Unit of binding affinity""", json_schema_extra = { "linkml_meta": {'alias': 'binding_affinity_unit', 'domain_of': ['LigandInteraction']} })
    interaction_type: Optional[InteractionTypeEnum] = Field(default=None, description="""Type of interaction""", json_schema_extra = { "linkml_meta": {'alias': 'interaction_type',
         'domain_of': ['LigandInteraction', 'SampleComponentInteraction']} })
    binding_site_residues: Optional[list[str]] = Field(default=None, description="""Residues involved in ligand binding""", json_schema_extra = { "linkml_meta": {'alias': 'binding_site_residues', 'domain_of': ['LigandInteraction']} })
    is_cofactor: Optional[bool] = Field(default=None, description="""Whether the ligand is a cofactor""", json_schema_extra = { "linkml_meta": {'alias': 'is_cofactor', 'domain_of': ['LigandInteraction']} })
    is_drug_like: Optional[bool] = Field(default=None, description="""Whether the ligand has drug-like properties""", json_schema_extra = { "linkml_meta": {'alias': 'is_drug_like', 'domain_of': ['LigandInteraction']} })
    druggability_score: Optional[float] = Field(default=None, description="""Druggability score of the binding site (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'druggability_score', 'domain_of': ['LigandInteraction']} })
    interaction_distance: Optional[float] = Field(default=None, description="""Distance criteria for interaction (Angstroms)""", json_schema_extra = { "linkml_meta": {'alias': 'interaction_distance',
         'domain_of': ['LigandInteraction'],
         'unit': {'ucum_code': 'Angstrom'}} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class BiophysicalProperty(AttributeGroup):
    """
    Measured or calculated biophysical properties
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    property_type: BiophysicalPropertyEnum = Field(default=..., description="""Type of biophysical property""", json_schema_extra = { "linkml_meta": {'alias': 'property_type', 'domain_of': ['BiophysicalProperty']} })
    value: float = Field(default=..., description="""Numerical value of the property""", json_schema_extra = { "linkml_meta": {'alias': 'value',
         'domain_of': ['TextValue', 'DateTimeValue', 'BiophysicalProperty']} })
    unit: str = Field(default=..., description="""Unit of measurement""", json_schema_extra = { "linkml_meta": {'alias': 'unit', 'domain_of': ['QuantityValue', 'BiophysicalProperty']} })
    error: Optional[float] = Field(default=None, description="""Experimental error or uncertainty""", json_schema_extra = { "linkml_meta": {'alias': 'error', 'domain_of': ['BiophysicalProperty']} })
    measurement_conditions: Optional[list[MeasurementConditions]] = Field(default=None, description="""Conditions under which measurement was made. If multiple sets of conditions were used, this will represent that the same values were obtained under different conditions. If values differ under different conditions, separate BiophysicalProperty instances should be created.""", json_schema_extra = { "linkml_meta": {'alias': 'measurement_conditions', 'domain_of': ['BiophysicalProperty']} })
    experimental_method: Optional[BiophysicalMethodEnum] = Field(default=None, description="""Method used for measurement""", json_schema_extra = { "linkml_meta": {'alias': 'experimental_method',
         'domain_of': ['BiophysicalProperty', 'ExperimentRun']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ConformationalState(AttributeGroup):
    """
    Individual conformational state
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    state_id: str = Field(default=..., description="""Identifier for this state""", json_schema_extra = { "linkml_meta": {'alias': 'state_id', 'domain_of': ['ConformationalState']} })
    state_name: Optional[str] = Field(default=None, description="""Descriptive name (e.g., 'open', 'closed')""", json_schema_extra = { "linkml_meta": {'alias': 'state_name', 'domain_of': ['ConformationalState']} })
    pdb_entries: Optional[list[str]] = Field(default=None, description="""PDB entries representing this state""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entries',
         'domain_of': ['ConformationalState',
                       'AggregatedProteinView',
                       'Protein',
                       'NucleicAcid']} })
    population: Optional[float] = Field(default=None, description="""Relative population of this state (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'population', 'domain_of': ['ConformationalState']} })
    free_energy: Optional[float] = Field(default=None, description="""Relative free energy (kcal/mol)""", json_schema_extra = { "linkml_meta": {'alias': 'free_energy',
         'domain_of': ['ConformationalState'],
         'unit': {'ucum_code': 'kcal/mol'}} })
    rmsd_from_reference: Optional[float] = Field(default=None, description="""RMSD from reference structure""", json_schema_extra = { "linkml_meta": {'alias': 'rmsd_from_reference',
         'domain_of': ['ConformationalState'],
         'unit': {'ucum_code': 'Angstrom'}} })
    characteristic_features: Optional[list[str]] = Field(default=None, description="""Key features of this conformation""", json_schema_extra = { "linkml_meta": {'alias': 'characteristic_features', 'domain_of': ['ConformationalState']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class DatabaseCrossReference(AttributeGroup):
    """
    Cross-references to external databases
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/functional_annotation'})

    database_name: DatabaseNameEnum = Field(default=..., description="""Name of the external database""", json_schema_extra = { "linkml_meta": {'alias': 'database_name', 'domain_of': ['DatabaseCrossReference']} })
    database_id: str = Field(default=..., description="""Identifier in the external database""", json_schema_extra = { "linkml_meta": {'alias': 'database_id', 'domain_of': ['DatabaseCrossReference']} })
    database_url: Optional[str] = Field(default=None, description="""URL to the database entry""", json_schema_extra = { "linkml_meta": {'alias': 'database_url', 'domain_of': ['DatabaseCrossReference']} })
    last_updated: Optional[str] = Field(default=None, description="""Date of last update""", json_schema_extra = { "linkml_meta": {'alias': 'last_updated', 'domain_of': ['DatabaseCrossReference']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Dataset(NamedThing):
    """
    Root container holding flat entity collections and association tables. Follows relational database design patterns for structural biology data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_entry_collection',
                              'IHMCIF:_ihm_dataset_group'],
         'tree_root': True})

    keywords: Optional[list[str]] = Field(default=None, description="""Keywords or tags describing the dataset for search and categorization""", json_schema_extra = { "linkml_meta": {'alias': 'keywords', 'domain_of': ['Dataset', 'Study']} })
    deposition_date: Optional[str] = Field(default=None, description="""Date the dataset was first deposited with the archive it was loaded from (YYYY-MM-DD)""", json_schema_extra = { "linkml_meta": {'alias': 'deposition_date',
         'domain_of': ['Dataset'],
         'exact_mappings': ['mmCIF:_pdbx_database_status.recvd_initial_deposition_date',
                            'cdp:Dataset.deposition_date']} })
    release_date: Optional[str] = Field(default=None, description="""Date the archive first made the dataset public (YYYY-MM-DD)""", json_schema_extra = { "linkml_meta": {'alias': 'release_date',
         'domain_of': ['Dataset'],
         'exact_mappings': ['cdp:Dataset.release_date']} })
    last_revision_date: Optional[str] = Field(default=None, description="""Date of the archive's most recent revision of the dataset (YYYY-MM-DD)""", json_schema_extra = { "linkml_meta": {'alias': 'last_revision_date',
         'domain_of': ['Dataset'],
         'exact_mappings': ['cdp:Dataset.last_modified_date']} })
    revision: Optional[str] = Field(default=None, description="""The archive's version label for the dataset as loaded, so a reload can tell whether the source changed: '1.4' for a PDB entry at major revision 1, minor revision 4""", json_schema_extra = { "linkml_meta": {'alias': 'revision', 'domain_of': ['Dataset']} })
    studies: Optional[list[Study]] = Field(default=None, description="""All studies in this dataset""", json_schema_extra = { "linkml_meta": {'alias': 'studies', 'domain_of': ['Dataset']} })
    persons: Optional[list[Person]] = Field(default=None, description="""All people referenced anywhere in this dataset""", json_schema_extra = { "linkml_meta": {'alias': 'persons', 'domain_of': ['Dataset']} })
    organizations: Optional[list[Organization]] = Field(default=None, description="""All organizations referenced anywhere in this dataset""", json_schema_extra = { "linkml_meta": {'alias': 'organizations', 'domain_of': ['Dataset']} })
    publications: Optional[list[Publication]] = Field(default=None, description="""All publications describing studies in this dataset""", json_schema_extra = { "linkml_meta": {'alias': 'publications', 'domain_of': ['Dataset']} })
    instruments: Optional[list[Union[Instrument,CryoEMInstrument,XRayInstrument,SANSInstrument,NMRInstrument,SAXSInstrument,BeamlineInstrument]]] = Field(default=None, description="""All instruments used across studies""", json_schema_extra = { "linkml_meta": {'alias': 'instruments', 'domain_of': ['Dataset']} })
    proteins: Optional[list[Protein]] = Field(default=None, description="""All proteins referenced by samples in this dataset, one record per protein""", json_schema_extra = { "linkml_meta": {'alias': 'proteins', 'domain_of': ['Dataset']} })
    protein_constructs: Optional[list[ProteinConstruct]] = Field(default=None, description="""All protein constructs""", json_schema_extra = { "linkml_meta": {'alias': 'protein_constructs', 'domain_of': ['Dataset']} })
    nucleic_acids: Optional[list[NucleicAcid]] = Field(default=None, description="""All nucleic acids referenced by samples in this dataset, one record per strand""", json_schema_extra = { "linkml_meta": {'alias': 'nucleic_acids', 'domain_of': ['Dataset']} })
    small_molecules: Optional[list[SmallMolecule]] = Field(default=None, description="""All small molecules referenced by samples in this dataset, one record per compound""", json_schema_extra = { "linkml_meta": {'alias': 'small_molecules', 'domain_of': ['Dataset']} })
    samples: Optional[list[Sample]] = Field(default=None, description="""All samples across all studies""", json_schema_extra = { "linkml_meta": {'alias': 'samples', 'domain_of': ['Dataset']} })
    sample_components: Optional[list[SampleComponent]] = Field(default=None, description="""What each sample contains, one row per constituent: the inventory behind sample_type""", json_schema_extra = { "linkml_meta": {'alias': 'sample_components', 'domain_of': ['Dataset']} })
    sample_preparations: Optional[list[SamplePreparation]] = Field(default=None, description="""All sample preparations""", json_schema_extra = { "linkml_meta": {'alias': 'sample_preparations', 'domain_of': ['Dataset']} })
    experiment_runs: Optional[list[ExperimentRun]] = Field(default=None, description="""All experiment runs (data collection sessions)""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_runs', 'domain_of': ['Dataset']} })
    tilt_series: Optional[list[TiltSeries]] = Field(default=None, description="""All tilt series, each acquired during one experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series', 'domain_of': ['Dataset']} })
    tilt_series_alignments: Optional[list[TiltSeriesAlignment]] = Field(default=None, description="""All tilt-series alignments""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_alignments', 'domain_of': ['Dataset']} })
    tilt_series_alignment_parameters: Optional[list[TiltSeriesAlignmentParameters]] = Field(default=None, description="""Per-tilt parameters of tilt-series alignments, one row per image of the aligned stack""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_alignment_parameters', 'domain_of': ['Dataset']} })
    workflow_runs: Optional[list[WorkflowRun]] = Field(default=None, description="""All workflow runs (computational processing)""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_runs', 'domain_of': ['Dataset']} })
    data_files: Optional[list[DataFile]] = Field(default=None, description="""All data files""", json_schema_extra = { "linkml_meta": {'alias': 'data_files', 'domain_of': ['Dataset']} })
    images: Optional[list[Union[Image,Image2D,Image3D,FTIRImage,Tomogram,Movie,Micrograph,FluorescenceImage,OpticalImage,XRFImage]]] = Field(default=None, description="""All images""", json_schema_extra = { "linkml_meta": {'alias': 'images', 'domain_of': ['Dataset']} })
    spatial_annotations: Optional[list[SpatialAnnotation]] = Field(default=None, description="""All spatial annotations: what was located in a tomogram, how, and by whom""", json_schema_extra = { "linkml_meta": {'alias': 'spatial_annotations', 'domain_of': ['Dataset']} })
    annotation_shapes: Optional[list[AnnotationShape]] = Field(default=None, description="""The geometric representations of the spatial annotations (points, masks, meshes)""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_shapes', 'domain_of': ['Dataset']} })
    study_sample_associations: Optional[list[StudySampleAssociation]] = Field(default=None, description="""Links between studies and samples (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'study_sample_associations', 'domain_of': ['Dataset']} })
    study_experiment_associations: Optional[list[StudyExperimentAssociation]] = Field(default=None, description="""Links between studies and experiments (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'study_experiment_associations', 'domain_of': ['Dataset']} })
    study_workflow_associations: Optional[list[StudyWorkflowAssociation]] = Field(default=None, description="""Links between studies and workflows (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'study_workflow_associations', 'domain_of': ['Dataset']} })
    experiment_sample_associations: Optional[list[ExperimentSampleAssociation]] = Field(default=None, description="""Links between experiments and samples (M:N with role)""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_sample_associations', 'domain_of': ['Dataset']} })
    experiment_instrument_associations: Optional[list[ExperimentInstrumentAssociation]] = Field(default=None, description="""Links between experiments and instruments (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_instrument_associations', 'domain_of': ['Dataset']} })
    sample_protein_associations: Optional[list[SampleProteinAssociation]] = Field(default=None, description="""Links between samples and the proteins they contain (M:N with role, copy number, construct)""", json_schema_extra = { "linkml_meta": {'alias': 'sample_protein_associations', 'domain_of': ['Dataset']} })
    sample_nucleic_acid_associations: Optional[list[SampleNucleicAcidAssociation]] = Field(default=None, description="""Links between samples and the nucleic acids they contain (M:N with role, copy number, structural form, source)""", json_schema_extra = { "linkml_meta": {'alias': 'sample_nucleic_acid_associations', 'domain_of': ['Dataset']} })
    sample_component_interactions: Optional[list[SampleComponentInteraction]] = Field(default=None, description="""Relationships between the components of a sample: which binds, inhibits, pairs with or sits in which""", json_schema_extra = { "linkml_meta": {'alias': 'sample_component_interactions', 'domain_of': ['Dataset']} })
    workflow_experiment_associations: Optional[list[WorkflowExperimentAssociation]] = Field(default=None, description="""Links between workflows and source experiments (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_experiment_associations', 'domain_of': ['Dataset']} })
    workflow_input_associations: Optional[list[WorkflowInputAssociation]] = Field(default=None, description="""Links between workflows and input files""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_input_associations', 'domain_of': ['Dataset']} })
    workflow_output_associations: Optional[list[WorkflowOutputAssociation]] = Field(default=None, description="""Links between workflows and output files""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_output_associations', 'domain_of': ['Dataset']} })
    study_person_associations: Optional[list[StudyPersonAssociation]] = Field(default=None, description="""Links between studies and people (M:N with role) - where authorship lives""", json_schema_extra = { "linkml_meta": {'alias': 'study_person_associations', 'domain_of': ['Dataset']} })
    experiment_person_associations: Optional[list[ExperimentPersonAssociation]] = Field(default=None, description="""Links between experiment runs and people (M:N with role)""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_person_associations', 'domain_of': ['Dataset']} })
    workflow_person_associations: Optional[list[WorkflowPersonAssociation]] = Field(default=None, description="""Links between workflow runs and people (M:N with role)""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_person_associations', 'domain_of': ['Dataset']} })
    spatial_annotation_person_associations: Optional[list[SpatialAnnotationPersonAssociation]] = Field(default=None, description="""Links between spatial annotations and people (M:N with role)""", json_schema_extra = { "linkml_meta": {'alias': 'spatial_annotation_person_associations', 'domain_of': ['Dataset']} })
    annotation_shape_file_associations: Optional[list[AnnotationShapeFileAssociation]] = Field(default=None, description="""Links between annotation shapes and the files that hold their geometry (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_shape_file_associations', 'domain_of': ['Dataset']} })
    annotation_file_reconstruction_associations: Optional[list[AnnotationFileReconstructionAssociation]] = Field(default=None, description="""Links between annotation files and the tomograms or alignments whose coordinates they use (M:N)""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_file_reconstruction_associations',
         'domain_of': ['Dataset']} })
    study_organization_associations: Optional[list[StudyOrganizationAssociation]] = Field(default=None, description="""Links between studies and organizations (M:N with role, award number)""", json_schema_extra = { "linkml_meta": {'alias': 'study_organization_associations', 'domain_of': ['Dataset']} })
    study_publication_associations: Optional[list[StudyPublicationAssociation]] = Field(default=None, description="""Links between studies and the publications that describe them (M:N, marking the primary citation)""", json_schema_extra = { "linkml_meta": {'alias': 'study_publication_associations', 'domain_of': ['Dataset']} })
    person_organization_associations: Optional[list[PersonOrganizationAssociation]] = Field(default=None, description="""Links between people and organizations (M:N with role and dates)""", json_schema_extra = { "linkml_meta": {'alias': 'person_organization_associations', 'domain_of': ['Dataset']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Study(NamedThing):
    """
    A logical grouping of related experiments investigating a research question. In the relational model, Study is lightweight - all relationships are via association tables.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_entry_collection',
                              'IHMCIF:_ihm_entry_collection_mapping']})

    proposal_id: Optional[str] = Field(default=None, description="""Facility proposal or project identifier associated with this study (e.g., a DOE or facility allocation ID)""", json_schema_extra = { "linkml_meta": {'alias': 'proposal_id', 'domain_of': ['Study']} })
    keywords: Optional[list[str]] = Field(default=None, description="""Keywords or tags describing the study for search and categorization""", json_schema_extra = { "linkml_meta": {'alias': 'keywords', 'domain_of': ['Dataset', 'Study']} })
    database_cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Records for this study in other archives: the PDB entry and its DOI, the EMDB map, the BMRB chemical shifts, a SASBDB entry, an entry this one supersedes""", json_schema_extra = { "linkml_meta": {'alias': 'database_cross_references', 'domain_of': ['Study', 'Sample']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Publication(NamedThing):
    """
    A journal article, book chapter or preprint describing a study. Identified by DOI (doi:10.1038/s41422-022-00680-4) where one exists, else by PubMed id (pmid:35726088), else by an id local to the source. The inherited title is the article title.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'exact_mappings': ['schema:ScholarlyArticle'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['mmCIF:_citation']})

    doi: Optional[str] = Field(default=None, description="""DOI as a CURIE (doi:10.1038/s41422-022-00680-4)""", json_schema_extra = { "linkml_meta": {'alias': 'doi',
         'domain_of': ['Publication'],
         'exact_mappings': ['mmCIF:_citation.pdbx_database_id_DOI']} })
    pubmed_id: Optional[str] = Field(default=None, description="""PubMed id as a CURIE (pmid:35726088)""", json_schema_extra = { "linkml_meta": {'alias': 'pubmed_id',
         'domain_of': ['Publication'],
         'exact_mappings': ['mmCIF:_citation.pdbx_database_id_PubMed']} })
    authors: Optional[list[str]] = Field(default=None, description="""Author names in publication order, as the source writes them ('Liu, H.')""", json_schema_extra = { "linkml_meta": {'alias': 'authors', 'domain_of': ['Publication']} })
    journal: Optional[str] = Field(default=None, description="""Full journal name""", json_schema_extra = { "linkml_meta": {'alias': 'journal',
         'domain_of': ['Publication'],
         'exact_mappings': ['mmCIF:_citation.journal_full']} })
    journal_abbreviation: Optional[str] = Field(default=None, description="""Journal abbreviation as the source gives it ('Cell Res.')""", json_schema_extra = { "linkml_meta": {'alias': 'journal_abbreviation',
         'domain_of': ['Publication'],
         'exact_mappings': ['mmCIF:_citation.journal_abbrev']} })
    journal_issn: Optional[str] = Field(default=None, description="""Journal ISSN""", json_schema_extra = { "linkml_meta": {'alias': 'journal_issn', 'domain_of': ['Publication']} })
    journal_country: Optional[str] = Field(default=None, description="""Country of the journal's publisher, as the source records it""", json_schema_extra = { "linkml_meta": {'alias': 'journal_country',
         'comments': ['This is where the journal is published, not where the authors '
                      'work'],
         'domain_of': ['Publication']} })
    volume: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'volume', 'domain_of': ['Publication']} })
    issue: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'issue', 'domain_of': ['Publication']} })
    page_first: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'page_first', 'domain_of': ['Publication']} })
    page_last: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'page_last', 'domain_of': ['Publication']} })
    year: Optional[int] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'year', 'domain_of': ['Publication']} })
    language: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'language', 'domain_of': ['Publication']} })
    book_title: Optional[str] = Field(default=None, description="""For a chapter, the title of the book""", json_schema_extra = { "linkml_meta": {'alias': 'book_title', 'domain_of': ['Publication']} })
    book_publisher: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'book_publisher', 'domain_of': ['Publication']} })
    book_publisher_city: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'book_publisher_city', 'domain_of': ['Publication']} })
    book_isbn: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'book_isbn', 'domain_of': ['Publication']} })
    unpublished: Optional[bool] = Field(default=None, description="""True when the source records the publication as not yet published ('To be published')""", json_schema_extra = { "linkml_meta": {'alias': 'unpublished', 'domain_of': ['Publication']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class StudyPublicationAssociation(ConfiguredBaseModel):
    """
    Links a study to a publication that describes it
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    publication_id: str = Field(default=..., json_schema_extra = { "linkml_meta": {'alias': 'publication_id', 'domain_of': ['StudyPublicationAssociation']} })
    is_primary: Optional[bool] = Field(default=None, description="""Whether this is the study's primary citation""", json_schema_extra = { "linkml_meta": {'alias': 'is_primary', 'domain_of': ['StudyPublicationAssociation']} })


class Person(NamedThing):
    """
    A person involved in producing, processing or publishing data - a principal investigator, beamline operator, data analyst or curator. In the relational model, Person is lightweight: which study, experiment or workflow a person is attached to, and in what capacity, is carried by the person association tables in Dataset, so one person record serves every role they hold across a dataset.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['No slot is required beyond the inherited id. An ORCID alone is '
                      'a complete identification of a person, and a source that '
                      'publishes only a name is equally common - so neither can be '
                      'insisted upon. Where a name is genuinely unavailable, record '
                      'that fact rather than substituting the identifier for it.'],
         'exact_mappings': ['prov:Agent'],
         'from_schema': 'http://w3id.org/lambda/'})

    orcid: Optional[str] = Field(default=None, description="""ORCID identifier for the person""", json_schema_extra = { "linkml_meta": {'alias': 'orcid',
         'comments': ['Persistent identifier for the individual; the preferred way to '
                      'identify a person',
                      'Example: https://orcid.org/0000-0002-1885-1511'],
         'domain_of': ['Person']} })
    full_name: Optional[str] = Field(default=None, description="""Full formal name of the person, as they write it in publications""", json_schema_extra = { "linkml_meta": {'alias': 'full_name',
         'close_mappings': ['lambda:title'],
         'comments': ['Overlaps the inherited `title`, deliberately but not '
                      'redundantly. `title` is the display label every NamedThing '
                      'carries and is what a listing shows ("Clyde Smith"); '
                      '`full_name` is the formal name a citation needs ("Clyde A. '
                      'Smith"). They are equal often enough that a consumer reading '
                      'only one is usually fine, so record `title` whenever '
                      '`full_name` is known - a Person with a formal name and no '
                      'display label is awkward for every UI that treats NamedThing '
                      'uniformly.',
                      'Where the two would be identical, carrying only `title` is '
                      'correct and `full_name` adds nothing.'],
         'domain_of': ['Person']} })
    given_name: Optional[str] = Field(default=None, description="""Given (personal) name, where the name has been parsed into parts""", json_schema_extra = { "linkml_meta": {'alias': 'given_name', 'domain_of': ['Person']} })
    family_name: Optional[str] = Field(default=None, description="""Family name, where the name has been parsed into parts""", json_schema_extra = { "linkml_meta": {'alias': 'family_name', 'domain_of': ['Person']} })
    email: Optional[str] = Field(default=None, description="""Contact email address""", json_schema_extra = { "linkml_meta": {'alias': 'email', 'domain_of': ['Person']} })
    affiliation: Optional[str] = Field(default=None, description="""Institution the person is affiliated with""", json_schema_extra = { "linkml_meta": {'alias': 'affiliation', 'domain_of': ['Person']} })
    affiliation_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the affiliated institution""", json_schema_extra = { "linkml_meta": {'alias': 'affiliation_ror',
         'comments': ['Free-text convenience, retained for sources that publish only '
                      'an affiliation string. Where the institution can be resolved, '
                      'prefer an Organization record linked by '
                      'PersonOrganizationAssociation, which can carry more than one '
                      'affiliation and date them.'],
         'domain_of': ['Person']} })
    person_local_id: Optional[str] = Field(default=None, description="""Facility-local user or badge identifier, where one exists""", json_schema_extra = { "linkml_meta": {'alias': 'person_local_id', 'domain_of': ['Person']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('orcid')
    def pattern_orcid(cls, v):
        pattern=re.compile(r"^https://orcid\.org/\d{4}-\d{4}-\d{4}-\d{3}[0-9X]$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid orcid format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid orcid format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('affiliation_ror')
    def pattern_affiliation_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid affiliation_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid affiliation_ror format: {v}"
            raise ValueError(err_msg)
        return v


class Organization(NamedThing):
    """
    An institution, facility, laboratory or funding body - a national laboratory, a university, a light source, an agency that funded the work.
    This is the structured home for organizational identity that the schema otherwise carries as unvalidated free text in three places: the annotations on FacilityEnum permissible values (`parent_organization`, `parent_ror`, `location`, `country`, `doe_office`, `website`, `wikidata_id`), Instrument's `facility_name` / `facility_ror` pair, and Person's `affiliation` / `affiliation_ror` pair. FacilityEnum remains the controlled vocabulary that says *which* facility something is; Organization is the record that says what that facility is, where, and who runs it - and lets a parent institution be stated once rather than restated by every entity that refers to it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['As with Person, nothing beyond the inherited id is required: a '
                      'ROR alone identifies an organization completely, and a source '
                      'that gives only a name is common.'],
         'exact_mappings': ['prov:Organization'],
         'from_schema': 'http://w3id.org/lambda/'})

    ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the organization""", json_schema_extra = { "linkml_meta": {'alias': 'ror',
         'comments': ['The preferred way to identify an organization',
                      'Every FacilityEnum permissible value already carries its ROR as '
                      "the term's meaning",
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)'],
         'domain_of': ['Organization']} })
    acronym: Optional[str] = Field(default=None, description="""Short name or acronym, e.g. 'LBNL', 'SSRL', 'PNNL'""", json_schema_extra = { "linkml_meta": {'alias': 'acronym', 'domain_of': ['Organization']} })
    organization_type: Optional[OrganizationTypeEnum] = Field(default=None, description="""What kind of organization this is""", json_schema_extra = { "linkml_meta": {'alias': 'organization_type', 'domain_of': ['Organization']} })
    facility_code: Optional[FacilityEnum] = Field(default=None, description="""The FacilityEnum term this organization corresponds to, where it is one of the facilities the schema already names. Ties the record to the search vocabulary.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_code', 'domain_of': ['Organization']} })
    facility_type: Optional[FacilityTypeEnum] = Field(default=None, description="""For a research facility, the kind of facility it is""", json_schema_extra = { "linkml_meta": {'alias': 'facility_type', 'domain_of': ['Organization']} })
    parent_organization_id: Optional[str] = Field(default=None, description="""The organization this one belongs to - a light source's national laboratory, a department's university. Self-referential, as Sample.parent_sample_id is.""", json_schema_extra = { "linkml_meta": {'alias': 'parent_organization_id', 'domain_of': ['Organization']} })
    location: Optional[str] = Field(default=None, description="""Free-text location, e.g. 'Berkeley, California, USA'""", json_schema_extra = { "linkml_meta": {'alias': 'location', 'domain_of': ['Organization']} })
    country: Optional[str] = Field(default=None, description="""Country the organization is located in""", json_schema_extra = { "linkml_meta": {'alias': 'country', 'domain_of': ['Organization']} })
    website: Optional[str] = Field(default=None, description="""Organization or facility website""", json_schema_extra = { "linkml_meta": {'alias': 'website', 'domain_of': ['Organization', 'BeamlineInstrument']} })
    wikidata_id: Optional[str] = Field(default=None, description="""Wikidata entity identifier, where one exists""", json_schema_extra = { "linkml_meta": {'alias': 'wikidata_id', 'domain_of': ['Organization']} })
    is_doe_facility: Optional[bool] = Field(default=None, description="""Whether this is a US Department of Energy facility""", json_schema_extra = { "linkml_meta": {'alias': 'is_doe_facility', 'domain_of': ['Organization']} })
    doe_office: Optional[str] = Field(default=None, description="""Sponsoring DOE office, e.g. 'Office of Science'""", json_schema_extra = { "linkml_meta": {'alias': 'doe_office', 'domain_of': ['Organization']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('ror')
    def pattern_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid ror format: {v}"
            raise ValueError(err_msg)
        return v


class Sample(NamedThing):
    """
    A physical biological sample used in structural biology experiments. Records what is true of this preparation - buffer, concentration, storage, purity, the construct and tags used. The identity of the protein(s) it contains belongs on Protein, linked through SampleProteinAssociation, so a protein studied in ten preparations is described once. The nucleic acid(s) it contains belong on NucleicAcid in the same way, linked through SampleNucleicAcidAssociation; a protein-DNA complex is one sample with one row in each. Everything else it contains - ligands, ions, lipids, detergents, virus particles, organelles - and the full inventory of what is in it, one row per constituent with its role, lives in SampleComponent; what acts on what within the sample lives in SampleComponentInteraction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['protein_name, organism and the functional annotation '
                      'collections remain here for data that arrives without a '
                      'resolvable protein identity, and for search convenience. When a '
                      'Protein record exists, it is the canonical source and these '
                      'slots should agree with it.'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_struct_assembly',
                              'IHMCIF:_ihm_struct_assembly_details',
                              'IHMCIF:_ihm_entity_poly_segment']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    sample_code: str = Field(default=..., description="""Human-friendly laboratory identifier or facility code for the sample (e.g., 'ALS-12.3.1-SAMPLE-001', 'LAB-PROT-2024-01'). Used for local reference and tracking within laboratory workflows.""", json_schema_extra = { "linkml_meta": {'alias': 'sample_code', 'domain_of': ['Sample']} })
    sample_type: SampleTypeEnum = Field(default=..., description="""Coarse kind of sample, a one-word summary. The detail is in SampleComponent.""", json_schema_extra = { "linkml_meta": {'alias': 'sample_type',
         'close_mappings': ['cdp:Dataset.sample_type'],
         'domain_of': ['Sample']} })
    molecular_composition: Optional[MolecularComposition] = Field(default=None, description="""Free-text description of molecular composition including sequences, modifications, ligands. The structured form is the SampleComponent rows for the sample.""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_composition', 'domain_of': ['Sample']} })
    molecular_weight: Optional[QuantityValue] = Field(default=None, description="""Molecular weight, typically specified in kilodaltons (kDa). Data providers may specify alternative units (e.g., Daltons, g/mol) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_weight',
         'domain_of': ['Sample'],
         'exact_mappings': ['mmCIF:_entity.formula_weight']} })
    concentration: Optional[QuantityValue] = Field(default=None, description="""Sample concentration, typically specified in mg/mL or µM. Data providers may specify alternative units (e.g., molar, g/L) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'concentration', 'domain_of': ['Sample', 'SampleComponent']} })
    buffer_composition: Optional[BufferComposition] = Field(default=None, description="""Buffer composition including pH, salts, additives""", json_schema_extra = { "linkml_meta": {'alias': 'buffer_composition',
         'domain_of': ['MeasurementConditions', 'Sample']} })
    preparation_method: Optional[str] = Field(default=None, description="""Method used to prepare the sample""", json_schema_extra = { "linkml_meta": {'alias': 'preparation_method', 'domain_of': ['Sample']} })
    storage_conditions: Optional[StorageConditions] = Field(default=None, description="""Storage conditions for the sample""", json_schema_extra = { "linkml_meta": {'alias': 'storage_conditions', 'domain_of': ['Sample']} })
    organism: Optional[str] = Field(default=None, description="""Source organism for the sample (e.g., NCBITaxon:3702 for Arabidopsis thaliana)""", json_schema_extra = { "linkml_meta": {'alias': 'organism',
         'close_mappings': ['cdp:Dataset.organism_taxid'],
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein', 'NucleicAcid']} })
    anatomy: Optional[str] = Field(default=None, description="""Anatomical part or tissue (e.g., UBERON:0008945 for leaf)""", json_schema_extra = { "linkml_meta": {'alias': 'anatomy',
         'close_mappings': ['cdp:Dataset.tissue_id'],
         'domain_of': ['Sample']} })
    cell_type: Optional[str] = Field(default=None, description="""Cell type if applicable (e.g., CL:0000057 for fibroblast)""", json_schema_extra = { "linkml_meta": {'alias': 'cell_type',
         'close_mappings': ['cdp:Dataset.cell_type_id'],
         'domain_of': ['Sample']} })
    strain_or_cell_line: Optional[str] = Field(default=None, description="""Strain or cell line the sample itself was taken from, for a cellular or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term). Use a Cellosaurus CURIE for a cell line where one exists.""", json_schema_extra = { "linkml_meta": {'alias': 'strain_or_cell_line',
         'close_mappings': ['cdp:Dataset.cell_strain_id'],
         'comments': ['This is the imaged material. The host used to express a '
                      'recombinant protein is '
                      'SamplePreparation.host_strain_or_cell_line.'],
         'domain_of': ['Sample']} })
    cellular_component: Optional[str] = Field(default=None, description="""The part of the cell this sample consists of or was prepared to target, as a GO cellular component term. Examples: GO:0005739 (mitochondrion) for a preparation of purified mitochondria, or GO:0005634 (nucleus) for cells milled so the lamellae pass through the nucleus.""", json_schema_extra = { "linkml_meta": {'alias': 'cellular_component',
         'comments': ['A property of the whole sample, set when it is prepared. It '
                      'does not identify anything picked, segmented or otherwise '
                      'located in an image: a picked ribosome or a segmented membrane '
                      'is a finding about one image, not a description of the sample, '
                      'and belongs in a SpatialAnnotation.',
                      'Leave it unset for a purified protein or complex, and for whole '
                      'cells or tissue imaged without targeting a particular '
                      'compartment; sample_type: cell or tissue already says what the '
                      'sample is.',
                      'Corresponds to cell_component on a Biohub CryoET Data Portal '
                      'dataset.'],
         'domain_of': ['Sample'],
         'exact_mappings': ['cdp:Dataset.cell_component_id']} })
    development_stage: Optional[str] = Field(default=None, description="""Developmental stage of the organism the sample was taken from (e.g., an HsapDv or UBERON stage term).""", json_schema_extra = { "linkml_meta": {'alias': 'development_stage',
         'domain_of': ['Sample'],
         'exact_mappings': ['cdp:Dataset.development_stage_ontology_id']} })
    condition: Optional[str] = Field(default=None, description="""State of health of the organism or cells the sample was taken from: a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease), or PATO:0000461 where the source says it was normal.""", json_schema_extra = { "linkml_meta": {'alias': 'condition',
         'comments': ['A value here does not by itself mean a disease. Leave it unset '
                      'when the source says nothing: unset means not stated, and '
                      'PATO:0000461 means stated to be normal.',
                      "For a cell line taken from a tumour, this is the tumour's "
                      'disease. Treatments, buffers and temperatures are not '
                      'conditions in this sense: they belong in the sample '
                      'preparation, buffer_composition and storage_conditions.'],
         'domain_of': ['Sample'],
         'exact_mappings': ['cdp:Dataset.disease_ontology_id']} })
    parent_sample_id: Optional[str] = Field(default=None, description="""Reference to parent sample for derivation tracking""", json_schema_extra = { "linkml_meta": {'alias': 'parent_sample_id', 'domain_of': ['Sample']} })
    purity_percentage: Optional[QuantityValue] = Field(default=None, description="""Sample purity, typically specified as a percentage (range: 0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'purity_percentage', 'domain_of': ['Sample']} })
    quality_metrics: Optional[str] = Field(default=None, description="""Quality control metrics for the sample""", json_schema_extra = { "linkml_meta": {'alias': 'quality_metrics', 'domain_of': ['Sample', 'ExperimentRun']} })
    functional_sites: Optional[list[FunctionalSite]] = Field(default=None, description="""Functional site annotations for proteins in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'functional_sites',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    structural_features: Optional[list[StructuralFeature]] = Field(default=None, description="""Structural feature annotations""", json_schema_extra = { "linkml_meta": {'alias': 'structural_features',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    protein_interactions: Optional[list[ProteinProteinInteraction]] = Field(default=None, description="""Protein-protein interaction annotations""", json_schema_extra = { "linkml_meta": {'alias': 'protein_interactions',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    ligand_interactions: Optional[list[LigandInteraction]] = Field(default=None, description="""Small molecule interaction annotations""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_interactions',
         'domain_of': ['FunctionalSite', 'AggregatedProteinView', 'Sample', 'Protein']} })
    mutation_effects: Optional[list[MutationEffect]] = Field(default=None, description="""Effects of mutations present in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'mutation_effects', 'domain_of': ['Sample', 'Protein']} })
    ptm_annotations: Optional[list[PostTranslationalModification]] = Field(default=None, description="""Post-translational modification annotations""", json_schema_extra = { "linkml_meta": {'alias': 'ptm_annotations', 'domain_of': ['Sample', 'Protein']} })
    biophysical_properties: Optional[list[BiophysicalProperty]] = Field(default=None, description="""Measured or predicted biophysical properties""", json_schema_extra = { "linkml_meta": {'alias': 'biophysical_properties',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    evolutionary_conservation: Optional[EvolutionaryConservation] = Field(default=None, description="""Evolutionary conservation data""", json_schema_extra = { "linkml_meta": {'alias': 'evolutionary_conservation',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    conformational_ensemble: Optional[ConformationalEnsemble] = Field(default=None, description="""Conformational states and dynamics""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_ensemble',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    database_cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Cross-references to external databases""", json_schema_extra = { "linkml_meta": {'alias': 'database_cross_references', 'domain_of': ['Study', 'Sample']} })
    protein_name: Optional[str] = Field(default=None, description="""Name of the protein as the facility or depositor recorded it. A display and search field; the canonical name, sequence and identifiers live on the linked Protein.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_name',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein'],
         'exact_mappings': ['nsls2:Protein_Name']} })
    construct: Optional[str] = Field(default=None, description="""Construct description (e.g., domain boundaries, truncations)""", json_schema_extra = { "linkml_meta": {'alias': 'construct',
         'domain_of': ['Sample'],
         'exact_mappings': ['nsls2:Construct']} })
    tag: Optional[str] = Field(default=None, description="""Affinity tag (e.g., His6, GST, MBP)""", json_schema_extra = { "linkml_meta": {'alias': 'tag', 'domain_of': ['Sample'], 'exact_mappings': ['nsls2:Tag']} })
    mutations: Optional[str] = Field(default=None, description="""Mutations present in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'mutations',
         'domain_of': ['AggregatedProteinView', 'Sample', 'ProteinConstruct'],
         'exact_mappings': ['nsls2:Mutations']} })
    expression_system: Optional[str] = Field(default=None, description="""Expression system used""", json_schema_extra = { "linkml_meta": {'alias': 'expression_system',
         'domain_of': ['Sample', 'SamplePreparation'],
         'exact_mappings': ['nsls2:Expression_System']} })
    ligand: Optional[str] = Field(default=None, description="""Ligand or small molecule bound to sample, as the facility recorded it. A display and search field; the structured form is a SampleComponent of type small_molecule pointing at a SmallMolecule record, with a SampleComponentInteraction saying what it binds.""", json_schema_extra = { "linkml_meta": {'alias': 'ligand', 'domain_of': ['Sample'], 'exact_mappings': ['nsls2:Ligand']} })
    oligomeric_state: Optional[str] = Field(default=None, description="""Oligomeric state of the sample (e.g., monomer, dimer, tetramer, hexamer)""", json_schema_extra = { "linkml_meta": {'alias': 'oligomeric_state', 'domain_of': ['Sample']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Protein(NamedThing):
    """
    A protein as a biological entity: its sequence, source organism, gene, and the functional and structural annotations that hold for it regardless of any one preparation. One Protein record is shared by every Sample that contains it, through SampleProteinAssociation. Facts about a particular preparation - buffer, concentration, tags left on, the residue range actually present, the mass actually measured - stay on Sample and on the association.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Use the UniProt accession as a Bioregistry CURIE for the id '
                      'wherever one exists (uniprot:P69905). Reserve lambda-prefixed '
                      'ids for proteins with no UniProt entry, such as designed '
                      'proteins or uncharacterized metagenomic sequences.',
                      'Supersedes AggregatedProteinView from the functional_annotation '
                      'extension, which carried the same annotation collections but '
                      'lived outside the Dataset tables.'],
         'from_schema': 'http://w3id.org/lambda/',
         'id_prefixes': ['uniprot', 'lambda'],
         'related_mappings': ['mmCIF:_entity', 'mmCIF:_struct_ref']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    uniprot_id: Optional[str] = Field(default=None, description="""UniProt accession as a Bioregistry CURIE (e.g., uniprot:P69905). An isoform suffix is allowed (uniprot:P69905-2). Normally identical to id.""", json_schema_extra = { "linkml_meta": {'alias': 'uniprot_id',
         'domain_of': ['AggregatedProteinView', 'Protein', 'ProteinConstruct'],
         'exact_mappings': ['mmCIF:_struct_ref.pdbx_db_accession'],
         'recommended': True} })
    protein_name: Optional[str] = Field(default=None, description="""Recommended protein name, as UniProt or the depositor gives it. Not required, so that a record seeded from an accession alone can be enriched from UniProt later.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_name',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein'],
         'recommended': True,
         'related_mappings': ['mmCIF:_entity.pdbx_description']} })
    gene_name: Optional[str] = Field(default=None, description="""Primary gene symbol (e.g., HBA1)""", json_schema_extra = { "linkml_meta": {'alias': 'gene_name',
         'domain_of': ['Protein', 'ProteinConstruct', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_gene']} })
    organism: Optional[str] = Field(default=None, description="""Source organism as an NCBI Taxonomy CURIE (e.g., NCBITaxon:9606)""", json_schema_extra = { "linkml_meta": {'alias': 'organism',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_ncbi_taxonomy_id']} })
    organism_name: Optional[str] = Field(default=None, description="""Scientific name of the source organism. For display, and for sources that give a name but no taxonomy identifier.""", json_schema_extra = { "linkml_meta": {'alias': 'organism_name',
         'domain_of': ['Protein', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_scientific_name']} })
    amino_acid_sequence: Optional[str] = Field(default=None, description="""Canonical one-letter amino acid sequence of the protein, without tags or other construct additions. Construct-level sequence belongs on ProteinConstruct.""", json_schema_extra = { "linkml_meta": {'alias': 'amino_acid_sequence',
         'domain_of': ['Protein', 'ProteinConstruct'],
         'exact_mappings': ['mmCIF:_entity_poly.pdbx_seq_one_letter_code_can']} })
    sequence_length: Optional[int] = Field(default=None, description="""Length of the canonical sequence in residues""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_length', 'domain_of': ['Protein', 'NucleicAcid']} })
    molecular_weight_theoretical: Optional[QuantityValue] = Field(default=None, description="""Mass computed from the canonical sequence, typically in kDa. A mass measured for a given preparation belongs on SampleProteinAssociation.observed_molecular_weight.""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_weight_theoretical',
         'domain_of': ['Protein', 'NucleicAcid', 'SmallMolecule'],
         'related_mappings': ['mmCIF:_entity.formula_weight']} })
    ec_numbers: Optional[list[str]] = Field(default=None, description="""Enzyme Commission numbers, where the protein is an enzyme (e.g., 1.1.1.1)""", json_schema_extra = { "linkml_meta": {'alias': 'ec_numbers',
         'domain_of': ['Protein'],
         'exact_mappings': ['mmCIF:_entity.pdbx_ec']} })
    function_description: Optional[str] = Field(default=None, description="""Free-text summary of molecular function, typically from UniProt""", json_schema_extra = { "linkml_meta": {'alias': 'function_description', 'domain_of': ['Protein', 'NucleicAcid']} })
    go_terms: Optional[list[str]] = Field(default=None, description="""Gene Ontology annotations as CURIEs (e.g., GO:0005344 for oxygen carrier activity)""", json_schema_extra = { "linkml_meta": {'alias': 'go_terms', 'domain_of': ['FunctionalSite', 'Protein', 'NucleicAcid']} })
    pdb_entries: Optional[list[str]] = Field(default=None, description="""PDB entries containing this protein, as CURIEs (e.g., pdb:1HHO)""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entries',
         'domain_of': ['ConformationalState',
                       'AggregatedProteinView',
                       'Protein',
                       'NucleicAcid']} })
    functional_sites: Optional[list[FunctionalSite]] = Field(default=None, description="""Functional site annotations for this protein""", json_schema_extra = { "linkml_meta": {'alias': 'functional_sites',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    structural_features: Optional[list[StructuralFeature]] = Field(default=None, description="""Structural feature annotations for this protein""", json_schema_extra = { "linkml_meta": {'alias': 'structural_features',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    protein_interactions: Optional[list[ProteinProteinInteraction]] = Field(default=None, description="""Protein-protein interaction annotations""", json_schema_extra = { "linkml_meta": {'alias': 'protein_interactions',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    ligand_interactions: Optional[list[LigandInteraction]] = Field(default=None, description="""Small molecule interaction annotations""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_interactions',
         'domain_of': ['FunctionalSite', 'AggregatedProteinView', 'Sample', 'Protein']} })
    mutation_effects: Optional[list[MutationEffect]] = Field(default=None, description="""Known effects of mutations in this protein""", json_schema_extra = { "linkml_meta": {'alias': 'mutation_effects', 'domain_of': ['Sample', 'Protein']} })
    ptm_annotations: Optional[list[PostTranslationalModification]] = Field(default=None, description="""Post-translational modification annotations""", json_schema_extra = { "linkml_meta": {'alias': 'ptm_annotations', 'domain_of': ['Sample', 'Protein']} })
    biophysical_properties: Optional[list[BiophysicalProperty]] = Field(default=None, description="""Measured or predicted biophysical properties""", json_schema_extra = { "linkml_meta": {'alias': 'biophysical_properties',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    evolutionary_conservation: Optional[EvolutionaryConservation] = Field(default=None, description="""Evolutionary conservation data""", json_schema_extra = { "linkml_meta": {'alias': 'evolutionary_conservation',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    conformational_ensemble: Optional[ConformationalEnsemble] = Field(default=None, description="""Conformational states and dynamics""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_ensemble',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein']} })
    cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Cross-references to external databases other than UniProt (Pfam, InterPro, ChEMBL, ...). The UniProt accession itself goes in uniprot_id.""", json_schema_extra = { "linkml_meta": {'alias': 'cross_references',
         'domain_of': ['AggregatedProteinView',
                       'Protein',
                       'NucleicAcid',
                       'SmallMolecule']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('uniprot_id')
    def pattern_uniprot_id(cls, v):
        pattern=re.compile(r"^uniprot:([OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9]([A-Z][A-Z0-9]{2}[0-9]){1,2})(-[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid uniprot_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid uniprot_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('amino_acid_sequence')
    def pattern_amino_acid_sequence(cls, v):
        pattern=re.compile(r"^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid amino_acid_sequence format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid amino_acid_sequence format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('ec_numbers')
    def pattern_ec_numbers(cls, v):
        pattern=re.compile(r"^([0-9]+|-)\.([0-9]+|-)\.([0-9]+|-)\.([0-9]+|n[0-9]*|-)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid ec_numbers format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid ec_numbers format: {v}"
            raise ValueError(err_msg)
        return v


class ProteinConstruct(NamedThing):
    """
    Detailed information about a protein construct including cloning and sequence design
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    construct_id: str = Field(default=..., description="""Unique identifier for this construct""", json_schema_extra = { "linkml_meta": {'alias': 'construct_id',
         'domain_of': ['ProteinConstruct', 'SampleProteinAssociation']} })
    protein_id: Optional[str] = Field(default=None, description="""The protein this construct expresses. Set whenever the dataset carries a Protein row for it; a construct that names a protein only by accession uses uniprot_id instead.""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    uniprot_id: Optional[str] = Field(default=None, description="""UniProt accession of the target protein as a CURIE (e.g., uniprot:P69905). Carries the identity when no Protein row exists in the dataset; where protein_id is set the two must agree, and protein_id is the join key.""", json_schema_extra = { "linkml_meta": {'alias': 'uniprot_id',
         'domain_of': ['AggregatedProteinView', 'Protein', 'ProteinConstruct']} })
    gene_name: Optional[str] = Field(default=None, description="""Gene name""", json_schema_extra = { "linkml_meta": {'alias': 'gene_name',
         'domain_of': ['Protein', 'ProteinConstruct', 'NucleicAcid']} })
    ncbi_taxid: Optional[str] = Field(default=None, description="""NCBI Taxonomy ID for source organism""", json_schema_extra = { "linkml_meta": {'alias': 'ncbi_taxid', 'domain_of': ['ProteinConstruct']} })
    sequence_length_aa: Optional[QuantityValue] = Field(default=None, description="""Length of the protein sequence in amino acids""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_length_aa', 'domain_of': ['ProteinConstruct']} })
    construct_description: Optional[str] = Field(default=None, description="""Human-readable description of the construct""", json_schema_extra = { "linkml_meta": {'alias': 'construct_description', 'domain_of': ['ProteinConstruct']} })
    gene_synthesis_provider: Optional[str] = Field(default=None, description="""Company or facility that synthesized the gene""", json_schema_extra = { "linkml_meta": {'alias': 'gene_synthesis_provider', 'domain_of': ['ProteinConstruct']} })
    codon_optimization_organism: Optional[str] = Field(default=None, description="""Organism for which codons were optimized""", json_schema_extra = { "linkml_meta": {'alias': 'codon_optimization_organism', 'domain_of': ['ProteinConstruct']} })
    vector_backbone: Optional[str] = Field(default=None, description="""Base plasmid backbone used""", json_schema_extra = { "linkml_meta": {'alias': 'vector_backbone', 'domain_of': ['ProteinConstruct']} })
    vector_name: Optional[str] = Field(default=None, description="""Complete vector name""", json_schema_extra = { "linkml_meta": {'alias': 'vector_name', 'domain_of': ['ProteinConstruct']} })
    promoter: Optional[str] = Field(default=None, description="""Promoter used for expression""", json_schema_extra = { "linkml_meta": {'alias': 'promoter', 'domain_of': ['ProteinConstruct']} })
    tag_nterm: Optional[str] = Field(default=None, description="""N-terminal tag (e.g., His6, MBP, GST)""", json_schema_extra = { "linkml_meta": {'alias': 'tag_nterm', 'domain_of': ['ProteinConstruct']} })
    tag_cterm: Optional[str] = Field(default=None, description="""C-terminal tag""", json_schema_extra = { "linkml_meta": {'alias': 'tag_cterm', 'domain_of': ['ProteinConstruct']} })
    cleavage_site: Optional[str] = Field(default=None, description="""Protease cleavage site sequence""", json_schema_extra = { "linkml_meta": {'alias': 'cleavage_site', 'domain_of': ['ProteinConstruct']} })
    signal_peptide: Optional[str] = Field(default=None, description="""Signal peptide sequence if present""", json_schema_extra = { "linkml_meta": {'alias': 'signal_peptide', 'domain_of': ['ProteinConstruct']} })
    selectable_marker: Optional[str] = Field(default=None, description="""Antibiotic resistance or other selectable marker""", json_schema_extra = { "linkml_meta": {'alias': 'selectable_marker', 'domain_of': ['ProteinConstruct']} })
    cloning_method: Optional[str] = Field(default=None, description="""Method used for cloning (e.g., restriction digest, Gibson, InFusion)""", json_schema_extra = { "linkml_meta": {'alias': 'cloning_method', 'domain_of': ['ProteinConstruct']} })
    insert_boundaries: Optional[str] = Field(default=None, description="""Start and end positions of insert in vector""", json_schema_extra = { "linkml_meta": {'alias': 'insert_boundaries', 'domain_of': ['ProteinConstruct']} })
    sequence_file_path: Optional[str] = Field(default=None, description="""Path to sequence file""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_file_path', 'domain_of': ['ProteinConstruct']} })
    sequence_verified_by: Optional[str] = Field(default=None, description="""Method or person who verified the sequence""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_verified_by', 'domain_of': ['ProteinConstruct']} })
    verification_notes: Optional[str] = Field(default=None, description="""Notes from sequence verification""", json_schema_extra = { "linkml_meta": {'alias': 'verification_notes', 'domain_of': ['ProteinConstruct']} })
    amino_acid_sequence: Optional[str] = Field(default=None, description="""One-letter sequence of the expressed construct, tags, linkers and mutations included: the sequence of the molecule in the sample, which may differ from the canonical sequence on Protein""", json_schema_extra = { "linkml_meta": {'alias': 'amino_acid_sequence',
         'domain_of': ['Protein', 'ProteinConstruct'],
         'exact_mappings': ['mmCIF:_entity_poly.pdbx_seq_one_letter_code_can']} })
    mutations: Optional[str] = Field(default=None, description="""Point mutations or other engineered changes relative to the canonical sequence, as the source states them ('C145A', 'E166Q, del 1-20')""", json_schema_extra = { "linkml_meta": {'alias': 'mutations',
         'domain_of': ['AggregatedProteinView', 'Sample', 'ProteinConstruct'],
         'exact_mappings': ['mmCIF:_entity.pdbx_mutation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('amino_acid_sequence')
    def pattern_amino_acid_sequence(cls, v):
        pattern=re.compile(r"^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid amino_acid_sequence format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid amino_acid_sequence format: {v}"
            raise ValueError(err_msg)
        return v


class NucleicAcid(NamedThing):
    """
    A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its sequence, type, source and the annotations that hold for it regardless of any one preparation. The counterpart of Protein for the other biopolymer. One NucleicAcid record is shared by every Sample that contains it, through SampleNucleicAcidAssociation. A duplex of two different strands is two records; a self-complementary duplex is one record with copy_number 2 on the association. Whether the strand is paired in a given sample, how it was made, and which chemical modifications it carries are preparation facts and live on the association.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Nucleic acids have no single registry the way proteins have '
                      'UniProt. Use RNAcentral for a non-coding RNA '
                      '(rnacentral:URS0000759CF4), RefSeq or INSDC for a transcript or '
                      'genomic sequence (refseq:NM_000518, insdc:J00153), and a '
                      'lambda-prefixed id for a synthetic oligonucleotide, which is '
                      'most of what structural biology sees. A record derived from a '
                      'PDB entry may be named by entry and entity '
                      '(pdb:1AAY/nucleic_acid/1).',
                      'Modified nucleotides that belong to the molecule itself, such '
                      'as the modified bases of a mature tRNA, are part of its '
                      'identity and are noted in description or cross_references. '
                      'Modifications introduced for a preparation - labels, '
                      "2'-O-methyl groups, phosphorothioate linkages - go on "
                      'SampleNucleicAcidAssociation.modifications.'],
         'from_schema': 'http://w3id.org/lambda/',
         'id_prefixes': ['rnacentral', 'refseq', 'insdc', 'lambda', 'pdb'],
         'related_mappings': ['mmCIF:_entity', 'mmCIF:_entity_poly']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    nucleic_acid_type: NucleicAcidTypeEnum = Field(default=..., description="""Chemical type of the polymer: DNA, RNA, a DNA/RNA hybrid, or an analogue""", json_schema_extra = { "linkml_meta": {'alias': 'nucleic_acid_type',
         'domain_of': ['NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_poly.type']} })
    nucleic_acid_name: Optional[str] = Field(default=None, description="""Name as the depositor or database gives it (e.g., 'tRNA-Phe', 'Dickerson dodecamer', 'sgRNA targeting EMX1'). Recommended, not required, so that a record seeded from an accession alone can be enriched later.""", json_schema_extra = { "linkml_meta": {'alias': 'nucleic_acid_name',
         'domain_of': ['NucleicAcid'],
         'recommended': True,
         'related_mappings': ['mmCIF:_entity.pdbx_description']} })
    rnacentral_id: Optional[str] = Field(default=None, description="""RNAcentral identifier as a Bioregistry CURIE (rnacentral:URS0000759CF4), optionally with the taxon suffix (rnacentral:URS0000759CF4_9606). For non-coding RNAs. Normally identical to id when set.""", json_schema_extra = { "linkml_meta": {'alias': 'rnacentral_id', 'domain_of': ['NucleicAcid']} })
    sequence_accession: Optional[str] = Field(default=None, description="""Accession of the reference nucleotide sequence as a CURIE: RefSeq (refseq:NM_000518.5) or INSDC, which covers GenBank, ENA and DDBJ (insdc:J00153.1). For transcripts, genes and genomic fragments; a synthetic oligonucleotide has none.""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_accession',
         'domain_of': ['NucleicAcid'],
         'exact_mappings': ['mmCIF:_struct_ref.pdbx_db_accession']} })
    rfam_families: Optional[list[str]] = Field(default=None, description="""Rfam families the RNA belongs to, as CURIEs (rfam:RF00005 for tRNA)""", json_schema_extra = { "linkml_meta": {'alias': 'rfam_families', 'domain_of': ['NucleicAcid']} })
    gene_name: Optional[str] = Field(default=None, description="""Gene the sequence is transcribed from or taken from (e.g., HBB for a beta-globin mRNA, EMX1 for the target site a guide RNA is designed against)""", json_schema_extra = { "linkml_meta": {'alias': 'gene_name',
         'domain_of': ['Protein', 'ProteinConstruct', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_gene']} })
    organism: Optional[str] = Field(default=None, description="""Source organism as an NCBI Taxonomy CURIE (e.g., NCBITaxon:9606). A chemically synthesized oligonucleotide is NCBITaxon:32630 (synthetic construct), as the PDB records it; a synthetic copy of a natural sequence may instead name the organism the sequence comes from, with the synthesis recorded in SampleNucleicAcidAssociation.source_method.""", json_schema_extra = { "linkml_meta": {'alias': 'organism',
         'domain_of': ['AggregatedProteinView', 'Sample', 'Protein', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_ncbi_taxonomy_id']} })
    organism_name: Optional[str] = Field(default=None, description="""Scientific name of the source organism. For display, and for sources that give a name but no taxonomy identifier.""", json_schema_extra = { "linkml_meta": {'alias': 'organism_name',
         'domain_of': ['Protein', 'NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_src_gen.pdbx_gene_src_scientific_name']} })
    nucleotide_sequence: Optional[str] = Field(default=None, description="""Sequence in one-letter code, written 5' to 3'. T for DNA, U for RNA; IUPAC ambiguity codes and I for inosine are allowed. A modified nucleotide is written as its parent base and described in the association's modifications or in cross_references.""", json_schema_extra = { "linkml_meta": {'alias': 'nucleotide_sequence',
         'domain_of': ['NucleicAcid'],
         'exact_mappings': ['mmCIF:_entity_poly.pdbx_seq_one_letter_code_can']} })
    sequence_length: Optional[int] = Field(default=None, description="""Length of the sequence in nucleotides""", json_schema_extra = { "linkml_meta": {'alias': 'sequence_length', 'domain_of': ['Protein', 'NucleicAcid']} })
    molecular_weight_theoretical: Optional[QuantityValue] = Field(default=None, description="""Mass computed from the sequence, typically in kDa. A mass measured for a given preparation belongs on SampleNucleicAcidAssociation.observed_molecular_weight.""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_weight_theoretical',
         'domain_of': ['Protein', 'NucleicAcid', 'SmallMolecule'],
         'related_mappings': ['mmCIF:_entity.formula_weight']} })
    function_description: Optional[str] = Field(default=None, description="""Free-text summary of the molecule's role, typically from RNAcentral or the literature""", json_schema_extra = { "linkml_meta": {'alias': 'function_description', 'domain_of': ['Protein', 'NucleicAcid']} })
    go_terms: Optional[list[str]] = Field(default=None, description="""Gene Ontology annotations as CURIEs (e.g., GO:0030533 for triplet codon-amino acid adaptor activity)""", json_schema_extra = { "linkml_meta": {'alias': 'go_terms', 'domain_of': ['FunctionalSite', 'Protein', 'NucleicAcid']} })
    pdb_entries: Optional[list[str]] = Field(default=None, description="""PDB entries containing this nucleic acid, as CURIEs (e.g., pdb:1AAY)""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_entries',
         'domain_of': ['ConformationalState',
                       'AggregatedProteinView',
                       'Protein',
                       'NucleicAcid']} })
    cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Cross-references to external databases other than those named by rnacentral_id, sequence_accession and rfam_families (miRBase, GtRNAdb, NDB, ...).""", json_schema_extra = { "linkml_meta": {'alias': 'cross_references',
         'domain_of': ['AggregatedProteinView',
                       'Protein',
                       'NucleicAcid',
                       'SmallMolecule']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('rnacentral_id')
    def pattern_rnacentral_id(cls, v):
        pattern=re.compile(r"^rnacentral:URS[0-9A-F]{10}(_[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rnacentral_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rnacentral_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('sequence_accession')
    def pattern_sequence_accession(cls, v):
        pattern=re.compile(r"^(refseq|insdc):[A-Z][A-Z0-9_]*[0-9](\.[0-9]+)?$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid sequence_accession format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid sequence_accession format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('rfam_families')
    def pattern_rfam_families(cls, v):
        pattern=re.compile(r"^rfam:RF[0-9]{5}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid rfam_families format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid rfam_families format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('nucleotide_sequence')
    def pattern_nucleotide_sequence(cls, v):
        pattern=re.compile(r"^[ACGTURYKMSWBDHVNI]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid nucleotide_sequence format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid nucleotide_sequence format: {v}"
            raise ValueError(err_msg)
        return v


class SmallMolecule(NamedThing):
    """
    A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, metal ion, lipid, detergent, sugar or crystallization additive, with its structure and identifiers. The counterpart of Protein and NucleicAcid for everything in a sample that is not a biopolymer. One SmallMolecule record is shared by every Sample that contains it, through SampleComponent. Facts about a particular preparation - how much was added, what it was added for, what it is bound to - stay on SampleComponent and SampleComponentInteraction.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Use the ChEBI CURIE for the id wherever one exists (CHEBI:30616 '
                      'for ATP, CHEBI:29105 for zinc(2+)). Where ChEBI has no entry '
                      'use ChEMBL, PubChem or DrugBank, or the wwPDB Chemical '
                      'Component Dictionary code (pdb.ligand:ATP), which every ligand '
                      'in a deposited structure has. Reserve lambda-prefixed ids for '
                      'compounds with no entry anywhere, such as a hit from an '
                      'in-house screening library.',
                      'A peptide is a Protein, however short. A modified nucleotide '
                      'that is part of a strand is described on the NucleicAcid. A '
                      'free nucleotide such as ATP, or a free amino acid, is a '
                      'SmallMolecule.'],
         'from_schema': 'http://w3id.org/lambda/',
         'id_prefixes': ['CHEBI',
                         'chembl.compound',
                         'pubchem.compound',
                         'drugbank',
                         'pdb.ligand',
                         'lambda'],
         'related_mappings': ['mmCIF:_chem_comp', 'mmCIF:_pdbx_entity_nonpoly']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    small_molecule_name: Optional[str] = Field(default=None, description="""Name as ChEBI, the depositor or the supplier gives it (e.g., 'ATP', 'heme b', 'n-dodecyl beta-D-maltoside'). Recommended, not required, so that a record seeded from an identifier alone can be enriched later.""", json_schema_extra = { "linkml_meta": {'alias': 'small_molecule_name',
         'domain_of': ['SmallMolecule'],
         'exact_mappings': ['mmCIF:_chem_comp.name'],
         'recommended': True} })
    chebi_id: Optional[str] = Field(default=None, description="""ChEBI identifier as a CURIE (CHEBI:30616). Normally identical to id.""", json_schema_extra = { "linkml_meta": {'alias': 'chebi_id', 'domain_of': ['SmallMolecule']} })
    pdb_ligand_id: Optional[str] = Field(default=None, description="""wwPDB Chemical Component Dictionary code as a CURIE (pdb.ligand:ATP, pdb.ligand:HEM, pdb.ligand:ZN). Every ligand in a deposited structure has one, so it is the join key between a sample's components and the ligands of the structure it produced.""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_ligand_id',
         'domain_of': ['SmallMolecule'],
         'exact_mappings': ['mmCIF:_chem_comp.id']} })
    chemical_class: Optional[ChemicalClassEnum] = Field(default=None, description="""Broad chemical kind: ion, lipid, detergent, carbohydrate, nucleotide, ...""", json_schema_extra = { "linkml_meta": {'alias': 'chemical_class', 'domain_of': ['SmallMolecule']} })
    molecular_formula: Optional[str] = Field(default=None, description="""Molecular formula (e.g., C10H16N5O13P3 for ATP)""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_formula',
         'domain_of': ['SmallMolecule'],
         'exact_mappings': ['mmCIF:_chem_comp.formula']} })
    smiles: Optional[str] = Field(default=None, description="""SMILES string for the structure""", json_schema_extra = { "linkml_meta": {'alias': 'smiles', 'domain_of': ['SmallMolecule']} })
    inchi: Optional[str] = Field(default=None, description="""IUPAC InChI string for the structure""", json_schema_extra = { "linkml_meta": {'alias': 'inchi', 'domain_of': ['SmallMolecule']} })
    inchikey: Optional[str] = Field(default=None, description="""InChIKey hash of the InChI, the 27-character form used for exact-structure lookup""", json_schema_extra = { "linkml_meta": {'alias': 'inchikey', 'domain_of': ['SmallMolecule']} })
    molecular_weight_theoretical: Optional[QuantityValue] = Field(default=None, description="""Mass computed from the formula, typically in daltons""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_weight_theoretical',
         'domain_of': ['Protein', 'NucleicAcid', 'SmallMolecule'],
         'exact_mappings': ['mmCIF:_chem_comp.formula_weight']} })
    cross_references: Optional[list[DatabaseCrossReference]] = Field(default=None, description="""Cross-references to databases other than those named by chebi_id and pdb_ligand_id (ChEMBL, PubChem, DrugBank, KEGG, ...).""", json_schema_extra = { "linkml_meta": {'alias': 'cross_references',
         'domain_of': ['AggregatedProteinView',
                       'Protein',
                       'NucleicAcid',
                       'SmallMolecule']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('chebi_id')
    def pattern_chebi_id(cls, v):
        pattern=re.compile(r"^CHEBI:[0-9]+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid chebi_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid chebi_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('pdb_ligand_id')
    def pattern_pdb_ligand_id(cls, v):
        pattern=re.compile(r"^pdb\.ligand:[A-Z0-9]{1,5}$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid pdb_ligand_id format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid pdb_ligand_id format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('inchi')
    def pattern_inchi(cls, v):
        pattern=re.compile(r"^InChI=1S?/")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid inchi format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid inchi format: {v}"
            raise ValueError(err_msg)
        return v

    @field_validator('inchikey')
    def pattern_inchikey(cls, v):
        pattern=re.compile(r"^[A-Z]{14}-[A-Z]{10}-[A-Z]$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid inchikey format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid inchikey format: {v}"
            raise ValueError(err_msg)
        return v


class SampleComponent(NamedThing):
    """
    One constituent of one sample: a protein, a nucleic acid, a small molecule, a virus particle, an organelle, a cell, a membrane mimetic. The inventory of what a sample contains, one row per kind of thing in it, so that a sample can hold any mixture and each thing in it can be named, given a role, counted and pointed at. SampleComponentInteraction rows say which components are expected or observed to act on which. Sample.sample_type remains the one-word summary; this table is the detail behind it.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A component that has an entity record points at it: protein_id '
                      'for a protein, nucleic_acid_id for a strand, small_molecule_id '
                      'for a ligand, ion, lipid or detergent. Exactly one of the three '
                      'is set, and it matches component_type. A component with no '
                      'entity table - a virus particle, an organelle, a cell, a '
                      'nanodisc - is named in title and, where an ontology has a term '
                      'for it, in ontology_term: NCBITaxon for a virus, GO cellular '
                      'component for an organelle, CL for a cell type, UBERON for a '
                      'tissue.',
                      'For a protein or nucleic acid the component row is the entry in '
                      'the inventory and the handle an interaction points at. '
                      'SampleProteinAssociation and SampleNucleicAcidAssociation, '
                      'keyed on the same sample and entity, carry the per-preparation '
                      'detail of the biopolymer: residue range, chain ids, '
                      'modifications, measured mass, construct. A dataset that records '
                      'no interactions may carry the associations alone. Where role or '
                      'copy_number is set on both the component and the association, '
                      'the two must agree.'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_struct_assembly_details', 'mmCIF:_entity'],
         'rules': [{'description': 'A protein component points at its Protein record',
                    'postconditions': {'slot_conditions': {'protein_id': {'name': 'protein_id',
                                                                          'required': True}}},
                    'preconditions': {'slot_conditions': {'component_type': {'equals_string': 'protein',
                                                                             'name': 'component_type'}}}},
                   {'description': 'A nucleic acid component points at its NucleicAcid '
                                   'record',
                    'postconditions': {'slot_conditions': {'nucleic_acid_id': {'name': 'nucleic_acid_id',
                                                                               'required': True}}},
                    'preconditions': {'slot_conditions': {'component_type': {'equals_string': 'nucleic_acid',
                                                                             'name': 'component_type'}}}},
                   {'description': 'A small molecule component points at its '
                                   'SmallMolecule record',
                    'postconditions': {'slot_conditions': {'small_molecule_id': {'name': 'small_molecule_id',
                                                                                 'required': True}}},
                    'preconditions': {'slot_conditions': {'component_type': {'equals_string': 'small_molecule',
                                                                             'name': 'component_type'}}}},
                   {'description': 'Only a protein component points at a protein '
                                   'record',
                    'postconditions': {'slot_conditions': {'component_type': {'equals_string': 'protein',
                                                                              'name': 'component_type'}}},
                    'preconditions': {'slot_conditions': {'protein_id': {'name': 'protein_id',
                                                                         'value_presence': 'PRESENT'}}}},
                   {'description': 'Only a nucleic acid component points at a nucleic '
                                   'acid record',
                    'postconditions': {'slot_conditions': {'component_type': {'equals_string': 'nucleic_acid',
                                                                              'name': 'component_type'}}},
                    'preconditions': {'slot_conditions': {'nucleic_acid_id': {'name': 'nucleic_acid_id',
                                                                              'value_presence': 'PRESENT'}}}},
                   {'description': 'Only a small molecule component points at a small '
                                   'molecule record',
                    'postconditions': {'slot_conditions': {'component_type': {'equals_string': 'small_molecule',
                                                                              'name': 'component_type'}}},
                    'preconditions': {'slot_conditions': {'small_molecule_id': {'name': 'small_molecule_id',
                                                                                'value_presence': 'PRESENT'}}}}]})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    sample_id: str = Field(default=..., description="""The sample this component is part of""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    component_type: SampleComponentTypeEnum = Field(default=..., description="""What kind of thing this component is""", json_schema_extra = { "linkml_meta": {'alias': 'component_type', 'domain_of': ['SampleComponent']} })
    protein_id: Optional[str] = Field(default=None, description="""The Protein record, where component_type is protein""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    nucleic_acid_id: Optional[str] = Field(default=None, description="""The NucleicAcid record, where component_type is nucleic_acid""", json_schema_extra = { "linkml_meta": {'alias': 'nucleic_acid_id',
         'domain_of': ['SampleComponent', 'SampleNucleicAcidAssociation']} })
    small_molecule_id: Optional[str] = Field(default=None, description="""The SmallMolecule record, where component_type is small_molecule""", json_schema_extra = { "linkml_meta": {'alias': 'small_molecule_id', 'domain_of': ['SampleComponent']} })
    ontology_term: Optional[str] = Field(default=None, description="""Ontology term naming a component that has no entity table: the NCBI Taxonomy term for a virus particle (NCBITaxon:11676), the GO cellular component for an organelle (GO:0005840 for ribosome), the Cell Ontology term for a cell, the UBERON term for a tissue.""", json_schema_extra = { "linkml_meta": {'alias': 'ontology_term', 'domain_of': ['SampleComponent']} })
    role: Optional[SampleComponentRoleEnum] = Field(default=None, description="""Part this component plays in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    copy_number: Optional[int] = Field(default=None, description="""Copies of this component per assembly in the sample (4 for the subunits of a homotetramer, 2 for two zinc ions per monomer). Omit when unknown rather than assuming 1.""", json_schema_extra = { "linkml_meta": {'alias': 'copy_number',
         'domain_of': ['SampleComponent',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation'],
         'exact_mappings': ['mmCIF:_entity.pdbx_number_of_molecules']} })
    concentration: Optional[QuantityValue] = Field(default=None, description="""Concentration of this component in the sample as prepared (1 mM ATP, 0.02 % DDM, 5 mM MgCl2). Sample.concentration is the concentration of the sample as a whole, usually of its target.""", json_schema_extra = { "linkml_meta": {'alias': 'concentration', 'domain_of': ['Sample', 'SampleComponent']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SamplePreparation(NamedThing):
    """
    A process that prepares a sample for imaging
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    preparation_type: PreparationTypeEnum = Field(default=..., description="""Type of sample preparation""", json_schema_extra = { "linkml_meta": {'alias': 'preparation_type', 'domain_of': ['SamplePreparation']} })
    sample_id: str = Field(default=..., description="""Reference to the sample being prepared""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    preparation_date: Optional[str] = Field(default=None, description="""Date of sample preparation""", json_schema_extra = { "linkml_meta": {'alias': 'preparation_date', 'domain_of': ['SamplePreparation']} })
    operator_id: Optional[str] = Field(default=None, description="""Identifier or name of the person who performed the sample preparation (e.g., 'jsmith', 'John Smith', or personnel ID)""", json_schema_extra = { "linkml_meta": {'alias': 'operator_id', 'domain_of': ['SamplePreparation', 'ExperimentRun']} })
    protocol_description: Optional[str] = Field(default=None, description="""Detailed protocol description""", json_schema_extra = { "linkml_meta": {'alias': 'protocol_description',
         'close_mappings': ['cdp:Dataset.sample_preparation',
                            'cdp:Dataset.grid_preparation',
                            'cdp:Dataset.other_setup'],
         'domain_of': ['SamplePreparation']} })
    protocol_references: Optional[list[str]] = Field(default=None, description="""Where the protocol this preparation followed is published or hosted, as a DOI CURIE (doi:10.17504/protocols.io.n2bvj3dexlk5/v1 for a protocols.io protocol, doi:10.1038/nprot.2007.452 for a methods paper) or a URL (a lab wiki page, a facility SOP). protocol_description says what was done; this says where the authoritative version lives.""", json_schema_extra = { "linkml_meta": {'alias': 'protocol_references',
         'comments': ['Prefer the DOI CURIE when one exists: protocols.io, Nature '
                      'Protocols, STAR Protocols, Bio-protocol and MethodsX all issue '
                      'DOIs, and a DOI outlives the URL it resolves to',
                      'List each protocol the preparation followed, e.g. a '
                      'protocols.io expression protocol and the methods paper it '
                      'adapts. Record departures from a cited protocol in '
                      'protocol_description'],
         'domain_of': ['SamplePreparation'],
         'related_mappings': ['prov:hadPlan']} })
    expression_system: Optional[ExpressionSystemEnum] = Field(default=None, description="""Expression system used for recombinant protein production""", json_schema_extra = { "linkml_meta": {'alias': 'expression_system', 'domain_of': ['Sample', 'SamplePreparation']} })
    host_strain_or_cell_line: Optional[str] = Field(default=None, description="""Specific strain or cell line used (e.g., BL21(DE3), Sf9, HEK293F)""", json_schema_extra = { "linkml_meta": {'alias': 'host_strain_or_cell_line', 'domain_of': ['SamplePreparation']} })
    culture_volume_l: Optional[QuantityValue] = Field(default=None, description="""Culture volume, typically specified in liters (L). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'culture_volume_l', 'domain_of': ['SamplePreparation']} })
    medium: Optional[str] = Field(default=None, description="""Growth medium used""", json_schema_extra = { "linkml_meta": {'alias': 'medium', 'domain_of': ['SamplePreparation']} })
    antibiotic_selection: Optional[str] = Field(default=None, description="""Antibiotic or selection agent used""", json_schema_extra = { "linkml_meta": {'alias': 'antibiotic_selection', 'domain_of': ['SamplePreparation']} })
    growth_temperature_c: Optional[QuantityValue] = Field(default=None, description="""Growth temperature, typically specified in degrees Celsius. Data providers may specify alternative units (e.g., Kelvin) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'growth_temperature_c', 'domain_of': ['SamplePreparation']} })
    induction_agent: Optional[str] = Field(default=None, description="""Agent used to induce expression (e.g., IPTG, tetracycline)""", json_schema_extra = { "linkml_meta": {'alias': 'induction_agent', 'domain_of': ['SamplePreparation']} })
    inducer_concentration: Optional[str] = Field(default=None, description="""Concentration of induction agent""", json_schema_extra = { "linkml_meta": {'alias': 'inducer_concentration', 'domain_of': ['SamplePreparation']} })
    induction_temperature_c: Optional[QuantityValue] = Field(default=None, description="""Temperature during induction, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'induction_temperature_c', 'domain_of': ['SamplePreparation']} })
    induction_time_h: Optional[QuantityValue] = Field(default=None, description="""Duration of induction, typically specified in hours. Data providers may specify alternative units (e.g., minutes, seconds) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'induction_time_h', 'domain_of': ['SamplePreparation']} })
    od600_at_induction: Optional[QuantityValue] = Field(default=None, description="""Optical density at 600nm when induction was started. Data providers may include unit information in the QuantityValue if needed.""", json_schema_extra = { "linkml_meta": {'alias': 'od600_at_induction', 'domain_of': ['SamplePreparation']} })
    harvest_timepoint: Optional[str] = Field(default=None, description="""Time point when cells were harvested""", json_schema_extra = { "linkml_meta": {'alias': 'harvest_timepoint', 'domain_of': ['SamplePreparation']} })
    lysis_method: Optional[str] = Field(default=None, description="""Method used for cell lysis""", json_schema_extra = { "linkml_meta": {'alias': 'lysis_method', 'domain_of': ['SamplePreparation']} })
    protease_inhibitors: Optional[str] = Field(default=None, description="""Protease inhibitors added""", json_schema_extra = { "linkml_meta": {'alias': 'protease_inhibitors', 'domain_of': ['SamplePreparation']} })
    purification_steps: Optional[list[PurificationStepEnum]] = Field(default=None, description="""Ordered list of purification steps performed""", json_schema_extra = { "linkml_meta": {'alias': 'purification_steps', 'domain_of': ['SamplePreparation']} })
    affinity_type: Optional[str] = Field(default=None, description="""Type of affinity chromatography""", json_schema_extra = { "linkml_meta": {'alias': 'affinity_type',
         'domain_of': ['SamplePreparation', 'SampleComponentInteraction']} })
    affinity_column: Optional[str] = Field(default=None, description="""Affinity column specifications""", json_schema_extra = { "linkml_meta": {'alias': 'affinity_column', 'domain_of': ['SamplePreparation']} })
    lysis_buffer: Optional[str] = Field(default=None, description="""Buffer composition for lysis""", json_schema_extra = { "linkml_meta": {'alias': 'lysis_buffer', 'domain_of': ['SamplePreparation']} })
    wash_buffer: Optional[str] = Field(default=None, description="""Buffer composition for washing""", json_schema_extra = { "linkml_meta": {'alias': 'wash_buffer', 'domain_of': ['SamplePreparation']} })
    elution_buffer: Optional[str] = Field(default=None, description="""Buffer composition for elution""", json_schema_extra = { "linkml_meta": {'alias': 'elution_buffer', 'domain_of': ['SamplePreparation']} })
    tag_removal: Optional[bool] = Field(default=None, description="""Whether and how affinity tag was removed""", json_schema_extra = { "linkml_meta": {'alias': 'tag_removal', 'domain_of': ['SamplePreparation']} })
    protease: Optional[str] = Field(default=None, description="""Protease used for tag cleavage""", json_schema_extra = { "linkml_meta": {'alias': 'protease', 'domain_of': ['SamplePreparation']} })
    protease_ratio: Optional[str] = Field(default=None, description="""Ratio of protease to protein""", json_schema_extra = { "linkml_meta": {'alias': 'protease_ratio', 'domain_of': ['SamplePreparation']} })
    cleavage_time_h: Optional[QuantityValue] = Field(default=None, description="""Duration of protease cleavage in hours""", json_schema_extra = { "linkml_meta": {'alias': 'cleavage_time_h', 'domain_of': ['SamplePreparation']} })
    cleavage_temperature_c: Optional[QuantityValue] = Field(default=None, description="""Temperature during cleavage in Celsius""", json_schema_extra = { "linkml_meta": {'alias': 'cleavage_temperature_c', 'domain_of': ['SamplePreparation']} })
    second_affinity_reverse: Optional[str] = Field(default=None, description="""Second affinity or reverse affinity step""", json_schema_extra = { "linkml_meta": {'alias': 'second_affinity_reverse', 'domain_of': ['SamplePreparation']} })
    iex_column: Optional[str] = Field(default=None, description="""Ion-exchange column used""", json_schema_extra = { "linkml_meta": {'alias': 'iex_column', 'domain_of': ['SamplePreparation']} })
    hic_column: Optional[str] = Field(default=None, description="""Hydrophobic interaction column used""", json_schema_extra = { "linkml_meta": {'alias': 'hic_column', 'domain_of': ['SamplePreparation']} })
    sec_column: Optional[str] = Field(default=None, description="""Size-exclusion column used""", json_schema_extra = { "linkml_meta": {'alias': 'sec_column', 'domain_of': ['SamplePreparation']} })
    sec_buffer: Optional[str] = Field(default=None, description="""Buffer for size-exclusion chromatography""", json_schema_extra = { "linkml_meta": {'alias': 'sec_buffer', 'domain_of': ['SamplePreparation']} })
    concentration_method: Optional[str] = Field(default=None, description="""Method used to concentrate protein""", json_schema_extra = { "linkml_meta": {'alias': 'concentration_method', 'domain_of': ['SamplePreparation']} })
    final_buffer: Optional[str] = Field(default=None, description="""Final buffer composition after purification""", json_schema_extra = { "linkml_meta": {'alias': 'final_buffer', 'domain_of': ['SamplePreparation']} })
    final_concentration_mg_per_ml: Optional[QuantityValue] = Field(default=None, description="""Final protein concentration in mg/mL""", json_schema_extra = { "linkml_meta": {'alias': 'final_concentration_mg_per_ml', 'domain_of': ['SamplePreparation']} })
    yield_mg: Optional[QuantityValue] = Field(default=None, description="""Total yield in milligrams""", json_schema_extra = { "linkml_meta": {'alias': 'yield_mg', 'domain_of': ['SamplePreparation']} })
    purity_by_sds_page_percent: Optional[QuantityValue] = Field(default=None, description="""Purity percentage by SDS-PAGE""", json_schema_extra = { "linkml_meta": {'alias': 'purity_by_sds_page_percent', 'domain_of': ['SamplePreparation']} })
    aggregation_assessment: Optional[str] = Field(default=None, description="""Assessment of protein aggregation state""", json_schema_extra = { "linkml_meta": {'alias': 'aggregation_assessment', 'domain_of': ['SamplePreparation']} })
    aliquoting: Optional[str] = Field(default=None, description="""How the protein was aliquoted for storage""", json_schema_extra = { "linkml_meta": {'alias': 'aliquoting', 'domain_of': ['SamplePreparation']} })
    cryoem_preparation: Optional[CryoEMPreparation] = Field(default=None, description="""Grid, vitrification, staining and embedding detail, where preparation_type is cryo_em or negative_stain""", json_schema_extra = { "linkml_meta": {'alias': 'cryoem_preparation', 'domain_of': ['SamplePreparation']} })
    xray_preparation: Optional[XRayPreparation] = Field(default=None, description="""Crystallization, crystal and mounting detail, where preparation_type is xray_crystallography""", json_schema_extra = { "linkml_meta": {'alias': 'xray_preparation', 'domain_of': ['SamplePreparation']} })
    saxs_preparation: Optional[SAXSPreparation] = Field(default=None, description="""Solution scattering sample detail, where preparation_type is saxs or sans""", json_schema_extra = { "linkml_meta": {'alias': 'saxs_preparation', 'domain_of': ['SamplePreparation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Instrument(NamedThing):
    """
    An instrument used to collect data
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    instrument_type: Literal["Instrument"] = Field(default="Instrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class CryoEMInstrument(Instrument):
    """
    Cryo-EM microscope specifications
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    accelerating_voltage: Optional[QuantityValue] = Field(default=None, description="""Accelerating voltage in kV""", json_schema_extra = { "linkml_meta": {'alias': 'accelerating_voltage',
         'close_mappings': ['cdp:Tiltseries.acceleration_voltage'],
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on '
                      'ExperimentRun.accelerating_voltage.'],
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.accelerating_voltage']} })
    cs_corrector: Optional[bool] = Field(default=None, description="""Spherical aberration corrector present""", json_schema_extra = { "linkml_meta": {'alias': 'cs_corrector',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.alignment_procedure']} })
    phase_plate: Optional[bool] = Field(default=None, description="""Phase plate available""", json_schema_extra = { "linkml_meta": {'alias': 'phase_plate',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on '
                      'ExperimentRun.phase_plate_used.'],
         'domain_of': ['CryoEMInstrument']} })
    detector_technology: Optional[DetectorTechnologyEnum] = Field(default=None, description="""Generic detector technology type""", json_schema_extra = { "linkml_meta": {'alias': 'detector_technology',
         'comments': ['Use this for technology classification (e.g., '
                      'direct_electron_detector, ccd)',
                      'See detector_manufacturer and detector_model for specific '
                      'equipment details'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage'],
         'exact_mappings': ['mmCIF:_em_image_recording.film_or_detector_model']} })
    detector_manufacturer: Optional[str] = Field(default=None, description="""Detector manufacturer (e.g., Gatan, ThermoFisher, DirectElectron)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_manufacturer',
         'comments': ['Examples: Gatan, ThermoFisher Scientific, DirectElectron'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument'],
         'exact_mappings': ['cdp:Tiltseries.camera_manufacturer']} })
    detector_model: Optional[str] = Field(default=None, description="""Detector model (e.g., K3, Falcon 4i, DE-64)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_model',
         'comments': ['Examples: K3 BioQuantum, Falcon 4i, DE-64'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage'],
         'exact_mappings': ['mmCIF:_em_image_recording.film_or_detector_model',
                            'cdp:Tiltseries.camera_model']} })
    detector_mode: Optional[DetectorModeEnum] = Field(default=None, description="""Supported or default detector operating mode""", json_schema_extra = { "linkml_meta": {'alias': 'detector_mode',
         'comments': ['Indicates operating mode capabilities (e.g., counting, '
                      'super_resolution)'],
         'domain_of': ['CryoEMInstrument', 'DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_em_image_recording.detector_mode']} })
    detector_position: Optional[str] = Field(default=None, description="""Physical position of detector in microscope (e.g., post-GIF, pre-column)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_position', 'domain_of': ['CryoEMInstrument']} })
    detector_dimensions: Optional[str] = Field(default=None, description="""Detector dimensions in pixels (e.g., 4096x4096, 5760x4092)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_dimensions', 'domain_of': ['CryoEMInstrument']} })
    pixel_size_physical_um: Optional[QuantityValue] = Field(default=None, description="""Physical pixel size of the detector in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_physical_um', 'domain_of': ['CryoEMInstrument']} })
    autoloader_capacity: Optional[QuantityValue] = Field(default=None, description="""Number of grids the autoloader can hold""", json_schema_extra = { "linkml_meta": {'alias': 'autoloader_capacity', 'domain_of': ['CryoEMInstrument']} })
    cs: Optional[QuantityValue] = Field(default=None, description="""Spherical aberration (Cs) in millimeters""", json_schema_extra = { "linkml_meta": {'alias': 'cs',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on ExperimentRun.cs.'],
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.nominal_cs',
                            'cdp:Tiltseries.spherical_aberration_constant']} })
    c2_aperture: Optional[QuantityValue] = Field(default=None, description="""C2 aperture size in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'c2_aperture',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on ExperimentRun.c2_aperture.'],
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.c2_aperture_diameter']} })
    objective_aperture: Optional[QuantityValue] = Field(default=None, description="""Objective aperture size in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'objective_aperture', 'domain_of': ['CryoEMInstrument']} })
    phase_plate_type: Optional[str] = Field(default=None, description="""Type of phase plate if present""", json_schema_extra = { "linkml_meta": {'alias': 'phase_plate_type',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['cdp:Tiltseries.microscope_phase_plate']} })
    energy_filter_present: Optional[bool] = Field(default=None, description="""Whether energy filter is present""", json_schema_extra = { "linkml_meta": {'alias': 'energy_filter_present', 'domain_of': ['CryoEMInstrument']} })
    energy_filter_make: Optional[str] = Field(default=None, description="""Energy filter manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'energy_filter_make', 'domain_of': ['CryoEMInstrument']} })
    energy_filter_model: Optional[str] = Field(default=None, description="""Energy filter model""", json_schema_extra = { "linkml_meta": {'alias': 'energy_filter_model',
         'close_mappings': ['cdp:Tiltseries.microscope_energy_filter'],
         'domain_of': ['CryoEMInstrument']} })
    energy_filter_slit_width: Optional[QuantityValue] = Field(default=None, description="""Energy filter slit width in eV""", json_schema_extra = { "linkml_meta": {'alias': 'energy_filter_slit_width',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on '
                      'ExperimentRun.energy_filter_slit_width.'],
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.energy_filter_slit_width']} })
    pixel_size_physical: Optional[QuantityValue] = Field(default=None, description="""Physical pixel size in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_physical', 'domain_of': ['CryoEMInstrument']} })
    microscope_software: Optional[str] = Field(default=None, description="""Microscope control software (e.g., SerialEM, EPU, Leginon)""", json_schema_extra = { "linkml_meta": {'alias': 'microscope_software', 'domain_of': ['CryoEMInstrument']} })
    microscope_software_version: Optional[str] = Field(default=None, description="""Software version""", json_schema_extra = { "linkml_meta": {'alias': 'microscope_software_version', 'domain_of': ['CryoEMInstrument']} })
    spotsize: Optional[QuantityValue] = Field(default=None, description="""Electron beam spot size setting""", json_schema_extra = { "linkml_meta": {'alias': 'spotsize',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on ExperimentRun.spot_size.'],
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.detector_spot_size']} })
    gunlens: Optional[QuantityValue] = Field(default=None, description="""Gun lens setting""", json_schema_extra = { "linkml_meta": {'alias': 'gunlens', 'domain_of': ['CryoEMInstrument']} })
    imaging_mode: Optional[ImagingModeEnum] = Field(default=None, description="""Imaging mode for electron microscopy""", json_schema_extra = { "linkml_meta": {'alias': 'imaging_mode',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.mode']} })
    tem_beam_diameter: Optional[QuantityValue] = Field(default=None, description="""TEM beam diameter in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'tem_beam_diameter',
         'comments': ["This is the instrument's capability or default. Record the "
                      'value actually used in a session on '
                      'ExperimentRun.beam_diameter.'],
         'domain_of': ['CryoEMInstrument']} })
    electron_source: Optional[str] = Field(default=None, description="""Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN)""", json_schema_extra = { "linkml_meta": {'alias': 'electron_source',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.electron_source']} })
    illumination_mode: Optional[str] = Field(default=None, description="""Illumination mode (FLOOD BEAM, SPOT SCAN)""", json_schema_extra = { "linkml_meta": {'alias': 'illumination_mode',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.illumination_mode']} })
    specimen_holder_model: Optional[str] = Field(default=None, description="""Specimen holder model, or the autoloader for a microscope that has one""", json_schema_extra = { "linkml_meta": {'alias': 'specimen_holder_model',
         'domain_of': ['CryoEMInstrument'],
         'exact_mappings': ['mmCIF:_em_imaging.specimen_holder_model']} })
    instrument_type: Literal["CryoEMInstrument"] = Field(default="CryoEMInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class XRayInstrument(Instrument):
    """
    X-ray diffractometer or synchrotron beamline specifications
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    source_type: Optional[XRaySourceTypeEnum] = Field(default=None, description="""Type of X-ray source""", json_schema_extra = { "linkml_meta": {'alias': 'source_type',
         'domain_of': ['XRayInstrument',
                       'SANSSource',
                       'BeamlineInstrument',
                       'XRFImage'],
         'exact_mappings': ['mmCIF:_diffrn_source.source']} })
    detector_technology: Optional[DetectorTechnologyEnum] = Field(default=None, description="""Generic detector technology type""", json_schema_extra = { "linkml_meta": {'alias': 'detector_technology',
         'comments': ['Use this for technology classification (e.g., '
                      'hybrid_photon_counting, ccd)',
                      'See detector_manufacturer and detector_model for specific '
                      'equipment details'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage'],
         'exact_mappings': ['nsls2:Detector', 'mmCIF:_diffrn_detector.type']} })
    detector_manufacturer: Optional[str] = Field(default=None, description="""Detector manufacturer (e.g., Dectris, Bruker, Rigaku, Rayonix)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_manufacturer',
         'comments': ['Examples: Dectris, Bruker, Rigaku, Rayonix, ADSC, MAR Research'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument'],
         'exact_mappings': ['mmCIF:_diffrn_detector.detector']} })
    detector_model: Optional[str] = Field(default=None, description="""Detector model (e.g., EIGER2 X 16M, PILATUS3 X 6M, PHOTON III)""", json_schema_extra = { "linkml_meta": {'alias': 'detector_model',
         'comments': ['Examples: EIGER2 X 16M, PILATUS3 X 6M, PHOTON III, '
                      'HyPix-6000HE'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage'],
         'exact_mappings': ['mmCIF:_diffrn_detector.pdbx_detector_model']} })
    energy_min: Optional[QuantityValue] = Field(default=None, description="""Minimum X-ray energy in keV""", json_schema_extra = { "linkml_meta": {'alias': 'energy_min', 'domain_of': ['XRayInstrument', 'BeamlineInstrument']} })
    energy_max: Optional[QuantityValue] = Field(default=None, description="""Maximum X-ray energy in keV""", json_schema_extra = { "linkml_meta": {'alias': 'energy_max', 'domain_of': ['XRayInstrument', 'BeamlineInstrument']} })
    beam_size_min: Optional[QuantityValue] = Field(default=None, description="""Minimum beam size in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'beam_size_min', 'domain_of': ['XRayInstrument']} })
    beam_size_max: Optional[QuantityValue] = Field(default=None, description="""Maximum beam size in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'beam_size_max', 'domain_of': ['XRayInstrument']} })
    flux_density: Optional[QuantityValue] = Field(default=None, description="""Photon flux density in photons/s/mm²""", json_schema_extra = { "linkml_meta": {'alias': 'flux_density',
         'domain_of': ['XRayInstrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_flux']} })
    monochromator_type: Optional[str] = Field(default=None, description="""Type of monochromator""", json_schema_extra = { "linkml_meta": {'alias': 'monochromator_type',
         'domain_of': ['XRayInstrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.monochromator']} })
    goniometer_type: Optional[str] = Field(default=None, description="""Type of goniometer""", json_schema_extra = { "linkml_meta": {'alias': 'goniometer_type',
         'domain_of': ['XRayInstrument'],
         'exact_mappings': ['mmCIF:_diffrn_measurement.device']} })
    crystal_cooling_capability: Optional[bool] = Field(default=None, description="""Crystal cooling system available""", json_schema_extra = { "linkml_meta": {'alias': 'crystal_cooling_capability', 'domain_of': ['XRayInstrument']} })
    instrument_type: Literal["XRayInstrument"] = Field(default="XRayInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class SANSDetector(AttributeGroup):
    """
    Description of a detector used in a SANS instrument
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    detector_name: Optional[str] = Field(default=None, description="""User-assigned detector name""", json_schema_extra = { "linkml_meta": {'alias': 'detector_name', 'domain_of': ['SANSDetector']} })
    detector_type: Optional[str] = Field(default=None, description="""Type of detector""", json_schema_extra = { "linkml_meta": {'alias': 'detector_type', 'domain_of': ['SANSDetector']} })
    detector_description: Optional[str] = Field(default=None, description="""Free-text description of the detector""", json_schema_extra = { "linkml_meta": {'alias': 'detector_description', 'domain_of': ['SANSDetector']} })
    pixel_size_x: Optional[QuantityValue] = Field(default=None, description="""Pixel size in x-direction""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_x', 'domain_of': ['SANSDetector', 'ExperimentRun']} })
    pixel_size_y: Optional[QuantityValue] = Field(default=None, description="""Pixel size in y-direction""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_y', 'domain_of': ['SANSDetector', 'ExperimentRun']} })
    sample_detector_distance: Optional[QuantityValue] = Field(default=None, description="""Distance from sample to detector""", json_schema_extra = { "linkml_meta": {'alias': 'sample_detector_distance', 'domain_of': ['SANSDetector']} })
    rotation_angle: Optional[QuantityValue] = Field(default=None, description="""Rotation angle of the detector""", json_schema_extra = { "linkml_meta": {'alias': 'rotation_angle', 'domain_of': ['SANSDetector']} })
    beam_trap_type: Optional[str] = Field(default=None, description="""Type of beam trap (if any)""", json_schema_extra = { "linkml_meta": {'alias': 'beam_trap_type', 'domain_of': ['SANSDetector']} })
    beam_trap_position_x: Optional[QuantityValue] = Field(default=None, description="""X coordinate of beam trap""", json_schema_extra = { "linkml_meta": {'alias': 'beam_trap_position_x', 'domain_of': ['SANSDetector']} })
    beam_trap_position_y: Optional[QuantityValue] = Field(default=None, description="""Y coordinate of beam trap""", json_schema_extra = { "linkml_meta": {'alias': 'beam_trap_position_y', 'domain_of': ['SANSDetector']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SANSSource(AttributeGroup):
    """
    Beam source parameters for a SANS instrument
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    source_type: Optional[str] = Field(default=None, description="""Type of source""", json_schema_extra = { "linkml_meta": {'alias': 'source_type',
         'domain_of': ['XRayInstrument',
                       'SANSSource',
                       'BeamlineInstrument',
                       'XRFImage']} })
    source_description: Optional[str] = Field(default=None, description="""Free-text description of the source""", json_schema_extra = { "linkml_meta": {'alias': 'source_description', 'domain_of': ['SANSSource']} })
    wavelength: Optional[QuantityValue] = Field(default=None, description="""Neutron wavelength""", json_schema_extra = { "linkml_meta": {'alias': 'wavelength', 'domain_of': ['SANSSource', 'ExperimentRun']} })
    wavelength_spread: Optional[QuantityValue] = Field(default=None, description="""Wavelength spread""", json_schema_extra = { "linkml_meta": {'alias': 'wavelength_spread', 'domain_of': ['SANSSource']} })
    wavelength_selection_method: Optional[str] = Field(default=None, description="""Method used to select wavelength""", json_schema_extra = { "linkml_meta": {'alias': 'wavelength_selection_method', 'domain_of': ['SANSSource']} })
    energy: Optional[QuantityValue] = Field(default=None, description="""Beam energy""", json_schema_extra = { "linkml_meta": {'alias': 'energy',
         'domain_of': ['SANSSource', 'ExperimentRun', 'DataCollectionStrategy']} })
    flux: Optional[QuantityValue] = Field(default=None, description="""Beam flux""", json_schema_extra = { "linkml_meta": {'alias': 'flux', 'domain_of': ['SANSSource', 'ExperimentRun', 'XRFImage']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SANSConfiguration(AttributeGroup):
    """
    Experimental configuration for a SANS instrument
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    q_min: Optional[QuantityValue] = Field(default=None, description="""Minimum q value""", json_schema_extra = { "linkml_meta": {'alias': 'q_min', 'domain_of': ['SANSConfiguration']} })
    q_max: Optional[QuantityValue] = Field(default=None, description="""Maximum q value""", json_schema_extra = { "linkml_meta": {'alias': 'q_max', 'domain_of': ['SANSConfiguration']} })
    number_of_guides: Optional[int] = Field(default=None, description="""Number of neutron guides""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_guides', 'domain_of': ['SANSConfiguration']} })
    attenuator: Optional[str] = Field(default=None, description="""Attenuator setting""", json_schema_extra = { "linkml_meta": {'alias': 'attenuator',
         'domain_of': ['SANSConfiguration', 'DataCollectionStrategy']} })
    source_aperature_diameter: Optional[QuantityValue] = Field(default=None, description="""Source aperture diameter""", json_schema_extra = { "linkml_meta": {'alias': 'source_aperature_diameter', 'domain_of': ['SANSConfiguration']} })
    sample_aperature_diameter: Optional[QuantityValue] = Field(default=None, description="""Sample aperture diameter""", json_schema_extra = { "linkml_meta": {'alias': 'sample_aperature_diameter', 'domain_of': ['SANSConfiguration']} })
    siwindow_to_main_distance: Optional[QuantityValue] = Field(default=None, description="""Silicon window to main instrument distance""", json_schema_extra = { "linkml_meta": {'alias': 'siwindow_to_main_distance', 'domain_of': ['SANSConfiguration']} })
    sample_ap_to_si_distance: Optional[QuantityValue] = Field(default=None, description="""Sample aperture to silicon window distance""", json_schema_extra = { "linkml_meta": {'alias': 'sample_ap_to_si_distance', 'domain_of': ['SANSConfiguration']} })
    sample_ap_to_main_distance: Optional[QuantityValue] = Field(default=None, description="""Sample aperture to main instrument distance""", json_schema_extra = { "linkml_meta": {'alias': 'sample_ap_to_main_distance', 'domain_of': ['SANSConfiguration']} })
    sample_ap_to_sample_distance: Optional[QuantityValue] = Field(default=None, description="""Sample aperture to sample distance""", json_schema_extra = { "linkml_meta": {'alias': 'sample_ap_to_sample_distance', 'domain_of': ['SANSConfiguration']} })
    source_ap_to_siwindow_distance: Optional[QuantityValue] = Field(default=None, description="""Source aperture to silicon window distance""", json_schema_extra = { "linkml_meta": {'alias': 'source_ap_to_siwindow_distance', 'domain_of': ['SANSConfiguration']} })
    source_ap_to_sample_ap_distance: Optional[QuantityValue] = Field(default=None, description="""Source aperture to sample aperture distance""", json_schema_extra = { "linkml_meta": {'alias': 'source_ap_to_sample_ap_distance', 'domain_of': ['SANSConfiguration']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SANSInstrument(Instrument):
    """
    Small-angle neutron scattering (SANS) instrument specifications
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    technique: Optional[TechniqueEnum] = Field(default='sans', description="""Primary technique (should always be sans for this class)""", json_schema_extra = { "linkml_meta": {'alias': 'technique',
         'domain_of': ['SANSInstrument', 'ExperimentRun'],
         'ifabsent': 'string(sans)'} })
    q_range_min: Optional[QuantityValue] = Field(default=None, description="""Minimum q value in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_min',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    q_range_max: Optional[QuantityValue] = Field(default=None, description="""Maximum q value in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_max',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    detectors: Optional[list[SANSDetector]] = Field(default=None, description="""List of detectors associated with the instrument""", json_schema_extra = { "linkml_meta": {'alias': 'detectors', 'domain_of': ['SANSInstrument']} })
    source: Optional[SANSSource] = Field(default=None, description="""Source parameters for the instrument""", json_schema_extra = { "linkml_meta": {'alias': 'source', 'domain_of': ['SANSInstrument']} })
    configuration: Optional[SANSConfiguration] = Field(default=None, description="""Optical/mechanical configuration details""", json_schema_extra = { "linkml_meta": {'alias': 'configuration', 'domain_of': ['SANSInstrument']} })
    environment: Optional[str] = Field(default=None, description="""Textual description of environmental conditions""", json_schema_extra = { "linkml_meta": {'alias': 'environment', 'domain_of': ['SANSInstrument']} })
    instrument_type: Literal["SANSInstrument"] = Field(default="SANSInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class NMRInstrument(Instrument):
    """
    An NMR spectrometer
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    field_strength: Optional[QuantityValue] = Field(default=None, description="""Magnetic field strength, as the proton frequency in MHz""", json_schema_extra = { "linkml_meta": {'alias': 'field_strength',
         'domain_of': ['NMRInstrument'],
         'exact_mappings': ['mmCIF:_pdbx_nmr_spectrometer.field_strength']} })
    spectrometer_type: Optional[str] = Field(default=None, description="""Spectrometer type as the source records it""", json_schema_extra = { "linkml_meta": {'alias': 'spectrometer_type',
         'domain_of': ['NMRInstrument'],
         'exact_mappings': ['mmCIF:_pdbx_nmr_spectrometer.type']} })
    instrument_type: Literal["NMRInstrument"] = Field(default="NMRInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class SAXSInstrument(Instrument):
    """
    SAXS/WAXS instrument specifications
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    q_range_min: Optional[QuantityValue] = Field(default=None, description="""Minimum q value in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_min',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    q_range_max: Optional[QuantityValue] = Field(default=None, description="""Maximum q value in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_max',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    detector_distance_min: Optional[QuantityValue] = Field(default=None, description="""Minimum detector distance in mm""", json_schema_extra = { "linkml_meta": {'alias': 'detector_distance_min', 'domain_of': ['SAXSInstrument']} })
    detector_distance_max: Optional[QuantityValue] = Field(default=None, description="""Maximum detector distance in mm""", json_schema_extra = { "linkml_meta": {'alias': 'detector_distance_max', 'domain_of': ['SAXSInstrument']} })
    sample_changer_capacity: Optional[QuantityValue] = Field(default=None, description="""Number of samples in automatic sample changer""", json_schema_extra = { "linkml_meta": {'alias': 'sample_changer_capacity',
         'domain_of': ['SAXSInstrument', 'BeamlineInstrument']} })
    temperature_control_range: Optional[str] = Field(default=None, description="""Temperature control range in Celsius""", json_schema_extra = { "linkml_meta": {'alias': 'temperature_control_range', 'domain_of': ['SAXSInstrument']} })
    instrument_type: Literal["SAXSInstrument"] = Field(default="SAXSInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class BeamlineInstrument(Instrument):
    """
    Multi-technique synchrotron beamline that supports multiple experimental methods
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Use for beamlines like SIBYLS that support both SAXS and '
                      'crystallography',
                      'For single-technique beamlines, use XRayInstrument, '
                      'SANSInstrument, or SAXSInstrument'],
         'from_schema': 'http://w3id.org/lambda/'})

    techniques_supported: list[TechniqueEnum] = Field(default=..., description="""Experimental techniques available at this beamline""", json_schema_extra = { "linkml_meta": {'alias': 'techniques_supported',
         'comments': ['List all techniques this beamline supports',
                      'Example: [saxs, xray_crystallography] for SIBYLS'],
         'domain_of': ['BeamlineInstrument']} })
    source_type: Optional[XRaySourceTypeEnum] = Field(default=None, description="""Type of X-ray source""", json_schema_extra = { "linkml_meta": {'alias': 'source_type',
         'domain_of': ['XRayInstrument',
                       'SANSSource',
                       'BeamlineInstrument',
                       'XRFImage']} })
    energy_min: Optional[QuantityValue] = Field(default=None, description="""Minimum X-ray energy in keV""", json_schema_extra = { "linkml_meta": {'alias': 'energy_min', 'domain_of': ['XRayInstrument', 'BeamlineInstrument']} })
    energy_max: Optional[QuantityValue] = Field(default=None, description="""Maximum X-ray energy in keV""", json_schema_extra = { "linkml_meta": {'alias': 'energy_max', 'domain_of': ['XRayInstrument', 'BeamlineInstrument']} })
    q_range_min: Optional[QuantityValue] = Field(default=None, description="""Minimum q value for SAXS in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_min',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    q_range_max: Optional[QuantityValue] = Field(default=None, description="""Maximum q value for SAXS in inverse Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'q_range_max',
         'domain_of': ['SANSInstrument', 'SAXSInstrument', 'BeamlineInstrument']} })
    sample_changer_capacity: Optional[QuantityValue] = Field(default=None, description="""Automatic sample changer capacity""", json_schema_extra = { "linkml_meta": {'alias': 'sample_changer_capacity',
         'domain_of': ['SAXSInstrument', 'BeamlineInstrument']} })
    mail_in_service: Optional[bool] = Field(default=None, description="""Whether mail-in sample service is available""", json_schema_extra = { "linkml_meta": {'alias': 'mail_in_service', 'domain_of': ['BeamlineInstrument']} })
    website: Optional[str] = Field(default=None, description="""Beamline website URL""", json_schema_extra = { "linkml_meta": {'alias': 'website', 'domain_of': ['Organization', 'BeamlineInstrument']} })
    lims_system: Optional[LIMSSystemEnum] = Field(default=None, description="""Laboratory Information Management System used at this beamline""", json_schema_extra = { "linkml_meta": {'alias': 'lims_system', 'domain_of': ['BeamlineInstrument']} })
    daq_system: Optional[DataAcquisitionSystemEnum] = Field(default=None, description="""Data acquisition system used for experiment orchestration""", json_schema_extra = { "linkml_meta": {'alias': 'daq_system', 'domain_of': ['BeamlineInstrument', 'ExperimentRun']} })
    control_system: Optional[ControlSystemEnum] = Field(default=None, description="""Low-level control system for device communication""", json_schema_extra = { "linkml_meta": {'alias': 'control_system', 'domain_of': ['BeamlineInstrument']} })
    instrument_type: Literal["BeamlineInstrument"] = Field(default="BeamlineInstrument", description="""Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_type',
         'comments': ['Write it whenever an instrument record uses fields of an '
                      'Instrument subclass, e.g. `instrument_type: CryoEMInstrument` '
                      'for an instrument with `cs` or `detector_model`. A record '
                      'without it loads as a plain Instrument, and the Python loader '
                      'then rejects the subclass fields.',
                      'Code that builds an instrument object need not set it: the '
                      'generated classes fill it in from the class.',
                      'Defined here rather than as an Instrument attribute because '
                      "LinkML's Python generator mishandles a type designator declared "
                      'as an attribute: it emits a stray `unknown_instrument_type` '
                      'assignment, and the RDF dumper then fails (linkml/linkml#2107, '
                      '#3663; still present in linkml 1.12.1).',
                      'The value is the class name, not a CURIE: a `uriorcurie` '
                      'designator does not round-trip between the Pydantic and Python '
                      'generators (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Instrument']} })
    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    instrument_code: str = Field(default=..., description="""Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_code', 'domain_of': ['Instrument']} })
    instrument_registry_id: Optional[BeamlineEnum] = Field(default=None, description="""Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_registry_id',
         'any_of': [{'range': 'BeamlineEnum'}],
         'comments': ['Use this to link an instrument record to a known, validated '
                      'registry entry, enabling schema-level validation against typos',
                      'instrument_code is a free-text local label; '
                      'instrument_registry_id is the schema-level controlled identity',
                      'beamline_id captures the facility-local string ID (e.g., '
                      "'19-ID'); instrument_registry_id captures the enum identity "
                      '(e.g., APS_SBCCAT_19ID)',
                      'Distinct from the instrument_id foreign-key slot used in '
                      'association tables, which references an Instrument object'],
         'domain_of': ['Instrument']} })
    instrument_category: Optional[InstrumentCategoryEnum] = Field(default=None, description="""Category distinguishing beamlines from laboratory equipment""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_category',
         'comments': ['Use SYNCHROTRON_BEAMLINE for synchrotron beamlines',
                      'Use ELECTRON_MICROSCOPE for cryo-EM instruments'],
         'domain_of': ['Instrument']} })
    facility_name: Optional[FacilityEnum] = Field(default=None, description="""Name of the research facility where the instrument is located""", json_schema_extra = { "linkml_meta": {'alias': 'facility_name',
         'comments': ['Select from the standardized list of major synchrotron '
                      'facilities',
                      'Leave empty for laboratory-based instruments'],
         'domain_of': ['Instrument']} })
    facility_ror: Optional[str] = Field(default=None, description="""Research Organization Registry (ROR) identifier for the facility""", json_schema_extra = { "linkml_meta": {'alias': 'facility_ror',
         'comments': ['Persistent identifier for the facility organization',
                      'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National '
                      'Laboratory)',
                      'Retained for sources that publish only a ROR. Where the '
                      'facility is described as an entity, prefer '
                      'facility_organization_id, which reaches its parent institution, '
                      'type and location rather than just its identifier.'],
         'domain_of': ['Instrument']} })
    facility_organization_id: Optional[str] = Field(default=None, description="""The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.""", json_schema_extra = { "linkml_meta": {'alias': 'facility_organization_id', 'domain_of': ['Instrument']} })
    beamline_id: Optional[str] = Field(default=None, description="""Beamline identifier at synchrotron/neutron facility""", json_schema_extra = { "linkml_meta": {'alias': 'beamline_id',
         'comments': ['Use facility-specific naming convention',
                      "Examples: '12.3.1' (ALS), '17-ID-1' (NSLS-II), 'I04' (Diamond)",
                      'For a validated controlled-vocabulary identity, also set '
                      'instrument_registry_id (e.g., APS_SBCCAT_19ID)'],
         'domain_of': ['Instrument'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_synchrotron_beamline',
                            'nsls2:Beamline',
                            'ispyb:BLSession.beamLineName']} })
    manufacturer: Optional[str] = Field(default=None, description="""Instrument manufacturer""", json_schema_extra = { "linkml_meta": {'alias': 'manufacturer', 'domain_of': ['Instrument']} })
    model: Optional[str] = Field(default=None, description="""Instrument model""", json_schema_extra = { "linkml_meta": {'alias': 'model', 'domain_of': ['Instrument']} })
    installation_date: Optional[str] = Field(default=None, description="""Date of instrument installation""", json_schema_extra = { "linkml_meta": {'alias': 'installation_date', 'domain_of': ['Instrument']} })
    current_status: Optional[InstrumentStatusEnum] = Field(default=None, description="""Current operational status""", json_schema_extra = { "linkml_meta": {'alias': 'current_status', 'domain_of': ['Instrument']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('facility_ror')
    def pattern_facility_ror(cls, v):
        pattern=re.compile(r"^https://ror\.org/\w+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid facility_ror format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid facility_ror format: {v}"
            raise ValueError(err_msg)
        return v


class ExperimentRun(NamedThing):
    """
    An experimental data collection session
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_dataset_list', 'IHMCIF:_ihm_dataset_group']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    experiment_code: str = Field(default=..., description="""Human-friendly laboratory or facility identifier for the experiment (e.g., 'SIBYLS-2024-02-01-hetBGL', 'CRYOEM-RUN-240815-001'). Used for local tracking and cross-referencing within laboratory systems.""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_code', 'domain_of': ['ExperimentRun']} })
    experiment_date: Optional[str] = Field(default=None, description="""Date of the experiment""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_date', 'domain_of': ['ExperimentRun']} })
    operator_id: Optional[str] = Field(default=None, description="""Identifier or name of the person who performed the experiment data collection (e.g., 'jsmith', 'John Smith', or personnel ID)""", json_schema_extra = { "linkml_meta": {'alias': 'operator_id',
         'comments': ['Free text, and retained for sources that publish only a bare '
                      'operator string. Where the person can be resolved, prefer a '
                      'Person record linked by ExperimentPersonAssociation with role '
                      "'operator' - that is what carries an ORCID and survives a name "
                      'change.'],
         'domain_of': ['SamplePreparation', 'ExperimentRun']} })
    technique: TechniqueEnum = Field(default=..., description="""Technique used for data collection""", json_schema_extra = { "linkml_meta": {'alias': 'technique',
         'domain_of': ['SANSInstrument', 'ExperimentRun'],
         'related_mappings': ['IHMCIF:_ihm_dataset_list.data_type']} })
    experimental_method: Optional[ExperimentalMethodEnum] = Field(default=None, description="""Specific experimental method for structure determination (particularly for diffraction techniques)""", json_schema_extra = { "linkml_meta": {'alias': 'experimental_method',
         'domain_of': ['BiophysicalProperty', 'ExperimentRun']} })
    experimental_conditions: Optional[ExperimentalConditions] = Field(default=None, description="""Environmental and experimental conditions""", json_schema_extra = { "linkml_meta": {'alias': 'experimental_conditions', 'domain_of': ['ExperimentRun']} })
    data_collection_strategy: Optional[DataCollectionStrategy] = Field(default=None, description="""Strategy for data collection""", json_schema_extra = { "linkml_meta": {'alias': 'data_collection_strategy', 'domain_of': ['ExperimentRun']} })
    quality_metrics: Optional[QualityMetrics] = Field(default=None, description="""Quality metrics for the experiment""", json_schema_extra = { "linkml_meta": {'alias': 'quality_metrics', 'domain_of': ['Sample', 'ExperimentRun']} })
    raw_data_location: Optional[str] = Field(default=None, description="""Location of raw data files""", json_schema_extra = { "linkml_meta": {'alias': 'raw_data_location', 'domain_of': ['ExperimentRun']} })
    processing_status: Optional[ProcessingStatusEnum] = Field(default=None, description="""Current processing status""", json_schema_extra = { "linkml_meta": {'alias': 'processing_status', 'domain_of': ['ExperimentRun']} })
    daq_system: Optional[DataAcquisitionSystemEnum] = Field(default=None, description="""Data acquisition system used to collect this experiment""", json_schema_extra = { "linkml_meta": {'alias': 'daq_system', 'domain_of': ['BeamlineInstrument', 'ExperimentRun']} })
    accelerating_voltage: Optional[QuantityValue] = Field(default=None, description="""Accelerating voltage used for this session, typically specified in kV. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accelerating_voltage',
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.accelerating_voltage']} })
    cs: Optional[QuantityValue] = Field(default=None, description="""Nominal spherical aberration (Cs) of the objective lens in effect for this session, typically specified in millimeters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'cs',
         'comments': ['Fixed for a given microscope, but recorded per imaging session '
                      'by mmCIF and by facility acquisition sheets, and needed with '
                      "the run's data for CTF estimation."],
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.nominal_cs']} })
    magnification: Optional[QuantityValue] = Field(default=None, description="""Magnification used during data collection""", json_schema_extra = { "linkml_meta": {'alias': 'magnification',
         'domain_of': ['ExperimentRun', 'OpticalImage'],
         'exact_mappings': ['mmCIF:_em_imaging.nominal_magnification']} })
    nominal_pixel_size: Optional[QuantityValue] = Field(default=None, description="""Nominal pixel size at the specimen for the chosen magnification and binning, as set at the microscope, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'nominal_pixel_size',
         'comments': ['Use calibrated_pixel_size for the value measured against a '
                      'standard; the two commonly differ by a fraction of a percent.'],
         'domain_of': ['ExperimentRun']} })
    calibrated_pixel_size: Optional[QuantityValue] = Field(default=None, description="""Calibrated pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'calibrated_pixel_size',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_image_recording.calibrated_pixel_size']} })
    camera_binning: Optional[QuantityValue] = Field(default=None, description="""Camera binning factor. This must be a positive float value (e.g., 1, 1.5, 2, 3).""", json_schema_extra = { "linkml_meta": {'alias': 'camera_binning', 'domain_of': ['ExperimentRun']} })
    exposure_time_per_frame: Optional[QuantityValue] = Field(default=None, description="""Exposure time per frame, typically specified in milliseconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time_per_frame',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_image_recording.average_exposure_time']} })
    frames_per_movie: Optional[QuantityValue] = Field(default=None, description="""Number of frames per movie""", json_schema_extra = { "linkml_meta": {'alias': 'frames_per_movie',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_image_recording.num_frames_per_image']} })
    total_exposure_time: Optional[QuantityValue] = Field(default=None, description="""Total exposure time. Data providers may specify alternative units (e.g., seconds, milliseconds) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_exposure_time', 'domain_of': ['ExperimentRun']} })
    total_dose: Optional[QuantityValue] = Field(default=None, description="""Total electron dose, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_dose',
         'comments': ['For a run described with TiltSeries rows, record each tilt '
                      "series's total dose on TiltSeries.acquisition. If the run has "
                      'one tilt series and this is also set here, the two must agree; '
                      'with several, this is not a per-series value.'],
         'domain_of': ['ExperimentRun',
                       'TiltSeriesAcquisition',
                       'DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_em_image_recording.avg_electron_dose_per_image']} })
    dose_rate: Optional[QuantityValue] = Field(default=None, description="""Dose rate, typically specified in e-/pixel/s or e-/Angstrom^2/s. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dose_rate', 'domain_of': ['ExperimentRun']} })
    spot_size: Optional[QuantityValue] = Field(default=None, description="""Condenser spot size setting used for this session (a dimensionless index on the microscope, e.g. 4)""", json_schema_extra = { "linkml_meta": {'alias': 'spot_size', 'domain_of': ['ExperimentRun']} })
    c2_aperture: Optional[QuantityValue] = Field(default=None, description="""C2 condenser aperture diameter used for this session, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'c2_aperture',
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.c2_aperture_diameter']} })
    beam_diameter: Optional[QuantityValue] = Field(default=None, description="""Illuminated beam diameter at the specimen used for this session, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_diameter', 'domain_of': ['ExperimentRun']} })
    energy_filter_slit_width: Optional[QuantityValue] = Field(default=None, description="""Energy filter slit width used for this session, typically specified in eV. Omit when no energy filter was used. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'energy_filter_slit_width',
         'domain_of': ['CryoEMInstrument', 'ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging_optics.energyfilter_slit_width']} })
    phase_plate_used: Optional[bool] = Field(default=None, description="""Whether a phase plate was in the beam path for this session""", json_schema_extra = { "linkml_meta": {'alias': 'phase_plate_used', 'domain_of': ['ExperimentRun']} })
    defocus_target: Optional[QuantityValue] = Field(default=None, description="""Target defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_target', 'domain_of': ['ExperimentRun']} })
    defocus_range_min: Optional[QuantityValue] = Field(default=None, description="""Minimum defocus range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_range_min',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.nominal_defocus_min']} })
    defocus_range_max: Optional[QuantityValue] = Field(default=None, description="""Maximum defocus range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_range_max',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['mmCIF:_em_imaging.nominal_defocus_max']} })
    defocus_range_increment: Optional[QuantityValue] = Field(default=None, description="""Defocus range increment, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_range_increment', 'domain_of': ['ExperimentRun']} })
    astigmatism_target: Optional[QuantityValue] = Field(default=None, description="""Target astigmatism, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism_target', 'domain_of': ['ExperimentRun']} })
    coma: Optional[QuantityValue] = Field(default=None, description="""Coma aberration, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'coma', 'domain_of': ['ExperimentRun']} })
    stage_tilt: Optional[QuantityValue] = Field(default=None, description="""Fixed stage tilt angle for a single-orientation acquisition, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'stage_tilt',
         'comments': ['For a tilt series, use tilt_angle_min, tilt_angle_max, and '
                      'tilt_angle_increment rather than this slot.'],
         'domain_of': ['ExperimentRun']} })
    tilting_scheme: Optional[TiltingSchemeEnum] = Field(default=None, description="""Stage tilting scheme used during data collection. Use `none` for untilted acquisitions such as single-particle collection; the other values describe tomographic and continuous-rotation (MicroED) collection.""", json_schema_extra = { "linkml_meta": {'alias': 'tilting_scheme',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    tilt_angle_min: Optional[QuantityValue] = Field(default=None, description="""Lowest (most negative) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_min',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_imaging.tilt_angle_min',
                            'mmCIF:_em_tomography.axis1_min_angle']} })
    tilt_angle_max: Optional[QuantityValue] = Field(default=None, description="""Highest (most positive) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_max',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_imaging.tilt_angle_max',
                            'mmCIF:_em_tomography.axis1_max_angle']} })
    tilt_angle_increment: Optional[QuantityValue] = Field(default=None, description="""Tilt angle increment between successive tilt steps. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_increment',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_tomography.axis1_angle_increment']} })
    tilt_axis_angle: Optional[QuantityValue] = Field(default=None, description="""In-plane azimuth of the tilt axis relative to the detector x-axis, typically specified in degrees. Required for tilt series alignment and reconstruction.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_axis_angle',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    number_of_tilt_images: Optional[QuantityValue] = Field(default=None, description="""Number of images collected in the tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_tilt_images',
         'comments': ['For a symmetric series this is usually (tilt_angle_max - '
                      'tilt_angle_min) / tilt_angle_increment + 1, but record the '
                      'actual count since tilts are often skipped or discarded.',
                      'For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    dose_per_tilt: Optional[QuantityValue] = Field(default=None, description="""Electron dose applied at each tilt step, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dose_per_tilt',
         'close_mappings': ['mmCIF:_em_image_recording.avg_electron_dose_per_image'],
         'comments': ['Use total_dose for the accumulated dose across the whole tilt '
                      'series.',
                      'For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    dual_tilt_axis_rotation: Optional[QuantityValue] = Field(default=None, description="""Rotation between the two tilt axes in a dual-axis tomography acquisition, typically specified in degrees. Omit for the far more common single-axis case.""", json_schema_extra = { "linkml_meta": {'alias': 'dual_tilt_axis_rotation',
         'comments': ['For a run described with TiltSeries rows, record this on '
                      'TiltSeries.acquisition instead. If the run has one tilt series '
                      'and this is also set here, the two must agree; with several '
                      'tilt series, leave it unset here.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_tomography.dual_tilt_axis_rotation']} })
    fiducial_size: Optional[QuantityValue] = Field(default=None, description="""Size of fiducial markers used for tomographic alignment. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'fiducial_size', 'domain_of': ['ExperimentRun']} })
    rotation_rate: Optional[QuantityValue] = Field(default=None, description="""Continuous rotation rate during data collection (e.g., for MicroED). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'rotation_rate',
         'comments': ['For the extent of a continuous-rotation sweep, use the '
                      'rotation-method slots shared with the diffraction techniques: '
                      'start_angle, sweep_start, sweep_end, total_rotation, and '
                      'oscillation_angle.'],
         'domain_of': ['ExperimentRun']} })
    camera_length: Optional[QuantityValue] = Field(default=None, description="""Camera length for electron diffraction (e.g., MicroED). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'camera_length', 'domain_of': ['ExperimentRun']} })
    frames_per_second: Optional[QuantityValue] = Field(default=None, description="""Frame acquisition rate. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'frames_per_second', 'domain_of': ['ExperimentRun']} })
    autoloader_slot: Optional[str] = Field(default=None, description="""Autoloader slot identifier""", json_schema_extra = { "linkml_meta": {'alias': 'autoloader_slot', 'domain_of': ['ExperimentRun']} })
    shots_per_hole: Optional[QuantityValue] = Field(default=None, description="""Number of shots taken per hole""", json_schema_extra = { "linkml_meta": {'alias': 'shots_per_hole', 'domain_of': ['ExperimentRun']} })
    holes_per_group: Optional[QuantityValue] = Field(default=None, description="""Number of holes per group. Data providers may include unit information in the QuantityValue if needed.""", json_schema_extra = { "linkml_meta": {'alias': 'holes_per_group', 'domain_of': ['ExperimentRun']} })
    acquisition_software: Optional[str] = Field(default=None, description="""Acquisition software used (e.g., SerialEM, EPU, Leginon)""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_software',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['cdp:Tiltseries.data_acquisition_software']} })
    acquisition_software_version: Optional[str] = Field(default=None, description="""Version of acquisition software""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_software_version', 'domain_of': ['ExperimentRun']} })
    detector: Optional[str] = Field(default=None, description="""Run-specific detector identifier or detector component used for data collection. Use this when a beamline/instrument can operate with multiple or swappable detectors and the detector identity is specific to this ExperimentRun.""", json_schema_extra = { "linkml_meta": {'alias': 'detector',
         'aliases': ['detector_id', 'detector_name'],
         'comments': ['This is optional and distinct from Instrument-level detector '
                      'model/manufacturer metadata.',
                      'Use ExperimentInstrumentAssociation with role=detector when the '
                      'detector is modeled as a separate Instrument record.'],
         'domain_of': ['ExperimentRun']} })
    wavelength: Optional[QuantityValue] = Field(default=None, description="""X-ray wavelength, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wavelength',
         'aliases': ['wavelength_a'],
         'domain_of': ['SANSSource', 'ExperimentRun'],
         'exact_mappings': ['nsls2:Wavelength',
                            'imgCIF:_diffrn_radiation_wavelength.wavelength',
                            'mmCIF:_diffrn_radiation_wavelength.wavelength',
                            'ispyb:DataCollection.wavelength']} })
    energy: Optional[QuantityValue] = Field(default=None, description="""X-ray beam energy for this run. Data providers may specify eV, keV, or another appropriate energy unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'energy',
         'aliases': ['beam_energy'],
         'domain_of': ['SANSSource', 'ExperimentRun', 'DataCollectionStrategy'],
         'exact_mappings': ['nsls2:Energy', 'ispyb:DataCollection.energy']} })
    oscillation_angle: Optional[QuantityValue] = Field(default=None, description="""Oscillation angle per image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'oscillation_angle',
         'aliases': ['oscillation_width', 'oscillation_per_image_deg'],
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Angle_increment',
                            'imgCIF:_diffrn_scan_axis.angle_increment',
                            'mmCIF:_diffrn_scan.angle_increment',
                            'ispyb:DataCollection.axisRange']} })
    start_angle: Optional[QuantityValue] = Field(default=None, description="""Starting rotation angle, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'start_angle',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Start_angle',
                            'imgCIF:_diffrn_scan_axis.angle_start',
                            'ispyb:DataCollection.axisStart']} })
    sweep_start: Optional[QuantityValue] = Field(default=None, description="""Starting angle of an X-ray oscillation sweep, typically specified in degrees. For multi-sweep collections, use the value for this run or acquisition segment.""", json_schema_extra = { "linkml_meta": {'alias': 'sweep_start',
         'domain_of': ['ExperimentRun', 'DataCollectionStrategy'],
         'exact_mappings': ['imgCIF:_diffrn_scan_axis.angle_start',
                            'ispyb:DataCollection.axisStart']} })
    sweep_end: Optional[QuantityValue] = Field(default=None, description="""Ending angle of an X-ray oscillation sweep, typically specified in degrees.""", json_schema_extra = { "linkml_meta": {'alias': 'sweep_end', 'domain_of': ['ExperimentRun', 'DataCollectionStrategy']} })
    number_of_images: Optional[QuantityValue] = Field(default=None, description="""Total number of diffraction images collected""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_images', 'domain_of': ['ExperimentRun']} })
    beam_center_x: Optional[QuantityValue] = Field(default=None, description="""Beam center X coordinate, typically specified in pixels ([px]). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_x',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Beam_xy_x',
                            'imgCIF:_diffrn_detector.beam_centre_x',
                            'mmCIF:_diffrn_detector.beam_center_x',
                            'ispyb:DataCollection.xBeam']} })
    beam_center_y: Optional[QuantityValue] = Field(default=None, description="""Beam center Y coordinate, typically specified in pixels ([px]). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_y',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Beam_xy_y',
                            'imgCIF:_diffrn_detector.beam_centre_y',
                            'mmCIF:_diffrn_detector.beam_center_y',
                            'ispyb:DataCollection.yBeam']} })
    beam_center_pixels: Optional[BeamCenterPixels] = Field(default=None, description="""Combined beam center pixel coordinates as reported by systems such as NSLS-II AMX. Use beam_center_x and beam_center_y when coordinates are represented as separate run-level values.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_pixels',
         'aliases': ['beam_center'],
         'domain_of': ['ExperimentRun', 'DataCollectionStrategy']} })
    detector_distance: Optional[QuantityValue] = Field(default=None, description="""Distance from sample to detector, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'detector_distance',
         'aliases': ['detector_distance_mm'],
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Detector_distance',
                            'imgCIF:_diffrn_measurement.sample_detector_distance',
                            'mmCIF:_diffrn_detector.distance',
                            'ispyb:DataCollection.detectorDistance']} })
    pixel_size_x: Optional[QuantityValue] = Field(default=None, description="""Pixel size X dimension, typically specified in micrometers (µm). Data providers may specify alternative units (e.g., Angstroms) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_x',
         'comments': ['imgCIF: _array_element_size.size[1]'],
         'domain_of': ['SANSDetector', 'ExperimentRun'],
         'exact_mappings': ['nsls2:Pixel_size_x', 'imgCIF:_array_element_size.size']} })
    pixel_size_y: Optional[QuantityValue] = Field(default=None, description="""Pixel size Y dimension, typically specified in micrometers (µm). Data providers may specify alternative units (e.g., Angstroms) by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_y',
         'comments': ['imgCIF: _array_element_size.size[2]'],
         'domain_of': ['SANSDetector', 'ExperimentRun'],
         'exact_mappings': ['nsls2:Pixel_size_y', 'imgCIF:_array_element_size.size']} })
    total_rotation: Optional[QuantityValue] = Field(default=None, description="""Total rotation range collected, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_rotation',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['nsls2:Total_rotation_deg',
                            'imgCIF:_diffrn_scan_axis.angle_range']} })
    transmission: Optional[QuantityValue] = Field(default=None, description="""X-ray beam transmission as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'transmission',
         'aliases': ['attenuation', 'transmission_percent'],
         'comments': ['Percentage of full beam intensity used'],
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.transmission']} })
    flux: Optional[QuantityValue] = Field(default=None, description="""Photon flux at sample position, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'flux',
         'comments': ['Measured or calculated photon flux'],
         'domain_of': ['SANSSource', 'ExperimentRun', 'XRFImage'],
         'exact_mappings': ['ispyb:DataCollection.flux']} })
    flux_end: Optional[QuantityValue] = Field(default=None, description="""Photon flux at end of data collection, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'flux_end',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.flux_end']} })
    slit_gap_horizontal: Optional[QuantityValue] = Field(default=None, description="""Horizontal slit gap aperture, typically specified in micrometers (µm). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'slit_gap_horizontal',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.slitGapHorizontal']} })
    slit_gap_vertical: Optional[QuantityValue] = Field(default=None, description="""Vertical slit gap aperture, typically specified in micrometers (µm). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'slit_gap_vertical',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.slitGapVertical']} })
    undulator_gap: Optional[QuantityValue] = Field(default=None, description="""Undulator gap setting, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue. Primary undulator gap for beamlines with insertion devices.""", json_schema_extra = { "linkml_meta": {'alias': 'undulator_gap',
         'comments': ['Primary undulator gap for beamlines with insertion devices'],
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.undulatorGap1']} })
    synchrotron_mode: Optional[str] = Field(default=None, description="""Synchrotron storage ring fill mode""", json_schema_extra = { "linkml_meta": {'alias': 'synchrotron_mode',
         'comments': ["e.g., 'Top-up', 'Decay', 'Hybrid'"],
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.synchrotronMode']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time per image, typically specified in seconds (s). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy'],
         'exact_mappings': ['nsls2:Exposure_time', 'ispyb:DataCollection.exposureTime']} })
    start_time: Optional[str] = Field(default=None, description="""Data collection start timestamp""", json_schema_extra = { "linkml_meta": {'alias': 'start_time',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.startTime']} })
    end_time: Optional[str] = Field(default=None, description="""Data collection end timestamp""", json_schema_extra = { "linkml_meta": {'alias': 'end_time',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.endTime']} })
    resolution: Optional[QuantityValue] = Field(default=None, description="""Resolution at edge of detector, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution',
         'domain_of': ['ExperimentRun', 'QualityMetrics'],
         'exact_mappings': ['ispyb:DataCollection.resolution']} })
    resolution_at_corner: Optional[QuantityValue] = Field(default=None, description="""Resolution at corner of detector, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_at_corner',
         'domain_of': ['ExperimentRun'],
         'exact_mappings': ['ispyb:DataCollection.resolutionAtCorner']} })
    ispyb_data_collection_id: Optional[QuantityValue] = Field(default=None, description="""ISPyB DataCollection.dataCollectionId for traceability""", json_schema_extra = { "linkml_meta": {'alias': 'ispyb_data_collection_id', 'domain_of': ['ExperimentRun']} })
    ispyb_session_id: Optional[QuantityValue] = Field(default=None, description="""ISPyB BLSession.sessionId""", json_schema_extra = { "linkml_meta": {'alias': 'ispyb_session_id', 'domain_of': ['ExperimentRun']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class WorkflowRun(NamedThing):
    """
    A computational processing workflow execution
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['IHMCIF:_ihm_modeling_protocol',
                            'IHMCIF:_ihm_modeling_protocol_details'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_modeling_post_process']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    workflow_code: str = Field(default=..., description="""Human-friendly identifier for the computational workflow run (e.g., 'MOTION-CORR-RUN-001', 'RELION-REFINE-240815'). Used for tracking processing pipelines and computational provenance.""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_code', 'domain_of': ['WorkflowRun']} })
    workflow_type: WorkflowTypeEnum = Field(default=..., description="""Type of processing workflow""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_type',
         'domain_of': ['WorkflowRun'],
         'related_mappings': ['IHMCIF:_ihm_modeling_protocol_details.step_method']} })
    processing_level: Optional[QuantityValue] = Field(default=None, description="""Processing level (0=raw, 1=corrected, 2=derived, 3=model)""", json_schema_extra = { "linkml_meta": {'alias': 'processing_level', 'domain_of': ['WorkflowRun']} })
    software_name: str = Field(default=..., description="""Software used for processing""", json_schema_extra = { "linkml_meta": {'alias': 'software_name',
         'domain_of': ['WorkflowRun', 'TiltSeriesAlignment', 'SpatialAnnotation'],
         'related_mappings': ['IHMCIF:_ihm_modeling_protocol_details.software_id']} })
    software_version: Optional[str] = Field(default=None, description="""Software version""", json_schema_extra = { "linkml_meta": {'alias': 'software_version', 'domain_of': ['WorkflowRun']} })
    additional_software: Optional[str] = Field(default=None, description="""Additional software used in pipeline""", json_schema_extra = { "linkml_meta": {'alias': 'additional_software', 'domain_of': ['WorkflowRun']} })
    processing_parameters: Optional[str] = Field(default=None, description="""Parameters used in processing""", json_schema_extra = { "linkml_meta": {'alias': 'processing_parameters',
         'domain_of': ['WorkflowRun'],
         'related_mappings': ['IHMCIF:_ihm_modeling_protocol_details.description']} })
    parameters_file_path: Optional[str] = Field(default=None, description="""Path to parameters file or text of key parameters""", json_schema_extra = { "linkml_meta": {'alias': 'parameters_file_path',
         'domain_of': ['WorkflowRun'],
         'related_mappings': ['IHMCIF:_ihm_modeling_protocol_details.script_file_id',
                              'IHMCIF:_ihm_external_files.file_path']} })
    indexer_module: Optional[str] = Field(default=None, description="""Indexing module used (e.g., MOSFLM, XDS)""", json_schema_extra = { "linkml_meta": {'alias': 'indexer_module', 'domain_of': ['WorkflowRun']} })
    integrator_module: Optional[str] = Field(default=None, description="""Integration module used""", json_schema_extra = { "linkml_meta": {'alias': 'integrator_module', 'domain_of': ['WorkflowRun']} })
    scaler_module: Optional[str] = Field(default=None, description="""Scaling module used (e.g., AIMLESS, SCALA)""", json_schema_extra = { "linkml_meta": {'alias': 'scaler_module', 'domain_of': ['WorkflowRun']} })
    outlier_rejection_method: Optional[str] = Field(default=None, description="""Method for rejecting outlier reflections""", json_schema_extra = { "linkml_meta": {'alias': 'outlier_rejection_method', 'domain_of': ['WorkflowRun']} })
    phasing_method: Optional[PhasingMethodEnum] = Field(default=None, description="""Phasing method used for X-ray crystallography structure determination""", json_schema_extra = { "linkml_meta": {'alias': 'phasing_method', 'domain_of': ['WorkflowRun']} })
    search_model_pdb_id: Optional[str] = Field(default=None, description="""PDB ID of search model for molecular replacement""", json_schema_extra = { "linkml_meta": {'alias': 'search_model_pdb_id', 'domain_of': ['WorkflowRun']} })
    tls_used: Optional[bool] = Field(default=None, description="""Whether TLS (Translation/Libration/Screw) refinement was used""", json_schema_extra = { "linkml_meta": {'alias': 'tls_used', 'domain_of': ['WorkflowRun']} })
    ncs_used: Optional[bool] = Field(default=None, description="""Whether Non-Crystallographic Symmetry restraints were used""", json_schema_extra = { "linkml_meta": {'alias': 'ncs_used', 'domain_of': ['WorkflowRun']} })
    restraints_other: Optional[str] = Field(default=None, description="""Other restraints applied during refinement""", json_schema_extra = { "linkml_meta": {'alias': 'restraints_other', 'domain_of': ['WorkflowRun']} })
    ligands_cofactors: Optional[str] = Field(default=None, description="""Ligands or cofactors modeled in the structure""", json_schema_extra = { "linkml_meta": {'alias': 'ligands_cofactors', 'domain_of': ['WorkflowRun']} })
    number_of_waters: Optional[QuantityValue] = Field(default=None, description="""Number of water molecules modeled""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_waters', 'domain_of': ['WorkflowRun']} })
    refinement_resolution_a: Optional[QuantityValue] = Field(default=None, description="""Resolution cutoff used for refinement in Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'refinement_resolution_a', 'domain_of': ['WorkflowRun']} })
    deposited_to_pdb: Optional[bool] = Field(default=None, description="""Whether structure was deposited to PDB""", json_schema_extra = { "linkml_meta": {'alias': 'deposited_to_pdb', 'domain_of': ['WorkflowRun']} })
    pdb_id: Optional[str] = Field(default=None, description="""PDB accession code if deposited""", json_schema_extra = { "linkml_meta": {'alias': 'pdb_id', 'domain_of': ['WorkflowRun']} })
    validation_report_path: Optional[str] = Field(default=None, description="""Path to validation report""", json_schema_extra = { "linkml_meta": {'alias': 'validation_report_path', 'domain_of': ['WorkflowRun']} })
    space_group: Optional[str] = Field(default=None, description="""Crystallographic space group""", json_schema_extra = { "linkml_meta": {'alias': 'space_group',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Space_Group',
                            'mmCIF:_symmetry.space_group_name_H-M',
                            'ispyb:AutoProcScaling.spaceGroup']} })
    unit_cell_a: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter a, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_a',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_a', 'mmCIF:_cell.length_a']} })
    unit_cell_b: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter b, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_b',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_b', 'mmCIF:_cell.length_b']} })
    unit_cell_c: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter c, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_c',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_c', 'mmCIF:_cell.length_c']} })
    unit_cell_alpha: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle alpha, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_alpha',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_alpha', 'mmCIF:_cell.angle_alpha']} })
    unit_cell_beta: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle beta, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_beta',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_beta', 'mmCIF:_cell.angle_beta']} })
    unit_cell_gamma: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle gamma, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_gamma',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['nsls2:Unit_Cell_gamma', 'mmCIF:_cell.angle_gamma']} })
    resolution_high: Optional[QuantityValue] = Field(default=None, description="""High resolution limit, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_high',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['nsls2:Resolution_High_A',
                            'mmCIF:_reflns.d_resolution_high',
                            'ispyb:AutoProcScalingStatistics.resolutionLimitHigh']} })
    resolution_low: Optional[QuantityValue] = Field(default=None, description="""Low resolution limit, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_low',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['nsls2:Resolution_Low_A',
                            'mmCIF:_reflns.d_resolution_low',
                            'ispyb:AutoProcScalingStatistics.resolutionLimitLow']} })
    rmerge: Optional[QuantityValue] = Field(default=None, description="""Rmerge - merge R-factor""", json_schema_extra = { "linkml_meta": {'alias': 'rmerge', 'domain_of': ['WorkflowRun', 'ResolutionShell']} })
    rpim: Optional[QuantityValue] = Field(default=None, description="""Rpim - precision-indicating merging R-factor""", json_schema_extra = { "linkml_meta": {'alias': 'rpim', 'domain_of': ['WorkflowRun', 'ResolutionShell']} })
    cc_half: Optional[QuantityValue] = Field(default=None, description="""Half-set correlation coefficient CC(1/2)""", json_schema_extra = { "linkml_meta": {'alias': 'cc_half',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell']} })
    completeness_percent: Optional[QuantityValue] = Field(default=None, description="""Data completeness as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'completeness_percent',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['nsls2:Completeness',
                            'mmCIF:_reflns.percent_possible_obs',
                            'ispyb:AutoProcScalingStatistics.completeness']} })
    i_over_sigma: Optional[QuantityValue] = Field(default=None, description="""Mean I/sigma(I) - signal to noise ratio""", json_schema_extra = { "linkml_meta": {'alias': 'i_over_sigma', 'domain_of': ['WorkflowRun', 'ResolutionShell']} })
    wilson_b_factor: Optional[QuantityValue] = Field(default=None, description="""Wilson B-factor, typically specified in Angstroms squared (Ų). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wilson_b_factor',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['nsls2:Wilson_B', 'mmCIF:_reflns.B_iso_Wilson_estimate']} })
    multiplicity: Optional[QuantityValue] = Field(default=None, description="""Data multiplicity (redundancy)""", json_schema_extra = { "linkml_meta": {'alias': 'multiplicity',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell']} })
    anomalous_completeness: Optional[QuantityValue] = Field(default=None, description="""Completeness of anomalous data as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'anomalous_completeness',
         'comments': ['Completeness of Bijvoet pairs'],
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['ispyb:AutoProcScalingStatistics.anomalousCompleteness']} })
    anomalous_multiplicity: Optional[QuantityValue] = Field(default=None, description="""Multiplicity of anomalous data""", json_schema_extra = { "linkml_meta": {'alias': 'anomalous_multiplicity', 'domain_of': ['WorkflowRun']} })
    cc_anomalous: Optional[QuantityValue] = Field(default=None, description="""Anomalous correlation coefficient""", json_schema_extra = { "linkml_meta": {'alias': 'cc_anomalous', 'domain_of': ['WorkflowRun']} })
    r_anomalous: Optional[QuantityValue] = Field(default=None, description="""Anomalous R-factor""", json_schema_extra = { "linkml_meta": {'alias': 'r_anomalous', 'domain_of': ['WorkflowRun']} })
    sig_anomalous: Optional[QuantityValue] = Field(default=None, description="""Mean anomalous difference signal""", json_schema_extra = { "linkml_meta": {'alias': 'sig_anomalous', 'domain_of': ['WorkflowRun']} })
    n_total_observations: Optional[QuantityValue] = Field(default=None, description="""Total number of observations (before merging)""", json_schema_extra = { "linkml_meta": {'alias': 'n_total_observations',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['mmCIF:_reflns.number_all']} })
    n_total_unique: Optional[QuantityValue] = Field(default=None, description="""Total number of unique reflections""", json_schema_extra = { "linkml_meta": {'alias': 'n_total_unique',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['mmCIF:_reflns.number_obs']} })
    ispyb_auto_proc_program_id: Optional[QuantityValue] = Field(default=None, description="""ISPyB AutoProcProgram.autoProcProgramId""", json_schema_extra = { "linkml_meta": {'alias': 'ispyb_auto_proc_program_id', 'domain_of': ['WorkflowRun']} })
    ispyb_auto_proc_scaling_id: Optional[QuantityValue] = Field(default=None, description="""ISPyB AutoProcScaling.autoProcScalingId""", json_schema_extra = { "linkml_meta": {'alias': 'ispyb_auto_proc_scaling_id', 'domain_of': ['WorkflowRun']} })
    rwork: Optional[QuantityValue] = Field(default=None, description="""Refinement R-factor (working set)""", json_schema_extra = { "linkml_meta": {'alias': 'rwork',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['mmCIF:_refine.ls_R_factor_R_work']} })
    rfree: Optional[QuantityValue] = Field(default=None, description="""R-free (test set)""", json_schema_extra = { "linkml_meta": {'alias': 'rfree',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['mmCIF:_refine.ls_R_factor_R_free']} })
    rmsd_bonds: Optional[QuantityValue] = Field(default=None, description="""RMSD from ideal bond lengths, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'rmsd_bonds',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['nsls2:RMSD_bonds', 'mmCIF:_refine.pdbx_ls_sigma_F']} })
    rmsd_angles: Optional[QuantityValue] = Field(default=None, description="""RMSD from ideal bond angles, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'rmsd_angles',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['nsls2:RMSD_angles', 'mmCIF:_refine.pdbx_ls_sigma_I']} })
    ramachandran_favored: Optional[QuantityValue] = Field(default=None, description="""Percentage of residues in favored Ramachandran regions (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ramachandran_favored',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['nsls2:Ramachandran_Favored',
                            'mmCIF:_pdbx_struct_quality.ramachandran_favored']} })
    ramachandran_outliers: Optional[QuantityValue] = Field(default=None, description="""Percentage of Ramachandran outliers (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ramachandran_outliers',
         'domain_of': ['WorkflowRun'],
         'exact_mappings': ['nsls2:Ramachandran_Outliers',
                            'mmCIF:_pdbx_struct_quality.ramachandran_outliers']} })
    clashscore: Optional[QuantityValue] = Field(default=None, description="""MolProbity clashscore""", json_schema_extra = { "linkml_meta": {'alias': 'clashscore', 'domain_of': ['WorkflowRun', 'QualityMetrics']} })
    processing_notes: Optional[str] = Field(default=None, description="""Additional notes about processing""", json_schema_extra = { "linkml_meta": {'alias': 'processing_notes', 'domain_of': ['WorkflowRun']} })
    compute_resources: Optional[ComputeResources] = Field(default=None, description="""Computational resources used""", json_schema_extra = { "linkml_meta": {'alias': 'compute_resources', 'domain_of': ['WorkflowRun']} })
    started_at: Optional[str] = Field(default=None, description="""Workflow start time""", json_schema_extra = { "linkml_meta": {'alias': 'started_at', 'domain_of': ['WorkflowRun']} })
    completed_at: Optional[str] = Field(default=None, description="""Workflow completion time""", json_schema_extra = { "linkml_meta": {'alias': 'completed_at', 'domain_of': ['WorkflowRun']} })
    motion_correction_params: Optional[MotionCorrectionParameters] = Field(default=None, description="""Motion correction specific parameters""", json_schema_extra = { "linkml_meta": {'alias': 'motion_correction_params', 'domain_of': ['WorkflowRun']} })
    ctf_estimation_params: Optional[CTFEstimationParameters] = Field(default=None, description="""CTF estimation specific parameters""", json_schema_extra = { "linkml_meta": {'alias': 'ctf_estimation_params', 'domain_of': ['WorkflowRun']} })
    particle_picking_params: Optional[ParticlePickingParameters] = Field(default=None, description="""Particle picking specific parameters""", json_schema_extra = { "linkml_meta": {'alias': 'particle_picking_params', 'domain_of': ['WorkflowRun']} })
    md_simulation_params: Optional[MDSimulationParameters] = Field(default=None, description="""Molecular dynamics simulation parameters""", json_schema_extra = { "linkml_meta": {'alias': 'md_simulation_params', 'domain_of': ['WorkflowRun']} })
    refinement_params: Optional[RefinementParameters] = Field(default=None, description="""3D refinement specific parameters""", json_schema_extra = { "linkml_meta": {'alias': 'refinement_params', 'domain_of': ['WorkflowRun']} })
    fsc_curve: Optional[FSCCurve] = Field(default=None, description="""Fourier Shell Correlation curve data""", json_schema_extra = { "linkml_meta": {'alias': 'fsc_curve', 'domain_of': ['WorkflowRun']} })
    number_of_particles: Optional[int] = Field(default=None, description="""Number of particle images the workflow used. For a reconstruction, a heterogeneity analysis or a model inferred from particles, count the particles that went into the result, not the stack it was drawn from: a run that used 1,000 of 374,814 deposited particles records 1,000.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'number_of_particles',
         'comments': ['Where a run yields one output per conformational state or '
                      'class, the per-state counts go on '
                      'WorkflowOutputAssociation.number_of_particles and this field '
                      'holds their total'],
         'domain_of': ['WorkflowRun', 'WorkflowOutputAssociation'],
         'exact_mappings': ['mmCIF:_em_3d_reconstruction.num_particles']} })
    output_files: Optional[list[str]] = Field(default=None, description="""Output files generated""", json_schema_extra = { "linkml_meta": {'alias': 'output_files', 'domain_of': ['WorkflowRun']} })
    resolution_shells: Optional[list[ResolutionShell]] = Field(default=None, description="""Statistics per resolution shell, as the data-reduction or scaling program reported them. The overall statistics stay on the run itself; a shell table adds the breakdown, of which the highest-resolution shell is the one most often quoted.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_shells', 'domain_of': ['WorkflowRun']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class DataFile(NamedThing):
    """
    A data file generated or used in the study
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'close_mappings': ['IHMCIF:_ihm_external_files'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_dataset_list',
                              'IHMCIF:_ihm_dataset_external_reference']})

    file_name: str = Field(default=..., description="""Name of the file""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    file_path: Optional[str] = Field(default=None, description="""Path to the file""", json_schema_extra = { "linkml_meta": {'alias': 'file_path',
         'close_mappings': ['IHMCIF:_ihm_external_files.file_path'],
         'domain_of': ['DataFile']} })
    file_format: FileFormatEnum = Field(default=..., description="""File format""", json_schema_extra = { "linkml_meta": {'alias': 'file_format',
         'close_mappings': ['IHMCIF:_ihm_external_files.file_format'],
         'domain_of': ['DataFile']} })
    file_size_bytes: Optional[QuantityValue] = Field(default=None, description="""File size in bytes""", json_schema_extra = { "linkml_meta": {'alias': 'file_size_bytes',
         'close_mappings': ['IHMCIF:_ihm_external_files.file_size_bytes'],
         'domain_of': ['DataFile']} })
    checksum: Optional[str] = Field(default=None, description="""SHA-256 checksum for data integrity""", json_schema_extra = { "linkml_meta": {'alias': 'checksum', 'domain_of': ['DataFile']} })
    creation_date: Optional[str] = Field(default=None, description="""File creation date""", json_schema_extra = { "linkml_meta": {'alias': 'creation_date', 'domain_of': ['DataFile']} })
    data_type: Optional[DataTypeEnum] = Field(default=None, description="""Type of data in the file""", json_schema_extra = { "linkml_meta": {'alias': 'data_type',
         'close_mappings': ['IHMCIF:_ihm_dataset_list.data_type'],
         'domain_of': ['DataFile']} })
    storage_uri: Optional[str] = Field(default=None, description="""Storage URI (S3, Globus, etc.)""", json_schema_extra = { "linkml_meta": {'alias': 'storage_uri',
         'domain_of': ['DataFile'],
         'related_mappings': ['IHMCIF:_ihm_external_reference_info.associated_url',
                              'IHMCIF:_ihm_external_files.file_path']} })
    related_entity: Optional[str] = Field(default=None, description="""ID of the entity that owns this file""", json_schema_extra = { "linkml_meta": {'alias': 'related_entity',
         'domain_of': ['DataFile'],
         'related_mappings': ['IHMCIF:_ihm_dataset_list.id']} })
    file_role: Optional[str] = Field(default=None, description="""Role of the file (raw, intermediate, final, diagnostic, metadata)""", json_schema_extra = { "linkml_meta": {'alias': 'file_role',
         'domain_of': ['DataFile'],
         'related_mappings': ['IHMCIF:_ihm_external_files.content_type']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class TiltSeries(NamedThing):
    """
    One tilt series: the stack of images of one specimen area recorded over a range of stage tilts, from which a tomogram is reconstructed. An experiment run (a session) can hold several. The images in it point back with Image2D.tilt_series_id.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal Tiltseries; the '
                      'portal Run it belongs to (one imaging location) is recorded in '
                      'run_name.'],
         'exact_mappings': ['cdp:Tiltseries'],
         'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    experiment_id: str = Field(default=..., description="""The experiment run (data collection session) during which this tilt series was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })
    run_name: Optional[str] = Field(default=None, description="""Name the source gives the imaging location or run this tilt series belongs to, such as a portal run name (e.g., TS_026)""", json_schema_extra = { "linkml_meta": {'alias': 'run_name',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Run.name']} })
    acquisition: Optional[TiltSeriesAcquisition] = Field(default=None, description="""How the tilt series was collected: tilt range, increment, scheme, axis and dose""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition',
         'comments': ['ExperimentRun carries the same fields for a run described '
                      'without TiltSeries rows. Where a run has TiltSeries rows, '
                      'record the values here. A run with one tilt series may repeat '
                      'them, and then the two must agree; a run with several leaves '
                      'its own tilt fields unset.'],
         'domain_of': ['TiltSeries']} })
    file_id: Optional[str] = Field(default=None, description="""The file holding the image stack of this tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'file_id',
         'domain_of': ['TiltSeries',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'AnnotationShapeFileAssociation',
                       'AnnotationFileReconstructionAssociation']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size of the tilt series stack, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'comments': ['Corresponds to pixel_spacing on a portal Tiltseries.'],
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters'],
         'exact_mappings': ['cdp:Tiltseries.pixel_spacing']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Width of each image in the stack, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x',
         'domain_of': ['TiltSeries', 'Image'],
         'exact_mappings': ['cdp:Tiltseries.size_x']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Height of each image in the stack, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y',
         'domain_of': ['TiltSeries', 'Image'],
         'exact_mappings': ['cdp:Tiltseries.size_y']} })
    dimensions_z: Optional[QuantityValue] = Field(default=None, description="""Number of images in the stack file, typically specified in images. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_z',
         'comments': ['Counts what the file holds, which can be fewer than '
                      'acquisition.number_of_tilt_images when tilts were discarded '
                      'before deposition.'],
         'domain_of': ['TiltSeries', 'Image3D'],
         'exact_mappings': ['cdp:Tiltseries.size_z']} })
    binning_from_frames: Optional[float] = Field(default=None, description="""Binning factor applied going from the recorded movie frames to the images in this tilt series (1 for unbinned)""", ge=1, json_schema_extra = { "linkml_meta": {'alias': 'binning_from_frames',
         'comments': ["A float because the portal's is, but a factor below 1 would "
                      'mean the stack was upsampled from the frames.'],
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.binning_from_frames']} })
    aligned_tilt_series_binning: Optional[int] = Field(default=None, description="""Binning factor of the aligned tilt series derived from this one, where the source reports it""", ge=1, json_schema_extra = { "linkml_meta": {'alias': 'aligned_tilt_series_binning',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.aligned_tiltseries_binning']} })
    is_aligned: Optional[bool] = Field(default=None, description="""Whether the images in this stack have already been aligned to one another""", json_schema_extra = { "linkml_meta": {'alias': 'is_aligned',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.is_aligned']} })
    tilt_series_quality: Optional[int] = Field(default=None, description="""The authors' rating of this tilt series relative to others in the same dataset, from 1 (worst) to 5 (best)""", ge=1, le=5, json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_quality',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.tilt_series_quality']} })
    microscope_image_corrector: Optional[str] = Field(default=None, description="""Image corrector setup used for this tilt series, where there was one""", json_schema_extra = { "linkml_meta": {'alias': 'microscope_image_corrector',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.microscope_image_corrector']} })
    related_empiar_entry: Optional[str] = Field(default=None, description="""EMPIAR entry the raw data for this tilt series was deposited in (e.g., EMPIAR-10988)""", json_schema_extra = { "linkml_meta": {'alias': 'related_empiar_entry',
         'domain_of': ['TiltSeries'],
         'exact_mappings': ['cdp:Tiltseries.related_empiar_entry']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('related_empiar_entry')
    def pattern_related_empiar_entry(cls, v):
        pattern=re.compile(r"^EMPIAR-\d+$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid related_empiar_entry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid related_empiar_entry format: {v}"
            raise ValueError(err_msg)
        return v


class TiltSeriesAcquisition(AttributeGroup):
    """
    How one electron tilt series was collected: the tilt range, increment, scheme and axis, and the dose. The same fields sit on ExperimentRun for a run described without TiltSeries rows.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['EM-specific. A probe-neutral group shared with X-ray micro-CT '
                      'is proposed in #146; this class can become its electron '
                      'specialization.',
                      'Corresponds to the portal Tiltseries fields tilt_min, tilt_max, '
                      'tilt_step, tilting_scheme (free text there), tilt_axis and '
                      'total_flux.'],
         'from_schema': 'http://w3id.org/lambda/'})

    tilting_scheme: Optional[TiltingSchemeEnum] = Field(default=None, description="""Stage tilting scheme used to collect the tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'tilting_scheme',
         'close_mappings': ['cdp:Tiltseries.tilting_scheme'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    tilt_angle_min: Optional[QuantityValue] = Field(default=None, description="""Lowest (most negative) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_min',
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_imaging.tilt_angle_min',
                            'mmCIF:_em_tomography.axis1_min_angle',
                            'cdp:Tiltseries.tilt_min']} })
    tilt_angle_max: Optional[QuantityValue] = Field(default=None, description="""Highest (most positive) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_max',
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_imaging.tilt_angle_max',
                            'mmCIF:_em_tomography.axis1_max_angle',
                            'cdp:Tiltseries.tilt_max']} })
    tilt_angle_increment: Optional[QuantityValue] = Field(default=None, description="""Tilt angle increment between successive tilt steps, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle_increment',
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_tomography.axis1_angle_increment',
                            'cdp:Tiltseries.tilt_step']} })
    tilt_axis_angle: Optional[QuantityValue] = Field(default=None, description="""In-plane azimuth of the tilt axis relative to the detector x-axis, typically specified in degrees. Required for tilt series alignment and reconstruction.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_axis_angle',
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['cdp:Tiltseries.tilt_axis']} })
    number_of_tilt_images: Optional[QuantityValue] = Field(default=None, description="""Number of images collected in the tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_tilt_images',
         'comments': ['Record the actual count, since tilts are often skipped or '
                      'discarded.',
                      'A QuantityValue, with unit images, to match '
                      'ExperimentRun.number_of_tilt_images.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    dose_per_tilt: Optional[QuantityValue] = Field(default=None, description="""Electron dose applied at each tilt step, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dose_per_tilt',
         'close_mappings': ['mmCIF:_em_image_recording.avg_electron_dose_per_image'],
         'comments': ['Use total_dose for the dose across the whole tilt series.'],
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition']} })
    total_dose: Optional[QuantityValue] = Field(default=None, description="""Total electron dose over the whole tilt series, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_dose',
         'comments': ['Corresponds to total_flux on a portal Tiltseries.'],
         'domain_of': ['ExperimentRun',
                       'TiltSeriesAcquisition',
                       'DataCollectionStrategy'],
         'exact_mappings': ['cdp:Tiltseries.total_flux']} })
    dual_tilt_axis_rotation: Optional[QuantityValue] = Field(default=None, description="""Rotation between the two tilt axes in a dual-axis acquisition, typically specified in degrees. Omit for the far more common single-axis case.""", json_schema_extra = { "linkml_meta": {'alias': 'dual_tilt_axis_rotation',
         'domain_of': ['ExperimentRun', 'TiltSeriesAcquisition'],
         'exact_mappings': ['mmCIF:_em_tomography.dual_tilt_axis_rotation']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class TiltSeriesAlignment(NamedThing):
    """
    One alignment of a tilt series: the transforms that register its images to a common frame so a tomogram can be reconstructed. A tilt series can have several, and each tomogram names the one it was reconstructed from in Tomogram.alignment_id.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal Alignment. Its '
                      'per-section parameters are TiltSeriesAlignmentParameters rows '
                      'that name this alignment in alignment_id.',
                      "The portal's alignment sidecar also gives a format (e.g., "
                      'IMOD): record the producing tool in software_name and the file '
                      'conventions in the file_format of the files in file_ids.',
                      'The CETS standard (TomoBabel) models an alignment as an ordered '
                      'sequence of transforms between named coordinate systems, and '
                      'its core Affine is 3x3, so the 4x4 matrix here does not map '
                      'onto it directly. A CETS mapping is left until its converter '
                      'profiles settle; see docs/background/tomobabel-cets.md.'],
         'exact_mappings': ['cdp:Alignment'],
         'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    tilt_series_id: str = Field(default=..., description="""The tilt series this alignment registers""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    alignment_type: Optional[AlignmentTypeEnum] = Field(default=None, description="""Whether only a rigid alignment of each image is available (global_alignment) or a non-rigid one too (local_alignment)""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_type',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.alignment_type']} })
    alignment_method: Optional[AlignmentMethodEnum] = Field(default=None, description="""What the alignment was computed from""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_method',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.alignment_method']} })
    software_name: Optional[str] = Field(default=None, description="""Software that produced the alignment (e.g., IMOD, AreTomo)""", json_schema_extra = { "linkml_meta": {'alias': 'software_name',
         'domain_of': ['WorkflowRun', 'TiltSeriesAlignment', 'SpatialAnnotation']} })
    workflow_id: Optional[str] = Field(default=None, description="""The workflow run that produced this alignment""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    file_ids: Optional[list[str]] = Field(default=None, description="""Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo .aln""", json_schema_extra = { "linkml_meta": {'alias': 'file_ids', 'domain_of': ['TiltSeriesAlignment']} })
    volume_dimension_x: Optional[QuantityValue] = Field(default=None, description="""Size along x of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_dimension_x',
         'comments': ['Corresponds to volume_x_dimension (and _y, _z) on a portal '
                      "Alignment. The portal's class text says voxels, but its fields "
                      "and data are in Angstroms: TS_026's 12940.8 is its tomogram's "
                      '960 voxels times 13.48 Angstroms.'],
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_x_dimension']} })
    volume_dimension_y: Optional[QuantityValue] = Field(default=None, description="""Size along y of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_dimension_y',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_y_dimension']} })
    volume_dimension_z: Optional[QuantityValue] = Field(default=None, description="""Size along z of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_dimension_z',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_z_dimension']} })
    volume_offset_x: Optional[QuantityValue] = Field(default=None, description="""Shift along x of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_offset_x',
         'comments': ['Corresponds to volume_x_offset (and _y, _z) on a portal '
                      'Alignment, which describes it as relative to the canonical '
                      'tomogram.'],
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_x_offset']} })
    volume_offset_y: Optional[QuantityValue] = Field(default=None, description="""Shift along y of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_offset_y',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_y_offset']} })
    volume_offset_z: Optional[QuantityValue] = Field(default=None, description="""Shift along z of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_offset_z',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.volume_z_offset']} })
    x_rotation_offset: Optional[QuantityValue] = Field(default=None, description="""Additional rotation of the reconstruction volume about its x-axis, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'x_rotation_offset',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.x_rotation_offset']} })
    tilt_offset: Optional[QuantityValue] = Field(default=None, description="""Additional tilt offset, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_offset',
         'domain_of': ['TiltSeriesAlignment'],
         'exact_mappings': ['cdp:Alignment.tilt_offset']} })
    affine_transformation_matrix: Optional[Matrix4x4] = Field(default=None, description="""A 4x4 homogeneous affine transformation of the volume, such as the flip or rotation the portal records for an author-submitted tomogram. Omitted means none was recorded; the portal's default is the identity.""", json_schema_extra = { "linkml_meta": {'alias': 'affine_transformation_matrix',
         'close_mappings': ['cdp:Alignment.affine_transformation_matrix'],
         'comments': ['Copied as the source gives it. Neither the portal nor this '
                      'schema fixes the direction of the mapping, the axis order, the '
                      'origin or the handedness, so two matrices from different '
                      'sources are not comparable on their values alone.'],
         'domain_of': ['TiltSeriesAlignment']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class TiltSeriesAlignmentParameters(ConfiguredBaseModel):
    """
    The alignment parameters for one image of an aligned tilt series: its in-plane shift and rotation, and the tilt angle the alignment used. One row per image, keyed by the alignment and the image's tilt_index.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal '
                      'PerSectionAlignmentParameters, whose z_index is tilt_index '
                      'here.',
                      "The portal's core schema also lists a per-section beam_tilt; "
                      'its API and the TS_026 data do not carry one, so neither does '
                      'this class.',
                      'No id: like the association tables, it is keyed by alignment_id '
                      'and tilt_index together, and a dataset should not hold two rows '
                      'with the same pair.',
                      'The image the row describes is the Image2D with the same '
                      "tilt_index whose tilt_series_id is the alignment's tilt "
                      'series.'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters'],
         'from_schema': 'http://w3id.org/lambda/'})

    alignment_id: str = Field(default=..., description="""The alignment these parameters belong to""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_id',
         'domain_of': ['TiltSeriesAlignmentParameters',
                       'Tomogram',
                       'AnnotationFileReconstructionAssociation']} })
    tilt_index: int = Field(default=..., description="""Zero-based position of the image in the tilt-series stack, as ordered in the stack file; the same numbering as Image2D.tilt_index""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters.z_index']} })
    x_offset: Optional[QuantityValue] = Field(default=None, description="""In-plane shift along x of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'x_offset',
         'domain_of': ['TiltSeriesAlignmentParameters'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters.x_offset']} })
    y_offset: Optional[QuantityValue] = Field(default=None, description="""In-plane shift along y of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'y_offset',
         'domain_of': ['TiltSeriesAlignmentParameters'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters.y_offset']} })
    in_plane_rotation: Optional[Matrix2x2] = Field(default=None, description="""In-plane rotation of this image, as a 2x2 rotation matrix""", json_schema_extra = { "linkml_meta": {'alias': 'in_plane_rotation',
         'close_mappings': ['cdp:PerSectionAlignmentParameters.in_plane_rotation'],
         'comments': ["A matrix, as in the portal's core schema and its data; the "
                      "portal's API slot text calls it an angle in degrees. In TS_026 "
                      'it encodes a rotation of about 85 degrees, close to the '
                      'tilt-axis angle, so it is not a small correction.'],
         'domain_of': ['TiltSeriesAlignmentParameters']} })
    volume_x_rotation: Optional[QuantityValue] = Field(default=None, description="""Rotation about the x-axis for this image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'volume_x_rotation',
         'domain_of': ['TiltSeriesAlignmentParameters'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters.volume_x_rotation']} })
    alignment_tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Tilt angle of this image as the alignment used it, refined or as given to the alignment, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_tilt_angle',
         'comments': ['Corresponds to tilt_angle on a portal '
                      'PerSectionAlignmentParameters. Image2D.tilt_angle is the '
                      'nominal angle the microscope reported; this one belongs to the '
                      'alignment, and tomograms reconstructed from different '
                      'alignments may use different values.'],
         'domain_of': ['TiltSeriesAlignmentParameters'],
         'exact_mappings': ['cdp:PerSectionAlignmentParameters.tilt_angle']} })


class Matrix4x4(ConfiguredBaseModel):
    """
    A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12 is row 1, column 2, and so on to m44. A source's nested list [[a, b, c, d], ...] fills m11, m12, m13, m14 from its first row.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['One named slot per cell rather than a list: in the Turtle and '
                      'SQL outputs a list of floats loses its order and repeated '
                      'values, and the LinkML array extension does not load in the '
                      'Python dataclasses that make test uses (tried at LinkML 1.9.4 '
                      'and 1.12.1; linkml/linkml#4375).'],
         'from_schema': 'http://w3id.org/lambda/'})

    m11: float = Field(default=..., description="""Row 1, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm11', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m12: float = Field(default=..., description="""Row 1, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm12', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m13: float = Field(default=..., description="""Row 1, column 3""", json_schema_extra = { "linkml_meta": {'alias': 'm13', 'domain_of': ['Matrix4x4']} })
    m14: float = Field(default=..., description="""Row 1, column 4""", json_schema_extra = { "linkml_meta": {'alias': 'm14', 'domain_of': ['Matrix4x4']} })
    m21: float = Field(default=..., description="""Row 2, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm21', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m22: float = Field(default=..., description="""Row 2, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm22', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m23: float = Field(default=..., description="""Row 2, column 3""", json_schema_extra = { "linkml_meta": {'alias': 'm23', 'domain_of': ['Matrix4x4']} })
    m24: float = Field(default=..., description="""Row 2, column 4""", json_schema_extra = { "linkml_meta": {'alias': 'm24', 'domain_of': ['Matrix4x4']} })
    m31: float = Field(default=..., description="""Row 3, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm31', 'domain_of': ['Matrix4x4']} })
    m32: float = Field(default=..., description="""Row 3, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm32', 'domain_of': ['Matrix4x4']} })
    m33: float = Field(default=..., description="""Row 3, column 3""", json_schema_extra = { "linkml_meta": {'alias': 'm33', 'domain_of': ['Matrix4x4']} })
    m34: float = Field(default=..., description="""Row 3, column 4""", json_schema_extra = { "linkml_meta": {'alias': 'm34', 'domain_of': ['Matrix4x4']} })
    m41: float = Field(default=..., description="""Row 4, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm41', 'domain_of': ['Matrix4x4']} })
    m42: float = Field(default=..., description="""Row 4, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm42', 'domain_of': ['Matrix4x4']} })
    m43: float = Field(default=..., description="""Row 4, column 3""", json_schema_extra = { "linkml_meta": {'alias': 'm43', 'domain_of': ['Matrix4x4']} })
    m44: float = Field(default=..., description="""Row 4, column 4""", json_schema_extra = { "linkml_meta": {'alias': 'm44', 'domain_of': ['Matrix4x4']} })


class Matrix2x2(ConfiguredBaseModel):
    """
    A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first row, m21 and m22 the second. A source's nested list [[a, b], [c, d]] is m11: a, m12: b, m21: c, m22: d.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Named cells for the reason given on Matrix4x4.'],
         'from_schema': 'http://w3id.org/lambda/'})

    m11: float = Field(default=..., description="""Row 1, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm11', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m12: float = Field(default=..., description="""Row 1, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm12', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m21: float = Field(default=..., description="""Row 2, column 1""", json_schema_extra = { "linkml_meta": {'alias': 'm21', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })
    m22: float = Field(default=..., description="""Row 2, column 2""", json_schema_extra = { "linkml_meta": {'alias': 'm22', 'domain_of': ['Matrix4x4', 'Matrix2x2']} })


class Image(NamedThing):
    """
    An image file from structural biology experiments
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    image_type: Literal["Image"] = Field(default="Image", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Image2D(Image):
    """
    A 2D image (micrograph, diffraction pattern)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["Image2D"] = Field(default="Image2D", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Image3D(Image):
    """
    A 3D volume or tomogram
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_3dem_restraint',
                              'IHMCIF:_ihm_localization_density_files']})

    dimensions_z: Optional[QuantityValue] = Field(default=None, description="""Image depth, typically specified in pixels or slices. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_z', 'domain_of': ['TiltSeries', 'Image3D']} })
    voxel_size: Optional[QuantityValue] = Field(default=None, description="""Voxel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'voxel_size',
         'close_mappings': ['cdp:Tomogram.voxel_spacing'],
         'domain_of': ['Image3D']} })
    reconstruction_method: Optional[str] = Field(default=None, description="""Method used for 3D reconstruction""", json_schema_extra = { "linkml_meta": {'alias': 'reconstruction_method', 'domain_of': ['Image3D', 'Tomogram']} })
    image_type: Literal["Image3D"] = Field(default="Image3D", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Movie(Image2D):
    """
    Raw cryo-EM movie with frame-by-frame metadata for motion correction
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    frames: Optional[QuantityValue] = Field(default=None, description="""Number of frames in the movie""", json_schema_extra = { "linkml_meta": {'alias': 'frames', 'domain_of': ['Movie']} })
    super_resolution: Optional[bool] = Field(default=None, description="""Whether super-resolution mode was used""", json_schema_extra = { "linkml_meta": {'alias': 'super_resolution', 'domain_of': ['Movie']} })
    pixel_size_unbinned: Optional[QuantityValue] = Field(default=None, description="""Unbinned pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_unbinned', 'domain_of': ['Movie']} })
    timestamp: Optional[str] = Field(default=None, description="""Acquisition timestamp""", json_schema_extra = { "linkml_meta": {'alias': 'timestamp', 'domain_of': ['Movie']} })
    stage_position_x: Optional[QuantityValue] = Field(default=None, description="""Stage X position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'stage_position_x', 'domain_of': ['Movie']} })
    stage_position_y: Optional[QuantityValue] = Field(default=None, description="""Stage Y position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'stage_position_y', 'domain_of': ['Movie']} })
    stage_position_z: Optional[QuantityValue] = Field(default=None, description="""Stage Z position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'stage_position_z', 'domain_of': ['Movie']} })
    nominal_defocus: Optional[QuantityValue] = Field(default=None, description="""Nominal defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'nominal_defocus', 'domain_of': ['Movie']} })
    dose_per_frame: Optional[QuantityValue] = Field(default=None, description="""Electron dose per frame in e-/Angstrom^2""", json_schema_extra = { "linkml_meta": {'alias': 'dose_per_frame', 'domain_of': ['Movie', 'DataCollectionStrategy']} })
    beam_shift_x: Optional[QuantityValue] = Field(default=None, description="""Beam shift X in microradians""", json_schema_extra = { "linkml_meta": {'alias': 'beam_shift_x', 'domain_of': ['Movie']} })
    beam_shift_y: Optional[QuantityValue] = Field(default=None, description="""Beam shift Y in microradians""", json_schema_extra = { "linkml_meta": {'alias': 'beam_shift_y', 'domain_of': ['Movie']} })
    ice_thickness_estimate: Optional[QuantityValue] = Field(default=None, description="""Estimated ice thickness, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ice_thickness_estimate', 'domain_of': ['Movie']} })
    grid_square_id: Optional[str] = Field(default=None, description="""Grid square identifier""", json_schema_extra = { "linkml_meta": {'alias': 'grid_square_id', 'domain_of': ['Movie']} })
    hole_id: Optional[str] = Field(default=None, description="""Hole identifier within grid square""", json_schema_extra = { "linkml_meta": {'alias': 'hole_id', 'domain_of': ['Movie']} })
    acquisition_group: Optional[str] = Field(default=None, description="""Acquisition group identifier (e.g., template or area)""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_group', 'domain_of': ['Movie']} })
    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["Movie"] = Field(default="Movie", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Micrograph(Image2D):
    """
    Motion-corrected micrograph derived from movie
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    dose: Optional[QuantityValue] = Field(default=None, description="""Total electron dose in e-/Angstrom^2""", json_schema_extra = { "linkml_meta": {'alias': 'dose',
         'close_mappings': ['cdp:Frame.exposure_dose'],
         'domain_of': ['Image', 'Micrograph']} })
    origin_movie_id: Optional[str] = Field(default=None, description="""Reference to original movie file""", json_schema_extra = { "linkml_meta": {'alias': 'origin_movie_id', 'domain_of': ['Micrograph']} })
    defocus_u: Optional[QuantityValue] = Field(default=None, description="""Defocus U, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_u',
         'close_mappings': ['cdp:PerSectionParameters.major_defocus'],
         'domain_of': ['Micrograph']} })
    defocus_v: Optional[QuantityValue] = Field(default=None, description="""Defocus V, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_v',
         'close_mappings': ['cdp:PerSectionParameters.minor_defocus'],
         'domain_of': ['Micrograph']} })
    astigmatism_angle: Optional[QuantityValue] = Field(default=None, description="""Astigmatism angle, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism_angle',
         'domain_of': ['Micrograph'],
         'exact_mappings': ['cdp:PerSectionParameters.astigmatic_angle']} })
    resolution_fit_limit: Optional[QuantityValue] = Field(default=None, description="""Resolution fit limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_fit_limit',
         'domain_of': ['Micrograph'],
         'exact_mappings': ['cdp:PerSectionParameters.max_resolution']} })
    ctf_quality_score: Optional[QuantityValue] = Field(default=None, description="""CTF estimation quality score""", json_schema_extra = { "linkml_meta": {'alias': 'ctf_quality_score', 'domain_of': ['Micrograph']} })
    phase_shift: Optional[QuantityValue] = Field(default=None, description="""Additional phase shift estimated during CTF fitting, as from a phase plate, typically specified in radians. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'phase_shift',
         'comments': ['Omit when no phase plate was used and the fit did not estimate '
                      'a phase shift.'],
         'domain_of': ['Micrograph'],
         'exact_mappings': ['cdp:PerSectionParameters.phase_shift']} })
    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["Micrograph"] = Field(default="Micrograph", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class Tomogram(Image3D):
    """
    A 3D volume reconstructed from an aligned tilt series. One tilt series can yield several, such as a raw and a denoised tomogram, or tomograms from its even and odd frames.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal Tomogram. Its size '
                      'and voxel spacing are dimensions_x/y/z and voxel_size, '
                      'inherited from Image and Image3D.',
                      'In a Dataset, write `image_type: Tomogram` on the entry in '
                      'images.'],
         'exact_mappings': ['cdp:Tomogram'],
         'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this tomogram was reconstructed from""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    alignment_id: Optional[str] = Field(default=None, description="""The alignment of the tilt series this tomogram was reconstructed from. Tomograms that share an alignment share a coordinate frame.""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_id',
         'domain_of': ['TiltSeriesAlignmentParameters',
                       'Tomogram',
                       'AnnotationFileReconstructionAssociation']} })
    reconstruction_method: Optional[TomogramReconstructionMethodEnum] = Field(default=None, description="""Algorithm used to reconstruct the tomogram from the aligned tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'reconstruction_method',
         'comments': ['Image3D.reconstruction_method is free text; a Tomogram takes a '
                      'value from the enum.'],
         'domain_of': ['Image3D', 'Tomogram'],
         'exact_mappings': ['cdp:Tomogram.reconstruction_method']} })
    reconstruction_software: Optional[str] = Field(default=None, description="""Software used for reconstruction (e.g., IMOD, AreTomo)""", json_schema_extra = { "linkml_meta": {'alias': 'reconstruction_software',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.reconstruction_software']} })
    fiducial_alignment_status: Optional[FiducialAlignmentStatusEnum] = Field(default=None, description="""Whether the alignment the tomogram was reconstructed from used fiducial markers""", json_schema_extra = { "linkml_meta": {'alias': 'fiducial_alignment_status',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.fiducial_alignment_status']} })
    processing: Optional[TomogramProcessingEnum] = Field(default=None, description="""Processing applied after reconstruction""", json_schema_extra = { "linkml_meta": {'alias': 'processing',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.processing']} })
    processing_software: Optional[str] = Field(default=None, description="""Software used for that processing, where there was any""", json_schema_extra = { "linkml_meta": {'alias': 'processing_software',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.processing_software']} })
    ctf_corrected: Optional[bool] = Field(default=None, description="""Whether the tomogram was corrected for the contrast transfer function""", json_schema_extra = { "linkml_meta": {'alias': 'ctf_corrected',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.ctf_corrected']} })
    offset_x: Optional[QuantityValue] = Field(default=None, description="""Offset along x of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'offset_x',
         'comments': ['The portal reports offsets as whole pixels; record them with '
                      'unit voxels.'],
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.offset_x']} })
    offset_y: Optional[QuantityValue] = Field(default=None, description="""Offset along y of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'offset_y',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.offset_y']} })
    offset_z: Optional[QuantityValue] = Field(default=None, description="""Offset along z of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'offset_z',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.offset_z']} })
    is_author_submitted: Optional[bool] = Field(default=None, description="""Whether the dataset's authors deposited this tomogram, as opposed to an archive or portal reconstructing it from the deposited tilt series""", json_schema_extra = { "linkml_meta": {'alias': 'is_author_submitted',
         'domain_of': ['Tomogram'],
         'exact_mappings': ['cdp:Tomogram.is_author_submitted']} })
    dimensions_z: Optional[QuantityValue] = Field(default=None, description="""Image depth, typically specified in pixels or slices. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_z', 'domain_of': ['TiltSeries', 'Image3D']} })
    voxel_size: Optional[QuantityValue] = Field(default=None, description="""Voxel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'voxel_size',
         'close_mappings': ['cdp:Tomogram.voxel_spacing'],
         'domain_of': ['Image3D']} })
    image_type: Literal["Tomogram"] = Field(default="Tomogram", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class FTIRImage(Image):
    """
    Fourier Transform Infrared (FTIR) spectroscopy image capturing molecular composition through vibrational spectroscopy
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    wavenumber_min: Optional[QuantityValue] = Field(default=None, description="""Minimum wavenumber, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wavenumber_min', 'domain_of': ['FTIRImage']} })
    wavenumber_max: Optional[QuantityValue] = Field(default=None, description="""Maximum wavenumber, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wavenumber_max', 'domain_of': ['FTIRImage']} })
    spectral_resolution: Optional[QuantityValue] = Field(default=None, description="""Spectral resolution, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'spectral_resolution', 'domain_of': ['FTIRImage']} })
    number_of_scans: Optional[QuantityValue] = Field(default=None, description="""Number of scans averaged for the spectrum""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_scans', 'domain_of': ['FTIRImage']} })
    apodization_function: Optional[str] = Field(default=None, description="""Mathematical function used for apodization""", json_schema_extra = { "linkml_meta": {'alias': 'apodization_function', 'domain_of': ['FTIRImage']} })
    molecular_signatures: Optional[list[str]] = Field(default=None, description="""Identified molecular signatures or peaks""", json_schema_extra = { "linkml_meta": {'alias': 'molecular_signatures', 'domain_of': ['FTIRImage']} })
    background_correction: Optional[str] = Field(default=None, description="""Method used for background correction""", json_schema_extra = { "linkml_meta": {'alias': 'background_correction', 'domain_of': ['FTIRImage']} })
    image_type: Literal["FTIRImage"] = Field(default="FTIRImage", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class FluorescenceImage(Image2D):
    """
    Fluorescence microscopy image capturing specific molecular targets through fluorescent labeling
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    excitation_wavelength: Optional[QuantityValue] = Field(default=None, description="""Excitation wavelength, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'excitation_wavelength', 'domain_of': ['FluorescenceImage']} })
    emission_wavelength: Optional[QuantityValue] = Field(default=None, description="""Emission wavelength, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'emission_wavelength', 'domain_of': ['FluorescenceImage']} })
    excitation_filter: Optional[str] = Field(default=None, description="""Specifications of the excitation filter""", json_schema_extra = { "linkml_meta": {'alias': 'excitation_filter', 'domain_of': ['FluorescenceImage']} })
    emission_filter: Optional[str] = Field(default=None, description="""Specifications of the emission filter""", json_schema_extra = { "linkml_meta": {'alias': 'emission_filter', 'domain_of': ['FluorescenceImage']} })
    fluorophore: Optional[str] = Field(default=None, description="""Name or type of fluorophore used""", json_schema_extra = { "linkml_meta": {'alias': 'fluorophore', 'domain_of': ['FluorescenceImage']} })
    channel_name: Optional[str] = Field(default=None, description="""Name of the fluorescence channel (e.g., DAPI, GFP, RFP)""", json_schema_extra = { "linkml_meta": {'alias': 'channel_name', 'domain_of': ['FluorescenceImage']} })
    laser_power: Optional[QuantityValue] = Field(default=None, description="""Laser power, typically specified in milliwatts. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'laser_power', 'domain_of': ['FluorescenceImage']} })
    pinhole_size: Optional[QuantityValue] = Field(default=None, description="""Pinhole size, typically specified in Airy units for confocal microscopy. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pinhole_size', 'domain_of': ['FluorescenceImage']} })
    quantum_yield: Optional[QuantityValue] = Field(default=None, description="""Quantum yield of the fluorophore""", json_schema_extra = { "linkml_meta": {'alias': 'quantum_yield', 'domain_of': ['FluorescenceImage']} })
    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["FluorescenceImage"] = Field(default="FluorescenceImage", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class OpticalImage(Image2D):
    """
    Visible light optical microscopy or photography image
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    illumination_type: Optional[IlluminationTypeEnum] = Field(default=None, description="""Type of illumination (brightfield, darkfield, phase contrast, DIC)""", json_schema_extra = { "linkml_meta": {'alias': 'illumination_type', 'domain_of': ['OpticalImage']} })
    magnification: Optional[QuantityValue] = Field(default=None, description="""Optical magnification factor. Data providers may specify the unit (e.g., times, X) in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'magnification', 'domain_of': ['ExperimentRun', 'OpticalImage']} })
    numerical_aperture: Optional[QuantityValue] = Field(default=None, description="""Numerical aperture of the objective lens. Data providers may include unit information in the QuantityValue if needed.""", json_schema_extra = { "linkml_meta": {'alias': 'numerical_aperture', 'domain_of': ['OpticalImage']} })
    color_channels: Optional[list[str]] = Field(default=None, description="""Color channels present (e.g., RGB, grayscale)""", json_schema_extra = { "linkml_meta": {'alias': 'color_channels', 'domain_of': ['OpticalImage']} })
    white_balance: Optional[str] = Field(default=None, description="""White balance settings""", json_schema_extra = { "linkml_meta": {'alias': 'white_balance', 'domain_of': ['OpticalImage']} })
    contrast_method: Optional[str] = Field(default=None, description="""Contrast enhancement method used""", json_schema_extra = { "linkml_meta": {'alias': 'contrast_method', 'domain_of': ['OpticalImage']} })
    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["OpticalImage"] = Field(default="OpticalImage", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class XRFImage(Image2D):
    """
    X-ray fluorescence (XRF) image showing elemental distribution
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    beam_energy: Optional[QuantityValue] = Field(default=None, description="""X-ray beam energy, typically specified in kiloelectronvolts (keV). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_energy', 'domain_of': ['XRFImage', 'ExperimentalConditions']} })
    beam_size: Optional[QuantityValue] = Field(default=None, description="""X-ray beam size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_size', 'domain_of': ['XRFImage']} })
    dwell_time: Optional[QuantityValue] = Field(default=None, description="""Dwell time per pixel, typically specified in milliseconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dwell_time', 'domain_of': ['XRFImage']} })
    elements_measured: Optional[list[str]] = Field(default=None, description="""Elements detected and measured""", json_schema_extra = { "linkml_meta": {'alias': 'elements_measured', 'domain_of': ['XRFImage']} })
    source_type: Optional[XRaySourceTypeEnum] = Field(default=None, description="""X-ray source type (synchrotron or lab-source)""", json_schema_extra = { "linkml_meta": {'alias': 'source_type',
         'domain_of': ['XRayInstrument',
                       'SANSSource',
                       'BeamlineInstrument',
                       'XRFImage']} })
    detector_technology: Optional[DetectorTechnologyEnum] = Field(default=None, description="""Type of X-ray detector technology used""", json_schema_extra = { "linkml_meta": {'alias': 'detector_technology',
         'comments': ['For XRF, typically energy-dispersive or wavelength-dispersive '
                      'detectors'],
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage']} })
    detector_model: Optional[str] = Field(default=None, description="""Specific detector model used for XRF measurement""", json_schema_extra = { "linkml_meta": {'alias': 'detector_model',
         'domain_of': ['CryoEMInstrument', 'XRayInstrument', 'XRFImage']} })
    flux: Optional[QuantityValue] = Field(default=None, description="""Photon flux, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'flux', 'domain_of': ['SANSSource', 'ExperimentRun', 'XRFImage']} })
    calibration_standard: Optional[str] = Field(default=None, description="""Reference standard used for calibration""", json_schema_extra = { "linkml_meta": {'alias': 'calibration_standard', 'domain_of': ['XRFImage']} })
    defocus: Optional[QuantityValue] = Field(default=None, description="""Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus', 'domain_of': ['Image2D']} })
    astigmatism: Optional[QuantityValue] = Field(default=None, description="""Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'astigmatism', 'domain_of': ['Image2D']} })
    tilt_series_id: Optional[str] = Field(default=None, description="""The tilt series this image is one tilt of""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_series_id',
         'comments': ['On Image2D so that both the Movie recorded at a tilt and the '
                      'Micrograph made from it can name their tilt series.'],
         'domain_of': ['TiltSeriesAlignment', 'Image2D', 'Tomogram']} })
    tilt_angle: Optional[QuantityValue] = Field(default=None, description="""Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'tilt_angle',
         'comments': ['This is the raw angle the microscope reported. The refined '
                      'angle from tilt-series alignment belongs with the alignment, '
                      'not here.',
                      'For a single-orientation acquisition at a fixed tilt, use '
                      'ExperimentRun.stage_tilt instead.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.raw_angle']} })
    tilt_index: Optional[int] = Field(default=None, description="""Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'tilt_index',
         'comments': ['Use acquisition_order for the order in which the tilts were '
                      'collected; in a dose-symmetric scheme the two differ.'],
         'domain_of': ['TiltSeriesAlignmentParameters', 'Image2D'],
         'exact_mappings': ['cdp:PerSectionParameters.z_index']} })
    acquisition_order: Optional[int] = Field(default=None, description="""Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'acquisition_order',
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.acquisition_order']} })
    accumulated_dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'accumulated_dose',
         'comments': ["Prior dose only, excluding this image's own exposure (recorded "
                      'in dose), as in the SerialEM mdoc PriorRecordDose field. It is '
                      'the input to dose weighting of the tilt series.',
                      'Some sources report a cumulative dose that includes the current '
                      "exposure; subtract the image's own dose when converting from "
                      'them.'],
         'domain_of': ['Image2D'],
         'exact_mappings': ['cdp:Frame.accumulated_dose']} })
    image_type: Literal["XRFImage"] = Field(default="XRFImage", description="""Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.""", json_schema_extra = { "linkml_meta": {'alias': 'image_type',
         'comments': ['Write it whenever an image record uses fields of an Image '
                      'subclass, e.g. `image_type: Micrograph` for an image with '
                      '`defocus_u`, or `image_type: Tomogram` for one with '
                      '`processing`. A record without it loads as a plain Image, and '
                      'the Python loader then rejects the subclass fields.',
                      'Code that builds an image object need not set it: the generated '
                      'classes fill it in from the class.',
                      'A schema-wide slot rather than an Image attribute for the same '
                      'reason as instrument_type (linkml/linkml#2107), and its value '
                      'is the class name for the same reason (linkml/linkml#3836).'],
         'designates_type': True,
         'domain_of': ['Image']} })
    file_name: str = Field(default=..., description="""Image file name""", json_schema_extra = { "linkml_meta": {'alias': 'file_name', 'domain_of': ['DataFile', 'Image']} })
    acquisition_date: Optional[str] = Field(default=None, description="""Date image was acquired""", json_schema_extra = { "linkml_meta": {'alias': 'acquisition_date', 'domain_of': ['Image']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    dimensions_x: Optional[QuantityValue] = Field(default=None, description="""Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_x', 'domain_of': ['TiltSeries', 'Image']} })
    dimensions_y: Optional[QuantityValue] = Field(default=None, description="""Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dimensions_y', 'domain_of': ['TiltSeries', 'Image']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    dose: Optional[QuantityValue] = Field(default=None, description="""Electron dose in e-/Å²""", json_schema_extra = { "linkml_meta": {'alias': 'dose', 'domain_of': ['Image', 'Micrograph']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ImageFeature(AttributeGroup):
    """
    Semantic annotations describing features identified in images using controlled vocabulary terms
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Only a list of terms, and no slot uses this class. For objects '
                      'located in a tomogram, with their method, confidence, authors '
                      'and files, use SpatialAnnotation.'],
         'from_schema': 'http://w3id.org/lambda/'})

    terms: Optional[list[OntologyTerm]] = Field(default=None, description="""Ontology terms describing features identified in the image""", json_schema_extra = { "linkml_meta": {'alias': 'terms', 'domain_of': ['ImageFeature', 'OntologyTerm']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SpatialAnnotation(NamedThing):
    """
    A statement that objects of one kind were located in a tomogram: what they are, how they were found, how far to trust it, and who did it. The geometry is elsewhere. Each AnnotationShape gives one representation (points, a mask, a mesh), and the shape's files hold the coordinates or voxels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal Annotation. The '
                      "portal's published shapes and files are AnnotationShape rows, "
                      'AnnotationShapeFileAssociation rows and DataFile records here.',
                      'Which tomograms an annotation applies to is recorded per file, '
                      'in AnnotationFileReconstructionAssociation, so one annotation '
                      'can apply to several reconstructions.',
                      'It says where things of a kind are, not what any protein does. '
                      'A GO term in annotated_object classifies the located objects; '
                      'it does not assert that a Protein has that location or '
                      'function, and must not be copied into ProteinAnnotation. '
                      'Assertions about a protein are made there, on their own '
                      'evidence.'],
         'exact_mappings': ['cdp:Annotation'],
         'from_schema': 'http://w3id.org/lambda/'})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    additional_properties: Optional[list[TextValue]] = Field(default=None, description="""Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_properties',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation']} })
    annotated_object: Optional[str] = Field(default=None, description="""Ontology or database term for the kind of object located, as a CURIE: GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for a protein, CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO for the specimen itself, support film, contamination and image artifacts.""", json_schema_extra = { "linkml_meta": {'alias': 'annotated_object',
         'close_mappings': ['cdp:Annotation.object_id'],
         'comments': ["Only the CURIE is stored; write the term's name in object_name.",
                      "Portal identifiers are normalized to this schema's prefixes: "
                      'UniProtKB:P03630 becomes uniprot:P03630, and PDB-7BLG becomes '
                      "pdb:7BLG. Where the source's own spelling has to be kept, put "
                      'it in additional_properties.'],
         'domain_of': ['SpatialAnnotation'],
         'recommended': True} })
    object_name: str = Field(default=..., description="""Name of the kind of object located, as the annotator gave it (e.g., cytosolic ribosome, membrane, microtubule)""", json_schema_extra = { "linkml_meta": {'alias': 'object_name',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.object_name']} })
    object_description: Optional[str] = Field(default=None, description="""Anything about the located objects that the name and state do not say""", json_schema_extra = { "linkml_meta": {'alias': 'object_description',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.object_description']} })
    object_state: Optional[str] = Field(default=None, description="""State of the located objects, where the annotation distinguishes one (e.g., apo, dimeric, 96 nm repeat, limiting membrane)""", json_schema_extra = { "linkml_meta": {'alias': 'object_state',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.object_state']} })
    object_count: Optional[int] = Field(default=None, description="""Number of objects located. 0 means they were looked for and none were found. Omit it when they were not counted, as for a mask of all membrane.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'object_count',
         'comments': ["The portal gives 0 for many masks, such as TS_026's membrane. "
                      'That is read here as not counted rather than none found, so '
                      'leave the field out instead of copying a 0 that comes with a '
                      'mask.'],
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.object_count']} })
    sample_component_id: Optional[str] = Field(default=None, description="""The constituent of the sample that the located objects are, where the sample's inventory lists it. This joins where an object is to what it is made of and what it binds.""", json_schema_extra = { "linkml_meta": {'alias': 'sample_component_id',
         'comments': ['The component has to belong to the sample that was imaged. '
                      "Nothing in the schema checks this, or that the component's kind "
                      'agrees with annotated_object.'],
         'domain_of': ['SpatialAnnotation']} })
    method_type: Optional[AnnotationMethodTypeEnum] = Field(default=None, description="""How far the annotation was made by hand or by software""", json_schema_extra = { "linkml_meta": {'alias': 'method_type',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.method_type']} })
    method_description: Optional[str] = Field(default=None, description="""How the annotation was made, in words (e.g., template matching followed by visual filtering)""", json_schema_extra = { "linkml_meta": {'alias': 'method_description',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.annotation_method']} })
    software_name: Optional[str] = Field(default=None, description="""Software used to make the annotation""", json_schema_extra = { "linkml_meta": {'alias': 'software_name',
         'domain_of': ['WorkflowRun', 'TiltSeriesAlignment', 'SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.annotation_software']} })
    workflow_id: Optional[str] = Field(default=None, description="""The workflow run that produced this annotation, such as a segmentation, template_matching or particle_picking run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'comments': ['Preferred over software_name alone, since the run can carry '
                      'parameters, inputs and outputs. Where both are given they must '
                      'agree.'],
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    method_links: Optional[list[AnnotationMethodLink]] = Field(default=None, description="""Links to the method's source code, model weights, documentation or website""", json_schema_extra = { "linkml_meta": {'alias': 'method_links', 'domain_of': ['SpatialAnnotation']} })
    ground_truth_status: Optional[bool] = Field(default=None, description="""Whether the annotator considers this annotation ground truth""", json_schema_extra = { "linkml_meta": {'alias': 'ground_truth_status',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.ground_truth_status']} })
    confidence_precision: Optional[QuantityValue] = Field(default=None, description="""Share of the located objects that are truly the object, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'confidence_precision',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.confidence_precision']} })
    confidence_recall: Optional[QuantityValue] = Field(default=None, description="""Share of the true objects that were located, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'confidence_recall',
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.confidence_recall']} })
    ground_truth_used: Optional[str] = Field(default=None, description="""What the precision and recall were measured against: another annotation, a file, or the authors' own estimate""", json_schema_extra = { "linkml_meta": {'alias': 'ground_truth_used',
         'comments': ['The portal defines this as a filename, but its published values '
                      'are text such as "author estimation".'],
         'domain_of': ['SpatialAnnotation'],
         'exact_mappings': ['cdp:Annotation.ground_truth_used']} })
    annotation_version: Optional[str] = Field(default=None, description="""Version of the annotation, as its source gives it (e.g., 1.0)""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_version', 'domain_of': ['SpatialAnnotation']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class AnnotationMethodLink(AttributeGroup):
    """
    A link to a resource for an annotation method: its code, trained model, documentation or website
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal '
                      'AnnotationMethodLink.'],
         'exact_mappings': ['cdp:AnnotationMethodLink'],
         'from_schema': 'http://w3id.org/lambda/'})

    link_url: str = Field(default=..., description="""Address of the resource""", json_schema_extra = { "linkml_meta": {'alias': 'link_url',
         'domain_of': ['AnnotationMethodLink'],
         'exact_mappings': ['cdp:AnnotationMethodLink.link']} })
    link_type: Optional[AnnotationMethodLinkTypeEnum] = Field(default=None, description="""What the link points at""", json_schema_extra = { "linkml_meta": {'alias': 'link_type',
         'domain_of': ['AnnotationMethodLink'],
         'exact_mappings': ['cdp:AnnotationMethodLink.link_type']} })
    link_name: Optional[str] = Field(default=None, description="""Readable name for the link (e.g., DeePiCt on GitHub)""", json_schema_extra = { "linkml_meta": {'alias': 'link_name',
         'comments': ["Corresponds to custom_name in the portal's annotation metadata "
                      'files.'],
         'domain_of': ['AnnotationMethodLink'],
         'exact_mappings': ['cdp:AnnotationMethodLink.name']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class AnnotationShape(NamedThing):
    """
    One geometric representation of a spatial annotation. An annotation can have several, such as the same ribosomes as oriented points and as an instance mask. The coordinates or voxels are in the files linked by AnnotationShapeFileAssociation.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Corresponds to a Biohub CryoET Data Portal AnnotationShape.'],
         'exact_mappings': ['cdp:AnnotationShape'],
         'from_schema': 'http://w3id.org/lambda/'})

    annotation_id: str = Field(default=..., description="""The spatial annotation this shape represents""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_id',
         'domain_of': ['AnnotationShape', 'SpatialAnnotationPersonAssociation']} })
    shape_type: AnnotationShapeTypeEnum = Field(default=..., description="""Kind of geometry""", json_schema_extra = { "linkml_meta": {'alias': 'shape_type',
         'domain_of': ['AnnotationShape'],
         'exact_mappings': ['cdp:AnnotationShape.shape_type']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class OntologyTerm(NamedThing):
    """
    A term from a controlled vocabulary or ontology
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    terms: Optional[list[OntologyTerm]] = Field(default=None, description="""Collection of ontology terms""", json_schema_extra = { "linkml_meta": {'alias': 'terms', 'domain_of': ['ImageFeature', 'OntologyTerm']} })
    label: Optional[str] = Field(default=None, description="""The human-readable label or name of the ontology term""", json_schema_extra = { "linkml_meta": {'alias': 'label', 'domain_of': ['Attribute', 'OntologyTerm']} })
    definition: Optional[str] = Field(default=None, description="""The formal definition or meaning of the ontology term""", json_schema_extra = { "linkml_meta": {'alias': 'definition', 'domain_of': ['OntologyTerm']} })
    ontology: Optional[str] = Field(default=None, description="""The ontology or controlled vocabulary this term comes from (e.g., GO, SO, UBERON)""", json_schema_extra = { "linkml_meta": {'alias': 'ontology', 'domain_of': ['OntologyTerm']} })
    id: str = Field(default=..., description="""Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.""", json_schema_extra = { "linkml_meta": {'alias': 'id', 'domain_of': ['Attribute', 'NamedThing']} })
    title: Optional[str] = Field(default=None, description="""A human-readable name or title for this entity""", json_schema_extra = { "linkml_meta": {'alias': 'title', 'domain_of': ['NamedThing'], 'slot_uri': 'dcterms:title'} })
    description: Optional[str] = Field(default=None, description="""A detailed textual description of this entity""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class MolecularComposition(AttributeGroup):
    """
    Molecular composition of a sample
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_entity_poly_segment',
                              'IHMCIF:_ihm_struct_assembly_details']})

    sequences: Optional[list[str]] = Field(default=None, description="""Amino acid or nucleotide sequences""", json_schema_extra = { "linkml_meta": {'alias': 'sequences', 'domain_of': ['MolecularComposition']} })
    modifications: Optional[list[str]] = Field(default=None, description="""Post-translational modifications or chemical modifications""", json_schema_extra = { "linkml_meta": {'alias': 'modifications',
         'domain_of': ['MolecularComposition',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    ligands: Optional[list[str]] = Field(default=None, description="""Bound ligands or cofactors, as free text. The structured form is SampleComponent.""", json_schema_extra = { "linkml_meta": {'alias': 'ligands', 'domain_of': ['MolecularComposition']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class BufferComposition(AttributeGroup):
    """
    Buffer composition for sample storage
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    ph: Optional[QuantityValue] = Field(default=None, description="""pH of the buffer (range: 0-14)""", json_schema_extra = { "linkml_meta": {'alias': 'ph', 'domain_of': ['MeasurementConditions', 'BufferComposition']} })
    components: Optional[list[str]] = Field(default=None, description="""Buffer components and their concentrations""", json_schema_extra = { "linkml_meta": {'alias': 'components', 'domain_of': ['BufferComposition']} })
    additives: Optional[list[str]] = Field(default=None, description="""Additional additives in the buffer""", json_schema_extra = { "linkml_meta": {'alias': 'additives', 'domain_of': ['BufferComposition', 'XRayPreparation']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class StorageConditions(AttributeGroup):
    """
    Storage conditions for samples
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    temperature: Optional[QuantityValue] = Field(default=None, description="""Storage temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature',
         'domain_of': ['MeasurementConditions',
                       'StorageConditions',
                       'ExperimentalConditions',
                       'MDSimulationParameters']} })
    duration: Optional[str] = Field(default=None, description="""Storage duration""", json_schema_extra = { "linkml_meta": {'alias': 'duration', 'domain_of': ['StorageConditions']} })
    atmosphere: Optional[str] = Field(default=None, description="""Storage atmosphere conditions""", json_schema_extra = { "linkml_meta": {'alias': 'atmosphere',
         'domain_of': ['StorageConditions', 'ExperimentalConditions']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class TechniqueSpecificPreparation(AttributeGroup):
    """
    Base class for technique-specific preparation details
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'abstract': True, 'from_schema': 'http://w3id.org/lambda/'})

    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class CryoEMPreparation(TechniqueSpecificPreparation):
    """
    Cryo-EM specific sample preparation
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    grid_type: Optional[GridTypeEnum] = Field(default=None, description="""Type of EM grid used""", json_schema_extra = { "linkml_meta": {'alias': 'grid_type',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.grid_type']} })
    support_film: Optional[str] = Field(default=None, description="""Support film type""", json_schema_extra = { "linkml_meta": {'alias': 'support_film',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.grid_support_film']} })
    hole_size: Optional[QuantityValue] = Field(default=None, description="""Hole size, typically specified in micrometers (range: 0.5-5.0). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'hole_size', 'domain_of': ['CryoEMPreparation']} })
    vitrification_method: Optional[VitrificationMethodEnum] = Field(default=None, description="""Method used for vitrification""", json_schema_extra = { "linkml_meta": {'alias': 'vitrification_method',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.method']} })
    blot_time: Optional[QuantityValue] = Field(default=None, description="""Blotting time, typically specified in seconds (range: 0.5-10.0). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'blot_time',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.time_resolved_state']} })
    blot_force: Optional[QuantityValue] = Field(default=None, description="""Blotting force setting""", json_schema_extra = { "linkml_meta": {'alias': 'blot_force', 'domain_of': ['CryoEMPreparation']} })
    humidity_percentage: Optional[QuantityValue] = Field(default=None, description="""Chamber humidity during vitrification (range: 0-100), typically specified as a percentage. Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'humidity_percentage',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.chamber_humidity']} })
    chamber_temperature: Optional[QuantityValue] = Field(default=None, description="""Chamber temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'chamber_temperature',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.chamber_temperature']} })
    grid_material: Optional[GridMaterialEnum] = Field(default=None, description="""Grid material""", json_schema_extra = { "linkml_meta": {'alias': 'grid_material',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.grid_material']} })
    glow_discharge_applied: Optional[bool] = Field(default=None, description="""Whether glow discharge treatment was applied""", json_schema_extra = { "linkml_meta": {'alias': 'glow_discharge_applied',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.pretreatment_type']} })
    glow_discharge_time: Optional[QuantityValue] = Field(default=None, description="""Glow discharge time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'glow_discharge_time',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.pretreatment_time']} })
    glow_discharge_current: Optional[QuantityValue] = Field(default=None, description="""Glow discharge current, typically specified in milliamperes. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'glow_discharge_current', 'domain_of': ['CryoEMPreparation']} })
    glow_discharge_atmosphere: Optional[str] = Field(default=None, description="""Glow discharge atmosphere (air, amylamine)""", json_schema_extra = { "linkml_meta": {'alias': 'glow_discharge_atmosphere',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.pretreatment_atmosphere']} })
    glow_discharge_pressure: Optional[QuantityValue] = Field(default=None, description="""Glow discharge pressure, typically specified in millibars. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'glow_discharge_pressure',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_sample_support.pretreatment_pressure']} })
    vitrification_instrument: Optional[str] = Field(default=None, description="""Vitrification instrument used (e.g., Vitrobot)""", json_schema_extra = { "linkml_meta": {'alias': 'vitrification_instrument',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.instrument']} })
    blot_number: Optional[QuantityValue] = Field(default=None, description="""Number of blots applied""", json_schema_extra = { "linkml_meta": {'alias': 'blot_number', 'domain_of': ['CryoEMPreparation']} })
    wait_time: Optional[QuantityValue] = Field(default=None, description="""Wait time before blotting, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wait_time', 'domain_of': ['CryoEMPreparation']} })
    blotter_height: Optional[QuantityValue] = Field(default=None, description="""Blotter height setting. Data providers may include unit information in the QuantityValue if needed.""", json_schema_extra = { "linkml_meta": {'alias': 'blotter_height', 'domain_of': ['CryoEMPreparation']} })
    blotter_setting: Optional[QuantityValue] = Field(default=None, description="""Blotter setting value. Data providers may include unit information in the QuantityValue if needed.""", json_schema_extra = { "linkml_meta": {'alias': 'blotter_setting', 'domain_of': ['CryoEMPreparation']} })
    sample_applied_volume: Optional[QuantityValue] = Field(default=None, description="""Volume of sample applied, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'sample_applied_volume', 'domain_of': ['CryoEMPreparation']} })
    ethane_temperature: Optional[QuantityValue] = Field(default=None, description="""Ethane temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'ethane_temperature',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.cryogen_name']} })
    plasma_treatment: Optional[str] = Field(default=None, description="""Plasma treatment details""", json_schema_extra = { "linkml_meta": {'alias': 'plasma_treatment', 'domain_of': ['CryoEMPreparation']} })
    cryogen: Optional[str] = Field(default=None, description="""Cryogen the grid was plunged into (ETHANE, ETHANE-PROPANE, NITROGEN)""", json_schema_extra = { "linkml_meta": {'alias': 'cryogen',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_vitrification.cryogen_name']} })
    stain_material: Optional[str] = Field(default=None, description="""Negative stain or other stain applied (uranyl acetate, ammonium molybdate)""", json_schema_extra = { "linkml_meta": {'alias': 'stain_material',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_staining.material']} })
    stain_type: Optional[str] = Field(default=None, description="""Kind of staining: NEGATIVE or POSITIVE""", json_schema_extra = { "linkml_meta": {'alias': 'stain_type',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_staining.type']} })
    embedding_material: Optional[str] = Field(default=None, description="""Embedding medium (trehalose, glucose, tannin, vitreous ice is not embedding)""", json_schema_extra = { "linkml_meta": {'alias': 'embedding_material',
         'domain_of': ['CryoEMPreparation'],
         'exact_mappings': ['mmCIF:_em_embedding.material']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class CrystallizationConditions(AttributeGroup):
    """
    Crystal growth conditions for X-ray crystallography (NSLS2 Crystallization mapping)
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    method: Optional[CrystallizationMethodEnum] = Field(default=None, description="""Crystallization method used""", json_schema_extra = { "linkml_meta": {'alias': 'method',
         'domain_of': ['CrystallizationConditions'],
         'exact_mappings': ['nsls2:Method', 'mmCIF:_exptl_crystal_grow.method']} })
    crystallization_conditions: Optional[str] = Field(default=None, description="""Complete description of crystallization conditions including precipitant, pH, salts""", json_schema_extra = { "linkml_meta": {'alias': 'crystallization_conditions',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation'],
         'exact_mappings': ['nsls2:Conditions',
                            'mmCIF:_exptl_crystal_grow.pdbx_details']} })
    drop_volume: Optional[QuantityValue] = Field(default=None, description="""Total drop volume, typically specified in nanoliters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'drop_volume',
         'domain_of': ['CrystallizationConditions'],
         'exact_mappings': ['nsls2:Drop_Volume']} })
    protein_concentration: Optional[QuantityValue] = Field(default=None, description="""Protein concentration for crystallization in mg/mL""", json_schema_extra = { "linkml_meta": {'alias': 'protein_concentration', 'domain_of': ['CrystallizationConditions']} })
    crystal_size_um: Optional[str] = Field(default=None, description="""Crystal dimensions in micrometers (length x width x height)""", json_schema_extra = { "linkml_meta": {'alias': 'crystal_size_um',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation'],
         'exact_mappings': ['nsls2:Crystal_Size']} })
    cryo_protectant: Optional[str] = Field(default=None, description="""Cryoprotectant used for crystal cooling""", json_schema_extra = { "linkml_meta": {'alias': 'cryo_protectant',
         'domain_of': ['CrystallizationConditions'],
         'exact_mappings': ['nsls2:Cryo_Protectant']} })
    crystal_id: Optional[str] = Field(default=None, description="""Identifier for the specific crystal used""", json_schema_extra = { "linkml_meta": {'alias': 'crystal_id',
         'domain_of': ['CrystallizationConditions'],
         'exact_mappings': ['nsls2:Crystal_ID']} })
    screen_name: Optional[str] = Field(default=None, description="""Name of crystallization screen used""", json_schema_extra = { "linkml_meta": {'alias': 'screen_name',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    temperature_c: Optional[QuantityValue] = Field(default=None, description="""Crystallization temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature_c',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    drop_ratio_protein_to_reservoir: Optional[str] = Field(default=None, description="""Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)""", json_schema_extra = { "linkml_meta": {'alias': 'drop_ratio_protein_to_reservoir',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    reservoir_volume_ul: Optional[QuantityValue] = Field(default=None, description="""Reservoir volume, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'reservoir_volume_ul',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    seeding_type: Optional[str] = Field(default=None, description="""Type of seeding used (micro, macro, streak)""", json_schema_extra = { "linkml_meta": {'alias': 'seeding_type',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    seed_stock_dilution: Optional[str] = Field(default=None, description="""Dilution factor for seed stock""", json_schema_extra = { "linkml_meta": {'alias': 'seed_stock_dilution',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class XRayPreparation(TechniqueSpecificPreparation):
    """
    X-ray crystallography specific preparation
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    protein_concentration_mg_per_ml: Optional[QuantityValue] = Field(default=None, description="""Protein concentration for crystallization in mg/mL""", json_schema_extra = { "linkml_meta": {'alias': 'protein_concentration_mg_per_ml', 'domain_of': ['XRayPreparation']} })
    protein_buffer: Optional[str] = Field(default=None, description="""Buffer composition for protein solution""", json_schema_extra = { "linkml_meta": {'alias': 'protein_buffer', 'domain_of': ['XRayPreparation']} })
    additives: Optional[str] = Field(default=None, description="""Additives mixed with protein before crystallization""", json_schema_extra = { "linkml_meta": {'alias': 'additives', 'domain_of': ['BufferComposition', 'XRayPreparation']} })
    crystallization_method: Optional[CrystallizationMethodEnum] = Field(default=None, description="""Method used for crystallization""", json_schema_extra = { "linkml_meta": {'alias': 'crystallization_method',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['mmCIF:_exptl_crystal_grow.method']} })
    crystallization_conditions: Optional[CrystallizationConditions] = Field(default=None, description="""Detailed crystallization conditions""", json_schema_extra = { "linkml_meta": {'alias': 'crystallization_conditions',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    screen_name: Optional[str] = Field(default=None, description="""Name of crystallization screen used""", json_schema_extra = { "linkml_meta": {'alias': 'screen_name',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    temperature_c: Optional[QuantityValue] = Field(default=None, description="""Crystallization temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature_c',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation'],
         'exact_mappings': ['mmCIF:_exptl_crystal_grow.temp']} })
    drop_ratio_protein_to_reservoir: Optional[str] = Field(default=None, description="""Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)""", json_schema_extra = { "linkml_meta": {'alias': 'drop_ratio_protein_to_reservoir',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    drop_volume_nl: Optional[QuantityValue] = Field(default=None, description="""Total drop volume, typically specified in nanoliters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'drop_volume_nl', 'domain_of': ['XRayPreparation']} })
    reservoir_volume_ul: Optional[QuantityValue] = Field(default=None, description="""Reservoir volume, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'reservoir_volume_ul',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    seeding_type: Optional[str] = Field(default=None, description="""Type of seeding used (micro, macro, streak)""", json_schema_extra = { "linkml_meta": {'alias': 'seeding_type',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    seed_stock_dilution: Optional[str] = Field(default=None, description="""Dilution factor for seed stock""", json_schema_extra = { "linkml_meta": {'alias': 'seed_stock_dilution',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    initial_hit_condition: Optional[str] = Field(default=None, description="""Description of initial crystallization hit condition""", json_schema_extra = { "linkml_meta": {'alias': 'initial_hit_condition', 'domain_of': ['XRayPreparation']} })
    optimization_strategy: Optional[str] = Field(default=None, description="""Strategy used to optimize crystals""", json_schema_extra = { "linkml_meta": {'alias': 'optimization_strategy', 'domain_of': ['XRayPreparation']} })
    optimized_condition: Optional[str] = Field(default=None, description="""Final optimized crystallization condition""", json_schema_extra = { "linkml_meta": {'alias': 'optimized_condition', 'domain_of': ['XRayPreparation']} })
    crystal_size_um: Optional[str] = Field(default=None, description="""Crystal dimensions in micrometers""", json_schema_extra = { "linkml_meta": {'alias': 'crystal_size_um',
         'domain_of': ['CrystallizationConditions', 'XRayPreparation']} })
    cryoprotectant: Optional[str] = Field(default=None, description="""Cryoprotectant used""", json_schema_extra = { "linkml_meta": {'alias': 'cryoprotectant', 'domain_of': ['XRayPreparation']} })
    cryoprotectant_concentration: Optional[QuantityValue] = Field(default=None, description="""Cryoprotectant concentration, typically specified as a percentage. Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'cryoprotectant_concentration', 'domain_of': ['XRayPreparation']} })
    soak_compound: Optional[str] = Field(default=None, description="""Compound used for soaking (ligand, heavy atom)""", json_schema_extra = { "linkml_meta": {'alias': 'soak_compound', 'domain_of': ['XRayPreparation']} })
    soak_conditions: Optional[str] = Field(default=None, description="""Conditions for crystal soaking""", json_schema_extra = { "linkml_meta": {'alias': 'soak_conditions', 'domain_of': ['XRayPreparation']} })
    mounting_method: Optional[str] = Field(default=None, description="""Crystal mounting method""", json_schema_extra = { "linkml_meta": {'alias': 'mounting_method',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['nsls2:Mount_Type']} })
    flash_cooling_method: Optional[str] = Field(default=None, description="""Flash cooling protocol""", json_schema_extra = { "linkml_meta": {'alias': 'flash_cooling_method', 'domain_of': ['XRayPreparation']} })
    crystal_notes: Optional[str] = Field(default=None, description="""Additional notes about crystal quality and handling""", json_schema_extra = { "linkml_meta": {'alias': 'crystal_notes', 'domain_of': ['XRayPreparation']} })
    loop_size: Optional[QuantityValue] = Field(default=None, description="""Loop size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'loop_size',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['nsls2:Loop_Size']} })
    mounting_temperature: Optional[QuantityValue] = Field(default=None, description="""Temperature during mounting, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'mounting_temperature',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['nsls2:Temperature']} })
    crystallization_ph: Optional[float] = Field(default=None, description="""pH of the crystallization condition""", json_schema_extra = { "linkml_meta": {'alias': 'crystallization_ph',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['mmCIF:_exptl_crystal_grow.pH']} })
    matthews_coefficient: Optional[QuantityValue] = Field(default=None, description="""Matthews coefficient V_M of the crystal, in cubic angstroms per dalton""", json_schema_extra = { "linkml_meta": {'alias': 'matthews_coefficient',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['mmCIF:_exptl_crystal.density_Matthews']} })
    solvent_content_percent: Optional[float] = Field(default=None, description="""Solvent content of the crystal, as a percentage of its volume""", json_schema_extra = { "linkml_meta": {'alias': 'solvent_content_percent',
         'domain_of': ['XRayPreparation'],
         'exact_mappings': ['mmCIF:_exptl_crystal.density_percent_sol']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class SAXSPreparation(TechniqueSpecificPreparation):
    """
    SAXS/WAXS specific preparation
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_sas_restraint']})

    concentration_series: Optional[QuantityValue] = Field(default=None, description="""Concentration values for series measurements""", json_schema_extra = { "linkml_meta": {'alias': 'concentration_series', 'domain_of': ['SAXSPreparation']} })
    buffer_matching_protocol: Optional[str] = Field(default=None, description="""Protocol for buffer matching""", json_schema_extra = { "linkml_meta": {'alias': 'buffer_matching_protocol', 'domain_of': ['SAXSPreparation']} })
    sample_cell_type: Optional[str] = Field(default=None, description="""Type of sample cell used""", json_schema_extra = { "linkml_meta": {'alias': 'sample_cell_type', 'domain_of': ['SAXSPreparation']} })
    cell_path_length: Optional[QuantityValue] = Field(default=None, description="""Path length, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'cell_path_length', 'domain_of': ['SAXSPreparation']} })
    temperature_control: Optional[str] = Field(default=None, description="""Temperature control settings""", json_schema_extra = { "linkml_meta": {'alias': 'temperature_control', 'domain_of': ['SAXSPreparation']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ExperimentalConditions(AttributeGroup):
    """
    Environmental and experimental conditions
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    temperature: Optional[QuantityValue] = Field(default=None, description="""Temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature',
         'domain_of': ['MeasurementConditions',
                       'StorageConditions',
                       'ExperimentalConditions',
                       'MDSimulationParameters']} })
    humidity: Optional[QuantityValue] = Field(default=None, description="""Humidity, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'humidity', 'domain_of': ['ExperimentalConditions']} })
    pressure: Optional[QuantityValue] = Field(default=None, description="""Pressure, typically specified in kilopascals (kPa). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pressure',
         'domain_of': ['ExperimentalConditions', 'MDSimulationParameters']} })
    atmosphere: Optional[str] = Field(default=None, description="""Atmosphere composition""", json_schema_extra = { "linkml_meta": {'alias': 'atmosphere',
         'domain_of': ['StorageConditions', 'ExperimentalConditions']} })
    beam_energy: Optional[QuantityValue] = Field(default=None, description="""Beam energy, typically specified in kiloelectronvolts (keV). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_energy', 'domain_of': ['XRFImage', 'ExperimentalConditions']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class DataCollectionStrategy(AttributeGroup):
    """
    Strategy for data collection
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    collection_mode: Optional[CollectionModeEnum] = Field(default=None, description="""Mode of data collection""", json_schema_extra = { "linkml_meta": {'alias': 'collection_mode', 'domain_of': ['DataCollectionStrategy']} })
    total_frames: Optional[QuantityValue] = Field(default=None, description="""Total number of frames/images""", json_schema_extra = { "linkml_meta": {'alias': 'total_frames', 'domain_of': ['DataCollectionStrategy']} })
    frame_rate: Optional[QuantityValue] = Field(default=None, description="""Frame rate, typically specified in frames per second. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'frame_rate', 'domain_of': ['DataCollectionStrategy']} })
    total_dose: Optional[QuantityValue] = Field(default=None, description="""Total electron dose for cryo-EM, typically specified in electrons per Angstrom squared (e⁻/Å²). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_dose',
         'domain_of': ['ExperimentRun',
                       'TiltSeriesAcquisition',
                       'DataCollectionStrategy']} })
    dose_per_frame: Optional[QuantityValue] = Field(default=None, description="""Dose per frame, typically specified in electrons per Angstrom squared (e⁻/Å²). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'dose_per_frame', 'domain_of': ['Movie', 'DataCollectionStrategy']} })
    wavelength_a: Optional[QuantityValue] = Field(default=None, description="""X-ray wavelength, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'wavelength_a',
         'aliases': ['wavelength'],
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_radiation_wavelength.wavelength']} })
    detector_mode: Optional[DetectorModeEnum] = Field(default=None, description="""Detector operating mode used during this experiment""", json_schema_extra = { "linkml_meta": {'alias': 'detector_mode',
         'comments': ['For cryo-EM: counting, integrating, or super_resolution',
                      'Detector technology, manufacturer, and model are specified in '
                      'the Instrument'],
         'domain_of': ['CryoEMInstrument', 'DataCollectionStrategy']} })
    pixel_size_calibrated: Optional[QuantityValue] = Field(default=None, description="""Calibrated pixel size for this experiment, typically specified in Angstroms (Å) per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size_calibrated',
         'comments': ['For cryo-EM: depends on magnification (Å/pixel)',
                      'For X-ray: typically mm/pixel or µm/pixel',
                      'Physical pixel size is hardware spec stored in Instrument'],
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_em_image_recording.calibrated_pixel_size']} })
    detector_distance_mm: Optional[QuantityValue] = Field(default=None, description="""Detector distance, typically specified in millimeters. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'detector_distance_mm',
         'aliases': ['detector_distance'],
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_detector.distance']} })
    beam_center_x_px: Optional[QuantityValue] = Field(default=None, description="""Beam center X coordinate in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_x_px',
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_detector.beam_center_x']} })
    beam_center_y_px: Optional[QuantityValue] = Field(default=None, description="""Beam center Y coordinate in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_y_px',
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_detector.beam_center_y']} })
    beam_center_pixels: Optional[BeamCenterPixels] = Field(default=None, description="""Combined beam center pixel coordinates as reported by systems such as NSLS-II AMX. Use beam_center_x_px and beam_center_y_px when coordinates are represented as separate strategy values.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_center_pixels',
         'aliases': ['beam_center'],
         'domain_of': ['ExperimentRun', 'DataCollectionStrategy']} })
    beam_size_um: Optional[QuantityValue] = Field(default=None, description="""Beam size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'beam_size_um', 'domain_of': ['DataCollectionStrategy']} })
    energy: Optional[QuantityValue] = Field(default=None, description="""X-ray beam energy for this data collection strategy. Data providers may specify eV, keV, or another appropriate energy unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'energy',
         'aliases': ['beam_energy'],
         'domain_of': ['SANSSource', 'ExperimentRun', 'DataCollectionStrategy'],
         'exact_mappings': ['nsls2:Energy']} })
    flux_photons_per_s: Optional[QuantityValue] = Field(default=None, description="""Photon flux, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'flux_photons_per_s',
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_source.pdbx_flux']} })
    transmission_percent: Optional[QuantityValue] = Field(default=None, description="""Beam transmission, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'transmission_percent',
         'aliases': ['attenuation'],
         'domain_of': ['DataCollectionStrategy']} })
    attenuator: Optional[str] = Field(default=None, description="""Attenuator setting used""", json_schema_extra = { "linkml_meta": {'alias': 'attenuator',
         'domain_of': ['SANSConfiguration', 'DataCollectionStrategy']} })
    temperature_k: Optional[QuantityValue] = Field(default=None, description="""Data collection temperature, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'temperature_k',
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn.ambient_temp']} })
    oscillation_per_image_deg: Optional[QuantityValue] = Field(default=None, description="""Oscillation angle per image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'oscillation_per_image_deg',
         'aliases': ['oscillation_width'],
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_scan.angle_increment']} })
    sweep_start: Optional[QuantityValue] = Field(default=None, description="""Starting angle of an X-ray oscillation sweep, typically specified in degrees.""", json_schema_extra = { "linkml_meta": {'alias': 'sweep_start',
         'domain_of': ['ExperimentRun', 'DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_scan_axis.angle_start']} })
    sweep_end: Optional[QuantityValue] = Field(default=None, description="""Ending angle of an X-ray oscillation sweep, typically specified in degrees.""", json_schema_extra = { "linkml_meta": {'alias': 'sweep_end', 'domain_of': ['ExperimentRun', 'DataCollectionStrategy']} })
    total_rotation_deg: Optional[QuantityValue] = Field(default=None, description="""Total rotation range, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'total_rotation_deg',
         'domain_of': ['DataCollectionStrategy'],
         'exact_mappings': ['mmCIF:_diffrn_scan_axis.angle_range']} })
    exposure_time: Optional[QuantityValue] = Field(default=None, description="""Exposure time per image, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'exposure_time',
         'domain_of': ['ExperimentRun',
                       'Image',
                       'ExperimentalConditions',
                       'DataCollectionStrategy'],
         'exact_mappings': ['nsls2:Exposure_time', 'ispyb:DataCollection.exposureTime']} })
    strategy_notes: Optional[str] = Field(default=None, description="""Notes about data collection strategy""", json_schema_extra = { "linkml_meta": {'alias': 'strategy_notes', 'domain_of': ['DataCollectionStrategy']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class BeamCenterPixels(AttributeGroup):
    """
    Combined beam center coordinates in detector pixel units
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    xbeam: Optional[QuantityValue] = Field(default=None, description="""Beam center X coordinate in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'xbeam',
         'aliases': ['x', 'beam_center_x_px'],
         'domain_of': ['BeamCenterPixels'],
         'exact_mappings': ['nsls2:Beam_xy_x',
                            'imgCIF:_diffrn_detector.beam_center_x',
                            'mmCIF:_diffrn_detector.beam_center_x',
                            'ispyb:DataCollection.xBeam']} })
    ybeam: Optional[QuantityValue] = Field(default=None, description="""Beam center Y coordinate in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'ybeam',
         'aliases': ['y', 'beam_center_y_px'],
         'domain_of': ['BeamCenterPixels'],
         'exact_mappings': ['nsls2:Beam_xy_y',
                            'imgCIF:_diffrn_detector.beam_center_y',
                            'mmCIF:_diffrn_detector.beam_center_y',
                            'ispyb:DataCollection.yBeam']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class QualityMetrics(AttributeGroup):
    """
    Quality metrics for experiments
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_ensemble_info',
                              'IHMCIF:_ihm_sas_restraint',
                              'IHMCIF:_ihm_3dem_restraint']})

    resolution: Optional[QuantityValue] = Field(default=None, description="""Resolution, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution', 'domain_of': ['ExperimentRun', 'QualityMetrics']} })
    resolution_high_shell_a: Optional[QuantityValue] = Field(default=None, description="""High resolution shell limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_high_shell_a', 'domain_of': ['QualityMetrics']} })
    resolution_low_a: Optional[QuantityValue] = Field(default=None, description="""Low resolution limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_low_a', 'domain_of': ['QualityMetrics']} })
    completeness: Optional[QuantityValue] = Field(default=None, description="""Data completeness, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'completeness', 'domain_of': ['QualityMetrics']} })
    completeness_high_res_shell_percent: Optional[QuantityValue] = Field(default=None, description="""Completeness in highest resolution shell, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'completeness_high_res_shell_percent',
         'domain_of': ['QualityMetrics']} })
    signal_to_noise: Optional[QuantityValue] = Field(default=None, description="""Signal to noise ratio""", json_schema_extra = { "linkml_meta": {'alias': 'signal_to_noise', 'domain_of': ['QualityMetrics']} })
    mean_i_over_sigma_i: Optional[QuantityValue] = Field(default=None, description="""Mean I/sigma(I)""", json_schema_extra = { "linkml_meta": {'alias': 'mean_i_over_sigma_i', 'domain_of': ['QualityMetrics']} })
    space_group: Optional[str] = Field(default=None, description="""Crystallographic space group""", json_schema_extra = { "linkml_meta": {'alias': 'space_group',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_symmetry.space_group_name_H-M']} })
    unit_cell_a: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter a, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_a',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.length_a']} })
    unit_cell_b: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter b, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_b',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.length_b']} })
    unit_cell_c: Optional[QuantityValue] = Field(default=None, description="""Unit cell parameter c, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_c',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.length_c']} })
    unit_cell_alpha: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle alpha, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_alpha',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.angle_alpha']} })
    unit_cell_beta: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle beta, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_beta',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.angle_beta']} })
    unit_cell_gamma: Optional[QuantityValue] = Field(default=None, description="""Unit cell angle gamma, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'unit_cell_gamma',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_cell.angle_gamma']} })
    multiplicity: Optional[QuantityValue] = Field(default=None, description="""Data multiplicity (redundancy)""", json_schema_extra = { "linkml_meta": {'alias': 'multiplicity',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns.pdbx_redundancy']} })
    cc_half: Optional[QuantityValue] = Field(default=None, description="""Half-set correlation coefficient CC(1/2)""", json_schema_extra = { "linkml_meta": {'alias': 'cc_half',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns.pdbx_CC_half']} })
    r_merge: Optional[QuantityValue] = Field(default=None, description="""Rmerge - merge R-factor""", json_schema_extra = { "linkml_meta": {'alias': 'r_merge',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_reflns.pdbx_Rmerge_I_obs']} })
    r_pim: Optional[QuantityValue] = Field(default=None, description="""Rpim - precision-indicating merging R-factor""", json_schema_extra = { "linkml_meta": {'alias': 'r_pim',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_reflns.pdbx_Rpim_I_all']} })
    wilson_b_factor_a2: Optional[QuantityValue] = Field(default=None, description="""Wilson B-factor in Angstroms squared""", json_schema_extra = { "linkml_meta": {'alias': 'wilson_b_factor_a2',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_reflns.B_iso_Wilson_estimate']} })
    anomalous_used: Optional[bool] = Field(default=None, description="""Whether anomalous signal was used""", json_schema_extra = { "linkml_meta": {'alias': 'anomalous_used', 'domain_of': ['QualityMetrics']} })
    anom_corr: Optional[QuantityValue] = Field(default=None, description="""Anomalous correlation""", json_schema_extra = { "linkml_meta": {'alias': 'anom_corr',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_reflns.pdbx_CC_half_anomalous']} })
    anom_sig_ano: Optional[QuantityValue] = Field(default=None, description="""Anomalous signal strength""", json_schema_extra = { "linkml_meta": {'alias': 'anom_sig_ano', 'domain_of': ['QualityMetrics']} })
    r_work: Optional[QuantityValue] = Field(default=None, description="""Refinement R-factor (working set)""", json_schema_extra = { "linkml_meta": {'alias': 'r_work',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_refine.ls_R_factor_R_work']} })
    r_free: Optional[QuantityValue] = Field(default=None, description="""R-free (test set)""", json_schema_extra = { "linkml_meta": {'alias': 'r_free',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_refine.ls_R_factor_R_free']} })
    ramachandran_favored_percent: Optional[QuantityValue] = Field(default=None, description="""Percentage of residues in favored Ramachandran regions""", json_schema_extra = { "linkml_meta": {'alias': 'ramachandran_favored_percent',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_pdbx_struct_quality.ramachandran_favored']} })
    ramachandran_outliers_percent: Optional[QuantityValue] = Field(default=None, description="""Percentage of Ramachandran outliers""", json_schema_extra = { "linkml_meta": {'alias': 'ramachandran_outliers_percent',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_pdbx_struct_quality.ramachandran_outliers']} })
    clashscore: Optional[QuantityValue] = Field(default=None, description="""MolProbity clashscore""", json_schema_extra = { "linkml_meta": {'alias': 'clashscore',
         'domain_of': ['WorkflowRun', 'QualityMetrics'],
         'exact_mappings': ['mmCIF:_pdbx_struct_quality.clashscore']} })
    molprobity_score: Optional[QuantityValue] = Field(default=None, description="""Overall MolProbity score""", json_schema_extra = { "linkml_meta": {'alias': 'molprobity_score', 'domain_of': ['QualityMetrics']} })
    average_b_factor_a2: Optional[QuantityValue] = Field(default=None, description="""Average B-factor in Angstroms squared""", json_schema_extra = { "linkml_meta": {'alias': 'average_b_factor_a2',
         'domain_of': ['QualityMetrics'],
         'exact_mappings': ['mmCIF:_refine.B_iso_mean']} })
    i_zero: Optional[QuantityValue] = Field(default=None, description="""Forward scattering intensity I(0)""", json_schema_extra = { "linkml_meta": {'alias': 'i_zero', 'domain_of': ['QualityMetrics']} })
    rg: Optional[QuantityValue] = Field(default=None, description="""Radius of gyration, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'rg',
         'close_mappings': ['IHMCIF:_ihm_sas_restraint.radius_of_gyration'],
         'domain_of': ['QualityMetrics']} })
    grid_quality: Optional[CryoEMQualityMetrics] = Field(default=None, description="""Cryo-EM specific quality assessments of the imaged grid (ice contamination, ice quality, particle concentration)""", json_schema_extra = { "linkml_meta": {'alias': 'grid_quality', 'domain_of': ['QualityMetrics']} })
    r_factor: Optional[QuantityValue] = Field(default=None, description="""R-factor for crystallography (deprecated, use r_work)""", json_schema_extra = { "linkml_meta": {'alias': 'r_factor', 'domain_of': ['QualityMetrics']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ComputeResources(AttributeGroup):
    """
    Computational resources used
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    cpu_hours: Optional[QuantityValue] = Field(default=None, description="""CPU hours used, measured in hours. Data providers may specify alternative time units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'cpu_hours', 'domain_of': ['ComputeResources']} })
    gpu_hours: Optional[QuantityValue] = Field(default=None, description="""GPU hours used, measured in hours. Data providers may specify alternative time units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'gpu_hours', 'domain_of': ['ComputeResources']} })
    memory_gb: Optional[QuantityValue] = Field(default=None, description="""Maximum memory used, typically specified in gigabytes (GB). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'memory_gb', 'domain_of': ['ComputeResources']} })
    storage_gb: Optional[QuantityValue] = Field(default=None, description="""Storage used, typically specified in gigabytes (GB). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'storage_gb', 'domain_of': ['ComputeResources']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class CryoEMQualityMetrics(AttributeGroup):
    """
    Cryo-EM specific quality assessments recorded during or after data collection
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    ice_contamination: Optional[IceContaminationEnum] = Field(default=None, description="""Assessment of ice contamination level on the cryo-EM grid""", json_schema_extra = { "linkml_meta": {'alias': 'ice_contamination', 'domain_of': ['CryoEMQualityMetrics']} })
    ice_quality: Optional[IceQualityEnum] = Field(default=None, description="""Assessment of vitreous ice thickness/quality for data collection""", json_schema_extra = { "linkml_meta": {'alias': 'ice_quality', 'domain_of': ['CryoEMQualityMetrics']} })
    particle_concentration: Optional[ParticleConcentrationEnum] = Field(default=None, description="""Assessment of particle concentration on the cryo-EM grid""", json_schema_extra = { "linkml_meta": {'alias': 'particle_concentration', 'domain_of': ['CryoEMQualityMetrics']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class MotionCorrectionParameters(AttributeGroup):
    """
    Parameters specific to motion correction workflows
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    patch_size: Optional[QuantityValue] = Field(default=None, description="""Patch size for local motion correction""", json_schema_extra = { "linkml_meta": {'alias': 'patch_size', 'domain_of': ['MotionCorrectionParameters']} })
    binning: Optional[QuantityValue] = Field(default=None, description="""Binning factor applied during motion correction. This must be a positive float value (e.g., 1, 1.5, 2, 3).""", json_schema_extra = { "linkml_meta": {'alias': 'binning', 'domain_of': ['MotionCorrectionParameters']} })
    dose_weighting: Optional[bool] = Field(default=None, description="""Whether dose weighting was applied""", json_schema_extra = { "linkml_meta": {'alias': 'dose_weighting', 'domain_of': ['MotionCorrectionParameters']} })
    bfactor_dose_weighting: Optional[QuantityValue] = Field(default=None, description="""B-factor for dose weighting, typically specified in Angstroms squared. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'bfactor_dose_weighting', 'domain_of': ['MotionCorrectionParameters']} })
    anisotropic_correction: Optional[bool] = Field(default=None, description="""Whether anisotropic motion correction was applied""", json_schema_extra = { "linkml_meta": {'alias': 'anisotropic_correction', 'domain_of': ['MotionCorrectionParameters']} })
    frame_grouping: Optional[QuantityValue] = Field(default=None, description="""Number of frames grouped together""", json_schema_extra = { "linkml_meta": {'alias': 'frame_grouping', 'domain_of': ['MotionCorrectionParameters']} })
    output_binning: Optional[QuantityValue] = Field(default=None, description="""Output binning factor. This must be a positive float value (e.g., 1, 1.5, 2, 3).""", json_schema_extra = { "linkml_meta": {'alias': 'output_binning', 'domain_of': ['MotionCorrectionParameters']} })
    drift_total: Optional[QuantityValue] = Field(default=None, description="""Total drift, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'drift_total', 'domain_of': ['MotionCorrectionParameters']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class CTFEstimationParameters(AttributeGroup):
    """
    Parameters specific to CTF estimation workflows
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    defocus_search_min: Optional[QuantityValue] = Field(default=None, description="""Minimum defocus search range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_search_min', 'domain_of': ['CTFEstimationParameters']} })
    defocus_search_max: Optional[QuantityValue] = Field(default=None, description="""Maximum defocus search range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_search_max', 'domain_of': ['CTFEstimationParameters']} })
    defocus_step: Optional[QuantityValue] = Field(default=None, description="""Defocus search step, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'defocus_step', 'domain_of': ['CTFEstimationParameters']} })
    amplitude_contrast: Optional[QuantityValue] = Field(default=None, description="""Amplitude contrast value""", json_schema_extra = { "linkml_meta": {'alias': 'amplitude_contrast', 'domain_of': ['CTFEstimationParameters']} })
    cs_used_in_estimation: Optional[QuantityValue] = Field(default=None, description="""Spherical aberration (Cs) value used during CTF estimation, typically specified in millimeters; may differ from instrument specification. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'cs_used_in_estimation', 'domain_of': ['CTFEstimationParameters']} })
    voltage_used_in_estimation: Optional[QuantityValue] = Field(default=None, description="""Accelerating voltage value used during CTF estimation, typically specified in kilovolts (kV); may differ from instrument specification. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'voltage_used_in_estimation',
         'domain_of': ['CTFEstimationParameters']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ParticlePickingParameters(AttributeGroup):
    """
    Parameters specific to particle picking workflows
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    picking_method: Optional[str] = Field(default=None, description="""Method used (manual, template_matching, deep_learning, LoG, Topaz, other)""", json_schema_extra = { "linkml_meta": {'alias': 'picking_method', 'domain_of': ['ParticlePickingParameters']} })
    box_size: Optional[QuantityValue] = Field(default=None, description="""Particle box size in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'box_size',
         'domain_of': ['ParticlePickingParameters', 'RefinementParameters']} })
    threshold: Optional[QuantityValue] = Field(default=None, description="""Picking threshold""", json_schema_extra = { "linkml_meta": {'alias': 'threshold', 'domain_of': ['ParticlePickingParameters']} })
    power_score: Optional[QuantityValue] = Field(default=None, description="""Power score threshold""", json_schema_extra = { "linkml_meta": {'alias': 'power_score', 'domain_of': ['ParticlePickingParameters']} })
    ncc_score: Optional[QuantityValue] = Field(default=None, description="""Normalized cross-correlation score threshold""", json_schema_extra = { "linkml_meta": {'alias': 'ncc_score', 'domain_of': ['ParticlePickingParameters']} })
    model_name: Optional[str] = Field(default=None, description="""Name or identifier of the deep learning model (e.g., 'resnet16', 'resnet8', 'cryolo_general'). Use this for standard pretrained models. Either model_name or model_file_path should be provided when using deep learning methods.""", json_schema_extra = { "linkml_meta": {'alias': 'model_name', 'domain_of': ['ParticlePickingParameters']} })
    model_file_path: Optional[str] = Field(default=None, description="""Path to deep learning model file if using a local or custom trained model file. Use this instead of model_name when pointing to a specific file on disk. Either model_name or model_file_path should be provided when using deep learning methods.""", json_schema_extra = { "linkml_meta": {'alias': 'model_file_path', 'domain_of': ['ParticlePickingParameters']} })
    model_source: Optional[str] = Field(default=None, description="""Source or software associated with the model (e.g., 'topaz', 'cryolo', 'warp', 'custom', 'pretrained'). Helps track model provenance and should be provided alongside model_name or model_file_path to document which software/framework the model is for.""", json_schema_extra = { "linkml_meta": {'alias': 'model_source', 'domain_of': ['ParticlePickingParameters']} })
    number_of_particles_selected: Optional[int] = Field(default=None, description="""Number of particles the picking step selected""", json_schema_extra = { "linkml_meta": {'alias': 'number_of_particles_selected',
         'domain_of': ['ParticlePickingParameters'],
         'exact_mappings': ['mmCIF:_em_particle_selection.num_particles_selected']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class RefinementParameters(AttributeGroup):
    """
    Parameters specific to 3D refinement workflows
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_model_representation',
                              'IHMCIF:_ihm_model_representation_details',
                              'IHMCIF:_ihm_model_list',
                              'IHMCIF:_ihm_ensemble_info']})

    symmetry: Optional[SymmetryEnum] = Field(default=None, description="""Symmetry applied (C1, Cn, Dn, T, O, I)""", json_schema_extra = { "linkml_meta": {'alias': 'symmetry',
         'domain_of': ['RefinementParameters'],
         'exact_mappings': ['mmCIF:_em_3d_reconstruction.symmetry_type']} })
    pixel_size: Optional[QuantityValue] = Field(default=None, description="""Pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'pixel_size',
         'domain_of': ['TiltSeries', 'Image', 'RefinementParameters']} })
    box_size: Optional[QuantityValue] = Field(default=None, description="""Box size in pixels""", json_schema_extra = { "linkml_meta": {'alias': 'box_size',
         'domain_of': ['ParticlePickingParameters', 'RefinementParameters']} })
    gold_standard: Optional[bool] = Field(default=None, description="""Whether gold-standard refinement was used""", json_schema_extra = { "linkml_meta": {'alias': 'gold_standard', 'domain_of': ['RefinementParameters']} })
    split_strategy: Optional[str] = Field(default=None, description="""Strategy for data splitting""", json_schema_extra = { "linkml_meta": {'alias': 'split_strategy', 'domain_of': ['RefinementParameters']} })
    resolution_0_143: Optional[QuantityValue] = Field(default=None, description="""Resolution at FSC=0.143, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_0_143',
         'domain_of': ['RefinementParameters'],
         'exact_mappings': ['mmCIF:_em_3d_reconstruction.resolution']} })
    resolution_0_5: Optional[QuantityValue] = Field(default=None, description="""Resolution at FSC=0.5, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_0_5', 'domain_of': ['RefinementParameters']} })
    map_sharpening_bfactor: Optional[QuantityValue] = Field(default=None, description="""B-factor used for map sharpening, typically specified in Angstroms squared (Å²). Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'map_sharpening_bfactor', 'domain_of': ['RefinementParameters']} })
    helical_rise: Optional[QuantityValue] = Field(default=None, description="""Axial rise per subunit for a helical reconstruction, in angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'helical_rise',
         'domain_of': ['RefinementParameters'],
         'exact_mappings': ['mmCIF:_em_helical_entity.axial_rise_per_subunit']} })
    helical_twist: Optional[QuantityValue] = Field(default=None, description="""Angular rotation per subunit for a helical reconstruction, in degrees""", json_schema_extra = { "linkml_meta": {'alias': 'helical_twist',
         'domain_of': ['RefinementParameters'],
         'exact_mappings': ['mmCIF:_em_helical_entity.angular_rotation_per_subunit']} })
    axial_symmetry: Optional[str] = Field(default=None, description="""Point symmetry about the helical axis (C1, C3, D2)""", json_schema_extra = { "linkml_meta": {'alias': 'axial_symmetry',
         'domain_of': ['RefinementParameters'],
         'exact_mappings': ['mmCIF:_em_helical_entity.axial_symmetry']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class ResolutionShell(AttributeGroup):
    """
    Data statistics within one resolution shell
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['mmCIF:_reflns_shell']})

    additional_metrics: Optional[list[QuantityValue]] = Field(default=None, description="""Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead.""", json_schema_extra = { "linkml_meta": {'alias': 'additional_metrics',
         'domain_of': ['Sample',
                       'Protein',
                       'ProteinConstruct',
                       'NucleicAcid',
                       'SmallMolecule',
                       'SampleComponent',
                       'SamplePreparation',
                       'Instrument',
                       'ExperimentRun',
                       'WorkflowRun',
                       'TiltSeries',
                       'TiltSeriesAlignment',
                       'Tomogram',
                       'SpatialAnnotation',
                       'ResolutionShell']} })
    resolution_high: Optional[QuantityValue] = Field(default=None, description="""High-resolution limit of the shell""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_high',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.d_res_high']} })
    resolution_low: Optional[QuantityValue] = Field(default=None, description="""Low-resolution limit of the shell""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_low',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.d_res_low']} })
    completeness_percent: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'completeness_percent',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.percent_possible_all']} })
    multiplicity: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'multiplicity',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.pdbx_redundancy']} })
    i_over_sigma: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'i_over_sigma',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.meanI_over_sigI_obs']} })
    rmerge: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'rmerge',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.Rmerge_I_obs']} })
    rpim: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'rpim',
         'domain_of': ['WorkflowRun', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.pdbx_Rpim_I_all']} })
    cc_half: Optional[QuantityValue] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'cc_half',
         'domain_of': ['WorkflowRun', 'QualityMetrics', 'ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.pdbx_CC_half']} })
    n_unique: Optional[QuantityValue] = Field(default=None, description="""Number of unique reflections in the shell""", json_schema_extra = { "linkml_meta": {'alias': 'n_unique',
         'domain_of': ['ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.number_unique_obs']} })
    n_observations: Optional[QuantityValue] = Field(default=None, description="""Number of observations in the shell before merging""", json_schema_extra = { "linkml_meta": {'alias': 'n_observations',
         'domain_of': ['ResolutionShell'],
         'exact_mappings': ['mmCIF:_reflns_shell.number_measured_obs']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class MDSimulationParameters(AttributeGroup):
    """
    Parameters for a molecular dynamics simulation workflow. Captures force field selection, simulation conditions, integration settings, solvation setup, and the multi-stage pipeline (minimization, heating, equilibration, production).
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Modeled after the Amber/pmemd.cuda pipeline used in BraveDock',
                      'Generalizes to GROMACS, NAMD, OpenMM, and other MD engines'],
         'from_schema': 'http://w3id.org/lambda/'})

    simulation_engine: Optional[str] = Field(default=None, description="""MD simulation engine used (e.g., pmemd.cuda, GROMACS, NAMD, OpenMM)""", json_schema_extra = { "linkml_meta": {'alias': 'simulation_engine', 'domain_of': ['MDSimulationParameters']} })
    simulation_engine_version: Optional[str] = Field(default=None, description="""Version of the simulation engine""", json_schema_extra = { "linkml_meta": {'alias': 'simulation_engine_version', 'domain_of': ['MDSimulationParameters']} })
    protein_force_field: Optional[str] = Field(default=None, description="""Force field for protein (e.g., ff19SB, ff14SB, CHARMM36m, OPLS-AA)""", json_schema_extra = { "linkml_meta": {'alias': 'protein_force_field', 'domain_of': ['MDSimulationParameters']} })
    ligand_force_field: Optional[str] = Field(default=None, description="""Force field for small-molecule ligand (e.g., GAFF2, GAFF, CGenFF, OPLS)""", json_schema_extra = { "linkml_meta": {'alias': 'ligand_force_field', 'domain_of': ['MDSimulationParameters']} })
    water_model: Optional[str] = Field(default=None, description="""Explicit solvent water model (e.g., OPC, TIP3P, SPC/E, TIP4P-Ew)""", json_schema_extra = { "linkml_meta": {'alias': 'water_model', 'domain_of': ['MDSimulationParameters']} })
    charge_method: Optional[str] = Field(default=None, description="""Method used to assign partial charges to the ligand (e.g., AM1-BCC, RESP, HF/6-31G*)""", json_schema_extra = { "linkml_meta": {'alias': 'charge_method', 'domain_of': ['MDSimulationParameters']} })
    box_padding: Optional[QuantityValue] = Field(default=None, description="""Minimum distance from solute to box edge, typically in Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'box_padding', 'domain_of': ['MDSimulationParameters']} })
    box_shape: Optional[str] = Field(default=None, description="""Simulation box geometry (e.g., cubic, truncated_octahedron, rhombic_dodecahedron)""", json_schema_extra = { "linkml_meta": {'alias': 'box_shape', 'domain_of': ['MDSimulationParameters']} })
    ion_neutralization: Optional[bool] = Field(default=None, description="""Whether counterions were added to neutralize the system""", json_schema_extra = { "linkml_meta": {'alias': 'ion_neutralization', 'domain_of': ['MDSimulationParameters']} })
    ion_species: Optional[list[str]] = Field(default=None, description="""Ion species added (e.g., Na+, Cl-, K+, Mg2+)""", json_schema_extra = { "linkml_meta": {'alias': 'ion_species', 'domain_of': ['MDSimulationParameters']} })
    net_charge: Optional[QuantityValue] = Field(default=None, description="""Target net charge of the system after ion addition""", json_schema_extra = { "linkml_meta": {'alias': 'net_charge', 'domain_of': ['MDSimulationParameters']} })
    hydrogen_mass_repartitioning: Optional[bool] = Field(default=None, description="""Whether hydrogen mass repartitioning (HMR) was applied to enable larger timesteps""", json_schema_extra = { "linkml_meta": {'alias': 'hydrogen_mass_repartitioning',
         'domain_of': ['MDSimulationParameters']} })
    ensemble: Optional[MDEnsembleEnum] = Field(default=None, description="""Thermodynamic ensemble for the simulation stage""", json_schema_extra = { "linkml_meta": {'alias': 'ensemble', 'domain_of': ['MDSimulationParameters']} })
    thermostat: Optional[str] = Field(default=None, description="""Thermostat algorithm (e.g., Langevin, Nose-Hoover, Berendsen, velocity-rescale)""", json_schema_extra = { "linkml_meta": {'alias': 'thermostat', 'domain_of': ['MDSimulationParameters']} })
    thermostat_coupling: Optional[QuantityValue] = Field(default=None, description="""Thermostat coupling constant (gamma_ln for Langevin), typically in 1/ps""", json_schema_extra = { "linkml_meta": {'alias': 'thermostat_coupling', 'domain_of': ['MDSimulationParameters']} })
    barostat: Optional[str] = Field(default=None, description="""Barostat algorithm (e.g., Berendsen, Monte-Carlo, Parrinello-Rahman)""", json_schema_extra = { "linkml_meta": {'alias': 'barostat', 'domain_of': ['MDSimulationParameters']} })
    barostat_coupling: Optional[QuantityValue] = Field(default=None, description="""Barostat coupling constant (taup), typically in ps""", json_schema_extra = { "linkml_meta": {'alias': 'barostat_coupling', 'domain_of': ['MDSimulationParameters']} })
    temperature: Optional[QuantityValue] = Field(default=None, description="""Target simulation temperature in Kelvin""", json_schema_extra = { "linkml_meta": {'alias': 'temperature',
         'domain_of': ['MeasurementConditions',
                       'StorageConditions',
                       'ExperimentalConditions',
                       'MDSimulationParameters']} })
    pressure: Optional[QuantityValue] = Field(default=None, description="""Target simulation pressure, typically in atm""", json_schema_extra = { "linkml_meta": {'alias': 'pressure',
         'domain_of': ['ExperimentalConditions', 'MDSimulationParameters']} })
    timestep: Optional[QuantityValue] = Field(default=None, description="""Integration timestep, typically in femtoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'timestep', 'domain_of': ['MDSimulationParameters']} })
    constraint_algorithm: Optional[str] = Field(default=None, description="""Bond constraint algorithm (e.g., SHAKE, LINCS, SETTLE)""", json_schema_extra = { "linkml_meta": {'alias': 'constraint_algorithm', 'domain_of': ['MDSimulationParameters']} })
    nonbonded_cutoff: Optional[QuantityValue] = Field(default=None, description="""Cutoff for non-bonded interactions, typically in Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'nonbonded_cutoff', 'domain_of': ['MDSimulationParameters']} })
    simulation_stage: Optional[MDStageEnum] = Field(default=None, description="""Stage of the MD workflow this run represents""", json_schema_extra = { "linkml_meta": {'alias': 'simulation_stage', 'domain_of': ['MDSimulationParameters']} })
    duration_ns: Optional[QuantityValue] = Field(default=None, description="""Duration of this simulation stage in nanoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'duration_ns', 'domain_of': ['MDSimulationParameters']} })
    total_steps: Optional[QuantityValue] = Field(default=None, description="""Total number of integration steps""", json_schema_extra = { "linkml_meta": {'alias': 'total_steps', 'domain_of': ['MDSimulationParameters']} })
    trajectory_output_interval: Optional[QuantityValue] = Field(default=None, description="""Interval between saved trajectory frames in steps""", json_schema_extra = { "linkml_meta": {'alias': 'trajectory_output_interval', 'domain_of': ['MDSimulationParameters']} })
    restraint_mask: Optional[str] = Field(default=None, description="""Atom selection mask for positional restraints (Amber mask syntax or equivalent)""", json_schema_extra = { "linkml_meta": {'alias': 'restraint_mask', 'domain_of': ['MDSimulationParameters']} })
    restraint_force_constant: Optional[QuantityValue] = Field(default=None, description="""Restraint force constant, typically in kcal/mol/A^2""", json_schema_extra = { "linkml_meta": {'alias': 'restraint_force_constant', 'domain_of': ['MDSimulationParameters']} })
    minimization_max_cycles: Optional[QuantityValue] = Field(default=None, description="""Maximum number of minimization cycles""", json_schema_extra = { "linkml_meta": {'alias': 'minimization_max_cycles', 'domain_of': ['MDSimulationParameters']} })
    minimization_steepest_descent_cycles: Optional[QuantityValue] = Field(default=None, description="""Number of initial steepest-descent cycles before switching to conjugate gradient""", json_schema_extra = { "linkml_meta": {'alias': 'minimization_steepest_descent_cycles',
         'domain_of': ['MDSimulationParameters']} })
    initial_temperature: Optional[QuantityValue] = Field(default=None, description="""Starting temperature for heating stage in Kelvin""", json_schema_extra = { "linkml_meta": {'alias': 'initial_temperature', 'domain_of': ['MDSimulationParameters']} })
    heat_duration_ns: Optional[QuantityValue] = Field(default=None, description="""Duration of the heating phase in nanoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'heat_duration_ns', 'domain_of': ['MDSimulationParameters']} })
    equil_restrained_duration_ns: Optional[QuantityValue] = Field(default=None, description="""Duration of restrained equilibration in nanoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'equil_restrained_duration_ns',
         'domain_of': ['MDSimulationParameters']} })
    equil_free_duration_ns: Optional[QuantityValue] = Field(default=None, description="""Duration of unrestrained equilibration in nanoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'equil_free_duration_ns', 'domain_of': ['MDSimulationParameters']} })
    production_duration_ns: Optional[QuantityValue] = Field(default=None, description="""Duration of production MD in nanoseconds""", json_schema_extra = { "linkml_meta": {'alias': 'production_duration_ns', 'domain_of': ['MDSimulationParameters']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class FSCCurve(AttributeGroup):
    """
    Fourier Shell Correlation curve data.

    The `resolution_angstrom` and `fsc_value` arrays must be of equal length, with each value at index i in `resolution_angstrom`
    corresponding to the value at index i in `fsc_value`. Both arrays should not exceed 10,000 elements.

    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    resolution_angstrom: Optional[QuantityValue] = Field(default=None, description="""Resolution values in Angstroms""", json_schema_extra = { "linkml_meta": {'alias': 'resolution_angstrom', 'domain_of': ['FSCCurve']} })
    fsc_value: Optional[QuantityValue] = Field(default=None, description="""FSC values corresponding to each resolution""", json_schema_extra = { "linkml_meta": {'alias': 'fsc_value', 'domain_of': ['FSCCurve']} })
    description: Optional[str] = Field(default=None, json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })


class StudySampleAssociation(ConfiguredBaseModel):
    """
    M:N link between Study and Sample with role metadata
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., description="""Reference to the study""", json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    sample_id: str = Field(default=..., description="""Reference to the sample""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    role: Optional[SampleRoleEnum] = Field(default=None, description="""Role of sample in study (e.g., target, control, reference)""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    date_added: Optional[date] = Field(default=None, description="""Date when sample was added to study""", json_schema_extra = { "linkml_meta": {'alias': 'date_added', 'domain_of': ['StudySampleAssociation']} })


class StudyExperimentAssociation(ConfiguredBaseModel):
    """
    M:N link between Study and ExperimentRun
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., description="""Reference to the study""", json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    experiment_id: str = Field(default=..., description="""Reference to the experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })


class StudyWorkflowAssociation(ConfiguredBaseModel):
    """
    M:N link between Study and WorkflowRun
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., description="""Reference to the study""", json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    workflow_id: str = Field(default=..., description="""Reference to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })


class ExperimentSampleAssociation(ConfiguredBaseModel):
    """
    M:N link between ExperimentRun and Sample with role metadata
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    experiment_id: str = Field(default=..., description="""Reference to the experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })
    sample_id: str = Field(default=..., description="""Reference to the sample""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    role: Optional[ExperimentSampleRoleEnum] = Field(default=None, description="""Role of sample in experiment""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    preparation_id: Optional[str] = Field(default=None, description="""Specific preparation used for this sample in this experiment""", json_schema_extra = { "linkml_meta": {'alias': 'preparation_id', 'domain_of': ['ExperimentSampleAssociation']} })


class SampleProteinAssociation(ConfiguredBaseModel):
    """
    M:N link between Sample and Protein. A sample may hold several proteins - the subunits of a complex, a target with its chaperone, a fusion partner - and one protein turns up in many samples. What changes from preparation to preparation lives here: the role, the copy number, the residue range actually present, the modifications carried, the mass actually measured, and the construct it was made from.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A SampleComponent row of type protein for the same sample and '
                      'protein is the inventory entry and the handle a '
                      'SampleComponentInteraction points at; this association is the '
                      'per-preparation detail. A dataset that records no interactions '
                      'may carry this row alone. Where role or copy_number is set on '
                      'both, they must agree.'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_struct_assembly_details',
                              'IHMCIF:_ihm_entity_poly_segment']})

    sample_id: str = Field(default=..., description="""Reference to the sample""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    protein_id: str = Field(default=..., description="""Reference to the protein""", json_schema_extra = { "linkml_meta": {'alias': 'protein_id',
         'domain_of': ['ProteinAnnotation',
                       'ConformationalEnsemble',
                       'ProteinConstruct',
                       'SampleComponent',
                       'SampleProteinAssociation']} })
    role: Optional[SampleProteinRoleEnum] = Field(default=None, description="""Part this protein plays in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    construct_id: Optional[str] = Field(default=None, description="""The construct that produced this protein in this sample, where cloning detail is recorded""", json_schema_extra = { "linkml_meta": {'alias': 'construct_id',
         'domain_of': ['ProteinConstruct', 'SampleProteinAssociation']} })
    copy_number: Optional[int] = Field(default=None, description="""Copies of this protein per assembly in the sample (e.g., 4 for a homotetramer, 2 for each chain of an alpha2-beta2 heterotetramer). Omit when unknown rather than assuming 1.""", json_schema_extra = { "linkml_meta": {'alias': 'copy_number',
         'domain_of': ['SampleComponent',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation'],
         'exact_mappings': ['mmCIF:_entity.pdbx_number_of_molecules']} })
    residue_range: Optional[str] = Field(default=None, description="""Residues of the canonical sequence present in this sample (e.g., '1-141', '25-300'), for fragments and truncations. Omit when the full-length protein is present. Residues or ranges, comma-separated: '1-141', '25,27,30-35'.""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation'],
         'related_mappings': ['IHMCIF:_ihm_entity_poly_segment']} })
    sequence_coverage: Optional[float] = Field(default=None, description="""Fraction of the canonical sequence present in this sample (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'sequence_coverage',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation']} })
    chain_ids: Optional[list[str]] = Field(default=None, description="""Chain identifiers this protein occupies in the deposited structure, where the sample is a PDB entity""", json_schema_extra = { "linkml_meta": {'alias': 'chain_ids',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation'],
         'exact_mappings': ['mmCIF:_entity_poly.pdbx_strand_id']} })
    modifications: Optional[list[str]] = Field(default=None, description="""Modifications carried by this protein in this sample: tags left on, mutations, labels, post-translational modifications""", json_schema_extra = { "linkml_meta": {'alias': 'modifications',
         'domain_of': ['MolecularComposition',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    observed_molecular_weight: Optional[QuantityValue] = Field(default=None, description="""Mass as measured for this preparation (mass spectrometry, SEC-MALS, SAXS), typically in kDa. The sequence-derived mass lives on Protein.molecular_weight_theoretical.""", json_schema_extra = { "linkml_meta": {'alias': 'observed_molecular_weight',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation']} })

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v


class SampleNucleicAcidAssociation(ConfiguredBaseModel):
    """
    M:N link between Sample and NucleicAcid. A sample may hold several strands - the two strands of a duplex, a guide RNA with its target DNA, a primer with its template - and one strand turns up in many samples. What changes from preparation to preparation lives here: the role, the copy number, the form the strand takes (single, duplex, hairpin, quadruplex), how it was made, the modifications it carries, and the mass actually measured.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['A SampleComponent row of type nucleic_acid for the same sample '
                      'and strand is the inventory entry and the handle a '
                      'SampleComponentInteraction points at; this association is the '
                      'per-preparation detail. A dataset that records no interactions '
                      'may carry this row alone. Where role or copy_number is set on '
                      'both, they must agree.'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_struct_assembly_details',
                              'IHMCIF:_ihm_entity_poly_segment']})

    sample_id: str = Field(default=..., description="""Reference to the sample""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    nucleic_acid_id: str = Field(default=..., description="""Reference to the nucleic acid""", json_schema_extra = { "linkml_meta": {'alias': 'nucleic_acid_id',
         'domain_of': ['SampleComponent', 'SampleNucleicAcidAssociation']} })
    role: Optional[SampleNucleicAcidRoleEnum] = Field(default=None, description="""Part this nucleic acid plays in the sample""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    copy_number: Optional[int] = Field(default=None, description="""Copies of this strand per assembly in the sample: 2 for a self-complementary duplex, 1 for each strand of a duplex made of two different strands. Omit when unknown rather than assuming 1.""", json_schema_extra = { "linkml_meta": {'alias': 'copy_number',
         'domain_of': ['SampleComponent',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation'],
         'exact_mappings': ['mmCIF:_entity.pdbx_number_of_molecules']} })
    residue_range: Optional[str] = Field(default=None, description="""Nucleotides of the reference sequence present in this sample (e.g., '1-76', '30-45'), for fragments of a longer RNA or DNA. Omit when the whole sequence is present. Positions or ranges, comma-separated: '1-76', '30-45,60-72'.""", json_schema_extra = { "linkml_meta": {'alias': 'residue_range',
         'domain_of': ['ProteinAnnotation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation'],
         'related_mappings': ['IHMCIF:_ihm_entity_poly_segment']} })
    sequence_coverage: Optional[float] = Field(default=None, description="""Fraction of the reference sequence present in this sample (range: 0-1)""", ge=0, le=1, json_schema_extra = { "linkml_meta": {'alias': 'sequence_coverage',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation']} })
    chain_ids: Optional[list[str]] = Field(default=None, description="""Chain identifiers this strand occupies in the deposited structure, where the sample is a PDB entity""", json_schema_extra = { "linkml_meta": {'alias': 'chain_ids',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation'],
         'exact_mappings': ['mmCIF:_entity_poly.pdbx_strand_id']} })
    structural_form: Optional[NucleicAcidFormEnum] = Field(default=None, description="""Form the strand takes in this sample: single-stranded, paired in a duplex, folded as a hairpin, a quadruplex, and so on. Both strands of a heteroduplex say double_stranded.""", json_schema_extra = { "linkml_meta": {'alias': 'structural_form', 'domain_of': ['SampleNucleicAcidAssociation']} })
    source_method: Optional[NucleicAcidSourceEnum] = Field(default=None, description="""How this strand was made for this preparation: chemical synthesis, in vitro transcription, PCR, ...""", json_schema_extra = { "linkml_meta": {'alias': 'source_method', 'domain_of': ['SampleNucleicAcidAssociation']} })
    modifications: Optional[list[str]] = Field(default=None, description="""Modifications carried by this strand in this sample: fluorophore or biotin labels, 2'-O-methyl groups, phosphorothioate linkages, a 5' triphosphate left on, methylated bases. One modification per entry, its position or extent first where it has one, then the chemistry: \"5' 6-FAM\", \"3' biotin\", \"2'-O-methyl at 1-3\", \"phosphorothioate at 1-2,21-22\", \"m6A at 15\", \"5' triphosphate\". A modification with no position is named alone: \"phosphorothioate backbone\".""", json_schema_extra = { "linkml_meta": {'alias': 'modifications',
         'domain_of': ['MolecularComposition',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation']} })
    observed_molecular_weight: Optional[QuantityValue] = Field(default=None, description="""Mass as measured for this preparation (mass spectrometry, SEC-MALS, SAXS), typically in kDa. The sequence-derived mass lives on NucleicAcid.molecular_weight_theoretical.""", json_schema_extra = { "linkml_meta": {'alias': 'observed_molecular_weight',
         'domain_of': ['SampleProteinAssociation', 'SampleNucleicAcidAssociation']} })

    @field_validator('residue_range')
    def pattern_residue_range(cls, v):
        pattern=re.compile(r"^[0-9]+(-[0-9]+)?(,[0-9]+(-[0-9]+)?)*$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid residue_range format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid residue_range format: {v}"
            raise ValueError(err_msg)
        return v


class SampleComponentInteraction(ConfiguredBaseModel):
    """
    A relationship between two components of one sample: this ligand binds that protein, this metal is coordinated by that enzyme, this guide RNA pairs with that DNA strand, this membrane protein sits in that nanodisc. One row per ordered pair and relationship, read subject to object as interaction_type is worded. Rows can say what the sample was made to test as well as what the data showed: interaction_status separates the design from the result, so a ligand soaked in and not seen in the density is recorded rather than silently dropped.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Subject and object are components of the same sample, and '
                      'sample_id names that sample. Add the component rows first; the '
                      'entities they point at are what the interaction is between, and '
                      'the components are what it is between in this preparation.',
                      'Affinity and site may be known from prior work rather than '
                      'measured here. Say which in evidence.'],
         'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['mmCIF:_struct_conn',
                              'mmCIF:_struct_site',
                              'mmCIF:_pdbx_entity_nonpoly']})

    sample_id: str = Field(default=..., description="""The sample both components belong to""", json_schema_extra = { "linkml_meta": {'alias': 'sample_id',
         'domain_of': ['SampleComponent',
                       'SamplePreparation',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'SampleComponentInteraction']} })
    subject_id: str = Field(default=..., description="""The component that acts on, binds to or sits in the object""", json_schema_extra = { "linkml_meta": {'alias': 'subject_id', 'domain_of': ['SampleComponentInteraction']} })
    object_id: str = Field(default=..., description="""The component acted on, bound or hosting""", json_schema_extra = { "linkml_meta": {'alias': 'object_id', 'domain_of': ['SampleComponentInteraction']} })
    interaction_type: ComponentInteractionTypeEnum = Field(default=..., description="""What the subject does to the object""", json_schema_extra = { "linkml_meta": {'alias': 'interaction_type',
         'domain_of': ['LigandInteraction', 'SampleComponentInteraction']} })
    interaction_status: Optional[InteractionStatusEnum] = Field(default=None, description="""Whether the interaction is the design of the sample, expected from prior work, observed in this dataset's data, or expected and not observed""", json_schema_extra = { "linkml_meta": {'alias': 'interaction_status', 'domain_of': ['SampleComponentInteraction']} })
    stoichiometry: Optional[str] = Field(default=None, description="""Copies of subject to copies of object per assembly, written 'subject:object': '1:1', '2:1', '3:1' for three zinc ions per finger domain. A fractional count is allowed for partial occupancy ('0.5:1'), and 'n' for a count that is many or unknown, as for the subunits of a filament ('n:1'). What n is, where known, goes in description.""", json_schema_extra = { "linkml_meta": {'alias': 'stoichiometry', 'domain_of': ['SampleComponentInteraction']} })
    subject_site: Optional[str] = Field(default=None, description="""Where on the subject the interaction takes place: residues or positions as 'D184,D186' or '45-60', or a named site such as 'active site' or 'ATP-binding pocket'""", json_schema_extra = { "linkml_meta": {'alias': 'subject_site', 'domain_of': ['SampleComponentInteraction']} })
    object_site: Optional[str] = Field(default=None, description="""Where on the object the interaction takes place, in the same form as subject_site""", json_schema_extra = { "linkml_meta": {'alias': 'object_site', 'domain_of': ['SampleComponentInteraction']} })
    affinity: Optional[QuantityValue] = Field(default=None, description="""Binding affinity as a quantity with its unit (e.g., 12 nanomolar); affinity_type says which constant it is""", json_schema_extra = { "linkml_meta": {'alias': 'affinity', 'domain_of': ['SampleComponentInteraction']} })
    affinity_type: Optional[BindingAffinityTypeEnum] = Field(default=None, description="""Which constant affinity reports: Kd, Ki, IC50, ...""", json_schema_extra = { "linkml_meta": {'alias': 'affinity_type',
         'domain_of': ['SamplePreparation', 'SampleComponentInteraction']} })
    evidence: Optional[list[InteractionEvidenceEnum]] = Field(default=None, description="""Kind of evidence for the interaction""", json_schema_extra = { "linkml_meta": {'alias': 'evidence', 'domain_of': ['SampleComponentInteraction']} })
    description: Optional[str] = Field(default=None, description="""Free-text detail: the binding mode, the reference the expectation comes from, why an expected interaction was not seen""", json_schema_extra = { "linkml_meta": {'alias': 'description',
         'domain_of': ['NamedThing', 'AttributeGroup', 'SampleComponentInteraction']} })

    @field_validator('stoichiometry')
    def pattern_stoichiometry(cls, v):
        pattern=re.compile(r"^([0-9]+(\.[0-9]+)?|n):([0-9]+(\.[0-9]+)?|n)$")
        if isinstance(v, list):
            for element in v:
                if isinstance(element, str) and not pattern.match(element):
                    err_msg = f"Invalid stoichiometry format: {element}"
                    raise ValueError(err_msg)
        elif isinstance(v, str) and not pattern.match(v):
            err_msg = f"Invalid stoichiometry format: {v}"
            raise ValueError(err_msg)
        return v


class ExperimentInstrumentAssociation(ConfiguredBaseModel):
    """
    M:N link between ExperimentRun and Instrument
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    experiment_id: str = Field(default=..., description="""Reference to the experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })
    instrument_id: str = Field(default=..., description="""Reference to the instrument""", json_schema_extra = { "linkml_meta": {'alias': 'instrument_id', 'domain_of': ['ExperimentInstrumentAssociation']} })
    role: Optional[InstrumentRoleEnum] = Field(default=None, description="""Role of instrument in experiment""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })


class WorkflowExperimentAssociation(ConfiguredBaseModel):
    """
    M:N link between WorkflowRun and source ExperimentRuns
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_modeling_protocol_details']})

    workflow_id: str = Field(default=..., description="""Reference to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    experiment_id: str = Field(default=..., description="""Reference to the source experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })


class WorkflowInputAssociation(ConfiguredBaseModel):
    """
    Links input DataFiles to WorkflowRun
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_dataset_group_link',
                              'IHMCIF:_ihm_dataset_list']})

    workflow_id: str = Field(default=..., description="""Reference to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    file_id: str = Field(default=..., description="""Reference to the input data file""", json_schema_extra = { "linkml_meta": {'alias': 'file_id',
         'domain_of': ['TiltSeries',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'AnnotationShapeFileAssociation',
                       'AnnotationFileReconstructionAssociation']} })
    input_type: Optional[InputTypeEnum] = Field(default=None, description="""Type of input for the workflow""", json_schema_extra = { "linkml_meta": {'alias': 'input_type', 'domain_of': ['WorkflowInputAssociation']} })


class WorkflowOutputAssociation(ConfiguredBaseModel):
    """
    Links output DataFiles to WorkflowRun
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/',
         'related_mappings': ['IHMCIF:_ihm_model_group_link',
                              'IHMCIF:_ihm_model_list',
                              'IHMCIF:_ihm_ensemble_info']})

    workflow_id: str = Field(default=..., description="""Reference to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    file_id: str = Field(default=..., description="""Reference to the output data file""", json_schema_extra = { "linkml_meta": {'alias': 'file_id',
         'domain_of': ['TiltSeries',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'AnnotationShapeFileAssociation',
                       'AnnotationFileReconstructionAssociation']} })
    output_type: Optional[OutputTypeEnum] = Field(default=None, description="""Type of output from the workflow""", json_schema_extra = { "linkml_meta": {'alias': 'output_type', 'domain_of': ['WorkflowOutputAssociation']} })
    conformational_state: Optional[str] = Field(default=None, description="""Label of the conformational state or class this output describes, for a workflow that resolves more than one (e.g., 'state A', 'activated E2P', 'class 3'). Outputs of one run that share a label describe the same state, so a state's map, model and particle subset can be read together.""", json_schema_extra = { "linkml_meta": {'alias': 'conformational_state',
         'comments': ['Free text, because state labels are specific to each study. Not '
                      'the same field as StructuralFeature.conformational_state in '
                      'functional_annotation.yaml, which takes a '
                      'ConformationalStateEnum value (open, closed, intermediate, ...) '
                      'and describes a protein feature, not a workflow output'],
         'domain_of': ['StructuralFeature', 'WorkflowOutputAssociation'],
         'related_mappings': ['IHMCIF:_ihm_ensemble_info.ensemble_name',
                              'IHMCIF:_ihm_model_group.name']} })
    number_of_particles: Optional[int] = Field(default=None, description="""Number of particles assigned to the state or class this output describes. Set it only where the output is one of several per-state results; a single-state run records its count on WorkflowRun.number_of_particles.""", ge=0, json_schema_extra = { "linkml_meta": {'alias': 'number_of_particles',
         'domain_of': ['WorkflowRun', 'WorkflowOutputAssociation'],
         'related_mappings': ['mmCIF:_em_3d_reconstruction.num_particles']} })


class StudyPersonAssociation(ConfiguredBaseModel):
    """
    M:N link between Study and Person with role metadata. This is where authorship and responsibility for a body of work live - principal investigator, author, curator.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., description="""Reference to the study""", json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    person_id: str = Field(default=..., description="""Reference to the person""", json_schema_extra = { "linkml_meta": {'alias': 'person_id',
         'domain_of': ['StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'PersonOrganizationAssociation']} })
    role: Optional[PersonRoleEnum] = Field(default=None, description="""Capacity in which the person is attached to the study""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    author_position: Optional[int] = Field(default=None, description="""Position in the author list, where authorship order is meaningful. 1 is first author. Absent when the source does not state an order; do not invent one.""", json_schema_extra = { "linkml_meta": {'alias': 'author_position',
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:DatasetAuthor.author_list_order']} })
    corresponding: Optional[bool] = Field(default=None, description="""Whether this person is a corresponding author for the study""", json_schema_extra = { "linkml_meta": {'alias': 'corresponding',
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:DatasetAuthor.corresponding_author_status']} })
    primary_author: Optional[bool] = Field(default=None, description="""Whether the source names this person as one of the main contributors to the study""", json_schema_extra = { "linkml_meta": {'alias': 'primary_author',
         'comments': ["Corresponds to the portal's primary_author_status. Not the same "
                      'as author_position 1: a portal dataset can name several primary '
                      'authors.'],
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:DatasetAuthor.primary_author_status']} })


class ExperimentPersonAssociation(ConfiguredBaseModel):
    """
    M:N link between ExperimentRun and Person with role metadata - who actually collected the data, and who was the local contact.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['Structured alternative to the free-text '
                      'ExperimentRun.operator_id'],
         'from_schema': 'http://w3id.org/lambda/'})

    experiment_id: str = Field(default=..., description="""Reference to the experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'experiment_id',
         'domain_of': ['TiltSeries',
                       'StudyExperimentAssociation',
                       'ExperimentSampleAssociation',
                       'ExperimentInstrumentAssociation',
                       'WorkflowExperimentAssociation',
                       'ExperimentPersonAssociation']} })
    person_id: str = Field(default=..., description="""Reference to the person""", json_schema_extra = { "linkml_meta": {'alias': 'person_id',
         'domain_of': ['StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'PersonOrganizationAssociation']} })
    role: Optional[PersonRoleEnum] = Field(default=None, description="""Capacity in which the person is attached to the experiment run""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })


class WorkflowPersonAssociation(ConfiguredBaseModel):
    """
    M:N link between WorkflowRun and Person with role metadata - who ran the processing, and who made the judgement calls it required.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    workflow_id: str = Field(default=..., description="""Reference to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'workflow_id',
         'domain_of': ['TiltSeriesAlignment',
                       'SpatialAnnotation',
                       'StudyWorkflowAssociation',
                       'WorkflowExperimentAssociation',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'WorkflowPersonAssociation']} })
    person_id: str = Field(default=..., description="""Reference to the person""", json_schema_extra = { "linkml_meta": {'alias': 'person_id',
         'domain_of': ['StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'PersonOrganizationAssociation']} })
    role: Optional[PersonRoleEnum] = Field(default=None, description="""Capacity in which the person is attached to the workflow run""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })


class SpatialAnnotationPersonAssociation(ConfiguredBaseModel):
    """
    M:N link between SpatialAnnotation and Person with role metadata - who made the annotation. Annotations are often made by different people from those who collected the data.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    annotation_id: str = Field(default=..., description="""Reference to the spatial annotation""", json_schema_extra = { "linkml_meta": {'alias': 'annotation_id',
         'domain_of': ['AnnotationShape', 'SpatialAnnotationPersonAssociation']} })
    person_id: str = Field(default=..., description="""Reference to the person""", json_schema_extra = { "linkml_meta": {'alias': 'person_id',
         'domain_of': ['StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'PersonOrganizationAssociation']} })
    role: Optional[PersonRoleEnum] = Field(default=None, description="""Capacity in which the person is attached to the annotation""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    author_position: Optional[int] = Field(default=None, description="""Position in the annotation's author list. 1 is first author. Absent when the source does not state an order; do not invent one.""", json_schema_extra = { "linkml_meta": {'alias': 'author_position',
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:AnnotationAuthor.author_list_order']} })
    corresponding: Optional[bool] = Field(default=None, description="""Whether this person is a corresponding author for the annotation""", json_schema_extra = { "linkml_meta": {'alias': 'corresponding',
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:AnnotationAuthor.corresponding_author_status']} })
    primary_author: Optional[bool] = Field(default=None, description="""Whether this person is one of the main people who made the annotation""", json_schema_extra = { "linkml_meta": {'alias': 'primary_author',
         'comments': ["Corresponds to the portal's primary_author_status. Not the same "
                      'as author_position 1: some portal annotations name eight '
                      'primary authors.'],
         'domain_of': ['StudyPersonAssociation', 'SpatialAnnotationPersonAssociation'],
         'exact_mappings': ['cdp:AnnotationAuthor.primary_author_status']} })


class AnnotationShapeFileAssociation(ConfiguredBaseModel):
    """
    M:N link between AnnotationShape and the DataFile that holds its geometry. A shape can have several files with the same content, such as a mask as both MRC and OME-Zarr, and one mask file can serve several shapes under different labels.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    shape_id: str = Field(default=..., description="""Reference to the annotation shape""", json_schema_extra = { "linkml_meta": {'alias': 'shape_id', 'domain_of': ['AnnotationShapeFileAssociation']} })
    file_id: str = Field(default=..., description="""Reference to the data file""", json_schema_extra = { "linkml_meta": {'alias': 'file_id',
         'domain_of': ['TiltSeries',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'AnnotationShapeFileAssociation',
                       'AnnotationFileReconstructionAssociation']} })
    mask_label: Optional[int] = Field(default=None, description="""Voxel value that marks the annotated object, for a mask file that labels several kinds of object. Omit it for a mask of one kind.""", json_schema_extra = { "linkml_meta": {'alias': 'mask_label', 'domain_of': ['AnnotationShapeFileAssociation']} })


class AnnotationFileReconstructionAssociation(ConfiguredBaseModel):
    """
    M:N link between an annotation's DataFile and the reconstruction whose coordinates it uses: a tomogram, or an alignment and voxel spacing that every tomogram made from them shares.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'comments': ['At least one of tomogram_id and alignment_id is needed, and '
                      'voxel_spacing too when there is no tomogram_id. linkml-validate '
                      'and make test enforce that; the Pydantic models do not.',
                      'Voxel coordinates need both a frame and a spacing. Tomograms '
                      'from one alignment share a frame, but a file of voxel positions '
                      'fits only those with its voxel spacing. A tomogram_id gives '
                      'both (Tomogram.alignment_id and voxel_size). An alignment_id '
                      'alone gives only the frame.',
                      'The portal links an annotation file to an alignment and a voxel '
                      'spacing. Add a row per tomogram where the tomograms are in the '
                      'dataset.'],
         'from_schema': 'http://w3id.org/lambda/',
         'rules': [{'description': 'A file with no tomogram names the alignment and '
                                   'voxel spacing its coordinates use',
                    'postconditions': {'slot_conditions': {'alignment_id': {'name': 'alignment_id',
                                                                            'required': True},
                                                           'voxel_spacing': {'name': 'voxel_spacing',
                                                                             'required': True}}},
                    'preconditions': {'slot_conditions': {'tomogram_id': {'name': 'tomogram_id',
                                                                          'value_presence': 'ABSENT'}}}}]})

    file_id: str = Field(default=..., description="""Reference to the annotation's data file""", json_schema_extra = { "linkml_meta": {'alias': 'file_id',
         'domain_of': ['TiltSeries',
                       'WorkflowInputAssociation',
                       'WorkflowOutputAssociation',
                       'AnnotationShapeFileAssociation',
                       'AnnotationFileReconstructionAssociation']} })
    tomogram_id: Optional[str] = Field(default=None, description="""A tomogram the file's coordinates or voxels can be read against directly""", json_schema_extra = { "linkml_meta": {'alias': 'tomogram_id',
         'domain_of': ['AnnotationFileReconstructionAssociation']} })
    alignment_id: Optional[str] = Field(default=None, description="""The alignment that sets the file's coordinate frame. Where tomogram_id is also given, it must be that tomogram's alignment.""", json_schema_extra = { "linkml_meta": {'alias': 'alignment_id',
         'domain_of': ['TiltSeriesAlignmentParameters',
                       'Tomogram',
                       'AnnotationFileReconstructionAssociation']} })
    voxel_spacing: Optional[QuantityValue] = Field(default=None, description="""Voxel spacing of the grid the file's coordinates or voxels are on, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.""", json_schema_extra = { "linkml_meta": {'alias': 'voxel_spacing',
         'domain_of': ['AnnotationFileReconstructionAssociation']} })


class StudyOrganizationAssociation(ConfiguredBaseModel):
    """
    M:N link between Study and Organization with role metadata - the host institution, the collaborating institutions, and who funded the work.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    study_id: str = Field(default=..., description="""Reference to the study""", json_schema_extra = { "linkml_meta": {'alias': 'study_id',
         'domain_of': ['StudyPublicationAssociation',
                       'StudySampleAssociation',
                       'StudyExperimentAssociation',
                       'StudyWorkflowAssociation',
                       'StudyPersonAssociation',
                       'StudyOrganizationAssociation']} })
    organization_id: str = Field(default=..., description="""Reference to the organization""", json_schema_extra = { "linkml_meta": {'alias': 'organization_id',
         'domain_of': ['StudyOrganizationAssociation', 'PersonOrganizationAssociation']} })
    role: Optional[OrganizationRoleEnum] = Field(default=None, description="""Capacity in which the organization is attached to the study""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    award_number: Optional[str] = Field(default=None, description="""Grant or award number, where the organization is a funder. Distinct from Study.proposal_id, which is the facility's beamtime allocation rather than the funding that paid for the science.""", json_schema_extra = { "linkml_meta": {'alias': 'award_number',
         'domain_of': ['StudyOrganizationAssociation'],
         'exact_mappings': ['cdp:DatasetFunding.grant_id']} })


class PersonOrganizationAssociation(ConfiguredBaseModel):
    """
    M:N link between Person and Organization with role metadata. An association table rather than a slot on Person because people hold several affiliations at once and move between them, and a dataset's provenance may need to say which affiliation applied at the time.
    """
    linkml_meta: ClassVar[LinkMLMeta] = LinkMLMeta({'from_schema': 'http://w3id.org/lambda/'})

    person_id: str = Field(default=..., description="""Reference to the person""", json_schema_extra = { "linkml_meta": {'alias': 'person_id',
         'domain_of': ['StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'PersonOrganizationAssociation']} })
    organization_id: str = Field(default=..., description="""Reference to the organization""", json_schema_extra = { "linkml_meta": {'alias': 'organization_id',
         'domain_of': ['StudyOrganizationAssociation', 'PersonOrganizationAssociation']} })
    role: Optional[OrganizationRoleEnum] = Field(default=None, description="""Nature of the person's attachment to the organization""", json_schema_extra = { "linkml_meta": {'alias': 'role',
         'domain_of': ['SampleComponent',
                       'StudySampleAssociation',
                       'ExperimentSampleAssociation',
                       'SampleProteinAssociation',
                       'SampleNucleicAcidAssociation',
                       'ExperimentInstrumentAssociation',
                       'StudyPersonAssociation',
                       'ExperimentPersonAssociation',
                       'WorkflowPersonAssociation',
                       'SpatialAnnotationPersonAssociation',
                       'StudyOrganizationAssociation',
                       'PersonOrganizationAssociation']} })
    start_date: Optional[str] = Field(default=None, description="""Date the affiliation began, where known""", json_schema_extra = { "linkml_meta": {'alias': 'start_date', 'domain_of': ['PersonOrganizationAssociation']} })
    end_date: Optional[str] = Field(default=None, description="""Date the affiliation ended, where known and ended""", json_schema_extra = { "linkml_meta": {'alias': 'end_date', 'domain_of': ['PersonOrganizationAssociation']} })


# Model rebuild
# see https://pydantic-docs.helpmanual.io/usage/models/#rebuilding-a-model
AttributeValue.model_rebuild()
Attribute.model_rebuild()
QuantityValue.model_rebuild()
TextValue.model_rebuild()
DateTimeValue.model_rebuild()
NamedThing.model_rebuild()
ProteinAnnotation.model_rebuild()
FunctionalSite.model_rebuild()
StructuralFeature.model_rebuild()
ProteinProteinInteraction.model_rebuild()
MutationEffect.model_rebuild()
ConformationalEnsemble.model_rebuild()
PostTranslationalModification.model_rebuild()
EvolutionaryConservation.model_rebuild()
AggregatedProteinView.model_rebuild()
MeasurementConditions.model_rebuild()
AttributeGroup.model_rebuild()
LigandInteraction.model_rebuild()
BiophysicalProperty.model_rebuild()
ConformationalState.model_rebuild()
DatabaseCrossReference.model_rebuild()
Dataset.model_rebuild()
Study.model_rebuild()
Publication.model_rebuild()
StudyPublicationAssociation.model_rebuild()
Person.model_rebuild()
Organization.model_rebuild()
Sample.model_rebuild()
Protein.model_rebuild()
ProteinConstruct.model_rebuild()
NucleicAcid.model_rebuild()
SmallMolecule.model_rebuild()
SampleComponent.model_rebuild()
SamplePreparation.model_rebuild()
Instrument.model_rebuild()
CryoEMInstrument.model_rebuild()
XRayInstrument.model_rebuild()
SANSDetector.model_rebuild()
SANSSource.model_rebuild()
SANSConfiguration.model_rebuild()
SANSInstrument.model_rebuild()
NMRInstrument.model_rebuild()
SAXSInstrument.model_rebuild()
BeamlineInstrument.model_rebuild()
ExperimentRun.model_rebuild()
WorkflowRun.model_rebuild()
DataFile.model_rebuild()
TiltSeries.model_rebuild()
TiltSeriesAcquisition.model_rebuild()
TiltSeriesAlignment.model_rebuild()
TiltSeriesAlignmentParameters.model_rebuild()
Matrix4x4.model_rebuild()
Matrix2x2.model_rebuild()
Image.model_rebuild()
Image2D.model_rebuild()
Image3D.model_rebuild()
Movie.model_rebuild()
Micrograph.model_rebuild()
Tomogram.model_rebuild()
FTIRImage.model_rebuild()
FluorescenceImage.model_rebuild()
OpticalImage.model_rebuild()
XRFImage.model_rebuild()
ImageFeature.model_rebuild()
SpatialAnnotation.model_rebuild()
AnnotationMethodLink.model_rebuild()
AnnotationShape.model_rebuild()
OntologyTerm.model_rebuild()
MolecularComposition.model_rebuild()
BufferComposition.model_rebuild()
StorageConditions.model_rebuild()
TechniqueSpecificPreparation.model_rebuild()
CryoEMPreparation.model_rebuild()
CrystallizationConditions.model_rebuild()
XRayPreparation.model_rebuild()
SAXSPreparation.model_rebuild()
ExperimentalConditions.model_rebuild()
DataCollectionStrategy.model_rebuild()
BeamCenterPixels.model_rebuild()
QualityMetrics.model_rebuild()
ComputeResources.model_rebuild()
CryoEMQualityMetrics.model_rebuild()
MotionCorrectionParameters.model_rebuild()
CTFEstimationParameters.model_rebuild()
ParticlePickingParameters.model_rebuild()
RefinementParameters.model_rebuild()
ResolutionShell.model_rebuild()
MDSimulationParameters.model_rebuild()
FSCCurve.model_rebuild()
StudySampleAssociation.model_rebuild()
StudyExperimentAssociation.model_rebuild()
StudyWorkflowAssociation.model_rebuild()
ExperimentSampleAssociation.model_rebuild()
SampleProteinAssociation.model_rebuild()
SampleNucleicAcidAssociation.model_rebuild()
SampleComponentInteraction.model_rebuild()
ExperimentInstrumentAssociation.model_rebuild()
WorkflowExperimentAssociation.model_rebuild()
WorkflowInputAssociation.model_rebuild()
WorkflowOutputAssociation.model_rebuild()
StudyPersonAssociation.model_rebuild()
ExperimentPersonAssociation.model_rebuild()
WorkflowPersonAssociation.model_rebuild()
SpatialAnnotationPersonAssociation.model_rebuild()
AnnotationShapeFileAssociation.model_rebuild()
AnnotationFileReconstructionAssociation.model_rebuild()
StudyOrganizationAssociation.model_rebuild()
PersonOrganizationAssociation.model_rebuild()

