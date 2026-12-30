Curated by Paata Ivanisvili

# REVISIONS: "Fixed points of the projection body operator in dimension three that are not strictly convex"

| Version | `main.tex` | Remark |
|---|---|---|
| draft 1 (03:02 PT, 22 December 2026, 12 pages) | a1dae529247aef72b727e0b7f407fc6f | read completely by both paper auditors (0 fatal; 1 major point on credit; 8 and 10 minor points) |
| **version 1.0, final** (04:08 PT, 22 December 2026, 17 pages) | 735987715a01ad5b02cf05317bdf0503 | this version |

## A. Fixes of the two paper audits

A1 = `AUDIT_paper_1.md` (`code_audit1/fixes.diff`), A2 = `AUDIT_paper_2.md` (`code_audit2/fixes.diff`). All fixes are applied. No statement and no proof of draft 1 was changed.

| Place | Change | A1 | A2 | Text used |
|---|---|---|---|---|
| Section 1.1 | Petty's conjecture only for d ≥ 3 | m2 | m2 | A2 |
| Section 1.1 | Bourgain and Lindenstrauss asked the question in 1988; earlier problem lists | M1 (1a) | – | A1 |
| Section 1.1, quotation | "Section 1" of [FNRZ11] in place of a page number that nobody could check | – | m6 | A2 |
| Section 1.2, after Theorem 3 | Weil's proof is based on a count of this kind | M1 (1c) | – | A1 |
| Section 1.3, Polytopes | Weil's count of faces, its limits, and its relation to the theorem of de Bruijn and Erdős | M1 (1b) | – | A1 |
| Section 1.3, Polytopes | "up to a translation" in Weil's theorem | – | m2 | A2 |
| Section 1.3, The constant | the preprint [CFLXX26] "gives a proof, which we have not checked" | – | m3 | A2 |
| Section 1.3, Intersection bodies and polar projection bodies | class of bodies and centre named; two preprints on K ↦ (ΠK)° | – | m7 | A2 |
| Section 1.4 | the value of a point is later called its type | m6 | – | A1 |
| Section 1.5 | what exactly stays open; conjecture on smooth fixed points (Brauner, Ortega-Moreno) | m3 | – | A1, see below |
| Section 1.5 | example B × [−1,1] in ℝ⁴ | – | m8 | A2 |
| Abstract | which laws agree in the two triangles | m4 | – | A1 |
| Section 2.2 | list of sections of [Sch14] | m8 (5.3) | m9 (10.9) | both |
| Section 2.3 | the formula of Lemma 2.1 is known in all dimensions | m1 | – | A1 |
| Section 3, proof of Proposition 3.3 | N′ defined; ∫d(ℓ) dm′(ℓ) in place of ∫d dm′ | – | m4 | A2 |
| Section 4 | Lemma 4.1 is known in substance (Möbius net); three references | – | m1 | A2 |
| Section 5, first sentence | meaning of ℙ and (X,Y,Z) | m7 | m5 | merged, see below |
| Remark 5.2 | equality only for finite entropies | m5 | – | A1 |
| Section 6 | 𝔼, 𝔼* and 𝔼[ξ;F] defined | – | m4 | A2 |
| Preamble, date line | two unused macros deleted; version and date | remark | m10 | both |
| References | [BL88], [BO25] (A1); [Che26], [HR06], [HS96], [IR04], [Zha26] (A2) | | | |

**Where the two audits touch the same text.** (1) Section 5: "In this section we prove Theorem 3, and ℙ and (X,Y,Z) have the meaning of that theorem." That K plays no role in Sections 4 and 5 is said once, before Lemma 4.1 (text of A2, m1). (2) Section 1.5: in the text of A1 the words "near the ball" are replaced by "for bodies close to an ellipsoid (Theorem 7)", because of the addition B.

## B. Addition at the merge: Section 9 with Theorems 6 and 7

By instruction of the coordinator (03:57 PT), after both paper audits were closed. **The two paper auditors have not seen this part.** Its status:

