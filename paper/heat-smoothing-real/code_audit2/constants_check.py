"""Paper auditor 2: numerical checks of the constants of Theorems A, C, E, F, Corollary D, Proposition 5.1, Remarks 3.1-3.2, §7.
Usage: python3 constants_check.py
"""
import math, random, itertools
import numpy as np
import mpmath as mp

mp.mp.dps = 40
rng = random.Random(7)
out = []
P = lambda *a: out.append(" ".join(str(x) for x in a))

def alpha(p): return 1 + 2 / math.pi * math.atan(abs(p - 2) / (2 * math.sqrt(p - 1)))
def omega(p): return math.pi * min(1 / p, (p - 1) / p)
def phiLP(p): return math.pi / 2 - math.atan(abs(p - 2) / (2 * math.sqrt(p - 1)))
def Kp(p): return max(math.sqrt(p - 1), 1 / math.sqrt(p - 1))
def beta(p): return 1 / (2 - alpha(p))
def Tm(m, x): return float(mp.chebyt(m, x))

# Theorem A, Remarks 3.1, 3.2
p = 6
P("kappa_6 = ln2/2 sin(pi/6) =", math.log(2) / 2 * math.sin(omega(6)), " ln2/4 =", math.log(2) / 4)
P("Stein angle formula pi/2(1-|2/p-1|) == omega_p on grid:",
  all(abs(math.pi / 2 * (1 - abs(2 / q - 1)) - omega(q)) < 1e-14 for q in np.linspace(1.01, 40, 400)))
P("Remark 3.1: kappa'_6 =", 0.5 * math.sin(omega(6) / 2), " C'_6 = max(e, 1/2+1/(pi sin(omega/2))) =",
  max(math.e, 0.5 + 1 / (math.pi * math.sin(omega(6) / 2))), "(e =", math.e, ")")
P("Remark 3.2: (ln2/2) sin phi_6 =", math.log(2) / 2 * math.sin(phiLP(6)), " ln2 sqrt(5)/6 =", math.log(2) * math.sqrt(5) / 6)
P("phi_p = (pi/2)(2-alpha_p) on grid:", all(abs(phiLP(q) - math.pi / 2 * (2 - alpha(q))) < 1e-14 for q in np.linspace(1.01, 40, 400)))
P("sin phi_p = 2 sqrt(p-1)/p on grid:", all(abs(math.sin(phiLP(q)) - 2 * math.sqrt(q - 1) / q) < 1e-14 for q in np.linspace(1.01, 40, 400)))
P("phi_p > omega_p for p != 2 (grid 1.001..1000):", all(phiLP(q) > omega(q) for q in np.concatenate([np.linspace(1.001, 1.999, 500), np.linspace(2.001, 1000, 5000)])))
P("EI theta_p = 2 arcsin(2sqrt(p-1)/p) == pi(2-alpha_p):", all(abs(2 * math.asin(2 * math.sqrt(q - 1) / q) - math.pi * (2 - alpha(q))) < 1e-12 for q in np.linspace(1.01, 40, 400)))
g = lambda q: math.gamma((q + 1) / 2) / (math.sqrt(math.pi) * math.gamma(q / 2 + 1))
P("gamma_p vs quadrature (p=1.25,3,6):", [(q, g(q), float(mp.quad(lambda f: abs(mp.cos(f)) ** q, [0, mp.pi / 2])) * 4 / (2 * math.pi)) for q in (1.25, 3, 6)])

# Theorem C, Corollary D
worst = 0
for _ in range(200000):
    q = rng.choice([1.1, 1.25, 1.5, 3, 4, 6, 10])
    r = max(q, q / (q - 1))
    n = rng.randint(1, 3000); a = rng.uniform(0, n)
    lam = n - (n ** r - a ** r) ** (1 / r)
    worst = max(worst, a ** r / (r * n ** (r - 1)) - lam)
P("Theorem C: max(a^r/(r n^{r-1}) - lambda) over 2e5 samples =", worst, "(<= ~0 expected)")
bad = 0
for _ in range(200000):
    q = rng.choice([1.1, 1.25, 1.5, 3, 4, 6, 10]); r = max(q, q / (q - 1))
    th = rng.uniform(0.01, 1); cp = rng.uniform(0.001, 1); n = rng.randint(1, 5000)
    d = rng.randint(max(1, math.ceil(th * n)), n)
    Phi = lambda y: 1 - (1 - y ** r) ** (1 / r)
    lam = n * Phi(cp * d / n)
    c = Phi(cp * th) / th
    if not (lam / d >= c - 1e-12 and c >= cp ** r * th ** (r - 1) / r - 1e-15 and lam >= cp ** r * th ** (r - 1) / r * d - 1e-9):
        bad += 1
P("Corollary D chain lambda/d >= Phi(c'theta)/theta >= c'^r theta^(r-1)/r: failures in 2e5 samples =", bad)

