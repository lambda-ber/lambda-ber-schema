

# Class: SANSInstrument 


_Small-angle neutron scattering (SANS) instrument specifications_





URI: [lambda:SANSInstrument](http://w3id.org/lambda/SANSInstrument)





```mermaid
 classDiagram
    class SANSInstrument
    click SANSInstrument href "../SANSInstrument/"
      Instrument <|-- SANSInstrument
        click Instrument href "../Instrument/"
      
      SANSInstrument : additional_metrics
        
          
    
        
        
        SANSInstrument --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      SANSInstrument : additional_properties
        
          
    
        
        
        SANSInstrument --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      SANSInstrument : beamline_id
        
      SANSInstrument : configuration
        
          
    
        
        
        SANSInstrument --> "0..1" SANSConfiguration : configuration
        click SANSConfiguration href "../SANSConfiguration/"
    

        
      SANSInstrument : current_status
        
          
    
        
        
        SANSInstrument --> "0..1" InstrumentStatusEnum : current_status
        click InstrumentStatusEnum href "../InstrumentStatusEnum/"
    

        
      SANSInstrument : description
        
      SANSInstrument : detectors
        
          
    
        
        
        SANSInstrument --> "*" SANSDetector : detectors
        click SANSDetector href "../SANSDetector/"
    

        
      SANSInstrument : environment
        
      SANSInstrument : facility_name
        
          
    
        
        
        SANSInstrument --> "0..1" FacilityEnum : facility_name
        click FacilityEnum href "../FacilityEnum/"
    

        
      SANSInstrument : facility_organization_id
        
          
    
        
        
        SANSInstrument --> "0..1" Organization : facility_organization_id
        click Organization href "../Organization/"
    

        
      SANSInstrument : facility_ror
        
      SANSInstrument : id
        
      SANSInstrument : installation_date
        
      SANSInstrument : instrument_category
        
          
    
        
        
        SANSInstrument --> "0..1" InstrumentCategoryEnum : instrument_category
        click InstrumentCategoryEnum href "../InstrumentCategoryEnum/"
    

        
      SANSInstrument : instrument_code
        
      SANSInstrument : instrument_registry_id
        
      SANSInstrument : instrument_type
        
      SANSInstrument : manufacturer
        
      SANSInstrument : model
        
      SANSInstrument : q_range_max
        
          
    
        
        
        SANSInstrument --> "0..1" QuantityValue : q_range_max
        click QuantityValue href "../QuantityValue/"
    

        
      SANSInstrument : q_range_min
        
          
    
        
        
        SANSInstrument --> "0..1" QuantityValue : q_range_min
        click QuantityValue href "../QuantityValue/"
    

        
      SANSInstrument : source
        
          
    
        
        
        SANSInstrument --> "0..1" SANSSource : source
        click SANSSource href "../SANSSource/"
    

        
      SANSInstrument : technique
        
          
    
        
        
        SANSInstrument --> "0..1" TechniqueEnum : technique
        click TechniqueEnum href "../TechniqueEnum/"
    

        
      SANSInstrument : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Instrument](Instrument.md)
        * **SANSInstrument**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [technique](technique.md) | 0..1 <br/> [TechniqueEnum](TechniqueEnum.md) | Primary technique (should always be sans for this class) | direct |
| [q_range_min](q_range_min.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Minimum q value in inverse Angstroms | direct |
| [q_range_max](q_range_max.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Maximum q value in inverse Angstroms | direct |
| [detectors](detectors.md) | * <br/> [SANSDetector](SANSDetector.md) | List of detectors associated with the instrument | direct |
| [source](source.md) | 0..1 <br/> [SANSSource](SANSSource.md) | Source parameters for the instrument | direct |
| [configuration](configuration.md) | 0..1 <br/> [SANSConfiguration](SANSConfiguration.md) | Optical/mechanical configuration details | direct |
| [environment](environment.md) | 0..1 <br/> [String](String.md) | Textual description of environmental conditions | direct |
| [instrument_type](instrument_type.md) | 0..1 <br/> [String](String.md) | Which Instrument class this record is: `Instrument` or the name of one of its... | [Instrument](Instrument.md) |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | [Instrument](Instrument.md) |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | [Instrument](Instrument.md) |
| [instrument_code](instrument_code.md) | 1 <br/> [String](String.md) | Human-friendly facility or laboratory identifier for the instrument (e | [Instrument](Instrument.md) |
| [instrument_registry_id](instrument_registry_id.md) | 0..1 <br/> [String](String.md)&nbsp;or&nbsp;<br />[BeamlineEnum](BeamlineEnum.md) | Controlled-vocabulary identifier linking this instrument to its canonical ent... | [Instrument](Instrument.md) |
| [instrument_category](instrument_category.md) | 0..1 <br/> [InstrumentCategoryEnum](InstrumentCategoryEnum.md) | Category distinguishing beamlines from laboratory equipment | [Instrument](Instrument.md) |
| [facility_name](facility_name.md) | 0..1 <br/> [FacilityEnum](FacilityEnum.md) | Name of the research facility where the instrument is located | [Instrument](Instrument.md) |
| [facility_ror](facility_ror.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | Research Organization Registry (ROR) identifier for the facility | [Instrument](Instrument.md) |
| [facility_organization_id](facility_organization_id.md) | 0..1 <br/> [Organization](Organization.md) | The Organization that operates this instrument's facility | [Instrument](Instrument.md) |
| [beamline_id](beamline_id.md) | 0..1 <br/> [String](String.md) | Beamline identifier at synchrotron/neutron facility | [Instrument](Instrument.md) |
| [manufacturer](manufacturer.md) | 0..1 <br/> [String](String.md) | Instrument manufacturer | [Instrument](Instrument.md) |
| [model](model.md) | 0..1 <br/> [String](String.md) | Instrument model | [Instrument](Instrument.md) |
| [installation_date](installation_date.md) | 0..1 <br/> [String](String.md) | Date of instrument installation | [Instrument](Instrument.md) |
| [current_status](current_status.md) | 0..1 <br/> [InstrumentStatusEnum](InstrumentStatusEnum.md) | Current operational status | [Instrument](Instrument.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |










## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:SANSInstrument |
| native | lambda:SANSInstrument |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SANSInstrument
description: Small-angle neutron scattering (SANS) instrument specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  technique:
    name: technique
    description: Primary technique (should always be sans for this class)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    ifabsent: string(sans)
    domain_of:
    - SANSInstrument
    - ExperimentRun
    range: TechniqueEnum
  q_range_min:
    name: q_range_min
    description: Minimum q value in inverse Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    - SAXSInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  q_range_max:
    name: q_range_max
    description: Maximum q value in inverse Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    - SAXSInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  detectors:
    name: detectors
    description: List of detectors associated with the instrument
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    range: SANSDetector
    multivalued: true
    inlined: true
    inlined_as_list: true
  source:
    name: source
    description: Source parameters for the instrument
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    range: SANSSource
  configuration:
    name: configuration
    description: Optical/mechanical configuration details
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    range: SANSConfiguration
  environment:
    name: environment
    description: Textual description of environmental conditions
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SANSInstrument
    range: string

```
</details>

### Induced

<details>
```yaml
name: SANSInstrument
description: Small-angle neutron scattering (SANS) instrument specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  technique:
    name: technique
    description: Primary technique (should always be sans for this class)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    ifabsent: string(sans)
    alias: technique
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    - ExperimentRun
    range: TechniqueEnum
  q_range_min:
    name: q_range_min
    description: Minimum q value in inverse Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: q_range_min
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    - SAXSInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  q_range_max:
    name: q_range_max
    description: Maximum q value in inverse Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: q_range_max
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    - SAXSInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  detectors:
    name: detectors
    description: List of detectors associated with the instrument
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: detectors
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    range: SANSDetector
    multivalued: true
    inlined: true
    inlined_as_list: true
  source:
    name: source
    description: Source parameters for the instrument
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: source
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    range: SANSSource
  configuration:
    name: configuration
    description: Optical/mechanical configuration details
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: configuration
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    range: SANSConfiguration
  environment:
    name: environment
    description: Textual description of environmental conditions
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: environment
    owner: SANSInstrument
    domain_of:
    - SANSInstrument
    range: string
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
  instrument_code:
    name: instrument_code
    description: Human-friendly facility or laboratory identifier for the instrument
      (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local
      reference and equipment tracking.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: instrument_code
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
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
    owner: SANSInstrument
    domain_of:
    - Instrument
    range: string
  manufacturer:
    name: manufacturer
    description: Instrument manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: manufacturer
    owner: SANSInstrument
    domain_of:
    - Instrument
    range: string
  model:
    name: model
    description: Instrument model
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: model
    owner: SANSInstrument
    domain_of:
    - Instrument
    range: string
  installation_date:
    name: installation_date
    description: Date of instrument installation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: installation_date
    owner: SANSInstrument
    domain_of:
    - Instrument
    range: string
  current_status:
    name: current_status
    description: Current operational status
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: current_status
    owner: SANSInstrument
    domain_of:
    - Instrument
    range: InstrumentStatusEnum
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: SANSInstrument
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
    owner: SANSInstrument
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: SANSInstrument
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>