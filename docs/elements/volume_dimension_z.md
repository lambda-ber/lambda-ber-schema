

# Slot: volume_dimension_z 


_Size along z of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:volume_dimension_z](http://w3id.org/lambda/volume_dimension_z)
Alias: volume_dimension_z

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
| self | lambda:volume_dimension_z |
| native | lambda:volume_dimension_z |
| exact | cdp:Alignment.volume_z_dimension |




## LinkML Source

<details>
```yaml
name: volume_dimension_z
description: Size along z of the volume this alignment reconstructs into, typically
  specified in Angstroms. Data providers may specify alternative units by including
  the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.volume_z_dimension
rank: 1000
alias: volume_dimension_z
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>