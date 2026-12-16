

# Class: AnnotationShapeFileAssociation 


_M:N link between AnnotationShape and the DataFile that holds its geometry. A shape can have several files with the same content, such as a mask as both MRC and OME-Zarr, and one mask file can serve several shapes under different labels._





URI: [lambda:AnnotationShapeFileAssociation](http://w3id.org/lambda/AnnotationShapeFileAssociation)





```mermaid
 classDiagram
    class AnnotationShapeFileAssociation
    click AnnotationShapeFileAssociation href "../AnnotationShapeFileAssociation/"
      AnnotationShapeFileAssociation : file_id
        
          
    
        
        
        AnnotationShapeFileAssociation --> "1" DataFile : file_id
        click DataFile href "../DataFile/"
    

        
      AnnotationShapeFileAssociation : mask_label
        
      AnnotationShapeFileAssociation : shape_id
        
          
    
        
        
        AnnotationShapeFileAssociation --> "1" AnnotationShape : shape_id
        click AnnotationShape href "../AnnotationShape/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [shape_id](shape_id.md) | 1 <br/> [AnnotationShape](AnnotationShape.md) | Reference to the annotation shape | direct |
| [file_id](file_id.md) | 1 <br/> [DataFile](DataFile.md) | Reference to the data file | direct |
| [mask_label](mask_label.md) | 0..1 <br/> [Integer](Integer.md) | Voxel value that marks the annotated object, for a mask file that labels seve... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [annotation_shape_file_associations](annotation_shape_file_associations.md) | range | [AnnotationShapeFileAssociation](AnnotationShapeFileAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:AnnotationShapeFileAssociation |
| native | lambda:AnnotationShapeFileAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AnnotationShapeFileAssociation
description: M:N link between AnnotationShape and the DataFile that holds its geometry.
  A shape can have several files with the same content, such as a mask as both MRC
  and OME-Zarr, and one mask file can serve several shapes under different labels.
from_schema: http://w3id.org/lambda/
attributes:
  shape_id:
    name: shape_id
    description: Reference to the annotation shape
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - AnnotationShapeFileAssociation
    range: AnnotationShape
    required: true
  file_id:
    name: file_id
    description: Reference to the data file
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  mask_label:
    name: mask_label
    description: Voxel value that marks the annotated object, for a mask file that
      labels several kinds of object. Omit it for a mask of one kind.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - AnnotationShapeFileAssociation
    range: integer

```
</details>

### Induced

<details>
```yaml
name: AnnotationShapeFileAssociation
description: M:N link between AnnotationShape and the DataFile that holds its geometry.
  A shape can have several files with the same content, such as a mask as both MRC
  and OME-Zarr, and one mask file can serve several shapes under different labels.
from_schema: http://w3id.org/lambda/
attributes:
  shape_id:
    name: shape_id
    description: Reference to the annotation shape
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: shape_id
    owner: AnnotationShapeFileAssociation
    domain_of:
    - AnnotationShapeFileAssociation
    range: AnnotationShape
    required: true
  file_id:
    name: file_id
    description: Reference to the data file
    from_schema: http://w3id.org/lambda/
    alias: file_id
    owner: AnnotationShapeFileAssociation
    domain_of:
    - TiltSeries
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - AnnotationShapeFileAssociation
    - AnnotationFileReconstructionAssociation
    range: DataFile
    required: true
  mask_label:
    name: mask_label
    description: Voxel value that marks the annotated object, for a mask file that
      labels several kinds of object. Omit it for a mask of one kind.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: mask_label
    owner: AnnotationShapeFileAssociation
    domain_of:
    - AnnotationShapeFileAssociation
    range: integer

```
</details>