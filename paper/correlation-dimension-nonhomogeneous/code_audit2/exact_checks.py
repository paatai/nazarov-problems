"""Exact checks (rational arithmetic) of the algebraic steps of the paper.

 1. Theorem 2 / Proposition 9: all balanced words of length n = 2, 4, 6 are
    composed with exact fractions, equal maps are merged, and the sum of the
    q-th powers of the merged weights is compared with the lower bound
    sum_w (2+2^q)^L(w) 4^(n-L(w)) used in the proof (q = 2, 3).
 2. Lemma 4.1: Z_{2k}(theta) from the exact recursion of the walk against the bound.
 3. Theorem 1: the merged weights of the four compositions.
 4. Remark 4.2: the 81 compositions, multiplicities 1,2,3,2,1.
 5. Remark 5.1: the two sub-attractors and the line.
 6. Theorem 8: number of first-return words, h_12 = h_21, the six words of length 4.
 7. Corollary 6: the words u_1, u_2, v_1, v_2, the value t_*, and a finite
    certificate T < sigma_q for one commensurable pair with random weights.
"""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
from math import comb
import cmath, math, random


def comp(ms):
    """Composition m_1 o m_2 o ... of affine maps (ratio, translation)."""
    r, t = Q(1), Q(0)
    for a, b in ms:
        t += r * b
        r *= a
    return r, t


print('1. Theorem 2, coincidences of balanced words')
F = {(16, 0): (Q(1, 16), Q(0)), (16, 1): (Q(1, 16), Q(1, 2)),
     (36, 0): (Q(1, 36), Q(1, 4)), (36, 1): (Q(1, 36), Q(3, 4))}
G = {0: (Q(1, 24), Q(0)), 1: (Q(1, 24), Q(1, 2))}
for n in (2, 4, 6):
    gs = [comp([G[e] for e in v])[1] for v in product((0, 1), repeat=n)]
    cnt = defaultdict(int)
    low = {2: 0, 3: 0}
    for w in product((16, 36), repeat=n):
        if w.count(16) != n // 2:
            continue
        S = L = 0
        for x in w:
            L += S == 0
            S += 1 if x == 16 else -1
        for q in low:
            low[q] += (2 + 2**q)**L * 4**(n - L)
        for e in product((0, 1), repeat=n):
            r, t = comp([F[(a, b)] for a, b in zip(w, e)])
            assert r == Q(1, 24**n)
            for g in gs:
                cnt[t + g] += 1
    for q in low:
        s = sum(c**q for c in cnt.values())
        print(f'   n={n} q={q}: sum of q-th powers of multiplicities {s} >= bound {low[q]}  equal: {s == low[q]}')
        assert s >= low[q]

print('2. Lemma 4.1')
for th in (Q(11, 10), Q(3, 2), Q(5, 2), Q(9, 2)):
    d, worst = {0: Q(1)}, None
    for k in range(0, 61):
        z = d.get(0, Q(0))
        bd = 2 * (th - 1) / (2 * th - 1) * (th * th / (2 * th - 1))**k
        assert z >= bd
        worst = float(z / bd)
        for _ in range(2):
            nd = defaultdict(Q)
            for s, p in d.items():
                f = th if s == 0 else 1
                nd[s + 1] += p * f / 2
                nd[s - 1] += p * f / 2
            d = nd
    print(f'   theta={th}: Z_2k >= bound for k <= 60, quotient at k=60: {worst:.6f}')

print('3. Theorem 1: (g_a mu)*(g_b mu\') and the weights p/2, p, p/2')
m = defaultdict(int)
for a, b in product((0, 2), repeat=2):
    m[Q(a, 3) + Q(b, 3)] += 1
print('   translations', {str(k): v for k, v in m.items()})
assert sorted(m.values()) == [1, 1, 2]
for q in (2, 3, 5):                             # beta_q(1/2) < 1
    assert 4**q < 3**(q - 1) * (2 + 2**q)

