

# Slot: in_plane_rotation 


_In-plane rotation of this image, as a 2x2 rotation matrix_





URI: [lambda:in_plane_rotation](http://w3id.org/lambda/in_plane_rotation)
Alias: in_plane_rotation

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |  no  |






## Properties

* Range: [Matrix2x2](Matrix2x2.md)




## Comments

* A matrix, as in the portal's core schema and its data; the portal's API slot text calls it an angle in degrees. In TS_026 it encodes a rotation of about 85 degrees, close to the tilt-axis angle, so it is not a small correction.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:in_plane_rotation |
| native | lambda:in_plane_rotation |
| close | cdp:PerSectionAlignmentParameters.in_plane_rotation |




## LinkML Source

<details>
```yaml
name: in_plane_rotation
description: In-plane rotation of this image, as a 2x2 rotation matrix
comments:
- A matrix, as in the portal's core schema and its data; the portal's API slot text
  calls it an angle in degrees. In TS_026 it encodes a rotation of about 85 degrees,
  close to the tilt-axis angle, so it is not a small correction.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:PerSectionAlignmentParameters.in_plane_rotation
rank: 1000
alias: in_plane_rotation
owner: TiltSeriesAlignmentParameters
domain_of:
- TiltSeriesAlignmentParameters
range: Matrix2x2
inlined: true

```
</details>