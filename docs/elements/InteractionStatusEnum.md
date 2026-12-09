# Enum: InteractionStatusEnum 




_Standing of an interaction claim: the sample's design, prior knowledge, or this dataset's result_



URI: [lambda:InteractionStatusEnum](http://w3id.org/lambda/InteractionStatusEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| designed | None | The pairing the sample was made to test or to capture |
| expected | None | Known or predicted from prior work, and assumed to hold in this sample |
| observed | None | Seen in this dataset's data: density for the ligand, a shift in the scatterin... |
| not_observed | None | Designed or expected, and not seen in this dataset's data |




## Slots

| Name | Description |
| ---  | --- |
| [interaction_status](interaction_status.md) | Whether the interaction is the design of the sample, expected from prior work... |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: InteractionStatusEnum
description: 'Standing of an interaction claim: the sample''s design, prior knowledge,
  or this dataset''s result'
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  designed:
    text: designed
    description: The pairing the sample was made to test or to capture
  expected:
    text: expected
    description: Known or predicted from prior work, and assumed to hold in this sample
  observed:
    text: observed
    description: 'Seen in this dataset''s data: density for the ligand, a shift in
      the scattering curve, a crosslink'
  not_observed:
    text: not_observed
    description: Designed or expected, and not seen in this dataset's data

```
</details>