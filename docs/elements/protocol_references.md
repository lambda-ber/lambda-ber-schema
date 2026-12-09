

# Slot: protocol_references 


_Where the protocol this preparation followed is published or hosted, as a DOI CURIE (doi:10.17504/protocols.io.n2bvj3dexlk5/v1 for a protocols.io protocol, doi:10.1038/nprot.2007.452 for a methods paper) or a URL (a lab wiki page, a facility SOP). protocol_description says what was done; this says where the authoritative version lives._





URI: [lambda:protocol_references](http://w3id.org/lambda/protocol_references)
Alias: protocol_references

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SamplePreparation](SamplePreparation.md) | A process that prepares a sample for imaging |  no  |






## Properties

* Range: [Uriorcurie](Uriorcurie.md)

* Multivalued: True




## Comments

* Prefer the DOI CURIE when one exists: protocols.io, Nature Protocols, STAR Protocols, Bio-protocol and MethodsX all issue DOIs, and a DOI outlives the URL it resolves to
* List each protocol the preparation followed, e.g. a protocols.io expression protocol and the methods paper it adapts. Record departures from a cited protocol in protocol_description

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:protocol_references |
| native | lambda:protocol_references |
| related | prov:hadPlan |




## LinkML Source

<details>
```yaml
name: protocol_references
description: Where the protocol this preparation followed is published or hosted,
  as a DOI CURIE (doi:10.17504/protocols.io.n2bvj3dexlk5/v1 for a protocols.io protocol,
  doi:10.1038/nprot.2007.452 for a methods paper) or a URL (a lab wiki page, a facility
  SOP). protocol_description says what was done; this says where the authoritative
  version lives.
comments:
- 'Prefer the DOI CURIE when one exists: protocols.io, Nature Protocols, STAR Protocols,
  Bio-protocol and MethodsX all issue DOIs, and a DOI outlives the URL it resolves
  to'
- List each protocol the preparation followed, e.g. a protocols.io expression protocol
  and the methods paper it adapts. Record departures from a cited protocol in protocol_description
from_schema: http://w3id.org/lambda/
related_mappings:
- prov:hadPlan
rank: 1000
alias: protocol_references
owner: SamplePreparation
domain_of:
- SamplePreparation
range: uriorcurie
multivalued: true

```
</details>