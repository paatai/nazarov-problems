"""Hostile-audit sanity checks for constructor_A.md (zygmund-union).

Each check tests an inequality or combinatorial claim on random or adversarial
instances and reports the worst case found next to the claimed bound.
Run: python3 audit_checks.py  (about a minute; numpy only).
"""
import math
from collections import Counter

import numpy as np

rng = np.random.default_rng(20261207)


def R_of(S):
    """R(S) = max over r != 0 of the number of ordered pairs with difference r."""
    S = sorted(set(int(x) for x in S))
    c = Counter()
    for i, x in enumerate(S):
        for y in S[:i]:
            c[x - y] += 1
    return max(c.values()) if c else 0


def chi_hat(I, G, r):
    """Exact Fourier coefficients of E = union of grid cells [i/G,(i+1)/G), i in I."""
    ind = np.zeros(G)
    ind[I] = 1.0
    F = np.fft.fft(ind)
    r = np.asarray(r)
    out = np.empty(r.shape, dtype=complex)
    z = r == 0
    out[z] = len(I) / G
    rr = r[~z]
    out[~z] = F[rr % G] * (1 - np.exp(-2j * np.pi * rr / G)) / (2j * np.pi * rr)
    return out


def random_grid_set(G, m, kind):
    n = max(1, int(round(m * G)))
    if kind == "cells":
        return np.sort(rng.choice(G, n, replace=False))
    if kind == "arcs":
        k = int(rng.integers(1, 9))
        cuts = np.sort(rng.choice(G, 2 * k, replace=False))
        I = np.concatenate([np.arange(cuts[2 * i], cuts[2 * i + 1]) for i in range(k)])
        return I if len(I) else np.array([0])
    t = np.arange(G) / G
    freqs = rng.integers(1, 40, size=4)
    v = sum(rng.normal() * np.cos(2 * np.pi * f * t + rng.uniform(0, 6.3)) for f in freqs)
    return np.argsort(v)[:n]


def check0_bathtub(G=4096, trials=300):
    worst = -1.0
    for _ in range(trials):
        m = rng.uniform(0.01, 0.99)
        I = random_grid_set(G, m, rng.choice(["cells", "arcs", "level"]))
        m = len(I) / G
        s = np.abs(chi_hat(I, G, np.arange(1, G))).max()
        worst = max(worst, s - math.sin(math.pi * m) / math.pi)
    for m in (0.1, 0.25, 0.5, 0.8):
        r = int(rng.integers(1, 50))
        t = (np.arange(G) + 0.5) / G
        I = np.argsort(-np.cos(2 * np.pi * r * t))[: int(m * G)]
        s = abs(chi_hat(I, G, np.array([r]))[0])
        worst = max(worst, s - math.sin(math.pi * len(I) / G) / math.pi)
    xs = np.linspace(0, math.pi, 100001)
    taylor_ok = bool(np.all(xs - np.sin(xs) >= xs**3 / 12 - 1e-15))
    return f"A0(c): max over sets of s(E) - sin(pi m)/pi = {worst:.2e} (claim <= 0, up to grid error); x - sin x >= x^3/12 on [0,pi]: {taylor_ok}"


def next_prime(n):
    def is_p(x):
        if x < 2:
            return False
        i = 2
        while i * i <= x:
            if x % i == 0:
                return False
            i += 1
        return True
    while not is_p(n):
        n += 1
    return n


def build_A13(As, Bs, dilate=True):
    blocks1, blocks2, Ds, Ns = [], [], [], []
    for A, B in zip(As, Bs):
        d = max(A + B) - min(A + B)
        lo = min(A + B)
        A = [a - lo for a in A]
        B = [b - lo for b in B]
        if dilate:
            prev = set()
            for i in range(len(blocks1)):
                prev |= {Ns[i] + Ds[i] * x for x in blocks1[i] + blocks2[i]}
            delta = {x - y for x in prev for y in prev if x != y}
            D = next_prime(max([d + 1] + [Di + 1 for Di in Ds]))
            while any(z % D == 0 for z in delta):
                D = next_prime(D + 1)
        else:
            D = 1
        N = 4 * sum(Ns[i] + Ds[i] * (max(blocks1[i] + blocks2[i])) for i in range(len(Ns))) + 4 * D * d + 1
        blocks1.append(A)
        blocks2.append(B)
        Ds.append(D)
        Ns.append(N)
    L1 = [Ns[j] + Ds[j] * a for j in range(len(Ns)) for a in blocks1[j]]
    L2 = [Ns[j] + Ds[j] * b for j in range(len(Ns)) for b in blocks2[j]]
    return L1, L2


