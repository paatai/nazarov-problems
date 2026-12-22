Curated by Paata Ivanisvili

# Second reading of A3 and A4 of `audit_hostile_A.md`; a closed bound for all d; limits of the method; notes on T_5

Reader B (author of `blind_reconstruction_A.md`). Times are Pacific time, 21–22 December 2026. Files read: `audit_hostile_A.md`, `constructor_A.md`, `extension.py`, the outputs `extension.out`, `certificate.out`, `certificate_audit.out`, and the phase list `extension_phases.json`.
Own programs: `code_extension_B/` (nothing imported from the other code folders).

## 0. Verdicts

| Claim | Verdict |
|---|---|
| A3: χ_IID(T_{d+1}) ≤ χ_IID(T_d) + 1 and χ_IID(T_d) ≤ χ_IID(T_{d+1}) | **VALID**, proofs in Section 1 |
| A4: condition (H) of Proposition 7 for (d,k) = (9,5) with 89 phases and (13,6) with 114 phases | **CONFIRMED** by an independent program with a different method (Section 2) |
| Consequence χ_IID(T_d) ∈ {4,5} for 7 ≤ d ≤ 9 and χ_IID(T_d) ∈ {5,6} for 10 ≤ d ≤ 13 | **VALID**. For d ≤ 12 the upper bounds have a second, independent proof (Theorem A, one phase, (H) for (9,5) and (12,6)); only d = 13 needs the certificate for (13,6) and Proposition 7 |
| Which theorem turns the certificate into colourings | **Proposition 7 of `constructor_A.md`** (with fix F3), not Theorem A; details in Section 3 |
| New: two more certificates, (16,7) and (20,8) (Section 2) | **PROVED** (same program): χ_IID(T_d) ≤ 7 for d ≤ 16 and ≤ 8 for d ≤ 20 |
| New: limits of the method (Section 6) | **Theorem C**: condition (H) of Proposition 7 fails for (5,3), (7,4), (10,5), (14,6) and more pairs, for every list of phases and every type-dependent activation. So Proposition 7 gives k-colourings exactly for d ≤ 4, 6, 9, 13 (k = 3, 4, 5, 6) |
| χ_IID(T_5) | undecided (3 or 4); notes in Section 7 |
| New: a closed bound for all d (Section 4) | **Theorem B:** χ_IID(T_d) ≤ k for every k ≥ 3 and every d ≤ k ln k + 1. So χ_IID(T_d) ≤ (1+o(1)) d/ln d |

**Distance from the first moment bound:** the first moment bound of Theorem 2 forbids k colours only for d ≥ 2k ln k − ln k (to first order). So the closed bound loses a factor tending to 2 in k. This factor cannot be removed on the side of the construction: by Rahman–Virág, χ_IID(T_d) ≥ (1−o(1)) d/ln d, so Theorem B is asymptotically optimal and it is the first moment bound that is off by the factor 2 (Section 5).

## 1. A3

**Lemma 1.1.** χ_IID(T_d) ≤ χ_IID(T_{d+1}) for d ≥ 3.

This is Lemma 3 of `blind_reconstruction_A.md`: attach one rooted copy of the tree in which every vertex has d children to every vertex of T_d; the new tree is a copy of T_{d+1}, automorphisms of T_d extend, and a colouring of T_{d+1} restricts to T_d. ∎

**Lemma 1.2.** χ_IID(T_{d+1}) ≤ χ_IID(T_d) + 1 for d ≥ 3.

*Proof.* Split each label into independent labels α_v and β_v.

*Step 1: a maximal independent set.* Put v ∈ I if and only if no neighbour w of v with α_w < α_v is in I. This determines I: v's status depends only on the vertices that can be reached from v along paths with decreasing α. The expected number of such paths of length n from v is (d+1)dⁿ⁻¹/n!, and the sum over n is finite; so almost surely there is no infinite decreasing path, and by König's lemma the set of these vertices is finite. I is independent, and if v ∉ I, then some neighbour of v is in I. The set I is an Aut(T_{d+1})-equivariant measurable function of (α_v).

*Step 2: the rest.* Let F = T_{d+1} − I. Each v ∉ I has a neighbour in I, so deg_F(v) ≤ d. For v ∉ I attach to v exactly d − deg_F(v) copies of the rooted tree in which every vertex has d−1 children, by edges from v to their roots. Each component C of F becomes a tree Ĉ with all degrees d, i.e. a copy of T_d. Label the vertices of Ĉ with independent uniform labels obtained by splitting the β-labels of the vertices of C (each vertex of C takes one for itself and countably many for the copies attached to it).

