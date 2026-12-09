# Paper audit 2: `paper/bonnesen-sections/`, version 1 (problem N110)

Audited version: source commit e7800f14; `main.tex` md5 `99a7062e2ac64be606a33fa93c197ea4`; `main.pdf` md5 `7f370bce848bf6063a9a025bd7f944b6` (working tree; both md5 values confirmed). The PDF has 15 pages.

This audit is independent. I did not open any other auditor's report: not `AUDIT_paper_1.md`, and not `code_audit1/`. I read the paper first, on its own, and derived the key steps before reading each proof. Only then did I compare with `targets/bonnesen-constant-sections/AUDIT.md` (the coordinator's verdict), `constructor_A.md`, `audit_hostile_A.md`, `blind_reconstruction_A.md` and `STATUS.md`.

Statement numbers below are those of the compiled PDF.

## Verdict: **PASS WITH FIXES**

I found no mathematical error. Every theorem, lemma, corollary and proposition was checked by hand:

- Theorems A–D and Corollary E;
- Theorem 3.1, Lemmas 2.1–2.5, 4.1, 4.2, 5.1–5.3, 5.6, 5.8 and 6.1–6.5;
- Corollaries 5.4, 5.7 and 5.9;
- Theorem 5.5;
- Propositions 4.4, 9.1 and 9.4;
- Remark 6.6.

New independent code (`code_audit2/`) confirms Theorem B, Corollary 5.4, Corollary 5.9, Lemma 5.8, Lemma 6.3 (the β_{k,l} formula), Theorem C, Lemma 6.4, Lemma 6.5, Remark 6.6(2) and the group statement of Theorem A(c). The scope statements are correct:

- Lemma V is stated as open.
- Theorem 3.1 is credited as known in substance (the Petty–Martini inclusion).
- The mirror theorem is presented as elementary and possibly folklore.

All scripts in `code/` reproduce their stored outputs exactly. The clean build and the formalities are correct.

Five small fixes are required:

1. One logical misstatement in §1.2.
2. One omitted directly relevant known result: NRZ13, Theorem 2.
3. One numerical constant that is about 3% off: κ₃.
4. One inaccurate description of the computation: the number of random starts.
5. One incomplete bibliography entry: RYZ12.

## Required fixes

Every "old" string below occurs exactly once in `main.tex` (checked with `grep -c -F`).

**R1. §1.2, "Equal constants" paragraph, last sentence (line 91).** The inclusion \(CK\subset\operatorname{int}\Pi K\) means \(M_K=\rho_{CK}<\rho_{\Pi K}\) everywhere. That is strictly stronger than \(M_K<P_K=h_{\Pi K}\), because \(\rho_{\Pi K}\le h_{\Pi K}\). So "i.e." asserts a false equivalence.

- Old: `the relation $CK\subset\interior\Pi K$, i.e.\ $M_K<P_K$ everywhere, holds for a dense open set of convex bodies.`
- New: `the relation $CK\subset\interior\Pi K$, which implies $M_K<P_K$ everywhere, holds for a dense open set of convex bodies.`

**R2. §1.2, "Each condition alone" paragraph, last sentence (line 93).** The paper quotes NRZ13 on Bonnesen's *uniqueness* question. Theorem 2 of the same paper answers the analogue of that question negatively in even dimensions; NRZ13 itself says "Theorem 2 answers the analogue of the question of Bonnesen in even dimensions". Gardner's update [Gar26, Problem 8.9] reports it as a "strong negative answer to part (i)" for even n ≥ 4. This known result about the question under study is not mentioned anywhere in the paper.

- Old: `The bodies constructed in \cite{NRZ13} and \cite{NRZ14} are bodies of revolution, so by Theorem~\ref{thmA} below their projection functions are not constant.`
- New: `The bodies constructed in \cite{NRZ13} and \cite{NRZ14} are bodies of revolution, so by Theorem~\ref{thmA} below their projection functions are not constant. For uniqueness, Nazarov, Ryabogin and Zvavitch showed that for even $d\ge4$ there are two essentially different convex bodies of revolution with the same central section, maximal section and projection functions \cite[Thm.~2]{NRZ13}, which answers the analogue of Bonnesen's uniqueness question in these dimensions; the question for constant functions remains open in every dimension $d\ge3$.`

**R3. κ₃: Remark 7.1 (line 545) and the §9 code list (line 684).** The value 2.83 comes from `indep_topdegree.py`, which samples \(V_g\) at only 561 directions. For a fixed \(g\), a grid oscillation is never larger than the true oscillation, and the optimizer exploits the grid, so the value is biased low.

