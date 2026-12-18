

# Class: Image 


_An image file from structural biology experiments_





URI: [lambda:Image](http://w3id.org/lambda/Image)





```mermaid
 classDiagram
    class Image
    click Image href "../Image/"
      NamedThing <|-- Image
        click NamedThing href "../NamedThing/"
      

      Image <|-- Image2D
        click Image2D href "../Image2D/"
      Image <|-- Image3D
        click Image3D href "../Image3D/"
      Image <|-- FTIRImage
        click FTIRImage href "../FTIRImage/"
      

      Image : acquisition_date
        
      Image : description
        
      Image : dimensions_x
        
          
    
        
        
        Image --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      Image : dimensions_y
        
          
    
        
        
        Image --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      Image : dose
        
          
    
        
        
        Image --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      Image : exposure_time
        
          
    
        
        
        Image --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      Image : file_name
        
      Image : id
        
      Image : image_type
        
      Image : pixel_size
        
          
    
        
        
        Image --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      Image : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Image**
        * [Image2D](Image2D.md)
        * [Image3D](Image3D.md)
        * [FTIRImage](FTIRImage.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [image_type](image_type.md) | 0..1 <br/> [String](String.md) | Which Image class this record is: `Image` or the name of one of its subclasse... | direct |
| [file_name](file_name.md) | 1 <br/> [String](String.md) | Image file name | direct |
| [acquisition_date](acquisition_date.md) | 0..1 <br/> [String](String.md) | Date image was acquired | direct |
| [pixel_size](pixel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Pixel size, typically specified in Angstroms | direct |
| [dimensions_x](dimensions_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image width, typically specified in pixels | direct |
| [dimensions_y](dimensions_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image height, typically specified in pixels | direct |
| [exposure_time](exposure_time.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Exposure time, typically specified in seconds | direct |
| [dose](dose.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron dose in e-/Å² | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [images](images.md) | range | [Image](Image.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Image |
| native | lambda:Image |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Image
description: An image file from structural biology experiments
from_schema: http://w3id.org/lambda/
is_a: NamedThing
slots:
- image_type
attributes:
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    domain_of:
    - DataFile
    - Image
    required: true
  acquisition_date:
    name: acquisition_date
    description: Date image was acquired
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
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
    domain_of:
    - Image
    - Micrograph
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: Image
description: An image file from structural biology experiments
from_schema: http://w3id.org/lambda/
is_a: NamedThing
attributes:
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: Image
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
    owner: Image
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: Image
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
    owner: Image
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
    owner: Image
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
    owner: Image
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
    owner: Image
    domain_of:
    - Image
    - Micrograph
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
    owner: Image
    domain_of:
    - Image
    range: string
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: Image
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
    owner: Image
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Image
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>