# AUDIT — target zygmund-union (P005-Q3; problem N132)

Claims (constructor_A.md, unaudited; the question itself is not settled): A1.3 (the weak form for every pair ⇔ the strong form (S));
A2 (Nazarov's local-estimate half transfers: (S) ⇔ Lemma K ⇔ Lemma X, modulo N93 Corollary 3.5′); A3 (Λ inside J translates of one Zygmund set:
bound F_{R,J}(μ(E)) uniform in the shifts; in particular Λ2 ⊂ Λ1 + r uniformly in r); A4, A4′ (anchored unions, including any two lacunary
sequences with ratio ≥ q0 > 1, modulo N93 Theorem 3.6); A5 (fixed E: essential lower bound μ(E) − s(E)); A6, A6-arc ((S) for sets that are unions
of ≤ k arcs or their preimages under t ↦ Dt, uniformly in the spectra); A7.1 ((S) ⇔ Lemma S, a uniform count of singular values of the cross
compression; extremal sets for Λ ⊂ [a, a+N] are unions of ≤ N arcs, so (S) ⇔ k-uniformity in A6). Numerics (|Λ| ≤ 122): no decay found.

## Hostile audit (+ literature)
- Launched 2026-12-06 17:02 PT; finished 17:43 PT (`audit_hostile.md`; numerical checks in `code_audit/`, all pass). **No fatal error.**
  VALID: A0, A1 (incl. A1.3), Proposition A2, A3, A4′, A5, A6, A6-arc, the [proved] bullets of A7.4. VALID WITH FIXES: Corollary A2 (F1: monotone
  dyadic envelopes in Lemmas K/X/S), A4 (F2: the constant of N93 Theorem 3.6 taken uniformly over R′ ≤ R + 2; F3: respecify the 'star blocks'
  example), A7.1 (F4: eigenvalue counts as ranks of spectral projections; δ_R(m) < m − sin(πm)/π). Ledger fixes F5 (C8: the optimal constants 𝒞_k,
  not the proof bounds F_{R,k}) and F6 (C3, C6 'modulo' lists) applied to `NOTE.md` 17:44 PT. Optional: F7, F8 (sharper constants).
- Every cited N93 statement matches the draft, including the 'extra input' of A6 (Ẽ′ = Ẽ ∩ ⋃{white J}, or the whole period when Mτ > 1).
- Novelty: Proposition A2 KNOWN in essence (N93 proof of Theorem 3.6; Nazarov's 1995 preprint 'Main lemma'); A3: mechanism known (N93 §3.5 on the
  line; Kovrijkine, PhD thesis, Caltech 2000, §1.4.3 Lemma 5: consecutive shifts on the circle, constant depending on their number, so Λ1 ∪ (Λ1 + r)
  for fixed r is known), uniformity in the shifts NEW AS FAR AS WE CAN TELL; A4 (anchored unions, two Hadamard sequences for any q0 > 1) NEW AFAWCT
  (only qualitative fixed-E results: Zygmund 1948, Mikheev, Havin–Jöricke, Bonami–Demange); A1.3, A5, A6, A6-arc, A7.1 NEW AFAWCT. No uniform
  Zygmund-type estimate for Sidon sets found. The question ((S)/(W) for general unions) is still open.

## Blind reconstruction (level 1)
- Launched 2026-12-06 17:02 PT (bc-62f7a6d1…, `blind_reconstruction.md`): statements B1 (= A1.3), B2 (= A3), B3 (two lacunary sequences, from A4),
  B4 (= A6), B5 (= A5), B6 (= A7.1 and A7.1(d)), hypotheses and conclusions only.
- Finished 17:32 PT: **all VALID (level 1)**, with independent proofs; numerical sanity checks in `code_blind/` (evidence only).
  B1 VALID (dilated super-lacunary gluing; divisibility by D_j separates same-block from cross-block differences, so R is preserved exactly).
  B2, B3 VALID (bounded clusters — translates, resp. matched near-coincident lacunary pairs; Turán's lemma on each cluster, Hilbert–Schmidt remainder,
  then Nazarov's expansion scheme and the Λ(4) bound for large sets). B4 VALID (reduction to D = 1 by residues mod D; a scale-L matching lemma with Fejér
  smoothing; Nazarov's scheme run inside the class of ≤ k-arc sets). B5 VALID, even σ_ess ⊂ [μ − s, min(1, μ + s)]. B6(a) VALID (⇐ by Nazarov's
  scheme; ⇒ by test functions from the polar decomposition). B6(b) VALID (bathtub principle; the supremum is attained).
- Dependencies flagged: B2, B3, B4 and B6(a)⇐ use N93 Corollary 3.5′ as a black box (hypotheses τ ≤ 1, 0 < μ(Ẽ) < 1, ν > 0, EP^n_loc for every
  t ∈ (0, τ)); B4 also uses its proof (the white set is a union of partition arcs, and the partition size may be chosen freely in [1, 1/(M_0τ)]).
- Coordinator comparison of mechanisms (B4 vs. A6): both proofs use inner sets with at most k arcs (shrink each arc by nt), which avoids the
  circularity the reconstructor describes (the intersection of n + 1 translates can have (n + 1)k arcs, while the codimension must be ≤ n). To keep
  the iterates inside the k-arc class, A6 Step 4 takes E ∪ W and counts runs of white arcs (each arc of E meets at most one run), which works for
  Nazarov's own partition; the blind proof takes W itself and chooses at most k partition arcs. Both use the form of Ẽ′ in the proof of Cor. 3.5′,
  which the hostile audit checks against the draft.

