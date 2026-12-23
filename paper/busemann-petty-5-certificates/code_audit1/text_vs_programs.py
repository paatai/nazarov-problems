# Curated by Paata Ivanisvili
# Paper audit 1: (1) the functions Phi_0, Phi_1, Phi_2 and the two functions of (P) as PRINTED in Section 4.1, evaluated by own code from the certificate files, against the functions inside
# verify.cpp (compiled with another main) and inside second_verify.py, at random points; (2) M_l as printed in (3.6), by a direct test of Lemma 3.5 with zonal functions;
# (3) the two new certificates for n = 6: floating point search for Psi >= 0 from the printed formulas.   Usage: python3 text_vs_programs.py DIRECTORY_WITH_THE_CODE
import sys, os, subprocess, math, numpy as np
from scipy.special import roots_gegenbauer, eval_gegenbauer
D = sys.argv[1]; sys.path.insert(0, D); rng = np.random.default_rng(7)
def certs(fn):
    t = [w for l in open(fn) if not l.startswith('#') for w in l.split()]; p = 0; out = []
    def f(m):
        nonlocal p
        v = [float(x) for x in t[p:p+m]]; p += m; return v
    while p < len(t):
        p0 = p; n, k, e, I, J, M = map(int, f(6)); c = dict(n=n, near=e); c['c1'], c['c2'], c['r'], c['R'] = f(4); c['a'] = [int(x) for x in f(4)]; c['T0'] = np.array(f(16)).reshape(4, 4); c['T1'] = np.array(f(16)).reshape(4, 4); c['s'] = np.array(f(4)); c['t'] = np.array(f(4))
        c['eta'], c['Z'], *c['mu'] = f(6); c['om'] = [f(3) for _ in range(I)]; c['h'] = [f(2) for _ in range(J)]; c['F'] = [f(3) for _ in range(M)]; c['text'] = ' '.join(t[p0:p]) + '\n'; out.append(c)
    return out
def phi(C, rho, D_, c):                                     # Section 4.1, as printed
    n = C['n']; h = rho/(1 - D_); b = c/h; a = np.array(C['a'], float); g = rho**a - 1; dg = a*rho**a; m1 = C['mu'][0] + C['mu'][2]*(c - 1); m2 = C['mu'][1] + C['mu'][3]*(c - 1)
    P0 = g@C['T0']@g + 2*(b - 1)*(C['s']@g) + C['eta']*(b - 1)**2 + sum(w*(g[0] - al*g[1] + be)**2 for al, be, w in C['om']) - m1*g[0] - m2*(b - 1) + (n - 1)*sum(ga*max(t - rho, 0)/rho for t, ga in C['h']) + (n - 1)*sum(z*rho**(d - 1)*D_**m for d, m, z in C['F'])
    P1 = dg@C['T1']@dg - sum(ga for t, ga in C['h'] if t > rho) + sum(z*rho**(d - 1)*(d*D_**m - m*D_**(m - 1)*(1 - D_)) for d, m, z in C['F']); P2 = -2*b*(C['t']@dg) + sum(z*m*rho**(d - 1)*D_**(m - 1)*(1 - D_) for d, m, z in C['F'])
    return P0, P1, P2, b, h