*Step 3: colouring.* Let φ be an FIID proper k-colouring of T_d, k = χ_IID(T_d). It may be assumed to be strictly equivariant on an Aut(T_d)-invariant set G of labellings of full measure for which φ(ω) is proper (all colourings constructed in this folder have this property; in general one passes to a strictly equivariant version, a standard fact for locally compact second countable groups). Colour the vertices of Ĉ with φ through any isomorphism from T_d to Ĉ; since φ is equivariant on G, the result does not depend on the isomorphism. It is defined and proper: choose an isomorphism that depends on the α-labels only (they determine I, C and Ĉ; fix an order of the vertices of the attached copies once and for all, and order the neighbours in C by α). Then, given α, the labelling of T_d obtained is i.i.d. uniform, so it is in G almost surely. Give the vertices of C the colours that they get in Ĉ, and give the vertices of I the new colour k+1.

*Proper:* an edge inside a component C is properly coloured by Step 3; an edge between C and I has the colours ≤ k and k+1; there is no edge inside I. The construction is measurable and Aut(T_{d+1})-equivariant. ∎

**Consequences used in A3.** χ_IID(T_5) ≤ χ_IID(T_4) + 1 = 4, and χ_IID(T_7) ≤ χ_IID(T_6) + 1 = 5; with χ_IID(T_7) ≥ 4 (Theorem 2) this gives χ_IID(T_7) ∈ {4,5}. Correct.

## 2. The certificates of A4

**What was checked.** Condition (H) of `constructor_A.md`, Section 8, for the phases of `extension_phases.json`: for the linear system (8.1) z′ = Ez − (h(z)/a_T)e_T with the activated type T of the current phase, started from e_{(d,k)}: S(z) > 0, h(z) > 0 and z_T > 0 on every closed phase and B(z) < 0 at the end. The matrices were rebuilt from the description of one exposure: each uncoloured neighbour of a vertex of type (a,c) is coloured at rate 1; with probability (k−c)/k its colour is not in the list, and the type becomes (a−1,c); with probability c/k it is, and the type becomes (a−1,c−1), or the vertex is coloured (forced) if c = 2.

**Method (`check_phases.py`), different from `certificate.py` and `certificate_audit.py`.**
- S is not integrated. The row identity S·M = −2S holds exactly in every phase (checked exactly), so S(z(s)) = d·e^{−2s} > 0.
- z is propagated with steps of length 1/200 by the Taylor polynomial of degree 18 in exact integer arithmetic (multiples of 2^{−320}), with one ℓ¹ error bound for the whole vector; the error is propagated with the logarithmic norm of the matrix and increased by the Taylor remainder and by the rounding errors.
- On every closed step the polynomials h(z(s)) and z_T(s) are written in the Bernstein basis of the step. The smallest Bernstein coefficient, minus the error bound, is a lower bound on the whole step.
- The off-diagonal entries of M outside the row of T are ≥ 0 and exposure never creates mass (checked exactly). So all densities stay ≥ 0 and Σ_t z_t ≤ 1, as in fix F3 of the audit.

**Result** (`check_phases.out`; 9 seconds):

| (d,k) | phases | steps | types | length | h ≥ | z_T ≥ | S(end) | B(end) ≤ | ℓ¹ error ≤ |
|---|---|---|---|---|---|---|---|---|---|
| (9,5) | 89 | 429 | 25 | 2.145 | 0.09177 | 0.000311 | 0.12334 | −0.000360 | 2·10^{−33} |
| (13,6) | 114 | 496 | 47 | 2.48 | 0.02523 | 0.000310 | 0.09117 | −0.000609 | 5·10^{−30} |

All values agree with `code_audit_A/extension.out`. Both certificates are **confirmed**. The same program also confirms the constructor's certificates for (4,3), (5,4) and (6,4) (`phases_constructor.json`, same values as in both earlier checks).

