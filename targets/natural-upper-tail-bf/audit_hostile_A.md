Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md` (natural upper tail, Bargmann–Fock field, N095)

**Audited version:** `targets/natural-upper-tail-bf/constructor_A.md`, md5 `6ee07822840c33c0065d0b92de78137b`, 588 lines (unchanged at the end of the audit). Audit of Monday 21 December 2026, 14:24–14:55 PT.
The auditor had not seen this work before, has not read any `blind_*` file of the target and has not contacted the blind reconstructor. Read besides the report: `targets/ROLES.md`, `targets/NATURAL_SPEED_BRIEF.md`, the N095 sheet, and the cited statements of
[CB] = `targets/nodal-concentration-bf/constructor_B.md` (§§5, 7, 10), [RM] = `targets/rm-upper-tail/constructor_A.md` (§§1, 4, 5), and the face terms of [KU] = `targets/kostlan-upper-tail/constructor_A.md` and [BU] = `targets/bandlimited-upper-tail/constructor_A.md`.

## 0. Verdict

**No fatal error and no gap.** Every line of §§1–12 was re-derived; the constants, the quantifiers and the order in which the constants are chosen are correct. Theorems 1–7 and Corollary 8 are proved. The fixes concern the proposed sheet text (§17), one credit, and wording; none touches a proof.

| statement | verdict | remark |
|---|---|---|
| Theorem 1 ((OBT), $m=2$; upper tail at speed $R^2$) | **VALID** | first part §9.3; second part twice: [CB] Theorem 10.2 and, independently, §11 |
| Theorem 2 (core estimate and joint tails, $m\ge2$) | **VALID** | §§2–9 |
| Theorem 3 (upper tail at speed $R^2$, $m\ge2$) | **VALID** | §11.1–11.5; for $m=2$ the speed of the volume |
| Theorem 4 (one box) | **VALID** | §10 |
| Theorem 5 (levels, spectral densities between two Gaussians) | **VALID** | §12, (M1)–(M7) |
| Theorem 6 (lower bound for every $\varepsilon>0$) | **VALID** | stated for the Bargmann–Fock field at level 0 only; it extends to all fields and levels of Theorem 5 (R2) |
| Theorem 7 (diameter $\ge\delta$, $m\ge3$) | **VALID** | uses [RM] Proposition 4.1, whose hypotheses hold |
| Corollary 8 (two-sided, $m=2$) | **VALID** | hypotheses of sheet item (16) checked |
| §13, item 5 (face terms of the older bulk files) | **TRUE** | no verified statement of the sheet is affected (§6 below) |
| §15 (literature) | **VALID WITH FIX** | F3: Lemma 7.2 is a known inequality of Balkema and Tijdeman |
| §17 (proposed sheet text) | **VALID WITH FIXES** | F1 (a false sentence about item (7)), F2 (an overclaim in the answer box), F4 (measurability) |

**Consequence not stated in the report (R1):** Theorem 2 with $m=2$ and [CB] Proposition E prove *Lemma U* of sheet item (4), i.e. they answer Problem 1.4 of `paper/nodal-concentration-bf` affirmatively.

**Literature:** Theorems 1–3 were not found in print (§7 below): NEW AS FAR AS WE CAN TELL.

## 1. Fixes (exact replacement text)

**Required, all in text that goes to the sheet or in credits.**

- **F1 (§17, sheet item).** The sentence "For $m=2$ this contains the joint exponential tail bound left open in (7)." is **false**: the open hypothesis of (7) concerns *all local extrema with tiny values* in a square, while Theorem 2 counts *peaks* (at most one extremum for each nodal domain). Theorem 2 gives the conclusion of (7) without its hypothesis, which stays open. Replace the sentence by
  > For $m=2$ and the Bargmann–Fock field this bound, together with the joint exponential moments of the zeros on lattice edges used in (5), proves Lemma~U of (4).

  (proof: R1 below). In the changes to "Still open", "(…Lemma U in the form of (OBT))" is correct and may stay.
- **F2 (§17, answer box).** "the count concentrates at the speed $R^2$ in both directions, at every level, and this speed is optimal": the optimality for the upper tail is proved in the report only at level 0 (Theorem 6). Replace by
  > for the Bargmann–Fock field in the plane the count concentrates at the speed $R^2$ in both directions, at every level; for the lower tail this speed is optimal at every level by (11), and for the upper tail at level $0$

  or adopt R2, after which "at every level, and this speed is optimal" is correct for all fields of Theorem 5.
- **F3 (credit; §7, §15 and the sheet credit).** Lemma 7.2 is known. Add after its statement
  > *This is an inequality of Balkema and Tijdeman (Some estimates in the theory of exponential sums, Acta Math. Acad. Sci. Hungar. 24 (1973), 115–133), who have $\frac{(|\tau|/s)^n-1}{|\tau|/s-1}$ in place of $n(|\tau|/s)^{n-1}$; see also Tijdeman, Indag. Math. 33 (1971), 1–7. A proof is included for completeness.*

  and in the credit write "by an inequality of Balkema and Tijdeman \cite{BT73} for exponential polynomials on discs" instead of "by a Turán-type inequality for exponential sums".
- **F4 (measurability in the sheet text).** The numbers $N^*_a$ are not shown to be measurable, and the report uses $\mathbb P^*$. In the sheet state the joint tails for the random variables $N(F-\ell;a+(0,1)^m)$ (measurable by §11.1, and $\le N^*(Q_a)$ by (P2)), or write "outer probability". The draft `code_audit_A/n095_text.tex` does the former.

**Optional.**

- **F5 (§13, item 5).** Add at the end: "*No verified statement is affected: items (10), (12), (14), (22) and (24) of the sheet claim for all components only the speeds $\sqrt n$, $R$, $L$, $\sqrt d$, $T$, and for components of diameter $\ge\delta$ exactly the facet exponent $m/(m-1)$; item (16) has no face terms.*"
- **F6 (Corollary 8).** The condition of (16) can be read off from (16) itself: $\varrho\le C(1+|\xi|)^{-m-1}$, one of the examples listed there.
- **F7 (§11.5).** The letter $\varrho$ (radius in the isoperimetric step) is the spectral density of §12; rename it, e.g. $\mathsf t$.
- **F8 (§15 and the sheet credit).** "(two web searches …; no full literature check)" can be replaced by a reference to §7 below.

**Remarks with proofs (optional strengthenings; the coordinator may ask the blind to confirm them).**

- **R1 (Lemma U holds).** *There are $\theta_0>0$, $C_U$ with $\mathbb E\exp(\theta_0\sum_{i\in I}T_i)\le C_U^{|I|}$ for all finite $I\subset\mathbb Z^2$, where $T_i=N(F;\operatorname{int}U_i)+\#(Z(F)\cap\partial U_i)$, $U_i=i+[0,1]^2$, $F$ the planar Bargmann–Fock field.* Proof. By (P2) $N(F;\operatorname{int}U_i)\le N^*(Q_i)$. With $C,c$ of Theorem 2(ii) for $m=2$ and $\theta=c/2$, expand
  $e^{\theta y}=1+\sum_{\kappa\ge1}(e^{\theta\kappa}-e^{\theta(\kappa-1)})\mathbf 1\{y\ge\kappa\}$, where $e^{\theta\kappa}-e^{\theta(\kappa-1)}\le\theta e^{\theta\kappa}$:
  $$\mathbb E^*\prod_{i\in I}e^{\theta N^*(Q_i)}\le\sum_{B\subset I}\sum_{(\kappa_i)\in\mathbb N^B}\prod_{i\in B}\theta e^{\theta\kappa_i}\,C^{|B|}e^{-c\sum_B\kappa_i}=\Big(1+C\theta\sum_{\kappa\ge1}e^{-c\kappa/2}\Big)^{|I|}.$$
  [CB] Corollary E′ gives $\mathbb E\exp(\frac{\theta_{\rm E}}2\sum_I\#(Z(F)\cap\partial U_i))\le C_{\rm E}^{4|I|}$. Cauchy–Schwarz with $2\theta_0=\min(\theta,\theta_{\rm E}/2)$ finishes the proof (all exponents are $\ge0$). $\square$ With Theorem 1.5 of the paper this is a third proof of the upper tail at speed $R^2$ for $m=2$.
- **R2 (Theorem 6 for all fields and levels of Theorem 5).** *For $F_\varrho,\ell,\nu(\varrho,\ell)$ as in Theorem 5, every $\varepsilon>0$ and $S$: $\mathbb P\{N_S(R;F_\varrho-\ell)>(\nu(\varrho,\ell)+\varepsilon)\operatorname{vol}(RS)\}\ge\frac14e^{-CR^m}$ for $R\ge R_0$.* Proof: that of §11.6 with these changes. By (M1) $F_\varrho=\sqrt{c'}F^{(a)}+F'$ with independent summands. Take $(\kappa/2\pi)^m\ge2(\nu(\varrho,\ell)+\varepsilon)$, $\mathsf A$ with $\mathbb P\{\sup_{P_0}|F_\varrho-\ell|\ge\mathsf A/8\}\le\frac18$, and let $K_a(x)=e^{-|x|^2/(4a)}$ be the covariance of $F^{(a)}$. As $\int\cos(\kappa y_i)K_a(x-y)dy$ is a positive constant times $\cos(\kappa x_i)$,
  there is a bounded $\mathsf w$ with $\sqrt{c'}\int\mathsf w(y)K_a(x-y)dy=\mathsf Au(x)$; $h_R=\int_{RS+B(0,d)}\mathsf w(y)K_a(\cdot-y)dy$ lies in the Cameron–Martin space of $F^{(a)}$ with squared norm $\le C'R^m$, and $|\sqrt{c'}h_R-\mathsf Au|\le\mathsf A/8$ on $RS$ for large $d$. As in §11.6 the field $\sqrt{c'}(F^{(a)}+h_R)+F'-\ell$ has more than $(\nu(\varrho,\ell)+\varepsilon)\operatorname{vol}(RS)$ components in $RS$ with probability $\ge\frac12$; apply the Cameron–Martin formula to $F^{(a)}$ for fixed $F'$, integrate over $F'$, and use Cauchy–Schwarz. $\square$

- **R3 ($\nu(\varrho,\ell)>0$; used in the draft of the sheet text).** By R2 at fixed $R$ the shifted field has with positive probability a component inside a cube $P_n$ of side $\pi/\kappa$; the Cameron–Martin formula for $F^{(a)}$ (fixed $F'$) shows that $F_\varrho-\ell$ has one with positive probability as well; so $\mathsf g(s)>0$ for $s>\pi/\kappa$ and $\nu(\varrho,\ell)\ge s^{-m}\mathsf g(s)>0$ by (M7). $\square$

## 2. Line-by-line notes

**Order of the constants** (checked for circularity; each entry depends only on earlier ones).

| step | constants | depend on |
|---|---|---|
| §§4–6 | $m_\xi,\sigma_\xi$; $A_0$ (absolute); $C_{\rm cov},\gamma,\theta,p,A,a_0$; $b_0$ | $m$ |
| §7 | $C_1$; $C_2=C_2(A_1=2)$; $L$; $C_L=(6L+3)^{2m}$ | $m$ |
| §8 | $\kappa_0=a_0/(64(m+1))$; $C_3$ (from $C_1$); $C_4$; then $C_*$: $\lambda_0\ge1$, $C_0^{1/m}\ge2b_0/a_0$, $\frac{a_0}2\lambda_0C_0^{1/m}\ge16(C_3+1)$, (8.2) | $m$ |
| §9 | $C_0\ge C_*$ with $\varepsilon_0(C_0)\le\eta/(2C_L)$; then $\lambda_0,c_6,M_0,M$ | $m,\eta$ |
| §10 | $C_5$, then $c_7$, then $\kappa_1$ | $m$ |
| §11.5 | $s$ (means and $C_7$ only); $M=s^mM_\eta$, where $M_\eta$ does **not** depend on $s$; $\delta$; $\mu$; $R_0$ | $m,\varepsilon,S$ |
| §11.8 | $\ell_0$; $s$; $n_s,\eta'$; $M_1$; $M$; $\delta'$; $\mu$; $R_0$ | $m,\varepsilon,\delta,S$ |
| §12 | $\mathsf a=2/b$; $A_0(\mathsf a)$; $L(m,a)$; the rest as above | $m,\ell,a,b,c_\varrho,C_\varrho$ |


Notation of the report. "ok" means re-derived.

**§1.** 1.2: $\mathbb ES_0^2=2^m$, (1.1), covariances, (1.2) (from $\frac12|b\mp d|^2\le|b|^2+|d|^2$) ok. 1.3: (H1)–(H4) ok ($|e^{-z\cdot z/2}|^2e^{-2|b|^2}=e^{-|z|^2}$; $\partial_{x_j}k_{x,0}=(z_j-x_j)k_{x,0}$). Lemma 1.1: (R1) $\nabla F=-\varphi_0\nabla T$ on $\{F=0\}$; (R2) $D^2F=-D\,DT$ on $\{\nabla F=0\}$, $\det(I-xx^{\sf T})=1-|x|^2>0$ on $U$; Sard and Fubini ok. 1.5: Milnor's Lemma 1, the Nazarov–Sodin theorem (hypotheses (ρ1)–(ρ3), convex $S\ni0$, convergence in $L^1$) and the isoperimetric inequality are quoted correctly.

**§2.** Lemma 2.1 ok, including: $\Gamma$ is at positive distance from $Z(u)\setminus\Gamma$; exactly one side $A^{\rm in}$ of the tube lies in $D_\Gamma$; uniqueness of $\Omega_\Gamma$; (2.1); injectivity; $u=0$ on $\partial\Omega_\Gamma$. The point to watch, that one nodal domain is not the inner neighbour of two components, is handled by (2.1). (P1)–(P3) ok; the choice of the lexicographically smallest maximum is translation equivariant, which is needed for the use of stationarity.

**§3.** Lemma 3.1: for $|v|<\delta/(2\rho_1+1)$, $\phi_v(y_i)\ge\delta-|v|\rho_1>|v|\rho_1\ge\max_{\partial V_i}\phi_v$; critical points of $\phi_v$ solve $m$ equations of degree $\le D+1$; Sard gives $v$ with all of them nondegenerate; Milnor's bound $(D+1)^m$ ok (also for $D=0$). Lemma 3.2: the sets $V_y$ lie in different components of $\{F\ne0\}$, hence are disjoint; both signs: $2(D+1)^m$ ok. Lemma 3.3 ok.

**§4.** $\xi_0\le e^{m/2}S_0$ and $m_\xi\le(2e)^{m/2}$ ok. Lemma 4.1: a weighted sum of suprema is the supremum of the sums; $|\operatorname{Cov}(X_u,X_{u'})|\le e^{-|\operatorname{Re}z_u-\operatorname{Re}z_{u'}|^2/2}$ because the weights $e^{-2|\operatorname{Im}z|^2}$ beat $e^{|b|^2+|d|^2}$; Schur; $\mathbb E\Upsilon\le T/2$ from $t_u\ge2m_\xi$; the exponent $(T/2)^2/(2\sigma_\xi^2)=T^2/(8\sigma_\xi^2)$ ok. No separation of the cells is used, only that they are distinct. Lemma 4.2 ok.

**§5.** Lemma 5.1. $n\ge4$: $\frac14n^{1/m}\le D+1\le(n/4)^{1/m}$ (uses $4^{1/m}\le2$, i.e. $m\ge2$), $2(D+1)^m\le n/2$, $\rho\le s/2$ from $\lambda\ge1$ and $eA_0\ge64$; $2s^2=(D+1)/2$; $G\ge\frac{D+1}2\log\frac{D+1}{4e\rho^2}-\log4$; with $A_0/(16e)=2^{16}$ the gain $\frac{n^{1/m}}8\cdot16\log2\ge\log4$ absorbs the constant ok. $n\in\{2,3\}$: $|F(y)|\le\frac K2(2\rho)^2=4e^2M_*\rho^2$ and $A_0/(8e^2)>1$ ok. The growth hypothesis is used at distance $\le r+s\le\frac32\mathcal K^{1/(2m)}$, resp. $r+1\le2\mathcal K^{1/(2m)}$, from $c$ ok. The balls $B^\circ(x,\rho)$ may leave $B$; this is harmless because Lemma 3.2 bounds the number of *all* tall peaks in the ball. "At least half" is therefore correct for every subset $Y'$ with $|Y'|\ge r^{2m}$.

**§6.** Lemma 6.1, every inequality checked for its direction.
- Step 1: for $x\in\Delta$, $\operatorname{diam}\Delta<\rho$: $\Delta\subset B^\circ(x,\rho)$, so $\sum_{x\in\Delta}1/\#(Y'\cap B^\circ(x,\rho))\le1$ ok; the exchange of sums uses the symmetry of $|x-y|<\rho_t$; half of $n_t$ points with $\frac18n_t^{1/m}\lambda_t$ give the factor $\frac1{16}$ ok. At $t=0$ all $n_0=\mathcal K$ because $2r<3r$.
- Step 2: $n_t=1+\eta_t(\mathcal K-1)\ge\eta_t\mathcal K$ since $\eta_t\le1$; $\lambda_t\ge\lambda_B-\frac{\gamma t}m+t\log4=\lambda_B+(\log4-\frac14)t$ ok.
- Step 3: $n_t(y)\ge n'$ for the $n'$ points $y\in B^\circ(x,\rho_{t+1})$ (as $2\rho_{t+1}=\rho_t$); $\frac{n'}{\mathcal K}\ge\frac{n'-1}{\mathcal K-1}$ ok; so $g(t+1)\le e^{-\gamma(t+1)}+g(t)^{\frac12(1-\frac1m)}w_{t+1}$ ok.
- Step 4: $p(1-\theta)=1$, $w_t\le2w_{t+1}$ from $\lambda_B+t\ge1$, Young with exponents $1/\theta,1/(1-\theta)$; $A$ exists because $\theta<1$ and depends only on $m$ ok.
- Step 5: $\sum_{t\ge1}\min(1,A(C s/t)^p)\le C(1+s)$ needs $p>1$, i.e. $m\ge2$; $1\le16C_{\rm cov}s$ ok; $\operatorname{avg}\ell_r\le2+\sum_{t\ge1}g(t)$ since the average of $\mathbf 1\{|x-y|<\rho_t\}$ over ordered pairs is $g(t)$ ok.
- $a_0$ does not depend on $A_0$, $r$, $\mathcal K$ (used in (M5)) ok.

Corollary 6.2: $\mathbb E\sum_{\{x,y\}\subset S}\ell_r=\binom k2\operatorname{avg}\ell_r$; $\frac{b_0k^2}2\cdot\frac{\operatorname{avg}G}{a_0\mathcal K^{1/m}}\le\frac k2\operatorname{avg}G$ ok; $k\le\mathcal K$ ok.

**§7.** Lemma 7.1: $h_{b,j}$ and its gradient vanish at $x_a$, $a<b$; the diagonal blocks have determinant 1; hence $\det\operatorname{Cov}\ge\prod\|h_{b,j}\|_H^{-2}$ ok. $1+|z|/d\le(1+3r/d)\max(1,|z|/3r)$ ok. Norm: $\frac{(q+m-1)!}{(m-1)!}$ moments, $(2k+m)!\le(2k)^{2k}(2k+m)^m$ ok. Exponents: $(m+1)$ functions for each $b$, each with $\exp(2\sum_{a<b}\ell_r)$ after the square root, so $2(m+1)\sum_{a<b}\ell_r$; $I_k^{(m+1)k/2}\le C^{k^2}(1+k/r^2)^{(m+1)k^2}$ ok. The lemma holds for all positions and all $r>0$.
Lemma 7.2 ok (Newton–Hermite interpolation, Hermite–Genocchi, $\mu^*(X^l)=P^{(l)}(0)$, Cauchy); known, F3. Lemma 7.3: $p(\tau\zeta)$ is annihilated by $\prod(\frac d{d\tau}-x\cdot\zeta)^2$, order $n=2|S|\le2A_1r^2$, $|x\cdot\zeta|\le2r$; $C_2=C_2(A_1)$ ok. Lemma 7.4: $|z-c_i|^2+|z-c_j|^2=2|z-\cdot|^2+\frac12|c_i-c_j|^2$, integral $(2\pi)^m$, so $2^me^{C_2(r_i^2+r_j^2)-|c_i-c_j|^2/8}$; $L^2\ge16C_2$; at most $(2n+3)^m$ centres in the $n$-th shell; Schur; $\det(I+E)\ge2^{-\sum n_i}$ ok. **$L$ depends only on $m$ and on the bound $|S_i|\le2r_i^2$, not on $C_0$** ok.

**§8.** Lemma 8.1: lower semicontinuity of the number of regular solutions, area formula, $|\det D\Phi|<J$ on $\mathcal O$, joint measurability of $(\omega,x)\mapsto F(x)$, Fatou and Tonelli, and $\mathbb P\{|\Phi(x)|<\epsilon,(F(x_a))\in\mathcal V_x\}\le\mathcal D(x)|\mathsf B_\epsilon||\mathcal V_x|$ ok. No measurability of the selected tuple is needed: only $\{\mathcal N\ge1\}$ is used.
Proposition 8.2. (8.1): the three inequalities ok ($8c_6=a_0\lambda_0/(18C_0^{1/m})$). Step 1: growth radius $w_i=3\mathcal K_i^{1/(2m)}$ is what Lemma 5.1 needs for $|Y_i|=\mathcal K_i$; $\lambda_{B_i}\ge\lambda_0$; $b_0k_i\le a_0\mathcal K_i^{1/m}$; strict inequality in $\mathcal V$ from the extra $\log2$ per point; $J$ ok; volume $(4M)^k2^ke^{-u/2}$ ok; cancellation $\frac{b_0}2=2(m+1)$, with the same $r=r_i$ in the selection and in the density, ok; $2(m+1)\kappa_0=\frac{a_0}{32}$, so the two error terms are $\le\frac1{16}\mathsf Y_i$ each and the exponent is $-\frac38\mathsf Y_i$ ok; $C_3$ does not depend on $C_0$ ok. Step 2: the choice of one cell for each box, grouping by equal cells, $|I_u|\le C\mathcal K_{i(u)}^{1/2}$, (8.2) ok ($\kappa_0$ is fixed before $C_0$, so (8.2) holds for large $C_0$). Step 3 ok.

**§9.** $r_a$ exists; ratio 3 in $\mathcal R$ makes $r_a$ a function of $\mathcal K_a$; selected centres satisfy $|c_a-c_{a'}|\ge L(r_a+r_{a'})$, so $(\mathfrak F)$ holds; (9.1): $Q_a\subset B(c_{a'},(2L+1)r_{a'})$ and maximality of $r_{a'}$ give $C_L=(6L+3)^{2m}$ ok. (9.2) ok; it holds for every subset $\mathcal B$, with no condition on the other cells, which is what the expansion in Lemma 9.1 needs. Lemma 9.1: $\theta\min(\mathcal K,x)\le\frac{c_6}4\min(\mathcal K,x)^{2/m}$; expansion, subadditivity of $\mathbb E^*$ and Markov for $\mathbb P^*$ ok; $\varepsilon_0\to0$ since $\Theta=\frac34c_6C_0^{2/m}=\frac{a_0}{192}\lambda_0C_0^{1/m}\to\infty$ ok, **although $c_6\to0$**. The entropy (positions, loads, radii of the selected boxes) is exactly the factor $(1+\theta\varepsilon_0)^{|\mathcal C|}$. Theorem 2 (i), (ii): $x=\eta|\mathcal C|/C_L$, resp. $\mathsf K'/C_L$; $\varepsilon_0|\mathcal C'|\le\varepsilon_0\mathsf K'$ as $\kappa_a\ge M_0\ge1$; subadditivity of $t^{2/m}$ ok. §9.3: $|A_c|\le(L+2)^2$, disjointness, closed squares as decreasing limits ok.

**§10.** $k\asymp\kappa^{1/m}$; $C_5k^2\log(2+k)\le4mC_5c_7k\kappa^{1/m}\lambda_B$; order $C_5$, $c_7$, $\kappa_1$ ok; the supremum event has probability $C\kappa^{1/2}\exp(-e^{2\kappa^{1/m}}/(8\sigma_\xi^2))$ ok.

**§11.** Lemma 11.1: $\max(|f_t|,|\nabla f_t|)\ge2\mu$, speed $\le\beta/2$, $\dot q=(f-g)(1-\chi(q))$ and uniqueness for $q=0$, openness and closedness of $\varphi(\Gamma)$ in $\Gamma'$ ok; also for $k=1$. Lower semicontinuity, hence measurability of the counts, ok. Lemma 11.2 ok (at most $3^m$ cells). Lemma 11.3: the case distinction ($a_j,b_j\le M$ or not) ok; (1) a face of minimal dimension met by $\Gamma$ contains a whole component of $Z(F|_\sigma)$ in its relative interior, injectively, ok; (2) **at most one** component with peak in the tile surrounds it: for nested $\Gamma'\subset D_\Gamma$ the peak of the outer one lies in $E_{\Gamma'}$, i.e. outside the inner one, by (2.1) ok; the unnested case ok. 11.4: (a) stationarity and (NS); (b) Rice and Theorem 2(ii) in dimensions $2,\dots,m-1$ (no circularity: Theorem 2 is proved in every dimension before §11) ok; (c) ok. 11.5: Markov $\frac18+\frac1{16}$, Chebyshev; $|J_1|\le\delta|J|$; bad tiles cost $\le2M$ each, $4\delta M=\eta s^m$; **the face counts enter only through $\min(b_j,M)$, so they run at the speed of the volume** ok; $M=s^mM_\eta$ and Theorem 2(i) for the $s^m|J|$ unit cells ok; total $(\nu+5\eta)s^m|J|$ ok; order $s,M,\delta,\mu,R_0$ ok.
11.6: $u(p_n)=\frac12$, $u\le-\frac12$ on $\partial P_n$; the constant $(2\pi)^{m/2}e^{-\kappa^2/2}$; $\|h_R\|_H^2\le C'R^m$; at least $\frac34T_R$ components; since $T_R/\operatorname{vol}(RS)\to(\kappa/2\pi)^m\ge2(\nu+\varepsilon)$ and $\kappa$ is free, **the density of the shifted field exceeds $\nu+\varepsilon$ for every $\varepsilon>0$** ok; Cameron–Martin and Cauchy–Schwarz give $\frac14e^{-\|h_R\|^2}$ ok.
11.7: $A\ge\frac12I$ by Gershgorin; $e^{-|x-y|^2/2}(A-\frac12I)_{ij}$ is positive semidefinite by Schur; (11.4) ok. In (1)–(5): covariances get the factor $A_{jj'}$, row sum $\le\frac32$; adding an independent vector does not increase the maximal density; the product over planes; in Step 2 the cells are pairs $(u,j)$ and boxes with the same pair lie in one plane ok; $\varepsilon_0|\mathcal T'|\le x/2$ ok.
11.8: (11.5) ok ($\min(a,b)\le\min(a,M)+(b-M)_+$); $\ell_0\sqrt m<\delta$ makes every component of diameter $\ge\delta$ in the interior of a tile meet a face of the tile; [RM] Proposition 4.1: segments of length $\ell_0\le1$ parallel to the axes, midpoints distinct in $\frac1{2N_0}\mathbb Z^m$, field in the class of [RM] ok; $(2^m+1)(m-1)\eta'n_s\le\eta s^m$ ok; slowest events $k=m-1$: $R^{2m/(m-1)}$, and $\frac{2m}{m-1}\le m$ iff $m\ge3$ ok.

**§12.** (M1) restriction to coordinate planes stays in the class ok. (M2) $(2\alpha-1)!!\le2^\alpha\alpha!$; $|F_\varrho(z)|\le S_0e^{|z|^2/b}$; the variance bound through the spectral representation; $\mathsf a=2/b\ge\frac1{2b}$ ok. (M3) $s^2=\frac{D+1}{2\mathsf a}$ keeps $e^{\mathsf as^2}=e^{(D+1)/2}$; $A_0(\mathsf a)$ large ok. (M4) $\ell_{r'}(x',y')=\ell_r(x,y)$, $A_1=\max(1,4a)$, separation $\ge2L/\sqrt{2a}$ ok. (M5) all constants except $M_0,\lambda_0,c_6$ are fixed before $C_0$ ok. (M6) ok. (M7) superadditivity gives the limit and that it is the supremum; finite by Theorem 2(ii) ok. The isoperimetric step is applied to $\{\phi:\phi-\ell\in\mathcal A\}$ ok.

**Corollary 8.** Item (16) needs $\int|\lambda|^{2+2\alpha}\varrho<\infty$ for some $\alpha>\frac m{m+1}$ (all moments finite), $\varrho$ not carried by a hyperplane, and $\sum_k\sup_{k+[0,1]^m}|h|^2\le C\|h\|^2$ (Lemma 11.2 with (M6), or F6); its $\nu(\ell)=\sup_tt^{-m}\mathbb EN(F-\ell;(-\frac t2,\frac t2)^m)$ is the limit by (M7) and stationarity ok.

## 3. Attempts to break the statements

1. **Averaging lemma** (`code_audit_A/averaging_attack.py`, [numerical]). On ultrametric configurations the minimum of $\operatorname{avg}G$ under (H) can be computed exactly (laminar family of balls). Tested: nested chains with the critical profile $\eta_t\asymp t^{-m/(m+1)}$ up to $10^4$ scales, other profiles, several copies of a chain, Cantor-type sets with contractions from $e^{-0.7}$ to $e^{-1000}$, thousands of random trees, and hill climbing over the profile of a chain. The ratio $\min\operatorname{avg}G/(\mathcal K^{1/m}\max(\lambda_B,\operatorname{avg}\ell_r))$ never fell below $0.107$ ($m=2$) and $0.118$ ($m=3$).
   For $m=1$, outside the hypothesis, the same chains give $\operatorname{avg}\ell_r/\operatorname{avg}G$ growing like $\log T$: the lemma fails there exactly as Step 5 predicts. The analytic reason: a cluster with share $\eta$ has mass $\ge\eta$, so the worst case is a chain with $\eta_t^{1+1/m}t\le s$, for which $\sum\eta_t^2\asymp\sum(s/t)^{2m/(m+1)}$, finite iff $m>1$.
2. **Clustering points** (`code_audit_A/density_checks.py`, [numerical]). Lemma 7.1 for $m=1,2,3$, up to 12 points (32 for $m=2$, $r=\sqrt k$), uniform, collinear, on a circle, clusters of size $10^{-8}$ (also collinear), multi-scale and Cantor-type, and $r$ from $0.05$ to $10\sqrt k$: the constant needed is $C_1<1$ in all samples and does not grow with $k$, i.e. the lemma has room. Lemma 7.2: worst ratio $0.999$ in 1500 examples (so it is sharp for confluent exponents). Lemma 7.4 for three boxes of different radii with clustered nodes: smallest eigenvalue of $I+E$ equal to $1.000$ from $L=3$ on; for $L\le2$ it can be small ($m=1$: $0.03$ at $L=2$), so a separation *proportional to the radii* is really used.
3. **Load threshold against separation.** $L$ must not depend on $C_0$, because $C_L=(6L+3)^{2m}$ enters the choice of $C_0$. It does not: only $k_i\le2r_i^2$ points of a box are used, however large the load is. The one radius that depends on $C_0$ is $w_i$ (growth hypothesis); the balls $B(c_i,w_i)$ may overlap, and Step 2 of Proposition 8.2 allows this. Worst case considered: many small boxes inside the growth ball of a large one, all charged to the same cell; the grouping by equal cells loses a factor $\mathcal K^{3/2}$ against $e^{2\kappa_0\mathcal K^{1/m}}$, which is harmless.
4. **Entropy.** One selected centre costs $\exp(-c_6\mathcal K^{2/m})$ with $\mathcal K\ge C_0m^m$ and $c_6C_0^{2/m}\asymp C_0^{1/m}\log C_0\to\infty$; summed over $\mathcal K$ this beats the $|\mathcal C|$ positions. The factor $\lambda_0$ is not needed for this step ($C_0^{1/m}\to\infty$ suffices), so there is no hidden borderline case.
5. **Cheap overcrowding.** One unit cell contains $\ge\kappa$ components with probability at least $\exp(-C\kappa^{1+1/m}\log\kappa)$ (sketch: force the $\asymp\kappa$ Taylor coefficients of degree $\lesssim\kappa^{1/m}$ to be a small multiple of those of $\prod_iT_D(x_i)+\frac12$, $T_D$ the Chebyshev polynomial, whose $\asymp D^m$ ovals survive perturbations of sup norm $<\frac12$). Theorem 4, with exponent $\kappa^{2/m}\log\kappa$, is compatible with this, since $\frac2m\le1+\frac1m$ with equality only for $m=1$. The excess $\eta R^m$ placed in one cell costs $\kappa^{1+1/m}\gg R^m$, spread over all cells it costs $R^m$ (Theorem 6): no event more likely than $e^{-CR^m}$ was found, so for $m\ge3$ the speed $R^2$ is probably not the truth; for $m=2$ it is.
6. **Nested components around a tile, components crossing several faces, components of $Z(F)$ that touch a face from inside:** covered by Lemma 11.3 (a component that meets no lower-dimensional face contributes a whole component on the face).
7. **Theorem 6 for large $\varepsilon$:** the frequency $\kappa$ is unlimited because the spectral density is positive everywhere; the price is only the constant ($e^{\kappa^2}$).

## 4. Consistency with known results

- Lower bound: Theorem 2(ii) for $m=2$ and constant $\kappa_a=\lambda$ gives $C^{R^2}e^{-c\lambda R^2}$, compatible with $\frac14e^{-C(\lambda)R^2}$ of Theorem 6.
- Sheet item (6) ($N^{\ge\delta}$ at speed $R^2$, $m=2$) follows from Theorem 3; item (3) (an exponential one-box tail is necessary for finite range) is compatible with Theorem 4, $e^{-c\kappa\log\kappa}$ for $m=2$. Items (5) and, for this field, (12) are improved.
- $m=1$ (outside the theorem): the formula would give $\kappa^2\log\kappa$, which is the cost of forcing the first $\asymp\kappa$ Taylor coefficients to be tiny, i.e. the expected order for $\kappa$ zeros in an interval; so the exponent $\frac2m\log$ is what the method (one linear factor for each point) must give.
- Hole estimates concern the lower tail; there is no conflict with critical-point holes (arXiv:2612.12353) or with overcrowding of zeros and of nodal volume (arXiv:2303.14808, IMRN 2023, 6132–6163).
- Rivera–Vanneuville (arXiv:1711.05009, §5) remark that upper concentration needs control of the tail of the local count and that "it is not even known whether this density is $L^2$"; Theorem 4 supplies this for the class of Theorem 5.

## 5. What limits the result

§18 of the report is a discussion; its one proved claim, that (OC$_m$) in joint form for separated cells implies the speed $R^m$, is correct: Lemma H′ of [CB] uses only the joint tail and subadditivity, hence holds for $\mathbb P^*$, and then §11.5 gives $e^{-cR^m}$ because every other event there has that speed. For $N^{\ge\delta}$ the same is needed on faces of dimension $3\le k\le m-1$ only.

## 6. The remark in §13, item 5

**True.** In [RM] §5 the events (E1$_k$), $2\le k\le m-1$, are bounded by $P_{\mathcal G}\exp(-\frac{c_F}8(x/P_{\mathcal G})^{1/k})$ with $x\asymp R^m$, i.e. only at speed $R^{m/k}$; the slowest is $R^{m/(m-1)}$, and $\frac m{m-1}\le\frac32<2$ for $m\ge3$. The same holds in [KU] §12.7 (speed $|J|^{1/k}$, $|J|\asymp n^{m/2}$) and [BU] §13 ($|J|^{1/k}$, $|J|\asymp T^m$). So the sentence in §0 of the brief is false for $m\ge3$, and for $m\ge3$ these files cannot be combined with the core estimate to get the speed (linear scale)$^2$; the report's §11 avoids them.
**No verified statement on the sheet is affected:**
- (12): speed $R$ for $N_S$ (slower than $R^{m/(m-1)}$) and exactly $R^{m/(m-1)}$ for $N_S^{\ge\delta}$; its proof in brief and "Still open" name the facets as the limit.
- (16): a lower tail; no face terms.
- (24): speeds $T$ and $T^{m/(m-1)}$. The sentence in its proof in brief that only the one-cell tails are slower than $e^{-cT^m}$ refers to the blind reconstruction, where the components meeting the cell walls are counted deterministically on $O(T/s)$ great subspheres; it is correct for that proof.
- Kostlan, (10): $\sqrt n$ and $n^{m/(2(m-1))}$; likewise (14) and (22).

## 7. Literature

Searches of 21 December 2026: 41 arXiv queries (nodal components/domains/count with upper tail, concentration, large deviations, overcrowding; critical points with moments, tails, exponential moments; Bargmann–Fock; Kostlan; Kac–Rice; authors McAuley, Priya, Sodin, Muirhead; listings of recent papers on Gaussian fields and critical points up to 18 December 2026); forward citations in OpenAlex of Nazarov–Sodin 2009 (201), 2016 (164), 2020 (14), Beliaev–Muirhead–Rivera (23), Rivera–Vanneuville (34), McAuley 2026 (2), Lakshmi Priya 2026 (5), Beliaev–McAuley–Muirhead 2024 (18), Gass–Stecconi (28), Ancona–Letendre (13), Ancona–Gass–Letendre–Stecconi (11), Diatta–Lerario (21); web searches. Titles and abstracts were filtered for tails, concentration, overcrowding and moments; McAuley v2, Rivera–Vanneuville, Hegde and Gass–Stecconi were searched in full text.
- **Theorems 1, 2, 3: not found in print.** Exponential concentration is known for eigenfunction fields only (Nazarov–Sodin 2009, Rozenshein, Lakshmi Priya); for general fields lower tails (Rivera–Vanneuville, Beliaev–Muirhead–Rivera) and super-polynomial two-sided bounds (McAuley, Corollary 2.5). Moments of all orders of critical point counts are finite (Gass–Stecconi 2024; Ancona–Letendre 2025; arXiv:2501.10226), without a growth rate in the order, hence without an exponential tail. NEW AS FAR AS WE CAN TELL.
- **Theorem 4: not found.** Theorem 6 is a standard shift argument.
- **Lemma 7.2 is known** (F3): $|E|_{\gamma R}\le\frac{\gamma^n-1}{\gamma-1}e^{RM(\gamma+1)}|E|_R$ for solutions $E$ of a linear equation of order $n$ with characteristic roots of modulus $\le M$ is quoted from Balkema–Tijdeman 1973 in M. Waldschmidt's survey talk on Tijdeman's work (2003); Tijdeman 1971 uses inequalities of this kind to count zeros. (The 1973 paper itself was not available; the 1971 paper was seen in excerpts.)

## 8. Code

`code_audit_A/averaging_attack.py` (`.out`): item 1 of §3. `code_audit_A/density_checks.py` (`.out`): item 2 of §3. Evidence only; nothing in the verdict depends on them. `code_audit_A/n095_text.tex`: draft of the sheet text (item, proof in brief, credit, what remains, other places of the sheet that change, bibliography entries checked against Crossref); it compiles with the preamble and the bibliography of the sheet, with no undefined citation.
