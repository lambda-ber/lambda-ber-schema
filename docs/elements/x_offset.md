

# Slot: x_offset 


_In-plane shift along x of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:x_offset](http://w3id.org/lambda/x_offset)
Alias: x_offset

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
| self | lambda:x_offset |
| native | lambda:x_offset |
| exact | cdp:PerSectionAlignmentParameters.x_offset |




## LinkML Source

<details>
```yaml
name: x_offset
description: In-plane shift along x of this image, typically specified in Angstroms.
  Data providers may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters.x_offset
rank: 1000
alias: x_offset
owner: TiltSeriesAlignmentParameters
domain_of:
- TiltSeriesAlignmentParameters
range: QuantityValue
inlined: true

```
</details>