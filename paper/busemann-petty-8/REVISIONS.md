Curated by Paata Ivanisvili

# REVISIONS: paper/busemann-petty-8

## From draft 1 to version 1 (final, 22 December 2026, 13:43 PT)

Draft 1: *The eighth Busemann–Petty problem in dimension three*, 16 pages, `main.tex` md5 a96e3dd03765a8202146db65e6e583cf. Version 1: 20 pages, `main.tex` md5 2f287a7e6b0b5581afcb470ac0aa6b8f. The steps, in this order:

1. **Fixes of paper audits 1 and 2** (both ACCEPT WITH FIXES; list A). Both auditors derived all proofs of draft 1 again and found no error. No theorem, lemma or proof of draft 1 changed.
2. **Optional proposition of audit 2**, now Proposition 5.10 with Section 5.6: the criterion of Proposition 2.4 holds near the ball in every dimension. It needs five short references to it (Sections 1.3, 1.4, 1.6, Remark 2.5).
3. **Dimension four** (list B): Theorems 1 and 2 for n = 4, the new Section 4, the program `code/dimension_four.py` with its certificates. Old Sections 4 and 5 are now 5 and 6; Lemma 4.x is Lemma 5.x, Remark 4.8 is 5.8, Proposition 4.9 is 5.9. The numbers of the theorems and corollaries did not change.
4. **Large dimensions** (list C): the results of the companion paper for n ≥ n₀ are quoted in Section 1.6.
5. **Edits while merging** (list D).

| Point of an audit | Where | What was done |
|---|---|---|
| Audit 1, F1 = audit 2, M1 (major) | abstract | the sentence on the idea of the proof was false if read literally (polytopes have affine surface area 0); text of audit 1, first words changed (list D) |
| Audit 1, F2 | Section 1.3, references | Lutwak introduced intersection bodies (1988); IK = cK° is his form of Problem 5 (1993) |
| Audit 1, F3 | Section 1.4 | the curvature image operator is due to Petty; a uniform factor c_n < 1 was suggested in [Iv1, Section 4] |
| Audit 1, F4 = audit 2, m5 | Lemma 5.2(c), proof of Lemma 5.3 | S′ is a Borel set |
| Audit 2, m1 | Section 1.5 | "direction of the boundary point" |
| Audit 2, m2 | Section 1.4, [OMN26] | third result of the notes; disclosure of automated assistance |
| Audit 2, m3 | end of Section 2.5 | [Hen80], [Fra99] are cited for (b) only |
| Audit 2, m4 | Section 5.1 | sequences ε_j → 0: "for large j" |
| Audit 2, m6 | Section 5.5 | "No theorem or corollary … depends on it" |

(⏎ = line break)

### List A: the fixes of the audits

1. Audit 1, F1 (major) = audit 2, M1 (major)
   - Old: `The proof compares the affine isoperimetric inequality for $K$ with the opposite inequality, which we prove for all`
   - New: `For a body with this property the affine isoperimetric inequality becomes an inequality between the volume, the surface area and two moments of the function $u\mapsto|K\cap u^\perp|$. We prove the opposite inequality for all`
2. Audit 1, F2 (intersection body)
   - Old: `the star body with the radial function $\rho_{IK}(u)=A_K(u)$, $u\in\sph$. By Busemann`
   - New: `the star body with the radial function $\rho_{IK}(u)=A_K(u)$, $u\in\sph$; it was introduced by Lutwak \cite{Lut88}. By Busemann`
3. Audit 1, F2 (form of Problem 5)
   - Old: `\eqref{P5} says that $IK=C_0K^\circ$, and then there is equality in \eqref{eq:S}.`
   - New: `\eqref{P5} says that $IK=C_0K^\circ$; this is Lutwak's form of Problem~5 \cite[Open Problem~12.6]{Lut93}. Then there is equality in \eqref{eq:S}.`
