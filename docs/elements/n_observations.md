

# Slot: n_observations 


_Number of observations in the shell before merging_





URI: [lambda:n_observations](http://w3id.org/lambda/n_observations)
Alias: n_observations

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ResolutionShell](ResolutionShell.md) | Data statistics within one resolution shell |  no  |






## Properties

* Range: [QuantityValue](QuantityValue.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:n_observations |
| native | lambda:n_observations |
| exact | mmCIF:_reflns_shell.number_measured_obs |




## LinkML Source

<details>
```yaml
name: n_observations
description: Number of observations in the shell before merging
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_reflns_shell.number_measured_obs
rank: 1000
alias: n_observations
owner: ResolutionShell
domain_of:
- ResolutionShell
range: QuantityValue
inlined: true

```
</details>