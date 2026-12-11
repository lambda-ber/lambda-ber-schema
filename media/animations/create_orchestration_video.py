import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
import numpy as np

from anim_cli import parse_args, save

args = parse_args("Render the federated bridge architecture animation.", fps=20)

fig, ax = plt.subplots(figsize=(13.5, 7.2))
ax.set_xlim(0, 14)
ax.set_ylim(0, 8.2)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title(
    "Federated Scientific Data Architecture: Labs → LAMBDA → BRIDGE → Apps & HPC",
    fontsize=12.5, fontweight="bold", pad=10
)

def draw_node(x, y, w, h, title, subtitle="", facecolor="#f8f9fa", edgecolor="#2b5c8f", lw=1.8, title_fs=9.5, sub_fs=7.5, zorder=4):
    box = patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor=facecolor, edgecolor=edgecolor, lw=lw, zorder=zorder
    )
    ax.add_patch(box)
    if subtitle:
        ax.text(x + w * 0.5, y + h * 0.64, title, ha="center", va="center", fontsize=title_fs, fontweight="bold", color="#1a1a1a", zorder=zorder + 1)
        ax.text(x + w * 0.5, y + h * 0.30, subtitle, ha="center", va="center", fontsize=sub_fs, color="#333333", zorder=zorder + 1)
    else:
        ax.text(x + w * 0.5, y + h * 0.5, title, ha="center", va="center", fontsize=title_fs, fontweight="bold", color="#1a1a1a", zorder=zorder + 1)
    return box

# 1. Left Column: 6 Data Generators
labs = ("ANL", "BNL", "LBNL", "ORNL", "PNNL", "SLAC")
lab_y_positions = (6.85, 5.75, 4.65, 3.55, 2.45, 1.35)
lab_x, lab_w, lab_h = 0.45, 1.75, 0.78

ax.text(lab_x + lab_w * 0.5, 7.91, "Data Generators", ha="center", fontsize=10, fontweight="bold", color="#1b3b5c")

for name, ly in zip(labs, lab_y_positions):
    if name == "ANL":
        draw_node(
            lab_x, ly, lab_w, lab_h, "ANL", "REST API + MCP",
            facecolor="#e3f2fd", edgecolor="#0d47a1", lw=2.0
        )
        mcp_tag = patches.FancyBboxPatch(
            (lab_x + 0.32, ly + lab_h - 0.04), 1.10, 0.24,
            boxstyle="round,pad=0.02,rounding_size=0.06",
            facecolor="#0d47a1", edgecolor="none", zorder=6
        )
        ax.add_patch(mcp_tag)
        ax.text(lab_x + 0.87, ly + lab_h + 0.08, "MCP Layer", ha="center", va="center", fontsize=6.8, fontweight="bold", color="#ffffff", zorder=7)
    else:
        draw_node(
            lab_x, ly, lab_w, lab_h, name, "Secure REST API",
            facecolor="#f1f5f9", edgecolor="#475569", lw=1.5
        )

# 2. Dual-Pipe Routing Bus (Metadata vs. Large Datasets)
meta_bus_x = 3.35
ax.plot((meta_bus_x, meta_bus_x), (1.74, 7.24), color="#90caf9", lw=4.0, solid_capstyle="round", zorder=1)
for name, ly in zip(labs, lab_y_positions):
    cy = ly + lab_h * 0.5
    col = "#0d47a1" if name == "ANL" else "#4a90d9"
    ax.plot((lab_x + lab_w, meta_bus_x), (cy, cy), color=col, lw=2.2, zorder=2)

ax.annotate(
    "", xy=(4.55, 5.65), xytext=(meta_bus_x, 5.65),
    arrowprops=dict(arrowstyle="->", lw=3.2, color="#1565c0"), zorder=3
)
ax.text(
    3.55, 6.27, "Pipe A: Metadata\n(REST / MCP)", ha="center", fontsize=8.0, fontweight="bold", color="#0d47a1",
    bbox=dict(boxstyle="round,pad=0.2", facecolor="#e3f2fd", edgecolor="#90caf9")
)

bulk_bus_x = 3.85
ax.plot((bulk_bus_x, bulk_bus_x), (1.55, 7.05), color="#ffcc80", lw=10.0, alpha=0.65, solid_capstyle="round", zorder=1)
for ly in lab_y_positions:
    cy = ly + lab_h * 0.30
    ax.plot((lab_x + lab_w, bulk_bus_x), (cy, cy), color="#fb8c00", lw=4.5, alpha=0.55, zorder=1)

