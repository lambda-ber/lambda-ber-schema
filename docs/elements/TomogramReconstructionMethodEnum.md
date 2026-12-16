# Enum: TomogramReconstructionMethodEnum 




_Algorithm used to reconstruct a tomogram_



URI: [lambda:TomogramReconstructionMethodEnum](http://w3id.org/lambda/TomogramReconstructionMethodEnum)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| wbp | None | Weighted back-projection |
| sart | None | Simultaneous algebraic reconstruction technique |
| sirt | None | Simultaneous iterative reconstruction technique |
| fourier_space | None | Fourier-space reconstruction |
| unknown | None | The source states that the method is not known; leave the field unset when th... |








## Comments

* Values are the Biohub CryoET Data Portal's (SART, Fourier Space, SIRT, WBP, Unknown), lower-cased with underscores, with its definitions.

## Identifier and Mapping Information






### Schema Source


* from schema: http://w3id.org/lambda/






## LinkML Source

<details>
```yaml
name: TomogramReconstructionMethodEnum
description: Algorithm used to reconstruct a tomogram
comments:
- Values are the Biohub CryoET Data Portal's (SART, Fourier Space, SIRT, WBP, Unknown),
  lower-cased with underscores, with its definitions.
from_schema: http://w3id.org/lambda/
rank: 1000
permissible_values:
  wbp:
    text: wbp
    description: Weighted back-projection
    exact_mappings:
    - cdp:tomogram_reconstruction_method_enum.WBP
  sart:
    text: sart
    description: Simultaneous algebraic reconstruction technique
    exact_mappings:
    - cdp:tomogram_reconstruction_method_enum.SART
  sirt:
    text: sirt
    description: Simultaneous iterative reconstruction technique
    exact_mappings:
    - cdp:tomogram_reconstruction_method_enum.SIRT
  fourier_space:
    text: fourier_space
    description: Fourier-space reconstruction
    exact_mappings:
    - cdp:tomogram_reconstruction_method_enum.Fourier%20Space
  unknown:
    text: unknown
    description: The source states that the method is not known; leave the field unset
      when the source says nothing
    exact_mappings:
    - cdp:tomogram_reconstruction_method_enum.Unknown

```
</details>