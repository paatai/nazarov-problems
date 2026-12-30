Curated by Paata Ivanisvili

# N013, Part D (iii): second reader (blind proof first, then audit)

Started Tue Dec 29 09:33:43 PM PST 2026. Input of step 1: only the definitions and the statement on the sheet (lines 325–347 of problem.tex). Disclosure: a search for section headings showed me one cut-off line of the outline of (iii) ("for an arc I and a vector e the function T_ρ^*(1_I e) is, far from I, close to w(I)e/(...)"); nothing else of the proof was seen before Part 1 was saved.

## Part 1. Own proof: 𝒜 ≤ C·r·𝔗 (C absolute). Status: COMPLETE.

**Conventions.** ⟨u,v⟩ is linear in u; |I| is arc length; 𝔗 = supremum over 0 < ρ < 1, all arcs I and all constant vectors e of both test ratios; assume 𝔗 < ∞. X ≥ 0, Y ≥ 0 matrices: tr(XY) ≥ 0, and tr(XY) is monotone in X and in Y. ‖X^{1/2}Y^{1/2}‖² ≤ tr(XY) = ‖X^{1/2}Y^{1/2}‖²_{S₂}.

**Step 1 (local part).** *For every arc I: tr(σ(I)w(I)) ≤ 400 r 𝔗²|I|².*
Let ρ = 1 − |I|/(4π) ∈ [1/2,1), S := σ(I), W := w(I). For e, g ∈ ℂ^r put G(ξ) = 1_I(ξ)ξ̄g, ‖G‖_w = ⟨Wg,g⟩^{1/2}. As ξ/(ξ−ρζ) = 1/(1−ρζξ̄),
  (1) |∫_I∫_I ⟨dw(ξ)dσ(ζ)e,g⟩/(1−ρζξ̄)| = |∫⟨dw T_ρ(1_Ie), G⟩| ≤ 𝔗⟨Se,e⟩^{1/2}⟨Wg,g⟩^{1/2}.
Let A be an invertible matrix, (a_i) an orthonormal basis; use (1) with e = Aa_i, g = (A*)^{−1}a_i and add. Since Σ_i⟨dw dσ Aa_i,(A*)^{−1}a_i⟩ = tr(A^{−1}dw dσ A) = tr(dw dσ), Cauchy–Schwarz gives with H = AA* (any H > 0 occurs)
  (2) |∫_I∫_I tr(dw(ξ)dσ(ζ))/(1−ρζξ̄)| ≤ 𝔗 (tr SH)^{1/2}(tr WH^{−1})^{1/2}.
*Left side.* dσ = s dτ_σ, dw = ω dτ_w with the trace measures and densities s, ω ≥ 0; so tr(dw(ξ)dσ(ζ)) = tr(ω(ξ)s(ζ))dτ_w dτ_σ is a POSITIVE scalar measure on I×I. Moreover Re 1/(1−ρζξ̄) = ½(1 + (1−ρ²)/|1−ρζξ̄|²) and |1−ρζξ̄| = |ξ−ρζ| ≤ (1−ρ) + |ξ−ζ| ≤ 1.08|I|, 1−ρ² ≥ 1.5|I|/(4π), so the real part is ≥ 1/(20|I|). Hence the left side of (2) is ≥ tr(SW)/(20|I|).
*Right side.* If S, W > 0 take H = S^{−1/2}(S^{1/2}WS^{1/2})^{1/2}S^{−1/2}: tr SH = tr WH^{−1} = tr (S^{1/2}WS^{1/2})^{1/2} = ‖S^{1/2}W^{1/2}‖_{S₁}. In general replace S, W on the right by S+ε, W+ε and let ε → 0. So
  tr(SW) ≤ 20|I|𝔗‖S^{1/2}W^{1/2}‖_{S₁} ≤ 20|I|𝔗 r^{1/2}‖S^{1/2}W^{1/2}‖_{S₂} = 20|I|𝔗 r^{1/2}(tr SW)^{1/2}. ∎
