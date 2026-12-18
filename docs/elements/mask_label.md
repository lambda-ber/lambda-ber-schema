

# Slot: mask_label 


_Voxel value that marks the annotated object, for a mask file that labels several kinds of object. Omit it for a mask of one kind._





URI: [lambda:mask_label](http://w3id.org/lambda/mask_label)
Alias: mask_label

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) | M:N link between AnnotationShape and the DataFile that holds its geometry |  no  |






## Properties

* Range: [Integer](Integer.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:mask_label |
| native | lambda:mask_label |




## LinkML Source

<details>
```yaml
name: mask_label
description: Voxel value that marks the annotated object, for a mask file that labels
  several kinds of object. Omit it for a mask of one kind.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: mask_label
owner: AnnotationShapeFileAssociation
domain_of:
- AnnotationShapeFileAssociation
range: integer

```
</details>