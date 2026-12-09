

# Slot: phase_plate 


_Phase plate available_





URI: [lambda:phase_plate](http://w3id.org/lambda/phase_plate)
Alias: phase_plate

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |






## Properties

* Range: [Boolean](Boolean.md)




## Comments

* This is the instrument's capability or default. Record the value actually used in a session on ExperimentRun.phase_plate_used.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:phase_plate |
| native | lambda:phase_plate |




## LinkML Source

<details>
```yaml
name: phase_plate
description: Phase plate available
comments:
- This is the instrument's capability or default. Record the value actually used in
  a session on ExperimentRun.phase_plate_used.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: phase_plate
owner: CryoEMInstrument
domain_of:
- CryoEMInstrument
range: boolean

```
</details>