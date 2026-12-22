# Curated by Paata Ivanisvili
"""[A], Theorem 1 (evidence only): normalized gaps G_i = g_i/g_0 of finite equilibria for four different confinements of the first n+1
particles (harmonic; f=p^3; f=p^(1/2); a push on the last particle only).  All must have the same limit; the harmonic ones must decrease in n."""
import numpy as np
from gaps import solve
rng = np.random.default_rng(3)
print("beta weights    n | harmonic G1, G2, G5 | relative differences of G_1..G_5: cube, root, push | theta_n (g_0=1) | decreasing in n | residual", flush=True)
for b in (0.2, 0.5, 0.85):
    for kind in ("equal", "random", "spiky", "decaying", "growing"):
        Ns = (40, 80, 160, 320) if kind != "growing" else (10, 20, 40)
        N = Ns[-1]+1; j = np.arange(N)
        w = {"equal": np.ones(N), "random": np.exp(rng.uniform(-3, 3, N)), "spiky": np.where(rng.random(N) < .1, 300., 1.)*np.exp(rng.uniform(-1, 1, N)),
             "decaying": (1.+j)**-.5, "growing": 1.6**j}[kind]
        prev = None; dec = True
        for n in Ns:
            g, r = solve(w[:n+1], b); G = g/g[0]
            if prev is not None: dec &= bool(np.all(G[:len(prev)] <= prev*(1+1e-9)))
            prev = G
        p1 = g.sum(); s = g*(p1**-(3-1)/1)**(1/(3+b))
        g3, r3 = solve(w, b, f=lambda x: x**3, df=lambda x: 3*x**2, g0=g*p1**(-2/(3+b)))
        gh, rh = solve(w, b, f=lambda x: np.sqrt(x), df=lambda x: .5/np.sqrt(np.maximum(x, 1e-300)), g0=g*p1**(.5/(.5+b)))
        c = np.zeros(N-1); c[-1] = w[-1]; gp, rp = solve(w, b, push=c, g0=g)
        d = [np.max(np.abs(x[1:6]/x[0]/G[1:6]-1)) for x in (g3, gh, gp)]
        print("%.2f %-9s %4d | %.5f %.5f %.5f | %.1e %.1e %.1e | %.1e | %s | %.0e" % (b, kind, n, G[1], G[2], G[5], *d, g[0]**(1+b), dec, max(r, r3, rh, rp)), flush=True)
print("equal weights: exponent of p_j between j=n/40 and n/10; expected 1/(1+b/2)")
for b in (0.2, 0.5, 0.85):
    n = 1000; g, r = solve(np.ones(n+1), b); p = np.cumsum(g); a, z = n//40, n//10
    print("  b=%.2f  %.4f  expected %.4f" % (b, np.log(p[z]/p[a])/np.log((z+1)/(a+1)), 1/(1+b/2)), flush=True)
