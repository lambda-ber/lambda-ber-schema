

# Slot: affine_transformation_matrix 


_A 4x4 homogeneous affine transformation of the volume, such as the flip or rotation the portal records for an author-submitted tomogram. Omitted means none was recorded; the portal's default is the identity._





URI: [lambda:affine_transformation_matrix](http://w3id.org/lambda/affine_transformation_matrix)
Alias: affine_transformation_matrix

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [Matrix4x4](Matrix4x4.md)




## Comments

* Copied as the source gives it. Neither the portal nor this schema fixes the direction of the mapping, the axis order, the origin or the handedness, so two matrices from different sources are not comparable on their values alone.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:affine_transformation_matrix |
| native | lambda:affine_transformation_matrix |
| close | cdp:Alignment.affine_transformation_matrix |




## LinkML Source

<details>
```yaml
name: affine_transformation_matrix
description: A 4x4 homogeneous affine transformation of the volume, such as the flip
  or rotation the portal records for an author-submitted tomogram. Omitted means none
  was recorded; the portal's default is the identity.
comments:
- Copied as the source gives it. Neither the portal nor this schema fixes the direction
  of the mapping, the axis order, the origin or the handedness, so two matrices from
  different sources are not comparable on their values alone.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Alignment.affine_transformation_matrix
rank: 1000
alias: affine_transformation_matrix
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: Matrix4x4
inlined: true

```
</details>