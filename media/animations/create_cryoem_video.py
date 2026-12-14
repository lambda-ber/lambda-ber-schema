import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the cryo em acquisition animation.", fps=15)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10.5, 4.5), gridspec_kw={"width_ratios": (1.5, 1.1)}
)
plt.subplots_adjust(wspace=0.28)

# --- Left Panel: Cryo-EM Column & Vitrified Grid ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Cryo-EM Single-Particle Acquisition", fontsize=11, fontweight="bold")

# Electron source & beam from left
gun_box = patches.Rectangle((0.35, 2.55), 0.75, 0.9, facecolor="#444444", edgecolor="black", lw=1.2, zorder=3)
ax_setup.add_patch(gun_box)
ax_setup.text(0.72, 3.7, "e- Gun\n(300 keV)", ha="center", fontsize=8, fontweight="bold", color="#222222")

ax_setup.annotate(
    "", xy=(4.55, 3.0), xytext=(1.15, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.6, color="#2b7bba")
)
ax_setup.text(2.65, 3.38, "Electron beam", color="#1f5a8a", ha="center", fontsize=9.5, fontweight="bold")

# Condenser / objective aperture rings
ap_top = patches.Rectangle((3.35, 3.32), 0.12, 0.55, facecolor="#888888", edgecolor="black", lw=0.8)
ap_bot = patches.Rectangle((3.35, 2.13), 0.12, 0.55, facecolor="#888888", edgecolor="black", lw=0.8)
ax_setup.add_patch(ap_top)
ax_setup.add_patch(ap_bot)
ax_setup.text(3.41, 1.75, "Aperture", ha="center", fontsize=7.8, color="#444444")

# Cryo-EM grid & vitrified amorphous ice layer (vertical specimen plane at x = 4.8)
grid_x = 4.8
grid_support_top = patches.Rectangle((grid_x - 0.14, 4.35), 0.28, 0.45, facecolor="#6e7f8d", edgecolor="black", lw=1.0, zorder=4)
grid_support_bot = patches.Rectangle((grid_x - 0.14, 1.20), 0.28, 0.45, facecolor="#6e7f8d", edgecolor="black", lw=1.0, zorder=4)
ice_film = patches.Rectangle((grid_x - 0.05, 1.65), 0.10, 2.70, facecolor="#bce4fa", edgecolor="#4fa3d1", lw=1.0, alpha=0.75, zorder=3)
ax_setup.add_patch(grid_support_top)
ax_setup.add_patch(grid_support_bot)
ax_setup.add_patch(ice_film)
ax_setup.text(grid_x, 5.05, "Vitrified Ice\n(Grid)", ha="center", fontsize=9, fontweight="bold", color="#1b4f72")

# Embedded macromolecular particles inside the ice film (y positions)
particle_ys = (2.05, 2.52, 3.00, 3.48, 3.95)
particle_dots = []
for py in particle_ys:
    dot = patches.Circle((grid_x, py), 0.11, facecolor="#d95f02", edgecolor="#5c2600", lw=1.0, zorder=5)
    ax_setup.add_patch(dot)
    particle_dots.append(dot)

# Beam footprint: one exposure illuminates many particles at once; they are
# picked from the micrograph afterwards (highlighted one by one below).
active_ring = patches.Ellipse((grid_x, 3.0), 0.55, 2.45, fill=False, edgecolor="#e63946", lw=1.8, ls="--", zorder=6)
ax_setup.add_patch(active_ring)
ax_setup.text(grid_x + 0.42, 1.55, "Beam\nfootprint", ha="left", fontsize=7.5, color="#e63946", fontweight="bold")

# Scattered electrons to Direct Electron Detector on right
for y_scat in (1.55, 2.25, 3.75, 4.45):
    ax_setup.annotate(
        "", xy=(8.15, y_scat), xytext=(grid_x + 0.08, 3.0),
        arrowprops=dict(arrowstyle="->", lw=1.2, ls="--", color="#2b7bba", alpha=0.75)
    )
ax_setup.plot((grid_x + 0.08, 8.15), (3.0, 3.0), color="#2b7bba", lw=1.8, alpha=0.85)

