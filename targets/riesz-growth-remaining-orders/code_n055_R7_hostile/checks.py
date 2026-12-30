# Curated by Paata Ivanisvili
# (1) [R3, Lemma 2.1] for s = 3: mean form with the exponents 3-b, 3, b close to 2: th_l = A(a_l+M_b)+A(a_l+N)-A(a_l)-A(a_l+M_b+N), a_l = (l-1+b/2)/2, M_b = (4-b)/2, N = (d-2)/2; needed 0 < th_l < pi, pi-th_0 >= c eta.
# (2) one-centre form of [R2, 2.1] for s = 3 (gam = 2), M = 1, N = (d-2)/2.   (3) critical form (3,3) of (Q6): pi - Theta_l, Theta_l = A((l+3)/2)+A((l+d-3)/2)-A((l-1)/2)-A((l+d+1)/2).
# (4) R7, Section 5: linear programs for both regimes, all gam.
import numpy as np
from scipy.special import loggamma
from scipy.optimize import linprog
pi = np.pi; eta = np.concatenate([np.logspace(-6, 0, 400), np.linspace(1, 60, 800), np.logspace(np.log10(60), 4, 100)])
def A(x):                       # branch of arg Gam(x+i eta), continuous in x, for x > -1
    return loggamma(x+1j*eta).imag if x > 0 else loggamma(x+1+1j*eta).imag-np.angle(x+1j*eta)
print('(1) min over l < 40, eta of (pi-th_l)/min(1,eta) and of th_l/min(1,eta) for s = 3')
for b in (1.6, 1.8, 1.9, 1.98):
    r = []
    for d in (5, 6, 8, 12, 20, 50, 200):
        M, N = (4-b)/2, (d-2)/2; th = [A((l-1+b/2)/2+M)+A((l-1+b/2)/2+N)-A((l-1+b/2)/2)-A((l-1+b/2)/2+M+N) for l in range(40)]
        r.append('%d: %.3f/%.4f' % (d, min(((pi-t)/np.minimum(1, eta)).min() for t in th), min((t*np.maximum(1, eta)/np.minimum(1, eta)).min() for t in th)))
    print('   b = %.2f, d: (pi-th)/min(1,eta) / th*max(1,eta)/min(1,eta):  %s' % (b, '  '.join(r)))
print('(2) max over l, eta of S_l - pi (needed < 0):', ' '.join('d=%d: %.3f' % (d, max((A(l/2+1)+A(l/2+(d-2)/2)-A(l/2 if l else 1e-12)-A(l/2+d/2)).max() for l in range(20))-pi) for d in (5, 6, 10, 50, 200)))
print('(3) min over l, eta of (pi-Theta_l)/min(1,eta):', ' '.join('d=%d: %.3f (small eta, l = 0: %.3f)' % (d, min(((pi-(A((l+3)/2)+A((l+d-3)/2)-A((l-1)/2 if l != 1 else 1e-12)-A((l+d+1)/2)))/np.minimum(1, eta)).min() for l in range(40)), 2/(d-3)+2/(d-1)) for d in (5, 6, 10, 50, 200)))
def D(g):   # unknowns G, tau, x: G = 4tau-1-x; -2-x+(2+g)(4tau+1)/5+(1-g)(2tau-1) >= 0; x >= 0; 1/2 <= tau <= 5/6
    r = linprog([1, 0, 0], A_ub=[[0, -(4*(2+g)/5+2*(1-g)), 1]], b_ub=[-2+(2+g)/5-(1-g)], A_eq=[[1, -4, 1]], b_eq=[-1], bounds=[(None, None), (.5, 5/6), (0, None)]); return r.fun
def F(g):   # unknowns G, tau2, x, l: G = 4tau2-l-1-x; -1-x-l+tau2+g(2tau2+l-1)+(1-g)(2tau2-l/2-1) >= 0; l <= 1-tau2; tau = tau2-l/4 >= 1/2
    r = linprog([1, 0, 0, 0], A_ub=[[0, -3, 1, 1-g+(1-g)/2], [0, 1, 0, 1], [0, -1, 0, .25]], b_ub=[-2, 1, -.5], A_eq=[[1, -4, 1, 1]], b_eq=[-1], bounds=[(None, None), (0, 1), (0, None), (0, None)]); return r.fun
print('(4) gam: regime D, regime F, formula (17-9gam)/(9-3gam), 3/2')
for g in (.5, .6, .7, .75, .77, 7/9, .8, .9): print('   %.4f: %.6f %.6f %.6f %s' % (g, D(g), F(g), (17-9*g)/(9-3*g), '> 3/2' if (17-9*g)/(9-3*g) > 1.5+1e-12 else '<= 3/2'))
