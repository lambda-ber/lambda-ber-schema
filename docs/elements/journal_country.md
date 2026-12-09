

# Slot: journal_country 


_Country of the journal's publisher, as the source records it_





URI: [lambda:journal_country](http://w3id.org/lambda/journal_country)
Alias: journal_country

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Publication](Publication.md) | A journal article, book chapter or preprint describing a study |  no  |






## Properties

* Range: [String](String.md)




## Comments

* This is where the journal is published, not where the authors work

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:journal_country |
| native | lambda:journal_country |




## LinkML Source

<details>
```yaml
name: journal_country
description: Country of the journal's publisher, as the source records it
comments:
- This is where the journal is published, not where the authors work
from_schema: http://w3id.org/lambda/
rank: 1000
alias: journal_country
owner: Publication
domain_of:
- Publication
range: string

```
</details>