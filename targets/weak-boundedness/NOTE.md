# NOTE — target `weak-boundedness` (problem N036, catalogue P030-Q2)

Status: locked note, version 1.1 (2026-12-07). Maintained by the coordinator; first version by note-writer A. Version 1.1
(note-writer A): two factual corrections (§4 item 3, §5 last bullet) and the ledger now records constructor A's claims,
not yet checked by the checker (rows 5c, 5d' upgraded after constructor A's §5 was rewritten with diagonal layers).

## 1. Source (verbatim, exact location)
F. Nazarov, S. Treil, A. Volberg, *The Tb-theorem on non-homogeneous spaces*, Acta Math. 190 (2003), no. 2, 151–239,
DOI 10.1007/BF02392690 (no arXiv version). Text used: `data/pdf/P030.txt` (journal OCR). §0.3.3 "A priori boundedness",
last paragraphs, pp. 166–167 (journal pages):

> There are several possible definitions of weak boundedness for the regularized operators T_ε (or T_{r,ε}). The simplest is to
> call the operator T weakly bounded if there exist A ≥ 1, C < ∞ such that |⟨Tχ_Q, χ_Q⟩| ≤ Cμ(AQ) for any cube Q. Another
> possibility is to consider the cube Q' := aQ (for some fixed a > 1) and require that
> |⟨Tχ_{Q'}, χ_Q⟩| ≤ Cμ(AQ), |⟨Tχ_Q, χ_{Q'}⟩| ≤ Cμ(AQ'). One can also replace cubes by balls, to obtain two more definitions.
> None of the four definitions above follows from any other (at least formally, we have not constructed any counterexamples), but
> any one of the definitions works if we assume a priori boundedness on compactly supported functions.

Related places: §0.1, p. 155 ("Being weakly bounded in the simplest case means ... |⟨Tχ_Q,χ_Q⟩| ≤ Cμ(AQ) for any cube Q.
There are alternative definitions (not equivalent) that would also work."); §0.3.1 (ii), p. 163 (Lipschitz cut-offs a^ε_Q);
§0.3.2, (0.3), p. 164 and §11.1, (11.1), p. 225 (smooth radial cut-offs a_B on balls); §9, (9.1), p. 206 (stronger condition
|⟨Tb₁χ_Q, b₂χ_R⟩| ≤ Cμ(Q)^{1/2}μ(R)^{1/2} for close cubes of comparable size); §10.1 (parallelepipeds); §10.2 (cubes, A>1);
§10.4, p. 225 (|⟨Tb₁χ_{λQ}, b₂χ_Q⟩| ≤ Cμ(AQ), A ≥ λ > 1).

## 2. Precise statement (interpretation fixed here)
* N ≥ 1, 0 < d ≤ N (for d > N only μ = 0 satisfies the growth bound). μ is a positive locally finite Borel measure on ℝ^N with
  μ(B(x,r)) ≤ r^d for all x, r.
* K : {(x,y) ∈ ℝ^N×ℝ^N : x ≠ y} → ℂ with |K(x,y)| ≤ C_K|x−y|^{−d} and, for some α ∈ (0,1],
  |K(x,y)−K(x',y)| + |K(y,x)−K(y,x')| ≤ C_K|x−x'|^α|x−y|^{−d−α} whenever |x−x'| ≤ ½|x−y|.
  (All our kernels will in fact be C^∞ off the diagonal with |∂^β K| ≲ |x−y|^{−d−|β|}.)
* T_ε f(x) = ∫_{|x−y|>ε} K(x,y) f(y) dμ(y); for bounded sets E, F the pairing
  ⟨T_εχ_E, χ_F⟩ = ∫_F ∫_E 1_{|x−y|>ε} K(x,y) dμ(y) dμ(x) is absolutely convergent.
* Cubes: axis-parallel closed cubes Q = c + [−ℓ/2, ℓ/2]^N; λQ is the concentric dilate. Balls: closed balls B(c,r), λB = B(c,λr).
  (Ambiguities: open/half-open versions, rotated cubes. Constructions should be checked to be insensitive to these choices.)
* Fix a > 1. The four conditions (all quantifiers: ∃A ≥ 1, C < ∞ such that ∀ε > 0 and ∀ cube Q / ball B):
  - (W1) |⟨T_εχ_Q, χ_Q⟩| ≤ Cμ(AQ).
  - (W2)_a |⟨T_εχ_{aQ}, χ_Q⟩| ≤ Cμ(AQ) and |⟨T_εχ_Q, χ_{aQ}⟩| ≤ Cμ(A·aQ).
  - (W3) |⟨T_εχ_B, χ_B⟩| ≤ Cμ(AB).
  - (W4)_a the same as (W2)_a with balls.
* Meaning of the constants: a is a fixed dilation (the "neighbour" set Q' = aQ); A is a free enlargement of the right-hand side
  (needed because μ is non-doubling); C is free. Since A is existential, the two halves of (W2) may be stated with the same A
  (replace A by Aa). Two-sided truncations T_{r,ε} give equivalent conditions (difference of two one-sided ones).
* **Problem.** For each ordered pair (i, j), i ≠ j, decide whether (Wi) ⇒ (Wj) for all N, d, μ, K as above (and, refined,
  for which (N, d)); give counterexamples (explicit μ, K with all CZ bounds verified) where it fails.

## 3. Known results
* NTV 2003: with T1, T*1 ∈ BMO (resp. Tb₁, T*b₂ ∈ BMO, weakly accretive b's), *each* of the four conditions (for the truncations,
  uniformly) gives uniform L²(μ)-boundedness of T_ε (quoted remark p. 167; proofs §§9–10, with §10.2 for cubes with A > 1 and
  §10.4 for the λQ-version). Conversely uniform boundedness trivially gives all four conditions (|⟨T_εχ_E,χ_F⟩| ≤ ‖T_ε‖μ(E)^{1/2}μ(F)^{1/2}).
  Hence, under the BMO hypotheses on T1, T*1, all four conditions are equivalent; any counterexample must have
  T_ε1 or T_ε*1 unbounded in BMO (T not bounded).
* Antisymmetric kernels: ⟨T_εχ_E, χ_E⟩ = 0 for every bounded E (Fubini), so (W1) and (W3) hold trivially (cf. p. 163, p. 225).
* No later work comparing the four conditions was found by the openness check (catalogue, 2026-12-06): OpenAlex citing works
  (368, keyword filter) and full-text "weak boundedness property" (first 100 of 189 hits). Assessment there: low interest,
  possibly folklore, low confidence in openness.

## 4. Case split / sub-questions
1. Trivial facts: reflexive implications; T_ε vs T_{r,ε}; normalisation of A.
2. Structure: (W1), (W3) see only the symmetric part K_s of K; (W2), (W4) see K_s through Φ(E) := ⟨T_εχ_E,χ_E⟩ and the
   boundary cross terms S(aQ\Q, Q), and the antisymmetric part K_a through A(aQ\Q, Q) only.
3. Low-dimensional / large-d positive results: N = 1 (cubes = balls; adjacent interactions bounded): all four equivalent;
   d > N−1 (boundary layers carry little interaction): (W1)⇔(W2) and (W3)⇔(W4); cubes vs balls is a separate question there.
4. Counterexamples needed for d ≤ N−1 (model case N = 2, d = 1). Four target examples cover all 12 non-trivial pairs:
   (E1) W1∧W3∧¬W2∧¬W4; (E2) W2∧W4∧¬W1∧¬W3; (E3) W1∧W2∧¬W3∧¬W4; (E4) W3∧W4∧¬W1∧¬W2. E2 is needed exactly for (W2)⇏(W1)
   and (W4)⇏(W3) (and may be split into a cube example and a ball example).

## 5. Forbidden / false routes
* Any example with T_ε uniformly bounded, or with T_ε1, T_ε*1 uniformly in BMO, satisfies all four conditions (NTV) — useless.
* Doubling (or "small boundary") measures, and N = 1: boundary interactions are O(μ), conditions collapse.
* Smoothness tie: for |x−y| ≫ |x−x'|+|y−y'|, K(x,y) ≈ K(x',y'); so interactions of two close parallel pieces at scales much
  larger than their distance equal self-interactions up to O(μ). Kernels "distinguishing" close parallel sheets are impossible.
* Antisymmetric smooth kernels give bounded interactions between two close parallel segments over the *same* interval
  (smoothness tie plus antisymmetry on a line). They do not for fragmented segments: constructor A's E1 exploits exactly this.
* With *symmetric* kernels and the multiplier heuristic B(f,f') ≈ ∫ff'L, a density on one layer can never make
  B(f_in,f_in) large while B(f_in+f_out, f_in) stays bounded; separating (W1) from (W2) needs paraproduct structure
  (constructor A §6).

## 6. Claims ledger
| # | Claim | Tag | Where |
|---|-------|-----|-------|
| 1 | (W_i) for T_ε (all ε) ⇔ (W_i) for T_{r,ε} (all 0<ε<r); A may be taken equal in both halves of (W2),(W4) | [proved] (constructor A, unchecked) | constructor_A §1 F1 |
| 2 | Antisymmetric K ⇒ (W1),(W3) hold with C = 0 | [proved] (constructor A, unchecked) | constructor_A §1 F2 |
| 3 | N = 1: (W1)⇔(W2)⇔(W3)⇔(W4) for every μ, K | [proved] (constructor A, unchecked) | constructor_A §2 P3 |
| 4 | d > N−1: (W1)⇔(W2)_a and (W3)⇔(W4)_a for every a > 1 | [proved] (constructor A, unchecked) | constructor_A §2 P2 |
| 4' | d > N−1: (W1) vs (W3) | open | constructor_A §8 |
| 5a | (E1) in ℝ², d = 1, antisymmetric smooth K, every a > 1 | [proved] (constructor A, unchecked) | constructor_A §3 |
| 5b | (E4) in ℝ², d = 1, symmetric smooth K, every a > 1 ("Example S") | [proved] (constructor A, unchecked) | constructor_A §4 |
| 5c | (E3) in ℝ², d = 1, symmetric smooth K, every a > 1 ("Example S′", diagonal layers, no spine) | [proved] (constructor A, unchecked) | constructor_A §5 |
| 5d | (E2), cube half: (W2)_a ∧ ¬(W1) in ℝ², d = 1, symmetric smooth K ("Example R") | [proved] (constructor A, unchecked) | constructor_A §6.2 |
| 5d' | (E2), ball half: (W4)_a ∧ ¬(W3) in ℝ², d = 1, symmetric smooth K ("Example R′", diagonal layers) | [proved] (constructor A, unchecked) | constructor_A §5.1 |
| 5f | Hence in ℝ², d = 1, all 12 non-trivial implications fail, for every a > 1 | [proved] (constructor A, unchecked; from 5a–5d') | constructor_A §0 |
| 5e | Lemma Q (dyadic martingale model), growth ≍ n^{1/4} (lower bound by construction, matching upper bound) | [proved] (constructor A, unchecked) | constructor_A §6 |
| 6 | Examples for general N ≥ 2, d ≤ N−1 | open | constructor_A §8 |

## 7. Verification progress (2026-12-07 00:19 PT)
- Hostile auditor 1 (§0–§4, §7–§8; `audit_hostile_1.md`): VALID WITH FIXES, no fatal error — F1, F2, P1, P2, P3, E1, S VALID; fixes (a), (b)
  applied as post-audit fixes in `constructor_A.md`. Novelty: non-equivalence with explicit counterexamples NEW AS FAR AS WE CAN TELL; P2/P3 new
  but elementary. Row 4' should read N−1 < d ≤ N.
- Hostile auditor 2 (§5–§6; `audit_hostile_2.md`): no fatal error — S′, R′, Lemma Q VALID; R VALID WITH FIXES (R-1: A = a, not A = 1;
  R-2: one added bound for n < n₀(a); R-3: one corrected sentence; R-4 optional); fixes applied as post-audit fixes in `constructor_A.md`.
  Both hostile audits together: all 12 non-implications in ℝ², d = 1, every a > 1, hostile-VALID (with fixes).
- Pending: blind reconstructions 1 (P2, P3, E1, S) and 2 (S′, R, R′).

