Curated by Paata Ivanisvili

# Blind reconstruction (level 1), target zygmund-union-2 (problem N132)

Reconstructor A. Statements: `blind_statements_A.md`, md5 00a9f11d166d7df657ef4c4dbaa41a4a. Started 05:09 PT, 22 December 2026. First version 05:20 PT.

Files read: the rules `/tmp/work/RULES_BLIND2.md` and the statements file. Nothing else in the target folder was opened; `code_blind_A/` is mine.

Disclosure of earlier exposure. In an earlier task today (problem N127) I read notes of other targets that mention N132 in a few lines. Those lines say that the quantitative Zygmund theorem for unions of two Zygmund sets is open, that the union of two quasi-independent sets is an open test case, and give a heuristic about shifts. They contain nothing about Theorem 1 or Propositions 3–4 or their proofs.

## Verdicts (first version)

| Claim | Verdict | Basis |
|---|---|---|
| Theorem 1 | in progress | Section 1 |
| Corollary 2 | VALID, given Theorem 1 | Section 2 |
| Proposition 3 | VALID | Section 3, own proof |
| Proposition 4 | VALID | Section 4, own proof from the stated known fact |

## 1. Theorem 1 (level 1 work, 05:09–05:50 PT)

Fix J, R and m > 1 − 1/J. The case m = 1 is trivial (C = 1), so let m < 1. Choose 1 − 1/J < m′ < m, put η = (1/J − (1 − m′))/2 and c₀ = 1 − J(1 − m′ + η) > 0, and let N = ⌊JR/(4η²)⌋. Replacing Γ_j by Γ′_j = Λ ∩ Γ_j \ (Γ_1 ∪ … ∪ Γ_{j−1}), we may assume that Λ is the disjoint union of the Γ′_j and that R(Γ′_j) ≤ R. Write f = Σ_j f_j with f_j ∈ L²_{Γ′_j}; these pieces are orthogonal.

**Lemma A (few bad directions for large sets).** If μ(E′) ≥ m′, there is a subspace W(E′) ⊂ L²_Λ with dim W ≤ N such that ‖f − P_W f‖² ≤ c₀^{−1}∫_{E′}|f|² for every f ∈ L²_Λ.

*Proof.* Put S = 𝕋 \ E′, so μ(S) ≤ 1 − m′. For each j, the compression A_j of multiplication by 1_S − μ(S) to L²_{Γ′_j} has ‖A_j‖²_HS ≤ Rμ(S)(1 − μ(S)) ≤ R/4, as in Proposition 3(b). Let V_j be the span of its eigenvectors with |eigenvalue| > η; then dim V_j ≤ R/(4η²). Put V = ⊕_jV_j, so dim V ≤ N.
- If g ∈ L²_Λ and g ⊥ V, then each piece satisfies g_j ⊥ V_j. Hence ‖1_Sg_j‖² ≤ (μ(S)+η)‖g_j‖², and by Cauchy–Schwarz
  ‖1_Sg‖² ≤ (Σ_j‖1_Sg_j‖)² ≤ J(μ(S)+η)‖g‖² ≤ (1−c₀)‖g‖², so ∫_{E′}|g|² ≥ c₀‖g‖².
- Let T be the compression of multiplication by 1_{E′} to L²_Λ, and W its spectral subspace for [0, c₀). If dim W > dim V, some 0 ≠ g ∈ W ∩ V^⊥ would satisfy ⟨Tg,g⟩ < c₀‖g‖², contradicting the first item. So dim W ≤ N.
- W is T-invariant and ⟨Tg,g⟩ ≥ c₀‖g‖² on W^⊥. So for f = w + g with w ∈ W, g ∈ W^⊥: ∫_{E′}|f|² = ⟨Tw,w⟩ + ⟨Tg,g⟩ ≥ c₀‖g‖². ∎

Proposition 3 shows that the Cauchy–Schwarz step is sharp at μ(S) = 1/J.

