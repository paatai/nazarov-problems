# Curated by Paata Ivanisvili
"""Small primal-dual interior point method (HKM direction, Mehrotra corrector) for
   min <C,X>  s.t. <A_i,X> = b_i (i < me),  <A_i,X> >= b_i (i >= me),  X = (X_1,...,X_B) psd blocks of equal size n.
C: (B,n,n), A: (K,B,n,n), b: (K,).  Dual: max b.y, C - sum y_i A_i psd, y_i >= 0 for i >= me."""
import numpy as np

def _chol_inv(Z):
    return np.linalg.inv(Z)

def _maxstep(X, dX):
    Lc = np.linalg.cholesky(X); Li = np.linalg.inv(Lc)
    W = Li @ dX @ np.swapaxes(Li, -1, -2)
    m = np.linalg.eigvalsh((W+np.swapaxes(W, -1, -2))/2).min()
    return 1e30 if m >= 0 else -1/m

def solve_sdp(C, A, b, me, tol=1e-8, maxit=80, verbose=False, X0=None):
    B, n, _ = C.shape; K = A.shape[0]; ni = K-me; N = B*n+ni
    # scale constraints
    sc = np.sqrt((A**2).sum(axis=(1, 2, 3))); sc[sc == 0] = 1
    A = A/sc[:, None, None, None]; b = b/sc
    Cn = np.sqrt((C**2).sum()); C = C/Cn
    Av = A.reshape(K, -1)
    I = np.broadcast_to(np.eye(n), (B, n, n)).copy()
    xi = 10*max(1.0, np.abs(b).max())*n; X = I*xi; Z = I*max(1.0, np.abs(C).max()*n)*2
    xs = np.ones(ni)*xi; zs = np.ones(ni)*2.0; y = np.zeros(K)
    for it in range(maxit):
        AX = Av @ X.reshape(-1); rp = b-AX; rp[me:] += xs            # A X - xs = b
        rd = C-np.tensordot(y, A, 1)-Z; rds = y[me:]-zs            # slack part: 0 - (-y) - zs = 0
        mu = ((X*Z).sum()+xs @ zs)/N
        pobj = (C*X).sum(); dobj = b @ y
        gap = abs(pobj-dobj)/(1+abs(pobj)+abs(dobj))
        ep = np.abs(rp).max()/(1+np.abs(b).max()); ed = max(np.abs(rd).max(), np.abs(rds).max() if ni else 0)
        if verbose: print(it, '%.6e %.6e gap %.1e p %.1e d %.1e mu %.1e' % (pobj*Cn, dobj*Cn, gap, ep, ed, mu))
        if gap < tol and ep < tol and ed < tol: break
        Zi = _chol_inv(Z)
        XAZ = np.einsum('blm,kbmn,bnp->kblp', X, A, Zi, optimize=True)
        XAZ = (XAZ+np.swapaxes(XAZ, -1, -2))/2
        M = Av @ XAZ.reshape(K, -1).T; M = (M+M.T)/2
        M[np.arange(me, K), np.arange(me, K)] += xs/zs
        M[np.diag_indices(K)] *= 1+1e-13
        def direction(mu_t, corr, corrs):
            RX = mu_t*Zi-X-corr
            RXs = mu_t/zs-xs-corrs
            H = X @ rd @ Zi; H = (H+np.swapaxes(H, -1, -2))/2
            rhs = rp-Av @ ((RX-H).reshape(-1))
            rhs[me:] += (RXs-xs*rds/zs)
            dy = np.linalg.solve(M, rhs)
            dZ = rd-np.tensordot(dy, A, 1); dzs = rds+dy[me:]
            dX = RX-X @ dZ @ Zi; dX = (dX+np.swapaxes(dX, -1, -2))/2
            dxs = RXs-xs*dzs/zs
            return dy, dX, dZ, dxs, dzs
        def steps(dX, dZ, dxs, dzs):
            ap = _maxstep(X, dX); ad = _maxstep(Z, dZ)
            if ni:
                m = (dxs/xs).min(); ap = min(ap, -1/m if m < 0 else 1e30)
                m = (dzs/zs).min(); ad = min(ad, -1/m if m < 0 else 1e30)
            return min(1, 0.95*ap), min(1, 0.95*ad)
        z0 = np.zeros_like(X)
        try:
            dy, dX, dZ, dxs, dzs = direction(0.0, z0, 0.0)
            ap, ad = steps(dX, dZ, dxs, dzs)
            mua = (((X+ap*dX)*(Z+ad*dZ)).sum()+(xs+ap*dxs) @ (zs+ad*dzs))/N
            sig = min(1.0, max(1e-4, (mua/mu)**3 if mua > 0 else 1e-4))
            corr = dX @ dZ @ Zi; corr = (corr+np.swapaxes(corr, -1, -2))/2
            dy, dX, dZ, dxs, dzs = direction(sig*mu, corr, dxs*dzs/zs)
            ap, ad = steps(dX, dZ, dxs, dzs)
        except np.linalg.LinAlgError:
            break
        X = X+ap*dX; xs = xs+ap*dxs; y = y+ad*dy; Z = Z+ad*dZ; zs = zs+ad*dzs
    return dict(val=pobj*Cn, dual=dobj*Cn, X=X, y=y/sc*Cn, gap=gap, ep=ep, ed=ed, it=it)

if __name__ == '__main__':
    rng = np.random.default_rng(1); B, n, K = 5, 12, 30
    A = rng.normal(size=(K, B, n, n)); A = (A+A.swapaxes(-1, -2))/2; A[0] = np.eye(n)
    G = rng.normal(size=(B, n, n)); X = G @ G.swapaxes(-1, -2); b = (A*X).sum(axis=(1, 2, 3)); b[1:] -= 0.1
    C = rng.normal(size=(B, n, n)); C = (C+C.swapaxes(-1, -2))/2
    r = solve_sdp(C, A, b, 1, verbose=True); print(r['val'], r['dual'])
