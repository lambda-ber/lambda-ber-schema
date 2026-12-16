

# Slot: x_rotation_offset 


_Additional rotation of the reconstruction volume about its x-axis, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:x_rotation_offset](http://w3id.org/lambda/x_rotation_offset)
Alias: x_rotation_offset

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:x_rotation_offset |
| native | lambda:x_rotation_offset |
| exact | cdp:Alignment.x_rotation_offset |




## LinkML Source

<details>
```yaml
name: x_rotation_offset
description: Additional rotation of the reconstruction volume about its x-axis, typically
  specified in degrees. Data providers may specify alternative units by including
  the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.x_rotation_offset
rank: 1000
alias: x_rotation_offset
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>