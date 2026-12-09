

# Class: MDSimulationParameters 


_Parameters for a molecular dynamics simulation workflow. Captures force field selection, simulation conditions, integration settings, solvation setup, and the multi-stage pipeline (minimization, heating, equilibration, production)._





URI: [lambda:MDSimulationParameters](http://w3id.org/lambda/MDSimulationParameters)





```mermaid
 classDiagram
    class MDSimulationParameters
    click MDSimulationParameters href "../MDSimulationParameters/"
      AttributeGroup <|-- MDSimulationParameters
        click AttributeGroup href "../AttributeGroup/"
      
      MDSimulationParameters : barostat
        
      MDSimulationParameters : barostat_coupling
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : barostat_coupling
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : box_padding
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : box_padding
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : box_shape
        
      MDSimulationParameters : charge_method
        
      MDSimulationParameters : constraint_algorithm
        
      MDSimulationParameters : description
        
      MDSimulationParameters : duration_ns
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : duration_ns
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : ensemble
        
          
    
        
        
        MDSimulationParameters --> "0..1" MDEnsembleEnum : ensemble
        click MDEnsembleEnum href "../MDEnsembleEnum/"
    

        
      MDSimulationParameters : equil_free_duration_ns
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : equil_free_duration_ns
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : equil_restrained_duration_ns
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : equil_restrained_duration_ns
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : heat_duration_ns
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : heat_duration_ns
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : hydrogen_mass_repartitioning
        
      MDSimulationParameters : initial_temperature
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : initial_temperature
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : ion_neutralization
        
      MDSimulationParameters : ion_species
        
      MDSimulationParameters : ligand_force_field
        
      MDSimulationParameters : minimization_max_cycles
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : minimization_max_cycles
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : minimization_steepest_descent_cycles
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : minimization_steepest_descent_cycles
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : net_charge
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : net_charge
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : nonbonded_cutoff
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : nonbonded_cutoff
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : pressure
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : pressure
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : production_duration_ns
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : production_duration_ns
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : protein_force_field
        
      MDSimulationParameters : restraint_force_constant
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : restraint_force_constant
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : restraint_mask
        
      MDSimulationParameters : simulation_engine
        
      MDSimulationParameters : simulation_engine_version
        
      MDSimulationParameters : simulation_stage
        
          
    
        
        
        MDSimulationParameters --> "0..1" MDStageEnum : simulation_stage
        click MDStageEnum href "../MDStageEnum/"
    

        
      MDSimulationParameters : temperature
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : temperature
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : thermostat
        
      MDSimulationParameters : thermostat_coupling
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : thermostat_coupling
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : timestep
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : timestep
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : total_steps
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : total_steps
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : trajectory_output_interval
        
          
    
        
        
        MDSimulationParameters --> "0..1" QuantityValue : trajectory_output_interval
        click QuantityValue href "../QuantityValue/"
    

        
      MDSimulationParameters : water_model
        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **MDSimulationParameters**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [simulation_engine](simulation_engine.md) | 0..1 <br/> [String](String.md) | MD simulation engine used (e | direct |
| [simulation_engine_version](simulation_engine_version.md) | 0..1 <br/> [String](String.md) | Version of the simulation engine | direct |
| [protein_force_field](protein_force_field.md) | 0..1 <br/> [String](String.md) | Force field for protein (e | direct |
| [ligand_force_field](ligand_force_field.md) | 0..1 <br/> [String](String.md) | Force field for small-molecule ligand (e | direct |
| [water_model](water_model.md) | 0..1 <br/> [String](String.md) | Explicit solvent water model (e | direct |
| [charge_method](charge_method.md) | 0..1 <br/> [String](String.md) | Method used to assign partial charges to the ligand (e | direct |
| [box_padding](box_padding.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Minimum distance from solute to box edge, typically in Angstroms | direct |
| [box_shape](box_shape.md) | 0..1 <br/> [String](String.md) | Simulation box geometry (e | direct |
| [ion_neutralization](ion_neutralization.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether counterions were added to neutralize the system | direct |
| [ion_species](ion_species.md) | * <br/> [String](String.md) | Ion species added (e | direct |
| [net_charge](net_charge.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Target net charge of the system after ion addition | direct |
| [hydrogen_mass_repartitioning](hydrogen_mass_repartitioning.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether hydrogen mass repartitioning (HMR) was applied to enable larger times... | direct |
| [ensemble](ensemble.md) | 0..1 <br/> [MDEnsembleEnum](MDEnsembleEnum.md) | Thermodynamic ensemble for the simulation stage | direct |
| [thermostat](thermostat.md) | 0..1 <br/> [String](String.md) | Thermostat algorithm (e | direct |
| [thermostat_coupling](thermostat_coupling.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Thermostat coupling constant (gamma_ln for Langevin), typically in 1/ps | direct |
| [barostat](barostat.md) | 0..1 <br/> [String](String.md) | Barostat algorithm (e | direct |
| [barostat_coupling](barostat_coupling.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Barostat coupling constant (taup), typically in ps | direct |
| [temperature](temperature.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Target simulation temperature in Kelvin | direct |
| [pressure](pressure.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Target simulation pressure, typically in atm | direct |
| [timestep](timestep.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Integration timestep, typically in femtoseconds | direct |
| [constraint_algorithm](constraint_algorithm.md) | 0..1 <br/> [String](String.md) | Bond constraint algorithm (e | direct |
| [nonbonded_cutoff](nonbonded_cutoff.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Cutoff for non-bonded interactions, typically in Angstroms | direct |
| [simulation_stage](simulation_stage.md) | 0..1 <br/> [MDStageEnum](MDStageEnum.md) | Stage of the MD workflow this run represents | direct |
| [duration_ns](duration_ns.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Duration of this simulation stage in nanoseconds | direct |
| [total_steps](total_steps.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total number of integration steps | direct |
| [trajectory_output_interval](trajectory_output_interval.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Interval between saved trajectory frames in steps | direct |
| [restraint_mask](restraint_mask.md) | 0..1 <br/> [String](String.md) | Atom selection mask for positional restraints (Amber mask syntax or equivalen... | direct |
| [restraint_force_constant](restraint_force_constant.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Restraint force constant, typically in kcal/mol/A^2 | direct |
| [minimization_max_cycles](minimization_max_cycles.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Maximum number of minimization cycles | direct |
| [minimization_steepest_descent_cycles](minimization_steepest_descent_cycles.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of initial steepest-descent cycles before switching to conjugate gradi... | direct |
| [initial_temperature](initial_temperature.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Starting temperature for heating stage in Kelvin | direct |
| [heat_duration_ns](heat_duration_ns.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Duration of the heating phase in nanoseconds | direct |
| [equil_restrained_duration_ns](equil_restrained_duration_ns.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Duration of restrained equilibration in nanoseconds | direct |
| [equil_free_duration_ns](equil_free_duration_ns.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Duration of unrestrained equilibration in nanoseconds | direct |
| [production_duration_ns](production_duration_ns.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Duration of production MD in nanoseconds | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [WorkflowRun](WorkflowRun.md) | [md_simulation_params](md_simulation_params.md) | range | [MDSimulationParameters](MDSimulationParameters.md) |







## Comments

* Modeled after the Amber/pmemd.cuda pipeline used in BraveDock
* Generalizes to GROMACS, NAMD, OpenMM, and other MD engines

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:MDSimulationParameters |
| native | lambda:MDSimulationParameters |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: MDSimulationParameters
description: Parameters for a molecular dynamics simulation workflow. Captures force
  field selection, simulation conditions, integration settings, solvation setup, and
  the multi-stage pipeline (minimization, heating, equilibration, production).
comments:
- Modeled after the Amber/pmemd.cuda pipeline used in BraveDock
- Generalizes to GROMACS, NAMD, OpenMM, and other MD engines
from_schema: http://w3id.org/lambda/
is_a: AttributeGroup
attributes:
  simulation_engine:
    name: simulation_engine
    description: MD simulation engine used (e.g., pmemd.cuda, GROMACS, NAMD, OpenMM)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  simulation_engine_version:
    name: simulation_engine_version
    description: Version of the simulation engine
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  protein_force_field:
    name: protein_force_field
    description: Force field for protein (e.g., ff19SB, ff14SB, CHARMM36m, OPLS-AA)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  ligand_force_field:
    name: ligand_force_field
    description: Force field for small-molecule ligand (e.g., GAFF2, GAFF, CGenFF,
      OPLS)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  water_model:
    name: water_model
    description: Explicit solvent water model (e.g., OPC, TIP3P, SPC/E, TIP4P-Ew)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  charge_method:
    name: charge_method
    description: Method used to assign partial charges to the ligand (e.g., AM1-BCC,
      RESP, HF/6-31G*)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  box_padding:
    name: box_padding
    description: Minimum distance from solute to box edge, typically in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  box_shape:
    name: box_shape
    description: Simulation box geometry (e.g., cubic, truncated_octahedron, rhombic_dodecahedron)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  ion_neutralization:
    name: ion_neutralization
    description: Whether counterions were added to neutralize the system
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: boolean
  ion_species:
    name: ion_species
    description: Ion species added (e.g., Na+, Cl-, K+, Mg2+)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    multivalued: true
  net_charge:
    name: net_charge
    description: Target net charge of the system after ion addition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  hydrogen_mass_repartitioning:
    name: hydrogen_mass_repartitioning
    description: Whether hydrogen mass repartitioning (HMR) was applied to enable
      larger timesteps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: boolean
  ensemble:
    name: ensemble
    description: Thermodynamic ensemble for the simulation stage
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: MDEnsembleEnum
  thermostat:
    name: thermostat
    description: Thermostat algorithm (e.g., Langevin, Nose-Hoover, Berendsen, velocity-rescale)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  thermostat_coupling:
    name: thermostat_coupling
    description: Thermostat coupling constant (gamma_ln for Langevin), typically in
      1/ps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  barostat:
    name: barostat
    description: Barostat algorithm (e.g., Berendsen, Monte-Carlo, Parrinello-Rahman)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  barostat_coupling:
    name: barostat_coupling
    description: Barostat coupling constant (taup), typically in ps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  temperature:
    name: temperature
    description: Target simulation temperature in Kelvin
    from_schema: http://w3id.org/lambda/
    domain_of:
    - StorageConditions
    - ExperimentalConditions
    - MDSimulationParameters
    - MeasurementConditions
    range: QuantityValue
    inlined: true
  pressure:
    name: pressure
    description: Target simulation pressure, typically in atm
    from_schema: http://w3id.org/lambda/
    domain_of:
    - ExperimentalConditions
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  timestep:
    name: timestep
    description: Integration timestep, typically in femtoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  constraint_algorithm:
    name: constraint_algorithm
    description: Bond constraint algorithm (e.g., SHAKE, LINCS, SETTLE)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  nonbonded_cutoff:
    name: nonbonded_cutoff
    description: Cutoff for non-bonded interactions, typically in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  simulation_stage:
    name: simulation_stage
    description: Stage of the MD workflow this run represents
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: MDStageEnum
  duration_ns:
    name: duration_ns
    description: Duration of this simulation stage in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  total_steps:
    name: total_steps
    description: Total number of integration steps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  trajectory_output_interval:
    name: trajectory_output_interval
    description: Interval between saved trajectory frames in steps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  restraint_mask:
    name: restraint_mask
    description: Atom selection mask for positional restraints (Amber mask syntax
      or equivalent)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
  restraint_force_constant:
    name: restraint_force_constant
    description: Restraint force constant, typically in kcal/mol/A^2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  minimization_max_cycles:
    name: minimization_max_cycles
    description: Maximum number of minimization cycles
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  minimization_steepest_descent_cycles:
    name: minimization_steepest_descent_cycles
    description: Number of initial steepest-descent cycles before switching to conjugate
      gradient
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  initial_temperature:
    name: initial_temperature
    description: Starting temperature for heating stage in Kelvin
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  heat_duration_ns:
    name: heat_duration_ns
    description: Duration of the heating phase in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  equil_restrained_duration_ns:
    name: equil_restrained_duration_ns
    description: Duration of restrained equilibration in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  equil_free_duration_ns:
    name: equil_free_duration_ns
    description: Duration of unrestrained equilibration in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  production_duration_ns:
    name: production_duration_ns
    description: Duration of production MD in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: MDSimulationParameters
description: Parameters for a molecular dynamics simulation workflow. Captures force
  field selection, simulation conditions, integration settings, solvation setup, and
  the multi-stage pipeline (minimization, heating, equilibration, production).
comments:
- Modeled after the Amber/pmemd.cuda pipeline used in BraveDock
- Generalizes to GROMACS, NAMD, OpenMM, and other MD engines
from_schema: http://w3id.org/lambda/
is_a: AttributeGroup
attributes:
  simulation_engine:
    name: simulation_engine
    description: MD simulation engine used (e.g., pmemd.cuda, GROMACS, NAMD, OpenMM)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: simulation_engine
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  simulation_engine_version:
    name: simulation_engine_version
    description: Version of the simulation engine
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: simulation_engine_version
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  protein_force_field:
    name: protein_force_field
    description: Force field for protein (e.g., ff19SB, ff14SB, CHARMM36m, OPLS-AA)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: protein_force_field
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  ligand_force_field:
    name: ligand_force_field
    description: Force field for small-molecule ligand (e.g., GAFF2, GAFF, CGenFF,
      OPLS)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ligand_force_field
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  water_model:
    name: water_model
    description: Explicit solvent water model (e.g., OPC, TIP3P, SPC/E, TIP4P-Ew)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: water_model
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  charge_method:
    name: charge_method
    description: Method used to assign partial charges to the ligand (e.g., AM1-BCC,
      RESP, HF/6-31G*)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: charge_method
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  box_padding:
    name: box_padding
    description: Minimum distance from solute to box edge, typically in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: box_padding
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  box_shape:
    name: box_shape
    description: Simulation box geometry (e.g., cubic, truncated_octahedron, rhombic_dodecahedron)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: box_shape
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  ion_neutralization:
    name: ion_neutralization
    description: Whether counterions were added to neutralize the system
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ion_neutralization
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: boolean
  ion_species:
    name: ion_species
    description: Ion species added (e.g., Na+, Cl-, K+, Mg2+)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ion_species
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
    multivalued: true
  net_charge:
    name: net_charge
    description: Target net charge of the system after ion addition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: net_charge
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  hydrogen_mass_repartitioning:
    name: hydrogen_mass_repartitioning
    description: Whether hydrogen mass repartitioning (HMR) was applied to enable
      larger timesteps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: hydrogen_mass_repartitioning
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: boolean
  ensemble:
    name: ensemble
    description: Thermodynamic ensemble for the simulation stage
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ensemble
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: MDEnsembleEnum
  thermostat:
    name: thermostat
    description: Thermostat algorithm (e.g., Langevin, Nose-Hoover, Berendsen, velocity-rescale)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: thermostat
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  thermostat_coupling:
    name: thermostat_coupling
    description: Thermostat coupling constant (gamma_ln for Langevin), typically in
      1/ps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: thermostat_coupling
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  barostat:
    name: barostat
    description: Barostat algorithm (e.g., Berendsen, Monte-Carlo, Parrinello-Rahman)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: barostat
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  barostat_coupling:
    name: barostat_coupling
    description: Barostat coupling constant (taup), typically in ps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: barostat_coupling
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  temperature:
    name: temperature
    description: Target simulation temperature in Kelvin
    from_schema: http://w3id.org/lambda/
    alias: temperature
    owner: MDSimulationParameters
    domain_of:
    - StorageConditions
    - ExperimentalConditions
    - MDSimulationParameters
    - MeasurementConditions
    range: QuantityValue
    inlined: true
  pressure:
    name: pressure
    description: Target simulation pressure, typically in atm
    from_schema: http://w3id.org/lambda/
    alias: pressure
    owner: MDSimulationParameters
    domain_of:
    - ExperimentalConditions
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  timestep:
    name: timestep
    description: Integration timestep, typically in femtoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: timestep
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  constraint_algorithm:
    name: constraint_algorithm
    description: Bond constraint algorithm (e.g., SHAKE, LINCS, SETTLE)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: constraint_algorithm
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  nonbonded_cutoff:
    name: nonbonded_cutoff
    description: Cutoff for non-bonded interactions, typically in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: nonbonded_cutoff
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  simulation_stage:
    name: simulation_stage
    description: Stage of the MD workflow this run represents
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: simulation_stage
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: MDStageEnum
  duration_ns:
    name: duration_ns
    description: Duration of this simulation stage in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: duration_ns
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  total_steps:
    name: total_steps
    description: Total number of integration steps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: total_steps
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  trajectory_output_interval:
    name: trajectory_output_interval
    description: Interval between saved trajectory frames in steps
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: trajectory_output_interval
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  restraint_mask:
    name: restraint_mask
    description: Atom selection mask for positional restraints (Amber mask syntax
      or equivalent)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: restraint_mask
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: string
  restraint_force_constant:
    name: restraint_force_constant
    description: Restraint force constant, typically in kcal/mol/A^2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: restraint_force_constant
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  minimization_max_cycles:
    name: minimization_max_cycles
    description: Maximum number of minimization cycles
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: minimization_max_cycles
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  minimization_steepest_descent_cycles:
    name: minimization_steepest_descent_cycles
    description: Number of initial steepest-descent cycles before switching to conjugate
      gradient
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: minimization_steepest_descent_cycles
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  initial_temperature:
    name: initial_temperature
    description: Starting temperature for heating stage in Kelvin
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: initial_temperature
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  heat_duration_ns:
    name: heat_duration_ns
    description: Duration of the heating phase in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: heat_duration_ns
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  equil_restrained_duration_ns:
    name: equil_restrained_duration_ns
    description: Duration of restrained equilibration in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: equil_restrained_duration_ns
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  equil_free_duration_ns:
    name: equil_free_duration_ns
    description: Duration of unrestrained equilibration in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: equil_free_duration_ns
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  production_duration_ns:
    name: production_duration_ns
    description: Duration of production MD in nanoseconds
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: production_duration_ns
    owner: MDSimulationParameters
    domain_of:
    - MDSimulationParameters
    range: QuantityValue
    inlined: true
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: MDSimulationParameters
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>