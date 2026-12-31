# Curated by Paata Ivanisvili
# Finite checks that use the table Phi of certificate.npz; all levels from the closed formula (exact.py), double precision, margins as printed. (M,H) = (.89,1.08).
import numpy as np
from exact import level
d = np.load('certificate.npz'); m, Ph, k0 = d['m'], d['Ph'], int(d['k0']); Phi = lambda x: np.interp(x, m, Ph); LAM = .89/1.08; TOT = 1/.89-1; TAR = 1/1.08; a = 1/6
V1 = lambda y, g, tot=1.: level([tot-y, y], [g], 0)
def root(f, lo, hi, n=60):           # f decreasing sign change (f(lo) > 0 >= f(hi)); returns the upper end; vectorized, geometric bisection
    lo, hi = np.array(lo, float), np.array(hi, float)
    for _ in range(n): c = np.sqrt(lo*hi); v = f(c) > 0; lo = np.where(v, c, lo); hi = np.where(v, hi, c)
    return hi
# (0) condition (C0): lev_last[1|a Phi(m_i)|m_{i+1}] <= lambda_0 (1-2a) Phi(m_i)
i = np.arange(1, k0-1); r = level([1., m[i+1]], [a*Ph[i]], 1)/(LAM*(1-2*a)*Ph[i]); r1 = level([1., m[k0-1]*1.0], [a*Ph[k0-1]], 1)/(LAM*(1-2*a)*Ph[k0-1]); print('(0) (C0): largest ratio %.8f (m_1 = %.3g, m_* = %.3g, last node %.5f)' % (max(r.max(), r1.max()), m[1], m[k0-1], r1[0]), ' cells: slopes >= %.4f, min l_j/(2 sqrt m_j) = %.4f' % ((np.diff(Ph[1:])/np.diff(m[1:])).min(), (LAM*(Ph[k0-1:-1]+m[k0-1:-1])/2/np.sqrt(m[k0:])).min()))
j = d['cells'][d['cells'][:, 3] == -2]; print('    every "first part" cell has Phi(m_{j-1})-r_b > Phi(m_1):', bool((Ph[j[:, 0].astype(int)-1]-j[:, 2] > Ph[1]).all()), ' max Phi(m)/m^(2/3) on the nodes m <= 1e-3: %.4f' % (Ph[1:]/m[1:]**(2/3))[m[1:] <= 1e-3].max())
# (1) statement 5 of file E2: propagation
g0 = float(root(lambda g: V1(.2, g)-TAR, [1e-14], [.01])[0]); ms = np.arange(12)/100; n = 12; S = 1e-4; c = np.array([[TOT-Phi(x+y)-S if x+y <= .131 else -1. for y in ms] for x in ms]); lo = np.zeros(n); hi = np.full(n, .2); print('(1) g0 = %.4g, c(m) = 1/M-1-Phi(m) at m = 0,.01,...,.11:' % g0, np.round(c[0]+S, 4), ' smallest c used:', c[c > -1].min())
one = root(lambda g: V1(ms[1:], g)-(TAR-S), np.full(n-1, 1e-14), np.full(n-1, .5)); print('    one-sided bounds for R(m), m = .01,...,.11:', np.round(one, 5))
for it in range(30):
    l2 = np.maximum(lo, (c-hi[None]).max(1)); l2 = np.maximum.accumulate(l2[::-1])[::-1]; h2 = hi.copy(); h2[1:] = np.minimum(h2[1:], one); K = [k for k in range(1, n) if l2[k] > g0+S]
    if K:
        I, KK = [x.ravel() for x in np.meshgrid(np.arange(1, n), K, indexing='ij')]; L = l2[KK]-1e-6; f = lambda R: level([ms[KK], 1-ms[I]-ms[KK], ms[I]], [L, R], 1)-(TAR-S); top = np.full(len(I), .5); bot = np.full(len(I), 1e-12); alive = f(bot) > 0; R = np.where(alive, root(f, bot, top, 45), -1.)
        for q in range(len(I)): h2[I[q]] = min(h2[I[q]], R[q])
    h2 = np.minimum.accumulate(h2); print('    step', it, 'lower', np.round(l2, 4), 'upper', np.round(h2, 4))
    if (l2 > h2+1e-5).any(): print('    CONTRADICTION after', it+1, 'steps at m =', ms[l2 > h2+1e-5]); break
    lo, hi = l2, h2
else: print('    NO contradiction')
# (2) statement 5 of file E3: cells [ea,eb]. (A) symmetric split: Psi(ea) > eb+G*(m,eb)+Phi(2m); if this fails (B): Psi(ea) > eb+2g+Phi(m), g = 1.5 G*(m,eb), and lev_mid[b|g|1+eb-m|g|m-a] < 1 for all cells m_2 in [a,b]
Psi = lambda e: 1-V1(.136, e)[0]; ea = 1e-7; A = []; B = []; sig = -9; F = np.array([1.03, 1.06, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5, 1.7, 2, 2.5, 3, 4, 5, 7, 10, 20, 30, 60, 100, 300, 1000, 3000])
while Psi(ea) < .11+1e-5:
    eb = ea*1.02 if ea > .02 else (ea*1.05 if ea > 1e-3 else ea*1.5); P = Psi(ea); mm = eb*F; mm = mm[mm < .13]; f = lambda g: V1(mm, g, 1+eb)-1; ok = f(np.full(len(mm), .5)) < 0; G = np.where(ok, root(f, np.full(len(mm), 1e-14), np.full(len(mm), .5)), 9.)
    w = eb+G+Phi(2*mm); s = float(P-w.min())
    if s > .001: A.append((s, ea, P, mm[int(np.argmin(w))]))
    else:
        v = eb+3*G+Phi(mm); k = int(np.argmin(v)); g, M = 1.5*G[k], mm[k]; q = np.linspace(0, .5, 41)*M; x, y = q[1:-1], q[2:]; sig = max(sig, level([y, 1+eb-M, M-x], [g, g], 1).max(), level([q[1], 1+eb-M, M], [g, g], 1)[0]); B.append((float(P-v[k]), ea, P, M, g))
    ea = eb
fm = lambda z: ['%.4g' % x for x in z]; print('(2) (A)', len(A), 'cells, e from', fm([A[0][1], max(x[1] for x in A)]), 'smallest margin, e, Psi, m:', fm(min(A)), '\n    (B)', len(B), 'cells, e from', fm([min(x[1] for x in B), ea]), 'smallest margin, e, Psi, m, g:', fm(min(B)), 'largest two-sided level %.6f' % sig, ' Psi(e1) = %.5f' % Psi(ea))
