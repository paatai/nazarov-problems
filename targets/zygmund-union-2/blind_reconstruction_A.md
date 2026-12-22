Curated by Paata Ivanisvili

# Blind reconstruction (level 1), target zygmund-union-2 (problem N132)

Reconstructor A. Statements: `blind_statements_A.md`, md5 00a9f11d166d7df657ef4c4dbaa41a4a. Started 05:09 PT, 22 December 2026. First version 05:20 PT.

Files read: the rules `/tmp/work/RULES_BLIND2.md` and the statements file. Nothing else in the target folder was opened; `code_blind_A/` is mine.

Disclosure of earlier exposure. In an earlier task today (problem N127) I read notes of other targets that mention N132 in a few lines. Those lines say that the quantitative Zygmund theorem for unions of two Zygmund sets is open, that the union of two quasi-independent sets is an open test case, and give a heuristic about shifts. They contain nothing about Theorem 1 or Propositions 3–4 or their proofs.

## Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| Theorem 1 | VALID (level 1) | Section 1, own complete proof, no imported theorem |
| Corollary 2 | VALID | Section 2, from Theorem 1 |
| Proposition 3 | VALID | Section 3, own proof |
| Proposition 4 | VALID | Section 4, own proof from the stated known fact |

The hints file `blind_hints_A.md` was not opened: the proof of Theorem 1 was complete at 05:57 PT, before I needed level 2. No correction to the statements is needed.

## 1. Theorem 1

If m = 1 then E has full measure and C(E,Λ) = 1. So let 1 − 1/J < m < 1.

**Constants.** They depend on J, R, m only.
- m′ = (m + 1 − 1/J)/2, so 1 − 1/J < m′ < m.
- η = (1/J − (1 − m′))/2 > 0 and c₀ = 1 − J(1 − m′ + η) = Jη > 0.
- N = ⌊JR/(4η²)⌋. Since η ≤ 1/(2J), N ≥ 1.
- κ ∈ (0,1) with J(κ + (Rκ)^{1/2}) ≤ ½.
- c = min{(m − m′)/N, m′κ} > 0.

**Notation.** Put Γ′_j = Λ ∩ Γ_j \ (Γ_1 ∪ … ∪ Γ_{j−1}). Then Λ is the disjoint union of the Γ′_j, and R(Γ′_j) ≤ R. Every f ∈ L²_Λ is an orthogonal sum f = Σ_jf_j with f_j ∈ L²_{Γ′_j}. ‖·‖ is the norm of L²(𝕋), and E − t = {x : x + t ∈ E}.

For measurable S ⊂ 𝕋 let A_j(S) be the compression to L²_{Γ′_j} of multiplication by 1_S − μ(S). In the basis (e_λ) it has zero diagonal and off-diagonal entries 1̂_S(λ − λ′), up to the order of the indices. So
(1) ‖A_j(S)‖²_HS ≤ R Σ_{r≠0}|1̂_S(r)|² = Rμ(S)(1 − μ(S)).

**Step 1 (very large sets).** If μ(E) ≥ 1 − κ, then ∫_E|f|² ≥ ½‖f‖² for f ∈ L²_Λ.

*Proof.* Let S = 𝕋 \ E. By (1), ∫_S|f_j|² ≤ (μ(S) + ‖A_j(S)‖)‖f_j‖² ≤ (κ + (Rκ)^{1/2})‖f_j‖². By Cauchy–Schwarz, ∫_S|f|² ≤ JΣ_j∫_S|f_j|² ≤ J(κ + (Rκ)^{1/2})‖f‖² ≤ ½‖f‖². ∎

**Step 2 (few bad directions when μ(E′) ≥ m′).** If μ(E′) ≥ m′, there is a subspace W ⊂ L²_Λ with dim W ≤ N and
‖f − P_Wf‖² ≤ c₀^{−1}∫_{E′}|f|² for all f ∈ L²_Λ.

