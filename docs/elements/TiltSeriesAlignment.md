

# Class: TiltSeriesAlignment 


_One alignment of a tilt series: the transforms that register its images to a common frame so a tomogram can be reconstructed. A tilt series can have several, and each tomogram names the one it was reconstructed from in Tomogram.alignment_id._





URI: [lambda:TiltSeriesAlignment](http://w3id.org/lambda/TiltSeriesAlignment)





```mermaid
 classDiagram
    class TiltSeriesAlignment
    click TiltSeriesAlignment href "../TiltSeriesAlignment/"
      NamedThing <|-- TiltSeriesAlignment
        click NamedThing href "../NamedThing/"
      
      TiltSeriesAlignment : additional_metrics
        
          
    
        
        
        TiltSeriesAlignment --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : additional_properties
        
          
    
        
        
        TiltSeriesAlignment --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      TiltSeriesAlignment : affine_transformation_matrix
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" Matrix4x4 : affine_transformation_matrix
        click Matrix4x4 href "../Matrix4x4/"
    

        
      TiltSeriesAlignment : alignment_method
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" AlignmentMethodEnum : alignment_method
        click AlignmentMethodEnum href "../AlignmentMethodEnum/"
    

        
      TiltSeriesAlignment : alignment_type
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" AlignmentTypeEnum : alignment_type
        click AlignmentTypeEnum href "../AlignmentTypeEnum/"
    

        
      TiltSeriesAlignment : description
        
      TiltSeriesAlignment : file_ids
        
          
    
        
        
        TiltSeriesAlignment --> "*" DataFile : file_ids
        click DataFile href "../DataFile/"
    

        
      TiltSeriesAlignment : id
        
      TiltSeriesAlignment : software_name
        
      TiltSeriesAlignment : tilt_offset
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : tilt_offset
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : tilt_series_id
        
          
    
        
        
        TiltSeriesAlignment --> "1" TiltSeries : tilt_series_id
        click TiltSeries href "../TiltSeries/"
    

        
      TiltSeriesAlignment : title
        
      TiltSeriesAlignment : volume_dimension_x
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_dimension_x
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : volume_dimension_y
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_dimension_y
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : volume_dimension_z
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_dimension_z
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : volume_offset_x
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_offset_x
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : volume_offset_y
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_offset_y
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : volume_offset_z
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : volume_offset_z
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignment : workflow_id
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" WorkflowRun : workflow_id
        click WorkflowRun href "../WorkflowRun/"
    

        
      TiltSeriesAlignment : x_rotation_offset
        
          
    
        
        
        TiltSeriesAlignment --> "0..1" QuantityValue : x_rotation_offset
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **TiltSeriesAlignment**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [tilt_series_id](tilt_series_id.md) | 1 <br/> [TiltSeries](TiltSeries.md) | The tilt series this alignment registers | direct |
| [alignment_type](alignment_type.md) | 0..1 <br/> [AlignmentTypeEnum](AlignmentTypeEnum.md) | Whether only a rigid alignment of each image is available (global_alignment) ... | direct |
| [alignment_method](alignment_method.md) | 0..1 <br/> [AlignmentMethodEnum](AlignmentMethodEnum.md) | What the alignment was computed from | direct |
| [software_name](software_name.md) | 0..1 <br/> [String](String.md) | Software that produced the alignment (e | direct |
| [workflow_id](workflow_id.md) | 0..1 <br/> [WorkflowRun](WorkflowRun.md) | The workflow run that produced this alignment | direct |
| [file_ids](file_ids.md) | * <br/> [DataFile](DataFile.md) | Files holding the alignment, such as IMOD  | direct |
| [volume_dimension_x](volume_dimension_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Size along x of the volume this alignment reconstructs into, typically specif... | direct |
| [volume_dimension_y](volume_dimension_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Size along y of the volume this alignment reconstructs into, typically specif... | direct |
| [volume_dimension_z](volume_dimension_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Size along z of the volume this alignment reconstructs into, typically specif... | direct |
| [volume_offset_x](volume_offset_x.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Shift along x of the reconstruction volume, typically specified in Angstroms | direct |
| [volume_offset_y](volume_offset_y.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Shift along y of the reconstruction volume, typically specified in Angstroms | direct |
| [volume_offset_z](volume_offset_z.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Shift along z of the reconstruction volume, typically specified in Angstroms | direct |
| [x_rotation_offset](x_rotation_offset.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Additional rotation of the reconstruction volume about its x-axis, typically ... | direct |
| [tilt_offset](tilt_offset.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Additional tilt offset, typically specified in degrees | direct |
| [affine_transformation_matrix](affine_transformation_matrix.md) | 0..1 <br/> [Matrix4x4](Matrix4x4.md) | A 4x4 homogeneous affine transformation of the volume, such as the flip or ro... | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [tilt_series_alignments](tilt_series_alignments.md) | range | [TiltSeriesAlignment](TiltSeriesAlignment.md) |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | [alignment_id](alignment_id.md) | range | [TiltSeriesAlignment](TiltSeriesAlignment.md) |
| [Tomogram](Tomogram.md) | [alignment_id](alignment_id.md) | range | [TiltSeriesAlignment](TiltSeriesAlignment.md) |
| [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) | [alignment_id](alignment_id.md) | range | [TiltSeriesAlignment](TiltSeriesAlignment.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal Alignment. Its per-section parameters are TiltSeriesAlignmentParameters rows that name this alignment in alignment_id.
* The portal's alignment sidecar also gives a format (e.g., IMOD): record the producing tool in software_name and the file conventions in the file_format of the files in file_ids.
* The CETS standard (TomoBabel) models an alignment as an ordered sequence of transforms between named coordinate systems, and its core Affine is 3x3, so the 4x4 matrix here does not map onto it directly. A CETS mapping is left until its converter profiles settle; see docs/background/tomobabel-cets.md.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:TiltSeriesAlignment |
| native | lambda:TiltSeriesAlignment |
| exact | cdp:Alignment |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: TiltSeriesAlignment
description: 'One alignment of a tilt series: the transforms that register its images
  to a common frame so a tomogram can be reconstructed. A tilt series can have several,
  and each tomogram names the one it was reconstructed from in Tomogram.alignment_id.'
comments:
- Corresponds to a Biohub CryoET Data Portal Alignment. Its per-section parameters
  are TiltSeriesAlignmentParameters rows that name this alignment in alignment_id.
- 'The portal''s alignment sidecar also gives a format (e.g., IMOD): record the producing
  tool in software_name and the file conventions in the file_format of the files in
  file_ids.'
- The CETS standard (TomoBabel) models an alignment as an ordered sequence of transforms
  between named coordinate systems, and its core Affine is 3x3, so the 4x4 matrix
  here does not map onto it directly. A CETS mapping is left until its converter profiles
  settle; see docs/background/tomobabel-cets.md.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  tilt_series_id:
    name: tilt_series_id
    description: The tilt series this alignment registers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    - Image2D
    - Tomogram
    range: TiltSeries
    required: true
  alignment_type:
    name: alignment_type
    description: Whether only a rigid alignment of each image is available (global_alignment)
      or a non-rigid one too (local_alignment)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.alignment_type
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: AlignmentTypeEnum
  alignment_method:
    name: alignment_method
    description: What the alignment was computed from
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.alignment_method
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: AlignmentMethodEnum
  software_name:
    name: software_name
    description: Software that produced the alignment (e.g., IMOD, AreTomo)
    from_schema: http://w3id.org/lambda/
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    range: string
  workflow_id:
    name: workflow_id
    description: The workflow run that produced this alignment
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
  file_ids:
    name: file_ids
    description: Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo
      .aln
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: DataFile
    multivalued: true
  volume_dimension_x:
    name: volume_dimension_x
    description: Size along x of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    comments:
    - 'Corresponds to volume_x_dimension (and _y, _z) on a portal Alignment. The portal''s
      class text says voxels, but its fields and data are in Angstroms: TS_026''s
      12940.8 is its tomogram''s 960 voxels times 13.48 Angstroms.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_x_dimension
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_dimension_y:
    name: volume_dimension_y
    description: Size along y of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_y_dimension
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_dimension_z:
    name: volume_dimension_z
    description: Size along z of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_z_dimension
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_x:
    name: volume_offset_x
    description: Shift along x of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    comments:
    - Corresponds to volume_x_offset (and _y, _z) on a portal Alignment, which describes
      it as relative to the canonical tomogram.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_x_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_y:
    name: volume_offset_y
    description: Shift along y of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_y_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_z:
    name: volume_offset_z
    description: Shift along z of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_z_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  x_rotation_offset:
    name: x_rotation_offset
    description: Additional rotation of the reconstruction volume about its x-axis,
      typically specified in degrees. Data providers may specify alternative units
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.x_rotation_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  tilt_offset:
    name: tilt_offset
    description: Additional tilt offset, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.tilt_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  affine_transformation_matrix:
    name: affine_transformation_matrix
    description: A 4x4 homogeneous affine transformation of the volume, such as the
      flip or rotation the portal records for an author-submitted tomogram. Omitted
      means none was recorded; the portal's default is the identity.
    comments:
    - Copied as the source gives it. Neither the portal nor this schema fixes the
      direction of the mapping, the axis order, the origin or the handedness, so two
      matrices from different sources are not comparable on their values alone.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Alignment.affine_transformation_matrix
    rank: 1000
    domain_of:
    - TiltSeriesAlignment
    range: Matrix4x4
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: TiltSeriesAlignment
description: 'One alignment of a tilt series: the transforms that register its images
  to a common frame so a tomogram can be reconstructed. A tilt series can have several,
  and each tomogram names the one it was reconstructed from in Tomogram.alignment_id.'
comments:
- Corresponds to a Biohub CryoET Data Portal Alignment. Its per-section parameters
  are TiltSeriesAlignmentParameters rows that name this alignment in alignment_id.
- 'The portal''s alignment sidecar also gives a format (e.g., IMOD): record the producing
  tool in software_name and the file conventions in the file_format of the files in
  file_ids.'
- The CETS standard (TomoBabel) models an alignment as an ordered sequence of transforms
  between named coordinate systems, and its core Affine is 3x3, so the 4x4 matrix
  here does not map onto it directly. A CETS mapping is left until its converter profiles
  settle; see docs/background/tomobabel-cets.md.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Alignment
is_a: NamedThing
attributes:
  tilt_series_id:
    name: tilt_series_id
    description: The tilt series this alignment registers
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tilt_series_id
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    - Image2D
    - Tomogram
    range: TiltSeries
    required: true
  alignment_type:
    name: alignment_type
    description: Whether only a rigid alignment of each image is available (global_alignment)
      or a non-rigid one too (local_alignment)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.alignment_type
    rank: 1000
    alias: alignment_type
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: AlignmentTypeEnum
  alignment_method:
    name: alignment_method
    description: What the alignment was computed from
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.alignment_method
    rank: 1000
    alias: alignment_method
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: AlignmentMethodEnum
  software_name:
    name: software_name
    description: Software that produced the alignment (e.g., IMOD, AreTomo)
    from_schema: http://w3id.org/lambda/
    alias: software_name
    owner: TiltSeriesAlignment
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    range: string
  workflow_id:
    name: workflow_id
    description: The workflow run that produced this alignment
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: workflow_id
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
  file_ids:
    name: file_ids
    description: Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo
      .aln
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: file_ids
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: DataFile
    multivalued: true
  volume_dimension_x:
    name: volume_dimension_x
    description: Size along x of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    comments:
    - 'Corresponds to volume_x_dimension (and _y, _z) on a portal Alignment. The portal''s
      class text says voxels, but its fields and data are in Angstroms: TS_026''s
      12940.8 is its tomogram''s 960 voxels times 13.48 Angstroms.'
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_x_dimension
    rank: 1000
    alias: volume_dimension_x
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_dimension_y:
    name: volume_dimension_y
    description: Size along y of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_y_dimension
    rank: 1000
    alias: volume_dimension_y
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_dimension_z:
    name: volume_dimension_z
    description: Size along z of the volume this alignment reconstructs into, typically
      specified in Angstroms. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_z_dimension
    rank: 1000
    alias: volume_dimension_z
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_x:
    name: volume_offset_x
    description: Shift along x of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    comments:
    - Corresponds to volume_x_offset (and _y, _z) on a portal Alignment, which describes
      it as relative to the canonical tomogram.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_x_offset
    rank: 1000
    alias: volume_offset_x
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_y:
    name: volume_offset_y
    description: Shift along y of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_y_offset
    rank: 1000
    alias: volume_offset_y
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  volume_offset_z:
    name: volume_offset_z
    description: Shift along z of the reconstruction volume, typically specified in
      Angstroms. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.volume_z_offset
    rank: 1000
    alias: volume_offset_z
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  x_rotation_offset:
    name: x_rotation_offset
    description: Additional rotation of the reconstruction volume about its x-axis,
      typically specified in degrees. Data providers may specify alternative units
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.x_rotation_offset
    rank: 1000
    alias: x_rotation_offset
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  tilt_offset:
    name: tilt_offset
    description: Additional tilt offset, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Alignment.tilt_offset
    rank: 1000
    alias: tilt_offset
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: QuantityValue
    inlined: true
  affine_transformation_matrix:
    name: affine_transformation_matrix
    description: A 4x4 homogeneous affine transformation of the volume, such as the
      flip or rotation the portal records for an author-submitted tomogram. Omitted
      means none was recorded; the portal's default is the identity.
    comments:
    - Copied as the source gives it. Neither the portal nor this schema fixes the
      direction of the mapping, the axis order, the origin or the handedness, so two
      matrices from different sources are not comparable on their values alone.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Alignment.affine_transformation_matrix
    rank: 1000
    alias: affine_transformation_matrix
    owner: TiltSeriesAlignment
    domain_of:
    - TiltSeriesAlignment
    range: Matrix4x4
    inlined: true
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
    owner: TiltSeriesAlignment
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
    owner: TiltSeriesAlignment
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
    owner: TiltSeriesAlignment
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
    owner: TiltSeriesAlignment
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: TiltSeriesAlignment
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>