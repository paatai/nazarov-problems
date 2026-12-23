Curated by Paata Ivanisvili

# Paper audit 1 of `paper/projection-body-fixed-points-3d/main.tex`

Audited file: `main.tex`, draft 1 of 22 December 2026, 03:02 PT, 12 pages, md5 a1dae529247aef72b727e0b7f407fc6f (checked at the start and at the end). Audit: 22 December 2026, from 03:03 PT; first version 03:20 PT, this version 03:29 PT. The report of the other paper auditor was not opened. Also read: STATUS.md of the paper; the sheet N108; `AUDIT.md`, `constructor_A.md`, `blind_reconstruction_A.md`, `audit_hostile_A.md`, `LITERATURE.md` of the target; the introductions of the two companion papers [Iv1], [Iv2].

## Verdict: ACCEPT WITH FIXES

FATAL 0, MAJOR 1 (credit), MINOR 8. **All theorems and all proofs are correct as printed; I found no gap.** The paper claims nothing beyond the sheet N108 and the target. The major point is a missing credit in the introduction: Weil's own proof for polytopes counts points and hyperplanes, and the fixed-point question was asked in print in 1988.

All replacements below are in `code_audit1/fixes.diff` (md5 4a44994b1a482476a39e35a885ce5f78; use `patch -p1` in the folder of the paper). Every old text occurs exactly once. The patched file compiles in three runs without errors, warnings, undefined references or overfull boxes (13 pages).

## Findings

### MAJOR

