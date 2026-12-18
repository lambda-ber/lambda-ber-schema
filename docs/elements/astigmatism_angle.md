

# Slot: astigmatism_angle 


_Astigmatism angle, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:astigmatism_angle](http://w3id.org/lambda/astigmatism_angle)
Alias: astigmatism_angle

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
| self | lambda:astigmatism_angle |
| native | lambda:astigmatism_angle |
| exact | cdp:PerSectionParameters.astigmatic_angle |




## LinkML Source

<details>
```yaml
name: astigmatism_angle
description: Astigmatism angle, typically specified in degrees. Data providers may
  specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionParameters.astigmatic_angle
rank: 1000
alias: astigmatism_angle
owner: Micrograph
domain_of:
- Micrograph
range: QuantityValue
inlined: true

```
</details>