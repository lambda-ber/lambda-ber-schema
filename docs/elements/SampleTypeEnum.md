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
| organism | None | Whole small multicellular organism, or sections through one |
| organoid | None | Organoid, or sections through one |
| in_vitro | None | Reconstituted system or mixture made outside a cell, such as purified protein... |
| in_silico | None | Simulated specimen that never existed physically |
| other | None | Any other kind of sample; say what it is in the description |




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
    close_mappings:
    - cdp:sample_type_enum.virus
  organelle:
    text: organelle
    description: Cellular organelle
    close_mappings:
    - cdp:sample_type_enum.organelle
  cell:
    text: cell
    description: Whole cell, as for cryo-electron tomography of a lamella
    exact_mappings:
    - cdp:sample_type_enum.cell
    narrow_mappings:
    - cdp:sample_type_enum.cell_line
    - cdp:sample_type_enum.primary_cell_culture
  tissue:
    text: tissue
    description: Tissue or tissue section
    exact_mappings:
    - cdp:sample_type_enum.tissue
  organism:
    text: organism
    description: Whole small multicellular organism, or sections through one
    exact_mappings:
    - cdp:sample_type_enum.organism
  organoid:
    text: organoid
    description: Organoid, or sections through one
    exact_mappings:
    - cdp:sample_type_enum.organoid
  in_vitro:
    text: in_vitro
    description: Reconstituted system or mixture made outside a cell, such as purified
      proteins added to a lysate
    exact_mappings:
    - cdp:sample_type_enum.in_vitro
  in_silico:
    text: in_silico
    description: Simulated specimen that never existed physically
    exact_mappings:
    - cdp:sample_type_enum.in_silico
  other:
    text: other
    description: Any other kind of sample; say what it is in the description
    exact_mappings:
    - cdp:sample_type_enum.other

```
</details>