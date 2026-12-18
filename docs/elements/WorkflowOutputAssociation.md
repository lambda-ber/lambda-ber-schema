

# Class: WorkflowOutputAssociation 


_Links output DataFiles to WorkflowRun_





URI: [lambda:WorkflowOutputAssociation](http://w3id.org/lambda/WorkflowOutputAssociation)





```mermaid
 classDiagram
    class WorkflowOutputAssociation
    click WorkflowOutputAssociation href "../WorkflowOutputAssociation/"
      WorkflowOutputAssociation : conformational_state
        
      WorkflowOutputAssociation : file_id
        
          
    
        
        
        WorkflowOutputAssociation --> "1" DataFile : file_id
        click DataFile href "../DataFile/"
    

        
      WorkflowOutputAssociation : number_of_particles
        
      WorkflowOutputAssociation : output_type
        
          
    
        
        
        WorkflowOutputAssociation --> "0..1" OutputTypeEnum : output_type
        click OutputTypeEnum href "../OutputTypeEnum/"
    

        
      WorkflowOutputAssociation : workflow_id
        
          
    
        
        
        WorkflowOutputAssociation --> "1" WorkflowRun : workflow_id
        click WorkflowRun href "../WorkflowRun/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [workflow_id](workflow_id.md) | 1 <br/> [WorkflowRun](WorkflowRun.md) | Reference to the workflow run | direct |
| [file_id](file_id.md) | 1 <br/> [DataFile](DataFile.md) | Reference to the output data file | direct |
| [output_type](output_type.md) | 0..1 <br/> [OutputTypeEnum](OutputTypeEnum.md) | Type of output from the workflow | direct |
| [conformational_state](conformational_state.md) | 0..1 <br/> [String](String.md) | Label of the conformational state or class this output describes, for a workf... | direct |
| [number_of_particles](number_of_particles.md) | 0..1 <br/> [Integer](Integer.md) | Number of particles assigned to the state or class this output describes | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [workflow_output_associations](workflow_output_associations.md) | range | [WorkflowOutputAssociation](WorkflowOutputAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:WorkflowOutputAssociation |
| native | lambda:WorkflowOutputAssociation |
| related | IHMCIF:_ihm_model_group_link, IHMCIF:_ihm_model_list, IHMCIF:_ihm_ensemble_info |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WorkflowOutputAssociation
description: Links output DataFiles to WorkflowRun
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_model_group_link
- IHMCIF:_ihm_model_list
- IHMCIF:_ihm_ensemble_info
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
    description: Reference to the output data file
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  output_type:
    name: output_type
    description: Type of output from the workflow
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowOutputAssociation
    range: OutputTypeEnum
  conformational_state:
    name: conformational_state
    description: Label of the conformational state or class this output describes,
      for a workflow that resolves more than one (e.g., 'state A', 'activated E2P',
      'class 3'). Outputs of one run that share a label describe the same state, so
      a state's map, model and particle subset can be read together.
    comments:
    - Free text, because state labels are specific to each study. Not the same field
      as StructuralFeature.conformational_state in functional_annotation.yaml, which
      takes a ConformationalStateEnum value (open, closed, intermediate, ...) and
      describes a protein feature, not a workflow output
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_ensemble_info.ensemble_name
    - IHMCIF:_ihm_model_group.name
    rank: 1000
    domain_of:
    - WorkflowOutputAssociation
    - StructuralFeature
  number_of_particles:
    name: number_of_particles
    description: Number of particles assigned to the state or class this output describes.
      Set it only where the output is one of several per-state results; a single-state
      run records its count on WorkflowRun.number_of_particles.
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - mmCIF:_em_3d_reconstruction.num_particles
    domain_of:
    - WorkflowRun
    - WorkflowOutputAssociation
    range: integer
    minimum_value: 0

```
</details>

### Induced

<details>
```yaml
name: WorkflowOutputAssociation
description: Links output DataFiles to WorkflowRun
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_model_group_link
- IHMCIF:_ihm_model_list
- IHMCIF:_ihm_ensemble_info
attributes:
  workflow_id:
    name: workflow_id
    description: Reference to the workflow run
    from_schema: http://w3id.org/lambda/
    alias: workflow_id
    owner: WorkflowOutputAssociation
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
    description: Reference to the output data file
    from_schema: http://w3id.org/lambda/
    alias: file_id
    owner: WorkflowOutputAssociation
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  output_type:
    name: output_type
    description: Type of output from the workflow
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: output_type
    owner: WorkflowOutputAssociation
    domain_of:
    - WorkflowOutputAssociation
    range: OutputTypeEnum
  conformational_state:
    name: conformational_state
    description: Label of the conformational state or class this output describes,
      for a workflow that resolves more than one (e.g., 'state A', 'activated E2P',
      'class 3'). Outputs of one run that share a label describe the same state, so
      a state's map, model and particle subset can be read together.
    comments:
    - Free text, because state labels are specific to each study. Not the same field
      as StructuralFeature.conformational_state in functional_annotation.yaml, which
      takes a ConformationalStateEnum value (open, closed, intermediate, ...) and
      describes a protein feature, not a workflow output
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_ensemble_info.ensemble_name
    - IHMCIF:_ihm_model_group.name
    rank: 1000
    alias: conformational_state
    owner: WorkflowOutputAssociation
    domain_of:
    - WorkflowOutputAssociation
    - StructuralFeature
    range: string
  number_of_particles:
    name: number_of_particles
    description: Number of particles assigned to the state or class this output describes.
      Set it only where the output is one of several per-state results; a single-state
      run records its count on WorkflowRun.number_of_particles.
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - mmCIF:_em_3d_reconstruction.num_particles
    alias: number_of_particles
    owner: WorkflowOutputAssociation
    domain_of:
    - WorkflowRun
    - WorkflowOutputAssociation
    range: integer
    minimum_value: 0

```
</details>