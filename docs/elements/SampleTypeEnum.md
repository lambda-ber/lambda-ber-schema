# Enum: SampleTypeEnum 




_Coarse kind of a sample, a one-word summary for search. What the sample actually contains - which proteins, strands, ligands and particles, in what roles, and which acts on which - is recorded in SampleComponent and SampleComponentInteraction._



URI: [lambda:SampleTypeEnum](http://w3id.org/lambda/SampleTypeEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| protein | None | Protein sample |
| nucleic_acid | None | Nucleic acid sample (DNA or RNA) |
| complex | None | A complex of two or more macromolecules, or of a macromolecule with its ligan... |
| membrane_protein | None | Membrane protein sample |
| virus | None | Viral particle |
| organelle | None | Cellular organelle |
| cell | None | Whole cell, as for cryo-electron tomography of a lamella |
| tissue | None | Tissue or tissue section |




## Slots

| Name | Description |
| ---  | --- |
| [sample_type](sample_type.md) | Coarse kind of sample, a one-word summary |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: SampleTypeEnum
description: Coarse kind of a sample, a one-word summary for search. What the sample
  actually contains - which proteins, strands, ligands and particles, in what roles,
  and which acts on which - is recorded in SampleComponent and SampleComponentInteraction.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  protein:
    text: protein
    description: Protein sample
  nucleic_acid:
    text: nucleic_acid
    description: Nucleic acid sample (DNA or RNA)
  complex:
    text: complex
    description: A complex of two or more macromolecules, or of a macromolecule with
      its ligands; the components say which
  membrane_protein:
    text: membrane_protein
    description: Membrane protein sample
  virus:
    text: virus
    description: Viral particle
  organelle:
    text: organelle
    description: Cellular organelle
  cell:
    text: cell
    description: Whole cell, as for cryo-electron tomography of a lamella
  tissue:
    text: tissue
    description: Tissue or tissue section

```
</details>