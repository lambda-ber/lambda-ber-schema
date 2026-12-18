

# Slot: object_count 


_Number of objects located. 0 means they were looked for and none were found. Omit it when they were not counted, as for a mask of all membrane._





URI: [lambda:object_count](http://w3id.org/lambda/object_count)
Alias: object_count

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |






## Properties

* Range: [Integer](Integer.md)

* Minimum Value: 0




## Comments

* The portal gives 0 for many masks, such as TS_026's membrane. That is read here as not counted rather than none found, so leave the field out instead of copying a 0 that comes with a mask.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:object_count |
| native | lambda:object_count |
| exact | cdp:Annotation.object_count |




## LinkML Source

<details>
```yaml
name: object_count
description: Number of objects located. 0 means they were looked for and none were
  found. Omit it when they were not counted, as for a mask of all membrane.
comments:
- The portal gives 0 for many masks, such as TS_026's membrane. That is read here
  as not counted rather than none found, so leave the field out instead of copying
  a 0 that comes with a mask.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation.object_count
rank: 1000
alias: object_count
owner: SpatialAnnotation
domain_of:
- SpatialAnnotation
range: integer
minimum_value: 0

```
</details>