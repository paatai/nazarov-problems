# Curated by Paata Ivanisvili
# Floating point tests for the certificate n = 3, m = 2 (constructor_A6.md); independent of cert32_verify.py except for the data file.
# Test 1: the identity of Lemma 1 for the functional of the certificate, integrated over a torus, for random periodic U(x,t) (difference quotient in t).
# Test 3: see below.  Test 2: for f = sums of Gaussians and random V_0: the constraints of Lemma 2 and I_t >= 0; prints the smallest quotient I_t/(|F|^{q-1}Q+t|F|^{q-2}|DF|^2).
import json, os, sys
import numpy as np
from numpy.polynomial import Polynomial as Po
dat = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cert32_data.json'))); den = dat['den']
chi = {k: Po(np.array(dat[k])/den) for k in ('phi', 'psi', 'eta1', 'eta2', 'a', 'b', 'g')}; chi['eta'] = Po([0, 1])*chi['eta1']; q = 0.5
class H:                                     # homogeneous function |F|^d chi(P/|F|) with derivatives in P and r=|V|
    def __init__(s, f, d): s.f, s.d = f, d
    def val(s, P, r): R = np.hypot(P, r); return R**s.d*s.f(P/R)
    def dP(s, P, r): R = np.hypot(P, r); c = P/R; return R**(s.d-1)*(s.d*c*s.f(c)+(1-c*c)*s.f.deriv()(c))
    def dr(s, P, r): R = np.hypot(P, r); c = P/R; return R**(s.d-1)*(r/R)*(s.d*s.f(c)-c*s.f.deriv()(c))
Phi, Psi, h, h2, a, b, g = [H(chi[k], d) for k, d in (('phi', q), ('psi', q-2), ('eta', q-1), ('eta2', q-2), ('a', q-2), ('b', q-4), ('g', q-3))]
def second(f, P, r, e=1e-5):
    return (f.dP(P+e, r)-f.dP(P-e, r))/(2*e), (f.dP(P, r+e)-f.dP(P, r-e))/(2*e), (f.dr(P, r+e)-f.dr(P, r-e))/(2*e)
def Iterm(s, P, V, Pt, pi, D, Q, S):
    """I_s at one point, coordinate free form (2.2)"""
    r = np.linalg.norm(V)+1e-300; e = V/r; n = len(V); I = np.eye(n); PP, Pr, rr = second(Phi, P, r); Pv = Pr*e; vv = rr*np.outer(e, e)+Phi.dr(P, r)/r*(I-np.outer(e, e)); dv = np.trace(D)
    gr = lambda f: (f.dP(P, r), f.dr(P, r)*e)
    psi = Psi.val(P, r); pP, pV = gr(Psi); hP, hV = gr(h); kP, kV = gr(h2); out = Phi.dP(P, r)*Q-h.val(P, r)*(Q-s*S)-s*Q*(hP*Pt+hV @ pi)
    out += s*(PP*(pi @ pi-Pt*dv)+np.sum(vv*(np.outer(pi, pi)-Pt*D))+Pv @ (D @ pi-dv*pi)-psi*(dv**2-np.sum(D*D))-(pP*pi+D @ pV) @ (V*dv-D @ V))
    out += 2*s*Q*Q*h2.val(P, r)-2*s*s*Q*S*h2.val(P, r)+s*s*Q*Q*(kP*Pt+kV @ pi)
    N = dv*D-D @ D; L = D @ pi-dv*pi; A, B, G = a.val(P, r), b.val(P, r), g.val(P, r); al = A*I+B*np.outer(V, V); be = G*V; aP, aV = gr(a); bP, bV = gr(b); gP, gV = gr(g)
    out += 2*s*(np.sum(al*N)+be @ L)
    alt = (aP*Pt+aV @ pi)*I+(bP*Pt+bV @ pi)*np.outer(V, V)+B*(np.outer(pi, V)+np.outer(V, pi)); bet = (gP*Pt+gV @ pi)*V+G*pi; ak = aP*pi+D @ aV; bk = bP*pi+D @ bV; gk = gP*pi+D @ gV
    T3 = np.sum(alt*N)+bet @ L
    for k in range(n):                       # d_k alpha_ij etc.
        dal = ak[k]*I+bk[k]*np.outer(V, V)+B*(np.outer(D[k], V)+np.outer(V, D[k])); dbe = gk[k]*V+G*D[k]
        T3 -= np.sum(dal*(pi[k]*D-np.outer(D[:, k], pi)))+dbe @ (-pi[k]*pi+D[:, k]*Pt)
        T3 -= dal[k] @ (dv*pi-D @ pi)+dbe[k]*(pi @ pi-dv*Pt)
    return out+s*s*T3
