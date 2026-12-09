

# Slot: tem_beam_diameter 


_TEM beam diameter in micrometers_





URI: [lambda:tem_beam_diameter](http://w3id.org/lambda/tem_beam_diameter)
Alias: tem_beam_diameter

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* This is the instrument's capability or default. Record the value actually used in a session on ExperimentRun.beam_diameter.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tem_beam_diameter |
| native | lambda:tem_beam_diameter |




## LinkML Source

<details>
```yaml
name: tem_beam_diameter
description: TEM beam diameter in micrometers
comments:
- This is the instrument's capability or default. Record the value actually used in
  a session on ExperimentRun.beam_diameter.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: tem_beam_diameter
owner: CryoEMInstrument
domain_of:
- CryoEMInstrument
range: QuantityValue
inlined: true

```
</details>