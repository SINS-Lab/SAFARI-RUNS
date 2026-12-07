# Xe on graphene with the fitted Spin2 potential

This input specifies 100 million incident Xe trajectories at 40 keV, normal incidence, and a graphene temperature of 300 K. The detector is centered on the forward direction (θ = 180°).

| File | Role |
| --- | --- |
| `Xe_graphenespin2.input` | Beam, detector, trajectory integration, sampling, and target settings. |
| `Xe_graphene.crys_in` | Graphene target coordinates in ångströms. Each row gives x, y, z, atomic number, and atomic mass. |

The Xe–C double-exponential fit uses the coefficients 2.07060089e+04, 9.53112922e+00, 1.61267560e+05, and 1.12965553e+02 in input order. The archived run used `Xe_graphene` as its filename stem. To match that layout, make a working copy of the deck named `Xe_graphene.input` alongside `Xe_graphene.crys_in`.

