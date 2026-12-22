# Revisions after AUDIT_paper_1.md and AUDIT_paper_2.md

Paper: `main.tex` / `main.pdf`, "Consensus times of asynchronous $\ell^p$-energy minimization are not monotone in $p$" (Curated by Paata Ivanisvili).
Both audits returned PASS WITH MINOR REVISIONS. Every required change has been applied. Line numbers refer to the revised `main.tex`. No proof changed; the edits fix numerical slips and wording, and replace the simulation data.

## Audit 1: required changes

| # | Location | What was done |
|---|---|---|
| R1 | Proof of Theorem A(ii), line 329 | `1.857\cdot10^{-4}` was replaced by `1.858\cdot10^{-4}`. Rechecked: $2^{-\sqrt{1000}/2}(\ln 16000+1.001)=1.8574783\ldots\cdot10^{-4}$. The conclusion $\mathbb E\tau_2(\epsilon)\le1.0002N$ is unchanged. |
| R2 | Lemma 4.9, case (C2a), line 473 | `0.2409815\ldots` was replaced by `0.24098149\ldots`. Rechecked: $\bar B(n_0)=0.2409814907\ldots$. |
| R3 | Proof of Proposition 3.8, line 316 | "if and only if" was replaced by "provided that". |
| R4 | Table 1, row $n=4000$ | For the old data the ratio was $314.68/7.538=41.75$, so 41.7 was the correct rounding. The row has since been replaced by the re-run requested in Audit 2, item 4. The new ratio is $33.73\pm0.21$. Every ratio in Table 1 is now computed from the unrounded means and has a paired standard error. |
| R5 | Section 5, line 506 | The suggested text was inserted verbatim: "With the hub started at $0.22$ the fast runs become rare (the median of $\tau_3(\frac14)$ is then close to its mean), and ...". The new runs confirm it (table below). |

New runs with the hub started at $0.22$ (seed base 7000000020261206):

| $n$ | runs | mean $\tau_3/N$ | median $\tau_3/N$ | runs below a tenth of the median |
|---|---|---|---|---|
| 250 | 10000 | 50.5 | 51.7 | 3.0% |
| 1000 | 4000 | 173.6 | 181.8 | 4.0% |
| 4000 | 2000 | 646.7 | 685.9 | 3.4% |
| 16000 | 400 | 2433 | 2662 | 3.5% |
| 64000 | 40 | 9545 | 10372 | 0 of 40 |

## Audit 2: required changes

1. **Line 329.** This is the same change as R1, and it is done.
2. **Line 506, "hub values at most 0.233".** The claim is now quantified: "For $p=2$, hub values above $0.233$ occurred in $1.1\%$ of the runs at $n=250$ and $0.1\%$ at $n=1000$ (maximum $0.292$), never for $4000\le n\le10^6$; $\tau_2(\frac14)>T_1$ occurred only in $0.15\%$ of the runs at $n=250$."
   - The companion claim "every run had $\tau_2(\frac14)\le T_1$" also failed at $n=250$. It is quantified in the same sentence.
   - The data are below. "Hub maximum" is the largest hub value during $[0,\tau_2]$ for $p=2$.
   - They agree with the auditor's figures: $1.11\%$ with maximum $0.279$ at $n=250$, about $0.1\%$ at $n=1000$, and none at $n=4000$.

   | $n$ | runs | hub $>0.233$ | hub maximum | $\tau_2>T_1$ |
   |---|---|---|---|---|
   | 250 | 40000 | 423 (1.06%) | 0.2923 | 58 (0.145%) |
   | 1000 | 20000 | 19 (0.095%) | 0.2442 | 0 |
   | 4000 | 40000 | 0 | 0.2328 | 0 |
   | 16000 | 4000 | 0 | 0.2236 | 0 |
   | 64000 | 400 | 0 | 0.2202 | 0 |
   | 256000 | 400 | 0 | 0.2202 | 0 |
   | $10^6$ | 200 | 0 | 0.2188 | 0 |

3. **Lines 73 and 84.** Both now read "Question 6.1 of [1]" (`Question~6.1 of~\cite{ANP}`). For the same reason, line 137 ("Their Question 6.1", about [5]) now reads "Question 6.1 of [5]". The other references to outside questions already had the form "[1, Question 6.1]" or "[5, Question 6.1]".
4. **Table 1.** It was re-run with many more runs and fixed, documented seeds. The cause of the discrepancy and the protocol are in the next section.

## Table 1: cause of the $n=4000$ discrepancy

**Cause: the old row used too few runs (200) for a strongly bimodal, heavy-tailed distribution.** That batch happened to land 2.7 standard errors high. There was no difference in the initial fraction, the path length, the time units or the code.

