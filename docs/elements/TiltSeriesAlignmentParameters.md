

# Class: TiltSeriesAlignmentParameters 


_The alignment parameters for one image of an aligned tilt series: its in-plane shift and rotation, and the tilt angle the alignment used. One row per image, keyed by the alignment and the image's tilt_index._





URI: [lambda:TiltSeriesAlignmentParameters](http://w3id.org/lambda/TiltSeriesAlignmentParameters)





```mermaid
 classDiagram
    class TiltSeriesAlignmentParameters
    click TiltSeriesAlignmentParameters href "../TiltSeriesAlignmentParameters/"
      TiltSeriesAlignmentParameters : alignment_id
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "1" TiltSeriesAlignment : alignment_id
        click TiltSeriesAlignment href "../TiltSeriesAlignment/"
    

        
      TiltSeriesAlignmentParameters : alignment_tilt_angle
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "0..1" QuantityValue : alignment_tilt_angle
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignmentParameters : in_plane_rotation
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "0..1" Matrix2x2 : in_plane_rotation
        click Matrix2x2 href "../Matrix2x2/"
    

        
      TiltSeriesAlignmentParameters : tilt_index
        
      TiltSeriesAlignmentParameters : volume_x_rotation
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "0..1" QuantityValue : volume_x_rotation
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignmentParameters : x_offset
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "0..1" QuantityValue : x_offset
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAlignmentParameters : y_offset
        
          
    
        
        
        TiltSeriesAlignmentParameters --> "0..1" QuantityValue : y_offset
        click QuantityValue href "../QuantityValue/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [alignment_id](alignment_id.md) | 1 <br/> [TiltSeriesAlignment](TiltSeriesAlignment.md) | The alignment these parameters belong to | direct |
| [tilt_index](tilt_index.md) | 1 <br/> [Integer](Integer.md) | Zero-based position of the image in the tilt-series stack, as ordered in the ... | direct |
| [x_offset](x_offset.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | In-plane shift along x of this image, typically specified in Angstroms | direct |
| [y_offset](y_offset.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | In-plane shift along y of this image, typically specified in Angstroms | direct |
| [in_plane_rotation](in_plane_rotation.md) | 0..1 <br/> [Matrix2x2](Matrix2x2.md) | In-plane rotation of this image, as a 2x2 rotation matrix | direct |
| [volume_x_rotation](volume_x_rotation.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rotation about the x-axis for this image, typically specified in degrees | direct |
| [alignment_tilt_angle](alignment_tilt_angle.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Tilt angle of this image as the alignment used it, refined or as given to the... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [tilt_series_alignment_parameters](tilt_series_alignment_parameters.md) | range | [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal PerSectionAlignmentParameters, whose z_index is tilt_index here.
* The portal's core schema also lists a per-section beam_tilt; its API and the TS_026 data do not carry one, so neither does this class.
* No id: like the association tables, it is keyed by alignment_id and tilt_index together, and a dataset should not hold two rows with the same pair.
* The image the row describes is the Image2D with the same tilt_index whose tilt_series_id is the alignment's tilt series.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:TiltSeriesAlignmentParameters |
| native | lambda:TiltSeriesAlignmentParameters |
| exact | cdp:PerSectionAlignmentParameters |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: TiltSeriesAlignmentParameters
description: 'The alignment parameters for one image of an aligned tilt series: its
  in-plane shift and rotation, and the tilt angle the alignment used. One row per
  image, keyed by the alignment and the image''s tilt_index.'
comments:
- Corresponds to a Biohub CryoET Data Portal PerSectionAlignmentParameters, whose
  z_index is tilt_index here.
- The portal's core schema also lists a per-section beam_tilt; its API and the TS_026
  data do not carry one, so neither does this class.
- 'No id: like the association tables, it is keyed by alignment_id and tilt_index
  together, and a dataset should not hold two rows with the same pair.'
- The image the row describes is the Image2D with the same tilt_index whose tilt_series_id
  is the alignment's tilt series.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters
attributes:
  alignment_id:
    name: alignment_id
    description: The alignment these parameters belong to
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
    required: true
  tilt_index:
    name: tilt_index
    description: Zero-based position of the image in the tilt-series stack, as ordered
      in the stack file; the same numbering as Image2D.tilt_index
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.z_index
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    - Image2D
    range: integer
    required: true
    minimum_value: 0
  x_offset:
    name: x_offset
    description: In-plane shift along x of this image, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.x_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  y_offset:
    name: y_offset
    description: In-plane shift along y of this image, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.y_offset
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  in_plane_rotation:
    name: in_plane_rotation
    description: In-plane rotation of this image, as a 2x2 rotation matrix
    comments:
    - A matrix, as in the portal's core schema and its data; the portal's API slot
      text calls it an angle in degrees. In TS_026 it encodes a rotation of about
      85 degrees, close to the tilt-axis angle, so it is not a small correction.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionAlignmentParameters.in_plane_rotation
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    range: Matrix2x2
    inlined: true
  volume_x_rotation:
    name: volume_x_rotation
    description: Rotation about the x-axis for this image, typically specified in
      degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.volume_x_rotation
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  alignment_tilt_angle:
    name: alignment_tilt_angle
    description: Tilt angle of this image as the alignment used it, refined or as
      given to the alignment, typically specified in degrees. Data providers may specify
      alternative units by including the unit in the QuantityValue.
    comments:
    - Corresponds to tilt_angle on a portal PerSectionAlignmentParameters. Image2D.tilt_angle
      is the nominal angle the microscope reported; this one belongs to the alignment,
      and tomograms reconstructed from different alignments may use different values.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.tilt_angle
    rank: 1000
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: TiltSeriesAlignmentParameters
description: 'The alignment parameters for one image of an aligned tilt series: its
  in-plane shift and rotation, and the tilt angle the alignment used. One row per
  image, keyed by the alignment and the image''s tilt_index.'
comments:
- Corresponds to a Biohub CryoET Data Portal PerSectionAlignmentParameters, whose
  z_index is tilt_index here.
- The portal's core schema also lists a per-section beam_tilt; its API and the TS_026
  data do not carry one, so neither does this class.
- 'No id: like the association tables, it is keyed by alignment_id and tilt_index
  together, and a dataset should not hold two rows with the same pair.'
- The image the row describes is the Image2D with the same tilt_index whose tilt_series_id
  is the alignment's tilt series.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:PerSectionAlignmentParameters
attributes:
  alignment_id:
    name: alignment_id
    description: The alignment these parameters belong to
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: alignment_id
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
    required: true
  tilt_index:
    name: tilt_index
    description: Zero-based position of the image in the tilt-series stack, as ordered
      in the stack file; the same numbering as Image2D.tilt_index
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.z_index
    rank: 1000
    alias: tilt_index
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    - Image2D
    range: integer
    required: true
    minimum_value: 0
  x_offset:
    name: x_offset
    description: In-plane shift along x of this image, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.x_offset
    rank: 1000
    alias: x_offset
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  y_offset:
    name: y_offset
    description: In-plane shift along y of this image, typically specified in Angstroms.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.y_offset
    rank: 1000
    alias: y_offset
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  in_plane_rotation:
    name: in_plane_rotation
    description: In-plane rotation of this image, as a 2x2 rotation matrix
    comments:
    - A matrix, as in the portal's core schema and its data; the portal's API slot
      text calls it an angle in degrees. In TS_026 it encodes a rotation of about
      85 degrees, close to the tilt-axis angle, so it is not a small correction.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:PerSectionAlignmentParameters.in_plane_rotation
    rank: 1000
    alias: in_plane_rotation
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    range: Matrix2x2
    inlined: true
  volume_x_rotation:
    name: volume_x_rotation
    description: Rotation about the x-axis for this image, typically specified in
      degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.volume_x_rotation
    rank: 1000
    alias: volume_x_rotation
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true
  alignment_tilt_angle:
    name: alignment_tilt_angle
    description: Tilt angle of this image as the alignment used it, refined or as
      given to the alignment, typically specified in degrees. Data providers may specify
      alternative units by including the unit in the QuantityValue.
    comments:
    - Corresponds to tilt_angle on a portal PerSectionAlignmentParameters. Image2D.tilt_angle
      is the nominal angle the microscope reported; this one belongs to the alignment,
      and tomograms reconstructed from different alignments may use different values.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:PerSectionAlignmentParameters.tilt_angle
    rank: 1000
    alias: alignment_tilt_angle
    owner: TiltSeriesAlignmentParameters
    domain_of:
    - TiltSeriesAlignmentParameters
    range: QuantityValue
    inlined: true

```
</details>