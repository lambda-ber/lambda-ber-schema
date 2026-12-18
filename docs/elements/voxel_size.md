

# Slot: voxel_size 


_Voxel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:voxel_size](http://w3id.org/lambda/voxel_size)
Alias: voxel_size

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |
| [Image3D](Image3D.md) | A 3D volume or tomogram |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:voxel_size |
| native | lambda:voxel_size |
| close | cdp:Tomogram.voxel_spacing |




## LinkML Source

<details>
```yaml
name: voxel_size
description: Voxel size, typically specified in Angstroms. Data providers may specify
  alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Tomogram.voxel_spacing
rank: 1000
alias: voxel_size
owner: Image3D
domain_of:
- Image3D
range: QuantityValue
inlined: true

```
</details>