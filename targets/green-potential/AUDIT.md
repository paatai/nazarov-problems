# AUDIT — target green-potential (P011-Q3; problem N006)

Claims (constructor_A.md, unaudited): **answer NO** — boundedness of H: L²(w^{-1}) → L²(v) forces only (8.1). Prop. 1 ((8.1) necessary, sup wv ≤ ‖H‖²);
Prop. 2 (one-weight A₂ pairs satisfy (8.1)–(8.6)); Lemma 4 (separated supports ⇒ H bounded, (8.1), (8.4)); Theorem 3, Cor. 3′, Theorem 3+ (smeared atoms,
also with w, v > 0 a.e.: H bounded while (8.2), (8.3), (8.5) = M ≤ Cw, (8.6) = N ≤ Cv fail, constants ≳ log(1/δ)); Theorems 5, 6 (the
Lacey–Sawyer–Uriarte-Tuero Cantor pair, measure and absolutely continuous versions supported in an arc: H bounded, ‖H_0‖ = ∞, via the 2014 two-weight
characterisation, Duke Math. J. 163 (2014), with the A₂ and testing conditions checked in §6.6); Lemma 7 (bounded weights satisfy (8.4)).
Open: necessity of (8.4) for w, v > 0 a.e. or for doubling weights. Numerics N1–N3 consistent.

## Hostile audit (+ literature)
- Launched 2026-12-06 20:24 PT (bc-ce294dbc…, `audit_hostile.md`); also decides whether NTV's weights may vanish on sets (relevant for (8.4)).
- Finished 21:17 PT (`audit_hostile.md`): **no fatal error** (constructor_A.md v3). VALID: Prop. 1 (KNOWN: Treil's argument in Sarason's 1994
  problem-book note; NTV 2005 §3), Prop. 2 (KNOWN in substance: Petermichl–Wittwer, Michigan Math. J. 50 (2002); independent proof), Lemma 4, Theorem 3,
  Cor. 3′, Lemma 7 (new AFAWCT), Theorem 6, Steps A–D, §6.6 (new AFAWCT). VALID WITH FIXES: Theorem 3+ (write the constant as |Ṽ′| ≥ 1/(48π); state that
  w̃^{-1} and log w̃ are not integrable), Theorem 5 (define boundedness on finitely supported functions; the pair is KNOWN — LSUT 2012 — its failure of
  (8.4) is new). Numerics reproduced, independent Step C check agrees.
- Scope: under NTV's own M_v^{1/2} H M_w^{1/2} (measure) formulation, where weights may vanish (reading R1), N006 is answered NO for every condition,
  (8.4) included. Stricter readings (R2: w, v > 0 a.e.; R3: w^{-1} ∈ L¹; R4: w^{±1}, v^{±1} ∈ L¹; R5: Sarason's outer setting): for (8.2), (8.3), (8.5),
  (8.6) the answer stays NO by Theorem 3+ and the auditor's verified strengthenings S1, S2 (one pair with w ≥ ε > 0, v > 0 a.e., log v ∈ L¹, H bounded on
  trigonometric polynomials) — S1, S2 are auditor-verified only (no blind check); for (8.4) with positive weights the question stays open (obstruction O1:
  isolated atoms cannot work when v^{-1} ∈ L¹; sketch S3, unaudited, might close it). Required fixes: state this scope; correct the literature tags.
- No prior work studies the necessity question; it was open.

## Blind reconstruction (level 1)
- Launched 2026-12-06 20:24 PT (bc-49ce9a35…, `blind_reconstruction.md`): G1 (= Prop. 1), G2 (= Prop. 2), G3 (= Theorem 3 / 3+), G4 (= Theorem 6),
  G5 (= Lemma 7).
- Finished by 22:35 PT: **all VALID (level 1)**. G1 VALID with constant 1 ([H, b_z] is rank one; test with f = k̄_z w). G2 VALID (Hunt–Muckenhoupt–Wheeden and
  G1 give 1 ≤ vw ≤ K; then the Bellman function x − 1/(xy²) and Jensen potentials). G3 VALID via an independent explicit pair with both weights positive a.e.:
  v = |1−t|²/4, w = ∫P_ρ dν + |1+t|²/4; H bounded via (1−t)Hf = H((1−t)f) − 2i f̂(−1); all four conditions fail since ∫m² dr/r = ∞ (for the δ-family the
  lower bounds ≳ log(1/δ) hold; the uniform upper bound of Cor. 3′ was not re-checked). G4 VALID, conditional on the published LSUT verification of A₂ and
  testing on all intervals (LSUT detail only the Cantor intervals): smoothing and gluing their Cantor pair, a test-function bound gives ‖H_0‖² ≳ N. G5 VALID
  with C = π (supersolution W = w + κ(P[w²] − w²)).