draw_node(
    4.55, 2.05, 2.25, 1.35, "Bulk Data Transfer", "Globus  |  Tiled Server",
    facecolor="#fff3e0", edgecolor="#e65100", lw=2.0, title_fs=9.5, sub_fs=8.0
)

ax.annotate(
    "", xy=(4.50, 2.72), xytext=(bulk_bus_x, 2.72),
    arrowprops=dict(arrowstyle="->", lw=6.5, color="#ef6c00", alpha=0.75), zorder=2
)
ax.text(
    3.75, 1.02, "Pipe B: Large Datasets\n(High-Throughput Bulk)", ha="center", fontsize=8.0, fontweight="bold", color="#bf360c",
    bbox=dict(boxstyle="round,pad=0.2", facecolor="#fff3e0", edgecolor="#ffcc80")
)

# 3. Standardization Layer: LAMBDA
draw_node(
    4.55, 4.95, 2.25, 1.45, "LAMBDA", "Central Standardization\n& Metadata Harmonization",
    facecolor="#e8f5e9", edgecolor="#2e7d32", lw=2.2, title_fs=11.0, sub_fs=7.6
)

ax.annotate(
    "", xy=(8.10, 4.85), xytext=(6.85, 5.55),
    arrowprops=dict(arrowstyle="->", lw=3.2, color="#2e7d32"), zorder=3
)
ax.text(7.55, 5.55, "Standardized\nSchemas", ha="center", fontsize=7.8, fontweight="bold", color="#1b5e20")

ax.annotate(
    "", xy=(8.10, 3.85), xytext=(6.85, 2.85),
    arrowprops=dict(arrowstyle="->", lw=7.0, color="#ef6c00", alpha=0.75), zorder=2
)
ax.text(7.40, 2.35, "Bulk Data\nStreams", ha="center", fontsize=7.8, fontweight="bold", color="#bf360c")

# 4. Data Sharing Hub: BRIDGE
draw_node(
    8.15, 3.45, 2.35, 1.95, "BRIDGE", "Federated Data\nSharing Hub",
    facecolor="#ede7f6", edgecolor="#4527a0", lw=2.4, title_fs=11.5, sub_fs=8.2
)

# 5. HPC Compute Tier
draw_node(
    8.15, 0.95, 2.35, 1.35, "HPC Compute", "AI/ML, Reconstruction,\n& Simulation Workflows",
    facecolor="#fce4ec", edgecolor="#ad1457", lw=2.0, title_fs=10.0, sub_fs=7.5
)

ax.annotate(
    "", xy=(9.05, 2.35), xytext=(9.05, 3.40),
    arrowprops=dict(arrowstyle="->", lw=4.5, color="#ad1457", alpha=0.8), zorder=3
)
ax.annotate(
    "", xy=(9.60, 3.40), xytext=(9.60, 2.35),
    arrowprops=dict(arrowstyle="->", lw=3.5, color="#6a1b9a", alpha=0.8), zorder=3
)
ax.text(8.50, 2.88, "Compute\nJobs", ha="center", fontsize=7.5, fontweight="bold", color="#880e4f")
ax.text(10.25, 2.88, "Derived\nResults", ha="center", fontsize=7.5, fontweight="bold", color="#4a148c")

# 6. Right Column: Applications (Wide Pull vs. Narrow Push)
app_names = ("Beamline UIs", "AI Agents", "Analytics Portals")
app_ys = (5.85, 4.15, 2.45)
app_x, app_w, app_h = 11.75, 1.85, 1.05

ax.text(app_x + app_w * 0.5, 7.25, "Applications", ha="center", fontsize=10, fontweight="bold", color="#1b3b5c")

for a_name, ay in zip(app_names, app_ys):
    draw_node(
        app_x, ay, app_w, app_h, a_name, "Pull / Push Client",
        facecolor="#e0f7fa", edgecolor="#006064", lw=1.7, title_fs=9.0, sub_fs=7.2
    )
    cy = ay + app_h * 0.5
    ax.annotate(
        "", xy=(app_x - 0.05, cy + 0.14), xytext=(10.55, 4.55),
        arrowprops=dict(arrowstyle="->", lw=4.5, color="#00838f", alpha=0.8), zorder=3
    )
    ax.annotate(
        "", xy=(10.55, 4.25), xytext=(app_x - 0.05, cy - 0.14),
        arrowprops=dict(arrowstyle="->", lw=1.6, ls="--", color="#5e35b1", alpha=0.85), zorder=3
    )