## Verdict (2026-12-06 17:45 PT)
- **VERIFIED (hostile + blind), partial — the question stays open:** (1) the weak form for every pair is equivalent to the strong form (S)
  (A1.3 / B1); (2) C(E, Λ) ≤ F_{R,J}(μ(E)) for Λ inside J translates of one set Γ with R(Γ) ≤ R, uniformly in the shifts; in particular
  Λ1 ∪ Λ2 with Λ2 ⊂ Λ1 + r, uniformly in r (A3 / B2); (3) anchored unions, including any two lacunary sequences with ratio ≥ q0 > 1, with a bound
  depending only on q0 and μ(E) (A4, A4′ / B3); (4) for every union and every E that is a union of ≤ k arcs or its preimage under t ↦ Dt, a
  bound F_{R,k}(μ(E)) uniform in the spectra and in D (A6, A6-arc / B4); (5) for fixed E the essential spectrum of T_E lies in [μ(E) − s(E), 1]
  (the blind reconstruction gives [μ − s, min(1, μ + s)]) (A5 / B5); (6) (S) ⇔ Lemma K ⇔ Lemma X ⇔ Lemma S (a uniform count of large singular
  values of the cross compression), and (S) ⇔ sup_k 𝒞_k(m) < ∞ for every m, since extremal sets for Λ ⊂ [a, a+N] are unions of ≤ N arcs
  (Corollary A2, A7.1 / B6). Fixes F1–F6 to be applied in the paper; attribution as in the novelty bullet.

## Second pass (constructor B, finished 2026-12-09 02:24 PT; `constructor_B.md` v3, md5 5d695f783bac9dbbf7bd5c1b93813338, commit 351b2c48)
Target: Question 9.1 of the final paper (the test case: A Sidon, B = {a + i(a)} with R(B) ≤ 2) and Lemma S; Question 9.1 NOT decided. Claims:
**Lemma D** (Question 9.1 ⇔ the uniform inequality for one Sidon set plus one set with R ≤ 2, c_{9.1}(m) = 1/Φ_{1,2}(m); the R(B) ≤ 1 variant ⇔
two Sidon sets); Lemma T (transference); Lemma B, Corollary B (uniform counts on bounded-rank Bohr sets); block structure; "Missing Lemma A ⇔
Question 9.1"; **Proposition F** (uniform constants C(E, Λ) ≤ Φ_F(k₁, R, μ(E)) for E = {D₁x ∈ F₁} ∩ {D₂x ∈ H}, F₁ a union of k₁ arcs, H arbitrary
measurable, D₁ | D₂ ≥ 2 diam Λ — outside Theorem 1.5); **Proposition C** (computer-assisted: test-case unions contain progressions of at most 9
terms, sharp; c_{9.1}(1/4) ≤ 2.1212·10⁻¹⁵ by a ball-arithmetic certificate); numerics up to 302 frequencies (no growth of the bad subspace).
- Blind reconstruction B, level 2 (bc-02dccbdd…, `blind_reconstruction_B.md`, md5 855c1ad30cc565261e9f7b8eadfe665a), finished 02:43 PT, from
  `blind_statements_B.md`: R1 (Lemma D, by padding with far-away geometrically spaced points), R2 (Proposition F, using only Theorem 1.5 and
  Lemmas 2.2(b), 2.4), R3 (a) (hand proof plus two exhaustive checks) and (b) (ball arithmetic 2.12111·10⁻¹⁵ ± 10⁻³⁵) all proved; its own
  26-element witness gives c_{9.1}(1/4) ≤ 1.389·10⁻¹⁶ (blind-only). None false. Protocol note: it inadvertently saw `NOTE.md` §§4–7 (case split,
  forbidden routes, first-pass ledger and verification; nothing from the second pass) and states it did not use them.
- Hostile audit B (bc-595bb3cf…, `audit_hostile_B.md`, md5 afff67d1273ff497ade7761c6a9a143f), finished 02:55 PT: no fatal or serious issue. Lemma D
  VALID (padding, R(A′) ≤ 1, R(B′) ≤ 2, disjointness, displacements, monotonicity) — so Question 9.1 is the whole (1, 2) case and should not be
  called "the simplest" undecided case; Lemma T, Lemma B, Corollary B, block structure VALID; "Missing Lemma A ⇔ Question 9.1" VALID WITH FIXES
  (cite Theorem 1.7's pair-by-pair proofs; Lemma D not needed); Proposition F VALID (outside Theorem 1.5, elementary); Proposition C VALID (the
  certificate is rigorous, re-certified in exact arithmetic; the witness set is an arc, so it bounds the constant but does not bear on the
  answer); numerics VALID WITH FIXES ("within 1%" fails for four rows).

## Coordinator's verdict, second pass (02:57 PT)
**VERIFIED (hostile audit + blind reconstruction):** **Lemma D** — Question 9.1 is equivalent to the uniform inequality for all unions of one Sidon
set and one set with R ≤ 2 (and its R ≤ 1 variant to unions of two Sidon sets); **Proposition F** — uniform constants for sets
E = {D₁x ∈ F₁} ∩ {D₂x ∈ H} with F₁ a union of k₁ arcs, H arbitrary measurable and D₁ | D₂ ≥ 2 diam Λ (a class outside Theorem 1.5; elementary);
**Proposition C** — test-case unions contain arithmetic progressions of at most 9 terms (sharp), and the best constant of Question 9.1 at
m = ¼ is at most 2.12·10⁻¹⁵ (rigorous certificate; the blind's sharper 1.389·10⁻¹⁶ is blind-only); with Lemma T, Lemma B, Corollary B and the
block structure as tools. NEW AS FAR AS WE CAN TELL (Proposition F elementary). **N132 stays PARTIAL (slightly stronger):** Nazarov's question
remains open. Paper: version 2 of `paper/zygmund-union/`.
