"""Numerical illustration of Theorem 1.3 of main.tex (the obstruction).

mu(dx) = e^x dx on K = (-inf, 0), C = [log m, 0), B = log m - B', where
    B' = (0, y0]  U  U_{j>=1} (c_j - r_j, c_j],
    h(y) = y + log(1 + (1-m) e^{-y}),  delta*h(y0) = y0,
    c_j = y0 + j*tau,  r_j = delta*(h(c_j) - h(c_{j-1})).

For given (delta, m, tau) the script
  * checks N(y) = |B' cap (0,y]| <= delta*h(y) on a grid (condition (7.1) of the paper),
    and N(c_j) = delta*h(c_j) at the breakpoints;
  * evaluates gap = mu(C)^delta - mu(A) = m*int_{B'} e^{-z} dz - (1 - (1-m)^delta),
    summing the exact integrals over the intervals of B' with c_j <= ZMAX; the omitted
    tail is positive and smaller than e^{-ZMAX}, so the printed gap is a lower bound
    up to rounding;
  * prints the lower bound m*e^{-tau}*(delta + eps_delta) - (1 - (1-m)^delta) of the proof,
    which is valid for m <= 1/2.

Single-threaded, standard library plus mpmath (50 significant digits). Evidence only:
the statement is proved in the paper.
"""

from mpmath import mp, mpf, exp, log, e

mp.dps = 50
ZMAX = 80


def eps_delta(delta):
    return (1 - 2 / e) * min(1 - delta, 3 * delta / (8 * e))


def explicit_parameters(delta):
    eps = eps_delta(delta)
    m = min(mpf(1) / 2, eps / (8 * delta * (1 - delta)))
    tau = eps / (2 * (delta + eps))
    return m, tau


def construct(delta, m, tau):
    def h(y):
        return y + log(1 + (1 - m) * exp(-y))

    def g(y):
        return delta * h(y) - y

    lo, hi = mpf(0), mpf(1)
    while g(hi) > 0:
        hi *= 2
    for _ in range(170):
        mid = (lo + hi) / 2
        if g(mid) > 0:
            lo = mid
        else:
            hi = mid
    y0 = (lo + hi) / 2
    n_int = int((ZMAX - y0) / tau)
    c = [y0 + j * tau for j in range(n_int + 1)]
    r = [None] + [delta * (h(c[j]) - h(c[j - 1])) for j in range(1, n_int + 1)]
    return h, y0, c, r


def check_condition(delta, h, y0, c, r, per=8):
    """Smallest value of delta*h(y) - N(y) on a grid, and the largest breakpoint error."""
    worst = min(delta * h(y0 * k / per) - y0 * k / per for k in range(1, per + 1))
    n_c = y0
    worst_break = abs(n_c - delta * h(y0))
    for j in range(1, len(c)):
        base = n_c
        for k in range(1, per + 1):
            y = c[j - 1] + (c[j] - c[j - 1]) * k / per
            n_y = base + max(mpf(0), y - (c[j] - r[j]))
            worst = min(worst, delta * h(y) - n_y)
        n_c = base + r[j]
        worst_break = max(worst_break, abs(n_c - delta * h(c[j])))
    return worst, worst_break


def gap(delta, m, tau):
    h, y0, c, r = construct(delta, m, tau)
    total = 1 - exp(-y0)
    for j in range(1, len(c)):
        total += exp(-c[j]) * (exp(r[j]) - 1)
    deficit = 1 - (1 - m) ** delta
    mu_b = m * total
    worst, worst_break = check_condition(delta, h, y0, c, r)
    return {
        "y0": y0,
        "intervals": len(c) - 1,
        "mu_C_delta": (1 - m) ** delta,
        "mu_A": 1 - mu_b,
        "gap": mu_b - deficit,
        "proof_bound": m * exp(-tau) * (delta + eps_delta(delta)) - deficit,
        "grid_min_margin": worst,
        "breakpoint_err": worst_break,
    }


def report(delta, m, tau, label):
    res = gap(mpf(delta), mpf(m), mpf(tau))
    print(f"{label}: delta={mp.nstr(mpf(delta), 6)} m={mp.nstr(mpf(m), 6)} tau={mp.nstr(mpf(tau), 6)}"
          f" y0={mp.nstr(res['y0'], 6)} intervals={res['intervals']}")
    print(f"    mu(C)^delta={mp.nstr(res['mu_C_delta'], 10)}  mu(A)={mp.nstr(res['mu_A'], 10)}"
          f"  gap={mp.nstr(res['gap'], 6)}  proof lower bound={mp.nstr(res['proof_bound'], 6)}")
    print(f"    min over grid of delta*h - N = {mp.nstr(res['grid_min_margin'], 3)}"
          f"   max |N(c_j) - delta*h(c_j)| = {mp.nstr(res['breakpoint_err'], 3)}")


def main():
    print("Explicit parameters of Theorem 1.3")
    for delta in ("0.2", "0.5", "0.8"):
        d = mpf(delta)
        m, tau = explicit_parameters(d)
        print(f"  delta={delta}: eps_delta={mp.nstr(eps_delta(d), 8)}")
        report(d, m, tau, "  explicit")
    print("Larger m, delta = 1/2, tau = 0.002 (same construction)")
    for m in ("0.05", "0.1", "0.2", "0.3"):
        report("0.5", m, "0.002", "  larger m")


if __name__ == "__main__":
    main()
