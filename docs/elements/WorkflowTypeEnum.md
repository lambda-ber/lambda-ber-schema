# Enum: WorkflowTypeEnum 




_Types of processing workflows_



URI: [lambda:WorkflowTypeEnum](http://w3id.org/lambda/WorkflowTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| motion_correction | None | Motion correction for cryo-EM |
| ctf_estimation | None | CTF estimation |
| particle_picking | None | Particle picking |
| classification_2d | None | 2D classification |
| classification_3d | None | 3D classification |
| refinement | None | 3D refinement |
| model_building | None | Atomic model building |
| phasing | None | Phase determination |
| integration | None | Data integration |
| scaling | None | Data scaling |
| saxs_analysis | None | SAXS data analysis |
| xas_normalization | None | XAS data normalization and background subtraction |
| xanes_analysis | None | XANES spectral analysis and edge fitting |
| exafs_analysis | None | EXAFS data analysis and shell fitting |
| em_2d_classification | None | EM 2D classification |
| mass_spec_deconvolution | None | Mass spectrometry deconvolution |
| particle_extraction | None | Particle extraction from micrographs |
| ab_initio | None | Ab initio 3D reconstruction |
| postprocessing | None | Map post-processing and sharpening |
| map_validation | None | 3D map validation |
| model_refinement | None | Atomic model refinement |
| model_validation | None | Model validation and quality assessment |
| structure_prediction | None | Prediction of an atomic model from sequence, with no experimental data (e |
| heterogeneity_analysis | None | Analysis of conformational or compositional heterogeneity across particles, d... |
| particle_to_model_inference | None | An atomic model inferred directly from particle images, with no reconstructed... |
| tilt_series_alignment | None | Alignment of the images of a tilt series to a common tilt axis, by fiducial t... |
| tomogram_reconstruction | None | Reconstruction of a tomogram from an aligned tilt series (e |
| ctf_correction | None | Correction of images or a tomogram for the contrast transfer function, as dis... |
| denoising | None | Noise reduction of images or volumes, often by a trained network (e |
| segmentation | None | Labelling voxels of a tomogram or map as belonging to a structure such as a m... |
| template_matching | None | Locating copies of a known structure in a tomogram or micrograph by cross-cor... |
| subtomogram_averaging | None | Alignment and averaging of subvolumes extracted from tomograms to obtain a hi... |
| md_system_setup | None | MD system preparation - parameterization, solvation, topology building |
| md_minimization | None | Energy minimization prior to MD simulation |
| md_equilibration | None | MD equilibration - heating and NPT/NVT equilibration phases |
| md_production | None | Production molecular dynamics simulation |
| md_analysis | None | Post-simulation trajectory analysis (RMSD, RMSF, clustering, etc |




## Slots

| Name | Description |
| ---  | --- |
| [workflow_type](workflow_type.md) | Type of processing workflow |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: WorkflowTypeEnum
description: Types of processing workflows
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  motion_correction:
    text: motion_correction
    description: Motion correction for cryo-EM
  ctf_estimation:
    text: ctf_estimation
    description: CTF estimation
  particle_picking:
    text: particle_picking
    description: Particle picking
  classification_2d:
    text: classification_2d
    description: 2D classification
  classification_3d:
    text: classification_3d
    description: 3D classification
  refinement:
    text: refinement
    description: 3D refinement
  model_building:
    text: model_building
    description: Atomic model building
  phasing:
    text: phasing
    description: Phase determination
  integration:
    text: integration
    description: Data integration
  scaling:
    text: scaling
    description: Data scaling
  saxs_analysis:
    text: saxs_analysis
    description: SAXS data analysis
  xas_normalization:
    text: xas_normalization
    description: XAS data normalization and background subtraction
  xanes_analysis:
    text: xanes_analysis
    description: XANES spectral analysis and edge fitting
  exafs_analysis:
    text: exafs_analysis
    description: EXAFS data analysis and shell fitting
    comments:
    - Includes Fourier transform, back-transform, and coordination shell fitting
  em_2d_classification:
    text: em_2d_classification
    description: EM 2D classification
  mass_spec_deconvolution:
    text: mass_spec_deconvolution
    description: Mass spectrometry deconvolution
  particle_extraction:
    text: particle_extraction
    description: Particle extraction from micrographs
  ab_initio:
    text: ab_initio
    description: Ab initio 3D reconstruction
  postprocessing:
    text: postprocessing
    description: Map post-processing and sharpening
  map_validation:
    text: map_validation
    description: 3D map validation
  model_refinement:
    text: model_refinement
    description: Atomic model refinement
  model_validation:
    text: model_validation
    description: Model validation and quality assessment
  structure_prediction:
    text: structure_prediction
    description: Prediction of an atomic model from sequence, with no experimental
      data (e.g., AlphaFold, RoseTTAFold, Boltz)
    comments:
    - Its predicted model, linked as a WorkflowInputAssociation with input_type structure_prior,
      is how a later run records that it started from a prediction
  heterogeneity_analysis:
    text: heterogeneity_analysis
    description: Analysis of conformational or compositional heterogeneity across
      particles, discrete or continuous, that assigns particles to states or places
      them on a latent space (e.g., cryoDRGN, RECOVAR, 3DVA)
  particle_to_model_inference:
    text: particle_to_model_inference
    description: An atomic model inferred directly from particle images, with no reconstructed
      map in between, usually guided by a structure-prediction prior and refining
      particle poses as it goes (e.g., Fold'EM)
    comments:
    - Distinct from model_building, which fits a model into a map that an earlier
      refinement produced
    - Record the particles as input_type particles, the prior as input_type structure_prior,
      and one output per state with conformational_state set
  tilt_series_alignment:
    text: tilt_series_alignment
    description: Alignment of the images of a tilt series to a common tilt axis, by
      fiducial tracking, patch tracking or projection matching (e.g., IMOD etomo,
      AreTomo)
  tomogram_reconstruction:
    text: tomogram_reconstruction
    description: Reconstruction of a tomogram from an aligned tilt series (e.g., weighted
      back-projection, SART, SIRT)
  ctf_correction:
    text: ctf_correction
    description: Correction of images or a tomogram for the contrast transfer function,
      as distinct from estimating it (e.g., phase flipping, 3D CTF correction in novaCTF)
    comments:
    - Use ctf_estimation for fitting the CTF parameters
  denoising:
    text: denoising
    description: Noise reduction of images or volumes, often by a trained network
      (e.g., cryoCARE, Topaz-Denoise, IsoNet)
  segmentation:
    text: segmentation
    description: Labelling voxels of a tomogram or map as belonging to a structure
      such as a membrane, filament or organelle (e.g., MemBrain, Amira, membrain-seg)
  template_matching:
    text: template_matching
    description: Locating copies of a known structure in a tomogram or micrograph
      by cross-correlation with a template (e.g., pytom-match-pick, GAPSTOP, 2DTM)
    comments:
    - For template-based picking of single particles as a step toward a reconstruction,
      particle_picking with ParticlePickingParameters.picking_method template_matching
      also fits
  subtomogram_averaging:
    text: subtomogram_averaging
    description: Alignment and averaging of subvolumes extracted from tomograms to
      obtain a higher-resolution map of a repeated structure (e.g., RELION, Warp/M,
      Dynamo, emClarity)
  md_system_setup:
    text: md_system_setup
    description: MD system preparation - parameterization, solvation, topology building
    comments:
    - Includes antechamber, parmchk2, tleap, parmed stages
  md_minimization:
    text: md_minimization
    description: Energy minimization prior to MD simulation
  md_equilibration:
    text: md_equilibration
    description: MD equilibration - heating and NPT/NVT equilibration phases
  md_production:
    text: md_production
    description: Production molecular dynamics simulation
  md_analysis:
    text: md_analysis
    description: Post-simulation trajectory analysis (RMSD, RMSF, clustering, etc.)
    comments:
    - Analysis parameter class to be added in a future revision

```
</details>