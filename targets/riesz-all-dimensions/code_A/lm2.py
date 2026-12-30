# Curated by Paata Ivanisvili
"""Local problem at a point of maximal Gaussian density, own SDP solver, large constraint pool.
usage: lm2.py s d L N lo hi nc nb nl [maxiter]
min <S,Q> over pseudo-measures about the centre; Q in units q0 = 2^{1-s/2} sqrt(s)/Gamma(s/2)."""
import sys, time, numpy as np
from scipy.special import ive, gammaln
from scipy.interpolate import CubicSpline
from ipm import solve_sdp

class Lam:
    """log Lambda_l(k) - k  by splines in log k; Lambda_l(k) = Gamma(h)(2/k)^{h-1} I_{l+h-1}(k)."""
    def __init__(self, L, h, kmax=1e7):
        self.h = h; self.x = np.linspace(np.log(1e-9), np.log(kmax), 6000); k = np.exp(self.x)
        self.sp = []
        for l in range(L+2):
            nu = l+h-1; v = ive(nu, k); out = np.empty_like(k); ok = v > 1e-280
            out[ok] = np.log(v[ok]) + gammaln(h)+(h-1)*np.log(2/k[ok]); q = k[~ok]
            # power series for small argument
            t = np.ones_like(q); a = np.ones_like(q)
            for j in range(1, 60): a = a*(q/2)**2/(j*(nu+j)); t = t+a
            out[~ok] = gammaln(h)-gammaln(nu+1)+l*np.log(q/2)+np.log(t)-q
            self.sp.append(CubicSpline(self.x, out))
    def __call__(self, l, k): return self.sp[l](np.log(np.clip(k, 1e-9, None)))

def grids(s, lo, hi, N):
    T = 0.5*np.log(s)+np.linspace(-lo, hi, N); return T, T[1]-T[0]

def pool_blocks(s, L, T, dt, lam, C_, B_, La):
    """D_k^{(l)} symmetrised and multiplied by c^{s/2}; arrays over k"""
    ln = -((s/2-1)*np.log(2)+gammaln(s/2)); Y = np.exp(T); N = len(T); K = len(C_)
    y2 = Y**2; w = s*T+ln+np.log(dt)
    out = np.empty((K, L+1, N, N))
    al = C_+B_*La**2; ga = B_*np.abs(La)
    P = np.outer(Y, Y)
    base = -(al[:, None, None]*y2[None, :, None]+B_[:, None, None]*y2[None, None, :])/2+w[None, :, None]+w[None, None, :]
    base += (s/2*(np.log(B_)+np.log(C_)))[:, None, None]
    k = ga[:, None, None]*P[None]
    for l in range(L+1):
        M = -np.exp(base+k+lam(l, k)) if l else -np.exp(np.where(k > 0, base+k+lam(l, k), base))
        if l: M[ga == 0] = 0
        if l % 2: M = M*np.sign(La)[:, None, None]
        if l == 0:
            g1 = np.exp(-C_[:, None]*y2[None]/2+w[None]+(s/2*np.log(C_))[:, None]); g11 = np.exp(-y2/2+w)
            M = M+g1[:, :, None]*g11[None, None, :]
        out[:, l] = (M+np.swapaxes(M, 1, 2))/2
    return out

def Qblocks(s, L, T, dt, lam, a=None):
    ln = -((s/2-1)*np.log(2)+gammaln(s/2)); logc = -((s+1)/2*np.log(2)+gammaln((s+1)/2))
    Y = np.exp(T); N = len(T); w = s*T+ln+np.log(dt); P = np.outer(Y, Y); y2 = Y**2
    lb = np.linspace(-14, 16, 1201)-np.log(s)*0; bq = np.exp(lb); h = lb[1]-lb[0]
    Q = np.zeros((L+1, N, N)); W = w[:, None]+w[None, :]
    for b in bq:
        k = b*P; base = -(1+b)*y2[:, None]/2-b*y2[None, :]/2+W+logc+(s-1)/2*np.log(b)+np.log(h)
        for l in range(L+1):
            g0 = lam(l, k); g1 = lam(l+1, k)
            Q[l] += np.exp(base+k+g0)*(b*y2[:, None]-l-k*np.exp(g1-g0))
    q0 = np.exp((1-s/2)*np.log(2)-gammaln(s/2))*np.sqrt(s)
    return (Q+np.swapaxes(Q, 1, 2))/2/q0

