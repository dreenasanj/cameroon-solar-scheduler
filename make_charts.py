import os
import matplotlib.pyplot as plt
from simulator import job_list, simulate_day, MIN_BATTERY_LEVEL_KWH
from schedulers import dumb_scheduler, smart_scheduler
from main import load_solar_days, run_simulation, CSV_FILENAME

os.makedirs("results", exist_ok=True)  # creates the results folder without an error if one already exists
days = load_solar_days(CSV_FILENAME)

# Chart 1: The Battery Energy Level Over 48 Hours
sample_days = days[0:2]
dumb_trace, smart_trace = [], []    # lists will collect the hourly values
b_dumb, b_smart = 10.0, 10.0

for day_solar in sample_days:
    # simulate_day now returns the 3rd value of the hourly levels becuase return_history=True 
    _, b_dumb, hist_dumb = simulate_day(day_solar, dumb_scheduler(job_list), start_battery=b_dumb, return_history=True)    # _ dismisses generator_hours as this chart only needs baterry levels
    _, b_smart, hist_smart = simulate_day(day_solar, smart_scheduler(day_solar, job_list, start_battery=b_smart), start_battery=b_smart, return_history=True)
    
    # extend instead of append joins the two 24-hour lists into one list, instead of giving 2 lists
    dumb_trace.extend(hist_dumb)
    smart_trace.extend(hist_smart)

plt.figure(figsize=(10, 4.5))
plt.plot(range(48), dumb_trace, label="Baseline Scheduler", color="#d9534f", linewidth=2)
plt.plot(range(48), smart_trace, label="Solar-Aware Scheduler", color="#2ca02c", linewidth=2)
plt.axhline(MIN_BATTERY_LEVEL_KWH, color="black", linestyle="--", linewidth=1, label="Minimum Battery Level")
plt.title("Battery Energy Level Over 48 Hours in Simulated Maroua Microgrid")
plt.xlabel("Hour (0 - 47)")
plt.ylabel("Battery Energy (kWh)")
plt.ylim(0, 16.5)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("results/battery_48h.png", dpi=200)
plt.close()

# Chart 2: Annual Diesel Generator Runtime Comparison
labels = ["Baseline Scheduler\n(Run Immediately)", "Solar-Aware Scheduler\n(Yesterday's Forecast)", "Solar-Aware Scheduler\n(Perfect Foresight)"]
dumb_total, smart_total, forecast_total = run_simulation(days)      
values = [dumb_total, forecast_total, smart_total]  #different order to the run_simulation return to match the labels and colours
colors = ["#d9534f", "#f0ad4e", "#2ca02c"]

plt.figure(figsize=(8, 4.8))
bars = plt.bar(labels, values, color=colors, width=0.55)
plt.title("Annual Diesel Generator Runtime in Simulated Maroua Microgrid")
plt.ylabel("Generator Runtime (Hours)")
plt.ylim(0, max(values) * 1.15)

for bar, val in zip(bars, values):
    pct = "" if bar is bars[0] else f" (-{(dumb_total - val) / dumb_total * 100:.1f}%)"     # calculating percentage difference from dumb scheduler
    plt.text(bar.get_x() + bar.get_width() / 2, val + 25, f"{val} hrs{pct}", ha="center", fontweight="bold")     

plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("results/annual_generator.png", dpi=200)
plt.close()

print("Saved results/battery_48h.png and results/annual_generator.png!")