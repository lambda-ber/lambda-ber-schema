import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the cryo-FIB lamella + cryo-ET animation.", fps=12, gif_dpi=120)

# Cryo-FIB-ET: an ion beam thins a vitrified cell to a ~150 nm lamella once,
# then a TEM records a tilt series through the lamella, and the tomogram is
# reconstructed from those projections.

fig, (ax_setup, ax_proj, ax_vox) = plt.subplots(1, 3, figsize=(12.6, 4.6), gridspec_kw={"width_ratios": (1.4, 1.0, 1.15)})
plt.subplots_adjust(wspace=0.28)

ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Cryo-FIB Lamella Milling + Cryo-ET", fontsize=10.2, fontweight="bold", pad=10.8)

# TEM electron beam (transmission, left to right through the sample)
ax_setup.add_patch(patches.Rectangle((0.35, 3.05), 0.72, 0.85, facecolor="#444444", edgecolor="black", lw=1.1, zorder=3))
ax_setup.text(0.71, 4.12, "TEM\ne- beam", ha="center", fontsize=7.8, fontweight="bold", color="#1e293b")
ebeam_arrow = ax_setup.annotate("", xy=(4.35, 3.48), xytext=(1.12, 3.48), arrowprops=dict(arrowstyle="->", lw=2.6, color="#0284c7", alpha=0.9))

# Focused ion beam column (upper left, shallow angle onto the sample)
ax_setup.add_patch(patches.Polygon(((2.25, 5.75), (2.85, 5.95), (3.35, 5.05), (2.75, 4.85)), closed=True, facecolor="#991b1b", edgecolor="black", lw=1.1, zorder=4))
ax_setup.text(2.10, 5.30, "Cryo-FIB\n(ion beam)", ha="right", va="center", fontsize=7.8, fontweight="bold", color="#991b1b")
fib_beam_line, = ax_setup.plot((3.05, 4.55), (4.95, 3.48), color="#ef4444", lw=3.0, alpha=0.0, zorder=6)
fib_glow = patches.Circle((4.55, 3.48), 0.22, facecolor="#f97316", edgecolor="none", alpha=0.0, zorder=6)
ax_setup.add_patch(fib_glow)

# Vitrified cell on a grid; milled from both faces down to a thin lamella
blk_cx, blk_y_bot, blk_h, blk_init_w, lam_w = 5.20, 2.05, 2.85, 1.35, 0.16
sample_block = patches.Rectangle((blk_cx - blk_init_w / 2, blk_y_bot), blk_init_w, blk_h, facecolor="#bae6fd", edgecolor="#0369a1", lw=1.6, zorder=3, rotation_point="center")
ax_setup.add_patch(sample_block)
ax_setup.add_patch(patches.Rectangle((blk_cx - 0.85, blk_y_bot - 0.30), 1.70, 0.22, facecolor="#475569", edgecolor="black", lw=1.1, zorder=4))
ax_setup.text(blk_cx, 1.02, "Vitrified cell on grid\n(cryo stage, ~100 K)", ha="center", fontsize=7.8, fontweight="bold", color="#0c4a6e")

det_rays = [ax_setup.annotate("", xy=(8.25, yd), xytext=(5.40, 3.48), arrowprops=dict(arrowstyle="->", lw=1.2, ls="--", color="#0284c7", alpha=0.8)) for yd in (2.15, 2.80, 4.15, 4.80)]
ax_setup.add_patch(patches.Rectangle((8.32, 1.85), 0.35, 3.25, facecolor="#1e293b", edgecolor="black", lw=1.2, zorder=4))
ax_setup.text(8.50, 5.09, "Direct e-\nDetector", ha="center", fontsize=8.5, fontweight="bold")

mode_badge = ax_setup.text(5.0, 6.31, "", ha="center", va="center", fontsize=8.4, fontweight="bold", bbox=dict(boxstyle="round,pad=0.28", facecolor="#f8fafc", edgecolor="#cbd5e1"))
status_banner = ax_setup.text(5.0, 0.29, "", ha="center", va="center", fontsize=8.2, fontweight="bold", bbox=dict(boxstyle="round,pad=0.30", facecolor="#f7f7f7", edgecolor="#cccccc"))

