

# Slot: total_dose 



URI: [lambda:total_dose](http://w3id.org/lambda/total_dose)
Alias: total_dose

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |
| [DataCollectionStrategy](DataCollectionStrategy.md) | Strategy for data collection |  no  |
| [TiltSeriesAcquisition](TiltSeriesAcquisition.md) | How one electron tilt series was collected: the tilt range, increment, scheme... |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:total_dose |
| native | lambda:total_dose |




## LinkML Source

<details>
```yaml
name: total_dose
alias: total_dose
domain_of:
- ExperimentRun
- TiltSeriesAcquisition
- DataCollectionStrategy
range: string

```
</details>