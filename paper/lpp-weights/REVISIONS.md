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

# Version 2, revision 1

Response to the two paper audits of version 2: `AUDIT_paper_1_v2.md` (md5 2a01ba28486d4133db0a36f7f04a9557; PASS, no required
fix, optional suggestions 1–4) and `AUDIT_paper_2_v2.md` (md5 7b205c52ad3d756b4b17c1068159c545; PASS WITH FIXES, required fixes
R1 and R2, optional suggestions O1–O7). Everything above this part is the unchanged record of version 1.

- Audited version (version 2, commit 195c487c): `main.tex` md5 `3161a08918954b1e80164f5a5629a9fb` (1067 lines, 128515 bytes);
  `main.pdf` md5 `d6f6046ef005c941335ff42a36d96f8c` (29 pp., 525702 bytes).
- Revised version (version 2, revision 1): `main.tex` md5 `39ba4b9f73f7f3e5a964c354cc27fd31` (1068 lines, 128910 bytes);
  `main.pdf` md5 `8fff42deae9971d8d78b3a49327c06d4` (**29 pp.**, 525980 bytes).
- No theorem statement, proof, constant or rate changed, and the numbering is unchanged. The changes are the two required wording
  fixes, four wording corrections or clarifications, and one preamble line that removes the typesetting engine's banner from the PDF.
- "Old l." refers to the audited `main.tex`, "new l." to the revised one; pages refer to the revised `main.pdf`. One preamble line
  was inserted after old l. 9, so every line after old l. 9 moves down by exactly one; no other change adds or removes a line.

## Required fixes (audit 2)

### R1 — abstract, "Conversely" sentence: restore E|ω₀| < ∞
- Old l. 58 → new l. 59 (abstract, p. 1). The auditor's exact text. The sentence, in full:
  - Old: `Conversely, if $\E e^{t\omega_0^+}=\infty$ for every $t>0$, a few large weights (one for paths of length $n$, and $d-1$ for paths from the origin to a point) force a unique maximal path with probability $e^{-o(n)}$ along a subsequence, so both statements fail for every rate.`
  - New: `Conversely, if $\E|\omega_0|<\infty$ and $\E e^{t\omega_0^+}=\infty$ for every $t>0$, a few large weights (one for paths of length $n$, and $d-1$ for paths from the origin to a point) force a unique maximal path with probability $e^{-o(n)}$ along a subsequence, so both statements fail for every rate.`

### R2 — Remark 9.14: label the sketch as a sketch
- Old l. 856–857 → new l. 857–858 (Remark 9.14, p. 25). The auditor's exact texts.
  - Old l. 856: `\begin{remark}[a variant]\label{rem:variant}`
  - New l. 857: `\begin{remark}[a variant; sketch]\label{rem:variant}`
  - Old (end of l. 857): `We do not give the details.`
  - New (end of l. 858): `This is only a sketch; we do not give the details, and nothing else in the paper depends on this remark.`
- Remark 9.14 is not referenced anywhere else in the paper.

## Optional suggestions adopted

### Audit 1, suggestion 1 — Remark 9.14: chords of one type
- The first half (the word "sketch" in the title, proposed as `[a variant, sketched]`) is covered by R2, whose required wording
  `[a variant; sketch]` is used.
- Second half: old l. 857 → new l. 858 (p. 25). The auditor's exact text.
  - Old: `using only chords whose heights are multiples of $4$, along the following lines.`
  - New: `using only chords of one type whose heights are multiples of $4$, along the following lines.`
- Reason: the last step of the sketch uses a laminar family, and a lower and an upper chord whose heights are distinct elements of
  4ℤ can cross (the auditor's example: the profile 0,1,2,3,4,3,2,1,0,1,2,3,4 with the lower chord (0,8) and the upper chord
  (4,12)). The route that the remark records, that of blind reconstruction B, also uses excursions of one type at heights in 4ℤ
  (`targets/lpp-weights/blind_reconstruction_B.md`, §3.1 and §8), and the remark's second sentence was already about chords of the
  same type.

### Audit 1, suggestion 2 — §1.3, paragraph "The lower tail"
- Old l. 129 → new l. 130 (p. 3). The auditor's exact text. The sentence, in full:
  - Old: `Given the weights on $\pi$, each family beats a typical portion of $\pi$ with probability at least $1-e^{-1}$, and this uses the lower tail only through Markov's inequality for the deficits $(-K-\omega_z)^+$ below a level $-K$; portions that are not typical are rare.`
  - New: `Given the weights on $\pi$, each family beats a typical portion of $\pi$ with probability at least $1-e^{-1}$, and, beyond the finiteness of $\E\omega_0$ and $\Delta$, this uses the lower tail only through Markov's inequality for the deficits $(-K-\omega_z)^+$ below a level $-K$; portions that are not typical are rare.`
- This aligns the introduction with Remark 9.10.

