Curated by Paata Ivanisvili

# STATUS: paper/cauchy-planar-flat-surfaces

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Complex measures with vanishing Cauchy transform and planar flat surfaces". Version 1.0, 30 December 2026, 18:30 PT. Problem N054 (partial since 31 December 2026, 06:30 PT; from 22:17 PT on 30 December until then it was labelled solved, as an open-ended question, for all finite measures, `targets/cauchy-transform-zero-12/AUDIT.md`; when this paper became final, the label was "partial" because of the atoms. The theorems on the atoms, Theorems 3 and 4 of the sheet, are not proved in this paper). Target `targets/cauchy-transform-zero-8`. First of two papers; the second one is "Embeddings of planar flat surfaces, and when the surface determines the measure" (`paper/planar-flat-surface-embeddings`, cited as [II]).

| | |
|---|---|
| Pages | 51, 32 references, three figures, `amsart` |
| `main.tex` | md5 `2c505ed8818be2f5af2be570b3312522` (version 1.0 before the dated notes of 31 December 2026: `4c799aa8a90cb043bebbae57d1cc0cd2`; version 0.9: `4ddee485b9c42e20d076bf1998c74278`) |
| `main.pdf` | md5 `23d6a6560d59bcc9c1f037265493446c` (contains a time stamp, changes with every build) |
| `AUDIT_paper_1.md` | md5 `87540cecadf615e71077d02739936548`; fatal 0, major 0, minor 8, cosmetic 9 (programs: `code_audit1/`) |
| `AUDIT_paper_2.md` | md5 `bee5a44fa97abbb9fcb033e61bc43962`; fatal 0, major 0, minor 10, cosmetic 7 |
| Sources | version 2 of the two constructor texts with their corrections (`constructor_1.md`, `constructor_2.md` in the target folder), and Sections 3 to 5 of `targets/pv-cauchy-measures-3/constructor_A.md`; hostile audits and independent reconstructions: `AUDIT.md` in the target folder |

**31 December 2026, 00:07 PT: dated notes on a later result.** Places: Section 1.4 ("What is not given"), the last paragraph of Section 13, and the list of references ([III]). The paper left open which surfaces with ends have a balanced embedding. If all ends are isolated, with the branch constant near them, this is answered in the third paper, "Point masses in Nazarov's question on vanishing Cauchy transforms: isolated atoms" (`paper/cauchy-isolated-atoms`, version 1.0, FINAL); for several components in general see Theorem 4(g) of the sheet N054. The paragraph "Added on 2026-12-30, 22:17 PT" at the end of this file says that the paper is not changed; this was true until these notes. Nothing else is changed: no statement, no proof, no number (all 178 labels compared), still 51 pages. The two paper audits were made before these notes; the paper stays FINAL. Exact texts: `REVISIONS.md`.

Both auditors derived all proofs again. They found no fatal and no major point; the minor gaps in proofs are closed (table below). No number of a theorem, lemma, remark, equation or section has changed (all 178 labels compared), and the list of references is the same. The merger is auditor 1. Exact texts of all changes: `REVISIONS.md`.

## Results
1. Theorem 1.1. The finite complex measures without atoms whose Cauchy transform vanishes almost everywhere with respect to the measure are given, up to a factor of modulus 1, exactly by a planar flat surface with a half-turn that has at most one end, a sign of finite variation on it, and a conformal embedding into the sphere that sends the end to infinity.
2. Theorem 1.2. With atoms the same data with countably many ends give exactly the measures that solve the equation off their atoms. The data are unique for all but countably many directions. At every atom one equation remains.
3. Theorem 1.3. What is free: every sign of finite variation is allowed; two embeddings differ by a map that is holomorphic and injective where the square of the Cauchy transform is holomorphic; they differ by a Moebius map if the support lies on a closed connected set of locally finite length.
4. Theorem 1.4. The equations at the atoms say that all ends have the same balance point, and that a limit exists. This is not a condition on the surface and the sign alone.

**Not claimed:** which surfaces with two or more ends have a balanced embedding; a list of all embeddings of a surface; a test for a given measure (Section 1.4 and the end of Section 13). New in the introduction, asked for by the coordinator: no Borel condition on the surface and the sign decides whether there is a balanced embedding (Theorem C2 in `targets/cauchy-transform-zero-10`). This is announced only; the proof will be in a separate paper.