def two(C, rho, D_, c, th, t2): P0, P1, P2, b, h = phi(C, rho, D_, c); B = C['R']**2/h**2 - 1; A = rho**2/C['r']**2 - 1; u = P0 - th*D_ + t2*B; return u, u + A*(P1 + (P2 + th)**2/(4*(C['Z']*b*b + t2)))
src = open(D + '/verify.cpp').read(); i = src.index('int main('); test = src[:i] + '''int main(){ while(readCert()){ int m; if(scanf("%d",&m)!=1) return 1; for(int i=0;i<m;i++){ double x,d,c,th,t2; if(scanf("%lf %lf %lf %lf %lf",&x,&d,&c,&th,&t2)!=5) return 1; int seg=0; while(seg<C.nt&&C.t[seg]<=x) seg++; double V1,V2,P0,Ky,Ks,b,A2; parts(x,d,c,seg,P0,Ky,Ks,b,A2);
 fesetround(FE_UPWARD); I v1,v2; V12(I(x),I(d),I(c),seg,th,t2,v1,v2); fesetround(FE_TONEAREST); printf("%.17g %.17g %.17g %.17g %.17g\\n",P0,Ky,Ks,0.5*(v2.lo()+v2.hi()),0.5*(v1.lo()+v1.hi())); } } }
'''
test = test.replace('template<class T> T ipow', 'static inline double inv(double a){return 1/a;}\ntemplate<class T> T ipow').replace('I G(0.0); for(int j=seg;j<C.nt;j++){ F=F+T(C.ka[j])*(T(C.t[j])-x); G=G+I(C.ka[j]); }', 'T G(0.0); for(int j=seg;j<C.nt;j++){ F=F+T(C.ka[j])*(T(C.t[j])-x); G=G+T(C.ka[j]); }').replace('Ky=Ky-T(G)', 'Ky=Ky-G')
open('/tmp/pa5/t.cpp', 'w').write(test); subprocess.run(['g++', '-O1', '-frounding-math', '-ffp-contract=off', '-o', '/tmp/pa5/t', '/tmp/pa5/t.cpp'], check=True)
import second_verify as sv
worst = worst2 = 0; cnt = 0
for n in range(5, 13):
    fn = '%s/certs_n%d.txt' % (D, n); C = certs(fn); raw = sv.read3(fn); blocks = []; cur = []; ids = sorted(set(rng.choice(len(C), 12, replace=False)) | {0, 1}); inp = ''; pts = {}
    for j, c in enumerate(C):
        if j in ids:
            P = []
            for _ in range(20): rho = rng.uniform(c['r'], c['R']); H = c['r']**2/rho + math.sqrt((1 - c['r']**2/rho**2)*(c['R']**2 - c['r']**2)); P.append((rho, rng.uniform(0, max(1 - rho/H, 0)), rng.uniform(c['c1'], c['c2']), rng.uniform(0, 3), rng.choice([0., rng.uniform(0, 2)])))
            pts[j] = P; inp += c['text'] + '%d\n' % len(P) + ''.join('%r %r %r %r %r\n' % tuple(map(float, p)) for p in P)
    out = iter(subprocess.run(['/tmp/pa5/t'], input=inp, capture_output=True, text=True, check=True).stdout.split('\n'))
    for j in ids:
        c = C[j]; S = {}
        for p in pts[j]:
            v = [float(x) for x in next(out).split()]; P0, P1, P2, b, h = phi(c, *p[:3]); V2, V1 = two(c, *p); sc = abs(np.array([P0, P1, P2, V2, V1])) + 1e-6; worst = max(worst, (abs(np.array(v) - [P0, P1, P2, V2, V1])/sc).max()); cnt += 1
            rho, D_, cc, th, t2 = p; seg = sum(1 for t, ga in c['h'] if t <= rho); vt, ze = th/(2*b), t2/(c['Z']*b*b)           # theta = 2 b vt, theta' = Z b^2 ze
            if seg not in S: S[seg] = sv.table(raw[j], seg)[0]
            T = S[seg]; q = [0., 0.]
            for (i1, j1, pw, ty), f in T.items(): q[ty > 1] += D_**i1*cc**j1*vt**pw*[1, ze, 1, 1/(1 + ze)][ty]*sum(int(x.p)/int(x.q)*rho**e for e, x in f.items())
            worst2 = max(worst2, abs(q[0] - V2)/(abs(V2) + 1e-6), abs(q[0] + q[1]/cc**2 - V1)/(abs(V1) + 1e-6))
