# Beirut blast-to-plume reconstruction

## Summary

This project reconstructs the 4 August 2020 Beirut port explosion as an auditable blast-to-plume pipeline. It connects compressible blast simulations, urban yield fitting, thermal-cloud rise, atmospheric dispersion, NOx chemistry, long-range transport and Sentinel-5P TROPOMI observations.

The main engineering and scientific theme is evidence discipline: every handoff is tested where possible, and the final NOx statement is a conditional upper bound rather than an overconfident emission estimate.

## Pipeline

```mermaid
flowchart LR
  M0["Shock-tube validation"] --> M1["Free-field blast"]
  M1 --> M2["Urban blast + yield fit"]
  M2 --> P0["Thermal-cloud CFD"]
  P0 --> P1["Integral cloud rise"]
  P1 --> P1b["3.2 s product handover"]
  P1b --> P2["Terrain CFD + NOx chemistry"]
  P2 --> P3["HYSPLIT / ERA5 particles + TROPOMI"]
  P3 --> N["Overnight chemistry"]
```

## Key results

| Quantity | Result | Caveat |
|---|---|---|
| Blast yield | 4 m urban fit: **0.355 kt TNT**; no-buildings fit: **0.300 kt**; preferred envelope about **0.30–0.36 kt** | Mesh convergence is not demonstrated |
| Cloud rise | Observed maximum ≈**1.6 km**; modeled tops ≈**1.6–2.2 km** at 0.30–0.36 kt | Conditional on atmospheric profile and 14–35% retained heat |
| Product handover | Product-species mass conserved to ≈**0.01%** through the 3.2 s handover | Handover is mass-based, not a complete thermodynamic coupling |
| Corrected chemistry | NO₂/NOx remains **0.39–0.99** at 60 min across nine cases | Depends on corrected rate inputs and split chemistry |
| Long-range plume | Four transport templates reach roughly **33° N, 39.2–40.0° E** at 10:57 UTC on 5 Aug | HYSPLIT and ERA5 particle templates differ in altitude/spread |
| TROPOMI comparison | No robust plume-shaped NO₂ excess relative to neighboring days | A null/weak signal is not zero emission |
| Overnight NOx-N bound | Conditional upper bound **0.7–7.4%** of 962 t total-nitrate nitrogen | Depends on chemistry, dilution, transport template and TROPOMI AMF assumptions |

## Figures

### Blast yield and cloud-rise uncertainty

| Blast arrival yield fit | Cloud height versus yield |
|---|---|
| ![Blast yield bootstrap](assets/blast_yield_bootstrap.png) | ![Cloud height and yield](assets/cloud_height_yield.png) |

The yield envelope is resolution-conditional. Cloud height cannot independently identify yield because retained heat and atmospheric-profile uncertainty materially change the inversion.

### Solver chemistry and long-range transport

| Corrected NOx chemistry | Transport at the satellite pass |
|---|---|
| ![Corrected chemistry validation](assets/fig05_chemistry.png) | ![Transport templates at 10:57 UTC](assets/transport_1057.png) |

During the project, case-local kinetic-rate inputs in Code_Saturne 9.2 were corrected for a solar-angle conversion issue and Celsius/Kelvin misuse in pressure evaluation. Corrected split chemistry was checked against an independent BDF box model.

### Satellite constraint and overnight bound

| TROPOMI excess analysis | Self-consistent NOx bounds |
|---|---|
| ![TROPOMI excess analysis](assets/tropomi_excess.png) | ![NOx overnight bounds](assets/fig09_bounds.png) |

The satellite record does not show a robust plume-shaped NO₂ excess. The overnight box model therefore constrains the NOx fraction only conditionally; it does not measure the emission.

## Engineering and scientific challenges demonstrated

- **Compressible and atmospheric CFD:** blastFoam/OpenFOAM and Code_Saturne workflows across very different time scales.
- **Solver diagnostics:** kinetic-rate input debugging, terrain-face classification, chemistry splitting and comparison against independent box-model integration.
- **External-data interfaces:** ERA5, HYSPLIT/GDAS, Sentinel-5P TROPOMI, IGRA radiosonde and video-derived blast-arrival observations.
- **Uncertainty quantification:** bootstrap yield intervals, explicit mesh-sensitivity caveats, retained-heat sweeps, chemistry/dilution scenarios and conditional satellite bounds.
- **Reproducibility discipline:** tracked inputs, pinned requirements, reproduction checker and documentation of missing metadata rather than silent gaps.

## Selected code examples

- [`code/analyze_tropomi_excess.py`](code/analyze_tropomi_excess.py) — gridding and integration of TROPOMI NO₂ excess against neighboring-day backgrounds.
- [`code/nox_bound_tropomi.py`](code/nox_bound_tropomi.py) — conversion of modeled NO₂ column templates and satellite constraints into release-fraction bounds.
- [`code/check_reproduce_paths.py`](code/check_reproduce_paths.py) — small reproducibility utility checking that documented tracked paths exist.

These are illustrative excerpts copied from the private research repository. They are not standalone runnable packages because their inputs and solver outputs are not redistributed here.

## Limitations

No 2 m urban mesh or mesh-convergence demonstration is available. Resolved thermal-cloud CFD under-entrains at late time, so cloud rise is carried forward with an integral model and explicit retained-heat sensitivity. Regional transport uses frozen flow and prescribed vertical diffusivity, with no deposition. TROPOMI air-mass factors are not recomputed for a 1–2 km plume. The results are conditional scientific constraints, not operational safety advice.

## Skills demonstrated

CFD · compressible flow · blastFoam/OpenFOAM · Code_Saturne · atmospheric dispersion · atmospheric chemistry · HYSPLIT · ERA5/NetCDF · satellite remote sensing · Python scientific stack · uncertainty quantification · reproducible research · LaTeX
