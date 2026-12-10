"""Light numerical checks for constructor_E.md (single thread, < 1 minute).

Part A (Prop. E1(b)): for f = 1_[0,1] on the line, brute-force
    M_lam f(x) = sup { |[c-r,c+r] cap [0,1]| / (2r) : |x-c| <= lam*r }
and compare with (1+lam)/(2x) for x >= 1; then compare the resulting
||M_lam f||_p^p with 1 + 2((1+lam)/2)^p/(p-1).

Part B (Prop. E3): for Q = [-1,1]^n, points x outside Q and cubes
S = c + r[-1,1]^n with x in lam*S, check <1_Q>_S <= (1+lam)/2, by random
sampling plus local optimisation (any violation would be a counterexample).

Part C (remark after E3): cap fraction tau_B(lam) of the Euclidean ball,
tau_B = |{w in B : w_1 >= lam}| / |B|, as a function of n.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.special import betainc

rng = np.random.default_rng(20261210)


def overlap(lo, hi, a, b):
    return np.clip(np.minimum(hi, b) - np.maximum(lo, a), 0.0, None)


def m1d_bruteforce(x, lam, nr=4000, nc=801):
    r = np.geomspace(1e-3, 60.0 * max(1.0, abs(x)), nr)[:, None]
    s = np.linspace(-1.0, 1.0, nc)[None, :]
    c = x + lam * r * s
    val = overlap(c - r, c + r, 0.0, 1.0) / (2.0 * r)
    return val.max()


def part_a(out):
    out.append("Part A: f = 1_[0,1], brute-force M_lam f vs (1+lam)/(2x)")
    for lam in (0.25, 0.5, 0.75):
        worst = 0.0
        for x in (1.02, 1.1, 1.5, 2.0, 4.0, 10.0):
            bf = m1d_bruteforce(x, lam)
            ex = (1 + lam) / (2 * x)
            worst = max(worst, abs(bf - ex) / ex)
            out.append(f"  lam={lam:.2f} x={x:6.2f}  brute={bf:.6f}  formula={ex:.6f}")
        inside = min(m1d_bruteforce(x, lam) for x in (0.01, 0.3, 0.5, 0.99))
        out.append(f"  lam={lam:.2f} max rel. error (x>=1) = {worst:.2e};"
                   f" min over interior samples = {inside:.6f} (should be 1)")
    out.append("  ||M_lam f||_p^p / ||f||_p^p : quadrature of brute-force values"
               " on [1,40] + exact tail, vs 1 + 2((1+lam)/2)^p/(p-1)")
    xs = np.geomspace(1.0, 40.0, 120)
    for lam in (0.25, 0.5, 0.75):
        mv = np.array([m1d_bruteforce(x, lam, nr=1500, nc=301) for x in xs])
        for p in (2.0, 4.0, 8.0):
            body = np.trapezoid(mv ** p, xs)
            tail = ((1 + lam) / 2) ** p * 40.0 ** (1 - p) / (p - 1)
            num = 1 + 2 * (body + tail)
            ex = 1 + 2 * ((1 + lam) / 2) ** p / (p - 1)
            out.append(f"  lam={lam:.2f} p={p:3.0f}  numeric={num:.6f}  formula={ex:.6f}")


def cube_avg(x, r, s, lam):
    c = x[None, :] - lam * r[:, None] * s
    frac = overlap(c - r[:, None], c + r[:, None], -1.0, 1.0) / (2.0 * r[:, None])
    return frac.prod(axis=1)


def part_b(out):
    out.append("Part B: Q=[-1,1]^n, sup of <1_Q>_S over sampled cubes S with x in lam*S,"
               " x outside Q; bound (1+lam)/2")
    for n in (2, 3, 5, 10):
        for lam in (0.25, 0.5, 0.75):
            bound = (1 + lam) / 2
            best = 0.0
            for d in (1e-3, 1e-2, 1e-1, 1.0):
                for _ in range(4):
                    x = rng.uniform(-1, 1, n)
                    x[0] = 1.0 + d
                    if rng.random() < 0.5 and n > 1:
                        x[1] = rng.choice([-1, 1]) * (1.0 + rng.uniform(0, d))
                    N = 200000
                    r = np.exp(rng.uniform(np.log(1e-3), np.log(20.0), N))
                    s = rng.uniform(-1, 1, (N, n))
                    v = cube_avg(x, r, s, lam)
                    best = max(best, v.max())
                    k = int(np.argmax(v))
                    z0 = np.concatenate([[np.log(r[k])], np.arctanh(0.999 * s[k])])

                    def neg(z):
                        rr = np.exp(z[:1])
                        ss = np.tanh(z[1:])[None, :]
                        return -cube_avg(x, rr, ss, lam)[0]

                    res = minimize(neg, z0, method="Nelder-Mead",
                                   options={"maxiter": 4000, "xatol": 1e-10, "fatol": 1e-12})
                    best = max(best, -res.fun)
            out.append(f"  n={n:2d} lam={lam:.2f}  sup found={best:.6f}  bound={bound:.6f}"
                       f"  ok={best <= bound + 1e-12}")


def part_c(out):
    out.append("Part C: ball cap fraction tau_B(lam) = |{w in B: w_1 >= lam}|/|B|")
    for lam in (0.25, 0.5, 0.75):
        row = []
        for n in (1, 2, 3, 5, 10, 20, 50, 100):
            tau = 0.5 * betainc((n + 1) / 2.0, 0.5, 1.0 - lam ** 2)
            row.append(f"n={n}:{tau:.3e}")
        out.append(f"  lam={lam:.2f}  " + "  ".join(row) + f"   [(1-lam)/2={(1 - lam) / 2:.3f}]")


if __name__ == "__main__":
    out = []
    part_a(out)
    part_b(out)
    part_c(out)
    text = "\n".join(out)
    print(text)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(text + "\n")