def check1_A13(trials=200):
    worst_excess, ctrl = -10, 0
    for _ in range(trials):
        J = int(rng.integers(2, 6))
        R = int(rng.integers(1, 4))
        As, Bs = [], []
        base = None
        for j in range(J):
            while True:
                size = int(rng.integers(2, 7))
                A = sorted(set(rng.integers(0, 25, size=size).tolist()))
                B = sorted(set(rng.integers(0, 25, size=size).tolist()) - set(A))
                if len(A) >= 2 and len(B) >= 1 and R_of(A) <= R and R_of(B) <= R:
                    break
            if base is None or rng.random() < 0.5:
                base = (A, B)
            As.append(base[0])
            Bs.append(base[1])
        Rmax = max(max(R_of(A), R_of(B)) for A, B in zip(As, Bs))
        L1, L2 = build_A13(As, Bs, dilate=True)
        worst_excess = max(worst_excess, max(R_of(L1), R_of(L2)) - Rmax)
        M1, M2 = build_A13(As, Bs, dilate=False)
        ctrl = max(ctrl, max(R_of(M1), R_of(M2)) - Rmax)
    return (f"A1.3: max over {trials} instances of R(Lambda_i) - max R(A_j,B_j) = {worst_excess} (claim <= 0); "
            f"control without prime dilations: max excess = {ctrl} (shows the dilations are needed)")


def lac_seq(q0, top, slack):
    x = int(rng.integers(1, 12))
    out = [x]
    while True:
        x = max(int(math.ceil(x * rng.uniform(q0, q0 * slack))), out[-1] + 1)
        if x > top:
            return out
        out.append(x)


def check2_A4(top=10**14):
    lines = []
    for q0 in (1.05, 1.1, 1.3, 1.5, 2.0, 3.0, 5.0):
        Rb = 1 + math.floor(math.log(q0 / (q0 - 1)) / math.log(q0))
        Kb = 1 + math.floor(math.log((3 * q0 - 1) / (q0 - 1)) / math.log(q0))
        wR = wK = 0
        for t in range(6):
            slack = 1.0001 if t % 2 == 0 else 1.3
            L1 = lac_seq(q0, top, slack)
            if t < 4:
                L2 = lac_seq(q0, top, slack)
            else:
                c = rng.uniform(1.0, q0)
                L2 = sorted({int(math.ceil(c * x)) for x in L1})
            L2 = [y for y in sorted(set(L2) - set(L1))]
            L2 = [y for i, y in enumerate(L2) if i == 0 or y >= q0 * L2[i - 1] - 1e-9 * y]
            a1 = np.array(L1, dtype=np.int64)
            a2 = np.array(L2, dtype=np.int64)
            wR = max(wR, R_of(L1), R_of(L2))
            pos = np.searchsorted(a1, a2)
            lo = np.clip(pos - 1, 0, len(a1) - 1)
            hi = np.clip(pos, 0, len(a1) - 1)
            phi = np.where(np.abs(a2 - a1[lo]) <= np.abs(a1[hi] - a2), lo, hi)
            diff = a2[None, :] - a1[:, None]
            unanch = np.arange(len(a1))[:, None] != phi[None, :]
            vals, cnt = np.unique(diff[unanch], return_counts=True)
            if len(cnt):
                wK = max(wK, int(cnt.max()))
        lines.append(f"    q0={q0}: max R(Lambda_i)={wR} (bound R(q0)={Rb}); max K_phi={wK} (bound K(q0)={Kb})")
    return "A4 (nearest-point anchoring, ratio >= q0):\n" + "\n".join(lines)


def check3_A6_components(trials=20000):
    worst = -10
    for _ in range(trials):
        k = int(rng.integers(1, 7))
        cuts = np.sort(rng.uniform(0, 1, 2 * k))
        arcs = [(cuts[2 * i], cuts[2 * i + 1]) for i in range(k)]
        if rng.random() < 0.5:
            arcs = [(a, b) for a, b in arcs if b - a > 1e-9]
        P = int(rng.integers(1, 300))
        gamma = 10 ** rng.uniform(-4, math.log10(0.5))
        white = []
        for i in range(P):
            a, b = i / P, (i + 1) / P
            meas = sum(max(0.0, min(b, y) - max(a, x)) for x, y in arcs)
            if meas >= gamma / P:
                white.append((a, b))
        ivs = sorted(arcs + white)
        merged = []
        for a, b in ivs:
            if merged and a <= merged[-1][1] + 1e-15:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        comps = len(merged)
        if comps > 1 and merged[0][0] <= 1e-15 and merged[-1][1] >= 1 - 1e-15:
            comps -= 1
        e_comps = len(arcs)
        worst = max(worst, comps - e_comps)
    return f"A6 Step 4: over {trials} random k-arc sets and partitions, max (#components of E1) - (#arcs of E) = {worst} (claim <= 0)"


