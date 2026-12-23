"""Stress tests of the claims on long chains of cubes (depth up to 2*10^4), where a lost logarithm would be visible.

Part 1.  A dynamic programme over a class of 'main chain + excursion' weights.
    State h: a cube F with <w>_F = 1 and kappa(F) = phi_h = phi(b^h), b = 4 (so h = log_b of the remaining height).
    One step: a fraction eps = x/phi_h of the w-mass of F goes to a chain Q^0 > Q^1 > Q^2 > ... on which <w> stays
    comparable with <w>_F while <sigma> grows by the factor b each time, for log_b x steps. The hypothesis forces
    kappa(Q^i) <= x/b^i, and Q^i carries the fraction b^-i of the mass of Q^0. So the mass of Q^i minus Q^{i+1}
    can continue only from the height h'(x/b^i), where h'(y) = max{h' < h : phi_{h'} <= y}.
    The gain in the testing sum is (1+log_b x)^rho / phi_h^{rho-1} (times w(F)).
    V(h) = best value of the testing sum divided by w(F).
    The theorem says: V stays bounded when sum_h phi_h^{-(rho-1)} < infinity, for EVERY nondecreasing phi.
    The estimate without the no-return lemma would only give SL = sum_h (1+log phi_h)^rho phi_h^{-(rho-1)}.
    (If one forgets the forced loss of mass and lets all of Q^0 continue from h'(x), the programme returns SL:
    the loss of mass is exactly what saves the logarithm.)

Part 2.  Explicit weights of this kind on squares (n = 2) with exact Luxemburg norms; sigma is the exact
    optimum of the linear problem (greedy algorithm for laminar constraints).

Part 3.  Why (I_q) is needed: v = 2^N 1_[0,2^-N), <u>_{Q_j} = ||v||_{Phi,Q_j}^{-(rho-1)} on Q_j = [0,2^-j),
    T = Hilbert transform.  int |T v|^rho u / v(R) grows like int^{2^N} (t/Phi)^{rho-1} dt/t.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 long_chains.py
"""
import math

import numpy as np

B = 4.0
rng = np.random.default_rng(7)


# ------------------------------------------------------------------ Part 1
def dp(phi, rho, marks, forced_loss=True, grid=40):
    """x runs over phi_h * b^{-r}, r real; levels x/b^i, i = 0, 1, ..., down to 1."""
    H = len(phi)
    Gall = phi ** (rho - 1)
    V = np.zeros(H)
    out = {}
    S = SL = 0.0
    Imax = 30
    wt = (1 - 1 / B) * B ** (-np.arange(Imax, dtype=float))
    for h in range(H):
        f = phi[h]
        gain0 = 1.0 / f ** (rho - 1)
        # for rho != 2 the constraint reads a = sigma w^{rho-1} <= kappa^{-(rho-1)}: sigma grows by b while
        # kappa^{rho-1} falls by b; we work with the variable g = phi^{rho-1}
        S += gain0
        G = f ** (rho - 1)
        SL += gain0 * (1 + math.log(max(G, 1.0), B)) ** rho
        prev = V[h - 1] if h else 0.0
        if G > 1:
            x = np.geomspace(1.0, G, grid)
            lev = x[:, None] * B ** (-np.arange(Imax, dtype=float))[None, :] if forced_loss else x[:, None]
            hp = np.searchsorted(Gall[:h], lev, side="right") - 1 if h else np.full(lev.shape, -1)
            Vx = np.where(hp >= 0, V[np.maximum(hp, 0)], 0.0)
            Vx = Vx.dot(wt) if forced_loss else Vx[:, 0]
            val = gain0 * (1 + np.log(x) / math.log(B)) ** rho + (1 - x / G) * prev + x / G * Vx
            V[h] = max(gain0 + prev, float(val.max()))
        else:
            V[h] = gain0 + prev
        if h + 1 in marks:
            out[h + 1] = (V[h], S, SL)
    return out


def lacunary(H, M, eta):
    """phi_h = M(i) on a block of length ceil(eta(i) M(i))."""
    out, i = [], 1
    while len(out) < H:
        n = max(1, math.ceil(min(eta(i) * M(i), H)))
        out += [float(M(i))] * n
        i += 1
    return np.array(out[:H])


