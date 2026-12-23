# Curated by Paata Ivanisvili
"""constructor_A4.md, 5.3 (earlier experiment): stacks of parallel planes. Unknown: a positive semidefinite kernel q(t1,t2) on R
(heights over the centre) with q(t,t)=A(|t|)B(|t|), q(-t1,-t2)=q(t1,t2) and
q(t1,t2)+q(-t1,t2-t1)+q(-t2,t1-t2)=S(t1,t2), where A, B are the normal fields of a plane for K_s and K_W.
Unknowns are the values with the centre at an end point (gaps u_i,u_j) and in the middle; the symmetrization is exact
on the gap grid, positivity is tested on a finer grid (interpolation in log-distance). q(0,t)=0 is imposed only through
q(t,t)->0 for t->0. Output: the largest lambda with (q(ti,tj)/sqrt(q(ti,ti)q(tj,tj)))-lambda*I >= 0.
Usage: python3 stacks_sdp.py s k1 k2 T0 T1 h m   (exponent runs from k1 to k2; heights e^-T0..e^T1; step h; test grid h/m)"""
import sys, time, warnings
import numpy as np, cvxpy as cp, scipy.sparse as sp
from scipy.integrate import cumulative_trapezoid
np.seterr(all='ignore'); warnings.filterwarnings('ignore')
class W1:
    """W'(r)=r^{-s-k(r)} built from log-derivative kappa(tau); W, V, calW on a fine log grid"""
    def __init__(self, s, kfun, tmin=-30., tmax=30., n=60001):
        self.s = s; tau = np.linspace(tmin, tmax, n); self.tau = tau
        k = kfun(tau); r = np.exp(tau)
        lwp = -s*tau - np.concatenate([[0], cumulative_trapezoid(k, tau)]); i0 = np.argmin(abs(tau)); lwp -= lwp[i0]
        self.lwp = lwp; wp = np.exp(lwp); g = wp*r
        self.W = -np.concatenate([np.cumsum(((g[1:]+g[:-1])/2*(tau[1]-tau[0]))[::-1])[::-1], [0]])
        self.W += -wp[-1]*r[-1]/(s+k[-1]-1)
        V = 0.5*((1+s)*self.W + g); self.V = V
        self.calW = 2*np.pi*np.concatenate([[0], cumulative_trapezoid(V*r*r, tau)])
        self.calW += 2*np.pi*V[0]*r[0]**2/(3-s-k[0])
        self.k0, self.k1 = k[0], k[-1]
    def lookup(self, arr, t):
        t = np.abs(np.asarray(t, float)); lt = np.log(np.maximum(t, np.exp(self.tau[0]))); return np.interp(lt, self.tau, arr)
    def A(self, t): s = self.s; t = np.asarray(t, float); return 2*np.pi/(s-1)*np.sign(t)*np.abs(t)**(2-s)
    def B(self, t): t = np.asarray(t, float); return -2*np.pi*t*self.lookup(self.W, t)
    def G(self, t): return 2*np.pi/(self.s-1)*np.abs(t)**(1-self.s)
    def cW(self, t): return self.lookup(self.calW, t)
    def S(self, a, b):
        A, B = self.A, self.B
        return 0.5*(A(a)*B(b)+A(b)*B(a)+A(a)*B(a-b)+A(a-b)*B(a)+A(b)*B(b-a)+A(b-a)*B(b))
    def qcan(self, a, b):
        q = 0.5*(self.A(a)*self.B(a-b)+self.A(b)*self.B(b-a))
        return q+0.5*(self.G(a)*(self.cW(a-b)-self.cW(b))+self.G(b)*(self.cW(b-a)-self.cW(a)))
def lag(lx, lu, h):
    n = len(lu); k = int(np.floor((lx-lu[0])/h)); k = min(max(k-1, 0), n-4); xs = lu[k:k+4]
    return [(k+l, np.prod([(lx-xs[m])/(xs[l]-xs[m]) for m in range(4) if m != l])) for l in range(4)]
