from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "air_quality_log.csv"
PROCESSED = ROOT / "data" / "processed"
PLOTS = ROOT / "plots"

PROCESSED.mkdir(exist_ok=True)
PLOTS.mkdir(exist_ok=True)

df = pd.read_csv(RAW)
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp").reset_index(drop=True)

# A gap greater than 60 seconds starts a new logging session.
gap_seconds = df["timestamp"].diff().dt.total_seconds()
df["session"] = (gap_seconds.fillna(0) > 60).cumsum() + 1

summary = df[["gas_raw", "dust_raw", "dust_voltage"]].agg(
    ["count", "mean", "min", "max", "std"]
).T
summary.to_csv(PROCESSED / "summary_stats.csv")

session_summary = []
for session_id, group in df.groupby("session"):
    duration = (group["timestamp"].max() - group["timestamp"].min()).total_seconds()
    session_summary.append({
        "session": session_id,
        "samples": len(group),
        "start": group["timestamp"].min(),
        "end": group["timestamp"].max(),
        "duration_minutes": duration / 60,
        "mean_interval_seconds": group["timestamp"].diff().dt.total_seconds().dropna().mean(),
        "gas_mean": group["gas_raw"].mean(),
        "dust_mean": group["dust_raw"].mean(),
        "dust_voltage_mean": group["dust_voltage"].mean(),
    })

pd.DataFrame(session_summary).to_csv(
    PROCESSED / "session_summary.csv", index=False
)

main_session_id = df.groupby("session").size().idxmax()
main = df[df["session"] == main_session_id].copy()
main.to_csv(PROCESSED / "main_session.csv", index=False)

plt.figure(figsize=(11, 5))
plt.plot(main["timestamp"], main["gas_raw"])
plt.title("Gas Sensor Response Over Time — Main Logging Session")
plt.xlabel("Time")
plt.ylabel("Raw ADC value")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(PLOTS / "gas_over_time.png", dpi=180)
plt.close()

plt.figure(figsize=(11, 5))
plt.plot(main["timestamp"], main["dust_raw"])
plt.title("Dust Sensor Response Over Time — Main Logging Session")
plt.xlabel("Time")
plt.ylabel("Raw ADC value")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(PLOTS / "dust_over_time.png", dpi=180)
plt.close()

plt.figure(figsize=(7, 5))
plt.scatter(main["gas_raw"], main["dust_raw"], s=10, alpha=0.6)
plt.title("Gas vs. Dust Sensor Response")
plt.xlabel("Gas raw ADC value")
plt.ylabel("Dust raw ADC value")
plt.tight_layout()
plt.savefig(PLOTS / "gas_vs_dust.png", dpi=180)
plt.close()

print(summary)
print("\nMain session:", main_session_id)
print("Samples:", len(main))
