Curated by Paata Ivanisvili

# STATUS — paper/lattice-lebesgue-general

Status: draft 1, before the paper audits. Part 1 of the target is verified (`AUDIT.md` of the target). Part 2 (`constructor_A2.md`): hostile audit VALID (`audit_hostile_A2.md`), blind reconstruction still running. 22 December 2026, 09:42 PT.

- **Title:** Lower bounds for Lebesgue constants of planar sets with irregular boundary. 20 pages, 13 references, `amsart`.
- **Problem:** N223 (conjecture of F. Nazarov, recorded by Liflyand 2006, Section 4.2). Partial: the conjecture stays open, and the paper says so.
- **Target:** `targets/lattice-lebesgue-general-2/` (parts 1 and 2).
- **Why a new paper:** `paper/lattice-lebesgue` (version 4, final) uses decompositions into fibres and treats all dimensions. This paper is about the plane, uses other methods, and is self-contained. It cites version 4 as companion paper [I].

| File | md5 |
|---|---|
| `main.tex` | `63446a9d789bf26a578b7b6128eb3eff` |
| `main.pdf` (contains a time stamp) | `8d5120aa4345a6e75e2c3a8da032a451` |
| `targets/lattice-lebesgue-general-2/constructor_A.md` (part 1, with errata) | `2a1747dd81cef2799d3fb966f92c8a86` |
| `targets/lattice-lebesgue-general-2/audit_hostile_A.md` | `5211baba28d4534f7a56a453347b471b` |
| `targets/lattice-lebesgue-general-2/blind_reconstruction_A.md` | `cae22b2aeb7e5af2f3d7ccf2fd9e14a3` |
| `targets/lattice-lebesgue-general-2/constructor_A2.md` (part 2, frozen) | `aef9aa36957c31ab3963e3e90fec1189` |
| `targets/lattice-lebesgue-general-2/audit_hostile_A2.md` | `1f9c2fd144d29f479b1ae73c29d289cf` |
| sheet N223, `problem.tex` | `62ab0aaca5ec3b6d86835e80dccf510f` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`; no errors, no warnings, no overfull or underfull boxes; auxiliary files removed.

## Map of the statements

CA = `constructor_A.md`, HA = `audit_hostile_A.md`, BA = `blind_reconstruction_A.md`, A2 = `constructor_A2.md`. HA2 = `audit_hostile_A2.md`. "Both" = hostile audit and blind reconstruction of part 1.

| Paper | Source | Checks before the paper audits |
|---|---|---|
| Theorem 1.1 (corner, every c < 1/π²) | BA 8.1; sheet (x)(b) | proof of BA, checked by HA's author as third reader |
| Corollary 3.2 (square with cusps) | CA 6.3; BA 5.2 | both |
| Lemma 4.1 (models), Proposition 4.2 | CA 3, 4; proof of BA 2, 3 | both; the common constant 1/25 is below both constants of BA |
| Proposition 5.1 (averaged estimate) | CA 5.1, A2 2.4 | the deterministic case: both; the averaged form: part 2, HA2 VALID; the proof is simplified (see below) |
| Theorem 1.2 (arc) | CA, Theorem Y(a) | both |
| Theorem 1.3 (disc with cusps), Lemma 6.1 | BA 8.2; sheet (xi) | proof of BA, checked by HA's author as third reader; Lemma 6.1 is the same proof with a general number Z of wrong points |
| Theorem 1.4(1), (2) | A2, Theorems P1, P2 | HA2 VALID; blind reconstruction running |
| Theorem 1.4(3), (4) | A2, Theorem Y′ | HA2 VALID; blind reconstruction running |
| Theorem 1.5, (1.4) | A2, Theorem M | HA2 VALID; blind reconstruction running |
| Proposition 1.6 | A2, Proposition J(a) | HA2 VALID; blind reconstruction running |
| Proposition 9.1 and the example | A2, Lemma S; constants not explicit, shorter proof | HA2 VALID; blind reconstruction running |
| **Proposition 8.1** (connected set) | HA2, Section 6 (Theorem M″), n = 2 only | HA2's author; read line by line for the paper; **please check** |
| **Theorem 5.2** (arcs in arbitrary position) | idea: HA, Section 6, remark 1 (sketch); proof new | **none; please check first** |
| **Corollary 5.3** (cones; sections) | new | **none; please check first** |
| **Corollary 5.4** (changes inside discs with finite sum of radii) | new | **none; please check first** |
| **Proposition 5.5** (corners in arbitrary position) | HA, Section 6, remark 1 (one sentence); proof new | **none; please check first** |
| **Proposition 6.2** (cusps without (C2)) | Steps 1, 2 of Theorem S in HA, Section 5; last step by Lemma 6.1 | HA's author; read and re-derived for the paper; **please check first** |

## Deviations from the reports

1. Theorem 1.1 is proved by Hardy's test function (BA 8.1), not by frequency boxes.
2. Lemma 4.1 follows BA (Abel summation) and has the constant 1/25 for both kinds of models.
3. Proposition 5.1 treats all cases of Theorems 1.2, 1.4(4) and 5.2 at once. The random element is trivial, the translation, or the coset. In its Step 3 the estimate (5.6) replaces (5.8) of CA; the proof is shorter, because it does not use that the heights of the places are monotone.
4. The fixes F1–F4 of HA are respected: scope of the cusp statements with (C1), (C2); no claim that a rational direction is needed; credit for the corner to version 3 of [I]; the hypotheses are stated with the exact ranges.
5. Theorem S of HA (all dimensions, bound ln^n N) is not in the paper. Its two-dimensional case for the disc is replaced by Proposition 6.2, which gives power growth.
6. The fixes F1–F5 of HA2 are respected: sections of positive measure in Theorem 1.4(2); exact ranges in (3), (4); the wording on what the continuous transform can and cannot decide, with reference to Theorem 1.11 of [I]; published versions of the references; no slang.
7. Left out: the discussion of 7.1 and 7.3 of CA; wide cusps (BA 8.3); the numerical experiments.

## Points that a referee should check first

1. Theorem 5.2: the frame A = HO(I+F), estimate (5.7), and that the points between T(m) and T₀(m) are negligible; the mean over the cosets.
2. Corollary 5.3(1): (5.8), and the count of the wrong points with discs of radius 1/(2N).
3. Proposition 5.1, Steps 3 and 4: the use of (5.1) only for h ≤ x²/8, and Markov's inequality for each pair.
4. Lemma 6.1: uniformity in δ of the stationary phase estimate (6.2).
5. Theorem 1.5: B_(i+1) does not depend on M_(i+1).
6. Proposition 8.1: the period of τ_i, and that the horizontal segment lies in the interior.
7. Citations of the companion paper: Theorems 1.4, 1.5, 1.8, 1.10, 1.11 and Section 1.5 of version 4.

## Possible addition (not in draft 1)

`targets/lattice-lebesgue-general-2/paper_addition_B.diff` (09:58 PT) adds Section 7.1: for sets whose boundary has upper Minkowski dimension less than 2, the bounds for typical translates hold for all translates. The source `constructor_B.md` of the target has not been checked yet. The diff also adds the reference to Burgin and Mao, which the sheet already has.
