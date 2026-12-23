Curated by Paata Ivanisvili

# Blind statements E (level 1): a linear lower bound for the variance of the number of nodal components

Written 22 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- S² is the unit sphere in ℝ³, P_n the Legendre polynomial of degree n with P_n(1) = 1, J₀ the Bessel function of order 0.
- f_n is the random spherical harmonic of degree n: the centred Gaussian random function on S² with 𝔼 f_n(x)f_n(y) = P_n(x·y). N(f_n) is the number of connected components of {f_n = 0}. (Almost surely 0 is a regular value of f_n, and N(f_n) is finite.)
- F is the random plane wave: the centred stationary Gaussian random function on ℝ² with 𝔼 F(x)F(y) = J₀(|x−y|). N(R;F) is the number of connected components of {F = 0} that are contained in the open disc {|x| < R}.

## 2. Claims

**Theorem G.** There are c > 0 and n₀ such that Var N(f_n) ≥ c n for all n ≥ n₀. The same holds for the number of nodal domains (the connected components of S² ∖ {f_n = 0}).

**Theorem G′.** There are c > 0 and R₀ such that Var N(R;F) ≥ c R for all R ≥ R₀.

## 3. Published results that may be used as black boxes

1. Standard facts on Gaussian measures: conditional laws, Cameron–Martin formula, support theorem, equivalence of Gaussian measures, Hermite expansion.
2. The Kac–Rice formulas for the first and second moments of the number of critical points, also with marks, and Bulinskaya's lemma.
3. Bounds and asymptotics for Legendre polynomials and Bessel functions; interior elliptic estimates for Δu = −u; the Faber–Krahn inequality; Courant's nodal domain theorem.

None of these has to be used.

## 4. Not claimed

- Any lower bound of larger order than n (or R). (The conjectured order of Var N(f_n) is n^{2+o(1)}.)
- Values of c, n₀, R₀; upper bounds; limit theorems; other Gaussian ensembles; levels other than 0.
