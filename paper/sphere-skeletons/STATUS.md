Curated by Paata Ivanisvili

# STATUS: paper/sphere-skeletons

Status: FINAL (version 3: both paper audits ACCEPT WITH FIXES, all fixes applied; version 3.1 adds one short proposition, checked by a second reader: VALID WITH FIXES, all fixes applied; see the next section)

## Version 3.1 (15:07 PT, corrected at 16:26 PT, 29 December 2026): the bound 2N − 4 for the number of local maxima is attained for every N ≥ 6; correction of the numerical section, credits

**What was wrong.** No theorem was wrong. But the abstract, Theorem 1.7(d), the sentence after the table in Section 12 and Question 13.3 gave the impression that M = 2N − 4 occurs only for N = 3, 4, 6, 12. The numerical search had missed the maximum for N = 7 (it has 7, the true value is 10) and for N = 8–11 and 13–20.
**New.** Proposition 7.1 (Section 7.3): for every N ≥ 6 the two poles and a regular (N − 2)-gon on the equator form a Morse–Smale configuration with 2N − 4 maxima and 3N − 6 saddles; the skeleton is the prism. New parts: Theorem 1.9(e); Theorem 1.7(d) for all N ≥ 6; a third row in the table of Section 12. Question 13.3 is restricted to N = 5 and to the list of the maps with 2N − 4 vertices. The numbers of all statements and equations are unchanged; the old Sections 7.3 and 7.4 are now 7.4 and 7.5.
**Credits.** Aulbach, Markham and Murao (New J. Phys. 12 (2010)) for N = 7; Aulbach's thesis (2011) for large N, and Conjecture 23 there, which is contained in Remark 5.6(a); Rhie (2003) for the model of the computation; Lodge–Luo–Mukherjee (2022), Geyer–Hlushchanka (version 5, 2026) and McKay (2022) on critically fixed anti-rational maps. Seven new references.
**Checks of Proposition 7.1.** Two derivations by two readers of this project: `catalog/recheck/sweep_2026_12_29_older/notes_E.md`, block N069 (searcher), and the printed proof, written independently in other coordinates; numerical count of the critical points for N = 5,…,21 (agrees). **Second reader:** `SECOND_CHECK_bipyramid.md` md5 7ec44138dce3e68c5946aeaff6cb3f99, **VALID WITH FIXES**: first a blind proof (a third derivation) with an own numerical test for N = 5,…,12 (critical points, types, both graphs), then a line-by-line reading of Section 7.3, of all changed places of version 3.1 and of the quoted sources. He read `main.tex` md5 `0f62df062cdb96a5a53674f10e64c752`. All his fixes were applied at 16:26 PT: one outdated sentence at the end of Section 1.1 ("attained for N = 3, 4, 6, 12"), one incomplete reference in Section 12, credits to [AMM10] in Section 1.7 (its Theorem 1 has the bound 2N − 4 for N ≥ 4 and states with nonnegative coefficients; it also has 2N − 4 points for N = 4, 6, 12), and the wording of the duality in Section 7.3. Added by the writer: the exception in the sentence on Conjecture 23 of [Aul11] now reads "up to a rotation" (example: the points i, i, −i, −i give nonnegative coefficients and a whole circle of maxima). The two paper auditors of version 3 have not read version 3.1. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `7c454e16aa73dfbcb569450f8868e51b`, `main.pdf` md5 `ecbc0fdb570066c674e11ac87d5f25d5`, 46 pages (version 3: 44). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `4bad7168942ba66543cf07d4c0db91fb`, `main.pdf` md5 `330954c8895811f335b26f266b57c1c5`; the md5 sums and page numbers further below belong to it or to older versions.

## Version 3

Version 3, 22 December 2026, 04:11 PT.

- Title: "Skeletons of gravitational allocation for random points on the sphere", 44 pp. Problem N069 (Nazarov, Sodin and Volberg, Question 12.6).
- `main.tex` md5 4bad7168942ba66543cf07d4c0db91fb, `main.pdf` md5 330954c8895811f335b26f266b57c1c5 (changes with every build). Four pdflatex runs; no errors, warnings, undefined references, overfull or underfull boxes; no auxiliary files here.
- Paper audits of version 3 (audited `main.tex` md5 10a062aca26d7f8357bb91f1690e4d29, 42 pp.): `AUDIT_paper_1_v3.md` md5 9dcbfe820e7c876c066b559c5f9a402b, ACCEPT WITH FIXES (3 minor); `AUDIT_paper_2_v3.md` md5 ed6b24422b9300520848a84b8d62f2c3, ACCEPT WITH FIXES (11 minor).
  Findings 1 and 3 of audit 1 overlap with m1 and m8 of audit 2. The answer to every finding: `REVISIONS.md`, last section.
