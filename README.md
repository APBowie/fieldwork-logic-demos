# Fieldwork Logic — Decision Engine Demos

Sanitized frameworks and synthetic-data walkthroughs for **Fieldwork Logic** ([fieldworklogic.co](https://fieldworklogic.co)) — fractional audience intelligence and marketing science for lean brands and boutique agencies.

> **Data Notice:** All datasets, inputs, and sample outputs in this repository are **100% synthetic/dummy data**. No real client data, syndicated exports (MRI-Simmons, GWI), or proprietary production pipelines are included here.

---

## What's Inside (Core Frameworks)

### 1. Audience Valuation & Revenue Capture Audit
Ranks target audience segments by **monetizable yield and platform addressability** instead of raw population size ("Big Segment Bias").
- Pairs spatial/audience denominators with capped in-platform actionability yield.
- Outputs margin-protective **mCAC** and **Target CPA** guardrails before media dollars are allocated.

### 2. Local Store & Trade Area Allocation Engine 
Replaces flat regional budget splits with **trade-area demand sizing**.
- Uses 10-mile radius spatial catchment populations (U.S. Census ACS 18+) and local purchasing power parity (BEA RPP/LPP).
- Sets market-level budget caps and floors so smaller trade areas don't get oversaturated.

### 3. Campaign Portfolio Prioritization & Flighting 
Prioritizes multi-market event or campaign portfolios into clear strategic quadrants.
- Scores opportunities on active buyer intent and opportunity sizing.
- Outputs a 3-tier allocation model (**Growth / Core / Defensive**) and a T-minus flighting calendar.

---

## Live Walkthrough: Event / Portfolio Prioritization Matrix (EOS)

A runnable, synthetic demo of Framework #3 using `eos_sample_input.csv` and `eos_scoring_demo.py`:
- **X-Score (Market Scale):** `0.50 × (Scaled Demand / Median)` + `0.50 × (Attendance / Median)`
- **Y-Score (Commercial Yield):** `0.60 × (Revenue / Median)` + `0.40 × Efficiency Multiplier`
  - Efficiency Multiplier = `Median CPA / Event CPA` (clamped between `0.50` and `1.50`; defaults to `1.00` when CPA is missing)
- **Quadrant Assignment:** Q1 Leaders, Q2 High-Yield Specialists, Q3 Challengers, Q4 Defensive Maintenance
- **Budget Allocation:** Proportional share of `Composite EOS (X × Y)` applied to the total budget pool.

### How to run
```bash
python3 eos_scoring_demo.py
```

---

## Tech Stack
Lightweight, transparent, and reproducible — built with standard data libraries and direct API connectors (Meta Marketing API, Google Ads API, U.S. Census, BEA):
- `pandas`
- `numpy`
- `requests`
- `openpyxl`

---

## Contact
Interested in running one of these engines on your own data?
- **Web:** [fieldworklogic.co](https://fieldworklogic.co)
- **Email:** hello@fieldworklogic.co
