

# Slot: additional_properties 


_Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies._





URI: [lambda:additional_properties](http://w3id.org/lambda/additional_properties)
Alias: additional_properties

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SANSInstrument](SANSInstrument.md) | Small-angle neutron scattering (SANS) instrument specifications |  no  |
| [WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |  no  |
| [XRayInstrument](XRayInstrument.md) | X-ray diffractometer or synchrotron beamline specifications |  no  |
| [NMRInstrument](NMRInstrument.md) | An NMR spectrometer |  no  |
| [SamplePreparation](SamplePreparation.md) | A process that prepares a sample for imaging |  no  |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |
| [Protein](Protein.md) | A protein as a biological entity: its sequence, source organism, gene, and th... |  no  |
| [BeamlineInstrument](BeamlineInstrument.md) | Multi-technique synchrotron beamline that supports multiple experimental meth... |  no  |
| [SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |  no  |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |
| [NucleicAcid](NucleicAcid.md) | A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its... |  no  |
| [ProteinConstruct](ProteinConstruct.md) | Detailed information about a protein construct including cloning and sequence... |  no  |
| [Instrument](Instrument.md) | An instrument used to collect data |  no  |
| [SAXSInstrument](SAXSInstrument.md) | SAXS/WAXS instrument specifications |  no  |






## Properties

* Range: [TextValue](TextValue.md)

* Multivalued: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:additional_properties |
| native | lambda:additional_properties |




## LinkML Source

<details>
```yaml
name: additional_properties
description: Text values the source reports that have no named slot on this class,
  each a TextValue whose attribute names the source item it came from. The same rule
  as additional_metrics applies.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: additional_properties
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
range: TextValue
multivalued: true
inlined: true
inlined_as_list: true

```
</details>