

# Slot: stoichiometry 


_Copies of subject to copies of object per assembly, written 'subject:object': '1:1', '2:1', '3:1' for three zinc ions per finger domain. A fractional count is allowed for partial occupancy ('0.5:1'), and 'n' for a count that is many or unknown, as for the subunits of a filament ('n:1'). What n is, where known, goes in description._





URI: [lambda:stoichiometry](http://w3id.org/lambda/stoichiometry)
Alias: stoichiometry

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SampleComponentInteraction](SampleComponentInteraction.md) | A relationship between two components of one sample: this ligand binds that p... |  no  |






## Properties

* Range: [String](String.md)

* Regex pattern: `^([0-9]+(\.[0-9]+)?|n):([0-9]+(\.[0-9]+)?|n)$`




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:stoichiometry |
| native | lambda:stoichiometry |




## LinkML Source

<details>
```yaml
name: stoichiometry
description: 'Copies of subject to copies of object per assembly, written ''subject:object'':
  ''1:1'', ''2:1'', ''3:1'' for three zinc ions per finger domain. A fractional count
  is allowed for partial occupancy (''0.5:1''), and ''n'' for a count that is many
  or unknown, as for the subunits of a filament (''n:1''). What n is, where known,
  goes in description.'
from_schema: http://w3id.org/lambda/
rank: 1000
alias: stoichiometry
owner: SampleComponentInteraction
domain_of:
- SampleComponentInteraction
range: string
pattern: ^([0-9]+(\.[0-9]+)?|n):([0-9]+(\.[0-9]+)?|n)$

```
</details>