## The fixes ("1.7": audit 1, issue 7; "2.3": audit 2, issue 3; numbers of the changes as in `REVISIONS.md`)
| Issue | Kind | Change | Place in version 1.0 |
|---|---|---|---|
| 1.8; 2.9 | minor | 5, 43 | Remark 12.3 (false in version 0.9 without its hypotheses: no atoms, total mass 0), Section 1.4 |
| 1.3 | minor | 10, 11, 12, 14, 15 | Lemma 2.8(b), now a little weaker; Propositions 3.1 and 3.2(a), where it is used |
| 2.1 | minor | 25 | Section 9.7: the subsequence is fixed before the sets T and Sigma are chosen |
| 2.2; 1.7 | minor | 27, 28, 31 | proof of Proposition 10.2: orbits that tend to other atoms; "all other curves" |
| 2.3 | minor | 29, 30 | proof of Proposition 10.2: which closed curves are used |
| 2.4; 1.7 | minor | 32, 33, 34 | proof of Proposition 10.2: the orbit enters the disc on the sheet 1 |
| 2.5; 1.7 | minor | 35 | proof of Proposition 10.2: the crossing comes after the beginning of the half-orbit |
| 1.6; 2.O2 | minor | 24 | Section 9.5: Ambrose and Kakutani for an infinite measure, by a change of time |
| 1.5 | minor | 18, 21 | Section 7.5 and Lemma 9.1: flux and dv, the points on other lines |
| 1.4; 2.6 | minor | 17 | proof of Lemma 6.4(c) |
| 2.16 | minor | 42 | Section 12.3: good radii for the flows of an arbitrary item |
| 1.1; 2.13 | minor | 2 | Section 1.1: the quoted sentence of Jaye and Nazarov is about non-negative measures |
| 1.2 | minor | 9 | after Definition 2.1: what the example in [II] shows |
| 2.10; 1.13 | minor | 44 | Remark 12.6: the ends are infinity and the atoms |
| 2.12; 1.14 | minor | 6, 7 | Section 1.5: the proof is described as it is |
| 1.9; 1.10; 1.11 | cosmetic | 20, 22, 36 | Section 8.2, proof of Lemma 9.4, Section 11.1 (Step 1) |
| 1.12 | cosmetic | 40 | Example 12.1: the sign |
| 1.15; 2.14 | cosmetic | 8, 16 | Section 1.6, proof of Lemma 6.1: [Glue] and [Ran] are cited now |
| 1.16; 1.17; 2.15 | cosmetic | 26, 41 | head of Section 10 (two meanings of A_j); Section 12.3 (a set of one point) |
| 2.7; 2.8; 2.11; 2.17 | cosmetic | 38, 37, 13, 1 | Section 11.3; Section 11.1 (Step 4); proof of Proposition 3.1; abstract |
| 2.O1; 2.O3; 2.O5 | optional | 23, 19, 39 | proofs of Lemma 9.4(ii) and Proposition 7.2, Section 12.1: one half sentence each |
| audit 2 of Paper II | minor | 4, 45 | Sections 1.4 and 12.6: [II, Theorem 1.3] is about typical solutions without atoms and typical solutions off their atoms; for typical solutions with atoms nothing is known |
| coordinator | new | 3 | Section 1.1: one sentence, see above |