print('4. Remark 4.2')
f = [(Q(1, 20), Q(i, 5)) for i in range(3)]
g = [(Q(1, 21), Q(11, 20) + Q(j, 5)) for j in range(3)]
nine = [comp([a, b]) for a in f for b in g]
assert all(r == Q(1, 420) for r, _ in nine)
iv = sorted([(t, t + r) for r, t in f + g])
assert iv[0][0] >= 0 and iv[-1][1] <= 1 and all(iv[i][1] < iv[i + 1][0] for i in range(5))
iv = sorted([(t, t + r) for r, t in nine])
assert iv[0][0] >= 0 and iv[-1][1] <= 1 and all(iv[i][1] < iv[i + 1][0] for i in range(8))
m = defaultdict(int)
for (_, s), (_, t) in product(nine, repeat=2):
    m[s + t] += 1
print('   different maps', len(m), ' sum of squares', sum(v * v for v in m.values()), '= 19^2 =', 19**2)
assert len(m) == 25 and sum(v * v for v in m.values()) == 361

print('5. Remark 5.1')
fp = lambda ms: comp(ms)
A0, A1 = fp([F[(16, 0)], F[(36, 0)]]), fp([F[(36, 0)], F[(16, 0)]])
B0, B1 = fp([G[0], G[0]]), fp([G[0], G[1]])
assert A0 == (Q(1, 576), Q(1, 64)) and A1 == (Q(1, 576), Q(1, 4)) and B0 == (Q(1, 576), 0) and B1 == (Q(1, 576), Q(1, 48))
base = A0[1] / (1 - Q(1, 576))
assert base == Q(9, 575) and A1[1] - A0[1] == Q(15, 64) and (A1[1] - A0[1]) / B1[1] == Q(45, 4)
print('   sub-attractors 15/64 K + 9/575 and K/48, slope 45/4: ok')

print('6. Theorem 8')
for j in range(1, 8):
    c = 0
    for w in product((1, -1), repeat=2 * j):
        S, ok = 0, True
        for i, x in enumerate(w):
            S += x
            if S == 0 and i < 2 * j - 1:
                ok = False
                break
        c += ok and S == 0
    Kj = Q(comb(2 * j, j), 4**j * (2 * j - 1))   # -coefficient of t^j in (1-t)^(1/2)
    assert c == 4**j * Kj
print('   4^j K_j first-return words of length 2j, j <= 7: ok')
random.seed(1)
for _ in range(5):
    lam, gam = random.uniform(.05, .33), random.uniform(0, 6.28)
    b = complex(random.gauss(0, 1), random.gauss(0, 1))
    rot = cmath.exp(1j * gam)
    M = {1: (lam * rot, 0), 2: (lam / rot, b)}

    def val(w):
        r, t = 1, 0
        for x in w:
            t += r * M[x][1]
            r *= M[x][0]
        return r, t
    d = (lam * rot - 1) * b
    e0 = 1j * d / abs(d)
    pr = lambda z: (z * e0.conjugate()).real
    assert abs(pr(val((1, 2))[1]) - pr(val((2, 1))[1])) < 1e-12
    vals = {w: pr(val(w)[1]) for w in product((1, 2), repeat=4) if w.count(1) == 2}
    same = [w for w in vals if abs(vals[w] - vals[(1, 2, 1, 2)]) < 1e-12]
    assert sorted(same) == [(1, 2, 1, 2), (1, 2, 2, 1), (2, 1, 1, 2), (2, 1, 2, 1)]
print('   h_12 = h_21; the words 1212, 1221, 2112, 2121 give one map: ok')

