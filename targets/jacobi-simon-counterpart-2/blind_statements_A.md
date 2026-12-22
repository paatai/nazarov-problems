Curated by Paata Ivanisvili

# Statements only (target `jacobi-simon-counterpart-2`, problem N149): the Killip-Simon functional with polynomial weight

Prove or refute each claim from this file alone. No proof is given here. (Version of 22 December 2026: Theorems 4 and 5, marked (+), were added to the first version of 21 December; the other claims are unchanged.)

## Setting
- J is a bounded half-line Jacobi matrix: J e_0 = q_0 e_0 + p_1 e_1, J e_n = p_n e_{n-1} + q_n e_n + p_{n+1} e_{n+1} (n >= 1), p_n > 0, q_n real; sigma is the spectral measure of e_0. J_0 is the free matrix (p = 1, q = 0), with spectrum [-2,2].
- JJ = the class of J with spectrum [-2,2] u X, X a discrete set of real numbers outside [-2,2] whose only possible accumulation points are 2 and -2. (If p_n -> 1 and q_n -> 0, then J is in JJ.)
- x = dj: x_{2n} = 2(p_n - 1) (n >= 1), x_{2n+1} = q_n (n >= 0), x_j = 0 for j <= 0. (S x)_j = x_{j+1}.
- A is a real polynomial, A >= 0 on R, A not 0. a(phi) = A(2 cos phi) = |b(e^{i phi})|^2 with a real polynomial b (Fejer-Riesz). **Condition (r2)**: b(S) x is in l^2(Z).
- [NPVY] = F. Nazarov, F. Peherstorfer, A. Volberg, P. Yuditskii, *On generalized sum rules for Jacobi matrices*, Int. Math. Res. Not. 2005, no. 3, 155-186; arXiv:math/0311469. As there, for J in JJ
  Lambda_A(J) = sum_{x in X} F_A(x) + (1/2pi) int_{-2}^{2} log( sqrt(4-x^2) / (2 pi sigma'_ac(x)) ) A(x) sqrt(4-x^2) dx in (-oo, +oo], F_A(x) = | int_{+-2}^{x} A(t) sqrt(t^2-4) dt | (lower limit 2 for x > 2 and -2 for x < -2).
- mu(t) >= 0 is the multiplicity of the real number t as a zero of A (0 if it is not a zero; it is always even); mu_+ = mu(2), mu_- = mu(-2), mu_0 = mu(0).
- D p_n = p_{n+1} - p_n, D q_n = q_{n+1} - q_n.

## Claims

**Theorem 1 (all weights, differences in l^2).** Let A be as above and let J in JJ satisfy: (D p_n) and (D q_n) are in l^2. Then Lambda_A(J) < oo if and only if
sum_n |2(p_n - 1) + q_n|^{mu_+ + 2} < oo and sum_n |2(p_n - 1) - q_n|^{mu_- + 2} < oo.

**Corollary 1 (zeros at 2 and -2 only).** Let A(x) = (4 - x^2)^{2k}, k >= 1, and let J in JJ satisfy D p, D q in l^2. Then Lambda_A(J) < oo if and only if p_n - 1 and q_n are in l^{2k+2}.

**Theorem 2 (no exponent works for some weights with zeros at 0, 2, -2).** Suppose A(0) = A(2) = A(-2) = 0 and mu_0 is different from min(mu_+, mu_-); for example A(x) = x^4 (4-x^2)^2. Then for no r in [1, oo) is the statement
"for all J in JJ: Lambda_A(J) < oo if and only if (r2) holds and dj is in l^r" true.
More precisely, for matrices J in JJ with q = 0: (a) if the equivalence holds for some r, then r = min(mu_+,mu_-) + 2; (b) if the equivalence holds for some r, then r = mu_0 + 2.

**Theorem 3 (a class with an interior zero of multiplicity 4).** Let A(x) = x^4. Let J in JJ have q_n = 0 for all n and spectrum exactly [-2,2] (no point outside). If (r2) holds and dj is in l^6, then Lambda_A(J) < oo.
(For q = 0 and A = x^4, (r2) says p_n + 2 p_{n+1} + p_{n+2} - 4 in l^2.)

**Theorem 4 (+) (coefficients of bounded variation modulo a period).** Let N >= 1, x_l = 2 cos(pi l/N) (0 <= l <= N), and let J satisfy p_n -> 1, q_n -> 0 and sum_n ( |p_{n+N} - p_n| + |q_{n+N} - q_n| ) < oo. For k >= 0 let J_k be the two-sided N-periodic
Jacobi matrix whose coefficients p_j, q_j with kN < j <= (k+1)N are those of J. Then for large k the spectrum of J_k is an interval [E_-(k), E_+(k)] without N-1 open, possibly empty, intervals (a_l(k), b_l(k)), 1 <= l <= N-1, a_l(k) <= b_l(k), with E_+(k) -> 2,
E_-(k) -> -2, a_l(k), b_l(k) -> x_l. Put g_l(k) = b_l(k) - a_l(k), d_l(k) = distance from x_l to [a_l(k), b_l(k)]. For every weight A: Lambda_A(J) < oo if and only if
sum over large k of { |E_+(k) - 2|^{mu(2)+2} + |E_-(k) + 2|^{mu(-2)+2} + sum_{l=1}^{N-1} g_l(k)^2 (g_l(k) + d_l(k))^{mu(x_l)} } < oo (with 0^0 = 1).

**Theorem 5 (+) (when can an exponent exist?).** Let N >= 1 and suppose that A vanishes at all points x_l = 2 cos(pi l/N), 0 <= l <= N.
(a) If the multiplicities mu(x_0), ..., mu(x_N) are not all equal, then for no r in [1, oo) is the statement "for all J in JJ: Lambda_A(J) < oo if and only if (r2) holds and dj is in l^r" true.
(b) If they are all equal to mu, then for every J as in Theorem 4 (with this N) condition (r2) holds, and Lambda_A(J) < oo if and only if dj is in l^{mu+2}.

## Published results that may be used as black boxes
- [NPVY], Theorem 1.4 (sum rule and convergence criterion), formula (10) with the remark after (11), and Corollary 2.3 (semicontinuity), numbering of the arXiv version.
- S. A. Denisov, *On Rakhmanov's theorem for Jacobi matrices*, Proc. Amer. Math. Soc. 132 (2004), 847-852: if the essential spectrum is [-2,2] and sigma'_ac > 0 almost everywhere on [-2,2], then p_n -> 1 and q_n -> 0.
- Orthogonal polynomials on the unit circle (OPUC): Verblunsky coefficients, the Szego map and the Geronimus relations (B. Simon, *Orthogonal Polynomials on the Unit Circle*, AMS Colloquium Publ. 54, 2005, Sect. 13.1).
- M. Lukic, *On higher-order Szego theorems with a single critical point of arbitrary order*, Constr. Approx. 44 (2016), 283-296, arXiv:1310.6712, Theorem 1.1.
- J. Breuer, B. Simon, O. Zeitouni, *Large deviations and the Lukic conjecture*, Duke Math. J. 167 (2018), 2857-2902, arXiv:1703.00653, Theorem 9.1.
- Elementary Floquet theory of periodic Jacobi matrices (discriminant, density of states, Lyapunov exponent).

## What is NOT claimed
- The sufficiency part of Corollary 1 is known (S. Kupin, J. Funct. Anal. 227 (2005), 1-29, Theorem 3 and Corollary 4, under an additional condition).
- No characterization of Lambda_A(J) < oo for an interior zero of multiplicity >= 4 is claimed outside the classes of Theorems 3 and 4, and in Theorem 3 only one implication is claimed.
- Theorems 2 and 5 concern the literal form "(r2) and dj in l^r" only.

## What to deliver
For each theorem: VALID (with your own complete proof), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). Order of priority: 1, 4, 2, 5, 3. Numerics are evidence only.
