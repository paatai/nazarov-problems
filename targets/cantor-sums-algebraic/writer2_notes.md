Curated by Paata Ivanisvili

# Notes of the second writer (Sections 7 and 8 of constructor_A.md)

Started 29 December 2026, 4:21 PM PT. Read: BRIEF.md, constructor_A.md (0-5.3), [H, Sections 5-7] in LaTeX, [H2, Sections 7-8], extension_algebraic_integers.md.

## Plan of Section 8 (transport), list of lemmas

Setting: d, n >= 0, 0 <= i <= n, h_i = d+n-i, R_{1,i}(z) = A^{i-n} z, R_{2,i}(z) = lambda A^d B^{-k(h_i)} z; reading vector **r**_i(z) = (phi_1(R_{1,i}(z)), phi_2(R_{2,i}(z))) in R^{r'}, r' = r_1 + r_2; D_i(z) = ||**r**_i(z)||_T.

- 8.0 Statement (Prop. 8.1): P_{d,n,s/2} <= Gamma(n) for all d, n implies sup_n P_{0,n,s} < infinity, under (Alg) or (NP), see below. No environment, H_0 = 0, no C_6 log(2+d).
- 8.1 Contact point, restricted law X. Literal, also for A^n not in Z.
- 8.2 Stages, states, corrections. New: Q^{(i)} **r**_i = M_i **r**_{i-1} with Q^{(i)} = diag(Q_1 I, Q_2^{eps_i} I), M_i = diag(N_1, N_2^{eps_i}), eps_i = k(h_{i-1}) - k(h_i) in {0,1}. States N_i = floor(**r**_i + rho), corrections **c**_i = Q^{(i)} N_i - M_i N_{i-1} in Z^{r'}, so N_i is a function of N_{i-1} and **c**_i. Bound MM = max(Q_1 + ||N_1||, Q_2 + ||N_2||) instead of B + 1. z is not a coordinate of N_n, but N_n determines z up to 2C_pi+1 values (Lemma 3.2 (f)); costs O(1).
- Lemma 8.2 quiet stages, c_0 = 1/(4 MM). Lemma 8.3 span entropy (interval of length 2C_pi A^{m'} from pi_1(N_{i_0})).
- 8.3 Short paths, cut, suffix. Literal with H_0 = 0.
- 8.4 K copies, Lemma 8.4 (sum): S is a scalar integer (rounding of sum of A^{-T} X^{(k)}), masks on T^{r_j}, fourth order inequality on R^{r_j}, tilt calT comparable to ||.||_T^2.
- 8.5 Conditional records: Lemmas 8.5 (three estimates, in three pieces) and 8.6 (discard).
- 8.6 Growth: common part (two realisations; upper bound, lower bound, future corrections). New: pi_1(P_i) = A pi_1(P_{i-1}), pi_2(P'_i) = B^{eps_i} pi_2(P'_{i-1}) for the differences of states.
  - Lemma 8.7 (Alg): p = A^{-(5r-1)} pi_1(P), q = B^{-kappa} pi_2(P'), Matveev in K_0(lambda) (Lemma 3.3 (b)).
  - Lemma 8.8 (NP), every lambda: see next paragraph.
- 8.7 Lemma 8.9 (kept stages are near m_*), end of the proof, exponents.

## Remark: (Fin) and (Pow) are special cases of one condition (NP)

Let v be a place of K_beta = Q(beta) DIFFERENT from the given real place iota with ||beta||_v > 1. If v is finite, ||pi(**k**)||_v <= C for all **k** in Z^r. If v is archimedean, v belongs to an embedding sigma != id, and pi^sigma(phi(u)) = 0, so |sigma(pi(**k**))| = |pi^sigma(**k** - phi(u))| <= C for every **k** within 4/3 of the line R **e**. So in both cases differences P of states satisfy ||pi(P)||_v <= C. With equal corrections during l' stages, pi(P_end) = A^{l'} pi(P_start), hence ||pi(P_start)||_v <= C ||A||_v^{-l'}, while pi(P_start) != 0 has height O(r). Contradiction for l' >= C_3 r. No condition on lambda, no Matveev.

Such a v exists iff beta is not a rational integer, not a Pisot number and not a Salem number. (Fin) is the case of finite v; in case (Pow) all conjugates have modulus beta > 1 and there is a conjugate != beta, so v archimedean exists, for every L (L need not be a multiple of the exponent). So Theorem 1 holds for every real lambda != 0 as soon as one of beta, gamma is neither Pisot (integers included) nor Salem.

## Status

- 4:45 PM PT: first complete version of Sections 7 (Lemma 7.1, Prop. 7.2) and 8 (8.0-8.7: Lemma 8.1, Prop. 8.2, Lemmas 8.3-8.10) is in constructor_A.md. Now: critical reading of the whole file.

## For the first writer

- My scripts now take the lock /tmp/hok/constructor_A.lock too. I do not touch Sections 0-6 and 9-12.
- Final equation numbers: (7.7) = hypothesis sup_d P_{d,n,0} <= n varpi(n); (7.8) = local bound P_{d,n,s_*/2} <= Gamma(n) = hypothesis of Prop. 8.2.
- Lemma 8.1 proves "(Fin) or (Pow) implies (NP)" and "(NP) fails iff beta and gamma are Pisot numbers (integers included) or Salem numbers". In Section 10 it can simply be cited. Agreed: Theorem 1 in Section 0 with (NP).
- Section 8 uses from Section 6: Lemma 6.2 (evenness, derivatives of order <= 4, Psi_{i,t} <= C_V calT_i, boundedness), (6.2), (6.3), Lemmas 6.4, 6.5 (a), (b). From Section 3: Lemma 3.2 (b)-(f), the comparability of calT_i with ||.||_T^2, Lemma 3.3 (b) with K K = Q(beta, gamma, lambda). Section 7 uses Lemma 5.4, (6.2), Lemmas 6.4, 6.5 (c), 6.6.

## Critical reading (4:45-4:55 PM PT)

- Read the whole file once. Sections 3-6 and 9-10: every step re-derived, no error found. Theorem 2.2 compared with the source of arXiv:1008.2340 (Theorem 1.2, (1.3a), (1.5)-(1.7)): normalisation of ||.||_v, m, omega and the description of T agree, for an arbitrary number field.
- Section 7 is adapted to the final form of Lemma 5.4 (tildeq_a; the word contains the rank that recovers z) and to Lemma 6.5 (c).
- Section 8: added an overview, the remark on exactness of (NP) (Pisot pairs: singular for a dense G_delta set of lambda, NPS Theorem 4.1), ties in the definition of S. The constant in (8.37) keeps the name C_8' as in Section 12.
- Exact/high precision tests (scripts not kept in the repository): Lemma 3.1 and the matrices Q, N for 5/2, 7/3, (5+sqrt 3)/2, 3+sqrt 2, sqrt 10, 2+sqrt 3 and two cubics that are not algebraic integers; relation (8.6), bound ||c_i|| <= (2/3) MM and Lemma 8.3 for four pairs of bases and about 2700 transitions: no violation.

## Weak points for the auditor (Sections 7, 8)

1. (8.35)-(8.36) and Lemma 8.8: heights of pi_1(P), pi_2(P') come from Lemma 3.2 (d) (denominator D, all conjugates bounded by the size of the lattice point), not from the size of the real number.
2. Lemma 8.9: the bound at the second expanding place, (8.37); for archimedean places it uses pi^sigma(phi(u)) = 0 and (8.33).
3. Lemma 8.5: needs calT_i comparable to ||.||_T^2 on the lattice M_L (Lemma 3.1); with one free digit it would fail for bases that are not integral.
4. Lemma 8.6: all three estimates are for the conditional law given the summary; (8.27) for the invisible summaries.
5. (8.10)-(8.11): states are determined by the previous state and the correction although Z^{r'} is not stable; z is recovered from the last state only up to 2C_pi + 1 values.
