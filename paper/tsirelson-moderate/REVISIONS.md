Curated by Paata Ivanisvili

# Revisions — paper/tsirelson-moderate

## Revision 1 (2026-12-07, after paper audits 1 and 2; both PASS WITH FIXES)

Every required fix of both audits is applied (merged where both address the same passage); no theorem, proof or constant changed. 15 pp.

| Fix | Location | New text (summary) |
|---|---|---|
| Audit 1 C2 = Audit 2 C1 | §1.1 | "We quote the passage from pages 8–9 of the arXiv version of [NS10]" |
| Audit 1 C1 = Audit 2 C2 | §1.3 | "It has been used by Rivera and Vanneuville [RV19] to compare nodal sets of Gaussian fields with nodal sets of fields with independent parts; the earlier quasi-independence estimate of Beffara and Gayet [BG17], for the signs of a Gaussian field at finitely many points, was obtained by a total-variation bound instead." |
| Audit 1 P1 | Abstract, last sentence | "All constants are effective, but the error bound is informative only for λ astronomically close to 0." |
| Audit 1 P1 = Audit 2 P1 | §1.2 | "The constants λ₀, r₁ and C are explicit (Section 5); C is very large and λ₀ is small (Remark 8.1)." |
| Audit 2 P2 | Remark 8.1, first sentence | "All constants in the proof are explicit; the constant C is very large and λ₀ is small." |
| Audit 1 M1 = Audit 2 P3 | Remark 8.1 | "… certifies a relative error of at most 3% in Theorem 1 for \|λ\| ≤ 7·10⁻²⁵ (and all r ≥ 38), but not for \|λ\| ≥ 7.1·10⁻²⁵." (the earlier 5.6·10⁻²⁵ was a grid point, and "only" was false) |
| Audit 1 M1, C1 | `STATUS.md` | the 3% threshold, the [BG17] credit, md5 values and the audit record updated |

Build: three pdflatex passes, no warnings, no undefined references, no over- or underfull boxes; auxiliary files removed.
`main.tex` md5 94f51e1b4918b052832beadaa7f03975; `main.pdf` md5 c94f4001f50685b806638e0fef3f5413.

## Version 1.1 (00:21 PT, 22 December 2026): one status sentence

Reason: the sentence called an answered problem open; see `catalog/recheck/paper_credit_updates_C.md`.

1. Section 1.3, last sentence of the paragraph on the companion paper.
   - Old: `Problems~7.1 and~7.3 of \cite{Iva26} (the rate function for fixed $\kappa$, and macroscopic and larger deviations) remain open.`
   - New: `Problem~7.1 of \cite{Iva26} (the rate function for fixed $\kappa$) remains open. Its Problem~7.3 (macroscopic deviations, $t=cr^3$) has been answered since: the limits $\lim_{r\to\infty}r^{-4}\log\Prob\{\pm r\,\nbar(r,h)>cr^3\}$ exist for fixed $c>0$ (unless the probabilities are zero) and are given by a variational problem \cite{N078}. For $t/r^3\to\infty$ see \cite[Section~6]{Iva26}.`
2. Acknowledgment.
   - Old: the earlier acknowledgment line
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`
3. Reference [N078]. Inserted: `\bibitem[N078]{N078} Curated by Paata Ivanisvili, \emph{Large and huge deviations for smooth linear statistics ($t\gtrsim r$)}, problem sheet N078 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
4. Version line "Version 1.1, 22 December 2026" on the first page.

md5: `main.tex` 994bba9535433371382395c82f38ffde, `main.pdf` c84fd657bdbd07a2a9dd055de23ba6ed. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (04:17 PT, 22 December 2026): the rate function at t = κr; the paper stays FINAL

