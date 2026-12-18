

# Slot: image_type 


_Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields._





URI: [lambda:image_type](http://w3id.org/lambda/image_type)
Alias: image_type

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Movie](Movie.md) | Raw cryo-EM movie with frame-by-frame metadata for motion correction |  no  |
| [FluorescenceImage](FluorescenceImage.md) | Fluorescence microscopy image capturing specific molecular targets through fl... |  no  |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |
| [Micrograph](Micrograph.md) | Motion-corrected micrograph derived from movie |  no  |
| [Image2D](Image2D.md) | A 2D image (micrograph, diffraction pattern) |  no  |
| [Image](Image.md) | An image file from structural biology experiments |  no  |
| [Image3D](Image3D.md) | A 3D volume or tomogram |  no  |
| [XRFImage](XRFImage.md) | X-ray fluorescence (XRF) image showing elemental distribution |  no  |
| [OpticalImage](OpticalImage.md) | Visible light optical microscopy or photography image |  no  |
| [FTIRImage](FTIRImage.md) | Fourier Transform Infrared (FTIR) spectroscopy image capturing molecular comp... |  no  |






## Properties

* Range: [String](String.md)




## Comments

* Write it whenever an image record uses fields of an Image subclass, e.g. `image_type: Micrograph` for an image with `defocus_u`, or `image_type: Tomogram` for one with `processing`. A record without it loads as a plain Image, and the Python loader then rejects the subclass fields.
* Code that builds an image object need not set it: the generated classes fill it in from the class.
* A schema-wide slot rather than an Image attribute for the same reason as instrument_type (linkml/linkml#2107), and its value is the class name for the same reason (linkml/linkml#3836).

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:image_type |
| native | lambda:image_type |




## LinkML Source

<details>
```yaml
name: image_type
description: 'Which Image class this record is: `Image` or the name of one of its
  subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class,
  so an entry in a collection typed Image (Dataset.images) can carry the subclass''s
  fields.'
comments:
- 'Write it whenever an image record uses fields of an Image subclass, e.g. `image_type:
  Micrograph` for an image with `defocus_u`, or `image_type: Tomogram` for one with
  `processing`. A record without it loads as a plain Image, and the Python loader
  then rejects the subclass fields.'
- 'Code that builds an image object need not set it: the generated classes fill it
  in from the class.'
- A schema-wide slot rather than an Image attribute for the same reason as instrument_type
  (linkml/linkml#2107), and its value is the class name for the same reason (linkml/linkml#3836).
from_schema: http://w3id.org/lambda/
rank: 1000
designates_type: true
alias: image_type
domain_of:
- Image
range: string

```
</details>