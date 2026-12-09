

# Slot: inchikey 


_InChIKey hash of the InChI, the 27-character form used for exact-structure lookup_





URI: [lambda:inchikey](http://w3id.org/lambda/inchikey)
Alias: inchikey

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [String](String.md)

* Regex pattern: `^[A-Z]{14}-[A-Z]{10}-[A-Z]$`




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:inchikey |
| native | lambda:inchikey |




## LinkML Source

<details>
```yaml
name: inchikey
description: InChIKey hash of the InChI, the 27-character form used for exact-structure
  lookup
from_schema: http://w3id.org/lambda/
rank: 1000
alias: inchikey
owner: SmallMolecule
domain_of:
- SmallMolecule
range: string
pattern: ^[A-Z]{14}-[A-Z]{10}-[A-Z]$

```
</details>