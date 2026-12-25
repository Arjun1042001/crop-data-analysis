import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Crop Data Analysis - run by Mallikarjunarao Nadikudi
# Data: sample crop production data, US states, 2016-2025

df = pd.read_csv("data/crop_yield_data.csv")
print("Rows loaded:", len(df))
print(df.head())

# 1. Clean check
print("Missing values:\n", df.isnull().sum())

# 2. Average yield by crop
by_crop = df.groupby("Crop")["Yield_kg_per_ha"].mean().sort_values(ascending=False)
print("\nAverage yield by crop (kg/ha):\n", by_crop)

# 3. Average yield by state
by_state = df.groupby("State")["Yield_kg_per_ha"].mean().sort_values(ascending=False)
print("\nAverage yield by state (kg/ha):\n", by_state)

# 4. Corn yield trend by year
corn = df[df["Crop"] == "Corn"].groupby("Year")["Yield_kg_per_ha"].mean()
print("\nCorn yield trend:\n", corn)

# Chart 1 - yield by crop
by_crop.plot(kind="bar", color="#2e7d32")
plt.title("Average Yield by Crop (kg/ha)")
plt.ylabel("Yield kg/ha")
plt.tight_layout()
plt.savefig("chart_yield_by_crop.png")
plt.close()

# Chart 2 - yield by state
by_state.plot(kind="bar", color="#1565c0")
plt.title("Average Yield by State (kg/ha)")
plt.ylabel("Yield kg/ha")
plt.tight_layout()
plt.savefig("chart_yield_by_state.png")
plt.close()

# Chart 3 - corn trend line
corn.plot(kind="line", marker="o", color="#ef6c00")
plt.title("Corn Yield Trend 2016-2025 (kg/ha)")
plt.ylabel("Yield kg/ha")
plt.tight_layout()
plt.savefig("chart_corn_trend.png")
plt.close()

# 5. Rainfall vs yield finding
corn_only = df[df["Crop"] == "Corn"]
wet = corn_only[corn_only["Rainfall_mm"] >= 950]["Yield_kg_per_ha"].mean()
dry = corn_only[corn_only["Rainfall_mm"] < 800]["Yield_kg_per_ha"].mean()
print(f"\nCorn yield when rainfall >= 950mm: {wet:.0f} kg/ha")
print(f"Corn yield when rainfall < 800mm:  {dry:.0f} kg/ha")

# 6. Excel summary for sharing
with pd.ExcelWriter("crop_analysis_summary.xlsx") as xl:
    by_crop.to_excel(xl, sheet_name="Yield_by_Crop")
    by_state.to_excel(xl, sheet_name="Yield_by_State")
    corn.to_excel(xl, sheet_name="Corn_Trend")

print("\nDone: 3 charts + crop_analysis_summary.xlsx created")
