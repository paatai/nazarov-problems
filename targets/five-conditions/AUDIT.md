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
