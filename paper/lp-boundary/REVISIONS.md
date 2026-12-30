Curated by Paata Ivanisvili

# Revisions after AUDIT_paper_1.md and AUDIT_paper_2.md

Paper: `main.tex` / `main.pdf`, "Asynchronous $\ell^p$-relaxation with boundary values: logarithm-free bounds in the linear regime and a
joint lower bound" (Curated by Paata Ivanisvili). Both audits returned PASS WITH MINOR REVISIONS, and every required change has been applied.
The changes are attributions, precision of wording, and source housekeeping. No statement, proof or number changed. Section 7 stays.

"Old" line numbers refer to `main.tex` before this revision (835 lines). "New" line numbers refer to the revised `main.tex` (829 lines).

## Audit 1: required changes

| # | Location (old → new) | Request | Exact change |
|---|---|---|---|
| R1 | l. 437 → l. 432 (introduction of Section 7) | The bound $4n^3D\lceil\log_2\frac1\epsilon\rceil$ and the removal of the logarithm in [GPZ, Theorem 1.3(b)] come from Theorem A plus the trace bound of Corollary 7.13, not from Theorem A alone. | `At $p=2$, Theorem~\ref{thm:A} gives` became `At $p=2$, Theorem~\ref{thm:A} combined with the trace bound $\Tr(\cG)\le n(1+2|E_I|)\le2n^2D$, which follows from Lemma~\ref{lem:green}(c), gives`. `Thus, at $p=2$, the logarithmic factor` became `Thus, by Corollary~\ref{cor:F3}, at $p=2$ the logarithmic factor`. The sentence on [GPZ, Section 1.4] from Audit 2 R2(b) was inserted between them (see below). For uniform notation, `4\|V\|^3D_G` became `4N^3D_G` and `\log(\|V\|/\epsilon)` became `\log(N/\epsilon)` (twice); $N=\|V\|$ is defined in §1.1. |
| R2 | l. 48 → l. 47 (abstract) | The second bound in the Section 7 sentence is not proved by the energy method. | `uniformly in the boundary, and that $\E\tau_2(\epsilon)\le4n^3D\LK$,` became `uniformly in the boundary; there we also deduce from the $p=2$ bound and a trace estimate for $\cG$ that $\E\tau_2(\epsilon)\le4n^3D\LK$,`. |

## Audit 1: optional suggestions (all applied)

| # | Location (old → new) | Exact change |
|---|---|---|
| O1 | l. 699 → l. 694 (§7.6) | `for $m=8,16,32,64$, far below the bound of Theorem~\ref{thm:T4} on this graph.` became `for $m=8,16,32,64$: the times are of order $m^2$, well below the order $m^3\log m$ of the bound of Theorem~\ref{thm:T4} on this graph.` Check: $n=m$, $D=m-1$ and $\theta_3=0$, so the bound has order $m^3(1+\log m)$. |
| O2 | l. 65 → l. 63 (§1.1) | `converges to $h$ almost surely~\cite[Fact~1.1]{GPZ}.` became `converges to $h$ almost surely, by~\cite[Fact~1.1]{GPZ} for $1<p<\infty$ and by~\cite[(10)]{ANP} for the $p=\infty$ dynamics; these facts and~\cite[Fact~1.6]{ANP} are stated for connected graphs, and we apply them to each component of $G$ that meets $I$ (such a component contains a boundary vertex, and the updates that fall in it form an i.i.d.\ uniform sequence on its interior vertices).` Checked in the sources: GPZ Fact 1.1 is stated for $p\in(1,\infty)$ and connected graphs; ANP display (10) (p. 4) is the $p=\infty$ convergence on a connected graph with boundary. |
| O3 | l. 820–821 → l. 814–815 (entry [5]) | `version~2 (2026).` became `version~2 (2026), titled \emph{Sharp polynomial convergence rates for $\ell^p$-relaxation on graphs with boundary}.` The title was checked in the v2 source. |
| O4 | l. 166 → l. 163 (§1.5) | After `taken over the interior` the text now continues `, and records consequences of Theorem~\ref{thm:A} at $p=2$ in terms of interior parameters; no other section depends on it.` |
| O5 | — | Same as Audit 2 R4 (below). |

