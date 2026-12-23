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
