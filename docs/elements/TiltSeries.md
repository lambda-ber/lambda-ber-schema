

# Class: TiltSeries 


_One tilt series: the stack of images of one specimen area recorded over a range of stage tilts, from which a tomogram is reconstructed. An experiment run (a session) can hold several. The images in it point back with Image2D.tilt_series_id._





URI: [lambda:TiltSeries](http://w3id.org/lambda/TiltSeries)





```mermaid
 classDiagram
    class TiltSeries
    click TiltSeries href "../TiltSeries/"
      NamedThing <|-- TiltSeries
        click NamedThing href "../NamedThing/"
      
      TiltSeries : acquisition
        
          
    
        
        
        TiltSeries --> "0..1" TiltSeriesAcquisition : acquisition
        click TiltSeriesAcquisition href "../TiltSeriesAcquisition/"
    

        
      TiltSeries : additional_metrics
        
          
    
        
        
        TiltSeries --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeries : additional_properties
        
          
    
        
        
        TiltSeries --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      TiltSeries : aligned_tilt_series_binning
        
      TiltSeries : binning_from_frames
        
      TiltSeries : description
        
      TiltSeries : dimensions_x
        
          
    
        
        
        TiltSeries --> "0..1" QuantityValue : dimensions_x
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeries : dimensions_y
        
          
    
        
        
        TiltSeries --> "0..1" QuantityValue : dimensions_y
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeries : dimensions_z
        
          
    
        
        
        TiltSeries --> "0..1" QuantityValue : dimensions_z
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeries : experiment_id
        
          
    
        
        
        TiltSeries --> "1" ExperimentRun : experiment_id
        click ExperimentRun href "../ExperimentRun/"
    

        
      TiltSeries : file_id
        
          
    
        
        
        TiltSeries --> "0..1" DataFile : file_id
        click DataFile href "../DataFile/"
    

        
      TiltSeries : id
        
      TiltSeries : is_aligned
        
      TiltSeries : microscope_image_corrector
        
      TiltSeries : pixel_size
        
          
    
        
        
        TiltSeries --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeries : related_empiar_entry
        
      TiltSeries : run_name
        
      TiltSeries : tilt_series_quality
        
      TiltSeries : title
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **TiltSeries**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [experiment_id](experiment_id.md) | 1 <br/> [ExperimentRun](ExperimentRun.md) | The experiment run (data collection session) during which this tilt series wa... | direct |
| [run_name](run_name.md) | 0..1 <br/> [String](String.md) | Name the source gives the imaging location or run this tilt series belongs to... | direct |
| [acquisition](acquisition.md) | 0..1 <br/> [TiltSeriesAcquisition](TiltSeriesAcquisition.md) | How the tilt series was collected: tilt range, increment, scheme, axis and do... | direct |
| [file_id](file_id.md) | 0..1 <br/> [DataFile](DataFile.md) | The file holding the image stack of this tilt series | direct |
| [pixel_size](pixel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Pixel size of the tilt series stack, typically specified in Angstroms | direct |
| [dimensions_x](dimensions_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Width of each image in the stack, typically specified in pixels | direct |
| [dimensions_y](dimensions_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Height of each image in the stack, typically specified in pixels | direct |
| [dimensions_z](dimensions_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of images in the stack file, typically specified in images | direct |
| [binning_from_frames](binning_from_frames.md) | 0..1 <br/> [Float](Float.md) | Binning factor applied going from the recorded movie frames to the images in ... | direct |
| [aligned_tilt_series_binning](aligned_tilt_series_binning.md) | 0..1 <br/> [Integer](Integer.md) | Binning factor of the aligned tilt series derived from this one, where the so... | direct |
| [is_aligned](is_aligned.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether the images in this stack have already been aligned to one another | direct |
| [tilt_series_quality](tilt_series_quality.md) | 0..1 <br/> [Integer](Integer.md) | The authors' rating of this tilt series relative to others in the same datase... | direct |
| [microscope_image_corrector](microscope_image_corrector.md) | 0..1 <br/> [String](String.md) | Image corrector setup used for this tilt series, where there was one | direct |
| [related_empiar_entry](related_empiar_entry.md) | 0..1 <br/> [String](String.md) | EMPIAR entry the raw data for this tilt series was deposited in (e | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [tilt_series](tilt_series.md) | range | [TiltSeries](TiltSeries.md) |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [Image2D](Image2D.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [Movie](Movie.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [Micrograph](Micrograph.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [Tomogram](Tomogram.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [FluorescenceImage](FluorescenceImage.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [OpticalImage](OpticalImage.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |
| [XRFImage](XRFImage.md) | [tilt_series_id](tilt_series_id.md) | range | [TiltSeries](TiltSeries.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal Tiltseries; the portal Run it belongs to (one imaging location) is recorded in run_name.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:TiltSeries |
| native | lambda:TiltSeries |
| exact | cdp:Tiltseries |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: TiltSeries
description: 'One tilt series: the stack of images of one specimen area recorded over
  a range of stage tilts, from which a tomogram is reconstructed. An experiment run
  (a session) can hold several. The images in it point back with Image2D.tilt_series_id.'
comments:
- Corresponds to a Biohub CryoET Data Portal Tiltseries; the portal Run it belongs
  to (one imaging location) is recorded in run_name.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  experiment_id:
    name: experiment_id
    description: The experiment run (data collection session) during which this tilt
      series was acquired
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeries
    - StudyExperimentAssociation
    - ExperimentSampleAssociation
    - ExperimentInstrumentAssociation
    - WorkflowExperimentAssociation
    - ExperimentPersonAssociation
    range: ExperimentRun
    required: true
  run_name:
    name: run_name
    description: Name the source gives the imaging location or run this tilt series
      belongs to, such as a portal run name (e.g., TS_026)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Run.name
    rank: 1000
    domain_of:
    - TiltSeries
    range: string
  acquisition:
    name: acquisition
    description: 'How the tilt series was collected: tilt range, increment, scheme,
      axis and dose'
    comments:
    - ExperimentRun carries the same fields for a run described without TiltSeries
      rows. Where a run has TiltSeries rows, record the values here. A run with one
      tilt series may repeat them, and then the two must agree; a run with several
      leaves its own tilt fields unset.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeries
    range: TiltSeriesAcquisition
    inlined: true
  file_id:
    name: file_id
    description: The file holding the image stack of this tilt series
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
  pixel_size:
    name: pixel_size
    description: Pixel size of the tilt series stack, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Corresponds to pixel_spacing on a portal Tiltseries.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.pixel_spacing
    rank: 1000
    domain_of:
    - TiltSeries
    - Image
    - RefinementParameters
    range: QuantityValue
    inlined: true
  dimensions_x:
    name: dimensions_x
    description: Width of each image in the stack, typically specified in pixels.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_x
    rank: 1000
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  dimensions_y:
    name: dimensions_y
    description: Height of each image in the stack, typically specified in pixels.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_y
    rank: 1000
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  dimensions_z:
    name: dimensions_z
    description: Number of images in the stack file, typically specified in images.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Counts what the file holds, which can be fewer than acquisition.number_of_tilt_images
      when tilts were discarded before deposition.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_z
    rank: 1000
    domain_of:
    - TiltSeries
    - Image3D
    range: QuantityValue
    inlined: true
  binning_from_frames:
    name: binning_from_frames
    description: Binning factor applied going from the recorded movie frames to the
      images in this tilt series (1 for unbinned)
    comments:
    - A float because the portal's is, but a factor below 1 would mean the stack was
      upsampled from the frames.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.binning_from_frames
    rank: 1000
    domain_of:
    - TiltSeries
    range: float
    minimum_value: 1
  aligned_tilt_series_binning:
    name: aligned_tilt_series_binning
    description: Binning factor of the aligned tilt series derived from this one,
      where the source reports it
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.aligned_tiltseries_binning
    rank: 1000
    domain_of:
    - TiltSeries
    range: integer
    minimum_value: 1
  is_aligned:
    name: is_aligned
    description: Whether the images in this stack have already been aligned to one
      another
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.is_aligned
    rank: 1000
    domain_of:
    - TiltSeries
    range: boolean
  tilt_series_quality:
    name: tilt_series_quality
    description: The authors' rating of this tilt series relative to others in the
      same dataset, from 1 (worst) to 5 (best)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.tilt_series_quality
    rank: 1000
    domain_of:
    - TiltSeries
    range: integer
    minimum_value: 1
    maximum_value: 5
  microscope_image_corrector:
    name: microscope_image_corrector
    description: Image corrector setup used for this tilt series, where there was
      one
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.microscope_image_corrector
    rank: 1000
    domain_of:
    - TiltSeries
    range: string
  related_empiar_entry:
    name: related_empiar_entry
    description: EMPIAR entry the raw data for this tilt series was deposited in (e.g.,
      EMPIAR-10988)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.related_empiar_entry
    rank: 1000
    domain_of:
    - TiltSeries
    range: string
    pattern: ^EMPIAR-\d+$

```
</details>

### Induced

<details>
```yaml
name: TiltSeries
description: 'One tilt series: the stack of images of one specimen area recorded over
  a range of stage tilts, from which a tomogram is reconstructed. An experiment run
  (a session) can hold several. The images in it point back with Image2D.tilt_series_id.'
comments:
- Corresponds to a Biohub CryoET Data Portal Tiltseries; the portal Run it belongs
  to (one imaging location) is recorded in run_name.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Tiltseries
is_a: NamedThing
attributes:
  experiment_id:
    name: experiment_id
    description: The experiment run (data collection session) during which this tilt
      series was acquired
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: experiment_id
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - StudyExperimentAssociation
    - ExperimentSampleAssociation
    - ExperimentInstrumentAssociation
    - WorkflowExperimentAssociation
    - ExperimentPersonAssociation
    range: ExperimentRun
    required: true
  run_name:
    name: run_name
    description: Name the source gives the imaging location or run this tilt series
      belongs to, such as a portal run name (e.g., TS_026)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Run.name
    rank: 1000
    alias: run_name
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: string
  acquisition:
    name: acquisition
    description: 'How the tilt series was collected: tilt range, increment, scheme,
      axis and dose'
    comments:
    - ExperimentRun carries the same fields for a run described without TiltSeries
      rows. Where a run has TiltSeries rows, record the values here. A run with one
      tilt series may repeat them, and then the two must agree; a run with several
      leaves its own tilt fields unset.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: acquisition
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: TiltSeriesAcquisition
    inlined: true
  file_id:
    name: file_id
    description: The file holding the image stack of this tilt series
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: file_id
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
  pixel_size:
    name: pixel_size
    description: Pixel size of the tilt series stack, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Corresponds to pixel_spacing on a portal Tiltseries.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.pixel_spacing
    rank: 1000
    alias: pixel_size
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - Image
    - RefinementParameters
    range: QuantityValue
    inlined: true
  dimensions_x:
    name: dimensions_x
    description: Width of each image in the stack, typically specified in pixels.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_x
    rank: 1000
    alias: dimensions_x
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  dimensions_y:
    name: dimensions_y
    description: Height of each image in the stack, typically specified in pixels.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_y
    rank: 1000
    alias: dimensions_y
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - Image
    range: QuantityValue
    inlined: true
  dimensions_z:
    name: dimensions_z
    description: Number of images in the stack file, typically specified in images.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Counts what the file holds, which can be fewer than acquisition.number_of_tilt_images
      when tilts were discarded before deposition.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.size_z
    rank: 1000
    alias: dimensions_z
    owner: TiltSeries
    domain_of:
    - TiltSeries
    - Image3D
    range: QuantityValue
    inlined: true
  binning_from_frames:
    name: binning_from_frames
    description: Binning factor applied going from the recorded movie frames to the
      images in this tilt series (1 for unbinned)
    comments:
    - A float because the portal's is, but a factor below 1 would mean the stack was
      upsampled from the frames.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.binning_from_frames
    rank: 1000
    alias: binning_from_frames
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: float
    minimum_value: 1
  aligned_tilt_series_binning:
    name: aligned_tilt_series_binning
    description: Binning factor of the aligned tilt series derived from this one,
      where the source reports it
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.aligned_tiltseries_binning
    rank: 1000
    alias: aligned_tilt_series_binning
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: integer
    minimum_value: 1
  is_aligned:
    name: is_aligned
    description: Whether the images in this stack have already been aligned to one
      another
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.is_aligned
    rank: 1000
    alias: is_aligned
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: boolean
  tilt_series_quality:
    name: tilt_series_quality
    description: The authors' rating of this tilt series relative to others in the
      same dataset, from 1 (worst) to 5 (best)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.tilt_series_quality
    rank: 1000
    alias: tilt_series_quality
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: integer
    minimum_value: 1
    maximum_value: 5
  microscope_image_corrector:
    name: microscope_image_corrector
    description: Image corrector setup used for this tilt series, where there was
      one
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.microscope_image_corrector
    rank: 1000
    alias: microscope_image_corrector
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: string
  related_empiar_entry:
    name: related_empiar_entry
    description: EMPIAR entry the raw data for this tilt series was deposited in (e.g.,
      EMPIAR-10988)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.related_empiar_entry
    rank: 1000
    alias: related_empiar_entry
    owner: TiltSeries
    domain_of:
    - TiltSeries
    range: string
    pattern: ^EMPIAR-\d+$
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
    owner: TiltSeries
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
    owner: TiltSeries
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
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: TiltSeries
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
    owner: TiltSeries
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: TiltSeries
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>