## Audit 2: required changes

| # | Location (old → new) | Request | Exact change |
|---|---|---|---|
| R1 | l. 104 → l. 102 (§1.2) | "At a fixed error threshold" is imprecise: the converse in [GPZ, Proposition 1.6] holds for every $\epsilon$. | `All lower bounds of~\cite{GPZ,ANP} for $p\ge2$ are at a fixed error threshold.` became `For $p\ge2$, the worst-case lower bounds of~\cite{ANP,GPZ} do not grow as $\epsilon\to0$: they are stated at a fixed threshold or, like the converse in~\cite[Proposition~1.6]{GPZ}, are bounded in $\epsilon$.` |
| R1 | l. 138 → l. 136 (§1.3) | Too broad (an $\epsilon$-dependent lower bound for random data is known for consensus). | `The previously known lower bounds for $p\ge2$ hold at a fixed threshold.` became `For worst-case data, the previously known lower bounds for $p\ge2$~\cite{ANP,GPZ} do not grow as $\epsilon\to0$.` |
| R2(a) | l. 106 → l. 104 (§1.2) | Complete the quotation of [GPZ, Section 1.4]. | `gives the logarithm-free bound $8N\|E\|\Diam(G)\LK$` became `gives the logarithm-free bounds $8N\|E\|\Diam(G)\LK\le4N^3D_G\LK$`. Checked in the GPZ v2 source (§1.4, "Background and history"): $\E[\tau_2^{\rm cons}(\epsilon)]\le8n\|E\|\Diam(G)\lceil\log_2(1/\epsilon)\rceil\le4n^3D\lceil\log_2(1/\epsilon)\rceil$, with $n=\|V\|$ and $D$ the average degree. |
| R2(b) | l. 437 → l. 432 (introduction of Section 7) | Present Corollary 7.13 as the boundary analogue of that display. | Inserted after the sentence ending `(Corollary~\ref{cor:F3}).`: `These are the analogues, with boundary values, of the bounds $8N\|E\|\Diam(G)\LK\le4N^3D_G\LK$ for consensus without boundary, which are displayed in~\cite[Section~1.4]{GPZ} as a consequence of~\cite[Theorem~2.1(b)]{EPP}.` |
| R3 | l. 48 → l. 47 (abstract) | Same as Audit 1 R2. | Same change as Audit 1 R2. |
| R4 | old l. 47, 49, 165, 167, 420, 700 | Delete the scaffolding comments and keep the text between them. | All six comment lines `% --- begin/end of … Section 7 … ---` were deleted. The text between them is kept. `grep '^% ---' main.tex` finds nothing, and Section 7 now starts at l. 416. |

## Audit 2: optional suggestions

Applied (each was checked against the sources):

- **O1**, l. 160 → l. 158 (§1.4). `because the dynamics coincide for all $p$ when interior degrees are at most $2$ (as noted in~\cite[p.~1]{GPZ})` became `because at a vertex of degree at most $2$ the update is the average for every $p$ (Lemma~\ref{lem:pmean}(d); cf.~\cite[p.~1]{GPZ})`. GPZ, p. 1, say only that the dynamics are linear in that case.
- **O3**, l. 509 → l. 504 (Lemma 7.6). `and assume` became `and assume (with the labels of~\cite[Lemma~3.8]{GPZ})`. GPZ Lemma 3.8 labels its conditions (a)–(d), and the paper's (c) and (d) are its (c) and (d).
- **O5**, l. 769 → l. 763 (caption of Table 3). `For the trees the maximum is attained at $k=0$.` became `For the tree instances simulated, the maximum is attained at $k=0$.`
- **O6.** `STATUS.md` was updated.

Not applied:

- **O2** ("which we reprove"). Audit 1 (§4) judges the current wording correct, and [GPZ, Proposition 1.6] is credited at the same place.
- **O4** (entry [6]). The companion paper has not been posted yet, so "preprint in preparation (2026)" is still accurate.

## Compilation and checksums

