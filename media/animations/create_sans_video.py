import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the sans scattering animation.", fps=15)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10.5, 4.5), gridspec_kw={"width_ratios": (1.45, 1.15)}
)
plt.subplots_adjust(wspace=0.28)

# --- Left Panel: SANS Beamline & Sample Cell ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Small-Angle Neutron Scattering (SANS)", fontsize=11, fontweight="bold")

# Neutron guide / velocity selector & collimation on left
guide_top = patches.Rectangle((0.35, 3.35), 2.3, 0.16, facecolor="#7f8c8d", edgecolor="black", lw=0.9)
guide_bot = patches.Rectangle((0.35, 2.49), 2.3, 0.16, facecolor="#7f8c8d", edgecolor="black", lw=0.9)
ax_setup.add_patch(guide_top)
ax_setup.add_patch(guide_bot)
ax_setup.text(1.5, 3.75, "Collimation &\nVelocity Selector", ha="center", fontsize=8.3, fontweight="bold", color="#2c3e50")

# Incident neutron beam
ax_setup.annotate(
    "", xy=(4.55, 3.0), xytext=(0.45, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#1f77b4")
)
ax_setup.text(2.2, 3.16, "Neutron beam (λ)", color="#155786", ha="center", fontsize=8.8, fontweight="bold")

# Sample cell (quartz cuvette with D2O / H2O buffer & scattering particles)
cell_x, cell_y, cell_w, cell_h = 4.65, 1.85, 0.65, 2.30
sample_cell = patches.Rectangle(
    (cell_x, cell_y), cell_w, cell_h, facecolor="#d6eaf8", edgecolor="#2874a6", lw=1.6, alpha=0.85, zorder=3
)
ax_setup.add_patch(sample_cell)
ax_setup.text(cell_x + cell_w * 0.5, 4.35, "Sample Cell\n(D₂O / H₂O)", ha="center", fontsize=8.5, fontweight="bold", color="#1b4f72")

# Scatterers inside sample cell
rng = np.random.default_rng(77)
px = rng.uniform(cell_x + 0.12, cell_x + cell_w - 0.12, 18)
py = rng.uniform(cell_y + 0.15, cell_y + cell_h - 0.15, 18)
ax_setup.scatter(px, py, s=26, facecolor="#e67e22", edgecolor="#6e2c00", lw=0.7, zorder=4)

# Scattered neutron rays toward 2D position-sensitive detector
for y_scat in (1.55, 2.15, 3.85, 4.45):
    ax_setup.annotate(
        "", xy=(8.15, y_scat), xytext=(cell_x + cell_w, 3.0),
        arrowprops=dict(arrowstyle="->", lw=1.25, ls="--", color="#1f77b4", alpha=0.78)
    )
ax_setup.plot((cell_x + cell_w, 8.0), (3.0, 3.0), color="#1f77b4", lw=1.6, alpha=0.75)

# Beamstop at detector center
beamstop = patches.Rectangle((8.02, 2.84), 0.12, 0.32, facecolor="#111111", zorder=6)
ax_setup.add_patch(beamstop)
ax_setup.text(8.08, 2.45, "Beamstop", ha="center", fontsize=7.5, color="#333333")

# 2D Neutron Detector
det_rect = patches.Rectangle((8.25, 1.35), 0.38, 3.30, facecolor="#2c3e50", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(det_rect)
ax_setup.text(8.44, 4.85, "2D Neutron\nDetector", ha="center", fontsize=8.8, fontweight="bold")

status_banner = ax_setup.text(
    5.0, 0.65, "", ha="center", va="center", fontsize=9, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Right Panel: Live 2D SANS Detector + 1D I(q) Profile ---
grid_n = 80
qy, qx = np.mgrid[-0.15:0.15:complex(grid_n), -0.15:0.15:complex(grid_n)]
q_mag = np.sqrt(qx ** 2 + qy ** 2)

# Isotropic core-shell / spherical form factor + incoherent background
rg = 48.0  # Angstroms
iq_clean = 12.0 * np.exp(-((q_mag * rg) ** 2) / 3.0) + 0.35 / (1.0 + (q_mag / 0.04) ** 2) + 0.08
iq_clean = np.where(q_mag < 0.012, np.nan, iq_clean)  # mask behind beamstop

det_cmap = plt.get_cmap("inferno").copy()
det_cmap.set_bad(color="#111111")

det_im = ax_det.imshow(
    np.zeros((grid_n, grid_n)), cmap=det_cmap, vmin=0.0, vmax=1.0,
    extent=(-0.15, 0.15, -0.15, 0.15), origin="lower"
)
ax_det.set_title("2D Detector & Radial I(q)", fontsize=10.5, fontweight="bold")
ax_det.set_xlabel(r"$q_x$ ($\mathrm{\AA}^{-1}$)", fontsize=8.5)
ax_det.set_ylabel(r"$q_y$ ($\mathrm{\AA}^{-1}$)", fontsize=8.5)
ax_det.tick_params(labelsize=7.5)

# Inset 1D I(q) vs q curve building up as counts accumulate
ax_inset = ax_det.inset_axes((0.55, 0.56, 0.41, 0.39))
q_bins = np.logspace(-1.8, -0.85, 28)
iq_true = 12.0 * np.exp(-((q_bins * rg) ** 2) / 3.0) + 0.35 / (1.0 + (q_bins / 0.04) ** 2) + 0.08

ax_inset.loglog(q_bins, iq_true, color="#888888", lw=1.0, ls="--")
iq_live_line, = ax_inset.loglog((), (), color="#00b4d8", lw=1.8)
ax_inset.set_xlim(q_bins.min(), q_bins.max())
ax_inset.set_ylim(0.05, 18.0)
ax_inset.set_xlabel(r"$q$ ($\mathrm{\AA}^{-1}$)", fontsize=6.8, color="#ffffff", labelpad=1)
ax_inset.set_ylabel(r"$I(q)$", fontsize=6.8, color="#ffffff", labelpad=1)
ax_inset.tick_params(labelsize=6, colors="#ffffff")
ax_inset.set_facecolor("#141824")
for spine in ax_inset.spines.values():
    spine.set_edgecolor("#7f8c8d")

n_frames = 60
accum_2d = np.zeros((grid_n, grid_n))

def update(frame):
    global accum_2d
    if frame == 0:
        accum_2d[:, :] = 0.0

    # Simulate incoming neutron detection events per frame
    events_per_frame = 260
    valid_mask = np.isfinite(iq_clean)
    probs = np.where(valid_mask, iq_clean, 0.0)
    probs = probs / np.sum(probs)

    flat_idx = rng.choice(grid_n * grid_n, size=events_per_frame, p=probs.ravel())
    r_idx, c_idx = np.divmod(flat_idx, grid_n)
    np.add.at(accum_2d, (r_idx, c_idx), 1.0)

    # Smooth slightly for display while preserving beamstop mask
    disp_2d = np.where(valid_mask, accum_2d / np.percentile(accum_2d[valid_mask], 99.2) if np.max(accum_2d) > 0 else 0.0, np.nan)
    disp_2d = np.clip(disp_2d, 0.0, 1.0)
    det_im.set_data(disp_2d)

    # Update noisy-to-converging 1D I(q) curve in inset
    # Each simulated event stands for 100 detected neutrons; a real SANS frame
    # collects ~10^5-10^7 counts.
    total_counts = (frame + 1) * events_per_frame * 100
    rel_noise = 0.35 / np.sqrt(1.0 + frame * 0.8)
    iq_measured = np.maximum(0.05, iq_true * (1.0 + rel_noise * rng.standard_normal(len(q_bins))))
    iq_live_line.set_data(q_bins, iq_measured)

    status_banner.set_text(f"Neutron Counts: {total_counts:,}   |   Sample Rg ≈ {rg:.0f} Å")

    return [det_im, iq_live_line, status_banner]

ani = FuncAnimation(fig, update, frames=n_frames, interval=70, blit=True)

save(ani, fig, args, "sans_scattering")
