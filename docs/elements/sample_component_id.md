

# Slot: sample_component_id 


_The constituent of the sample that the located objects are, where the sample's inventory lists it. This joins where an object is to what it is made of and what it binds._





URI: [lambda:sample_component_id](http://w3id.org/lambda/sample_component_id)
Alias: sample_component_id

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [SampleComponent](SampleComponent.md)




## Comments

* The component has to belong to the sample that was imaged. Nothing in the schema checks this, or that the component's kind agrees with annotated_object.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:sample_component_id |
| native | lambda:sample_component_id |




## LinkML Source

<details>
```yaml
name: sample_component_id
description: The constituent of the sample that the located objects are, where the
  sample's inventory lists it. This joins where an object is to what it is made of
  and what it binds.
comments:
- The component has to belong to the sample that was imaged. Nothing in the schema
  checks this, or that the component's kind agrees with annotated_object.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: sample_component_id
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: SampleComponent

```
</details>