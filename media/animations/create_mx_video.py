import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the macromolecular crystallography animation.", fps=20)

fig, (ax_setup, ax_det) = plt.subplots(
    1, 2, figsize=(10, 4.5), gridspec_kw={"width_ratios": (1.55, 1.05)}
)
plt.subplots_adjust(wspace=0.25)

# --- Left Panel: Macromolecular Crystallography Setup ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Macromolecular Crystallography (MX)", fontsize=11, fontweight="bold")

# Collimated X-ray beam from left
ax_setup.annotate(
    "", xy=(4.45, 3.0), xytext=(0.5, 3.0),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#d95f02")
)
ax_setup.text(2.3, 3.72, "Collimated X-ray beam", color="#d95f02", ha="center", fontsize=9.5, fontweight="bold")

# Goniometer base, pin, and cryo-loop (horizontal spindle axis)
cx, cy = 5.0, 3.0
gonio_base = patches.Rectangle((3.9, 2.55), 0.45, 0.9, facecolor="#666666", edgecolor="black", lw=1.2, zorder=2)
gonio_pin = patches.Rectangle((4.35, 2.93), 0.45, 0.14, facecolor="#b0b0b0", edgecolor="#444444", lw=1.0, zorder=2)
cryo_loop = patches.Ellipse((4.95, 3.0), 0.42, 0.24, fill=False, edgecolor="#2b5c8f", lw=1.5, zorder=3)
ax_setup.add_patch(gonio_base)
ax_setup.add_patch(gonio_pin)
ax_setup.add_patch(cryo_loop)
ax_setup.text(4.8, 4.15, "Rotating crystal\n(in cryo-loop)", ha="center", fontsize=9.5, fontweight="bold")

# Spindle rotation arrow around goniometer pin
rot_arc = patches.Arc(
    (4.55, 3.0), 0.45, 1.15, angle=0, theta1=60, theta2=300,
    color="#333333", lw=1.5
)
ax_setup.add_patch(rot_arc)
ax_setup.annotate(
    "", xy=(4.66, 2.48), xytext=(4.56, 2.44),
    arrowprops=dict(arrowstyle="->", lw=1.5, color="#333333")
)
ax_setup.text(4.55, 2.05, r"$\phi$ / $\omega$", ha="center", fontsize=9, color="#333333")

# 3D faceted crystal vertices (octahedral/tetragonal prism)
crystal_verts = np.array((
    ( 0.28,  0.00,  0.00),
    (-0.28,  0.00,  0.00),
    ( 0.00,  0.24,  0.00),
    ( 0.00, -0.24,  0.00),
    ( 0.00,  0.00,  0.24),
    ( 0.00,  0.00, -0.24),
))
faces = (
    (0, 2, 4), (0, 4, 3), (0, 3, 5), (0, 5, 2),
    (1, 2, 4), (1, 4, 3), (1, 3, 5), (1, 5, 2),
)
crystal_polys = [
    patches.Polygon(np.zeros((3, 2)), closed=True, edgecolor="#1b6ca8", lw=1.0, zorder=4)
    for _ in faces
]
for poly in crystal_polys:
    ax_setup.add_patch(poly)

# Diffracted X-ray cone lines toward detector + direct beam to beamstop
for y_diff in (1.45, 2.15, 3.85, 4.55):
    ax_setup.annotate(
        "", xy=(8.1, y_diff), xytext=(5.15, 3.0),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls="--", color="#2b5c8f", alpha=0.75)
    )
ax_setup.plot((5.15, 7.95), (3.0, 3.0), color="#d95f02", lw=1.5, alpha=0.6)
beamstop = patches.Rectangle((7.92, 2.86), 0.12, 0.28, facecolor="#111111", zorder=5)
ax_setup.add_patch(beamstop)

# Area detector panel on right
det_rect = patches.Rectangle((8.2, 1.15), 0.35, 3.7, facecolor="#2b5c8f", edgecolor="black")
ax_setup.add_patch(det_rect)
ax_setup.text(8.38, 5.15, "Area Detector", ha="center", fontsize=10, fontweight="bold")

# --- Right Panel: Live 2D Bragg Diffraction Image ---
det_res = 160
grid_y, grid_x = np.mgrid[-1.0:1.0:complex(det_res), -1.0:1.0:complex(det_res)]
r_grid = np.sqrt(grid_x**2 + grid_y**2)

