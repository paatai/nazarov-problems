Curated by Paata Ivanisvili

**29 December 2026, 15:19 PT: one sentence on convex bodies of revolution, one reference, dead links marked.**

Section 1.3: for two origin-symmetric convex bodies of revolution neither smoothness nor a common axis is needed, by a later preprint of Zh. Wang (28 December 2026, DOI 10.5281/zenodo.25743614, not refereed; statement read, not checked by us). The public repository github.com/aadrianvv/kiwi-math-slopdrop is no longer accessible (error 404 on 28 and 29 December 2026). The references to it now say so; commit and date are kept. Nothing else changed. No theorem, proof or number of a statement changed. **The new sentences were not read by the paper auditors.** The paper stays FINAL. Exact old and new text: `REVISIONS.md`.
`main.tex` md5 `910acd7cd38d6a1626b12983a88394c6`, `main.pdf` md5 `cfb0d2ba8ee8812869d50fc1297be452`, 22 pages (as before). Build: three or more runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch folder; no errors, no undefined references, no overfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
The text before: `main.tex` md5 `37cb9d4f78e3dc3c6331b60f4d3fe568`, `main.pdf` md5 `3661294a3c1f6401558aedca9d6d2cd4`; the md5 sums and page numbers further below belong to it or to older versions.

**28 December 2026, 13:43 PT: notes added in Sections 1.2 to 1.5, two references.** D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch gave a later proof, in all dimensions: for every n ≥ 3 there are two non-congruent origin-symmetric convex bodies in ℝⁿ with equal surface areas of all central hyperplane sections (Hexagon 2612.06353v1, 23 December 2026, Theorem 3; unrefereed; read, not checked line by line; announced in arXiv:2612.37613v1, submitted on 22 December 2026 at 10:06 PT). In arXiv:2612.37613v1 they prove, in all dimensions and without a computer, uniqueness if one of the two bodies is a ball (proof read by two automated readers of this project, no gap found). Theorem 1 of this paper (n = 3) was recorded on 22 December at 06:34 PT. No theorem, proof or number changed. Old and new text at the end of this file.

**28 December 2026, 12:15 PT: note added in Section 1.3 (bodies of revolution), one reference.** The theorem of Howard, Nazarov, Ryabogin and Zvavitch, as it is reported in the literature for two star bodies of revolution, needs a further assumption: a draft of A. Vázquez Velasco (13 December 2026, not refereed; proof read by one automated reader, no gap found) gives two different such bodies, with C^∞ radial functions and equal section perimeters; they are not convex. The theorem is not used in this paper: for smooth bodies of revolution with positive curvature Lemma 4.2 is used. 22 pages as before; no theorem, number or proof changed; the new sentences were not read by the paper auditors. Old and new text at the end of this file.

**22 December 2026, 16:48 PT: note added in Section 1.5 (higher dimensions), two references.** The sentence that called the cases n ≥ 4 open was out of date: two research drafts of A. Vázquez Velasco of 22 December 2026 (not refereed, not checked by us) give a negative answer for i = 1, k = n − 1, n ≥ 4, and a later proof for n = 3. 22 pages as before; no theorem, number or proof changed.

**22 December 2026, 15:15 PT: outdated status sentences corrected.** Section 1.3, paragraph "Comparison" (Eriksson cited besides Tao); reference [Eri26]; the note in Section 1.4 (constant perimeters: answered positively) was added at the same time by another worker; the md5 sums belong to the text with both changes. No theorem, proof or number of a statement changed; not read by the paper auditors. `main.tex` md5 e8127e4ab5c623460f1a755f6c4ac0bc, `main.pdf` md5 374ed940f0bd38f8d66d286ff23ace3c, 22 pages (other md5 sums in this file are older).

# STATUS — `paper/section-perimeters-nonuniqueness/` (N115; relation to N114)

Status: FINAL (both paper audits: ACCEPT WITH FIXES, all fixes applied)