- **The setting is the same everywhere.**
  - $k=\lceil0.22n\rceil=880$ bristles start at 1, the path length is $L=\lceil\sqrt n\rceil=64$, $N=n+L+1=4065$, the hub starts at 0, and $\epsilon=\frac14$.
  - Time is the number of single-vertex updates, divided by $N$.
  - The old code builds exactly this graph and this profile.
- **The distribution of $\tau_3(\frac14)/N$ at $n=4000$ has two modes.**
  - About half the runs are fast, with mean about 9.4. In these the first hub update comes late, and the lock value falls below $\frac14$.
  - The other half are lock runs: $\tau_3/N>40$, mean about 480, and a long right tail reaching about 1250.
  - With 200 runs the standard error of the mean is about 22.
- **(a)** The old code with the old 200 seeds reproduces the old row exactly: $\mathbb E\tau_3/N=314.68\pm24.17$ (median 156.7) and $\mathbb E\tau_2/N=7.538\pm0.101$.
- **(b)** The same old code with 1800 fresh seeds gives $252.43\pm7.26$ (median 53.8) and $7.395\pm0.031$.
- **(c)** The new, independent simulator with 40000 runs and a fixed seed gives $248.41\pm1.55$ (median 43.4) and $7.364\pm0.006$; the ratio is $33.73\pm0.21$.
- **The old batch.**
  - It had slightly more lock runs than the large sample (55% against 50%), and its lock runs were longer (mean 564 against 484).
  - It lies 2.7 standard errors above (c).
  - Resampling 200 runs from the 40000 gives a mean of at least 314.68 in about 0.2% of resamples.
- **Auditor 2's estimate,** $239\pm7$, is within 1.3 standard errors of both (b) and (c).
- **The other old rows** agree with the new values within 1.2 standard errors. They rested on only 16 to 400 runs, however, so every row was re-run.

### Old and new Table 1

| $n$ | $L$ | runs, old / new | $\mathbb E\tau_2/N$, old / new | $\mathbb E\tau_3/N$, old / new | median $\tau_3/N$ (new) | ratio, old / new |
|---|---|---|---|---|---|---|
| 250 | 16 | 400 / 40000 | 4.69±0.07 / 4.621±0.008 | 27.1±1.3 / 26.34±0.13 | 11.8 | 5.8 / 5.70±0.03 |
| 1000 | 32 | 400 / 20000 | 5.96±0.07 / 5.984±0.009 | 78.9±4.5 / 75.8±0.6 | 19.3 | 13.2 / 12.67±0.10 |
| 4000 | 64 | 200 / 40000 | 7.54±0.10 / 7.364±0.006 | 315±24 / 248.4±1.5 | 43.4 | 41.8 / 33.73±0.21 |
| 16000 | 127 | 60 / 4000 | 8.56±0.14 / 8.73±0.02 | 876±152 / 864±18 | 101 | 102 / 99.0±2.0 |
| 64000 | 253 | 16 / 400 | 10.5±0.4 / 10.08±0.06 | 2760±1000 / 3270±200 | 481 | 263 / 325±20 |

The table now has a median column, which shows the bimodality, and standard errors for the ratio. The caption still says "numerical evidence only", and so does the opening of Section 5.

### Derived statements in Section 5

- **Ratio growth.** "The ratio grows like $n^{0.69}$" was replaced, because a single power law does not fit the new data: the weighted log-log fit has slope 0.651 with $\chi^2=253$ on 3 degrees of freedom.
  - The text now gives the local exponents between consecutive rows. They increase: 0.58, 0.71, 0.78, $0.86\pm0.05$.
  - All of them exceed $\frac12$. This is consistent with Theorem B, and with the remark after Theorem B (line 117) that the ratio appears to grow faster than $\sqrt n/\ln n$. That remark is unchanged.
- **Hub started at 0.22.** $n^{0.93}$ became $n^{0.92}$. The weighted fit slope is $0.923\pm0.003$ over $250\le n\le64000$, and the local exponents are 0.89, 0.95, 0.96 and 0.99.
- **Event $\mathcal A$.** The claim is kept and was re-verified: every run in $\mathcal A$ had $\tau_3(\frac14)>T$ and $f_T(z_L)=0$. The numbers of runs in $\mathcal A$ were 1856, 3781, 380, 23, 43 and 25 at $n=10^3$, $4\cdot10^3$, $1.6\cdot10^4$, $6.4\cdot10^4$, $2.56\cdot10^5$ and $10^6$.
- **Removed claims.** Two claims were loose and were not re-checked here (Audit 1, O6), so they were removed:
  - in Section 5, "the fitted exponents of $\mathbb E\tau_{p_2}(\epsilon)/N$ are close to $2/(p_2-1)$";
  - in Question 6.1, the parenthetical "(simulations suggest $n^{2/(p_2-1)}/\log n$)".

