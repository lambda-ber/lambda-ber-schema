

# Slot: strain_or_cell_line 


_Strain or cell line the sample itself was taken from, for a cellular or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term). Use a Cellosaurus CURIE for a cell line where one exists._





URI: [lambda:strain_or_cell_line](http://w3id.org/lambda/strain_or_cell_line)
Alias: strain_or_cell_line

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [OntologyTerm](OntologyTerm.md)




## Comments

* This is the imaged material. The host used to express a recombinant protein is SamplePreparation.host_strain_or_cell_line.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:strain_or_cell_line |
| native | lambda:strain_or_cell_line |
| close | cdp:Dataset.cell_strain_id |




## LinkML Source

<details>
```yaml
name: strain_or_cell_line
description: Strain or cell line the sample itself was taken from, for a cellular
  or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term). Use
  a Cellosaurus CURIE for a cell line where one exists.
comments:
- This is the imaged material. The host used to express a recombinant protein is SamplePreparation.host_strain_or_cell_line.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Dataset.cell_strain_id
rank: 1000
alias: strain_or_cell_line
owner: Sample
domain_of:
- Sample
range: OntologyTerm

```
</details>