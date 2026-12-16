

# Class: CryoEMInstrument 


_Cryo-EM microscope specifications_





URI: [lambda:CryoEMInstrument](http://w3id.org/lambda/CryoEMInstrument)





```mermaid
 classDiagram
    class CryoEMInstrument
    click CryoEMInstrument href "../CryoEMInstrument/"
      Instrument <|-- CryoEMInstrument
        click Instrument href "../Instrument/"
      
      CryoEMInstrument : accelerating_voltage
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : accelerating_voltage
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : additional_metrics
        
          
    
        
        
        CryoEMInstrument --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : additional_properties
        
          
    
        
        
        CryoEMInstrument --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      CryoEMInstrument : autoloader_capacity
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : autoloader_capacity
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : beamline_id
        
      CryoEMInstrument : c2_aperture
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : c2_aperture
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : cs
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : cs
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : cs_corrector
        
      CryoEMInstrument : current_status
        
          
    
        
        
        CryoEMInstrument --> "0..1" InstrumentStatusEnum : current_status
        click InstrumentStatusEnum href "../InstrumentStatusEnum/"
    

        
      CryoEMInstrument : description
        
      CryoEMInstrument : detector_dimensions
        
      CryoEMInstrument : detector_manufacturer
        
      CryoEMInstrument : detector_mode
        
          
    
        
        
        CryoEMInstrument --> "0..1" DetectorModeEnum : detector_mode
        click DetectorModeEnum href "../DetectorModeEnum/"
    

        
      CryoEMInstrument : detector_model
        
      CryoEMInstrument : detector_position
        
      CryoEMInstrument : detector_technology
        
          
    
        
        
        CryoEMInstrument --> "0..1" DetectorTechnologyEnum : detector_technology
        click DetectorTechnologyEnum href "../DetectorTechnologyEnum/"
    

        
      CryoEMInstrument : electron_source
        
      CryoEMInstrument : energy_filter_make
        
      CryoEMInstrument : energy_filter_model
        
      CryoEMInstrument : energy_filter_present
        
      CryoEMInstrument : energy_filter_slit_width
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : energy_filter_slit_width
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : facility_name
        
          
    
        
        
        CryoEMInstrument --> "0..1" FacilityEnum : facility_name
        click FacilityEnum href "../FacilityEnum/"
    

        
      CryoEMInstrument : facility_organization_id
        
          
    
        
        
        CryoEMInstrument --> "0..1" Organization : facility_organization_id
        click Organization href "../Organization/"
    

        
      CryoEMInstrument : facility_ror
        
      CryoEMInstrument : gunlens
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : gunlens
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : id
        
      CryoEMInstrument : illumination_mode
        
      CryoEMInstrument : imaging_mode
        
          
    
        
        
        CryoEMInstrument --> "0..1" ImagingModeEnum : imaging_mode
        click ImagingModeEnum href "../ImagingModeEnum/"
    

        
      CryoEMInstrument : installation_date
        
      CryoEMInstrument : instrument_category
        
          
    
        
        
        CryoEMInstrument --> "0..1" InstrumentCategoryEnum : instrument_category
        click InstrumentCategoryEnum href "../InstrumentCategoryEnum/"
    

        
      CryoEMInstrument : instrument_code
        
      CryoEMInstrument : instrument_registry_id
        
      CryoEMInstrument : instrument_type
        
      CryoEMInstrument : manufacturer
        
      CryoEMInstrument : microscope_software
        
      CryoEMInstrument : microscope_software_version
        
      CryoEMInstrument : model
        
      CryoEMInstrument : objective_aperture
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : objective_aperture
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : phase_plate
        
      CryoEMInstrument : phase_plate_type
        
      CryoEMInstrument : pixel_size_physical
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : pixel_size_physical
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : pixel_size_physical_um
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : pixel_size_physical_um
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : specimen_holder_model
        
      CryoEMInstrument : spotsize
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : spotsize
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : tem_beam_diameter
        
          
    
        
        
        CryoEMInstrument --> "0..1" QuantityValue : tem_beam_diameter
        click QuantityValue href "../QuantityValue/"
    

        
      CryoEMInstrument : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Instrument](Instrument.md)
        * **CryoEMInstrument**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [accelerating_voltage](accelerating_voltage.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Accelerating voltage in kV | direct |
| [cs_corrector](cs_corrector.md) | 0..1 <br/> [Boolean](Boolean.md) | Spherical aberration corrector present | direct |
| [phase_plate](phase_plate.md) | 0..1 <br/> [Boolean](Boolean.md) | Phase plate available | direct |
| [detector_technology](detector_technology.md) | 0..1 <br/> [DetectorTechnologyEnum](DetectorTechnologyEnum.md) | Generic detector technology type | direct |
| [detector_manufacturer](detector_manufacturer.md) | 0..1 <br/> [String](String.md) | Detector manufacturer (e | direct |
| [detector_model](detector_model.md) | 0..1 <br/> [String](String.md) | Detector model (e | direct |
| [detector_mode](detector_mode.md) | 0..1 <br/> [DetectorModeEnum](DetectorModeEnum.md) | Supported or default detector operating mode | direct |
| [detector_position](detector_position.md) | 0..1 <br/> [String](String.md) | Physical position of detector in microscope (e | direct |
| [detector_dimensions](detector_dimensions.md) | 0..1 <br/> [String](String.md) | Detector dimensions in pixels (e | direct |
| [pixel_size_physical_um](pixel_size_physical_um.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Physical pixel size of the detector in micrometers | direct |
| [autoloader_capacity](autoloader_capacity.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of grids the autoloader can hold | direct |
| [cs](cs.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Spherical aberration (Cs) in millimeters | direct |
| [c2_aperture](c2_aperture.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | C2 aperture size in micrometers | direct |
| [objective_aperture](objective_aperture.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Objective aperture size in micrometers | direct |
| [phase_plate_type](phase_plate_type.md) | 0..1 <br/> [String](String.md) | Type of phase plate if present | direct |
| [energy_filter_present](energy_filter_present.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether energy filter is present | direct |
| [energy_filter_make](energy_filter_make.md) | 0..1 <br/> [String](String.md) | Energy filter manufacturer | direct |
| [energy_filter_model](energy_filter_model.md) | 0..1 <br/> [String](String.md) | Energy filter model | direct |
| [energy_filter_slit_width](energy_filter_slit_width.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Energy filter slit width in eV | direct |
| [pixel_size_physical](pixel_size_physical.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Physical pixel size in micrometers | direct |
| [microscope_software](microscope_software.md) | 0..1 <br/> [String](String.md) | Microscope control software (e | direct |
| [microscope_software_version](microscope_software_version.md) | 0..1 <br/> [String](String.md) | Software version | direct |
| [spotsize](spotsize.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron beam spot size setting | direct |
| [gunlens](gunlens.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Gun lens setting | direct |
| [imaging_mode](imaging_mode.md) | 0..1 <br/> [ImagingModeEnum](ImagingModeEnum.md) | Imaging mode for electron microscopy | direct |
| [tem_beam_diameter](tem_beam_diameter.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | TEM beam diameter in micrometers | direct |
| [electron_source](electron_source.md) | 0..1 <br/> [String](String.md) | Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN) | direct |
| [illumination_mode](illumination_mode.md) | 0..1 <br/> [String](String.md) | Illumination mode (FLOOD BEAM, SPOT SCAN) | direct |
| [specimen_holder_model](specimen_holder_model.md) | 0..1 <br/> [String](String.md) | Specimen holder model, or the autoloader for a microscope that has one | direct |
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
| self | lambda:CryoEMInstrument |
| native | lambda:CryoEMInstrument |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: CryoEMInstrument
description: Cryo-EM microscope specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  accelerating_voltage:
    name: accelerating_voltage
    description: Accelerating voltage in kV
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.accelerating_voltage.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.accelerating_voltage
    close_mappings:
    - cdp:Tiltseries.acceleration_voltage
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  cs_corrector:
    name: cs_corrector
    description: Spherical aberration corrector present
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.alignment_procedure
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: boolean
  phase_plate:
    name: phase_plate
    description: Phase plate available
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.phase_plate_used.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: boolean
  detector_technology:
    name: detector_technology
    description: Generic detector technology type
    comments:
    - Use this for technology classification (e.g., direct_electron_detector, ccd)
    - See detector_manufacturer and detector_model for specific equipment details
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.film_or_detector_model
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: DetectorTechnologyEnum
  detector_manufacturer:
    name: detector_manufacturer
    description: Detector manufacturer (e.g., Gatan, ThermoFisher, DirectElectron)
    comments:
    - 'Examples: Gatan, ThermoFisher Scientific, DirectElectron'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.camera_manufacturer
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    range: string
  detector_model:
    name: detector_model
    description: Detector model (e.g., K3, Falcon 4i, DE-64)
    comments:
    - 'Examples: K3 BioQuantum, Falcon 4i, DE-64'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.film_or_detector_model
    - cdp:Tiltseries.camera_model
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: string
  detector_mode:
    name: detector_mode
    description: Supported or default detector operating mode
    comments:
    - Indicates operating mode capabilities (e.g., counting, super_resolution)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.detector_mode
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - DataCollectionStrategy
    range: DetectorModeEnum
  detector_position:
    name: detector_position
    description: Physical position of detector in microscope (e.g., post-GIF, pre-column)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  detector_dimensions:
    name: detector_dimensions
    description: Detector dimensions in pixels (e.g., 4096x4096, 5760x4092)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  pixel_size_physical_um:
    name: pixel_size_physical_um
    description: Physical pixel size of the detector in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  autoloader_capacity:
    name: autoloader_capacity
    description: Number of grids the autoloader can hold
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  cs:
    name: cs
    description: Spherical aberration (Cs) in millimeters
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.cs.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.nominal_cs
    - cdp:Tiltseries.spherical_aberration_constant
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  c2_aperture:
    name: c2_aperture
    description: C2 aperture size in micrometers
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.c2_aperture.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.c2_aperture_diameter
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  objective_aperture:
    name: objective_aperture
    description: Objective aperture size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  phase_plate_type:
    name: phase_plate_type
    description: Type of phase plate if present
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.microscope_phase_plate
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_present:
    name: energy_filter_present
    description: Whether energy filter is present
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: boolean
  energy_filter_make:
    name: energy_filter_make
    description: Energy filter manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_model:
    name: energy_filter_model
    description: Energy filter model
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tiltseries.microscope_energy_filter
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_slit_width:
    name: energy_filter_slit_width
    description: Energy filter slit width in eV
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.energy_filter_slit_width.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.energy_filter_slit_width
    rank: 1000
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  pixel_size_physical:
    name: pixel_size_physical
    description: Physical pixel size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  microscope_software:
    name: microscope_software
    description: Microscope control software (e.g., SerialEM, EPU, Leginon)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  microscope_software_version:
    name: microscope_software_version
    description: Software version
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  spotsize:
    name: spotsize
    description: Electron beam spot size setting
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.spot_size.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.detector_spot_size
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  gunlens:
    name: gunlens
    description: Gun lens setting
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  imaging_mode:
    name: imaging_mode
    description: Imaging mode for electron microscopy
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.mode
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: ImagingModeEnum
  tem_beam_diameter:
    name: tem_beam_diameter
    description: TEM beam diameter in micrometers
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.beam_diameter.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  electron_source:
    name: electron_source
    description: Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.electron_source
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  illumination_mode:
    name: illumination_mode
    description: Illumination mode (FLOOD BEAM, SPOT SCAN)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.illumination_mode
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string
  specimen_holder_model:
    name: specimen_holder_model
    description: Specimen holder model, or the autoloader for a microscope that has
      one
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.specimen_holder_model
    rank: 1000
    domain_of:
    - CryoEMInstrument
    range: string

```
</details>

### Induced

<details>
```yaml
name: CryoEMInstrument
description: Cryo-EM microscope specifications
from_schema: http://w3id.org/lambda/
is_a: Instrument
attributes:
  accelerating_voltage:
    name: accelerating_voltage
    description: Accelerating voltage in kV
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.accelerating_voltage.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.accelerating_voltage
    close_mappings:
    - cdp:Tiltseries.acceleration_voltage
    rank: 1000
    alias: accelerating_voltage
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  cs_corrector:
    name: cs_corrector
    description: Spherical aberration corrector present
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.alignment_procedure
    rank: 1000
    alias: cs_corrector
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: boolean
  phase_plate:
    name: phase_plate
    description: Phase plate available
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.phase_plate_used.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: phase_plate
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: boolean
  detector_technology:
    name: detector_technology
    description: Generic detector technology type
    comments:
    - Use this for technology classification (e.g., direct_electron_detector, ccd)
    - See detector_manufacturer and detector_model for specific equipment details
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.film_or_detector_model
    rank: 1000
    alias: detector_technology
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: DetectorTechnologyEnum
  detector_manufacturer:
    name: detector_manufacturer
    description: Detector manufacturer (e.g., Gatan, ThermoFisher, DirectElectron)
    comments:
    - 'Examples: Gatan, ThermoFisher Scientific, DirectElectron'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.camera_manufacturer
    rank: 1000
    alias: detector_manufacturer
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    range: string
  detector_model:
    name: detector_model
    description: Detector model (e.g., K3, Falcon 4i, DE-64)
    comments:
    - 'Examples: K3 BioQuantum, Falcon 4i, DE-64'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.film_or_detector_model
    - cdp:Tiltseries.camera_model
    rank: 1000
    alias: detector_model
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - XRayInstrument
    - XRFImage
    range: string
  detector_mode:
    name: detector_mode
    description: Supported or default detector operating mode
    comments:
    - Indicates operating mode capabilities (e.g., counting, super_resolution)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_image_recording.detector_mode
    rank: 1000
    alias: detector_mode
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - DataCollectionStrategy
    range: DetectorModeEnum
  detector_position:
    name: detector_position
    description: Physical position of detector in microscope (e.g., post-GIF, pre-column)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: detector_position
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  detector_dimensions:
    name: detector_dimensions
    description: Detector dimensions in pixels (e.g., 4096x4096, 5760x4092)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: detector_dimensions
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  pixel_size_physical_um:
    name: pixel_size_physical_um
    description: Physical pixel size of the detector in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: pixel_size_physical_um
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  autoloader_capacity:
    name: autoloader_capacity
    description: Number of grids the autoloader can hold
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: autoloader_capacity
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  cs:
    name: cs
    description: Spherical aberration (Cs) in millimeters
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.cs.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.nominal_cs
    - cdp:Tiltseries.spherical_aberration_constant
    rank: 1000
    alias: cs
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  c2_aperture:
    name: c2_aperture
    description: C2 aperture size in micrometers
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.c2_aperture.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.c2_aperture_diameter
    rank: 1000
    alias: c2_aperture
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  objective_aperture:
    name: objective_aperture
    description: Objective aperture size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: objective_aperture
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  phase_plate_type:
    name: phase_plate_type
    description: Type of phase plate if present
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.microscope_phase_plate
    rank: 1000
    alias: phase_plate_type
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_present:
    name: energy_filter_present
    description: Whether energy filter is present
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: energy_filter_present
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: boolean
  energy_filter_make:
    name: energy_filter_make
    description: Energy filter manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: energy_filter_make
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_model:
    name: energy_filter_model
    description: Energy filter model
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tiltseries.microscope_energy_filter
    rank: 1000
    alias: energy_filter_model
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  energy_filter_slit_width:
    name: energy_filter_slit_width
    description: Energy filter slit width in eV
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.energy_filter_slit_width.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.energy_filter_slit_width
    rank: 1000
    alias: energy_filter_slit_width
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    - ExperimentRun
    range: QuantityValue
    inlined: true
  pixel_size_physical:
    name: pixel_size_physical
    description: Physical pixel size in micrometers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: pixel_size_physical
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  microscope_software:
    name: microscope_software
    description: Microscope control software (e.g., SerialEM, EPU, Leginon)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: microscope_software
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  microscope_software_version:
    name: microscope_software_version
    description: Software version
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: microscope_software_version
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  spotsize:
    name: spotsize
    description: Electron beam spot size setting
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.spot_size.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.detector_spot_size
    rank: 1000
    alias: spotsize
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  gunlens:
    name: gunlens
    description: Gun lens setting
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: gunlens
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  imaging_mode:
    name: imaging_mode
    description: Imaging mode for electron microscopy
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.mode
    rank: 1000
    alias: imaging_mode
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: ImagingModeEnum
  tem_beam_diameter:
    name: tem_beam_diameter
    description: TEM beam diameter in micrometers
    comments:
    - This is the instrument's capability or default. Record the value actually used
      in a session on ExperimentRun.beam_diameter.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tem_beam_diameter
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: QuantityValue
    inlined: true
  electron_source:
    name: electron_source
    description: Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.electron_source
    rank: 1000
    alias: electron_source
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  illumination_mode:
    name: illumination_mode
    description: Illumination mode (FLOOD BEAM, SPOT SCAN)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.illumination_mode
    rank: 1000
    alias: illumination_mode
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
    range: string
  specimen_holder_model:
    name: specimen_holder_model
    description: Specimen holder model, or the autoloader for a microscope that has
      one
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.specimen_holder_model
    rank: 1000
    alias: specimen_holder_model
    owner: CryoEMInstrument
    domain_of:
    - CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
    domain_of:
    - Instrument
    range: string
  manufacturer:
    name: manufacturer
    description: Instrument manufacturer
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: manufacturer
    owner: CryoEMInstrument
    domain_of:
    - Instrument
    range: string
  model:
    name: model
    description: Instrument model
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: model
    owner: CryoEMInstrument
    domain_of:
    - Instrument
    range: string
  installation_date:
    name: installation_date
    description: Date of instrument installation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: installation_date
    owner: CryoEMInstrument
    domain_of:
    - Instrument
    range: string
  current_status:
    name: current_status
    description: Current operational status
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: current_status
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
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
    owner: CryoEMInstrument
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: CryoEMInstrument
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>