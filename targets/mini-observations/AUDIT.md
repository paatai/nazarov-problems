# AUDIT — target mini-observations (O1, O2, O4, O5)

## Blind reconstruction (level 1)
- Agent: fresh subagent, 2026-12-06 01:55 PT. File: `blind_reconstruction.md`.
- O1 (P077-Q2, one-sided bump insufficient): **VALID** — independently found the same tail example (w = 1_[0,1], v = max{1, x, 1−x} ~ 1+|x|);
  normalized bilinear form grows like √(log N). Minor fixes: the "normalized Φ" remark needs a constant for general Φ; the "localized"
  version is the same tail example rescaled/truncated (does not rule out tails).
- O2 (P026-Q1): **VALID for the literal claim** (½log(4x(1−x)) violates |E|^c for every δ > 0; ratio → 2^{c−1}). BUT the note's
  "constants only" framing and the claimed openness of the corrected form κ(c)|E|^c are **INVALID**: the family α log|z| + (1−α) log|z−2|
  + const gives ratio ≤ 4^c (2α)^{1−c} → 0 (numerically 0.027 at c = 1/2, α = 1e-3). New claim O2′: no bound of the form κ(c)|E|^c holds.
- O4 (P089-Q1 endpoint p = n/(n−2) for balls): **VALID** (inequality (1) of the source, ||M_0 f||_p ≥ A||f||_p with A > 1; a truncated
  Newtonian potential gives ratio 1 + O(1/log R)).
- O5 (W001-Q3 literal question false): **VALID** (same 2-adic construction with outer functions).

