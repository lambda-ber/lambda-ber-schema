

# Slot: energy_filter_model 


_Energy filter model_





URI: [lambda:energy_filter_model](http://w3id.org/lambda/energy_filter_model)
Alias: energy_filter_model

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
| self | lambda:energy_filter_model |
| native | lambda:energy_filter_model |
| close | cdp:Tiltseries.microscope_energy_filter |




## LinkML Source

<details>
```yaml
name: energy_filter_model
description: Energy filter model
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Tiltseries.microscope_energy_filter
rank: 1000
alias: energy_filter_model
owner: CryoEMInstrument
domain_of:
- CryoEMInstrument
range: string

```
</details>