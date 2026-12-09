

# Slot: temperature 



URI: [lambda:temperature](http://w3id.org/lambda/temperature)
Alias: temperature

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [StorageConditions](StorageConditions.md) | Storage conditions for samples |  no  |
| [ExperimentalConditions](ExperimentalConditions.md) | Environmental and experimental conditions |  no  |
| [MDSimulationParameters](MDSimulationParameters.md) | Parameters for a molecular dynamics simulation workflow |  no  |
| [MeasurementConditions](MeasurementConditions.md) | Conditions under which biophysical measurements were made |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:temperature |
| native | lambda:temperature |




## LinkML Source

<details>
```yaml
name: temperature
alias: temperature
domain_of:
- StorageConditions
- ExperimentalConditions
- MDSimulationParameters
- MeasurementConditions
range: string

```
</details>