# Synthetic lamella volume: z = depth along the beam (~150 nm), y/x = in-plane (~1 µm)
n_layers, res = 10, 64
half_xy_nm, lamella_nm = 500.0, 150.0
zz, yy, xx = np.mgrid[-1.0:1.0:complex(n_layers), -1.0:1.0:complex(res), -1.0:1.0:complex(res)]
vol_3d = np.full((n_layers, res, res), 0.55)
mito = ((xx + 0.25) / 0.38) ** 2 + ((yy - 0.22) / 0.28) ** 2 + ((zz + 0.10) / 0.72) ** 2
vol_3d -= 0.34 * np.exp(-((np.sqrt(mito) - 0.85) / 0.16) ** 2) + 0.14 * np.exp(-mito / 0.55)
ves1 = (xx - 0.35) ** 2 + (yy + 0.30) ** 2 + (zz - 0.15) ** 2
ves2 = (xx - 0.28) ** 2 + (yy - 0.35) ** 2 + (zz + 0.25) ** 2
vol_3d -= 0.32 * np.exp(-((np.sqrt(ves1) - 0.24) / 0.05) ** 2) + 0.28 * np.exp(-((np.sqrt(ves2) - 0.20) / 0.05) ** 2)
mem_x = -0.10 + 0.22 * np.sin(2.4 * yy + 1.2 * zz)
vol_3d -= 0.24 * np.exp(-((xx - mem_x) / 0.055) ** 2)
rng = np.random.default_rng(123)
vol_3d = np.clip(vol_3d + 0.035 * rng.standard_normal(vol_3d.shape), 0.08, 0.92)
vol_mean = vol_3d.mean()

x_nm = np.linspace(-half_xy_nm, half_xy_nm, res)
z_nm = np.linspace(-lamella_nm / 2, lamella_nm / 2, n_layers)


def project(theta_deg):
    """Projection through the lamella at a tilt about the Y axis (shear approximation)."""
    shift = np.tan(np.radians(theta_deg)) * z_nm
    proj = np.zeros((res, res))
    for k in range(n_layers):
        for j in range(res):
            proj[j] += np.interp(x_nm, x_nm + shift[k], vol_3d[k, j], left=vol_mean, right=vol_mean)
    return proj / n_layers


extent_nm = (-half_xy_nm, half_xy_nm, -half_xy_nm, half_xy_nm)
proj_im = ax_proj.imshow(np.full((res, res), vol_mean), cmap="gray", vmin=0.30, vmax=0.62, extent=extent_nm, origin="lower")
ax_proj.set_title("Tilt Image (Projection)", fontsize=10.2, fontweight="bold")
ax_proj.set_xlabel("X (nm)", fontsize=8.5)
ax_proj.set_ylabel("Y (nm)", fontsize=8.5)
ax_proj.tick_params(labelsize=7.5)
proj_badge = ax_proj.text(0.5, 0.91, "", transform=ax_proj.transAxes, ha="center", va="center", fontsize=8.2, fontweight="bold", bbox=dict(boxstyle="round,pad=0.22", facecolor="#ffffff", edgecolor="#cccccc"))

ax_vox.set_xlim(-0.25, 1.65)
ax_vox.set_ylim(-0.20, 1.65)
ax_vox.set_aspect("equal")
ax_vox.axis("off")
ax_vox.set_title("Tomogram (Back-Projection)", fontsize=10.2, fontweight="bold")

dx_iso, dy_iso, w_iso, h_iso = 0.055, 0.048, 0.95, 0.95
max_dx, max_dy = n_layers * dx_iso, n_layers * dy_iso
ax_vox.plot((0, w_iso, w_iso, 0, 0), (0, 0, h_iso, h_iso, 0), color="#cbd5e1", lw=1.0, ls="--", zorder=1)
ax_vox.plot((max_dx, max_dx + w_iso, max_dx + w_iso, max_dx, max_dx), (max_dy, max_dy, max_dy + h_iso, max_dy + h_iso, max_dy), color="#94a3b8", lw=1.1, ls="--", zorder=1)
for cx0, cy0 in ((0, 0), (w_iso, 0), (w_iso, h_iso), (0, h_iso)):
    ax_vox.plot((cx0, cx0 + max_dx), (cy0, cy0 + max_dy), color="#cbd5e1", lw=0.9, ls=":", zorder=1)
