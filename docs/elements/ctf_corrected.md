

# Slot: ctf_corrected 


_Whether the tomogram was corrected for the contrast transfer function_





URI: [lambda:ctf_corrected](http://w3id.org/lambda/ctf_corrected)
Alias: ctf_corrected

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |






## Properties

* Range: [Boolean](Boolean.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:ctf_corrected |
| native | lambda:ctf_corrected |
| exact | cdp:Tomogram.ctf_corrected |




## LinkML Source

<details>
```yaml
name: ctf_corrected
description: Whether the tomogram was corrected for the contrast transfer function
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram.ctf_corrected
rank: 1000
alias: ctf_corrected
owner: Tomogram
domain_of:
- Tomogram
range: boolean

```
</details>