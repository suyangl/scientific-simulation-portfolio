"""Upper bound on the NOx release fraction from the 5 Aug TROPOMI pass and transport templates."""
import os
import numpy as np
import pandas as pd
import analyze_tropomi_excess as ate

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = {
    "HYSPLIT point": "hysplit/dispersion_msl_point",
    "HYSPLIT CFD": "hysplit/dispersion_cfd_msl",
    "PM point": "particles/point",
    "PM CFD": "particles/cfd",
}
N_TOTAL_KG = 2750e3 * 28.0134 / 80.043
P2_N_BASIS_KG = 2.98e5
DT_H = 19.8
RATIOS = (0.5, 0.75)
TAUS_H = (6.0, 12.0, 24.0, np.inf)


def template(path):
    df = pd.read_csv(os.path.join(HERE, path, "tropomi_column_mass_fraction_1057.csv.gz"))
    ny, nx = round((ate.LAT1 - ate.LAT0) / ate.D), round((ate.LON1 - ate.LON0) / ate.D)
    t = np.zeros((ny, nx))
    i = np.floor((df.latitude_center - ate.LAT0) / ate.D).astype(int)
    j = np.floor((df.longitude_center - ate.LON0) / ate.D).astype(int)
    t[i, j] = df.mass_fraction
    return t / ate.cell_area_m2() / ate.M_NO2


def fit(t, y):
    ok = np.isfinite(y) & (t > 0)
    return np.sum(t[ok] * y[ok]) / np.sum(t[ok] ** 2), ok


def main():
    g = {d: ate.gridded(o) for d, o in ate.ORBITS.items()}
    bg = np.nanmean(np.stack([g["0804"], g["0806"]]), axis=0)
    rows = []
    for name, path in TEMPLATES.items():
        t = template(path)
        a, ok = fit(t, g["0805"] - bg)
        nulls = [fit(t, g[p] - g[q])[0] for p, q in (("0804", "0806"), ("0803", "0806"), ("0803", "0804"))]
        resid = (g["0805"] - bg - a * t)[ok]
        sigma_formal = np.nanstd(resid) / np.sqrt(np.sum(t[ok] ** 2))
        noise = max(sigma_formal, float(np.nanmax(np.abs(nulls))))
        upper = max(a, 0.0) + 2 * noise
        row = dict(template=name, cells=int(ok.sum()), fit_kg_NO2=a, formal_sigma_kg=sigma_formal,
                   null_0804_0806=nulls[0], null_0803_0806=nulls[1], null_0803_0804=nulls[2],
                   upper_kg_NO2=upper)
        for r in RATIOS:
            for tau in TAUS_H:
                survive = np.exp(-DT_H / tau) if np.isfinite(tau) else 1.0
                conversion = 46.0055 / 14.0067 * r * survive
                row[f"fNOxTotalN_max_r{r}_tau{tau:g}h"] = (
                    upper / (N_TOTAL_KG * conversion)
                )
                row[f"fNOxP2_max_r{r}_tau{tau:g}h"] = (
                    upper / (P2_N_BASIS_KG * conversion)
                )
        rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(HERE, "results", "nox_bound_tropomi.csv"), index=False)
    pd.set_option("display.width", 250)
    print(out.T.to_string())


if __name__ == "__main__":
    main()
