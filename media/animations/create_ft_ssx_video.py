import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the fixed target serial crystallography animation.", fps=15)

fig, (ax_setup, ax_diff, ax_map) = plt.subplots(
    1, 3, figsize=(12.2, 4.6), gridspec_kw={"width_ratios": (1.35, 1.0, 1.15)}
)
plt.subplots_adjust(wspace=0.28)

# --- Left Panel: Fixed-Target Serial Crystallography Setup ---
ax_setup.set_xlim(0, 10)
ax_setup.set_ylim(0, 6.5)
ax_setup.set_aspect("equal")
ax_setup.axis("off")
ax_setup.set_title("Fixed-Target Serial Crystallography", fontsize=10.5, fontweight="bold")

# Collimated X-ray microbeam from left
focal_x, focal_y = 4.6, 3.35
ax_setup.annotate(
    "", xy=(focal_x - 0.12, focal_y), xytext=(0.4, focal_y),
    arrowprops=dict(arrowstyle="->", lw=2.8, color="#d95f02")
)
ax_setup.text(2.2, focal_y + 0.35, "Micro-focused\nX-ray Beam", color="#d95f02", ha="center", fontsize=8.8, fontweight="bold")

# Fixed-target chip / sample holder (moves with XY fly-scan stage)
N = 10
chip_w, chip_h = 2.3, 2.3
chip_frame = patches.Rectangle((0, 0), chip_w, chip_h, facecolor="#e8f1f5", edgecolor="#2b5c8f", lw=2.0, zorder=3)
ax_setup.add_patch(chip_frame)

def make_grid_line():
    (line,) = ax_setup.plot((), (), color="#b8cde0", lw=0.55, zorder=4)
    return line

grid_h = [make_grid_line() for _ in range(N + 1)]
grid_v = [make_grid_line() for _ in range(N + 1)]

# Generate random microcrystal positions inside normalized chip coordinates
rng = np.random.default_rng(55)
n_crystals = 145
cryst_u = rng.uniform(0.03, 0.97, n_crystals)
cryst_v = rng.uniform(0.03, 0.97, n_crystals)

# Bin crystals into the NxN raster grid to determine hit multiplicity (0 to 5 crystals/spot)
col_bins = np.clip((cryst_u * N).astype(int), 0, N - 1)
row_bins = np.clip((cryst_v * N).astype(int), 0, N - 1)
hit_counts_grid = np.zeros((N, N), dtype=int)
np.add.at(hit_counts_grid, (row_bins, col_bins), 1)
hit_counts_grid = np.clip(hit_counts_grid, 0, 5)

# Scatter plot for microcrystals mounted on the moving chip
cryst_scatter = ax_setup.scatter((), (), s=18, marker="D", facecolor="#1b9e77", edgecolor="#00441b", lw=0.4, zorder=5)

# Fixed beam focal spot indicator
beam_spot = ax_setup.plot((focal_x,), (focal_y,), marker="o", markersize=6.5, color="#ff2a00", zorder=7)
chip_label = ax_setup.text(4.6, 1.3, "Fixed-Target Holder (Slurry)", ha="center", fontsize=8.3, fontweight="bold", color="#1b3b5c")

# Diffracted rays to high-frame-rate detector on right
diff_rays = []
for y_d in (1.75, 2.45, 4.25, 4.95):
    arr = ax_setup.annotate(
        "", xy=(8.15, y_d), xytext=(focal_x + 0.1, focal_y),
        arrowprops=dict(arrowstyle="->", lw=1.3, ls="--", color="#2b5c8f", alpha=0.2)
    )
    diff_rays.append(arr)

ax_setup.plot((focal_x + 0.1, 7.98), (focal_y, focal_y), color="#d95f02", lw=1.5, alpha=0.55)
beamstop = patches.Rectangle((7.95, focal_y - 0.14), 0.12, 0.28, facecolor="#111111", zorder=6)
ax_setup.add_patch(beamstop)

det_rect = patches.Rectangle((8.25, 1.55), 0.36, 3.6, facecolor="#1f4e78", edgecolor="black", lw=1.2, zorder=4)
ax_setup.add_patch(det_rect)
ax_setup.text(8.43, 5.4, "Fast Pixel\nDetector", ha="center", fontsize=8.8, fontweight="bold")