**M1 (credit and history: Weil's proof; the question of 1988).** The paper presents the theorem of de Bruijn and Erdős as the source of its second inequality, but does not say that Weil's proof for polytopes is itself a count of this kind. Source: J. Bourgain and J. Lindenstrauss, *Projection bodies*, Lecture Notes in Math. 1317 (1988), 250–270, Section 1, example (v) (read in a machine transcription of the preprint IHES/M/88/4). They write that a zonotope with m summands has at least 2m facets, that the case of equality "can be analysed using results about arrangements of points and hyperplanes in projective space", that this analysis is Weil's, that his argument "is based on counting the number of faces of a polytope", and: "This method of proof breaks down if we pass to general convex bodies. This leads to some interesting open questions". The first of these questions is for which X the space X is isometric to the space Y with the unit ball ΠB_X; this is exactly equation (1.2) for symmetric bodies, 23 years before [FNRZ11]. The companion paper [Iv1, Sections 1.2 and 1.5] gives the credit for Weil's method; this paper must give it, too, since its main idea is to replace that count. (For d = 3 the count "facets ≥ summands" *is* the theorem of de Bruijn and Erdős.)

*Fix 1a.* Old:
```
So all minimisers of this ratio, which by a conjecture of Petty are the ellipsoids, satisfy \eqref{eq:P2} after a translation. Weil asked for the solutions of \eqref{eq:P2} in \cite[Problem~1.44]{AIM}, and Milman,
```
New (it also contains m2 and the reference to earlier problem lists: Problem 12.7 in Lutwak's survey of 1993 and the book of Gardner are quoted in [Iva18, Section 1]):
```
So all minimisers of this ratio satisfy \eqref{eq:P2} after a translation; for $d\ge3$ they are the ellipsoids by a conjecture of Petty.

Already in 1988 Bourgain and Lindenstrauss \cite[Section~1]{BL88} asked for which finite-dimensional normed spaces $X$, with unit ball $K$, the space with the unit ball $\Pi K$ is isometric to $X$; for symmetric bodies this is \eqref{eq:FP}. Weil asked for the solutions of \eqref{eq:P2} in \cite[Problem~1.44]{AIM} (for the same question in a survey of Lutwak and in the book of Gardner see \cite[Section~1]{Iva18}), and Milman,
```
*Fix 1b.* Old:
```
For $d=3$ these are the prisms over polygons, so Theorem~\ref{thm:main} is known for polytopes.
```
New:
```
For $d=3$ these are the prisms over polygons, so Theorem~\ref{thm:main} is known for polytopes. According to Bourgain and Lindenstrauss \cite[Section~1]{BL88}, Weil counts faces: a zonotope with $m$ pairwise non-parallel summands has at least $2m$ facets, and the case of equality is settled by results on arrangements of points and hyperplanes in projective space. They remark that this method does not extend to general convex bodies. For $d=3$ the count is the theorem of de Bruijn and Erd\H{o}s, with the directions of the summands as points and the pairs of opposite facets as lines. We replace it by inequalities for random triangles, which make sense for all measures.
```
*Fix 1c.* Old:
```
In Theorem~\ref{thm:entropy} the numbers of points and lines are replaced by the entropies of a random vertex and of a random side of a triangle.
```
New: the same sentence, followed by
```
Weil's proof for polytopes is based on a count of this kind; see Section~\ref{sec:known}.
```
*Fix 1d.* New reference, before `\bibitem[BLYZ13]{BLYZ13}` (data checked in Crossref, DOI 10.1007/bfb0081746):
```
\bibitem[BL88]{BL88} J.~Bourgain and J.~Lindenstrauss, \emph{Projection bodies}, in: Geometric Aspects of Functional Analysis (1986/87), Lecture Notes in Math. \textbf{1317}, Springer, Berlin, 1988, 250--270.
```

### MINOR

**m1 (Lemma 2.1 is known).** The surface area measure of a zonoid in terms of its generating measure is in Schneider's book, Section 5.3 (for all dimensions). Say so. Old:
```
For a measure $\nu$ on $\cP^*$ the measure $\Phi(\nu)$ on $\cP$ is defined in the same way, with $\wedge$.
```
New: the same sentence, followed by
```
The following formula is known in all dimensions; see \cite[Section~5.3]{Sch14}. We include the short proof.
```

**m2 (Petty's conjecture needs d ≥ 3).** The sentence is about all d. For d = 2 all symmetric bodies are minimisers. Fixed in 1a.

**m3 (what stays open).** Three points. "The description … is reduced to the question whether every strictly convex solution is an ellipsoid" is not exact: if the answer is no, the other solutions still have to be described. By Theorem 1 the remaining solutions are smooth; the statement that ellipsoids are the only smooth fixed points of Π² is mentioned as a conjecture by Brauner and Ortega-Moreno (arXiv:2302.11973, Section 1). For ΠK = TK the remaining question is part (C3) of Conjecture 1.3 of [Iv1], which this paper settles for all bodies that are not strictly convex. Old:
```
By Theorem~\ref{thm:main}, the description of the fixed points in $\R^3$ is reduced to the question whether every strictly convex solution of \eqref{eq:P2} is an ellipsoid. This is known only for bodies of revolution and near the ball.
```
New:
```
By Theorem~\ref{thm:main}, the solutions of \eqref{eq:P2} in $\R^3$ that remain to be described are strictly convex and smooth. The question is whether all of them are ellipsoids. For \eqref{eq:FP} this is what is left of \cite[Conjecture~1.3]{Iv1} in dimension three; Brauner and Ortega-Moreno \cite[Section~1]{BO25} mention the conjecture that ellipsoids are the only smooth fixed points of $\Pi^2$. The answer is known only for bodies of revolution and near the ball.
```
New reference, before `\bibitem[CFLXX26]{CFLXX26}`:
```
\bibitem[BO25]{BO25} L.~Brauner and O.~Ortega-Moreno, \emph{Fixed points of mean section operators}, Trans. Amer. Math. Soc. \textbf{378} (2025), no.~1, 159--199; arXiv:2302.11973.
```

**m4 (abstract, ambiguous sentence).** "in which vertices and sides have the same laws" can be read as "a vertex has the same law as a side". Old:
```
The proof compares two random triangles in the projective plane, in which vertices and sides have the same laws, namely the normalised cone-volume measures of $K$ and $\Pi K$.
```
New:
```
The proof compares two random triangles in the projective plane. A vertex has the same law in both of them, and so has a side; these two laws are the normalised cone-volume measures of $K$ and $\Pi K$.
```

**m5 (Remark 5.2, infinite entropies).** The remark is about all b_j, w_j of Theorem 3, also those with H(X) = ∞. Then both entropies are infinite (Remark 5.1) and equality holds for bodies that are not prisms. Old:
```
with a distribution on its segment summands, and equality holds exactly for prisms.
```
New:
```
with a distribution on its segment summands. If the entropies are finite, equality holds exactly for prisms.
```

**m6 ("value" and "type").** Section 1.4 speaks of the value of a point, Section 3 of its type. Old:
```
the value $1$ if it is not an atom but lies on a line that carries a positive non-atomic mass, and the value $2$ otherwise.
```
New:
```
the value $1$ if it is not an atom but lies on a line that carries a positive non-atomic mass, and the value $2$ otherwise; later this number is called the type of the point.
```

**m7 (Section 5, meaning of ℙ and (X,Y,Z)).** Section 2.4 fixes K "up to the end of Section 7" and defines ℙ and (X,Y,Z) for K; Section 5 uses the same letters for Theorem 3. Old:
```
In this section we prove Theorem~\ref{thm:entropy}. We identify the index
```
New:
```
In this section we prove Theorem~\ref{thm:entropy}. The solution $K$ plays no role here, and $\PP$ and $(X,Y,Z)$ have the meaning of Theorem~\ref{thm:entropy}. We identify the index
```

**m8 (source of (F4)).** Cauchy's formula is in Section 5.3 of Schneider's book, which is missing in the list of sections. Old: `in particular Sections 1.7, 4.2, 7.2, 8.1 and 8.2 there.` New: `in particular Sections 1.7, 4.2, 5.3, 7.2, 8.1 and 8.2 there.`

*Not in the diff.* The page number 2631 of the journal version of [FNRZ11] is taken from the sheet and was not seen by me. The date line "Draft 1" has to be changed in the final version. The macros `\Q` and `\eps` are not used.

## The proofs, derived again

| Statement | Result | What was recomputed |
|---|---|---|
| Section 2.1, (2.1)–(2.3) | correct | both vector identities; the lower bounds use only \|x×y\| ≤ 1 |
| Section 2.2, prisms | correct | Π(C×[−t,t]) = (4tRC)×[−\|C\|,\|C\|]; Π² = 16\|C\| = 8\|K\|; Π²(AK) = \|det A\|AΠ²K |
| (F5) | correct | directional derivative of h_Z; the part with u·v ≠ 0 is linear |
| Lemma 2.1 | correct | area Σ_{i<j} a_ia_j\|w_i×w_j\| of each of two opposite facets, so Σ_{i≠j} for the pair; continuity of \|x×y\|f(x∨y) at x = y |
| (2.4)–(2.7), Lemma 2.2 | correct | D = 6\|ΠK\| = 6c\|K\|, c²D for the dual; marginals 2D^{−1}h_{ΠK}dN = dm′, 2cD^{−1}h_KdM = dm |
| Lemma 2.3 | correct | the bijection (y′,σ) ↦ y with y·x = σt; heights 2t/\|u·x\|, bases s²\|C₀\|/\|u·x\|, masses b/2; the case ρ concentrated on ±w |
| (3.a), (3.b), Lemma 3.1 | correct | all six lines of the table; every exceptional set is a null set (atoms are countable, common points of two charged lines are not atoms); only N = Φ(M) is used, so the dual statement follows from c²M = Φ(N) |
| Lemma 3.2 | correct | by hand, and by enumeration (1262 incidence patterns: min 𝒯 = 0, and 1 in the second part) |
| Proposition 3.3 | correct | from 𝒯 = 0 almost surely to "M outside ℓ is one point": M′ on ℓ has no atoms, so two points x of ℓ are available; the event {d(X) = 0, d(Y) = 2} |
| Lemma 4.1 | correct | the choice of p, q in Step 1 in all cases; (a), (b) in Step 2 |
| Theorem 3 (Section 5) | correct | (5.2), (5.3); positivity of f and g; the three uses of (5.4) and the points x that they need; the case "all but one point on a line" |
| Remarks 5.1–5.3 | correct (with m5) | see the next table |
| Lemma 6.2 | correct | the order of the choices (𝓕, δ, G, G* before n); Step 2: 2C₁/(16C₁) = 1/8 and B ≤ 2A + C; Step 4: the three disjoint events, 1 − δ/8 + 3δ/4 ≥ 1 + δ/2; Step 5: (1+δ/2)(1−δ/8) ≥ 1 + 5δ/16 for δ ≤ 1; A(n), B(n) ≤ n are finite when they are subtracted |
| Proposition 6.1 | correct | both applications of Theorem 3; dual unit normals |
| Lemma 7.1, Theorem 1 | correct | faces are points; supports; u′ ≠ −u; the open set (n·u)(n·u′) < 0 is not empty |
| Lemma 8.1, Corollary 2 | correct | Fubini, equality in Minkowski's inequality, a = \|det T\| |
| Proposition 4 | correct | T₁^{−t}T₁ = SWS^{−1}; T normal; W = V²; λ = \|det S\| |
| Corollary 5 | correct | [Iv2, Theorem 3] covers the body of revolution; k even or odd; n = 1 is the rotation by π |

### Statements that were not checked twice before (STATUS.md)
| Statement | Result |
|---|---|
| Every prism satisfies Π²K = 8\|K\|K (Section 2.2) | proof complete and correct |
| Remark 5.1 | proof complete and correct: X = XY∧XZ is a function of the two sides, so H(X) ≤ 2H(XY) |
| Remark 5.2 | proof complete and correct with m5: (X∨Y,Z) has the law D^{−1}\|z·ℓ\|dΦ(μ)(ℓ)dμ(z), and ½∫\|z·ℓ\|dΦ(μ)(ℓ) = \|Z_μ\|z^⊥\|; also tested on 600 configurations (error 6·10^{−15}) |
| Remark 5.3; polytopes in Section 6 | correct: a finite set is not dense, so Lemma 4.1 alone gives Weil's theorem for d = 3 |
| Section 1.5, products | correct: S_{K₁×K₂} is \|K₂\|S_{K₁} on the first factor plus \|K₁\|S_{K₂} on the second |
| Prisms with 4t² = \|C\| satisfy (ii) with n = 2 | correct: ΠK′ = 4t(RC×[−\|C\|/4t, \|C\|/4t]) |
| "Theorem 1 contains Theorems A, A′ and B of [Iv1]" | correct: A by Corollary 2; the bodies in A′ and B are neither strictly convex nor prisms, because their generating measures have a non-zero part that charges no great circle together with atoms or charged great circles |

Numerical tests (evidence only): `code_audit1/checks.py`, `checks.txt`.

## History and references, checked in the sources
| Reference | Result |
|---|---|
| [FNRZ11] | the quotation agrees with arXiv:1003.4056, p. 2; the omission of "(see [Ga], [K])" is marked |
| [AIM, Problem 1.44] | correct, asked by W. Weil |
| [MSY25, Section 9.2, Theorem 1.1] | "very interesting to classify"; Schneider, pp. 570–571; I²K = cK only for centred ellipsoids, n ≥ 3 |
| Schneider's inequality | P(K) ≥ P(ΠK) with equality if and only if K is homothetic to Π²K: stated in [SZ17, (1)] and [Sar15, Section 1] with the same references; the original [Sch87] and the book [Sch14] were not seen |
| [SZ17, Section 1, Theorem 1.1], [Iva18, Theorem in Section 1], [OMS21] | Weil's theorem as quoted; local results as described; [OMS21] does not cover Π itself, and the paper does not say that it does |
| [Sar15, Theorems 1.2, 1.4] | correct, with these numbers in arXiv:1409.4347 |
| [CFLXX26] | record of the DOI: title, five authors, d = 3, constant 3π²/4, equality for ellipsoids |
| [dBE48] | seen: the Corollary of Theorem 1 is the statement in the paper, with the case of equality |
| [LT26] | title and authors of version 2 (15 December 2026); version 1 had another title |
| [Iv1, Theorem A], [Iv2, Theorem 3] | titles, numbers and hypotheses agree |
| [BLYZ13], [Wei71], [OMS21], [MSY25], [Iva18], [SZ17], [Sar15], [Sch87], [FNRZ11] | title, volume, year and pages agree with Crossref |
| New: [BL88] | Crossref, and a machine transcription of the preprint; the quotations in M1 are from the transcription, the fixes only paraphrase |
| New: [BO25] | Section 1 read in arXiv:2302.11973; volume and pages from the record of an institutional repository |
| [Sch14, Section 5.3] (m1, m8) | through secondary sources: a thesis (L. Mathis, 2022) quotes Theorem 5.3.3 for the surface area measure of a zonoid and (5.80) for Cauchy's formula; an article of Schneider (Adv. Math. 2011) quotes Section 5.3 of the first edition for the related volume formula. So I cite the section, not the theorem |
| Not opened | [Wei71] (as in the paper: through [SZ17]), [CT06], [BLYZ13] |

*Novelty.* Four web searches (classification of Π²K = cK in ℝ³; Weil's theorem for bodies that are not polytopes; two on an entropy form of the theorem of de Bruijn and Erdős). Nothing that contains Theorem 1 or Theorem 3 was found. An automatic summary claimed that an entropy proof of the theorem of de Bruijn and Erdős is in a survey on entropy methods; the text of that survey does not mention the theorem. The sentence "As far as we know …" can stay.

## Optional: purely atomic solutions in all dimensions (needs a second check before it is used)
`code_audit1/optional_all_dimensions.diff` (md5 8f9fdb65a09f9806ecf771788f23c7aa; to be applied after `fixes.diff`; tested, 17 pages, no warnings) adds a Section 9 with a complete proof of the following statement, and one sentence each in the abstract and in Sections 1.2, 1.3, 1.5.

> **Theorem 6.** Let d ≥ 3 and let K ⊂ ℝ^d be a convex body with Π²K = cK, c > 0, whose surface area measure is purely atomic. Then K is a linear image of a cartesian product of segments and of planar convex bodies C = −C.

For polytopes this is Weil's theorem; for infinitely many facets and d ≥ 4 it is stronger than what the paper and the sheet state. The steps:
1. *Entropy inequality in ℝ^d* (Proposition 9.1): for a random simplex with density |det| the hyperplane of a facet has at least the entropy of a vertex. Induction on d: H(V) − H(X₁) ≥ H(V|X₂) − H(X₁∨X₂|X₂), and for given X₂ = x this is the inequality for the projection to x^⊥. It is strict if every line through two points of P contains a third one.
2. *Decomposition* (Lemmas 9.2, 9.3): the set P of atoms splits along ℝ^d = E₁⊕…⊕E_k into such irreducible sets, and K splits into a product. For polytopes the Sylvester–Gallai theorem then gives dim E_i ≤ 2 at once: a short proof of Weil's theorem in all dimensions (Remark 9.4).
3. *Finite entropies* (Lemma 9.5): the proof of Lemma 6.2, with the finitely many lines cut out by d−2 of the large hyperplanes in place of the large lines.
4. If dim E_i ≥ 3, then H(m′) > H(m) and H(m) ≥ H(m′), a contradiction.

I wrote the proof and then read the printed version again line by line; `optional_checks.py` tests the inequality with its cases of equality for d = 4, 5, the two determinant bounds, and the constants for products in ℝ⁴. No other person has checked it, and I made no separate literature search for it. The verdict above does not depend on it.

## Form
Author line and pdfauthor are exactly "Curated by Paata Ivanisvili". The disclosure sentence occurs once, in an unnumbered subsection Acknowledgments. No other names of companies, products or assistants, no e-mail address, no internal jargon. All 17 references are cited. The paper compiles without warnings.

## For the sheet N108 (not part of this audit)
The sheet does not mention Bourgain and Lindenstrauss 1988 either; the question of Section 1 there is an earlier source of the problem.
