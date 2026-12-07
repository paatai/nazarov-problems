"""Hostile audit of Proposition C (constructor_A.md section 4): the auxiliary function B_1.

Test function: Psi(s) = k0 * (b + log(1/s))^(1+sig) on (0,1], k0 = b^(-sig)/sig, b > 1 + sig.
Then Psi is decreasing, s*Psi(s) is increasing (since b > 1 + sig), and int_0^1 ds/(s Psi(s)) = 1, with
G(x) := int_0^x ds/(s Psi(s)) = (b/(b + log(1/x)))^sig  for 0 < x <= 1.

 1. Constructor / paper section 8 form: B_1 = C0*N - N*G(N/A), A in (0,1]. For N/A > 1 the integral needs Psi on
    (1, N/A]; any decreasing extension has Psi <= Psi(1) there, so G(x) >= 1 + log(x)/Psi(1) for x >= 1, and
    B_1(N,A) <= N*(C0 - 1 - log(N/A)/Psi(1)) -> -infinity as A -> 0: the bound 0 <= B_1 fails for every C0.
 2. Repaired form (the function T of arXiv:1202.2406, used there with first argument M+1, M in [0,1]):
    B_1(N,A) = 2N - N*G(N/(A+1)) on [0,1]x[0,1]: check N <= B_1 <= 2N, (B_1)'_A >= N/(4 Psi(N)), Hessian <= 0.
"""
import numpy as np
import sympy as sp

sig, b = sp.Rational(1, 2), sp.Integer(2)
k0 = b ** (-sig) / sig
N, A, s = sp.symbols('N A s', positive=True)
Psi = k0 * (b + sp.log(1 / s)) ** (1 + sig)

# sanity: G(x) closed form and normalisation
x = sp.symbols('x', positive=True)
y = sp.symbols('y', nonnegative=True)
G = (b / (b + sp.log(1 / x))) ** sig
dG = sp.diff(G, x) - 1 / (x * Psi.subs(s, x))
dGy = sp.simplify(sp.powsimp(sp.expand_log(dG.subs(x, sp.exp(-y)), force=True), force=True))
print('G\'(x) - 1/(x Psi(x)) with x = exp(-y), y >= 0, simplifies to', dGy, '; G(1) =', G.subs(x, 1),
      '; numeric at x = 0.9, 0.3, 1e-6:', [float(dG.subs(x, v)) for v in (sp.Rational(9, 10), sp.Rational(3, 10), sp.Rational(1, 10**6))])
print('d/ds (s Psi(s)) at s=1, 0.5, 1e-3, 1e-12 :',
      [float(sp.diff(s * Psi, s).subs(s, v)) for v in (1, sp.Rational(1, 2), sp.Rational(1, 1000), sp.Rational(1, 10**12))])

# 1. the A in (0,1] form with the most favourable (constant) decreasing extension of Psi beyond 1
Psi1 = float(Psi.subs(s, 1))
def G_ext(xv):
    return float(G.subs(x, xv)) if xv <= 1 else 1.0 + np.log(xv) / Psi1
for C0 in (2.0, 10.0):
    Ncrit = 1.0
    Athr = Ncrit * np.exp(-(C0 - 1) * Psi1)
    Atest = Athr / 10
    val = C0 * Ncrit - Ncrit * G_ext(Ncrit / Atest)
    print(f'section-8 form, C0={C0}: B_1(N=1, A={Atest:.3e}) = {val:.4f} < 0 : {val < 0}  (threshold A < {Athr:.3e})')

# 2. repaired form
B1 = 2 * N - N * G.subs(x, N / (A + 1))
B1_A = sp.diff(B1, A)
H = sp.hessian(B1, (N, A))
fB1 = sp.lambdify((N, A), B1, 'numpy')
fB1A = sp.lambdify((N, A), B1_A, 'numpy')
fPsi = sp.lambdify(s, Psi, 'numpy')
fH = sp.lambdify((N, A), H, 'numpy')
Ns = np.concatenate([np.logspace(-12, -1, 40), np.linspace(0.1, 1.0, 46)])
As = np.linspace(0.0, 1.0, 41)
ok_bounds, ok_der, worst_eig, worst_ratio = True, True, -np.inf, np.inf
for n_ in Ns:
    for a_ in As:
        v = fB1(n_, a_)
        ok_bounds &= (n_ - 1e-15 <= v <= 2 * n_ + 1e-15)
        d = fB1A(n_, a_)
        lb = n_ / (4 * fPsi(n_))
        worst_ratio = min(worst_ratio, d / lb)
        ok_der &= (d >= lb * (1 - 1e-12))
        Hm = np.array(fH(n_, a_), dtype=float)
        ev = np.linalg.eigvalsh(Hm)
        scale = max(1.0, np.abs(Hm).max())
        worst_eig = max(worst_eig, ev.max() / scale)
print(f'repaired B_1: N <= B_1 <= 2N on grid: {ok_bounds}; (B_1)\'_A >= N/(4 Psi(N)): {ok_der} '
      f'(min ratio {worst_ratio:.4f}); max eigenvalue of Hessian / scale = {worst_eig:.2e} (<= 0 up to rounding)')
