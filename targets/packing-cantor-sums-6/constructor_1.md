Curated by Paata Ivanisvili

# N191, all irrational pairs with s < 1 (packing-cantor-sums-6): constructor

Started Wed 30 Dec 2026, 06:20 PT. **Version 2** with the fixes of the hostile audit (list at the end); audited version: `constructor_1_audited.md`, md5 bab2e03c72535e291d78836584c613be. No theorem and no proof of a used statement was changed. Sections are appended; every statement carries a tag [proved] / [heuristic] / [numerical] / [fails: why].

**Status: PARTIAL — the printed question is not decided.** Assessment (Section 5): way (A) [heuristic]; way (B) as proposed is refuted for chains of non-resonant pairs of bounded complexity [proved]; for resonant approximants [heuristic]. Rigorous new items: Lemma U, Corollaries U1, U2, 3.4, Lemma 4.1, Proposition G', Corollaries G', G''.

## 0. Setting
0 < a, b < 1/2, s = d_a + d_b < 1, θ = log(1/a)/log(1/b) ∉ Q (so a, b are multiplicatively independent), λ > 0 (λ = 1 for the printed question).
Notation of packing-cantor-sums-5 (called [P5]): U = (1-a)(1+Σ_{i≥1}δ_i a^i), V = (1-b)(1+Σ_{i≥1}δ'_i b^i), λ_{JK} = λb^K/a^J, configurations c
(finite strings of digit differences in {-1,0,1}), t(c) = number of non-zero entries, near-coincidence of depth m at (J,K), weight 2^{-t(c)},
φ_m, Lemma 1 and Theorem P of [P5]. An *exact coincidence* is (J,K,c) with c finite and a^J U_c = λ b^K V_c.

## 1. Critical check of the three steps of the note

**Step 1 (recent levels at generic phases).** [heuristic, believed correct; essentially Proposition G of [P5] in epoch form]
For a convergent denominator q, the q points x_J, J in one period, have gaps ≍ 1/q (three-distance theorem). With F_r(μ) = P(|U - μV| ≤ r):
F_r(μ') ≤ F_{2r}(μ) for |μ - μ'| ≤ r (|V| ≤ 1). Hence for r ≥ 1/q the period average of F_r(x_J) is ≤ C∫F_{2r} ≤ C'r, and for r < 1/q its
average over the grid shift u ∈ [0,1/q) equals ∫F_r. The shift moves by ||qα|| per period, i.e. sweeps one cell per epoch, so "most phases" =
"most times of the epoch". With monotonicity of π_l in l the depth bands are summed. Two remarks: (i) this gives averages over n, never a bound
at a prescribed n; (ii) if the pair has an exact coincidence (or if log(1/||qα||) ≫ q·2^{p+q}, so that the all-ones overlap of 3.1 has
non-negligible weight), then early in the epoch the progressions of Section 3.2 keep many recent levels alive for n up to about
||qα||^{-1+ε}; so "generic phase" must exclude these times.

**Step 2 (an old level hits every bad ratio at most once).** The statement about ONE bad ratio is correct: two levels J < J' < q_{k+1} within
e^{-l} of the same point give ||(J'-J)α|| ≤ 2e^{-l}, impossible if 2e^{-l} < ||q_kα||. [proved, standard]
But the next claim of the note, "bad ratios with π ≥ η: finitely many, J(η), for l ≥ L(η)", is false. [fails: counterexample]
For i ≥ 1 and δ = ±1 let c_i have one extra digit δ at x-position i and nothing else; λ_{c_i} = μ*(1 + δa^i), μ* = (1-a)/(1-b). At λ = λ_{c_i}
every point whose x-digit at position i allows the change has an exact partner (the change at the first level is compensated exactly), so
π_l(λ_{c_i}) ≥ 1/2 for ALL l (in the normalisation of the note, given opposite first digits; unconditionally ≥ 1/4). The λ_{c_i} are distinct and accumulate at μ*.
More generally, for every T the ratios λ_c of the configurations with T extra x-digits have exact partners of probability ≥ 2^{-T}, given opposite first digits (unconditionally ≥ 2^{-T-1}); they form
a set with accumulation points of order T, and at precision e^{-l} they occupy ≳ l^T disjoint intervals (one per choice of the positions
within depth ≍ l). So "every bad ratio at most
once" gives no bound on the number of old levels alive at a time; the note says this itself in its next sentence, and Step 3 must do all the work.

**Step 3(i) (algebraic pairs: deep ⇒ exact ⇒ long).** Liouville's inequality makes a near-coincidence at level j exact once its depth exceeds
C(j + length) [proved, standard], and then h(a^j b^{-k}) ≥ c·max(j,k) forces the LENGTH of the configuration to be ≥ c·j − C [proved]. But the
weight of a configuration is 2^{-t(c)}, t(c) = number of non-zero digits, not 2^{-length}. A configuration with two non-zero digits at positions
0 and ≍ j has length ≍ j and weight 1/4. So "l_0 ≥ cm, the probabilities are summable" does not follow. [fails: weight ≠ length]
Repair for bounded t: Lemma U below (Evertse–Schlickewei–Schmidt) — at most B(t+2) exact coincidences with t non-zero digits, for EVERY pair,
uniformly. No repair for medium t (between a constant and ρ·length): this is exactly the obstacle of [P5], Corollary G.

**Step 3(ii) (elimination).** Correct in the following form only [heuristic → provable by Newton–Kantorovich, Bézout and Liouville; not written]:
two near-coincidences at levels J_1, J_2 ≤ D whose normalised Jacobian is non-degenerate give an exact common zero (a', b') within
poly(D)·a^{min depth}; a third one of depth ≥ C·D^5 is then exact at (a', b'), because (a', b') has degree ≤ CD² and height ≤ CD².
Three corrections: (1) only VERY OLD levels (J ≲ n^{1/5} at scale n) are covered; a level with depth ≍ its age (J ≍ n/2) is not forced to be
exact for any nearby pair, so the reduction "P^s = 0 ⇒ a chain of algebraic pairs" is not justified — the count could be carried by
middle-aged levels; (2) the nearby pair (a', b') may be RESONANT (log a'/log b' ∈ Q); then its exact coincidences come in infinite arithmetic
progressions (Section 3.1), and no uniform bound holds; (3) common components of the two curves must be excluded.

**Verdict on the note.** Step 1: fine on average. Step 2: true for one ratio, false as a finiteness statement. Step 3: (i) has a gap that
Lemma U closes for bounded complexity; (ii) holds only for very old levels and must allow resonant approximants. The chain of NON-RESONANT
algebraic pairs with bounded complexity is impossible (Lemma U, Corollary U2). What remains open is the same as before: medium complexity.

## 2. Lemma U: exact coincidences of bounded complexity are uniformly finite (every pair)

**Lemma U.** [proved, given [ESS]] Let 0 < a, b < 1/2 with log a/log b ∉ Q, λ > 0, N ≥ 2. The number of exact coincidences (J, K, c),
J, K ∈ Z, c finite with t(c) = N - 2 (strings that differ only by zeros at the end are identified), is at most B(N) := N·2^N·N^N·A(N, 2N)^N, A(n, r) = exp((6n)^{3n}(r+1)). B(N) does not depend on a, b, λ.

[ESS] J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, Linear equations in variables which lie in a multiplicative group, Ann. of Math. 155
(2002), 807–836, Theorem 1.1: if K is a field of characteristic 0, Γ ⊂ (K*)^n a subgroup of rank r and α_1,…,α_n ∈ K*, then
α_1x_1 + … + α_nx_n = 1 has at most A(n, r) solutions x ∈ Γ with no vanishing subsum Σ_{i∈I}α_ix_i, ∅ ≠ I ⊂ {1,…,n}.

*Proof.* G = ⟨a, b⟩ ⊂ R_{>0} is free abelian of rank 2 (a^u b^v = 1 ⇔ u log a + v log b = 0 ⇔ u = v = 0). An exact coincidence is
 Σ_{i∈{0}∪S} (1-a)ε_i a^{J+i} − Σ_{i∈{0}∪S'} λ(1-b)ε'_i b^{K+i} = 0,  ε_0 = ε'_0 = 1, ε_i, ε'_i ∈ {±1}, |S| + |S'| = N - 2, (*)
a vanishing sum of N terms ("a-terms" and "b-terms") with values in G times fixed coefficients.
(A) No non-empty set of a-terms alone has vanishing sum: with i_0 the smallest index, |Σ_{i∈I}ε_ia^i| ≥ a^{i_0}(1 − a/(1−a)) > 0 as a < 1/2.
Likewise for b-terms.
(B) Split the N terms of (*) into minimal vanishing subsums (blocks); each block contains an a-term and a b-term by (A), and has no
vanishing proper subsum. Order the terms (a-terms by exponent, then b-terms by exponent); the *signature* (number of a-terms, the signs)
takes ≤ N·2^N values and fixes all coefficients; the partition into blocks takes ≤ N^N values.
(C) For a block B with a chosen term x_0, the numbers x_k/x_0 (k ∈ B∖{0}) solve Σ(−γ_k/γ_0)(x_k/x_0) = 1 in G^{|B|−1} (rank 2(|B|−1)) with
no vanishing subsum (minimality). By [ESS] there are ≤ A(N, 2N) such ratio vectors.
(D) The ratio vector determines the exponents in the block: for an a-term a^{J+i_1} and a b-term b^{K+i_2} of B the ratio b^{K+i_2}a^{−J−i_1}
determines (J+i_1, K+i_2) because G is free on a, b; then every other ratio determines its exponent.
(E) The exponents and signs of all terms determine (J, K, c). Hence the count is ≤ N·2^N·N^N·A(N, 2N)^N. ∎

**Corollary U1 (immortal levels).** [proved] For every pair as in Lemma U, every λ > 0 and T ≥ 0, at most C(T) := Σ_{N≤T+2}B(N) levels J
carry an exact coincidence with t(c) ≤ T, and the total weight Σ2^{-t(c)} of these coincidences is ≤ C(T).
**Corollary U2 (no chain of bounded complexity).** [proved] In the chain of the note, every NON-RESONANT algebraic pair (a_i, b_i) carries
exact coincidences of complexity ≤ T of total probability ≤ C(T). So a chain with total probability K_i → ∞ needs unbounded complexity
(for every T at least 2^T(K_i − C(T)) coincidences of complexity > T) or resonant approximants. Algebraicity plays no role in this bound.
**Remark 2.1 (what the plan of the note needs).** The note lets the complexity l_0 grow like log K and needs a uniform bound l_0^C (or at
least o(2^{l_0})) for the number of exact coincidences of complexity ≤ l_0. Lemma U gives B(N) = exp(N(6N)^{3N}(2N+1))·…, far too large; we know
no uniform bound below 2^N. So the chain is refuted only for non-resonant pairs and bounded complexity. For integer bases the count is 0 (3.4), and in the exact
search of Section 6 it is 0 for eight non-resonant unit pairs. A polynomial bound would refute the chain completely (way (A) for exact
coincidences, i.e. W < ∞ uniformly in this sense); it is an S-unit counting problem for sums Σ±a^{n_i} = μΣ±b^{m_j} with a, b fixed. [open]

## 3. Resonance: the only known source of growing overlap counts, and its gaps

**3.1 The all-ones overlap.** [proved, elementary] For P, Q ≥ 1 let c*_{P,Q} have x-differences 1 at positions 0,…,P-1 and y-differences 1 at
positions 0,…,Q-1 (t = P+Q-2). Then U = 1 - a^P, V = 1 - b^Q. If a^P = b^Q (rational ratio) and λ = 1, c*_{P,Q} is an exact coincidence at
every (J,K) = (iP, iQ), i ≥ 0: infinitely many immortal levels of weight 2^{2-P-Q}; this is the exact overlap of Remark 3.3 of the first paper
(P^s = 0 for rational ratios). For an irrational pair with a^P/b^Q = 1+ε it is a near-coincidence at (iP, iQ) of depth ≥ log(1/(C max(i,1)|ε|))/log(1/a).

**3.2 Epochs.** [heuristic, explicit computation] Let P_k/Q_k be the convergents of log b/log a = 1/θ (so a^{P_k} ≈ b^{Q_k}), ε_k ≍ 1/Q_{k+1}. The progression of 3.1 gives
at scale n the weighted count ≍ 2^{-(P_k+Q_k)}·min(n, log(1/ε_k)/log(1/a))/P_k for n ≤ P_kε_k^{-1/2}, and ≍ 0 for n ≫ P_k/ε_k. The next
progression reaches count K only at n ≳ K P_{k+1}2^{P_{k+1}+Q_{k+1}}. Since P_kε_k^{-1/2} ≍ P_kQ_{k+1}^{1/2}, the scales between are not covered:
an exponential gap in every epoch, whatever the size of the partial quotients. This is why very Liouville ratios give sup E = ∞ (sheet item (6))
but not P^s = 0 (item (10)).
*With an exact coincidence of the pair.* If the pair itself has an exact coincidence e = (J_e, K_e, c) of weight w_e, then (J_e + iP_k, K_e + iQ_k, c)
are near-coincidences of depth ≥ log(1/(C max(i,1) ε_k))/log(1/a), now of weight w_e (Orponen-type mechanism; such pairs exist on the curve
λ_{J_eK_e} = U_c/V_c with every irrational ratio in the range of the curve). At the scale n ≍ Q_{k+1}/10 the levels J_e + iP_j alive at n are: for j = k only the last
≍ log(10P_k)/(P_k log(1/a)) of them, for j = k+1 only i = 0, for j < k none. So the weighted count there is (1 + o(1))·W, W = Σ_e w_e (sum over
all exact coincidences of the pair with J, K ≥ 0). By Lemma U the part of W of complexity ≤ T is ≤ C(T).

**3.3 Consequence for way (B).** [heuristic] A pair with P^s = 0 cannot come from resonance plus finitely many exact coincidences. It needs
either (B1) W = ∞, i.e. infinitely many exact coincidences with Σ2^{-t} = ∞ (then n_t ≥ 2^t/t² for infinitely many t, where n_t is the number of exact coincidences with t non-zero digits; if n_t < 2^t/t² for all large t, the sum converges),
or (B2) non-exact near-coincidences of medium complexity (or, for transcendental pairs, of bounded complexity at middle age) at all scales.
Example where (B1) is excluded completely: integer bases (3.4).

**3.4 Integer bases have no exact coincidences.** [proved] Let a = 1/β, b = 1/γ with integers β, γ ≥ 3, log β/log γ ∉ Q, λ = 1. Then there is no
exact coincidence with J, K ≥ 0. (For J, K ∈ Z this is false: a = 1/3, b = 1/5, δ_1 = −1 gives a^{-2}U_c = 4 = b^{-1}V_0. Only J, K ≥ 0 occur in the application.) *Proof.* The a-side is (β-1)Σ_{i=0}^{L} δ_iβ^{-(J+1+i)} (δ_0 = 1, δ_L ≠ 0). For a prime p | β the terms have the distinct
p-adic valuations -(J+1+i)v_p(β), so the sum has valuation -(J+1+L)v_p(β), and (β-1) is prime to p; for p ∤ β the valuation is ≥ 0. The same
holds for the b-side with K+1+L', γ. Equality forces (J+1+L)v_p(β) = (K+1+L')v_p(γ) for every prime p (both sides vanish for p ∤ βγ, and a
prime dividing exactly one of β, γ gives a contradiction), i.e. β^{J+1+L} = γ^{K+1+L'} with J+1+L ≥ 1, contradicting multiplicative
independence. ∎ So W = 0 for pairs like (1/8, 1/9) or (1/4, 1/6): for them the whole question is about NON-exact near-coincidences.

*Places with negative valuation.* [proved] Let a, b be algebraic, λ = 1, J, K ≥ 0, and v a finite place of Q(a,b). If there is an exact coincidence, then v(a) < 0 if and only if v(b) < 0, and in this case (J+1+L)v(a) = (K+1+L')v(b), L, L' the positions of the last non-zero digits. *Proof.* If v(a) < 0, then v(1−a) = v(a), and the terms δ_ia^i have different valuations, the smallest one at i = L; so the a-side has the valuation (J+1+L)v(a) < 0. If v(b) ≥ 0, the b-side has a valuation ≥ 0. ∎ Places with v(a) > 0 give no contradiction, and a, b need not be units: a = 1/10, b = 19/100 has the exact coincidence (1−a)² = 1−b at (0,0).

## 4. Step 1 made rigorous for every irrational ratio (along convergent denominators)

**Lemma 4.1.** [proved] Let θ ∉ Q and let q be a convergent denominator of θ (|θ - p/q| < 1/q², gcd(p,q) = 1). For every y ∈ R, M ∈ Z and
every arc I ⊂ R/Z: |#{M ≤ J < M+q : frac(Jθ+y) ∈ I} - q|I|| ≤ 3.
(This is the situation of the Denjoy–Koksma inequality, M. Herman, Publ. Math. IHÉS 49 (1979), p. 73. The constant 2 suffices.)
*Proof.* Jθ + y = c_0 + jp/q + jη with J = M+j, c_0 = Mθ + y, η = θ - p/q. The points frac(c_0 + jp/q), 0 ≤ j < q, are the q-grid c_0 + q^{-1}Z
(mod 1), each once; the actual points are displaced by jη, all in the same direction and by less than 1/q. An arc of length < 1/q contains at
most one grid point, so at most one point enters I and at most one leaves it; the grid count in I is q|I| ± 1. ∎

**Proposition G'.** [proved] Let 0 < a, b < 1/2, θ ∉ Q (no finite-type assumption), λ > 0, m_q = ⌊log q/(2s log(1/a))⌋. There is C(a,b,λ)
such that for every convergent denominator q ≥ q_0 of θ: Σ_{q<n≤2q} Σ_{J<n-c_1, n-J ≤ m_q} φ_{n-J}(ξ_J) ≤ Cq.
*Proof.* For m ≥ m_1, φ_m is continuous on R/Z, ∫φ_m ≤ Ca^{m(1-s)} and its total variation is ≤ Ca^{-ms} ([P5], Lemma 1 and proof of
Proposition G); for m < m_1, φ_m ≤ C. For fixed m the indices J = n - m, q < n ≤ 2q, form q consecutive integers, and ξ_J = frac(Jθ + log_γλ).
Koksma's inequality with Lemma 4.1 gives Σ_J φ_m(ξ_J) ≤ q∫φ_m + 3Var(φ_m) ≤ Cqa^{m(1-s)} + Ca^{-ms}. Summing over m ≤ m_q:
≤ Cq + Cm_1q + Cm_q q^{1/2} ≤ C'q. ∎

**Corollary G'.** [proved] Let 0 < a, b < 1/3, θ ∉ Q, λ > 0, ρ > 0, and Non(J,m) as in [P5] (configurations of depth m near-coincident at some
(J,K), K ∈ KK(J), with t(c) < ρ(m+m')). If liminf_{k→∞} q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J_λ≤J<n-m_{q_k}} Non(J, n-J) < ∞, then P^s(C_a+λC_b) > 0.
*Proof.* Theorem P of [P5] with H(n) = {J < J_λ}. Split L(n) into n - J ≤ m_q (window average ≤ C by Proposition G') and n - J > m_q, where by
the last claim of Lemma 1 of [P5] φ_{n-J}(ξ_J) ≤ C_λ(Den + Non)(J, n-J) and Den(J,m) ≤ C_9e^{-c_9m} by Lemma 5 of [P5] (every irrational θ,
a, b < 1/3). So the window averages of L(n) are bounded along a subsequence of k; by Markov's inequality at least q_k/2 indices n ∈ (q_k, 2q_k]
have L(n) ≤ Λ, and Theorem P applies. ∎
*Meaning.* For EVERY irrational pair with a, b < 1/3 (Liouville ratios included) the shallow part (Step 1 of the note) and the dense part are
harmless; only deep (depth > m_{q_k}) non-dense near-coincidences can make P^s vanish. [P5] had this for θ of finite type only.
**Corollary G''.** [proved] Same assumptions, M ≥ 1, and let I_M be the set of levels J that carry an exact coincidence with t(c) ≤ M
(|I_M| ≤ C(M) by Corollary U1). If liminf_{k→∞} q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J_λ≤J<n-m_{q_k}, J∉I_M} Non(J, n-J) < ∞, then P^s(C_a+λC_b) > 0.
*Proof.* As for Corollary G', with H(n) = ({J < J_λ} ∪ I_M) ∩ [0, n-c_1), so |H(n)| ≤ J_λ + C(M) for all n. ∎

**Corollary G\* (hostile auditor).** [proved; checked by the integrator] Let 0 < a, b < 1/3, s < 1, θ ∉ Q, λ > 0, c_0 > 0, ρ > 0, and let 𝓛 be a finite set of levels. If liminf_k q_k^{-1} Σ_{q_k<n≤2q_k} Σ_{J_λ≤J<n−c_0 log q_k, J∉𝓛} Non_ρ(J, n−J) < ∞, then P^s(C_a+λC_b) > 0.
*Proof.* Non_ρ does not increase if ρ decreases, so we may assume ρ ≤ 1/2 and (1+θ)H(ρ) ≤ min((1/2)log(1/a), 1/(2c_0)), H the entropy function. By Corollary G'' (whose proof allows any finite set of levels in place of I_M) only the depths m_q < m ≤ c_0 log q have to be added, q = q_k. If a configuration c is near-coincident at (J,K), then ξ_J lies in an arc of length 2C_6a^m that depends on c only ([P5], Section 6 (i)). By Lemma 4.1 this happens for at most 2C_6qa^m+3 of the q consecutive indices J = n−m. There are at most N_1 integers K for each J, and binom(m+m',t)2^t configurations with t(c) = t. So Σ_JNon_ρ(J,m) ≤ N_1(2C_6qa^m+3)Σ_{t<ρ(m+m')}binom(m+m',t) ≤ C(qa^{m/2}+q^{1/2}), and the sum over m ≤ c_0 log q is ≤ C'q. ∎
So the assumption "θ of finite type" in item (13)(iii) of the sheet can be dropped, if N runs through the denominators of the convergents of θ.

## 5. Assessment: which way is right

**Answer to the coordinator's question: (A) is the right way [heuristic]; (B) in the proposed form is refuted for chains of non-resonant pairs of bounded complexity [proved]; for resonant approximants [heuristic].**
1. A chain of non-resonant pairs with exact coincidences of bounded complexity carries total probability ≤ C(T) (Lemma U, Corollary U2) — for every
pair, algebraic or not. [proved]
2. Resonant approximants (Liouville ratios): every progression of resonance type, for every P/Q, contributes O(1) at the scales n ≍ Q_{k+1}/10,
because |Q/θ - P| ≥ ||Q_k/θ|| ≍ 1/Q_{k+1} for all Q < Q_{k+1}; what survives there is W, the weight of the exact coincidences of the pair itself.
[heuristic, explicit for the all-ones configurations; Section 3.2]
3. Integer bases have W = 0 (3.4); unit-type pairs have W < ∞ unless the S-unit equations with ±1 coefficients have, for infinitely many lengths N,
more than about 2^N solutions — not excluded by [ESS], but no mechanism is known. [proved / heuristic]
4. Parameter count: a deep non-exact near-coincidence of depth m at level ≍ m confines (a, b) to a strip of width a^m about a curve; K of them
at one scale confine it to ≲ (number of choices)^K pieces of area ≲ a^{2m}; for weights ≥ 2^{-t} with t < ρm the number of choices is
≤ e^{H(ρ)(1+θ)m}. So pairs with weighted deep count ≥ K at all scales form a set without generic points; it can only contain pairs carrying
infinitely many algebraic identities. [heuristic]
**What would suffice for (A)** (every irrational pair, a, b < 1/3): by Corollary G'', bounded window averages, along the convergent
denominators, of the DEEP NON-DENSE near-coincidences at the levels outside I_M (the ≤ C(M) levels with sparse exact coincidences are removed). For algebraic pairs [P5] reduces this to medium complexity; for transcendental
pairs bounded complexity at middle age (depth ≍ age) is also open, since Matveev's theorem is not available.
**What (B) would need:** a pair with W = ∞, or a structured family of non-exact near-coincidences of medium complexity at every scale.
Neither is in sight; resonance, chains and Liouville ratios all fail at the ends of the epochs.

## 6. Numerical experiment suggested in the note (exact arithmetic)

[numerical] `code/exact_search.py` searches exact coincidences (λ = 1) in exact integer arithmetic of Z[e], e = 2cos(2π/7), e³+e²-2e-1 = 0,
for pairs of units built from w = 2 - e² = 0.4450 and v = e² - 1 = 0.5550 (independent units; 1 - w = v, so w is an exceptional unit — the
most favourable case for S-unit identities). Control: the RESONANT pair a = v², b = v³ (a³ = b²): the search finds exactly the all-ones
coincidences c*_{3,2} at (J,K) = (0,0), (3,2), (6,4), (9,6), (12,8) (3.1), and nothing else (J ≤ 12, at most 2+2 digit changes within 8 positions).
Non-resonant pairs (s in brackets): (w, v⁹) (0.987): J ≤ 40, positions ≤ 40, ≤ 2 changes on the a-side, K ≤ 8, ≤ 2 changes within 12 positions on
the b-side; and J ≤ 25 with ≤ 3+3 changes: NO exact coincidence. (w², v³) (0.82), (w², v⁴) (0.72), (v², w³) (0.87), (w³, v²) (0.87),
(wv, v⁴) (0.79), (w²v, v³) (0.71), (v³, w²) (0.82): levels ≤ 30, ≤ 2+2 changes within 30/25 positions: NO exact coincidence.
So for these unit pairs, as for integer bases (3.4), exact coincidences of small complexity do not occur at all in the searched range.
This is a statement about these eight pairs only. (Evidence. The pair (1/10, 19/100) has an exact coincidence, and there are units with exact coincidences at four levels, see the hostile audit of part 1, addition to Section 6.)

## 7. Why Orponen's zero-packing construction does not transfer

[heuristic, explicit; our reading of the construction] Orponen (Nonlinearity 26 (2013), arXiv:1212.4813) uses the maps x/4, (x+1)/4, (x+u)/4 with u = Σ_j 4^{-λ_j},
λ_{j+1} = λ_j³. At stage k the translation u_k = Σ_{j≤k}4^{-λ_j} ∈ 4^{-λ_k}Z produces exact overlaps with period ≍ λ_k, and the error
u - u_k ≍ 4^{-λ_{k+1}} is the SAME relative error at every level, because all maps have the same ratio. So a coincidence born at any level J
survives λ_{k+1} further scales, and at every scale n ≥ λ_{k+1} the levels in the window [n - λ_{k+1}, n] carry ≍ λ_{k+1}/λ_k overlaps: the
count tends to infinity at ALL scales.
For C_a + C_b with irrational ratio the relative scale λ_J = λ b^K/a^J rotates. Along a resonance progression J_0 + iP_k (a^{P_k} = b^{Q_k}(1+ε_k))
the error is λ_{J_0}((1+ε_k)^i - 1) ≍ iε_k: it GROWS linearly along the progression, so the depth log(1/(iε_k))/log(1/a) decreases. This
linear drift is exactly what produces the gaps of Section 3.2: for a progression of weight 1 through an exact coincidence, at the scales n between
a^{KP_k}P_{k+1} and KP_{k+1} the count of stage k has fallen below K and stage k+1 has not yet reached K. The only levels that do not drift are the exact coincidences of the pair itself, and those have
total weight W. (A construction in Orponen's style would need a homogeneous direction of the rotation, which does not exist for θ ∉ Q.)

## Fixes of version 2 (numbers of the hostile audit of part 1)
1: Corollary U2, Section 3.3. 2: Section 3.4 and the definition of W, "J, K ≥ 0". 3: status line, Remark 2.1, Section 5. 4: sentence after 3.4, now with statement and proof. 5: Section 1, unconditional probabilities. 6: Lemma U (zeros at the end), 3.1, Step 3(i), 3.2. 7: "would suffice", Denjoy–Koksma, last sentence of Section 6. Added: Corollary G\*. The standing assumption s < 1 of Section 0 is needed in Proposition G' (blind reconstruction, Claim 5).
