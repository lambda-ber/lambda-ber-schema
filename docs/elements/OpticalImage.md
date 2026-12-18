

# Class: OpticalImage 


_Visible light optical microscopy or photography image_





URI: [lambda:OpticalImage](http://w3id.org/lambda/OpticalImage)





```mermaid
 classDiagram
    class OpticalImage
    click OpticalImage href "../OpticalImage/"
      Image2D <|-- OpticalImage
        click Image2D href "../Image2D/"
      
      OpticalImage : accumulated_dose
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : accumulated_dose
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : acquisition_date
        
      OpticalImage : acquisition_order
        
      OpticalImage : astigmatism
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : astigmatism
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : color_channels
        
      OpticalImage : contrast_method
        
      OpticalImage : defocus
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : defocus
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : description
        
      OpticalImage : dimensions_x
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : dimensions_y
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : dose
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : exposure_time
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : file_name
        
      OpticalImage : id
        
      OpticalImage : illumination_type
        
          
    
        
        
        OpticalImage --> "0..1" IlluminationTypeEnum : illumination_type
        click IlluminationTypeEnum href "../IlluminationTypeEnum/"
    

        
      OpticalImage : image_type
        
      OpticalImage : magnification
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : magnification
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : numerical_aperture
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : numerical_aperture
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : pixel_size
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : tilt_angle
        
          
    
        
        
        OpticalImage --> "0..1" QuantityValue : tilt_angle
        click QuantityValue href "../QuantityValue/"
    

        
      OpticalImage : tilt_index
        
      OpticalImage : tilt_series_id
        
          
    
        
        
        OpticalImage --> "0..1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      OpticalImage : title
        
      OpticalImage : white_balance
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * [Image2D](Image2D.md)
            * **OpticalImage**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [illumination_type](illumination_type.md) | 0..1 <br/> [IlluminationTypeEnum](IlluminationTypeEnum.md) | Type of illumination (brightfield, darkfield, phase contrast, DIC) | direct |
| [magnification](magnification.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Optical magnification factor | direct |
| [numerical_aperture](numerical_aperture.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Numerical aperture of the objective lens | direct |
| [color_channels](color_channels.md) | * <br/> [String](String.md) | Color channels present (e | direct |
| [white_balance](white_balance.md) | 0..1 <br/> [String](String.md) | White balance settings | direct |
| [contrast_method](contrast_method.md) | 0..1 <br/> [String](String.md) | Contrast enhancement method used | direct |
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
| self | lambda:OpticalImage |
| native | lambda:OpticalImage |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: OpticalImage
description: Visible light optical microscopy or photography image
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  illumination_type:
    name: illumination_type
    description: Type of illumination (brightfield, darkfield, phase contrast, DIC)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - OpticalImage
    range: IlluminationTypeEnum
  magnification:
    name: magnification
    description: Optical magnification factor. Data providers may specify the unit
      (e.g., times, X) in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - ExperimentRun
    - OpticalImage
    range: QuantityValue
    inlined: true
  numerical_aperture:
    name: numerical_aperture
    description: Numerical aperture of the objective lens. Data providers may include
      unit information in the QuantityValue if needed.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - OpticalImage
    range: QuantityValue
    inlined: true
  color_channels:
    name: color_channels
    description: Color channels present (e.g., RGB, grayscale)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - OpticalImage
    range: string
    multivalued: true
  white_balance:
    name: white_balance
    description: White balance settings
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - OpticalImage
    range: string
  contrast_method:
    name: contrast_method
    description: Contrast enhancement method used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - OpticalImage
    range: string

```
</details>

### Induced

<details>
```yaml
name: OpticalImage
description: Visible light optical microscopy or photography image
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  illumination_type:
    name: illumination_type
    description: Type of illumination (brightfield, darkfield, phase contrast, DIC)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: illumination_type
    owner: OpticalImage
    domain_of:
    - OpticalImage
    range: IlluminationTypeEnum
  magnification:
    name: magnification
    description: Optical magnification factor. Data providers may specify the unit
      (e.g., times, X) in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: magnification
    owner: OpticalImage
    domain_of:
    - ExperimentRun
    - OpticalImage
    range: QuantityValue
    inlined: true
  numerical_aperture:
    name: numerical_aperture
    description: Numerical aperture of the objective lens. Data providers may include
      unit information in the QuantityValue if needed.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: numerical_aperture
    owner: OpticalImage
    domain_of:
    - OpticalImage
    range: QuantityValue
    inlined: true
  color_channels:
    name: color_channels
    description: Color channels present (e.g., RGB, grayscale)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: color_channels
    owner: OpticalImage
    domain_of:
    - OpticalImage
    range: string
    multivalued: true
  white_balance:
    name: white_balance
    description: White balance settings
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: white_balance
    owner: OpticalImage
    domain_of:
    - OpticalImage
    range: string
  contrast_method:
    name: contrast_method
    description: Contrast enhancement method used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: contrast_method
    owner: OpticalImage
    domain_of:
    - OpticalImage
    range: string
  defocus:
    name: defocus
    description: Defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: defocus
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: OpticalImage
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
    owner: OpticalImage
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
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
    owner: OpticalImage
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: OpticalImage
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>