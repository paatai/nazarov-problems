# AUDIT — target nazarov-q9 (W001-Q9, fancy maximal function)

Claims (constructor_A.md; ledger NOTE.md §6): C1 transfer to the dyadic model; C2 C(K) ≤ C_HL(1 + (4/3) ln 4K); C3 main theorem — the
answer to Nazarov's question is NO (for every A, a partition [0,1) = E_0 ⊔ … ⊔ E_T, f_t = 1_{E_t}, λ_t = 2^{−t}, |{M > A}| ≥ 1/2);
C4 C(K) ≥ 6·10⁻⁶ ln ln K − C′; C5 other λ families (2^{−Lt}, λ_k = k); C6 no L^p(ℓ¹) → L^{p,∞} bound; C7 dichotomy for the dyadic quantity.

## Hostile audit (+ literature)
- Agent: fresh subagent, launched 2026-12-06 04:50 PT; file `audit_hostile.md` (independent code in /tmp).
- C1 VALID (exact computation of the continuous M gave M ≥ 𝒮/2 at every sampled point), C2 VALID, **C3 VALID** (every step re-derived;
  `verify_constants.py` 371/371 re-run and a sample hand-checked; at the real parameters the local bound has ~8× margin and the hand-over
  probability ~1.45× margin), C4 VALID (superseded by F1), C5 VALID WITH FIXES (in (b), set E_t = ∅ for labels between T(A) and the larger
  T′ that the family provides), C6 VALID, C7 VALID.
- Finding F1 (new claim, not yet verified): the same construction with the diagonal chosen with hindsight (the terminal diagonal
  a* = J_{m+1} − μ_{J_{m+1}} − L/2) gains in a positive fraction of all phases, giving C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵, hence C(K) ≍ log K and
  order log log Λ in the span version (proof in audit_hostile.md §6). Needs its own hostile audit and blind reconstruction.
- Literature: NEW AS FAR AS WE CAN TELL (13 OpenAlex, 8 arXiv, 9 web searches, §9).

## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 04:50 PT; file `blind_reconstruction.md` (Phase 1 before opening target files).
- (Q9-main) **VALID** — proved with the reconstructor's own, different counterexample: level sets of a stopping time built from independent
  geometric stages; averaging over a window of offsets gives |{M > A} ∩ [0,1)| ≥ 3/4, with no limit theorem. The constructor's proof was then
  checked line by line and every constant recomputed.
- (Q9-upper) **VALID** (own bound C(K) ≤ 9 + 6 log 2K). (Q9-lower) **VALID** (own bound C(K) ≥ (3/344) log log K − 0.03).
- Minor issues in constructor_A: (3.4) "√0.99 > 0.99499" is false (√0.99 = 0.994987…), only > 0.994 is used; the remark "any Berry–Esseen
  constant C₀ ≤ 1 suffices" holds only for Lemma 3.1 (Lemma 3.2(iii) needs C₀ ≤ 0.7975, which the proof uses); Cor. 4.2(b) omits a trivial
  sub-family step (same as the hostile fix to C5).

## Conclusion, 2026-12-06 05:37 PT
C1, C2, C3, C4, C5 (with the padding fix), C6, C7: hostile + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**.
**Nazarov's problem 9 (fancy maximal function) has a negative answer**: no absolute constant exists, already for λ_t = 2^{−t} and indicators
of a partition of [0,1); quantitatively c log log K − C′ ≤ C(K) ≤ C log K. The sharper C(K) ≍ log K (finding F1) awaits its own audit and
blind reconstruction.

# Finding F1 (C(K) ≍ log K)
## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 05:45 PT; file `blind_reconstruction_F1.md` (Phase 1 before reading audit_hostile.md).
- F1 **VALID**: constructor A's partition with, for each x, the diagonal chosen with hindsight at the endpoint of the walk after the last
  phase; each phase is good with probability ≥ 0.0816, and linearity of expectation (no independence between phases needed) puts 4% of the
  phases to work on a set of measure ≥ 0.04, giving C(K) ≥ 5.7·10⁻⁸ ln K − 1.4·10⁻⁶. Monte Carlo: about 30% of phases good at every m.
- F1′ **VALID** (the span version: the best constant is ≍ log log Λ; written out in full, the original was a one-line sketch).
- Minor: two sixth-digit roundings in audit_hostile.md §6 (its bound P(E¹) ≥ 0.07158 still holds); constructor A's log log K remarks are false.

