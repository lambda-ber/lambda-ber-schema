

# Slot: additional_metrics 


_Numeric values the source reports that have no named slot on this class, each a QuantityValue whose attribute names the source item it came from (attribute id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here only after checking that no named slot fits; a value that recurs across sources should get a named slot instead._





URI: [lambda:additional_metrics](http://w3id.org/lambda/additional_metrics)
Alias: additional_metrics

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [SANSInstrument](SANSInstrument.md) | Small-angle neutron scattering (SANS) instrument specifications |  no  |
| [WorkflowRun](WorkflowRun.md) | A computational processing workflow execution |  no  |
| [ResolutionShell](ResolutionShell.md) | Data statistics within one resolution shell |  no  |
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

* Range: [QuantityValue](QuantityValue.md)

* Multivalued: True




## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:additional_metrics |
| native | lambda:additional_metrics |




## LinkML Source

<details>
```yaml
name: additional_metrics
description: Numeric values the source reports that have no named slot on this class,
  each a QuantityValue whose attribute names the source item it came from (attribute
  id mmCIF:_refine.B_iso_max, label refine.B_iso_max). A loader puts a value here
  only after checking that no named slot fits; a value that recurs across sources
  should get a named slot instead.
from_schema: http://w3id.org/lambda/
rank: 1000
alias: additional_metrics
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
- ResolutionShell
range: QuantityValue
multivalued: true
inlined: true
inlined_as_list: true

```
</details>