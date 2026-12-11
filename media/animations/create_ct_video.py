import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the micro ct soil roots pores animation.", fps=20)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10, 4.5), gridspec_kw={"width_ratios": [1.6, 1.0]}
)
plt.subplots_adjust(wspace=0.25)

# --- Left Panel: Micro-CT Setup ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Micro-CT Soil Core Acquisition", fontsize=11, fontweight="bold")

# X-ray beam (parallel rays from left)
for y_ray in np.linspace(1.7, 4.3, 5):
    ax_setup.annotate(
        "", xy=(3.85, y_ray), xytext=(0.5, y_ray),
        arrowprops=dict(arrowstyle="->", lw=1.6, color="#d95f02", alpha=0.85)
    )
ax_setup.text(2.1, 4.65, "X-ray beam", color="#d95f02", ha="center", fontsize=10, fontweight="bold")

# Soil core cylinder geometry
cx, y_bot, y_top, radius = 5.0, 1.4, 4.6, 0.95
cyl_body = patches.Rectangle(
    (cx - radius, y_bot), 2 * radius, y_top - y_bot,
    facecolor="#dfd3bc", edgecolor="#5c4b32", lw=1.5, alpha=0.85, zorder=2
)
cyl_top = patches.Ellipse(
    (cx, y_top), 2 * radius, 0.42,
    facecolor="#cfc0a3", edgecolor="#5c4b32", lw=1.5, zorder=5
)
cyl_bot = patches.Arc(
    (cx, y_bot), 2 * radius, 0.42, angle=0, theta1=180, theta2=360,
    color="#5c4b32", lw=1.5, zorder=5
)
ax_setup.add_patch(cyl_body)
ax_setup.add_patch(cyl_top)
ax_setup.add_patch(cyl_bot)
ax_setup.text(cx, 5.15, "Soil core", ha="center", fontsize=10, fontweight="bold")

# Rotation arrow around base
rot_arc = patches.Arc(
    (cx, 1.15), 1.5, 0.35, angle=0, theta1=200, theta2=340,
    color="#333333", lw=1.5
)
ax_setup.add_patch(rot_arc)
ax_setup.annotate(
    "", xy=(cx + 0.72, 1.10), xytext=(cx + 0.62, 1.07),
    arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333")
)

# Generate synthetic 3D soil pores (air voids)
rng = np.random.default_rng(7)
n_pores = 38
pore_r = rng.uniform(0.1, radius * 0.85, size=n_pores)
pore_phi = rng.uniform(0, 2 * np.pi, size=n_pores)
pore_y = rng.uniform(y_bot + 0.2, y_top - 0.15, size=n_pores)
pore_size = rng.uniform(18, 75, size=n_pores)

# Generate synthetic 3D branching root (main taproot + lateral roots)
t_main = np.linspace(0, 1, 50)
main_y = y_top - 0.1 - t_main * (y_top - y_bot - 0.35)
main_r = 0.25 * np.sin(np.pi * t_main)
main_phi = 1.8 * np.pi * t_main

laterals = []
for frac, phi_offset, span in [(0.25, 0.8, 0.55), (0.48, 2.7, 0.65), (0.68, 4.5, 0.50)]:
    idx = int(frac * (len(t_main) - 1))
    tl = np.linspace(0, 1, 20)
    ly = main_y[idx] - tl * 0.65
    lr = main_r[idx] + tl * span
    lphi = main_phi[idx] + phi_offset + 0.4 * tl
    laterals.append((lr, lphi, ly))

# Plot handles for rotating internal features
pore_scat = ax_setup.scatter([], [], facecolor="#ffffff", edgecolor="#8c7a5b", lw=0.7, alpha=0.8, zorder=3)
(main_root_line,) = ax_setup.plot([], [], color="#3b6e3b", lw=3.0, solid_capstyle="round", zorder=4)
lat_lines = [
    ax_setup.plot([], [], color="#4f8a4f", lw=1.6, solid_capstyle="round", zorder=4)[0]
    for _ in laterals
]

# Transmitted beam arrow to detector
ax_setup.annotate(
    "", xy=(8.05, 3.0), xytext=(6.2, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.2, color="#2b5c8f")
)

# Detector plate icon in setup view
det_rect = patches.Rectangle((8.2, 1.3), 0.35, 3.4, facecolor="#2b5c8f", edgecolor="black")
ax_setup.add_patch(det_rect)
ax_setup.text(8.38, 5.15, "Detector", ha="center", fontsize=10, fontweight="bold")

# --- Right Panel: Live 2D Radiographic Projection ---
det_h, det_w = 120, 70
det_img = ax_det.imshow(
    np.zeros((det_h, det_w)), cmap="gray", vmin=0.15, vmax=1.0,
    extent=[-radius, radius, y_bot, y_top], aspect="auto", origin="lower"
)
ax_det.set_title("2D Detector Projection", fontsize=11, fontweight="bold")
ax_det.set_xlabel("Detector X")
ax_det.set_ylabel("Detector Y")

grid_y, grid_x = np.mgrid[y_bot:y_top:complex(det_h), -radius:radius:complex(det_w)]

def render_projection(theta):
    # Base soil matrix attenuation (thicker through cylinder center)
    chord = np.sqrt(np.maximum(0.0, radius**2 - grid_x**2))
    img = 0.72 - 0.38 * (chord / radius)

    # Pores reduce X-ray attenuation (brighter spots on radiograph)
    px = pore_r * np.cos(pore_phi + theta)
    for x0, y0, s in zip(px, pore_y, pore_size):
        sigma = 0.03 + 0.0006 * s
        img += 0.16 * np.exp(-((grid_x - x0)**2 + (grid_y - y0)**2) / (2 * sigma**2))

    # Roots have lower density than mineral soil (brighter branching filaments)
    rx = main_r * np.cos(main_phi + theta)
    for x0, y0 in zip(rx[::2], main_y[::2]):
        img += 0.07 * np.exp(-((grid_x - x0)**2 + (grid_y - y0)**2) / (2 * 0.045**2))

    for lr, lphi, ly in laterals:
        lx = lr * np.cos(lphi + theta)
        for x0, y0 in zip(lx[::2], ly[::2]):
            img += 0.05 * np.exp(-((grid_x - x0)**2 + (grid_y - y0)**2) / (2 * 0.03**2))

    return np.clip(img, 0.15, 1.0)

def update(frame):
    theta = 2 * np.pi * frame / 72

    # Update pores
    px = cx + pore_r * np.cos(pore_phi + theta)
    depth = np.sin(pore_phi + theta)
    pore_scat.set_offsets(np.column_stack([px, pore_y]))
    pore_scat.set_sizes(pore_size * (0.75 + 0.25 * depth))

    # Update main root
    rx = cx + main_r * np.cos(main_phi + theta)
    main_root_line.set_data(rx, main_y)

    # Update lateral roots
    for line, (lr, lphi, ly) in zip(lat_lines, laterals):
        lx = cx + lr * np.cos(lphi + theta)
        line.set_data(lx, ly)

    # Update 2D detector radiograph
    det_img.set_data(render_projection(theta))

    return [pore_scat, main_root_line, det_img, *lat_lines]

ani = FuncAnimation(fig, update, frames=72, interval=50, blit=True)

save(ani, fig, args, "micro_ct_soil_roots_pores")
