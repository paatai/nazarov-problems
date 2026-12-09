# Paper audit 1: `paper/heat-smoothing-real/`, version 1

Paper audited: 12 pages, source commit `f17f324b`, `main.tex` md5 `bda048eb512a15b5e18fb8c919a0be66`, `main.pdf` md5 `bdb9bd7a570f423acd84c8682859f123` (working tree, uncommitted). I worked independently. I read no other auditor's report, and did not open the directory `code_audit2/`. `main.tex` was not edited (md5 unchanged at the end of the audit), and nothing was written to git. Scratch code and outputs are in `code_audit1/`.

## Verdict: PASS WITH FIXES

Every theorem, lemma, proposition and proof checks out as stated. The `p = 6` certificate reproduces exactly, and an independent exact re-verification confirms every certified bound. All four required fixes concern presentation, and none of them affects a theorem or a proof:

1. a wrong theorem number for the `d = 1` result of [HMO17];
2. [IN22, Corollary 1.1] is cited for the constant-one bound (1.1), which that corollary does not state;
3. the claim in Remark 3.1 that the Cauchy-disc proof "gives better constants" is false for `1.9495 < p < 2.0532`;
4. the caption of Table 1 misdescribes the last column, and the column mixes two quantile conventions.

For every fix below, the old text occurs exactly once in `main.tex`. All fixes applied together to a scratch copy build cleanly (4 passes, no LaTeX warnings, no undefined references, 12 pages; `code_audit1/apply_fixes_check.py`, output `apply_fixes_check.txt`).

## Required fixes

### R1. Section 1.2 and the bibliography: theorem number in [HMO17]

The latest arXiv version of [HMO17] (1406.7855v3, 28 July 2015, compiled from its source) numbers Conjecture 1.1 (heat smoothing) and Theorem 1.2, which is the `d = 1` result exactly as quoted (real `f` with `E f = 0`, rate `2(p-1)/(p^2-2p+2)`). Its Theorem 1.3 is the `{-1,0,1}`-valued case; [DDF25] also cites that case as "[HMO, Theorem 1.3]". The AMS page of the published version is behind a bot check, so I could not compare the journal numbering. The bibitem should therefore say which numbering is used. Crossref gives volume 369, no. 7, pp. 4843–4863 (DOI 10.1090/tran/6916).

R1a. Old:
```latex
Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.1]{HMO17} settled $d=1$
```
New:
```latex
Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.2]{HMO17} settled $d=1$
```

R1b. Old:
```latex
Trans. Amer. Math. Soc. \textbf{369} (2017); arXiv:1406.7855.
```
New:
```latex
Trans. Amer. Math. Soc. \textbf{369} (2017), no.~7, 4843--4863; arXiv:1406.7855. (Numbering of the arXiv version.)
```

### R2. Section 1.2: attribution of the constant-one bound (1.1) for all `p > 1`

[IN22, Corollary 1.1] states only the weaker bound `c_1 e^{-c_2 d min{t, t^{1/(2-alpha_p)}}}`, with an unspecified `c_1`. The paper already quotes that bound correctly in Section 1.1. The constant-one bound (1.1) for all `p in (1, infinity)` is [EI20, Theorem 11] in the arXiv version that the bibitem refers to (v2). That version is stated for every `p in (1, infinity)`, and for `p in (3/2,2) ∪ (2,3)` its proof uses the theorem labelled "[Weissler, Ivanisvili–Nazarov]", i.e. the main result of [IN22]. The first arXiv version of [EI20] excluded `p in (3/2,2) ∪ (2,3)`. I checked that (1.1) is exactly EI's bound: EI's exponent is `pi/theta_p` with `theta_p = 2 arcsin(2 sqrt(p-1)/p) = 2 varphi_p`, and this equals `beta_p = 1/(2-alpha_p)`. Their expression `((1+e^{-t})^u - (1-e^{-t})^u)/((1+e^{-t})^u + (1-e^{-t})^u)` equals `e^{-tau_p(t)}`.

