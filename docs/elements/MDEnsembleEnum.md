# Enum: MDEnsembleEnum 




_Thermodynamic ensemble for MD simulation_



URI: [lambda:MDEnsembleEnum](http://w3id.org/lambda/MDEnsembleEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| nve | None | Microcanonical ensemble (constant energy, volume, particle number) |
| nvt | None | Canonical ensemble (constant temperature, volume, particle number) |
| npt | None | Isothermal-isobaric ensemble (constant temperature, pressure, particle number... |




## Slots

| Name | Description |
| ---  | --- |
| [ensemble](ensemble.md) | Thermodynamic ensemble for the simulation stage |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: MDEnsembleEnum
description: Thermodynamic ensemble for MD simulation
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  nve:
    text: nve
    description: Microcanonical ensemble (constant energy, volume, particle number)
  nvt:
    text: nvt
    description: Canonical ensemble (constant temperature, volume, particle number)
  npt:
    text: npt
    description: Isothermal-isobaric ensemble (constant temperature, pressure, particle
      number)

```
</details>