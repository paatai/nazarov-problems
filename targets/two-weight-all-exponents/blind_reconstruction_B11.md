Curated by Paata Ivanisvili

# Blind reconstruction B11: common point masses allowed (file n017_B11.md)

Input md5: d49021b01257405f002e35d3e10ff7de. Started 2026-12-30 14:44 PT.
Read: only the statement file (it contains no lemmas). Used: my own reports n017_A and n017_B7.

## Verdict table (updated as I go)

| Statement | Verdict | Level |
|---|---|---|
| S1: local quadratic tests, any two locally finite measures | PROVED (Steps 1, 3, 4) | 1 |
| S2: the condition at a single point t | PROVED (Steps 1, 2; only tests with one cube) | 1 |

## Log

- 2026-12-30 14:44 PT skeleton saved.

## Step 1 (2026-12-30 14:49 PT): Plan and the disjoint A_p condition — Lemma D PROVED

"Report B7" = n017_B7_blind_reconstruction.md, "Report A" = n017_A_blind_reconstruction.md (both mine). In Report B7 the absence of common atoms was used only in: Step 7 (x_0 is not an atom of σ), Step 8 ((H3), only for the growth of the a priori norm), Step 10 (the diagonal is a null set). Report A allows common atoms. So S1 needs: Lemma D (this step), Theorem L with common atoms (Step 3), the quadratic condition (H2) for p ≠ 2 (Step 4). S2 is Step 2.

Normalise 𝒬 = 1. B(x_0,r) := {|y−x_0|_∞ < r}.

