

# Slot: shape_id 


_Reference to the annotation shape_





URI: [lambda:shape_id](http://w3id.org/lambda/shape_id)
Alias: shape_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) | M:N link between AnnotationShape and the DataFile that holds its geometry |  no  |






## Properties

* Range: [AnnotationShape](AnnotationShape.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:shape_id |
| native | lambda:shape_id |




## LinkML Source

<details>
```yaml
name: shape_id
description: Reference to the annotation shape
from_schema: http://w3id.org/lambda/
rank: 1000
alias: shape_id
owner: AnnotationShapeFileAssociation
domain_of:
- AnnotationShapeFileAssociation
range: AnnotationShape
required: true

```
</details>