**Note of 22 December 2026, 15:11 PT (version 1.1):** the case in which one of the two bodies is a ball is answered in `paper/constant-section-perimeters-r3` (Theorem 1; computer-assisted). The sentences of this paper that called it open are replaced: abstract, Section 1.4, last sentence of Section 11.3; one new entry [P3] in the bibliography. Old and new text at the end of this file. No theorem, proof or number changed, still 22 pages. The text before this note had `main.tex` md5 `46c0d7c8d6fda1a68afaa78f1942a8ba`, `main.pdf` md5 `88b090a452d8f8735d4a66ee8fdce697`; it is version 1 (`main.tex` md5 `f5decf588d876648fbaec4827eb679f0`) with one change of 15:08 PT that is not part of this note: in Section 1.3, "Comparison", the credit to [Eri26] and its entry in the bibliography.

Version 1, 22 December 2026, 07:18 PT (draft 1: 05:20 to 06:53 PT). The target is VERIFIED (`targets/central-section-perimeters-2/AUDIT.md`).

Title: *Origin-symmetric convex bodies are not determined by the perimeters of their central sections* (amsart, 22 pages).
Target: `targets/central-section-perimeters-2`.

| File | md5 |
|---|---|
| `main.tex` | `37cb9d4f78e3dc3c6331b60f4d3fe568` |
| `main.pdf` | `3661294a3c1f6401558aedca9d6d2cd4` |
| `AUDIT_paper_1.md` | `50879eb700fb4e23b0215ac658afbbc3` |
| `AUDIT_paper_2.md` (with an addendum) | `aac5ab5b95ad474ab1a008f020a57df2` |
| `code/check_formulas.out` | `29ea395be98ba18a45d912bdbf81b690` |
| `code/check_formulas.py` | `dc96037744fb864b77db74a6fee994b7` |
| `code/constant_perimeters_search.out` | `c5f330eda6ae8798842bd9849d9db385` |
| `code/constant_perimeters_search.py` | `5cafc75fb2889126c08948100062baf8` |
| `code/figure_data.out` | `c180c464218a6fbaa5a9d6717bd87749` |
| `code/figure_data.py` | `0594d246511531e34908809ef72ddc61` |
| `code/long_body_check.out` | `906705151fb2c144eb09db594315fa81` |
| `code/long_body_check.py` | `f79332b38c00ebb2520aa968df69e91e` |
| `code/pair_aspect3.out` | `8892dd4284c9779948448a104ac736af` |
| `code/pair_aspect3.py` | `b1ab600a4558021f9512442c172edd85` |

Sources used: `constructor_A.md` md5 `fc09eb04138bbc0236feb6e4db0fd3e3` (the frozen text with md5 5dd7358867eaae64d3d3e33e6ea75544, with the appended errata), `NOTE_N114.md` md5 `2b276b1303d2c14ab1ad0358aa05e693`, `audit_hostile_A.md` md5 `26f6b5d942326773ae03f4ec4231aca9`, `audit_hostile_B.md` md5 `b980334dbf8631df3e3e7671de23df1a` (state of 06:47 PT), `blind_reconstruction_A.md` md5 `c3412beb69cfc2ac76fd6a97b6faa53a` (state of 06:40 PT), `AUDIT.md`. All three checks: every claim VALID, no required fix; their additions and corrections of wording that concern the paper are included.

## Results
- **Theorem 1.** (a) There are origin-symmetric convex bodies K_1, K_2 in R^3 with C^infinity boundaries of positive curvature and with equal perimeters of all central sections such that K_1 is a body of revolution and K_2 is not; uncountably many pairs, arbitrarily close in C^m. (b) All images of K_2 under rotations about the axis of K_1 have the same perimeters, and uncountably many of them are different.
- **Theorem 2.** Uniqueness fails at first order: at some body of revolution the linearized operator has a nontrivial even smooth kernel element.
- **Proposition 3.1.** A zero of odd order of a finite determinant along a path of bodies of revolution gives pairs of bodies.
- **Proposition 3.2 (not in the report, see below).** For an open dense set of bodies the linearized operator is injective, and near such a body uniqueness holds.

