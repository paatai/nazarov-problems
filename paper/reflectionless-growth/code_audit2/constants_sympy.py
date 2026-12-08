"""Paper audit 2: symbolic check of the constant arithmetic in Theorems B, C, Proposition 7.1 and Corollaries 7.6-7.9.
Each block re-derives the paper's constant from the inequalities written in its proof and compares."""
import sympy as sp

s, rho1, rho2, I, mu, lam, k, rho, D, Lam, mu1, kap, Sp = sp.symbols(
    's rho1 rho2 I mu lam k rho D Lambda mu1 kappa Sp', positive=True)

# Theorem B: (2 rho1)^(1-s) mu^2 <= 2 * s 2^(s+1) I rho1^2 mu  =>  mu <= s 2^(2s+1) rho1^(s+1) I
muB = sp.solve(sp.Eq((2 * rho1) ** (1 - s) * mu ** 2, 2 * s * 2 ** (s + 1) * I * rho1 ** 2 * mu), mu)[0]
print("Thm B: mu_max / (s 2^(2s+1) rho1^(s+1) I) =", sp.simplify(sp.powsimp(muB / (s * 2 ** (2 * s + 1) * rho1 ** (s + 1) * I), force=True)))
print("       c4 = s(s+1)2^(2s+1); c4(1) =", (s * (s + 1) * 2 ** (2 * s + 1)).subs(s, 1))

# Theorem C: (k-s-1)(2/3)^(s+1) I <= lam^-1 * s(s+1)2^(s+1) (I/rho2) * 2 rho1^3 mu
lamC = s * (s + 1) * 2 ** (s + 1) * (I / rho2) * 2 * rho1 ** 3 * mu / ((k - s - 1) * sp.Rational(2, 3) ** (s + 1) * I)
c5 = s * (s + 1) * 2 ** (s + 2) * sp.Rational(3, 2) ** (s + 1) / (k - s - 1)
print("Thm C: lam_max / (c5 (rho1/rho2) rho1^2 mu) =", sp.simplify(lamC / (c5 * rho1 / rho2 * rho1 ** 2 * mu)))
# Taylor step: (1/2) s(s+1) (|x-p|/2)^(-s-2) -> coefficient of |x-p|^(-s-2)
print("       Taylor coefficient (1/2)s(s+1)2^(s+2) / (s(s+1)2^(s+1)) =",
      sp.simplify(sp.Rational(1, 2) * s * (s + 1) * 2 ** (s + 2) / (s * (s + 1) * 2 ** (s + 1))))
# Remark 5.1: (k-s-1)(2/3)^(s+1) I <= sqrt(k) lam^(-1/2) s(s+1)2^(s+2)(I/rho2) rho1^2 mu^(1/2)
lam51 = (sp.sqrt(k) * s * (s + 1) * 2 ** (s + 2) * rho1 ** 2 * sp.sqrt(mu) / (rho2 * (k - s - 1) * sp.Rational(2, 3) ** (s + 1))) ** 2
print("Rem 5.1: lam_max / (k c5^2 (rho1/rho2)^2 rho1^2 mu) =", sp.simplify(lam51 / (k * c5 ** 2 * (rho1 / rho2) ** 2 * rho1 ** 2 * mu)))

# Proposition 7.1, far term: s 2^(s+1) * 4 rho^2 mu(2rho) * I(p,rho2/2), I <= 2(s+1) S'/rho2
print("Prop 7.1: s 2^(s+1)*4*2(s+1) / (s(s+1)2^(s+4)) =", sp.simplify(s * 2 ** (s + 1) * 4 * 2 * (s + 1) / (s * (s + 1) * 2 ** (s + 4))))
# Remark 7.4 lower bound for s = 2 equals pi^2 rho^2 rho2 (used in the numerics)
w = sp.pi  # omega_2
print("Rem 7.4 (s=2): (3/2)^(1-s) s omega^2 (2^s-1)/4 =", sp.simplify((sp.Rational(3, 2) ** (1 - 2) * 2 * w ** 2 * 3 / 4)))

# Corollary 7.6
lhs = 2 ** (-s) * rho * D * mu1
X = 2 * s * Lam * rho2 * (2 ** (1 - s) / (36 * s)) * (rho / rho2) * (D / Lam) * mu1
print("Cor 7.6: (9/4)X / (2^-s rho D mu1) =", sp.simplify(sp.Rational(9, 4) * X / lhs))
Dmax = sp.Rational(4, 3) * 2 ** s * s * (s + 1) * 2 ** (s + 4) * sp.Rational(289, 288) * Sp / rho2 * rho
print("        D_max / ((289/108) s(s+1) 2^(2s+3)(rho/rho2) S') =",
      sp.simplify(sp.powsimp(Dmax / (sp.Rational(289, 108) * s * (s + 1) * 2 ** (2 * s + 3) * rho / rho2 * Sp), force=True)),
      "; 289/108*2^3 <= 2^6:", sp.Rational(289, 108) * 8 <= 64)
# Corollary 7.7
X7 = 2 * kap * rho * D * 2 ** (1 - s) * mu1 / (18 * (kap + 1))
print("Cor 7.7: (9/4)X / (2^-s rho D mu1) = ", sp.simplify(sp.Rational(9, 4) * X7 / lhs), "(<= 1/2)")
Dmax7 = 2 ** (s + 1) * s * (s + 1) * 2 ** (s + 4) * sp.Rational(19, 18) * rho / rho2 * Sp
print("        D_max / ((19/18) s(s+1)2^(2s+5)(rho/rho2)S') =",
      sp.simplify(sp.powsimp(Dmax7 / (sp.Rational(19, 18) * s * (s + 1) * 2 ** (2 * s + 5) * rho / rho2 * Sp), force=True)))
# Corollary 7.9: threshold of 7.7 with kappa = s Lambda/D + 2
eta0 = 2 ** (-s) / (9 * (s * Lam / D + 3))
print("Cor 7.9: 2^(1-s)/(18(kappa+1)) - eta0 at kappa = s Lam/D + 2:",
      sp.simplify(2 ** (1 - s) / (18 * (s * Lam / D + 2 + 1)) - eta0))
# Remark 7.10(a): Cor 7.6 threshold (with rho/rho2 <= 1/8) <= lower bound of eta0
print("Rem 7.10(a): 144 s - 9(s+3) at s = 1:", (144 * s - 9 * (s + 3)).subs(s, 1), "(increasing in s)")
# Theorem E: a0 <= log 2 / log 4
print("Thm E: log(2)/log(4) =", sp.nsimplify(sp.log(2) / sp.log(4)))
