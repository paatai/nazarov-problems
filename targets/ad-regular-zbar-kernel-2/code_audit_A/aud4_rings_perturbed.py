# Curated by Paata Ivanisvili
"""Hostile audit A, part 4: Remark (ii) after Theorem A, with the auditor's short proof.
Radii r_i = x^i (1+e_i), sum |e_i| < infinity.  With m_i = 2 pi r_i theta_i the condition of Theorem A is
   theta_i = sum_{n>=1} p_{i,n} theta_{i+n},   p_{i,n} = 2 rho (1-2 rho^2),  rho = r_{i+n}/r_i,
and p_{i,n} > 0, sum_n p_{i,n} = 1 + O(sum_n x^n(|e_i|+|e_{i+n}|)).  Backward recursion from theta = 1 far inside."""
import numpy as np
x = (3-5**.5)/2; rng = np.random.default_rng(11); N = 70
print("unperturbed: p_n =", np.round([2*x**n*(1-2*x**(2*n)) for n in range(1, 7)], 5), " sum =", sum(2*x**n*(1-2*x**(2*n)) for n in range(1, 200)))
for size in (.05, .1, .15):
    e = size*(2*rng.random(N+60)-1)*.8**np.arange(N+60); r = x**np.arange(N+60.)*(1+e); th = np.ones(N+60); smin = smax = 1; pmin = 9
    for i in range(N, -1, -1):
        rho = r[i+1:]/r[i]; p = 2*rho*(1-2*rho**2); th[i] = np.sum(p*th[i+1:]); s = p.sum(); smin *= min(1, s); smax *= max(1, s); pmin = min(pmin, (1-2*rho**2).min())
    # principal value of K*mu on ring i, by quadrature on the rings themselves (uniform grids, own ring by the symmetric rule)
    err = 0
    for i in range(0, 6):
        z = r[i]*np.exp(1j*(.3+np.arange(5))); tot = np.zeros(5, complex)
        for j in range(0, 40):
            M = 4000; w = r[j]*np.exp(2j*np.pi*(np.arange(M)+.5)/M); m = 2*np.pi*r[j]*th[j]/M
            if i == j: w = z[:, None]*np.exp(2j*np.pi*(np.arange(M)+.5)/M)[None, :]
            d = z[:, None]-w; tot += m*np.sum(np.conj(d)/d**2, 1)
        err = max(err, abs(tot).max())
    print("perturbation %.2f: theta_0..5 = %s, bounds [%.3f, %.3f], min(1-2rho^2) = %.3f, max |p.v.| on rings 0..5 = %.1e" % (size, np.round(th[:6], 4), smin, smax, pmin, err))
