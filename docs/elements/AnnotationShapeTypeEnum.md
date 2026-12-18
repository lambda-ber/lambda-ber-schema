# Enum: AnnotationShapeTypeEnum 




_Kind of geometry that represents a spatial annotation_



URI: [lambda:AnnotationShapeTypeEnum](http://w3id.org/lambda/AnnotationShapeTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| point | None | A list of positions |
| oriented_point | None | A list of positions, each with an orientation |
| segmentation_mask | None | A volume marking which voxels belong to the object |
| instance_segmentation_mask | None | A volume in which each instance of the object has its own label |
| instance_segmentation | None | A list of points, each labelled with the instance it belongs to |
| mesh | None | A surface mesh |
| global_caption | None | A text caption for the whole tomogram |
| annotation_caption | None | A text caption for each instance of another shape |




## Slots

| Name | Description |
| ---  | --- |
| [shape_type](shape_type.md) | Kind of geometry |





## Comments

* Values are the Biohub CryoET Data Portal's (SegmentationMask, OrientedPoint, Point, InstanceSegmentation, InstanceSegmentationMask, Mesh, GlobalCaption, AnnotationCaption), lower-cased with underscores.
* The portal defines the two caption shapes but had published none by 2026-12-16, so how a caption's text is stored is not settled here.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: AnnotationShapeTypeEnum
description: Kind of geometry that represents a spatial annotation
comments:
- Values are the Biohub CryoET Data Portal's (SegmentationMask, OrientedPoint, Point,
  InstanceSegmentation, InstanceSegmentationMask, Mesh, GlobalCaption, AnnotationCaption),
  lower-cased with underscores.
- The portal defines the two caption shapes but had published none by 2026-12-16,
  so how a caption's text is stored is not settled here.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  point:
    text: point
    description: A list of positions
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.Point
  oriented_point:
    text: oriented_point
    description: A list of positions, each with an orientation
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.OrientedPoint
  segmentation_mask:
    text: segmentation_mask
    description: A volume marking which voxels belong to the object
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.SegmentationMask
  instance_segmentation_mask:
    text: instance_segmentation_mask
    description: A volume in which each instance of the object has its own label
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.InstanceSegmentationMask
  instance_segmentation:
    text: instance_segmentation
    description: A list of points, each labelled with the instance it belongs to
    comments:
    - The portal's description says a volume, but every file it has published for
      this shape is NDJSON; its volumes are instance_segmentation_mask.
    close_mappings:
    - cdp:annotation_file_shape_type_enum.InstanceSegmentation
  mesh:
    text: mesh
    description: A surface mesh
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.Mesh
  global_caption:
    text: global_caption
    description: A text caption for the whole tomogram
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.GlobalCaption
  annotation_caption:
    text: annotation_caption
    description: A text caption for each instance of another shape
    exact_mappings:
    - cdp:annotation_file_shape_type_enum.AnnotationCaption

```
</details>