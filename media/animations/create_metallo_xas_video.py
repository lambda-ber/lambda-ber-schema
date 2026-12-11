import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the metalloenzyme bio xas animation.", fps=20, gif_dpi=120)

fig, (ax_setup, ax_xanes, ax_exafs) = plt.subplots(
    1, 3, figsize=(12.8, 4.7), gridspec_kw={"width_ratios": (1.42, 1.05, 1.05)}
)
plt.subplots_adjust(wspace=0.30)

# --- Left Panel: Cryo-XAS Beamline & Metalloenzyme Active Site ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Bio-XAS: Metalloenzyme Active Site", fontsize=10.5, fontweight="bold")

# Double-crystal monochromator on left
ax_setup.annotate(
    "", xy=(1.45, 3.65), xytext=(0.25, 3.65),
    arrowprops=dict(arrowstyle="->", lw=2.6, color="#666666")
)
cryst1 = patches.Rectangle((1.55, 3.48), 0.42, 0.13, angle=25, facecolor="#4a90d9", edgecolor="black", lw=0.8)
cryst2 = patches.Rectangle((1.75, 3.76), 0.42, 0.13, angle=25, facecolor="#4a90d9", edgecolor="black", lw=0.8)
ax_setup.add_patch(cryst1)
ax_setup.add_patch(cryst2)
ax_setup.text(1.75, 2.825, "DCM\n(Scans E)", ha="center", fontsize=7.8, fontweight="bold", color="#2b5c8f")

# Monochromatic X-ray beam into cryo-sample cell
beam_line, = ax_setup.plot((2.25, 5.15), (3.65, 3.65), lw=2.8, color="#d95f02", zorder=3)
ax_setup.plot((5.65, 8.35), (3.65, 3.65), lw=1.8, color="#d95f02", alpha=0.45, zorder=2)

# I0 Ion chamber
ax_setup.add_patch(patches.Rectangle((2.95, 3.18), 0.78, 0.94, facecolor="#e8eef5", edgecolor="#2b5c8f", lw=1.4, zorder=4))
ax_setup.text(3.34, 3.65, "I0", ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1b3b5c", zorder=5)

# Cryostat & Metalloenzyme Solution Cuvette (10 K He cryostat)
cryo_box = patches.FancyBboxPatch(
    (4.65, 2.75), 1.50, 1.80, boxstyle="round,pad=0.04,rounding_size=0.12",
    facecolor="#e0f2fe", edgecolor="#0284c7", lw=1.5, alpha=0.75, zorder=3
)
ax_setup.add_patch(cryo_box)
ax_setup.add_patch(patches.Rectangle((5.18, 3.05), 0.44, 1.20, facecolor="#fde68a", edgecolor="#92400e", lw=1.5, zorder=4))
ax_setup.text(5.40, 1.95, "Metalloenzyme\n(10 K Cryostat)", ha="center", fontsize=8.0, fontweight="bold", color="#0c4a6e")

# Multi-element Fluorescence Detector at 90 deg (top)
ax_setup.add_patch(patches.Rectangle((4.75, 5.15), 1.30, 0.45, facecolor="#2e7d32", edgecolor="black", lw=1.2, zorder=4))
ax_setup.text(5.40, 5.82, "Multi-Element Ge/SDD (If)", ha="center", fontsize=8.2, fontweight="bold", color="#1b5e20")
fluo_arrows = []
for dx in (-0.22, 0.0, 0.22):
    arr = ax_setup.annotate(
        "", xy=(5.40 + dx, 5.08), xytext=(5.40 + dx * 0.35, 4.30),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls=":", color="#2e7d32", alpha=0.25)
    )
    fluo_arrows.append(arr)

# Schematic Zoom Box: Metalloenzyme Coordination Sphere (bottom-left)
zoom_box = patches.FancyBboxPatch(
    (-0.55, -0.15), 6.15, 1.90, boxstyle="round,pad=0.04,rounding_size=0.10",
    facecolor="#fffbeb", edgecolor="#d97706", lw=1.3, zorder=3, clip_on=False
)
ax_setup.add_patch(zoom_box)
ax_setup.text(2.52, 1.47, "Active-Site Coordination Sphere", ha="center", fontsize=7.8, fontweight="bold", color="#92400e")

