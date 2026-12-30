Curated by Paata Ivanisvili

# N129, Theorems Q, S, T: statements for a blind reconstruction (30 December 2026)

Notation. I is a bounded interval, E in I is measurable, |E| > 0. For a list Lambda of n real numbers (repetitions allowed) H_Lambda is the span of the functions x^r e^{i lambda x}, 0 <= r < multiplicity of lambda.

## Facts that may be used without proof (they are checked by other readers)

A sum of order m is p(x) = sum_j P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j nonzero polynomials, m+1 = sum_j(1+deg P_j). H_Lambda = span of x^k e^{i lambda x}, k < multiplicity of lambda in the list Lambda. For a list Lambda and an interval I let m_* = max{|B|-1 : B a set of consecutive elements of
Lambda with (largest minus smallest element of B) < 3(|B|-1)/|I|}, m_* = 0 if there is no such B.

**Theorem Z.** There are absolute constants C, delta_0 > 0 such that for all n >= 1, all lists Lambda of n real numbers (repetitions allowed), all bounded intervals I, all measurable E in I with 0 < |E| <= delta_0|I| and all p in H_Lambda, with L = log(|I|/|E|),
  sup_I|p| <= (4|I|/|E|)^{n-1} exp( C m_* L^{-1/2} - (n-1-m_*)/200 ) sup_E|p|.
**Corollary Z1.** For all lists of n real frequencies: sup_I|p| <= ((4+eps(|E|/|I|))|I|/|E|)^{n-1}sup_E|p|, eps(delta) = O((log 1/delta)^{-1/2}) -> 0 as delta -> 0. (4 is best possible.)
**Corollary Z2.** If all gaps of Lambda are >= 3/|I| and |E| <= delta_0|I|, then sup_I|p| <= e^{-(n-1)/200}(4|I|/|E|)^{n-1}sup_E|p|.

**Key lemma.** Let E be a finite union of disjoint closed intervals [a_i,b_i], delta = |E|, G = (T+1)/(T-1), T(z) = prod(z-a_i)/(z-b_i), dw_E = 1_E 2dx/(pi delta sqrt(1-G^2)) (a probability measure). If q(z) = sum_{j=1}^N 1/(z-zeta_j), Im zeta_j <= 0, and c is real, then int log|q-c|dw_E <= log(4N/delta+2|c|).
**Removal step.** There is an absolute delta_1 > 0: if p has order m >= 1 and spread S >= 3m, b real, p(b) != 0, then for one of the two extreme frequencies lambda of p, q = p'-i lambda p satisfies q(b) != 0 and for all finite unions E in [0,1] of disjoint intervals, |E| <= delta_1:
  log|p(b)| - int log|p|dw_E <= log|q(b)| - int log|q|dw_E + log(4/|E|) - 1/100.


Also allowed: the inequality of Remez type for polynomials of degree n-1 (constant 4), the exact interval theorem sup_I|p| <= (49/60)^{1/2}(4|I|/|J|)^{n-1}sup_J|p| for intervals J in I, the theorem of Hermite-Genocchi, and every published theorem that you quote exactly.

## Claims

**Theorem Q.** There is an absolute kappa_0 > 0: let m >= 1, nu_0..nu_m complex (repetitions allowed), |nu_j| <= sigma, p != 0 in the span of z^k e^{nu_j z}, k < multiplicity of nu_j. Then p has at most m zeros (with multiplicity) in every disc of radius <= kappa_0 m/sigma.

**Theorem S.** There is an absolute kappa_1 > 0: let Lambda be a list of n >= 2 real numbers with (largest minus smallest element) = S, I a bounded interval, S|I| <= kappa_1(n-1) (no condition on the single gaps). Then (i) sup_I|p| <= (4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I, |E| > 0, p in H_Lambda; (ii) if I = [0,1] and q in H_Lambda
has the n-1 zeros t_k in (0,1], then |q(x)| >= |q(0)|prod|x-t_k| on [0,1].

**Theorem T.** There is an absolute delta_0 > 0 such that for ALL n >= 1, ALL lists Lambda of n real numbers, all bounded intervals I, all measurable E in I with 0 < |E| <= delta_0|I| and all p in H_Lambda: sup_I|p| <= (4|I|/|E|)^{n-1}sup_E|p|.

