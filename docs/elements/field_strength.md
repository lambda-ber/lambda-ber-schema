

# Slot: field_strength 


_Magnetic field strength, as the proton frequency in MHz_





URI: [lambda:field_strength](http://w3id.org/lambda/field_strength)
Alias: field_strength

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [NMRInstrument](NMRInstrument.md) | An NMR spectrometer |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:field_strength |
| native | lambda:field_strength |
| exact | mmCIF:_pdbx_nmr_spectrometer.field_strength |




## LinkML Source

<details>
```yaml
name: field_strength
description: Magnetic field strength, as the proton frequency in MHz
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_pdbx_nmr_spectrometer.field_strength
rank: 1000
alias: field_strength
owner: NMRInstrument
domain_of:
- NMRInstrument
range: QuantityValue
inlined: true

```
</details>