## Differences from the report
1. The parts of Theorem 1 have changed places: part (a) here is part (b) of the report. The other part now follows from it in a few lines (this shorter way is in both hostile audit A and the blind reconstruction). So the spaces X_n^- of the report are not needed.
2. The last sentence of Theorem 1(a) is sharper than in the report: the pairs converge to one body K_0. ("Arbitrarily close to each other" alone would be trivial, because one can dilate a pair.)
3. **The Nash-Moser theorem is not used any more.** Following Section 1 of the blind reconstruction, Lemma 2.4 shows that the perimeter map is analytic from H^k to H^{k+1/2} (integration by parts along the circles), so the implicit function theorem in Banach spaces is sufficient in Proposition 3.1; the smoothness of the solutions is Step 3 of its proof. The text is written for gauge functions, and the smoothness is proved with a bordered operator instead of a calculus for weights of finite smoothness.
4. Lemma 2.3 (ellipticity) is proved with the explicit kernel of the operator R T_omega on the projective plane, not with Egorov's theorem.
5. Smoothing (Section 8.3): the second derivative is changed only inside (0, v_c), so the body coincides with the exact spherical ends for z/rho >= v_c. This simplifies Lemma 9.1.
6. **New, not covered by the checks of the target; checked and found correct by both paper auditors:** Proposition 3.2 (for an open dense set of bodies the perimeter map is a local diffeomorphism; short complete proof; not used elsewhere); Remark 7.2 (why the mode 2 does not work; not used); in Section 1.3 the remark that the central section of a symmetric body has the largest perimeter among the parallel ones; in Section 1.5 the remark that a negative answer in dimension n implies one in dimension n-1 for the same k and i.
7. No theorem for dimensions n >= 4 or for other intrinsic volumes: the proof does not give one. Section 1.5 says what is missing.
8. The change of sign (Sections 5 to 9) follows the report. The blind reconstruction has another proof of it (long ellipsoids of revolution); it is not in the paper.
9. Two readers who saw only the draft found no error in the proofs; their minor points are included.

## The paper audits and the final text
- **Paper audit 1** (07:04 PT, on draft 1 with md5 d90d9ed5dfb36b0ecc43a28c4a4d3c7a): ACCEPT WITH FIXES, 0 fatal, 0 major, 5 minor. All five applied exactly as in `code_audit1/fixes.diff`: coordinates of the harmonics and meaning of the accuracy in Section 11.2, the statement attributed to [He26] in Section 1.3, the letters of two numbers in Section 8.3, the choice of m_0 in Lemma 2.2.
- **Paper audit 2** (06:23 PT, on an earlier state with md5 4ee8babfc10c378d333d80a5b9ac9eb8): ACCEPT WITH FIXES, 0 fatal, 0 major, 6 minor. All six were already included in draft 1 (checked again at the merge), so `code_audit2/fixes.diff` was not applied. The parts that were rewritten after this audit (Section 2, Section 3.2, Proposition 3.2(ii), Theorem 1(a), Step 5 in Section 10) were read by both auditors; see the addendum in `AUDIT_paper_2.md`. No new issue.
- **Added at the merge, not in the audits** (ordered by the coordinator): one sentence in Section 1.3 on the local uniqueness theorem for convex bodies near the ball (N114, `targets/central-section-perimeters-3`, audit and blind reconstruction VALID; cited as [P2]), and the corresponding correction in Section 1.4 (constant perimeters: the answer is positive also near the ball in the Hausdorff metric). The label [P] is now [P1]. No theorem and no proof changed.
- Deviations from the audits: none.

