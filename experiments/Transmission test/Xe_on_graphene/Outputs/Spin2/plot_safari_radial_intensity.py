#!/usr/bin/env python3
"""Stream a Sea-SAFARI .data file into a weighted radial intensity profile.

Assumes columns: X0 Y0 Zm E THETA PHI ion index weight ...
Forward direction is THETA=180 degrees, so alpha=abs(180-THETA).
"""
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

p = argparse.ArgumentParser(description='SAFARI weighted radial intensity vs scattering angle')
p.add_argument('filename', help='SAFARI .data file')
p.add_argument('--output', default='radial_intensity.png')
p.add_argument('--bin', type=float, default=0.05, help='radial bin width in degrees (default 0.05)')
p.add_argument('--alpha-max', type=float, default=6)
p.add_argument('--theta-center', type=float, default=180.0)
p.add_argument('--chunksize', type=int, default=300000)
a = p.parse_args()
if a.bin <= 0 or a.alpha_max <= 0:
    p.error('--bin and --alpha-max must be positive')

# Find first data row; ignore comment lines and plain-text header lines.
skip = 0
with open(a.filename, 'r', encoding='utf-8', errors='replace') as f:
    for line in f:
        cols = line.strip().split()
        if len(cols) >= 9:
            try:
                float(cols[4]); float(cols[8])
                break
            except ValueError:
                pass
        skip += 1
    else:
        p.error('No numerical rows with THETA in column 5 and weight in column 9 found')

edges = np.arange(0, a.alpha_max, a.bin)
if len(edges) == 0 or edges[-1] < a.alpha_max:
    edges = np.r_[edges, a.alpha_max]
counts = np.zeros(len(edges) - 1, dtype=np.int64)
weighted = np.zeros(len(edges) - 1, dtype=float)
seen = 0
for chunk in pd.read_csv(a.filename, sep=r'\s+', header=None, skiprows=skip,
                         usecols=[4, 8], names=None, chunksize=a.chunksize,
                         comment='#', engine='c'):
    theta = pd.to_numeric(chunk.iloc[:, 0], errors='coerce').to_numpy()
    weights = pd.to_numeric(chunk.iloc[:, 1], errors='coerce').to_numpy()
    # Wrap around a possible 0/360-degree boundary.
    alpha = np.abs(((theta - a.theta_center + 180.0) % 360.0) - 180.0)
    good = np.isfinite(alpha) & np.isfinite(weights) & (weights > 0) & (alpha <= a.alpha_max)
    counts += np.histogram(alpha[good], bins=edges)[0]
    weighted += np.histogram(alpha[good], bins=edges, weights=weights[good])[0]
    seen += len(theta)
    if seen % 3000000 < a.chunksize:
        print(f'Processed {seen:,} rows', flush=True)

centers = (edges[:-1] + edges[1:]) / 2
# Each annulus covers an angular solid angle: 2*pi*(cos(alpha_low)-cos(alpha_high)).
solid_angle = 2 * np.pi * (np.cos(np.deg2rad(edges[:-1])) - np.cos(np.deg2rad(edges[1:])))
per_sr = weighted / solid_angle

fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), constrained_layout=True)
axes[0].plot(centers, weighted, lw=1.4)
axes[0].set_ylabel('Weighted intensity per radial bin')
axes[1].plot(centers, per_sr, lw=1.4)
axes[1].set_ylabel('Weighted intensity per steradian')
for ax in axes:
    ax.set_xlabel(r'Scattering angle $\alpha$ (degrees)')
    ax.set_xlim(0, a.alpha_max)
    ax.set_yscale('log')
    ax.grid(alpha=0.3)
fig.suptitle('Xe–graphene: radial scattering intensity')
fig.savefig(a.output, dpi=200)
csv = a.output.rsplit('.', 1)[0] + '.csv'
np.savetxt(csv, np.column_stack([centers, counts, weighted, per_sr]), delimiter=',',
           header='alpha_deg,number_of_rows,weighted_counts,weighted_counts_per_sr', comments='')
print(f'Saved {a.output} and {csv}')
print(f'Read {seen:,} rows; {int(counts.sum()):,} rows within radial range')
