

# Class: AnnotationFileReconstructionAssociation 


_M:N link between an annotation's DataFile and the reconstruction whose coordinates it uses: a tomogram, or an alignment and voxel spacing that every tomogram made from them shares._





URI: [lambda:AnnotationFileReconstructionAssociation](http://w3id.org/lambda/AnnotationFileReconstructionAssociation)





```mermaid
 classDiagram
    class AnnotationFileReconstructionAssociation
    click AnnotationFileReconstructionAssociation href "../AnnotationFileReconstructionAssociation/"
      AnnotationFileReconstructionAssociation : alignment_id
        
          
    
        
        
        AnnotationFileReconstructionAssociation --> "0..1" TiltSeriesAlignment : alignment_id
        click TiltSeriesAlignment href "../TiltSeriesAlignment/"
    

        
      AnnotationFileReconstructionAssociation : file_id
        
          
    
        
        
        AnnotationFileReconstructionAssociation --> "1" DataFile : file_id
        click DataFile href "../DataFile/"
    

        
      AnnotationFileReconstructionAssociation : tomogram_id
        
          
    
        
        
        AnnotationFileReconstructionAssociation --> "0..1" Tomogram : tomogram_id
        click Tomogram href "../Tomogram/"
    

        
      AnnotationFileReconstructionAssociation : voxel_spacing
        
          
    
        
        
        AnnotationFileReconstructionAssociation --> "0..1" QuantityValue : voxel_spacing
        click QuantityValue href "../QuantityValue/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [file_id](file_id.md) | 1 <br/> [DataFile](DataFile.md) | Reference to the annotation's data file | direct |
| [tomogram_id](tomogram_id.md) | 0..1 <br/> [Tomogram](Tomogram.md) | A tomogram the file's coordinates or voxels can be read against directly | direct |
| [alignment_id](alignment_id.md) | 0..1 <br/> [TiltSeriesAlignment](TiltSeriesAlignment.md) | The alignment that sets the file's coordinate frame | direct |
| [voxel_spacing](voxel_spacing.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Voxel spacing of the grid the file's coordinates or voxels are on, typically ... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [annotation_file_reconstruction_associations](annotation_file_reconstruction_associations.md) | range | [AnnotationFileReconstructionAssociation](AnnotationFileReconstructionAssociation.md) |




## Rules


### 

| Rule Applied | Preconditions | Postconditions | Elseconditions |
|--------------|---------------|----------------|----------------|
| slot_conditions |```{'tomogram_id': {'value_presence': 'ABSENT'}}``` |```{'alignment_id': {'required': True}, 'voxel_spacing': {'required': True}}``` | |







## Comments

* At least one of tomogram_id and alignment_id is needed, and voxel_spacing too when there is no tomogram_id. linkml-validate and make test enforce that; the Pydantic models do not.
* Voxel coordinates need both a frame and a spacing. Tomograms from one alignment share a frame, but a file of voxel positions fits only those with its voxel spacing. A tomogram_id gives both (Tomogram.alignment_id and voxel_size). An alignment_id alone gives only the frame.
* The portal links an annotation file to an alignment and a voxel spacing. Add a row per tomogram where the tomograms are in the dataset.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:AnnotationFileReconstructionAssociation |
| native | lambda:AnnotationFileReconstructionAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AnnotationFileReconstructionAssociation
description: 'M:N link between an annotation''s DataFile and the reconstruction whose
  coordinates it uses: a tomogram, or an alignment and voxel spacing that every tomogram
  made from them shares.'
comments:
- At least one of tomogram_id and alignment_id is needed, and voxel_spacing too when
  there is no tomogram_id. linkml-validate and make test enforce that; the Pydantic
  models do not.
- Voxel coordinates need both a frame and a spacing. Tomograms from one alignment
  share a frame, but a file of voxel positions fits only those with its voxel spacing.
  A tomogram_id gives both (Tomogram.alignment_id and voxel_size). An alignment_id
  alone gives only the frame.
- The portal links an annotation file to an alignment and a voxel spacing. Add a row
  per tomogram where the tomograms are in the dataset.
from_schema: http://w3id.org/lambda/
attributes:
  file_id:
    name: file_id
    description: Reference to the annotation's data file
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  tomogram_id:
    name: tomogram_id
    description: A tomogram the file's coordinates or voxels can be read against directly
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - AnnotationFileReconstructionAssociation
    range: Tomogram
  alignment_id:
    name: alignment_id
    description: The alignment that sets the file's coordinate frame. Where tomogram_id
      is also given, it must be that tomogram's alignment.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
  voxel_spacing:
    name: voxel_spacing
    description: Voxel spacing of the grid the file's coordinates or voxels are on,
      typically specified in Angstroms. Data providers may specify alternative units
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - AnnotationFileReconstructionAssociation
    range: QuantityValue
    inlined: true
rules:
- preconditions:
    slot_conditions:
      tomogram_id:
        name: tomogram_id
        value_presence: ABSENT
  postconditions:
    slot_conditions:
      alignment_id:
        name: alignment_id
        required: true
      voxel_spacing:
        name: voxel_spacing
        required: true
  description: A file with no tomogram names the alignment and voxel spacing its coordinates
    use

```
</details>

### Induced

<details>
```yaml
name: AnnotationFileReconstructionAssociation
description: 'M:N link between an annotation''s DataFile and the reconstruction whose
  coordinates it uses: a tomogram, or an alignment and voxel spacing that every tomogram
  made from them shares.'
comments:
- At least one of tomogram_id and alignment_id is needed, and voxel_spacing too when
  there is no tomogram_id. linkml-validate and make test enforce that; the Pydantic
  models do not.
- Voxel coordinates need both a frame and a spacing. Tomograms from one alignment
  share a frame, but a file of voxel positions fits only those with its voxel spacing.
  A tomogram_id gives both (Tomogram.alignment_id and voxel_size). An alignment_id
  alone gives only the frame.
- The portal links an annotation file to an alignment and a voxel spacing. Add a row
  per tomogram where the tomograms are in the dataset.
from_schema: http://w3id.org/lambda/
attributes:
  file_id:
    name: file_id
    description: Reference to the annotation's data file
    from_schema: http://w3id.org/lambda/
    alias: file_id
    owner: AnnotationFileReconstructionAssociation
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  tomogram_id:
    name: tomogram_id
    description: A tomogram the file's coordinates or voxels can be read against directly
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tomogram_id
    owner: AnnotationFileReconstructionAssociation
    domain_of:
    - AnnotationFileReconstructionAssociation
    range: Tomogram
  alignment_id:
    name: alignment_id
    description: The alignment that sets the file's coordinate frame. Where tomogram_id
      is also given, it must be that tomogram's alignment.
    from_schema: http://w3id.org/lambda/
    alias: alignment_id
    owner: AnnotationFileReconstructionAssociation
    domain_of:
    - TiltSeriesAlignmentParameters
    - Tomogram
    - AnnotationFileReconstructionAssociation
    range: TiltSeriesAlignment
  voxel_spacing:
    name: voxel_spacing
    description: Voxel spacing of the grid the file's coordinates or voxels are on,
      typically specified in Angstroms. Data providers may specify alternative units
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: voxel_spacing
    owner: AnnotationFileReconstructionAssociation
    domain_of:
    - AnnotationFileReconstructionAssociation
    range: QuantityValue
    inlined: true
rules:
- preconditions:
    slot_conditions:
      tomogram_id:
        name: tomogram_id
        value_presence: ABSENT
  postconditions:
    slot_conditions:
      alignment_id:
        name: alignment_id
        required: true
      voxel_spacing:
        name: voxel_spacing
        required: true
  description: A file with no tomogram names the alignment and voxel spacing its coordinates
    use

```
</details>