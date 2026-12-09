

# Slot: n_unique 


_Number of unique reflections in the shell_





URI: [lambda:n_unique](http://w3id.org/lambda/n_unique)
Alias: n_unique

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
| self | lambda:n_unique |
| native | lambda:n_unique |
| exact | mmCIF:_reflns_shell.number_unique_obs |




## LinkML Source

<details>
```yaml
name: n_unique
description: Number of unique reflections in the shell
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_reflns_shell.number_unique_obs
rank: 1000
alias: n_unique
owner: ResolutionShell
domain_of:
- ResolutionShell
range: QuantityValue
inlined: true

```
</details>