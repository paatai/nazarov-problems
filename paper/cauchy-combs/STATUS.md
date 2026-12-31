Curated by Paata Ivanisvili

# STATUS: paper/cauchy-combs, version 1.2 (problem N054)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

This holds for both parts. Sections 1 to 12: audits P1, P2 of version 1. Section 13 and the new passages of the abstract and of Section 1: audits U1, U2 of the draft of version 1.2. Section 13.9 came in at the merge; it was read by two people, its author (U2) and U1.

"Positive measures with vanishing Cauchy transform and folded combs". **Version 1.2**, 30 December 2026, 08:31 PT, 50 pages, amsart, 33 references (31 before the dated notes), one figure. Complete proofs of all parts of Theorem 1 of sheet N054: (a) to (e) are Theorems 1.4 to 1.7 and Proposition 1.8, (f) is Theorem 13.2.

**30 December 2026, 23:23 PT: notes on later results.** Dated notes. Section 1.8, with references to it in Sections 12.2 and 13.7(4): if all atoms are isolated, there is a condition on the comb that decides whether it has a balanced embedding; in general no Borel condition does (Theorems 3(b) and 4(d), (e) of the sheet N054, no paper yet). Section 13.7(3) and (5): for typical solutions without atoms the embedding is unique up to maps z ↦ az + b, and s = 0 for typical ones with support in a given disc (`paper/planar-flat-surface-embeddings`, Theorem 1.3(b), final). One reference added, [PE]. The version number stays 1.2. No theorem, no proof and no number of a statement changed; the paper stays final. The new sentences were not read by the paper auditors; one more reader compared them with the cited theorems. `main.tex` md5 fa58ff81002a8e6074941b0dec9f3bfa (before: 82d350715b2d211a367831a5ecf2e3f5), `main.pdf` md5 f4f501acc4d3243fddfc5c4ca9a67bd7, 50 pages.

**31 December 2026, 00:35 PT: the note in Section 1.8 changed.** For isolated atoms the condition is in a paper now: `paper/cauchy-isolated-atoms`, Theorem 1.7. That in general no Borel condition decides it (Theorem 3(b) of the sheet N054) has no paper yet. One sentence changed, one reference added, [IA]. The version number stays 1.2; no theorem, no proof and no number of a statement changed. `main.tex` md5 e37e22f0d64f586e94829cfd5eb6b4e5 (before: fa58ff81002a8e6074941b0dec9f3bfa), `main.pdf` md5 03cd034f2f630a9b80e1189e3c89ac17, 50 pages. (The change itself is described at the end of this file since then. This paragraph and the new values in the table were added on 31 December 2026, 12:50 PT; until then the table had the values from before the change.)

| file | md5 |
|---|---|
| `main.tex` | e37e22f0d64f586e94829cfd5eb6b4e5 (with the dated notes of 30 December only: fa58ff81002a8e6074941b0dec9f3bfa; version 1.2 before the dated notes: 82d350715b2d211a367831a5ecf2e3f5; version 1.1: 15403ecb392cc8fec87a4d1041db444e; draft of 1.2: 46efba0d90af7c0c3aa62494b6073145) |
| `AUDIT_paper_1.md`, `AUDIT_paper_2.md` (P1, P2; version 1) | 3f795964324847aa2699e8fe37f45fda, 1155ce2c24c62bceb6d2b2b926a4f756 |
| `AUDIT_paper_U_1.md`, `AUDIT_paper_U_2.md` (U1, U2; Section 13 and changes 1 to 5) | f00ec8c77b272e2a1d4d538818bb76ae, 6d419ab5a575ce6193883376b8688bc4 |
| `READER_merge.md` (U1 on the two additions of U2) | 65e9d92b1f64a33749be76a6073f831f; programs in `code_audit_U1/` |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes. All labels of version 1.1 and of the draft of 1.2 have the same numbers. Exact texts of all changes: `REVISIONS.md`.

## Result of the audits of Section 13

U1 is the first auditor of version 1, U2 another reader. Both derived every proof of 13.1 to 13.8 again, independently, and answered the nine points to attack. **No fatal and no major issue.** All numbered statements are true as printed, and all proofs are complete. Both checked that nothing else had changed against version 1.1.

