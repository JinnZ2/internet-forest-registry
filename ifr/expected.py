"""Analytical expectations for PR-1 (as filed, and amendment A1.1).

Written before any simulation; the generator calls write_expected() before it
simulates any traffic.
"""
import functools
import math

K = 20                      # packets per activation (PR-1)
DAYS = 730.0                # timeline
H = 0.25                    # disturbance length, days (6 h)
FAIL_RATE = 240.0           # activations per day during a disturbance (10/h)
YEARS = ((0.0, 365.0), (365.0, 730.0))
RATES = {"continuous": 100.0, "daily": 1.0, "monthly": 1 / 30, "quarterly": 1 / 91, "yearly": 1 / 365}
CLASSES = ["continuous", "daily", "monthly", "quarterly", "yearly", "failover_only"]
NS = [1, 100, 1000]
WS = [7, 30, 90]


def q_of(n, k=K):
    return 1.0 - (1.0 - 1.0 / n) ** k


def p_poisson(lam, w, n, k=K):
    return 1.0 - math.exp(-lam * w * q_of(n, k))


def _pieces(s, w):
    """Overlap length L(d) of [s, s+w] with [d, d+H] as linear pieces (a, b, alpha, beta): L = alpha + beta*d on (a, b)."""
    return [(s - H, s, H - s, 1.0), (s, s + w - H, H, 0.0), (s + w - H, s + w, s + w, -1.0)]


def _int_exp(a, b, alpha, beta, rate):
    """Integral over (a, b) of (1 - exp(-rate*(alpha + beta*d))) dd."""
    if b <= a:
        return 0.0
    if beta == 0.0:
        return (b - a) * (1.0 - math.exp(-rate * alpha))
    f = lambda d: d + math.exp(-rate * (alpha + beta * d)) / (rate * beta)
    return f(b) - f(a)


def _year_terms(s, w, lo, hi, rate):
    """For one disturbance uniform on [lo, hi]: (P(overlap), E[1 - exp(-rate*L)])."""
    span = hi - lo
    ov = max(0.0, min(hi, s + w) - max(lo, s - H)) / span
    det = 0.0
    if rate is not None:
        for a, b, al, be in _pieces(s, w):
            det += _int_exp(max(a, lo), min(b, hi), al, be, rate)
        det /= span
    return ov, det


@functools.lru_cache(maxsize=None)
def failover_exact(w, n, grid=200000):
    """Exact (numerical) P(overlap) and unconditional P(detect) for failover_only."""
    rate = FAIL_RATE * q_of(n)
    smax = DAYS - w
    tot_ov = tot_det = 0.0
    for i in range(grid):
        s = (i + 0.5) * smax / grid
        no_ov, no_det = 1.0, 1.0
        for y0, y1 in YEARS:
            ov, det = _year_terms(s, w, y0, y1 - H, rate)
            no_ov *= 1.0 - ov
            no_det *= 1.0 - det
        tot_ov += 1.0 - no_ov
        tot_det += 1.0 - no_det
    return tot_ov / grid, tot_det / grid


def overlap_length(s, w, dists):
    return sum(max(0.0, min(s + w, d + H) - max(s, d)) for d in dists)


def expected_table():
    rows = []
    fo = {(w, n): failover_exact(w, n) for w in WS for n in NS}
    for c in CLASSES:
        for n in NS:
            for w in WS:
                if c == "failover_only":
                    p_ov, p_exact = fo[(w, n)]
                    as_filed = p_ov * (1.0 - math.exp(-60.0 * q_of(n)))
                    rows.append({"class": c, "N": n, "W": w, "p_as_filed": as_filed,
                                 "p_exact": p_exact, "p_overlap": p_ov})
                else:
                    p = p_poisson(RATES[c], w, n)
                    rows.append({"class": c, "N": n, "W": w, "p_as_filed": p, "p_exact": p})
    return rows