4. Audit 1, F2 (references)
   - Old: `\bibitem[Mel26]{Mel26}`
   - New: `\bibitem[Lut88]{Lut88} E.~Lutwak, \emph{Intersection bodies and dual mixed volumes}, Adv. Math. \textbf{71} (1988), no.~2, 232--261, \href{https://doi.org/10.1016/0001-8708(88)90077-1}{doi:10.1016/0001-8708(88)90077-1}.⏎⏎\bibitem[Lut93]{Lut93} E.~Lutwak, \emph{Selected affine isoperimetric inequalities}, in: Handbook of Convex Geometry, Vol.~A, North-Holland, Amsterdam, 1993, 151--176 (problem number cited after \cite[Section~9.2]{MSY25}).⏎⏎\bibitem[Mel26]{Mel26}`
5. Audit 1, F3 (curvature image)
   - Old: `does not decrease under the curvature image operator, by inequalities of Lutwak`
   - New: `does not decrease under the curvature image operator, which was introduced by Petty \cite{Pet85}, by inequalities of Lutwak`
6. Audit 1, F3 (factor c_n)
   - Old: `it does not imply \eqref{eq:S} for any neighbourhood of the ball. Fish,`
   - New: `it does not imply \eqref{eq:S} for any neighbourhood of the ball. An inequality $\cD(IK)\le c_n\cD(K)$ with $c_n<1$ for all bodies, as in Corollary~\ref{cor:iter}(b), was suggested in a similar form in \cite[Section~4]{Iv1} on numerical evidence. Fish,`
7. Audit 1, F4 = audit 2, m5 (Lemma 4.2(c))
   - Old: `be a Borel map on a set $S'\subset\sph$ of full measure,`
   - New: `be a Borel map on a Borel set $S'\subset\sph$ of full measure,`
8. Audit 1, F4 = audit 2, m5 (Lemma 4.3)
   - Old: `at which $\ph_K$ is differentiable; it has full measure.`
   - New: `at which $\ph_K$ is differentiable; it is a Borel set of full measure.`
9. Audit 2, m1
   - Old: `over almost the whole arc from $u$ to the boundary point with the normal $u$,`
   - New: `over almost the whole arc from $u$ to the direction of the boundary point with the normal $u$,`
10. Audit 2, m2 (text)
   - Old: `Two unrefereed texts contain further partial results: the notes \cite{OMN26} prove the regularity of all solutions with a boundary of class $C^{1,1}$, and they determine the solutions that are $\ell_p$-sums of two bodies in orthogonal subspaces; in`
   - New: `Two unrefereed texts contain further partial results. The notes \cite{OMN26} prove the regularity of all solutions with a boundary of class $C^{1,1}$, and they show that solutions are ellipsoids if they are $\ell_p$-sums of two bodies in orthogonal subspaces or if $\rho_K^{n-1}$ is the restriction of a polynomial to $\sph$, where $\rho_K$ is the radial function; in`
11. Audit 2, m2 (reference)
   - Old: `and \texttt{bp5-complex-polarity-rigidity}.`
   - New: `and \texttt{bp5-complex-polarity-rigidity}; automated assistance disclosed there.`
12. Audit 2, m3
   - Old: `The bounds in (a) and (b) are classical, see Hensley \cite{Hen80} and Fradelizi \cite{Fra99}; the extremal functions $D$ belong to cylinders and to double cones.`
   - New: `Bounds of the type (b) are classical, see Hensley \cite{Hen80} and Fradelizi \cite{Fra99}, and (a) is proved in the same way. The extremal functions $D$ belong to cylinders and to double cones.`
13. Audit 2, m4
   - Old: `$|\psi_K|\le\eps$ and $0\le G_K\le2\eps$.`
   - New: `$|\psi_K|\le\eps$ and $0\le G_K\le2\eps$. If a sequence $\eps_j\to0$ is given, then statements about $\eps_j$-round bodies are meant for large $j$.`
14. Audit 2, m6
   - Old: `Nothing else in this paper depends on it.`
   - New: `No theorem or corollary in this paper depends on it.`

### List B: dimension four

1. title (PDF)
   - Old: `pdftitle={The eighth Busemann-Petty problem in dimension three}`
   - New: `pdftitle={The eighth Busemann-Petty problem in dimensions three and four}`
2. title
   - Old: `{The eighth Busemann--Petty problem in dimension three}`
   - New: `{The eighth Busemann--Petty problem in dimensions three and four}`
