

# Slot: resolution_fit_limit 


_Resolution fit limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:resolution_fit_limit](http://w3id.org/lambda/resolution_fit_limit)
Alias: resolution_fit_limit

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:resolution_fit_limit |
| native | lambda:resolution_fit_limit |
| exact | cdp:PerSectionParameters.max_resolution |




## LinkML Source

<details>
```yaml
name: resolution_fit_limit
description: Resolution fit limit, typically specified in Angstroms. Data providers
  may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionParameters.max_resolution
rank: 1000
alias: resolution_fit_limit
owner: Micrograph
domain_of:
- Micrograph
range: QuantityValue
inlined: true

```
</details>