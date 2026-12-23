Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md` (N225, Question 2: fluctuations of the number of level and excursion components of the random plane wave)

Audited file: `targets/level-count-clt/constructor_A.md`, md5 `fc31c18348da9b2bc235ded221273866`. Started 01:24 PT, 22 December 2026. No `blind_*` file of the target was opened. Third-party papers were kept outside the repository.

## 0. Verdicts

| Claim | Mathematics | Novelty |
|---|---|---|
| Theorem 1 (a): \(\nu_\star\in C^1(\mathbb R\setminus\{0\})\) | **VALID** | **direct consequence of published results** (Beliaev–McAuley–Muirhead 2020, Theorem 2.11, and Muirhead–Rivera–Vanneuville 2023, Theorem 1.3); I did not find it stated (F1) |
| Theorem 1 (b): \(N_\star-\mathbb EN_\star=c_\star(\ell)\int_{R\Omega}(g^2-1)+o_{L^2}(R^{3/2})\), every \(\ell\) | **VALID** | new as far as I can tell |
| Theorem 1 (c): \(\operatorname{Var}N_\star\sim\mathcal I(\Omega)\ell^2\nu_\star'(\ell)^2R^3\); \(o(R^3)\) at \(\ell=0\) | **VALID** | new as far as I can tell |
| Theorem 1 (d): joint limit law, asymptotic normality if \(\ell\nu_\star'(\ell)\ne0\) | **VALID** | new as far as I can tell |
| Comparison with Conjecture 2.22 and Questions 2.23–2.26 of the 2022 paper | correct, with one precision (F2) | |
| §12 sheet text | needs F1–F5 | |

I found no error in the proof and no step that needs repair. All fixes concern credits and wording.
The proof does not depend on unaudited files: the two references to `targets/nodal-variance-cubic/` are to arguments that are written out completely in this file.

**Match and status.** Question 2 of the source asks for the asymptotics of the variance for the *zero* set. For the plane wave at the nodal level the theorem gives only \(o(R^3)\). The exact asymptotics hold at levels \(\ell\ne0\) with \(\nu_\star'(\ell)\neq0\). So N225 stays **partial**; on the sheet the variance bounds in items (2) and (6) are superseded.

## 1. Line-by-line check

**§3, Lemma 3.1.** (3.1) and \(a_{-k}=(-1)^k\overline{a_k}\): correct. (a) \(\sum_k|E_k^x(y)|^2=J_0(2i|\operatorname{Im}y|)=I_0(2|\operatorname{Im}y|)\). (b) Correct. (c) The recurrence gives \(M\le\max(|J_0|,|J_1|)+2m_0^2M/D\), and by induction \(J_m(D)=\sqrt{2/(\pi D)}\cos(D-\frac{m\pi}2-\frac\pi4)+O((1+m^2)D^{-3/2})\); squaring gives (3.2), since \(\cos(2D-m\pi-\frac\pi2)=(-1)^m\sin2D\). (d) All indices satisfy \(|k-l|\le2K\), so (c) applies if \(4K^2\le c_0D\); otherwise the bound is trivial. The passage to order \(q\) by singular vectors is correct. (e) Correct (Agmon–Hörmander).

**§4.** Lemma 4.1: the zero count on a chord by Jensen's formula needs only \(\operatorname{Var}u(z')\ge\frac12\) at the centre \(z'\); \(\mathbb E\sup_{|t|\le4}|h|^2\le C\) by subharmonicity. Correct. Lemma 4.2: \(\Omega_\gamma\) is a component of \(\{u\ne\ell\}\), so two of them are equal or disjoint, and equality is impossible. Taylor at the critical point gives \(|u(z_\gamma)-\ell|\le Qs^2\). The exponents: \(\theta=\frac{17.5}{19}\), \(\frac{1.9\cdot17.5-20\cdot1.5}{19}=0.171\). Correct.

**§5.** (5.1): the bijection between bounded components of \(\{g\ge\ell\}\) and level curves with \(g>\ell\) just inside is correct; convexity gives \(A\subset R\Omega\Leftrightarrow\gamma_A\subset R\Omega\). Lemma 5.1 (b): \(\sum_Lp_L^2=\mathbb E\sum_L\Lambda_L^2\le\mathbb E(\sum_L\Lambda_L)^2\le4\,\mathbb E\Lambda^2\). Correct. Lemma 5.2: the net argument gives \(CL^2(Q/\beta)^2\beta^3=CL^2\varepsilon^{1/5}\); the flow, the change of the length (\(8Q\varepsilon/\beta^2=8\varepsilon^{0.475}\)) and Hölder's inequality with \(\frac12-\frac25=\frac1{10}\) are correct. Corollary 5.3: correct, because \(\psi_x^L(g_{\le K}^x)\) is \(\mathcal G_K^x\)-measurable.

**§6.** Lemma 6.1: \(J_2\psi_x^L=\sum_{k\ge1}\sigma_k(|a_k|^2-1)+\frac{\sigma_0}2(g^2-1)\), which is the stated formula; the covariance formula is correct. Proposition 6.2: orders 1 and \(\ge3\) correct (\(\int\min(1,C_1K|y|^{-1/2})^3dy\le C(K^4+K^3R^{1/2})\)). Order 2: the splitting \(\sigma=\sigma^h+\sigma^\circ\) with \(\sum\sigma_k^\circ=0\), the bound \(|\Gamma|\le\Gamma(0)\) for \(D\le D_0\), the use of (3.2) for \(D\ge D_0\), and \(\gamma_k=3J_0^2+J_{2k}^2-4J_k^2\) with leading coefficient \(3+1-4=0\) are correct.

**§7.** (7.1) and \(\bar\nu=\nu_\star\): correct. Lemma 7.1: \(\|\varrho_s\|_2^2=(1-s^2)^{-(2m+1)/2}\); the second chaos of \(\varrho_s\) is \(\frac s2\sum_{|k|\le m}(|a_k|^2-1)\), because \((\xi^2-1)+(\eta^2-1)=(|a_k|^2-1)+(|a_{-k}|^2-1)\) for \(a_k=(\xi+i\eta)/\sqrt2\). So \(s_L(\ell)=-\ell\mu_L'(\ell)\), with this sign. A continuous function with a continuous one-sided derivative is \(C^1\). Correct. Lemma 7.2: see §2.6. Lemma 7.3: the regression formula, the transfer of the theorem of Muirhead–Rivera–Vanneuville by Fubini, \(Z_0(t)\subset U_i\), and the length bound (\(\mathsf p_y\le C|y|^{-2}\), conditional gradient \(\le C|y|\), so the integrand is \(\le C/|y|\)) are correct. Proposition 7.4: correct.

**§8.** (i) \(\|N_>\|_2\le\sum_{L\ge2L_1}\frac2LCR^2p_L\le CR^{3/2}\sup_{L>\sqrt R}p_L\). (ii) \(O(R)\) for each \(L\). (iii) \(R\sum_L(L+L^{1/2}R^{1/4})p_L=o(R^{3/2})\) by dominated convergence. (8.1), \(\mathcal I(\text{disc})=\frac83\), and the trace-class argument for (d) (\(\tau_1\le CR\), \(\sum\tau_i^2\sim2\mathcal I R^3\)) are correct.

## 2. The attack points of the task

**2.1 Lemma 3.1 with \(|k|\) up to \(K\).** Correct; see §1. Numerically \(\sup_D\|(J_{k-l}(D))_{|k|,|l|\le K}\|\,D^{1/2}/K\) is between 0.8 and 1.6 for \(K=1,\dots,30\).

**2.2 "Curves of length about \(L\) contribute a functional of about \(L\) modes".** This is Corollary 5.3. The functional has range \(2L\), and on a disc of radius \(3L+5\) the modes with \(|k|\ge C_2L\) are at most \(8^{-|k|}\) in \(C^2\). The non-trivial point is the stability of the count under such perturbations; it is Lemma 5.2.

**2.3 Square summability: is a rate needed?** No. \(\sum_Lp_L^2\le4\,\mathbb E\Lambda(B_1)^2\) uses only that the \(\Lambda_L\ge0\) add up to at most twice the total length. It holds at every level, also at \(\ell=0\), and does not use the boundedness of the level lines. Only \(p_L\to0\) enters, because the sums over \(L\le\sqrt R\) are geometric and dominated by \(L\approx\sqrt R\). The boundedness of the level lines at \(\ell\ne0\) is used only for the convergence of \(\sum_Ls_L\).

**2.4 Boundary effects.** For each \(L\) the boundary strip costs \(O(R)\) in \(L^2\), in total \(O(R\log R)\). Convexity is used for (5.1) and for the integrals of \(\sin2r\) along rays.

**2.5 Second chaos: why only \(\int(g^2-1)\)?** Rotation invariance about \(x\) leaves only the products \(a_ka_{-k}=\pm|a_k|^2\). After integration over \(R\Omega\) all \(\int|a_k|^2\) agree up to \(O(R(1+|k|)(\log R)^{1/2})\) in \(L^2\), because the leading terms of \(J_0^2\), \(J_{2k}^2\), \(J_k^2\) coincide apart from the oscillating part. By quadrature, \(\operatorname{Var}\int_{B_R}(|a_k|^2-|a_0|^2)\) is much smaller still: it grows about like \(R\) for \(R=25,100,400\), \(k\le12\).

**2.6 Lemma 7.2 (jumps).** At a saddle \(p\) whose component \(Z_p\) lies in \(B_r\), both configurations (two loops side by side, one loop inside the other) give two curves on one side of the critical height and one curve on the other side, with lengths tending to \(l_1,l_2\) and \(l_1+l_2\). The jump vanishes if \(l_1+l_2\le L\), since \(\eta=0\) on \([0,L]\), and is at most 2 otherwise. If \(Z_p\not\subset B_r\), at most one loop through \(p\) lies in \(B_r\). Using the length and not the diameter makes the smooth part integrable: \(\int|\nabla^2g|/|\nabla g|\,dx\) has finite mean, since \(\nabla g(x)\) is independent of \((g,\nabla^2g)(x)\). Correct.

**2.7 The case \(\ell=0\).** \(s_L(0)=0\) for *each* \(L\), so no convergence is needed, and \(\operatorname{Var}N_\star(R,0)=o(R^3)\) follows from the same estimates. Differentiability of \(\nu_\star\) at \(0\) is not claimed and not used.

**2.8 Uniform integrability in the central limit theorem.** Not an issue: (b) is an \(L^2\) approximation, and the limit law is proved for the quadratic functional.

**2.9 Published variance bounds.** Consistent. Theorem 2.15 of the 2022 paper: \(\operatorname{Var}\ge cR^3\) at \(\ell\neq0\) if a one-sided Dini derivative has a sign; by (a) this means \(\nu_\star'(\ell)\neq0\), and then the limit in (c) is positive. The upper bounds \(R^{7/2}\) (Beliaev–McAuley–Muirhead 2025, Corollary 2) and \(R^{10/3+\gamma}\) (this project) are weaker than (c). At \(\ell=0\) the lower bound \(R^\eta\) of Nazarov–Sodin is compatible with \(o(R^3)\).

**2.10 Earlier targets and the sheet.** Nothing recorded in `targets/plane-wave-variance/AUDIT.md`, `targets/plane-wave-level/AUDIT.md` or on the sheet contradicts the claim. The concentration bounds (1), (5), (7) are independent of it.

**2.11 A local functional as a test of the scaling rule.** For the Euler characteristic of \(\{g\ge\ell\}\) the density is \(e(\ell)=\ell\phi(\ell)/(4\pi)\), and the rule \(-\frac\ell2e'(\ell)\) gives the exceptional levels \(\{0,\pm1\}\). These are exactly the levels excluded by Di Bernardino–Shevchenko–Todino (arXiv:2406.01725, Theorem 1.1). The rule gives the limit \(\frac{c_0}{8\pi^3}\ell^2(1-\ell^2)^2\phi(\ell)^2\) of \((2N)^{-3}\operatorname{Var}\) on \([-N,N]^2\), \(c_0=\log(1+\sqrt2)+\frac{1-\sqrt2}3\). *Side remark:* arXiv version 1 of that paper prints \(\frac1{8\pi^2}\) in (9). My simulation (§4) supports \(\frac1{8\pi^3}\). The sheet does not quote the constant.

## 3. The three statements checked against the sources

*Conjecture 2.22* (arXiv:1908.10708v2, 2 December 2020, pp. 10–11; published in Probab. Math. Phys. 3 (2022), no. 1, 105–144). For an open rectangle \(D\) centred at the origin there are a "(possibly empty) finite set \(\mathcal L\subset\mathbb R\) and \(c_{var}(\ell)>0\) such that, for all \(\ell\notin\mathcal L\), \(\operatorname{Var}(N_{ES}(D_R,\ell))\sim c_{var}(\ell)\operatorname{Area}(D)^{\frac{2+\alpha}2}R^{2+\alpha}\), whereas for all \(\ell\in\mathcal L\), \(\operatorname{Var}(N_{ES}(D_R,\ell))\ll R^{2+\alpha}\), and the same conclusion is true for \(N_{LS}(D_R,\ell)\) (with a different set \(\mathcal L\)). If \(f\) is the RPW, then the same conclusion is true with \(2+\alpha\) replaced with 3." Their plane wave has the covariance \(J_0(|x|)\), and "contained" has the same meaning as here. **Match:** proved with \(\mathcal L=\{0\}\cup\{\nu_\star'=0\}\), except that \(\mathcal L\) is not shown to be finite. The constant is \(\mathcal I(D)\ell^2\nu_\star'(\ell)^2\), and \(\mathcal I(D)/\operatorname{Area}(D)^{3/2}\) depends on the shape: 0.473 for a square, 0.423 and 0.317 for rectangles with side ratios 4 and 16. So \(c_{var}(\ell)\) cannot be chosen independent of \(D\) (F2).

*Question 2.24.* "What is the relationship between \(c_{var}(\ell)\) and the derivative of the density functional \(c_{ES}'(\ell)\)? Is \(c_{var}(\ell)\propto(\ell c_{ES}'(\ell))^2\) for the RPW?" **Answered: yes.**

*Question 2.25.* "Does \(N_{ES}(D_R,\ell)\) have asymptotically Gaussian fluctuations? Does it depend on the field and on the level?" **Answered for the plane wave at the levels outside \(\mathcal L\): yes.** Open at the levels in \(\mathcal L\).

*Question 2.23 (2).* \(\mathcal L\subseteq C\cup\{0\}\), \(C\) the critical points of \(c_{ES}\); "Are these containments strict?" For the plane wave there is equality. *Question 2.26* (order at \(\ell=0\)): only \(o(R^3)\).

*Levels with \(\nu_\star'(\ell)\ne0\).* Proposition 2.20 of the 2020 paper (arXiv:1905.09759v2): \(D_+c_{ES}(\ell)>0\) for \(\ell\in(-\infty,0.87]\), \(D^+c_{ES}(\ell)<0\) and \(D^+c_{LS}(\ell)<0\) for \(\ell\in[1,\infty)\). With (a) and the evenness of \(\nu_{LS}\) this gives the levels in comment (i).

*Muirhead–Rivera–Vanneuville* (arXiv:2010.11770v3, Ann. Probab. 51 (2023)), Theorem 1.3, first part: for \(D_4\)-symmetric fields under Assumption 1.1 and each \(\ell<0\), \(\{f\ge-\ell\}\) has bounded components almost surely; Example 1.4: the plane wave qualifies. Used correctly.

*Optional consequence (mine, one line; to be confirmed by a second reader before it is used).* By (a), (c), Proposition 2.20 and the intermediate value theorem, \(\nu_{ES}'\) vanishes somewhere in \((0.87,1)\). By Proposition 1.15 of Beliaev–McAuley–Muirhead (Probab. Theory Related Fields 178 (2020), arXiv:1807.10209), \(\nu_{LS}(0)<\nu_{LS}(1)\) for the plane wave, so \(\nu_{LS}'\) vanishes at some \(\pm\ell_1\), \(0<\ell_1<1\). Hence \(\mathcal L\) contains a non-zero level for both counts; this answers the first part of Question 2.23 (1) ("Is the set of anomalous levels \(\mathcal L\) non-empty?").

## 4. Numerics (evidence only; `code_audit_A/`)

`mc_square.py`: independent of the constructor's code (Cartesian grid, squares \([-H,H]^2\), superposition of equidistant plane waves, an unbiased estimator of \(\nu_\star\) with edge correction).
\(Q=\int(g^2-1)\); \(b\) is the slope of the regression of \(N_{ES}\) on \(Q\); 400, 2000 and 700 samples for \(H=20,40,80\); errors are one standard error.

| \(\ell\) | \(-\frac\ell2\nu_{ES}'(\ell)\), \(\times10^{-3}\) | \(b\), \(H=40\), \(\times10^{-3}\) | \(b\), \(H=80\), \(\times10^{-3}\) | \(\operatorname{Var}(N_{ES}-bQ)/H^3\), \(\times10^{-4}\), \(H=20,40,80\) |
|---|---|---|---|---|
| 0 | 0 | \(-0.07\pm0.09\) | \(0.13\pm0.11\) | 3.1, 2.4, 1.5 |
| 0.25 | \(-3.19\pm0.01\) | \(-2.95\pm0.14\) | \(-2.94\pm0.18\) | 9.5, 5.9, 3.2 |
| 0.5 | \(-5.06\pm0.02\) | \(-4.93\pm0.14\) | \(-5.15\pm0.16\) | 10.1, 5.6, 2.7 |
| 0.75 | \(-3.88\pm0.03\) | \(-4.06\pm0.12\) | \(-4.23\pm0.15\) | 7.5, 3.9, 2.0 |
| 1 | \(0.00\pm0.05\) | \(-0.37\pm0.12\) | \(-0.25\pm0.16\) | 7.9, 4.0, 2.0 |
| 1.5 | \(9.54\pm0.06\) | \(9.05\pm0.16\) | \(9.30\pm0.18\) | 9.6, 5.3, 2.5 |
| 2 | \(12.90\pm0.06\) | \(12.35\pm0.12\) | \(12.70\pm0.16\) | 6.0, 3.2, 1.7 |

The slopes agree with the prediction up to a boundary effect of order \(1/H\). The residual variance divided by \(H^3\) falls by a factor of about 2 when \(H\) is doubled. This is consistent with \(o(H^3)\) and suggests the order \(H^2\). For level sets the numbers are the same within the errors; at \(\ell=0\), \(\operatorname{Var}N_{LS}/H^3=4.8,\ 3.7,\ 2.0\ (\times10^{-4})\). A shorter run with \(H=160\) (160 samples) gives the slopes \(-4.85\pm0.22\), \(9.81\pm0.27\), \(12.87\pm0.18\) at \(\ell=0.5,\,1.5,\,2\), the residual variances \(1.3,\ 1.3,\ 0.7\ (\times10^{-4})\), and \(\operatorname{Var}N_{LS}/H^3=1.2\cdot10^{-4}\) at \(\ell=0\).

`ec_check.py`: for the Euler characteristic the slopes agree with the explicit values \(-\frac\ell2e'(\ell)\) up to the boundary effect. At \(\ell=2\), \(\operatorname{Var}/(2H)^3=3.19\cdot10^{-4}\) for \(H=40\) and \(3.01\cdot10^{-4}\) for \(H=80\) (statistical error about 3 and 5 per cent); the scaling rule gives \(3.14\cdot10^{-4}\).

`modes_check.py`: quadrature checks of Lemma 3.1 (c), (d), (e), of the cancellation in \(\gamma_k\), and of \(\mathcal I(\text{disc})=\frac83\).

The constructor's run (disc, \(R=40\)) is consistent with mine. Its finite-difference value \(\nu_{ES}'(1)\approx1.5\cdot10^{-3}\) has the wrong sign (\(\nu_{ES}'(1)<0\) by Proposition 2.20; my edge-corrected value is \(0\pm10^{-4}\)), because the mean count without edge correction has a relative bias of order \(1/R\). So the zero of \(\nu_{ES}'\) in \((0.87,1)\) is very close to 1.

## 5. Novelty

*Searches (22 December 2026).* Full texts of arXiv:1807.10209, 1905.09759, 1908.10708, 2010.11770, 2303.07823, 2406.01725, 2501.07356, 2501.14707, 2512.17076, 2601.04002, 2606.07842, 2606.15630. arXiv queries: "random plane wave" with "components" (4), "Gaussian fields" with "components" since June 2025 (20), "excursion sets" with "Gaussian" since June 2026 (12), "random spherical harmonics" in 2026 (2), "nodal" with "random waves" in 2026 (2), "level set percolation" since June 2025 (9), "non-local functionals" with "Gaussian fields" (2), "Berry" with "random wave" and "excursion" (4). Works citing the papers of Beliaev, McAuley and Muirhead of 2020–2025, Muirhead–Rivera–Vanneuville and Nazarov–Sodin 2020 (two citation indexes; one of them refused part of the queries). Web searches on the conjecture, on component counts of the plane wave, and on the differentiability of the density.

- (b), (c), (d): **new as far as I can tell.** McAuley (arXiv:2601.04002v2, February 2026) writes that for fields with slower covariance decay "precise asymptotics have not been established". Beliaev–McAuley–Muirhead (2025) write for monochromatic waves: "it is unclear whether a CLT holds in this case". Beliaev–Hegde (arXiv:2606.15630) and Gass–Peccati–Stecconi (arXiv:2606.07842) treat local functionals only.
- (a): Beliaev–McAuley–Muirhead 2020, Theorem 2.11 (Assumptions 2.1 and 2.7, which hold for the plane wave): if for all \(\ell\in(a,b)\) the field conditioned to have a saddle at the origin at height \(\ell\) has almost surely no infinite four-arm saddle there, then both densities are \(C^1\) on \((a,b)\). For \(\ell\ne0\) this hypothesis follows from Theorem 1.3 of Muirhead–Rivera–Vanneuville by the argument in Lemma 7.3. The sentence in §10 that differentiability "was known under decay of arm probabilities, which was not available for the plane wave" is therefore incomplete (it describes Theorem 2.10 there, not Theorem 2.11).
- *Mechanism.* That the second chaos is the derivative in the scaling direction, and dominates, is the known explanation of Berry's cancellation for local functionals. For non-local functionals there are two precedents: McAuley–Muirhead (arXiv:2501.14707, Theorem 1.4) prove \(\operatorname{Var}N_R(\ell)\sim\beta\mu'(\ell)^2R^{d+2}\) for clusters of the lattice Gaussian free field by chaos expansion; Gass–Marinucci–Peccati–Pistolato–Stecconi (arXiv:2512.17076, Corollary 2.20) prove by irreducibility that the first and second chaos of Betti numbers vanish for spherical harmonics of unit norm. New here: the splitting by length up to \(\sqrt R\), which controls all higher chaoses of a non-local functional of a field with correlations of order \(|x|^{-1/2}\).

## 6. Required fixes

- **F1.** Credit (a) as a consequence of Beliaev–McAuley–Muirhead 2020, Theorem 2.11, and Muirhead–Rivera–Vanneuville 2023, Theorem 1.3; correct the sentence in §10.
- **F2.** Where Conjecture 2.22 is mentioned, say that the constant depends on the shape of the domain through \(\mathcal I(D)\), so that the factor \(\operatorname{Area}(D)^{3/2}\) is right only for similar domains; and that finiteness of \(\mathcal L\) is not proved.
- **F3.** Credit the mechanism (two precedents in §5).
- **F4.** Say on the sheet that Question 2 of the source concerns the zero set, where only \(o(R^3)\) is shown.
- **F5.** For the recorder: the variance bounds in items (2) and (6) (with the display \(cR^3\le\operatorname{Var}\le C_\gamma R^{10/3+\gamma}\)), the sentences on the exponent \(10/3\) in the head and in "Previous results", and the first item of "What remains" are superseded. The concentration statements (1), (5), (7) stay.
- **F6 (minor).** §9.4: say that the finite-difference values of \(\nu_{ES}'\) have a bias of order \(1/R\); the value at \(\ell=1\) has the wrong sign.

## 7. Wording that I accept for the sheet

```latex
\begin{quote}
\textbf{Theorem (random plane wave: fluctuations at every level).} Let $F$ be the random plane wave, $\E F(x)F(y)=J_0(|x-y|)$, let
$\Omega\subset\R^2$ be a bounded convex open set, and let $\ell\in\R$. Let $N(R,\ell)$ be the number of components of $\{F=\ell\}$, or of
$\{F\ge\ell\}$, that are contained in $R\Omega$, and let $\nu(\ell)$ be their mean number per unit area.
\begin{itemize}
\item[(a)] $\nu$ is continuously differentiable on $\R\setminus\{0\}$.
\item[(b)] Put $c(\ell)=-\frac12\ell\,\nu'(\ell)$ for $\ell\ne0$ and $c(0)=0$. As $R\to\infty$,
\[
\E\Bigl|N(R,\ell)-\E N(R,\ell)-c(\ell)\int_{R\Omega}(F^2-1)\,dx\Bigr|^2=o(R^3).
\]
\item[(c)] For $\ell\neq0$,
\[
\lim_{R\to\infty}\frac{\operatorname{Var}N(R,\ell)}{R^3}=\frac{\ell^2\nu'(\ell)^2}{2\pi}\iint_{\Omega\times\Omega}\frac{dx\,dy}{|x-y|},
\]
which is $\frac83\ell^2\nu'(\ell)^2$ for the unit disc. For $\ell=0$, $\operatorname{Var}N(R,0)=o(R^3)$.
\item[(d)] If $\ell\ne0$ and $\nu'(\ell)\ne0$, then $N(R,\ell)$ is asymptotically normal. For levels $\ell_1,\dots,\ell_m$ the normalized counts
$R^{-3/2}(N(R,\ell_i)-\E N(R,\ell_i))$ converge jointly to multiples of one Gaussian variable.
\end{itemize}
\end{quote}
\noindent\emph{Comments.} The source asks for the zero set; at the nodal level the theorem gives only the upper bound $o(R^3)$. The theorem
proves Conjecture~2.22 of \cite{BMM22} for the random plane wave with the exceptional set $\{0\}\cup\{\nu'=0\}$, except that this set is not shown
to be finite; the constant depends on the shape of the domain. It answers Question~2.24 there (the constant is proportional to $(\ell\nu'(\ell))^2$),
and Question~2.25 (asymptotic normality) at the levels outside the exceptional set. By \cite[Proposition~2.20]{BMM20}, $\nu'(\ell)\neq0$ for
$\{F\ge\ell\}$ if $\ell\in(-\infty,0)\cup(0,0.87]\cup[1,\infty)$, and for $\{F=\ell\}$ if $|\ell|\ge1$.

\noindent\emph{Idea of the proof.} Split the level curves by their length, $L=1,2,4,\dots$. The number of curves of length about $L$ is the integral of a
local functional that depends on about $L$ Fourier--Bessel modes of $F$; so its chaoses of order $q$ at two points at distance $D$ have correlation at most
$(CL/\sqrt D)^q$. The length per unit area that belongs to curves of length about $L$ is square summable over $L$, so there are only $o(L)$ such curves in
a disc of radius $L$. Hence the chaoses of order at least three, and the curves longer than $\sqrt R$, contribute $o(R^{3/2})$ to the standard deviation. The
second chaos is a multiple of $\int(F^2-1)$ up to $o(R^{3/2})$. Its coefficient is found by replacing $F$ by $(1+s)F$, which is a change of the level. The sum
over $L$ converges by the Kac--Rice formula for saddle points and the theorem of Muirhead, Rivera and Vanneuville \cite{MRV23} that the level lines at
$\ell\ne0$ are bounded.

\noindent\emph{Novelty and credit.} (a) follows from \cite[Theorem~2.11]{BMM20} and \cite[Theorem~1.3]{MRV23}, although we did not find it stated. (b)--(d) are
new as far as we can tell. That the second chaos dominates and is the derivative in the direction of scaling is well known for local functionals
(\cite{DST} for the Euler characteristic); for non-local functionals see \cite{MM25} (clusters of the lattice Gaussian free field) and Gass, Marinucci,
Peccati, Pistolato and Stecconi (arXiv:2512.17076; spherical harmonics of unit norm).

\noindent\emph{Open:} the order of the variance at the exceptional levels, in particular at the nodal level; whether the exceptional set is finite.
```

*Status:* partial; literature status PARTIALLY SOLVED.

## 8. Files

`targets/level-count-clt/audit_hostile_A.md` (this report); `targets/level-count-clt/code_audit_A/`: `mc_square.py`, `ec_check.py`, `modes_check.py`.
