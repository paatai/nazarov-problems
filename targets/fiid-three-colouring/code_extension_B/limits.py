# Curated by Paata Ivanisvili
"""Theorem C of audit_extension_B.md: for the given (d,k) no activation strategy satisfies condition (H) of Proposition 7.

z' = Ez - h(z) sum_t w_t(s) e_t/a_t  (w_t >= 0, sum_t w_t = 1, t over the types with a_t >= 1), z(0) = e_(d,k).
With the row functions G(tau) = h^T exp(E tau), L(tau) = B^T exp(E tau) (exact polynomials in x = exp(-tau) with rational coefficients)
and K = max_t (-G_t/a_t)^+, Lam = max_t (L_t/a_t)^+ :
  h(s) <= phi(s), phi = G_(d,k) + K*phi;   B(s) >= L_(d,k)(s) - int_0^s phi^+(r) Lam(s-r) dr   as long as h >= 0 on [0,s].
The program finds s_1 with phi < 0 at s_1 and proves B > 0 on [0,s_1]; so h >= 0 cannot hold on [0,s_1] and B > 0 as long as h >= 0.

Rigour: on each interval of length DEL the polynomials are bounded through their Bernstein coefficients (exact fractions), then
rounded outwards to multiples of 2^-80; exp(-m DEL) is enclosed by rationals; the convolutions use suprema over the intervals."""
import sys
from fractions import Fraction as Fr
from math import comb, ceil, floor
UN = 1 << 80
def up(x): return -((-x.numerator * UN) // x.denominator)
def dn(x): return (x.numerator * UN) // x.denominator

def model(d, k):
    types = [(d, k)]; moves = {}
    for t in types:
        a, c = t; moves[t] = []
        if a == 0: continue
        for u, p in (((a - 1, c), Fr(k - c, k)), ((a - 1, c - 1), Fr(c, k) if c >= 3 else Fr(0))):
            if p > 0:
                moves[t].append((u, a * p))
                if u not in types: types.append(u)
    types = [t for t in types if t[0] >= 1]
    h = {t: Fr(t[0]) - (Fr(2, k) * t[0] * (t[0] - 1) if t[1] == 2 else 0) for t in types}
    B = {t: Fr(t[0] * (t[0] - 2)) for t in types}
    return types, moves, h, B

def rows(types, moves, init):
    """polynomials in x: component t of init^T exp(E tau), x = exp(-tau); solved by increasing a_t (E lowers a, diagonal -a)"""
    P = {}
    for t in sorted(types, key=lambda t: t[0]):
        a = t[0]; c = [Fr(0)] * (a + 1)
        for u, r in moves[t]:
            if u[0] >= 1:
                for j, v in enumerate(P[u]):
                    if v: c[j] += r * v / (a - j)
        c[a] = init[t] - sum(c)
        P[t] = c
    return P

def bern_max(c, u, v):
    """upper bound of the polynomial sum c_j x^j on [u,v] (0 <= u <= v): maximum of its Bernstein coefficients there"""
    n = len(c) - 1; q = []
    for i in range(n + 1):                      # Taylor coefficients at u, scaled by (v-u)^i
        s = Fr(0)
        for j in range(n, i - 1, -1): s = s * u + c[j] * comb(j, i)
        q.append(s * (v - u) ** i)
    best = None
    for i in range(n + 1):
        b = sum(Fr(comb(i, j), comb(n, j)) * q[j] for j in range(i + 1))
        best = b if best is None or b > best else best
    return best

def exp_neg(x, J=30):                            # rational enclosure of exp(-x), 0 <= x <= 3
    s = t = Fr(1); y = Fr(x)
    for j in range(1, J + 1): t = t * (-y) / j; s += t
    e = abs(t) * y / (J + 1) * 2
    Q = 10 ** 14
    lo = Fr(floor((s - e) * Q), Q); hi = Fr(ceil((s + e) * Q), Q); return max(lo, Fr(0)), min(hi, Fr(1))

def run(d, k, DEL=Fr(1, 1000), smax=3):
    types, moves, h, B = model(d, k); i0 = (d, k)
    G = rows(types, moves, h); L = rows(types, moves, B)
    neg = [Fr(0)]; A = [t[0] for t in types]
    Kb, Lb, Gb, Ll = [], [], [], []             # upper bounds of K, Lam, G_i0 and lower bound of L_i0 on [m DEL,(m+1) DEL]
    M = []; m = 0; bmin = None
    while m * DEL < smax:
        v = exp_neg(m * DEL)[1]; u = exp_neg((m + 1) * DEL)[0]
        Kb.append(up(max([Fr(0)] + [bern_max([-c / t[0] for c in G[t]], u, v) for t in types])))
        Lb.append(up(max([Fr(0)] + [bern_max([c / t[0] for c in L[t]], u, v) for t in types])))
        Gb.append(up(bern_max(G[i0], u, v))); Ll.append(-up(bern_max([-c for c in L[i0]], u, v)))
        i = m; assert DEL * Kb[0] < UN
        Kst = lambda r: max(Kb[r - 1], Kb[r]) if r >= 1 else Kb[0]
        Lst = lambda r: max(Lb[r - 1], Lb[r]) if r >= 1 else Lb[0]
        Ai = Gb[i] + up(DEL * sum(Kst(i - j) * M[j] for j in range(i)) / UN / UN) if i else Gb[0]
        den = 1 - DEL * Fr(Kb[0], UN)
        Mi = max(0, up(Fr(max(Ai, 0), UN) / den)); M.append(Mi)
        phi_up = Ai + up(DEL * Fr(Kb[0], UN) * Fr(Mi, UN))
        if phi_up < 0:
            return m * DEL, bmin
        bi = Ll[i] - up(DEL * sum(Lst(i - j) * M[j] for j in range(i + 1)) / UN / UN)
        lowS = Fr(bi, UN) / (d * exp_neg(2 * m * DEL)[1])           # lower bound of B/S on this interval (S <= S at its left end)
        assert bi > 0, (d, k, float(m * DEL), float(Fr(bi, UN)))
        bmin = lowS if bmin is None or lowS < bmin else bmin
        m += 1
    return None, bmin

if __name__ == "__main__":
    for a in sys.argv[1:]:
        d, k = map(int, a.split(',')[:2]); D = Fr(1, int(a.split(',')[2]) if a.count(',') > 1 else 1000)
        s1, b = run(d, k, D)
        if s1 is None: print(f"(d,k)=({d},{k}): no conclusion (phi stays positive or the bound for B is not positive)", flush=True)
        else: print(f"(d,k)=({d},{k}): for every activation strategy h >= 0 fails before s_1 = {s1} = {float(s1):.4f}, and B >= {floor(b * 1000) / 1000:.3f} S > 0 as long as h >= 0 (step {D}, c rounded down)", flush=True)