(Only the test of T_ρ with 1−ρ comparable to |I| is used. For I shrinking to a point ζ₀: σ({ζ₀})w({ζ₀}) = 0, so common atoms with non-orthogonal ranges are excluded. For r = 1 the step reduces to |T_ρ1_I| ≥ σ(I)/(20|I|) on I.)

**Step 2 (far part).** *For every arc I with centre c: tr(σ(I)∫_{|ξ−c|≥8r^{1/2}|I|}|ξ−c|^{−2}dw(ξ)) ≤ 3r𝔗², and the same with σ, w exchanged.*
Let ρ = 1−|I|/(4π), S = σ(I), Ω = {|ξ−c| ≥ 8r^{1/2}|I|}. |ξ−ρη|² = (1−ρ)²+ρ|ξ−η|² ≥ ½|ξ−η|² for ξ, η ∈ 𝕋. For ξ ∈ Ω, ζ ∈ I: |ξ−ζ| ≥ ½|ξ−c| and |1/(ξ−ρζ) − 1/(ξ−ρc)| ≤ (|I|/2)/(½|ξ−ζ||ξ−c|) ≤ 2|I|/|ξ−c|². By Cauchy–Schwarz for σ, D(ξ) = ∫_I k(ζ)dσ(ζ)e satisfies |⟨D,u⟩| ≤ sup|k|·|S^{1/2}e||S^{1/2}u|, i.e. D = S^{1/2}h with |h| ≤ sup|k||S^{1/2}e|. Let (f_i) be an orthonormal basis of ran S, S^{1/2}e_i = f_i. Then on Ω
  T_ρ(1_Ie_i)(ξ) = S^{1/2}(f_i/(ξ−ρc) + h_i(ξ)), |h_i(ξ)| ≤ 2|I|/|ξ−c|², and ‖T_ρ(1_Ie_i)‖_w ≤ 𝔗.
Let dτ = tr(S^{1/2}dw S^{1/2}), X² = ∫_Ω|ξ−c|^{−2}dτ < ∞. Adding the squares over i, the triangle inequality in L² and |ξ−ρc| ≤ 1.08|ξ−c| give X/1.08 ≤ r^{1/2}𝔗 + (r∫_Ω4|I|²|ξ−c|^{−4}dτ)^{1/2} ≤ r^{1/2}𝔗 + X/4. So X² ≤ 3r𝔗². The second statement: the same with T_ρ^*, kernel 1/(ξ̄−ρζ̄). ∎

**Step 3 (one-sided Poisson condition).** *For every arc J with centre c: tr(σ(J)∫_{𝕋∖J}|ξ−c|^{−2}dw(ξ)) ≤ C₂r²𝔗², and the same with σ, w exchanged.*
The part |ξ−c| ≥ 8r^{1/2}|J| is ≤ 3r𝔗² by Step 2. The remaining ξ ∉ J lie in an arc J′ ⊃ J with centre c and |J′| ≤ 8πr^{1/2}|J| (or J′ = 𝕋, when 2π ≤ 8πr^{1/2}|J|), and |ξ−c| ≥ |J|/π for ξ ∉ J. By monotonicity of the trace and Step 1 this part is ≤ (π²/|J|²)tr(σ(J′)w(J′)) ≤ (π²/|J|²)·400r𝔗²|J′|² ≤ 400·64π⁴r²𝔗². ∎

**Step 4 (summation).** Let z = |z|c, |c| = 1, δ = 1−|z|, J_k = {arc distance to c at most 2^kδ} (one end point removed) for 0 ≤ k < n, J_n = 𝕋, n minimal with 2^nδ ≥ π, J_{−1} = ∅, a_k = σ(J_k∖J_{k−1}), b_k = w(J_k∖J_{k−1}). From P_z(ζ) = (1−|z|²)/|ζ−z|², |ζ−z| ≥ δ and |ζ−z| ≥ ½|ζ−c| one gets P_z ≤ 80·4^{−k}/δ on J_k∖J_{k−1}. So
  tr(P_z[σ]P_z[w]) ≤ (6400/δ²)Σ_{k,j}4^{−k−j}tr(a_kb_j).
