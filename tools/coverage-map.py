# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy", "pandas>=2.2", "pyarrow>=16"]
# ///
"""Draws docs/coverage-map.png, where the data of maniva come from, from the files each data
layer publishes, so the map always matches the layers.

    uv run tools/coverage-map.py

It reads the tricot sites of the latest tricot-data release, the RHoMIS households of
socioeconomic-data, the ERA sites of agronomy-data and the tree plots of tree-data. environment-data
serves any point on land, so it has no marks. Each product keeps one colour and one shape in every
maniva map (docs/design/cross-layer-links.md). The map is in the Equal Earth projection (EPSG:8857),
computed here from its published formula. Country outlines are Natural Earth 1:50m (public domain).
Downloads are cached in tools/.cache/, which git ignores."""

import json
import urllib.request
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "tools" / ".cache"
RAW = "https://raw.githubusercontent.com/AgrDataSci"
SOURCES = {
    "tricot": "https://github.com/AgrDataSci/tricot-data/releases/latest/download/sites.parquet",
    "rhomis": f"{RAW}/socioeconomic-data/main/data/rhomis_households.parquet",
    "era": f"{RAW}/agronomy-data/main/sources/era/links/era_sites.parquet",
    "trees": f"{RAW}/tree-data/main/data/finnfor-agroforestry-hnd-nic/plots.parquet",
    "borders": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson",
}
# One Okabe-Ito colour and one shape per product, the same in every maniva map.
BLUE, SKYBLUE, VERMILLION, GREEN = "#0072b2", "#56b4e9", "#d55e00", "#009e73"
STEP = 0.5  # cell size in degrees


def fetch(key):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / SOURCES[key].rsplit("/", 1)[-1]
    if not path.exists():
        urllib.request.urlretrieve(SOURCES[key], path)
    return path


def eqearth(lon, lat):
    """Equal Earth forward projection, unit sphere (Savric, Patterson and Jenny 2018)."""
    a1, a2, a3, a4, m = 1.340264, -0.081106, 0.000893, 0.003796, np.sqrt(3) / 2
    lam, phi = np.radians(np.asarray(lon, float)), np.radians(np.asarray(lat, float))
    t = np.arcsin(m * np.sin(phi))
    x = lam * np.cos(t) / (m * (a1 + 3 * a2 * t**2 + t**6 * (7 * a3 + 9 * a4 * t**2)))
    return x, t * (a1 + a2 * t**2 + t**6 * (a3 + a4 * t**2))


def cells(lat, lon):
    d = pd.DataFrame({"la": (np.asarray(lat, float) / STEP).round() * STEP, "lo": (np.asarray(lon, float) / STEP).round() * STEP})
    return d.dropna().drop_duplicates()


def n(x):
    return f"{int(x):,}"


tricot = pd.read_parquet(fetch("tricot"), columns=["trial_id", "site_id", "country_iso3", "latitude", "longitude"])
rhomis = pd.read_parquet(fetch("rhomis"), columns=["id_unique", "iso", "cell_lat", "cell_lon"])
era = pd.read_parquet(fetch("era"), columns=["Site.Key", "iso3", "latitude", "longitude", "observations"])
trees = pd.read_parquet(fetch("trees"), columns=["plot_id", "iso3", "latitude", "longitude"])
tricot = tricot.dropna(subset=["latitude", "longitude"])
world = json.loads(fetch("borders").read_text())

# RHoMIS codes countries in ISO 3166 alpha-2, the other layers in alpha-3. ERA joins countries with "."
iso2to3 = {f["properties"]["ISO_A2_EH"]: f["properties"]["ISO_A3_EH"] for f in world["features"]}
iso3 = {
    "tricot": set(tricot.country_iso3.dropna()),
    "rhomis": {iso2to3.get(c, c) for c in rhomis.iso.dropna()},
    "era": {c for v in era.iso3.dropna() for c in str(v).split(".") if c},
    "trees": set(trees.iso3.dropna()),
}

