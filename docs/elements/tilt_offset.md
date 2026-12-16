

# Slot: tilt_offset 


_Additional tilt offset, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue._





URI: [lambda:tilt_offset](http://w3id.org/lambda/tilt_offset)
Alias: tilt_offset

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilt_offset |
| native | lambda:tilt_offset |
| exact | cdp:Alignment.tilt_offset |




## LinkML Source

<details>
```yaml
name: tilt_offset
description: Additional tilt offset, typically specified in degrees. Data providers
  may specify alternative units by including the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.tilt_offset
rank: 1000
alias: tilt_offset
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: QuantityValue
inlined: true

```
</details>