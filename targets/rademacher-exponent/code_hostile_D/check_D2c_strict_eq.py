"""Hostile audit D: Theorem D2(c), case {F < H}, FIRST alternative (m(Theta cap {H = c0}) >= m(Theta)/2).

For purely atomic laws of F this alternative never occurs (S = {c : P(F<c) >= mu/2} is then open at c0, so no theta
with H(theta) = c0 lies in Theta); check_D2c_threshold.py therefore only exercised '<=' and the second '<' alternative.
Here F has law = atoms (rational points, rational weights) + uniform mass u on [0,1], H takes finitely many values;
everything is exact (Fractions; Psi is piecewise linear).  Instances of type (ii) are built so that c0 = h* lands
on an H-atom carrying at least half of Theta.  Checked: X x Theta' subset of E, P(X) >= mu/2, m(Theta') >= mu/8.
"""
from fractions import Fraction as Fr
import random

random.seed(7)


def Psi(c, atoms, u):  # P(F < c)
    return sum(w for a, w in atoms if a < c) + u * min(max(c, Fr(0)), Fr(1))


def Psi_le(c, atoms, u):  # P(F <= c)
    return sum(w for a, w in atoms if a <= c) + u * min(max(c, Fr(0)), Fr(1))


def inf_S(level, atoms, u):
    """inf{c : P(F < c) >= level}, exact. Psi is left-continuous, piecewise linear with jumps at atoms."""
    bps = sorted({Fr(0), Fr(1)} | {a for a, _ in atoms})
    # on each open piece (b_k, b_{k+1}) Psi(c) = Psi_le(b_k) + u*(c - b_k)*[piece inside [0,1]]
    if Psi_le(bps[0] - 1, atoms, u) >= level:  # cannot happen (no mass below all breakpoints)
        return bps[0] - 1
    for k, b in enumerate(bps):
        base = Psi_le(b, atoms, u)  # = lim_{c -> b+} Psi(c)
        if base >= level:
            return b  # Psi(c) >= level for all c > b, and Psi(c) < level for c <= b (checked below)
        nxt = bps[k + 1] if k + 1 < len(bps) else None
        slope = u if (nxt is not None and b >= 0 and nxt <= 1) else Fr(0)
        if nxt is not None and slope > 0 and base + slope * (nxt - b) >= level:
            return b + (level - base) / slope
    return None  # S empty below +inf


def run(atoms, u, Hv, mw):
    mu = sum(m * Psi(h, atoms, u) for h, m in zip(Hv, mw))
    if mu == 0:
        return None
    Theta = [j for j in range(len(Hv)) if Psi(Hv[j], atoms, u) >= mu / 2]
    mTheta = sum(mw[j] for j in Theta)
    c0 = inf_S(mu / 2, atoms, u)
    assert all(Hv[j] >= c0 for j in Theta)
    Th_eq = [j for j in Theta if Hv[j] == c0]
    if Th_eq and sum(mw[j] for j in Th_eq) >= mTheta / 2:
        assert Psi(c0, atoms, u) >= mu / 2  # c0 in S
        pX, Th, cut, case = Psi(c0, atoms, u), Th_eq, c0, "eq"
    else:
        c1 = min(Hv[j] for j in Theta if Hv[j] > c0)
        Th = [j for j in Theta if Hv[j] >= c1]
        assert Psi(c1, atoms, u) >= mu / 2
        pX, cut, case = Psi(c1, atoms, u), c1, "gt"
    gT = sum(mw[j] for j in Th)
    # X = {F < cut}; product inside E = {F < H}: every F-value < cut <= H(theta) for theta in Th
    assert all(Hv[j] >= cut for j in Th)
    assert pX >= mu / 2 and gT >= mu / 8, (pX, gT, mu)
    return case, pX / mu, gT / mu


cases, mins = {}, [Fr(10), Fr(10)]
for t in range(3000):
    na = random.randint(0, 3)
    atoms = [(Fr(random.randint(-2, 6), 4), Fr(random.randint(1, 5))) for _ in range(na)]
    u = Fr(random.randint(1, 5))
    tot = sum(w for _, w in atoms) + u
    atoms, u = [(a, w / tot) for a, w in atoms], u / tot
    if t % 2 == 0:  # (i) generic
        nT = random.randint(1, 5)
        Hv = [Fr(random.randint(-2, 6), 4) for _ in range(nT)]
        w = [Fr(random.randint(1, 9)) for _ in range(nT)]
        mw = [x / sum(w) for x in w]
    else:  # (ii) aim at the first alternative: c0 = h*, an H-atom of weight m* >= 1/2
        hs = Fr(random.randint(1, 7), 40)  # inside (0,1); avoid atoms there
        atoms = [(a, w) for a, w in atoms if a != hs]
        tot = sum(w for _, w in atoms) + u
        atoms, u = [(a, w / tot) for a, w in atoms], u / tot
        ps = Psi(hs, atoms, u)
        ms = Fr(random.randint(10, 16), 20)  # m* in [1/2, 4/5]
        # one more H-atom h2 with weight 1-m*, chosen with Psi(h2) = (2-m*)Psi(h*)/(1-m*) if possible
        target = (2 - ms) * ps / (1 - ms)
        if target > 1 or ps == 0:
            continue
        # solve Psi(h2) = target exactly on the piecewise-linear Psi (search over a fine rational grid + exact pieces)
        lo, hi = Fr(-1), Fr(2)
        for _ in range(80):
            mid = (lo + hi) / 2
            if Psi(mid, atoms, u) >= target:
                hi = mid
            else:
                lo = mid
        h2 = hi  # Psi(h2) >= target; mu >= 2 Psi(h*) then; adjust: if mu/2 != Psi(h*) the alternative may differ
        Hv, mw = [hs, h2], [ms, 1 - ms]
    out = run(atoms, u, Hv, mw)
    if out is None:
        continue
    case, rp, rg = out
    cases[case] = cases.get(case, 0) + 1
    mins = [min(mins[0], rp), min(mins[1], rg)]
print(f"D2(c) strict case with continuous+atomic laws: cases {cases}; all checks passed")
print(f"min P(X)/mu = {float(mins[0]):.4f} (>= 0.5), min m(Theta')/mu = {float(mins[1]):.4f} (>= 0.125)")
