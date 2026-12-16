

# Slot: last_revision_date 


_Date of the archive's most recent revision of the dataset (YYYY-MM-DD)_





URI: [lambda:last_revision_date](http://w3id.org/lambda/last_revision_date)
Alias: last_revision_date

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Dataset](Dataset.md) | Root container holding flat entity collections and association tables |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:last_revision_date |
| native | lambda:last_revision_date |
| exact | cdp:Dataset.last_modified_date |




## LinkML Source

<details>
```yaml
name: last_revision_date
description: Date of the archive's most recent revision of the dataset (YYYY-MM-DD)
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Dataset.last_modified_date
rank: 1000
alias: last_revision_date
owner: Dataset
domain_of:
- Dataset
range: string

```
</details>