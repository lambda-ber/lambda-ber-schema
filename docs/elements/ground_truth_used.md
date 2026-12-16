

# Slot: ground_truth_used 


_What the precision and recall were measured against: another annotation, a file, or the authors' own estimate_





URI: [lambda:ground_truth_used](http://w3id.org/lambda/ground_truth_used)
Alias: ground_truth_used

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [String](String.md)




## Comments

* The portal defines this as a filename, but its published values are text such as "author estimation".

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:ground_truth_used |
| native | lambda:ground_truth_used |
| exact | cdp:Annotation.ground_truth_used |




## LinkML Source

<details>
```yaml
name: ground_truth_used
description: 'What the precision and recall were measured against: another annotation,
  a file, or the authors'' own estimate'
comments:
- The portal defines this as a filename, but its published values are text such as
  "author estimation".
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.ground_truth_used
rank: 1000
alias: ground_truth_used
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: string

```
</details>