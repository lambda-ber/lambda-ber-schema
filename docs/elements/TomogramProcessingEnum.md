# Enum: TomogramProcessingEnum 




_Processing applied to a tomogram after reconstruction_



URI: [lambda:TomogramProcessingEnum](http://w3id.org/lambda/TomogramProcessingEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| raw | None | Not processed after reconstruction |
| denoised | None | Denoised |
| filtered | None | Filtered |
| filtered_even | None | Filtered, and created from the even frames only |
| filtered_odd | None | Filtered, and created from the odd frames only |




## Slots

| Name | Description |
| ---  | --- |
| [processing](processing.md) | Processing applied after reconstruction |





## Comments

* Values are the Biohub CryoET Data Portal's, with its definitions paraphrased.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: TomogramProcessingEnum
description: Processing applied to a tomogram after reconstruction
comments:
- Values are the Biohub CryoET Data Portal's, with its definitions paraphrased.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  raw:
    text: raw
    description: Not processed after reconstruction
    exact_mappings:
    - cdp:tomogram_processing_enum.raw
  denoised:
    text: denoised
    description: Denoised
    exact_mappings:
    - cdp:tomogram_processing_enum.denoised
  filtered:
    text: filtered
    description: Filtered
    exact_mappings:
    - cdp:tomogram_processing_enum.filtered
  filtered_even:
    text: filtered_even
    description: Filtered, and created from the even frames only
    exact_mappings:
    - cdp:tomogram_processing_enum.filtered_even
  filtered_odd:
    text: filtered_odd
    description: Filtered, and created from the odd frames only
    exact_mappings:
    - cdp:tomogram_processing_enum.filtered_odd

```
</details>