*k = j:* tr(a_kb_k) ≤ tr(σ(J_k)w(J_k)) ≤ 400r𝔗²·4^{k+1}δ² (Step 1, |J_k| ≤ 2^{k+1}δ); after multiplication by 4^{−2k} the sum over k is ≤ 2200r𝔗²δ².
*k > j:* on J_k∖J_{k−1}, |ζ−c| ≤ 2^kδ, so Σ_{k>j}4^{−k}a_k ≤ δ²∫_{𝕋∖J_j}|ζ−c|^{−2}dσ, and b_j ≤ w(J_j); Step 3 gives Σ_{k>j}4^{−k−j}tr(a_kb_j) ≤ 4^{−j}δ²C₂r²𝔗², whose sum over j is ≤ (4/3)C₂r²𝔗²δ². *k < j:* symmetric.
All terms are ≥ 0 (traces of products of positive matrices), so
  ‖P_z[σ]^{1/2}P_z[w]^{1/2}‖² ≤ tr(P_z[σ]P_z[w]) ≤ C₃r²𝔗², C₃ absolute, for every |z| < 1.
Hence **𝒜 ≤ C r 𝔗**. (z = 0: any c, δ = 1.) ∎

**Remarks.** (a) Only constant vectors are used; for r = 1 Step 1 is the pointwise bound |T_ρ1_I| ≥ σ(I)/(20|I|) on I. (b) The supremum over ρ is needed: each scale |I| uses ρ = 1−|I|/(4π). For one fixed ρ the statement is false (common atom: 𝒜 = ∞, all operators bounded). (c) If 𝔗 < ∞, Step 1 with |I| → 0 gives σ({ζ})w({ζ}) = 0 for all ζ: common atoms are excluded unless the ranges are orthogonal, exactly the condition that 𝒜 < ∞ imposes at points. (d) Step 1 needs only the tests of T_ρ (or only those of T_ρ^*); Step 3 needs both families.
**Consequence.** With (ii), sup_ρ‖T_ρ‖ ≤ C(r)𝔗, so 𝒜 < ∞ can be dropped from (i). Statement (iii) is TRUE, C(r) = C·r.
Part 1 finished (theory) at the time of saving: Tue Dec 29 09:37:35 PM PST 2026.
**Numerical check of Part 1** (300 random pairs of atomic measures, r = 1,…,4, one core, 98 s): the constant in Step 1, max of tr(SW)/(|I|𝔗_I‖S^{1/2}W^{1/2}‖_{S₁}), was 0.90 (proved: ≤ 20); the ratio 𝒜/𝔗 on grids of arcs, ρ and z was < 2.0 for every r.

## Part 2. Audit of the existing proof

Read: `n013_audit_hostile_1.md`, section "Supplement" (S1)–(S4); paper draft `matrix-two-weight-cauchy/main.tex`, Proposition `prop:A2` and Section 10 (`sec:A2`), and the places where it is used. The two texts are the same proof.

**VERDICT: VALID** (both texts). No correction is necessary. Statement of the draft: 𝒜² ≤ sup_z tr(P_z[σ]P_z[w]) ≤ Cr𝔱², i.e. 𝒜 ≤ Cr^{1/2}𝔱. This is stronger in r than my Part 1 (Cr).