**Two further certificates (mine).** A phase search with the same priority rule (smallest list first, then most uncoloured neighbours; `phases_B.json`), checked with the same program, gives (H) for (16,7) (204 phases, length 2.565, h ≥ 0.0777, z_T ≥ 9·10^{−6}, B(end) ≤ −0.00058) and for (20,8) (182 phases, length 2.745, h ≥ 0.0277, z_T ≥ 9·10^{−6}, B(end) ≤ −0.00032). By Proposition 7 and Lemma 1.1, χ_IID(T_d) ≤ 7 for d ≤ 16 and χ_IID(T_d) ≤ 8 for d ≤ 20. With Theorem 2: χ_IID(T_d) ∈ {6,7} for d = 15, 16 and χ_IID(T_20) ∈ {7,8}.

**The consequence.** Lower bounds: Theorem 2 gives ≥ 4 for d ≥ 6 and ≥ 5 for d ≥ 10. Upper bounds: Proposition 7 for (9,5) and (13,6) and Lemma 1.1. So χ_IID(T_d) ∈ {4,5} for 7 ≤ d ≤ 9 and χ_IID(T_d) ∈ {5,6} for 10 ≤ d ≤ 13. **Correct.**

## 3. Which theorem turns the certificate into colourings

*Proposition 7 of `constructor_A.md`* (with the sentence added by fix F3 of the audit). It says that T_d has an Aut(T_d)-FIID proper k-colouring if there are types T₁,…,T_J with a_{T_j} ≥ 1 and lengths ℓ₁,…,ℓ_J > 0 such that the solution of (8.1) satisfies S > 0, h > 0, z_{T_j} > 0 on the j-th closed interval for each j and B < 0 at the end. It allows every finite number of phases: in its proof the constants s₀, γ, Λ, ϱ depend on the path only, and the number N of steps per phase is chosen last. With J = 89 and J = 114 the certified inequalities are exactly its hypotheses. (I read the proof of Proposition 7 and of Lemmas 1–6 and Proposition 5 once and found no error; the line-by-line audit is `audit_hostile_A.md`.)

*Theorem A of `blind_reconstruction_A.md` does not apply to these certificates.* It is a statement about one phase in which every uncoloured vertex is activated at the same rate, whatever its type. Its hypothesis is the scalar inequality x g′(x) < g(x) on (0,1]. A version of Theorem A with several phases and type-dependent activation is not proved in that file. It would need a new proof of the convergence of the laws (its Lemma 1 uses that the law of a message is described by one monotone scalar function x_n(t)). So the certificates of A4 are certificates for Proposition 7.

*But Theorem A covers (9,5) and (12,6) independently.* For these pairs the one-phase inequality x g′(x) < g(x) holds: this was decided by Sturm chains in rational arithmetic (`code_blind_A/verify_exact.py`, item (6)) and again by the method of Section 4 below (`table.py`). So χ_IID(T_d) ≤ 5 for d ≤ 9 and χ_IID(T_d) ≤ 6 for d ≤ 12 have two independent proofs. For (13,6) the one-phase inequality fails (exact evaluation at one point, `table.py`), so (13,6) needs phases that depend on the types; there Proposition 7 is the only proof.

## 4. A closed bound for all d

**Theorem B.** Let k ≥ 3 be an integer and 3 ≤ d ≤ k ln k + 1. Then T_d has an Aut(T_d)-factor-of-IID proper k-colouring. So χ_IID(T_d) ≤ min{k ≥ 3 : k ln k ≥ d−1} = (1+o(1)) d/ln d.

Let n = ⌊k ln k⌋ and N = n−1. By Lemma 1.1 it is enough to colour T_{n+1}, and by Theorem A it is enough to prove (H) for (d,k) = (n+1,k), that is x g′(x) < g(x) on (0,1] for g = g_{n+1,k}.

### 4.1 Reformulation

Let M_x be the number of colours of [k] that do not occur among N independent children, each of which shows no colour with probability x and a uniform colour with probability 1−x. By (1) of `blind_reconstruction_A.md`, g′(x) = n·(2/k)·P(M_x = 2). The n-th child can only turn 2 missing colours into 1, with probability (1−x)·2/k; so g(x) = P(M_x ≥ 2) − (2/k)(1−x)P(M_x = 2). Hence

  g(x) − x g′(x) = P(M_x ≥ 2) − (2/k)(1 + N x)·P(M_x = 2).

At x = 1 all children show nothing, M = k ≥ 3, and the value is 1. For x < 1, P(M_x = 2) > 0, because N ≥ k−2. So (H) is equivalent to

(∗)  τ(x) > (2/k)(1+Nx) for 0 ≤ x < 1, where τ(x) = P(M_x ≥ 2)/P(M_x = 2) ≥ 1.