## Hostile audit
- Agent: fresh subagent, launched 2026-12-06 05:45 PT; file `audit_hostile_F1.md`.
- F1 **VALID WITH FIXES**: the hindsight (terminal) diagonal is legitimate since M(x) is a supremum at each x separately; (3.1)–(3.2),
  Lemma 3.1 and the computation of Lemma 3.2(i) hold pointwise for every integer offset (cite that computation, not Lemma 3.2's statement,
  which assumes an adapted offset); no hidden independence, conditioning or selection bias (P(G_k) ≥ 0.0536 computed directly; EN ≥ pm with
  N ≤ m gives P(N ≥ pm/2) ≥ p/2; at most 2^{6m+29} labels). Cosmetic fixes: 1.0567 → 0.99 + 1/15; "= 0.072388" → "≥ 0.0723879";
  1.34·10⁻⁸ → 1.339·10⁻⁸. The bound C(K) ≥ 1.9·10⁻⁸ ln K − 10⁻⁵ stands. Span version: C_span(Λ) ≥ 1.56·10⁻⁸ log₂log₂Λ − 5.5·10⁻⁷.
  Numerics (evidence): P(G_k) = 0.28–0.41 at the real parameters; the terminal diagonal gains ≈ 0.32 per phase.

## Conclusion (F1), 2026-12-06 06:22 PT
F1 and F1′: hostile VALID WITH FIXES + blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**:
**C(K) ≍ log K** (c ln K − C′ ≤ C(K) ≤ C_HL(1 + (4/3) ln 4K)), and for λ_max/λ_min ≤ Λ the best constant is ≍ log log Λ. This settles the order
of growth (constructor A's open item C9 and its log log K heuristic are superseded).

# Paper additions (Theorem D(ii), Remark 5.2, Section 6, Proposition 7.1, Corollary 5.1)
## Blind reconstruction (level 1)
- Agent: fresh subagent, launched 2026-12-06 06:21 PT; file `blind_reconstruction_additions.md`.
- (D2) **VALID** (own proof: base-2^q copy of the construction plus a ratio-window transfer M ≥ 𝒮′/(2θ); the paper's argument differs and is
  correct; the ϑ^{±k} cases check). (Rd) **VALID** for balls and cubes (Remark 5.2's simpler argument also correct). (S34) **VALID** (follows from
  constructor A's runs lemma for any proportion below 1; the paper's §6 construction checked line by line). (SM) **VALID exactly as stated**
  (no +1 shift needed). (C51) **VALID** (at depth m exactly T_m + 1 labels, between 2^{6m+28} and 2^{6m+29}).
- Paper discrepancies cosmetic. (The flag about the acknowledgment line is not an issue: that line is the one required by the brief.)

## Hostile audit
- Agent: fresh subagent; file `audit_hostile_additions.md` (code in /tmp).
- Theorem D(ii) **VALID** (the same-centre comparison loses exactly the factor θ; applications to λ_k = k and ϑ^{±k} hold). Remark 5.2 **VALID**
  (Q_j ⊂ ball of radius √d·2^{−j}, constant ω_d d^{d/2}; cubes 2^{−d}). Section 6 **VALID** (constants re-derived; exact window probabilities
  ≥ 0.122 vs the 1/40 used). Proposition 7.1 **VALID** (splitting at J* removes the +1; optional: state λ₁ > 0). Corollary 5.1 **VALID** (at most K
  functions; sweep margins ≥ 1.7·10⁻⁵). Other statements VALID with cosmetic fixes: Q10.3 should ask about C_d(K); §1.2(b) should name the L^p
  estimates instead of "bounded data"; the §9 N = 10 check used weights c = 0.5 and 2, not 1; the l. 434 threshold is loose.

## Conclusion (paper additions), 2026-12-06 06:54 PT
Theorem D(ii) (approximate geometric progressions; λ_k = ϑ^{±k} for every ϑ > 1, and λ_k = k), Remark 5.2 (ℝ^d, balls and cubes), Section 6
(second construction; |{M > A}| ≥ 3/4), Proposition 7.1 (exact submultiplicativity and dichotomy), Corollary 5.1 (explicit constants): hostile +
blind VALID ⇒ **verified (passed hostile audit and blind reconstruction)**. Together with F1, every result in the draft paper is now verified.
