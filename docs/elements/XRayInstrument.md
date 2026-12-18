

# Class: XRayInstrument 


_X-ray diffractometer or synchrotron beamline specifications_





URI: [lambda:XRayInstrument](http://w3id.org/lambda/XRayInstrument)





```mermaid
 classDiagram
    class XRayInstrument
    click XRayInstrument href "../XRayInstrument/"
      Instrument <|-- XRayInstrument
        click Instrument href "../Instrument/"
      
      XRayInstrument : additional_metrics
        
          
    
        
        
        XRayInstrument --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : additional_properties
        
          
    
        
        
        XRayInstrument --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      XRayInstrument : beam_size_max
        
          
    
        
        
        XRayInstrument --> "0..1" QuantityValue : beam_size_max
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : beam_size_min
        
          
    
        
        
        XRayInstrument --> "0..1" QuantityValue : beam_size_min
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : beamline_id
        
      XRayInstrument : crystal_cooling_capability
        
      XRayInstrument : current_status
        
          
    
        
        
        XRayInstrument --> "0..1" InstrumentStatusEnum : current_status
        click InstrumentStatusEnum href "../InstrumentStatusEnum/"
    

        
      XRayInstrument : description
        
      XRayInstrument : detector_manufacturer
        
      XRayInstrument : detector_model
        
      XRayInstrument : detector_technology
        
          
    
        
        
        XRayInstrument --> "0..1" DetectorTechnologyEnum : detector_technology
        click DetectorTechnologyEnum href "../DetectorTechnologyEnum/"
    

        
      XRayInstrument : energy_max
        
          
    
        
        
        XRayInstrument --> "0..1" QuantityValue : energy_max
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : energy_min
        
          
    
        
        
        XRayInstrument --> "0..1" QuantityValue : energy_min
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : facility_name
        
          
    
        
        
        XRayInstrument --> "0..1" FacilityEnum : facility_name
        click FacilityEnum href "../FacilityEnum/"
    

        
      XRayInstrument : facility_organization_id
        
          
    
        
        
        XRayInstrument --> "0..1" Organization : facility_organization_id
        click Organization href "../Organization/"
    

        
      XRayInstrument : facility_ror
        
      XRayInstrument : flux_density
        
          
    
        
        
        XRayInstrument --> "0..1" QuantityValue : flux_density
        click QuantityValue href "../QuantityValue/"
    

        
      XRayInstrument : goniometer_type
        
      XRayInstrument : id
        
      XRayInstrument : installation_date
        
      XRayInstrument : instrument_category
        
          
    
        
        
        XRayInstrument --> "0..1" InstrumentCategoryEnum : instrument_category
        click InstrumentCategoryEnum href "../InstrumentCategoryEnum/"
    

        
      XRayInstrument : instrument_code
        
      XRayInstrument : instrument_registry_id
        
      XRayInstrument : instrument_type
        
      XRayInstrument : manufacturer
        
      XRayInstrument : model
        
      XRayInstrument : monochromator_type
        
      XRayInstrument : source_type
        
          
    
        
        
        XRayInstrument --> "0..1" XRaySourceTypeEnum : source_type
        click XRaySourceTypeEnum href "../XRaySourceTypeEnum/"
    

        
      XRayInstrument : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Instrument](Instrument.md)
        * **XRayInstrument**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [source_type](source_type.md) | 0..1 <br/> [XRaySourceTypeEnum](XRaySourceTypeEnum.md) | Type of X-ray source | direct |
| [detector_technology](detector_technology.md) | 0..1 <br/> [DetectorTechnologyEnum](DetectorTechnologyEnum.md) | Generic detector technology type | direct |
| [detector_manufacturer](detector_manufacturer.md) | 0..1 <br/> [String](String.md) | Detector manufacturer (e | direct |
| [detector_model](detector_model.md) | 0..1 <br/> [String](String.md) | Detector model (e | direct |
| [energy_min](energy_min.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Minimum X-ray energy in keV | direct |
| [energy_max](energy_max.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Maximum X-ray energy in keV | direct |
| [beam_size_min](beam_size_min.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Minimum beam size in micrometers | direct |
| [beam_size_max](beam_size_max.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Maximum beam size in micrometers | direct |
| [flux_density](flux_density.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Photon flux density in photons/s/mm² | direct |
| [monochromator_type](monochromator_type.md) | 0..1 <br/> [String](String.md) | Type of monochromator | direct |
| [goniometer_type](goniometer_type.md) | 0..1 <br/> [String](String.md) | Type of goniometer | direct |
| [crystal_cooling_capability](crystal_cooling_capability.md) | 0..1 <br/> [Boolean](Boolean.md) | Crystal cooling system available | direct |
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
| self | lambda:XRayInstrument |
| native | lambda:XRayInstrument |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: XRayInstrument
description: X-ray diffractometer or synchrotron beamline specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  source_type:
    name: source_type
    description: Type of X-ray source
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.source
    rank: 1000
    domain_of:
    - XRayInstrument
    - SANSSource
    - BeamlineInstrument
    - XRFImage
    range: XRaySourceTypeEnum
  detector_technology:
    name: detector_technology
    description: Generic detector technology type
    comments:
    - Use this for technology classification (e.g., hybrid_photon_counting, ccd)
    - See detector_manufacturer and detector_model for specific equipment details
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Detector
    - mmCIF:_diffrn_detector.type
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: DetectorTechnologyEnum
  detector_manufacturer:
    name: detector_manufacturer
    description: Detector manufacturer (e.g., Dectris, Bruker, Rigaku, Rayonix)
    comments:
    - 'Examples: Dectris, Bruker, Rigaku, Rayonix, ADSC, MAR Research'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_detector.detector
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    range: string
  detector_model:
    name: detector_model
    description: Detector model (e.g., EIGER2 X 16M, PILATUS3 X 6M, PHOTON III)
    comments:
    - 'Examples: EIGER2 X 16M, PILATUS3 X 6M, PHOTON III, HyPix-6000HE'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_detector.pdbx_detector_model
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: string
  energy_min:
    name: energy_min
    description: Minimum X-ray energy in keV
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  energy_max:
    name: energy_max
    description: Maximum X-ray energy in keV
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  beam_size_min:
    name: beam_size_min
    description: Minimum beam size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  beam_size_max:
    name: beam_size_max
    description: Maximum beam size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  flux_density:
    name: flux_density
    description: Photon flux density in photons/s/mm²
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.pdbx_flux
    rank: 1000
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  monochromator_type:
    name: monochromator_type
    description: Type of monochromator
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.monochromator
    rank: 1000
    domain_of:
    - XRayInstrument
  goniometer_type:
    name: goniometer_type
    description: Type of goniometer
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_measurement.device
    rank: 1000
    domain_of:
    - XRayInstrument
  crystal_cooling_capability:
    name: crystal_cooling_capability
    description: Crystal cooling system available
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayInstrument
    range: boolean

```
</details>

### Induced

<details>
```yaml
name: XRayInstrument
description: X-ray diffractometer or synchrotron beamline specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  source_type:
    name: source_type
    description: Type of X-ray source
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.source
    rank: 1000
    alias: source_type
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    - SANSSource
    - BeamlineInstrument
    - XRFImage
    range: XRaySourceTypeEnum
  detector_technology:
    name: detector_technology
    description: Generic detector technology type
    comments:
    - Use this for technology classification (e.g., hybrid_photon_counting, ccd)
    - See detector_manufacturer and detector_model for specific equipment details
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Detector
    - mmCIF:_diffrn_detector.type
    alias: detector_technology
    owner: XRayInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: DetectorTechnologyEnum
  detector_manufacturer:
    name: detector_manufacturer
    description: Detector manufacturer (e.g., Dectris, Bruker, Rigaku, Rayonix)
    comments:
    - 'Examples: Dectris, Bruker, Rigaku, Rayonix, ADSC, MAR Research'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_detector.detector
    alias: detector_manufacturer
    owner: XRayInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    range: string
  detector_model:
    name: detector_model
    description: Detector model (e.g., EIGER2 X 16M, PILATUS3 X 6M, PHOTON III)
    comments:
    - 'Examples: EIGER2 X 16M, PILATUS3 X 6M, PHOTON III, HyPix-6000HE'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_detector.pdbx_detector_model
    alias: detector_model
    owner: XRayInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: string
  energy_min:
    name: energy_min
    description: Minimum X-ray energy in keV
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: energy_min
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  energy_max:
    name: energy_max
    description: Maximum X-ray energy in keV
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: energy_max
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    - BeamlineInstrument
    range: QuantityValue
    inlined: true
  beam_size_min:
    name: beam_size_min
    description: Minimum beam size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: beam_size_min
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  beam_size_max:
    name: beam_size_max
    description: Maximum beam size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: beam_size_max
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  flux_density:
    name: flux_density
    description: Photon flux density in photons/s/mm²
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.pdbx_flux
    rank: 1000
    alias: flux_density
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: QuantityValue
    inlined: true
  monochromator_type:
    name: monochromator_type
    description: Type of monochromator
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_source.monochromator
    rank: 1000
    alias: monochromator_type
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: string
  goniometer_type:
    name: goniometer_type
    description: Type of goniometer
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_diffrn_measurement.device
    rank: 1000
    alias: goniometer_type
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: string
  crystal_cooling_capability:
    name: crystal_cooling_capability
    description: Crystal cooling system available
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: crystal_cooling_capability
    owner: XRayInstrument
    domain_of:
    - XRayInstrument
    range: boolean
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
    domain_of:
    - Instrument
    range: string
  manufacturer:
    name: manufacturer
    description: Instrument manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: manufacturer
    owner: XRayInstrument
    domain_of:
    - Instrument
    range: string
  model:
    name: model
    description: Instrument model
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: model
    owner: XRayInstrument
    domain_of:
    - Instrument
    range: string
  installation_date:
    name: installation_date
    description: Date of instrument installation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: installation_date
    owner: XRayInstrument
    domain_of:
    - Instrument
    range: string
  current_status:
    name: current_status
    description: Current operational status
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: current_status
    owner: XRayInstrument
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
    owner: XRayInstrument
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
    owner: XRayInstrument
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: XRayInstrument
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>