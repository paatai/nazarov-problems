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

## Constructor B (bc-c29513f1…, `constructor_B.md`, finished 2026-12-08 07:57 PT) — claims under audit
First power lower bound claimed: Lemma 2.1 (cut lemma, s ∈ (0,2), no density assumption); Theorem 4.1 (Light Annulus Lemma for 1 < s < 2, constants depending
only on s); Lemma 6.1, Theorem 6.2, Corollary 6.3 ((P_{a₁}) and (U) for 1 < s < 2); §7 (Λ-nice cut lemmas at s = 2 (logarithm) and s > 2 (filament exponent),
sharp); Proposition 8.1, Theorem 8.2, **Corollary 8.3: for every s > 1, (P′_a) for every a < min{(s−1)/2, 1/s}, and (P_b), (U) with b < (s−1)/(s+3) (s < 2),
b < 1/5 (s = 2), explicit b(s) > 0 (s > 2)**. Exponents stay below s/2 (Question 10.4 itself open); constants astronomical but finite.

## Launched (2026-12-08 07:59 PT)
- Hostile audit B (all of constructor B + literature): bc-29492ae1… → `audit_hostile_B.md`.
- Blind reconstruction B1, level 1 (J1 = cut lemma, J2 = LAL for 1 < s < 2, J3 = growth for all large R, 1 < s < 2): bc-bc39f16d… → `blind_reconstruction_B1.md`.
- Blind reconstruction B2, level 1 (K1 = Λ-nice cut lemmas s ≥ 2, K2 = fixed-exponent dichotomy, K3 = power growth for every s > 1): bc-a8a119e7… →
  `blind_reconstruction_B2.md`.

## Hostile audit B (bc-29492ae1…, `audit_hostile_B.md`), finished 2026-12-08 08:23 PT — recorded by the coordinator
No mathematical gap; **overall VALID WITH FIXES** (cosmetic). VALID: Lemma 1.1 and (1.2), **Lemma 2.1** (a routine maximal-function estimate; the constant can
be improved to order 1/(2−s)), Proposition 3.1, **Theorem 4.1**, Theorem 5.1, Lemma 6.1, **Theorem 6.2, Corollary 6.3**, §7, **Proposition 8.1, Theorem 8.2,
Corollary 8.3**. Fixes: a summary-table row cites a non-existent "Lemma 2.3"; ℓ, κ, T, A each have two meanings; the §8.4 cone remark is vacuous; c₂ in
Theorem 7.5 should be explicit. Numerics: the cut lemma never failed on adversarial measures; the bounds of Props 3.1 and 8.1 held; the s ≥ 2 sharpness examples
behave as claimed. Novelty: the power lower bound is NEW AS FAR AS WE CAN TELL; the question as stated (exponent s/2 + ε) remains open.
Status: hostile B passed; blind B1 (bc-bc39f16d…) and B2 (bc-a8a119e7…) running.

## Blind reconstruction B1, level 1 (bc-bc39f16d…, `blind_reconstruction_B1.md`), finished 2026-12-08 08:24 PT — recorded by the coordinator
J1 (cut lemma, s ∈ (0,2)), J2 (LAL for 1 < s < 2, constants independent of Λ and d; λ ≥ 8 suffices), J3 (growth for all large R, 1 < s < 2; exponent
a₁ = log(1+η₀)/log K ≈ 10⁻⁷ by its own route via first-passage radii and a summed far-field quantity) all **VALID**; nothing changed; µ(ℝ^d) = ∞ follows from J2.
**Coordinator: for 1 < s < 2, Lemma 2.1, Theorem 4.1 and Theorem 6.2 / Corollary 6.3 VERIFIED (hostile B + blind B1)** — the first power lower bound,
µ(B(0,R)) ≥ cR^{a₁} for all large R, for 1 < s < 2. Pending blind B2: §7, §8 (all s > 1, better exponents).

## Blind reconstruction B2, level 1 (bc-a8a119e7…, `blind_reconstruction_B2.md`), finished 2026-12-08 08:33 PT — recorded by the coordinator
All three claims **VALID**, exponents exactly as claimed: K1 (Λ-nice cut lemmas: s = 2 with C = 1153 off a set of measure ≤ L/4, the logarithm attained by a thin
planar sector; s > 2 order sharp by staggered dense clusters; the same argument proves the s < 2 cut lemma without niceness); K2 (dichotomy for every
a < min{(s−1)/2, 1/s}; τ, λ explicit — depending only on (s,a) for s < 2, polynomially in log(Λ/D) for s = 2, λ ≍ (Λ/D)^{(2+a)(s−2)/(1−as)} for s > 2); K3
((a) for every a < a*(s); (b) b = a/(1+s−a): every b < (s−1)/(s+3) for 1 < s < 2, every b < 1/5 for s = 2; for s > 2 the explicit b(s) ≈ 0.025 at s = 2.5,
0.0105 at s = 3; with µ(B(0,1)) ≥ 1, c depends only on (s, b, Λ) for all R > 1).

## Coordinator's verdict on the second pass (08:33 PT)
**VERIFIED (hostile audit B + blind reconstructions B1 and B2): the first power lower bound for nonzero reflectionless measures for R^s, every s ∈ (1, d−1)**
(Corollary 8.3: limsup µ(B(0,R))/R^a > 0 for every a < min{(s−1)/2, 1/s}; µ(B(0,R)) ≥ cR^b for all large R with every b < (s−1)/(s+3) for s < 2, every b < 1/5 at
s = 2, explicit b(s) > 0 for s > 2; uniform version (U)), together with Lemma 2.1 (cut lemma), Theorem 4.1 (Light Annulus Lemma for 1 < s < 2, resolving the
first-pass conjecture LAL in that range), Theorems 5.1, 6.2, Corollary 6.3, §7 (Λ-nice cut lemmas, sharp), Proposition 8.1, Theorem 8.2. Fixes: the cosmetic fixes
of hostile B. Question 10.4 as stated (exponent s/2 + ε) remains open (the method stops at min{(s−1)/2, 1/s}). N055 stays PARTIAL (much stronger). *(Added on 30 December 2026: the answer is yes for all d ≥ 3 and all s ∈ (1, d − 1), integer or not, see `targets/riesz-growth-remaining-orders/AUDIT.md`.)* Paper version 2:
make Corollary 8.3 the headline.

