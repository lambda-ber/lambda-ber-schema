"""Smoke tests for the technique animations in media/animations/.

The structural check runs everywhere. The rest need the optional ``media``
dependency group (``uv sync --group media``) and are skipped without it, so CI,
which installs only ``--dev``, is unaffected.
"""
import subprocess
import sys
from pathlib import Path

import pytest

ANIM_DIR = Path(__file__).resolve().parents[1] / "media" / "animations"
SCRIPTS = sorted(ANIM_DIR.glob("create_*.py"))


def test_scripts_found():
    assert len(SCRIPTS) >= 14


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.stem)
def test_script_uses_shared_cli(script):
    """Every script parses the shared options and saves through anim_cli."""
    text = script.read_text()
    compile(text, str(script), "exec")
    assert "from anim_cli import parse_args, save" in text
    assert "parse_args(" in text
    assert "save(ani, fig, args," in text


@pytest.fixture
def anim_cli(monkeypatch):
    pytest.importorskip("matplotlib")
    monkeypatch.syspath_prepend(str(ANIM_DIR))
    import anim_cli

    return anim_cli


def test_parse_args_defaults(anim_cli):
    args = anim_cli.parse_args("t", fps=15, gif_dpi=120, argv=[])
    assert (args.format, args.fps, args.dpi, args.outdir) == ("gif", 15, 120, None)


def test_parse_args_overrides(anim_cli, monkeypatch):
    monkeypatch.setattr(anim_cli.writers, "is_available", lambda name: True)
    args = anim_cli.parse_args("t", fps=15, argv=["--format", "mp4", "--fps", "5", "--dpi", "40"])
    assert (args.format, args.fps, args.dpi) == ("mp4", 5, 40)
    assert anim_cli.parse_args("t", fps=15, argv=["--format", "mp4"]).dpi == 150


@pytest.mark.parametrize("value", ["0", "-3", "x"])
def test_parse_args_rejects_bad_numbers(anim_cli, value):
    with pytest.raises(SystemExit):
        anim_cli.parse_args("t", fps=15, argv=["--fps", value])


def test_mp4_without_ffmpeg_exits_with_message(anim_cli, monkeypatch, capsys):
    monkeypatch.setattr(anim_cli.writers, "is_available", lambda name: False)
    with pytest.raises(SystemExit) as exc:
        anim_cli.parse_args("t", fps=15, argv=["--format", "mp4"])
    assert exc.value.code == 2
    assert "ffmpeg" in capsys.readouterr().err


def test_render_one_gif(tmp_path):
    """Render one script end to end at low resolution."""
    pytest.importorskip("matplotlib")
    pytest.importorskip("PIL")
    script = ANIM_DIR / "create_mx_video.py"
    subprocess.run(
        [sys.executable, str(script), "--dpi", "20", "--fps", "5", "--outdir", str(tmp_path)],
        check=True, capture_output=True, timeout=300,
    )
    out = tmp_path / "macromolecular_crystallography.gif"
    assert out.stat().st_size > 0
