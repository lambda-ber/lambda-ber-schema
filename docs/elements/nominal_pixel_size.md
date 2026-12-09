

# Slot: nominal_pixel_size 


_Nominal pixel size at the specimen for the chosen magnification and binning, as set at the microscope, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:nominal_pixel_size](http://w3id.org/lambda/nominal_pixel_size)
Alias: nominal_pixel_size

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* Use calibrated_pixel_size for the value measured against a standard; the two commonly differ by a fraction of a percent.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:nominal_pixel_size |
| native | lambda:nominal_pixel_size |




## LinkML Source

<details>
```yaml
name: nominal_pixel_size
description: Nominal pixel size at the specimen for the chosen magnification and binning,
  as set at the microscope, typically specified in Angstroms per pixel. Data providers
  may specify alternative units by including the unit in the QuantityValue.
comments:
- Use calibrated_pixel_size for the value measured against a standard; the two commonly
  differ by a fraction of a percent.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: nominal_pixel_size
owner: ExperimentRun
domain_of:
- ExperimentRun
range: QuantityValue
inlined: true

```
</details>