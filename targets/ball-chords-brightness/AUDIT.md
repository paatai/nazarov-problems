Curated by Paata Ivanisvili

# AUDIT — target `ball-chords-brightness` (N110, results on a neighbouring question; Question 13 of the survey of Ryabogin, Yaskin and Zvavitch; 22 December 2026, PT)

**Status: VERIFIED (hostile audit and blind reconstruction, both parts). N110 stays partial.**

## 1. Object

| File | md5 | Content |
|---|---|---|
| `constructor_A.md` | 5474f02ba8b419a8f3e02fb14b0c1e31 as audited (version 2, 07:10); 1789b97c78c2f52f4f81579751626745 with the appended errata | Theorems 1, 2, 4, Proposition 3 |
| `constructor_A2.md` | ebd00511b03651d5325271b089ac713a (08:06) | Theorem 2′; proofs of Theorems 1 and 2 without a computer |
| `audit_hostile_A.md` | dac294223c23d23f0d2942563a0d56ee | hostile audit of `constructor_A.md`; code in `code_audit_A/` |
| `audit_hostile_A2.md` | 05b71d3a5ecf536cac85baf94a8238cd | hostile audit of `constructor_A2.md`; code in `code_audit_A2/` |
| `blind_statements_A.md` | 4626059b1dd3c96369a2f22bb6936656 | Claims 1–4 |
| `blind_statements_A2.md` | 8d5873e8c4ff367c4cfebd66435a5a4f | Claims 5, 6 |
| `blind_reconstruction_A.md` | 915bdca1b3c8a92843093df17f92c666 | own complete proofs of Claims 1–4; code in `code_blind_A/` |
| `blind_reconstruction_A2.md` | 2b1591f70b6a7d7d0cb287dd138cdc43 (closed 09:21) | own complete proofs of Claims 5, 6; code in `code_blind_A2/` |

Notation: A_K, M_K, P_K are the volumes of the section through the origin, of the largest parallel section, and of the projection, in the direction u; the origin is an interior point of K.

Recorded statements (names as on the sheet):

* **(A1)** K ⊂ ℝ³, all chords through the origin of equal length, P_K constant ⟹ K is a ball centred at the origin. [Theorem 1; Claim 1]
* **(A2)** K ⊂ ℝ^d, A_K and P_K constant ⟹ K is a ball centred at the origin, for 3 ≤ d ≤ 6, and for d ≥ 7 if K contains a ball centred at the origin whose central sections have at least 2/d times the volume of those of K. [Theorems 2 and 2′; Claims 2, 5, 6. It contains the last sentence of Theorem 4 and of Claim 4, with the larger constant 4d/(d+1)².]
* **(A3)** near a ball, for sections of dimension k, (d−1)/2 < k ≤ d−1. [Theorem 4; Claim 4, local statement]
* **(A4)** φ ∈ C³(S^{d−1}) odd, d ≥ 3, ∫_{C_u}(∂_uφ)² independent of u ⟹ φ = 0. [Proposition 3; Claim 3]

## 2. Checks

| Check | Time (PT) | Result |
|---|---|---|
| Hostile audit A | 07:07–07:49 | all claims VALID, no gap; three fixes of the text for the sheet (F1–F3) |
| Blind reconstruction A, level 1 | 07:12–08:55 | Claims 1–4 VALID, own complete proofs, no correction of the statements |
| Hostile audit A2 | 08:08–08:25 | all claims VALID, no gap, no fix |
| Blind reconstruction A2, level 1 | 08:51–09:12, report closed 09:21 | Claims 5, 6 VALID, own complete proofs, no correction of the statements |
| Third reading, when recording | 09:08–09:19 | both blind reports read; no gap; see below |

**The proofs are different.**
* *(A1), (A2).* The constructor compares two bounds for the constant s(ν)+s(−ν) that depend on Q = ess sup s/h^n over {h < 1} (n = d−1). The final inequalities are proved by hand in `constructor_A2.md` (for (A1) with a table of eight lines); a first version for d = 3 uses interval arithmetic. The blind proofs use the quotient c of the two constants as the parameter:
  for d = 3 a comparison of the essential infimum and supremum of f−λh^k and the first variation of the area; for d = 4, 5, 6 (and again for d = 3) an iterated comparison with Minkowski's determinant inequality; for d ≥ 7 a weight and the torsional rigidity of the half sphere. They are computer-assisted, with rigorous rounding (63 and 22 intervals of c in Claims 1 and 2; 9, 11, 14, 17 intervals for d = 3, 4, 5, 6; 7 ≤ d ≤ 62 in Claim 6; d ≥ 60 by hand).
* *(A3).* Two versions of the same comparison; both end with the condition 2k > d−1, with the same two constants.
* *(A4).* The same function D and the maximum of |Δφ|; the integral identity is proved in two ways.

**The computation for d = 6 in the blind reconstruction.** When the record was started (09:08), the report said "complete for d = 4, 5, 6", but it contained an empty place for the table, its log named only d = 4 and d = 5, and the output for d = 6 consisted of one line, because the final version of the program was still running. That run was complete at 09:11; the table and the log were then added.
The recorder ran the same program for d = 6 independently (version md5 d600df133edc20ef9eb2cc693c872787): the output is identical to `claim5_d6.txt`. In all outputs (d = 3, 4, 5, 6) the accepted intervals cover the whole range of the parameter without gaps, and all quotients are below 1. Nothing had been recorded before that.

