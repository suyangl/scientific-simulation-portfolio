# Scientific Simulation Portfolio

Curated public case studies in scientific simulation, CFD, digital twins and atmospheric modelling. The goal is to show engineering depth—validation, reproducibility, solver diagnostics and limitations—not demo screenshots alone.

The full research repositories are private. This repository intentionally contains only selected public-safe artifacts, figures, short code examples and links; no raw restricted datasets, third-party papers, secrets or large solver outputs.

## Featured projects

### 1. HeatSimu — room thermal digital twin

[![HeatSimu CFD temperature field](projects/heatsim/assets/room-cfd.webp)](projects/heatsim/README.md)

A local-first room thermal simulation lab combining OpenFOAM CFD, React Three Fiber visualization, FastAPI/Docker engineering and browser surrogate models. On ten unseen random rooms, the expanded hybrid surrogate reduced temperature-field RMSE relative to OpenFOAM from **0.3116 °C to 0.2279 °C** and mean power error from **13.72% to 7.52%**.

- [Read the case study](projects/heatsim/README.md)
- [Live static demo](https://heatsimu-static.onrender.com/)
- Keywords: OpenFOAM, CFD, digital twin, scientific software, surrogate validation, React, FastAPI, Docker

### 2. Beirut blast-to-plume reconstruction

[![Beirut transport templates at the Sentinel-5P pass](projects/beirut-blast-plume/assets/transport_1057.png)](projects/beirut-blast-plume/README.md)

An end-to-end multiphysics reconstruction of the 2020 Beirut explosion, connecting blast-wave validation, urban yield fitting, integral cloud rise, atmospheric dispersion, NOx chemistry, HYSPLIT/ERA5 transport and Sentinel-5P TROPOMI constraints. A central theme is evidence discipline: conditional upper bounds and explicit uncertainty rather than overconfident reconstruction.

- [Read the case study](projects/beirut-blast-plume/README.md)
- Keywords: compressible flow, atmospheric dispersion, Code_Saturne, blastFoam, HYSPLIT, ERA5, TROPOMI, atmospheric chemistry, uncertainty quantification

## Repository policy

- Curated artifacts are provided for professional review and portfolio evaluation.
- Unless a licence is added later, all original text, figures and code snippets are copyright Suyang Lou, all rights reserved.
- External data sources and required attributions are documented in [ATTRIBUTION.md](ATTRIBUTION.md).
- Nothing here is operational safety advice, a certified energy audit or a validated emergency-planning tool.
