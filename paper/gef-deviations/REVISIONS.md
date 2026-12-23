Curated by Paata Ivanisvili

# Revisions — paper/gef-deviations

## Round 1 (2026-12-07 11:05 PT), after paper audits 1 and 2 (both PASS WITH MINOR REVISIONS)
Source before the round saved as /tmp/gd_before_rev.tex (md5 55084d3c5b3480d07de07b2d683b2145); after: `main.tex` md5
f81b998390fdf66ea031b1971e4ecbe0, `main.pdf` md5 48053ab65985d50d79e9817c9150e933 (17 pp.; was 16).

| Request | Location | Change |
|---|---|---|
| Audit 1 R1 (required) | Lemma 3.4(b), proof | point count renamed N (M is the open-mapping constant) |
| Audit 2 R2 (required; = audit 1 O2) | Lemma 3.4(b) | compact square: "taking $I=[0,1]^2$, a translate of $\rho I=[0,\rho]^2$ contains at most …" |
| Audit 1 R2 (required) | §1.3, Remark 5.1 | Krishnapur's parameter γ renamed τ (three places) |
| Audit 1 R3 (required) | Problem 7.2 | "cell of side $L(\kappa)$ …, where $L(\kappa)^2\sim4\log(1/\kappa)$ as $\kappa\to0$" |
| Audit 1 R4 + audit 2 R3 (required; merged) | §6 | "For the square lattices $L\Z^2$, the Gershgorin bound $1-\eps_L$ of Lemma~\ref{lem:gram}(a) is positive if and only if $L^2>3.1662866\ldots$, so Gershgorin's theorem alone gives no uniform positive lower bound at or below this covolume." |
| Audit 1 R5 + audit 2 R1 (required; merged) | §1.3 (Offord paragraph; conditional-bounds paragraph; "What is new", two sentences), §5.5, Problem 7.3 | the unconditional bound stated without proof in [GN19, §8.5] (derivable from their proof of Thm 8; non-trivial only for t ≫ r² log r; an upper bound of order exp(−Cc²r⁴/‖∇h‖²) for the probabilities at t = cr³; weaker than Cor. 4.2 for t ≪ r³); novelty: the matching lower bound at t = cr³ and the constants (4/A_± ± δ)c, and the main theorems, remain new as far as we can tell; Problem 7.3 uses audit 2's O7 wording ("at least of order $cr^4$ …, and at least of order $c^2r^4$ if one uses the remark in [GN19, §8.5]") |
| Audit 1 O1, O6, O7 (optional) | §1.3; abstract; Remark 1.5 | Krishnapur transfer mentioned; "Moreover, the cumulant generating function"; "$\ge0.991\cdot\frac4{A_\pm}$" |
| Audit 2 O1, O2, O5, O8 (optional) | §1.1; Remark 1.5; §1.4; Remark 5.1 | "A few lines after the theorem"; precise list of uses of the interpolation theorem; "with conditional probability at least $3/4$"; "does not extend to" |

Not applied (optional): audit 1 O3 / audit 2 O4 (constant c′ in Remark 3.8; the two versions differ), audit 1 O4 (issue numbers), O5 (new citation
SZZ08), audit 2 O3 (abstract), O6 (code). Note: audit 1 reports that its R5 finding is not independent of audit 2 (a commit message pointed
to [GN19, §8.5]); both audits checked the source themselves. Build: three pdflatex passes, 0 warnings, no over/underfull boxes; 17 pp.;
metadata unchanged.

## Round 2 (2026-12-07 11:12 PT), after the round-1 re-reviews (audit 2 PASS; audit 1: one remaining change)
`main.tex` md5 fb3c4b63b1cc60b17208c67b5341ffef, `main.pdf` md5 79c8dc8e4750c812f54e2cbb04007abe (17 pp.).

| Request | Location | Change |
|---|---|---|
| Audit 1 re-review (required) | §6 | `$L^2>3.1662866\ldots$` → `$L^2>3.1662865\ldots$` (exact threshold 3.16628655129…; recomputed by the coordinator with mpmath, 40 digits: ε_L − 1 = +3.1e−8 at 3.1662865, −2.9e−8 at 3.1662866) |

Not applied: audit 2's optional renaming of the paragraph header "Conditional deviation inequalities". Build: three passes, clean; 17 pp.