def part1(H=20000):
    marks = [100, 1000, H]
    h = np.arange(H, dtype=float)
    tests = [
        ("conv", "h (log h)^{1.5}", (1 + h) * (1 + np.log1p(h)) ** 1.5),
        ("conv", "h (log h)^{1.1}", (1 + h) * (1 + np.log1p(h)) ** 1.1),
        ("conv", "h^{1.2}", (1 + h) ** 1.2),
        ("conv", "blocks 2^i, 1/i^1.1", lacunary(H, lambda i: 2.0 ** i, lambda i: i ** -1.1)),
        ("conv", "blocks 2^i, 1/(i log^2 i)", lacunary(H, lambda i: 2.0 ** i, lambda i: 1 / (i * (1 + math.log(i)) ** 2))),
        ("conv", "blocks 8^i, 1/i^1.5", lacunary(H, lambda i: 8.0 ** i, lambda i: i ** -1.5)),
        ("conv", "blocks 2^(2^i), 1/i^1.1", lacunary(H, lambda i: 2.0 ** min(2 ** i, 900), lambda i: i ** -1.1)),
        ("DIV", "h", 1 + h),
    ]
    print("Part 1: V(H) | S = sum phi^{-(rho-1)} | SL = same with the factor (1+log phi)^rho")
    for rho in (2.0, 3.0, 1.5):
        for kind, name, phi in tests:
            if rho != 2.0:
                phi = phi ** (1 / (rho - 1))  # keeps sum phi^{-(rho-1)} the same
            r = dp(phi, rho, marks)
            s = "  ".join(f"H={m}: {r[m][0]:6.2f}|{r[m][1]:5.2f}|{r[m][2]:6.1f}" for m in marks)
            print(f" rho={rho:3.1f} {kind:4s} {name:26s} {s}", flush=True)


def part1_random(trials=40):
    """Random nondecreasing phi with random blocks; the ratio V / (1 + S) must stay bounded."""
    phi = lacunary(2000, lambda i: 2.0 ** i, lambda i: i ** -1.1)
    a, b_ = dp(phi, 2.0, [2000]), dp(phi, 2.0, [2000], forced_loss=False)
    print(f" control: V with / without the forced loss of mass: {a[2000][0]:.2f} / {b_[2000][0]:.2f} (SL = {a[2000][2]:.2f})")
    worst = 0.0
    for _ in range(trials):
        H = 4000
        out, M = [], 1.0
        while len(out) < H:
            M *= 2.0 ** rng.exponential(rng.uniform(0.2, 4))
            n = max(1, int(min(H, M * rng.random() ** rng.uniform(1, 12))))
            out += [M] * n
        phi = np.array(out[:H])
        rho = float(rng.choice([1.5, 2.0, 3.0]))
        r = dp(phi ** (1 / (rho - 1)), rho, [H])[H]
        worst = max(worst, r[0] / (1 + r[1]))
    print(f" random block functions: max of V/(1+S) over {trials} trials = {worst:.2f}")


# ------------------------------------------------------------------ Part 2
def lux_rows(Phi, vals, mu):
    """Row-wise Luxemburg norms: atoms vals[r, i] on relative measure mu[r, i]."""
    f = lambda lam: (mu * Phi(vals / lam[:, None])).sum(axis=1)
    hi = (mu * vals).sum(axis=1)
    while True:
        bad = f(hi) > 1
        if not bad.any():
            break
        hi = np.where(bad, 2 * hi, hi)
    lo = hi.copy()
    while True:
        bad = f(lo) <= 1
        if not bad.any():
            break
        lo = np.where(bad, lo / 2, lo)
    for _ in range(36):
        m = np.sqrt(lo) * np.sqrt(hi)
        ok = f(m) <= 1
        hi, lo = np.where(ok, m, hi), np.where(ok, lo, m)
    return hi


