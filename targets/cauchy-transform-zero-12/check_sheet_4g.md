Curated by Paata Ivanisvili

# N054, Theorem 4 (g), surfaces with several components: report of a reader

30 December 2026, 21:32 to 21:48 PT. Read: neutral_v2/problem.tex (md5 b32d5d86...), then the new wording in work/thm4g.tex and work/open4g.tex (saved 21:40 PT); constructor_B_components.md (md5 c9865cfa...), Sections 0, 2, 4, 5, 6; the reports of the two hostile auditors and of the two blind readers. Proofs were not checked. Quotations were compared with the files by a program.

**Verdict: (g) in the new wording is OK.** No ERROR. 3 INEXACT (A, B, C: one or a few words each), 4 OPTIONAL (D to G). My first four findings are entered correctly.

## What is still inexact

**A. INEXACT. work/open4g.tex.** Quote: `If two of them have infinitely many ends, there is none.` Proposition H5 (b) says that no criterion on fewer than all components works for all such surfaces; for a given surface it may be easy. Replace by: `If two of them have infinitely many ends, there is in general none.`

**B. INEXACT. (g), criterion for arbitrary surfaces.** Quote: `with the pole at one of its ends or, if there is none, at a point around which it is open,` "Open" is not defined for a point. Replace by: `with the pole at one of its ends or, if there is none, at a point around which it is an open piece of a Riemann surface,`

**C. INEXACT. "Not covered".** Quote: `whether the condition in~(g) is a Borel condition if there are infinitely many components;` Too much is called open: in the second paragraph of (g) the condition is on one component at a time, with countably many choices (which component is the exception, delta = 1/m, N); so it is a Borel condition there also for infinitely many components. Replace by: `whether the criteria on all components together in~(g) give a Borel condition if there are infinitely many components;` (the new sentence in open4g.tex is right as it is)

## Optional

**D.** (g), criterion with R_c: the map with the normalized pole is not yet the balanced embedding; that is its image under a M\"obius map, and the coefficients of this map belong to the unknowns (gam, del in 4.5). After `at a chosen point of the component~$c$.` add: `(The embedding is the image of this map under a M\"obius map, whose coefficients belong to the unknowns.)`
**E.** (g), second paragraph: `for which all of them can be satisfied.)` by `for which all of them can be satisfied. If there are no ends in a component, all its embeddings are balanced.)`
**F.** For a reader who has not seen the text the last paragraph is the hardest. One sentence at its beginning would help, after `\emph{In general there is a criterion on all components together.}`: `One writes the inequalities of~(c) for all components at once and adds for every component a bound that keeps it from shrinking to a point.`
**G.** "Several components" in "What is open", first sentence: `in general this is a criterion on all components together.` by `in general this is a criterion on all components together; for finitely many ends on all components but one, and components that are open almost everywhere, it is one on each component.`

## The questions

**(1)** Every sentence is covered. Components, ends, disjoint images, "balanced if and only if each of these is": 0.1. "Do not hinder one another": H2 (a), with all hypotheses (at least two components, open almost everywhere, at most one with infinitely many ends; the exception in (2) may have an end at oo); no ends: Corollary, first sentence. One component: H3 with one del for all N; H3 (c) needs an end, (d) is for none; the sheet does not distinguish this and is right. "Can hinder": H5 (b) with the angle 2 pi/k, k = 1, 2, ... Criteria: H6 [R_c for all components but one: value b_{e(c),0}, derivative b_{e(c),1}] and H4 [R_i for all: |L_i| <= R_i; 4.3 for components without end and disc point]; both independent of N, n. "Cannot be omitted" is stated only for the second criterion, as it is proved in the audited text. Condition (N) without an embedding: right (0.1, and F2 of the first audit for the converse).
**(2) Your remark is right.** H4 and H6 give "there is a sequence (R_i)", an analytic condition, not a Borel one. What a simple argument gives (mine, not in the text, not audited):
* *Finitely many components:* the bounds are countably many choices; the proof of Theorem E5 (two disjoint analytic sets) works with "for every integer R there is n ...". So Borel.
* *Infinitely many components, open almost everywhere:* by H2 (b) only the components without a bounded balanced embedding matter. If they are finitely many, the condition is again Borel (H3 for each component; "leaves a disc free" = one more component, the unit disc with one end and c^* = 0).
* *Open is only:* infinitely many components without bounded balanced embeddings, or components that are not open almost everywhere. I found no simple proof that the condition is Borel there, and none that it is not. I would not expect a Borel condition: by the argument in 5.3 every unbounded simply connected domain G, not C, occurs as a component whose balanced embeddings are exactly the maps onto aG+b; so the question contains "can infinitely many given domains be moved apart by maps az+b", a closed condition on infinitely many pairs (a_i,b_i) without a common bound. Conditions of this form are complete analytic in general (example: systems of different representatives for countably many infinite sets). This is a heuristic remark, not a proof. The new sentence on the sheet is true in every case.
**(3)** No contradiction left except A and C. "What is not decided", "Limits of Theorem 2", page 1 (iii), (vi), Theorem 4, first paragraph, idea of the proof (g), credits and the audit line agree with (g) and with the reports. The credit on O_SB is only on plane domains and does not use the second sentence of the Corollary, which the first auditor restricts (F5). No sentence says any more that it is unknown which surfaces with several components have embeddings.
**(4)** Readable up to the last paragraph; F and D would help.
