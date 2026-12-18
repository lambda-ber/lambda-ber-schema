

# Slot: is_author_submitted 


_Whether the dataset's authors deposited this tomogram, as opposed to an archive or portal reconstructing it from the deposited tilt series_





URI: [lambda:is_author_submitted](http://w3id.org/lambda/is_author_submitted)
Alias: is_author_submitted

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [Boolean](Boolean.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:is_author_submitted |
| native | lambda:is_author_submitted |
| exact | cdp:Tomogram.is_author_submitted |




## LinkML Source

<details>
```yaml
name: is_author_submitted
description: Whether the dataset's authors deposited this tomogram, as opposed to
  an archive or portal reconstructing it from the deposited tilt series
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.is_author_submitted
rank: 1000
alias: is_author_submitted
owner: Tomogram
domain_of:
- Tomogram
range: boolean

```
</details>