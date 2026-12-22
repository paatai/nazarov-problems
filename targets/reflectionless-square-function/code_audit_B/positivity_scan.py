# Curated by Paata Ivanisvili
# Hostile audit B: sign of Im k_l (Theorem 4(c)) and the uniform lower bound (3.6) of constructor_A.md.
# theta_l from (3.4) with a continuous branch: A(a) = Im log Gamma(a+i eta); for a<0 use A(a) = A(a+1)-arg(a+i eta).
import numpy as np
from scipy.special import loggamma, gamma, digamma
def A(a, e):
    a = np.broadcast_to(np.asarray(a, float), np.broadcast(a, e).shape); return np.where(a > 0, loggamma(np.where(a > 0, a, 1)+1j*e).imag, loggamma(a+1+1j*e).imag-np.angle(a+1j*e))
def theta(l, e, s, ka, d):
    al = (l-1+ka/2)/2; M = (s+1)/2; N = (d+1-s-ka)/2; return A(al+M, e)+A(al+N, e)-A(al, e)-A(al+M+N, e)
eta = np.geomspace(1e-5, 1e4, 181); norm1, norm2 = eta/(1+eta**2), np.minimum(1, eta)
rng = np.random.default_rng(2); L = list(range(0, 13))+[20, 40, 80]
def scan(name, sampler, n):
    m1 = m2 = 9e9; w1 = w2 = None
    for _ in range(n):
        d, s, ka = sampler()
        for l in L:
            t = theta(l, eta, s, ka, d); q1, q2 = (t/norm1).min(), ((np.pi-t)/norm2).min()
            if q1 < m1: m1, w1 = q1, (d, round(s, 4), round(ka, 4), l)
            if q2 < m2: m2, w2 = q2, (d, round(s, 4), round(ka, 4), l)
    print(f"{name}: min theta/(eta/(1+eta^2)) = {m1:.4g} at {w1};  min (pi-theta)/min(1,eta) = {m2:.4g} at {w2}", flush=True); return m1, m2
def smp(cond):
    def f():
        while True:
            d, s, ka = cond()
            if 1 < s and 0 <= ka < 2 and s+ka < d: return d, s, ka
    return f
u = rng.uniform
print("Theorem 4(c), normalized minima (must be positive)")
scan("d<=11, all s,kappa          ", smp(lambda: (int(rng.integers(2, 12)), 1+u(0, 10), rng.choice([0, 1e-6, u(0, 2)]))), 6000)
scan("d=11, 3<s, s+kappa<8        ", smp(lambda: (11, u(3, 8), rng.choice([0, 1e-6, u(0, 2)]))), 3000)
scan("s<=3, 3<=d<=60              ", smp(lambda: (int(rng.integers(3, 61)), 1+rng.choice([1e-6, u(0, 2), 2]), rng.choice([0, 1e-6, u(0, 2)]))), 5000)
scan("s+kappa>=d-3, 4<=d<=60      ", smp(lambda: (lambda d, ka: (d, d-3-ka+rng.choice([0, u(0, 3)]), ka))(int(rng.integers(4, 61)), rng.choice([0, 1e-6, u(0, 2)]))), 5000)
print("control, outside the hypotheses: d=12, s=6, kappa=0, l=0: min (pi-theta)/min(1,eta) =", ((np.pi-theta(0, eta, 6.0, 0.0, 12))/norm2).min())
print("g(11) =", digamma(1.5)+digamma(6)-2*digamma(2.75), " 4log2-pi+199/420 =", 4*np.log(2)-np.pi+199/420)
print("(3.6): min over xi of beta_l/min(xi^2,|xi|^-d); uniform for kappa in (0,kappa_1]?")
def beta(l, xi, s, ka, d):
    e = xi/2; al = (l-1+ka/2)/2; M = (s+1)/2; N = (d+1-s-ka)/2; sp = s+ka
    mod = np.exp((loggamma(al+M+1j*e)+loggamma(al+0j-1j*e)-loggamma(al+N-1j*e)-loggamma(al+M+N+1j*e)).real)
    c = np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2)); return c*xi*mod*np.sin(theta(l, e, s, ka, d))
xi = 2*np.geomspace(1e-5, 1e3, 161)
for d, s, k1 in [(3, 1.2, 1.55), (3, 1.32, 1.35), (3, 1.05, 1.88), (5, 2.4, 1.15)]:
    for l in (0, 1, 2, 5):
        r = [(beta(l, xi, s, ka, d)/np.minimum(xi**2, xi**(-float(d)))).min() for ka in (1e-8, 1e-4, 1e-2, .1, .5*k1, .9*k1, k1)]
        print(f"  d={d} s={s} kappa_1={k1} l={l}: kappa=1e-8,1e-4,1e-2,0.1,k1/2,0.9k1,k1 ->", np.array2string(np.array(r), precision=3))
