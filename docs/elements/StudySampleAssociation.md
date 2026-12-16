

# Class: StudySampleAssociation 


_M:N link between Study and Sample with role metadata_





URI: [lambda:StudySampleAssociation](http://w3id.org/lambda/StudySampleAssociation)





```mermaid
 classDiagram
    class StudySampleAssociation
    click StudySampleAssociation href "../StudySampleAssociation/"
      StudySampleAssociation : date_added
        
      StudySampleAssociation : role
        
          
    
        
        
        StudySampleAssociation --> "0..1" SampleRoleEnum : role
        click SampleRoleEnum href "../SampleRoleEnum/"
    

        
      StudySampleAssociation : sample_id
        
          
    
        
        
        StudySampleAssociation --> "1" Sample : sample_id
        click Sample href "../Sample/"
    

        
      StudySampleAssociation : study_id
        
          
    
        
        
        StudySampleAssociation --> "1" Study : study_id
        click Study href "../Study/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [study_id](study_id.md) | 1 <br/> [Study](Study.md) | Reference to the study | direct |
| [sample_id](sample_id.md) | 1 <br/> [Sample](Sample.md) | Reference to the sample | direct |
| [role](role.md) | 0..1 <br/> [SampleRoleEnum](SampleRoleEnum.md) | Role of sample in study (e | direct |
| [date_added](date_added.md) | 0..1 <br/> [Date](Date.md) | Date when sample was added to study | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [study_sample_associations](study_sample_associations.md) | range | [StudySampleAssociation](StudySampleAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:StudySampleAssociation |
| native | lambda:StudySampleAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: StudySampleAssociation
description: M:N link between Study and Sample with role metadata
from_schema: http://w3id.org/lambda/
attributes:
  study_id:
    name: study_id
    description: Reference to the study
    from_schema: http://w3id.org/lambda/
    domain_of:
    - StudyPublicationAssociation
    - StudySampleAssociation
    - StudyExperimentAssociation
    - StudyWorkflowAssociation
    - StudyPersonAssociation
    - StudyOrganizationAssociation
    range: Study
    required: true
  sample_id:
    name: sample_id
    description: Reference to the sample
    from_schema: http://w3id.org/lambda/
    domain_of:
    - SampleComponent
    - SamplePreparation
    - StudySampleAssociation
    - ExperimentSampleAssociation
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    - SampleComponentInteraction
    range: Sample
    required: true
  role:
    name: role
    description: Role of sample in study (e.g., target, control, reference)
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
    range: SampleRoleEnum
  date_added:
    name: date_added
    description: Date when sample was added to study
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - StudySampleAssociation
    range: date

```
</details>

### Induced

<details>
```yaml
name: StudySampleAssociation
description: M:N link between Study and Sample with role metadata
from_schema: http://w3id.org/lambda/
attributes:
  study_id:
    name: study_id
    description: Reference to the study
    from_schema: http://w3id.org/lambda/
    alias: study_id
    owner: StudySampleAssociation
    domain_of:
    - StudyPublicationAssociation
    - StudySampleAssociation
    - StudyExperimentAssociation
    - StudyWorkflowAssociation
    - StudyPersonAssociation
    - StudyOrganizationAssociation
    range: Study
    required: true
  sample_id:
    name: sample_id
    description: Reference to the sample
    from_schema: http://w3id.org/lambda/
    alias: sample_id
    owner: StudySampleAssociation
    domain_of:
    - SampleComponent
    - SamplePreparation
    - StudySampleAssociation
    - ExperimentSampleAssociation
    - SampleProteinAssociation
    - SampleNucleicAcidAssociation
    - SampleComponentInteraction
    range: Sample
    required: true
  role:
    name: role
    description: Role of sample in study (e.g., target, control, reference)
    from_schema: http://w3id.org/lambda/
    alias: role
    owner: StudySampleAssociation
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
    range: SampleRoleEnum
  date_added:
    name: date_added
    description: Date when sample was added to study
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: date_added
    owner: StudySampleAssociation
    domain_of:
    - StudySampleAssociation
    range: date

```
</details>