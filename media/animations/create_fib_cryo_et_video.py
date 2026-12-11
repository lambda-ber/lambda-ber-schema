import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the cryo fib et voxels animation.", fps=12, gif_dpi=120)

fig, (ax_setup, ax_slice, ax_vox) = plt.subplots(1, 3, figsize=(12.6, 4.6), gridspec_kw={"width_ratios": (1.4, 1.0, 1.15)})
plt.subplots_adjust(wspace=0.28)

ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Cryo-FIB/Laser Milling + Cryo-ET", fontsize=10.2, fontweight="bold", pad=10.8)

ax_setup.add_patch(patches.Rectangle((0.35, 3.05), 0.72, 0.85, facecolor="#444444", edgecolor="black", lw=1.1, zorder=3))
ax_setup.text(0.71, 4.12, "e- Beam\n(Cryo-ET)", ha="center", fontsize=7.8, fontweight="bold", color="#1e293b")
ebeam_arrow = ax_setup.annotate("", xy=(4.45, 3.48), xytext=(1.12, 3.48), arrowprops=dict(arrowstyle="->", lw=2.6, color="#0284c7", alpha=0.9))

ax_setup.add_patch(patches.Polygon(((2.25, 5.75), (2.85, 5.95), (3.35, 5.05), (2.75, 4.85)), closed=True, facecolor="#991b1b", edgecolor="black", lw=1.1, zorder=4))
ax_setup.text(2.10, 5.30, "Laser / Cryo-FIB\n(Thin Layer Mill)", ha="right", va="center", fontsize=7.8, fontweight="bold", color="#991b1b")

fib_beam_line, = ax_setup.plot((3.05, 4.55), (4.95, 3.48), color="#ef4444", lw=3.0, alpha=0.0, zorder=6)
fib_glow = patches.Circle((4.55, 3.48), 0.22, facecolor="#f97316", edgecolor="none", alpha=0.0, zorder=6)
ax_setup.add_patch(fib_glow)

blk_x_right, blk_y_bot, blk_h, blk_init_w = 5.85, 2.05, 2.85, 1.35
sample_block = patches.Rectangle((blk_x_right - blk_init_w, blk_y_bot), blk_init_w, blk_h, facecolor="#bae6fd", edgecolor="#0369a1", lw=1.6, zorder=3)
ax_setup.add_patch(sample_block)
ax_setup.add_patch(patches.Rectangle((blk_x_right, blk_y_bot - 0.15), 0.28, blk_h + 0.30, facecolor="#475569", edgecolor="black", lw=1.1, zorder=4))
ax_setup.text(5.25, 1.21, "Vitrified Block\n(100 K Stage)", ha="center", fontsize=8.0, fontweight="bold", color="#0c4a6e")

n_slices = 10
slice_guides = []
for s_i in range(1, n_slices):
    sx = (blk_x_right - blk_init_w) + s_i * (blk_init_w / n_slices)
    ln, = ax_setup.plot((sx, sx), (blk_y_bot, blk_y_bot + blk_h), color="#0284c7", lw=0.6, ls=":", alpha=0.55, zorder=4)
    slice_guides.append(ln)

det_rays = [ax_setup.annotate("", xy=(8.25, yd), xytext=(6.18, 3.48), arrowprops=dict(arrowstyle="->", lw=1.2, ls="--", color="#0284c7", alpha=0.8)) for yd in (2.15, 2.80, 4.15, 4.80)]
ax_setup.add_patch(patches.Rectangle((8.32, 1.85), 0.35, 3.25, facecolor="#1e293b", edgecolor="black", lw=1.2, zorder=4))
ax_setup.text(8.50, 5.09, "Direct e-\nDetector", ha="center", fontsize=8.5, fontweight="bold")

