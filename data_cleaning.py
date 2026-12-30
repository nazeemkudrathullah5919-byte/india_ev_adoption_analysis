from pathlib import Path
import pandas as pd

data = Path(__file__).parent / "Datasets"
frames = []

for year in range(2022, 2027):
    # The * also matches names such as vahan_state_fuel_26(partial).csv
    file = next((data / "raw").glob(f"vahan_state_fuel_{year % 100}*.csv"))
    with open(file, encoding="utf-8-sig") as f:
        first = f.readline().strip()
    # The report title and column names share the first line
    cols = first[first.index("State,"):].strip('"').split(",")
    df = pd.read_csv(file, skiprows=1, header=None, names=cols)
    df = df[df["State"] != "Total"].copy()
    df["ev"] = df["PURE EV"] + df["ELECTRIC(BOV)"]
    df["year"] = year
    frames.append(df[["year", "State", "ev", "Total"]])

result = pd.concat(frames, ignore_index=True)
result.columns = ["year", "state", "ev", "total_registrations"]
result["ev_share"] = (result["ev"] / result["total_registrations"] * 100).round(2)
result.to_csv(data / "cleaned" / "ev_2022_2026.csv", index=False)
print("Saved", len(result), "rows")