### Audit 1, suggestion 4 — PDF metadata: suppress the engine banner
- Inserted after old l. 9 (the `\hypersetup` line) as new l. 10. The auditor's exact text:
  `\ifdefined\pdfsuppressptexinfo\pdfsuppressptexinfo=-1\fi`
- Effect: the PDF no longer contains the `PTEX.Fullbanner` key (no `PTEX` key at all), and `pdfinfo` reports "Custom Metadata: no".
  Title, Author ("Curated by Paata Ivanisvili") and the empty Creator and Producer are unchanged. Other papers of the repository use
  the same line (e.g. `paper/saw-maximal-paths`, `paper/basin-tails`).

### Audit 2, O3 — l. 92: the results that Theorem 1.1 follows from
- Old l. 92 → new l. 93 (p. 2). **Equivalent wording, not the auditor's exact text.**
  - Old: `Theorem~\ref{thm:main} follows from the three results below. The first one assumes two-sided exponential moments.`
  - New: `Theorem~\ref{thm:main} follows from the second and the third of the three results below, Proposition~\ref{prop:B} and Theorem~\ref{thm:C}. The first one assumes two-sided exponential moments.`
  - The auditor's text, not used verbatim: `Theorem~\ref{thm:main} follows from Theorem~\ref{thm:C} and Proposition~\ref{prop:B} below; Theorem~\ref{thm:A}, the special case of Theorem~\ref{thm:C} with two-sided exponential moments, is proved first.`
- Reason for the deviation: the sentences that follow ("The first one assumes …", "The second result shows …" before Proposition B,
  "The third result shows …" before Theorem C) refer to "the three results below", and new l. 128 (old l. 127) already says that
  Theorem A is the special case of Theorem C and is proved first. The new wording makes the auditor's point (Theorem 1.1 needs only
  Proposition B and Theorem C) without breaking these references or repeating l. 128.

### Audit 2, O4 — §11, after Question 11.1: where E ω₀⁻ < ∞ is used
- Old l. 991 → new l. 992 (p. 28), with the auditor's text inserted after "in Lemma~\ref{lem:family},":
  - Old: `Our proofs of them use $\E\omega_0^-<\infty$ in Lemma~\ref{lem:family}, and through the finiteness of $\E\omega_0$ and $\Delta$ (Remark~\ref{rem:family}).`
  - New: `Our proofs of them use $\E\omega_0^-<\infty$ in Lemma~\ref{lem:family}, in Lemma~\ref{lem:sparse} (through the last statement of Lemma~\ref{lem:chernoff}), and through the finiteness of $\E\omega_0$ and $\Delta$ (Remark~\ref{rem:family}).`
- This now matches Remark 9.10.

### Audit 2, O7 — `STATUS.md` only
- In `STATUS.md`, part "Version 2", section "Version 2: what changed and where": the preamble line range "24–32" is corrected to
  "30–38", and the abstract item now also records that the version-1 sentence "Hence polynomial moment assumptions do not suffice if
  the exponential rate is kept." was removed and that version 2 had dropped E|ω₀| < ∞ from the "Conversely" sentence (restored by
  R1). The paper is not affected.

## Optional suggestions not adopted
- Audit 1, suggestion 3 (cite the 2025 and 2026 preprints on corner paths at l. 149, with two new bibliography items): new
  related-work content and new references, not a correction or clarification; the auditor confirms that the novelty claim stands.
- Audit 2, O1 (make Remark 7.2 a proposition): a structural relabelling (the argument would have to be split into statement and
  proof, and every reference renamed), not a correction; the number 7.2 would stay the same.
- Audit 2, O2 (a remark that (M) and (M′) fail for integrable laws without an exponential upper moment, so that Theorems 9.11 and
  9.13 are sharp): adds a new mathematical statement, outside the scope of this revision.
- Audit 2, O5 (cite Hambly–Martin 2007 and Fukushima–Junk 2022): new references, not a correction or clarification.
- Audit 2, O6 (restore "Hence polynomial moment assumptions do not suffice if the exponential rate is kept." in the abstract): adds
  content rather than correcting it; the audit says that its removal loses nothing essential, and §1.3 (new l. 116) already says
  that, if the exponential rate is kept, the moment assumptions cannot be polynomial moments.

## Build and checks
- Four pdflatex passes (`-interaction=nonstopmode -halt-on-error`) at `nice -n 10`, on two cores, in a fresh directory in /tmp;
  only `main.pdf` was copied back, and there are no auxiliary files in the paper directory. The log has no warning, no undefined
  reference or citation, no overfull or underfull box (none at all, so none above 10pt) and no rerun request. The `.aux` file is the
  same after passes 2, 3 and 4, and the terminal outputs of passes 3 and 4 are identical.
- **29 pages**, as before. `pdfinfo`: Title = the paper's title, Author "Curated by Paata Ivanisvili", Creator and Producer empty, no
  metadata stream, "Custom Metadata: no"; the file contains no `PTEX` key.