### 4.2 Lemma 4.1: τ is nondecreasing on [0,1)

*Proof.* Let O_j be the number of occupied boxes when j balls are thrown into k boxes one after another. O_j is a Markov chain with transition matrix P(o,o) = o/k, P(o,o+1) = (k−o)/k and O₀ = 0. Call a nonnegative matrix TP2 if all its 2×2 minors (rows r < r′, columns c < c′) are ≥ 0. Products of TP2 matrices are TP2 (Cauchy–Binet formula for 2×2 minors).
(i) P is TP2: P(o′,c) > 0 needs c ≥ o′, and P(o,c′) > 0 needs c′ ≤ o+1. If o < o′ and c < c′, both cannot hold, so the minor is P(o,c)P(o′,c′) ≥ 0.
(ii) The matrix (j,o) ↦ P(O_j = o) is TP2. For j < j′ the rows j and j′ are the rows of [δ₀ ; law of O_{j′−j}]·P^j. The first factor is TP2: its minor on the columns c < c′ is 1{c = 0}·P(O_{j′−j} = c′) ≥ 0, since δ₀(c′) = 0.
(iii) The number J_x of children that show a colour has the binomial law b_x(j) = C(N,j)(1−x)^j x^{N−j}. For x < x′ and j < j′, b_{x′}(j)b_x(j′) − b_{x′}(j′)b_x(j) ≥ 0, since ((1−x′)x/((1−x)x′))^{j′−j} ≤ 1. So the matrix with rows b_{x′}, b_x is TP2.
(iv) M_x = k − O_{J_x} in law. By (ii), (iii) and the Cauchy–Binet formula, for x < x′ and m > 2
  P(M_{x′} = m)·P(M_x = 2) ≥ P(M_{x′} = 2)·P(M_x = m).
Sum over m ≥ 3 and divide by P(M_x = 2)P(M_{x′} = 2) > 0: P(M_{x′} ≥ 3)/P(M_{x′} = 2) ≥ P(M_x ≥ 3)/P(M_x = 2). Now add 1. ∎

### 4.3 Small k: 3 ≤ k < 2500

By Lemma 4.1 it is enough to find points 0 = x₀ < x₁ < … < x_m < 1 with τ(x_i) > (2/k)(1+N x_{i+1}) for i < m and τ(x_m) > (2/k)(1+N). `closed_bound.py` does this for every k with 3 ≤ k < 2500 (at most 9 points per k). τ(x_i) is bounded from below by the Bonferroni inequalities: with S_r = C(k,r)(1 − r(1−x)/k)^N, the partial sums of P(M ≥ 2) = Σ_{r≥2}(−1)^r(r−1)S_r and of P(M = 2) = Σ_{r≥2}(−1)^r C(r,2)S_r are alternately upper and lower bounds. All numbers are integers with directed rounding (1000 bits). The number ⌊k ln k⌋ is computed with 60 decimal digits, and k ln k is never within 10^{−20} of an integer. So (∗) holds for 3 ≤ k < 2500. ∎

### 4.4 Large k: k ≥ 2500

**Lemma 4.2.** In N independent trials let each trial give the result c ∈ {1,…,r} with probability q_c (and "nothing" otherwise), and let X_c be the number of results c. Then P(X_1 ≥ 1, …, X_r ≥ 1) ≤ Π_c P(X_c ≥ 1).

*Proof.* Induction on r. Let A = {X_1 ≥ 1, …, X_{r−1} ≥ 1} and S = X_1 + … + X_{r−1}. Given X_1, …, X_{r−1}, the other N−S trials are independent, and X_r ≥ 1 has probability φ(S) = 1 − (1−q′)^{N−S}, q′ = q_r/(1−q_1−…−q_{r−1}); φ is nonincreasing. Given S = s, the s results are i.i.d. on {1,…,r−1}, so a(s) = P(A | S = s) is nondecreasing in s (one more trial can only help). By Chebyshev's association inequality P(X_r ≥ 1 | A) = E[φ(S)a(S)]/E[a(S)] ≤ E φ(S) = P(X_r ≥ 1). ∎

Let L = ln k, p = (1−x)/k ∈ (0,1/k], λ = E M_x = k(1−p)^N, and for m = 1, 2 let η_m = m/k + mL/(k−m−1). We use N < kL.

