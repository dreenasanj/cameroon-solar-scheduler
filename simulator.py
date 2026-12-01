#  Setting up the simulator
#  1. Constants for the simulator

BASE_LOAD_KW = 0.5  # Base load in kilowatts
BATTERY_CAPACITY_KWH = 15.0  # Battery capacity in kilowatt-hours
MIN_BATTERY_LEVEL_KWH = 3.0  # Minimum battery level; below this, diesel generator kicks in

# 2. Fake 24-hour solar generation (kW produced at each hour 0 to 23)
solar_kw = [
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0,   # Hours 0-5 (Night)
    0.5, 1.5, 2.5, 3.5, 4.2, 4.5,   # Hours 6-11 (Morning -> Noon)
    4.5, 4.2, 3.5, 2.5, 1.2, 0.2,   # Hours 12-17 (Afternoon -> Sunset)
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0    # Hours 18-23 (Night)
]

# 3. Our 4 Telecentre Jobs
job_list = [
    {"name": "live_portal",      "power": 0.5, "duration": 9, "deadline": 17, "can_wait": False, "start_hour": 8},
    {"name": "health_data_sync", "power": 1.2, "duration": 1, "deadline": 18, "can_wait": True,  "start_hour": 0},
    {"name": "cloud_backup",     "power": 1.5, "duration": 2, "deadline": 24, "can_wait": True,  "start_hour": 0},
    {"name": "os_updates",       "power": 1.0, "duration": 2, "deadline": 24, "can_wait": True,  "start_hour": 0},
]

# 4. Simulate day function
def simulate_day(solar, jobs, start_battery=10.0, return_history=False):
    battery_kwh = start_battery
    generator_hours = 0
    battery_history = []

    for hour in range(24):
        total_load_kw = BASE_LOAD_KW 

        for job in jobs:
            if hour >= job["start_hour"] and hour < job["start_hour"] + job["duration"]:
                total_load_kw = total_load_kw + job["power"]

        net_power_kw = solar[hour] - total_load_kw
        battery_kwh = min(BATTERY_CAPACITY_KWH, battery_kwh + net_power_kw)

        if battery_kwh < MIN_BATTERY_LEVEL_KWH:
            generator_hours = generator_hours + 1
            battery_kwh = MIN_BATTERY_LEVEL_KWH

        battery_history.append(battery_kwh)

    if return_history:
        return generator_hours, battery_kwh, battery_history
    return generator_hours, battery_kwh

if __name__ == "__main__":
    print(simulate_day(solar_kw, job_list))