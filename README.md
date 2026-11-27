# Accra Flood Exposure

**GeoDev Lab Africa, Cohort One — Month 1**

A twelve-month project tracking flood exposure in the Accra–Volta flood extent area, built up layer by layer from spatial data to a working system.

## The question

Which roads in the Accra–Volta flood extent area were exposed to the October 2023 flood event, and how does that relate to the city's road infrastructure?

## Answer so far

**110 road segments, totalling 13.95 km, intersect the observed flood extent from the October 2023 event.**

This is a real result from an intersection between the OSM road network and the UNOSAT/HDX satellite-observed flood footprint, checked four ways (row count, map inspection, manual verification, empty-geometry check). Full detail in [`month-1-summary.md`](month-1-summary.md).

## Project documentation, week by week

| Week | What it covers | File |
|---|---|---|
| Week 1 | Project brief, question, and dataset sources | [`docs/brief.md`](docs/brief.md) |
| Week 2 | Data notes — what was downloaded, feature counts, columns, gaps | [`docs/data-note.md`](docs/data-note.md) |
| Week 3 | Reprojection, clipping, and the five data quality checks | [`docs/quality-note.md`](docs/quality-note.md) |
| Week 4 | Analysis, map, and results | [`month-1-summary.md`](month-1-summary.md) + [`maps/Road_Flood_Intersect_Map.png`](maps/Road_Flood_Intersect_Map.png) |

## Data

Raw datasets are not committed to this repository due to file size. See [`data/README.md`](data/README.md) and the source links in `docs/brief.md` for where to get them.

## Analysis-ready output

All reprojected, clipped, quality-checked layers live in `data/processed/accra_analysis_ready.gpkg` (local only, not committed — see `docs/quality-note.md` for details).

## Month 2: development environment and early Python

Week 5: set up Python, VS Code and the terminal. [hello.py](hello.py) runs. ([screenshot](screenshots/week5.png))

Week 6: set up the project with uv and added pandas. [check.py](check.py) prints the pandas version. ([screenshot](screenshots/week6.png))

Week 7: [analyse.py](analyse.py) reads [wards.csv](wards.csv), converts each area and classifies each ward. ([screenshot](screenshots/week7.png))

Week 8: [inspect_data.py](inspect_data.py) summarises length_m and fclass in my flooded_roads data. ([screenshot](screenshots/week8.png))

Week 9: [summary.py](summary.py) uses functions to summarise the length of the 110 flooded road segments from my Month 1 analysis. ([screenshot](screenshots/week9.png))


## Month 2 reflection

The idea that finally clicked for me was functions: instead of repeating the same loop for each column, I wrote it once in summarise_column and reused it for every column. Something still fuzzy is writing loops from scratch to solve a task without checking my notes. Running summary.py on my 110 flooded road segments from Month 1 gave an average length of 126.86 m, which matches my Month 1 total of 13.95 km. The data is clean, but it is not complex, so it only shows basic counts and averages, and the next analytical steps, such as spatial joins and raster analysis in Month 3, will need more than these simple summaries.


## Month 3: Geospatial Python Automation
- Week 10: Geopandas. Loaded, checked, joined and mapped. 
Did not get enough files from my project to practice these analytical steps. 
