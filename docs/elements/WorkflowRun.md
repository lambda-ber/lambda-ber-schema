

# Class: WorkflowRun 


_A computational processing workflow execution_





URI: [lambda:WorkflowRun](http://w3id.org/lambda/WorkflowRun)





```mermaid
 classDiagram
    class WorkflowRun
    click WorkflowRun href "../WorkflowRun/"
      NamedThing <|-- WorkflowRun
        click NamedThing href "../NamedThing/"
      
      WorkflowRun : additional_metrics
        
          
    
        
        
        WorkflowRun --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : additional_properties
        
          
    
        
        
        WorkflowRun --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      WorkflowRun : additional_software
        
      WorkflowRun : anomalous_completeness
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : anomalous_completeness
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : anomalous_multiplicity
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : anomalous_multiplicity
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : cc_anomalous
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : cc_anomalous
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : cc_half
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : cc_half
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : clashscore
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : clashscore
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : completed_at
        
      WorkflowRun : completeness_percent
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : completeness_percent
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : compute_resources
        
          
    
        
        
        WorkflowRun --> "0..1" ComputeResources : compute_resources
        click ComputeResources href "../ComputeResources/"
    

        
      WorkflowRun : ctf_estimation_params
        
          
    
        
        
        WorkflowRun --> "0..1" CTFEstimationParameters : ctf_estimation_params
        click CTFEstimationParameters href "../CTFEstimationParameters/"
    

        
      WorkflowRun : deposited_to_pdb
        
      WorkflowRun : description
        
      WorkflowRun : fsc_curve
        
          
    
        
        
        WorkflowRun --> "0..1" FSCCurve : fsc_curve
        click FSCCurve href "../FSCCurve/"
    

        
      WorkflowRun : i_over_sigma
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : i_over_sigma
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : id
        
      WorkflowRun : indexer_module
        
      WorkflowRun : integrator_module
        
      WorkflowRun : ispyb_auto_proc_program_id
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : ispyb_auto_proc_program_id
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : ispyb_auto_proc_scaling_id
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : ispyb_auto_proc_scaling_id
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : ligands_cofactors
        
      WorkflowRun : md_simulation_params
        
          
    
        
        
        WorkflowRun --> "0..1" MDSimulationParameters : md_simulation_params
        click MDSimulationParameters href "../MDSimulationParameters/"
    

        
      WorkflowRun : motion_correction_params
        
          
    
        
        
        WorkflowRun --> "0..1" MotionCorrectionParameters : motion_correction_params
        click MotionCorrectionParameters href "../MotionCorrectionParameters/"
    

        
      WorkflowRun : multiplicity
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : multiplicity
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : n_total_observations
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : n_total_observations
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : n_total_unique
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : n_total_unique
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : ncs_used
        
      WorkflowRun : number_of_particles
        
      WorkflowRun : number_of_waters
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : number_of_waters
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : outlier_rejection_method
        
      WorkflowRun : output_files
        
          
    
        
        
        WorkflowRun --> "*" DataFile : output_files
        click DataFile href "../DataFile/"
    

        
      WorkflowRun : parameters_file_path
        
      WorkflowRun : particle_picking_params
        
          
    
        
        
        WorkflowRun --> "0..1" ParticlePickingParameters : particle_picking_params
        click ParticlePickingParameters href "../ParticlePickingParameters/"
    

        
      WorkflowRun : pdb_id
        
      WorkflowRun : phasing_method
        
          
    
        
        
        WorkflowRun --> "0..1" PhasingMethodEnum : phasing_method
        click PhasingMethodEnum href "../PhasingMethodEnum/"
    

        
      WorkflowRun : processing_level
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : processing_level
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : processing_notes
        
      WorkflowRun : processing_parameters
        
      WorkflowRun : r_anomalous
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : r_anomalous
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : ramachandran_favored
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : ramachandran_favored
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : ramachandran_outliers
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : ramachandran_outliers
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : refinement_params
        
          
    
        
        
        WorkflowRun --> "0..1" RefinementParameters : refinement_params
        click RefinementParameters href "../RefinementParameters/"
    

        
      WorkflowRun : refinement_resolution_a
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : refinement_resolution_a
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : resolution_high
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : resolution_high
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : resolution_low
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : resolution_low
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : resolution_shells
        
          
    
        
        
        WorkflowRun --> "*" ResolutionShell : resolution_shells
        click ResolutionShell href "../ResolutionShell/"
    

        
      WorkflowRun : restraints_other
        
      WorkflowRun : rfree
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rfree
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : rmerge
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rmerge
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : rmsd_angles
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rmsd_angles
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : rmsd_bonds
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rmsd_bonds
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : rpim
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rpim
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : rwork
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : rwork
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : scaler_module
        
      WorkflowRun : search_model_pdb_id
        
      WorkflowRun : sig_anomalous
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : sig_anomalous
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : software_name
        
      WorkflowRun : software_version
        
      WorkflowRun : space_group
        
      WorkflowRun : started_at
        
      WorkflowRun : title
        
      WorkflowRun : tls_used
        
      WorkflowRun : unit_cell_a
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_a
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : unit_cell_alpha
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_alpha
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : unit_cell_b
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_b
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : unit_cell_beta
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_beta
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : unit_cell_c
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_c
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : unit_cell_gamma
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : unit_cell_gamma
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : validation_report_path
        
      WorkflowRun : wilson_b_factor
        
          
    
        
        
        WorkflowRun --> "0..1" QuantityValue : wilson_b_factor
        click QuantityValue href "../QuantityValue/"
    

        
      WorkflowRun : workflow_code
        
      WorkflowRun : workflow_type
        
          
    
        
        
        WorkflowRun --> "1" WorkflowTypeEnum : workflow_type
        click WorkflowTypeEnum href "../WorkflowTypeEnum/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **WorkflowRun**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [workflow_code](workflow_code.md) | 1 <br/> [String](String.md) | Human-friendly identifier for the computational workflow run (e | direct |
| [workflow_type](workflow_type.md) | 1 <br/> [WorkflowTypeEnum](WorkflowTypeEnum.md) | Type of processing workflow | direct |
| [processing_level](processing_level.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Processing level (0=raw, 1=corrected, 2=derived, 3=model) | direct |
| [software_name](software_name.md) | 1 <br/> [String](String.md) | Software used for processing | direct |
| [software_version](software_version.md) | 0..1 <br/> [String](String.md) | Software version | direct |
| [additional_software](additional_software.md) | 0..1 <br/> [String](String.md) | Additional software used in pipeline | direct |
| [processing_parameters](processing_parameters.md) | 0..1 <br/> [String](String.md) | Parameters used in processing | direct |
| [parameters_file_path](parameters_file_path.md) | 0..1 <br/> [String](String.md) | Path to parameters file or text of key parameters | direct |
| [indexer_module](indexer_module.md) | 0..1 <br/> [String](String.md) | Indexing module used (e | direct |
| [integrator_module](integrator_module.md) | 0..1 <br/> [String](String.md) | Integration module used | direct |
| [scaler_module](scaler_module.md) | 0..1 <br/> [String](String.md) | Scaling module used (e | direct |
| [outlier_rejection_method](outlier_rejection_method.md) | 0..1 <br/> [String](String.md) | Method for rejecting outlier reflections | direct |
| [phasing_method](phasing_method.md) | 0..1 <br/> [PhasingMethodEnum](PhasingMethodEnum.md) | Phasing method used for X-ray crystallography structure determination | direct |
| [search_model_pdb_id](search_model_pdb_id.md) | 0..1 <br/> [String](String.md) | PDB ID of search model for molecular replacement | direct |
| [tls_used](tls_used.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether TLS (Translation/Libration/Screw) refinement was used | direct |
| [ncs_used](ncs_used.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether Non-Crystallographic Symmetry restraints were used | direct |
| [restraints_other](restraints_other.md) | 0..1 <br/> [String](String.md) | Other restraints applied during refinement | direct |
| [ligands_cofactors](ligands_cofactors.md) | 0..1 <br/> [String](String.md) | Ligands or cofactors modeled in the structure | direct |
| [number_of_waters](number_of_waters.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Number of water molecules modeled | direct |
| [refinement_resolution_a](refinement_resolution_a.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Resolution cutoff used for refinement in Angstroms | direct |
| [deposited_to_pdb](deposited_to_pdb.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether structure was deposited to PDB | direct |
| [pdb_id](pdb_id.md) | 0..1 <br/> [String](String.md) | PDB accession code if deposited | direct |
| [validation_report_path](validation_report_path.md) | 0..1 <br/> [String](String.md) | Path to validation report | direct |
| [space_group](space_group.md) | 0..1 <br/> [String](String.md) | Crystallographic space group | direct |
| [unit_cell_a](unit_cell_a.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter a, typically specified in Angstroms (Å) | direct |
| [unit_cell_b](unit_cell_b.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter b, typically specified in Angstroms (Å) | direct |
| [unit_cell_c](unit_cell_c.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell parameter c, typically specified in Angstroms (Å) | direct |
| [unit_cell_alpha](unit_cell_alpha.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle alpha, typically specified in degrees | direct |
| [unit_cell_beta](unit_cell_beta.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle beta, typically specified in degrees | direct |
| [unit_cell_gamma](unit_cell_gamma.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Unit cell angle gamma, typically specified in degrees | direct |
| [resolution_high](resolution_high.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | High resolution limit, typically specified in Angstroms (Å) | direct |
| [resolution_low](resolution_low.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Low resolution limit, typically specified in Angstroms (Å) | direct |
| [rmerge](rmerge.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rmerge - merge R-factor | direct |
| [rpim](rpim.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Rpim - precision-indicating merging R-factor | direct |
| [cc_half](cc_half.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Half-set correlation coefficient CC(1/2) | direct |
| [completeness_percent](completeness_percent.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Data completeness as a percentage (0-100) | direct |
| [i_over_sigma](i_over_sigma.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Mean I/sigma(I) - signal to noise ratio | direct |
| [wilson_b_factor](wilson_b_factor.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Wilson B-factor, typically specified in Angstroms squared (Ų) | direct |
| [multiplicity](multiplicity.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Data multiplicity (redundancy) | direct |
| [anomalous_completeness](anomalous_completeness.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Completeness of anomalous data as a percentage (0-100) | direct |
| [anomalous_multiplicity](anomalous_multiplicity.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Multiplicity of anomalous data | direct |
| [cc_anomalous](cc_anomalous.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Anomalous correlation coefficient | direct |
| [r_anomalous](r_anomalous.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Anomalous R-factor | direct |
| [sig_anomalous](sig_anomalous.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Mean anomalous difference signal | direct |
| [n_total_observations](n_total_observations.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total number of observations (before merging) | direct |
| [n_total_unique](n_total_unique.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total number of unique reflections | direct |
| [ispyb_auto_proc_program_id](ispyb_auto_proc_program_id.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | ISPyB AutoProcProgram | direct |
| [ispyb_auto_proc_scaling_id](ispyb_auto_proc_scaling_id.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | ISPyB AutoProcScaling | direct |
| [rwork](rwork.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Refinement R-factor (working set) | direct |
| [rfree](rfree.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | R-free (test set) | direct |
| [rmsd_bonds](rmsd_bonds.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | RMSD from ideal bond lengths, typically specified in Angstroms (Å) | direct |
| [rmsd_angles](rmsd_angles.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | RMSD from ideal bond angles, typically specified in degrees | direct |
| [ramachandran_favored](ramachandran_favored.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Percentage of residues in favored Ramachandran regions (0-100) | direct |
| [ramachandran_outliers](ramachandran_outliers.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Percentage of Ramachandran outliers (0-100) | direct |
| [clashscore](clashscore.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | MolProbity clashscore | direct |
| [processing_notes](processing_notes.md) | 0..1 <br/> [String](String.md) | Additional notes about processing | direct |
| [compute_resources](compute_resources.md) | 0..1 <br/> [ComputeResources](ComputeResources.md) | Computational resources used | direct |
| [started_at](started_at.md) | 0..1 <br/> [String](String.md) | Workflow start time | direct |
| [completed_at](completed_at.md) | 0..1 <br/> [String](String.md) | Workflow completion time | direct |
| [motion_correction_params](motion_correction_params.md) | 0..1 <br/> [MotionCorrectionParameters](MotionCorrectionParameters.md) | Motion correction specific parameters | direct |
| [ctf_estimation_params](ctf_estimation_params.md) | 0..1 <br/> [CTFEstimationParameters](CTFEstimationParameters.md) | CTF estimation specific parameters | direct |
| [particle_picking_params](particle_picking_params.md) | 0..1 <br/> [ParticlePickingParameters](ParticlePickingParameters.md) | Particle picking specific parameters | direct |
| [md_simulation_params](md_simulation_params.md) | 0..1 <br/> [MDSimulationParameters](MDSimulationParameters.md) | Molecular dynamics simulation parameters | direct |
| [refinement_params](refinement_params.md) | 0..1 <br/> [RefinementParameters](RefinementParameters.md) | 3D refinement specific parameters | direct |
| [fsc_curve](fsc_curve.md) | 0..1 <br/> [FSCCurve](FSCCurve.md) | Fourier Shell Correlation curve data | direct |
| [number_of_particles](number_of_particles.md) | 0..1 <br/> [Integer](Integer.md) | Number of particle images the workflow used | direct |
| [output_files](output_files.md) | * <br/> [DataFile](DataFile.md) | Output files generated | direct |
| [resolution_shells](resolution_shells.md) | * <br/> [ResolutionShell](ResolutionShell.md) | Statistics per resolution shell, as the data-reduction or scaling program rep... | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [workflow_runs](workflow_runs.md) | range | [WorkflowRun](WorkflowRun.md) |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [SpatialAnnotation](SpatialAnnotation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [StudyWorkflowAssociation](StudyWorkflowAssociation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [WorkflowExperimentAssociation](WorkflowExperimentAssociation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [WorkflowInputAssociation](WorkflowInputAssociation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [WorkflowOutputAssociation](WorkflowOutputAssociation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |
| [WorkflowPersonAssociation](WorkflowPersonAssociation.md) | [workflow_id](workflow_id.md) | range | [WorkflowRun](WorkflowRun.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:WorkflowRun |
| native | lambda:WorkflowRun |
| related | IHMCIF:_ihm_modeling_post_process |
| close | IHMCIF:_ihm_modeling_protocol, IHMCIF:_ihm_modeling_protocol_details |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: WorkflowRun
description: A computational processing workflow execution
from_schema: http://w3id.org/lambda/
close_mappings:
- IHMCIF:_ihm_modeling_protocol
- IHMCIF:_ihm_modeling_protocol_details
related_mappings:
- IHMCIF:_ihm_modeling_post_process
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  workflow_code:
    name: workflow_code
    description: Human-friendly identifier for the computational workflow run (e.g.,
      'MOTION-CORR-RUN-001', 'RELION-REFINE-240815'). Used for tracking processing
      pipelines and computational provenance.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    required: true
  workflow_type:
    name: workflow_type
    description: Type of processing workflow
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.step_method
    rank: 1000
    domain_of:
    - WorkflowRun
    range: WorkflowTypeEnum
    required: true
  processing_level:
    name: processing_level
    description: Processing level (0=raw, 1=corrected, 2=derived, 3=model)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  software_name:
    name: software_name
    description: Software used for processing
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.software_id
    rank: 1000
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    required: true
  software_version:
    name: software_version
    description: Software version
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  additional_software:
    name: additional_software
    description: Additional software used in pipeline
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  processing_parameters:
    name: processing_parameters
    description: Parameters used in processing
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.description
    rank: 1000
    domain_of:
    - WorkflowRun
  parameters_file_path:
    name: parameters_file_path
    description: Path to parameters file or text of key parameters
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.script_file_id
    - IHMCIF:_ihm_external_files.file_path
    rank: 1000
    domain_of:
    - WorkflowRun
  indexer_module:
    name: indexer_module
    description: Indexing module used (e.g., MOSFLM, XDS)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  integrator_module:
    name: integrator_module
    description: Integration module used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  scaler_module:
    name: scaler_module
    description: Scaling module used (e.g., AIMLESS, SCALA)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  outlier_rejection_method:
    name: outlier_rejection_method
    description: Method for rejecting outlier reflections
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  phasing_method:
    name: phasing_method
    description: Phasing method used for X-ray crystallography structure determination
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: PhasingMethodEnum
  search_model_pdb_id:
    name: search_model_pdb_id
    description: PDB ID of search model for molecular replacement
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  tls_used:
    name: tls_used
    description: Whether TLS (Translation/Libration/Screw) refinement was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: boolean
  ncs_used:
    name: ncs_used
    description: Whether Non-Crystallographic Symmetry restraints were used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: boolean
  restraints_other:
    name: restraints_other
    description: Other restraints applied during refinement
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  ligands_cofactors:
    name: ligands_cofactors
    description: Ligands or cofactors modeled in the structure
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  number_of_waters:
    name: number_of_waters
    description: Number of water molecules modeled
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  refinement_resolution_a:
    name: refinement_resolution_a
    description: Resolution cutoff used for refinement in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  deposited_to_pdb:
    name: deposited_to_pdb
    description: Whether structure was deposited to PDB
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: boolean
  pdb_id:
    name: pdb_id
    description: PDB accession code if deposited
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  validation_report_path:
    name: validation_report_path
    description: Path to validation report
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  space_group:
    name: space_group
    description: Crystallographic space group
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Space_Group
    - mmCIF:_symmetry.space_group_name_H-M
    - ispyb:AutoProcScaling.spaceGroup
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: string
  unit_cell_a:
    name: unit_cell_a
    description: Unit cell parameter a, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_a
    - mmCIF:_cell.length_a
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_b:
    name: unit_cell_b
    description: Unit cell parameter b, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_b
    - mmCIF:_cell.length_b
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_c:
    name: unit_cell_c
    description: Unit cell parameter c, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_c
    - mmCIF:_cell.length_c
    rank: 1000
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
    - nsls2:Unit_Cell_alpha
    - mmCIF:_cell.angle_alpha
    rank: 1000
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
    - nsls2:Unit_Cell_beta
    - mmCIF:_cell.angle_beta
    rank: 1000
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
    - nsls2:Unit_Cell_gamma
    - mmCIF:_cell.angle_gamma
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_high:
    name: resolution_high
    description: High resolution limit, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Resolution_High_A
    - mmCIF:_reflns.d_resolution_high
    - ispyb:AutoProcScalingStatistics.resolutionLimitHigh
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  resolution_low:
    name: resolution_low
    description: Low resolution limit, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Resolution_Low_A
    - mmCIF:_reflns.d_resolution_low
    - ispyb:AutoProcScalingStatistics.resolutionLimitLow
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rmerge:
    name: rmerge
    description: Rmerge - merge R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rpim:
    name: rpim
    description: Rpim - precision-indicating merging R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    description: Half-set correlation coefficient CC(1/2)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  completeness_percent:
    name: completeness_percent
    description: Data completeness as a percentage (0-100). Data providers may specify
      as a decimal fraction or percentage by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Completeness
    - mmCIF:_reflns.percent_possible_obs
    - ispyb:AutoProcScalingStatistics.completeness
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  i_over_sigma:
    name: i_over_sigma
    description: Mean I/sigma(I) - signal to noise ratio
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  wilson_b_factor:
    name: wilson_b_factor
    description: Wilson B-factor, typically specified in Angstroms squared (Ų). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Wilson_B
    - mmCIF:_reflns.B_iso_Wilson_estimate
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    description: Data multiplicity (redundancy)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  anomalous_completeness:
    name: anomalous_completeness
    description: Completeness of anomalous data as a percentage (0-100). Data providers
      may specify as a decimal fraction or percentage by including the unit in the
      QuantityValue.
    comments:
    - Completeness of Bijvoet pairs
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - ispyb:AutoProcScalingStatistics.anomalousCompleteness
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  anomalous_multiplicity:
    name: anomalous_multiplicity
    description: Multiplicity of anomalous data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  cc_anomalous:
    name: cc_anomalous
    description: Anomalous correlation coefficient
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  r_anomalous:
    name: r_anomalous
    description: Anomalous R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  sig_anomalous:
    name: sig_anomalous
    description: Mean anomalous difference signal
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  n_total_observations:
    name: n_total_observations
    description: Total number of observations (before merging)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.number_all
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  n_total_unique:
    name: n_total_unique
    description: Total number of unique reflections
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.number_obs
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ispyb_auto_proc_program_id:
    name: ispyb_auto_proc_program_id
    description: ISPyB AutoProcProgram.autoProcProgramId
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ispyb_auto_proc_scaling_id:
    name: ispyb_auto_proc_scaling_id
    description: ISPyB AutoProcScaling.autoProcScalingId
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rwork:
    name: rwork
    description: Refinement R-factor (working set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_work
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rfree:
    name: rfree
    description: R-free (test set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_free
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rmsd_bonds:
    name: rmsd_bonds
    description: RMSD from ideal bond lengths, typically specified in Angstroms (Å).
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:RMSD_bonds
    - mmCIF:_refine.pdbx_ls_sigma_F
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rmsd_angles:
    name: rmsd_angles
    description: RMSD from ideal bond angles, typically specified in degrees. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:RMSD_angles
    - mmCIF:_refine.pdbx_ls_sigma_I
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ramachandran_favored:
    name: ramachandran_favored
    description: Percentage of residues in favored Ramachandran regions (0-100). Data
      providers may specify as a decimal fraction or percentage by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ramachandran_Favored
    - mmCIF:_pdbx_struct_quality.ramachandran_favored
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ramachandran_outliers:
    name: ramachandran_outliers
    description: Percentage of Ramachandran outliers (0-100). Data providers may specify
      as a decimal fraction or percentage by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ramachandran_Outliers
    - mmCIF:_pdbx_struct_quality.ramachandran_outliers
    rank: 1000
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  clashscore:
    name: clashscore
    description: MolProbity clashscore
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  processing_notes:
    name: processing_notes
    description: Additional notes about processing
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
  compute_resources:
    name: compute_resources
    description: Computational resources used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: ComputeResources
  started_at:
    name: started_at
    description: Workflow start time
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: string
  completed_at:
    name: completed_at
    description: Workflow completion time
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: string
  motion_correction_params:
    name: motion_correction_params
    description: Motion correction specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: MotionCorrectionParameters
  ctf_estimation_params:
    name: ctf_estimation_params
    description: CTF estimation specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: CTFEstimationParameters
  particle_picking_params:
    name: particle_picking_params
    description: Particle picking specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: ParticlePickingParameters
  md_simulation_params:
    name: md_simulation_params
    description: Molecular dynamics simulation parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: MDSimulationParameters
  refinement_params:
    name: refinement_params
    description: 3D refinement specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: RefinementParameters
  fsc_curve:
    name: fsc_curve
    description: Fourier Shell Correlation curve data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: FSCCurve
  number_of_particles:
    name: number_of_particles
    description: 'Number of particle images the workflow used. For a reconstruction,
      a heterogeneity analysis or a model inferred from particles, count the particles
      that went into the result, not the stack it was drawn from: a run that used
      1,000 of 374,814 deposited particles records 1,000.'
    comments:
    - Where a run yields one output per conformational state or class, the per-state
      counts go on WorkflowOutputAssociation.number_of_particles and this field holds
      their total
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.num_particles
    rank: 1000
    domain_of:
    - WorkflowRun
    - WorkflowOutputAssociation
    range: integer
    minimum_value: 0
  output_files:
    name: output_files
    description: Output files generated
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: DataFile
    multivalued: true
  resolution_shells:
    name: resolution_shells
    description: Statistics per resolution shell, as the data-reduction or scaling
      program reported them. The overall statistics stay on the run itself; a shell
      table adds the breakdown, of which the highest-resolution shell is the one most
      often quoted.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - WorkflowRun
    range: ResolutionShell
    multivalued: true
    inlined: true
    inlined_as_list: true

```
</details>

### Induced

<details>
```yaml
name: WorkflowRun
description: A computational processing workflow execution
from_schema: http://w3id.org/lambda/
close_mappings:
- IHMCIF:_ihm_modeling_protocol
- IHMCIF:_ihm_modeling_protocol_details
related_mappings:
- IHMCIF:_ihm_modeling_post_process
is_a: NamedThing
attributes:
  workflow_code:
    name: workflow_code
    description: Human-friendly identifier for the computational workflow run (e.g.,
      'MOTION-CORR-RUN-001', 'RELION-REFINE-240815'). Used for tracking processing
      pipelines and computational provenance.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: workflow_code
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
    required: true
  workflow_type:
    name: workflow_type
    description: Type of processing workflow
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.step_method
    rank: 1000
    alias: workflow_type
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: WorkflowTypeEnum
    required: true
  processing_level:
    name: processing_level
    description: Processing level (0=raw, 1=corrected, 2=derived, 3=model)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: processing_level
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  software_name:
    name: software_name
    description: Software used for processing
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.software_id
    rank: 1000
    alias: software_name
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    range: string
    required: true
  software_version:
    name: software_version
    description: Software version
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: software_version
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  additional_software:
    name: additional_software
    description: Additional software used in pipeline
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: additional_software
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  processing_parameters:
    name: processing_parameters
    description: Parameters used in processing
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.description
    rank: 1000
    alias: processing_parameters
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  parameters_file_path:
    name: parameters_file_path
    description: Path to parameters file or text of key parameters
    from_schema: http://w3id.org/lambda/
    related_mappings:
    - IHMCIF:_ihm_modeling_protocol_details.script_file_id
    - IHMCIF:_ihm_external_files.file_path
    rank: 1000
    alias: parameters_file_path
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  indexer_module:
    name: indexer_module
    description: Indexing module used (e.g., MOSFLM, XDS)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: indexer_module
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  integrator_module:
    name: integrator_module
    description: Integration module used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: integrator_module
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  scaler_module:
    name: scaler_module
    description: Scaling module used (e.g., AIMLESS, SCALA)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: scaler_module
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  outlier_rejection_method:
    name: outlier_rejection_method
    description: Method for rejecting outlier reflections
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: outlier_rejection_method
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  phasing_method:
    name: phasing_method
    description: Phasing method used for X-ray crystallography structure determination
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: phasing_method
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: PhasingMethodEnum
  search_model_pdb_id:
    name: search_model_pdb_id
    description: PDB ID of search model for molecular replacement
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: search_model_pdb_id
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  tls_used:
    name: tls_used
    description: Whether TLS (Translation/Libration/Screw) refinement was used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: tls_used
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: boolean
  ncs_used:
    name: ncs_used
    description: Whether Non-Crystallographic Symmetry restraints were used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ncs_used
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: boolean
  restraints_other:
    name: restraints_other
    description: Other restraints applied during refinement
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: restraints_other
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  ligands_cofactors:
    name: ligands_cofactors
    description: Ligands or cofactors modeled in the structure
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ligands_cofactors
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  number_of_waters:
    name: number_of_waters
    description: Number of water molecules modeled
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: number_of_waters
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  refinement_resolution_a:
    name: refinement_resolution_a
    description: Resolution cutoff used for refinement in Angstroms
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: refinement_resolution_a
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  deposited_to_pdb:
    name: deposited_to_pdb
    description: Whether structure was deposited to PDB
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: deposited_to_pdb
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: boolean
  pdb_id:
    name: pdb_id
    description: PDB accession code if deposited
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: pdb_id
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  validation_report_path:
    name: validation_report_path
    description: Path to validation report
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: validation_report_path
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  space_group:
    name: space_group
    description: Crystallographic space group
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Space_Group
    - mmCIF:_symmetry.space_group_name_H-M
    - ispyb:AutoProcScaling.spaceGroup
    rank: 1000
    alias: space_group
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: string
  unit_cell_a:
    name: unit_cell_a
    description: Unit cell parameter a, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_a
    - mmCIF:_cell.length_a
    rank: 1000
    alias: unit_cell_a
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_b:
    name: unit_cell_b
    description: Unit cell parameter b, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_b
    - mmCIF:_cell.length_b
    rank: 1000
    alias: unit_cell_b
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  unit_cell_c:
    name: unit_cell_c
    description: Unit cell parameter c, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Unit_Cell_c
    - mmCIF:_cell.length_c
    rank: 1000
    alias: unit_cell_c
    owner: WorkflowRun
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
    - nsls2:Unit_Cell_alpha
    - mmCIF:_cell.angle_alpha
    rank: 1000
    alias: unit_cell_alpha
    owner: WorkflowRun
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
    - nsls2:Unit_Cell_beta
    - mmCIF:_cell.angle_beta
    rank: 1000
    alias: unit_cell_beta
    owner: WorkflowRun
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
    - nsls2:Unit_Cell_gamma
    - mmCIF:_cell.angle_gamma
    rank: 1000
    alias: unit_cell_gamma
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  resolution_high:
    name: resolution_high
    description: High resolution limit, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Resolution_High_A
    - mmCIF:_reflns.d_resolution_high
    - ispyb:AutoProcScalingStatistics.resolutionLimitHigh
    rank: 1000
    alias: resolution_high
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  resolution_low:
    name: resolution_low
    description: Low resolution limit, typically specified in Angstroms (Å). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Resolution_Low_A
    - mmCIF:_reflns.d_resolution_low
    - ispyb:AutoProcScalingStatistics.resolutionLimitLow
    rank: 1000
    alias: resolution_low
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rmerge:
    name: rmerge
    description: Rmerge - merge R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: rmerge
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  rpim:
    name: rpim
    description: Rpim - precision-indicating merging R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: rpim
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  cc_half:
    name: cc_half
    description: Half-set correlation coefficient CC(1/2)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cc_half
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  completeness_percent:
    name: completeness_percent
    description: Data completeness as a percentage (0-100). Data providers may specify
      as a decimal fraction or percentage by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Completeness
    - mmCIF:_reflns.percent_possible_obs
    - ispyb:AutoProcScalingStatistics.completeness
    rank: 1000
    alias: completeness_percent
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  i_over_sigma:
    name: i_over_sigma
    description: Mean I/sigma(I) - signal to noise ratio
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: i_over_sigma
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - ResolutionShell
    range: QuantityValue
    inlined: true
  wilson_b_factor:
    name: wilson_b_factor
    description: Wilson B-factor, typically specified in Angstroms squared (Ų). Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Wilson_B
    - mmCIF:_reflns.B_iso_Wilson_estimate
    rank: 1000
    alias: wilson_b_factor
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  multiplicity:
    name: multiplicity
    description: Data multiplicity (redundancy)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: multiplicity
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    - ResolutionShell
    range: QuantityValue
    inlined: true
  anomalous_completeness:
    name: anomalous_completeness
    description: Completeness of anomalous data as a percentage (0-100). Data providers
      may specify as a decimal fraction or percentage by including the unit in the
      QuantityValue.
    comments:
    - Completeness of Bijvoet pairs
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - ispyb:AutoProcScalingStatistics.anomalousCompleteness
    rank: 1000
    alias: anomalous_completeness
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  anomalous_multiplicity:
    name: anomalous_multiplicity
    description: Multiplicity of anomalous data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: anomalous_multiplicity
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  cc_anomalous:
    name: cc_anomalous
    description: Anomalous correlation coefficient
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cc_anomalous
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  r_anomalous:
    name: r_anomalous
    description: Anomalous R-factor
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: r_anomalous
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  sig_anomalous:
    name: sig_anomalous
    description: Mean anomalous difference signal
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sig_anomalous
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  n_total_observations:
    name: n_total_observations
    description: Total number of observations (before merging)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.number_all
    rank: 1000
    alias: n_total_observations
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  n_total_unique:
    name: n_total_unique
    description: Total number of unique reflections
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_reflns.number_obs
    rank: 1000
    alias: n_total_unique
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ispyb_auto_proc_program_id:
    name: ispyb_auto_proc_program_id
    description: ISPyB AutoProcProgram.autoProcProgramId
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ispyb_auto_proc_program_id
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ispyb_auto_proc_scaling_id:
    name: ispyb_auto_proc_scaling_id
    description: ISPyB AutoProcScaling.autoProcScalingId
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ispyb_auto_proc_scaling_id
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rwork:
    name: rwork
    description: Refinement R-factor (working set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_work
    rank: 1000
    alias: rwork
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rfree:
    name: rfree
    description: R-free (test set)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_refine.ls_R_factor_R_free
    rank: 1000
    alias: rfree
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rmsd_bonds:
    name: rmsd_bonds
    description: RMSD from ideal bond lengths, typically specified in Angstroms (Å).
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:RMSD_bonds
    - mmCIF:_refine.pdbx_ls_sigma_F
    rank: 1000
    alias: rmsd_bonds
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  rmsd_angles:
    name: rmsd_angles
    description: RMSD from ideal bond angles, typically specified in degrees. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:RMSD_angles
    - mmCIF:_refine.pdbx_ls_sigma_I
    rank: 1000
    alias: rmsd_angles
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ramachandran_favored:
    name: ramachandran_favored
    description: Percentage of residues in favored Ramachandran regions (0-100). Data
      providers may specify as a decimal fraction or percentage by including the unit
      in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ramachandran_Favored
    - mmCIF:_pdbx_struct_quality.ramachandran_favored
    rank: 1000
    alias: ramachandran_favored
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  ramachandran_outliers:
    name: ramachandran_outliers
    description: Percentage of Ramachandran outliers (0-100). Data providers may specify
      as a decimal fraction or percentage by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Ramachandran_Outliers
    - mmCIF:_pdbx_struct_quality.ramachandran_outliers
    rank: 1000
    alias: ramachandran_outliers
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: QuantityValue
    inlined: true
  clashscore:
    name: clashscore
    description: MolProbity clashscore
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: clashscore
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - QualityMetrics
    range: QuantityValue
    inlined: true
  processing_notes:
    name: processing_notes
    description: Additional notes about processing
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: processing_notes
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  compute_resources:
    name: compute_resources
    description: Computational resources used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: compute_resources
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: ComputeResources
  started_at:
    name: started_at
    description: Workflow start time
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: started_at
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  completed_at:
    name: completed_at
    description: Workflow completion time
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: completed_at
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: string
  motion_correction_params:
    name: motion_correction_params
    description: Motion correction specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: motion_correction_params
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: MotionCorrectionParameters
  ctf_estimation_params:
    name: ctf_estimation_params
    description: CTF estimation specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: ctf_estimation_params
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: CTFEstimationParameters
  particle_picking_params:
    name: particle_picking_params
    description: Particle picking specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: particle_picking_params
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: ParticlePickingParameters
  md_simulation_params:
    name: md_simulation_params
    description: Molecular dynamics simulation parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: md_simulation_params
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: MDSimulationParameters
  refinement_params:
    name: refinement_params
    description: 3D refinement specific parameters
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: refinement_params
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: RefinementParameters
  fsc_curve:
    name: fsc_curve
    description: Fourier Shell Correlation curve data
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: fsc_curve
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: FSCCurve
  number_of_particles:
    name: number_of_particles
    description: 'Number of particle images the workflow used. For a reconstruction,
      a heterogeneity analysis or a model inferred from particles, count the particles
      that went into the result, not the stack it was drawn from: a run that used
      1,000 of 374,814 deposited particles records 1,000.'
    comments:
    - Where a run yields one output per conformational state or class, the per-state
      counts go on WorkflowOutputAssociation.number_of_particles and this field holds
      their total
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_em_3d_reconstruction.num_particles
    rank: 1000
    alias: number_of_particles
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    - WorkflowOutputAssociation
    range: integer
    minimum_value: 0
  output_files:
    name: output_files
    description: Output files generated
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: output_files
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: DataFile
    multivalued: true
  resolution_shells:
    name: resolution_shells
    description: Statistics per resolution shell, as the data-reduction or scaling
      program reported them. The overall statistics stay on the run itself; a shell
      table adds the breakdown, of which the highest-resolution shell is the one most
      often quoted.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: resolution_shells
    owner: WorkflowRun
    domain_of:
    - WorkflowRun
    range: ResolutionShell
    multivalued: true
    inlined: true
    inlined_as_list: true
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
    owner: WorkflowRun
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
    owner: WorkflowRun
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
    owner: WorkflowRun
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
    owner: WorkflowRun
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: WorkflowRun
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>