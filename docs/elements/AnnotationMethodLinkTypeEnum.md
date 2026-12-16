# Enum: AnnotationMethodLinkTypeEnum 




_What a link to an annotation method points at_



URI: [lambda:AnnotationMethodLinkTypeEnum](http://w3id.org/lambda/AnnotationMethodLinkTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| source_code | None | Source code of the method |
| models_weights | None | Weights of the trained model used |
| documentation | None | Documentation of the method |
| website | None | Website of the method or tool |
| other | None | Any other resource |




## Slots

| Name | Description |
| ---  | --- |
| [link_type](link_type.md) | What the link points at |





## Comments

* Values are the Biohub CryoET Data Portal's.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: AnnotationMethodLinkTypeEnum
description: What a link to an annotation method points at
comments:
- Values are the Biohub CryoET Data Portal's.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  source_code:
    text: source_code
    description: Source code of the method
    exact_mappings:
    - cdp:annotation_method_link_type_enum.source_code
  models_weights:
    text: models_weights
    description: Weights of the trained model used
    exact_mappings:
    - cdp:annotation_method_link_type_enum.models_weights
  documentation:
    text: documentation
    description: Documentation of the method
    exact_mappings:
    - cdp:annotation_method_link_type_enum.documentation
  website:
    text: website
    description: Website of the method or tool
    exact_mappings:
    - cdp:annotation_method_link_type_enum.website
  other:
    text: other
    description: Any other resource
    exact_mappings:
    - cdp:annotation_method_link_type_enum.other

```
</details>