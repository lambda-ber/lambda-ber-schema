

# Slot: alignment_method 


_What the alignment was computed from_





URI: [lambda:alignment_method](http://w3id.org/lambda/alignment_method)
Alias: alignment_method

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [AlignmentMethodEnum](AlignmentMethodEnum.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:alignment_method |
| native | lambda:alignment_method |
| exact | cdp:Alignment.alignment_method |




## LinkML Source

<details>
```yaml
name: alignment_method
description: What the alignment was computed from
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment.alignment_method
rank: 1000
alias: alignment_method
owner: TiltSeriesAlignment
domain_of:
- TiltSeriesAlignment
range: AlignmentMethodEnum

```
</details>