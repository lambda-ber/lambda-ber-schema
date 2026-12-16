

# Slot: volume_offset_y 


_Shift along y of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_offset_y](http://w3id.org/lambda/volume_offset_y)
Alias: volume_offset_y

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
| self | lambda:volume_offset_y |
| native | lambda:volume_offset_y |
| exact | cdp:Alignment.volume_y_offset |




## LinkML Source

<details>
```yaml
name: volume_offset_y
description: Shift along y of the reconstruction volume, typically specified in Angstroms.
  Data providers may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.volume_y_offset
rank: 1000
alias: volume_offset_y
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>