# Spin2 scattering distributions

Results for 40 keV Xe transmitted through graphene at 300 K using the [Spin2 inputs](../../Inputs/Spin2/). The radial profiles collect trajectories in annuli of forward deflection α = |180° − θ|. The polar maps retain the outgoing azimuth.

| Files | Contents |
| --- | --- |
| `Xe_graphene_300K.dbug` | Run settings and simulation diagnostics. |
| `Xe_graphene_300K.spec` | SEA-SAFARI spectrum of 40 keV Xe scattering from graphene at 300 K, with trajectory counts binned by outgoing energy, polar angle (θ), and azimuthal angle (φ). |


```sh
python plot_safari_radial_intensity.py /path/to/run.data --bin 0.002 --alpha-max 5.5 --output radial_5p5.png
python plot_safari_polar_intensity.py /path/to/run.data --limit 5.5 --bin 0.08 --scale log --output polar_5p5.png
```

The radial command writes a PNG and a CSV with the same stem. In the polar command, `--limit` sets the square map half-width and `--bin` sets the pixel width in degrees.
