

# Class: SpatialAnnotationPersonAssociation 


_M:N link between SpatialAnnotation and Person with role metadata - who made the annotation. Annotations are often made by different people from those who collected the data._





URI: [lambda:SpatialAnnotationPersonAssociation](http://w3id.org/lambda/SpatialAnnotationPersonAssociation)





```mermaid
 classDiagram
    class SpatialAnnotationPersonAssociation
    click SpatialAnnotationPersonAssociation href "../SpatialAnnotationPersonAssociation/"
      SpatialAnnotationPersonAssociation : annotation_id
        
          
    
        
        
        SpatialAnnotationPersonAssociation --> "1" SpatialAnnotation : annotation_id
        click SpatialAnnotation href "../SpatialAnnotation/"
    

        
      SpatialAnnotationPersonAssociation : author_position
        
      SpatialAnnotationPersonAssociation : corresponding
        
      SpatialAnnotationPersonAssociation : person_id
        
          
    
        
        
        SpatialAnnotationPersonAssociation --> "1" Person : person_id
        click Person href "../Person/"
    

        
      SpatialAnnotationPersonAssociation : primary_author
        
      SpatialAnnotationPersonAssociation : role
        
          
    
        
        
        SpatialAnnotationPersonAssociation --> "0..1" PersonRoleEnum : role
        click PersonRoleEnum href "../PersonRoleEnum/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [annotation_id](annotation_id.md) | 1 <br/> [SpatialAnnotation](SpatialAnnotation.md) | Reference to the spatial annotation | direct |
| [person_id](person_id.md) | 1 <br/> [Person](Person.md) | Reference to the person | direct |
| [role](role.md) | 0..1 <br/> [PersonRoleEnum](PersonRoleEnum.md) | Capacity in which the person is attached to the annotation | direct |
| [author_position](author_position.md) | 0..1 <br/> [Integer](Integer.md) | Position in the annotation's author list | direct |
| [corresponding](corresponding.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether this person is a corresponding author for the annotation | direct |
| [primary_author](primary_author.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether this person is one of the main people who made the annotation | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [spatial_annotation_person_associations](spatial_annotation_person_associations.md) | range | [SpatialAnnotationPersonAssociation](SpatialAnnotationPersonAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:SpatialAnnotationPersonAssociation |
| native | lambda:SpatialAnnotationPersonAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SpatialAnnotationPersonAssociation
description: M:N link between SpatialAnnotation and Person with role metadata - who
  made the annotation. Annotations are often made by different people from those who
  collected the data.
from_schema: http://w3id.org/lambda/
attributes:
  annotation_id:
    name: annotation_id
    description: Reference to the spatial annotation
    from_schema: http://w3id.org/lambda/
    domain_of:
    - AnnotationShape
    - SpatialAnnotationPersonAssociation
    range: SpatialAnnotation
    required: true
  person_id:
    name: person_id
    description: Reference to the person
    from_schema: http://w3id.org/lambda/
    domain_of:
    - StudyPersonAssociation
    - ExperimentPersonAssociation
    - WorkflowPersonAssociation
    - SpatialAnnotationPersonAssociation
    - PersonOrganizationAssociation
    range: Person
    required: true
  role:
    name: role
    description: Capacity in which the person is attached to the annotation
    from_schema: http://w3id.org/lambda/
    domain_of:
    - SampleComponent
    - StudySampleAssociation
    - ExperimentSampleAssociation
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    - ExperimentInstrumentAssociation
    - StudyPersonAssociation
    - ExperimentPersonAssociation
    - WorkflowPersonAssociation
    - SpatialAnnotationPersonAssociation
    - StudyOrganizationAssociation
    - PersonOrganizationAssociation
    range: PersonRoleEnum
  author_position:
    name: author_position
    description: Position in the annotation's author list. 1 is first author. Absent
      when the source does not state an order; do not invent one.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.author_list_order
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: integer
  corresponding:
    name: corresponding
    description: Whether this person is a corresponding author for the annotation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.corresponding_author_status
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: boolean
  primary_author:
    name: primary_author
    description: Whether this person is one of the main people who made the annotation
    comments:
    - 'Corresponds to the portal''s primary_author_status. Not the same as author_position
      1: some portal annotations name eight primary authors.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.primary_author_status
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: boolean

```
</details>

### Induced

<details>
```yaml
name: SpatialAnnotationPersonAssociation
description: M:N link between SpatialAnnotation and Person with role metadata - who
  made the annotation. Annotations are often made by different people from those who
  collected the data.
from_schema: http://w3id.org/lambda/
attributes:
  annotation_id:
    name: annotation_id
    description: Reference to the spatial annotation
    from_schema: http://w3id.org/lambda/
    alias: annotation_id
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - AnnotationShape
    - SpatialAnnotationPersonAssociation
    range: SpatialAnnotation
    required: true
  person_id:
    name: person_id
    description: Reference to the person
    from_schema: http://w3id.org/lambda/
    alias: person_id
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - StudyPersonAssociation
    - ExperimentPersonAssociation
    - WorkflowPersonAssociation
    - SpatialAnnotationPersonAssociation
    - PersonOrganizationAssociation
    range: Person
    required: true
  role:
    name: role
    description: Capacity in which the person is attached to the annotation
    from_schema: http://w3id.org/lambda/
    alias: role
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - SampleComponent
    - StudySampleAssociation
    - ExperimentSampleAssociation
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    - ExperimentInstrumentAssociation
    - StudyPersonAssociation
    - ExperimentPersonAssociation
    - WorkflowPersonAssociation
    - SpatialAnnotationPersonAssociation
    - StudyOrganizationAssociation
    - PersonOrganizationAssociation
    range: PersonRoleEnum
  author_position:
    name: author_position
    description: Position in the annotation's author list. 1 is first author. Absent
      when the source does not state an order; do not invent one.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.author_list_order
    alias: author_position
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: integer
  corresponding:
    name: corresponding
    description: Whether this person is a corresponding author for the annotation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.corresponding_author_status
    alias: corresponding
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: boolean
  primary_author:
    name: primary_author
    description: Whether this person is one of the main people who made the annotation
    comments:
    - 'Corresponds to the portal''s primary_author_status. Not the same as author_position
      1: some portal annotations name eight primary authors.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationAuthor.primary_author_status
    alias: primary_author
    owner: SpatialAnnotationPersonAssociation
    domain_of:
    - StudyPersonAssociation
    - SpatialAnnotationPersonAssociation
    range: boolean

```
</details>