# Metal center M + ligands (His-N, Cys-S, O/H2O)
mx_c, my_c = 2.50, 0.45
ligands = (
    (1.45, 0.82, "His (N)", "#2563eb"),
    (3.55, 0.82, "His (N)", "#2563eb"),
    (1.50, 0.08, "Cys (S)", "#d97706"),
    (3.50, 0.08, "O / H2O", "#dc2626"),
)
for lx, ly, lbl, lcol in ligands:
    ax_setup.plot((mx_c, lx), (my_c, ly), color="#4b5563", lw=1.8, zorder=4, clip_on=False)
    ax_setup.add_patch(patches.Circle((lx, ly), 0.13, facecolor=lcol, edgecolor="black", lw=0.7, zorder=5, clip_on=False))
    off_x = -0.38 if lx < mx_c else 0.38
    ax_setup.text(lx + off_x, ly, lbl, ha="center", va="center", fontsize=6.8, fontweight="bold", color="#1f2937")

metal_dot = patches.Circle((mx_c, my_c), 0.20, facecolor="#ef4444", edgecolor="black", lw=1.1, zorder=6, clip_on=False)
ax_setup.add_patch(metal_dot)
ax_setup.text(mx_c, my_c, "M", ha="center", va="center", fontsize=8.5, fontweight="bold", color="#ffffff", zorder=7)

