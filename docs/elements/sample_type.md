

# Slot: sample_type 


_Coarse kind of sample, a one-word summary. The detail is in SampleComponent._





URI: [lambda:sample_type](http://w3id.org/lambda/sample_type)
Alias: sample_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [SampleTypeEnum](SampleTypeEnum.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:sample_type |
| native | lambda:sample_type |
| close | cdp:Dataset.sample_type |




## LinkML Source

<details>
```yaml
name: sample_type
description: Coarse kind of sample, a one-word summary. The detail is in SampleComponent.
from_schema: http://w3id.org/lambda/
close_mappings:
- cdp:Dataset.sample_type
rank: 1000
alias: sample_type
owner: Sample
domain_of:
- Sample
range: SampleTypeEnum
required: true

```
</details>