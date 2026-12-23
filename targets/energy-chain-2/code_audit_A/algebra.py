# Curated by Paata Ivanisvili
"""Exact computer algebra for constructor_A.md (Sections 4, 7, 8, 9). Written independently of code_A.
Every printed residual must be 0."""
import sympy as sp

R = sp.Rational
a, b, x, z, v, d, c, f = sp.symbols('a b x z v d c f', real=True)
u = sp.symbols('u0:9', nonnegative=True)
um = sp.symbols('um', nonnegative=True)          # u_{-1}, um^2 = f


def show(name, expr):
    print('%-58s %s' % (name, sp.simplify(sp.expand(expr))))


# 4.1
p, q0, r = sp.symbols('p q0 r')                  # u_{k-1}, u_k, u_{k+1}
rhs = p**2 - q0*r
mu = lambda s, t: R(1, 2)*s**2 + s*t
show('(4.1)', 2*q0*rhs - (2*p**2*q0 - 2*q0**2*r))
show('(4.2)', rhs - (mu(p, q0) - mu(q0, r) + R(1, 2)*(p - q0)**2))

# (F2): identity for W with finitely many nonzero deviations: u_k = c for k >= 7
U = list(u[:7]) + [c, c, c]
W = sum(R(1, 2)**k*(U[k] - c)**2 for k in range(7))
dW = sum(R(1, 2)**k*2*(U[k] - c)*((f if k == 0 else U[k-1]**2) - U[k]*U[k+1]) for k in range(7))
# the sites k >= 7 have deviation 0, so their terms (U_k - c) U_k' vanish as well
claim = 2*(U[0] - c)*(f - c**2) - sum(R(1, 2)**k*(c + U[k+1])*(U[k] - c)**2 for k in range(7))
show("(F2) W' - claim (data equal to c from site 7 on)", dW - claim)

# 7: a^2 b
show('7, Step 3', a**2*b - (a**3 + R(1, 3)*(b**3 - a**3) - R(1, 3)*(b - a)**2*(2*a + b)))
t = sp.symbols('t', positive=True)
show('L(q): maximum of q p - 2 p^{3/2} at p = q^2/9', (t*(t**2/9) - 2*(t/3)**3) - t**3/27)

# 8.1 / 8.2
low = {'S': lambda s: s, 'Sp': lambda s: sp.Integer(1), 'q': lambda s: s**2/2, 'g': lambda s: R(2, 3)*s**3 - 3*s**2 + R(7, 3)}
high = {'S': lambda s: 2 + 2*sp.log(s/2), 'Sp': lambda s: 2/s, 'q': lambda s: 4*s - 6, 'g': lambda s: -R(13, 3)}
for k in 'S', 'Sp', 'q', 'g':
    show('continuity at 2: ' + k, low[k](sp.Integer(2)) - high[k](sp.Integer(2)))


def D(A, B, s, t_):
    return A['Sp'](s)*s*t_ - B['Sp'](t_)*s**2 + A['q'](s) - B['q'](t_)


show('D, a,b <= 2', D(low, low, a, b) + (a - b)**2/2)
show('D, a,b > 2', D(high, high, a, b) + 2/b*(a - b)**2)
show('D, b <= 2 < a', D(high, low, a, b) + (a - 2)**2 + (2 - b)**2/2)
Dm = D(low, high, 2 - x, 2 + z)
show('D, a <= 2 < b (expansion)', Dm - (-2*z**2/(z + 2) - x*z*(z + 6)/(z + 2) + x**2*(z - 2)/(2*(z + 2))))
show('D, a <= 2 < b (remainder)', Dm + 2*z**2/(z + 2) + x*z + x**2/2 - x*z*(x - 4)/(z + 2))

# 8.3
Kap, Lam, e = sp.symbols('kappa Lambda e', positive=True)
Sa, Spa, Spb, qa, qb, ga, gb = sp.symbols('Sa Spa Spb qa qb ga gb', real=True)
F = Lam*((2*a**2*b - 2)*(1 - Sa) + Kap*(Spa*a*b - e*Spb*a**2) + Kap*(qa - R(3, 2)) - Kap*e*(qb - R(3, 2))) \
    + (2*a**2*b - 2 - 3*Kap*(1 - e) + ga - e*gb)
E = Spa*a*b + qa - R(3, 2)
DD = Spa*a*b - Spb*a**2 + qa - qb
show('(8.4)', F - (Lam*((2*a**2*b - 2)*(1 - Sa) + Kap*(1 - e)*E + Kap*e*DD) + 2*a**2*b - 2 - 3*Kap*(1 - e) + ga - e*gb))

