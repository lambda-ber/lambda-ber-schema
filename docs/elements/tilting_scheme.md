

# Slot: tilting_scheme 


_Stage tilting scheme used during data collection. Use `none` for untilted acquisitions such as single-particle collection; the other values describe tomographic and continuous-rotation (MicroED) collection._





URI: [lambda:tilting_scheme](http://w3id.org/lambda/tilting_scheme)
Alias: tilting_scheme

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |






## Properties

* Range: [TiltingSchemeEnum](TiltingSchemeEnum.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilting_scheme |
| native | lambda:tilting_scheme |




## LinkML Source

<details>
```yaml
name: tilting_scheme
description: Stage tilting scheme used during data collection. Use `none` for untilted
  acquisitions such as single-particle collection; the other values describe tomographic
  and continuous-rotation (MicroED) collection.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: tilting_scheme
owner: ExperimentRun
domain_of:
- ExperimentRun
range: TiltingSchemeEnum

```
</details>