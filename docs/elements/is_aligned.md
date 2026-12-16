

# Slot: is_aligned 


_Whether the images in this stack have already been aligned to one another_





URI: [lambda:is_aligned](http://w3id.org/lambda/is_aligned)
Alias: is_aligned

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [Boolean](Boolean.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:is_aligned |
| native | lambda:is_aligned |
| exact | cdp:Tiltseries.is_aligned |




## LinkML Source

<details>
```yaml
name: is_aligned
description: Whether the images in this stack have already been aligned to one another
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.is_aligned
rank: 1000
alias: is_aligned
owner: TiltSeries
domain_of:
- TiltSeries
range: boolean

```
</details>