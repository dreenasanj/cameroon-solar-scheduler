# constants for the simulator

BASE_LOAD_KW = 0.5  
BATTERY_CAPACITY_KWH = 15.0  
MIN_BATTERY_LEVEL_KWH = 3.0  # below the minimum battery level, the diesel generator kicks in

# fake 24-hour solar generation
solar_kw = [
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0,   # hours 0-5 (night)
    0.5, 1.5, 2.5, 3.5, 4.2, 4.5,   # hours 6-11 (morning to noon)
    4.5, 4.2, 3.5, 2.5, 1.2, 0.2,   # hours 12-17 (afternoon to sunset)
    0.0, 0.0, 0.0, 0.0, 0.0, 0.0    # hours 18-23 (night)
]

# my chosen 4 telecentre jobs
job_list = [
    {"name": "live_portal",      "power": 0.5, "duration": 9, "deadline": 17, "can_wait": False, "start_hour": 8},
    {"name": "health_data_sync", "power": 1.2, "duration": 1, "deadline": 18, "can_wait": True,  "start_hour": 0},
    {"name": "cloud_backup",     "power": 1.5, "duration": 2, "deadline": 24, "can_wait": True,  "start_hour": 0},
    {"name": "os_updates",       "power": 1.0, "duration": 2, "deadline": 24, "can_wait": True,  "start_hour": 0},
]

def simulate_day(solar, jobs, start_battery=10.0, return_history=False):
    battery_kwh = start_battery
    generator_hours = 0
    battery_history = []

    for hour in range(24):
        total_load_kw = BASE_LOAD_KW     # total load starts off as just the base load

        # if the hour is within the range of times the job is running, add the power to total_load_kw
        for job in jobs:
            if hour >= job["start_hour"] and hour < job["start_hour"] + job["duration"]:
                total_load_kw = total_load_kw + job["power"]

        # calculating the remaining solar power per hour & adding it to the battery.
        # then, ensuring it can't go above its capacity
        net_power_kw = solar[hour] - total_load_kw
        battery_kwh = min(BATTERY_CAPACITY_KWH, battery_kwh + net_power_kw)

        # if battery goes below the minimum level, the generator is turned on and the battery level returns to the minimum
        if battery_kwh < MIN_BATTERY_LEVEL_KWH:
            generator_hours = generator_hours + 1
            battery_kwh = MIN_BATTERY_LEVEL_KWH

        # add the ending battery level every hour to the 24 hour batter history list
        battery_history.append(battery_kwh)

    # 
    if return_history:
        return generator_hours, battery_kwh, battery_history
    return generator_hours, battery_kwh

if __name__ == "__main__":
    print(simulate_day(solar_kw, job_list))