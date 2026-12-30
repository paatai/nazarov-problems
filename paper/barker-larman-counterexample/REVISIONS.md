Curated by Paata Ivanisvili

# Revisions: paper/barker-larman-counterexample

## Version 2.2 (15:26 PT, 29 December 2026): dead links marked; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 20.

1. version line (line 61 of the text before)
   Old:
```tex
\date{Version 2.1, 22 December 2026}
```
   New:
```tex
\date{Version 2.2, 29 December 2026}
```

2. reference: the public repository is no longer accessible (line 1289 of the text before)
   Old:
```tex
barker-larman-ellipsoid-general-inner.md}.
```
   New:
```tex
barker-larman-ellipsoid-general-inner.md} (no longer public on 29~December 2026).
```

3. reference: the public repository is no longer accessible (line 1291 of the text before)
   Old:
```tex
yaskin-zhang-many-nested-tangent-section-counterexamples.md}.
```
   New:
```tex
yaskin-zhang-many-nested-tangent-section-counterexamples.md} (no longer public on 29~December 2026).
```

md5 before: `main.tex` 2a3d90e48b47b0ecd69bfb213c89f9ef; after: `main.tex` 63c90adc9136e9a62e74e82883ce31a3, `main.pdf` 2cd664993a536bfbb69c945843648040, 28 pages. Every old string occurred exactly once.

## Credit line after version 2.1 (22 December 2026, 17:34 PT; version number unchanged)

From `main.tex` md5 f2982065861e3481fae7e0c5c59632d5 to md5 1be77b3690800eae83bf6c2b2f1463c4; 28 pages as before. Reason: the manuscript of 12 October 2026 on dimensions n ≥ 4 is public (first public commit 14 October 2026, 06:28 UTC). Read by us: title, date, abstract and the statements of the theorems; not the proofs.

1. Section 1.3
   - Old:
```
An unrefereed manuscript of October 2026, quoted in \cite{Che26}, claims exact counterexamples of this kind in every dimension $n\ge4$, and
```
   - New:
```
A manuscript of 12~October 2026 \cite{EC26}, not refereed and not checked by us, claims exact counterexamples of this kind in every dimension $n\ge4$, and
```
2. Bibliography: new entry [EC26]. No author is named in it: the author line of the manuscript names a company and no person.

## Version 2.1 (22 December 2026, 17:15 PT): credits added

From `main.tex` md5 c4f6e0486e4d948efa7866b476868b05 to md5 f2982065861e3481fae7e0c5c59632d5; 28 pages as before. Reason: A. Vázquez Velasco (17 and 18 December 2026) and A. Kravatskiy (7 December 2026, 21:03 PT); all texts are public drafts, not refereed. Checked by us: only the planar example with two ellipses, by hand and numerically.

1. Version line
   - Old:
```
\date{Version 2, 22 December 2026}
```
   - New:
```
\date{Version 2.1, 22 December 2026}
```
2. Abstract, second sentence
   - Old:
```
We show that in the plane this is false, already if the inner body is a disc.
```
   - New:
```
We show that in the plane this is false also if the inner body is a disc.
```
3. Section 1.1, after Corollary 1
   - Old:
```
and Conjecture~2 of \cite{BL01} is false for $n=2$.
```
   - New:
```
and Conjecture~2 of \cite{BL01} is false for $n=2$ also if the inner body is a disc.
```
4. Section 1.3, before the paragraph on higher dimensions
   - Old:
```
In higher dimensions one compares a body of revolution with a ball.
```
   - New:
```
If the inner body may be chosen, Conjecture~2 of \cite{BL01} fails already for ellipsoids, in every dimension $n\ge2$. This was shown in an unrefereed text of V\'azquez Velasco \cite{Vaz26a} of 17~December 2026: there $K_1$ is a ball, $K_2$ is an ellipsoid with the same centre and the same volume, and the inner body has a real-analytic boundary and is not a ball. In \cite{Vaz26b} he treats finitely many nested inner bodies. The case of a disc is not settled in these texts. We have checked only the planar example in \cite{Vaz26a}, which is a short computation.

In higher dimensions one compares a body of revolution with a ball.
```
5. Bibliography, two new entries
   - Old:
