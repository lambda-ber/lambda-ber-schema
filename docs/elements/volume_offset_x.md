

# Slot: volume_offset_x 


_Shift along x of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_offset_x](http://w3id.org/lambda/volume_offset_x)
Alias: volume_offset_x

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* Corresponds to volume_x_offset (and _y, _z) on a portal Alignment, which describes it as relative to the canonical tomogram.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:volume_offset_x |
| native | lambda:volume_offset_x |
| exact | cdp:Alignment.volume_x_offset |




## LinkML Source

<details>
```yaml
name: volume_offset_x
description: Shift along x of the reconstruction volume, typically specified in Angstroms.
  Data providers may specify alternative units by including the unit in the QuantityValue.
comments:
- Corresponds to volume_x_offset (and _y, _z) on a portal Alignment, which describes
  it as relative to the canonical tomogram.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.volume_x_offset
rank: 1000
alias: volume_offset_x
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>