import matplotlib.pyplot as plt
import numpy as np

DATA = [
    ("Killeroos",   1,   66533, 21.148, 5, 337,  1.812, 0,  62, 0.3),
    ("Killeroos",   2,   66533, 14.069, 5, 381,  1.361, 0,  65, 0.2),
    ("Killeroos",   3,   66533, 19.489, 5, 359,  1.652, 0,  83, 0.3),
    ("LTE orb",     1,  597810, 51.276, 7, 577,  2.902, 0, 160, 1.8),
    ("LTE orb",     2,  597810, 73.967, 7, 759,  4.384, 0, 259, 2.0),
    ("LTE orb",     3,  597810, 55.614, 1, 777,  3.364, 0, 412, 1.7),
    ("Watercolor",  1, 58383712, 116.366, 1, 6887, 41.666, 0, 2407, 85.33),
    ("Watercolor",  2, 58383462, 122.662, 1, 7077, 42.821, 0, 2510, None),
    ("Watercolor",  3, 58383470, 105.263, 1, 7185, 34.276, 0, 2392, None),
]

scenes  = ["Killeroos", "LTE orb", "Watercolor"]
cams    = [1, 2, 3]
colors  = {"Killeroos": "#4C72B0", "LTE orb": "#DD8452", "Watercolor": "#55A868"}
width   = 0.8 / len(scenes)

# G1
fig, ax = plt.subplots(figsize=(6.5, 3.8))
for j, scene in enumerate(scenes):
    vals = [d[3] for d in DATA if d[0] == scene]
    positions = np.arange(len(cams)) + (j - 1) * width
    ax.bar(positions, vals, width, label=scene, color=colors[scene],
           edgecolor="black", linewidth=0.5)
ax.set_xticks(np.arange(len(cams)))
ax.set_xticklabels([f"cam {c}" for c in cams])
ax.set_ylabel("Avg traversal steps per ray")
ax.set_title("BVH traversal cost by scene and camera")
ax.legend(frameon=False)
ax.grid(axis="y", linestyle=":", alpha=0.5)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("report/figs/fig_g1_traversal_bars.pdf")
fig.savefig("report/figs/fig_g1_traversal_bars.png", dpi=150)
plt.close(fig)

# G2
fig, ax = plt.subplots(figsize=(6.5, 3.8))
for j, scene in enumerate(scenes):
    vals = [d[6] for d in DATA if d[0] == scene]
    positions = np.arange(len(cams)) + (j - 1) * width
    ax.bar(positions, vals, width, label=scene, color=colors[scene],
           edgecolor="black", linewidth=0.5)
ax.set_xticks(np.arange(len(cams)))
ax.set_xticklabels([f"cam {c}" for c in cams])
ax.set_ylabel("Avg intersection tests per ray")
ax.set_title("BVH intersection cost by scene and camera")
ax.legend(frameon=False)
ax.grid(axis="y", linestyle=":", alpha=0.5)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("report/figs/fig_g2_tests_bars.pdf")
fig.savefig("report/figs/fig_g2_tests_bars.png", dpi=150)
plt.close(fig)

# G3
fig, ax = plt.subplots(figsize=(6, 4))
for scene in scenes:
    xs = [d[2] for d in DATA if d[0] == scene]
    ys = [d[3] for d in DATA if d[0] == scene]
    ax.scatter(xs, ys, s=60, color=colors[scene], label=scene,
               edgecolor="black", linewidth=0.6, zorder=3)
ax.set_xscale("log")
ax.set_xlabel("Primitive count (log scale)")
ax.set_ylabel("Avg traversal steps per ray")
ax.set_title("BVH traversal scales sub-linearly with scene size")
ax.legend(frameon=False)
ax.grid(True, which="both", linestyle=":", alpha=0.4)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("report/figs/fig_g3_scaling.pdf")
fig.savefig("report/figs/fig_g3_scaling.png", dpi=150)
plt.close(fig)

# G4
fig, ax = plt.subplots(figsize=(6.5, 4))
for j, scene in enumerate(scenes):
    rows = [d for d in DATA if d[0] == scene]
    for i, (_, cam, _, avg, mn, pk, *_rest) in enumerate(rows):
        x = j + (i - 1) * 0.2
        ax.plot([x, x], [max(mn, 0.5), pk], color="black", linewidth=1, zorder=2)
        ax.scatter([x], [avg], s=90, color=colors[scene],
                   edgecolor="black", linewidth=0.6, zorder=3,
                   label=scene if i == 0 and j == 0 else None)
        ax.text(x, pk * 1.08, f"cam{cam}", ha="center", va="bottom", fontsize=8)
ax.set_yscale("log")
ax.set_xticks(range(len(scenes)))
ax.set_xticklabels(scenes)
ax.set_ylabel("Traversal steps per ray (log scale)")
ax.set_title("Distribution of traversal steps: min-peak range, avg marker")
ax.legend(frameon=False)
ax.grid(axis="y", which="both", linestyle=":", alpha=0.4)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("report/figs/fig_g4_range.pdf")
fig.savefig("report/figs/fig_g4_range.png", dpi=150)
plt.close(fig)

print("Done. Wrote 4 figures to report/figs/")