- `pdflatex` was run three times. The final pass has no warnings, no undefined or multiply defined references, and no overfull or underfull boxes.
- `pdftotext` shows no `??`, and every revised passage reads as intended.
- The PDF has **21 pages**, unchanged. Its metadata author is Paata Ivanisvili.
- `latexmk -c` then removed `main.aux`, `main.log` and `main.out`.
- md5 before the revision: `main.tex` 36eb89fcabc6f604c9bbb6d4b9141fb3, `main.pdf` a44aaaf24fa213d6f01f56e835d9409b.
- md5 after the revision: `main.tex` 470bfbdf84dfccf34cecf124b65e0665, `main.pdf` 1de3b325889a3697807cfada61e2babf.
- Writing rules: the author is unchanged. The prescribed acknowledgment line is unchanged (now l. 787) and is still the last line before the bibliography. A scan of `main.tex` and `code/` finds no other tool or company names. `code/` was not changed.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (01:34 PT, 22 December 2026): the conjecture and all open problems of the paper are answered; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026 (status sentences that recent results made outdated), item 2; `targets/p-harmonic-relaxation-2/AUDIT.md`; sheet N218.

1. Version line on the first page.
   - Old: `\date{}`
   - New: `\date{Version 1.1, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `The conjecture remains open for every $p>2$.`
   - New: `This paper does not prove the conjecture for any $p>2$ on general graphs; it has been proved since, for every $p>2$ (see the note in Section~\ref{sec:open}).`
3. Section 1.3, after Theorem D.
   - Old: `We do not know whether it holds for any $p>2$ in general (Problem~\ref{prob:ML}).`
   - New: `Whether it holds for $p>2$ in general (Problem~\ref{prob:ML}) was open when this paper was written; it has been proved since (see the note in Section~\ref{sec:open}).`
4. Section 1.3, last sentence.
   - Old: `We do not prove the conjecture of~\cite{ANP} for any $p>2$ on general graphs; it remains open.`
   - New: `We do not prove the conjecture of~\cite{ANP} for any $p>2$ on general graphs. It has been proved since~\cite{N218}.`
5. Section 5, after Corollary 5.2.
   - Old: `and a joint lower bound of order $n^{\beta_p}\log\frac1\epsilon$ is open (Problem~\ref{prob:joint}).`
   - New: `and this paper gives no joint lower bound of order $n^{\beta_p}\log\frac1\epsilon$ (Problem~\ref{prob:joint}); such a bound has been proved since (see the note in Section~\ref{sec:open}).`
6. Section 6, after Problem 6.1.
   - Old: `with $n$ interior vertices, every $\phi\colon B\to[0,1]$ and every $\delta\in(0,1]$?
\end{problem}`
   - New: `with $n$ interior vertices, every $\phi\colon B\to[0,1]$ and every $\delta\in(0,1]$?
\end{problem}

(Note added in version~1.1: yes; see the note in Section~\ref{sec:open}.)`
7. Section 7.6, last sentence.
   - Old: `We do not know whether the factor $1+\log D$ in Theorem~\ref{thm:T4} is needed.`
   - New: `The term $1+\log D$ in Theorem~\ref{thm:T4} is not needed; this has been proved since (see the note in Section~\ref{sec:open}).`
8. Section 9, beginning.
   - Old: `\section{Open problems}\label{sec:open}`
   - New: `\section{Open problems}\label{sec:open}

The four problems of this section were open when this paper was written. They have been answered since; see the note at the end of the section.`
9. Section 9, note after the last problem.
   - Old: `of~\cite[Theorem~1.2(a)]{GPZ} hold with $N=|V|$ replaced by the number $n$ of interior vertices?
\end{problem}`
   - New: `of~\cite[Theorem~1.2(a)]{GPZ} hold with $N=|V|$ replaced by the number $n$ of interior vertices?
\end{problem}

