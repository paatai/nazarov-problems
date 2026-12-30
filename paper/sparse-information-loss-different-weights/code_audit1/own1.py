# Curated by Paata Ivanisvili
# own check, written from the text of Section 6.2 only: (C1), (C3), values of W, formulas (6.6), (6.7), (6.8)
import re, mpmath as mp, numpy as np
mp.mp.dps = 60
tex = open('/tmp/a28/main.tex').read()
tab = tex[tex.index('$n$ & $\\gamma_{n1}$'):tex.index('\\caption{The numbers')]
g = {}
for row in tab.split('\\\\')[1:]:
    c = [x.replace('$', '').replace('\\hline', '').strip() for x in row.split('&')]
    if len(c) == 10:
        g[int(c[0])] = [mp.mpf(x) for x in c[1:5]]; g[int(c[5])] = [mp.mpf(x) for x in c[6:]]
assert sorted(g) == list(range(1, 25))
lam = [mp.mpf(1)/4, 1, 3, 9]; kap = [1, 2, 5, 13, 37]
al = mp.mpf(7)/5; be = 2*mp.sqrt(2)-(1+mp.sqrt(2))*al
def G(a, b):
    d = b-a
    r = al/2*(1/mp.sqrt(a*a+d*d)+1/mp.sqrt(b*b+d*d))
    return r+be/(2*d)*(b/mp.sqrt(b*b+d*d)-a/mp.sqrt(a*a+d*d))
def Theta(y):
    P = (5*y*y-12*y+8)/4; s = mp.sqrt(P); S = mp.sqrt(3-2*y+2*s)
    return al*S/(2*s)+be*(2-3*y+2*s)/(4*s*S)
for t in (0.1, 0.7, 1.3, 2.0, 2.9):
    a, b = mp.cos(t), mp.sin(t); assert abs(G(a, b)-Theta(2*a*b)) < 1e-40
# symmetrized kernel = -(d_a+d_b)G
for a, b in ((0.3, 1.1), (-0.7, 0.2), (1.5, -0.4)):
    a, b = mp.mpf(a), mp.mpf(b); d = b-a
    k = lambda a, b: (al*a+be*(b-a))*(a*a+(b-a)**2)**mp.mpf(-1.5)
    lhs = (k(a, b)+k(b, a))/2; rhs = -mp.diff(lambda s: G(a+s, b+s), 0)
    assert abs(lhs-rhs) < 1e-20, (lhs, rhs)
print('(6.5)-(6.7) confirmed')
# b_n by the trapezoidal rule on |y| = 1.1 (another way than power series arithmetic)
NT = 200; M = 2048; r = mp.mpf('1.1'); mp.mp.dps = 80
pts = [r*mp.expjpi(mp.mpf(2)*k/M) for k in range(M)]
def cont_theta():
    out = []; P0 = lambda y: (5*y*y-12*y+8)/4
    s = None; S = None
    # continue the roots along the segment from 0 to r, then along the circle
    y = mp.mpf(0); s = mp.sqrt(2); S = 1+mp.sqrt(2)
    def step(y, s, S):
        q = mp.sqrt(P0(y)); q = q if abs(q-s) < abs(q+s) else -q
        Q = mp.sqrt(3-2*y+2*q); Q = Q if abs(Q-S) < abs(Q+S) else -Q
        return q, Q
    for j in range(1, 401): s, S = step(r*j/400, s, S)
    for y in pts:
        s, S = step(y, s, S); out.append(al*S/(2*s)+be*(2-3*y+2*s)/(4*s*S))
    return out
vals = cont_theta(); th = [mp.mpf(1)]
for n in range(1, NT+1): th.append(th[-1]*(2*n-1)/(2*n))
b = []
for n in range(NT+1):
    c = mp.fsum(vals[k]*mp.expjpi(-mp.mpf(2)*(k*n % M)/M) for k in range(M))/M/r**n
    b.append(c.real/th[n])
print('b_0..b_4:', [mp.nstr(x, 12) for x in b[:5]])
print('(C3): max n|b_{n-1}-b_n|(10/9)^n, 26..200:', mp.nstr(max(n*abs(b[n-1]-b[n])*(mp.mpf(10)/9)**n for n in range(26, NT+1)), 8))
c = lambda n, j: mp.mpf('0.9')**n*(g[n][j] if n <= 24 else (1 if j == 0 else 0)) if n >= 1 else mp.mpf(0)
# (C1): exact derivatives, grid with step 1/400 on [0,60], float arithmetic on scaled values
z = np.arange(0, 60.0001, 1/400.)
worst = []
for n in range(1, 40):
    ph1 = 0*z; ph2 = 0*z; dif = 0*z+float(b[n-1]-b[n]); der = 0*z
    for j in range(4):
        l = float(lam[j]); e = np.exp(-l*z); cn = float(c(n, j)); cp = float(c(n-1, j))
        ph1 += cn*l*e; ph2 -= cn*l*l*e; dif += (cp-cn)*(1-e)
    D = (4*z*ph2+(2-z)*ph1+n*dif)/0.9**n
    worst.append((float(D.min()), n, float(z[D.argmin()])))
print('(C1): smallest D_n/(9/10)^n on the grid, n = 1..39:', sorted(worst)[:4])
np.save('/tmp/a28/b.npy', np.array([float(x) for x in b])); np.save('/tmp/a28/c.npy', np.array([[float(c(n, j)) for j in range(4)] for n in range(NT+1)]))
