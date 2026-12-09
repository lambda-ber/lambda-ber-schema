

# Slot: number_of_particles_selected 


_Number of particles the picking step selected_





URI: [lambda:number_of_particles_selected](http://w3id.org/lambda/number_of_particles_selected)
Alias: number_of_particles_selected

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ParticlePickingParameters](ParticlePickingParameters.md) | Parameters specific to particle picking workflows |  no  |






## Properties

* Range: [Integer](Integer.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:number_of_particles_selected |
| native | lambda:number_of_particles_selected |
| exact | mmCIF:_em_particle_selection.num_particles_selected |




## LinkML Source

<details>
```yaml
name: number_of_particles_selected
description: Number of particles the picking step selected
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_em_particle_selection.num_particles_selected
rank: 1000
alias: number_of_particles_selected
owner: ParticlePickingParameters
domain_of:
- ParticlePickingParameters
range: integer

```
</details>