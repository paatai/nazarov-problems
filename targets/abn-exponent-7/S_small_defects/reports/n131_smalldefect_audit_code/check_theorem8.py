# Curated by Paata Ivanisvili
# Theorem 8 on examples: |S| = |T| = 1, T = two intervals [1-z|e|z] with defect d(T) = delta, S = interval of length 1-mu plus 1 to 3 small pieces (total mass mu) anywhere. E(S,tT) = log 1/(1-lambda_1), exact largest eigenvalue (Gauss-Legendre).
# For t -> oo E(S,tT) = 2 pi t A(S,T)+O(log t). Theorem 8 (for extremely small d(S)): 2A <= 1-delta/5; for S = interval 2A = 1-delta. Test: hill climbing over the pieces (maximize E at t = 6), then the slope between t = 5 and t = 8 divided by the slope for two intervals.
import numpy as np, time
from martin import Martin
rng = np.random.default_rng(5); GX = {n: np.polynomial.legendre.leggauss(n) for n in range(4, 90)}
def E(S, Z, t):
    X = []; W = []
    for a, b in S: n = int(min(89, 12+5*t*(b-a)+(6 if b-a > .03 else 0))); x, w = GX[n]; X.append((a+b)/2+(b-a)/2*x); W.append((b-a)/2*w)
    X = np.concatenate(X); W = np.sqrt(np.concatenate(W)); D = X[:, None]-X[None]; K = np.zeros(D.shape, complex)
    for a, b in Z: K += np.exp(1j*np.pi*t*(a+b)*D)*t*(b-a)*np.sinc(t*(b-a)*D)
    return -np.log(max(1-np.linalg.eigvalsh(K*W[:, None]*W[None])[-1], 1e-16))
def Tset(z, e): return [(0, 1-z), (1-z+e, 1+e)]
def build(mu, par):                                 # par: list of (side, gap to the previous piece, weight)
    w = np.array([p[2] for p in par]); w = mu*w/w.sum(); S = [(0., 1-mu)]; r = 1-mu; l = 0.
    for (sd, g, _), m in zip(par, w):
        if sd > 0: S.append((r+g, r+g+m)); r += g+m
        else: S.append((l-g-m, l-g)); l -= g+m
    return S
s0 = (E([(0, 1)], [(0, 1)], 8.)-E([(0, 1)], [(0, 1)], 5.))/(3*np.pi); worst = -9
for z, e in ((.3, .02), (.15, .1), (.45, .3), (.05, .5), (.3, 1.5)):
    Z = Tset(z, e); dl = 1-2*Martin(Z, n=3000).max(); sI = (E([(0, 1)], Z, 8.)-E([(0, 1)], Z, 5.))/(3*np.pi)/s0
    for mu in (.003, .03):
        best = -9; t0 = time.time()
        while time.time()-t0 < 6:
            k = int(rng.integers(1, 4)); par = [(rng.choice([-1, 1]), float(np.exp(rng.uniform(-6, 1.5))), float(rng.random()+.05)) for _ in range(k)]; cur = E(build(mu, par), Z, 6.); h = .5
            for it in range(40):
                q = [(sd, g*float(np.exp(h*rng.normal())), w*float(np.exp(h*rng.normal()))) for sd, g, w in par]; v = E(build(mu, q), Z, 6.)
                if v > cur: cur, par = v, q
                else: h = max(.05, .95*h)
            if cur > best: best = cur; bp = par
        S = build(mu, bp); dS = 1-2*Martin(S, n=3000).max(); sl = (E(S, Z, 8.)-E(S, Z, 5.))/(3*np.pi)/s0; worst = max(worst, (sl-(1-dl/5))/dl)
        print(f'T: z = {z}, e = {e}, d(T) = {dl:.4f}; S: mu = {mu}, d(S) = {dS:.5f}; slope quotient {sl:.4f} (S = interval: {sI:.4f}, 1-d(T) = {1-dl:.4f}, 1-d(T)/5 = {1-dl/5:.4f})', flush=True)
print(f'largest (slope quotient - (1-d(T)/5))/d(T) = {worst:.3f} (negative: no contradiction)')
