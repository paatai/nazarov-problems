# Curated by Paata Ivanisvili
"""ADDITION OF THE AUDITOR (not part of the audited claims): condition (H) of Proposition 7 for further pairs (d,k).

(H) allows any finite number of phases, so every step of length 1/200 may be its own phase.  Rule: activate a type with the
smallest list and, among those, with the most uncoloured neighbours, among the types whose density certainly survives the step
(z_T (1 - a w) - (h/a) w >= THR; start: type (d,k)).
The rule only proposes the type; what is verified, in outward rounded interval arithmetic (certificate_audit.py), is S > 0,
h > 0, z_T > 0 on every closed step, and B < 0 at the end.  Consequence with Proposition 7: chi_IID(T_d) <= k, and by
monotonicity in d (attach pendant branches with fresh labels) chi_IID(T_e) <= k for all 3 <= e <= d.
Usage: extension.py d k [d k ...]"""
import json
import sys
from fractions import Fraction as Fr
from certificate_audit import I, ONE, ZERO, compare_with_text, model


def certify_greedy(d, k, w=Fr(1, 200), J=20, thr=Fr(3, 10000), smax=8):
    compare_with_text(d, k)
    types, ix, E, S, h, B = model(d, k); n = len(types)
    order = sorted([t for t in types if t[0] > 0], key=lambda t: (t[1], -t[0])); cache = {}
    W = [I.of(w ** j) for j in range(J + 2)]; fact = 1
    for j in range(1, J + 2): fact *= j
    INV = [None] + [I.of(Fr(1, j)) for j in range(1, J + 1)]

    def matrix(T0):
        if T0 not in cache:
            i0 = ix[T0]; M = [[E[i][j] - (h[j] / T0[0] if i == i0 else 0) for j in range(n)] for i in range(n)]
            assert all(M[i][j] >= 0 for i in range(n) for j in range(n) if i != j and i != i0)
            norm = max(sum(abs(M[i][j]) for i in range(n)) for j in range(n)); assert norm * w < Fr(1, 2)
            cache[T0] = ([[(j, I.of(M[i][j])) for j in range(n) if M[i][j]] for i in range(n)], 2 * (norm * w) ** (J + 1) / fact)
        return cache[T0]

    z = [ZERO] * n; z[ix[(d, k)]] = I.of(1); s = Fr(0); low = [None, None, None]; phases = []
    sc = [(i, I.of(S[i])) for i in range(n) if S[i]]; hc = [(i, I.of(h[i])) for i in range(n) if h[i]]; bc = [(i, I.of(B[i])) for i in range(n) if B[i]]
    smx, hmx = max(map(abs, S)), max(map(abs, h))
    while s < smax:
        hz = sum((m * z[i] for i, m in hc), ZERO).high()
        T0 = next((t for t in order if z[ix[t]].low() * (1 - t[0] * w) - hz / t[0] * w >= thr), (d, k)); nz, tail_c = matrix(T0)
        tail = tail_c * Fr(sum(v.mag() for v in z), ONE); terms = [z]
        for j in range(1, J + 1):
            prev = terms[-1]; cur = []
            for i in range(n):
                lo = hi = 0                          # sum of interval products, rounded outwards once
                for (jj, m) in nz[i]:
                    x = prev[jj]
                    if x.lo == 0 == x.hi: continue
                    p = (m.lo * x.lo, m.lo * x.hi, m.hi * x.lo, m.hi * x.hi); lo += min(p); hi += max(p)
                cur.append(I(lo >> 160, -((-hi) >> 160)) * INV[j])
            terms.append(cur)
        def lower(cc, cmax):
            tot = None
            for j, t in enumerate(terms):
                acc = ZERO
                for i, m in cc: acc = acc + m * t[i]
                if j == 0: tot = acc.low()
                elif acc.lo < 0: tot += acc.low() * w ** j
            return tot - cmax * tail
        lb = (lower(sc, smx), lower(hc, hmx), lower([(ix[T0], I.of(1))], 1))
        assert min(lb) > 0, (d, k, T0, float(s), [float(x) for x in lb])
        low = [x if y is None else min(x, y) for x, y in zip(lb, low)]
        tI = I.of(tail); tI = I(-tI.hi, tI.hi); z = [sum((terms[j][i] * W[j] for j in range(J + 1)), tI) for i in range(n)]
        s += w
        if phases and phases[-1][0] == T0: phases[-1][1] += w
        else: phases.append([T0, w])
        b = sum((m * z[i] for i, m in bc), ZERO)
        if b.high() < 0:
            print(f"(d,k) = ({d},{k}): (H) holds with {len(phases)} phases, total length {float(s):.3f}: S >= {float(low[0]):.4f}, h >= {float(low[1]):.4f}, z_T >= {float(low[2]):.5f}, B(end) <= {float(b.high()):.5f}", flush=True)
            return phases
    raise AssertionError((d, k, "no end reached"))


if __name__ == "__main__":
    a = list(map(int, sys.argv[1:])) or [9, 5, 13, 6]; out = {}
    for d, k in zip(a[::2], a[1::2]):
        out[f"{d},{k}"] = [[list(t), [l.numerator, l.denominator]] for t, l in certify_greedy(d, k)]
    json.dump(out, open("extension_phases.json", "w"))       # [[type], [numerator, denominator of the length]], for a second check
