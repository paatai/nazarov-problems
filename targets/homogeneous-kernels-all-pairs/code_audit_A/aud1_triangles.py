# Curated by Paata Ivanisvili
# Hostile audit A, own numerical tests (evidence only; no proof depends on them).
# (1) B^(3) in closed form and the vertex sum of A^(3-s) B^(3) for s > 3;  (2) Lemma 6.1 (i), (ii): size and sign of the error N;
# (3) the sign of p_sigma on collinear triangles;  (4) the comparison without the cut-off: where N is positive.
import random, math, numpy as np
from mpmath import mp, mpf, sqrt, cos, sin, acos, pi
mp.dps = 50; random.seed(56)

def tri(q, th):                       # x = 0, |y| = p = 1, |z| = q, angle th at x
    r = sqrt(1+q*q-2*q*cos(th)); return mpf(1), q, r
def B3(p, q, r):                      # closed form derived by hand from the definition of B^(sigma), sigma = 3
    P, Q, R = p*p, q*q, r*r
    return (2*R*(P*P+Q*Q)-(P+Q)*R*R-(P-Q)**2*(P+Q))/(P*P*Q*Q*R*R)
def Bdef(p, q, r, s=3):               # definition (I1)
    e = s+1; kk = lambda a, b, c: (a*a+b*b-c*c)/(2*a**e*b**e)       # K(v-.).K(v-.) with sides a, b at v and c opposite
    return p**-e*(r**(1-s)-q**(1-s))+q**-e*(r**(1-s)-p**(1-s))+(s-1)*(kk(p, r, q)+kk(q, r, p))
def cosv(a, b, c): return (a*a+b*b-c*c)/(2*a*b)

print('(1) largest relative errors over 300 random triangles, 50 digits')
w1 = w2 = mpf(0)
for _ in range(300):
    s = mpf(random.choice(['3.5', '5.25', '17.3', '64.5'])); q = mpf(random.uniform(.2, 5)); th = mpf(random.uniform(.05, 3.09))
    p, q, r = tri(q, th); A = p*q*sin(th); w1 = max(w1, abs(B3(p, q, r)/Bdef(p, q, r)-1))
    L = A**(3-s)*(B3(p, q, r)+B3(p, r, q)+B3(q, r, p)); terms = []
    for (a, b, c) in ((p, q, r), (p, r, q), (q, r, p)):
        cc = cosv(a, b, c); terms.append((a*b)**-s*4*cc*(1-cc*cc)**(-(s-3)/2))
    w2 = max(w2, abs(L-sum(terms))/max(abs(t) for t in terms))
print('    closed form of B^(3): ', mp.nstr(w1, 3), '   vertex sum of A^(3-s)B^(3): ', mp.nstr(w2, 3))

def chi(t):                           # smooth cut-off, 1 for t <= 0, 0 for t >= 1/2
    t = np.clip(2*np.asarray(t, float), 0, 1); f = lambda u: np.where(u > 0, np.exp(-1/np.maximum(u, 1e-12)), 0.)
    return f(1-t)/(f(1-t)+f(t))
def N_of(s, kap, q, th):              # Sum_v T_D = Sum T_G - Sum T_H, p = 1, normalized by (pq)^-s;  careful near pi
    a = (s-3)/2; r = np.sqrt((1-q)**2+4*q*np.sin(th/2)**2); sx = np.sin(th); sz = sx/r; sy = q*sx/r
    cx = np.cos(th); cy = (1+r*r-q*q)/(2*r); cz = (q*q+r*r-1)/(2*q*r); tot = 0.
    for (ll, c, si) in ((q, cx, sx), (r, cy, sy), (q*r, cz, sz)):
        omc = si*si/(1+np.abs(c))     # 1-|c| without cancellation
        tot = tot+ll**(-s)*4*c*si**(-2*a)*(1-chi((kap-omc)/kap))
    return tot*q**s, r

print('(2) Lemma 6.1: p = 1 shortest side.  E1 = sup N (pq)^s (q/p) (sin th)^(2a);  E2 = sup N (pq)^s kappa^a for q <= M;')
print('    range of sin(th)/sqrt(kappa) where N > 0 for q <= M')
for s in (3.5, 5.5, 9.5, 17.3):
    a = (s-3)/2
    for M in (5, 20):
        for kap in (1e-2, 1e-3, 1e-4, 1e-5):
            u = np.concatenate([np.geomspace(1e-7, 1.5, 1500)]); th = np.concatenate([u, np.pi-u])
            q = np.concatenate([np.linspace(1, M, 500), np.geomspace(M, 2e4, 300)])
            T, Qm = np.meshgrid(th, q); v, r = N_of(s, kap, Qm, T); ok = r >= 1; v = np.where(ok, np.maximum(v, 0), 0); sn = np.sin(T)
            E1 = np.max(v*Qm*sn**(2*a)); near = Qm <= M; E2 = np.max(np.where(near, v, 0))*kap**a
            pos = near & (v > 1e-9*np.max(v)); lo = np.min(sn[pos])/math.sqrt(kap) if pos.any() else float('nan'); hi = np.max(sn[pos])/math.sqrt(kap) if pos.any() else float('nan')
            print(f'    s={s:5} M={M:3} kappa={kap:.0e}:  E1={E1:9.3g}  E2={E2:9.3g}  N>0 only for {lo:.2f} < sin/sqrt(kappa) < {hi:.2f}', flush=True)

print('(3) p_sigma*(pq)^sigma on collinear triangles, p = 1, sigma = 3: max over q in [2,1e4] (y between x and z), and over q in [1,1e4] (x between)')
q = np.geomspace(2, 1e4, 4000); f1 = 1-(q/(q-1))**3+(q-1)**-3.; q2 = np.geomspace(1, 1e4, 4000); f2 = -1+(q2/(q2+1))**3+(q2+1)**-3.
print('    ', f1.max(), f2.max(), '  (q times the values at q = 1e4:', f1[-1]*1e4, f2[-1]*1e4, ')')
