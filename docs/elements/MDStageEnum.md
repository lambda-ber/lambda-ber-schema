# Enum: MDStageEnum 




_Stage within a multi-step MD simulation pipeline_



URI: [lambda:MDStageEnum](http://w3id.org/lambda/MDStageEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| parameterization | None | Ligand parameterization and charge assignment (e |
| topology_building | None | System topology construction and solvation (e |
| hydrogen_mass_repartitioning | None | Hydrogen mass repartitioning for larger timesteps (parmed HMR) |
| minimization_restrained | None | Energy minimization with positional restraints on solute |
| minimization_unrestrained | None | Energy minimization without restraints |
| heating | None | Gradual heating from low temperature to target temperature (NVT) |
| equilibration_restrained | None | NPT equilibration with positional restraints |
| equilibration_unrestrained | None | NPT equilibration without restraints |
| production | None | Production MD data collection |




## Slots

| Name | Description |
| ---  | --- |
| [simulation_stage](simulation_stage.md) | Stage of the MD workflow this run represents |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: MDStageEnum
description: Stage within a multi-step MD simulation pipeline
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  parameterization:
    text: parameterization
    description: Ligand parameterization and charge assignment (e.g., antechamber,
      parmchk2)
  topology_building:
    text: topology_building
    description: System topology construction and solvation (e.g., tleap, pdb2gmx)
  hydrogen_mass_repartitioning:
    text: hydrogen_mass_repartitioning
    description: Hydrogen mass repartitioning for larger timesteps (parmed HMR)
  minimization_restrained:
    text: minimization_restrained
    description: Energy minimization with positional restraints on solute
  minimization_unrestrained:
    text: minimization_unrestrained
    description: Energy minimization without restraints
  heating:
    text: heating
    description: Gradual heating from low temperature to target temperature (NVT)
  equilibration_restrained:
    text: equilibration_restrained
    description: NPT equilibration with positional restraints
  equilibration_unrestrained:
    text: equilibration_unrestrained
    description: NPT equilibration without restraints
  production:
    text: production
    description: Production MD data collection

```
</details>