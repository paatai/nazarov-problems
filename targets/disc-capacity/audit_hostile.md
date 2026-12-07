STATUS (2026-12-07 22:05 UTC): hostile audit IN PROGRESS. Math checks of §§0–8 done (below); numerics done; literature pending.

# Hostile audit (with literature check) — N147 / P026-Q2, constructor_A.md v1

Author: Curated by Paata Ivanisvili. Role: hostile auditor (`targets/ROLES.md`). Date: 2026-12-07.

Version audited: `targets/disc-capacity/constructor_A.md` v1 (status line 2026-12-07 21:10 UTC), `code_A/lemma_S_lp.py`,
and the ledger `NOTE.md` §6 (same time stamp). Source checked: `data/src/P026/main.tex` lines 732–757; openness block
`catalog/openness/E1_uncertainty.md`, "### P026-Q2". Audit scripts: `code_audit/` (single-threaded except BLAS, < 20 kB).

## 3. Detailed checks

### 3.0 Facts F0–F8 (§0)

* **F0** (logarithmic capacity; disc of radius R has capacity R). Content correct and standard. The theorem numbers
  "Cor. 5.2.2 / Thm 5.2.1" of Ransford could not be checked against the book here; the fact itself is in Ransford §5.2
  (table of capacities). Cosmetic.
* **F1** (réduite \(R^K_1\), \(\omega_K=\widehat R^K_1\)). All listed properties are standard (Armitage–Gardiner Ch. 5:
  \(\widehat R\le R\); \(\widehat R^K_1\) superharmonic, harmonic on \(\mathbb D\setminus K\); \(\widehat R^K_1=R^K_1=1\) on \(K\)
  outside a polar set by the fundamental convergence theorem; \(\widehat R^K_1=G[\mu_K]\), \(\mu_K\) on \(K\)). Correct.
* **F2** (\(V_{\mathbb D}(K)=1/C(K)\)). Correct (Gauss–Frostman for the Green kernel: \(\lambda=\mu_K/C\) gives energy \(1/C\);
  for any probability \(\lambda\) on \(K\) of finite energy \(\int\omega_K\,d\lambda=1\) and Cauchy–Schwarz in the energy space gives
  \(I_G(\lambda)\ge1/C\)). I am not sure the energy characterization is stated in Armitage–Gardiner §§5.3–5.5; a safe
  reference is Saff–Totik, *Logarithmic Potentials with External Fields*, Ch. II.5 (Green energy / Green equilibrium measure),
  or Landkof Ch. II. Fix (reference only). The normalization \(\operatorname{cap}_{\mathbb D}=e^{-1/C_*}\) matches NOTE §2
  (\(x\mapsto e^{-1/x}\) is increasing, so "inner" commutes with it), and \(\operatorname{cap}_{\mathbb D}\{|\varphi_a|\le\rho\}=\rho\)
  is right (\(a=0\): \(\omega=\min(1,\log\frac1{|z|}/\log\frac1\rho)\), flux \(1/\log\frac1\rho\) by F5; conformal invariance).
