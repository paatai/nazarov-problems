# Curated by Paata Ivanisvili
# (1) brute force check of the component finder of lemma9.py; (2) exact identities of Prop. 7 and of the decomposition in Theorem C,
# in the finite model Z_N (they use only that 1_{x<T} and P_{<S} are increasing families of orthogonal projections).
import random, io, contextlib
from fractions import Fraction as Q
with contextlib.redirect_stdout(io.StringIO()):
    from lemma9 import comps, meas, c
random.seed(11); bad = 0; cnt = 0
for _ in range(300):
    x = Q(0); E = []
    for _ in range(random.randint(1, 8)):
        gap = Q(random.randint(1, 1000), 10**random.randint(0, 3)); ln = Q(random.randint(1, 100), 10**random.randint(0, 3))
        E.append((x+gap, x+gap+ln)); x += gap+ln
    U = comps(E); L = [l for l, r in E]; Rr = [r for l, r in E]
    lo, hi = U[0][0]-5, U[-1][1]+5
    for _ in range(60):
        p = lo+(hi-lo)*Q(random.randint(1, 10**6-1), 10**6)
        ys = [p]+[l for l in L if l < p]; zs = [p]+[r for r in Rr if r > p]
        brute = any(z > y and meas(E, y, z) > c*(z-y) for y in ys for z in zs)
        cnt += 1; bad += brute != any(a < p < b for a, b in U)
print("component finder: points", cnt, " disagreements", bad)

import numpy as np
rng = np.random.default_rng(2); N = 240; w = 0
F = np.fft.fft(np.eye(N))/np.sqrt(N)
for _ in range(200):
    T1, T = sorted(rng.choice(np.arange(5, N-5), 2, replace=False)); S1, S = sorted(rng.choice(np.arange(5, N-5), 2, replace=False))
    f = rng.normal(size=N)+1j*rng.normal(size=N); f /= np.linalg.norm(f)
    X = lambda t, u: np.where(np.arange(N) < t, u, 0)
    P = lambda s, u: F.conj().T @ X(s, F @ u)
    n = np.linalg.norm
    up = X(T1, f); h = up-P(S, up); f1 = f-h; f2 = f1-P(S1, f1)
    e = [n(f1-(f-up+P(S, up))), n(X(S, F @ (f1-f))), n(P(S1, f1)-P(S1, f))]
    fh2 = F @ f2; e.append(n(X(S, fh2-np.where(np.arange(N) >= S1, F @ f, 0))))
    e.append(n(X(T, f)-X(T, f2)-X(T, P(S1, f))-X(T, h)))
    e.append(max(0, n(P(S, X(T, h)))-n(P(S, up))))
    e.append(max(0, n(X(T, f2)-X(T, f-up))-n(P(S, up))-n(X(T, P(S1, f)))))
    # own variant: v = P_{>=S'}( f 1_{x>=T'} )
    v0 = f-up; v = v0-P(S1, v0)
    e.append(max(0, n(P(S, X(T, f))-P(S, X(T, v)))-2*n(P(S, up))-n(X(T, P(S1, f)))))
    # decomposition in Theorem C
    u = X(T, f); g1 = f-(u-P(S, u)); g = g1-P(S, g1); hh = f-g
    e += [n(X(S, F @ g)), n(X(T, g)-X(T, P(S, u)-P(S, f))), n(g-((f-u)-P(S, f-u))), max(0, n(hh)-n(u)-n(P(S, f))), max(0, n(g)-1)]
    w = max(w, max(e))
print("identities of Prop. 7 and of the decomposition: max error", w)
