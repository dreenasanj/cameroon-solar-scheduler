# Cameroon Solar Scheduler

A Python simulation and workload-scheduling engine that shifts flexible computing jobs to peak solar hours, minimizing diesel generator runtime and battery depletion at a rural off-grid microgrid in Maroua, Cameroon.

## Key Results (365-Day Simulation)
(to be continued...)

---

## Why I Built This (Context & Motivation)
Communities in northern Cameroon face a sharp energy paradox: hydroelectric dams run low during the long dry season, which causes frequent load shedding. This is all while the region receives some of the highest solar irradiance in Central Africa. 

In rural towns, Multipurpose Community Telecentres (established by Cameroon's Ministry of Posts and Telecommunications) act as vital digital hubs where local clinics upload patient records, small businesses operate, and residents access e-government services. Because these facilities run on tight budgets with limited battery capacity, running heavy data backups or batch jobs at the wrong time forces reliance on expensive, polluting diesel backup generators.

Inspired by hyperscale carbon-aware computing (such as Google and Microsoft shifting flexible data center workloads to match grid renewable peaks), this project brings workload-shifting algorithms down to the microgrid edge.

---

## How It Works
* **Environment Model (`simulate_day`):** Models hourly solar generation (using NASA POWER irradiance data for Maroua: `10.59° N, 14.32° E`), battery state-of-charge limits, critical baseline loads, and diesel generator fallback.
* **Baseline Scheduler (`run_immediately`):** Executes all flexible tasks as soon as they arrive (midnight), draining the battery overnight and triggering generator usage.
* **Solar-Aware Scheduler (`smart_schedule`):** Evaluates candidate start hours across a 24-hour window to align deferrable tasks (e.g., server backups, record syncing) with peak solar generation.
* **Real-World Uncertainty:** Tests schedule robustness by planning against yesterday's solar curve and evaluating performance against today's actual weather.

---

## How to Run
(to be continued...)