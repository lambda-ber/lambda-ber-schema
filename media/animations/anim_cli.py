"""Shared command line and save logic for the create_*.py animation scripts.

Each script calls ``parse_args`` once at the top, with its own frame rate
and dpi defaults, and ``save`` once at the end:

    from anim_cli import parse_args, save

    args = parse_args("Render the XAS spectrum scan animation.", fps=25)
    ...
    ani = FuncAnimation(fig, update, frames=n_frames, interval=40, blit=True)
    save(ani, fig, args, "xas_spectrum_scan")

Options common to every script: --format {gif,mp4}, --outdir DIR,
--fps N, --dpi N. See README.md.
"""
import argparse
import os
import sys

import matplotlib.pyplot as plt
from matplotlib.animation import writers

FORMATS = ("gif", "mp4")


def _positive_int(text):
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"must be a positive integer, got {text!r}")
    if value <= 0:
        raise argparse.ArgumentTypeError(f"must be a positive integer, got {text!r}")
    return value


def _script_dir():
    """Directory of the script being run (falls back to this module's folder)."""
    main_file = getattr(sys.modules.get("__main__"), "__file__", None)
    return os.path.dirname(os.path.abspath(main_file or __file__))


def parse_args(description, fps, gif_dpi=100, mp4_dpi=150, argv=None):
    """Parse the common options and resolve the frame rate and dpi.

    ``fps``, ``gif_dpi`` and ``mp4_dpi`` are the script's defaults, used when
    --fps / --dpi are not given. The returned namespace has ``format``,
    ``outdir``, and the resolved ``fps`` and ``dpi``.
    """
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--format", choices=FORMATS, default="gif",
                        help="output format (default: gif)")
    parser.add_argument("--outdir", default=None,
                        help="output directory (default: the script's directory)")
    parser.add_argument("--fps", type=_positive_int, default=None,
                        help=f"frames per second (default: {fps})")
    parser.add_argument("--dpi", type=_positive_int, default=None,
                        help=f"resolution in dots per inch "
                             f"(default: {gif_dpi} for gif, {mp4_dpi} for mp4)")
    args = parser.parse_args(argv)
    if args.format == "mp4" and not writers.is_available("ffmpeg"):
        parser.exit(2, "error: MP4 output needs ffmpeg on PATH "
                       "(or use --format gif)\n")
    args.fps = args.fps or fps
    args.dpi = args.dpi or (mp4_dpi if args.format == "mp4" else gif_dpi)
    return args


def save(ani, fig, args, name):
    """Write ``ani`` to <outdir>/<name>.<format> and close ``fig``.

    GIFs use Pillow. MP4s use ffmpeg with the "h264" codec, so ffmpeg picks
    whichever H.264 encoder it was built with (libx264, libopenh264, ...).
    For h264, matplotlib rounds the frame to even dimensions and adds
    ``-pix_fmt yuv420p``, so the files play in browsers and PowerPoint.
    Returns the output path.
    """
    out_dir = args.outdir or _script_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"{name}.{args.format}")
    print(f"Saving {args.format.upper()} ({args.fps} fps, {args.dpi} dpi) to:",
          out_path, flush=True)
    if args.format == "mp4":
        ani.save(out_path, writer="ffmpeg", codec="h264",
                 fps=args.fps, dpi=args.dpi)
    else:
        ani.save(out_path, writer="pillow", fps=args.fps, dpi=args.dpi)
    plt.close(fig)
    print("Finished!", flush=True)
    return out_path
