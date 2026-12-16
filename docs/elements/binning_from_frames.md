

# Slot: binning_from_frames 


_Binning factor applied going from the recorded movie frames to the images in this tilt series (1 for unbinned)_





URI: [lambda:binning_from_frames](http://w3id.org/lambda/binning_from_frames)
Alias: binning_from_frames

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [Float](Float.md)

* Minimum Value: 1




## Comments

* A float because the portal's is, but a factor below 1 would mean the stack was upsampled from the frames.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:binning_from_frames |
| native | lambda:binning_from_frames |
| exact | cdp:Tiltseries.binning_from_frames |




## LinkML Source

<details>
```yaml
name: binning_from_frames
description: Binning factor applied going from the recorded movie frames to the images
  in this tilt series (1 for unbinned)
comments:
- A float because the portal's is, but a factor below 1 would mean the stack was upsampled
  from the frames.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.binning_from_frames
rank: 1000
alias: binning_from_frames
owner: TiltSeries
domain_of:
- TiltSeries
range: float
minimum_value: 1

```
</details>