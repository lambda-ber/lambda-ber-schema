

# Class: FluorescenceImage 


_Fluorescence microscopy image capturing specific molecular targets through fluorescent labeling_





URI: [lambda:FluorescenceImage](http://w3id.org/lambda/FluorescenceImage)





```mermaid
 classDiagram
    class FluorescenceImage
    click FluorescenceImage href "../FluorescenceImage/"
      Image2D <|-- FluorescenceImage
        click Image2D href "../Image2D/"
      
      FluorescenceImage : accumulated_dose
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : accumulated_dose
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : acquisition_date
        
      FluorescenceImage : acquisition_order
        
      FluorescenceImage : astigmatism
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : astigmatism
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : channel_name
        
      FluorescenceImage : defocus
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : defocus
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : description
        
      FluorescenceImage : dimensions_x
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : dimensions_y
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : dose
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : emission_filter
        
      FluorescenceImage : emission_wavelength
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : emission_wavelength
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : excitation_filter
        
      FluorescenceImage : excitation_wavelength
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : excitation_wavelength
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : exposure_time
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : file_name
        
      FluorescenceImage : fluorophore
        
      FluorescenceImage : id
        
      FluorescenceImage : image_type
        
      FluorescenceImage : laser_power
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : laser_power
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : pinhole_size
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : pinhole_size
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : pixel_size
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : quantum_yield
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : quantum_yield
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : tilt_angle
        
          
    
        
        
        FluorescenceImage --> "0..1" QuantityValue : tilt_angle
        click QuantityValue href "../QuantityValue/"
    

        
      FluorescenceImage : tilt_index
        
      FluorescenceImage : tilt_series_id
        
          
    
        
        
        FluorescenceImage --> "0..1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      FluorescenceImage : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * [Image2D](Image2D.md)
            * **FluorescenceImage**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [excitation_wavelength](excitation_wavelength.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Excitation wavelength, typically specified in nanometers | direct |
| [emission_wavelength](emission_wavelength.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Emission wavelength, typically specified in nanometers | direct |
| [excitation_filter](excitation_filter.md) | 0..1 <br/> [String](String.md) | Specifications of the excitation filter | direct |
| [emission_filter](emission_filter.md) | 0..1 <br/> [String](String.md) | Specifications of the emission filter | direct |
| [fluorophore](fluorophore.md) | 0..1 <br/> [String](String.md) | Name or type of fluorophore used | direct |
| [channel_name](channel_name.md) | 0..1 <br/> [String](String.md) | Name of the fluorescence channel (e | direct |
| [laser_power](laser_power.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Laser power, typically specified in milliwatts | direct |
| [pinhole_size](pinhole_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Pinhole size, typically specified in Airy units for confocal microscopy | direct |
| [quantum_yield](quantum_yield.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Quantum yield of the fluorophore | direct |
| [defocus](defocus.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Defocus value, typically specified in micrometers | [Image2D](Image2D.md) |
| [astigmatism](astigmatism.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Astigmatism value, typically specified in Angstroms | [Image2D](Image2D.md) |
| [tilt_series_id](tilt_series_id.md) | 0..1 <br/> [TiltSeries](TiltSeries.md) | The tilt series this image is one tilt of | [Image2D](Image2D.md) |
| [tilt_angle](tilt_angle.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Nominal stage tilt angle at which this image was acquired, as reported by the... | [Image2D](Image2D.md) |
| [tilt_index](tilt_index.md) | 0..1 <br/> [Integer](Integer.md) | Zero-based position of this image in the tilt-series stack, as ordered in the... | [Image2D](Image2D.md) |
| [acquisition_order](acquisition_order.md) | 0..1 <br/> [Integer](Integer.md) | Position of this image in the order of acquisition within its tilt series, st... | [Image2D](Image2D.md) |
| [accumulated_dose](accumulated_dose.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron dose the specimen had received before this image was acquired, typic... | [Image2D](Image2D.md) |
| [image_type](image_type.md) | 0..1 <br/> [String](String.md) | Which Image class this record is: `Image` or the name of one of its subclasse... | [Image](Image.md) |
| [file_name](file_name.md) | 1 <br/> [String](String.md) | Image file name | [Image](Image.md) |
| [acquisition_date](acquisition_date.md) | 0..1 <br/> [String](String.md) | Date image was acquired | [Image](Image.md) |
| [pixel_size](pixel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Pixel size, typically specified in Angstroms | [Image](Image.md) |
| [dimensions_x](dimensions_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image width, typically specified in pixels | [Image](Image.md) |
| [dimensions_y](dimensions_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image height, typically specified in pixels | [Image](Image.md) |
| [exposure_time](exposure_time.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Exposure time, typically specified in seconds | [Image](Image.md) |
| [dose](dose.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron dose in e-/Å² | [Image](Image.md) |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |










## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:FluorescenceImage |
| native | lambda:FluorescenceImage |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FluorescenceImage
description: Fluorescence microscopy image capturing specific molecular targets through
  fluorescent labeling
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  excitation_wavelength:
    name: excitation_wavelength
    description: Excitation wavelength, typically specified in nanometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  emission_wavelength:
    name: emission_wavelength
    description: Emission wavelength, typically specified in nanometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  excitation_filter:
    name: excitation_filter
    description: Specifications of the excitation filter
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: string
  emission_filter:
    name: emission_filter
    description: Specifications of the emission filter
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: string
  fluorophore:
    name: fluorophore
    description: Name or type of fluorophore used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: string
  channel_name:
    name: channel_name
    description: Name of the fluorescence channel (e.g., DAPI, GFP, RFP)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: string
  laser_power:
    name: laser_power
    description: Laser power, typically specified in milliwatts. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  pinhole_size:
    name: pinhole_size
    description: Pinhole size, typically specified in Airy units for confocal microscopy.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  quantum_yield:
    name: quantum_yield
    description: Quantum yield of the fluorophore
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: FluorescenceImage
description: Fluorescence microscopy image capturing specific molecular targets through
  fluorescent labeling
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  excitation_wavelength:
    name: excitation_wavelength
    description: Excitation wavelength, typically specified in nanometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: excitation_wavelength
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  emission_wavelength:
    name: emission_wavelength
    description: Emission wavelength, typically specified in nanometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: emission_wavelength
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  excitation_filter:
    name: excitation_filter
    description: Specifications of the excitation filter
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: excitation_filter
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: string
  emission_filter:
    name: emission_filter
    description: Specifications of the emission filter
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: emission_filter
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: string
  fluorophore:
    name: fluorophore
    description: Name or type of fluorophore used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: fluorophore
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: string
  channel_name:
    name: channel_name
    description: Name of the fluorescence channel (e.g., DAPI, GFP, RFP)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: channel_name
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: string
  laser_power:
    name: laser_power
    description: Laser power, typically specified in milliwatts. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: laser_power
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  pinhole_size:
    name: pinhole_size
    description: Pinhole size, typically specified in Airy units for confocal microscopy.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: pinhole_size
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  quantum_yield:
    name: quantum_yield
    description: Quantum yield of the fluorophore
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: quantum_yield
    owner: FluorescenceImage
    domain_of:
    - FluorescenceImage
    range: QuantityValue
    inlined: true
  defocus:
    name: defocus
    description: Defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: defocus
    owner: FluorescenceImage
    domain_of:
    - Image2D
    range: QuantityValue
    inlined: true
  astigmatism:
    name: astigmatism
    description: Astigmatism value, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: astigmatism
    owner: FluorescenceImage
    domain_of:
    - Image2D
    range: QuantityValue
    inlined: true
  tilt_series_id:
    name: tilt_series_id
    description: The tilt series this image is one tilt of
    comments:
    - On Image2D so that both the Movie recorded at a tilt and the Micrograph made
      from it can name their tilt series.
    from_schema: http://w3id.org/lambda/
    alias: tilt_series_id
    owner: FluorescenceImage
    domain_of:
    - TiltSeriesAlignment
    - Image2D
    - Tomogram
    range: TiltSeries
  tilt_angle:
    name: tilt_angle
    description: Nominal stage tilt angle at which this image was acquired, as reported
      by the microscope, typically specified in degrees. Data providers may specify
      alternative units by including the unit in the QuantityValue.
    comments:
    - This is the raw angle the microscope reported. The refined angle from tilt-series
      alignment belongs with the alignment, not here.
    - For a single-orientation acquisition at a fixed tilt, use ExperimentRun.stage_tilt
      instead.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.raw_angle
    rank: 1000
    alias: tilt_angle
    owner: FluorescenceImage
    domain_of:
    - Image2D
    range: QuantityValue
    inlined: true
  tilt_index:
    name: tilt_index
    description: Zero-based position of this image in the tilt-series stack, as ordered
      in the stack file (usually by tilt angle, not by acquisition time).
    comments:
    - Use acquisition_order for the order in which the tilts were collected; in a
      dose-symmetric scheme the two differ.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.z_index
    alias: tilt_index
    owner: FluorescenceImage
    domain_of:
    - TiltSeriesAlignmentParameters
    - Image2D
    range: integer
    minimum_value: 0
  acquisition_order:
    name: acquisition_order
    description: Position of this image in the order of acquisition within its tilt
      series, starting at 0 for the first image collected.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Frame.acquisition_order
    rank: 1000
    alias: acquisition_order
    owner: FluorescenceImage
    domain_of:
    - Image2D
    range: integer
    minimum_value: 0
  accumulated_dose:
    name: accumulated_dose
    description: Electron dose the specimen had received before this image was acquired,
      typically specified in e-/Angstrom^2. Data providers may specify alternative
      units by including the unit in the QuantityValue.
    comments:
    - Prior dose only, excluding this image's own exposure (recorded in dose), as
      in the SerialEM mdoc PriorRecordDose field. It is the input to dose weighting
      of the tilt series.
    - Some sources report a cumulative dose that includes the current exposure; subtract
      the image's own dose when converting from them.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Frame.accumulated_dose
    rank: 1000
    alias: accumulated_dose
    owner: FluorescenceImage
    domain_of:
    - Image2D
    range: QuantityValue
    inlined: true
  image_type:
    name: image_type
    description: 'Which Image class this record is: `Image` or the name of one of
      its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick
      the class, so an entry in a collection typed Image (Dataset.images) can carry
      the subclass''s fields.'
    comments:
    - 'Write it whenever an image record uses fields of an Image subclass, e.g. `image_type:
      Micrograph` for an image with `defocus_u`, or `image_type: Tomogram` for one
      with `processing`. A record without it loads as a plain Image, and the Python
      loader then rejects the subclass fields.'
    - 'Code that builds an image object need not set it: the generated classes fill
      it in from the class.'
    - A schema-wide slot rather than an Image attribute for the same reason as instrument_type
      (linkml/linkml#2107), and its value is the class name for the same reason (linkml/linkml#3836).
    from_schema: http://w3id.org/lambda/
    rank: 1000
    designates_type: true
    alias: image_type
    owner: FluorescenceImage
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: FluorescenceImage
    domain_of:
    - DataFile
    - Image
    range: string
    required: true
  acquisition_date:
    name: acquisition_date
    description: Date image was acquired
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: acquisition_date
    owner: FluorescenceImage
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: FluorescenceImage
    domain_of:
    - TiltSeries
    - Image
    - RefinementParameters
    range: QuantityValue
    inlined: true
  dimensions_x:
    name: dimensions_x
    description: Image width, typically specified in pixels. Data providers may specify
      alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: dimensions_x
    owner: FluorescenceImage
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  dimensions_y:
    name: dimensions_y
    description: Image height, typically specified in pixels. Data providers may specify
      alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: dimensions_y
    owner: FluorescenceImage
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  exposure_time:
    name: exposure_time
    description: Exposure time, typically specified in seconds. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: exposure_time
    owner: FluorescenceImage
    domain_of:
    - ExperimentRun
    - Image
    - ExperimentalConditions
    - DataCollectionStrategy
    range: QuantityValue
    inlined: true
  dose:
    name: dose
    description: Electron dose in e-/Å²
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: dose
    owner: FluorescenceImage
    domain_of:
    - Image
    - Micrograph
    range: QuantityValue
    inlined: true
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: FluorescenceImage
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
    owner: FluorescenceImage
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: FluorescenceImage
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>