My recomputation (`code_audit2/audit2_kappa3_refine.py` and `audit2_groups_kappa.py`) gives:

| Method | Value |
|---|---|
| 300-direction grid | 2.816 |
| 4000-direction grid | 2.909 |
| True oscillation of the best candidates, with max and min of \(V_g\) refined continuously | 2.917 |

The last value is an upper bound for κ₃. The normalization was checked: \(\|g\|_{L^2}=1\), and the mean of \(V_g\) equals 1.875, as Proposition 9.4 predicts.

- (a) Old: `numerically $\kappa_3\approx2.83$ (\S\ref{sec:code}).`
  New: `numerically $\kappa_3\approx2.9$ (\S\ref{sec:code}).`
- (b) Old: `and gives $\kappa_3\approx2.83$;`
  New: `and gives the rough value $\kappa_3\approx2.83$, which is biased low because the oscillation is sampled at $561$ directions only (a finer computation gives $\kappa_3\approx2.92$);`

**R4. §9.3, description of the search (line 644).** `run_lemmaV_s2.sh` runs s = 1 with L = 17 and 19 using `n_starts = 4`, not 6.

- Old: `by L-BFGS from six random starts and a warm start from the previous $L$.`
- New: `by L-BFGS from six random starts (four for $s=1$, $L\in\{17,19\}$) and a warm start from the previous $L$.`

**R5. Bibliography entry RYZ12 (line 728).** The editors and the series volume are missing. Sources: Crossref DOI 10.1007/978-1-4614-4565-4_26, and the Springer book record for Springer Proceedings in Mathematics & Statistics, vol. 25. The style follows the ANRY23 entry. The year 2012 can stay: Crossref dates the chapter 2012 (online 12 Sept 2012), while the book is dated 2013.

- Old: `in: Recent Advances in Harmonic Analysis and Applications, Springer Proc. Math. Stat., Springer, New York, 2012, 327--337.`
- New: `in: Recent Advances in Harmonic Analysis and Applications (D.~Bilyk, L.~De~Carli, A.~Petukhov, A.~M.~Stokolos and B.~D.~Wick, eds.), Springer Proc. Math. Stat. \textbf{25}, Springer, New York, 2012, 327--337.`

## Optional suggestions (not required)

- **O1. §1.3, line 153.** The \(J_0\) minimizers keep only about 45% of their energy in degree 3, so the concentration claim holds only for the weighted functionals: at least 82% for s = 1 and at least 97.8% for s = 2. Suggested change: `and approximate minimizers stay concentrated in degree $3$` → `and the minimizers of these weighted functionals stay concentrated in degree $3$`.
- **O2. §9.3, "Reading" paragraph.** The actual per-step decreases of \(\min J_2\) are 1.70%, 0.82%, 2.10% and 0.96% (L = 9→11→13→15→17). Suggested change: `$\min J_2$ decreases by $1$--$2\%$ per step for $L\ge11$` → `$\min J_2$ decreases by about $1$--$2\%$ per step for $L\ge9$`.
- **O3. Same paragraph.** Suggested change: `\emph{Reading.} $\min J_0$ decreases towards $0$,` → `\emph{Reading.} $\min J_0$ decreases steadily (from $0.054$ at $L=3$ to $0.0078$ at $L=15$), apparently towards $0$,` (the limit is an extrapolation).
- **O4. Proof of Theorem A(c).** Typography: `$h_0$ the rotation by $\pi/2m$.` → `$h_0$ the rotation by $\pi/(2m)$.`
- **O5. Remark 8.3.** As an operator, \(\chi\mapsto 2B(\varphi,\chi)\) has order 1/2. The stated symbol \(-2i\langle\nabla\varphi,\xi\rangle|\xi|^2\) is that of the linearization of \(G_\varphi\) in (9.3), i.e. after applying \(\mathcal C^{-1}\); I rederived it. Suggested change: `This linear operator has order $3$, and its local part has principal symbol` → `In the form \eqref{eq:E}, i.e.\ after applying $\cC^{-1}$, this linear operator has order $3$, and its local part has principal symbol`.
- **O6. Remark 6.6(2).** The argument uses no parity assumption. I checked it numerically for mixed parity (H₁+H₂+H₃ and H₂+H₅+H₆). Suggested change: `for a spherical polynomial $\varphi$ of either parity only if` → `for any spherical polynomial $\varphi$ (odd, even or of mixed parity) only if`.
- **O7. Corollary E, last sentence.** Real-analyticity is not needed. If \(h_{K_\varepsilon}\in E_L\) for all ε, consider the set of ε for which \(K_\varepsilon\) is a ball. Theorem D, applied to \(K_\varepsilon^\sharp\) together with continuity into L², shows that this set is open. It is closed because limits of balls are balls, so it is all of I. The writer may add this.
- **O8. `code/lemmaV_search.py`.** Warm starts are read from and written to global files `/tmp/lemmaV_best_L{L}_s{s}.npy`. Concurrent runs on a shared machine can interfere. A directory next to the script, or a command-line flag, would be safer. My reruns nevertheless matched the stored output.
- **O9. §1.4.** `Statements marked \newinpaper{} are new in this write-up and await audit` should be updated once the paper audits are in. All ‡ items (Corollary 5.4, Lemma 5.8, Remark 6.6(2)) are confirmed here, and Corollary 5.9 is confirmed too.
- **O10. Corollary 5.4.** Numerically \(t^*-m_f=O(\varepsilon^2)\): the ratio \((t^*-m)/\varepsilon^2\) stays within ±0.18 for ε from 0.04 down to 0.0025. The stated bound \(\varepsilon^{3/2}\) is correct and suffices; no change is needed.
- **O11. §1.4, "Gardner's update \cite{Gar26}, which lists Bonnesen's problem as open".** Adding the locator "(Problem 8.9)" would help. The update says of 8.9: "Parts (ii) and (iii) appear to be open."
- **O12. Cosmetic.** There is an underfull hbox (badness 1014) at lines 684–685.

