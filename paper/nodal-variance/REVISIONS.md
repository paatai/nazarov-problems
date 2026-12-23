# Revisions after the two paper audits

Both audits (`AUDIT_paper_1.md`, `AUDIT_paper_2.md`) returned PASS WITH MINOR REVISIONS. Below, "A1 k" and "A2 k" refer to item k of the respective audit. All changes concern wording, citations, notation or the evidence section. No proof changed mathematically.

## Required changes

1. **"Termwise arguments stop at 7/2" (A1 1, A2 1).**
   - Section 1.4. The audited text read: "Hence any argument that bounds the pivotal kernel termwise stops at the exponent 7/2, on the sphere as in the plane." It now reads: since s_n ≤ 1/4, the majorant V(n) is itself at least c n^{7/2}, so the chain of estimates used here, like the planar majorant of [BMM25], cannot give an exponent below 7/2 (Remark 8.1). "We expect the same for every bound that discards the signs of the kernel J(ξ)J(η)K(p(ξ),p(η)) of Theorem 4.1, but we have not proved this."
   - Remark 8.1. "every argument that bounds |J(ξ)J(η)K| termwise is limited to the exponent 7/2" became "the chain of estimates in Section 5 cannot give an exponent below 7/2". A new sentence was added: "This concerns the majorants only: a lower bound of order n^{7/2} for the first quantity in the chain, ∫₀¹∬|J(ξ)J(η)K| γ_t, would require a lower bound for the density of pairs of pivotal critical points."

2. **BMM25/BMM24 sentence (A1 2, A2 2).** The second paragraph of Section 1.4 now reads:
   > For stationary fields on R^d more is known. [...] For fields with integrable correlations, Var N(R) = σ²R^d + o(R^d) with an explicit constant σ² ≥ 0 [BMM25, Theorem 3]; its positivity is known only for a restricted class of fields. Under polynomial decay of correlations with an exponent greater than 9d (more precisely, of the kernel of a moving-average representation of the field; the Bargmann–Fock field is an example), a central limit theorem with volume-order normalization holds [BMM24].

   I re-checked both hypotheses in the sources. BMM25 Theorem 3 assumes K ∈ L¹. BMM24 assumes decay exponent β > 9d.

3. **Abstract vs. Section 1.1 (A1 3).** The abstract now says: "Let N(f_n) be the number of nodal lines (connected components of the zero set) of [...] f_n of degree n; the number of nodal domains is N(f_n)+1." This matches Section 1.1.

4. **NS20 quotation (A1 4, A2 3).** The lead-in now reads: "We quote an excerpt (its third to sixth sentences, arXiv version), with displayed formulas set inline and citation labels adapted:". The quoted words themselves are unchanged and verbatim.

5. **Numerical slips (A1 5–6, A2 4).**
   - Plane-wave minimum on [1,5]: 2.665·10⁻⁶ → 2.643·10⁻⁶. The text now adds "attained at ρ = 1"; s_∞(1) = 2.6425138·10⁻⁶.
   - Table: V(5)/5^{7/2} = 1.071 → 1.070 (computed value 1.07042).
   - V(7)/7⁴ = 0.264 → 0.263 (computed value 0.263455).
   - The same grid artefact was corrected in two more places:
     - Large n: "about 2.645·10⁻⁶" → "tends to s_∞(1) ≈ 2.643·10⁻⁶ as n → ∞".
     - n = 3: 8.11·10⁻⁷ → 8.10·10⁻⁷. The refined minimum is 8.1035·10⁻⁷ at ρ = 1; 8.11 was the value on a 300-point grid.
   - The text now says where these minima are attained: at ρ = 1 on [0.0441, 3] and at ρ = 3 on [3, πν/2]. The latter minimum is given for n = 3, 10 and large n.
   - "min s_n/(c₁ρ¹⁰) ≈ 17.5 on (0, ρ₁]" → "on [10⁻⁴, ρ₁]", the range actually computed.

