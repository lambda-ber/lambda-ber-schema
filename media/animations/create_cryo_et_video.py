import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the cryo et tomography animation.", fps=15, gif_dpi=120)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10.5, 4.6), gridspec_kw={"width_ratios": (1.48, 1.12)}
)
plt.subplots_adjust(wspace=0.28)

# --- Left Panel: Cryo-ET Tilting Stage & Electron Beam ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Cryo-Electron Tomography (Cryo-ET)", fontsize=11, fontweight="bold")

# Electron gun & collimated beam from left
gun_box = patches.Rectangle((0.35, 2.55), 0.75, 0.9, facecolor="#444444", edgecolor="black", lw=1.2, zorder=3)
ax_setup.add_patch(gun_box)
ax_setup.text(0.72, 3.70, "e- Gun\n(300 keV)", ha="center", fontsize=8, fontweight="bold", color="#222222")

ax_setup.annotate(
    "", xy=(4.45, 3.0), xytext=(1.15, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.6, color="#2b7bba")
)
ax_setup.text(2.55, 3.38, "Electron beam", color="#1f5a8a", ha="center", fontsize=9.2, fontweight="bold")

# Condenser aperture
ap_top = patches.Rectangle((3.20, 3.35), 0.12, 0.55, facecolor="#888888", edgecolor="black", lw=0.8)
ap_bot = patches.Rectangle((3.20, 2.10), 0.12, 0.55, facecolor="#888888", edgecolor="black", lw=0.8)
ax_setup.add_patch(ap_top)
ax_setup.add_patch(ap_bot)
ax_setup.text(3.26, 1.72, "Aperture", ha="center", fontsize=7.8, color="#444444")

# Tilting Specimen Stage & Vitrified Cell Lamella (pivoting around cx, cy)
cx, cy = 4.95, 3.0
lamella_len = 2.50
lamella_thick = 0.18
holder_pad = 0.24

ice_poly = patches.Polygon(np.zeros((4, 2)), closed=True, facecolor="#bce4fa", edgecolor="#2874a6", lw=1.3, alpha=0.85, zorder=4)
holder_top = patches.Polygon(np.zeros((4, 2)), closed=True, facecolor="#5d6d7e", edgecolor="black", lw=1.0, zorder=5)
holder_bot = patches.Polygon(np.zeros((4, 2)), closed=True, facecolor="#5d6d7e", edgecolor="black", lw=1.0, zorder=5)
ax_setup.add_patch(ice_poly)
ax_setup.add_patch(holder_top)
ax_setup.add_patch(holder_bot)

# Internal cellular ultrastructure (vesicles & filaments embedded inside lamella)
vesicle_offsets = ((-0.65, 0.01), (-0.15, -0.02), (0.35, 0.02), (0.78, -0.01))
vesicle_dots = []
for _ in vesicle_offsets:
    v_dot = patches.Circle((cx, cy), 0.075, facecolor="#e67e22", edgecolor="#6e2c00", lw=0.8, zorder=6)
    ax_setup.add_patch(v_dot)
    vesicle_dots.append(v_dot)

# Tilt arc guide around specimen stage
tilt_arc = patches.Arc((cx, cy), 3.35, 3.35, angle=0, theta1=-65, theta2=65, color="#888888", ls=":", lw=1.2, zorder=2)
ax_setup.add_patch(tilt_arc)
ax_setup.text(cx, 5.05, "Tilting Cryo-Lamella\n(-60° to +60°)", ha="center", fontsize=9, fontweight="bold", color="#1b4f72")

# Transmitted / scattered electrons toward Direct Electron Detector
for y_scat in (1.55, 2.25, 3.75, 4.45):
    ax_setup.annotate(
        "", xy=(8.15, y_scat), xytext=(cx + 0.15, cy),
        arrowprops=dict(arrowstyle="->", lw=1.2, ls="--", color="#2b7bba", alpha=0.75)
    )
ax_setup.plot((cx + 0.15, 8.15), (cy, cy), color="#2b7bba", lw=1.8, alpha=0.85)

