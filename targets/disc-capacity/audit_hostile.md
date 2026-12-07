STATUS (2026-12-07 22:12 UTC): hostile audit FINAL for constructor_A.md v1. No fatal error. Thm A VALID; Thm B / Cor. B1
VALID WITH FIXES; Lemma C0 VALID; Prop. C VALID WITH FIXES (the explicit bound in NOTE C3(ii) is false as stated; corrected form in
§7); Lemma S VALID; §6 (proved part) VALID; §§7–8 correctly tagged. Q-δ₀ is a faithful reading of the source; Thm A settles the
Green-capacity variant V-G, not N147 as posed. Literature: Thm A known in substance; Thm B routine; the Möbius obstruction (Prop. C) and
Lemma S are new as far as we can tell. Recommended status: STILL OPEN in the precise form Q-δ₀, with partial results. These are
verified by this audit and by the level-1 blind reconstruction recorded in AUDIT.md, once the listed fixes are applied.

# Hostile audit (with literature check) — N147 / P026-Q2, constructor_A.md v1

Author: Curated by Paata Ivanisvili. Role: hostile auditor (`targets/ROLES.md`). Date: 2026-12-07.

Version audited: `targets/disc-capacity/constructor_A.md` v1 (status line 2026-12-07 21:10 UTC), `code_A/lemma_S_lp.py`,
and the ledger `NOTE.md` §6 (same time stamp). Source checked: `data/src/P026/main.tex` lines 160–190 and 732–757; openness block
`catalog/openness/E1_uncertainty.md`, "### P026-Q2". Audit scripts: `code_audit/` (four single-threaded scripts, run with
BLAS threads set to 1, total < 25 kB, total runtime about 65 s).

## 1. Verdict table

| Claim (constructor_A.md) | Verdict | Fixes (numbers refer to §7) |
|---|---|---|
| §0 facts F0–F8 (hypotheses as stated) | VALID | references and one continuity remark (fixes 12, 13) |
| §1 reductions R1–R4 | VALID WITH FIXES | R1 with a smallness threshold (fix 6) |
| Theorem A, Steps 1–5, and the equality case | VALID | cosmetic only (fix 14) |
| Theorem B | VALID WITH FIXES | monotone-convergence step (fix 4) |
| Corollary B1 | VALID | — |
| Remark B2 (sharpness of \(\eta^{1-c}\)) | VALID WITH FIXES | scope argument (fix 5) |
| Lemma C0 and the pseudo-hyperbolic disc formula | VALID | — |
| Prop. C, both displayed inequalities and (i) | VALID | — |
| Prop. C (ii) | VALID WITH FIXES | wrong-direction justification (fix 1); **NOTE C3(ii) explicit bound false** (fix 2) |
| Prop. C (iii) | VALID WITH FIXES | missing qualifier (fix 3) |
| Remark C1 (untagged claim "mass forces \(\eta\gtrsim m\)") | true, proof missing | add the 5-line proof given in §3.4, or tag it (fix 7) |
| Lemma S | VALID | NOTE C4 wording (fix 8) |
| Remark S1 (heuristic) | correctly tagged; two numerical slips | fix 9 |
| §6 proved part (\(\operatorname{cap}L_t\le e^{(M-t)/m}\), atomic equality) | VALID | — |
| §6 sketch part | correctly tagged as not claimed | — |
| §7 numerics | correctly tagged as evidence; reproduced | NOTE C6 wording (fix 10) |
| §8 (ML, background bound (b), "why not enough") | correctly tagged as unproved / sketch / heuristic | — |
| NOTE §2 restatement (class \(\mathcal A\), Q-δ₀) | faithful | record the justification (fix 11) |

## 2. Summary

* **Fatal errors: none.** Every [proved] claim survives. The proofs of Theorem A, Lemma C0, Prop. C (displayed bounds), Lemma S and
  the §6 bound are complete, and every cited fact is used within its hypotheses.
* **One false statement**, in the ledger and not in the constructor's file: NOTE C3(ii) drops the factor \(1+o(1)\) from Prop. C(ii).
  The resulting explicit inequality fails: at \(m=0.01\), \(\delta=0.1\), \(c=\frac12\) the left side is \(0.1980\) and the right side is
  \(0.1738\). In fact it fails for every fixed \(\delta\) once \(m\lesssim e^{-2\delta}/4\), by a factor that tends to \(1\) (§3.4). In the
  constructor's Prop. C(ii) the asymptotic statement is true, but the one-line justification uses an inequality in the wrong
  direction. A correct explicit bound is given in fix 2; it is checked at 18000 parameter points (§4.1).
* **Minor gaps** (all fully specified in §7):
  * the monotone-convergence step in Theorem B;
  * R1 when the statement has a smallness threshold;
  * the scope of Remark B2;
  * a missing qualifier in Prop. C(iii);
  * untagged sentences in Remark C1 and NOTE C4;
  * numerical slips in Remark S1 and NOTE C6.
* **Faithfulness (§5).**
  * Q-δ₀ is a faithful and natural precise reading of the source. Restricting to \(u=U_\mu-M\) is forced: under the literal wording,
    which allows an arbitrary entire harmonic part, the question is trivially false, even with \(\mu=0\) (§5.2, §4.4).
  * Theorem A answers the Green-capacity variant V-G completely, and that reading is defensible. It is not the natural reading of N147:
    it discards the mass normalization and the logarithmic-potential structure that the source puts in the hypotheses, and it says
    nothing in logarithmic capacity near \(\mathbb T\), where Prop. C shows a genuine loss.