## What was checked

### 1. Theorem A (mirror hyperplane)

**Midpoint argument.** I derived it independently. Let \(\sigma\) be the reflection with \(\sigma K=K\), and let \(x\in K\). The segment from \(x\) to \(\sigma x\) lies in K and is orthogonal to \(u^\perp\), and its midpoint lies in \(K\cap u^\perp\). Hence \(K|u^\perp=K\cap u^\perp\), so \(P_K(u)=A_K(u,0)\le M_K(u)\le P_K(u)\) and \(c_1=c_2\).

**Reduction to equal constants.** Theorem 3.1 then applies. I checked the proof of Theorem 3.1:

- the area comparison \(P_K(v)\ge|\langle u,v\rangle|M_K(u)\), with equality forcing \(S\) to project onto the shadow;
- Lemma 2.5 on the "planar midpoints";
- Step 4, which uses d ≥ 3.

**Part (b), revolution.** A body of revolution has mirror planes through its axis.

**Part (c), symmetry group.** I checked the argument by hand (the index-2 pairs \((H,G^+)\), and where the half-turns lie in \(H\setminus G^+\)). `audit2_groups_kappa.py` does an independent brute force over C_n (n ≤ 16), D_n (n ≤ 10), T, O and I. The only surviving mixed groups are \(S_{4m}\), coming from \((C_{4m},C_{2m})\). For n ≤ 12, \(S_{2n}\) contains −I exactly when n is odd and never contains a plane reflection, so S₂, S₆, S₁₀, … are excluded by Lemma 4.2.

**Remark 4.3.** The higher-dimensional statement (no hyperplane reflection, no −I) is correct. The NRZ13 and NRZ14 bodies are bodies of revolution, so they have non-constant \(P_K\).

### 2. Theorem B (defect formula)

I derived the following independently and then compared with §5.

- **Lemma 5.2 (projection formula).** \(P_K(u)=\frac12\int_{C_u}(h^2-(\partial_\tau h)^2)\). The convexity of \(H\) for \(\|f\|_{C^2}\le\varepsilon\le\frac14\) (Lemma 5.1) is checked.
- **Section support function by duality.** \(p_t(\theta)=\min_s[H(w+su)-st]\), with the quadratic model \(1+f(w)-q\alpha+\alpha^2/2\) and \(q=t-\partial_uf(w)\). This gives \(A_K(u,t)=P_K-\frac12V_f-\pi(t-m_f)^2+O((|t|+\varepsilon)^3)\) (Lemma 5.3).
- **Maximizer.** The proof localizes every maximizer. For \(|t|\ge c_0\) it compares with the balls \((1\pm\varepsilon)B^3\); for \(5\varepsilon\le|t|\le c_0\) it uses the quadratic model. Together these give \(|t^*|<5\varepsilon\), so the remainder is uniform.
- **Defect.** Hence \(P-M=\frac12V_f+O(\varepsilon^3)\) with an absolute constant, \(C_0=216C_2\).
- **Corollary 5.4.** \(M=\pi+Rf+\frac12R(f^2-|\nabla f|^2)+(Qf)^2/(4\pi)+O(\varepsilon^3)\). The bound \(|t^*-m_f|\le C\varepsilon^{3/2}\) follows from \(\pi(t^*-m)^2\le224C_2\varepsilon^3\), the last display of the proof.

