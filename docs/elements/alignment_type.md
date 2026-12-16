

# Slot: alignment_type 


_Whether only a rigid alignment of each image is available (global_alignment) or a non-rigid one too (local_alignment)_





URI: [lambda:alignment_type](http://w3id.org/lambda/alignment_type)
Alias: alignment_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [AlignmentTypeEnum](AlignmentTypeEnum.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:alignment_type |
| native | lambda:alignment_type |
| exact | cdp:Alignment.alignment_type |




## LinkML Source

<details>
```yaml
name: alignment_type
description: Whether only a rigid alignment of each image is available (global_alignment)
  or a non-rigid one too (local_alignment)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.alignment_type
rank: 1000
alias: alignment_type
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: AlignmentTypeEnum

```
</details>