### Protocol of the re-run

- **Simulator.** `sim/broom_sim.c` was written for this revision and is independent of the old code. It simulates the exact dynamics.
  - Bristles are grouped into value classes, one class per hub value, so a hub update costs time proportional to the number of classes.
  - The maximum and minimum are recomputed only when the last holder of an extreme value changes.
- **Random numbers.** The generator is xoshiro256** seeded through splitmix64, with seed $=$ base $+\,1000003\,n+$ run.
  - The base is 20261206 for Table 1 (hub at 0) and 7000000020261206 for the hub-at-0.22 variant.
  - Vertices are drawn with an unbiased bounded-integer method (Lemire's).
  - The $p=2$ and $p=3$ runs with the same $(n,\text{run})$ use the same vertex sequence. The standard error of a ratio $r$ is the paired one, $\operatorname{sd}(\tau_3-r\tau_2)/(\sqrt R\,\overline{\tau_2})$, where $R$ is the number of runs.
- **Runs.**
  - Table 1 uses runs $0,\dots,R-1$ with $R=40000$, 20000, 40000, 4000 and 400 for $n=250$, 1000, 4000, 16000 and 64000.
  - The $p=2$ claims and the $\mathcal A$ claim also use $n=256000$ (400 runs) and $n=10^6$ (200 runs). For these two sizes the $p=3$ run is stopped at $T$.
  - The hub-at-0.22 variant uses 10000, 4000, 2000, 400 and 40 runs.
- **Validation.**
  1. The comparison used the same random streams and a naive implementation: one value per vertex, $p$-means over all hub neighbours, and a full rescan of the extremes after every step. In all 1700 paired test runs ($n=30$, 100 and 250; hub at 0 and at 0.22) it gives identical $\tau_2$, $\tau_3$, hub maxima, $s_1$, $f_T(z_L)$ and $f_T(o)$.
  2. The solver for the $p=3$ mean brackets the root to within $10^{-13}$ in 200000 random weighted instances, and its $p=2$ mean equals the weighted average exactly.
  3. On fresh seeds the new simulator agrees with the old code, as (b) and (c) above show.
- **Files in `sim/`.**
  - `broom_sim.c`: the simulator; its usage is in the header.
  - `jobs.txt`: every job, with $n$, the first run, the number of runs, the seed base, the hub value and the mode.
  - `runjob.sh`: runs one job.
  - `analyze.py`: summaries, paired ratios and fits.
  - `summary.json`: every number quoted in Section 5 and in this file.
  - The raw per-run output (5.6 MB) is not stored, to respect the 1 MB limit on data files. `runjob.sh` regenerates it bit for bit; this was checked at $n=250$.

## Optional suggestions

**Adopted:**

- Audit 1 O2 (Section 1.4, line 135): "so a worst-profile formulation is needed" now reads "so a positive comparison needs a weaker formulation, such as a worst-profile one".
- Audit 1 O3 (Remark 1.1, line 120): "as the exponents in [1, Theorem 1.2] indicate".
- Audit 1 O6: the loose exponent claims were removed (see above) rather than expanded.
- Audit 1 O7 and Audit 2 (Section 4.1, line 356): the text now states "with $K(s_1)=n$ and $K_1(s_1)=k'$".
- Audit 1 O9 (abstract, line 45): "every connected graph".
- Audit 2 (Lemma 3.7, line 282): "for integers $1\le k_1\le k_2$".
- Audit 2 (Proposition 4.8, Step 4, line 452): "(as $T\ge6N$ for $n>K_3^*$)".
- Audit 2 (Section 1.3, line 127): "In Theorem A a single leaf is at $1$; if the centre is chosen before that leaf, its first value is $m_p(1/n)$."
- Audit 2 (Remark 2.4, line 186): "[1, Section 1.4]".
- Bibliography: "preprint," before the arXiv numbers was dropped to save space.

**Not adopted.** None of these affects correctness, and skipping them keeps the paper at 14 pages.

- Audit 1 O1 (archive a script for the grid check in Remark 4.10): Audit 1 itself reran the check and confirmed it, and no proof depends on the remark.
- Audit 1 O4 and Audit 2 (the version-2 title of [5]): the entry keeps the arXiv listing title, which is still current, and pins version 2.
- Audit 1 O5 (the range of $M$ in the coupon-collector example).
- Audit 1 O8 (stronger margins).
- Audit 2's Section 5 star suggestions: standard errors for versions (i) and (ii), the reason for the fit parameters, and the wording "(with the hub started at 0)".
- Audit 2's "harmless looseness": $-5.01$, and 32 against 33.
- Audit 1 O10 says that no change is needed.

## Compilation and writing rules

- `latexmk -pdf main.tex` exits with code 0 and produces 14 pages. There are no warnings, no overfull or underfull boxes, and no undefined references. `latexmk -c` then removed the auxiliary files.
- The author is unchanged (Paata Ivanisvili only), the acknowledgment line is unchanged, and no other names of companies, products or software libraries were added.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (02:59 PT, 22 December 2026): Question 6.1 of Gan, Peres and Zuo has a negative answer (Z. He); the paper stays FINAL

Reason: Z. He, *Pinned p-mean relaxation on finite graphs*, version 1.0, first published on 21 December 2026 (preprint WRS-P011775, unrefereed), read completely by two readers of this project, no gap (`catalog/recheck/deep_check_N218_A.md`, `catalog/recheck/deep_check_N218_B.md`). In Section 5 he shows, for p₁ = 2 and every p₂ > 2, that the worst times with boundary values are not comparable. Question 6.3 of this paper mentioned the boundary version only as "the boundary analogue".

1. Version line on the first page.
   - Old: `\date{}`
   - New: `\date{Version 1.1, 22 December 2026}`
2. Section 1.4, pointer.
   - Old: `Our single-profile results do not decide such worst-profile questions.`
   - New: `Our single-profile results do not decide such worst-profile questions; see Question~\ref{q:worst}.`
3. Question 6.3, label.
   - Old: `\begin{question}[worst-profile versions]`
   - New: `\begin{question}[worst-profile versions]\label{q:worst}`
4. Question 6.3, the boundary analogue.
   - Old: `The boundary analogue is \cite[Question~6.1]{GPZ}. Our examples are consistent with a positive answer (Remark~\ref{rem:worst}).`
   - New: `The boundary analogue \cite[Question~6.1]{GPZ} has a negative answer according to a preprint of Z.~He \cite[Section~5]{He} (21~December 2026, not refereed): for $p_1=2$ and every $p_2>2$ the ratio is unbounded on trees of maximum degree three, with tolerances $\epsilon$ that tend to $0$ as the trees grow. For the question without boundary, our examples are consistent with a positive answer (Remark~\ref{rem:worst}).`
5. Bibliography, new entry [6].
   - Old: `\bibitem{Hoe}`
   - New: `\bibitem{He}
Z.~He,
\emph{Pinned $p$-mean relaxation on finite graphs},
preprint WRS-P011775, version~1.0, first published on 21~December 2026, \url{https://worldresearchstate.com/research/papers/WRS-P011775/v/1/}.

\bibitem{Hoe}`
6. Acknowledgments.
   - Old: `This work was done with Grok Bot and Cursor agents.`
   - New: `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed. Reference [6] of version 1 is now [7]. **The new sentences were not read by the paper auditors.**

md5: `main.tex` 5604ab1112a4766576cd47ff1c84eb1e, `main.pdf` 9f1a9f9127c9a7b09c14533b9e30babc (15 pages, before 14; the last page has two references). Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (03:09 PT, 22 December 2026): credit line for a later note on the star (Z. He); the paper stays FINAL

Reason: Z. He, *A star obstruction to comparing consensus times from the same initial profile*, version 1.0, 2 pp., first published on 21 December 2026 (preprint WRS-P011937, unrefereed). It answers the question of this paper by the example of Theorem A. It is later than this paper and does not contain Theorem B (all three parameters fixed). Every step was checked by one reader of this project: correct (`catalog/recheck/sweep3_F.md`, Section 1.2).

1. Section 1.4, end of the first paragraph. New sentence after "while $\E\tau_2(\frac14;g_0)=O(N\log n)$.": "A later note of Z.~He \cite{He2} (21~December 2026, not refereed) answers \cite[Question~6.1]{ANP} by the star of Theorem~\ref{thm:A}, with $p_1=2$ and either a fixed $p_2>2$ and tolerances $\epsilon$ that tend to $0$, or $\epsilon=\frac16$ and $p_2\to\infty$."
2. Bibliography, new entry [7]; Hoeffding is now [8].
3. Version line "Version 1.2, 22 December 2026" on the first page.

No theorem, proof or number of a statement changed. **The new sentence was not read by the paper auditors.**

md5: `main.tex` cd08dee48a0ca9811ef9f6ed79cfe38e, `main.pdf` 258c0ac74b5d0d2946b0980f62b74165 (15 pages). Version 1.1: `main.tex` 5604ab1112a4766576cd47ff1c84eb1e, `main.pdf` 9f1a9f9127c9a7b09c14533b9e30babc. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.