**Lemma 5.8 (radial function, ‡, unaudited before).** Parts (a)–(c) follow from the Gauss map \(x=\nabla H\) being a C²-small perturbation of the identity. The C⁰ and C¹ bounds of order ε², and \(\rho_K=h-\frac12|\nabla f|^2+O(\varepsilon^3)\), were derived by hand: \(\rho(v)=\min_y H(v+y)\) over \(y\perp v\), with minimizer \(y=-\nabla f(v)+O(\varepsilon^2)\). Corollary 5.9 follows from Lemma 5.8(c) by squaring and integrating, because \(\int f|\nabla f|^2=O(\varepsilon^3)\).

**Independent numerics (`audit2_defect_radial.py`).** This uses a primal method that differs from the paper's dual proof and from the three existing scripts:

- the radial function of each section about \(tu\) is \(\inf_{a,b}[H(w+au+b\tau)-ta]\), computed by 2-D Newton;
- the projection uses the radial function \(\inf_b H(w+b\tau)\), not Lemma 5.2;
- the body has an odd, even and non-polynomial mixed \(f\), six directions, and ε from 0.04 to 0.0025.

| Quantity | Result as ε decreases |
|---|---|
| \(\max|P-M-\frac12V|/\varepsilon^3\) | 0.49 → 0.55 (bounded) |
| Corollary 5.4 error / ε³ | ≤ 0.55 |
| Corollary 5.9 error / ε³ | ≤ 2.6 |
| \(\|\rho_K-h+\frac12|\nabla f|^2\|_\infty/\varepsilon^3\) | ≈ 7.6 |
| \(\|\rho_K-h\|_\infty/\varepsilon^2\) | ≈ 3.0 |
| Tangential derivative of \(\rho_K-h\), divided by ε² | ≤ 8.9 |
| Lemma 5.2 versus the primal projection | agree to about 10⁻¹⁵ |

All ratios are stable as ε → 0. One special direction is a good sanity check: when \(\partial_uf\) is constant on \(C_u\), the computation gives \(P=M\) exactly, because the shadow boundary is planar.

**Remaining items.** Theorem 5.5, Lemma 5.6 and Corollary 5.7 are checked.

### 3. Theorem C

**Lemma 6.3 (β_{k,l}).** I derived \(B(w^k,w^l)=\beta_{k,l}w^{k+l}\) directly. Since w is null, \(w^n\) is harmonic, and by Funk–Hecke \(\int_{C_u}w^n=2\pi P_n(0)w(u)^n\); also \(Q(w^k)=2\pi kP_{k-1}(0)w(u)^k\). This gives \(\beta_{k,l}=2\pi kl(P_{k+l-2}(0)-P_{k-1}(0)P_{l-1}(0))\). The paper's null-cone proof (Lemmas 6.1–6.3, including the Fischer decomposition and the primality of q) is correct.

**Lemma 6.5 (positivity).** \(\beta_L>0\) for odd L ≥ 3. I proved it via \(\binom{2n}{n}4^{-n}\ge 1/(2\sqrt n) > 2/(\pi n)\ge c_n^2\) for even n = L − 1 ≥ 2; the exact check covers odd L ≤ 401.

**Lemma 6.4.** \(\pi_{2L}(Y^2)\ne0\), via the null cone (an integral domain).

**Constants.** \(\beta_3=9\pi/4\), \(\beta_5=425\pi/64\) and \(\beta_7=6419\pi/512\) were checked exactly. The asymptotics are \(2\sqrt\pi L^{3/2}\).

**Numerics (`audit2_beta.py`).**

| Check | Result |
|---|---|
| β_{k,l}, k, l ≤ 9, by quadrature | relative error 7·10⁻¹² |
| \(\pi_{2L}V_\varphi=\beta_L\pi_{2L}(\varphi_L^2)\) | relative error ≤ 1.6·10⁻¹⁴ |
| Components above degree 2L | ≤ 3·10⁻¹⁵ |
| \(\|\pi_{2L}(Y^2)\|/\|Y^2\|\), L ≤ 10 | ≥ 0.37 |

