# Attribution and data-source notes

This portfolio contains curated figures and text derived from the author's research projects. It intentionally excludes third-party article PDFs, raw restricted datasets and large solver outputs.

## HeatSimu

- Interface screenshots are generated from the author's HeatSimu application.
- OpenFOAM is used as an external simulation engine in the private research repository; OpenFOAM itself is not redistributed in this portfolio.
- The seasonal billing screenshot uses synthetic tariff numbers entered for demonstration, not personal utility data.
- Weather functionality in the demo uses Open-Meteo when enabled by the user; no weather dataset is redistributed here.

## Beirut blast-to-plume reconstruction

Figures are author-generated analysis products, but some use or derive from external scientific datasets:

- Copernicus Sentinel-5P/TROPOMI NO₂ data, 2020. Source attribution required when communicating or distributing derived data: **Copernicus Sentinel data [2020]**.
- ERA5 meteorological reanalysis, Hersbach et al., Copernicus Climate Change Service / ECMWF.
- NOAA HYSPLIT and GDAS1 meteorological data are used in the underlying research; HYSPLIT binaries and GDAS1 raw files are not redistributed here.
- Rigby et al. (2020) blast-arrival observations come from the supplementary material of *Shock Waves* 30:671–675, https://doi.org/10.1007/s00193-020-00970-z, licensed CC BY 4.0.
- IGRA2 Athalassa sounding data are from NOAA NCEI.
- Building footprint sources used in the underlying research include Forensic Architecture, the Beirut Built Environment Database and OpenStreetMap-linked materials. The precise combined-footprint licence is not fully resolved in the private research repository; this portfolio avoids redistributing the raw building dataset.
- Copernicus DEM data are used in the underlying terrain workflow; raw DEM tiles are not redistributed here.

## Code snippets

The Python files under `projects/*/code/` are short illustrative excerpts from the author's private research repositories. They are included for professional review, not as redistributable runnable packages. Unless a licence is added later, they are copyright Suyang Lou, all rights reserved.

## Safety and scope

Nothing in this repository is emergency-response guidance, a certified energy audit or a validated operational evacuation tool. Results are research demonstrations with explicitly documented assumptions and limitations.
