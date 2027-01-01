import pandas as pd
import numpy as np

TOTAL_BUDGET = 500_000  # Example portfolio budget pool ($)

df = pd.read_csv("eos_sample_input.csv")

# 1. Scaled Search Demand
df["scaled_demand"] = df["topic_peak_vol"] * df["market_factor"]

# Portfolio medians (ignoring blanks/zeros)
med_demand = df["scaled_demand"].median()
med_att = df["hist_attendance"].replace(0, np.nan).median()
med_rev = df["hist_revenue"].replace(0, np.nan).median()
med_cpa = df["hist_cpa"].replace(0, np.nan).median()

# 2. Efficiency Multiplier (clamped [0.5, 1.5], neutral 1.0 if missing)
def calc_efficiency(cpa):
    if pd.isna(cpa) or cpa <= 0:
        return 1.0
    return float(min(1.5, max(0.5, med_cpa / cpa)))

df["eff_mult"] = df["hist_cpa"].apply(calc_efficiency)

# 3. X-Score (Market Scale) & Y-Score (Commercial Yield)
df["x_score"] = (
    0.50 * (df["scaled_demand"] / med_demand)
    + 0.50 * (df["hist_attendance"].fillna(med_att) / med_att)
)
df["y_score"] = (
    0.60 * (df["hist_revenue"].fillna(med_rev) / med_rev)
    + 0.40 * df["eff_mult"]
)

# 4. Quadrant Assignment
def assign_quadrant(row):
    if row["x_score"] >= 1.0 and row["y_score"] >= 1.0:
        return "Q1: Leaders (Flagship Growth)"
    if row["x_score"] < 1.0 and row["y_score"] >= 1.0:
        return "Q2: High-Yield Specialists"
    if row["x_score"] >= 1.0 and row["y_score"] < 1.0:
        return "Q3: Challengers"
    return "Q4: Defensive Maintenance"

df["quadrant"] = df.apply(assign_quadrant, axis=1)

# 5. Composite EOS & Budget Allocation
df["composite_eos"] = df["x_score"] * df["y_score"]
df["budget_share_pct"] = df["composite_eos"] / df["composite_eos"].sum()
df["allocated_budget"] = df["budget_share_pct"] * TOTAL_BUDGET

output_cols = [
    "event_name", "country", "x_score", "y_score",
    "quadrant", "composite_eos", "budget_share_pct", "allocated_budget"
]
result = df[output_cols].sort_values("composite_eos", ascending=False)
result.to_csv("eos_scored_output.csv", index=False)

print(result.to_string(index=False))