det_rect = patches.Rectangle((8.2, 1.2), 0.38, 3.6, facecolor="#1f4e78", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(det_rect)
ax_setup.text(8.39, 5.05, "Direct e-\nDetector", ha="center", fontsize=9, fontweight="bold")

status_banner = ax_setup.text(
    5.0, 0.65, "", ha="center", va="center", fontsize=9, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Right Panel: Live 2D Projection & Class-Average Buildup ---
res = 128
yy, xx = np.mgrid[-1.0:1.0:complex(res), -1.0:1.0:complex(res)]

# Build a clean 3D pseudo-density (asymmetric multi-domain complex)
c1 = np.exp(-(((xx - 0.18) ** 2) / 0.03 + ((yy - 0.12) ** 2) / 0.04))
c2 = 0.85 * np.exp(-(((xx + 0.16) ** 2) / 0.04 + ((yy + 0.10) ** 2) / 0.025))
c3 = 0.70 * np.exp(-(((xx - 0.04) ** 2) / 0.02 + ((yy + 0.22) ** 2) / 0.02))
base_projection = np.clip(c1 + c2 + c3, 0.0, 1.0)

# Create a noisy micrograph-style background with multiple projected particles
rng = np.random.default_rng(101)
micrograph = 0.48 + 0.07 * rng.standard_normal((res, res))

# Stamp 5 distinct oriented views into the micrograph field
centers = ((-0.52, 0.45), (0.48, 0.42), (-0.45, -0.45), (0.45, -0.48), (0.0, 0.02))
angles = (0.3, 1.4, 2.5, 3.8, 5.0)
for (cx_p, cy_p), ang in zip(centers, angles):
    cos_a, sin_a = np.cos(ang), np.sin(ang)
    xr = cos_a * (xx - cx_p) + sin_a * (yy - cy_p)
    yr = -sin_a * (xx - cx_p) + cos_a * (yy - cy_p)
    blob = (
        0.34 * np.exp(-(((xr - 0.06) ** 2) / 0.008 + ((yr - 0.04) ** 2) / 0.010))
        + 0.28 * np.exp(-(((xr + 0.05) ** 2) / 0.010 + ((yr + 0.03) ** 2) / 0.007))
    )
    micrograph = np.clip(micrograph - blob, 0.05, 0.95)

# Progressive 2D class average / aligned projection buildup
n_frames = 60
class_avg_target = 0.50 + 0.06 * rng.standard_normal((res, res)) - 0.36 * base_projection

det_img = ax_det.imshow(
    micrograph, cmap="gray", vmin=0.0, vmax=1.0,
    extent=(-1.0, 1.0, -1.0, 1.0), origin="lower"
)
ax_det.set_title("Micrograph & 2D Projection", fontsize=10.5, fontweight="bold")
ax_det.set_xlabel("Detector X")
ax_det.set_ylabel("Detector Y")

# Inset box showing progressive 2D class average / SNR improvement
ax_inset = ax_det.inset_axes((0.62, 0.62, 0.34, 0.34))
inset_im = ax_inset.imshow(
    np.zeros((64, 64)), cmap="gray", vmin=0.0, vmax=0.8, origin="lower"
)
ax_inset.set_xticks(())
ax_inset.set_yticks(())
ax_inset.set_title("2D Class Avg", fontsize=7.5, fontweight="bold", color="#ffffff", pad=2,
                     bbox=dict(boxstyle="square,pad=0.15", facecolor="#1f4e78", edgecolor="none"))

# Precompute downsampled 64x64 target for fast inset updates
yy_s, xx_s = np.mgrid[-0.65:0.65:64j, -0.65:0.65:64j]
proj_small = (
    0.42 * np.exp(-(((xx_s - 0.14) ** 2) / 0.025 + ((yy_s - 0.10) ** 2) / 0.035))
    + 0.35 * np.exp(-(((xx_s + 0.14) ** 2) / 0.035 + ((yy_s + 0.08) ** 2) / 0.022))
    + 0.25 * np.exp(-(((xx_s - 0.03) ** 2) / 0.018 + ((yy_s + 0.18) ** 2) / 0.018))
)

def update(frame):
    frac = (frame + 1) / n_frames
    p_idx = frame % len(particle_ys)

    # Highlight the particle being picked from the exposure
    for idx_d, dot in enumerate(particle_dots):
        if idx_d == p_idx:
            dot.set_facecolor("#ff2a00")
            dot.set_radius(0.135)
        else:
            dot.set_facecolor("#d95f02")
            dot.set_radius(0.11)

    # Subtle dose / contrast evolution on micrograph
    dose_fade = 1.0 - 0.12 * frac
    cur_micro = np.clip(0.5 * (micrograph - 0.5) * dose_fade + 0.5, 0.0, 1.0)
    det_img.set_data(cur_micro)

    # Reduce noise in 2D class average proportional to sqrt(N_particles)
    noise_scale = 0.28 / np.sqrt(1.0 + frame * 1.4)
    avg_frame = np.clip(0.58 - proj_small + noise_scale * rng.standard_normal((64, 64)), 0.0, 0.8)
    inset_im.set_data(avg_frame)

    status_banner.set_text(f"Picking particle #{p_idx + 1} from the exposure   |   Averaged Views: {frame + 1} / {n_frames}")

    return [active_ring, inset_im, status_banner, *particle_dots]

ani = FuncAnimation(fig, update, frames=n_frames, interval=70, blit=True)

save(ani, fig, args, "cryo_em_acquisition")
