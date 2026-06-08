# Denver Crime Data Visualizations (2001–2013)

Matplotlib project for Week 5 / Week 6.
Author: **Dinesh Thapa** — Regis University

## Overview
This project analyzes reported crime in Denver from 2001 to 2013 using Matplotlib.
The dataset contains annual counts for eight crime types (murders, rapes, robberies,
assaults, burglaries, thefts, auto thefts, and arson).

## Files
| File | Description |
|------|-------------|
| `denver_crime_viz.py` | Python script that builds all three visualizations |
| `Denver Crime 2001-2013.csv` | Source dataset |
| `01_bar_crime_by_type.png` | Bar plot — total incidents by crime type |
| `02_line_crime_trend.png` | Line plot — crime trend over time |
| `03_scatter_burglary_auto.png` | Scatter plot — burglaries vs. auto thefts |
| `Denver_Crime_Analysis.pptx` | Week 6 presentation (slides + notes + conclusions) |

## Visualizations
1. **Bar plot** — Total reported incidents by crime type (2001–2013), sorted descending.
2. **Line plot** — Total crime per year vs. auto thefts, with peak (2005) and low (2008) annotated.
3. **Scatter plot** — Burglaries vs. auto thefts (one point per year, colored by year); r = 0.91.

## Run it
```bash
pip install pandas matplotlib
python denver_crime_viz.py
```
The script reads the CSV from its own folder and writes the three PNG files there.

## Key findings
- Theft dominates: 184,014 incidents — more than all other categories combined.
- Crime peaked in 2005, bottomed in 2008 (−41%), then rebounded through 2013.
- Burglaries and auto thefts are strongly correlated (r = 0.91), suggesting shared drivers.