3. keywords
   - Old: `intersection body, volume product}`
   - New: `intersection body, volume product, computer-assisted proof}`
4. abstract 1
   - Old: `We prove that the answer is positive for $n=3$. No smoothness`
   - New: `We prove that the answer is positive for $n=3$ and for $n=4$. No smoothness`
5. abstract 2
   - Old: `for all origin-symmetric convex bodies in isotropic position in $\R^3$, with equality only for balls. In the second part`
   - New: `for all origin-symmetric convex bodies in isotropic position in $\R^3$ and in $\R^4$, with equality only for balls. For $n=4$ the proof is computer-assisted: it ends with finitely many inequalities between explicit functions of one variable, which are verified in interval arithmetic. In the second part`
6. heading 1.2
   - Old: `\subsection{Dimension three}\label{ss:three}⏎Our first result is the positive answer to Problem~8 for $n=3$.`
   - New: `\subsection{Dimensions three and four}\label{ss:three}⏎Our first result is the positive answer to Problem~8 for $n=3$ and $n=4$.`
7. Theorem 1
   - Old: `Let $K\subset\R^3$ be an origin-symmetric convex body that satisfies \eqref{P8}. Then $K$ is an ellipsoid.`
   - New: `Let $n\in\{3,4\}$, and let $K\subset\R^n$ be an origin-symmetric convex body that satisfies \eqref{P8}. Then $K$ is an ellipsoid.`
8. before Theorem 2
   - Old: `Let $S(K)=S_K(\sph)$ be the surface area of $K$.`
   - New: `Let $S(K)=S_K(\sph)$ be the surface area of $K$, let $B$ be the closed Euclidean unit ball of $\R^n$, and let $\kappa_n=|B|$.`
9. Theorem 2
   - Old: `Let $K\subset\R^3$ be an origin-symmetric convex body in isotropic position. Then⏎\begin{equation}\label{eq:ineq3}⏎S(K)^3\Bigl(\int_{S^2}A_K^3\,du\Bigr)^4\ \ge\ 144\pi^2\,|K|^2\Bigl(\int_{S^2}A_K^4\,du\Bigr)^3,⏎\end{equation}`
   - New: `Let $n\in\{3,4\}$, and let $K\subset\R^n$ be an origin-symmetric convex body in isotropic position. Then⏎\begin{equation}\label{eq:ineq3}⏎S(K)^n\Bigl(\int_{\sph}A_K^n\,du\Bigr)^{n+1}\ \ge\ n^{n+1}\kappa_n^2\,|K|^{n-1}\Bigl(\int_{\sph}A_K^{n+1}\,du\Bigr)^n,⏎\end{equation}`
10. after Theorem 2
   - Old: `For the solutions of \eqref{P8} the opposite inequality holds in every position.`
   - New: `The constant $n^{n+1}\kappa_n^2$ is $144\pi^2$ for $n=3$ and $256\pi^4$ for $n=4$. The proof for $n=4$ is computer-assisted: at its end finitely many inequalities between explicit functions of one variable are verified in interval arithmetic (Proposition~\ref{prop:comp4}). The proof for $n=3$ can be checked by hand.⏎⏎For the solutions of \eqref{P8} the opposite inequality holds in every position.`
11. position
   - Old: `and for long circular cylinders the inequality is false (Remark~\ref{rem:position}). The proof also gives a stability estimate`
   - New: `and for long circular cylinders in $\R^3$ the inequality is false (Remark~\ref{rem:position}). For $n=3$ the proof also gives a stability estimate`
12. definition of B
   - Old: `Let $B$ be the closed Euclidean unit ball of $\R^n$ and $\kappa_n=|B|$. The number`
   - New: `Let $B$ and $\kappa_n$ be as above. The number`
