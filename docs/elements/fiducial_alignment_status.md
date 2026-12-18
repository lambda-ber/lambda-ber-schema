

# Slot: fiducial_alignment_status 


_Whether the alignment the tomogram was reconstructed from used fiducial markers_





URI: [lambda:fiducial_alignment_status](http://w3id.org/lambda/fiducial_alignment_status)
Alias: fiducial_alignment_status

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [FiducialAlignmentStatusEnum](FiducialAlignmentStatusEnum.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:fiducial_alignment_status |
| native | lambda:fiducial_alignment_status |
| exact | cdp:Tomogram.fiducial_alignment_status |




## LinkML Source

<details>
```yaml
name: fiducial_alignment_status
description: Whether the alignment the tomogram was reconstructed from used fiducial
  markers
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.fiducial_alignment_status
rank: 1000
alias: fiducial_alignment_status
owner: Tomogram
domain_of:
- Tomogram
range: FiducialAlignmentStatusEnum

```
</details>