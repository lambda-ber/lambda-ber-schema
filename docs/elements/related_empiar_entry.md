

# Slot: related_empiar_entry 


_EMPIAR entry the raw data for this tilt series was deposited in (e.g., EMPIAR-10988)_





URI: [lambda:related_empiar_entry](http://w3id.org/lambda/related_empiar_entry)
Alias: related_empiar_entry

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [String](String.md)

* Regex pattern: `^EMPIAR-\d+$`




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:related_empiar_entry |
| native | lambda:related_empiar_entry |
| exact | cdp:Tiltseries.related_empiar_entry |




## LinkML Source

<details>
```yaml
name: related_empiar_entry
description: EMPIAR entry the raw data for this tilt series was deposited in (e.g.,
  EMPIAR-10988)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.related_empiar_entry
rank: 1000
alias: related_empiar_entry
owner: TiltSeries
domain_of:
- TiltSeries
range: string
pattern: ^EMPIAR-\d+$

```
</details>