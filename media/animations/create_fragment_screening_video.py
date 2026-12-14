import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the mx fragment screening animation.", fps=10, gif_dpi=120)

fig, (ax_setup, ax_diff, ax_dens) = plt.subplots(
    1, 3, figsize=(12.6, 4.7), gridspec_kw={"width_ratios": (1.42, 1.0, 1.15)}
)
plt.subplots_adjust(wspace=0.28)

ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("MX Fragment Screening Pipeline", fontsize=10.5, fontweight="bold")

ax_setup.annotate(
    "", xy=(4.65, 3.85), xytext=(0.45, 3.85),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#d95f02")
)
ax_setup.text(2.35, 4.22, "Automated X-ray\nBeamline", color="#d95f02", ha="center", fontsize=8.8, fontweight="bold")

gx_pos, gy_pos = 5.15, 3.85
ax_setup.add_patch(patches.Rectangle((4.10, 3.45), 0.42, 0.80, facecolor="#555555", edgecolor="black", lw=1.2, zorder=2))
ax_setup.add_patch(patches.Rectangle((4.52, 3.78), 0.42, 0.14, facecolor="#b0b0b0", edgecolor="#444444", lw=1.0, zorder=2))
ax_setup.add_patch(patches.Ellipse((5.08, 3.85), 0.36, 0.22, fill=False, edgecolor="#2b5c8f", lw=1.5, zorder=3))
ax_setup.add_patch(patches.RegularPolygon((5.08, 3.85), numVertices=6, radius=0.11, facecolor="#4fc3f7", edgecolor="#01579b", lw=1.0, zorder=4))

for y_d in (2.35, 3.05, 4.65, 5.35):
    ax_setup.annotate(
        "", xy=(8.15, y_d), xytext=(5.28, 3.85),
        arrowprops=dict(arrowstyle="->", lw=1.25, ls="--", color="#2b5c8f", alpha=0.75)
    )
ax_setup.plot((5.28, 7.98), (3.85, 3.85), color="#d95f02", lw=1.5, alpha=0.55)
ax_setup.add_patch(patches.Rectangle((7.95, 3.71), 0.12, 0.28, facecolor="#111111", zorder=5))
ax_setup.add_patch(patches.Rectangle((8.25, 2.15), 0.36, 3.4, facecolor="#1f4e78", edgecolor="black", lw=1.2, zorder=4))
ax_setup.text(8.43, 5.80, "Area\nDetector", ha="center", fontsize=8.8, fontweight="bold")

dewar_box = patches.FancyBboxPatch(
    (0.55, 1.15), 4.25, 1.45, boxstyle="round,pad=0.05,rounding_size=0.12",
    facecolor="#eef3f8", edgecolor="#3b6998", lw=1.6, zorder=2
)
ax_setup.add_patch(dewar_box)
ax_setup.text(2.67, 2.78, "Puck (Fragment-Soaked Crystals)", ha="center", fontsize=8.3, fontweight="bold", color="#1b3b5c")

