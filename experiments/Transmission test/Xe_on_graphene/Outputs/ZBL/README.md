# ZBL scattering distributions

Results for 40 keV Xe transmitted through graphene at 300 K using the [ZBL inputs](../../Inputs/ZBL/). The radial profiles collect trajectories in annuli of forward deflection α = |180° − θ|. The polar maps retain the outgoing azimuth.

| Files | Contents |
| --- | --- |
| `Xe_graphene_300K.dbug` | Run settings and simulation diagnostics. |
| `radial_zbl300_bin0002_limit1.csv` and matching PNG | Inner profile through 1°, with 0.002° bins. |
| `radial_zbl300_bin0002_limit55.csv` and matching PNG | Profile through 5.5°, with the same bin width. |
| `zbl_inner.png`, `zbl_outer.png` | Saved polar intensity maps. |

Each CSV gives the annulus center (`alpha_deg`), trajectory row count (`number_of_rows`), sum of trajectory weights (`weighted_counts`), and that sum divided by the annulus solid angle (`weighted_counts_per_sr`).


#
```sh
python plot_safari_radial_intensity.py /path/to/run.data --bin 0.002 --alpha-max 5.5 --output radial_5p5.png
python plot_safari_polar_intensity.py /path/to/run.data --limit 5.5 --bin 0.08 --scale log --output polar_5p5.png
```

The radial command writes a PNG and a CSV with the same stem. In the polar command, `--limit` sets the square map half-width and `--bin` sets the pixel width in degrees.
