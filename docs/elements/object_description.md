

# Slot: object_description 


_Anything about the located objects that the name and state do not say_





URI: [lambda:object_description](http://w3id.org/lambda/object_description)
Alias: object_description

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
| self | lambda:object_description |
| native | lambda:object_description |
| exact | cdp:Annotation.object_description |




## LinkML Source

<details>
```yaml
name: object_description
description: Anything about the located objects that the name and state do not say
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.object_description
rank: 1000
alias: object_description
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: string

```
</details>