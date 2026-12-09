

# Slot: matthews_coefficient 


_Matthews coefficient V_M of the crystal, in cubic angstroms per dalton_





URI: [lambda:matthews_coefficient](http://w3id.org/lambda/matthews_coefficient)
Alias: matthews_coefficient

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [XRayPreparation](XRayPreparation.md) | X-ray crystallography specific preparation |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:matthews_coefficient |
| native | lambda:matthews_coefficient |
| exact | mmCIF:_exptl_crystal.density_Matthews |




## LinkML Source

<details>
```yaml
name: matthews_coefficient
description: Matthews coefficient V_M of the crystal, in cubic angstroms per dalton
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_exptl_crystal.density_Matthews
rank: 1000
alias: matthews_coefficient
owner: XRayPreparation
domain_of:
- XRayPreparation
range: QuantityValue
inlined: true

```
</details>