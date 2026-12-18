

# Slot: file_ids 


_Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo .aln_





URI: [lambda:file_ids](http://w3id.org/lambda/file_ids)
Alias: file_ids

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [DataFile](DataFile.md)

* Multivalued: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:file_ids |
| native | lambda:file_ids |




## LinkML Source

<details>
```yaml
name: file_ids
description: Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo
  .aln
from_schema: http://w3id.org/lambda/
rank: 1000
alias: file_ids
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: DataFile
multivalued: true

```
</details>