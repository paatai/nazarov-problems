# Paper audit 2 — paper/nodal-concentration-bf

- Paper: "The lower tail of the number of nodal components of planar Gaussian fields at the optimal speed"
  (`main.tex` / `main.pdf`, 15 pp., problem N095, commit 66f34a7).
- md5 checked at start (2026-12-08 18:24 UTC) and again after writing this report (18:53 UTC):
  `main.tex` 2386e815ca4bb25d8eefd7e793c85f60, `main.pdf` 691c5282280bad2b0f6436494ba4b394. Both match the task,
  `STATUS.md` and the versions in commit 66f34a7 (`git show 66f34a7:<file> | md5sum`).
- Independent of paper audit 1 (not read).
- Status: COMPLETE
- **Verdict: PASS WITH FIXES — 4 required fixes** (all wording or credit; no mathematical error or gap found), plus
  5 optional suggestions.

## Progress log
- 18:24 UTC: md5 values verified; read `main.tex`, `STATUS.md` and the upstream files in `targets/nodal-concentration-bf/`.
- 18:24–18:40: clean rebuild in /tmp; quotation check against `data/src/P100`; downloaded arXiv sources of the cited
  papers to /tmp; Crossref check of the bibliography; re-derived all proofs by hand.
- 18:41: numerical spot checks (`code_audit2/`).
- 18:42–18:50: finished the literature checks (BMR20 Kostlan corollary, NS16 Appendix A.9, Schneider's table of contents,
  Tsi10); test-applied the required fixes to a /tmp copy (it builds cleanly, 15 pp.); wrote this report.
- 18:53: final md5 check (unchanged); name scan of this report and `code_audit2/`; status set to COMPLETE.

---

## A. Build, metadata, author line, acknowledgment

| Check | Result |
|---|---|
| Fresh build | `main.tex` alone copied to `/tmp/audit2_build`; `pdflatex -interaction=nonstopmode main.tex` run 4 times. |
| Log | Clean: no errors, no LaTeX warnings, no overfull/underfull boxes, no undefined references, no rerun request. (The only hit for `warning|error` is the package description line of `infwarerr`.) |
| Comparison with committed PDF | After masking `/CreationDate`, `/ModDate` and `/ID`, the rebuilt PDF is **byte-identical** to the committed `main.pdf` (429 808 bytes each). |
| Metadata (`pdfinfo`) | Title "The lower tail of the number of nodal components of planar Gaussian fields at the optimal speed"; Author "Curated by Paata Ivanisvili"; Creator empty; Producer empty; **15 pages**. |
| Author line | `main.tex` line 43: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; line 7: `pdfauthor={Curated by Paata Ivanisvili}`; lines 8–9 `pdfcreator={}`, `pdfproducer={}`. Correct. |
| Acknowledgment | Line 552 (unnumbered section "Acknowledgments", last text before the bibliography): "This work was done with Grok Bot and Cursor agents." Exactly the required line, and the only mention of software agents in the paper (see E). |

A passes.

## B. Literature, quotation, credit

### B.1 The quotation (§1.1, `main.tex` lines 60–69)
I compared the quote word by word with `data/src/P100/main.tex` lines 864–881 and `data/pdf/P100.txt` lines 664–681
(NS16, arXiv:1507.02017 v1). It is verbatim. The only changes are the ones STATUS.md declares: citation keys are replaced by
the paper's own, and the source's `\ref{thm:Euclid-version}` appears as "Theorem 1", which is how the arXiv PDF renders it.
The location "§1.6.3 (in §1.6 "Pertinent works", pp. 14–15 of the arXiv version)" is correct. [Tsi10] inside the quote
matches NS16's own entry (Tsirelson, *Gaussian measures*, lecture notes, Tel Aviv University, Fall 2010).

### B.2 Paraphrases and cited statement numbers (STATUS flagged item 3)
I checked each one against the arXiv TeX sources, downloaded to /tmp only.
- **RV19 Theorem 1.4** (§1.4, line 155: lower concentration with \(e^{-c_0 s}\) for the Bargmann–Fock field, \(C_0 s^{4-\alpha+\delta}\) under
  polynomial decay \(\alpha>4\)): correct.
- **RV19, the sentence quoted on line 155** ("is not known (neither from below nor from above)"): **misattributed.** In RV19
  (arXiv:1711.05009, source line 349) the sentence reads: "The analogue of Theorem [NS] is known for these polynomials …, but
  the concentration inequality (NS09's inequality for spherical harmonics) is not known (neither from below nor from
  above)". "These polynomials" are the **Kostlan polynomials**, introduced there as the spherical model whose local limit is
  the Bargmann–Fock field. As written, the paper says RV19 call the Bargmann–Fock lower bound unknown, but that bound is
  RV19's own Theorem 1.4, cited in the same paragraph. → **Required fix 2.**
- **RV19 Cramér remark** (source line 1007), used in §1.4 as credit for the idea behind Proposition 1.3: supports the credit given.
- **BMR20 Corollary 1.6** (arXiv:1811.08169, `updated.tex` line 330): the paraphrase on line 155 (\(c_4 s^{2d-\alpha+\delta}\);
  \(c_4\exp(-\gamma s^{d\alpha/(d+\alpha)})\) for every \(\gamma\) under \(\kappa\le c_2e^{-\beta|x|^\alpha}\); for the Bargmann–Fock field \(d=\alpha=2\) gives
  \(e^{-\gamma s}\)) is correct. In the same source, **Corollary 2.18** (line 586; the theorem counter is shared and numbered
  within sections, the same scheme that makes the Euclidean result Corollary 1.6) gives, for Kostlan's ensemble on
  \(\mathbb S^d\), the lower-tail bound \(\mathbb P[N_n/(n^{d/2}\mathrm{Vol}(B))\le c_N-\varepsilon]\le c_1e^{-c_2n^{d/(d+2)}}\). It applies explicitly to the number
  of nodal components on the whole sphere. That bears on §8(2). → **Required fix 4.**