n_frags = 12
hit_indices = (2, 6, 9)
frag_dots = []
frag_coords = []
for idx_f in range(n_frags):
    fx = 1.02 + (idx_f % 6) * 0.66
    fy = 2.12 - (idx_f // 6) * 0.58
    frag_coords.append((fx, fy))
    dot = patches.Circle((fx, fy), 0.17, facecolor="#90a4ae", edgecolor="#37474f", lw=1.1, zorder=4)
    ax_setup.add_patch(dot)
    ax_setup.text(fx, fy, f"F{idx_f + 1}", ha="center", va="center", fontsize=6.5, fontweight="bold", color="#ffffff", zorder=5)
    frag_dots.append(dot)

robot_arm, = ax_setup.plot((), (), color="#00897b", lw=2.4, ls="-.", zorder=3)
robot_grip = patches.Circle((0, 0), 0.22, fill=False, edgecolor="#00897b", lw=2.0, zorder=6)
ax_setup.add_patch(robot_grip)

status_banner = ax_setup.text(
    5.0, 0.52, "", ha="center", va="center", fontsize=8.8, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

det_res = 128
gy, gx = np.mgrid[-1.0:1.0:complex(det_res), -1.0:1.0:complex(det_res)]
r_det = np.sqrt(gx ** 2 + gy ** 2)

diff_im = ax_diff.imshow(np.zeros((det_res, det_res)), cmap="gray_r", vmin=0.0, vmax=1.0, extent=(-1.0, 1.0, -1.0, 1.0), origin="lower")
ax_diff.add_patch(patches.Circle((0, 0), 0.08, facecolor="#222222", edgecolor="black", lw=0.8, zorder=5))
for r_ring, lbl in ((0.44, "2.5 Å"), (0.82, "1.5 Å")):
    ax_diff.add_patch(patches.Circle((0, 0), r_ring, fill=False, edgecolor="#888888", ls=":", lw=0.8, zorder=4))
    ax_diff.text(0.03, r_ring + 0.02, lbl, color="#555555", fontsize=7)

ax_diff.set_title("Diffraction Snapshot", fontsize=10.5, fontweight="bold")
ax_diff.set_xlabel("Detector X", fontsize=8.5)
ax_diff.set_ylabel("Detector Y", fontsize=8.5)
ax_diff.tick_params(labelsize=7.5)

rng = np.random.default_rng(64)
hkl = np.mgrid[-6:7, -6:7, -6:7].reshape(3, -1).T
hkl = hkl[np.linalg.norm(hkl, axis=1) > 0.5]
q_base = hkl * np.array((0.14, 0.155, 0.17))
f_base = rng.uniform(0.4, 1.0, size=len(q_base)) * np.exp(-0.85 * np.linalg.norm(q_base, axis=1) ** 2)

def render_crystal_diff(seed_idx):
    lrng = np.random.default_rng(100 + seed_idx)
    ang = lrng.uniform(0, 2 * np.pi)
    ca, sa = np.cos(ang), np.sin(ang)
    rmat = np.vstack(((1.0, 0.0, 0.0), (0.0, ca, -sa), (0.0, sa, ca)))
    q_rot = q_base @ rmat.T
    q_perp2 = q_rot[:, 0] ** 2 + q_rot[:, 1] ** 2
    ewald = np.abs(q_rot[:, 2] - 0.18 * q_perp2)
    mask = (ewald < 0.027) & (q_perp2 > 0.015) & (q_perp2 < 0.94)
    img = 0.05 + 0.06 * np.exp(-((r_det - 0.36) / 0.15) ** 2)
    active_q = q_rot[mask]
    # Partial-occupancy fragments change intensities by only a few percent; hits
    # are found in the maps, not by eye in a single diffraction image.
    scale = 0.04
    perturb = 1.0 + scale * lrng.standard_normal(len(active_q))
    active_i = np.maximum(0.1, f_base[mask] * perturb) * np.exp(-(ewald[mask] / 0.014) ** 2)
    for (qx, qy, _), inten in zip(active_q, active_i):
        img += 1.25 * inten * np.exp(-((gx - qx) ** 2 + (gy - qy) ** 2) / (2 * 0.018 ** 2))
    return np.clip(img, 0.0, 1.0)

map_n = 96
my, mx = np.mgrid[-1.0:1.0:complex(map_n), -1.0:1.0:complex(map_n)]
pw1 = np.exp(-(((mx + 0.45) ** 2) / 0.08 + ((my - 0.10) ** 2) / 0.32))
pw2 = np.exp(-(((mx - 0.48) ** 2) / 0.08 + ((my + 0.05) ** 2) / 0.30))
pfl = np.exp(-(((mx - 0.02) ** 2) / 0.28 + ((my + 0.55) ** 2) / 0.06))
protein_map = np.clip(pw1 + pw2 + pfl, 0.0, 1.0)

ax_dens.imshow(protein_map, cmap="Blues", vmin=0.0, vmax=1.35, extent=(-1.0, 1.0, -1.0, 1.0), origin="lower", alpha=0.85)
ax_dens.plot((-0.55, -0.35, -0.35, -0.52), (0.55, 0.25, -0.25, -0.55), color="#1b4f72", lw=2.2)
ax_dens.plot((0.55, 0.38, 0.38, 0.52), (0.50, 0.20, -0.25, -0.52), color="#1b4f72", lw=2.2)
ax_dens.plot((-0.35, 0.0, 0.38), (-0.52, -0.62, -0.50), color="#1b4f72", lw=2.2)
ax_dens.text(0.0, -0.84, "Active-Site Binding Pocket", ha="center", fontsize=8.0, fontweight="bold", color="#1b3b5c")

fo_fc_im = ax_dens.imshow(np.zeros((map_n, map_n)), cmap="Greens", vmin=0.0, vmax=1.0, extent=(-1.0, 1.0, -1.0, 1.0), origin="lower", alpha=0.75)
frag_ring = patches.RegularPolygon((0.0, 0.05), numVertices=6, radius=0.18, fill=False, edgecolor="#d95f02", lw=2.4, zorder=6, visible=False)
frag_tail, = ax_dens.plot((0.0, 0.0, 0.16), (0.23, 0.42, 0.52), color="#d95f02", lw=2.4, zorder=6, visible=False)
ax_dens.add_patch(frag_ring)

hit_banner = ax_dens.text(
    0.5, 0.91, "", transform=ax_dens.transAxes, ha="center", va="center", fontsize=8.8, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.25", facecolor="#ffffff", edgecolor="#cccccc")
)
ax_dens.set_title("Difference Map (Fo-Fc / PanDDA event map)", fontsize=10.2, fontweight="bold")
ax_dens.set_xlabel("Pocket X (Å)", fontsize=8.5)
ax_dens.set_ylabel("Pocket Y (Å)", fontsize=8.5)
# Map coordinates run -1..1; one unit is 8 Å, so the pocket is ~10-15 Å across
# and the fragment ring (radius 0.18) is ~2.9 Å across, about a benzene ring.
_ticks = (-1.0, -0.5, 0.0, 0.5, 1.0)
ax_dens.set_xticks(_ticks, [f"{8 * t:g}" for t in _ticks])
ax_dens.set_yticks(_ticks, [f"{8 * t:g}" for t in _ticks])
ax_dens.tick_params(labelsize=7.5)

def make_hit_density(frag_idx):
    if frag_idx == 2:
        d1 = 0.92 * np.exp(-(((mx - 0.00) ** 2) / 0.032 + ((my - 0.05) ** 2) / 0.032))
        d2 = 0.72 * np.exp(-(((mx - 0.08) ** 2) / 0.018 + ((my - 0.40) ** 2) / 0.022))
        return np.clip(d1 + d2, 0.0, 1.0)
    elif frag_idx == 6:
        d1 = 0.95 * np.exp(-(((mx + 0.08) ** 2) / 0.035 + ((my - 0.02) ** 2) / 0.035))
        d2 = 0.75 * np.exp(-(((mx + 0.14) ** 2) / 0.020 + ((my + 0.30) ** 2) / 0.020))
        return np.clip(d1 + d2, 0.0, 1.0)
    else:
        d1 = 0.90 * np.exp(-(((mx - 0.09) ** 2) / 0.034 + ((my - 0.08) ** 2) / 0.034))
        d2 = 0.78 * np.exp(-(((mx - 0.12) ** 2) / 0.022 + ((my - 0.42) ** 2) / 0.018))
        return np.clip(d1 + d2, 0.0, 1.0)

frames_per_frag = 5
n_frames = n_frags * frames_per_frag

def update(frame):
    frag_idx = frame // frames_per_frag
    is_hit = frag_idx in hit_indices
    fx, fy = frag_coords[frag_idx]
    robot_arm.set_data((fx, gx_pos), (fy, gy_pos))
    robot_grip.center = (fx, fy)

    for i, dot in enumerate(frag_dots):
        if i < frag_idx:
            dot.set_facecolor("#2e7d32" if i in hit_indices else "#b0bec5")
        elif i == frag_idx:
            dot.set_facecolor("#ff8f00")
        else:
            dot.set_facecolor("#78909c")

    diff_im.set_data(render_crystal_diff(frag_idx))

    if is_hit:
        fo_fc_im.set_data(make_hit_density(frag_idx))
        frag_ring.set_visible(True)
        frag_tail.set_visible(True)
        if frag_idx == 2:
            frag_ring.xy = (0.00, 0.05)
            frag_tail.set_data((0.00, 0.00, 0.16), (0.23, 0.42, 0.52))
        elif frag_idx == 6:
            frag_ring.xy = (-0.08, 0.02)
            frag_tail.set_data((-0.08, -0.14, -0.22), (-0.16, -0.32, -0.42))
        else:
            frag_ring.xy = (0.09, 0.08)
            frag_tail.set_data((0.09, 0.12, 0.24), (0.26, 0.44, 0.50))
        hit_banner.set_text(f"Frag-{frag_idx + 1:02d}: LIGAND HIT (+3.5 sigma)")
        hit_banner.set_color("#1b5e20")
    else:
        noise_map = np.clip(0.14 * rng.uniform(0, 1, (map_n, map_n)) * (1.0 - protein_map), 0.0, 1.0)
        fo_fc_im.set_data(noise_map)
        frag_ring.set_visible(False)
        frag_tail.set_visible(False)
        hit_banner.set_text(f"Frag-{frag_idx + 1:02d}: Apo / No Binding")
        hit_banner.set_color("#555555")

    hits_so_far = sum(1 for h in hit_indices if h <= frag_idx)
    status_banner.set_text(f"Screened: {frag_idx + 1} / {n_frags} Compounds   |   Confirmed Hits: {hits_so_far}")
    return [robot_arm, robot_grip, diff_im, fo_fc_im, frag_ring, frag_tail, hit_banner, status_banner, *frag_dots]

ani = FuncAnimation(fig, update, frames=n_frames, interval=110, blit=True)

save(ani, fig, args, "mx_fragment_screening")
