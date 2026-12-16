

# Slot: alignment_tilt_angle 


_Tilt angle of this image as the alignment used it, refined or as given to the alignment, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:alignment_tilt_angle](http://w3id.org/lambda/alignment_tilt_angle)
Alias: alignment_tilt_angle

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* Corresponds to tilt_angle on a portal PerSectionAlignmentParameters. Image2D.tilt_angle is the nominal angle the microscope reported; this one belongs to the alignment, and tomograms reconstructed from different alignments may use different values.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:alignment_tilt_angle |
| native | lambda:alignment_tilt_angle |
| exact | cdp:PerSectionAlignmentParameters.tilt_angle |




## LinkML Source

<details>
```yaml
name: alignment_tilt_angle
description: Tilt angle of this image as the alignment used it, refined or as given
  to the alignment, typically specified in degrees. Data providers may specify alternative
  units by including the unit in the QuantityValue.
comments:
- Corresponds to tilt_angle on a portal PerSectionAlignmentParameters. Image2D.tilt_angle
  is the nominal angle the microscope reported; this one belongs to the alignment,
  and tomograms reconstructed from different alignments may use different values.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters.tilt_angle
rank: 1000
alias: alignment_tilt_angle
owner: TiltSeriesAlignmentParameters
domain_of:
- TiltSeriesAlignmentParameters
range: QuantityValue
inlined: true

```
</details>