def realise(Phi, rho, N, eps_of_h, b=4):
    """Main chain F_0 > ... > F_N (each a child of the previous one). Inside F_k a second child starts the
    excursion chain Q_k^1 > ... > Q_k^{i0+m}, whose w-mass eps_k w(F_k) is spread evenly over Q_k^{i0}.
    S = all these cubes. Returns the testing ratio for the optimal sigma, the sum of Lemma A and the largest
    sum of Lemma B; asserts Lemma B with the constant 2."""
    b = float(b)
    W, massF, eps, i0, L, a = 1.0, [], [], [], [], []
    for k in range(N + 1):
        massF.append(W)
        e = eps_of_h(N - k) if k < N else 0.0
        eps.append(e)
        i0.append(max(1, math.floor(math.log(2 / e, b))) if e > 0 else 0)
        L.append(i0[-1] + max(1, math.ceil(math.log(max(e * N * N, b), b))) if e > 0 else 0)
        a.append(e * W * b ** (k + i0[-1]) if e > 0 else 0.0)
        W *= 1 - e
    k = np.arange(N + 1)
    massF, a, i0a = np.array(massF), np.array(a), np.array(i0)
    avF = massF * b ** k
    # atoms relative to F_k: excursion k' >= k has value a_k' on b^-(k'-k+i0_k'); the end has value avF[N]*(1) on b^-(N-k)
    K, KK = np.meshgrid(k, k, indexing="ij")
    vals = np.where(KK >= K, a[KK], 0.0)
    mu = np.where((KK >= K) & (a[KK] > 0), b ** (-(KK - K + i0a[KK]).clip(-1).astype(float)), 0.0)
    vals = np.hstack([vals, np.full((N + 1, 1), avF[N])])
    mu = np.hstack([mu, (b ** (-(N - k).astype(float)))[:, None]])
    normF = lux_rows(Phi, vals, mu)
    dmax = int(i0a.max()) + 1
    unit = lux_rows(Phi, np.ones((dmax, 1)), (b ** (-np.arange(dmax, dtype=float)))[:, None])  # value 1 on b^-d
    exc = []  # per k: averages, norms, measures
    for kk in range(N + 1):
        i = np.arange(1, L[kk] + 1)
        av = np.where(i <= i0[kk], a[kk] * b ** (-(i0[kk] - i).clip(0).astype(float)), a[kk])
        exc.append((av, a[kk] * unit[(i0[kk] - i).clip(0)], b ** (-(kk + i).astype(float))))
    AF = np.cumsum(avF)
    capF = b ** (-k.astype(float)) * normF ** (-(rho - 1))
    capE = [m * n ** (-(rho - 1)) for (_, n, m) in exc]
    items = [(AF[kk], kk, 0) for kk in range(N + 1)]
    for kk in range(N + 1):
        c = AF[kk] + np.cumsum(exc[kk][0])
        items += [(c[i], kk, i + 1) for i in range(L[kk])]
    items.sort(key=lambda t: -t[0])
    remF, remE = capF.copy(), [c.copy() for c in capE]
    sF, sE = np.zeros(N + 1), [np.zeros(x) for x in L]
    tot = 0.0
    for c, kk, i in items:
        m = remF[:kk + 1].min()
        if i:
            m = min(m, remE[kk][:i].min())
        if m > 0:
            remF[:kk + 1] -= m
            if i:
                remE[kk][:i] -= m
                sE[kk][i - 1] += m
            else:
                sF[kk] += m
            tot += m * c ** rho
    inE = [np.cumsum(x[::-1])[::-1] for x in sE]  # sigma(Q_k^i)
    massE = np.array([x[0] if len(x) else 0.0 for x in inE])
    sigF = np.cumsum((sF + massE)[::-1])[::-1]
    kapF = normF / avF
    lemA = float((kapF ** (-(rho - 1)) * massF).sum())
    # Lemma B. Main cubes with average more than doubling are the principal cubes (here all of them, as eps < 1/2);
    # an excursion cube has average <= 2 avF, so pi(Q_k^i) = F_k.
    sums = {}
    for kk in range(N + 1):
        if not L[kk]:
            continue
        av, nn, ms = exc[kk]
        with np.errstate(divide="ignore"):
            aQ = inE[kk] / ms * av ** (rho - 1)
            lev = np.floor(-np.log2(aQ) / (rho - 1))
        j = np.maximum(0, np.ceil(np.log2(avF[kk] / av) - 1e-9))
        lk = math.floor(math.log2(kapF[kk]))
        seen = set()
        for i in range(L[kk]):
            if np.isfinite(lev[i]) and lev[i] <= lk - 3 and (lev[i], j[i]) not in seen:
                seen.add((lev[i], j[i]))
                assert nn[i] / av[i] < 2 ** (lev[i] + 1) * (1 + 1e-9)
                sums[(lev[i], j[i])] = sums.get((lev[i], j[i]), 0.0) + av[i] * ms[i]
    lemB = max(sums.values()) if sums else 0.0
    assert lemB <= 2 * (1 + 1e-9), "Lemma B"
    return tot, lemA, lemB


