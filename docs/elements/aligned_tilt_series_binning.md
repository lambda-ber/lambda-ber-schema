

# Slot: aligned_tilt_series_binning 


_Binning factor of the aligned tilt series derived from this one, where the source reports it_





URI: [lambda:aligned_tilt_series_binning](http://w3id.org/lambda/aligned_tilt_series_binning)
Alias: aligned_tilt_series_binning

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [Integer](Integer.md)

* Minimum Value: 1




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:aligned_tilt_series_binning |
| native | lambda:aligned_tilt_series_binning |
| exact | cdp:Tiltseries.aligned_tiltseries_binning |




## LinkML Source

<details>
```yaml
name: aligned_tilt_series_binning
description: Binning factor of the aligned tilt series derived from this one, where
  the source reports it
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.aligned_tiltseries_binning
rank: 1000
alias: aligned_tilt_series_binning
owner: TiltSeries
domain_of:
- TiltSeries
range: integer
minimum_value: 1

```
</details>