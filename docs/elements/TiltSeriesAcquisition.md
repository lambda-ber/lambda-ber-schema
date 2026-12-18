

# Class: TiltSeriesAcquisition 


_How one electron tilt series was collected: the tilt range, increment, scheme and axis, and the dose. The same fields sit on ExperimentRun for a run described without TiltSeries rows._





URI: [lambda:TiltSeriesAcquisition](http://w3id.org/lambda/TiltSeriesAcquisition)





```mermaid
 classDiagram
    class TiltSeriesAcquisition
    click TiltSeriesAcquisition href "../TiltSeriesAcquisition/"
      AttributeGroup <|-- TiltSeriesAcquisition
        click AttributeGroup href "../AttributeGroup/"
      
      TiltSeriesAcquisition : description
        
      TiltSeriesAcquisition : dose_per_tilt
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : dose_per_tilt
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : dual_tilt_axis_rotation
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : dual_tilt_axis_rotation
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : number_of_tilt_images
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : number_of_tilt_images
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : tilt_angle_increment
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : tilt_angle_increment
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : tilt_angle_max
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : tilt_angle_max
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : tilt_angle_min
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : tilt_angle_min
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : tilt_axis_angle
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : tilt_axis_angle
        click QuantityValue href "../QuantityValue/"
    

        
      TiltSeriesAcquisition : tilting_scheme
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" TiltingSchemeEnum : tilting_scheme
        click TiltingSchemeEnum href "../TiltingSchemeEnum/"
    

        
      TiltSeriesAcquisition : total_dose
        
          
    
        
        
        TiltSeriesAcquisition --> "0..1" QuantityValue : total_dose
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **TiltSeriesAcquisition**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [tilting_scheme](tilting_scheme.md) | 0..1 <br/> [TiltingSchemeEnum](TiltingSchemeEnum.md) | Stage tilting scheme used to collect the tilt series | direct |
| [tilt_angle_min](tilt_angle_min.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Lowest (most negative) tilt angle in the tilt series, typically specified in ... | direct |
| [tilt_angle_max](tilt_angle_max.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Highest (most positive) tilt angle in the tilt series, typically specified in... | direct |
| [tilt_angle_increment](tilt_angle_increment.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Tilt angle increment between successive tilt steps, typically specified in de... | direct |
| [tilt_axis_angle](tilt_axis_angle.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | In-plane azimuth of the tilt axis relative to the detector x-axis, typically ... | direct |
| [number_of_tilt_images](number_of_tilt_images.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of images collected in the tilt series | direct |
| [dose_per_tilt](dose_per_tilt.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Electron dose applied at each tilt step, typically specified in e-/Angstrom^2 | direct |
| [total_dose](total_dose.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total electron dose over the whole tilt series, typically specified in e-/Ang... | direct |
| [dual_tilt_axis_rotation](dual_tilt_axis_rotation.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rotation between the two tilt axes in a dual-axis acquisition, typically spec... | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [TiltSeries](TiltSeries.md) | [acquisition](acquisition.md) | range | [TiltSeriesAcquisition](TiltSeriesAcquisition.md) |







## Comments

* EM-specific. A probe-neutral group shared with X-ray micro-CT is proposed in #146; this class can become its electron specialization.
* Corresponds to the portal Tiltseries fields tilt_min, tilt_max, tilt_step, tilting_scheme (free text there), tilt_axis and total_flux.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:TiltSeriesAcquisition |
| native | lambda:TiltSeriesAcquisition |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: TiltSeriesAcquisition
description: 'How one electron tilt series was collected: the tilt range, increment,
  scheme and axis, and the dose. The same fields sit on ExperimentRun for a run described
  without TiltSeries rows.'
comments:
- 'EM-specific. A probe-neutral group shared with X-ray micro-CT is proposed in #146;
  this class can become its electron specialization.'
- Corresponds to the portal Tiltseries fields tilt_min, tilt_max, tilt_step, tilting_scheme
  (free text there), tilt_axis and total_flux.
from_schema: http://w3id.org/lambda/
is_a: AttributeGroup
attributes:
  tilting_scheme:
    name: tilting_scheme
    description: Stage tilting scheme used to collect the tilt series
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tiltseries.tilting_scheme
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: TiltingSchemeEnum
  tilt_angle_min:
    name: tilt_angle_min
    description: Lowest (most negative) tilt angle in the tilt series, typically specified
      in degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.tilt_angle_min
    - mmCIF:_em_tomography.axis1_min_angle
    - cdp:Tiltseries.tilt_min
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_angle_max:
    name: tilt_angle_max
    description: Highest (most positive) tilt angle in the tilt series, typically
      specified in degrees. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.tilt_angle_max
    - mmCIF:_em_tomography.axis1_max_angle
    - cdp:Tiltseries.tilt_max
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_angle_increment:
    name: tilt_angle_increment
    description: Tilt angle increment between successive tilt steps, typically specified
      in degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_tomography.axis1_angle_increment
    - cdp:Tiltseries.tilt_step
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_axis_angle:
    name: tilt_axis_angle
    description: In-plane azimuth of the tilt axis relative to the detector x-axis,
      typically specified in degrees. Required for tilt series alignment and reconstruction.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.tilt_axis
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  number_of_tilt_images:
    name: number_of_tilt_images
    description: Number of images collected in the tilt series
    comments:
    - Record the actual count, since tilts are often skipped or discarded.
    - A QuantityValue, with unit images, to match ExperimentRun.number_of_tilt_images.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  dose_per_tilt:
    name: dose_per_tilt
    description: Electron dose applied at each tilt step, typically specified in e-/Angstrom^2.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Use total_dose for the dose across the whole tilt series.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - mmCIF:_em_image_recording.avg_electron_dose_per_image
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  total_dose:
    name: total_dose
    description: Total electron dose over the whole tilt series, typically specified
      in e-/Angstrom^2. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    comments:
    - Corresponds to total_flux on a portal Tiltseries.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.total_flux
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    - DataCollectionStrategy
    range: QuantityValue
    inlined: true
  dual_tilt_axis_rotation:
    name: dual_tilt_axis_rotation
    description: Rotation between the two tilt axes in a dual-axis acquisition, typically
      specified in degrees. Omit for the far more common single-axis case.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_tomography.dual_tilt_axis_rotation
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: TiltSeriesAcquisition
description: 'How one electron tilt series was collected: the tilt range, increment,
  scheme and axis, and the dose. The same fields sit on ExperimentRun for a run described
  without TiltSeries rows.'
comments:
- 'EM-specific. A probe-neutral group shared with X-ray micro-CT is proposed in #146;
  this class can become its electron specialization.'
- Corresponds to the portal Tiltseries fields tilt_min, tilt_max, tilt_step, tilting_scheme
  (free text there), tilt_axis and total_flux.
from_schema: http://w3id.org/lambda/
is_a: AttributeGroup
attributes:
  tilting_scheme:
    name: tilting_scheme
    description: Stage tilting scheme used to collect the tilt series
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Tiltseries.tilting_scheme
    alias: tilting_scheme
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: TiltingSchemeEnum
  tilt_angle_min:
    name: tilt_angle_min
    description: Lowest (most negative) tilt angle in the tilt series, typically specified
      in degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.tilt_angle_min
    - mmCIF:_em_tomography.axis1_min_angle
    - cdp:Tiltseries.tilt_min
    alias: tilt_angle_min
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_angle_max:
    name: tilt_angle_max
    description: Highest (most positive) tilt angle in the tilt series, typically
      specified in degrees. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_imaging.tilt_angle_max
    - mmCIF:_em_tomography.axis1_max_angle
    - cdp:Tiltseries.tilt_max
    alias: tilt_angle_max
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_angle_increment:
    name: tilt_angle_increment
    description: Tilt angle increment between successive tilt steps, typically specified
      in degrees. Data providers may specify alternative units by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_tomography.axis1_angle_increment
    - cdp:Tiltseries.tilt_step
    alias: tilt_angle_increment
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  tilt_axis_angle:
    name: tilt_axis_angle
    description: In-plane azimuth of the tilt axis relative to the detector x-axis,
      typically specified in degrees. Required for tilt series alignment and reconstruction.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.tilt_axis
    alias: tilt_axis_angle
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  number_of_tilt_images:
    name: number_of_tilt_images
    description: Number of images collected in the tilt series
    comments:
    - Record the actual count, since tilts are often skipped or discarded.
    - A QuantityValue, with unit images, to match ExperimentRun.number_of_tilt_images.
    from_schema: http://w3id.org/lambda/
    alias: number_of_tilt_images
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  dose_per_tilt:
    name: dose_per_tilt
    description: Electron dose applied at each tilt step, typically specified in e-/Angstrom^2.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    comments:
    - Use total_dose for the dose across the whole tilt series.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - mmCIF:_em_image_recording.avg_electron_dose_per_image
    alias: dose_per_tilt
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  total_dose:
    name: total_dose
    description: Total electron dose over the whole tilt series, typically specified
      in e-/Angstrom^2. Data providers may specify alternative units by including
      the unit in the QuantityValue.
    comments:
    - Corresponds to total_flux on a portal Tiltseries.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Tiltseries.total_flux
    alias: total_dose
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    - DataCollectionStrategy
    range: QuantityValue
    inlined: true
  dual_tilt_axis_rotation:
    name: dual_tilt_axis_rotation
    description: Rotation between the two tilt axes in a dual-axis acquisition, typically
      specified in degrees. Omit for the far more common single-axis case.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_tomography.dual_tilt_axis_rotation
    alias: dual_tilt_axis_rotation
    owner: TiltSeriesAcquisition
    domain_of:
    - ExperimentRun
    - TiltSeriesAcquisition
    range: QuantityValue
    inlined: true
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: TiltSeriesAcquisition
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>