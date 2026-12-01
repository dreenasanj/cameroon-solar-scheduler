import copy
from simulator import simulate_day

def dumb_scheduler(jobs):
    jobs = copy.deepcopy(jobs)

    # loop through jobs and set all jobs that can wait to start at hour 0
    for job in jobs:
        if job["can_wait"] == True:
            job["start_hour"] = 0
    return jobs

def smart_scheduler(solar, jobs, start_battery=10.0):
    jobs = copy.deepcopy(jobs)

    # sort jobs by deadline
    jobs = sorted(jobs, key=lambda job: job["deadline"])

    # loop through jobs and skip fixed jobs
    for job in jobs:
        if job["can_wait"] == False:
            continue

        # "best so far" trackers to be tested every valid hour  
        best_hour = 0
        best_score = (999, 0)

        # testing every start hour that finishes before job["deadline"]
        for hour in range(job["deadline"] - job["duration"] + 1):
            job["start_hour"] = hour

            generator_hours, battery_kwh = simulate_day(solar, jobs, start_battery=start_battery)
            score = (generator_hours, -battery_kwh)
            if score < best_score:
                best_score = score
                best_hour =  hour

        job["start_hour"] = best_hour

    return jobs