The middle two rows cover odd, even and mixed-parity φ.

**Remark 6.6(2) (‡).** Correct: \(\beta_{L,L}=2\pi L^2P_{2L-2}(0)\ne0\) for even L (negative). Remark 6.6(1), the Clebsch–Gordan argument, is also correct.

### 4. Theorem D and Corollary E

**Theorem D.** The proof is correct: compactness of the unit sphere of the finite-dimensional space \(E_L\), the second-order system, and Theorem C. The even part is controlled by the injectivity of R on even functions, and only C² norms of the remainder enter.

**Corollary E.** The Taylor-coefficient argument is correct. After the \(K^\sharp\) normalization, the first non-zero coefficient \(\varphi_N\) must be odd with \(V_{\varphi_N}\) constant, and Theorem C excludes this for spherical polynomials. The real-analytic conclusion is also correct, although analyticity is unnecessary (see O7).

**Remark 8.1.** The statement that Lemma V is needed for C³ functions is correct.

### 5. Writer-only items

| Item | Status |
|---|---|
| Corollary 5.4 (‡) | correct, and confirmed numerically |
| Corollary 5.9 | correct, and confirmed numerically |
| Remark 6.6(2) (‡) | correct, and confirmed numerically |
| Proposition 9.1 (tensor Funk identity) | correct: divergence theorem on the two hemispheres with weight \(|\ell|\), \(\nabla^2\ell=-\ell g\), giving \(R=\mathcal C(\Delta+2)\) and (9.3) |
| Proposition 9.4 (mean formula) | correct: invariance of the measure on orthonormal pairs, giving \(\pi\int|\nabla\varphi|^2\), minus \((2\pi)^{-1}\|Q\varphi\|^2\) with Q multipliers \(k\lambda_{k-1}\) |

For Proposition 9.4, the coefficient is 0 for k = 1, positive for k ≥ 2, and at least 15/2 for odd k ≥ 3. My κ₃ code reproduces the mean 1.875 for H₃.

### 6. Scope

- Lemma V is stated as `Lemma V [open]`, and "We do not prove Lemma V".
- The numerics are described as "evidence only".
- Theorem 3.1 is "known in substance" (Petty, p. 60; Martini; GG99 §2).
- Theorem A is "elementary and may well be folklore".
- Remark 9.5 and Remark 8.3 are marked "not proved" or "heuristic".

I found no claim beyond the verified scope, apart from the κ₃ value (R3) and the omission in R2.

### 7. Bibliography

Details are in `code_audit2/bib_checks.txt`. All entries and locators were checked against the sources:

- Gardner 2006: Thm 3.3.6 (Aleksandrov's projection theorem) and Cor 7.2.7 (Funk's section theorem). Correct.
- Schneider 2014: Thm 1.7.1, Cor 1.7.3, Thm 7.1.1 (Brunn–Minkowski), Thm 8.2.2 (Minkowski existence) and Thm 8.1.1 (uniqueness). Correct.
- Further locators, all correct: Groemer §3.4, ABR Ch. 5, Bonnesen–Fenchel §68, Petty p. 60, NRZ13 Thm 1 (d = 4), RYZ12 Question 10, GG99 §2, ANRY23 §7 pp. 21–22.
- Quoted texts (NRZ13, ANRY23, RYZ12): checked and correct.
- Gar26 (Version 3.0, September 14, 2026): correct.
- Only RYZ12 needs a change (R5).

### 8. Scripts

The scripts in `code/` were rerun in a scratch copy; the log is `code_audit2/rerun_code_scripts.txt`.

- All ten scripts with stored outputs exit with code 0 and reproduce their `.txt` files byte for byte: `check_R2_groups`, `check_R3_defect`, `check_R4_topdegree`, `defect_check`, `indep_defect`, `indep_topdegree`, `misc_checks`, `multipliers`, `topdegree_check`, `vformula_check`.
- `lemmaV_search.py` reruns (s = 0 and 1 for L = 3, 5, 7; s = 2 for L = 3, 5, 7, 9) give RESULT lines identical to the stored ones.
- Table 1 matches the stored results files.

### 9. Formalities and build

The build was run cleanly in `/tmp/audit2/build` with three pdflatex passes: 15 pages, no warnings, no undefined references, and one underfull hbox (O12). The log is `code_audit2/build_check.txt`.

- The author line is `Curated by Paata Ivanisvili`, and pdfauthor is identical.
- The acknowledgment reads exactly "This work was done with Grok Bot and Cursor agents."
- No other company or product names appear.

