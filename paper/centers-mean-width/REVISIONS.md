# Revisions — paper/centers-mean-width

## Round 1 (2026-12-07 11:10 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/cmw_before_rev.tex (md5 303a5e5b47353d2ece54295897500d4a); after: `main.tex` md5
9533aa7797033bf5b4ed049f94cb81bc, `main.pdf` md5 d36da2c1c73c5c8b0f3c8ac5d0af05c8 (18 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 ⊇ audit 2 R1 (required) | abstract | "For bodies of revolution, $|\ip{s(K)-c(K)}u|<\frac12w_K(u)$ for every direction $u$, and the constant $\frac12$ is sharp for the direction of the axis." |
| Audit 1 R2 ⊇ audit 2 R3 (required) + audit 2 O4 | §1.6 | Lemma 4.1 removed from the list of new results: "… is an elementary estimate of Brunn--Minkowski type; we have not found it in the literature, but it may well be known."; "parts (i) and (iv) and the lower bound in (ii) of Theorem~\ref{thm:boundary}" |
| Audit 1 R3 (required; audit 2 R4 conflicts on the role of [Sh66] — audit 1's version used, it adds [Sh68]) | §1.2 and bibliography | vertex formula cited to [Sh66, formula (5)]; characterization to [Sh68, Sch71]; [Sch] §1.7 for definition, additivity, equivariance and §5.4 for the curvature-centroid interpretation; new entry [Sh68] (J. London Math. Soc. 43 (1968) 439–444) |
| Audit 2 R2 (required) | proof of Prop. 7.3 | "the latter tends to $|f_d(\ell)|$, and $|f_d(\ell)|=f_d(\ell)$ because $I_1^2\le I_0I_2$ by the Cauchy--Schwarz inequality" |
| Audit 1 O1, O2; audit 2 O1 (optional) | abstract; line 157 and title of Prop. 3.4; Remark 3.5 | "the question whether"; "supremum of the peak times"; "[the Steiner point and the peak times]"; "involves the supremum of the peak times over all directions, not their average" |
| Audit 1 O3 + audit 2 O5 (optional; merged) | line 213 | "is the perimeter bound of Theorem~\ref{thm:NRY} in strict form, because …" |
| Audit 2 O2, O3 (optional) | Prop. 7.5(d); line 785 | $t_\Sigma=\sum_it_i$; "the bodies that approach the supremum in Theorem~\ref{thm:mw}" |
| `STATUS.md` | contents; references; status | R1 wording; Lemma 4.1 "likely folklore"; [Sh68] added |

Not applied (optional): audit 1 O4 (κ → a in the proof of Theorem C), O5, O6–O8; audit 2 O6–O9. Build: three pdflatex passes, 0 warnings,
no over/underfull boxes; 18 pp.; metadata unchanged.

## Version 1.1 (00:57 PT, 22 December 2026): one credit added (Dutkevich, 1976); the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N121.

1. Introduction, after the quotation. Old: "Here [E] and [S] are the papers \cite{Eg} of Eggleston and \cite{Sc} of Scott." New: "Here [E] and [S] are the papers \cite{Eg} of Eggleston and \cite{Sc} of Scott; the bound in terms of the circumradius had been proved earlier by Dutkevich \cite[Theorem~1]{Dut}."
2. Section on open problems, item 4. Old: "(the planar case is due to Eggleston \cite{Eg} and Scott \cite{Sc})" New: "(the planar case is due to Eggleston \cite{Eg} for the diameter and to Dutkevich \cite{Dut} for the circumradius; see also Scott \cite{Sc})"
3. Bibliography, new entry. Old: "\bibitem{Eg}" New: "\bibitem{Dut}
Yu.~G. Dutkevich, \emph{Deviation of the centroid of a convex figure from the center of the circumscribed disk}, Mat. Zametki \textbf{19} (1976), no.~2, 161--164 (Russian); English transl., Math. Notes \textbf{19} (1976), no.~2, 97--99.

\bibitem{Eg}"
4. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
5. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 99afa3cab0278987a15696838fe83eb1, `main.pdf` 45cade5eb66dfd5b483b0d519b48fdeb. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (06:04 PT, 22 December 2026): dated note, two open questions of the paper are answered; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 05:56 PT; `targets/centroid-circumcentre-2/AUDIT.md`; sheet N121, Theorems E and F.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, one sentence at the end.
   - Old: `under this condition the sharp constant in $\R^3$ is $2-\frac23\sqrt6$.`
   - New: `under this condition the sharp constant in $\R^3$ is $2-\frac23\sqrt6$. \emph{Added in version~1.2:} the inequality for boundary centroids is true, so the sharp constant for the Steiner point and the boundary centroid is $\frac{2d-3}{2d-2}$ for every $d\ge2$, and the upper bound for the mean width holds without the condition; see the note at the end of the introduction.`
3. Section 1.4, paragraph after Theorem 1.2, last sentence.
   - Old: `and it is an equality in the limit for the wedges of Proposition~\ref{prop:wedgeB}.`
   - New: `and it is an equality in the limit for the wedges of Proposition~\ref{prop:wedgeB}. (It holds for every $d\ge2$, see the note at the end of this introduction.)`
4. Section 1.6, last sentence of the second paragraph.
   - Old: `For the boundary centroid the analogous decay estimate is not available for $d\ge3$, and this is where Problem~\ref{prob:MLB} remains open.`
   - New: `For the boundary centroid the analogous decay estimate is not available for $d\ge3$, and this is where Problem~\ref{prob:MLB} was left open in the first version of this paper.`
5. End of the introduction, new dated note.
   - Old: ends with `n~\ref{sec:numerics} reports numerical evidence and Section~\ref{sec:open} lists open problems.`
   - New: after this sentence

```latex
\emph{Note added in version~1.2 (22 December 2026).} Two questions that the first version of this paper left open have been answered \cite{N121}.

(1) \emph{Problem~\ref{prob:MLB} has a positive answer in every dimension.} More precisely, let $K\subset\R^d$, $d\ge2$, be normalized, $0<\tau\le1$, and suppose that for some $\omega\in\Sp$ the width $w_\omega$ is nondecreasing on $[0,\tau]$. Then $b_1\ge\frac\tau{2(d-1)}$. Hence Proposition~\ref{prop:reduction} applies: $b_1\ge\frac T{2(d-1)}$ for every normalized body, and
\[
B_d=\frac{2d-3}{2d-2}\qquad\text{for every }d\ge2;
\]
the supremum is not attained. So Theorem~\ref{thm:boundary}(ii) and (iii) are superseded. The idea of the proof is as follows. By Lemma~\ref{lem:cut} it is enough to consider $\tau=1$. By Cauchy's formula the surface measure of $\partial K$ is, up to a constant factor, an average over all directions $\theta$ of the images of Lebesgue measure on the projection of $K$ along $\theta$ under the two maps to the end points of the chords parallel to $\theta$. A shear that keeps the first coordinate makes $\theta$ parallel to $e_1$ and does not change the widths $w_\omega$. So it suffices to show, for one normalized body with $w_\omega$ nondecreasing on $[0,1]$, that $\int_P(h_1+h_2)\ge\frac1{d-1}\vol_{d-1}(P)$, where $P$ is the projection of $K$ along $e_1$ and $h_1\le h_2$ are the smallest and the largest first coordinate of the points of $K$ over a point of $P$. This follows from an elementary volume estimate and Theorem~\ref{thm:MR} in dimension $d-1$.

(2) \emph{$(\mathrm H_d)$ holds for every $d\ge2$.} There is now a complete proof of the inequality of Theorem~\ref{thm:MRTY} that does not quote \cite{MRTY}; it follows the same route as the proof there. So every statement of this paper that is marked ``conditional on $(\mathrm H_d)$'' or ``conditional on $(\mathrm H'_d)$'' holds without this condition. In particular $M_d=D_d/\gamma_d$ for every $d\ge2$, and $M_3=2-\frac23\sqrt6$ (Theorem~\ref{thm:mw}(ii)).

The other sections are unchanged, apart from references to this note.
```

6. Section 6.3, after Problem 6.4.
   - Old: `By Lemma~\ref{lem:concave}(a),(b), $T(K)=1$ holds if and only if`
   - New: `(Note added in version~1.2: the answer is yes \cite{N121}; see the note at the end of Section~\ref{sec:intro}.) By Lemma~\ref{lem:concave}(a),(b), $T(K)=1$ holds if and only if`
7. Section 9, item 1, at the end.
   - Old: `We also do not know whether $B_d<\frac{d-1}d+D_d$.`
   - New: `We also do not know whether $B_d<\frac{d-1}d+D_d$. (Note added in version~1.2: this is settled, $B_d=\frac{2d-3}{2d-2}$ for every $d\ge2$ \cite{N121}.)`
8. Section 9, item 2, at the end.
   - Old: `A proof of the diameter bound $(\mathrm H'_3)$ independent of \cite{MRTY} would give $M_3=2-\frac23\sqrt6$.`
   - New: `A proof of the diameter bound $(\mathrm H'_3)$ independent of \cite{MRTY} would give $M_3=2-\frac23\sqrt6$. (Note added in version~1.2: there is such a proof of $(\mathrm H_d)$ for every $d$ \cite{N121}, so $M_d=D_d/\gamma_d$ for every $d\ge2$.)`
9. Bibliography, new entry. New:

```latex
\bibitem{N121}
Curated by Paata Ivanisvili, \emph{Other size functionals and other pairs of centres (Croft--Falconer--Guy A25 in general)}, problem sheet N121 of a collection of open problems found in the papers of F.~Nazarov, December 2026. It contains a proof of~(1). Complete proofs of (1) and (2) are in the folder \texttt{targets/centroid-circumcentre-2} of the collection.
```


No theorem, proof or number of a statement changed.

md5: `main.tex` 3fcf66e0acf59e961b29fe901839564f, `main.pdf` d4d4e24175d14926f37f7c6363c55f6f. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## 22 December 2026, 22:48 PT: outdated status sentences corrected; the paper stays FINAL

1. Bibliography, item [N121]. Old: "December 2026. It contains a proof of~(1). Complete proofs of (1) and (2) are in the folder" New: "December 2026. Complete proofs of (1) and (2) are in the folder"

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors.

md5: `main.tex` 0b02b39e02923c4d57594c425f0795bf (before: 993c16e728221694e1e6c924ecca4d75), `main.pdf` ac5cbb91c3b2b6edc7ed6bd139dab556 (before: 88dbead7c4c8732dbfd448d8ed8828fc), 19 pages. Build: four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes. The texts of the old and the new PDF were compared word by word.

## 29 December 2026, 15:35 PT: outdated status sentence corrected; the paper stays FINAL

1. Section on open problems, item 3, after the last sentence. New: "(Note added on 29 December 2026: for $|s(K)-c(K)|$ the sharp constant relative to the mean width is $\frac{d-1}{2(d+1)\gamma_d}$ for every $d\ge2$, and for $d=2$ the sharp constants relative to the diameter and the circumradius are $\frac16$ and $\frac13$ \cite[Theorem~6]{FC}.)"

No theorem, proof or number of a statement changed. The new sentence was not read by the paper auditors. Source: `targets/centres-revolution-positivity/AUDIT.md`, Part A.

md5: `main.tex` a82eefe7efd94de308c0e1b259ccd4bf (before: 0b02b39e02923c4d57594c425f0795bf), `main.pdf` 6c59da11a6b20ee25f751aaa4f33de8a (before: ac5cbb91c3b2b6edc7ed6bd139dab556), 19 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings.

## 31 December 2026, 14:35 PT: outdated status sentence corrected; the paper stays FINAL

1. Section on open problems, item 4, end of the note of 22 December. Old: "known for $d=2$ \cite[Theorem~1]{FC} and open for $d\ge3$.)" New: "known for $d=2$ \cite[Theorem~1]{FC} and open for $d\ge3$. Note added on 31 December 2026: for the Steiner point and the incentre they are now known for every $d\ge3$. Tables of what is known by now, for all pairs of the five centres and for the width, the diameter, the mean width and the circumradius, are on the sheet \cite{N121}.)"

No theorem, proof or number of a statement changed. The new sentences were not read by the paper auditors. Source: `paper/centres-two-distances`, Theorem 1, and `paper/centres-higher-dimensions`, Theorem 5; Tables 1 and 2 on the sheet N121.

md5: `main.tex` fe39a72b692a279abccec549297723b6 (before: a82eefe7efd94de308c0e1b259ccd4bf), `main.pdf` c5f67335410703ad0af4a221895a7003 (before: 6c59da11a6b20ee25f751aaa4f33de8a), 19 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings. The texts of the old and the new PDF were compared word by word.
