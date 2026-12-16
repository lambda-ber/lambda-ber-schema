# Enum: FiducialAlignmentStatusEnum 




_Whether a tomogram's alignment used fiducial markers_



URI: [lambda:FiducialAlignmentStatusEnum](http://w3id.org/lambda/FiducialAlignmentStatusEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| fiducial | None | Aligned with fiducial markers |
| non_fiducial | None | Aligned without fiducial markers |




## Slots

| Name | Description |
| ---  | --- |
| [fiducial_alignment_status](fiducial_alignment_status.md) | Whether the alignment the tomogram was reconstructed from used fiducial marke... |





## Comments

* Values are the Biohub CryoET Data Portal's FIDUCIAL and NON_FIDUCIAL, lower-cased, with its definitions paraphrased.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: FiducialAlignmentStatusEnum
description: Whether a tomogram's alignment used fiducial markers
comments:
- Values are the Biohub CryoET Data Portal's FIDUCIAL and NON_FIDUCIAL, lower-cased,
  with its definitions paraphrased.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  fiducial:
    text: fiducial
    description: Aligned with fiducial markers
    exact_mappings:
    - cdp:fiducial_alignment_status_enum.FIDUCIAL
  non_fiducial:
    text: non_fiducial
    description: Aligned without fiducial markers
    exact_mappings:
    - cdp:fiducial_alignment_status_enum.NON_FIDUCIAL

```
</details>