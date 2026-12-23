# Curated by Paata Ivanisvili
# Dimension one: test (evidence only) of E[N Z] = phi(l) sqrt(2 lam/pi) I_R, E Z^2 = 2 I_R and of the bound Var N >= (lam/pi) phi(l)^2 I_R
# for the process with covariance exp(-x^2/2) (lam = 1), N = number of points of {F = l} in an interval of length R.
import numpy as np
from scipy.signal import fftconvolve
rng = np.random.default_rng(3); h, R, S = .04, 24., 40000
n = int(R/h)+1; k = np.arange(-int(5/h), int(5/h)+1)*h; q = (2/np.pi)**.25*np.exp(-k*k); dq = -2*k*q; m = len(k)
x = np.arange(-n+1, n)*h; w = (n-np.abs(np.arange(-n+1, n)))*h*h
K0, K1, K2 = np.exp(-x*x/2), -x*np.exp(-x*x/2), (x*x-1)*np.exp(-x*x/2)
Z0 = {l: [] for l in (0., 1., 1.5)}; NN = {l: [] for l in Z0}; NE = {l: [] for l in Z0}
for s in range(S//400):
    W = rng.normal(size=(400, n+m-1))*np.sqrt(h)
    F = fftconvolve(W, q[None], mode='valid', axes=1); D = fftconvolve(W, dq[None], mode='valid', axes=1)
    for l in Z0:
        up = F >= l; c = up[:, 1:] != up[:, :-1]; N = c.sum(1); NN[l].append(N); NE[l].append((N+1-up[:, 0]*1-up[:, -1]*1)//2)
        Z0[l].append(h*((l*l-1)*(F*F-1)+D*D-1).sum(1))
for l in Z0:
    N, E, Z = (np.concatenate(v[l]).astype(float) for v in (NN, NE, Z0)); I = np.sum(w*((l*l-1)**2*K0**2+2*(l*l-1)*K1**2+K2**2)); p = np.exp(-l*l/2)/np.sqrt(2*np.pi)
    e = (N-N.mean())*Z
    print("l=%.1f: E NZ = %.3f +- %.3f, formula %.3f; E Z^2 = %.2f, formula %.2f; Var N = %.3f >= %.3f; Var N_ES = %.3f; max |N_LS-2N_ES| = %d" % (l, e.mean(), e.std()/np.sqrt(len(e)), p*np.sqrt(2/np.pi)*I, (Z*Z).mean(), 2*I, N.var(), p*p*I/np.pi, E.var(), np.abs(N-2*E).max()))
