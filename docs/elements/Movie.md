

# Class: Movie 


_Raw cryo-EM movie with frame-by-frame metadata for motion correction_





URI: [lambda:Movie](http://w3id.org/lambda/Movie)





```mermaid
 classDiagram
    class Movie
    click Movie href "../Movie/"
      Image2D <|-- Movie
        click Image2D href "../Image2D/"
      
      Movie : accumulated_dose
        
          
    
        
        
        Movie --> "0..1" QuantityValue : accumulated_dose
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : acquisition_date
        
      Movie : acquisition_group
        
      Movie : acquisition_order
        
      Movie : astigmatism
        
          
    
        
        
        Movie --> "0..1" QuantityValue : astigmatism
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : beam_shift_x
        
          
    
        
        
        Movie --> "0..1" QuantityValue : beam_shift_x
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : beam_shift_y
        
          
    
        
        
        Movie --> "0..1" QuantityValue : beam_shift_y
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : defocus
        
          
    
        
        
        Movie --> "0..1" QuantityValue : defocus
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : description
        
      Movie : dimensions_x
        
          
    
        
        
        Movie --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : dimensions_y
        
          
    
        
        
        Movie --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : dose
        
          
    
        
        
        Movie --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : dose_per_frame
        
          
    
        
        
        Movie --> "0..1" QuantityValue : dose_per_frame
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : exposure_time
        
          
    
        
        
        Movie --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : file_name
        
      Movie : frames
        
          
    
        
        
        Movie --> "0..1" QuantityValue : frames
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : grid_square_id
        
      Movie : hole_id
        
      Movie : ice_thickness_estimate
        
          
    
        
        
        Movie --> "0..1" QuantityValue : ice_thickness_estimate
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : id
        
      Movie : image_type
        
      Movie : nominal_defocus
        
          
    
        
        
        Movie --> "0..1" QuantityValue : nominal_defocus
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : pixel_size
        
          
    
        
        
        Movie --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : pixel_size_unbinned
        
          
    
        
        
        Movie --> "0..1" QuantityValue : pixel_size_unbinned
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : stage_position_x
        
          
    
        
        
        Movie --> "0..1" QuantityValue : stage_position_x
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : stage_position_y
        
          
    
        
        
        Movie --> "0..1" QuantityValue : stage_position_y
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : stage_position_z
        
          
    
        
        
        Movie --> "0..1" QuantityValue : stage_position_z
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : super_resolution
        
      Movie : tilt_angle
        
          
    
        
        
        Movie --> "0..1" QuantityValue : tilt_angle
        click QuantityValue href "../QuantityValue/"
    

        
      Movie : tilt_index
        
      Movie : tilt_series_id
        
          
    
        
        
        Movie --> "0..1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      Movie : timestamp
        
      Movie : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * [Image2D](Image2D.md)
            * **Movie**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [frames](frames.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of frames in the movie | direct |
| [super_resolution](super_resolution.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether super-resolution mode was used | direct |
| [pixel_size_unbinned](pixel_size_unbinned.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unbinned pixel size, typically specified in Angstroms per pixel | direct |
| [timestamp](timestamp.md) | 0..1 <br/> [String](String.md) | Acquisition timestamp | direct |
| [stage_position_x](stage_position_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Stage X position, typically specified in micrometers | direct |
| [stage_position_y](stage_position_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Stage Y position, typically specified in micrometers | direct |
| [stage_position_z](stage_position_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Stage Z position, typically specified in micrometers | direct |
| [nominal_defocus](nominal_defocus.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Nominal defocus value, typically specified in micrometers | direct |
| [dose_per_frame](dose_per_frame.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron dose per frame in e-/Angstrom^2 | direct |
| [beam_shift_x](beam_shift_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Beam shift X in microradians | direct |
| [beam_shift_y](beam_shift_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Beam shift Y in microradians | direct |
| [ice_thickness_estimate](ice_thickness_estimate.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Estimated ice thickness, typically specified in nanometers | direct |
| [grid_square_id](grid_square_id.md) | 0..1 <br/> [String](String.md) | Grid square identifier | direct |
| [hole_id](hole_id.md) | 0..1 <br/> [String](String.md) | Hole identifier within grid square | direct |
| [acquisition_group](acquisition_group.md) | 0..1 <br/> [String](String.md) | Acquisition group identifier (e | direct |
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
| self | lambda:Movie |
| native | lambda:Movie |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Movie
description: Raw cryo-EM movie with frame-by-frame metadata for motion correction
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  frames:
    name: frames
    description: Number of frames in the movie
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  super_resolution:
    name: super_resolution
    description: Whether super-resolution mode was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: boolean
  pixel_size_unbinned:
    name: pixel_size_unbinned
    description: Unbinned pixel size, typically specified in Angstroms per pixel.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  timestamp:
    name: timestamp
    description: Acquisition timestamp
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: string
  stage_position_x:
    name: stage_position_x
    description: Stage X position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  stage_position_y:
    name: stage_position_y
    description: Stage Y position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  stage_position_z:
    name: stage_position_z
    description: Stage Z position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  nominal_defocus:
    name: nominal_defocus
    description: Nominal defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  dose_per_frame:
    name: dose_per_frame
    description: Electron dose per frame in e-/Angstrom^2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    - DataCollectionStrategy
    range: QuantityValue
    inlined: true
  beam_shift_x:
    name: beam_shift_x
    description: Beam shift X in microradians
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  beam_shift_y:
    name: beam_shift_y
    description: Beam shift Y in microradians
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  ice_thickness_estimate:
    name: ice_thickness_estimate
    description: Estimated ice thickness, typically specified in nanometers. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  grid_square_id:
    name: grid_square_id
    description: Grid square identifier
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: string
  hole_id:
    name: hole_id
    description: Hole identifier within grid square
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: string
  acquisition_group:
    name: acquisition_group
    description: Acquisition group identifier (e.g., template or area)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Movie
    range: string

```
</details>

### Induced

<details>
```yaml
name: Movie
description: Raw cryo-EM movie with frame-by-frame metadata for motion correction
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  frames:
    name: frames
    description: Number of frames in the movie
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: frames
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  super_resolution:
    name: super_resolution
    description: Whether super-resolution mode was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: super_resolution
    owner: Movie
    domain_of:
    - Movie
    range: boolean
  pixel_size_unbinned:
    name: pixel_size_unbinned
    description: Unbinned pixel size, typically specified in Angstroms per pixel.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: pixel_size_unbinned
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  timestamp:
    name: timestamp
    description: Acquisition timestamp
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: timestamp
    owner: Movie
    domain_of:
    - Movie
    range: string
  stage_position_x:
    name: stage_position_x
    description: Stage X position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: stage_position_x
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  stage_position_y:
    name: stage_position_y
    description: Stage Y position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: stage_position_y
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  stage_position_z:
    name: stage_position_z
    description: Stage Z position, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: stage_position_z
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  nominal_defocus:
    name: nominal_defocus
    description: Nominal defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: nominal_defocus
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  dose_per_frame:
    name: dose_per_frame
    description: Electron dose per frame in e-/Angstrom^2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: dose_per_frame
    owner: Movie
    domain_of:
    - Movie
    - DataCollectionStrategy
    range: QuantityValue
    inlined: true
  beam_shift_x:
    name: beam_shift_x
    description: Beam shift X in microradians
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: beam_shift_x
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  beam_shift_y:
    name: beam_shift_y
    description: Beam shift Y in microradians
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: beam_shift_y
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  ice_thickness_estimate:
    name: ice_thickness_estimate
    description: Estimated ice thickness, typically specified in nanometers. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ice_thickness_estimate
    owner: Movie
    domain_of:
    - Movie
    range: QuantityValue
    inlined: true
  grid_square_id:
    name: grid_square_id
    description: Grid square identifier
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: grid_square_id
    owner: Movie
    domain_of:
    - Movie
    range: string
  hole_id:
    name: hole_id
    description: Hole identifier within grid square
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: hole_id
    owner: Movie
    domain_of:
    - Movie
    range: string
  acquisition_group:
    name: acquisition_group
    description: Acquisition group identifier (e.g., template or area)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: acquisition_group
    owner: Movie
    domain_of:
    - Movie
    range: string
  defocus:
    name: defocus
    description: Defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: defocus
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: Movie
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
    owner: Movie
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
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
    owner: Movie
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Movie
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>