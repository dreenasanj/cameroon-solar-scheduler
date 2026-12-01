import copy
from simulator import simulate_day

def dumb_scheduler(jobs):
    jobs = copy.deepcopy(jobs)

    # loop through jobs and set all jobs that can wait to start at hour 0
    for job in jobs:
        if job["can_wait"]:
            job["start_hour"] = 0
    return jobs

def smart_scheduler(solar, jobs, start_battery=10.0):
    """smart scheduler returns the list of jobs sorted by dealine at its chosen, optimal hour.
    the hour is chosen by testing every flexible job at every vlaid start time, and finding a winner with the
    fewest generator hours. this is a greedy algorithm, as jobs arranged earlier don't know where later jobs 
    will end up, therefore not guaranteed best."""
    # make a complete copy of job_list so smart start hours don't overwrite original list
    jobs = copy.deepcopy(jobs) 

    # jobs are sorted by deadline. this is because jobs get placed one at a timen 
    # so tight deadlines should pick first before flexible deadlines take their spots
    jobs = sorted(jobs, key=lambda job: job["deadline"])

    # loop through jobs and skip fixed jobs
    for job in jobs:
        if not job["can_wait"]:
            continue

        # "best so far" trackers which hold the best result, while each hour is tested 
        best_hour = 0
        best_score = (999, 0)

        # testing every start hour that finishes by job["deadline"]
        for hour in range(job["deadline"] - job["duration"] + 1):

            # set this job as the "trial hour" for the simulation to test
            job["start_hour"] = hour

            # running the whole 24-hour day with the trial arrangement, starting from the battery's real charge.
            generator_hours, battery_kwh = simulate_day(solar, jobs, start_battery=start_battery)
            score = (generator_hours, -battery_kwh)

            # checking for a better score and on an exact tie, the earlier hour is remembered.
            if score < best_score:
                best_score = score
                best_hour =  hour

        # sets the start hour to the winner as opposed to the last hour tried
        job["start_hour"] = best_hour

    return jobs