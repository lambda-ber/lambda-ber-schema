

# Slot: acquisition 


_How the tilt series was collected: tilt range, increment, scheme, axis and dose_





URI: [lambda:acquisition](http://w3id.org/lambda/acquisition)
Alias: acquisition

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [TiltSeriesAcquisition](TiltSeriesAcquisition.md)




## Comments

* ExperimentRun carries the same fields for a run described without TiltSeries rows. Where a run has TiltSeries rows, record the values here. A run with one tilt series may repeat them, and then the two must agree; a run with several leaves its own tilt fields unset.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:acquisition |
| native | lambda:acquisition |




## LinkML Source

<details>
```yaml
name: acquisition
description: 'How the tilt series was collected: tilt range, increment, scheme, axis
  and dose'
comments:
- ExperimentRun carries the same fields for a run described without TiltSeries rows.
  Where a run has TiltSeries rows, record the values here. A run with one tilt series
  may repeat them, and then the two must agree; a run with several leaves its own
  tilt fields unset.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: acquisition
owner: TiltSeries
domain_of:
- TiltSeries
range: TiltSeriesAcquisition
inlined: true

```
</details>