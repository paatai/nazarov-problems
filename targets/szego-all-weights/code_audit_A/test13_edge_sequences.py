# Curated by Paata Ivanisvili
# Test 13: Theorem II.11 for A=(2-x)^2 and sequences with infinitely many eigenvalues at 2.
# q_n=2(p_n-1)=c n^{-s}: by [I, Prop. 7.2] Lambda_A<infty iff s(mu+2)>1, i.e. s>1/4 (mu=2), for both signs of c.
# Printed: n*|y_n-Psi_A(s_n)|^2 and n*g_A(s_n) for n=1e2..1e6; summable iff the exponent of n is negative (expected 1-4s).
# Second family: soliton trains.  x consists of KdV solitons (eigenvalue bumps) amp_i sech^2: here int log term is small,
# the eigenvalue sum is F_A(b_i) ~ amp_i^{7/2}: sum over one soliton of |defect|^2 and of g_A, scaled by amp^{7/2}.
import numpy as np
from krein_min import *
W = Weight([2, 2]); k = 1
def data(qf, pf, n):
    q = np.array([qf(n), qf(n + 1)]); p = np.array([pf(n + 1), pf(n + 2)])
    o = minimizer(W, q[:1], p[:1])
    return np.sum((np.array([q[1], p[1]]) - o.Psi) ** 2), o.g, o.res
for c in (0.5, -0.5):
    for s in (0.2, 0.25, 0.3):
        qf = lambda n: c * float(n) ** (-s); pf = lambda n: 1 + c * float(n) ** (-s) / 2
        r = [data(qf, pf, 10 ** j) for j in range(2, 7)]
        d = [10 ** j * v[0] for j, v in zip(range(2, 7), r)]; g = [10 ** j * v[1] for j, v in zip(range(2, 7), r)]
        print(f"c={c:+.1f} s={s}: n*defect^2:", " ".join(f"{v:.2e}" for v in d), "; n*g:", " ".join(f"{v:.2e}" for v in g),
              f"; observed exponents {np.log10(d[-1]/d[-2]):+.2f}, {np.log10(g[-1]/g[-2]) if g[-1]>0 else float('nan'):+.2f} (expected {1-4*s:+.2f})", flush=True)
print('one soliton x_j=amp*sech^2(sqrt(amp) j/2):')
for amp in (0.2, 0.1, 0.05):
    ka = np.sqrt(amp) / 2
    N = int(9 / ka / 2)
    xj = lambda j: amp / np.cosh(ka * j) ** 2
    qf = lambda n: xj(2 * n + 1); pf = lambda n: 1 + xj(2 * n) / 2
    r = np.array([data(qf, pf, n)[:2] for n in range(-N, N)])
    b_minus_2 = (2 * np.cosh(2 * ka / 2 * 1.0) - 2)       # b = 2cosh(2 kappa'), kappa' per site
    q = np.array([qf(n) for n in range(-N, N)]); p = np.array([pf(n + 1) for n in range(-N, N)])
    J = np.diag(q) + np.diag(p[:-1], 1) + np.diag(p[:-1], -1)
    ev = np.linalg.eigvalsh(J); ev = ev[ev > 2 + 1e-9]
    H = sum(t_window(W, q[i:i + 2], p[i:i + 2]) for i in range(len(q) - 1))
    print(f"  amp={amp}: sum defect^2/amp^3.5={r[:,0].sum()/amp**3.5:.4f}, sum g_A/amp^3.5={r[:,1].sum()/amp**3.5:.4f}, H_A/amp^3.5={H/amp**3.5:.4f}, sum F_A(b)/amp^3.5={sum(FA(W,e) for e in ev)/amp**3.5:.4f}, eigenvalues {np.round(ev,4)}", flush=True)
