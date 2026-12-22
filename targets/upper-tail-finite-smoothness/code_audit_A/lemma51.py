# Curated by Paata Ivanisvili
# Lemma 5.1, m=2, unit ball: evaluate the exact upper bound of the proof,
#   I(P) = int_B |det D^2 g| 1{|d_1 g|<=t1, |d_2 g|<=t2} dx,  g = P + R,
# for polynomials P of degree <= D with jets of size 10^0..10^6 (also near-squares, "valleys"),
# and a rough part R with C^2 norm <= K. The claim: I(P) <= C (1+K)^2 (1+|t|)^2 uniformly in P.
# Adaptive evaluation: the integrand lives on {|grad g| small}, so we refine cells that can meet it.
import numpy as np
rng = np.random.default_rng(1)

def poly_mon(D):
    return [(i, j) for i in range(D + 1) for j in range(D + 1 - i)]

def ev(coef, mon, x, y):
    g1 = np.zeros_like(x); g2 = np.zeros_like(x)
    h11 = np.zeros_like(x); h12 = np.zeros_like(x); h22 = np.zeros_like(x)
    for c, (i, j) in zip(coef, mon):
        if c == 0: continue
        if i >= 1: g1 += c * i * x**(i-1) * y**j
        if j >= 1: g2 += c * j * x**i * y**(j-1)
        if i >= 2: h11 += c * i * (i-1) * x**(i-2) * y**j
        if j >= 2: h22 += c * j * (j-1) * x**i * y**(j-2)
        if i >= 1 and j >= 1: h12 += c * i * j * x**(i-1) * y**(j-1)
    return g1, g2, h11, h12, h22

def rough(x, y, K, w, ph, a):
    # sum of plane waves normalised so that |R|_{C^2} <= K
    g1 = np.zeros_like(x); g2 = np.zeros_like(x)
    h11 = np.zeros_like(x); h12 = np.zeros_like(x); h22 = np.zeros_like(x)
    for (w1, w2), p, c in zip(w, ph, a):
        c = c * K / max(1.0, w1*w1 + w2*w2)
        s = np.sin(w1*x + w2*y + p); co = np.cos(w1*x + w2*y + p)
        g1 += c*w1*co; g2 += c*w2*co
        h11 -= c*w1*w1*s; h12 -= c*w1*w2*s; h22 -= c*w2*w2*s
    return g1, g2, h11, h12, h22

def integral(coef, mon, K, t, w, ph, a, levels=30, cap=600_000):
    # adaptive subdivision of [-1,1]^2; Lipschitz test with a sampled bound for |D^2 g|
    n0 = 32
    s = 2.0 / n0
    c = -1 + s * (np.arange(n0) + .5)
    X, Y = np.meshgrid(c, c); X = X.ravel(); Y = Y.ravel()
    tot = 0.0
    for lev in range(levels):
        P = ev(coef, mon, X, Y); R = rough(X, Y, K, w, ph, a)
        G = [p + r for p, r in zip(P, R)]
        nH = np.sqrt(G[2]**2 + 2*G[3]**2 + G[4]**2)
        # crude third-derivative allowance: factor 3 on |D^2 g| + K
        lip = (3*nH + 3*K + 1e-9) * s * 0.75
        far = (np.abs(G[0]) > t[0] + lip) | (np.abs(G[1]) > t[1] + lip)
        ins = (np.abs(G[0]) < t[0] - lip) & (np.abs(G[1]) < t[1] - lip)
        inB = X*X + Y*Y <= 1
        det = np.abs(G[2]*G[4] - G[3]**2)
        tot += (det[ins & inB]).sum() * s * s
        rem = ~(far | ins)
        X = X[rem]; Y = Y[rem]
        if len(X) == 0: return tot
        if lev == levels - 1 or 4*len(X) > cap:
            P = ev(coef, mon, X, Y); R = rough(X, Y, K, w, ph, a)
            G = [p + r for p, r in zip(P, R)]
            ok = (np.abs(G[0]) <= t[0]) & (np.abs(G[1]) <= t[1]) & (X*X + Y*Y <= 1)
            det = np.abs(G[2]*G[4] - G[3]**2)
            return tot + det[ok].sum() * s * s
        s /= 2
        X = np.concatenate([X - s/2, X - s/2, X + s/2, X + s/2])
        Y = np.concatenate([Y - s/2, Y + s/2, Y - s/2, Y + s/2])
    return tot

D = 4
mon = poly_mon(D)
print("m=2, D=4; ratio I/((1+K)^2(1+|t|)^2), max over samples")
for K in [0.0, 1.0]:
    for scale in [1e0, 1e3, 1e6]:
        best = 0; bestv = 0
        for trial in range(6):
            coef = rng.standard_normal(len(mon)) * scale
            w = rng.normal(size=(6, 2)) * 12; ph = rng.uniform(0, 6.28, 6); a = rng.dirichlet(np.ones(6)) * 0.5
            t = np.array([1.0, 1.0])
            v = integral(coef, mon, K, t, w, ph, a) / ((1+K)**2 * (1+np.sqrt(2))**2)
            best = max(best, v)
            # valley: P = scale*(quadratic form)^2 or square of a curve
            q = rng.standard_normal(6)
            # (q0 + q1 x + q2 y + q3 x^2 + q4 xy + q5 y^2)^2
            lin = {(0,0): q[0]*0.3, (1,0): q[1], (0,1): q[2], (2,0): q[3], (1,1): q[4], (0,2): q[5]}
            sq = {}
            for k1, v1 in lin.items():
                for k2, v2 in lin.items():
                    kk = (k1[0]+k2[0], k1[1]+k2[1]); sq[kk] = sq.get(kk, 0) + v1*v2
            coef2 = np.array([scale * sq.get(mm, 0.0) for mm in mon])
            v = integral(coef2, mon, K, t, w, ph, a) / ((1+K)**2 * (1+np.sqrt(2))**2)
            bestv = max(bestv, v)
        print(f"K={K:3.1f} size of P={scale:8.0e}: generic max ratio {best:8.3f}   valley (square of a conic) max ratio {bestv:8.3f}", flush=True)
