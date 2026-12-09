

# Slot: small_molecule_name 


_Name as ChEBI, the depositor or the supplier gives it (e.g., 'ATP', 'heme b', 'n-dodecyl beta-D-maltoside'). Recommended, not required, so that a record seeded from an identifier alone can be enriched later._





URI: [lambda:small_molecule_name](http://w3id.org/lambda/small_molecule_name)
Alias: small_molecule_name

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [String](String.md)

* Recommended: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:small_molecule_name |
| native | lambda:small_molecule_name |
| exact | mmCIF:_chem_comp.name |




## LinkML Source

<details>
```yaml
name: small_molecule_name
description: Name as ChEBI, the depositor or the supplier gives it (e.g., 'ATP', 'heme
  b', 'n-dodecyl beta-D-maltoside'). Recommended, not required, so that a record seeded
  from an identifier alone can be enriched later.
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_chem_comp.name
rank: 1000
alias: small_molecule_name
owner: SmallMolecule
domain_of:
- SmallMolecule
range: string
recommended: true

```
</details>