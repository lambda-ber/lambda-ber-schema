import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the nmx neutron crystallography animation.", fps=15)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10.5, 4.5), gridspec_kw={"width_ratios": (1.55, 1.05)}
)
plt.subplots_adjust(wspace=0.25)

# --- Left Panel: Neutron Macromolecular Crystallography (NMX) Setup ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Neutron Macromolecular Crystallography (NMX)", fontsize=10.5, fontweight="bold")

# Neutron guide & quasi-Laue band-pass beam from left
guide_top = patches.Rectangle((0.35, 3.30), 2.1, 0.14, facecolor="#7f8c8d", edgecolor="black", lw=0.8)
guide_bot = patches.Rectangle((0.35, 2.56), 2.1, 0.14, facecolor="#7f8c8d", edgecolor="black", lw=0.8)
ax_setup.add_patch(guide_top)
ax_setup.add_patch(guide_bot)

ax_setup.annotate(
    "", xy=(4.35, 3.0), xytext=(0.45, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#1f77b4")
)
ax_setup.text(2.15, 3.62, "Quasi-Laue Neutron Beam\n(λ ≈ 2.5 – 4.5 Å)", color="#155786", ha="center", fontsize=8.8, fontweight="bold")

# Goniometer base, pin, and quartz capillary (room-temp / cryo-free large crystal)
cx, cy = 5.0, 3.0
gonio_base = patches.Rectangle((3.75, 2.55), 0.45, 0.9, facecolor="#555555", edgecolor="black", lw=1.2, zorder=2)
gonio_pin = patches.Rectangle((4.20, 2.93), 0.40, 0.14, facecolor="#b0b0b0", edgecolor="#444444", lw=1.0, zorder=2)
capillary = patches.Rectangle((4.55, 2.74), 0.90, 0.52, facecolor="#e8f6f3", edgecolor="#16a085", lw=1.2, alpha=0.65, zorder=2)
ax_setup.add_patch(gonio_base)
ax_setup.add_patch(gonio_pin)
ax_setup.add_patch(capillary)
ax_setup.text(5.0, 4.25, "Large Perdeuterated\nProtein Crystal (~1 mm³)", ha="center", fontsize=9.0, fontweight="bold", color="#1b4f72")

# Step-wise spindle rotation arrow (coarse φ steps typical for Laue/quasi-Laue NMX)
rot_arc = patches.Arc(
    (4.42, 3.0), 0.42, 1.15, angle=0, theta1=60, theta2=300,
    color="#333333", lw=1.5
)
ax_setup.add_patch(rot_arc)
ax_setup.annotate(
    "", xy=(4.52, 2.48), xytext=(4.42, 2.44),
    arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333")
)
ax_setup.text(4.42, 2.02, r"$\Delta\phi$ step", ha="center", fontsize=8.8, color="#333333")

# 3D faceted large crystal vertices (scaled up compared to MX)
crystal_verts = np.vstack((
    ( 0.36,  0.00,  0.00),
    (-0.36,  0.00,  0.00),
    ( 0.00,  0.30,  0.00),
    ( 0.00, -0.30,  0.00),
    ( 0.00,  0.00,  0.30),
    ( 0.00,  0.00, -0.30),
))
faces = (
    (0, 2, 4), (0, 4, 3), (0, 3, 5), (0, 5, 2),
    (1, 2, 4), (1, 4, 3), (1, 3, 5), (1, 5, 2),
)
crystal_polys = [
    patches.Polygon(np.zeros((3, 2)), closed=True, edgecolor="#117864", lw=1.1, zorder=4)
    for _ in faces
]
for poly in crystal_polys:
    ax_setup.add_patch(poly)

# Wide-angle diffracted neutron rays toward curved / cylindrical neutron detector
for y_diff in (1.25, 1.85, 2.40, 3.60, 4.15, 4.75):
    ax_setup.annotate(
        "", xy=(8.05, y_diff), xytext=(5.30, 3.0),
        arrowprops=dict(arrowstyle="->", lw=1.25, ls="--", color="#1f77b4", alpha=0.75)
    )
ax_setup.plot((5.30, 7.90), (3.0, 3.0), color="#1f77b4", lw=1.6, alpha=0.6)
beamstop = patches.Rectangle((7.86, 2.86), 0.12, 0.28, facecolor="#111111", zorder=5)
ax_setup.add_patch(beamstop)

# Curved / Cylindrical Image-Plate or 3He Neutron Detector
det_arc = patches.Arc(
    (5.2, 3.0), 6.2, 5.2, angle=0, theta1=-42, theta2=42,
    color="#1f4e78", lw=7.0, zorder=4
)
ax_setup.add_patch(det_arc)
ax_setup.text(8.55, 5.10, "Cylindrical\nNeutron Detector", ha="center", fontsize=9.2, fontweight="bold")

status_banner = ax_setup.text(
    5.0, 0.65, "", ha="center", va="center", fontsize=8.8, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Right Panel: Live Quasi-Laue Neutron Diffraction Pattern ---
det_res = 160
grid_y, grid_x = np.mgrid[-1.0:1.0:complex(det_res), -1.0:1.0:complex(det_res)]
r_grid = np.sqrt(grid_x ** 2 + grid_y ** 2)

det_img = ax_det.imshow(
    np.zeros((det_res, det_res)), cmap="gray_r", vmin=0.0, vmax=1.0,
    extent=(-1.0, 1.0, -1.0, 1.0), origin="lower"
)

# Direct-beam hole & beamstop shadow
center_stop = patches.Circle((0, 0), 0.08, facecolor="#222222", edgecolor="black", lw=0.8, zorder=5)
ax_det.add_patch(center_stop)

# Resolution rings (typical NMX high-resolution shells)
# r × d = 2.0, so spots at the detector edge reach ~2.0 Å
for r_ring, label in ((0.57, "3.5 Å"), (0.80, "2.5 Å")):
    ring = patches.Circle((0, 0), r_ring, fill=False, edgecolor="#7f8c8d", ls=":", lw=0.9, zorder=4)
    ax_det.add_patch(ring)
    ax_det.text(0.03, r_ring + 0.02, label, color="#555555", fontsize=7.5)

ax_det.set_title("Quasi-Laue Diffraction Image", fontsize=10.5, fontweight="bold")
ax_det.set_xlabel("Detector X")
ax_det.set_ylabel("Detector Y")

# Generate 3D reciprocal lattice points (h, k, l)
hkl = np.mgrid[-7:8, -7:8, -7:8].reshape(3, -1).T
hkl = hkl[np.linalg.norm(hkl, axis=1) > 0.5]
q_vecs = hkl * np.array((0.125, 0.14, 0.155))
rng = np.random.default_rng(33)
coherent_b = rng.uniform(0.35, 1.0, size=len(q_vecs)) * np.exp(-0.75 * np.linalg.norm(q_vecs, axis=1) ** 2)

def make_rx(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.vstack(((1.0, 0.0, 0.0), (0.0, c, -s), (0.0, s, c)))

def make_rz(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.vstack(((c, -s, 0.0), (s, c, 0.0), (0.0, 0.0, 1.0)))

def render_laue_diffraction(phi):
    tilt = 0.24
    rx = make_rx(phi)
    rz = make_rz(tilt)
    q_rot = q_vecs @ (rz @ rx).T

    # Quasi-Laue polychromatic excitation band
    q_perp2 = q_rot[:, 0] ** 2 + q_rot[:, 1] ** 2
    ewald_min = 0.11 * q_perp2
    ewald_max = 0.30 * q_perp2
    in_band = (q_rot[:, 2] >= ewald_min - 0.015) & (q_rot[:, 2] <= ewald_max + 0.015)
    mask = in_band & (q_perp2 > 0.015) & (q_perp2 < 0.94)

    # Low incoherent hydrogen background (thanks to D2O/perdeuteration)
    bg = 0.04 + 0.03 * np.exp(-((r_grid - 0.35) / 0.22) ** 2)
    img = bg.copy()

    active_q = q_rot[mask]
    active_i = coherent_b[mask]
    sigma = 0.017
    for (qx, qy, _), inten in zip(active_q, active_i):
        img += 1.25 * inten * np.exp(-((grid_x - qx) ** 2 + (grid_y - qy) ** 2) / (2 * sigma ** 2))

    return np.clip(img, 0.0, 1.0)

n_frames = 60
n_steps = 10

def update(frame):
    step_idx = frame // (n_frames // n_steps)
    phi = np.pi * step_idx / n_steps

    rot_x = make_rx(phi)
    v_rot = crystal_verts @ rot_x.T

    # Depth-sort crystal faces
    face_depths = [np.mean(v_rot[list(f), 2]) for f in faces]
    sorted_faces = sorted(zip(face_depths, faces, crystal_polys), key=lambda item: item[0])

    for z_avg, f, poly in sorted_faces:
        pts = np.column_stack((cx + v_rot[list(f), 0], cy + v_rot[list(f), 1]))
        poly.set_xy(pts)
        shade = 0.55 + 0.35 * (z_avg / 0.30)
        poly.set_facecolor((0.22 * shade, 0.78 * shade, 0.65 * shade, 0.9))

    det_img.set_data(render_laue_diffraction(phi))
    status_banner.set_text(f"Orientation {step_idx + 1} / {n_steps}   |   φ = {np.degrees(phi):5.1f}° (Quasi-Laue)")

    return [*crystal_polys, det_img, status_banner]

ani = FuncAnimation(fig, update, frames=n_frames, interval=75, blit=True)

save(ani, fig, args, "nmx_neutron_crystallography")
