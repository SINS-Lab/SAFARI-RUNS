from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

folder = Path(__file__).resolve().parent
bin_width = 0.002  # degrees

datasets = [
    ("ZBL", "radial_zbl300_bin0002_limit55.csv", "#24628c", "-."),
    ("spin2", "radial_newspin2_300_bin0002_limit55.csv", "#aa4b23", ":"),
]

fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.4), layout="constrained")

for label, filename, color, linestyle in datasets:
    data = np.genfromtxt(folder / filename, delimiter=",", names=True)
    alpha = data["alpha_deg"]
    counts = data["number_of_rows"]

    if not np.allclose(np.diff(alpha), bin_width):
        raise ValueError(f"{filename} does not have uniform 0.002° bins.")

    edges = np.r_[alpha - bin_width / 2, alpha[-1] + bin_width / 2]
    # Zero-count bins are omitted on the logarithmic axis.
    heights = np.where(counts > 0, counts, np.nan)

    for ax in axes:
        ax.stairs(
            heights, edges, baseline=None, label=label, color=color,
            linestyle=linestyle, linewidth=1.6,
        )

inner, outer = axes
inner.set_xlim(0, 0.6)
outer.set_xlim(4.8, 5.5)

# Published reference angles from Frank et al.
for ax, angle, height, offset, linestyle in (
    (inner, 0.43, 0.96, 4, "-"),
    (outer, 5.28, 0.96, -4, "-"),
    (outer, 5.32, 0.86, 4, "--"),
):
    ax.axvline(angle, color="0.45", linestyle=linestyle, linewidth=0.8, zorder=1)
    ax.annotate(
        f"{angle:.2f}°", (angle, height), xycoords=ax.get_xaxis_transform(),
        xytext=(offset, 0), textcoords="offset points", fontsize=8,
        ha="left" if offset > 0 else "right", va="top",
        bbox=dict(facecolor="white", edgecolor="none", pad=1),
    )

for ax in axes:
    ax.set_yscale("log")
    ax.set_xlabel(r"Forward deflection $\alpha$ (degrees)")
    ax.grid(axis="y", alpha=0.15)

inner.set_ylabel("Trajectory rows per 0.002° annulus")
inner.legend(frameon=False)

output = folder / "xe_graphene_radial.png"
fig.savefig(output)
plt.close(fig)
print(f"Saved {output}")
