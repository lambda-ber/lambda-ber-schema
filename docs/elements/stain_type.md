

# Slot: stain_type 


_Kind of staining: NEGATIVE or POSITIVE_





URI: [lambda:stain_type](http://w3id.org/lambda/stain_type)
Alias: stain_type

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
| self | lambda:stain_type |
| native | lambda:stain_type |
| exact | mmCIF:_em_staining.type |




## LinkML Source

<details>
```yaml
name: stain_type
description: 'Kind of staining: NEGATIVE or POSITIVE'
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_em_staining.type
rank: 1000
alias: stain_type
owner: CryoEMPreparation
domain_of:
- CryoEMPreparation
range: string

```
</details>