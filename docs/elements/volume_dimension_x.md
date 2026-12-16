

# Slot: volume_dimension_x 


_Size along x of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_dimension_x](http://w3id.org/lambda/volume_dimension_x)
Alias: volume_dimension_x

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* Corresponds to volume_x_dimension (and _y, _z) on a portal Alignment. The portal's class text says voxels, but its fields and data are in Angstroms: TS_026's 12940.8 is its tomogram's 960 voxels times 13.48 Angstroms.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:volume_dimension_x |
| native | lambda:volume_dimension_x |
| exact | cdp:Alignment.volume_x_dimension |




## LinkML Source

<details>
```yaml
name: volume_dimension_x
description: Size along x of the volume this alignment reconstructs into, typically
  specified in Angstroms. Data providers may specify alternative units by including
  the unit in the QuantityValue.
comments:
- 'Corresponds to volume_x_dimension (and _y, _z) on a portal Alignment. The portal''s
  class text says voxels, but its fields and data are in Angstroms: TS_026''s 12940.8
  is its tomogram''s 960 voxels times 13.48 Angstroms.'
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.volume_x_dimension
rank: 1000
alias: volume_dimension_x
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>