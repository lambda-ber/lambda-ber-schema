

# Slot: offset_z 


_Offset along z of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:offset_z](http://w3id.org/lambda/offset_z)
Alias: offset_z

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:offset_z |
| native | lambda:offset_z |
| exact | cdp:Tomogram.offset_z |




## LinkML Source

<details>
```yaml
name: offset_z
description: Offset along z of this tomogram relative to the canonical tomogram of
  its tilt series (the portal run), typically specified in voxels. Data providers
  may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.offset_z
rank: 1000
alias: offset_z
owner: Tomogram
domain_of:
- Tomogram
range: QuantityValue
inlined: true

```
</details>