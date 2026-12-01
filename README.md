# Cameroon Solar Scheduler

A Python simulation and workload-scheduling engine that shifts flexible computing jobs to peak solar hours, minimizing diesel generator runtime and battery depletion at a rural off-grid microgrid in Maroua, Cameroon.

## Key Results (365-Day Simulation)
Evaluated across 8,760 hours of 2025 NASA POWER solar irradiance data for Maroua (`10.59° N, 14.32° E`), shifting deferrable workloads cuts diesel generator runtime by 78–85%:

| Scheduling Strategy | Annual Generator Runtime | Reduction vs. Baseline |
| :--- | :--- | :--- |
| **Dumb Baseline (`dumb_scheduler`)** | 1,043 hrs | — |
| **Smart Scheduler: Yesterday's Forecast** | 232 hrs | **-77.8%** |
| **Smart Scheduler: Perfect Foresight** | 154 hrs | **-85.2%** |

* **Forecast Resilience:** Planning blind using yesterday's solar curve still cuts generator runtime by 77.8%, retaining most of the theoretical gain (vs. 85.2% with perfect foresight). Simple persistence forecasting goes a long way in high-irradiance Sahelian climates, though the 7.4-point gap shows better forecasts would still pay off.

![Annual Diesel Generator Runtime](results/annual_generator.png)

![Battery State of Charge Over 48 Hours](results/battery_48h.png)

---

## Why I Built This (Context & Motivation)
Communities in northern Cameroon face a sharp energy paradox: hydroelectric dams run low during the long dry season, which causes frequent load shedding. This is all while the region receives some of the highest solar irradiance in Central Africa. 

In rural towns, Multipurpose Community Telecentres (established by Cameroon's Ministry of Posts and Telecommunications) act as vital digital hubs where local clinics upload patient records, small businesses operate, and residents access e-government services. Because these facilities run on tight budgets with limited battery capacity, running heavy data backups or batch jobs at the wrong time forces reliance on expensive, polluting diesel backup generators.

Inspired by hyperscale carbon-aware computing (such as Google and Microsoft shifting flexible data center workloads to match grid renewable peaks), this project brings workload-shifting algorithms down to the microgrid edge.

---

## How It Works
* **Environment Model (`simulate_day`):** Models hourly solar generation (using NASA POWER irradiance data for Maroua: `10.59° N, 14.32° E`), battery state-of-charge limits, critical baseline loads, and diesel generator fallback.
* **Baseline Scheduler (`dumb_scheduler`):** Executes all flexible tasks as soon as they arrive (midnight), draining the battery overnight and triggering generator usage.
* **Solar-Aware Scheduler (`smart_scheduler`):** Evaluates candidate start hours across a 24-hour window, starting from the battery's actual state of charge, to align deferrable tasks (e.g., server backups, record syncing) with peak solar generation.
* **Real-World Uncertainty:** Tests schedule robustness by planning against yesterday's solar curve and evaluating performance against today's actual weather.

---

## How to Run
1. **Clone the repository**
   ```bash
   git clone https://github.com/dreenasanj/cameroon-solar-scheduler.git
   cd cameroon-solar-scheduler
   ```

2. **Install dependencies**
   ```bash
   pip3 install matplotlib
   ```

3. **Run the 365-day simulation**
   ```bash
   python3 main.py
   ```

4. **Generate the results charts**
   ```bash
   python3 make_charts.py
   ```

   Charts are saved automatically to `results/annual_generator.png` and `results/battery_48h.png`.

---

## Moving Forward
This v1 prototype establishes the core energy simulation and greedy deadline-aware scheduler. As I continue expanding the project, planned additions include:

- **Global Optimization:** Replacing the greedy deadline-sorted search with a mixed-integer linear programming (MILP) solver (using `PuLP` or `OR-Tools`) to compare global optimality against fast heuristic scheduling.
- **Grid-Tied Load-Shedding Mode:** Incorporating published northern Cameroon utility rationing timetables alongside solar irradiance so the scheduler optimizes around both solar peaks and scheduled grid blackouts.
- **Dynamic Job Arrivals & Rolling Horizon:** Introducing stochastic daytime job arrivals and hourly replanning (model predictive control) rather than static 24-hour batch schedules.
- **Sensitivity & Component Modelling:** Integrating `pvlib` panel/inverter temperature derating and running sensitivity sweeps across battery sizes and seasonal dry vs. rainy workloads.