**Third reading.** The pointwise inequalities (1.1)–(1.3), the comparison lemmas, the integral lemma, the torsion bound (1.5) and the geometric bounds of `blind_reconstruction_A2.md`, and Sections 1–6 and 9 of `blind_reconstruction_A.md`, were derived again in outline. One rounding slip without effect: in Section 2 of A2 a number is given as ≤ 0.046 and is 0.0465 (the sum has to be below ½).

**Level.** The blind reader had only the statements. He notes in his log that he once listed the names of the files in the folder; no content was read.

**Computations of the hostile audits** (own programs): the two inequalities behind the first version for d = 3 in ball arithmetic, with controls; every number and both tables of the two files; condition (C); the final contradiction for d = 3, …, 6 directly on boxes for η ≥ 0.05; symbolic checks of the reduction lemma; explicit bodies without symmetry in dimensions 3 to 6.

*Remark on three programs, added on 22 December 2026, 23:10 PT.* `code_audit_A/verify_ineq.py`, `code_audit_A2/direct_A2.py` and `code_audit_A2/verify_A2.py` call the integration routine of the library Arb without handing its flag for analyticity on to the logarithm. This was a formal gap and has no effect. Each program was run again with the flag handed on (`t.log(analytic=d)` in place of `t.log()`, and the same for the outer logarithm in D_2): the outputs are the same, including the numbers of boxes; only one running time differs. The proofs of (A1) and (A2) by hand in `constructor_A2.md` do not use these programs.

## 3. Fixes

| Fix | Content | State |
|---|---|---|
| F1 | credit: "no interior point through which all plane sections have the same area" is contained in Makai–Martini 1996, Theorem 3 | errata E1; sheet |
| F2 | macros that the sheet does not define | errata E2; sheet |
| F3 | normalization of chords and sections; "interior point" | errata E2; sheet |
| — | `constructor_A2.md`: no fix required; remarks R1–R3 of the audit | respected on the sheet |

## 4. Known and new

* **Known:** A_K and M_K constant (Makai–Martini 1996, Theorem 3), hence also (A2) if the two constants are equal; constant width together with an equichordal point (Petty–Crotty 1970, Theorem 4) or with constant brightness in ℝ³ (Nakajima 1926, Howard 2006). For two arbitrary bodies, equal A and equal P do not imply congruence (Ryabogin–Yaskin 2013, Corollary 2.3).
* **New as far as we can tell** (searches of 22 December 2026, listed in `audit_hostile_A.md`, Section 7): (A1)–(A4). Limits of the searches: the text of Gardner's book was not available; journal papers without a preprint may be missing.
* **(A1) answers a printed question:** [RYZ12, Question 13], suggested by Gardner. It is not one of the problems of this catalogue.

## 5. What this gives for N110, and what remains

1. N110 asks whether M_K ≡ c₁ and P_K ≡ c₂ with c₁ < c₂ is possible for a body that is not a ball. (A1)–(A4) do not decide this, in any dimension, not even near the ball.
2. New information on a counterexample in ℝ³: it has no interior point through which all chords have the same length.
3. Near the ball, (A4) is the second-order equation of N110 without the term −2πm_u², which comes from the choice of the largest parallel section. With this term the statement is Lemma V. It is still the smallest missing step.
4. Open near (A1)–(A3): whether the additional condition for d ≥ 7 is necessary; (A3) for k < d−1 without closeness to a ball; chords, and sections of dimension k ≤ (d−1)/2, for d ≥ 4.

**Other problems of the catalogue.** None is answered. N109: its open point (a), pairs with equal A, M and P in odd dimensions, is not touched. N111, N117: solved in the literature. N112, N113: symmetric bodies. N114, N115: perimeters of sections. N116: chords on the tangent lines of a circle.

## 6. Not recorded (one author each, or not finished)

* The conclusion φ = const for *even* φ in (A4) (remark in `blind_reconstruction_A.md`, Section 2, and in the draft of the paper; the same proof).
* (A3) for k = (d−1)/2, d odd (Remark 7.1 in the draft of `paper/ball-chords-brightness`).
* **(A2) for d = 7 without the additional condition.** `blind_reconstruction_A2.md`, Section 4, proves this with the program of its Section 3 (`code_blind_A2/dim7_all_M.txt`: 18 intervals, complete, no gaps, largest quotient 0.992; finished at 09:21, after the sheet was recorded). It is a new claim of one author. It was not among the statements that were audited, and it needs its own audit before it can go on the sheet. For d = 8, 9, 10 there is floating-point evidence only; for large d that method needs a condition of this kind as well.

Recorded 22 December 2026, 09:19 PT (this file completed at 09:21): sheet N110 (head, previous results, "Our progress": Part A new, Part B as before), `catalog/openness/D_convex.md`, index entry, entries for `PROGRESS.md` and `catalog/recheck/LOG.md`.
