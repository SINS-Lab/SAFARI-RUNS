# Radial comparison of the Spin2 and ZBL potentials

[View the comparison figure](xe_graphene_radial.png). The two panels show the forward deflection from 0° to 0.6° and from 4.8° to 5.5°. The vertical lines mark reference angles at 0.43°, 5.28°, and 5.32°.

`radial.py` plots the CSV column `number_of_rows` on a logarithmic axis. Each bin spans 0.002°. The ordinate therefore gives trajectory rows per angular bin. The CSVs also contain a solid-angle-normalized intensity, which is a different quantity.

## Reproduce the figure

Run these commands from this folder with Python, NumPy, and Matplotlib installed. The script opens both CSVs relative to its own location.

```sh
cp ../Spin2/radial_newspin2_300_bin0002_limit55.csv .
cp ../ZBL/radial_zbl300_bin0002_limit55.csv .
python radial.py
```

The script writes `xe_graphene_radial.png` in this folder.
