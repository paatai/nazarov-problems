Curated by Paata Ivanisvili

# INTEGRATION — N233 (Nazarov's unsolved problem 5), answer: yes for every p < 1

29 December 2026, 18:50 PT. **Ready for use: N233 has passed both checks.** Hostile audits of route A and route B: VALID. Blind reconstruction of all claims B1–B5 (level 2): PROVED. A second blind reconstruction (level 1) is still running; paper audit: pending. Levels and details: `AUDIT.md`.

## (a) `problems.yaml`, entry N233: new fields

Unchanged: `id`, `slug`, `title`, `area`, `catalog_ids`, `source`, `source_short`, `year`, `literature_status: STILL OPEN`, `solution_citation: ''`, `openness_file`, `status_refs`.

```yaml
  our_status: 'verified (passed hostile audit and blind reconstruction) — solved: yes, for every p < 1. There is a function F > 0, which depends only on p, such that ∫_E|P|² ≥ F(μ(E))·∫|P|² for all trigonometric polynomials P with spectrum in A_n and all measurable sets E of positive measure, with probability tending to 1 as n → ∞, and (with another F) with probability at least 0.99 for every n; μ is the normalized measure on the circle. The set E may depend on A_n and on P, and there is no restriction on the number of terms of P. (For p < 1/2 the answer was known: Nazarov 1993.) The paper gives a quantitative form (paper audit pending): for every α ≥ 1 and every n, with probability at least 1 − n^(−α), one can take F(x) = exp(−exp(exp(C·x^(−C)))) with C = C(p, α); for sets of a fixed measure m and n ≥ exp(exp(C·m^(−C))) one can take the constant exp(−exp(C·m^(−C))). Only P(S ⊂ A_n) ≤ n^(−(1−p)|S|) is used. Method: (1) a union bound in which a set of frequencies is replaced by a small random part of it (fingerprints and containers): for weights φ that are fixed in advance, n^s at a time, ∫φ|f|² ≥ c·∫|f|² for all f with spectrum in A_n whose energy is spread over at least C·s frequencies; (2) a bound for the dimension of linear spaces of polynomials with spectrum in A_n that are almost zero on a set of measure ≥ m: for many orthonormal polynomials the set where they are small is determined by a small random part of the frequencies; (3) small shifts. The step from (2) to the inequality is deterministic and works for every finite set of frequencies with such a dimension bound. A second, independent proof of the dimension bound, which treats all functions with small Fourier coefficients at once, passed a hostile audit (no blind reconstruction). New as far as we can tell. Necessary: F(x) ≤ γ·x^(2ℓ−1) with ℓ = ⌈2/(1 − p)⌉ − 1, because A_n contains arithmetic progressions of length ℓ. The earlier partial results stay on the sheet; they give explicit constants, sharp exponents or rates for arcs and their dilates, for sets that do not depend on A_n, and for Bohr-type sets. Open: the true order of F (for a fixed measure m, is a power of m sufficient?). Paper: complete proof, draft, paper audit pending'
  papers:
  - random-spectra-zygmund
  - random-sparse-zygmund
  - sidon-spectra-uniform
  target: random-spectra-compactness
  progress: full
  result: solved
  short_title: 'Polynomials with random sparse spectrum (n^p frequencies up to n): the integral of |P|² over any set of positive measure controls the whole integral, uniformly in n, for every p < 1'
  keywords:
  - random sparse sets
  - uncertainty principle
  - Zygmund theorem
  - Turán lemma
  - Λ(p) sets
  - random Fourier spectra
  - dimension bounds
  - union bounds with random sampling
  - container method
  - arithmetic progressions
  - small-ball estimates
  - Laurent polynomials on tori
  recorded: '2026-12-29 HH:MM PT'
  recorded_commit: '(commit)'
```

If the coordinator wants to keep the old link to the first audit record: `targets/random-sparse-zygmund/AUDIT.md` is named on the sheet. When the level 1 reconstruction is finished, only `AUDIT.md`, the paragraph "State of the checks" of the sheet and STATUS.md of the paper have to be changed.

The sheet `problem.tex` in this folder already has the final status line ("verified (passed hostile audit and blind reconstruction) — solved: the answer is yes for every p < 1"). It starts from the merged version in `EX/merge/sidon-spectra-uniform/problems/N233-…` (Sections 1 and 2 are the same text with three additions; the corrected data of the paper `sidon-spectra-uniform`, 17 pages, final, are in the list of papers). So it replaces both the version in the repository and the merged version.

## (b) `catalog/openness/W001_unsolved_page.md`, block W001-Q5: one line at the end

- **Update 2026-12-29 (PT):** status in the literature unchanged (STILL OPEN; searches of 29 December 2026 by four readers: no work on this random model for p ≥ 1/2). The question is answered by this project: yes, for every p < 1, with one function F > 0 for all n, for all measurable E of positive measure (which may depend on A_n and P), with probability tending to 1 (`targets/random-spectra-compactness/AUDIT.md`, `paper/random-spectra-zygmund`). Two independent proofs, both hostile audits VALID; blind reconstruction of all claims (level 2): PROVED. Open: the true order of F as μ(E) → 0.

Also in the head of the same file: the counts concern the literature, no change.

## (c) Pointer sentences for other sheets (text only, not inserted)

