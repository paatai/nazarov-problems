# Curated by Paata Ivanisvili
# Hostile audit A: the negative slack of Lemma 6 in tests_chain.py (2).  Same family of bodies of revolution with (H1); now everything is evaluated with 40 digits at the true
# maximizer of s_K/h_K^2 (found by golden section inside the grid cell, with the poles treated exactly) and the point of K with the normal -n_1 is found by a root finder.
import numpy as np
from mpmath import mp, mpf, cos, sin, atan2, sqrt, findroot, pi
mp.dps = 40; rng = np.random.default_rng(7); print('Curated by Paata Ivanisvili\n')
P = (1, 3, 5, 7)
def loc(p, co, t):                                    # rho, f', f'' at polar angle t (exact formulas)
    c, s = cos(t), sin(t); g = sum(a*c**j for a, j in zip(co, P)); g1 = sum(-a*j*c**(j-1)*s for a, j in zip(co, P)); g2 = sum(a*j*((j-1)*(c**(j-2) if j > 1 else 0)*s*s-c**j) for a, j in zip(co, P)); R = 1+g
    return R**(mpf(1)/p), g1/(p*R), (g2/R-(g1/R)**2)/p
def geo(p, co, t):                                    # h_K(N), s_K(N), angle of N
    r, f1, f2 = loc(p, co, t); l1 = 1+f1*f1-f2; l2 = 1-f2 if sin(t) < mpf(10)**-30 else 1-f1*cos(t)/sin(t); x = f1*f1
    return r/sqrt(1+x), r*r*(1+x)**2/(l1*l2), atan2(sin(t)-f1*cos(t), cos(t)+f1*sin(t)), min(l1, l2)
def fval(p, Q, a, w):
    q = 1/sqrt(Q); b = 2-a; J = (2-3*q)*(1-a)-q*a*a/4 if p == 1 else 3*(1-q)-(mpf(5)/2-3*q)*a-q*a*a/4; z = 1-q*a/2+(w-1)*max(J, 0)/b
    return Q*a*a*((1+w)/2)**2+b**4/(4*z*z) if p == 1 else Q*a*w+b**3/(4*z*z)
def fmin(p, Q, lo):                                   # grid, then local refinement; an upper bound of the minimum up to 1e-12
    A = np.linspace(float(lo), 1, 400)[:, None]; W = 1+np.expm1(np.linspace(0, 4, 400))[None]; q = float(Q)**-.5; b = 2-A
    J = (2-3*q)*(1-A)-q*A*A/4 if p == 1 else 3*(1-q)-(2.5-3*q)*A-q*A*A/4; z = 1-q*A/2+(W-1)*np.maximum(J, 0)/b; F = float(Q)*A*A*((1+W)/2)**2+b**4/(4*z*z) if p == 1 else float(Q)*A*W+b**3/(4*z*z)
    i, j = np.unravel_index(F.argmin(), F.shape); a, w = mpf(A[i, 0]), mpf(W[0, j]); best = fval(p, Q, a, w); ha, hw = mpf(1)/400, mpf(5)/100*w
    while ha > mpf(10)**-16:
        moved = False
        for da, dw in ((ha, 0), (-ha, 0), (0, hw), (0, -hw), (ha, hw), (-ha, -hw), (ha, -hw), (-ha, hw)):
            a2, w2 = min(max(a+da, lo), mpf(1)), max(w+dw, mpf(1)); v = fval(p, Q, a2, w2)
            if v < best: a, w, best, moved = a2, w2, v, True
        if not moved: ha /= 2; hw /= 2
    return best, a, w
grid = np.linspace(0, np.pi, 801); out = {1: [], 2: []}; tries = 0
while min(len(out[1]), len(out[2])) < 400 and tries < 200000:
    tries += 1; p = int(rng.integers(1, 3)); co = rng.normal(size=4)*np.array([.5, .3, .15, .08])*rng.random()*(2.2 if p == 2 else 1.3)
    if len(out[p]) >= 400: continue
    c, s = np.cos(grid), np.sin(grid); g = sum(a*c**j for a, j in zip(co, P))
    if abs(g).max() >= .98: continue
    g1 = sum(-a*j*c**(j-1)*s for a, j in zip(co, P)); g2 = sum(a*j*((j-1)*c**max(j-2, 0)*s**2-c**j) for a, j in zip(co, P)); R = 1+g; f1 = g1/(p*R); f2 = (g2/R-(g1/R)**2)/p; l1 = 1+f1**2-f2; l2 = np.where(s < 1e-9, 1-f2, 1-f1*c/np.where(s < 1e-9, 1, s))
    if min(l1.min(), l2.min()) < 1e-3: continue
    rho = R**(1/p); h = rho/np.sqrt(1+f1**2); sK = rho**2*(1+f1**2)**2/(l1*l2); val = np.where(h < 1, sK/h**2, -1); j = int(val.argmax()); cm = [mpf(float(z)) for z in co]
    ratio = lambda t: (lambda H, S, A, m: S/H**2 if H < 1 else mpf(-1))(*geo(p, cm, t))
    if j in (0, 800): t = mpf(0) if j == 0 else +pi; axis = True
    else:
        a, b = mpf(grid[j-1]), mpf(grid[j+1]); gr = (sqrt(mpf(5))-1)/2; axis = False
        for _ in range(110):
            u, v = b-gr*(b-a), a+gr*(b-a)
            if ratio(u) > ratio(v): b = v
            else: a = u
        t = (a+b)/2
    H, S, al, m = geo(p, cm, t); Q = S/H**2
    if axis: tl = pi-t
    else:
        nr = np.arctan2(s-f1*c, c+f1*s); k = int(np.argmin(abs(nr-(np.pi-float(al))))); tl = findroot(lambda t: geo(p, cm, t)[2]-(pi-al), (mpf(grid[max(k-1, 0)]), mpf(grid[min(k+1, 800)])), solver='anderson', tol=mpf(10)**-30)
    HL, SL, _, _ = geo(p, cm, tl); d = mpf(float(rho.min()))-mpf(10)**-5; mn, a, w = fmin(p, Q, d**p); out[p].append((float((S+SL-mn)/(S+SL)), float(S+SL-mn), float(Q), axis, float(H**p+HL**p-2)))
for p in (1, 2):
    L = out[p]; print('p=%d: %d bodies, Q up to %.0f' % (p, len(L), max(x[2] for x in L)))
    for ax in (True, False):
        M = [x for x in L if x[3] == ax]
        if M: w = min(M); print('   extremal normal %s the axis: %3d bodies, smallest relative slack %.3e (absolute %.3e, Q=%.2f); smallest h_K^p+h_L^p-2: %.2e' % ('on ' if ax else 'off', len(M), w[0], w[1], w[2], min(x[4] for x in M)))
