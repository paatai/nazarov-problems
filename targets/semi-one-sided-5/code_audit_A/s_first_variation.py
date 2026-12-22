# Curated by Paata Ivanisvili
"""Inequality (S) near its equality case: K = {1,...,n}, mubar = point mass at 1.  For nu = delta_zeta - delta_1, zeta = e^{i theta}, the one-sided derivative of
int |v|^2 dmubar - Psi_n(|v|^2) at mubar = delta_1 is (own derivation, v = (exp(2 M F))_{<= n}, E_q' = 2 S_{q-1}, S_m = E_0+...+E_m, c = sum E_q^2)
   L(theta) = (|v(zeta)|^2 - S_n^2) (1 - 2 M Psi_n'(c)) + 4 M S_n sum_{j=1}^n (cos j theta - 1) S_{n-j},     Psi_n'(c) = 2 S_n (S_0+...+S_{n-1}) / (S_n^2 - c).
(S) can hold only if L <= 0 for all theta.  Reported: max of L(theta)/(S_n^2 (1 - cos theta)) over theta (and the limit theta -> 0)."""
import numpy as np
def data(n, M):
    x = 2.0*M; E = np.zeros(n+1); E[0] = 1.0; b = np.ones(n+1)               # q E_q = x sum_{j=1}^q j E_{q-j}  (from z E' = x z/(1-z)^2 E)
    A = np.zeros(n+1); B = 0.0; C = 0.0                                        # running sums: sum_{i<q} E_i, sum_{i<q} (q-i) E_i ; scaled to avoid overflow
    lg = 0.0; s = 0.0; t = 0.0
    for q in range(1, n+1):
        s += E[q-1]; t += s                                                    # t = sum_{i<q} (q-i) E_i
        E[q] = x*t/q
        if E[q] > 1e200: f = 1e-200; E[:q+1] *= f; s *= f; t *= f; lg += 200*np.log(10)
    return E
th = np.concatenate([np.geomspace(1e-3, .3, 60), np.linspace(.3, np.pi, 500)])
worst = {}
for n in list(range(1, 31))+[40, 60, 80, 120, 200]:
    best = (-1e9,)
    for M in np.geomspace(1e-3, 3e3, 80):
        E = data(n, M); sc = E.max(); E = E/sc; S = np.cumsum(E); Sn = S[-1]; c = (E**2).sum()
        if Sn**2-c <= 1e-14*Sn**2: continue
        Psi1 = 2*Sn*S[:-1].sum()/(Sn**2-c)                                     # scale invariant? E -> E/sc: numerator sc^2, denominator sc^2: yes
        k = np.arange(n+1); z = np.exp(1j*np.outer(th, k)); V2 = np.abs(z@E)**2
        j = np.arange(1, n+1); cj = 1-np.cos(np.outer(th, j)); G = 4*M*Sn*(cj@S[n-j])
        L = ((V2-Sn**2)*(1-2*M*Psi1)-G)/(Sn**2*(1-np.cos(th)))
        w = 2*((k**2*E).sum()*Sn-(k*E).sum()**2); L0 = (-w*(1-2*M*Psi1)-4*M*Sn*(j**2*S[n-j]).sum())/Sn**2
        i = L.argmax(); v = max(L[i], L0)
        if v > best[0]: best = (v, M, th[i] if L[i] >= L0 else 0.0, 2*M*Psi1)
    worst[n] = best; print('n=%3d  max L/(S_n^2(1-cos)) = %+.5f at M = %.4g, theta = %.4f (2 M Psi_n\' = %.4f)' % ((n,)+best), flush=True)
