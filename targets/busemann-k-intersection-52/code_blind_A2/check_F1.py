"""Curated by Paata Ivanisvili
Test of (F1) in the form of Section 0, for even functions of any sign (n = 2: all even functions; n = 3, 4, 5: zonal ones).
R(f) = ||T_k f||_Q / (A_{n,k} ||f||_P).  From random starts that change sign we iterate f -> |T_k f|^{Q-2} T_k f, which never
decreases R (paper, Theorem 7.3(a)).  Printed: the largest R of the starting functions, and the smallest and largest R after the
iteration (the claim is R <= 1).  Evidence only."""
import numpy as np
from scipy.special import eval_gegenbauer, roots_gegenbauer, roots_legendre
rng = np.random.default_rng(3)
def run(n, k, starts=60, J=50, steps=400):
    x, wx = roots_legendre(300) if n == 2 else roots_gegenbauer(300, (n-2)/2); P, Q = n/(n-k), n/k      # weight (1-x^2)^{(n-3)/2}
    m = np.cumprod(np.concatenate([[1.0], [-(2*i+k)/(2*i+n-k) for i in range(J-1)]]))
    if n == 2: t = (x+1)*np.pi/2; w = wx/2; B = np.array([np.cos(2*j*t) for j in range(J)])
    else: w = wx/wx.sum(); B = np.array([eval_gegenbauer(2*j, (n-2)/2, x) for j in range(J)])
    G = (B*w)/((B*B)@w)[:, None]
    T = lambda f: (m*(G@f))@B
    R = lambda f: np.sum(w*np.abs(T(f))**Q)**(1/Q)/np.sum(w*np.abs(f)**P)**(1/P)
    first, last = [], []
    while len(first) < starts:
        L = rng.integers(1, 8); f = np.r_[0.5*rng.normal(), rng.normal(size=L)]@(B[:L+1]/np.sqrt((B[:L+1]**2)@w)[:, None])
        if f.min() > 0 or f.max() < 0: continue
        first.append(R(f))
        for _ in range(steps):
            u = T(f); f = np.abs(u)**(Q-2)*u; f /= np.abs(f).max()
        last.append(R(f))
    return max(first), min(last), max(last)
for n, ks in ((2, (0.5, 0.8)), (3, (0.8, 1.0, 1.3)), (4, (1.0, 1.5)), (5, (1.5, 2.0))):
    for k in ks: a, b, c = run(n, k); print(f"n={n} k={k}: starts R <= {a:.4f};  after the iteration {b:.6f} <= R <= {c:.6f}")