| place | U1 | U2 | what was corrected |
|---|---|---|---|
| 1.8, new paragraph | c2 | 2, 4 | "unique" up to maps az+b; there are two sufficient conditions for supports that are not compact |
| 13, first paragraph | c1 | 3 | (T0) was missing; what the minimum problems decide |
| 13.1 | | 5 | where the set Z(Omega) is defined |
| 13.5, first sentence | m1 | 1 | "no level with only one class" was false; S is not a class |
| Proposition 13.6, Step 2 | | 3.1 | half a sentence on (W3) for unbounded J |
| 13.7(1) | o1 | 3.4 | capacity 0 does not decide; answered by Proposition 13.9 |
| 13.7(2) | o2 | 3.2, 3.3 | more embeddings, and all values of a_1(Z); Proposition 13.8 |
| 13.8, credits; references | m2 | | the way by a minimum problem is due to Hilbert (1909) and Courant (1911) |
| 13.8, omitted area | | 3.3 | [AB, Section 3]; equality for (P+Q)/2 |
| 13.9 | | 3.3, 3.4 | new: Propositions 13.8 and 13.9 with proofs |

Where the two reports had different texts for one place, the text of U2 was taken. Every changed place was read again in the compiled PDF.

**Section 13.9.** *Proposition 13.8:* (P+Q)/2+lambda(P-Q)/2, |lambda|<=1, is an embedding for every such comb and omits the area (pi s/2)(1-|lambda|^2). So the bound of 13.8 is attained, and s=0 if and only if no embedding omits a set of positive area. *Proposition 13.9:* a closed set K of length 0 and capacity 0 with s>0. Author of both and of both proofs: U2. Read and derived again: U1. The printed form was written by U1 from the report; U2 has not seen it. The statement of 13.9 has a second, independent proof by U1 with a countable set (o1 in `AUDIT_paper_U_1.md`); only its author has read it, and it is not printed.

**Not applied:** U1 o3 (an idea for 13.7(5), not checked); U2 3.5 (one more sentence after Theorem 13.2; the credits in 13.8 say it).

## Where the proofs come from, and who has read them

