# Enum: AlignmentMethodEnum 




_What a tilt-series alignment was computed from_



URI: [lambda:AlignmentMethodEnum](http://w3id.org/lambda/AlignmentMethodEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| fiducial_based | None | Computed from fiducial markers |
| patch_tracking | None | Computed by tracking patches of the specimen, without fiducials, as IMOD does |
| projection_matching | None | Computed by matching the images to projections of a reconstruction, as AreTom... |
| simulated | None | Derived from the known geometry of a simulated tilt series |




## Slots

| Name | Description |
| ---  | --- |
| [alignment_method](alignment_method.md) | What the alignment was computed from |





## Comments

* Values are those of the Biohub CryoET Data Portal's alignment method enum. The portal defines patch_tracking and projection_matching by the tool that produced them (IMOD without fiducials, AreTomo); these definitions say what the method does.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: AlignmentMethodEnum
description: What a tilt-series alignment was computed from
comments:
- Values are those of the Biohub CryoET Data Portal's alignment method enum. The portal
  defines patch_tracking and projection_matching by the tool that produced them (IMOD
  without fiducials, AreTomo); these definitions say what the method does.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  fiducial_based:
    text: fiducial_based
    description: Computed from fiducial markers
    exact_mappings:
    - cdp:alignment_method_type_enum.fiducial_based
  patch_tracking:
    text: patch_tracking
    description: Computed by tracking patches of the specimen, without fiducials,
      as IMOD does
    close_mappings:
    - cdp:alignment_method_type_enum.patch_tracking
  projection_matching:
    text: projection_matching
    description: Computed by matching the images to projections of a reconstruction,
      as AreTomo does
    close_mappings:
    - cdp:alignment_method_type_enum.projection_matching
  simulated:
    text: simulated
    description: Derived from the known geometry of a simulated tilt series
    exact_mappings:
    - cdp:alignment_method_type_enum.simulated

```
</details>