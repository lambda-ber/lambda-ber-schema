

# Class: ResolutionShell 


_Data statistics within one resolution shell_





URI: [lambda:ResolutionShell](http://w3id.org/lambda/ResolutionShell)





```mermaid
 classDiagram
    class ResolutionShell
    click ResolutionShell href "../ResolutionShell/"
      AttributeGroup <|-- ResolutionShell
        click AttributeGroup href "../AttributeGroup/"
      
      ResolutionShell : additional_metrics
        
          
    
        
        
        ResolutionShell --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : cc_half
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : cc_half
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : completeness_percent
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : completeness_percent
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : description
        
      ResolutionShell : i_over_sigma
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : i_over_sigma
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : multiplicity
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : multiplicity
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : n_observations
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : n_observations
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : n_unique
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : n_unique
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : resolution_high
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : resolution_high
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : resolution_low
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : resolution_low
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : rmerge
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : rmerge
        click QuantityValue href "../QuantityValue/"
    

        
      ResolutionShell : rpim
        
          
    
        
        
        ResolutionShell --> "0..1" QuantityValue : rpim
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **ResolutionShell**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [resolution_high](resolution_high.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | High-resolution limit of the shell | direct |
| [resolution_low](resolution_low.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Low-resolution limit of the shell | direct |
| [completeness_percent](completeness_percent.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [multiplicity](multiplicity.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [i_over_sigma](i_over_sigma.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [rmerge](rmerge.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [rpim](rpim.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [cc_half](cc_half.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) |  | direct |
| [n_unique](n_unique.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of unique reflections in the shell | direct |
| [n_observations](n_observations.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of observations in the shell before merging | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [WorkflowRun](WorkflowRun.md) | [resolution_shells](resolution_shells.md) | range | [ResolutionShell](ResolutionShell.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:ResolutionShell |
| native | lambda:ResolutionShell |
| related | mmCIF:_reflns_shell |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ResolutionShell
description: Data statistics within one resolution shell
from_schema: http://w3id.org/lambda/
related_mappings:
- mmCIF:_reflns_shell
is_a: AttributeGroup
slots:
- additional_metrics
attributes:
  resolution_high:
    name: resolution_high
    description: High-resolution limit of the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.d_res_high
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  resolution_low:
    name: resolution_low
    description: Low-resolution limit of the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.d_res_low
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  completeness_percent:
    name: completeness_percent
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.percent_possible_all
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_redundancy
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  i_over_sigma:
    name: i_over_sigma
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.meanI_over_sigI_obs
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rmerge:
    name: rmerge
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.Rmerge_I_obs
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rpim:
    name: rpim
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_Rpim_I_all
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_CC_half
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  n_unique:
    name: n_unique
    description: Number of unique reflections in the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.number_unique_obs
    rank: 1000
    domain_of:
    - ResolutionShell
    range: QuantityValue
    inlined: true
  n_observations:
    name: n_observations
    description: Number of observations in the shell before merging
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.number_measured_obs
    rank: 1000
    domain_of:
    - ResolutionShell
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: ResolutionShell
description: Data statistics within one resolution shell
from_schema: http://w3id.org/lambda/
related_mappings:
- mmCIF:_reflns_shell
is_a: AttributeGroup
attributes:
  resolution_high:
    name: resolution_high
    description: High-resolution limit of the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.d_res_high
    alias: resolution_high
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  resolution_low:
    name: resolution_low
    description: Low-resolution limit of the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.d_res_low
    alias: resolution_low
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  completeness_percent:
    name: completeness_percent
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.percent_possible_all
    alias: completeness_percent
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_redundancy
    alias: multiplicity
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  i_over_sigma:
    name: i_over_sigma
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.meanI_over_sigI_obs
    alias: i_over_sigma
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rmerge:
    name: rmerge
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.Rmerge_I_obs
    alias: rmerge
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rpim:
    name: rpim
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_Rpim_I_all
    alias: rpim
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.pdbx_CC_half
    alias: cc_half
    owner: ResolutionShell
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  n_unique:
    name: n_unique
    description: Number of unique reflections in the shell
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.number_unique_obs
    rank: 1000
    alias: n_unique
    owner: ResolutionShell
    domain_of:
    - ResolutionShell
    range: QuantityValue
    inlined: true
  n_observations:
    name: n_observations
    description: Number of observations in the shell before merging
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns_shell.number_measured_obs
    rank: 1000
    alias: n_observations
    owner: ResolutionShell
    domain_of:
    - ResolutionShell
    range: QuantityValue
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
    owner: ResolutionShell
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
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: ResolutionShell
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>