- Numbering: the 74 labels of the new `.aux` file have the same numbers and the same pages as in a fresh build of the audited
  `main.tex` (Remarks 7.2 and 9.14, Question 11.1 and Tables 1–4 included). Only the contents of pp. 1–6 and 25–28 change (the
  edited passages and their reflow); every table and the acknowledgment stay on their pages.
- `pdftotext` contains every new passage above, on pp. 1, 2, 3, 25 and 28.
- Name scan (case-insensitive; `main.tex`, the text and the decompressed streams of `main.pdf`, `STATUS.md`, `REVISIONS.md`,
  `code/`): the only mention of software tools is the mandated acknowledgment line (new l. 1006, p. 28). There is no company name
  in any of them, and no e-mail address in `main.tex`, the text of `main.pdf`, `STATUS.md`, `REVISIONS.md` or `code/`. The author
  line and `pdfauthor` are unchanged ("Curated by Paata Ivanisvili"). The font programs embedded in `main.pdf` carry their usual
  copyright notices; one of them (the standard font of the itemize bullets, embedded identically in version 1 and in the audited
  version 2) contains its designer's address. This is not text of the paper.

## Code rerun
All commands of `code/RUNS.txt` were rerun on copies of the scripts in /tmp (cores 0 and 1, `nice -n 10`, each command wrapped in
`timeout 600`, no byte-code written). Every stored output was reproduced **byte for byte**; `code/` is unchanged.

| command | runtime | result |
|---|---|---|
| `lower_tail.py validate` | 0.5 s | identical to `lower_tail_validate.txt` (900 boxes, 0 mismatches in C and MT) |
| `lower_tail.py heavy15,heavy11,bern 50,100,200,400 4000 2027` | 45.5 s | identical to `lower_tail_output.txt` (Table 4) |
| `count_paths.py validate` | 0.7 s | identical to `validate_output.txt` (2100 boxes, 0 mismatches) |
| `propB_mechanism.py` | 5.0 s | identical to `propB_output.txt` (Table 3) |
| `count_paths.py bern,…,poly3 50,100,200,400 4000 2026` | 81.4 s | identical to `counts_output.txt` (Table 1) |
| `surgery_check.py` none 5000, nog3 2000, sep2 2000, boxR 5000 (seed 2026) | 210 s in total | identical to `surgery_output.txt` (Table 2; 30000 instances, Σ\|S\| = 47053, 0 violations) |

## Files (version 2, revision 1)
| File | Audited (version 2) | Revised (revision 1) |
|---|---|---|
| `main.tex` | `3161a08918954b1e80164f5a5629a9fb` | `39ba4b9f73f7f3e5a964c354cc27fd31` |
| `main.pdf` | `d6f6046ef005c941335ff42a36d96f8c` (29 pp.) | `8fff42deae9971d8d78b3a49327c06d4` (29 pp.) |
| `STATUS.md` | part "Version 2" as audited | part "Version 2" updated (revision 1); the version-1 part is unchanged |
| `code/` (11 files) | — | unchanged |

## Notes on later results (31 December 2026, 21:33 PT; no theorem, no proof and no number changed)

The questions that Section 11 and Remark 8.1(2) call open have been answered since (`targets/lpp-weights-2/AUDIT.md`; proofs in the appendix of the sheet N211). Three notes were added to `main.tex`; nothing was removed.

1. Section 1, after Theorem 1.1, after "and the lower tail only needs to be integrable." New: "(\emph{Note added on 31 December 2026.} The exact condition is now known for all non-degenerate laws; see the note at the beginning of Section~\ref{sec:open}.)"
2. Remark 8.1(2), at the end, after "We do not claim this here." New: "(\emph{Note added on 31 December 2026.} It is true: Proposition~\ref{prop:B} holds without the assumption $\E|\omega_0|<\infty$; see item~(G) on the problem sheet N211 of this project.)"
3. Section 11, new second paragraph, after "The following questions remain.": "\emph{Note added on 31 December 2026.} All three questions have been answered since; the proofs are on the problem sheet N211 of this project (items~(F)--(H) and the appendix there). For every non-degenerate law, each of (T1) and (T2) holds if and only if the law has at least one atom and $\E e^{t\omega_0^+}<\infty$ for some $t>0$; nothing has to be assumed about the lower tail. If a non-degenerate law has at least one atom and $\int_0^\infty\Prob(\omega_0>s)^{1/d}\,ds<\infty$, for example if $\E(\omega_0^+)^q<\infty$ for some $q>d$, then for every $\beta>0$ there is $\delta>0$ such that $\Prob(|\Pimax{x}|\le2^{\delta\|x\|})\to0$ as $\|x\|\to\infty$ in $C_\beta$. The text below describes the state before these results."

The new sentences were not read by the paper auditors. The old and the new PDF were compared: nothing is lost, and the only new text are the three notes; 29 pages as before. md5: `main.tex` aa50c127b1e17821b38e631a5c3a3714 (before: 47a9f6ad0230b05821a6a03a5197a163), `main.pdf` 511445753e2ebde09c2097a3d6396583 (before: 3e798777964a8d97c333324ddcfcb609).