```
\bibitem[XMC08]{XMC08}
```
   - New:
```
\bibitem[Vaz26a]{Vaz26a} A.~V\'azquez Velasco, \emph{Equal-volume ellipsoid counterexamples to Barker--Larman with a general inner body}, research draft (not refereed; automated assistance disclosed by the author), 17~December 2026, 12:11~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/fa1c026113/research/major-open-problems-2026-12-16/geometry/barker-larman-ellipsoid-general-inner.md}.

\bibitem[Vaz26b]{Vaz26b} A.~V\'azquez Velasco, \emph{Arbitrarily many nested inner bodies do not determine an outer body}, research draft (not refereed; automated assistance disclosed by the author), 18~December 2026, 15:56~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/0bd248d11e/research/major-open-problems-2026-12-16/geometry/yaskin-zhang-many-nested-tangent-section-counterexamples.md}.

\bibitem[XMC08]{XMC08}
```

No theorem, proof or number changed.

## Version 2, final (22 December 2026, 05:24 PT): fixes of the two paper audits

From the draft of version 2 (`main.tex` md5 f2a4716ca0840132d61f1596fdb6ad52, 1289 lines) to the final text (md5 c4f6e0486e4d948efa7866b476868b05, 1293 lines). `code_audit2_v2/fixes.diff` and `code_audit1_v2/fixes.diff` were applied without changes, except for one word (see M5). They do not overlap.

| | Place | Change |
|---|---|---|
| Audit 1, 1 | Remark 12.4 | λ is the same number at both fixed points, because f has the period ϖ and F_f preserves the area |
| Audit 1, 2 | Remark 12.4 | the birational map does not contract the surface 𝒮, because it is injective on the arc; the two fixed points are the germs at the ends of the arc |
| Audit 2, M1 | Lemma 11.2, proof | T_V^(±1)(ϑ) − ϑ instead of T_V^(±1)(ϑ); the domain of ϑ and ε |
| Audit 2, M2 | before (11.16) | "and x ∈ 𝒟₂" |
| Audit 2, M3 | Lemma 11.7, proof | e⁻¹ is the inverse function of e near 0 |
| Audit 2, M4 | Section 1.4, "The pendulum" | the stable and unstable curves of P do not coincide (Remark 12.4); before: "one cannot expect …", "It is not zero" |
| Audit 2, M5 | Section 1.4, "Two curves, one function" | credit: for the constant twist the integrable maps of Suris have two unbroken separatrices; Berger's curves bound a region of positive entropy. References [Sur89], [LM00]. Deviation: "they give the integrable maps of Suris" instead of a colon. The statement was compared with the introduction of [LM00] |
| Audit 2, M6 | Section 1.3, Remark 12.2 | "Theorems 1 and 3" instead of "Theorem 1" |
| Audit 2, M7 | Remark 12.4, first sentence | it says which functions f are meant |
| Audit 2, M8 | after (11.16) | one sentence: no correction is needed if e is odd |

## Version 2, draft (22 December 2026, 03:24 PT): real-analytic boundaries

From version 1 (`main.tex` md5 c9571e2afa4d85a2b49484b9a7139d30). Sections 2–10 are unchanged, byte for byte, and keep their numbers. The remarks are now Section 12 (before: Section 11). In Section 1 there is a new formula (1.4); the former (1.4) is (1.5).

### New
- **Theorem 3** (Section 1.2) and the two paragraphs after it.
- **Section 11** with the complete proof (Proposition 11.1, Lemmas 11.2–11.5, Proposition 11.6, Lemma 11.7, Figure 3). It uses only Section 2.
- **Remark 12.4**, with proof: f cannot be a trigonometric polynomial (after Ushiki 1980).
- References [Ber23], [Ush80].