status_banner = ax_setup.text(
    5.0, 0.22, "", ha="center", va="center", fontsize=8.8, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#cccccc")
)

# --- Center Panel: Individual Still Diffraction Snapshot ---
det_res = 128
gy, gx = np.mgrid[-1.0:1.0:complex(det_res), -1.0:1.0:complex(det_res)]
r_det = np.sqrt(gx ** 2 + gy ** 2)

diff_im = ax_diff.imshow(
    np.zeros((det_res, det_res)), cmap="gray_r", vmin=0.0, vmax=1.0,
    extent=(-1.0, 1.0, -1.0, 1.0), origin="lower"
)
ax_diff.add_patch(patches.Circle((0, 0), 0.08, facecolor="#222222", edgecolor="black", lw=0.8, zorder=5))
for r_ring, lbl in ((0.45, "2.8 Å"), (0.82, "1.6 Å")):
    ax_diff.add_patch(patches.Circle((0, 0), r_ring, fill=False, edgecolor="#888888", ls=":", lw=0.8, zorder=4))
    ax_diff.text(0.03, r_ring + 0.02, lbl, color="#555555", fontsize=7)

ax_diff.set_title("Still Diffraction Frame", fontsize=10.5, fontweight="bold")
ax_diff.set_xlabel("Detector X", fontsize=8.5)
ax_diff.set_ylabel("Detector Y", fontsize=8.5)
ax_diff.tick_params(labelsize=7.5)

hit_badge = ax_diff.text(
    0.5, 0.92, "", transform=ax_diff.transAxes, ha="center", va="center", fontsize=8.5, fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.22", facecolor="#ffffff", edgecolor="#cccccc")
)

# Precompute reciprocal lattice for still crystal snapshots
hkl = np.mgrid[-6:7, -6:7, -6:7].reshape(3, -1).T
hkl = hkl[np.linalg.norm(hkl, axis=1) > 0.5]
q_base = hkl * np.array((0.14, 0.155, 0.17))
f_base = rng.uniform(0.4, 1.0, size=len(q_base)) * np.exp(-0.85 * np.linalg.norm(q_base, axis=1) ** 2)

def random_rot_matrix(seed_val):
    local_rng = np.random.default_rng(seed_val)
    a, b, g = local_rng.uniform(0, 2 * np.pi, 3)
    ca, sa = np.cos(a), np.sin(a)
    cb, sb = np.cos(b), np.sin(b)
    cg, sg = np.cos(g), np.sin(g)
    rx = np.vstack(((1.0, 0.0, 0.0), (0.0, ca, -sa), (0.0, sa, ca)))
    ry = np.vstack(((cb, 0.0, sb), (0.0, 1.0, 0.0), (-sb, 0.0, cb)))
    rz = np.vstack(((cg, -sg, 0.0), (sg, cg, 0.0), (0.0, 0.0, 1.0)))
    return rz @ ry @ rx

def render_still_frame(n_hits, frame_seed):
    # Faint background scatter from Mylar/silicon nitride window + mother liquor
    bg = 0.05 + 0.06 * np.exp(-((r_det - 0.36) / 0.16) ** 2)
    img = bg.copy()

    # Superimpose Bragg patterns for each crystal hit inside the beam footprint (0 to 5 lattices)
    for k in range(n_hits):
        rmat = random_rot_matrix(frame_seed * 17 + k)
        q_rot = q_base @ rmat.T
        q_perp2 = q_rot[:, 0] ** 2 + q_rot[:, 1] ** 2
        ewald_dist = np.abs(q_rot[:, 2] - 0.18 * q_perp2)
        mask = (ewald_dist < 0.026) & (q_perp2 > 0.015) & (q_perp2 < 0.94)

        active_q = q_rot[mask]
        active_i = f_base[mask] * np.exp(-(ewald_dist[mask] / 0.014) ** 2)
        sigma = 0.018
        for (qx, qy, _), inten in zip(active_q, active_i):
            img += 1.25 * inten * np.exp(-((gx - qx) ** 2 + (gy - qy) ** 2) / (2 * sigma ** 2))

    return np.clip(img, 0.0, 1.0)