*Proof.* Let S = 𝕋 \ E′, so μ(S) ≤ 1 − m′. By (1) the compact self-adjoint operator A_j(S) has at most R/(4η²) eigenvalues larger than η. Let V_j be the span of their eigenvectors and V = ⊕_jV_j. Then dim V ≤ JR/(4η²), hence dim V ≤ N.
- Let g ∈ L²_Λ, g ⊥ V. Then g_j ⊥ V_j for each j, so ∫_S|g_j|² ≤ (μ(S) + η)‖g_j‖², and by Cauchy–Schwarz ∫_S|g|² ≤ J(1 − m′ + η)‖g‖² = (1 − c₀)‖g‖². So ∫_{E′}|g|² ≥ c₀‖g‖².
- Let T be the compression of multiplication by 1_{E′} to L²_Λ, and W its spectral subspace for [0, c₀). If dim W > dim V, there is 0 ≠ g ∈ W with g ⊥ V. It satisfies ⟨Tg,g⟩ < c₀‖g‖², against the first item. So dim W ≤ N.
- W and W^⊥ are T-invariant and ⟨Tg,g⟩ ≥ c₀‖g‖² on W^⊥. So ∫_{E′}|f|² = ⟨TP_Wf, P_Wf⟩ + ⟨T(f − P_Wf), f − P_Wf⟩ ≥ c₀‖f − P_Wf‖². ∎

**Step 3 (choice of shifts).** Let m ≤ μ(E) ≤ 1 − κ. There are t_0 = 0, t_1, …, t_N ∈ 𝕋 such that the sets E_k = ⋂_{i=0}^{k−1}(E − t_i), 1 ≤ k ≤ N + 1, satisfy
(2) μ(E_k \ (E − t_k)) = c for 1 ≤ k ≤ N, and μ(E_{N+1}) ≥ m′.

*Proof.* Let t_0, …, t_{k−1} be chosen, 1 ≤ k ≤ N, with μ(E_k) = μ(E) − (k−1)c. This is ≥ m − Nc ≥ m′. Put g(t) = μ(E_k \ (E − t)).
- g is continuous on 𝕋, by continuity of translation in L¹.
- g(0) = 0, because E_k ⊂ E − t_0 = E.
- ∫_𝕋 g dt = μ(E_k)(1 − μ(E)) ≥ m′κ ≥ c, by Fubini.

So g takes the value c at some t_k, by the intermediate value theorem. Then μ(E_{k+1}) = μ(E_k) − c. After N steps μ(E_{N+1}) = μ(E) − Nc ≥ m′. ∎

**Step 4 (enlargement).** There is C₁ ≥ 1, depending on N and c₀ only, such that the following holds. Let m ≤ μ(E) ≤ 1 − κ, f ∈ L²_Λ, ‖f‖ = 1, and ∫_E|f|² ≤ θ with θ ∈ (0,1]. Then there is a measurable Ẽ ⊃ E with
μ(Ẽ) = μ(E) + c and ∫_Ẽ|f|² ≤ C₁θ^{1/(N+1)}.

*Proof.* Take t_i and E_k from Step 3, and put f_i(x) = f(x + t_i). Then f_i ∈ L²_Λ, ‖f_i‖ = 1, and
(3) ∫_{E−t_i}|f_i|² = ∫_E|f|² ≤ θ.
For each k in 1, …, N the set Ẽ = E ∪ (E_k + t_k) has measure μ(E) + μ(E_k \ (E − t_k)) = μ(E) + c. We must find a k for which f is small on E_k + t_k.

