

# Slot: cross_references 



URI: [lambda:cross_references](http://w3id.org/lambda/cross_references)
Alias: cross_references

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [NucleicAcid](NucleicAcid.md) | A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its... |  no  |
| [AggregatedProteinView](AggregatedProteinView.md) | Aggregated view of all structural and functional data for a protein |  no  |
| [Protein](Protein.md) | A protein as a biological entity: its sequence, source organism, gene, and th... |  no  |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:cross_references |
| native | lambda:cross_references |




## LinkML Source

<details>
```yaml
name: cross_references
alias: cross_references
domain_of:
- Protein
- NucleicAcid
- SmallMolecule
- AggregatedProteinView
range: string

```
</details>