# Curated by Paata Ivanisvili
# End-to-end illustration of 8.6: W(mu) = int_{delta e^mu}^infty B(t, t e^{-mu}) dt/t for the self-similar measure of dimension s on the
# four corner Cantor set in the plane (s = 1.5, (s,d) = (1.5,2) is good), relative to Q = int |R_delta nu|^2 d nu + Lambda^2 nu(R^2).
# Claim: |W(mu)| <= C (1+mu)^2 e^{-mu} Q. Numerical evidence only.
import numpy as np
s, G = 1.5, 5; r = 4**(-1/s)
rng = np.random.default_rng(1)
pts = np.zeros((1, 2)); side = 1.0; corners = np.array([[0, 0], [1, 0], [0, 1], [1, 1.]])
for g in range(G):                       # an asymmetric version: the corners are moved inside at random, the same for all squares of a generation
    c = corners*(1-r)*side*(1-0.12*rng.random((4, 2))); pts = (pts[:, None, :]+c[None]).reshape(-1, 2); side *= r
N = len(pts); nu = np.full(N, 1.0/N); delta = 2*side
D = pts[:, None, :]-pts[None]; rr = np.hypot(D[..., 0], D[..., 1]); np.fill_diagonal(rr, 1e9)
Lam = max((rr < q).sum(1).max()/N/q**s for q in delta*2.0**np.arange(0, 8))
z = (D[..., 0]+1j*D[..., 1])/rr
h = np.log(2)/6; ts = delta*np.exp(h*np.arange(0, 60)); ts = ts[ts < 8]
chi0 = lambda x: np.where((x > .5) & (x < 2), np.exp(-1/np.maximum(1-(np.log(np.maximum(x, 1e-300))/np.log(2))**2, 1e-12)), 0)
xs = np.linspace(-np.log(2), np.log(2), 4001); nrm = np.trapezoid(chi0(np.exp(xs)), xs) if hasattr(np, 'trapezoid') else np.trapz(chi0(np.exp(xs)), xs)
Rs = np.where(rr > delta, rr**(-s), 0)*z; Qn = np.sum(np.abs(Rs@nu)**2*nu)+Lam**2
for n, sig in ((1, 0.0), (3, 0.0), (3, 1.0)):
    K = rr**(-s-1j*sig); Zn = z**n
    T = np.array([[((K*chi0(rr/t)/nrm*f)@nu) for f in (Zn.real, Zn.imag)] for t in ts])        # T[t, m, x]
    B = np.einsum('amx,bmx,x->ab', T, T.conj(), nu)
    print('n=%d sigma=%s  N=%d  int|R nu|^2=%.3f  Lambda=%.2f' % (n, sig, N, Qn-Lam**2, Lam))
    print('    mu    |W(mu)|/Q    |W|e^mu/((1+mu)^2 Q)   without cancellation: int sum |T_t||T_t\'| / Q')
    for j in range(0, len(ts)-3, 3):
        mu = j*h; i = np.arange(j, len(ts)); W = h*np.sum(B[i, i-j]); ab = h*sum(np.sum(np.sqrt((abs(T[a])**2).sum(0)*(abs(T[a-j])**2).sum(0))*nu) for a in i)
        print('  %5.2f   %.3e    %.3e              %.3e' % (mu, abs(W)/Qn, abs(W)*np.exp(mu)/(1+mu)**2/Qn, ab/Qn))
