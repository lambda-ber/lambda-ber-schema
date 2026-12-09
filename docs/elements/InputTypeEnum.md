# Enum: InputTypeEnum 




_Type of input for a workflow_



URI: [lambda:InputTypeEnum](http://w3id.org/lambda/InputTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| raw_data | None | Raw experimental data |
| reference | None | Reference data (e |
| parameters | None | Processing parameters file |
| mask | None | Mask or selection file |
| particles | None | Particle images, with or without poses, that the workflow fits or reconstruct... |
| structure_prior | None | A predicted or previously determined structure the workflow starts from and l... |
| particle_assignments | None | Per-particle poses, state or class assignments, or confidence scores produced... |
| tilt_series | None | Tilt series to be aligned or reconstructed into a tomogram |
| tilt_series_alignment | None | Per-tilt shifts, rotations and refined angles from an earlier alignment, appl... |
| tomogram | None | Tomogram to be denoised, segmented, searched or averaged from |




## Slots

| Name | Description |
| ---  | --- |
| [input_type](input_type.md) | Type of input for the workflow |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: InputTypeEnum
description: Type of input for a workflow
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  raw_data:
    text: raw_data
    description: Raw experimental data
  reference:
    text: reference
    description: Reference data (e.g., PDB model, database)
  parameters:
    text: parameters
    description: Processing parameters file
  mask:
    text: mask
    description: Mask or selection file
  particles:
    text: particles
    description: Particle images, with or without poses, that the workflow fits or
      reconstructs from
  structure_prior:
    text: structure_prior
    description: A predicted or previously determined structure the workflow starts
      from and lets the data move, as opposed to a fixed reference it is compared
      or aligned against
  particle_assignments:
    text: particle_assignments
    description: Per-particle poses, state or class assignments, or confidence scores
      produced by an earlier run, used to select or split particles
  tilt_series:
    text: tilt_series
    description: Tilt series to be aligned or reconstructed into a tomogram
  tilt_series_alignment:
    text: tilt_series_alignment
    description: Per-tilt shifts, rotations and refined angles from an earlier alignment,
      applied during reconstruction
  tomogram:
    text: tomogram
    description: Tomogram to be denoised, segmented, searched or averaged from

```
</details>