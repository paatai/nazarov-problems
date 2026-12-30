Curated by Paata Ivanisvili

# N129, lists with large gaps, second text of constructor C: statements (proofs in constructor_C2.md)

Setting: "sum" = p(x) = sum_j P_j(x)e^{i mu_j x}, mu_j different real numbers, P_j nonzero polynomials; its exact list contains mu_j with multiplicity 1+deg P_j; if it has m+1 elements, p has order m. S = largest minus smallest frequency.
H_Lambda = span of x^k e^{i lambda x}, k < multiplicity of lambda in the list Lambda. Efin = finite unions of disjoint closed intervals of positive length in [0,1]. w_E = canonical measure of E in Efin (dt/(pi e sqrt(1-G^2)) on E, e = |E|/2,
G rational with G(H) in H, G = z/e+O(1), E = {|G| <= 1}); D_E(p;b) = log|p(b)| - int log|p|dw_E, so |p(b)| <= e^{D_E(p;b)}sup_E|p|.

**Theorem H+ (Section A).** delta in (0,1], b > (log 2)/delta: there is r(delta,b) > 0 such that |E n J| >= delta|J| for all intervals J in I with |J| >= r|I| implies sup_I|p| <= e^{b(n-1)}sup_E|p| for all sums with n real frequencies.

**Proposition B (one removal step, all ratios).** For eta > 0 there is K(eta): if p has order m >= 1, S >= K(eta)m, p(b) != 0 (b real), then for one of the two extreme frequencies lambda, p~ = p'-i lambda p has |p~(b)| >= (S/2)|p(b)| and for every E in Efin
D_E(p;b) <= D_E(p~;b) + C_R(|E|) + eta,  C_R(delta) = log 2 + (1+delta)arcosh(1/delta) - sqrt(1-delta^2) <= log(4/delta) - 0.23 on (0,1].

**Theorem C (small gaps, canonical mean, no loss).** If all gaps of Lambda (n = m+1 elements) are <= 0.65, then D_E(p;0) <= m log(4/|E|) for all E in Efin, p in H_Lambda, p(0) != 0. Hence: gaps <= 0.65/|I| implies sup_I|p| <= (4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I.
More precisely, if q in H_Lambda has its m zeros t_k in (0,1], then |q(x)| >= |q(0)| prod|x-t_k| on [0,1].

**Theorem E (mixtures).** delta_0, eps in (0,1). There are K, kappa_0 > 0, kappa_1(q) > 0 (depending on delta_0, eps) and for every q_max an n_0 such that for n >= n_0: if every block B (consecutive elements) of a list Lambda of n real numbers with |B| >= eps n satisfies
(W) spread(B) >= K|B|/|I|, or (G) all gaps in B <= 0.65/|I|, or (F) at most kappa_0n different elements, or (A) for some q <= q_max, q intervals of length <= kappa_1(q)n/|I| contain all but at most kappa_0n elements of B,
then sup_I|p| <= e^{C eps n}(4|I|/|E|)^{n-1}sup_E|p| for all measurable E in I, |E| >= delta_0|I|, p in H_Lambda (C absolute). If all blocks with more than (1-theta)n elements have (W), the factor is e^{C eps n - theta n/10}.

**Corollary E1.** Absolute K_1, eta_1, c_1 > 0: if every block with |B| >= max(2,eta_1n) has spread >= K_1|B|/|I|, then sup_I|p| <= e^{-c_1(n-1)}(4|I|/|E|)^{n-1}sup_E|p| for ALL measurable E in I.
**Corollary E2.** If for all centres c_n all vague limits of (1/n)sum_{lambda in Lambda_n}delta_{(lambda-c_n)|I_n|/n} are purely atomic (mass may escape to infinity), then sup_{I_n}|p| <= e^{o(n)}(4|I_n|/|E|)^{n-1}sup_E|p| uniformly for |E| >= delta_0|I_n|.

**Theorem F (room).** g(delta) = arcosh(2/delta-1), N = sum_j(ceil(mu_j|I|/2.19)-1)_+ over the gaps mu_j, delta = |E|/|I| < 1: sup_I|p| <= (n+N)^2e^{(n-1+N)g(delta)}sup_E|p|. So (T4) for all lists with N <= (log(4/delta)/g(delta)-1)(n-1).

**Theorem G (Remez type).** Absolute c, C: eps = |I\E|/|I| <= c implies sup_I|p| <= n^4exp(C(n-1)sqrt(eps)+C eps S|I|)sup_E|p|.

**Lemma H.** Normal form of near-optimal triples (base point critical, not in E; majorisation of y^Adx by (1+A)v^Adv). See the text.

*Not claimed:* (T4) for all lists. Open: lists with a block of positive proportion and bounded normalised spread that has a continuous distribution at the scale n/|I| and large gaps (example pairs {5k,5k+eps}, |I| = 1).
*Used from other texts:* line M (Proposition P, Lemmas 6.1, 6.2, Section 9) for (F), (A); exact interval theorem; Nazarov's lemma; Goluzin's inequality; [BR] Section 1; [C] Lemma 2.1; [C1] Sections 6-8.
