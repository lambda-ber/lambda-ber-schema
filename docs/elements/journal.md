

# Slot: journal 


_Full journal name_





URI: [lambda:journal](http://w3id.org/lambda/journal)
Alias: journal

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
| self | lambda:journal |
| native | lambda:journal |
| exact | mmCIF:_citation.journal_full |




## LinkML Source

<details>
```yaml
name: journal
description: Full journal name
from_schema: http://w3id.org/lambda/
exact_mappings:
- mmCIF:_citation.journal_full
rank: 1000
alias: journal
owner: Publication
domain_of:
- Publication
range: string

```
</details>