# 8.4
P = (2*a**2*b - 2)*(1 - a) + (b**2 - 1)*(a*b + a**2/2 - R(3, 2))
show('8.4, P', P.subs(b, a + d) - (-R(1, 2)*(a - 1)**4 + 2*a*(a - 1)*(a + 2)*d + R(1, 2)*(7*a**2 - 3)*d**2 + a*d**3))
II = 2*a**2*b - 2 - 3*(b**2 - 1) + low['g'](a) - low['g'](b)
show('8.4, II', II - ((a - 1)**2*(2*a + 1) - (b - a)**2*(R(4, 3)*a + R(2, 3)*b)))
show('Section 3 identity', (2*a**3 - 2)*(1 - a) + (a**2 - 1)*(R(3, 2)*a**2 - R(3, 2)) + R(1, 2)*(a - 1)**4)

# 8.6 diagonal, v >= 2
v = sp.symbols('v', positive=True)
Wv = (2*v**3 - 2)*(1 - high['S'](v)) + (v**2 - 1)*(2*v + high['q'](v) - R(3, 2))
Uv = 8 - 15/v - 6/v**2 + 4/v**3 - 12*sp.log(v/2)
show("8.6, W'/v^2 = U", sp.diff(Wv, v)/v**2 - Uv)
show('8.6, W(2) + 1/2', Wv.subs(v, 2) + R(1, 2))
show('8.6, U(2) + 1/2', Uv.subs(v, 2) + R(1, 2))
show("8.6, v^4 U'", v**4*sp.diff(Uv, v) - (15*v**2 + 12*v - 12*v**3 - 12))

# 9.3 Step 1: exact form of kappa J' with boundary terms, for a window of three sites, all functions symbolic
n = 3
V = sp.symbols('V0:6', positive=True)            # sites k1-1, k1, ..., k1+n
y = sp.symbols('y0:6', real=True)                # y_k for k1 <= k <= k2+1
sig = sp.symbols('sigma', real=True)
S_, Sp_, q_, g_ = [sp.Function(s) for s in ('S', 'Sp', 'q', 'g')]
phi = [sp.Integer(1)]
for k in range(1, n + 2):
    phi.append(phi[-1]*sp.exp(-y[k]))
Hf = lambda s: Lam*Kap*(q_(s) - R(3, 2)) - 3*Kap + g_(s)
lhs = 0
for k in range(1, n + 1):
    dv = V[k-1]**2 - V[k]*V[k+1]
    lhs += phi[k]*(2*V[k]**2*V[k+1] - 2 - sig)*(1 + Lam*(1 - S_(V[k]))) - Kap*Lam*phi[k]*Sp_(V[k])*dv


def Fsym(s, t_, yy):
    ee = sp.exp(-yy)
    return Lam*((2*s**2*t_ - 2)*(1 - S_(s)) + Kap*(Sp_(s)*s*t_ - ee*Sp_(t_)*s**2) + Kap*(q_(s) - R(3, 2))
                - Kap*ee*(q_(t_) - R(3, 2))) + (2*s**2*t_ - 2 - 3*Kap*(1 - ee) + g_(s) - ee*g_(t_))


J = sum(phi[k]*(1 + Lam*(1 - S_(V[k]))) for k in range(1, n + 1))
B = -Kap*Lam*phi[1]*Sp_(V[1])*V[0]**2 + Kap*Lam*phi[n+1]*Sp_(V[n+1])*V[n]**2 - phi[1]*Hf(V[1]) + phi[n+1]*Hf(V[n+1])
res = sp.expand(lhs - (sum(phi[k]*Fsym(V[k], V[k+1], y[k+1]) for k in range(1, n + 1)) - sig*J + B))
print('%-58s %s' % ('(9.7), window of 3 sites, S, q, g arbitrary', sp.simplify(res)))

# exponents of l (Section 7, 10, 11)
al = {'h': R(4, 5), 'h1': R(9, 10), 'T': R(51, 50), 'N0': R(2, 5), 'k': R(49, 50), 'L': R(1, 25)}
al['B'] = al['k']*R(9, 20)
print('\nexponents of l (all must be < 1, those of Section 7 at most 41/50):')
print('  h                      ', al['h'])
print('  N0 T l h^-2            ', al['N0'] + al['T'] + 1 - 2*al['h'], float(al['N0'] + al['T'] + 1 - 2*al['h']))
print('  l^2 T h^-1 N0^-4       ', 2 + al['T'] - al['h'] - 4*al['N0'])
print('  T l h^-2               ', al['T'] + 1 - 2*al['h'])
print('  l^2/T                  ', 2 - al['T'])
print('  T/Lambda               ', al['T'] - al['L'])
print('  Lambda B^-3 l T        ', al['L'] - 3*al['B'] + 1 + al['T'], float(al['L'] - 3*al['B'] + 1 + al['T']))
print('  kappa (times log)      ', al['k'])
print('  Lambda h1              ', al['L'] + al['h1'])
print('  Lambda B^-3 l^2        ', al['L'] - 3*al['B'] + 2, float(al['L'] - 3*al['B'] + 2))
print('  Lambda <= kappa^(1/2)? ', al['L'] <= al['k']/2, ' T > l?', al['T'] > 1, ' h < h1 < 1?', al['h'] < al['h1'] < 1)
