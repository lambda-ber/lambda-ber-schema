

# Class: StudyPublicationAssociation 


_Links a study to a publication that describes it_





URI: [lambda:StudyPublicationAssociation](http://w3id.org/lambda/StudyPublicationAssociation)





```mermaid
 classDiagram
    class StudyPublicationAssociation
    click StudyPublicationAssociation href "../StudyPublicationAssociation/"
      StudyPublicationAssociation : is_primary
        
      StudyPublicationAssociation : publication_id
        
          
    
        
        
        StudyPublicationAssociation --> "1" Publication : publication_id
        click Publication href "../Publication/"
    

        
      StudyPublicationAssociation : study_id
        
          
    
        
        
        StudyPublicationAssociation --> "1" Study : study_id
        click Study href "../Study/"
    

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [study_id](study_id.md) | 1 <br/> [Study](Study.md) |  | direct |
| [publication_id](publication_id.md) | 1 <br/> [Publication](Publication.md) |  | direct |
| [is_primary](is_primary.md) | 0..1 <br/> [Boolean](Boolean.md) | Whether this is the study's primary citation | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [study_publication_associations](study_publication_associations.md) | range | [StudyPublicationAssociation](StudyPublicationAssociation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:StudyPublicationAssociation |
| native | lambda:StudyPublicationAssociation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: StudyPublicationAssociation
description: Links a study to a publication that describes it
from_schema: http://w3id.org/lambda/
attributes:
  study_id:
    name: study_id
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - StudyPublicationAssociation
    - StudySampleAssociation
    - StudyExperimentAssociation
    - StudyWorkflowAssociation
    - StudyPersonAssociation
    - StudyOrganizationAssociation
    range: Study
    required: true
  publication_id:
    name: publication_id
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - StudyPublicationAssociation
    range: Publication
    required: true
  is_primary:
    name: is_primary
    description: Whether this is the study's primary citation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - StudyPublicationAssociation
    range: boolean

```
</details>

### Induced

<details>
```yaml
name: StudyPublicationAssociation
description: Links a study to a publication that describes it
from_schema: http://w3id.org/lambda/
attributes:
  study_id:
    name: study_id
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: study_id
    owner: StudyPublicationAssociation
    domain_of:
    - StudyPublicationAssociation
    - StudySampleAssociation
    - StudyExperimentAssociation
    - StudyWorkflowAssociation
    - StudyPersonAssociation
    - StudyOrganizationAssociation
    range: Study
    required: true
  publication_id:
    name: publication_id
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: publication_id
    owner: StudyPublicationAssociation
    domain_of:
    - StudyPublicationAssociation
    range: Publication
    required: true
  is_primary:
    name: is_primary
    description: Whether this is the study's primary citation
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: is_primary
    owner: StudyPublicationAssociation
    domain_of:
    - StudyPublicationAssociation
    range: boolean

```
</details>