*(a) Upper bound for the right side of (∗).* −ln(1−p) ≤ p + p²/(2(1−p)) ≤ p(2k−1)/(2k−2), so ln(k/λ) = −N ln(1−p) ≤ Np(2k−1)/(2k−2). With N(1−x) = kNp and 1+N = n ≤ kL,

  (2/k)(1+Nx) = (2/k)(1+N) − 2Np ≤ 2L − 2(L − ln λ)(1 − 1/(2k−1)) = 2 ln λ + 2(L − ln λ)/(2k−1).

*(b) Lower bound for τ.* By Lemma 4.2, P(M = 0) ≤ (1 − λ/k)^k ≤ e^{−λ}. For m = 1, 2 condition on the event that m given colours do not occur: the children are independent, and each other colour has probability p_m = p/(1−mp). By Lemma 4.2,

  P(M = 1) ≤ k(1−p)^N·exp(−(k−1)(1−p_1)^N), P(M = 2) ≤ C(k,2)(1−2p)^N·exp(−(k−2)(1−p_2)^N).

Here (1−p_m)/(1−p) = 1 − mp²/((1−mp)(1−p)) ≥ 1 − mp²/(1−(m+1)p). By Bernoulli's inequality and Np² ≤ L/k, (k−m)(1−p_m)^N ≥ λ(1−m/k)(1 − mL/(k−m−1)) ≥ λ(1−η_m). Also (1−2p) ≤ (1−p)² gives C(k,2)(1−2p)^N ≤ λ²/2. Hence P(M ≥ 2) ≥ 1 − e^{−λ} − λe^{−λ(1−η_1)} and P(M = 2) ≤ (λ²/2)e^{−λ(1−η_2)}. Since η_1 ≤ η_2, dividing gives

  τ(x) ≥ (2/λ²)(e^{λ(1−η_2)} − 1 − λ).

*(c) Conclusion.* η_2 = 2/k + 2L/(k−3) and L/(2k−1) decrease in k, and at k = 2500 they are ≤ 0.0071 and ≤ 0.0016. If λ ≤ 3/2, then by (a) the right side of (∗) is ≤ 2 max(ln λ, 0) + 0.0032 ≤ 2 ln(3/2) + 0.0032 < 1 ≤ τ(x). If 3/2 ≤ λ ≤ k, then (∗) follows from (a), (b) and

  Φ(λ) = (e^{0.9929λ} − 1 − λ)/λ² − ln λ − 0.0016 > 0.

For 3/2 ≤ λ ≤ 16 this is checked in exact rational arithmetic on cells of length 1/100 (`closed_bound_large_k.py`; the smallest lower bound is 0.353, near λ = 2). For λ ≥ 16, e^{0.9929λ} ≥ (0.9929λ)⁵/5! ≥ 2λ³ (because 0.9929⁵·16² ≥ 240), and 2λ³ > λ²(λ−1) + 1 + λ ≥ λ²(ln λ + 0.0016) + 1 + λ. So (∗) holds for all k ≥ 2500, and Theorem B is proved. ∎

## 5. Comparison with the first moment bound

`table.py`; k_FM = least k with k(1−1/k)^{d/2} ≥ 1 (Theorem 2), k_A = least k for which the one-phase condition (H) of Theorem A holds for (d,k) (success proved with the method of 4.3, failure for all smaller k by an exact evaluation at one point), k_B = min{k ≥ 3 : k ln k ≥ d−1} (Theorem B). The column "best" takes A3 and the certificates of the audit into account.

| d | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 20 | 25 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| k_FM (lower bound) | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 5 | 5 | 5 | 5 | 5 | 6 | 6 | 7 | 7 | 8 | 10 |
| k_A | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 6 | 7 | 7 | 7 | 8 | 9 | 10 | 12 | 14 |
| k_B | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 7 | 7 | 7 | 8 | 8 | 9 | 11 | 12 | 15 |
| best upper bound here | 3 | 3 | 4 | 4 | 5 | 5 | 5 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 8 | 10 | 12 | 14 |

| d | 10² | 10³ | 10⁴ | 10⁵ | 10⁶ | 10⁹ |
|---|---|---|---|---|---|---|
| k_FM | 18 | 108 | 756 | 5774 | 46523 | 2.91·10⁷ |
| k_B | 30 | 191 | 1383 | 10771 | 87848 | 5.60·10⁷ |
| k_B/k_FM | 1.67 | 1.77 | 1.83 | 1.87 | 1.89 | 1.93 |

