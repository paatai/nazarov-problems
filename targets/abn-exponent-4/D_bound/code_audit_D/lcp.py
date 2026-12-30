# Curated by Paata Ivanisvili
# Potential theory of Sections 4.5 and 5: largest w >= 0 with Lambda w <= e~ - gamma on {w>0} (optimal stopping, linear complementarity problem), where on S: Lambda w = M-tau; off S: Lambda w <= min{M-tau, max{(Delta/2)(X_S-1)-(X+tau), -(g+tau)}}.
# Test of (4.10): |{w>0} u S| <= |S| V (g+M)/(g+tau), and of (5.1),(4.9) with w = w-bar/(pi t): max w <= |S| V (g+M)/pi log cot(pi(g+tau)/(4(g+M))).
import math, numpy as np
from martin import Martin
def solve(S, h1, M, X, g, tau, h, W):
    a, b = S[0][0]-W, S[-1][1]+W; n = int((b-a)/h); x = a+h*(np.arange(n)+.5); inS = np.zeros(n, bool)
    for p, q in S: inS |= (x > p) & (x < q)
    f = np.full(n, M-tau); Mt = Martin(S); D = h1-M; e = D/2*(Mt.X(x[~inS])-1); f[~inS] = np.minimum(M-tau, np.maximum(e-(X+tau), -(g+tau)))
    d = np.abs(np.arange(n)); d = d.astype(float); d[0] = 1; row = -1/(h*(d*d-.25))/np.pi; row[0] = 4/h/np.pi; from scipy.linalg import toeplitz
    L = toeplitz(row); act = np.ones(n, bool)
    for it in range(200):
        I = np.flatnonzero(act); w = np.zeros(n); w[I] = np.linalg.solve(L[np.ix_(I, I)], f[I]); r = L @ w-f; new = (act & (w > 0)) | (~act & (r < -1e-10))
        if (new == act).all(): break
        act = new
    return x, h, inS, w, act
def test(S, h1, M, X, g, tau, h=.004):
    m = sum(q-p for p, q in S); V = math.sqrt((X+h1)/(X+M)); Zb = V*(g+M)/(g+tau); wb = V*(g+M)/math.pi*math.log(1/math.tan(math.pi*(g+tau)/(4*(g+M)))); W = min(.55*m*Zb+.1, 6.); x, h, inS, w, act = solve(S, h1, M, X, g, tau, h, W); ms = inS.sum()*h
    return ((act | inS).sum()*h)/ms/Zb, w.max()/ms/wb
if __name__ == '__main__':
    rng = np.random.default_rng(2); r = lambda q: tuple(round(float(v), 4) for v in q); s0 = math.sin(math.pi*.1/1.2)
    print('interval S, h1 = M = .5, g = X = .1, h = .004, .002, .001:', [r(test([(0., 1.)], .5, .5, .1, .1, 0., h=hh)) for hh in (.004, .002, .001)], f'; exact values {1/s0/6:.4f} and 1')
    print('interval S, h1 = .9, M = .1:', r(test([(0., 1.)], .9, .1, .1, .1, 0., h=.002)), '; h1 = .8, M = .2, X = .3, g = .1, tau = .1:', r(test([(0., 1.)], .8, .2, .3, .1, .1, h=.002)))
    def make(l, ga): S = []; y = 0.; l = l/l.sum(); [S.append((y+(float(ga[i-1]) if i else 0), (y := y+(float(ga[i-1]) if i else 0)+float(l[i])))) for i in range(len(l))]; return S
    a = b = (0,)
    for it in range(150):
        h1 = float(rng.uniform(.3, 1)); M = h1*float(np.exp(rng.uniform(-3, 0))); g = float(np.exp(rng.uniform(-2.6, .5))); X = g*float(np.exp(rng.uniform(0, 1.5))) if rng.random() < .5 else g; tau = M*float(rng.uniform(0, .9)) if rng.random() < .5 else 0.
        n = int(rng.integers(1, 6)); S = make(np.exp(rng.uniform(-1.5, 0, n)), np.exp(rng.uniform(-3, .5, max(n-1, 1))))
        if S[-1][1] > 3.5: continue
        q = test(S, h1, M, X, g, tau, h=.006); P = (n, round(h1, 2), round(M, 3), round(X, 3), round(g, 3), round(tau, 3)); a = max(a, (q[0],)+P); b = max(b, (q[1],)+P)
    print('random sets S (1 to 5 teeth), random h1, M, X, g, tau: largest |Z|/bound (4.10) =', a, '; largest max w/bound (5.1) =', b)
    a = b = (0,)
    for pr in ((1., .3, .2, .2, 0.), (1., .05, .1, .1, 0.), (1., .3, .4, .15, .05)):       # local search over S
        n = 6; l, ga = np.ones(n), np.full(n-1, .25); cur = -1
        for it in range(70):
            l2, g2 = (l, ga) if it == 0 else (l*np.exp(rng.normal(0, .2, n)), ga*np.exp(rng.normal(0, .3, n-1))); S = make(l2, g2)
            if S[-1][1] > 4.5: continue
            q = test(S, *pr, h=.008); a = max(a, (q[0],)+pr); b = max(b, (q[1],)+pr); v = max(q)
            if v > cur: cur, l, ga = v, l2, g2
    print('local search over S with 6 teeth: largest quotients', a, b)
