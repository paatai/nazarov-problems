# AUDIT — target five-conditions (P011-Q2)

Claims (constructor_A.md): N1 — {1.2, 1.3, T0-1, T0-2} ⇏ 1.1 (explicit level weights v = w = k+1 on [2^{−k−1}, 2^{−k})); partial table
({1.1, 1.3, T0-2} ⇏ 1.2, ⇏ T0-1; 8 of 32 fail-patterns, gluing lemma); necessary features (1.1 + K < ∞ ⇒ 1.2; ⇒ T0-1 conditional on NTV
Lemma 3.3; spine weights). N2, N3 open (constructor B launched).

## Hostile audit (+ literature)
- Agent: fresh subagent; file `audit_hostile.md`.
- N1 (Thm 2.1) **VALID** (constant 12 sharp; best testing constant 96 ln 2 − 48 ≈ 18.54, so 104 is loose; also holds for the journal version's
  stronger testing forms). Gluing lemma and the 8 of 32 fail-sets **VALID**. Prop 4.1 **VALID WITH FIXES** (the (T0-1) lower bound is half the
  true value; harmless). Lemmas 1.1, 1.2, 5.1, Cor 1.3/1.4, Remark 1.5 **VALID** (Remark 1.5's conditional tag can be dropped). Lemma 5.2,
  Cor 5.3 **VALID**: the cited NTV Lemma 3.3 is true but its published proof has a gap, repaired by the auditor (C(1) ≤ 12√2), so both become
  unconditional (the repair itself is the auditor's; not blind-checked). §5.5(a) **VALID WITH FIXES** (state it at finite depth).
- Novelty: N1 and the partial table NEW AS FAR AS WE CAN TELL. Side finding: the journal version's remark that one A_∞ weight suffices is false.
- N2, N3 open (constructor B running).

## Blind reconstruction (level 1)
- Agent: fresh subagent; file `blind_reconstruction.md` (Phase 1 before opening constructor_A.md; exact rational arithmetic over all dyadic
  intervals, both readings of I ⊆ J).
- (N1) **VALID**: own witness v = w = 1 + ⌊log₂(1/x)⌋ on (0,1), 1 elsewhere; (1.2), (1.3) with sharp constant 12, (T0-1), (T0-2) with sharp
  constant ≈ 18.542; ⟨v⟩⟨w⟩ = (k+2)² unbounded. Constructor A's constant 104 valid but not sharp.
- (P) **VALID**: own glued blocks; (1.1), (1.3), (T0-2) hold while (1.2) and (T0-1) fail together (linear growth). Constructor A's Prop 4.1
  correct up to two harmless slips (a factor 2 in one lower bound; a rounding) and an omitted check of the strict reading for the failing
  conditions (easily fixed).

## Conclusion (so far), 2026-12-06 10:32 PT
N1 ({1.2, 1.3, T0-1, T0-2} ⇏ 1.1) and the partial table ({1.1, 1.3, T0-2} ⇏ 1.2 and ⇏ T0-1; 8 of 32 fail-patterns): hostile + blind VALID ⇒
**verified (passed hostile audit and blind reconstruction)**. Lemma 5.2 / Cor 5.3 (necessary features) and the repair of NTV Lemma 3.3: hostile
only. N2, N3 open; constructor B running.

## Round 2 (constructor B) — blind reconstruction (level 2), finished 2026-12-06 11:35 PT (`blind_reconstruction_B.md`)
- (B1) (1.1) with constant Q and (T0-1) with constant T imply (1.2) with constant (16/3)Q + 3T: **VALID** (independent proof; at each J
  even (16/3)Q + 3T − 4⟨v⟩_J⟨w⟩_J). Under the strict-inclusion reading (I ⊊ J) of (T0-1) the constant becomes (16/3)Q + 3(√T_s + 4√Q)², still
  finite. By symmetry (1.1) + (T0-2) ⇒ (1.3).
- (B2) the five NTV conditions are equivalent to (1.1), (T0-1), (T0-2), so they are NOT independent: **VALID**.
- Exact rational checks on ~4,800 trees: no violation (largest ratio 0.7933 of the (1.2) constant to (16/3)Q + 3T).
- Disclosure by the reconstructor: it read NOTE.md §§4–6 by mistake. Those sections contain only round-1 material (last edited 09:52 PT,
  before constructor B's result; they still list (N2) as open), so constructor B's proof was not seen; the level-2 hint (the function Ψ)
  was given by design. Blindness judged intact.
- Hostile audit of round 2: running (bc-f760e0d8…). If it passes, N005 is fully answered (the conditions are not independent).

## Round 2 — hostile audit (+ literature), finished 2026-12-06 11:46 PT (`audit_hostile_B.md`)
- Theorem 1 ((1.1) + (T0-1) ⇒ (1.2) with constant (16/3)Q + 3T; mirror (1.1) + (T0-2) ⇒ (1.3)): **VALID** (the slack of the step inequality is an
  exact sum of nonnegative terms; worst case 0.787 of the constant on 800 exact random trees and an adversarial search).
- Lemma 0, Lemma 1, Corollary 2, §3 (Lemma 3.1, Props 3.2–3.3, Cor 3.4): **VALID**. §2 table: VALID WITH FIXES — five cells marked open are
  realised (block E1: v ≡ 1, w = (3/4)x^{−1/4} on [0,1) has fail-set {1.1, 1.2}; mirror E1'; three unions by gluing): corrected tally
  13 realised, 7 impossible, 12 open (auditor's own claim; not yet independently checked).
- Novelty: Theorem 1 and the answer 'not independent' NEW AS FAR AS WE CAN TELL. Side finding: NTV Lemma 3.3 (α = 1) has a correct published
  proof (Vasyunin–Volberg 2007).
- Fixes F1–F5 (minor): ⊊-reading constant (304/3)Q + 6T' (or (160/3)Q + 3T' + 24√(QT')); corrected table; two cosmetic constant/wording fixes;
  optional: all eight truth patterns of ((1.1), (T0-1), (T0-2)) occur.

## Verdict, round 2 (2026-12-06 11:48 PT)
- **VERIFIED (hostile + blind): the five NTV conditions are NOT independent** — Theorem 1 and its mirror; the list reduces to (1.1), (T0-1), (T0-2),
  which are mutually independent (round-1 verified examples). With round 1, problem N005 (P011-Q2) is answered (negatively).
- Hostile only, under a blind check launched 11:50 PT: the five extra realised cells (E1, E1', unions) and the §3 reductions of (N3).

## Round 2 — blind check C (level 1), finished 2026-12-06 12:08 PT (`blind_reconstruction_C.md`)
- (C1) block E1 (v ≡ 1, w = (3/4)x^{−1/4}) has fail-set exactly {1.1, 1.2}: **VALID** (exact sums: Σ_{I⊆[0,h)}|Δ_Iw|²|I| = h^{1/2}/2).
- (C2) mirror E1' and the three unions; tally **13 realised, 7 impossible, 12 open: VALID** (the glued examples must be normalised pairs on [0,1)).
- (C3a) (N3) ⟺ {(1.1), (1.2), (T0-2)} ⇏ (T0-1) (Lemma 3.1): **VALID**.
- (C3c) the Cauchy–Schwarz bound (T0-1) ≤ 4·(1.2) + 4√((1.2)·M) (Proposition 3.3): **VALID** (the 4·(1.2) term is sharp).
- (C3b) reported INVALID — but for a mis-specified statement: the coordinator's prompt defined V as the w-walk sum of x_I² (Σ π_w a_I²),
  whereas constructor B's Proposition 3.2 uses V := sup_J Σ_{I⊆J} π_w(J→I)(y_I − x_I)²/(1 − y_I²) (relative A_∞ of v with respect to w).
  The counterexample refutes only the mis-specified version. Proposition 3.2 as stated: hostile VALID, not yet blind-verified;
  corrected blind check launched 12:10 PT. (The reconstructor's own variant C_T1 ≤ 2√(C_{1.2}·C_T2·V) is not verified.)
## Verdict update (12:10 PT)
- VERIFIED (hostile + blind) in addition: the corrected table (13 / 7 / 12), Lemma 3.1, Proposition 3.3. Pending: Proposition 3.2.

## Round 2 — blind check D (level 1) of Proposition 3.2 with constructor B's V, finished 2026-12-06 12:35 PT (`blind_reconstruction_D.md`)
- (T0-2) with constant T' and V := sup_J Σ_{I⊆J} π_w(J→I)(y_I − x_I)²/(1 − y_I²) < ∞ imply (T0-1) with constant T'(1 + √(2V) + 4V): **VALID** for the
  inclusive reading I ⊆ J fixed in NOTE §2 (the reconstructor's own proof even gives T'(1 + V + √(V² + V)) — its own sharper constant, not
  independently checked). It reports that under the strict reading I ⊊ J the statement fails (explicit example with V = (1−ε)², ratio 1/ε) —
  also its own claim, unchecked.
## Verdict update (12:36 PT): Proposition 3.2 VERIFIED (inclusive reading). All round-2 statements planned for the paper are now verified.

## Arbitrary coefficients (the published version), recorded 2026-12-22 16:09 PT
**Reason.** The published version of the source (J. Amer. Math. Soc. 12 (1999), Section 4) fixes an arbitrary sequence a_J > 0; the five conditions contain it, and p. 926 repeats the question. Everything above is for a_J = 1 (arXiv version). Found in `catalog/recheck/forward_audit_13.md`.

**Statements.**
- (E1) For arbitrary coefficients each of the five conditions can fail while the other four hold. In one form for all five: there is a bounded sequence a_J > 0 such that for each condition there are weights v, w that satisfy the other four but not this one.
- (E2) If 0 < inf a_J ≤ sup a_J < ∞, the five conditions are equivalent to those for a_J = 1; so (1.1) + (T0-1) ⇒ (1.2) survives, and they are not independent. So for the published version the answer depends on the sequence.
- (E3, problem N004) For p ≠ 2 the L^p version of the Sawyer type theorem fails for arbitrary coefficients, with testing uniform in the signs.

| Check | Time (PT) | Result |
|---|---|---|
| First examples: `catalog/recheck/forward_audit_13.md`, Sections A, B | 15:26–15:44 | E1 (one-line example for (1.2), blocks for (T0-1)), E3 |
| Hostile audit E: `audit_hostile_E.md` (md5 5a91b2f0aa2d2f70e20c6b7d4bdaf5c8), programs in `code_audit_E/` | 15:46–16:04 | the five conditions compared with the published version; E1, E2, E3 VALID, with the fixes below; simpler examples (Sections 4 and 6), one sequence for all five conditions |
| Blind reconstruction E, level 1: `blind_reconstruction_E.md` (md5 1c902446c9e4d8fc15240eb2a625a461; statements md5 19327258389dc6b6ecc1eb859b1b27b7), programs in `code_blind_E/` | 15:46–16:06 | E1 VALID with own examples for all five conditions; E2 VALID; E3 only with testing in the square function form ("no", another example); with testing uniform in the signs NOT RECONSTRUCTED |
| Third reading, when recording | 16:09 | the blind report read completely, no gap |

**Verdict.** E1 and E2: **VERIFIED (hostile audit and blind reconstruction).** The explicit example on the sheet and in Section 8 of the paper is the one of `audit_hostile_E.md`, Section 4; its complete proof is in the paper. The form with one sequence also follows from the examples of the blind reader: his coefficients are at most 1, so his copies for the different conditions can be put on different unit intervals, with v = w = 1 elsewhere. E3: checked by two readers (forward audit and hostile audit, two examples), **no blind reconstruction**; it is on sheet N004 as a remark with these words.

**Fixes.** (E-1) Weights have to be positive (or at least to have positive averages); the first examples vanish on large sets. Applied: the examples on the sheets and in the paper have positive weights. (E-2) "The answer is the opposite" → "it depends on the sequence". (E-3) The example v = 1, a_I = ⟨w⟩_I^(−1/2) needs its w. All applied.

**Changed in this record.** Sheet N005 (head, published version in Section 1, paragraph on arbitrary coefficients), sheet N004 (remark), `paper/five-conditions` (title, abstract and Section 1.1 restricted to coefficients ±1; new Section 8 with Proposition 8.1 and Remark 8.2, complete proofs; not yet read by a paper auditor), index texts.

**Open as before:** does (T0-1) follow from the other four conditions for a_J = 1? The example for (T0-1) has inf a_J = 0, so a positive answer has to use that the coefficients are bounded below.

**Note, 28 December 2026, 11:40 PT.** Section 8 of `paper/five-conditions` contains the complete proof of the example that is on the sheet N005. Until now only its author had read this text. The coordinator of the run, who had not written it, has now read Proposition 8.1 and Remark 8.2 line by line and derived every constant again: correct, no change. Numerical check (evidence only): `paper/five-conditions/code/check_section8.py`. The verdict above is unchanged.
