

# Slot: confidence_recall 


_Share of the true objects that were located, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue._





URI: [lambda:confidence_recall](http://w3id.org/lambda/confidence_recall)
Alias: confidence_recall

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:confidence_recall |
| native | lambda:confidence_recall |
| exact | cdp:Annotation.confidence_recall |




## LinkML Source

<details>
```yaml
name: confidence_recall
description: Share of the true objects that were located, typically specified as a
  percentage (0-100). Data providers may specify as a decimal fraction by including
  the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.confidence_recall
rank: 1000
alias: confidence_recall
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: QuantityValue
inlined: true

```
</details>