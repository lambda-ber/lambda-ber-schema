

# Class: AnnotationShape 


_One geometric representation of a spatial annotation. An annotation can have several, such as the same ribosomes as oriented points and as an instance mask. The coordinates or voxels are in the files linked by AnnotationShapeFileAssociation._





URI: [lambda:AnnotationShape](http://w3id.org/lambda/AnnotationShape)





```mermaid
 classDiagram
    class AnnotationShape
    click AnnotationShape href "../AnnotationShape/"
      NamedThing <|-- AnnotationShape
        click NamedThing href "../NamedThing/"
      
      AnnotationShape : annotation_id
        
          
    
        
        
        AnnotationShape --> "1" SpatialAnnotation : annotation_id
        click SpatialAnnotation href "../SpatialAnnotation/"
    

        
      AnnotationShape : description
        
      AnnotationShape : id
        
      AnnotationShape : shape_type
        
          
    
        
        
        AnnotationShape --> "1" AnnotationShapeTypeEnum : shape_type
        click AnnotationShapeTypeEnum href "../AnnotationShapeTypeEnum/"
    

        
      AnnotationShape : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **AnnotationShape**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [annotation_id](annotation_id.md) | 1 <br/> [SpatialAnnotation](SpatialAnnotation.md) | The spatial annotation this shape represents | direct |
| [shape_type](shape_type.md) | 1 <br/> [AnnotationShapeTypeEnum](AnnotationShapeTypeEnum.md) | Kind of geometry | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [annotation_shapes](annotation_shapes.md) | range | [AnnotationShape](AnnotationShape.md) |
| [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) | [shape_id](shape_id.md) | range | [AnnotationShape](AnnotationShape.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal AnnotationShape.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:AnnotationShape |
| native | lambda:AnnotationShape |
| exact | cdp:AnnotationShape |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AnnotationShape
description: One geometric representation of a spatial annotation. An annotation can
  have several, such as the same ribosomes as oriented points and as an instance mask.
  The coordinates or voxels are in the files linked by AnnotationShapeFileAssociation.
comments:
- Corresponds to a Biohub CryoET Data Portal AnnotationShape.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationShape
is_a: NamedThing
attributes:
  annotation_id:
    name: annotation_id
    description: The spatial annotation this shape represents
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - AnnotationShape
    - SpatialAnnotationPersonAssociation
    range: SpatialAnnotation
    required: true
  shape_type:
    name: shape_type
    description: Kind of geometry
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationShape.shape_type
    rank: 1000
    domain_of:
    - AnnotationShape
    range: AnnotationShapeTypeEnum
    required: true

```
</details>

### Induced

<details>
```yaml
name: AnnotationShape
description: One geometric representation of a spatial annotation. An annotation can
  have several, such as the same ribosomes as oriented points and as an instance mask.
  The coordinates or voxels are in the files linked by AnnotationShapeFileAssociation.
comments:
- Corresponds to a Biohub CryoET Data Portal AnnotationShape.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:AnnotationShape
is_a: NamedThing
attributes:
  annotation_id:
    name: annotation_id
    description: The spatial annotation this shape represents
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: annotation_id
    owner: AnnotationShape
    domain_of:
    - AnnotationShape
    - SpatialAnnotationPersonAssociation
    range: SpatialAnnotation
    required: true
  shape_type:
    name: shape_type
    description: Kind of geometry
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:AnnotationShape.shape_type
    rank: 1000
    alias: shape_type
    owner: AnnotationShape
    domain_of:
    - AnnotationShape
    range: AnnotationShapeTypeEnum
    required: true
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: AnnotationShape
    domain_of:
    - NamedThing
    - Attribute
    range: uriorcurie
    required: true
  title:
    name: title
    description: A human-readable name or title for this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    slot_uri: dcterms:title
    alias: title
    owner: AnnotationShape
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: AnnotationShape
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>