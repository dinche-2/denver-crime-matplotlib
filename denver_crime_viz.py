"""
Denver Crime Data Visualizations (2001-2013)
Week 5/6 Matplotlib Project

Author : Dinesh Thapa (Regis University)
Dataset: Denver Crime 2001-2013.csv  (crime counts by type and year)

Creates three Matplotlib visualizations:
    1. Bar plot     - Total incidents by crime type, 2001-2013
    2. Line plot    - Crime trend over time (total vs. auto theft)
    3. Scatter plot - Relationship between burglaries and auto thefts

Each figure is saved as a PNG in the same folder as this script.

Run:  python denver_crime_viz.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Load and shape the data
# ---------------------------------------------------------------------------
HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "Denver Crime 2001-2013.csv")

# Rows = crime types, columns = years 2001..2013
df = pd.read_csv(CSV_PATH, index_col="Type")
df.columns = df.columns.astype(int)          # year columns as integers
years = list(df.columns)

# Derived series used by the plots
totals_by_type = df.sum(axis=1).sort_values(ascending=False)   # bar plot
total_per_year = df.sum(axis=0)                                 # line plot
auto_per_year = df.loc["Auto thefts"]                          # line plot
burglaries = df.loc["Burglaries"]                              # scatter
auto_thefts = df.loc["Auto thefts"]                            # scatter

plt.style.use("seaborn-v0_8-whitegrid")


# ---------------------------------------------------------------------------
# 1. BAR PLOT  -  Total incidents by crime type
# ---------------------------------------------------------------------------
def make_bar_plot():
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(totals_by_type.index, totals_by_type.values,
                  color="#2c7fb8", edgecolor="black", linewidth=0.6)

    ax.set_title("Denver Crime by Type, Total 2001-2013", fontsize=15, fontweight="bold")
    ax.set_xlabel("Crime Type")
    ax.set_ylabel("Total Reported Incidents")
    ax.ticklabel_format(axis="y", style="plain")
    plt.xticks(rotation=30, ha="right")

    # value labels on top of each bar
    for bar in bars:
        ax.annotate(f"{int(bar.get_height()):,}",
                    (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                    ha="center", va="bottom", fontsize=9)

    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "01_bar_crime_by_type.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. LINE PLOT  -  Crime trend over time
# ---------------------------------------------------------------------------
def make_line_plot():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(years, total_per_year.values, marker="o", linewidth=2,
            color="#d95f02", label="All crime (total)")
    ax.plot(years, auto_per_year.values, marker="s", linewidth=2,
            color="#1b9e77", label="Auto thefts")

    ax.set_title("Denver Crime Trend Over Time, 2001-2013", fontsize=15, fontweight="bold")
    ax.set_xlabel("Year")
    ax.set_ylabel("Reported Incidents")
    ax.set_xticks(years)
    plt.xticks(rotation=45)
    ax.legend()

    # annotate peak and trough of total crime
    peak_year = total_per_year.idxmax()
    low_year = total_per_year.idxmin()
    ax.annotate(f"Peak ({peak_year})",
                (peak_year, total_per_year.max()),
                textcoords="offset points", xytext=(0, 12), ha="center", fontsize=9)
    ax.annotate(f"Low ({low_year})",
                (low_year, total_per_year.min()),
                textcoords="offset points", xytext=(0, -16), ha="center", fontsize=9)

    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "02_line_crime_trend.png"), dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. SCATTER PLOT  -  Burglaries vs. Auto thefts (one point per year)
# ---------------------------------------------------------------------------
def make_scatter_plot():
    fig, ax = plt.subplots(figsize=(10, 6))
    sc = ax.scatter(burglaries.values, auto_thefts.values,
                    c=years, cmap="viridis", s=90, edgecolor="black", zorder=3)

    # label each point with its year
    for x, y, yr in zip(burglaries.values, auto_thefts.values, years):
        ax.annotate(str(yr), (x, y), textcoords="offset points",
                    xytext=(6, 4), fontsize=8)

    corr = burglaries.corr(auto_thefts)
    ax.set_title(f"Burglaries vs. Auto Thefts in Denver  (r = {corr:.2f})",
                 fontsize=15, fontweight="bold")
    ax.set_xlabel("Burglaries (per year)")
    ax.set_ylabel("Auto Thefts (per year)")

    cbar = fig.colorbar(sc, ax=ax)
    cbar.set_label("Year")

    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "03_scatter_burglary_auto.png"), dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    make_bar_plot()
    make_line_plot()
    make_scatter_plot()
    print("Saved: 01_bar_crime_by_type.png, 02_line_crime_trend.png, 03_scatter_burglary_auto.png")
