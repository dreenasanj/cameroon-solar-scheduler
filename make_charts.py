import os
import matplotlib.pyplot as plt
from simulator import job_list, simulate_day, MIN_BATTERY_LEVEL_KWH
from schedulers import dumb_scheduler, smart_scheduler
from main import load_solar_days, run_simulation, CSV_FILENAME

os.makedirs("results", exist_ok=True)
days = load_solar_days(CSV_FILENAME)

# --- Chart 1: 48-Hour Battery Trajectory (e.g., mid-year rainy season days 200 & 201) ---
sample_days = days[200:202]
dumb_trace, smart_trace = [], []
b_dumb, b_smart = 10.0, 10.0

for day_solar in sample_days:
    _, b_dumb, hist_dumb = simulate_day(day_solar, dumb_scheduler(job_list), start_battery=b_dumb, return_history=True)
    _, b_smart, hist_smart = simulate_day(day_solar, smart_scheduler(day_solar, job_list, start_battery=b_smart), start_battery=b_smart, return_history=True)
    dumb_trace.extend(hist_dumb)
    smart_trace.extend(hist_smart)

plt.figure(figsize=(10, 4.5))
plt.plot(range(48), dumb_trace, label="Dumb Baseline (Midnight Start)", color="#d9534f", linewidth=2)
plt.plot(range(48), smart_trace, label="Solar-Aware Scheduler", color="#2ca02c", linewidth=2)
plt.axhline(MIN_BATTERY_LEVEL_KWH, color="black", linestyle="--", linewidth=1, label="Generator Trigger Floor (3.0 kWh)")
plt.title("Battery State of Charge Over 48 Hours — Maroua Microgrid")
plt.xlabel("Hour (0–47)")
plt.ylabel("Battery Energy (kWh)")
plt.ylim(0, 16.5)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("results/battery_48h.png", dpi=200)
plt.close()

# --- Chart 2: Annual Diesel Generator Runtime Comparison ---
labels = ["Dumb Baseline\n(Run Immediately)", "Smart Scheduler\n(Yesterday's Forecast)", "Smart Scheduler\n(Perfect Foresight)"]
dumb_total, smart_total, forecast_total = run_simulation(days)
values = [dumb_total, forecast_total, smart_total]
colors = ["#d9534f", "#f0ad4e", "#2ca02c"]

plt.figure(figsize=(8, 4.8))
bars = plt.bar(labels, values, color=colors, width=0.55)
plt.title("Annual Diesel Generator Runtime (365 Days — Maroua, Cameroon)")
plt.ylabel("Generator Runtime (Hours / Year)")
plt.ylim(0, max(values) * 1.15)

for bar, val in zip(bars, values):
    pct = "" if bar is bars[0] else f" (-{(dumb_total - val) / dumb_total * 100:.1f}%)"
    plt.text(bar.get_x() + bar.get_width() / 2, val + 25, f"{val} hrs{pct}", ha="center", fontweight="bold")

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("results/annual_generator.png", dpi=200)
plt.close()

print("Saved results/battery_48h.png and results/annual_generator.png!")