import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the sec saxs elution animation.", fps=15)

fig = plt.figure(figsize=(11, 4.8))
gs = fig.add_gridspec(2, 2, width_ratios=(1.35, 1.15), height_ratios=(1.0, 1.15), wspace=0.28, hspace=0.42)

ax_setup = fig.add_subplot(gs[:, 0])
ax_chrom = fig.add_subplot(gs[0, 1])
ax_saxs  = fig.add_subplot(gs[1, 1])

# --- Left Panel: SEC Column + Flow-Through X-Ray Capillary ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("SEC-SAXS Inline Acquisition", fontsize=11, fontweight="bold")

# SEC Column housing (top-left vertical cylinder)
col_x, col_y, col_w, col_h = 1.1, 2.7, 1.3, 2.8
col_rect = patches.Rectangle((col_x, col_y), col_w, col_h, facecolor="#e9ecef", edgecolor="#495057", lw=1.8, zorder=2)
ax_setup.add_patch(col_rect)
ax_setup.text(col_x + col_w * 0.5, col_y + col_h + 0.25, "SEC Column", ha="center", fontsize=9.5, fontweight="bold", color="#212529")

# Resin beads texture inside SEC column
rng = np.random.default_rng(42)
bead_x = rng.uniform(col_x + 0.12, col_x + col_w - 0.12, 85)
bead_y = rng.uniform(col_y + 0.12, col_y + col_h - 0.12, 85)
ax_setup.scatter(bead_x, bead_y, s=16, facecolor="#ced4da", edgecolor="#adb5bd", lw=0.5, zorder=2)

# Buffer pump inlet at top of SEC column
ax_setup.annotate(
    "", xy=(col_x + col_w * 0.5, col_y + col_h), xytext=(col_x + col_w * 0.5, col_y + col_h + 0.75),
    arrowprops=dict(arrowstyle="->", lw=2.0, color="#1f77b4")
)

# Tubing from bottom of SEC column -> vertical X-ray quartz capillary -> waste
ax_setup.plot((1.75, 1.75, 5.0, 5.0), (2.70, 1.85, 1.85, 2.35), color="#6c757d", lw=3.0, solid_capstyle="round", zorder=2)
ax_setup.plot((5.0, 5.0), (4.05, 4.85), color="#6c757d", lw=3.0, solid_capstyle="round", zorder=2)
ax_setup.annotate(
    "", xy=(5.0, 5.25), xytext=(5.0, 4.80),
    arrowprops=dict(arrowstyle="->", lw=2.0, color="#6c757d")
)
ax_setup.text(5.0, 5.4, "To Waste / Fractionator", ha="center", fontsize=8, color="#495057")

# Quartz X-ray sample capillary at x = 5.0
cap_x, cap_y, cap_w, cap_h = 4.84, 2.35, 0.32, 1.70
capillary = patches.Rectangle((cap_x, cap_y), cap_w, cap_h, facecolor="#d8f3dc", edgecolor="#2d6a4f", lw=1.5, alpha=0.85, zorder=3)
ax_setup.add_patch(capillary)
ax_setup.text(5.0, 4.22, "Quartz\nCapillary", ha="center", fontsize=8.5, fontweight="bold", color="#1b4332")

# Collimated X-ray beam from left hitting capillary at y = 3.20
beam_y = 3.20
ax_setup.annotate(
    "", xy=(4.78, beam_y), xytext=(2.85, beam_y),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#d95f02")
)
ax_setup.text(3.75, beam_y + 0.32, "Collimated\nX-ray beam", color="#d95f02", ha="center", fontsize=8.8, fontweight="bold")

# Small-angle scattering cone toward area detector on right
for y_saxs in (2.35, 2.75, 3.65, 4.05):
    ax_setup.annotate(
        "", xy=(8.15, y_saxs), xytext=(5.20, beam_y),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls="--", color="#2b5c8f", alpha=0.8)
    )