print('7. Corollary 6: ratios 2^-2, 2^-3 against 2^-2, 2^-5')
a, bb = [2, 3], [2, 5]
fI = [(Q(1, 4), Q(0)), (Q(1, 8), Q(7, 8))]
gJ = [(Q(1, 4), Q(0)), (Q(1, 32), Q(31, 32))]
k, l = sum(bb), sum(a)
u1, u2, v1, v2 = (0, 1) * k, (1, 0) * k, (0, 1) * l, (1, 0) * l
fu = lambda w: comp([fI[i] for i in w])
gv = lambda w: comp([gJ[i] for i in w])
assert fu(u1)[0] == fu(u2)[0] == gv(v1)[0] == gv(v2)[0] == Q(1, 2**(k * l))
ts = (fu(u1)[1] - fu(u2)[1]) / (gv(v2)[1] - gv(v1)[1])
assert ts != 0 and fu(u1)[1] + ts * gv(v1)[1] == fu(u2)[1] + ts * gv(v2)[1]
print(f'   t_* = {float(ts):.6f}, the two compositions coincide: ok')
# A shorter doubled resonance for the same ratios: ratio 2^-7, u in {001, 010, 100}, v in {01, 10}.
us = [w for w in product((0, 1), repeat=3) if sum(a[i] for i in w) == 7]
vs = [w for w in product((0, 1), repeat=2) if sum(bb[i] for i in w) == 7]
t = (fu(us[0])[1] - fu(us[1])[1]) / (gv(vs[1])[1] - gv(vs[0])[1])


def solve(ps, rs, q):
    lo, hi = 0.0, 50.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(p**q * float(r)**(-mid) for p, r in zip(ps, rs)) < 1:
            lo = mid
        else:
            hi = mid
    return lo


random.seed(7)
for q in (1.3, 2, 3.5, 8):
    p1, p2 = random.uniform(.3, .7), random.uniform(.3, .7)
    p, pp = (p1, 1 - p1), (p2, 1 - p2)
    tau, tau2 = solve(p, [m_[0] for m_ in fI], q), solve(pp, [m_[0] for m_ in gJ], q)
    sig = tau + tau2
    P = [p[i]**q * 2**(a[i] * tau) for i in (0, 1)]
    PP = [pp[j]**q * 2**(bb[j] * tau2) for j in (0, 1)]
    assert abs(sum(P) - 1) < 1e-12 and abs(sum(PP) - 1) < 1e-12
    # tilted law of the first meeting with contraction <= rho = 2^-7: reading order of Section 6.4
    st, law = {(0, 0): 1.0}, defaultdict(float)
    for _ in range(2000):
        nx = defaultdict(float)
        for (A, B), w in st.items():
            if A < B:
                for i in (0, 1): nx[(A + a[i], B)] += w * P[i]
            elif A > B:
                for j in (0, 1): nx[(A, B + bb[j])] += w * PP[j]
            elif A >= 7:
                law[A] += w
            else:
                for i in (0, 1):
                    for j in (0, 1): nx[(A + a[i], B + bb[j])] += w * P[i] * PP[j]
        st = nx
        if sum(st.values()) < 1e-15: break
    w1 = p[us[0][0]] * p[us[0][1]] * p[us[0][2]] * pp[vs[0][0]] * pp[vs[0][1]]
    w2 = p[us[1][0]] * p[us[1][1]] * p[us[1][2]] * pp[vs[1][0]] * pp[vs[1][1]]
    G_ = ((w1 + w2)**q - w1**q - w2**q) * 2**(7 * sig)
    lo, hi = sig - 5, sig                       # T: sum over S' of P_u P'_v 2^(A(T-sigma)) + G 2^(7(T-sigma)) = 1
    for _ in range(200):
        mid = (lo + hi) / 2
        if sum(v * 2.0**(A * (mid - sig)) for A, v in law.items()) + G_ * 2.0**(7 * (mid - sig)) < 1: lo = mid
        else: hi = mid
    print(f'   q={q}: weights {p1:.3f}, {p2:.3f}; mass of S {sum(law.values()):.12f}; gain G={G_:.3e}; '
          f'T/(q-1)={lo / (q - 1):.7f} < D_q(mu)+D_q(mu\')={sig / (q - 1):.7f}: {lo < sig}')
    assert lo < sig and abs(sum(law.values()) - 1) < 1e-12
print('all exact checks passed')
