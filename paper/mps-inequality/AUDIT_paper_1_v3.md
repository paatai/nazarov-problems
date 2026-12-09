# Paper audit 1, version 3: `paper/mps-inequality/`

Audited files: `main.tex` (md5 `bd1c0749388303e61019a762d4ab8ed1`, source commit 203415e0) and `main.pdf` (md5 `899a7bed5df4c89738b546a7c994ba01`, working tree, 25 pages). The audit was independent: I read no other paper auditor's report. My scratch code is in `code_audit1_v3/`.

## Verdict: PASS WITH FIXES

The mathematics of the new §7 is correct. I re-derived, line by line:
- Lemmas 7.1–7.4;
- Proposition 7.5(a)–(e);
- the proofs of Theorems G and H and of Corollary I;
- the κ = 0 reduction to Proposition 6.7.

Every reused result is cited with its §6 number (Lemmas 6.1–6.6, Proposition 6.7, (6.1), Remark 6.8), and every `\ref` resolves to the intended object. Every constant agrees with my own interval-arithmetic recomputation.

The required fixes are:
- a κ = 0 edge case in the proof of Lemma 7.1;
- a threshold in Remark 7.7 that is rounded in the unsafe direction;
- two wording errors, in the abstract and in the credits paragraph;
- two numerical descriptions in §8.6 that the shipped logs contradict;
- unshipped JSON inputs of `dense_C.py` and `free_check.py`.

All six `main.tex` fixes (eight replacements, F1–F6) were applied together in a scratch copy, and it builds cleanly (25 pages, no warnings).

## What was checked

1. **Build.** I rebuilt in `/tmp` with three pdflatex passes. There are no warnings, overfull or underfull boxes, or undefined references, and the build has 25 pages. The text of my PDF is identical to the shipped `main.pdf` (pdftotext diff). The metadata is Author "Curated by Paata Ivanisvili", with empty creator and producer.

2. **§7, line by line.**
   - **Lemma 7.1.** The telescoping \(|\sigma_{q'}-\sigma_q|\le\kappa\log(x_{q'}/x_q)\) is correct, and the \(n_q\) are integers and distinct. The κ = 0 edge case is wrong; see F1.
   - **Lemma 7.2.** The power-series argument is correct, since \(|2\pi t|\le\pi\) on I.
   - **Lemma 7.3.** \(e^{\pi\delta}=A\) with \(\delta=\frac12\kappa\log2\).
   - **Lemma 7.4.** Checked:
     - the threshold u\*, and u\* ≤ 1/5;
     - the monotonicity of the two auxiliary functions;
     - the bounds \((1+\eps^2)(1+L_\eps)\) and \(L_\eps^2/2+\pi^2/12\), using \(\int_0^{1/2}\log(1/u)/(1-u)\,du=\pi^2/12+\frac12\log^22\);
     - the second part < 2;
     - the third part ≤ 3 log 2, using \(\int_1^\infty\log(1+w)/w^2\,dw=2\log2\).
   - **Proposition 7.5(c).**
     - The three-sum decomposition is correct, Cauchy–Schwarz gives 4Aβ, and the lower pieces are bounded by Lemma 6.3 with \(|\sin\pi s|\le\pi\|s\|\).
     - Φ is monotone in δ, and \(\delta_j\ge\eps^2/x\).
     - Summing gives \((\kappa/y)\Psi_\eps(y)\le\kappa S(\eps)/y\), uniformly in N.
     - The cutoffs enter only through \(\delta_j\) and (7.1), so the leakage bound \(\kappa S(\eps)/R(\gamma)\) does not depend on N, m, ℓ, the phases or the size of the twist.
   - **Proposition 7.5(d), (e).** Part (d) reuses the proof of 6.7(c), where integrality is not used. In (e), \(T_0\le(1+\pi^2/6)/\pi=0.84191<0.8420\) and \(D<2\kappa_M\beta\).
   - **Endpoint cutoffs.** They are the cutoffs of Lemma 6.5, with the same scales as in §6. Theorem G needs no Ingham absorption because Γ = Λ.
   - **Corollary I.** The hypothesis a ≠ 0 is present in the statement and used in the proof. "Every fast gap is non-integer" is correct.