mode_badge = ax_setup.text(5.0, 6.31, "", ha="center", va="center", fontsize=8.4, fontweight="bold", bbox=dict(boxstyle="round,pad=0.28", facecolor="#f8fafc", edgecolor="#cbd5e1"))
status_banner = ax_setup.text(5.0, 0.29, "", ha="center", va="center", fontsize=8.4, fontweight="bold", bbox=dict(boxstyle="round,pad=0.30", facecolor="#f7f7f7", edgecolor="#cccccc"))

res = 64
zz, yy, xx = np.mgrid[-1.0:1.0:complex(n_slices), -1.0:1.0:complex(res), -1.0:1.0:complex(res)]
vol_3d = np.full((n_slices, res, res), 0.55)
mito = ((xx + 0.25) / 0.38) ** 2 + ((yy - 0.22) / 0.28) ** 2 + ((zz + 0.10) / 0.72) ** 2
vol_3d -= 0.34 * np.exp(-((np.sqrt(mito) - 0.85) / 0.16) ** 2) + 0.14 * np.exp(-mito / 0.55)
ves1 = (xx - 0.35) ** 2 + (yy + 0.30) ** 2 + (zz - 0.15) ** 2
ves2 = (xx - 0.28) ** 2 + (yy - 0.35) ** 2 + (zz + 0.25) ** 2
vol_3d -= 0.32 * np.exp(-((np.sqrt(ves1) - 0.24) / 0.05) ** 2) + 0.28 * np.exp(-((np.sqrt(ves2) - 0.20) / 0.05) ** 2)
mem_x = -0.10 + 0.22 * np.sin(2.4 * yy + 1.2 * zz)
vol_3d -= 0.24 * np.exp(-((xx - mem_x) / 0.055) ** 2)
rng = np.random.default_rng(123)
vol_3d = np.clip(vol_3d + 0.035 * rng.standard_normal(vol_3d.shape), 0.08, 0.92)

slice_im = ax_slice.imshow(vol_3d[0], cmap="gray", vmin=0.10, vmax=0.85, extent=(-1.0, 1.0, -1.0, 1.0), origin="lower")
ax_slice.set_title("Exposed Layer (Cryo-ET)", fontsize=10.2, fontweight="bold")
ax_slice.set_xlabel("Voxel X (nm)", fontsize=8.5)
ax_slice.set_ylabel("Voxel Y (nm)", fontsize=8.5)
ax_slice.tick_params(labelsize=7.5)
layer_badge = ax_slice.text(0.5, 0.91, "", transform=ax_slice.transAxes, ha="center", va="center", fontsize=8.2, fontweight="bold", bbox=dict(boxstyle="round,pad=0.22", facecolor="#ffffff", edgecolor="#cccccc"))

ax_vox.set_xlim(-0.25, 1.65)
ax_vox.set_ylim(-0.20, 1.65)
ax_vox.set_aspect("equal")
ax_vox.axis("off")
ax_vox.set_title("3D Voxel Reconstruction", fontsize=10.2, fontweight="bold")

dx_iso, dy_iso, w_iso, h_iso = 0.055, 0.048, 0.95, 0.95
max_dx, max_dy = n_slices * dx_iso, n_slices * dy_iso
ax_vox.plot((0, w_iso, w_iso, 0, 0), (0, 0, h_iso, h_iso, 0), color="#cbd5e1", lw=1.0, ls="--", zorder=1)
ax_vox.plot((max_dx, max_dx + w_iso, max_dx + w_iso, max_dx, max_dx), (max_dy, max_dy, max_dy + h_iso, max_dy + h_iso, max_dy), color="#94a3b8", lw=1.1, ls="--", zorder=1)
for cx0, cy0 in ((0, 0), (w_iso, 0), (w_iso, h_iso), (0, h_iso)):
    ax_vox.plot((cx0, cx0 + max_dx), (cy0, cy0 + max_dy), color="#cbd5e1", lw=0.9, ls=":", zorder=1)
