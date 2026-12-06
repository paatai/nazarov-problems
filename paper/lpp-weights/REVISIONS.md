# Revisions — paper/lpp-weights

Response to the two paper audits, both PASS WITH MINOR REVISIONS: `AUDIT_paper_1.md` (R1, R2, optional O1–O4) and
`AUDIT_paper_2.md` (items 1–3, optional suggestions).

- Audited version: `main.tex` md5 `8e9b6cd179862f61f95ba8fb16872d4b` (782 lines, 87693 bytes); `main.pdf` md5
  `7cdc9b9602bfcdeda71ac6d3c6a11f53` (20 pp.).
- Revised version: `main.tex` md5 `c480fb802a4800d0100c69cc351f6b09` (791 lines, 89481 bytes); `main.pdf` md5
  `5e9dd9872235a6c22e9b7775f91e1f6d` (**21 pp.**, 459658 bytes).
- No theorem, proof, constant or rate was changed. The changes are wording and scope corrections, a one-line proof of
  Corollary 1.1, and one added reference.
- Compilation: three pdflatex passes. The log has no warnings, no overfull or underfull boxes and no undefined
  references. pdftotext shows no `??` or `[?]`, contains every new passage below, and the acknowledgment is still the last
  line before the references. Auxiliary files removed with `latexmk -c`.
- "Old l." refers to the audited `main.tex`, "new l." to the revised one; pages refer to the revised `main.pdf`.

## Audit 1 (`AUDIT_paper_1.md`)

### R1 — "(M) implies (T2) for every purely atomic law" goes beyond the verified record; inaccurate "only"

Request: restrict the statement to laws with E e^{t₀ω₀⁺} < ∞, and at l. 108 say that the lower exponential moment enters
through Proposition 3.1, also in Section 7 (for (T1)). Audit 2 item 3 is the same point.

