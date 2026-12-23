# Curated by Paata Ivanisvili
"""[A], Theorem 1 (evidence only): normalized gaps G_i = g_i/g_0 of finite equilibria of the first n+1 particles for three confining forces
f(x) = x, x+3x^2/P, P log(1+4x/P) (P = length).  All must have the same limit; the harmonic ones must decrease in n; theta_n (for g_0=1) -> 0."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from gaps import solve
rng = np.random.default_rng(3)
print("beta weights    n | harmonic G1, G2, G5 | relative differences of G_1..G_5: convex, concave | theta_n (g_0=1) | decreasing in n | residual", flush=True)
for b in (0.5, 0.85):
    for kind in ("equal", "random", "spiky", "growing"):
        Ns = (30, 60, 120) if kind != "growing" else (10, 20, 40)
        N = Ns[-1]+1; j = np.arange(N)
        w = {"equal": np.ones(N), "random": np.exp(rng.uniform(-3, 3, N)), "spiky": np.where(rng.random(N) < .1, 300., 1.)*np.exp(rng.uniform(-1, 1, N)),
             "growing": 1.6**j}[kind]
        prev = None; dec = True
        for n in Ns:
            v = w[:n+1]; g, r = solve(v, b, tol=1e-10); G = g/g[0]; P = g.sum()
            if prev is not None: dec &= bool(np.all(G[:len(prev)] <= prev*(1+1e-8)))
            prev = G
            if n == Ns[1]: continue
            g3, r3 = solve(v, b, f=lambda x: x+3*x**2/P, df=lambda x: 1+6*x/P, g0=g, tol=1e-10)
            gh, rh = solve(v, b, f=lambda x: P*np.log1p(4*x/P), df=lambda x: 4/(1+4*x/P), g0=g, tol=1e-10)
            d = [np.max(np.abs(x[1:6]/x[0]/G[1:6]-1)) for x in (g3, gh)]
            print("%.2f %-9s %4d | %.5f %.5f %.5f | %.1e %.1e | %.1e | %s | %.0e" % (b, kind, n, G[1], G[2], G[5], *d, g[0]**(1+b), dec, max(r, r3, rh)), flush=True)
print("equal weights: exponent of p_j between j=10 and 40, n=400; expected 1/(1+b/2)")
for b in (0.5, 0.85):
    n = 400; g, r = solve(np.ones(n+1), b, tol=1e-9); p = np.cumsum(g); a, z = 10, 40
    print("  b=%.2f  %.4f  expected %.4f" % (b, np.log(p[z]/p[a])/np.log((z+1.)/(a+1)), 1/(1+b/2)), flush=True)