layers = [  # drawn in this order, the widest marks first
    ("era", era.latitude, era.longitude, "s", SKYBLUE, 30, 0.85,
     f"ERA (agronomy-data), {n(era.observations.sum())} observations at {n(len(era))} sites in {len(iso3['era'])} countries"),
    ("rhomis", rhomis.cell_lat, rhomis.cell_lon, "o", BLUE, 22, 0.85,
     f"RHoMIS (socioeconomic-data), {n(len(rhomis))} households in {len(iso3['rhomis'])} countries"),
    ("tricot", tricot.latitude, tricot.longitude, "D", VERMILLION, 14, 0.9,
     f"tricot (tricot-data), {n(len(tricot))} sites of {n(tricot.trial_id.nunique())} trials in {len(iso3['tricot'])} countries"),
    ("trees", trees.latitude, trees.longitude, "^", GREEN, 70, 1.0,
     f"Trees (tree-data), {n(len(trees))} permanent plots in {len(iso3['trees'])} countries"),
]

plt.rcParams.update({"font.family": "DejaVu Sans", "savefig.dpi": 200})
fig = plt.figure(figsize=(36 / 2.54, 20 / 2.54))
ax = fig.add_axes([0.01, 0.17, 0.98, 0.82])
lat = np.linspace(-90, 90, 361)
xr, yr = eqearth(np.full(361, 180.0), lat)
xl, yl = eqearth(np.full(361, -180.0), lat[::-1])
ring = np.column_stack([np.r_[xr, xl], np.r_[yr, yl]])
ax.add_patch(plt.Polygon(ring, closed=True, facecolor="white", edgecolor="#4d4d4d", linewidth=0.6, zorder=0))
for lon0 in range(-150, 181, 30):
    x, y = eqearth(np.full(181, lon0), np.linspace(-90, 90, 181))
    ax.plot(x, y, color="#d9d9d9", linewidth=0.3, zorder=1)
for lat0 in range(-60, 61, 30):
    x, y = eqearth(np.linspace(-180, 180, 361), np.full(361, lat0))
    ax.plot(x, y, color="#d9d9d9", linewidth=0.3, zorder=1)
polys = []
for f in world["features"]:
    g = f["geometry"]
    for poly in g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]:
        r = np.array(poly[0])
        polys.append(np.column_stack(eqearth(r[:, 0], r[:, 1])))
ax.add_collection(PolyCollection(polys, facecolor="#f7f7f7", edgecolor="#4d4d4d", linewidth=0.3, zorder=2))

handles = []
for z, (key, la, lo, marker, colour, size, alpha, label) in enumerate(layers, start=3):
    c = cells(la, lo)
    x, y = eqearth(c.lo, c.la)
    ax.scatter(x, y, s=size, marker=marker, facecolor=colour, alpha=alpha, edgecolor="black", linewidth=0.3, zorder=z)
    handles.append(Line2D([], [], marker=marker, linestyle="", markerfacecolor=colour, markeredgecolor="black",
                          markeredgewidth=0.5, markersize=9, label=label))
pad = 0.02
ax.set_xlim(ring[:, 0].min() - pad, ring[:, 0].max() + pad)
ax.set_ylim(ring[:, 1].min() - pad, ring[:, 1].max() + pad)
ax.set_aspect("equal")
ax.axis("off")
fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.045), ncol=2, frameon=False, fontsize=12,
           handletextpad=0.4, columnspacing=1.8)
countries = set().union(*iso3.values())
fig.text(0.5, 0.02, f"{len(countries)} countries. Counts are the records with coordinates. environment-data serves weather, elevation and "
         f"soil for any point on land. Each mark is a cell of {STEP} degree. Equal Earth projection.", ha="center", fontsize=10.5, color="#4d4d4d")
(ROOT / "docs").mkdir(exist_ok=True)
fig.savefig(ROOT / "docs" / "coverage-map.png", facecolor="white")
print(len(countries), [l[-1] for l in layers])
