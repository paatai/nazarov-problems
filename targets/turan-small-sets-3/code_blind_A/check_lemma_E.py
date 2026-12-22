# Numerical check of the proof of Lemma E (Section 6): energy identity, tail bound, reconstruction bound and the final estimate
# |g(1+d)| <= sqrt(2k) e^{4k sqrt d} sup_{[-1,1]} |g| for random k-term sums with real frequencies.
import numpy as np
from math import comb, factorial
rng = np.random.default_rng(0); worst = 0; idmax = 0; tailmax = 0; recmax = 0
for trial in range(400):
    k = rng.integers(1, 7); lam = np.sort(rng.normal(0, 10**rng.uniform(-1, 1.5), k)); v = rng.normal(size=k)+1j*rng.normal(size=k)
    if trial % 2: v = v*np.array([(-1)**j*comb(k-1, j) for j in range(k)])          # near-cancellation (polynomial-like)
    al = 4*k; c = v.copy(); B = []                                                   # coefficients of f_j in e^{i lam t}
    for j in range(k):
        b = c*al/(al+1j*(lam-lam[j])); B.append(np.sum(b*np.exp(1j*lam))); c = c-b; c[j] = 0
    B = np.array(B)
    # E(g) = int_{-inf}^1 e^{al(t-1)} |g|^2 dt, exactly: sum_{p,q} v_p conj(v_q) e^{i(lam_p-lam_q)} / (al + i(lam_p-lam_q))
    D = lam[:, None]-lam[None, :]; Eg = np.real(np.sum(np.outer(v, v.conj())*np.exp(1j*D)/(al+1j*D)))
    idmax = max(idmax, abs(np.sum(np.abs(B)**2)-al*Eg)/(al*Eg))
    x = np.linspace(-1, 1, 20001); g = np.abs(np.exp(1j*np.outer(x, lam))@v); S = g.max()
    w = np.exp(al*(x-1)); inner = np.trapezoid(w*g**2, x); tailmax = max(tailmax, Eg/(2*inner)); worst = max(worst, al*Eg/(2*S*S))
    for d in (.001, .01, .1, .5, 1., 3.):
        y = al*d; Phi = np.array([sum(comb(m, l)*y**l/factorial(l) for l in range(m+1)) for m in range(k)])
        val = abs(np.sum(v*np.exp(1j*lam*(1+d)))); recmax = max(recmax, val/(np.abs(B)@Phi))
        assert val <= np.sqrt(2*k)*np.exp(4*k*np.sqrt(d))*S*(1+1e-9)
print('energy identity: max relative error %.1e' % idmax)
print('tail bound E(g) <= 2 int_{-1}^1 w|g|^2: max E/(2 int) = %.3f (<= 1 required)' % tailmax)
print('alpha E(g) <= 2 S^2: max ratio %.3f (<= 1 required)' % worst)
print('reconstruction |g(1+d)| <= sum |b_m(1)| Phi_m(d): max ratio %.6f (<= 1 required)' % recmax)
print('final bound checked for d in {.001,.01,.1,.5,1,3}: no violation')
