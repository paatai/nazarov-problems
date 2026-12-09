"""Sanity checks for the blind reconstruction C (claims R1, R2-structure, R3).

Numerics are evidence only.  Checks:
  (1) Cauchy-Binet identity  dist(x(theta),V)^2 = sum_S |det A_S(theta)|^2  (R1 reduction).
  (2) Exponent in R1: local ratio int_G F / int_0^1 F for shrinking intervals G is >= c*m(G)^(2d'+1)
      (log-log slope at most 2d'+1).
  (3) Finite model of R3 (Omega = {+-1}^n uniform):  dim W' <= d+1,
      ||J'y||^2 >= (p/2) dist(y,W')^2,  and  int_0^1 dist(x'(theta),W')^2 dtheta >= p/5 * ||f||^2,
      for random and adversarial events Omega_1, coefficient vectors a and random constants b.
"""
import itertools
import numpy as np

rng = np.random.default_rng(20261209)


def check_cauchy_binet(trials=30):
    worst = 0.0
    for _ in range(trials):
        nI = int(rng.integers(3, 8))
        d = int(rng.integers(0, nI))
        alpha = rng.normal(size=nI) + 1j * rng.normal(size=nI)
        lam = rng.normal(size=nI) * 4
        if nI >= 2:
            lam[1] = lam[0]
        if d > 0:
            Qv, _ = np.linalg.qr(rng.normal(size=(nI, d)) + 1j * rng.normal(size=(nI, d)))
        else:
            Qv = np.zeros((nI, 0), dtype=complex)
        for th in rng.uniform(0, 1, size=4):
            x = alpha * np.exp(2j * np.pi * lam * th)
            F = np.linalg.norm(x - Qv @ (Qv.conj().T @ x)) ** 2
            s = 0.0
            for S in itertools.combinations(range(nI), d + 1):
                M = np.column_stack([x[list(S)], Qv[list(S), :]])
                s += abs(np.linalg.det(M)) ** 2
            worst = max(worst, abs(F - s) / max(F, 1e-12))
    return worst


def build_model(n):
    pts = np.array(list(itertools.product([-1.0, 1.0], repeat=n)))  # 2^n x n, xi_k(omega)
    return pts


def r3_quantities(pts, mask, a, b):
    """mask: boolean over Omega (Omega_1); a: coefficients a_0..a_{n-1} (||a||=1), freq k=k;
    b: complex values on Omega_1 with |b|<=1/20.  Returns dict of checks."""
    N = pts.shape[0]
    w = 1.0 / N
    X = pts[mask]  # rows omega in Omega_1
    p = mask.sum() * w
    J = X * np.sqrt(w)  # J c = (sum c_k xi_k)|_{Omega_1} in L^2(P) coordinates
    S = J.T @ J
    evS = np.linalg.eigvalsh(S)
    d = int((evS < p / 2).sum())
    beta = np.sqrt(p / 400.0)
    bvec = b * np.sqrt(w)
    Jp = np.column_stack([J.astype(complex), -bvec / beta])
    Sp = Jp.conj().T @ Jp
    ev, U = np.linalg.eigh(Sp)
    Wp = U[:, ev < p / 2]
    dprime = Wp.shape[1]
    Pperp = np.eye(Sp.shape[0]) - Wp @ Wp.conj().T
    n = len(a)
    # Parseval: blocks e_k (k != 0) with weight |a_k|^2 and the frequency-0 block (a_0 e_0, beta)
    tot = 0.0
    for k in range(1, n):
        e = np.zeros(n + 1, dtype=complex)
        e[k] = 1
        tot += abs(a[k]) ** 2 * np.linalg.norm(Pperp @ e) ** 2
    z0 = np.zeros(n + 1, dtype=complex)
    z0[0] = a[0]
    z0[n] = beta
    tot += np.linalg.norm(Pperp @ z0) ** 2
    # direct theta-average as a cross-check, and the pointwise spectral bound
    ths = (np.arange(256) + 0.5) / 256
    direct = 0.0
    worst_pt = np.inf
    for th in ths:
        xp = np.concatenate([a * np.exp(2j * np.pi * np.arange(n) * th), [beta]])
        dist2 = np.linalg.norm(Pperp @ xp) ** 2
        direct += dist2 / len(ths)
        lhs = np.linalg.norm(Jp @ xp) ** 2
        if dist2 > 1e-14:
            worst_pt = min(worst_pt, lhs / ((p / 2) * dist2))
    return dict(p=p, d=d, dprime=dprime, avg=tot, avg_direct=direct, ratio_avg=tot / p,
                worst_pointwise=worst_pt, normSp=np.linalg.norm(Sp, 2))


