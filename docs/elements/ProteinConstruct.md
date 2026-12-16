

# Class: ProteinConstruct 


_Detailed information about a protein construct including cloning and sequence design_





URI: [lambda:ProteinConstruct](http://w3id.org/lambda/ProteinConstruct)





```mermaid
 classDiagram
    class ProteinConstruct
    click ProteinConstruct href "../ProteinConstruct/"
      NamedThing <|-- ProteinConstruct
        click NamedThing href "../NamedThing/"
      
      ProteinConstruct : additional_metrics
        
          
    
        
        
        ProteinConstruct --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      ProteinConstruct : additional_properties
        
          
    
        
        
        ProteinConstruct --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      ProteinConstruct : amino_acid_sequence
        
      ProteinConstruct : cleavage_site
        
      ProteinConstruct : cloning_method
        
      ProteinConstruct : codon_optimization_organism
        
      ProteinConstruct : construct_description
        
      ProteinConstruct : construct_id
        
      ProteinConstruct : description
        
      ProteinConstruct : gene_name
        
      ProteinConstruct : gene_synthesis_provider
        
      ProteinConstruct : id
        
      ProteinConstruct : insert_boundaries
        
      ProteinConstruct : mutations
        
      ProteinConstruct : ncbi_taxid
        
      ProteinConstruct : promoter
        
      ProteinConstruct : protein_id
        
          
    
        
        
        ProteinConstruct --> "0..1" Protein : protein_id
        click Protein href "../Protein/"
    

        
      ProteinConstruct : selectable_marker
        
      ProteinConstruct : sequence_file_path
        
      ProteinConstruct : sequence_length_aa
        
          
    
        
        
        ProteinConstruct --> "0..1" QuantityValue : sequence_length_aa
        click QuantityValue href "../QuantityValue/"
    

        
      ProteinConstruct : sequence_verified_by
        
      ProteinConstruct : signal_peptide
        
      ProteinConstruct : tag_cterm
        
      ProteinConstruct : tag_nterm
        
      ProteinConstruct : title
        
      ProteinConstruct : uniprot_id
        
      ProteinConstruct : vector_backbone
        
      ProteinConstruct : vector_name
        
      ProteinConstruct : verification_notes
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **ProteinConstruct**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [construct_id](construct_id.md) | 1 <br/> [String](String.md) | Unique identifier for this construct | direct |
| [protein_id](protein_id.md) | 0..1 <br/> [Protein](Protein.md) | The protein this construct expresses | direct |
| [uniprot_id](uniprot_id.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | UniProt accession of the target protein as a CURIE (e | direct |
| [gene_name](gene_name.md) | 0..1 <br/> [String](String.md) | Gene name | direct |
| [ncbi_taxid](ncbi_taxid.md) | 0..1 <br/> [String](String.md) | NCBI Taxonomy ID for source organism | direct |
| [sequence_length_aa](sequence_length_aa.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Length of the protein sequence in amino acids | direct |
| [construct_description](construct_description.md) | 0..1 <br/> [String](String.md) | Human-readable description of the construct | direct |
| [gene_synthesis_provider](gene_synthesis_provider.md) | 0..1 <br/> [String](String.md) | Company or facility that synthesized the gene | direct |
| [codon_optimization_organism](codon_optimization_organism.md) | 0..1 <br/> [String](String.md) | Organism for which codons were optimized | direct |
| [vector_backbone](vector_backbone.md) | 0..1 <br/> [String](String.md) | Base plasmid backbone used | direct |
| [vector_name](vector_name.md) | 0..1 <br/> [String](String.md) | Complete vector name | direct |
| [promoter](promoter.md) | 0..1 <br/> [String](String.md) | Promoter used for expression | direct |
| [tag_nterm](tag_nterm.md) | 0..1 <br/> [String](String.md) | N-terminal tag (e | direct |
| [tag_cterm](tag_cterm.md) | 0..1 <br/> [String](String.md) | C-terminal tag | direct |
| [cleavage_site](cleavage_site.md) | 0..1 <br/> [String](String.md) | Protease cleavage site sequence | direct |
| [signal_peptide](signal_peptide.md) | 0..1 <br/> [String](String.md) | Signal peptide sequence if present | direct |
| [selectable_marker](selectable_marker.md) | 0..1 <br/> [String](String.md) | Antibiotic resistance or other selectable marker | direct |
| [cloning_method](cloning_method.md) | 0..1 <br/> [String](String.md) | Method used for cloning (e | direct |
| [insert_boundaries](insert_boundaries.md) | 0..1 <br/> [String](String.md) | Start and end positions of insert in vector | direct |
| [sequence_file_path](sequence_file_path.md) | 0..1 <br/> [String](String.md) | Path to sequence file | direct |
| [sequence_verified_by](sequence_verified_by.md) | 0..1 <br/> [String](String.md) | Method or person who verified the sequence | direct |
| [verification_notes](verification_notes.md) | 0..1 <br/> [String](String.md) | Notes from sequence verification | direct |
| [amino_acid_sequence](amino_acid_sequence.md) | 0..1 <br/> [String](String.md) | One-letter sequence of the expressed construct, tags, linkers and mutations i... | direct |
| [mutations](mutations.md) | 0..1 <br/> [String](String.md) | Point mutations or other engineered changes relative to the canonical sequenc... | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [protein_constructs](protein_constructs.md) | range | [ProteinConstruct](ProteinConstruct.md) |
| [SampleProteinAssociation](SampleProteinAssociation.md) | [construct_id](construct_id.md) | range | [ProteinConstruct](ProteinConstruct.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:ProteinConstruct |
| native | lambda:ProteinConstruct |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ProteinConstruct
description: Detailed information about a protein construct including cloning and
  sequence design
from_schema: http://w3id.org/lambda/
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  construct_id:
    name: construct_id
    description: Unique identifier for this construct
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
    - SampleProteinAssociation
    required: true
  protein_id:
    name: protein_id
    description: The protein this construct expresses. Set whenever the dataset carries
      a Protein row for it; a construct that names a protein only by accession uses
      uniprot_id instead.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
    - SampleComponent
    - SampleProteinAssociation
    - ProteinAnnotation
    - ConformationalEnsemble
    range: Protein
  uniprot_id:
    name: uniprot_id
    description: UniProt accession of the target protein as a CURIE (e.g., uniprot:P69905).
      Carries the identity when no Protein row exists in the dataset; where protein_id
      is set the two must agree, and protein_id is the join key.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Protein
    - ProteinConstruct
    - AggregatedProteinView
    range: uriorcurie
  gene_name:
    name: gene_name
    description: Gene name
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Protein
    - ProteinConstruct
    - NucleicAcid
  ncbi_taxid:
    name: ncbi_taxid
    description: NCBI Taxonomy ID for source organism
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  sequence_length_aa:
    name: sequence_length_aa
    description: Length of the protein sequence in amino acids
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
    range: QuantityValue
    inlined: true
  construct_description:
    name: construct_description
    description: Human-readable description of the construct
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  gene_synthesis_provider:
    name: gene_synthesis_provider
    description: Company or facility that synthesized the gene
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  codon_optimization_organism:
    name: codon_optimization_organism
    description: Organism for which codons were optimized
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  vector_backbone:
    name: vector_backbone
    description: Base plasmid backbone used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  vector_name:
    name: vector_name
    description: Complete vector name
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  promoter:
    name: promoter
    description: Promoter used for expression
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  tag_nterm:
    name: tag_nterm
    description: N-terminal tag (e.g., His6, MBP, GST)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  tag_cterm:
    name: tag_cterm
    description: C-terminal tag
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  cleavage_site:
    name: cleavage_site
    description: Protease cleavage site sequence
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  signal_peptide:
    name: signal_peptide
    description: Signal peptide sequence if present
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  selectable_marker:
    name: selectable_marker
    description: Antibiotic resistance or other selectable marker
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  cloning_method:
    name: cloning_method
    description: Method used for cloning (e.g., restriction digest, Gibson, InFusion)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  insert_boundaries:
    name: insert_boundaries
    description: Start and end positions of insert in vector
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  sequence_file_path:
    name: sequence_file_path
    description: Path to sequence file
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  sequence_verified_by:
    name: sequence_verified_by
    description: Method or person who verified the sequence
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  verification_notes:
    name: verification_notes
    description: Notes from sequence verification
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - ProteinConstruct
  amino_acid_sequence:
    name: amino_acid_sequence
    description: 'One-letter sequence of the expressed construct, tags, linkers and
      mutations included: the sequence of the molecule in the sample, which may differ
      from the canonical sequence on Protein'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity_poly.pdbx_seq_one_letter_code_can
    domain_of:
    - Protein
    - ProteinConstruct
    pattern: ^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$
  mutations:
    name: mutations
    description: Point mutations or other engineered changes relative to the canonical
      sequence, as the source states them ('C145A', 'E166Q, del 1-20')
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity.pdbx_mutation
    domain_of:
    - Sample
    - ProteinConstruct
    - AggregatedProteinView
    range: string

```
</details>

### Induced

<details>
```yaml
name: ProteinConstruct
description: Detailed information about a protein construct including cloning and
  sequence design
from_schema: http://w3id.org/lambda/
is_a: NamedThing
attributes:
  construct_id:
    name: construct_id
    description: Unique identifier for this construct
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: construct_id
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    - SampleProteinAssociation
    range: string
    required: true
  protein_id:
    name: protein_id
    description: The protein this construct expresses. Set whenever the dataset carries
      a Protein row for it; a construct that names a protein only by accession uses
      uniprot_id instead.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: protein_id
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    - SampleComponent
    - SampleProteinAssociation
    - ProteinAnnotation
    - ConformationalEnsemble
    range: Protein
  uniprot_id:
    name: uniprot_id
    description: UniProt accession of the target protein as a CURIE (e.g., uniprot:P69905).
      Carries the identity when no Protein row exists in the dataset; where protein_id
      is set the two must agree, and protein_id is the join key.
    from_schema: http://w3id.org/lambda/
    alias: uniprot_id
    owner: ProteinConstruct
    domain_of:
    - Protein
    - ProteinConstruct
    - AggregatedProteinView
    range: uriorcurie
  gene_name:
    name: gene_name
    description: Gene name
    from_schema: http://w3id.org/lambda/
    alias: gene_name
    owner: ProteinConstruct
    domain_of:
    - Protein
    - ProteinConstruct
    - NucleicAcid
    range: string
  ncbi_taxid:
    name: ncbi_taxid
    description: NCBI Taxonomy ID for source organism
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ncbi_taxid
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  sequence_length_aa:
    name: sequence_length_aa
    description: Length of the protein sequence in amino acids
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sequence_length_aa
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: QuantityValue
    inlined: true
  construct_description:
    name: construct_description
    description: Human-readable description of the construct
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: construct_description
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  gene_synthesis_provider:
    name: gene_synthesis_provider
    description: Company or facility that synthesized the gene
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: gene_synthesis_provider
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  codon_optimization_organism:
    name: codon_optimization_organism
    description: Organism for which codons were optimized
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: codon_optimization_organism
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  vector_backbone:
    name: vector_backbone
    description: Base plasmid backbone used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: vector_backbone
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  vector_name:
    name: vector_name
    description: Complete vector name
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: vector_name
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  promoter:
    name: promoter
    description: Promoter used for expression
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: promoter
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  tag_nterm:
    name: tag_nterm
    description: N-terminal tag (e.g., His6, MBP, GST)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tag_nterm
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  tag_cterm:
    name: tag_cterm
    description: C-terminal tag
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tag_cterm
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  cleavage_site:
    name: cleavage_site
    description: Protease cleavage site sequence
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cleavage_site
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  signal_peptide:
    name: signal_peptide
    description: Signal peptide sequence if present
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: signal_peptide
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  selectable_marker:
    name: selectable_marker
    description: Antibiotic resistance or other selectable marker
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: selectable_marker
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  cloning_method:
    name: cloning_method
    description: Method used for cloning (e.g., restriction digest, Gibson, InFusion)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cloning_method
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  insert_boundaries:
    name: insert_boundaries
    description: Start and end positions of insert in vector
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: insert_boundaries
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  sequence_file_path:
    name: sequence_file_path
    description: Path to sequence file
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sequence_file_path
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  sequence_verified_by:
    name: sequence_verified_by
    description: Method or person who verified the sequence
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sequence_verified_by
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  verification_notes:
    name: verification_notes
    description: Notes from sequence verification
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: verification_notes
    owner: ProteinConstruct
    domain_of:
    - ProteinConstruct
    range: string
  amino_acid_sequence:
    name: amino_acid_sequence
    description: 'One-letter sequence of the expressed construct, tags, linkers and
      mutations included: the sequence of the molecule in the sample, which may differ
      from the canonical sequence on Protein'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity_poly.pdbx_seq_one_letter_code_can
    alias: amino_acid_sequence
    owner: ProteinConstruct
    domain_of:
    - Protein
    - ProteinConstruct
    range: string
    pattern: ^[ACDEFGHIKLMNPQRSTVWYBJOUXZ]+$
  mutations:
    name: mutations
    description: Point mutations or other engineered changes relative to the canonical
      sequence, as the source states them ('C145A', 'E166Q, del 1-20')
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_entity.pdbx_mutation
    alias: mutations
    owner: ProteinConstruct
    domain_of:
    - Sample
    - ProteinConstruct
    - AggregatedProteinView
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
    owner: ProteinConstruct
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
    owner: ProteinConstruct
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
    owner: ProteinConstruct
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
    owner: ProteinConstruct
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: ProteinConstruct
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>