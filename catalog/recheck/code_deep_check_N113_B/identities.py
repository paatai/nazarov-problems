# Curated by Paata Ivanisvili
"""Exact symbolic checks (sympy) of identities that were re-derived by hand."""
import sympy as sp
from math import comb, factorial
r, s, t, x, z, n, q, a = sp.symbols('r s t x z n q a', positive=True)
R = sp.Rational
def zero(e, msg): assert sp.simplify(sp.expand(sp.together(e))) == 0, msg; print("ok:", msg)

# Lemma 5.2: (Y+D-2)^2 - 4(1-W) = U (r+1)(r-1)^2 [ (r+1) sum (n+1-i) r^i + n+2 + 1/(r+1) ],  Y=r^{n+2}, D=r^{n+1}, U=r^n, W=U+n(U-Y)/2
for m in range(3, 9):
    Y, D, U = r**(m+2), r**(m+1), r**m; W = U+R(m, 2)*(U-Y)
    assert sp.expand((Y+D-2)**2-4*(1-W) - U*((r+1)**2*(r-1)**2*sum((m+1-i)*r**i for i in range(m+1)) + (m+2)*(r+1)*(r-1)**2 + (r-1)**2)) == 0
    assert sp.expand((Y-D)**2 - U*r**(m+2)*(r-1)**2) == 0
print("ok: expansion in the proof of Lemma 5.2, n = 3..8 (and for all n by hand)")
# Section 7: polynomial pieces;  T = 1+n(s-1), D_n = s^n - T
T = 1+n*(s-1); zero(T*(s**2-1)-2*(s-1) - (s-1)**2*(1+n*(1+s)), "T_n(s)(s^2-1)-2(s-1) = (s-1)^2(1+n(1+s))")
# Funk multipliers: j eta_{j-1} = -(n+j-2) eta_{j+1}; fractions p_i
for j in (3, 5, 7, 9):
    e = [sp.Integer(1)]
    for i in range(0, j+1, 2): e.append(-R(1)*(i+1)/(n+i-1)*e[-1])
    eta = {2*k: v for k, v in enumerate(e)}; zero(j*eta[j-1]+(n+j-2)*eta[j+1], "equal coefficients for output degree %d" % j)
i = sp.symbols('i', positive=True); lam = i*(n+i-2)
zero((i+1)**2*(n+i-2)/(n+2*i-2) + (n+i-3)**2*i/(n+2*i-2) - (1+lam), "upper + lower energy = 1+lambda_i (p_i)")
# cosine transform multipliers from (Delta+n-1)C=(n-1)R
c = {0: sp.Integer(1)}; eta = {0: sp.Integer(1)}
for j in range(0, 10, 2):
    eta[j+2] = -sp.Integer(j+1)/(n+j-1)*eta[j]; c[j+2] = -sp.Integer(j-1)/(n+j+1)*c[j]
    assert sp.simplify((n-1-(j+2)*(n+j))*c[j+2]-(n-1)*eta[j+2]) == 0
