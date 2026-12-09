"""Auditor 2: independent checks of the constants of Sections 2-3.

(1) Lemma 3.5: T_l^2 in exact rational arithmetic for l <= 400; T_l^2 < 1.103^2 for l <= 200;
    B(l) = coth(pi/2) + (2 + ln(2l+1))/(pi (l+1/2)) at l = 201; B decreasing.
(2) Wallis-type bounds (2.3) and the two ratio identities, symbolically and numerically.
(3) Lemma 3.7: the two rational identities (sympy) and s_a >= 2/pi for a <= 10^5.
(4) Lemma 3.4: |<f_k, e_0>|^2 = w_{(l+k)/2} w_{(l-k)/2}, by an independent route:
    eigenvectors of the angular-momentum matrix J_x in the J_z basis |l,m>, overlap with |l,0>.
(5) Remark 3.6 constants: T_0, T_1, T_2, T_4, T_8; coth(pi/2), tanh(pi/2); C_X' = 4 sqrt(pi(2 zeta(3/2)-1)).
"""
from fractions import Fraction as Fr
import math
import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 40

# ---------- (1) exact T_l ----------
LMAX = 400
w = [Fr(1)]
for a in range(1, LMAX + 1):
    w.append(w[-1] * Fr(2 * a - 1, 2 * a))


def T2_exact(l):
    s = Fr(0)
    for a in range(l + 1):
        b = l - a
        s += w[a] * w[b] / (1 + (a - b) ** 2)
    return (1 + l * (l + 1)) * s * s


bound2 = Fr(1103, 1000) ** 2
T2 = [T2_exact(l) for l in range(LMAX + 1)]
ok200 = all(t < bound2 for t in T2[:201])
ok400 = all(t < bound2 for t in T2)
Tl = [math.sqrt(float(t)) for t in T2]
imax200 = max(range(201), key=lambda l: T2[l])
imax400 = max(range(LMAX + 1), key=lambda l: T2[l])
print("(1) Lemma 3.5, exact rationals")
print("    T_l^2 < 1.103^2 for all l <= 200:", ok200, "; for all l <= 400:", ok400)
print("    argmax_{l<=200} T_l = %d, T = %.10f" % (imax200, mp.sqrt(mp.mpf(T2[imax200].numerator) / T2[imax200].denominator)))
print("    argmax_{l<=400} T_l = %d, T = %.10f" % (imax400, mp.sqrt(mp.mpf(T2[imax400].numerator) / T2[imax400].denominator)))
even_incr = all(T2[l + 2] > T2[l] for l in range(0, LMAX - 1, 2))
odd_incr = all(T2[l + 2] > T2[l] for l in range(1, LMAX - 1, 2))
print("    T_l increasing along even l (l<=400):", even_incr, "; along odd l:", odd_incr)
cothh = mp.coth(mp.pi / 2)
tanhh = mp.tanh(mp.pi / 2)
print("    coth(pi/2) = %.10f, tanh(pi/2) = %.10f" % (cothh, tanhh))
print("    max_l<=400 T_l < coth(pi/2):", max(Tl) < float(cothh))


def B(l):
    return cothh + (2 + mp.log(2 * l + 1)) / (mp.pi * (l + mp.mpf(1) / 2))


print("    B(201) = %.10f  (< 1.103: %s);  B(401) = %.10f" % (B(201), B(201) < mp.mpf("1.103"), B(401)))
print("    B decreasing on 201..5000:", all(B(l + 1) < B(l) for l in range(201, 5000)))
# floating check T_l <= B(l) for 201 <= l <= 400 (exact T_l)
print("    T_l <= B(l) for 201<=l<=400:", all(Tl[l] <= float(B(l)) for l in range(201, 401)))
print("    2 pi sqrt(1.103) = %.8f ; 2 pi sqrt(coth(pi/2)) = %.8f" % (2 * mp.pi * mp.sqrt(mp.mpf("1.103")), 2 * mp.pi * mp.sqrt(cothh)))
print("    lower bound: (2/pi) sum_j 1/(1+4j^2) = %.10f" % ((2 / mp.pi) * mp.nsum(lambda j: 1 / (1 + 4 * j ** 2), [-mp.inf, mp.inf])))
print("    T_0..T_8:", ", ".join("T_%d=%.6f" % (l, Tl[l]) for l in (0, 1, 2, 4, 8)), "; T_400 = %.7f" % Tl[400])

# ---------- (2) Wallis bounds ----------
a = sp.symbols('a', nonnegative=True)
# ratios of consecutive terms: w_{a+1}^2/w_a^2 = ((2a+1)/(2a+2))^2
r1 = sp.simplify(((2 * a + 1) / (2 * a + 2)) ** 2 * (a + 1 + sp.Rational(1, 4)) / (a + sp.Rational(1, 4)))
r2 = sp.simplify(((2 * a + 1) / (2 * a + 2)) ** 2 * (a + 1 + sp.Rational(1, 2)) / (a + sp.Rational(1, 2)))
c1 = sp.simplify(r1 - (16 * a ** 3 + 36 * a ** 2 + 24 * a + 5) / (16 * a ** 3 + 36 * a ** 2 + 24 * a + 4))
c2 = sp.simplify(r2 - (2 * a + 1) * (2 * a + 3) / (2 * a + 2) ** 2)
print("(2) Wallis ratio identities hold symbolically:", c1 == 0, c2 == 0)
okw = True
wa = mp.mpf(1)
for aa in range(0, 20001):
    if aa > 0:
        wa *= mp.mpf(2 * aa - 1) / (2 * aa)
    lo = 1 / (mp.pi * (aa + mp.mpf(1) / 2))
    hi = 1 / (mp.pi * (aa + mp.mpf(1) / 4))
    if not (lo <= wa ** 2 <= hi):
        okw = False
        print("    Wallis bound fails at a =", aa)
        break
