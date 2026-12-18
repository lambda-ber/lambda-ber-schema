

# Class: Instrument 


_An instrument used to collect data_





URI: [lambda:Instrument](http://w3id.org/lambda/Instrument)





```mermaid
 classDiagram
    class Instrument
    click Instrument href "../Instrument/"
      NamedThing <|-- Instrument
        click NamedThing href "../NamedThing/"
      

      Instrument <|-- CryoEMInstrument
        click CryoEMInstrument href "../CryoEMInstrument/"
      Instrument <|-- XRayInstrument
        click XRayInstrument href "../XRayInstrument/"
      Instrument <|-- SANSInstrument
        click SANSInstrument href "../SANSInstrument/"
      Instrument <|-- NMRInstrument
        click NMRInstrument href "../NMRInstrument/"
      Instrument <|-- SAXSInstrument
        click SAXSInstrument href "../SAXSInstrument/"
      Instrument <|-- BeamlineInstrument
        click BeamlineInstrument href "../BeamlineInstrument/"
      

      Instrument : additional_metrics
        
          
    
        
        
        Instrument --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      Instrument : additional_properties
        
          
    
        
        
        Instrument --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      Instrument : beamline_id
        
      Instrument : current_status
        
          
    
        
        
        Instrument --> "0..1" InstrumentStatusEnum : current_status
        click InstrumentStatusEnum href "../InstrumentStatusEnum/"
    

        
      Instrument : description
        
      Instrument : facility_name
        
          
    
        
        
        Instrument --> "0..1" FacilityEnum : facility_name
        click FacilityEnum href "../FacilityEnum/"
    

        
      Instrument : facility_organization_id
        
          
    
        
        
        Instrument --> "0..1" Organization : facility_organization_id
        click Organization href "../Organization/"
    

        
      Instrument : facility_ror
        
      Instrument : id
        
      Instrument : installation_date
        
      Instrument : instrument_category
        
          
    
        
        
        Instrument --> "0..1" InstrumentCategoryEnum : instrument_category
        click InstrumentCategoryEnum href "../InstrumentCategoryEnum/"
    

        
      Instrument : instrument_code
        
      Instrument : instrument_registry_id
        
      Instrument : instrument_type
        
      Instrument : manufacturer
        
      Instrument : model
        
      Instrument : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Instrument**
        * [CryoEMInstrument](CryoEMInstrument.md)
        * [XRayInstrument](XRayInstrument.md)
        * [SANSInstrument](SANSInstrument.md)
        * [NMRInstrument](NMRInstrument.md)
        * [SAXSInstrument](SAXSInstrument.md)
        * [BeamlineInstrument](BeamlineInstrument.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [instrument_type](instrument_type.md) | 0..1 <br/> [String](String.md) | Which Instrument class this record is: `Instrument` or the name of one of its... | direct |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [instrument_code](instrument_code.md) | 1 <br/> [String](String.md) | Human-friendly facility or laboratory identifier for the instrument (e | direct |
| [instrument_registry_id](instrument_registry_id.md) | 0..1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[BeamlineEnum](BeamlineEnum.md) | Controlled-vocabulary identifier linking this instrument to its canonical ent... | direct |
| [instrument_category](instrument_category.md) | 0..1 <br/> [InstrumentCategoryEnum](InstrumentCategoryEnum.md) | Category distinguishing beamlines from laboratory equipment | direct |
| [facility_name](facility_name.md) | 0..1 <br/> [FacilityEnum](FacilityEnum.md) | Name of the research facility where the instrument is located | direct |
| [facility_ror](facility_ror.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | Research Organization Registry (ROR) identifier for the facility | direct |
| [facility_organization_id](facility_organization_id.md) | 0..1 <br/> [Organization](Organization.md) | The Organization that operates this instrument's facility | direct |
| [beamline_id](beamline_id.md) | 0..1 <br/> [String](String.md) | Beamline identifier at synchrotron/neutron facility | direct |
| [manufacturer](manufacturer.md) | 0..1 <br/> [String](String.md) | Instrument manufacturer | direct |
| [model](model.md) | 0..1 <br/> [String](String.md) | Instrument model | direct |
| [installation_date](installation_date.md) | 0..1 <br/> [String](String.md) | Date of instrument installation | direct |
| [current_status](current_status.md) | 0..1 <br/> [InstrumentStatusEnum](InstrumentStatusEnum.md) | Current operational status | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [instruments](instruments.md) | range | [Instrument](Instrument.md) |
| [ExperimentInstrumentAssociation](ExperimentInstrumentAssociation.md) | [instrument_id](instrument_id.md) | range | [Instrument](Instrument.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Instrument |
| native | lambda:Instrument |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Instrument
description: An instrument used to collect data
from_schema: http://w3id.org/lambda/
is_a: NamedThing
slots:
- instrument_type
- additional_metrics
- additional_properties
attributes:
  instrument_code:
    name: instrument_code
    description: Human-friendly facility or laboratory identifier for the instrument
      (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local
      reference and equipment tracking.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    required: true
  instrument_registry_id:
    name: instrument_registry_id
    description: Controlled-vocabulary identifier linking this instrument to its canonical
      entry in a registry enum appropriate to the instrument type. For beamlines,
      use a value from BeamlineEnum; additional instrument-type registries may be
      referenced here as they are introduced.
    comments:
    - Use this to link an instrument record to a known, validated registry entry,
      enabling schema-level validation against typos
    - instrument_code is a free-text local label; instrument_registry_id is the schema-level
      controlled identity
    - beamline_id captures the facility-local string ID (e.g., '19-ID'); instrument_registry_id
      captures the enum identity (e.g., APS_SBCCAT_19ID)
    - Distinct from the instrument_id foreign-key slot used in association tables,
      which references an Instrument object
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    any_of:
    - range: BeamlineEnum
  instrument_category:
    name: instrument_category
    description: Category distinguishing beamlines from laboratory equipment
    comments:
    - Use SYNCHROTRON_BEAMLINE for synchrotron beamlines
    - Use ELECTRON_MICROSCOPE for cryo-EM instruments
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: InstrumentCategoryEnum
  facility_name:
    name: facility_name
    description: Name of the research facility where the instrument is located
    comments:
    - Select from the standardized list of major synchrotron facilities
    - Leave empty for laboratory-based instruments
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: FacilityEnum
  facility_ror:
    name: facility_ror
    description: Research Organization Registry (ROR) identifier for the facility
    comments:
    - Persistent identifier for the facility organization
    - 'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National Laboratory)'
    - Retained for sources that publish only a ROR. Where the facility is described
      as an entity, prefer facility_organization_id, which reaches its parent institution,
      type and location rather than just its identifier.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: uriorcurie
    pattern: ^https://ror\.org/\w+$
  facility_organization_id:
    name: facility_organization_id
    description: The Organization that operates this instrument's facility. An instrument
      sits at exactly one facility, so this is a direct reference rather than an association
      table - the same shape as Sample.parent_sample_id.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: Organization
  beamline_id:
    name: beamline_id
    description: Beamline identifier at synchrotron/neutron facility
    comments:
    - Use facility-specific naming convention
    - 'Examples: ''12.3.1'' (ALS), ''17-ID-1'' (NSLS-II), ''I04'' (Diamond)'
    - For a validated controlled-vocabulary identity, also set instrument_registry_id
      (e.g., APS_SBCCAT_19ID)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.pdbx_synchrotron_beamline
    - nsls2:Beamline
    - ispyb:BLSession.beamLineName
    rank: 1000
    domain_of:
    - Instrument
    range: string
  manufacturer:
    name: manufacturer
    description: Instrument manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
  model:
    name: model
    description: Instrument model
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
  installation_date:
    name: installation_date
    description: Date of instrument installation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: string
  current_status:
    name: current_status
    description: Current operational status
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Instrument
    range: InstrumentStatusEnum

```
</details>

### Induced

<details>
```yaml
name: Instrument
description: An instrument used to collect data
from_schema: http://w3id.org/lambda/
is_a: NamedThing
attributes:
  instrument_code:
    name: instrument_code
    description: Human-friendly facility or laboratory identifier for the instrument
      (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local
      reference and equipment tracking.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: instrument_code
    owner: Instrument
    domain_of:
    - Instrument
    range: string
    required: true
  instrument_registry_id:
    name: instrument_registry_id
    description: Controlled-vocabulary identifier linking this instrument to its canonical
      entry in a registry enum appropriate to the instrument type. For beamlines,
      use a value from BeamlineEnum; additional instrument-type registries may be
      referenced here as they are introduced.
    comments:
    - Use this to link an instrument record to a known, validated registry entry,
      enabling schema-level validation against typos
    - instrument_code is a free-text local label; instrument_registry_id is the schema-level
      controlled identity
    - beamline_id captures the facility-local string ID (e.g., '19-ID'); instrument_registry_id
      captures the enum identity (e.g., APS_SBCCAT_19ID)
    - Distinct from the instrument_id foreign-key slot used in association tables,
      which references an Instrument object
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: instrument_registry_id
    owner: Instrument
    domain_of:
    - Instrument
    range: string
    any_of:
    - range: BeamlineEnum
  instrument_category:
    name: instrument_category
    description: Category distinguishing beamlines from laboratory equipment
    comments:
    - Use SYNCHROTRON_BEAMLINE for synchrotron beamlines
    - Use ELECTRON_MICROSCOPE for cryo-EM instruments
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: instrument_category
    owner: Instrument
    domain_of:
    - Instrument
    range: InstrumentCategoryEnum
  facility_name:
    name: facility_name
    description: Name of the research facility where the instrument is located
    comments:
    - Select from the standardized list of major synchrotron facilities
    - Leave empty for laboratory-based instruments
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: facility_name
    owner: Instrument
    domain_of:
    - Instrument
    range: FacilityEnum
  facility_ror:
    name: facility_ror
    description: Research Organization Registry (ROR) identifier for the facility
    comments:
    - Persistent identifier for the facility organization
    - 'Example: https://ror.org/02jbv0t02 (Lawrence Berkeley National Laboratory)'
    - Retained for sources that publish only a ROR. Where the facility is described
      as an entity, prefer facility_organization_id, which reaches its parent institution,
      type and location rather than just its identifier.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: facility_ror
    owner: Instrument
    domain_of:
    - Instrument
    range: uriorcurie
    pattern: ^https://ror\.org/\w+$
  facility_organization_id:
    name: facility_organization_id
    description: The Organization that operates this instrument's facility. An instrument
      sits at exactly one facility, so this is a direct reference rather than an association
      table - the same shape as Sample.parent_sample_id.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: facility_organization_id
    owner: Instrument
    domain_of:
    - Instrument
    range: Organization
  beamline_id:
    name: beamline_id
    description: Beamline identifier at synchrotron/neutron facility
    comments:
    - Use facility-specific naming convention
    - 'Examples: ''12.3.1'' (ALS), ''17-ID-1'' (NSLS-II), ''I04'' (Diamond)'
    - For a validated controlled-vocabulary identity, also set instrument_registry_id
      (e.g., APS_SBCCAT_19ID)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.pdbx_synchrotron_beamline
    - nsls2:Beamline
    - ispyb:BLSession.beamLineName
    rank: 1000
    alias: beamline_id
    owner: Instrument
    domain_of:
    - Instrument
    range: string
  manufacturer:
    name: manufacturer
    description: Instrument manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: manufacturer
    owner: Instrument
    domain_of:
    - Instrument
    range: string
  model:
    name: model
    description: Instrument model
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: model
    owner: Instrument
    domain_of:
    - Instrument
    range: string
  installation_date:
    name: installation_date
    description: Date of instrument installation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: installation_date
    owner: Instrument
    domain_of:
    - Instrument
    range: string
  current_status:
    name: current_status
    description: Current operational status
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: current_status
    owner: Instrument
    domain_of:
    - Instrument
    range: InstrumentStatusEnum
  instrument_type:
    name: instrument_type
    description: 'Which Instrument class this record is: `Instrument` or the name
      of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader
      uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments)
      can carry the subclass''s fields.'
    comments:
    - 'Write it whenever an instrument record uses fields of an Instrument subclass,
      e.g. `instrument_type: CryoEMInstrument` for an instrument with `cs` or `detector_model`.
      A record without it loads as a plain Instrument, and the Python loader then
      rejects the subclass fields.'
    - 'Code that builds an instrument object need not set it: the generated classes
      fill it in from the class.'
    - 'Defined here rather than as an Instrument attribute because LinkML''s Python
      generator mishandles a type designator declared as an attribute: it emits a
      stray `unknown_instrument_type` assignment, and the RDF dumper then fails (linkml/linkml#2107,
      #3663; still present in linkml 1.12.1).'
    - 'The value is the class name, not a CURIE: a `uriorcurie` designator does not
      round-trip between the Pydantic and Python generators (linkml/linkml#3836).'
    from_schema: http://w3id.org/lambda/
    rank: 1000
    designates_type: true
    alias: instrument_type
    owner: Instrument
    domain_of:
    - Instrument
    range: string
  additional_metrics:
    name: additional_metrics
    description: Numeric values the source reports that have no named slot on this
      class, each a QuantityValue whose attribute names the source item it came from
      (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts
      a value here only after checking that no named slot fits; a value that recurs
      across sources should get a named slot instead.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: additional_metrics
    owner: Instrument
    domain_of:
    - Sample
    - Protein
    - ProteinConstruct
    - NucleicAcid
    - SmallMolecule
    - SampleComponent
    - SamplePreparation
    - Instrument
    - ExperimentRun
    - WorkflowRun
    - TiltSeries
    - TiltSeriesAlignment
    - Tomogram
    - SpatialAnnotation
    - ResolutionShell
    range: QuantityValue
    multivalued: true
    inlined: true
    inlined_as_list: true
  additional_properties:
    name: additional_properties
    description: Text values the source reports that have no named slot on this class,
      each a TextValue whose attribute names the source item it came from. The same
      rule as additional_metrics applies.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: additional_properties
    owner: Instrument
    domain_of:
    - Sample
    - Protein
    - ProteinConstruct
    - NucleicAcid
    - SmallMolecule
    - SampleComponent
    - SamplePreparation
    - Instrument
    - ExperimentRun
    - WorkflowRun
    - TiltSeries
    - TiltSeriesAlignment
    - Tomogram
    - SpatialAnnotation
    range: TextValue
    multivalued: true
    inlined: true
    inlined_as_list: true
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: Instrument
    domain_of:
    - NamedThing
    - Attribute
    range: uriorcurie
    required: true
  title:
    name: title
    description: A human-readable name or title for this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    slot_uri: dcterms:title
    alias: title
    owner: Instrument
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Instrument
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>