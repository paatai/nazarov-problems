# Paper audit 2 — `paper/heat-smoothing-real/`, version 1 (N213, heat smoothing, real case)

Object: `main.tex` (md5 `bda048eb512a15b5e18fb8c919a0be66`, unchanged by this audit) and `main.pdf`
(md5 `bdb9bd7a570f423acd84c8682859f123`, 12 pp.), source commit f17f324b. Auditor 2, independent: I did not read
any other auditor's report or code (`code_audit1/`, `AUDIT_paper_1.md`, the audit-1 tmux sessions). Order followed:
the paper first, read as a referee with each key step derived before reading its proof; then `targets/heat-smoothing-real/AUDIT.md`,
`audit_hostile_A.md`, `constructor_A.md`, `blind_reconstruction_A.md` and `STATUS.md`. No git writes; `main.tex` not edited.
Scratch code and outputs are in `code_audit2/`.

## Verdict: **PASS WITH FIXES**

I found no mathematical error. Every proof checks, and every constant checks, both by hand and numerically. The \(p=6\) certificates are exact rational
arithmetic. They reproduce on rerun and are confirmed by an independent checker, which includes a tail test that does not use Krawtchouk polynomials.
The scope, credit, novelty labels and formalities are right, and the build is clean.

Four fixes are required:
- two citations (the HMO theorem number; the source of the constant-one bound for all \(p\));
- two verification marks that disagree with `STATUS.md` (the paragraph after the proof of Theorem E; Proposition 7.1).

## Required fixes

Each old text below occurs exactly once in `main.tex` (checked).

**R1. §1.2, HMO theorem number.** In arXiv:1406.7855v7 (source compiled), the heat-smoothing theorem is Theorem 1.2: the
theorem counter is shared, and Conjecture 1.1 comes first. Its statement is \(\|P_tf\|_p\le\exp(-\frac{(2p-2)t}{p^2-2p+2})\|f\|_p\) for real \(f\) with \(\mathbb E f=0\).

- Old: `Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.1]{HMO17} settled $d=1$`
- New: `Heilman, Mossel and Oleszkiewicz \cite[Theorem~1.2]{HMO17} settled $d=1$`

I could not open the TAMS PDF (HTTP 403). If the paper wants to be safe, it can add `(Numbering of the arXiv version.)` to the HMO17
entry, as it already does for EI20 and IN22 (see O2).

**R2. §1.2, who proved (eq:EI) for all \(p>1\).** The cited [IN22, Corollary 1.1] is the weaker bound
\(c_1e^{-c_2d\min\{t,t^{1/(2-\alpha_p)}\}}\) that the paper already quotes correctly in §1. It is not the constant-one bound (eq:EI).

That bound for every \(p\in(1,\infty)\) is [EI20, Theorem 11] in the arXiv numbering (`thm:smoothingR`). Its exponent is
\(\pi/\theta_p=\beta_p\), so it is exactly (eq:EI). Its proof invokes the theorem "[Weissler, Ivanisvili–Nazarov]" (complex hypercontractivity for all \(p\)), and a
commented-out line in the source shows that the earlier version carried the restriction \(p\notin(\frac32,2)\cup(2,3)\). The
paper's history is therefore right in substance, but the pointer is wrong.

- Old: `and Ivanisvili and Nazarov extended it to all $p>1$ \cite[Corollary~1.1]{IN22}.`
- New: `and the complex hypercontractivity theorem of Ivanisvili and Nazarov \cite{IN22} extends it to all $p>1$ (the bound for all $p>1$ is \cite[Theorem~11]{EI20}; \cite[Corollary~1.1]{IN22} is the weaker form quoted above).`

**R3. §5, after the proof of Theorem E: missing ‡ marks.** `STATUS.md` (item list, "new in the paper ‡") lists two statements as new in the
paper:
- "the comparison ‖e^{−tΔ}f‖ ≤ min{1, K_p^{min(d,n−d)}e^{−dt}}";
- "B_p(1) = 1 remark after Thm E".

Both are unmarked in the paper, which by its own convention means "established by both". Both are correct (I checked them), but they
should carry ‡.

- Old: `for all $f\in\cT^n_d$. The proof of (b) is sharp at $d=n-1$`
- New: `for all $f\in\cT^n_d$ \newinpaper. The proof of (b) is sharp at $d=n-1$`

and

