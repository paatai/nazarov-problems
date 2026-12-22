Curated by Paata Ivanisvili

# Paper audit 2: `paper/projection-body-fixed-points-3d` (N108)

Audited: `main.tex`, draft 1, md5 a1dae529247aef72b727e0b7f407fc6f (the same at the start and at the end), 12 pages. Audit of 22 December 2026, 03:09–03:32 PT; this is the final version.
Not opened: `AUDIT_paper_1.md`, `code_audit1/`. The target folder and the sheet N108 were opened after my own reading of the paper. (One folder in /tmp with source texts, in which I looked up two quotations, probably belongs to the other auditor. I saw only arXiv texts there and then used my own downloads.)

## 1. Verdict

**ACCEPT WITH FIXES. FATAL 0, MAJOR 0, MINOR 10.**

All statements are correct as printed and all proofs are complete. No proof needs a change. The most important fix is a credit: Lemma 4.1 is known in substance (m1). All fixes are in `code_audit2/fixes.diff`; with them the file compiles without warnings (13 pages).

## 2. What was checked, line by line

| Place | Result |
|---|---|
| (1.1), d = 2, prisms, products, constants 8 and 3π²/4 | correct; every formula derived again |
| Schneider's inequality and its case of equality | correct; follows from (F3) with V₁(K,ΠL) = V₁(L,ΠK) |
| (2.1)–(2.3), (F1)–(F5) | correct |
| Lemma 2.1 | complete. The bodies of the approximating measures have interior points from some index on, because the limit has |
| (2.4), (2.5), Lemma 2.2, (2.6), (2.7) | correct: D = 6\|ΠK\| = 6c\|K\|, the second total mass is c²D, both marginals are as stated |
| Lemma 2.3 | complete; the linear bijection, the length 2t/\|u·x\| and the area s²\|C₀\|/\|u·x\| are right |
| Lemma 3.1 | complete. All six rows; the exceptional sets are null sets (countable sets of points that are not atoms, or (3.a), (3.b)); λ_E ≤ N′ is used only when λ_E has no atoms |
| Lemma 3.2 | correct, both parts; also enumerated (1106 cases) |
| Proposition 3.3 | complete. The step from "𝒯 = 0 almost surely" to "M is concentrated on a line and one point" is right |
| Lemma 4.1 | complete; all choices in Step 1 are legitimate |
| Theorem 3 | complete. (5.1)–(5.3) are identities; in the necessity part every conditional probability that is used is defined and positive; the three applications of (5.4) use points x outside the line in question |
| Remarks 5.1–5.3 | correct (5.2 derived again and tested) |
| Lemma 6.2 | complete. 𝓕, δ, G, G* are chosen before n and do not depend on it; C does not depend on n; A(n), B(n) ≤ n are finite when they are subtracted; (1−δ/8)+3δ/4 ≥ 1+δ/2 and (1+δ/2)(1−δ/8) ≥ 1+δ/4 for δ ≤ 1 |
| Proposition 6.1, Lemma 7.1, Theorem 1, Corollary 2 | complete |
| Lemma 8.1, Proposition 4 | complete; T₁, W ↦ SWS⁻¹, normality of T, W = V² computed again |
| Corollary 5 | complete; the case n = 1 and the two parities of k are covered; Theorem 3 of [Iv2] is what is needed |

*Statements with fewer than two earlier checks* (STATUS.md): Remark 5.2: complete and correct. Remark 5.3, the remark on polytopes in Section 6, Remark 5.1 and the last paragraph of Section 8: correct.

*Comparison with the sheet N108 and with `AUDIT.md` of the target.* Theorem 1, Corollaries 2 and 5, Theorem 3 and Proposition 4 are the statements that were checked there, word by word equivalent. The paper claims nothing beyond them except the remarks just named. "Theorem 1 contains Theorems A, A′ and B of [Iv1]" is right.

## 3. Findings

**m1 (credit, Lemma 4.1).** That four points in general position generate a dense set by joining and intersecting is classical (Möbius net). I found it with proof in Havlicek and Svozil (J. Math. Phys. 1996, Lemma 1), for finite sets in the affine plane in Ismailescu and Radoičić (2004) and in Hillar and Rhea (2006, Corollary 1.4 of the arXiv version), with exactly the exceptional configurations of Lemma 4.1. The paper has no credit. Insert after `\section{Closed configurations}`:

