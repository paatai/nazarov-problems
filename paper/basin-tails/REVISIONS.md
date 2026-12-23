# basin-tails: revisions after paper audits 1 and 2

Both audits of `main.tex` returned PASS WITH MINOR REVISIONS: `AUDIT_paper_1.md` (2 required items, 6 optional) and
`AUDIT_paper_2.md` (R1–R3 required, O1–O4 optional). The audited version had md5 `c8ace7e10a4cf475d52e85f1d2f6993f`, 555 lines
and 13 pages. "Old l." refers to that version and "new l." to the revised `main.tex` (560 lines, 13 pages). No theorem,
proof or constant of Sections 2–5 was changed.

## Required revisions

### Audit 1, item 1 (old l.122): "log P(N_0 = n) ≈ −0.9n²" is false as written
**Request.** Replace it by "= −0.9n² + O(n)", as in Section 6.
**Change.** New l.122 now reads "Monte Carlo data from [Iva] suggest that $\log\P(N_0=n)=-0.9n^2+O(n)$ for $3\le n\le6$,
with second differences of about $-1.8$ (Section 6), but this range is far too short to be conclusive." In Section 6
(new l.509), "$\approx-0.9n^2+O(n)$" became "$=-0.9n^2+O(n)$", so both places use the same form.

### Audit 1, item 2, and audit 2, R2 (old l.367, Remark 3.8(i)): the cross-reference does not prove the claim
**Request.** Remark 5.3(ii) gives a long basin among all basins whose closures meet $\bar D(0,\rho)$, not necessarily
$B(o)$ or a $B(b_k)$. Cite instead the argument of Lemma 5.1 applied to the $N+1$ basins, which gives diameter
$\ge\frac12\sqrt{N+1}$.
**Change.** New l.367: "In particular we do not need the shapes of $B(o)$ and of the basins $B(b_k)$. If moreover
$f\in\cP_0$, then one of these $N+1$ basins has diameter at least $\frac12\sqrt{N+1}$, by the argument of Lemma 5.1
applied to them: they are pairwise disjoint and have area $\pi$, $0\in B(o)$, and the closures of $B(o)$ and $B(b_k)$ both
contain $s_k$, because the descending separatrices of $s_k$ lie, apart from $s_k$, in $B(o)$ and in $B(b_k)$."
Consequential change, new l.122: "which the flower has as well (Remarks 3.8(i) and 5.3(ii), and Figure 1(a))".
Remark 5.3(ii), which both audits found correct as stated, is unchanged.

### Audit 2, R1 (old l.485 and l.497): the claim of robustness up to 3000ε_N is stated too generally
**Request.** Table 1 tests one random perturbation per run, normalised by $\sum_k|h_k|=s\varepsilon_N$, whereas the true sup
norm is about a quarter of that. Restrict the claim to N = 100 and fix the caption. At N = 20 and N = 40, some perturbations
with true sup norm $3000\varepsilon_N$ break the flower; re-run the script, confirm this, and state precisely what was tested.
**Changes.**
- New l.485, end of the paragraph "Separatrix tracing": "for one random perturbation in each column" (the runs are the
  columns of Table 1). The old sentence "That perturbations of size up to $3000\varepsilon_N$ do not break the configuration
  indicates ..." is removed. It is replaced by the measured sup norms: for the six perturbations of Table 1,
  $\sup_{|z|\le1}|h|$ lies between $0.22\,s\varepsilon_N$ and $0.33\,s\varepsilon_N$, and $\max_{|z|=0.47}|h|$ between
  $0.007\,s\varepsilon_N$ and $0.031\,s\varepsilon_N$. The conclusion is stated for N = 100 only: one random perturbation
  for each of the four scales $s\le3000$, the largest of sup norm about $680\varepsilon_N$.
- New l.487, a new paragraph "Stress test (`stress_flower.py`, Part 2)". It states what was tested:
  - N ∈ {20, 40, 100};
  - $h$ normalised by its true sup norm on the closed unit disc, $3000\varepsilon_N$, computed from $2^{14}$ points of the
    unit circle;
  - three types of $h$: constants $e^{i\theta}$, and Blaschke factors $e^{i\theta}(z-a)/(1-\bar az)$ vanishing at the
    model saddle $a$ on the positive axis (Taylor polynomial of degree N + 60), each with $\theta=2\pi j/8$, $j=0,\dots,7$;
    and three random polynomials of the Table 1 type;
  - zeros found by Newton's method, with the count N + 1 checked;
  - success criterion: the saddle lies in $\omega^k\phi(Q)$, and its two separatrices end at the zero $o$ of smallest
    modulus and at the zero near $r\omega^k$; whether $0\in B(o)$ is not tested.

  The paragraph then reports the results (table below) and the explanation of the N-dependence: a constant moves the
  central zero to modulus about $s\,r/(100N)$. It concludes that the factor 3000 is specific to N = 100, that these are
  numerical observations only, and that for N = 100 they indicate that $\varepsilon_N$ is conservative.