To be inserted into the merged versions of the two sheets (`EX/merge/sidon-spectra-uniform/problems/`).

**N127** (`problems/N127-*/problem.tex`), after the paragraph that begins with "Still open:":

```latex
\noindent\emph{Random spectra} (29~December 2026). Let $0<p<1$, and let $A_n$ be a random set of $\lfloor n^p\rfloor$ elements of $\{1,\dots,n\}$; by Bourgain's theorem these are $\Lambda(q)$ sets for all $q<2/p$, with constants that do not depend on $n$. For them a uniform
estimate $\int_E|f|^2\ge F(\mu(E))\int|f|^2$ for \emph{all} sets $E$ of positive measure holds with high probability (sheet N233). The function $F$ is much too small for the integrability of powers of the logarithm, and the proof uses the randomness of $A_n$; it gives nothing for a general $\Lambda(p)$ set.
```

**N132** (`problems/N132-*/problem.tex`), at the end of the subsection "What remains open":

```latex
\noindent\emph{Random spectra} (29~December 2026). For a random set $A_n$ of $\lfloor n^p\rfloor$ elements of $\{1,\dots,n\}$, $0<p<1$, the constant $C(E,A_n)$ is bounded by a function of $\mu(E)$ alone, with high probability and uniformly in $n$ (sheet N233). For $p>\frac12$ such
sets are not unions of a bounded number of sets with bounded $R$. The proof uses the randomness of $A_n$, and the question on unions of two spectra is not affected.
```

## (d) Pointer sentences for other papers (text only, not inserted)

**`paper/random-sparse-zygmund/main.tex`** (final, version 2.1; it calls the question open in the abstract, in Section 1.4, "What remains open", and in Section 12). Proposed: a footnote or a "Note added on 29 December 2026" at the beginning of Section 1.4, version 2.2:

```latex
\emph{Note added on 29 December 2026.} Question~\ref{q:main} has a positive answer, for all $0<p<1$: see the companion paper \emph{Polynomials with random sparse spectrum on sets of positive measure}. There the missing step of Section~\ref{sec:scheme}, a bound for the number of small eigenvalues of $T_E^{A_n}$ that is
uniform in $E$, is proved for all sets $E$ of measure at least $m$, with probability at least $1-n^{-\alpha}$. The sentences below that call the question open describe the state before that paper. The explicit constants, sharp exponents and rates of the present paper are not contained in it.
```

In the abstract: "The question remains open, and we do not settle it." could become "These results were obtained before the question was answered; see the note in Section 1.4."

**`paper/sidon-spectra-uniform/main.tex`** (final, version 1.0, md5 301bd87129319f997aea245fed9df1b7, in `EX/merge/`; the insertions would give version 1.1). Three places:
 1. Section 1.4, after "For $p>\frac12$ the question is open. We can answer it for polynomials with few terms.": add "(Note added on 29 December 2026: the question now has a positive answer for all polynomials and all $p<1$, see the companion paper \emph{Polynomials with random sparse spectrum on sets of positive measure}. The proof there is different, and Corollary~\ref{cor:random} is contained in its Theorem~1.1.)"
 2. Section 1.7 ("What remains open"), last sentence "The question on random spectra is open for polynomials with more than $B\log n$ terms.": replace by "The question on random spectra has been answered since then for all polynomials (companion paper, 29 December 2026)."
 3. Section 5: add to the head of the section "A finite version of this argument, without ultrafilters and with explicit constants, is in Section~7 of the companion paper on random spectra." (It is stated there for the circle. It uses that the group is connected, Turán's lemma for polynomials with M terms, and the dimension bound for all sets Z of measure at least m/2; no Λ(q) condition is needed. In the Sidon paper the dimension bound is known only for approximable sets, so the finite version does not replace the argument there without changes.)

## (e) Files

Created (all under `EX/integration/n233/`): `paper/random-spectra-zygmund/{main.tex, main.pdf, STATUS.md, REVISIONS.md}`; `problems/N233-uniform-zygmund-type-inequality-for-random-spars/{problem.tex, problem.pdf}` (replaces the present files); `targets/random-spectra-compactness/{AUDIT.md, INTEGRATION.md, code_paper_checks/}`.
To be copied from the exchange folder into `targets/random-spectra-compactness/`: `constructor_A.md`, `constructor_B.md`, `blind_statements_A.md`, `blind_statements_B.md`, `BRIEF.md`, `MAIN_READY*.txt`, the two hostile audits (`n233_audit_hostile_A.md`, `n233_audit_hostile_B.md` and their code folders), the blind reconstruction `n233_blind_reconstruction_B.md`, `blind_inputs/n233_blind_statements_level2.md` and, when it is finished, `n233_blind_reconstruction.md`.

Not changed: anything in the repository.

## (f) Open points

- The level 1 reconstruction is not finished; the paper audits are pending. Theorem 2 of route A (Theorem 1.7 of the paper, not needed for N233) has had no blind reconstruction. The paper contains material that is not in the audited texts (list in `AUDIT.md`, section "What the paper contains beyond the checked texts").
- The quoted Corollary 3.5′ of Nazarov (only in Section 8, for Theorem 1.6) was compared with the TeX file of the memoir on the author's web page (archived copy), not with the printed version.
