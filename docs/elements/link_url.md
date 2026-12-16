

# Slot: link_url 


_Address of the resource_





URI: [lambda:link_url](http://w3id.org/lambda/link_url)
Alias: link_url

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationMethodLink](AnnotationMethodLink.md) | A link to a resource for an annotation method: its code, trained model, docum... |  no  |






## Properties

* Range: [Uri](Uri.md)

* Required: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:link_url |
| native | lambda:link_url |
| exact | cdp:AnnotationMethodLink.link |




## LinkML Source

<details>
```yaml
name: link_url
description: Address of the resource
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationMethodLink.link
rank: 1000
alias: link_url
owner: AnnotationMethodLink
domain_of:
- AnnotationMethodLink
range: uri
required: true

```
</details>