- New l.499, caption of Table 1: "where $h$ is one random polynomial per column with $\sum_k|h_k|=s\,\varepsilon_N$, so that
  $\sup_{|z|\le1}|h|\le s\,\varepsilon_N$ (`sim_flower.txt`)".
- New script `code/stress_flower.py` with output `code/stress_flower.txt` (about 19 minutes on one core).
  - Part 1 regenerates the six Table 1 perturbations from the same random stream. Their true sup norms are 0.328, 0.320,
    0.263, 0.254, 0.270 and 0.227 times $s\varepsilon_N$, and their maxima on $|z|=0.47$ are 0.0207, 0.0304, 0.0087, 0.0143,
    0.0079 and 0.0094 times $s\varepsilon_N$.
  - Part 2 is the stress test. The number of saddles counted as successes, with s = 3000 and true sup norm normalisation:

| N | constants, θ = 2πj/8, j = 0..7 | Blaschke at the saddle, θ = 2πj/8, j = 0..7 | random, 3 draws |
|---|---|---|---|
| 20 | 3, 4, 4, 4, 4, 4, 4, 4 of 20 (all break; \|o\| = 0.49) | 2, 2, 10, 20, 20, 20, 10, 2 of 20 (5 break) | 20, 20, 20 of 20 |
| 40 | 40 of 40 for all 8 (\|o\| = 0.375) | 40, 32, 35, 40, 40, 40, 35, 32 of 40 (4 break) | 40, 40, 40 of 40 |
| 100 | 100 of 100 for all 8 (\|o\| = 0.150) | 100 of 100 for all 8 | 100, 100, 100 of 100 |

  This confirms auditor 2's finding that some perturbations with true sup norm $3000\varepsilon_N$ break the configuration
  at N = 20 and N = 40, and that none of the tested ones does at N = 100.
- `sim_flower.py` was re-run unchanged (3 min 25 s). All six counts are identical to `sim_flower.txt` (30/30, 60/60 and
  100/100 four times), and only the timings differ, by 1 s, so `sim_flower.txt` is kept unchanged.

### Audit 2, R3, and audit 1, item 6 (old l.69): the description of the omitted passage is incomplete
**Request.** Say that the omitted part of the quotation includes the sentence of NSV beginning with "Clearly", which
Lemma 2.1 corrects.
**Change.** New l.69: "We quote the definitions and the question that we address. The omitted passage begins with the
sentence ``Clearly, $N_z$ equals the number of saddle points of the potential $U$ connected with the sink $a_z$ by gradient
curves''. This fails when two saddles are connected with $a_z$ and with the same other sink, which happens with positive
probability, as shown in the companion paper [Iva, §1.4]; Lemma 2.1 below, taken from [Iva], is the corrected statement.
The rest of the omitted passage concerns the mean of $N_z$, which is also a subject of [Iva]." The quoted sentence was
checked against `data/src/P037/section12.tex`, l.52–53, and the claim against `paper/gef-basins/main.tex`, §1.4 (l.145–158).

## Optional suggestions

