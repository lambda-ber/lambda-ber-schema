

# Slot: copy_number 



URI: [lambda:copy_number](http://w3id.org/lambda/copy_number)
Alias: copy_number

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |  no  |
| [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md) | M:N link between Sample and NucleicAcid |  no  |
| [SampleProteinAssociation](SampleProteinAssociation.md) | M:N link between Sample and Protein |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:copy_number |
| native | lambda:copy_number |




## LinkML Source

<details>
```yaml
name: copy_number
alias: copy_number
domain_of:
- SampleComponent
- SampleProteinAssociation
- SampleNucleicAcidAssociation
range: string

```
</details>