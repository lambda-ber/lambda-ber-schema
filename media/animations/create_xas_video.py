import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the xas spectrum scan animation.", fps=25)

fig, (ax_setup, ax_spec) = plt.subplots(
    1, 2, figsize=(10.5, 4.5), gridspec_kw={"width_ratios": (1.45, 1.15)}
)
plt.subplots_adjust(wspace=0.28)

# --- Left Panel: XAS Beamline Geometry ---
ax_setup.set_xlim(0, 10.5)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("X-ray Absorption Spectroscopy (XAS)", fontsize=11, fontweight="bold")

# White beam entering monochromator from left
ax_setup.annotate(
    "", xy=(1.85, 3.0), xytext=(0.3, 3.0),
    arrowprops=dict(arrowstyle="->", lw=3.0, color="#666666")
)
ax_setup.text(1.05, 3.4, "White\nbeam", color="#555555", ha="center", fontsize=8.5, fontweight="bold")

# Double-crystal monochromator (DCM)
mono_box = patches.Rectangle((1.9, 2.25), 0.9, 1.5, fill=False, edgecolor="#888888", ls="--", lw=1.0)
ax_setup.add_patch(mono_box)
cryst1 = patches.Rectangle((2.05, 2.85), 0.45, 0.14, angle=25, facecolor="#4a90d9", edgecolor="black", lw=0.8)
cryst2 = patches.Rectangle((2.25, 3.15), 0.45, 0.14, angle=25, facecolor="#4a90d9", edgecolor="black", lw=0.8)
ax_setup.add_patch(cryst1)
ax_setup.add_patch(cryst2)
ax_setup.text(2.35, 1.32, "Mono\n(scans E)", ha="center", fontsize=8.5, fontweight="bold")

# Monochromatic beam (color shifts smoothly with scanned energy)
beam_i0_line, = ax_setup.plot((2.85, 5.15), (3.0, 3.0), lw=3.0, color="#d95f02", zorder=3)
beam_it_line, = ax_setup.plot((5.65, 8.75), (3.0, 3.0), lw=3.0, color="#d95f02", alpha=0.85, zorder=3)

# Ion chamber I0
ic_i0 = patches.Rectangle((3.55, 2.45), 0.9, 1.1, facecolor="#e8eef5", edgecolor="#2b5c8f", lw=1.5, zorder=4)
ax_setup.add_patch(ic_i0)
ax_setup.text(4.0, 3.0, r"$I_0$", ha="center", va="center", fontsize=11, fontweight="bold", color="#1b3b5c", zorder=5)
ax_setup.text(4.0, 2.1, "Ion chamber", ha="center", fontsize=8, color="#333333")

# Static Sample (pellet / capillary cell)
sample_rect = patches.Rectangle((5.18, 2.25), 0.44, 1.5, facecolor="#c89d6c", edgecolor="#5c3d1e", lw=1.8, zorder=4)
ax_setup.add_patch(sample_rect)
ax_setup.text(5.4, 1.32, "Static\nsample", ha="center", fontsize=9, fontweight="bold")

# Fluorescence detector at 90 degrees (above sample)
fluo_det = patches.Rectangle((4.85, 4.65), 1.1, 0.45, facecolor="#3b7a57", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(fluo_det)
ax_setup.text(5.4, 5.3, r"Fluorescence ($I_f$)", ha="center", fontsize=8.5, fontweight="bold", color="#2a573e")
fluo_arrows = []
for dx in (-0.18, 0.0, 0.18):
    arr = ax_setup.annotate(
        "", xy=(5.4 + dx, 4.58), xytext=(5.4 + dx * 0.4, 3.82),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls=":", color="#3b7a57", alpha=0.3)
    )
    fluo_arrows.append(arr)

# Ion chamber It (transmission)
ic_it = patches.Rectangle((6.35, 2.45), 0.9, 1.1, facecolor="#e8eef5", edgecolor="#2b5c8f", lw=1.5, zorder=4)
ax_setup.add_patch(ic_it)
ax_setup.text(6.8, 3.0, r"$I_t$", ha="center", va="center", fontsize=11, fontweight="bold", color="#1b3b5c", zorder=5)
ax_setup.text(6.8, 2.1, "Transmission", ha="center", fontsize=8, color="#333333")

