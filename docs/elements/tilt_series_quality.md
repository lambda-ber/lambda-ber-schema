

# Slot: tilt_series_quality 


_The authors' rating of this tilt series relative to others in the same dataset, from 1 (worst) to 5 (best)_





URI: [lambda:tilt_series_quality](http://w3id.org/lambda/tilt_series_quality)
Alias: tilt_series_quality

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [Integer](Integer.md)

* Minimum Value: 1

* Maximum Value: 5




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:tilt_series_quality |
| native | lambda:tilt_series_quality |
| exact | cdp:Tiltseries.tilt_series_quality |




## LinkML Source

<details>
```yaml
name: tilt_series_quality
description: The authors' rating of this tilt series relative to others in the same
  dataset, from 1 (worst) to 5 (best)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries.tilt_series_quality
rank: 1000
alias: tilt_series_quality
owner: TiltSeries
domain_of:
- TiltSeries
range: integer
minimum_value: 1
maximum_value: 5

```
</details>