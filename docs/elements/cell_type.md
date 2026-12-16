

# Slot: cell_type 


_Cell type if applicable (e.g., CL:0000057 for fibroblast)_





URI: [lambda:cell_type](http://w3id.org/lambda/cell_type)
Alias: cell_type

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
| self | lambda:cell_type |
| native | lambda:cell_type |
| close | cdp:Dataset.cell_type_id |




## LinkML Source

<details>
```yaml
name: cell_type
description: Cell type if applicable (e.g., CL:0000057 for fibroblast)
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Dataset.cell_type_id
rank: 1000
alias: cell_type
owner: Sample
domain_of:
- Sample
range: OntologyTerm

```
</details>