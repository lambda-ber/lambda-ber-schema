

# Slot: acquisition_software 


_Acquisition software used (e.g., SerialEM, EPU, Leginon)_





URI: [lambda:acquisition_software](http://w3id.org/lambda/acquisition_software)
Alias: acquisition_software

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:acquisition_software |
| native | lambda:acquisition_software |
| exact | cdp:Tiltseries.data_acquisition_software |




## LinkML Source

<details>
```yaml
name: acquisition_software
description: Acquisition software used (e.g., SerialEM, EPU, Leginon)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.data_acquisition_software
rank: 1000
alias: acquisition_software
owner: ExperimentRun
domain_of:
- ExperimentRun
range: string

```
</details>