

# Slot: offset_x 


_Offset along x of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:offset_x](http://w3id.org/lambda/offset_x)
Alias: offset_x

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* The portal reports offsets as whole pixels; record them with unit voxels.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:offset_x |
| native | lambda:offset_x |
| exact | cdp:Tomogram.offset_x |




## LinkML Source

<details>
```yaml
name: offset_x
description: Offset along x of this tomogram relative to the canonical tomogram of
  its tilt series (the portal run), typically specified in voxels. Data providers
  may specify alternative units by including the unit in the QuantityValue.
comments:
- The portal reports offsets as whole pixels; record them with unit voxels.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.offset_x
rank: 1000
alias: offset_x
owner: Tomogram
domain_of:
- Tomogram
range: QuantityValue
inlined: true

```
</details>