- Old l. 108, new l. 112 (p. 3). The second sentence, from "The lower exponential moment" to the end of the paragraph,
  now reads (the auditor's text, with "for (T1)," inserted as asked in audit 2 item 3):

  > The lower exponential moment is used in our proof only through Proposition~\ref{prop:mu}, that is, in
  > Corollary~\ref{cor:turns} (every maximal path has a positive density of turns) and, for (T1), in
  > Section~\ref{sec:T1}; by Remark~\ref{rem:reduction}, for purely atomic, non-degenerate laws with
  > $\E e^{t_0\omega_0^+}<\infty$ the conclusion of Corollary~\ref{cor:turns} alone implies (T2).

- Old l. 706, new l. 710 (Remark 10.2, p. 19). The italic statement now reads:

  > \emph{For every purely atomic, non-degenerate law with $\E e^{t_0\omega_0^+}<\infty$ for some $t_0>0$,
  > \textup{(M)} implies \textup{(T2)}.}

  The "Indeed, …" justification that follows is unchanged, as the audit asked.

### R2 — "The only change" is wrong: the gap of DKNPS is replaced in both parts of Lemma 6.2

Request: correct l. 503 and l. 117; mention the level η₀ and ρ₀ of part (i).

Checked first in the DKNPS source (`data/src/P121/exponentially-many-paths-finite5.tex`, proof of Lemma 10, lines
574–602): the bound δn/c + 1 is used for x ∉ C_β (the probability that a path has at least (1 − δ/c)n sites of weight 1)
and for x ∈ C_β (the number of modified sites).

- Old l. 117, new l. 121 (item (U4) of §1.4, p. 3). Now reads:

  > \item\label{U4} \emph{The gap $c>0$ between $\max\Theta$ and the second largest value}, in both parts of the proof
  > of \cite[Lemma~10]{DKNPS}: a path of weight at least $(1-\delta)n$ has at most $\delta n/c+1$ sites of weight below
  > $1$, which bounds the probability of such a path when $x$ lies outside a cone and the number of modified sites when
  > $x$ lies inside it. This fails when atoms accumulate at $\max\Theta$. Replacement (Lemma~\ref{lem:10}): for $x$
  > outside a cone $C_{\beta_*}$, a level $1-\eta_0$ with $\Prob(\omega_0>1-\eta_0)<1$ replaces the gap; for
  > $x\in C_{\beta_*}$, with probability at least $1-e^{-s_1n}$ every directed path from $0$ to $x$ has at most $s_1n$
  > sites with weight in $(1-\eta,1)$, by the chain bound (Lemma~\ref{lem:chain}).

- Old l. 503, new l. 507 (paragraph after the proof of Lemma 6.2, p. 14). Now reads (the auditor's text, with the
  correspondence of the two parts made explicit):

  > The gap $c$ between $\max\Theta$ and the second largest value enters the proof of \cite[Lemma~10]{DKNPS} twice, once
  > in each of the two parts that correspond to our (i) and (ii): in part (i), where we use instead the level
  > $1-\eta_0$ and $\rho_0<1$, and in the bound $|S_\pi|\le\delta n/c+1$ of part (ii), where the near-maximal sites are
  > controlled by $H_\eta$, at no cost in the rate. In addition, stating the lemma for $\Wt$ rather than $\Wmax{x}$ is
  > what makes the slab argument below work for weights of both signs.

## Audit 2 (`AUDIT_paper_2.md`)

### Item 1 — "weights of order n" (l. 102)

Request: this holds only when I = ∫_0^∞ P(ω₀⁺ > s)^{1/d} ds < ∞; otherwise the proof (old l. 588, new l. 592) uses
weights of order n^d.

- Old l. 102, new l. 102 (p. 3). The paragraph now begins:

  > The mechanism is a bounded number of large weights: one at the end of a straight path for~(i), and one at each of
  > the $d-1$ corners of a staircase path for~(ii). Weights larger than the total weight of the competing paths force a
  > unique maximal path. That total weight is of order $n$ when $\int_0^\infty\Prob(\omega_0^+>s)^{1/d}\,ds<\infty$, and
  > its mean is at most of order $n^d$ in general; in each case, without an exponential upper moment, such weights are
  > not exponentially unlikely along a sequence of scales. For example, the law $\Prob(\omega_0\ge k)=e^{-\sqrt k}$,
  > $k\in\Z_+$, has finite moments of all orders (so the above integral is finite, and weights of order $n$ suffice),
  > yet (T1) and (T2) fail for it.

  The rest of the paragraph is unchanged. "Its mean is at most of order n^d" matches new l. 592:
  E A ≤ (n+1)^d E|ω₀| = C₂(n+1)^d.

### Item 2 — "a single large weight" (l. 53, l. 102)

Request: mention the d − 1 staircase corners used for (ii).

- l. 53 (abstract, p. 1), old and new. Now reads: "… both statements fail for every rate: a few large weights (one for
  paths of length $n$, and $d-1$ for paths from the origin to a point) force a unique maximal path with probability
  $e^{-o(n)}$ along a subsequence."
- l. 102 (p. 3): "The mechanism is a bounded number of large weights: one at the end of a straight path for~(i), and one
  at each of the $d-1$ corners of a staircase path for~(ii)." (See item 1.)

### Item 3 — where the lower exponential moment enters (l. 108)

Request: add "for (T1), in Section 7". This is done in the R1 change at new l. 112.

## Optional suggestions

Applied:

- Audit 2, Corollary 1.1 (old l. 104–106): a proof was added at new ll. 108–110 (p. 3):

  > Since $e^{s|\omega_0|}\le e^{s\omega_0^+}+e^{s\omega_0^-}$ for $s>0$, the `if' part follows from
  > Theorem~\ref{thm:A}, applied with the smaller of the two exponents, and the `only if' part follows from
  > Proposition~\ref{prop:B}.

- Audit 2, old l. 656, new l. 660 (§9, p. 18): "For the six laws covered by Theorem~\ref{thm:A} this is consistent
  with the theorem, including a law unbounded in both directions and laws whose atoms accumulate at the attained
  maximum. For \texttt{sqrtexp} and \texttt{poly3}, which are not covered by it, nothing distinguishes the counts at
  these sizes: …"
