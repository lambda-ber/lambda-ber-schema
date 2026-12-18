

# Class: Matrix2x2 


_A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first row, m21 and m22 the second. A source's nested list [[a, b], [c, d]] is m11: a, m12: b, m21: c, m22: d._





URI: [lambda:Matrix2x2](http://w3id.org/lambda/Matrix2x2)





```mermaid
 classDiagram
    class Matrix2x2
    click Matrix2x2 href "../Matrix2x2/"
      Matrix2x2 : m11
        
      Matrix2x2 : m12
        
      Matrix2x2 : m21
        
      Matrix2x2 : m22
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [m11](m11.md) | 1 <br/> [Float](Float.md) | Row 1, column 1 | direct |
| [m12](m12.md) | 1 <br/> [Float](Float.md) | Row 1, column 2 | direct |
| [m21](m21.md) | 1 <br/> [Float](Float.md) | Row 2, column 1 | direct |
| [m22](m22.md) | 1 <br/> [Float](Float.md) | Row 2, column 2 | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [TiltSeriesAlignmentParameters](TiltSeriesAlignmentParameters.md) | [in_plane_rotation](in_plane_rotation.md) | range | [Matrix2x2](Matrix2x2.md) |







## Comments

* Named cells for the reason given on Matrix4x4.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Matrix2x2 |
| native | lambda:Matrix2x2 |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Matrix2x2
description: 'A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first
  row, m21 and m22 the second. A source''s nested list [[a, b], [c, d]] is m11: a,
  m12: b, m21: c, m22: d.'
comments:
- Named cells for the reason given on Matrix4x4.
from_schema: http://w3id.org/lambda/
attributes:
  m11:
    name: m11
    description: Row 1, column 1
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m12:
    name: m12
    description: Row 1, column 2
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m21:
    name: m21
    description: Row 2, column 1
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m22:
    name: m22
    description: Row 2, column 2
    from_schema: http://w3id.org/lambda/
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true

```
</details>

### Induced

<details>
```yaml
name: Matrix2x2
description: 'A 2x2 matrix of floats, one slot per cell: m11 and m12 are the first
  row, m21 and m22 the second. A source''s nested list [[a, b], [c, d]] is m11: a,
  m12: b, m21: c, m22: d.'
comments:
- Named cells for the reason given on Matrix4x4.
from_schema: http://w3id.org/lambda/
attributes:
  m11:
    name: m11
    description: Row 1, column 1
    from_schema: http://w3id.org/lambda/
    alias: m11
    owner: Matrix2x2
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m12:
    name: m12
    description: Row 1, column 2
    from_schema: http://w3id.org/lambda/
    alias: m12
    owner: Matrix2x2
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m21:
    name: m21
    description: Row 2, column 1
    from_schema: http://w3id.org/lambda/
    alias: m21
    owner: Matrix2x2
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m22:
    name: m22
    description: Row 2, column 2
    from_schema: http://w3id.org/lambda/
    alias: m22
    owner: Matrix2x2
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true

```
</details>