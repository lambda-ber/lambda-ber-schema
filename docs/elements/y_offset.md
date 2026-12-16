

# Slot: y_offset 


_In-plane shift along y of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:y_offset](http://w3id.org/lambda/y_offset)
Alias: y_offset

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
| self | lambda:y_offset |
| native | lambda:y_offset |
| exact | cdp:PerSectionAlignmentParameters.y_offset |




## LinkML Source

<details>
```yaml
name: y_offset
description: In-plane shift along y of this image, typically specified in Angstroms.
  Data providers may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters.y_offset
rank: 1000
alias: y_offset
owner: TiltSeriesAlignmentParameters
domain_of:
- TiltSeriesAlignmentParameters
range: QuantityValue
inlined: true

```
</details>