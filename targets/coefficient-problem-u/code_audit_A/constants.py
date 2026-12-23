# Curated by Paata Ivanisvili
# Independent check of the constants (4.1)-(4.4) and of every numerical inequality in Steps 1, 2 and 4 of constructor_A.md.
# Part A: identities in beta and i, by computer algebra.  Part B: the inequalities as inequalities between monomials in b=beta<=1.
# Part C: all inequalities in exact rational arithmetic for i <= 60 and a range of beta.
import sympy as sp
from fractions import Fraction as Fr

b, i = sp.symbols('beta i', positive=True)
kap = lambda n: b**2/(32*n**2)
eta = lambda n: b/(100*n)
rho1 = 3200/b**3
rho = lambda n: 2**(1-n)*rho1
M = 1 + b**2*rho1/8
delta = lambda n: kap(n+1)*eta(n+1)**2*rho(n+1)**2/(2*M)
ok = []
def chk(name, cond):
    ok.append(bool(cond)); print(('ok   ' if cond else 'FAIL ')+name)

print('Curated by Paata Ivanisvili')
print('--- A. identities')
n = sp.symbols('n', positive=True, integer=True)
chk('sum kappa_i = beta^2 pi^2/192', sp.simplify(sp.summation(kap(n), (n, 1, sp.oo)) - b**2*sp.pi**2/192) == 0)
chk('pi^2/192 < 1/16', sp.pi**2/192 < sp.Rational(1, 16))
chk('kappa_1 eta_1 rho_1 = 1', sp.simplify(kap(1)*eta(1)*rho1 - 1) == 0)
chk('M = 1 + 400/beta', sp.simplify(M - 1 - 400/b) == 0)
chk('delta_i/rho_i = kappa_{i+1} eta_{i+1}^2 rho_i/(8M)', sp.simplify(delta(i)/rho(i) - kap(i+1)*eta(i+1)**2*rho(i)/(8*M)) == 0)
chk('kappa_{i+1} eta_{i+1}^2 rho_1/(beta^2 rho_1) = eta_{i+1}^2/(32(i+1)^2)', sp.simplify(kap(i+1)*eta(i+1)**2/b**2 - eta(i+1)**2/(32*(i+1)**2)) == 0)
chk('rho_i/delta_i = 800 M (i+1)^4 2^(i-1)/beta', sp.simplify(rho(i)/delta(i) - 800*M*(i+1)**4*2**(i-1)/b) == 0)
chk('16 sum eta_i^2 = 16 (beta^2/10^4) pi^2/6', sp.simplify(16*sp.summation(eta(n)**2, (n, 1, sp.oo)) - 16*b**2/10**4*sp.pi**2/6) == 0)
chk('16 pi^2/(6*10^4) < 1/4', 16*sp.pi**2/60000 < sp.Rational(1, 4))
chk('beta rho_1/8 = 400/beta^2 >= 1', sp.simplify(b*rho1/8 - 400/b**2) == 0)
chk('2 rho_1 * beta^2/16 = beta^2 rho_1/8 (so the Lipschitz constant in (4.6) is <= M)', sp.simplify(2*rho1*b**2/16 - b**2*rho1/8) == 0)
chk('Step 1 (delta): 2 M delta_i = kappa_{i+1} eta_{i+1}^2 rho_{i+1}^2', sp.simplify(2*M*delta(i) - kap(i+1)*eta(i+1)**2*rho(i+1)**2) == 0)
s, a, x = sp.symbols('s a x', positive=True)
chk('Lemma 3(b): with s=4a/beta, 2a(s beta/2 - x) - s^2 beta^2/8 = 2a(a - x)', sp.simplify((2*a*(s*b/2 - x) - s**2*b**2/8).subs(s, 4*a/b) - 2*a*(a - x)) == 0)

print('--- B/C. inequalities, exact rational arithmetic, i = 1..60, beta in a grid')
worst = {}
def upd(k, v):
    worst[k] = max(worst.get(k, Fr(0)), v)
for bb in [Fr(1), Fr(9, 10), Fr(1, 2), Fr(1, 5), Fr(1, 20), Fr(1, 1000), Fr(1, 10**6)]:
    K = lambda n: bb**2/(32*n*n)
    E = lambda n: bb/(100*n)
    R1 = 3200/bb**3
    R = lambda n: R1/2**(n-1)
    MM = 1 + bb**2*R1/8
    D = lambda n: K(n+1)*E(n+1)**2*R(n+1)**2/(2*MM)
    for n_ in range(1, 61):
        upd('(4.2) delta_i <= eta_i rho_i/100', D(n_)/(E(n_)*R(n_)/100))
        upd('(4.2) delta_i <= rho_i/2', D(n_)/(R(n_)/2))
        upd('(4.3) rho_i/delta_i <= 320800 beta^-2 2^(i-1) (i+1)^4', R(n_)/D(n_)/(320800/bb**2*2**(n_-1)*(n_+1)**4))
        upd('(alpha) eta rho + delta <= 2 eta rho', (E(n_)*R(n_)+D(n_))/(2*E(n_)*R(n_)))
        upd('(alpha) sum_{l<=i} 2 eta_l rho_l <= rho_1/25', sum(2*E(l)*R(l) for l in range(1, n_+1))/(R1/25))
        upd('(alpha) rho_{i+1} + delta_i + rho_1/25 <= rho_1', (R(n_+1)+D(n_)+R1/25)/R1)
        upd('(alpha) eta_i rho_i + rho_1/25 <= rho_1', (E(n_)*R(n_)+R1/25)/R1)
        upd('Step 2: 16 sum_{l<i} eta_l^2 + 4 eta_i^2 <= beta^2/4', (16*sum(E(l)**2 for l in range(1, n_))+4*E(n_)**2)/(bb**2/4))
        tail = sum(2*E(l)*R(l) for l in range(n_+1, n_+80)) + 2*E(n_+80)*2*R(n_+80)
        upd('Step 4: delta_i + sum_{l>i} 2 eta_l rho_l <= (beta rho_i/16)/2', (D(n_)+tail)/(bb*R(n_)/32))
        upd('penalties: sum_{l<=i} kappa_l <= beta^2/16', sum(K(l) for l in range(1, n_+1))/(bb**2/16))
for k, v in worst.items():
    chk('%-66s max of left/right = %.6f' % (k, float(v)), v <= 1)
print('all checks passed:', all(ok), ' number of checks:', len(ok))
