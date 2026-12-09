

# Class: Publication 


_A journal article, book chapter or preprint describing a study. Identified by DOI (doi:10.1038/s41422-022-00680-4) where one exists, else by PubMed id (pmid:35726088), else by an id local to the source. The inherited title is the article title._





URI: [lambda:Publication](http://w3id.org/lambda/Publication)





```mermaid
 classDiagram
    class Publication
    click Publication href "../Publication/"
      NamedThing <|-- Publication
        click NamedThing href "../NamedThing/"
      
      Publication : authors
        
      Publication : book_isbn
        
      Publication : book_publisher
        
      Publication : book_publisher_city
        
      Publication : book_title
        
      Publication : description
        
      Publication : doi
        
      Publication : id
        
      Publication : issue
        
      Publication : journal
        
      Publication : journal_abbreviation
        
      Publication : journal_country
        
      Publication : journal_issn
        
      Publication : language
        
      Publication : page_first
        
      Publication : page_last
        
      Publication : pubmed_id
        
      Publication : title
        
      Publication : unpublished
        
      Publication : volume
        
      Publication : year
        
      
```





## Inheritance
* [NamedThing](NamedThing.md)
    * **Publication**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [doi](doi.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | DOI as a CURIE (doi:10 | direct |
| [pubmed_id](pubmed_id.md) | 0..1 <br/> [Uriorcurie](Uriorcurie.md) | PubMed id as a CURIE (pmid:35726088) | direct |
| [authors](authors.md) | * <br/> [String](String.md) | Author names in publication order, as the source writes them ('Liu, H | direct |
| [journal](journal.md) | 0..1 <br/> [String](String.md) | Full journal name | direct |
| [journal_abbreviation](journal_abbreviation.md) | 0..1 <br/> [String](String.md) | Journal abbreviation as the source gives it ('Cell Res | direct |
| [journal_issn](journal_issn.md) | 0..1 <br/> [String](String.md) | Journal ISSN | direct |
| [journal_country](journal_country.md) | 0..1 <br/> [String](String.md) | Country of the journal's publisher, as the source records it | direct |
| [volume](volume.md) | 0..1 <br/> [String](String.md) |  | direct |
| [issue](issue.md) | 0..1 <br/> [String](String.md) |  | direct |
| [page_first](page_first.md) | 0..1 <br/> [String](String.md) |  | direct |
| [page_last](page_last.md) | 0..1 <br/> [String](String.md) |  | direct |
| [year](year.md) | 0..1 <br/> [Integer](Integer.md) |  | direct |
| [language](language.md) | 0..1 <br/> [String](String.md) |  | direct |
| [book_title](book_title.md) | 0..1 <br/> [String](String.md) | For a chapter, the title of the book | direct |
| [book_publisher](book_publisher.md) | 0..1 <br/> [String](String.md) |  | direct |
| [book_publisher_city](book_publisher_city.md) | 0..1 <br/> [String](String.md) |  | direct |
| [book_isbn](book_isbn.md) | 0..1 <br/> [String](String.md) |  | direct |
| [unpublished](unpublished.md) | 0..1 <br/> [Boolean](Boolean.md) | True when the source records the publication as not yet published ('To be pub... | direct |
| [id](id.md) | 1 <br/> [Uriorcurie](Uriorcurie.md) | Globally unique identifier as an IRI or CURIE for machine processing and exte... | [NamedThing](NamedThing.md) |
| [title](title.md) | 0..1 <br/> [String](String.md) | A human-readable name or title for this entity | [NamedThing](NamedThing.md) |
| [description](description.md) | 0..1 <br/> [String](String.md) | A detailed textual description of this entity | [NamedThing](NamedThing.md) |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Dataset](Dataset.md) | [publications](publications.md) | range | [Publication](Publication.md) |
| [StudyPublicationAssociation](StudyPublicationAssociation.md) | [publication_id](publication_id.md) | range | [Publication](Publication.md) |







## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Publication |
| native | lambda:Publication |
| exact | schema:ScholarlyArticle |
| related | mmCIF:_citation |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Publication
description: A journal article, book chapter or preprint describing a study. Identified
  by DOI (doi:10.1038/s41422-022-00680-4) where one exists, else by PubMed id (pmid:35726088),
  else by an id local to the source. The inherited title is the article title.
from_schema: http://w3id.org/lambda/
exact_mappings:
- schema:ScholarlyArticle
related_mappings:
- mmCIF:_citation
is_a: NamedThing
attributes:
  doi:
    name: doi
    description: DOI as a CURIE (doi:10.1038/s41422-022-00680-4)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.pdbx_database_id_DOI
    rank: 1000
    domain_of:
    - Publication
    range: uriorcurie
  pubmed_id:
    name: pubmed_id
    description: PubMed id as a CURIE (pmid:35726088)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.pdbx_database_id_PubMed
    rank: 1000
    domain_of:
    - Publication
    range: uriorcurie
  authors:
    name: authors
    description: Author names in publication order, as the source writes them ('Liu,
      H.')
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
    multivalued: true
  journal:
    name: journal
    description: Full journal name
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.journal_full
    rank: 1000
    domain_of:
    - Publication
    range: string
  journal_abbreviation:
    name: journal_abbreviation
    description: Journal abbreviation as the source gives it ('Cell Res.')
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.journal_abbrev
    rank: 1000
    domain_of:
    - Publication
    range: string
  journal_issn:
    name: journal_issn
    description: Journal ISSN
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  journal_country:
    name: journal_country
    description: Country of the journal's publisher, as the source records it
    comments:
    - This is where the journal is published, not where the authors work
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  volume:
    name: volume
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  issue:
    name: issue
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  page_first:
    name: page_first
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  page_last:
    name: page_last
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  year:
    name: year
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: integer
  language:
    name: language
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  book_title:
    name: book_title
    description: For a chapter, the title of the book
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  book_publisher:
    name: book_publisher
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  book_publisher_city:
    name: book_publisher_city
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  book_isbn:
    name: book_isbn
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: string
  unpublished:
    name: unpublished
    description: True when the source records the publication as not yet published
      ('To be published')
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Publication
    range: boolean

```
</details>

### Induced

<details>
```yaml
name: Publication
description: A journal article, book chapter or preprint describing a study. Identified
  by DOI (doi:10.1038/s41422-022-00680-4) where one exists, else by PubMed id (pmid:35726088),
  else by an id local to the source. The inherited title is the article title.
from_schema: http://w3id.org/lambda/
exact_mappings:
- schema:ScholarlyArticle
related_mappings:
- mmCIF:_citation
is_a: NamedThing
attributes:
  doi:
    name: doi
    description: DOI as a CURIE (doi:10.1038/s41422-022-00680-4)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.pdbx_database_id_DOI
    rank: 1000
    alias: doi
    owner: Publication
    domain_of:
    - Publication
    range: uriorcurie
  pubmed_id:
    name: pubmed_id
    description: PubMed id as a CURIE (pmid:35726088)
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.pdbx_database_id_PubMed
    rank: 1000
    alias: pubmed_id
    owner: Publication
    domain_of:
    - Publication
    range: uriorcurie
  authors:
    name: authors
    description: Author names in publication order, as the source writes them ('Liu,
      H.')
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: authors
    owner: Publication
    domain_of:
    - Publication
    range: string
    multivalued: true
  journal:
    name: journal
    description: Full journal name
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.journal_full
    rank: 1000
    alias: journal
    owner: Publication
    domain_of:
    - Publication
    range: string
  journal_abbreviation:
    name: journal_abbreviation
    description: Journal abbreviation as the source gives it ('Cell Res.')
    from_schema: http://w3id.org/lambda/
    exact_mappings:
    - mmCIF:_citation.journal_abbrev
    rank: 1000
    alias: journal_abbreviation
    owner: Publication
    domain_of:
    - Publication
    range: string
  journal_issn:
    name: journal_issn
    description: Journal ISSN
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: journal_issn
    owner: Publication
    domain_of:
    - Publication
    range: string
  journal_country:
    name: journal_country
    description: Country of the journal's publisher, as the source records it
    comments:
    - This is where the journal is published, not where the authors work
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: journal_country
    owner: Publication
    domain_of:
    - Publication
    range: string
  volume:
    name: volume
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: volume
    owner: Publication
    domain_of:
    - Publication
    range: string
  issue:
    name: issue
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: issue
    owner: Publication
    domain_of:
    - Publication
    range: string
  page_first:
    name: page_first
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: page_first
    owner: Publication
    domain_of:
    - Publication
    range: string
  page_last:
    name: page_last
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: page_last
    owner: Publication
    domain_of:
    - Publication
    range: string
  year:
    name: year
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: year
    owner: Publication
    domain_of:
    - Publication
    range: integer
  language:
    name: language
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: language
    owner: Publication
    domain_of:
    - Publication
    range: string
  book_title:
    name: book_title
    description: For a chapter, the title of the book
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: book_title
    owner: Publication
    domain_of:
    - Publication
    range: string
  book_publisher:
    name: book_publisher
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: book_publisher
    owner: Publication
    domain_of:
    - Publication
    range: string
  book_publisher_city:
    name: book_publisher_city
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: book_publisher_city
    owner: Publication
    domain_of:
    - Publication
    range: string
  book_isbn:
    name: book_isbn
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: book_isbn
    owner: Publication
    domain_of:
    - Publication
    range: string
  unpublished:
    name: unpublished
    description: True when the source records the publication as not yet published
      ('To be published')
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: unpublished
    owner: Publication
    domain_of:
    - Publication
    range: boolean
  id:
    name: id
    description: Globally unique identifier as an IRI or CURIE for machine processing
      and external references. Used for linking data across systems and semantic web
      integration.
    from_schema: http://w3id.org/lambda/
    rank: 1000
    identifier: true
    alias: id
    owner: Publication
    domain_of:
    - NamedThing
    - Attribute
    range: uriorcurie
    required: true
  title:
    name: title
    description: A human-readable name or title for this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    slot_uri: dcterms:title
    alias: title
    owner: Publication
    domain_of:
    - NamedThing
    range: string
  description:
    name: description
    description: A detailed textual description of this entity
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: description
    owner: Publication
    domain_of:
    - NamedThing
    - AttributeGroup
    - SampleComponentInteraction
    range: string

```
</details>