ax.text(10.60, 6.25, "Wide Pull\n(Queries & Data)", ha="center", fontsize=7.6, fontweight="bold", color="#006064")
ax.text(12.40, 1.95, "Narrow Push\n(Annotations / New Data)", ha="center", fontsize=7.4, fontweight="bold", color="#4527a0")

# 7. Animated Data Packets
meta_dots = ax.scatter((), (), s=38, facecolor="#1565c0", edgecolor="white", lw=0.7, zorder=8, label="Metadata Packet (REST/MCP)")
bulk_dots = ax.scatter((), (), s=110, marker="s", facecolor="#ef6c00", edgecolor="white", lw=0.9, zorder=8, label="Large Dataset Chunk (Globus/Tiled)")
pull_dots = ax.scatter((), (), s=65, facecolor="#00acc1", edgecolor="white", lw=0.7, zorder=8, label="App Pull Stream")
push_dots = ax.scatter((), (), s=36, marker="^", facecolor="#5e35b1", edgecolor="white", lw=0.6, zorder=8, label="App Push Update")
hpc_dots  = ax.scatter((), (), s=70, marker="D", facecolor="#d81b60", edgecolor="white", lw=0.7, zorder=8, label="HPC Compute / Results")

ax.legend(loc="lower left", bbox_to_anchor=(0.02, 0.01), ncol=3, fontsize=7.8, frameon=True, facecolor="#ffffff", edgecolor="#cccccc")

n_frames = 90

def interp_path(pts, t):
    n_seg = len(pts) - 1
    scaled = (t % 1.0) * n_seg
    idx = int(scaled)
    frac = scaled - idx
    x0, y0 = pts[idx]
    x1, y1 = pts[idx + 1]
    return x0 + frac * (x1 - x0), y0 + frac * (y1 - y0)

meta_paths = []
bulk_paths = []
for ly in lab_y_positions:
    cy_m = ly + lab_h * 0.5
    cy_b = ly + lab_h * 0.30
    meta_paths.append(((lab_x + lab_w, cy_m), (meta_bus_x, cy_m), (meta_bus_x, 5.65), (4.55, 5.65), (6.80, 5.55), (8.15, 4.85)))
    bulk_paths.append(((lab_x + lab_w, cy_b), (bulk_bus_x, cy_b), (bulk_bus_x, 2.72), (6.80, 2.72), (8.15, 3.85)))

pull_paths = [((10.50, 4.55), (app_x, ay + app_h * 0.5 + 0.14)) for ay in app_ys]
push_paths = [((app_x, ay + app_h * 0.5 - 0.14), (10.50, 4.25)) for ay in app_ys]
hpc_down = ((9.05, 3.45), (9.05, 2.30))
hpc_up   = ((9.60, 2.30), (9.60, 3.45))

def update(frame):
    t_base = frame / n_frames

    mx, my = [], []
    for idx_l, path in enumerate(meta_paths):
        for offset in (0.0, 0.5):
            px, py = interp_path(path, t_base * 1.5 + idx_l * 0.11 + offset)
            mx.append(px)
            my.append(py)
    meta_dots.set_offsets(np.column_stack((mx, my)))

    bx, by = [], []
    for idx_l, path in enumerate(bulk_paths):
        px, py = interp_path(path, t_base * 1.0 + idx_l * 0.16)
        bx.append(px)
        by.append(py)
    bulk_dots.set_offsets(np.column_stack((bx, by)))

    plx, ply = [], []
    for idx_a, path in enumerate(pull_paths):
        for offset in (0.0, 0.5):
            px, py = interp_path(path, t_base * 2.0 + idx_a * 0.22 + offset)
            plx.append(px)
            ply.append(py)
    pull_dots.set_offsets(np.column_stack((plx, ply)))

    psx, psy = [], []
    for idx_a, path in enumerate(push_paths):
        px, py = interp_path(path, t_base * 1.0 + idx_a * 0.33)
        psx.append(px)
        psy.append(py)
    push_dots.set_offsets(np.column_stack((psx, psy)))

    hx, hy = [], []
    for offset in (0.0, 0.5):
        px1, py1 = interp_path(hpc_down, t_base * 2.0 + offset)
        px2, py2 = interp_path(hpc_up, t_base * 2.0 + offset + 0.25)
        hx.extend((px1, px2))
        hy.extend((py1, py2))
    hpc_dots.set_offsets(np.column_stack((hx, hy)))

    return [meta_dots, bulk_dots, pull_dots, push_dots, hpc_dots]

ani = FuncAnimation(fig, update, frames=n_frames, interval=50, blit=True)

save(ani, fig, args, "federated_bridge_architecture")