13. idea of the proofs
   - Old: `\emph{The local theorem.} Let $\ph=\log\rho_K$`
   - New: `\emph{Dimension four.} For $n=4$ isotropy gives only $\max\rho_K\le5^{1/2}\min\rho_K$, and we did not succeed with a pointwise comparison of this kind. But isotropy also controls higher moments: for $p>2$ the integral of $|\la x,u\ra|^p$ over $K$ is at most the one for a double cone with the same volume and the same second moment, and the mean over all $u$ gives an inequality between the means of $\rho_K^n$ and $\rho_K^{n+p}$. After estimates of the surface area and of the sections as above it remains to show that the mean of $F(\rho_K)$ is positive, where $F$ is an explicit function of one variable. If the quotient of the means of $\rho_K^6$ and $\rho_K^4$ is given, then this is a problem of linear programming for the distribution of $\rho_K$, and it can be solved by multipliers, that is, by pointwise inequalities in one variable. We divide the range of the quotient into $25$ intervals and verify these inequalities in interval arithmetic.⏎⏎\emph{The local theorem.} Let $\ph=\log\rho_K$`
14. open 1
   - Old: `Problem~8 is open for $n\ge4$, except`
   - New: `Problem~8 is open for $n\ge5$, except`
15. open 2
   - Old: `In numerical experiments for $n=4,5,6$ with`
   - New: `In numerical experiments for $n=5$ and $n=6$ with`
16. open 3
   - Old: `We did not succeed in proving it for $n\ge4$ with the bounds that are used in Section~\ref{s:three}.`
   - New: `We did not succeed in proving it for $n\ge5$ with the estimates of Section~\ref{s:four}.`
17. Section 2
   - Old: `For $n=3$ the inequality \eqref{eq:ineq3} says that $\Phi(K)\ge1$.`
   - New: `The inequality \eqref{eq:ineq3} says that $\Phi(K)\ge1$.`
18. title of Section 3
   - Old: `\section{Dimension three: proof of Theorem~\ref{thm:ineq}}\label{s:three}`
   - New: `\section{Dimension three: proof of Theorem~\ref{thm:ineq} for \texorpdfstring{$n=3$}{n=3}}\label{s:three}`
19. end of Section 3
   - Old: `This completes the proof of Theorem~\ref{thm:ineq} and, by Proposition~\ref{prop:crit}, of Theorem~\ref{thm:p8}.\qed`
   - New: `This completes the proof of Theorem~\ref{thm:ineq} and, by Proposition~\ref{prop:crit}, of Theorem~\ref{thm:p8} for $n=3$.\qed`
20. reference to Berwald
   - Old: `\bibitem[BMS19]{BMS19}`
   - New: `\bibitem[Ber47]{Ber47} L.~Berwald, \emph{Verallgemeinerung eines Mittelwertsatzes von J. Favard f\"ur positive konkave Funktionen}, Acta Math. \textbf{79} (1947), 17--37, \href{https://doi.org/10.1007/BF02404692}{doi:10.1007/BF02404692}.⏎⏎\bibitem[BMS19]{BMS19}`
21. new section
   - Old: `\section{The volume product near the ellipsoids: proof of Theorem~\ref{thm:local}}\label{s:local}`
   - New: `the new Section 4, followed by the old text`

### List C: large dimensions

1. sentence on n >= n_0
   - Old: `\subsection{What remains open}\label{ss:open}⏎Problem~8 is open for`
   - New: `\subsection{What remains open}\label{ss:open}⏎In the companion paper \cite{Iv3} we prove that Problems~5 and~8 have a positive answer in all dimensions $n\ge n_0$, where $n_0$ is an absolute constant that we do not compute. Below $n_0$, Problem~8 is open for`
2. Problem 5
   - Old: `Problem~5 is open for all $n\ge3$, with the same exceptions.`
   - New: `Problem~5 is open for $3\le n<n_0$, with the same exceptions.`
3. inequality (1.2)
   - Old: `The inequality \eqref{eq:S} is open for bodies that are not close to an ellipsoid.`
   - New: `The inequality \eqref{eq:S} is open for bodies that are not close to an ellipsoid; for large $n$ it is proved in \cite{Iv3} for all $K$ with $|K|\,|K^\circ|\le(1-\eps_n)\kappa_n^2$, where $\eps_n\to0$.`
