"""TROPOMI tropospheric NO2 excess on 5 Aug 2020 versus 4 and 6 Aug background."""
import glob
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
TROPOMI = os.path.join(HERE, "..", "observations", "tropomi")
OUT = os.path.join(HERE, "results")
PORT = (33.9014641, 35.5190046)
LAT0, LAT1, LON0, LON1, D = 29.0, 37.0, 33.0, 43.0, 0.1
HYSPLIT_CENTROID = (32.710881, 40.097621)
NA = 6.02214076e23
M_NO2 = 46.0055e-3
ORBITS = {"0803": "14542", "0804": "14557", "0805": "14571", "0806": "14585"}


def gridded(orbit):
    path = glob.glob(os.path.join(TROPOMI, f"*_{orbit}_*_subset.csv.gz"))[0]
    df = pd.read_csv(path)
    df = df[(df.qa_value > 0.75) & df.nitrogendioxide_tropospheric_column.notna()]
    i = np.floor((df.latitude - LAT0) / D).astype(int)
    j = np.floor((df.longitude - LON0) / D).astype(int)
    ny, nx = round((LAT1 - LAT0) / D), round((LON1 - LON0) / D)
    ok = (i >= 0) & (i < ny) & (j >= 0) & (j < nx)
    total = np.zeros((ny, nx)); count = np.zeros((ny, nx))
    np.add.at(total, (i[ok], j[ok]), df.nitrogendioxide_tropospheric_column[ok])
    np.add.at(count, (i[ok], j[ok]), 1)
    with np.errstate(invalid="ignore"):
        return np.where(count > 0, total / count, np.nan)


def cell_area_m2():
    lat = LAT0 + D * (np.arange(round((LAT1 - LAT0) / D)) + .5)
    dy = D * 111.32e3
    dx = D * 111.32e3 * np.cos(np.radians(lat))
    return np.repeat((dx * dy)[:, None], round((LON1 - LON0) / D), axis=1)


def main():
    os.makedirs(OUT, exist_ok=True)
    g = {day: gridded(orb) for day, orb in ORBITS.items()}
    background = np.nanmean(np.stack([g["0804"], g["0806"]]), axis=0)
    spread = np.abs(g["0804"] - g["0806"])
    excess = g["0805"] - background
    area = cell_area_m2()
    lat = LAT0 + D * (np.arange(excess.shape[0]) + .5)
    lon = LON0 + D * (np.arange(excess.shape[1]) + .5)
    LON, LAT = np.meshgrid(lon, lat)
    rows = []
    for centre_name, centre in (("port", PORT), ("hysplit_centroid_0805_1057", HYSPLIT_CENTROID)):
      dist = np.hypot((LAT - centre[0]) * 111.32, (LON - centre[1]) * 111.32 * np.cos(np.radians(centre[0])))
      for radius in (25, 50, 100, 200):
          m = (dist <= radius) & np.isfinite(excess)
          for name, field in (("excess_0805_minus_bg", excess), ("diff_0804_minus_0806", g["0804"] - g["0806"])):
              mm = m & np.isfinite(field)
              mol = np.nansum(field[mm] * area[mm])
              rows.append(dict(centre=centre_name, radius_km=radius, field=name, cells=int(mm.sum()),
                               covered_fraction=mm.sum() / (dist <= radius).sum(),
                               mean_mol_m2=np.nanmean(field[mm]), integrated_mol=mol,
                               integrated_kg_NO2=mol * M_NO2, integrated_kg_N=mol * 14.0067e-3))
    table = pd.DataFrame(rows)
    table.to_csv(os.path.join(OUT, "tropomi_excess_integrals.csv"), index=False)
    print(table.to_string(index=False))
    fig, axes = plt.subplots(1, 3, figsize=(18, 5.5), constrained_layout=True)
    for ax, (title, field, vmin, vmax, cmap) in zip(axes, (
            ("Background mean (4 & 6 Aug)", background, 0, 2e-4, "viridis"),
            ("5 Aug 10:57 UTC", g["0805"], 0, 2e-4, "viridis"),
            ("5 Aug minus background", excess, -1e-4, 1e-4, "RdBu_r"))):
        pcm = ax.pcolormesh(lon, lat, field, vmin=vmin, vmax=vmax, cmap=cmap, shading="nearest")
        ax.plot(PORT[1], PORT[0], "k*", ms=10)
        ax.plot(HYSPLIT_CENTROID[1], HYSPLIT_CENTROID[0], "m+", ms=12, mew=2)
        ax.set_title(title); ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude")
        fig.colorbar(pcm, ax=ax, label="Tropospheric NO$_2$ (mol m$^{-2}$)")
    fig.savefig(os.path.join(HERE, "results", "tropomi_excess_0805.png"), dpi=150)



if __name__ == "__main__":
    main()