## Version 2.1 (00:21 PT, 22 December 2026): status sentences

Reason: Problem 7.3 is answered on the problem sheet N078; see `catalog/recheck/paper_credit_updates_C.md`.

1. Section 1.2, last sentence.
   - Old: `Still open are the exact rate function for $t\asymp r$ and the limits for fixed $c$ at $t=cr^3$ (Problems~\ref{prob:rate} and~\ref{prob:macro}).`
   - New: `Still open is the exact rate function for $t\asymp r$ (Problem~\ref{prob:rate}). The limits for fixed $c$ at $t=cr^3$ are not determined in this paper; they have been found since \cite{N078} (see the note after Problem~\ref{prob:macro}).`
2. Section 7, first paragraph.
   - Old: `by Corollary~3 and Theorem~2 there; Problems~\ref{prob:rate} and~\ref{prob:macro} remain open.`
   - New: `by Corollary~3 and Theorem~2 there. Problem~\ref{prob:macro} has been answered in \cite{N078}; see the note after it. Problem~\ref{prob:rate} remains open.`
3. Problem 7.3.
   - Old: `for intermediate $c$ we only know that they are positive and finite.`
   - New: `for intermediate $c$ this paper shows only that they are positive and finite.`
4. Note after Problem 7.3. Inserted: `\emph{Note added in version 2.1 (December 2026).} The limits exist \cite{N078}. Let $h\not\equiv0$ be real-valued, continuous and compactly supported, and let $c>0$; if $h\le0$, let $c<\frac1\pi\|h\|_{L^1}$. Then \[ \lim_{r\to\infty}r^{-4}\log\Prob\{r\,\nbar(r,h)>cr^3\}=-J_h(c), \] where $J_h(c)$ is the infimum of $\frac1{2\pi}\int_\C|\nabla v|^2\dd m+\frac2\pi\int_\C|v|\dd m$ over all compactly supported $v\in W^{1,2}(\C)$ with $v\le0$, $\Delta v\ge-2$ in the sense of distributions and $\frac1{2\pi}\int h\,\Delta v\ge c$. On this range of $c$ the function $J_h$ is finite, positive, convex, continuous and strictly increasing. For lower deviations replace $h$ by $-h$. No closed formula for $J_h$ is given there.`
5. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
6. Reference [N078]. Inserted: `\bibitem[N078]{N078} Curated by Paata Ivanisvili, \emph{Large and huge deviations for smooth linear statistics ($t\gtrsim r$)}, problem sheet N078 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
7. Version line "Version 2.1, 22 December 2026" on the first page.

md5: `main.tex` f7da614e565ae626093e489143507dbe, `main.pdf` ba15e55293b2520f77bb423bb499bdb9. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.2 (01:30 PT, 22 December 2026): one sentence on the deviations of n(r); the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 4; `targets/jlm-constants-2/AUDIT.md`, last section; sheet N076. The passages on Problem 7.3 (sheet N078) were corrected in version 2.1.

1. Version line on the first page.
   - Old: `\date{Version 2.1, 22 December 2026}`
   - New: `\date{Version 2.2, 22 December 2026}`
2. Section 1.2, "Indicator statistics".
   - Old: `$\log\Prob\{n(r)\ge m\}=-(\frac12+o(1))m^2\log m$ as $m\to\infty$ \cite[Theorem~1]{Kri06}. These results concern`
   - New: `$\log\Prob\{n(r)\ge m\}=-(\frac12+o(1))m^2\log m$ as $m\to\infty$ \cite[Theorem~1]{Kri06}. For deviations of size $\delta r^\alpha$ with fixed $\delta>0$, the limit of $r^{-\phi(\alpha)}\log\Prob\{|n(r)-r^2|>\delta r^\alpha\}$, where $\phi(\alpha)$ is the exponent in the law, is now known for every $\alpha\in[\frac12,2]\setminus\{1\}$; see \cite{N076} and the references there. These results concern`
3. Bibliography, new entry [N076].
   - Old: `\bibitem[N078]{N078}`
   - New: `\bibitem[N076]{N076}