R2a. Old:
```latex
Eskenazis and Ivanisvili \cite{EI20} proved, for $p\notin(\frac32,2)\cup(2,3)$ and complex $f\in\cT^n_d$, the bound with constant one
```
New:
```latex
Eskenazis and Ivanisvili \cite[Theorem~11]{EI20} proved, for complex $f\in\cT^n_d$, the bound with constant one
```

R2b. Old:
```latex
and Ivanisvili and Nazarov extended it to all $p>1$ \cite[Corollary~1.1]{IN22}.
```
New:
```latex
where for $p\in(\frac32,2)\cup(2,3)$ the proof uses the complex hypercontractivity theorem of Ivanisvili and Nazarov \cite{IN22} (the first arXiv version of \cite{EI20} excluded these $p$).
```

### R3. Remark 3.1 (the contour argument), last sentence: "better constants" is false near `p = 2`

The constant is always better (`2 < e <= C_p'`), but the rate is not. Since `kappa_p / kappa_p' = 2 ln 2 cos(omega_p/2)`, the Cauchy-disc rate is smaller than the contour rate exactly when `omega_p > 2 arccos(1/(2 ln 2)) = 1.53010`, i.e. for `1.9495 < p < 2.0532`. For example, at `p = 2` the disc rate is `0.3466` and the contour rate is `0.3536`. In that range neither bound implies the other. Values are in `code_audit1/kappa_crossover.txt`; at `p = 6` the rates are `0.173` (disc) and `0.129` (contour), as in the paper.

Old:
```latex
The proof above avoids complex functions in $V$ and gives better constants.
```
New:
```latex
The proof above avoids complex functions in $V$; it gives the smaller constant $2<e\le C_p'$ and, unless $1.94<p<2.06$, the larger rate ($\kappa_6=0.173$ against $\kappa_6'=0.129$).
```

### R4. Table 1: last column and caption

The caption says the last column gives "the Hamming weights between the 5% and 50% quantiles of the `L^6` mass of `F_0`". I regenerated `F_0` exactly as the certificate does (fresh `default_rng(11)` per cell; `code_audit1/table1_mass_quantiles.txt`). The weights `j < n/2` carry between 0.493 and 0.502 of the mass `C(n,j) F_0(j)^6`, and the rest sits at the mirror images. So the 50% quantile of the total mass falls either at the far end of the low cluster or in the mirror cluster:

| cell | printed | 5%, 25%, 50% quantiles of the total mass | mass on `j < n/2` | 5%–95% of the mass on `j < n/2` |
|---|---|---|---|---|
| (100,32) | 5–12 | 5, 7, 12 | 0.5005 | 5–10 |
| (200,64) | 14–17 | 14, 17, 173 | 0.4998 | 13–21 |
| (400,128) | 33–37 | 33, 37, 357 | 0.4952 | 32–42 |
| (800,256) | 73–93 | 73, 78, 93 | 0.5003 | 71–84 |
| (1600,512) | 154–162 | 154, 162, 1429 | 0.4932 | 152–169 |
| (400,96):P | 53–69 | 53, 58, 69 | 0.5014 | 52–62 |
| (800,128):P | 156–162 | 156, 162, 621 | 0.4973 | 154–169 |

Four rows print the 5%–25% range, while the other three print the 5%–50% range, whose upper end lies at the extreme tail of the cluster (for example, 93 at (800,256), where 95% of the low-half mass is below 84). The fix below uses one convention throughout: the central 90% of the mass on `j < n/2`.

R4a (caption). Old:
```latex
the Hamming weights between the $5\%$ and $50\%$ quantiles of the $L^6$ mass of $F_0$ (the other half of the mass sits near the mirror images $n-|x|$)
```
New:
```latex
the Hamming weights between the $5\%$ and $95\%$ quantiles of the $L^6$ mass $\binom nj F_0(j)^6$ restricted to $j<n/2$ (the weights $j<n/2$ carry between $0.493$ and $0.502$ of the mass, and the rest sits near the mirror images $n-j$)
```