ax_setup.plot((5.20, 8.0), (beam_y, beam_y), color="#d95f02", lw=1.5, alpha=0.55)
beamstop = patches.Rectangle((7.96, beam_y - 0.14), 0.12, 0.28, facecolor="#111111", zorder=5)
ax_setup.add_patch(beamstop)

# Area Detector on right
det_rect = patches.Rectangle((8.25, 1.85), 0.35, 2.7, facecolor="#2b5c8f", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(det_rect)
ax_setup.text(8.42, 4.8, "SAXS\nDetector", ha="center", fontsize=9, fontweight="bold")

n_frames = 100
elution_t = np.linspace(0.0, 10.0, n_frames)

agg_scatter = ax_setup.scatter((), (), s=95, facecolor="#e63946", edgecolor="black", lw=0.8, label="Aggregate", zorder=5)
dim_scatter = ax_setup.scatter((), (), s=55, facecolor="#7209b7", edgecolor="black", lw=0.8, label="Dimer", zorder=5)
mon_scatter = ax_setup.scatter((), (), s=28, facecolor="#0096c7", edgecolor="black", lw=0.8, label="Monomer", zorder=5)
ax_setup.legend(loc="lower left", bbox_to_anchor=(0.02, 0.13), frameon=True, fontsize=8)

status_text = ax_setup.text(
    5.0, 0.55, "", ha="center", va="center", fontsize=9, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Top-Right Panel: Live SEC Elution Chromatogram (I(0) / UV) ---
peak_agg = 0.42 * np.exp(-((elution_t - 2.5) / 0.45) ** 2)
peak_dim = 0.72 * np.exp(-((elution_t - 5.0) / 0.55) ** 2)
peak_mon = 1.00 * np.exp(-((elution_t - 7.5) / 0.60) ** 2)
chrom_total = 0.03 + peak_agg + peak_dim + peak_mon

ax_chrom.plot(elution_t, chrom_total, color="#dee2e6", lw=1.2, ls="--")
chrom_line, = ax_chrom.plot((), (), color="#212529", lw=2.0)
chrom_dot, = ax_chrom.plot((), (), marker="o", markersize=6.5, color="#d95f02", zorder=5)

ax_chrom.text(2.5, 0.52, "Agg.", ha="center", fontsize=7.5, color="#e63946", fontweight="bold")
ax_chrom.text(5.0, 0.82, "Dimer", ha="center", fontsize=7.5, color="#7209b7", fontweight="bold")
ax_chrom.text(7.5, 1.10, "Monomer", ha="center", fontsize=7.5, color="#0096c7", fontweight="bold")

ax_chrom.set_xlim(0, 10)
ax_chrom.set_ylim(0, 1.25)
ax_chrom.set_xlabel("Elution Time (min)", fontsize=8.5)
ax_chrom.set_ylabel("Forward I(0)", fontsize=8.5)
ax_chrom.set_title("SEC Elution Chromatogram", fontsize=9.8, fontweight="bold")
ax_chrom.tick_params(labelsize=7.5)
ax_chrom.grid(True, alpha=0.25)

# --- Bottom-Right Panel: Live Log-Log SAXS Scattering Curve I(q) ---
q = np.logspace(-2.0, -0.35, 120)

def form_factor(q_arr, i0, rg, p_exp=3.6):
    rg_q2 = (q_arr * rg) ** 2
    return i0 / ((1.0 + (rg_q2 / (1.5 * p_exp))) ** (p_exp / 2.0))

iq_agg = form_factor(q, 18.0, 85.0, 3.2)
iq_dim = form_factor(q, 5.5, 42.0, 3.8)
iq_mon = form_factor(q, 2.2, 26.0, 4.0)

saxs_line, = ax_saxs.loglog(q, np.full_like(q, 0.015), color="#0096c7", lw=2.2)
ax_saxs.set_xlim(q.min(), q.max())
ax_saxs.set_ylim(0.008, 25.0)
ax_saxs.set_xlabel(r"Scattering Vector $q$ ($\mathrm{\AA}^{-1}$)", fontsize=8.5)
ax_saxs.set_ylabel(r"Intensity $I(q)$ (a.u.)", fontsize=8.5)
ax_saxs.set_title("Instantaneous SAXS Profile I(q)", fontsize=9.8, fontweight="bold")
ax_saxs.tick_params(labelsize=7.5)
ax_saxs.grid(True, which="both", alpha=0.22)

rg_badge = ax_saxs.text(
    0.04, 0.12, "", transform=ax_saxs.transAxes, fontsize=8.5, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.25", facecolor="#f8f9fa", edgecolor="#cccccc")
)

n_per_band = 14
band_offsets = rng.uniform(-0.045, 0.045, n_per_band)
band_jitter_x = rng.uniform(-0.28, 0.28, n_per_band)

def get_band_xy(center_prog):
    xs, ys = [], []
    for off, jx in zip(band_offsets, band_jitter_x):
        p = center_prog + off
        if 0.0 <= p <= 1.0:
            if p < 0.45:
                f = p / 0.45
                xs.append(1.75 + jx)
                ys.append((col_y + col_h - 0.15) - f * (col_h - 0.3))
            elif p < 0.65:
                f = (p - 0.45) / 0.20
                xs.append(1.75 + f * (5.0 - 1.75))
                ys.append(1.85 + jx * 0.12)
            else:
                f = (p - 0.65) / 0.35
                xs.append(5.0 + jx * 0.18)
                ys.append(1.85 + f * 3.0)
    return xs, ys

def update(frame):
    t_now = elution_t[frame]

    chrom_line.set_data(elution_t[:frame + 1], chrom_total[:frame + 1])
    chrom_dot.set_data((t_now,), (chrom_total[frame],))

    prog_agg = (t_now / 2.5) * 0.80
    prog_dim = (t_now / 5.0) * 0.80
    prog_mon = (t_now / 7.5) * 0.80

    ax_p, ay_p = get_band_xy(prog_agg)
    dx_p, dy_p = get_band_xy(prog_dim)
    mx_p, my_p = get_band_xy(prog_mon)

    agg_scatter.set_offsets(np.column_stack((ax_p, ay_p)) if ax_p else np.empty((0, 2)))
    dim_scatter.set_offsets(np.column_stack((dx_p, dy_p)) if dx_p else np.empty((0, 2)))
    mon_scatter.set_offsets(np.column_stack((mx_p, my_p)) if mx_p else np.empty((0, 2)))

    w_agg = peak_agg[frame] / 0.42
    w_dim = peak_dim[frame] / 0.72
    w_mon = peak_mon[frame] / 1.00

    noise = 1.0 + 0.035 * rng.standard_normal(len(q))
    iq_now = (0.015 + w_agg * iq_agg + w_dim * iq_dim + w_mon * iq_mon) * noise
    saxs_line.set_data(q, np.maximum(iq_now, 0.008))

    if w_agg > 0.25:
        species, rg_str, col_hex = "Aggregate", "Rg ≈ 85 Å", "#e63946"
    elif w_dim > 0.25:
        species, rg_str, col_hex = "Dimer", "Rg ≈ 42 Å", "#7209b7"
    elif w_mon > 0.25:
        species, rg_str, col_hex = "Monomer", "Rg ≈ 26 Å", "#0096c7"
    else:
        species, rg_str, col_hex = "Buffer Baseline", "Buffer Subtraction", "#6c757d"

    saxs_line.set_color(col_hex)
    rg_badge.set_text(f"{species}  ({rg_str})")
    rg_badge.set_color(col_hex)
    status_text.set_text(f"Elution: {t_now:4.1f} min   |   In Beam: {species}")

    return [chrom_line, chrom_dot, agg_scatter, dim_scatter, mon_scatter, saxs_line, rg_badge, status_text]

ani = FuncAnimation(fig, update, frames=n_frames, interval=65, blit=True)

save(ani, fig, args, "sec_saxs_elution")
