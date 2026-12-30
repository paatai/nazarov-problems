Curated by Paata Ivanisvili

# AUDIT — target `dilation-from-dimension-free-2` (N104, P051-Q1; second target on this problem; 22 December 2026, PT)

**Verdict (06:13 PT): VERIFIED, as a PARTIAL result.** Both checks passed. The question of the sheet is *not* answered: it stays open for n ≥ 2. (State of 22 December 2026. N104 is solved since 30 December 2026, 12:21 PT, see the last note of this file.)

## Files
| File | md5 |
|---|---|
| `constructor_A.md`, audited version (05:09 PT, constructor bc-2fd6303e) | e7ab5448481701650becb1291776c27c |
| `constructor_A.md`, with the errata (06:15 PT) | 716a9a862ed4689bfe19f6f1824f446b |
| `blind_statements_A.md` (extended version, 05:04 PT) | 2ab261a433b6a37b2eefe928a90882d0 |
| `audit_hostile_A.md` (final, 06:13 PT) | 0707649929da5aaa7e712df1cdf88e53 |
| `blind_reconstruction_A.md` (final, 05:30 PT) | 5f77382863ebc7d3c1e7f2e1ad8d6e7c |

## Claims
Theorem 1 (sharpness of (1.1) for one pair of sets, for all log-concave measures together); Theorem 2 (the operation A ↦ A^♯, items 1–7); Proposition 3 and Corollary 5 (the extension property (E)); Proposition 6 and the insertion argument (n = 1). On the sheet: Theorems 1, 2, 3 and the case n = 1.

## The two checks
- **Hostile audit** (bc-7bf0ad30; `audit_hostile_A.md`, final 06:13 PT): all proofs VALID; seven fixes, none changes an argument. Not accepted: "the question is answered: no without (E), yes with (E)", and "(E) is the only property that is missing". Accepted: partial result, adding (E) is *sufficient*.
- **Blind reconstruction, level 1** (bc-a1bc9d8f; `blind_reconstruction_A.md`, final 05:30 PT): all claims VALID with own complete proofs. They are different: explicit weights that are a one-dimensional trace of the extremal sets in dimension m → ∞ (instead of the Beta law), and bisection to needles (instead of the localization theorem). One correction to the statements file: Proposition 6 needs the inequality |A| ≥ |A^♭|^δ|K|^{1−δ} as a hypothesis (it is one in `constructor_A.md` and on the sheet).

## A false alarm in the audit
From 05:37 to 06:13 PT the verdict on Theorem 2 was suspended: a numerical test of the auditor gave quotients μ(A)/μ(A^♯)^δ of 0.985 and 0.981. Both were errors of the test (a coarse grid; test measures that never start at a left end point of an interval of the complement, where the supremum is attained), which made A^♯ too large. Exact test without a grid, n = 1 (`code_audit_A/exact_sharp.py`, outputs in `code_audit_A/output.txt`): 178 random sets, equality attained in each, smallest margin 0 up to rounding; the two most negative double precision values were recomputed with 60 digits and are positive (3·10^{−25}, 5·10^{−25}). The writer of the paper found the same independently with another program (`code_addendum_A/`).

## Fixes
1–7 of the audit: applied as "Errata after the audit" at the end of `constructor_A.md`; the sheet uses the corrected statements (|A^♭| > 0, measurable values, no claim of an answer, credit to Ball and Klartag, the remark that (1.3) is elementary for n = 1).

## What is covered by one check only
- The insertion argument for n = 1 (derivation of (1.3) from (1.1) by a change of scale) is not in the statements file; it was checked by the audit, not by the blind reconstruction. Its complete proof, five lines, is on the sheet.
- The remark on the sheet that A^♯ keeps [x,z) but loses x under prolongation (the splitting of (E) into (E0) and (E1), Section 2.5 of the audit) was found by the auditor and, according to the paper's `STATUS.md`, checked by the writer.
- `ADDENDUM_A.md` was not checked by anybody and is not recorded.

## Known and new
Known: (1.1), (1.2) (Nazarov–Sodin–Volberg), (1.3), (1.5) (Bobkov–Nazarov; Fradelizi), the localization theorem (Fradelizi–Guédon), the convexity of x/∫_0^x f for log-concave f (Ball; Klartag). New as far as we can tell (two literature searches, titles and abstracts): Theorems 1, 2 and 3 of the sheet.

## Open
(a) n ≥ 2: a derivation of (1.3) from (1.1) or (LC) that uses the definition of the core and does not repeat the known proof by localization. (b) κ < 0: the conjecture on level splittings of the first target. Not touched here.

## Recorded
Sheet N104 (6 pages), openness file `catalog/openness/D_convex.md` (one line), 06:20 PT, by the auditor bc-7bf0ad30 on instruction of the coordinator; auditor and recorder are therefore the same person, and there was no separate third reader. The paper `paper/dilation-from-dimension-free` was a draft at that time; it is final since 22 December 2026, 06:59 PT, and the sheet names it.

**Added on 30 December 2026, 12:21 PT.** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `../dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. Point (a) of the section "Open" above is answered in part: the new derivation uses (1.1) for bodies that are not made from A, but its second part repeats the known proof by localization. Point (b), the conjecture on level splittings, is still open; it is not needed. The theorems of this target do not change.
