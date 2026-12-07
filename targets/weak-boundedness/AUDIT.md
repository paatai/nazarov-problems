# AUDIT — weak-boundedness (N036 / P030-Q2)

## Hostile auditor 1 — constructor_A.md v4, §0–§4 and §7–§8 (full report: `audit_hostile_1.md`)
Verdicts: F1 VALID; F2 VALID; Lemma P1 VALID; Proposition P2 VALID; Corollary P3 VALID; Example E1 VALID; Example S VALID;
§0 coverage of the 12 ordered pairs VALID as logic (E1 and S settle 7 pairs; (W1)⇏(W3), (W2)_a⇏(W3), (W2)_a⇏(W4)_a,
(W2)_a⇏(W1), (W4)_a⇏(W3) rest on S′, R, R′, audited by auditor 2); §7 numerics reproduced (evidence only); §8 VALID WITH FIX.
Overall for §0–§4, §7–§8: VALID WITH FIXES. No fatal error found.
Required fixes: (a) §2, after P3, replace "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1." by "every
counterexample to (W1)⇔(W2)_a or (W3)⇔(W4)_a needs N ≥ 2 and d ≤ N−1; every counterexample to any of the twelve implications
needs N ≥ 2." (P2 does not link cubes with balls.) (b) §8: "N−1 < d < N" → "N−1 < d ≤ N".
Recommended: say in §0 that cubes are axis-parallel (S′ fails for 45°-rotated squares; E1 and S are insensitive). Optional:
"at most 2 values of j" in §3.1; explicit block-separation conditions for AB_k, aB_k in §3.5.
Established (N = 2, d = 1, every a > 1): (W1)⇏(W2)_a, (W1)⇏(W4)_a, (W3)⇏(W2)_a, (W3)⇏(W4)_a [E1]; (W3)⇏(W1), (W4)_a⇏(W1),
(W4)_a⇏(W2)_a [S]; and (W1)⇔(W2)_a, (W3)⇔(W4)_a for d > N−1, all four equivalent for N = 1 [P2, P3].
Novelty: non-equivalence with explicit counterexamples NEW AS FAR AS WE CAN TELL (OpenAlex scan of the 364 retrievable works
citing NTV 2003, OpenAlex full-text and arXiv searches, Tolsa, Hytönen–Martikainen, Martikainen, Volberg–Eiderman texts; NTV
themselves had no counterexamples; Tolsa's 2014 book and Volberg's CBMS notes not readable in full). P2/P3: NEW AS FAR AS WE
CAN TELL but elementary; present as an observation.

