# Cameroon Solar Scheduler

Cameroon Solar Scheduler is a Python simulation of a small solar-powered telecentre in Maroua, Cameroon's Far North. In this telecentre, the sun powers the jobs that need to take place. Spare solar energy charges the battery, which is used when jobs need to take place at night or in the early morning, when there is no solar power. When there's no sun and the battery is at its minimum, the only way the telecentre can keep jobs running is a diesel generator. Generators burn expensive fuel, and burning fossil fuels pollutes the air and harms people's health. Cameroon Solar Scheduler cuts down on this by moving flexible jobs to sunny hours, so they run on solar power and the battery is saved for the night.

## Results across a 365-day simulation
I ran the simulation on every hour of 2025, using the NASA POWER solar irradiance data for Maroua (`10.59° N, 14.32° E`). Smartly arranging flexible jobs cuts diesel generator runtime by 78–85%:

| Scheduling Strategy | Annual Generator Runtime | Reduction vs. Baseline |
| :--- | :--- | :--- |
| **Baseline Scheduler (`dumb_scheduler`)** | 1,043 hrs | — |
| **Smart Scheduler: Yesterday's Forecast** | 232 hrs | **-77.8%** |
| **Smart Scheduler: Perfect Foresight** | 154 hrs | **-85.2%** |

**But what if we don't know tomorrow's weather?** Using yesterday's solar curve still cuts generator runtime by 77.8%, which is not far off the 85.2% it gets with perfect foresight. Using yesterday's weather as the forecast is called persistence forecasting, which is useful in sunny climates like Maroua, as most days look like the day before.

![Annual Diesel Generator Runtime](results/annual_generator.png)

This shows the full annual cost, not a hand-picked period.

![Battery State of Charge Over 48 Hours](results/battery_48h.png)

This graph shows how the baseline scheduler drains the battery overnight and hits the generator floor, while the solar-aware scheduler moves jobs to avoid the generator. It also shows the model carrying the battery over from one day to the next.

#### Why 1-2 Jan?
These days are in the dry season, when Maroua gets almost no rain and the sun is reliable, so they show a typical day for most of the year. On cloudier rainy-season days, both schedulers can struggle, which is why the annual graph matters more.

---

## How does it work?
The simulation steps through a day one hour at a time. Each hour, the solar panels produce power based on real NASA sunlight data for Maroua, the telecentre's jobs use some of it, and anything left over charges the battery. If the battery drops to its 3 kWh minimum, the diesel generator turns on. This is `simulate_day` in `simulator.py`.

#### The jobs
The power and duration of each job are my own estimates, not measurements from a real telecentre.

| Job | When | Why |
| :--- | :--- | :--- |
| Live portal | Fixed, 8am–5pm | The public internet service, so it has to run during opening hours |
| Health data sync | Flexible, done by 6pm | A clinic uploading the day's patient records |
| Cloud backup | Flexible, done by midnight | Backs up the centre's data |
| OS updates | Flexible, done by midnight | Keeps the computers secure |

#### Other assumptions
These are my estimates for a small telecentre too, so the results would change with different values.

| Assumption | Value | Why |
| :--- | :--- | :--- |
| Solar panel area | 30 m² | A modest rooftop setup for a small telecentre |
| System efficiency | 16% | 20% panels (normal for modern panels) × 80% after inverter and wiring losses |
| Battery capacity | 15 kWh | Enough to carry the base load through the night |
| Battery minimum | 3 kWh | Keeps a reserve so the battery never runs completely flat; below this the generator turns on |
| Base load | 0.5 kW | Things that are always on, like the router and lights |
| Starting battery | 10 kWh | The battery level on 1 January |


I compared two ways of scheduling the jobs:

* The dumb scheduler (`dumb_scheduler`) starts every flexible job at midnight, which is what happens if you just run things whenever they arrive. With no sun, they drain the battery overnight and the generator kicks in.
* The smart scheduler (`smart_scheduler`) tries every possible start hour for each flexible job, simulates the whole day each time, and picks the hour that uses the generator least. It starts from the battery's real charge level, so it knows if the night is going to be tight.

---

## Why did I build this?
Cameroon's Far North gets some of the strongest sunshine in Central Africa, yet power cuts are common there, especially in the long dry season when the hydroelectric dams that supply the region run low.

In rural towns, Multipurpose Community Telecentres, set up by Cameroon's Ministry of Posts and Telecommunications, are often where people get online. 

