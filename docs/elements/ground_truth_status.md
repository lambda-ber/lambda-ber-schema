

# Slot: ground_truth_status 


_Whether the annotator considers this annotation ground truth_





URI: [lambda:ground_truth_status](http://w3id.org/lambda/ground_truth_status)
Alias: ground_truth_status

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [Boolean](Boolean.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:ground_truth_status |
| native | lambda:ground_truth_status |
| exact | cdp:Annotation.ground_truth_status |




## LinkML Source

<details>
```yaml
name: ground_truth_status
description: Whether the annotator considers this annotation ground truth
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.ground_truth_status
rank: 1000
alias: ground_truth_status
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: boolean

```
</details>