def part2():
    LG = lambda t: np.log(math.e + t)
    LL = lambda t: np.log(math.e + np.log(math.e + t))
    fam = [
        ("t log (loglog)^{1.5}", lambda t: t * LG(t) * LL(t) ** 1.5),
        ("t log^{1.3}", lambda t: t * LG(t) ** 1.3),
        ("t log", lambda t: t * LG(t)),
    ]
    in_class = {"t log (loglog)^{1.5}": lambda r: r >= 2, "t log^{1.3}": lambda r: 1.3 * (r - 1) > 1, "t log": lambda r: r > 2}
    print("Part 2: explicit weights, exact optimum in sigma:")
    print("  testing ratio without / with excursions (largest over the tried parameters); (Lemma A sum); [largest Lemma B sum, must be <= 2]")
    for name, Phi in fam:
        for rho in (2.0, 3.0):
            line = []
            for N in (10, 40, 100, 160, 240) if rho == 2.0 else (10, 40, 100, 160):  # 4^{rho N} must stay below 1e308
                phi = lambda h: float(Phi(np.array(B ** h))) / B ** h
                base, la, _ = realise(Phi, rho, N, lambda h: 0.0)
                best, lb = 0.0, 0.0
                for c in (1.0, 6.0, 40.0):
                    for q in (0.0, 1.0):
                        f = lambda h: min(0.45, c * (1 + math.log(phi(h))) ** q / phi(h) ** (rho - 1))
                        r = realise(Phi, rho, N, f)
                        best, lb = max(best, r[0]), max(lb, r[2])
                line.append(f"N={N}: {base:.2f}/{best:.2f} ({la:.2f}) [{lb:.2f}]")
            flag = "in (I_rho)    " if in_class[name](rho) else "NOT in (I_rho)"
            print(f"  rho={rho:3.1f} {name:22s} {flag} " + "  ".join(line), flush=True)


# ------------------------------------------------------------------ Part 3
def part3():
    print("Part 3: int |Hv|^rho u dx / v(R) for v = 2^N 1_[0,2^-N), and the integral of (t/Phi)^{rho-1} dt/t up to 2^N")
    L = lambda t: np.log(math.e + t)
    fam = [("t log", lambda t: t * L(t), 1.0), ("t log^{1.5}", lambda t: t * L(t) ** 1.5, 1.5), ("t^2", lambda t: t * t, math.inf)]
    for name, Phi, power in fam:
        for rho in (2.0, 1.5, 3.0):
            res = []
            for N in (10, 40, 160, 640):
                def inv(s):  # Phi^{-1}(s)
                    lo, hi = 0.0, max(2.0, s)
                    while float(Phi(np.array(hi))) < s:
                        hi *= 2
                    for _ in range(200):
                        m = (lo + hi) / 2
                        lo, hi = (m, hi) if float(Phi(np.array(m))) < s else (lo, m)
                    return hi
                # i = N-j, |Q_j| = 2^{i-N}; g_i = (Phi^{-1}(2^i)/2^i)^{rho-1}, so <u>_{Q_j} = (2^{i-N})^{rho-1} g_i,
                # and u = 2<u>_{Q_j} - <u>_{Q_{j+1}} on Q_j minus Q_{j+1}; there x = 2^{i-N} z, z in [1/2,1)
                g = [(inv(2.0 ** i) / 2.0 ** i) ** (rho - 1) for i in range(N + 1)]
                z = 0.5 + (np.arange(400) + 0.5) / 800
                tot = 0.0
                for i in range(1, N + 1):
                    hv = np.abs(np.log1p(-(2.0 ** -i) / z)) * 2.0 ** i / math.pi
                    tot += (2 * g[i] - 2.0 ** (-(rho - 1)) * g[i - 1]) * 0.5 * float((hv ** rho).mean())
                t = np.geomspace(1, 2.0 ** N, 20001)
                with np.errstate(over="ignore"):
                    f = (t / Phi(t)) ** (rho - 1)
                integ = float(((f[1:] + f[:-1]) / 2 * np.diff(np.log(t))).sum())
                res.append(f"N={N}: {tot:7.3f} ({integ:7.3f})")
            flag = "in (I_rho)    " if power * (rho - 1) > 1 else "NOT in (I_rho)"
            print(f"  rho={rho:3.1f} {name:12s} {flag} " + "  ".join(res), flush=True)


if __name__ == "__main__":
    part1()
    part1_random()
    part2()
    with np.errstate(over="ignore"):  # t^2 overflows for t > 1e154; the quotient t/Phi(t) is then 0
        part3()
