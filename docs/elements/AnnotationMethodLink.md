

# Class: AnnotationMethodLink 


_A link to a resource for an annotation method: its code, trained model, documentation or website_





URI: [lambda:AnnotationMethodLink](http://w3id.org/lambda/AnnotationMethodLink)





```mermaid
 classDiagram
    class AnnotationMethodLink
    click AnnotationMethodLink href "../AnnotationMethodLink/"
      AttributeGroup <|-- AnnotationMethodLink
        click AttributeGroup href "../AttributeGroup/"
      
      AnnotationMethodLink : description
        
      AnnotationMethodLink : link_name
        
      AnnotationMethodLink : link_type
        
          
    
        
        
        AnnotationMethodLink --> "0..1" AnnotationMethodLinkTypeEnum : link_type
        click AnnotationMethodLinkTypeEnum href "../AnnotationMethodLinkTypeEnum/"
    

        
      AnnotationMethodLink : link_url
        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **AnnotationMethodLink**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [link_url](link_url.md) | 1 <br/> [Uri](Uri.md) | Address of the resource | direct |
| [link_type](link_type.md) | 0..1 <br/> [AnnotationMethodLinkTypeEnum](AnnotationMethodLinkTypeEnum.md) | What the link points at | direct |
| [link_name](link_name.md) | 0..1 <br/> [String](String.md) | Readable name for the link (e | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | [method_links](method_links.md) | range | [AnnotationMethodLink](AnnotationMethodLink.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal AnnotationMethodLink.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:AnnotationMethodLink |
| native | lambda:AnnotationMethodLink |
| exact | cdp:AnnotationMethodLink |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AnnotationMethodLink
description: 'A link to a resource for an annotation method: its code, trained model,
  documentation or website'
comments:
- Corresponds to a Biohub CryoET Data Portal AnnotationMethodLink.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationMethodLink
is_a: AttributeGroup
attributes:
  link_url:
    name: link_url
    description: Address of the resource
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationMethodLink.link
    rank: 1000
    domain_of:
    - AnnotationMethodLink
    range: uri
    required: true
  link_type:
    name: link_type
    description: What the link points at
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationMethodLink.link_type
    rank: 1000
    domain_of:
    - AnnotationMethodLink
    range: AnnotationMethodLinkTypeEnum
  link_name:
    name: link_name
    description: Readable name for the link (e.g., DeePiCt on GitHub)
    comments:
    - Corresponds to custom_name in the portal's annotation metadata files.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationMethodLink.name
    rank: 1000
    domain_of:
    - AnnotationMethodLink
    range: string

```
</details>

### Induced

<details>
```yaml
name: AnnotationMethodLink
description: 'A link to a resource for an annotation method: its code, trained model,
  documentation or website'
comments:
- Corresponds to a Biohub CryoET Data Portal AnnotationMethodLink.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationMethodLink
is_a: AttributeGroup
attributes:
  link_url:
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
  link_type:
    name: link_type
    description: What the link points at
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationMethodLink.link_type
    rank: 1000
    alias: link_type
    owner: AnnotationMethodLink
    domain_of:
    - AnnotationMethodLink
    range: AnnotationMethodLinkTypeEnum
  link_name:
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
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: AnnotationMethodLink
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>