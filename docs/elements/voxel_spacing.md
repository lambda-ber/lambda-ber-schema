

# Slot: voxel_spacing 


_Voxel spacing of the grid the file's coordinates or voxels are on, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:voxel_spacing](http://w3id.org/lambda/voxel_spacing)
Alias: voxel_spacing

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | M:N link between an annotation's DataFile and the reconstruction whose coordi... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:voxel_spacing |
| native | lambda:voxel_spacing |




## LinkML Source

<details>
```yaml
name: voxel_spacing
description: Voxel spacing of the grid the file's coordinates or voxels are on, typically
  specified in Angstroms. Data providers may specify alternative units by including
  the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: voxel_spacing
owner: AnnotationFileReconstructionAssociation
domain_of:
- AnnotationFileReconstructionAssociation
range: QuantityValue
inlined: true

```
</details>