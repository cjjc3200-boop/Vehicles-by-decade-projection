# Vehicles by Decade Projection

Charts registered US vehicles by decade and projects forward to **2050**.

![Vehicles by decade, projected to 2050](charts/vehicles.png)

## What it shows

The US fleet grew from **189 million vehicles in 1990 to 276 million in 2020** — about **+2.8 million vehicles a year**, and roughly **+46%** over three decades. Extended at that rate, the fleet reaches about **302 million by 2030** and **359 million by 2050**. Projected decades are marked with an **asterisk** so observed and projected bars are never confused.

> **This is a baseline, not a forecast.** A straight line through history ignores recessions, fuel prices, policy, population shifts, and new technology. It shows the *direction* of the trend, not what will happen.

## How it works

1. Reads vehicle counts (millions) per decade from `data/vehicles.csv`.
2. Fits a straight line with a hand-written least-squares calculation.
3. Prints the trend and projected values for each decade through 2050.
4. Saves `charts/vehicles.png` as a bar chart, projected bars in a contrasting colour and labelled with `*`.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency.

## Data source

The counts come from the **Federal Highway Administration (FHWA)**, *Our Nation's Highways* — [fhwa.dot.gov](https://www.fhwa.dot.gov/policyinformation/pubs/our_nations_highways_2026/vehicles.cfm). FHWA reports **298 million registered motor vehicles in 2024**. The Bureau of Transportation Statistics (BTS) publishes related series at [bts.gov](https://www.bts.gov/).

## File format

`data/vehicles.csv`:

```
decade,vehicles_millions,source
```

## Files

```
Vehicles-by-decade-projection/
├── README.md
├── main.py
├── charts/
│   └── vehicles.png
└── data/
    └── vehicles.csv
```
