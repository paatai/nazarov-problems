# AUDIT — reflectionless-growth (P104-Q3 / N055)

## Claims under audit (constructor A, finished 2026-12-08 04:57 PT; `constructor_A.md`)
No power lower bound. Proved (unaudited): Lemma 2.1 (Λ-nice ⇒ uniformly diffuse at infinity; JN2 Lemma 10.1 needs only (10.1)); Lemma 2.2 (µ ≠ 0 ⇒ µ(ℝ^d) = ∞,
folklore); Lemma 3.1 (splitting formula); Proposition 3.2 (matrix virial identity for a cluster isolated by an empty annulus); Theorem 4.1 (isolated clusters are
light: µ(B̄(p,ρ₁)) ≤ c₄Λρ₁^{s+1}/ρ₂); Theorem 5.1 (isolated clusters are nearly (⌊s⌋+1)-flat); Corollary 6.1 (exact stagnation is short); Corollary 6.2 (lacunary
thin-shell supports carry no nonzero reflectionless µ); Proposition 7.1 and Corollaries 7.2, 7.3 (virial inequality with a cut-off; weak / diffuse light-annulus
lemmas); Theorem 8.1 (LAL ⇒ a power lower bound along a sequence) [conditional on LAL]. Failed routes in §9; main gap: the Light Annulus Lemma (LAL).

## Launched (2026-12-08 04:57 PT)
- Hostile audit (all claims + literature): bc-dda2ac3d… → `audit_hostile.md`.
- Blind reconstruction, level 1 (W1 = 2.1–2.2, W2 = 3.1, W3 = 3.2, W4 = 4.1, W5 = 5.1, W6 = 6.1–6.2, W7 = 7.1–7.3, W8 = 8.1; statements in the task message; NOTE §§1–4 only):
  bc-5b7acb35… → `blind_reconstruction.md`.
- Constructor B on LAL (averaged cuts, cluster induction): bc-c29513f1… → `constructor_B.md`.

## Blind reconstruction, level 1 (bc-5b7acb35…, `blind_reconstruction.md`), finished 2026-12-08 05:16 PT — recorded by the coordinator
All eight claims **VALID** with complete own proofs and constants (numerics in `code_blind/` evidence only):
- W1 (Lemmas 2.1–2.2) VALID (JN2 Lemma 10.1 hypotheses checked; self-contained proofs of the identity and of µ(ℝ^d) = ∞; the diffuseness ratio needs
  µ(B(0,R)) > 0). W2 (splitting formula), W3 (matrix virial identity 𝔼 = −2N; signs confirmed numerically) VALID as stated.
- W4 (Thm 4.1) VALID with c₄ = s(s+1)2^{2s+1} exactly. W5 (Thm 5.1) VALID; the smaller constant s(s+1)2^{s+2}(3/2)^{s+1}/(k−s−1) suffices, and a Cauchy–Schwarz
  variant gives a bound quadratic in ρ₁/ρ₂.
- W6 (Cor. 6.1–6.2) VALID ((a) needs the standing hypotheses Λ-nice, reflectionless, s ≥ 1, left implicit). W7 (Prop. 7.1, Cor. 7.2–7.3) VALID (2^{s+4}
  suffices for 2^{s+6}). W8 (Thm 8.1) VALID as an implication from LAL.
No constant had to be enlarged. Status: blind passed.

## Hostile audit (bc-dda2ac3d…, `audit_hostile.md`), finished 2026-12-08 05:19 PT — recorded by the coordinator
No fatal error; **overall VALID WITH FIXES**. VALID: (K1)–(K4), (M1)–(M3), 2.1, 2.2, 3.1, 3.2, 4.1, 6.1, 7.2; identity (7.1) checked exactly on flat lines
(s = 1) and planes (s = 2); 𝔼 = −2N checked on gap configurations. Fixes (all minor): F1 Thm 5.1: write c₅ := c₅(s, ⌊s⌋+2) in the summed flatness bound;
F2 Cor. 6.2: handle b₁ = 0; F3 after (7.2): the "balanced" remark is false (for flat measures X ≍ ρ^sρ₂); F4 after Cor. 7.3: restrict the potential lower
bound to {ρ < |x−p| < 2ρ}; F5 Thm 8.1: under the stated LAL, a₀ ≤ 1/2 < s/2, so the "JN exponent" sentence is vacuous. Strengthening S1 (two lines): for
x ∈ Ω∖B̄(p,ρ), ∫_Ω|x−y|^{1−s}dµ(y) ≤ sΛρ + ρ^{1−s}µ(Ω), so the diffuse-annulus hypothesis of Cor. 7.3 is automatic (K₀ = sΛ/D(p,ρ) + 2 when m_A ≤ µ(B̄(p,ρ)));
hence LAL holds unconditionally with threshold η₀ = 2^{−s}/(9(sΛ/D(p,ρ) + 3)) ≍ D(p,ρ)/Λ (checked by the coordinator; it does not give growth via Thm 8.1).
Novelty: 2.2 KNOWN (JN2); 2.1, 3.1, 7.x routine; Prop. 3.2, Thm 4.1, Thm 5.1 (most original: the B_k trace argument with the rank-k divergence positivity),
Cor. 6.1–6.2 NEW AS FAR AS WE CAN TELL, short derivations from JN2's virial mechanism. Closest: an unrefereed 2026 preprint (arXiv:2609.32179, Thm 1.1: block
version for integer n under finite orthogonal energy and an assumed lower growth bound). No work on Question 10.4 or any lower growth bound found.

## Coordinator's verdict (2026-12-08 05:19 PT)
**VERIFIED (hostile audit + blind reconstruction):** Proposition 3.2 (matrix virial identity for a cluster isolated by an empty annulus), Theorem 4.1 (isolated
clusters are light: µ(B̄(p,ρ₁)) ≤ c₄Λρ₁^{s+1}/ρ₂, c₄ = s(s+1)2^{2s+1}), Theorem 5.1 (with F1: isolated clusters lie near an affine plane of dimension ⌊s⌋+1 up to
relative error O(ρ₁/ρ₂)), Corollary 6.1 (an empty annulus of ratio Γ forces S(p,Γρ) ≥ (Γ/c₄)D(p,ρ)), Corollary 6.2 (with F2: lacunary thin-shell supports carry no
nonzero reflectionless measure), Proposition 7.1 and Corollaries 7.2–7.3 (with F3, F4; S1 as a flagged remark), Theorem 8.1 as an implication from LAL (with F5:
exponent a₀ ≤ 1/2), Lemmas 2.1 (routine), 2.2 (known), 3.1 (routine). No power lower bound: Question 10.4 remains open. **N055 PARTIAL (modest).**