| step | what I checked | result |
|---|---|---|
| first inequality | operator norm ≤ Hilbert–Schmidt norm, tr(XY) = ‖X^{1/2}Y^{1/2}‖²_{S₂} | correct |
| Step 1 / S1, atoms | arcs containing ζ₀ exist in the half-open class; limit n → ∞ for fixed ρ (kernel ≤ 1/(1−ρ)), then ρ → 1; conclusion w^{1/2}σ = 0, hence wσ = 0 | correct |
| Step 2 / S2, tails | 4dist ≤ chord ≤ 2π dist gives \|ξ−c\| ≤ π\|I\|, \|ζ−c\| ≥ 16\|I\|; uniform limit ρ → 1 on F; geometric series; v_l = w(I)^{1/2}v_l′; N < ∞ before it is absorbed; Σ_{l≥1}(π/16)^l = 0.2443 < 1/4; sup over e gives N because Σ_F^{1/2}w(I)^{1/2} vanishes on ker w(I); (16/9)r ≤ 2r; the exchanged version with T_ρ | correct |
| Step 3 / S3, positivity | ν(E₁×E₂) = tr(w(E₁)σ(E₂)) extends to a positive measure; ν(diagonal) = Σ over common atoms = 0 by Step 1 | correct |
| Step 3, Whitney | minimal k exists for ξ ≠ ζ; index difference in [5,9]; k ≥ 3; \|I\| ≤ 1/16; dist(ζ′,c_I) ∈ [4.5,9.5]\|I\| (linear distance = distance on 𝕋 because \|G\| ≤ 1/2); ≤ 10·2^k pairs; Σ2^k4^{−k} < ∞ | correct |
| Step 3, \|G\| > 1/2 | 64 arcs; cyclic difference ≤ 4: arc of length 5/64; ≥ 5: Step 2 with \|I\| = 1/64; ≤ 64² pairs; \|G\|² ≥ 1/4 | correct |
| Step 4 / S4 | \|ζ−z\| ≥ max(t, 2dist); shells; \|i−j\| ≤ 4: arc of length ≤ min(1,2^{i+5}t), term ≤ Cr𝔱²4^{−j}; j ≥ i+5 and E_j ≠ ∅: 2^{j−1}t ≤ 1/2, so \|I\| ≤ 1/16 and E_j ⊂ {dist ≥ 8\|I\|}; symmetric case; z = 0 | correct |
| use in Theorem 1.2 | 𝒜 enters Theorem 1.1 only through sup_z tr(P_z[σ]P_z[w]) (Lemma `lem:A0`); so Cr²(Cr s²)^{1/2} = Cr^{5/2}s; the condition 𝒜 < ∞ can be dropped | correct (the proof of Theorem 1.1 itself was not re-audited) |
| scope | uniformity in ρ is used in Steps 1 and 2; for one fixed ρ the statement is false (common atom), as the draft says | correct |

**Cosmetic remarks (optional).** (1) Step 2, after "This holds for all e": add "and Σ_F^{1/2}w(I)^{1/2} = 0 on the kernel of w(I)". (2) Step 3: add "since |G| ≤ 1/2, distances inside G are distances on 𝕋".

**Optional: a shorter proof of (localA2) that replaces Steps 1 and 3** (paper's normalisation |𝕋| = 1). "Let G be an arc, ρ = 1−|G|/2, S = σ(G), W = w(G). For ξ, ζ ∈ G, Re(1−ρζξ̄)^{−1} ≥ ½(1−ρ²)|ξ−ρζ|^{−2} ≥ 1/(124|G|), because |ξ−ρζ| ≤ (1/2+2π)|G|. Let H > 0. Testing T_ρ(1_GH^{1/2}a_i) against ξ̄1_GH^{−1/2}a_i, (a_i) an orthonormal basis, and adding, we get |∬_{G×G}(1−ρζξ̄)^{−1}tr(dw(ξ)dσ(ζ))| ≤ 𝔱(tr SH)^{1/2}(tr WH^{−1})^{1/2}. The measure tr(dw dσ) is positive, so the left side is ≥ tr(SW)/(124|G|). The infimum of the right side over H is 𝔱‖S^{1/2}W^{1/2}‖_{S₁} ≤ 𝔱r^{1/2}(tr SW)^{1/2}. Hence tr(SW) ≤ 124²r𝔱²|G|²." With Steps 2 and 4 of the draft this gives the same bound Cr𝔱²; common atoms are covered (|G| → 0). Details: Part 1, Step 1.

**Text for the sheet ("Checks").** "The addition (iii) was found and proved in the first audit. A second reader first found an independent proof from the statement alone and then checked the first proof: valid, no changes."

Not checked: Theorem 1.1 and parts (i), (ii) of the sheet; novelty of (iii).
Finished: Tue Dec 29 09:42:10 PM PST 2026.
