"""Computer-assisted part (Steps 2 and 3) of the proof of Lemma 5.2:  J(s,t,c) <= kappa on
F = {s >= 0, 0 <= t <= 1, c >= 0, s(1-t) + c <= 1}, with equality only at (s*,t*,0).
Exact arithmetic only: SymPy for the algebra, fractions.Fraction for all range bounds.
Usage: python3 certificate.py      (a few seconds)
"""
from fractions import Fraction as Fr
from math import comb
import sympy as sp

s, t, c, k, T = sp.symbols('s t c k T')
Num = -(3*c**2 - 4*c*s*t + 6*c*s - 4*c + s**2*t**4 - 4*s**2*t + 3*s**2 + 4*s*t**3 - 4*s)
Den = 12*(1 + s*t)*(2 - c - s*(1 - t)**2)
m0, m1, m2, m3 = [s*(1 - t)**j + c for j in range(4)]       # moments of s*delta_{1-t} + c*delta_1
A, M, H, X = 1 - m2/2, sp.Rational(-1, 2) + (3*m2 - m3)/6, m0 - m1, -(m0 - 2*m1 + m2)/2
assert sp.cancel((-A + 2*X)/(2 + 2*H) - M/A - Num/Den) == 0    # J = Psi(...) = Num/Den

Phi = sp.expand(k*Den - Num)                                # J <= k  <=>  Phi >= 0  (Den > 0 on F)
al, be = sp.expand(Phi.subs(c, 0)), sp.expand(sp.diff(Phi, c).subs(c, 0))
a2, a1 = sp.expand(sp.diff(al, s, 2)/2), sp.expand(sp.diff(al, s).subs(s, 0))
assert sp.expand(Phi - al - be*c - 3*c**2) == 0 and sp.expand(al - a2*s**2 - a1*s - 24*k) == 0
assert sp.expand(a2 - (1 - t)**2*(t**2 + (2 - 12*k)*t + 3)) == 0
assert sp.expand(a1 - 4*(t**3 - 1) + 12*k*(t**2 - 4*t + 1)) == 0
assert sp.expand(be - (6*s - 4 - 4*s*t - 12*k*(1 + s*t))) == 0
D = sp.expand(96*k*a2 - a1**2)                              # -(discriminant of alpha in s)
assert sp.expand(D - (-144*k**2*(1 + t**2)**2 + 96*k*(t**5 - 3*t**4 + t**3 - t**2 + 2) - 16*(1 - t**3)**2)) == 0

# Exact identities in Q(t*) = Q[T]/(p6):  J(s*,t*,0) = kappa,  D(t*) = D'(t*) = 0,  S(kappa) = 0.
p6 = T**6 + 2*T**5 + 8*T**4 + 6*T**3 + 7*T**2 + 16*T - 4
sig = (T**5 - 3*T**4 + 5*T**3 - 19*T**2 + 48*T + 28)/36     # s* = sig(t*)
kap = (2*T**5 + 3*T**4 + 2*T**3 + T**2 + 6*T + 4)/60        # kappa = kap(t*)
S = 360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3
red = lambda e: sp.rem(sp.expand(e), p6, T)
assert red(Phi.subs({c: 0, s: sig, t: T, k: kap})) == 0
assert red(D.subs({t: T, k: kap})) == 0 and red(sp.diff(D, t).subs({t: T, k: kap})) == 0
assert red(S.subs(k, kap)) == 0 and sp.Poly(S, k).count_roots(0, None) == 1

# Enclosures: p6(0) < 0 < p6(1) and p6' > 0 on [0,1]; kap is increasing on [0, oo).
def p6f(x): return x**6 + 2*x**5 + 8*x**4 + 6*x**3 + 7*x**2 + 16*x - 4
def kapf(x): return (2*x**5 + 3*x**4 + 2*x**3 + x**2 + 6*x + 4)/60
assert sp.expand(p6f(T) - p6) == 0 and sp.expand(kapf(T) - kap) == 0
tlo, thi = Fr(0), Fr(1)
for _ in range(160):
    mid = (tlo + thi)/2
    tlo, thi = (mid, thi) if p6f(mid) < 0 else (tlo, mid)
KL, KH = kapf(tlo), kapf(thi)                               # KL <= kappa <= KH
assert p6f(tlo) < 0 < p6f(thi) and 0 < KL < KH < Fr(1, 6)


