# Revisions — paper/central-section-perimeters

## Version 1, revision 1 (2026-12-09 08:51 PT, coordinator)
Merged `AUDIT_paper_1.md` (R1–R11) and `AUDIT_paper_2.md` (F1–F9), with their exact texts; where one auditor's old text contains the other's, the longer version was applied:
- Lemma 3.5: B(201) = 1.1029673… (R1 = F4).
- Stability constant: F3(a) — Theorem A and the abstract state 0.2743; the proof notes that the blind's cruder bound gives 0.27717…; §1.5: 'improves the constant 0.2772 of the blind reconstruction to the constant 0.2743 of Theorem A' (covers R2).
- 'Origin-symmetric': Corollary B.1(b) and §1.2 (F1 = R3); abstract C¹ case (R6).
- Abstract: relative C² condition ‖ρ/r − 1‖_{C²} ≤ 0.09 (F2 ⊃ R4); (ML) settles only the existence question in a Hausdorff neighbourhood (F7 ⊃ R5).
- §1.3: Theorem C's radial functions are not C¹ (F5).
- Remark 6.4: the control scaled the slope on (a+η,1] (R7); the range of the proof is η ≲ 2.1·10⁻⁶ for a = ½ (F6).
- §8.1: above 0.6 (minimum 0.609, k = 4) (F9 ⊃ R8). §8.2: 'presumably have analogues' (R9).
- §1.1 and Remark 6.5(b): Gardner's book question stated for origin-symmetric bodies; Yaskin and others state it for convex bodies; Gardner's 2017 slides state it for star bodies; new entry [Gar17] (R10(a)–(c)).
- Bibliography: [GN18] published in J. Geom. Anal. 28 (2018) (F8 = R11, with arXiv kept).
No other change. Clean build, 18 pp.

## Version 1.1 (06:50 PT, 22 December 2026): dated note on the uniqueness question; status sentences only

Reason: the uniqueness question (U) has a negative answer (target `targets/central-section-perimeters-2`, paper `paper/section-perimeters-nonuniqueness`, draft 1). The target is recorded as VERIFIED (`AUDIT.md`, 06:34 PT); the paper audits of the new paper are open. **If the new paper is withdrawn, restore version 1, revision 1** (`main.tex` md5 3df6f5019e1f845581e63ec0bb321f58, `main.pdf` md5 1cc0446c9695ddcbee30814584d711ec, in the last commit).
No theorem, proof, number or label changed. The numbers that are cited from the new paper are Theorem 1, Theorem 2 and Lemma 2.3; check them again when that paper is final.

Every change, with the exact old and new text:

1. Version line on the first page. (l. 50 of version 1)
   - Old:
```
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
```
   - New:
```
\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}
```
2. Abstract, second sentence (called both questions open). (l. 56 of version 1)
   - Old:
```
Both questions are open, even near the ball.
```
   - New:
```
When this paper was written, both questions were open, even near the ball. A companion paper now answers the first one negatively; the second one remains open, and the results below are not affected.
```
3. Section 1.1, dated note after the definition of (E) and (U). (l. 74 of version 1)
   - Old:
```
so (E) is the case of (U) in which one body is a ball.
```
   - New:
```
so (E) is the case of (U) in which one body is a ball.

\emph{Note added in version~1.1 (December 2026).} The uniqueness question (U) has a negative answer. There are two origin-symmetric convex bodies in $\R^3$ with smooth boundaries of positive curvature and with equal perimeters of all central sections such that one of them is a body of revolution and the other one is not \cite[Theorem~1]{NU}. The bodies in this construction are long, and by Theorem~\ref{thmA} below two such bodies cannot both be $C^2$-close to the same ball. The existence question (E) remains open. The theorems of the present paper remain true; they show where such pairs cannot be found.
```
4. Section 6, last remark, part (b) (spoke of a global proof of (U)). (l. 614 of version 1)
   - Old:
```
So any proof of (E) or (U), local or global, must use convexity, and so must the missing lemma of \S\ref{sec:open}.
```
   - New:
```
So any proof of (E), local or global, or of (U) near the ball must use convexity, and so must the missing lemma of \S\ref{sec:open}.
```
5. Section 8.1, after the proposition on other bodies (called the equivalence an unchecked step). (l. 673 of version 1)
   - Old:
```
For smooth strictly convex $\rho_0$ the hypothesis is expected to be equivalent to injectivity of the linearization at $\rho_0$ (by elliptic Fourier integral operator theory, a step we have not checked), so a non-ball solution
```
   - New:
```
For smooth $\rho_0$ with positive curvature the hypothesis is equivalent to injectivity of the linearization at $\rho_0$ \cite[Lemma~2.3]{NU}; there are bodies of revolution for which the linearization is not injective \cite[Theorem~2]{NU}. So a non-ball solution
```
6. Section 8.2, first sentence (called (E) and (U) open). (l. 676 of version 1)
   - Old:
```
Both (E) and (U) remain open for convex bodies, and (E) remains open for star bodies with $C^1$ radial functions outside the class of bodies of revolution.
```
   - New:
```
The question (E) remains open for convex bodies, and also for star bodies with $C^1$ radial functions outside the class of bodies of revolution. The question (U) has a negative answer \cite[Theorem~1]{NU} (see the note in \S\ref{sec:intro}); it remains open for convex bodies that are close to the ball only in the Hausdorff metric.
```
7. Acknowledgments (sentence prescribed for new versions). (l. 697 of version 1)
   - Old:
```
(the older acknowledgment sentence)
```
   - New:
```
The proofs in this paper were generated using Grok Bot using Grok Build.
```
8. Bibliography, one new entry. (l. 721 of version 1)
   - Old:
```
\bibitem[Rus08]{Rus08}
```
   - New:
```
\bibitem[NU]{NU} Curated by Paata Ivanisvili, \emph{Origin-symmetric convex bodies are not determined by the perimeters of their central sections}, companion paper, 2026.

\bibitem[Rus08]{Rus08}
```

## Version 2 (22 December 2026)

Reason: the existence question (E) is answered near a ball in every dimension and for polars of zonoids, and there is a stability theorem for two bodies (target `targets/central-section-perimeters-3`, VERIFIED). Version 1.1 called these questions open. Version 1.1 is kept unchanged in `version_1_1/` (its two paper audits `AUDIT_paper_1.md`, `AUDIT_paper_2.md` and `code/`, `code_audit1/`, `code_audit2/` stay in this folder).

**Numbering.** Theorems A, B, B′, C and Corollaries A.1, A.2, B.1 keep their names. Sections 1–6 keep their numbers, and so do all numbered items of Section 3 (up to 3.7), Section 5 and Section 6 (up to 6.3), and Lemma 4.1. Old Lemma 2.6 is Lemma 2.5, old Proposition 8.3 is Remark 4.2. The numbers cited from other texts (Theorems A and C, Corollaries A.1 and B.1) are unchanged.

**New.** Theorem 1 (near a ball, all n ≥ 3 and all section dimensions), Theorem 2 (two bodies, two-sided stability), Theorem 3 with (1.1) (polars of zonoids and a neighbourhood), Proposition 8.13 (the hypothesis on the first body is needed), Corollary 3.8, Remark 9.7; Sections 7–10.

**Changed.** Theorem A has the constant 1/3 (version 1.1: 0.2743 with a computation for l ≤ 200); the bounds in Lemmas 3.5, 3.7 and 4.1 are proved by hand. Corollary B.1(a) has the short proof that was Remark 5.10 before; the former proof is now Remark 5.10. Introduction, credits and open questions are rewritten; references added.

**Left out** (kept in `version_1_1/`): old Lemma 2.5, the lower bound for 𝒦 and the sharp constant in Lemma 3.7, old Remark 4.2, Corollary 4.3, Remarks 4.4, 6.4, 6.5, Section 7 (polytopes, numerical evidence), Section 8.1 (the missing lemma; it follows from Theorem 1, and its second form (ML-X) is false for two bodies that are both only Hausdorff-close to the ball), Section 9 (computations).

### From the audited draft (`main_v2.tex`, md5 7ba1fb86f93c93a7946286742697f746) to the final version

`AUDIT_paper_3_1.md`: M1–M5. `AUDIT_paper_3_2.md`: F1–F6. All are applied. The list is complete: applied to the draft it gives `main.tex` exactly.

1. Theorem 3, second statement (audit 3_1: M1; audit 3_2: F1; text of F1)
   - Old:
```
Moreover, there is $\eps'>0$ such that $K=B$ for every origin-symmetric convex body $K\subset\R^3$ with $\per_K\equiv2\pi$ whose Hausdorff distance from some body with this property is at most $\eps'$.
```
   - New:
```
Moreover, there is $\eps'>0$ with the following property. Let $K,L\subset\R^3$ be origin-symmetric convex bodies whose Hausdorff distance is at most $\eps'$. If $\per_K\equiv2\pi$ and $L^\circ$ is a zonoid, then $K=B$.
```
2. After (1.1) (F2)
   - Old:
```
For polars of zonoids the opposite inequality is true.
```
   - New:
```
If, in addition, $K^\circ$ is a zonoid, then the opposite inequality is true.
```
3. Corollary B.1(a) (F3)
   - Old:
```
More generally, if $K$ is such a body and all central sections by planes
```
   - New:
```
More generally, if $K$ is an origin-symmetric convex body of revolution and all central sections by planes
```
4. Section 1.2, largest sections (F4)
   - Old:
```
If $K$ is origin-symmetric and $A$ is a section parallel to $u^\perp$, then
```
   - New:
```
If $K$ is an origin-symmetric convex body and $A$ is a section parallel to $u^\perp$, then
```
5. Section 7.1, after (7.3) (F5)
   - Old:
```
These statements did not use the normalization of $z$ or any property of the sections, and they hold for every origin-symmetric convex body $K$ with $(1-\eps)rB\subset K\subset(1+\eps)rB$.
```
   - New:
```
The estimates \eqref{eq:slope} and \eqref{eq:semiconcave} do not use the normalization of $z$ or any property of the sections. They hold for every origin-symmetric convex body $K$ with $(1-\eps)rB\subset K\subset(1+\eps)rB$, $\eps\le\frac1{40}$.
```
6. Remark 9.9, last sentence (F6)
   - Old:
```
So for a body with constant section perimeters that is not a ball this integral is negative.
```
   - New:
```
So this integral is negative if $1/\rho_K$ is smooth, $\per_K\equiv2\pi$ and $K\ne B$.
```
7. Section 10, question (1), last sentence (M2, other words)
   - Old:
```
By Theorem~\ref{thmC} the answer depends on the regularity if convexity is not assumed.
```
   - New:
```
By Theorem~\ref{thmC} there are star bodies with Lipschitz radial functions and constant section perimeters that are not balls.
```
8. Section 10, question (3), first sentence (M3)
   - Old:
```
For $n\ge4$ we have no result for bodies that are not close to a ball, and no analogue of Theorem~\ref{thm2} for the surface areas of central hyperplane sections.
```
   - New:
```
For $n\ge4$ we have no result on the surface areas of the central hyperplane sections of bodies that are not close to a ball, and no analogue of Theorem~\ref{thm2} for these areas.
```
9. Section 1.6, theorem of Jörgens (M4)
   - Old:
```
one can use the theorem of J\"orgens on entire solutions of $\det D^2V=1$ in its form for generalized solutions.
```
   - New:
```
one can use the theorem of J\"orgens \cite{Jor54} on entire solutions of $\det D^2V=1$ in its form for generalized solutions, see \cite[Theorem~1.1]{JX14} with $\alpha=0$.
```
10. Bibliography, two new entries before [Kol05] (M4)
   - Old:
```
\bibitem[Kol05]{Kol05}
```
   - New:
```
\bibitem[JX14]{JX14} T.~Jin and J.~Xiong, \emph{A Liouville theorem for solutions of degenerate Monge--Amp\`ere equations}, Comm. Partial Differential Equations \textbf{39} (2014), 306--320; arXiv:1211.6183.

\bibitem[J\"or54]{Jor54} K.~J\"orgens, \emph{\"Uber die L\"osungen der Differentialgleichung $rt-s^2=1$}, Math. Ann. \textbf{127} (1954), 130--134.

\bibitem[Kol05]{Kol05}
```
11. Remark 4.2 (M5): the weight `w_0` is called `W_0` (five places), because w_0 is a Wallis number in (2.3).

## Version 2.1 (22 December 2026, 15:09 PT)

Dated notes: the existence question (E) is answered in the companion paper `constant-section-perimeters-r3`. No theorem, proof or number changed.

1. Date line
   - Old:
```
\date{Version 2, 22 December 2026}
```
   - New:
```
\date{Version 2.1, 22 December 2026}
```
2. Abstract
   - Old:
```
For a general convex body the question remains open.
```
   - New:
```
For general convex bodies the question was answered later, also positively, in a companion paper with a computer-assisted proof.
```
3. Section 1.1
   - Old:
```
These bodies are far from the ball, and they give no information on (E).
```
   - New:
```
These bodies are far from the ball, and they give no information on (E). The existence question was answered after this paper had been written: there is no such body \cite[Theorem~1]{CP}; that proof is computer-assisted (note added on 22 December 2026).
```
4. Section 1.3, after (1.1)
   - Old:
```
So in (E) only the opposite inequality is missing for a general convex body.
```
   - New:
```
A direct proof of the opposite inequality for every origin-symmetric convex body with $\per_K\equiv2\pi$ would answer (E) without a computer.
```
5. Section 10, question (1), first part
   - Old:
```
It is open whether an origin-symmetric convex body $K\subset\R^3$ with constant section perimeters is a ball if $K$ is close neither to a ball nor to the polar of a zonoid. By Remark~\ref{rem:room} it would be sufficient
```
   - New:
```
When this paper was written, it was open whether an origin-symmetric convex body $K\subset\R^3$ with constant section perimeters is a ball if $K$ is close neither to a ball nor to the polar of a zonoid. The answer is positive \cite[Theorem~1]{CP}, but the proof is computer-assisted. For a proof without a computer it would, by Remark~\ref{rem:room}, be sufficient
```
6. Section 10, question (1), star bodies
   - Old:
```
The question is also open for star bodies with $C^1$ radial functions that are not bodies of revolution.
```
   - New:
```
The question is open for star bodies with $C^1$ radial functions that are neither convex nor bodies of revolution.
```
7. Bibliography, new entry
   - Old:
```
\bibitem[DLMF]{DLMF}
```
   - New:
```
\bibitem[CP]{CP} Curated by Paata Ivanisvili, \emph{Origin-symmetric convex bodies with constant perimeters of central sections are balls}, companion paper, 2026.

\bibitem[DLMF]{DLMF}
```

## Version 2.2 (28 December 2026, 12:15 PT)

Reason: the unpublished theorem of Howard, Nazarov, Ryabogin and Zvavitch is reported in the literature for two star bodies of revolution with C¹ radial functions. A research draft of A. Vázquez Velasco of 13 December 2026 (not refereed) gives two such bodies, even with C^∞ radial functions, that are different and have equal section perimeters. Its proof was read line by line by one automated reader; no gap found; a numerical test for n = 3 agrees. So the theorem, as reported for two bodies, needs a further assumption. If one of the bodies is a ball, it is right (Theorem B, Corollary B.1). Theorem B′ is consistent with the draft: its condition (zR₁)′ ≠ 0 fails for these bodies. No theorem, proof or number changed; no proof of the paper uses the reported theorem. The new sentences were not read by the paper auditors.

1. Date line
   - Old:
```
\date{Version 2.1, 22 December 2026}
```
   - New:
```
\date{Version 2.2, 28 December 2026}
```
2. Section 1.2, bodies of revolution
   - Old:
```
The preprint \cite{HNRZ} is unpublished and we have not seen it.
```
   - New:
```
The preprint \cite{HNRZ} is unpublished and we have not seen it. For two star bodies the statement needs a further assumption, see the remark after Theorem~\ref{thmBp}.
```
3. Section 1.4, before Theorem B′
   - Old:
```
For uniqueness we prove a zone-local form of the $C^1$ case.
```
   - New:
```
For two bodies with $C^1$ radial functions we have a zone-local uniqueness theorem with a condition on one of them.
```
4. Section 1.4, after Theorem B′
   - Old:
```
it holds with $s_1=1$ when $K_1$ is strictly convex and $\rho_{K_1}$ is $C^1$ away from the poles. The next theorem shows
```
   - New:
```
it holds with $s_1=1$ when $K_1$ is strictly convex and $\rho_{K_1}$ is $C^1$ away from the poles.

Without this condition the theorem is false, even for $C^\infty$ radial functions: a research draft of V\'azquez Velasco \cite{Vaz26} (13~December 2026, not refereed) gives two different origin-symmetric star bodies of revolution about the same axis with $C^\infty$ radial functions and equal section perimeters. They coincide outside two opposite caps and have horizontal tangent planes along the rims of the caps (there the two roots of the quadratic equation for $R'$, compare \S\ref{sec:method}, coincide), and neither of them is convex. So the result of \cite{HNRZ}, as it is reported for two bodies, needs a further assumption; if one of the bodies is a ball, it is true by Theorem~\ref{thmB}. (Note added on 28 December 2026; one automated reader of this project has checked the proof in \cite{Vaz26} and found no gap.)

The next theorem shows
```
5. Section 1.6, credits
   - Old:
```
as reported in \cite[\S3]{RYZ12} and \cite{Gar26}. Theorem~\ref{thm1} complements
```
   - New:
```
as reported in \cite[\S3]{RYZ12} and \cite{Gar26}; on the statement for two bodies see the remark after Theorem~\ref{thmBp}. Theorem~\ref{thm1} complements
```
6. Bibliography, new entry
   - Old:
```
\bibitem[Yas10]{Yas10}
```
   - New:
```
\bibitem[Vaz26]{Vaz26} A.~V\'azquez Velasco, \emph{Symmetric smooth star bodies with identical central-section perimeters}, research draft (not refereed; automated assistance disclosed by the author), 13~December 2026, 14:05~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/4d7bad8686/research/gardner-star-section-perimeters/PROOF.md} (not accessible on 28~December 2026).

\bibitem[Yas10]{Yas10}
```

## Version 2.3 (28 December 2026, 13:43 PT)

Notes on two preprints of others: D. Ryabogin, K. Tatarko, V. Yaskin and A. Zvavitch, arXiv:2612.37613v1 (submitted on 22 December 2026, 10:06 PT; unrefereed; proof read by two automated readers of this project, no gap found), and the second preprint of these authors on central sections, *Counterexamples to uniqueness from the surface areas of central sections*, Hexagon 2612.06353v1 (23 December 2026; unrefereed). No theorem, number or proof changed. Not read by the paper auditors.

1. Date and version number
   - Old:
```
\date{Version 2.2, 28 December 2026}
```
   - New:
```
\date{Version 2.3, 28 December 2026}
```
2. Abstract
   - Old:
```
For general convex bodies the question was answered later, also positively, in a companion paper with a computer-assisted proof.
```
   - New:
```
For general convex bodies the question was answered later, also positively: in a companion paper with a computer-assisted proof, and without a computer, in all dimensions, in a preprint of Ryabogin, Tatarko, Yaskin and Zvavitch.
```
3. Section 1.1
   - Old:
```
there is no such body \cite[Theorem~1]{CP}; that proof is computer-assisted (note added on 22 December 2026).
```
   - New:
```
there is no such body \cite[Theorem~1]{CP}, \cite[Theorem~1]{RTYZ}. The first of these two proofs is computer-assisted; the second is not, and it holds for the surface areas of the hyperplane sections in all dimensions (notes added on 22 and 28 December 2026).
```
4. Section 1.2, Rusu
   - Old:
```
and, for some $k$, all $k$-dimensional central sections of $K_t$ have the same boundary measure as those of $B$, then $\rho_t\equiv1$.
```
   - New:
```
and, for some $k$, all $k$-dimensional central sections of $K_t$ have the same boundary measure as those of $B$, then $\rho_t\equiv1$. Her conjecture is now proved \cite[Theorem~1, Corollary~2]{RTYZ}.
```
5. Section 1.6 (credits), new paragraph
   - Old:
```
Theorem~\ref{thm1} complements Rusu's theorem on analytic families \cite[Theorem~7]{Rus08}.
```
   - New:
```
Theorem~\ref{thm1} complements Rusu's theorem on analytic families \cite[Theorem~7]{Rus08}.

\emph{Note added on 28 December 2026.} The statements of Theorems~\ref{thm1} and~\ref{thm3} and of the first sentence of Corollary~\ref{corB1}(a) are contained in the theorem of Ryabogin, Tatarko, Yaskin and Zvavitch \cite[Theorem~1, Corollary~2]{RTYZ}: an origin-symmetric convex body in $\R^n$ is a ball if, for some $k$ with $2\le k\le n-1$, all its $k$-dimensional central sections have the same surface area. Their preprint was submitted on 22 December 2026 at 10:06~PT and became public in the evening of that day. Our proofs are different and were found independently; Corollary~\ref{corB1} is of 9 December, and Theorems~\ref{thm1} and~\ref{thm3} were recorded on 22 December at 08:22~PT. Theorems~\ref{thm2}, \ref{thmA}, \ref{thmB} and~\ref{thmBp} are not contained in it. In a second preprint \cite[Theorem~2]{RTYZb} (23 December 2026) the same authors construct, for all $n$ and $k$ with $2\le k\le n-1$, non-convex star bodies of revolution with Lipschitz radial functions whose $k$-dimensional central sections have the same surface areas as those of the ball; for $n=3$ compare Theorem~\ref{thmC}, which is of 9 December.
```
6. Section 1.2, without symmetry
   - Old:
```
So origin symmetry cannot be dropped from (U).
```
   - New:
```
So origin symmetry cannot be dropped from (U). It cannot be dropped from (E) either \cite[Theorem~1]{RTYZb} (note added on 28 December 2026).
```
7. Section 10, question (1)
   - Old:
```
The answer is positive \cite[Theorem~1]{CP}, but the proof is computer-assisted. For a proof without a computer it would, by Remark~\ref{rem:room}, be sufficient to prove
```
   - New:
```
The answer is positive \cite[Theorem~1]{CP}, \cite[Theorem~1]{RTYZ}; the second proof uses no computer and is different from what follows. By Remark~\ref{rem:room} it would also be sufficient to prove
```
8. Section 10, question (3)
   - Old:
```
For $n\ge4$ we have no result on the surface areas of the central hyperplane sections of bodies that are not close to a ball, and no analogue of Theorem~\ref{thm2} for these areas.
```
   - New:
```
For $n\ge4$ we have no analogue of Theorem~\ref{thm2} for the surface areas of the central hyperplane sections. If one of the two bodies is a ball, closeness is not needed \cite[Theorem~1]{RTYZ}.
```
9. New references [RTYZ] and [RTYZb]
   - Old:
```
\bibitem[Rus08]{Rus08}
```
   - New:
```
\bibitem[RTYZ]{RTYZ} D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{A characterization of the Euclidean ball by the surface areas of its central sections}, preprint, 22~December 2026, arXiv:2612.37613v1.

\bibitem[RTYZb]{RTYZb} D.~Ryabogin, K.~Tatarko, V.~Yaskin and A.~Zvavitch, \emph{Counterexamples to uniqueness from the surface areas of central sections}, unrefereed preprint, Hexagon 2612.06353v1, 23~December 2026, \url{https://hexagonmath.org/2612.06353v1}.

\bibitem[Rus08]{Rus08}
```

## Version 2.4 (15:19 PT, 29 December 2026): a later preprint on bodies of revolution, a dead link; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Sections 14 and 15 (N114, N115).

1. version line (line 52 of the text before)
   Old:
```tex
\date{Version 2.3, 28 December 2026}
```
   New:
```tex
\date{Version 2.4, 29 December 2026}
```

2. Section 1.4, remark after Theorem B' (line 168 of the text before)
   Old:
```tex
and found no gap.)
```
   New:
```tex
and found no gap. Note added on 29~December 2026: for two origin-symmetric \emph{convex} bodies of revolution in $\R^n$ neither smoothness nor a common axis is needed, by a later preprint of Zh.~Wang \cite[Theorem~1.1]{Wan26}, not refereed and not checked by us.)
```

3. reference: the public repository is no longer accessible (line 1134 of the text before)
   Old:
```tex
 (not accessible on 28~December 2026)
```
   New:
```tex
 (no longer public on 29~December 2026)
```

4. new reference (line 1136 of the text before)
   Inserted before
```tex
\bibitem[Yas10]{Yas10}
```
   the text
```tex
\bibitem[Wan26]{Wan26} Zh.~Wang, \emph{Central section boundary areas: uniqueness for rough convex bodies of revolution and local Sobolev stability}, unrefereed preprint, 28~December 2026, DOI 10.5281/zenodo.25743614.
```

md5 before: `main.tex` 4258e8d87e1b86674a9692bd98c5ec87; after: `main.tex` 4d7becc92f269c796af475fde103a008, `main.pdf` b20dc73fa198f767394f6075e0ea563b, 25 pages. Every old string occurred exactly once.