status_banner = ax_setup.text(
    5.0, -0.83, "", ha="center", va="center", fontsize=8.6, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.32", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Center Panel: Live XANES Spectrum (Oxidation State & Pre-Edge) ---
n_pts = 120
energy = np.linspace(7105.0, 7165.0, n_pts)

# Reduced state M(II) reference vs. Oxidized state M(III) active scan (+2.5 eV edge shift)
def xanes_curve(e_arr, e_shift, pre_amp, wl_amp):
    pre = pre_amp * np.exp(-((e_arr - (7113.2 + 0.5 * e_shift)) / 1.6) ** 2)
    edge = 0.5 * (1.0 + np.tanh((e_arr - (7121.0 + e_shift)) / 3.4))
    wl = wl_amp * np.exp(-((e_arr - (7126.5 + e_shift)) / 4.2) ** 2)
    osc = 0.08 * np.sin((e_arr - 7130.0) * 0.28) * (1.0 / (1.0 + np.exp(-(e_arr - 7132.0) / 3.0)))
    return 0.06 + pre + edge + wl + osc

mu_red = xanes_curve(energy, 0.0, 0.07, 0.28)
mu_ox  = xanes_curve(energy, 2.6, 0.14, 0.38)

ax_xanes.plot(energy, mu_red, color="#64748b", lw=1.5, ls="--", label="Reduced M(II)")
ax_xanes.plot(energy, mu_ox, color="#e2e8f0", lw=1.2, ls=":")
xanes_line, = ax_xanes.plot((), (), color="#dc2626", lw=2.3, label="Oxidized M(III)")
xanes_dot,  = ax_xanes.plot((), (), marker="o", markersize=6.5, color="#991b1b", zorder=5)

ax_xanes.annotate(
    "1s->3d\nPre-edge", xy=(7114.2, 0.21), xytext=(7107.5, 0.46),
    arrowprops=dict(arrowstyle="->", lw=1.0, color="#475569"), fontsize=7.2, fontweight="bold", color="#334155"
)
ax_xanes.text(7134.0, 0.72, "+2.6 eV\nEdge Shift", fontsize=7.3, fontweight="bold", color="#b91c1c")

ax_xanes.set_xlim(energy.min(), energy.max())
ax_xanes.set_ylim(0.0, 1.55)
ax_xanes.set_xlabel("Photon Energy (eV)", fontsize=8.5)
ax_xanes.set_ylabel("Normalized Fluorescence (If / I0)", fontsize=8.5)
ax_xanes.set_title("XANES: Oxidation & Geometry", fontsize=10.0, fontweight="bold")
ax_xanes.legend(loc="lower right", fontsize=7.2, frameon=True)
ax_xanes.tick_params(labelsize=7.5)
ax_xanes.grid(True, alpha=0.25)

# --- Right Panel: Live EXAFS Fourier Transform |chi(R)| (Bond Lengths) ---
r_grid = np.linspace(0.5, 4.5, 160)

# Synthetic radial distribution peaks:
# Shell 1: M-N/O (His/H2O) at R' ~ 1.65 A (true R ~ 2.02 A)
# Shell 2: M-S (Cys) at R' ~ 2.05 A (true R ~ 2.32 A)
# Outer shell: His imidazole C/N at R' ~ 2.85 A
ft_shell1 = 0.85 * np.exp(-((r_grid - 1.62) / 0.16) ** 2)
ft_shell2 = 0.58 * np.exp(-((r_grid - 2.08) / 0.15) ** 2)
ft_outer  = 0.26 * np.exp(-((r_grid - 2.88) / 0.22) ** 2)
ft_target = ft_shell1 + ft_shell2 + ft_outer

ax_exafs.plot(r_grid, ft_target, color="#e2e8f0", lw=1.2, ls="--")
exafs_line, = ax_exafs.plot(r_grid, np.zeros_like(r_grid), color="#0284c7", lw=2.3)

ax_exafs.text(1.42, 0.91, "M-N/O\n(2.02 A)", ha="center", fontsize=7.2, fontweight="bold", color="#1e3a8a")
ax_exafs.text(2.32, 0.64, "M-S(Cys)\n(2.32 A)", ha="center", fontsize=7.2, fontweight="bold", color="#92400e")
ax_exafs.text(3.05, 0.31, "His Ring", ha="center", fontsize=6.8, color="#475569")

ax_exafs.set_xlim(0.5, 4.3)
ax_exafs.set_ylim(0.0, 1.08)
ax_exafs.set_xlabel("Radial Distance R' (A, phase-uncorrected)", fontsize=8.2)
ax_exafs.set_ylabel("FT Magnitude |chi(R)|", fontsize=8.5)
ax_exafs.set_title("EXAFS FT: Ligand Bond Lengths", fontsize=10.0, fontweight="bold")
ax_exafs.tick_params(labelsize=7.5)
ax_exafs.grid(True, alpha=0.25)

cmap = plt.get_cmap("plasma")

def update(frame):
    idx = frame + 1
    frac = idx / n_pts
    e_curr = energy[frame]
    mu_curr = mu_ox[frame]

    # Update XANES trace
    xanes_line.set_data(energy[:idx], mu_ox[:idx])
    xanes_dot.set_data((e_curr,), (mu_curr,))

    # Update EXAFS FT resolution & amplitude as k-range increases
    broadening = 1.0 + 1.8 * (1.0 - frac)
    ft_now = frac * (
        0.85 * np.exp(-((r_grid - 1.62) / (0.16 * broadening)) ** 2)
        + 0.58 * np.exp(-((r_grid - 2.08) / (0.15 * broadening)) ** 2)
        + 0.26 * np.exp(-((r_grid - 2.88) / (0.22 * broadening)) ** 2)
    )
    exafs_line.set_data(r_grid, ft_now)

    # Update beam color & fluorescence detector glow across K-edge
    beam_col = cmap(0.18 + 0.68 * frac)
    beam_line.set_color(beam_col)
    norm_abs = np.clip((mu_curr - 0.06) / 1.35, 0.0, 1.0)
    for arr in fluo_arrows:
        arr.set_alpha(0.15 + 0.85 * norm_abs)

    angle = 27.0 - 7.0 * frac
    cryst1.set_angle(angle)
    cryst2.set_angle(angle)

    status_banner.set_text(f"Energy: {e_curr:6.1f} eV   |   State: Oxidized M(III)   |   If/I0: {mu_curr:.2f}")
    return [xanes_line, xanes_dot, exafs_line, beam_line, cryst1, cryst2, status_banner, *fluo_arrows]

ani = FuncAnimation(fig, update, frames=n_pts, interval=45, blit=True)

save(ani, fig, args, "metalloenzyme_bio_xas")
