import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the xfm root flyscan animation.", fps=15)

fig = plt.figure(figsize=(11, 4.8))
gs = fig.add_gridspec(2, 4, width_ratios=(1.35, 1.35, 1.0, 1.0), wspace=0.32, hspace=0.38)

ax_setup = fig.add_subplot(gs[:, 0:2])
ax_ca = fig.add_subplot(gs[0, 2])
ax_k  = fig.add_subplot(gs[0, 3])
ax_fe = fig.add_subplot(gs[1, 2])
ax_zn = fig.add_subplot(gs[1, 3])

# --- Left Panel: XFM Microprobe Fly-Scan Setup ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("X-ray Fluorescence Microscopy (XFM) Fly-Scan", fontsize=11, fontweight="bold")

# Incident X-ray beam + Focusing optics (KB mirrors / Zone Plate)
ax_setup.annotate(
    "", xy=(2.3, 3.25), xytext=(0.3, 3.25),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#d95f02")
)
ax_setup.text(1.25, 3.65, "X-ray\nbeam", color="#d95f02", ha="center", fontsize=8.5, fontweight="bold")

kb_top = patches.Rectangle((2.35, 3.48), 0.75, 0.14, angle=-8, facecolor="#4a90d9", edgecolor="black", lw=0.9)
kb_bot = patches.Rectangle((2.35, 2.88), 0.75, 0.14, angle=8, facecolor="#4a90d9", edgecolor="black", lw=0.9)
ax_setup.add_patch(kb_top)
ax_setup.add_patch(kb_bot)
ax_setup.text(2.72, 2.35, "Focusing\noptics", ha="center", fontsize=8, fontweight="bold", color="#2b5c8f")

# Focused microprobe cone converging onto sample plane (x = 5.2)
focal_x, focal_y = 5.2, 3.25
beam_cone = patches.Polygon(
    ((3.12, 3.45), (3.12, 3.05), (focal_x, focal_y)),
    closed=True, facecolor="#ff944d", alpha=0.55, edgecolor="#d95f02", lw=1.0, zorder=2
)
ax_setup.add_patch(beam_cone)

# XY Fly-Scan Stage & Sample Frame (moves relative to fixed beam spot)
stage_w, stage_h = 2.2, 2.2
stage_rect = patches.Rectangle((0, 0), stage_w, stage_h, facecolor="#f4f1ea", edgecolor="#5c4b32", lw=1.8, zorder=3)
ax_setup.add_patch(stage_rect)

# 10x10 scan grid overlay on the sample
N = 10
grid_lines_h = [ax_setup.plot((), (), color="#cccccc", lw=0.5, zorder=4)[0] for _ in range(N + 1)]
grid_lines_v = [ax_setup.plot((), (), color="#cccccc", lw=0.5, zorder=4)[0] for _ in range(N + 1)]

# Root silhouette inside the sample frame (defined in normalized sample coords)
t_root = np.linspace(0.05, 0.95, 40)
root_main_u = 0.50 + 0.08 * np.sin(2.0 * np.pi * t_root)
root_main_v = 1.0 - t_root

lat1_t = np.linspace(0, 1, 15)
lat1_u = 0.53 + 0.34 * lat1_t
lat1_v = 0.65 - 0.18 * lat1_t

lat2_t = np.linspace(0, 1, 15)
lat2_u = 0.45 - 0.32 * lat2_t
lat2_v = 0.45 - 0.16 * lat2_t

root_main_line, = ax_setup.plot((), (), color="#4d7c3f", lw=6.0, solid_capstyle="round", alpha=0.85, zorder=5)
root_lat1_line, = ax_setup.plot((), (), color="#659b54", lw=2.8, solid_capstyle="round", alpha=0.85, zorder=5)
root_lat2_line, = ax_setup.plot((), (), color="#659b54", lw=2.8, solid_capstyle="round", alpha=0.85, zorder=5)

# Fixed microprobe focal spot marker
focal_dot, = ax_setup.plot((focal_x,), (focal_y,), marker="o", markersize=6, color="#ff2a00", zorder=7)
stage_label = ax_setup.text(5.2, 1.35, "XY Fly-Scan Stage", ha="center", fontsize=8.5, fontweight="bold", color="#5c4b32")

# Vortex / SDD Fluorescence Detector (positioned off-axis to collect emitted XRF)
sdd_body = patches.Rectangle((7.3, 4.35), 1.3, 0.55, angle=-25, facecolor="#3b7a57", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(sdd_body)
ax_setup.text(8.15, 5.15, "SDD XRF\nDetector", ha="center", fontsize=8.5, fontweight="bold", color="#2a573e")

xrf_arrows = []
for dy in (-0.15, 0.0, 0.15):
    arr = ax_setup.annotate(
        "", xy=(7.35, 4.35 + dy), xytext=(focal_x + 0.08, focal_y + 0.08),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls=":", color="#3b7a57", alpha=0.85)
    )
    xrf_arrows.append(arr)

