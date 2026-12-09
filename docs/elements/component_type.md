

# Slot: component_type 


_What kind of thing this component is_





URI: [lambda:component_type](http://w3id.org/lambda/component_type)
Alias: component_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |  no  |






## Properties

* Range: [SampleComponentTypeEnum](SampleComponentTypeEnum.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:component_type |
| native | lambda:component_type |




## LinkML Source

<details>
```yaml
name: component_type
description: What kind of thing this component is
from_schema: http://w3id.org/lambda/
rank: 1000
alias: component_type
owner: SampleComponent
domain_of:
- SampleComponent
range: SampleComponentTypeEnum
required: true

```
</details>