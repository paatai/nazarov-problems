"""Section 6: necklace in which EVERY link is an admissible exit (needed for test functions on all cubes).
Balls j=1..M, 4 sample points, functions e_a (a=1,2) and e'_b. The necklace is divided into zones with directions
V_kappa=(v1,v2). Inside a zone: f_V=v1 e1+v2 e2, f_U=-v2 e1+v1 e2 (same with primes) and
 <T(f_V 1_k), f'_U 1_j> = -mu (j=k+1), +mu (j=k+2);  <T(f_U 1_k), f'_V 1_j> = -mu (k=j+1), +mu (k=j+2);  mu=-1 (|P|=1).
Between zones (and at the beginning) a finite rank kernel from Lemma C restores T e_a = target, T* e'_b = target.
Check: T(V 1_{<=c}) vanishes on all balls except c+2 (after subtracting the source), same for T*, for all cuts c
that are not within 5 balls of a transition; at the end of the chain T(V_last)=0."""
import numpy as np
rng = np.random.default_rng(5)
u = np.array([1., -1, 1, -1]); one = np.ones(4)
E, E2, rv = 7., 5., .03
zones = [12, 14, 13]; M = sum(zones); n = 4*(M+1)      # ball 0 = source P with volume 1
vol = np.array([1.]+[rv]*M); w = np.repeat(vol/4, 4)
ip = lambda f, g: (w*f*g).sum()
def on(b, vec=one): f = np.zeros(n); f[4*b:4*b+4] = vec; return f
S1 = np.array([1.]+[E]*M); S2 = np.array([1.]+[E2]*M)
e = [sum(on(b, S1[b]*v) for b in range(M+1)) for v in (one, u)]
h = [sum(on(b, S2[b]*v) for b in range(M+1)) for v in (one, u)]
def dual(b, side):                                      # dual functions to e_1,e_2 (side 0) or e'_1,e'_2 (side 1) on ball b
    F = (S1, S2)[side][b]; return [on(b, one)/(F*vol[b]), on(b, u)/(F*vol[b])]
K = np.zeros((n, n)); mu = -1.0; dirs = []; start = 1; bounds = []
for z in zones:
    ang = rng.uniform(0, 2*np.pi); v = np.array([np.cos(ang), np.sin(ang)]); dirs.append(v); r = range(start, start+z); bounds.append((start, start+z-1))
    nV = {b: v[0]*dual(b, 0)[0]+v[1]*dual(b, 0)[1] for b in r}; nU = {b: -v[1]*dual(b, 0)[0]+v[0]*dual(b, 0)[1] for b in r}
    mV = {b: v[0]*dual(b, 1)[0]+v[1]*dual(b, 1)[1] for b in r}; mU = {b: -v[1]*dual(b, 1)[0]+v[0]*dual(b, 1)[1] for b in r}
    for j in r:
        for k, s in ((j-1, -mu), (j-2, mu)):
            if k in r: K += s*np.outer(mU[j], nV[k])
        for k, s in ((j+1, -mu), (j+2, mu)):
            if k in r: K += s*np.outer(mV[j], nU[k])
    start += z
T = lambda f: K@(w*f); Ts = lambda f: K.T@(w*f)
chi = on(0); tgt = [np.zeros(n), -chi]
last = np.ones(n); last[4*(M-3):] = 0                   # near the end only multiples of V_last matter
def FRfix(reg_balls, nb):                              # restore T e_a = tgt, T* e'_b = tgt on the balls reg_balls; duals on ball nb
    global K
    reg = sum(on(b) for b in reg_balls)
    be = [(tgt[a]-T(e[a]))*reg for a in (0, 1)]; bp = [(tgt[a]-Ts(h[a]))*reg for a in (0, 1)]
    ns, ms = dual(nb, 0), dual(nb, 1); dK = np.zeros((n, n))
    for a in (0, 1):
        for b in (0, 1):
            c1, c2 = ip(be[a], h[b]*reg), ip(e[a]*reg, bp[b]); assert abs(c1-c2) < 1e-9, ("compat", reg_balls, a, b, c1, c2)
            dK -= c1*np.outer(ms[b], ns[a])
        dK += np.outer(be[a], ns[a])+np.outer(ms[a], bp[a])
    K = K+dK
FRfix([0, 1, 2], 0)                                     # source -> first zone
for (a0, b0), (a1, b1) in zip(bounds[:-1], bounds[1:]): FRfix([b0-1, b0, a1, a1+1], b0)
print("T e_a - target, T* e'_a - target (away from the end): %.1e %.1e" % (max(np.abs((T(e[a])-tgt[a])*last).max() for a in (0, 1)), max(np.abs((Ts(h[a])-tgt[a])*last).max() for a in (0, 1))))
worst = 0; cnt = 0; mx = 0
for z, (lo, hi) in enumerate(bounds):
    v = dirs[z]*rng.uniform(1, 9)
    for c in range(lo+5, hi+1 if z == len(zones)-1 else hi-4):
        ins = np.zeros(n); ins[:4*(c+1)] = 1            # balls 0..c
        for (fa, op) in ((e, T), (h, Ts)):
            f = (v[0]*fa[0]+v[1]*fa[1])*ins; r = op(f)+v[1]*chi
            q = np.ones(n); q[4*(c+2):4*(c+3)] = 0      # everything except ball c+2 (outside Q)
            worst = max(worst, np.abs(r*q).max()); mx = max(mx, np.abs(r*(1-q)).max())
        cnt += 1
print("cuts tested: %d; max |T(V 1_{<=c}) + A chi| outside ball c+2: %.1e ; size on ball c+2: %.1f" % (cnt, worst, mx))
