Curated by Paata Ivanisvili

# AUDIT — target `dilation-self-improvement-2` (problem N104, text S; 30 December 2026, PT)

**Subject.** Bobkov and Nazarov (2007, p. 55) on the passage from the dimension-free dilation inequality (1.1) to the sharp one (1.3): "it is not clear whether one can go in the opposit direction". The sheet had: a derivation by a change of scale for n = 1; formal properties of A ↦ A_δ are not enough; a proof of (1.3) by localization. It named as open, for n ≥ 2, a derivation that applies (1.1) or (1.2) to other bodies and sets and uses the definition of the core. The text S is a negative theorem about such derivations.

## Verdict (02:12 PT, 30 December 2026): VERIFIED (hostile audit VALID WITH FIXES, blind reconstruction passed)

Text: `constructor_S.md` (frozen 01:29 PT). All fixes concern the description of the scope; no statement and no proof of a theorem was changed.

| Claim | Hostile audit | Blind reconstruction | Paper |
|---|---|---|---|
| Theorem 1(a): segments suffice | VALID | PROVED, level 1 | Theorem 1.2(a) |
| Theorem 1(b): one set A₁ = A₀∖(T∩B(x,ε)) satisfies the conclusions of all instances that are not w-degenerate on T; δ′ ≥ w if not full | VALID | PROVED, level 1 | Theorem 1.2(b) |
| Theorem 1(b), full instances without a condition on δ′ | VALID | PROVED, level 1 (Section 9, written before anything else was read) | Theorem 1.2(b), Section 4.2 |
| Theorem 2: finite families, several copies, any δ′ | VALID (M′ closed) | PROVED, level 1 | Theorem 1.4 |
| Case n = 1: one instance is sharp | VALID | PROVED, level 1 | Section 3 |
| Scope: 0.1, 7.2, 7.4–7.6 | TO BE FIXED | not asked | Sections 1.5, 6 |

## Files

| File | md5 | Content |
|---|---|---|
| `constructor_S.md` | 9b5556031afbf7728d8e6db292ab3e6d | audited text |
| `blind_statements_S_v1.md`, `_v2.md`, `blind_statements_S.md` | 29f21952…, fd3a1311…, 2708b0fe47e30824c570adb5f3d5ece5 | statements given to the blind reader (three versions) |
| `blind_reconstruction_S.md` | 195f154be69987a23ab2ddac740da63a | blind reconstruction, all claims, level 1 |
| `audit_hostile_S.md` | 38b0605230ee478bbff71a3a6daa6f85 | hostile audit, final version (01:49 PT); code in `audit_code_S/` |
| `constructor_S_additions.md` | 3b557a7075748bef3aa5656ff632f120 | optional Theorem 3 (bounded number of copies, infinite families). **Not audited, not used** |

## Fixes of the hostile audit

| Fix | Content | Carried out |
|---|---|---|
| 1 | new list of what is not covered; products are covered; example for cores that depend on A | paper 6.1, 6.2; sheet, header and "What is covered and what is not" |
| 2 | M′ need not be closed for one copy; fixed sets added everywhere | paper Remark 5.2; sheet, after Theorem B |
| 3 | "nothing of this kind works" is too strong | paper abstract, 1.1, 1.5; sheet header |
| 4 | infinite families: only with one copy of A, and δ′ bounded below if M′ ≠ ∅ | paper 1.4, 1.5, 6.1 |
| 5 | an instance may be chosen after A; limits | paper 6.1 |
| 6 | description of the earlier papers | paper 1.6; the sheet keeps its text on them |
| cosmetic | status line, intervals I_J | not needed in the new text |

Not used: Section 7 of the audit (maps that are not affine; no second reader). The paper names this class as not covered. Since version 1.1 its Remark 6.1 shows that with one such map, the insertion of a ball at the apex, and with cores that depend on A, inequality (1.3) can be derived for the pair (C, K). The argument is by reader H of the second vote; the reader who merged the two paper audits checked it and wrote the proof.

## Which proofs were taken

The two proofs have the same plan for Theorem 1(b) (needles are radial, carry exponential densities, and this contradicts log-concavity in polar coordinates), but different tools.
- From the constructor: test sets (his Lemma 4; shorter than Lemmas 3–5 of the blind text), needles by bisection (his Lemma 3, which also gives planes), the proof of Theorem 2 by planes.
- From the blind text: cutting the density on an interval (Lemma 2(b)); it replaces his Lemmas 1, 2 and 6.2.
- **New in the paper, in neither text:** (i) inequality (2.4) for three equal intervals, with Lemma 2.5 on thin cones. It replaces the classification of limit needles (constructor, Lemma 5 and first case of Proposition 7; blind text, Lemma 10 and Proposition 11). (ii) Section 4.2: for δ′ → 0 one adds a small ball to B₀ directly; the geometric contradiction is that of the constructor, the needles disappear.
So the theorems are verified in the sense of the two checks, but the written proofs in Sections 4.1 and 4.2 of the paper needed their own check. The integrator is the blind reader of this target, so two other readers made it on 30 December 2026 (`paper/dilation-only-segments/AUDIT_paper_1.md`, `AUDIT_paper_2.md`): both derived every step of these sections again and found no gap. Both found that the scope was described wrongly: finite families have to be fixed before A (row 5 of the table above is right only for one copy of A). Version 1.1 of the paper is corrected.

## Credits

Localization and needles: Lovász–Simonovits, Kannan–Lovász–Simonovits, Klartag. Borell's theorem. One-dimensional inequality: Nazarov–Sodin–Volberg. The proof of (1.3) by localization: Bobkov–Nazarov, Fradelizi. New as far as we can tell: the class of applications with cores known for all A, Theorems 1.2(b) and 1.4 of the paper, the example for cores that depend on A. No paper was found that discusses a derivation of (1.3) from (1.1).

## Status of N104

**Decided on 30 December 2026: partial.** Second vote: readers G and I "solved", reader H "partial" (`catalog/recheck/panel_N104_G.md` to `_I.md`); a change of the label needs 3 to 0. At the time of this record: not decided, three fresh readers decide; the sheet has two headers for this (`header_partial.tex`, `header_solved.tex`). All checks were made by automated readers.

**Added on 30 December 2026, 07:01 PT.** N104 is labelled solved since 06:53 PT, by a third vote (3 of 3): there is a derivation of (1.3) from (1.1) for all convex bodies in all dimensions, `../dilation-averages/AUDIT.md`. It uses maps that are not affine and a limit, so it lies outside of the class of this target. The theorems of this target do not change.

**Added on 30 December 2026, 10:27 PT.** N104 is partial again: the review of pull request #9 set the label back, because the derivation in `../dilation-averages` does not need the dimension-free inequality; see the end of `../dilation-averages/AUDIT.md`.

**Added on 30 December 2026, @CLOCK@ PT.** N104 is **solved, the answer is yes**, since 30 December 2026, @CLOCK@ PT (commit @COMMIT@; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `../dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. In the new derivation (1.1) is not applied to preimages of A, so it lies outside of the class of this target. The theorems of this target do not change.
