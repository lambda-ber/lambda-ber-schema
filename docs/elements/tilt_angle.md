

# Slot: tilt_angle 


_Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:tilt_angle](http://w3id.org/lambda/tilt_angle)
Alias: tilt_angle

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Movie](Movie.md) | Raw cryo-EM movie with frame-by-frame metadata for motion correction |  no  |
| [FluorescenceImage](FluorescenceImage.md) | Fluorescence microscopy image capturing specific molecular targets through fl... |  no  |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |
| [Image2D](Image2D.md) | A 2D image (micrograph, diffraction pattern) |  no  |
| [XRFImage](XRFImage.md) | X-ray fluorescence (XRF) image showing elemental distribution |  no  |
| [OpticalImage](OpticalImage.md) | Visible light optical microscopy or photography image |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* This is the raw angle the microscope reported. The refined angle from tilt-series alignment belongs with the alignment, not here.
* For a single-orientation acquisition at a fixed tilt, use ExperimentRun.stage_tilt instead.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilt_angle |
| native | lambda:tilt_angle |
| exact | cdp:PerSectionParameters.raw_angle |




## LinkML Source

<details>
```yaml
name: tilt_angle
description: Nominal stage tilt angle at which this image was acquired, as reported
  by the microscope, typically specified in degrees. Data providers may specify alternative
  units by including the unit in the QuantityValue.
comments:
- This is the raw angle the microscope reported. The refined angle from tilt-series
  alignment belongs with the alignment, not here.
- For a single-orientation acquisition at a fixed tilt, use ExperimentRun.stage_tilt
  instead.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionParameters.raw_angle
rank: 1000
alias: tilt_angle
owner: Image2D
domain_of:
- Image2D
range: QuantityValue
inlined: true

```
</details>