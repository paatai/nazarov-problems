Curated by Paata Ivanisvili

**30 December 2026, 21:37 PT: a dated note on the range; the paper stays FINAL.** Dated note in Section 1.1: the orders between 14 and 15 are settled in every dimension (computer-assisted), and so are all d ≤ 62 (integers: d ≤ 64); the sheet N041 has the present list of pairs. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Exact old and new text: `REVISIONS.md`. `main.tex` md5 `68f37dcdd2279e458c2c9c77fdf60a1e` (before: `0102b1496c2032f22890f83f769fdfd4`), `main.pdf` md5 `9d074132cee74250fb13b2e94dbf8577` (changes with every build), 24 pages. Source: `targets/riesz-null-forms-integer/AUDIT.md`, Part 3 and Part 4.

# STATUS: paper/reflectionless-near-planes

**Status: FINAL (two independent paper audits: ACCEPT WITH FIXES, all fixes applied)**

"Reflectionless measures near planes". **Version 1.1, final**, 30 December 2026, 12:12 PT: a dated note in Section 1.4 and one reference (the second part) are added; nothing else has changed against version 1.0 (11:36 PT, `main.tex` md5 `05e67a78037bf3b73b9eb42c1ccb9c5e`). Problems N041, N045 (both stay PARTIAL; no new pair (s,d) is settled). Target `targets/riesz-near-planes`, Part 1. Second part: `paper/reflectionless-near-planes-2`.

| | |
|---|---|
| Pages | 24, 26 references, `amsart` |
| `main.tex` | md5 `0102b1496c2032f22890f83f769fdfd4` |
| Build | `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`, three runs; no undefined references, largest overfull box 3.2 pt |
| Audits | `AUDIT_paper_1.md` (md5 `6b55861a7806577850ea8371125bdd5b`), `AUDIT_paper_2.md` (md5 `f32d022c5ba3e0265417b3fc633e1af6`), programs of audit 1 in `code_audit1/`. Both: no error in a theorem or a proof |
| Sources | `targets/riesz-near-planes/constructor_L_v2.md` (hostile audit VALID WITH FIXES, all built in; blind reconstruction PROVED); `targets/riesz-all-dimensions-5/theorem_N.md` (both checks passed) |

**What is new.** Theorem 1.1: a reflectionless measure with ν(B(x,r)) ≤ Λr^s, s not an integer, is nowhere close to a ⌊s⌋-plane; near a ⌈s⌉-plane its density decays like a power on a set of positive measure. Theorem 1.2: the same decay near every place at which the field of the outer masses is much stronger than the local density. Corollary 1.3: if the square of the density is not integrable with respect to dr/r at almost every point, the measure is doubling with constants that depend only on s and d. Theorem 1.4: the energy of a reflectionless measure does not concentrate at small distances. Theorem 1.5: measures on planes have flat blow-ups near every point. Corollary 9.1: recurrent random reflectionless measures.

**Scope (the major point of both audits).** For measures with this growth Corollary 1.3 has content only for d ≥ 59 and 14 < s < d−14: for all other pairs the integral in its hypothesis is finite almost everywhere (`paper/square-function-riesz-all-odd-kernels`). Theorems 1.1(b) and 1.2 have content only for d ≥ 12 and 3 < s < d−3: for the other pairs the decay is known at almost every point (`paper/reflectionless-cubic-identity`, Theorem 5). There is no such restriction for Theorem 1.1(a), Proposition 8.3 and Theorems 1.4, 1.5. The abstract, Sections 1.1, 1.2 and 1.4 say this now.

**What stays open** (Section 1.4): the question of Jaye and Nazarov for all pairs (s,d) for which it was open; integers s; random measures that are not recurrent (see the second part for what is known).

## The fixes (exact texts in `REVISIONS.md`)
| Audit, issue | Kind | Place |
|---|---|---|
| 1, issue 1; 2, issue 1 | major (text) | abstract, Sections 1.1, 1.2, 1.4: scope of Corollary 1.3 and Theorems 1.1(b), 1.2; earlier results of companion papers; new references |
| 1, issue 2 | minor | abstract: the growth bound in the sentence on doubling |
| 1, issue 3 | minor | proof of Lemma 6.2: the vectors a_j depend on R; what they contain (rest of Fix 5 of the hostile audit); two constants C are C_q |
| 1, issue 4; 2, issue 2 | minor | Section 1.4: earlier results of Jaye and Nazarov, of Chen, Liu and Liu |
| 1, issue 5 | minor | Section 1.4: credits for the tools |
| 1, issue 6 | minor | Section 3.2: the metric is invariant under rotations |
| 2, issue 3 | minor | Section 1.1: hypothesis of Prat and Tolsa |
| 1, issue 7; 2, issue 4 | cosmetic, minor | Section 1.3: source of the example on a half-space |
| 1, issue 8 | cosmetic | display (6.3) |
| 2, issue 5 | cosmetic | Remark 10.1 |
| 2, issue 6 | cosmetic | Section 7: the constant K is now ϰ |
| 1, optional 2, 3, 4; 2, optional 3 | optional | display (8.4), Remark 3.3, Corollary 9.1 and its proof |

**Where the two reports differ.** (a) Audit 2 says that Theorems 1.1(b), 1.2 and Corollary 1.3 are of interest for d ≥ 12 and 3 < s < d−3; for Corollary 1.3 the smaller range of audit 1 is right and is in the paper. (b) For the half-space the reference of audit 1 was taken, because it contains the general case. (c) The major point is supported by two different arguments: audit 1 uses a lemma of Jaye and Nazarov and the T(1) theorem (Section 1.2, a short argument, *new in this version* and written by audit 1), audit 2 multiplies the measure by a weight. The merger checked both.

**Not applied:** audit 2, optional 1 (Remark 10.4, its proof of the same fact; one proof is enough) and optional 2 (the largest possible exponent in Theorem 1.4).

## What was read by whom
Remark 3.3 with Theorem 1.5, the text of Section 2 and the energy bound in Corollary 9.1 were new in the paper and had been read by the integrator only. Both auditors derived them again. No number of a theorem, lemma or equation has changed, so the references in the second paper are right.
*Not opened by either auditor:* [CS07], [FKS82], [MPV05], [Pat76], [Wei99], and of the new references [NTV03], [Fur08], [UR26]. The merger compared the quotations from [JN13], [JN18], [JN19] and [CLL] with the arXiv texts.

## Earlier version
Draft, 30 December 2026, 10:14 PT, 23 pages, `main.tex` md5 `27d3f4fc45f67134788596640769d00f`; this is the text that both auditors read.