## What a referee should check first
1. Lemma 6.3 (decay along the side, uniform in the length) and Lemma 9.2 (limit of the determinant).
2. Section 8.4 (the two orthogonality relations at the spherical ends).
3. Proposition 9.3: only necessary conditions at the poles are used, together with the index 0.
4. Section 10, Steps 2 to 5 (parity argument for the higher modes).
5. Lemma 2.4 (no loss of derivatives) and Step 3 of the proof of Proposition 3.1 (smoothness).

## Literature
Checked on 22 December 2026: Crossref data of the cited articles and books; the text of [ANRY23], [RYZ13], [RY13], [Yas10], [Rus08], [Gar26] for the quotations and numbers; [SSV12] for Theorems 6.2 and 7.3; [Qui80] for Theorem 2.1. [Gar06] is cited after [Rus08], [Yas10] and [RYZ13] (Problem 7.6, Theorem 7.2.3, Corollary 7.2.7). [HNRZ] is unpublished and was not seen. Searches (web, arXiv) found no earlier answer to the question.

## Numerics (Section 11; evidence only, not used in the proofs)
`long_body_check.py` was written for the paper and does not use the code of the target folder; the other scripts are cleaned copies. The data of Figure 1 come from `figure_data.py`. All outputs are stored as `*.out`; each script runs in at most two minutes on one core.

## Earlier paper
`paper/central-section-perimeters` has a dated note (version 1.1; exact changes in its `REVISIONS.md`). It cites Theorem 1, Theorem 2 and Lemma 2.3 of this paper. If a check fails, restore its version 1, revision 1.

Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no warnings, no undefined references, no overfull or underfull boxes. Acknowledgments: the prescribed sentence, once. No git command that writes was run.

## Version 1.1 (22 December 2026, 15:11 PT): old and new text

1. Abstract
   - Old:
```
The case in which one of the two bodies is a ball remains open.
```
   - New:
```
In contrast, a ball is determined, among all origin-symmetric convex bodies, by the perimeters of its central sections; this is proved in a companion paper.
```
2. Section 1.4
   - Old:
```
It remains open, and Theorem~\ref{t:main} gives no direct information about it. The answer is positive if $K$ is a body of revolution
```
   - New:
```
When this paper was written, it was open. In the meantime it has been answered positively, with a computer-assisted proof \cite[Theorem~1]{P3} (note added on 22 December 2026). Theorem~\ref{t:main} gives no direct information about it. A positive answer was known before if $K$ is a body of revolution
```
3. Section 1.4
   - Old:
```
is that a positive answer cannot be obtained as a special case
```
   - New:
```
is that the positive answer cannot be obtained as a special case
```
4. Section 1.4, last sentence
   - Old:
```
describes a numerical experiment that points to a positive answer.
```
   - New:
```
describes a numerical experiment that pointed to this answer.
```
5. Section 11.3, last sentence
   - Old:
```
So this points to a positive answer to the question in Section~\ref{ss:constant}.
```
   - New:
```
This agrees with the positive answer to the question in Section~\ref{ss:constant}, which was not known when the experiment was made.
```
6. Bibliography, new entry
   - Old:
```
\bibitem[Qui80]{Qui80}
```
   - New:
```
\bibitem[P3]{P3}
Curated by Paata Ivanisvili, \emph{Origin-symmetric convex bodies with constant perimeters of central sections are balls}, companion paper, 2026.

\bibitem[Qui80]{Qui80}
```

## Note of 28 December 2026, 12:15 PT: old and new text

1. Section 1.3, bodies of revolution
   - Old:
```
Howard, Nazarov, Ryabogin and Zvavitch \cite{HNRZ} proved uniqueness in the class of origin-symmetric star bodies of revolution with $C^1$ radial functions; the preprint is unpublished, and we rely on the reports in \cite[\S3]{RYZ13} and \cite[p.~12]{Gar26} (\cite[\S1]{Yas10} mentions only the case in which one of the bodies is a ball).
```
   - New:
```
According to the reports in \cite[\S3]{RYZ13} and \cite[p.~12]{Gar26}, Howard, Nazarov, Ryabogin and Zvavitch \cite{HNRZ} proved uniqueness in the class of origin-symmetric star bodies of revolution with $C^1$ radial functions; the preprint is unpublished and we have not seen it (\cite[\S1]{Yas10} mentions only the case in which one of the bodies is a ball). If one of the bodies is a ball, this is true \cite[Corollary~B.1]{P1}. For two arbitrary bodies of this class a further assumption is needed: a research draft of V\'azquez Velasco \cite{Vaz26c} (13~December 2026, not refereed) gives two different origin-symmetric star bodies of revolution about the same axis with $C^\infty$ radial functions and equal perimeters of all central sections; neither of them is convex. (Note added on 28 December 2026; one automated reader of this project has checked the proof in \cite{Vaz26c} and found no gap.)
```
2. Bibliography, new entry
   - Old:
```
\bibitem[Yas10]{Yas10}
```
   - New:
```
\bibitem[Vaz26c]{Vaz26c}
A.~V\'azquez Velasco, \emph{Symmetric smooth star bodies with identical central-section perimeters}, research draft (not refereed; automated assistance disclosed by the author), 13~December 2026, 14:05~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4d7bad8686/research/gardner-star-section-perimeters/PROOF.md} (not accessible on 28~December 2026).

\bibitem[Yas10]{Yas10}
```

## Notes of 28 December 2026, 13:43 PT (preprints of Ryabogin, Tatarko, Yaskin and Zvavitch)

1. Section 1.2, novelty
   - Old:
```
So Gardner's question has a negative answer. As far as we know, the theorem is new.
```
   - New:
```
So Gardner's question has a negative answer. As far as we know, the theorem is new. (Note added on 28 December 2026: Ryabogin, Tatarko, Yaskin and Zvavitch \cite[Theorem~3]{RTYZb} gave a later proof that covers all dimensions. For every $n\ge3$ they construct two non-congruent origin-symmetric convex bodies in $\R^n$ whose central hyperplane sections have equal surface areas. The proof is public since 23 December 2026; the result was announced in \cite{RTYZ}, which was submitted on the day on which this paper was written.)
```
2. Section 1.4, constant perimeters
   - Old:
```
In the meantime it has been answered positively, with a computer-assisted proof \cite[Theorem~1]{P3} (note added on 22 December 2026).
```
   - New:
```
In the meantime it has been answered positively, with a computer-assisted proof in \cite[Theorem~1]{P3} and without a computer, in all dimensions, in \cite[Theorem~1]{RTYZ} (notes added on 22 and 28 December 2026).
```
3. Section 1.5, higher dimensions
   - Old:
```
It would then be sufficient to find a determinant that changes its sign. We have not studied these signs for $n\ge4$.
```
   - New:
```
It would then be sufficient to find a determinant that changes its sign. We have not studied these signs for $n\ge4$. (Note added on 28 December 2026: for $i=n-2$ and $k=n-1$, that is, for the surface areas of the central hyperplane sections, this has now been done in \cite{RTYZb}; the answer is negative for every $n\ge3$.)
```
4. Section 1.3, without symmetry
   - Old:
```
which gives nothing for symmetric bodies.
```
   - New:
```
which gives nothing for symmetric bodies. The answer is negative even if one of the two bodies is a ball \cite[Theorem~1]{RTYZb} (note added on 28 December 2026).
```
5. New references [RTYZ] and [RTYZb]
   - Old:
```
\bibitem[Rus08]{Rus08}
```
   - New:
```
\bibitem[RTYZ]{RTYZ}
D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{A characterization of the Euclidean ball by the surface areas of its central sections}, preprint, 22~December 2026, arXiv:2612.37613v1.

\bibitem[RTYZb]{RTYZb}
D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{Counterexamples to uniqueness from the surface areas of central sections}, unrefereed preprint, Hexagon 2612.06353v1, 23~December 2026, \url{https://hexagonmath.org/2612.06353v1}.

\bibitem[Rus08]{Rus08}
```