- Old: `on $\cT^n_{n-1}$, with equality for $w_S$.`
- New: `on $\cT^n_{n-1}$, with equality for $w_S$ \newinpaper.`

**R4. §7, Proposition 7.1: missing † mark.** The `STATUS.md` table row reads "Proposition 7.1 | Prop 2.1, Cor 2.2 | — | VALID",
so the blind reconstruction did not treat it. It is also not in the STATUS "both" list. Unmarked, it reads as "established by both".

- Old: `\begin{proposition}\label{prop:large}`
- New: `\begin{proposition}\auditonly\label{prop:large}`

## Optional suggestions (not required)

- **O1 (abstract).** \(\sqrt{n/2}\approx0.71\sqrt n\) versus \(k_*(n)<\frac\pi2\sqrt n\), so the range is the limit of the method only up to a constant factor.
  - Old: `so this last range is the limit of the method`
  - New: `so this last range is, up to a constant factor, the limit of the method`
- **O2 (bibliography; Crossref data in `code_audit2/crossref_bib_check.txt`).** All titles, journals, volumes and years agree with Crossref. Where Crossref gave a page range it matches (for LP95 it records only the first page, 1097). Possible completions:
  - HMO17: `no.~7, 4843--4863` (plus the arXiv-numbering note of R1);
  - Vol24: `\textbf{529} (2024), no.~2, Paper No.~127597`;
  - EI23: `no.~1, 469--485`;
  - DDF25: `no.~2, 161--173`;
  - MN14: `1--95`;
  - EI20: `no.~1-2`;
  - Day41: `no.~6`.
  - Zh23 has no volume or page data in Crossref (DOI 10.1090/proc/16367).
- **O3 (Remark 3.3).** The form used, uniform in \(n\) with a fixed sector and bound \(M\), is stated for the cube as [MN14, Theorem 5.6] (Pisier). Only the direction "K-convex ⇒ bounded sector" is used. Citing `\cite[Theorem~5.6]{MN14}` next to `\cite{Pis82}` would help the reader.
- **O4 (§1.3, sentence after Problem 1.3).** "by \cite{IVX24} its analogue for the weak form fails at $p=1$ on levels $c_1n$, $c_1<\frac12$" is loose: those levels are not in the class \(d\ge(1-\varepsilon)n\) of the problem. Suggested wording: `and at $p=1$ the weak form itself fails on levels $c_1n$, $c_1<\frac12$ \cite{IVX24}`.
- **O5 (Table 1 caption, last column).** I recomputed the quantiles from the certificate's candidates (`mass_quantiles_check.txt`):
  - \((100,32)\): 5–12;
  - \((400,96)\): 53–69;
  - \((800,256)\): 73–93.
  
  All seven entries match the certificate functions. But for \((200,64)\), \((400,128)\), \((1600,512)\) and \((800,128)\), the 50% quantile falls on the mirror side: the mass below \(n/2\) is 0.4998, 0.4952, about 0.5 and 0.4973. There the listed range is the 5%–25% quantiles. A precise caption would be: "the Hamming weights from the 5% quantile of the \(L^6\) mass of \(F_0\) to its 50% quantile, or to its 25% quantile when the 50% quantile lies above \(n/2\)".
- **O6 (convention sentence in §1.5).** The standard facts of §2 (Lemmas 2.2–2.4) are unmarked but are not in the STATUS "both" list. Possible wording:
  - Old: `Unmarked statements were established by both.`
  - New: `Unmarked statements were established by both; the standard facts of \S\ref{sec:prelim} are not marked.`
- **O7 (status of the ‡ items).** This audit checked every ‡ item:
  - the six-digit bounds (rerun exactly, and confirmed independently);
  - \(\kappa_p=\ln2\sqrt{p-1}/p\) (0.2583 at \(p=6\));
  - the min-comparison;
  - \(B_p(1)=1\);
  - the Krawtchouk recurrence (confirmed independently for \(n\le10\) by brute force, and by exact-division assertions in all cells; `check_int_krawtchouk.py` itself was not rerun).
  
  If the editors accept this audit, the ‡ marks can be updated accordingly.
- **O8 (cosmetic).** There is one overfull vbox (1.15 pt) and some underfull hboxes in the §9 file list (source lines 476–481).

## What was checked

