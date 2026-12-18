

# Slot: dimensions_z 



URI: [lambda:dimensions_z](http://w3id.org/lambda/dimensions_z)
Alias: dimensions_z

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |
| [Image3D](Image3D.md) | A 3D volume or tomogram |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:dimensions_z |
| native | lambda:dimensions_z |




## LinkML Source

<details>
```yaml
name: dimensions_z
alias: dimensions_z
domain_of:
- TiltSeries
- Image3D
range: string

```
</details>