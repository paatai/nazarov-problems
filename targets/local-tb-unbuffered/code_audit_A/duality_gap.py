"""Curated by Paata Ivanisvili

Test of the duality step used in the proof of Proposition B'' ("Cotlar: the proof of Lemma 2 works with T in place
of T_delta").  That step needs   int beta T(f) dx = int f T*(beta) dx   for f in L^p, beta in L^q, 1/p+1/q > 1, and a
kernel that is NOT assumed to be bounded.

Example (d = 1).  h odd, smooth, supported in |n| < log 2,
      K(x,y) = (xy)^{-1/2} h(log(x/y))  for x,y > 0,   K = 0 otherwise.
K is a standard kernel (alpha = 1), K(y,x) = -K(x,y), and T is unitarily equivalent to convolution with h, so it is
bounded on L^2 with norm <= ||h||_1.
      f(x) = x^{-1/2} F(log x),  F = 1 for t < -2, F = 0 for t > -1, smooth.
f is in L^p(0,1) for every p < 2.  T f = x^{-1/2} (h*F)(log x) is smooth with compact support in (0,infinity),
because int h = 0.  T* = -T.  If the duality step were true with beta = f, then int f Tf = int f T*f = - int f Tf = 0.
Exact value: int f Tf = (1/2) int n h(n) dn, which is not 0.
"""
import numpy as np
from scipy.integrate import quad

L = np.log(2.0)

def bump(s):
    s = np.asarray(s, float)
    out = np.zeros_like(s)
    m = np.abs(s) < 1
    out[m] = np.exp(-1.0 / (1.0 - s[m] ** 2))
    return out

def h(n):
    return np.asarray(n) * bump(np.asarray(n) / L)

def smoothstep(s):
    """1 for s<=0, 0 for s>=1, C^infinity"""
    s = np.asarray(s, float)
    a = np.where(s < 1, np.exp(-1.0 / np.maximum(1 - s, 1e-300)), 0.0)
    b = np.where(s > 0, np.exp(-1.0 / np.maximum(s, 1e-300)), 0.0)
    return a / (a + b)

def F(t):
    return smoothstep(np.asarray(t) + 2.0)

exact = 0.5 * quad(lambda n: float(n * h(n)), -L, L, epsabs=1e-13)[0]

dn = 1e-3
t = np.arange(-40, 5, dn)
n = np.arange(-L, L + dn / 2, dn)
hn = h(n)
hn -= hn.mean()
Ft = F(t)
conv = np.convolve(Ft, hn, mode="same") * dn
valid = (t > -35) & (t < 4)
val = np.sum(conv[valid] * Ft[valid]) * dn          # int f Tf dx = int F (h*F) dt

print("int h                      = %.3e (must be 0)" % (np.sum(hn) * dn))
print("support of h*F (|.|>1e-9)  = [%.3f, %.3f] in t = log x" % (t[valid][np.abs(conv[valid]) > 1e-9].min(),
                                                                   t[valid][np.abs(conv[valid]) > 1e-9].max()))
print("int f Tf   (numerical)     = %.8f" % val)
print("(1/2) int n h(n) dn        = %.8f" % exact)
print("int f T*f  = - int f Tf    = %.8f   -> the two sides of the duality step differ by %.8f" % (-val, 2 * val))

# The same with the kernel truncated at |x-y|>delta: the kernel is bounded, Fubini holds, int f T_delta f = 0 for every delta,
# but T_delta f does NOT stay bounded in L^r, r > 2, although Tf vanishes near 0.  So truncating T does not keep the testing
# condition 1_Q T b_Q in L^{q'} (q' > 2), and the limit delta -> 0 cannot be used to save the duality step.
print("\ntruncated operator (kernel K 1_{|x-y|>delta}, bounded):")
for delta in [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]:
    ds = 4e-3
    s = np.arange(np.log(delta) - 6, 1.0, ds)           # x = e^s
    x = np.exp(s)
    ker = h(s[:, None] - s[None, :]) * (np.abs(x[:, None] - x[None, :]) > delta)
    Fs = F(s)
    Tdf = ker @ Fs * ds                                  # = x^{1/2} T_delta f(x)
    near = s < -4                                        # there Tf = 0
    nr = lambda r: (np.sum((np.abs(Tdf[near]) * x[near] ** -0.5) ** r * x[near]) * ds) ** (1 / r)
    print("  delta=%.0e  int f T_delta f = %+.1e   ||T_delta f||_{L^1.5(0,e^-4)} = %.2e   ||T_delta f||_{L^4(0,e^-4)} = %.2e"
          % (delta, np.sum(Tdf * Fs) * ds, nr(1.5), nr(4.0)))
