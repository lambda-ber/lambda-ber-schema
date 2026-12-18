

# Class: RefinementParameters 


_Parameters specific to 3D refinement workflows_





URI: [lambda:RefinementParameters](http://w3id.org/lambda/RefinementParameters)





```mermaid
 classDiagram
    class RefinementParameters
    click RefinementParameters href "../RefinementParameters/"
      AttributeGroup <|-- RefinementParameters
        click AttributeGroup href "../AttributeGroup/"
      
      RefinementParameters : axial_symmetry
        
      RefinementParameters : box_size
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : box_size
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : description
        
      RefinementParameters : gold_standard
        
      RefinementParameters : helical_rise
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : helical_rise
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : helical_twist
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : helical_twist
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : map_sharpening_bfactor
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : map_sharpening_bfactor
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : pixel_size
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : pixel_size
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : resolution_0_143
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : resolution_0_143
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : resolution_0_5
        
          
    
        
        
        RefinementParameters --> "0..1" QuantityValue : resolution_0_5
        click QuantityValue href "../QuantityValue/"
    

        
      RefinementParameters : split_strategy
        
      RefinementParameters : symmetry
        
          
    
        
        
        RefinementParameters --> "0..1" SymmetryEnum : symmetry
        click SymmetryEnum href "../SymmetryEnum/"
    

        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **RefinementParameters**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [symmetry](symmetry.md) | 0..1 <br/> [SymmetryEnum](SymmetryEnum.md) | Symmetry applied (C1, Cn, Dn, T, O, I) | direct |
| [pixel_size](pixel_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Pixel size, typically specified in Angstroms per pixel | direct |
| [box_size](box_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Box size in pixels | direct |
| [gold_standard](gold_standard.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether gold-standard refinement was used | direct |
| [split_strategy](split_strategy.md) | 0..1 <br/> [String](String.md) | Strategy for data splitting | direct |
| [resolution_0_143](resolution_0_143.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Resolution at FSC=0 | direct |
| [resolution_0_5](resolution_0_5.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Resolution at FSC=0 | direct |
| [map_sharpening_bfactor](map_sharpening_bfactor.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | B-factor used for map sharpening, typically specified in Angstroms squared (Å... | direct |
| [helical_rise](helical_rise.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Axial rise per subunit for a helical reconstruction, in angstroms | direct |
| [helical_twist](helical_twist.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Angular rotation per subunit for a helical reconstruction, in degrees | direct |
| [axial_symmetry](axial_symmetry.md) | 0..1 <br/> [String](String.md) | Point symmetry about the helical axis (C1, C3, D2) | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [WorkflowRun](WorkflowRun.md) | [refinement_params](refinement_params.md) | range | [RefinementParameters](RefinementParameters.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:RefinementParameters |
| native | lambda:RefinementParameters |
| related | IHMCIF:_ihm_model_representation, IHMCIF:_ihm_model_representation_details, IHMCIF:_ihm_model_list, IHMCIF:_ihm_ensemble_info |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: RefinementParameters
description: Parameters specific to 3D refinement workflows
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_model_representation
- IHMCIF:_ihm_model_representation_details
- IHMCIF:_ihm_model_list
- IHMCIF:_ihm_ensemble_info
is_a: AttributeGroup
attributes:
  symmetry:
    name: symmetry
    description: Symmetry applied (C1, Cn, Dn, T, O, I)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.symmetry_type
    rank: 1000
    domain_of:
    - RefinementParameters
    range: SymmetryEnum
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms per pixel. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeries
    - Image
    - RefinementParameters
    range: QuantityValue
    inlined: true
  box_size:
    name: box_size
    description: Box size in pixels
    from_schema: http://w3id.org/lambda/
    domain_of:
    - ParticlePickingParameters
    - RefinementParameters
    range: QuantityValue
    inlined: true
  gold_standard:
    name: gold_standard
    description: Whether gold-standard refinement was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - RefinementParameters
    range: boolean
  split_strategy:
    name: split_strategy
    description: Strategy for data splitting
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - RefinementParameters
    range: string
  resolution_0_143:
    name: resolution_0_143
    description: Resolution at FSC=0.143, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.resolution
    rank: 1000
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  resolution_0_5:
    name: resolution_0_5
    description: Resolution at FSC=0.5, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  map_sharpening_bfactor:
    name: map_sharpening_bfactor
    description: B-factor used for map sharpening, typically specified in Angstroms
      squared (Å²). Data providers may specify alternative units by including the
      unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  helical_rise:
    name: helical_rise
    description: Axial rise per subunit for a helical reconstruction, in angstroms
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.axial_rise_per_subunit
    rank: 1000
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  helical_twist:
    name: helical_twist
    description: Angular rotation per subunit for a helical reconstruction, in degrees
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.angular_rotation_per_subunit
    rank: 1000
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  axial_symmetry:
    name: axial_symmetry
    description: Point symmetry about the helical axis (C1, C3, D2)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.axial_symmetry
    rank: 1000
    domain_of:
    - RefinementParameters
    range: string

```
</details>

### Induced

<details>
```yaml
name: RefinementParameters
description: Parameters specific to 3D refinement workflows
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_model_representation
- IHMCIF:_ihm_model_representation_details
- IHMCIF:_ihm_model_list
- IHMCIF:_ihm_ensemble_info
is_a: AttributeGroup
attributes:
  symmetry:
    name: symmetry
    description: Symmetry applied (C1, Cn, Dn, T, O, I)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.symmetry_type
    rank: 1000
    alias: symmetry
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: SymmetryEnum
  pixel_size:
    name: pixel_size
    description: Pixel size, typically specified in Angstroms per pixel. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: pixel_size
    owner: RefinementParameters
    domain_of:
    - TiltSeries
    - Image
    - RefinementParameters
    range: QuantityValue
    inlined: true
  box_size:
    name: box_size
    description: Box size in pixels
    from_schema: http://w3id.org/lambda/
    alias: box_size
    owner: RefinementParameters
    domain_of:
    - ParticlePickingParameters
    - RefinementParameters
    range: QuantityValue
    inlined: true
  gold_standard:
    name: gold_standard
    description: Whether gold-standard refinement was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: gold_standard
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: boolean
  split_strategy:
    name: split_strategy
    description: Strategy for data splitting
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: split_strategy
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: string
  resolution_0_143:
    name: resolution_0_143
    description: Resolution at FSC=0.143, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.resolution
    rank: 1000
    alias: resolution_0_143
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  resolution_0_5:
    name: resolution_0_5
    description: Resolution at FSC=0.5, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: resolution_0_5
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  map_sharpening_bfactor:
    name: map_sharpening_bfactor
    description: B-factor used for map sharpening, typically specified in Angstroms
      squared (Å²). Data providers may specify alternative units by including the
      unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: map_sharpening_bfactor
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  helical_rise:
    name: helical_rise
    description: Axial rise per subunit for a helical reconstruction, in angstroms
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.axial_rise_per_subunit
    rank: 1000
    alias: helical_rise
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  helical_twist:
    name: helical_twist
    description: Angular rotation per subunit for a helical reconstruction, in degrees
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.angular_rotation_per_subunit
    rank: 1000
    alias: helical_twist
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: QuantityValue
    inlined: true
  axial_symmetry:
    name: axial_symmetry
    description: Point symmetry about the helical axis (C1, C3, D2)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_helical_entity.axial_symmetry
    rank: 1000
    alias: axial_symmetry
    owner: RefinementParameters
    domain_of:
    - RefinementParameters
    range: string
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: RefinementParameters
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>