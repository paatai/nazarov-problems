# Curated by Paata Ivanisvili
# N045K2, paper audit 1: symbolic check of identities and exponents in
# "Reflectionless measures near planes II" (alpha = k+1-s, a = s-k).
import sympy as sp

s, k, r, eta, R, Q, rho, th = sp.symbols('s k r eta R Q rho theta', positive=True)
al = k + 1 - s
a = s - k
E, H, T, P, M, c0 = sp.symbols('E H T P M c0')
ok = True

def check(name, expr):
    global ok
    v = sp.simplify(sp.expand_power_base(sp.powsimp(sp.expand(expr), force=True)))
    good = v == 0
    ok = ok and good
    print(('ok   ' if good else 'FAIL ') + name + ('' if good else '   -> ' + str(v)))

# derivatives given by (4.4), (4.5)
dE = (s - 1) / r * E + 2 * P
dH = s / r * H + 2 * T

# Phi' = 2 r^{1-s} P
check('Phi = r^{1-s}E, Phi\' = 2r^{1-s}P', (1 - s) * r**(-s) * E + r**(1 - s) * dE - 2 * r**(1 - s) * P)
# (5.5)
dlogN = 1 / r + dE / E - dH / H
RR = P - T**2 / H
check('(5.5) first equality', dlogN - (2 * P / E - 2 * T / H))
check('(5.5) second equality', (2 * P / E - 2 * T / H) - (2 * RR / E + 2 * T / (H * E) * (T - E)))
check('(5.5) third equality, E = T + c0 M', (2 * RR / E + 2 * T / (H * E) * (T - E) - (2 * RR / E - 2 * c0 * T * M / (H * E))).subs(E, T + c0 * M))
# h = r^{-s-2alpha} H, r h' = 2 (N1 - alpha) h
h = r**(-s - 2 * al) * H
check('Prop. 5.2: r h\' = 2(N_1-alpha)h', r * ((-s - 2 * al) * r**(-s - 2 * al - 1) * H + r**(-s - 2 * al) * dH) - 2 * (r * T / H - al) * h)
# W and (5.8)
W = r**(-k - al) * (E - al / r * H)
dW = (-k - al) * r**(-k - al - 1) * (E - al / r * H) + r**(-k - al) * (dE - al / r * dH + al / r**2 * H)
check('(5.8) first equality', dW - r**(-k - al) * (2 * P - 2 * al / r * E - 2 * al / r * T + 2 * al**2 / r**2 * H))
Z = 2 * r**(-k - al) * (P - 2 * al / r * T + al**2 / r**2 * H)
check('(5.8) second equality', (dW - (Z - 2 * al * c0 * r**(-k - al - 1) * M)).subs(E, T + c0 * M))
check('W = h (N - alpha)', W - h * (r * E / H - al))
check('k+alpha = s-1+2alpha', k + al - (s - 1 + 2 * al))

# scaling (4.8): U = q Ut(X/r), |y|^a dX ~ r^{s+1}, |y|^a dS ~ r^s
check('(4.8) E: s+1-2 = s-1', (a + k + 1 - 2) - (s - 1))
check('(4.8) H: a+k = s', (a + k) - s)
check('(4.8) P: a+k-2 = s-2', (a + k - 2) - (s - 2))
# defect: Z dr = r^{-2 alpha} q^2 = theta^2, d lambda = theta r^k
check('defect scales like theta^2', (-k - al) + (s - 2) + 1 + 2 * al)

# Q_sigma: second order Taylor term and equation, w = (|w|, 0, ...), point (x1, x', y)
x1, xp, y, w = sp.symbols('x1 xp y w', positive=True)
f = ((x1 - w)**2 + xp**2 + y**2)**((1 - s) / 2)
u = sp.symbols('u')
g = sp.series((1 - 2 * x1 * u + (x1**2 + xp**2 + y**2) * u**2)**((1 - s) / 2), u, 0, 3).removeO()
check('Taylor term of order 1', g.coeff(u, 1) - (s - 1) * x1)
Qs = (s - 1) / 2 * ((s + 1) * x1**2 - (x1**2 + xp**2 + y**2))
check('Taylor term of order 2 = Q_sigma', g.coeff(u, 2) - Qs)
# div(|y|^a grad Q)=0: Lap_x Q + Q_yy + a Q_y / y, x' has k-1 components
lap = sp.diff(Qs, x1, 2) + (k - 1) * sp.diff(Qs, xp, 2) + sp.diff(Qs, y, 2) + a / y * sp.diff(Qs, y)
check('div(|y|^a grad Q_sigma) = 0', lap)
# |X|^{1-s} solves the equation
rr = sp.symbols('rr', positive=True)
F = rr**((1 - s) / 2)     # function of rr = |x|^2+y^2
lapF = 4 * rr * sp.diff(F, rr, 2) + 2 * (k + 1) * sp.diff(F, rr) + a * 2 * sp.diff(F, rr)
check('div(|y|^a grad |X|^{1-s}) = 0', lapF)

# degree of lambda_* if U_* has degree beta: a+k+beta-1 = k-alpha+beta
b = sp.symbols('beta')
check('degree of lambda_*', (a + k + b - 1) - (k - al + b))

# Lemma 8.1: exponents of rho_i, Q_i, R, theta_i in beta_1, beta_2, beta_3 after
# phi(c_i) >= c (Q/R)^{-kappa}, theta^{-1} <= C rho^{-eta} Q^{2 eta}
kap = k + (al - 1) / 2
target = lambda e, x: R**e * (Q / R)**x           # times phi theta^3 rho^k
def lem8(name, th_pow, rho_pow, rest, phi_inside, e, x):
    # beta = theta^{th_pow} rho^{rho_pow} rest; write theta^{th_pow} = theta^3 theta^{-(3-th_pow)}
    j = 3 - th_pow
    val = rho**(rho_pow - j * eta) * Q**(2 * j * eta) * rest
    if not phi_inside:
        val = val * (Q / R)**kap
    left = sp.simplify(sp.log(sp.powsimp(val / (rho**k * target(e, x)), force=True)))
    left = sp.expand(sp.expand_log(left, force=True))
    cr = sp.simplify(left.coeff(sp.log(rho)))
    rest0 = sp.simplify(left - cr * sp.log(rho))
    print('%s: remaining power of rho_i = %s, rest = %s' % (name, sp.simplify(cr.subs(s, k + 1 - sp.Symbol('alpha'))), rest0))
    return rest0 == 0
ok &= lem8('beta_1', 2, k + al - 1 - eta, R**k * Q**(1 + eta - al - k), False, 1 + 3 * eta - al, kap - k + 1 - al + 3 * eta)
ok &= lem8('beta_2', 2, k + al - 1 - eta, Q**(1 + eta - al), True, 1 + 3 * eta - al, 1 + 3 * eta - al)
ok &= lem8('beta_3', 1, k + al - 1, R**k * Q**(1 - k - al), False, 1 + 4 * eta - al, kap - k + 1 - al + 4 * eta)
check('kappa-k+1-alpha+4eta = -(alpha-1)/2+4eta', kap - k + 1 - al + 4 * eta - (-(al - 1) / 2 + 4 * eta))
print('ALL OK' if ok else 'SOMETHING FAILED')