6. **Provenance of the numerics (A1 7).** Section 8 now names every script. The scripts and their outputs are in `code/`, and the opening of Section 8 says so.
   - New scripts written for this revision, replacing the scratch files that existed only in /tmp:
     - `nondeg_checks.py` → `nondeg_checks_output.txt`. Contents: the (ND_n) minima for n = 3,…,30, 40, 60, 100, 200, 400, 800, computed in arithmetic of at least 40 digits with refined minima. Also the Section 6 constant checks (2.72, 17.5, 5.0) and the plane-wave minima.
     - `v_quadrature.py` → `v_quadrature_output.txt`. Contents: V(n) for the table and the values of V(n)/n⁴. It imports `nondeg_checks.py`.
     - `mc_domains.py` → `mc_domains_output.txt`. Contents: the independent Monte Carlo runs at n = 20, 40, 80 with seeds 11, 12, 13.
     - All three were re-run and reproduce their outputs exactly.
   - Copied from the project record (`targets/nodal-variance/code_A/`):
     - The earlier V(n) implementation: `legendre_tools.py`, `nondeg_mp.py` with `nondeg_mp_output.txt`, and `v_small.py` with `v_small_output.txt`.
     - The script that produced the Monte Carlo table: `mc_variance.py` with `mc_run.log`.
     - The only edit to these copies: the docstring of `nondeg_mp.py` now says "condition (ND_n)" instead of an internal lemma label.
     - New file `mc_run_commands.txt` lists the exact command, including the seed, for each line of `mc_run.log`.
     - Re-running `nondeg_mp.py`, `v_small.py` and three rows of `mc_variance.py` (n = 10, n = 40 on the 20n×40n grid, and n = 160) reproduced the archived outputs exactly.
   - Wording changes in Section 8:
     - The claim "an independent computation reproduced the values for n = 3, 10, 20" is replaced. The paper now says that the earlier, independently written implementation (`nondeg_mp.py`, `v_small.py`) agrees with `v_quadrature.py` to a relative accuracy of 10⁻⁴. The actual agreement is better than 5·10⁻⁵ at every common n.
     - "An independent implementation on the same grid size" is replaced by a sentence naming `mc_domains.py`, "written independently of `mc_variance.py`".
     - The (ND_n) paragraph now describes `nondeg_checks.py`. The audited text described the earlier 80-digit, 300-point scan.

7. **Cov notation and hyperref warning (A1 8–9, A2 5).**
   - Section 2 now fixes the convention: Cov U := E[UUᵀ] is the covariance matrix and Cov(U,V) := E[UVᵀ] the cross-covariance matrix.
   - Several matrices were previously written as Cov(·,·) of several vectors. Each is now described as "the covariance matrix of" the stacked vector:
     - Σ_t in Proposition 5.2, which clashed with B = Cov(U_X(p), U_X(q)) in (2.1);
     - G₄ in Lemma 6.1(b);
     - D₄(n) in Lemma 6.3(c).
   - The same wording is used in the proof of (F2), "(a,b) has covariance matrix σ_n² I₂", and in the proof of Lemma 6.1(b).
   - The title of Section 3 uses `\texorpdfstring{$N$}{N}`, so the two hyperref warnings are gone.

## Optional audit suggestions also applied

- Remark 3.7 (A1 10). J ∈ {−2, 0, 2} is now justified as follows. Each surgery is a band move compatible with the co-orientation given by the sign of f, so it merges two curves or splits one.
- Section 1.4 (A2, optional). "stays between 0.11 and 0.14" → "lies roughly between 0.11 and 0.14".
- Lemma 6.6 (A2, optional). Added "(a range that is non-empty only for n ≥ 25)".
- GMPPS25 Corollary 2.19 (A2, optional).
  - It is now cited both in Section 1.3 and before Proposition 4.3.
  - Section 1.3 now says that the vanishing of the first two chaos components is known, and that the higher odd components vanish because N is even.

## Other edits

