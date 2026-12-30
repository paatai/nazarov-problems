# Revisions — paper/barker-larman-planar

## Revision 1 (2026-12-09)

Responds to the two independent paper audits:
- `AUDIT_paper_1.md` (md5 55e5b90d0737c389a370dbeed9cf5777): PASS WITH FIXES; required Fix 1 and Fix 2; optional
  suggestions 1–12.
- `AUDIT_paper_2.md` (md5 50cd69a84c3721c98454598911d3e5ab): PASS WITH FIXES; required H1–H4; optional S1–S5.

| | `main.tex` md5 | `main.pdf` md5 | pages | PDF size |
|---|---|---|---|---|
| revision 0 (commit 85bca35a) | 223c85047ad12b5d3bc52fdf6c812cda | f9ac0ddbc2a026a9514dbe8662a3fda4 | 14 | 480234 bytes |
| revision 1 | cdf6d9ce3069251b363ef6e4fdf99d07 | 805227a83ba791cc14f51b66c2f0260e | 14 | 481903 bytes |

- Every change replaces text inside one source line. `main.tex` has 565 lines in both revisions, so each old line number
  equals the new one. Twenty lines changed: 55, 75, 76, 77, 80, 159, 167, 170, 172, 391, 393, 397, 446, 458, 470, 498,
  501, 505, 522, 528. A word-level diff against revision 0 shows no other change.
- No theorem statement changed. The only changes inside lettered environments are the optional heading of Corollary E
  (O1) and a phrase removed from Problem L\*₂ that did not enter its statement (O10).
- `code/` is unchanged (no audit asked for a change; `md5sum -c MD5SUMS` in `code/` passes, 49 entries), so the
  certificates were not rerun.