- **BDFZ20** (arXiv:1709.06760): the lower-tail mechanism (finite-range moving-average approximation, Hoeffding over residue
  classes, an exponential bound on the number of sites where the remainder is not negligible) is described correctly. Its
  lower tail holds under weaker spectral conditions than its upper tail, as the paper says. The credit (abstract, line 157)
  is adequate.
- **McAuley, arXiv:2601.04002** (source lines 80, 139, 343–346): two-sided \(O(R^{-N})\) bounds by the method of moments, plus a
  restatement of RV19 and BMR20. The paraphrase is correct.
- **MV20** (arXiv:1806.11545): uses the white-noise representation \(q\star W\) and truncated families \(f_r\); the "standard in
  planar Gaussian percolation" credit is fair.
- **NS16** numbering, checked in `data/src/P100/main.tex`: Theorem 1 (LLN); Lemmas 2 and 3; Lemma 6 in §5.3; Appendix A.9
  is "Kolmogorov's theorem" (A.1 \(C^k(V)\), …, A.8 Fernique, A.9 Kolmogorov, A.10 its proof); Appendix C.1 is the
  "quadratic hypersurface criterion", whose statement does write "\(b\in\mathbb R^m\)" for what is a scalar. The paper's use (a
  nonzero quadratic polynomial; its zero set is Lebesgue-null) is correct. All numbers are as cited. On A.9, see optional
  suggestion 2.
- **NS09 Claim 4.2** (arXiv:0706.2409, arXiv numbering as the bibliography says) and **Iva26 Lemma 3.1** (the companion paper
  `paper/nodal-concentration/main.tex`, "local stability"): correct.
- **GT01 Lemma 7.16** (potential estimate on convex domains, coefficient \(d^n/(n|S|)\), which equals 1 here) and **AT07
  Theorem 2.1.1** (Borell–TIS): correct as cited.
- **Sch14 §4.1** (Steiner formula): in the 2nd expanded edition (2014) the table of contents lists §4.1 "Local parallel
  sets" (p. 208) and §4.2 "Steiner formula and support measures" (p. 211). I could not see the pages, so I cannot tell
  whether the formula is first displayed in §4.1. This is not an error I can confirm → optional suggestion 3.
- Hoe63 (Hoeffding's lemma), Pit82 (positively correlated normal variables are associated) and EPW67 (association implies
  the product inequality for increasing events) are cited for what they contain.