**Lemma D.** From the tests with one cube for T and T*: σ(F)^{p−1}w(E) ≤ C𝒬^pℓ(Q)^{np} for disjoint Borel sets E, F in a cube Q.
(This is the inequality that may be used in S2; here is a proof.)
*Proof.* For x_0 ∈ ℝⁿ put S*(r) := σ(B(x_0,r)∖{x_0}), W(r) := w(B(x_0,r)). In Lemma I of Report B7 the functions G(y)g(|x−y|) vanish for |y−x_0|_∞ < r/(8√n), so the atom of σ at x_0 is not seen, and the lemma holds with S* in place of S. With the test: if S*(r)−S*(3r/4) ≥ ηS*(r) > 0, then
(1.1) S*(r)r^{−n}W(η²r)^{1/p} ≤ η^{−2C_2}(S*((1+η)r)+σ({x_0}))^{1/p}.
Run the algorithm of Report B7, Step 7, with S*, start D = (1+δ)ℓ(Q). It stops for every x_0 with S*(D) > 0, because S*(r) → 0 for r → 0. At the stop: S*(r) ≥ ½K^{i_0+…+i_l}S*(D) and S*((1+η)r) ≤ KS*(r). Call x_0 *bad for σ* if σ({x_0}) > 4S*(r) at the stop; then σ({x_0}) > 2S*(D). If x_0 is not bad, (1.1) gives S*(r)^{p−1}W(η²r) ≤ (K+4)η^{−2pC_2}r^{np}, as in Step 7 there.
(i) Choose x_0 ∈ E outside of the exceptional sets E_ϱ of Step 7, defined with w(E) in place of w(Q). As x_0 ∉ F, S*(D) ≥ σ(F). If x_0 is not bad, the computation of Step 7 gives σ(F)^{p−1}w(E) ≤ CD^{np}: done. If x_0 is bad: σ({x_0}) > 2σ(F).
(ii) The same for T* (roles of σ and w exchanged, exponent p'): choose y_0 ∈ F. Either w(E)^{p'−1}σ(F) ≤ CD^{np'}, which is the claim raised to the power p'−1, or w({y_0}) > 2w(E).
(iii) *Swap.* Let both exceptions hold. Apply the algorithm for T at the centre y_0: S*(D) = σ(B(y_0,D)∖{y_0}) ≥ σ({x_0}) (x_0 ≠ y_0, since E∩F = ∅). If y_0 were bad for σ, then σ({y_0}) > 2σ({x_0}) > 4σ(F) ≥ 4σ({y_0}), a contradiction. So y_0 is not bad; here W(ϱ) ≥ w({y_0}) for all ϱ, no choice of the centre is needed, and σ({x_0})^{p−1}w({y_0}) ≤ CD^{np}. As σ(F) < σ({x_0}) and w(E) < w({y_0}), the claim follows. ∎

**Corollary 1.1.** If σ(Q_1), w(Q_1) > 0 for a cube Q_1 around 0, then σ(B(0,X)) ≤ H X^{np'}, w(B(0,X)) ≤ H X^{np} for X ≥ ℓ(Q_1), H = H(σ,w,Q_1) (use E or F = B(0,X)∖Q_1).

## Step 2 (2026-12-30 14:49 PT): S2 — PROVED (only tests with one cube, for T, and Lemma D)

Let t = 0, s := σ({0}) > 0, 𝒬 = 1. B_j := {|y|_∞ < 2^{−j}}, Γ_j := B_j∖B_{j+1}, S_j := σ(B_j) (j ∈ ℤ), so S_j ↓ s for j → ∞. Claim: s^{p−1}Σ_j2^{jnp}w(Γ_j) ≤ C. (This is S2, as |x| ~ 2^{−j} on Γ_j.)
Lemma D with E = Γ_j, F = B_{j+1}: (2.1) 2^{jnp}w(Γ_j) ≤ CS_{j+1}^{1−p}.

**Classes.** Let κ > 0 be small, C_0 ∈ ℕ large (depending on n and the constants of k). 𝒥_m := {j : (1+κ)^ms ≤ S_j < (1+κ)^{m+1}s}, m ≥ 0: disjoint intervals of integers. For 𝒥_m ≠ ∅ let j^+ := max𝒥_m (for m = 0: j^+ = ∞), B_c := B_{j^+} (for m = 0: B_c := {0}). Then σ(B_{j_1}∖B_c) ≤ κσ(B_c) for j_1 ∈ 𝒥_m.
**Main estimate.** Let j_1 ∈ 𝒥_m, Q := B_{j_1}, j ∈ 𝒥_m with j_1+2 ≤ j ≤ j^+−C_0, 2^{−j} ≥ 32a, b ≥ C2^{−j_1}. Cover Γ_j by ≤ C_n cubes K of side 2^{−j−3} with K^* := 3K ⊂ Γ_{j−1}∪Γ_j∪Γ_{j+1}. For x ∈ K∩Γ_j split
T_{a,b}1_Q(x) = ∫_{B_c}+∫_{Q∖(B_c∪K^*)}+∫_{K^*}, all with k_{a,b}(x,y)dσ(y).
 First: |k(x,y)−k(x,0)| ≤ C2^{−C_0}2^{jn} for y ∈ B_c, so its modulus is ≥ c2^{jn}σ(B_c). Second: |x−y| ≥ c2^{−j}, so ≤ C2^{jn}κσ(B_c) ≤ ½c2^{jn}σ(B_c) for κ small. Hence
2^{jnp}σ(B_c)^pw(K∩Γ_j) ≤ C∫_{K∩Γ_j}|T_{a,b}1_Q|^pdw + C∫_K|T_{a,b}1_{K^*}|^pdw, and the last integral is ≤ σ(K^*) by the test for the cube K^*.
Sum over K and j; the sets K^* do not contain 0 and overlap at most C times; the first integrals sum up to ≤ ∫_Q|T_{a,b}1_Q|^pdw ≤ σ(Q):
Σ_j2^{jnp}w(Γ_j) ≤ Cσ(B_c)^{−p}(σ(Q)+Cσ(Q)) ≤ C((1+κ)^ms)^{1−p}.
Let a → 0, and j_1 → min𝒥_m (or −∞): the sum over all j ∈ 𝒥_m except the first two and the last C_0 numbers is ≤ C((1+κ)^ms)^{1−p}.
**The exceptional j.** If j is one of the first two or last C_0 numbers of 𝒥_m and j ≠ j^+, then S_{j+1} ≥ (1+κ)^ms and (2.1) gives the same bound. If j = j^+(m), then j+1 is the first number of another class 𝒥_{m'}, m' < m, and (2.1) gives ≤ C((1+κ)^{m'}s)^{1−p}; each m' occurs at most once.
**Sum:** Σ_j2^{jnp}w(Γ_j) ≤ CΣ_{m≥0}((1+κ)^ms)^{1−p} = C_ps^{1−p}. ∎

(S2 also follows from S1: ‖T_{a,b}1_{\{t\}}‖_{L^p(w)} ≤ Nσ({t})^{1/p}, a → 0, b → ∞. The proof above is independent of S1.)

## Step 3 (2026-12-30 14:50 PT): Theorem L with common point masses; S1 for p = 2 — PROVED

**Theorem L'.** σ, w arbitrary locally finite, T = T_{a,b} scalar, fixed. If the local quadratic tests hold for T, T* with constant 𝒬 and (H2) of Report B7, Step 8, holds with 𝒜 = C𝒬 (disjoint cubes S_i, S'_i; for p ≥ 2 only the first inequality), and Lemma D holds, then ‖T‖_{L^p(σ)→L^p(w)} ≤ C𝒬.
*Proof.* This is Report B7, Steps 8 and 9. I went through them for common atoms:
- *(H3)* was used only for the growth of N(Q) = ‖1_QT1_Q‖. Replacement: k_{a,b}(x,y) = 0 for |x−y| ≤ a. Divide Q (ℓ(Q) ≥ a) into cells K of diameter ≤ a/2. Only pairs K ≠ K' contribute, and ‖1_{K'}T1_K‖ ≤ Ca^{−n}σ(K)^{1/p'}w(K')^{1/p} ≤ C_a𝒬ℓ(Q)^n by Lemma D. So N(Q) ≤ C_a𝒬ℓ(Q)^{3n}, and there are arbitrarily large t with N(3tQ_*) ≤ 3^{3n+1}N(tQ_*). The rest of the absorption argument is unchanged.
- *Lemma 8.1:* (a) uses only N and layers of random grids; the bound P(x ∈ layer) ≤ Cδ holds for every point x, atoms included. (b) uses the test on S; the common atoms in S do no harm, since k(x,x) = 0 is part of the operator. (c) uses (H2) for disjoint cubes I'', J''.
- *Step 9:* (c) there concerns disjoint siblings or disjoint top cubes. The core is Report A, Theorem C and Theorem A, which are stated and proved for common atoms: they use σ(P∖P')w(P') ≤ Cℓ(P)^{2n} (weighted form σ^♮(P'')w_u(P') ≤ Cℓ(P)^{2n}, P' ≠ P''), never σ(P)w(P) ≤ Cℓ(P)^{2n}; the number ρ_P may be large ("deep" cubes).
- Grids: a hyperplane of a random grid contains a given atom with probability 0; Haar functions, martingale differences and the weighted facts (Fa) to (Fc) hold for all measures. ∎

**S1 for p = 2.** (H2) for p = 2 is σ(S)w(S') ≤ C_ms^{2n} for disjoint cubes S, S' of side s in a cube of side 2^ms: this is Lemma D. So Theorem L' for the m components of T gives sup‖T_{a,b}‖ ≤ C𝒬. ∎

## Step 4 (2026-12-30 14:51 PT): (H2) for p ≠ 2 with common point masses; S1 for all p — PROVED

By symmetry p > 2; 𝒬 = 1, q_0 := (p/2)'. As in Report B7, Step 10, it suffices: for bounded u_0 ≥ 0 with bounded support, ‖u_0‖_{L^{q_0}(w)} ≤ 1, there is U, ‖U‖_{L^{q_0}(σ)} ≤ C, with σ(S)²∫_{S'}u_0dw ≤ C_ms^{2n}∫_SU dσ for all disjoint S, S' as in (H2). Let σ, w ≠ 0.

**Weights.** 𝒢, u, and the countable family of triples (Q,a,b) from Lemma 10.1 of Report B7 (now for all pairs of dyadic cubes R, R' of equal side in a common grid with t ≥ Aϱ) as there. By Corollary 1.1 there is M_2 = M_2(n,p) with (1+|y|)^{−M_2} ∈ L^{q_0}(σ). Let U ∈ 𝒲(σ;K,η_*) be the majorant of U_1+U_2+c_σ(1+|y|)^{−M_2}, c_σ > 0 so small that the last term has norm ≤ 1. So (10.2) of Report B7 holds: ∫_Q|T_{a,b}1_Q|²u dw ≤ Cσ_U(Q), ∫_Q|T*_{a,b}1_Q|²U^{−1}dσ ≤ Cw^♮(Q) (notation σ_U, σ^♮, w_u, w^♮ as there). Consequences for such pairs, if P' ∈ 𝒢 contains the cubes Q of Lemma 10.1:
(4.1) σ(R)²t^{−2n}w_u(R') ≤ Cσ_U(P'), w(R')²t^{−2n}σ^♮(R) ≤ Cw^♮(P').
(4.2) For Borel F ⊂ P ∈ 𝒢: σ^♮(F) ≥ K^{−1}(σ(F)/σ(P))²σ^♮(P) (Cauchy–Schwarz and (W1)), σ^♮(F) ≤ K(σ(F)/σ(P))^{η_*}σ^♮(P) (W2); the same for w_u.
**Off-diagonal quotient.** A°(P) := ℓ(P)^{−2n}∬_{P×P,x≠y}dσ^♮(y)dw_u(x), P ∈ 𝒢. X_P := 1+|c_P|+ℓ(P).
*A priori bound:* (4.3) 1+A°(P) ≤ HX_P^M(1+ℓ(P)^{−τ}), M = M(n,p), τ := n(2−p') < n. Indeed U^{−1} ≤ C_σX_P^{M_2} on P, u is bounded, (σ×w)(P×P∖diag) ≤ 4sup{σ(F)w(E) : E, F ⊂ P disjoint} (random unions of small cells), and by Lemma D σ(F)w(E) = (σ(F)^{p−1}w(E))^{p'−1}w(E)^{2−p'} ≤ Cℓ(P)^{np'}w(P)^{2−p'}; use Corollary 1.1.

**Lemma 4.1.** There are C_8 (geometry) and, for every small c_* > 0, C(c_*) such that for every Whitney pair R, R' ⊂ P ∈ 𝒢 (Aϱ ≤ t ≤ C_Aϱ), β := σ^♮(R)w_u(R')t^{−2n}, there are k ≥ 1 and P_k ∈ 𝒢, 4t ≤ ℓ(P_k) ≤ C_8^kt, X_{P_k} ≤ C_8^{k+1}X_P, with β ≤ C(c_*)q^k(1+A°(P_k))^θ, θ = 2/(2+η_*), q := (C_8^{2n}c_*^{η_*/3})^θ.
*Proof.* P_1 ∈ 𝒢 contains R, R' and the cubes Q of Lemma 10.1 for (R,R'); P_{k+1} ∈ 𝒢 contains the C_9-fold dilate of P_k, so also the cubes Q for all pairs in P_k. Let β > 0. Call P_k *split* if there are disjoint E, F ⊂ P_k with σ(F) ≥ c_*σ(P_k), w(E) ≥ c_*w(P_k).
 *If P_k is not split,* there is t_k ∈ P_k with σ({t_k}) ≥ (1−c_*)σ(P_k), w({t_k}) ≥ (1−c_*)w(P_k): for each Borel G ⊂ P_k both normalised measures of G are < c_*, or both are > 1−c_* (test G against its complement in both orders). Subdivide dyadically: exactly one child has normalised measures > 1−c_* (otherwise a union of children would have measure in [c_*,2c_*]); the nested cubes shrink to a point, which carries the mass.
 Let k be the first index such that (I) P_k is split, or (II) P_k is not split and σ(P_{k+1}) ≤ 2σ(P_k). For i+1 < k: P_i, P_{i+1} are not split and σ(P_{i+1}) > 2σ(P_i), so t_{i+1} ∉ P_i and σ(P_i) ≤ c_*σ(P_{i+1}), w(P_i) ≤ c_*w(P_{i+1}). If there were no such k, this and Corollary 1.1 would give σ(P_1) ≤ c_*^{i−1}σ(P_i) → 0 (c_*C_8^{np'} < 1), so β = 0. Hence r_k := σ(R)/σ(P_k), r'_k := w(R')/w(P_k) are ≤ c_*^{(k−2)_+}.
 *Case (I).* By (4.1) and (W1) β ≤ C(σ(P_1)/σ(R))² ≤ Cr_k^{−2}, and β ≤ Cr'_k{}^{−2}. By (4.2) σ^♮(P_k)w_u(P_k) ≤ C(c_*)ℓ(P_k)^{2n}A°(P_k), so β ≤ C(c_*)C_8^{2nk}(r_kr'_k)^{η_*}A°(P_k). With m := min(r_k,r'_k): β ≤ C(c_*)min(m^{−2}, C_8^{2nk}c_*^{η_*(k−2)_+}m^{η_*}A°(P_k)) ≤ C(c_*)[C_8^{2nk}c_*^{η_*(k−2)_+}A°(P_k)]^θ.
 *Case (II).* If t_k ∈ R or t_k ∈ R', then r_k or r'_k ≥ 1−c_* and β ≤ C, k ≤ 2. Otherwise σ^♮(R) ≤ Cr_k^{η_*}σ^♮(P_k) ≤ Cc_*^{η_*(k−2)_+}σ^♮({t_k}). Divide R' into maximal dyadic cubes K that are separated (distance ≥ A times the side) from the dyadic cube K_0 ∋ t_k of the same side; at most C per scale. (4.1) for (K_0,K), distance t_K ≤ Cℓ(P_k), with P' = P_{k+1} and σ(K_0) ≥ σ({t_k}) ≥ ¼σ(P_{k+1}): w_u(K) ≤ Ct_K^{2n}σ_U(P_{k+1})/σ(P_{k+1})² ≤ Ct_K^{2n}/σ^♮(P_{k+1}). So σ^♮({t_k})w_u(K) ≤ Ct_K^{2n}; the sum over K is ≤ Cℓ(P_k)^{2n}. Hence β ≤ Cc_*^{η_*(k−2)_+}C_8^{2nk}.
 As (k−2)_+ ≥ k/3 for k ≥ 3, both cases give the claim. ∎

**Iteration.** Decompose P×P∖diag into Whitney pairs (≤ C2^{jn} pairs with t ~ 2^{−j}ℓ(P)) and use Lemma 4.1:
(4.4) 1+A°(P) ≤ 1+C(c_*)Σ_{j≥0}2^{−jn}sup_{k≥1}q^k sup_{P'}(1+A°(P'))^θ, ℓ(P') ≥ 2^{−j}ℓ(P), X_{P'} ≤ C_8^{k+1}X_P.
Now fix c_* so small that qC_8^M ≤ 1 (M from (4.3) depends only on n, p). If 1+A°(P) ≤ H_iX_P^{Mθ^i}(1+ℓ(P)^{−τθ^i}) for all P, then (4.4) gives the same with i+1 and H_{i+1} = C_7H_i^θ, since Σ2^{−jn+jτ} < ∞. Start with (4.3), i → ∞: A°(P) ≤ 2C_7^{1/(1−θ)} for all P ∈ 𝒢, and C_7 does not depend on σ, w, u_0.
**Conclusion.** S, S' disjoint, S∪S' ⊂ P ∈ 𝒢, ℓ(P) ≤ C2^ms: σ(S)²w_u(S') ≤ σ_U(S)σ^♮(S)w_u(S') ≤ σ_U(S)A°(P)ℓ(P)^{2n} ≤ C_ms^{2n}σ_U(S). This is (H2). With Theorem L': **S1 is PROVED for all 1 < p < ∞.** ∎

## Step 5 (2026-12-30 14:52 PT): Constants, dependence on earlier reports, self-check

**Order of the constants.** Step 1: as in Report B7, Steps 5 to 7. Step 2: κ, then C_0. Step 4: η, A of Lemma 10.1 → 𝒢, C_9, C_8 (geometry) → K, η_*, θ → M = M(n,p) → c_* (with c_*C_8^{np'} < 1 and qC_8^M ≤ 1) → C_7. The numbers H, H_i, C_σ, c_σ depend on σ, w, u_0; they disappear in the limit i → ∞. The final constant depends on n, p, m, c_0, C_j and the fixed χ.

**Dependence.** Everything rests on Report B7 (Lemmas R, I, 10.1, the algorithm of Step 7, Steps 8 and 9) and Report A (Theorems A and C, weights). A gap there would carry over. Theorem B19 itself (no common atoms) is not used as a black box; its proof scheme is repeated where atoms matter. No unrefereed preprint is used. No hint was requested: level 1.

**New compared with Report B7.**
1. Lemma D: a centre x_0 fails only if σ has a dominating atom at x_0; if both sides fail, the swapped pair of atoms gives the estimate.
2. Lemma 4.1: if one common atom dominates both measures in a cube, it is compared with R' directly; if the dominating atoms move outwards from cube to cube, the masses grow by the factor 1/c_* per step, which pays for the enlargement.
3. S2 has a direct proof with one-cube tests: in a range of scales where σ(B_j) is almost constant the central mass cannot be cancelled except by masses near x, and these are controlled by the tests on cubes that do not contain t.

**Self-check.** Step 4 was re-read in the saved file line by line, Steps 1 to 3 were checked once. The text of Report A was searched for products σ(P)w(P) over a full cube: they occur only in the definition of ρ_P.
Numerical plausibility test (n = 1, p = 2, 4 to 11 points carrying atoms of both σ and w, kernels 1/(x−y) and a complex kernel with rotating phase, tests on all intervals and about 10 truncations, random search): norm²/test² ≤ 3.1 and ≤ 4.1, no visible growth with the number of points. This proves nothing, and p ≠ 2 and n ≥ 2 were not tested.
**To audit first:** Lemma D (iii), the exceptional indices in Step 2, Lemma 4.1 (choice of k, Case II), the claim in Step 3 that the core of Report A allows common atoms. Nobody else has checked the proofs.
