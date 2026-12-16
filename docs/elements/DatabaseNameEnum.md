# Enum: DatabaseNameEnum 




_External database names_



URI: [lambda:DatabaseNameEnum](http://w3id.org/lambda/DatabaseNameEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| uniprot | None | UniProt |
| pdb | None | Protein Data Bank |
| pfam | None | Pfam |
| cath | None | CATH |
| scop | None | SCOP |
| interpro | None | InterPro |
| chembl | None | ChEMBL |
| chebi | None | ChEBI |
| pubchem | None | PubChem |
| drugbank | None | DrugBank |
| omim | None | OMIM |
| clinvar | None | ClinVar |
| cosmic | None | COSMIC |
| gnomad | None | gnomAD |
| intact | None | IntAct |
| string | None | STRING |
| biogrid | None | BioGRID |
| reactome | None | Reactome |
| kegg | None | KEGG |
| go | None | Gene Ontology |
| rnacentral | None | RNAcentral |
| rfam | None | Rfam |
| refseq | None | NCBI RefSeq |
| insdc | None | INSDC (GenBank, ENA, DDBJ) |
| mirbase | None | miRBase |
| gtrnadb | None | GtRNAdb |
| ndb | None | Nucleic Acid Database |
| modomics | None | MODOMICS, modified RNA nucleosides |
| emdb | None | Electron Microscopy Data Bank |
| empiar | None | Electron Microscopy Public Image Archive |
| cryoet_portal | None | Biohub CryoET Data Portal: datasets (DS-10000), depositions (CZCDP-10310) and... |
| bmrb | None | Biological Magnetic Resonance Data Bank |
| sasbdb | None | Small Angle Scattering Biological Data Bank |
| pdb_ihm | None | PDB-IHM, the archive of integrative structures |
| nakb | None | Nucleic Acid Knowledgebase |
| sbgrid | None | SBGrid Data Bank |
| proteindiffraction | None | Integrated Resource for Reproducibility in Macromolecular Crystallography (pr... |
| olderado | None | OLDERADO, representative models of NMR ensembles |
| ecod | None | ECOD, Evolutionary Classification of Protein Domains |
| scop2 | None | SCOP2 |
| mpstruc | None | Membrane Proteins of Known 3D Structure |
| opm | None | Orientations of Proteins in Membranes |
| pdbtm | None | Protein Data Bank of Transmembrane Proteins |
| memprotmd | None | MemProtMD |
| glytoucan | None | GlyTouCan glycan structure repository |
| glygen | None | GlyGen |
| bindingdb | None | BindingDB |
| binding_moad | None | Binding MOAD |
| pdbbind | None | PDBbind-CN |
| atc | None | WHO Anatomical Therapeutic Chemical classification |
| other | None | A database with no value of its own here; DatabaseCrossReference |




## Slots

| Name | Description |
| ---  | --- |
| [database_name](database_name.md) | Name of the external database |





## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: DatabaseNameEnum
description: External database names
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  uniprot:
    text: uniprot
    description: UniProt
  pdb:
    text: pdb
    description: Protein Data Bank
  pfam:
    text: pfam
    description: Pfam
  cath:
    text: cath
    description: CATH
  scop:
    text: scop
    description: SCOP
  interpro:
    text: interpro
    description: InterPro
  chembl:
    text: chembl
    description: ChEMBL
  chebi:
    text: chebi
    description: ChEBI
  pubchem:
    text: pubchem
    description: PubChem
  drugbank:
    text: drugbank
    description: DrugBank
  omim:
    text: omim
    description: OMIM
  clinvar:
    text: clinvar
    description: ClinVar
  cosmic:
    text: cosmic
    description: COSMIC
  gnomad:
    text: gnomad
    description: gnomAD
  intact:
    text: intact
    description: IntAct
  string:
    text: string
    description: STRING
  biogrid:
    text: biogrid
    description: BioGRID
  reactome:
    text: reactome
    description: Reactome
  kegg:
    text: kegg
    description: KEGG
  go:
    text: go
    description: Gene Ontology
  rnacentral:
    text: rnacentral
    description: RNAcentral
  rfam:
    text: rfam
    description: Rfam
  refseq:
    text: refseq
    description: NCBI RefSeq
  insdc:
    text: insdc
    description: INSDC (GenBank, ENA, DDBJ)
  mirbase:
    text: mirbase
    description: miRBase
  gtrnadb:
    text: gtrnadb
    description: GtRNAdb
  ndb:
    text: ndb
    description: Nucleic Acid Database
  modomics:
    text: modomics
    description: MODOMICS, modified RNA nucleosides
  emdb:
    text: emdb
    description: Electron Microscopy Data Bank
  empiar:
    text: empiar
    description: Electron Microscopy Public Image Archive
  cryoet_portal:
    text: cryoet_portal
    description: 'Biohub CryoET Data Portal: datasets (DS-10000), depositions (CZCDP-10310)
      and runs (RN-241)'
  bmrb:
    text: bmrb
    description: Biological Magnetic Resonance Data Bank
  sasbdb:
    text: sasbdb
    description: Small Angle Scattering Biological Data Bank
  pdb_ihm:
    text: pdb_ihm
    description: PDB-IHM, the archive of integrative structures
  nakb:
    text: nakb
    description: Nucleic Acid Knowledgebase
  sbgrid:
    text: sbgrid
    description: SBGrid Data Bank
  proteindiffraction:
    text: proteindiffraction
    description: Integrated Resource for Reproducibility in Macromolecular Crystallography
      (proteindiffraction.org)
  olderado:
    text: olderado
    description: OLDERADO, representative models of NMR ensembles
  ecod:
    text: ecod
    description: ECOD, Evolutionary Classification of Protein Domains
  scop2:
    text: scop2
    description: SCOP2
  mpstruc:
    text: mpstruc
    description: Membrane Proteins of Known 3D Structure
  opm:
    text: opm
    description: Orientations of Proteins in Membranes
  pdbtm:
    text: pdbtm
    description: Protein Data Bank of Transmembrane Proteins
  memprotmd:
    text: memprotmd
    description: MemProtMD
  glytoucan:
    text: glytoucan
    description: GlyTouCan glycan structure repository
  glygen:
    text: glygen
    description: GlyGen
  bindingdb:
    text: bindingdb
    description: BindingDB
  binding_moad:
    text: binding_moad
    description: Binding MOAD
  pdbbind:
    text: pdbbind
    description: PDBbind-CN
  atc:
    text: atc
    description: WHO Anatomical Therapeutic Chemical classification
  other:
    text: other
    description: A database with no value of its own here; DatabaseCrossReference.description
      names it

```
</details>