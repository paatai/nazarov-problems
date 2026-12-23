# nu_eta(T) from the Kac-Rice formula at the critical point (plain Monte Carlo, no reweighting):
# nu_eta(T) = E_phi (1/pi) exp(-T^2 sin^2 phi) E[ (A_0^2-|A_2|^2)/4 * chi_eta(L(A)) ],  A_k = a_k + T cos(phi + k pi/2), k = 0,2,3,...
import numpy as np, sys
from direct_b import oval_length, chi
from model_b import weights, j
rng = np.random.default_rng(3); m = 7; w = weights(m); etas = (.5, 1., 2.); Ts = (0., .7, 1.); nb = int(sys.argv[1]); N = 200000
acc = {T: [] for T in Ts}
for b in range(nb):
    G = rng.normal(size=(2*m+1, N)); ph = 2*np.pi*rng.random(N)                 # common random numbers for all T
    for T in Ts:
        A = np.zeros((m+1, N), complex); A[0] = G[0]+T*np.cos(ph)
        for k in range(2, m+1): A[k] = (G[2*k-1]+1j*G[2*k])/np.sqrt(2)+T*np.cos(ph+k*np.pi/2)
        z = A/A[0].real; Q = (w[2:, None]*np.abs(z[2:])**2).sum(0); i = np.nonzero(Q < 3.2*max(etas))[0]
        z = z[:, i].copy(); z[0] = 1; z[1] = 0; L = np.nan_to_num(oval_length(z, m), nan=99.)
        wt = np.exp(-(T*np.sin(ph[i]))**2)*(A[0, i].real**2-np.abs(A[2, i])**2)/(4*np.pi)
        acc[T].append([(wt*chi(L, e)).sum()/N for e in etas])
X = {T: np.array(v) for T, v in acc.items()}
for ie, e in enumerate(etas):
    x0 = X[0.][:, ie]; print('eta=%.1f nu(0)=%.3e(%.1e)' % (e, x0.mean(), x0.std()/np.sqrt(nb)), ' '.join('nu(%.1f)/nu(0)=%.3f(%.3f)' % (T, X[T][:, ie].mean()/x0.mean(), (X[T][:, ie]-X[T][:, ie].mean()/x0.mean()*x0).std()/np.sqrt(nb)/x0.mean()) for T in Ts[1:]), flush=True)