# Reference foil + Iref chamber
ref_foil = patches.Rectangle((7.65, 2.55), 0.16, 0.9, facecolor="#b0b0b0", edgecolor="#444444", lw=1.0, zorder=4)
ic_iref = patches.Rectangle((8.15, 2.45), 0.85, 1.1, facecolor="#e8eef5", edgecolor="#2b5c8f", lw=1.5, zorder=4)
ax_setup.add_patch(ref_foil)
ax_setup.add_patch(ic_iref)
ax_setup.text(7.73, 1.68, "Ref", ha="center", fontsize=7.5, color="#444444")
ax_setup.text(8.58, 3.0, r"$I_{ref}$", ha="center", va="center", fontsize=10, fontweight="bold", color="#1b3b5c", zorder=5)

# Live energy readout banner
energy_text = ax_setup.text(
    5.25, 0.01, "", ha="center", va="center", fontsize=10, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Right Panel: Live XAS Spectrum (XANES + EXAFS) ---
n_pts = 180
e_edge = 7112.0  # e.g., Fe K-edge (eV)
energy = np.linspace(7080.0, 7450.0, n_pts)

# Synthetic XAS curve: pre-edge + rising edge + white line + damped EXAFS oscillations
pre_edge = 0.08 * np.exp(-((energy - 7113.5) / 2.2)**2)
step = 0.5 * (1.0 + np.tanh((energy - 7122.0) / 4.5))
white_line = 0.38 * np.exp(-((energy - 7128.0) / 5.5)**2)

# EXAFS oscillations above edge (k = sqrt(0.2625 * (E - E0)))
above = np.maximum(0.0, energy - 7124.0)
k = np.sqrt(0.2625 * above)
exafs = (
    0.16 * np.exp(-0.08 * k**2) * np.sin(2.0 * k * 2.05 + 0.4)
    + 0.08 * np.exp(-0.11 * k**2) * np.sin(2.0 * k * 3.15 - 0.8)
) * (1.0 - np.exp(-above / 12.0))

mu_e = 0.15 + pre_edge + step + white_line + exafs

# Faint full-spectrum guide in background
ax_spec.plot(energy, mu_e, color="#dddddd", lw=1.2, ls="--")
ax_spec.axvline(7122.0, color="#888888", ls=":", lw=1.0)
ax_spec.text(7126.0, 0.22, "Edge", fontsize=8, color="#666666")
ax_spec.text(7135.0, 1.38, "XANES", fontsize=8.5, fontweight="bold", color="#2b5c8f")
ax_spec.text(7280.0, 1.38, "EXAFS", fontsize=8.5, fontweight="bold", color="#2b5c8f")

spec_line, = ax_spec.plot((), (), color="#d95f02", lw=2.2)
curr_dot, = ax_spec.plot((), (), marker="o", markersize=7, color="#1b3b5c", zorder=5)

ax_spec.set_xlim(energy.min(), energy.max())
ax_spec.set_ylim(0.05, 1.55)
ax_spec.set_xlabel("Photon Energy (eV)")
ax_spec.set_ylabel(r"Normalized Absorption $\mu(E)$")
ax_spec.set_title(r"Absorption Spectrum $\ln(I_0 / I_t)$", fontsize=11, fontweight="bold")
ax_spec.grid(True, alpha=0.25)

cmap = plt.get_cmap("plasma")

def update(frame):
    idx = frame + 1
    e_curr = energy[frame]
    mu_curr = mu_e[frame]

    # Update traced spectrum & current point
    spec_line.set_data(energy[:idx], mu_e[:idx])
    curr_dot.set_data((e_curr,), (mu_curr,))

    # Update beam color & transmitted intensity thickness/alpha across edge
    frac_e = (e_curr - energy.min()) / (energy.max() - energy.min())
    beam_col = cmap(0.15 + 0.7 * frac_e)
    beam_i0_line.set_color(beam_col)
    beam_it_line.set_color(beam_col)

    # Higher absorption reduces transmitted beam alpha and boosts fluorescence alpha
    norm_abs = np.clip((mu_curr - 0.15) / 1.25, 0.0, 1.0)
    beam_it_line.set_alpha(0.95 - 0.65 * norm_abs)
    beam_it_line.set_linewidth(3.2 - 1.6 * norm_abs)

    for arr in fluo_arrows:
        arr.set_alpha(0.15 + 0.85 * norm_abs)

    # Subtle monochromator crystal angle shift as energy increases
    angle = 28.0 - 8.0 * frac_e
    cryst1.set_angle(angle)
    cryst2.set_angle(angle)

    energy_text.set_text(f"Energy: {e_curr:6.1f} eV   |   $\\mu(E)$: {mu_curr:.2f}")

    return [spec_line, curr_dot, beam_i0_line, beam_it_line, cryst1, cryst2, energy_text, *fluo_arrows]

ani = FuncAnimation(fig, update, frames=n_pts, interval=35, blit=True)

save(ani, fig, args, "xas_spectrum_scan")
