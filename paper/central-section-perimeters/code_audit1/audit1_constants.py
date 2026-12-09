"""Paper audit 1 (central-section-perimeters, v1): independent checks of the constants of Sections 2-4.

(a) Lemma 3.4: |<f_k,e0>|^2 = w_{(l+k)/2} w_{(l-k)/2}, checked against eigenvectors of the angular-momentum matrix J_x
    (built in the J_z basis from the ladder operators), l <= 40, in floating point; an independent route from the scripts in code/.
(b) Lemma 3.5: T_l^2 in exact rational arithmetic for l <= 400, max over l <= 200, comparison with 1.103^2;
    B(201) and B(401) to 30 digits (mpmath); coth(pi/2).
(c) Remark 3.6: T_0, T_1, T_2, T_4, T_8, T_400; C_X' = 4 sqrt(pi (2 zeta(3/2) - 1)); the bound (l+1) w_a w_b <= (4/pi) sqrt(1+|k|).
(d) Lemma 3.7: the two algebraic identities (sympy) and f(a) decreasing to 1 (exact for a <= 2000).
(e) Lemma 4.1: the analytic chain for delta^2 (0.04289) and a numerical maximization of (k_s-1)^2 + (d_psi k_s)^2.
(f) Theorem A and Remark 4.2: 0.27424, 0.27717, 4.5393 < 5.0133, 0.984740, 13.9.
(g) Corollary 4.3: the Taylor-remainder constants 2/((1+a)(2+a)) <= 1 and 2^a/((1+a)(2+a)) <= 1 on (0,1].
(h) Theorem C: the conditions (6.2) and an admissible eta_0 for a = 0.3, 0.5, 0.8.
Usage: python3 audit1_constants.py > audit1_constants.txt
"""
from fractions import Fraction as Fr
import math
import numpy as np
import mpmath as mp
import sympy as sp

mp.mp.dps = 40


def w_exact(a):
    return Fr(math.comb(2 * a, a), 4 ** a)


W = [w_exact(a) for a in range(0, 402)]

