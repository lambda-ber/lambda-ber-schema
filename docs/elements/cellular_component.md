

# Slot: cellular_component 


_The part of the cell this sample consists of or was prepared to target, as a GO cellular component term. Examples: GO:0005739 (mitochondrion) for a preparation of purified mitochondria, or GO:0005634 (nucleus) for cells milled so the lamellae pass through the nucleus._





URI: [lambda:cellular_component](http://w3id.org/lambda/cellular_component)
Alias: cellular_component

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [OntologyTerm](OntologyTerm.md)




## Comments

* A property of the whole sample, set when it is prepared. It does not identify anything picked, segmented or otherwise located in an image: a picked ribosome or a segmented membrane is a finding about one image, not a description of the sample, and belongs in a SpatialAnnotation.
* Leave it unset for a purified protein or complex, and for whole cells or tissue imaged without targeting a particular compartment; sample_type: cell or tissue already says what the sample is.
* Corresponds to cell_component on a Biohub CryoET Data Portal dataset.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:cellular_component |
| native | lambda:cellular_component |
| exact | cdp:Dataset.cell_component_id |




## LinkML Source

<details>
```yaml
name: cellular_component
description: 'The part of the cell this sample consists of or was prepared to target,
  as a GO cellular component term. Examples: GO:0005739 (mitochondrion) for a preparation
  of purified mitochondria, or GO:0005634 (nucleus) for cells milled so the lamellae
  pass through the nucleus.'
comments:
- 'A property of the whole sample, set when it is prepared. It does not identify anything
  picked, segmented or otherwise located in an image: a picked ribosome or a segmented
  membrane is a finding about one image, not a description of the sample, and belongs
  in a SpatialAnnotation.'
- 'Leave it unset for a purified protein or complex, and for whole cells or tissue
  imaged without targeting a particular compartment; sample_type: cell or tissue already
  says what the sample is.'
- Corresponds to cell_component on a Biohub CryoET Data Portal dataset.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Dataset.cell_component_id
rank: 1000
alias: cellular_component
owner: Sample
domain_of:
- Sample
range: OntologyTerm

```
</details>