Globally, around 655 million people still have no electricity at all, and 563 million of them live in sub-Saharan Africa ([IEA, 2026](https://www.iea.org/news/655-million-people-still-living-without-electricity-underscore-urgent-need-to-deliver-on-universal-energy-access-target)). And in rural Cameroon, which is abundant in renewable potential, only about a quarter have access to electricity ([World Bank, 2025](https://www.worldbank.org/en/news/feature/2025/01/16/cameroon-journey-toward-affordable-reliable-and-universal-electricity-access-for-all)). Growing up in the UK where electricty is an assumed part of everyday life, it is often understated how much comes with this power. 

### What do people miss without reliable power?
It isn't just about phones and social media.

#### Health
Close to a billion people are served by health facilities with no or unreliable electricity ([WHO, 2026](https://www.who.int/news-room/fact-sheets/detail/electricity-in-health-care-facilities)). This means no fridges for vaccines, no lights for night-time births and no way to back up patient records. 

#### Education
In 2022, less than a third of primary schools and half of secondary schools in sub-Saharan Africa had electricity ([UN SDG Report, 2024](https://unstats.un.org/sdgs/report/2024/goal-04/)). Students can't get online to research, take courses or apply for opportunities. But it goes beyond school. Without access to information, it's harder to check what you're told, understand your rights, or take part in decisions that affect your community. Education and information are how people hold power to account.

#### Jobs and the economy
Businesses in sub-Saharan Africa lose about 14 hours of power a month, and more than half rely on their own generators ([World Bank, 2025](https://documents1.worldbank.org/curated/en/099859206252515733/pdf/IDU-3c6e1629-8a38-4e33-8229-59a9ba43209b.pdf)). Unreliable power has been estimated to cost the region up to 2.1% of GDP ([Cole et al., 2018](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/48973886/JDE_ACCEPTED_MS.pdf)). Fewer businesses can start, and the ones that do earn less.

### Two problems, one answer

We often treat energy access and clean energy as separate problems: first get people connected, then worry about the climate. For Cameroon's Far North, that order doesn't work, because climate change is already here.

About two million people in Cameroon live in drought-affected areas, and in the Far North, droughts have pushed food insecurity to alarming levels and wiped out livelihoods ([World Bank, 2022](https://www.worldbank.org/en/news/feature/2022/11/04/towards-a-people-centered-green-and-resilient-cameroon)). Then, in 2024, the opposite happened: floods in the Far North affected around 450,000 people and damaged or destroyed tens of thousands of homes ([UNICEF, 2025](https://www.unicef.org/media/167366/file/Cameroon-Humanitarian-Flash-Update-No.7-(Floods-Far%20North)-31-January-2025.pdf.pdf)). Without action, the World Bank estimates climate change could cost Cameroon 4 to 10% of its GDP by 2050 ([World Bank, Cameroon Country Climate and Development Report, 2022](https://openknowledge.worldbank.org/server/api/core/bitstreams/9deeaf4b-a936-5e56-9397-21780f1d764d/content)).

And this is a region that did almost nothing to cause it. All of Africa produces less than 10% of global emissions ([WMO, 2023](https://wmo.int/news/media-centre/africa-suffers-disproportionately-from-climate-change)). Powering it with diesel would mean the communities hit hardest by climate change paying, every day, for fuel that makes it worse. In sub-Saharan Africa, backup generators already emit CO₂ equal to nearly 20% of the region's vehicle emissions ([IFC, 2020](https://www.ifc.org/en/pressroom/2019/new-ifc-study-details-environmental-economic-health-costs-of-fossil-fuel-generators)).

That's why I love this idea. The same sunshine that makes the Far North so hot is the answer. Every job moved to a sunny hour is fuel that isn't bought, smoke that isn't breathed, and carbon that isn't added to a climate already hurting Maroua. Cheaper and cleaner at the same time, just by changing when things run. Getting people connected and protecting the planet aren't two separate goals. Here, they're the same one.

The idea came from big tech. Google shifts flexible work in its data centres, like processing videos, to times of day when more of the electricity on the grid comes from renewables. I wanted to see if that same trick could work somewhere much smaller: one solar-powered telecentre in Maroua.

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
I hope to keep expanding this project. These are some things I would like to add to make my model more relaistic:

* A proper optimiser. My scheduler places jobs one at a time and never goes back, so it might miss a better combination. I'd like to compare it against a solver that finds the best possible schedule (using a library like PuLP).
* Power cuts from the grid. The Far North has frequent power cuts for power rationing. I'd like to add real outage timetables, so the scheduler plans around both the sun and the cuts.
* Jobs that arrive during the day. Right now every job is known at midnight. In reality, new jobs come in all day, so the scheduler should replan every hour.
* More realistic panels. Solar panels lose efficiency when they get hot, and Maroua gets very hot. I'd like to model that (with pvlib) and test different battery sizes.
