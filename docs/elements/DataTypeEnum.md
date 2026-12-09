# Enum: DataTypeEnum 




_Types of data_



URI: [lambda:DataTypeEnum](http://w3id.org/lambda/DataTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| micrograph | None | Electron micrograph |
| diffraction | None | Diffraction pattern |
| scattering | None | Scattering data |
| particles | None | Particle stack |
| volume | None | 3D volume |
| model | None | Atomic model |
| metadata | None | Metadata file |
| raw_data | None | Raw experimental data |
| processed_data | None | Processed data |
| movie | None | Raw cryo-EM movie |
| motion_corrected | None | Motion-corrected micrograph |
| ctf_estimation | None | CTF estimation results |
| particle_coordinates | None | Particle picking coordinates |
| class_averages | None | 2D or 3D class averages |
| fsc_curve | None | Fourier Shell Correlation data |
| map_half | None | Half-map for gold-standard refinement |
| validation_report | None | Validation report |
| predicted_model | None | Atomic model predicted from sequence and not fitted to experimental data |
| particle_assignments | None | Per-particle poses, state or class assignments, and confidence scores |
| gain_reference | None | Detector gain reference image, used to normalise per-pixel sensitivity of raw... |
| defect_map | None | Detector defect map listing bad pixels, columns or rows to exclude or interpo... |
| atlas | None | Low-magnification grid or grid-square map (often a montage) used to navigate ... |
| screening_image | None | Medium- or high-magnification image taken to choose targets or assess ice and... |
| topology | None | MD system topology (atom types, bonds, charges, force field parameters) |
| trajectory | None | MD trajectory (time series of atomic coordinates) |
| restart | None | MD restart/checkpoint file for resuming simulations |
| force_field_params | None | Force field parameter or modification file |
| solvated_structure | None | Solvated system structure (protein + solvent + ions) |
| parameterized_ligand | None | Small molecule with assigned force field parameters |
| md_rmsd | None | Root mean square deviation time series |
| md_rmsf | None | Root mean square fluctuation per atom or residue |
| md_clustering | None | Trajectory pose clustering results |
| md_hbond | None | Hydrogen bond analysis results |
| md_interaction_fingerprint | None | Protein-ligand interaction fingerprint (e |
| md_event_detection | None | Change-point or event detection results from trajectory analysis |
| md_dihedral_entropy | None | Configurational (dihedral) entropy analysis |
| md_energy | None | Energy terms from MD simulation output |
| tilt_series | None | Stack of images of one specimen area collected over a range of tilt angles |
| tomogram | None | 3D volume reconstructed from a tilt series |
| tilt_series_alignment | None | Per-tilt shifts, rotations and refined angles that align a tilt series, as in... |
| segmentation | None | Voxel labels marking structures in a tomogram or map, as a mask or instance s... |
| mesh | None | Surface mesh of a segmented structure |




## Slots

| Name | Description |
| ---  | --- |
| [data_type](data_type.md) | Type of data in the file |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: DataTypeEnum
description: Types of data
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  micrograph:
    text: micrograph
    description: Electron micrograph
  diffraction:
    text: diffraction
    description: Diffraction pattern
  scattering:
    text: scattering
    description: Scattering data
  particles:
    text: particles
    description: Particle stack
  volume:
    text: volume
    description: 3D volume
  model:
    text: model
    description: Atomic model
  metadata:
    text: metadata
    description: Metadata file
  raw_data:
    text: raw_data
    description: Raw experimental data
  processed_data:
    text: processed_data
    description: Processed data
  movie:
    text: movie
    description: Raw cryo-EM movie
  motion_corrected:
    text: motion_corrected
    description: Motion-corrected micrograph
  ctf_estimation:
    text: ctf_estimation
    description: CTF estimation results
  particle_coordinates:
    text: particle_coordinates
    description: Particle picking coordinates
  class_averages:
    text: class_averages
    description: 2D or 3D class averages
  fsc_curve:
    text: fsc_curve
    description: Fourier Shell Correlation data
  map_half:
    text: map_half
    description: Half-map for gold-standard refinement
  validation_report:
    text: validation_report
    description: Validation report
  predicted_model:
    text: predicted_model
    description: Atomic model predicted from sequence and not fitted to experimental
      data
  particle_assignments:
    text: particle_assignments
    description: Per-particle poses, state or class assignments, and confidence scores
  gain_reference:
    text: gain_reference
    description: Detector gain reference image, used to normalise per-pixel sensitivity
      of raw movie frames
  defect_map:
    text: defect_map
    description: Detector defect map listing bad pixels, columns or rows to exclude
      or interpolate over
  atlas:
    text: atlas
    description: Low-magnification grid or grid-square map (often a montage) used
      to navigate and choose targets, not for reconstruction
  screening_image:
    text: screening_image
    description: Medium- or high-magnification image taken to choose targets or assess
      ice and particle quality, not for reconstruction
  topology:
    text: topology
    description: MD system topology (atom types, bonds, charges, force field parameters)
  trajectory:
    text: trajectory
    description: MD trajectory (time series of atomic coordinates)
  restart:
    text: restart
    description: MD restart/checkpoint file for resuming simulations
  force_field_params:
    text: force_field_params
    description: Force field parameter or modification file
  solvated_structure:
    text: solvated_structure
    description: Solvated system structure (protein + solvent + ions)
  parameterized_ligand:
    text: parameterized_ligand
    description: Small molecule with assigned force field parameters
  md_rmsd:
    text: md_rmsd
    description: Root mean square deviation time series
  md_rmsf:
    text: md_rmsf
    description: Root mean square fluctuation per atom or residue
  md_clustering:
    text: md_clustering
    description: Trajectory pose clustering results
  md_hbond:
    text: md_hbond
    description: Hydrogen bond analysis results
  md_interaction_fingerprint:
    text: md_interaction_fingerprint
    description: Protein-ligand interaction fingerprint (e.g. ProLIF)
  md_event_detection:
    text: md_event_detection
    description: Change-point or event detection results from trajectory analysis
  md_dihedral_entropy:
    text: md_dihedral_entropy
    description: Configurational (dihedral) entropy analysis
  md_energy:
    text: md_energy
    description: Energy terms from MD simulation output
  tilt_series:
    text: tilt_series
    description: Stack of images of one specimen area collected over a range of tilt
      angles
  tomogram:
    text: tomogram
    description: 3D volume reconstructed from a tilt series
  tilt_series_alignment:
    text: tilt_series_alignment
    description: Per-tilt shifts, rotations and refined angles that align a tilt series,
      as in IMOD .xf/.tlt or AreTomo .aln files
  segmentation:
    text: segmentation
    description: Voxel labels marking structures in a tomogram or map, as a mask or
      instance segmentation
  mesh:
    text: mesh
    description: Surface mesh of a segmented structure

```
</details>