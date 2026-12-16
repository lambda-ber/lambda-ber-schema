# Enum: OutputTypeEnum 




_Types of outputs from computational workflows_



URI: [lambda:OutputTypeEnum](http://w3id.org/lambda/OutputTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| map | None | Density map or reconstructed volume |
| model | None | Atomic model or coordinates |
| particles | None | Particle stack or extracted particles |
| micrographs | None | Motion-corrected micrographs |
| ctf_estimates | None | CTF estimation results |
| metadata | None | Metadata or parameter files |
| statistics | None | Processing statistics or quality metrics |
| processed_data | None | Processed or derived data files |
| log | None | Processing log files |
| particle_coordinates | None | Positions of particles or other objects picked in a micrograph or tomogram |
| particle_assignments | None | Per-particle poses, state or class assignments, and confidence scores |
| tilt_series_alignment | None | Per-tilt shifts, rotations and refined angles that align a tilt series |
| tomogram | None | Tomogram reconstructed from a tilt series, or a processed version of one (den... |
| segmentation | None | Voxel labels marking structures in a tomogram or map, as a mask or instance s... |
| mesh | None | Surface mesh of a segmented structure |




## Slots

| Name | Description |
| ---  | --- |
| [output_type](output_type.md) | Type of output from the workflow |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: OutputTypeEnum
description: Types of outputs from computational workflows
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  map:
    text: map
    description: Density map or reconstructed volume
  model:
    text: model
    description: Atomic model or coordinates
  particles:
    text: particles
    description: Particle stack or extracted particles
  micrographs:
    text: micrographs
    description: Motion-corrected micrographs
  ctf_estimates:
    text: ctf_estimates
    description: CTF estimation results
  metadata:
    text: metadata
    description: Metadata or parameter files
  statistics:
    text: statistics
    description: Processing statistics or quality metrics
  processed_data:
    text: processed_data
    description: Processed or derived data files
  log:
    text: log
    description: Processing log files
  particle_coordinates:
    text: particle_coordinates
    description: Positions of particles or other objects picked in a micrograph or
      tomogram
  particle_assignments:
    text: particle_assignments
    description: Per-particle poses, state or class assignments, and confidence scores
  tilt_series_alignment:
    text: tilt_series_alignment
    description: Per-tilt shifts, rotations and refined angles that align a tilt series
  tomogram:
    text: tomogram
    description: Tomogram reconstructed from a tilt series, or a processed version
      of one (denoised, filtered, or an even or odd half)
  segmentation:
    text: segmentation
    description: Voxel labels marking structures in a tomogram or map, as a mask or
      instance segmentation
    comments:
    - Use mesh for a surface representation of a segmented structure
  mesh:
    text: mesh
    description: Surface mesh of a segmented structure

```
</details>