## Hostile audit
- Agent: fresh subagent, 2026-12-06 01:55 PT. File: `audit_hostile.md`.
- O1: **VALID WITH FIXES** — genuine counterexample to the question as literally posed (also a stronger single pair supported in [0,1]
  with v ≤ 1); folklore-level; the intended question (P087's two-condition separated bump conjecture) untouched. Fixes: explicit constant,
  explicit gluing condition, qualified weak-type remark.
- O2: **VALID WITH FIXES** — |E|^c fails, numbers check; and the corrected form κ(c)|E|^c is FALSE: κ(c) = 0 for every c ∈ (0,1), proved
  with masses m at 0 and 1−m at 2 — the same construction found independently (blind Phase 1) by the blind reconstructor (O2′).
- O4: **VALID**, apparently new; the endpoint lies outside the range the source asks about (complements the question).
- O5: **VALID** for Bohr almost periodicity; a variant also works for Besicovitch/Weyl almost periodicity.

## Conclusion
Hostile + blind both VALID ⇒ **verified (passed hostile audit and blind reconstruction)**, 2026-12-06 02:50 PT, for O1 (literal
question of P077-Q2: one-sided bump insufficient; folklore-level), O2′ (P026-Q1: no bound κ(c)|E|^c with κ(c) > 0 — the "ideal" bound fails
even up to constants; the question with exponent c+ε remains open), O4 (P089-Q1 endpoint p = n/(n−2) fails for balls; outside the
asked range), O5 (W001-Q3 literal question false; natural bounded version open).

## Second pass on N146 (constructor B, finished 2026-12-08 12:27 PT; `constructor_B_N146.md`, md5 fef0241414e686463e7ad710a45f501e, commit d81ee89)
Claims: Theorem 1 (for c ∈ (0,1), ε ∈ (0,1−c), δ_0 > 0 there is s_0 with |{u ≤ −cδ}| ≥ |E|^{c+ε} whenever δ ≥ δ_0 and 0 < |E| ≤ s_0; u = U^μ + C,
μ ≥ 0 compactly supported, μ(ℂ) ≤ 1, u ≤ 0 on [0,1], E = {u ≤ −δ}) via the BNS spreading and comparison lemmas with degree-free constants,
equal-mass atomisation and the principle of descent; Corollary 5.2; Theorem 2 (s_0 must depend on δ_0); Theorem 3 (the log-corrected bound
κ(c)|E|^c(log(e/|E|))^{c−1} is false: endpoint atom plus balayage).
- Hostile audit (bc-23db5b24…, `audit_hostile_N146.md`, md5 fb080644…), finished 12:59 PT: overall VALID WITH FIXES, no mathematical gap. VALID:
  §2, Lemmas 3.1–3.5 (no degree dependence; the cited BNS statements, pp. 46, 50, 57, are what BNS prove), Lemmas 4.1–4.5, Theorem 1 (every
  inclusion between sublevel sets points the right way), Corollary 5.2, Theorem 2, Fact E. VALID WITH FIXES: Theorem 3 (attribution: the measure is
  the extremal measure of Lorentz's incomplete polynomials, Mhaskar–Saff 1985, Saff–Varga 1979). Further fixes: cite Erdélyi–Li–Saff (1994) and
  Brudnyi (1999) as related work; reword "answers the question as posed"; add the null set where u or u_n is −∞ to the exceptional set B_n.
  Novelty: Theorem 1 NEW AS FAR AS WE CAN TELL (BNS only conjectured it); Lemmas 3.3–3.5 known (BNS); Theorem 2 new but elementary; the use of the
  incomplete-polynomial measure to refute the log-corrected bound new as far as we can tell.
- Blind reconstruction, level 1 (bc-01b35876…, `blind_reconstruction_N146.md`, md5 757b4e98…), finished 13:03 PT: H1 (= Theorem 1), H2 (= Theorem 2),
  H3 (= Theorem 3) all **VALID**, by a different route for H1 (no atomisation: Bernstein–Walsh u ≤ 2√dist(z,[0,1]), a two-constants comparison with
  the equilibrium measure of a compact K ⊂ E, an 8-adic stopping time). That route gives the stronger **Theorem S**: |{u ≤ −cδ}| ≥ κ_2|E|^c
  (log(1/|E|))^{−2(1−c)} for δ ≥ δ_0, 0 < |E| ≤ e^{−2}, κ_2 = 4^{−c}e^{−2/δ_0}/32; with the H3 example this gives the sharp order
  |E|^c(log(e/|E|))^{−2(1−c)} at fixed δ. Theorem S has one proof only.

## Coordinator's verdict on N146, second pass (2026-12-08 13:04 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem 1 (the |E|^{c+ε} bound; new as far as we can tell), Theorem 2 (s_0 must depend on δ_0),
Theorem 3 (the log-corrected bound κ(c)|E|^c(log(e/|E|))^{c−1} fails), with the fixes above. **N146 SOLVED** in the form recorded (the exponent c + ε
version, left open by the first pass, is proved; with the first pass, the exponent c is optimal and the ideal bound κ(c)|E|^c fails).
**One proof only:** Theorem S (the sharp lower bound κ_2|E|^c(log(1/|E|))^{−2(1−c)}, which with Theorem 3 would determine the sharp order). Launched:
hostile audit of Theorem S and an independent level-1 blind reconstruction of it.
- Theorem S, hostile audit (bc-0d15d540…, `audit_hostile_N146_S.md`, md5 1b0c4b64…), finished 2026-12-08 13:27 PT: Lemma 1.2 and Theorem S VALID (every
  inequality, constant and quantifier checked); the sharpness claim VALID WITH FIXES (at every fixed δ the endpoint example gives |F|/φ(|E|) →
  (2δ/e)^{2(1−c)}; write out the general-δ computation or cite constructor B's Theorem 3(b); one sentence on continuity of m ↦ |E_m|; the upper constant
  depends on δ; Ransford citation to be checked). Novelty: new as far as we can tell (the method is classical). The auditor sketches a uniform-in-δ
  Theorem S′ (unaudited). Independent blind reconstruction of Theorem S (bc-b90e80c8…) pending.
- Theorem S, independent blind reconstruction, level 1 (bc-b90e80c8…, `blind_reconstruction_N146_S.md`, md5 1038478e…), finished 13:42 PT: S1 (the
  lower bound κ|E|^c(log(1/|E|))^{−2(1−c)} for δ ≥ δ_0, |E| ≤ s_0) and S2 (sharpness at every fixed δ) both **VALID**, by a different method (at scale
  D ≍ (δ/L)², u = a − N with a the circle mean, 1/D-Lipschitz and ≤ 2√D by Bernstein–Walsh, and N ≥ 0 controlled by a Cartan-type estimate; a dyadic
  stopping time), with explicit constants κ = (1−c)e^{−(1−c)/2}τ_0^{2(1−c)}/(32e(3−2c)), τ_0 = min{(1−c)δ_0/8, ½}; S2 via u_m = g_{Ω_m}(·,∞) − m g_{Ω_m}(·,0),
  Ω_m = ℂ̂∖[m²,1], with ratio → (4e^{−2}δ²)^{1−c}, so κ ≍ δ_0^{2(1−c)} is sharp.

## Coordinator's verdict on Theorem S (2026-12-08 13:43 PT)
**VERIFIED (hostile audit + independent blind reconstruction):** Theorem S and its sharpness. For fixed c ∈ (0,1) and δ ≥ δ_0 > 0, the minimal length
of {u ≤ −cδ} over admissible u with |{u ≤ −δ}| = |E| small is of exact order |E|^c (log(1/|E|))^{−2(1−c)} (lower constant depending on c and δ_0, upper
on c and δ). **N146 SOLVED with the sharp order** (beyond the |E|^{c+ε} bound). Fixes for the paper: the general-δ computation (or a citation of
constructor B's Theorem 3(b)), continuity of m ↦ |E_m|, the δ-dependence of the upper constant, the Ransford citation. The uniform-in-δ Theorem S′
sketched by the hostile auditor is not verified. Next: a paper on N146 (standalone).

## Second pass on N231 = W001-Q3 (constructor B, finished 2026-12-08 13:45 PT; `constructor_B_N231.md`, md5 14301ecfeafd2060e3cb99452caf3fb3, commit 80a14858)
Claims: Theorem A (the natural uniformly bounded, two-sided, Bohr version of W001-Q3 has a positive answer; key ingredient: the measure
ρ_ζ = Σ_λ a_λ(ζ)² δ_λ built from squares of the Bohr coefficients depends analytically on ζ, and a fibrewise F. and M. Riesz theorem on 𝕋² forbids
moving atoms), Theorem A′ and Remark 6.1 (sharp size condition ∫ log⁺ sup_k |f_k*| dm < ∞), Theorem B (re-tuned O5 construction), Theorem C,
Lemma 7.2 and Corollary C (bounded Weyl and Besicovitch versions, k ∈ ℤ and k ≥ 0, without analyticity), Proposition 3.3, Theorem 1.
- Hostile audit (bc-61f8c386…, `audit_hostile_N231.md`, md5 2fc03fed…), finished 14:20 PT: overall **VALID WITH FIXES**, no gap. VALID WITH FIXES:
  Lemma 3.2 (the cited disintegration theorem gives τ-measurable, not Borel, conditional measures; the proof works either way), Theorem A (the cited
  Besicovitch chapter covers ℝ, not ℤ; the auditor gives a self-contained replacement for part (c)). VALID: 2.1–2.4, Lemmas 3.1, 7.1, 7.2,
  Proposition 3.3, Theorems 1, A′, B, C, Corollary C, Remarks 5.1, 6.1, 8.1–8.4; other fixes wording only. Novelty: KNOWN Lemmas 2.1, 2.3, 2.4, 3.1,
  7.1, Corollary 2.2 (Bohr's convolution theorem), Lemma 3.2 (de Leeuw–Glicksberg 1963 Thm 3.1; Forelli 1967); NEW AS FAR AS WE CAN TELL
  Proposition 3.3, Theorems 1, A, A′, B, C (C probably folklore), Lemma 7.2, Corollary C. Numerics reproduce byte-identically. Recommendation:
  after the blind reconstruction, N231 → progress full, result solved (literature status STILL OPEN); the mini-observations paper's abstract item (4)
  and "Scope and novelty" need correcting (its claim that the bounded Weyl/Besicovitch versions are open is contradicted by Corollary C).
- Blind reconstruction, level 1 (bc-2e8d7228…, `blind_reconstruction_N231.md`, md5 332eecd8…), finished 14:51 PT: H1, H2, H3 all **VALID** with
  complete independent proofs. H1 (natural bounded Bohr version): correlate the boundary sequences at two independent points ζ, ξ,
  M_k(a^ζ_k a^ξ_{h−k}) = Σ_λ a(ζ,λ)a(ξ,λ)e^{ihλ}; for almost every pair only a fixed countable Λ₀ survives; analyticity (f_k f_{h−k} ∈ H^∞) restricts to
  the diagonal, giving Σ_{λ∉Λ₀} a(ζ,λ)² e^{ihλ} = 0, so almost every boundary spectrum lies in Λ₀; averaging in a separable space finishes. H2 (size
  condition): divide by the outer function with modulus max(1, sup_k|f_k*|) — needs f_k ∈ H^∞ or N⁺ (fails in the Nevanlinna class); sharpness by the
  2-adic construction with very short arcs. H3 (bounded Weyl/Besicovitch versions): bounded averages stay almost periodic (a double-integral distance
  computation); k ∈ ℕ₀ needs an extension lemma; no analyticity.

## Coordinator's verdict on N231, second pass (14:52 PT)
**VERIFIED (hostile audit + blind reconstruction):** Theorem A (if f_k ∈ A(𝔻), k ∈ ℤ, sup_k‖f_k‖_∞ < ∞ and (f_k(ζ))_k is Bohr almost periodic for every
ζ ∈ 𝕋, then (f_k(0))_k is Bohr almost periodic), Theorem A′ with Remark 6.1 (the bound can be weakened to ∫ log⁺ sup_k|f_k*| dm < ∞, which is sharp on
the Orlicz scale), Theorem B, Theorem C with Corollary C (bounded Weyl and Besicovitch versions, k ∈ ℤ and k ≥ 0, without analyticity),
Proposition 3.3, Theorem 1, with the hostile audit's fixes (τ-measurable conditional measures in Lemma 3.2; a self-contained replacement for part (c)
of Theorem A on ℤ; wording). NEW AS FAR AS WE CAN TELL (Corollary 2.2, Lemmas 2.1, 2.3, 2.4, 3.1, 3.2, 7.1 known). With the first pass (the literal
question is false), **N231 SOLVED** in the repository (literature status STILL OPEN). The mini-observations paper (final) calls the natural version and
the bounded Weyl/Besicovitch versions open (abstract item (4), "Scope and novelty"); it needs a correction pointing to the new standalone paper.

## Note (16:31 PT, 22 December 2026): what the blind reconstruction of N231 covers; the answer to N018 was in print

**N231.** The verdict of 8 December, 14:52 PT, names both checks for every statement of the second pass. This is too much. Three additions are not in `blind_reconstruction_N231.md`:
- Proposition 3.3 (analytic families of discrete measures have no moving atoms);
- Theorem A (a) and (b): almost periodicity of k ↦ f_k* with values in L^p(𝕋), 1 ≤ p < ∞, and of k ↦ f_k uniformly on every disc |z| ≤ r < 1;
- the last statement of Theorem B: with φ_l(0) = 2^l the sequence at the centre is not even Besicovitch almost periodic.

They have passed the hostile audit (`audit_hostile_N231.md`), and the reader of `catalog/recheck/forward_audit_20.md` derived all three again. The answer to N231 does not depend on them: Theorem 1, Theorem A (c), Theorem A′, the first statement of Theorem B, and Theorem C with Corollary C are in the blind reconstruction with complete proofs, which use none of the three. The sheet says this since 22 December.

**N018 (O1).** The negative answer to the literal question was in print before the question was asked: D. Cruz-Uribe, C. Pérez, Math. Res. Lett. 6 (1999), 417–427, Section 4 (an example of Muckenhoupt). For u(x) = 1/(x log x log log x) on [e^e, ∞) the Hilbert transform is not bounded from L²(M_{L log L}u) to L²(u); by duality this is the question with w = u and v = 1/M_{L log L}u, for every Young function Φ. So O1 is not a new result, only a simpler second example. The two checks above concern its proof and remain valid. N018 is recorded as solved in the literature since 16:25 PT, 22 December 2026. Found in `catalog/recheck/forward_audit_13.md`.