**Two texts for one place.** Taken from audit 1: 8, 24, 28, 31, 40, 41, 43. From audit 2: 2, 5, 6, 7, 27, 29, 30, 33. Combined or worded by the merger: 13, 15, 16, 17 (the reason of audit 1, r_* <= 1 from audit 2), 19, 22, 23, 32, 34, 35 (audit 1, without a second appeal to Cauchy's theorem), 39, 44. In 22 the exceptional set of T_n^* is now at most a third of omega_1 r, not omega_1 r, so that the choice of t_- and t_+ is possible for all omega_1 < 1; the constant in the choice of k is free, so this costs nothing. Changes 32 and 34: the orbit of phi^n does not meet the charges near the circle c for most x, because the circle carries no charge; so it is on the sheet 1 when it enters. These wordings were read by the merger only.

**Not applied, all optional.**
- Audit 1, 4.1 (one more half sentence in Section 1.4 on two ends): the coordinator allowed only one new sentence in the introduction. Example 13.6 contains it.
- Audit 1, 4.2 ((S4) follows from the other conditions for planar surfaces): the paper has no proof of it.
- Audit 1, 4.3 and 4.5; audit 2, optional 4 (other letters, a list of notations): this would change many formulas after the audits. Change 26 names the one letter with two meanings in neighbouring sections.
- Audit 1, 4.4 (a reference that is not needed in Section 9.3): harmless.
- Audit 1, issue 7, two of its texts (the charges in the proof of the claim; the changes of the sheet): settled by the changes 27 and 32 to 34, which follow audit 2.

## Who read what
Both auditors derived the parts that nobody but the author had read before version 0.9: Section 10; Lemma 9.4(ii), Section 9.5, Lemma 2.7(c), Lemma 4.4; the limits alpha_j in Section 7 and Cartan's lemma in Section 6; Step 4 of Section 11.1; Sections 12.4 and 12.5; Examples 13.5 and 13.6. Auditor 2 had audited one part of the constructor texts (R3), and two of his repairs are in Lemma 9.4 and in Lemma 9.5(b), (c); for these places auditor 1 is the independent reader. After the merge every changed place was read again in the PDF by the merger.

## Sources that were not opened
[AFP], [AK], [CMM], [Fal], [Fe], [Fu], [GT1], [GT2], [He], [Hel], [MM], [MS], [ON], [Str], [To], [TV] by auditor 2; auditor 1 knew the statements that are used and compared the data of the journal papers with the Crossref data base. What is used is standard. One place should still be looked up in a library: Section 4 of [MS] (triangulation of a flat metric with cone points), used in the proof of Proposition 12.2; [Th, Proposition 3.1] has the same argument for positive curvature. The companion papers [S], [Z], [At], [Co] were compared with their final versions; their proofs were not checked here.

## Sheet N054
Not changed. It says "Papers with the proofs of Theorem 2 are in work"; this is out of date as soon as both papers are in the repository (see `CHANGES.md` of the merge). *19:47 PT:* the sheet names both papers since 19:40 PT (commit c8250e3c6).

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no box that is more than 1.4 pt too large.

## Older record (version 0.9, `PAPER_STATE.md` of the author, shortened)
Text written on 30 December 2026, 14:05 to 15:07 PT; 50 pages, `main.tex` md5 `4ddee485b9c42e20d076bf1998c74278`. Sections 1 to 4, 6 to 9, 11 and 12 come from the first constructor text, Sections 1, 4 to 7 and 9 to 13 from the second one, and Section 5 mainly from `targets/pv-cauchy-measures-3/constructor_A.md`. Changes against these texts, all in proofs: Section 10 (no lemma on recurrent orbits; (N) by the chain rule), Cartan's lemma with proof in Section 6, Privalov's theorem quoted from [Co, Lemma 10.4], the triangulation in 12.4, the levels in 12.5. In an own reading before the audits the author added pairs to Lemma 2.7(c), used closed discs in Lemma 4.4, and rewrote the proof of Proposition 10.2.

**Added on 2026-12-30, 22:17 PT.** Section 1.1 and the end of Section 12 of the paper leave open which surfaces with ends have a balanced embedding. If all ends of a connected surface are isolated, there is a criterion (Theorem 4 of the sheet N054; `targets/cauchy-transform-zero-12/AUDIT.md`); in general no Borel condition decides it (Theorem 3(a) of the sheet; `targets/cauchy-transform-zero-10/AUDIT.md`). The introduction also says that there is no test that tells whether the components of a surface have embeddings with disjoint images. If all ends are isolated, or if there are no ends, there is one now (Theorem 4(g) of the sheet; `constructor_B_components.md` in the same folder): if there are at least two components, all of them open almost everywhere, and no ends, such embeddings exist if and only if every component has a bounded embedding; in general it is a criterion on all components together. The paper itself is not changed.