R4b–R4h (rows; each old text is unique):

| fix | old | new |
|---|---|---|
| R4b | `& $5$--$12$\\` | `& $5$--$10$\\` |
| R4c | `& $14$--$17$\\` | `& $13$--$21$\\` |
| R4d | `& $33$--$37$\\` | `& $32$--$42$\\` |
| R4e | `& $73$--$93$\\` | `& $71$--$84$\\` |
| R4f | `& $154$--$162$\\` | `& $152$--$169$\\` |
| R4g | `& $53$--$69$\\` | `& $52$--$62$\\` |
| R4h | `& $156$--$162$\\` | `& $154$--$169$\\` |

An acceptable minimal alternative keeps the total-mass convention. In R4a, replace `$50\%$` by `$25\%$`, and change only the three rows that show a 50% quantile: (100,32) `5--7`, (800,256) `73--78`, (400,96) `53--58`.

## Optional suggestions (not required)

- **S1. Remark 3.2.** Add the one-line proof of `varphi_p > omega_p` for `p != 2`. By `p <-> p'` symmetry take `p > 2`. Then `cos varphi_p = 1 - 2/p`, and `1 - cos(pi/p) = 2 sin^2(pi/(2p)) < 2/p`, because `x -> sin^2(pi x/2) - x` is convex on `[0, 1/2]` and vanishes at both ends. A grid check is in `kappa_crossover.txt`.
- **S2. Notation in Remarks 3.1 and 3.2.** `\phi` is the contour half-angle, `\varphi` is the circular integration variable, and `\varphi_p` is the Liskevich–Perelmuter angle. Renaming two of them would help.
- **S3. Remark 4.1.** Say that the modulus `delta` can be taken independent of `n`. `L^p(Omega_n; X)` embeds isometrically in `L^p([0,1]; X)`, so the modulus of the latter works for all `n`. This is what makes the constant `delta(2c'theta)` depend only on `p` and `X`.
- **S4. Section 9, first item.** "For `p > 2` the extremal mass sits near Hamming weight `0.1n`" is true at `d = 0.32n` (median of the low-half mass at 0.07n, 0.085n, 0.093n, 0.098n and 0.101n for n = 100 to 1600). For the Poincaré cells the medians are 0.145n at `d = 0.24n` and 0.20n at `d = 0.16n`. I suggest adding "at `d = 0.32n`".
- **S5. Section 7, end of the barrier paragraph.** "by Theorem A the whole difficulty is the window `1/d << t << 1`": the reduction to this window comes from (1.1), which gives a linear rate with constant one on every half-line `t >= t_0`, together with the trivial bound for `t <~ 1/d`. It does not come from Theorem A. Suggested wording: "by \eqref{eq:EI} and the trivial bound for $t\lesssim1/d$, the whole difficulty is the window ...".
- **S6. Section 1.2.** [EI20] works over complex Banach spaces ("All Banach spaces ... over the field of complex numbers"). For real `X`, Theorems 1 and 4 of [EI20] follow from the paper's own field-free Lemma 2.4 (as in Theorem E(c)). A parenthetical "(for real $X$ by Lemma 2.4)" would make the sentence "for every Banach space $X$" exact.
- **S7. Bibliography.** Add pages and issues where available: MN14 `119 (2014), 1--95`; EI23 `253 (2023), no. 1, 469--485`; DDF25 `280 (2025), no. 2, 161--173`; Vol24 `529 (2024), no. 2, 127597`; Zh23 DOI `10.1090/proc/16367`.
- **S8. Code.** `int_krawtchouk` uses floor division in the three-term recurrence. Exactness holds mathematically, and it is confirmed by `check_int_krawtchouk.py` for `n <= 60` and by my independent series computation for every certified cell. An `assert` on exact divisibility would make the script self-certifying.
- **S9. Layout.** There is a 1.15 pt overfull vbox, plus underfull lines in the file list of Section 10 (long `\texttt` names); `\raggedright` in that list would remove the underfull lines.

