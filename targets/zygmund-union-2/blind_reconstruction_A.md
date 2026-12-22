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

## 1. Theorem 1 (in progress)

Generic directions are proved; the finite-dimensional bad directions are open. To be completed.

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