ax_vox.text(0.48, -0.10, "X", fontsize=8.0, fontweight="bold", color="#475569")
ax_vox.text(-0.10, 0.48, "Y", fontsize=8.0, fontweight="bold", color="#475569")
ax_vox.text(max_dx + w_iso + 0.05, max_dy + 0.15, "Z (lamella\n~150 nm)", fontsize=7.6, fontweight="bold", color="#0284c7")

vox_images = []
for s_i in range(n_layers):
    ox, oy = s_i * dx_iso, s_i * dy_iso
    im_s = ax_vox.imshow(np.full((res, res), vol_mean), cmap="gray", vmin=0.10, vmax=0.85, extent=(ox, ox + w_iso, oy, oy + h_iso), origin="lower", alpha=0.88, zorder=2 + s_i, visible=False)
    vox_images.append(im_s)
    ax_vox.plot((ox, ox + w_iso, ox + w_iso, ox, ox), (oy, oy, oy + h_iso, oy + h_iso, oy), color="#0284c7", lw=0.6, zorder=2 + s_i + 0.5)

vox_banner = ax_vox.text(0.70, 1.54, "", ha="center", va="center", fontsize=8.0, fontweight="bold", bbox=dict(boxstyle="round,pad=0.22", facecolor="#f0f9ff", edgecolor="#bae6fd"))

# Streak noise that fades as more tilts are back-projected
streaks = 0.18 * rng.standard_normal((n_layers, res, res))

n_mill = 20
tilts = np.arange(-60, 61, 3)  # 41 tilts, 3° steps
n_frames = n_mill + len(tilts)
start_thick_nm = 10000.0


def update(frame):
    if frame < n_mill:
        frac = (frame + 1) / n_mill
        cur_w = blk_init_w - (blk_init_w - lam_w) * frac
        sample_block.set_angle(0.0)
        sample_block.set_x(blk_cx - cur_w / 2)
        sample_block.set_width(cur_w)
        face_x = blk_cx - cur_w / 2 if frame % 2 == 0 else blk_cx + cur_w / 2
        fib_beam_line.set_data((3.05, face_x), (4.95, 3.48 + 0.6 * (frame % 3 - 1)))
        fib_beam_line.set_alpha(0.95)
        fib_glow.center = (face_x, 3.48 + 0.6 * (frame % 3 - 1))
        fib_glow.set_alpha(0.85)
        ebeam_arrow.set_alpha(0.20)
        for arr in det_rays:
            arr.set_alpha(0.15)
        thick_nm = start_thick_nm - (start_thick_nm - lamella_nm) * frac
        mode_badge.set_text("STEP 1: Cryo-FIB thins the cell to a lamella")
        mode_badge.set_color("#b91c1c")
        status_banner.set_text(f"Sample thickness along beam: {thick_nm:,.0f} nm")
        proj_badge.set_text("Milling...")
        for im_s in vox_images:
            im_s.set_visible(False)
        vox_banner.set_text("Tilts back-projected: 0")
    else:
        t_idx = frame - n_mill
        theta = tilts[t_idx]
        sample_block.set_x(blk_cx - lam_w / 2)
        sample_block.set_width(lam_w)
        sample_block.set_angle(-theta)
        fib_beam_line.set_alpha(0.0)
        fib_glow.set_alpha(0.0)
        ebeam_arrow.set_alpha(0.95)
        for arr in det_rays:
            arr.set_alpha(0.85)
        mode_badge.set_text("STEP 2: TEM tilt series through the lamella")
        mode_badge.set_color("#0369a1")
        status_banner.set_text(f"Tilt {theta:+d}°   |   {t_idx + 1}/{len(tilts)} tilts (±60°, 3° steps)   |   ~{lamella_nm:.0f} nm lamella")
        proj_im.set_data(project(theta))
        proj_badge.set_text(f"Tilt {theta:+d}°")
        q = (t_idx + 1) / len(tilts)
        recon = vol_mean + q * (vol_3d - vol_mean) + (1.0 - q) * streaks
        for k, im_s in enumerate(vox_images):
            im_s.set_data(recon[k])
            im_s.set_visible(True)
        vox_banner.set_text(f"Tilts back-projected: {t_idx + 1}/{len(tilts)}")
    return [sample_block, fib_beam_line, fib_glow, ebeam_arrow, *det_rays, proj_im, proj_badge, mode_badge, vox_banner, status_banner, *vox_images]


ani = FuncAnimation(fig, update, frames=n_frames, interval=95, blit=True)

save(ani, fig, args, "cryo_fib_et_voxels")
