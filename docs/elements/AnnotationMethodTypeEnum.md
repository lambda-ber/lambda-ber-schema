# Enum: AnnotationMethodTypeEnum 




_How far a spatial annotation was made by hand or by software_



URI: [lambda:AnnotationMethodTypeEnum](http://w3id.org/lambda/AnnotationMethodTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| manual | None | Made by hand |
| automated | None | Made by software, with no manual step |
| hybrid | None | Made by software and by hand together, such as a network's prediction that a ... |
| simulated | None | Known from a simulation rather than found in an image |




## Slots

| Name | Description |
| ---  | --- |
| [method_type](method_type.md) | How far the annotation was made by hand or by software |





## Comments

* Values are the Biohub CryoET Data Portal's, with its definitions paraphrased.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: AnnotationMethodTypeEnum
description: How far a spatial annotation was made by hand or by software
comments:
- Values are the Biohub CryoET Data Portal's, with its definitions paraphrased.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  manual:
    text: manual
    description: Made by hand
    exact_mappings:
    - cdp:annotation_method_type_enum.manual
  automated:
    text: automated
    description: Made by software, with no manual step
    exact_mappings:
    - cdp:annotation_method_type_enum.automated
  hybrid:
    text: hybrid
    description: Made by software and by hand together, such as a network's prediction
      that a person corrected
    exact_mappings:
    - cdp:annotation_method_type_enum.hybrid
  simulated:
    text: simulated
    description: Known from a simulation rather than found in an image
    exact_mappings:
    - cdp:annotation_method_type_enum.simulated

```
</details>