## Hostile auditor 2 — constructor_A.md v4, §5 (S′), §5.1 (R′), §6.1 (Lemma Q), §6.2 (R) (full report: `audit_hostile_2.md`)
Verdicts: Example S′ VALID; Example R′ VALID; Lemma Q VALID (constant recomputed: ≥ 7.73·10⁻⁴ n^{1/4}; upper bound
1 + ½(1+2√n)^{1/2} re-derived); Example R VALID WITH FIXES. Overall for §5–§6: VALID WITH FIXES. No fatal error found.
Required fixes (all in §6.2): (R-1) "(W2)_a with A = 1" → "(W2)_a with A = a". The proof gives |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤
C_aμ(aQ); with A = 1 the claim is false (unit square containing both layers of block n over J = [½−δ,½] gives
|P_ε(aQ,Q)|/μ(Q) ≳ n/2). Immaterial for the conclusion, since A is existential. (R-2) In case (γ), add for the finitely many
n < n₀(a): |P_ε(aQ,Q)|_n| ≤ 4n₀(a)μ₀(Q∩U_n) + 2(‖g'‖+1)μ₀(aQ∩U_n) (Lemma 4.3(b) and (4.1)). (R-3) "Lemma 4.3 holds verbatim"
→ "Lemma 4.3(b),(c) hold verbatim (also with a [0,1]-weight on F in (c)); Lemma 4.3(a) is replaced by Lemma R2(iii)" (the proof
of 4.3(a) uses the cancellation of c_i; 4.3(a) is never used for the Λ-kernel).
Optional: R2(ii) needs |J| < 2^{−M(l*−1)−1} and "(5/8)2^{−Mi} < |J|" to count l_P−l*+1 scales (otherwise 37 instead of 33);
§5: the line spacing is 3/(√2η_5), not 3/η_5; §6.1: mark "any example of this type has ratio O((log 1/η)^{1/4})" as heuristic.
Agree with auditor 1 that cubes must be declared axis-parallel (S′ needs it; R′ concerns balls only).
Established (N = 2, d = 1, every a > 1, axis-parallel cubes): S′: (W1) ∧ (W2)_a ∧ ¬(W3) ∧ ¬(W4)_a, so (W1)⇏(W3), (W1)⇏(W4)_a,
(W2)_a⇏(W3), (W2)_a⇏(W4)_a (negative half via Lemma 4.2, audited by auditor 1); R′: (W4)_a ∧ ¬(W3), so (W4)_a⇏(W3); R (with
A = a): (W2)_a ∧ ¬(W1), so (W2)_a⇏(W1); Lemma Q, and the O(n^{1/4}) upper bound within the dyadic model. With E1 and S
(auditor 1), all 12 ordered pairs are settled. Evidence (`code_audit2/`): exact evaluation of Lemma Q (0.0151 at n = 1024 versus
the bound 0.0040), toy checks of Lemma R1 and of the R-1 mechanism, exact crossing-bound clipping over 4·10⁵ squares.

## Blind reconstruction 1a, level 1 (bc-c3c2599b…, `blind_reconstruction_1a.md`), finished 2026-12-07 03:31 PT — recorded by the coordinator
**(P2) VALID, (P3) VALID** (reconstructed). Key lemma: the interaction of a cube or ball S with aS∖S is ≤ C·μ(aS), proved by counting the
boundary subcubes (where d > N−1 enters) and a quadratic potential induction over scales; explicit constants; only the size bound of K is used.
(P3): in ℝ cubes are balls, so (P2) applies. Coordinator's comparison: the same mechanism as constructor A's Lemma P1 (separated interaction
near a hyperplane or a sphere via a covering count of the boundary layer), with a different bookkeeping. Pending: blind 1b (E1, S), blind 2
(S′, R, R′).

## Blind reconstruction 2, level 1 (bc-ff18801a…, `blind_reconstruction_2.md`), finished 2026-12-07 04:33 PT — recorded by the coordinator
- **S′: VALID** (independent construction: two concentric circles carrying complementary angular sets, a smooth kernel from lacunary
  cosines; (W1) with A = 3, (W2)_a with A = max(3, a), uniformly in truncations; (W3), (W4)_a fail at the concentric discs by an exact identity
  and an L¹ lower bound for lacunary sums). With hostile audit 2 (S′ VALID) ⇒ the non-implications (W1)⇏(W3), (W2)_a⇏(W3), (W2)_a⇏(W4)_a are
  VERIFIED.
- **R′: INCONCLUSIVE** (construction and reduction written; missing three random-walk estimates: concentration C/√N, a reflection total-variation
  bound, a lower bound c√k/n). **R: INCONCLUSIVE** (a plausible Haar-tree route with growth n^{1/4}; missing explicit tree data, the transfer to
  a smooth kernel, (W2)_a for the remaining squares; an earlier argument against R retracted).
- Level 2 for R and R′ launched 2026-12-07 04:33 PT (bc-744b337c…, `blind_reconstruction_L2_R.md`), with `level2_statements_R.md` (the §4 calculus, Lemma Q,
  the data and Lemmas R1, R2 of Example R, the data and claims of Example R′, the hostile corrections; proofs withheld).

## Blind reconstruction 1b, level 1 (bc-58d4f692…, `blind_reconstruction_1b.md`), finished 2026-12-07 04:49 PT — recorded by the coordinator
**E1 VALID, S VALID** (independent constructions). E1: antisymmetric kernel Σ4^kχ(4^k|x−y|)(cos 2π4^kx₁ − cos 2π4^ky₁); far-apart pairs of lines,
an outside line with density 1/4 and an inside line with density (1/4)·1_{S_n>0} (S_n a lacunary cosine sum); (W1), (W3) pairings vanish by
antisymmetry; the pairing across the square's edge is ≳ √n while μ(AQ) ≤ 1/2. S: symmetric localized kernel; three lines per piece with
densities c, c·1_G, c·1_{G^c} and a far ballast line supplying mass for huge discs; a square cutting two lines breaks (W1) and (W2)_a; discs cost
≲ R ≲ μ(AB), so (W3), (W4)_a hold.

## Coordinator's interim conclusion (2026-12-07 04:49 PT)
- VERIFIED (hostile + blind): P2 (d > N−1: (W1)⇔(W2)_a, (W3)⇔(W4)_a), P3 (N = 1: all equivalent); in ℝ², d = 1, every a > 1: E1 [(W1)⇏(W2),
  (W1)⇏(W4), (W3)⇏(W2), (W3)⇏(W4)], S [(W3)⇏(W1), (W4)⇏(W1), (W4)⇏(W2)], S′ [(W1)⇏(W3), (W2)⇏(W3), (W2)⇏(W4)] — ten of the twelve
  non-implications.
- Hostile-checked only (blind level 1 inconclusive; level 2 running): R [(W2)⇏(W1)], R′ [(W4)⇏(W3)].

## Blind reconstruction, level 2, of R and R′ (bc-744b337c…, `blind_reconstruction_L2_R.md`), finished 2026-12-07 05:24 PT — recorded by the coordinator
Given `level2_statements_R.md` (statements only). All statements reconstructed, **Example R VALID, Example R′ VALID**: §A calculus (Lemmas 4.1–4.4,
(4.1), kernel bounds; Lemma 4.3(c) even with 12.2ℓ for any E disjoint from F and [0,1] weights); Lemma Q with an own construction, (b) with
0.0055·n^{1/4} for all n ≥ 2^{10}; Lemma R1 (errors ≤ n·2^{10−M}|J|); Lemma R2 with constants 18.7 and 31.8 (correction R-4 not needed); ¬(W1) and
(W2)_a with A = a for all squares and ε; ¬(W3) and (W4)_a with A = 3a for all discs and ε (with A = 3a the level-1 random-walk estimates are not
needed). Numerics agree (evidence).

## Coordinator's conclusion (2026-12-07 05:24 PT)
- **N036 SOLVED (all claims VERIFIED — hostile audits 1, 2 and blind reconstructions 1a, 1b, 2 (level 1) and level 2 for R, R′):** in ℝ² with
  d = 1, for every a > 1, none of the twelve non-trivial implications between (W1), (W2)_a, (W3), (W4)_a holds: E1 [(W1)⇏(W2), (W1)⇏(W4),
  (W3)⇏(W2), (W3)⇏(W4)], S [(W3)⇏(W1), (W4)⇏(W1), (W4)⇏(W2)], S′ [(W1)⇏(W3), (W2)⇏(W3), (W2)⇏(W4)], R [(W2)⇏(W1)], R′ [(W4)⇏(W3)]; and for
  d > N−1, (W1)⇔(W2)_a and (W3)⇔(W4)_a (P2), for N = 1 all four equivalent (P3).
- Open refinements: cubes versus balls for N−1 < d ≤ N; examples for general N ≥ 2 and d ≤ N−1. Novelty: new as far as we can tell.

