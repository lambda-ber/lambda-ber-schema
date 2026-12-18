

# Slot: volume_offset_z 


_Shift along z of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_offset_z](http://w3id.org/lambda/volume_offset_z)
Alias: volume_offset_z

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
| self | lambda:volume_offset_z |
| native | lambda:volume_offset_z |
| exact | cdp:Alignment.volume_z_offset |




## LinkML Source

<details>
```yaml
name: volume_offset_z
description: Shift along z of the reconstruction volume, typically specified in Angstroms.
  Data providers may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.volume_z_offset
rank: 1000
alias: volume_offset_z
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>