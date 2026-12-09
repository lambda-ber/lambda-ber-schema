# Enum: ExperimentalMethodEnum 




_Experimental methods for structure determination_



URI: [lambda:ExperimentalMethodEnum](http://w3id.org/lambda/ExperimentalMethodEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| x_ray_diffraction | CHMO:0000156 | X-ray diffraction |
| neutron_diffraction | None | Neutron diffraction |
| electron_diffraction | None | Electron diffraction (e |
| fiber_diffraction | None | Fiber diffraction |
| single_particle_analysis | None | Single-particle cryo-EM reconstruction |
| helical_reconstruction | None | Helical reconstruction of filaments |
| subtomogram_averaging | None | Averaging of subvolumes extracted from electron tomograms |
| electron_tomography | None | Electron tomography of a unique object, without averaging |
| electron_crystallography | None | Structure from 2D or 3D crystals by electron diffraction or imaging |




## Slots

| Name | Description |
| ---  | --- |
| [experimental_method](experimental_method.md) | Specific experimental method for structure determination (particularly for di... |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: ExperimentalMethodEnum
description: Experimental methods for structure determination
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  x_ray_diffraction:
    text: x_ray_diffraction
    description: X-ray diffraction
    meaning: CHMO:0000156
  neutron_diffraction:
    text: neutron_diffraction
    description: Neutron diffraction
  electron_diffraction:
    text: electron_diffraction
    description: Electron diffraction (e.g., microED)
  fiber_diffraction:
    text: fiber_diffraction
    description: Fiber diffraction
  single_particle_analysis:
    text: single_particle_analysis
    description: Single-particle cryo-EM reconstruction
    exact_mappings:
    - mmCIF:_em_experiment.reconstruction_method
  helical_reconstruction:
    text: helical_reconstruction
    description: Helical reconstruction of filaments
  subtomogram_averaging:
    text: subtomogram_averaging
    description: Averaging of subvolumes extracted from electron tomograms
  electron_tomography:
    text: electron_tomography
    description: Electron tomography of a unique object, without averaging
  electron_crystallography:
    text: electron_crystallography
    description: Structure from 2D or 3D crystals by electron diffraction or imaging

```
</details>