"""Hostile audit B: independent numerical attack on Proposition F (constructor_B.md, B2).

Claim (step (i)): for E = F1 n {Dx in H}, F1 a union of k1 arcs, H measurable, D >= 2 diam(Lambda),
    || T_E - mu(H) T_F1 ||  <=  K mu(H)^{1/2} (2 diam Lambda + 1)^{1/2} / D,   K = (4/sqrt3) k1 (1+R)^{1/2}
on L^2_Lambda, Lambda = Lambda1 u Lambda2 disjoint with R(Lambda_i) <= R.  Step (ii): for D1 | D2 the constant of
{D1 x in F1} n {D2 x in H} equals the max over residues rho mod D1 of the constant of G = F1 n {(D2/D1) y in H}
on Lambda'_rho = (Lambda n (rho + D1 Z) - rho)/D1.

Own code: chi_E^ is computed directly from the geometry of E (intersection of interval lists), not from the
Fourier-series identity used in the proof.  H is (a) random arcs, (b) chosen adversarially: alternate between
f = top eigenvector of +-(T_E - mu(H) T_F1) and H = super/sub-level set (of the prescribed measure) of the
periodization w_f(y) = (1/D) sum_j (chi_F1 |f|^2)((y + j)/D), which maximizes <(T_E - mu(H)T_F1) f, f> over H
for fixed f.  The final norm is always recomputed exactly for the final H (a union of grid cells).
"""
import numpy as np
from itertools import combinations

rng = np.random.default_rng(2026)


def Rmax(S):
    c = {}
    for x, y in combinations(sorted(S), 2):
        c[y - x] = c.get(y - x, 0) + 1
    return max(c.values()) if c else 0


def greedy_set(n, Rcap, lo, hi, forbid):
    """Random subset of [lo, hi) with R <= Rcap, avoiding forbid."""
    S = []
    tries = 0
    while len(S) < n and tries < 20000:
        tries += 1
        x = int(rng.integers(lo, hi))
        if x in forbid or x in S:
            continue
        if Rmax(S + [x]) <= Rcap:
            S.append(x)
    return sorted(S)


def hat_intervals(lo, hi, r):
    """chi^(r) = int e(-r x) dx over the union of disjoint intervals [lo_i, hi_i) (real line, inside [0, 1))."""
    r = np.asarray(r, dtype=float)
    out = np.zeros(r.shape, dtype=complex)
    nz = r != 0
    out[~nz] = np.sum(hi - lo)
    rr = r[nz][:, None]
    out[nz] = np.sum((np.exp(-2j * np.pi * rr * lo[None, :]) - np.exp(-2j * np.pi * rr * hi[None, :])), axis=1) / (
        2j * np.pi * r[nz])
    return out


def gram(lo, hi, lam):
    d = lam[:, None] - lam[None, :]
    vals, inv = np.unique(d, return_inverse=True)
    return hat_intervals(lo, hi, vals)[inv].reshape(d.shape)


def intersect(I1, I2):
    """Intersection of two sorted lists of disjoint intervals in [0, 1)."""
    out = []
    i = j = 0
    while i < len(I1) and j < len(I2):
        a, b = max(I1[i][0], I2[j][0]), min(I1[i][1], I2[j][1])
        if b > a:
            out.append((a, b))
        if I1[i][1] < I2[j][1]:
            i += 1
        else:
            j += 1
    return out


def preimage(H, D):
    """{x in [0,1) : D x mod 1 in H}, H a sorted list of intervals in [0, 1)."""
    return [((j + a) / D, (j + b) / D) for j in range(D) for (a, b) in H]


def random_arcs(k, total=None):
    pts = np.sort(rng.random(2 * k))
    I = [(pts[2 * i], pts[2 * i + 1]) for i in range(k)]
    return I


def arr(I):
    return np.array([a for a, _ in I]), np.array([b for _, b in I])


def errnorm(lam, F1, H, D):
    E = intersect(sorted(F1), preimage(sorted(H), D))
    loE, hiE = arr(E)
    lo1, hi1 = arr(F1)
    muH = sum(b - a for a, b in H)
    M = gram(loE, hiE, lam) - muH * gram(lo1, hi1, lam)
    M = (M + M.conj().T) / 2
    w, V = np.linalg.eigh(M)
    return M, w, V, muH, E


def cells_to_intervals(mask, G):
    out, j = [], 0
    while j < G:
        if mask[j]:
            k = j
            while k < G and mask[k]:
                k += 1
            out.append((j / G, k / G))
            j = k
        else:
            j += 1
    return out


def adversarial_H(lam, F1, D, h, G=4096, iters=12, sign=+1):
    """Maximize sign * <(T_E - h T_F1) f, f> over H (union of h*G cells) and unit f."""
    nc = int(round(h * G))
    H = cells_to_intervals(np.arange(G) < nc, G)
    best = (-1, None)
    y = (np.arange(G) + 0.5) / G
    for it in range(iters):
        M, w, V, muH, _ = errnorm(lam, F1, H, D)
        val = max(abs(w[0]), abs(w[-1]))
        if val > best[0]:
            best = (val, H)
        f = V[:, -1] if sign > 0 else V[:, 0]
        # periodization w_f(y) = (1/D) sum_j chi_F1((y + j)/D) |f((y + j)/D)|^2
        wf = np.zeros(G)
        for j in range(D):
            x = (y + j) / D
            inF1 = np.zeros(G, dtype=bool)
            for a, b in F1:
                inF1 |= (x >= a) & (x < b)
            fx = np.exp(2j * np.pi * np.outer(x, lam)) @ f
            wf += inF1 * np.abs(fx) ** 2
        wf /= D
        idx = np.argsort(-sign * wf)[:nc]
        mask = np.zeros(G, dtype=bool)
        mask[idx] = True
        H = cells_to_intervals(mask, G)
    return best


