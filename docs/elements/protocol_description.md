

# Slot: protocol_description 


_Detailed protocol description_





URI: [lambda:protocol_description](http://w3id.org/lambda/protocol_description)
Alias: protocol_description

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SamplePreparation](SamplePreparation.md) | A process that prepares a sample for imaging |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:protocol_description |
| native | lambda:protocol_description |
| close | cdp:Dataset.sample_preparation, cdp:Dataset.grid_preparation, cdp:Dataset.other_setup |




## LinkML Source

<details>
```yaml
name: protocol_description
description: Detailed protocol description
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Dataset.sample_preparation
- cdp:Dataset.grid_preparation
- cdp:Dataset.other_setup
rank: 1000
alias: protocol_description
owner: SamplePreparation
domain_of:
- SamplePreparation
range: string

```
</details>