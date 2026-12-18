

# Slot: object_state 


_State of the located objects, where the annotation distinguishes one (e.g., apo, dimeric, 96 nm repeat, limiting membrane)_





URI: [lambda:object_state](http://w3id.org/lambda/object_state)
Alias: object_state

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:object_state |
| native | lambda:object_state |
| exact | cdp:Annotation.object_state |




## LinkML Source

<details>
```yaml
name: object_state
description: State of the located objects, where the annotation distinguishes one
  (e.g., apo, dimeric, 96 nm repeat, limiting membrane)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.object_state
rank: 1000
alias: object_state
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: string

```
</details>