def check4_A71d(G=2**16, trials=400):
    worst = -10
    eq_hits = 0
    t = np.arange(G) / G
    for it in range(trials):
        N = int(rng.integers(1, 40))
        if it < 40:
            Lam = np.array([0, N])
        else:
            Lam = np.unique(np.concatenate([[0, N], rng.integers(0, N + 1, size=int(rng.integers(1, 12)))]))
        c = rng.normal(size=len(Lam)) + 1j * rng.normal(size=len(Lam))
        f = np.exp(2j * np.pi * np.outer(t, Lam)) @ c
        m = rng.uniform(0.05, 0.95)
        thr = np.quantile(np.abs(f), m)
        below = np.abs(f) < thr
        runs = int(np.sum(below & ~np.roll(below, 1)))
        if below.all():
            runs = 1
        worst = max(worst, runs - N)
        eq_hits += int(runs == N)
    return f"A7.1(d): over {trials} trig polynomials with spectrum in [0,N], max (#arcs of {{|f|<c}}) - N = {worst} (claim <= 0); equality N attained {eq_hits} times"


def greedy_ZR(R, size, top):
    S = []
    c = Counter()
    for x in rng.permutation(top)[: 40 * size]:
        x = int(x)
        new = Counter()
        for y in S:
            new[x - y] += 1
            new[y - x] += 1
        if all(c[d] + new[d] <= R for d in new):
            S.append(x)
            c.update(new)
            if len(S) == size:
                break
    return sorted(S)


def check5_A5(G=8192, trials=40):
    worst_S, worst_gap, matching_ok = -1.0, 1.0, True
    for _ in range(trials):
        R = int(rng.integers(1, 3))
        L = int(rng.integers(2, 9))
        L1 = greedy_ZR(R, 30, 600)
        if rng.random() < 0.5:
            L2 = sorted({x + int(rng.integers(1, 2 * L)) for x in L1} - set(L1))
        else:
            L2 = sorted(set(greedy_ZR(R, 30, 600)) - set(L1))
        if R_of(L2) > R:
            continue
        S = set()
        for Li in (L1, L2):
            S |= {x for x in Li for y in Li if 0 < abs(x - y) <= L}
        for Li, Lj in ((L1, L2), (L2, L1)):
            S |= {x for x in Li if sum(1 for y in Lj if abs(x - y) <= L) >= 2}
        worst_S = max(worst_S, len(S) / (4 * R * L * (4 * L + 3)))
        A = [x for x in L1 if x not in S]
        B = [y for y in L2 if y not in S]
        for x in A:
            if sum(1 for y in B if abs(x - y) <= L) > 1:
                matching_ok = False
        for y in B:
            if sum(1 for x in A if abs(x - y) <= L) > 1:
                matching_ok = False
        m = rng.uniform(0.05, 0.9)
        I = random_grid_set(G, m, rng.choice(["cells", "arcs", "level"]))
        m = len(I) / G
        Lam = np.array(sorted(A + B))
        D = Lam[None, :] - Lam[:, None]
        ch = chi_hat(I, G, D.ravel()).reshape(D.shape)
        psi = np.where(np.abs(D) <= L, (1 - np.abs(D) / (L + 1)) * ch, 0)
        lam_min = np.linalg.eigvalsh((psi + psi.conj().T) / 2).min()
        s = np.abs(chi_hat(I, G, np.arange(1, G))).max()
        worst_gap = min(worst_gap, lam_min - (m - s))
    return (f"A5: max |S| / (4RL(4L+3)) = {worst_S:.3f} (claim <= 1); matching property after removing S: {matching_ok}; "
            f"min over instances of lambda_min(Fejer form on Lambda\\S) - (m - s(E)) = {worst_gap:.2e} (claim >= 0)")


def check6_A3(G=4096, trials=60):
    worst_hs, worst_diag = 0.0, 1e9
    for _ in range(trials):
        R = int(rng.integers(1, 3))
        J = int(rng.integers(2, 5))
        Gam = np.array(greedy_ZR(R, 25, 400))
        shifts = np.sort(rng.choice(10**6, J, replace=False))
        m = rng.uniform(0.05, 0.9)
        I = random_grid_set(G, m, rng.choice(["cells", "arcs", "level"]))
        m = len(I) / G
        hs = 0.0
        D = Gam[None, :] - Gam[:, None]
        off = D != 0
        for j in range(J):
            for k in range(J):
                vals = chi_hat(I, G, (D + shifts[k] - shifts[j])[off])
                hs += float(np.sum(np.abs(vals) ** 2))
        worst_hs = max(worst_hs, hs / (J * J * R * m))
        Gm = chi_hat(I, G, (shifts[None, :] - shifts[:, None]).ravel()).reshape(J, J)
        lam = np.linalg.eigvalsh((Gm + Gm.conj().T) / 2).min()
        rho = m / 2 * (m / 28) ** (2 * J - 2)
        if J == 2:
            rho = max(rho, math.pi**2 * m**3 / 12)
        worst_diag = min(worst_diag, lam / rho)
    return (f"A3: max HS^2 / (J^2 R mu(E)) = {worst_hs:.3f} (claim <= 1); "
            f"min lambda_min(J-term Gram on E) / rho_J(m) = {worst_diag:.3g} (claim >= 1)")


if __name__ == "__main__":
    for chk in (check0_bathtub, check1_A13, check2_A4, check3_A6_components, check4_A71d, check5_A5, check6_A3):
        print(chk(), flush=True)
