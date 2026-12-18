

# Slot: deposition_date 


_Date the dataset was first deposited with the archive it was loaded from (YYYY-MM-DD)_





URI: [lambda:deposition_date](http://w3id.org/lambda/deposition_date)
Alias: deposition_date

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
| self | lambda:deposition_date |
| native | lambda:deposition_date |
| exact | mmCIF:_pdbx_database_status.recvd_initial_deposition_date, cdp:Dataset.deposition_date |




## LinkML Source

<details>
```yaml
name: deposition_date
description: Date the dataset was first deposited with the archive it was loaded from
  (YYYY-MM-DD)
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_pdbx_database_status.recvd_initial_deposition_date
- cdp:Dataset.deposition_date
rank: 1000
alias: deposition_date
owner: Dataset
domain_of:
- Dataset
range: string

```
</details>