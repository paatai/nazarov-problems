"""Sanity checks (evidence only) for claims A1 and A2.

For a fixed frequency set lam (n terms) and a set E (union of intervals), solve the convex problem
    maximise Re P(t1)  subject to |P(t)| <= 1 on a grid of I \\ E,
then re-evaluate the optimiser on a 40x finer grid: ratio = sup_I |P| / sup_{I\\E} |P| is a genuine lower bound for
M_n(x; Lambda/(n-1)).  We compare (1/m) log(ratio) with
    L(x)                    (polynomial rate, A2 lower bound),
    5.9371 u                (A1 bound proved in blind_A.md),
    A2 explicit bound       (when Lambda <= m/4).
The basis is orthonormalised on the grid (QR) for conditioning.
"""
import numpy as np
import cvxpy as cp

PI = np.pi


def L(y):
    r = np.sqrt(y)
    return np.log((1 + r) / (1 - r))


def in_E(t, E):
    m = np.zeros_like(t, dtype=bool)
    for a, b in E:
        m |= (t > a) & (t < b)
    return m


def extremal_ratio(lam, E, t1, ngrid=3000, fine=40):
    t = np.linspace(0, 1, ngrid)
    keep = ~in_E(t, E)
    tg = np.concatenate([t[keep], [t1]])
    B = np.exp(1j * np.outer(tg, lam))
    Qm, Rm = np.linalg.qr(B[:-1])
    # P = B c = (B R^{-1}) d ; work with d
    Rinv = np.linalg.inv(Rm)
    A = B[:-1] @ Rinv
    b1 = B[-1] @ Rinv
    d = cp.Variable(len(lam), complex=True)
    prob = cp.Problem(cp.Maximize(cp.real(b1 @ d)), [cp.abs(A @ d) <= 1])
    prob.solve(solver="CLARABEL")
    c = Rinv @ d.value
    tf = np.linspace(0, 1, ngrid * fine)
    Pf = np.exp(1j * np.outer(tf, lam)) @ c
    keepf = ~in_E(tf, E)
    return np.abs(Pf).max() / np.abs(Pf[keepf]).max()


def freqs(n, Lam, kind, rng):
    if kind == "equal":
        return np.linspace(0, Lam, n)
    if kind == "random":
        return np.sort(np.concatenate([[0.0, Lam], rng.uniform(0, Lam, n - 2)]))
    if kind == "cluster+far":
        return np.concatenate([np.linspace(0, 0.02 * Lam, n - 1), [Lam]])
    if kind == "two-clusters":
        a = n // 2
        return np.concatenate([np.linspace(0, 0.02 * Lam, a), Lam - np.linspace(0, 0.02 * Lam, n - a)[::-1]])
    raise ValueError(kind)


def report(n, x, Lam, where="end", ngrid=3000, kind="equal", rng=None):
    m = n - 1
    lam = freqs(n, Lam, kind, rng)
    if where == "end":
        E, t1 = [(1 - x, 1.0 + 1e-9)], 1.0
    else:
        E, t1 = [(0.5 - x / 2, 0.5 + x / 2)], 0.5
    r = extremal_ratio(lam, E, t1, ngrid=ngrid)
    u = max(np.sqrt(x), (Lam * x / m) ** (1 / 3))
    rate = np.log(r) / m
    a1 = 5.9371 * u if u <= 0.5 else np.nan
    kap = Lam / m
    a2 = ((1 + np.sqrt(kap) / (2 * PI)) * L(x) + 6.32 * np.sqrt(kap) + 1.17 * kap) if kap <= 0.25 else np.nan
    flag = "OK" if (np.isnan(a1) or rate <= a1) and (np.isnan(a2) or rate <= a2) else "VIOLATION"
    print(f"n={n:2d} x={x:<5g} Lam/m={kap:<6g} {kind:12s} E={where:6s} rate={rate:.4f}  L(x)={L(x):.4f}  "
          f"A1:5.94u={a1:.4f}  A2bd={a2:.4f}  {flag}")
    return rate


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    print("--- equally spaced, n=6 (well conditioned)")
    for x in [0.01, 0.05, 0.1, 0.25]:
        for K in [0.05, 0.25, 1.0, 3.0]:
            if K * x > 0.125:
                continue
            report(6, x, K * 5, "end", kind="equal")
    print("--- random / clustered frequencies, n=8 and 12")
    for n in [8, 12]:
        for x in [0.01, 0.05, 0.12]:
            for K in [1.0, 3.0, 10.0]:
                if K * x > 0.125:
                    continue
                for kind in ["random", "random", "cluster+far", "two-clusters"]:
                    report(n, x, K * (n - 1), "end", kind=kind, rng=rng, ngrid=4000)
    print("--- interior holes")
    for x in [0.01, 0.1]:
        for K in [0.25, 3.0]:
            report(8, x, K * 7, "center", kind="random", rng=rng)