Put ρ = θ^{1/(2(N+1))}, so θ^{1/2} = ρ^{N+1}, and C = (N+1)c₀^{−1/2} + 2. If ρ ≥ 1/(2C), take k = 1; the bound holds as soon as C₁ ≥ 4C². So let ρ < 1/(2C) ≤ ¼.
- *A linear relation.* Apply Step 2 to E′ = E_{N+1}, which is contained in every E − t_i. By (3), ‖f_i − P_Wf_i‖ ≤ (θ/c₀)^{1/2} for 0 ≤ i ≤ N. The N + 1 vectors P_Wf_i lie in W and dim W ≤ N, so Σ_ia_iP_Wf_i = 0 for some a ∈ ℂ^{N+1} with Σ|a_i|² = 1. Hence ‖Σ_ia_if_i‖ ≤ Σ|a_i|(θ/c₀)^{1/2} ≤ ε₁ := (N+1)^{1/2}c₀^{−1/2}ρ^{N+1}.
- *The pivot.* Let k be the largest index with |a_k| ≥ (N+1)^{−1/2}ρ^k. It exists, since otherwise Σ|a_i|² < (N+1)^{−1}Σρ^{2i} ≤ 1. For i > k we have |a_i| < (N+1)^{−1/2}ρ^i ≤ ρ^{i−k}|a_k|, so Σ_{i>k}|a_i| ≤ 2ρ|a_k|.
- *Solving for f_k.* Put b_i = a_i/a_k, so |b_i| ≤ (N+1)^{1/2}ρ^{−N}. Then f_k = −Σ_{i<k}b_if_i + h with ‖h‖ ≤ ε₁/|a_k| + 2ρ ≤ (N+1)c₀^{−1/2}ρ + 2ρ = Cρ.
- *k ≥ 1.* For k = 0 this would give 1 = ‖f_0‖ ≤ Cρ < ½.
- *Smallness on E_k.* For i < k we have E_k ⊂ E − t_i, so ‖1_{E_k}f_i‖ ≤ ρ^{N+1} by (3). Therefore ‖1_{E_k}f_k‖ ≤ N(N+1)^{1/2}ρ^{−N}ρ^{N+1} + Cρ = C′ρ with C′ = N(N+1)^{1/2} + C.
- Hence ∫_{E_k+t_k}|f|² = ∫_{E_k}|f_k|² ≤ C′²ρ² = C′²θ^{1/(N+1)}, and ∫_Ẽ|f|² ≤ θ + C′²θ^{1/(N+1)} ≤ (1 + C′²)θ^{1/(N+1)}.

So C₁ = 1 + 4C² + C′² works. ∎

**Step 5 (conclusion).** Let μ(E) ≥ m, f ∈ L²_Λ, ‖f‖ = 1, and let θ_0 ∈ (0,1] with ∫_E|f|² ≤ θ_0. Put θ_{i+1} = min{1, C₁θ_i^{1/(N+1)}}; then θ_i ≤ θ_{i+1}. Start from E^0 = E and apply Step 4 as long as μ(E^i) ≤ 1 − κ. This gives sets E^i with μ(E^i) = μ(E) + ic and ∫_{E^i}|f|² ≤ θ_i. Since measures are at most 1, the process stops at some i ≤ L := ⌈1/c⌉ with μ(E^i) > 1 − κ. Step 1 gives ½ ≤ θ_i ≤ θ_L.

Now θ_L is a continuous non-decreasing function of θ_0 that tends to 0 with θ_0, and it depends only on N, C₁ and L. So θ_0 ≥ θ_* for some θ_* = θ_*(J,R,m) > 0. As θ_0 was any number in (0,1] with θ_0 ≥ ∫_E|f|², we get ∫_E|f|² ≥ θ_*. So F_{R,J}(m) = 1/θ_* works. ∎

**Remarks.**
- The hypothesis m > 1 − 1/J enters only in Step 2, through c₀ > 0. The relation behind the loss, the Cauchy–Schwarz step, is sharp for the model spaces of Proposition 3.
- Connectedness of 𝕋 enters only in Step 3, through the intermediate value theorem.
- For J = 1 the argument is a self-contained proof of the first known fact on the list. That fact is not used above.
- My first attempt (05:09–05:50 PT) used shifts in arithmetic progression. It needed an extra statement about the exits of E along progressions, which I could not prove. Choosing the shifts one after another, as in Step 3, makes that statement unnecessary.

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