# --- Right Panel: Hit-Finding & Reconstruction Multiplicity Map (Magma) ---
recon_buf = np.full((N, N), np.nan)
magma_cmap = plt.get_cmap("magma").copy()
magma_cmap.set_bad(color="#d9d9d9")

recon_im = ax_map.imshow(
    recon_buf, cmap=magma_cmap, vmin=0, vmax=5, origin="lower", extent=(0, N, 0, N)
)
cbar = fig.colorbar(recon_im, ax=ax_map, fraction=0.046, pad=0.04, ticks=(0, 1, 2, 3, 4, 5))
cbar.set_label("Indexed Lattices / Spot", fontsize=8)
cbar.ax.tick_params(labelsize=7.5)

ax_map.set_title("Serial Hit & Lattice Map", fontsize=10.5, fontweight="bold")
ax_map.set_xlabel("Raster X", fontsize=8.5)
ax_map.set_ylabel("Raster Y", fontsize=8.5)
ax_map.set_xticks(range(0, N + 1, 2))
ax_map.set_yticks(range(0, N + 1, 2))
ax_map.tick_params(labelsize=7.5)
ax_map.grid(True, which="both", color="#ffffff", lw=0.5, alpha=0.35)

# Serpentine fly-scan trajectory from top row to bottom row
scan_order = []
for r_idx in range(N - 1, -1, -1):
    cols = range(N) if (N - 1 - r_idx) % 2 == 0 else range(N - 1, -1, -1)
    for c_idx in cols:
        scan_order.append((r_idx, c_idx))

def update(frame):
    if frame == 0:
        recon_buf[:, :] = np.nan

    row_i, col_i = scan_order[frame]
    n_hits = int(hit_counts_grid[row_i, col_i])

    # Reveal tile on reconstruction multiplicity map
    recon_buf[row_i, col_i] = n_hits
    recon_im.set_data(recon_buf)

    # Move fixed-target chip so tile (col_i, row_i) aligns with focal_x, focal_y
    u_curr = (col_i + 0.5) / N
    v_curr = (row_i + 0.5) / N
    x0 = focal_x - u_curr * chip_w
    y0 = focal_y - v_curr * chip_h

    chip_frame.set_xy((x0, y0))
    chip_label.set_position((x0 + chip_w * 0.5, y0 - 0.35))

    for i in range(N + 1):
        frac = i / N
        grid_h[i].set_data((x0, x0 + chip_w), (y0 + frac * chip_h, y0 + frac * chip_h))
        grid_v[i].set_data((x0 + frac * chip_w, x0 + frac * chip_w), (y0, y0 + chip_h))

    cryst_scatter.set_offsets(np.column_stack((x0 + cryst_u * chip_w, y0 + cryst_v * chip_h)))

    # Update still diffraction snapshot & diffracted ray visibility
    diff_im.set_data(render_still_frame(n_hits, frame + 1))

    for arr in diff_rays:
        arr.set_alpha(0.15 if n_hits == 0 else min(0.95, 0.35 + 0.15 * n_hits))

    if n_hits == 0:
        hit_badge.set_text("MISS (0 crystals)")
        hit_badge.set_color("#666666")
    elif n_hits == 1:
        hit_badge.set_text("SINGLE HIT (1 lattice)")
        hit_badge.set_color("#b5367a")
    else:
        hit_badge.set_text(f"MULTI-HIT ({n_hits} lattices)")
        hit_badge.set_color("#d95f02")

    total_indexed = int(np.nansum(recon_buf))
    status_banner.set_text(f"Shot {frame + 1}/{N * N}   |   Total Indexed Lattices: {total_indexed}")

    return [
        chip_frame, chip_label, cryst_scatter, diff_im, recon_im, hit_badge, status_banner,
        *grid_h, *grid_v, *diff_rays
    ]

ani = FuncAnimation(fig, update, frames=len(scan_order), interval=85, blit=True)

save(ani, fig, args, "fixed_target_serial_crystallography")
