"""Charter360: one CSV row per request (time, name, ms, ok) for P95, P99 and std dev. Written by Charter360."""
import csv
import time

from locust import events

_f = open("c360-perf/requests.csv", "a", newline="")
_w = csv.writer(_f)
_n = [0]


@events.request.add_listener
def _row(request_type, name, response_time, response_length, exception, **kw):
    if _n[0] >= 300000:
        return
    _n[0] += 1
    _w.writerow([round(time.time(), 3), str(name)[:200], round(response_time or 0, 1), 0 if exception else 1])


@events.quitting.add_listener
def _close(environment, **kw):
    _f.flush()