| item | request | action |
|---|---|---|
| audit 1, item 3, and audit 2, O2 (old l.507) | $\log(1.7\cdot10^{-5})=-10.98$, not $-10.96$; give the unrounded estimate and the standard error | **Applied**, new l.509: "$1.736\cdot10^{-5}$; the last value comes from $20$ of the $1{,}152{,}023$ zeros examined and has standard error $0.39\cdot10^{-5}$"; "$-10.96$, the last with standard error about $0.22$"; second differences "about $-1.8$ and $-1.7$, the latter uncertain by about $\pm0.2$". Values from `paper/gef-basins/code/montecarlo/analyze_output.txt`, l.11 (P(N > 5) = 1.736e-05 ± 3.9e-06, 20 zeros). |
| audit 1, item 4 (old l.118) | Lemma 4.1 gives only a lower bound for the probability | **Applied**, new l.118: "The GEF lies in such a neighbourhood of a multiple of $g$ with probability at least $\exp(-\frac12N^2\log N-4N^2)$ (Lemma 4.1). To leading order this is the cost, found by Krishnapur [Kri06], of having $N+1$ zeros in a disc of fixed radius (Remark 4.3)." |
| audit 1, item 5 (old l.49) | the abstract's "$-C$" versus "$-\log C$" in (1.2) and Section 7 | **Applied**, new l.47 and l.49: "We prove that, for absolute constants $c,C>0$," and "$c\sqrt N(\log N)^{3/2}-\log C$". |
| audit 1, item 6 (old l.69) | mention the sentence beginning with "Clearly" | Applied together with R3 (above). |
| audit 1, item 7 (old l.173) | add that the proof of NSV Theorem 1.4 bounds the event by measurable events $\Omega_j$, $\Omega_*$ | **Not applied.** In NSV §6 the event $\Omega_j'$ is defined through the Lebesgue measure of the set of parameters $t$ with $\omega\in\Omega_j(t)$ (`data/src/P037/section6_c.tex`, l.334–335), and we have not verified its measurability. The existing sentence only says how (LC) is read (for the outer probability) and was accepted by both audits. |
| audit 1, item 8 (old l.522, (M1)) | cite Haimi–Odelius–Romero, arXiv:2510.06821, as context | **Applied**, new l.524: "Haimi, Odelius and Romero [HOR25] showed that the second factorial moment of the number of saddles in a disc of radius $\rho\in(0,1)$ is of order $\rho^7$, a strong local repulsion consistent with this analogy; this concerns pair correlations in small discs, not large deviations, and does not give (M1)." Checked against the preprint: (1.8), (1.17), (1.19) and (6.13). There $\mathcal N^{c,+}_\rho$ counts the saddle points of $e^{-|z|^2/2}|G|$, which are the saddles of $U$. New bibliography entry [HOR25] at new l.540–541. |
| audit 2, O1 (old l.536, l.545) | add publishers | **Applied for [HKPV09]** (new l.538: "Amer. Math. Soc., Providence, RI, 2009"). **Not applied for [NS10]**: the suggested publisher is a commercial company, and the writing rules for this paper exclude company names outside the acknowledgment. The entry already identifies the volume, place, year and pages. |
| audit 2, O3 (old l.501) | say which bound for $\lvert E\rvert$ Part B uses | **Applied**, new l.503: "and with the factor $\lvert1-P\rvert$ in place of $1+\lvert P\rvert$ in the bound for $\lvert E\rvert$, which is legitimate since $E=(zh'-h(1-P))/f$". Checked in `code/check_constants.py` (function `Ebound`, l.160). |
| audit 2, O4 (old l.422, Remark 4.2(i)) | the normalised excess tends to $2\log2-\frac14\approx1.136$ | **Applied**, new l.422: "by $1.206N^2$ at $N=10^6$ ... Since $m-N\sim2N\log2/\log N$, Stirling's formula shows that the excess divided by $N^2$ tends to $2\log2-\frac14\approx1.136$ as $N\to\infty$, slowly, with a correction of order $1/\log N$." The value at N = 10⁶ is also added in Section 6 (new l.505). `code/lemmaG_check.py` now includes N = 10⁶ (m = 1099996, 1.2058, as auditor 2 found) and prints the limit 1.1363. All earlier values are unchanged; only the width of the N and m columns changed. |

## Files

| file | md5 before | md5 after |
|---|---|---|
| `main.tex` (555 → 560 lines) | `c8ace7e10a4cf475d52e85f1d2f6993f` | `c07ae1ea89dd331f0809ebce532eda1e` |
| `main.pdf` (13 → 13 pages) | `5c9a6849253170cb0e41b04a0f1e760d` | `ff190abec22d2e35337714e3265b263e` |
| `code/lemmaG_check.py` | `8d5bf51e6ef3e3e579aa976fe79f1b98` | `ea1badcc7eb074df1b0d9e7db0c59968` |
| `code/lemmaG_check.txt` | `10f2bcb94f7e9aa8e7092f8d13888b19` | `53a26b37ba0b262fee9aa455220a25ca` |
| `code/stress_flower.py` | (new) | `0f763716600bfc2c8a44caa45c321483` |
| `code/stress_flower.txt` | (new) | `581567a40daef3d64449cb2d15f87709` |

