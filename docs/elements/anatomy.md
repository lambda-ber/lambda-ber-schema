

# Slot: anatomy 


_Anatomical part or tissue (e.g., UBERON:0008945 for leaf)_





URI: [lambda:anatomy](http://w3id.org/lambda/anatomy)
Alias: anatomy

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [OntologyTerm](OntologyTerm.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:anatomy |
| native | lambda:anatomy |
| close | cdp:Dataset.tissue_id |




## LinkML Source

<details>
```yaml
name: anatomy
description: Anatomical part or tissue (e.g., UBERON:0008945 for leaf)
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Dataset.tissue_id
rank: 1000
alias: anatomy
owner: Sample
domain_of:
- Sample
range: OntologyTerm

```
</details>