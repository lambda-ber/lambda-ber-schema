

# Slot: tilt_index 



URI: [lambda:tilt_index](http://w3id.org/lambda/tilt_index)
Alias: tilt_index

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Movie](Movie.md) | Raw cryo-EM movie with frame-by-frame metadata for motion correction |  no  |
| [FluorescenceImage](FluorescenceImage.md) | Fluorescence microscopy image capturing specific molecular targets through fl... |  no  |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |  no  |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |
| [Image2D](Image2D.md) | A 2D image (micrograph, diffraction pattern) |  no  |
| [XRFImage](XRFImage.md) | X-ray fluorescence (XRF) image showing elemental distribution |  no  |
| [OpticalImage](OpticalImage.md) | Visible light optical microscopy or photography image |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilt_index |
| native | lambda:tilt_index |




## LinkML Source

<details>
```yaml
name: tilt_index
alias: tilt_index
domain_of:
- TiltSeriesAlignmentParameters
- Image2D
range: string

```
</details>