- Two additions were made at the merge, both found by the paper auditors:
  - **Theorem 1.12(d) and the new form of (c)**: the constant 2π is best possible, and for spherical caps the theorem holds exactly up to the area 3π. Question 13.4 of the draft is answered and removed. Proof of paper auditor 1; second reader (every step) and an independent second proof: `SECOND_CHECK_sharp_area.md` md5 feb4cfc429eb825d875b03da9fcaa646, VALID; checked once more by the writer.
  - **Remark 9.1**: a Morse–Smale configuration of four points with a vertex of degree two. Proof of paper auditor 2; checked completely by the writer: `SECOND_CHECK_optional.md`, part A, VALID.
- Version 2.1 (34 pp., `main.tex` md5 1b3e96fe8ac357b976d45b2a1213bb2e): `git show 6cd191ba:paper/sphere-skeletons/main.tex`; its status file is `STATUS_v2.md`. `AUDIT_paper_1.md`, `AUDIT_paper_2.md`, `AUDIT_paper_*_v2.md`, `code_audit1/` and `code_audit*_v2/` belong to versions 1 and 2.

## 1. What has been checked, and how often
"Checked twice" = hostile audit and independent blind reconstruction of the statement, both positive. The proofs of Sections 8, 9, 10 and of Corollary 11.15 were read line by line by both paper auditors of this version. Sections 2–7, 11 and 12 are the text of version 2.1, which passed two paper audits; they were compared with it and read again for consistency. The two additions made at the merge were read by the persons named above, not by the other paper auditor.

| Paper | Checks of the statement before the paper audits | Printed proof |
|---|---|---|
| Theorems 1.4(a)–(e), 1.7, 1.8(a),(b), 1.9, Propositions 1.5, 1.6, Corollary 3.2, Sections 2–7 | target `sphere-skeletons`, checked twice or as listed in `STATUS_v2.md`; two paper audits of versions 1 and 2 | text of version 2.1 (edits: `REVISIONS.md`) |
| **Theorem 1.8(c)**, **Theorem 1.10(a)** (three points) | target `skeleton-sphere-three`: audit VALID, blind VALID. **Checked twice** | 1.10(a): the constructor's proof, written in the chart with the critical point at infinity; 1.8(c): Section 4 of the audit report |
| Theorem 1.10(b) with the description of G_A; three points on a great circle (Lemma 10.5); Remark 10.6, first part | each has two readers: the hostile auditor and the blind reader of `skeleton-sphere-three` | Sections 10.3 and 10.4; Section 3 of the audit report |
| **Theorem 1.12(a), (b)**, Proposition 8.1, Theorem 1.12(c) for area > 3π | target `skeleton-sphere-pendant`: audit VALID, blind VALID | the constructor's proof of the inequality; Neumann function as in `paper/skeleton-topology`, Section 2 |
| Monotonicity along geodesics in 1.12(b); Lemma 8.3; Proposition 8.4 for C¹ boundary; Remark 10.6 (second part) | none | both paper auditors: complete and correct |
| **Theorem 1.12(c) for area ≤ 3π, (d)** | – (added at the merge) | see above: author, second reader with an own proof, writer |
| **Theorem 1.11** (all configurations with nondegenerate critical points) | Theorem 3 of the target (Morse–Smale case): checked twice; supplement S1: second check VALID (`second_check_S.md`, 03:29 PT) | Section 9.2 follows S1 |
| **Theorem 1.13(a), (b)** | supplements S2, S3: second check VALID; other proofs of similar statements in the target `skeleton-sphere-general` | Sections 9.3 and 9.4 follow S2 and S3 |
| **Remark 9.1** | – (added at the merge); the statement follows also from claim 4 of `skeleton-sphere-general` (checked twice, other proofs) | see above: author and writer |
| Theorem 11.14 and the rest of Section 11 except Corollary 11.15 | version 2: target `sphere-skeletons`, checked twice; two paper audits | text of version 2.1 |
| Corollary 11.15 | Lemma 6 and Section 6.2 of the constructor's file: audit VALID | Section 11 |