`STATUS.md` was updated and `REVISIONS.md` is new. All other files are unchanged (their md5s were checked against those
recorded before the revision): `code/check_constants.py`, `code/check_constants.txt`, `code/margins.py`, `code/margins.txt`,
`code/sim_flower.py`, `code/sim_flower.txt`, `code/figure_flower.py`, `code/fig_flower.pdf`, `code/fig_flower.txt`, and the
two audit reports.

## Compilation

- `pdflatex` was run three times in `paper/basin-tails/`. The log has no warnings, no undefined references or citations,
  and no overfull or underfull boxes. `latexmk -c` then removed the auxiliary files.
- `main.pdf` has 13 pages. Its metadata gives the title and the author line "Curated by Paata Ivanisvili"; the Creator and Producer fields are
  empty.
- `pdftotext` checks:
  - no unresolved references ("??");
  - the required acknowledgment sentence occurs once, as the last line before the references, and also only once in
    `main.tex` (l.533);
  - no other company, product or software-agent names occur in the PDF text, `main.tex`, `code/`, `REVISIONS.md` or
    `STATUS.md`.
- Code was run with one BLAS thread per process, at most two processes at a time: `stress_flower.py` (18 min 44 s),
  `sim_flower.py` (3 min 25 s, re-run for confirmation) and `lemmaG_check.py` (0.5 s). `__pycache__` was removed.

## Author line (owner's instruction, 2026-12-06)
- The author line (`\author`) and the PDF author metadata now read exactly "Curated by Paata Ivanisvili" (no affiliation, address or e-mail); citations of the project's companion papers use the same form. Earlier mentions of the author in this file describe the state at that time. No mathematics or other text changed.

## Version 1.1 (02:15 PT, 22 December 2026): the upper bound for the probability has been improved; the paper stays FINAL

Reason: order of the coordinator of 22 December 2026, 02:09 PT (Section 4 of `catalog/recheck/paper_credit_updates_E.md`); `targets/basin-counts-chains/AUDIT.md`; sheet N066.

1. Version line on the first page.
   - Old: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`
   - New: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}
\date{Version 1.1, 22 December 2026}`
2. Abstract, last sentence.
   - Old: `The order of decay remains open, and we discuss which estimates would narrow the gap.
\end{abstract}`
   - New: `The order of decay remains open, and we discuss which estimates would narrow the gap. The upper bound for the probability has been improved since, to $Ce^{-cN}$ (see the note in Section~\ref{sec:gap}).
\end{abstract}`
3. Section 1.2, after the display with the two orders.
   - Old: `Determining it remains open; see Section~\ref{sec:gap}.`
   - New: `Determining it remains open; see Section~\ref{sec:gap}. (Note added in version~1.1, December 2026: Theorem~2 has been improved since, to $\P(N_0\ge N)\le Ce^{-cN}$; see the note in Section~\ref{sec:gap}.)`
4. Section 7, dated note after the first paragraph.
   - Old: `Nothing in this section is used elsewhere, and the statements labelled heuristic are not proved.`
   - New: `Nothing in this section is used elsewhere, and the statements labelled heuristic are not proved.

\emph{Note added in version~1.1 (December 2026).} Theorem~2 has been improved since: there are absolute constants $C,c>0$ such that $\P(N_0\ge N)\le Ce^{-cN}$ for all $N\ge1$ \cite{N066}. So $cN-\log C\le\gamma(N)\le\frac12N^2\log N+4N^2$ for $N\ge100$. The order of $\gamma(N)$, and even the power of $N$ in it, is still unknown. The proof uses neither (M1) nor (M2) below. It shows that, except with probability at most $Ce^{-cm}$, the following holds: every compact connected set that meets $[0,1]^2$ and has a point to which each of its points is joined by at most two gradient curves meets fewer than $m$ of the unit squares whose vertices have integer coordinates. This gives (M2) with $\alpha=1$, because almost surely every point of $\overline{B(a_0)}$ is joined to $a_0$ by at most two gradient curves. The rest of this section is the text of version~1, up to one reference to this note.`
5. Section 7.3, first sentence.
   - Old: `This dichotomy suggests two estimates, neither of which we can prove.`
   - New: `This dichotomy suggests two estimates, neither of which is proved in this paper; for (M2) see the note at the beginning of this section.`