* **Literature (§6).**
  * Theorem A is known in substance: the two-constants comparison plus the scaling of the capacitary potential on its own level sets.
    A weaker inequality of the same type, with constant \((1-c)/c\) instead of \(1/c\), is in Kołodziej's 2005 memoir.
  * Theorem B is a routine conversion from Green to logarithmic energy.
  * Prop. C (the Möbius obstruction) and Lemma S are new as far as we can tell.
  * No published work addresses BNS §6.2.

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
* R1: \(A_\delta=\{u\le-\delta\}\cap\mathbb D\) is a \(G_\delta\) (u is u.s.c.), so Borel. Correct for monotone bounds without a
  smallness hypothesis. Caveat for statements with a smallness threshold (Q-δ₀): "WLOG \(E=A_\delta\)" needs the threshold adjusted,
  because \(\operatorname{cap}A_\delta\) may exceed \(\kappa\) while \(\operatorname{cap}E\le\kappa\). It works with \(\kappa'=\kappa^{1/(c+\varepsilon)}\) (for \(\kappa<1\)):
  if \(\operatorname{cap}A_\delta>\kappa\) then \(\operatorname{cap}A_{c\delta}\ge\operatorname{cap}A_\delta>\kappa\ge(\operatorname{cap}E)^{c+\varepsilon}\). Minor fix (one sentence).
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
* Step 4 (mass of \(\tau\)): \(s_0=\min\{1,\log\frac1{|z|}/\log\frac1{r_0}\}\) is admissible (it equals \(1\) on \(K\subset\overline D(0,r_0)\)), so
  \(\omega_K\le s_0<c\) on \(\{r_0^c<|z|<1\}\); hence \(Z_1\subset\overline D(0,r_0^c)\), \(\tau\) is finite, and \(G[\tau]=G[\mu_K]\) on the annulus;
  F5 on \(|z|=\rho\in(r_0^c,1)\) gives \(\tau(\mathbb D)\log\frac1\rho=\mu_K(\mathbb D)\log\frac1\rho\) (both measures live in
  \(\overline D(0,r_0^c)\); note \(r_0<r_0^c\)). Correct.
* Step 5: \(T\) is Borel (\(G_\delta\)), \(\nu=\tau/c\) lives on \(T\), \(G[\nu]\le1\), so F3 gives \(C_*(T)\ge C(K)/c\). Correct.
* Equality for \(u=m\log|\varphi_a|=-mG(\cdot,a)\): correct. Audit remark: equality holds much more generally, e.g. for every finite
  sum \(u=-\sum_jm_jG(\cdot,a_j)\) and every \(\delta\), because then \(\min(-u/\delta,1)\) is itself the condenser potential of \(A_\delta\)
  (it is \(1\) on \(A_\delta\), harmonic off it, \(\to0\) at \(\mathbb T\)), so \(T=A_{c\delta}\). Confirmed numerically (§4.3).
* Equivalent form (audit remark, useful for the literature check): Theorem A applied to all pairs of levels says exactly that
  \(t\mapsto t\,C_*(A_t)\) is nonincreasing on \((0,\infty)\).
* **Verdict: VALID.** The proof is complete and every cited fact is used within its hypotheses. Remark A1's "the natural
  capacity" is an interpretation, not a theorem; see §5.

### 3.3 Theorem B and Corollary B1 (§3)
* \(\lambda=\tau/C(K)\) has Green energy \(C^{-2}\int w\,d\tau=c/C(K)\): correct (\(w=c\) on \(Z_1\)).
* Conversion \(I(\lambda)=\iint G\,d\lambda d\lambda-\iint\log|1-\bar wz|\,d\lambda d\lambda\) with \(|1-\bar wz|\ge1-r_0^{2c}\ge1-r^{2c}\) on
  \(\overline D(0,r_0^c)^2\): correct; both integrals finite.
* \(\operatorname{cap}T\ge e^{-I(\lambda)}\) for the Borel set \(T\): correct in substance, but the text chooses compacts \(K_n\subset T\) with
  \(\lambda(K_n)\to1\) and then invokes monotone convergence, which needs \(K_n\) **increasing**. Fix: replace \(K_n\) by \(K_1\cup\dots\cup K_n\),
  or replace "monotone convergence" by absolute continuity of the integral (the kernel \(\log\frac1{|z-w|}+\log2\ge0\) is
  \(\lambda\otimes\lambda\)-integrable because \(I(\lambda)<\infty\), and \((\lambda\otimes\lambda)(T^2\setminus K_n^2)\le2(1-\lambda(K_n))\to0\)). Minor.
* \(V_{\mathbb D}(K)\le\iint G\,d\omega\,d\omega\le\log\frac{\sigma_E}{\operatorname{cap}K}\) with \(\omega\) the logarithmic equilibrium
  measure: correct. The chain of inequalities and the supremum over \(K\) are correct.
* B1: \(r\le|a|+s\le1-\eta/2\); \(1-x^c\ge c(1-x)\) on \([0,1]\) (derivative check); \(1-\bar wz=(1-|a|^2)+\bar a(a-z)+(\bar a-\bar w)z\);
  \(|1-\bar wz|\le2\eta+2s\le3\eta\). Correct.
* Remark B2 "the factor \(\eta^{1-c}\) is sharp": correct up to a \(c\)-dependent constant, but the write-up should say why
  Prop. C is in the scope of B1. For \(E=A_\delta=\{|\varphi_a|\le\rho\}\), \(\rho=e^{-L}\), \(a>0\) WLOG, the Euclidean centre is
  \(a'=\frac{(1-\rho^2)a}{1-\rho^2a^2}\ne a\) and the radius is \(R=\frac{\rho(1-a^2)}{1-\rho^2a^2}\). One computes
  \(\operatorname{dist}(E,\mathbb T)=1-a'-R=\frac{(1-a)(1-\rho)}{1+\rho a}\) and \(\eta':=1-a'=\frac{(1-a)(1+\rho^2a)}{1-\rho^2a^2}\in[\eta,\frac{1+\rho^2}{1-\rho^2}\eta]\).
  The condition \(R\le\eta'/2\) (i.e. \(R\le\operatorname{dist}(E,\mathbb T)\)) is \(\rho(1+a)\le(1-\rho)(1-\rho a)\), which holds when
  \(\rho\le2-\sqrt3\), in particular for \(e^{-L}\le1/4\). Then B1 applies with \((a',R,\eta')\), \(\eta'\asymp\eta\).
  Numerically (§4.1) the true ratio divided by \(\eta'^{1-c}\) is \(1.14\)–\(1.83\), while B1's constant \(\frac c23^{-c}\) is \(0.095\)–\(0.165\):
  the gap is bounded. Minor fix.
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
  \((4\delta/\log\frac1{\operatorname{cap}E})^{1-c}/(1-e^{-2c\delta/m})=0.1738\). The failure is not isolated. As \(L=\delta/m\to\infty\),
  \(\log\frac{\text{ratio}}{\text{NOTE bound}}\to(1-c)\bigl[\log\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)-2\log(1+m)\bigr]\), which is
  positive iff \(\log\frac{(1+m)^2}{4m}>(2+m)\delta\), i.e. roughly iff \(m<e^{-2\delta}/4\). So for every fixed \(\delta\) the NOTE form fails
  for all small \(m\), by a factor \(1+O(\frac m\delta\log\frac1m)\to1\). The exact check in §4.1 finds violations at \(\delta=0.1\) and \(1\) for
  all \(m\in\{10^{-2},10^{-3},10^{-4},10^{-6}\}\), and at \(\delta=5\) for \(m=10^{-6}\). Fix: replace by the correct explicit form
  \[\frac{\operatorname{cap}A_{c\delta}}{(\operatorname{cap}E)^c}\le\Bigl(\frac{4\delta}{\log(1/\operatorname{cap}E)}\Bigr)^{1-c}
  \frac{\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)^{1-c}}{1-e^{-2c\delta/m}}\]
  (at the test point the right side is \(0.2000\ge0.1980\)), or keep "\((1+o(1))\) as \(m\to0\), \(\delta\) fixed", with the correct justification.
* (iii): "the loss is exactly of order \((\delta/\log\frac1{\operatorname{cap}E})^{1-c}\)" needs the qualifier "when \(L=\delta/m\gtrsim\log\frac1m\)"
  (e.g. \(\delta\) fixed, \(m\to0\)). In general the family has loss \(\asymp_{c,L_0}m^{1-c}\) (for \(L\ge L_0\)) and
  \(m\ge\delta/\log\frac1{\operatorname{cap}E}\) always, so it is always consistent with Q-log; for \(\delta=m\) the loss \(m^{1-c}\) is much larger than
  \((m/\log\frac1m)^{1-c}\). The same qualifier is needed in NOTE §5, second bullet. Minor fix.
* Remark C1's "the mass bound only forces \(\eta\gtrsim m\)" is untagged. It is true for the realization question, by the following
  argument, which is not written in the file. Suppose \(\mu\ge0\) is compactly supported and \(U_\mu-M=m\log|\varphi_a|\) on \(\mathbb D\).
  * The Riesz measure gives \(\mu|_{\mathbb D}=m\delta_a\).
  * Balayage of \(\mu|_{\{|\zeta|>1\}}\) onto \(\mathbb T\), as in Lemma S, gives a positive measure \(\beta\) on \(\mathbb T\) with
    \(\beta(\mathbb T)=\mu(\mathbb C)-m\) and \(U_\beta=-m\log|1-\bar az|+\mathrm{const}\) on \(\mathbb D\).
  * Comparing Fourier coefficients (\(U_\beta(z)=-\mathrm{Re}\sum_{k\ge1}\frac{z^k}k\hat\beta(k)\)) gives
    \(\beta=(\beta(\mathbb T)+m-mP(a,\cdot))\,\sigma\).
  * Positivity of \(\beta\) forces \(\beta(\mathbb T)\ge m(q-1)\), so \(\mu(\mathbb C)\ge mq\). Hence \(\mu(\mathbb C)\le1\) gives
    \(\eta=1-|a|\ge\frac{2m}{1+m}\).

  Fix: add this argument, or tag the sentence [heuristic]. Cosmetic.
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
* Remark S1 (heuristic, correctly not tagged as proved) has two numerical slips. First, the Möbius scale \(e^{-h(a)/m}\) is
  \(1-|a|^2=\frac{4m}{(1+m)^2}\approx4m\), not \(2m\) (it is \(\eta\) that is \(\approx2m\)). Second, the "hole" configuration gives
  scale \(\approx1.75m\), not \(\approx\pi m\). Analytically the scale is \(m\,e^{0.556}\): the arc potential at \(1\) is
  \(m\log\frac{\pi m}e\), and the needed \(M'\) is \(m\max_x g(x)\approx0.411m\), where
  \(g(x)=\log x-\frac12[(1+x)\log(1+x)+(1-x)\log(1-x)]+1\) is maximal at \(x\operatorname{artanh}x=1\). Numerically (§4.2) the scale is
  \(1.74\)–\(1.75\,m\). Cosmetic.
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
  \(-0.21m\), \(-0.35m\), \(-0.40m\) (mine: \(-0.21m\), \(-0.34m\), \(-0.38m\)). The "local scale \(\approx1.5m\)" is likewise
  \(\approx1.2m\)–\(1.5m\). Cosmetic fix: "\(m\log\frac1m-\theta_m m\), \(\theta_m\in[0.2,0.4]\); scale \(e^{\theta_m}m\)".
* §8: ML is stated as a missing lemma and tagged unproved; the background bound (b) is tagged sketch; the "why not enough"
  paragraph is tagged heuristic; the stopping-time step is declared unproved. Correctly tagged. (I checked (b)'s one
  inequality \(|1-\bar b\zeta|\ge(1-|b||z_0|)-|b||\zeta-z_0|\ge m_r-r\): fine.)

## 4. Independent numerics (evidence only)

All scripts are in `code_audit/`. They are single-threaded, run in about 65 s in total, and write nothing to disk. Commands:
`python3 mobius_check.py`, `python3 lemmaS_check.py`, `python3 greencap_check.py`, `python3 literal_reading_check.py`.

### 4.1 `mobius_check.py` (5 s): Lemma C0, Prop. C, Theorem B / B1 on the Möbius family
* Lemma C0: \(\max|U_\nu+m\log|1-\bar az||\) over 64 test points (interior and on \(\mathbb T\)) is \(4.7\cdot10^{-15}\). The disc formula's
  relative deviation is \(7.9\cdot10^{-12}\).
* Prop. C, both displayed inequalities: 450 tests over a grid of \((m,L,c,\gamma)\), with 0 violations. Both bounds are attained
  in the limits; the minimum ratios are \(1.0000\).
* Prop. C(i), \(c=0.5\), \(\delta=m\), ratio \(\operatorname{cap}A_{c\delta}/(\operatorname{cap}E)^\gamma\) at \(m=10^{-2},10^{-4},10^{-8},10^{-12}\):

  | \(\gamma\) | \(m=10^{-2}\) | \(10^{-4}\) | \(10^{-8}\) | \(10^{-12}\) |
  |---|---|---|---|---|
  | 0.5 | 0.286 | 0.029 | \(2.9\cdot10^{-4}\) | \(2.9\cdot10^{-6}\) |
  | 0.9 | 1.47 | 0.95 | 0.38 | 0.15 |
  | 0.99 | 2.13 | 2.07 | 1.89 | 1.72 |

  The ratio tends to 0 for every \(\gamma<1\), at the rate \((4m)^{1-\gamma}\), which is very slow for \(\gamma\) near \(1\).
* Prop. C(ii) against the NOTE C3(ii) form, computed exactly in the log domain with \(L\) cancelled analytically. The naive difference
  \(\log\operatorname{cap}A_{c\delta}-c\log\operatorname{cap}E\) loses about \(L\cdot10^{-16}\) to round-off, which matters for \(L\gtrsim10^8\).
  Each entry is log ratio vs log NOTE bound, with \(c=\frac12\); "V" marks a violation (first number larger).

  | \(\delta\) | \(m=10^{-2}\) | \(m=10^{-3}\) | \(m=10^{-4}\) | \(m=10^{-6}\) |
  |---|---|---|---|---|
  | 0.1 | \(-1.61934\) vs \(-1.74968\) V | \(-2.76173\) vs \(-2.78761\) V | \(-3.91212\) vs \(-3.91592\) V | \(-6.21461\) vs \(-6.21467\) V |
  | 1 | \(-1.61939\) vs \(-1.62538\) V | \(-2.76173\) vs \(-2.76348\) V | \(-3.91212\) vs \(-3.91241\) V | V (difference \(<10^{-5}\)) |
  | 5 | \(-1.61939\) vs \(-1.61267\) ok | \(-2.76173\) vs \(-2.76128\) ok | \(-3.91212\) vs \(-3.91210\) ok | V (difference \(<10^{-5}\)) |

  This matches the asymptotic sign rule of §3.4 (violation iff roughly \(m<e^{-2\delta}/4\)). The corrected explicit bound of fix 2
  holds at all 18000 points of a grid with \(m\in[10^{-8},0.9]\), \(\delta\in[10^{-3},50]\) and \(c\in\{0.1,0.3,0.5,0.7,0.9\}\). The maximum of
  \(\log\) ratio minus \(\log\) bound is \(-2\cdot10^{-9}\), so the bound is asymptotically tight.
* Theorem B / B1 on the Möbius family: 0 violations.
* B1 sharpness: the true ratio divided by \(\eta'^{1-c}\) lies in \([1.14,1.83]\) for \(m\in\{0.2,0.05,0.01,0.001\}\), \(L\in\{5,20\}\) and
  \(c\in\{0.25,0.5,0.75\}\). B1's constant \((c/2)3^{-c}\) is \(0.095,0.144,0.165\). So the order \(\eta^{1-c}\) is sharp, and the
  constant is off by a bounded factor (at most about 19).

### 4.2 `lemmaS_check.py` (53 s): the Lemma S extremal problem, with a different discretization from `code_A`
* Method:
  * \(\beta'\) has piecewise-constant density on about 400 arcs, geometric near the atom.
  * Potentials are exact: a Bernoulli-series Clausen function \(\mathrm{Cl}_2\) on \(\mathbb T\), checked against mpmath to \(4\cdot10^{-16}\),
    and the dilogarithm at the point \(a\).
  * The LP is solved with HiGHS. The constraint is then re-checked on at least 20001 points plus 17 per arc, and \(M'\) is raised by the
    largest violation.
  * "feasible" is therefore the objective of a configuration that satisfies the constraint on the fine grid: a lower bound for the
    supremum, up to the fine-grid resolution.
* Results at \(\eta=10^{-4}\), divided by \(m\):

  | \(m\) | LP | feasible | \(\log\frac1m\) | Lemma S: \(\log\frac em\) | hole configuration |
  |---|---|---|---|---|---|
  | 0.2 | 1.400 | 1.398 | 1.609 | 2.609 | 1.053 |
  | 0.05 | 2.657 | 2.656 | 2.996 | 3.996 | 2.439 |
  | 0.01 | 4.223 | 4.221 | 4.605 | 5.605 | 4.044 |

* At \(\eta=0.1\) the Jensen bound \(\log\frac1{1-|a|^2}=1.661\) is attained for \(m=0.05\) and \(m=0.01\), using only part of the
  available mass (0.90 and 0.18).
* Conclusions:
  * Lemma S is never violated.
  * The supremum lies in \([m\log\frac1m-\theta_mm,\ m\log\frac1m+m]\) with \(\theta_m=0.21,0.34,0.38\). The lower end is numerical, so
    "sharp up to \(O(m)\)" is supported.
  * The hole configuration has scale \(m\,e^{0.556}\approx1.75m\) (§3.5).
  * The constructor's table is reproduced exactly by `code_A/lemma_S_lp.py`. The two discretizations agree to within \(0.016m\).

### 4.3 `greencap_check.py` (6 s): Theorems A and B on two-pole Green potentials
* Setup: \(u=-(m_1G(\cdot,a_1)+m_2G(\cdot,a_2))\). Level curves are extracted with contourpy. Green capacity and logarithmic capacity
  come from first-kind boundary integral equations, with the self-panel correction \(h(1-\log\frac h2)\).
* Validation on pseudo-hyperbolic discs: relative errors are \(\le8\cdot10^{-4}\) at \(n=400\) and \(\le2\cdot10^{-4}\) at \(n=1600\).
* Theorem A: \(c\,C(A_{c\delta})/C(A_\delta)\in[1.0000,1.0007]\) in all resolved cases. This is equality up to discretization error,
  as predicted by the audit remark in §3.2.
* Theorem B: the ratio to its lower bound is \(\ge2.34\) in all resolved cases.
* Logarithmic-capacity "ideal" ratio \(\operatorname{cap}A_{c\delta}/(\operatorname{cap}A_\delta)^c\): it is \(0.999\)–\(1.000\) for the symmetric example, and
  \(0.81\)–\(0.99\) in the three asymmetric resolved examples. The minimum, \(0.807\), occurs for poles \(0.8\) and \(0.8i\) of mass \(0.2\)
  each, at \(c=0.2\). So Q-ideal fails already for moderate configurations, consistent with Prop. C. (Sublevel sets are invariant under
  \((u,\delta)\mapsto(\lambda u,\lambda\delta)\), so the mass normalization is irrelevant for Q-ideal.)
* One example (\(m_2=0.3\) at \(0.7\), \(\delta=3\)) is under-resolved: a component of \(A_\delta\) around the second pole is below grid
  resolution, the script prints a warning, and its value 1.25 is discarded. A resolved variant (\(m_2=0.6\), \(\delta=2\)) shows equality
  in Theorem A.

### 4.4 `literal_reading_check.py` (0.4 s): the literal reading is trivially false (supports §5.2)
* The Apollonius-disc description of \(\{h_b\ge\lambda\}\) has 0 mismatches in \(2\cdot10^4\) random tests. The Taylor tail bound
  \(\mathrm{err}_N\le10^{-6}\) is verified explicitly at \(N=2.4\cdot10^5\).
* In the example with \(\mu=0\), \(\delta=1\), \(c=0.5\), \(\varepsilon=0.1\), the explicit upper bounds for
  \(\operatorname{cap}A_{c\delta}/(\operatorname{cap}E)^{c+\varepsilon}\) are:

  | \(\operatorname{cap}E\) | \(9.1\cdot10^{-2}\) | \(9.9\cdot10^{-3}\) | \(1.0\cdot10^{-3}\) | \(1.0\cdot10^{-4}\) |
  |---|---|---|---|---|
  | upper bound for the ratio | 0.70 | 0.31 | 0.13 | 0.05 |

  The ratio tends to 0 like \(\lambda_1^{c+\varepsilon-1}/c\).

## 5. Faithfulness of Q-δ₀, and does Theorem A answer the question?

### 5.1 The source
BNS §6.2 (main.tex 732–757):
> "A minute reflection suggests that there could be a natural generalization of the spreading lemma and comparison lemma for the
> logarithmic potentials of probability measures."

It then states the interval problem: \(u\) subharmonic in \(\mathbb C\) with compactly supported Riesz measure \(\mu\), \(\mu(\mathbb C)\le1\),
\(u\le0\) on \([0,1]\), \(u\le-\delta\) on \(E\); estimate \(|\{u\le-c\delta\}|\) from below. It continues:
> "An 'ideal' lower bound would be \(|E|^c\) … Probably, our polynomial comparison lemma (combined with a suitable atomization of the
> Riesz measure \(\mu\)) yields an 'asymptotic' lower bound \(|E|^{c+\epsilon}\)."

And finally:
> "One can also ask a similar question replacing the unit interval by the unit disk. In this case, probably, one should deal with
> capacity instead of linear measure."

In §2 (main.tex 175–190) BNS call the ideal interval statement "a polynomial version of the Hadamard three circle theorem" and
"too good to be true".

### 5.2 The three interpretive choices in NOTE §2
1. **The class of \(u\): \(u=U_\mu-M\).** The literal wording ("subharmonic in \(\mathbb C\) with compactly supported Riesz measure")
   allows \(u=U_\mu+h\) with \(h\) a non-constant entire harmonic function. Under that reading the disc question is trivially false,
   even with \(\mu=0\).
   * **Construction.** Take \(b=1+t\) and \(h_b(z)=\frac{|b|^2-|z|^2}{|b-z|^2}\), harmonic and positive near \(\overline{\mathbb D}\). Let
     \(u_N=-A\,\mathrm{Re}\,p_N-A\,\mathrm{err}_N\), where \(p_N\) is the Taylor polynomial of \(\frac{b+z}{b-z}\) and \(\mathrm{err}_N\) its uniform
     error on \(\overline{\mathbb D}\). Then \(u_N\) is entire harmonic, \(\mu=0\), and \(-Ah_b-2A\,\mathrm{err}_N\le u_N\le-Ah_b\le0\) on \(\mathbb D\).
   * **Sublevel sets.** \(\{h_b\ge\lambda\}\) is the closed disc with centre \(\frac{\lambda b}{1+\lambda}\) and radius \(\frac{|b|}{1+\lambda}\). So with
     \(\lambda_1=\delta/A\), \(1\ll\lambda_1\ll1/t\) and \(N\) large:
     * \(\operatorname{cap}E\in[\frac{1-\lambda_1t}{1+\lambda_1},\frac{1+t}{1+\lambda_1-2\mathrm{err}_N}]\) for \(E=A_\delta\);
     * \(\operatorname{cap}A_{c\delta}\le\frac{1+t}{1+c\lambda_1-2\mathrm{err}_N}\).
   * **Conclusion.** \(\operatorname{cap}A_{c\delta}/(\operatorname{cap}E)^{c+\varepsilon}\lesssim\lambda_1^{c+\varepsilon-1}/c\to0\), with \(\delta\) fixed and
     \(\operatorname{cap}E\to0\) (§4.4). In the interval version, \(\mu=0\) and Weierstrass approximation give the same collapse.
   * **Why \(\mathcal A\) is the right reading.** The source rules this reading out twice: by "logarithmic potentials of probability
     measures", and by "atomization of \(\mu\)", which turns \(u\) into \(\frac1n\log|P|+\mathrm{const}\) only if \(u-U_\mu\) is constant. So
     \(\mathcal A\) is the faithful reading; NOTE §2 should say why (fix 11). Allowing \(\mu(\mathbb C)\le1\) instead of \(=1\) is harmless.
     Adding the missing mass \(1-m\) at a far point \(R\) and absorbing \((1-m)\log R\) in \(M\) changes \(u\) on \(\overline{\mathbb D}\) by only
     \(O(1/R)\).
2. **Which capacity.** Logarithmic capacity is the default meaning of "capacity" in a statement about logarithmic potentials. It
   replaces an absolute size (Lebesgue measure on \([0,1]\)) by an absolute size. It also preserves the structure of the interval
   problem: in both cases the ideal bound fails by a logarithmic factor, \((\log\frac1{|E|})^{-(1-c)}\) for N146 and
   \((\delta/\log\frac1{\operatorname{cap}E})^{1-c}\) here (Prop. C), and the asymptotic bound is open. The Green-capacity reading is
   assessed in 5.4.
3. **Quantifiers.** "Asymptotic lower bound \((\operatorname{cap}E)^{c+\varepsilon}\)" is formalized as Q-δ₀: \(\delta\ge\delta_0\),
   \(\operatorname{cap}E\le\kappa(c,\varepsilon,\delta_0)\). This mirrors the BNS comparison lemma (\(\delta\ge\delta_0\), smallness depending on
   \((\delta_0,\gamma,t_0)\)), and a threshold in \(\delta\) is forced.
   * The scaling \((u,\delta)\mapsto(\lambda u,\lambda\delta)\), \(\lambda\le1\), preserves \(\mathcal A\), and Prop. C(i) shows that the
     uniform version fails.
   * By the same scaling, Q-δ₀ with a given \(\delta_0\) is equivalent to the statement at the single level \(\delta=\delta_0\): a triple with
     \(\delta>\delta_0\) rescales to level \(\delta_0\) without changing any set.
   * Truncation to \(\mathbb D\) matches the source's \(\{x\in[0,1]:\dots\}\). Taking \(E\subset\mathbb D\) (open disc) is a harmless
     choice; sets on \(\mathbb T\) belong to the circle variant.

**Verdict on faithfulness: Q-δ₀ is a faithful and natural precise reading** of the disc question with logarithmic capacity. Q-ideal,
Q-κ and Q-unif are the natural stronger readings, and all three are false (Prop. C). Q-log is a strengthening proposed by the
project, not the source's question. With Q-δ₀ in place the question is no longer "UNCLEAR" in the catalogue's sense. The only
genuinely ambiguous word is "capacity", and the two readings have different answers, so both should be recorded.

### 5.3 Is the logarithmic-capacity question nontrivial?
Yes.
* Theorem B shows that Green and logarithmic capacity agree up to the factor \(\operatorname{dist}(E,\mathbb T)^{1-c}\).
* Prop. C shows that this factor is really lost for sets near \(\mathbb T\), even under the mass bound.
* The mass bound limits how close to \(\mathbb T\) a dip of mass \(m\) can sit (Remark C1: \(\eta\ge\frac{2m}{1+m}\) for Möbius dips;
  Lemma S: background \(\le m\log\frac em\) at an atom).

Heuristically, then, Q-δ₀ amounts to controlling \(\eta^{1-c}\)-type losses by \((\operatorname{cap}E)^{\varepsilon}\) through the mass bound.
That is what the missing lemma ML of §8 is designed to do, and it parallels the open step of N146.

### 5.4 Does Theorem A answer N147 in its natural disc normalization?
**For the Green-capacity reading:**
* The hypothesis \(u\le0\) on \(\mathbb D\) is exactly the hypothesis of the two-constants theorem, and Green capacity is the
  conformally invariant capacity attached to it.
* BNS themselves describe the ideal statement as a "polynomial version of the Hadamard three circle theorem". Theorem A is precisely
  the three-circle (two-constants) theorem written in Green capacity, and it gives the ideal bound with constant 1, sharp.
* "Capacity" is not specified in the source.

**Against it:**
* Theorem A uses neither the mass bound nor the logarithmic-potential structure, both of which BNS put in the hypotheses. Under this
  reading their question would be a two-line corollary of a classical theorem, contradicting their expectation of only an
  "asymptotic" \(c+\varepsilon\) bound obtained by atomization and the comparison lemma.
* The normalization \(\mu(\mathbb C)\le1\) is not Möbius-invariant: by Lemma C0, \(m\log|\varphi_a|\) costs mass \(m\frac{1+|a|}{1-|a|}\). Such a
  normalization goes with logarithmic capacity, which is not Möbius-invariant either, and not with Green capacity.
* The difficult regime (sets near \(\mathbb T\)) is exactly where the two capacities differ (Theorem B, Prop. C).

**My view.** Theorem A settles the variant V-G completely, and it should be reported as "the Green-capacity analogue of the ideal
bound holds exactly (known in substance)". It does not answer N147 as posed. N147 is best read as Q-δ₀, which remains open.
Theorem A, Theorem B and Prop. C together settle the "ideal bound" part of the question in both readings: true for Green capacity,
false for logarithmic capacity even up to constants, and true up to the factor \(\operatorname{dist}(E,\mathbb T)^{1-c}\) away from \(\mathbb T\).

## 6. Literature

### 6.1 Verdicts per claim

| Claim | Verdict | Evidence |
|---|---|---|
| Theorem A (Green capacity: \(\operatorname{cap}_{\mathbb D}A_{c\delta}\ge(\operatorname{cap}_{\mathbb D}E)^c\); equivalently \(t\mapsto tC_*(A_t)\) nonincreasing) | **KNOWN IN SUBSTANCE** (folklore; sharp statement not found in print) | see below |
| Theorem B (interior / distance form, log capacity) | **PARTLY KNOWN** (routine corollary) | Theorem A plus the classical comparison of Green and logarithmic energies on a compact subdisc (Saff–Totik Ch. II.5; Landkof Ch. II). Explicit form not found; experts would regard it as routine. |
| Corollary B1 and sharpness of \(\eta^{1-c}\) | NEW AS FAR AS WE CAN TELL (routine given Theorem B and Prop. C) | no source found |
| Prop. C (Möbius obstruction: Q-ideal, Q-κ, Q-unif false for log capacity) | **NEW AS FAR AS WE CAN TELL** | No work on the disc question was found (§6.2). The ingredients are classical: Lemma C0 is a Poisson-kernel identity, and pseudo-hyperbolic discs are Euclidean discs. It is the disc analogue of the project's interval family (N146, O2′). |
| Lemma S (one-atom background \(\le m\log\frac em\)) | NEW AS FAR AS WE CAN TELL (modest) | technique (balayage onto \(\mathbb T\) plus Poisson averaging) classical |
| §6: \(\operatorname{cap}L_t\le e^{(M-t)/m}\); equality for atomic \(\mu\) | **KNOWN** (classical) | capacity form of the Cartan/lemniscate estimate via Frostman's theorem; \(\operatorname{cap}\{|P|\le r^n\}=r\) for monic \(P\) of degree \(n\) |
| Q-δ₀ / Q-log | no result found; STILL OPEN as far as we can tell | — |

**Evidence for Theorem A.** Theorem A combines two classical facts.
* (a) The two-constants comparison \(u\le-\delta\,\omega_K\). This is just the definition of the réduite (Nevanlinna's two-constants
  theorem; see e.g. Ransford §4.3 or Garnett–Marshall, *Harmonic Measure*, Ch. I).
* (b) For \(T=\{\omega_K\ge c\}\), \(\min(\omega_K/c,1)\) is the condenser potential of \(T\), so \(C(T)=C(K)/c\). This is the series rule for
  condensers, i.e. additivity of moduli of rings split along a level curve of the capacitary potential.

The pluripotential version of (b) is the scaling \(u^*_{E_t,\Omega}=\max(u^*_{E,\Omega}/t,-1)\) for \(E_t=\{u^*_{E,\Omega}<-t\}\), hence
\(\mathrm{Cap}_\Omega(E_t)=t^{-n}\mathrm{Cap}_\Omega(E)\) for regular \(E\). I did not pin down a first source for this standard identity.

A weaker inequality of the same type is in print: \(t^n\mathrm{Cap}_\Omega(\{\varphi<-s-t\})\le s^n\mathrm{Cap}_\Omega(\{\varphi<-s\})\) for \(\varphi\) in Cegrell's
class \(\mathcal F(\Omega)\). For \(n=1\), \(s=c\delta\), \(t=(1-c)\delta\) it gives \(C(A_{c\delta})\ge\frac{1-c}c\,C(A_\delta)\), weaker than Theorem A's
factor \(\frac1c\). It is due to S. Kołodziej, *The complex Monge–Ampère equation and pluripotential theory*, Mem. Amer. Math. Soc. 178
(2005), no. 840, and is stated as Cor. 2.5 (2.1) in S. Benelkourchi, V. Guedj, A. Zeriahi, "Plurisubharmonic functions with weak
singularities", arXiv:0802.3265 (credited there to Kołodziej; see also Cegrell–Kołodziej–Zeriahi, Math. Z. 250 (2005)).

Theorem A should therefore be presented as a classical-type observation, not as a new theorem.

**Related work on a different problem** (sup-norm bounds from the size of sublevel sets, i.e. Remez-type inequalities; these do not
address spreading of sublevel sets):
* T. Erdélyi, X. Li, E. B. Saff, Remez- and Nikolskii-type inequalities for logarithmic potentials, SIAM J. Math. Anal. 25 (1994);
* Remez-type inequalities in terms of capacity by V. V. Andrievskii (early 2000s);
* A. Brudnyi, "Local inequalities for plurisubharmonic functions", Ann. of Math. 149 (1999);
* the Benelkourchi–Jennane–Zeriahi paper on Pólya's inequalities and plurisubharmonic lemniscates, Ark. Mat. 43 (2005).

The Suita-conjecture literature (e.g. arXiv:1703.09297, arXiv:2111.10973) studies the logarithmic capacity of sublevel sets of a
single Green function, which is again a different question.

### 6.2 Searches done (this audit; exact queries reproducible with a script kept in /tmp, not in the repository)
* **OpenAlex, citing works of BNS II** (W1784963091, "Lower bounds for quasianalytic functions, II"; cited by 4): Remez-type
  inequality for discrete sets (2011); Identity principles for Bernstein quasianalytic functions (2013); a critical topology for
  \(L^p\)-Carleman classes (2018); a 2022 zero-sets paper. None concerns §6.2.
* **OpenAlex, citing works of part I** (W1902737501, Nazarov–Sodin–Volberg; cited by 36, 34 returned): all titles scanned. They
  cover quasianalytic Remez inequalities, observability and uncertainty principles, and Carleman classes. None concerns the
  potential-theoretic question.
* **Semantic Scholar**, citations of DOI 10.7146/math.scand.a-14448 and arXiv:math/0301217: the same works.
* **arXiv API**, 10 queries with total hits:
  * `all:"Bernstein quasianalytic"` (1: BNS II itself)
  * `abs:"spreading lemma"` (5: BNS II plus unrelated combinatorics and kinetic theory)
  * `abs:"Green capacity" AND abs:sublevel` (0)
  * `abs:"logarithmic capacity" AND abs:"sublevel sets"` (2: Suita-type, unrelated)
  * `abs:"two-constant theorem" AND abs:capacity` (0)
  * `abs:Remez AND abs:capacity AND abs:subharmonic` (0)
  * `abs:"logarithmic potentials" AND abs:sublevel` (0)
  * `abs:"relative extremal function" AND abs:sublevel` (0)
  * `au:Borichev AND au:Nazarov AND au:Sodin` (1: BNS II)
  * `abs:"comparison lemma" AND abs:polynomials AND abs:capacity` (0)
* **WebSearch**:
  * Green capacity of sublevel sets of negative subharmonic functions;
  * the two-constants theorem with capacity;
  * capacity scaling of sublevel sets of the relative extremal function;
  * monotonicity of \(t^n\mathrm{Cap}(\{u<-t\})\).

  These found the Kołodziej / Benelkourchi–Guedj–Zeriahi inequality above and a paper on convexity of sublevel sets of extremal
  functions (not relevant).
* Earlier openness check (`catalog/openness/E1_uncertainty.md`, P026-Q1/Q2 blocks): OpenAlex, arXiv and WebSearch, with the same
  conclusion.
* Not accessible: a 2016 survey by A. Brudnyi (the PDF download returned HTML).

## 7. Required fixes (all minor and fully specified)

**Prop. C (§4)**
1. **Prop. C(ii), justification.** Replace "Here \(\log\frac1{\operatorname{cap}E}\ge L\), so …" by: "Since
   \(\log\frac1{\operatorname{cap}E}\le L+\log\frac{(1+m)^2}{4m}\), we get \(4m\le\frac{4\delta}{\log(1/\operatorname{cap}E)}\bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\bigr)\).
   Hence the displayed bound with \(\gamma=c\) gives the explicit inequality of fix 2, and the bracket tends to \(1\) as \(m\to0\) with
   \(\delta\) fixed."
2. **NOTE C3(ii)** (false as stated). Replace the explicit bound by
   \[\operatorname{cap}A_{c\delta}\le\Bigl(\frac{4\delta}{\log(1/\operatorname{cap}E)}\Bigr)^{1-c}\Bigl(1+\frac m\delta\log\frac{(1+m)^2}{4m}\Bigr)^{1-c}
   \frac{(\operatorname{cap}E)^c}{1-e^{-2c\delta/m}},\]
   or add the factor \((1+o(1))\) as \(m\to0\) with \(\delta\) fixed. A counterexample to the current form is \(m=0.01\), \(\delta=0.1\),
   \(c=\frac12\): \(0.1980>0.1738\). More generally the current form fails for every fixed \(\delta\) once \(m\lesssim e^{-2\delta}/4\) (§3.4).
3. **Prop. C(iii) and NOTE §5, second bullet.** Change "the loss is exactly of order \((\delta/\log\frac1{\operatorname{cap}E})^{1-c}\)" to
   "the loss is \(\asymp_{c}m^{1-c}\) for \(L\ge1\), where \(m\ge\delta/\log\frac1{\operatorname{cap}E}\) always. It is of order
   \((\delta/\log\frac1{\operatorname{cap}E})^{1-c}\) exactly when \(L=\delta/m\gtrsim\log\frac1m\), e.g. for \(\delta\) fixed and \(m\to0\)."

**Theorem B (§3)**

4. **Theorem B proof.** Choose the compacts \(K_n\subset T\) increasing (replace \(K_n\) by \(K_1\cup\dots\cup K_n\)), or replace
   "monotone convergence" by "absolute continuity of the integral of the \(\lambda\otimes\lambda\)-integrable kernel
   \(\log\frac1{|z-w|}+\log2\ge0\)".
5. **Remark B2.** Add the scope argument from §3.3. The Möbius set \(\{|\varphi_a|\le\rho\}\) is the Euclidean disc \(\overline D(a',R)\),
   \(R\le\frac12(1-|a'|)\) when \(\rho\le2-\sqrt3\) (e.g. \(e^{-L}\le\frac14\)), and \(\eta'=1-|a'|\in[\eta,\frac{1+\rho^2}{1-\rho^2}\eta]\). So B1
   applies. Prop. C's upper bound (with \(\gamma=c\)), \(\operatorname{ratio}\le(4m)^{1-c}/(1-e^{-2cL})\), together with \(\eta\asymp m\), shows
   that the order \(\eta^{1-c}\) cannot be improved, up to a constant depending on \(c\).

**Reductions and remarks (§§1, 4, 5)**

6. **R1.** Add: "For statements with a smallness hypothesis \(\operatorname{cap}E\le\kappa\) (Q-δ₀), the reduction to \(E=A_\delta\) holds with
   threshold \(\kappa^{1/(c+\varepsilon)}\) for general \(E\)."
7. **Remark C1.** Either tag "the mass bound only forces \(\eta\gtrsim m\)" [heuristic], or add the argument of §3.4. Any \(\mu\) with
   \(U_\mu-M=m\log|\varphi_a|\) on \(\mathbb D\) has \(\mu(\mathbb C)\ge m\frac{1+|a|}{1-|a|}\), so \(\mu(\mathbb C)\le1\) forces \(\eta\ge\frac{2m}{1+m}\).
8. **NOTE C4.** Change "the effective local scale … is therefore \(\ge m/e\)" to "with the local scale defined as
   \(e^{-(U_{\mu'}(a)-M)/m}\), the scale is \(\ge\max(1-|a|^2,m/e)\)", or tag the sentence [heuristic].
9. **Remark S1.** Change "Prop. C (scale \(\approx2m\), with \(\eta\approx2m\))" to "scale \(1-|a|^2\approx4m\), with \(\eta\approx2m\)". Change
   "hole … scale \(\approx\pi m\)" to "scale \(\approx m e^{0.556}\approx1.75m\)".
10. **§7 text and NOTE C6.** Change "\(\approx m\log\frac1m-0.4m\) for every \(m\)" to "\(m\log\frac1m-\theta_mm\) with \(\theta_m\approx0.21,0.35,0.40\) for
    \(m=0.2,0.05,0.01\) (\(\eta=10^{-4}\))". Change "local scale \(\approx1.5m\)" to "\(\approx(1.2\text{–}1.5)m\)".

**NOTE §2 and §0 references**

11. **NOTE §2 (faithfulness record).** Add a sentence explaining why \(\mathcal A\) restricts to \(u=U_\mu-M\): the literal wording
    allows an entire harmonic part, under which the problem is trivially false (§5.2, with \(\mu=0\)), and the source's "logarithmic
    potentials of probability measures" and "atomization of \(\mu\)" fix the class. Also add: "by scaling, Q-δ₀ with threshold
    \(\delta_0\) is equivalent to the statement at the single level \(\delta=\delta_0\)". In C1 add "(variant V-G; known in substance,
    see audit_hostile.md §6)".
12. **F2 reference.** Cite Saff–Totik Ch. II.5 or Landkof Ch. II for \(V_{\mathbb D}(K)=1/C(K)\). The theorem numbers in F0
    (Ransford 5.2.1/5.2.2) were not checked.
13. **F8 / Lemma S.** Add: "at points \(z\in\mathbb T\) the balayage identities follow by continuity, since \(\beta_\zeta\) has a bounded
    density".

**Theorem A (§2), cosmetic**

14. Exclude \(u\equiv-\infty\) explicitly (trivial case). State the equality case as "equality for \(u=m\log|\varphi_a|\) and \(E=A_\delta\)"
    (the blind reconstruction records the same point). In Remark A1, replace "the natural capacity" by "the conformally invariant
    capacity"; this is an interpretation (audit §5.4).

## 8. Recommended status of N147
* **Not solved.** The faithful precise form Q-δ₀ (and the stronger Q-log) remains open. Its missing piece is ML (constructor_A §8)
  plus a stopping-time argument, the disc counterpart of the open step in N146.
* **Recommended catalogue status: STILL OPEN in the precise form Q-δ₀.** This replaces UNCLEAR, now that Q-δ₀ is a faithful reading,
  and matches the way P026-Q1 is listed ("STILL OPEN in its corrected form").
* **Project partial results to record:**
  * Prop. C: refutes Q-ideal, Q-κ and Q-unif for logarithmic capacity. New as far as we can tell.
  * Theorem B / Cor. B1: interior and separated case, with sharp order \(\eta^{1-c}\). Routine.
  * Theorem A: the Green-capacity variant V-G holds exactly. Known in substance.
  * Lemma S: a one-atom background bound. Modest; new as far as we can tell.
* **Calling N147 "PARTIALLY SOLVED"** is defensible only if the catalogue counts the refutation of the ideal bound as a part. It
  must then say explicitly that the asymptotic bound is open.
* **Both halves of the `targets/ROLES.md` standard are now in place for P1–P4.** `AUDIT.md` records a level-1 blind reconstruction
  of P1–P4 (Thm A; Thm B + Cor. B1; Lemma C0 + Prop. C; Lemma S): P2 and P4 VALID, P1 and P3 VALID WITH FIXES. Its P3 fix coincides
  with fix 3 here, and its P1 fix is included in fix 14. This hostile audit is independent of it: I did not read
  `blind_reconstruction.md`. Together they support recording P1–P4 as [proved] once fixes 1–14 are applied. Fix 2 is the essential
  one, because the explicit ledger form of C3(ii) is false. The §6 bound is classical and was not part of the blind statements.