(Large values: floating point, for information.) The first moment bound allows k colours for d up to 2 ln k/(−ln(1−1/k)) = 2k ln k − ln k + O(ln k/k), Theorem B constructs them for d ≤ k ln k + 1. So for fixed k the ranges of d differ by a factor → 2, and for fixed d, k_B/k_FM → 2: k_FM = (1+o(1)) d/(2 ln d), k_B = (1+o(1)) d/ln d.

*Which side is sharp?* By Rahman–Virág (quoted in the audit, F1) an FIID independent set in T_d has density at most (1+o(1)) ln d/d, so χ_IID(T_d) ≥ (1−o(1)) d/ln d. So **χ_IID(T_d) = (1+o(1)) d/ln d**, and Theorem B is asymptotically optimal; the first moment bound is a factor 2 too small for FIID colourings (it has the right order for random regular graphs, whose chromatic number is about d/(2 ln d)). The upper bound (1+o(1)) d/ln d itself is known (Bernshteyn, as quoted in the audit). Theorem B gives it with an explicit bound for every d and a proof that uses only Theorem A.

*Small d.* Theorem B gives exactly the values of k_A for d ≤ 11; for larger d it is sometimes one larger. The one-phase rule is not the best possible of its kind: (13,6), (16,7) and (20,8) have certificates with type-dependent phases (Section 2), while k_A(13) = 7, k_A(16) = 8 and k_A(20) = 9.

## 6. Limits of the method: Theorem C

In one step of the constructor's scheme every type t may be activated with its own probability εp_t (Lemma 6 of `constructor_A.md`). In the time s of its Section 8 this gives, for the types with a_t ≥ 1 (activating vertices without uncoloured neighbours changes neither S, h nor B),

(6.1)  z′ = Ez − h(z)·Σ_t w_t e_t/a_t, w_t = p_t a_t z_t / Σ_r p_r a_r z_r ≥ 0, Σ_t w_t = 1.

Condition (H) of Proposition 7 is the case where w is concentrated on one type in each phase; the one-phase rule of Theorem A is the case p ≡ 1 (w_t = a_t z_t/S); along this path 1 − h/S equals m(x) = x g′(x)/g(x) at x = e^{−s} (checked numerically to 10^{−11}), so its condition (H) says that h > 0 for all s > 0. In every case S(z(s)) = d·e^{−2s}, because S(Ez) = −2S(z) + h(z) and Σ_t w_t S(e_t)/a_t = 1.

**Theorem C.** Let (d,k) be a pair of the table below. Let w_t(s) ≥ 0 be measurable with Σ_t w_t(s) = 1, and let z solve (6.1) with z(0) = e_{(d,k)}. If h(z(r)) ≥ 0 for 0 ≤ r ≤ s, then s < s₁(d,k) and B(z(s)) ≥ c(d,k)·S(z(s)) > 0. In particular (H) fails for (d,k) for every list of phases, also when several types are activated in the same step with any type-dependent probabilities; and the one-phase condition of Theorem A fails.

| (d,k) | (5,3) | (7,4) | (8,4) | (9,4) | (10,5) | (11,5) | (12,5) | (13,5) | (14,5) |
|---|---|---|---|---|---|---|---|---|---|
| s₁ | 0.247 | 0.733 | 0.398 | 0.274 | 0.918 | 0.555 | 0.419 | 0.336 | 0.279 |
| c | 2.27 | 1.61 | 3.46 | 4.88 | 1.00 | 3.30 | 4.99 | 6.48 | 7.85 |

| (d,k) | (14,6) | (15,6) | (16,6) | (17,6) | (18,6) | (19,6) | (19,7) |
|---|---|---|---|---|---|---|---|
| s₁ | 0.765 | 0.580 | 0.476 | 0.404 | 0.352 | 0.310 | 0.648 |
| c | 1.31 | 3.47 | 5.28 | 6.90 | 8.39 | 9.81 | 2.08 |

*Proof.* Let G(τ) = h^T e^{Eτ} and L(τ) = B^T e^{Eτ} (row vectors with components G_t, L_t), K(τ) = max_t max(−G_t(τ)/a_t, 0) and Λ(τ) = max_t max(L_t(τ)/a_t, 0). Write η(r) = h(z(r)) and suppose η ≥ 0 on [0,s]. By the variation of constants formula

  η(s) = G_{(d,k)}(s) − ∫_0^s η(r) Σ_t w_t(r) G_t(s−r)/a_t dr ≤ G_{(d,k)}(s) + ∫_0^s η(r) K(s−r) dr.