def rot(v):
    N = len(v); u, sv, vt = np.linalg.svd(v.reshape(1, -1)); P = np.vstack([vt[1:], v/np.linalg.norm(v)]); return P

def reduce01(A, P0, P1):
    """rotate blocks l=0,1 so that the last basis vector is v0, v1 and delete it (put zeros)"""
    A = A.copy()
    for l, P in ((0, P0), (1, P1)):
        M = P @ A[..., l, :, :] @ P.T; M[..., -1, :] = 0; M[..., :, -1] = 0; A[..., l, :, :] = M
    return A

if __name__ == '__main__':
    s, d = float(sys.argv[1]), float(sys.argv[2]); L, N = int(sys.argv[3]), int(sys.argv[4]); lo, hi = float(sys.argv[5]), float(sys.argv[6])
    nc, nb, nl = (int(x) for x in sys.argv[7:10]); itmax = int(sys.argv[10]) if len(sys.argv) > 10 else 25
    t0 = time.time(); T, dt = grids(s, lo, hi, N); lam = Lam(L, d/2)
    mc = 0.25*np.sqrt(1/s)
    cs = np.exp(np.linspace(-2*hi-4*mc, 2*lo+4*mc, nc)); bs = np.exp(np.linspace(-2*hi-4*mc, 2*lo+4*mc, nb)); ls = np.linspace(-1.2, 1.8, nl)
    CC, BB, LL = (x.ravel() for x in np.meshgrid(cs, bs, ls, indexing='ij'))
    D = pool_blocks(s, L, T, dt, lam, CC, BB, LL); Q = Qblocks(s, L, T, dt, lam)
    ln = -((s/2-1)*np.log(2)+gammaln(s/2)); v = np.exp(-np.exp(2*T)/2+s*T+ln)*dt
    P0 = rot(v*(np.exp(2*T)/s-1)); P1 = rot(v*np.exp(T))
    iso = len(sys.argv) > 11 and sys.argv[11] == 'iso'   # impose int y y^T phi dnu = (s/d) I : l=2 block orthogonal to v2
    P2 = rot(v*np.exp(2*T))
    def red2(A):
        if not iso: return A
        A = A.copy(); M = P2 @ A[..., 2, :, :] @ P2.T; M[..., -1, :] = 0; M[..., :, -1] = 0; A[..., 2, :, :] = M; return A
    Dr = red2(reduce01(D, P0, P1)); Qr = red2(reduce01(Q, P0, P1)); Qr[0, -1, -1] = 1; Qr[1, -1, -1] = 1
    if iso: Qr[2, -1, -1] = 1
    V = np.zeros((1, L+1, N, N)); V[0, 0] = np.outer(v, v); V = reduce01(V, P0, P1)
    print('built %.0fs pool %d' % (time.time()-t0, len(CC)), flush=True)
    rng = np.random.default_rng(0); act = set(rng.choice(len(CC), 80, replace=False).tolist())
    for it in range(itmax):
        idx = sorted(act); A = np.concatenate([V, Dr[idx]]); b = np.zeros(len(idx)+1); b[0] = 1
        r = solve_sdp(Qr, A, b, 1, tol=1e-7, maxit=60)
        viol = np.tensordot(Dr, r['X'], 3); o = np.argsort(viol)
        print('%d minQ/q0 %.6f dual %.6f gap %.0e ncons %d worst %.2e at (%.3f,%.3f,%.2f) %.0fs' % (it, r['val'], r['dual'], r['gap'], len(idx), viol[o[0]], CC[o[0]], BB[o[0]], LL[o[0]], time.time()-t0), flush=True)
        new = [int(k) for k in o[:60] if viol[k] < -1e-5]
        if not new: break
        y = r['y'][1:]; keep = [idx[j] for j in range(len(idx)) if y[j] > 1e-6*y.max() or viol[idx[j]] < 1e-3]
        act = set(idx if len(idx) < 400 else keep) | set(new)
    y = r['y'][1:]; o = np.argsort(-y)[:20]
    print('active', ' '.join('(%.3f,%.3f,%.2f):%.2g' % (CC[idx[k]], BB[idx[k]], LL[idx[k]], y[k]) for k in o))
    X = r['X']; print('traces', np.round([np.trace(x) for x in X], 1))
    np.savez('/tmp/lm2_%g_%g.npz' % (s, d), T=T, X=X, P0=P0, P1=P1, y=y, lab=np.array([(CC[i], BB[i], LL[i]) for i in idx]), Q=Q)
