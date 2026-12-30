Curated by Paata Ivanisvili

# Blind statements A (setting and claims only)

29 December 2026. This file contains the setting and the claims, without any information on the proof.

## Setting

- For t in R put e(t) = exp(2 pi i t). The Fourier transform of a finite Borel measure mu on R is mu^(xi) = int e(xi x) d mu(x).
- A *Pisot number* is a real algebraic integer > 1, not in Z, all of whose other conjugates have modulus < 1. A *Salem number* is a real algebraic integer > 1 all of whose other conjugates have modulus <= 1, at least one of them having modulus 1.
- For real numbers beta, gamma > 2 put s_beta = log 2 / log beta and s_gamma = log 2 / log gamma. Let omega_1, omega_2, ..., omega'_1, omega'_2, ... be independent random variables with Pr(omega_j = 0) = Pr(omega_j = 1) = Pr(omega'_j = 0) = Pr(omega'_j = 1) = 1/2, and

  X = sum_{j >= 1} omega_j beta^{-j},   Y = sum_{j >= 1} omega'_j gamma^{-j}.

  For real lambda != 0 let nu_lambda be the law of X + lambda Y.
- For 0 < a < 1/2 let C_a = { (1-a) sum_{j >= 0} w_j a^j : w_j in {0,1} } (the central Cantor set of ratio a), let mu_a be the law of (1-a) sum_{j >= 0} w_j a^j for independent fair bits w_j, and let d_a = log 2 / log(1/a). For lambda != 0 put S_lambda(x) = lambda x, so mu_a * (mu_b o S_lambda^{-1}) is the law of x + lambda y for independent x, y with the laws mu_a, mu_b. Leb is Lebesgue measure on R.

## Claims

**Theorem 1.** Let beta, gamma > 2 be real algebraic numbers such that log beta / log gamma is irrational and s_beta + s_gamma > 1. Let lambda != 0 be real, and assume that at least one of the following two conditions holds:

- (Alg) lambda is algebraic;
- (NP) at least one of the two numbers beta, gamma is neither a rational integer nor a Pisot number nor a Salem number.

Then there is a number p_* < 2, depending only on beta and gamma, such that int_R |nu_lambda^(xi)|^{p_*} d xi < infinity. Consequently nu_lambda is absolutely continuous with respect to Lebesgue measure, and its density belongs to L^t(R) for every t with 1 <= t <= p_*/(p_* - 1), where p_*/(p_* - 1) > 2.

**Corollary 2.** Let 0 < a, b < 1/2 be algebraic numbers such that log b / log a is irrational and d_a + d_b > 1.

(a) For every real algebraic number lambda != 0, in particular for lambda = 1, the measure mu_a * (mu_b o S_lambda^{-1}) is absolutely continuous with a density in L^t(R) for some t > 2, and Leb(C_a + lambda C_b) > 0.

(b) If at least one of the numbers 1/a, 1/b is neither a rational integer nor a Pisot number nor a Salem number (for example, if 1/a or 1/b is not an algebraic integer), then the conclusion of (a) holds for every real number lambda != 0.

*Remark on the hypotheses.* The numbers beta, gamma (respectively 1/a, 1/b) need not be algebraic integers and need not have the same degree or generate the same field; for example (1/a, 1/b) = (5/2, 5), (7/3, 9), (2 + sqrt 3, 3), (sqrt 10, 3) are allowed. No condition on the thickness of C_a and C_b is assumed.
