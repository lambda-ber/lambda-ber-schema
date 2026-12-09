

# Class: MolecularComposition 


_Molecular composition of a sample_





URI: [lambda:MolecularComposition](http://w3id.org/lambda/MolecularComposition)





```mermaid
 classDiagram
    class MolecularComposition
    click MolecularComposition href "../MolecularComposition/"
      AttributeGroup <|-- MolecularComposition
        click AttributeGroup href "../AttributeGroup/"
      
      MolecularComposition : description
        
      MolecularComposition : ligands
        
      MolecularComposition : modifications
        
      MolecularComposition : sequences
        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **MolecularComposition**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [sequences](sequences.md) | * <br/> [String](String.md) | Amino acid or nucleotide sequences | direct |
| [modifications](modifications.md) | * <br/> [String](String.md) | Post-translational modifications or chemical modifications | direct |
| [ligands](ligands.md) | * <br/> [String](String.md) | Bound ligands or cofactors, as free text | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Sample](Sample.md) | [molecular_composition](molecular_composition.md) | range | [MolecularComposition](MolecularComposition.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:MolecularComposition |
| native | lambda:MolecularComposition |
| related | IHMCIF:_ihm_entity_poly_segment, IHMCIF:_ihm_struct_assembly_details |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: MolecularComposition
description: Molecular composition of a sample
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_entity_poly_segment
- IHMCIF:_ihm_struct_assembly_details
is_a: AttributeGroup
attributes:
  sequences:
    name: sequences
    description: Amino acid or nucleotide sequences
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MolecularComposition
    range: string
    multivalued: true
  modifications:
    name: modifications
    description: Post-translational modifications or chemical modifications
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MolecularComposition
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    range: string
    multivalued: true
  ligands:
    name: ligands
    description: Bound ligands or cofactors, as free text. The structured form is
      SampleComponent.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MolecularComposition
    range: string
    multivalued: true

```
</details>

### Induced

<details>
```yaml
name: MolecularComposition
description: Molecular composition of a sample
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_entity_poly_segment
- IHMCIF:_ihm_struct_assembly_details
is_a: AttributeGroup
attributes:
  sequences:
    name: sequences
    description: Amino acid or nucleotide sequences
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sequences
    owner: MolecularComposition
    domain_of:
    - MolecularComposition
    range: string
    multivalued: true
  modifications:
    name: modifications
    description: Post-translational modifications or chemical modifications
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: modifications
    owner: MolecularComposition
    domain_of:
    - MolecularComposition
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    range: string
    multivalued: true
  ligands:
    name: ligands
    description: Bound ligands or cofactors, as free text. The structured form is
      SampleComponent.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ligands
    owner: MolecularComposition
    domain_of:
    - MolecularComposition
    range: string
    multivalued: true
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: MolecularComposition
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>