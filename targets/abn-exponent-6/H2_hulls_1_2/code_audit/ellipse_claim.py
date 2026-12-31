# Curated by Paata Ivanisvili
# HULLS_12_E.md, Section 7: "in the Bernstein ellipse with rho = 5 the integrand is at most 40 times (n <= 3; 1000 times for n = 4, 5) the bound A of the integrand with absolute values". Numerical test on random sets (panels as in levup6.h).
# What the error estimate needs: M/int_{-1}^{1}A <= 40 (1000), M = max on the ellipse.
import numpy as np, sys
rng = np.random.default_rng(11); GX, GW = np.polynomial.legendre.leggauss(10); TH = np.linspace(0, 2*np.pi, 241); EL = (5*np.exp(1j*TH)+np.exp(-1j*TH)/5)/2
def panels(L, dl, dr):
    def side(d):
        s = .7*np.sqrt(d/L) if d < 1e8 else 1.; z = np.pi/4; t = []
        while z > s: t.append(z); z *= .5
        return [0.]+(t+[z])[::-1]
    a = side(dl); b = side(dr); return np.array(a+[np.pi/2-x for x in b[::-1][1:]])
def geom(L, G, i, ph):      # x-a_j, x-b_j for complex ph, computed from the nearer end of block i
    n = len(L); xl = L[i]*np.sin(ph)**2; xr = L[i]*np.cos(ph)**2; R = 1.; d = [None]*n; d[i] = xl-.5*L[i]; e = 0.
    for j in range(i-1, -1, -1): e += G[j]; R = R*(xl+e)*(xl+e+L[j]); d[j] = xl+e+.5*L[j]; e += L[j]
    e = 0.
    for j in range(i+1, n): e += G[j-1]; R = R*(xr+e)*(xr+e+L[j]); d[j] = -(xr+e+.5*L[j]); e += L[j]
    return R, d
def prod(d, skip=-1):
    v = 1.
    for l in range(len(d)):
        if l != skip: v = v*d[l]
    return v
def test(L, G):
    n = len(L); A = np.zeros((n, n)); B = np.zeros(n); PP = []
    for i in range(n):
        p = panels(L[i], G[i-1] if i else 1e9, G[i] if i < n-1 else 1e9); PP.append(p)
        for a, b in zip(p[:-1], p[1:]):
            ph = (a+b)/2+(b-a)/2*GX; R, d = geom(L, G, i, ph); W = 2*GW*(b-a)/2/np.sqrt(R); B[i] -= (W*prod(d)).sum()
            for j in range(n): A[i, j] += (W*prod(d, j)).sum()
    s = abs(A).max(1); q = np.linalg.solve(A/s[:, None], B/s); worst = 0
    for i in range(n):
        for a, b in zip(PP[i][:-1], PP[i][1:]):
            ph = (a+b)/2+(b-a)/2*GX; R, d = geom(L, G, i, ph); Ab = (abs(prod(d))+sum(abs(q[j])*abs(prod(d, j)) for j in range(n)))/np.sqrt(R); I = (GW*Ab).sum()
            R, d = geom(L, G, i, (a+b)/2+(b-a)/2*EL); f = abs(prod(d)+sum(q[j]*prod(d, j) for j in range(n)))/np.sqrt(abs(R)); worst = max(worst, f.max()/I)
    return worst
for n in (2, 3, 4, 5):
    w = 0; arg = None
    for it in range(1500 if n < 5 else 600):
        L = np.exp(-11*rng.random(n)*rng.random(n)); G = np.exp(-1-(30 if rng.random() < .2 else 9)*rng.random(n-1))
        if it % 3 == 0: L = np.array({2: [1, .1], 3: [.12, .76, .12], 4: [.03, .8, .05, .12], 5: [.02, .7, .05, .1, .1]}[n])*np.exp(.7*rng.normal(size=n)); G = np.exp(rng.uniform(-9, -2, n-1))
        v = test(L, G)
        if v > w: w = v; arg = (L.round(6).tolist(), G.round(9).tolist())
    print(f'n = {n}: largest M/int A = {w:.1f} (needed: {40 if n <= 3 else 1000}) at {arg}', flush=True)
