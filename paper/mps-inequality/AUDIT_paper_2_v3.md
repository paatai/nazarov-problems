# Paper audit 2 — `paper/mps-inequality/`, version 3

Auditor 2 (independent; no other auditor's report was read). Version 3 = source commit `203415e0`;
`main.tex` md5 `bd1c0749388303e61019a762d4ab8ed1`, `main.pdf` md5 `899a7bed5df4c89738b546a7c994ba01` (both verified).
Scratch code and text outputs: `paper/mps-inequality/code_audit2_v3/`.

## Verdict: PASS WITH FIXES

The new Section 7 is correct. I derived the key estimates before reading each proof and found no mathematical error in
Lemmas 7.1–7.4, Proposition 7.5(a)–(e), Theorems G and H, Corollary I or Remark 7.10. Every reused lemma is cited by the
right number and its hypotheses hold. All six explicit constants are verified in interval arithmetic: 66.46, 105.81,
272.68 and 335.09, and 166.82 and 583.66 in Remark 7.7. The stated parameters are optimal to the digits shown. The
build is clean (25 pages) and the formalities are exact.

Five fixes are required. Four are statements that are false or contradicted by the shipped logs: the threshold in
Remark 7.7, one sentence on Nazarov's theorem in Remark 7.8 (read literally, it presupposes C(1) = 0), the growth rate in
Remark 7.9, and one gap range in Section 8.6. The fifth is the three unshipped JSON inputs of `dense_C.py` and
`free_check.py`; shipping them was tested and makes `free_check.py` reproduce its log byte for byte.

## Required fixes

Every old text below occurs exactly once in `main.tex` (checked).

### R1. Remark 7.7 (`rem:audited`): the cruder proof's threshold is below 0.0106

The cruder proof needs inf over η and ε of ρ₀' = 8κ_Mη + 4ε + κ(7 + 2log2 + 12log(1/ε) + 4log²(1/ε)) to be less than 1.
That holds exactly for κ < 0.0105985139…, with ε* = 0.08424. At κ = 0.0106 the infimum is 1.000093 > 1 (`a2_remarks.txt`).
The script `kappa_max.py` prints `0.010599`, which is this threshold rounded up; the paper then rounds it up again to 0.0106.
So "applies for κ < 0.0106" is false for κ from 0.0105985… up to 0.0106.

- Old: `and it applies for $\kappa<0.0106$`
- New: `and it applies for $\kappa<0.010598$`

### R2. Remark 7.8 (`rem:class`): what Nazarov's theorem gives

Read literally, "Nazarov's theorem … give[s] only constants that tend to 0 as N → ∞" asserts C(1 + δ_N) → 0. By the
paper's own Proposition 1.1(c), C(1 + δ_N) → C(1), so the sentence presupposes C(1) = 0, the open question. The right
statement is that Nazarov's theorem gives C(1 + δ_N), whose limit C(1) is not known to be positive, while the explicit
bound of [JS] does tend to 0.

- Old: `and Nazarov's theorem and the bound $C(1+\delta)\ge c\,\delta^{15/2}$ of \cite{JS} give only constants that tend to $0$ as $N\to\infty$`
- New: `and Nazarov's theorem gives only $\rho\ge C(1+\delta_N)$, where $1+\delta_N$ is the smallest gap; by Proposition~\ref{prop:reduction}(c) this tends to $C(1)$, which is not known to be positive, and the bound $C(1+\delta)\ge c\,\delta^{15/2}$ of \cite{JS} tends to $0$ as $N\to\infty$`

### R3. Remark 7.9 (`rem:twcutoffs`): the uncut leakage does not grow like (κ/2)log²m

The shipped log `twisted_sets/growth_alt.txt` gives 0.44017, 0.56791, 0.70750, 0.85713, 1.01482, 1.17848 and 1.34599 for
m = 32, …, 2048. The increments per doubling of m are 0.128, 0.140, 0.150, 0.158, 0.164 and 0.168, and they flatten:
their differences fall from 0.012 to 0.004. For (κ/2)log²m with κ = 1/20 the increments grow linearly, from 0.132 to
0.252, and the ratio of the data to (κ/2)log²m drifts from 1.47 down to 0.93.

I recomputed the leakage with my own code (`a2_growth.py`). It uses a different method from the blind's: a block-wise
real lift (Lemma 7.1) with a Taylor shift, so that every pairing is an exact FFT at integer frequencies. It reproduces
`growth_alt.txt` to all five digits for every m from 32 to 2048. Extended past the shipped range, it gives 1.51523,
1.68421 and 1.85125 at m = 4096, 8192 and 16384, with increments 0.1692, 0.1690 and 0.1670. The increment has peaked
and is now falling, so the growth is at most linear in log m, while (κ/2)log²m is 1.73, 2.03 and 2.35 there. With the
cutoffs the values stay between 0.212 and 0.236 up to m = 16384. "Roughly like (κ/2)log²m" is therefore contradicted by
the log as a description of the growth. (The *bound* does grow like (κ/2)log²R, as the remark correctly
says; `a2_leak.txt` confirms that the uncut sum is ½log²y + O(log y).)

- Old: `roughly like $\frac\kappa2\log^2m$ with $\kappa=\frac1{20}$`
- New: `growing by $0.13$ to $0.17$ per doubling of $m$, more slowly than $\frac\kappa2\log^2m$ with $\kappa=\frac1{20}$`

### R4. Section 8.6, density-one family: one gap lies outside [1.5, 1.8]

`large_search/log_dense.txt`, line `N=256 V=8.00`, reports `#gaps>1.01=6` with sizes 1.613, 1.716, 1.755, 1.751, 1.644
and **1.472**. The six excesses sum to 3.951, which matches the reported total twist 3.952. So "gaps of size between 1.5
and 1.8" is contradicted by the log.

I reran `dense_C.py dense`, which is self-contained and took 668 s under load; its summary lines are identical to
`log_dense.txt`. From its JSON output I listed every gap above 1.01 (`a2_dense_gaps.txt`). For N = 64, 128, 256 there are
9, 8 and 6 such gaps, with sizes 1.530–1.776, 1.548–1.764 and 1.472–1.755.

- Old: `gaps of size between $1.5$ and $1.8$`
- New: `gaps of size between $1.47$ and $1.78$`

### R5. Code: ship the JSON inputs of `dense_C.py` and `free_check.py`

`large_search/dense_C.py` in mode `free` reads `../code_A/cont_N128.json`. It is the generator of Table 4, cited in
Section 8.6. `large_search/free_check.py` reads `../code_C/out_free.json` and `fft_int.json`. It is the "independent
code" behind the Section 1.7 claim that the audit "reproduced the main numerical values of Section 8.6 with independent
code". None of these files ships with the paper, so neither script can run from `code/`. All three exist in the repository:

| file to add to `paper/mps-inequality/code/large_search/` | source | md5 |
|---|---|---|
| `cont_N128.json` | `targets/mps-inequality/code_A/cont_N128.json` | `283f28226740fa8b667b64a81d35f3b6` |
| `out_free.json` | `targets/mps-inequality/code_C/out_free.json` | `0ba10c36ee3ccd9c642f9a810cf95884` |
| `fft_int.json` | `targets/mps-inequality/code_hostile_C/fft_int.json` | `3a4f699b1651364e70bc101524957914` |

Then make these line edits:

- `code/large_search/dense_C.py`, line 63:
  - Old: `    d = json.load(open('../code_A/cont_N128.json'))`
  - New: `    d = json.load(open('cont_N128.json'))`
- `code/large_search/free_check.py`, line 32:
  - Old: `    d = json.load(open("../code_C/out_free.json"))`
  - New: `    d = json.load(open("out_free.json"))`
- `code/large_search/free_check.py`, line 1 (docstring):
  - Old: `(code_C/out_free.json, sec. 2.4(i))`
  - New: `(out_free.json, written by dense_C.py in mode "free")`
- `code/large_search/export_free.py`, line 3 (docstring):
  - Old: `The input is the JSON output out_free.json of dense_C.py (mode "free"), which is not stored with the paper.`
  - New: `The input is the JSON output out_free.json of dense_C.py (mode "free"), stored in this directory.`

I tested this in a scratch copy. With the three files and the line-32 edit, `free_check.py` runs in 61 s and regenerates
`free_check.txt` byte for byte. `dense_C.py free` loads the file and runs; it is a long search, so I did not run it to
completion. The shipped `configs/mps_N128.txt` is the same configuration as `cont_N128.json` (λ to 5e-13, a to 2e-12),
so the start of the continuation is the configuration of Table 1, as the paper says. No change to `main.tex` is needed
for R5.

If the authors prefer removal to shipping, they must (a) delete `free_check.py` and `free_check.txt`, and (b) in
Section 1.7 replace `The audit also verified the exact statements of Remark~\ref{rem:endpoint} and reproduced the main
numerical values of Section~\ref{sec:large} with independent code.` by `The audit also verified the exact statements of
Remark~\ref{rem:endpoint}.`. For `dense_C.py` they would also have to say in Section 8.6 that its input is not supplied.
Shipping is simpler and keeps every claim.

## Optional suggestions

1. **Lemma 7.2 (`lem:kadec`).** Section 1.7 credits "the classical perturbation argument of Paley and Wiener" without a
   reference. The proof is complete, so none is needed, but a pointer would help, for example R. M. Young, *An
   Introduction to Nonharmonic Fourier Series*, or Paley–Wiener, *Fourier Transforms in the Complex Domain* (1934).
2. **`twisted_sets_indep/kappa_max.py`.** Print the threshold with more digits (0.0105985) or rounded down, so that its
   output cannot be read as an admissible bound.
3. **Remark 7.11.** The closing sentence "Values are rounded to the digits shown" does not cover the "at most" values.
   These are rounded up (sup norm 5.854, written as 5.86; downward leakage 0.2707, written as 0.28), which is correct for
   upper bounds. Consider "upper bounds are rounded up, other values to the nearest digit".
4. **`free_check.py`.** Its log has `nan` integer references for N = 192 and 384, because `fft_int.json` lacks them. The
   values are in `int_refs.txt` and `configs/int_N*.txt`, which the script could read.
5. **Remark 7.9.** Extending `growth_alt.py` to m = 4096 and 8192 (a few minutes on a 2^20 grid) would document the
   levelling of the increments that R3 describes.
6. **Lettering.** The jump from E to G (`\setcounter{lthm}{6}`) may puzzle readers. A footnote would explain it, or the
   counter could be left alone.

## What I checked

**Theorem G (independent proof, explicit constant).** I re-derived Lemma 7.1, Lemma 7.2, Lemma 7.3 (with factor
A = 2^{πκ/2}) and Lemma 7.4. Lemma 7.4 has two parts: Φ(s,δ) ≤ min{1/s, 1/(δs(s+1))}, and Ψ_ε(y) ≤ S(ε). I then
re-derived Proposition 7.5(a)–(e) and the proof of G, with c_G = (1 − ρ₀)/E_η and ρ₀ = 4Aβ + κS(ε). Interval arithmetic
(`a2_constants.txt`): at κ = 10⁻³, η = 0.0332, ε = 0.0076, I get ρ₀ = 0.5391989296 and 1/c_G = 66.45654820 ≤ 66.46. At
κ = 5·10⁻³ I get 1/c_G = 105.8046315 ≤ 105.81. A floating-point optimum is 66.45643, so the parameters are optimal to the
digits shown. At κ = 10⁻² I get 180.91 and 455.16 ("about 1/181 and 455"). As κ → 0 the limits are 55.629 and 260.068
(the paper's 55.63 and 260.07). The threshold κ₀ is 0.0336030 (the paper's 0.03360…).

**Theorem H and the endpoint cutoffs.** I checked the leakage from outside the segment: upward via L_up(ε), downward via
L_down', and the twist leakage through the cutoffs. With the cutoffs φ_j = v_{δ_j}, the lower-piece leakage is at most
κS(ε)/R(γ) uniformly in N. `a2_leak.py` evaluates Ψ_ε(y) with the exact Φ. It stays well below S(ε): 40.95 against 63.28
at ε = 0.0076 for y ≤ 8192, where the large-y limit is at most 49.09. Without cutoffs the sum is ½log²y + O(log y),
confirming the remark's κ log² growth *of the bound*. The actual pairings were checked as described under R3. At
κ = 10⁻³, η = 0.0163, ε = 0.1194 I get C_H = 272.6701791 ≤ 272.68, and at κ = 5·10⁻³ C_H = 335.0843596 ≤ 335.09. All
intermediate values match the paper: E_η = 61.85, ρ₀ = 0.5805, κS = 0.01934, L_up = 24.467 and L_down' = 1.799.

**Corollary I.** The counting over the fast gaps is correct, and so is the Ingham refinement in Remark 7.6. The
hypothesis a ≠ 0 is needed only in the "consequently" part, and it is stated there.

**Reused results.** Section 7 cites Lemmas 6.1–6.6, Proposition 6.7, (6.1), (1.2), Theorem D and Remarks 1.3 and 6.8.
The numbers match the compiled `main.aux`, and each use satisfies the lemma's hypotheses. The two citations new in v3 are
[JS] for C(1+δ) ≥ cδ^{15/2} and [JS, §2.2] for Ingham's L² counterexample. Both agree with the v2-audited text in Section
1.2 and Remark 4.5. The Gram-matrix discussion after Question 9.3 is also correct: by Hilbert's inequality the
off-diagonal norm is at most |sin πβ|, the log gives 0.7614 at length 2048, and the Gram matrix is at least 1 − |sin πβ|.

**Remarks 7.7, 7.10, 7.11** (`a2_remarks.txt`).
- Remark 7.7: replacing A by √2 in 4Aβ gives 8κ_Mη + 4ε, consistent with the description. At the constructor's parameters
  I get 1/c_G' = 166.8134285 ≤ 166.82 and C_H' = 583.6508785 ≤ 583.66, which are also the optima. The threshold is R1.
- Remark 7.10 (Lemma M): (ii), (iii) and the formula for |A_γ(w)| check numerically. So does the Laplace transform behind
  A_γ. F'' changes sign once, at 0.2156311 (2x = 0.4312623). For τ = 1 the minimum is 3.4362214 at γ = −0.3704 and 1.3704,
  and the value at ½ is 3.6240778. Mellin ratios: 0.9526 and 0.0684 (`log_mellin.txt`), and `mellin_C.py` does use
  j + c log(j+10). The interpretation is labelled heuristic.
- Remark 7.11: the numbers match `dual_twisted_check.txt`. Relative errors span 0.0373–0.1586. Sup norm 5.854, against
  E_η = 61.85. Lower-piece leakage 0.00881 against κS = 0.0193. Upward and downward leakages 0.8091 and 0.2707, against
  24.47 and 1.842. They also match `twist_sums_check.txt` (177 values of y ≤ 2^15) and `dual_indep_ratios.txt` (57 cases;
  ratio 0.2492 ≤ 0.25 to ρ₀, 0.1109 ≤ 0.111 to ρ₀'). I recomputed ρ₀ = 1.8166 and ρ₀' = 4.0807 by hand for the extreme
  case κ = 0.05, η = 0.03, ε = 0.1.

**Numerics and reruns.** I reran the following in a scratch copy under `/tmp`:
- all of `twisted_sets/`, `twisted_sets_indep/`, `protected_runs/` and `protected_runs_indep/`;
- `two_block_direct/constants.py`, `check_constants.py`, `hardy_family.py` and `verify_tables.py`;
- in `large_search/`: `gram_junction.py`, `fit_free.py`, `verify_free.py`, `int_refs.py`, `dense_C.py dense`, and
  `free_check.py` with the R5 fix.

Results are in `code_audit2_v3/a2_rerun_compare.txt`. Every regenerated output equals the shipped log, ignoring timing
fields. The one exception is `twisted_sets_indep/dual_indep.txt`, where one quadrature value differs in its imaginary part
at the 10⁻¹⁹ level (round-off).

Not rerun: the searches and optimizers (`search.py`, `continuation.py`, `families.py`, `integer_coeffs.py`,
`littlewood.py`, `two_block.py`, `delta_profile.py`, `dd_margin.py`, and `large_search/fam_C.py`, `fft_opt.py`,
`mellin_C.py`, `dense_C.py free`), the exporters, and the libraries `core.py` and `ccore.py`.

Section 8.6 matches the logs, except R4:
- Table 4 matches `verify_free.txt`, recomputed from `configs/`.
- Fits: 0.4859, 0.4170 and 0.3934 (`fit_free.txt`).
- Bounded gaps: `ratio_dil` ≥ 0.9990, and 0.7107 and 0.6914 at G = 1.5.
- Density one: 0.7383, 0.7675 and 0.7807.
- Runs of 8: 0.8399–0.9776. Dyadic runs: 0.8571–0.9314. Interleaved cosets: 0.8760, 0.8623, 0.8526, 0.8488.
- Dyadic FFT runs: all six ρ values and ratios.
- Smallest 1-separated family ratio: 0.6700, a dilation.

**Scope and open problems.** I found no overclaim. The abstract and the opening of Section 1 ("The question in
parentheses is open … We do not answer it in general") keep Nazarov's question open. Theorems G and H are stated for 0 ≤ κ ≤ 10⁻³, and their
constants are monotone in κ. Remark 7.6 adds values for κ = 5·10⁻³ and 10⁻², says that the method needs
κ < κ₀ = 0.03360…, and makes no claim beyond that. Questions 9.1–9.4 and the discussion after Question 9.3 are accurate:
heuristics are labelled, and "We have not carried this out" is said. The only scope inaccuracy is R2.

**Bibliography.** All 12 items are cited ([Zy] once, at line 285). The list is unchanged from the audited v2, and the
data are plausible.

**Formalities.** The author line is exactly "Curated by Paata Ivanisvili" (`\NoCaseChange`), as are `pdfauthor` and the
running heads. Creator and Producer are empty. The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents.", and it is the only place company names occur, in `main.tex` and in the new code directories. Build:
three `pdflatex` passes in `/tmp/a2v3_build` with no warnings, no undefined references and no over- or underfull boxes.
The result has 25 pages, and its text is identical (`pdftotext` diff) to the shipped `main.pdf`.

## Confirmation round (version 3, revision 1)

**Verdict: FAIL.** There is one required fix, C1 below: one phrase in the credits of §1.6. All other changes are
correct. With C1 applied and nothing else changed, the paper passes.

**Inputs.** Source commit feb9f588. `main.tex` has md5 660a188a35c4644ea7ba749ef1f70f49 and `main.pdf` (working tree) has
md5 90f3fd73ded31c02b77b1a2d9be3afbd, as stated.

**Nothing else changed.** `git diff 203415e0 feb9f588 -- paper/mps-inequality/main.tex` changes eight source lines, all
of them text. They are the abstract (line 45), the credits in §1.6 (207), the proof of Lemma 7.1 (648), the text after
Lemma 7.3 (674), Remarks 7.7, 7.8 and 7.9 (787, 791, 795) and §8.6 (921). No macro, label, equation or theorem statement
changed.

**My fixes are resolved.**
- R1, R2 and R3: each new string occurs exactly once in `main.tex`, and each old string does not occur.
- R4: §8.6 now reads "gaps of size between $1.47$ and $1.78$", inside the other auditor's longer sentence. This agrees
  with `a2_dense_gaps.txt`.
- R5: `cont_N128.json`, `out_free.json` and `fft_int.json` are in `code/large_search/` (md5 283f2822…, 0ba10c36…,
  3a4f699b…). The edits in `dense_C.py` (line 63), `free_check.py` (line 32 and the docstring) and `export_free.py` (the
  docstring) are exactly as specified. I made a `git archive` copy of feb9f588 under `/tmp/a2v3r1`, which contains only
  committed files. There, `python3 free_check.py`, run in `code/large_search/`, rewrote `free_check.txt` byte-identical
  to the committed file (empty `diff`, 15 s).

**The other changes introduce no error, except the credits clause.**
- Lemma 7.1 and the text after Lemma 7.3: "$\le\kappa\log2$" and "at most $\kappa\log2$" are correct. We have
  $|\sigma_{q'}-\sigma_q|\le\kappa\log(x_{q'}/x_q)\le\kappa\log2$ because $x_{q'}<2^{j+1}\le2x_q$. The midpoint then
  gives $|\tau_\gamma|\le\frac12\kappa\log2$, as the lemma states. All bounds are non-strict, so $\kappa=0$ is covered.
- Abstract: "the drift may be unbounded" is accurate, since the hypothesis allows both bounded and unbounded drift.
- §8.6 matches `log_mellin.txt`. The rows `N=  64 s=2 kappa=-1.00 minGap=1.913 rho_opt=0.32153 ratio_int=0.6597` and
  `N= 256 s=2 kappa=-1.00 minGap=1.913 rho_opt=0.26892 ratio_int=0.6072` give 0.660 and 0.607. In `mellin_C.py` these
  are the sets $\lambda_j=2j-\log(j+10)$, since $j_0=\max(1,10|\kappa|)=10$. Their gaps
  $2-\log\frac{j+11}{j+10}$ lie in $[1.913,2)$, inside the stated $[1.91,2)$.
- All other $1$-separated sets in `log_mellin.txt` have ratio at least $0.9452$. The smallest ratio in the other family
  logs is $0.6700$, for a dilation in the Sturmian experiment of `fam_C.py`. So "no ratio below $0.67$ … except" and
  "came from dilations and tapered dilations" both hold. `mellin_C.py` is shipped.
- Credits in §1.6: see C1.

**Rebuild.** I ran three `pdflatex` passes of the committed `main.tex` in `/tmp/a2v3r1_build`. There are no warnings, no
undefined references and no over- or underfull boxes. The PDF has 25 pages, its Author is "Curated by Paata Ivanisvili",
and Creator and Producer are empty. Its `pdftotext` output is identical to that of the shipped `main.pdf`. The author line
and the acknowledgment are unchanged from 203415e0. The quotation of the acknowledgment in the Formalities paragraph of the first
round had been garbled in transcription; it now reproduces `main.tex` exactly.

**Required fix C1 (§1.6, Credits; line 207).** The new clause says that the easy cases of Remark 1.3 "do not apply to the
sets of Remark~\ref{rem:class}".
- The sets of Remark 7.8 are $\{n_j+\kappa\log j\}$ for arbitrary integers $n_1<n_2<\cdots$.
- For $n_j=2j$ the set is $2$-separated, so the second easy case (Nazarov's theorem) applies to it with the
  $N$-independent constant $C(2)>0$.
- Remark 7.8 itself shows that Nazarov's theorem fails to give such a constant only when $n_{j+1}-n_j=1$ for large $j$.
  It shows that the other easy cases fail for $n_j=j$.

Restrict the clause to those sets:
- Old (occurs once): `which do not apply to the sets of Remark~\ref{rem:class}.`
- New: `which do not apply to the sets $\{j+\kappa\log j:1\le j\le N\}$ of Remark~\ref{rem:class}.`

With this change, three passes in `/tmp/a2v3r1_fix` are clean (no warnings, no bad boxes), and the PDF still has 25
pages.


## Confirmation round (version 3, revision 2)

**Verdict: PASS.**

**Inputs.** Source commit a5389306. `main.tex` has md5 2295cd4fda7e8f4e21ef5a9d6232027d and `main.pdf` (working tree) has
md5 ffcef49c0013d6266697cf208cc2abb1, as stated.

**Only change.** `git diff feb9f588 a5389306 -- paper/mps-inequality/main.tex` is one hunk that changes one line, line 207
(§1.6, credits). Replacing `which do not apply to the sets of Remark~\ref{rem:class}.` (one occurrence) by
`which do not apply to the sets $\{j+\kappa\log j:1\le j\le N\}$ of Remark~\ref{rem:class}.` in the feb9f588 file
reproduces the a5389306 file exactly. No code, script, log or data file in the paper directory changed. The other files
changed in the commit are the audit reports, `REVISIONS.md`, `STATUS.md` and `code_audit1_v3/confirm_r1.txt`.

**The fix is correct.** These are the sets $n_j=j$ of Remark 7.8. That remark shows, for $N\ge3$, that all three easy
cases of Remark 1.3 fail for them:
- They lie in no $g\Z+c$ with $g\ge1$.
- Their smallest gap is $1+O(\kappa/N)$, so Nazarov's theorem gives only $C(1+\delta_N)\to C(1)$.
- $|\lambda_j-m|\ge\kappa\log j$ for $j\le e^{1/(2\kappa)}$, which is not $O(1/j)$.

The constant from Proposition 1.1(a) also tends to $0$. So the clause is now true as stated, and it no longer covers the
$2$-separated members such as $\{2j+\kappa\log j\}$.

**Rebuild.** I ran three `pdflatex` passes of a `git archive` copy of a5389306 in `/tmp/a2v3r2/paper/mps-inequality`.
There are no warnings, no undefined references and no over- or underfull boxes. The PDF has 25 pages, its Author is
"Curated by Paata Ivanisvili", and Creator and Producer are empty. Its `pdftotext` output is identical to that of the
shipped `main.pdf`.
