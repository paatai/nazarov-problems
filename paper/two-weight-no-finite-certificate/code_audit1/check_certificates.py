# Curated by Paata Ivanisvili
# Paper "finitely many auxiliary operators do not help" (N017): own checks of audit 1. Evidence only.
import numpy as np, sympy as sp
rng = np.random.default_rng(2)
# 1. Lemma 2.2 on a system for which non-polynomial annihilators exist: all R_jR_k in R^3, q_x(G) = E(x):cof G, E = sym(DX), G = D^2 g (symbol omega omega^T).
#    For m'(phi) the matrix is G' = tau omega^T + omega tau^T, and A_phi is the integral over x_3 of q_x(G') with Pi = {x_3 = 0}.
x1, x2, x3, ph = sp.symbols('x1 x2 x3 phi', real=True); x = sp.Matrix([x1, x2, x3])
X = sp.erf(x3)*sp.Matrix([1 - 3*x3 - 2*x2, 2*x1 - x3, 2 + x2 + 3*x1])                    # erf(x3) times a rigid motion: E decays in x3
X += sp.exp(-x3**2)*sp.Matrix([x1*x2, x2**2 + x3, x3*sp.sin(x1)*sp.cos(x2)])            # so N is integrable over the lines orthogonal to Pi, as in the theorem
E = (X.jacobian(x) + X.jacobian(x).T)/2; om = sp.Matrix([sp.cos(ph), sp.sin(ph), 0]); tau = om.diff(ph); G = tau*om.T + om*tau.T
cof = G.adjugate(); q = sp.simplify(sum(E[a, b]*cof[a, b] for a in range(3) for b in range(3))); A = sp.simplify(sp.integrate(sp.expand(q), (x3, -sp.oo, sp.oo)))
print('1. largest entry of |E| at x = (1,2,6): %.1e (decay in x3)' % max(abs(float(v)) for v in E.subs({x1: 1, x2: 2, x3: 6}).evalf()))
print('1. q_x(G\') =', q, '\n   A_phi(x\') =', A, '(a polynomial in x\' for every phi, although N is not one)')
G0 = om*om.T; print('   q_x(omega omega^T) =', sp.simplify(sum(E[a, b]*G0.adjugate()[a, b] for a in range(3) for b in range(3))), '(this is B(mu,mu) = 0)')

# 2. Sharpness of n - 2: the form -E:N_2(G), E = 1 - a e e^T (|x| = 1), on symmetric G with trace 0 is >= c|G|^2 exactly for -n < a < n - 2.
def lam(n, a):
    e = np.zeros(n); e[0] = 1; S = [];
    for j in range(n):
        for k in range(j, n): B = np.zeros((n, n)); B[j, k] = B[k, j] = 1 if j == k else 2**-.5; S.append(B)
    S = np.array(S); T = np.array([np.trace(B) for B in S]); P = np.linalg.svd(T[None])[2][1:]; S0 = np.tensordot(P, S, 1)
    Em = np.eye(n) - a*np.outer(e, e)
    f = lambda G: -np.trace(Em @ (.5*(np.trace(G)**2 - (G*G).sum())*np.eye(n) - np.trace(G)*G + G @ G))
    d = len(S0); Q = np.array([[(f(S0[i] + S0[j]) - f(S0[i]) - f(S0[j]))/2 for j in range(d)] for i in range(d)]); return np.linalg.eigvalsh(Q)[0]
for n in (3, 4, 5): print('2. n = %d: smallest eigenvalue for a = -n+.1, -1, 0, n-2.1, n-1.9:' % n, ['%.3f' % lam(n, a) for a in (-n + .1, -1, 0, n - 2.1, n - 1.9)])

# 3. Theorem 1.5: dimension of the span of Q(omega) = [[1, Re m],[Re m, |m|^2]]; 3 is Case 1, 2 is Case 2 (vertical line) or the excluded circle.
w = rng.normal(size=(400, 3)); w /= np.linalg.norm(w, axis=1)[:, None]
syms = {'R_1': -1j*w[:, 0], '3 + R_1': 3 - 1j*w[:, 0], 'R_1R_2': -w[:, 0]*w[:, 1] + 0j, 'R_1 + R_2^2': -1j*w[:, 0] - w[:, 1]**2, 'exp(i omega_1) (circle)': np.exp(1j*w[:, 0])}
for k, m in syms.items(): print('3. %-24s rank of the span: %d' % (k, np.linalg.matrix_rank(np.array([np.ones(400), m.real, abs(m)**2]).T, tol=1e-9)))

# 4. Lemma 3.1 (equidistribution): d = 2, T = R_1, two frequencies, Phi(x,z) = c(x) phi(z) with c only measurable (indicator of a disc sector), chi Gaussian.
phi = lambda s, t: np.abs(s)**.7*np.sign(t) + s*s*t - np.abs(t)**1.5
N = 1500; g = (np.arange(N) + .5)/N*8 - 4; Xg, Yg = np.meshgrid(g, g, indexing='ij'); c = ((Xg > .3*Yg) & (Xg**2 + Yg**2 < 6)).astype(float); chi = np.exp(-(Xg**2 + Yg**2)/2)
om_ = np.array([[1., 0.], [.6, .8]]); rho = np.array([1., np.sqrt(2)]); s = np.array([1., .7])
th = 2*np.pi*(np.arange(96) + .5)/96; T1, T2 = np.meshgrid(th, th, indexing='ij'); rr = np.linspace(0, 1, 60)
z1 = s[0]*np.cos(T1) + s[1]*np.cos(T2); z2 = s[0]*om_[0, 0]*np.sin(T1) + s[1]*om_[1, 0]*np.sin(T2)          # Re(-i omega_1 e^{i theta}) = omega_1 sin(theta)
Psi = np.array([phi(r*z1, r*z2).mean() for r in rr]); lim = (c*np.interp(chi, rr, Psi)).mean()*64
for l in (5, 20, 60):
    a1, a2 = l*rho[0]*(om_[0, 0]*Xg + om_[0, 1]*Yg), l*rho[1]*(om_[1, 0]*Xg + om_[1, 1]*Yg)
    val = (c*phi(chi*(s[0]*np.cos(a1) + s[1]*np.cos(a2)), chi*(s[0]*om_[0, 0]*np.sin(a1) + s[1]*om_[1, 0]*np.sin(a2)))).mean()*64
    print('4. lambda = %2d: integral %.4f, limit by averaging over the angles %.4f' % (l, val, lim))