\medskip\noindent\emph{Note added in version~1.1 (December 2026).} Problem~\ref{prob:ML} and the four problems of this section have been answered~\cite{N218}. The constants $C_p,c_p>0$ depend only on $p$, and $D$ and $\theta_p$ are as in Section~\ref{sec:energy}.
\begin{enumerate}[topsep=2pt,itemsep=1pt]
\item[(1)] For every $p\ge2$, every graph with $n$ interior vertices, every $f_0\colon V\to[0,1]$ and every $\epsilon\in(0,\frac12]$,
\[
\E\tau_p(\epsilon)\le C_pn^3D^{\theta_p}\log\tfrac1\epsilon\le C_pn^{\beta_p}\log\tfrac1\epsilon .
\]
So the conjecture is true. The proof bounds the expected time in which the error is halved, and this bound gives $S^\pm(\delta)\le C_pn^{\beta_p}$ for all $\delta\in(0,1]$; so the answer to Problem~\ref{prob:ML} is yes.
\item[(2)] For every $p\ge2$ and every large $n$ there are a graph with $n$ interior vertices and one boundary vertex and a profile $f_0$ with $\E\tau_p(\epsilon)\ge c_pn^{\beta_p}\log\frac1\epsilon$ for all $\epsilon\in(0,1)$.
\item[(3)] At $p=2$ one can take $\Theta=n(t_B+\log n)$: for every graph and every $\epsilon\in(0,\frac12]$, $\E\tau_2(\epsilon)$ is at most $Cn(t_B\log\frac1\epsilon+\log n)$, with an absolute constant $C$, and at least $\frac14n(t_B+\log n)$ if $f_0=\1_I$.
\item[(4)] For $1<p<2$ the answer is yes: $\E\tau_p(\epsilon)\le C_pn^{\beta_p}\epsilon^{-(2-p)/(p-1)}$ for all $\epsilon\in(0,\frac12]$.
\end{enumerate}
Bounds in terms of the given graph for $p\ne2$ are still open.`
10. Bibliography, new entry.
   - Old: `\bibitem{Wil}`
   - New: `\bibitem{N218}
Curated by Paata Ivanisvili,
\emph{Convergence time to the $p$-harmonic extension with boundary},
problem sheet N218 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem{Wil}`
11. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 25c06182048f8d2f20ce0ee9391edf4c, `main.pdf` 258fceedae4c4dadf5d2ee47624d4974. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (02:59 PT, 22 December 2026): the first proof of the conjecture is due to Z. He; the paper stays FINAL

Reason: Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published on 21 December 2026 (preprint WRS-P011775, unrefereed), read completely by two readers of this project, no gap (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`). He proves the conjecture for p > 2 and the worst-case order for every 1 < p < ∞ about one day before the proof of this project. Version 1.1 cited only the sheet N218. Now He is cited first, then the independent proof in `paper/p-harmonic-relaxation-times`, which replaces the reference to the sheet.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `This paper does not prove the conjecture for any $p>2$ on general graphs; it has been proved since, for every $p>2$ (see the note in Section~\ref{sec:open}).`
   - New: `This paper does not prove the conjecture for any $p>2$ on general graphs; it has been proved since, for every $p>2$, by Zixuan He (December 2026; see the note in Section~\ref{sec:open}).`
3. Section 1.3, last sentence.
   - Old: `We do not prove the conjecture of~\cite{ANP} for any $p>2$ on general graphs. It has been proved since~\cite{N218}.`
   - New: `We do not prove the conjecture of~\cite{ANP} for any $p>2$ on general graphs. It has been proved since, first by Z.~He~\cite{He}; an independent proof by a different method is in~\cite{Ivb}.`
4. Section 9, note after the last problem, beginning.
   - Old: `\medskip\noindent\emph{Note added in version~1.1 (December 2026).} Problem~\ref{prob:ML} and the four problems of this section have been answered~\cite{N218}. The constants $C_p,c_p>0$ depend only on $p$, and $D$ and $\theta_p$ are as in Section~\ref{sec:energy}.`
   - New: `\medskip\noindent\emph{Note added in version~1.1 (December 2026; credits corrected in version~1.2).} Problem~\ref{prob:ML} and the four problems of this section have been answered. The conjecture for every $p>2$, a joint lower bound for every $p\ge2$ and the bound for $1<p<2$ in terms of $n$ were proved first by Z.~He~\cite{He} (version~1.0, first published on 21~December 2026, not refereed). An independent proof by a different method, found about one day later, is in~\cite{Ivb}; it also gives the factor $D^{\theta_p}$ in~(1), the answer to Problem~\ref{prob:ML} and the result~(3). The constants $C_p,c_p>0$ depend only on $p$, and $D$ and $\theta_p$ are as in Section~\ref{sec:energy}.`
