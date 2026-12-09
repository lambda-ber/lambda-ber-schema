

# Slot: inchi 


_IUPAC InChI string for the structure_





URI: [lambda:inchi](http://w3id.org/lambda/inchi)
Alias: inchi

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [String](String.md)

* Regex pattern: `^InChI=1S?/`




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:inchi |
| native | lambda:inchi |




## LinkML Source

<details>
```yaml
name: inchi
description: IUPAC InChI string for the structure
from_schema: http://w3id.org/lambda/
rank: 1000
alias: inchi
owner: SmallMolecule
domain_of:
- SmallMolecule
range: string
pattern: ^InChI=1S?/

```
</details>