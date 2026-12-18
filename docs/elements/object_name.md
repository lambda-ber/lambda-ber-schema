

# Slot: object_name 


_Name of the kind of object located, as the annotator gave it (e.g., cytosolic ribosome, membrane, microtubule)_





URI: [lambda:object_name](http://w3id.org/lambda/object_name)
Alias: object_name

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [String](String.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:object_name |
| native | lambda:object_name |
| exact | cdp:Annotation.object_name |




## LinkML Source

<details>
```yaml
name: object_name
description: Name of the kind of object located, as the annotator gave it (e.g., cytosolic
  ribosome, membrane, microtubule)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.object_name
rank: 1000
alias: object_name
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: string
required: true

```
</details>