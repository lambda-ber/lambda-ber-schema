

# Slot: solvent_content_percent 


_Solvent content of the crystal, as a percentage of its volume_





URI: [lambda:solvent_content_percent](http://w3id.org/lambda/solvent_content_percent)
Alias: solvent_content_percent

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [XRayPreparation](XRayPreparation.md) | X-ray crystallography specific preparation |  no  |






## Properties

* Range: [Float](Float.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:solvent_content_percent |
| native | lambda:solvent_content_percent |
| exact | mmCIF:_exptl_crystal.density_percent_sol |




## LinkML Source

<details>
```yaml
name: solvent_content_percent
description: Solvent content of the crystal, as a percentage of its volume
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_exptl_crystal.density_percent_sol
rank: 1000
alias: solvent_content_percent
owner: XRayPreparation
domain_of:
- XRayPreparation
range: float

```
</details>