### Comparison with the earlier reports

My findings agree with the coordinator's verdict, the hostile audit and the blind reconstruction on every mathematical point. The issues I found were not raised in those reports: R1–R5, and the grid bias in the hostile audit's κ₃ ≈ 2.83. `STATUS.md` is consistent with the paper.

## Files in `code_audit2/`

The folder contains scripts and text outputs only.

| File | Contents |
|---|---|
| `audit2_defect_radial.py` / `.txt` | Theorem B, Corollaries 5.4 and 5.9, Lemma 5.8, by the primal radial method |
| `audit2_beta.py` / `.txt` | β_{k,l}, β_L, Theorem C, Lemma 6.4, Remark 6.6(2) |
| `audit2_groups_kappa.py` / `.txt` | Theorem A(c) groups, S_{2n} facts, first κ₃ run |
| `audit2_kappa3_refine.py` / `.txt` | refined κ₃ |
| `rerun_code_scripts.sh`, `rerun_lemmaV_small.sh`, `rerun_code_scripts.txt` | rerun of `code/` and the byte comparison |
| `build_check.txt` | build and formalities |
| `bib_checks.txt` | bibliography notes |

## Confirmation round (revision 1)

Audited revision: source commit a95f2afc; `main.tex` md5 `bbd9a1f00c70bd89150ef835094033e5`; `main.pdf` md5 `dbae3d5f0596f95ae12370e8c10933c2`, 16 pages, in the working tree. Both md5 values are confirmed, and the `main.tex` in the working tree equals the copy in a95f2afc.

### Verdict: **PASS**

**1. My required fixes are resolved.**

| Fix | Status |
|---|---|
| R1 ("which implies") | applied, identical to my wording |
| R2 (NRZ13 Theorem 2) | applied verbatim |
| R3(a) (κ₃ ≈ 2.9), R3(b) (the coarse-grid caveat) | applied verbatim |
| R4 ("six random starts (four for $s=1$, $L=17,19$) and a warm start from the best minimizer for $L-2$") | resolved, and more precise than my text: `lemmaV_search.py` loads `/tmp/lemmaV_best_L{L-2}_s{s}.npy` |
| R5 (editors and vol. 25 added) | resolved; the year 2013 (the book's date) and the printed label [RYZ13] with key RYZ12 are correct and consistent with every citation |

**2. The other changes introduce no error.**

- **Abstract and §1.3: "at second order".** The second-order system (Theorem 5.5) reduces the second-order problem exactly to \(V_\varphi\equiv c\) for odd φ, so the new wording is accurate.
- **§1.3: C³ qualification for families.** It agrees with Remark 8.1.
- **§1.3: summary of the numerics.** Checked against the stored results:
  - J₁ is computed up to L = 19 and J₂ up to L = 17. Their minimizers keep 82.4% and 97.8% of their energy in degree 3.
  - J₀ is computed up to L = 15. Its minimizers keep 42–47% in degree 3 for L ≥ 9.
  - `\ref{sec:numerics}` resolves.
- **§1.4: Gardner's update.** The report on Problem 8.9 cites only [217], which is NRZ13 ("non-congruent coaxial bodies of revolution K and L with ΠK = ΠL, CK = CL, and IK = IL"), and adds "Parts (ii) and (iii) appear to be open". The new sentence is accurate.
- **§1.4: Proposition 4.4 is "known in substance".** This weakens a novelty claim, so it is safe, and the grammar is correct.
- **GG99: "A. A. Giannopoulos", pp. 593–613.** Gardner's CV lists 593–613. Giannopoulos's web page lists 593–614, probably counting a blank final page. Either range is defensible, so this is not an error.

**3. Nothing else changed.** `git diff e7800f14 a95f2afc -- paper/bonnesen-sections/main.tex` changes exactly 11 lines: 58, 91, 93, 147, 153, 156, 545, 644, 684, 708 and 728. Each corresponds to an item in `REVISIONS.md`, "Version 1, revision 1", and there are no other text changes.

**4. Rebuild.** The scratch copy in `/tmp/audit2r1` built with three pdflatex passes:

- 16 pages, with no undefined references, no "??" and no warnings;
- the same single underfull hbox as before (badness 1014, lines 684–685);
- pdfauthor and the author line are `Curated by Paata Ivanisvili`;
- the acknowledgment is unchanged.

The `pdftotext` output of the repository's `main.pdf` is identical to that of the scratch build.
