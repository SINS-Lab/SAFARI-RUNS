# Xe on graphene with the ZBL potential

This input specifies 100 million incident Xe trajectories at 40 keV, normal incidence, and a graphene temperature of 300 K. The detector is centered on the forward direction (θ = 180°).

| File | Role |
| --- | --- |
| `Xe_graphene.input` | Beam, detector, trajectory integration, sampling, and target settings. |
| `Xe_graphene.crys_in` | Graphene target coordinates in ångströms. Each row gives x, y, z, atomic number, and atomic mass. |
| `Xe_graphene.pots` | Tabulated Xe–C Ziegler–Biersack–Littmark potential. The columns identify the pair and give V(r) and −dV/dr on a radial grid from 0.002 to 10 Å in 0.002 Å steps. |

The input deck also lists four analytic potential coefficients. The debug log situated in ZBL output folder confirms that the ZBL run loaded the external `Xe_graphene.pots` table. Keep the table with the input deck.


