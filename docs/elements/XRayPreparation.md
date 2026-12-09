

# Class: XRayPreparation 


_X-ray crystallography specific preparation_





URI: [lambda:XRayPreparation](http://w3id.org/lambda/XRayPreparation)





```mermaid
 classDiagram
    class XRayPreparation
    click XRayPreparation href "../XRayPreparation/"
      TechniqueSpecificPreparation <|-- XRayPreparation
        click TechniqueSpecificPreparation href "../TechniqueSpecificPreparation/"
      
      XRayPreparation : additives
        
      XRayPreparation : cryoprotectant
        
      XRayPreparation : cryoprotectant_concentration
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : cryoprotectant_concentration
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : crystal_notes
        
      XRayPreparation : crystal_size_um
        
      XRayPreparation : crystallization_conditions
        
          
    
        
        
        XRayPreparation --> "0..1" CrystallizationConditions : crystallization_conditions
        click CrystallizationConditions href "../CrystallizationConditions/"
    

        
      XRayPreparation : crystallization_method
        
          
    
        
        
        XRayPreparation --> "0..1" CrystallizationMethodEnum : crystallization_method
        click CrystallizationMethodEnum href "../CrystallizationMethodEnum/"
    

        
      XRayPreparation : crystallization_ph
        
      XRayPreparation : description
        
      XRayPreparation : drop_ratio_protein_to_reservoir
        
      XRayPreparation : drop_volume_nl
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : drop_volume_nl
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : flash_cooling_method
        
      XRayPreparation : initial_hit_condition
        
      XRayPreparation : loop_size
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : loop_size
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : matthews_coefficient
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : matthews_coefficient
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : mounting_method
        
      XRayPreparation : mounting_temperature
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : mounting_temperature
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : optimization_strategy
        
      XRayPreparation : optimized_condition
        
      XRayPreparation : protein_buffer
        
      XRayPreparation : protein_concentration_mg_per_ml
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : protein_concentration_mg_per_ml
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : reservoir_volume_ul
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : reservoir_volume_ul
        click QuantityValue href "../QuantityValue/"
    

        
      XRayPreparation : screen_name
        
      XRayPreparation : seed_stock_dilution
        
      XRayPreparation : seeding_type
        
      XRayPreparation : soak_compound
        
      XRayPreparation : soak_conditions
        
      XRayPreparation : solvent_content_percent
        
      XRayPreparation : temperature_c
        
          
    
        
        
        XRayPreparation --> "0..1" QuantityValue : temperature_c
        click QuantityValue href "../QuantityValue/"
    

        
      
```





## Inheritance
* [AttributeGroup](AttributeGroup.md)
    * [TechniqueSpecificPreparation](TechniqueSpecificPreparation.md)
        * **XRayPreparation**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [protein_concentration_mg_per_ml](protein_concentration_mg_per_ml.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Protein concentration for crystallization in mg/mL | direct |
| [protein_buffer](protein_buffer.md) | 0..1 <br/> [String](String.md) | Buffer composition for protein solution | direct |
| [additives](additives.md) | 0..1 <br/> [String](String.md) | Additives mixed with protein before crystallization | direct |
| [crystallization_method](crystallization_method.md) | 0..1 <br/> [CrystallizationMethodEnum](CrystallizationMethodEnum.md) | Method used for crystallization | direct |
| [crystallization_conditions](crystallization_conditions.md) | 0..1 <br/> [CrystallizationConditions](CrystallizationConditions.md) | Detailed crystallization conditions | direct |
| [screen_name](screen_name.md) | 0..1 <br/> [String](String.md) | Name of crystallization screen used | direct |
| [temperature_c](temperature_c.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Crystallization temperature, typically specified in degrees Celsius | direct |
| [drop_ratio_protein_to_reservoir](drop_ratio_protein_to_reservoir.md) | 0..1 <br/> [String](String.md) | Ratio of protein to reservoir solution in drop (e | direct |
| [drop_volume_nl](drop_volume_nl.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Total drop volume, typically specified in nanoliters | direct |
| [reservoir_volume_ul](reservoir_volume_ul.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Reservoir volume, typically specified in microliters | direct |
| [seeding_type](seeding_type.md) | 0..1 <br/> [String](String.md) | Type of seeding used (micro, macro, streak) | direct |
| [seed_stock_dilution](seed_stock_dilution.md) | 0..1 <br/> [String](String.md) | Dilution factor for seed stock | direct |
| [initial_hit_condition](initial_hit_condition.md) | 0..1 <br/> [String](String.md) | Description of initial crystallization hit condition | direct |
| [optimization_strategy](optimization_strategy.md) | 0..1 <br/> [String](String.md) | Strategy used to optimize crystals | direct |
| [optimized_condition](optimized_condition.md) | 0..1 <br/> [String](String.md) | Final optimized crystallization condition | direct |
| [crystal_size_um](crystal_size_um.md) | 0..1 <br/> [String](String.md) | Crystal dimensions in micrometers | direct |
| [cryoprotectant](cryoprotectant.md) | 0..1 <br/> [String](String.md) | Cryoprotectant used | direct |
| [cryoprotectant_concentration](cryoprotectant_concentration.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Cryoprotectant concentration, typically specified as a percentage | direct |
| [soak_compound](soak_compound.md) | 0..1 <br/> [String](String.md) | Compound used for soaking (ligand, heavy atom) | direct |
| [soak_conditions](soak_conditions.md) | 0..1 <br/> [String](String.md) | Conditions for crystal soaking | direct |
| [mounting_method](mounting_method.md) | 0..1 <br/> [String](String.md) | Crystal mounting method | direct |
| [flash_cooling_method](flash_cooling_method.md) | 0..1 <br/> [String](String.md) | Flash cooling protocol | direct |
| [crystal_notes](crystal_notes.md) | 0..1 <br/> [String](String.md) | Additional notes about crystal quality and handling | direct |
| [loop_size](loop_size.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Loop size, typically specified in micrometers | direct |
| [mounting_temperature](mounting_temperature.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Temperature during mounting, typically specified in Kelvin | direct |
| [crystallization_ph](crystallization_ph.md) | 0..1 <br/> [Float](Float.md) | pH of the crystallization condition | direct |
| [matthews_coefficient](matthews_coefficient.md) | 0..1 <br/> [QuantityValue](QuantityValue.md) | Matthews coefficient V_M of the crystal, in cubic angstroms per dalton | direct |
| [solvent_content_percent](solvent_content_percent.md) | 0..1 <br/> [Float](Float.md) | Solvent content of the crystal, as a percentage of its volume | direct |
| [description](description.md) | 0..1 <br/> [String](String.md) |  | [AttributeGroup](AttributeGroup.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [SamplePreparation](SamplePreparation.md) | [xray_preparation](xray_preparation.md) | range | [XRayPreparation](XRayPreparation.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:XRayPreparation |
| native | lambda:XRayPreparation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: XRayPreparation
description: X-ray crystallography specific preparation
from_schema: http://w3id.org/lambda/
is_a: TechniqueSpecificPreparation
attributes:
  protein_concentration_mg_per_ml:
    name: protein_concentration_mg_per_ml
    description: Protein concentration for crystallization in mg/mL
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  protein_buffer:
    name: protein_buffer
    description: Buffer composition for protein solution
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  additives:
    name: additives
    description: Additives mixed with protein before crystallization
    from_schema: http://w3id.org/lambda/
    domain_of:
    - BufferComposition
    - XRayPreparation
  crystallization_method:
    name: crystallization_method
    description: Method used for crystallization
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.method
    rank: 1000
    domain_of:
    - XRayPreparation
    range: CrystallizationMethodEnum
  crystallization_conditions:
    name: crystallization_conditions
    description: Detailed crystallization conditions
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: CrystallizationConditions
  screen_name:
    name: screen_name
    description: Name of crystallization screen used
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
  temperature_c:
    name: temperature_c
    description: Crystallization temperature, typically specified in degrees Celsius.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.temp
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: QuantityValue
    inlined: true
  drop_ratio_protein_to_reservoir:
    name: drop_ratio_protein_to_reservoir
    description: Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
  drop_volume_nl:
    name: drop_volume_nl
    description: Total drop volume, typically specified in nanoliters. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  reservoir_volume_ul:
    name: reservoir_volume_ul
    description: Reservoir volume, typically specified in microliters. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: QuantityValue
    inlined: true
  seeding_type:
    name: seeding_type
    description: Type of seeding used (micro, macro, streak)
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
  seed_stock_dilution:
    name: seed_stock_dilution
    description: Dilution factor for seed stock
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
  initial_hit_condition:
    name: initial_hit_condition
    description: Description of initial crystallization hit condition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  optimization_strategy:
    name: optimization_strategy
    description: Strategy used to optimize crystals
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  optimized_condition:
    name: optimized_condition
    description: Final optimized crystallization condition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  crystal_size_um:
    name: crystal_size_um
    description: Crystal dimensions in micrometers
    from_schema: http://w3id.org/lambda/
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
  cryoprotectant:
    name: cryoprotectant
    description: Cryoprotectant used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
    range: string
  cryoprotectant_concentration:
    name: cryoprotectant_concentration
    description: Cryoprotectant concentration, typically specified as a percentage.
      Data providers may specify as decimal fraction by including the unit in the
      QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  soak_compound:
    name: soak_compound
    description: Compound used for soaking (ligand, heavy atom)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  soak_conditions:
    name: soak_conditions
    description: Conditions for crystal soaking
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  mounting_method:
    name: mounting_method
    description: Crystal mounting method
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Mount_Type
    rank: 1000
    domain_of:
    - XRayPreparation
  flash_cooling_method:
    name: flash_cooling_method
    description: Flash cooling protocol
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  crystal_notes:
    name: crystal_notes
    description: Additional notes about crystal quality and handling
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - XRayPreparation
  loop_size:
    name: loop_size
    description: Loop size, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Loop_Size
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  mounting_temperature:
    name: mounting_temperature
    description: Temperature during mounting, typically specified in Kelvin. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Temperature
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  crystallization_ph:
    name: crystallization_ph
    description: pH of the crystallization condition
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.pH
    rank: 1000
    domain_of:
    - XRayPreparation
    range: float
  matthews_coefficient:
    name: matthews_coefficient
    description: Matthews coefficient V_M of the crystal, in cubic angstroms per dalton
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal.density_Matthews
    rank: 1000
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  solvent_content_percent:
    name: solvent_content_percent
    description: Solvent content of the crystal, as a percentage of its volume
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal.density_percent_sol
    rank: 1000
    domain_of:
    - XRayPreparation
    range: float

```
</details>

### Induced

<details>
```yaml
name: XRayPreparation
description: X-ray crystallography specific preparation
from_schema: http://w3id.org/lambda/
is_a: TechniqueSpecificPreparation
attributes:
  protein_concentration_mg_per_ml:
    name: protein_concentration_mg_per_ml
    description: Protein concentration for crystallization in mg/mL
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: protein_concentration_mg_per_ml
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  protein_buffer:
    name: protein_buffer
    description: Buffer composition for protein solution
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: protein_buffer
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  additives:
    name: additives
    description: Additives mixed with protein before crystallization
    from_schema: http://w3id.org/lambda/
    alias: additives
    owner: XRayPreparation
    domain_of:
    - BufferComposition
    - XRayPreparation
    range: string
  crystallization_method:
    name: crystallization_method
    description: Method used for crystallization
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.method
    rank: 1000
    alias: crystallization_method
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: CrystallizationMethodEnum
  crystallization_conditions:
    name: crystallization_conditions
    description: Detailed crystallization conditions
    from_schema: http://w3id.org/lambda/
    alias: crystallization_conditions
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: CrystallizationConditions
  screen_name:
    name: screen_name
    description: Name of crystallization screen used
    from_schema: http://w3id.org/lambda/
    alias: screen_name
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: string
  temperature_c:
    name: temperature_c
    description: Crystallization temperature, typically specified in degrees Celsius.
      Data providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.temp
    alias: temperature_c
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: QuantityValue
    inlined: true
  drop_ratio_protein_to_reservoir:
    name: drop_ratio_protein_to_reservoir
    description: Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)
    from_schema: http://w3id.org/lambda/
    alias: drop_ratio_protein_to_reservoir
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: string
  drop_volume_nl:
    name: drop_volume_nl
    description: Total drop volume, typically specified in nanoliters. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: drop_volume_nl
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  reservoir_volume_ul:
    name: reservoir_volume_ul
    description: Reservoir volume, typically specified in microliters. Data providers
      may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    alias: reservoir_volume_ul
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: QuantityValue
    inlined: true
  seeding_type:
    name: seeding_type
    description: Type of seeding used (micro, macro, streak)
    from_schema: http://w3id.org/lambda/
    alias: seeding_type
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: string
  seed_stock_dilution:
    name: seed_stock_dilution
    description: Dilution factor for seed stock
    from_schema: http://w3id.org/lambda/
    alias: seed_stock_dilution
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: string
  initial_hit_condition:
    name: initial_hit_condition
    description: Description of initial crystallization hit condition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: initial_hit_condition
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  optimization_strategy:
    name: optimization_strategy
    description: Strategy used to optimize crystals
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: optimization_strategy
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  optimized_condition:
    name: optimized_condition
    description: Final optimized crystallization condition
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: optimized_condition
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  crystal_size_um:
    name: crystal_size_um
    description: Crystal dimensions in micrometers
    from_schema: http://w3id.org/lambda/
    alias: crystal_size_um
    owner: XRayPreparation
    domain_of:
    - CrystallizationConditions
    - XRayPreparation
    range: string
  cryoprotectant:
    name: cryoprotectant
    description: Cryoprotectant used
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cryoprotectant
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  cryoprotectant_concentration:
    name: cryoprotectant_concentration
    description: Cryoprotectant concentration, typically specified as a percentage.
      Data providers may specify as decimal fraction by including the unit in the
      QuantityValue.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: cryoprotectant_concentration
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  soak_compound:
    name: soak_compound
    description: Compound used for soaking (ligand, heavy atom)
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: soak_compound
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  soak_conditions:
    name: soak_conditions
    description: Conditions for crystal soaking
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: soak_conditions
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  mounting_method:
    name: mounting_method
    description: Crystal mounting method
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Mount_Type
    rank: 1000
    alias: mounting_method
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  flash_cooling_method:
    name: flash_cooling_method
    description: Flash cooling protocol
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: flash_cooling_method
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  crystal_notes:
    name: crystal_notes
    description: Additional notes about crystal quality and handling
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: crystal_notes
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: string
  loop_size:
    name: loop_size
    description: Loop size, typically specified in micrometers. Data providers may
      specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Loop_Size
    rank: 1000
    alias: loop_size
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  mounting_temperature:
    name: mounting_temperature
    description: Temperature during mounting, typically specified in Kelvin. Data
      providers may specify alternative units by including the unit in the QuantityValue.
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - nsls2:Temperature
    rank: 1000
    alias: mounting_temperature
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  crystallization_ph:
    name: crystallization_ph
    description: pH of the crystallization condition
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal_grow.pH
    rank: 1000
    alias: crystallization_ph
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: float
  matthews_coefficient:
    name: matthews_coefficient
    description: Matthews coefficient V_M of the crystal, in cubic angstroms per dalton
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal.density_Matthews
    rank: 1000
    alias: matthews_coefficient
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: QuantityValue
    inlined: true
  solvent_content_percent:
    name: solvent_content_percent
    description: Solvent content of the crystal, as a percentage of its volume
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_exptl_crystal.density_percent_sol
    rank: 1000
    alias: solvent_content_percent
    owner: XRayPreparation
    domain_of:
    - XRayPreparation
    range: float
  description:
    name: description
    from_schema: http://w3id.org/lambda/
    alias: description
    owner: XRayPreparation
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>