## Verdict (22:36 PT)
- **VERIFIED (hostile + blind): N006 answered NO — boundedness of H: L²(w^{-1}) → L²(v) does not imply the conditions of NTV's Theorems 8.2 and 8.3.**
  (1) (8.1) is necessary (Prop. 1 / G1; known: Treil, Sarason 1994); (2) one-weight A₂ pairs satisfy all conditions (Prop. 2 / G2; known in substance,
  Petermichl–Wittwer 2002); (3) (8.2), (8.3), M ≤ Cw, N ≤ Cv are not necessary, even for weights positive a.e. (Theorem 3, 3+ / G3, independent pairs);
  (4) (8.4) is not necessary in NTV's measure formulation (weights may vanish): an absolutely continuous version of the Lacey–Sawyer–Uriarte-Tuero Cantor pair
  has H bounded and ‖H_0‖ = ∞ (Theorem 6 / G4; the testing conditions on all intervals were proved in constructor §6.6 and hostile-checked; the blind
  relied on LSUT's published check for the boundedness, and reconstructed ‖H_0‖ = ∞ independently); (5) bounded weights satisfy (8.4) (Lemma 7 / G5).
- Open: necessity of (8.4) alone for weights positive a.e. (or doubling). The auditor's strengthenings S1, S2 (literal/Sarason settings for (8.2), (8.3),
  (8.5), (8.6)) are auditor-verified only; sketch S3 is unaudited.

## Hostile audit B — constructor B, counterexample in the class (R4) (2026-12-07 02:50 PT)
- Report: `audit_hostile_B.md` (audited `constructor_B.md` md5 785aba1c…, against the final paper main.tex md5 a4c64725…). Every step re-derived
  by hand. `code_B/check_B.py` rerun: identical output. Independent numerics in `code_auditB/` cover the constants, plus a direct evaluation of
  U, W, V and their gradients at 60 cone points for N = 13 and 14. Every inequality holds there, with factors 2–45 to spare.
- Per item: class (R4) **VALID**. Boundedness **VALID WITH FIXES**: F1, wording only — Lemma 1.3(2) should say "for a.e. s", not "for every s". It is
  conditional exactly on the paper's Prop. 7.3, as Theorem D is. ‖H₀‖ ≥ 0.5127 c⋆ √N for N ≥ 13, hence ‖H₀‖ = ∞: **VALID**; it uses only unconditional
  results of the paper, and the inequalities taken from the proof of Lemma 7.4 are quoted exactly. Failure of (8.2), (8.3), (8.5), (8.6) at z_N with ratios ≥ cN:
  **VALID**. S3 is unbounded with the paper's ε_N: **VALID**. No doubling w + u arises from one function added to both weights: **VALID**.
- Overall: **VALID WITH FIXES** (F1 minor; F2 optional, wording on which inputs are conditional). Conditional on Prop. 7.3: Problem 8.3 is answered NO for
  weights positive a.e. and in (R3), (R4), (R5); Problem 8.4 is answered NO in (R4). The doubling versions of both remain open.
- Novelty: **NEW AS FAR AS WE CAN TELL**. Searches covered all works citing NTV 1999 and the main two-weight Hilbert transform papers, plus arXiv
  and the web. No work studies the necessity question. The only known failure of the related pivotal condition (LSUT 2012) uses point masses,
  and for A∞ or doubling pairs the pivotal condition cannot fail.

## Blind reconstruction B, level 1 (bc-d00ab18b…, `blind_reconstruction_B.md`), finished 2026-12-07 03:49 PT — recorded by the coordinator
All four parts **VALID**, with an independent choice of u: on the line u∘Φ = U = min{1, κδ^{5/4}}, κ = 10^{−5}, δ the distance to the Cantor set
and the atoms of the nearest copy in units of 8^{−N} (floored at the smearing scale ε_N). (R4): exponent 1/4 < log 2/log 9 keeps ∫u^{−1} finite;
H bounded with ‖H‖ ≤ (8(𝔑+1)²/π² + 9.35)^{1/2} + 2.75 (local L² bounds, a Hilbert–Schmidt bound, duality for (u,v)); ‖H₀‖ ≥ (c⋆/9)√N for N ≥ 3
(u negligible on the cones); each Green potential in (8.2), (8.3), (8.5), (8.6) ≥ cN above copy N while both weights ≤ 2 there. No missing lemma;
the steps of its own proof most worth checking: separating the copies in the gluing estimate, the transpose −H − 2iP₀ in the duality step, Lemma
2.6(ii) for weights not vanishing off the arc.

## Coordinator's conclusion on constructor B (2026-12-07 03:49 PT)
- **VERIFIED (passed hostile audit and blind reconstruction):** there are weights w̃, ṽ with w̃^{±1}, ṽ^{±1} ∈ L¹ (class (R4), hence (R2), (R3),
  (R5)) such that H: L²(w̃^{−1}) → L²(ṽ) is bounded while ‖H₀‖ = ∞ and (8.2), (8.3), (8.5), (8.6) all fail. This answers Problems 8.3 (for the classes
  (R2)–(R5)) and 8.4 of the final paper negatively; conditional, like Theorem D, on the paper's Prop. 7.3. Novelty: new as far as we can tell.
- Open: doubling weights (no perturbation w + u of the pair of Theorem D can be doubling with H bounded — hostile-checked side claim).
- Paper: a second version of `paper/green-potential/` (v2) will add this result and must be re-audited.

