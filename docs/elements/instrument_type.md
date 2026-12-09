

# Slot: instrument_type 


_Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields._





URI: [lambda:instrument_type](http://w3id.org/lambda/instrument_type)
Alias: instrument_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [NMRInstrument](NMRInstrument.md) | An NMR spectrometer |  no  |
| [SANSInstrument](SANSInstrument.md) | Small-angle neutron scattering (SANS) instrument specifications |  no  |
| [BeamlineInstrument](BeamlineInstrument.md) | Multi-technique synchrotron beamline that supports multiple experimental meth... |  no  |
| [XRayInstrument](XRayInstrument.md) | X-ray diffractometer or synchrotron beamline specifications |  no  |
| [SAXSInstrument](SAXSInstrument.md) | SAXS/WAXS instrument specifications |  no  |
| [Instrument](Instrument.md) | An instrument used to collect data |  no  |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |






## Properties

* Range: [String](String.md)




## Comments

* Write it whenever an instrument record uses fields of an Instrument subclass, e.g. `instrument_type: CryoEMInstrument` for an instrument with `cs` or `detector_model`. A record without it loads as a plain Instrument, and the Python loader then rejects the subclass fields.
* Code that builds an instrument object need not set it: the generated classes fill it in from the class.
* Defined here rather than as an Instrument attribute because LinkML's Python generator mishandles a type designator declared as an attribute: it emits a stray `unknown_instrument_type` assignment, and the RDF dumper then fails (linkml/linkml#2107, #3663; still present in linkml 1.12.1).
* The value is the class name, not a CURIE: a `uriorcurie` designator does not round-trip between the Pydantic and Python generators (linkml/linkml#3836).

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:instrument_type |
| native | lambda:instrument_type |




## LinkML Source

<details>
```yaml
name: instrument_type
description: 'Which Instrument class this record is: `Instrument` or the name of one
  of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses
  it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments)
  can carry the subclass''s fields.'
comments:
- 'Write it whenever an instrument record uses fields of an Instrument subclass, e.g.
  `instrument_type: CryoEMInstrument` for an instrument with `cs` or `detector_model`.
  A record without it loads as a plain Instrument, and the Python loader then rejects
  the subclass fields.'
- 'Code that builds an instrument object need not set it: the generated classes fill
  it in from the class.'
- 'Defined here rather than as an Instrument attribute because LinkML''s Python generator
  mishandles a type designator declared as an attribute: it emits a stray `unknown_instrument_type`
  assignment, and the RDF dumper then fails (linkml/linkml#2107, #3663; still present
  in linkml 1.12.1).'
- 'The value is the class name, not a CURIE: a `uriorcurie` designator does not round-trip
  between the Pydantic and Python generators (linkml/linkml#3836).'
from_schema: http://w3id.org/lambda/
rank: 1000
designates_type: true
alias: instrument_type
domain_of:
- Instrument
range: string

```
</details>