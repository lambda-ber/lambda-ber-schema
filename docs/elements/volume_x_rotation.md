

# Slot: volume_x_rotation 


_Rotation about the x-axis for this image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_x_rotation](http://w3id.org/lambda/volume_x_rotation)
Alias: volume_x_rotation

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:volume_x_rotation |
| native | lambda:volume_x_rotation |
| exact | cdp:PerSectionAlignmentParameters.volume_x_rotation |




## LinkML Source

<details>
```yaml
name: volume_x_rotation
description: Rotation about the x-axis for this image, typically specified in degrees.
  Data providers may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters.volume_x_rotation
rank: 1000
alias: volume_x_rotation
owner: TiltSeriesAlignmentParameters
domain_of:
- TiltSeriesAlignmentParameters
range: QuantityValue
inlined: true

```
</details>