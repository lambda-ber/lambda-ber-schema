

# Class: WorkflowInputAssociation 


_Links input DataFiles to WorkflowRun_





URI: [lambda:WorkflowInputAssociation](http://w3id.org/lambda/WorkflowInputAssociation)





```mermaid
 classDiagram
    class WorkflowInputAssociation
    click WorkflowInputAssociation href "../WorkflowInputAssociation/"
      WorkflowInputAssociation : file_id
        
          
    
        
        
        WorkflowInputAssociation --> "1" DataFile : file_id
        click DataFile href "../DataFile/"
    

        
      WorkflowInputAssociation : input_type
        
          
    
        
        
        WorkflowInputAssociation --> "0..1" InputTypeEnum : input_type
        click InputTypeEnum href "../InputTypeEnum/"
    

        
      WorkflowInputAssociation : workflow_id
        
          
    
        
        
        WorkflowInputAssociation --> "1" WorkflowRun : workflow_id
        click WorkflowRun href "../WorkflowRun/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [workflow_id](workflow_id.md) | 1 <br/> [WorkflowRun](WorkflowRun.md) | Reference to the workflow run | direct |
| [file_id](file_id.md) | 1 <br/> [DataFile](DataFile.md) | Reference to the input data file | direct |
| [input_type](input_type.md) | 0..1 <br/> [InputTypeEnum](InputTypeEnum.md) | Type of input for the workflow | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [workflow_input_associations](workflow_input_associations.md) | range | [WorkflowInputAssociation](WorkflowInputAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:WorkflowInputAssociation |
| native | lambda:WorkflowInputAssociation |
| related | IHMCIF:_ihm_dataset_group_link, IHMCIF:_ihm_dataset_list |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WorkflowInputAssociation
description: Links input DataFiles to WorkflowRun
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_dataset_group_link
- IHMCIF:_ihm_dataset_list
attributes:
  workflow_id:
    name: workflow_id
    description: Reference to the workflow run
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
    required: true
  file_id:
    name: file_id
    description: Reference to the input data file
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  input_type:
    name: input_type
    description: Type of input for the workflow
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowInputAssociation
    range: InputTypeEnum

```
</details>

### Induced

<details>
```yaml
name: WorkflowInputAssociation
description: Links input DataFiles to WorkflowRun
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_dataset_group_link
- IHMCIF:_ihm_dataset_list
attributes:
  workflow_id:
    name: workflow_id
    description: Reference to the workflow run
    from_schema: http://w3id.org/lambda/
    alias: workflow_id
    owner: WorkflowInputAssociation
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
    required: true
  file_id:
    name: file_id
    description: Reference to the input data file
    from_schema: http://w3id.org/lambda/
    alias: file_id
    owner: WorkflowInputAssociation
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  input_type:
    name: input_type
    description: Type of input for the workflow
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: input_type
    owner: WorkflowInputAssociation
    domain_of:
    - WorkflowInputAssociation
    range: InputTypeEnum

```
</details>