-- # Abstract Class: NamedThing Description: A named thing
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
-- # Abstract Class: AttributeGroup Description: A grouping of related data attributes that form a logical unit
--     * Slot: id
--     * Slot: description
-- # Class: Dataset Description: Root container holding flat entity collections and association tables. Follows relational database design patterns for structural biology data.
--     * Slot: deposition_date Description: Date the dataset was first deposited with the archive it was loaded from (YYYY-MM-DD)
--     * Slot: release_date Description: Date the archive first made the dataset public (YYYY-MM-DD)
--     * Slot: last_revision_date Description: Date of the archive's most recent revision of the dataset (YYYY-MM-DD)
--     * Slot: revision Description: The archive's version label for the dataset as loaded, so a reload can tell whether the source changed: '1.4' for a PDB entry at major revision 1, minor revision 4
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
-- # Class: Study Description: A logical grouping of related experiments investigating a research question. In the relational model, Study is lightweight - all relationships are via association tables.
--     * Slot: proposal_id Description: Facility proposal or project identifier associated with this study (e.g., a DOE or facility allocation ID)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: Publication Description: A journal article, book chapter or preprint describing a study. Identified by DOI (doi:10.1038/s41422-022-00680-4) where one exists, else by PubMed id (pmid:35726088), else by an id local to the source. The inherited title is the article title.
--     * Slot: doi Description: DOI as a CURIE (doi:10.1038/s41422-022-00680-4)
--     * Slot: pubmed_id Description: PubMed id as a CURIE (pmid:35726088)
--     * Slot: journal Description: Full journal name
--     * Slot: journal_abbreviation Description: Journal abbreviation as the source gives it ('Cell Res.')
--     * Slot: journal_issn Description: Journal ISSN
--     * Slot: journal_country Description: Country of the journal's publisher, as the source records it
--     * Slot: volume
--     * Slot: issue
--     * Slot: page_first
--     * Slot: page_last
--     * Slot: year
--     * Slot: language
--     * Slot: book_title Description: For a chapter, the title of the book
--     * Slot: book_publisher
--     * Slot: book_publisher_city
--     * Slot: book_isbn
--     * Slot: unpublished Description: True when the source records the publication as not yet published ('To be published')
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: StudyPublicationAssociation Description: Links a study to a publication that describes it
--     * Slot: id
--     * Slot: study_id
--     * Slot: publication_id
--     * Slot: is_primary Description: Whether this is the study's primary citation
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: Person Description: A person involved in producing, processing or publishing data - a principal investigator, beamline operator, data analyst or curator. In the relational model, Person is lightweight: which study, experiment or workflow a person is attached to, and in what capacity, is carried by the person association tables in Dataset, so one person record serves every role they hold across a dataset.
--     * Slot: orcid Description: ORCID identifier for the person
--     * Slot: full_name Description: Full formal name of the person, as they write it in publications
--     * Slot: given_name Description: Given (personal) name, where the name has been parsed into parts
--     * Slot: family_name Description: Family name, where the name has been parsed into parts
--     * Slot: email Description: Contact email address
--     * Slot: affiliation Description: Institution the person is affiliated with
--     * Slot: affiliation_ror Description: Research Organization Registry (ROR) identifier for the affiliated institution
--     * Slot: person_local_id Description: Facility-local user or badge identifier, where one exists
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: Organization Description: An institution, facility, laboratory or funding body - a national laboratory, a university, a light source, an agency that funded the work.This is the structured home for organizational identity that the schema otherwise carries as unvalidated free text in three places: the annotations on FacilityEnum permissible values (`parent_organization`, `parent_ror`, `location`, `country`, `doe_office`, `website`, `wikidata_id`), Instrument's `facility_name` / `facility_ror` pair, and Person's `affiliation` / `affiliation_ror` pair. FacilityEnum remains the controlled vocabulary that says *which* facility something is; Organization is the record that says what that facility is, where, and who runs it - and lets a parent institution be stated once rather than restated by every entity that refers to it.
--     * Slot: ror Description: Research Organization Registry (ROR) identifier for the organization
--     * Slot: acronym Description: Short name or acronym, e.g. 'LBNL', 'SSRL', 'PNNL'
--     * Slot: organization_type Description: What kind of organization this is
--     * Slot: facility_code Description: The FacilityEnum term this organization corresponds to, where it is one of the facilities the schema already names. Ties the record to the search vocabulary.
--     * Slot: facility_type Description: For a research facility, the kind of facility it is
--     * Slot: parent_organization_id Description: The organization this one belongs to - a light source's national laboratory, a department's university. Self-referential, as Sample.parent_sample_id is.
--     * Slot: location Description: Free-text location, e.g. 'Berkeley, California, USA'
--     * Slot: country Description: Country the organization is located in
--     * Slot: website Description: Organization or facility website
--     * Slot: wikidata_id Description: Wikidata entity identifier, where one exists
--     * Slot: is_doe_facility Description: Whether this is a US Department of Energy facility
--     * Slot: doe_office Description: Sponsoring DOE office, e.g. 'Office of Science'
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: Sample Description: A physical biological sample used in structural biology experiments. Records what is true of this preparation - buffer, concentration, storage, purity, the construct and tags used. The identity of the protein(s) it contains belongs on Protein, linked through SampleProteinAssociation, so a protein studied in ten preparations is described once. The nucleic acid(s) it contains belong on NucleicAcid in the same way, linked through SampleNucleicAcidAssociation; a protein-DNA complex is one sample with one row in each. Everything else it contains - ligands, ions, lipids, detergents, virus particles, organelles - and the full inventory of what is in it, one row per constituent with its role, lives in SampleComponent; what acts on what within the sample lives in SampleComponentInteraction.
--     * Slot: sample_code Description: Human-friendly laboratory identifier or facility code for the sample (e.g., 'ALS-12.3.1-SAMPLE-001', 'LAB-PROT-2024-01'). Used for local reference and tracking within laboratory workflows.
--     * Slot: sample_type Description: Coarse kind of sample, a one-word summary. The detail is in SampleComponent.
--     * Slot: preparation_method Description: Method used to prepare the sample
--     * Slot: organism Description: Source organism for the sample (e.g., NCBITaxon:3702 for Arabidopsis thaliana)
--     * Slot: anatomy Description: Anatomical part or tissue (e.g., UBERON:0008945 for leaf)
--     * Slot: cell_type Description: Cell type if applicable (e.g., CL:0000057 for fibroblast)
--     * Slot: strain_or_cell_line Description: Strain or cell line the sample itself was taken from, for a cellular or tissue sample (e.g., CVCL:0030 for HeLa, or a strain-level NCBITaxon term). Use a Cellosaurus CURIE for a cell line where one exists.
--     * Slot: cellular_component Description: The part of the cell this sample consists of or was prepared to target, as a GO cellular component term. Examples: GO:0005739 (mitochondrion) for a preparation of purified mitochondria, or GO:0005634 (nucleus) for cells milled so the lamellae pass through the nucleus.
--     * Slot: development_stage Description: Developmental stage of the organism the sample was taken from (e.g., an HsapDv or UBERON stage term).
--     * Slot: condition Description: State of health of the organism or cells the sample was taken from: a disease, as a MONDO term where one exists (MONDO:0004975 for Alzheimer disease), or PATO:0000461 where the source says it was normal.
--     * Slot: parent_sample_id Description: Reference to parent sample for derivation tracking
--     * Slot: quality_metrics Description: Quality control metrics for the sample
--     * Slot: protein_name Description: Name of the protein as the facility or depositor recorded it. A display and search field; the canonical name, sequence and identifiers live on the linked Protein.
--     * Slot: construct Description: Construct description (e.g., domain boundaries, truncations)
--     * Slot: tag Description: Affinity tag (e.g., His6, GST, MBP)
--     * Slot: mutations Description: Mutations present in the sample
--     * Slot: expression_system Description: Expression system used
--     * Slot: ligand Description: Ligand or small molecule bound to sample, as the facility recorded it. A display and search field; the structured form is a SampleComponent of type small_molecule pointing at a SmallMolecule record, with a SampleComponentInteraction saying what it binds.
--     * Slot: oligomeric_state Description: Oligomeric state of the sample (e.g., monomer, dimer, tetramer, hexamer)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: molecular_composition_id Description: Free-text description of molecular composition including sequences, modifications, ligands. The structured form is the SampleComponent rows for the sample.
--     * Slot: molecular_weight_id Description: Molecular weight, typically specified in kilodaltons (kDa). Data providers may specify alternative units (e.g., Daltons, g/mol) by including the unit in the QuantityValue.
--     * Slot: concentration_id Description: Sample concentration, typically specified in mg/mL or µM. Data providers may specify alternative units (e.g., molar, g/L) by including the unit in the QuantityValue.
--     * Slot: buffer_composition_id Description: Buffer composition including pH, salts, additives
--     * Slot: storage_conditions_id Description: Storage conditions for the sample
--     * Slot: purity_percentage_id Description: Sample purity, typically specified as a percentage (range: 0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: evolutionary_conservation_id Description: Evolutionary conservation data
--     * Slot: conformational_ensemble_id Description: Conformational states and dynamics
-- # Class: Protein Description: A protein as a biological entity: its sequence, source organism, gene, and the functional and structural annotations that hold for it regardless of any one preparation. One Protein record is shared by every Sample that contains it, through SampleProteinAssociation. Facts about a particular preparation - buffer, concentration, tags left on, the residue range actually present, the mass actually measured - stay on Sample and on the association.
--     * Slot: uniprot_id Description: UniProt accession as a Bioregistry CURIE (e.g., uniprot:P69905). An isoform suffix is allowed (uniprot:P69905-2). Normally identical to id.
--     * Slot: protein_name Description: Recommended protein name, as UniProt or the depositor gives it. Not required, so that a record seeded from an accession alone can be enriched from UniProt later.
--     * Slot: gene_name Description: Primary gene symbol (e.g., HBA1)
--     * Slot: organism Description: Source organism as an NCBI Taxonomy CURIE (e.g., NCBITaxon:9606)
--     * Slot: organism_name Description: Scientific name of the source organism. For display, and for sources that give a name but no taxonomy identifier.
--     * Slot: amino_acid_sequence Description: Canonical one-letter amino acid sequence of the protein, without tags or other construct additions. Construct-level sequence belongs on ProteinConstruct.
--     * Slot: sequence_length Description: Length of the canonical sequence in residues
--     * Slot: function_description Description: Free-text summary of molecular function, typically from UniProt
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: molecular_weight_theoretical_id Description: Mass computed from the canonical sequence, typically in kDa. A mass measured for a given preparation belongs on SampleProteinAssociation.observed_molecular_weight.
--     * Slot: evolutionary_conservation_id Description: Evolutionary conservation data
--     * Slot: conformational_ensemble_id Description: Conformational states and dynamics
-- # Class: ProteinConstruct Description: Detailed information about a protein construct including cloning and sequence design
--     * Slot: construct_id Description: Unique identifier for this construct
--     * Slot: protein_id Description: The protein this construct expresses. Set whenever the dataset carries a Protein row for it; a construct that names a protein only by accession uses uniprot_id instead.
--     * Slot: uniprot_id Description: UniProt accession of the target protein as a CURIE (e.g., uniprot:P69905). Carries the identity when no Protein row exists in the dataset; where protein_id is set the two must agree, and protein_id is the join key.
--     * Slot: gene_name Description: Gene name
--     * Slot: ncbi_taxid Description: NCBI Taxonomy ID for source organism
--     * Slot: construct_description Description: Human-readable description of the construct
--     * Slot: gene_synthesis_provider Description: Company or facility that synthesized the gene
--     * Slot: codon_optimization_organism Description: Organism for which codons were optimized
--     * Slot: vector_backbone Description: Base plasmid backbone used
--     * Slot: vector_name Description: Complete vector name
--     * Slot: promoter Description: Promoter used for expression
--     * Slot: tag_nterm Description: N-terminal tag (e.g., His6, MBP, GST)
--     * Slot: tag_cterm Description: C-terminal tag
--     * Slot: cleavage_site Description: Protease cleavage site sequence
--     * Slot: signal_peptide Description: Signal peptide sequence if present
--     * Slot: selectable_marker Description: Antibiotic resistance or other selectable marker
--     * Slot: cloning_method Description: Method used for cloning (e.g., restriction digest, Gibson, InFusion)
--     * Slot: insert_boundaries Description: Start and end positions of insert in vector
--     * Slot: sequence_file_path Description: Path to sequence file
--     * Slot: sequence_verified_by Description: Method or person who verified the sequence
--     * Slot: verification_notes Description: Notes from sequence verification
--     * Slot: amino_acid_sequence Description: One-letter sequence of the expressed construct, tags, linkers and mutations included: the sequence of the molecule in the sample, which may differ from the canonical sequence on Protein
--     * Slot: mutations Description: Point mutations or other engineered changes relative to the canonical sequence, as the source states them ('C145A', 'E166Q, del 1-20')
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: sequence_length_aa_id Description: Length of the protein sequence in amino acids
-- # Class: NucleicAcid Description: A nucleic acid as a molecular entity: one DNA, RNA or hybrid strand, with its sequence, type, source and the annotations that hold for it regardless of any one preparation. The counterpart of Protein for the other biopolymer. One NucleicAcid record is shared by every Sample that contains it, through SampleNucleicAcidAssociation. A duplex of two different strands is two records; a self-complementary duplex is one record with copy_number 2 on the association. Whether the strand is paired in a given sample, how it was made, and which chemical modifications it carries are preparation facts and live on the association.
--     * Slot: nucleic_acid_type Description: Chemical type of the polymer: DNA, RNA, a DNA/RNA hybrid, or an analogue
--     * Slot: nucleic_acid_name Description: Name as the depositor or database gives it (e.g., 'tRNA-Phe', 'Dickerson dodecamer', 'sgRNA targeting EMX1'). Recommended, not required, so that a record seeded from an accession alone can be enriched later.
--     * Slot: rnacentral_id Description: RNAcentral identifier as a Bioregistry CURIE (rnacentral:URS0000759CF4), optionally with the taxon suffix (rnacentral:URS0000759CF4_9606). For non-coding RNAs. Normally identical to id when set.
--     * Slot: sequence_accession Description: Accession of the reference nucleotide sequence as a CURIE: RefSeq (refseq:NM_000518.5) or INSDC, which covers GenBank, ENA and DDBJ (insdc:J00153.1). For transcripts, genes and genomic fragments; a synthetic oligonucleotide has none.
--     * Slot: gene_name Description: Gene the sequence is transcribed from or taken from (e.g., HBB for a beta-globin mRNA, EMX1 for the target site a guide RNA is designed against)
--     * Slot: organism Description: Source organism as an NCBI Taxonomy CURIE (e.g., NCBITaxon:9606). A chemically synthesized oligonucleotide is NCBITaxon:32630 (synthetic construct), as the PDB records it; a synthetic copy of a natural sequence may instead name the organism the sequence comes from, with the synthesis recorded in SampleNucleicAcidAssociation.source_method.
--     * Slot: organism_name Description: Scientific name of the source organism. For display, and for sources that give a name but no taxonomy identifier.
--     * Slot: nucleotide_sequence Description: Sequence in one-letter code, written 5' to 3'. T for DNA, U for RNA; IUPAC ambiguity codes and I for inosine are allowed. A modified nucleotide is written as its parent base and described in the association's modifications or in cross_references.
--     * Slot: sequence_length Description: Length of the sequence in nucleotides
--     * Slot: function_description Description: Free-text summary of the molecule's role, typically from RNAcentral or the literature
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: molecular_weight_theoretical_id Description: Mass computed from the sequence, typically in kDa. A mass measured for a given preparation belongs on SampleNucleicAcidAssociation.observed_molecular_weight.
-- # Class: SmallMolecule Description: A small molecule as a chemical entity: a ligand, drug, substrate, cofactor, metal ion, lipid, detergent, sugar or crystallization additive, with its structure and identifiers. The counterpart of Protein and NucleicAcid for everything in a sample that is not a biopolymer. One SmallMolecule record is shared by every Sample that contains it, through SampleComponent. Facts about a particular preparation - how much was added, what it was added for, what it is bound to - stay on SampleComponent and SampleComponentInteraction.
--     * Slot: small_molecule_name Description: Name as ChEBI, the depositor or the supplier gives it (e.g., 'ATP', 'heme b', 'n-dodecyl beta-D-maltoside'). Recommended, not required, so that a record seeded from an identifier alone can be enriched later.
--     * Slot: chebi_id Description: ChEBI identifier as a CURIE (CHEBI:30616). Normally identical to id.
--     * Slot: pdb_ligand_id Description: wwPDB Chemical Component Dictionary code as a CURIE (pdb.ligand:ATP, pdb.ligand:HEM, pdb.ligand:ZN). Every ligand in a deposited structure has one, so it is the join key between a sample's components and the ligands of the structure it produced.
--     * Slot: chemical_class Description: Broad chemical kind: ion, lipid, detergent, carbohydrate, nucleotide, ...
--     * Slot: molecular_formula Description: Molecular formula (e.g., C10H16N5O13P3 for ATP)
--     * Slot: smiles Description: SMILES string for the structure
--     * Slot: inchi Description: IUPAC InChI string for the structure
--     * Slot: inchikey Description: InChIKey hash of the InChI, the 27-character form used for exact-structure lookup
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: molecular_weight_theoretical_id Description: Mass computed from the formula, typically in daltons
-- # Class: SampleComponent Description: One constituent of one sample: a protein, a nucleic acid, a small molecule, a virus particle, an organelle, a cell, a membrane mimetic. The inventory of what a sample contains, one row per kind of thing in it, so that a sample can hold any mixture and each thing in it can be named, given a role, counted and pointed at. SampleComponentInteraction rows say which components are expected or observed to act on which. Sample.sample_type remains the one-word summary; this table is the detail behind it.
--     * Slot: sample_id Description: The sample this component is part of
--     * Slot: component_type Description: What kind of thing this component is
--     * Slot: protein_id Description: The Protein record, where component_type is protein
--     * Slot: nucleic_acid_id Description: The NucleicAcid record, where component_type is nucleic_acid
--     * Slot: small_molecule_id Description: The SmallMolecule record, where component_type is small_molecule
--     * Slot: ontology_term Description: Ontology term naming a component that has no entity table: the NCBI Taxonomy term for a virus particle (NCBITaxon:11676), the GO cellular component for an organelle (GO:0005840 for ribosome), the Cell Ontology term for a cell, the UBERON term for a tissue.
--     * Slot: role Description: Part this component plays in the sample
--     * Slot: copy_number Description: Copies of this component per assembly in the sample (4 for the subunits of a homotetramer, 2 for two zinc ions per monomer). Omit when unknown rather than assuming 1.
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: concentration_id Description: Concentration of this component in the sample as prepared (1 mM ATP, 0.02 % DDM, 5 mM MgCl2). Sample.concentration is the concentration of the sample as a whole, usually of its target.
-- # Class: SamplePreparation Description: A process that prepares a sample for imaging
--     * Slot: preparation_type Description: Type of sample preparation
--     * Slot: sample_id Description: Reference to the sample being prepared
--     * Slot: preparation_date Description: Date of sample preparation
--     * Slot: operator_id Description: Identifier or name of the person who performed the sample preparation (e.g., 'jsmith', 'John Smith', or personnel ID)
--     * Slot: protocol_description Description: Detailed protocol description
--     * Slot: expression_system Description: Expression system used for recombinant protein production
--     * Slot: host_strain_or_cell_line Description: Specific strain or cell line used (e.g., BL21(DE3), Sf9, HEK293F)
--     * Slot: medium Description: Growth medium used
--     * Slot: antibiotic_selection Description: Antibiotic or selection agent used
--     * Slot: induction_agent Description: Agent used to induce expression (e.g., IPTG, tetracycline)
--     * Slot: inducer_concentration Description: Concentration of induction agent
--     * Slot: harvest_timepoint Description: Time point when cells were harvested
--     * Slot: lysis_method Description: Method used for cell lysis
--     * Slot: protease_inhibitors Description: Protease inhibitors added
--     * Slot: affinity_type Description: Type of affinity chromatography
--     * Slot: affinity_column Description: Affinity column specifications
--     * Slot: lysis_buffer Description: Buffer composition for lysis
--     * Slot: wash_buffer Description: Buffer composition for washing
--     * Slot: elution_buffer Description: Buffer composition for elution
--     * Slot: tag_removal Description: Whether and how affinity tag was removed
--     * Slot: protease Description: Protease used for tag cleavage
--     * Slot: protease_ratio Description: Ratio of protease to protein
--     * Slot: second_affinity_reverse Description: Second affinity or reverse affinity step
--     * Slot: iex_column Description: Ion-exchange column used
--     * Slot: hic_column Description: Hydrophobic interaction column used
--     * Slot: sec_column Description: Size-exclusion column used
--     * Slot: sec_buffer Description: Buffer for size-exclusion chromatography
--     * Slot: concentration_method Description: Method used to concentrate protein
--     * Slot: final_buffer Description: Final buffer composition after purification
--     * Slot: aggregation_assessment Description: Assessment of protein aggregation state
--     * Slot: aliquoting Description: How the protein was aliquoted for storage
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: culture_volume_l_id Description: Culture volume, typically specified in liters (L). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: growth_temperature_c_id Description: Growth temperature, typically specified in degrees Celsius. Data providers may specify alternative units (e.g., Kelvin) by including the unit in the QuantityValue.
--     * Slot: induction_temperature_c_id Description: Temperature during induction, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: induction_time_h_id Description: Duration of induction, typically specified in hours. Data providers may specify alternative units (e.g., minutes, seconds) by including the unit in the QuantityValue.
--     * Slot: od600_at_induction_id Description: Optical density at 600nm when induction was started. Data providers may include unit information in the QuantityValue if needed.
--     * Slot: cleavage_time_h_id Description: Duration of protease cleavage in hours
--     * Slot: cleavage_temperature_c_id Description: Temperature during cleavage in Celsius
--     * Slot: final_concentration_mg_per_ml_id Description: Final protein concentration in mg/mL
--     * Slot: yield_mg_id Description: Total yield in milligrams
--     * Slot: purity_by_sds_page_percent_id Description: Purity percentage by SDS-PAGE
--     * Slot: cryoem_preparation_id Description: Grid, vitrification, staining and embedding detail, where preparation_type is cryo_em or negative_stain
--     * Slot: xray_preparation_id Description: Crystallization, crystal and mounting detail, where preparation_type is xray_crystallography
--     * Slot: saxs_preparation_id Description: Solution scattering sample detail, where preparation_type is saxs or sans
-- # Class: Instrument Description: An instrument used to collect data
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: CryoEMInstrument Description: Cryo-EM microscope specifications
--     * Slot: cs_corrector Description: Spherical aberration corrector present
--     * Slot: phase_plate Description: Phase plate available
--     * Slot: detector_technology Description: Generic detector technology type
--     * Slot: detector_manufacturer Description: Detector manufacturer (e.g., Gatan, ThermoFisher, DirectElectron)
--     * Slot: detector_model Description: Detector model (e.g., K3, Falcon 4i, DE-64)
--     * Slot: detector_mode Description: Supported or default detector operating mode
--     * Slot: detector_position Description: Physical position of detector in microscope (e.g., post-GIF, pre-column)
--     * Slot: detector_dimensions Description: Detector dimensions in pixels (e.g., 4096x4096, 5760x4092)
--     * Slot: phase_plate_type Description: Type of phase plate if present
--     * Slot: energy_filter_present Description: Whether energy filter is present
--     * Slot: energy_filter_make Description: Energy filter manufacturer
--     * Slot: energy_filter_model Description: Energy filter model
--     * Slot: microscope_software Description: Microscope control software (e.g., SerialEM, EPU, Leginon)
--     * Slot: microscope_software_version Description: Software version
--     * Slot: imaging_mode Description: Imaging mode for electron microscopy
--     * Slot: electron_source Description: Electron source (FIELD EMISSION GUN, LAB6, TUNGSTEN HAIRPIN)
--     * Slot: illumination_mode Description: Illumination mode (FLOOD BEAM, SPOT SCAN)
--     * Slot: specimen_holder_model Description: Specimen holder model, or the autoloader for a microscope that has one
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: accelerating_voltage_id Description: Accelerating voltage in kV
--     * Slot: pixel_size_physical_um_id Description: Physical pixel size of the detector in micrometers
--     * Slot: autoloader_capacity_id Description: Number of grids the autoloader can hold
--     * Slot: cs_id Description: Spherical aberration (Cs) in millimeters
--     * Slot: c2_aperture_id Description: C2 aperture size in micrometers
--     * Slot: objective_aperture_id Description: Objective aperture size in micrometers
--     * Slot: energy_filter_slit_width_id Description: Energy filter slit width in eV
--     * Slot: pixel_size_physical_id Description: Physical pixel size in micrometers
--     * Slot: spotsize_id Description: Electron beam spot size setting
--     * Slot: gunlens_id Description: Gun lens setting
--     * Slot: tem_beam_diameter_id Description: TEM beam diameter in micrometers
-- # Class: XRayInstrument Description: X-ray diffractometer or synchrotron beamline specifications
--     * Slot: source_type Description: Type of X-ray source
--     * Slot: detector_technology Description: Generic detector technology type
--     * Slot: detector_manufacturer Description: Detector manufacturer (e.g., Dectris, Bruker, Rigaku, Rayonix)
--     * Slot: detector_model Description: Detector model (e.g., EIGER2 X 16M, PILATUS3 X 6M, PHOTON III)
--     * Slot: monochromator_type Description: Type of monochromator
--     * Slot: goniometer_type Description: Type of goniometer
--     * Slot: crystal_cooling_capability Description: Crystal cooling system available
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: energy_min_id Description: Minimum X-ray energy in keV
--     * Slot: energy_max_id Description: Maximum X-ray energy in keV
--     * Slot: beam_size_min_id Description: Minimum beam size in micrometers
--     * Slot: beam_size_max_id Description: Maximum beam size in micrometers
--     * Slot: flux_density_id Description: Photon flux density in photons/s/mm²
-- # Class: SANSDetector Description: Description of a detector used in a SANS instrument
--     * Slot: id
--     * Slot: detector_name Description: User-assigned detector name
--     * Slot: detector_type Description: Type of detector
--     * Slot: detector_description Description: Free-text description of the detector
--     * Slot: beam_trap_type Description: Type of beam trap (if any)
--     * Slot: description
--     * Slot: SANSInstrument_id Description: Autocreated FK slot
--     * Slot: pixel_size_x_id Description: Pixel size in x-direction
--     * Slot: pixel_size_y_id Description: Pixel size in y-direction
--     * Slot: sample_detector_distance_id Description: Distance from sample to detector
--     * Slot: rotation_angle_id Description: Rotation angle of the detector
--     * Slot: beam_trap_position_x_id Description: X coordinate of beam trap
--     * Slot: beam_trap_position_y_id Description: Y coordinate of beam trap
-- # Class: SANSSource Description: Beam source parameters for a SANS instrument
--     * Slot: id
--     * Slot: source_type Description: Type of source
--     * Slot: source_description Description: Free-text description of the source
--     * Slot: wavelength_selection_method Description: Method used to select wavelength
--     * Slot: description
--     * Slot: wavelength_id Description: Neutron wavelength
--     * Slot: wavelength_spread_id Description: Wavelength spread
--     * Slot: energy_id Description: Beam energy
--     * Slot: flux_id Description: Beam flux
-- # Class: SANSConfiguration Description: Experimental configuration for a SANS instrument
--     * Slot: id
--     * Slot: number_of_guides Description: Number of neutron guides
--     * Slot: attenuator Description: Attenuator setting
--     * Slot: description
--     * Slot: q_min_id Description: Minimum q value
--     * Slot: q_max_id Description: Maximum q value
--     * Slot: source_aperature_diameter_id Description: Source aperture diameter
--     * Slot: sample_aperature_diameter_id Description: Sample aperture diameter
--     * Slot: siwindow_to_main_distance_id Description: Silicon window to main instrument distance
--     * Slot: sample_ap_to_si_distance_id Description: Sample aperture to silicon window distance
--     * Slot: sample_ap_to_main_distance_id Description: Sample aperture to main instrument distance
--     * Slot: sample_ap_to_sample_distance_id Description: Sample aperture to sample distance
--     * Slot: source_ap_to_siwindow_distance_id Description: Source aperture to silicon window distance
--     * Slot: source_ap_to_sample_ap_distance_id Description: Source aperture to sample aperture distance
-- # Class: SANSInstrument Description: Small-angle neutron scattering (SANS) instrument specifications
--     * Slot: technique Description: Primary technique (should always be sans for this class)
--     * Slot: environment Description: Textual description of environmental conditions
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: q_range_min_id Description: Minimum q value in inverse Angstroms
--     * Slot: q_range_max_id Description: Maximum q value in inverse Angstroms
--     * Slot: source_id Description: Source parameters for the instrument
--     * Slot: configuration_id Description: Optical/mechanical configuration details
-- # Class: NMRInstrument Description: An NMR spectrometer
--     * Slot: spectrometer_type Description: Spectrometer type as the source records it
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: field_strength_id Description: Magnetic field strength, as the proton frequency in MHz
-- # Class: SAXSInstrument Description: SAXS/WAXS instrument specifications
--     * Slot: temperature_control_range Description: Temperature control range in Celsius
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: q_range_min_id Description: Minimum q value in inverse Angstroms
--     * Slot: q_range_max_id Description: Maximum q value in inverse Angstroms
--     * Slot: detector_distance_min_id Description: Minimum detector distance in mm
--     * Slot: detector_distance_max_id Description: Maximum detector distance in mm
--     * Slot: sample_changer_capacity_id Description: Number of samples in automatic sample changer
-- # Class: BeamlineInstrument Description: Multi-technique synchrotron beamline that supports multiple experimental methods
--     * Slot: source_type Description: Type of X-ray source
--     * Slot: mail_in_service Description: Whether mail-in sample service is available
--     * Slot: website Description: Beamline website URL
--     * Slot: lims_system Description: Laboratory Information Management System used at this beamline
--     * Slot: daq_system Description: Data acquisition system used for experiment orchestration
--     * Slot: control_system Description: Low-level control system for device communication
--     * Slot: instrument_type Description: Which Instrument class this record is: `Instrument` or the name of one of its subclasses, such as `CryoEMInstrument` or `NMRInstrument`. A loader uses it to pick the class, so an entry in a collection typed Instrument (Dataset.instruments) can carry the subclass's fields.
--     * Slot: instrument_code Description: Human-friendly facility or laboratory identifier for the instrument (e.g., 'TITAN-KRIOS-1', 'ALS-12.3.1-SIBYLS', 'RIGAKU-FR-E'). Used for local reference and equipment tracking.
--     * Slot: instrument_registry_id Description: Controlled-vocabulary identifier linking this instrument to its canonical entry in a registry enum appropriate to the instrument type. For beamlines, use a value from BeamlineEnum; additional instrument-type registries may be referenced here as they are introduced.
--     * Slot: instrument_category Description: Category distinguishing beamlines from laboratory equipment
--     * Slot: facility_name Description: Name of the research facility where the instrument is located
--     * Slot: facility_ror Description: Research Organization Registry (ROR) identifier for the facility
--     * Slot: facility_organization_id Description: The Organization that operates this instrument's facility. An instrument sits at exactly one facility, so this is a direct reference rather than an association table - the same shape as Sample.parent_sample_id.
--     * Slot: beamline_id Description: Beamline identifier at synchrotron/neutron facility
--     * Slot: manufacturer Description: Instrument manufacturer
--     * Slot: model Description: Instrument model
--     * Slot: installation_date Description: Date of instrument installation
--     * Slot: current_status Description: Current operational status
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: energy_min_id Description: Minimum X-ray energy in keV
--     * Slot: energy_max_id Description: Maximum X-ray energy in keV
--     * Slot: q_range_min_id Description: Minimum q value for SAXS in inverse Angstroms
--     * Slot: q_range_max_id Description: Maximum q value for SAXS in inverse Angstroms
--     * Slot: sample_changer_capacity_id Description: Automatic sample changer capacity
-- # Class: ExperimentRun Description: An experimental data collection session
--     * Slot: experiment_code Description: Human-friendly laboratory or facility identifier for the experiment (e.g., 'SIBYLS-2024-02-01-hetBGL', 'CRYOEM-RUN-240815-001'). Used for local tracking and cross-referencing within laboratory systems.
--     * Slot: experiment_date Description: Date of the experiment
--     * Slot: operator_id Description: Identifier or name of the person who performed the experiment data collection (e.g., 'jsmith', 'John Smith', or personnel ID)
--     * Slot: technique Description: Technique used for data collection
--     * Slot: experimental_method Description: Specific experimental method for structure determination (particularly for diffraction techniques)
--     * Slot: raw_data_location Description: Location of raw data files
--     * Slot: processing_status Description: Current processing status
--     * Slot: daq_system Description: Data acquisition system used to collect this experiment
--     * Slot: phase_plate_used Description: Whether a phase plate was in the beam path for this session
--     * Slot: tilting_scheme Description: Stage tilting scheme used during data collection. Use `none` for untilted acquisitions such as single-particle collection; the other values describe tomographic and continuous-rotation (MicroED) collection.
--     * Slot: autoloader_slot Description: Autoloader slot identifier
--     * Slot: acquisition_software Description: Acquisition software used (e.g., SerialEM, EPU, Leginon)
--     * Slot: acquisition_software_version Description: Version of acquisition software
--     * Slot: detector Description: Run-specific detector identifier or detector component used for data collection. Use this when a beamline/instrument can operate with multiple or swappable detectors and the detector identity is specific to this ExperimentRun.
--     * Slot: synchrotron_mode Description: Synchrotron storage ring fill mode
--     * Slot: start_time Description: Data collection start timestamp
--     * Slot: end_time Description: Data collection end timestamp
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: experimental_conditions_id Description: Environmental and experimental conditions
--     * Slot: data_collection_strategy_id Description: Strategy for data collection
--     * Slot: quality_metrics_id Description: Quality metrics for the experiment
--     * Slot: accelerating_voltage_id Description: Accelerating voltage used for this session, typically specified in kV. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: cs_id Description: Nominal spherical aberration (Cs) of the objective lens in effect for this session, typically specified in millimeters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: magnification_id Description: Magnification used during data collection
--     * Slot: nominal_pixel_size_id Description: Nominal pixel size at the specimen for the chosen magnification and binning, as set at the microscope, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: calibrated_pixel_size_id Description: Calibrated pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: camera_binning_id Description: Camera binning factor. This must be a positive float value (e.g., 1, 1.5, 2, 3).
--     * Slot: exposure_time_per_frame_id Description: Exposure time per frame, typically specified in milliseconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: frames_per_movie_id Description: Number of frames per movie
--     * Slot: total_exposure_time_id Description: Total exposure time. Data providers may specify alternative units (e.g., seconds, milliseconds) by including the unit in the QuantityValue.
--     * Slot: total_dose_id Description: Total electron dose, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_rate_id Description: Dose rate, typically specified in e-/pixel/s or e-/Angstrom^2/s. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: spot_size_id Description: Condenser spot size setting used for this session (a dimensionless index on the microscope, e.g. 4)
--     * Slot: c2_aperture_id Description: C2 condenser aperture diameter used for this session, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_diameter_id Description: Illuminated beam diameter at the specimen used for this session, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: energy_filter_slit_width_id Description: Energy filter slit width used for this session, typically specified in eV. Omit when no energy filter was used. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_target_id Description: Target defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_range_min_id Description: Minimum defocus range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_range_max_id Description: Maximum defocus range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_range_increment_id Description: Defocus range increment, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_target_id Description: Target astigmatism, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: coma_id Description: Coma aberration, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: stage_tilt_id Description: Fixed stage tilt angle for a single-orientation acquisition, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_min_id Description: Lowest (most negative) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_max_id Description: Highest (most positive) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_increment_id Description: Tilt angle increment between successive tilt steps. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_axis_angle_id Description: In-plane azimuth of the tilt axis relative to the detector x-axis, typically specified in degrees. Required for tilt series alignment and reconstruction.
--     * Slot: number_of_tilt_images_id Description: Number of images collected in the tilt series
--     * Slot: dose_per_tilt_id Description: Electron dose applied at each tilt step, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dual_tilt_axis_rotation_id Description: Rotation between the two tilt axes in a dual-axis tomography acquisition, typically specified in degrees. Omit for the far more common single-axis case.
--     * Slot: fiducial_size_id Description: Size of fiducial markers used for tomographic alignment. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: rotation_rate_id Description: Continuous rotation rate during data collection (e.g., for MicroED). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: camera_length_id Description: Camera length for electron diffraction (e.g., MicroED). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: frames_per_second_id Description: Frame acquisition rate. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: shots_per_hole_id Description: Number of shots taken per hole
--     * Slot: holes_per_group_id Description: Number of holes per group. Data providers may include unit information in the QuantityValue if needed.
--     * Slot: wavelength_id Description: X-ray wavelength, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: energy_id Description: X-ray beam energy for this run. Data providers may specify eV, keV, or another appropriate energy unit in the QuantityValue.
--     * Slot: oscillation_angle_id Description: Oscillation angle per image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: start_angle_id Description: Starting rotation angle, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: sweep_start_id Description: Starting angle of an X-ray oscillation sweep, typically specified in degrees. For multi-sweep collections, use the value for this run or acquisition segment.
--     * Slot: sweep_end_id Description: Ending angle of an X-ray oscillation sweep, typically specified in degrees.
--     * Slot: number_of_images_id Description: Total number of diffraction images collected
--     * Slot: beam_center_x_id Description: Beam center X coordinate, typically specified in pixels ([px]). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_center_y_id Description: Beam center Y coordinate, typically specified in pixels ([px]). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_center_pixels_id Description: Combined beam center pixel coordinates as reported by systems such as NSLS-II AMX. Use beam_center_x and beam_center_y when coordinates are represented as separate run-level values.
--     * Slot: detector_distance_id Description: Distance from sample to detector, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_x_id Description: Pixel size X dimension, typically specified in micrometers (µm). Data providers may specify alternative units (e.g., Angstroms) by including the unit in the QuantityValue.
--     * Slot: pixel_size_y_id Description: Pixel size Y dimension, typically specified in micrometers (µm). Data providers may specify alternative units (e.g., Angstroms) by including the unit in the QuantityValue.
--     * Slot: total_rotation_id Description: Total rotation range collected, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: transmission_id Description: X-ray beam transmission as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: flux_id Description: Photon flux at sample position, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: flux_end_id Description: Photon flux at end of data collection, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: slit_gap_horizontal_id Description: Horizontal slit gap aperture, typically specified in micrometers (µm). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: slit_gap_vertical_id Description: Vertical slit gap aperture, typically specified in micrometers (µm). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: undulator_gap_id Description: Undulator gap setting, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue. Primary undulator gap for beamlines with insertion devices.
--     * Slot: exposure_time_id Description: Exposure time per image, typically specified in seconds (s). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_id Description: Resolution at edge of detector, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_at_corner_id Description: Resolution at corner of detector, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: ispyb_data_collection_id_id Description: ISPyB DataCollection.dataCollectionId for traceability
--     * Slot: ispyb_session_id_id Description: ISPyB BLSession.sessionId
-- # Class: WorkflowRun Description: A computational processing workflow execution
--     * Slot: workflow_code Description: Human-friendly identifier for the computational workflow run (e.g., 'MOTION-CORR-RUN-001', 'RELION-REFINE-240815'). Used for tracking processing pipelines and computational provenance.
--     * Slot: workflow_type Description: Type of processing workflow
--     * Slot: software_name Description: Software used for processing
--     * Slot: software_version Description: Software version
--     * Slot: additional_software Description: Additional software used in pipeline
--     * Slot: processing_parameters Description: Parameters used in processing
--     * Slot: parameters_file_path Description: Path to parameters file or text of key parameters
--     * Slot: indexer_module Description: Indexing module used (e.g., MOSFLM, XDS)
--     * Slot: integrator_module Description: Integration module used
--     * Slot: scaler_module Description: Scaling module used (e.g., AIMLESS, SCALA)
--     * Slot: outlier_rejection_method Description: Method for rejecting outlier reflections
--     * Slot: phasing_method Description: Phasing method used for X-ray crystallography structure determination
--     * Slot: search_model_pdb_id Description: PDB ID of search model for molecular replacement
--     * Slot: tls_used Description: Whether TLS (Translation/Libration/Screw) refinement was used
--     * Slot: ncs_used Description: Whether Non-Crystallographic Symmetry restraints were used
--     * Slot: restraints_other Description: Other restraints applied during refinement
--     * Slot: ligands_cofactors Description: Ligands or cofactors modeled in the structure
--     * Slot: deposited_to_pdb Description: Whether structure was deposited to PDB
--     * Slot: pdb_id Description: PDB accession code if deposited
--     * Slot: validation_report_path Description: Path to validation report
--     * Slot: space_group Description: Crystallographic space group
--     * Slot: processing_notes Description: Additional notes about processing
--     * Slot: started_at Description: Workflow start time
--     * Slot: completed_at Description: Workflow completion time
--     * Slot: number_of_particles Description: Number of particle images the workflow used. For a reconstruction, a heterogeneity analysis or a model inferred from particles, count the particles that went into the result, not the stack it was drawn from: a run that used 1,000 of 374,814 deposited particles records 1,000.
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: processing_level_id Description: Processing level (0=raw, 1=corrected, 2=derived, 3=model)
--     * Slot: number_of_waters_id Description: Number of water molecules modeled
--     * Slot: refinement_resolution_a_id Description: Resolution cutoff used for refinement in Angstroms
--     * Slot: unit_cell_a_id Description: Unit cell parameter a, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_b_id Description: Unit cell parameter b, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_c_id Description: Unit cell parameter c, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_alpha_id Description: Unit cell angle alpha, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_beta_id Description: Unit cell angle beta, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_gamma_id Description: Unit cell angle gamma, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_high_id Description: High resolution limit, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_low_id Description: Low resolution limit, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: rmerge_id Description: Rmerge - merge R-factor
--     * Slot: rpim_id Description: Rpim - precision-indicating merging R-factor
--     * Slot: cc_half_id Description: Half-set correlation coefficient CC(1/2)
--     * Slot: completeness_percent_id Description: Data completeness as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: i_over_sigma_id Description: Mean I/sigma(I) - signal to noise ratio
--     * Slot: wilson_b_factor_id Description: Wilson B-factor, typically specified in Angstroms squared (Ų). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: multiplicity_id Description: Data multiplicity (redundancy)
--     * Slot: anomalous_completeness_id Description: Completeness of anomalous data as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: anomalous_multiplicity_id Description: Multiplicity of anomalous data
--     * Slot: cc_anomalous_id Description: Anomalous correlation coefficient
--     * Slot: r_anomalous_id Description: Anomalous R-factor
--     * Slot: sig_anomalous_id Description: Mean anomalous difference signal
--     * Slot: n_total_observations_id Description: Total number of observations (before merging)
--     * Slot: n_total_unique_id Description: Total number of unique reflections
--     * Slot: ispyb_auto_proc_program_id_id Description: ISPyB AutoProcProgram.autoProcProgramId
--     * Slot: ispyb_auto_proc_scaling_id_id Description: ISPyB AutoProcScaling.autoProcScalingId
--     * Slot: rwork_id Description: Refinement R-factor (working set)
--     * Slot: rfree_id Description: R-free (test set)
--     * Slot: rmsd_bonds_id Description: RMSD from ideal bond lengths, typically specified in Angstroms (Å). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: rmsd_angles_id Description: RMSD from ideal bond angles, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: ramachandran_favored_id Description: Percentage of residues in favored Ramachandran regions (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: ramachandran_outliers_id Description: Percentage of Ramachandran outliers (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: clashscore_id Description: MolProbity clashscore
--     * Slot: compute_resources_id Description: Computational resources used
--     * Slot: motion_correction_params_id Description: Motion correction specific parameters
--     * Slot: ctf_estimation_params_id Description: CTF estimation specific parameters
--     * Slot: particle_picking_params_id Description: Particle picking specific parameters
--     * Slot: md_simulation_params_id Description: Molecular dynamics simulation parameters
--     * Slot: refinement_params_id Description: 3D refinement specific parameters
--     * Slot: fsc_curve_id Description: Fourier Shell Correlation curve data
-- # Class: DataFile Description: A data file generated or used in the study
--     * Slot: file_name Description: Name of the file
--     * Slot: file_path Description: Path to the file
--     * Slot: file_format Description: File format
--     * Slot: checksum Description: SHA-256 checksum for data integrity
--     * Slot: creation_date Description: File creation date
--     * Slot: data_type Description: Type of data in the file
--     * Slot: storage_uri Description: Storage URI (S3, Globus, etc.)
--     * Slot: related_entity Description: ID of the entity that owns this file
--     * Slot: file_role Description: Role of the file (raw, intermediate, final, diagnostic, metadata)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: file_size_bytes_id Description: File size in bytes
-- # Class: TiltSeries Description: One tilt series: the stack of images of one specimen area recorded over a range of stage tilts, from which a tomogram is reconstructed. An experiment run (a session) can hold several. The images in it point back with Image2D.tilt_series_id.
--     * Slot: experiment_id Description: The experiment run (data collection session) during which this tilt series was acquired
--     * Slot: run_name Description: Name the source gives the imaging location or run this tilt series belongs to, such as a portal run name (e.g., TS_026)
--     * Slot: file_id Description: The file holding the image stack of this tilt series
--     * Slot: binning_from_frames Description: Binning factor applied going from the recorded movie frames to the images in this tilt series (1 for unbinned)
--     * Slot: aligned_tilt_series_binning Description: Binning factor of the aligned tilt series derived from this one, where the source reports it
--     * Slot: is_aligned Description: Whether the images in this stack have already been aligned to one another
--     * Slot: tilt_series_quality Description: The authors' rating of this tilt series relative to others in the same dataset, from 1 (worst) to 5 (best)
--     * Slot: microscope_image_corrector Description: Image corrector setup used for this tilt series, where there was one
--     * Slot: related_empiar_entry Description: EMPIAR entry the raw data for this tilt series was deposited in (e.g., EMPIAR-10988)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: acquisition_id Description: How the tilt series was collected: tilt range, increment, scheme, axis and dose
--     * Slot: pixel_size_id Description: Pixel size of the tilt series stack, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Width of each image in the stack, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Height of each image in the stack, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_z_id Description: Number of images in the stack file, typically specified in images. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: TiltSeriesAcquisition Description: How one electron tilt series was collected: the tilt range, increment, scheme and axis, and the dose. The same fields sit on ExperimentRun for a run described without TiltSeries rows.
--     * Slot: id
--     * Slot: tilting_scheme Description: Stage tilting scheme used to collect the tilt series
--     * Slot: description
--     * Slot: tilt_angle_min_id Description: Lowest (most negative) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_max_id Description: Highest (most positive) tilt angle in the tilt series, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_increment_id Description: Tilt angle increment between successive tilt steps, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_axis_angle_id Description: In-plane azimuth of the tilt axis relative to the detector x-axis, typically specified in degrees. Required for tilt series alignment and reconstruction.
--     * Slot: number_of_tilt_images_id Description: Number of images collected in the tilt series
--     * Slot: dose_per_tilt_id Description: Electron dose applied at each tilt step, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: total_dose_id Description: Total electron dose over the whole tilt series, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dual_tilt_axis_rotation_id Description: Rotation between the two tilt axes in a dual-axis acquisition, typically specified in degrees. Omit for the far more common single-axis case.
-- # Class: TiltSeriesAlignment Description: One alignment of a tilt series: the transforms that register its images to a common frame so a tomogram can be reconstructed. A tilt series can have several, and each tomogram names the one it was reconstructed from in Tomogram.alignment_id.
--     * Slot: tilt_series_id Description: The tilt series this alignment registers
--     * Slot: alignment_type Description: Whether only a rigid alignment of each image is available (global_alignment) or a non-rigid one too (local_alignment)
--     * Slot: alignment_method Description: What the alignment was computed from
--     * Slot: software_name Description: Software that produced the alignment (e.g., IMOD, AreTomo)
--     * Slot: workflow_id Description: The workflow run that produced this alignment
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: volume_dimension_x_id Description: Size along x of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: volume_dimension_y_id Description: Size along y of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: volume_dimension_z_id Description: Size along z of the volume this alignment reconstructs into, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: volume_offset_x_id Description: Shift along x of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: volume_offset_y_id Description: Shift along y of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: volume_offset_z_id Description: Shift along z of the reconstruction volume, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: x_rotation_offset_id Description: Additional rotation of the reconstruction volume about its x-axis, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_offset_id Description: Additional tilt offset, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: affine_transformation_matrix_id Description: A 4x4 homogeneous affine transformation of the volume, such as the flip or rotation the portal records for an author-submitted tomogram. Omitted means none was recorded; the portal's default is the identity.
-- # Class: TiltSeriesAlignmentParameters Description: The alignment parameters for one image of an aligned tilt series: its in-plane shift and rotation, and the tilt angle the alignment used. One row per image, keyed by the alignment and the image's tilt_index.
--     * Slot: id
--     * Slot: alignment_id Description: The alignment these parameters belong to
--     * Slot: tilt_index Description: Zero-based position of the image in the tilt-series stack, as ordered in the stack file; the same numbering as Image2D.tilt_index
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: x_offset_id Description: In-plane shift along x of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: y_offset_id Description: In-plane shift along y of this image, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: in_plane_rotation_id Description: In-plane rotation of this image, as a 2x2 rotation matrix
--     * Slot: volume_x_rotation_id Description: Rotation about the x-axis for this image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: alignment_tilt_angle_id Description: Tilt angle of this image as the alignment used it, refined or as given to the alignment, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: Matrix4x4 Description: A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12 is row 1, column 2, and so on to m44. A source's nested list [[a, b, c, d], ...] fills m11, m12, m13, m14 from its first row.
--     * Slot: id
--     * Slot: m11 Description: Row 1, column 1
--     * Slot: m12 Description: Row 1, column 2
--     * Slot: m13 Description: Row 1, column 3
--     * Slot: m14 Description: Row 1, column 4
--     * Slot: m21 Description: Row 2, column 1
--     * Slot: m22 Description: Row 2, column 2
--     * Slot: m23 Description: Row 2, column 3
--     * Slot: m24 Description: Row 2, column 4
--     * Slot: m31 Description: Row 3, column 1
--     * Slot: m32 Description: Row 3, column 2
--     * Slot: m33 Description: Row 3, column 3
--     * Slot: m34 Description: Row 3, column 4
--     * Slot: m41 Description: Row 4, column 1
--     * Slot: m42 Description: Row 4, column 2
--     * Slot: m43 Description: Row 4, column 3
--     * Slot: m44 Description: Row 4, column 4
-- # Class: Matrix2x2 Description: A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first row, m21 and m22 the second. A source's nested list [[a, b], [c, d]] is m11: a, m12: b, m21: c, m22: d.
--     * Slot: id
--     * Slot: m11 Description: Row 1, column 1
--     * Slot: m12 Description: Row 1, column 2
--     * Slot: m21 Description: Row 2, column 1
--     * Slot: m22 Description: Row 2, column 2
-- # Class: Image Description: An image file from structural biology experiments
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: Image2D Description: A 2D image (micrograph, diffraction pattern)
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: Image3D Description: A 3D volume or tomogram
--     * Slot: reconstruction_method Description: Method used for 3D reconstruction
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: dimensions_z_id Description: Image depth, typically specified in pixels or slices. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: voxel_size_id Description: Voxel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: Movie Description: Raw cryo-EM movie with frame-by-frame metadata for motion correction
--     * Slot: super_resolution Description: Whether super-resolution mode was used
--     * Slot: timestamp Description: Acquisition timestamp
--     * Slot: grid_square_id Description: Grid square identifier
--     * Slot: hole_id Description: Hole identifier within grid square
--     * Slot: acquisition_group Description: Acquisition group identifier (e.g., template or area)
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: frames_id Description: Number of frames in the movie
--     * Slot: pixel_size_unbinned_id Description: Unbinned pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: stage_position_x_id Description: Stage X position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: stage_position_y_id Description: Stage Y position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: stage_position_z_id Description: Stage Z position, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: nominal_defocus_id Description: Nominal defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_per_frame_id Description: Electron dose per frame in e-/Angstrom^2
--     * Slot: beam_shift_x_id Description: Beam shift X in microradians
--     * Slot: beam_shift_y_id Description: Beam shift Y in microradians
--     * Slot: ice_thickness_estimate_id Description: Estimated ice thickness, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: Micrograph Description: Motion-corrected micrograph derived from movie
--     * Slot: origin_movie_id Description: Reference to original movie file
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: dose_id Description: Total electron dose in e-/Angstrom^2
--     * Slot: defocus_u_id Description: Defocus U, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_v_id Description: Defocus V, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_angle_id Description: Astigmatism angle, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_fit_limit_id Description: Resolution fit limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: ctf_quality_score_id Description: CTF estimation quality score
--     * Slot: phase_shift_id Description: Additional phase shift estimated during CTF fitting, as from a phase plate, typically specified in radians. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: Tomogram Description: A 3D volume reconstructed from an aligned tilt series. One tilt series can yield several, such as a raw and a denoised tomogram, or tomograms from its even and odd frames.
--     * Slot: tilt_series_id Description: The tilt series this tomogram was reconstructed from
--     * Slot: alignment_id Description: The alignment of the tilt series this tomogram was reconstructed from. Tomograms that share an alignment share a coordinate frame.
--     * Slot: reconstruction_method Description: Algorithm used to reconstruct the tomogram from the aligned tilt series
--     * Slot: reconstruction_software Description: Software used for reconstruction (e.g., IMOD, AreTomo)
--     * Slot: fiducial_alignment_status Description: Whether the alignment the tomogram was reconstructed from used fiducial markers
--     * Slot: processing Description: Processing applied after reconstruction
--     * Slot: processing_software Description: Software used for that processing, where there was any
--     * Slot: ctf_corrected Description: Whether the tomogram was corrected for the contrast transfer function
--     * Slot: is_author_submitted Description: Whether the dataset's authors deposited this tomogram, as opposed to an archive or portal reconstructing it from the deposited tilt series
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: offset_x_id Description: Offset along x of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: offset_y_id Description: Offset along y of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: offset_z_id Description: Offset along z of this tomogram relative to the canonical tomogram of its tilt series (the portal run), typically specified in voxels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_z_id Description: Image depth, typically specified in pixels or slices. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: voxel_size_id Description: Voxel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: FTIRImage Description: Fourier Transform Infrared (FTIR) spectroscopy image capturing molecular composition through vibrational spectroscopy
--     * Slot: apodization_function Description: Mathematical function used for apodization
--     * Slot: background_correction Description: Method used for background correction
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: wavenumber_min_id Description: Minimum wavenumber, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: wavenumber_max_id Description: Maximum wavenumber, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: spectral_resolution_id Description: Spectral resolution, typically specified in inverse centimeters (cm⁻¹). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: number_of_scans_id Description: Number of scans averaged for the spectrum
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: FluorescenceImage Description: Fluorescence microscopy image capturing specific molecular targets through fluorescent labeling
--     * Slot: excitation_filter Description: Specifications of the excitation filter
--     * Slot: emission_filter Description: Specifications of the emission filter
--     * Slot: fluorophore Description: Name or type of fluorophore used
--     * Slot: channel_name Description: Name of the fluorescence channel (e.g., DAPI, GFP, RFP)
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: excitation_wavelength_id Description: Excitation wavelength, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: emission_wavelength_id Description: Emission wavelength, typically specified in nanometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: laser_power_id Description: Laser power, typically specified in milliwatts. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pinhole_size_id Description: Pinhole size, typically specified in Airy units for confocal microscopy. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: quantum_yield_id Description: Quantum yield of the fluorophore
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: OpticalImage Description: Visible light optical microscopy or photography image
--     * Slot: illumination_type Description: Type of illumination (brightfield, darkfield, phase contrast, DIC)
--     * Slot: white_balance Description: White balance settings
--     * Slot: contrast_method Description: Contrast enhancement method used
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: magnification_id Description: Optical magnification factor. Data providers may specify the unit (e.g., times, X) in the QuantityValue.
--     * Slot: numerical_aperture_id Description: Numerical aperture of the objective lens. Data providers may include unit information in the QuantityValue if needed.
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: XRFImage Description: X-ray fluorescence (XRF) image showing elemental distribution
--     * Slot: source_type Description: X-ray source type (synchrotron or lab-source)
--     * Slot: detector_technology Description: Type of X-ray detector technology used
--     * Slot: detector_model Description: Specific detector model used for XRF measurement
--     * Slot: calibration_standard Description: Reference standard used for calibration
--     * Slot: tilt_series_id Description: The tilt series this image is one tilt of
--     * Slot: tilt_index Description: Zero-based position of this image in the tilt-series stack, as ordered in the stack file (usually by tilt angle, not by acquisition time).
--     * Slot: acquisition_order Description: Position of this image in the order of acquisition within its tilt series, starting at 0 for the first image collected.
--     * Slot: image_type Description: Which Image class this record is: `Image` or the name of one of its subclasses, such as `Micrograph` or `Tomogram`. A loader uses it to pick the class, so an entry in a collection typed Image (Dataset.images) can carry the subclass's fields.
--     * Slot: file_name Description: Image file name
--     * Slot: acquisition_date Description: Date image was acquired
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: beam_energy_id Description: X-ray beam energy, typically specified in kiloelectronvolts (keV). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_size_id Description: X-ray beam size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dwell_time_id Description: Dwell time per pixel, typically specified in milliseconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: flux_id Description: Photon flux, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_id Description: Defocus value, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: astigmatism_id Description: Astigmatism value, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: tilt_angle_id Description: Nominal stage tilt angle at which this image was acquired, as reported by the microscope, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: accumulated_dose_id Description: Electron dose the specimen had received before this image was acquired, typically specified in e-/Angstrom^2. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_x_id Description: Image width, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dimensions_y_id Description: Image height, typically specified in pixels. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_id Description: Electron dose in e-/Å²
-- # Class: ImageFeature Description: Semantic annotations describing features identified in images using controlled vocabulary terms
--     * Slot: id
--     * Slot: description
-- # Class: SpatialAnnotation Description: A statement that objects of one kind were located in a tomogram: what they are, how they were found, how far to trust it, and who did it. The geometry is elsewhere. Each AnnotationShape gives one representation (points, a mask, a mesh), and the shape's files hold the coordinates or voxels.
--     * Slot: annotated_object Description: Ontology or database term for the kind of object located, as a CURIE: GO for a complex or organelle (GO:0022626, cytosolic ribosome), uniprot for a protein, CHEBI, CL, UBERON, pdb for a solved structure of the object, or CDPO for the specimen itself, support film, contamination and image artifacts.
--     * Slot: object_name Description: Name of the kind of object located, as the annotator gave it (e.g., cytosolic ribosome, membrane, microtubule)
--     * Slot: object_description Description: Anything about the located objects that the name and state do not say
--     * Slot: object_state Description: State of the located objects, where the annotation distinguishes one (e.g., apo, dimeric, 96 nm repeat, limiting membrane)
--     * Slot: object_count Description: Number of objects located. 0 means they were looked for and none were found. Omit it when they were not counted, as for a mask of all membrane.
--     * Slot: sample_component_id Description: The constituent of the sample that the located objects are, where the sample's inventory lists it. This joins where an object is to what it is made of and what it binds.
--     * Slot: method_type Description: How far the annotation was made by hand or by software
--     * Slot: method_description Description: How the annotation was made, in words (e.g., template matching followed by visual filtering)
--     * Slot: software_name Description: Software used to make the annotation
--     * Slot: workflow_id Description: The workflow run that produced this annotation, such as a segmentation, template_matching or particle_picking run
--     * Slot: ground_truth_status Description: Whether the annotator considers this annotation ground truth
--     * Slot: ground_truth_used Description: What the precision and recall were measured against: another annotation, a file, or the authors' own estimate
--     * Slot: annotation_version Description: Version of the annotation, as its source gives it (e.g., 1.0)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: confidence_precision_id Description: Share of the located objects that are truly the object, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue.
--     * Slot: confidence_recall_id Description: Share of the true objects that were located, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction by including the unit in the QuantityValue.
-- # Class: AnnotationMethodLink Description: A link to a resource for an annotation method: its code, trained model, documentation or website
--     * Slot: id
--     * Slot: link_url Description: Address of the resource
--     * Slot: link_type Description: What the link points at
--     * Slot: link_name Description: Readable name for the link (e.g., DeePiCt on GitHub)
--     * Slot: description
--     * Slot: SpatialAnnotation_id Description: Autocreated FK slot
-- # Class: AnnotationShape Description: One geometric representation of a spatial annotation. An annotation can have several, such as the same ribosomes as oriented points and as an instance mask. The coordinates or voxels are in the files linked by AnnotationShapeFileAssociation.
--     * Slot: annotation_id Description: The spatial annotation this shape represents
--     * Slot: shape_type Description: Kind of geometry
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: OntologyTerm Description: A term from a controlled vocabulary or ontology
--     * Slot: label Description: The human-readable label or name of the ontology term
--     * Slot: definition Description: The formal definition or meaning of the ontology term
--     * Slot: ontology Description: The ontology or controlled vocabulary this term comes from (e.g., GO, SO, UBERON)
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: ImageFeature_id Description: Autocreated FK slot
--     * Slot: OntologyTerm_id Description: Autocreated FK slot
-- # Class: MolecularComposition Description: Molecular composition of a sample
--     * Slot: id
--     * Slot: description
-- # Class: BufferComposition Description: Buffer composition for sample storage
--     * Slot: id
--     * Slot: description
--     * Slot: ph_id Description: pH of the buffer (range: 0-14)
-- # Class: StorageConditions Description: Storage conditions for samples
--     * Slot: id
--     * Slot: duration Description: Storage duration
--     * Slot: atmosphere Description: Storage atmosphere conditions
--     * Slot: description
--     * Slot: temperature_id Description: Storage temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Abstract Class: TechniqueSpecificPreparation Description: Base class for technique-specific preparation details
--     * Slot: id
--     * Slot: description
-- # Class: CryoEMPreparation Description: Cryo-EM specific sample preparation
--     * Slot: id
--     * Slot: grid_type Description: Type of EM grid used
--     * Slot: support_film Description: Support film type
--     * Slot: vitrification_method Description: Method used for vitrification
--     * Slot: grid_material Description: Grid material
--     * Slot: glow_discharge_applied Description: Whether glow discharge treatment was applied
--     * Slot: glow_discharge_atmosphere Description: Glow discharge atmosphere (air, amylamine)
--     * Slot: vitrification_instrument Description: Vitrification instrument used (e.g., Vitrobot)
--     * Slot: plasma_treatment Description: Plasma treatment details
--     * Slot: cryogen Description: Cryogen the grid was plunged into (ETHANE, ETHANE-PROPANE, NITROGEN)
--     * Slot: stain_material Description: Negative stain or other stain applied (uranyl acetate, ammonium molybdate)
--     * Slot: stain_type Description: Kind of staining: NEGATIVE or POSITIVE
--     * Slot: embedding_material Description: Embedding medium (trehalose, glucose, tannin, vitreous ice is not embedding)
--     * Slot: description
--     * Slot: hole_size_id Description: Hole size, typically specified in micrometers (range: 0.5-5.0). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: blot_time_id Description: Blotting time, typically specified in seconds (range: 0.5-10.0). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: blot_force_id Description: Blotting force setting
--     * Slot: humidity_percentage_id Description: Chamber humidity during vitrification (range: 0-100), typically specified as a percentage. Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: chamber_temperature_id Description: Chamber temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: glow_discharge_time_id Description: Glow discharge time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: glow_discharge_current_id Description: Glow discharge current, typically specified in milliamperes. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: glow_discharge_pressure_id Description: Glow discharge pressure, typically specified in millibars. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: blot_number_id Description: Number of blots applied
--     * Slot: wait_time_id Description: Wait time before blotting, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: blotter_height_id Description: Blotter height setting. Data providers may include unit information in the QuantityValue if needed.
--     * Slot: blotter_setting_id Description: Blotter setting value. Data providers may include unit information in the QuantityValue if needed.
--     * Slot: sample_applied_volume_id Description: Volume of sample applied, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: ethane_temperature_id Description: Ethane temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: CrystallizationConditions Description: Crystal growth conditions for X-ray crystallography (NSLS2 Crystallization mapping)
--     * Slot: id
--     * Slot: method Description: Crystallization method used
--     * Slot: crystallization_conditions Description: Complete description of crystallization conditions including precipitant, pH, salts
--     * Slot: crystal_size_um Description: Crystal dimensions in micrometers (length x width x height)
--     * Slot: cryo_protectant Description: Cryoprotectant used for crystal cooling
--     * Slot: crystal_id Description: Identifier for the specific crystal used
--     * Slot: screen_name Description: Name of crystallization screen used
--     * Slot: drop_ratio_protein_to_reservoir Description: Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)
--     * Slot: seeding_type Description: Type of seeding used (micro, macro, streak)
--     * Slot: seed_stock_dilution Description: Dilution factor for seed stock
--     * Slot: description
--     * Slot: drop_volume_id Description: Total drop volume, typically specified in nanoliters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: protein_concentration_id Description: Protein concentration for crystallization in mg/mL
--     * Slot: temperature_c_id Description: Crystallization temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: reservoir_volume_ul_id Description: Reservoir volume, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: XRayPreparation Description: X-ray crystallography specific preparation
--     * Slot: id
--     * Slot: protein_buffer Description: Buffer composition for protein solution
--     * Slot: additives Description: Additives mixed with protein before crystallization
--     * Slot: crystallization_method Description: Method used for crystallization
--     * Slot: screen_name Description: Name of crystallization screen used
--     * Slot: drop_ratio_protein_to_reservoir Description: Ratio of protein to reservoir solution in drop (e.g., 1:1, 2:1)
--     * Slot: seeding_type Description: Type of seeding used (micro, macro, streak)
--     * Slot: seed_stock_dilution Description: Dilution factor for seed stock
--     * Slot: initial_hit_condition Description: Description of initial crystallization hit condition
--     * Slot: optimization_strategy Description: Strategy used to optimize crystals
--     * Slot: optimized_condition Description: Final optimized crystallization condition
--     * Slot: crystal_size_um Description: Crystal dimensions in micrometers
--     * Slot: cryoprotectant Description: Cryoprotectant used
--     * Slot: soak_compound Description: Compound used for soaking (ligand, heavy atom)
--     * Slot: soak_conditions Description: Conditions for crystal soaking
--     * Slot: mounting_method Description: Crystal mounting method
--     * Slot: flash_cooling_method Description: Flash cooling protocol
--     * Slot: crystal_notes Description: Additional notes about crystal quality and handling
--     * Slot: crystallization_ph Description: pH of the crystallization condition
--     * Slot: solvent_content_percent Description: Solvent content of the crystal, as a percentage of its volume
--     * Slot: description
--     * Slot: protein_concentration_mg_per_ml_id Description: Protein concentration for crystallization in mg/mL
--     * Slot: crystallization_conditions_id Description: Detailed crystallization conditions
--     * Slot: temperature_c_id Description: Crystallization temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: drop_volume_nl_id Description: Total drop volume, typically specified in nanoliters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: reservoir_volume_ul_id Description: Reservoir volume, typically specified in microliters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: cryoprotectant_concentration_id Description: Cryoprotectant concentration, typically specified as a percentage. Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: loop_size_id Description: Loop size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: mounting_temperature_id Description: Temperature during mounting, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: matthews_coefficient_id Description: Matthews coefficient V_M of the crystal, in cubic angstroms per dalton
-- # Class: SAXSPreparation Description: SAXS/WAXS specific preparation
--     * Slot: id
--     * Slot: buffer_matching_protocol Description: Protocol for buffer matching
--     * Slot: sample_cell_type Description: Type of sample cell used
--     * Slot: temperature_control Description: Temperature control settings
--     * Slot: description
--     * Slot: concentration_series_id Description: Concentration values for series measurements
--     * Slot: cell_path_length_id Description: Path length, typically specified in millimeters (mm). Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: ExperimentalConditions Description: Environmental and experimental conditions
--     * Slot: id
--     * Slot: atmosphere Description: Atmosphere composition
--     * Slot: description
--     * Slot: temperature_id Description: Temperature, typically specified in degrees Celsius. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: humidity_id Description: Humidity, typically specified as a percentage (0-100). Data providers may specify as a decimal fraction or percentage by including the unit in the QuantityValue.
--     * Slot: pressure_id Description: Pressure, typically specified in kilopascals (kPa). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_energy_id Description: Beam energy, typically specified in kiloelectronvolts (keV). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: DataCollectionStrategy Description: Strategy for data collection
--     * Slot: id
--     * Slot: collection_mode Description: Mode of data collection
--     * Slot: detector_mode Description: Detector operating mode used during this experiment
--     * Slot: attenuator Description: Attenuator setting used
--     * Slot: strategy_notes Description: Notes about data collection strategy
--     * Slot: description
--     * Slot: total_frames_id Description: Total number of frames/images
--     * Slot: frame_rate_id Description: Frame rate, typically specified in frames per second. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: total_dose_id Description: Total electron dose for cryo-EM, typically specified in electrons per Angstrom squared (e⁻/Å²). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: dose_per_frame_id Description: Dose per frame, typically specified in electrons per Angstrom squared (e⁻/Å²). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: wavelength_a_id Description: X-ray wavelength, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: pixel_size_calibrated_id Description: Calibrated pixel size for this experiment, typically specified in Angstroms (Å) per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: detector_distance_mm_id Description: Detector distance, typically specified in millimeters. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: beam_center_x_px_id Description: Beam center X coordinate in pixels
--     * Slot: beam_center_y_px_id Description: Beam center Y coordinate in pixels
--     * Slot: beam_center_pixels_id Description: Combined beam center pixel coordinates as reported by systems such as NSLS-II AMX. Use beam_center_x_px and beam_center_y_px when coordinates are represented as separate strategy values.
--     * Slot: beam_size_um_id Description: Beam size, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: energy_id Description: X-ray beam energy for this data collection strategy. Data providers may specify eV, keV, or another appropriate energy unit in the QuantityValue.
--     * Slot: flux_photons_per_s_id Description: Photon flux, typically specified in photons per second. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: transmission_percent_id Description: Beam transmission, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: temperature_k_id Description: Data collection temperature, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: oscillation_per_image_deg_id Description: Oscillation angle per image, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: sweep_start_id Description: Starting angle of an X-ray oscillation sweep, typically specified in degrees.
--     * Slot: sweep_end_id Description: Ending angle of an X-ray oscillation sweep, typically specified in degrees.
--     * Slot: total_rotation_deg_id Description: Total rotation range, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: exposure_time_id Description: Exposure time per image, typically specified in seconds. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: BeamCenterPixels Description: Combined beam center coordinates in detector pixel units
--     * Slot: id
--     * Slot: description
--     * Slot: xbeam_id Description: Beam center X coordinate in pixels
--     * Slot: ybeam_id Description: Beam center Y coordinate in pixels
-- # Class: QualityMetrics Description: Quality metrics for experiments
--     * Slot: id
--     * Slot: space_group Description: Crystallographic space group
--     * Slot: anomalous_used Description: Whether anomalous signal was used
--     * Slot: description
--     * Slot: resolution_id Description: Resolution, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_high_shell_a_id Description: High resolution shell limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_low_a_id Description: Low resolution limit, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: completeness_id Description: Data completeness, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: completeness_high_res_shell_percent_id Description: Completeness in highest resolution shell, typically specified as a percentage (0-100). Data providers may specify as decimal fraction by including the unit in the QuantityValue.
--     * Slot: signal_to_noise_id Description: Signal to noise ratio
--     * Slot: mean_i_over_sigma_i_id Description: Mean I/sigma(I)
--     * Slot: unit_cell_a_id Description: Unit cell parameter a, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_b_id Description: Unit cell parameter b, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_c_id Description: Unit cell parameter c, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_alpha_id Description: Unit cell angle alpha, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_beta_id Description: Unit cell angle beta, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: unit_cell_gamma_id Description: Unit cell angle gamma, typically specified in degrees. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: multiplicity_id Description: Data multiplicity (redundancy)
--     * Slot: cc_half_id Description: Half-set correlation coefficient CC(1/2)
--     * Slot: r_merge_id Description: Rmerge - merge R-factor
--     * Slot: r_pim_id Description: Rpim - precision-indicating merging R-factor
--     * Slot: wilson_b_factor_a2_id Description: Wilson B-factor in Angstroms squared
--     * Slot: anom_corr_id Description: Anomalous correlation
--     * Slot: anom_sig_ano_id Description: Anomalous signal strength
--     * Slot: r_work_id Description: Refinement R-factor (working set)
--     * Slot: r_free_id Description: R-free (test set)
--     * Slot: ramachandran_favored_percent_id Description: Percentage of residues in favored Ramachandran regions
--     * Slot: ramachandran_outliers_percent_id Description: Percentage of Ramachandran outliers
--     * Slot: clashscore_id Description: MolProbity clashscore
--     * Slot: molprobity_score_id Description: Overall MolProbity score
--     * Slot: average_b_factor_a2_id Description: Average B-factor in Angstroms squared
--     * Slot: i_zero_id Description: Forward scattering intensity I(0)
--     * Slot: rg_id Description: Radius of gyration, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: grid_quality_id Description: Cryo-EM specific quality assessments of the imaged grid (ice contamination, ice quality, particle concentration)
--     * Slot: r_factor_id Description: R-factor for crystallography (deprecated, use r_work)
-- # Class: ComputeResources Description: Computational resources used
--     * Slot: id
--     * Slot: description
--     * Slot: cpu_hours_id Description: CPU hours used, measured in hours. Data providers may specify alternative time units by including the unit in the QuantityValue.
--     * Slot: gpu_hours_id Description: GPU hours used, measured in hours. Data providers may specify alternative time units by including the unit in the QuantityValue.
--     * Slot: memory_gb_id Description: Maximum memory used, typically specified in gigabytes (GB). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: storage_gb_id Description: Storage used, typically specified in gigabytes (GB). Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: CryoEMQualityMetrics Description: Cryo-EM specific quality assessments recorded during or after data collection
--     * Slot: id
--     * Slot: ice_contamination Description: Assessment of ice contamination level on the cryo-EM grid
--     * Slot: ice_quality Description: Assessment of vitreous ice thickness/quality for data collection
--     * Slot: particle_concentration Description: Assessment of particle concentration on the cryo-EM grid
--     * Slot: description
-- # Class: MotionCorrectionParameters Description: Parameters specific to motion correction workflows
--     * Slot: id
--     * Slot: dose_weighting Description: Whether dose weighting was applied
--     * Slot: anisotropic_correction Description: Whether anisotropic motion correction was applied
--     * Slot: description
--     * Slot: patch_size_id Description: Patch size for local motion correction
--     * Slot: binning_id Description: Binning factor applied during motion correction. This must be a positive float value (e.g., 1, 1.5, 2, 3).
--     * Slot: bfactor_dose_weighting_id Description: B-factor for dose weighting, typically specified in Angstroms squared. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: frame_grouping_id Description: Number of frames grouped together
--     * Slot: output_binning_id Description: Output binning factor. This must be a positive float value (e.g., 1, 1.5, 2, 3).
--     * Slot: drift_total_id Description: Total drift, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: CTFEstimationParameters Description: Parameters specific to CTF estimation workflows
--     * Slot: id
--     * Slot: description
--     * Slot: defocus_search_min_id Description: Minimum defocus search range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_search_max_id Description: Maximum defocus search range, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: defocus_step_id Description: Defocus search step, typically specified in micrometers. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: amplitude_contrast_id Description: Amplitude contrast value
--     * Slot: cs_used_in_estimation_id Description: Spherical aberration (Cs) value used during CTF estimation, typically specified in millimeters; may differ from instrument specification. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: voltage_used_in_estimation_id Description: Accelerating voltage value used during CTF estimation, typically specified in kilovolts (kV); may differ from instrument specification. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: ParticlePickingParameters Description: Parameters specific to particle picking workflows
--     * Slot: id
--     * Slot: picking_method Description: Method used (manual, template_matching, deep_learning, LoG, Topaz, other)
--     * Slot: model_name Description: Name or identifier of the deep learning model (e.g., 'resnet16', 'resnet8', 'cryolo_general'). Use this for standard pretrained models. Either model_name or model_file_path should be provided when using deep learning methods.
--     * Slot: model_file_path Description: Path to deep learning model file if using a local or custom trained model file. Use this instead of model_name when pointing to a specific file on disk. Either model_name or model_file_path should be provided when using deep learning methods.
--     * Slot: model_source Description: Source or software associated with the model (e.g., 'topaz', 'cryolo', 'warp', 'custom', 'pretrained'). Helps track model provenance and should be provided alongside model_name or model_file_path to document which software/framework the model is for.
--     * Slot: number_of_particles_selected Description: Number of particles the picking step selected
--     * Slot: description
--     * Slot: box_size_id Description: Particle box size in pixels
--     * Slot: threshold_id Description: Picking threshold
--     * Slot: power_score_id Description: Power score threshold
--     * Slot: ncc_score_id Description: Normalized cross-correlation score threshold
-- # Class: RefinementParameters Description: Parameters specific to 3D refinement workflows
--     * Slot: id
--     * Slot: symmetry Description: Symmetry applied (C1, Cn, Dn, T, O, I)
--     * Slot: gold_standard Description: Whether gold-standard refinement was used
--     * Slot: split_strategy Description: Strategy for data splitting
--     * Slot: axial_symmetry Description: Point symmetry about the helical axis (C1, C3, D2)
--     * Slot: description
--     * Slot: pixel_size_id Description: Pixel size, typically specified in Angstroms per pixel. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: box_size_id Description: Box size in pixels
--     * Slot: resolution_0_143_id Description: Resolution at FSC=0.143, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: resolution_0_5_id Description: Resolution at FSC=0.5, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: map_sharpening_bfactor_id Description: B-factor used for map sharpening, typically specified in Angstroms squared (Å²). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: helical_rise_id Description: Axial rise per subunit for a helical reconstruction, in angstroms
--     * Slot: helical_twist_id Description: Angular rotation per subunit for a helical reconstruction, in degrees
-- # Class: ResolutionShell Description: Data statistics within one resolution shell
--     * Slot: id
--     * Slot: description
--     * Slot: WorkflowRun_id Description: Autocreated FK slot
--     * Slot: resolution_high_id Description: High-resolution limit of the shell
--     * Slot: resolution_low_id Description: Low-resolution limit of the shell
--     * Slot: completeness_percent_id
--     * Slot: multiplicity_id
--     * Slot: i_over_sigma_id
--     * Slot: rmerge_id
--     * Slot: rpim_id
--     * Slot: cc_half_id
--     * Slot: n_unique_id Description: Number of unique reflections in the shell
--     * Slot: n_observations_id Description: Number of observations in the shell before merging
-- # Class: MDSimulationParameters Description: Parameters for a molecular dynamics simulation workflow. Captures force field selection, simulation conditions, integration settings, solvation setup, and the multi-stage pipeline (minimization, heating, equilibration, production).
--     * Slot: id
--     * Slot: simulation_engine Description: MD simulation engine used (e.g., pmemd.cuda, GROMACS, NAMD, OpenMM)
--     * Slot: simulation_engine_version Description: Version of the simulation engine
--     * Slot: protein_force_field Description: Force field for protein (e.g., ff19SB, ff14SB, CHARMM36m, OPLS-AA)
--     * Slot: ligand_force_field Description: Force field for small-molecule ligand (e.g., GAFF2, GAFF, CGenFF, OPLS)
--     * Slot: water_model Description: Explicit solvent water model (e.g., OPC, TIP3P, SPC/E, TIP4P-Ew)
--     * Slot: charge_method Description: Method used to assign partial charges to the ligand (e.g., AM1-BCC, RESP, HF/6-31G*)
--     * Slot: box_shape Description: Simulation box geometry (e.g., cubic, truncated_octahedron, rhombic_dodecahedron)
--     * Slot: ion_neutralization Description: Whether counterions were added to neutralize the system
--     * Slot: hydrogen_mass_repartitioning Description: Whether hydrogen mass repartitioning (HMR) was applied to enable larger timesteps
--     * Slot: ensemble Description: Thermodynamic ensemble for the simulation stage
--     * Slot: thermostat Description: Thermostat algorithm (e.g., Langevin, Nose-Hoover, Berendsen, velocity-rescale)
--     * Slot: barostat Description: Barostat algorithm (e.g., Berendsen, Monte-Carlo, Parrinello-Rahman)
--     * Slot: constraint_algorithm Description: Bond constraint algorithm (e.g., SHAKE, LINCS, SETTLE)
--     * Slot: simulation_stage Description: Stage of the MD workflow this run represents
--     * Slot: restraint_mask Description: Atom selection mask for positional restraints (Amber mask syntax or equivalent)
--     * Slot: description
--     * Slot: box_padding_id Description: Minimum distance from solute to box edge, typically in Angstroms
--     * Slot: net_charge_id Description: Target net charge of the system after ion addition
--     * Slot: thermostat_coupling_id Description: Thermostat coupling constant (gamma_ln for Langevin), typically in 1/ps
--     * Slot: barostat_coupling_id Description: Barostat coupling constant (taup), typically in ps
--     * Slot: temperature_id Description: Target simulation temperature in Kelvin
--     * Slot: pressure_id Description: Target simulation pressure, typically in atm
--     * Slot: timestep_id Description: Integration timestep, typically in femtoseconds
--     * Slot: nonbonded_cutoff_id Description: Cutoff for non-bonded interactions, typically in Angstroms
--     * Slot: duration_ns_id Description: Duration of this simulation stage in nanoseconds
--     * Slot: total_steps_id Description: Total number of integration steps
--     * Slot: trajectory_output_interval_id Description: Interval between saved trajectory frames in steps
--     * Slot: restraint_force_constant_id Description: Restraint force constant, typically in kcal/mol/A^2
--     * Slot: minimization_max_cycles_id Description: Maximum number of minimization cycles
--     * Slot: minimization_steepest_descent_cycles_id Description: Number of initial steepest-descent cycles before switching to conjugate gradient
--     * Slot: initial_temperature_id Description: Starting temperature for heating stage in Kelvin
--     * Slot: heat_duration_ns_id Description: Duration of the heating phase in nanoseconds
--     * Slot: equil_restrained_duration_ns_id Description: Duration of restrained equilibration in nanoseconds
--     * Slot: equil_free_duration_ns_id Description: Duration of unrestrained equilibration in nanoseconds
--     * Slot: production_duration_ns_id Description: Duration of production MD in nanoseconds
-- # Class: FSCCurve Description: Fourier Shell Correlation curve data.The `resolution_angstrom` and `fsc_value` arrays must be of equal length, with each value at index i in `resolution_angstrom`corresponding to the value at index i in `fsc_value`. Both arrays should not exceed 10,000 elements.
--     * Slot: id
--     * Slot: description
--     * Slot: resolution_angstrom_id Description: Resolution values in Angstroms
--     * Slot: fsc_value_id Description: FSC values corresponding to each resolution
-- # Class: StudySampleAssociation Description: M:N link between Study and Sample with role metadata
--     * Slot: id
--     * Slot: study_id Description: Reference to the study
--     * Slot: sample_id Description: Reference to the sample
--     * Slot: role Description: Role of sample in study (e.g., target, control, reference)
--     * Slot: date_added Description: Date when sample was added to study
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: StudyExperimentAssociation Description: M:N link between Study and ExperimentRun
--     * Slot: id
--     * Slot: study_id Description: Reference to the study
--     * Slot: experiment_id Description: Reference to the experiment run
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: StudyWorkflowAssociation Description: M:N link between Study and WorkflowRun
--     * Slot: id
--     * Slot: study_id Description: Reference to the study
--     * Slot: workflow_id Description: Reference to the workflow run
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: ExperimentSampleAssociation Description: M:N link between ExperimentRun and Sample with role metadata
--     * Slot: id
--     * Slot: experiment_id Description: Reference to the experiment run
--     * Slot: sample_id Description: Reference to the sample
--     * Slot: role Description: Role of sample in experiment
--     * Slot: preparation_id Description: Specific preparation used for this sample in this experiment
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: SampleProteinAssociation Description: M:N link between Sample and Protein. A sample may hold several proteins - the subunits of a complex, a target with its chaperone, a fusion partner - and one protein turns up in many samples. What changes from preparation to preparation lives here: the role, the copy number, the residue range actually present, the modifications carried, the mass actually measured, and the construct it was made from.
--     * Slot: id
--     * Slot: sample_id Description: Reference to the sample
--     * Slot: protein_id Description: Reference to the protein
--     * Slot: role Description: Part this protein plays in the sample
--     * Slot: construct_id Description: The construct that produced this protein in this sample, where cloning detail is recorded
--     * Slot: copy_number Description: Copies of this protein per assembly in the sample (e.g., 4 for a homotetramer, 2 for each chain of an alpha2-beta2 heterotetramer). Omit when unknown rather than assuming 1.
--     * Slot: residue_range Description: Residues of the canonical sequence present in this sample (e.g., '1-141', '25-300'), for fragments and truncations. Omit when the full-length protein is present. Residues or ranges, comma-separated: '1-141', '25,27,30-35'.
--     * Slot: sequence_coverage Description: Fraction of the canonical sequence present in this sample (range: 0-1)
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: observed_molecular_weight_id Description: Mass as measured for this preparation (mass spectrometry, SEC-MALS, SAXS), typically in kDa. The sequence-derived mass lives on Protein.molecular_weight_theoretical.
-- # Class: SampleNucleicAcidAssociation Description: M:N link between Sample and NucleicAcid. A sample may hold several strands - the two strands of a duplex, a guide RNA with its target DNA, a primer with its template - and one strand turns up in many samples. What changes from preparation to preparation lives here: the role, the copy number, the form the strand takes (single, duplex, hairpin, quadruplex), how it was made, the modifications it carries, and the mass actually measured.
--     * Slot: id
--     * Slot: sample_id Description: Reference to the sample
--     * Slot: nucleic_acid_id Description: Reference to the nucleic acid
--     * Slot: role Description: Part this nucleic acid plays in the sample
--     * Slot: copy_number Description: Copies of this strand per assembly in the sample: 2 for a self-complementary duplex, 1 for each strand of a duplex made of two different strands. Omit when unknown rather than assuming 1.
--     * Slot: residue_range Description: Nucleotides of the reference sequence present in this sample (e.g., '1-76', '30-45'), for fragments of a longer RNA or DNA. Omit when the whole sequence is present. Positions or ranges, comma-separated: '1-76', '30-45,60-72'.
--     * Slot: sequence_coverage Description: Fraction of the reference sequence present in this sample (range: 0-1)
--     * Slot: structural_form Description: Form the strand takes in this sample: single-stranded, paired in a duplex, folded as a hairpin, a quadruplex, and so on. Both strands of a heteroduplex say double_stranded.
--     * Slot: source_method Description: How this strand was made for this preparation: chemical synthesis, in vitro transcription, PCR, ...
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: observed_molecular_weight_id Description: Mass as measured for this preparation (mass spectrometry, SEC-MALS, SAXS), typically in kDa. The sequence-derived mass lives on NucleicAcid.molecular_weight_theoretical.
-- # Class: SampleComponentInteraction Description: A relationship between two components of one sample: this ligand binds that protein, this metal is coordinated by that enzyme, this guide RNA pairs with that DNA strand, this membrane protein sits in that nanodisc. One row per ordered pair and relationship, read subject to object as interaction_type is worded. Rows can say what the sample was made to test as well as what the data showed: interaction_status separates the design from the result, so a ligand soaked in and not seen in the density is recorded rather than silently dropped.
--     * Slot: id
--     * Slot: sample_id Description: The sample both components belong to
--     * Slot: subject_id Description: The component that acts on, binds to or sits in the object
--     * Slot: object_id Description: The component acted on, bound or hosting
--     * Slot: interaction_type Description: What the subject does to the object
--     * Slot: interaction_status Description: Whether the interaction is the design of the sample, expected from prior work, observed in this dataset's data, or expected and not observed
--     * Slot: stoichiometry Description: Copies of subject to copies of object per assembly, written 'subject:object': '1:1', '2:1', '3:1' for three zinc ions per finger domain. A fractional count is allowed for partial occupancy ('0.5:1'), and 'n' for a count that is many or unknown, as for the subunits of a filament ('n:1'). What n is, where known, goes in description.
--     * Slot: subject_site Description: Where on the subject the interaction takes place: residues or positions as 'D184,D186' or '45-60', or a named site such as 'active site' or 'ATP-binding pocket'
--     * Slot: object_site Description: Where on the object the interaction takes place, in the same form as subject_site
--     * Slot: affinity_type Description: Which constant affinity reports: Kd, Ki, IC50, ...
--     * Slot: description Description: Free-text detail: the binding mode, the reference the expectation comes from, why an expected interaction was not seen
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: affinity_id Description: Binding affinity as a quantity with its unit (e.g., 12 nanomolar); affinity_type says which constant it is
-- # Class: ExperimentInstrumentAssociation Description: M:N link between ExperimentRun and Instrument
--     * Slot: id
--     * Slot: experiment_id Description: Reference to the experiment run
--     * Slot: instrument_id Description: Reference to the instrument
--     * Slot: role Description: Role of instrument in experiment
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: WorkflowExperimentAssociation Description: M:N link between WorkflowRun and source ExperimentRuns
--     * Slot: id
--     * Slot: workflow_id Description: Reference to the workflow run
--     * Slot: experiment_id Description: Reference to the source experiment run
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: WorkflowInputAssociation Description: Links input DataFiles to WorkflowRun
--     * Slot: id
--     * Slot: workflow_id Description: Reference to the workflow run
--     * Slot: file_id Description: Reference to the input data file
--     * Slot: input_type Description: Type of input for the workflow
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: WorkflowOutputAssociation Description: Links output DataFiles to WorkflowRun
--     * Slot: id
--     * Slot: workflow_id Description: Reference to the workflow run
--     * Slot: file_id Description: Reference to the output data file
--     * Slot: output_type Description: Type of output from the workflow
--     * Slot: conformational_state Description: Label of the conformational state or class this output describes, for a workflow that resolves more than one (e.g., 'state A', 'activated E2P', 'class 3'). Outputs of one run that share a label describe the same state, so a state's map, model and particle subset can be read together.
--     * Slot: number_of_particles Description: Number of particles assigned to the state or class this output describes. Set it only where the output is one of several per-state results; a single-state run records its count on WorkflowRun.number_of_particles.
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: StudyPersonAssociation Description: M:N link between Study and Person with role metadata. This is where authorship and responsibility for a body of work live - principal investigator, author, curator.
--     * Slot: id
--     * Slot: study_id Description: Reference to the study
--     * Slot: person_id Description: Reference to the person
--     * Slot: role Description: Capacity in which the person is attached to the study
--     * Slot: author_position Description: Position in the author list, where authorship order is meaningful. 1 is first author. Absent when the source does not state an order; do not invent one.
--     * Slot: corresponding Description: Whether this person is a corresponding author for the study
--     * Slot: primary_author Description: Whether the source names this person as one of the main contributors to the study
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: ExperimentPersonAssociation Description: M:N link between ExperimentRun and Person with role metadata - who actually collected the data, and who was the local contact.
--     * Slot: id
--     * Slot: experiment_id Description: Reference to the experiment run
--     * Slot: person_id Description: Reference to the person
--     * Slot: role Description: Capacity in which the person is attached to the experiment run
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: WorkflowPersonAssociation Description: M:N link between WorkflowRun and Person with role metadata - who ran the processing, and who made the judgement calls it required.
--     * Slot: id
--     * Slot: workflow_id Description: Reference to the workflow run
--     * Slot: person_id Description: Reference to the person
--     * Slot: role Description: Capacity in which the person is attached to the workflow run
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: SpatialAnnotationPersonAssociation Description: M:N link between SpatialAnnotation and Person with role metadata - who made the annotation. Annotations are often made by different people from those who collected the data.
--     * Slot: id
--     * Slot: annotation_id Description: Reference to the spatial annotation
--     * Slot: person_id Description: Reference to the person
--     * Slot: role Description: Capacity in which the person is attached to the annotation
--     * Slot: author_position Description: Position in the annotation's author list. 1 is first author. Absent when the source does not state an order; do not invent one.
--     * Slot: corresponding Description: Whether this person is a corresponding author for the annotation
--     * Slot: primary_author Description: Whether this person is one of the main people who made the annotation
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: AnnotationShapeFileAssociation Description: M:N link between AnnotationShape and the DataFile that holds its geometry. A shape can have several files with the same content, such as a mask as both MRC and OME-Zarr, and one mask file can serve several shapes under different labels.
--     * Slot: id
--     * Slot: shape_id Description: Reference to the annotation shape
--     * Slot: file_id Description: Reference to the data file
--     * Slot: mask_label Description: Voxel value that marks the annotated object, for a mask file that labels several kinds of object. Omit it for a mask of one kind.
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: AnnotationFileReconstructionAssociation Description: M:N link between an annotation's DataFile and the reconstruction whose coordinates it uses: a tomogram, or an alignment and voxel spacing that every tomogram made from them shares.
--     * Slot: id
--     * Slot: file_id Description: Reference to the annotation's data file
--     * Slot: tomogram_id Description: A tomogram the file's coordinates or voxels can be read against directly
--     * Slot: alignment_id Description: The alignment that sets the file's coordinate frame. Where tomogram_id is also given, it must be that tomogram's alignment.
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: voxel_spacing_id Description: Voxel spacing of the grid the file's coordinates or voxels are on, typically specified in Angstroms. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: StudyOrganizationAssociation Description: M:N link between Study and Organization with role metadata - the host institution, the collaborating institutions, and who funded the work.
--     * Slot: id
--     * Slot: study_id Description: Reference to the study
--     * Slot: organization_id Description: Reference to the organization
--     * Slot: role Description: Capacity in which the organization is attached to the study
--     * Slot: award_number Description: Grant or award number, where the organization is a funder. Distinct from Study.proposal_id, which is the facility's beamtime allocation rather than the funding that paid for the science.
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: PersonOrganizationAssociation Description: M:N link between Person and Organization with role metadata. An association table rather than a slot on Person because people hold several affiliations at once and move between them, and a dataset's provenance may need to say which affiliation applied at the time.
--     * Slot: id
--     * Slot: person_id Description: Reference to the person
--     * Slot: organization_id Description: Reference to the organization
--     * Slot: role Description: Nature of the person's attachment to the organization
--     * Slot: start_date Description: Date the affiliation began, where known
--     * Slot: end_date Description: Date the affiliation ended, where known and ended
--     * Slot: Dataset_id Description: Autocreated FK slot
-- # Class: Any
--     * Slot: id
-- # Abstract Class: AttributeValue Description: The value for any attribute of an entity. This object can hold both the un-normalized atomic value and the structured value.
--     * Slot: id
--     * Slot: raw_value Description: Unnormalized atomic string representation, suggested syntax {number} {unit}
--     * Slot: attribute_uid Description: The attribute being represented.
-- # Class: Attribute Description: A domain, measurement, attribute, property, or any descriptor for additional properties to be added to an entity. Where available, please use OBO Foundry ontologies or other controlled vocabularies for attributes; the label should be the term name from the ontology and the id should be the fully-qualified CURIE.
--     * Slot: uid
--     * Slot: id Description: A CURIE for the attribute, should one exist. Where available, please use OBO Foundry ontologies or other controlled vocabularies for labelling attributes; the id should be the term ID from the ontology.
--     * Slot: label Description: Text string to describe the attribute. Where available, please use OBO Foundry ontologies or other controlled vocabularies for labelling attributes; the label should be the term name from the ontology.
-- # Class: QuantityValue Description: A simple quantity value, representing a measurement with a numeric value and unit. This allows data providers to specify measurements in their preferred unit while enabling standardized interpretation. For example, a pixel size could be specified as 1.5 micrometers or 15 Angstroms, with the unit clearly specified.
--     * Slot: id
--     * Slot: maximum_numeric_value Description: The maximum value part, expressed as a number, of the quantity value when the value covers a range.
--     * Slot: minimum_numeric_value Description: The minimum value part, expressed as a number, of the quantity value when the value covers a range.
--     * Slot: numeric_value Description: The numerical value of the quantity. May be null if the value is unknown or not measured.
--     * Slot: unit Description: The unit of measurement (e.g., "Angstroms", "micrometers", "kilodaltons"). Should match the UCUM standard notation or Unit Ontology.
--     * Slot: unit_cv_id Description: The unit of the quantity, expressed as a CURIE from the Unit Ontology (e.g., UO:0000016 for micrometer).
--     * Slot: raw_value Description: Unnormalized atomic string representation, suggested syntax {number} {unit}
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: ProteinConstruct_id Description: Autocreated FK slot
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: SmallMolecule_id Description: Autocreated FK slot
--     * Slot: SampleComponent_id Description: Autocreated FK slot
--     * Slot: SamplePreparation_id Description: Autocreated FK slot
--     * Slot: Instrument_id Description: Autocreated FK slot
--     * Slot: CryoEMInstrument_id Description: Autocreated FK slot
--     * Slot: XRayInstrument_id Description: Autocreated FK slot
--     * Slot: SANSInstrument_id Description: Autocreated FK slot
--     * Slot: NMRInstrument_id Description: Autocreated FK slot
--     * Slot: SAXSInstrument_id Description: Autocreated FK slot
--     * Slot: BeamlineInstrument_id Description: Autocreated FK slot
--     * Slot: ExperimentRun_id Description: Autocreated FK slot
--     * Slot: WorkflowRun_id Description: Autocreated FK slot
--     * Slot: TiltSeries_id Description: Autocreated FK slot
--     * Slot: TiltSeriesAlignment_id Description: Autocreated FK slot
--     * Slot: Tomogram_id Description: Autocreated FK slot
--     * Slot: SpatialAnnotation_id Description: Autocreated FK slot
--     * Slot: ResolutionShell_id Description: Autocreated FK slot
--     * Slot: attribute_uid Description: The attribute being represented.
-- # Class: TextValue Description: A value described using a text string, optionally with a controlled vocabulary ID.
--     * Slot: id
--     * Slot: value Description: The text value
--     * Slot: value_cv_id Description: For values in a controlled vocabulary, the CV ID for the value.
--     * Slot: raw_value Description: Unnormalized atomic string representation, suggested syntax {number} {unit}
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: ProteinConstruct_id Description: Autocreated FK slot
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: SmallMolecule_id Description: Autocreated FK slot
--     * Slot: SampleComponent_id Description: Autocreated FK slot
--     * Slot: SamplePreparation_id Description: Autocreated FK slot
--     * Slot: Instrument_id Description: Autocreated FK slot
--     * Slot: CryoEMInstrument_id Description: Autocreated FK slot
--     * Slot: XRayInstrument_id Description: Autocreated FK slot
--     * Slot: SANSInstrument_id Description: Autocreated FK slot
--     * Slot: NMRInstrument_id Description: Autocreated FK slot
--     * Slot: SAXSInstrument_id Description: Autocreated FK slot
--     * Slot: BeamlineInstrument_id Description: Autocreated FK slot
--     * Slot: ExperimentRun_id Description: Autocreated FK slot
--     * Slot: WorkflowRun_id Description: Autocreated FK slot
--     * Slot: TiltSeries_id Description: Autocreated FK slot
--     * Slot: TiltSeriesAlignment_id Description: Autocreated FK slot
--     * Slot: Tomogram_id Description: Autocreated FK slot
--     * Slot: SpatialAnnotation_id Description: Autocreated FK slot
--     * Slot: attribute_uid Description: The attribute being represented.
-- # Class: DateTimeValue Description: A date or date and time value.
--     * Slot: id
--     * Slot: value Description: The date or date/time value, expressed in ISO 8601-compatible form. Dates should be expressed as YYYY-MM-DD; times should be expressed as HH:MM:SS with optional milliseconds and an indication of the timezone.
--     * Slot: raw_value Description: Unnormalized atomic string representation, suggested syntax {number} {unit}
--     * Slot: attribute_uid Description: The attribute being represented.
-- # Class: ProteinAnnotation Description: Base class for all protein-related functional and structural annotations
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
-- # Class: FunctionalSite Description: Functional sites including catalytic, binding, and regulatory sites
--     * Slot: site_type Description: Type of functional site
--     * Slot: site_name Description: Common name for this site
--     * Slot: conservation_score Description: Evolutionary conservation score (range: 0-1)
--     * Slot: functional_importance Description: Description of functional importance
--     * Slot: ec_number Description: Enzyme Commission number for catalytic sites
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: parent_protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: StructuralFeature Description: Structural features and properties of protein regions
--     * Slot: feature_type Description: Type of structural feature
--     * Slot: secondary_structure Description: Secondary structure assignment
--     * Slot: solvent_accessibility Description: Relative solvent accessible surface area (range: 0-1)
--     * Slot: backbone_flexibility Description: B-factor or flexibility measure
--     * Slot: disorder_probability Description: Probability of disorder (range: 0-1)
--     * Slot: conformational_state Description: Conformational state descriptor
--     * Slot: structural_motif Description: Known structural motif
--     * Slot: domain_assignment Description: Domain database assignment (CATH, SCOP, Pfam)
--     * Slot: domain_id Description: Domain identifier from domain database
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: parent_protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: LigandInteraction Description: Small molecule/ligand interactions with proteins
--     * Slot: id
--     * Slot: ligand_id Description: Ligand identifier (ChEMBL, ChEBI, PubChem)
--     * Slot: ligand_name Description: Common name of the ligand
--     * Slot: ligand_smiles Description: SMILES representation of the ligand
--     * Slot: binding_affinity Description: Binding affinity value
--     * Slot: binding_affinity_type Description: Type of binding measurement (Kd, Ki, IC50)
--     * Slot: binding_affinity_unit Description: Unit of binding affinity
--     * Slot: interaction_type Description: Type of interaction
--     * Slot: is_cofactor Description: Whether the ligand is a cofactor
--     * Slot: is_drug_like Description: Whether the ligand has drug-like properties
--     * Slot: druggability_score Description: Druggability score of the binding site (range: 0-1)
--     * Slot: interaction_distance Description: Distance criteria for interaction (Angstroms)
--     * Slot: description
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: FunctionalSite_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: ProteinProteinInteraction Description: Protein-protein interactions and interfaces
--     * Slot: partner_protein_id Description: UniProt ID of interacting partner
--     * Slot: partner_chain_id Description: Chain ID of interacting partner
--     * Slot: interface_area Description: Buried surface area at interface (Ų)
--     * Slot: binding_energy Description: Calculated binding energy (kcal/mol)
--     * Slot: dissociation_constant Description: Experimental Kd if available
--     * Slot: complex_stability Description: Stability assessment of the complex
--     * Slot: biological_assembly Description: Whether this represents a biological assembly
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: parent_protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: MutationEffect Description: Effects of mutations and variants on protein structure and function
--     * Slot: mutation Description: Mutation in standard notation (e.g., 'A123V')
--     * Slot: mutation_type Description: Type of mutation
--     * Slot: effect_on_stability Description: Effect on protein stability
--     * Slot: delta_delta_g Description: Change in folding free energy (kcal/mol)
--     * Slot: effect_on_function Description: Effect on protein function
--     * Slot: functional_impact_description Description: Description of functional impact
--     * Slot: disease_association Description: Associated disease or phenotype
--     * Slot: omim_id Description: OMIM database identifier
--     * Slot: clinical_significance Description: Clinical significance
--     * Slot: allele_frequency Description: Population allele frequency (range: 0-1)
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: parent_protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: BiophysicalProperty Description: Measured or calculated biophysical properties
--     * Slot: id
--     * Slot: property_type Description: Type of biophysical property
--     * Slot: value Description: Numerical value of the property
--     * Slot: unit Description: Unit of measurement
--     * Slot: error Description: Experimental error or uncertainty
--     * Slot: experimental_method Description: Method used for measurement
--     * Slot: description
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: ConformationalEnsemble Description: Ensemble of conformational states for a protein
--     * Slot: protein_id Description: UniProt accession
--     * Slot: clustering_method Description: Method used for conformational clustering
--     * Slot: rmsd_threshold Description: RMSD threshold for clustering (Angstroms)
--     * Slot: transition_pathways Description: Description of transition pathways between states
--     * Slot: energy_landscape Description: Description of the energy landscape
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
-- # Class: ConformationalState Description: Individual conformational state
--     * Slot: id
--     * Slot: state_id Description: Identifier for this state
--     * Slot: state_name Description: Descriptive name (e.g., 'open', 'closed')
--     * Slot: population Description: Relative population of this state (range: 0-1)
--     * Slot: free_energy Description: Relative free energy (kcal/mol)
--     * Slot: rmsd_from_reference Description: RMSD from reference structure
--     * Slot: description
--     * Slot: ConformationalEnsemble_id Description: Autocreated FK slot
-- # Class: PostTranslationalModification Description: Post-translational modifications observed or predicted
--     * Slot: modification_type Description: Type of PTM
--     * Slot: modified_residue Description: Residue that is modified
--     * Slot: modification_group Description: Chemical group added (e.g., 'phosphate', 'methyl')
--     * Slot: mass_shift Description: Mass change due to modification (Da)
--     * Slot: functional_effect Description: Known functional effect of this PTM
--     * Slot: regulatory_role Description: Role in regulation
--     * Slot: enzyme Description: Enzyme responsible for modification
--     * Slot: removal_enzyme Description: Enzyme that removes modification
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: parent_protein_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: DatabaseCrossReference Description: Cross-references to external databases
--     * Slot: id
--     * Slot: database_name Description: Name of the external database
--     * Slot: database_id Description: Identifier in the external database
--     * Slot: database_url Description: URL to the database entry
--     * Slot: last_updated Description: Date of last update
--     * Slot: description
--     * Slot: Study_id Description: Autocreated FK slot
--     * Slot: Sample_id Description: Autocreated FK slot
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: SmallMolecule_id Description: Autocreated FK slot
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
-- # Class: EvolutionaryConservation Description: Evolutionary conservation information
--     * Slot: conservation_score Description: Overall conservation score (range: 0-1)
--     * Slot: conservation_method Description: Method used for conservation analysis
--     * Slot: alignment_depth Description: Number of sequences in alignment
--     * Slot: taxonomic_range Description: Taxonomic range of conservation
--     * Slot: protein_id Description: UniProt accession of the annotated protein, preferably as a Bioregistry CURIE (uniprot:P69905) matching Protein.uniprot_id. A bare accession (P69905) is accepted for data recorded before the CURIE form was adopted.
--     * Slot: pdb_entry Description: PDB identifier
--     * Slot: chain_id Description: Chain identifier in the PDB structure
--     * Slot: residue_range Description: Range of residues (e.g., '1-100', '25,27,30-35')
--     * Slot: confidence_score Description: Confidence score for the annotation (range: 0-1)
--     * Slot: evidence_type Description: Type of evidence supporting this annotation
--     * Slot: evidence_code Description: Evidence and Conclusion Ontology (ECO) code
--     * Slot: source_database Description: Source database or resource that provided this annotation
--     * Slot: annotation_method Description: Computational or experimental method used
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
-- # Class: AggregatedProteinView Description: Aggregated view of all structural and functional data for a protein
--     * Slot: uniprot_id Description: UniProt accession
--     * Slot: protein_name Description: Protein name
--     * Slot: organism Description: Source organism
--     * Slot: organism_id Description: NCBI taxonomy ID
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: conformational_ensemble_id Description: Conformational ensemble data
--     * Slot: evolutionary_conservation_id Description: Conservation analysis
-- # Class: MeasurementConditions Description: Conditions under which biophysical measurements were made
--     * Slot: id Description: Globally unique identifier as an IRI or CURIE for machine processing and external references. Used for linking data across systems and semantic web integration.
--     * Slot: title Description: A human-readable name or title for this entity
--     * Slot: description Description: A detailed textual description of this entity
--     * Slot: BiophysicalProperty_id Description: Autocreated FK slot
--     * Slot: buffer_composition_id Description: Composition of the buffer used
--     * Slot: ph_id Description: pH value of the solution during measurement (range: 0-14), typically expressed in pH units. Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: ionic_strength_id Description: Ionic strength, typically specified in molar (mol/L). Data providers may specify alternative units by including the unit in the QuantityValue.
--     * Slot: temperature_id Description: Temperature during measurement, typically specified in Kelvin. Data providers may specify alternative units by including the unit in the QuantityValue.
-- # Class: Dataset_keywords
--     * Slot: Dataset_id Description: Autocreated FK slot
--     * Slot: keywords Description: Keywords or tags describing the dataset for search and categorization
-- # Class: Study_keywords
--     * Slot: Study_id Description: Autocreated FK slot
--     * Slot: keywords Description: Keywords or tags describing the study for search and categorization
-- # Class: Publication_authors
--     * Slot: Publication_id Description: Autocreated FK slot
--     * Slot: authors Description: Author names in publication order, as the source writes them ('Liu, H.')
-- # Class: Protein_ec_numbers
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: ec_numbers Description: Enzyme Commission numbers, where the protein is an enzyme (e.g., 1.1.1.1)
-- # Class: Protein_go_terms
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: go_terms Description: Gene Ontology annotations as CURIEs (e.g., GO:0005344 for oxygen carrier activity)
-- # Class: Protein_pdb_entries
--     * Slot: Protein_id Description: Autocreated FK slot
--     * Slot: pdb_entries Description: PDB entries containing this protein, as CURIEs (e.g., pdb:1HHO)
-- # Class: NucleicAcid_rfam_families
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: rfam_families Description: Rfam families the RNA belongs to, as CURIEs (rfam:RF00005 for tRNA)
-- # Class: NucleicAcid_go_terms
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: go_terms Description: Gene Ontology annotations as CURIEs (e.g., GO:0030533 for triplet codon-amino acid adaptor activity)
-- # Class: NucleicAcid_pdb_entries
--     * Slot: NucleicAcid_id Description: Autocreated FK slot
--     * Slot: pdb_entries Description: PDB entries containing this nucleic acid, as CURIEs (e.g., pdb:1AAY)
-- # Class: SamplePreparation_protocol_references
--     * Slot: SamplePreparation_id Description: Autocreated FK slot
--     * Slot: protocol_references Description: Where the protocol this preparation followed is published or hosted, as a DOI CURIE (doi:10.17504/protocols.io.n2bvj3dexlk5/v1 for a protocols.io protocol, doi:10.1038/nprot.2007.452 for a methods paper) or a URL (a lab wiki page, a facility SOP). protocol_description says what was done; this says where the authoritative version lives.
-- # Class: SamplePreparation_purification_steps
--     * Slot: SamplePreparation_id Description: Autocreated FK slot
--     * Slot: purification_steps Description: Ordered list of purification steps performed
-- # Class: BeamlineInstrument_techniques_supported
--     * Slot: BeamlineInstrument_id Description: Autocreated FK slot
--     * Slot: techniques_supported Description: Experimental techniques available at this beamline
-- # Class: WorkflowRun_output_files
--     * Slot: WorkflowRun_id Description: Autocreated FK slot
--     * Slot: output_files_id Description: Output files generated
-- # Class: TiltSeriesAlignment_file_ids
--     * Slot: TiltSeriesAlignment_id Description: Autocreated FK slot
--     * Slot: file_ids_id Description: Files holding the alignment, such as IMOD .xf and .tlt or an AreTomo .aln
-- # Class: FTIRImage_molecular_signatures
--     * Slot: FTIRImage_id Description: Autocreated FK slot
--     * Slot: molecular_signatures Description: Identified molecular signatures or peaks
-- # Class: OpticalImage_color_channels
--     * Slot: OpticalImage_id Description: Autocreated FK slot
--     * Slot: color_channels Description: Color channels present (e.g., RGB, grayscale)
-- # Class: XRFImage_elements_measured
--     * Slot: XRFImage_id Description: Autocreated FK slot
--     * Slot: elements_measured Description: Elements detected and measured
-- # Class: MolecularComposition_sequences
--     * Slot: MolecularComposition_id Description: Autocreated FK slot
--     * Slot: sequences Description: Amino acid or nucleotide sequences
-- # Class: MolecularComposition_modifications
--     * Slot: MolecularComposition_id Description: Autocreated FK slot
--     * Slot: modifications Description: Post-translational modifications or chemical modifications
-- # Class: MolecularComposition_ligands
--     * Slot: MolecularComposition_id Description: Autocreated FK slot
--     * Slot: ligands Description: Bound ligands or cofactors, as free text. The structured form is SampleComponent.
-- # Class: BufferComposition_components
--     * Slot: BufferComposition_id Description: Autocreated FK slot
--     * Slot: components Description: Buffer components and their concentrations
-- # Class: BufferComposition_additives
--     * Slot: BufferComposition_id Description: Autocreated FK slot
--     * Slot: additives Description: Additional additives in the buffer
-- # Class: MDSimulationParameters_ion_species
--     * Slot: MDSimulationParameters_id Description: Autocreated FK slot
--     * Slot: ion_species Description: Ion species added (e.g., Na+, Cl-, K+, Mg2+)
-- # Class: SampleProteinAssociation_chain_ids
--     * Slot: SampleProteinAssociation_id Description: Autocreated FK slot
--     * Slot: chain_ids Description: Chain identifiers this protein occupies in the deposited structure, where the sample is a PDB entity
-- # Class: SampleProteinAssociation_modifications
--     * Slot: SampleProteinAssociation_id Description: Autocreated FK slot
--     * Slot: modifications Description: Modifications carried by this protein in this sample: tags left on, mutations, labels, post-translational modifications
-- # Class: SampleNucleicAcidAssociation_chain_ids
--     * Slot: SampleNucleicAcidAssociation_id Description: Autocreated FK slot
--     * Slot: chain_ids Description: Chain identifiers this strand occupies in the deposited structure, where the sample is a PDB entity
-- # Class: SampleNucleicAcidAssociation_modifications
--     * Slot: SampleNucleicAcidAssociation_id Description: Autocreated FK slot
--     * Slot: modifications Description: Modifications carried by this strand in this sample: fluorophore or biotin labels, 2'-O-methyl groups, phosphorothioate linkages, a 5' triphosphate left on, methylated bases. One modification per entry, its position or extent first where it has one, then the chemistry: "5' 6-FAM", "3' biotin", "2'-O-methyl at 1-3", "phosphorothioate at 1-2,21-22", "m6A at 15", "5' triphosphate". A modification with no position is named alone: "phosphorothioate backbone".
-- # Class: SampleComponentInteraction_evidence
--     * Slot: SampleComponentInteraction_id Description: Autocreated FK slot
--     * Slot: evidence Description: Kind of evidence for the interaction
-- # Class: ProteinAnnotation_publication_ids
--     * Slot: ProteinAnnotation_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: FunctionalSite_residues
--     * Slot: FunctionalSite_id Description: Autocreated FK slot
--     * Slot: residues Description: List of residues forming the functional site. Each should be specified as a string (e.g., "45", "120A").
-- # Class: FunctionalSite_go_terms
--     * Slot: FunctionalSite_id Description: Autocreated FK slot
--     * Slot: go_terms Description: Associated Gene Ontology terms
-- # Class: FunctionalSite_publication_ids
--     * Slot: FunctionalSite_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: StructuralFeature_publication_ids
--     * Slot: StructuralFeature_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: LigandInteraction_binding_site_residues
--     * Slot: LigandInteraction_id Description: Autocreated FK slot
--     * Slot: binding_site_residues Description: Residues involved in ligand binding
-- # Class: ProteinProteinInteraction_interface_residues
--     * Slot: ProteinProteinInteraction_id Description: Autocreated FK slot
--     * Slot: interface_residues Description: Residues at the interaction interface
-- # Class: ProteinProteinInteraction_partner_interface_residues
--     * Slot: ProteinProteinInteraction_id Description: Autocreated FK slot
--     * Slot: partner_interface_residues Description: Partner residues at the interaction interface
-- # Class: ProteinProteinInteraction_interaction_evidence
--     * Slot: ProteinProteinInteraction_id Description: Autocreated FK slot
--     * Slot: interaction_evidence Description: Evidence for this interaction
-- # Class: ProteinProteinInteraction_publication_ids
--     * Slot: ProteinProteinInteraction_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: MutationEffect_publication_ids
--     * Slot: MutationEffect_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: ConformationalEnsemble_principal_motions
--     * Slot: ConformationalEnsemble_id Description: Autocreated FK slot
--     * Slot: principal_motions Description: Description of principal motions
-- # Class: ConformationalState_pdb_entries
--     * Slot: ConformationalState_id Description: Autocreated FK slot
--     * Slot: pdb_entries Description: PDB entries representing this state
-- # Class: ConformationalState_characteristic_features
--     * Slot: ConformationalState_id Description: Autocreated FK slot
--     * Slot: characteristic_features Description: Key features of this conformation
-- # Class: PostTranslationalModification_publication_ids
--     * Slot: PostTranslationalModification_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: EvolutionaryConservation_conserved_residues
--     * Slot: EvolutionaryConservation_id Description: Autocreated FK slot
--     * Slot: conserved_residues Description: Highly conserved residues
-- # Class: EvolutionaryConservation_variable_residues
--     * Slot: EvolutionaryConservation_id Description: Autocreated FK slot
--     * Slot: variable_residues Description: Highly variable residues
-- # Class: EvolutionaryConservation_coevolved_residues
--     * Slot: EvolutionaryConservation_id Description: Autocreated FK slot
--     * Slot: coevolved_residues Description: Pairs of coevolved residues
-- # Class: EvolutionaryConservation_publication_ids
--     * Slot: EvolutionaryConservation_id Description: Autocreated FK slot
--     * Slot: publication_ids Description: IDs of one or more publications supporting this annotation. Use PubMed IDs in the format 'PMID:XXXXXXX' or DOIs with 'DOI:' prefix.
-- # Class: AggregatedProteinView_pdb_entries
--     * Slot: AggregatedProteinView_id Description: Autocreated FK slot
--     * Slot: pdb_entries Description: All PDB entries for this protein

CREATE TABLE "NamedThing" (
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_NamedThing_id" ON "NamedThing" (id);
CREATE TABLE "AttributeGroup" (
	id INTEGER NOT NULL,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_AttributeGroup_id" ON "AttributeGroup" (id);
CREATE TABLE "Dataset" (
	deposition_date TEXT,
	release_date TEXT,
	last_revision_date TEXT,
	revision TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_Dataset_id" ON "Dataset" (id);
CREATE TABLE "Sample" (
	sample_code TEXT NOT NULL,
	sample_type VARCHAR(16) NOT NULL,
	preparation_method TEXT,
	organism TEXT,
	anatomy TEXT,
	cell_type TEXT,
	strain_or_cell_line TEXT,
	cellular_component TEXT,
	development_stage TEXT,
	condition TEXT,
	parent_sample_id TEXT,
	quality_metrics TEXT,
	protein_name TEXT,
	construct TEXT,
	tag TEXT,
	mutations TEXT,
	expression_system TEXT,
	ligand TEXT,
	oligomeric_state TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	molecular_composition_id INTEGER,
	molecular_weight_id INTEGER,
	concentration_id INTEGER,
	buffer_composition_id INTEGER,
	storage_conditions_id INTEGER,
	purity_percentage_id INTEGER,
	evolutionary_conservation_id TEXT,
	conformational_ensemble_id TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(organism) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(anatomy) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(cell_type) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(strain_or_cell_line) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(cellular_component) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(development_stage) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(condition) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(parent_sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(molecular_composition_id) REFERENCES "MolecularComposition" (id),
	FOREIGN KEY(molecular_weight_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(concentration_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(buffer_composition_id) REFERENCES "BufferComposition" (id),
	FOREIGN KEY(storage_conditions_id) REFERENCES "StorageConditions" (id),
	FOREIGN KEY(purity_percentage_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(evolutionary_conservation_id) REFERENCES "EvolutionaryConservation" (id),
	FOREIGN KEY(conformational_ensemble_id) REFERENCES "ConformationalEnsemble" (id)
);CREATE INDEX "ix_Sample_id" ON "Sample" (id);
CREATE TABLE "Protein" (
	uniprot_id TEXT,
	protein_name TEXT,
	gene_name TEXT,
	organism TEXT,
	organism_name TEXT,
	amino_acid_sequence TEXT,
	sequence_length INTEGER,
	function_description TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	molecular_weight_theoretical_id INTEGER,
	evolutionary_conservation_id TEXT,
	conformational_ensemble_id TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(organism) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(molecular_weight_theoretical_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(evolutionary_conservation_id) REFERENCES "EvolutionaryConservation" (id),
	FOREIGN KEY(conformational_ensemble_id) REFERENCES "ConformationalEnsemble" (id)
);CREATE INDEX "ix_Protein_id" ON "Protein" (id);
CREATE TABLE "ProteinConstruct" (
	construct_id TEXT NOT NULL,
	protein_id TEXT,
	uniprot_id TEXT,
	gene_name TEXT,
	ncbi_taxid TEXT,
	construct_description TEXT,
	gene_synthesis_provider TEXT,
	codon_optimization_organism TEXT,
	vector_backbone TEXT,
	vector_name TEXT,
	promoter TEXT,
	tag_nterm TEXT,
	tag_cterm TEXT,
	cleavage_site TEXT,
	signal_peptide TEXT,
	selectable_marker TEXT,
	cloning_method TEXT,
	insert_boundaries TEXT,
	sequence_file_path TEXT,
	sequence_verified_by TEXT,
	verification_notes TEXT,
	amino_acid_sequence TEXT,
	mutations TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	sequence_length_aa_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(sequence_length_aa_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ProteinConstruct_id" ON "ProteinConstruct" (id);
CREATE TABLE "NucleicAcid" (
	nucleic_acid_type VARCHAR(20) NOT NULL,
	nucleic_acid_name TEXT,
	rnacentral_id TEXT,
	sequence_accession TEXT,
	gene_name TEXT,
	organism TEXT,
	organism_name TEXT,
	nucleotide_sequence TEXT,
	sequence_length INTEGER,
	function_description TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	molecular_weight_theoretical_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(organism) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(molecular_weight_theoretical_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_NucleicAcid_id" ON "NucleicAcid" (id);
CREATE TABLE "SmallMolecule" (
	small_molecule_name TEXT,
	chebi_id TEXT,
	pdb_ligand_id TEXT,
	chemical_class VARCHAR(12),
	molecular_formula TEXT,
	smiles TEXT,
	inchi TEXT,
	inchikey TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	molecular_weight_theoretical_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(molecular_weight_theoretical_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SmallMolecule_id" ON "SmallMolecule" (id);
CREATE TABLE "SampleComponent" (
	sample_id TEXT NOT NULL,
	component_type VARCHAR(16) NOT NULL,
	protein_id TEXT,
	nucleic_acid_id TEXT,
	small_molecule_id TEXT,
	ontology_term TEXT,
	role VARCHAR(15),
	copy_number INTEGER,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	concentration_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY(protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY(nucleic_acid_id) REFERENCES "NucleicAcid" (id),
	FOREIGN KEY(small_molecule_id) REFERENCES "SmallMolecule" (id),
	FOREIGN KEY(ontology_term) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(concentration_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SampleComponent_id" ON "SampleComponent" (id);
CREATE TABLE "SamplePreparation" (
	preparation_type VARCHAR(20) NOT NULL,
	sample_id TEXT NOT NULL,
	preparation_date TEXT,
	operator_id TEXT,
	protocol_description TEXT,
	expression_system VARCHAR(9),
	host_strain_or_cell_line TEXT,
	medium TEXT,
	antibiotic_selection TEXT,
	induction_agent TEXT,
	inducer_concentration TEXT,
	harvest_timepoint TEXT,
	lysis_method TEXT,
	protease_inhibitors TEXT,
	affinity_type TEXT,
	affinity_column TEXT,
	lysis_buffer TEXT,
	wash_buffer TEXT,
	elution_buffer TEXT,
	tag_removal BOOLEAN,
	protease TEXT,
	protease_ratio TEXT,
	second_affinity_reverse TEXT,
	iex_column TEXT,
	hic_column TEXT,
	sec_column TEXT,
	sec_buffer TEXT,
	concentration_method TEXT,
	final_buffer TEXT,
	aggregation_assessment TEXT,
	aliquoting TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	culture_volume_l_id INTEGER,
	growth_temperature_c_id INTEGER,
	induction_temperature_c_id INTEGER,
	induction_time_h_id INTEGER,
	od600_at_induction_id INTEGER,
	cleavage_time_h_id INTEGER,
	cleavage_temperature_c_id INTEGER,
	final_concentration_mg_per_ml_id INTEGER,
	yield_mg_id INTEGER,
	purity_by_sds_page_percent_id INTEGER,
	cryoem_preparation_id INTEGER,
	xray_preparation_id INTEGER,
	saxs_preparation_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(culture_volume_l_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(growth_temperature_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(induction_temperature_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(induction_time_h_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(od600_at_induction_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cleavage_time_h_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cleavage_temperature_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(final_concentration_mg_per_ml_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(yield_mg_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(purity_by_sds_page_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cryoem_preparation_id) REFERENCES "CryoEMPreparation" (id),
	FOREIGN KEY(xray_preparation_id) REFERENCES "XRayPreparation" (id),
	FOREIGN KEY(saxs_preparation_id) REFERENCES "SAXSPreparation" (id)
);CREATE INDEX "ix_SamplePreparation_id" ON "SamplePreparation" (id);
CREATE TABLE "CryoEMInstrument" (
	cs_corrector BOOLEAN,
	phase_plate BOOLEAN,
	detector_technology VARCHAR(24),
	detector_manufacturer TEXT,
	detector_model TEXT,
	detector_mode VARCHAR(26),
	detector_position TEXT,
	detector_dimensions TEXT,
	phase_plate_type TEXT,
	energy_filter_present BOOLEAN,
	energy_filter_make TEXT,
	energy_filter_model TEXT,
	microscope_software TEXT,
	microscope_software_version TEXT,
	imaging_mode VARCHAR(5),
	electron_source TEXT,
	illumination_mode TEXT,
	specimen_holder_model TEXT,
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	accelerating_voltage_id INTEGER,
	pixel_size_physical_um_id INTEGER,
	autoloader_capacity_id INTEGER,
	cs_id INTEGER,
	c2_aperture_id INTEGER,
	objective_aperture_id INTEGER,
	energy_filter_slit_width_id INTEGER,
	pixel_size_physical_id INTEGER,
	spotsize_id INTEGER,
	gunlens_id INTEGER,
	tem_beam_diameter_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(accelerating_voltage_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_physical_um_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(autoloader_capacity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cs_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(c2_aperture_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(objective_aperture_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_filter_slit_width_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_physical_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(spotsize_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(gunlens_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tem_beam_diameter_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_CryoEMInstrument_id" ON "CryoEMInstrument" (id);
CREATE TABLE "XRayInstrument" (
	source_type VARCHAR(14),
	detector_technology VARCHAR(24),
	detector_manufacturer TEXT,
	detector_model TEXT,
	monochromator_type TEXT,
	goniometer_type TEXT,
	crystal_cooling_capability BOOLEAN,
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	energy_min_id INTEGER,
	energy_max_id INTEGER,
	beam_size_min_id INTEGER,
	beam_size_max_id INTEGER,
	flux_density_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(energy_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_size_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_size_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_density_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_XRayInstrument_id" ON "XRayInstrument" (id);
CREATE TABLE "SANSSource" (
	id INTEGER NOT NULL,
	source_type TEXT,
	source_description TEXT,
	wavelength_selection_method TEXT,
	description TEXT,
	wavelength_id INTEGER,
	wavelength_spread_id INTEGER,
	energy_id INTEGER,
	flux_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(wavelength_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wavelength_spread_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SANSSource_id" ON "SANSSource" (id);
CREATE TABLE "SANSConfiguration" (
	id INTEGER NOT NULL,
	number_of_guides INTEGER,
	attenuator TEXT,
	description TEXT,
	q_min_id INTEGER,
	q_max_id INTEGER,
	source_aperature_diameter_id INTEGER,
	sample_aperature_diameter_id INTEGER,
	siwindow_to_main_distance_id INTEGER,
	sample_ap_to_si_distance_id INTEGER,
	sample_ap_to_main_distance_id INTEGER,
	sample_ap_to_sample_distance_id INTEGER,
	source_ap_to_siwindow_distance_id INTEGER,
	source_ap_to_sample_ap_distance_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(q_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(q_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(source_aperature_diameter_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_aperature_diameter_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(siwindow_to_main_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_ap_to_si_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_ap_to_main_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_ap_to_sample_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(source_ap_to_siwindow_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(source_ap_to_sample_ap_distance_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SANSConfiguration_id" ON "SANSConfiguration" (id);
CREATE TABLE "SANSInstrument" (
	technique VARCHAR(29),
	environment TEXT,
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	q_range_min_id INTEGER,
	q_range_max_id INTEGER,
	source_id INTEGER,
	configuration_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(q_range_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(q_range_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(source_id) REFERENCES "SANSSource" (id),
	FOREIGN KEY(configuration_id) REFERENCES "SANSConfiguration" (id)
);CREATE INDEX "ix_SANSInstrument_id" ON "SANSInstrument" (id);
CREATE TABLE "NMRInstrument" (
	spectrometer_type TEXT,
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	field_strength_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(field_strength_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_NMRInstrument_id" ON "NMRInstrument" (id);
CREATE TABLE "SAXSInstrument" (
	temperature_control_range TEXT,
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	q_range_min_id INTEGER,
	q_range_max_id INTEGER,
	detector_distance_min_id INTEGER,
	detector_distance_max_id INTEGER,
	sample_changer_capacity_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(q_range_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(q_range_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(detector_distance_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(detector_distance_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_changer_capacity_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SAXSInstrument_id" ON "SAXSInstrument" (id);
CREATE TABLE "BeamlineInstrument" (
	source_type VARCHAR(14),
	mail_in_service BOOLEAN,
	website TEXT,
	lims_system VARCHAR(13),
	daq_system VARCHAR(10),
	control_system VARCHAR(7),
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	energy_min_id INTEGER,
	energy_max_id INTEGER,
	q_range_min_id INTEGER,
	q_range_max_id INTEGER,
	sample_changer_capacity_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY(energy_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(q_range_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(q_range_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_changer_capacity_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_BeamlineInstrument_id" ON "BeamlineInstrument" (id);
CREATE TABLE "ExperimentRun" (
	experiment_code TEXT NOT NULL,
	experiment_date TEXT,
	operator_id TEXT,
	technique VARCHAR(29) NOT NULL,
	experimental_method VARCHAR(24),
	raw_data_location TEXT,
	processing_status VARCHAR(13),
	daq_system VARCHAR(10),
	phase_plate_used BOOLEAN,
	tilting_scheme VARCHAR(14),
	autoloader_slot TEXT,
	acquisition_software TEXT,
	acquisition_software_version TEXT,
	detector TEXT,
	synchrotron_mode TEXT,
	start_time TEXT,
	end_time TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	experimental_conditions_id INTEGER,
	data_collection_strategy_id INTEGER,
	quality_metrics_id INTEGER,
	accelerating_voltage_id INTEGER,
	cs_id INTEGER,
	magnification_id INTEGER,
	nominal_pixel_size_id INTEGER,
	calibrated_pixel_size_id INTEGER,
	camera_binning_id INTEGER,
	exposure_time_per_frame_id INTEGER,
	frames_per_movie_id INTEGER,
	total_exposure_time_id INTEGER,
	total_dose_id INTEGER,
	dose_rate_id INTEGER,
	spot_size_id INTEGER,
	c2_aperture_id INTEGER,
	beam_diameter_id INTEGER,
	energy_filter_slit_width_id INTEGER,
	defocus_target_id INTEGER,
	defocus_range_min_id INTEGER,
	defocus_range_max_id INTEGER,
	defocus_range_increment_id INTEGER,
	astigmatism_target_id INTEGER,
	coma_id INTEGER,
	stage_tilt_id INTEGER,
	tilt_angle_min_id INTEGER,
	tilt_angle_max_id INTEGER,
	tilt_angle_increment_id INTEGER,
	tilt_axis_angle_id INTEGER,
	number_of_tilt_images_id INTEGER,
	dose_per_tilt_id INTEGER,
	dual_tilt_axis_rotation_id INTEGER,
	fiducial_size_id INTEGER,
	rotation_rate_id INTEGER,
	camera_length_id INTEGER,
	frames_per_second_id INTEGER,
	shots_per_hole_id INTEGER,
	holes_per_group_id INTEGER,
	wavelength_id INTEGER,
	energy_id INTEGER,
	oscillation_angle_id INTEGER,
	start_angle_id INTEGER,
	sweep_start_id INTEGER,
	sweep_end_id INTEGER,
	number_of_images_id INTEGER,
	beam_center_x_id INTEGER,
	beam_center_y_id INTEGER,
	beam_center_pixels_id INTEGER,
	detector_distance_id INTEGER,
	pixel_size_x_id INTEGER,
	pixel_size_y_id INTEGER,
	total_rotation_id INTEGER,
	transmission_id INTEGER,
	flux_id INTEGER,
	flux_end_id INTEGER,
	slit_gap_horizontal_id INTEGER,
	slit_gap_vertical_id INTEGER,
	undulator_gap_id INTEGER,
	exposure_time_id INTEGER,
	resolution_id INTEGER,
	resolution_at_corner_id INTEGER,
	ispyb_data_collection_id_id INTEGER,
	ispyb_session_id_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(experimental_conditions_id) REFERENCES "ExperimentalConditions" (id),
	FOREIGN KEY(data_collection_strategy_id) REFERENCES "DataCollectionStrategy" (id),
	FOREIGN KEY(quality_metrics_id) REFERENCES "QualityMetrics" (id),
	FOREIGN KEY(accelerating_voltage_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cs_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(magnification_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(nominal_pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(calibrated_pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(camera_binning_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_per_frame_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(frames_per_movie_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_rate_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(spot_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(c2_aperture_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_diameter_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_filter_slit_width_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_target_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_range_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_range_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_range_increment_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_target_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(coma_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(stage_tilt_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_increment_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_axis_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(number_of_tilt_images_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_per_tilt_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dual_tilt_axis_rotation_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(fiducial_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rotation_rate_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(camera_length_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(frames_per_second_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(shots_per_hole_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(holes_per_group_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wavelength_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(oscillation_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(start_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sweep_start_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sweep_end_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(number_of_images_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_pixels_id) REFERENCES "BeamCenterPixels" (id),
	FOREIGN KEY(detector_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_rotation_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(transmission_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_end_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(slit_gap_horizontal_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(slit_gap_vertical_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(undulator_gap_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_at_corner_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ispyb_data_collection_id_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ispyb_session_id_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ExperimentRun_id" ON "ExperimentRun" (id);
CREATE TABLE "WorkflowRun" (
	workflow_code TEXT NOT NULL,
	workflow_type VARCHAR(27) NOT NULL,
	software_name TEXT NOT NULL,
	software_version TEXT,
	additional_software TEXT,
	processing_parameters TEXT,
	parameters_file_path TEXT,
	indexer_module TEXT,
	integrator_module TEXT,
	scaler_module TEXT,
	outlier_rejection_method TEXT,
	phasing_method VARCHAR(21),
	search_model_pdb_id TEXT,
	tls_used BOOLEAN,
	ncs_used BOOLEAN,
	restraints_other TEXT,
	ligands_cofactors TEXT,
	deposited_to_pdb BOOLEAN,
	pdb_id TEXT,
	validation_report_path TEXT,
	space_group TEXT,
	processing_notes TEXT,
	started_at TEXT,
	completed_at TEXT,
	number_of_particles INTEGER,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	processing_level_id INTEGER,
	number_of_waters_id INTEGER,
	refinement_resolution_a_id INTEGER,
	unit_cell_a_id INTEGER,
	unit_cell_b_id INTEGER,
	unit_cell_c_id INTEGER,
	unit_cell_alpha_id INTEGER,
	unit_cell_beta_id INTEGER,
	unit_cell_gamma_id INTEGER,
	resolution_high_id INTEGER,
	resolution_low_id INTEGER,
	rmerge_id INTEGER,
	rpim_id INTEGER,
	cc_half_id INTEGER,
	completeness_percent_id INTEGER,
	i_over_sigma_id INTEGER,
	wilson_b_factor_id INTEGER,
	multiplicity_id INTEGER,
	anomalous_completeness_id INTEGER,
	anomalous_multiplicity_id INTEGER,
	cc_anomalous_id INTEGER,
	r_anomalous_id INTEGER,
	sig_anomalous_id INTEGER,
	n_total_observations_id INTEGER,
	n_total_unique_id INTEGER,
	ispyb_auto_proc_program_id_id INTEGER,
	ispyb_auto_proc_scaling_id_id INTEGER,
	rwork_id INTEGER,
	rfree_id INTEGER,
	rmsd_bonds_id INTEGER,
	rmsd_angles_id INTEGER,
	ramachandran_favored_id INTEGER,
	ramachandran_outliers_id INTEGER,
	clashscore_id INTEGER,
	compute_resources_id INTEGER,
	motion_correction_params_id INTEGER,
	ctf_estimation_params_id INTEGER,
	particle_picking_params_id INTEGER,
	md_simulation_params_id INTEGER,
	refinement_params_id INTEGER,
	fsc_curve_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(processing_level_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(number_of_waters_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(refinement_resolution_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_b_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_alpha_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_beta_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_gamma_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_high_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_low_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rmerge_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rpim_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cc_half_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(completeness_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(i_over_sigma_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wilson_b_factor_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(multiplicity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(anomalous_completeness_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(anomalous_multiplicity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cc_anomalous_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(r_anomalous_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sig_anomalous_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(n_total_observations_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(n_total_unique_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ispyb_auto_proc_program_id_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ispyb_auto_proc_scaling_id_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rwork_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rfree_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rmsd_bonds_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rmsd_angles_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ramachandran_favored_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ramachandran_outliers_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(clashscore_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(compute_resources_id) REFERENCES "ComputeResources" (id),
	FOREIGN KEY(motion_correction_params_id) REFERENCES "MotionCorrectionParameters" (id),
	FOREIGN KEY(ctf_estimation_params_id) REFERENCES "CTFEstimationParameters" (id),
	FOREIGN KEY(particle_picking_params_id) REFERENCES "ParticlePickingParameters" (id),
	FOREIGN KEY(md_simulation_params_id) REFERENCES "MDSimulationParameters" (id),
	FOREIGN KEY(refinement_params_id) REFERENCES "RefinementParameters" (id),
	FOREIGN KEY(fsc_curve_id) REFERENCES "FSCCurve" (id)
);CREATE INDEX "ix_WorkflowRun_id" ON "WorkflowRun" (id);
CREATE TABLE "DataFile" (
	file_name TEXT NOT NULL,
	file_path TEXT,
	file_format VARCHAR(10) NOT NULL,
	checksum TEXT,
	creation_date TEXT,
	data_type VARCHAR(26),
	storage_uri TEXT,
	related_entity TEXT,
	file_role TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	file_size_bytes_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(file_size_bytes_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_DataFile_id" ON "DataFile" (id);
CREATE TABLE "TiltSeries" (
	experiment_id TEXT NOT NULL,
	run_name TEXT,
	file_id TEXT,
	binning_from_frames FLOAT,
	aligned_tilt_series_binning INTEGER,
	is_aligned BOOLEAN,
	tilt_series_quality INTEGER,
	microscope_image_corrector TEXT,
	related_empiar_entry TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	acquisition_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	dimensions_z_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY(file_id) REFERENCES "DataFile" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(acquisition_id) REFERENCES "TiltSeriesAcquisition" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_z_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_TiltSeries_id" ON "TiltSeries" (id);
CREATE TABLE "TiltSeriesAcquisition" (
	id INTEGER NOT NULL,
	tilting_scheme VARCHAR(14),
	description TEXT,
	tilt_angle_min_id INTEGER,
	tilt_angle_max_id INTEGER,
	tilt_angle_increment_id INTEGER,
	tilt_axis_angle_id INTEGER,
	number_of_tilt_images_id INTEGER,
	dose_per_tilt_id INTEGER,
	total_dose_id INTEGER,
	dual_tilt_axis_rotation_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_angle_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_increment_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_axis_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(number_of_tilt_images_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_per_tilt_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dual_tilt_axis_rotation_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_TiltSeriesAcquisition_id" ON "TiltSeriesAcquisition" (id);
CREATE TABLE "TiltSeriesAlignment" (
	tilt_series_id TEXT NOT NULL,
	alignment_type VARCHAR(16),
	alignment_method VARCHAR(19),
	software_name TEXT,
	workflow_id TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	volume_dimension_x_id INTEGER,
	volume_dimension_y_id INTEGER,
	volume_dimension_z_id INTEGER,
	volume_offset_x_id INTEGER,
	volume_offset_y_id INTEGER,
	volume_offset_z_id INTEGER,
	x_rotation_offset_id INTEGER,
	tilt_offset_id INTEGER,
	affine_transformation_matrix_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(volume_dimension_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(volume_dimension_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(volume_dimension_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(volume_offset_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(volume_offset_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(volume_offset_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(x_rotation_offset_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_offset_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(affine_transformation_matrix_id) REFERENCES "Matrix4x4" (id)
);CREATE INDEX "ix_TiltSeriesAlignment_id" ON "TiltSeriesAlignment" (id);
CREATE TABLE "Matrix4x4" (
	id INTEGER NOT NULL,
	m11 FLOAT NOT NULL,
	m12 FLOAT NOT NULL,
	m13 FLOAT NOT NULL,
	m14 FLOAT NOT NULL,
	m21 FLOAT NOT NULL,
	m22 FLOAT NOT NULL,
	m23 FLOAT NOT NULL,
	m24 FLOAT NOT NULL,
	m31 FLOAT NOT NULL,
	m32 FLOAT NOT NULL,
	m33 FLOAT NOT NULL,
	m34 FLOAT NOT NULL,
	m41 FLOAT NOT NULL,
	m42 FLOAT NOT NULL,
	m43 FLOAT NOT NULL,
	m44 FLOAT NOT NULL,
	PRIMARY KEY (id)
);CREATE INDEX "ix_Matrix4x4_id" ON "Matrix4x4" (id);
CREATE TABLE "Matrix2x2" (
	id INTEGER NOT NULL,
	m11 FLOAT NOT NULL,
	m12 FLOAT NOT NULL,
	m21 FLOAT NOT NULL,
	m22 FLOAT NOT NULL,
	PRIMARY KEY (id)
);CREATE INDEX "ix_Matrix2x2_id" ON "Matrix2x2" (id);
CREATE TABLE "Tomogram" (
	tilt_series_id TEXT,
	alignment_id TEXT,
	reconstruction_method VARCHAR(13),
	reconstruction_software TEXT,
	fiducial_alignment_status VARCHAR(12),
	processing VARCHAR(13),
	processing_software TEXT,
	ctf_corrected BOOLEAN,
	is_author_submitted BOOLEAN,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	offset_x_id INTEGER,
	offset_y_id INTEGER,
	offset_z_id INTEGER,
	dimensions_z_id INTEGER,
	voxel_size_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(alignment_id) REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY(offset_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(offset_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(offset_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(voxel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Tomogram_id" ON "Tomogram" (id);
CREATE TABLE "ImageFeature" (
	id INTEGER NOT NULL,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_ImageFeature_id" ON "ImageFeature" (id);
CREATE TABLE "SpatialAnnotation" (
	annotated_object TEXT,
	object_name TEXT NOT NULL,
	object_description TEXT,
	object_state TEXT,
	object_count INTEGER,
	sample_component_id TEXT,
	method_type VARCHAR(9),
	method_description TEXT,
	software_name TEXT,
	workflow_id TEXT,
	ground_truth_status BOOLEAN,
	ground_truth_used TEXT,
	annotation_version TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	confidence_precision_id INTEGER,
	confidence_recall_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(annotated_object) REFERENCES "OntologyTerm" (id),
	FOREIGN KEY(sample_component_id) REFERENCES "SampleComponent" (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(confidence_precision_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(confidence_recall_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SpatialAnnotation_id" ON "SpatialAnnotation" (id);
CREATE TABLE "MolecularComposition" (
	id INTEGER NOT NULL,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_MolecularComposition_id" ON "MolecularComposition" (id);
CREATE TABLE "BufferComposition" (
	id INTEGER NOT NULL,
	description TEXT,
	ph_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(ph_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_BufferComposition_id" ON "BufferComposition" (id);
CREATE TABLE "StorageConditions" (
	id INTEGER NOT NULL,
	duration TEXT,
	atmosphere TEXT,
	description TEXT,
	temperature_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(temperature_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_StorageConditions_id" ON "StorageConditions" (id);
CREATE TABLE "TechniqueSpecificPreparation" (
	id INTEGER NOT NULL,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_TechniqueSpecificPreparation_id" ON "TechniqueSpecificPreparation" (id);
CREATE TABLE "CryoEMPreparation" (
	id INTEGER NOT NULL,
	grid_type VARCHAR(16),
	support_film TEXT,
	vitrification_method VARCHAR(22),
	grid_material VARCHAR(15),
	glow_discharge_applied BOOLEAN,
	glow_discharge_atmosphere TEXT,
	vitrification_instrument TEXT,
	plasma_treatment TEXT,
	cryogen TEXT,
	stain_material TEXT,
	stain_type TEXT,
	embedding_material TEXT,
	description TEXT,
	hole_size_id INTEGER,
	blot_time_id INTEGER,
	blot_force_id INTEGER,
	humidity_percentage_id INTEGER,
	chamber_temperature_id INTEGER,
	glow_discharge_time_id INTEGER,
	glow_discharge_current_id INTEGER,
	glow_discharge_pressure_id INTEGER,
	blot_number_id INTEGER,
	wait_time_id INTEGER,
	blotter_height_id INTEGER,
	blotter_setting_id INTEGER,
	sample_applied_volume_id INTEGER,
	ethane_temperature_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(hole_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(blot_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(blot_force_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(humidity_percentage_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(chamber_temperature_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(glow_discharge_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(glow_discharge_current_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(glow_discharge_pressure_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(blot_number_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wait_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(blotter_height_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(blotter_setting_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_applied_volume_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ethane_temperature_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_CryoEMPreparation_id" ON "CryoEMPreparation" (id);
CREATE TABLE "CrystallizationConditions" (
	id INTEGER NOT NULL,
	method VARCHAR(24),
	crystallization_conditions TEXT,
	crystal_size_um TEXT,
	cryo_protectant TEXT,
	crystal_id TEXT,
	screen_name TEXT,
	drop_ratio_protein_to_reservoir TEXT,
	seeding_type TEXT,
	seed_stock_dilution TEXT,
	description TEXT,
	drop_volume_id INTEGER,
	protein_concentration_id INTEGER,
	temperature_c_id INTEGER,
	reservoir_volume_ul_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(drop_volume_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(protein_concentration_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(temperature_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(reservoir_volume_ul_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_CrystallizationConditions_id" ON "CrystallizationConditions" (id);
CREATE TABLE "XRayPreparation" (
	id INTEGER NOT NULL,
	protein_buffer TEXT,
	additives TEXT,
	crystallization_method VARCHAR(24),
	screen_name TEXT,
	drop_ratio_protein_to_reservoir TEXT,
	seeding_type TEXT,
	seed_stock_dilution TEXT,
	initial_hit_condition TEXT,
	optimization_strategy TEXT,
	optimized_condition TEXT,
	crystal_size_um TEXT,
	cryoprotectant TEXT,
	soak_compound TEXT,
	soak_conditions TEXT,
	mounting_method TEXT,
	flash_cooling_method TEXT,
	crystal_notes TEXT,
	crystallization_ph FLOAT,
	solvent_content_percent FLOAT,
	description TEXT,
	protein_concentration_mg_per_ml_id INTEGER,
	crystallization_conditions_id INTEGER,
	temperature_c_id INTEGER,
	drop_volume_nl_id INTEGER,
	reservoir_volume_ul_id INTEGER,
	cryoprotectant_concentration_id INTEGER,
	loop_size_id INTEGER,
	mounting_temperature_id INTEGER,
	matthews_coefficient_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(protein_concentration_mg_per_ml_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(crystallization_conditions_id) REFERENCES "CrystallizationConditions" (id),
	FOREIGN KEY(temperature_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(drop_volume_nl_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(reservoir_volume_ul_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cryoprotectant_concentration_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(loop_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(mounting_temperature_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(matthews_coefficient_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_XRayPreparation_id" ON "XRayPreparation" (id);
CREATE TABLE "SAXSPreparation" (
	id INTEGER NOT NULL,
	buffer_matching_protocol TEXT,
	sample_cell_type TEXT,
	temperature_control TEXT,
	description TEXT,
	concentration_series_id INTEGER,
	cell_path_length_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(concentration_series_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cell_path_length_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SAXSPreparation_id" ON "SAXSPreparation" (id);
CREATE TABLE "ExperimentalConditions" (
	id INTEGER NOT NULL,
	atmosphere TEXT,
	description TEXT,
	temperature_id INTEGER,
	humidity_id INTEGER,
	pressure_id INTEGER,
	beam_energy_id INTEGER,
	exposure_time_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(temperature_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(humidity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pressure_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_energy_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ExperimentalConditions_id" ON "ExperimentalConditions" (id);
CREATE TABLE "DataCollectionStrategy" (
	id INTEGER NOT NULL,
	collection_mode VARCHAR(16),
	detector_mode VARCHAR(26),
	attenuator TEXT,
	strategy_notes TEXT,
	description TEXT,
	total_frames_id INTEGER,
	frame_rate_id INTEGER,
	total_dose_id INTEGER,
	dose_per_frame_id INTEGER,
	wavelength_a_id INTEGER,
	pixel_size_calibrated_id INTEGER,
	detector_distance_mm_id INTEGER,
	beam_center_x_px_id INTEGER,
	beam_center_y_px_id INTEGER,
	beam_center_pixels_id INTEGER,
	beam_size_um_id INTEGER,
	energy_id INTEGER,
	flux_photons_per_s_id INTEGER,
	transmission_percent_id INTEGER,
	temperature_k_id INTEGER,
	oscillation_per_image_deg_id INTEGER,
	sweep_start_id INTEGER,
	sweep_end_id INTEGER,
	total_rotation_deg_id INTEGER,
	exposure_time_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(total_frames_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(frame_rate_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_per_frame_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wavelength_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_calibrated_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(detector_distance_mm_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_x_px_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_y_px_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_center_pixels_id) REFERENCES "BeamCenterPixels" (id),
	FOREIGN KEY(beam_size_um_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(energy_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_photons_per_s_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(transmission_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(temperature_k_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(oscillation_per_image_deg_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sweep_start_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sweep_end_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_rotation_deg_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_DataCollectionStrategy_id" ON "DataCollectionStrategy" (id);
CREATE TABLE "BeamCenterPixels" (
	id INTEGER NOT NULL,
	description TEXT,
	xbeam_id INTEGER,
	ybeam_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(xbeam_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ybeam_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_BeamCenterPixels_id" ON "BeamCenterPixels" (id);
CREATE TABLE "QualityMetrics" (
	id INTEGER NOT NULL,
	space_group TEXT,
	anomalous_used BOOLEAN,
	description TEXT,
	resolution_id INTEGER,
	resolution_high_shell_a_id INTEGER,
	resolution_low_a_id INTEGER,
	completeness_id INTEGER,
	completeness_high_res_shell_percent_id INTEGER,
	signal_to_noise_id INTEGER,
	mean_i_over_sigma_i_id INTEGER,
	unit_cell_a_id INTEGER,
	unit_cell_b_id INTEGER,
	unit_cell_c_id INTEGER,
	unit_cell_alpha_id INTEGER,
	unit_cell_beta_id INTEGER,
	unit_cell_gamma_id INTEGER,
	multiplicity_id INTEGER,
	cc_half_id INTEGER,
	r_merge_id INTEGER,
	r_pim_id INTEGER,
	wilson_b_factor_a2_id INTEGER,
	anom_corr_id INTEGER,
	anom_sig_ano_id INTEGER,
	r_work_id INTEGER,
	r_free_id INTEGER,
	ramachandran_favored_percent_id INTEGER,
	ramachandran_outliers_percent_id INTEGER,
	clashscore_id INTEGER,
	molprobity_score_id INTEGER,
	average_b_factor_a2_id INTEGER,
	i_zero_id INTEGER,
	rg_id INTEGER,
	grid_quality_id INTEGER,
	r_factor_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(resolution_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_high_shell_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_low_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(completeness_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(completeness_high_res_shell_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(signal_to_noise_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(mean_i_over_sigma_i_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_a_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_b_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_c_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_alpha_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_beta_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(unit_cell_gamma_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(multiplicity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cc_half_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(r_merge_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(r_pim_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wilson_b_factor_a2_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(anom_corr_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(anom_sig_ano_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(r_work_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(r_free_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ramachandran_favored_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ramachandran_outliers_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(clashscore_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(molprobity_score_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(average_b_factor_a2_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(i_zero_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rg_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(grid_quality_id) REFERENCES "CryoEMQualityMetrics" (id),
	FOREIGN KEY(r_factor_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_QualityMetrics_id" ON "QualityMetrics" (id);
CREATE TABLE "ComputeResources" (
	id INTEGER NOT NULL,
	description TEXT,
	cpu_hours_id INTEGER,
	gpu_hours_id INTEGER,
	memory_gb_id INTEGER,
	storage_gb_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(cpu_hours_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(gpu_hours_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(memory_gb_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(storage_gb_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ComputeResources_id" ON "ComputeResources" (id);
CREATE TABLE "CryoEMQualityMetrics" (
	id INTEGER NOT NULL,
	ice_contamination VARCHAR(7),
	ice_quality VARCHAR(9),
	particle_concentration VARCHAR(8),
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_CryoEMQualityMetrics_id" ON "CryoEMQualityMetrics" (id);
CREATE TABLE "MotionCorrectionParameters" (
	id INTEGER NOT NULL,
	dose_weighting BOOLEAN,
	anisotropic_correction BOOLEAN,
	description TEXT,
	patch_size_id INTEGER,
	binning_id INTEGER,
	bfactor_dose_weighting_id INTEGER,
	frame_grouping_id INTEGER,
	output_binning_id INTEGER,
	drift_total_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(patch_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(binning_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(bfactor_dose_weighting_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(frame_grouping_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(output_binning_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(drift_total_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_MotionCorrectionParameters_id" ON "MotionCorrectionParameters" (id);
CREATE TABLE "CTFEstimationParameters" (
	id INTEGER NOT NULL,
	description TEXT,
	defocus_search_min_id INTEGER,
	defocus_search_max_id INTEGER,
	defocus_step_id INTEGER,
	amplitude_contrast_id INTEGER,
	cs_used_in_estimation_id INTEGER,
	voltage_used_in_estimation_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(defocus_search_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_search_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_step_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(amplitude_contrast_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cs_used_in_estimation_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(voltage_used_in_estimation_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_CTFEstimationParameters_id" ON "CTFEstimationParameters" (id);
CREATE TABLE "ParticlePickingParameters" (
	id INTEGER NOT NULL,
	picking_method TEXT,
	model_name TEXT,
	model_file_path TEXT,
	model_source TEXT,
	number_of_particles_selected INTEGER,
	description TEXT,
	box_size_id INTEGER,
	threshold_id INTEGER,
	power_score_id INTEGER,
	ncc_score_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(box_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(threshold_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(power_score_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ncc_score_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ParticlePickingParameters_id" ON "ParticlePickingParameters" (id);
CREATE TABLE "RefinementParameters" (
	id INTEGER NOT NULL,
	symmetry VARCHAR(3),
	gold_standard BOOLEAN,
	split_strategy TEXT,
	axial_symmetry TEXT,
	description TEXT,
	pixel_size_id INTEGER,
	box_size_id INTEGER,
	resolution_0_143_id INTEGER,
	resolution_0_5_id INTEGER,
	map_sharpening_bfactor_id INTEGER,
	helical_rise_id INTEGER,
	helical_twist_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(box_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_0_143_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_0_5_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(map_sharpening_bfactor_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(helical_rise_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(helical_twist_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_RefinementParameters_id" ON "RefinementParameters" (id);
CREATE TABLE "ResolutionShell" (
	id INTEGER NOT NULL,
	description TEXT,
	"WorkflowRun_id" TEXT,
	resolution_high_id INTEGER,
	resolution_low_id INTEGER,
	completeness_percent_id INTEGER,
	multiplicity_id INTEGER,
	i_over_sigma_id INTEGER,
	rmerge_id INTEGER,
	rpim_id INTEGER,
	cc_half_id INTEGER,
	n_unique_id INTEGER,
	n_observations_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("WorkflowRun_id") REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(resolution_high_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_low_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(completeness_percent_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(multiplicity_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(i_over_sigma_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rmerge_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rpim_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(cc_half_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(n_unique_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(n_observations_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_ResolutionShell_id" ON "ResolutionShell" (id);
CREATE TABLE "MDSimulationParameters" (
	id INTEGER NOT NULL,
	simulation_engine TEXT,
	simulation_engine_version TEXT,
	protein_force_field TEXT,
	ligand_force_field TEXT,
	water_model TEXT,
	charge_method TEXT,
	box_shape TEXT,
	ion_neutralization BOOLEAN,
	hydrogen_mass_repartitioning BOOLEAN,
	ensemble VARCHAR(3),
	thermostat TEXT,
	barostat TEXT,
	constraint_algorithm TEXT,
	simulation_stage VARCHAR(28),
	restraint_mask TEXT,
	description TEXT,
	box_padding_id INTEGER,
	net_charge_id INTEGER,
	thermostat_coupling_id INTEGER,
	barostat_coupling_id INTEGER,
	temperature_id INTEGER,
	pressure_id INTEGER,
	timestep_id INTEGER,
	nonbonded_cutoff_id INTEGER,
	duration_ns_id INTEGER,
	total_steps_id INTEGER,
	trajectory_output_interval_id INTEGER,
	restraint_force_constant_id INTEGER,
	minimization_max_cycles_id INTEGER,
	minimization_steepest_descent_cycles_id INTEGER,
	initial_temperature_id INTEGER,
	heat_duration_ns_id INTEGER,
	equil_restrained_duration_ns_id INTEGER,
	equil_free_duration_ns_id INTEGER,
	production_duration_ns_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(box_padding_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(net_charge_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(thermostat_coupling_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(barostat_coupling_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(temperature_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pressure_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(timestep_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(nonbonded_cutoff_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(duration_ns_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(total_steps_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(trajectory_output_interval_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(restraint_force_constant_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(minimization_max_cycles_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(minimization_steepest_descent_cycles_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(initial_temperature_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(heat_duration_ns_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(equil_restrained_duration_ns_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(equil_free_duration_ns_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(production_duration_ns_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_MDSimulationParameters_id" ON "MDSimulationParameters" (id);
CREATE TABLE "FSCCurve" (
	id INTEGER NOT NULL,
	description TEXT,
	resolution_angstrom_id INTEGER,
	fsc_value_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(resolution_angstrom_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(fsc_value_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_FSCCurve_id" ON "FSCCurve" (id);
CREATE TABLE "Any" (
	id INTEGER NOT NULL,
	PRIMARY KEY (id)
);CREATE INDEX "ix_Any_id" ON "Any" (id);
CREATE TABLE "Attribute" (
	uid INTEGER NOT NULL,
	id TEXT,
	label TEXT NOT NULL,
	PRIMARY KEY (uid)
);CREATE INDEX "ix_Attribute_uid" ON "Attribute" (uid);
CREATE TABLE "QuantityValue" (
	id INTEGER NOT NULL,
	maximum_numeric_value FLOAT,
	minimum_numeric_value FLOAT,
	numeric_value FLOAT,
	unit TEXT NOT NULL,
	unit_cv_id TEXT,
	raw_value TEXT,
	"Sample_id" TEXT,
	"Protein_id" TEXT,
	"ProteinConstruct_id" TEXT,
	"NucleicAcid_id" TEXT,
	"SmallMolecule_id" TEXT,
	"SampleComponent_id" TEXT,
	"SamplePreparation_id" TEXT,
	"Instrument_id" TEXT,
	"CryoEMInstrument_id" TEXT,
	"XRayInstrument_id" TEXT,
	"SANSInstrument_id" TEXT,
	"NMRInstrument_id" TEXT,
	"SAXSInstrument_id" TEXT,
	"BeamlineInstrument_id" TEXT,
	"ExperimentRun_id" TEXT,
	"WorkflowRun_id" TEXT,
	"TiltSeries_id" TEXT,
	"TiltSeriesAlignment_id" TEXT,
	"Tomogram_id" TEXT,
	"SpatialAnnotation_id" TEXT,
	"ResolutionShell_id" INTEGER,
	attribute_uid INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id),
	FOREIGN KEY("ProteinConstruct_id") REFERENCES "ProteinConstruct" (id),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id),
	FOREIGN KEY("SmallMolecule_id") REFERENCES "SmallMolecule" (id),
	FOREIGN KEY("SampleComponent_id") REFERENCES "SampleComponent" (id),
	FOREIGN KEY("SamplePreparation_id") REFERENCES "SamplePreparation" (id),
	FOREIGN KEY("Instrument_id") REFERENCES "Instrument" (id),
	FOREIGN KEY("CryoEMInstrument_id") REFERENCES "CryoEMInstrument" (id),
	FOREIGN KEY("XRayInstrument_id") REFERENCES "XRayInstrument" (id),
	FOREIGN KEY("SANSInstrument_id") REFERENCES "SANSInstrument" (id),
	FOREIGN KEY("NMRInstrument_id") REFERENCES "NMRInstrument" (id),
	FOREIGN KEY("SAXSInstrument_id") REFERENCES "SAXSInstrument" (id),
	FOREIGN KEY("BeamlineInstrument_id") REFERENCES "BeamlineInstrument" (id),
	FOREIGN KEY("ExperimentRun_id") REFERENCES "ExperimentRun" (id),
	FOREIGN KEY("WorkflowRun_id") REFERENCES "WorkflowRun" (id),
	FOREIGN KEY("TiltSeries_id") REFERENCES "TiltSeries" (id),
	FOREIGN KEY("TiltSeriesAlignment_id") REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY("Tomogram_id") REFERENCES "Tomogram" (id),
	FOREIGN KEY("SpatialAnnotation_id") REFERENCES "SpatialAnnotation" (id),
	FOREIGN KEY("ResolutionShell_id") REFERENCES "ResolutionShell" (id),
	FOREIGN KEY(attribute_uid) REFERENCES "Attribute" (uid)
);CREATE INDEX "ix_QuantityValue_id" ON "QuantityValue" (id);
CREATE TABLE "ProteinAnnotation" (
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_ProteinAnnotation_id" ON "ProteinAnnotation" (id);
CREATE TABLE "ConformationalEnsemble" (
	protein_id TEXT NOT NULL,
	clustering_method TEXT,
	rmsd_threshold FLOAT,
	transition_pathways TEXT,
	energy_landscape TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_ConformationalEnsemble_id" ON "ConformationalEnsemble" (id);
CREATE TABLE "EvolutionaryConservation" (
	conservation_score FLOAT,
	conservation_method TEXT,
	alignment_depth INTEGER,
	taxonomic_range TEXT,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	PRIMARY KEY (id)
);CREATE INDEX "ix_EvolutionaryConservation_id" ON "EvolutionaryConservation" (id);
CREATE TABLE "Study" (
	proposal_id TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Study_id" ON "Study" (id);
CREATE TABLE "Publication" (
	doi TEXT,
	pubmed_id TEXT,
	journal TEXT,
	journal_abbreviation TEXT,
	journal_issn TEXT,
	journal_country TEXT,
	volume TEXT,
	issue TEXT,
	page_first TEXT,
	page_last TEXT,
	year INTEGER,
	language TEXT,
	book_title TEXT,
	book_publisher TEXT,
	book_publisher_city TEXT,
	book_isbn TEXT,
	unpublished BOOLEAN,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Publication_id" ON "Publication" (id);
CREATE TABLE "Person" (
	orcid TEXT,
	full_name TEXT,
	given_name TEXT,
	family_name TEXT,
	email TEXT,
	affiliation TEXT,
	affiliation_ror TEXT,
	person_local_id TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Person_id" ON "Person" (id);
CREATE TABLE "Organization" (
	ror TEXT,
	acronym TEXT,
	organization_type VARCHAR(19),
	facility_code VARCHAR(22),
	facility_type VARCHAR(19),
	parent_organization_id TEXT,
	location TEXT,
	country TEXT,
	website TEXT,
	wikidata_id TEXT,
	is_doe_facility BOOLEAN,
	doe_office TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(parent_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Organization_id" ON "Organization" (id);
CREATE TABLE "SANSDetector" (
	id INTEGER NOT NULL,
	detector_name TEXT,
	detector_type TEXT,
	detector_description TEXT,
	beam_trap_type TEXT,
	description TEXT,
	"SANSInstrument_id" TEXT,
	pixel_size_x_id INTEGER,
	pixel_size_y_id INTEGER,
	sample_detector_distance_id INTEGER,
	rotation_angle_id INTEGER,
	beam_trap_position_x_id INTEGER,
	beam_trap_position_y_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("SANSInstrument_id") REFERENCES "SANSInstrument" (id),
	FOREIGN KEY(pixel_size_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(sample_detector_distance_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(rotation_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_trap_position_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_trap_position_y_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SANSDetector_id" ON "SANSDetector" (id);
CREATE TABLE "TiltSeriesAlignmentParameters" (
	id INTEGER NOT NULL,
	alignment_id TEXT NOT NULL,
	tilt_index INTEGER NOT NULL,
	"Dataset_id" TEXT,
	x_offset_id INTEGER,
	y_offset_id INTEGER,
	in_plane_rotation_id INTEGER,
	volume_x_rotation_id INTEGER,
	alignment_tilt_angle_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(alignment_id) REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(x_offset_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(y_offset_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(in_plane_rotation_id) REFERENCES "Matrix2x2" (id),
	FOREIGN KEY(volume_x_rotation_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(alignment_tilt_angle_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_TiltSeriesAlignmentParameters_id" ON "TiltSeriesAlignmentParameters" (id);
CREATE TABLE "Image" (
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Image_id" ON "Image" (id);
CREATE TABLE "Image2D" (
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Image2D_id" ON "Image2D" (id);
CREATE TABLE "Image3D" (
	reconstruction_method TEXT,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	dimensions_z_id INTEGER,
	voxel_size_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(dimensions_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(voxel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Image3D_id" ON "Image3D" (id);
CREATE TABLE "Movie" (
	super_resolution BOOLEAN,
	timestamp TEXT,
	grid_square_id TEXT,
	hole_id TEXT,
	acquisition_group TEXT,
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	frames_id INTEGER,
	pixel_size_unbinned_id INTEGER,
	stage_position_x_id INTEGER,
	stage_position_y_id INTEGER,
	stage_position_z_id INTEGER,
	nominal_defocus_id INTEGER,
	dose_per_frame_id INTEGER,
	beam_shift_x_id INTEGER,
	beam_shift_y_id INTEGER,
	ice_thickness_estimate_id INTEGER,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(frames_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_unbinned_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(stage_position_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(stage_position_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(stage_position_z_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(nominal_defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_per_frame_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_shift_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_shift_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ice_thickness_estimate_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Movie_id" ON "Movie" (id);
CREATE TABLE "Micrograph" (
	origin_movie_id TEXT,
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	dose_id INTEGER,
	defocus_u_id INTEGER,
	defocus_v_id INTEGER,
	astigmatism_angle_id INTEGER,
	resolution_fit_limit_id INTEGER,
	ctf_quality_score_id INTEGER,
	phase_shift_id INTEGER,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_u_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_v_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(resolution_fit_limit_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ctf_quality_score_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(phase_shift_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_Micrograph_id" ON "Micrograph" (id);
CREATE TABLE "FTIRImage" (
	apodization_function TEXT,
	background_correction TEXT,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	wavenumber_min_id INTEGER,
	wavenumber_max_id INTEGER,
	spectral_resolution_id INTEGER,
	number_of_scans_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(wavenumber_min_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(wavenumber_max_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(spectral_resolution_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(number_of_scans_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_FTIRImage_id" ON "FTIRImage" (id);
CREATE TABLE "FluorescenceImage" (
	excitation_filter TEXT,
	emission_filter TEXT,
	fluorophore TEXT,
	channel_name TEXT,
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	excitation_wavelength_id INTEGER,
	emission_wavelength_id INTEGER,
	laser_power_id INTEGER,
	pinhole_size_id INTEGER,
	quantum_yield_id INTEGER,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(excitation_wavelength_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(emission_wavelength_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(laser_power_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pinhole_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(quantum_yield_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_FluorescenceImage_id" ON "FluorescenceImage" (id);
CREATE TABLE "OpticalImage" (
	illumination_type VARCHAR(14),
	white_balance TEXT,
	contrast_method TEXT,
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	magnification_id INTEGER,
	numerical_aperture_id INTEGER,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(magnification_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(numerical_aperture_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_OpticalImage_id" ON "OpticalImage" (id);
CREATE TABLE "XRFImage" (
	source_type VARCHAR(14),
	detector_technology VARCHAR(24),
	detector_model TEXT,
	calibration_standard TEXT,
	tilt_series_id TEXT,
	tilt_index INTEGER,
	acquisition_order INTEGER,
	image_type TEXT,
	file_name TEXT NOT NULL,
	acquisition_date TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	beam_energy_id INTEGER,
	beam_size_id INTEGER,
	dwell_time_id INTEGER,
	flux_id INTEGER,
	defocus_id INTEGER,
	astigmatism_id INTEGER,
	tilt_angle_id INTEGER,
	accumulated_dose_id INTEGER,
	pixel_size_id INTEGER,
	dimensions_x_id INTEGER,
	dimensions_y_id INTEGER,
	exposure_time_id INTEGER,
	dose_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(tilt_series_id) REFERENCES "TiltSeries" (id),
	FOREIGN KEY(beam_energy_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(beam_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dwell_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(flux_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(defocus_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(astigmatism_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(tilt_angle_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(accumulated_dose_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(pixel_size_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_x_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dimensions_y_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(exposure_time_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(dose_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_XRFImage_id" ON "XRFImage" (id);
CREATE TABLE "AnnotationMethodLink" (
	id INTEGER NOT NULL,
	link_url TEXT NOT NULL,
	link_type VARCHAR(14),
	link_name TEXT,
	description TEXT,
	"SpatialAnnotation_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("SpatialAnnotation_id") REFERENCES "SpatialAnnotation" (id)
);CREATE INDEX "ix_AnnotationMethodLink_id" ON "AnnotationMethodLink" (id);
CREATE TABLE "AnnotationShape" (
	annotation_id TEXT NOT NULL,
	shape_type VARCHAR(26) NOT NULL,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(annotation_id) REFERENCES "SpatialAnnotation" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_AnnotationShape_id" ON "AnnotationShape" (id);
CREATE TABLE "OntologyTerm" (
	label TEXT,
	definition TEXT,
	ontology TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"ImageFeature_id" INTEGER,
	"OntologyTerm_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("ImageFeature_id") REFERENCES "ImageFeature" (id),
	FOREIGN KEY("OntologyTerm_id") REFERENCES "OntologyTerm" (id)
);CREATE INDEX "ix_OntologyTerm_id" ON "OntologyTerm" (id);
CREATE TABLE "ExperimentSampleAssociation" (
	id INTEGER NOT NULL,
	experiment_id TEXT NOT NULL,
	sample_id TEXT NOT NULL,
	role VARCHAR(12),
	preparation_id TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY(preparation_id) REFERENCES "SamplePreparation" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_ExperimentSampleAssociation_id" ON "ExperimentSampleAssociation" (id);
CREATE TABLE "SampleProteinAssociation" (
	id INTEGER NOT NULL,
	sample_id TEXT NOT NULL,
	protein_id TEXT NOT NULL,
	role VARCHAR(15),
	construct_id TEXT,
	copy_number INTEGER,
	residue_range TEXT,
	sequence_coverage FLOAT,
	"Dataset_id" TEXT,
	observed_molecular_weight_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY(protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY(construct_id) REFERENCES "ProteinConstruct" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(observed_molecular_weight_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SampleProteinAssociation_id" ON "SampleProteinAssociation" (id);
CREATE TABLE "SampleNucleicAcidAssociation" (
	id INTEGER NOT NULL,
	sample_id TEXT NOT NULL,
	nucleic_acid_id TEXT NOT NULL,
	role VARCHAR(15),
	copy_number INTEGER,
	residue_range TEXT,
	sequence_coverage FLOAT,
	structural_form VARCHAR(15),
	source_method VARCHAR(22),
	"Dataset_id" TEXT,
	observed_molecular_weight_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY(nucleic_acid_id) REFERENCES "NucleicAcid" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(observed_molecular_weight_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SampleNucleicAcidAssociation_id" ON "SampleNucleicAcidAssociation" (id);
CREATE TABLE "SampleComponentInteraction" (
	id INTEGER NOT NULL,
	sample_id TEXT NOT NULL,
	subject_id TEXT NOT NULL,
	object_id TEXT NOT NULL,
	interaction_type VARCHAR(20) NOT NULL,
	interaction_status VARCHAR(12),
	stoichiometry TEXT,
	subject_site TEXT,
	object_site TEXT,
	affinity_type VARCHAR(4),
	description TEXT,
	"Dataset_id" TEXT,
	affinity_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY(subject_id) REFERENCES "SampleComponent" (id),
	FOREIGN KEY(object_id) REFERENCES "SampleComponent" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(affinity_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_SampleComponentInteraction_id" ON "SampleComponentInteraction" (id);
CREATE TABLE "WorkflowExperimentAssociation" (
	id INTEGER NOT NULL,
	workflow_id TEXT NOT NULL,
	experiment_id TEXT NOT NULL,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_WorkflowExperimentAssociation_id" ON "WorkflowExperimentAssociation" (id);
CREATE TABLE "WorkflowInputAssociation" (
	id INTEGER NOT NULL,
	workflow_id TEXT NOT NULL,
	file_id TEXT NOT NULL,
	input_type VARCHAR(21),
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(file_id) REFERENCES "DataFile" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_WorkflowInputAssociation_id" ON "WorkflowInputAssociation" (id);
CREATE TABLE "WorkflowOutputAssociation" (
	id INTEGER NOT NULL,
	workflow_id TEXT NOT NULL,
	file_id TEXT NOT NULL,
	output_type VARCHAR(21),
	conformational_state TEXT,
	number_of_particles INTEGER,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(file_id) REFERENCES "DataFile" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_WorkflowOutputAssociation_id" ON "WorkflowOutputAssociation" (id);
CREATE TABLE "AnnotationFileReconstructionAssociation" (
	id INTEGER NOT NULL,
	file_id TEXT NOT NULL,
	tomogram_id TEXT,
	alignment_id TEXT,
	"Dataset_id" TEXT,
	voxel_spacing_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(file_id) REFERENCES "DataFile" (id),
	FOREIGN KEY(tomogram_id) REFERENCES "Tomogram" (id),
	FOREIGN KEY(alignment_id) REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id),
	FOREIGN KEY(voxel_spacing_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_AnnotationFileReconstructionAssociation_id" ON "AnnotationFileReconstructionAssociation" (id);
CREATE TABLE "AttributeValue" (
	id INTEGER NOT NULL,
	raw_value TEXT,
	attribute_uid INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(attribute_uid) REFERENCES "Attribute" (uid)
);CREATE INDEX "ix_AttributeValue_id" ON "AttributeValue" (id);
CREATE TABLE "DateTimeValue" (
	id INTEGER NOT NULL,
	value TEXT NOT NULL,
	raw_value TEXT,
	attribute_uid INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY(attribute_uid) REFERENCES "Attribute" (uid)
);CREATE INDEX "ix_DateTimeValue_id" ON "DateTimeValue" (id);
CREATE TABLE "ConformationalState" (
	id INTEGER NOT NULL,
	state_id TEXT NOT NULL,
	state_name TEXT,
	population FLOAT,
	free_energy FLOAT,
	rmsd_from_reference FLOAT,
	description TEXT,
	"ConformationalEnsemble_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("ConformationalEnsemble_id") REFERENCES "ConformationalEnsemble" (id)
);CREATE INDEX "ix_ConformationalState_id" ON "ConformationalState" (id);
CREATE TABLE "AggregatedProteinView" (
	uniprot_id TEXT NOT NULL,
	protein_name TEXT NOT NULL,
	organism TEXT,
	organism_id INTEGER,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	conformational_ensemble_id TEXT,
	evolutionary_conservation_id TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(conformational_ensemble_id) REFERENCES "ConformationalEnsemble" (id),
	FOREIGN KEY(evolutionary_conservation_id) REFERENCES "EvolutionaryConservation" (id)
);CREATE INDEX "ix_AggregatedProteinView_id" ON "AggregatedProteinView" (id);
CREATE TABLE "Dataset_keywords" (
	"Dataset_id" TEXT,
	keywords TEXT,
	PRIMARY KEY ("Dataset_id", keywords),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Dataset_keywords_keywords" ON "Dataset_keywords" (keywords);CREATE INDEX "ix_Dataset_keywords_Dataset_id" ON "Dataset_keywords" ("Dataset_id");
CREATE TABLE "Protein_ec_numbers" (
	"Protein_id" TEXT,
	ec_numbers TEXT,
	PRIMARY KEY ("Protein_id", ec_numbers),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id)
);CREATE INDEX "ix_Protein_ec_numbers_ec_numbers" ON "Protein_ec_numbers" (ec_numbers);CREATE INDEX "ix_Protein_ec_numbers_Protein_id" ON "Protein_ec_numbers" ("Protein_id");
CREATE TABLE "Protein_go_terms" (
	"Protein_id" TEXT,
	go_terms TEXT,
	PRIMARY KEY ("Protein_id", go_terms),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id)
);CREATE INDEX "ix_Protein_go_terms_go_terms" ON "Protein_go_terms" (go_terms);CREATE INDEX "ix_Protein_go_terms_Protein_id" ON "Protein_go_terms" ("Protein_id");
CREATE TABLE "Protein_pdb_entries" (
	"Protein_id" TEXT,
	pdb_entries TEXT,
	PRIMARY KEY ("Protein_id", pdb_entries),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id)
);CREATE INDEX "ix_Protein_pdb_entries_Protein_id" ON "Protein_pdb_entries" ("Protein_id");CREATE INDEX "ix_Protein_pdb_entries_pdb_entries" ON "Protein_pdb_entries" (pdb_entries);
CREATE TABLE "NucleicAcid_rfam_families" (
	"NucleicAcid_id" TEXT,
	rfam_families TEXT,
	PRIMARY KEY ("NucleicAcid_id", rfam_families),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id)
);CREATE INDEX "ix_NucleicAcid_rfam_families_rfam_families" ON "NucleicAcid_rfam_families" (rfam_families);CREATE INDEX "ix_NucleicAcid_rfam_families_NucleicAcid_id" ON "NucleicAcid_rfam_families" ("NucleicAcid_id");
CREATE TABLE "NucleicAcid_go_terms" (
	"NucleicAcid_id" TEXT,
	go_terms TEXT,
	PRIMARY KEY ("NucleicAcid_id", go_terms),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id)
);CREATE INDEX "ix_NucleicAcid_go_terms_go_terms" ON "NucleicAcid_go_terms" (go_terms);CREATE INDEX "ix_NucleicAcid_go_terms_NucleicAcid_id" ON "NucleicAcid_go_terms" ("NucleicAcid_id");
CREATE TABLE "NucleicAcid_pdb_entries" (
	"NucleicAcid_id" TEXT,
	pdb_entries TEXT,
	PRIMARY KEY ("NucleicAcid_id", pdb_entries),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id)
);CREATE INDEX "ix_NucleicAcid_pdb_entries_NucleicAcid_id" ON "NucleicAcid_pdb_entries" ("NucleicAcid_id");CREATE INDEX "ix_NucleicAcid_pdb_entries_pdb_entries" ON "NucleicAcid_pdb_entries" (pdb_entries);
CREATE TABLE "SamplePreparation_protocol_references" (
	"SamplePreparation_id" TEXT,
	protocol_references TEXT,
	PRIMARY KEY ("SamplePreparation_id", protocol_references),
	FOREIGN KEY("SamplePreparation_id") REFERENCES "SamplePreparation" (id)
);CREATE INDEX "ix_SamplePreparation_protocol_references_SamplePreparation_id" ON "SamplePreparation_protocol_references" ("SamplePreparation_id");CREATE INDEX "ix_SamplePreparation_protocol_references_protocol_references" ON "SamplePreparation_protocol_references" (protocol_references);
CREATE TABLE "SamplePreparation_purification_steps" (
	"SamplePreparation_id" TEXT,
	purification_steps VARCHAR(23),
	PRIMARY KEY ("SamplePreparation_id", purification_steps),
	FOREIGN KEY("SamplePreparation_id") REFERENCES "SamplePreparation" (id)
);CREATE INDEX "ix_SamplePreparation_purification_steps_purification_steps" ON "SamplePreparation_purification_steps" (purification_steps);CREATE INDEX "ix_SamplePreparation_purification_steps_SamplePreparation_id" ON "SamplePreparation_purification_steps" ("SamplePreparation_id");
CREATE TABLE "BeamlineInstrument_techniques_supported" (
	"BeamlineInstrument_id" TEXT,
	techniques_supported VARCHAR(29) NOT NULL,
	PRIMARY KEY ("BeamlineInstrument_id", techniques_supported),
	FOREIGN KEY("BeamlineInstrument_id") REFERENCES "BeamlineInstrument" (id)
);CREATE INDEX "ix_BeamlineInstrument_techniques_supported_BeamlineInstrument_id" ON "BeamlineInstrument_techniques_supported" ("BeamlineInstrument_id");CREATE INDEX "ix_BeamlineInstrument_techniques_supported_techniques_supported" ON "BeamlineInstrument_techniques_supported" (techniques_supported);
CREATE TABLE "WorkflowRun_output_files" (
	"WorkflowRun_id" TEXT,
	output_files_id TEXT,
	PRIMARY KEY ("WorkflowRun_id", output_files_id),
	FOREIGN KEY("WorkflowRun_id") REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(output_files_id) REFERENCES "DataFile" (id)
);CREATE INDEX "ix_WorkflowRun_output_files_output_files_id" ON "WorkflowRun_output_files" (output_files_id);CREATE INDEX "ix_WorkflowRun_output_files_WorkflowRun_id" ON "WorkflowRun_output_files" ("WorkflowRun_id");
CREATE TABLE "TiltSeriesAlignment_file_ids" (
	"TiltSeriesAlignment_id" TEXT,
	file_ids_id TEXT,
	PRIMARY KEY ("TiltSeriesAlignment_id", file_ids_id),
	FOREIGN KEY("TiltSeriesAlignment_id") REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY(file_ids_id) REFERENCES "DataFile" (id)
);CREATE INDEX "ix_TiltSeriesAlignment_file_ids_TiltSeriesAlignment_id" ON "TiltSeriesAlignment_file_ids" ("TiltSeriesAlignment_id");CREATE INDEX "ix_TiltSeriesAlignment_file_ids_file_ids_id" ON "TiltSeriesAlignment_file_ids" (file_ids_id);
CREATE TABLE "MolecularComposition_sequences" (
	"MolecularComposition_id" INTEGER,
	sequences TEXT,
	PRIMARY KEY ("MolecularComposition_id", sequences),
	FOREIGN KEY("MolecularComposition_id") REFERENCES "MolecularComposition" (id)
);CREATE INDEX "ix_MolecularComposition_sequences_MolecularComposition_id" ON "MolecularComposition_sequences" ("MolecularComposition_id");CREATE INDEX "ix_MolecularComposition_sequences_sequences" ON "MolecularComposition_sequences" (sequences);
CREATE TABLE "MolecularComposition_modifications" (
	"MolecularComposition_id" INTEGER,
	modifications TEXT,
	PRIMARY KEY ("MolecularComposition_id", modifications),
	FOREIGN KEY("MolecularComposition_id") REFERENCES "MolecularComposition" (id)
);CREATE INDEX "ix_MolecularComposition_modifications_MolecularComposition_id" ON "MolecularComposition_modifications" ("MolecularComposition_id");CREATE INDEX "ix_MolecularComposition_modifications_modifications" ON "MolecularComposition_modifications" (modifications);
CREATE TABLE "MolecularComposition_ligands" (
	"MolecularComposition_id" INTEGER,
	ligands TEXT,
	PRIMARY KEY ("MolecularComposition_id", ligands),
	FOREIGN KEY("MolecularComposition_id") REFERENCES "MolecularComposition" (id)
);CREATE INDEX "ix_MolecularComposition_ligands_ligands" ON "MolecularComposition_ligands" (ligands);CREATE INDEX "ix_MolecularComposition_ligands_MolecularComposition_id" ON "MolecularComposition_ligands" ("MolecularComposition_id");
CREATE TABLE "BufferComposition_components" (
	"BufferComposition_id" INTEGER,
	components TEXT,
	PRIMARY KEY ("BufferComposition_id", components),
	FOREIGN KEY("BufferComposition_id") REFERENCES "BufferComposition" (id)
);CREATE INDEX "ix_BufferComposition_components_BufferComposition_id" ON "BufferComposition_components" ("BufferComposition_id");CREATE INDEX "ix_BufferComposition_components_components" ON "BufferComposition_components" (components);
CREATE TABLE "BufferComposition_additives" (
	"BufferComposition_id" INTEGER,
	additives TEXT,
	PRIMARY KEY ("BufferComposition_id", additives),
	FOREIGN KEY("BufferComposition_id") REFERENCES "BufferComposition" (id)
);CREATE INDEX "ix_BufferComposition_additives_additives" ON "BufferComposition_additives" (additives);CREATE INDEX "ix_BufferComposition_additives_BufferComposition_id" ON "BufferComposition_additives" ("BufferComposition_id");
CREATE TABLE "MDSimulationParameters_ion_species" (
	"MDSimulationParameters_id" INTEGER,
	ion_species TEXT,
	PRIMARY KEY ("MDSimulationParameters_id", ion_species),
	FOREIGN KEY("MDSimulationParameters_id") REFERENCES "MDSimulationParameters" (id)
);CREATE INDEX "ix_MDSimulationParameters_ion_species_MDSimulationParameters_id" ON "MDSimulationParameters_ion_species" ("MDSimulationParameters_id");CREATE INDEX "ix_MDSimulationParameters_ion_species_ion_species" ON "MDSimulationParameters_ion_species" (ion_species);
CREATE TABLE "ProteinAnnotation_publication_ids" (
	"ProteinAnnotation_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("ProteinAnnotation_id", publication_ids),
	FOREIGN KEY("ProteinAnnotation_id") REFERENCES "ProteinAnnotation" (id)
);CREATE INDEX "ix_ProteinAnnotation_publication_ids_ProteinAnnotation_id" ON "ProteinAnnotation_publication_ids" ("ProteinAnnotation_id");CREATE INDEX "ix_ProteinAnnotation_publication_ids_publication_ids" ON "ProteinAnnotation_publication_ids" (publication_ids);
CREATE TABLE "ConformationalEnsemble_principal_motions" (
	"ConformationalEnsemble_id" TEXT,
	principal_motions TEXT,
	PRIMARY KEY ("ConformationalEnsemble_id", principal_motions),
	FOREIGN KEY("ConformationalEnsemble_id") REFERENCES "ConformationalEnsemble" (id)
);CREATE INDEX "ix_ConformationalEnsemble_principal_motions_ConformationalEnsemble_id" ON "ConformationalEnsemble_principal_motions" ("ConformationalEnsemble_id");CREATE INDEX "ix_ConformationalEnsemble_principal_motions_principal_motions" ON "ConformationalEnsemble_principal_motions" (principal_motions);
CREATE TABLE "EvolutionaryConservation_conserved_residues" (
	"EvolutionaryConservation_id" TEXT,
	conserved_residues TEXT,
	PRIMARY KEY ("EvolutionaryConservation_id", conserved_residues),
	FOREIGN KEY("EvolutionaryConservation_id") REFERENCES "EvolutionaryConservation" (id)
);CREATE INDEX "ix_EvolutionaryConservation_conserved_residues_EvolutionaryConservation_id" ON "EvolutionaryConservation_conserved_residues" ("EvolutionaryConservation_id");CREATE INDEX "ix_EvolutionaryConservation_conserved_residues_conserved_residues" ON "EvolutionaryConservation_conserved_residues" (conserved_residues);
CREATE TABLE "EvolutionaryConservation_variable_residues" (
	"EvolutionaryConservation_id" TEXT,
	variable_residues TEXT,
	PRIMARY KEY ("EvolutionaryConservation_id", variable_residues),
	FOREIGN KEY("EvolutionaryConservation_id") REFERENCES "EvolutionaryConservation" (id)
);CREATE INDEX "ix_EvolutionaryConservation_variable_residues_EvolutionaryConservation_id" ON "EvolutionaryConservation_variable_residues" ("EvolutionaryConservation_id");CREATE INDEX "ix_EvolutionaryConservation_variable_residues_variable_residues" ON "EvolutionaryConservation_variable_residues" (variable_residues);
CREATE TABLE "EvolutionaryConservation_coevolved_residues" (
	"EvolutionaryConservation_id" TEXT,
	coevolved_residues TEXT,
	PRIMARY KEY ("EvolutionaryConservation_id", coevolved_residues),
	FOREIGN KEY("EvolutionaryConservation_id") REFERENCES "EvolutionaryConservation" (id)
);CREATE INDEX "ix_EvolutionaryConservation_coevolved_residues_EvolutionaryConservation_id" ON "EvolutionaryConservation_coevolved_residues" ("EvolutionaryConservation_id");CREATE INDEX "ix_EvolutionaryConservation_coevolved_residues_coevolved_residues" ON "EvolutionaryConservation_coevolved_residues" (coevolved_residues);
CREATE TABLE "EvolutionaryConservation_publication_ids" (
	"EvolutionaryConservation_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("EvolutionaryConservation_id", publication_ids),
	FOREIGN KEY("EvolutionaryConservation_id") REFERENCES "EvolutionaryConservation" (id)
);CREATE INDEX "ix_EvolutionaryConservation_publication_ids_EvolutionaryConservation_id" ON "EvolutionaryConservation_publication_ids" ("EvolutionaryConservation_id");CREATE INDEX "ix_EvolutionaryConservation_publication_ids_publication_ids" ON "EvolutionaryConservation_publication_ids" (publication_ids);
CREATE TABLE "StudyPublicationAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	publication_id TEXT NOT NULL,
	is_primary BOOLEAN,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(publication_id) REFERENCES "Publication" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudyPublicationAssociation_id" ON "StudyPublicationAssociation" (id);
CREATE TABLE "Instrument" (
	instrument_type TEXT,
	instrument_code TEXT NOT NULL,
	instrument_registry_id TEXT,
	instrument_category VARCHAR(20),
	facility_name VARCHAR(22),
	facility_ror TEXT,
	facility_organization_id TEXT,
	beamline_id TEXT,
	manufacturer TEXT,
	model TEXT,
	installation_date TEXT,
	current_status VARCHAR(13),
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(facility_organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_Instrument_id" ON "Instrument" (id);
CREATE TABLE "StudySampleAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	sample_id TEXT NOT NULL,
	role VARCHAR(9),
	date_added DATE,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(sample_id) REFERENCES "Sample" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudySampleAssociation_id" ON "StudySampleAssociation" (id);
CREATE TABLE "StudyExperimentAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	experiment_id TEXT NOT NULL,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudyExperimentAssociation_id" ON "StudyExperimentAssociation" (id);
CREATE TABLE "StudyWorkflowAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	workflow_id TEXT NOT NULL,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudyWorkflowAssociation_id" ON "StudyWorkflowAssociation" (id);
CREATE TABLE "StudyPersonAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	person_id TEXT NOT NULL,
	role VARCHAR(22),
	author_position INTEGER,
	corresponding BOOLEAN,
	primary_author BOOLEAN,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(person_id) REFERENCES "Person" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudyPersonAssociation_id" ON "StudyPersonAssociation" (id);
CREATE TABLE "ExperimentPersonAssociation" (
	id INTEGER NOT NULL,
	experiment_id TEXT NOT NULL,
	person_id TEXT NOT NULL,
	role VARCHAR(22),
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY(person_id) REFERENCES "Person" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_ExperimentPersonAssociation_id" ON "ExperimentPersonAssociation" (id);
CREATE TABLE "WorkflowPersonAssociation" (
	id INTEGER NOT NULL,
	workflow_id TEXT NOT NULL,
	person_id TEXT NOT NULL,
	role VARCHAR(22),
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(workflow_id) REFERENCES "WorkflowRun" (id),
	FOREIGN KEY(person_id) REFERENCES "Person" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_WorkflowPersonAssociation_id" ON "WorkflowPersonAssociation" (id);
CREATE TABLE "SpatialAnnotationPersonAssociation" (
	id INTEGER NOT NULL,
	annotation_id TEXT NOT NULL,
	person_id TEXT NOT NULL,
	role VARCHAR(22),
	author_position INTEGER,
	corresponding BOOLEAN,
	primary_author BOOLEAN,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(annotation_id) REFERENCES "SpatialAnnotation" (id),
	FOREIGN KEY(person_id) REFERENCES "Person" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_SpatialAnnotationPersonAssociation_id" ON "SpatialAnnotationPersonAssociation" (id);
CREATE TABLE "AnnotationShapeFileAssociation" (
	id INTEGER NOT NULL,
	shape_id TEXT NOT NULL,
	file_id TEXT NOT NULL,
	mask_label INTEGER,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(shape_id) REFERENCES "AnnotationShape" (id),
	FOREIGN KEY(file_id) REFERENCES "DataFile" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_AnnotationShapeFileAssociation_id" ON "AnnotationShapeFileAssociation" (id);
CREATE TABLE "StudyOrganizationAssociation" (
	id INTEGER NOT NULL,
	study_id TEXT NOT NULL,
	organization_id TEXT NOT NULL,
	role VARCHAR(25),
	award_number TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(study_id) REFERENCES "Study" (id),
	FOREIGN KEY(organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_StudyOrganizationAssociation_id" ON "StudyOrganizationAssociation" (id);
CREATE TABLE "PersonOrganizationAssociation" (
	id INTEGER NOT NULL,
	person_id TEXT NOT NULL,
	organization_id TEXT NOT NULL,
	role VARCHAR(25),
	start_date TEXT,
	end_date TEXT,
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(person_id) REFERENCES "Person" (id),
	FOREIGN KEY(organization_id) REFERENCES "Organization" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_PersonOrganizationAssociation_id" ON "PersonOrganizationAssociation" (id);
CREATE TABLE "FunctionalSite" (
	site_type VARCHAR(20) NOT NULL,
	site_name TEXT,
	conservation_score FLOAT,
	functional_importance TEXT,
	ec_number TEXT,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Sample_id" TEXT,
	parent_protein_id TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY(parent_protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_FunctionalSite_id" ON "FunctionalSite" (id);
CREATE TABLE "StructuralFeature" (
	feature_type VARCHAR(19) NOT NULL,
	secondary_structure VARCHAR(9),
	solvent_accessibility FLOAT,
	backbone_flexibility FLOAT,
	disorder_probability FLOAT,
	conformational_state VARCHAR(16),
	structural_motif TEXT,
	domain_assignment TEXT,
	domain_id TEXT,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Sample_id" TEXT,
	parent_protein_id TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY(parent_protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_StructuralFeature_id" ON "StructuralFeature" (id);
CREATE TABLE "ProteinProteinInteraction" (
	partner_protein_id TEXT NOT NULL,
	partner_chain_id TEXT,
	interface_area FLOAT,
	binding_energy FLOAT,
	dissociation_constant FLOAT,
	complex_stability VARCHAR(12),
	biological_assembly BOOLEAN,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Sample_id" TEXT,
	parent_protein_id TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY(parent_protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_ProteinProteinInteraction_id" ON "ProteinProteinInteraction" (id);
CREATE TABLE "MutationEffect" (
	mutation TEXT NOT NULL,
	mutation_type VARCHAR(12),
	effect_on_stability VARCHAR(20),
	delta_delta_g FLOAT,
	effect_on_function VARCHAR(17),
	functional_impact_description TEXT,
	disease_association TEXT,
	omim_id TEXT,
	clinical_significance VARCHAR(22),
	allele_frequency FLOAT,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Sample_id" TEXT,
	parent_protein_id TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY(parent_protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_MutationEffect_id" ON "MutationEffect" (id);
CREATE TABLE "BiophysicalProperty" (
	id INTEGER NOT NULL,
	property_type VARCHAR(25) NOT NULL,
	value FLOAT NOT NULL,
	unit TEXT NOT NULL,
	error FLOAT,
	experimental_method VARCHAR(33),
	description TEXT,
	"Sample_id" TEXT,
	"Protein_id" TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_BiophysicalProperty_id" ON "BiophysicalProperty" (id);
CREATE TABLE "PostTranslationalModification" (
	modification_type VARCHAR(39) NOT NULL,
	modified_residue TEXT NOT NULL,
	modification_group TEXT,
	mass_shift FLOAT,
	functional_effect TEXT,
	regulatory_role TEXT,
	enzyme TEXT,
	removal_enzyme TEXT,
	protein_id TEXT NOT NULL,
	pdb_entry TEXT,
	chain_id TEXT,
	residue_range TEXT,
	confidence_score FLOAT,
	evidence_type VARCHAR(17),
	evidence_code TEXT,
	source_database VARCHAR(12),
	annotation_method TEXT,
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"Sample_id" TEXT,
	parent_protein_id TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY(parent_protein_id) REFERENCES "Protein" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_PostTranslationalModification_id" ON "PostTranslationalModification" (id);
CREATE TABLE "DatabaseCrossReference" (
	id INTEGER NOT NULL,
	database_name VARCHAR(18) NOT NULL,
	database_id TEXT NOT NULL,
	database_url TEXT,
	last_updated TEXT,
	description TEXT,
	"Study_id" TEXT,
	"Sample_id" TEXT,
	"Protein_id" TEXT,
	"NucleicAcid_id" TEXT,
	"SmallMolecule_id" TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Study_id") REFERENCES "Study" (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id),
	FOREIGN KEY("SmallMolecule_id") REFERENCES "SmallMolecule" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_DatabaseCrossReference_id" ON "DatabaseCrossReference" (id);
CREATE TABLE "Study_keywords" (
	"Study_id" TEXT,
	keywords TEXT,
	PRIMARY KEY ("Study_id", keywords),
	FOREIGN KEY("Study_id") REFERENCES "Study" (id)
);CREATE INDEX "ix_Study_keywords_keywords" ON "Study_keywords" (keywords);CREATE INDEX "ix_Study_keywords_Study_id" ON "Study_keywords" ("Study_id");
CREATE TABLE "Publication_authors" (
	"Publication_id" TEXT,
	authors TEXT,
	PRIMARY KEY ("Publication_id", authors),
	FOREIGN KEY("Publication_id") REFERENCES "Publication" (id)
);CREATE INDEX "ix_Publication_authors_Publication_id" ON "Publication_authors" ("Publication_id");CREATE INDEX "ix_Publication_authors_authors" ON "Publication_authors" (authors);
CREATE TABLE "FTIRImage_molecular_signatures" (
	"FTIRImage_id" TEXT,
	molecular_signatures TEXT,
	PRIMARY KEY ("FTIRImage_id", molecular_signatures),
	FOREIGN KEY("FTIRImage_id") REFERENCES "FTIRImage" (id)
);CREATE INDEX "ix_FTIRImage_molecular_signatures_FTIRImage_id" ON "FTIRImage_molecular_signatures" ("FTIRImage_id");CREATE INDEX "ix_FTIRImage_molecular_signatures_molecular_signatures" ON "FTIRImage_molecular_signatures" (molecular_signatures);
CREATE TABLE "OpticalImage_color_channels" (
	"OpticalImage_id" TEXT,
	color_channels TEXT,
	PRIMARY KEY ("OpticalImage_id", color_channels),
	FOREIGN KEY("OpticalImage_id") REFERENCES "OpticalImage" (id)
);CREATE INDEX "ix_OpticalImage_color_channels_color_channels" ON "OpticalImage_color_channels" (color_channels);CREATE INDEX "ix_OpticalImage_color_channels_OpticalImage_id" ON "OpticalImage_color_channels" ("OpticalImage_id");
CREATE TABLE "XRFImage_elements_measured" (
	"XRFImage_id" TEXT,
	elements_measured TEXT,
	PRIMARY KEY ("XRFImage_id", elements_measured),
	FOREIGN KEY("XRFImage_id") REFERENCES "XRFImage" (id)
);CREATE INDEX "ix_XRFImage_elements_measured_elements_measured" ON "XRFImage_elements_measured" (elements_measured);CREATE INDEX "ix_XRFImage_elements_measured_XRFImage_id" ON "XRFImage_elements_measured" ("XRFImage_id");
CREATE TABLE "SampleProteinAssociation_chain_ids" (
	"SampleProteinAssociation_id" INTEGER,
	chain_ids TEXT,
	PRIMARY KEY ("SampleProteinAssociation_id", chain_ids),
	FOREIGN KEY("SampleProteinAssociation_id") REFERENCES "SampleProteinAssociation" (id)
);CREATE INDEX "ix_SampleProteinAssociation_chain_ids_SampleProteinAssociation_id" ON "SampleProteinAssociation_chain_ids" ("SampleProteinAssociation_id");CREATE INDEX "ix_SampleProteinAssociation_chain_ids_chain_ids" ON "SampleProteinAssociation_chain_ids" (chain_ids);
CREATE TABLE "SampleProteinAssociation_modifications" (
	"SampleProteinAssociation_id" INTEGER,
	modifications TEXT,
	PRIMARY KEY ("SampleProteinAssociation_id", modifications),
	FOREIGN KEY("SampleProteinAssociation_id") REFERENCES "SampleProteinAssociation" (id)
);CREATE INDEX "ix_SampleProteinAssociation_modifications_SampleProteinAssociation_id" ON "SampleProteinAssociation_modifications" ("SampleProteinAssociation_id");CREATE INDEX "ix_SampleProteinAssociation_modifications_modifications" ON "SampleProteinAssociation_modifications" (modifications);
CREATE TABLE "SampleNucleicAcidAssociation_chain_ids" (
	"SampleNucleicAcidAssociation_id" INTEGER,
	chain_ids TEXT,
	PRIMARY KEY ("SampleNucleicAcidAssociation_id", chain_ids),
	FOREIGN KEY("SampleNucleicAcidAssociation_id") REFERENCES "SampleNucleicAcidAssociation" (id)
);CREATE INDEX "ix_SampleNucleicAcidAssociation_chain_ids_chain_ids" ON "SampleNucleicAcidAssociation_chain_ids" (chain_ids);CREATE INDEX "ix_SampleNucleicAcidAssociation_chain_ids_SampleNucleicAcidAssociation_id" ON "SampleNucleicAcidAssociation_chain_ids" ("SampleNucleicAcidAssociation_id");
CREATE TABLE "SampleNucleicAcidAssociation_modifications" (
	"SampleNucleicAcidAssociation_id" INTEGER,
	modifications TEXT,
	PRIMARY KEY ("SampleNucleicAcidAssociation_id", modifications),
	FOREIGN KEY("SampleNucleicAcidAssociation_id") REFERENCES "SampleNucleicAcidAssociation" (id)
);CREATE INDEX "ix_SampleNucleicAcidAssociation_modifications_modifications" ON "SampleNucleicAcidAssociation_modifications" (modifications);CREATE INDEX "ix_SampleNucleicAcidAssociation_modifications_SampleNucleicAcidAssociation_id" ON "SampleNucleicAcidAssociation_modifications" ("SampleNucleicAcidAssociation_id");
CREATE TABLE "SampleComponentInteraction_evidence" (
	"SampleComponentInteraction_id" INTEGER,
	evidence VARCHAR(14),
	PRIMARY KEY ("SampleComponentInteraction_id", evidence),
	FOREIGN KEY("SampleComponentInteraction_id") REFERENCES "SampleComponentInteraction" (id)
);CREATE INDEX "ix_SampleComponentInteraction_evidence_SampleComponentInteraction_id" ON "SampleComponentInteraction_evidence" ("SampleComponentInteraction_id");CREATE INDEX "ix_SampleComponentInteraction_evidence_evidence" ON "SampleComponentInteraction_evidence" (evidence);
CREATE TABLE "ConformationalState_pdb_entries" (
	"ConformationalState_id" INTEGER,
	pdb_entries TEXT,
	PRIMARY KEY ("ConformationalState_id", pdb_entries),
	FOREIGN KEY("ConformationalState_id") REFERENCES "ConformationalState" (id)
);CREATE INDEX "ix_ConformationalState_pdb_entries_ConformationalState_id" ON "ConformationalState_pdb_entries" ("ConformationalState_id");CREATE INDEX "ix_ConformationalState_pdb_entries_pdb_entries" ON "ConformationalState_pdb_entries" (pdb_entries);
CREATE TABLE "ConformationalState_characteristic_features" (
	"ConformationalState_id" INTEGER,
	characteristic_features TEXT,
	PRIMARY KEY ("ConformationalState_id", characteristic_features),
	FOREIGN KEY("ConformationalState_id") REFERENCES "ConformationalState" (id)
);CREATE INDEX "ix_ConformationalState_characteristic_features_ConformationalState_id" ON "ConformationalState_characteristic_features" ("ConformationalState_id");CREATE INDEX "ix_ConformationalState_characteristic_features_characteristic_features" ON "ConformationalState_characteristic_features" (characteristic_features);
CREATE TABLE "AggregatedProteinView_pdb_entries" (
	"AggregatedProteinView_id" TEXT,
	pdb_entries TEXT,
	PRIMARY KEY ("AggregatedProteinView_id", pdb_entries),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_AggregatedProteinView_pdb_entries_AggregatedProteinView_id" ON "AggregatedProteinView_pdb_entries" ("AggregatedProteinView_id");CREATE INDEX "ix_AggregatedProteinView_pdb_entries_pdb_entries" ON "AggregatedProteinView_pdb_entries" (pdb_entries);
CREATE TABLE "ExperimentInstrumentAssociation" (
	id INTEGER NOT NULL,
	experiment_id TEXT NOT NULL,
	instrument_id TEXT NOT NULL,
	role VARCHAR(14),
	"Dataset_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY(experiment_id) REFERENCES "ExperimentRun" (id),
	FOREIGN KEY(instrument_id) REFERENCES "Instrument" (id),
	FOREIGN KEY("Dataset_id") REFERENCES "Dataset" (id)
);CREATE INDEX "ix_ExperimentInstrumentAssociation_id" ON "ExperimentInstrumentAssociation" (id);
CREATE TABLE "TextValue" (
	id INTEGER NOT NULL,
	value TEXT NOT NULL,
	value_cv_id TEXT,
	raw_value TEXT,
	"Sample_id" TEXT,
	"Protein_id" TEXT,
	"ProteinConstruct_id" TEXT,
	"NucleicAcid_id" TEXT,
	"SmallMolecule_id" TEXT,
	"SampleComponent_id" TEXT,
	"SamplePreparation_id" TEXT,
	"Instrument_id" TEXT,
	"CryoEMInstrument_id" TEXT,
	"XRayInstrument_id" TEXT,
	"SANSInstrument_id" TEXT,
	"NMRInstrument_id" TEXT,
	"SAXSInstrument_id" TEXT,
	"BeamlineInstrument_id" TEXT,
	"ExperimentRun_id" TEXT,
	"WorkflowRun_id" TEXT,
	"TiltSeries_id" TEXT,
	"TiltSeriesAlignment_id" TEXT,
	"Tomogram_id" TEXT,
	"SpatialAnnotation_id" TEXT,
	attribute_uid INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id),
	FOREIGN KEY("ProteinConstruct_id") REFERENCES "ProteinConstruct" (id),
	FOREIGN KEY("NucleicAcid_id") REFERENCES "NucleicAcid" (id),
	FOREIGN KEY("SmallMolecule_id") REFERENCES "SmallMolecule" (id),
	FOREIGN KEY("SampleComponent_id") REFERENCES "SampleComponent" (id),
	FOREIGN KEY("SamplePreparation_id") REFERENCES "SamplePreparation" (id),
	FOREIGN KEY("Instrument_id") REFERENCES "Instrument" (id),
	FOREIGN KEY("CryoEMInstrument_id") REFERENCES "CryoEMInstrument" (id),
	FOREIGN KEY("XRayInstrument_id") REFERENCES "XRayInstrument" (id),
	FOREIGN KEY("SANSInstrument_id") REFERENCES "SANSInstrument" (id),
	FOREIGN KEY("NMRInstrument_id") REFERENCES "NMRInstrument" (id),
	FOREIGN KEY("SAXSInstrument_id") REFERENCES "SAXSInstrument" (id),
	FOREIGN KEY("BeamlineInstrument_id") REFERENCES "BeamlineInstrument" (id),
	FOREIGN KEY("ExperimentRun_id") REFERENCES "ExperimentRun" (id),
	FOREIGN KEY("WorkflowRun_id") REFERENCES "WorkflowRun" (id),
	FOREIGN KEY("TiltSeries_id") REFERENCES "TiltSeries" (id),
	FOREIGN KEY("TiltSeriesAlignment_id") REFERENCES "TiltSeriesAlignment" (id),
	FOREIGN KEY("Tomogram_id") REFERENCES "Tomogram" (id),
	FOREIGN KEY("SpatialAnnotation_id") REFERENCES "SpatialAnnotation" (id),
	FOREIGN KEY(attribute_uid) REFERENCES "Attribute" (uid)
);CREATE INDEX "ix_TextValue_id" ON "TextValue" (id);
CREATE TABLE "LigandInteraction" (
	id INTEGER NOT NULL,
	ligand_id TEXT NOT NULL,
	ligand_name TEXT NOT NULL,
	ligand_smiles TEXT,
	binding_affinity FLOAT,
	binding_affinity_type VARCHAR(4),
	binding_affinity_unit VARCHAR(10),
	interaction_type VARCHAR(18),
	is_cofactor BOOLEAN,
	is_drug_like BOOLEAN,
	druggability_score FLOAT,
	interaction_distance FLOAT,
	description TEXT,
	"Sample_id" TEXT,
	"Protein_id" TEXT,
	"FunctionalSite_id" TEXT,
	"AggregatedProteinView_id" TEXT,
	PRIMARY KEY (id),
	FOREIGN KEY("Sample_id") REFERENCES "Sample" (id),
	FOREIGN KEY("Protein_id") REFERENCES "Protein" (id),
	FOREIGN KEY("FunctionalSite_id") REFERENCES "FunctionalSite" (id),
	FOREIGN KEY("AggregatedProteinView_id") REFERENCES "AggregatedProteinView" (id)
);CREATE INDEX "ix_LigandInteraction_id" ON "LigandInteraction" (id);
CREATE TABLE "MeasurementConditions" (
	id TEXT NOT NULL,
	title TEXT,
	description TEXT,
	"BiophysicalProperty_id" INTEGER,
	buffer_composition_id INTEGER,
	ph_id INTEGER,
	ionic_strength_id INTEGER,
	temperature_id INTEGER,
	PRIMARY KEY (id),
	FOREIGN KEY("BiophysicalProperty_id") REFERENCES "BiophysicalProperty" (id),
	FOREIGN KEY(buffer_composition_id) REFERENCES "BufferComposition" (id),
	FOREIGN KEY(ph_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(ionic_strength_id) REFERENCES "QuantityValue" (id),
	FOREIGN KEY(temperature_id) REFERENCES "QuantityValue" (id)
);CREATE INDEX "ix_MeasurementConditions_id" ON "MeasurementConditions" (id);
CREATE TABLE "FunctionalSite_residues" (
	"FunctionalSite_id" TEXT,
	residues TEXT,
	PRIMARY KEY ("FunctionalSite_id", residues),
	FOREIGN KEY("FunctionalSite_id") REFERENCES "FunctionalSite" (id)
);CREATE INDEX "ix_FunctionalSite_residues_residues" ON "FunctionalSite_residues" (residues);CREATE INDEX "ix_FunctionalSite_residues_FunctionalSite_id" ON "FunctionalSite_residues" ("FunctionalSite_id");
CREATE TABLE "FunctionalSite_go_terms" (
	"FunctionalSite_id" TEXT,
	go_terms TEXT,
	PRIMARY KEY ("FunctionalSite_id", go_terms),
	FOREIGN KEY("FunctionalSite_id") REFERENCES "FunctionalSite" (id)
);CREATE INDEX "ix_FunctionalSite_go_terms_go_terms" ON "FunctionalSite_go_terms" (go_terms);CREATE INDEX "ix_FunctionalSite_go_terms_FunctionalSite_id" ON "FunctionalSite_go_terms" ("FunctionalSite_id");
CREATE TABLE "FunctionalSite_publication_ids" (
	"FunctionalSite_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("FunctionalSite_id", publication_ids),
	FOREIGN KEY("FunctionalSite_id") REFERENCES "FunctionalSite" (id)
);CREATE INDEX "ix_FunctionalSite_publication_ids_FunctionalSite_id" ON "FunctionalSite_publication_ids" ("FunctionalSite_id");CREATE INDEX "ix_FunctionalSite_publication_ids_publication_ids" ON "FunctionalSite_publication_ids" (publication_ids);
CREATE TABLE "StructuralFeature_publication_ids" (
	"StructuralFeature_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("StructuralFeature_id", publication_ids),
	FOREIGN KEY("StructuralFeature_id") REFERENCES "StructuralFeature" (id)
);CREATE INDEX "ix_StructuralFeature_publication_ids_publication_ids" ON "StructuralFeature_publication_ids" (publication_ids);CREATE INDEX "ix_StructuralFeature_publication_ids_StructuralFeature_id" ON "StructuralFeature_publication_ids" ("StructuralFeature_id");
CREATE TABLE "ProteinProteinInteraction_interface_residues" (
	"ProteinProteinInteraction_id" TEXT,
	interface_residues TEXT,
	PRIMARY KEY ("ProteinProteinInteraction_id", interface_residues),
	FOREIGN KEY("ProteinProteinInteraction_id") REFERENCES "ProteinProteinInteraction" (id)
);CREATE INDEX "ix_ProteinProteinInteraction_interface_residues_ProteinProteinInteraction_id" ON "ProteinProteinInteraction_interface_residues" ("ProteinProteinInteraction_id");CREATE INDEX "ix_ProteinProteinInteraction_interface_residues_interface_residues" ON "ProteinProteinInteraction_interface_residues" (interface_residues);
CREATE TABLE "ProteinProteinInteraction_partner_interface_residues" (
	"ProteinProteinInteraction_id" TEXT,
	partner_interface_residues TEXT,
	PRIMARY KEY ("ProteinProteinInteraction_id", partner_interface_residues),
	FOREIGN KEY("ProteinProteinInteraction_id") REFERENCES "ProteinProteinInteraction" (id)
);CREATE INDEX "ix_ProteinProteinInteraction_partner_interface_residues_ProteinProteinInteraction_id" ON "ProteinProteinInteraction_partner_interface_residues" ("ProteinProteinInteraction_id");CREATE INDEX "ix_ProteinProteinInteraction_partner_interface_residues_partner_interface_residues" ON "ProteinProteinInteraction_partner_interface_residues" (partner_interface_residues);
CREATE TABLE "ProteinProteinInteraction_interaction_evidence" (
	"ProteinProteinInteraction_id" TEXT,
	interaction_evidence VARCHAR(14),
	PRIMARY KEY ("ProteinProteinInteraction_id", interaction_evidence),
	FOREIGN KEY("ProteinProteinInteraction_id") REFERENCES "ProteinProteinInteraction" (id)
);CREATE INDEX "ix_ProteinProteinInteraction_interaction_evidence_ProteinProteinInteraction_id" ON "ProteinProteinInteraction_interaction_evidence" ("ProteinProteinInteraction_id");CREATE INDEX "ix_ProteinProteinInteraction_interaction_evidence_interaction_evidence" ON "ProteinProteinInteraction_interaction_evidence" (interaction_evidence);
CREATE TABLE "ProteinProteinInteraction_publication_ids" (
	"ProteinProteinInteraction_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("ProteinProteinInteraction_id", publication_ids),
	FOREIGN KEY("ProteinProteinInteraction_id") REFERENCES "ProteinProteinInteraction" (id)
);CREATE INDEX "ix_ProteinProteinInteraction_publication_ids_publication_ids" ON "ProteinProteinInteraction_publication_ids" (publication_ids);CREATE INDEX "ix_ProteinProteinInteraction_publication_ids_ProteinProteinInteraction_id" ON "ProteinProteinInteraction_publication_ids" ("ProteinProteinInteraction_id");
CREATE TABLE "MutationEffect_publication_ids" (
	"MutationEffect_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("MutationEffect_id", publication_ids),
	FOREIGN KEY("MutationEffect_id") REFERENCES "MutationEffect" (id)
);CREATE INDEX "ix_MutationEffect_publication_ids_MutationEffect_id" ON "MutationEffect_publication_ids" ("MutationEffect_id");CREATE INDEX "ix_MutationEffect_publication_ids_publication_ids" ON "MutationEffect_publication_ids" (publication_ids);
CREATE TABLE "PostTranslationalModification_publication_ids" (
	"PostTranslationalModification_id" TEXT,
	publication_ids TEXT,
	PRIMARY KEY ("PostTranslationalModification_id", publication_ids),
	FOREIGN KEY("PostTranslationalModification_id") REFERENCES "PostTranslationalModification" (id)
);CREATE INDEX "ix_PostTranslationalModification_publication_ids_PostTranslationalModification_id" ON "PostTranslationalModification_publication_ids" ("PostTranslationalModification_id");CREATE INDEX "ix_PostTranslationalModification_publication_ids_publication_ids" ON "PostTranslationalModification_publication_ids" (publication_ids);
CREATE TABLE "LigandInteraction_binding_site_residues" (
	"LigandInteraction_id" INTEGER,
	binding_site_residues TEXT,
	PRIMARY KEY ("LigandInteraction_id", binding_site_residues),
	FOREIGN KEY("LigandInteraction_id") REFERENCES "LigandInteraction" (id)
);CREATE INDEX "ix_LigandInteraction_binding_site_residues_binding_site_residues" ON "LigandInteraction_binding_site_residues" (binding_site_residues);CREATE INDEX "ix_LigandInteraction_binding_site_residues_LigandInteraction_id" ON "LigandInteraction_binding_site_residues" ("LigandInteraction_id");
