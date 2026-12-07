# AUDIT_paper_2 — paper/respectable-interior (independent paper audit 2)

Audited version: `main.tex` md5 16aa988f47c4d93b53e6a199ca776408 (819 lines), `main.pdf` md5 d134a56012a6a679c8d7fb8107f1a51a (16 pp.).
Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` not read). Started 2026-12-07 06:34 UTC.

Status: IN PROGRESS. Progress log: 06:58 derivations D1–D2 written; 07:10 §§1–9 of main.tex read and checked line by line
(no mathematical error found so far); BNP source checks done (quote verbatim, numbering of all cited items, both patches);
next: build, metadata, numerics reruns, references.

## Summary
(pending)

## FINAL VERDICT
(pending)

## Detailed checks
(pending)

## Derivations made before reading the paper's proofs (Lemma 9.1, Proposition 9.2)
Written at 06:58 UTC, after reading the statement of Lemma 9.1 (main.tex l. 719–721) and the one-line description of
Proposition 9.2 in the task / STATUS.md, and before reading main.tex l. 722–765. Notation of the paper: 1/p + 1/q = 1/2,
p' = p/(p−1), V_r = V_r^{1/p}, V^#_r Θ = z V_r^{1/p'}(z̄Θ).

**D1 (Lemma 9.1: h_{diag(Ψ₁,Ψ₂)} ≤ (h₁^p + h₂^p)^{1/p}).** Let Ψ = diag(Ψ₁, Ψ₂) and f = (f₁, f₂) ∈ H^q(C^{n₁}) ⊕ H^q(C^{n₂}) = H^q(C^{n₁+n₂}).
Then Ψf = (Ψ₁f₁, Ψ₂f₂) and P₋ acts coordinatewise, so ‖H_Ψ f‖₂² = ‖H_{Ψ₁}f₁‖₂² + ‖H_{Ψ₂}f₂‖₂² ≤ h₁²x² + h₂²y², x = ‖f₁‖_q, y = ‖f₂‖_q.
- p > 2 (q < ∞): pointwise |f|^q = (|f₁|² + |f₂|²)^{q/2} ≥ |f₁|^q + |f₂|^q, because q/2 ≥ 1 and (a+b)^s ≥ a^s + b^s for s ≥ 1, a, b ≥ 0;
  integrating, x^q + y^q ≤ ‖f‖_q^q. Hölder in R² with exponents p/2, q/2 (2/p + 2/q = 1):
  h₁²x² + h₂²y² ≤ (h₁^p + h₂^p)^{2/p}(x^q + y^q)^{2/q} ≤ (h₁^p + h₂^p)^{2/p}‖f‖_q².
- p = 2 (q = ∞): x, y ≤ ‖f‖_∞ since |f_j| ≤ |f| pointwise, so ‖H_Ψ f‖₂² ≤ (h₁² + h₂²)‖f‖_∞².
In both cases ‖H_Ψ f‖₂ ≤ (h₁^p + h₂^p)^{1/p}‖f‖_q. **Verdict on my derivation: VALID** (elementary; no limit, holds for every pair of blocks).

**D2 (Proposition 9.2: block family in M₃).** Fix ε > 0, r ∈ (−1, 1), and put Y_r := diag(y_r, εU) ∈ L^p(M₃), y_r := V_{−r}z̄ (scalar).
1. *Hankel bound, uniform in r.* Scalar z̄: P₋(z̄f) = f(0)z̄, so ‖H_{z̄}f‖₂ = |f(0)| ≤ ‖f‖₂ ≤ ‖f‖_q, with equality at f = 1: h_{z̄} = 1.
   By Möbius covariance (Prop. 3.3(a)) h_{y_r} = h_{z̄} = 1, and h_{εU} = εh_U. By D1, **h_{Y_r} ≤ (1 + ε^p h_U^p)^{1/p} for every r.**
2. *Distance lower bound by a constant-weight dual test function.* z is a dual extremal function of z̄ (⟨z̄, z⟩ = 1, |z| = 1), so by
   Prop. 3.3(d) θ_r := V^#_{−r}z = z(φ'_{−r})^{1/p'} ∈ H^{p'}_0 satisfies ⟨y_r, θ_r⟩ = 1; pointwise y_rθ_r = z·conj(φ_{−r})·φ'_{−r} = P_{−r} > 0 (Lemma 3.1(a)),
   and |θ_r| = P_{−r}^{1/p'}. Θ_U = AU* = zQ is dual extremal for U with ‖Θ_U(ζ)‖_{S₁} = tr A = 1. For α, β ≥ 0, Ξ := diag(αθ_r, βΘ_U) ∈ H^{p'}_0(M₃),
   ⟨Y_r, Ξ⟩ = α + εβ, and ‖Ξ(ζ)‖_{S₁} = αP_{−r}(ζ)^{1/p'} + β (trace norm is additive over orthogonal blocks). Hence
   **d_{Y_r} ≥ Λ(r) := sup_{λ ≥ 0} (1 + ελ) / N_r(λ)^{1/p'}, N_r(λ) := ∫_T (P_{−r}^{1/p'} + λ)^{p'} dm** (α = 1, β = λ; α = 0 gives only ε),
   a one-dimensional integral (P_{−r}(e^{iθ}) = (1−r²)/(1 + 2r cos θ + r²)) and a one-dimensional maximization.
3. *Limit.* Upper: (a+b)^{p'} ≥ a^{p'} + b^{p'} gives N_r(λ) ≥ ∫P_{−r} + λ^{p'} = 1 + λ^{p'}, so Λ(r) ≤ sup_λ (1+ελ)/(1+λ^{p'})^{1/p'} = (1+ε^p)^{1/p}
   (equality case of Hölder at λ = ε^{p−1}). Lower: P_{−r}^{1/p'} concentrates at −1 in L^{p'} (Lemma 4.2), so N_r(λ) → 1 + λ^{p'} for fixed λ
   (Lemma 4.3(b) with A = λ); with λ = ε^{p−1}, liminf Λ(r) ≥ (1+ε^p)/(1+ε^p)^{1/p'} = (1+ε^p)^{1/p}. So **Λ(r) → (1+ε^p)^{1/p} as r → 1**
   (also d_{Y_r} ≤ ‖Y_r‖_p = (∫max(P_{−r}, ε^p)dm)^{1/p} ≤ (1+ε^p)^{1/p}, so d_{Y_r} → (1+ε^p)^{1/p} as well).
4. *Consequence.* Y_r is weird as soon as Λ(r) > (1 + ε^p h_U^p)^{1/p}; since h_U < 1 (Thm. 2.5) this holds for all r close to 1. As V_r
   preserves weirdness and V_rV_{−r} = id (Lemma 3.2(ii)), V_rY_r = diag(z̄, εV_rU) = Φ₀ + εV_r(0 ⊕ U) (U in the lower right 2×2 block) is weird,
   at L^p-distance ε‖U‖_p = ε from Φ₀; padding with zeros (Lemma 2.2(a)) gives the same in L^p(M_{m,n}) for m, n ≥ 3. This is a second
   proof that Φ₀ is not an interior point of R_p (for m, n ≥ 3), with the perturbation 0 ⊕ U ⊕ 0 instead of U ⊕ 0, and with a
   sufficient threshold "Λ(r) > (1 + ε^p h_U^p)^{1/p}" that involves only h_U and the 1-D quantity Λ(r).
5. *Caveat to check in the paper.* The threshold is explicit only modulo h_U. The numerics give h_asc, a **lower** bound for h_U, and
   (1 + ε^p h_asc^p)^{1/p} ≤ (1 + ε^p h_U^p)^{1/p}; so the crossing of Λ(r) with the level computed from h_asc is not a proven sufficient
   threshold (it is an estimate; a rigorous threshold would need a rigorous upper bound for h_U).
**Verdict on my derivation: VALID** (every step is Lemma 3.1–4.3 or Prop. 3.3; no use of BNP Thm. 4.4/6.1).

## Required changes
(pending)

## Optional suggestions
(pending)
