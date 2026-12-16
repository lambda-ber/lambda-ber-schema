

# Slot: software_name 



URI: [lambda:software_name](http://w3id.org/lambda/software_name)
Alias: software_name

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |  no  |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:software_name |
| native | lambda:software_name |




## LinkML Source

<details>
```yaml
name: software_name
alias: software_name
domain_of:
- WorkflowRun
- TiltSeriesAlignment
- SpatialAnnotation
range: string

```
</details>