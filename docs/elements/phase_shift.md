

# Slot: phase_shift 


_Additional phase shift estimated during CTF fitting, as from a phase plate, typically specified in radians. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:phase_shift](http://w3id.org/lambda/phase_shift)
Alias: phase_shift

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Comments

* Omit when no phase plate was used and the fit did not estimate a phase shift.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:phase_shift |
| native | lambda:phase_shift |
| exact | cdp:PerSectionParameters.phase_shift |




## LinkML Source

<details>
```yaml
name: phase_shift
description: Additional phase shift estimated during CTF fitting, as from a phase
  plate, typically specified in radians. Data providers may specify alternative units
  by including the unit in the QuantityValue.
comments:
- Omit when no phase plate was used and the fit did not estimate a phase shift.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionParameters.phase_shift
rank: 1000
alias: phase_shift
owner: Micrograph
domain_of:
- Micrograph
range: QuantityValue
inlined: true

```
</details>