def test1(n=3, N=12, seed=1, t=0.41, eps=0.1):
    rng = np.random.default_rng(seed); X = np.stack([x.ravel() for x in np.meshgrid(*[np.arange(N)*2*np.pi/N]*n, indexing='ij')]); modes = [(rng.integers(-1, 2, size=n), 0.2*rng.normal(), rng.uniform(0, 6.3), rng.normal(), 0.5*rng.normal()) for _ in range(5)]; V0 = 0.7*rng.normal(size=n)
    def fields(t):
        M = X.shape[1]; P = 3*np.ones(M); Pt = np.zeros(M); Ptt = np.zeros(M); V = np.tile(V0[:, None], M); pi = np.zeros((n, M)); D = np.zeros((n, n, M)); Q = np.zeros(M); S = np.zeros(M)
        for k, A, ph, u, w in modes:
            th = k @ X+ph; f, f1, f2, f3 = np.exp(-u*t)*(1+w*t), None, None, None; f1 = -u*f+w*np.exp(-u*t); f2 = u*u*f-2*u*w*np.exp(-u*t); f3 = -u**3*f+3*u*u*w*np.exp(-u*t); k2 = k @ k
            P -= A*np.cos(th)*f1; Pt -= A*np.cos(th)*f2; V += A*np.outer(k, np.sin(th))*f; pi += A*np.outer(k, np.sin(th))*f1; D += A*np.einsum('i,j,k->ijk', k, k, np.cos(th))*f; Q += A*np.cos(th)*(f2-k2*f); S -= A*np.cos(th)*(f3-k2*f1)
        return P, V, Pt, pi, D, Q, S
    def G(t):
        P, V, Pt, pi, D, Q, S = fields(t); s = t-eps; r = np.sqrt((V*V).sum(0)); dv = np.einsum('iik->k', D); X0 = (Phi.dr(P, r)/r)*(V*pi).sum(0)-Phi.dP(P, r)*dv
        DD = np.einsum('ijk,jlk->ilk', D, D); N = dv*D-DD; L = np.einsum('ijk,jk->ik', D, pi)-dv*pi; NN = a.val(P, r)*np.einsum('iik->k', N)+b.val(P, r)*np.einsum('ik,jk,ijk->k', V, V, N)+g.val(P, r)*(V*L).sum(0)
        return (-Phi.val(P, r)+s*(X0-Q*h.val(P, r))+s*s*Q*Q*h2.val(P, r)+s*s*NN).mean()
    e = 1e-4; lhs = (G(t+e)-G(t-e))/(2*e); P, V, Pt, pi, D, Q, S = fields(t); rhs = np.mean([Iterm(t-eps, P[k], V[:, k], Pt[k], pi[:, k], D[:, :, k], Q[k], S[k]) for k in range(X.shape[1])]); return lhs, rhs
def test2(M=400, seed=0):
    rng = np.random.default_rng(seed); n = 3; m = 2; lo = 9e9; bad = 0; sg = np.exp(np.linspace(-9, 9, 700)); 
    for _ in range(M):
        K = rng.integers(1, 7); y = rng.normal(size=(K, n))*rng.choice([.3, 1, 3], size=(K, 1)); A = rng.exponential(size=K)*rng.choice([.01, 1, 10], size=K); w = rng.choice([1e-3, .1, 1, 5], size=K); t = 1.0
        tau = sg[:, None]+w[None, :]; e = A*(4*np.pi*tau)**(-n/2)*np.exp(-(y*y).sum(1)/(4*tau)); u = e.sum(1); gu = np.einsum('sk,ki->si', e/(2*tau), y); Hu = np.einsum('sk,ki,kj->sij', e/(4*tau**2), y, y)-np.einsum('sk,ij->sij', e/(2*tau), np.eye(n))
        ok = u > 1e-280; W = np.gradient(np.log(sg))*sg; gg = sg**-.5*np.exp(-t*t/(4*sg))*W; kk = gg*t/(2*sg); u2 = u*u; gw = 2*u[:, None]*gu; Hw = 2*np.einsum('si,sj->sij', gu, gu)+2*u[:, None, None]*Hu; g2 = 2*(gu*gu).sum(1)
        P = (kk*u2).sum(); V = -(gg[:, None]*gw).sum(0); pi = (kk[:, None]*gw).sum(0); D = -(gg[:, None, None]*Hw).sum(0); Q = (gg*g2).sum(); S = (kk*g2).sum(); Pt = -np.trace(D)-Q
        V = V+P*rng.choice([0, .1, 1, 5, 50])*rng.normal(size=n)
        T, DD, p, ka, SS = t*Pt/P, t*D/P, t*pi/P, t*Q/P, t*t*S/P; Bm = np.block([[np.array([[1-T]]), p[None]], [p[:, None], m*np.eye(n)-DD]])
        c = [ka, 1-T, 6+T-ka, np.linalg.eigvalsh(Bm)[0], ka*(1-T)-p @ p/2, SS-p @ p/2, (1-T)*(9-(1-T))-SS]; bad += min(c) < -1e-6*(1+max(np.abs(c)))
        V, pi, D, Q, S, Pt, P = V/P, pi/P, D/P, Q/P, S/P, Pt/P, 1.0        # homogeneity
        F = np.hypot(P, np.linalg.norm(V)); I = Iterm(t, P, V, Pt, pi, D, Q, S); lo = min(lo, I/(F**(q-1)*Q+t*F**(q-2)*(Pt**2+pi @ pi+np.sum(D*D))))
    return lo, bad
