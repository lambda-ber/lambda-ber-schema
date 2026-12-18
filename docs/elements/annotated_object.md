

# Slot: annotated_object 


_Ontology or database term for the kind of object located, as a CURIE: GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for a protein, CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO for the specimen itself, support film, contamination and image artifacts._





URI: [lambda:annotated_object](http://w3id.org/lambda/annotated_object)
Alias: annotated_object

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [OntologyTerm](OntologyTerm.md)

* Recommended: True




## Comments

* Only the CURIE is stored; write the term's name in object_name.
* Portal identifiers are normalized to this schema's prefixes: UniProtKB:P03630 becomes uniprot:P03630, and PDB-7BLG becomes pdb:7BLG. Where the source's own spelling has to be kept, put it in additional_properties.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:annotated_object |
| native | lambda:annotated_object |
| close | cdp:Annotation.object_id |




## LinkML Source

<details>
```yaml
name: annotated_object
description: 'Ontology or database term for the kind of object located, as a CURIE:
  GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for a protein,
  CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO for the specimen
  itself, support film, contamination and image artifacts.'
comments:
- Only the CURIE is stored; write the term's name in object_name.
- 'Portal identifiers are normalized to this schema''s prefixes: UniProtKB:P03630
  becomes uniprot:P03630, and PDB-7BLG becomes pdb:7BLG. Where the source''s own spelling
  has to be kept, put it in additional_properties.'
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Annotation.object_id
rank: 1000
alias: annotated_object
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: OntologyTerm
recommended: true

```
</details>