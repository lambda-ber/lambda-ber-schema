

# Class: WorkflowExperimentAssociation 


_M:N link between WorkflowRun and source ExperimentRuns_





URI: [lambda:WorkflowExperimentAssociation](http://w3id.org/lambda/WorkflowExperimentAssociation)





```mermaid
 classDiagram
    class WorkflowExperimentAssociation
    click WorkflowExperimentAssociation href "../WorkflowExperimentAssociation/"
      WorkflowExperimentAssociation : experiment_id
        
          
    
        
        
        WorkflowExperimentAssociation --> "1" ExperimentRun : experiment_id
        click ExperimentRun href "../ExperimentRun/"
    

        
      WorkflowExperimentAssociation : workflow_id
        
          
    
        
        
        WorkflowExperimentAssociation --> "1" WorkflowRun : workflow_id
        click WorkflowRun href "../WorkflowRun/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [workflow_id](workflow_id.md) | 1 <br/> [WorkflowRun](WorkflowRun.md) | Reference to the workflow run | direct |
| [experiment_id](experiment_id.md) | 1 <br/> [ExperimentRun](ExperimentRun.md) | Reference to the source experiment run | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [workflow_experiment_associations](workflow_experiment_associations.md) | range | [WorkflowExperimentAssociation](WorkflowExperimentAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:WorkflowExperimentAssociation |
| native | lambda:WorkflowExperimentAssociation |
| related | IHMCIF:_ihm_modeling_protocol_details |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WorkflowExperimentAssociation
description: M:N link between WorkflowRun and source ExperimentRuns
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_modeling_protocol_details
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
  experiment_id:
    name: experiment_id
    description: Reference to the source experiment run
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - StudyExperimentAssociation
    - ExperimentSampleAssociation
    - ExperimentInstrumentAssociation
    - WorkflowExperimentAssociation
    - ExperimentPersonAssociation
    range: ExperimentRun
    required: true

```
</details>

### Induced

<details>
```yaml
name: WorkflowExperimentAssociation
description: M:N link between WorkflowRun and source ExperimentRuns
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_modeling_protocol_details
attributes:
  workflow_id:
    name: workflow_id
    description: Reference to the workflow run
    from_schema: http://w3id.org/lambda/
    alias: workflow_id
    owner: WorkflowExperimentAssociation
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
  experiment_id:
    name: experiment_id
    description: Reference to the source experiment run
    from_schema: http://w3id.org/lambda/
    alias: experiment_id
    owner: WorkflowExperimentAssociation
    domain_of:
    - TiltSeries
    - StudyExperimentAssociation
    - ExperimentSampleAssociation
    - ExperimentInstrumentAssociation
    - WorkflowExperimentAssociation
    - ExperimentPersonAssociation
    range: ExperimentRun
    required: true

```
</details>