def test3(M=60, seed=5):
    """Test 3: the right side of (4.1) against the coordinate free expression of I_t, and the matrices M_k >= 0, for random admissible data"""
    import cert32_verify as cv
    rng = np.random.default_rng(seed); FM = {k: (cv.FAM[k][0](), cv.FAM[k][1]) for k in dat['families']}; zd = int(dat['zden']); err = 0; lo = 9e9; l0 = Po(np.array(dat['l0'])/den)
    ev = lambda f, x: sum(float(v.p)/float(v.q)*np.prod([a**e for a, e in zip(x, ex) if e]) for ex, v in f.d.items())
    for _ in range(M):
        n = 3; z = 7*rng.beta(1, rng.choice([.5, 2, 6])); w = rng.normal(size=(n, n+1))*rng.choice([.2, 1, 2]); X = w.T @ w; X = X*z/X[0, 0]; p = X[0, 1:]; Ga = X[1:, 1:]+0*X[1:, 1:]; tG = np.trace(Ga); cap = 2*(7-z)*rng.uniform(.05, .95)
        if tG > cap: f = cap/tG; Ga = Ga*f; p = p*np.sqrt(f); tG = cap
        Y = rng.normal(size=(n, n)); C = Y @ Y.T; C *= (7-z-tG/2)/np.trace(C); D = 2*np.eye(n)-Ga-C; T = 1-z; pp = p @ p; sig = rng.uniform()*(z*(9-z)-pp/2)
        if sig < 0: continue
        c = rng.uniform(.02, .999); st = np.sqrt(1-c*c); V = np.array([st/c, 0, 0]); kap = -T-np.trace(D)
        I = Iterm(1., 1., V, T, p, D, kap, pp/2+sig)*(1/c)**(1-q); x = [T, D[0, 0], D[0, 1], D[0, 2], D[1, 1], D[1, 2], D[2, 2], p[0], p[1], p[2], sig]
        pc = dat['pieces'][min(int(c*len(dat['pieces'])), len(dat['pieces'])-1)]; tot = 0
        for k, (Mk, par) in FM.items():
            m_ = len(par); A = np.array([[ev(Mk[i][j], x) for j in range(m_)] for i in range(m_)]); lo = min(lo, np.linalg.eigvalsh(A)[0]/(1+np.abs(A).max()))
            Z = np.zeros((m_, m_))
            for i in range(m_):
                for j in range(i, m_): Z[i, j] = Z[j, i] = float(cv.arb(cv.fmpq_poly([cv.fmpq(int(a_), zd) for a_ in pc['Z'][k]['%d,%d' % (i, j)]])(cv.fmpq(int(c*10**12), 10**12))))*(st if par[i] != par[j] else 1)
            tot += np.sum(Z*A)
        y = q*c*chi['phi'](c)+(1-c*c)*chi['phi'].deriv()(c); rhs = (y-c*chi['eta1'](c)-c*l0(c))*kap+c*tot; err = max(err, abs(I-rhs)/(1+abs(I)))
    return err, lo
if __name__ == '__main__':
    for sd in (1, 2, 3): print('test 1: d/dt of the functional %.8f, integral of I_s %.8f' % test1(seed=sd))
    lo, bad = test2(int(sys.argv[1]) if len(sys.argv) > 1 else 400); print('test 2: smallest quotient %.4f, violated constraints %d' % (lo, bad))
    print('test 3: largest relative error of (4.1) %.1e, smallest relative eigenvalue of the M_k %.1e' % test3())