**Lemma B (shifts).** For t ∈ ℝ let f_t(x) = f(x+t) and ω_E(t) = μ(E \ (E − t)). Then f_t ∈ L²_Λ, and ω_E(t) → 0 as t → 0 (continuity of translation in L¹). If t_1, …, t_N satisfy Σ_i ω_E(t_i) ≤ m − m′, then E* = E ∩ ⋂_i(E − t_i) has μ(E*) ≥ m′. Moreover ∫_{E*}|f_{t_i}|² ≤ ∫_E|f|², because E* + t_i ⊂ E.

**Consequence (approximate recurrence).** Let ∫_E|f|² ≤ θ‖f‖² with ‖f‖ = 1, and let h > 0 be so small that Σ_{i≤N} ω_E(ih) ≤ m − m′.
- By Lemmas A and B, f_0, f_h, …, f_{Nh} all lie within distance (θ/c₀)^{1/2} of the same space W(E*), whose dimension is at most N.
- So some unit a ∈ ℂ^{N+1} gives ‖Σ_i a_i f_{ih}‖ ≤ ((N+1)θ/c₀)^{1/2} =: ε₁. By translation invariance the same bound holds for Σ_i a_i f_{(k+i)h} for every k ∈ ℤ.
- In Fourier terms, Σ_λ|f̂(λ)|²|p(e^{2πiλh})|² ≤ ε₁², where p(w) = Σ_i a_i w^i.
- By the Nazarov–Turán inequality for the N+1 exponentials in p (L² norm 1 on the circle), |p| < δ only on a union of at most N arcs of total length ≤ Aδ^{1/N}. So the spectral measure of f lies, up to ε₁²/δ², on the λ with λh mod 1 in these arcs.
- Along each orbit k ↦ f(x + kh), f is then an exponential sum with at most N terms, up to errors O(kδ^{1/N} + ε₁/δ) in L²(dx).

**Spreading lemma (own proof).** Notation: for t ∈ 𝕋 let G_E(t) = μ(E \ ⋂_{i=1}^N (E − it)) and E⁺_n(t) = ⋂_{i=1}^n (E + it). Let μ(E) ≥ m′, f ∈ L²_Λ, ‖f‖ = 1, ∫_E|f|² ≤ θ ≤ 1 and G_E(t) ≤ μ(E) − m′. Then for some 1 ≤ n ≤ N,
∫_{E ∪ E⁺_n(t)} |f|² ≤ C₁θ^{1/(N+1)}, with C₁ = C₁(N, c₀).

*Proof.* If θ is above a threshold depending only on N and c₀, the bound is trivial for C₁ large (‖f‖ = 1). So let θ be small.
1. E* = E ∩ ⋂_{i≤N}(E − it) has μ(E*) = μ(E) − G_E(t) ≥ m′. As above, some unit a ∈ ℂ^{N+1} gives Σ_λ|f̂(λ)|²|p(w_λ)|² ≤ ε₁² := (N+1)θ/c₀, where p(w) = Σ_i a_i w^i and w_λ = e^{2πiλt}.
2. On |w| = 1 one has |p(w)| ≥ 9^{−N} Π_{|ζ_l| ≤ 2} |w − ζ_l|, with ζ_l the roots of p.
   - For |ζ_l| > 2 the factor |w − ζ_l| lies between |ζ_l|/2 and 3|ζ_l|/2.
   - Let β be the leading coefficient times Π_{|ζ_l|>2}|ζ_l|. Since max_{|w|=1}|p| ≥ ‖p‖_{L²(circle)} = 1, one gets β ≥ (2/9)^N.
   (If there are no roots with |ζ_l| ≤ 2, then |p| ≥ 9^{−N} on the circle, which contradicts step 1 for small θ.)
