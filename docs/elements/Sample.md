

# Class: Sample 


_A physical biological sample used in structural biology experiments. Records what is true of this preparation - buffer, concentration, storage, purity, the construct and tags used. The identity of the protein(s) it contains belongs on Protein, linked through SampleProteinAssociation, so a protein studied in ten preparations is described once. The nucleic acid(s) it contains belong on NucleicAcid in the same way, linked through SampleNucleicAcidAssociation; a protein-DNA complex is one sample with one row in each. Everything else it contains - ligands, ions, lipids, detergents, virus particles, organelles - and the full inventory of what is in it, one row per constituent with its role, lives in SampleComponent; what acts on what within the sample lives in SampleComponentInteraction._





URI: [lambda:Sample](http://w3id.org/lambda/Sample)





```mermaid
 classDiagram
    class Sample
    click Sample href "../Sample/"
      NamedThing <|-- Sample
        click NamedThing href "../NamedThing/"
      
      Sample : additional_metrics
        
          
    
        
        
        Sample --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      Sample : additional_properties
        
          
    
        
        
        Sample --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      Sample : anatomy
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : anatomy
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : biophysical_properties
        
          
    
        
        
        Sample --> "*" BiophysicalProperty : biophysical_properties
        click BiophysicalProperty href "../BiophysicalProperty/"
    

        
      Sample : buffer_composition
        
          
    
        
        
        Sample --> "0..1" BufferComposition : buffer_composition
        click BufferComposition href "../BufferComposition/"
    

        
      Sample : cell_type
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : cell_type
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : cellular_component
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : cellular_component
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : concentration
        
          
    
        
        
        Sample --> "0..1" QuantityValue : concentration
        click QuantityValue href "../QuantityValue/"
    

        
      Sample : condition
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : condition
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : conformational_ensemble
        
          
    
        
        
        Sample --> "0..1" ConformationalEnsemble : conformational_ensemble
        click ConformationalEnsemble href "../ConformationalEnsemble/"
    

        
      Sample : construct
        
      Sample : database_cross_references
        
          
    
        
        
        Sample --> "*" DatabaseCrossReference : database_cross_references
        click DatabaseCrossReference href "../DatabaseCrossReference/"
    

        
      Sample : description
        
      Sample : development_stage
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : development_stage
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : evolutionary_conservation
        
          
    
        
        
        Sample --> "0..1" EvolutionaryConservation : evolutionary_conservation
        click EvolutionaryConservation href "../EvolutionaryConservation/"
    

        
      Sample : expression_system
        
      Sample : functional_sites
        
          
    
        
        
        Sample --> "*" FunctionalSite : functional_sites
        click FunctionalSite href "../FunctionalSite/"
    

        
      Sample : id
        
      Sample : ligand
        
      Sample : ligand_interactions
        
          
    
        
        
        Sample --> "*" LigandInteraction : ligand_interactions
        click LigandInteraction href "../LigandInteraction/"
    

        
      Sample : molecular_composition
        
          
    
        
        
        Sample --> "0..1" MolecularComposition : molecular_composition
        click MolecularComposition href "../MolecularComposition/"
    

        
      Sample : molecular_weight
        
          
    
        
        
        Sample --> "0..1" QuantityValue : molecular_weight
        click QuantityValue href "../QuantityValue/"
    

        
      Sample : mutation_effects
        
          
    
        
        
        Sample --> "*" MutationEffect : mutation_effects
        click MutationEffect href "../MutationEffect/"
    

        
      Sample : mutations
        
      Sample : oligomeric_state
        
      Sample : organism
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : organism
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : parent_sample_id
        
          
    
        
        
        Sample --> "0..1" Sample : parent_sample_id
        click Sample href "../Sample/"
    

        
      Sample : preparation_method
        
      Sample : protein_interactions
        
          
    
        
        
        Sample --> "*" ProteinProteinInteraction : protein_interactions
        click ProteinProteinInteraction href "../ProteinProteinInteraction/"
    

        
      Sample : protein_name
        
      Sample : ptm_annotations
        
          
    
        
        
        Sample --> "*" PostTranslationalModification : ptm_annotations
        click PostTranslationalModification href "../PostTranslationalModification/"
    

        
      Sample : purity_percentage
        
          
    
        
        
        Sample --> "0..1" QuantityValue : purity_percentage
        click QuantityValue href "../QuantityValue/"
    

        
      Sample : quality_metrics
        
      Sample : sample_code
        
      Sample : sample_type
        
          
    
        
        
        Sample --> "1" SampleTypeEnum : sample_type
        click SampleTypeEnum href "../SampleTypeEnum/"
    

        
      Sample : storage_conditions
        
          
    
        
        
        Sample --> "0..1" StorageConditions : storage_conditions
        click StorageConditions href "../StorageConditions/"
    

        
      Sample : strain_or_cell_line
        
          
    
        
        
        Sample --> "0..1" OntologyTerm : strain_or_cell_line
        click OntologyTerm href "../OntologyTerm/"
    

        
      Sample : structural_features
        
          
    
        
        
        Sample --> "*" StructuralFeature : structural_features
        click StructuralFeature href "../StructuralFeature/"
    

        
      Sample : tag
        
      Sample : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Sample**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [sample_code](sample_code.md) | 1 <br/> [String](String.md) | Human-friendly laboratory identifier or facility code for the sample (e | direct |
| [sample_type](sample_type.md) | 1 <br/> [SampleTypeEnum](SampleTypeEnum.md) | Coarse kind of sample, a one-word summary | direct |
| [molecular_composition](molecular_composition.md) | 0..1 <br/> [MolecularComposition](MolecularComposition.md) | Free-text description of molecular composition including sequences, modificat... | direct |
| [molecular_weight](molecular_weight.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Molecular weight, typically specified in kilodaltons (kDa) | direct |
| [concentration](concentration.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Sample concentration, typically specified in mg/mL or µM | direct |
| [buffer_composition](buffer_composition.md) | 0..1 <br/> [BufferComposition](BufferComposition.md) | Buffer composition including pH, salts, additives | direct |
| [preparation_method](preparation_method.md) | 0..1 <br/> [String](String.md) | Method used to prepare the sample | direct |
| [storage_conditions](storage_conditions.md) | 0..1 <br/> [StorageConditions](StorageConditions.md) | Storage conditions for the sample | direct |
| [organism](organism.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | Source organism for the sample (e | direct |
| [anatomy](anatomy.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | Anatomical part or tissue (e | direct |
| [cell_type](cell_type.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | Cell type if applicable (e | direct |
| [strain_or_cell_line](strain_or_cell_line.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | Strain or cell line the sample itself was taken from, for a cellular or tissu... | direct |
| [cellular_component](cellular_component.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | The part of the cell this sample consists of or was prepared to target, as a ... | direct |
| [development_stage](development_stage.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | Developmental stage of the organism the sample was taken from (e | direct |
| [condition](condition.md) | 0..1 <br/> [OntologyTerm](OntologyTerm.md) | State of health of the organism or cells the sample was taken from: a disease... | direct |
| [parent_sample_id](parent_sample_id.md) | 0..1 <br/> [Sample](Sample.md) | Reference to parent sample for derivation tracking | direct |
| [purity_percentage](purity_percentage.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Sample purity, typically specified as a percentage (range: 0-100) | direct |
| [quality_metrics](quality_metrics.md) | 0..1 <br/> [String](String.md) | Quality control metrics for the sample | direct |
| [functional_sites](functional_sites.md) | * <br/> [FunctionalSite](FunctionalSite.md) | Functional site annotations for proteins in the sample | direct |
| [structural_features](structural_features.md) | * <br/> [StructuralFeature](StructuralFeature.md) | Structural feature annotations | direct |
| [protein_interactions](protein_interactions.md) | * <br/> [ProteinProteinInteraction](ProteinProteinInteraction.md) | Protein-protein interaction annotations | direct |
| [ligand_interactions](ligand_interactions.md) | * <br/> [LigandInteraction](LigandInteraction.md) | Small molecule interaction annotations | direct |
| [mutation_effects](mutation_effects.md) | * <br/> [MutationEffect](MutationEffect.md) | Effects of mutations present in the sample | direct |
| [ptm_annotations](ptm_annotations.md) | * <br/> [PostTranslationalModification](PostTranslationalModification.md) | Post-translational modification annotations | direct |
| [biophysical_properties](biophysical_properties.md) | * <br/> [BiophysicalProperty](BiophysicalProperty.md) | Measured or predicted biophysical properties | direct |
| [evolutionary_conservation](evolutionary_conservation.md) | 0..1 <br/> [EvolutionaryConservation](EvolutionaryConservation.md) | Evolutionary conservation data | direct |
| [conformational_ensemble](conformational_ensemble.md) | 0..1 <br/> [ConformationalEnsemble](ConformationalEnsemble.md) | Conformational states and dynamics | direct |
| [database_cross_references](database_cross_references.md) | * <br/> [DatabaseCrossReference](DatabaseCrossReference.md) | Cross-references to external databases | direct |
| [protein_name](protein_name.md) | 0..1 <br/> [String](String.md) | Name of the protein as the facility or depositor recorded it | direct |
| [construct](construct.md) | 0..1 <br/> [String](String.md) | Construct description (e | direct |
| [tag](tag.md) | 0..1 <br/> [String](String.md) | Affinity tag (e | direct |
| [mutations](mutations.md) | 0..1 <br/> [String](String.md) | Mutations present in the sample | direct |
| [expression_system](expression_system.md) | 0..1 <br/> [String](String.md) | Expression system used | direct |
| [ligand](ligand.md) | 0..1 <br/> [String](String.md) | Ligand or small molecule bound to sample, as the facility recorded it | direct |
| [oligomeric_state](oligomeric_state.md) | 0..1 <br/> [String](String.md) | Oligomeric state of the sample (e | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [samples](samples.md) | range | [Sample](Sample.md) |
| [Sample](Sample.md) | [parent_sample_id](parent_sample_id.md) | range | [Sample](Sample.md) |
| [SampleComponent](SampleComponent.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |
| [StudySampleAssociation](StudySampleAssociation.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |
| [ExperimentSampleAssociation](ExperimentSampleAssociation.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |
| [SampleProteinAssociation](SampleProteinAssociation.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |
| [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |
| [SampleComponentInteraction](SampleComponentInteraction.md) | [sample_id](sample_id.md) | range | [Sample](Sample.md) |







## Comments

* protein_name, organism and the functional annotation collections remain here for data that arrives without a resolvable protein identity, and for search convenience. When a Protein record exists, it is the canonical source and these slots should agree with it.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Sample |
| native | lambda:Sample |
| related | IHMCIF:_ihm_struct_assembly, IHMCIF:_ihm_struct_assembly_details, IHMCIF:_ihm_entity_poly_segment |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Sample
description: A physical biological sample used in structural biology experiments.
  Records what is true of this preparation - buffer, concentration, storage, purity,
  the construct and tags used. The identity of the protein(s) it contains belongs
  on Protein, linked through SampleProteinAssociation, so a protein studied in ten
  preparations is described once. The nucleic acid(s) it contains belong on NucleicAcid
  in the same way, linked through SampleNucleicAcidAssociation; a protein-DNA complex
  is one sample with one row in each. Everything else it contains - ligands, ions,
  lipids, detergents, virus particles, organelles - and the full inventory of what
  is in it, one row per constituent with its role, lives in SampleComponent; what
  acts on what within the sample lives in SampleComponentInteraction.
comments:
- protein_name, organism and the functional annotation collections remain here for
  data that arrives without a resolvable protein identity, and for search convenience.
  When a Protein record exists, it is the canonical source and these slots should
  agree with it.
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_struct_assembly
- IHMCIF:_ihm_struct_assembly_details
- IHMCIF:_ihm_entity_poly_segment
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  sample_code:
    name: sample_code
    description: Human-friendly laboratory identifier or facility code for the sample
      (e.g., 'ALS-12.3.1-SAMPLE-001', 'LAB-PROT-2024-01'). Used for local reference
      and tracking within laboratory workflows.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    required: true
  sample_type:
    name: sample_type
    description: Coarse kind of sample, a one-word summary. The detail is in SampleComponent.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.sample_type
    rank: 1000
    domain_of:
    - Sample
    range: SampleTypeEnum
    required: true
  molecular_composition:
    name: molecular_composition
    description: Free-text description of molecular composition including sequences,
      modifications, ligands. The structured form is the SampleComponent rows for
      the sample.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    range: MolecularComposition
  molecular_weight:
    name: molecular_weight
    description: Molecular weight, typically specified in kilodaltons (kDa). Data
      providers may specify alternative units (e.g., Daltons, g/mol) by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity.formula_weight
    rank: 1000
    domain_of:
    - Sample
    range: QuantityValue
    inlined: true
  concentration:
    name: concentration
    description: Sample concentration, typically specified in mg/mL or µM. Data providers
      may specify alternative units (e.g., molar, g/L) by including the unit in the
      QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - SampleComponent
    range: QuantityValue
    inlined: true
  buffer_composition:
    name: buffer_composition
    description: Buffer composition including pH, salts, additives
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - MeasurementConditions
    range: BufferComposition
  preparation_method:
    name: preparation_method
    description: Method used to prepare the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
  storage_conditions:
    name: storage_conditions
    description: Storage conditions for the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    range: StorageConditions
  organism:
    name: organism
    description: Source organism for the sample (e.g., NCBITaxon:3702 for Arabidopsis
      thaliana)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.organism_taxid
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - NucleicAcid
    - AggregatedProteinView
    range: OntologyTerm
  anatomy:
    name: anatomy
    description: Anatomical part or tissue (e.g., UBERON:0008945 for leaf)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.tissue_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  cell_type:
    name: cell_type
    description: Cell type if applicable (e.g., CL:0000057 for fibroblast)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.cell_type_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  strain_or_cell_line:
    name: strain_or_cell_line
    description: Strain or cell line the sample itself was taken from, for a cellular
      or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term).
      Use a Cellosaurus CURIE for a cell line where one exists.
    comments:
    - This is the imaged material. The host used to express a recombinant protein
      is SamplePreparation.host_strain_or_cell_line.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.cell_strain_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  cellular_component:
    name: cellular_component
    description: 'The part of the cell this sample consists of or was prepared to
      target, as a GO cellular component term. Examples: GO:0005739 (mitochondrion)
      for a preparation of purified mitochondria, or GO:0005634 (nucleus) for cells
      milled so the lamellae pass through the nucleus.'
    comments:
    - 'A property of the whole sample, set when it is prepared. It does not identify
      anything picked, segmented or otherwise located in an image: a picked ribosome
      or a segmented membrane is a finding about one image, not a description of the
      sample, and belongs in a SpatialAnnotation.'
    - 'Leave it unset for a purified protein or complex, and for whole cells or tissue
      imaged without targeting a particular compartment; sample_type: cell or tissue
      already says what the sample is.'
    - Corresponds to cell_component on a Biohub CryoET Data Portal dataset.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.cell_component_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  development_stage:
    name: development_stage
    description: Developmental stage of the organism the sample was taken from (e.g.,
      an HsapDv or UBERON stage term).
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.development_stage_ontology_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  condition:
    name: condition
    description: 'State of health of the organism or cells the sample was taken from:
      a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease),
      or PATO:0000461 where the source says it was normal.'
    comments:
    - 'A value here does not by itself mean a disease. Leave it unset when the source
      says nothing: unset means not stated, and PATO:0000461 means stated to be normal.'
    - 'For a cell line taken from a tumour, this is the tumour''s disease. Treatments,
      buffers and temperatures are not conditions in this sense: they belong in the
      sample preparation, buffer_composition and storage_conditions.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.disease_ontology_id
    rank: 1000
    domain_of:
    - Sample
    range: OntologyTerm
  parent_sample_id:
    name: parent_sample_id
    description: Reference to parent sample for derivation tracking
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    range: Sample
  purity_percentage:
    name: purity_percentage
    description: 'Sample purity, typically specified as a percentage (range: 0-100).
      Data providers may specify as decimal fraction by including the unit in the
      QuantityValue.'
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    range: QuantityValue
    inlined: true
  quality_metrics:
    name: quality_metrics
    description: Quality control metrics for the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - ExperimentRun
  functional_sites:
    name: functional_sites
    description: Functional site annotations for proteins in the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: FunctionalSite
    multivalued: true
    inlined: true
    inlined_as_list: true
  structural_features:
    name: structural_features
    description: Structural feature annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: StructuralFeature
    multivalued: true
    inlined: true
    inlined_as_list: true
  protein_interactions:
    name: protein_interactions
    description: Protein-protein interaction annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: ProteinProteinInteraction
    multivalued: true
    inlined: true
    inlined_as_list: true
  ligand_interactions:
    name: ligand_interactions
    description: Small molecule interaction annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - FunctionalSite
    - AggregatedProteinView
    range: LigandInteraction
    multivalued: true
    inlined: true
    inlined_as_list: true
  mutation_effects:
    name: mutation_effects
    description: Effects of mutations present in the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    range: MutationEffect
    multivalued: true
    inlined: true
    inlined_as_list: true
  ptm_annotations:
    name: ptm_annotations
    description: Post-translational modification annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    range: PostTranslationalModification
    multivalued: true
    inlined: true
    inlined_as_list: true
  biophysical_properties:
    name: biophysical_properties
    description: Measured or predicted biophysical properties
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: BiophysicalProperty
    multivalued: true
    inlined: true
    inlined_as_list: true
  evolutionary_conservation:
    name: evolutionary_conservation
    description: Evolutionary conservation data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: EvolutionaryConservation
    inlined: true
  conformational_ensemble:
    name: conformational_ensemble
    description: Conformational states and dynamics
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: ConformationalEnsemble
    inlined: true
  database_cross_references:
    name: database_cross_references
    description: Cross-references to external databases
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Study
    - Sample
    range: DatabaseCrossReference
    multivalued: true
    inlined: true
    inlined_as_list: true
  protein_name:
    name: protein_name
    description: Name of the protein as the facility or depositor recorded it. A display
      and search field; the canonical name, sequence and identifiers live on the linked
      Protein.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Protein_Name
    rank: 1000
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: string
  construct:
    name: construct
    description: Construct description (e.g., domain boundaries, truncations)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Construct
    rank: 1000
    domain_of:
    - Sample
    range: string
  tag:
    name: tag
    description: Affinity tag (e.g., His6, GST, MBP)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Tag
    rank: 1000
    domain_of:
    - Sample
    range: string
  mutations:
    name: mutations
    description: Mutations present in the sample
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Mutations
    rank: 1000
    domain_of:
    - Sample
    - ProteinConstruct
    - AggregatedProteinView
    range: string
  expression_system:
    name: expression_system
    description: Expression system used
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Expression_System
    rank: 1000
    domain_of:
    - Sample
    - SamplePreparation
    range: string
  ligand:
    name: ligand
    description: Ligand or small molecule bound to sample, as the facility recorded
      it. A display and search field; the structured form is a SampleComponent of
      type small_molecule pointing at a SmallMolecule record, with a SampleComponentInteraction
      saying what it binds.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ligand
    rank: 1000
    domain_of:
    - Sample
    range: string
  oligomeric_state:
    name: oligomeric_state
    description: Oligomeric state of the sample (e.g., monomer, dimer, tetramer, hexamer)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Sample
    range: string

```
</details>

### Induced

<details>
```yaml
name: Sample
description: A physical biological sample used in structural biology experiments.
  Records what is true of this preparation - buffer, concentration, storage, purity,
  the construct and tags used. The identity of the protein(s) it contains belongs
  on Protein, linked through SampleProteinAssociation, so a protein studied in ten
  preparations is described once. The nucleic acid(s) it contains belong on NucleicAcid
  in the same way, linked through SampleNucleicAcidAssociation; a protein-DNA complex
  is one sample with one row in each. Everything else it contains - ligands, ions,
  lipids, detergents, virus particles, organelles - and the full inventory of what
  is in it, one row per constituent with its role, lives in SampleComponent; what
  acts on what within the sample lives in SampleComponentInteraction.
comments:
- protein_name, organism and the functional annotation collections remain here for
  data that arrives without a resolvable protein identity, and for search convenience.
  When a Protein record exists, it is the canonical source and these slots should
  agree with it.
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_struct_assembly
- IHMCIF:_ihm_struct_assembly_details
- IHMCIF:_ihm_entity_poly_segment
is_a: NamedThing
attributes:
  sample_code:
    name: sample_code
    description: Human-friendly laboratory identifier or facility code for the sample
      (e.g., 'ALS-12.3.1-SAMPLE-001', 'LAB-PROT-2024-01'). Used for local reference
      and tracking within laboratory workflows.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sample_code
    owner: Sample
    domain_of:
    - Sample
    range: string
    required: true
  sample_type:
    name: sample_type
    description: Coarse kind of sample, a one-word summary. The detail is in SampleComponent.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.sample_type
    rank: 1000
    alias: sample_type
    owner: Sample
    domain_of:
    - Sample
    range: SampleTypeEnum
    required: true
  molecular_composition:
    name: molecular_composition
    description: Free-text description of molecular composition including sequences,
      modifications, ligands. The structured form is the SampleComponent rows for
      the sample.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: molecular_composition
    owner: Sample
    domain_of:
    - Sample
    range: MolecularComposition
  molecular_weight:
    name: molecular_weight
    description: Molecular weight, typically specified in kilodaltons (kDa). Data
      providers may specify alternative units (e.g., Daltons, g/mol) by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity.formula_weight
    rank: 1000
    alias: molecular_weight
    owner: Sample
    domain_of:
    - Sample
    range: QuantityValue
    inlined: true
  concentration:
    name: concentration
    description: Sample concentration, typically specified in mg/mL or µM. Data providers
      may specify alternative units (e.g., molar, g/L) by including the unit in the
      QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: concentration
    owner: Sample
    domain_of:
    - Sample
    - SampleComponent
    range: QuantityValue
    inlined: true
  buffer_composition:
    name: buffer_composition
    description: Buffer composition including pH, salts, additives
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: buffer_composition
    owner: Sample
    domain_of:
    - Sample
    - MeasurementConditions
    range: BufferComposition
  preparation_method:
    name: preparation_method
    description: Method used to prepare the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: preparation_method
    owner: Sample
    domain_of:
    - Sample
    range: string
  storage_conditions:
    name: storage_conditions
    description: Storage conditions for the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: storage_conditions
    owner: Sample
    domain_of:
    - Sample
    range: StorageConditions
  organism:
    name: organism
    description: Source organism for the sample (e.g., NCBITaxon:3702 for Arabidopsis
      thaliana)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.organism_taxid
    rank: 1000
    alias: organism
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - NucleicAcid
    - AggregatedProteinView
    range: OntologyTerm
  anatomy:
    name: anatomy
    description: Anatomical part or tissue (e.g., UBERON:0008945 for leaf)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.tissue_id
    rank: 1000
    alias: anatomy
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  cell_type:
    name: cell_type
    description: Cell type if applicable (e.g., CL:0000057 for fibroblast)
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.cell_type_id
    rank: 1000
    alias: cell_type
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  strain_or_cell_line:
    name: strain_or_cell_line
    description: Strain or cell line the sample itself was taken from, for a cellular
      or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term).
      Use a Cellosaurus CURIE for a cell line where one exists.
    comments:
    - This is the imaged material. The host used to express a recombinant protein
      is SamplePreparation.host_strain_or_cell_line.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Dataset.cell_strain_id
    rank: 1000
    alias: strain_or_cell_line
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  cellular_component:
    name: cellular_component
    description: 'The part of the cell this sample consists of or was prepared to
      target, as a GO cellular component term. Examples: GO:0005739 (mitochondrion)
      for a preparation of purified mitochondria, or GO:0005634 (nucleus) for cells
      milled so the lamellae pass through the nucleus.'
    comments:
    - 'A property of the whole sample, set when it is prepared. It does not identify
      anything picked, segmented or otherwise located in an image: a picked ribosome
      or a segmented membrane is a finding about one image, not a description of the
      sample, and belongs in a SpatialAnnotation.'
    - 'Leave it unset for a purified protein or complex, and for whole cells or tissue
      imaged without targeting a particular compartment; sample_type: cell or tissue
      already says what the sample is.'
    - Corresponds to cell_component on a Biohub CryoET Data Portal dataset.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.cell_component_id
    rank: 1000
    alias: cellular_component
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  development_stage:
    name: development_stage
    description: Developmental stage of the organism the sample was taken from (e.g.,
      an HsapDv or UBERON stage term).
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.development_stage_ontology_id
    rank: 1000
    alias: development_stage
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  condition:
    name: condition
    description: 'State of health of the organism or cells the sample was taken from:
      a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease),
      or PATO:0000461 where the source says it was normal.'
    comments:
    - 'A value here does not by itself mean a disease. Leave it unset when the source
      says nothing: unset means not stated, and PATO:0000461 means stated to be normal.'
    - 'For a cell line taken from a tumour, this is the tumour''s disease. Treatments,
      buffers and temperatures are not conditions in this sense: they belong in the
      sample preparation, buffer_composition and storage_conditions.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Dataset.disease_ontology_id
    rank: 1000
    alias: condition
    owner: Sample
    domain_of:
    - Sample
    range: OntologyTerm
  parent_sample_id:
    name: parent_sample_id
    description: Reference to parent sample for derivation tracking
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: parent_sample_id
    owner: Sample
    domain_of:
    - Sample
    range: Sample
  purity_percentage:
    name: purity_percentage
    description: 'Sample purity, typically specified as a percentage (range: 0-100).
      Data providers may specify as decimal fraction by including the unit in the
      QuantityValue.'
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: purity_percentage
    owner: Sample
    domain_of:
    - Sample
    range: QuantityValue
    inlined: true
  quality_metrics:
    name: quality_metrics
    description: Quality control metrics for the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: quality_metrics
    owner: Sample
    domain_of:
    - Sample
    - ExperimentRun
    range: string
  functional_sites:
    name: functional_sites
    description: Functional site annotations for proteins in the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: functional_sites
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: FunctionalSite
    multivalued: true
    inlined: true
    inlined_as_list: true
  structural_features:
    name: structural_features
    description: Structural feature annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: structural_features
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: StructuralFeature
    multivalued: true
    inlined: true
    inlined_as_list: true
  protein_interactions:
    name: protein_interactions
    description: Protein-protein interaction annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: protein_interactions
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: ProteinProteinInteraction
    multivalued: true
    inlined: true
    inlined_as_list: true
  ligand_interactions:
    name: ligand_interactions
    description: Small molecule interaction annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ligand_interactions
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - FunctionalSite
    - AggregatedProteinView
    range: LigandInteraction
    multivalued: true
    inlined: true
    inlined_as_list: true
  mutation_effects:
    name: mutation_effects
    description: Effects of mutations present in the sample
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: mutation_effects
    owner: Sample
    domain_of:
    - Sample
    - Protein
    range: MutationEffect
    multivalued: true
    inlined: true
    inlined_as_list: true
  ptm_annotations:
    name: ptm_annotations
    description: Post-translational modification annotations
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ptm_annotations
    owner: Sample
    domain_of:
    - Sample
    - Protein
    range: PostTranslationalModification
    multivalued: true
    inlined: true
    inlined_as_list: true
  biophysical_properties:
    name: biophysical_properties
    description: Measured or predicted biophysical properties
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: biophysical_properties
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: BiophysicalProperty
    multivalued: true
    inlined: true
    inlined_as_list: true
  evolutionary_conservation:
    name: evolutionary_conservation
    description: Evolutionary conservation data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: evolutionary_conservation
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: EvolutionaryConservation
    inlined: true
  conformational_ensemble:
    name: conformational_ensemble
    description: Conformational states and dynamics
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: conformational_ensemble
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: ConformationalEnsemble
    inlined: true
  database_cross_references:
    name: database_cross_references
    description: Cross-references to external databases
    from_schema: http://w3id.org/lambda/
    alias: database_cross_references
    owner: Sample
    domain_of:
    - Study
    - Sample
    range: DatabaseCrossReference
    multivalued: true
    inlined: true
    inlined_as_list: true
  protein_name:
    name: protein_name
    description: Name of the protein as the facility or depositor recorded it. A display
      and search field; the canonical name, sequence and identifiers live on the linked
      Protein.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Protein_Name
    rank: 1000
    alias: protein_name
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - AggregatedProteinView
    range: string
  construct:
    name: construct
    description: Construct description (e.g., domain boundaries, truncations)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Construct
    rank: 1000
    alias: construct
    owner: Sample
    domain_of:
    - Sample
    range: string
  tag:
    name: tag
    description: Affinity tag (e.g., His6, GST, MBP)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Tag
    rank: 1000
    alias: tag
    owner: Sample
    domain_of:
    - Sample
    range: string
  mutations:
    name: mutations
    description: Mutations present in the sample
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Mutations
    rank: 1000
    alias: mutations
    owner: Sample
    domain_of:
    - Sample
    - ProteinConstruct
    - AggregatedProteinView
    range: string
  expression_system:
    name: expression_system
    description: Expression system used
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Expression_System
    rank: 1000
    alias: expression_system
    owner: Sample
    domain_of:
    - Sample
    - SamplePreparation
    range: string
  ligand:
    name: ligand
    description: Ligand or small molecule bound to sample, as the facility recorded
      it. A display and search field; the structured form is a SampleComponent of
      type small_molecule pointing at a SmallMolecule record, with a SampleComponentInteraction
      saying what it binds.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ligand
    rank: 1000
    alias: ligand
    owner: Sample
    domain_of:
    - Sample
    range: string
  oligomeric_state:
    name: oligomeric_state
    description: Oligomeric state of the sample (e.g., monomer, dimer, tetramer, hexamer)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: oligomeric_state
    owner: Sample
    domain_of:
    - Sample
    range: string
  additional_metrics:
    name: additional_metrics
    description: Numeric values the source reports that have no named slot on this
      class, each a QuantityValue whose attribute names the source item it came from
      (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts
      a value here only after checking that no named slot fits; a value that recurs
      across sources should get a named slot instead.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: additional_metrics
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - ProteinConstruct
    - NucleicAcid
    - SmallMolecule
    - SampleComponent
    - SamplePreparation
    - Instrument
    - ExperimentRun
    - WorkflowRun
    - TiltSeries
    - TiltSeriesAlignment
    - Tomogram
    - SpatialAnnotation
    - ResolutionShell
    range: QuantityValue
    multivalued: true
    inlined: true
    inlined_as_list: true
  additional_properties:
    name: additional_properties
    description: Text values the source reports that have no named slot on this class,
      each a TextValue whose attribute names the source item it came from. The same
      rule as additional_metrics applies.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: additional_properties
    owner: Sample
    domain_of:
    - Sample
    - Protein
    - ProteinConstruct
    - NucleicAcid
    - SmallMolecule
    - SampleComponent
    - SamplePreparation
    - Instrument
    - ExperimentRun
    - WorkflowRun
    - TiltSeries
    - TiltSeriesAlignment
    - Tomogram
    - SpatialAnnotation
    range: TextValue
    multivalued: true
    inlined: true
    inlined_as_list: true
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: Sample
    domain_of:
    - NamedThing
    - Attribute
    range: uriorcurie
    required: true
  title:
    name: title
    description: A human-readable name or title for this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    slot_uri: dcterms:title
    alias: title
    owner: Sample
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Sample
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>