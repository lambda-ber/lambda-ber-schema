

# Class: QualityMetrics 


_Quality metrics for experiments_





URI: [lambda:QualityMetrics](http://w3id.org/lambda/QualityMetrics)





```mermaid
 classDiagram
    class QualityMetrics
    click QualityMetrics href "../QualityMetrics/"
      AttributeGroup <|-- QualityMetrics
        click AttributeGroup href "../AttributeGroup/"
      
      QualityMetrics : anom_corr
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : anom_corr
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : anom_sig_ano
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : anom_sig_ano
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : anomalous_used
        
      QualityMetrics : average_b_factor_a2
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : average_b_factor_a2
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : cc_half
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : cc_half
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : clashscore
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : clashscore
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : completeness
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : completeness
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : completeness_high_res_shell_percent
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : completeness_high_res_shell_percent
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : description
        
      QualityMetrics : grid_quality
        
          
    
        
        
        QualityMetrics --> "0..1" CryoEMQualityMetrics : grid_quality
        click CryoEMQualityMetrics href "../CryoEMQualityMetrics/"
    

        
      QualityMetrics : i_zero
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : i_zero
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : mean_i_over_sigma_i
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : mean_i_over_sigma_i
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : molprobity_score
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : molprobity_score
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : multiplicity
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : multiplicity
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : r_factor
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : r_factor
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : r_free
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : r_free
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : r_merge
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : r_merge
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : r_pim
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : r_pim
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : r_work
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : r_work
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : ramachandran_favored_percent
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : ramachandran_favored_percent
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : ramachandran_outliers_percent
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : ramachandran_outliers_percent
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : resolution
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : resolution
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : resolution_high_shell_a
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : resolution_high_shell_a
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : resolution_low_a
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : resolution_low_a
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : rg
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : rg
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : signal_to_noise
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : signal_to_noise
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : space_group
        
      QualityMetrics : unit_cell_a
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_a
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : unit_cell_alpha
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_alpha
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : unit_cell_b
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_b
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : unit_cell_beta
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_beta
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : unit_cell_c
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_c
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : unit_cell_gamma
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : unit_cell_gamma
        click QuantityValue href "../QuantityValue/"
    

        
      QualityMetrics : wilson_b_factor_a2
        
          
    
        
        
        QualityMetrics --> "0..1" QuantityValue : wilson_b_factor_a2
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * **QualityMetrics**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [resolution](resolution.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Resolution, typically specified in Angstroms | direct |
| [resolution_high_shell_a](resolution_high_shell_a.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | High resolution shell limit, typically specified in Angstroms | direct |
| [resolution_low_a](resolution_low_a.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Low resolution limit, typically specified in Angstroms | direct |
| [completeness](completeness.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Data completeness, typically specified as a percentage (0-100) | direct |
| [completeness_high_res_shell_percent](completeness_high_res_shell_percent.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Completeness in highest resolution shell, typically specified as a percentage... | direct |
| [signal_to_noise](signal_to_noise.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Signal to noise ratio | direct |
| [mean_i_over_sigma_i](mean_i_over_sigma_i.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Mean I/sigma(I) | direct |
| [space_group](space_group.md) | 0..1 <br/> [String](String.md) | Crystallographic space group | direct |
| [unit_cell_a](unit_cell_a.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter a, typically specified in Angstroms | direct |
| [unit_cell_b](unit_cell_b.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter b, typically specified in Angstroms | direct |
| [unit_cell_c](unit_cell_c.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter c, typically specified in Angstroms | direct |
| [unit_cell_alpha](unit_cell_alpha.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle alpha, typically specified in degrees | direct |
| [unit_cell_beta](unit_cell_beta.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle beta, typically specified in degrees | direct |
| [unit_cell_gamma](unit_cell_gamma.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle gamma, typically specified in degrees | direct |
| [multiplicity](multiplicity.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Data multiplicity (redundancy) | direct |
| [cc_half](cc_half.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Half-set correlation coefficient CC(1/2) | direct |
| [r_merge](r_merge.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rmerge - merge R-factor | direct |
| [r_pim](r_pim.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rpim - precision-indicating merging R-factor | direct |
| [wilson_b_factor_a2](wilson_b_factor_a2.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Wilson B-factor in Angstroms squared | direct |
| [anomalous_used](anomalous_used.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether anomalous signal was used | direct |
| [anom_corr](anom_corr.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Anomalous correlation | direct |
| [anom_sig_ano](anom_sig_ano.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Anomalous signal strength | direct |
| [r_work](r_work.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Refinement R-factor (working set) | direct |
| [r_free](r_free.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | R-free (test set) | direct |
| [ramachandran_favored_percent](ramachandran_favored_percent.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Percentage of residues in favored Ramachandran regions | direct |
| [ramachandran_outliers_percent](ramachandran_outliers_percent.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Percentage of Ramachandran outliers | direct |
| [clashscore](clashscore.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | MolProbity clashscore | direct |
| [molprobity_score](molprobity_score.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Overall MolProbity score | direct |
| [average_b_factor_a2](average_b_factor_a2.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Average B-factor in Angstroms squared | direct |
| [i_zero](i_zero.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Forward scattering intensity I(0) | direct |
| [rg](rg.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Radius of gyration, typically specified in Angstroms | direct |
| [grid_quality](grid_quality.md) | 0..1 <br/> [CryoEMQualityMetrics](CryoEMQualityMetrics.md) | Cryo-EM specific quality assessments of the imaged grid (ice contamination, i... | direct |
| [r_factor](r_factor.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | R-factor for crystallography (deprecated, use r_work) | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ExperimentRun](ExperimentRun.md) | [quality_metrics](quality_metrics.md) | range | [QualityMetrics](QualityMetrics.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:QualityMetrics |
| native | lambda:QualityMetrics |
| related | IHMCIF:_ihm_ensemble_info, IHMCIF:_ihm_sas_restraint, IHMCIF:_ihm_3dem_restraint |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: QualityMetrics
description: Quality metrics for experiments
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_ensemble_info
- IHMCIF:_ihm_sas_restraint
- IHMCIF:_ihm_3dem_restraint
is_a: AttributeGroup
attributes:
  resolution:
    name: resolution
    description: Resolution, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - ExperimentRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_high_shell_a:
    name: resolution_high_shell_a
    description: High resolution shell limit, typically specified in Angstroms. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_low_a:
    name: resolution_low_a
    description: Low resolution limit, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  completeness:
    name: completeness
    description: Data completeness, typically specified as a percentage (0-100). Data
      providers may specify as decimal fraction by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  completeness_high_res_shell_percent:
    name: completeness_high_res_shell_percent
    description: Completeness in highest resolution shell, typically specified as
      a percentage (0-100). Data providers may specify as decimal fraction by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  signal_to_noise:
    name: signal_to_noise
    description: Signal to noise ratio
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  mean_i_over_sigma_i:
    name: mean_i_over_sigma_i
    description: Mean I/sigma(I)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  space_group:
    name: space_group
    description: Crystallographic space group
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_symmetry.space_group_name_H-M
    domain_of:
    - WorkflowRun
    - QualityMetrics
  unit_cell_a:
    name: unit_cell_a
    description: Unit cell parameter a, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_a
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_b:
    name: unit_cell_b
    description: Unit cell parameter b, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_b
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_c:
    name: unit_cell_c
    description: Unit cell parameter c, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_c
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_alpha:
    name: unit_cell_alpha
    description: Unit cell angle alpha, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_alpha
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_beta:
    name: unit_cell_beta
    description: Unit cell angle beta, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_beta
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_gamma:
    name: unit_cell_gamma
    description: Unit cell angle gamma, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_gamma
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    description: Data multiplicity (redundancy)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_redundancy
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    description: Half-set correlation coefficient CC(1/2)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_CC_half
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  r_merge:
    name: r_merge
    description: Rmerge - merge R-factor
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_Rmerge_I_obs
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_pim:
    name: r_pim
    description: Rpim - precision-indicating merging R-factor
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_Rpim_I_all
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  wilson_b_factor_a2:
    name: wilson_b_factor_a2
    description: Wilson B-factor in Angstroms squared
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.B_iso_Wilson_estimate
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  anomalous_used:
    name: anomalous_used
    description: Whether anomalous signal was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: boolean
  anom_corr:
    name: anom_corr
    description: Anomalous correlation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_CC_half_anomalous
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  anom_sig_ano:
    name: anom_sig_ano
    description: Anomalous signal strength
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_work:
    name: r_work
    description: Refinement R-factor (working set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_work
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_free:
    name: r_free
    description: R-free (test set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_free
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  ramachandran_favored_percent:
    name: ramachandran_favored_percent
    description: Percentage of residues in favored Ramachandran regions
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.ramachandran_favored
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  ramachandran_outliers_percent:
    name: ramachandran_outliers_percent
    description: Percentage of Ramachandran outliers
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.ramachandran_outliers
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  clashscore:
    name: clashscore
    description: MolProbity clashscore
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.clashscore
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  molprobity_score:
    name: molprobity_score
    description: Overall MolProbity score
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  average_b_factor_a2:
    name: average_b_factor_a2
    description: Average B-factor in Angstroms squared
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.B_iso_mean
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  i_zero:
    name: i_zero
    description: Forward scattering intensity I(0)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  rg:
    name: rg
    description: Radius of gyration, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - IHMCIF:_ihm_sas_restraint.radius_of_gyration
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  grid_quality:
    name: grid_quality
    description: Cryo-EM specific quality assessments of the imaged grid (ice contamination,
      ice quality, particle concentration)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: CryoEMQualityMetrics
    inlined: true
  r_factor:
    name: r_factor
    description: R-factor for crystallography (deprecated, use r_work)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true

```
</details>

### Induced

<details>
```yaml
name: QualityMetrics
description: Quality metrics for experiments
from_schema: http://w3id.org/lambda/
related_mappings:
- IHMCIF:_ihm_ensemble_info
- IHMCIF:_ihm_sas_restraint
- IHMCIF:_ihm_3dem_restraint
is_a: AttributeGroup
attributes:
  resolution:
    name: resolution
    description: Resolution, typically specified in Angstroms. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: resolution
    owner: QualityMetrics
    domain_of:
    - ExperimentRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_high_shell_a:
    name: resolution_high_shell_a
    description: High resolution shell limit, typically specified in Angstroms. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: resolution_high_shell_a
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_low_a:
    name: resolution_low_a
    description: Low resolution limit, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: resolution_low_a
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  completeness:
    name: completeness
    description: Data completeness, typically specified as a percentage (0-100). Data
      providers may specify as decimal fraction by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: completeness
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  completeness_high_res_shell_percent:
    name: completeness_high_res_shell_percent
    description: Completeness in highest resolution shell, typically specified as
      a percentage (0-100). Data providers may specify as decimal fraction by including
      the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: completeness_high_res_shell_percent
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  signal_to_noise:
    name: signal_to_noise
    description: Signal to noise ratio
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: signal_to_noise
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  mean_i_over_sigma_i:
    name: mean_i_over_sigma_i
    description: Mean I/sigma(I)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: mean_i_over_sigma_i
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  space_group:
    name: space_group
    description: Crystallographic space group
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_symmetry.space_group_name_H-M
    alias: space_group
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: string
  unit_cell_a:
    name: unit_cell_a
    description: Unit cell parameter a, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_a
    alias: unit_cell_a
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_b:
    name: unit_cell_b
    description: Unit cell parameter b, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_b
    alias: unit_cell_b
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_c:
    name: unit_cell_c
    description: Unit cell parameter c, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.length_c
    alias: unit_cell_c
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_alpha:
    name: unit_cell_alpha
    description: Unit cell angle alpha, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_alpha
    alias: unit_cell_alpha
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_beta:
    name: unit_cell_beta
    description: Unit cell angle beta, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_beta
    alias: unit_cell_beta
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_gamma:
    name: unit_cell_gamma
    description: Unit cell angle gamma, typically specified in degrees. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_cell.angle_gamma
    alias: unit_cell_gamma
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    description: Data multiplicity (redundancy)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_redundancy
    alias: multiplicity
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    description: Half-set correlation coefficient CC(1/2)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_CC_half
    alias: cc_half
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  r_merge:
    name: r_merge
    description: Rmerge - merge R-factor
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_Rmerge_I_obs
    rank: 1000
    alias: r_merge
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_pim:
    name: r_pim
    description: Rpim - precision-indicating merging R-factor
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_Rpim_I_all
    rank: 1000
    alias: r_pim
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  wilson_b_factor_a2:
    name: wilson_b_factor_a2
    description: Wilson B-factor in Angstroms squared
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.B_iso_Wilson_estimate
    rank: 1000
    alias: wilson_b_factor_a2
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  anomalous_used:
    name: anomalous_used
    description: Whether anomalous signal was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: anomalous_used
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: boolean
  anom_corr:
    name: anom_corr
    description: Anomalous correlation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.pdbx_CC_half_anomalous
    rank: 1000
    alias: anom_corr
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  anom_sig_ano:
    name: anom_sig_ano
    description: Anomalous signal strength
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: anom_sig_ano
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_work:
    name: r_work
    description: Refinement R-factor (working set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_work
    rank: 1000
    alias: r_work
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  r_free:
    name: r_free
    description: R-free (test set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_free
    rank: 1000
    alias: r_free
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  ramachandran_favored_percent:
    name: ramachandran_favored_percent
    description: Percentage of residues in favored Ramachandran regions
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.ramachandran_favored
    rank: 1000
    alias: ramachandran_favored_percent
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  ramachandran_outliers_percent:
    name: ramachandran_outliers_percent
    description: Percentage of Ramachandran outliers
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.ramachandran_outliers
    rank: 1000
    alias: ramachandran_outliers_percent
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  clashscore:
    name: clashscore
    description: MolProbity clashscore
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_pdbx_struct_quality.clashscore
    alias: clashscore
    owner: QualityMetrics
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  molprobity_score:
    name: molprobity_score
    description: Overall MolProbity score
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: molprobity_score
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  average_b_factor_a2:
    name: average_b_factor_a2
    description: Average B-factor in Angstroms squared
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.B_iso_mean
    rank: 1000
    alias: average_b_factor_a2
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  i_zero:
    name: i_zero
    description: Forward scattering intensity I(0)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: i_zero
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  rg:
    name: rg
    description: Radius of gyration, typically specified in Angstroms. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - IHMCIF:_ihm_sas_restraint.radius_of_gyration
    rank: 1000
    alias: rg
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  grid_quality:
    name: grid_quality
    description: Cryo-EM specific quality assessments of the imaged grid (ice contamination,
      ice quality, particle concentration)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: grid_quality
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: CryoEMQualityMetrics
    inlined: true
  r_factor:
    name: r_factor
    description: R-factor for crystallography (deprecated, use r_work)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: r_factor
    owner: QualityMetrics
    domain_of:
    - QualityMetrics
    range: QuantityValue
    inlined: true
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: QualityMetrics
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>