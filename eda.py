from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

root = Path(__file__).parent
images = root / "images"

csv_file = next((root / "Datasets").rglob("ev_2022_2026.csv"), None)
if csv_file is None:
    raise SystemExit("Put ev_2022_2026.csv inside the Datasets folder")
df = pd.read_csv(csv_file)

# Q4. How has India's EV share changed over the years?
yearly = df.groupby("year")[["ev", "total_registrations"]].sum()
share = yearly["ev"] / yearly["total_registrations"] * 100
share.index = [str(y) if y < 2026 else "2026 (part)" for y in share.index]
share.plot(kind="bar", title="India EV share (%)", rot=0)
plt.tight_layout()
plt.savefig(images / "ev_share_by_year.png")
plt.close()

# Q5. Which 10 states registered the most EVs in 2025?
top = df[df["year"] == 2025].nlargest(10, "ev")
top.plot(kind="barh", x="state", y="ev", title="Top 10 states by EVs, 2025", legend=False)
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(images / "top_states_2025.png")

print("Charts saved in", images)