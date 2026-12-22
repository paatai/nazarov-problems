"""Curated by Paata Ivanisvili
Further bodies for Theorem 4 (evidence only): l_r-sums with r close to 1, unbalanced sizes (long and flat bodies), random unconditional meridians.  Same formulas as check_ratio.py."""
import numpy as np
from check_ratio import run
rng = np.random.default_rng(3); worst = {}
def lsum(r, c): return (lambda x: -np.log(np.sin(x)**r+(np.cos(x)/c)**r)/r), (lambda x: -(np.sin(x)**(r-1)*np.cos(x)-np.cos(x)**(r-1)*np.sin(x)/c**r)/(np.sin(x)**r+(np.cos(x)/c)**r))
def mix(cs, al):                                   # gauge = l_4 combination of l_{r_i}-sums with sizes c_i (smooth, convex, unconditional)
    fs = [lsum(r, c) for r, c in cs]
    def lr(x): return -0.25*np.log(sum(a*np.exp(-4*f[0](x)) for a, f in zip(al, fs)))
    def dl(x): w = [a*np.exp(-4*f[0](x)) for a, f in zip(al, fs)]; return sum(wi*f[1](x) for wi, f in zip(w, fs))/sum(w)
    return lr, dl
for n in (12, 20, 50, 200):
    best = (0, None); rows = []
    for q in (1, 2, n//2):
        for r in (1.0, 1.05, 1.2, 2.5, 8.0):
            for c in (0.2, 1.0, 5.0): rows.append((q, f"l_{r}-sum, size ratio {c}", lsum(r, c)))
        for t in range(8 if n < 200 else 4):
            m = rng.integers(2, 4); cs = [(rng.uniform(1.0, 6.0), np.exp(rng.normal()*0.7)) for _ in range(m)]; rows.append((q, "random mix "+", ".join(f"({a:.2f},{b:.2f})" for a, b in cs), mix(cs, rng.dirichlet(np.ones(m)))))
    for q, nm, (f, df) in rows:
        D, d, chk = run(n-q, q, f, df); v = n*n*D/d
        if v > best[0]: best = (v, f"q={q} {nm}")
        if v < -1e-6 or d < 0 or abs(chk) > 1e-10: print("   CHECK", n, q, nm, D, d, chk, flush=True)
    print(f"n={n:3d}: {len(rows)} bodies, largest n^2 D(M)/delta = {best[0]:.3f} for {best[1]};  near the ball, degree 4: {6*n*n/((n+3)*(n+4)):.3f}", flush=True)
