

# Class: Image3D 


_A 3D volume or tomogram_





URI: [lambda:Image3D](http://w3id.org/lambda/Image3D)





```mermaid
 classDiagram
    class Image3D
    click Image3D href "../Image3D/"
      Image <|-- Image3D
        click Image href "../Image/"
      

      Image3D <|-- Tomogram
        click Tomogram href "../Tomogram/"
      

      Image3D : acquisition_date
        
      Image3D : description
        
      Image3D : dimensions_x
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : dimensions_y
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : dimensions_z
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : dimensions_z
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : dose
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : exposure_time
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : file_name
        
      Image3D : id
        
      Image3D : image_type
        
      Image3D : pixel_size
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      Image3D : reconstruction_method
        
      Image3D : title
        
      Image3D : voxel_size
        
          
    
        
        
        Image3D --> "0..1" QuantityValue : voxel_size
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * **Image3D**
            * [Tomogram](Tomogram.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [dimensions_z](dimensions_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image depth, typically specified in pixels or slices | direct |
| [voxel_size](voxel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Voxel size, typically specified in Angstroms | direct |
| [reconstruction_method](reconstruction_method.md) | 0..1 <br/> [String](String.md) | Method used for 3D reconstruction | direct |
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
| self | lambda:Image3D |
| native | lambda:Image3D |
| related | IHMCIF:_ihm_3dem_restraint, IHMCIF:_ihm_localization_density_files |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Image3D
description: A 3D volume or tomogram
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_3dem_restraint
- IHMCIF:_ihm_localization_density_files
is_a: Image
attributes:
  dimensions_z:
    name: dimensions_z
    description: Image depth, typically specified in pixels or slices. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - Image3D
    range: QuantityValue
    inlined: true
  voxel_size:
    name: voxel_size
    description: Voxel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tomogram.voxel_spacing
    rank: 1000
    domain_of:
    - Image3D
    range: QuantityValue
    inlined: true
  reconstruction_method:
    name: reconstruction_method
    description: Method used for 3D reconstruction
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Image3D
    - Tomogram

```
</details>

### Induced

<details>
```yaml
name: Image3D
description: A 3D volume or tomogram
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_3dem_restraint
- IHMCIF:_ihm_localization_density_files
is_a: Image
attributes:
  dimensions_z:
    name: dimensions_z
    description: Image depth, typically specified in pixels or slices. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: dimensions_z
    owner: Image3D
    domain_of:
    - TiltSeries
    - Image3D
    range: QuantityValue
    inlined: true
  voxel_size:
    name: voxel_size
    description: Voxel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tomogram.voxel_spacing
    rank: 1000
    alias: voxel_size
    owner: Image3D
    domain_of:
    - Image3D
    range: QuantityValue
    inlined: true
  reconstruction_method:
    name: reconstruction_method
    description: Method used for 3D reconstruction
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: reconstruction_method
    owner: Image3D
    domain_of:
    - Image3D
    - Tomogram
    range: string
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
    owner: Image3D
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: Image3D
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
    owner: Image3D
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: Image3D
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
    owner: Image3D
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
    owner: Image3D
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
    owner: Image3D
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
    owner: Image3D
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
    owner: Image3D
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
    owner: Image3D
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Image3D
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>