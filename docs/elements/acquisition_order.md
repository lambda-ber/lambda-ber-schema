

# Slot: acquisition_order 


_Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected._





URI: [lambda:acquisition_order](http://w3id.org/lambda/acquisition_order)
Alias: acquisition_order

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

* Range: [Integer](Integer.md)

* Minimum Value: 0




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:acquisition_order |
| native | lambda:acquisition_order |
| exact | cdp:Frame.acquisition_order |




## LinkML Source

<details>
```yaml
name: acquisition_order
description: Position of this image in the order of acquisition within its tilt series,
  starting at 0 for the first image collected.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Frame.acquisition_order
rank: 1000
alias: acquisition_order
owner: Image2D
domain_of:
- Image2D
range: integer
minimum_value: 0

```
</details>