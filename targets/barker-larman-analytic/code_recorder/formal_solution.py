# Curated by Paata Ivanisvili
# Test by the recorder (evidence only): Lemma 2 of the blind reconstruction = Lemma 11.2 of version 2 of the paper.
# Exact recursion with rational coefficients for e(t) = N cos^2(b)(tan(b + t/N) - tan b), k = kappa = tan(b)/N as a symbol: X_1, ..., X_5 are trigonometric
# polynomials, vanish at 0 and pi, are invariant under theta -> pi - theta; then the order of E[T_V] - (eps^2/2) sin 2 theta in eps, by numerical integration of the flow.
import sympy as sp, numpy as np
k, n, z, x = sp.symbols('k n z x')                                   # z = e^{i theta}, n = 1/N^2
M = 5
# Taylor coefficients of e: with T = tan b = k N and s = t/N, tan(b+s)-tan b = (1+T^2) tan s/(1-T tan s); e(t) = N tan s/(1 - T tan s)
ts = sp.series(sp.tan(x), x, 0, M+3).removeO(); e = []                # e(t) = sum e_j t^j, expressed through k and n = 1/N^2
N = sp.symbols('N'); ex = sp.series(N*sp.tan(x/N)/(1-k*N*sp.tan(x/N)), x, 0, M+3).removeO()
e = [sp.simplify(sp.expand(ex).coeff(x, j)).subs(N, 1/sp.sqrt(n)) for j in range(M+3)]; e = [sp.expand(sp.simplify(c)) for c in e]
D = lambda f: sp.expand(sp.I*z*sp.diff(f, z))
def mul(A, B, L):                                                    # product of power series in eps (lists), coefficients Laurent polynomials in z
    C = [0]*(L+1)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            if i+j <= L and a != 0 and b != 0: C[i+j] += a*b
    return [sp.expand(c) for c in C]
def flow(V, L, sgn):                                                 # exp(sgn V d/dtheta) applied to theta, minus theta
    W = [sgn*c for c in V]+[0]*(L+1-len(V)); out = list(W); term = list(W); f = 1
    for j in range(2, L+1):
        term = mul(W, [D(c) if c != 0 else 0 for c in term], L); f *= j; out = [sp.expand(o+t/f) for o, t in zip(out, term)]
    return out
def comp(A, L):                                                      # e(A)
    out = [0]*(L+1); P = [1]+[0]*L
    for j in range(1, L+1):
        P = mul(P, A, L); out = [sp.expand(o+e[j]*q) for o, q in zip(out, P)]
    return out
sin = (z-1/z)/(2*sp.I); V = [0, sp.expand(sin)]
for m in range(1, M):
    L = m+2; a = comp(flow(V, L, 1), L); b = comp([-c for c in flow(V, L, -1)], L); Phi = sp.expand(a[L]-b[L])
    if m == 1: assert sp.expand(a[2]-b[2]-(z**2-z**-2)/(4*sp.I)) == 0
    psi = 0; c0 = Phi.coeff(z, 0); assert sp.simplify(c0) == 0        # mean value zero
    for t in sp.Add.make_args(Phi):
        c, p = t.as_coeff_exponent(z); psi += c*z**p/(sp.I*p) if p != 0 else 0
    psi = sp.expand(psi-psi.subs(z, 1)); X = sp.expand(sp.cancel(sp.together(-psi/sin)))
    den = sp.denom(sp.together(X)); assert sp.expand(sp.simplify(X.subs(z, 1))) == 0 and sp.expand(sp.simplify(X.subs(z, -1))) == 0
    assert sp.expand(sp.simplify(X-X.subs(z, -1/z))) == 0            # theta -> pi - theta is z -> -1/z
    V.append(X); print('X_%d: trigonometric polynomial of degree %d, vanishes at 0 and pi, invariant under theta -> pi - theta' % (m+1, max(abs(t.as_coeff_exponent(z)[1]) for t in sp.Add.make_args(X))))
assert sp.simplify(sp.expand(V[2]+sp.Rational(2, 3)*k*sin**2)) == 0; print('X_2 = -(2 kappa/3) sin^2 theta: exact')
from scipy.integrate import solve_ivp
for Nn, p in ((4, 1), (6, 1), (8, 3)):
    b = np.pi*p/Nn; kk = np.tan(b)/Nn; sub = {k: sp.Float(kk, 30), n: sp.Rational(1, Nn**2)}
    Xs = [sp.lambdify(z, V[m].subs(sub), 'numpy') for m in range(1, M+1)]; ef = lambda t: Nn*np.cos(b)**2*(np.tan(b+t/Nn)-np.tan(b)); th = np.linspace(0.1, 6.2, 41)
    for Mm in (1, 2, 3, 4):
        r = []
        for eps in (0.4, 0.2, 0.1):
            f = lambda s, y: sum(eps**(m+1)*np.real(Xs[m](np.exp(1j*y))) for m in range(Mm))
            tp = solve_ivp(f, (0, 1), th, rtol=1e-13, atol=1e-15, method='DOP853').y[:, -1]; tm = solve_ivp(f, (0, -1), th, rtol=1e-13, atol=1e-15, method='DOP853').y[:, -1]
            r.append(np.max(np.abs(ef(tp-th)-ef(th-tm)-eps**2/2*np.sin(2*th))))
        print('(%d,%d) M=%d: remainder %.1e %.1e %.1e for eps = 0.4, 0.2, 0.1; order %.2f, %.2f (expected %d)' % (Nn, p, Mm, *r, np.log2(r[0]/r[1]), np.log2(r[1]/r[2]), Mm+2))
