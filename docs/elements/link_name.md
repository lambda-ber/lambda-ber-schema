

# Slot: link_name 


_Readable name for the link (e.g., DeePiCt on GitHub)_





URI: [lambda:link_name](http://w3id.org/lambda/link_name)
Alias: link_name

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationMethodLink](AnnotationMethodLink.md) | A link to a resource for an annotation method: its code, trained model, docum... |  no  |






## Properties

* Range: [String](String.md)




## Comments

* Corresponds to custom_name in the portal's annotation metadata files.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:link_name |
| native | lambda:link_name |
| exact | cdp:AnnotationMethodLink.name |




## LinkML Source

<details>
```yaml
name: link_name
description: Readable name for the link (e.g., DeePiCt on GitHub)
comments:
- Corresponds to custom_name in the portal's annotation metadata files.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationMethodLink.name
rank: 1000
alias: link_name
owner: AnnotationMethodLink
domain_of:
- AnnotationMethodLink
range: string

```
</details>