5. the same note, item (1).
   - Old: `So the conjecture is true. The proof bounds the expected time in which the error is halved, and this bound gives $S^\pm(\delta)\le C_pn^{\beta_p}$ for all $\delta\in(0,1]$; so the answer to Problem~\ref{prob:ML} is yes.`
   - New: `For $p>2$ the bound with $n^{\beta_p}$ is the conjecture; it is contained in~\cite[(1)]{He}. For the bound with $D$ see~\cite[Theorem~1]{Ivb}. The proof in~\cite{Ivb} bounds the expected time in which the error is halved, and this bound gives $S^\pm(\delta)\le C_pn^{\beta_p}$ for all $\delta\in(0,1]$; so the answer to Problem~\ref{prob:ML} is yes.`
6. the same note, item (2).
   - Old: `and a profile $f_0$ with $\E\tau_p(\epsilon)\ge c_pn^{\beta_p}\log\frac1\epsilon$ for all $\epsilon\in(0,1)$.`
   - New: `and a profile $f_0$ with $\E\tau_p(\epsilon)\ge c_pn^{\beta_p}\log\frac1\epsilon$ for all $\epsilon\in(0,1)$ \cite[Theorem~3]{Ivb}; for $\epsilon\le\frac12$, and with two boundary vertices if $p>3$, this is in~\cite[Section~3]{He}.`
7. the same note, item (3).
   - Old: `and at least $\frac14n(t_B+\log n)$ if $f_0=\1_I$.`
   - New: `and at least $\frac14n(t_B+\log n)$ if $f_0=\1_I$ \cite[Theorem~4]{Ivb}.`
8. the same note, item (4).
   - Old: `for all $\epsilon\in(0,\frac12]$.
\end{enumerate}
Bounds in terms of the given graph for $p\ne2$ are still open.`
   - New: `for all $\epsilon\in(0,\frac12]$ \cite[(1)]{He}, \cite[Theorem~2]{Ivb}.
\end{enumerate}
For $p\ne2$, bounds of the right order in terms of simple parameters of the given graph are still open. For every $p>2$ a bound of the form $C\,|I|\,|E|\Diam(G)\log(N/\epsilon)$, as asked for in~\cite[Question~6.2]{GPZ}, is false; see~\cite[Section~4.3]{He}.`
9. Bibliography, new entry [6].
   - Old: `\bibitem{Iva}`
   - New: `\bibitem{He}
Z.~He,
\emph{Pinned $p$-mean relaxation on finite graphs},
preprint WRS-P011775, version~1.0, first published on 21~December 2026, \url{https://worldresearchstate.com/research/papers/WRS-P011775/v/1/}.

\bibitem{Iva}`
10. Bibliography, entry [N218] replaced by the paper.
   - Old: `\bibitem{N218}
Curated by Paata Ivanisvili,
\emph{Convergence time to the $p$-harmonic extension with boundary},
problem sheet N218 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
   - New: `\bibitem{Ivb}
Curated by Paata Ivanisvili,
\emph{Sharp bounds for asynchronous $\ell^p$-relaxation with boundary values: an independent proof and refinements},
preprint (December 2026).`

No theorem, proof or number of a statement changed. The references [6]–[8] of version 1.1 are now [7]–[9]. **The new sentences were not read by the paper auditors.**

md5: `main.tex` 77aa7385efa57c0fd7ce2f9cc1431353, `main.pdf` ae744c24cb6f6f875bc4cb3a84c4234f (22 pages, before 21). Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

**30 December 2026, 14:17 PT: two words.** In reference [7] the words `in preparation` are deleted: the cited paper `lp-consensus` is final (version 1.2, 22 December 2026). The version line on the first page is not changed. Old: `preprint in preparation (2026).` New: `preprint (2026).` No other change. `main.tex` md5 `c2f9f01f74cf39977e80fdd88578398a` (before: `77aa7385efa57c0fd7ce2f9cc1431353`), `main.pdf` md5 `e82336474fcf729fa7aec504ceed1703` (changes with every build), 22 pages as before.
