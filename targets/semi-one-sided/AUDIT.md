# AUDIT — semi-one-sided (N134, P005-Q5)

## Constructor A (bc-8b7fe35c…, `constructor_A.md`, finished 2026-12-07 22:07 PT) — claims under audit
Q5 open. Claimed: Proposition 2.1 (any admissible C > π; Gaussian); Proposition 2.3 (Lemma 2.5 sharp for n = 1); Theorem A and Corollaries A.1–A.2 (log-free
when the far part of f̂ on ℝ_− is controlled by its actual L² tail; decreasing pointwise majorants; C > 48 log 2); Corollary B.1 (Theorem 2.4 with 64 + ε);
Theorem D, Corollaries D.1 (log log when Σ ⊂ [−b(ab)^K, 0)) and D.2 (boundedly many dyadic scales: log-free); Proposition 6.3 ((L*) ⇒ Q5); Lemma 2.5 with an
extra 1/n! false in general. Missing lemma (L*) open (first open case: lacunary head N − 2^j; numerics for n ≤ 9 find no violation).

## Launched (2026-12-07 22:07 PT)
- Hostile audit (every claim + literature): bc-60400643… → `audit_hostile.md`.
- Blind reconstruction, level 1 (`blind_statements.md`: P1 = Prop. 2.1, P2 = Thm A + Cor. A.1, P3 = Cor. B.1, P4 = Cor. D.1, P5 = Prop. 6.3): bc-787862ed… →
  `blind_reconstruction.md`.

## Hostile audit (bc-60400643…, `audit_hostile.md`), finished 2026-12-07 22:52 PT — recorded by the coordinator
No fatal error; every audited claim VALID or VALID WITH FIXES; nine minor, fully specified fixes. The only change of a statement: (L*) is false as written for
n = 0 (h ≡ 1 gives |c_N| = 1 > ρ^ϑ) — state it for n ≥ 1 (Proposition 3.0 covers the case without far points); nothing downstream changes. Constants, limits
and N93 quotes check out; the Proposition 6.2 / Theorem D / Corollaries D.1–D.2 bookkeeping holds (C₀ > 1600 safe; 1561.6 suffices). Other fixes: Lemma
4.0(ii)'s identity is for log(μ_N/2); Propositions 3.0, 4.2, 5.2 and Theorem D for every δ at or above the defining quantity; the 1/n! claim's limit needs the
factor C^{N−1}; wording. Numerics reproduce to 6 digits; dense heads force A > π in (L*_A). Auditor's own unverified sketch (NOT claimed): a half-plane
Jensen argument would give Theorem A and Corollaries A.1–A.2 for every C > π².
Literature: no earlier statement of Theorem A, Corollary A.1, the 64 of Corollary B.1, Theorems C, D or Corollaries D.1–D.2; pointwise one-sided analogues are
classical (Morgan, Dzhrbashyan, Demange), so Theorem A is new as stated but of low novelty; the genuinely new part is Lemma 5.1 onward.
Status: hostile passed; blind reconstruction (bc-787862ed…) running.

## Blind reconstruction, level 1 (bc-787862ed…, `blind_reconstruction.md`), finished 2026-12-07 22:55 PT — recorded by the coordinator
Own proofs, complete. P1 VALID (Gaussian with a = 2b: e^{πab}(α + β) ≤ 3/(4πb) → 0); P2 VALID (Σ = [−Λ, 0): the terms to remove form a block right below the
target; Lemma A removes them at cost r^{−M}; every C > 32 works); P3 VALID (Nazarov's Lemma 2.5 applied to the geometric mean directly: every C > 16);
P4 VALID (a new multi-scale Lemma M, cost (CS)^n with S = O(log ab) scales: every C₀ > 16); P5 VALID ((L*) in place of Lemma 2.5 gives Q5 with any
constant above 8 log C/ϑ). Lemma M and the improved constants have NOT had a hostile audit.

## Coordinator's verdict (2026-12-07 22:55 PT)
**VERIFIED (passed hostile audit and blind reconstruction), with the constructor's constants:** Proposition 2.1 (C > π necessary); Theorem A and Corollaries
A.1–A.2 (C > 48 log 2; low novelty); Corollary B.1 (64 + ε); Theorem D and Corollaries D.1–D.2 (log log; boundedly many scales log-free) — new as far as we can
tell; Proposition 6.3 ((L*) ⇒ Q5, with (L*) stated for n ≥ 1). **N134 = PARTIAL in repo.** The blind's better constants (C > 32, 16, C₀ > 16) are not
double-verified: they may appear in the paper only with complete proofs, flagged for the paper audits. The auditor's π² sketch is not claimed.

## Constructor B (bc-b8d0c192…, `constructor_B.md`, finished 2026-12-08 01:52 PT) — claims under audit
Theorem 1: (L*) for EVERY head (lacunary N − 2^j included) when F contains a comb A_{M,α} = {cos 2π(Ms − α) > 0} (M = 1: any arc of length ½):
|B(0)| ≤ √2·51200^n ρ^{1/32}, independent of M (explicit entire weight exp(−(μ/8)(1 + e^{−2πiα}z^M)²); Euler stages costing O(λ/T₀) in total; one Cauchy
step for near terms). Corollary 4.3: arcs of any length ℓ (m = ⌈6/ℓ²⌉). Theorem 2: Q5 log-free when the concentration sets are unions of ≤ q intervals
(C > 1.11·10⁴ for q = 1; C > 7.4·10⁶ q⁶). Corollary 5.2: a radially decreasing majorant of |f| suffices (mirror of the verified Corollary A.1). Proposition 6.1:
continuous weights give nothing when 𝕋 ∖ F has dense interior. Remark 5.3: q = 1 may follow classically (Paley–Wiener + Remez) [open]. Open: heads over many
scales with F not thick by arcs at any scale.

## Launched (2026-12-08 01:52 PT)
- Hostile audit B (every claim + literature): bc-ba051e7d… → `audit_hostile_B.md`.
- Blind reconstruction B, level 1 (`blind_statements_B.md`: S1 = Thm 1, S2 = Cor 4.3, S3 = Thm 2, S4 = Cor 5.2, S5 = Prop 6.1): bc-3783e331… →
  `blind_reconstruction_B.md`.

## Blind reconstruction B, level 1 (bc-3783e331…, `blind_reconstruction_B.md`), finished 2026-12-08 02:25 PT — recorded by the coordinator
All five claims VALID with own proofs and much stronger constants: S1 (residue classes mod M turn the comb into a half circle: |B(0)| ≤ √2(2e)^n ρ^{1/4}, every
M, every head); S2 (averaging over ≤ 2^n small rotations removes the head at cost (e/ℓ)^n, no logarithm per term: |B(0)| ≤ √2(e/ℓ)^n ρ^{ℓ/2}); S3 (the reduction
needs (L*) only for F ⊃ 𝕋 ∖ π(ωE); for q intervals such F contains an arc of length ≥ 1/(2q); every C > 128q log(2eq)); S4 (= S3 with q = 1; ALSO by a
classical route — Paley–Wiener plus the two-constants theorem averaged over a circle — for every C > 22.3, so S4 is classical in substance); S5 VALID but
elementary (continuous weights only; says nothing about (L*) itself). Q5 for general sets remains open.
Status: blind B passed; hostile audit B (bc-ba051e7d…) running.

