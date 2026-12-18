

# Slot: accumulated_dose 


_Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:accumulated_dose](http://w3id.org/lambda/accumulated_dose)
Alias: accumulated_dose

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

* Prior dose only, excluding this image's own exposure (recorded in dose), as in the SerialEM mdoc PriorRecordDose field. It is the input to dose weighting of the tilt series.
* Some sources report a cumulative dose that includes the current exposure; subtract the image's own dose when converting from them.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:accumulated_dose |
| native | lambda:accumulated_dose |
| exact | cdp:Frame.accumulated_dose |




## LinkML Source

<details>
```yaml
name: accumulated_dose
description: Electron dose the specimen had received before this image was acquired,
  typically specified in e-/Angstrom^2. Data providers may specify alternative units
  by including the unit in the QuantityValue.
comments:
- Prior dose only, excluding this image's own exposure (recorded in dose), as in the
  SerialEM mdoc PriorRecordDose field. It is the input to dose weighting of the tilt
  series.
- Some sources report a cumulative dose that includes the current exposure; subtract
  the image's own dose when converting from them.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Frame.accumulated_dose
rank: 1000
alias: accumulated_dose
owner: Image2D
domain_of:
- Image2D
range: QuantityValue
inlined: true

```
</details>