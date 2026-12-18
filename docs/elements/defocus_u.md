

# Slot: defocus_u 


_Defocus U, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:defocus_u](http://w3id.org/lambda/defocus_u)
Alias: defocus_u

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
| self | lambda:defocus_u |
| native | lambda:defocus_u |
| close | cdp:PerSectionParameters.major_defocus |




## LinkML Source

<details>
```yaml
name: defocus_u
description: Defocus U, typically specified in micrometers. Data providers may specify
  alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:PerSectionParameters.major_defocus
rank: 1000
alias: defocus_u
owner: Micrograph
domain_of:
- Micrograph
range: QuantityValue
inlined: true

```
</details>