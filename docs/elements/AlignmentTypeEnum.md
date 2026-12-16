# Enum: AlignmentTypeEnum 




_Whether a tilt-series alignment is global or local_



URI: [lambda:AlignmentTypeEnum](http://w3id.org/lambda/AlignmentTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| global_alignment | None | Only a rigid alignment of each image is available |
| local_alignment | None | A non-rigid alignment of each image is available |




## Slots

| Name | Description |
| ---  | --- |
| [alignment_type](alignment_type.md) | Whether only a rigid alignment of each image is available (global_alignment) ... |





## Comments

* The values are not plain global and local because `global` is a Python keyword, which the Pydantic generator would emit as an enum member name. They correspond to the portal's GLOBAL and LOCAL.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: AlignmentTypeEnum
description: Whether a tilt-series alignment is global or local
comments:
- The values are not plain global and local because `global` is a Python keyword,
  which the Pydantic generator would emit as an enum member name. They correspond
  to the portal's GLOBAL and LOCAL.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  global_alignment:
    text: global_alignment
    description: Only a rigid alignment of each image is available
    exact_mappings:
    - cdp:alignment_type_enum.GLOBAL
  local_alignment:
    text: local_alignment
    description: A non-rigid alignment of each image is available
    exact_mappings:
    - cdp:alignment_type_enum.LOCAL

```
</details>