> The next lemma is known in substance. The points that one obtains from four points in general position by joining and intersecting form a projective plane over the rational numbers, a \emph{M\"obius net}, which is dense in the real projective plane \cite[Lemma~1]{HS96}. For finite sets in the affine plane see \cite{IR04} and \cite[Corollary~1.4]{HR06}. We give a short proof for our situation. The body $K$ plays no role in this section and in the next one.

and the three references (text in the diff; data checked in Crossref).

**m2 (Section 1.1, Petty).** "which by a conjecture of Petty are the ellipsoids" is false for d = 2, and d is arbitrary there. New: "So all minimisers of this ratio satisfy \eqref{eq:P2} after a translation; for $d\ge3$ Petty conjectured that the minimisers are the ellipsoids."
In Section 1.3 Weil's theorem speaks of bodies homothetic to Π²K. So "if and only if it is, **up to a translation,** a linear image of …".

**m3 (Section 1.3, The constant).** "is proved for d = 3 in the unrefereed preprint" says more than we know. New: "Petty's conjectured inequality would give $c\ge\frac{3\pi^2}4|K|$, with equality only for ellipsoids; for $d=3$ a proof of this inequality is given in the unrefereed preprint \cite{CFLXX26}, which we have not checked."

**m4 (undefined notation).** N′ (Section 3), 𝔼* and 𝔼[ξ;F] (Section 6) are used without definition, and "∫d dm′" is hard to read, since d is the type. New:
- Section 3: "Let $N'$ be the restriction of $N$ to the complement of the set of its atoms. The type $d(\ell)\in\{0,1,2\}$ of a line …";
- proof of Proposition 3.3: `\int d(\ell)\,dm'(\ell)-\int d(x)\,dm(x)`, and the same in the dual inequality;
- proof of Lemma 6.2, after "its value may change.": "We write $\EE$ and $\EE^*$ for the expectations with respect to $\PP$ and $\PP^*$, and $\EE[\xi;F]=\EE[1_F\,\xi]$ for an event $F$."

**m5 (Section 5).** K is fixed in Section 2.4 "up to the end of Section 7", and ℙ has a meaning there; in Section 5 both are different. New first sentence: "In this section we prove Theorem~\ref{thm:entropy}, and $\PP$ is the probability in that theorem." (For K see m1.)

**m6 (page of the quotation).** The page 2631 was taken from the sheet; neither the writer nor I could open the journal version. The text is in Section 1 of the arXiv version, word by word as quoted. New: `\cite[Section~1]{FNRZ11}`, as in [Iv1] and [Iv2].

**m7 (Section 1.3, related operators).** For the operator K ↦ (ΠK)° the same questions are answered in two unrefereed preprints of November 2026. One of them has almost the title of this paper, so a reader will ask for the relation. Also, "holds only for ellipsoids" should name the class (star bodies) and the centre. New: "\emph{Intersection bodies and polar projection bodies.} For the intersection body operator $I$ and $d\ge3$, the star bodies with $I^2K=cK$ are exactly the ellipsoids with centre at the origin \cite{MSY25}; for related operators see the unrefereed preprint \cite{LT26}. The unrefereed preprint \cite{Che26} has the same result for the operator $K\mapsto(\Pi K)^\circ$, where $\circ$ denotes the polar body; for the equation $\Pi K=cK^\circ$ see also the unrefereed preprint \cite{Zha26}. Nothing corresponds to the prisms there." Two references, in the form used in [Iv2].

**m8 (Section 1.5).** "there are more solutions that are not strictly convex": more than what? New: "so for $d\ge4$ there are solutions that are neither strictly convex nor linear images of products of segments and planar bodies, for instance $B\times[-1,1]\subset\R^4$ with the unit ball $B\subset\R^3$."

**m9 (Section 2.2).** (F4) is not in the sections of [Sch14] that are named. Add 10.9 ("Projection bodies"). The other section numbers agree with the table of contents.

**m10 (preamble).** The macros `\Q` and `\eps` are never used; delete them.

*At the merge:* replace the date line "Draft 1, 22 December 2026".

## 4. Sources

| Reference | Checked |
|---|---|
| [FNRZ11] | quotation: word by word in arXiv:1003.4056, Section 1; journal data: Crossref |
| [AIM], Problem 1.44 | text opened: "If K is an arbitrary convex body and ΠΠK is homothetic to K, what can we conclude about K?" (W. Weil) |
| [Sar15], Theorems 1.2, 1.4 | opened: M(K) ≤ 2³ for zonoids in ℝ³ with equality only for symmetric cylinders; m(K) ≥ 6 |
| [SZ17], Section 1, Theorem 1.1 | opened: Weil's theorem as quoted; convergence near the ball, which gives the uniqueness used here |
| [MSY25], Section 9.2, Theorem 1.1 | opened: "very interesting to classify", (9.6), pp. 570–571 of Schneider's book; star bodies |
| [Iva18], [OMS21], [LT26] | abstract and main theorem opened; as described |
| [CFLXX26] | registry entry: inequality with 3π²/4, equality exactly for ellipsoids; proof not read |
| [dBE48] | opened (the writer had not seen it): Theorem 1 and its corollary for the real projective plane say exactly what the paper says |
| [Sch14] | table of contents. [Sch87], [Wei71], [BLYZ13]: data in Crossref; [CT06]: not opened |
| [Iv1], [Iv2] | statements compared in the repository |

*Earlier or parallel work.* Searched on 22 December 2026: arXiv (12 queries), Zenodo, DataCite, Crossref, two further preprint servers (for one of them the complete index of 12,195 titles), web. (Eight further arXiv queries were refused by the server; most of them were repeated later.) No classification of the solutions of Π²K = cK in ℝ³ beyond the works cited, and no entropy form of the theorem of de Bruijn and Erdős. The sentence "As far as we know … are new" is justified.

## 5. Form

Author line and pdfauthor exactly "Curated by Paata Ivanisvili"; the disclosure sentence stands exactly once, in an unnumbered subsection; no other names of tools or companies, no e-mail address, no internal jargon. The audited file compiles without warnings and without overfull boxes; no undefined or unused reference. Title and abstract are accurate. The text is clear and short.

## 6. Optional addition (`optional.diff`, to be applied after `fixes.diff`; needs a second check)

A remark with complete proof: **Theorem 3 contains the theorem of de Bruijn and Erdős for the real projective plane.** Let P be a set of n ≥ 4 points, not all on one line. If every line contains fewer than 2n/3 of the points, there are weights b_x > 0 for which X is uniformly distributed (critical point of a function that tends to infinity by the rank condition; this is the strict subspace concentration inequality for the uniform distribution). Then log(number of lines) ≥ H(XY) > H(X) = log n. If a line contains k ≥ 2n/3 of the points, one counts directly: n lines if k = n−1, at least 2k > n lines otherwise. The remark justifies the words "entropy analogue" in the abstract. It is not needed for anything else.

## 7. Numerical tests (evidence only; `checks.py`, `results.txt`)

Lemma 3.2: minimum 0, and 1 in the second part. Theorem 3 and (5.3) for 400 random point sets: identity up to 4·10⁻¹⁵, equality for the 128 near-pencils only. Lemma 2.2, D and c²M = Φ(N) for 200 oblique prisms: errors below 10⁻¹². Remark 5.2 for 200 zonotopes: 6·10⁻¹⁵. Proposition 4 for 200 solutions: 3·10⁻¹¹. Optional remark: 400 point sets, no violation.

## 8. For other files (nothing changed)

Sheet N108, part (3) of the proof ("by joining and intersecting repeatedly one obtains …"): the same credit as in m1 would be fair.

## 9. Files

| File | md5 |
|---|---|
| `code_audit2/fixes.diff` (m1–m10; `patch -p1`, tested) | 40271b9393c0aa77b631a1cf8d245548 |
| `code_audit2/optional.diff` (after `fixes.diff`, tested) | e682d2a98d32997a5fe8c1fa8f514e65 |
| `code_audit2/checks.py` | a453e91fb5f722db98f0e899ff2e768a |
| `code_audit2/results.txt` | f921b5fdd80ae4bc47e4162e193cedc4 |