6. Bibliography, new entry.
   - Old: `\bibitem[NS10]{NS10}`
   - New: `\bibitem[N066]{N066}
Curated by Paata Ivanisvili, \emph{Tails of the number $N_z$ of neighbouring basins}, problem sheet N066 (with proof) of a collection of open problems found in the papers of F.~Nazarov, December 2026.

\bibitem[NS10]{NS10}`
7. Acknowledgments: standard acknowledgment sentence, `The proofs in this paper were generated using Grok Bot using Grok Build.`

No theorem, proof or number of a statement changed.

md5: `main.tex` 389fc87dbae404533fbd8555546e485d, `main.pdf` 99988a1a3b128f3223f35b314ddeda28. Build: pdfTeX (TeX Live), four runs of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex` in a scratch directory; no warnings, no undefined references, no overfull or underfull boxes; only `main.tex` and `main.pdf` were copied here. No git command that writes was run.

## Version 1.2 (19:35 PT, 22 December 2026): both bounds have been improved since; the paper stays FINAL

1. `main.tex`, line 42
   - Old:
```
\date{Version 1.1, 22 December 2026}
```
   - New:
```
\date{Version 1.2, 22 December 2026}
```
2. `main.tex`, line 52
   - Old:
```
… which estimates would narrow the gap. The upper bound for the probability has been improved since, to $Ce^{-cN}$ (see the note in Section~\ref{sec:gap}).
```
   - New:
```
… which estimates would narrow the gap. Both bounds have been improved since, for large $N$, to $e^{-CN^{7/5}}\le\P\{N_z\ge N\}\le Ce^{-cN}$ (see the notes in Section~\ref{sec:gap}).
```
3. `main.tex`, line 114
   - Old:
```
… open; see Section~\ref{sec:gap}. (Note added in version~1.1, December 2026: Theorem~2 has been improved since, to $\P(N_0\ge N)\le Ce^{-cN}$; see the note in Section~\ref{sec:gap}.)
```
   - New:
```
… open; see Section~\ref{sec:gap}. (Note added in version~1.1 and revised in version~1.2, December 2026: for large $N$ both theorems have been improved since, to $e^{-CN^{7/5}}\le\P(N_0\ge N)\le Ce^{-cN}$ \cite[Theorem~2]{Iva2}; see the notes in Section~\ref{sec:gap}.)
```
4. `main.tex`, line 516
   - Old:
```
… $a_0$ by at most two gradient curves. The rest of this …
```
   - New:
```
… $a_0$ by at most two gradient curves.

\emph{Note added in version~1.2 (December 2026).} For large $N$ Theorem~1 has been improved as well: there is an absolute constant $C>0$ such that $\P(N_0\ge N)\ge e^{-CN^{7/5}}$ for all $N\ge1$ \cite[Theorem~2]{Iva2}. So $cN-C\le\gamma(N)\le CN^{7/5}$ for all $N\ge1$, with absolute constants $C,c>0$. In the configuration behind the new bound the $N$ saddles and the zeros of the $N$ neighbours lie at the forks of a binary tree of curves that starts at $a_0$ and is contained in a region of area $O(N)$. The paper \cite{Iva2} also contains a complete proof of the upper bound $Ce^{-cN}$. The rest of this …
```
5. `main.tex`, line 516
   - Old:
```
… the text of version~1, up to one reference to this note.
```
   - New:
```
… the text of version~1, up to two references to these notes.
```
6. `main.tex`, line 527
   - Old:
```
… this paper; for (M2) see the note at the beginning …
```
   - New:
```
… this paper; for (M2) see the first note at the beginning …
```
7. `main.tex`, line 535
   - Old:
```
… weakly favour quadratic growth for small $N$.
```
   - New:
```
… weakly favour quadratic growth for small $N$. (Note added in version~1.2: for large $N$ such configurations are cheaper than the flower, by the second note at the beginning of this section. So $\gamma(N)\asymp N^2\log N$ is excluded, while $\gamma(N)=N^{1+o(1)}$ is not.)
```
8. `main.tex`, line 551 (inserted)
```
\bibitem[Iva2]{Iva2}
Curated by Paata Ivanisvili, \emph{Tail estimates for the basins of the gradient flow of a Gaussian entire function}, companion paper, 2026.
```

No theorem, proof or number of a statement changed. `main.tex` md5 `2c5981ac8a2d2340f6144a05aa16a2cc`, `main.pdf` md5 `e5e887532f6bfc1db9f84a3028a78219`, 14 pages.
