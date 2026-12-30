# Revisions — paper/intersection-twisted

## Round 1 (2026-12-07 13:48 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/it_before_rev.tex (md5 da5cab24dce18c56687516e10a87f974); after: `main.tex` md5
05e1ad4a885cb1689849e60426471ca5, `main.pdf` md5 7029196e8948cb6dff99e65a435322b5 (17 pp.).

| Request | Location | Change |
|---|---|---|
| R1 (both audits; required) | bibliography [FNRZ10] | arXiv title "The behavior of iterations of the intersection body operator in a small neighborhood of the unit ball" |
| Audit 1 R2 (required) | Remark 3.3, "The chain" | "the paragraph on null sets gives" |
| Audit 1 R3 + audit 2 R2 (required; merged) | §1.3; `STATUS.md` Prop. 4.1 row | Lin's Thm 1.2 covers T = c·Id for every period (applied to I^{2m}K = c′K); for general T it is the first step of the proof of Theorem A |
| Audit 2 R3 (required) | §1.3 | "Before \cite{Lin26} appeared, Spektor wrote that"; "In view of \cite{Lin26} and \cite{MSY25}, Theorem~A should nevertheless be regarded as a short consequence of known results." |
| Audit 2 R4 (= audit 1 R4; required; audit 2's grid-robust text) | §8.2 | the distances: below 2.3 from j = 9 (first orbit) and from j = 11 (second orbit), still above 5 at j = 9, 10 |
| Audit 2 R5 (required) | §8.2 | discretization caveat for r = 0.03 (24000-colatitude grid: second orbit, j ≥ 7, β up to 1.6%, d_BM up to 8.3%) |
| Audit 1 R5 (required) | abstract | "We observe that it does, also without the symmetry assumption, so that the class of the ball is the only fixed and the only periodic point, …" |
| Audit 2 R6 (required) | abstract | "that $I^2K=cRK$ with $c>0$ and $R$ orthogonal forces $RK=K$, in every dimension $n\ge2$" |
| Optional: audit 2 O1 (= audit 1 O2), O2, O4, O5; audit 1 O3, O5; audit 1 O6 + audit 2 O3 (merged) | abstract; §8.1; §1.3; after Prop. 4.1; §1; proof of Prop. 4.3(b); after Lemma 2.9 | "the $\GL(n)$-invariant quantity"; "three smooth bumps"; [LZ97, Prop. 2.7]; I²K = cRK wording; "its first nine iterates"; the converse in (a) applies to every A′; FNRZ's decay order k^{−(d−2)/2} and why it does not affect FNRZ's Theorem 1 |

Not applied (optional): audit 1 O1 / audit 2 O6 (pdfsuppressptexinfo), audit 1 O4 ("is open." matched twice), audit 2 O7 (grid-size parameter in
the script). Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 17 pp.; metadata unchanged.

## Round 2 (2026-12-07 14:06 PT), after the round-1 re-reviews (both auditors: the same single remaining change, then PASS)
`main.tex` md5 9ff3bba6f201b48f6cffbd5fca9c375e, `main.pdf` md5 923ff9a453333b5b4c845c3a9c8cdacd (17 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 and audit 2 re-reviews (identical, required) | §1.3 | "applied to $I^{2m}K=c'K$" → "applied to $I^{2r}K=c'K$" (m is also Lin's index n − 1; r is the period of the previous paragraph) |

## Version 1.1 (2026-12-22 02:13 PT): credit to the second version of a cited preprint

Reason: Y. Lin, arXiv:2611.23812 (version 1, 18 November 2026, 04:16 UTC) has a second version, Y. Lin and Z. Tang, *Fixed and periodic shapes of
bi-dual intersection operators with integer indices* (15 December 2026, 11:36 UTC; public since 16 December). Its Theorem 1.1 with m = n − 1, q = n and
(7.31) contains the case T = c·Id of Theorem A for every period. The paper said that this consequence "is not stated in [Lin26]", which is true for
version 1 only. No theorem, proof, number or label of the paper changed.

| Location | Old | New |
|---|---|---|
| §1.3, first paragraph | "… the operator of [Lin26] is a multiple of I²." | "… the operator of [Lin26] is a multiple of I²; in the second version [LT26] of that preprint these are Lemma 8.1 and formula (7.31)." |
| §1.3, second paragraph | "This consequence is not stated in [Lin26], and the general case of Theorem A follows in the same way once one uses the GL(n)-invariance of β. As far as we can tell, Theorem A has not been stated before." | "This consequence is not stated in [Lin26], the first version of that preprint (18 November 2026), which classifies the periodic points of I_m only for m ≤ n − 2. It is stated and proved in the second version, by Lin and Tang (15 December 2026): [LT26, Theorem 1.1] with m = n − 1 and q = n, together with [LT26, (7.31)], says that I^{2r}K = cK for some r ≥ 1 and c > 0 only if K is a centred ellipsoid. The present paper was completed between the two versions, on 7 December 2026. Neither version considers I^mK = TK for other matrices T. The general case of Theorem A follows in the same way once one uses the GL(n)-invariance of β (see also [LT26, (7.13)]); as far as we can tell, it has not been stated before." |
| §1.3, last sentence | "… are studied in [LX25] and [Lin26]; …" | "… are studied in [LX25], [Lin26] and [LT26]; …" |
| Bibliography | [Lin26]: arXiv:2611.23812, 2026 | [Lin26]: arXiv:2611.23812v1, 18 November 2026; new entry [LT26]: arXiv:2611.23812v2, 15 December 2026 |
| Acknowledgments | earlier sentence | the standard sentence of the project |

Checked at the source (version 2): (1.4), Theorem 1.1, Theorem 1.2, Section 2.1–2.2 (measures, adjointness, mapping properties), Proposition 7.3 with
(7.13)–(7.14) (for m = n − 1 also directly from I(TK) = |det T| T^{−t} IK), (7.31), Section 8 (Lemma 8.1, proofs of Theorems 1.2 and 1.1) line by
line; no error found. For m = n − 1, q = n the proof needs only
these and [MSY25, Theorem 1.1]. The classification of fixed shapes for the other parameters (Sections 3–7) was not checked. At m = n − 1, q = n the
functional (8.1) is a constant multiple of β^{1/n}.

Build: three pdflatex passes, 0 warnings, no over- or underfull boxes; 17 pp. (unchanged). `main.tex` md5 cac2251558806bc37739ba106adf9ba0, `main.pdf` md5 94e48963bca1c252e3a840bc3dfcb2c9.

## Version 1.2 (2026-12-28 12:24 PT): the source of an open question, and a later result

Reason: slide 30 of a talk of A. Zvavitch (Marne-la-Vallée, May 2010) states as a question of Fish, Nazarov, Ryabogin and Zvavitch whether the iterates of every star body converge to the ball in the Banach–Mazur distance. This is our Problem 9.1; Theorem B answers it for origin-symmetric convex bodies. The paper did not know this source. A later text of A. Vázquez Velasco (18 December 2026, not refereed) sharpens Theorem B; its proof was read line by line by one automated reader, no gap found. No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors.

1. §1.2, after Theorem D
   - Old:
```
Whether the second alternative in Theorem~D can occur is open (Problem~\ref{pr:noescape}).
```
   - New:
```
Fish, Nazarov, Ryabogin and Zvavitch asked whether $\dBM(I^jK,B_n)\to1$ for every star body $K\subset\R^n$, $n\ge3$ \cite[slide~30]{Zva10}. By Theorem~B the answer is yes for origin-symmetric convex bodies. For star bodies the question is, by Theorem~D, whether the second alternative can occur; this is open (Problem~\ref{pr:noescape}).
```
2. §1.3, last paragraph
   - Old:
```
The proof of Theorem~B is an invariance argument of LaSalle type.
```
   - New:
```
The proof of Theorem~B is an invariance argument of LaSalle type. (Note added on 28~December 2026: for origin-symmetric convex bodies a later text of V\'azquez Velasco \cite{Vaz26}, of 18~December 2026 and not refereed, proves more: with the volume normalized, the iterates converge in fixed coordinates, for even $j$ to an ellipsoid $E$ and for odd $j$ to its polar body $E^\circ$, with the exact rate. One automated reader of this project has read the proof and found no gap.)
```
3. Problem 9.1
   - Old:
```
By Theorem~D this is equivalent to the global convergence $\dBM(I^jK,B_n)\to1$ for every star body $K$.
```
   - New:
```
By Theorem~D this is equivalent to the global convergence $\dBM(I^jK,B_n)\to1$ for every star body $K$, which is the question in \cite[slide~30]{Zva10}.
```
4. Bibliography, [Vaz26]
   - Old:
```
\bibitem[WWL15]{WWL15}
```
   - New:
```
\bibitem[Vaz26]{Vaz26}
{\raggedright A.~V\'azquez Velasco, \emph{Global convergence of the normalized intersection-body iteration on symmetric convex bodies}, research draft (not refereed; automated assistance disclosed by the author), 18~December 2026, 15:06~PT, repository \url{https://github.com/aadrianvv/kiwi-math-slopdrop}, \href{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/8151fc83fc89d3ba137bc26bbdf7da341f98dac2/research/major-open-problems-2026-12-16/geometry/fish-nazarov-ryabogin-zvavitch-intersection-body-global-convex-attractor.md}{commit 8151fc83f} (not accessible on 28~December 2026).\par}

\bibitem[WWL15]{WWL15}
```
5. Bibliography, [Zva10]
   - Old:
```
Ann. Polon. Math. \textbf{113} (2015), no.~3, 243--253.

\end{thebibliography}
```
   - New:
```
Ann. Polon. Math. \textbf{113} (2015), no.~3, 243--253.

\bibitem[Zva10]{Zva10}
{\raggedright A.~Zvavitch, \emph{The iterations of intersection body operator}, slides of a talk, Workshop on Probability and Geometry in High Dimensions, Marne-la-Vall\'ee, May 17--21, 2010, \url{https://djalil.chafai.net/archives/marne2010workshop/talks/Zvavitch.pdf}.\par}

\end{thebibliography}
```

Build: three pdflatex passes, no over- or underfull boxes; 17 pp. (unchanged). `main.tex` md5 075f226ce4de34e7abb47ea16855ebe5, `main.pdf` md5 61ce8737e4b6033bb3d6623d6c94f173.

## Version 1.3 (2026-12-29 15:19 PT; a later preprint, a dead link)

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 13 (N107).

1. Section 1.3, dated note (line 119 of the text before)
   Old:
```tex
One automated reader of this project has read the proof and found no gap.)
```
   New:
```tex
One automated reader of this project has read the proof and found no gap. Note added on 29~December 2026: a preprint of Zh.~Wang \cite[Theorem~1.1]{Wan26} of this day, not refereed and not checked by us, has the same convergence and the bound $\dBM(I^jK,B_n)-1\le C_n\theta_n^{\,j}$ with $\theta_n<1$ and $C_n$ that do not depend on $K$.)
```

2. reference: the public repository is no longer accessible (line 764 of the text before)
   Old:
```tex
 (not accessible on 28~December 2026)
```
   New:
```tex
 (no longer public on 29~December 2026)
```

3. new reference (line 766 of the text before)
   Inserted before
```tex
\bibitem[WWL15]{WWL15}
```
   the text
```tex
\bibitem[Wan26]{Wan26}
Zh.~Wang, \emph{Global convex intersection-body dynamics and fixed-frame polar limits}, unrefereed preprint, 29~December 2026, DOI 10.5281/zenodo.25741552.
```

md5 before: `main.tex` 075f226ce4de34e7abb47ea16855ebe5; after: `main.tex` 62bed01e667205fd50718cd148935e0d, `main.pdf` c18d17b6694859327258c082f3063c2f, 17 pages. Every old string occurred exactly once.
