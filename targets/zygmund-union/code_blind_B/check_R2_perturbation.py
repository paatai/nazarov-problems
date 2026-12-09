"""Sanity check (numerical, not a proof) of the two Fourier estimates used in the proof of R2.

E = {x : D1 x in F1} ∩ {x : D2 x in H},  E1 = {x : D1 x in F1},  q = D2/D1,  d <= D2/2.
Claims checked on random instances (F1 = union of k1 arcs, H = union of random intervals):
  (i)  |chi_E^(r) - mu(H) chi_E1^(r)| <= k1/(sqrt(3) q)        for 0 < |r| <= d, D1 | r;
       chi_E^(r) = chi_E1^(r) = 0 if D1 does not divide r;
  (ii) |mu(E) - mu(H) mu(F1)| <= k1/(2 sqrt(3) q).
Also checks the consequence |int_E |f|^2 - mu(H) int_E1 |f|^2| <= ||w||_2 ||f||_4^2 for random f.
Intervals are handled exactly; Fourier coefficients of unions of intervals are computed in closed form.
"""
import numpy as np

rng = np.random.default_rng(12345)


def union_intervals(ivs):
    """Union of intervals [a,b] (0 <= a < b <= 1) -> sorted disjoint list."""
    ivs = sorted(ivs)
    out = []
    for a, b in ivs:
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [tuple(t) for t in out]


def to_unit(ivs):
    """Reduce arcs given on R (length < 1) to [0,1)."""
    out = []
    for a, b in ivs:
        a0 = a % 1.0
        b0 = a0 + (b - a)
        if b0 <= 1:
            out.append((a0, b0))
        else:
            out.append((a0, 1.0))
            out.append((0.0, b0 - 1))
    return union_intervals(out)


def preimage(ivs, D):
    return union_intervals([((a + j) / D, (b + j) / D) for j in range(D) for a, b in ivs])


def intersect(I, J):
    out = []
    i = j = 0
    while i < len(I) and j < len(J):
        a = max(I[i][0], J[j][0])
        b = min(I[i][1], J[j][1])
        if a < b:
            out.append((a, b))
        if I[i][1] < J[j][1]:
            i += 1
        else:
            j += 1
    return out


def fourier(ivs, r):
    if r == 0:
        return sum(b - a for a, b in ivs)
    a = np.array([t[0] for t in ivs])
    b = np.array([t[1] for t in ivs])
    return np.sum((np.exp(-2j * np.pi * r * b) - np.exp(-2j * np.pi * r * a)) / (-2j * np.pi * r))


worst_i = worst_ii = worst_f = 0.0
for trial in range(300):
    k1 = int(rng.integers(1, 6))
    D1 = int(rng.integers(1, 5))
    q = int(rng.integers(2, 40))
    D2 = D1 * q
    d = D2 // 2
    # F1: k1 random arcs
    F1 = to_unit([(c, c + l) for c, l in zip(rng.random(k1), rng.random(k1) * 0.6 / k1 + 0.02)])
    k1_eff = len(F1) + (1 if (F1 and F1[0][0] == 0.0 and F1[-1][1] == 1.0) else 0)  # wrap-around split
    # H: arbitrary union of many random intervals (fine texture)
    nh = int(rng.integers(1, 30))
    H = to_unit([(c, c + l) for c, l in zip(rng.random(nh), rng.random(nh) * 0.08)])
    E1 = preimage(F1, D1)
    E = intersect(E1, preimage(H, D2))
    muH = fourier(H, 0)
    muF1 = fourier(F1, 0)
    # (ii)
    err0 = abs(fourier(E, 0) - muH * muF1)
    worst_ii = max(worst_ii, err0 / (k1 / (2 * np.sqrt(3) * q)))
    # (i)
    w = {}
    for r in range(-d, d + 1):
        if r == 0:
            continue
        val = fourier(E, r) - muH * fourier(E1, r)
        if r % D1:
            assert abs(fourier(E, r)) < 1e-9 and abs(fourier(E1, r)) < 1e-9
        else:
            worst_i = max(worst_i, abs(val) / (k1 / (np.sqrt(3) * q)))
        w[r] = val
    w[0] = fourier(E, 0) - muH * fourier(E1, 0)
    # consequence for a random f with spectrum in a random subset of [0, d]
    Lam = np.sort(rng.choice(np.arange(d + 1), size=min(d + 1, int(rng.integers(1, 12))), replace=False))
    c = rng.normal(size=len(Lam)) + 1j * rng.normal(size=len(Lam))
    # quadratic forms via Fourier coefficients
    QE = sum(c[a] * np.conj(c[b]) * fourier(E, Lam[b] - Lam[a]) for a in range(len(Lam)) for b in range(len(Lam)))
    QE1 = sum(c[a] * np.conj(c[b]) * fourier(E1, Lam[b] - Lam[a]) for a in range(len(Lam)) for b in range(len(Lam)))
    u = {}
    for a in range(len(Lam)):
        for b in range(len(Lam)):
            r = Lam[a] - Lam[b]
            u[r] = u.get(r, 0) + c[a] * np.conj(c[b])
    f4sq = np.sqrt(sum(abs(t) ** 2 for t in u.values()))
    wn = np.sqrt(sum(abs(w[r]) ** 2 for r in w if abs(r) <= d))
    lhs = abs(QE - muH * QE1)
    worst_f = max(worst_f, lhs / (wn * f4sq + 1e-300))

print("max ratio in (i)  [must be <= 1]:", worst_i)
print("max ratio in (ii) [must be <= 1]:", worst_ii)
print("max ratio |int_E|f|^2 - mu(H) int_E1|f|^2| / (||w|| ||f||_4^2) [must be <= 1]:", worst_f)
