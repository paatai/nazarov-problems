Curated by Paata Ivanisvili

# N141 / N142 (A7): blind reconstruction of the statements in blind_inputs/n141_A7_blind_statements.md

Started Tuesday 29 December 2026, 10:30 PM PT. Read: the statements, the sheets N141 and N142 (state of 22 December). The older targets 1–6 are not in this checkout. Not opened: duality-coefficient-problem-7 (both places), duality-coefficient-problem-8 (newer, not on the list), n141_A7_audit*.

| Claim | Status | Level |
|---|---|---|
| A | PROVED (Sections 1–3; infinite J with D) | 1 |
| B | PROVED (Sections 17, 19) | 2 |
| C | PROVED (Sections 17, 18) | 2 |
| D | PROVED (Section 4) | 1 |
| E | PROVED (Section 6) | 1 |
| F | PROVED (Section 7) | 1 |
| G | PROVED, with C·C_0⁶c^{−3} (Section 13) | 1 |
| H1 | PROVED (Section 11) | 1 |
| H2 | PROVED (Section 12) | 1 |
| H3 | PROVED (Section 10) | 1 |

**Summary (11:50 PM PT, 29 December 2026).** All ten claims are proved. Level 1 (from the statements alone): A, D, E, F, G, H1, H2, H3. Level 2 (with the hints in blind_inputs/n141_A7_level2_hints.md; the lemmas of Hints 2 and 3 are proved here): B in Sections 17, 19 and C in Sections 17, 18, with exactly the claimed bounds. G comes out with a better constant (C·C_0⁶c^{−3}). No claim and no hint was found to be false. I rechecked the main steps of each proof once after writing; there was no complete second reading and no second reader. Sections 5, 14, 15, 16 are the earlier attempts at B and C; they are superseded and not used (except the remark at the end of Section 16).

External results used: UMD spaces are reflexive (A, infinite J); Krein–Šmulian (D); Pisier's factorization through L_{p,∞} (H1); 2-concavity of lattices of cotype 2, renorming theorem of Lindenstrauss–Tzafriri (H2); 2-uniform convexity of L^{4/3} (H3); Haagerup's noncommutative little Grothendieck theorem and Haagerup's L¹(𝓜) (G); the criterion of Step 1 in the proof of item (ix) on the sheet N141 (G); Brouwer's theorem (Lemma 17.3); Nelson's hypercontractivity and Doob's inequality (B); Helly's theorem (C).

Weakest places for a checker: Lemma 1 (iii)–(iv) (entropy, coupling, summation by parts); the estimate E|D|² ≤ 16T in Section 6; the order of the choices k_l, δ_l, T, Λ in Section 7; step (6) in Section 13 (functional calculus of the commuting left and right multiplications on L¹(𝓜)); the minimax over w in Section 12(a); for B: Lemma 19.1 and the summation of the error term over all indices j in Section 19.

Numerical checks (small dimensions, /tmp only): inequalities (2)–(5) of Section 13 for 1500 random matrix triples of size ≤ 6: no violation, and max ‖Fh‖_1/‖V*h+hV‖_1 = 0.69 in (6). Lemma 1 for 12 random polytopes in R⁹ (c ≈ 0.71–0.76): E N(εb) ≥ 1.29·c²|b| for the tested b. The c tested is far from 0, so this does not test the order c². Lemma 17.3: no violation in 44 random cases (m ≤ 8); in 16 further cases the plain iteration did not converge (the lemma only claims existence). Lemma 17.2: 3 small simulations with constant τ, the occupation times stay below 12 % of the bound for the mean.

Notation: N(y) = ‖Σy_jx_j‖ for finitely supported y; ε_j independent random signs. (B) gives N(y) ≤ |y| (duality), (D_c) says max_± N((±b_j)) ≥ c|b| (real scalars), in particular N(e_j) ≥ c.

## 1. Lemma 1 (from the best sign to the mean over the signs)