3. Put δ = ε₁^{N/(N+1)} and s = 9ε₁^{1/(N+1)}. If |p(w_λ)| ≤ δ, then |w_λ − ζ_l| ≤ s for some root with ||ζ_l| − 1| ≤ s, hence |w_λ − u_l| ≤ 2s for u_l = ζ_l/|ζ_l|. Let q(w) = Π_l(w − u_l) over these roots, of degree n ≤ N. It is monic with |q(0)| = 1 and |coefficients| ≤ 2^N. Then |q(w_λ)| ≤ 2^N s if |p(w_λ)| ≤ δ, and the other λ carry mass ≤ ε₁²/δ². Hence Σ_λ|f̂(λ)|²|q(w_λ)|² ≤ 4^N(s² + ε₁²/δ²) ≤ C θ^{1/(N+1)}. (If n = 0 then q = 1 and this contradicts ‖f‖ = 1 for small θ.)
4. By translation invariance, r := f + Σ_{i<n} q_i f(· − (n−i)t) satisfies ‖r‖² ≤ Cθ^{1/(N+1)}. On E⁺_n(t) all points x − jt, 1 ≤ j ≤ n, lie in E, so ∫_{E⁺_n}|f|² ≤ (N+1)(‖r‖² + N4^Nθ) ≤ C₁′θ^{1/(N+1)}. ∎

Since n ≤ N, E⁺_n(t) ⊇ E⁺_N(t). So the measure gain is at least d_E(t) := μ(E⁺_N(t) \ E), the measure of the points just after N consecutive points of E on the t-orbit.

**Lemma S (shift selection; NOT proved).** For N ≥ 1, m > 0, κ ∈ (0, ½) and c₁ > 0 there is c₂ > 0 such that every measurable E with m ≤ μ(E) ≤ 1 − κ has some t ∈ 𝕋 with G_E(t) ≤ c₁ and d_E(t) ≥ c₂.

**Theorem 1 follows from Lemma S.**
- *Large sets.* By Cauchy–Schwarz over the pieces and the bound ‖A_j‖ ≤ ‖A_j‖_HS ≤ (Rμ(S))^{1/2}, μ(S) ≤ κ gives ∫_S|f|² ≤ J(κ + (Rκ)^{1/2})‖f‖² ≤ ½‖f‖² for κ = κ(J,R) small. So sets of measure ≥ 1 − κ have C ≤ 2.
- *Iteration.* For E with m ≤ μ(E) ≤ 1 − κ and ∫_E|f|² ≤ θ‖f‖², apply Lemma S with c₁ = m − m′ and the spreading lemma. This enlarges E by measure ≥ c₂, while the smallness θ becomes C₁θ^{1/(N+1)}. After at most 1/c₂ steps the set has measure > 1 − κ, so the last smallness is ≥ ½. Hence θ ≥ θ_*(J,R,m) > 0, and F_{R,J}(m) = 1/θ_* works.

*On Lemma S.* The map t ↦ G_E(t) is continuous with G_E(0) = 0, and its average over t is ≥ μ(E)(1 − μ(E)). So for small c₁ there are t with G_E(t) = c₁. The difficulty is to find such a t at which a definite part of the exits from E occurs after N consecutive points of E. For intervals, and for sets that look self-similar, this is easy. A counting argument gives d_E(t) ≥ ω_E(Kt) − (K−1)ω_E(t) for K ≥ N; so near-additivity of ω_E at one scale suffices. Sets with structure at many scales at once are the open case. In the limit (Furstenberg–Szemerédi type) one meets sets that are full on one part and periodic, with period prime to t, on another; there a larger shift works.

## 2. Corollary 2 from Theorem 1

Let m = 1 − 1/J + ε, so 1 − 1/J < m < 1, and put δ = (2F_{R,J}(m))^{−1/2}. Let f ∈ L²_Λ with f ≠ 0 and E = {|f| < δ‖f‖₂}. If μ(E) ≥ m, Theorem 1 gives ‖f‖₂² ≤ F_{R,J}(m)∫_E|f|² ≤ F_{R,J}(m)δ²‖f‖₂² = ½‖f‖₂², a contradiction. For f = 0 the set is empty. So μ{|f| < δ‖f‖₂} < 1 − 1/J + ε. ∎

## 3. Proposition 3

Since Γ ⊂ Jℤ, every g ∈ L²_Γ satisfies g(x + 1/J) = g(x). σ_j is unimodular and equals ω^{jk} on [k/J,(k+1)/J), ω = e^{2πi/J}.

