

# Slot: chebi_id 


_ChEBI identifier as a CURIE (CHEBI:30616). Normally identical to id._





URI: [lambda:chebi_id](http://w3id.org/lambda/chebi_id)
Alias: chebi_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [Uriorcurie](Uriorcurie.md)

* Regex pattern: `^CHEBI:[0-9]+$`




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:chebi_id |
| native | lambda:chebi_id |




## LinkML Source

<details>
```yaml
name: chebi_id
description: ChEBI identifier as a CURIE (CHEBI:30616). Normally identical to id.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: chebi_id
owner: SmallMolecule
domain_of:
- SmallMolecule
range: uriorcurie
pattern: ^CHEBI:[0-9]+$

```
</details>