## 2. Where I deviate from the texts of the audits
1. *Audit 2, m2.* The replacement text is not used: the new proof of Theorem 1.12(c) (audit 1) replaces the passage and covers both directions. Finding 2 of audit 1 is settled in the same way.
2. *Audit 2, m6.* The sentence on [Iva3, Proposition 2.5(c)] is adapted to the new parts (c) and (d); in the list of new results "(b)" is now "(b),(d)".
3. *Audit 2, optional diff 1* (area slightly less than 3π) is not used; it is contained in Theorem 1.12(d).
4. *Audit 2, optional diff 2.* "We do not know whether the open sets contain Morse–Smale configurations" (N ≥ 5, and loop saddles) is replaced by "our proof does not show that …", because the target `skeleton-sphere-general` proves such statements (item 3 below).
5. *Section 13, after Question 13.2.* "For 4 ≤ N ≤ 12 we do not know the answer" is replaced by "The case 4 ≤ N ≤ 12 is not treated here", because there is a proof for N = 12 (item 3 below).

## 3. Results of this project that are not in the paper
- `targets/skeleton-sphere-general/AUDIT.md` (checked twice, on the sheet N069): all skeletons with one vertex; for every N ≥ 4 a Morse–Smale configuration with a vertex of degree two; for all large N Morse–Smale configurations with an isthmus, and every finite plane multigraph as a part of a skeleton. No sentence of the paper contradicts them.
- Loop saddles for N = 12 (`targets/skeleton-sphere-pendant/second_check_S.md`, Section 5): one proof, one complete check (`SECOND_CHECK_optional.md`, part B). Not on the sheet and not in the paper: the final version says that the case 4 ≤ N ≤ 12 is not treated.

## 4. Open questions in the paper
Section 13: genericity for N ≥ 4; which maps occur for N ≥ 4; for which N loop saddles occur; Morse–Smale configurations with 2N − 4 = 6 maxima for N = 5, and the maps with 2N − 4 vertices (version 3.1); the local structure for many points.

## 5. Sources (md5)
`targets/skeleton-sphere-pendant/`: `constructor_A.md` 410dbf4a87a0da2ea6be6452e6940672, `audit_hostile_A.md` b82557e5005749d4048f43a6cc60f7d5, `blind_reconstruction_A.md` 24b093d9a27ba4d870fab521ddaa92b8, `second_check_S.md` e82cc7e1873eecfeafaa59fa0b945822.
`targets/skeleton-sphere-three/`: `constructor_A.md` 34037ab246b70103d1aa9506ef0ce7a9, `audit_hostile_A.md` c1fbe3f1c4dcf52668386c9148154105, `blind_reconstruction_A.md` edec6760eba304f13b11ded5d7cf3beb.
`targets/sphere-skeletons/`: as in `STATUS_v2.md`. `paper/skeleton-topology/main.tex` (for the citations [Iva3, …]): md5 73f2d6017759727cc1a5d3f179ec8906.
Diffs used: `code_audit1_v3/fixes.diff` fc515fcc248e739b7664c3465fc59ad0, `code_audit1_v3/optional_sharp_area.diff` 7a87aeaae339ee8be0a19f4233b497ba, `code_audit2_v3/fixes.diff` 12ee2e30a7b2611238fec26b8d677ade, `code_audit2_v3/optional_2.diff` 4781c87961eb3ca0e806e4489e5575ad.

## 6. Literature
New at the merge, each checked at the source: [GMV93] Theorem 2.1 and the remark after it (text at Numdam); [JJT88] Example 3.1 (text); [Tyu15] Section 3, the quoted words (arXiv); [Mar87], [STW88] (bibliographic data at Numdam and Crossref; content as on the sheet N069). The theorem numbers of [Pom92] were confirmed by both paper auditors through texts that quote the book; the book itself was not available.

## 7. Numerical tests
By the writer (not in the repository): 1500 random triples (ends of all separatrices, positions of the saddles and maxima), 57 triples on a great circle and 278 isosceles triples; Section 9.3 for N = 4, 5, 6, 9, 20 and Section 9.4 for N = 13,…,30; Remark 9.1 for three values of η and two perturbations; Theorem 1.12(d) for two shifted sectors (areas 3.183π and 3.255π). By the paper auditors: `code_audit1_v3/`, `code_audit2_v3/`. No deviation. `code/` is unchanged (exact checks for Sections 5–7).

## 8. Consequences elsewhere
- `paper/skeleton-topology` (version 3, final) cites this paper only with the sentence "Partial answers are given in [Iva3]" (its Section 12(4)), which stays true. The sentence on simply connected domains of the sphere may be restored there, now with the remark that the area 2π is best possible (this paper, Theorem 1.12(b),(d)); it is not necessary.
- The new credit [GMV93] is even closer to the planar theorem of `paper/skeleton-topology` (Theorem 1.5 there, for all simply connected domains of finite area). A tested proposal for that paper: `/tmp/coord/N068_note_for_paper_skeleton-topology.diff`.
