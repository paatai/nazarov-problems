Curated by Paata Ivanisvili

# N131, one_set.md (reduction to one set: Lemma 24, Theorem 19, (25.1), Theorem 21): hostile audit O1

Target: `n131_O_audit_version/one_set.md`, md5 91d220d210439676c6b9f249668d505b. Started: Wednesday 30 December 2026, 11:26 PT. `weighted_reflection.md` was not audited. No blind report and no other audit of this text was opened. Section 19 and Lemma 23 of many_intervals.md, Lemma 13 of near_intervals.md: checked in `n131_E2_audit_hostile.md` (VALID).

STATUS: FINAL, 11:55 PT, 30 December 2026. **All claims are VALID.** No fatal error, nothing that must be repaired; six small additions (Section 6). The hypothesis of Theorem 21 is open and is not reached by the present bounds (Section 7).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Lemma 24 | VALID |
| Lemma 25 | VALID |
| **Theorem 19** (bound for F_j, for A_η(Σ,S), for A(S,Σ)) | VALID |
| (25.1), clusters | VALID (with two-component clusters: under the Main Theorem) |
| **Theorem 21** (a), (b) | VALID as an implication; its hypothesis is not proved |

## 2. Lemma 24 (point 1)

| Step | What I checked | Result |
|---|---|---|
| first bound | Re X ≥ P[boundary values] ≥ P[H+2γ1_Z−H1_S]; multiply by πy, y → ∞ | correct |
| Ψ near the slit [c,∞) | (2/π)Re arccos(a/c) is ≥ 0, continuous, 0 on the slit, harmonic off it: subharmonic in a; a is linear in (X,Y) | plurisubharmonic there |
| Ψ near the slit (−∞,−c] | here Re arccos is **not** subharmonic, but 2p = Re X−a ≥ c, so (2/π)Re arccos(a/c)−Λp ≤ 2−Λc/2 < 0 for Λ > 4/c, and by continuity in a neighbourhood: Ψ = 0 | correct; this is the only use of Λ ≥ 4/c |
| Ψ ≤ 1 | Re arccos(x+iy) = π/2−arcsin(2x/(\|z+1\|+\|z−1\|)), for x < 0 largest at y = 0; \|Re a\| ≤ 2p; arcsin s ≤ πs/2; Λ ≥ 2/c suffices | correct |
| off S ∪ Z | a = Re X−2p ≥ Δ−2z, z = p−q ≥ 0, Re arccos decreases in real a; Ψ ≤ (Ψ_∞+(2/π)h(z)−Λz)^+. On [0,Δ/2] h is concave with (2/π)h'(0) = (4/π)(c²−Δ²)^{−1/2} ≤ Λ; on [Δ/2,z_1] it is convex and both end points satisfy the inequality; then constant | correct, for all z ≥ 0 |
| on Z | a ≥ H+2γ−2p, supremum over p ≥ 0 | correct |
| sub-mean value | (X,Y) has finite non-tangential limits a.e., Ψ is continuous on the closed domain and 0 ≤ Ψ ≤ 1; apply the Poisson bound on Im z = ε, then ε → 0 | correct |
| q = 0 | then Re Y is the Poisson integral of a measure of mass lim πy·Re Y(iy) = 0, so Y ≡ 0; Ψ is used only on {p = 0} and is still subharmonic in X | correct; one line should be added (F1) |
| y → ∞ | near (H,q) a is near Δ < c, so Ψ is Lipschitz; Ψ(H,q) = Ψ_∞ because Ψ_∞ > Ψ_Z ≥ 0 | correct |
| sign | only pairs with Ψ_∞ > Ψ_Z are admitted; then \|Z\| ≤ \|S\|(1−Ψ_∞)/(Ψ_∞−Ψ_Z) | correct |
| Λ = 4/c | Ψ_∞, Ψ_Z are continuous in Λ | correct |
| sharpness for q = 0 | periodic example: Re X = H·sin/(sin²−sin²(πs/2L))^{1/2} on the gaps, R(h) = L/s | correct (own computation) |

## 3. Lemma 25 (point 2)

