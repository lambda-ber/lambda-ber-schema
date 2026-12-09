

# Slot: stain_material 


_Negative stain or other stain applied (uranyl acetate, ammonium molybdate)_





URI: [lambda:stain_material](http://w3id.org/lambda/stain_material)
Alias: stain_material

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CryoEMPreparation](CryoEMPreparation.md) | Cryo-EM specific sample preparation |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:stain_material |
| native | lambda:stain_material |
| exact | mmCIF:_em_staining.material |




## LinkML Source

<details>
```yaml
name: stain_material
description: Negative stain or other stain applied (uranyl acetate, ammonium molybdate)
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_em_staining.material
rank: 1000
alias: stain_material
owner: CryoEMPreparation
domain_of:
- CryoEMPreparation
range: string

```
</details>