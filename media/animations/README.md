# BER Bioimaging Resources Technique Animations

Standalone matplotlib scripts that render explanatory animations of the
techniques covered by BER Bioimaging Resources. The original drafts were generated with Gemini (2026-12-01).

## Usage

```
python create_xas_video.py                    # GIF (default)
python create_xas_video.py --format mp4       # H.264 MP4
python create_xas_video.py --outdir /some/dir # default: this folder
python create_xas_video.py --fps 10 --dpi 80  # override frame rate / resolution
```

Every script takes the same options:

| Option | Default | Meaning |
|---|---|---|
| `--format {gif,mp4}` | `gif` | Output format |
| `--outdir DIR` | the script's folder | Where to write the file |
| `--fps N` | the script's own (10–25) | Frames per second |
| `--dpi N` | the script's own: 100 or 120 for GIF, 150 for MP4 | Resolution; pixel size = figure size × dpi |

To render them all at once, use `render_all.sh`:

```
./render_all.sh                          # all GIFs into this folder
./render_all.sh --format mp4             # all MP4s
./render_all.sh --format both -j 8       # GIF + MP4, 8 in parallel
./render_all.sh --outdir /some/dir --python /path/to/python
./render_all.sh --fps 10 --dpi 80        # same override applied to every script
```

From the repository root, `make animations` runs `render_all.sh` with its
defaults; pass options with `make animations ANIM_ARGS="--format mp4 -j 8"`.
It is not part of `make test`.

`render_all.sh` uses `python` if it is on PATH, else `python3`; `--python`
overrides both. It runs 4 scripts in parallel by default. It prints `ok`/`FAIL` for each
render, saves a log for every failure under `<outdir>/logs/`, and exits
non-zero if any render failed.

GIFs are written with Pillow. MP4s are written with ffmpeg, which must be
on PATH; a script asked for MP4 without it stops with a message saying so.
The codec is H.264: ffmpeg uses whichever H.264 encoder it was built with
(`libx264`, `libopenh264`, ...), in `yuv420p` so the files play in browsers
and PowerPoint. H.264 needs even frame dimensions; matplotlib rounds the
figure to the nearest even pixel size when a `--dpi` value would give an
odd width or height.
GIF frame timing is stored in 10 ms steps, so e.g. 15 fps plays as ~16.7 fps.

Renders written into this folder are git-ignored. The published example
GIFs live in `examples/` (see [Examples](#examples)) and are tracked. To
refresh them after changing a script:

```
./render_all.sh --format gif --outdir examples
```

## Shared helper

The command line and save code lives in `anim_cli.py`, not in each script.
A script calls `parse_args()` once at the top with its own defaults, and
`save()` once at the end:

```python
from anim_cli import parse_args, save

args = parse_args("Render the XAS spectrum scan animation.", fps=25)  # gif_dpi=100, mp4_dpi=150
...
ani = FuncAnimation(fig, update, frames=n_frames, interval=40, blit=True)
save(ani, fig, args, "xas_spectrum_scan")  # -> <outdir>/xas_spectrum_scan.<gif|mp4>
```

To add an animation, name it `create_<something>_video.py` and follow that
pattern. `render_all.sh` picks up every `create_*.py` automatically.

## Scripts

| Script | Output name | Technique |
|---|---|---|
| `create_ct_video.py` | `micro_ct_soil_roots_pores` | Micro-CT of soil, roots and pores |
| `create_cryoem_video.py` | `cryo_em_acquisition` | Cryo-EM single-particle acquisition |
| `create_cryo_et_video.py` | `cryo_et_tomography` | Cryo-electron tomography tilt series |
| `create_fib_cryo_et_video.py` | `cryo_fib_et_voxels` | Cryo-FIB milling + cryo-ET |
| `create_mx_video.py` | `macromolecular_crystallography` | Macromolecular crystallography |
| `create_fragment_screening_video.py` | `mx_fragment_screening` | MX fragment screening |
| `create_ft_ssx_video.py` | `fixed_target_serial_crystallography` | Fixed-target serial crystallography |
| `create_nmx_video.py` | `nmx_neutron_crystallography` | Neutron macromolecular crystallography |
| `create_sans_video.py` | `sans_scattering` | Small-angle neutron scattering |
| `create_sec_saxs_video.py` | `sec_saxs_elution` | SEC-SAXS |
| `create_xas_video.py` | `xas_spectrum_scan` | X-ray absorption spectroscopy |
| `create_metallo_xas_video.py` | `metalloenzyme_bio_xas` | Metalloenzyme bio-XAS |
| `create_xfm_video.py` | `xfm_root_flyscan` | X-ray fluorescence microscopy fly-scan |
| `create_orchestration_video.py` | `federated_bridge_architecture` | Federated data-bridge architecture |

## Examples

Rendered GIFs at each script's default settings (`examples/`).

### Micro-CT of soil, roots and pores

`create_ct_video.py`

![Micro-CT of soil, roots and pores](examples/micro_ct_soil_roots_pores.gif)

### Cryo-EM single-particle acquisition

`create_cryoem_video.py`

![Cryo-EM single-particle acquisition](examples/cryo_em_acquisition.gif)

### Cryo-electron tomography tilt series

`create_cryo_et_video.py`

![Cryo-electron tomography tilt series](examples/cryo_et_tomography.gif)

### Cryo-FIB milling + cryo-ET

`create_fib_cryo_et_video.py`

![Cryo-FIB milling + cryo-ET](examples/cryo_fib_et_voxels.gif)

### Macromolecular crystallography

`create_mx_video.py`

![Macromolecular crystallography](examples/macromolecular_crystallography.gif)

### MX fragment screening

`create_fragment_screening_video.py`

![MX fragment screening](examples/mx_fragment_screening.gif)

### Fixed-target serial crystallography

`create_ft_ssx_video.py`

![Fixed-target serial crystallography](examples/fixed_target_serial_crystallography.gif)

### Neutron macromolecular crystallography

`create_nmx_video.py`

![Neutron macromolecular crystallography](examples/nmx_neutron_crystallography.gif)

### Small-angle neutron scattering

`create_sans_video.py`

![Small-angle neutron scattering](examples/sans_scattering.gif)

### SEC-SAXS

`create_sec_saxs_video.py`

![SEC-SAXS](examples/sec_saxs_elution.gif)

### X-ray absorption spectroscopy

`create_xas_video.py`

![X-ray absorption spectroscopy](examples/xas_spectrum_scan.gif)

### Metalloenzyme bio-XAS

`create_metallo_xas_video.py`

![Metalloenzyme bio-XAS](examples/metalloenzyme_bio_xas.gif)

### X-ray fluorescence microscopy fly-scan

`create_xfm_video.py`

![X-ray fluorescence microscopy fly-scan](examples/xfm_root_flyscan.gif)

### Federated data-bridge architecture

`create_orchestration_video.py`

![Federated data-bridge architecture](examples/federated_bridge_architecture.gif)