**Lemma 1.** Real scalars, (B), (D_c). For all finitely supported b: E N((ε_jb_j)) ≥ c²|b|/C.
*Proof.* Let b_1 ≥ b_2 ≥ … ≥ b_n > 0, |b| = 1, p = c²/C_1 (C_1 = 40 is enough).
(i) If b_1² > p/4, then E N(εb) ≥ N(b_1e_1) ≥ c√p/2 = c²/C (mean over the other signs, convexity).
(ii) Let now all b_j² ≤ p/4. Let S be a random set that contains every j independently with probability p, and s^S ∈ {±1}^S signs with N(s^Sb_S) ≥ c|b_S|. Let ν be the law of the sign vector ε which is s^S on S and uniformly random off S. By convexity E_νN(εb) ≥ E N(s^Sb_S) ≥ cE|b_S| ≥ 0.89c√p, since Y = |b_S|² has EY = p, EY² ≤ p² + pΣb_j⁴ ≤ 5p²/4 and E√Y ≥ (EY)^{3/2}(EY²)^{−1/2}.
(iii) *Comparison of ν with the uniform law.* The density of the first n coordinates is D_n(ε) = E_S2^{|S∩[n]|}1{ε = s^S on S∩[n]}, and E D_n² ≤ E_{S,S'}2^{|S∩S'∩[n]|} = (1+p²)^n, whatever the signs s^S are. So the relative entropy of the first n coordinates is ≤ ln E D_n² ≤ p²n. By the chain rule, with m_j = E_ν(ε_j | ε_1,…,ε_{j−1}), Σ_{j≤n}E_νm_j² ≤ 2p²n for every n.
(iv) *Coupling.* Given ε with law ν, construct ε' coordinate by coordinate: ε'_j = ε_j, except that ε'_j = −ε_j with probability |m_j|/(1+|m_j|) if ε_j = sign m_j. Then ε' is uniform (each ε'_j is uniform given the past of ε, ε'), and P(ε'_j ≠ ε_j | ε) ≤ |m_j|. Let g be a norming functional of N at εb, so |g| ≤ 1 by (B). N(εb) − N(ε'b) ≤ Σg_jb_j(ε_j−ε'_j), hence
 E_νN(εb) − E N(ε'b) ≤ 2E Σ_j|g_j|b_j|m_j| ≤ 2(Σ_jb_j²E_νm_j²)^{1/2} ≤ 2√2·p|b|,
the last step by summation by parts, because b_j² is decreasing and the partial sums of E m_j² are ≤ 2p²n.
So E N(ε'b) ≥ 0.89c√p − 2√2p ≥ c²/C. ∎

**Complex scalars.** Replace x_j by Re x_j on X as a real space. (B) remains; (D) holds with 2c/π (rotate f and average: the mean of |Re(e^{iθ}w)| is 2|w|/π); x ↦ Re x is a real isometry of X*; and |Re z_j + Re x_j(F)| ≥ a_j is more than needed. So in A–F and H1 it is enough to treat real scalars.

## 2. Lemma 2 (a process if the problem is not solvable)

Let J = {1,…,m}, all a_j > 0, |a| ≤ 1, z ∈ R^m, K = closure of {(x_j(f)): ‖f‖ ≤ 1}, so N = h_K. Suppose no v ∈ ΛK has |z_j+v_j| ≥ a_j for all j.
For τ ∈ {±1}^m the compact convex set ΛK and {v: τ_j(z_j+v_j) ≥ a_j ∀j} are disjoint; a strictly separating functional has the form (τ_jb_j), b = b^τ ≥ 0, and ΛN(τb) < Σb_j(a_j − τ_jz_j). Normalize Σa_jb_j = 1.
Let τ(t) be the Markov chain that flips τ_j with the rate b_j^τ/a_j, Z(t) = (τ_j(t)a_j). Its drift is −2τb^τ. P(t) = Στ_j(t)a_jz_j has the drift −2Σb_jτ_jz_j. So
 (2.1) N(drift of Z) ≤ (2/Λ)(1 + ½·drift of P); quadratic variation Σ|ΔZ|² with the constant rate Σ(b_j/a_j)(2a_j)² = 4.
P is bounded, so among many consecutive time windows of length Λ there is one, [s,s+Λ], with E[P(s+Λ)−P(s)] ≤ Λ, and there E∫N(drift) ≤ 3. (Shift time: s = 0; the initial state is random.) Stop at σ = min(Λ, first time with ∫_0^tN(drift) ≥ 10): P(σ < Λ) ≤ 0.3, Eσ ≥ 0.7Λ. W = Z − Z(0) − ∫drift is a martingale, N(W(t∧σ)) ≤ 12 (N(Z) ≤ |a| ≤ 1).

## 3. Proof of A

*Finite J, real scalars.* If the problem is not solvable with the bound Λ (first with the closure K and (1+η)a_j instead of a_j; then an approximation gives F ∈ X), take W, σ from Lemma 2 and a fine partition of [0,Λ]; dW_k are the increments of W(·∧σ). UMD (also after averaging over the signs): E N(Σε_kdW_k)² ≤ β²·144. The drift contributes at most ΣN(dD_k) ≤ 10. When the partition is refined we get, with the jumps ΔZ_i of Z before σ,
 E N(Σ_iε_iΔZ_i)² ≤ 288β² + 200.
Given the path, Σ_iε_iΔZ_i = (2a_jR_j)_j with independent symmetric R_j. Lemma 1 (conditionally on the |R_j|) and Khinchine–Kahane in ℓ² give E_εN(Σε_iΔZ_i) ≥ (c²/C)(Σ_i|ΔZ_i|²)^{1/2}. Hence 288β²+200 ≥ (c⁴/C)·E Σ_{i≤σ}|ΔZ_i|² = (c⁴/C)·4Eσ ≥ (c⁴/C)Λ, that is **Λ ≤ Cβ²c^{−4}**.
Only E N(Σε_kdW_k)² ≤ β_+²E N(ΣdW_k)² was used. *Infinite J:* UMD spaces are reflexive; use D. *L(K):* X = span K with the unit ball K, x_j = coordinates, c = d(K). ∎

## 4. Proof of D

J countable, J_n ↑ J finite, F_n the solutions. The restrictions φ_n = F_n|_Z ∈ Z* have norm ≤ C_*; Z is separable, so a subsequence converges weak* to φ ∈ Z*, ‖φ‖ ≤ C_*, and |z_j+φ(x_j)| ≥ a_j for all j. The unit ball of Z is weakly compact in X*, hence weak* compact; by Krein–Šmulian Z is weak* closed, so Z = (X/Z_⊥)*, Z_⊥ = {F ∈ X: x(F) = 0 ∀x ∈ Z}. X/Z_⊥ is reflexive with Z, so φ is given by a coset F+Z_⊥ of norm ‖φ‖ ≤ C_*; it contains F with ‖F‖ ≤ C'. ∎

## 5. B and C: first attempt, tools and failures (superseded by Sections 17–19)

**5.1 [proved] Dual form with an entropy penalty.** Let J be finite, Σa_j² = 1, λ = 4ln(1/V). If no F with ‖F‖ ≤ Λ has Σ{a_j²: |z_j+x_j(F)| < a_j/2} ≤ V, then for every τ ∈ {±1}^m there is w = w(τ) ≥ 0, Σa_j²w_j = 1, with
 ΛN((τ_ja_jw_j)) + λ^{−1}Σa_j²w_jln w_j ≤ ¾ − Σa_jw_jτ_jz_j.
(The convex function λ^{−1}lnΣa_j²exp(λ(1−τ_ju_j/a_j)) of F is > ¼ on the ball; it is the supremum over w of linear functions minus entropy; minimax.) The same with (V/2)max w_j in place of the entropy term. The chain of Lemma 2 with the rates w_j(τ) has the drift −2(τ_ja_jw_j) and the quadratic variation 4 per unit time.
**5.2 [proved] A Gaussian vector in X.** By Lemma 1 (Gaussian version), minimax and the definition of κ: there is a Gaussian vector G with values in X/Z_⊥, E‖G‖² ≤ κ², and std(x_j(G)) ≥ c²a_j/C for all j. (φ: R^m → ball of X with E[g_jx_j(φ(g))] ≥ c²a_j/C for all j; G = Σg_iE[g'_iφ(g')]; κ passes to the predual by duality.) G alone gives failing mass ≤ V only with the norm Cκc^{−2}/V.
**5.3 [fails: why]** (a) Potentials Σa_j²ψ(u_j/a_j) with symmetric steps ±h: the total mass near 0 is not reduced if the numbers u_j/a_j are spread out (invariance of Lebesgue measure). (b) Projection to the first chaos of the chain: rates that are large at rare random times lose a factor 1/V. (c) Chain rule for the information between the flipped index and the noise: the error κ√ln(1/V) exceeds the gain c².
**5.4 [heuristic]** The form of the claims suggests the inequality N((τ_ja_jw_j)) ≳ c⁴/(κ(1+entropy)^{1/2}) on average along the chain, and κ_eff ≤ Cc^{−2}(ln(e/V))^{1/2} for B.

## 6. Proof of E

Real scalars (complex: Section 1; for (b) ‖Re x_j‖ = ‖x_j‖). N_0(y) = ‖Σy_jx_j‖ ≤ N(y) ≤ AN_0(y)^{1−θ}|y|^θ ≤ A|y|, because N_0 ≤ |·| by (B). Let T ≥ 1 and suppose that the problem for some (a,z), |a| ≤ 1, a_j > 0, is not solvable with the bound Λ. Take the chain of Lemma 2, but on a window of length T (instead of Λ): there E∫N_0(drift)dt ≤ 3T/Λ, the quadratic variation has the rate 4, and σ = min(T, first time with ∫_0^tN_0(drift) ≥ 30T/Λ) has P(σ<T) ≤ 0.1, Eσ ≥ 0.9T. Let D = ∫_0^σ drift, W = Z(σ) − Z(0) − D.
**The point:** W is a stopped martingale, so E|W|² = 4Eσ ≤ 4T, and |Z(σ)−Z(0)| ≤ 2; hence **E|D|² ≤ 2·4T + 2·4 ≤ 16T**, although |b^τ| is not bounded. Together with N_0(D) ≤ 30T/Λ (always) and Hölder's inequality
 E N(D)² ≤ A²(30T/Λ)^{2(1−θ)}(16T)^θ, and N(Z(σ)−Z(0)) ≤ 2A.
 (6.1) E N(W)² ≤ 8A² + 2A²(30T/Λ)^{2(1−θ)}(16T)^θ ≤ CA² if Λ = 30·T^{1/(1−θ)}
(then (T/Λ)^{2(1−θ)}T^θ ≤ 30^{−2(1−θ)}T^{−2θ+θ} ≤ 1).
Take a partition of [0,T] with mesh → 0 (the chain is fixed; it has finitely many states, so its drift is bounded): dW_k = ΔZ over the interval − drift part, and the drift parts contribute to Σε_kdW_k and to ΣN(dW_k)² only o(1).
(a) (D_c): as in Section 3, with N ≥ N_0 and Lemma 1, β_+²CA² ≥ E N(Σ_iε_iΔZ_i)² ≥ (c⁴/C)·4Eσ ≥ (c⁴/C)T. So T ≤ T_a := CA²β_+²c^{−4}; the problem is solvable with the bound 30(2T_a)^{1/(1−θ)}.
(b) ‖x_j‖ ≥ c: γΣ_iE N(ΔZ_i)² ≤ E N(W)² ≤ CA², and N(ΔZ_i) ≥ N_0(ΔZ_i) ≥ c|ΔZ_i|. So γc²·4Eσ ≤ CA², T ≤ CA²γ^{−1}c^{−2}; bound (CA²γ^{−1}c^{−2})^{1/(1−θ)}. (β_+ ≥ 1 and γ ≤ 1, so these T are ≥ 1.) ∎
Here the constant 30 is absorbed: 30·(2T_a)^{1/(1−θ)} ≤ (60T_a)^{1/(1−θ)}.

## 7. Proof of F

Real scalars, all a_j > 0. T ≥ 1 and Λ are fixed later (they depend on A, θ, β_+ or γ, b, c only).
**Levels.** Choose k_0 < k_1 < … and J_0 = {1..k_0}, J_l = {k_{l−1} < j ≤ k_l}, a'_j = 2^la_j on J_l. Put N^{(l)}(y) = ‖Σy_jT_{k_l}^*x_j‖, N_l = N_{k_l,M}. Since V_{k_i} is finite-dimensional and Σ_j|x_j(T_{k_i}v)|² ≤ ‖v‖², Σ_j‖T_{k_i}^*x_j‖² < ∞. So inductively we get |a'|² ≤ 2 and
 (7.1) N^{(i)}(y) ≤ δ_l|y| for supp y ⊂ J_l, l ≥ i+2, with δ_l > 0 as small as we like (after T, Λ, θ).
**The map.** 𝓑 = ΠBall(V_{k_l}) (compact, product topology), Sv = Σ_l2^{−l/4}T_{k_l}v_l: 𝓑 → X is continuous for the norm and ‖Sv‖ ≤ 7. It is enough to find for every M = k_I some v ∈ 𝓑 with |z_j+Λx_j(Sv)| ≥ a_j, j ≤ M: these sets are compact and decreasing in M.
**The chain.** Suppose there is no such v for some M. The support function of {(x_j(Sv))_{j≤M}} is N_S = Σ_l2^{−l/4}N^{(l)}. As in Lemma 2: ΛN_S(τb) < Σb_j(a_j−τ_jz_j), Σa_jb_j = 1; now Z = (τ_ja'_j), rates b_j/a'_j, drift −2τb. On a window of length T: E∫N^{(l)}(drift) ≤ 3·2^{l/4}T/Λ. The quadratic variation on J_l has the rate 4·2^lq_l, q_l = Σ_{J_l}a_jb_j, Σq_l = 1; T_l := E∫_0^Tq_l, ΣT_l = T. Let σ_l be the first time with ∫N^{(l)}(drift) ≥ C_22^{3l/8}T/Λ (or T); P(σ_l<T) ≤ η_l, Ση_l ≤ 0.1. W_l = Z(σ_l)−Z(0)−D_l.
**Upper bound.** Let D' be the part of D_l on J_0∪…∪J_{l+1}. E|D'|² ≤ 16 + 8Σ_{i≤l+1}2^iT_i, and E|(D_l)_{J_i}|² ≤ 16+8·2^iT. By (7.1) the parts of D_l on J_i, i ≥ l+2, contribute to N^{(l)} and to N_l (≤ A(N^{(l)})^{1−θ}|·|^θ on each J_i) as little as we like. Hence, with X = T/Λ,
 E N_l(W_l)² ≤ CA² + CA²[C2^{3l/4}X²]^{1−θ}[16+8Σ_{i≤l+1}2^iT_i]^θ.
Multiply by 2^{−l}, sum over l and use Hölder's inequality with the exponents 1/(1−θ), 1/θ:
 (7.2) Σ_l2^{−l}E N_l(W_l)² ≤ CA² + CA²(CX²Σ_l2^{−l/4})^{1−θ}(Σ_l2^{−l}[16+8Σ_{i≤l+1}2^iT_i])^θ ≤ CA²(1 + (CX²)^{1−θ}(CT)^θ) ≤ C'A², if Λ = (C_3T)^{1/(1−θ)}.
**Lower bound (a).** Omit the coordinates j > k_l (convexity in the signs). By the hypothesis on T_{k_l} and Lemma 1 in X, E_εN^{(l)}(Σε_iΔZ_i) ≥ b(c²/C)(Σ|ΔZ_i|²)^{1/2}, the sum over the flips of coordinates j ≤ k_l before σ_l. So E N_l(Σε_kdW_{l,k})² ≥ (b²c⁴/C)·4·2^lE∫_0^{σ_l}q_l − o(1), and since q_l ≤ 1, Σ_lE∫_0^{σ_l}q_l ≥ T − TΣη_l ≥ 0.9T. With β_+ and (7.2): (b²c⁴/C)T ≤ β_+²C'A².
**(b)** In the same way γb²c²·4·2^lE∫_0^{σ_l}q_l ≤ E N_l(W_l)², so T ≤ CA²γ^{−1}b^{−2}c^{−2}.
So with T = twice this bound there is a contradiction, and F = ΛSv has the norm ≤ 7Λ ≤ (CT)^{1/(1−θ)}. ∎

## 8. Proposition F′ (E for countable J, X arbitrary) [proved, sketch with all steps]

**F′.** (B); N a seminorm on the space c_00 of finitely supported real sequences, N_0 ≤ N ≤ AN_0^{1−θ}|·|^θ, ‖x_j‖ ≥ c, γ(N) > 0. Then the coefficient problem is solvable for the whole countable system with the bound (CA²γ^{−1}c^{−2})^{1/(1−θ)}. (Same with (D_c) and β_+, bound (CA²β_+²c^{−4})^{1/(1−θ)}.)
*Proof.* As in Section 7 with finite-dimensional subspaces V_l ⊂ X instead of the T_{k_l}; only the upper bound changes. Choose y*_j ∈ (c_00,N)* with N*(y*_j) ≤ 1, y*_j(e_j) = N(e_j) ≥ c. For the level l let Y be the compensated sum of (ΔZ_i)_j·y*_j over the flips of coordinates j ≤ k_l before σ_l. Y is a martingale in the finite-dimensional space 𝒴_l = span{y*_j: j ≤ k_l}; the dual form of the inequality for γ gives E N*(Y)² ≤ γ^{−1}G_l, G_l = E Σ|ΔZ_i|² (these flips), and E⟨Y,W_l⟩ = EΣ⟨ΔY_i,ΔZ_i⟩ ≥ cG_l.
Upper bound for ⟨Y,W_l⟩ = ⟨Y,Z−Z(0)⟩ − ⟨Y,D_l⟩: the first term is ≤ N*(Y)·CA. For the second one: N ≤ A(ρN_0 + ρ^{−(1−θ)/θ}|·|) for every ρ > 0; by Hahn–Banach every Y ∈ 𝒴_l is Y_1+Y_2 with |Y_1(y)| ≤ AρN*(Y)N_0(y), |Y_2|_{ℓ²} ≤ Aρ^{−(1−θ)/θ}N*(Y). Y_1 is given by an element of X**; its coefficient sequence lies in the weak closure in ℓ² of the coefficient sequences of the elements of X of norm ≤ AρN*(Y), a convex set, so by Mazur's theorem in the norm closure. By compactness of the unit ball of 𝒴_l these elements can be taken in one finite-dimensional V_l ⊂ X, with an error ≤ ε_lN*(Y) in ℓ². The coefficients of 𝒴_l and of V_l beyond k_{l+1} are as small as we like (choose k_{l+1} after 𝒴_l, V_l). Optimizing in ρ (one value for each l) we get the same bound as before: |E⟨Y,D_l⟩| ≤ (E N*(Y)²)^{1/2}·CA·[C2^{3l/4}X²]^{(1−θ)/2}[16+8Σ_{i≤l+1}2^iT_i]^{θ/2} + small. So γc²G_l ≤ CA²(1+…) and the summation (7.2) applies. For β_+ take for Y the image of a norming functional of Σε_iΔZ_i under the adjoint of W ↦ Σε_kdW_k. ∎

## 9. Plan for G, H (first strategy)
G: Z ⊂ (self-adjoint functionals), noncommutative little Grothendieck gives a state ω and a Hilbert norm |·|_H ≤ C C_0|y|. Commutative case: Nazarov's function s, s″(u) ≈ 1/(1+u²), is ≈ ∫_1^∞(√(u²+r²)−r)dr/r². So try W(φ) = ∫_1^∞(tr(φ²+r²D²)^{1/2} − r)dr/r²: convex, 1-Lipschitz for the trace norm. The exponent 6 suggests a lower bound of the second derivative by ‖h‖_{1/2}² (Hölder in S_{1/2}) and ‖h‖_1 ≤ ‖h‖_{1/2}^{1/3}|h|_2^{2/3}.
H: apply E, F, F′ with N = L^p(L^p(E))-type norms.

## 10. Proof of H3
g_j = P'ψ_j; for f ∈ X: x_j(f) = ∫(Pf)ψ_j = ∫fg_j; G_y = Σy_jg_j ∈ P'L², ‖G_y‖_2 ≤ |y|, N_0(y) = sup{|∫fG_y|: f ∈ X, ‖f‖_∞ ≤ 1}.
*Claim:* for η > 0 there is g ∈ L² with P'g = G_y, ‖g‖_1 ≤ N_0(y)+η. In the normed space (L²,‖·‖_1) the distance of G_y to ker P' is the supremum of |∫fG_y| over f ∈ L^∞, ‖f‖_∞ ≤ 1, f ⊥ ker P' (Hahn–Banach); ker P' is the bilinear annihilator of PL², so f ∈ PL² ∩ L^∞ = X. ∎
So ‖G_y‖_{1,∞} ≤ C_1N_0(y), and with N(y) = ‖G_y‖_{4/3} ≤ C‖G_y‖_{1,∞}^{1/2}‖G_y‖_2^{1/2} ≤ CC_1^{1/2}N_0^{1/2}|y|^{1/2}, N_0 ≤ ‖G_y‖_1 ≤ N. L^{4/3} is 2-uniformly convex, so γ(N) ≥ c_0. E(b) with θ = ½, A = CC_1^{1/2}: bound (CC_1c^{−2})² for finite J. The unit ball of X is weak* compact in L^∞ (PL² is weakly closed in L²) and x_j is weak* continuous: countable J follows. ∎

## 11. Proof of H1
(a) R: Z → L¹(ν;E), u(y) = Σy_jRx_j, ‖u(y)‖ ≤ C_0|y|. For y_1,…,y_n ∈ ℓ²: ∫max_k‖u(y_k)‖_E dν ≤ E‖Σε_ku(y_k)‖_{L¹(E)} ≤ C_0(Σ|y_k|²)^{1/2}. By Pisier's factorization theorem (Math. Ann. 276 (1986), Thm 1.1; Maurey–Nikishin), applied to the functions ‖u(y)‖_E, |y| ≤ 1, there is φ ≥ 0, ∫φdν = 1, with ‖u(y)/φ‖_{L^{2,∞}(φν;E)} ≤ CC_0|y|. Put N(y) = C_0‖u(y)/φ‖_{L^{4/3}(φν;E)}. Then N_0 ≤ C_0‖u(y)‖_1 ≤ N and N ≤ CC_0(C_0N_0)^{1/2}(C_0|y|)^{1/2} = CC_0²N_0^{1/2}|y|^{1/2}. L^{4/3}(E) is UMD, β_+(N) ≤ C(E). E(a), θ = ½: bound (C(E)C_0⁴c^{−4})² = C(E)C_0⁸c^{−8}. ∎
(b) Y is reflexive, X* = measures with values in Y*, Y* has the Radon–Nikodym property; so x_j = G_jν, G_j ∈ L¹(ν;Y*), ν one probability measure, and φ exists as in (a) (C_0 = 1, E = Y*). F(a): V_k = ℓ^∞_n(Y_k), Y_k ⊂ Y finite-dimensional, T_kv = Σ_iχ_iv_i with a partition of unity (χ_i) on T. ‖T_k‖ ≤ 1; for a fine partition and large Y_k, ‖T_k^*x‖ ≥ ½‖x‖ on span{x_1..x_k}. T_k^*x_j = (∫χ_iG_jdν|_{Y_k})_i ∈ ℓ¹_n(Y_k^*). With φ_i = ∫χ_iφdν put N_{k,M}(y) = ‖(Σy_jT_k^*x_j)_i/φ_i‖_{L^{4/3}(φ_i;Y_k^*)}. The averaging operator is a contraction of L¹ and (up to C) of L^{2,∞} with these densities, so the two-sided estimate holds with θ = ½, A = C, and β_+(N_{k,M}) ≤ C(Y) because β(Y_k^*) = β(Y_k) ≤ β(Y). Bound C(Y)c^{−8}. ∎

## 12. Proof of H2
(a) A Banach lattice of cotype 2 is 2-concave (Maurey) and order continuous; the finitely many g_j = Rx_j lie in an ideal with weak unit, a Köthe function space Y on some (Ω,ν); after renorming the 2-concavity constant is 1. Then ‖f‖_Y = inf_w(∫f²/w)^{1/2}, w in a convex set 𝒲 (the positive unit ball of the dual of the 2-concavification of Y*). u(y) = Σy_jg_j satisfies ‖(Σp_ku(y_k)²)^{1/2}‖_Y ≤ KC_0(Σp_k|y_k|²)^{1/2} (Maurey–Khinchine, 2-concavity). As ∫(Σp_ku(y_k)²)/w is convex in w, minimax gives one w ∈ 𝒲 with (∫u(y)²/w)^{1/2} ≤ KC_0|y| for all y. Let H = L²(1/w), ‖·‖_Y ≤ ‖·‖_H, and let N be C_0 times the norm of the Calderón product Y^{1/2}H^{1/2}. Then N_0 ≤ C_0‖u(y)‖_Y ≤ N ≤ CC_0²N_0^{1/2}|y|^{1/2}. Y^{1/2}H^{1/2} is 4/3-convex and 2-concave, hence has an equivalent 2-uniformly convex norm (Lindenstrauss–Tzafriri II, Thm 1.f.1), so γ(N) ≥ c(Y). E(b) with θ = ½: bound C(Y,C_0)c^{−4}. ∎
(b) X* is 2-concave, so X is 2-convex. For u_1,…,u_n ≥ 0 in X, e = Σu_i, let V = R^n with ‖v‖_V = ‖(Σv_i²u_ie)^{1/2}‖_X (Krivine calculus), T v = Σv_iu_i. Cauchy–Schwarz: |Tv| ≤ (Σv_i²u_ie)^{1/2}, so ‖T‖ ≤ 1; V is a 2-convex lattice with the constant of X. If f_1..f_r ∈ X almost norm span{x_1..x_k}, take a fine partition of unity (u_i) in the ideal of e = Σ|f_s| ≅ C(T_0): then v^s = (f_s(t_i))_i has ‖v^s‖_V ≤ ‖f_s‖+small and Tv^s ≈ f_s; so ‖T^*x‖ ≥ ½‖x‖ on span{x_1..x_k}. V^* is a 2-concave lattice with a uniform constant; construct N_{k,M} for T_k^*x_j ∈ V_k^* as in (a). F(b), θ = ½, b = ½: bound C(X)c^{−4} for finite and countable J. ∎

## 13. Proof of G, with the better bound C·C_0⁶c^{−3}

R: Z → 𝒜*_{sa} (real-linear, C_0^{−1}‖z‖ ≤ ‖Rz‖ ≤ C_0‖z‖), φ_j = Rx_j, φ_y = Σy_jφ_j, ‖φ_y‖ ≤ C_0|y|, c' = c/C_0 ≤ ‖φ_j‖. 𝓜 = 𝒜** (restricted to a σ-finite corner that contains the supports), tr on L¹(𝓜) = 𝓜_* (Haagerup).
**(1)** a ↦ (φ_j(a))_j is bounded 𝒜 → ℓ² by √2C_0. By Haagerup's noncommutative little Grothendieck theorem there is a normal state ω with |φ_y(a)| ≤ K|y|ω(aa*+a*a)^{1/2}, K = CC_0; we may take ω faithful. D ∈ L¹(𝓜) its density. For r > 0 put **W(φ) = ‖rD − iφ‖_1**, φ = φ*: convex, 1-Lipschitz for ‖·‖_1.
**(2) Polar part.** Let |y| ≤ 1, φ = φ_y, Y = rD−iφ = V|Y|. Re Y = rD is injective, so V is unitary; put C = Re V. For a spectral projection e of V with C ≤ −δ on e: 0 ≤ tr(e·rD) = tr(Ce|Y|) ≤ −δtr(e|Y|), so e = 0: C ≥ 0.
**(3)** ‖Y‖_1 = sup over unitaries U = C'+iS' (C',S' commute) of rω(C')+φ(S') ≤ rω(C') + K(2ω(1−C'²))^{1/2} ≤ r + K²/r (use 1−x² ≤ 2(1−x)). Since tr(C|Y|) = Re tr Y = r, tr((1−C)|Y|) ≤ K²/r. Let E = 1(C < ½), F = 1−E: tr(E|Y|) ≤ 2K²/r and rω(E) = tr(EC|Y|) ≤ K²/r, so **ω(E) ≤ K²/r²**.
**(4) Gain.** For h = h* ∈ L¹ let q = ½‖V*h+hV‖_1. If q ≤ 2‖Y‖_1, then ½[W(φ+h)+W(φ−h)] − W(φ) ≥ q²/(4‖Y‖_1). Proof: for S = S* ∈ 𝓜, ‖S‖ ≤ 1, 0 ≤ ε ≤ 1 test Y∓ih with the unitaries V((1−ε²S²)^{1/2} ± iεS) (sign chosen suitably): the mean is ≥ tr((1−ε²S²)^{1/2}|Y|) + ε|Re tr(SV*h)| ≥ ‖Y‖_1 − ε²‖Y‖_1 + ½ε|tr(S(V*h+hV))|; take the supremum over S and ε = q/(2‖Y‖_1).
**(5)** Let h = φ_j. |(EhE)(a)| = |h(EaE)| ≤ K(2ω(E))^{1/2}‖a‖, so ‖EhE‖_1 ≤ √2K²/r ≤ c'/2 for **r = 2√2K²/c'**. As h−EhE = Fh+EhF and ‖EhF‖_1 ≤ ‖Fh‖_1, we get ‖Fh‖_1 ≥ c'/4.
**(6)** ‖Fh‖_1 ≤ C‖V*h+hV‖_1: on a neighbourhood of {Re s ≥ ½}×{Re t ≥ 0} in 𝕋² the function 1/(s̄+t) is smooth; extend it to a smooth g on 𝕋², Σ|ĝ(m,n)| ≤ C; then Fh = Σĝ(m,n)FV^m(V*h+hV)V^n, because (s̄+t)g = 1 near the joint spectrum. So no triangular truncation occurs. Hence q ≥ c_1c' for h = φ_j.
**(7)** For h = ζ_ja_jφ_j and a midpoint φ_z with |z| ≤ 1: gain ≥ κa_j², κ = c_2c'²/r = c_3c'³K^{−2} ≥ c_4c³C_0^{−5} (‖Y‖_1 ≤ 2r, as K ≤ r).
**(8)** z ↦ W(Rz) is convex on Z with the Lipschitz constant L = C_0 and satisfies the hypothesis of the criterion in Step 1 of the proof of (ix) on the sheet N141 (finite or countable J, z_j = 0). So F ∈ X exists with |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ 3L/κ ≤ **C·C_0⁶c^{−3}** ≤ C·C_0^{15}c^{−6}. ∎

## 14. B and C, second attempt: Bang's lemma for the averaged Hessian (partial; superseded)

**14.1 [proved] A linear family in X with a positive semidefinite matrix.** Let J be finite, b_j > 0, g standard Gaussian in R^J, Φ(g) ∈ X a (nearly) norming element of norm ≤ 1 of Σg_jb_jx_j, A_k = E[g_kΦ(g)] ∈ X. Then x_j(A_k) = E[g_k∂_jN(gb)] = b_kH_jk with H = E D²N(gb) (integration by parts), a symmetric positive semidefinite matrix. For η ∈ R^J let F_η = Σ_kη_kA_k ∈ X; so x_j(F_η) = (H(bη))_j. The diagonal numbers M_j = x_j(A_j) = b_jH_jj satisfy Σb_jM_j = E N(gb) ≥ c²|b|/C (Lemma 1). If η is a standard Gaussian vector, (E‖F_η‖²)^{1/2} ≤ κ.
**14.2 [proved] Bang's lemma.** For all z there is σ ∈ {±1}^J with |z_j + x_j(F_σ)| ≥ M_j for ALL j: maximize ½Σσ_jσ_kb_jb_kH_jk + Σσ_jb_jz_j.
**14.3 What is missing.** (i) The norm of F_σ for the maximizing σ: for Gaussian or random η it is ≤ Cκ, for a special σ it can be large. The parameter V must be used here. (ii) M_j ≥ c²a_j/C for all j at the same time: by minimax there is a mixture of such Φ (weights b) with this property; the matrix remains positive semidefinite after the symmetrization b_jx_j.
**14.4 [numerology]** The exponents of B and C fit together with R = Cc^{−4}ln(e/V) independent steps (this R is the number for which Hoeffding's inequality gives Σ_iε_j^{(i)}x_j(Φ(ε^{(i)})) ≥ ½c²Ra_j for all j outside a set of mass V), the bounds ‖ΣΦ^{(i)}‖ ≤ R (B) or κ√R (C), and one more factor c^{−2}.

## 15. B and C: reduction to one inequality for convex functions (superseded; the inequality remains undecided and is not needed)

Let J be finite, Σa_j² = 1, Δ_V = {w: 0 ≤ w_j ≤ 1/V, Σa_j²w_j = 1}. For a convex function W on R^J that is 1-Lipschitz for N (so ∇W is given by elements of the unit ball of X) let G_j(τ) = W(τ^ja) − W(τa) + 2τ_ja_j∂_jW(τa) ≥ 0, τ ∈ {±1}^J, τ^j = τ with τ_j reversed.
**15.1 [proved].** If Σ_jw_jG_j(τ) ≥ κ_1 for all τ and all w ∈ Δ_V, then B holds with ‖F‖ ≤ 2/κ_1. (Maximize λW(τa) + Στ_ja_jz_j over τ, λ = 2/κ_1; then 2τ_ja_j(z_j+λ∂_jW(τa)) ≥ λG_j(τ), and the set of j with G_j < κ_1a_j² has a²-mass ≤ V. F = λ∇W(τa).)
**15.2 [proved, minimax].** Such a W exists if for every probability law of pairs (τ,w(τ)), w(τ) ∈ Δ_V, there is a W (depending on the law only) with E Σ_jw_j(τ)G_j^W(τ) ≥ κ_1. So **B ⇐ κ_1 ≥ c⁶/(C ln(e/V)), C ⇐ κ_1 ≥ c⁴/(Cκ(ln(e/V))^{1/2}).**
**15.3 [proved].** If w does not depend on τ, κ_1 = c⁴/C: for Y_t = τa + t^{1/2}(a_jw_j^{1/2}g_j)_j Itô's formula and Lemma 1 give ½∫_0^TE Σa_j²w_j∂_j²N(Y_t)dt = E N(Y_T) − N(τa) ≥ c²T^{1/2}/C − 1; take T = C'c^{−4} and the average W of y ↦ E N(y + noise_t) over t ≤ T (finite jumps instead of derivatives: a_j²w_jt ≥ a_j² is needed, or a subdivision). For dependent (τ,w) the noise for the index j must not depend on τ.
**15.4 The gap.** The dependence between τ and the index j ~ a_j²w_j(τ) has mutual information ≤ ln(1/V). If the function Φ = ∇N acts on a version ε of τ with correlation r, one needs that j has information ≤ c⁴/C about ε. For τ with the uniform law the strong data processing inequality gives r²ln(1/V), that is r = (Cc^{−4}ln(e/V))^{−1/2}. For an arbitrary law of τ I do not have this. The chain rule for R = Cc^{−4}ln(e/V) independent pieces of noise explains the claimed exponents (R/c² for B, κR^{1/2}/c² for C), but I could not build the convex function W from them.

**15.5 [proved] One sign vector at a time: no logarithm.** By 15.3 and minimax over w (all w ≥ 0 with Σa_j²w_j = 1), for each fixed τ there is a mixture W of the functions y ↦ E N(y+noise) with ∂_j²W(τa) ≥ c⁴/C for ALL j. A more explicit form: Let ζ_j be independent, uniform on [−1,1], and for y ∈ R^J, |y| ≤ 1, let σ* minimize E N(y+ζ∘σ) over {σ ≥ 0: Σa_jσ_j ≥ s}, s = C/c². The Kuhn–Tucker conditions give E ζ_j∂_jN(y+ζ∘σ*) ≥ νa_j for ALL j, with ν = s^{−1}Σσ*_jE ζ_j∂_jN ≥ s^{−1}(E N(ζ∘σ*) − N(y)) ≥ c²/C (Lemma 1 and |σ*| ≥ s). So y ↦ E N(y+ζ∘σ*) has a second difference ≥ (c²/C)a_j³/max(σ*_j,a_j) in the direction a_je_j for every j (weak for the j with σ*_j much larger than a_j/c²). Also y ↦ min_σE N(y+ζ∘σ) is convex and 1-Lipschitz for N (joint convexity in (y,σ)).
**15.6 What fails.** σ* depends on y = τa. The minimum over σ is convex but may lose the second differences (σ can adapt to the change of one sign); a maximum over σ keeps them but selects the wrong σ. So B is a problem of gluing the functions of 15.5 for all τ. Adding independent copies of τ to the noise (to hide which sign vector is present) does not help for V → 0: a norm can recognize a small number of copies.

## 16. Level 2 request (B, C) [answered, see Sections 17–19]
Known to me: for every single sign vector τ there is a convex function, 1-Lipschitz for N, with ∂_j²W(τa) ≥ c⁴/C for all j (15.5), and B follows if ONE convex function has Σ_jw_jG_j(τ) ≥ c⁶/(C ln(e/V)) for all τ and all w ∈ Δ_V (15.1).
**Question:** what replaces the UMD inequality in Section 3 (or the common convex function in Section 15) for an arbitrary norm, so that the loss is only ln(e/V)? In particular: is the argument a refinement of the process of Lemma 2 (with rates ≤ 2/V), a random choice of the signs, or a potential function? A one-line hint about the object to which κ is applied in C would probably be enough.
Remark: the second statements of B and C follow from the first ones: replace a_j by max(a_j, m^{−1/2})/√2, so that a_j² ≥ 1/(2m), and take V = 1/(4m).

# Level 2: proofs of B and C with the hints of n141_A7_level2_hints.md

## 17. Four lemmas (finite J = {1,…,m}, real scalars, a_j > 0, |a| ≤ 1)

**Lemma 17.1 (the functions f_b).** There is C_0 = C/c² ≥ 1 such that on every compact set of vectors b with b_j > 0 one can choose simple functions f_b: R^m → X_0 ⊂ X, dim X_0 < ∞, with ‖f_b‖ ≤ C_0|b|, E g_jx_j(f_b(g)) ≥ b_j for all j, and b ↦ f_b continuous into L²(γ;X_0).
*Proof.* The set 𝒰_L = {(E g_jx_j(f(g)))_j: ‖f‖ ≤ L} is convex. If it does not meet {u: u_j ≥ β_j ∀j}, there is y ≥ 0, y ≠ 0, with L·E‖Σy_jg_jx_j‖ = sup_{𝒰_L}⟨y,u⟩ ≤ Σy_jβ_j ≤ |y||β|; by Lemma 1 (applied to the signs of the g_j) the left side is ≥ Lc²|y|/C, so L ≤ C|β|/c². Hence for every b_0 there is a simple f with ‖f‖ ≤ C'|b_0|/c² and E g_jx_j(f(g)) ≥ 2b_{0,j}; it serves all b near b_0. Take a partition of unity (all conditions are convex in f). ∎

**Lemma 17.2 (occupation times; Hint 2).** In the situation of Hint 2, P(∫_0^∞χ_kds ≥ 96nS_k) ≤ 2^{−n}, n ≥ 1. (So the hint, with 162, is correct.)
*Proof.* Let φ be even, φ″ = −1 on |u| < 2, φ″ = δ := 1/(2M) on 2 < |u| < 2+4M, φ constant = 0 beyond; φ ∈ C¹, and 0 ≤ φ ≤ φ(0) = 2+4M (the slope −2 at u = 2 grows to 0 on a length 2/δ = 4M). Let λ = Σ_{l≥0}2^le_kP^l (row vector); λP = ½(λ−e_k), λ_k ≥ 1, Σλ_i = S_k/M. For Y = Σλ_iφ(u_i), Itô's formula gives the drift ½Σ_iλ_iφ″(u_i)Σ_jτ_ij²χ_j. The i with |u_i| < 2 contribute ≤ −½λ_iτ_ii²χ_i ≤ −⅛λ_iχ_i; the others at most ½δλ_iΣ_jτ_ij²χ_j ≤ ½δMλ_iΣ_jP_ijχ_j. So the drift is ≤ −⅛Σλ_jχ_j + ¼Σ_j(λP)_jχ_j = −⅛χ_k. Hence for every stopping time σ, E[∫_σ^∞χ_kds | 𝓕_σ] ≤ 8(2+4M)S_k/M ≤ 48S_k. By Chebyshev each further amount 96S_k has conditional probability ≤ ½. ∎

**Lemma 17.3 (weights; Hint 3).** Let H_ij(b) ≥ 0 be continuous, Σ_{ij}H_ij(b)² ≤ C_0²|b|², M = 32C_0², K ≥ 1, D ∈ {2,4}. There is b with b_j ≥ a_j, |b|² ≤ (8/5)KM, Σ_iH_ij(b)² ≤ 4C_0²b_j² for all j, such that for W_ij = H_ij(b)²a_j²/(a_i²b_j²), P = W/M the vector S = MΣ_lD^lP^l(1,…,1) converges and Ka_j²S_j ≤ b_j². (D = 2 is the hint; D = 4 is used for B.)
*Proof.* Put T(b)_j² = KMa_j² + (D/M)Σ_iH_ji(b)² + (4C_0²)^{−1}Σ_iH_ij(b)². Then |T(b)|² ≤ KM + (⅛+¼)|b|², so T maps the compact convex set {b_j ≥ (KM)^{1/2}a_j, |b|² ≤ (8/5)KM} into itself; let b = T(b) (Brouwer). The first two conditions are clear. The partial sums S^{(r)} satisfy S^{(0)} = M·1, S^{(r+1)} = M·1 + DPS^{(r)}; for q^{(r)}_i = a_i²S_i^{(r)} this is q_i^{(r+1)} = Ma_i² + (D/M)Σ_jH_ij²q_j^{(r)}/b_j². If Kq_j^{(r)} ≤ b_j² for all j, then Kq_i^{(r+1)} ≤ KMa_i² + (D/M)Σ_jH_ij² ≤ b_i². So all partial sums satisfy the bound. ∎

**Lemma 17.4 (completion to a Gaussian vector).** Let w_1,…,w_m be continuous martingales, w(0) = 0, ⟨w_i,w_j⟩ = 0 for i ≠ j, ⟨w_j⟩_∞ ≤ v. Given 𝓕_∞ add to w_j(∞) independent centred Gaussian variables of variance v−⟨w_j⟩_∞. The sum is a Gaussian vector with the law N(0,v·1), and its conditional mean given 𝓕_∞ is w(∞).
*Proof.* E exp(iΣλ_jw_j(∞) − ½Σλ_j²(v−⟨w_j⟩_∞)) = e^{−v|λ|²/2}, because exp(iΣλ_jw_j+½Σλ_j²⟨w_j⟩) is a bounded martingale. ∎

## 18. Proof of C

**Reduction to finite J.** Choose J_0 ⊂ J finite with Σ_{j∉J_0}a_j² ≤ V/2, count all j ∉ J_0 as failing, and prove the claim for J_0 with V/2. Indices with a_j = 0 are dropped; complex scalars as in Section 1. Let κ = κ(Z).
**κ on the dual side.** For a simple f: R^m → Z*, ‖Σg_jE g'_jf(g')‖_{L²(Z*)} ≤ κ‖f‖_{L²(Z*)}, since the pairing with h ∈ L²(γ;Z) equals E⟨f, Σg_jE g'_jh(g')⟩ (h bounded Borel functions are norming).

**Setting.** n = ⌈log_2(16/V)⌉, K = 162. Let f_b be as in Lemma 17.1 (on the compact set of b in Lemma 17.3) and H_ij(b) = |E g_jx_i(f_b(g))|. By Bessel's inequality in L²(γ) and (B), Σ_{ij}H_ij(b)² ≤ Σ_iE x_i(f_b(g))² ≤ E‖f_b‖² ≤ C_0²|b|². Take b, W, P, S from Lemma 17.3 with D = 2; |b| ≤ CC_0. Put f = f_b, f_j = E g_jf(g) ∈ X; then x_j(f_j) ≥ b_j. Let θ_j = a_j/x_j(f_j) ≤ a_j/b_j.
**Process.** F = Σ_jX_jf_j, u_i = (z_i+x_i(F))/a_i, h(u) = ((2−|u|)_+ ∧ 1)², X_j(0) = 0,
 dX_j = θ_jχ_j^{1/2}dB_j, χ_j = h(u_j) as long as ∫χ_jds < T_j := 96nS_j, and χ_j = 0 for ever afterwards (j is lost).
h^{1/2} is Lipschitz, so there is a strong solution between the finitely many times of loss. Here du_i = Στ_ijχ_j^{1/2}dB_j, τ_ij = x_i(f_j)a_j/(a_ix_j(f_j)), so τ_ii = 1 and τ_ij² ≤ W_ij = MP_ij. Lemma 17.2: **P(j is lost) ≤ 2^{−n} ≤ V/16.**
**Limit.** ⟨X_j⟩_∞ ≤ θ_j²T_j ≤ 96na_j²S_j/b_j² ≤ 96n/K ≤ n; so X_j(t) and u_j(t) converge. If j is not lost, then ∫_0^∞χ_jdt < ∞ and χ_j = h(u_j(t)) → h(u_j(∞)), so h(u_j(∞)) = 0, that is |z_j+x_j(F(∞))| ≥ 2a_j.
**Norm.** Complete X_j(∞) by Lemma 17.4 to G_j, (G_j) ~ N(0,n·1). By Jensen's inequality E‖F(∞)‖_{Z*} ≤ E‖ΣG_jf_j‖_{Z*} = n^{1/2}E‖Σg_jE g'_jf(g')‖_{Z*} ≤ n^{1/2}κC_0|b| =: R, and R ≤ Cn^{1/2}κC_0² ≤ Cc^{−4}κ(ln(e/V))^{1/2}.
**Conclusion.** With probability ≥ ½ the norm is ≤ 2R, and with probability ≥ ¾ the lost indices have Σa_j² ≤ V/4. So for some ω both hold. By Helly's theorem (J finite) there is F' ∈ X with x_j(F') = x_j(F(∞)), j ∈ J, and ‖F'‖ ≤ 3R. The bound for L(K) follows by the remark at the end of Section 16. ∎

## 19. Proof of B

Finite J (reduction as in Section 18), n = ⌈log_2(16/V)⌉, p = 12ln(e/V), ε = 1/(128e²C_0²p) ≤ 1/(2p), Λ = 2e.
**Setting.** For s ∈ [0,1)^m, w ∈ R^m let F(s,w) = F_b(s,w) = E f_b((w_j+(1−s_j)^{1/2}g_j)_j) ∈ X, ‖F‖ ≤ C_0|b|; it is smooth and ∂_{s_j}F + ½∂²_{w_j}F = 0. Let H_ij(b) be the L² norm of ∂_{w_j}x_i(F)(½·1, 2^{−1/2}g). With the Hermite expansion Σc_αh_α of x_i(f_b): Σ_jH_ij² = Σ_α|α|2^{1−|α|}c_α² ≤ E x_i(f_b(g))², so Σ_{ij}H_ij² ≤ C_0²|b|²; H_ij is continuous in b. Take b, W, P, S from Lemma 17.3 with **D = 4** and K = 2000n/ε. Let θ_j = a_j/b_j ≤ 1.
**Process.** s(0) = w(0) = 0, ds_j = θ_j²χ_jdt, dw_j = θ_jχ_j^{1/2}dB_j, u_i = (z_i+x_i(F(s,w)))/a_i, χ_j = h(u_j) (h as in Section 18) until j is lost, then 0. j is lost when ∫χ_jds reaches T_j := 2000nS_j, or when ∂_{w_j}x_j(F) falls to b_j/2. Always s_j ≤ θ_j²T_j ≤ 2000n/K = ε. The coefficients are locally Lipschitz.

**Lemma 19.1.** Let G(s,w) ∈ ℓ²_r be ∂_{w_j}x_i(F) or a finite vector of such functions, and H = ‖G(½·1,2^{−1/2}g)‖_{L²}. Then ‖sup_t|G(s(t),w(t))|‖_p ≤ 2H, and ‖sup_t|G(s(t),w(t)) − G(0,0)|‖_p ≤ 2(2ε(p−1))^{1/2}H.
*Proof.* G solves the same heat equations, so G(s(t),w(t)) is a martingale, and G(s(∞),w(∞)) = E[G(ε·1, w(∞)+noise) | 𝓕_∞] with independent noise of variances ε−s_j(∞). By Lemma 17.4 w(∞)+noise ~ N(0,ε·1). So ‖G(s(∞),w(∞))‖_p ≤ ‖G(ε·1,ε^{1/2}g)‖_p = ‖T_ρΨ‖_p with Ψ(g) = G(½·1,2^{−1/2}g), T_ρ the Mehler operator, ρ² = 2ε ≤ 1/(p−1). Nelson's theorem (for |T_ρΨ| ≤ T_ρ|Ψ|) gives ≤ H. For the second bound replace Ψ by Ψ−EΨ and write T_ρ = T_{ρ_0}T_{ρ/ρ_0}, ρ_0² = 1/(p−1): the norm is ≤ ‖T_{ρ/ρ_0}(Ψ−EΨ)‖_2 ≤ (ρ/ρ_0)H. Doob's inequality gives the factor 2. ∎

**The diagonal.** Let G_jj = ∂_{w_j}x_j(F). G_jj(0,0) = E g_jx_j(f_b(g)) ≥ b_j, and H_jj ≤ (Σ_iH_ij²)^{1/2} ≤ 2C_0b_j. So ‖sup_t|G_jj−G_jj(0,0)|‖_p ≤ 4C_0(2εp)^{1/2}b_j = b_j/(2e), and G_jj falls to b_j/2 with probability ≤ e^{−p} = (V/e)^{12} ≤ V/16.

**The time budgets.** Here du_i = Στ_ijχ_j^{1/2}dB_j, τ_ij = θ_ja_i^{−1}∂_{w_j}x_i(F); if χ_i > 0, then i is not lost, τ_ii = G_ii/b_i ≥ ½ and |u_i| < 2. Fix k, let λ = Σ_l2^le_kP^l, so λP = ½(λ−e_k), and
 A_j(t) = Σ_iλ_iτ_ij(t)², B_j = Σ_iλ_iW_ij = M(λP)_j = ½M(λ_j − 1_{j=k}).
Lemma 19.1 for the vector (λ_i^{1/2}τ_ij)_i: ‖sup_tA_j^{1/2}‖_p ≤ 2B_j^{1/2}, because ‖λ_i^{1/2}θ_ja_i^{−1}H_ij‖²_{ℓ²} = B_j. Hence E sup_t(A_j−Λ²B_j)_+ ≤ Λ²B_j(2/Λ)^p = Λ²B_je^{−p}.
Let φ be as in Lemma 17.2 with δ = 1/(2Λ²M), so φ(0) = 2+4Λ²M. The drift of Σλ_iφ(u_i) is
 ≤ −⅛Σλ_jχ_j + ½δΣ_jA_jχ_j ≤ −⅛χ_k + e(t), e(t) = ½δΣ_jχ_j(A_j−Λ²B_j)_+, because ½δΛ²B_j = ⅛(λ_j−1_{j=k}).
*The error term.* E∫_0^∞e dt ≤ ½δΣ_jT_jΛ²B_je^{−p} ≤ ⅛e^{−p}Σ_jλ_jT_j = 250n e^{−p}Σ_jλ_jS_j, and with D = 4
 Σ_jλ_jS_j = MΣ_{l,r}2^l4^r(P^{l+r}1)_k ≤ MΣ_N4^N(P^N1)_kΣ_{l≤N}2^{−l} ≤ 2S_k.
So E∫e ≤ 500n e^{−p}S_k. Let ρ be the first time with E[∫_0^∞e | 𝓕_t] ≥ S_k; P(ρ < ∞) ≤ 500n e^{−p} ≤ V/16 (e^{−p} = (V/e)^{12}, n ≤ 5+1.5ln(1/V)).
*Iteration.* Σλ_i ≤ S_k/M. For a stopping time σ < ρ: E[∫_σ^ρχ_kdt | 𝓕_σ] ≤ 8((2+4Λ²M)/M + 1)S_k ≤ 8(3+4Λ²)S_k ≤ 1000S_k (Λ² = 4e² < 29.6). As in Lemma 17.2, P(∫_0^ρχ_kdt ≥ 2000nS_k) ≤ 2^{−n} ≤ V/16. So the budget T_k is used up with probability ≤ V/8.

**Conclusion.** P(j is lost) ≤ 3V/16 for every j, so for some ω the lost indices have Σa_j² ≤ 3V/16. As s ≤ ε, s(t), w(t) and u(t) converge; if j is not lost, ∫_0^∞χ_jdt < ∞ gives h(u_j(∞)) = 0, that is |z_j+x_j(F_∞)| ≥ 2a_j for F_∞ = F(s(∞),w(∞)) ∈ X. Finally
 ‖F_∞‖ ≤ C_0|b| ≤ C_0(8KM/5)^{1/2} ≤ CC_0²(n/ε)^{1/2} ≤ CC_0³(np)^{1/2} ≤ **Cc^{−6}ln(e/V)**,
since M = 32C_0², K = 2000n/ε, 1/ε = 128e²C_0²p, C_0 = C/c². The bound for L(K) follows by the remark at the end of Section 16. ∎

**On the hints.** All five are correct as stated; the constant 162 of Hint 2 can be replaced by 96. For B the matrix series of Hint 3 is used with 4^l instead of 2^l; only so could I sum the error term of Hint 2 over all j.

