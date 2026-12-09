

# Slot: tilt_index 


_Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time)._





URI: [lambda:tilt_index](http://w3id.org/lambda/tilt_index)
Alias: tilt_index

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [XRFImage](XRFImage.md) | X-ray fluorescence (XRF) image showing elemental distribution |  no  |
| [Image2D](Image2D.md) | A 2D image (micrograph, diffraction pattern) |  no  |
| [Movie](Movie.md) | Raw cryo-EM movie with frame-by-frame metadata for motion correction |  no  |
| [OpticalImage](OpticalImage.md) | Visible light optical microscopy or photography image |  no  |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |
| [FluorescenceImage](FluorescenceImage.md) | Fluorescence microscopy image capturing specific molecular targets through fl... |  no  |






## Properties

* Range: [Integer](Integer.md)

* Minimum Value: 0




## Comments

* Use acquisition_order for the order in which the tilts were collected; in a dose-symmetric scheme the two differ.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilt_index |
| native | lambda:tilt_index |




## LinkML Source

<details>
```yaml
name: tilt_index
description: Zero-based position of this image in the tilt-series stack, as ordered
  in the stack file (usually by tilt angle, not by acquisition time).
comments:
- Use acquisition_order for the order in which the tilts were collected; in a dose-symmetric
  scheme the two differ.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: tilt_index
owner: Image2D
domain_of:
- Image2D
range: integer
minimum_value: 0

```
</details>