print("    (2.3) holds numerically for a <= 20000:", okw)

# ---------- (3) Lemma 3.7 ----------
idl = sp.simplify(4 * a ** 2 + 2 * a + 1 - (2 * a + sp.Rational(1, 2) + sp.Rational(3, 8) / (2 * a + 1)) ** 2
                  - sp.Rational(3, 64) * (16 * a + 5) / (2 * a + 1) ** 2)
g = (32 * a ** 2 + 24 * a + 7) / (16 * (2 * a + 1))
gchk = sp.simplify(g - (a + sp.Rational(1, 4) + sp.Rational(3, 16) / (2 * a + 1)))
ratio = ((2 * a + 1) / (2 * a + 2)) ** 2 * g.subs(a, a + 1) / g
idr = sp.simplify(ratio - 1 + (32 * a ** 2 + 46 * a + 21) / (4 * (a + 1) ** 2 * (2 * a + 3) * (32 * a ** 2 + 24 * a + 7)))
print("(3) Lemma 3.7 identities: square identity", idl == 0, "; g(a) forms agree", gchk == 0, "; f ratio identity", idr == 0)
# s_a >= 2/pi in 40-digit arithmetic (double precision is not enough: s_a - 2/pi ~ 0.0398/a^2)
oks = True
prev = None
mono = True
mingap = None
for aa in list(range(0, 2000)) + list(range(2000, 100001, 97)):
    wa2 = (mp.gamma(aa + mp.mpf(1) / 2) / (mp.sqrt(mp.pi) * mp.gamma(aa + 1))) ** 2
    s_a = mp.sqrt(4 * aa * aa + 2 * aa + 1) * wa2
    gap = (s_a - 2 / mp.pi) * max(aa, 1) ** 2
    mingap = gap if mingap is None else min(mingap, gap)
    if s_a < 2 / mp.pi:
        oks = False
    if prev is not None and s_a > prev:
        mono = False
    prev = s_a
print("    s_a >= 2/pi for sampled a <= 1e5 (mpmath):", oks, "; s_a decreasing on the sample:", mono,
      "; min a^2 (s_a - 2/pi) = %.6f" % mingap)
print("    s_0 = 1, s_1 = %.6f, s_2 = %.6f, 2/pi = %.6f" % (math.sqrt(7) / 4, math.sqrt(21) * 9 / 64, 2 / math.pi))
print("    C_F = 1/(2 sqrt(2 pi)) = %.6f" % (1 / (2 * math.sqrt(2 * math.pi))))

# ---------- (4) Lemma 3.4 via angular momentum ----------
maxerr = 0.0
for l in range(0, 41):
    m = np.arange(-l, l + 1)
    # J_+ |m> = sqrt(l(l+1) - m(m+1)) |m+1>
    Jp = np.zeros((2 * l + 1, 2 * l + 1))
    for i in range(2 * l):
        mm = m[i]
        Jp[i + 1, i] = math.sqrt(l * (l + 1) - mm * (mm + 1))
    Jx = (Jp + Jp.T) / 2
    ev, U = np.linalg.eigh(Jx)
    overlaps = U[l, :] ** 2  # |<k_x | 0_z>|^2, eigenvalue k = ev
    for kk, ov in zip(np.rint(ev).astype(int), overlaps):
        if (l - kk) % 2:
            pred = 0.0
        else:
            pred = float(w[(l + kk) // 2] * w[(l - kk) // 2])
        maxerr = max(maxerr, abs(ov - pred))
print("(4) Lemma 3.4 vs J_x eigenvectors (l <= 40): max |overlap^2 - w_a w_b| = %.2e" % maxerr)

# ---------- (5) Remark 3.6 crude constant ----------
z32 = mp.zeta(mp.mpf(3) / 2)
print("(5) C_X' = 4 sqrt(pi (2 zeta(3/2) - 1)) = %.6f" % (4 * mp.sqrt(mp.pi * (2 * z32 - 1))))
# check the crude multiplier bound (l+1) w_a w_b <= (4/pi) sqrt(1+|k|) for l <= 400
okc = True
for l in range(0, 401):
    for aa in range(l + 1):
        bb = l - aa
        k = abs(aa - bb)
        if (l + 1) * float(w[aa] * w[bb]) > 4 / math.pi * math.sqrt(1 + k) + 1e-15:
            okc = False
print("    (l+1) w_a w_b <= (4/pi) sqrt(1+|k|) for l <= 400:", okc)
crude = max(math.sqrt(1 + l * (l + 1)) * sum(float(w[aa] * w[l - aa]) / (1 + abs(2 * aa - l)) ** 2 for aa in range(l + 1)) for l in range(401))
print("    sup_{l<=400} sqrt(1+l(l+1)) sum w_a w_b/(1+|k|)^2 = %.6f <= (4/pi)(2 zeta(3/2)-1) = %.6f" % (crude, 4 / mp.pi * (2 * z32 - 1)))
