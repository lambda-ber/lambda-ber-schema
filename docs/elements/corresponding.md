

# Slot: corresponding 



URI: [lambda:corresponding](http://w3id.org/lambda/corresponding)
Alias: corresponding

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
| self | lambda:corresponding |
| native | lambda:corresponding |




## LinkML Source

<details>
```yaml
name: corresponding
alias: corresponding
domain_of:
- StudyPersonAssociation
- SpatialAnnotationPersonAssociation
range: string

```
</details>