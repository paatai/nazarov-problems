# Curated by Paata Ivanisvili
"""zeta = i/2 with multiplicity N on a long interval (0,T), T = mN (floating point; heuristics for Section 7 of blind_reconstruction_D.md, not part of the proof).
On the half-line the function with eigenvalue t is u_t = sum_{j<N} conj(lhat_j(t)) l_j with the Laguerre functions l_j; it is close to e^{itx} for 0 < x < aN and small for x > aN,
where aN = N/(t^2+1/4) is the derivative of the phase of ((t-i/2)/(t+i/2))^N; at the edge |u_t|^2 has the overshoot 1.3704 of the Fresnel integral.  The eigenvalues are
asymptotically uniform in theta, t = tan(theta)/2, a = 4 cos(theta)^2.
First part: the resulting limit of S as N -> infinity.  Second part: S for finite N, with u_t in place of the eigenfunctions of the finite interval, 24 values of theta."""
import numpy as np
F = 1.3704; th = (np.arange(200000) + .5) / 200000 * np.pi / 2; a = 4 * np.cos(th) ** 2
for m in (6, 8, 12, 24): print('T=%dN: heuristic limit of S: %.2f' % (m, np.where(a <= m / 2, F, np.maximum(m / 2 / a, F * (m - a) / a)).mean()))
def laguerre(N, x):
    L = np.zeros((N, len(x))); L[0] = np.exp(-x / 2); L[1] = (1 - x) * L[0]
    for j in range(1, N - 1): L[j + 1] = ((2 * j + 1 - x) * L[j] - j * L[j - 1]) / (j + 1)
    return L
for N in (20, 40, 80, 160, 320):              # N <= 320: exp(-x/2) does not underflow for x < 4.6 N
    x = np.linspace(0, 4.6 * N, 24 * N); L = laguerre(N, x); v = []
    for q in (np.arange(24) + .5) / 24 * np.pi / 2:
        t = np.tan(q) / 2; u = abs(np.conj(((1j * t - .5) / (1j * t + .5)) ** np.arange(N)) @ L) ** 2 / N; v.append([(np.minimum(x, m * N - x) * u).max() for m in (6, 24)])
    print('N=%3d   T=6N: S = %.3f   T=24N: S = %.3f' % ((N,) + tuple(np.mean(v, 0))))
