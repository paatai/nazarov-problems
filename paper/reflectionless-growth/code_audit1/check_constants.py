"""Paper audit 1: symbolic/numeric checks of the constant arithmetic in main.tex (evidence only)."""
import numpy as np
import sympy as sp

s, k, lam_k, I, r1, r2, muC, Lam, D, rho = sp.symbols('s k lambda_k I rho_1 rho_2 mu_C Lambda D rho', positive=True)

ok = []

# Theorem B: (2 rho1)^{1-s} muC^2 <= s 2^{s+2} I rho1^2 muC  =>  muC <= s 2^{2s+1} rho1^{s+1} I ; c4 = s(s+1)2^{2s+1}
bound_B = sp.simplify(s * 2**(s + 2) * I * r1**2 * (2 * r1)**(s - 1))
ok.append(('Thm B', sp.simplify(bound_B / (s * 2**(2*s + 1) * r1**(s + 1) * I)) == 1))

# Theorem C: (k-s-1)(2/3)^{s+1} I <= s(s+1)2^{s+2} lam_k^{-1} (I/rho2) rho1^3 muC  =>  lam_k <= c5 (rho1/rho2) rho1^2 muC
lamk_bound = s*(s+1)*2**(s+2)*(I/r2)*r1**3*muC / ((k-s-1)*sp.Rational(2, 3)**(s+1)*I)
c5 = s*(s+1)*2**(s+2)*sp.Rational(3, 2)**(s+1)/(k-s-1)
ok.append(('Thm C', sp.simplify(lamk_bound / (c5*(r1/r2)*r1**2*muC)) == 1))

# Remark 5.1: sqrt(lam_k) <= sqrt(k) s(s+1)2^{s+2}(3/2)^{s+1}/(k-s-1) (rho1^2/rho2) muC^{1/2}  => lam_k <= k c5^2 (rho1/rho2)^2 rho1^2 muC
sq = sp.sqrt(k)*s*(s+1)*2**(s+2)*(I/r2)*r1**2*sp.sqrt(muC) / ((k-s-1)*sp.Rational(2, 3)**(s+1)*I)
ok.append(('Rem 5.1', sp.simplify(sq**2 / (k*c5**2*(r1/r2)**2*r1**2*muC)) == 1))

# Prop 7.1: s 2^{s+3} * I(p,rho2/2) with I <= 2(s+1) S/rho2  ->  s(s+1)2^{s+4}
ok.append(('(7.3)', sp.simplify(s*2**(s+3)*2*(s+1) / (s*(s+1)*2**(s+4))) == 1))

# Cor 7.6: divide s(s+1)2^{s+4} rho^2 (289/288) mu1 S'/rho2 by (3/4) 2^{-s} rho mu1
c76 = s*(s+1)*2**(s+4)*sp.Rational(289, 288) / (sp.Rational(3, 4)*2**(-s))
ok.append(('Cor 7.6', sp.simplify(c76 / (sp.Rational(289, 108)*s*(s+1)*2**(2*s+3))) == 1))
# Cor 7.6 hypothesis: X <= 2 s Lam rho2 * (2^{1-s}/(36 s)) (rho/rho2)(D/Lam) mu1 = (2^{1-s}/18) rho D mu1 ; 9/4 of it = (1/4)2^{-s} rho D mu1
X76 = 2*s*Lam*r2*(2**(1-s)/(36*s))*(rho/r2)*(D/Lam)
ok.append(('Cor 7.6 X', sp.simplify(sp.Rational(9, 4)*X76 / (sp.Rational(1, 4)*2**(-s)*rho*D)) == 1))

# Cor 7.7: divide s(s+1)2^{s+4}(19/18) by 2^{-s-1}
c77 = s*(s+1)*2**(s+4)*sp.Rational(19, 18) / 2**(-s-1)
ok.append(('Cor 7.7', sp.simplify(c77 / (sp.Rational(19, 18)*s*(s+1)*2**(2*s+5))) == 1))

# c7 dominates both
for sv in np.linspace(1, 20, 400):
    c7 = sv*(sv+1)*2**(2*sv+6)
    assert (289/108)*sv*(sv+1)*2**(2*sv+3) <= c7 and (19/18)*sv*(sv+1)*2**(2*sv+5) <= c7
ok.append(('c7 dominates', True))

# Cor 7.9: kappa = s Lam/D + 2, threshold 2^{1-s}/(18(kappa+1)) = 2^{-s}/(9(s Lam/D + 3))
kappa = s*Lam/D + 2
ok.append(('Cor 7.9 threshold', sp.simplify(2**(1-s)/(18*(kappa+1)) - 2**(-s)/(9*(s*Lam/D+3))) == 0))

# Remark 7.10(a): (2^{1-s}/(36 s))(1/8)(D/Lam) <= 2^{-s}D/(9(s+3)Lam) for s >= 1
for sv in np.linspace(1, 50, 1000):
    assert (2**(1-sv)/(36*sv))/8 <= 2**(-sv)/(9*(sv+3))
ok.append(('Rem 7.10(a)', True))

# Remark 7.4 for s = 2, rho = 1: lower bound X >= (3/2)^{-1} * 2 * pi^2 * 3 * rho2/4 = pi^2 rho2 ; Monte Carlo X/rho2 = 69.0 at rho2 = 16
s2 = 2
lb = (1.5)**(1-s2)*s2*np.pi**2*(2**s2-1)/4
ok.append(('Rem 7.4 (s=2) lower bound %.3f*rho2 <= MC 69.0*rho2' % lb, lb <= 69.0))

# (K2): sup over |h|=1 of |D^2K(w)[h,h]| equals s(s+1)|w|^{-s-2}
rng = np.random.default_rng(0)
worst = 0.0
for _ in range(2000):
    d = int(rng.integers(2, 7)); sv = float(rng.uniform(1, d))
    w = rng.normal(size=d); h = rng.normal(size=d); h /= np.linalg.norm(h)
    nw = np.linalg.norm(w)
    vec = -(sv+1)*nw**(-sv-3)*(2*(w@h)*h + w - (sv+3)*(w@h)**2*w/nw**2)
    worst = max(worst, np.linalg.norm(vec)/(sv*(sv+1)*nw**(-sv-2)))
ok.append(('(K2) ratio max %.6f <= 1' % worst, worst <= 1 + 1e-12))

# Example 6.1: Theta^l - Theta^{l-1} >= (2/3) Theta^l for Theta >= 3
ok.append(('Ex 6.1', all(1 - 1/T >= 2/3 for T in np.linspace(3, 100, 200))))

# Theorem E: a0 = log(1+eta)/log(lambda/2) <= 1/2 for eta in (0,1], lambda >= 8
ok.append(('Thm E a0<=1/2', max(np.log(1+e)/np.log(l/2) for e in np.linspace(1e-6, 1, 50) for l in np.linspace(8, 100, 50)) <= 0.5 + 1e-15))

for name, res in ok:
    print(('PASS ' if res else 'FAIL ') + name)
