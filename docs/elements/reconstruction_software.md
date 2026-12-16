

# Slot: reconstruction_software 


_Software used for reconstruction (e.g., IMOD, AreTomo)_





URI: [lambda:reconstruction_software](http://w3id.org/lambda/reconstruction_software)
Alias: reconstruction_software

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:reconstruction_software |
| native | lambda:reconstruction_software |
| exact | cdp:Tomogram.reconstruction_software |




## LinkML Source

<details>
```yaml
name: reconstruction_software
description: Software used for reconstruction (e.g., IMOD, AreTomo)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.reconstruction_software
rank: 1000
alias: reconstruction_software
owner: Tomogram
domain_of:
- Tomogram
range: string

```
</details>