

# Slot: confidence_precision 


_Share of the located objects that are truly the object, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue._





URI: [lambda:confidence_precision](http://w3id.org/lambda/confidence_precision)
Alias: confidence_precision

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
| self | lambda:confidence_precision |
| native | lambda:confidence_precision |
| exact | cdp:Annotation.confidence_precision |




## LinkML Source

<details>
```yaml
name: confidence_precision
description: Share of the located objects that are truly the object, typically specified
  as a percentage (0-100). Data providers may specify as a decimal fraction by including
  the unit in the QuantityValue.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.confidence_precision
rank: 1000
alias: confidence_precision
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: QuantityValue
inlined: true

```
</details>