def coeffs(e):  # {power of k: {(i, j): coefficient of s^i t^j}}
    out = {}
    for (n, i, j), q in sp.Poly(sp.expand(e), k, s, t).terms():
        out.setdefault(n, {})[i, j] = Fr(int(q.p), int(q.q))
    return out


def lower(P, box):
    """Rigorous lower bound of P on box = ((s0,s1),(t0,t1)) for every k in [KL,KH] (Taylor form)."""
    (s0, s1), (t0, t1) = box
    sc, tc, rs, rt = (s0 + s1)/2, (t0 + t1)/2, (s1 - s0)/2, (t1 - t0)/2
    d = {}
    for n, cd in P.items():
        for (i, j), q in cd.items():
            for a in range(i + 1):
                for b in range(j + 1):
                    d[n, a, b] = d.get((n, a, b), 0) + q*comb(i, a)*comb(j, b)*sc**(i - a)*tc**(j - b)
    lo, hi = {}, {}
    for (n, a, b), v in d.items():
        x, y = v*KL**n, v*KH**n
        lo[a, b], hi[a, b] = lo.get((a, b), 0) + min(x, y), hi.get((a, b), 0) + max(x, y)
    lb = lo.get((0, 0), 0) - sum(max(abs(lo[ab]), abs(hi[ab]))*rs**ab[0]*rt**ab[1]
                                 for ab in lo if ab != (0, 0))
    assert isinstance(lb, Fr)                                # no floating-point number has entered
    return lb


# Step 2 (face c = 0): alpha >= 0 for s >= 0, 0 <= t <= 1, with equality only at (s*, t*).
cD, cD2, cb = coeffs(D), coeffs(sp.diff(D, t, 2)), coeffs(a1)
tL, tR = Fr(212, 1000), Fr(234, 1000)
assert tL < tlo and thi < tR
assert all(lower(cD2, ((Fr(0), Fr(0)), (tL + (tR - tL)*i/64, tL + (tR - tL)*(i + 1)/64))) > 0 for i in range(64))
st2 = {'b>0': 0, 'D>0': 0}


def step2(t0, t1, depth=0):
    if lower(cb, ((Fr(0), Fr(0)), (t0, t1))) > 0:
        st2['b>0'] += 1
    elif lower(cD, ((Fr(0), Fr(0)), (t0, t1))) > 0:
        st2['D>0'] += 1
    else:
        assert depth < 40, (t0, t1)
        step2(t0, (t0 + t1)/2, depth + 1)
        step2((t0 + t1)/2, t1, depth + 1)


step2(Fr(0), tL)
step2(tR, Fr(1))

# Step 3 (c > 0): on boxes covering [0,16] x [0,1], beta > 0 or 12 alpha - beta^2 > 0.
cbe, cG = coeffs(be), coeffs(12*al - be**2)
st3 = {'beta>0': 0, '12alpha-beta^2>0': 0, 'empty fibre': 0, 'max depth': 0}
stack = [((Fr(0), Fr(16)), (Fr(0), Fr(1)), 0)]
while stack:
    (s0, s1), (t0, t1), depth = stack.pop()
    st3['max depth'] = max(st3['max depth'], depth)
    if s0*(1 - t1) > 1:
        st3['empty fibre'] += 1
    elif lower(cbe, ((s0, s1), (t0, t1))) > 0:
        st3['beta>0'] += 1
    elif lower(cG, ((s0, s1), (t0, t1))) > 0:
        st3['12alpha-beta^2>0'] += 1
    else:
        assert depth < 40, (s0, s1, t0, t1)
        sm, tm = (s0 + s1)/2, (t0 + t1)/2
        if s1 - s0 >= 2*(t1 - t0):
            stack += [((s0, sm), (t0, t1), depth + 1), ((sm, s1), (t0, t1), depth + 1)]
        else:
            stack += [((s0, s1), (t0, tm), depth + 1), ((s0, s1), (tm, t1), depth + 1)]

print('kappa in [KL, KH], KL =', sp.N(sp.Rational(KL.numerator, KL.denominator), 40), ' KH - KL < 1e-48:',
      KH - KL < Fr(1, 10**48))
print('step 2: D\'\' > 0 on [0.212, 0.234] (64 pieces); elsewhere', st2)
print('step 3:', st3)
print('Lemma 5.2 certified.')