def build(s, kfun, lu, pts):
    """unknowns: xe[i,j]=q(u_i,u_i+u_j)/sqrt(D D) (end centre, first gap u_i, second gap u_j); xm[i,j]=q(u_i,-u_j)/sqrt(D D) sym
       pts: positive points (log positions) where positivity is tested"""
    w = W1(s, kfun); u = np.exp(lu); N = len(u); h = lu[1]-lu[0]; D = lambda t: w.A(np.abs(t))*w.B(np.abs(t))
    ii, jj = np.triu_indices(N); ne = len(ii)
    S = w.S(u[ii], -u[jj]); dm = np.sqrt(D(u[ii])*D(u[jj])); de1 = np.sqrt(D(u[ii])*D(u[ii]+u[jj])); de2 = np.sqrt(D(u[jj])*D(u[ii]+u[jj]))
    sc = np.maximum(np.maximum(dm, de1), np.maximum(de2, np.abs(S)))
    # eq: xm*dm + xe[i,j]*de1 + xe[j,i]*de2 = S
    E = dict(ii=ii, jj=jj, cm=dm/sc, c1=de1/sc, c2=de2/sc, rhs=S/sc)
    # PSD points: list of log positions lp (sorted), need same(lp_a,lp_b) from xe, opp from xm (interpolated in both)
    P = len(pts); t = np.exp(pts); same = []; opp = []
    for a in range(P):
        for b in range(a, P):
            la, lb = pts[a], pts[b]
            if b > a:
                gap = np.log(t[b]-t[a]); wi = lag(la, lu, h); wj = lag(gap, lu, h)
                same.append((a, b, [(i, j, c1*c2) for i, c1 in wi for j, c2 in wj]))
            wi = lag(la, lu, h); wj = lag(lb, lu, h); opp.append((a, b, [(i, j, c1*c2) for i, c1 in wi for j, c2 in wj]))
    return w, u, E, same, opp
def run(s, kfun, T0, T1, h, extra=None, solver='CLARABEL', verbose=False):
    lu = np.arange(-T0, T1+h/2, h); N = len(lu); pts = lu[1:-1] if extra is None else extra(lu)
    w, u, E, same, opp = build(s, kfun, lu, pts); P = len(pts)
    xe = cp.Variable((N, N)); xm = cp.Variable((N, N), symmetric=True); lam = cp.Variable()
    ii, jj = E['ii'], E['jj']; ne = len(ii); r = np.arange(ne)
    Am = sp.csr_matrix((E['cm'], (r, ii*N+jj)), shape=(ne, N*N)); A1 = sp.csr_matrix((E['c1'], (r, ii*N+jj)), shape=(ne, N*N)); A2 = sp.csr_matrix((E['c2'], (r, jj*N+ii)), shape=(ne, N*N))
    ve = cp.vec(xe, order='C'); vm = cp.vec(xm, order='C')
    cons = [Am@vm+(A1+A2)@ve == E['rhs']]
    def mat(lst, off):
        R = []; C = []; V = []; K = []
        for (a, b, terms) in lst:
            for i, j, c in terms: R.append(a*P+b); C.append(i*N+j); V.append(c)
            if a != b:
                for i, j, c in terms: R.append(b*P+a); C.append(i*N+j); V.append(c)
        return sp.csr_matrix((V, (R, C)), shape=(P*P, N*N))
    Sm = cp.reshape(mat(same, 0)@ve, (P, P), order='C')+np.eye(P); Om = cp.reshape(mat(opp, 0)@vm, (P, P), order='C')
    cons += [Sm+Om-lam*np.eye(P) >> 0, Sm-Om-lam*np.eye(P) >> 0]
    pr = cp.Problem(cp.Maximize(lam), cons); t = time.time()
    pr.solve(solver=solver, verbose=verbose)
    return dict(lam=lam.value, status=pr.status, time=time.time()-t, xe=xe.value, xm=xm.value, u=u, w=w, pts=pts, N=N, P=P)
def fine(m):
    def f(lu):
        h = lu[1]-lu[0]; return np.arange(lu[0]+h, lu[-1]-h+1e-9, h/m)
    return f
def krun(k1, k2, w=1.0): return lambda tau: k1+(k2-k1)*0.5*(1+np.tanh(tau/w))

if __name__ == '__main__':
    s, k1, k2, T0, T1, h = [float(x) for x in sys.argv[1:7]]; m = int(sys.argv[7])
    r = run(s, krun(k1, k2), T0, T1, h, extra=fine(m))
    print('s=%.2f exponent %.2f->%.2f heights [e^-%.0f,e^%.0f] h=%.2f test grid h/%d: %s, largest lambda %.4f (%.0fs)'
          % (s, k1, k2, T0, T1, h, m, r['status'], r['lam'], r['time']))
