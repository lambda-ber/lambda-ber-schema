

# Slot: primary_author 



URI: [lambda:primary_author](http://w3id.org/lambda/primary_author)
Alias: primary_author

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
| self | lambda:primary_author |
| native | lambda:primary_author |




## LinkML Source

<details>
```yaml
name: primary_author
alias: primary_author
domain_of:
- StudyPersonAssociation
- SpatialAnnotationPersonAssociation
range: string

```
</details>