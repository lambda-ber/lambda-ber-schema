

# Slot: shape_type 


_Kind of geometry_





URI: [lambda:shape_type](http://w3id.org/lambda/shape_type)
Alias: shape_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationShape](AnnotationShape.md) | One geometric representation of a spatial annotation |  no  |






## Properties

* Range: [AnnotationShapeTypeEnum](AnnotationShapeTypeEnum.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:shape_type |
| native | lambda:shape_type |
| exact | cdp:AnnotationShape.shape_type |




## LinkML Source

<details>
```yaml
name: shape_type
description: Kind of geometry
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationShape.shape_type
rank: 1000
alias: shape_type
owner: AnnotationShape
domain_of:
- AnnotationShape
range: AnnotationShapeTypeEnum
required: true

```
</details>