def random_b(X, a, kind):
    m = X.shape[0]
    if kind == "zero":
        return np.zeros(m, dtype=complex)
    if kind == "random":
        u = rng.normal(size=m) + 1j * rng.normal(size=m)
    elif kind == "align0":  # b parallel to a_0 xi_0 (the dangerous frequency-0 direction)
        u = a[0] * X[:, 0] + 0j
    elif kind == "alignf":  # b parallel to f(.,0)
        u = X @ a
    else:
        raise ValueError
    mx = np.max(np.abs(u))
    return (u / mx / 20.0) if mx > 0 else np.zeros(m, dtype=complex)


def main():
    print("(1) Cauchy-Binet worst relative error:", check_cauchy_binet())

    # (2) local exponent of R1 for an F with a zero of order 2d' at theta=0
    for dd in [1, 2, 3]:
        nI = dd + 1
        import math
        coef = np.array([math.comb(dd, i) * (-1) ** (dd - i) for i in range(nI)], dtype=complex)
        u = rng.normal(size=nI) + 1j * rng.normal(size=nI)
        u /= np.linalg.norm(u)
        alpha = coef / np.conj(u)  # so that <x(theta),u> = (e(theta)-1)^dd
        lam = np.arange(nI, dtype=float)
        # V = u^perp (dimension dd), F = |<x,u>|^2
        thg = (np.arange(20000) + 0.5) / 20000
        Fall = np.abs((np.exp(2j * np.pi * thg) - 1) ** dd) ** 2
        tot = Fall.mean()
        out = []
        for eps in [1e-1, 3e-2, 1e-2, 3e-3]:
            t = np.linspace(-eps, eps, 4001)
            Fg = np.abs((np.exp(2j * np.pi * t) - 1) ** dd) ** 2
            loc = np.trapezoid(Fg, t)
            out.append((2 * eps, loc / tot))
        sl = np.polyfit(np.log([o[0] for o in out]), np.log([o[1] for o in out]), 1)[0]
        print(f"(2) d'={dd}: log-log slope of int_G F/int F vs m(G) = {sl:.3f} (R1 exponent 2d'+1 = {2*dd+1})")

    # (3) finite model for R3
    worst = dict(ratio_avg=np.inf, dim_excess=-99, pt=np.inf, cross=0.0, normSp=0.0)
    n = 7
    pts = build_model(n)
    N = pts.shape[0]
    for trial in range(400):
        kind_event = trial % 4
        if kind_event == 0:  # random event
            q = rng.uniform(0.02, 0.9)
            mask = rng.uniform(size=N) < q
        elif kind_event == 1:  # atom of s signs
            s = int(rng.integers(0, n + 1))
            eps_ = rng.choice([-1.0, 1.0], size=s)
            mask = np.all(pts[:, :s] == eps_, axis=1) if s > 0 else np.ones(N, bool)
        elif kind_event == 2:  # pairs xi_{2j}=xi_{2j+1}
            dd = int(rng.integers(1, n // 2 + 1))
            mask = np.ones(N, bool)
            for j in range(dd):
                mask &= pts[:, 2 * j] == pts[:, 2 * j + 1]
        else:  # threshold events on a random linear form
            c = rng.normal(size=n)
            vals = pts @ c
            mask = vals > np.quantile(vals, rng.uniform(0.5, 0.97))
        if mask.sum() == 0:
            continue
        X = pts[mask]
        for akind in range(3):
            if akind == 0:
                a = rng.normal(size=n) + 1j * rng.normal(size=n)
            elif akind == 1:  # dominated by the frequency-0 coefficient
                a = 0.05 * (rng.normal(size=n) + 1j * rng.normal(size=n))
                a[0] = 1.0
            else:  # single random frequency
                a = np.zeros(n, dtype=complex)
                a[int(rng.integers(0, n))] = 1.0
            a = a / np.linalg.norm(a)
            for bkind in ["zero", "random", "align0", "alignf"]:
                b = random_b(X, a, bkind)
                r = r3_quantities(pts, mask, a, b)
                worst["ratio_avg"] = min(worst["ratio_avg"], r["ratio_avg"])
                worst["dim_excess"] = max(worst["dim_excess"], r["dprime"] - r["d"] - 1)
                worst["pt"] = min(worst["pt"], r["worst_pointwise"])
                worst["cross"] = max(worst["cross"], abs(r["avg"] - r["avg_direct"]))
                worst["normSp"] = max(worst["normSp"], r["normSp"])
    print("(3) finite model n=7:")
    print("    min over trials of [int_0^1 dist(x',W')^2]/(p||f||^2)  (claim >= 0.2):", round(worst["ratio_avg"], 4))
    print("    max of dim W' - (d+1)  (claim <= 0):", worst["dim_excess"])
    print("    min of ||J'x'||^2 / ((p/2) dist^2)  (claim >= 1):", round(worst["pt"], 6))
    print("    max |Parseval - direct theta average|:", f"{worst['cross']:.2e}")
    print("    max ||S'||  (claim <= 2):", round(worst["normSp"], 4))


if __name__ == "__main__":
    main()