The mathematics of Theorem U has one hostile audit (VALID, of the constructor's text) and one blind reconstruction (PROVED, level 1), `targets/cauchy-transform-zero-7/AUDIT.md`. The printed text (13.1 to 13.8) was read by its writer and, line by line, by U1 and U2.

| part of Theorem U | place | printed proof |
|---|---|---|
| (a) | 13.3 with Lemmas 13.4, 13.5 | minimum problem: constructor and blind reader (the same); conjugate function in Step 2: blind reader, short, uses that one embedding exists; Steps 3 to 6: blind reader |
| (a), conjugate function without an embedding; second proof of existence | 13.6 | constructor, Sections 1.1, 1.2, 2.3, 2.4 and 3, with the corrections U-3, U-4, U-8 and with the details that the hostile auditor gives in 5.3 of his report |
| (b), (c) | 13.4 | blind reader; the constructor's proofs are the same in substance |
| (d) | 13.4 | constructor, with U-7 |
| finite length of a closed connected set | Corollary 13.3 | from (d) and Theorem 1.6(b) |
| (e) | 13.5 | constructor, Step 1 written out as in U-1 |
| omitted area at most πs/2 | 13.8 | remark of the hostile auditor |

## Sources of the new references

Opened: [Hil] (pp. 314 to 321), [Cou] (introduction), [AB] (Theorem 6; Section 3: p+q is univalent, and the bound for the omitted area), [ILRS] (abstract). [Sch] and [VG] were not opened, their data are from Crossref; [AB, Section 3] calls a theorem of [Sch] essentially equivalent with the equality that gives the bound for the area.

## Record of version 1.1 (Sections 1 to 12, final)

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Positive measures with vanishing Cauchy transform and folded combs". **Version 1.1**, 30 December 2026, 06:49 PT, 40 pages, amsart, 26 references, one figure. Complete proofs of Theorem 1 of sheet N054 (version 3, stage 3) for all finite positive measures: atoms allowed, supports not compact. The case without atoms and with compact support (target -5) is Corollary 1.9.

| file | md5 |
|---|---|
| `main.tex` | 15403ecb392cc8fec87a4d1041db444e (version 1: 65763f46494e2c04dd938d8aff08fa38) |
| `AUDIT_paper_1.md` | 3f795964324847aa2699e8fe37f45fda; programs in `code_audit1/` |
| `AUDIT_paper_2.md` | 1155ce2c24c62bceb6d2b2b926a4f756 |

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no errors, no undefined references, no overfull boxes.

### Result of the two audits

Both auditors read the complete text line by line, independently: P1 (audit 1) in the order of the paper, P2 (audit 2) from Section 12 back to Section 1. **No fatal and no major issue.** All numbered statements of version 1 are true as printed; only in Proposition 12.1 the words "up to a common factor" needed the choice of the zeros of the lengths l. Both compared Theorem 1 (a)-(e) of the sheet with Theorems 1.4-1.7 and Proposition 1.8: same hypotheses, same conclusions. All eight "points to attack" of version 1 (Lemma 5.1; Lemma 3.9 and Proposition 4.4(v); Proposition 3.10; Lemmas 6.2-6.4 with (T0); Lemmas 7.1(b), 7.3(c); Lemmas 8.1, 8.3 and the end condition in 8.4; Proposition 9.4, Step 3; Section 10.3, Step 2, and Section 11, (E2), (E4)) were derived again by both and are complete.

### The fixes and where they were made (exact texts: `REVISIONS.md`)

| place | audit 1 | audit 2 | what |
|---|---|---|---|
| abstract | m2 | optional 1 | "we characterize the combs that occur" was too strong with atoms; the condition for a line is known in the literature for rectifiable domains only |
| 1.6, Proposition 1.8(c) | c9 | | overfull line |
| 1.7, Example (7) | m1 | | only pairings that preserve length |
| 1.7, Example (10) | m4 | | reason for the existence of the lines |
| 1.9 | m5, c11 | | "can be any full continuum" was false; origin of the folded comb |
| 1.10, (Q4) | | I-2 | Theorem 1.1 of Tolsa instead of Theorem 1.3 |
| Lemma 1.12, proof | c1 | I-7 | a sign; a letter |
| Lemma 3.1, proof; (3.3) | c2 | I-7 | letters |
| Lemma 3.9, proof | c3 | I-4 | one more condition on the level |
| Proposition 4.4(iii) | c4 | | measurability by the graph |
| 6.2 | | optional 2 | delta at most 1/10 |
| Lemma 6.3, (T0) | c5 | | lines that end at atoms |
| 7.1 | c6 | | normal component of the gradient |
| 8.2 | m3 | | where the numbering of the points begins (needed in Lemma 8.3) |
| 9.2 | c7 | I-5 | (C2), not (a) |
| 9.4, end of the proof of Theorem 1.5(b) | | I-3 | the condition at the atoms |
| 10.1, Corollary 1.9 | | I-1 | Z is bounded on {B<u<u_1} |
| 12.2, Proposition 12.1 | c8 | I-6, optional 3 | zeros of l; the two notions of a finite comb agree |
| 12.3, (C3) | | optional 5 | nested pairs |
| references | c10 | | versions of [Arc] and [Glue] |

Different texts for one place: 3.9 as in audit 1; (3.3), 9.2 and 12.1 as in audit 2. On I-3: in the author's version of [To] Theorem 1.3 is a statement on the restriction of the measure to the set where the condition holds, so the remark on the atoms is not needed for the quotation; it is correct and was added. Not carried out: optional 4 of audit 2 (a hypothesis in the proof of (11.1) can be dropped) and optional o1 of audit 1 (a wording after Theorem 1.7); both change nothing in the mathematics.

Every changed place was read again in the compiled PDF.

### Names in the sheet and in the paper

(E1)-(E4) of the sheet are (E2)-(E5) of the paper; (E1) of the paper is the first half-sentence of the definition in the sheet. (T*) of the sheet is (T) of the paper.

### Sources

| text | md5 |
|---|---|
| targets/cauchy-transform-zero-7: constructor_A2.md, constructor_B2.md, constructor_D.md | ff61f9b9b6411789c191d271bcf1a484, f9da7d660322b42edbf0425f57e7d20a, 11e95874bd33d9cf2157cc1e9907804d |
| targets/cauchy-transform-zero-5: constructor_A.md, constructor_B_existence.md, constructor_C.md | see AUDIT.md there |
| the hostile audits and the blind reconstructions of both targets | see the two AUDIT.md |

### Which proof is printed, and who has read it

The mathematics of every theorem has one hostile audit and one blind reconstruction (AUDIT.md of -5 and -7). All corrections marked "paper" in the two AUDIT.md are carried out. The last column lists what was new in version 1; P1 and P2 have read all of it.

| section | from | new in version 1, now read by P1 and P2 |
|---|---|---|
| 1.10, Lemma 1.12 | constructor A of -5, (Q4), with fix A-G1 | wording |
| 2 | A2, Lemma 0 | form of (a): the bound depends on the charge in a disc |
| 3.1 to 3.3 | A2, Sections 2 and 3; Proposition 3.6: blind reader of B | Lemma 3.1; Lemma 3.9 as a separate lemma for every system of lines |
| 3.4 | D, Section 6, in the form of the hostile audit of D (one crossing lemma) | wording |
| 4 | A2, Section 3, with fixes A-1, A-2 | steps (iv), (v) of Proposition 4.4: Lemma 3.9 is applied to both systems of lines |
| 5 | blind reader of B, 4.2, 4.3; B2, Section 2; constructor A, 4.4, 4.5 | Lemma 5.1 as one lemma with bounds on classes only; it is used in Sections 6 and 8 |
| 6, 7 | constructor A, Sections 3 to 5; A2, Section 4, with A-3 to A-5 | (C3) to (C5) come from Section 3.4 and not from the lines of the approximating measures |
| 8 | B2, Section 1; blind reader of B, 3.1 to 3.4, 4.1; B2, Section 2 | random points with folded atoms; Lemma 8.4 (normalization) uses Lemma 2.1 in place of Green functions |
| 9 | constructor B, Sections 5 and 6; B2, 3.3; last step: hostile audit of B, 7.4 | wording |
| 10 | D, Section 1; blind reader of D, Sections 4, 6, 8 | proof of Corollary 1.9 |
| 11 | blind reader of D, Section 10 | (E4) at atoms by Lemma 2.1(b) |
| 12.1, 12.2 | B2, Sections 4, 5; blind reader of B2, 3.1 to 3.3, 6 | the formula for c_j by a power series |
| 12.3 | D, Section 5, with fix D-4 | wording |

Not in the paper: Theorem E(c), (d) (energy) and Theorem F(c) to (e) of B2.

### What it quotes, and what was opened

From this project (all final): structure of the solutions (pv-cauchy-structure, Theorem 2; for positive measures Tolsa), points of zero density (cauchy-pv-zero-density, Theorem 1), examples without atoms (pv-cauchy-gluing, version 1.1, Theorems 1.3 and 1.5), and for measures on a line part (C)(b) of the sheet.

Opened by the auditors: [MPV] (quotation of p. 306), [JN] (quotation of p. 4 of the arXiv version), [EY] (Theorem 5), [LR] (first pages), [To] (version on the page of the author, Theorems 1.1 and 1.3), and the project papers. Not opened: [AB], [BC], [Fal], [Fe], [Fu], [GR], [Hae], [He], [Hö], [JS], [MM], [NSV], [Ran], [Smi], [Sta]; the quoted facts agree with what both auditors know of them.

**Added on 2026-12-30, 15:27 PT.** The complex measures are described now, too: Theorem 2 of the sheet N054 (`targets/cauchy-transform-zero-8/AUDIT.md`, `targets/cauchy-transform-zero-9/AUDIT.md`; for measures with atoms the equation itself remains at every atom). There is also a theorem on the combs of this paper: for typical positive solutions the comb determines the measure up to similarities, so P = Q (Theorem B3+ in `targets/cauchy-transform-zero-9`). The paper itself is not changed.

**Added on 2026-12-30, 19:47 PT.** Section 12.2 of the paper says that no condition on (H, τ, J) alone is known for combs with atoms. In the following sense there is none: no Borel set of combs decides for all combs with (T*) whether they have an embedding that satisfies the equation at every atom, not even for compact support (Theorem 3(b) of the sheet N054; `targets/cauchy-transform-zero-11/AUDIT.md`). For a given measure the equations are a Borel condition; the proofs use infinitely many atoms, for surfaces and combs some of them limits of others. Missing is a condition for connected surfaces whose ends are all isolated, and for combs with isolated atoms; the first case is two ends. The paper itself is not changed.

**Added on 2026-12-30, 22:17 PT.** For combs with atoms (Section 12.2 of the paper) there is a condition on (H, τ, J) alone if all atoms are isolated: for one atom one inequality between two numbers of the comb, for several atoms a sequence of finite systems of inequalities, if the double of the comb is open almost everywhere and the support is compact, and of tests with integrals otherwise (Theorem 4 of the sheet N054; `targets/cauchy-transform-zero-12/AUDIT.md`, Theorem E6 there). In general no Borel condition decides it (Theorem 3(b) of the sheet). The paper itself is not changed.

**Added on 2026-12-31, 00:16 PT.** The dated note in Section 1.8 of the paper says that Theorems 3(b) and 4(d), (e) of the sheet N054 have no paper yet. For combs with isolated atoms there is one now: `paper/cauchy-isolated-atoms`, Theorem 1.7 (version 1.0, final, commit 6d371c153). Theorem 3(b) has no paper yet. On 2026-12-31, 00:35 PT, the dated note in Section 1.8 was changed accordingly (one sentence, one new reference); nothing else in the paper is changed.
