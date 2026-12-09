# Paper audit 2 of version 2: `paper/mps-inequality/` (N138)

Auditor 2, working independently of auditor 1 (no use of auditor 1's files or downloads).
Object: `main.tex` md5 0e6caafc60fda57d8b89a33fc7591a1d (= commit 1a961cfd) and the working-tree `main.pdf`
md5 5be0c04d8a39c399b49a85a20d490799 (17 pages); code in `code/` at commit 1a961cfd.
Text diff used: `git diff 724d6d11 1a961cfd -- paper/mps-inequality/main.tex` (TeX only; no PDF was diffed or parsed).
Scratch code and outputs: `paper/mps-inequality/code_audit2_v2/` (four scripts, text outputs, total < 40 kB).

## Verdict: PASS WITH FIXES

The mathematics of version 2 is correct and complete as written. Theorems A, B, C and D, Corollary E, Lemmas 6.1–6.6
and Proposition 6.7 check line by line, and the constants 251.6, 61.94, 313.5 and 260.1 are right. Both required fixes
are numerical statements in Remark 6.11 (`rem:numerics`), which no proof uses.

### Required fixes

Both are in Remark 6.11, second paragraph (`main.tex` line 584, the paragraph beginning "We also computed the dual
functions of Proposition~\ref{prop:dual}").

**Fix 1 (an upward-leakage figure contradicts the cited scripts).**

- Old: `and the upward leakage is at most $0.117$ for runs of length at least $32$`
- New: `and the upward leakage is at most $0.214$ for runs of length at least $32$`

Reason: the sentence summarises the random-phase computations at \(\eta=0.03,\ \varepsilon=0.25\) of the three cited
scripts. 0.117 is the maximum over `dual_check.txt` only (0.1166 at \(M=32\)). The cited `dual_indep.txt` has the
row "eta=0.03, eps=0.25 … Thm B a=64 u=rand", a random-phase run of length 64 with \(2^{15}\) frequencies in
\(\frac12+\mathbb Z\) above it, with upward leakage 0.2132. I checked independently in `code_audit2_v2/dual_mini.txt`
(fresh random draws, same \(\eta,\varepsilon\)):

- a run of 64 with \(2^{15}\) points above gives 0.11–0.49;
- a run of 32 with 32 points above gives 0.090–0.186.

So these values depend on the draw. They all stay far below the bound \(L_{\rm up}(0.25)=6.762\). The new figure 0.214
bounds the maximum, 0.2132, of the cited random-phase computations at \(\varepsilon=0.25\) for runs of length at least 32,
which is what the sentence ("the computed …") claims.

**Fix 2 (rounding).**

- Old: `and the contribution $0.512$ of $T_0$ is within`
- New: `and the contribution $0.511$ of $T_0$ is within`

Reason: this contribution is an explicit finite sum, \(\sum_{k=1}^{500}\bigl|\sum_{n=0}^{16383}\frac{(-1)^n}{501+n}\,\mathrm{sinc}(-\tfrac12-k-n)\bigr|\)
(ranks \(500+i\), points \(-\tfrac12-k\), matching the configuration of `dual_indep_C.py`). In mpmath it equals
0.5114999269, and my grid implementation gives the same. `dual_indep_C.txt` prints it as 0.5115. The remark ends
"Values are rounded to the digits shown", so the value must be printed as 0.511. "Within 4%" stays true (3.1%).

## 1. Mathematics (own check)

**Lemma 6.1 (absorption).**

- \(\int_I fT=\sum_\lambda a_\lambda\int_I e_\lambda T\) and \(a_\lambda u_\lambda=|a_\lambda|\), so the real part over \(\Gamma\) is at least \((1-\rho_0)\sum_\Gamma|a|w\).
- Ingham's inequality (1.2), \(\max|a_\lambda|\le 2\int_I|f|\), bounds the off-run part by \(2L\int_I|f|\).
- \(|\int_I fT|\le\|T\|_\infty\int_I|f|\). The lemma is correct.
- The attribution of (1.2) is right: Ingham [In2] reached \(T=1/\gamma\) with \(A_1=\frac12\), after proving the case \(T>1/\gamma\) in [In1]. So is the pointer to [JKSW, Theorem 1.4 and the paragraph after it], checked in arXiv:2409.07093v1.

**Lemma 6.2 (Bessel bound).**

- The displayed identity follows from \(\sin\pi x=\frac1{2i}(e(\frac x2)-e(-\frac x2))\). Each off-diagonal form is at most \(\pi\sum|c_k|^2\) by Montgomery–Vaughan, so the total is at most \(2\sum|c_k|^2\). The duality and Cauchy–Schwarz steps give the stated bound.
- The inequality used is [MV, Theorem 2, (1.6)] with \(\delta=1\), on the real line. I checked this in the published paper, J. London Math. Soc. (2) 8 (1974) 73–82; the bibliography entry is correct.
- Numerically (`lemmas_check.txt`), the identity holds to \(10^{-15}\), and the constant 2 is sharp: the largest Gram eigenvalue for \(\gamma\{0,\dots,n-1\}\) tends to \(2/\gamma\) (1.9949 at \(\gamma=1.002\), \(n=1500\)).

**Lemma 6.3 (contour identity) and the summed bound.**

- Coefficient form: \(\int_I e_{s+k}=(-1)^k\sin\pi s/(\pi(s+k))\), then Cauchy–Schwarz for absolute convergence, then Fubini via \(\frac1{s+k}=\int_0^1r^{s+k-1}dr\).
- Summed form: \(s_i\ge K+i\) gives \(\sum_i r^{s_i-1}\le r^K/(1-r)\). On a coset, \(|\sin\pi s|=|\sin\pi\theta|\).
- All correct. The slit-contour remark after the lemma is also right.
- Numerical check: agreement to \(10^{-10}\)–\(10^{-29}\) for three non-polynomial \(V\in H^\infty\) and \(s=0.37,1.5,3.81,10.5\).

**Lemma 6.4 (MPS pieces with rank weights).**

- (i): \(|\Gamma_j|\le2^j\) because \(R\) is injective, and the weights are at most \(2^{-j}\), so \(\|f_j\|_\infty\le1\) and \(\|f_j\|_2\le2^{-j/2}\).
- (ii): \(|1-e^{-w}|\le|w|\) for \(\operatorname{Re}w\ge0\) and \(\|h_r\|_2\le\sqrt2\|f_r\|_2\) give \(\|g_j-1\|_2\le\eta\sqrt2\sum_{r>j}2^{-r/2}=\eta\sqrt2\,2^{-(j+1)/2}/(1-2^{-1/2})=\kappa\eta2^{-j/2}\).
- (iii): concavity gives \(x\le E_\eta(1-e^{-\eta x})\) on \([0,1]\), and the sum telescopes.
- (iv): for \(j<j(n)\) the term vanishes because \(R\) is increasing and \(g_j\varphi_j-1\in H^\infty\). For \(j\ge j(n)\), Cauchy–Schwarz gives \(\beta2^{-j}\). The total is \(2\beta2^{-j(n)}<4\beta/R(n)\).
- The remark on [JS] is accurate in arXiv:2311.17714v1:
  - §3.3 is the MPS proof and Lemma 3.11 is the dual function;
  - Lemmas 3.12–3.17 build it, and the \(g_{j,k}\) appear in Lemma 3.15;
  - the proof of 3.11 uses the factor 3 where \(\kappa=3.414\ldots\) is what (ii) gives, which changes only their numerical constant.

**Lemma 6.5 (cutoffs).** \(|1+z+\delta|^2-|1+z|^2=2\delta\operatorname{Re}(1+z)+\delta^2>0\) on the closed disc. The geometric series gives \(\|v_\delta-1\|_2^2=\delta/(2+\delta)\), which I confirmed on a \(2^{22}\) grid.

**Lemma 6.6.**

- The split at \(x_0=1/(K+1)\), the bound \((1-x)^K\le e^{-Kx}\) and \(E_1(K/(K+1))\le E_1(\frac12)=0.55977\) are all correct.
- Grid check with \(J\) computed exactly by the recurrence \(J_{K-1}=(J_K+1/K)/(1+\delta)\), \(0\le K\le20000\), \(10^{-8}\le\delta\le10\): minimum margin \(+2.5\cdot10^{-11}\).

**Proposition 6.7.**

(a) and (b) follow from Lemma 6.4 with \(\beta=\kappa\eta+\varepsilon/\sqrt2\), using (6.1).

(c), upward leakage:

- \(\mu-n_i\ge m-i+1\), and \(|g_j\varphi_j(-r)|\le(1-r)/(1-r+\delta_j)\), so Lemma 6.3 gives \(J(m-i,\delta_{j(i)})/\pi\).
- With \(\delta_{j(i)}\ge\varepsilon^2/(\ell+i)\), the first range is at most \(\varepsilon^{-2}\).
- The second range:
  - is monotone in \(x\) because \(\log(1+y)\ge y/(1+y)\);
  - satisfies \(\log(1+\frac i{k\varepsilon^2})\le2\log\frac1\varepsilon+\log(1+\frac mk)\);
  - and \(\int_0^{1/2}\log(1+1/y)\,dy=\log\frac32+\frac12\log3=0.954771\).
- The total is \(2\log\frac1\varepsilon+2.47\). Correct.
- Check of both ranges separately, with the true \(\delta_{j(i)}\), for \(\varepsilon\in\{0.05,0.1201,0.122,0.25,0.5,1\}\), \(\ell\le10^5\), \(m\le4096\): the largest ratios are 0.69 (first range, \(\varepsilon=1\)) and 0.51 (second range).

(d), downward leakage:

- \(n_i-\sigma_k\ge i+k-1\).
- The \(k=1\) terms sum to \(H_\ell/\ell\).
- The \(k\ge2\) terms, compared cell by cell with \(\int_0^\infty\!\int_0^\ell\), give \(\pi^2/6\) (the substitutions are right). So the \(T_0\) part is at most \((1+\pi^2/6)/\pi=0.841909<0.8420\).
- Exact double sum \(\frac1\pi\sum_{j\le\ell}(H_\ell-H_{\ell-j})/j\), checked against the literal series: it is below the bound for all \(\ell\le3000\) and for \(\ell=10^4,10^5,10^6\). It equals 0.523567 at \(\ell=10^4\) (bound 0.523910), so "at least 0.5234" is right.
- \(D\) part: \(\|D\|_2\le\kappa(\kappa\eta+\varepsilon/\sqrt2)2^{-j_0/2}\). Lemma 6.2 dualised with \(p\le\ell\) points, together with \(2\ell<2^{j_0+2}\), gives \(<2\kappa(\kappa\eta+\varepsilon/\sqrt2)\). For \(\ell=0\) there is nothing to prove.

**Theorems B, C, D, A and Corollary E.**

- The translations, the ranks (\(\ell=0\); \(\ell=k-1\); \(\ell=\#\{\lambda<n_1\}\)) and the sides of \(\Lambda\setminus\Gamma\) are right.
- Recomputed in mpmath (`constants_check.txt`):

| Constant | Value | Components |
|---|---|---|
| \(C_B\) | 251.552288 | \(E=58.98096\), \(\rho_0=0.578600\), \(L_{\rm up}=23.511549\) |
| \(C_C\) | 61.935193 | \(E=30.35354\), \(\rho_0=0.457505\), \(L=1.623009\) |
| \(C_D\) | 260.068789 | \(E=60.38163\), \(\rho_0=0.567764\), \(L=24.203555+1.811233\) |
| \(C_B+C_C\) | 313.4875 | \(\le 251.553+61.936=313.489\le313.5\) |

- Nelder–Mead minima are 251.5516, 61.93516 and 260.0683, so the stated parameters are optimal to the digits shown, and 61.94 cannot be rounded to 61.9.
- Corollary E: \(k\) maximal runs means \(k-1\) non-integer gaps, so at least \(1/(260.1\rho)-1\) non-integer gaps. "\(H_N>130.05k\)" is exactly the condition under which Corollary E beats \(1/(2H_N)\).

**Independent dual-function implementation** (`code_audit2_v2/dual_mini.py`; written from the formulas of Lemmas 6.4–6.5 and Proposition 6.7). It reproduces Remark 6.11's alternating-phase figures:

| Configuration | Quantity | Value | Paper |
|---|---|---|---|
| alternating phases, \(\eta=0.0171\), \(\varepsilon=0.122\), run \(\{1..64\}\), \(2^{15}\) points in \(\frac12+\mathbb Z\) | upward leakage | 2.8182 | 2.818 |
| same | sup norm, own error | 4.210, 0.0570 | |
| \(u=1\), run of 512 | sup norm | 6.464 | 6.46 |
| Theorem C configuration (\(\ell=500\), run of 16384, \(\eta=0.0335\), \(\varepsilon=0\)) | downward leakage | 0.4949 | 0.495 |
| same | \(T_0\) part, \(D\) part | 0.5115, 0.0166 | |

Every computed sup norm, own error and leakage is within the proved bounds.

## 2. Flagged items

1. **Lemma 6.2 via Montgomery–Vaughan.** The derivation is correct and complete. The cited inequality is [MV, Theorem 2]; [MV, Theorem 1] is the cosecant version on the circle. `STATUS.md` calls it "its main theorem", which is inaccurate but does not affect the paper. See suggestion S1.
2. **Proposition 6.7.** Correct; see §1.
3. **Hardy-space paragraph (§6.1).** Correct:
   - \(\|\psi^\natural\|_2^2=\hat\psi(0)^2+4\sum_{k\ge1}|\hat\psi(k)|^2\le2\|\psi\|_2^2\);
   - \(\operatorname{Re}\psi^\natural(z)=P[\psi]\), so \(|G|\le1\);
   - Fatou's theorem identifies the boundary values of \(\psi^\natural\) and of \(G\), and \(G\) is the Poisson integral of its bounded boundary function, so \(\exp(-\psi^\natural)\in H^\infty\) with modulus \(e^{-\psi}\);
   - the product and spectral-vanishing statements are right.
4. **Reference numbering from arXiv v1.** I verified it against my own downloads, kept in `/tmp`:
   - JS (2311.17714v1): §2.2 is Ingham's sets, §3.3 the MPS proof, Lemma 3.11 the dual function, Lemmas 3.12–3.17 build it, Lemma 3.15 introduces \(g_{j,k}\), §5 is the open problems;
   - JKSW (2409.07093v1): Theorem 1.4 and the paragraph after it.

   All correct.
5. **Questions 8.1–8.3.**
   - 8.1: \(C^{(1)}=C_{\mathbb Z}\) and \(C(1)=\inf_kC^{(k)}\). The expectation after it is marked "We expect".
   - 8.2: the twisted dyadic blocks \(\theta_i+\{2^i,\dots,2^{i+1}-2\}\) have junction gaps \(2+\theta_{i+1}-\theta_i>1\) and about \(\log_2N\) runs. \(1/(260.1m)\) is indeed weaker than \(1/(2H_N)\), so the question is genuinely open.
   - 8.3: cosets are at distance \(\ge1+\min(\theta,1-\theta)\).
   - All are well posed and consistent with Theorem D and Corollary E.
6. **Unused tail bound in `bounds_check.txt`, part (b).** Confirmed wrong:
   - the script prints \(a^2/(\pi s_{\max}^2)\) (\(2\cdot10^{-6}\) at \(a=10^4\)), but the omitted tail is about \(a/(\pi s_{\max})=8.0\cdot10^{-4}\);
   - the printed partial sum 0.52277 against my exact value 0.523567 shows the gap;
   - `checks_elementary.txt` gives 0.523408 with the valid tail bound \(1.6\cdot10^{-4}\).

   The paper's 0.5234 agrees with the valid computation and with the exact value, and the paper cites `bounds_check.py` only for the J-sum, so the paper is unaffected. See suggestion S5.

## 3. Consistency

- **Abstract and introduction match the theorems.**
  - Theorem A (313.5) covers every set with at most one non-integer gap, including \(\Lambda_M^\theta\) and the translates of Ingham's sections.
  - Theorem D (260.1) and Corollary E match their proofs in §6.
  - The proof sketch in §1.3 describes the downward pairings correctly ("a discrete Hilbert transform plus a term controlled by a Bessel inequality").
- **Question 7.1 of version 1** (the two-block question; it is Question 7.1 in the version 1 source) is answered explicitly in §1.3, "Theorem A answers this question positively, uniformly in \(\theta\)", and again in §8.
- **Open problems.** Uniformity in \(k\) (Q8.1), dyadic twists (Q8.2) and interleaved / bounded-gap classes (Q8.3) are present. Q8.4–8.5 are carried over from version 1.
- **Credits (§1.5) and verification (§1.6)** are accurate apart from the precision points in suggestions S1 and S4.
- **Numbering and cross-references.** All labels resolve. Theorems are lettered A–D and the corollary E, through `\setcounter`. Lemmas 6.1–6.6, Proposition 6.7, equation (6.1), Remarks 6.8–6.11 and Questions 8.1–8.5 match the `.aux` file. The fresh log has no undefined references or citations.

## 4. Scripts rerun

The runs were copied to `/tmp`, run with `nice -n 10 timeout 600`, single-threaded BLAS, and at most two processes at
once. Outputs were compared byte for byte with the stored files.

| Script | Time | Result |
|---|---|---|
| `protected_runs/constants.py` | 0 s | identical |
| `protected_runs/bounds_check.py` | 10 s | identical |
| `protected_runs/leak_growth.py` | 2 s | identical (Remark 6.9 figures confirmed) |
| `protected_runs/dual_check.py` | 46 s | identical |
| `two_block_direct/constants.py` | 0 s | identical |
| `protected_runs_indep/checks_elementary.py` | 27 s | identical |
| `protected_runs_indep/dual_indep_C.py` | 23 s | identical |
| `protected_runs_indep/dual_indep.py` | 279 s | identical |
| `check_constants.py` (v1) | 0 s | identical |
| `verify_tables.py` (v1; recomputes §7.2–7.5 values from `configs/`) | 9 s | identical |
| `hardy_family.py` (v1) | 1 s | identical |
| `dd_margin.py` (v1; Table `tab:dd`) | 70 s | identical apart from the wall-clock column |

- All exit codes were 0 and all stderr was empty.
- The remaining version 1 scripts are search, optimisation and export drivers: `search.py`, `continuation.py`, `littlewood.py`, `delta_profile.py`, `two_block.py`, `families.py`, `integer_coeffs.py` and `export_configs.py`.
  - They are unchanged between 724d6d11 and 1a961cfd; the diff touches only the three new directories.
  - Their stored configurations are re-evaluated by `verify_tables.py`, which covers the tables of §7.2–7.4 and the two-block values of §7.5.
  - I did not rerun them.
- A `/tmp` copy of `dual_check.py` printing more digits gives:
  - largest relative error 0.127162 (paper: "at most 0.127", see S2);
  - largest sup norm 2.79327 without cutoff and 2.75312 with it (paper: "at most 2.80", correct).
- All other figures in Remarks 6.9 and 6.11 agree with the outputs to the digits shown, apart from Fixes 1–2. These include 9.41, 76.16, 0.14 (0.1391), 0.5234, 0.5239, 1.973 (1.9726), 0.559, 2.818, 0.495, 0.528, 6.46, the uncut leakages 0.534 / 1.473 / 2.233 / 2.998 / 3.509, 0.766 and 0.143.

## 5. Author line, acknowledgment, names

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 39) and `pdfauthor={Curated by Paata Ivanisvili}` (line 6) are exact. `pdfinfo` reports exactly this Author, with empty Creator and Producer.
- The acknowledgment section (line 704) consists of the required acknowledgment sentence, matching the task text verbatim.
- A case-insensitive search of `main.tex` for company, lab and product names, "@", web domains, universities, institutes, departments, `\address`, `\email` and `\thanks` finds nothing except that required sentence. The new code directories and this audit's files are clean.

## 6. Fresh build

- Built in `/tmp/audit2v2_build` (two pdflatex passes) from the TeX file with md5 0e6caafc60fda57d8b89a33fc7591a1d.
- Output: 17 pages, 465755 bytes, the same page count and size as the working-tree `main.pdf`.
- The log is clean: no warnings, no undefined references or citations, no overfull or underfull boxes. The only word match is the `infwarerr` package banner.

## Optional suggestions

- **S1.** Cite the theorem precisely in §1.5 and in the proof of Lemma 6.2: "\cite[Theorem~2]{MV}". One could add that Lemma 6.2 is a form of [MV, Corollary 2], which Montgomery and Vaughan deduce from their Theorem 2 in the same way.
- **S2.** Remark 6.11, "at most $0.127$": the maximum is 0.127162. This is fine under the stated round-to-nearest convention, but for an upper bound "$0.128$" would be safer.
- **S3.** Remark 6.9: "The frequencies below the run are handled by Lemma~\ref{lem:bessel}, which works because there are only $\ell$ of them" is only half of the proof of 6.7(d). Suggested replacement: "The frequencies below the run are handled by the explicit discrete Hilbert sum for $T_0$ and, for $D=T-T_0$, by Lemma~\ref{lem:bessel}, which works because there are only $\ell$ of them".
- **S4.** §1.6: the blind reconstruction also had the published literature (including the survey) and the summary of the problem and known results, not only the statements and the first version. Suggested wording: "…Corollary~\ref{cor:E}, the first version of this paper and the published literature".
- **S5.** `code/protected_runs/bounds_check.py` line 36: use `tail = a / s[-1] / np.pi`, which is valid because the inner sum is at most \(a/s\), and regenerate. Alternatively, say in Remark 6.11 that 0.5234 comes from `protected_runs_indep/checks_elementary.py`.
- **S6.** Remark 6.11, the "0.14" sentence: write the modified sum explicitly as \(\sum_iJ(m-i,\varepsilon^2/(\ell+i))/(\ell+i)\), since the displayed sum has denominator \(i\). One could also add that random 1-separated sets understate the Bessel constant, which is sharp (\(\gamma\mathbb Z\), \(\gamma\downarrow1\)).

## Confirmation round (version 2, revision 1)

Object: source commit 5662bfaa. I verified both md5s: `main.tex` is 736429ecf718872713c5643731b850d6, and the
working-tree `main.pdf` is aabd031aa76fe5f45c1aa4cced803544 (17 pages).

**Verdict: PASS.**

**What changed.** I read `git diff 1a961cfd 5662bfaa -- paper/mps-inequality/main.tex` (text only). Exactly six lines
changed: 130, 171, 402, 437, 582 and 584. Each change is listed in `REVISIONS.md` under "Version 2, revision 1", and
nothing else in `main.tex` changed. No file under `code/` changed, so the script reproductions of the first round
stand.

**My two required fixes are resolved.** Both are now in line 584 exactly as specified:

- Fix 1 reads "the upward leakage is at most $0.214$ for runs of length at least $32$". The maximum over the cited computations is 0.2132.
- Fix 2 reads "the contribution $0.511$ of $T_0$". The exact value is 0.5114999.

**The other changes introduce no error.**

- **Lemma 6.2 (line 402) now cites `\cite[Theorem~2, inequality~(1.6)]{MV}`.** This is correct: in Montgomery and Vaughan (1974), Theorem 2 is the inequality on the real line, and its display is (1.6).
- **Remark 6.11 (line 582) now has "76.15\ldots".** This is correct: \(\varepsilon^{-2}+2\log\frac1\varepsilon+2.47=76.15497\) at \(\varepsilon=0.12\). The old "76.16" was a mis-rounding.
- **Lines 130, 171 and 437 now use the survey's published numbering.** I checked it against the published open-access article, Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76, downloaded to `/tmp` only.
  - §3.2 is the McGehee–Pigno–Smith proof; §3.3 is "Strongly multidimensional sets".
  - Lemma 3.9 is the dual-function lemma, and Lemmas 3.10–3.15 are used in its proof.
  - The factors \(g_{j,k}=e^{-\eta H_{j,k}}\) are defined in Lemma 3.13.
  - The factor 3, "\(\le3\eta\sum2^{-j}\)", appears in the proof of (2) in Lemma 3.9, so the remark after Lemma 6.4 holds for the published version.
  - The arXiv v1 numbers in parentheses (§3.3, Lemma 3.11, Lemmas 3.12–3.17, Lemma 3.15) are the ones I verified in the first round.
  - The two citations of [JS, §2.2] that were not changed (lines 96 and 321) are correct in both versions, where §2.2 is "The condition \(T>1/\gamma\)".

**Fresh build.** I built in `/tmp/audit2v2_r1_build` from the TeX file with md5 736429ec…, using two pdflatex passes.

- The output has 17 pages.
- The log is clean: no warnings, no undefined references or citations, and no overfull or underfull boxes.
- `pdfinfo` reports Author "Curated by Paata Ivanisvili", with empty Creator and Producer.
- The author line, `pdfauthor` and the required acknowledgment sentence are untouched by the diff.

**Optional suggestions.** S1 is adopted in part: Lemma 6.2 now gives the theorem number. Suggestions S2–S6 remain
optional.
