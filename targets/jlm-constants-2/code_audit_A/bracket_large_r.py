# The bracket of bracket.py for very large r (1 < alpha <= 4/3), sums replaced by integrals (error O(max of the summand)).
#   upper bound for P:  exp(1-e^{2u}/2) + exp(-V(M)),  V(M) = 2Ms - M - M log(1+2s) + sum_{k in W} log(M lambda_k), |W| = M
#   lower bound for P:  P(Omega_m)
# printed: -log(bound)/((2/3) delta^3 r^{3 alpha-2}); both columns must tend to 1.
import numpy as np
LOG2PI = np.log(2*np.pi)

def psi1(x):                      # psi(1+x), accurate for small x
    x = np.asarray(x, dtype=float)
    small = np.abs(x) < 1e-3
    s = x**2/2 - x**3/6 + x**4/12 - x**5/20 + x**6/30
    with np.errstate(all='ignore'):
        f = (1+x)*np.log1p(x) - x
    return np.where(small, s, f)

def trap(f, y): return np.sum((f[1:]+f[:-1])*np.diff(y))/2

def V(r, s, M):
    # window: M consecutive k with smallest psi; ends y1<0<y2 with psi equal, y2-y1=M
    lo, hi = 0.0, M
    for _ in range(200):
        y2 = (lo+hi)/2; y1 = y2-M
        if psi1(y2/r**2) < psi1(y1/r**2): lo = y2
        else: hi = y2
    y = np.linspace(y1, y2, 20001)
    f = r**2*psi1(y/r**2) + 0.5*LOG2PI + np.log(r) + 0.5*np.log1p(y/r**2) + 1/12.
    return 2*M*s - M - M*np.log(1+2*s) + M*np.log(M) - trap(f, y)

def upper(r, m_minus_r2):
    s0 = 0.5*r**2*float(psi1(m_minus_r2/r**2)); best = 0
    for u in np.linspace(0.02, 3.0, 150)*np.log(r):
        s = s0-u
        if s < 1: continue
        M0 = 4*r*np.sqrt(s)
        v = max(V(r, s, f*M0) for f in (0.8, 0.9, 0.95, 1.0, 1.05))
        a = np.exp(min(2*u, 700))/2 - 1
        best = max(best, min(v, a) - np.log(2))
    return best

def lower(r, d):                  # d = m-r^2 ; -log P(Omega_m)
    b = abs(d); Q = r**2*float(psi1(d/r**2))
    # breakpoints: edges of W_Q +- many widths r^2/b, and logarithmic refinement at k=m
    w = r**2/b
    pts = [np.linspace(-1, 1, 200001)*(b + 60*w*np.log(r))]
    ref = np.concatenate([d + sgn*np.logspace(0, np.log10(b), 20001) for sgn in (1, -1)])
    y = np.unique(np.concatenate(pts+[ref])); y = y[np.abs(y-d) >= 1]
    L = -(Q - r**2*psi1(y/r**2)) + 0.5*(np.log1p(y/r**2) - np.log1p(d/r**2)) - np.log(16.) - 4*np.log(np.abs(y-d))
    t2 = np.exp(np.minimum(L, 6.5))
    with np.errstate(divide='ignore'):
        f = np.where(L < -30, -L, -np.log(-np.expm1(-t2)))
    assert L[0] > 5 and L[-1] > 5
    left = y < d
    return 1 + trap(f[left], y[left]) + trap(f[~left], y[~left])

print("alpha   delta        r     sign   s_0        -log(upper bd)/lead   -log(lower bd)/lead")
for alpha in (1.1, 1.2, 4/3):
    for delta in (1.0, 2.0):
        for e in ((8, 12, 16, 20, 24, 30, 40) if alpha < 1.15 else (4, 6, 8, 10, 12, 16, 20)):
            r = 10.0**e; b = delta*r**alpha; lead = 2/3*delta**3*r**(3*alpha-2)
            if b/r**2 > 0.5: continue
            for sg in (1, -1):
                print(f"{alpha:5.3f} {delta:6.1f}   1e{e:<3d}     {'+' if sg>0 else '-'}  {0.5*r**2*float(psi1(sg*b/r**2)):10.3e}      {upper(r, sg*b)/lead:10.5f}          {lower(r, sg*b)/lead:10.5f}", flush=True)