## Deviations from the auditors' exact texts
1. **§1.5, l. 170 (audit 1 Fix 2 merged with audit 2 H1; R3).** H1's new text is used verbatim, followed by one added
   sentence: "The statements we attribute to \cite{BL01} were checked against its full text." This takes audit 1's
   "acceptable alternative" (keep the Rogers credit and "Lemma 2", and replace "we could not consult its full text, …"
   with an accurate statement of what was read) instead of its minimal fix. **No page number** is given, although the
   alternative asks for one: the copy of [BL01] read for this revision is a full-text extraction without page breaks,
   and no paginated copy could be reached (the publisher's site and the open repository copy refuse automated access).
   Lemma 2 is cited by its number instead.
2. **§1.5, l. 172 (audit 2 H2 merged with audit 1 suggestion 2; R4).** H2's new text is used with its last clause
   "nothing else in the paper depends on them" replaced by audit 1's "none of Theorems A–D and Corollary E depends on
   them". The paragraph after Proposition 7.1 depends on the (†) Proposition 7.1, and the paragraph after Problem L\*₂
   depends on the (†) Remark 6.8 (audit 1, suggestion 2).

All other required texts are applied verbatim.

## Required fixes

### R1. Audit 1, Fix 1: Remark 7.2, last two sentences (l. 501 → l. 501)
Verbatim.

Old (l. 501):
```
This rules out only the fixed-space scheme with a Lipschitz bound on $DF$. Schemes that bound $\sup\|I-A\,DF\|$ directly, other formulations of the equation such as the one in Remark~\ref{rem:desing}, and a posteriori Nash--Moser arguments are not excluded by it.
```
New (l. 501):
```
This rules out only the fixed-space scheme with a Lipschitz bound on $DF$. Schemes for $F$ that bound $\sup\|I-A\,DF\|$ directly, with $A$ injective, on a ball containing the solution are excluded by the paragraph after Proposition~\ref{prop:coker}; other formulations of the equation such as the one in Remark~\ref{rem:desing}, and a posteriori Nash--Moser arguments, are excluded by neither argument.
```

### R2. Audit 1, Fix 2, first part: §1.2, "Poncelet polygons and a necessary condition" (l. 76 → l. 76)
Verbatim (audit 1's text for line 76). The Rogers credit is kept once, in §1.5 (R3), where it is now sourced from the
full text of [BL01]. The same line also carries the citation change of O14.

Old (l. 76):
```
and in a counterexample $N(K_1)=N(K_2)$ is even; Barker and Larman credit the area argument behind the parity to C.~A.~Rogers.
```
New (l. 76):
```
and in a counterexample $N(K_1)=N(K_2)$ is even.
```

### R3. Audit 1, Fix 2, second part, merged with audit 2, H1: §1.5, credit to [BL01] (l. 170 → l. 170)
Audit 2 read [BL01] in full (its B.2) and supplied H1. Audit 1 allows keeping the Rogers credit and "Lemma 2" if [BL01]
itself is read. For this revision a full-text extraction of [BL01] was read (it is kept outside the repository): Lemma 2
reads "Then N(K) and N(M) are equal and even", and its proof says "The method used was proposed by C.A. Rogers." So H1's
text is used verbatim, followed by the sentence of deviation 1. Audit 1's minimal replacement for this line ("…;
Theorem~\ref{thm:A} reproves and slightly extends their parity result, …") is therefore not used.

Old (l. 170):
```
The chord map of Lemma~\ref{lem:chart}(e), its area preservation and the parity of $N$ in Theorem~\ref{thm:A}(a) are due to Barker and Larman \cite{BL01}, who credit the area argument to C.~A.~Rogers; Theorem~\ref{thm:A} reproves and slightly extends their Lemma~2, and the rest of Lemma~\ref{lem:chart} is standard. The equality of the rotation numbers and the count of $N$ components may be implicit in their proof; we could not consult its full text, and the statements we attribute to \cite{BL01} follow the summaries cited above.
```
New (l. 170):
```
The chord map of Lemma~\ref{lem:chart}(e) and its area preservation are due to Barker and Larman \cite{BL01}, who credit the area argument to C.~A.~Rogers. Their Lemma~2 states that in a counterexample $N(K_1)=N(K_2)$ and that this number is even; this is the rationality of the rotation numbers, the equality of their denominators and the parity of $N$ in Theorem~\ref{thm:A}(a). Theorem~\ref{thm:A} reproves and slightly extends their Lemma~2, and the rest of Lemma~\ref{lem:chart} is standard. The equality of the rotation numbers themselves and the count of $N$ components are implicit in their proof, which shows that a lens between the two boundaries returns to itself under the chord map and that its points alternate between $K_1\setminus K_2$ and $K_2\setminus K_1$. The statements we attribute to \cite{BL01} were checked against its full text.
```

### R4. Audit 2, H2, first part, merged with audit 1, suggestion 2: §1.5, the (†) convention (l. 172 → l. 172)
H2's text with audit 1's last clause (deviation 2).

Old (l. 172):
```
Statements and remarks marked~\auditonly{} were checked by the adversarial audit only. They are included for orientation, and nothing else in the paper depends on them.
```
New (l. 172):
```
Statements and remarks marked~\auditonly{} were checked by the adversarial audit only, except the paragraph after Proposition~\ref{prop:coker}, a short deduction from that proposition that was checked only in the final audits of this paper. They are included for orientation, and none of Theorems~\ref{thm:A}--\ref{thm:D} and Corollary~\ref{cor:E} depends on them.
```

### R5. Audit 2, H2, second part: the paragraph after Proposition 7.1 (l. 498 → l. 498)
Verbatim. This also marks the paragraph, as audit 1's suggestion 2 proposes.

Old (l. 498):
```
The function $s$ is bounded and not identically zero.
```
New (l. 498):
```
\auditonly{} The function $s$ is bounded and not identically zero.
```

### R6. Audit 2, H3: abstract, two phrases (l. 55 → l. 55)
Verbatim. The first phrase also settles audit 1's suggestion 4.

Old (l. 55):
```
the difference of the two tangent-length functions changes sign along every orbit,
```
New (l. 55):
```
the sign of the difference of the two tangent-length functions alternates along every orbit of either Poncelet map,
```
Old (l. 55):
```
the parity of $N$ is due to Barker and Larman.
```
New (l. 55):
```
that the rotation numbers are rational with a common even denominator is due to Barker and Larman.
```

### R7. Audit 2, H4: §7, first paragraph (l. 470 → l. 470)
Verbatim.

Old (l. 470):
```
and states two open problems, each of which would give a counterexample.
```
New (l. 470):
```
and states two open problems that describe routes to a counterexample: a solution of Problem~\ref{prob:L2} would give one, and a solution of Problem~\ref{prob:L1} would give one together with an a posteriori Nash--Moser theorem with explicit constants and a certified Sobolev bound for the defect.
```

## Adopted optional suggestions

### O1. Audit 1, suggestion 1 (first part): heading of Corollary E (l. 159 → l. 159)
Heading only; the statement is unchanged.

Old (l. 159):
```
\begin{corL}{E}[weak stability]\label{cor:E}
```
New (l. 159):
```
\begin{corL}{E}[weak stability; computer-assisted]\label{cor:E}
```

### O2. Audit 1, suggestion 1 (third part): ω(ε) = C/log(1/ε) only for small ε (l. 167 → l. 167; l. 458 → l. 458)
"For small ε" is the auditor's wording. In the proof of Corollary E (l. 458) the auditor's example range ε ≤ e^{−1} is
used. Every ε_{δ,256} is at most 9.79·10⁻⁴⁸ (Theorem D), so the proof is unaffected.

Old (l. 167):
```
such as $\omega(\eps)=C/\log(1/\eps)$; they only force
```
New (l. 167):
```
such as $\omega(\eps)=C/\log(1/\eps)$ for small $\eps$; they only force
```
Old (l. 458):
```
With $\omega(\eps)=C/\log(1/\eps)$ the best of the four cases,
```
New (l. 458):
```
With $\omega(\eps)=C/\log(1/\eps)$ for $\eps\le e^{-1}$, the best of the four cases,
```

### O3. Audit 1, suggestion 2
Merged into R4 (last clause of §1.5) and R5 (the (†) mark on the paragraph after Proposition 7.1).

### O4. Audit 1, suggestion 3: why the hyperplane is closed and proper (l. 498 → l. 498)
A sentence is inserted after "…in which $F$ takes its values." It writes out audit 1's argument (re-derived also in
audit 2, C.8), with r_{K₁} − r_{K₂} written r_K − r_{R_{π/2}K} as in this paragraph.

Old (l. 498):
```
in which $F$ takes its values. Consequently no injective bounded operator
```
New (l. 498):
```
in which $F$ takes its values. The hyperplane is the kernel of the bounded functional $f\mapsto\int s f\dd\theta$, which is not zero on these spaces: mollifying $s$ preserves the relation $f(\theta+\frac\pi2)=-f(\theta)$ and gives smooth $f$ with $\int sf\dd\theta\to\int s^2\dd\theta>0$, because $r_K-r_{R_{\pi/2}K}$ is continuous and nonzero on a non-empty open set. Consequently no injective bounded operator
```

### O5. Audit 1, suggestion 4
Settled by R6 (audit 2's H3, first phrase); no separate change.

### O6. Audit 1, suggestion 5: Step 5, centre of the root enclosure (l. 393 → l. 393)
This matches `code/rigorous_defect.py` (`root_enclosure`: a binary64 starting value, Newton steps at P bits, then a
ball of radius 2^{−(P−38)} about the result).

Old (l. 393):
```
around a floating-point approximation of the root.
```
New (l. 393):
```
around a $P$-bit approximation of the root, computed by Newton's method from a floating-point starting value.
```

### O7. Audit 1, suggestion 6 = audit 2, S5: Step 4 (l. 391 → l. 391)
Audit 2's exact text.

Old (l. 391):
```
By Lemma~\ref{lem:rot}, $\rho_{R_{\pi/2}K}(\varphi)=\rho(\varphi-\frac\pi2)$
```
New (l. 391):
```
By definition of $R_{\pi/2}$, $\rho_{R_{\pi/2}K}(\varphi)=\rho(\varphi-\frac\pi2)$
```

### O8. Audit 1, suggestion 7: notation in §6.4 (l. 446 → l. 446)
In §6.4 the function arccos(1/ρ) is renamed α, the name it has in Lemma 6.5, in Step 6 and in l. 444 ("sup|α′|").
The letters a and a(θ) keep their meaning in Step 5 and Lemma 6.5.

Old (l. 446):
```
Let $R=(\rho^2-1)^{1/2}$, $a=\arccos(1/\rho)$ and $\Phi=(\mathrm{id}+a)^{-1}$, which exists since $|a'|<1$.
```
New (l. 446):
```
Let $R=(\rho^2-1)^{1/2}$, $\alpha=\arccos(1/\rho)$ as in Lemma~\ref{lem:strip}, and $\Phi=(\mathrm{id}+\alpha)^{-1}$, which exists since $|\alpha'|<1$.
```
Old (l. 446):
```
certified by monotonicity of $\mathrm{id}+a$;
```
New (l. 446):
```
certified by monotonicity of $\mathrm{id}+\alpha$;
```

### O9. Audit 1, suggestion 8: Step 7, periodicity on the strip (l. 397 → l. 397)

Old (l. 397):
```
The function $f(\tau)=D(\tau/2)$ is $2\pi$-periodic, holomorphic on
```
New (l. 397):
```
The function $f(\tau)=D(\tau/2)$ is $2\pi$-periodic (on the closed strip as well, by the identity theorem and continuity, since $D$ is $\pi$-periodic on $\R$), holomorphic on
```

### O10. Audit 1, suggestion 9 (first option, "drop it"): Problem L\*₂ (l. 522 → l. 522)
The phrase did not enter the statement, so the problem is unchanged.

Old (l. 522):
```
For some $\delta$, for instance $\delta=0.2$, find $M_0$, $C$ and $q<1$ such that
```
New (l. 522):
```
Find $M_0$, $C$ and $q<1$ such that
```

### O11. Audit 1, suggestion 10: Remark 7.4 (l. 528 → l. 528)

Old (l. 528):
```
the certified defects lie $38$--$46$ orders
```
New (l. 528):
```
the certified defects for $M=256$ lie $38$--$46$ orders
```

### O12. Audit 1, suggestion 11, and audit 2, S1 (disc case): §1.2, "One body a disc" (l. 75 → l. 75)
Theorem 1 of [BL01] says that K "is a unique multiple of B", that is, a disc concentric with B. This locator sources the
concentricity that audit 1 found missing from [YZ17, §1].

Old (l. 75):
```
is a disc concentric with it \cite{BL01} (as recalled in \cite[\S1]{YZ17});
```
New (l. 75):
```
is a disc concentric with it \cite[Theorem~1]{BL01} (as recalled in \cite[\S1]{YZ17});
```

### O13. Audit 1, suggestion 12: §1.2, "Higher dimensions" (l. 80 → l. 80)
Audit 1's exact text.

Old (l. 80):
```
the convergence of his construction is left open.
```
New (l. 80):
```
the convergence of his construction is left open in \cite{Had26}.
```

### O14. Audit 2, S1 (other bullets): [BL01]'s own numbering in §1.2 (l. 76 → l. 76; l. 77 → l. 77)
The numbers were checked against the full-text extraction: Lemma 1 (all such polygons have the same number of
vertices), Lemma 2 (equal and even), Theorem 2 (lines at distance between 1 − ε and 1), Theorem 4 (sections by
j-planes, 1 ≤ j ≤ d − 2) and Theorem 5 (odd d). The single-touching-point result is the theorem of the section "A ball
on the boundary", whose label is lost in the extraction. It lies between Theorems 2 and 4 and is cited as Theorem 3,
as audit 2 does. "as summarized in" becomes "see also", since the statements are now taken from [BL01] itself.

Old (l. 76):
```
\emph{Poncelet polygons and a necessary condition} \cite{BL01} (as summarized in the review Zbl~0999.52002).
```
New (l. 76):
```
\emph{Poncelet polygons and a necessary condition} \cite[Theorem~3 and Lemmas~1--2]{BL01} (see also the review Zbl~0999.52002).
```
Old (l. 77):
```
\emph{Variants} \cite{BL01} (as summarized in \cite[\S1]{HR26} and \cite[\S\S1, 6]{FRSY26}).
```
New (l. 77):
```
\emph{Variants} \cite[Theorems~2, 4 and~5]{BL01} (see also \cite[\S1]{HR26} and \cite[\S\S1, 6]{FRSY26}).
```

### O15. Audit 2, S3 (second part): caution on formal solutions (l. 505 → l. 505)
A sentence is inserted in Remark 7.3 after the comparison with [Had26].

Old (l. 505):
```
is an analogous formal solution for a body of revolution and a ball. Moreover,
```
New (l. 505):
```
is an analogous formal solution for a body of revolution and a ball. Formal solvability to all orders does not imply convergence: the convergence of Haddad's series is left open in \cite{Had26}, and we do not know whether the series for $g$ converges. Moreover,
```

### O16. Audit 2, S4: Remark 7.4 (l. 528 → l. 528)
Verbatim.

Old (l. 528):
```
It is equally compatible with an obstruction below the levels reached.
```
New (l. 528):
```
It is also compatible with an obstruction below the levels reached.
```

## Suggestions not adopted
- **Audit 1, suggestion 1, second part** (say in §1.5 that Corollary E is new and was checked by the paper audits
  only): §1.5 already lists Corollary E as new, and "checked by the paper audits only" would understate its checking,
  since the adversarial audit checked the constructor's corollary, which implies Corollary E (audit 2, C.7 and G).
- **Audit 1, suggestion 9, second option** (tie K_M to δ): it would change Problem L\*₂; the first option was taken (O10).
- **Audit 1, suggestion 11, the derivation** (constant chords force the centre to be 0): not needed once the locator
  [BL01, Theorem 1] sources the concentricity (O12).
- **Audit 2, S2** (cite the unrefereed 2026 preprint on R³ with its identifier): the paper keeps the neutral reference
  the writing rule prescribes ("an unrefereed 2026 preprint"); a bibliography entry would have to name a preprint
  server that audit 2 itself leaves unnamed.
- **Audit 2, S3, first part** (cite Yaskin–Yaskina 2015 among the special classes): it adds a three-dimensional result
  to the survey instead of correcting anything, does not concern the planar problem (audit 2, B.4), and its statement
  would need a check against the source that this revision did not make.

## Build and checks
- Built in /tmp with four pdflatex passes (pdfTeX 1.40.25, TeX Live 2023), each under `timeout 900 nice -n 10` and
  each with exit status 0. The final log has no warnings, no undefined references or citations and no over- or
  underfull boxes. The PDF has 14 pages, as before. A second four-pass build in another /tmp directory gives a PDF
  identical to `main.pdf` after masking /CreationDate, /ModDate and /ID. Only `main.pdf` was copied back.
- pdfinfo: Title "The planar Barker–Larman problem: rigidity near odd discs and rigorous near-counterexamples", Author
  "Curated by Paata Ivanisvili", Creator and Producer empty, 14 pages, 481903 bytes.
- Every edited passage was checked in the PDF text (pdftotext), including "[BL01, Theorem 3 and Lemmas 1–2]", the (†)
  at the start of the paragraph after Proposition 7.1 and "are excluded by neither argument".
- The author line (`\author`, l. 50, and `pdfauthor`, l. 6) and the acknowledgment (l. 543) are unchanged. A search of
  `main.tex`, the PDF text, this file and `STATUS.md` for company, lab and product names and for e-mail addresses finds
  only the required acknowledgment line.

## Version 1.1 (01:03 PT, 22 December 2026): the exact counterexample in dimension 4 is cited; the paper stays FINAL

Reason: message of the coordinator of 22 December 2026, item 3; `catalog/recheck/sheet_update_geometry.md`, sheet N116.

1. Section 1.1, after the quotation. Old: "The problem is open: Fish, Ryabogin, Sun and Yaskin write" New: "When the first version of this paper was written (8~December 2026) the problem was open: Fish, Ryabogin, Sun and Yaskin write"
2. Section 1.1, same paragraph, end. Inserted: "A preprint of Haddad \cite{Had26b} of 19~December 2026 gives a negative answer in dimension~$4$ (see the last item of Section~\ref{subsec:previous})."
3. Section 1.2, item "Higher dimensions". Inserted: "In a later unrefereed preprint \cite[Theorem~1.1]{Had26b} he gives, with a computer-assisted proof, an exact counterexample to this version in $\R^4$: a symmetric convex body of revolution that is not a ball and whose sections by hyperplanes tangent to $B^4$ all have the same volume."
4. Section 2, item (R2) (layout only: one more line on page 5). Old: "$f$ has a periodic point if and only if" New: "$f$ has a periodic point if\enlargethispage{\baselineskip} and only if"
5. Bibliography, new entry [Had26b]. Old: "\bibitem[Ham82]{Ham82}" New: "\bibitem[Had26b]{Had26b} J.~Haddad, \emph{A convex counterexample to the Barker--Larman problem in dimension~$4$}, preprint, arXiv:2612.32525 (2026).
\bibitem[Ham82]{Ham82}"
6. Acknowledgments. Old: "This work was done with ..." New: "The proofs in this paper were generated using Grok Bot using Grok Build."
7. Version line "Version 1.1, 22 December 2026" on the first page.

No theorem, proof or number changed.

md5: `main.tex` 20c5612a575655a631b4902b1f6a4963, `main.pdf` 171196f54647aaf1c095bf7fba371f9c. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (01:31 PT, 22 December 2026): the planar question is answered in a companion paper; status sentences only; the paper stays FINAL

Reason: the planar conjecture of Barker and Larman is disproved (sheet N116, `targets/barker-larman-planar-2/AUDIT.md`; paper `paper/barker-larman-counterexample`). The sentences of this paper that call the question open are outdated. The general statement (every disc rB, r ≥ 1) was checked in both audits of the companion paper.

1. Version line. Old: "\date{Version 1.1, 22 December 2026}" New: "\date{Version 1.2, 22 December 2026}"
2. Abstract, second sentence. Old: "The question is open, even for bodies close to a disc. We study it through" New: "When this paper was written the question was open, even for bodies close to a disc; a companion paper now answers it in the negative, near every disc. We study it through"
3. Abstract, last two sentences. Old: "We explain what is missing for an exact counterexample. The question itself remains open." New: "We explain what is missing for an exact counterexample near these bodies."
4. Section 1.1, after the sentence on dimension 4. Old: "gives a negative answer in dimension~$4$ (see the last item of Section~\ref{subsec:previous})." New: "gives a negative answer in dimension~$4$ (see the last item of Section~\ref{subsec:previous}). The planar question is answered in the negative in the companion paper \cite{Iv2}: every $C^k$-neighbourhood of every disc $rB$, $r\ge1$, contains two different bodies with equal tangent chords. The results below are not affected."
5. Section 1.4, after Theorem B. Old: "The bound in (b) says nothing about uniqueness in a full neighbourhood of the disc, which remains open (Section~\ref{sec:open})." New: "The bound in (b) says nothing about uniqueness in a full neighbourhood of the disc. There uniqueness fails \cite{Iv2}."
6. Section 7, first paragraph. Old: "but we do not know whether an exact solution exists near them." New: "but we do not know whether an exact solution exists near them; those of \cite{Iv2} are close to discs."
7. Section 8, item (1). Old: "\item The question of Barker and Larman, quoted in Section~\ref{subsec:question}, remains open, also in a small neighbourhood of the disc." New: "\item The question of Barker and Larman, quoted in Section~\ref{subsec:question}, has a negative answer near every disc \cite{Iv2}. Are there two different bodies with real-analytic boundaries and equal tangent chords? Describe all pairs."
8. Section 8, item (3). Old: "but discs with even denominators come arbitrarily close (Remark~\ref{rem:evenclose})." New: "but discs with even denominators come arbitrarily close (Remark~\ref{rem:evenclose}). \emph{Answer:} no, for every $k$ \cite{Iv2}."
9. Section 8, item (4). Old: "but it has no bounded inverse in general." New: "but it has no bounded inverse in general. \emph{Answer:} no, for every $k$ \cite{Iv2}."
10. Section 8, item (5). Old: "Certify such bodies, and decide whether exact solutions exist." New: "Certify such bodies, and decide whether exact solutions exist near them; close to this disc they exist \cite{Iv2}."
11. Bibliography, new entry. Old: "\bibitem[Joh17]{Joh17}" New: "\bibitem[Iv2]{Iv2} Curated by Paata Ivanisvili, \emph{Planar convex bodies are not determined by the lengths of their chords tangent to a disc}, companion preprint, 2026.
\bibitem[Joh17]{Joh17}"

No theorem, proof or number changed. Items (2) and (6) of Section 8, Problems L*₁ and L*₂ and the remarks of Section 7 are unchanged: they concern analytic bodies near those of Theorem D, about which the companion paper says nothing. The new sentences were not read by the paper auditors.

md5: `main.tex` bc20bfc69ac3612ada62d9b01348b3b8, `main.pdf` 3c45ddccb26b85d28b0509c8dda08d10. 15 pages (three references moved to a new page). Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.


## Version 1.3 (17:15 PT, 22 December 2026): credits added; the paper stays FINAL

Reason: A. Vázquez Velasco (17 and 18 December 2026) and A. Kravatskiy (7 December 2026, 21:03 PT); all texts are public drafts, not refereed. Checked by us: only the planar example with two ellipses, by hand and numerically.

1. Version line
   - Old:
```
\date{Version 1.2, 22 December 2026}
```
   - New:
```
\date{Version 1.3, 22 December 2026}
```
2. Section 1.2, new item before "Many distances"
   - Old:
```
\item \emph{Many distances.}
```
   - New:
```
\item \emph{Other inner bodies.} Barker and Larman posed the question for every convex body in place of the disc \cite[Conjecture~2]{BL01}. For suitable other inner bodies the answer is negative in every dimension $n\ge2$: in an unrefereed text of 17~December 2026 V\'azquez Velasco \cite{Vaz26a} gives a ball and an ellipsoid and a real-analytic inner body, not a ball, whose supporting hyperplanes cut sections of equal volume from both; \cite{Vaz26b} treats finitely many nested inner bodies. The disc is not settled there. We have checked only the planar example in \cite{Vaz26a}.
\item \emph{Many distances.}
```
3. Section 1.5, first paragraph
   - Old:
```
and that its points alternate between $K_1\setminus K_2$ and $K_2\setminus K_1$.
```
   - New:
```
and that its points alternate between $K_1\setminus K_2$ and $K_2\setminus K_1$. By the same conservation of area the equality of the rotation numbers and the parity of their denominator were proved by Kravatskiy \cite{Kra26}, 16~hours before our proof of 8~December 2026, and again by V\'azquez Velasco \cite{Vaz26c}; both texts are unrefereed, and we have not checked them.
```
4. Bibliography, new entry
   - Old:
```
\bibitem[Mat26]{Mat26}
```
   - New:
```
\bibitem[Kra26]{Kra26} A.~Kravatskiy, \emph{Even-period reduction for the planar Barker--Larman problem}, note (not refereed; automated assistance disclosed by the author), dated 8~December 2026, posted 7~December 2026, 21:03~PT, \url{https://github.com/alexlegeartis/MathNotSlop/blob/b85eef11a2/results/geometry/barker-larman-even-period/solution.md}.
\bibitem[Mat26]{Mat26}
```
5. Bibliography, three new entries
   - Old:
```
\bibitem[Yas11]{Yas11}
```
   - New:
```
\bibitem[Vaz26a]{Vaz26a} A.~V\'azquez Velasco, \emph{Equal-volume ellipsoid counterexamples to Barker--Larman with a general inner body}, research draft (not refereed; automated assistance disclosed by the author), 17~December 2026, 12:11~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/fa1c026113/research/major-open-problems-2026-12-16/geometry/barker-larman-ellipsoid-general-inner.md}.
\bibitem[Vaz26b]{Vaz26b} A.~V\'azquez Velasco, \emph{Arbitrarily many nested inner bodies do not determine an outer body}, research draft (not refereed; automated assistance disclosed by the author), 18~December 2026, 15:56~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/0bd248d11e/research/major-open-problems-2026-12-16/geometry/yaskin-zhang-many-nested-tangent-section-counterexamples.md}.
\bibitem[Vaz26c]{Vaz26c} A.~V\'azquez Velasco, \emph{Planar Barker--Larman uniqueness outside even Poncelet resonances}, research draft (not refereed; automated assistance disclosed by the author), 17~December 2026, 12:05~PT, \url{https://github.com/aadrianvv/kiwi-math-slopdrop/blob/16ceb71f92/research/major-open-problems-2026-12-16/geometry/barker-larman-poncelet-parity.md}.
\bibitem[Yas11]{Yas11}
```

No theorem, proof or number changed. md5: `main.tex` d1c136c4618aa0715fd1e4622f1a1cc9, `main.pdf` 80e194fc7f2c6fec6aa5e38faf708b61. 15 pages.

## Version 1.4 (19:35 PT, 22 December 2026): two open problems of Section 8 are answered; the paper stays FINAL

1. `main.tex`, line 51
   - Old:
```
\date{Version 1.3, 22 December 2026}
```
   - New:
```
\date{Version 1.4, 22 December 2026}
```
2. `main.tex`, line 536
   - Old:
```
… real-analytic boundaries and equal tangent chords? Describe all pairs.
```
   - New:
```
… real-analytic boundaries and equal tangent chords? \emph{Answer:} yes, near every disc $rB$ with $r\ge1$ \cite[Theorem~3 and the text after it]{Iv2}. Describe all pairs.
```
3. `main.tex`, line 541
   - Old:
```
… with moderate constants, but not this one.
```
   - New:
```
… with moderate constants, but not this one. \emph{Answer:} no, if the class contains the centrally symmetric bodies $K_\eps$ of \cite[Theorem~3]{Iv2} for $N=4$ and $p=1$, whose radial functions are holomorphic in a fixed strip and tend to $\sqrt2$ as $\eps\to0$, and their images under the rotation by $\pi/2$: each $K_\eps$ is different from its image and has the same tangent chords. For smaller classes the question is open.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `8ad1e0d37737f441b01a6869fa586c8f`, `main.pdf` md5 `b6359ea2c85320c43063b4e8d565166b`, 15 pages.

## Version 1.5 (15:19 PT, 29 December 2026): dead links marked; the paper stays FINAL

Reason: `catalog/recheck/sweep_2026_12_29/sheet_updates.md`, Section 20.

1. version line (line 51 of the text before)
   Old:
```tex
\date{Version 1.4, 22 December 2026}
```
   New:
```tex
\date{Version 1.5, 29 December 2026}
```

2. reference: the public repository is no longer accessible (line 565 of the text before)
   Old:
```tex
barker-larman-ellipsoid-general-inner.md}.
```
   New:
```tex
barker-larman-ellipsoid-general-inner.md} (no longer public on 29~December 2026).
```

3. reference: the public repository is no longer accessible (line 566 of the text before)
   Old:
```tex
yaskin-zhang-many-nested-tangent-section-counterexamples.md}.
```
   New:
```tex
yaskin-zhang-many-nested-tangent-section-counterexamples.md} (no longer public on 29~December 2026).
```

4. reference: the public repository is no longer accessible (line 567 of the text before)
   Old:
```tex
barker-larman-poncelet-parity.md}.
```
   New:
```tex
barker-larman-poncelet-parity.md} (no longer public on 29~December 2026).
```

md5 before: `main.tex` 8ad1e0d37737f441b01a6869fa586c8f; after: `main.tex` 4e10c532bf36f7256404b351786b3be9, `main.pdf` 16074034c713ebcb579c5d895119765d, 15 pages. Every old string occurred exactly once.
