# Radial comparison of the Spin2 and ZBL potentials


`radial.py` plots the CSV column `number_of_rows` on a logarithmic axis. Each bin spans 0.002°. The ordinate therefore gives trajectory rows per angular bin. The CSVs also contain a solid-angle-normalized intensity, which is a different quantity.

## Reproduce the figure

Run these commands from this folder with Python, NumPy, and Matplotlib installed. The script opens both CSVs relative to its own location.

```sh
cp ../Spin2/radial_newspin2_300_bin0002_limit55.csv .
cp ../ZBL/radial_zbl300_bin0002_limit55.csv .
python radial.py
```

The script writes `xe_graphene_radial.png` in this folder.