Let φ be the continuous solution of the linear Volterra equation φ = G_{(d,k)} + K∗φ. For ψ = (η − φ)^+ this gives ψ ≤ K∗ψ on [0,s], since K ≥ 0. Iterating, ψ ≤ K^{∗n}∗ψ → 0, so ψ = 0 and η ≤ φ on [0,s]. If φ(s₁) < 0, then η ≥ 0 is impossible on [0,s₁]; so s < s₁. In the same way

  B(z(s)) = L_{(d,k)}(s) − ∫_0^s η(r) Σ_t w_t(r) L_t(s−r)/a_t dr ≥ L_{(d,k)}(s) − ∫_0^s φ^+(r) Λ(s−r) dr =: b(s).

`limits.py` proves φ < 0 at s₁ and b(s) ≥ c·S(s) on [0,s₁]. G_t and L_t are polynomials in x = e^{−τ} with rational coefficients (E lowers a and is diagonal otherwise), computed exactly; on intervals of length 1/1000 their suprema are bounded by Bernstein coefficients in exact arithmetic, and the Volterra equation and the integral for b by sums of these suprema, rounded outwards. (s₁ is a multiple of 1/1000; the values of c are rounded down.) A floating-point test with 400 random controls for each of (5,3), (7,4), (10,5) (`t5_notes/control_test.py`) found no violation of η ≤ φ or B ≥ b beyond the discretisation error, and controls that keep h ≥ 0 up to s = 0.246 for (5,3) and 0.730 for (7,4): the bound s₁ is nearly sharp. ∎

**Consequence: the exact range of the method.** By the certificates for (4,3), (6,4), (9,5), (13,6), by Theorem C, and by Theorem 2 (no k-colourings at all for d ≥ 6, 10, 15, 20 and k = 3, 4, 5, 6), the largest d for which (H) holds for (d,k) is exactly 4, 6, 9, 13 for k = 3, 4, 5, 6. So Proposition 7, with any number of phases and any type-dependent activation, gives FIID k-colourings of T_d exactly for d ≤ 4, 6, 9, 13 (k = 3, 4, 5, 6). It cannot decide χ_IID(T_5), χ_IID(T_7), χ_IID(T_10) or χ_IID(T_14).

What Theorem C does not cover: activation or colour choices that depend on the neighbours of the activated vertex, or colours that are not used symmetrically.

## 7. Notes on χ_IID(T_5) (information; no theorem)

χ_IID(T_5) ∈ {3,4} remains undecided. Neither direction is within reach of the methods that I tried.

**Algorithms.**
- By Theorem C the greedy method with forced colours cannot 3-colour T_5, whatever the activation probabilities are: the chains of forced colourings become critical at s ≈ 0.25, long before the uncoloured part breaks into finite components (B/S ≥ 2.27 then, and B/S < 0 is needed).
- Using the colours in an unequal way helps, but not enough. In a numerical search over piecewise constant controls with three separate colours (`t5_notes/asym.cpp`), the best value of B/S reached before the forced chains become critical is 1.16; it is reached by a first phase with one colour only (a random greedy independent set). Choosing at each step the vertex and colour with the smallest forced chain among 10 or 100 random candidates is worse than a random choice on random 5-regular graphs (`t5_notes/smart_greedy.cpp`).
- Simulated annealing on a random 5-regular graph with 10⁵ vertices leaves 0.032, 0.013, 0.0052 monochromatic edges per vertex after 10², 10³, 10⁴ sweeps (`t5_notes/anneal.cpp`). This is consistent with *approximate* FIID 3-colourings of T_5, but it proves nothing, and it says nothing about exact ones.

**Why it is hard: criticality.** Let the *free* 3-colouring of T_5 be the invariant process in which each vertex has a colour different from its parent, chosen uniformly among the two possible ones. It is a Markov chain on the tree with second eigenvalue −1/2, and (d−1)·(1/2)² = 1: 3-colouring T_5 is exactly at the Kesten–Stigum point. For the Ising model the analogous question seems to be open: Nam, Sly and Zhang (arXiv:2012.09484) construct a factor of IID beyond the uniqueness regime only for tanh β ≤ c(d−1)^{−1/2} with a small absolute constant c, not up to the critical value (d−1)^{−1/2}. If the free 3-colouring of T_5 is an FIID process, then χ_IID(T_5) = 3.

