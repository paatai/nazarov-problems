# Curated by Paata Ivanisvili
"""[A], Theorem 1 (evidence only): normalized gaps G_i = g_i/g_0 of finite equilibria of the first n+1 particles for four confining forces:
harmonic x; x+3x^2/P; log(1+4x/P); a push on the last particle only.  All must have the same limit; the harmonic ones must decrease in n."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
from gaps import solve
rng = np.random.default_rng(3)
def push(w, b, g):
    n = len(g); e = np.zeros(n); e[-1] = 1.0; c = g.copy()
    for t in (1, .5, .25, .1, .03, .01, .003, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 1e-6, 1e-7, 0.):
        g, r = solve(w, b, push=t*c+(1-t)*c.sum()*e, g0=g, itmax=100)
    return g, r
print("beta weights    n | harmonic G1, G2, G5 | relative differences of G_1..G_5: convex, concave, push | theta_n (g_0=1) | decreasing in n | residual", flush=True)
for b in (0.3, 0.6, 0.85):
    for kind in ("equal", "random", "spiky", "decaying", "growing"):
        Ns = (40, 80, 160) if kind != "growing" else (10, 20, 40)
        N = Ns[-1]+1; j = np.arange(N)
        w = {"equal": np.ones(N), "random": np.exp(rng.uniform(-3, 3, N)), "spiky": np.where(rng.random(N) < .1, 300., 1.)*np.exp(rng.uniform(-1, 1, N)),
             "decaying": (1.+j)**-.5, "growing": 1.6**j}[kind]
        prev = None; dec = True
        for n in Ns:
            v = w[:n+1]; g, r = solve(v, b); G = g/g[0]; P = g.sum()
            if prev is not None: dec &= bool(np.all(G[:len(prev)] <= prev*(1+1e-9)))
            prev = G
            if n == Ns[1]: continue
            g3, r3 = solve(v, b, f=lambda x: x+3*x**2/P, df=lambda x: 1+6*x/P, g0=g)
            gh, rh = solve(v, b, f=lambda x: P*np.log1p(4*x/P), df=lambda x: 4/(1+4*x/P), g0=g)
            gp, rp = push(v, b, g)
            d = [np.max(np.abs(x[1:6]/x[0]/G[1:6]-1)) for x in (g3, gh, gp)]
            print("%.2f %-9s %4d | %.5f %.5f %.5f | %.1e %.1e %.1e | %.1e | %s | %.0e" % (b, kind, n, G[1], G[2], G[5], *d, g[0]**(1+b), dec, max(r, r3, rh, rp)), flush=True)
print("equal weights: exponent of p_j between j=n/40 and n/10; expected 1/(1+b/2)")
for b in (0.3, 0.6, 0.85):
    n = 800; g, r = solve(np.ones(n+1), b); p = np.cumsum(g); a, z = n//40, n//10
    print("  b=%.2f  %.4f  expected %.4f" % (b, np.log(p[z]/p[a])/np.log((z+1)/(a+1)), 1/(1+b/2)), flush=True)
