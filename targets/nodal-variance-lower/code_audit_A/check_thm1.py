# Curated by Paata Ivanisvili
# Hostile audit A, target nodal-variance-lower: Monte Carlo tests of Theorem 1.
# Part A (n=2): H_2 = traceless symmetric 3x3 matrices M, u(x)=x^T M x, |u|^2=(2/3) tr M^2 (checked below).  Invariant functionals are
#   functions of |tau|, tau = sqrt6 tr M^3/(tr M^2)^{3/2}.  For several F and w we compare Var F with D_F(w)^2/I(w),
#   I(w)=int_{SO(3)} (cosh<w,gw>-1-<w,gw>^2/2)dg, and we test the identity D_F(w)=Cov(F,Z), Z=int exp(<f,gw>-|w|^2/2)dg.
# Part B: the same for F=N, the number of nodal components, n=3..10 (grid count, saddle rule), zonal w=Z_s.
import numpy as np, sys, os, ctypes, tempfile, subprocess
from scipy.special import lpmv, gammaln
from math import pi, sqrt
rng = np.random.default_rng(5)

def rot(k):
    q = rng.normal(size=(k, 4)); q /= np.linalg.norm(q, axis=1)[:, None]; a, b, c, d = q.T
    return np.array([[1-2*(c*c+d*d), 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), 1-2*(b*b+d*d), 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), 1-2*(b*b+c*c)]]).transpose(2, 0, 1)

# orthonormal basis of (traceless symmetric matrices, (2/3) tr AB)
B = []
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    m = np.zeros((3, 3)); m[i, j] = m[j, i] = 1; B.append(m)
B.append(np.diag([1., -1, 0])); B.append(np.diag([1., 1, -2]))
B = np.array([m/sqrt(2/3*np.trace(m@m)) for m in B])
x = rng.normal(size=(400000, 3)); x /= np.linalg.norm(x, axis=1)[:, None]
u = np.einsum('ki,bij,kj->kb', x, B, x); G = 5*(u.T@u)/len(x)       # <u,v>=(2n+1) * mean over the sphere
print('Part A.  Gram matrix of the basis in <.,.> (Monte Carlo), max deviation from I: %.3f' % np.abs(G-np.eye(5)).max())

def tau(M):
    t2 = np.einsum('kij,kji->k', M, M); t3 = np.einsum('kij,kjl,kli->k', M, M, M)
    return np.sqrt(6)*t3/t2**1.5
K = 1500000
xi = rng.normal(size=(K, 5)); M0 = np.einsum('kb,bij->kij', xi, B); t0 = tau(M0)
Fs = {'tau^2': lambda t: t*t, '|tau|<1/2': lambda t: (np.abs(t) < .5).astype(float), 'cos(4 pi tau^2)': lambda t: np.cos(4*pi*t*t)}
R = rot(400000)
for name, shape in (('zonal', np.diag([-1., -1, 2])), ('diag(1,-1,0)', np.diag([1., -1, 0])), ('diag(3,-1,-2)', np.diag([3., -1, -2]))):
    e = shape/sqrt(2/3*np.trace(shape@shape))
    c = 2/3*np.einsum('ij,kjl,lm,kim->k', e, R, e, R)               # <e,ge>=(2/3) tr(e g e g^T)
    for s in (1., 2., 3.):
        W = s*e; ip = s*s*c; I = (np.cosh(ip)-1-ip**2/2); Iw, dI = I.mean(), I.std()/sqrt(len(I))
        t1 = tau(M0+W)
        out = []
        for fn, F in Fs.items():
            a, b = F(t1), F(t0); D = (a-b).mean(); dD = (a-b).std()/sqrt(K); V = b.var()
            out.append('%s: Var %.4f, D %.4f(%.4f), D^2/I %.2e' % (fn, V, D, dD, D*D/Iw)); assert V > D*D/Iw*(1-4*dD/abs(D)-4*dI/Iw)
        print('  w %-14s s=%.0f I=%.3e | ' % (name, s, Iw)+' ; '.join(out))
# the identity D_F(w)=Cov(F,Z) and the best F for a given w: F*=E[Z|shape] (then the bound with Z' replaced by F* is an equality)
k1 = 20000; g = rot(3000); e = np.diag([3., -1, -2]); e = e/sqrt(2/3*np.trace(e@e)); s = 1.5
gw = np.einsum('kij,jl,kml->kim', g, s*e, g).reshape(3000, 9)
Z = np.exp(2/3*M0[:k1].reshape(k1, 9)@gw.T-s*s/2).mean(1)
F = t0[:k1]**2; D1 = np.cov(F, Z)[0, 1]; D2 = (tau(M0+s*e)**2-t0**2).mean()
print('  identity: Cov(F,Z)=%.4f, E F(f+w)-E F(f)=%.4f ; E Z=%.4f (1), corr(Z,|u|^2)=%.3f (order-2 chaos of Z is not 0)' % (D1, D2, Z.mean(), np.corrcoef(Z, (xi[:k1]**2).sum(1))[0, 1]))

