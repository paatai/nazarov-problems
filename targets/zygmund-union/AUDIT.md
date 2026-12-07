# AUDIT — target zygmund-union (P005-Q3; problem N132)

Claims (constructor_A.md, unaudited; the question itself is not settled): A1.3 (the weak form for every pair ⇔ the strong form (S));
A2 (Nazarov's local-estimate half transfers: (S) ⇔ Lemma K ⇔ Lemma X, modulo N93 Corollary 3.5′); A3 (Λ inside J translates of one Zygmund set:
bound F_{R,J}(μ(E)) uniform in the shifts; in particular Λ2 ⊂ Λ1 + r uniformly in r); A4, A4′ (anchored unions, including any two lacunary
sequences with ratio ≥ q0 > 1, modulo N93 Theorem 3.6); A5 (fixed E: essential lower bound μ(E) − s(E)); A6, A6-arc ((S) for sets that are unions
of ≤ k arcs or their preimages under t ↦ Dt, uniformly in the spectra); A7.1 ((S) ⇔ Lemma S, a uniform count of singular values of the cross
compression; extremal sets for Λ ⊂ [a, a+N] are unions of ≤ N arcs, so (S) ⇔ k-uniformity in A6). Numerics (|Λ| ≤ 122): no decay found.

## Hostile audit (+ literature)
- Launched 2026-12-06 17:02 PT (bc-3c7db059…, `audit_hostile.md`). Pending.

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