print("ok: cosine multipliers c_j; c_4 = -1/((n+1)(n+3)), c_6 =", sp.factor(c[6]))
# kernel of n(1-Delta)R^2
k = (1-t**2)**R(-1, 2); lap = (1-t**2)*sp.diff(k, t, 2)-(n-1)*t*sp.diff(k, t)
zero(sp.simplify((k-lap)*(1-t**2)**R(3, 2)) - (n-4)*t**2, "k - Delta k = (n-4) t^2 (1-t^2)^{-3/2} for k = (1-t^2)^{-1/2}")
ser = sp.series(t*(1-t**2)**R(-3, 2), t, 0, 14).removeO()
assert all(ser.coeff(t, j-1) == R(j*comb(j, j//2), 2**j) for j in range(2, 14, 2)); print("ok: t(1-t^2)^{-3/2} = sum j C(j,j/2) 2^{-j} t^{j-1}")
# F_t'' in Lemma 9.3 (m = n-1)
m = sp.symbols('m', positive=True); th = sp.symbols('theta', positive=True)
F = (1-th+th/x**2)**(-m/2); g = sp.simplify(sp.diff(F, x, 2)/F*((1-th)*x**2+th)**2*x**2/(m*th)); zero(g - ((m-1)*th-3*(1-th)*x**2), "sign of F_t'': (m-1)t-3(1-t)x^2")
# remainder of 1/R about Q = R^2 = 1; Omega'' etc.
zero((1/r-1+(r**2-1)/2)/(r**2-1)**2 - (r+2)/(2*r*(1+r)**2), "remainder coefficient (R+2)/(2R(1+R)^2)")
# radial replacement
B4 = n*(n+2)*(n+3)/(n+1); zero(8*n/B4 - 8*(n+1)/((n+2)*(n+3)), "L_0"); zero((8*n-(B4-n**2))/B4 - (4*n+2)/((n+2)*(n+3)), "D_0")
xi = (n+3)*(n+4)/((n+1)*(n+2))-1; zero((n+1)*xi - (4+2/(n+2)), "(n+1) xi = 4+2/(n+2)")
# frak C_4
l4 = 4*(n+2); e4 = 3/((n-1)*(n+1)); N4 = (1+2/n)*(1+4/n)*(1+6/n); zero(l4**2*e4**2*n**2/24*N4 - 6*(1+2/n)**2*N4/(1-1/n**2)**2, "C_4")
# heat exponents: (1 - lambda_j/n) + mu_i
j = sp.symbols('j'); zero(1-j*(n+j-2)/n + i+2*i*(i-1)/n - (i+1-j+(2*i*(i-1)-j*(j-2))/n), "exponent in (10.5)")
# convolution of exponentials with equally spaced rates
v, tau, mu, de = sp.symbols('v tau mu delta', positive=True); f = sp.exp(-mu*tau)
for h in (1, 2, 3):
    f = sp.integrate(sp.expand(sp.exp(-(mu+h*de)*(tau-v))*f.subs(tau, v)), (v, 0, tau)); assert sp.simplify(f-sp.exp(-mu*tau)*((1-sp.exp(-de*tau))/de)**h/factorial(h)) == 0
print("ok: convolution formula in Lemma 10.1")
# plateau moments, n = 3..6
for N in (3, 4, 5, 6):
    for J in (1, 2, 4):
        val = sp.integrate(x**J, (x, 0, 1-z)) + sp.integrate(sp.expand((1-z+N*z*q)**J*(1-q)**(N-1)*N*z), (q, 0, 1))
        pj = (1-z)**(J+1)/(J+1)+sum(R(factorial(J)*factorial(N)*N**k_, factorial(J-k_)*factorial(N+k_))*(1-z)**(J-k_)*z**(k_+1) for k_ in range(J+1))
        assert sp.expand(val-pj) == 0
print("ok: moments p_j(z) of the plateau density, n = 3..6")
# parity lemma algebra: k - h(1-a0 k) = 2 a0 k^2/(1+a0 k), h = k/(1+a0 k); sup of sqrt(8 b q) - (1+h/b) q
k_, a0, b1, h_ = sp.symbols('k a0 b1 h', positive=True); hh = k_/(1+a0*k_)
zero(k_-hh*(1-a0*k_)-2*a0*k_**2/(1+a0*k_), "parity lemma, left side"); y = sp.symbols('y', positive=True)
y0 = sp.solve(sp.diff(sp.sqrt(8*b1)*y-(1+h_/b1)*y**2, y), y)[0]; zero((sp.sqrt(8*b1)*y-(1+h_/b1)*y**2).subs(y, y0)-2*b1**2/(b1+h_), "parity lemma, maximization")
# maximal radial excess
p = sp.symbols('p', positive=True); r2 = p**2*(2*j+1)/(2*j-1)
zero(sp.diff((r**2-p**2)*r**(-2*j-1), r)*r**(2*j+2) - ((2*j+1)*p**2-(2*j-1)*r**2), "critical point of F_{j,p}")
print("all identities verified")
