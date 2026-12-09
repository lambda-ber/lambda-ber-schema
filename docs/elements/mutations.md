

# Slot: mutations 



URI: [lambda:mutations](http://w3id.org/lambda/mutations)
Alias: mutations

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AggregatedProteinView](AggregatedProteinView.md) | Aggregated view of all structural and functional data for a protein |  no  |
| [ProteinConstruct](ProteinConstruct.md) | Detailed information about a protein construct including cloning and sequence... |  no  |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information







## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:mutations |
| native | lambda:mutations |




## LinkML Source

<details>
```yaml
name: mutations
alias: mutations
domain_of:
- Sample
- ProteinConstruct
- AggregatedProteinView
range: string

```
</details>