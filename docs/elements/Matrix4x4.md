

# Class: Matrix4x4 


_A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12 is row 1, column 2, and so on to m44. A source's nested list [[a, b, c, d], ...] fills m11, m12, m13, m14 from its first row._





URI: [lambda:Matrix4x4](http://w3id.org/lambda/Matrix4x4)





```mermaid
 classDiagram
    class Matrix4x4
    click Matrix4x4 href "../Matrix4x4/"
      Matrix4x4 : m11
        
      Matrix4x4 : m12
        
      Matrix4x4 : m13
        
      Matrix4x4 : m14
        
      Matrix4x4 : m21
        
      Matrix4x4 : m22
        
      Matrix4x4 : m23
        
      Matrix4x4 : m24
        
      Matrix4x4 : m31
        
      Matrix4x4 : m32
        
      Matrix4x4 : m33
        
      Matrix4x4 : m34
        
      Matrix4x4 : m41
        
      Matrix4x4 : m42
        
      Matrix4x4 : m43
        
      Matrix4x4 : m44
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [m11](m11.md) | 1 <br/> [Float](Float.md) | Row 1, column 1 | direct |
| [m12](m12.md) | 1 <br/> [Float](Float.md) | Row 1, column 2 | direct |
| [m13](m13.md) | 1 <br/> [Float](Float.md) | Row 1, column 3 | direct |
| [m14](m14.md) | 1 <br/> [Float](Float.md) | Row 1, column 4 | direct |
| [m21](m21.md) | 1 <br/> [Float](Float.md) | Row 2, column 1 | direct |
| [m22](m22.md) | 1 <br/> [Float](Float.md) | Row 2, column 2 | direct |
| [m23](m23.md) | 1 <br/> [Float](Float.md) | Row 2, column 3 | direct |
| [m24](m24.md) | 1 <br/> [Float](Float.md) | Row 2, column 4 | direct |
| [m31](m31.md) | 1 <br/> [Float](Float.md) | Row 3, column 1 | direct |
| [m32](m32.md) | 1 <br/> [Float](Float.md) | Row 3, column 2 | direct |
| [m33](m33.md) | 1 <br/> [Float](Float.md) | Row 3, column 3 | direct |
| [m34](m34.md) | 1 <br/> [Float](Float.md) | Row 3, column 4 | direct |
| [m41](m41.md) | 1 <br/> [Float](Float.md) | Row 4, column 1 | direct |
| [m42](m42.md) | 1 <br/> [Float](Float.md) | Row 4, column 2 | direct |
| [m43](m43.md) | 1 <br/> [Float](Float.md) | Row 4, column 3 | direct |
| [m44](m44.md) | 1 <br/> [Float](Float.md) | Row 4, column 4 | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [TiltSeriesAlignment](TiltSeriesAlignment.md) | [affine_transformation_matrix](affine_transformation_matrix.md) | range | [Matrix4x4](Matrix4x4.md) |







## Comments

* One named slot per cell rather than a list: in the Turtle and SQL outputs a list of floats loses its order and repeated values, and the LinkML array extension does not load in the Python dataclasses that make test uses (tried at LinkML 1.9.4 and 1.12.1; linkml/linkml#4375).

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | lambda:Matrix4x4 |
| native | lambda:Matrix4x4 |






## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Matrix4x4
description: 'A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12
  is row 1, column 2, and so on to m44. A source''s nested list [[a, b, c, d], ...]
  fills m11, m12, m13, m14 from its first row.'
comments:
- 'One named slot per cell rather than a list: in the Turtle and SQL outputs a list
  of floats loses its order and repeated values, and the LinkML array extension does
  not load in the Python dataclasses that make test uses (tried at LinkML 1.9.4 and
  1.12.1; linkml/linkml#4375).'
from_schema: http://w3id.org/lambda/
attributes:
  m11:
    name: m11
    description: Row 1, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m12:
    name: m12
    description: Row 1, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m13:
    name: m13
    description: Row 1, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m14:
    name: m14
    description: Row 1, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m21:
    name: m21
    description: Row 2, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m22:
    name: m22
    description: Row 2, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m23:
    name: m23
    description: Row 2, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m24:
    name: m24
    description: Row 2, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m31:
    name: m31
    description: Row 3, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m32:
    name: m32
    description: Row 3, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m33:
    name: m33
    description: Row 3, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m34:
    name: m34
    description: Row 3, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m41:
    name: m41
    description: Row 4, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m42:
    name: m42
    description: Row 4, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m43:
    name: m43
    description: Row 4, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m44:
    name: m44
    description: Row 4, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    domain_of:
    - Matrix4x4
    range: float
    required: true

```
</details>

### Induced

<details>
```yaml
name: Matrix4x4
description: 'A 4x4 matrix of floats, one slot per cell: m11 is row 1, column 1, m12
  is row 1, column 2, and so on to m44. A source''s nested list [[a, b, c, d], ...]
  fills m11, m12, m13, m14 from its first row.'
comments:
- 'One named slot per cell rather than a list: in the Turtle and SQL outputs a list
  of floats loses its order and repeated values, and the LinkML array extension does
  not load in the Python dataclasses that make test uses (tried at LinkML 1.9.4 and
  1.12.1; linkml/linkml#4375).'
from_schema: http://w3id.org/lambda/
attributes:
  m11:
    name: m11
    description: Row 1, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m11
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m12:
    name: m12
    description: Row 1, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m12
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m13:
    name: m13
    description: Row 1, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m13
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m14:
    name: m14
    description: Row 1, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m14
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m21:
    name: m21
    description: Row 2, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m21
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m22:
    name: m22
    description: Row 2, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m22
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    - Matrix2x2
    range: float
    required: true
  m23:
    name: m23
    description: Row 2, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m23
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m24:
    name: m24
    description: Row 2, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m24
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m31:
    name: m31
    description: Row 3, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m31
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m32:
    name: m32
    description: Row 3, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m32
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m33:
    name: m33
    description: Row 3, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m33
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m34:
    name: m34
    description: Row 3, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m34
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m41:
    name: m41
    description: Row 4, column 1
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m41
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m42:
    name: m42
    description: Row 4, column 2
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m42
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m43:
    name: m43
    description: Row 4, column 3
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m43
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true
  m44:
    name: m44
    description: Row 4, column 4
    from_schema: http://w3id.org/lambda/
    rank: 1000
    alias: m44
    owner: Matrix4x4
    domain_of:
    - Matrix4x4
    range: float
    required: true

```
</details>