- Theorem 6 (comparison of two solutions) and Theorem 7 (bodies close to an ellipsoid) are claims 6 and 7 of the target. They passed the hostile audit A2 (`audit_hostile_A2.md`: VALID WITH FIXES, all fixes applied) and the blind reconstruction A2 (all claims VALID).
- The printed proofs are those of `blind_reconstruction_A2.md`, shortened (2.7 pages). The merger, who is the hostile auditor of A2, has derived every line of that text and of the printed version again.
- Differences from the checked text: other names (Λ in place of 𝒫, N̂ in place of N°, 4/5 and the other constants unchanged); inequality (6.1) there is replaced by the reference to the proof of Lemma 8.1, which is the same inequality with the same proof; in the case of equality in Theorem 7 (c) the bodies Π^{2m}K are homothetic to K, so (a) applies directly.
- Text that belongs to the addition: the last sentence of the abstract but one; Theorems 6 and 7 with the definitions before them (Section 1.2); in Section 1.3 the paragraph on bodies near the ball and the paragraph on logarithmic Minkowski inequalities (credits as asked for in the hostile audit A2); the references [BLYZ12], [vH23], [Xi23].
- The title is unchanged. The equation (2.5) and Theorem 1 are used for Theorem 6; the proof of Theorem 7 does not use Theorem 1.
- Second reading of the printed Section 9 by the coordinator, 22 December 2026, 20:30 PT, line by line (Lemmas 9.1–9.3, Proposition 9.4 with the claim in its proof and the interpolation, Lemmas 9.5 and 9.6, Theorem 6, all parts of Theorem 7): correct and complete, no change.

## C. Optional additions of the auditors: not included

- A1, `optional_all_dimensions.diff`: purely atomic solutions of Π²K = cK in all dimensions are linear images of products of segments and planar bodies. Its author asks for a second check; there is none yet.
- A2, `optional.diff`: Theorem 3 contains the theorem of de Bruijn and Erdős for the real projective plane. No second check either, and not needed.

## Note of 22 December 2026, 19:39 PT: three status sentences

1. `main.tex`, line 148
   - Old:
```
… $d=3$ a proof of this inequality is given in the unrefereed preprint \cite{CFLXX26}, which we have not checked.
```
   - New:
```
… $d=3$ a proof of this inequality and of its case of equality is given in the unrefereed preprint \cite{CFLXX26}; two readers of this project have checked this proof and found no gap.
```
2. `main.tex`, line 164
   - Old:
```
… bodies close to an ellipsoid (Theorem~\ref{thm:near}). The two inequalities for …
```
   - New:
```
… bodies close to an ellipsoid (Theorem~\ref{thm:near}). (Note added on 22 December 2026: moreover, every solution close to a prism whose base is not a parallelogram is a prism \cite{N108}.) The two inequalities for …
```
3. `main.tex`, line 164
   - Old:
```
… only among polytopes, among bodies of revolution and near the ball; if the proof in …
```
   - New:
```
… only among polytopes, among bodies of revolution, near the ball and near certain direct sums of solutions \cite{N108}; if the proof in …
```
4. `main.tex`, line 746 (inserted)
```
\bibitem[N108]{N108} Curated by Paata Ivanisvili, \emph{Fixed points of the projection body operator}, problem sheet N108 (with proofs) of a collection of open problems found in the papers of F.~Nazarov, December 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `29528d3e2985adc932196e62f7c1efef`, `main.pdf` md5 `59339a801baa1ca90f7eb4bc73be3eae`, 17 pages.

## Version 1.1 (28 December 2026, 12:25 PT): the text of 18 December has been read

Reason: Sections 1.3 and 1.5 said that we had not checked the text of A. Vázquez of 18 December 2026. Its proof of the reduction for every d (Sections 1 and 2 of that text) was read line by line by two automated readers of this project (first reader: `catalog/recheck/sweep5_A.md`, Section 5; second reader: 28 December 2026); both found no gap. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors.

1. Date line
   - Old:
```
\date{Version 1.0, 22 December 2026}
```
   - New:
```
\date{Version 1.1, 28 December 2026}
```
2. Section 1.3, A reduction in every dimension
   - Old:
```
An unrefereed text of V\'azquez \cite{Vaz26} of 18~December 2026, which we have not checked, gives a proof of the following statement: for every $d$, each solution
```
   - New:
```
An unrefereed text of V\'azquez \cite{Vaz26} of 18~December 2026 proves the following statement (two automated readers of this project have read the proof and found no gap; note of 28~December 2026): for every $d$, each solution
```
3. Section 1.5, What stays open
   - Old:
```
if the proof in \cite{Vaz26} is right, it remains to describe the smooth solutions whose generating measure has full support.
```
   - New:
```
by \cite{Vaz26} it remains to describe the smooth solutions whose generating measure has full support.
```
4. Bibliography, [Vaz26]
   - Old:
```
weil-second-projection-body-smooth-factor-reduction.md}{commit 116bc1458}.
```
   - New:
```
weil-second-projection-body-smooth-factor-reduction.md}{commit 116bc1458} (not accessible on 28~December 2026).
```

Build: three pdflatex passes, no over- or underfull boxes; 17 pages (unchanged). `main.tex` md5 `0e1c2564e176a0de6c8ad55341d039da`, `main.pdf` md5 `93e4db0acba5f5cb623aefae0d7193d8`.

## 29 December 2026, 15:10 PT: version 1.2.

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 4 (N108).

1. version line (line 35 of the text before)
   Old:
```tex
\date{Version 1.1, 28 December 2026}
```
   New:
```tex
\date{Version 1.2, 29 December 2026}
```

2. Section 1.3, a reduction in every dimension (line 146 of the text before)
   Inserted after
```tex
We learned of this text after the present paper had been completed.
```
   the text
```tex
 (Note added on 29~December 2026: a later preprint of Abas \cite[Theorem~1, Corollary~2]{Aba26a}, of 27~December 2026 and not refereed, proves for every $d\ge3$ that each solution of \eqref{eq:P2} is a linear image of a cartesian product of segments, centrally symmetric planar bodies and solutions of dimension at least $3$ that are real-analytic with positive curvature. Two automated readers of this project have read the proof of Theorem~1 there and found no gap. For $d=3$ this contains Theorem~\ref{thm:main} and adds the analyticity and the curvature. A second preprint \cite[Corollary~2]{Aba26b}, not checked by us, proves for every $d\ge3$ that the solutions close to an ellipsoid are ellipsoids; for $d=3$ compare Theorem~\ref{thm:near}.)
```

3. Section 1.5, what stays open (line 164 of the text before)
   Inserted after
```tex
by \cite{Vaz26} it remains to describe the smooth solutions whose generating measure has full support.
```
   the text
```tex
 By \cite{Aba26a} the question is, for every $d\ge3$, whether all real-analytic solutions with positive curvature are ellipsoids.
```

4. reference: the public repository is no longer accessible (line 758 of the text before)
   Old:
```tex
 (not accessible on 28~December 2026)
```
   New:
```tex
 (no longer public on 29~December 2026)
```

5. new references (line 710 of the text before)
   Inserted before
```tex
\bibitem[AIM]{AIM}
```
   the text
```tex
\bibitem[Aba26a]{Aba26a} O.~Abas, \emph{Fixed points of the second projection body operator are analytic or split}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693580.

\bibitem[Aba26b]{Aba26b} O.~Abas, \emph{Iterated projection bodies near ellipsoids: sharp convergence rate without regularity assumptions}, unrefereed preprint, 27~December 2026, DOI 10.5281/zenodo.25693637.
```

md5 before: `main.tex` 0e1c2564e176a0de6c8ad55341d039da; after: `main.tex` 33d4b5bbe323cb51985baeca87a2e882, `main.pdf` 001c2191096e79bfcb70993e75af12d1, 17 pages. Every old string occurred exactly once.