(a) Multiplication by σ_j is unitary on L²(𝕋), so H_j = σ_jL²_Γ is closed. For j ≠ j′ in {1,…,J} and g, g′ ∈ L²_Γ, the function g ḡ′ has period 1/J, so
⟨σ_jg, σ_{j′}g′⟩ = Σ_{k=0}^{J−1} ω^{(j−j′)k} ∫_{k/J}^{(k+1)/J} g ḡ′ = (Σ_{k=0}^{J−1} ω^{(j−j′)k}) ∫_0^{1/J} g ḡ′ = 0,
because 0 < |j − j′| < J.

(b) For u = σ_jg: ∫_E|u|² = ∫_E|g|² and ‖u‖ = ‖g‖. On L²_Γ let A be the compression of multiplication by 1_E − μ(E). Its matrix in the basis (e_λ)_{λ∈Γ} is 1̂_E(λ − λ′) off the diagonal and 1̂_E(0) − μ(E) = 0 on it. Hence
‖A‖²_HS = Σ_{r≠0} #{(λ,λ′) ∈ Γ² : λ − λ′ = r}·|1̂_E(r)|² ≤ R Σ_{r≠0}|1̂_E(r)|² = Rμ(E)(1 − μ(E)) ≤ R/4.
A is compact and self-adjoint, with eigenvalues α_i satisfying Σα_i² ≤ R/4. Let V′ be the span of the eigenvectors with |α_i| > η; then dim V′ ≤ R/(4η²), and |⟨Ag,g⟩| ≤ η‖g‖² for g ⊥ V′. Take V = σ_jV′; u ⊥ V in H_j iff g ⊥ V′, since multiplication by σ_j is unitary. (The hypothesis Γ ⊂ Jℤ is not needed for (b).)

(c) Σ_{j=1}^J ω^{jk} = J if J | k and 0 otherwise, so Σ_jσ_j = J·1_{[0,1/J)}. For g ∈ L²_Γ, u_g = Σ_jσ_jg = J·1_{[0,1/J)}g ∈ H_1 + … + H_J vanishes on [1/J,1). If u_g = 0 then g = 0 on [0,1/J), hence everywhere by periodicity. So g ↦ u_g is injective, and since Γ is infinite these functions form an infinite-dimensional space. ∎

Numerical check (J = 3, lacunary Γ; `code_blind_A/check_props.py`): orthogonality to 1e−15, u vanishes on [1/J,1) to 4e−15, and the Hilbert–Schmidt bound holds.

## 4. Proposition 4

**Step 1: λ₄(F)⁴ ≤ 4(1+R).** For a set S ⊂ ℤ^r with R(S) ≤ R and f = Σ_{k∈S}c_kz^k, Parseval on 𝕋^r applied to |f|² gives
‖f‖₄⁴ = Σ_h |Σ_{k−k′=h} c_k c̄_{k′}|².
The term h = 0 is ‖c‖⁴. For h ≠ 0 the inner sum has at most R terms, so by Cauchy–Schwarz it is at most R Σ_{k−k′=h}|c_k|²|c_{k′}|². Summing over h ≠ 0 gives at most R‖c‖⁴, so ‖f‖₄⁴ ≤ (1+R)‖c‖⁴.
For F = Λ₁ ∪ Λ₂ split c = c¹ + c², supported on Λ₁ and on Λ₂ \ Λ₁; subsets do not increase R. By Minkowski,
‖f‖₄ ≤ (1+R)^{1/4}(‖c¹‖ + ‖c²‖) ≤ (1+R)^{1/4}√2‖c‖.

**Step 2.** The known fact applies, because F is κ-separated. With ‖f‖₂ = 1 it gives P(|f| ≤ ε) ≤ 8·4(1+R)ε^γ = 32(1+R)ε^γ.

**Step 3.** Given E with P(E) > 0, put ε₀ = (P(E)/(64(1+R)))^{1/γ} ≤ 1. Then P(|f| ≤ ε₀) ≤ P(E)/2, so P(E ∩ {|f| > ε₀}) ≥ P(E)/2 and ∫_E|f|² ≥ ε₀²P(E)/2. This is the second inequality for ‖f‖₂ = 1, and the general case follows by homogeneity. ∎

Numerical check: for a union of two R = 1 sets in {0,1,2}⁶, the sampled ratio ‖f‖₄/‖c‖₂ stayed at most 1.16, below (8)^{1/4} = 1.68.