det_rect = patches.Rectangle((8.20, 1.20), 0.38, 3.60, facecolor="#1f4e78", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(det_rect)
ax_setup.text(8.39, 5.05, "Direct e-\nDetector", ha="center", fontsize=9, fontweight="bold")

status_banner = ax_setup.text(
    5.0, 0.62, "", ha="center", va="center", fontsize=9, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Right Panel: Live Tilt-Series Projection & 3D Tomogram Slice ---
res = 128
yy, xx = np.mgrid[-1.0:1.0:complex(res), -1.0:1.0:complex(res)]
rng = np.random.default_rng(88)

# Define 3D organelle/vesicle coordinates (x, y, z) inside the cellular volume
organelles_3d = (
    (-0.42,  0.32,  0.18, 0.14),
    ( 0.28,  0.38, -0.22, 0.12),
    (-0.12, -0.18,  0.25, 0.16),
    ( 0.45, -0.32, -0.15, 0.13),
    (-0.48, -0.42, -0.28, 0.11),
)

def render_tilt_projection(tilt_rad):
    # Low-dose cryo-ET projection: features shift horizontally as x' = x*cos(theta) + z*sin(theta)
    # Effective ice path length increases as 1 / cos(theta) at high tilt angles
    cos_t = np.cos(tilt_rad)
    sin_t = np.sin(tilt_rad)
    thickness_factor = min(1.8, 1.0 / max(0.45, abs(cos_t)))

    bg_level = 0.54 - 0.08 * (thickness_factor - 1.0)
    noise_level = 0.065 * np.sqrt(thickness_factor)
    img = bg_level + noise_level * rng.standard_normal((res, res))

    # Membrane filament running through volume
    x_fil = -0.15 * cos_t + 0.12 * sin_t + 0.18 * np.sin(2.5 * yy)
    filament = 0.18 * np.exp(-((xx - x_fil) / 0.045) ** 2)
    img -= filament / thickness_factor

    # Project 3D vesicles onto 2D detector plane
    for ox, oy, oz, rad in organelles_3d:
        px = ox * cos_t + oz * sin_t
        r2 = (xx - px) ** 2 + (yy - oy) ** 2
        # Hollow vesicle shell contrast
        shell = 0.24 * np.exp(-((np.sqrt(r2) - rad) / 0.028) ** 2)
        core = 0.10 * np.exp(-r2 / (2 * (rad * 0.65) ** 2))
        img -= (shell + core) / thickness_factor

    return np.clip(img, 0.05, 0.95)

proj_im = ax_det.imshow(
    render_tilt_projection(np.radians(-60.0)), cmap="gray", vmin=0.0, vmax=1.0,
    extent=(-1.0, 1.0, -1.0, 1.0), origin="lower"
)
ax_det.set_title("Tilt-Series & Tomogram Slice", fontsize=10.5, fontweight="bold")
ax_det.set_xlabel("Detector X (Tilt Axis = Y)")
ax_det.set_ylabel("Detector Y")

# Inset showing progressive 3D Tomogram Z-slice reconstruction (missing wedge filling in)
ax_inset = ax_det.inset_axes((0.60, 0.60, 0.36, 0.36))
res_s = 64
yys, xxs = np.mgrid[-0.85:0.85:complex(res_s), -0.85:0.85:complex(res_s)]

# Clean target Z-slice (z = 0 plane) of the reconstructed tomogram
clean_slice = np.full((res_s, res_s), 0.56)
clean_slice -= 0.22 * np.exp(-((xxs - (-0.15 + 0.16 * np.sin(2.5 * yys))) / 0.05) ** 2)
for ox, oy, oz, rad in organelles_3d:
    if abs(oz) < 0.26:
        r2s = (xxs - ox) ** 2 + (yys - oy) ** 2
        clean_slice -= 0.28 * np.exp(-((np.sqrt(r2s) - rad) / 0.032) ** 2)

inset_im = ax_inset.imshow(clean_slice, cmap="gray", vmin=0.1, vmax=0.85, origin="lower")
ax_inset.set_xticks(())
ax_inset.set_yticks(())
ax_inset.set_title(
    "Tomogram Slice", fontsize=7.5, fontweight="bold", color="#ffffff", pad=2,
    bbox=dict(boxstyle="square,pad=0.15", facecolor="#1f4e78", edgecolor="none")
)

# Tilt angles from -60 deg to +60 deg
n_tilts = 61
tilt_angles_deg = np.linspace(-60.0, 60.0, n_tilts)

def rot_pts(local_pts, angle_rad):
    # Rotate local stage coordinates around (cx, cy)
    # At angle = 0, lamella is vertical (perpendicular to horizontal beam)
    c, s = np.cos(angle_rad), np.sin(angle_rad)
    out = np.zeros_like(local_pts)
    out[:, 0] = cx + local_pts[:, 0] * c - local_pts[:, 1] * s
    out[:, 1] = cy + local_pts[:, 0] * s + local_pts[:, 1] * c
    return out

# Local coordinates of lamella & grid holders (vertical at 0 deg)
half_l = lamella_len * 0.5
half_t = lamella_thick * 0.5
ice_local = np.vstack((
    (-half_t, -half_l),
    ( half_t, -half_l),
    ( half_t,  half_l),
    (-half_t,  half_l),
))
top_holder_local = np.vstack((
    (-half_t * 1.6,  half_l),
    ( half_t * 1.6,  half_l),
    ( half_t * 1.6,  half_l + holder_pad),
    (-half_t * 1.6,  half_l + holder_pad),
))
bot_holder_local = np.vstack((
    (-half_t * 1.6, -half_l - holder_pad),
    ( half_t * 1.6, -half_l - holder_pad),
    ( half_t * 1.6, -half_l),
    (-half_t * 1.6, -half_l),
))
ves_local = np.vstack(tuple((vy, vx) for vx, vy in vesicle_offsets))

def update(frame):
    deg = tilt_angles_deg[frame]
    rad = np.radians(deg)
    frac = (frame + 1) / n_tilts

    # Rotate stage & embedded vesicles
    ice_poly.set_xy(rot_pts(ice_local, rad))
    holder_top.set_xy(rot_pts(top_holder_local, rad))
    holder_bot.set_xy(rot_pts(bot_holder_local, rad))

    v_world = rot_pts(ves_local, rad)
    for idx_v, v_dot in enumerate(vesicle_dots):
        v_dot.center = (v_world[idx_v, 0], v_world[idx_v, 1])

    # Update live tilt-series projection
    proj_im.set_data(render_tilt_projection(rad))

    # Progressive back-projection sharpening in Tomogram Slice inset
    blur_streak = (1.0 - frac) * 0.25 * np.sin(14.0 * xxs)
    recon_now = np.clip(clean_slice + blur_streak + (1.0 - frac) * 0.08 * rng.standard_normal((res_s, res_s)), 0.1, 0.85)
    inset_im.set_data(recon_now)

    status_banner.set_text(f"Tilt Angle: {deg:+5.1f}°   |   Projection {frame + 1} / {n_tilts}")

    return [ice_poly, holder_top, holder_bot, proj_im, inset_im, status_banner, *vesicle_dots]

ani = FuncAnimation(fig, update, frames=n_tilts, interval=65, blit=True)

save(ani, fig, args, "cryo_et_tomography")
