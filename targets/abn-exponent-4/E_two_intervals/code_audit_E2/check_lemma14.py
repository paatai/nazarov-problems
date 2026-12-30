# Curated by Paata Ivanisvili
# Own test of Lemma 14 (half-line lemma with gain), of its Steps 1 and 2, of (13.2), of Step 4 and of Lemma 15.
import numpy as np, sys
from martin import Martin
rng = np.random.default_rng(3)
def major(P):                                   # P = [(gap, length), ...]; returns K(P), and data
    y = 0; I = []
    for g, l in P: I.append((y+g, y+g+l)); y += g+l
    W = [(a**.5, b**.5) for a, b in I]; G = [(-b, -a) for a, b in W[::-1]]+W
    if W[0][0] == 0: G = [(-b, -a) for a, b in W[:0:-1]]+[(-W[0][1], W[0][1])]+W[1:]
    M = Martin(G); K = 0; cur = 0
    for j in range(len(G)-1, len(G)-1-len(W), -1):
        x, u = M.at(j); a, b = G[j]; k = x > max(a, 0) if a < 0 else x > a; x, u = x[k], u[k]; r = np.maximum(np.maximum.accumulate(u[::-1])[::-1], cur); ph = np.arccos(np.clip(-(x-(a+b)/2)/((b-a)/2), -1, 1)); h = np.pi/len(M.x[j]); K += (r*(b-a)/2*np.sin(ph)).sum()*h; cur = r.max()
        left = G[j-1][1] if j-1 >= 0 else 0; lo = max(left, 0) if j > len(G)-len(W) else 0; K += cur*max(a-lo, 0)
    return 2/np.pi*K, I
def Xi(I, both=False):
    s = 0; e = 0; ends = [0]+[b for a, b in I]; F = 0
    for j, (a, b) in enumerate(I):
        yy = a+(b-a)*(np.arange(400)+.5)/400; r = sum((I[i][0]-ends[i])/(yy-ends[i]) for i in range(j+1)); s += np.minimum(1, r).mean()*(b-a)
    return s
def quot(P):
    K, I = major(P); m = sum(l for g, l in P); return (m/2-K)/Xi(I), K, m
def shift(P): D = P[0][0]**.5; y = 0; Q = []; e = 0
def shifted(P):
    D = P[0][0]**.5; y = 0; I = []
    for g, l in P: I.append((((y+g)**.5-D)**2, ((y+g+l)**.5-D)**2)); y += g+l
    Q = []; e = 0
    for a, b in I: Q.append((max(a-e, 0), b-a)); e = b
    return Q
if __name__ == '__main__':
    d = np.linspace(1e-6, .999999, 2000001); print('Step 4: min of 2.54(-log(1-d)) - 2d - 3d^2 on a grid:', (2.54*-np.log1p(-d)-2*d-3*d*d).min(), '; (1/2-1/pi)(1-exp(-1/2.54)) =', (.5-1/np.pi)*(1-np.exp(-1/2.54)))
    best = (9,); w1 = w2 = 9; wl = 9
    for it in range(4000):
        M = rng.integers(1, 9); P = [(float(np.exp(rng.uniform(-9, 2))), float(np.exp(rng.uniform(-9, 0)))) for _ in range(M)]; q, K, m = quot(P); best = min(best, (q, P), key=lambda t: t[0])
        if it < 1200:                                                           # Steps 1 and 2 separately
            Q = shifted(P); m1 = sum(l for g, l in Q); K1 = major(Q)[0]; D = P[0][0]**.5; L = sum(((sum(g+l for g, l in P[:i+1]))**.5-(sum(g+l for g, l in P[:i+1])-P[i][1])**.5) for i in range(len(P)))
            assert abs(m-m1-2*D*L) < 1e-6*m; w1 = min(w1, (K1+2/np.pi*D*L-K)/m)
            if len(P) > 1: K2 = major(Q[1:])[0]; w2 = min(w2, (Q[0][1]/2+K2-K1)/m)
        I = major(P)[1] if it < 400 else None
        if I: n = rng.integers(1, len(P)+1); gam = sum(g for g, l in P[:n]); qn = sum(l for g, l in P[n-1:]); eta = gam/qn; wl = min(wl, (Xi(I)-gam*(np.log(1/eta)-1))/gam) if eta < 1 else wl
    print(f'4000 random sets, up to 8 components, lengths and gaps from e^-9 to e^2: smallest (|P|/2-K)/Xi = {best[0]:.4f} (claim >= .059); Step 1: min slack {w1:.2e} |P|; Step 2: min slack {w2:.2e} |P|; Lemma 15: min of (Xi - gamma(log(1/eta)-1))/gamma = {wl:.3f}')
    P = best[1]; q = best[0]
    for it in range(3000):
        R = [(g*float(np.exp(rng.normal(0, .3))), l*float(np.exp(rng.normal(0, .3)))) for g, l in P]
        if rng.random() < .1 and len(R) < 9: i = rng.integers(len(R)+1); R.insert(i, (float(np.exp(rng.uniform(-9, 0))), float(np.exp(rng.uniform(-9, 0)))))
        t = quot(R)[0]
        if t < q: q, P = t, R
    print(f'after a local search (3000 steps): {q:.4f} with {len(P)} components:', [(float(f'{g:.2g}'), float(f'{l:.2g}')) for g, l in P])
