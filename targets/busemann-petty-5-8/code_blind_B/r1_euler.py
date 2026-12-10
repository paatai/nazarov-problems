"""R1: Euler form of (BP5) for bodies of revolution in R^n, n = 2k+2.

Checks (exact, sympy):
 (a) operator identity  D_k[s^(2k-1) F] = 2 * prod_{i=1}^k (delta + i - 1/2) F,  delta = (s/2) d/ds = t d/dt (t = s^2),
     D_k = d/ds (1/(2s) d/ds)^(k-1), for a generic function F (k = 1..7);
 (b) D_k I_k = (k-1)! g for I_k(s) = int_0^s g(z) (s^2 - z^2)^(k-1) dz, g a generic polynomial of degree 6 (k = 1..6);
 (c) for the ellipsoid E_{R,Z}: (k-1)! g = 2 C' P_k(delta)[1/H] with C' = N_k Z R^(n-1),
     N_k = int_0^1 (1-x^2)^(k-1) dx = (2k-2)!!/(2k-1)!!  (k = 1..12, R, Z symbolic).
     Here 1/H = q^(-1/2), q = Z^2 + (R^2 - Z^2) t, and g = (RZ)^(2k+1) q^(-k-1/2); writing f = q^(-1/2) r(t),
     delta f = q^(-1/2) [t r' - t q' r / (2q)], so the claim is an identity of rational functions in t, checked by cancel();
 (d) C' = C / c_n with C = Z kappa_{n-1} R^(n-1) and c_n = 2|S^{n-3}|/(n-1) (k = 1..12);
 (e) the reduced equation for Radon meridians, (delta+1/2)_k [w] = (1/2)_k w^(2k+1), holds for w_beta = (1+beta s^2)^(-1/2)
     (k = 1..12, beta symbolic; same rational-function method with q = 1 + beta t), and its linearization at w = 1 has the
     indicial polynomial 2^{-k} [prod_{j<k} (nu+2j+1) - (2k+1)!!].
"""
import sympy as sp

s, t, R, Z, x, beta, nu = sp.symbols('s t R Z x beta nu', positive=True)
F = sp.Function('F')


def delta_s(expr):
    return sp.Rational(1, 2) * s * sp.diff(expr, s)


def P_k_delta_s(expr, k):
    out = expr
    for i in range(1, k + 1):
        out = delta_s(out) + (sp.Integer(i) - sp.Rational(1, 2)) * out
    return out


def D_k(expr, k):
    out = expr
    for _ in range(k - 1):
        out = sp.diff(out, s) / (2 * s)
    return sp.diff(out, s)


def N_k(k):
    return sp.integrate((1 - x ** 2) ** (k - 1), (x, 0, 1))


def sphere_area(m):  # |S^m| = 2 pi^{(m+1)/2} / Gamma((m+1)/2)
    return 2 * sp.pi ** sp.Rational(m + 1, 2) / sp.gamma(sp.Rational(m + 1, 2))


def P_k_on_qhalf(q, k):
    """Return r(t) with P_k(delta)[q^(-1/2)] = q^(-1/2) r(t), delta = t d/dt, q linear in t."""
    r = sp.Integer(1)
    dq = sp.diff(q, t)
    for i in range(1, k + 1):
        r = sp.cancel(t * sp.diff(r, t) - t * dq * r / (2 * q) + (sp.Integer(i) - sp.Rational(1, 2)) * r)
    return r


print("(a) operator identity D_k[s^(2k-1)F] = 2 P_k(delta) F", flush=True)
for k in range(1, 8):
    lhs = D_k(s ** (2 * k - 1) * F(s), k)
    rhs = 2 * P_k_delta_s(F(s), k)
    print(f"  k={k}: lhs - rhs = {sp.simplify(sp.expand(lhs - rhs))}", flush=True)

print("(b) D_k I_k = (k-1)! g for a generic polynomial g", flush=True)
z = sp.symbols('z')
cs = sp.symbols('c0:7')
g_poly = sum(cs[j] * z ** j for j in range(7))
for k in range(1, 7):
    Ik = sp.integrate(sp.expand(g_poly * (s ** 2 - z ** 2) ** (k - 1)), (z, 0, s))
    diff = sp.expand(D_k(Ik, k) - sp.factorial(k - 1) * g_poly.subs(z, s))
    print(f"  k={k}: difference = {sp.simplify(diff)}", flush=True)

print("(c) ellipsoid: (k-1)! g = 2 C' P_k(delta)[1/H],  C' = N_k Z R^(n-1)", flush=True)
for k in range(1, 13):
    n = 2 * k + 2
    q = Z ** 2 + (R ** 2 - Z ** 2) * t
    r = P_k_on_qhalf(q, k)
    Cp = N_k(k) * Z * R ** (n - 1)
    # (k-1)! (RZ)^(2k+1) q^(-k-1/2) = 2 C' q^(-1/2) r   <=>   (k-1)! (RZ)^(2k+1) = 2 C' q^k r
    diff = sp.cancel(sp.factorial(k - 1) * (R * Z) ** (2 * k + 1) - 2 * Cp * q ** k * r)
    nk_ok = sp.simplify(N_k(k) - sp.factorial2(2 * k - 2) / sp.factorial2(2 * k - 1)) == 0
    print(f"  k={k:2d} (n={n:2d}): N_k = {N_k(k)}  [= (2k-2)!!/(2k-1)!!: {nk_ok}];  identity residual = {diff}", flush=True)

print("(d) C' = C/c_n with C = Z kappa_{n-1} R^(n-1)", flush=True)
for k in range(1, 13):
    n = 2 * k + 2
    kappa = sp.pi ** sp.Rational(n - 1, 2) / sp.gamma(sp.Rational(n - 1, 2) + 1)
    c_n = 2 * sphere_area(n - 3) / (n - 1)
    print(f"  k={k:2d}: kappa_(n-1)/c_n - N_k = {sp.simplify(kappa / c_n - N_k(k))}", flush=True)

print("(e) reduced equation (delta+1/2)_k w = (1/2)_k w^(2k+1) for w_beta = (1+beta s^2)^(-1/2); indicial polynomial", flush=True)
for k in range(1, 13):
    q = 1 + beta * t
    r = P_k_on_qhalf(q, k)
    poch = sp.rf(sp.Rational(1, 2), k)
    diff = sp.cancel(q ** k * r - poch)  # (delta+1/2)_k q^(-1/2) = q^(-1/2) r  vs  poch q^(-k-1/2)
    # linearization: P_k(delta) s^nu = 2^{-k} prod (nu + 2i - 1) s^nu, since delta s^nu = (nu/2) s^nu
    indicial = sp.expand(sp.prod([sp.Rational(1, 2) * nu + sp.Integer(i) - sp.Rational(1, 2) for i in range(1, k + 1)])
                         - (2 * k + 1) * poch)
    target = sp.expand(sp.prod([nu + 2 * j + 1 for j in range(k)]) - sp.factorial2(2 * k + 1))
    print(f"  k={k:2d}: residual for w_beta = {diff};  2^k*indicial - Q_k = {sp.expand(2 ** k * indicial - target)}",
          flush=True)
