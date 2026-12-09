

# Slot: nucleic_acid_id 



URI: [lambda:nucleic_acid_id](http://w3id.org/lambda/nucleic_acid_id)
Alias: nucleic_acid_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |  no  |
| [SampleNucleicAcidAssociation](SampleNucleicAcidAssociation.md) | M:N link between Sample and NucleicAcid |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:nucleic_acid_id |
| native | lambda:nucleic_acid_id |




## LinkML Source

<details>
```yaml
name: nucleic_acid_id
alias: nucleic_acid_id
domain_of:
- SampleComponent
- SampleNucleicAcidAssociation
range: string

```
</details>