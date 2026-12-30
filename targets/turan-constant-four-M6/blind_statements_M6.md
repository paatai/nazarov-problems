Curated by Paata Ivanisvili

# Blind statements N129-M6 (setting and claims only; level 1)

Prove or refute each of them from this file alone. C, C_1 are absolute constants (find some value; do not optimize).

## Setting and notation

I is a bounded interval, E in I Lebesgue measurable, |E| > 0, delta = |E|/|I|. A sum with k different frequencies and nu terms: q(x) = sum_{j=1}^k P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j != 0 complex
polynomials, nu = sum_j(1+deg P_j); spread S = max mu_j - min mu_j. For a list Lambda of n real numbers (repetitions allowed) H_Lambda is the span of x^re^{i lambda x}, 0 <= r < multiplicity of lambda in Lambda.
Delta(x) = prod_{i<j}(x_j-x_i). C, C_1, C_2 are absolute constants.

## Claims

**Theorem M6 (subsets of a progression with a large step).** Let D > 0, c_0 real, m_1 < ... < m_n ARBITRARY integers, p(x) = sum_{j=1}^n a_j e^{i(c_0+Dm_j)x}, I a bounded interval, E in I measurable, |E| > 0.
(a) If D|I| >= 2.8, then sup_R|p| <= (4|I|/|E|)^{n-1} exp((1/|E|) int_E log|p|dx); if D|I| >= pi, 4 may be replaced by 4e^{-0.11}.
(b) For s_0 > 0, delta_0 in (0,1) there are kappa_* > 0, n_0: n >= n_0, Lambda a list of n real numbers with spread <= s_0n/|I|, all but at most kappa_*n elements of Lambda different elements of a progression c_0+DZ, D|I| >= pi,
|E| >= delta_0|I|, q in H_Lambda imply sup_I|q| <= e^{-n/20}(4|I|/|E|)^{n-1}sup_E|q|.
(c) If D|I| = 2 pi, then sup_R|p| <= (2|I|/|E|)^{n-1} exp((1/|E|) int_E log|p|dx).

**Theorem M7 (adding frequencies).** Lambda = Lambda_1 u Lambda_2 (lists), n = |Lambda|, m = |Lambda_2| >= 1, S = spread of Lambda, |I| = 1, delta = |E|, 0 < eta < 1, 0 < rho <= 1/4, G >= 1, and sup_I|g| <= G sup_F|g| for all g in H_{Lambda_1}
and measurable F in E, |F| >= (1-eta)delta. Then for q in H_Lambda: sup_I|q| <= (m+1)G( e(S/(2m)+1/rho) )^m exp(C_1(S+n)rho log(e/rho)/(eta delta)) sup_E|q|.

## Black boxes that may be used

1. For n real frequencies (repetitions allowed) and intervals J in I: sup_I|p| <= (4|I|/|J|)^{n-1} sup_J|p|.
2. Nazarov 1993, Theorem 1.5: sup_I|p| <= (316|I|/|E|)^{n-1} sup_E|p| for measurable E in I, n real frequencies, repetitions allowed.
3. Polya: |{x in R: prod_{s=1}^d|x-t_s| <= c^d}| <= 4*2^{-1/d} c for real t_s.
