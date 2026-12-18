

# Class: TextValue 


_A value described using a text string, optionally with a controlled vocabulary ID._





URI: [nmdc:TextValue](https://w3id.org/nmdc/TextValue)





```mermaid
 classDiagram
    class TextValue
    click TextValue href "../TextValue/"
      AttributeValue <|-- TextValue
        click AttributeValue href "../AttributeValue/"
      
      TextValue : attribute
        
          
    
        
        
        TextValue --> "0..1" Attribute : attribute
        click Attribute href "../Attribute/"
    

        
      TextValue : raw_value
        
      TextValue : value
        
      TextValue : value_cv_id
        
      
```





## Inheritance
* [AttributeValue](AttributeValue.md)
    * **TextValue**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [value](value.md) | 1 <br/> [String](String.md) | The text value | direct |
| [value_cv_id](value_cv_id.md) | 0..1 <br/> [Curie](Curie.md) | For values in a controlled vocabulary, the CV ID for the value | direct |
| [attribute](attribute.md) | 0..1 <br/> [Attribute](Attribute.md) | The attribute being represented | [AttributeValue](AttributeValue.md) |
| [raw_value](raw_value.md) | 0..1 <br/> [String](String.md) | Unnormalized atomic string representation, suggested syntax {number} {unit} | [AttributeValue](AttributeValue.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Sample](Sample.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [Protein](Protein.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [ProteinConstruct](ProteinConstruct.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [NucleicAcid](NucleicAcid.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SmallMolecule](SmallMolecule.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SampleComponent](SampleComponent.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SamplePreparation](SamplePreparation.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [Instrument](Instrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [CryoEMInstrument](CryoEMInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [XRayInstrument](XRayInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SANSInstrument](SANSInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [NMRInstrument](NMRInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SAXSInstrument](SAXSInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [BeamlineInstrument](BeamlineInstrument.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [ExperimentRun](ExperimentRun.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [WorkflowRun](WorkflowRun.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [TiltSeries](TiltSeries.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [Tomogram](Tomogram.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |
| [SpatialAnnotation](SpatialAnnotation.md) | [additional_properties](additional_properties.md) | range | [TextValue](TextValue.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | nmdc:TextValue |
| native | lambda:TextValue |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: TextValue
description: A value described using a text string, optionally with a controlled vocabulary
  ID.
from_schema: http://w3id.org/lambda/
is_a: AttributeValue
attributes:
  value:
    name: value
    description: The text value
    from_schema: http://w3id.org/lambda/types
    domain_of:
    - TextValue
    - DateTimeValue
    - BiophysicalProperty
    range: string
    required: true
  value_cv_id:
    name: value_cv_id
    description: For values in a controlled vocabulary, the CV ID for the value.
    from_schema: http://w3id.org/lambda/types
    domain_of:
    - TextValue
    range: curie
class_uri: nmdc:TextValue

```
</details>

### Induced

<details>
```yaml
name: TextValue
description: A value described using a text string, optionally with a controlled vocabulary
  ID.
from_schema: http://w3id.org/lambda/
is_a: AttributeValue
attributes:
  value:
    name: value
    description: The text value
    from_schema: http://w3id.org/lambda/types
    alias: value
    owner: TextValue
    domain_of:
    - TextValue
    - DateTimeValue
    - BiophysicalProperty
    range: string
    required: true
  value_cv_id:
    name: value_cv_id
    description: For values in a controlled vocabulary, the CV ID for the value.
    from_schema: http://w3id.org/lambda/types
    alias: value_cv_id
    owner: TextValue
    domain_of:
    - TextValue
    range: curie
  attribute:
    name: attribute
    description: The attribute being represented.
    from_schema: http://w3id.org/lambda/types
    alias: attribute
    owner: TextValue
    domain_of:
    - AttributeValue
    range: Attribute
  raw_value:
    name: raw_value
    description: Unnormalized atomic string representation, suggested syntax {number}
      {unit}
    from_schema: http://w3id.org/lambda/types
    alias: raw_value
    owner: TextValue
    domain_of:
    - AttributeValue
    range: string
class_uri: nmdc:TextValue

```
</details>