* **F3** (\(\nu\ge0\) on Borel \(F\), \(G[\nu]\le1\) ⟹ \(\nu(F)\le C_*(F)\)). Proof checked: \(\nu\) is locally finite
  (\(G[\nu](0)\le1\) gives \(\nu(\overline D(0,r))\le1/\log\frac1r\)); \(\nu|_{K'}\) has bounded potential, hence does not charge
  the Borel polar set \(\{z\in K':\omega_{K'}<1\}\); Tonelli for the symmetric kernel \(G\ge0\) gives
  \(\int\omega_{K'}d\nu|_{K'}=\int G[\nu|_{K'}]d\mu_{K'}\le C(K')\); inner regularity of the Radon measure \(\nu\). Correct.
* **F4** Correct (finite energy on compacts; a compact polar set carries no probability measure of finite energy; inner
  regularity for Borel polar sets).
* **F5** Correct (\(z\mapsto\log|1-\bar wz|\) is harmonic on \(|z|<1/|w|\); \(\log\max(\rho,|w|)\) is the circle mean of
  \(\log|z-w|\); Tonelli with \(G\ge0\)).
* **F6** Correct (a nonnegative superharmonic \(s\) has the harmonic minorant \(0\), so \(s=G[\tau]+h\), \(h\ge0\) the greatest
  harmonic minorant; if \(s\le G[\mu]\) with \(G[\mu]\not\equiv\infty\) then \(0\le h\le\) the greatest harmonic minorant of a potential, which is \(0\)).
* **F7** Correct: Ransford Def. 3.8.1 / Thm 3.8.3 (a connected set with more than one point is non-thin at every point of its
  closure). It is applied only to \(u=U_\mu-M\), which is subharmonic on all of \(\mathbb C\), so the hypothesis "subharmonic near
  \(\zeta\)" holds.
* **F8** Correct. Exterior version: \(H(w)=h(1/\bar w)\) is harmonic on \(\mathbb D\), continuous on \(\overline{\mathbb D}\), \(H=h\) on
  \(\mathbb T\), and \(H(1/\bar\zeta)=h(\zeta)\). In Lemma S it is applied to \(w\mapsto\log|z-w|-\log|w|\), which is singular at
  \(w=z\) when \(|z|=1\); the identities \(U_{\beta_\zeta}(z)=\log|z-\zeta|-\log|\zeta|\) (\(|\zeta|>1\)) and \(U_{\beta_\zeta}(z)=\log|z-\zeta|\)
  (\(|\zeta|<1\)) at points \(z\in\mathbb T\) then follow by continuity: \(\beta_\zeta\) has a bounded density on \(\mathbb T\), so
  \(U_{\beta_\zeta}\) is continuous on \(\mathbb C\). Fix: add this one-line remark (minor).

### 3.1 Reductions R1–R4 (§1)
* R1: \(A_\delta=\{u\le-\delta\}\cap\mathbb D\) is a \(G_\delta\) (u is u.s.c.), so Borel. Correct for monotone bounds.
  Caveat for statements with a smallness threshold (Q-δ₀): "WLOG \(E=A_\delta\)" needs the threshold adjusted, because
  \(\operatorname{cap}A_\delta\) may exceed \(\kappa\) while \(\operatorname{cap}E\le\kappa\). It works with \(\kappa'=\kappa^{1/(c+\varepsilon)}\): if
  \(\operatorname{cap}A_\delta>\kappa\) then \(\operatorname{cap}A_{c\delta}\ge\operatorname{cap}A_\delta>\kappa\ge(\operatorname{cap}E)^{c+\varepsilon}\). Minor fix (one sentence).
* R2, R3, R4: correct. (In R3 the maximum principle is applied on the domain \(\{|z|>1\}\cup\{\infty\}\), where \(\infty\) is an interior
  point and \(v=U_\mu-m\log|z|-M\) extends harmonically to \(\infty\) with value \(-M\); boundary values \(\le0\) on \(\mathbb T\) by
  u.s.c. and R2. The Jensen computation \(\int u\,d\sigma=\int\log^+|\zeta|d\mu-M\) is right.)

### 3.2 Theorem A (§2) — checked line by line
* Statement equivalence: \(\operatorname{cap}_{\mathbb D}(A_{c\delta})\ge(\operatorname{cap}_{\mathbb D}E)^c\iff1/C_*(A_{c\delta})\le c/C_*(E)\). Correct, including the cases
  \(C_*=0\) and \(C_*=\infty\).
* Step 1: \(s=-u/\delta\) is admissible in the definition of \(R^K_1\), so \(-u/\delta\ge R^K_1\ge\omega_K\) and
  \(T=\{\omega_K\ge c\}\subset A_{c\delta}\). Correct. (Degenerate case \(u\equiv-\infty\): then \(A_{c\delta}=\mathbb D\) and the claim is
  trivial; with the Armitage–Gardiner convention \(s\equiv+\infty\) is not superharmonic, so this case should be excluded
  explicitly. Cosmetic.)
* Step 2: \(\min(\omega_K,c)\) is superharmonic, \(0\le w\le G[\mu_K]\), so \(w=G[\tau]\) (F6). Correct.
* Step 3 (support of \(\tau\)): \(O_1=\{\omega_K>c\}\) open (l.s.c.), \(w\equiv c\) there; \(O_2=\{z\in\mathbb D\setminus K:\omega_K<c\}\) open
  (\(\omega_K\) harmonic, hence continuous, on \(\mathbb D\setminus K\)), \(w=\omega_K\) harmonic there; the complement of \(O_1\cup O_2\) is
  exactly \(Z_1\cup Z_2\); \(Z_2\subset\{z\in K:\omega_K<1\}\) is a Borel polar set; \(\tau\) does not charge it (F4, \(G[\tau]\le c\)).
  So \(\tau\) lives on \(Z_1\subset T\) and \(G[\tau]=w=c\) there. Correct.
* Step 4 (mass of \(\tau\)): \(s_0=\min\{1,\log\frac1{|z|}/\log\frac1{r_0}\}\) is admissible, so \(\omega_K\le s_0<c\) on
  \(\{r_0^c<|z|<1\}\); hence \(Z_1\subset\overline D(0,r_0^c)\), \(\tau\) is finite, and \(G[\tau]=G[\mu_K]\) on the annulus; F5 on
  \(|z|=\rho\in(r_0^c,1)\) gives \(\tau(\mathbb D)\log\frac1\rho=\mu_K(\mathbb D)\log\frac1\rho\) (both measures live in
  \(\overline D(0,r_0^c)\); note \(r_0<r_0^c\)). Correct.
* Step 5: \(T\) is Borel (\(G_\delta\)), \(\nu=\tau/c\) lives on \(T\), \(G[\nu]\le1\), so F3 gives \(C_*(T)\ge C(K)/c\). Correct.
* Equality for \(u=m\log|\varphi_a|=-mG(\cdot,a)\): correct. Audit remark: equality holds much more generally, e.g. for every finite
  sum \(u=-\sum_jm_jG(\cdot,a_j)\) and every \(\delta\), because then \(\min(-u/\delta,1)\) is itself the condenser potential of \(A_\delta\)
  (it is \(1\) on \(A_\delta\), harmonic off it, \(\to0\) at \(\mathbb T\)), so \(T=A_{c\delta}\). Confirmed numerically (§4.3).
* **Verdict: VALID.** The proof is complete and every cited fact is used within its hypotheses. Remark A1's "the natural
  capacity" is an interpretation, not a theorem; see §5.

### 3.3 Theorem B and Corollary B1 (§3)
* \(\lambda=\tau/C(K)\) has Green energy \(C^{-2}\int w\,d\tau=c/C(K)\): correct (\(w=c\) on \(Z_1\)).
* Conversion \(I(\lambda)=\iint G\,d\lambda d\lambda-\iint\log|1-\bar wz|\,d\lambda d\lambda\) with \(|1-\bar wz|\ge1-r_0^{2c}\ge1-r^{2c}\) on
  \(\overline D(0,r_0^c)^2\): correct; both integrals finite.
* \(\operatorname{cap}T\ge e^{-I(\lambda)}\) for the Borel set \(T\): correct, but the compacts \(K_n\) must be chosen **increasing**
  (finite unions) for the monotone-convergence step. Minor fix.
* \(V_{\mathbb D}(K)\le\iint G\,d\omega\,d\omega\le\log\frac{\sigma_E}{\operatorname{cap}K}\) with \(\omega\) the logarithmic equilibrium
  measure: correct. The chain of inequalities and the supremum over \(K\) are correct.
* B1: \(r\le1-\eta/2\); \(1-x^c\ge c(1-x)\) on \([0,1]\) (derivative check); \(1-\bar wz=(1-|a|^2)+\bar a(a-z)+(\bar a-\bar w)z\);
  \(|1-\bar wz|\le2\eta+2s\le3\eta\). Correct.
* Remark B2 "the factor \(\eta^{1-c}\) is sharp": correct up to a \(c\)-dependent constant, but the write-up should say why
  Prop. C is in the scope of B1: for \(E=A_\delta=\{|\varphi_a|\le e^{-L}\}\) the Euclidean centre \(a'\) is not \(a\); B1 applies with
  \(s=R(e^{-L})\le\eta'/2\), \(\eta'=1-|a'|\), as soon as \(e^{-L}\le1/4\) (then \(R\le\operatorname{dist}(E,\mathbb T)\)), and \(\eta'\asymp\eta\).
  Numerically (§4.1) the true ratio divided by \(\eta'^{1-c}\) is \(1.1\)–\(1.8\) while B1's constant \(\frac c23^{-c}\) is \(0.09\)–\(0.17\):
  bounded gap. Minor fix.
* **Verdict: VALID WITH FIXES (minor: increasing \(K_n\); scope of the sharpness remark).**

### 3.4 Lemma C0 and Proposition C (§4)
* C0: \(f\ge0\) since \(\max P(a,\cdot)=q\); mass \(m+m(q-1)=mq\); \(U_\nu=-m\log|1-\bar az|\) on \(\mathbb D\) by F8 applied to the harmonic
  function \(w\mapsto\log|1-\bar zw|\), and on \(\mathbb T\) by continuity. Correct (numerically \(5\cdot10^{-15}\), §4.1).
* Disc formula: centre \((1-\rho^2)a/(1-\rho^2|a|^2)\), radius \(\rho(1-|a|^2)/(1-\rho^2|a|^2)\). Re-derived: the numerator of the squared
  radius is \(\rho^2(1-|a|^2)^2\). Correct. The set lies in \(\mathbb D\), so \(A_t\) is the full closed disc and \(\operatorname{cap}A_t=R\).
* Prop. C: \(|a|=\frac{1-m}{1+m}\Rightarrow q=1/m\), \(1-|a|^2=\frac{4m}{(1+m)^2}\). Both displayed inequalities re-derived; 450 numerical
  tests, no violation. (i) correct (the ratio for \(\gamma=0.9\), \(c=0.5\), \(\delta=m\) is \(1.47,\,0.95,\,0.38,\,0.15\) at
  \(m=10^{-2},10^{-4},10^{-8},10^{-12}\); slow but \(\to0\)). (ii) "Q-κ false for every fixed \(\delta\)": correct, it uses only
  ratio \(\le(4m)^{1-c}/(1-e^{-2cL})\to0\).
* **Error (minor, not fatal) in (ii).** The text says "Here \(\log\frac1{\operatorname{cap}E}\ge L\), so
  \(\operatorname{cap}A_{c\delta}\le(1+o(1))(4\delta/\log\frac1{\operatorname{cap}E})^{1-c}(\operatorname{cap}E)^c\)". The inequality \(\log\frac1{\operatorname{cap}E}\ge L\)
  gives \(m\ge\delta/\log\frac1{\operatorname{cap}E}\), i.e. the wrong direction. The asymptotic conclusion is still true, by the other
  bound \(\log\frac1{\operatorname{cap}E}\le L+\log\frac{(1+m)^2}{4m}\), which gives \(m\le\frac{\delta}{\log(1/\operatorname{cap}E)}\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)\),
  and the bracket \(\to1\) as \(m\to0\) with \(\delta\) fixed. **NOTE C3(ii) states the bound without the factor \(1+o(1)\), and that
  version is false**: at \(m=0.01\), \(\delta=0.1\), \(c=\frac12\) the ratio \(\operatorname{cap}A_{c\delta}/(\operatorname{cap}E)^c\) is \(0.1980\), while
  \((4\delta/\log\frac1{\operatorname{cap}E})^{1-c}/(1-e^{-2c\delta/m})=0.1738\) (also violated, more narrowly, at \(\delta=1\), \(m=10^{-2},10^{-3}\)).
  Fix: replace by the correct explicit form
  \[\frac{\operatorname{cap}A_{c\delta}}{(\operatorname{cap}E)^c}\le\Bigl(\frac{4\delta}{\log(1/\operatorname{cap}E)}\Bigr)^{1-c}
  \frac{\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)^{1-c}}{1-e^{-2c\delta/m}},\]
  or keep "\((1+o(1))\) as \(m\to0\), \(\delta\) fixed", with the correct justification.
* (iii): "the loss is exactly of order \((\delta/\log\frac1{\operatorname{cap}E})^{1-c}\)" needs the qualifier "when \(L=\delta/m\gtrsim\log\frac1m\)"
  (e.g. \(\delta\) fixed, \(m\to0\)). In general the family has loss \(\asymp_c m^{1-c}\) (for \(L\ge L_0\)) and
  \(m\ge\delta/\log\frac1{\operatorname{cap}E}\) always, so it is always consistent with Q-log; for \(\delta=m\) the loss \(m^{1-c}\) is much larger than
  \((m/\log\frac1m)^{1-c}\). Minor fix.
* Remark C1's "the mass bound only forces \(\eta\gtrsim m\)" is untagged; it is in fact exactly true for the realization question
  (balayage onto \(\mathbb T\) shows that any \(\mu\) with \(U_\mu-M=m\log|\varphi_a|\) on \(\mathbb D\) has mass \(\ge mq\)), but it is not written.
  Tag it [heuristic] or add the two-line argument. Cosmetic.
* **Verdict: VALID WITH FIXES** (the main consequences (i), (ii) stand; fix the justification in (ii), the false explicit NOTE
  form of C3(ii), and the qualifier in (iii)).

### 3.5 Lemma S (§5)
* Balayage identities (all three cases of \(\zeta\)), \(\beta'(\mathbb T)=\mu'(\mathbb C)\le1\), \(U_{\beta'}=U_{\mu'}-K_{out}\) on \(\mathbb T\),
  \(U_{\beta'}(a)\ge U_{\mu'}(a)-K_{out}\) (uses \(\log|1-\bar\zeta a|\ge\log|a-\zeta|\)): correct; Tonelli is justified because
  \(\log|z-e^{i\varphi}|\le\log2\) for \(|z|\le1\).
* Test measure \(P(b,\cdot)d\sigma\): \(\int\log|e^{i\theta}-a|P(b,\cdot)d\sigma=\log|1-\bar ba|\) (use \(|e^{i\theta}-a|=|1-\bar ae^{i\theta}|\)) and
  \(\int U_{\beta'}P(b,\cdot)d\sigma=\int\log|e^{i\varphi}-b|\,d\beta'\): correct.
* \(\int\log\frac{|e^{i\varphi}-a|}{|e^{i\varphi}-b|}d\beta'\le\max(0,\kappa_{a,b})\) (mass \(\le1\)): correct.
* Derivative: \(\partial_x\frac{1+|a|^2-2|a|x}{1+s^2-2sx}\) has numerator \(2(s-|a|)(1-s|a|)\le0\): re-derived, correct; \(\kappa_{a,b}=\log\frac{1+|a|}{1+s}\le|a|-s\).
* Choice \(s=(1-m)/|a|\) when \(1-|a|^2<m\): \(s\in[0,|a|)\), \(1-s|a|=m\), \(|a|-s\le m\). Both bounds hold in all cases, hence the
  minimum. Case \(a=0\) correct.
* NOTE C4's sentence "the effective local scale at an isolated atom of mass m is therefore \(\ge m/e\)" is an interpretation
  (the passage to capacities needs the Harnack step the constructor withdrew). Either define the scale as
  \(e^{-(U_{\mu'}(a)-M)/m}\) (then it is a restatement of Lemma S) or tag the sentence [heuristic]. Minor fix.
* Remark S1 (heuristic, correctly untagged as proved) has two numerical slips: the Möbius scale \(e^{-h(a)/m}\) is
  \(1-|a|^2=\frac{4m}{(1+m)^2}\approx4m\), not \(2m\); and the "hole" configuration gives scale \(\approx1.75m\), not \(\approx\pi m\)
  (§4.2; analytically \(m\,e^{0.555}\): the arc potential at \(1\) is \(m\log\frac{\pi m}e\) and the needed \(M'\) is \(\approx0.41m\)). Cosmetic.
* **Verdict: VALID** (with the minor NOTE wording fix).

### 3.6 §6 (untruncated)
* [proved] part: \(\operatorname{cap}L_t\le e^{(M-t)/m}\) via Frostman (\(U_\omega\ge\log\operatorname{cap}K\) on \(\mathbb C\), Ransford Thm 3.3.4) and Fubini:
  correct (needs \(m>0\)). Equality for finitely atomic \(\mu\): correct (\((u+t)/m\) is the Green function of \(\widehat{\mathbb C}\setminus L_t\) with
  pole at \(\infty\); \(L_t\) has no holes by the maximum principle; \(u\) is continuous off the atoms); \(M\ge0\) from R3. VALID.
* The exact formula for continuous potentials is labelled sketch / not claimed: correctly tagged.

### 3.7 §7 numerics and §8 missing lemma
* §7 is tagged [numerical] and the code comment says the LP is neither an upper nor a lower bound: correct tagging. I re-ran
  `code_A/lemma_S_lp.py` (output identical to the table) and wrote an independent discretization (§4.2). NOTE C6 says the
  saturation is "\(\approx m\log\frac1m-0.4m\) for every \(m\in\{0.2,0.05,0.01\}\)": the constructor's own table gives
  \(-0.21m\), \(-0.35m\), \(-0.40m\) (mine: \(-0.21m\), \(-0.34m\), \(-0.38m\)). Cosmetic fix: "\(m\log\frac1m-\theta_m m\), \(\theta_m\in[0.2,0.4]\)".
* §8: ML is stated as a missing lemma and tagged unproved; the background bound (b) is tagged sketch; the "why not enough"
  paragraph is tagged heuristic; the stopping-time step is declared unproved. Correctly tagged. (I checked (b)'s one
  inequality \(|1-\bar b\zeta|\ge(1-|b||z_0|)-|b||\zeta-z_0|\ge m_r-r\): fine.)