- Audit 2, l. 102: the example law e^{−√k} has I < ∞. This is now stated ("so the above integral is finite, and weights
  of order $n$ suffice"; see item 1).
- Audit 1 O2: [CPV] and [KS] count paths with a prescribed density of open sites, not open paths.
  - l. 67 (p. 2), old and new: "… where the number of open paths, and of paths with a prescribed density of open sites,
    in Bernoulli environments has been studied in \cite{GGM,Lac} and \cite{CPV,KS}; …"
  - Old l. 126, new l. 130 (§1.5, p. 4): "… on the percolation event \cite{GGM}; see \cite{Lac} for an intermediate
    phase, in spread-out models of high dimension, in which this number is exponentially smaller than its mean, and
    \cite{CPV,KS} for paths with a prescribed density of open sites."
  - The description of [Lac] was checked against its abstract: for d ≥ 5 and spread-out models, Z_N/p^N = Z_N/E Z_N
    decays exponentially for p ∈ (p_c, p_c^{(2)}).
- Audit 1 O3: Zhang's paper was checked on arXiv. It is arXiv:1905.12819, with a single version, v1 of 2019-05-30, and
  no journal version was found. It concerns first-passage percolation on Z². At the critical point F(0) = p_c, the number
  of optimal paths lies between exp(n^{c₁}) and exp(n^{c₂}), with 1 < c₁ ≤ c₂ < 2.
  - Cited at new l. 130 (p. 4): "… and Zhang \cite{Zha} studied the number of optimal paths on $\Z^2$ in the critical
    case, where a passage time vanishes with probability $p_c=\frac12$. In first-passage percolation large passage times
    repel optimal paths, …"
  - Bibliography entry [Zha] at new ll. 784–787 (p. 21), as a preprint. The novelty statement is unaffected.
- Audit 1 O4: the invocations that produced the stored outputs are recorded in the new file `code/RUNS.txt` and in
  `STATUS.md`.
  - `surgery_check.py` used seed 2026, with N_PER_LAW 5000 for `none` and `boxR` and 2000 for `nog3` and `sep2`, and a
    6-process pool.
  - `count_paths.py` used B = 4000 and seed 2026; `validate` uses seed 7; `propB_mechanism.py` uses seed 20261206.
  - Spot check: `python3 count_paths.py geom,poly3 50 4000 2026` reproduced the two corresponding lines of
    `counts_output.txt` exactly.
  - No script or output file was changed.

Not applied:

- Audit 1 O1 (footnote at l. 71 saying the paragraph does not appear in the published version). The audit makes this
  conditional on checking the publisher's PDF, and the publisher's page again refused automated access. The footnote
  already states that the quote and the numbering are from arXiv:1801.05777v1, which is accurate as written.

## Files

| File | Audited md5 | Revised md5 |
|---|---|---|
| `main.tex` | `8e9b6cd179862f61f95ba8fb16872d4b` | `c480fb802a4800d0100c69cc351f6b09` |
| `main.pdf` | `7cdc9b9602bfcdeda71ac6d3c6a11f53` (20 pp.) | `5e9dd9872235a6c22e9b7775f91e1f6d` (21 pp.) |
| `code/RUNS.txt` | (new) | `4441ece00cbb182eca83efa13d98b482` |
| `code/count_paths.py` | `60a8d4519f0fafb1c7941affbd61b5d3` | unchanged |
| `code/counts_output.txt` | `5bca5fbde6eac6da1d7bb257093e3032` | unchanged |
| `code/validate_output.txt` | `8a80c0018f38c60f051468f033e11af0` | unchanged |
| `code/surgery_check.py` | `74e6ebfb33a9c25a6fd806c8d6a2a437` | unchanged |
| `code/surgery_output.txt` | `19416a89bf5d52c07a06be2d3206542d` | unchanged |
| `code/propB_mechanism.py` | `38c1468c4d1694d219bffa562ef9c689` | unchanged |
| `code/propB_output.txt` | `810d22270c114f5aefb7da5be26ea19e` | unchanged |

Page count of the revised `main.pdf`: 21.

## Second round (audit 1 re-review R3)
- l. 102: replaced, with the auditor's exact wording, by "That total weight is of order n when ∫₀^∞ P(ω₀⁺ > s)^{1/d} ds < ∞, and otherwise
  its mean is at most of order n^d; such weights are not exponentially unlikely along a sequence of scales, in the first case because there is
  no exponential upper moment, and in the second because the integral is infinite." Recompiled (21 pages).

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.