### Changed sentences
| Place | Before | Now |
|---|---|---|
| First page | – | "Version 2, 22 December 2026"; keywords shortened to one line |
| Abstract | "with a $C^\infty$ boundary"; description of the first construction only | "with a real-analytic boundary"; both constructions in four sentences |
| 1.3, last sentence | "Theorem 1 is new" | "Theorems 1 and 3 are new" |
| 1.4, "The pendulum" | – | added: "It is not zero, see Remark 12.4." |
| 1.4, "Two curves, one function" | – | added: credit to Berger (2023), real-analytic maps with pairs of unbroken separatrices |
| 1.4, next paragraph | "We correct $f_0$ close to $P$" | "For $C^\infty$ boundaries we correct $f_0$ close to $P$" |
| 1.4, end | "We never have to invert …" | "In this construction we never have to invert …"; new paragraph "Real-analytic boundaries" |
| 1.5 | "This paper does not decide whether there are two different bodies with real-analytic boundaries …" and the sentence on cut-off functions | deleted; new: "We do not know other pairs", and the question whether ∂K can be an algebraic curve |
| Organization | – | Sections 11 and 12 |
| Remark 12.1 | – | two sentences: the same is true for Section 11 |
| Layout | one line more on page 1 | no longer needed |

### Where the steps of Section 11 come from
Two complete proofs were available: `constructor_A.md` and `blind_reconstruction_A.md` in `targets/barker-larman-analytic`.

| Step | Source | Why this version; what is different here |
|---|---|---|
| 11.1 Reduction to a map of the circle | blind reconstruction, Section 1 | shorter with Theorem 2: D[R] is expressed by the map s = id + g∘R, no new computation of chords |
| 11.2 Formal solution | blind reconstruction, Lemma 2 | explicit trigonometric polynomials; the constructor needs an interpolating Hamiltonian, its separatrix and two corrections of constants |
| 11.3 Time shift, widths of the strips | blind reconstruction, Lemma 3 and (3.8) | the shift is one integral; the gap can be made as large as we like, so the arcs decouple up to e^{−4πk} |
| 11.4 Linear problem | blind reconstruction, Lemmas 4 and 5 | no partition of unity. Different here: the families are written as S_i⁰∘(id + υ_i), so the comparison of the kernels needs only four derivatives of υ_i |
| 11.5 One step | blind reconstruction, Lemma 6 | the Cauchy estimate in a complex parameter is kept. Different here: the correction is a change of time S_i(x + τ_i(x)), which avoids an implicit equation and gives explicit exponents (ν^{−7}ϱ^{−5}, start with M = 20) |
| 11.6 Fixed points | blind reconstruction, Lemma 8 | self-contained; the constructor uses a normal form and four cases |

---

# Version 1

Response to `AUDIT_paper_1.md` and `AUDIT_paper_2.md`, both ACCEPT WITH FIXES (fatal 0, major 0) for draft 2, and the promotion of Remark 11.1 to the main theorem (decision of the coordinator, 22 December 2026). No proof step of draft 2 changed; the proofs were already written for general N and p.

| | `main.tex` (md5, lines) | `main.pdf` (md5, pages) |
|---|---|---|
| audited (draft 2) | cb33d1031f1ee5b1569c01d0ace60dc4, 914 | 40058b7e8ad30b28f9774a31d67ce3ca, 20 pp. |
| final | c9571e2afa4d85a2b49484b9a7139d30, 912 | 0c39572c4ef41225209043b8bc735abe, 20 pp. |

Method: `code_audit1/fixes.diff` was applied without changes (`patch -p1`, result md5 90134a063d6c14aa8f20758771fa1ce4). Then the fixes of audit 2 and the points of the section "Deviations" were merged by hand. Apart from the entries below the final text is that version.

## 1. The promotion (audit 1, Section 1; audit 2, Section 6)

Exact old and new texts: `code_audit1/fixes.diff`.

- **Theorem 1** is stated for all even N ≥ 4 and all p < N/2 coprime to N (draft 2: N = 4, p = 1 only). New **Corollary 1**, with proof: every radius r ≥ 1, centrally symmetric bodies, also near the unit disc.
- **Theorem 2** (reduction to a twist map) is stated for all N and p. Its proof is the former proof of Lemma 2.2, which disappears; so Section 2 has only Lemma 2.1, and (1.2) replaces (2.4) of draft 2.
- Section 10: the proof of Theorem 1 for general N and p.
- Section 11, "Remarks": the former Remark 11.1 is replaced by three short remarks (the role of the disc; the case N ≡ 2 mod 4, where the rotated body is −K; the number of common boundary points).
- Abstract, Sections 1.2–1.4, Organization, first lines of Section 2: adapted. Section 1.4 explains the case N = 4, and says so.