SRC = r'''
#include <stdlib.h>
static int f(int*p,int i){while(p[i]!=i){p[i]=p[p[i]];i=p[i];}return i;}
static void un(int*p,int a,int b){a=f(p,a);b=f(p,b);if(a<b)p[b]=a;else p[a]=b;}
/* rows 0..nt-1 (rows 0 and nt-1 are the poles, constant), np columns periodic; returns the number of sign domains */
int domains(const double*v,int nt,int np,int*p){int i,j;for(i=0;i<nt*np;i++)p[i]=i;
 for(i=0;i<nt;i++)for(j=0;j<np;j++){int a=i*np+j,b=i*np+(j+1)%np;if((v[a]>0)==(v[b]>0))un(p,a,b);
  if(i+1<nt){int c=a+np,d=b+np;if((v[a]>0)==(v[c]>0))un(p,a,c);
   if((v[a]>0)==(v[d]>0)&&(v[b]>0)==(v[c]>0)&&(v[a]>0)!=(v[b]>0)){double q=v[a]*v[d]-v[b]*v[c];
     /* bilinear saddle value (v_a v_d - v_b v_c)/(v_a+v_d-v_b-v_c) */
     double den=v[a]+v[d]-v[b]-v[c];int pos=(q/den)>0;if((v[a]>0)==pos)un(p,a,d);else un(p,b,c);}}}
 int n=0;for(i=0;i<nt*np;i++)if(p[i]==i)n++;return n;}
'''
d = tempfile.mkdtemp(); open(d+'/c.c', 'w').write(SRC); subprocess.check_call(['gcc', '-O2', '-shared', '-fPIC', '-o', d+'/c.so', d+'/c.c'])
lib = ctypes.CDLL(d+'/c.so'); lib.domains.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_void_p]

def theta(n, s):                                                    # the denominator for w=Z_s
    x, w = np.polynomial.legendre.leggauss(8*n+200); P = np.polynomial.legendre.legval(x, [0]*n+[1]); y = s*s*P
    return .5*(w*np.where(np.abs(y) < .05, y**4/24+y**6/720, np.cosh(y)-1-y*y/2)).sum()

def partB(n, S, K, ppw=24):
    nt = ppw*n//2+1; nf = ppw*n; th = np.linspace(0, pi, nt)
    C = np.array([lpmv(m, n, np.cos(th))*np.exp(.5*(gammaln(n-m+1)-gammaln(n+m+1)))*(1 if m == 0 else sqrt(2)) for m in range(n+1)]).T
    p = np.empty(nt*nf, np.int32); res = np.zeros((K, 1+len(S)), int)
    for k in range(K):
        a = rng.normal(size=n+1); b = rng.normal(size=n+1)
        for q, s in enumerate((0,)+tuple(S)):
            c = (a-1j*b)/2; c[0] = a[0]+s
            X = np.zeros((nt, nf//2+1), complex); X[:, :n+1] = C*c
            v = np.ascontiguousarray(np.fft.irfft(X, nf, axis=1)*nf)
            res[k, q] = lib.domains(v.ctypes.data, nt, nf, p.ctypes.data)-1
    return res
print('Part B.  F=N: n, K, E N, Var N ; for each s: D_n(s) (standard error), Theta_n(s), D^2/Theta')
for n, K, S in ((3, 6000, (1, 2, 3)), (4, 6000, (1, 2, 3)), (5, 6000, (1, 2, 3)), (6, 6000, (1, 2, 3)), (8, 6000, (1.5, 2, 3)), (10, 6000, (1.5, 2, 3))):
    r = partB(n, S, K); N0 = r[:, 0]; V = N0.var()
    assert r.max() <= n*n
    o = []
    for q, s in enumerate(S):
        dd = r[:, q+1]-N0; D = dd.mean(); se = dd.std()/sqrt(K); T = theta(n, s)
        o.append('s=%.1f D=%.3f(%.3f) Theta=%.2e D^2/Theta=%.3f' % (s, D, se, T, D*D/T)); assert max(abs(D)-3*se, 0)**2/T <= V*1.1
    print('  n=%d K=%d EN=%.3f VarN=%.3f max N=%d<=n^2 | ' % (n, K, N0.mean(), V, r.max())+' ; '.join(o)); sys.stdout.flush()
