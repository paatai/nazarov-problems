# Theorems 1, 2, 4 on random and special polytopes.  Printed: number of bodies tested (failed runs of the geometry routines are counted, not hidden)
# and the largest ratio left/right over the family (must be < 1; for '1a strong' the difference left-right, must be < 0).
import numpy as np, sys, math
from bodies import *
rng = np.random.default_rng(1)
def ratios(P):
    d = P.shape[1]; g, V, H = centroid(P); i, r = incentre(H); Q = P[H.vertices]; o, R = circumball(Q); D = diam(Q)
    a = gauge_difference_body(Q, g-i)*d/(d-1)
    U = rng.normal(size=(200, d)); U /= np.linalg.norm(U, axis=1)[:, None]
    s = (d*(U@(g-i))-(d-1)*((Q-i)@U.T).max(0)-r).max()/D          # stronger inequality of the proof: must be < 0
    R1 = math.sqrt((d-1)/(2*d))*D
    return np.array([a, np.linalg.norm(g-i)*d/((d-1)*D), np.linalg.norm(g-i)*d/(2*(d-1)*R), s, np.linalg.norm(i-o)/R, np.linalg.norm(i-o)/R1, (R-r)/R1, np.linalg.norm(g-o)/(R*math.sqrt((d-1)/(d+1))), R*(R-r)/R1**2 if R >= R1 else 0])
names = ['1a', '1b', '1c', '1a strong(<0)', '2 R', '2 diam', '(R-r)/R1', '4', 'R(R-r)/R1^2']   # last one: proof of Theorem 2, case R >= R1
def family(name, gen, n):
    best = np.full(9, -9.0); bad = 0
    for _ in range(n):
        try: best = np.maximum(best, ratios(gen()))
        except Exception as e: bad += 1
    print('%-34s' % name, 'tested %d, failed %d; ' % (n-bad, bad), '  '.join('%s %.4f' % (a, b) for a, b in zip(names, best)), flush=True)
for d in (2, 3, 4, 5):
    n = {2: 600, 3: 500, 4: 250, 5: 120}[d]
    family('d=%d gaussian points' % d, lambda: rng.normal(size=(rng.integers(d+1, d+12), d)), n)
    family('d=%d simplices' % d, lambda: rng.normal(size=(d+1, d))*np.exp(rng.normal(size=d)*1.0), n)
    family('d=%d flat/needle boxes' % d, lambda: (rng.uniform(-1, 1, size=(rng.integers(d+1, d+15), d)))*np.exp(-4*rng.random(d)), n)
    def cone():
        k = 24 if d > 2 else 2; S = rng.normal(size=(k, d-1)) if d > 2 else np.array([[1.], [-1.]]); S /= np.linalg.norm(S, axis=1)[:, None]; rad = np.exp(rng.uniform(-3, 2)); 
        return np.r_[np.c_[S*rad, np.ones(k)], np.zeros((1, d))]
    family('d=%d cones' % d, cone, n//3)
    def wedge():        # thin wedge of Theorem 1: |y|<=eps t, |z|<=eps^2(1-eps t)
        e = np.exp(rng.uniform(-3, 0)); Y = np.array(np.meshgrid(*[[-1, 1]]*(d-2))).reshape(d-2, -1).T if d > 2 else np.zeros((1, 0)); out = []
        for y in Y:
            for z in (-1, 1): out += [np.r_[0, 0*y, z*e*e], np.r_[1, e*y, z*e*e*(1-e)]]
        return np.array(out)
    family('d=%d thin wedges (Thm 1)' % d, wedge, 40)
    def prism():        # thin body over a regular (d-1)-simplex, incentre near a vertex (Thm 2)
        e = np.exp(rng.uniform(-6, -1)); E = np.eye(d); B = np.linalg.svd(E-E.mean(0))[2][:d-1]; S = (E-E.mean(0))@B.T; S /= np.linalg.norm(S[0]-S[1]); x = (S-S[0])@(-S[0]/np.linalg.norm(S[0]))
        return np.r_[np.c_[S, e*(1-min(e*5,.5)*x)], np.c_[S, -e*(1-min(e*5,.5)*x)]]
    family('d=%d thin simplex prisms (Thm 2)' % d, prism, 40)
    def cap():
        t = rng.uniform(-.9, .95); S = rng.normal(size=(150, d)); S /= np.linalg.norm(S, axis=1)[:, None]; S = S[S[:, 0] >= t]; T = rng.normal(size=(60, d-1)); T /= np.linalg.norm(T, axis=1)[:, None]
        return np.r_[S, np.c_[np.full(60, t), T*math.sqrt(1-t*t)]]
    family('d=%d spherical caps' % d, cap, 30 if d < 5 else 10)
# Case R > R_1 of Theorem 2 (own random stream): perturbed simplices with a regular base of edge 1 and an apex of height between R_1 and the height of the regular simplex.
rng2 = np.random.default_rng(2)
def tall(d):
    E = np.eye(d); B = np.linalg.svd(E-E.mean(0))[2][:d-1]; S = (E-E.mean(0))@B.T; S /= np.linalg.norm(S[0]-S[1]); R1 = np.linalg.norm(S[0])
    P = np.r_[np.c_[S, np.zeros(d)], np.r_[np.zeros(d-1), rng2.uniform(R1, math.sqrt(1-R1*R1))][None]]
    return P+rng2.normal(size=P.shape)*rng2.choice([0, 1e-3, 1e-2])
for d in (2, 3, 4, 5): family('d=%d tall simplices (R > R_1)' % d, lambda: tall(d), 100)
