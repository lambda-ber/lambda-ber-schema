

# Slot: file_id 



URI: [lambda:file_id](http://w3id.org/lambda/file_id)
Alias: file_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | M:N link between an annotation's DataFile and the reconstruction whose coordi... |  no  |
| [WorkflowInputAssociation](WorkflowInputAssociation.md) | Links input DataFiles to WorkflowRun |  no  |
| [WorkflowOutputAssociation](WorkflowOutputAssociation.md) | Links output DataFiles to WorkflowRun |  no  |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |
| [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) | M:N link between AnnotationShape and the DataFile that holds its geometry |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:file_id |
| native | lambda:file_id |




## LinkML Source

<details>
```yaml
name: file_id
alias: file_id
domain_of:
- TiltSeries
- WorkflowInputAssociation
- WorkflowOutputAssociation
- AnnotationShapeFileAssociation
- AnnotationFileReconstructionAssociation
range: string

```
</details>