- The former Remark 8.2 (Lower bound) was merged into the end of the first paragraph of Section 1.4: "We do not improve the lower bound Var N(f_n) ≥ n^σ of [NS20], in which σ > 0 is not quantified; by Proposition 4.3, the lowest Wiener chaos that can contribute to Var N is the fourth." Its speculative last sentence, about the off-diagonal part of (4.1) not cancelling the diagonal part as t → 1, was dropped.
- The Monte Carlo table was transposed. Its rows are now n, M, mean number of domains/n², Var N, standard error of Var N, and Var N/n². The numbers are unchanged; each matches `mc_run.log` after rounding.
- Several short rewordings keep the note at 12 pages:
  - the sentence after Theorem 1.1, where the list of tested n now appears only in Section 8;
  - the Legendre-factor sentence in Section 1.3;
  - the constant-factor sentence in Section 2;
  - (F5);
  - Step 1 of Lemma 3.6;
  - the continuity step in Theorem 4.1;
  - Remark 4.2, where the classical identity is now inline;
  - the statement of Lemma 6.7.

## Compilation

`latexmk -pdf main.tex` produces a 12-page `main.pdf`. The final log has no errors and no warnings: no undefined references or citations, no overfull or underfull boxes, and no hyperref warnings. The PDF creator and producer fields are blank. `latexmk -c` was run afterwards. No git write command was used.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (02:58 PT, 22 December 2026): better bounds for the variance are known; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT; part (3); commit 3d228e3a (N096, N225, N088); `targets/nodal-variance-lower/AUDIT.md`, `targets/nodal-variance-cubic/`, `targets/nodal-small-components-clt/AUDIT.md`, `targets/level-count-clt/AUDIT.md`; sheets N096, N088, N225.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Abstract, after the sentence on the earlier bound.
   - Old: `the conjectured order of growth is $n^2$. The proof adapts`
   - New: `the conjectured order of growth is $n^2$. (Since then the bounds $cn\le\Var N(f_n)\le Cn^3$ have been proved; see the note at the end of the introduction.) The proof adapts`
3. End of the introduction, dated note.
   - Old: `a central limit theorem with volume-order normalization holds \cite{BMM24}.`
   - New: `a central limit theorem with volume-order normalization holds \cite{BMM24}.

\emph{Note added in version~1.1 (December 2026).} Theorem~\ref{thm:main} is no longer the best bound. There are absolute constants $c,C>0$ with
\[
c\,n\le\Var N(f_n)\le C\,n^3
\]
for all large $n$ \cite{N096}. The upper bound is not obtained from the identity of Theorem~\ref{thm:identity}: the components are sorted by their diameter, and the number of components of each size is expanded in Wiener chaoses. The order of growth of $\Var N(f_n)$ is still open. Let $\rho>2j$ be fixed, where $j=2.404\ldots$ is the first positive zero of $J_0$. The number of components of diameter at most $\rho/n$ has the variance $\beta_\rho n^2\log n+O(n^2)$ with a constant $\beta_\rho\ge0$; that $\beta_\rho>0$ is not proved \cite{N088}. For the random plane wave $F$ with covariance $J_0(|x-y|)$ let $\nu(\ell)$ be the mean number of components of $\{F=\ell\}$ per unit area. The variance of their number in the disc of radius $R$ is $(\frac83\ell^2\nu'(\ell)^2+o(1))R^3$ for $\ell\ne0$, and $o(R^3)$ for $\ell=0$ \cite{N225}.`
4. Bibliography, three new entries.
   - Old: `\bibitem[NS09]{NS09}`
   - New: `\bibitem[N088]{N088} Curated by Paata Ivanisvili, \emph{Variance $\sim bn^2$ and Gaussian fluctuations of $N(f_n)$ (Bogomolny--Schmit)}, problem sheet N088 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N096]{N096} Curated by Paata Ivanisvili, \emph{Order of growth of $\operatorname{Var}N(f_n)$ (Bogomolny--Schmit: $n^{2\pm\epsilon}$)}, problem sheet N096 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[N225]{N225} Curated by Paata Ivanisvili, \emph{Large components and component-count variance for random nodal sets (Sodin's lecture notes)}, problem sheet N225 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NS09]{NS09}`
5. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` bebd962b747e781df1e52e75c535dc34, `main.pdf` 0b348b955ac5de83936ed05eb2bc451a. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (03:01 PT, 22 December 2026): the bound for the variance is now C n^{5/2}; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT, part (3); record of N096, N225, N088, N094 of 02:59 PT; `targets/nodal-variance-cubic/AUDIT.md`; sheets N096 and N225.

1. Version line on the first page.
   - Old: `\date{Version 1.1, 22 December 2026}`
   - New: `\date{Version 1.2, 22 December 2026}`
2. Abstract, sentence in brackets.
   - Old: `(Since then the bounds $cn\le\Var N(f_n)\le Cn^3$ have been proved;`
   - New: `(Since then the bounds $cn\le\Var N(f_n)\le Cn^{5/2}$ have been proved;`
3. Section 1.4, sentence on what is needed to go further.
   - Old: `To go further one has to exploit cancellations in this kernel, i.e.\ decorrelation of pivotal events.`
   - New: `To go further in this way one has to exploit cancellations in this kernel, i.e.\ decorrelation of pivotal events; for a different way see the note at the end of this introduction.`
4. End of the introduction, dated note, first part.
   - Old: `\emph{Note added in version~1.1 (December 2026).} Theorem~\ref{thm:main} is no longer the best bound. There are absolute constants $c,C>0$ with
\[
c\,n\le\Var N(f_n)\le C\,n^3
\]`
   - New: `\emph{Note added in versions~1.1 and~1.2 (December 2026).} Theorem~\ref{thm:main} is no longer the best bound. There are absolute constants $c,C>0$ with
\[
c\,n\le\Var N(f_n)\le C\,n^{5/2}
\]`
5. End of the introduction, dated note, last sentence.
   - Old: `is $(\frac83\ell^2\nu'(\ell)^2+o(1))R^3$ for $\ell\ne0$, and $o(R^3)$ for $\ell=0$ \cite{N225}.`
   - New: `is $(\frac83\ell^2\nu'(\ell)^2+o(1))R^3$ for $\ell\ne0$; for $\ell=0$ it lies between $c\,R$ and $C\,R^{5/2}$ for large $R$ \cite{N225}.`
6. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 3bb24b490b36561b43647940294417b3, `main.pdf` 27b683b71d45cf709f4c99bcfcda3ed3. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.3 (03:05 PT, 22 December 2026): two more facts recorded today; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:46 PT, part (3); sheet N088 (proposition of 03:02 PT) and sheet N225 (Theorem B); `targets/nodal-small-components-clt/AUDIT.md`, `targets/nodal-variance-lower/AUDIT.md`, part F.

1. Version line on the first page.
   - Old: `\date{Version 1.2, 22 December 2026}`
   - New: `\date{Version 1.3, 22 December 2026}`
2. Section 1.4, sentence on fields with integrable correlations.
   - Old: `with an explicit constant $\sigma^2\ge0$ \cite[Theorem~3]{BMM25}; its positivity is known only for a restricted class of fields.`
   - New: `with an explicit constant $\sigma^2\ge0$ \cite[Theorem~3]{BMM25}; its positivity was known only for a restricted class of fields when this paper was written, and is now proved for every field in that theorem \cite{N225}.`
3. End of the introduction, dated note, heading.
   - Old: `\emph{Note added in versions~1.1 and~1.2 (December 2026).}`
   - New: `\emph{Note added in versions~1.1--1.3 (December 2026).}`
4. End of the introduction, dated note, sentence on the components of bounded size.
   - Old: `has the variance $\beta_\rho n^2\log n+O(n^2)$ with a constant $\beta_\rho\ge0$; that $\beta_\rho>0$ is not proved \cite{N088}.`
   - New: `has the variance $\beta_\rho n^2\log n+O(n^2)$ with a constant $\beta_\rho\ge0$, which is positive at least for $\rho$ close to $2j$ \cite{N088}.`
5. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 4b78bd4559cfcafc077dfe28e0d2cab9, `main.pdf` 18c99ad46f09b9fbfda985a3cdfc29ee. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