### B.3 Bibliography (20 entries; the paper prints no DOIs)
I compared journal, volume, issue, pages and year with Crossref metadata (DOI lookup or bibliographic search).
- **Match Crossref** (DOI): BDFZ20 (10.1093/imrn/rny277; IMRN 2020 no. 23, 9769–9796); Bor75 (10.1007/bf01425510; Invent. Math. 30, 207–216); EPW67 (10.1214/aoms/1177698701; 38(5) 1466–1474); Hoe63 (10.1080/01621459.1963.10500830; JASA 58(301) 13–30); MV20 (10.1214/19-aihp1006; AIHP 56(2) 1358–1390); NS09 (10.1353/ajm.0.0070; AJM 131(5) 1337–1357); NS16 (10.15407/mag12.03.205; JMPAG 12(3) 205–278); Pit82 (10.1214/aop/1176993872; AOP 10(2) 496–499); RV19 (10.1214/18-aihp931; AIHP 55(3) 1679–1711); TIS76 (10.1007/bfb0077482; LNM 550, 20–41); AT07 (10.1007/978-0-387-48116-6); GT01 (10.1007/978-3-642-61798-0, Classics in Mathematics); Sch14 (10.1017/cbo9781139003858, 2nd ed., online 2013, print 2014); BMR20 (10.1214/20-aop1438; AOP 48(6) 2845–2893); LP26 (10.1214/25-aihp1574; AIHP 62(3) 1926–1968, 2026); NZ24 (10.1214/23-aihp1366; AIHP 60(2) 1077–1089).
- **Roz17** (10.1093/imrn/rnw226): Crossref gives only the 2016 advance-article record. "IMRN 2017, no. 22, 6990–7027" agrees with the issue citation in LP26's own text. Consistent.
- **Not in Crossref:** Iva26 (companion paper in this repository; the title matches its `main.tex`), McA26 (arXiv:2601.04002; title and author match the source), Tsi10 (lecture notes; matches NS16's entry).
- No wrong bibliographic data found.

### B.4 Own literature search; is "As far as we can tell, Theorem 1.1 is new" justified?
I searched arXiv and the general web for lower-tail or "lower concentration" bounds on nodal or excursion component counts
of planar Gaussian fields at speed \(R^2\) (\(e^{-cR^2}\), "area order", Bargmann–Fock, Kostlan, white-noise fields). I also went
through the related work sections of RV19, BMR20, McAuley (2601.04002), LP26 (arXiv:2012.10302), NZ24 (arXiv:1912.12051)
and Roz17 (arXiv:1604.00638), and the Crossref neighbours (for example Beliaev–McAuley–Muirhead, AIHP 61 (2025), a covariance
formula for component counts). Prior results I found:
- For the Bargmann–Fock field: RV19 (\(e^{-cR}\)), BMR20 (\(e^{-\gamma R}\) for every \(\gamma\)) and McAuley (polynomial, two-sided).
- Exponential concentration for eigenfunction ensembles: NS09, Roz17, LP26.
- One-dimensional results: BDFZ20, NZ24.

I found no earlier speed-\(R^2\) lower tail for the Bargmann–Fock field or for the class (W1)–(W3). The novelty claim, worded
cautiously ("as far as we can tell"), is justified. Props 1.2 and 1.3 are not claimed as new in substance (line 158), which
is appropriate: the Cameron–Martin, Pitt and independent-boxes arguments are standard.

## C. Independent re-derivation of the core

I re-derived every step below by hand. I found no mathematical error and no gap.

**Lemma 2.1 (white noise).** The \(L^2\) bound for the increments follows from Minkowski's integral inequality. The Gaussian
fourth moment gives \(\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^4\le 3|x-y|^4\|\nabla\partial^\alpha k\|_2^4\), so continuous modifications exist. The
\(L^2\)-valued Riemann-sum argument gives \(\partial_j Z_\alpha=Z_{\alpha+e_j}\) for \(|\alpha|\le1\), simultaneously for rational and then all
\(x,t\). Locality holds because \(\operatorname{supp}k\subset\bar B(0,a)\). Correct; the citation wording is optional suggestion 2.

**Lemma 2.3 (Morrey) and its constant.** On a unit square, GT01 Lemma 7.16 has coefficient \(d^2/(2|S|)=2/2=1\). Hölder
with exponents \(4/3\) and 4, and \(\int_{|z|\le\sqrt2}|z|^{-4/3}dz=2\pi\cdot\frac32(\sqrt2)^{2/3}=3\cdot2^{1/3}\pi\), give
\(\sup|\varphi|\le\|\varphi\|_4+(3\cdot2^{1/3}\pi)^{3/4}\|\nabla\varphi\|_4\). Then \((a+b)^4\le8(a^4+b^4)\) and \(|\nabla\varphi|^4\le2(|\partial_1\varphi|^4+|\partial_2\varphi|^4)\) give
\(C_M=8\max\{1,2(3\cdot2^{1/3}\pi)^3\}\approx 2.68\cdot10^4\). Correct (flagged item 5; numbers checked in D).

**Lemma 2.4.** A square of side \(s\) is covered by \(\lceil s\rceil^2\) closed unit squares inside it. Applying Morrey pathwise
and using \(\mathbb E|X|^4=3(\mathbb E X^2)^2\) for Gaussians gives the bound, and (2.1) sends it to 0. The Markov steps for \(\sup|G_r|\) and
\(\sup|\nabla G_r|\) are correct. The hostile Lemma 1 repair is applied properly.

**Lemma 2.5 (Hölder–Hoeffding).** Markov's inequality, Hölder with \(P\) equal exponents, independence inside each class
and Hoeffding's lemma with \(\lambda=-\theta P\) give the exponent \(-\theta t|J|+\theta^2PM^2|J|/8\). With \(\theta=4t/(PM^2)\) this is \(-2t^2|J|/(PM^2)\). Correct.

**Lemma 2.6(a) (coarea sketch; flagged item 4).** \(d=\operatorname{dist}(\cdot,\mathbb R^2\setminus K)\) is 1-Lipschitz with \(|\nabla d|=1\) a.e. Its
superlevel sets are convex subsets of \(\bar K\), so \(\mathcal H^1\{d=u\}\le\operatorname{per}\{d\ge u\}\le\operatorname{per}K\), using monotonicity of perimeter
under inclusion of convex sets; a degenerate level set (a segment) has \(\mathcal H^1\le\operatorname{per}K/2\). Coarea then gives
\(\le t\operatorname{per}K\). Part (b) follows from (a) and Steiner's formula. Correct.

**Lemma 3.1 (stability).**
- Flow box: the time-\(s\) curve has length \(<|s|/\lambda\), so the maximal flow time is at least \(\mu\).
- \(\Psi\) is an injective local diffeomorphism, and Step 2 shows \(A=A_\Gamma\).
- Step 3 confines \(Z(u+g)\cap A_\Gamma\) to the compact set \(\Psi(\Gamma\times[-\mu',\mu'])\) with \(\mu'=\sup_{W_\Gamma}|g|<\mu\). This avoids any
  issue at \(\partial A_\Gamma\). A component meeting \(A_\Gamma\) is then clopen-trapped inside it.
- \(A_\Gamma\) are disjoint for distinct \(\Gamma\).
- Only \(\sup|g|\) enters. Correct.

**Corollary 3.2.**
- (a) is the quasi-component argument in a compact Hausdorff space. Correct.
- (b) is trivial.
- (c): the parameters \(\lambda=\kappa\), \(\ell=\min(1,\ell_0/2)\), \(\mu=\tau=\kappa\ell\) satisfy hypothesis (a) because \(\max(|u|,|\nabla u|)\ge2\kappa\).
- (d): on \(\Omega'\), \(\{N\ge k\}\) equals the preimage of the open set \(\operatorname{int}L_k\), by (c). So the count is measurable after
  completing the probability space (an a.s. statement), which is enough for how it is used.

**Lemma 4.1 (Borell–TIS for one supremum).**
- \(\Phi=(\sum_j\sup_{Q_j}H^2)^{1/2}\) equals \(\sup_{a,t}\sum_ja_jH(t_j)\) over a countable dense set of the unit ball (signs of \(a_j\)
  absorb \(|H|\)).
- The Schur test bounds the variance by the maximal row sum \(\sigma_H^2\).
- \(\mathbb E\Phi\le\sqrt{|J|}m_H\le\frac12\mu\sqrt{\delta|J|}\), and on the event \(\Phi\ge\mu\sqrt{\delta|J|}\).
- Borell–TIS then gives \(\exp(-\mu^2\delta|J|/(8\sigma_H^2))\).

Correct. No independence is used.

**Lemma 4.2 (\(\sigma_W^2\), role of \(\beta>2\)).**
- Splitting at \(|w|=|y|/2\) gives \(|K_{G_r}(y)|\le2^{\beta+1}c_\beta A^2(1+|y|)^{-\beta}\), with \(c_\beta=2\pi/((\beta-1)(\beta-2))\).
- For \(|j-k|_\infty=t\ge6\), every \(y\in Q_j-Q_k\) has \(|y|\ge st-(s+4)\ge t-5\ge t/6\).
- Counts: at most 121 indices with \(t\le5\), and \(8t\) at distance \(t\).
- The series \(\sum_t 8t(1+t/6)^{-\beta}\) converges iff \(\beta>2\). This is the only use of \(\beta>2\), as Remark 5.2(a) says.
- For \(\partial_iG_r\): \(|\partial_ik_r|\le|\partial_iq|+\|\nabla\chi\|_\infty|q|\) (since \(r\ge1\)). For the Bargmann–Fock field, \(|\partial_iq|=2|x_i|q\le A'(1+|x|)^{-3}\).

Correct.

**Proposition 5.1 (order \(s\to M\to\mu\to r_0\)).**
- Step (1) uses only the LLN for \(F\). Step (2) uses monotone convergence. Step (3) uses Lemma 2.2(b) for \(F\), not \(F_r\). Step (4) uses Lemma 2.4.
- On \(B\): \(\mathrm{Crit}_{2\mu}(F)=\varnothing\) and \(|G_r|,|\nabla G_r|<\mu\) give \(\mathrm{Crit}_\mu(F_r)=\varnothing\). Stability with \(u=F\), \(g=-G_r\),
  thresholds \(2\mu,2\mu\), \(\ell=1\) works because \(W_\Gamma\subset\Lambda^\circ(0,s-2)\) when \(\Gamma\subset\Lambda^\circ(0,s-4)\). Hence \(Y\ge N_0\).
- \(\mathbb EX\ge\mathbb E\min(N_0,M)-M\mathbb P(B^c)\ge(\nu-3\eta)s^2\).
- The bound holds for every \(r\ge r_0\), so choosing \(\delta\) and then \(r\) later is legitimate.

Correct.

**Theorem 1.1 (why speed \(R^2\)).**
- Deterministic step: stability with \(u=F_r\), \(g=G_r\) on each good tile gives (5.2): \(N_S\ge\sum X_j-MD\).
- \(p=\lceil4r/s\rceil+2\) gives \(\operatorname{dist}(Q_j,Q_k)\ge(p-1)s\ge4r+s>4r\) within a residue class. This is independence, since \(\operatorname{supp}q_r\subset\bar B(0,2r)\).
- Hoeffding gives \(\exp(-2\eta^2s^4|J|/(p^2M^2))\). Lemmas 4.1–4.2 with \(\delta=\eta s^2/M\) and \(m_r(s)\le\mu\sqrt\delta/2\) give \(\exp(-\mu^2\delta|J|/(8\sigma_W^2))\).
- Outside both events, \(N_S\ge|J|s^2(\nu-5\eta)\ge(\nu-5\eta)\mathrm{vol}\,S(R)-\nu\sqrt2sR\,\mathrm{per}\,S\ge(\nu-\varepsilon)\mathrm{vol}\,S(R)\) for \(R\ge R_2\), since \(\varepsilon-5\eta=3\eta\).
- With \(|J|\ge\mathrm{vol}\,S(R)/(2s^2)\) for \(R\ge R_1\), both exponents are linear in \(\mathrm{vol}\,S(R)\). This gives the stated \(c\).

The speed is \(R^2\) because both exceptional events have probability exponentially small in the number of tiles. The
dependence between tiles enters only through \(\sup|G_r|\), and that is controlled by a single Gaussian concentration
inequality whose variance proxy is \(O(1)\) uniformly in \(R\) and \(r\). Correct.

**Proposition 1.2.**
- Step 1: \(\xi=W(e)\) is independent of \(F^\perp\), and \(F+tg=(\xi+t\|h\|_2)(q*e)+F^\perp\). The laws on \(C(Q_0)\) are mutually absolutely
  continuous (a one-dimensional Cameron–Martin shift). On \(\{\sup|F|<t\gamma\}\), \(F+tg>0\). So \(p_0>0\), and \(p_0\le\frac12\).
- Step 2: Pitt's theorem (nonnegative covariances), association, stationarity, and the monotone limits \(L\to\infty\), \(\eta\downarrow0\).
- Step 3: \(n\le\mathrm{vol}(\bar S(R)+\bar B(0,\sqrt2))\) by Steiner. Since \(p_0<1\), \(p_0^n\ge p_0^{\text{bound}}\).
- Optimality needs \(0<\varepsilon<\nu\) and \(\nu>0\), and the exponent is \(\le R^2(\mathrm{vol}\,S+\sqrt2\,\mathrm{per}\,S+2\pi)\) for \(R\ge1\).

Correct.

**Remark 6.1 (flagged item 6).** With \(K=q*\tilde q\ge0\), Pitt still applies. With \(h=\sum_l\tilde q(\cdot-y_l)\in L^2\),
\(q*h=\sum_lK(\cdot-y_l)\). This is \(\ge0\), and \(>0\) on \(Q_0\) for a fine grid, because \(K(0)>0\) and \(K\) is continuous. Step 1 then
goes through unchanged. Correct.

**Proposition 1.3 (flagged item 2).**
- With \(D=2a+2\), \(\operatorname{dist}(\Lambda(Dz,1),\Lambda(Dz',1))\ge D-1>2a\). So the \(X_z\) (functions of \(F\) on closed unit boxes, by
  locality) are i.i.d.
- \(|I_R|\ge\mathrm{vol}\,S(R)/(2D^2)\). With \(k\ge k_0=4(\nu+\varepsilon)D^2\), \(m_R\le|I_R|\).
- \(p_k^{m_R}\le C_1e^{-c_1R^2}\), so \(\log(1/p_k)\ge c_1k/((\nu+\varepsilon)\mathrm{vol}\,S)\) in the limit.

Correct, and independent of Theorem 1.1.

**Theorem 1.5, conditional on Lemma U (§7.2; flagged item 1).** I checked every display.

Measurability of \(T_i\):
- Rational disjoint segments give \(\{\#(Z\cap\partial U_i)\ge k\}\). Correct.

Decomposition, (7.1) and (7.3):
- A component contained in \(S(R)\) either lies in some \(\operatorname{int}Q_j\) with \(j\in J^+\), or meets some \(\partial Q_j\) with \(j\in J^+\).
- In the second case it contains a zero on \(\partial U_i\) for a boundary box \(i\in I_{\rm grid}\), and distinct components give distinct zeros.
- \(|I_{\rm grid}|\le4s|J^+|\).

(P1)–(P4):
- Grid term: \(e^{-\theta_0\eta s^2|J^+|}C_U^{4s|J^+|}\le e^{-\theta_0\eta s^2|J^+|/2}\), using \(s\ge8\log C_U/(\theta_0\eta)\) from (P1).
- (P2) gives \(\bigl(1+e^{-\theta_1M}C_U^{(s+4)^2}\bigr)^{|J^+|}\le e^{\theta_1\eta s^2|J^+|/2}\).
- (P3) sets \(\delta=\eta s^2/(3M)\le1\).
- (P4) gives the three bounds used in (a)–(c), and \(p=\lceil(4r+4)/s\rceil+2\). Then \((p-1)s-4\ge4r+s>4r\).

Tile inequality (7.4):
- On \(\mathrm{Good}_j\), stability with \(u=F\), \(g=-G_r\) gives \(N(F;\operatorname{int}Q_j)\le\tilde Y_j\).
- On \(\{\mathrm{Crit}_\mu(F_r)=\varnothing\}\cap\{\sup|G_r|<\mu\}\), stability with \(u=F_r\), \(g=G_r\) gives \(\tilde Y_j\le N(F;\operatorname{int}Q_j^{+2})\le S_j\), by (7.1).
- The three cases (\(\mathrm{Good}_j\) with \(\tilde Y_j\le M\), \(\mathrm{Good}_j\) with \(\tilde Y_j>M\), \(\mathrm{Good}_j^c\)) give \(N\le\tilde X_j+(S_j-M)_++M\mathbf 1[\mathrm{Good}_j^c]\).

(a) Truncated counts:
- \(\mathbb E\tilde X_j\le\mathbb EN(F;\Lambda^\circ(0,s+4))+M\mathbb P\{\sup|G_r|\ge\mu\}\le(\nu+2\eta)s^2\).
- Hoeffding upper bound with \(t=\eta s^2\).

(b) Truncation tails:
- For \(s>4\), a point lies in at most 2 of the intervals of side \(s+4\) per coordinate, so a unit box lies in at most 4 squares \(Q_j^{+2}\).
- Expanding \(\prod(1+e^{\theta_1(S_j-M)})\) and using \(4\theta_1\le\theta_0\), \(T_i\ge0\) and Lemma U on \(I_B\) is correct.

(c) Bad tiles:
- \(\mathrm{Crit}_{2\mu}(F)\) and small \(G_r,\nabla G_r\) give \(\mathrm{Crit}_{3\mu}(F_r)\). In turn, \(\mathrm{Crit}_{3\mu}(F_r)\) and \(|G_r|,|\nabla G_r|<3\mu\) give \(\mathrm{Crit}_{6\mu}(F)\). Hence \(\mathbb Eb_j\le\eta s^2/(2M)\).
- Hoeffding for \([0,1]\) variables with \(t=\eta s^2/(2M)\) gives \(\exp(-\eta^2s^4|J^+|/(2p^2M^2))\).
- Lemma 4.1 for \(G_r,\partial_1G_r,\partial_2G_r\) with thresholds \(\mu,\mu/\sqrt2,\mu/\sqrt2\) is admissible because \(m_H\le\mu\sqrt\delta/(2\sqrt2)\). It gives \(3\exp(-\mu^2\delta|J^+|/(16\sigma^2))\).

Conclusion:
- \((\nu+3\eta)+\eta+(\eta+\eta)+\eta=\nu+7\eta\), with \(M\cdot3\delta=\eta s^2\).
- Seven exceptional events: grid, \(\sum\tilde X_j\), tails, \(\sum b_j\), and three for \(D^+\). This matches the constant 7.
- \(|J^+|\ge\mathrm{vol}\,S(R)/s^2\).

The conditional theorem is proved correctly. It is labelled conditional everywhere (see F).

**§7.3 heuristics (flagged item 7).** Nothing in §§2–7.2 or in any statement uses §7.3. The text says so ("nothing in this
paper depends on them"). Confirmed.

## D. Own spot checks
Script `code_audit2/spot_checks.py`, output `code_audit2/spot_checks_output.txt`:
- \(\int_{|z|\le\sqrt2}|z|^{-4/3}dz=11.8744761434=3\cdot2^{1/3}\pi\). The integral over the unit square from its centre is 6.40, below the disc bound.
- \(C_M=26789.42\).
- \(\int_{\mathbb R^2}(1+|x|)^{-\beta}dx=2\pi/((\beta-1)(\beta-2))\) for \(\beta=2.5,3,4\) (to 8 digits).
- Bargmann–Fock: \((q*q)(x)=e^{-|x|^2/2}\) at three points (to 10 digits).
- Proposition 1.2 count for \(S=[0,1]^2\), \(R=10\): 144 closed lattice squares meet \(\bar S(R)\), which is \(\le\mathrm{vol}+\sqrt2\,\mathrm{per}+2\pi=162.85\).

All agree with the paper. I also test-applied the four required fixes of G to a copy of `main.tex` in /tmp. Each old
string occurs exactly once, and the patched file builds cleanly in four runs (no warnings, no bad boxes, 15 pages).

## E. Name scan
I scanned `main.tex`, the text of `main.pdf` (`pdftotext`) and `STATUS.md` for names of technology companies, AI labs, AI
products and company e-mail domains, case-insensitively, and inspected every hit.
- **`main.tex` and `main.pdf`:** the only hits are in the acknowledgment line quoted in A (`main.tex` line 552). There is no
  e-mail address, URL or other such name, and nothing in the PDF metadata. Words like "laws" are false positives and were
  inspected.
- **`STATUS.md`:** no such names. It refers to the acknowledgment line without quoting it, so its statement "the only place
  in the paper and in this file where such names occur" is accurate.

E passes.

## F. STATUS.md, item by item

Header items:
- Target and source of the question: correct (arXiv:1507.02017 v1, §1.6.3, pp. 14–15; the `data/` line ranges; verbatim quote; the rendering of "Theorem 1").
- "Result" line: correct, except that it repeats the overstatement of §1.5 ("the lower tail at the optimal speed R² for planar white-noise fields … with (W1)–(W3)"). Optimality is proved only for the Bargmann–Fock field (and, by Remark 6.1, for \(q*\tilde q\ge0\)). The maintainers should align it with required fix 3. The previous bounds (RV19 Thm 1.4, BMR20 Cor. 1.6) and the upstream verdicts are quoted correctly.
- Scope: correct. After required fix 1 the abstract also says that the conditional reduction is for the Bargmann–Fock field.
- Paper, build, md5, page count: confirmed (A). The md5 values and the 15 pages match.
- Contents: matches the paper (sections 1–8, 20 references).

Results table:

| Row | Finding |
|---|---|
| Theorem 1.1 | Statement and proof confirmed (C). |
| Proposition 1.2 | Statement and proof confirmed (C). |
| Proposition 1.3 | Statement and proof confirmed (C). |
| Problem 1.4 | Stated as open (line 144). Statement confirmed. |
| Theorem 1.5 | Conditional; the full proof checked in C. |
| Lemmas 2.1–2.6 | Confirmed (C). |
| Lemma 3.1 and Corollary 3.2 | Confirmed (C). |
| Lemmas 4.1–4.2 | Confirmed (C). |
| Proposition 5.1 | Confirmed (C). |
| Remark 5.2 | Accurate. (c) is a heuristic comparison and is worded as such. |
| Remark 6.1 | Confirmed (C). |

Nothing is marked as proved beyond what the paper proves.

Fixes relative to the constructor's text (from `AUDIT.md` and `audit_hostile.md`). All are applied:
- Morrey/Lemma 1 repair: Lemmas 2.3–2.4, used in Proposition 5.1(4) and (P4).
- Measurability item M: open squares; Corollary 3.2(c)–(d); the paragraph after it; \(T_i\) in §7.2.
- Proposition 6 locality fix: §7.1 uses open boxes measured on closed boxes, \(D=2a+2\).
- Wording fixes of hostile §9:
  - Kernel versus covariance decay: line 156.
  - Optimality only for the Bargmann–Fock field: in the abstract, Proposition 1.2 and §1.3, but **not in §1.5** (required fix 3).
  - \(\nu>0\) automatic: Lemma 2.2(a).
  - Ordered pairs: Lemma 2.2(a).
- BDFZ credit: abstract and line 157.
- Blind insights, and the Lemma 2.2(a) route to \(\nu>0\) via App. C.1.

"Conditional on Lemma U" for Theorem 1.5 appears wherever Theorem 1.5 is used: the abstract ("would follow from … Lemma U,
… open problem"), the §1.3 theorem title and statement, §1.5 ("*conditional* on Lemma U … which we cannot prove"), §7.2
("assume Lemma U") and §8(1).

Abstract, §1.5 and §8 on scope:
- All three say that only the lower tail is proved, that the upper tail is open, and that part (b) is not addressed. Correct.
- Two inaccuracies remain in them: the abstract's description of the reduction (required fix 1) and §8(2)'s "even the lower tail is open" (required fix 4).

Flagged items 1–7: all checked.
1. Theorem 1.5: correct (C).
2. Proposition 1.3: correct (C).
3. Citations: correct, except the RV19 sentence (required fix 2), and optional notes on NS16 A.9 and Sch14 §4.1 (B.2).
4. Lemma 2.6(a): correct (C).
5. \(C_M\): correct (C, D).
6. Remark 6.1: correct (C).
7. §7.3: unused (C).

---

## G. Fixes

### Required fixes (4)

**Required fix 1 — Abstract, `main.tex` line 48 (misleading scope and content of the conditional result).**
Problem 1.4 (Lemma U) and Theorem 1.5 are stated only for the Bargmann–Fock field. Also, \(T_i\) (line 134) counts the zeros
on the edges of the unit boxes as well as the components inside them. §7.3 itself calls these "two statements of different
nature". The abstract attributes the reduction to "these planar fields" and omits the edge zeros.

Old:
```
We show that it would follow from a bound on joint exponential moments of the numbers of components in unit boxes, which we state as an open problem (Lemma~U),
```
New:
```
We show that for the Bargmann--Fock field it would follow from a bound on joint exponential moments of the numbers of components in unit boxes and of zeros on their edges, which we state as an open problem (Lemma~U),
```

**Required fix 2 — §1.4 "Known results and credit", `main.tex` line 155 (misattributed quotation).**
RV19 say this about Kostlan polynomials (arXiv:1711.05009, source line 349), not about the Bargmann–Fock field. For the
Bargmann–Fock field, RV19's own Theorem 1.4 gives the lower bound \(e^{-c_0s}\) quoted earlier in the same paragraph.

Old:
```
They note that for the Bargmann--Fock field the concentration inequality ``is not known (neither from below nor from above)''.
```
New:
```
They note that for the Kostlan polynomials, whose local limit is the Bargmann--Fock field, the analogue of the concentration inequality of \cite{NS09} ``is not known (neither from below nor from above)''.
```

**Required fix 3 — §1.5 "Scope", `main.tex` line 162 (overstatement; the hostile §9 fix "optimality only for
Bargmann–Fock" is not applied here).** Optimality of the speed is proved only for the Bargmann–Fock field (Proposition 1.2;
Remark 6.1 extends it to \(q*\tilde q\ge0\)), not for every field with (W1)–(W3).

Old:
```
It proves the lower tail (L) at the optimal speed for the planar fields $q*W$ with (W1)--(W3), including the Bargmann--Fock field.
```
New:
```
It proves the lower tail (L) at speed $R^2$ for the planar fields $q*W$ with (W1)--(W3), including the Bargmann--Fock field, for which this speed is optimal (Proposition~\ref{prop:optimal}).
```

**Required fix 4 — §8 "Open problems", item (2), `main.tex` line 546 (inaccurate statement about the literature; missing
credit).** For Kostlan's ensemble, BMR20 prove a lower-tail bound for the nodal component count on the sphere, at the slower
rate \(e^{-c_2n^{m/(m+2)}}\) (Corollary 2.18 in the arXiv numbering, arXiv:1811.08169; the same numbering scheme the paper uses
for Corollary 1.6). What is open is the lower tail at the natural rate \(e^{-cn^{m/2}}\). If the published numbering cannot be
confirmed, drop "Corollary~2.18" and keep `\cite{BMR20}`.

Old:
```
is not addressed here; even the lower tail is open.
```
New:
```
is not addressed here; even the lower tail at this rate is open (for Kostlan's ensemble, Beliaev, Muirhead and Rivera \cite[Corollary~2.18]{BMR20} prove the lower-tail bound $c_1e^{-c_2n^{m/(m+2)}}$).
```

All four replacements were test-applied together in /tmp. Each old string occurs exactly once, the file builds cleanly, and
the page count stays at 15. `STATUS.md`'s "Result" line should be aligned with fix 3 when the fixes are applied.

### Optional suggestions (not required)
1. **Title** (lines 6 and 42): "at the optimal speed" has the same scope issue as fix 3, in shorthand. Consider "… planar
   Gaussian fields at speed \(R^2\)". Or keep the title and say in §1.3 that optimality is proved for the Bargmann–Fock field
   and for \(q*\tilde q\ge0\) (Remark 6.1; it would need a `\label`).
2. **Lemma 2.1 proof, line 184:** the displayed fourth-moment bound is the input of the classical Kolmogorov–Chentsov
   criterion. NS16 Appendix A.9 is formulated for \(C^{k,k}\) kernels and yields a continuous Gaussian function with the given
   covariance. It applies here with \(k=1\), because \(\nabla\partial^\alpha k\in L^2\), but getting a modification of the given \(Z_\alpha\) needs
   the usual extra line. Suggested: replace `and Kolmogorov's theorem \cite[Appendix~A.9]{NS16} gives continuous versions
   of the $Z_\alpha$.` by `and the Kolmogorov--Chentsov theorem (see also \cite[Appendix~A.9]{NS16}) gives continuous
   versions of the $Z_\alpha$.`
3. **Lemma 2.6(a) proof, line 279:** `\cite[\S4.1]{Sch14}`. In the 2nd edition, §4.2 is titled "Steiner formula and support
   measures" (§4.1 is "Local parallel sets"). Check the page and cite §4.2 if the formula is not displayed in §4.1.
4. **§7.3, line 540, last sentence:** "Lemma~U may fail, and with it the upper tail at speed $R^2$" suggests that failure of
   Lemma U implies failure of (U). Only sufficiency is shown, plus, for finite-range fields, necessity of single-box
   exponential tails (Proposition 1.3). Suggested: "For fields that are only finitely smooth, Lemma~U may fail; we do not
   know whether the upper tail at speed $R^2$ holds for them."
5. **Corollary 3.2(d):** "is a random variable" holds after completing the probability space (the count is measurable on
   the full-measure event \(\Omega'\)). A half-sentence saying so would make the convention explicit.

---

## Verdict

**PASS WITH FIXES.** All main results are correct as stated:
- Theorem 1.1 (lower tail at speed \(R^2\) for (W1)–(W3)).
- Proposition 1.2 (optimality for the Bargmann–Fock field) and Remark 6.1.
- Proposition 1.3.
- Theorem 1.5, conditional on Lemma U.

I re-derived each of them independently and found no mathematical error or gap. Build, metadata, author line,
acknowledgment and name scan pass. The bibliography data are correct. **4 required fixes**, all short wording or credit
corrections:
1. Abstract, line 48: the scope and content of the Lemma U reduction.
2. §1.4, line 155: the RV19 quotation is about Kostlan polynomials.
3. §1.5, line 162: optimality is proved only for the Bargmann–Fock field.
4. §8(2), line 546: "even the lower tail is open" needs "at this rate" and credit to BMR20.

---

## Re-review of revision 1

- Revision: commit 0a3e59a. md5 checked 2026-12-08 19:02–19:08 UTC: `main.tex` 9ede8b96cc6fcb7e975ad9abe65bcd42, `main.pdf`
  d4c7d2e15d676fcd7b5b940cf0d77aaa, 15 pp. The working tree equals 0a3e59a. Compared with the audited draft (66f34a7,
  `main.tex` 2386e815…).
- I read `REVISIONS.md`, as permitted. `AUDIT_paper_1.md` was still not read.
- **Verdict: PASS.** There are no remaining required fixes.

### 1. Only the listed passages changed
- `git diff 66f34a7 0a3e59a -- …/main.tex` changes exactly 13 lines: 48, 70, 155, 162, 165, 184, 279, 326, 472, 540, 546,
  563 and 605. That is 13 insertions and 13 deletions; the line count is still 618.
- A word-level diff of those lines shows only the edits of `REVISIONS.md` items 1–15.
- Stronger check: I applied the 16 old→new replacements of items 1–15 (item 15 has two) to the 66f34a7 file. Each old string
  occurs exactly once, and the result is **byte-identical** to the revision. So nothing else changed. No statement
  environment, displayed formula, proof step or constant was touched; all edits are prose or citations.

### 2. My required fixes
- Fix 1 (abstract, line 48) and fix 3 (§1.5, line 162) are applied with my texts verbatim.
- Fix 2 (§1.4, line 155) is applied with the identical text, once.

### 3. §8(2): the other auditor's text instead of my fix 4
The new text says the lower tail at the natural rate is open, and that BMR20 prove the lower-tail bound
\(c_1e^{-c_2n^{m/(m+2)}}\) for Kostlan's ensemble "for super-additive topological counts, among them the number of nodal
components".

This is **correct.** It matches BMR20 (arXiv:1811.08169), Corollary 2.18, "Lower concentration for topological counts of the
Kostlan ensemble": the bound is \(c_1e^{-c_2n^{d/(d+2)}}\) on \(\mathbb S^d\), with \(d=m\). The sentence after the corollary says it
applies to the number of components of \(\{f_n=0\}\) on the sphere.

It is **at least as accurate as my fix 4**:
- It makes the same correction (open only at the natural rate, with credit to BMR20).
- It also states which counts the bound covers.
- It avoids the corollary-number question.

The corollary assumes, in addition, a law of large numbers. It is implicit in "lower-tail bound" (the tail below the limit
\(c_N\)), and the nodal component count satisfies it (NS16), so the sentence is correct as written. A non-blocking option, for
symmetry with item 9, is to add "that satisfy a law of large numbers" after "super-additive topological counts".

### 4. Optional suggestions applied (items 8–15, including the adapted item 15)
I checked each against the sources. None introduces an error, and none changes a statement, proof or constant.

**Item 8 (RV19 Theorem 1.4 hypotheses, line 155).**
- "normalized non-degenerate", "\(\kappa\in C^8\)", "the spectral conditions of [NS16]" and \(|\kappa(x)|\le Ce^{-c|x|^2}\) are all hypotheses of RV19 Theorem 1.4 (arXiv TeX).
- The derivative-decay part of RV19's differentiability condition (\(\partial^\beta\kappa\to0\), \(|\beta|\le2\)) is not spelled out, but it follows from the listed hypotheses:
  - Gaussian decay gives \(\kappa\in L^1\), so the spectral measure has an \(L^1\) density.
  - \(\kappa\in C^8\) gives a finite 8th spectral moment.
  - Then \(\partial^\beta\kappa\) is the Fourier transform of an \(L^1\) function and tends to 0 (Riemann–Lebesgue).
- Nothing is missing in substance.
- Bookkeeping only (not in the paper): RV19 numbers its environments with one counter per section. The differentiability condition is therefore Condition 1.10 and the NS16 spectral condition is Condition 1.11. `REVISIONS.md` item 8 and STATUS.md ("Items for the confirmation of revision 1", item 3) swap these two numbers.

**Item 9 (BMR20 Corollary 1.6).** It assumes a law of large numbers with \(c_N>0\). Correct.

**Item 10 (McAuley).** His superpolynomial corollary assumes CovDecay-Pol(\(\beta\)) for every \(\beta>d\): \(K\) and its first derivatives
are \(O(|x|^{-\beta})\). "Covariances decaying faster than every power" is a fair summary.

**Item 11 (line 70, the Rozenshein note).**
- NS16's [YR] is Rozenshein's Master Thesis, Tel Aviv University, May 2015, with the same title (`data/src/P100/main.tex` lines 3997–3999). Source line 872, inside the quoted passage, cites [YR]; the paper's quote has `\cite{Roz17}`.
- Roz17 (arXiv:1604.00638) says it is based on that thesis.
- The note sits after the quotation, so the quote itself is unchanged.
- Correct.

**Item 12 (Sch14 §4.2).** §4.2 of the 2nd edition is "Steiner formula and support measures". Correct (= my optional suggestion 3).

**Item 13 (line 326).**
- The proof of Corollary 3.2(d) works verbatim with \(\Omega'\) replaced by the measurable event \(\{\mathrm{Crit}_\mu(F_r;Q)=\varnothing\}\), on which \(|F_r|+|\nabla F_r|>0\) on the closed square. So \(\mathbf 1_E\cdot N(F_r;\cdot)\) is measurable.
- This covers \(Y\) (§5) and \(\tilde X_j\) (§7.2).
- Correct. "The event below" refers forward, within the same sentence, to "an event on which …"; slightly unusual, but clear.

**Item 14 (§7.3, last sentence).** My optional suggestion 4, verbatim. Correct.

**Item 15 (adapted: bibliography notes for BMR20 and RV19).** In the revised text RV19 is cited with a number only as Theorem
1.4, and BMR20 only as Corollary 1.6. Both are the arXiv numbers. So "Theorems are cited …" for RV19 and "Corollaries are
cited …" for BMR20 are accurate and complete.

**Declined suggestions.** The declined optional suggestions 1, 2 and 5 of mine were optional, and the reasons given are sound.
For 5, §2.2 does define \(\mathcal F(V)\) as completed σ-algebras.

### 5. The other auditor's remaining changes
- "(conditional on Lemma~U)" is added in §1.6 (line 165) and in the §7.2 heading (line 472). Correct; it renders as "7.2. Proof of Theorem 1.5 (conditional on Lemma U).", and the log has no PDF-string warnings.
- The proof of Lemma 2.1 (line 184) now uses the Kolmogorov–Chentsov continuity theorem. Correct: \(\mathbb E|Z_\alpha(x)-Z_\alpha(y)|^4\le C|x-y|^{2+2}\) on \(\mathbb R^2\), so the criterion applies with excess exponent 2 > 0 and gives (locally Hölder) continuous modifications.

### 6. Build, PDF identity, metadata, names
- **Build:** `main.tex` alone copied to `/tmp/audit2_rr1`; pdflatex run 4 times.
  - The final log is clean: no warnings, no overfull or underfull boxes, no undefined references and no rerun request. The only pattern hits are informational package lines; `rerunfilecheck` reports `main.out` unchanged.
  - 15 pages, the same as the draft.
  - After masking `/CreationDate`, `/ModDate` and `/ID`, the rebuilt PDF is **byte-identical** to the committed `main.pdf`.
- **Metadata:** unchanged. Title as before, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- **Names:** the author line (lines 7, 43) and the acknowledgment line (line 552) are unchanged. A name scan of `main.tex`, the PDF text, STATUS.md and `REVISIONS.md` finds such names only in the acknowledgment line (in `main.tex` and the PDF); STATUS.md and `REVISIONS.md` contain none.

### 7. STATUS.md
- The md5 values for revision 1 (9ede8b96…, d4c7d2e1…; 15 pages) and for the audited draft (2386e815…, 691c5282…) match the files.
- The md5 it records for this report before the re-review (8796bcdb…) matches the committed version.
- Its "Result" line now states optimality only for the Bargmann–Fock field, consistent with fix 3.
- Its summary of this audit is accurate.

### Re-review verdict
**PASS.** All required fixes of the audit are correctly applied: 1–3 verbatim, and 4 via the other auditor's equivalent,
correct text. The applied optional changes and the other auditor's changes are correct and change no statement, proof or
constant. The build is clean and reproduces the committed PDF, and the md5 values in STATUS.md match. No remaining required
fix.
