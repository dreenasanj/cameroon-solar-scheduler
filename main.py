import csv
from simulator import job_list, simulate_day
from schedulers import dumb_scheduler, smart_scheduler

# Modelling Assumptions
CSV_FILENAME = "POWER_Point_Hourly_20250101_20251231_010d59N_014d32E_LST.csv"  
PANEL_AREA_M2 = 30.0
SYSTEM_EFFICIENCY = 0.16  #20% panel efficiency * 0.80 inverter/wiring derate

def load_solar_days(filename):
    hourly_kw = []
    with open(filename, "r", newline="") as f:
        # Skip everything down to -END HEADER-
        for line in f:
            if line.strip() == "-END HEADER-":
                break

        reader = csv.DictReader(f)
        for row in reader:
            irradiance = float(row["ALLSKY_SFC_SW_DWN"])
            if irradiance < 0:  # Handle NASA POWER -999 missing flag
                irradiance = 0.0
            kw = (irradiance / 1000.0) * PANEL_AREA_M2 * SYSTEM_EFFICIENCY
            hourly_kw.append(kw)

    # Slice flat list of 8,760 hours into 365 lists of 24 hours
    days = [hourly_kw[i : i + 24] for i in range(0, len(hourly_kw), 24)]
    return days

def run_simulation(days):
    # Run 365-Day Simulation (carrying battery state over from day to day)
    dumb_total_gen = 0
    smart_total_gen = 0
    forecast_total_gen = 0  # Plans using yesterday's solar, tested on today's actual solar

    dumb_batt = 10.0
    smart_batt = 10.0
    forecast_batt = 10.0

    for i, today_solar in enumerate(days):
        # 1. Dumb Baseline
        dumb_jobs = dumb_scheduler(job_list)
        g_dumb, dumb_batt = simulate_day(today_solar, dumb_jobs, start_battery=dumb_batt)
        dumb_total_gen += g_dumb

        # 2. Smart Scheduler (Perfect Foresight)
        smart_jobs = smart_scheduler(today_solar, job_list, start_battery=smart_batt)
        g_smart, smart_batt = simulate_day(today_solar, smart_jobs, start_battery=smart_batt)
        smart_total_gen += g_smart

        # 3. Smart Scheduler (Yesterday's Weather Forecast)
        yesterday_solar = days[i - 1] if i > 0 else today_solar
        forecast_jobs = smart_scheduler(yesterday_solar, job_list, start_battery=forecast_batt)
        g_fore, forecast_batt = simulate_day(today_solar, forecast_jobs, start_battery=forecast_batt)
        forecast_total_gen += g_fore

    return dumb_total_gen, smart_total_gen, forecast_total_gen

if __name__ == "__main__":
    days = load_solar_days(CSV_FILENAME)
    print(f"Loaded {len(days)} days of Maroua solar data.")

    dumb_total_gen, smart_total_gen, forecast_total_gen = run_simulation(days)

    reduction_pct = ((dumb_total_gen - smart_total_gen) / dumb_total_gen * 100) if dumb_total_gen > 0 else 0
    fore_reduction_pct = ((dumb_total_gen - forecast_total_gen) / dumb_total_gen * 100) if dumb_total_gen > 0 else 0

    print(f"\n--- 365-Day Maroua Results ---")
    print(f"Dumb Baseline Generator Hours:        {dumb_total_gen} hrs")
    print(f"Smart (Perfect Forecast) Gen Hours:   {smart_total_gen} hrs (-{reduction_pct:.1f}%)")
    print(f"Smart (Yesterday Forecast) Gen Hours: {forecast_total_gen} hrs (-{fore_reduction_pct:.1f}%)")