**1. Constants** (`constants_check.py/.txt`, `corD_tau_mp_check.py/.txt`). Each was derived by hand first.
- **Theorem A.** \(C=2\) and \(\kappa_p=\frac{\ln2}2\sin\omega_p\); at \(p=6\) this is \(\ln2/4=0.1733\). The angle \(\omega_p=\pi\min(1/p,1/p')\) equals Stein's \(\frac\pi2(1-|\frac2p-1|)\).
- **Remark 3.1.** \(\kappa'_6=0.1294\), \(C'_6=e\).
- **Remark 3.2.** \(\varphi_p=\frac\pi2(2-\alpha_p)\), \(\sin\varphi_p=2\sqrt{p-1}/p\), and \(\varphi_p>\omega_p\) for \(p\ne2\). This gives \(\kappa_p=\ln2\sqrt{p-1}/p\), 0.2583 at \(p=6\).
- **Theorem C.** \(\lambda=n-(n^r-a^r)^{1/r}\ge a^r/(rn^{r-1})\), by Bernoulli. Over 2·10⁵ random samples the largest violation was 1.6·10⁻¹², which is rounding.
- **Corollary D.** The chain \(\lambda/d\ge\Phi(c'\theta)/\theta\ge c'^r\theta^{r-1}/r\) holds, with \(\Phi(y)=1-(1-y^r)^{1/r}\) convex and \(\Phi(0)=0\). In 60-digit arithmetic there were 0 failures in 2·10⁵ samples. The 574 float64 "failures" are cancellation in \(1-(1-y^r)^{1/r}\) for tiny \(y^r\); the script prints the samples.
  - (W) ⇒ (B) with \(c_B=1-(1-(c'\theta)^r)^{1/r}\).
  - (B) ⇒ (W) and (C1) with \(c'=c=c_B\), via reflection and (F5). The blind's route gives the weaker \(c_B^r/r\).
- **Theorem E.**
  - (a) \(K_p^{\,n-d}\): reflection plus hypercontractivity.
  - (b) The threshold \(10k^{\alpha_p}\le n/2\iff k\le(n/20)^{1/\alpha_p}\) gives \(\lambda\ge n/2\ge d/2\), i.e. (C1) with \(c=\frac12\). The IN Bernstein inequality applies to real \(g\) because it holds for complex \(g\).
  - (c) \(2^{n-d}\) follows from \(T_k(x)\le2^{k-1}x^k\) for \(x\ge1\). The blind notes \(2^{n-d-1}\) for \(d<n\). \(\sqrt{n/2}\) follows from \(n-k^2\ge n/2\).
  - \(B_p(1)=1\): from \(\|L\|\le\frac12(\|a+L\|+\|a-L\|)\).
- **Proposition 5.1, the \(L^\infty\) statement.**
  - (ii) checked for \(n\le3000\).
  - (iii) At \(k=\lceil k_*\rceil\): \(\lambda\ge n\) and \(T_k(1-2/\lambda)=-1\). \(k_*(n)<\frac\pi2\sqrt n\), and \(k_*/\sqrt n\to\pi/2\).
- **Theorem F.** The affine map sends \(\sigma\mapsto-1\), \(1\mapsto1\), and \(\sigma^2\mapsto-(1+2\sigma)\). \(|P(\sigma^2)|\le T_m(3)\) with \(T_m(3)\le(3+2\sqrt2)^m\), and the rate is \(e^{-dt/2}\).
- **§7.**
  - \(\beta_p\le K_p\) and \(\pi(2-\alpha_p)=4\arctan(1/\sqrt{p-1})\).
  - \(\tau_p(t)-(t-\log\beta_p)\): \(10^{-9}\) at \(t=10\) and \(10^{-27}\) at \(t=30\), in mpmath.
  - EI's \(\theta_p=2\arcsin\frac{2\sqrt{p-1}}p=\pi(2-\alpha_p)\).
  - The HMO rate at \(p=6\) is \(10/26\).

**2. The \(p=6\) certificates.**
- **Reruns** of `code/exact_p6_check.py` (single thread, `nice -n 10`, `run_reruns.sh`):
  - The paper's usage line `1600:512:0.36722 800:128:0.361404:P`: both true; exact values 0.367219208255225 and 0.361403661678727 (`audit2_rerun_paper_usage.txt`).
  - All seven six-digit bounds: true (`audit2_rerun_sixdigit.txt`).
  - The hostile audit's bounds 0.3673 and 10/26: true (`audit2_rerun_audit_bounds.txt`).
- **Independent checker** (`indep_check_p6.py/.txt`). It imports only the candidate generator. It reimplements:
  - the exact dyadic integers;
  - the integer Krawtchouk recurrence, asserting that every division is exact;
  - the exact projection, \(H=2\Delta G\), and the integer/Fraction decision.
  
  It adds a tail test that does not use Krawtchouk polynomials, \(\sum_j\binom nj G_j\,j^m=0\) for \(m<d\), and checks that the level-\(d\) moment is nonzero. It also brute-forces three things for \(n\le10\): the symmetric \(\Delta\) formula, \(K_m(j)=\sum_{|S|=m}w_S\), and the whole pipeline through Walsh coefficients at \((8,3)\), \((10,4)\), \((9,5)\).
  
  Results for all seven cells:
  - 0 tail failures;
  - every claimed bound true;
  - ratios matching Table 1 to 15 digits;
  - sign changes 32, 64, 132, 260, 516, 100, 156, as in the table.
- **Exactness.**
  - The decision is exact. Mode W compares integers (`num6*cden^6 < den6*(cnum*d)^6`); mode P compares `numP*cden < denP*cnum*d`.
  - The projection is exact: integer Krawtchouk values, with the tail condition asserted, and now confirmed independently.
  - Floating point enters only in generating the candidate, so it affects quality, not validity.
  - The six-digit values are certified by the integer comparisons. The truncated "exact value" digits agree with my integer sixth-root evaluation.
- **"No \(c'>0.3673\) works in (W) at \(p=6\)"** (AUDIT.md) is correctly stated. The paper's stronger "best constant < 0.36722" is also correct: the supremum of admissible \(c'\) over all \(n\ge d\ge1\) and real \(f\in\mathcal T^n_d\) is at most 0.3672192083 < 0.36722.
  - This is an upper bound only. No positive lower bound is known at proportional levels.
  - A value "≤ 0.367219" would be rounded the wrong way and is not established; the paper correctly does not use it.
  - Proposition G(b) shows that (C1) fails at the HMO rate \(10/26\), through Lemma 2.2. The relative moments quoted in §8 match the stored and rerun outputs; at \(n=1600\) the value underflows double precision.
- **§8 numerics** (`numerics_crosscheck.py/.txt`). The quoted figures match the stored outputs:
  - 0.714 at \(p=6\) (\(n=11\), \(d=4\)) and 0.839 at \(p=1.25\) (\(d=3\));
  - \(d=n-1\) gives exactly 1;
  - the \(d=16\) row (0.503, 0.493, 0.489, 0.487) and the \(p=1.25\) row (0.653 … 0.485);
  - "at most 0.70" (0.696) and "about 0.58" (0.58–0.60);
  - the Bernstein ratios 2.09k / 2.18k / 2.23k (at most 0.713n; at most 1.90k at \(k=0.16n\));
  - the Stroock–Varopoulos fractions 0.70, 0.48, 0.13, 2.9e−3, 1.0e−6.

**3. Citations** (arXiv sources in `/tmp/a2refs`, plus Crossref).

| Citation | Status |
|---|---|
| IN22 Cor 1.1 (as quoted in §1), Cor 1.3 (\(10k^{\alpha_p}\), complex \(g\)) | correct |
| IN22 Cor 1.1 for (eq:EI) | wrong pointer (R2) |
| EI20 Thms 1, 4, 10, 11 | correct, arXiv numbering with a shared counter; EI20 assumes no scalar field |
| HMO17 Thm 1.1 | should be 1.2 (R1) |
| MN14 Remark 5.5 (question), Lemma 5.4 (Meyer) | correct |
| MN14 Theorem 5.6 (Pisier) | gives the form used in Remark 3.3 |
| DDF25 Prop 1.8, and its remark attributed to Eskenazis | correct |
| EI23 (Gauss, dimension one) | correct |
| IVX24 (\(c_1<\frac12\), "a major open problem") | correct |
| Zh23 quote | verbatim |
| Vol24 | correct |
| Pazy Thm 2.6.13 | confirmed by an independent citation (arXiv:2404.06250 cites Pazy Thm 6.13 for \(\|(-A)^\alpha T(t)\|\le C_\alpha t^{-\alpha}e^{\omega t}\)) |
| Pazy Thm 2.5.2 | the standard characterization of analytic semigroups; book not opened |
| Stein Ch. III §2 Thm 1, Clarkson Thm 2, LP95 | not opened (books, or HTTP 403). The statements as used are the standard ones (the hostile audit reports checking Stein and Clarkson), and §3 also gives a self-contained Stein-interpolation argument |

**4. Scope and credit.**
- The abstract and introduction match the theorems, with nothing claimed beyond them.
- Theorem A is credited as known in substance (Pazy; the device of EI20; the DDF25 remark).
- The novelty labels match AUDIT.md: Lemma B, Theorem C, Corollary D, Remark 4.1 and Proposition 5.1 are new and elementary; the statements of Theorems E and F are new but immediate.
- The conjecture, (W) and (C1) are stated as open for every \(p\ne2\). The smallest missing lemma is Problem 1.3, with the right equivalence (Corollary D at \(\theta=1-\varepsilon\)).
- `constructor_A.md` and `blind_reconstruction_A.md` agree with all of the paper's constants. The blind found no statement false.

**5. Formalities and build.**
- The author line and `pdfauthor` are exactly "Curated by Paata Ivanisvili".
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents."
- No other company names appear.
- Scratch build in `/tmp/a2build` (3 pdflatex passes): exit 0, no undefined references or citations, 12 pages, and the `pdftotext` output is identical to the shipped `main.pdf`.
- The fixed text was test-compiled in a second scratch copy, `/tmp/a2fixed`, with R1–R4 applied together with O1, O4 and O6. Every old text matched exactly once. The build gives exit 0, 12 pages, no undefined references, and the same single overfull vbox.

## Files in `code_audit2/`

| file | what it does |
|---|---|
| `run_reruns.sh` | reruns `code/exact_p6_check.py` |
| `audit2_rerun_paper_usage.txt`, `audit2_rerun_sixdigit.txt`, `audit2_rerun_audit_bounds.txt`, `reruns.done` | the rerun outputs |
| `indep_check_p6.py`, `indep_check_p6.txt` | the independent certificate checker and its output |
| `constants_check.py/.txt`, `corD_tau_mp_check.py/.txt` | the constants checks |
| `mass_quantiles_check.py/.txt` | Table 1, last column |
| `numerics_crosscheck.py/.txt` | the §8 figures |
| `crossref_bib_check.py/.txt` | the bibliography check |

## Confirmation round (revision 1)

Object: commit 5adb6c41, with `main.tex` md5 `4309da2201f54557b8a723c7a3421dbd` and `main.pdf` md5
`23337c18be0017a456bccc5ff2af17f8` (working tree). Both md5s were verified. I compared against version 1 with a word diff of `main.tex` (f17f324b → 5adb6c41, 35 lines changed) and read the
revision notes in `STATUS.md`. I still have not read `AUDIT_paper_1.md` or `code_audit1/`. I judged audit 1's fixes from the diff alone and
recomputed them independently. No git writes; `main.tex` not edited.

### Verdict: **PASS**

All four of my required fixes are applied, and the legend matches the marks. Audit 1's fixes introduce no new error. The rebuild is
clean, and the formalities hold. No fix remains.

### 1. The required fixes of my report

Each new text occurs exactly once, and each old text is gone.

- **R1.** The text now reads `\cite[Theorem~1.2]{HMO17} settled $d=1$`. The bibliography entry adds "no. 7, 4843–4863" and "(Numbering of the arXiv version.)".
- **R2.** The writer merged both audits' wordings: "Eskenazis and Ivanisvili [EI20, Theorem 11] proved, for every \(p>1\) and complex \(f\in\mathcal T^n_d\), the bound with constant one (1.1), where for \(p\in(\frac32,2)\cup(2,3)\) the proof uses the complex hypercontractivity theorem of Ivanisvili and Nazarov [IN22] (the first arXiv version of [EI20] excluded these \(p\); [IN22, Corollary 1.1] is the weaker form quoted above)." I checked each part against the sources:
  - The current arXiv EI20 Theorem 11 (`thm:smoothingR`) is (1.1) for every \(p\in(1,\infty)\). Its proof uses the theorem "[Weissler, Ivanisvili–Nazarov]", in which IN19 supplies the range \((\frac32,2)\cup(2,3)\).
  - The EI20 arXiv **v1** source (Feb 2019, fetched to `/tmp/a2refs/1902.02406v1`) states the same theorem only for \(p\in(1,\infty)\setminus\big((\frac32,2)\cup(2,3)\big)\). So the historical parenthetical is accurate.
  - [IN22, Cor. 1.1] is the \(c_1e^{-c_2d\min\{t,t^{\beta_p}\}}\) bound.
  
  The merged sentence is correct, and it says more than my proposed wording did.
- **R3.** ‡ now follows both "for all \(f\in\mathcal T^n_d\)" (the min-comparison) and "with equality for \(w_S\)" (\(B_p(1)=1\)).
- **R4.** The text now reads `\begin{proposition}\auditonly\label{prop:large}`.
- **Legend.** It is consistent with the marks. Enumerating every `\auditonly`, `\blindonly` and `\newinpaper` in `main.tex` gives:
  - † on Proposition G, Remark 3.3, Remark 4.1, Proposition 5.1(ii), Proposition 7.1, and \(\beta_p\le K_p\);
  - ∗ on Proposition 5.1(iii);
  - ‡ on the six-digit bounds (§1.3 and the Table 1 caption), the crossover (Remark 3.1), the proof of \(\varphi_p>\omega_p\) and the closed form of \(\kappa_p\) (Remark 3.2), the dyadic-embedding sentence (Remark 4.1), the min-comparison and \(B_p(1)=1\) (§5), the Krawtchouk check (§8), and the two code entries (§10).
  
  This is exactly STATUS note 4 and its item table. The new ‡ clause, "each was checked in, or taken from, the audits of this paper", is now true for every ‡ item. In this round I also reran `code/check_int_krawtchouk.py`, which reproduces its stored output (0 mismatches against the explicit sum for \(n\le60\); 0 orthogonality failures for \(n\in\{50,200\}\), \(m,l<40\)), and `code/table1_quantiles.py` (below). "Unmarked … both verification passes; the standard facts of §2 are not marked" is my O6, as written.
- **My optional items.**
  - O1, O3, O4 and O6 were applied as written. The O2 bibliography data match `crossref_bib_check.txt`.
  - O5 is superseded by audit 1's Table 1 fix, whose convention is precise (see §2 below).
  - O8 was partly applied. No underfull lines remain; the 1.15pt overfull vbox on the title page remains, which is cosmetic.
  - The skipped "S8" is audit 1's item, not mine; my report has no S8. Leaving `code/exact_p6_check.py` byte-identical is reasonable. Exact division in its Krawtchouk recurrence is already confirmed by the exact-division assertions of `indep_check_p6.py` in all seven cells, and by `check_int_krawtchouk.py`.

### 2. Audit 1's fixes: no new error

- **Remark 3.1, crossover** (`crossover_rev1_check.py/.txt`, 40 digits).
  - The identity \(\kappa_p/\kappa_p'=2\ln2\cos(\omega_p/2)\) holds; the residual is \(10^{-40}\).
  - \(\omega^*=2\arccos\frac1{2\ln2}=1.5301006042\ldots\), \(p_+=\pi/\omega^*=2.0531935252\ldots\), and \(p_-=p_+'=1.9494931141\ldots\).
  - Root-finding on \(\kappa_p-\kappa_p'\) gives the same two roots, and there are exactly two sign changes on \(p\in(1,21)\).
  - \(\kappa_2=0.346574\), \(\kappa_2'=0.353553\), \(\kappa_6=0.173287\), \(\kappa_6'=0.129410\), and \(\min_pC_p'=e\).
  
  So the following statements are correct: the rate \(\kappa_p\) is larger exactly for \(p<1.94949\ldots\) and \(p>2.05319\ldots\); the rates are equal at those two values; between them the contour rate is larger; and the constant 2 is smaller than \(C_p'\ge e\). "Neither bound implies the other" is also right. Between the two crossover points, \(2<C_p'\) makes Theorem A's bound better at small \(t\), and \(\kappa_p'>\kappa_p\) makes the contour bound better at large \(t\).
- **Remark 3.2, proof of \(\varphi_p>\omega_p\).**
  - For \(p>2\), \(1+u^2=\frac{p^2}{4(p-1)}\) with \(u=\frac{p-2}{2\sqrt{p-1}}\), so \(\cos\varphi_p=\frac{u}{\sqrt{1+u^2}}=1-\frac2p\). Also \(\omega_p=\frac\pi p\).
  - The angle inequality reduces to \(\sin^2\frac{\pi x}2<x\) for \(x=\frac1p\in(0,\frac12)\). This holds because \(f(x)=\sin^2\frac{\pi x}2-x\) has \(f''=\frac{\pi^2}2\cos\pi x\ge0\) on \([0,\frac12]\) and \(f(0)=f(\frac12)=0\).
  - Both angles are invariant under \(p\mapsto p'\).
  
  All of this was checked numerically to \(10^{-40}\).
- **Remark 4.1** (δ independent of \(n\)). Sending \(f\) to \(\sum_xf(x)1_{I_x}\), with dyadic intervals \(I_x\) of length \(2^{-n}\), is an isometry of \(L^p(\Omega_n;X)\) into \(L^p([0,1];X)\). A modulus of convexity of a space is one for each of its subspaces. The hypothesis is now stated for \(L^p([0,1];X)\). Correct.
- **Table 1, last column, and caption.**
  - I reran `code/table1_quantiles.py` single-threaded at `nice -n 10`. The output (`rev1_rerun_table1_quantiles.txt`) is identical to `code/table1_quantiles.txt` apart from timings.
  - My independent exact recomputation (`table1_rev1_check.py/.txt`) uses the same deterministic candidates. It converts the dyadic \(F_0\) to integers exactly, with a signed-mantissa self-test, and computes the masses \(\binom nj A_j^6\), the cumulative sums and the quantile comparisons in integer arithmetic.
  - The 5%/95% quantiles on \(j<n/2\) are 5–10, 13–21, 32–42, 71–84, 152–169, 52–62 and 154–169, as in all seven rows.
  - The low-side shares are 0.50050, 0.49980, 0.49519, 0.50032, 0.49324, 0.50140 and 0.49725. These lie inside the caption's "between 0.493 and 0.502".
  - The header "mass at \(j\approx\)" and the caption ("5% and 95% quantiles of the \(L^6\) mass \(\binom nj F_0(j)^6\) restricted to \(j<n/2\)") describe exactly what is tabulated.
  - The new column is ‡ through its §10 code entry, not in the table itself. No action is needed.
- **§9.** The medians of the low-side mass at \(d=0.32n\) are \(0.0700n\), \(0.0850n\), \(0.0925n\), \(0.0975n\) and \(0.1013n\) for \(n=100,\ldots,1600\), so "from \(0.07n\) to \(0.10n\)" is right. Restricting the "near \(0.1n\)" sentence to \(p=6\), \(d=0.32n\) is also right.
- **Smaller changes.** None of these introduces an error.
  - §7: "by (1.1) and the trivial bound for \(t\lesssim\frac1d\) the whole difficulty is the window \(\frac1d\ll t\ll1\)" is correct, since (1.1) gives a linear rate on every half-line \(t\ge\tau_0\).
  - The §1.2 parenthetical on Lemma 2.4 (real and complex \(X\)) is correct.
  - The renamings \(\psi\) and \(\xi\) in Remark 3.1 leave no stale \(\phi\) there. The remaining \(\phi\) are local functions in Lemma 2.2 and Proposition 7.2, unchanged since version 1.
  - The bibliography completions match Crossref.

### 3. Rebuild and formalities

- **Rebuild.** Scratch copy `/tmp/a2rev1build` (`main.tex` md5 `4309da22…`), four pdflatex passes:
  - every pass exited 0;
  - no LaTeX or package warnings, and no undefined or multiply defined references;
  - no overfull or underfull `\hbox`; one overfull `\vbox` of 1.15pt on the title page, which is cosmetic and unchanged;
  - 12 pages; `pdfinfo` gives Author "Curated by Paata Ivanisvili", with Creator and Producer empty;
  - the `pdftotext` output is identical to the shipped `main.pdf`, and there is no "??".
- **Formalities.**
  - The author line is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and `pdfauthor` matches.
  - The acknowledgment "This work was done with Grok Bot and Cursor agents." occurs exactly once.
  - A case-insensitive search for company and product names finds only "an AI assistant" and "an AI assistant" in that line, both in the source and in the PDF text. The new code files contain none.

Note for `STATUS.md`, not the paper: the md5 recorded there for `AUDIT_paper_2.md` (`87ee35f8…`) predates this appended section.

Files added in `code_audit2/` this round:

| file | what it does |
|---|---|
| `crossover_rev1_check.py/.txt` | the crossover and angle checks |
| `table1_rev1_check.py/.txt` | the exact Table 1 check |
| `rev1_rerun_table1_quantiles.txt`, `rev1_rerun_check_int_krawtchouk.txt` | the reruns |
| `run_rev1.sh`, `run_rev1b.sh`, `rev1.done`, `rev1b.done` | the run scripts and their completion markers |