det_img = ax_det.imshow(
    np.zeros((det_res, det_res)), cmap="gray_r", vmin=0.0, vmax=1.0,
    extent=(-1.0, 1.0, -1.0, 1.0), origin="lower"
)
# Beamstop shadow and stem in center of detector
center_stop = patches.Circle((0, 0), 0.08, facecolor="#333333", edgecolor="black", lw=0.8, zorder=5)
ax_det.add_patch(center_stop)
ax_det.plot((0.0, 0.0), (-1.0, -0.08), color="#333333", lw=2.0, zorder=4)

# Resolution rings (dashed guides)
for r_ring, label in ((0.42, "3.0 Å"), (0.78, "1.8 Å")):
    ring = patches.Circle((0, 0), r_ring, fill=False, edgecolor="#888888", ls=":", lw=0.9, zorder=4)
    ax_det.add_patch(ring)
    ax_det.text(0.03, r_ring + 0.02, label, color="#555555", fontsize=7.5)

ax_det.set_title("Diffraction Image", fontsize=11, fontweight="bold")
ax_det.set_xlabel("Detector X")
ax_det.set_ylabel("Detector Y")

# Generate 3D reciprocal lattice points (h, k, l)
hkl = np.mgrid[-7:8, -7:8, -7:8].reshape(3, -1).T
hkl = hkl[np.linalg.norm(hkl, axis=1) > 0.5]
q_vecs = hkl * np.array((0.13, 0.145, 0.16))
rng = np.random.default_rng(12)
structure_factors = rng.uniform(0.35, 1.0, size=len(q_vecs)) * np.exp(-0.9 * np.linalg.norm(q_vecs, axis=1)**2)

def make_rx(angle):
    mat = np.zeros((3, 3))
    mat[0, 0] = 1.0
    mat[1, 1] = np.cos(angle)
    mat[1, 2] = -np.sin(angle)
    mat[2, 1] = np.sin(angle)
    mat[2, 2] = np.cos(angle)
    return mat

def make_rz(angle):
    mat = np.zeros((3, 3))
    mat[0, 0] = np.cos(angle)
    mat[0, 1] = -np.sin(angle)
    mat[1, 0] = np.sin(angle)
    mat[1, 1] = np.cos(angle)
    mat[2, 2] = 1.0
    return mat

def render_diffraction(phi):
    tilt = 0.28
    rx = make_rx(phi)
    rz = make_rz(tilt)
    q_rot = q_vecs @ (rz @ rx).T

    # Ewald sphere excitation condition
    q_perp2 = q_rot[:, 0]**2 + q_rot[:, 1]**2
    ewald_dist = np.abs(q_rot[:, 2] - 0.18 * q_perp2)
    mask = (ewald_dist < 0.028) & (q_perp2 > 0.015) & (q_perp2 < 0.95)

    # Background diffuse solvent scattering ring around ~3.5 Å
    bg = 0.05 + 0.09 * np.exp(-((r_grid - 0.36) / 0.14)**2)
    img = bg.copy()

    # Add Bragg reflections
    active_q = q_rot[mask]
    active_i = structure_factors[mask] * np.exp(-(ewald_dist[mask] / 0.014)**2)
    sigma = 0.018
    for (qx, qy, _), inten in zip(active_q, active_i):
        img += 1.35 * inten * np.exp(-((grid_x - qx)**2 + (grid_y - qy)**2) / (2 * sigma**2))

    return np.clip(img, 0.0, 1.0)

def update(frame):
    phi = 2 * np.pi * frame / 72

    # Rotate 3D crystal around horizontal X-axis
    rot_x = make_rx(phi)
    v_rot = crystal_verts @ rot_x.T

    # Depth-sort crystal faces
    face_depths = [np.mean(v_rot[list(f), 2]) for f in faces]
    sorted_faces = sorted(zip(face_depths, faces, crystal_polys), key=lambda item: item[0])

    for z_avg, f, poly in sorted_faces:
        pts = np.column_stack((cx + v_rot[list(f), 0], cy + v_rot[list(f), 1]))
        poly.set_xy(pts)
        shade = 0.55 + 0.35 * (z_avg / 0.25)
        poly.set_facecolor((0.35 * shade, 0.72 * shade, 0.95 * shade, 0.9))

    # Update diffraction image
    det_img.set_data(render_diffraction(phi))

    return [*crystal_polys, det_img]

ani = FuncAnimation(fig, update, frames=72, interval=50, blit=True)

save(ani, fig, args, "macromolecular_crystallography")