status_text = ax_setup.text(
    5.0, 0.55, "", ha="center", va="center", fontsize=9.5, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Generate Synthetic 10x10 Elemental Maps for the Root ---
uu, vv = np.meshgrid(np.linspace(0.05, 0.95, N), np.linspace(0.05, 0.95, N))

dist_main = np.abs(uu - (0.50 + 0.08 * np.sin(2.0 * np.pi * (1.0 - vv))))
in_main = np.exp(-(dist_main / 0.11)**2)

dist_lat1 = np.sqrt((uu - np.clip(uu, 0.53, 0.87))**2 + (vv - (0.65 - 0.18 * np.clip((uu - 0.53) / 0.34, 0, 1)))**2)
in_lat1 = np.exp(-(dist_lat1 / 0.08)**2)

dist_lat2 = np.sqrt((uu - np.clip(uu, 0.13, 0.45))**2 + (vv - (0.45 - 0.16 * np.clip((0.45 - uu) / 0.32, 0, 1)))**2)
in_lat2 = np.exp(-(dist_lat2 / 0.08)**2)

root_mask = np.clip(in_main + 0.75 * in_lat1 + 0.75 * in_lat2, 0.0, 1.0)
rng = np.random.default_rng(21)

map_ca = 0.08 + 0.85 * root_mask + 0.07 * rng.uniform(0, 1, (N, N))
map_k  = 0.06 + 0.75 * root_mask + 0.25 * in_lat1 + 0.25 * in_lat2 + 0.06 * rng.uniform(0, 1, (N, N))
epidermis = np.exp(-((dist_main - 0.09) / 0.045)**2)
map_fe = 0.05 + 0.90 * epidermis + 0.08 * rng.uniform(0, 1, (N, N))
junctions = np.exp(-((uu - 0.53)**2 + (vv - 0.65)**2) / 0.018) + np.exp(-((uu - 0.45)**2 + (vv - 0.45)**2) / 0.018)
apex = np.exp(-((uu - 0.50)**2 + (vv - 0.08)**2) / 0.02)
map_zn = 0.05 + 0.35 * root_mask + 0.65 * junctions + 0.60 * apex + 0.06 * rng.uniform(0, 1, (N, N))

elements = (
    (ax_ca, map_ca, "Ca (Calcium)", "YlGnBu"),
    (ax_k,  map_k,  "K (Potassium)", "Purples"),
    (ax_fe, map_fe, "Fe (Iron)", "OrRd"),
    (ax_zn, map_zn, "Zn (Zinc)", "viridis"),
)

buffers = []
im_handles = []
for ax_el, full_map, title, cmap_name in elements:
    buf = np.full((N, N), np.nan)
    buffers.append(buf)
    cmap_obj = plt.get_cmap(cmap_name).copy()
    cmap_obj.set_bad(color="#eaeaea")
    im = ax_el.imshow(buf, cmap=cmap_obj, vmin=0.0, vmax=1.05, origin="lower", extent=(0, N, 0, N))
    im_handles.append(im)
    ax_el.set_title(title, fontsize=9.5, fontweight="bold")
    ax_el.set_xticks(range(0, N + 1, 2))
    ax_el.set_yticks(range(0, N + 1, 2))
    ax_el.tick_params(labelsize=7)
    ax_el.grid(True, which="both", color="#ffffff", lw=0.6, alpha=0.6)

# Build serpentine (boustrophedon) fly-scan trajectory from top row to bottom row
scan_order = []
for r_idx in range(N - 1, -1, -1):
    cols = range(N) if (N - 1 - r_idx) % 2 == 0 else range(N - 1, -1, -1)
    for c_idx in cols:
        scan_order.append((r_idx, c_idx))

def update(frame):
    if frame == 0:
        for buf in buffers:
            buf[:, :] = np.nan

    row_i, col_i = scan_order[frame]

    for buf, (_, full_map, _, _) in zip(buffers, elements):
        buf[row_i, col_i] = full_map[row_i, col_i]

    for im, buf in zip(im_handles, buffers):
        im.set_data(buf)

    u_curr = (col_i + 0.5) / N
    v_curr = (row_i + 0.5) / N
    x0 = focal_x - u_curr * stage_w
    y0 = focal_y - v_curr * stage_h

    stage_rect.set_xy((x0, y0))
    stage_label.set_position((x0 + stage_w * 0.5, y0 - 0.28))

    for i in range(N + 1):
        frac = i / N
        grid_lines_h[i].set_data((x0, x0 + stage_w), (y0 + frac * stage_h, y0 + frac * stage_h))
        grid_lines_v[i].set_data((x0 + frac * stage_w, x0 + frac * stage_w), (y0, y0 + stage_h))

    root_main_line.set_data(x0 + root_main_u * stage_w, y0 + root_main_v * stage_h)
    root_lat1_line.set_data(x0 + lat1_u * stage_w, y0 + lat1_v * stage_h)
    root_lat2_line.set_data(x0 + lat2_u * stage_w, y0 + lat2_v * stage_h)

    status_text.set_text(f"Fly-Scan Tile: ({col_i + 1}, {N - row_i})   |   Progress: {frame + 1} / {N * N}")

    return [
        stage_rect, stage_label, root_main_line, root_lat1_line, root_lat2_line,
        status_text, *im_handles, *grid_lines_h, *grid_lines_v
    ]

ani = FuncAnimation(fig, update, frames=len(scan_order), interval=80, blit=True)

save(ani, fig, args, "xfm_root_flyscan")
