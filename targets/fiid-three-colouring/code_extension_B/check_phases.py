# Curated by Paata Ivanisvili
"""Independent check of condition (H) of constructor_A.md, Proposition 7, for a given list of phases (second reader).

Nothing is imported from the other code folders; only the phase list (activated type, length) is read from a json file.
Method (different from certificate.py and certificate_audit.py):
  - integers scaled by 2^-BITS, one l1-error bound for the whole vector, propagated with the logarithmic norm of the matrix;
  - on every step the Taylor polynomial (degree J) of each functional is written in the Bernstein basis of the step; the minimum
    of the Bernstein coefficients minus the error bound is a lower bound on the whole closed step;
  - S is not integrated: the row identity S M = -2 S is checked exactly in each phase, so S(z(s)) = d exp(-2s) > 0.
Usage: check_phases.py phases.json key [key ...]      with key = "d,k"
"""
import json, sys
from fractions import Fraction as Fr
from math import comb, factorial, lcm

BITS = 320; ONE = 1 << BITS; J = 18; W = Fr(1, 200)

def model(d, k):
    """types reachable from (d,k); exposure generator E as a dict of dicts E[target][source]"""
    types = [(d, k)]; E = {}
    for t in types:                       # the list grows while we iterate
        a, c = t
        E.setdefault(t, {})[t] = E.get(t, {}).get(t, Fr(0)) - a
        if a == 0: continue
        moves = [((a - 1, c), Fr(k - c, k))]            # colour not in the list
        if c >= 3: moves.append(((a - 1, c - 1), Fr(c, k)))   # colour in the list; for c = 2 the vertex is coloured at once
        for u, p in moves:
            if p == 0: continue
            if u not in types: types.append(u)
            E.setdefault(u, {})[t] = E.get(u, {}).get(t, Fr(0)) + a * p
    types.sort(key=lambda t: (-t[0], -t[1]))
    return types, E

def functionals(types, k):
    S = [Fr(a) for a, c in types]
    h = [Fr(a) - (Fr(2, k) * a * (a - 1) if c == 2 else 0) for a, c in types]
    B = [Fr(a * (a - 2)) for a, c in types]
    return S, h, B

def up(x):      # Fraction -> integer multiple of 2^-BITS, rounded up
    return -((-x.numerator * ONE) // x.denominator)

def check(d, k, phases):
    types, E = model(d, k); n = len(types); ix = {t: i for i, t in enumerate(types)}
    S, h, B = functionals(types, k)
    cache = {}
    def phase_data(T):
        if T not in cache:
            i0 = ix[T]; aT = T[0]; assert aT >= 1
            M = [[E.get(types[i], {}).get(types[j], Fr(0)) - (h[j] / aT if i == i0 else 0) for j in range(n)] for i in range(n)]
            for j in range(n): assert sum(S[i] * M[i][j] for i in range(n)) == -2 * S[j]         # S M = -2 S
            for i in range(n):
                for j in range(n): assert i == j or i == i0 or M[i][j] >= 0                         # the fact F3 of the audit
            for j in range(n): assert sum(E.get(types[i], {}).get(types[j], Fr(0)) for i in range(n)) <= 0   # exposure never creates mass
            norm = max(sum(abs(M[i][j]) for i in range(n)) for j in range(n))
            logn = max(M[j][j] + sum(abs(M[i][j]) for i in range(n) if i != j) for j in range(n))
            D = 1
            for r in M:
                for x in r: D = lcm(D, x.denominator)
            rows = [[(j, int(M[i][j] * D)) for j in range(n) if M[i][j]] for i in range(n)]
            u = norm * W; assert u < 1
            tail = u ** (J + 1) / factorial(J + 1) / (1 - u / (J + 2))      # l1 norm of the Taylor remainder, relative to |z|_1
            v = max(logn, Fr(0)) * W; assert v <= 1
            grow = 1 + v + v * v                                            # >= exp(v) for 0<=v<=1
            cache[T] = (rows, D, norm, tail, grow)
        return cache[T]
    z = [0] * n; z[ix[(d, k)]] = ONE; err = Fr(0); s = Fr(0)
    low = {'h': None, 'zT': None}; steps = 0
    Lh = lcm(*[x.denominator for x in h]); hi = [int(x * Lh) for x in h]; hmax = max(abs(x) for x in h)
    zero_mass = None
    for T, length in phases:
        rows, D, norm, tail, grow = phase_data(T); m = length / W; assert m.denominator == 1
        for _ in range(int(m)):
            # Taylor coefficients c_j = M^j z / j!  times W^j, rounded to nearest; rounding error in l1 collected in ulp
            c = [z]; e = Fr(0); esum = Fr(0)
            for j in range(1, J + 1):
                den = D * j * W.denominator; prev = c[-1]; cur = []
                for r in rows:
                    acc = sum(m1 * prev[jj] for jj, m1 in r) * W.numerator
                    cur.append((2 * acc + den) // (2 * den))
                e = e * norm * W / j + Fr(n, 2); esum += e; c.append(cur)
            z1 = sum(abs(v) for v in z)
            loc = esum + z1 * tail                          # error of the polynomial against exp(sM) z on [0,W], in ulp, l1
            tot = err * grow + loc                          # plus the propagated error of z
            def bern(vals, scale):                          # vals: integers (functional of c_j) / scale
                best = None
                for i in range(J + 1):
                    b = sum(Fr(comb(i, j), comb(J, j)) * vals[j] for j in range(i + 1))
                    best = b if best is None or b < best else best
                return best / scale
            lh = (bern([sum(a * b for a, b in zip(hi, cj)) for cj in c], Lh) - hmax * tot) / ONE
            i0 = ix[T]; lz = (bern([cj[i0] for cj in c], 1) - tot) / ONE
            assert lh > 0 and lz > 0, (d, k, T, float(s), float(lh), float(lz))
            low['h'] = lh if low['h'] is None else min(low['h'], lh); low['zT'] = lz if low['zT'] is None else min(low['zT'], lz)
            z = [sum(cj[i] for cj in c) for i in range(n)]
            err = Fr(up(tot / ONE)) if tot >= 1 else Fr(1)       # keep it an integer number of ulp (rounded up)
            s += W; steps += 1
    Bv = (sum(b * v for b, v in zip(B, z)) + max(abs(b) for b in B) * err) / ONE
    import math
    print(f"(d,k)=({d},{k}): {len(phases)} phases, {steps} steps, {n} types, length {s}: h >= {math.floor(float(low['h'])*1e5)/1e5:.5f}, z_T >= {math.floor(float(low['zT'])*1e7)/1e7:.7f}, "
          f"S(end) = d exp(-2s) = {d*math.exp(-2*float(s)):.5f}, B(end) <= {math.ceil(float(Bv)*1e7)/1e7:.7f}, l1 error <= {float(err/ONE):.1e}")
    assert Bv < 0
    return float(Bv)

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    for key in sys.argv[2:]:
        d, k = map(int, key.split(','))
        ph = [(tuple(t), Fr(*l)) for t, l in data[key]]
        check(d, k, ph); print("   CONFIRMED")