Curated by Paata Ivanisvili, \emph{Exact constants in the Jancovici--Lebowitz--Manificat law}, problem sheet N076 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N078]{N078}`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged.

md5: `main.tex` 272c6f7c1198aa168e2c30c5cec1c8f0, `main.pdf` b59f471204f60b901f1220540aebea73. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.3 (02:58 PT, 22 December 2026): the deviations of n(r) at the critical scale; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT; part (2); `targets/jlm-critical-scale/AUDIT.md`; sheet N076.

1. Version line on the first page.
   - Old: `\date{Version 2.2, 22 December 2026}`
   - New: `\date{Version 2.3, 22 December 2026}`
2. Section 1, paragraph "Indicator statistics".
   - Old: `is now known for every $\alpha\in[\frac12,2]\setminus\{1\}$; see \cite{N076} and the references there.`
   - New: `is now known for every $\alpha\in[\frac12,2]$; for $\alpha=1$ it is given by the rate function of a large deviation principle, for which no closed formula is known. See \cite{N076} and the references there.`
3. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 82972c32fae2c8520e5f68fcd95e58d1, `main.pdf` a5a8da4a0d7566bb5a6dafffc01371f1. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.4 (04:17 PT, 22 December 2026): the rate function at t = κr; the paper stays FINAL

Reason: sheet N078, fourth pass, `targets/gef-linear-statistics-critical/AUDIT.md` (22 December 2026): Problem 7.1 is solved; the limits at t = κr exist and are the Legendre transform of a free energy.

1. Version line on the first page.
   - Old: `\date{Version 2.3, 22 December 2026}`
   - New: `\date{Version 2.4, 22 December 2026}`
2. Abstract, after the sentence on the constants for $t=\kappa r$.
   - Old: `\kappa^2/\log(e/\kappa)\lesssim c_\pm(\kappa)\le C_\pm(\kappa)\lesssim\kappa^2$ for small $\kappa$. For $t=cr^3$`
   - New: `\kappa^2/\log(e/\kappa)\lesssim c_\pm(\kappa)\le C_\pm(\kappa)\lesssim\kappa^2$ for small $\kappa$. (It has been proved since that $c_\pm(\kappa)=C_\pm(\kappa)$, with a variational formula for this number; see Section~\ref{sec:open}.) For $t=cr^3$`
3. Section 1.2, last two sentences.
   - Old: `Still open is the exact rate function for $t\asymp r$ (Problem~\ref{prob:rate}). The limits for fixed $c$ at $t=cr^3$ are not determined in this paper; they have been found since \cite{N078} (see the note after Problem~\ref{prob:macro}).`
   - New: `The limits for fixed $\kappa$ at $t=\kappa r$ and for fixed $c$ at $t=cr^3$ are not determined in this paper; they have been found since \cite{N078} (see the notes after Problems~\ref{prob:rate} and~\ref{prob:macro}).`
4. Section 7 (open problems), first paragraph.
   - Old: `Problem~\ref{prob:macro} has been answered in \cite{N078}; see the note after it. Problem~\ref{prob:rate} remains open.`
   - New: `Problems~\ref{prob:rate} and~\ref{prob:macro} have been answered in \cite{N078}; see the notes after them.`
5. Section 7, dated note after the problem "The rate function at speed $r^2$".
   - Old: `one expects a variational formula interpolating between the two regimes.
\end{problem}`
   - New: `one expects a variational formula interpolating between the two regimes.
\end{problem}

