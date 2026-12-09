

# Slot: molecular_formula 


_Molecular formula (e.g., C10H16N5O13P3 for ATP)_





URI: [lambda:molecular_formula](http://w3id.org/lambda/molecular_formula)
Alias: molecular_formula

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:molecular_formula |
| native | lambda:molecular_formula |
| exact | mmCIF:_chem_comp.formula |




## LinkML Source

<details>
```yaml
name: molecular_formula
description: Molecular formula (e.g., C10H16N5O13P3 for ATP)
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_chem_comp.formula
rank: 1000
alias: molecular_formula
owner: SmallMolecule
domain_of:
- SmallMolecule
range: string

```
</details>