3. **Constants.** I recomputed them independently in interval arithmetic (`code_audit1_v3/constants_audit.py` and `.txt`):

   | quantity | paper | recomputed |
   |---|---|---|
   | 1/c_G(10⁻³), (η, ε) = (0.0332, 0.0076) | ≤ 66.46 | 66.456548… |
   | 1/c_G(5·10⁻³), (0.0262, 0.0285) | ≤ 105.81 | 105.804631… |
   | C_H(10⁻³), (0.0163, 0.1194) | ≤ 272.68 | 272.670179… |
   | C_H(5·10⁻³), (0.0146, 0.1166) | ≤ 335.09 | 335.084360… |
   | κ₀ | 0.03360… | 0.0336030062… (at κ = 0.0336: ρ₀ = 0.99994 < 1 with η = 10⁻⁷, ε = 0.118) |
   | κ → 0 limits | 1/55.63, 260.07 | 55.6289…, 260.0683… |
   | κ = 10⁻² | about 1/181 and 455 | 180.91, 455.16 |
   | Remark 7.7, G | 1/166.82 | 166.813429… |
   | Remark 7.7, H | 583.66 | 583.650879… |
   | Remark 7.7, range of κ | κ < 0.0106 | κ < 0.0105985… (**F2**) |
   | ρ₀, E_η, κS(ε), L_up(ε) at (10⁻³, 0.0163, 0.1194) | 0.581, 61.85, 0.0193, 24.47 | 0.58051, 61.851, 0.019336, 24.4668 |

   The parameters minimize the constants to the digits shown. The Nelder–Mead optima are (0.03316, 0.00760), (0.02616, 0.02850), (0.01627, 0.11942) and (0.01463, 0.11662).

4. **Remarks 7.6–7.11.** These agree with the shipped outputs:
   - **Remark 7.6:** the Ingham refinement is correct.
   - **Remark 7.8:** \(\Lambda\not\subset g\Z+c\) for N ≥ 3; \(|\lambda_j-m|\ge\kappa\log j\) for \(j\le e^{1/(2\kappa)}\); the arc of length \(2\kappa\log2\); and the equidistribution statement (log-density, not natural density) are all correct.
   - **Remark 7.9:** 0.44, 0.71, 1.01 and 1.35, and 0.21–0.24 (`growth_alt.txt`).
   - **Remark 7.10:**
     - (i)–(v) and the formula for A_γ were re-derived and are correct.
     - The heuristic is labelled as such.
     - The false τ > 0.43 sentence is gone; the new "τ/2 is a local maximum for τ > 0.4312…" is correct (F″(0.21563) = 0).
     - The τ = 1 values 3.436… (at γ = −0.37 and 1.37) and 3.624… are right.
     - The Mellin values 0.95 and 0.07 match `log_mellin.txt`.
   - **Remark 7.11:**
     - 0.037–0.159, 5.86, 0.0088, 0.0193, 0.81, 0.28 and 1.85 match `dual_twisted_check.txt`;
     - "177 values of y ≤ 2¹⁵" matches `twist_sums_check.txt`;
     - "57 cases" and "0.25 times ρ₀" match (the maximum is 0.2492, in the κ = 0.05 cases, where ρ₀ > 1);
     - "0.111 times the cruder bound" matches (0.1109, `dual_indep_ratios.txt`).

5. **Lemma M material.** It appears only as the labelled Remark 7.10. The exact statements are proved, and the interpretation is marked heuristic. No claim that twists equidistribute mod 1 remains.

6. **§8.6, Questions 9.2–9.3 and the abstract numerics.**
   - Table 4 and its text match `verify_free.txt`, `int_refs.txt` and `fit_free.txt`: every ρ, gap range, median, ratio, the phase spread 5.1·10⁻³, the peak near 0.61N, 0.568 → 0.549, and the fits 0.486, 0.417 and 0.393.
   - The dyadic jump-½ family matches `fft_opt_dyad.txt`: 0.46465 … 0.39983, and ratios 0.890 … 0.964 increasing with m.
   - The bounded gaps (0.711, 0.691, within 0.1%), runs of 8 (0.84–0.98), dyadic runs (0.857–0.931), interleaved cosets (0.876, 0.862, 0.853, 0.849) and Gram 0.761 all match their logs.
   - The sentence "ratios increase with N in every non-dilation family" is gone.
   - Two statements are contradicted by the shipped logs: **F5** and **F6**.