## 2. Fixes of audit 1

| | Place | Change |
|---|---|---|
| M1 | Proposition 7.1(c) | only the points that start in [X+0.4, X+2.6] |
| M2 | Section 3.3 | decreasing curves on an interval in (0,∞), not only near 0 |
| M3 | (4.3) | punctuation |
| M4 | Section 1.3 | Theorems 1, 2, 4 and Lemma 2 of [BL01] by number; their remark on several invariant curves of one map |
| M5 | Section 1.3 | the unrefereed manuscript of October 2026 on all dimensions n ≥ 4 is mentioned (see deviation 1) |

## 3. Fixes of audit 2

| | Place | Change |
|---|---|---|
| M1 | Theorem 1(2) and its proof | B ⊂ int K for every ε; contained in the promoted theorem |
| M2 | Section 10.2 | one sentence: why the curve is a graph between X_∘ and X₀ (verbatim) |
| M3 | Conventions | constants depend at most on N and p (see deviation 2) |
| M4 | Lemma 9.2 | ε₁ ≤ min{c₀, c₁/8} (verbatim) |

## 4. Deviations from the audits, all in wording

1. **M5 of audit 1.** "contains exact counterexamples in every dimension" → "claims exact counterexamples of this kind in every dimension". The manuscript is unrefereed, and its proof was not checked here. That it exists and claims this was checked in the text (abstract and Theorem 1.1).
2. **Conventions.** The two audits propose different sentences; the clause of audit 2 on N = 4, p = 1 is obsolete after the promotion. New: "Constants are *absolute* if they depend at most on the integers N and p in Theorem 1, which are fixed throughout the proof."
3. **Abstract.** Added: "with the closed unit disc in its interior". The abstract of `fixes.diff` did not say this, and near r = 1 it matters.
4. **Section 1.5, first sentence.** "We do not know whether there are two different bodies with real-analytic boundaries and equal tangent chords." → "This paper does not decide whether …". Reason: `code_audit2/optional_analytic.diff` contains a proposed proof that such bodies exist. It is unchecked, so the paper neither claims it nor says that nothing is known.
5. **Remark 11.3.** "If r = sec(πp₀/q₀) with q₀ odd and ε is small" → "… with q₀ odd in Corollary 1 and ε is small" (r is defined only there).
6. **Layout.** One line more on page 1, so that Theorem 1 is not split between two pages.

## 5. Optional suggestions, not applied

- Audit 1: a remark on inner bodies that are not discs (a different question).
- Audit 2: Section 6, remark (c) (p odd but not coprime to N); `code_audit2/optional_general.diff` (another version of the promotion).
- Audit 2: `code_audit2/optional_analytic.diff`, a new section with a second construction that would give real-analytic boundaries. **This would be a new theorem. It is not mentioned in the audit report, was still being edited at 01:28 PT, and nobody has checked it.** It needs its own hostile audit before any use.

## One more reference (22 December 2026, 21:22 PT; version number unchanged)

1. Section 1.3.
   - Old: `Uniqueness holds for polygons \cite{XMC08} and for polytopes in every dimension \cite{Yas11}.`
   - New: `Uniqueness holds for polygons \cite{XMC08}, for polytopes in every dimension \cite{Yas11}, and, if the chords lie on the geodesics that are tangent to a disc, for convex polygons in the hyperbolic plane \cite{GK15}.`
2. bibliography, new entry.
   - Old: `\bibitem[Had26a]`
   - New: `\bibitem[GK15]{GK15} V.~Gorkavyy, D.~Kalinin, \emph{Barker--Larman problem for convex polygons in the hyperbolic plane}, Results Math. \textbf{68} (2015), no.~3--4, 519--525.

\bibitem[Had26a]`

No theorem, proof or number of a statement changed. From `main.tex` md5 1be77b3690800eae83bf6c2b2f1463c4 to md5 2a3d90e48b47b0ecd69bfb213c89f9ef; `main.pdf` md5 5866104ac8073cb8d397cfc56db29bb4, 28 pages.