**Obstructions.** The free 3-colouring of T_5 satisfies every necessary condition for FIID processes that I know and tested:
- the edge–vertex inequality (d/2)H(edge) ≥ (d−1)H(vertex), with margin ln 3 − (5/2)ln(3/2) = 0.0849 (this is also the first moment exponent). For tree-indexed Markov chains its blow-ups and the star–edge inequality are equivalent to it;
- the inequalities of Backhausz–Gerencsér–Harangi for pairs at distance k, for i neighbours of a vertex, for paths with four vertices (margin 0.042), and H(S_k) ≥ (d−1)^k H(vertex) for the sphere S_k: exactly for k = 1, 2, by Monte Carlo for 3 ≤ k ≤ 6 (ratio 1.029 for k = 1 and about 1.0325 for k ≥ 2; `t5_notes/hsk_mc.py`);
- the correlation bound of Backhausz–Szegedy–Virág: the colour correlation at distance k is 2^{−k} = (d−1)^{−k/2} in absolute value.
So no argument that uses only these conditions can exclude FIID 3-colourings of T_5. The simplest overlap argument (overlap gap property) also gives nothing: the first moment exponent of pairs of 3-colourings with P(equal colours) = α is ≥ 0.0849 for all 1/3 ≤ α ≤ 1 on the symmetric line (`t5_notes/pair_ogp.py`), and for many copies coupled through a random set of revealed vertices of the free colouring the conditional exponent was positive at all densities tested (`t5_notes/revealed.py`).

**Small facts about FIID 3-colourings of T_5 (all elementary).**
- *Colour densities.* The edge law of an invariant proper 3-colouring is determined by its colour densities: μ_ij = (1−2p_k)/2 for {i,j,k} = {1,2,3}. So the edge–vertex inequality is a condition on (p₁,p₂,p₃) only, and it forces every density into about [0.248, 0.406] (computed numerically).
- *Infinite 2-coloured components.* For a pair {i,j} let D_ij be the expected number of neighbours of colour in {i,j} of a vertex with colour in {i,j}. Each edge lies in exactly one pair and each vertex in two pairs, so the averages of D_ij over the three pairs, weighted with the densities p_i+p_j, sum to 5 with total weight 2; hence D_ij ≥ 5/2 for some pair. In finite trees the average degree is < 2, so in this pair the components are not all finite, and the FIID process 2-colours infinite components. This is no contradiction: the FIID 5-colourings of T_9 (Section 2) have a pair with D_ij ≥ 9/4.
- *A sufficient condition.* If T_5 has an FIID independent set I such that all components of T_5 − I are finite, then χ_IID(T_5) = 3 (colour I with 3 and the finite trees with 1 and 2). Such a set needs density > 3/8, because the expected degree inside finite components is < 2. The edge–vertex inequality allows FIID independent sets of T_5 only up to density 0.3887. So such a set would have to be almost extremal.

**What would be needed.** Positive: an FIID construction of the free 3-colouring at its critical point, or a construction whose forced chains are not controlled by the greedy method. Negative: a necessary condition for FIID processes that fails at the Kesten–Stigum point; none is known to me.

## 8. Files and limits

`code_extension_B/`: `check_phases.py` (Section 2), `closed_bound.py` (4.3), `closed_bound_large_k.py` (4.4 (c)), `table.py` (Section 5), `limits.py` (Theorem C), `cross_check.py` (exact checks of the reformulation 4.1 against g − xg′ computed as a polynomial, of (∗) at the points j/400 for 3 ≤ k ≤ 40, and of Lemma 4.1 on grids), with outputs `*.out`; `phases_B.json`, `phases_constructor.json` (phase lists); `t5_notes/` (numerics for Section 7, with outputs). Theorem B is new in this file and has been checked only by its author; it should be read by a second person before use. Theorem B depends on Theorem A of `blind_reconstruction_A.md`, which has not been audited by anyone else yet (the audit of Theorem 1 concerns `constructor_A.md`). Theorem C is also new and unaudited; its computation uses exact arithmetic, but the program has been checked by its author only. Section 7 contains information, not theorems. Resource note: one test (`control_test.py`, first run) used several threads of a linear algebra library for about two minutes by mistake; everything else ran as a single process with low priority.
