

# Slot: journal_abbreviation 


_Journal abbreviation as the source gives it ('Cell Res.')_





URI: [lambda:journal_abbreviation](http://w3id.org/lambda/journal_abbreviation)
Alias: journal_abbreviation

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Publication](Publication.md) | A journal article, book chapter or preprint describing a study |  no  |






## Properties

* Range: [String](String.md)




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:journal_abbreviation |
| native | lambda:journal_abbreviation |
| exact | mmCIF:_citation.journal_abbrev |




## LinkML Source

<details>
```yaml
name: journal_abbreviation
description: Journal abbreviation as the source gives it ('Cell Res.')
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_citation.journal_abbrev
rank: 1000
alias: journal_abbreviation
owner: Publication
domain_of:
- Publication
range: string

```
</details>