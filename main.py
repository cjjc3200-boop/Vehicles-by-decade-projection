#!/usr/bin/env python3
"""Chart vehicle counts by decade and project to 2050.

Fits a straight-line trend to the decade values (least squares by hand),
prints the trend and projections, and saves a bar chart as vehicles.png.
Projected decades are marked with an asterisk.

Usage:
    pip install matplotlib
    python main.py

Reads: data/vehicles.csv
Columns: decade, vehicles_millions, source

Source data: FHWA Highway Statistics / Bureau of Transportation Statistics.
"""

import csv
import os
import sys

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "vehicles.csv"
)
CHART_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "charts", "vehicles.png"
)
PROJECT_TO = 2050


def load_data(path):
    """Return a sorted list of (decade_year, millions) tuples."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Add rows to it and run again. See README.md for the format.")
        return []
    points = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            try:
                decade = int(row["decade"])
                count = float(row["vehicles_millions"])
            except (KeyError, TypeError, ValueError):
                continue
            points.append((decade, count))
    points.sort(key=lambda p: p[0])
    return points


def least_squares(points):
    """Return (slope, intercept) for points as (year, value), or None."""
    n = len(points)
    if n < 2:
        return None
    sum_x = sum(p[0] for p in points)
    sum_y = sum(p[1] for p in points)
    sum_xy = sum(p[0] * p[1] for p in points)
    sum_xx = sum(p[0] * p[0] for p in points)
    denom = n * sum_xx - sum_x * sum_x
    if denom == 0:
        return None
    slope = (n * sum_xy - sum_x * sum_y) / denom
    intercept = (sum_y - slope * sum_x) / n
    return slope, intercept


def main():
    points = load_data(DATA_FILE)
    if not points:
        print("No vehicle data to chart. The file is empty or unreadable.")
        return 0

    fit = least_squares(points)
    if fit is None:
        print("Need at least 2 data rows to fit a trend. Found %d." % len(points))
        return 0
    slope, intercept = fit

    first_year = points[0][0]
    last_year = points[-1][0]
    proj_years = list(range(last_year + 10, PROJECT_TO + 1, 10))
    if not proj_years:
        proj_years = [PROJECT_TO]

    print("Vehicles by Decade -- Projection to %d" % PROJECT_TO)
    print("-" * 48)
    print("Data points: %d (%d-%d)" % (len(points), first_year, last_year))
    print("Trend: %+.3f million vehicles per year" % slope)
    print("Fitted line: vehicles = %.4f * year + %.1f" % (slope, intercept))
    print("\nProjected decades:")
    for year in proj_years:
        print("  %d*: %.1f million" % (year, slope * year + intercept))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib not installed -- skipping chart.")
        print("Install it with: pip install matplotlib")
        return 0

    labels, values, colors = [], [], []
    for year, count in points:
        labels.append(str(year))
        values.append(count)
        colors.append("#14110f")
    for year in proj_years:
        labels.append("%d*" % year)
        values.append(slope * year + intercept)
        colors.append("#c1440e")

    plt.figure(figsize=(11, 6.5))
    plt.bar(range(len(values)), values, color=colors)
    plt.xticks(range(len(values)), labels, rotation=45, ha="right")
    plt.title("Vehicles by Decade (millions), Projected to %d" % PROJECT_TO)
    plt.xlabel("Decade   (* = projected)")
    plt.ylabel("Vehicles (millions)")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("\nChart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
