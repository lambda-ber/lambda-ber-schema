

# Class: SpatialAnnotation 


_A statement that objects of one kind were located in a tomogram: what they are, how they were found, how far to trust it, and who did it. The geometry is elsewhere. Each AnnotationShape gives one representation (points, a mask, a mesh), and the shape's files hold the coordinates or voxels._





URI: [lambda:SpatialAnnotation](http://w3id.org/lambda/SpatialAnnotation)





```mermaid
 classDiagram
    class SpatialAnnotation
    click SpatialAnnotation href "../SpatialAnnotation/"
      NamedThing <|-- SpatialAnnotation
        click NamedThing href "../NamedThing/"
      
      SpatialAnnotation : additional_metrics
        
          
    
        
        
        SpatialAnnotation --> "*" QuantityValue : additional_metrics
        click QuantityValue href "../QuantityValue/"
    

        
      SpatialAnnotation : additional_properties
        
          
    
        
        
        SpatialAnnotation --> "*" TextValue : additional_properties
        click TextValue href "../TextValue/"
    

        
      SpatialAnnotation : annotated_object
        
          
    
        
        
        SpatialAnnotation --> "0..1 _recommended_" OntologyTerm : annotated_object
        click OntologyTerm href "../OntologyTerm/"
    

        
      SpatialAnnotation : annotation_version
        
      SpatialAnnotation : confidence_precision
        
          
    
        
        
        SpatialAnnotation --> "0..1" QuantityValue : confidence_precision
        click QuantityValue href "../QuantityValue/"
    

        
      SpatialAnnotation : confidence_recall
        
          
    
        
        
        SpatialAnnotation --> "0..1" QuantityValue : confidence_recall
        click QuantityValue href "../QuantityValue/"
    

        
      SpatialAnnotation : description
        
      SpatialAnnotation : ground_truth_status
        
      SpatialAnnotation : ground_truth_used
        
      SpatialAnnotation : id
        
      SpatialAnnotation : method_description
        
      SpatialAnnotation : method_links
        
          
    
        
        
        SpatialAnnotation --> "*" AnnotationMethodLink : method_links
        click AnnotationMethodLink href "../AnnotationMethodLink/"
    

        
      SpatialAnnotation : method_type
        
          
    
        
        
        SpatialAnnotation --> "0..1" AnnotationMethodTypeEnum : method_type
        click AnnotationMethodTypeEnum href "../AnnotationMethodTypeEnum/"
    

        
      SpatialAnnotation : object_count
        
      SpatialAnnotation : object_description
        
      SpatialAnnotation : object_name
        
      SpatialAnnotation : object_state
        
      SpatialAnnotation : sample_component_id
        
          
    
        
        
        SpatialAnnotation --> "0..1" SampleComponent : sample_component_id
        click SampleComponent href "../SampleComponent/"
    

        
      SpatialAnnotation : software_name
        
      SpatialAnnotation : title
        
      SpatialAnnotation : workflow_id
        
          
    
        
        
        SpatialAnnotation --> "0..1" WorkflowRun : workflow_id
        click WorkflowRun href "../WorkflowRun/"
    

        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **SpatialAnnotation**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [additional_metrics](additional_metrics.md) | * <br/> [QuantityValue](QuantityValue.md) | Numeric values the source reports that have no named slot on this class, each... | direct |
| [additional_properties](additional_properties.md) | * <br/> [TextValue](TextValue.md) | Text values the source reports that have no named slot on this class, each a ... | direct |
| [annotated_object](annotated_object.md) | 0..1 _recommended_ <br/> [OntologyTerm](OntologyTerm.md) | Ontology or database term for the kind of object located, as a CURIE: GO for ... | direct |
| [object_name](object_name.md) | 1 <br/> [String](String.md) | Name of the kind of object located, as the annotator gave it (e | direct |
| [object_description](object_description.md) | 0..1 <br/> [String](String.md) | Anything about the located objects that the name and state do not say | direct |
| [object_state](object_state.md) | 0..1 <br/> [String](String.md) | State of the located objects, where the annotation distinguishes one (e | direct |
| [object_count](object_count.md) | 0..1 <br/> [Integer](Integer.md) | Number of objects located | direct |
| [sample_component_id](sample_component_id.md) | 0..1 <br/> [SampleComponent](SampleComponent.md) | The constituent of the sample that the located objects are, where the sample'... | direct |
| [method_type](method_type.md) | 0..1 <br/> [AnnotationMethodTypeEnum](AnnotationMethodTypeEnum.md) | How far the annotation was made by hand or by software | direct |
| [method_description](method_description.md) | 0..1 <br/> [String](String.md) | How the annotation was made, in words (e | direct |
| [software_name](software_name.md) | 0..1 <br/> [String](String.md) | Software used to make the annotation | direct |
| [workflow_id](workflow_id.md) | 0..1 <br/> [WorkflowRun](WorkflowRun.md) | The workflow run that produced this annotation, such as a segmentation, templ... | direct |
| [method_links](method_links.md) | * <br/> [AnnotationMethodLink](AnnotationMethodLink.md) | Links to the method's source code, model weights, documentation or website | direct |
| [ground_truth_status](ground_truth_status.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether the annotator considers this annotation ground truth | direct |
| [confidence_precision](confidence_precision.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Share of the located objects that are truly the object, typically specified a... | direct |
| [confidence_recall](confidence_recall.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Share of the true objects that were located, typically specified as a percent... | direct |
| [ground_truth_used](ground_truth_used.md) | 0..1 <br/> [String](String.md) | What the precision and recall were measured against: another annotation, a fi... | direct |
| [annotation_version](annotation_version.md) | 0..1 <br/> [String](String.md) | Version of the annotation, as its source gives it (e | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [spatial_annotations](spatial_annotations.md) | range | [SpatialAnnotation](SpatialAnnotation.md) |
| [AnnotationShape](AnnotationShape.md) | [annotation_id](annotation_id.md) | range | [SpatialAnnotation](SpatialAnnotation.md) |
| [SpatialAnnotationPersonAssociation](SpatialAnnotationPersonAssociation.md) | [annotation_id](annotation_id.md) | range | [SpatialAnnotation](SpatialAnnotation.md) |







## Comments

* Corresponds to a Biohub CryoET Data Portal Annotation. The portal's published shapes and files are AnnotationShape rows, AnnotationShapeFileAssociation rows and DataFile records here.
* Which tomograms an annotation applies to is recorded per file, in AnnotationFileReconstructionAssociation, so one annotation can apply to several reconstructions.
* It says where things of a kind are, not what any protein does. A GO term in annotated_object classifies the located objects; it does not assert that a Protein has that location or function, and must not be copied into ProteinAnnotation. Assertions about a protein are made there, on their own evidence.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:SpatialAnnotation |
| native | lambda:SpatialAnnotation |
| exact | cdp:Annotation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: SpatialAnnotation
description: 'A statement that objects of one kind were located in a tomogram: what
  they are, how they were found, how far to trust it, and who did it. The geometry
  is elsewhere. Each AnnotationShape gives one representation (points, a mask, a mesh),
  and the shape''s files hold the coordinates or voxels.'
comments:
- Corresponds to a Biohub CryoET Data Portal Annotation. The portal's published shapes
  and files are AnnotationShape rows, AnnotationShapeFileAssociation rows and DataFile
  records here.
- Which tomograms an annotation applies to is recorded per file, in AnnotationFileReconstructionAssociation,
  so one annotation can apply to several reconstructions.
- It says where things of a kind are, not what any protein does. A GO term in annotated_object
  classifies the located objects; it does not assert that a Protein has that location
  or function, and must not be copied into ProteinAnnotation. Assertions about a protein
  are made there, on their own evidence.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation
is_a: NamedThing
slots:
- additional_metrics
- additional_properties
attributes:
  annotated_object:
    name: annotated_object
    description: 'Ontology or database term for the kind of object located, as a CURIE:
      GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for
      a protein, CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO
      for the specimen itself, support film, contamination and image artifacts.'
    comments:
    - Only the CURIE is stored; write the term's name in object_name.
    - 'Portal identifiers are normalized to this schema''s prefixes: UniProtKB:P03630
      becomes uniprot:P03630, and PDB-7BLG becomes pdb:7BLG. Where the source''s own
      spelling has to be kept, put it in additional_properties.'
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Annotation.object_id
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: OntologyTerm
    recommended: true
  object_name:
    name: object_name
    description: Name of the kind of object located, as the annotator gave it (e.g.,
      cytosolic ribosome, membrane, microtubule)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_name
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string
    required: true
  object_description:
    name: object_description
    description: Anything about the located objects that the name and state do not
      say
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_description
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string
  object_state:
    name: object_state
    description: State of the located objects, where the annotation distinguishes
      one (e.g., apo, dimeric, 96 nm repeat, limiting membrane)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_state
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string
  object_count:
    name: object_count
    description: Number of objects located. 0 means they were looked for and none
      were found. Omit it when they were not counted, as for a mask of all membrane.
    comments:
    - The portal gives 0 for many masks, such as TS_026's membrane. That is read here
      as not counted rather than none found, so leave the field out instead of copying
      a 0 that comes with a mask.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_count
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: integer
    minimum_value: 0
  sample_component_id:
    name: sample_component_id
    description: The constituent of the sample that the located objects are, where
      the sample's inventory lists it. This joins where an object is to what it is
      made of and what it binds.
    comments:
    - The component has to belong to the sample that was imaged. Nothing in the schema
      checks this, or that the component's kind agrees with annotated_object.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: SampleComponent
  method_type:
    name: method_type
    description: How far the annotation was made by hand or by software
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.method_type
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: AnnotationMethodTypeEnum
  method_description:
    name: method_description
    description: How the annotation was made, in words (e.g., template matching followed
      by visual filtering)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.annotation_method
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string
  software_name:
    name: software_name
    description: Software used to make the annotation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.annotation_software
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    range: string
  workflow_id:
    name: workflow_id
    description: The workflow run that produced this annotation, such as a segmentation,
      template_matching or particle_picking run
    comments:
    - Preferred over software_name alone, since the run can carry parameters, inputs
      and outputs. Where both are given they must agree.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
  method_links:
    name: method_links
    description: Links to the method's source code, model weights, documentation or
      website
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: AnnotationMethodLink
    multivalued: true
    inlined: true
    inlined_as_list: true
  ground_truth_status:
    name: ground_truth_status
    description: Whether the annotator considers this annotation ground truth
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.ground_truth_status
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: boolean
  confidence_precision:
    name: confidence_precision
    description: Share of the located objects that are truly the object, typically
      specified as a percentage (0-100). Data providers may specify as a decimal fraction
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.confidence_precision
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: QuantityValue
    inlined: true
  confidence_recall:
    name: confidence_recall
    description: Share of the true objects that were located, typically specified
      as a percentage (0-100). Data providers may specify as a decimal fraction by
      including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.confidence_recall
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: QuantityValue
    inlined: true
  ground_truth_used:
    name: ground_truth_used
    description: 'What the precision and recall were measured against: another annotation,
      a file, or the authors'' own estimate'
    comments:
    - The portal defines this as a filename, but its published values are text such
      as "author estimation".
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.ground_truth_used
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string
  annotation_version:
    name: annotation_version
    description: Version of the annotation, as its source gives it (e.g., 1.0)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - SpatialAnnotation
    range: string

```
</details>

### Induced

<details>
```yaml
name: SpatialAnnotation
description: 'A statement that objects of one kind were located in a tomogram: what
  they are, how they were found, how far to trust it, and who did it. The geometry
  is elsewhere. Each AnnotationShape gives one representation (points, a mask, a mesh),
  and the shape''s files hold the coordinates or voxels.'
comments:
- Corresponds to a Biohub CryoET Data Portal Annotation. The portal's published shapes
  and files are AnnotationShape rows, AnnotationShapeFileAssociation rows and DataFile
  records here.
- Which tomograms an annotation applies to is recorded per file, in AnnotationFileReconstructionAssociation,
  so one annotation can apply to several reconstructions.
- It says where things of a kind are, not what any protein does. A GO term in annotated_object
  classifies the located objects; it does not assert that a Protein has that location
  or function, and must not be copied into ProteinAnnotation. Assertions about a protein
  are made there, on their own evidence.
from_schema: http://w3id.org/lambda/
exact_mappings:
- cdp:Annotation
is_a: NamedThing
attributes:
  annotated_object:
    name: annotated_object
    description: 'Ontology or database term for the kind of object located, as a CURIE:
      GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for
      a protein, CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO
      for the specimen itself, support film, contamination and image artifacts.'
    comments:
    - Only the CURIE is stored; write the term's name in object_name.
    - 'Portal identifiers are normalized to this schema''s prefixes: UniProtKB:P03630
      becomes uniprot:P03630, and PDB-7BLG becomes pdb:7BLG. Where the source''s own
      spelling has to be kept, put it in additional_properties.'
    from_schema: http://w3id.org/lambda/
    close_mappings:
    - cdp:Annotation.object_id
    rank: 1000
    alias: annotated_object
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: OntologyTerm
    recommended: true
  object_name:
    name: object_name
    description: Name of the kind of object located, as the annotator gave it (e.g.,
      cytosolic ribosome, membrane, microtubule)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_name
    rank: 1000
    alias: object_name
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
    required: true
  object_description:
    name: object_description
    description: Anything about the located objects that the name and state do not
      say
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_description
    rank: 1000
    alias: object_description
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
  object_state:
    name: object_state
    description: State of the located objects, where the annotation distinguishes
      one (e.g., apo, dimeric, 96 nm repeat, limiting membrane)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_state
    rank: 1000
    alias: object_state
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
  object_count:
    name: object_count
    description: Number of objects located. 0 means they were looked for and none
      were found. Omit it when they were not counted, as for a mask of all membrane.
    comments:
    - The portal gives 0 for many masks, such as TS_026's membrane. That is read here
      as not counted rather than none found, so leave the field out instead of copying
      a 0 that comes with a mask.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.object_count
    rank: 1000
    alias: object_count
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: integer
    minimum_value: 0
  sample_component_id:
    name: sample_component_id
    description: The constituent of the sample that the located objects are, where
      the sample's inventory lists it. This joins where an object is to what it is
      made of and what it binds.
    comments:
    - The component has to belong to the sample that was imaged. Nothing in the schema
      checks this, or that the component's kind agrees with annotated_object.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: sample_component_id
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: SampleComponent
  method_type:
    name: method_type
    description: How far the annotation was made by hand or by software
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.method_type
    rank: 1000
    alias: method_type
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: AnnotationMethodTypeEnum
  method_description:
    name: method_description
    description: How the annotation was made, in words (e.g., template matching followed
      by visual filtering)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.annotation_method
    rank: 1000
    alias: method_description
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
  software_name:
    name: software_name
    description: Software used to make the annotation
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.annotation_software
    alias: software_name
    owner: SpatialAnnotation
    domain_of:
    - WorkflowRun
    - TiltSeriesAlignment
    - SpatialAnnotation
    range: string
  workflow_id:
    name: workflow_id
    description: The workflow run that produced this annotation, such as a segmentation,
      template_matching or particle_picking run
    comments:
    - Preferred over software_name alone, since the run can carry parameters, inputs
      and outputs. Where both are given they must agree.
    from_schema: http://w3id.org/lambda/
    alias: workflow_id
    owner: SpatialAnnotation
    domain_of:
    - TiltSeriesAlignment
    - SpatialAnnotation
    - StudyWorkflowAssociation
    - WorkflowExperimentAssociation
    - WorkflowInputAssociation
    - WorkflowOutputAssociation
    - WorkflowPersonAssociation
    range: WorkflowRun
  method_links:
    name: method_links
    description: Links to the method's source code, model weights, documentation or
      website
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: method_links
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: AnnotationMethodLink
    multivalued: true
    inlined: true
    inlined_as_list: true
  ground_truth_status:
    name: ground_truth_status
    description: Whether the annotator considers this annotation ground truth
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.ground_truth_status
    rank: 1000
    alias: ground_truth_status
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: boolean
  confidence_precision:
    name: confidence_precision
    description: Share of the located objects that are truly the object, typically
      specified as a percentage (0-100). Data providers may specify as a decimal fraction
      by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.confidence_precision
    rank: 1000
    alias: confidence_precision
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: QuantityValue
    inlined: true
  confidence_recall:
    name: confidence_recall
    description: Share of the true objects that were located, typically specified
      as a percentage (0-100). Data providers may specify as a decimal fraction by
      including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.confidence_recall
    rank: 1000
    alias: confidence_recall
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: QuantityValue
    inlined: true
  ground_truth_used:
    name: ground_truth_used
    description: 'What the precision and recall were measured against: another annotation,
      a file, or the authors'' own estimate'
    comments:
    - The portal defines this as a filename, but its published values are text such
      as "author estimation".
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - cdp:Annotation.ground_truth_used
    rank: 1000
    alias: ground_truth_used
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
  annotation_version:
    name: annotation_version
    description: Version of the annotation, as its source gives it (e.g., 1.0)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: annotation_version
    owner: SpatialAnnotation
    domain_of:
    - SpatialAnnotation
    range: string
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
    owner: SpatialAnnotation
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
    owner: SpatialAnnotation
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
    owner: SpatialAnnotation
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
    owner: SpatialAnnotation
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: SpatialAnnotation
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>