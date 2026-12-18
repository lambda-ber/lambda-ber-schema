

# Slot: offset_y 


_Offset along y of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:offset_y](http://w3id.org/lambda/offset_y)
Alias: offset_y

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
| self | lambda:offset_y |
| native | lambda:offset_y |
| exact | cdp:Tomogram.offset_y |




## LinkML Source

<details>
```yaml
name: offset_y
description: Offset along y of this tomogram relative to the canonical tomogram of
  its tilt series (the portal run), typically specified in voxels. Data providers
  may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.offset_y
rank: 1000
alias: offset_y
owner: Tomogram
domain_of:
- Tomogram
range: QuantityValue
inlined: true

```
</details>