Reason: sheet N078, fourth pass, `targets/gef-linear-statistics-critical/AUDIT.md` (22 December 2026): the question on the rate function at speed r² (Problem 7.1 of the companion paper `gef-deviations`) is solved.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Section 1.3, sentences on Problems 7.1 and 7.3 of the companion paper.
   - Old: `Problem~7.1 of \cite{Iva26} (the rate function for fixed $\kappa$) remains open. Its Problem~7.3 (macroscopic deviations, $t=cr^3$) has been answered since: the limits $\lim_{r\to\infty}r^{-4}\log\Prob\{\pm r\,\nbar(r,h)>cr^3\}$ exist for fixed $c>0$ (unless the probabilities are zero) and are given by a variational problem \cite{N078}.`
   - New: `Problems~7.1 and~7.3 of \cite{Iva26} have been answered since \cite{N078}. The first one asks for the rate function for fixed $\kappa$: the limits $\lim_{r\to\infty}r^{-2}\log\Prob\{\pm r\,\nbar(r,h)>\kappa r\}$ exist for every $\kappa>0$ and are given by a Legendre transform (see the note in Section~\ref{sec:open}). The second one is about macroscopic deviations, $t=cr^3$: the limits $\lim_{r\to\infty}r^{-4}\log\Prob\{\pm r\,\nbar(r,h)>cr^3\}$ exist for fixed $c>0$ (unless the probabilities are zero) and are given by a variational problem.`
3. Section 9 (open questions), dated note after the question "The rate function at speed $r^2$".
   - Old: `describe the constants as $\kappa\to0$ and as $\kappa\to\infty$.
\end{question}`
   - New: `describe the constants as $\kappa\to0$ and as $\kappa\to\infty$.
\end{question}

\emph{Note added in version~1.2 (December 2026).} The limits exist for every $\kappa>0$ \cite{N078}. For real $s$ let
\[
p(s)=\lim_{L\to\infty}L^{-2}\log\E\exp\Bigl(s\int_{[0,L]^2}\bigl(\log|\Fh|+\tfrac\gamma2\bigr)\dd m\Bigr);
\]
this is finite for $s\ge-\frac2\pi$ and infinite for $s<-\frac2\pi$. Then the limits in the question are $-J(\pm\kappa\sigma\|\Delta h\|_{L^2})$, where $J(x)$ is the maximum of $\theta x-\int_\C p(\theta\Delta h/2\pi)\dd m$ over $-4/A_-\le\theta\le4/A_+$. No closed formula for $p$ is known.`
4. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 209adc47f77a192e6d3c2763738bcfcd, `main.pdf` 4ea27ebeadd226e74e1ea1e223c8cc65. Build: pdfTeX (TeX Live), three runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (21:22 PT, 22 December 2026): a paper is cited in place of a problem sheet

1. version line.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 1.3, 22 December 2026}`
2. Section 1.3.
   - Old: `Problems~7.1 and~7.3 of \cite{Iva26} have been answered since \cite{N078}.`
   - New: `Problems~7.1 and~7.3 of \cite{Iva26} have been answered since \cite{Iva26b}.`
3. note after Question 9.3.
   - Old: `The limits exist for every $\kappa>0$ \cite{N078}. For real $s$ let`
   - New: `The limits exist for every $\kappa>0$ \cite[Theorem~2]{Iva26b}. For real $s$ let`
4. bibliography, the entry on the problem sheet is removed.
   - Old: `\bibitem[N078]{N078}
Curated by Paata Ivanisvili, \emph{Large and huge deviations for smooth linear statistics ($t\gtrsim r$)}, problem sheet N078 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.`
   - New: `(nothing)`
5. bibliography, new entry before [Ka86].
   - Old: `\bibitem[Ka86]{Ka86}`
   - New: `\bibitem[Iva26b]{Iva26b}
Curated by Paata Ivanisvili, \emph{Rate functions for smooth linear statistics of zeros of the Gaussian entire function}, preprint (2026).

\bibitem[Ka86]{Ka86}`

No theorem, proof or number of a statement changed.

md5: `main.tex` 37e0f3dfa44d8a3c697c730a03fdc84e, `main.pdf` a149e3e524f413003827ded38a71d4ae. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. 16 pages.
