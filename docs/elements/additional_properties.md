

# Slot: additional_properties 


_Text values the source reports that have no named slot on this class, each a TextValue whose attribute names the source item it came from. The same rule as additional_metrics applies._





URI: [lambda:additional_properties](http://w3id.org/lambda/additional_properties)
Alias: additional_properties

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CryoEMInstrument](CryoEMInstrument.md) | Cryo-EM microscope specifications |  no  |
| [Instrument](Instrument.md) | An instrument used to collect data |  no  |
| [Protein](Protein.md) | A protein as a biological entity: its sequence, source organism, gene, and th... |  no  |
| [TiltSeries](TiltSeries.md) | One tilt series: the stack of images of one specimen area recorded over a ran... |  no  |
| [SampleComponent](SampleComponent.md) | One constituent of one sample: a protein, a nucleic acid, a small molecule, a... |  no  |
| [BeamlineInstrument](BeamlineInstrument.md) | Multi-technique synchrotron beamline that supports multiple experimental meth... |  no  |
| [WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |  no  |
| [Tomogram](Tomogram.md) | A 3D volume reconstructed from an aligned tilt series |  no  |
| [SmallMolecule](SmallMolecule.md) | A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, m... |  no  |
| [ExperimentRun](ExperimentRun.md) | An experimental data collection session |  no  |
| [NMRInstrument](NMRInstrument.md) | An NMR spectrometer |  no  |
| [SpatialAnnotation](SpatialAnnotation.md) | A statement that objects of one kind were located in a tomogram: what they ar... |  no  |
| [SAXSInstrument](SAXSInstrument.md) | SAXS/WAXS instrument specifications |  no  |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | One alignment of a tilt series: the transforms that register its images to a ... |  no  |
| [Sample](Sample.md) | A physical biological sample used in structural biology experiments |  no  |
| [SamplePreparation](SamplePreparation.md) | A process that prepares a sample for imaging |  no  |
| [XRayInstrument](XRayInstrument.md) | X-ray diffractometer or synchrotron beamline specifications |  no  |
| [SANSInstrument](SANSInstrument.md) | Small-angle neutron scattering (SANS) instrument specifications |  no  |
| [ProteinConstruct](ProteinConstruct.md) | Detailed information about a protein construct including cloning and sequence... |  no  |
| [NucleicAcid](NucleicAcid.md) | A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its... |  no  |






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
- TiltSeries
- TiltSeriesAlignment
- Tomogram
- SpatialAnnotation
range: TextValue
multivalued: true
inlined: true
inlined_as_list: true

```
</details>