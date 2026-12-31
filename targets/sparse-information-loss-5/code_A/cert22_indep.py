# Curated by Paata Ivanisvili
# Independent check of Lemma 4 of constructor_A4.md: the coefficients A, B, E, b_1, h_P, h_rho are obtained by symbolic differentiation of
# Phi(P,rho), Psi(P,rho), h(P,rho) themselves (formulas (3.3)), not by the rules (4.1); then smallest eigenvalues of M_1, M_2 on a grid with 4001 points.
import sympy as sp, numpy as np
P, r = sp.symbols('P rho', positive=True); R = sp.sqrt(P**2+r**2); c = P/R; H = sp.Rational(1, 2)
Phi = R**H*(1000+38*c+340*c**2-164*c**3); Psi = R**(-3*H)*(237+215*c-847*c**2+543*c**3); h = R**(-H)*c*(382+269*c-360*c**2)
d = sp.diff
f = {'y': d(Phi, P), 'A': d(Phi, P, 2)+d(Phi, r, 2), 'B': d(Phi, P, 2)+d(Phi, r)/r, 'E': d(Phi, P, r)+r*d(Psi, P), 'b1': 2*Psi+r*d(Psi, r), 'hP': d(h, P), 'hr': d(h, r), 'h': h}
g = {k: sp.lambdify((P, r), v, 'numpy') for k, v in f.items()}
th = np.linspace(1e-7, np.pi/2-1e-7, 4001); C = np.cos(th); S = np.sin(th); v = {k: g[k](C, S)*np.ones_like(C) for k in g}        # R = 1
et = 382+269*C-360*C**2; mu = 188-232*C+122*C**2; nu = 178-373*C+196*C**2; L = v['y']-v['h']-4*C*mu-2*C*nu
def M1(x):     # x = (T, d11, d22, p1)
    T, a, b, p = x; k = -T-a-b
    return et*p*p/2-k*(T*v['hP']+p*v['hr'])+v['A']*(p*p-a*T)-v['B']*b*T-v['E']*p*b-v['b1']*a*b+mu*k*(k-T)+nu*k*a
def M2(x): p, q = x; return et*p*p/2+v['B']*p*p+v['E']*p*q+v['b1']*q*q
def mat(M, n):
    I = np.eye(n); D = [M(I[i]) for i in range(n)]; A = np.zeros((len(C), n, n))
    for i in range(n):
        for j in range(n): A[:, i, j] = D[i] if i == j else (M(I[i]+I[j])-D[i]-D[j])/2
    return np.linalg.eigvalsh(A)[:, 0]
e1, e2 = mat(M1, 4), mat(M2, 2)
print('minimum over the grid: L %.4f, eta_1 %.2f, mu %.2f, nu %.4f, smallest eigenvalue of M_1 %.4f (at c = %.3f), of M_2 %.3f' % (L.min(), et.min(), mu.min(), nu.min(), e1.min(), C[e1.argmin()], e2.min()))
