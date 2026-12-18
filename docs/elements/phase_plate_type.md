

# Slot: phase_plate_type 


_Type of phase plate if present_





URI: [lambda:phase_plate_type](http://w3id.org/lambda/phase_plate_type)
Alias: phase_plate_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:phase_plate_type |
| native | lambda:phase_plate_type |
| exact | cdp:Tiltseries.microscope_phase_plate |




## LinkML Source

<details>
```yaml
name: phase_plate_type
description: Type of phase plate if present
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.microscope_phase_plate
rank: 1000
alias: phase_plate_type
owner: CryoEMInstrument
domain_of:
- CryoEMInstrument
range: string

```
</details>