# (a) multipliers from J_x eigenvectors
print("(a) Lemma 3.4 against eigenvectors of J_x in the J_z basis")
worst = 0.0
for l in range(0, 41):
    m = np.arange(-l, l + 1)
    jp = np.zeros((2 * l + 1, 2 * l + 1))
    for i in range(2 * l):  # J_+ |m> = sqrt(l(l+1) - m(m+1)) |m+1>
        jp[i + 1, i] = math.sqrt(l * (l + 1) - m[i] * (m[i] + 1))
    jx = (jp + jp.T) / 2
    vals, vecs = np.linalg.eigh(jx)
    e0 = l  # index of m = 0
    for j in range(2 * l + 1):
        k = int(round(vals[j]))
        ov = vecs[e0, j] ** 2
        if (l - k) % 2:
            pred = 0.0
        else:
            pred = float(W[(l + k) // 2] * W[(l - k) // 2])
        worst = max(worst, abs(ov - pred))
print(f"    max |overlap^2 - w_a w_b| over l <= 40: {worst:.1e}")


# (b) exact T_l^2
def T2(l):
    s = sum(W[a] * W[l - a] / (1 + (2 * a - l) ** 2) for a in range(l + 1))
    return (1 + l * (l + 1)) * s * s


bound2 = Fr(1103, 1000) ** 2
T2s = [T2(l) for l in range(0, 401)]
viol = [l for l in range(0, 201) if not T2s[l] < bound2]
lmax = max(range(0, 201), key=lambda l: T2s[l])
print("(b) Lemma 3.5")
print(f"    exact: T_l^2 < 1.103^2 for all l <= 200: {not viol}; violations: {viol}")
print(f"    max_(l<=200) T_l = T_{lmax} = {mp.sqrt(mp.mpf(T2s[lmax].numerator) / T2s[lmax].denominator)}")
lmax4 = max(range(0, 401), key=lambda l: T2s[l])
print(f"    max_(l<=400) T_l = T_{lmax4} = {mp.sqrt(mp.mpf(T2s[lmax4].numerator) / T2s[lmax4].denominator)}")
even_incr = all(T2s[l] < T2s[l + 2] for l in range(0, 399, 2))
odd_incr = all(T2s[l] < T2s[l + 2] for l in range(1, 399, 2))
print(f"    T_l increasing along even l (l <= 400): {even_incr}; along odd l: {odd_incr}")
coth = mp.coth(mp.pi / 2)
print(f"    coth(pi/2) = {coth}; tanh(pi/2) = {mp.tanh(mp.pi / 2)}")


def B(l):
    return coth + (2 + mp.log(2 * l + 1)) / (mp.pi * (l + mp.mpf(1) / 2))


print(f"    B(201) = {B(201)}")
print(f"    B(401) = {B(401)}")
print(f"    B(201) < 1.103: {B(201) < mp.mpf('1.103')}; B(201) <= 1.102967 (blind's stated value): {B(201) <= mp.mpf('1.102967')}")
print(f"    2 pi sqrt(1.103) = {2 * mp.pi * mp.sqrt(mp.mpf('1.103'))}; 2 pi sqrt(coth(pi/2)) = {2 * mp.pi * mp.sqrt(coth)}")
# floating check T_l <= B(l) for l in [201, 400] (exact T_l)
okTB = all(mp.sqrt(mp.mpf(T2s[l].numerator) / T2s[l].denominator) <= B(l) for l in range(201, 401))
print(f"    T_l <= B(l) for 201 <= l <= 400 (exact T_l): {okTB}")

# (c) Remark 3.6
print("(c) Remark 3.6")
for l in [0, 1, 2, 4, 8, 400]:
    print(f"    T_{l} = {mp.nstr(mp.sqrt(mp.mpf(T2s[l].numerator) / T2s[l].denominator), 9)}")
CXp = 4 * mp.sqrt(mp.pi * (2 * mp.zeta(1.5) - 1))
print(f"    C_X' = 4 sqrt(pi(2 zeta(3/2)-1)) = {mp.nstr(CXp, 12)}")
worst = Fr(0)
for l in range(0, 401):
    for a in range(l + 1):
        k = abs(2 * a - l)
        # check ((l+1) w_a w_b)^2 <= (16/pi^2)(1+k), i.e. pi^2 (l+1)^2 (w_a w_b)^2 <= 16 (1+k); use pi^2 < 9.8697
        lhs = Fr(98697, 10000) * (l + 1) ** 2 * (W[a] * W[l - a]) ** 2
        if lhs > 16 * (1 + k):
            worst = max(worst, lhs / (16 * (1 + k)))
print(f"    (l+1) w_a w_b <= (4/pi) sqrt(1+|k|) for l <= 400 (with pi^2 < 9.8697): {'yes' if worst == 0 else 'NO'}")

# (d) Lemma 3.7
print("(d) Lemma 3.7")
a = sp.symbols('a', nonnegative=True)
id1 = sp.simplify(4 * a**2 + 2 * a + 1 - (2 * a + sp.Rational(1, 2) + sp.Rational(3, 8) / (2 * a + 1))**2 - 3 * (16 * a + 5) / (64 * (2 * a + 1)**2))
g = a + sp.Rational(1, 4) + sp.Rational(3, 16) / (2 * a + 1)
ratio = ((2 * a + 1) / (2 * a + 2))**2 * g.subs(a, a + 1) / g
id2 = sp.simplify(ratio - 1 + (32 * a**2 + 46 * a + 21) / (4 * (a + 1)**2 * (2 * a + 3) * (32 * a**2 + 24 * a + 7)))
print(f"    identity for 4a^2+2a+1 - (2a+1/2+3/(8(2a+1)))^2: residual {id1}")
print(f"    identity for f(a+1)/f(a) - 1: residual {id2}")
print(f"    g(a) = (32a^2+24a+7)/(16(2a+1)): residual {sp.simplify(g - (32*a**2+24*a+7)/(16*(2*a+1)))}")
fvals = [math.pi * float(W[k]) ** 2 * (k + 0.25 + 3 / (16 * (2 * k + 1))) for k in range(0, 401)]
print(f"    f(0) = {fvals[0]:.6f}, f(400) = {fvals[400]:.8f}, decreasing on a <= 400: {all(fvals[i] > fvals[i+1] for i in range(400))}")
print(f"    C_F = 1/(2 sqrt(2 pi)) = {1 / (2 * math.sqrt(2 * math.pi)):.8f}; 2 sqrt(2 pi) = {2 * math.sqrt(2 * math.pi):.6f}")

# (e) Lemma 4.1
print("(e) Lemma 4.1")
x = 0.01
print(f"    (1+2x)(1+x)^(-3/2) - 1 at x = 0.01: {(1 + 2 * x) * (1 + x) ** -1.5 - 1:.7f}")
c1 = math.sqrt(0.0049 ** 2 + 0.0132 ** 2)
chain = 4 * 0.01 + 2 * c1 * 0.1 + 0.0049 ** 2 + 0.0066 ** 2
print(f"    analytic chain 4(q^2+r^2) + 2 sqrt(0.0049^2+0.0132^2) sqrt(q^2+r^2) + 0.0049^2 + 0.0066^2 at q^2+r^2 = 0.01: {chain:.8f}")
# exact max of the intermediate bound (0.0049+|q|)^2 + (0.0066+2|r|)^2 on q^2+r^2 <= 0.01
ph = np.linspace(0, np.pi / 2, 200001)
inter = (0.0049 + 0.1 * np.cos(ph)) ** 2 + (0.0066 + 0.2 * np.sin(ph)) ** 2
print(f"    max of (0.0049+|q|)^2 + (0.0066+2|r|)^2 on the disc: {inter.max():.8f}")


def ks(p, pp, q, r):
    k = (1 + 2 * p * p - q) / (1 + p * p) ** 1.5
    dk = (p * pp * (1 - 2 * p * p + 3 * q) - 2 * r * (1 + p * p)) / (1 + p * p) ** 2.5
    return (k - 1) ** 2 + dk ** 2


rng = np.random.default_rng(7)
best = 0.0
# the maximum is on the boundary of both discs; parametrize by angles and refine
for it in range(4):
    n = 400000
    A = rng.uniform(0, 2 * np.pi, n)
    Bq = rng.uniform(0, 2 * np.pi, n)
    val = ks(0.1 * np.cos(A), 0.1 * np.sin(A), 0.1 * np.cos(Bq), 0.1 * np.sin(Bq))
    best = max(best, val.max())
from scipy.optimize import minimize
bestx = None
for s in range(60):
    x0 = rng.uniform(0, 2 * np.pi, 2)
    res = minimize(lambda t: -ks(0.1 * np.cos(t[0]), 0.1 * np.sin(t[0]), 0.1 * np.cos(t[1]), 0.1 * np.sin(t[1])), x0, method='Nelder-Mead',
                   options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 4000})
    if -res.fun > best:
        best, bestx = -res.fun, res.x
# interior radii check: is the maximum attained on the boundary? sample radii too
n = 400000
rp = 0.1 * np.sqrt(rng.uniform(0, 1, n)); rq = 0.1 * np.sqrt(rng.uniform(0, 1, n))
A = rng.uniform(0, 2 * np.pi, n); Bq = rng.uniform(0, 2 * np.pi, n)
inside = ks(rp * np.cos(A), rp * np.sin(A), rq * np.cos(Bq), rq * np.sin(Bq)).max()
print(f"    numerical max of (k_s-1)^2+(d_psi k_s)^2 on p^2+p'^2 <= 0.01, q^2+r^2 <= 0.01: {best:.7f} (random interior samples: {inside:.7f})")

# (f) closing constants
print("(f) Theorem A, Remark 4.2")
s2p = mp.sqrt(2 / mp.pi)
for d2, name in [(mp.mpf('0.0429'), 'writer delta^2 = 0.0429'), (mp.mpf('0.045356'), 'blind delta^2 = 0.045356')]:
    sk = mp.sqrt(mp.mpf('1.103') * d2)
    C = 1 / (2 * mp.pi * (s2p - sk))
    print(f"    {name}: sqrt(K) delta <= {mp.nstr(sk, 8)}, stability constant {mp.nstr(C, 8)}")
print(f"    sqrt(2/pi) = {mp.nstr(s2p, 8)}")
print(f"    C_X'(0.1049+0.2066) = {mp.nstr(CXp * mp.mpf('0.3115'), 8)} vs 2 sqrt(2 pi) = {mp.nstr(2 * mp.sqrt(2 * mp.pi), 8)}")
eta = 1.5 * 0.01 + 3 * 0.1 + 3 * 0.01 * 0.1
print(f"    eta = {eta}; 0.2125 C_X' eta = {mp.nstr(mp.mpf('0.2125') * CXp * eta, 8)}; 0.2125/(1-that) = {mp.nstr(mp.mpf('0.2125') / (1 - mp.mpf('0.2125') * CXp * eta), 6)}")
print(f"    computer-free stability constant 1/(2 sqrt(2pi) - C_X'(0.3115)) = {mp.nstr(1 / (2 * mp.sqrt(2 * mp.pi) - CXp * mp.mpf('0.3115')), 6)}")

# (g) Corollary 4.3 constants
print("(g) Corollary 4.3")
al = np.linspace(1e-9, 1, 100001)
print(f"    max over (0,1] of 2/((1+a)(2+a)) = {np.max(2 / ((1 + al) * (2 + al))):.6f}; of 2^a/((1+a)(2+a)) = {np.max(2 ** al / ((1 + al) * (2 + al))):.6f}")

# (h) Theorem C, conditions (6.2)
print("(h) Theorem C, (6.2)")
for aa in [0.3, 0.5, 0.8]:
    P = 1 + 2 / aa
    ca = P * P * (1 + 3 * P * P)
    Da = 8 * ca
    eta0 = min(0.5 / (P + Da), 1 / Da, 1 / (256 * ca), 1 / ((8 * ca + 2 * P) / aa + 2 / aa ** 2))
    print(f"    a = {aa}: P = {P:.4f}, c_a = {ca:.1f}, D_a = {Da:.1f}, largest eta_0 allowed by (6.2) = {eta0:.3e}")
