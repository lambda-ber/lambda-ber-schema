

# Slot: method_description 


_How the annotation was made, in words (e.g., template matching followed by visual filtering)_





URI: [lambda:method_description](http://w3id.org/lambda/method_description)
Alias: method_description

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:method_description |
| native | lambda:method_description |
| exact | cdp:Annotation.annotation_method |




## LinkML Source

<details>
```yaml
name: method_description
description: How the annotation was made, in words (e.g., template matching followed
  by visual filtering)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.annotation_method
rank: 1000
alias: method_description
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: string

```
</details>