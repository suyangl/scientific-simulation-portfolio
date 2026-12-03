# HeatSimu — room thermal digital twin

## Summary

HeatSimu is a local-first digital twin for residential room heating and thermal comfort. It connects an interactive 2D/3D room editor, OpenFOAM CFD execution, browser visualization and lightweight surrogate models for fast what-if exploration.

The project is best understood as a scientific-software engineering exercise: not just running CFD, but packaging geometry validation, solver orchestration, result post-processing, surrogate training, uncertainty/limitation reporting and a usable interface.

![Bundled OpenFOAM temperature field and probe](assets/room-cfd.webp)

## Problem

Room-average heat loss does not explain cold-window discomfort or the effect of heater and furniture placement. HeatSimu makes those interactions inspectable: users can draw a room, place furniture and heaters, inspect air temperature at head/ankle height, compare CFD and surrogate predictions, and explore seasonal electricity scenarios.

## Architecture

```mermaid
flowchart TB
  subgraph local[Local Docker — OpenFOAM precision mode]
    UI[React / R3F frontend] <--> API[FastAPI + SQLite queue]
    API <--> Worker[OpenFOAM worker: blockMesh, buoyantSimpleFoam, settled thermostat]
    Worker <--> Post[PyVista post-processing]
  end
  subgraph offline[Offline training]
    DoE[Seeded design of experiments] --> CFD[Accepted CFD dataset]
    CFD --> Models[S1 lookup + hybrid ridge correction]
    Models --> JSON[Browser model artifacts]
  end
  Worker --> CFD
  JSON --> UI
  JSON --> Static[Render static build: browser-only demo]
  Post --> API
```

The [live static demo](https://heatsimu-static.onrender.com/) runs in the browser with bundled examples and lightweight predictions. Full OpenFOAM precision mode requires the private research repository's local Docker stack and is not redistributed here.

## Validation results

**Errors are relative to OpenFOAM CFD, not physical measurements.** “Previous” means the template-only hybrid; “expanded” includes accepted random training rooms.

| Evaluation | Cases | Previous | Expanded |
|---|---:|---:|---:|
| Unseen random holdouts: field RMSE | 10 | 0.3116 °C | **0.2279 °C** |
| Same holdouts: mean power error | 10 | 13.72% | **7.52%** |
| Same holdouts: max power error | 10 | 29.07% | **18.96%** |
| Template grouped CV: field RMSE | 53 | **0.1872 °C** | 0.2095 °C |
| Overall grouped CV: field RMSE | 99 | — | **0.2586 °C** |

The important point is not only the improvement: the evaluation also exposes a small template-CV regression and solver-failure limitations. That trade-off is deliberately documented rather than hidden.

## Interface evidence

English, light-theme captures from a local static build. Billing uses a synthetic tariff example, not personal contract data.

| Hybrid prediction | 2D room editor |
|---|---|
| ![Low-confidence hybrid prediction](assets/room-hybrid.webp) | ![2D room editor](assets/editor.webp) |
| **Comfort probe** | **Seasonal cost scenario** |
| ![Head and ankle temperature probe](assets/probe.webp) | ![Synthetic seasonal billing](assets/billing.webp) |

## Engineering decisions demonstrated

- **CFD automation:** constrained multi-block blockMesh generation, OpenFOAM execution and PyVista resampling.
- **Thermostat control:** settled-state criteria, damping and final averaging rather than treating solver completion as convergence.
- **Validation design:** grouped cross-validation and independent random-room holdouts; holdouts excluded from fitting and standardization.
- **Reproducibility:** versioned dataset release and checksums; the rebuilt hybrid model and browser parity fixture were reproduced byte-identically in the research repository.
- **Full-stack delivery:** React/TypeScript/React Three Fiber, FastAPI/SQLite, Docker and a browser-only static deployment.

## Selected code examples

- [`code/hybrid.py`](code/hybrid.py) — compact implementation of the hybrid analytic + ridge-correction surrogate.
- [`code/validate_hybrid.py`](code/validate_hybrid.py) — grouped cross-validation and holdout evaluation logic.

These are illustrative excerpts copied from the private research repository. They are not standalone runnable packages.

## Limitations

Steady RANS, no radiation and coarse meshes; no physical field measurements. The hybrid is a linear ridge correction, not a general CFD replacement. Four of sixty random cases failed in the training batch and are excluded from accepted-case metrics. Seasonal costs use simplified RC assumptions and user-supplied tariffs. HeatSimu is a personal R&D demonstrator, not a certified energy audit.

## Skills demonstrated

CFD automation · numerical robustness · Python / NumPy · surrogate modeling · leakage-aware validation · reproducible datasets · TypeScript / React · WebGL / React Three Fiber · FastAPI / SQLite · Docker · static deployment · automated testing
