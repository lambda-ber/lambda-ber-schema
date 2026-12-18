

# Slot: processing 


_Processing applied after reconstruction_





URI: [lambda:processing](http://w3id.org/lambda/processing)
Alias: processing

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [TomogramProcessingEnum](TomogramProcessingEnum.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:processing |
| native | lambda:processing |
| exact | cdp:Tomogram.processing |




## LinkML Source

<details>
```yaml
name: processing
description: Processing applied after reconstruction
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.processing
rank: 1000
alias: processing
owner: Tomogram
domain_of:
- Tomogram
range: TomogramProcessingEnum

```
</details>