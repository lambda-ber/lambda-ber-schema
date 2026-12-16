

# Slot: author_position 



URI: [lambda:author_position](http://w3id.org/lambda/author_position)
Alias: author_position

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotationPersonAssociation](SpatialAnnotationPersonAssociation.md) | M:N link between SpatialAnnotation and Person with role metadata - who made t... |  no  |
| [StudyPersonAssociation](StudyPersonAssociation.md) | M:N link between Study and Person with role metadata |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:author_position |
| native | lambda:author_position |




## LinkML Source

<details>
```yaml
name: author_position
alias: author_position
domain_of:
- StudyPersonAssociation
- SpatialAnnotationPersonAssociation
range: string

```
</details>