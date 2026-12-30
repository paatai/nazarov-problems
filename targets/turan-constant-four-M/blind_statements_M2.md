Curated by Paata Ivanisvili

# Blind statements, target turan-constant-four-M (N129, line M)

Statements only. Prove or refute each of them from this file alone.

## Setting and notation

I is a bounded interval, E in I Lebesgue measurable, |E| > 0, delta = |E|/|I|. A sum with k different frequencies and nu terms: q(x) = sum_{j=1}^k P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j != 0 complex
polynomials, nu = sum_j(1+deg P_j); spread S = max mu_j - min mu_j. For a list Lambda of n real numbers (repetitions allowed) H_Lambda is the span of x^re^{i lambda x}, 0 <= r < multiplicity of lambda in Lambda.
Delta(x) = prod_{i<j}(x_j-x_i). C, C_1, C_2 are absolute constants.

## Claims

**Theorem W.** Let mu_1..mu_k be different real numbers, P_j != 0 complex polynomials, V = span{P_j(z)e^{i mu_jz}}, d = sum deg P_j. The Wronskian of a basis of V is c e^{i(mu_1+..+mu_k)z}prod_{s=1}^d(z-t_s), c != 0,
t_s in C. If f_1..f_k is a basis of V with c = 1, then for all real x_1..x_k
  |det(f_i(x_j))_{i,j}| <= |Delta(x)|/(0!1!...(k-1)!) * prod_{s=1}^d max_l|x_l-t_s|.

**Lemma J.** In the same situation let k >= 2, a != b real, beta = b-a, m_s = max(|a-t_s|,|b-t_s|), L = 2 max|mu_j| + 2 sum_s 1/m_s + (k-1)/|beta|, 0 <= l <= k-1, and let D_l be the determinant with the rows
(f_1^{(j)}(a),..,f_k^{(j)}(a)), j = 0..k-1, the row j = l being replaced by (f_1(b),..,f_k(b)). Then l!(k-1-l)!|D_l| <= |beta|^{k-1}L^{k-1-l}prod_s m_s.

**Lemma C.** For b in I, t_1..t_d in C, d >= 1, A > 0: |{a in I: prod_s max(1,|b-t_s|/|a-t_s|) > A^d}| <= 4*2^{-1/d}|I|/A.

**Theorem M1.** |I| = 1, q with k >= 2 different frequencies, nu terms, spread S; 0 < eta < 1, 0 < rho <= 1/4:
  sup_I|q| <= (4/((1-eta)delta))^{nu-k} exp( C_1(S+nu)rho log(e/rho)/(eta delta) ) ( e(S+4nu)/((k-1)rho) )^{k-1} sup_E|q|.

**Theorem M2.** Let Lambda be a list of n real numbers with at most k different elements, 1 <= k <= n/16, and spread at most sn/|I|. Then for q in H_Lambda
  sup_I|q| <= (4|I|/|E|)^{n-1} exp{ 3 sqrt(kn) + 3k log(C_2(s+4)n/(k delta)) } sup_E|q|.

**Theorem M3.** For k, delta_0, eps there is n_0 such that for n >= n_0, every list of n real numbers with at most k different elements (no condition on the spread), |E| >= delta_0|I| and q in H_Lambda:
sup_I|q| <= (4|I|/|E|)^{n-1}e^{eps n}sup_E|q|.

**Theorem M4.** Given s_0, delta_0, eps there is kappa_0 > 0, and for every K there are kappa_1 > 0, n_0 such that for n >= n_0: if Lambda has n elements, spread <= s_0n/|I|, and K intervals of length <= kappa_1n/|I|
contain all but at most kappa_0n elements of Lambda, and |E| >= delta_0|I|, then sup_I|q| <= (4|I|/|E|)^{n-1}e^{eps n}sup_E|q| for q in H_Lambda.

**Lemma R (room).** For every delta_0 in (0,1) there is c_0 in (0,1/5) such that for every bounded interval I, b in I, t_1..t_d in C, d >= 1, 1 <= A <= 4/delta_0:
|{a in I: prod_s max(1,|b-t_s|/|a-t_s|) > A^d}| <= (1-c_0) 4|I|/A.

**Theorem M5.** For all s_0 > 0 and delta_0 in (0,1) there are kappa_* > 0, c > 0, n_0 such that for n >= n_0, every list of n real numbers with spread <= s_0n/|I| and at most kappa_*n different elements, |E| >= delta_0|I|
and q in H_Lambda: sup_I|q| <= e^{-cn}(4|I|/|E|)^{n-1}sup_E|q|.

## Black boxes that may be used

1. Mukhin, Tarasov, Varchenko, J. Phys. A 41 (2008) 194017, Theorem 7.1, and Karp, Mukhin, Tarasov, Int. Math. Res. Not. 2025, no. 15, rnaf235 (arXiv:2405.20229v2), Theorem 4.1 (higher Gaudin Hamiltonians are
universal Pluecker coordinates for spaces of quasi-exponentials).
2. The exact interval theorem of the project: sup_I|p| <= (4|I|/|J|)^{n-1}sup_J|p| for n real frequencies (repetitions allowed) and intervals J in I.
3. Nazarov 1993, Theorem 1.5: sup_I|p| <= (316|I|/|E|)^{n-1}sup_E|p| for measurable E.
4. Polya: |{x in R: prod_{s=1}^d|x-t_s| <= c^d}| <= 4*2^{-1/d}c for real t_s. 5. The Montgomery-Vaughan mean value inequality for generalised Dirichlet polynomials.

## Not claimed

The bound with the constant 4e^{o(1)} for all lists of real frequencies: it is open when the limit distribution of lambda|I|/n has a continuous part and the number of different frequencies is comparable with n.
