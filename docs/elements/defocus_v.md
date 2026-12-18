

# Slot: defocus_v 


_Defocus V, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:defocus_v](http://w3id.org/lambda/defocus_v)
Alias: defocus_v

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
| self | lambda:defocus_v |
| native | lambda:defocus_v |
| close | cdp:PerSectionParameters.minor_defocus |




## LinkML Source

<details>
```yaml
name: defocus_v
description: Defocus V, typically specified in micrometers. Data providers may specify
  alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:PerSectionParameters.minor_defocus
rank: 1000
alias: defocus_v
owner: Micrograph
domain_of:
- Micrograph
range: QuantityValue
inlined: true

```
</details>