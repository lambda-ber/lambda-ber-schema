

# Class: Micrograph 


_Motion-corrected micrograph derived from movie_





URI: [lambda:Micrograph](http://w3id.org/lambda/Micrograph)





```mermaid
 classDiagram
    class Micrograph
    click Micrograph href "../Micrograph/"
      Image2D <|-- Micrograph
        click Image2D href "../Image2D/"
      
      Micrograph : accumulated_dose
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : accumulated_dose
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : acquisition_date
        
      Micrograph : acquisition_order
        
      Micrograph : astigmatism
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : astigmatism
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : astigmatism_angle
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : astigmatism_angle
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : ctf_quality_score
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : ctf_quality_score
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : defocus
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : defocus
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : defocus_u
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : defocus_u
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : defocus_v
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : defocus_v
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : description
        
      Micrograph : dimensions_x
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : dimensions_y
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : dose
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : exposure_time
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : file_name
        
      Micrograph : id
        
      Micrograph : image_type
        
      Micrograph : origin_movie_id
        
      Micrograph : phase_shift
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : phase_shift
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : pixel_size
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : resolution_fit_limit
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : resolution_fit_limit
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : tilt_angle
        
          
    
        
        
        Micrograph --> "0..1" QuantityValue : tilt_angle
        click QuantityValue href "../QuantityValue/"
    

        
      Micrograph : tilt_index
        
      Micrograph : tilt_series_id
        
          
    
        
        
        Micrograph --> "0..1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      Micrograph : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * [Image2D](Image2D.md)
            * **Micrograph**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [dose](dose.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total electron dose in e-/Angstrom^2 | direct |
| [origin_movie_id](origin_movie_id.md) | 0..1 <br/> [String](String.md) | Reference to original movie file | direct |
| [defocus_u](defocus_u.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Defocus U, typically specified in micrometers | direct |
| [defocus_v](defocus_v.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Defocus V, typically specified in micrometers | direct |
| [astigmatism_angle](astigmatism_angle.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Astigmatism angle, typically specified in degrees | direct |
| [resolution_fit_limit](resolution_fit_limit.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Resolution fit limit, typically specified in Angstroms | direct |
| [ctf_quality_score](ctf_quality_score.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | CTF estimation quality score | direct |
| [phase_shift](phase_shift.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Additional phase shift estimated during CTF fitting, as from a phase plate, t... | direct |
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
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |










## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Micrograph |
| native | lambda:Micrograph |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Micrograph
description: Motion-corrected micrograph derived from movie
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  dose:
    name: dose
    description: Total electron dose in e-/Angstrom^2
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Frame.exposure_dose
    domain_of:
    - Image
    - Micrograph
    range: QuantityValue
    inlined: true
  origin_movie_id:
    name: origin_movie_id
    description: Reference to original movie file
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Micrograph
    range: string
  defocus_u:
    name: defocus_u
    description: Defocus U, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionParameters.major_defocus
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  defocus_v:
    name: defocus_v
    description: Defocus V, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionParameters.minor_defocus
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  astigmatism_angle:
    name: astigmatism_angle
    description: Astigmatism angle, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.astigmatic_angle
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  resolution_fit_limit:
    name: resolution_fit_limit
    description: Resolution fit limit, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.max_resolution
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  ctf_quality_score:
    name: ctf_quality_score
    description: CTF estimation quality score
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  phase_shift:
    name: phase_shift
    description: Additional phase shift estimated during CTF fitting, as from a phase
      plate, typically specified in radians. Data providers may specify alternative
      units by including the unit in the QuantityValue.
    comments:
    - Omit when no phase plate was used and the fit did not estimate a phase shift.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.phase_shift
    rank: 1000
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: Micrograph
description: Motion-corrected micrograph derived from movie
from_schema: http://w3id.org/lambda/
is_a: Image2D
attributes:
  dose:
    name: dose
    description: Total electron dose in e-/Angstrom^2
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Frame.exposure_dose
    alias: dose
    owner: Micrograph
    domain_of:
    - Image
    - Micrograph
    range: QuantityValue
    inlined: true
  origin_movie_id:
    name: origin_movie_id
    description: Reference to original movie file
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: origin_movie_id
    owner: Micrograph
    domain_of:
    - Micrograph
    range: string
  defocus_u:
    name: defocus_u
    description: Defocus U, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionParameters.major_defocus
    rank: 1000
    alias: defocus_u
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  defocus_v:
    name: defocus_v
    description: Defocus V, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionParameters.minor_defocus
    rank: 1000
    alias: defocus_v
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  astigmatism_angle:
    name: astigmatism_angle
    description: Astigmatism angle, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.astigmatic_angle
    rank: 1000
    alias: astigmatism_angle
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  resolution_fit_limit:
    name: resolution_fit_limit
    description: Resolution fit limit, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.max_resolution
    rank: 1000
    alias: resolution_fit_limit
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  ctf_quality_score:
    name: ctf_quality_score
    description: CTF estimation quality score
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ctf_quality_score
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  phase_shift:
    name: phase_shift
    description: Additional phase shift estimated during CTF fitting, as from a phase
      plate, typically specified in radians. Data providers may specify alternative
      units by including the unit in the QuantityValue.
    comments:
    - Omit when no phase plate was used and the fit did not estimate a phase shift.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionParameters.phase_shift
    rank: 1000
    alias: phase_shift
    owner: Micrograph
    domain_of:
    - Micrograph
    range: QuantityValue
    inlined: true
  defocus:
    name: defocus
    description: Defocus value, typically specified in micrometers. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: defocus
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: Micrograph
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
    owner: Micrograph
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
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
    owner: Micrograph
    domain_of:
    - ExperimentRun
    - Image
    - ExperimentalConditions
    - DataCollectionStrategy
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
    owner: Micrograph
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
    owner: Micrograph
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Micrograph
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>