7. **Consistency.** The intro (§1.4), Corollary I, the open problems (Q9.3, the L¹ junction estimate at jump ½: the Hilbert-matrix bound \(|\sin\pi\beta|\), the Gram lower bound \(1-|\sin\pi\beta|\), the Neumann-series heuristic) and the verification paragraph are consistent with §7. §§2–6 are unchanged from version 2. Wording errors: **F3** and **F4**.

8. **Bibliography.** There are no new entries. The two new citations of the survey [JS] were checked against arXiv:2311.17714:
   - "C(1+δ) ≥ cδ^{15/2}" is its Theorem 4.2 (constant \(c_*/\delta^{15/2}\) on the interval of length 1 + δ).
   - "the shift … tends to ½ [JS, §2.2]" is its Proposition 2.4: \(\lambda_j=j+\frac{1+\alpha}2\) with α → ½.

9. **Reruns.** The scripts were rerun in a scratch copy, because several overwrite their stored outputs. The exceptions are the long searches `dense_C.py`, `fam_C.py` and `mellin_C.py`, and the long check `dual_indep.py`. Results (summary in `code_audit1_v3/rerun_summary.txt`):
   - Identical to the stored `.txt` files:
     - `twisted_sets`: `constants_check`, `constants_blind_C`, `dual_indep_ratios`, `twist_sums_check`;
     - `twisted_sets_indep`: `constants_iv`, `kappa_max`, `lemmaM_small_facts`;
     - `large_search`: `gram_junction`, `fit_free`, `verify_free`, and `int_refs` (which also regenerated identical `configs/int_N*.txt`).
   - Identical up to timings: `fft_opt.py int` and `fft_opt.py dyad`.
   - `free_check.py`, patched as in C2, reproduces `free_check.txt` byte for byte.
   - A one-step test of `dense_C.py` is in `code_audit1_v3/dense_free_N192_test.txt`.
   - `growth_alt` (2²⁰ grid) is identical to the stored output.
   - `dual_twisted_check` was rerun on a 2¹⁶ grid (the script's own option). The full 2²⁰ run did not finish within the time box on the loaded machine. All 63 lines agree with the stored 2²⁰ output to within 0.005; the largest difference is an upward leakage, 0.8043 against 0.8091 (`code_audit1_v3/dual_twisted_check_M16.txt`).
   - `dual_indep.py` (fixed 2¹⁹ grid, tens of CPU-minutes) was not rerun. The rerun of `dual_indep_ratios.py`, which reads its output, is identical.

10. **Formalities.**
    - The author line and pdfauthor are exactly "Curated by Paata Ivanisvili".
    - The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
    - There are no other company names, e-mail addresses or affiliations in `main.tex` or `code/`.

## Required fixes

Each old string occurs exactly once in `main.tex`.

**F1. Proof of Lemma 7.1 (line 648) and the paragraph after Lemma 7.3 (line 674): the case κ = 0.**
(H_κ) is assumed for κ ≥ 0 (lines 133 and 627), and the paragraph after Proposition 7.5 (line 727) uses κ = 0 for lattice runs. For κ = 0, "< κ log 2" and "less than κ log 2" are false. The conclusion \(|\tau_\gamma|\le\frac12\kappa\log2\) needs only "≤".
- Old: `\le\kappa\log(x_{q'}/x_q)<\kappa\log2$, because`
  New: `\le\kappa\log(x_{q'}/x_q)\le\kappa\log2$, because`
- Old: `So the $\sigma_q$ lie in an interval of length less than $\kappa\log2$.`
  New: `So the $\sigma_q$ lie in an interval of length at most $\kappa\log2$.`
- Old: `where it varies by less than $\kappa\log2$;`
  New: `where it varies by at most $\kappa\log2$;`

**F2. Remark 7.7 (line 787): the range of κ for the cruder bounds.**
The bound \(\inf_{\eps\le e^{-1/2}}\{4\eps+\kappa(7+2\log2+12\log\frac1\eps+4\log^2\frac1\eps)\}<1\) holds exactly when κ < 0.0105985…. At κ = 0.0106 the infimum is 1.000093. `kappa_max.txt` prints 0.010599, rounded to nearest.
- Old: `and it applies for $\kappa<0.0106$`
  New: `and it applies for $\kappa<0.0105$`

**F3. Abstract (line 45).**
"the drift is unbounded" is stated for every set satisfying the hypothesis, and it is false, for example, for Λ ⊂ ℤ.
- Old: `although every gap may be non-integer and the drift is unbounded;`
  New: `although every gap may be non-integer and the drift may be unbounded;`

**F4. Credits paragraph, §1.6 (line 207).**
The claim that there is no earlier result for classes in which all gaps may be non-integer contradicts Remark 1.3. That remark calls the following cases "easy and well known", and in each of them every gap may be non-integer:
- (1+η)-separated sets (by Nazarov's theorem);
- subsets of gℤ + c with g ≥ 1;
- ε/j-perturbations of integer sets.

Remark 7.8 already shows that these cases do not cover the new sets.
- Old: `apart from the consequences of Ingham's inequality~\eqref{eq:ingham} such as Proposition~\ref{prop:reduction}(a).`
  New: `apart from the consequences of Ingham's inequality~\eqref{eq:ingham} such as Proposition~\ref{prop:reduction}(a) and the easy cases of Remark~\ref{rem:folklore}, which do not apply to the sets of Remark~\ref{rem:class}.`

**F5. §8.6, second paragraph (line 921): "no ratio … below 0.67" is false for the cited logs.**
`log_mellin.txt` (covered by `log_*.txt`) contains the 1-separated sets \(\lambda_j=2j-\log(j+10)\): s = 2, κ = −1, minimum gap 1.913. The script's docstring says "For s = 2 both signs are admissible". Their ratios are 0.6597 for N = 64 and 0.6072 for N = 256. These sets are tapered dilations by 2. The list is in `code_audit1_v3/logs_check.txt`.
- Old: `(scripts \texttt{large\_search/fam\_C.py} and \texttt{large\_search/dense\_C.py}, logs \texttt{large\_search/log\_*.txt}). For the $1$-separated sets in these families no ratio to the consecutive integers below $0.67$ was found, and the smallest ratios came from dilations.`
- New: `(scripts \texttt{large\_search/fam\_C.py}, \texttt{large\_search/dense\_C.py} and \texttt{large\_search/mellin\_C.py}, logs \texttt{large\_search/log\_*.txt}). For the $1$-separated sets in these families the smallest ratios to the consecutive integers came from dilations and tapered dilations, and no ratio below $0.67$ was found except for the sets $\{2j-\log(j+10):1\le j\le N\}$, whose gaps lie in $[1.91,2)$; they gave $0.660$ for $N=64$ and $0.607$ for $N=256$.`

**F6. §8.6, second paragraph (line 921): gap sizes in the dense family.**
In `log_dense.txt`, the N = 256, V = 8 optimum has the six large gaps 1.472, 1.613, 1.644, 1.716, 1.751 and 1.755, so one of them is below 1.5. Over N = 64, 128 and 256 the large gaps range from 1.472 to 1.776.
- Old: `there the optimizer concentrated the twist in fewer than ten gaps of size between $1.5$ and $1.8$, a local dilation.`
  New: `there the optimizer concentrated the twist in fewer than ten gaps of size between $1.47$ and $1.78$, a local dilation.`

**C1. `code/large_search/dense_C.py` reads the unshipped `../code_A/cont_N128.json` (line 63).**
Table 4 is attributed to this script (line 901). The fix:
1. Copy `targets/mps-inequality/code_A/cont_N128.json` (8054 bytes, JSON text) to `code/large_search/cont_N128.json`.
2. Change the line that reads it:
   - Old: `    d = json.load(open('../code_A/cont_N128.json'))`
   - New: `    d = json.load(open('cont_N128.json'))`

With this input, the first continuation step reproduces the N = 192 line of `log_free.txt` exactly, including the gap profile. Do not substitute the shipped 12-decimal `configs/mps_N128.txt`. It is the same configuration up to 7·10⁻¹³, but it reproduces ρ = 0.25280 and not the gap profile (smallest gap 1.355 instead of 1.564); see `code_audit1_v3/dense_free_N192_test.txt`.

**C2. `code/large_search/free_check.py` reads the unshipped `../code_C/out_free.json` and `fft_int.json` (lines 32–33).**
Make it read the shipped text configurations. `code_audit1_v3/free_check_patched.py` is a tested drop-in replacement. Its changes:
1. Delete the line `    d = json.load(open("../code_C/out_free.json"))`.
2. Replace the four lines
   ```
           e = d["free_N%d" % N]
           g = np.array(e["gaps"])
           lam = np.concatenate([[0.0], np.cumsum(g)])
           a = np.array(e["a_re"]) + 1j * np.array(e["a_im"])
   ```
   by
   ```
           c = np.loadtxt("configs/free_N%d.txt" % N, ndmin=2)
           lam = c[:, 0]
           g = np.diff(lam)
           a = c[:, 1] + 1j * c[:, 2]
   ```
3. Use its docstring, which says that `python3 fft_opt.py int` must be run first. That command writes `fft_int.json`, identical to the original.

Run this way, the script reproduces `free_check.txt` byte for byte. It would also be acceptable to delete `free_check.py` and `free_check.txt`: the paper does not cite them, and `verify_free.py` recomputes Table 4 from the configs.

## Optional suggestions

1. **Lemma 7.2 and the credits** mention "the classical perturbation argument of Paley and Wiener" without a citation. Possible references:
   - R. E. A. C. Paley and N. Wiener, *Fourier Transforms in the Complex Domain*, AMS Colloq. Publ. 19, 1934;
   - or R. M. Young, *An Introduction to Nonharmonic Fourier Series*, Chapter 1.
2. **Notation.** κ₀ denotes 2.4877… in §3 (Lemma 3.2) and 0.03360… in Remark 7.6; for example, write κ\* in Remark 7.6.
3. **Line 727.** "the size of the twist \(\gamma_m-\gamma_1-(m-1)\)": this quantity also counts integer gap excess. Write "the total excess \(\gamma_m-\gamma_1-(m-1)\)".
4. **Line 674.** "The twist enters only through the pieces of one dyadic block": the twist also enters the cross-block pairings, through \(\sin\pi(\gamma-\gamma')\). Better: "The lift of Lemma 7.1 is used only within one dyadic block, where the twist varies by at most \(\kappa\log2\); across blocks …".
5. **Remark 7.9.** "roughly like \(\frac\kappa2\log^2m\)" is generous. The values 0.44, 0.71, 1.01 and 1.35 compare with 0.30, 0.59, 0.97 and 1.45, but their increments per factor 4 in m (0.27, 0.31, 0.33) grow more slowly than those of \(\frac\kappa2\log^2m\) (0.29, 0.38, 0.48). Suggest "of the size of \(\frac\kappa2\log^2m\), though growing more slowly over this range".
6. **Q9.3.** Make the quantifier explicit: "such that, for all such Λ and u, some function T …".
7. **Table 4.** The smallest gap of the stored optima is poorly determined: a rerun with a start perturbed by 10⁻¹² gives the same ρ at N = 192 with smallest gap 1.355 instead of 1.564. A short sentence would stop the "gaps of the best set" column being over-read.
8. **Scripts.**
   - `fft_opt.py` still says "Question 7.2 of the paper" (now Question 9.2).
   - Several new docstrings refer to unshipped working notes (`constructor_C.md`, `blind_reconstruction_C.md`, "Proposition P", "Lemma TL", "sec. 2.4(j)"); paper numbering (Proposition 7.5, Lemma 7.4, Question 9.2) would be clearer.
   - `fft_opt.py` opens its outputs in append mode, so a rerun duplicates lines in the shipped `fft_opt_*.txt`.
   - Its dyad mode needs `python3 fft_opt.py int` first; state this in a usage line.
9. **Remark 7.11.** Values stated with "at most" (5.86, 0.28) are rounded up, not to nearest; the closing sentence "Values are rounded to the digits shown" could say so.

## Confirmation round (version 3, revision 1)

**Verdict: PASS.**

Revision checked: commit feb9f588. The committed and working-tree `main.tex` both have md5 660a188a35c4644ea7ba749ef1f70f49. The working-tree `main.pdf` (25 pp.) has md5 90f3fd73ded31c02b77b1a2d9be3afbd. Commands and outputs are in `code_audit1_v3/confirm_r1.txt`.

1. **My required fixes are resolved.**
   - F1 (lines 648, 674), F3 (abstract), F4 (line 207), F5 and F6 (line 921) use my texts verbatim.
   - F2 (line 787) reads "κ < 0.010598" instead of my 0.0105. This is true: the cruder bounds of Remark 7.7 close if and only if κ < 0.0105985139…, and at κ = 0.010598 the infimum is 0.99997 < 1.
   - C1. `dense_C.py` line 63 reads `cont_N128.json`. That file is shipped in `code/large_search/` and is identical to the original (md5 283f2822…). Run there, `exp_free([192])` reproduces the first line of `log_free.txt` exactly.
   - C2. `free_check.py` line 32 reads `out_free.json`. Both `out_free.json` and `fft_int.json` are shipped and identical to the originals (md5 0ba10c36…, 3a4f699b…). In a clean export of feb9f588, `python3 free_check.py` regenerates `free_check.txt` byte for byte, and `python3 export_free.py out_free.json` regenerates the four `configs/free_N*.txt` byte for byte. The three files are text and total 93 kB. The new docstrings of `free_check.py` and `export_free.py` describe the shipped files correctly.
2. **The other changes are correct.**
   - Remark 7.8. Nazarov's theorem gives ρ ≥ C(1+δ_N), where δ_N = O(κ/N) > 0. Proposition 1.1(c) (line 173) gives the right-continuity C(1) = lim_{Δ↓1} C(Δ), so this bound tends to C(1), whose positivity is Nazarov's question, and the [JS] bound cδ_N^{15/2} tends to 0. The new sentence is correct. It also fixes the v3 wording, which wrongly said that Nazarov's theorem gives constants tending to 0.
   - Remark 7.9. In `growth_alt.txt`, the uncut leakage grows by 0.1277, 0.1396, 0.1496, 0.1577, 0.1637 and 0.1675 per doubling of m from 32 to 2048, which is "0.13 to 0.17" after rounding. Over the same doublings, (κ/2)log²m grows by 0.1321 to 0.2523, more than the leakage each time, so "more slowly than" holds over the tested range. This also settles my optional suggestion 5.
3. **Nothing else changed.**
   - `git diff 203415e0 feb9f588 -- paper/mps-inequality/main.tex` changes only lines 45, 207, 648, 674, 787, 791, 795 and 921. The word diff consists exactly of F1–F6 and the other auditor's fixes to Remarks 7.7–7.9, as listed in `REVISIONS.md`.
   - In `code/`, the only changes are the three added JSON files and one or two lines each in `dense_C.py`, `free_check.py` and `export_free.py`.
4. **Build.** I rebuilt in `/tmp/a1v3r1/build/` with three pdflatex passes.
   - There are no warnings, no overfull or underfull boxes and no undefined references.
   - The PDF has 25 pages, Author "Curated by Paata Ivanisvili", and empty Creator and Producer.
   - The acknowledgment is exact and no company names appear.
   - The pdftotext output is identical to that of the working-tree `main.pdf`.

My other optional suggestions were not adopted; none of them affects correctness.

## Confirmation round (version 3, revision 2)

**Verdict: PASS.**

Revision checked: commit a5389306. The committed and working-tree `main.tex` both have md5 2295cd4fda7e8f4e21ef5a9d6232027d. The working-tree `main.pdf` (25 pp.) has md5 ffcef49c0013d6266697cf208cc2abb1.

1. **Only change.** `git diff feb9f588 a5389306 -- paper/mps-inequality/main.tex` changes only line 207. The single change is the insertion of "$\{j+\kappa\log j:1\le j\le N\}$" before "of Remark~\ref{rem:class}" in the credits sentence. Nothing in `code/` changed.
2. **Correctness.** The new phrase is correct, and it repairs my F4 text, which was too broad.
   - The class of Remark 7.8 allows any increasing integers n_j. When n_{j+1} − n_j ≥ 2 for all j, as for {2j + κ log j}, every gap exceeds 2, and Nazarov's theorem gives ρ ≥ C(2) > 0 uniformly in N. So the easy cases do apply to some sets of Remark 7.8.
   - The case n_j = j is exactly the example worked out in Remark 7.8 (line 791). There:
     - the smallest gap tends to 1, so the second easy case gives only C(1+δ_N) → C(1);
     - for N ≥ 3 the set is not contained in any gZ + c with g ≥ 1;
     - |λ_j − m| ≥ κ log j is not O(1/j).
   - The qualification N ≥ 3, which matters only for the containment case, is stated in Remark 7.8, which the sentence cites. No action needed.
3. **Build.** I rebuilt in `/tmp/a1v3r2/build/` with three pdflatex passes.
   - There are no warnings, no overfull or underfull boxes and no undefined references.
   - The PDF has 25 pages, Author "Curated by Paata Ivanisvili", and empty Creator and Producer. The acknowledgment is exact.
   - The pdftotext output is identical to that of the working-tree `main.pdf`. It differs from my revision-1 build only in the six reflowed lines of the credits paragraph.