def bound(lam, k1, R, muH, D):
    diam = int(lam.max() - lam.min())
    return (4 / np.sqrt(3)) * k1 * np.sqrt(1 + R) * np.sqrt(muH) * np.sqrt(2 * diam + 1) / D


worst = {}
log = []
cases = []
# (A) random spectra of various densities, R in {1, 2, 3}
for t in range(18):
    Rc = [1, 2, 3][t % 3]
    n = int(rng.integers(4, 9))
    span = int(rng.integers(12, 80))
    L1 = greedy_set(n, Rc, 0, span, set())
    L2 = greedy_set(n, Rc, 0, span, set(L1))
    cases.append(("random R<=%d" % Rc, L1, L2))
# (B) dense progression split as Sidon u (R<=2) (worst case for local multiplicity)
cases.append(("[0,9) split", [0, 1, 4, 6], [2, 3, 5, 7, 8]))
# (C) sparse: two elements at each end, diam large, #Lambda = 4
cases.append(("sparse ends", [0, 200], [1, 199]))

for name, L1, L2 in cases:
    assert not set(L1) & set(L2)
    lam = np.array(sorted(set(L1) | set(L2)), dtype=float)
    R = max(Rmax(L1), Rmax(L2))
    diam = int(lam.max() - lam.min())
    for k1 in (1, 2):
        F1 = sorted(random_arcs(k1))
        for D in (2 * diam, 2 * diam + 1, 4 * diam):
            # random H with many arcs
            H = sorted(random_arcs(int(rng.integers(30, 300))))
            # make intervals disjoint
            Hm = []
            for a, b in H:
                if Hm and a < Hm[-1][1]:
                    Hm[-1] = (Hm[-1][0], max(b, Hm[-1][1]))
                else:
                    Hm.append((a, b))
            M, w, V, muH, _ = errnorm(lam, F1, Hm, D)
            ratio_rand = max(abs(w[0]), abs(w[-1])) / bound(lam, k1, R, muH, D)
            # adversarial H at measure 1/2 and 1/4, both signs
            ratio_adv = 0.0
            if D <= 2 * diam + 1 and diam <= 200:
                for h in (0.5, 0.25):
                    for sg in (+1, -1):
                        val, Hb = adversarial_H(lam, F1, D, h, G=2048 if D > 100 else 4096, iters=8, sign=sg)
                        muHb = sum(b - a for a, b in Hb)
                        ratio_adv = max(ratio_adv, val / bound(lam, k1, R, muHb, D))
            key = name.split()[0]
            worst[key] = max(worst.get(key, 0), ratio_rand, ratio_adv)
            log.append("%-14s #L=%2d diam=%3d R=%d k1=%d D=%3d | random H: ratio %.4f | adversarial H: ratio %.4f" % (
                name, len(lam), diam, R, k1, D, ratio_rand, ratio_adv))

for line in log:
    print(line)
print("max ratio (exact norm / proved bound) by case type:", {k: round(v, 4) for k, v in worst.items()})

# Step (ii): residue reduction for D1 | D2
print("\nStep (ii) check: lambda_min(T_E) on L^2_Lambda vs min over residues of lambda_min(T_G) on L^2_Lambda'_rho")
for t in range(6):
    D1 = int(rng.integers(2, 5))
    L1 = greedy_set(6, 1, 0, 40, set())
    L2 = greedy_set(6, 2, 0, 40, set(L1))
    lam = np.array(sorted(set(L1) | set(L2)), dtype=float)
    diam = int(lam.max() - lam.min())
    q = int(np.ceil(2 * diam / D1)) + int(rng.integers(0, 3))
    D2 = D1 * q
    F1 = sorted(random_arcs(2))
    H = sorted(random_arcs(5))
    Hm = []
    for a, b in H:
        if Hm and a < Hm[-1][1]:
            Hm[-1] = (Hm[-1][0], max(b, Hm[-1][1]))
        else:
            Hm.append((a, b))
    # E = {D1 x in F1} n {D2 x in H}
    E = intersect(sorted(preimage(F1, D1)), sorted(preimage(Hm, D2)))
    lo, hi = arr(E)
    lmin_E = np.linalg.eigvalsh(gram(lo, hi, lam))[0]
    G = intersect(F1, preimage(Hm, q))
    lo2, hi2 = arr(G)
    vals = []
    for rho in range(D1):
        sub = lam[np.mod(lam, D1) == rho]
        if len(sub) == 0:
            continue
        lamp = (sub - rho) / D1
        vals.append(np.linalg.eigvalsh(gram(lo2, hi2, lamp))[0])
    print("  D1=%d D2=%d diam=%d: lambda_min(T_E) = %.12e, min_rho = %.12e, |diff| = %.1e, mu(E) = %.6f, mu(G) = %.6f" % (
        D1, D2, diam, lmin_E, min(vals), abs(lmin_E - min(vals)), np.sum(hi - lo), np.sum(hi2 - lo2)))
