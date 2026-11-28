# Vehicles by Decade Projection

A Python script that charts vehicle counts by decade and projects forward to **2050**.

## How it works

1. Reads vehicle counts (in millions) per decade from `data/vehicles.csv`.
2. Fits a straight line through the decade points with a hand-written least-squares calculation.
3. Prints the fitted trend and projected values for decades through 2050.
4. Saves a **bar chart** as `vehicles.png`, with projected decades marked with an **asterisk (`*`)** so observed and projected bars are never confused.

Each row's `decade` is treated as the year the count represents — e.g. a row `2020, 282.0` is the count for 2020.

> **This is a baseline, not a forecast.** A straight line through history ignores recessions, fuel prices, policy, population shifts, and new technology. It shows the *direction* of the trend, not what will happen.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency. Saves `vehicles.png`.

## Where to get data

**Vehicle registrations / counts are published by the U.S. Department of Transportation:**

- **FHWA Highway Statistics** — [fhwa.dot.gov/policyinformation/statistics.cfm](https://www.fhwa.dot.gov/policyinformation/statistics.cfm) → series on registered vehicles.
- **Bureau of Transportation Statistics (BTS)** — [bts.gov](https://www.bts.gov/) → transportation statistics.

Take one count per decade, convert to **millions**, and cite the source in each row.

## File format

`data/vehicles.csv` — with this header:

```
decade,vehicles_millions,source
```

Example row:

```
2020,282.0,FHWA Highway Statistics
```

## Files

```
Vehicles-by-decade-projection/
├── README.md
├── main.py
└── data/
    └── vehicles.csv
```

Running the script produces `vehicles.png` in the project folder.
