

# Slot: crystallization_ph 


_pH of the crystallization condition_





URI: [lambda:crystallization_ph](http://w3id.org/lambda/crystallization_ph)
Alias: crystallization_ph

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
| self | lambda:crystallization_ph |
| native | lambda:crystallization_ph |
| exact | mmCIF:_exptl_crystal_grow.pH |




## LinkML Source

<details>
```yaml
name: crystallization_ph
description: pH of the crystallization condition
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_exptl_crystal_grow.pH
rank: 1000
alias: crystallization_ph
owner: XRayPreparation
domain_of:
- XRayPreparation
range: float

```
</details>