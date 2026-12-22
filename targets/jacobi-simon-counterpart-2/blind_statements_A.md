Curated by Paata Ivanisvili

# Statements only (target `jacobi-simon-counterpart-2`, problem N149): the Killip-Simon functional with polynomial weight

Prove or refute each claim from this file alone. No proof is given here.

## Setting
- J is a bounded half-line Jacobi matrix: J e_0 = q_0 e_0 + p_1 e_1, J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1} (n >= 1), p_n > 0, q_n real; sigma is the spectral measure of e_0. J_0 is the free matrix (p = 1, q = 0), with spectrum [-2,2].
- 𝒥 = the class of J with spectrum [-2,2] u X, X a discrete set of real numbers outside [-2,2] whose only possible accumulation points are 2 and -2.
- x = dj: x_{2n} = 2(p_n - 1) (n >= 1), x_{2n+1} = q_n (n >= 0), x_j = 0 for j <= 0. (S x)_j = x_{j+1}.
- A is a real polynomial, A >= 0 on R, A not 0. a(phi) = A(2 cos phi) = |b(e^{i phi})|^2 with a real polynomial b (Fejer-Riesz). **Condition (r2)**: b(S) x is in l^2(Z).
- [NPVY] = F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, Int. Math. Res. Not. 2005, no. 3, 155-186; arXiv:math/0311469. As there, for J in 𝒥
  Lambda_A(J) = sum_{x in X} F_A(x) + (1/2pi) int_{-2}^{2} log( sqrt(4-x^2) / (2 pi sigma'_ac(x)) ) A(x) sqrt(4-x^2) dx in (-oo, +oo], F_A(x) = | int_{+-2}^{x} A(t) sqrt(t^2-4) dt | (lower limit 2 for x > 2 and -2 for x < -2).
- mu_+ , mu_- , mu_0 >= 0 are the multiplicities of 2, -2, 0 as zeros of A (0 if it is not a zero). Real zeros of A have even multiplicity.
- D p_n = p_{n+1} - p_n, D q_n = q_{n+1} - q_n.

## Claims

**Theorem 1 (all weights, differences in l^2).** Let A be as above and let J in 𝒥 satisfy: (D p_n) and (D q_n) are in l^2. Then Lambda_A(J) < oo if and only if
sum_n |2(p_n - 1) + q_n|^{mu_+ + 2} < oo and sum_n |2(p_n - 1) - q_n|^{mu_- + 2} < oo.

**Corollary 1 (zeros at 2 and -2 only).** Let A(x) = (4 - x^2)^{2k}, k >= 1, and let J in 𝒥 satisfy D p, D q in l^2. Then Lambda_A(J) < oo if and only if p_n - 1 and q_n are in l^{2k+2}.

**Theorem 2 (no exponent works for some weights with zeros at 0, 2, -2).** Suppose A(0) = A(2) = A(-2) = 0 and mu_0 is different from min(mu_+, mu_-); for example A(x) = x^4 (4-x^2)^2. Then for no r in [1, oo) is the statement
"for all J in 𝒥: Lambda_A(J) < oo if and only if (r2) holds and dj is in l^r" true.
More precisely, for matrices J in 𝒥 with q = 0: (a) if the equivalence holds for some r, then r = min(mu_+,mu_-) + 2; (b) if the equivalence holds for some r, then r = mu_0 + 2.

**Theorem 3 (a class with an interior zero of multiplicity 4).** Let A(x) = x^4. Let J in 𝒥 have q_n = 0 for all n and spectrum exactly [-2,2] (no point outside). If (r2) holds and dj is in l^6, then Lambda_A(J) < oo.
(For q = 0 and A = x^4, (r2) says p_n + 2 p_{n+1} + p_{n+2} - 4 in l^2.)

## Published results that may be used as black boxes
- [NPVY], Theorem 1.4 (sum rule and convergence criterion) and Corollary 2.3 (semicontinuity), numbering of the arXiv version.
- S. A. Denisov, *On Rakhmanov's theorem for Jacobi matrices*, Proc. Amer. Math. Soc. 132 (2004), 847-852: if the essential spectrum is [-2,2] and sigma'_ac > 0 almost everywhere on [-2,2], then p_n -> 1 and q_n -> 0.
- Orthogonal polynomials on the unit circle (OPUC): Verblunsky coefficients, the Szego map and the Geronimus relations (B. Simon, *Orthogonal Polynomials on the Unit Circle*, AMS Colloquium Publ. 54, 2005, Sect. 13.1).
- M. Lukic, *On higher-order Szego theorems with a single critical point of arbitrary order*, Constr. Approx. 44 (2016), 283-296, arXiv:1310.6712, Theorem 1.1.
- J. Breuer, B. Simon, O. Zeitouni, *Large deviations and the Lukic conjecture*, Duke Math. J. 167 (2018), 2857-2902, arXiv:1703.00653, Theorem 9.1.

## What is NOT claimed
- The sufficiency part of Corollary 1 is known (S. Kupin, J. Funct. Anal. 227 (2005), 1-29, Theorem 3 and Corollary 4).
- No characterization of Lambda_A(J) < oo for an interior zero of multiplicity >= 4 is claimed without the restrictions of Theorem 3, and in Theorem 3 only one implication is claimed.
- Theorem 2 concerns the literal form "(r2) and dj in l^r" only.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Order of priority: 1, 2, 3. Numerics are evidence only.
