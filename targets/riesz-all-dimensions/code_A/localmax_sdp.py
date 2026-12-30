# Curated by Paata Ivanisvili
"""Local problem at a point of maximal (Gaussian) density.

F(x,r) = r^{-s} int exp(-|y-x|^2/(2r^2)) dnu(y),  F <= F(0,1) everywhere.
Q(nu)  = int phi(y) y.R^s nu(y) dnu(y),  phi = exp(-|y|^2/2)   (= 0 if nu is reflectionless).
Question: is Q >= 0 a consequence of  E[nu(y)(F(0,1)-F(lam*y,r))] >= 0  and of positive
semi-definiteness in (y,z)?   Dual: block diagonal psd matrices S_l(t,t'), l = 0..L, with
<S,Q> < 0 and <S,D_k> >= 0 for all k = (c,b,lam), D_k = G_1(c)G_1(1) - b^{s/2} G(c+b lam^2, b, b lam).
"""
import sys, numpy as np, cvxpy as cp
from scipy.special import ive, gammaln, logsumexp

def logLambda(l, kap, h):
    """log of Gamma(h) (2/kap)^{h-1} I_{l+h-1}(kap), h = d/2, kap > 0."""
    nu = l + h - 1
    v = ive(nu, kap)
    out = np.full_like(kap, -np.inf)
    ok = v > 1e-290
    out[ok] = np.log(v[ok]) + kap[ok] + gammaln(h) + (h-1)*np.log(2/kap[ok])
    # small-argument series where ive underflows
    bad = ~ok
    if bad.any():
        k = kap[bad]
        out[bad] = gammaln(h) - gammaln(nu+1) + l*np.log(k/2) + np.log1p((k/2)**2/(nu+1))
    return out

def Gblock(l, al, be, ga, T, s, h):
    """matrix of exp(-al|y|^2/2-be|z|^2/2+ga y.z), degree l, weight |y|^s|z|^s; |y|=e^T, |z|=e^T'"""
    Y, Z = np.meshgrid(np.exp(T), np.exp(T), indexing='ij')
    TT, UU = np.meshgrid(T, T, indexing='ij')
    base = -al*Y**2/2 - be*Z**2/2 + s*(TT+UU)
    if ga == 0:
        return np.exp(base) if l == 0 else np.zeros_like(base)
    k = abs(ga)*Y*Z
    M = np.exp(base + logLambda(l, k, h))
    if ga < 0 and l % 2: M = -M
    return M

def Qblock(l, T, s, h, bq, wq):
    """phi(y) y.K(y-z), K(u)=u|u|^{-s-1}: = c int b^{(s-3)/2} (-d/dlam) exp(-|y|^2/2-b|z-lam y|^2/2) db"""
    logc = -((s+1)/2*np.log(2) + gammaln((s+1)/2))
    Y, Z = np.meshgrid(np.exp(T), np.exp(T), indexing='ij')
    TT, UU = np.meshgrid(T, T, indexing='ij')
    M = np.zeros_like(Y)
    for b, w in zip(bq, wq):
        k = b*Y*Z
        base = -(1+b)*Y**2/2 - b*Z**2/2 + s*(TT+UU) + logc + (s-3)/2*np.log(b)
        L0 = logLambda(l, k, h); L1 = logLambda(l+1, k, h)
        # k Lambda_l'(k) = l Lambda_l + k Lambda_{l+1}; both from ive, so the ratio I_{nu+1}/I_nu is accurate
        E0 = np.exp(base + L0); r = np.exp(L1 - L0)
        M += w*E0*(b*Y**2 - l - k*r)
    return M

if __name__ == '__main__':
    s = float(sys.argv[1]); d = float(sys.argv[2]); L = int(sys.argv[3]); N = int(sys.argv[4]); span = float(sys.argv[5])
    h = d/2
    T = np.log(np.sqrt(s)) + np.linspace(-span, span, N)
    # quadrature in b (log scale)
    lb = np.linspace(-14, 14, 1601); bq = np.exp(lb); wq = bq*(lb[1]-lb[0]); wq[0]/=2; wq[-1]/=2
    # normalise the basis by the diagonal of a reference
    ref = np.sqrt(s)
    nrm = np.exp(-s*np.log(ref))*np.ones(N)
    dt = T[1]-T[0]
    scale = np.outer(nrm, nrm)*dt
    Q = []
    for l in range(L+1):
        M = Qblock(l, T, s, h, bq, wq); Q.append((M+M.T)/2*scale)
    np.save('/tmp/Q_%g_%g.npy' % (s, d), np.array(Q))
    print('Q diag l=0', np.diag(Q[0])[:: max(1, N//8)])
    print('Q diag l=2', np.diag(Q[2])[:: max(1, N//8)])
    print('min eig per l', [float('%.3g' % np.linalg.eigvalsh(q)[0]) for q in Q[:8]])
