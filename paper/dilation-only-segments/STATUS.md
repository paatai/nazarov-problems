Curated by Paata Ivanisvili

# STATUS: `paper/dilation-only-segments`

Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)

**Later result (30 December 2026, 07:01 PT; the paper stays FINAL and is not changed).** The sharp inequality follows from the dimension-free one for all convex bodies in all dimensions, already from the one for discs in the plane (`paper/dilation-averages`, version 1.0, final; `targets/dilation-averages/AUDIT.md`). In this derivation the dimension-free inequality only returns averages of the definition of A_δ, and it can be left out; the exponent 1/n comes from the known proof by localization in dual form. N104 was labelled solved, as a remark about a method, from 06:53 PT to 10:26 PT on 30 December 2026; then it was set back to partial, because this derivation does not need the dimension-free inequality; since 12:21 PT it is solved by another derivation, see the last note of this file. The derivation uses maps that are not affine and a limit, so it is outside of the class of this paper: Theorems 1.2 and 1.4 stay as they are. Remark 6.1 has a derivation for one pair; now there is one for all pairs.

- **Title:** On deriving the sharp dilation inequality from the dimension-free one: through affine maps, other bodies do not help unless they look like segments. **Version:** 1.1, 03:06 PT, 30 December 2026 (1.0: 02:16 PT the same day). **Pages:** 12, 9 references, `amsart`.
- **Problem:** N104 (Bobkov and Nazarov 2007, Section 1, p. 55). The label of N104 was partial when this version was written; see the notes on later results.
- **Target:** `targets/dilation-self-improvement-2/`.
- **Compilation:** `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, one overfull vbox of 2.8 pt.

| File | md5 |
|---|---|
| `main.tex` | fe87b0d7c07577cbe541b548f44a5eda (version 1.0: 78b2502391b93af9e69b40a7f7e67d79) |
| `main.pdf` | changes with every build |
| `AUDIT_paper_1.md` (0 fatal, 1 major, 3 minor, 3 cosmetic) | da4e509bda36a1b8d423fa8cbdc6d046 |
| `AUDIT_paper_2.md` (0 fatal, 1 major, 3 minor, 3 cosmetic) | 73a4391732fa5e4ba39a5d426db1ad40 |

Programs of the audits: `code_audit1/` (test of the insertion in Remark 6.1, written during the merge), `code_audit2/` (in the report: `n104_AUDIT_paper_segments_2_code/`); evidence only.

## Fixes

"1.2" means change 2 of audit 1, "2.S1" its analogue on the sheet in audit 2, "2.o3" the optional item 3 of audit 2, "P1" to "P3" the three remarks of the panel readers of the second vote. No theorem, no definition and no constant was changed; in Lemma 2.2 the words "possibly unbounded" were added (the lemma was used and proved in this sense). No number was changed: all 59 labels were compared with version 1.0; the only new number is Remark 6.1.

The one major issue is the same in both audits. Theorem 1.4 is about finite families that are fixed before A. Version 1.0 said also that an instance may be chosen after A, and that the way of the Brunn–Minkowski inequality does not exist in the class. For applications that are chosen after A only Theorem 1.2(b) says something, and one application to a segment is then enough.

| Issue | Where | What |
|---|---|---|
| 1.1a = 2.1a | abstract | the finite family is fixed before A; applications with one copy may be chosen after A |
| 1.1b = 2.1b | Section 1.1, end | the same |
| 1.1c, 2.o1 | Section 1.3, after (1.6) | the one application for the Brunn–Minkowski inequality depends on the given sets |
| 2.1c | Section 1.4, end | why "fixed before A" is necessary; what the one instance for n = 1 gives and what it does not give |
| 1.1d = 2.1d, 2.1g, 2.o2 | Section 1.5 | meaning of the theorems rewritten (text of audit 2) |
| 1.1e = 2.1e | Section 6.1 | an instance chosen after A: only in Theorem 1.2(b), with the reason |
| 1.2 | Section 6.1 | limits: only for instances that are not w-degenerate |
| 2.1f | Section 6.2, (1) | several copies, chosen after A: not covered |
| 1.3 = 2.2 | Section 1.1, after (1.2) | credit for Borel sets: [BN, Theorem 1.1], [Fra, Theorem 1] |
| 2.3 | Section 1.6 | what [DF] contains |
| 1.o2, 2.4a, 2.4b | Section 1.5; Section 6.2, (5) | in which sense the localization proof is Theorem 1.2(a) |
| 1.5 | Section 1.4 | T has a positive radius |
| 2.5 | Section 5.3 | open intervals J_i |
| 1.6 = 2.6 | Section 6.2, example | open ball W |
| 1.7 = 2.7 | `code/test_three_intervals.py`, line 2 | number (2.4) |
| 1.o3, 1.o5, 2.o3, 2.o4 | Lemma 2.2; Section 6.1; (4.7); Section 1.6 | J may be unbounded; open convex sets; two lines; reference for Payne–Weinberger |
| 1.1f, 1.1g, 1.4, 2.S1 to 2.S5 | sheet N104 | see `CHANGES.md` of the merge; also `problems.yaml` and the notes |
| P1 | title; Section 1.5 | "through affine maps", "unless they look like segments" |
| P2 | Section 1.1 | our question is narrower than the words of Bobkov and Nazarov (one sentence) |
| P3 | Remark 6.1; one sentence each in the abstract, Section 1.5 and Section 6.2, (3) | the insertion of a ball at the apex |

**Remark 6.1 is new and was in neither audit.** The idea is by reader H of the second vote (`catalog/recheck/panel_N104_H.md`): insert a ball at the apex of the sector, as one inserts a long interval for n = 1. The merger is its second reader. He found the argument correct and wrote the proof in the paper: a compact subset of K∖A is covered by small cubes with no face in a plane through 0, so that no direction is exceptional; the core condition for large R follows from the convexity of the norm along a segment; then (1.1), R → ∞, and Jensen's inequality. No third person has read this written proof. It uses core points that are known only after A, and a map that is not affine, so it does not contradict Theorems 1.2 and 1.4. It shows that outside of the class a derivation exists for the pair (C, K).

**Not applied, or in another form.**
- 1.o1 (title: "applications to other bodies"): the wording of the panel (P1) was taken.
- 1.o4 (C_p does not depend on k): the text says already on what C_p depends.
- 2.o5 (last page with one reference): layout only. The paper has 12 pages now, the last one has two references.
- Where both audits had a text for the same place, the clearer one was taken: for the abstract, Sections 1.1, 1.4, 1.5 and 6.2 that of audit 2, for limits and T that of audit 1.

## Older records (version 1.0, shortened)

What is new compared with `paper/dilation-from-dimension-free`: Theorems 1.2(b) and 1.4 and the example for cores that depend on A (Section 6.2).

| Part | Source |
|---|---|
| Theorem 1.2(a), case n = 1 (Section 3) | the same in the text of the constructor and in the blind reconstruction |
| Lemmas 2.1, 2.4; Section 5 | constructor, Lemmas 3 and 4, 6.1, 6.3, 6.4 |
| Lemma 2.2; Remarks 2.3, 4.2(b) | blind reconstruction, Lemma 2 and Section 9 |
| inequality (2.4), Lemma 2.5, Section 4.1; Section 4.2 in its present form | integrator; checked for the first time in the two paper audits (every step derived again, no gap) |
| Remark 5.2, products and example in Section 6 | hostile audit, fixes 1 and 2 |

Sources: `constructor_S.md` (md5 9b5556031afbf7728d8e6db292ab3e6d), `blind_reconstruction_S.md` (195f154be69987a23ab2ddac740da63a), `audit_hostile_S.md`. A random test of (2.4) (168,780 triples of intervals, no violation) is evidence only. All checks were made by automated readers.

**Later result (30 December 2026, 12:21 PT; the paper stays FINAL and is not changed).** N104 is **solved, the answer is yes**, since 30 December 2026, 12:21 PT (commit d4d7849f9; votes 3 of 3, `catalog/recheck/panel_N104_v4_A.md` to `panel_N104_v4_C.md`), by a new theorem: `targets/dilation-self-improvement-3/AUDIT.md`. (1.1), used for half-space cuts of convex bodies in all higher dimensions, gives the Brunn–Minkowski inequality for convex bodies with the exponent 1/n, by a change of scale; the known reduction to segments then gives (1.3). For the volume alone the Brunn–Minkowski inequality can take the place of (1.1); for homogeneous measures on cones (1.1) in all dimensions is necessary and sufficient. New paper: `paper/dilation-homogeneous` (draft). In the new derivation (1.1) is not applied to preimages of A, so it lies outside of the class of this paper. No theorem of this paper changes.