# Theorem E
P("E(b) threshold: 10k^alpha <= n/2  <=>  k <= (n/20)^(1/alpha): mismatches =",
  sum(1 for q in (1.25, 1.5, 3, 6) for n in range(1, 3000, 7) for k in range(0, 200)
      if (10 * k ** alpha(q) <= n / 2 + 1e-9) != (k <= (n / 20) ** (1 / alpha(q)) + 1e-12)))
P("E(c) T_k(x) <= 2^{k-1} x^k for x>=1, 1<=k<=60:",
  all(Tm(k, x) <= 2 ** (k - 1) * x ** k * (1 + 1e-12) for k in range(1, 61) for x in np.linspace(1, 30, 300)))
P("E(c) sqrt(n/2): k <= sqrt(n/2) => n - k^2 >= n/2 >= d/2 (trivial)")

# Proposition 5.1
ok2 = ok3 = okk = True
for n in list(range(1, 3001)) + [10 ** 4, 10 ** 5, 10 ** 6]:
    ks = math.pi / (2 * math.asin(n ** -0.5))
    okk &= ks < math.pi / 2 * math.sqrt(n)
    k = math.ceil(ks - 1e-12)
    lam = 2 / (1 - math.cos(math.pi / k))
    ok3 &= lam >= n * (1 - 1e-12) and abs(Tm(k, 1 - 2 / lam) + 1) < 1e-9
    if n <= 3000:
        for k in range(1, math.isqrt(n) + 1):
            val = n / 2 * (1 - float(mp.chebyt(k, 1 - mp.mpf(2) / n)))
            ok2 &= val >= 2 / 3 * k * k - 1e-9
P("Prop 5.1(ii) n/2(1-T_k(1-2/n)) >= 2k^2/3 for k <= sqrt n, n <= 3000:", ok2)
P("Prop 5.1(iii) at k = ceil(k_*): lambda >= n and T_k(1-2/lambda) = -1:", ok3, "; k_* < (pi/2) sqrt n:", okk)
P("k_*(n)/sqrt(n) at n=100,1600,8100,1e6:", [round(math.pi / (2 * math.asin(n ** -0.5)) / math.sqrt(n), 5) for n in (100, 1600, 8100, 10 ** 6)])

# Theorem F
P("F: s=sigma -> -1, s=1 -> 1, s=sigma^2 -> -(1+2 sigma):",
  all(abs((2 * s - 1 - s) / (1 - s) + 1) < 1e-12 and abs((2 * s * s - 1 - s) / (1 - s) + 1 + 2 * s) < 1e-12 for s in np.linspace(0.01, 0.99, 99)))
P("F: T_m(3) = cosh(m arccosh 3) <= (3+2sqrt2)^m, m<=30:",
  all(abs(Tm(m, 3) - math.cosh(m * math.acosh(3))) <= 1e-9 * Tm(m, 3) and Tm(m, 3) <= (3 + 2 * math.sqrt(2)) ** m for m in range(0, 31)))

# §7 and HMO
P("beta_p <= K_p on grid:", all(beta(q) <= Kp(q) + 1e-12 for q in np.concatenate([np.linspace(1.0001, 2, 3000), np.linspace(2, 500, 3000)])))
P("pi(2-alpha_p) = 4 arctan(1/sqrt(p-1)) for p>=2:", all(abs(math.pi * (2 - alpha(q)) - 4 * math.atan(1 / math.sqrt(q - 1))) < 1e-12 for q in np.linspace(2, 50, 400)))
t = 30.0; q = 6; b = beta(q); tau = 2 * math.atanh(math.tanh(t / 2) ** b)
P("tau_6(30) - (30 - log beta_6) =", tau - (t - math.log(b)))
P("HMO rate 2(p-1)/(p^2-2p+2) at p=6:", 2 * 5 / (36 - 12 + 2), "= 10/26 =", 10 / 26)

# Lemma B on random real and complex functions (n = 6), and the equality cases
n = 6
pts = np.array(list(itertools.product((1, -1), repeat=n)))
idx = {tuple(x): i for i, x in enumerate(pts)}
flip = [np.array([idx[tuple(np.where(np.arange(n) == j, -x, x))] for x in pts]) for j in range(n)]
def lap(f): return sum(0.5 * (f - f[fl]) for fl in flip)
mx = 0
for q in (1.25, 1.5, 3, 6):
    r = max(q, q / (q - 1))
    nrm = lambda h: np.mean(np.abs(h) ** q) ** (1 / q)
    for _ in range(3000):
        f = np.random.default_rng(rng.randint(0, 10 ** 9)).standard_normal(2 ** n) * (1 + (rng.random() < 0.5) * 1j * np.random.default_rng(1).standard_normal(2 ** n))
        L = lap(f)
        mx = max(mx, (nrm(L) ** r + nrm(n * f - L) ** r) / (n ** r * nrm(f) ** r))
P("Lemma B: max (||Dg||^r+||(n-D)g||^r)/(n^r||g||^r) over random real/complex g, n=6:", mx)
for line in out:
    print(line)
