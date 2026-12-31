# Curated by Paata Ivanisvili
# Linear programme for item (13), n >= 2: find Phi = R^q w(theta), c = R^{q-2} chi(theta) on 0 <= theta <= pi/2 such that
# the quadratic form in the trace-free symmetric matrix DF is >= 0 (harmonic part), Phi_P >= 0.
# lam > 0: the term lam*(1-q)*Phi_P/P*|grad_x P|^2 (from S >= |grad P|^2/(m^2 P)) is added.
import numpy as np, sys
from scipy.optimize import linprog
import scipy.sparse as sp

def solve(q, n, lam=0.0, N=60, nd=26, verbose=True, gt=False, strict=None):
    th = np.linspace(0, np.pi/2, N+1); h = th[1]; m = N+1
    I = np.eye(m); D1 = np.zeros((m, m)); D2 = np.zeros((m, m))
    for i in range(1, N): D1[i, i+1] = 1/(2*h); D1[i, i-1] = -1/(2*h); D2[i, i+1] = D2[i, i-1] = 1/h**2; D2[i, i] = -2/h**2
    D2[0, 0] = -2/h**2; D2[0, 1] = 2/h**2                       # even at 0
    D1[N, N] = 3/(2*h); D1[N, N-1] = -4/(2*h); D1[N, N-2] = 1/(2*h)
    D2[N, N] = 2/h**2; D2[N, N-1] = -5/h**2; D2[N, N-2] = 4/h**2; D2[N, N-3] = -1/h**2
    s, c = np.sin(th), np.cos(th); Z = np.zeros((m, m))
    dg = lambda v: np.diag(v)
    cot = np.zeros(m); cot[1:] = c[1:]/s[1:]
    cotD1 = dg(cot) @ D1; cotD1[0] = D2[0]
    rr = q*(q-1)*I; rt = (q-1)*D1; tt = D2+q*I
    PhiP = q*dg(c)-dg(s) @ D1
    A = D2+q*q*I
    PP = dg(c*c) @ rr-2*dg(s*c) @ rt+dg(s*s) @ tt
    PV = dg(c*s) @ rr+dg(c*c-s*s) @ rt-dg(c*s) @ tt
    B = PP+q*I+cotD1
    # unknowns (w, chi)
    W = lambda M: np.hstack([M, Z]); X = lambda M: np.hstack([Z, M])
    A_, B_, PhiP_ = W(A), W(B), W(PhiP)
    Dd = -X(2*I+(q-2)*dg(s*s)+dg(s*c) @ D1)
    Ee = W(PV)-X((q-2)*dg(s*c)-dg(s*s) @ D1)
    rows = []
    Gm = np.zeros((m, 2*m)); 
    if lam > 0:
        cc = np.maximum(c, 1e-9); Gm = lam*(1-q)*(PhiP_/cc[:, None]); Gm[-1] = 0   # P=0: infinite, dropped (row -1 gives no help)
    ang = np.linspace(0, np.pi, nd, endpoint=False)
    kap = -X(I)      # kappa = -c
    # M2: B a^2 + E ab + D b^2 >= 0
    for a in ang: ca, sa = np.cos(a), np.sin(a); rows.append((B_+Gm)*ca*ca+Ee*ca*sa+Dd*sa*sa)
    # M1: A V^2+(A+B-D)Vs+(B-kappa(n-2)/(n-1))s^2+A p^2-E p s
    for a in ang:
        for b in np.linspace(0, np.pi, nd//2, endpoint=False):
            V, S_, p = np.cos(a), np.sin(a)*np.cos(b), np.sin(a)*np.sin(b)
            rows.append(A_*V*V+(A_+B_-Dd)*V*S_+(B_-kap*(n-2)/(n-1))*S_*S_+(A_+Gm)*p*p-Ee*p*S_+(Gm*(V+S_)**2 if gt else 0*Gm))
    if n >= 3: rows.append(kap)
    rows.append(PhiP_)
    G = np.vstack(rows)
    if strict is not None:     # maximise eps: form >= eps*(sum of squares) for theta in [strict[0], strict[1]]
        nq = nd+nd*(nd//2); wgt = ((th >= strict[0]) & (th <= strict[1])).astype(float)
        ec = np.concatenate([np.tile(wgt, nq), np.zeros(G.shape[0]-nq*m)])[:, None]
        Aub = np.hstack([-G, ec]); cost = np.zeros(2*m+1); cost[-1] = -1
        r = linprog(cost, A_ub=sp.csr_matrix(Aub), b_ub=np.zeros(Aub.shape[0]), bounds=[(-1, 1)]*m+[(-200, 200)]*m+[(None, 10)], method='highs')
        if verbose: print('n=%d q=%.3f strict on [%.2f,%.2f]: status %d, best eps %.4e' % (n, q, strict[0], strict[1], r.status, -r.fun), flush=True)
        return r, th
    # normalisation: w(0) free sign? maximise eps with PhiP >= eps*cos.. ; use sum of PhiP = 1
    eps_col = np.zeros((G.shape[0], 1))
    # maximise t: A >= t, PhiP >= t, subject to |w|,|chi| <= 1
    ex1 = np.hstack([-A_, np.ones((m, 1))]); ex2 = np.hstack([-PhiP_, np.ones((m, 1))]); 
    Aub = np.vstack([np.hstack([-G, eps_col]), ex2])
    bub = np.zeros(Aub.shape[0])
    cost = np.zeros(2*m+1); cost[-1] = -1
    bnd = [(-1, 1)]*m+[(-50, 50)]*m+[(None, 1)]
    r = linprog(cost, A_ub=sp.csr_matrix(Aub), b_ub=bub, bounds=bnd, method='highs')
    if verbose: print('n=%d q=%.3f lam=%.2f: status %d, best eps %.3e' % (n, q, lam, r.status, -r.fun if r.fun is not None else np.nan), flush=True)
    return r, th

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'p':      # Phi(p,V), p linear: G also multiplies P_t^2
        for n in (2, 3, 5):
            for q in (0.5, 1/3., 0.1): print('Phi(p,V):', end=' '); solve(q, n, 1.0, N=40, nd=22, gt=True, strict=(0.0, 1.0))
    else:
      for n in (2, 3):
        for q in (0.6, 0.5, 0.45, 1/3., 0.25, 0.1):
            for lam in (0.0, 0.5): solve(q, n, lam)