4. reference
   - Old: `\bibitem[Iva20]{Iva20}`
   - New: `\bibitem[Iv3]{Iv3} Curated by Paata Ivanisvili, \emph{The fifth and eighth Busemann--Petty problems in high dimensions}, companion preprint, 2026.⏎⏎\bibitem[Iva20]{Iva20}`

### List D: edits while merging

1. Section 1.6
   - Old: `We did not succeed in proving it for $n\ge5$ with the estimates of Section~\ref{s:four}.`
   - New: `The estimates of Sections~\ref{ss:norm4}--\ref{ss:red4} hold for all $n\ge3$; only the final computation is done for a fixed dimension.`
2. Section 1.4
   - Old: `are ellipsoids \cite[Theorem~1]{Iv2}. We do not know of any other result for $n\ge3$.`
   - New: `are ellipsoids \cite[Theorem~1]{Iv2}. For large $n$ see Section~\ref{ss:open}. We do not know of any other result for $n\ge3$.`
3. Abstract (wording of audit 1, F1, made unambiguous)
   - Old: `For a body with this property the affine isoperimetric inequality becomes an inequality`
   - New: `If the condition on the curvature holds, then the affine isoperimetric inequality becomes an inequality`
4. Title, line break
   - Old: `{The eighth Busemann--Petty problem in dimensions three and four}`
   - New: `{The eighth Busemann--Petty problem\\ in dimensions three and four}`
5. End of Section 4
   - Old: `then \eqref{eq:cert} with $f=0$ and $m_0=-1$ gives $0\le-1$. If`
   - New: `then \eqref{eq:cert} with $f=0$ and $m_0=-1$ gives $0\le-1$, which is false. If`

## Note of 28 December 2026, 13:43 PT (a second proof for n = 3 by others)

No theorem, proof or number of a statement changed.

1. Section 1.4, Problem 8
   - Old:
```
For $n=5,6$ and for large $n$ see Section~\ref{ss:open}. We do not know of any other result for $n\ge3$.
```
   - New:
```
For $n=5,6$ and for large $n$ see Section~\ref{ss:open}. For $n=3$ there is a second proof that every solution is an ellipsoid: Ryabogin, Tatarko, Yaskin and Zvavitch \cite[Theorem~3]{RTYZ} found it independently, by a different method, and submitted it on 22~December 2026, the day on which this paper was written (note added on 28~December 2026). We do not know of any other result for $n\ge3$.
```
2. Section 1.4, Problem 5
   - Old:
```
in $\R^3$ an inequality of Fei \cite[Theorem~2]{Fei26} implies
```
   - New:
```
in $\R^3$ an inequality of Fei \cite[Theorem~2]{Fei26} (see also \cite[Theorem~1]{RTYZ}) implies
```
3. Section 1.4, novelty
   - Old:
```
As far as we know, the following is new: Theorems~\ref{thm:p8}, \ref{thm:ineq} and~\ref{thm:local},
```
   - New:
```
As far as we know, the following is new: Theorems~\ref{thm:p8} (for $n=3$ see also \cite{RTYZ}, as explained above), \ref{thm:ineq} and~\ref{thm:local},
```
4. New reference [RTYZ]
   - Old:
```
\bibitem[Sch14]{Sch14}
```
   - New:
```
\bibitem[RTYZ]{RTYZ} D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{Solutions to the sixth and eighth Busemann--Petty problems in $\R^3$}, preprint, 22~December 2026, arXiv:2612.37716v1.

\bibitem[Sch14]{Sch14}
```

## 29 December 2026, 18:40 PT: the repository of the texts of A. Vázquez is no longer public

The words "(no longer public on 29 December 2026)" were added to the entries [Vaz1], [Vaz2], [Vaz3], [Vaz4], [Vaz5] of the bibliography. No theorem, proof or number of a statement changed, and the new words were not read by the paper auditors. `main.tex` md5 `111f634be3e7ab930eebe5541af8c084`, `main.pdf` md5 `a4502c7e83552669140f848006a8f20d`, 20 pages. Build: three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no errors, no undefined references, no overfull boxes. The text before: `main.tex` md5 `bba3dfa450e71c317bd8eedab99a6444`, `main.pdf` md5 `97f6f7d8581bc419fe970c4dbfd1cc0d`.
