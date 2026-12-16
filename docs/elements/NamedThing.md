

# Class: NamedThing 


_A named thing_




* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [lambda:NamedThing](http://w3id.org/lambda/NamedThing)





```mermaid
 classDiagram
    class NamedThing
    click NamedThing href "../NamedThing/"
      NamedThing <|-- Dataset
        click Dataset href "../Dataset/"
      NamedThing <|-- Study
        click Study href "../Study/"
      NamedThing <|-- Publication
        click Publication href "../Publication/"
      NamedThing <|-- Person
        click Person href "../Person/"
      NamedThing <|-- Organization
        click Organization href "../Organization/"
      NamedThing <|-- Sample
        click Sample href "../Sample/"
      NamedThing <|-- Protein
        click Protein href "../Protein/"
      NamedThing <|-- ProteinConstruct
        click ProteinConstruct href "../ProteinConstruct/"
      NamedThing <|-- NucleicAcid
        click NucleicAcid href "../NucleicAcid/"
      NamedThing <|-- SmallMolecule
        click SmallMolecule href "../SmallMolecule/"
      NamedThing <|-- SampleComponent
        click SampleComponent href "../SampleComponent/"
      NamedThing <|-- SamplePreparation
        click SamplePreparation href "../SamplePreparation/"
      NamedThing <|-- Instrument
        click Instrument href "../Instrument/"
      NamedThing <|-- ExperimentRun
        click ExperimentRun href "../ExperimentRun/"
      NamedThing <|-- WorkflowRun
        click WorkflowRun href "../WorkflowRun/"
      NamedThing <|-- DataFile
        click DataFile href "../DataFile/"
      NamedThing <|-- TiltSeries
        click TiltSeries href "../TiltSeries/"
      NamedThing <|-- TiltSeriesAlignment
        click TiltSeriesAlignment href "../TiltSeriesAlignment/"
      NamedThing <|-- Image
        click Image href "../Image/"
      NamedThing <|-- SpatialAnnotation
        click SpatialAnnotation href "../SpatialAnnotation/"
      NamedThing <|-- AnnotationShape
        click AnnotationShape href "../AnnotationShape/"
      NamedThing <|-- OntologyTerm
        click OntologyTerm href "../OntologyTerm/"
      NamedThing <|-- ProteinAnnotation
        click ProteinAnnotation href "../ProteinAnnotation/"
      NamedThing <|-- ConformationalEnsemble
        click ConformationalEnsemble href "../ConformationalEnsemble/"
      NamedThing <|-- AggregatedProteinView
        click AggregatedProteinView href "../AggregatedProteinView/"
      NamedThing <|-- MeasurementConditions
        click MeasurementConditions href "../MeasurementConditions/"
      
      NamedThing : description
        
      NamedThing : id
        
      NamedThing : title
        
      
```





## Inheritance
* **NamedThing**
    * [Dataset](Dataset.md)
    * [Study](Study.md)
    * [Publication](Publication.md)
    * [Person](Person.md)
    * [Organization](Organization.md)
    * [Sample](Sample.md)
    * [Protein](Protein.md)
    * [ProteinConstruct](ProteinConstruct.md)
    * [NucleicAcid](NucleicAcid.md)
    * [SmallMolecule](SmallMolecule.md)
    * [SampleComponent](SampleComponent.md)
    * [SamplePreparation](SamplePreparation.md)
    * [Instrument](Instrument.md)
    * [ExperimentRun](ExperimentRun.md)
    * [WorkflowRun](WorkflowRun.md)
    * [DataFile](DataFile.md)
    * [TiltSeries](TiltSeries.md)
    * [TiltSeriesAlignment](TiltSeriesAlignment.md)
    * [Image](Image.md)
    * [SpatialAnnotation](SpatialAnnotation.md)
    * [AnnotationShape](AnnotationShape.md)
    * [OntologyTerm](OntologyTerm.md)
    * [ProteinAnnotation](ProteinAnnotation.md)
    * [ConformationalEnsemble](ConformationalEnsemble.md)
    * [AggregatedProteinView](AggregatedProteinView.md)
    * [MeasurementConditions](MeasurementConditions.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | direct |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | direct |










## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:NamedThing |
| native | lambda:NamedThing |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: NamedThing
description: A named thing
from_schema: http://w3id.org/lambda/
abstract: true
attributes:
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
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
    domain_of:
    - NamedThing
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>

### Induced

<details>
```yaml
name: NamedThing
description: A named thing
from_schema: http://w3id.org/lambda/
abstract: true
attributes:
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: NamedThing
    domain_of:
    - NamedThing
    - Attribute
    range: uriorcurie
  title:
    name: title
    description: A human-readable name or title for this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    slot_uri: dcterms:title
    alias: title
    owner: NamedThing
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: NamedThing
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>