\emph{Note added in version 2.4 (December 2026).} The limits exist for every $\kappa>0$ \cite{N078}. For real $s$ let
\[
p(s)=\lim_{L\to\infty}L^{-2}\log\E\exp\Bigl(s\int_{[0,L]^2}\bigl(\log|F(z)|-\tfrac12|z|^2+\tfrac\gamma2\bigr)\dd m(z)\Bigr)\in[0,\infty].
\]
Here $\gamma$ is Euler's constant. This limit exists; it is finite for $s\ge-\frac2\pi$ and infinite for $s<-\frac2\pi$. Then
\[
\lim_{r\to\infty}r^{-2}\log\Prob\{\pm r\,\nbar(r,h)>\kappa r\}=-J(\pm\kappa),\qquad J(x)=\max_{-4/A_-\le\theta\le4/A_+}\Bigl(\theta x-\int_\C p\Bigl(\frac{\theta\,\Delta h}{2\pi}\Bigr)\dd m\Bigr).
\]
So the variational formula is the Legendre transform of a function that depends on $h$ only through the distribution of $\Delta h$. The function $J$ is convex and continuously differentiable. If $h\in C^4$ and all maximum points of $\mp\Delta h$ are non-degenerate, then $J(\pm\kappa)$ is a linear function of $\kappa$ for large $\kappa$. The behaviour as $\kappa\to0$ and as $\kappa\to\infty$ is the one described above. No closed formula for $p$ is known; $p(s)-\frac1\pi(\tau\log\tau-\tau+1)$, where $\tau=1+\frac{\pi s}2$, is between $0$ and $0.084$ for $-\frac2\pi\le s\le0$. The main steps of the proof are given in \cite{N078}.`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 0fb14e759d0d5e647af768bb6b45c33f, `main.pdf` 751694fa7fa371c59d0bb3ae9769df45. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.5 (05:51 PT, 22 December 2026): missing credit for t = cr³; the paper stays FINAL

Reason: finding 1 of `paper/gef-linear-statistics/AUDIT_paper_1.md`; order of the coordinator of 22 December 2026. For smooth h the bound P{|n̄(r,h)| > cr²} ≤ e^(−c′r⁴) has a published proof: A. Drewitz, B. Liu, G. Marinescu, J. Inst. Math. Jussieu 24 (2025), 1197–1262, Theorem 1.2 and Example 3.5 (arXiv numbering); for compact manifolds B. Shiffman, S. Zelditch, S. Zrebiec, Indiana Univ. Math. J. 57 (2008), 1977–1997, Theorem 1.5. Both statements were compared with the texts.

1. Version line on the first page.
   - Old: `\date{Version 2.4, 22 December 2026}`
   - New: `\date{Version 2.5, 22 December 2026}`
2. Section 1.3, paragraph "An Offord-type estimate", last sentence.
   - Old: `for $t\gtrsim r^3$, results on the number of zeros in a disc also give bounds (Remarks~\ref{rem:krishnapur} and~\ref{rem:huge-lit}).`
   - New: `for $t\gtrsim r^3$ there are also a bound for Gaussian holomorphic sections, which is quoted in the next paragraph, and bounds that follow from results on the number of zeros in a disc (Remarks~\ref{rem:krishnapur} and~\ref{rem:huge-lit}).`
3. Section 1.3, paragraph "Conditional deviation inequalities".
   - Old: `for the probabilities in Theorem~\ref{thm:huge}(b). They also prove \cite[Theorem~6]{GN19}`
   - New: `for the probabilities in Theorem~\ref{thm:huge}(b). A bound $\Prob\{|\nbar(r,h)|\ge cr^2\}\le e^{-c'r^4}$ with an unspecified constant $c'=c'(c,h)$ has a published proof for smooth $h$: it follows from a theorem of Drewitz, Liu and Marinescu on Gaussian holomorphic sections \cite[Theorem~1.2 and Example~3.5]{DLM25}. For compact manifolds the corresponding bound is due to Shiffman, Zelditch and Zrebiec \cite[Theorem~1.5]{SZZ08}. Ghosh and Nishry also prove \cite[Theorem~6]{GN19}`
4. Section 1.3, paragraph "What is new", two sentences.
   - Old: `other than Sodin's estimate and the bound of \cite[\S8.5]{GN19} above (for $t\gtrsim r^3$ see the next paragraph); both are upper bounds for the probabilities, and the latter is weaker than Corollary~\ref{cor:sharp} for $t\ll r^3$.`
   - New: `other than Sodin's estimate, the bound of \cite[\S8.5]{GN19} and, for $t=cr^3$, the bound of \cite{DLM25} above (for $t\gtrsim r^3$ see also the next paragraph); all of them are upper bounds for the probabilities, and the second one is weaker than Corollary~\ref{cor:sharp} for $t\ll r^3$.`
   - Old: `for smooth $h$ an upper bound of this order for the probabilities follows from the bound stated in \cite[\S8.5]{GN19};`
   - New: `for smooth $h$ an upper bound of this order for the probabilities is contained in \cite[Theorem~1.2]{DLM25} and follows from the bound stated in \cite[\S8.5]{GN19};`
5. End of Section 1.3, dated note.
   - New: `\emph{Note added in version 2.5 (22 December 2026).} The results of \cite{DLM25} and \cite{SZZ08} were not cited in the earlier versions, and the sentences above on the known estimates for $t=cr^3$ have been corrected. No theorem and no proof of this paper is affected.`
6. References, two new entries.
   - New: `\bibitem[DLM25]{DLM25} A. Drewitz, B. Liu and G. Marinescu, \emph{Gaussian holomorphic sections on noncompact complex manifolds}, J. Inst. Math. Jussieu \textbf{24} (2025), no.~4, 1197--1262; arXiv:2302.08426 (the numbers of the theorem and of the example are those of the arXiv version).`
   - New: `\bibitem[SZZ08]{SZZ08} B. Shiffman, S. Zelditch and S. Zrebiec, \emph{Overcrowding and hole probabilities for random zeros on complex manifolds}, Indiana Univ. Math. J. \textbf{57} (2008), no.~5, 1977--1997; arXiv:0805.2598.`

No theorem, proof or number of a statement changed; the acknowledgment is unchanged.

md5: `main.tex` 503715fe6160d3c00ec99eb74f96f3cf, `main.pdf` 2e17e04a981cbd08245d21c4b0bbdd69. 25 pages. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 2.6 (21:22 PT, 22 December 2026): a paper is cited in place of a problem sheet

1. version line.
   - Old: `\date{Version 2.5, 22 December 2026}`
   - New: `\date{Version 2.6, 22 December 2026}`
2. Section 1.2.
   - Old: `they have been found since \cite{N078} (see the notes after Problems~\ref{prob:rate} and~\ref{prob:macro}).`
   - New: `they have been found since \cite{Iva26b} (see the notes after Problems~\ref{prob:rate} and~\ref{prob:macro}).`
3. Section 7, first paragraph.
   - Old: `Problems~\ref{prob:rate} and~\ref{prob:macro} have been answered in \cite{N078}; see the notes after them.`
   - New: `Problems~\ref{prob:rate} and~\ref{prob:macro} have been answered in \cite{Iva26b}, by Theorems~2 and~5 there; see the notes after them.`
4. note after Problem 7.1.
   - Old: `The limits exist for every $\kappa>0$ \cite{N078}.`
   - New: `The limits exist for every $\kappa>0$ \cite[Theorem~2]{Iva26b}.`
5. note after Problem 7.1.
   - Old: `then $J(\pm\kappa)$ is a linear function of $\kappa$ for large $\kappa$.`
   - New: `then $J(\pm\kappa)$ is a linear function of $\kappa$ for large $\kappa$; the exact condition is given in \cite[Theorem~3]{Iva26b}.`
6. note after Problem 7.1.
   - Old: `The main steps of the proof are given in \cite{N078}.`
   - New: `The proof, the case of bounded functions $h$, and one formula for all $t$ are in \cite{Iva26b}.`
7. note after Problem 7.3.
   - Old: `The limits exist \cite{N078}. Let $h\not\equiv0$`
   - New: `The limits exist \cite[Theorem~5]{Iva26b}. Let $h\not\equiv0$`
8. Section 1.2.
   - Old: `The proofs in Section~\ref{sec:huge} do not use it either.`
   - New: `The proofs in Section~\ref{sec:huge} do not use it either. The sharp constant $4/A_\pm$ can also be proved without the interpolation theorem \cite{Iva26b}.`
9. bibliography, the entry on the problem sheet is removed.
   - Old: `\bibitem[N078]{N078}
Curated by Paata Ivanisvili, \emph{Large and huge deviations for smooth linear statistics ($t\gtrsim r$)}, problem sheet N078 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
   - New: `(nothing)`
10. bibliography, new entry before [KR60].
   - Old: `\bibitem[KR60]{KR60}`
   - New: `\bibitem[Iva26b]{Iva26b}
Curated by Paata Ivanisvili, \emph{Rate functions for smooth linear statistics of zeros of the Gaussian entire function}, preprint (2026).

\bibitem[KR60]{KR60}`

No theorem, proof or number of a statement changed.

md5: `main.tex` d34f7f9852d7f28fe50f51147607c7ac, `main.pdf` 5c66a12a067da3b7aa48994cdba894d2. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. 25 pages.