## Record of the checks

**1. Theorem A and Remarks 3.1–3.3.**
- Step 1: [St70, Chapter III, §2, Theorem 1] has the sector `|arg z| < (pi/2)(1 - |2/p - 1|)`, which equals `omega_p = pi min{1/p, 1/p'}`. The closed sector follows by continuity, and the [St56] route on the cube is correct.
- Step 2: Cauchy's formula on the disc `|z - t| <= t sin omega_p` gives `||t Delta e^{-t Delta}|| <= 1/sin omega_p`.
- Step 3: (W) is applied only to the real tail function `e^{-t Delta} f`. The half-life `t_0 = 2/(a sin omega_p)` gives norm at most 1/2 on the tail space, and submultiplicativity plus contractivity give `C = 2` and `kappa_p = (ln 2/2) sin omega_p`.
- Credit: "known in substance" appears in the abstract and in Section 1.5, with [Pazy, Theorems 2.5.2 and 2.6.13]. The Cauchy-disc device is in [EI20] (Lemma `cauchyformula`, a disc of radius `t sin theta` in Pisier's sector), as the paper says.
- Remark 3.1: `kappa_6' = 0.129`, `C_6' = e`, the circular-average identity with `gamma_p`, and the complexified lower bound are all correct; the last sentence needs R3.
- Remark 3.2: `sin varphi_p = 2 sqrt(p-1)/p`, `kappa_p = ln 2 sqrt(p-1)/p`, and `0.258` at `p = 6` are correct.
- Remark 3.3: the paper's per-`p` version of Pisier's theorem agrees with [EI20]'s statement (`thm:pisKconv`). The "if" direction holds at fixed `p` by EI's Rademacher-projection argument, and `t_0 = 2M/(a sin omega)` is correct.

**2. Section 4.**
- Lemma B: Clarkson's inequalities [Cl36, Theorem 2] in both ranges, with `u = g`, `v = Ag` and `A = (1/n) sum sigma_j`, are correct.
- Reflection lemma: `w_[n]` swaps `T^n_d` and `P^n_{n-d}` and conjugates `Delta` to `n - Delta`.
- Theorem C and Corollary D, including the corrected chain (fix M3) and the constants `c = Phi(c'theta)/theta` and `c_B = Phi(c'theta)`, with `Phi(y) = 1 - (1 - y^r)^{1/r}` convex, are correct.
- Section 4.3 (juntas with `w_J`, fix M4; symmetric functions) is correct.
- Remark 4.1 is correct (see S3).

**3. Theorem E and Proposition 5.1.**
- [IN22, Corollary 1.3] is `||Delta f||_p <= 10 d^{alpha_p} ||f||_p` for all `p > 1` (arXiv numbering verified: theorems and corollaries share one counter per section).
- The threshold `(n/20)^{1/alpha_p}` is exactly `10 k^{alpha_p} <= n/2`.
- [EI20] Theorems 1 and 4 (one global counter) are the `T_d(e^t)` reverse heat bound and `||Delta f|| <= d^2 ||f||`, for every (complex) Banach space and `p in [1, infinity]`.
- Theorem E(a)–(c) is correct, including `T_k(x) <= 2^{k-1} x^k` and the `sqrt(n/2)` range.
- Proposition 5.1(i)–(iii) is correct: `B_inf(n,k) = n` for `k >= pi/(2 arcsin n^{-1/2})`, `k_*(n) < (pi/2) sqrt n`, and `(2/3) k^2` for `k <= sqrt n` (the small-`k` half, fix M5).

**4. Theorem F.** The Chebyshev extremal step (Lagrange interpolation at `cos(j pi/m)`) is correct, and so is the representation through the contractions `T_x`, valid in `L^q(X)` for every Banach space and every `q in [1, infinity]`. [EI20, Theorem 10] (`K`-convex, `d/m`) is correctly numbered and stated.

**5. Proposition G and Table 1.** Everything was run single-threaded at `nice -n 10`, from a `/tmp` copy of `code/` to avoid writing `__pycache__` (python 3.12.3, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0; script md5 `5aa97980d9ec5c3e76d159fea44e7059`).
- `exact_p6_check.py`, all seven cells with the six-digit bounds, including the two `:P` cells: all `rigorous_less_than_bound: true`, output identical to the stored `code/rerun_exact_p6_sixdigit.txt` apart from timings.
- `400:96:5/13:P 800:128:5/13:P`: both true, identical to `code/rerun_exact_p6_poincare.txt`.
- Rigor of the certificate: `F_0` is converted to exact binary rationals and projected exactly onto the tail space with integer Krawtchouk polynomials. The sixth-power sums (W) and `sum w H G^5` (P) are exact integers, and the decision is an integer comparison against `Fraction(c)`. No floating-point number enters the decision; 60 digits are used only for display.
- Independent re-verification (`indep_verify_p6.py`, run twice in fresh processes, identical output including SHA-256 of the regenerated `A` and of `G`, so the regeneration is deterministic):
  - the script's Krawtchouk table equals a truncated generating-function computation at every cell;
  - tail membership holds exactly, via `sum_j C(n,j) G_j j^i = 0` for `i < d`;
  - every six-digit bound and every bound of the hostile audit (0.46898, 0.42594, 0.39774, 0.37914, 0.3673, 10/26) is rigorous;
  - every bound minus `10^-6` fails, so the six-digit bounds are tight round-ups;
  - the 30-digit exact ratios agree with the table's truncations;
  - the sign changes (32, 64, 132, 260, 516, 100, 156) match the table;
  - the relative Krawtchouk moments are `10^-71.1`, `10^-102.2`, `10^-164.0`, `10^-287.9`, `10^-535.8` (and `10^-163.9`, `10^-288.0` for the P cells), consistent with "below `10^-71`, ..., `10^-300`".
- `check_int_krawtchouk.py` rerun gives output identical to the stored one.
- Proposition G(a): `0.36722 < 0.3673`. Proposition G(b): `0.361404 < 10/26 = 0.384615...`, and Lemma 2.2 (derivative at `t = 0`) turns (b) into the failure of (C1) with `c = 10/26`.
- The `p = 1.25` value `0.484623` (bound `0.4847`) is labelled numerical in both places.

**6. Section 7.** The large-time bound with `t_p = (1/2)|log(p-1)|`, the linear rate on half-lines from (1.1), `tau_p(t) = t - log beta_p + o(1)`, `beta_p <= K_p`, and the `L^p -> L^2` barrier example are correct and credited as known.

**7. Scope.** The abstract, Section 1.3 and the labels of the Section 9 numerics claim nothing beyond what is proved. The open problems are stated accurately: Problem 1.3 is the smallest missing lemma (`||Delta g||_p <= (1-c) n ||g||_p` for `deg g <= eps n`, equivalent to the conjecture on levels `d >= (1-eps) n`), Problem 9.1 is its symmetric case, and Problem 9.2 is the half-life at `t = kappa/d`, equivalent to the conjecture by the semigroup property. Every (‡), (†) and (∗) item was checked.

**8. Bibliography.** All 18 entries match the actual sources (authors, titles, journals, volumes, years, arXiv numbers), checked against Crossref, OpenAlex, Semantic Scholar, MathSciNet and the arXiv sources. Cited internal pointers, checked in the arXiv TeX:

| source | pointer | result |
|---|---|---|
| IN22 | Cor. 1.1 = `cari` with (1.4), (1.5); Cor. 1.3 = `FFR`; the Section 1.3 quotation; its [13], [8], [4] = MN14, HMO1, IE2 | all correct; the quotation is verbatim (the source lacks a space in "with``narrow''") |
| MN14 | Remark 5.5 (open questions; item (2) is (W), item (3) is (C1) with constant one); Lemma 5.4 (Meyer, `p >= 2`, `e^{-c_p k min{t,t^2}}`, `sqrt k`) | correct |
| EI20 | Theorems 1, 4, 10 | correct; Theorem 11 needs R2 |
| HMO17 | Theorem 1.1 | needs R1 (it is Theorem 1.2) |
| DDF25 | Proposition 1.8 (mixed norms); the linear Bernstein–Markov inequality is an open conjecture; the converse remark comes from "a discussion with Alexandros Eskenazis" | correct |
| Zh23 | "the scalar case still remains open"; the conjecture stated in the (C1) form for real `f` | correct |
| IVX24 | Corollary `heat11` (for every `c_1 in (0, 1/2)`, nonzero `f` at level `>= c_1 n` with ‖f‖₁ ≥ c₂‖Δf‖₁); "a major open problem" | correct |
| EI23 | Gaussian 1-D analogue of (W) | correct |
| Vol24 | `K`-convex targets | correct |

**Formalities.**
- The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and renders exactly as "Curated by Paata Ivanisvili" in the title block and running heads; pdfauthor is the same.
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No company or product name appears elsewhere in `main.tex` or `code/`, and there is no `\address`, `\email` or `\thanks`.
- Clean build in `/tmp/audit1-build`: 4 pdflatex passes, no LaTeX warnings, no undefined references or citations, 12 pages, empty Creator and Producer. The `pdftotext` output of the rebuilt PDF is identical to that of the stored `main.pdf`.

## Files in `code_audit1/`

- `rerun_exact_p6_sixdigit_audit1.txt`, `rerun_exact_p6_poincare_audit1.txt`: reruns of `code/exact_p6_check.py`, in W and `:P` modes.
- `indep_verify_p6.py`, with outputs `indep_verify_p6_run1.txt` and `indep_verify_p6_run2.txt`: the independent exact re-verification and the determinism check.
- `rerun_check_int_krawtchouk_audit1.txt`: rerun of `code/check_int_krawtchouk.py`.
- `table1_mass_quantiles.py`, with output `table1_mass_quantiles.txt`: data for R4.
- `kappa_crossover.py`, with output `kappa_crossover.txt`: data for R3 and S1.
- `apply_fixes_check.py`, with output `apply_fixes_check.txt`: the uniqueness check for every old text and the build of the patched copy.

## Confirmation round (revision 1)

Revision checked: commit `5adb6c41`, `main.tex` md5 `4309da2201f54557b8a723c7a3421dbd`, `main.pdf` md5 `23337c18be0017a456bccc5ff2af17f8` (working tree), together with `STATUS.md`. As in round 1, I did not read `AUDIT_paper_2.md` or open `code_audit2/`. I judged audit 2's fixes from the token-level diff of `main.tex` against version 1 (58 changes, all read).

### Verdict: PASS

No required fix remains.

### My required fixes

- **R1 (HMO17).** Section 1.2 cites `\cite[Theorem~1.2]{HMO17}`, and `Theorem~1.1]{HMO17}` no longer occurs. The bibitem matches R1b verbatim: "369 (2017), no. 7, 4843–4863; arXiv:1406.7855. (Numbering of the arXiv version.)".
- **R2 ([EI20, Theorem 11]).** The merged sentence makes four claims, each agreeing with what I checked in the sources in round 1. The old texts of R2a and R2b are gone. The four claims:
  - [EI20, Theorem 11] proves the constant-one bound (1.1) for every `p > 1` and complex `f`.
  - For `p in (3/2,2) ∪ (2,3)` the proof uses the theorem of [IN22].
  - The first arXiv version of [EI20] excluded these `p`.
  - [IN22, Corollary 1.1] is the weaker form quoted in Section 1.1.
- **R3 (Remark 3.1).** The writer replaced my rounded range by the exact crossover. I recomputed it with 50-digit mpmath (`code_audit1/r1_crossover_check.py`):
  - `omega* = 2 arccos(1/(2 ln 2)) = 1.5301006042407940888...`;
  - `p_+ = pi/omega* = 2.0531935252378976085...`;
  - `p_- = p_+' = 1.9494931140733303111...`;
  - `kappa_p - kappa_p'` vanishes at both points (to `10^-51`).

  The printed values are right:
  - `1.53010...`, `1.94949...` and `2.05319...` are correct truncations;
  - `0.173` and `0.129` (at `p = 6`) and `0.3466` and `0.3536` (at `p = 2`) are correctly rounded;
  - the identity `kappa_p = 2 ln2 cos(omega_p/2) kappa_p'` holds;
  - "`kappa_p > kappa_p'` exactly when `p < p_-` or `p > p_+`" holds at all 199,999 grid points `p = 1.0001, ..., 20.9999`.

  The conclusions are right too. Outside `[p_-, p_+]` the disc bound has both the smaller constant (`2 < e <= C_p'`) and the larger rate. Inside, the contour rate is larger, so neither bound implies the other.
- **R4 (Table 1).** The caption (R4a) and the seven rows (R4b–R4h) are verbatim, no old text is left, and the header reads "mass at `j ≈`".
  - The rerun: I ran the new `code/table1_quantiles.py` (md5 `15346debf5635fdfb245f4ff02a5e677`) single-threaded at `nice -n 10`, from a `/tmp` copy of `code/`. It took 2 min 9 s (`code_audit1/rerun_table1_quantiles_r1.txt`).
  - The output is identical to the stored `code/table1_quantiles.txt` in every field except timings.
  - It also agrees with my independent round-1 file `code_audit1/table1_mass_quantiles.txt`: the 5%, 50% and 95% quantiles of the mass on `j < n/2`, its shares (0.4932–0.5014), and the total-mass quantiles.
  - The paper agrees with it in all seven rows, in the caption's "between 0.493 and 0.502", and in the new Section 9 sentence (the median of the mass on `j < n/2` moves from 0.07n to 0.10n for n = 100 to 1600 at d = 0.32n).
  - The script regenerates `F_0` through `exact_p6_check.regenerate` with a fresh `default_rng(11)` per cell, exactly as the certificate does, and its float ratios reproduce the table's exact values.

### My optional suggestions

- S1–S7 and S9 are applied correctly:
  - S1, the proof of `varphi_p > omega_p` (‡): checked in `r1_crossover_check.txt`, namely the invariance of both angles under `p -> p'`, `cos varphi_p = 1 - 2/p` and `omega_p = pi/p` for `p > 2`, and `g(x) = sin^2(pi x/2) - x < 0` on `(0, 1/2)`.
  - S3, the dyadic-embedding sentence (‡): correct.
  - S6: the pointer goes to Lemma 2.4 ("Chebyshev's inequality, vector-valued").
  - S7: the issues and pages are as I suggested. The two further issue numbers are correct per Crossref: Day41 is Bull. AMS 47 (1941), no. 6, 504–507, and EI20 is PTRF 178 (2020), no. 1-2, 235–287.
  - S9: the Section 10 list has no underfull lines.
- The Zh23 DOI was not added; this is harmless.
- S8 was not applied either. The certified script is byte-identical to version 1 (md5 `5aa97980d9ec5c3e76d159fea44e7059`), which is the right choice for a certified artifact. The exactness of its floor divisions is covered in two ways:
  - by `check_int_krawtchouk.py`, whose stored output my rerun reproduces exactly: 0 mismatches for `n <= 60`, and exact orthogonality for `n in {50, 200}` and `m, l < 40`, as Section 8 states;
  - by my independent round-1 check at every certified cell.

### Audit 2's fixes (‡ and † markers)

None introduces an error, and none conflicts with my report.

- **Abstract**, "up to a constant factor, the limit of the method". The Banach-space range `n - d <= sqrt(n/2)` is within a factor `pi/sqrt 2` of the `L^infinity` threshold `pi/(2 arcsin n^{-1/2}) ~ (pi/2) sqrt n` of Proposition 5.1(i).
- **Section 1.4**, "at `p = 1` the weak form itself fails on levels `c_1 n`, `c_1 < 1/2` [IVX24]". [IVX24, Corollary `heat11`] gives nonzero `f` at level `>= c_1 n` with `||Delta f||_1 <= ||f||_1/c_2`, so (W), `||Delta f||_p >= c'd ||f||_p`, fails for large `n`.
- **Legend, Section 1.5.** The definition of ‡ (new in the write-up) and the sentence that both audits confirmed the certificate with independent exact checkers are accurate as far as my audit is concerned.
- **Remark 3.3**, "see [MN14, Theorem 5.6] for the form used here". That theorem (Pisier) is the bound `||e^{-z Delta}|| <= M(K,p)` for `|arg z| <= phi(K,p)`, uniform in `n` and in `X` with `K(X) <= K`. This is the direction the argument uses.
- **Section 5**, two ‡ statements, both correct:
  - `||e^{-t Delta} f||_p <= min{1, K_p^{min(d,n-d)} e^{-dt}} ||f||_p` on `T^n_d` follows from three facts: Theorem E(a) (exponent `n - d`), Proposition 7.1 (`e^{d t_p} = K_p^d`, exponent `d`) and contractivity (F1).
  - `B_p(1) = 1`, because `||L||_p <= (||a+L||_p + ||a-L||_p)/2 = ||a+L||_p` by the symmetry `x -> -x`. With the reflection lemma this gives `||Delta f||_p >= (n-1)||f||_p` on `T^n_{n-1}`, with equality for `w_S`.
- **† on Proposition 7.1.** The statement is the one I checked in round 1 (check 6).
- **Marker inventory.** It is exactly the list in `STATUS.md`, and every ‡ statement has now been checked, in this round or in round 1 (the six-digit bounds and the Krawtchouk check):
  - † at lines 161, 273, 319, 345, 377 and 385;
  - ∗ at line 346;
  - ‡ at lines 167, 266, 270 (twice), 320, 338 (twice), 426, 447, 477 and 478;
  - the legend at line 189.

### Rebuild and formalities

- **Build.** Fresh copy in `/tmp/audit1-r1/build`, 4 pdflatex passes:
  - no LaTeX or hyperref warnings, and no undefined references or citations;
  - no overfull or underfull hbox; the only box message is the invisible 1.15 pt overfull vbox on page 1, unchanged from version 1;
  - 12 pages; `pdfinfo` gives Author "Curated by Paata Ivanisvili" and empty Creator and Producer;
  - the `pdftotext` output is identical to that of the stored `main.pdf`.
- **Author.** `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and pdfauthor are unchanged. The title block and every running head read "Curated by Paata Ivanisvili".
- **Acknowledgment.** It is exactly "This work was done with Grok Bot and Cursor agents."
- **Other.** There is no `\address`, `\email` or `\thanks`. No company or product name occurs elsewhere in `main.tex` or `code/`, including the new `table1_quantiles.py`.

### Optional (not required)

- Remark 3.2: "convex" could read "strictly convex" (`g'' = (pi^2/2) cos(pi x) > 0` on `[0, 1/2)`), which makes the strict `<` immediate. The step is correct as written, since a convex function vanishing at both ends of an interval is negative inside unless it vanishes identically.

### New files in `code_audit1/`

- `r1_crossover_check.py`, with output `r1_crossover_check.txt`: Remarks 3.1 and 3.2.
- `rerun_table1_quantiles_r1.txt`: the rerun of `code/table1_quantiles.py`.