- **(d) at every point of ℝ∖S_{2r}: true.** If α^k(x) > 0 is attained by j, then \|F_j\| ≤ 1+Σ_{i≠j}\|F_i\| gives an i ≠ j with \|F_i\| ≥ e^{−C}\|F_j\|. Since log\|F_j\| > W_{k−1}+ε_kt and all parts outside E_k are ≤ e^{W_{k−1}+ε'_{k−1}t}, this i lies in E_k for large t. At least one of i, j is not the longest component; so w^k ≥ α^k−C. Leaving out Σ_(1) in w therefore costs nothing. If α^k(x) = 0, all are 0.
- **Limits of V_n, Y_n.** They are ≥ 0 and locally bounded, so L¹_loc limits exist and are subharmonic; restriction to ℝ is continuous because ζ ↦ log\|·−ζ\| ∈ L¹(I) is continuous. P[ŷ_n] → P[ŷ] by dominated convergence (ŷ_n ≤ C_1). S_{2r}−ξ_n → S′, which is a translate of a union of components of S_{2r} or empty; so ℝ∖S′ consists of intervals and the reflection argument is legitimate.
- **Re X ≥ H a.e. on {ŷ = 0}:** M_ϱ[V](x)−V(x) = (λ(ϱ)/π)(m_a(x)+o(1)) at almost all x (own computation: circle means give 2sm_a/π, disc mean 4ϱm_a/(3π)), and V ≥ H\|Im z\|.
- **Re X ≥ H+2γ a.e. on Z:** fix x with ŷ_n(x+ξ_n) → ŷ(x) > 0. Then α_n(x+ξ_n) > 0 for n ≥ n(x), and (b) holds at this point for every ϱ ≤ r; the constant C in (b) does not depend on ϱ or n and disappears after division by t_n. The L¹_loc convergence gives M_ϱ[V_n] → M_ϱ[V]. So the dependence of {α_n > 0} on n is harmless.
- **Nothing escapes:** if ŷ_n(ξ_n) > κ far from S, the limit of the translates is H\|Im z\|, but the disc means at the centre stay ≥ κ. Correct. The threshold ε′_k > ε_k is needed exactly here and in {ŷ ≥ κ} ⊂ {ŷ > 0}.
- \|Z\| < ∞, as Lemma 24 requires: \|Z\| ≤ liminf\|{α_n > 0}\| ≤ C.

*Own attack* (`limitproblem.py`, `press.py`, `press2.py`): own solver for the limit problem t → ∞ for two components (largest b_1, b_2 with b_1 = b_2 off S and all three constraints of Section 23; residual 10^{−16}). Combs with 1 to 28 teeth, period ratios 1.1 to 4.5, random sets with a local search; σ_2 from .005 to .5, g from .02 to .2. Always \|{b > 0} ∪ S\| ≤ 𝓡\|S\|. The bound is almost attained for small σ_2 and many teeth (quotient .97 for σ_2 = .005, g = .05, 28 teeth, on the finest grid; it decreases under refinement). My first version of the solver left out the constraint Λb_2 ≤ σ_2 on the ghost set and "violated" B_2 by a factor 4: so Re Y ≥ 0 on Z is really needed, and the text uses it.

## 4. Theorem 19 (points 3 and 4)

| Step | What I checked | Result |
|---|---|---|
| two thresholds | U_k ⊂ U_{k−1} because ε_k > ε′_{k−1}; off U_{k−1} all F_j ≤ e^{W_{k−1}+ε′_{k−1}t} | correct |
| short parts controlled | for σ_j ≤ τ_{k−1}: (log\|F_j\|−W_{k−2}−ε′_{k−1}t)^+ vanishes off U_{k−1}, is subharmonic in ℂ, type σ_j−τ_{k−2}; (F3) gives log\|F_j\| ≤ W_{k−1}+ε′_{k−1}t on ℝ | correct |
| (a) for w^k | types σ_j−τ_{k−1} ≤ σ_2−τ_{k−1} = q_k, since Σ_(1) is left out | correct, for all 0 < ϱ ≤ r |
| (b) for all ϱ ≤ r | the mean value argument of 19.2 in the disc of radius ϱ ≤ r, Φ over the fixed segment (x_0−2r,x_0+2r); C independent of ϱ | correct |
| sum over k | only u_{U_k} ≤ ½\|U_k\| and Lemma 25 for each k; finitely many k; Lemma 25 needs nothing about W_{k−1} except (a), (b), (d) | correct; uniform in F ∈ 𝓕(t) |
| monotonicity | H+2γ = Δ+2σ_2+2g(τ) is nondecreasing, q decreases, γ increases; ∂/∂Ψ_Z of the quotient is (1−Ψ_∞)/(…)² ≥ 0; the ranges of c grow | correct; so left end points give upper sums that converge |
| (22.3) | as 19.4, with C from log N | correct |
| A_η(Σ,S), η ∈ Σ_(j) | F^ = f^1_{tΣ}: ∫_{ℝ∖S}\|F\|² ≤ 1; F_(j) = F∗k with \|k(x)\| ≤ Ct(C/\|x\|)^t: outside [−L,L] the part from S is ≤ e^{−t}, the part from ℝ∖S has L²-norm ≤ 1; so ∫\|F_(j)\|² ≤ 2L sup\|F_(j)\|²+C | correct |
| Σ+[−h,h] | own computation: g_h(τ) = g(τ−2h)−2h, q_h(τ) = σ_2−(τ−2h), so 𝓡_h(τ) = 𝓡(τ−2h) for τ > 2h exactly; B_j changes by O(h) | correct; S_h has measure 1+Ch |
| (22.1), (22.4) | tan²(φ/2) = g/(1+g) for cos φ = 1/(1+2g) | correct, also numerically |

*Own tests.* Exact sup\|F_(2)\| at t = 12 for combs: at most .42 of πtB_2 (low ghosts need large t). Limit problem: max b_2 ≤ .73·B_2 in all cases (Section 3). For 2 to 4 components and 45 random or comb-like partners (`check_thm21.py`, exact pointwise values, \|T\|\|T′\| = 10): log\|F(y)\|−πTβ_i ≤ −.47 for all universal bounds (B1) with all fillings.

## 5. (25.1) and Theorem 21 (points 4, 5, 6)

- **(25.1).** First step of Section 23 for the hulls (τ_0 = 0: Δ = h_(1)−h_(2), q = h_(2), γ = g). Then Lemma 23 for C_i+[−η,η] and the set U. For Σ+[−h,h]: Δ and H+2γ do not change, q grows by 2h, so 𝓡 is upper semicontinuous there. (4 log 2/π)\|C\| = (8 log 2/2π)\|C\|. Correct.
- **Universal bounds.** (B1), (B2) are proved for every S = T′ with \|T′\| = 1 by a method that uses T′ only through its measure. So they do not use the theorem for the partner; there is no circle. If "good" sets are used inside (B2), "good" for C_i+[−h,h] with small h is needed (F3).
- **(25.2) for every partner.** (P1) is (S1) of Lemma 13 with Σ = T, S = T′: it needs A_η(T,T′) ≤ β_J on T∖J, which is a universal bound. (P2): W_K(x) ≤ πtΣ(τ_k−τ_{k−1})u_{U_k}(x) ≤ πtB_2 at every x, and the last term is π(σ_1−σ_2)t·u_{S_{2r}}(x). T^♯: A_x(T′,T) ≤ A_x(T′,T^♯). Correct for all T′. *Test:* all pairs (P1), (P2) of 45 sets T against random and comb-like partners: log\|F(x)\|−πT(κu(x)+β) ≤ .85.
- **Theorem 21(a).** The pair (κ,β) belongs to T′, the bound is for A(T,T′), where T has the larger e: ½κ(1−d(T))+β ≤ ½(κ−d(T)+2β), because κ ≥ 1; = ½(1+e(T′)−d(T)) ≤ ½(1+e(T)−d(T)) ≤ ½. In (N) (κ−1)u_T ≤ ½(κ−1) by (F1); the profile is admissible for (S2). Correct.
- **Theorem 21(b).** 1−d(T) ≤ 1−h(T) ≤ 1−h(T′) = (1−2β)/κ, κ > 0; so ½κ(1−d(T))+β ≤ ½(1−2β)+β = ½. κ < 1 is allowed. If h(T′) ≤ 0, then κ ≤ 1−2β and the bound holds for every d(T) ≥ 0. The infimum is attained, because finitely many pairs are considered. Correct.
- **Attack 6.** Equality in (b) needs h(T) = h(T′) = d(T) and equality in (F1) for T; the chain has no hidden loss of sign for β > ½ (then h > 1 and the hypothesis d ≥ h cannot hold). A pair that violates the conclusion would violate (25.2) for one of the sets. In 45 random pairs both sets satisfied (H′) (smallest d−h = .052), and log(1/δ) was smaller than for two intervals by more than 12. No counterexample, and by the proof there is none.

## 6. Issues

**Fatal:** none. **To be fixed:** none. **Small additions** (complete texts):
- **F1 (Lemma 24, q = 0).** Add before "Ψ is plurisubharmonic": "If q = 0, then Re Y is the Poisson integral of a positive measure of total mass lim πy·Re Y(iy) = 0; so Y ≡ 0, and ψ = max{(2/π)Re arccos(X/c),0} is subharmonic, because Re X > 0 or X ≡ 0. If H = 0, the first bound gives |Z| = 0."
- **F2 (Section 23).** Add: "E_k contains Σ_(1) and at least one more component, because τ_k ≤ σ_2."
- **F3 (B2).** Add: "If one uses that C_i is good, this is needed for C_i+[−h,h] and small h (normalised to measure 1), since (25.1) contains A*_+."
- **F4 (Section 24, last lines).** Add: "For Σ_h = Σ+[−h,h] we have g_h(τ) = g(τ−2h)−2h for τ > 2h, so the integrand for Σ_h at τ is the one for Σ at τ−2h, and B_j(Σ_h) = B_j(Σ)+O(h)."
- **F5 (Remark (1) after Theorem 21).** Add: "This does not give a constant that depends on ε only for all pairs of measurable sets; for this one needs in addition uniformity for sets Σ that are spread over many distant intervals."
- **F6 (Section 26).** Replace "value ≤ .51 instead of .5" by the values below.

## 7. Does this solve N131? What is missing

(1) **Theorem 21 is a correct reduction, but its hypothesis (D) is open, and numerically it fails with the bounds of this text.** Own search (`search_D2.py`; (F), (H′) with (B1), (B2), (P1), (P2); the reach conditions quoted in MAIN_READY_one_set.txt counted as "good", as a black box; the finer test (W) not included): 3976 sets with 3 to 5 components, and at the end
 T = (0,.037)∪(.088,.2484)∪(.269,.2984)∪(.3176,.3292)∪(.5819,1.3435): d = .2325, d−h = −.023, value of (F) = .519;
 T = (0,.8125)∪(1.0014,1.1194)∪(1.16,1.2203)∪(1.243,1.2524): d−h = −.021, value of (F) = .517.
So either better universal bounds or more good sets are needed. The shape is always the same: one component of length about .8, a second one of length .1 to .16 at distance .2 to .3, and a short tail near the second one. The limit problem (Section 3) shows room: there the true max b_2 was at most .73·B_2, while |U| can come close to 𝓡|S|. This suggests (numerical evidence only, two components) that the loss is in the step u_U ≤ ½|U| for strongly fragmented sets U, and not in Lemma 24.
(2) **Even with (D) one step is missing for the question of the sheet.** κ* is a supremum over all measurable pairs with one constant A_δ. Theorem 21 plus (D) gives A ≤ |S||Σ|/2 for fixed shapes, hence by Proposition 13(b) constants C(ε,K) for Σ in K intervals of length ≤ K|Σ|. A uniform statement for K → ∞ (many distant pieces in both sets) is not proved in these texts.
(3) **Novelty.** The inequality of Lemma 24 (a plurisubharmonic function of two holomorphic functions, sharp for q = 0) and the reduction to one set are new as far as the search of 30 December 2026 shows (see `n131_E2_audit_hostile.md`, Section 12).
(4) **Not checked:** weighted_reflection.md and limit_theorem.md; the Main Theorem (used for A*_+(C) ≤ ½|C| with two components); the exponent 8 log 2 (from the sheet); the programs of the constructor.
