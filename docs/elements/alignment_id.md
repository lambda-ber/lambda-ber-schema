

# Slot: alignment_id 



URI: [lambda:alignment_id](http://w3id.org/lambda/alignment_id)
Alias: alignment_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | M:N link between an annotation's DataFile and the reconstruction whose coordi... |  no  |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | The alignment parameters for one image of an aligned tilt series: its in-plan... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:alignment_id |
| native | lambda:alignment_id |




## LinkML Source

<details>
```yaml
name: alignment_id
alias: alignment_id
domain_of:
- TiltSeriesAlignmentParameters
- Tomogram
- AnnotationFileReconstructionAssociation
range: string

```
</details>