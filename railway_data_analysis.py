import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Keep Railway_info.csv in the same folder as this Python file.
INPUT_FILE = "Railway_info.csv"
OUTPUT_DIR = Path("railway_analysis_outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(INPUT_FILE)

# -------------------- LEVEL 1: LOAD, INSPECT AND CLEAN --------------------
print("FIRST 10 ROWS")
print(df.head(10))
print("\\nDATA TYPES")
print(df.dtypes)
print("\\nMISSING VALUES")
print(df.isnull().sum())

print("\\nBASIC STATISTICS")
print("Total records:", len(df))
print("Unique train numbers:", df["Train_No"].nunique())
print("Unique source stations:", df["Source_Station_Name"].nunique())
print("Unique destination stations:", df["Destination_Station_Name"].nunique())

for col in ["Train_Name", "Source_Station_Name", "Destination_Station_Name"]:
    df[col] = df[col].astype("string").str.strip().str.upper()

# Remove rows missing essential values; fill missing train names if any.
essential = ["Train_No", "Source_Station_Name", "Destination_Station_Name", "days"]
df = df.dropna(subset=essential)
df["Train_Name"] = df["Train_Name"].fillna("UNKNOWN")
df["days"] = df["days"].astype("string").str.strip().str.title()

print("\\nMOST COMMON SOURCE STATIONS")
print(df["Source_Station_Name"].value_counts().head(10))
print("\\nMOST COMMON DESTINATION STATIONS")
print(df["Destination_Station_Name"].value_counts().head(10))

# Values ending in 'd' are preserved in the original days column.
# The suffix is removed only to group records under the weekday for analysis.
weekday_order = ["Monday", "Tuesday", "Wednesday", "Thursday",
                 "Friday", "Saturday", "Sunday"]
df["Operating_Day"] = df["days"].str.replace(r"d$", "", regex=True)
df["Operating_Day"] = pd.Categorical(
    df["Operating_Day"], categories=weekday_order, ordered=True
)

# -------------------- LEVEL 2: FILTER, GROUP AND ENRICH --------------------
saturday_trains = df[df["Operating_Day"] == "Saturday"].copy()
print("\\nSATURDAY TRAINS")
print(saturday_trains.head())

selected_station = "CST-MUMBAI"  # Change this to another station if required.
trains_from_station = df[
    df["Source_Station_Name"] == selected_station
].copy()
print(f"\\nTRAINS FROM {selected_station}: {len(trains_from_station)}")

source_summary = (
    df.groupby("Source_Station_Name", observed=True)
      .size().reset_index(name="Train_Count")
)
source_summary["Average_Records_Per_Weekday"] = source_summary["Train_Count"] / 7
source_summary = source_summary.sort_values("Train_Count", ascending=False)
source_summary.to_csv(OUTPUT_DIR / "trains_by_source_station.csv", index=False)

day_counts = df["Operating_Day"].value_counts().reindex(
    weekday_order, fill_value=0
)
day_summary = day_counts.rename_axis("Day").reset_index(name="Train_Records")
day_summary.to_csv(OUTPUT_DIR / "trains_by_day.csv", index=False)

df["Day_Category"] = df["days"].apply(
    lambda x: "Suffix-d schedule (verify meaning)"
    if str(x).endswith("d")
    else ("Weekend" if str(x) in ["Saturday", "Sunday"] else "Weekday")
)
df.to_csv(OUTPUT_DIR / "cleaned_railway_data.csv", index=False)

# -------------------- LEVEL 3 & 4: ANALYSIS AND VISUALIZATION --------------------
plt.figure(figsize=(10, 5))
day_counts.plot(kind="bar")
plt.title("Train Records by Operating Day")
plt.xlabel("Day")
plt.ylabel("Number of train records")
plt.xticks(rotation=35)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "trains_by_day.png", dpi=160)
plt.close()

plt.figure(figsize=(11, 6))
source_summary.head(15).sort_values("Train_Count").plot(
    x="Source_Station_Name", y="Train_Count", kind="barh", legend=False
)
plt.title("Top 15 Source Stations by Train Records")
plt.xlabel("Number of train records")
plt.ylabel("Source station")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_source_stations.png", dpi=160)
plt.close()

top_sources = df["Source_Station_Name"].value_counts().head(10).index
top_destinations = df["Destination_Station_Name"].value_counts().head(10).index
subset = df[df["Source_Station_Name"].isin(top_sources)]
route_table = pd.crosstab(
    subset["Source_Station_Name"], subset["Destination_Station_Name"]
)
route_table = route_table.reindex(
    columns=[x for x in top_destinations if x in route_table.columns],
    fill_value=0
)
plt.figure(figsize=(12, 7))
sns.heatmap(route_table, annot=True, fmt="d", cmap="Blues")
plt.title("Top Source Stations vs Top Destination Stations")
plt.xlabel("Destination station")
plt.ylabel("Source station")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "source_destination_heatmap.png", dpi=160)
plt.close()

print("\\nDAY-WISE DISTRIBUTION")
print(day_summary.to_string(index=False))
print("\\nTOP 10 SOURCE STATIONS")
print(source_summary.head(10).to_string(index=False))
print("\\nAnalysis complete. Check:", OUTPUT_DIR.resolve())
