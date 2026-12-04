# -*- coding: utf-8 -*-
"""Three signal-control algorithms for one junction, in 60 lines of Python.

Same rule as the Scratch project (HK_Smart_Traffic_Simulator.sb3), written as
text so that classes can compare the two representations.

Run:  python3 traffic_algorithms.py
"""
TICK      = 0.1      # seconds per simulation step (Scratch uses the same)
RUN       = 60.0     # one minute of traffic
HEADWAY   = 1.8      # a car crosses the stop line this often while green
CLEAR     = 1.0      # all-red between phases

# arrivals: one car every N seconds per lane (Scene 2, rush hour)
RATE = {"E": 2.2, "W": 2.4, "N": 12.0, "S": 15.0}
LIGHT_OF = {"E": "EW", "W": "EW", "N": "NS", "S": "NS"}


def simulate(controller, cap=16.0):
    """Return (throughput, avg_wait, max_wait, idle_co2_g)."""
    queues = {k: [] for k in RATE}          # each entry is that car's wait time
    next_car = {k: 0.0 for k in RATE}
    phase, t_green, since_pass = "EW", 0.0, 0.0
    t, passed, waits, idle = 0.0, 0, [], 0.0

    while t < RUN:
        # 1. arrivals
        for lane, gap in RATE.items():
            if t >= next_car[lane]:
                queues[lane].append(0.0)
                next_car[lane] = t + gap

        # 2. waiting cars accumulate time
        for lane in queues:
            for i in range(len(queues[lane])):
                queues[lane][i] += TICK
        idle += sum(len(q) for q in queues.values())

        # 3. the controller decides (this is the part students rewrite)
        phase, t_green, since_pass, released = controller(
            phase, t_green, since_pass, queues, cap, TICK)

        # 4. release at most one car per headway in the green direction
        if released:
            for lane in ("E", "W", "N", "S"):
                if LIGHT_OF[lane] == phase and queues[lane]:
                    waits.append(queues[lane].pop(0))
                    passed += 1
                    since_pass = 0.0        # the next car needs a full headway
                    break

        t += TICK

    avg = sum(waits) / len(waits) if waits else 0.0
    worst = max(waits) if waits else 0.0
    return passed, avg, worst, round(idle * TICK * 0.04, 2)


# ---------- Algorithm 1: fixed timing ----------
def fixed(phase, t_green, since_pass, queues, cap, dt):
    t_green += dt
    since_pass += dt
    if t_green >= 10.0:
        phase, t_green, since_pass = ("NS" if phase == "EW" else "EW"), 0.0, 0.0
    return phase, t_green, since_pass, since_pass >= HEADWAY


# ---------- Algorithm 2: greedy (keep green while your queue is not empty) ----------
def adaptive(phase, t_green, since_pass, queues, cap, dt):
    t_green += dt
    since_pass += dt
    ew = len(queues["E"]) + len(queues["W"])
    ns = len(queues["N"]) + len(queues["S"])
    if t_green >= 3.0:
        if phase == "EW" and ew == 0:
            phase, t_green, since_pass = "NS", 0.0, 0.0
        elif phase == "NS" and ns == 0:
            phase, t_green, since_pass = "EW", 0.0, 0.0
    return phase, t_green, since_pass, since_pass >= HEADWAY


# ---------- Algorithm 3: greedy + a maximum green time ----------
def adaptive_cap(phase, t_green, since_pass, queues, cap, dt):
    """Same as Algorithm 2, but no direction may stay green longer than `cap`
    seconds while the other direction is waiting.  This is the standard
    "maximum green" rule used in real controllers."""
    t_green += dt
    since_pass += dt
    ew = len(queues["E"]) + len(queues["W"])
    ns = len(queues["N"]) + len(queues["S"])
    if t_green >= cap:
        if phase == "EW" and ns > 0:
            phase, t_green, since_pass = "NS", 0.0, 0.0
        elif phase == "NS" and ew > 0:
            phase, t_green, since_pass = "EW", 0.0, 0.0
    elif t_green >= 3.0:
        if phase == "EW" and ew == 0:
            phase, t_green, since_pass = "NS", 0.0, 0.0
        elif phase == "NS" and ns == 0:
            phase, t_green, since_pass = "EW", 0.0, 0.0
    return phase, t_green, since_pass, since_pass >= HEADWAY


if __name__ == "__main__":
    print(f"{'algorithm':<26}{'throughput':>11}{'avg wait':>10}{'max wait':>10}{'idle CO2':>10}")
    for name, fn in (("1 fixed timing", fixed),
                     ("2 adaptive", adaptive),
                     ("3 adaptive + cap", adaptive_cap)):
        p, a, w, c = simulate(fn)
        print(f"{name:<26}{p:>11}{a:>10.1f}{w:>10.1f}{c:>10.1f}")
