

# Class: Tomogram 


_A 3D volume reconstructed from an aligned tilt series. One tilt series can yield several, such as a raw and a denoised tomogram, or tomograms from its even and odd frames._





URI: [lambda:Tomogram](http://w3id.org/lambda/Tomogram)





```mermaid
 classDiagram
    class Tomogram
    click Tomogram href "../Tomogram/"
      Image3D <|-- Tomogram
        click Image3D href "../Image3D/"
      
      Tomogram : acquisition_date
        
      Tomogram : additional_metrics
        
          
    
        
        
        Tomogram --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : additional_properties
        
          
    
        
        
        Tomogram --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      Tomogram : alignment_id
        
          
    
        
        
        Tomogram --> "0..1" TiltSeriesAlignment : alignment_id
        click TiltSeriesAlignment href "../TiltSeriesAlignment/"
    

        
      Tomogram : ctf_corrected
        
      Tomogram : description
        
      Tomogram : dimensions_x
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : dimensions_y
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : dimensions_z
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : dimensions_z
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : dose
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : dose
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : exposure_time
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : exposure_time
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : fiducial_alignment_status
        
          
    
        
        
        Tomogram --> "0..1" FiducialAlignmentStatusEnum : fiducial_alignment_status
        click FiducialAlignmentStatusEnum href "../FiducialAlignmentStatusEnum/"
    

        
      Tomogram : file_name
        
      Tomogram : id
        
      Tomogram : image_type
        
      Tomogram : is_author_submitted
        
      Tomogram : offset_x
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : offset_x
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : offset_y
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : offset_y
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : offset_z
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : offset_z
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : pixel_size
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      Tomogram : processing
        
          
    
        
        
        Tomogram --> "0..1" TomogramProcessingEnum : processing
        click TomogramProcessingEnum href "../TomogramProcessingEnum/"
    

        
      Tomogram : processing_software
        
      Tomogram : reconstruction_method
        
          
    
        
        
        Tomogram --> "0..1" TomogramReconstructionMethodEnum : reconstruction_method
        click TomogramReconstructionMethodEnum href "../TomogramReconstructionMethodEnum/"
    

        
      Tomogram : reconstruction_software
        
      Tomogram : tilt_series_id
        
          
    
        
        
        Tomogram --> "0..1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      Tomogram : title
        
      Tomogram : voxel_size
        
          
    
        
        
        Tomogram --> "0..1" QuantityValue : voxel_size
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * [Image](Image.md)
        * [Image3D](Image3D.md)
            * **Tomogram**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [tilt_series_id](tilt_series_id.md) | 0..1 <br/> [TiltSeries](TiltSeries.md) | The tilt series this tomogram was reconstructed from | direct |
| [alignment_id](alignment_id.md) | 0..1 <br/> [TiltSeriesAlignment](TiltSeriesAlignment.md) | The alignment of the tilt series this tomogram was reconstructed from | direct |
| [reconstruction_method](reconstruction_method.md) | 0..1 <br/> [TomogramReconstructionMethodEnum](TomogramReconstructionMethodEnum.md) | Algorithm used to reconstruct the tomogram from the aligned tilt series | direct |
| [reconstruction_software](reconstruction_software.md) | 0..1 <br/> [String](String.md) | Software used for reconstruction (e | direct |
| [fiducial_alignment_status](fiducial_alignment_status.md) | 0..1 <br/> [FiducialAlignmentStatusEnum](FiducialAlignmentStatusEnum.md) | Whether the alignment the tomogram was reconstructed from used fiducial marke... | direct |
| [processing](processing.md) | 0..1 <br/> [TomogramProcessingEnum](TomogramProcessingEnum.md) | Processing applied after reconstruction | direct |
| [processing_software](processing_software.md) | 0..1 <br/> [String](String.md) | Software used for that processing, where there was any | direct |
| [ctf_corrected](ctf_corrected.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether the tomogram was corrected for the contrast transfer function | direct |
| [offset_x](offset_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Offset along x of this tomogram relative to the canonical tomogram of its til... | direct |
| [offset_y](offset_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Offset along y of this tomogram relative to the canonical tomogram of its til... | direct |
| [offset_z](offset_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Offset along z of this tomogram relative to the canonical tomogram of its til... | direct |
| [is_author_submitted](is_author_submitted.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether the dataset's authors deposited this tomogram, as opposed to an archi... | direct |
| [dimensions_z](dimensions_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Image depth, typically specified in pixels or slices | [Image3D](Image3D.md) |
| [voxel_size](voxel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Voxel size, typically specified in Angstroms | [Image3D](Image3D.md) |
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





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | [tomogram_id](tomogram_id.md) | range | [Tomogram](Tomogram.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal Tomogram. Its size and voxel spacing are dimensions_x/y/z and voxel_size, inherited from Image and Image3D.
* In a Dataset, write `image_type: Tomogram` on the entry in images.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Tomogram |
| native | lambda:Tomogram |
| exact | cdp:Tomogram |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Tomogram
description: A 3D volume reconstructed from an aligned tilt series. One tilt series
  can yield several, such as a raw and a denoised tomogram, or tomograms from its
  even and odd frames.
comments:
- Corresponds to a Biohub CryoET Data Portal Tomogram. Its size and voxel spacing
  are dimensions_x/y/z and voxel_size, inherited from Image and Image3D.
- 'In a Dataset, write `image_type: Tomogram` on the entry in images.'
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram
is_a: Image3D
slots:
- additional_metrics
- additional_properties
attributes:
  tilt_series_id:
    name: tilt_series_id
    description: The tilt series this tomogram was reconstructed from
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeriesAlignment
    - Image2D
    - Tomogram
    range: TiltSeries
  alignment_id:
    name: alignment_id
    description: The alignment of the tilt series this tomogram was reconstructed
      from. Tomograms that share an alignment share a coordinate frame.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
  reconstruction_method:
    name: reconstruction_method
    description: Algorithm used to reconstruct the tomogram from the aligned tilt
      series
    comments:
    - Image3D.reconstruction_method is free text; a Tomogram takes a value from the
      enum.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.reconstruction_method
    domain_of:
    - Image3D
    - Tomogram
    range: TomogramReconstructionMethodEnum
  reconstruction_software:
    name: reconstruction_software
    description: Software used for reconstruction (e.g., IMOD, AreTomo)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.reconstruction_software
    rank: 1000
    domain_of:
    - Tomogram
    range: string
  fiducial_alignment_status:
    name: fiducial_alignment_status
    description: Whether the alignment the tomogram was reconstructed from used fiducial
      markers
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.fiducial_alignment_status
    rank: 1000
    domain_of:
    - Tomogram
    range: FiducialAlignmentStatusEnum
  processing:
    name: processing
    description: Processing applied after reconstruction
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.processing
    rank: 1000
    domain_of:
    - Tomogram
    range: TomogramProcessingEnum
  processing_software:
    name: processing_software
    description: Software used for that processing, where there was any
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.processing_software
    rank: 1000
    domain_of:
    - Tomogram
    range: string
  ctf_corrected:
    name: ctf_corrected
    description: Whether the tomogram was corrected for the contrast transfer function
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.ctf_corrected
    rank: 1000
    domain_of:
    - Tomogram
    range: boolean
  offset_x:
    name: offset_x
    description: Offset along x of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    comments:
    - The portal reports offsets as whole pixels; record them with unit voxels.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_x
    rank: 1000
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  offset_y:
    name: offset_y
    description: Offset along y of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_y
    rank: 1000
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  offset_z:
    name: offset_z
    description: Offset along z of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_z
    rank: 1000
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  is_author_submitted:
    name: is_author_submitted
    description: Whether the dataset's authors deposited this tomogram, as opposed
      to an archive or portal reconstructing it from the deposited tilt series
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.is_author_submitted
    rank: 1000
    domain_of:
    - Tomogram
    range: boolean

```
</details>

### Induced

<details>
```yaml
name: Tomogram
description: A 3D volume reconstructed from an aligned tilt series. One tilt series
  can yield several, such as a raw and a denoised tomogram, or tomograms from its
  even and odd frames.
comments:
- Corresponds to a Biohub CryoET Data Portal Tomogram. Its size and voxel spacing
  are dimensions_x/y/z and voxel_size, inherited from Image and Image3D.
- 'In a Dataset, write `image_type: Tomogram` on the entry in images.'
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tomogram
is_a: Image3D
attributes:
  tilt_series_id:
    name: tilt_series_id
    description: The tilt series this tomogram was reconstructed from
    from_schema: http://w3id.org/lambda/
    alias: tilt_series_id
    owner: Tomogram
    domain_of:
    - TiltSeriesAlignment
    - Image2D
    - Tomogram
    range: TiltSeries
  alignment_id:
    name: alignment_id
    description: The alignment of the tilt series this tomogram was reconstructed
      from. Tomograms that share an alignment share a coordinate frame.
    from_schema: http://w3id.org/lambda/
    alias: alignment_id
    owner: Tomogram
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
  reconstruction_method:
    name: reconstruction_method
    description: Algorithm used to reconstruct the tomogram from the aligned tilt
      series
    comments:
    - Image3D.reconstruction_method is free text; a Tomogram takes a value from the
      enum.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.reconstruction_method
    alias: reconstruction_method
    owner: Tomogram
    domain_of:
    - Image3D
    - Tomogram
    range: TomogramReconstructionMethodEnum
  reconstruction_software:
    name: reconstruction_software
    description: Software used for reconstruction (e.g., IMOD, AreTomo)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.reconstruction_software
    rank: 1000
    alias: reconstruction_software
    owner: Tomogram
    domain_of:
    - Tomogram
    range: string
  fiducial_alignment_status:
    name: fiducial_alignment_status
    description: Whether the alignment the tomogram was reconstructed from used fiducial
      markers
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.fiducial_alignment_status
    rank: 1000
    alias: fiducial_alignment_status
    owner: Tomogram
    domain_of:
    - Tomogram
    range: FiducialAlignmentStatusEnum
  processing:
    name: processing
    description: Processing applied after reconstruction
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.processing
    rank: 1000
    alias: processing
    owner: Tomogram
    domain_of:
    - Tomogram
    range: TomogramProcessingEnum
  processing_software:
    name: processing_software
    description: Software used for that processing, where there was any
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.processing_software
    rank: 1000
    alias: processing_software
    owner: Tomogram
    domain_of:
    - Tomogram
    range: string
  ctf_corrected:
    name: ctf_corrected
    description: Whether the tomogram was corrected for the contrast transfer function
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.ctf_corrected
    rank: 1000
    alias: ctf_corrected
    owner: Tomogram
    domain_of:
    - Tomogram
    range: boolean
  offset_x:
    name: offset_x
    description: Offset along x of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    comments:
    - The portal reports offsets as whole pixels; record them with unit voxels.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_x
    rank: 1000
    alias: offset_x
    owner: Tomogram
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  offset_y:
    name: offset_y
    description: Offset along y of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_y
    rank: 1000
    alias: offset_y
    owner: Tomogram
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  offset_z:
    name: offset_z
    description: Offset along z of this tomogram relative to the canonical tomogram
      of its tilt series (the portal run), typically specified in voxels. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.offset_z
    rank: 1000
    alias: offset_z
    owner: Tomogram
    domain_of:
    - Tomogram
    range: QuantityValue
    inlined: true
  is_author_submitted:
    name: is_author_submitted
    description: Whether the dataset's authors deposited this tomogram, as opposed
      to an archive or portal reconstructing it from the deposited tilt series
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tomogram.is_author_submitted
    rank: 1000
    alias: is_author_submitted
    owner: Tomogram
    domain_of:
    - Tomogram
    range: boolean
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
    owner: Tomogram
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
    owner: Tomogram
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
  dimensions_z:
    name: dimensions_z
    description: Image depth, typically specified in pixels or slices. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: dimensions_z
    owner: Tomogram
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
    owner: Tomogram
    domain_of:
    - Image3D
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
    owner: Tomogram
    domain_of:
    - Image
    range: string
  file_name:
    name: file_name
    description: Image file name
    from_schema: http://w3id.org/lambda/
    alias: file_name
    owner: Tomogram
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
    owner: Tomogram
    domain_of:
    - Image
    range: string
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: Tomogram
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
    owner: Tomogram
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
    owner: Tomogram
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
    owner: Tomogram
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
    owner: Tomogram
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
    owner: Tomogram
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
    owner: Tomogram
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Tomogram
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>