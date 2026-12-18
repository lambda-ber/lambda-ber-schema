

# Slot: condition 


_State of health of the organism or cells the sample was taken from: a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease), or PATO:0000461 where the source says it was normal._





URI: [lambda:condition](http://w3id.org/lambda/condition)
Alias: condition

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [OntologyTerm](OntologyTerm.md)




## Comments

* A value here does not by itself mean a disease. Leave it unset when the source says nothing: unset means not stated, and PATO:0000461 means stated to be normal.
* For a cell line taken from a tumour, this is the tumour's disease. Treatments, buffers and temperatures are not conditions in this sense: they belong in the sample preparation, buffer_composition and storage_conditions.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:condition |
| native | lambda:condition |
| exact | cdp:Dataset.disease_ontology_id |




## LinkML Source

<details>
```yaml
name: condition
description: 'State of health of the organism or cells the sample was taken from:
  a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease),
  or PATO:0000461 where the source says it was normal.'
comments:
- 'A value here does not by itself mean a disease. Leave it unset when the source
  says nothing: unset means not stated, and PATO:0000461 means stated to be normal.'
- 'For a cell line taken from a tumour, this is the tumour''s disease. Treatments,
  buffers and temperatures are not conditions in this sense: they belong in the sample
  preparation, buffer_composition and storage_conditions.'
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Dataset.disease_ontology_id
rank: 1000
alias: condition
owner: Sample
domain_of:
- Sample
range: OntologyTerm

```
</details>