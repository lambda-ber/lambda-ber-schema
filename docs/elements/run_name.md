

# Slot: run_name 


_Name the source gives the imaging location or run this tilt series belongs to, such as a portal run name (e.g., TS_026)_





URI: [lambda:run_name](http://w3id.org/lambda/run_name)
Alias: run_name

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:run_name |
| native | lambda:run_name |
| exact | cdp:Run.name |




## LinkML Source

<details>
```yaml
name: run_name
description: Name the source gives the imaging location or run this tilt series belongs
  to, such as a portal run name (e.g., TS_026)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Run.name
rank: 1000
alias: run_name
owner: TiltSeries
domain_of:
- TiltSeries
range: string

```
</details>