ax_vox.text(0.48, -0.10, "X", fontsize=8.0, fontweight="bold", color="#475569")
ax_vox.text(-0.10, 0.48, "Y", fontsize=8.0, fontweight="bold", color="#475569")
ax_vox.text(max_dx + w_iso + 0.05, max_dy + 0.15, "Z (Milled\nLayers)", fontsize=7.6, fontweight="bold", color="#0284c7")

vox_images, vox_borders = [], []
for s_i in range(n_slices):
    ox, oy = s_i * dx_iso, s_i * dy_iso
    im_s = ax_vox.imshow(vol_3d[s_i], cmap="gray", vmin=0.10, vmax=0.85, extent=(ox, ox + w_iso, oy, oy + h_iso), origin="lower", alpha=0.88, zorder=2 + s_i, visible=False)
    brd, = ax_vox.plot((ox, ox + w_iso, ox + w_iso, ox, ox), (oy, oy, oy + h_iso, oy + h_iso, oy), color="#0284c7", lw=1.1, zorder=2 + s_i + 0.5, visible=False)
    vox_images.append(im_s)
    vox_borders.append(brd)

vox_banner = ax_vox.text(0.70, 1.54, "", ha="center", va="center", fontsize=8.0, fontweight="bold", bbox=dict(boxstyle="round,pad=0.22", facecolor="#f0f9ff", edgecolor="#bae6fd"))

frames_per_cycle = 6
n_frames = n_slices * frames_per_cycle

def update(frame):
    s_idx, sub_f = frame // frames_per_cycle, frame % frames_per_cycle
    is_milling = (sub_f < 2) and (s_idx > 0)
    cur_w = blk_init_w * ((n_slices - s_idx) / n_slices)
    front_x = blk_x_right - cur_w
    sample_block.set_x(front_x)
    sample_block.set_width(cur_w)
    for g_i, ln in enumerate(slice_guides):
        ln.set_visible((g_i + 1) > s_idx)
    if is_milling:
        fib_beam_line.set_data((3.05, front_x), (4.95, 3.48))
        fib_beam_line.set_alpha(0.95)
        fib_glow.center = (front_x, 3.48)
        fib_glow.set_alpha(0.85)
        ebeam_arrow.set_alpha(0.20)
        for arr in det_rays:
            arr.set_alpha(0.15)
        mode_badge.set_text("STEP 1: Laser / Cryo-FIB Milling (~20 nm)")
        mode_badge.set_color("#b91c1c")
        n_acq = s_idx
    else:
        fib_beam_line.set_alpha(0.0)
        fib_glow.set_alpha(0.0)
        ebeam_arrow.set_alpha(0.95)
        for arr in det_rays:
            arr.set_alpha(0.85)
        mode_badge.set_text("STEP 2: Cryo-ET Tilt-Series Measurement")
        mode_badge.set_color("#0369a1")
        n_acq = s_idx + 1
    slice_im.set_data(vol_3d[s_idx])
    layer_badge.set_text(f"Slice Z = {s_idx + 1} / {n_slices}")
    for k in range(n_slices):
        show_k = k < n_acq
        vox_images[k].set_visible(show_k)
        vox_borders[k].set_visible(show_k)
        vox_borders[k].set_color("#ef4444" if k == n_acq - 1 else "#0284c7")
        vox_borders[k].set_linewidth(1.6 if k == n_acq - 1 else 0.9)
    vox_banner.set_text(f"Voxels Built: {n_acq * res * res:,} ({n_acq}/{n_slices} layers)")
    status_banner.set_text(f"Cycle {s_idx + 1}/{n_slices}   |   Depth Milled: {s_idx * 20} nm   |   3D Tomogram Stack")
    return [sample_block, fib_beam_line, fib_glow, slice_im, layer_badge, mode_badge, vox_banner, status_banner, *slice_guides, *vox_images, *vox_borders]

ani = FuncAnimation(fig, update, frames=n_frames, interval=95, blit=True)

save(ani, fig, args, "cryo_fib_et_voxels")
