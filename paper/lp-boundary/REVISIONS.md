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
