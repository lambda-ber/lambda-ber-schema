

# Slot: resolution_shells 


_Statistics per resolution shell, as the data-reduction or scaling program reported them. The overall statistics stay on the run itself; a shell table adds the breakdown, of which the highest-resolution shell is the one most often quoted._





URI: [lambda:resolution_shells](http://w3id.org/lambda/resolution_shells)
Alias: resolution_shells

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |  no  |






## Properties

* Range: [ResolutionShell](ResolutionShell.md)

* Multivalued: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:resolution_shells |
| native | lambda:resolution_shells |




## LinkML Source

<details>
```yaml
name: resolution_shells
description: Statistics per resolution shell, as the data-reduction or scaling program
  reported them. The overall statistics stay on the run itself; a shell table adds
  the breakdown, of which the highest-resolution shell is the one most often quoted.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: resolution_shells
owner: WorkflowRun
domain_of:
- WorkflowRun
range: ResolutionShell
multivalued: true
inlined: true
inlined_as_list: true

```
</details>