print('(1) %d points, 8 dimensions: largest relative difference of printed formulas and verify.cpp %.1e, second_verify.py %.1e' % (cnt, worst, worst2))
# (2) Lemma 3.5 for zonal rho, b := R(rho^(n-1)), h := c/b (no convexity is needed for the identity)
w3 = 0
for n in (3, 4, 5, 6, 9, 12):
    al = (n - 2)/2; x, w = roots_gegenbauer(260, al); w = w/w.sum(); K = 60; P = {l: eval_gegenbauer(l, al, x)/eval_gegenbauer(l, al, 1.) for l in range(0, K + 1, 2)}; dP = {l: 2*al*eval_gegenbauer(l - 1, al + 1, x)/eval_gegenbauer(l, al, 1.) if l else 0*x for l in P}
    nu = {0: 1.}
    for l in range(2, K + 1, 2): nu[l] = -nu[l - 2]*(l - 1)/(n + l - 3)
    lr = .12*P[2] - .08*P[4] + .05*P[6]; dl = .12*dP[2] - .08*dP[4] + .05*dP[6]; rho = np.exp(lr); q = np.sum(w*rho**(n - 1))**(1/(n - 1)); rho = rho/q; a = np.array([n - 1, n + 2, -3, 12.]); g = rho[None]**a[:, None] - 1; dg = a[:, None]*rho[None]**a[:, None]
    co = lambda f, l: np.sum(w*f*P[l])/math.sqrt(np.sum(w*P[l]**2)); b = sum(nu[l]*co(rho**(n - 1), l)*P[l]/math.sqrt(np.sum(w*P[l]**2)) for l in P); db = sum(nu[l]*co(rho**(n - 1), l)*dP[l]/math.sqrt(np.sum(w*P[l]**2)) for l in P); o = 1 - x*x; y = o*dl**2; dpsi = -db/b; s = o*dl*dpsi; zz = o*dpsi**2
    T0, T1 = (lambda A: A + A.T)(rng.normal(size=(4, 4))), (lambda A: A + A.T)(rng.normal(size=(4, 4))); si, ta = rng.normal(size=4), rng.normal(size=4); eta, Z = rng.normal(), 1.3; e = np.array([1, 0, 0, 0.])
    left = np.sum(w*(np.einsum('ik,ij,jk->k', g, T0, g) + y*np.einsum('ik,ij,jk->k', dg, T1, dg) + 2*(b - 1)*(si@g) - 2*b*s*(ta@dg) + eta*(b - 1)**2 - Z*b*b*zz)); right = 0
    for l in P:
        la = l*(l + n - 2); M = T0 + la*T1 + nu[l]*(np.outer(e, si) + np.outer(si, e)) + la*nu[l]*(np.outer(e, ta) + np.outer(ta, e)) + (eta*nu[l]**2 - Z*la*nu[l]**2)*np.outer(e, e); G = np.array([co(g[i], l) for i in range(4)]); right += G@M@G
    w3 = max(w3, abs(left - right)/abs(left))
print('(2) Lemma 3.5 for zonal functions, n = 3, 4, 5, 6, 9, 12: largest relative difference of the two sides %.1e' % w3)
# (3) the two new certificates (n = 6, near the ball)
for j, fac in ((0, 1.), (1, 1.), (0, 1.1)):
    c = certs(D + '/certs_n6.txt')[j]; c['T0'] = fac*c['T0']; assert c['near'] == 1; mx = -9e9; N = 0; r, R = c['r'], c['R']; ev = min(np.linalg.eigvalsh((lambda v, la: c['T0'] + la*c['T1'] + v*(np.outer(e, c['s']) + np.outer(c['s'], e)) + la*v*(np.outer(e, c['t']) + np.outer(c['t'], e)) + (c['eta'] - c['Z']*la)*v*v*np.outer(e, e))((-1)**(l//2)*3/((l + 1)*(l + 3)), l*(l + 4)))[0] for l in range(4, 3000, 2))
    for _ in range(300000):
        sc = 10**rng.uniform(-4, 0); rho = min(max(1 + sc*rng.normal()*.2, r), R); H = r*r/rho + math.sqrt(max(1 - r*r/rho**2, 0)*(R*R - r*r)); D_ = rng.uniform(0, 1)**3*max(1 - rho/H, 0)*min(1, 3*sc); cc = 1 + (c['c2'] - 1)*rng.uniform(0, 1)*min(1, 2*sc); P0, P1, P2, b, h = phi(c, rho, D_, cc); A = rho**2/r**2 - 1; B = max(R*R/h**2 - 1, 0)
        best = -9e9
        for y in (0, A, A*rng.uniform(), A*rng.uniform()**4, D_*D_/B if B > 0 else A, A*D_):
            if y > A or (y > 0 and D_*D_ > y*B) or (y == 0 and D_ > 0): continue
            zs = [B, D_*D_/y if y > 0 else 0]; k = c['Z']*b*b
            if P2 > 0 and y > 0: zs.append(min(B, max(zs[1], (P2/(2*k))**2*y)))
            for z in zs: S_ = math.sqrt(y*z) if P2 > 0 else D_; best = max(best, P0 + P1*y + P2*S_ - k*z)
        q = (rho - 1)**2 + (cc - 1)**2 + D_
        if q > 1e-12 and best > -9e8: mx = max(mx, best/q); N += 1
    print('(3) n = 6, certificate %d%s: smallest eigenvalue of M_l, 4 <= l < 3000: %.2e; largest value of Psi/((rho-1)^2+(c-1)^2+D) at %d points: %.2e (must be < 0)' % (j, '' if fac == 1 else ' with 1.1 T^0 instead of T^0 (accepted by both programs, see negative_controls.py)', ev, N, mx))
