"""Curated by Paata Ivanisvili
Illustration (not used in the proofs) for constructor_A2.md, Section 2 and Theorem 6.
1. Solves the obstacle problem on R numerically: V >= 0, |D|V >= pi*mu - a, complementarity (FISTA, FFT on a long period).
2. Prints |R\\E| and the bound pi*N/a; for one multiple point also the exact set (-n/a, n/a).
3. Cuts the frequency set where E has measure > 1/a in the gap, and computes the best constants in Theorem 6(b)
   for J = I_1 = [-3/4, 7/4] and J = I (eps = 1/4, a = 1/8) with high precision arithmetic.
"""
import numpy as np, mpmath as mp, sys, time

def obstacle(xi, a, L, n, it=6000):
    h = L/n; x = (np.arange(n) - n//2)*h
    mu = np.zeros(n)
    for s in xi:
        t = (s - x[0])/h; i = int(np.floor(t)); f = t - i
        mu[i] += (1-f)/h; mu[i+1] += f/h
    k = np.abs(2*np.pi*np.fft.fftfreq(n, h)); k0 = k.copy(); k0[0] = 0
    D = lambda v: np.real(np.fft.ifft(k0*np.fft.fft(v)))
    b = np.pi*mu - a
    st = 1/k.max(); V = np.zeros(n); Y = V.copy(); th = 1.0
    for j in range(it):
        W = np.maximum(Y - st*(D(Y) - b), 0)
        if np.dot(Y - W, W - V) > 0: th = 1.0
        t2 = (1 + np.sqrt(1 + 4*th*th))/2; Y = W + (th-1)/t2*(W - V); V = W; th = t2
    return x, h, V

def groups(xi, x, h, V, a, tol):
    xi = np.sort(np.array(xi, float)); E = V <= tol; cum = np.concatenate([[0], np.cumsum(E)*h])
    g = [[xi[0]]]
    for s, t in zip(xi[:-1], xi[1:]):
        m = np.interp(t, x, cum[1:]) - np.interp(s, x, cum[1:])
        if m > 1/a: g.append([t])
        else: g[-1].append(t)
    return g

def gram(fr, l, r):
    N = len(fr); G = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            d = mp.mpf(fr[i]) - mp.mpf(fr[j])
            G[i, j] = mp.mpf(r - l) if d == 0 else (mp.expj(d*r) - mp.expj(d*l))/(1j*d)
    return G

def maxgen(A, B):
    """largest eigenvalue of the pencil (A, B), B positive definite"""
    Lc = mp.cholesky(B); Li = Lc**-1
    M = Li*A*Li.H; M = (M + M.H)/2
    return max(mp.re(e) for e in mp.eighe(M, eigvals_only=True))

def constants(g):
    fr = [s for q in g for s in q]; lab = [i for i, q in enumerate(g) for _ in q]; N = len(fr)
    def block(G):
        H = G.copy()
        for i in range(N):
            for j in range(N):
                if lab[i] != lab[j]: H[i, j] = mp.mpf(0)
        return H
    G3 = gram(fr, -1, 2); G1 = gram(fr, mp.mpf(-3)/4, mp.mpf(7)/4); GI = gram(fr, 0, 1)
    return maxgen(block(G1), G3), maxgen(GI, block(G1))

if __name__ == '__main__':
    mp.mp.dps = 60; a = 1/8; rng = np.random.default_rng(1)
    x, h, V = obstacle([0.0]*12, a, 4096.0, 2**14)
    print("one point, multiplicity 12, a=1/8: |R\\E| = %.1f, exact 2n/a = %.1f, bound pi n/a = %.1f" % ((V > 1e-3).sum()*h, 2*12/a, np.pi*12/a))
    tests = {}
    tests['two clusters 8+8, spacing .3, distance 90'] = list(0.3*np.arange(8)) + list(90 + 0.3*np.arange(8))
    tests['two clusters 8+8, spacing .3, distance 200'] = list(0.3*np.arange(8)) + list(200 + 0.3*np.arange(8))
    tests['two clusters 8+8, spacing .3, distance 400'] = list(0.3*np.arange(8)) + list(400 + 0.3*np.arange(8))
    tests['26 random points in [0,2600]'] = list(np.sort(rng.uniform(0, 2600, 26)))
    q = []; c = 0
    for m in (6, 1, 4, 1, 1, 7, 2, 1, 3): q += list(c + 0.3*np.arange(m)); c += rng.uniform(20, 60)*(m + 2)
    tests['clusters of sizes 6,1,4,1,1,7,2,1,3 with random gaps'] = q
    s = [0.0]; 
    for i in range(1, 5): s += list(60.0*2**i + 0.3*np.arange(2**(i-1)))
    tests['0 and clusters 2^(i-1) at 60*2^i, i=1..4'] = s
    for name, xi in tests.items():
        t0 = time.time(); x, h, V = obstacle(xi, a, 16384.0, 2**15); g = groups(xi, x, h, V, a, 1e-3)
        A, B = constants(g)
        print("%s: N=%d, |R\\E|=%.0f <= %.0f; groups %s, sum diam=%.0f; constants %.3f and %.3f (%.0fs)" % (
            name, len(xi), (V > 1e-3).sum()*h, np.pi*len(xi)/a, [len(q) for q in g], sum(q[-1]-q[0] for q in g), A, B, time.time()-t0), flush=True)
