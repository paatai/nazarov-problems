Curated by Paata Ivanisvili

# trig-variance-lower — Hostile audit A of `constructor_A.md`

**FINAL** (started 06:40 PST, finished 07:11 PST, Mon Dec 21, 2026).

Audited version: `targets/trig-variance-lower/constructor_A.md`, md5 5527513a37d28c13886757c22370725f, 916 lines (unchanged
during the audit), and `code_A/` (`two_jet.py`, `bumps.py`, `README.md`). Line numbers below refer to this version.

## Reading record

Read: `targets/ROLES.md`; the audited file in full; `code_A/`; the N094 sheet `problems/N094-*/problem.tex`;
`targets/trig-variance/AUDIT.md` and `constructor_A.md` §§5, 7, 8 (F1–F5, Lemmas 7.1–7.4, 8.1–8.6, Corollary 8.7, Remark 8.8);
`targets/kostlan-variance-lower/AUDIT.md`, `audit_hostile_A.md` (Items 1–3) and `constructor_A.md` §§3–7 (Lemmas 3.1, 3.2, 4.1,
4.2, 5.1–5.3, 6.1–6.3, §7); `targets/kostlan-variance-lower/blind_reconstruction_A.md` §§3–4.
Not opened: any `blind_*` file or `code_blind_A/` of `targets/trig-variance-lower/` (including `blind_statements_A.md`), the in-flight
folders listed in the task, STATE.md, PROGRESS.md and the `*_PASS_CANDIDATES.md` notes. No git write commands. Third-party sources
were downloaded to `/tmp` only.

---

## 0. Summary

**Overall: VALID WITH FIXES.** I found no mathematical gap in the chain Theorem C ⇒ Theorem A, nor in Lemma 5.1 ⇒ Corollary B.
Every lemma on the hunt list holds as stated; the one-sided Kac–Rice inequalities, the uniformity in $L$, the $O(\delta^2)$ far-field
bound, the use of the path-genericity lemmas of `kostlan-variance-lower`, the transplant of the two-point lemma of `trig-variance`,
the bump lemma and the topology of Lemma 5.1 are all correct. The required fixes are:

- one wrong justification, of a true statement, in the chart bookkeeping of Lemma 3.8 (F1);
- one false sentence in §6.2 (F2);
- literature corrections, which leave the novelty verdict for Theorem A unchanged (F3, F4);
- a status marker in the proposed sheet text (F5).

**Novelty.** I agree with **NEW AS FAR AS WE CAN TELL** for Theorem A: no lower bound of order $L^m$, or of any power of $L$, for the
variance of the nodal component count of trigonometric ensembles on $\mathbb T^m$, in my searches or in the cited surveys. The
cited sources say what the constructor says they say, with two exceptions (F3, F4).
- The spherical-harmonics case of [NS20] is its §14, not §13.
- [NS20] has a second mechanism (Bogomolny–Schmit loops at saddles), and its §14.3.1 already observes that blinking circles
  cannot occur for Laplace eigenfunctions.
- [BMM22] also covers the random plane wave (oscillating, non-integrable correlations), at non-zero levels.

Independent numerics (`code_audit_A/`, evidence only) confirm the 2-jet constant, the two-point determinants, the bump and Gram
bounds, and give $\operatorname{Var}N/L^2\approx0.13$ (cube) and $\approx0.09$–$0.10$ (ball), with $V-N\in\{0,1\}$ in all 10,100 samples.

---

## 1. Verdicts

| Claim | Verdict | Where (audited file) | Audit item |
|---|---|---|---|
| **Theorem A** ($\operatorname{Var}N(f_L)\ge c_mL^m$, cube and ball, $m\ge2$, $L\ge L_0(m)$) | **VALID** | §4.5, l. 560–570 | 2.11 |
| **A′** (two-sided bounds with sheet item (3)) | **VALID** | l. 563–565, 569 | 2.11 |
| **Corollary B** ($N\le V\le N+1$ a.s.; $\operatorname{Var}V\ge\frac12c_mL^m$) | **VALID** | l. 602–608 | 2.12 |
| **B′** (planner's $\lvert V-N\rvert\le m-1$ true, not sharp; literature) | **VALID** (sources checked) | §5.1, l. 609–614 | 2.12, 4.3 |
| **Theorem C** (one-bump theorem, (H0)–(H5)) | **VALID WITH FIXES** (F1) | §§2–3 | 2.1–2.10 |
| Lemma 1.1 (a) | **VALID** (citation, as accepted in [KVL]) | l. 112–122 | 2.1 |
| Lemma 1.1 (b), (c) | **VALID** (remark R1) | l. 124–143 | 2.1 |
| Extra-variable device | **VALID** | l. 145–148 | 2.1 |
| Lemma 3.1 | **VALID** | l. 208–213 | 2.2 |
| Lemma 3.2 | **VALID** | l. 217–224 | 2.2 |
| Lemma 3.3 | **VALID** | l. 226–235 | 2.2 |
| Lemma 3.4 | **VALID** | l. 243–257 | 2.3 |
| Lemma 3.5 | **VALID** | l. 259–274 | 2.4 |
| Events of §3.3, (3.1), measurability | **VALID** (remark R2) | l. 276–295 | 2.5 |
| Lemma D | **VALID** (uniform in $L$ and in the site) | l. 299–343 | 2.6 |
| Lemma 3.6 | **VALID** | l. 349–373 | 2.7 |
| Lemma 3.7 | **VALID** | l. 375–381 | 2.7 |
| Lemma 3.8 (E1), (E2) | **VALID WITH FIXES** (F1, wording of the chart bookkeeping) | l. 385–428 | 2.8 |
| §3.7, §3.8 (conclusion, order of constants) | **VALID** | l. 430–455 | 2.9 |
| (H0)–(H2) on $\mathbb T^m$ | **VALID** | §4.1 | 2.10 |
| Lemma 4.1 | **VALID** | l. 478–493 | 2.10 |
| Lemma 4.2 | **VALID** | l. 497–513 | 2.10 |
| Lemma 4.3 and the choice of sites ((H5)) | **VALID** (remark R4) | l. 515–556 | 2.10 |
| Lemma 5.1 | **VALID** | l. 576–600 | 2.12 |
| §6.1 ($m=1$) | **CONDITIONAL, correctly tagged**; not used; KNOWN in stronger form [GW11] | l. 620–630 | 2.13 |
| §6.2 (arithmetic random waves) | **VALID WITH FIXES** (F2; credit per F3) | l. 632–646 | 2.13 |
| §7 (literature and novelty) | **VALID WITH FIXES** (F3, F4; remark R7) | l. 670–758 | 4 |
| §8 (proposed sheet text) | **ACCEPTED WITH FIXES** (F3–F5) | l. 762–842 | 7 |

---

## 2. Item-by-item checks

### 2.1 Lemma 1.1 and the extra-variable device (hunt item: one-sided Kac–Rice with semicontinuous marks)

*(a)* is [AW09, Thm 6.2], in the form used and accepted in [KVL] §7. The hypotheses are: $C^2$ paths, non-degenerate one-point
covariance, and a.s. no degenerate zero in the open set $U$. A Borel set $A\subset U$ need not be compact. These are exactly the
hypotheses stated.

*(b), Step 1* (l. 129–135). The zeros in $\bar O$ are a.s. non-degenerate (hypothesis), hence isolated and finitely many ($\bar O\subset U$
compact). For small $\varepsilon$, local inversion gives disjoint neighbourhoods $V_j\subset O$ mapped diffeomorphically onto $B(0,\varepsilon)$, and the
change of variables on $V_j$ gives $\omega_d\varepsilon^d\,g(t_j,DW(t_j),\mathcal Y)+o(\varepsilon^d)$, by continuity of $g$. The integrand is $\ge0$ elsewhere, so the
liminf inequality holds.

Fatou's lemma, Fubini and the regression formula are then applied with $h=\mathbf 1\{|z|<\varepsilon\}$ and $\Psi=|\det|\,g(t,\cdot)\ge0$. These are
correct. The limit of the $z$-average of $\mathcal J_z(t;\cdot)$ is $\mathcal J_0(t;\cdot)=\mathcal I(t;g)$ by continuity in $z$ at fixed $t$. The $t$-integral
then converges by dominated convergence, because $\mathcal J_z(t;|\det|)$ is bounded on $\bar O\times\bar B(0,1)$ (bounded densities and moments).
Continuity in $z$ at fixed $t$ follows by dominated convergence with the explicit majorant $\|g\|_\infty(\|R_t\|+\|\beta_t\|)^d$ for $|z|\le1$. The
justification in the file ("dominated convergence … Gaussian moments locally bounded in $(t,z)$", l. 127–128) is loose about the
"locally uniformly in $t$" part. That part is not needed, and if wanted it follows from Vitali's theorem (moments of order $2d$ are
locally bounded, and $R_t$ is a.s. continuous in $t$). Remark R1.

*(b), Steps 2–3.* Outer approximation $O_k\downarrow A$ with $\mathcal I(\cdot;g)$ bounded on $\bar O_1$: correct. Baire's theorem gives a decreasing
sequence of bounded continuous $g_k\downarrow g$ for bounded upper semicontinuous $g\ge0$ on the metric space $U\times\mathbb R^{d\times d}\times\mathfrak B$.
Monotone convergence inside the Gaussian integral, and dominated convergence in $t$ (majorant $\sup g_1\cdot\mathcal I(t;1)$), then apply.
Correct.

*(c).* $1-g$ is upper semicontinuous with values in $[0,1]$; (a) gives $\mathbb E\Sigma_A(1)=\int_A\mathcal I(t;1)<\infty$, so the subtraction is legitimate,
and $\mathcal I$ is linear in $g$. Correct.

*Uses.* (D1) uses (c) with the mark $\mathbf 1\{\nabla^2F(v)>I\}$, read off the lower-left block of $D\tilde W$ (an open condition, so lower
semicontinuous) on the compact $A_\delta$. (D2) uses (b) with the mark $\mathbf 1\{\sup_{B(0,3)}\|\nabla^3\mathcal Y\|\ge\Lambda\}$. That map is continuous on
the separable Banach space $C^3(\bar B(0,3))$, so the set is closed and the mark upper semicontinuous. Both uses are within the lemma.

*Extra-variable device.* At a zero of $\tilde W(v,s)=(F(v)-s,V(v))$, expanding along the $s$-column gives $|\det D\tilde W|=|\det DV|$. The density
of $\tilde W(v,s)$ at $0$ is that of $(F(v),V(v))$ at $(s,0)$. Correct.

### 2.2 Lemmas 3.1–3.3

- 3.1: $\Gamma_1+\delta^2\mathbf Y\mathbf Y^T=I$ with $\|\delta^2\mathbf Y\mathbf Y^T\|\le\frac12$; (P) follows. Correct (= [KVL] Lemma 3.2).
- 3.2: (H1), (H4) from (P) and $\det(T\Gamma_1T^T)\ge2^{-n}\det(TT^T)$ with $n=2m+2$. (H2) by Cauchy–Schwarz in the $\Gamma_1$-inner product. For (H3), the
  conditional variance is the Schur complement, which is monotone and positively homogeneous; $\Sigma_{f_1}\ge\frac12\Sigma_{f_L}$ by (P). Correct.
- 3.3: law of total variance, the first-order Hoeffding (Efron–Stein) bound for the independent $\zeta_j$ given $X_1=x_1$ (for a.e. $x_1$,
  $N\in L^2$ conditionally by Fubini), $\operatorname{Var}h(\zeta)=\frac12\mathbb E(h(\zeta)-h(\zeta'))^2$. Also $\mathbb E[N(X^{(i)})\mid\mathcal H_i]=h_i(X_1,\zeta'_i)$, because $(\zeta_j)_{j\ne i}$ is
  independent of $\mathcal H_i$ and $(X_1,(\zeta_j)_{j\ne i},\zeta'_i)$ has the law of $(X_1,(\zeta_j)_{j\ne i},\zeta_i)$. Correct.

### 2.3 Lemma 3.4 and the path-genericity lemmas of `kostlan-variance-lower` (hunt item: non-symmetric clause)

Given $\zeta_{all}$, the field $(t,v)\mapsto J^{g_t}_q(v)=J^{f_1}_q(v)+J^{\mu_t}_q(v)$ is Gaussian with $C^\infty$ paths and one-point covariance $\ge\frac12\lambda_1I$, so
its densities are uniformly bounded. That is the hypothesis of [KVL] Lemmas 6.1 and 6.2 (any random field with $C^1$, resp. $C^2$, paths
and densities bounded on $\{|w|\le1\}$, any dimensions; checked at [KVL] l. 307–323). (a) uses Lemma 6.1 with $d=m<d'=m+1$, and (b)
uses Lemma 6.2 with $d=d'=m+1$. The Jacobian at a zero is block-triangular with determinant $\partial_tg\cdot\det\nabla^2g^q$. Correct.

(c): the singular set of times is closed, $N(g_t)$ is constant between singular times by [KVL] Lemma 5.3, and at each $t_k$ the
non-symmetric clause of [KVL] Lemma 5.2 applies with $\varphi_0=g_{t_k}$ and $k=\partial_tg_t$. Since $g_t$ is affine in $t$, $g_{t_k+\kappa}=\varphi_0+\kappa k$ exactly;
by (b), $k\ne0$ and the Hessian is non-degenerate at the $q_k$ points of $C_0(\varphi_0)$. Summing gives $|D_i|\le M_{tot}$. Correct.

*The non-symmetric clause is an audited statement.* The `kostlan-variance-lower` hostile audit A, Item 1 (its l. 82–94), says: "Nothing
in (1)–(4) uses $\mathbb S^m$ beyond compactness; the non-symmetric clause on any closed $M$ is justified". Its fix F2 (l. 48, 337) makes
[KVL] Theorem 3(a) cite this very clause, and `kostlan-variance-lower/AUDIT.md` (l. 44) records F2, with Theorem 3 VALID WITH FIX F2.
Lemma 5.3 is "Correct" there (l. 94), and Lemmas 6.1, 6.2 are correct there (l. 134). So every imported path-genericity statement
has been audited, in the form used here.

### 2.4 Lemma 3.5 (index-0 lemma)

On $E$ (the Morse chart of $g=\varphi_0/k$, where $k>0$), $Z(\varphi_\kappa)\cap E=\psi(\{|y|^2=-\kappa\})$: a sphere (connected, $m\ge2$) for $\kappa<0$, and empty for
$\kappa>0$. For $|\kappa|<\delta_1^2$ the zero set misses $\partial E$, since $g+\kappa>0$ there. On $M\setminus\operatorname{int}E$ there are no singular zeros for small $|\kappa|$,
by compactness. $\mathcal Z'$ is closed in $(M\setminus\operatorname{int}E)\times(-\kappa_0,\kappa_0)$, and the projection to $\kappa$ is a proper submersion (since $\nabla_x\varphi_\kappa\ne0$), so
Ehresmann applies. Then $N(\varphi_\kappa)=N_{out}+\mathbf 1\{\kappa<0\}$, i.e. $N(\varphi_{-\kappa})=N(\varphi_\kappa)+1$. The signs check. Correct.

### 2.5 The events of §3.3, (3.1), measurability (hunt item: measurability)

On $A_\Lambda$ the set $K:=\{v\in\bar B(0,1):\nabla F(v)=0,\ |F(v)|\le\delta\Phi(v),\ \nabla^2F(v)\ge I\}$ is finite by (D3). It is defined by closed conditions on
a continuous field, so it is a random compact set. $T^0=A_\Lambda\cap\{K\ne\emptyset\}$ is an event: it is an intersection over $n$ of countable unions
over a dense set of $v$ of the $1/n$-relaxed conditions. The lexicographic minimum of a non-empty random compact set is a measurable
selection, so $v^*$ and $\tau^*$ are measurable functions of $X_1$. $\sigma$ and $T$ are then $\mathcal H_i$-measurable, and $L_i$ is a function of
$(\zeta_j)_{j\ne i}$, independent of $\mathcal H_i$. The file gives this in one sentence (l. 285–292). Correct, terse: remark R2.

(3.1): since $\tau^*\in[-1,1]$, $\{\zeta_i\in[-3,-2],\zeta'_i\in[2,3]\}\subset\{\sigma=1\}\cap S$, and symmetrically; independence of $(\zeta_i,\zeta'_i)$ from $X_1$ gives
$P(T)\ge c_SP(T^0)$. Correct.

### 2.6 Lemma D (hunt item: uniformity in $L$)

- (D0): the admissible covariances form a closed bounded set $\mathcal S$. Every entry is bounded by $\Lambda_1$ by (H2) and Lemma 3.2 (in the
  basis of matrix units; $2\Lambda_1$ in an orthonormal basis of $\operatorname{Sym}_m$, which is immaterial: remark R3). The conditions
  $\Sigma_{11}\ge\frac12\lambda_1I$ and Schur complement $\ge\frac12\lambda_3|\cdot|^2$ are closed. The conditional law of $\nabla^2F$ given $J=(s,0)$ is Gaussian, with mean and
  covariance continuous on $\mathcal S\times[-1,1]$ and covariance non-degenerate, so it charges the open cone $\{A>I\}$. By the portmanteau
  theorem $h$ is lower semicontinuous, so its minimum $c_H$ over the compact set is positive. Correct.
- (D1): Lemma 1.1(c) as in 2.1; $|\det\nabla^2F|\ge1$ on $\{\nabla^2F>I\}$; the $s$-interval has length $2\delta\Phi(v)\ge\delta$; the density is $\ge p_{\min}$ for
  $|s|\le1$. Correct.
- (D2): conditioning on $J(v)=(s,0)$ splits $F=F_0+s\,a_v$, where $F_0$ has covariance dominated by that of $F$, and the bounds on $\partial^\gamma a_v$
  come from (R) and (H2). Sobolev embedding on the ball needs derivatives of order $3+s_m\le m+4$, which (H2) provides. Chebyshev then gives
  $C/\Lambda^2$. Correct.
- (D3): Taylor on the segment $[v,v']\subset\bar B(0,1)$ with $\|\nabla^3F\|\le\Lambda$ gives $2/\Lambda$-separation of good minima from all other critical
  points, so $Y_\circ\le C_m(1+\Lambda)^m$. Correct.
- Conclusion: $A_\Lambda^c\subset\{\sup\|\nabla^3F\|\ge\Lambda\}$ and $\Lambda\ge2C_D/c_Y$. Correct.

*Uniformity.* $c_H,c_Y,C_D,\Lambda,Y_{\max},c_T$ depend only on $m,\lambda_1,\lambda_3,\Lambda_1,C_\Phi$, which are the same for all $L$ and all sites. No local
limit field is used. The 2-jet constant itself is uniform in $L$ by Lemma 4.1 (2.10). **Verified.**

### 2.7 Lemmas 3.6 and 3.7

- Constants: $\|\Psi_t\|_{C^3}\le\delta(3C_\Phi+\frac14)=\delta\kappa_0$ on $S\cap L_i^c$; $\delta\kappa_0\le1/(32\Lambda)$; $\nabla^2G_t\ge(1-\frac14-\frac1{32})I\ge\frac12I$ on $\bar B(v^*,r)$.
- (3.2) is strong convexity with $\nabla G_t(v^*)=\nabla\Psi_t(v^*)$.
- (a): on the sphere $|v-v^*|=r$ the function exceeds $G_t(v^*)$, because $\delta\kappa_0<r/4$; uniqueness comes from strong monotonicity of $\nabla G_t$.
- (b): the envelope formula gives $c'(t)=\delta(\zeta'_i-\zeta_i)\Phi(v_t)$, with $\Phi(v_t)\ge\frac12$. The bounds $G_t(v^*)-\delta^2\kappa_0^2\le c(t)\le G_t(v^*)$ hold because
  $\min_x(a\cdot x+\frac14|x|^2)=-|a|^2$. Then $c(0)\le-\frac\delta4$ and $c(1)\ge\frac\delta8$, using $\delta\kappa_0^2\le\frac18$.
- (c) is immediate.

Lemma 3.7: $C_0(g_{t^*})=\{x^*\}$, so Lemma 3.5 applies with $k=\sigma\partial_tg_t$ and $k(x^*)>0$; the sign bookkeeping gives $D_i=\sigma$. Correct.

### 2.8 Lemma 3.8 (hunt item: far field and bad events cost $O(\delta^2)$ with a non-integrable kernel)

**(E1).** By the distance fact (l. 389–391, correct: it uses the *lower* bound $|dE_p(v)\eta|\ge\frac12|\eta|$), every far crossing is at distance
$\ge r/2$ from $E_p(v^*)$. So $M_{out}\mathbf 1_T\le\tilde N$, an over-count (any $v\in\mathrm{Crit}_\circ$, not only $v^*$). Lemma 1.1(a) is applied on the open set $U_\alpha$
(distance $>r/4$), with the Borel set $\mathcal A_\alpha$.
- The two-point non-degeneracy (H4) is used for the background at distance $\ge r/4$ (Lemma 3.2). Bounded entries then give the
  smallest eigenvalue $\ge c'(r)$ and the density bound $C(r)$.
- Degenerate zeros are excluded by [KVL] Lemma 6.2, on compact exhaustions of $U_\alpha$ ($d=d'=2m+2$).
- $D\tilde W_\alpha$ is block diagonal, and the determinant factor is $|\det\nabla^2F(v)|\,|\partial_tg_t(x)|\,|\det\nabla^2g_t^{q_\alpha}(w)|$.
- Conditional means are $\le C(r)(1+\|\mu_t\|_{[x]})$ by (R), since the conditioning vector has norm $\le|s|+\|\mu_t\|_{[x]}$.
- The $s$-window gives one factor $\delta$, and $|\partial_tg_t(x)|=\delta|\zeta'_i-\zeta_i||\varphi_i(x)|$ the second.
- The $x$-integral is over all of $M_L$, and is finite because $\int|\varphi_i|\le C_s$. Moments of $\|\mu_t\|_{[x]}$ are uniform in $x$ by (3.3), which
  rests on (H5)(iii).

So $\mathbb E[M_{out}\mathbf 1_T]\le C_1\delta^2$. **The covariance kernel never enters.** The only two-point input is non-degeneracy, uniformly over all
distances $\ge r/4$, including large ones; all localization is carried by the bumps. Lemma 4.2 supplies exactly that uniform
non-degeneracy on the torus (2.10). **Verified.**

**(E2).** Lemma 1.1(a) for $(t,w)\mapsto J^{g_t}_{q_\alpha}(w)$; the Jacobian factor is $|\partial_tg_t|\,|\det\nabla^2g^{q_\alpha}_t|$. The conditional bound is
$C(1+\|\mu_t\|_{[x]})^m$, and $\mathbf 1_{L_i}$ is $\zeta_{all}$-measurable. Cauchy–Schwarz in $P$ inside the integral, with (3.3), gives the bound. Correct.

**Chart bookkeeping (l. 385–387): wrong justification.** "$E_q(B(0,1))$ contains the geodesic ball of radius $\frac12$ about $q$ because
$|dE_q|\le2$". The upper bound $|dE_q|\le2$ gives the opposite inclusion, $E_q(B(0,1))\subset B_{g}(q,2)$. The inclusion needed follows from the
lower bound $|dE_q(v)\eta|\ge\frac12|\eta|$ by the lifting argument of the distance fact: a curve from $q$ of length $<\frac12$ pulls back to a curve
from $0$ of Euclidean length $<1$. The statement is true, so nothing downstream changes; on the torus the charts are isometries. Fix F1.

### 2.9 §3.7 and §3.8

$L_i$ is independent of $\mathcal H_i$, and $T\in\mathcal H_i$. On $T$, $|\mathbb E[D_i\mid\mathcal H_i]-\sigma|\le P(L_i)+Q_i$, using the three cases. On $T\cap L_i^c$, $|D_i|\le M_{tot}=1+M_{out}$
(Lemmas 3.4(c), 3.6), so $|D_i-\sigma|\le3M_{out}$ when $M_{out}\ge1$. By Markov, $P(T\setminus T')\le4C_2\delta P(L_i)^{1/2}+12C_1\delta^2$, and the two conditions give
$P(T')\ge\frac12c_Sc_T\delta$. On $T'$, $|\mathbb E[D_i\mid\mathcal H_i]|\ge\frac12$, hence $\operatorname{Var}N\ge\frac1{16}c_Sc_T\delta J$.

Order of constants: $\Lambda$ (Lemma D), then $r=1/(4\Lambda)$, then $C_1(r)$ and $C_2$, then $\delta_0$, then $\rho_*$ (which needs $c_T,C_2$; $C_s$ does not depend on $\rho$),
then $L_*$. $P(L_i)\le4\varepsilon(\rho)$ by Markov, since $\mathbb E|\zeta|\le1$. No circularity, and nothing depends on $L$ or on the site. Theorem C: correct,
up to the wording fix F1.

### 2.10 §4: verification on $\mathbb T^m$ (hunt items: 2-jet uniformity, transplant of the two-point lemma, bump lemma)

- (H0)–(H2): translations are isometric embeddings of $B(0,4)$ when $8<2\pi L$, i.e. for $L\ge2$; Milnor's bound gives $N\in L^\infty$;
  [TV] F1 gives $\lambda_1=\kappa_*$; spectral calculus gives $\Lambda_1=1$. Correct.
- **Lemma 4.1.** The identity holds because $\nabla F$ is uncorrelated with $F$ and $\nabla^2F$ ($\mu_L$ symmetric), and conditioning on $F$ removes
  $(\int q_A\,d\mu_L)^2$. Numerically the Schur complement equals $\operatorname{Cov}_{\mu_L}(\psi)$ to $5\cdot10^{-16}$ (§3). Each $\gamma_L>0$: $e_a/L$ and
  $(e_a+e_b)/L\in\Lambda_L/L$ for $L\ge2$, for both cutoffs. $\gamma_L\to\gamma_\infty$ uniformly in $A$, by convergence of the 2nd and 4th moments
  ([TV] Lemma 8.2(a)), and $\gamma_\infty>0$ since $\mu_\infty$ has a density on the interior of $\mathcal K$. So $\gamma_\sharp=\inf_{L\ge2}\gamma_L>0$. Correct (not
  effective, as tagged). Numerics: $\min_{2\le L\le128}\gamma_L=0.0903$ (cube), $0.0385$ (ball, at $L=2$).
- **Lemma 4.2.** [TV] Lemma 7.4 at $t=1$ gives $\det\operatorname{Cov}=\kappa_L^{2m}\det\tilde S_L\ge\kappa_*^{2m}\tilde\sigma_1^{m+1}$.
  - $|w|\ge R_0$: [TV] Lemma 8.5, for all $L\ge1$.
  - $r\le|w|\le R_0$: the proof of [TV] Lemma 8.6 uses only compactness of the annulus, uniform convergence on compacts (8.2(a)),
    $\tilde S_\infty>0$ off $0$ (8.2(b)), Weyl's inequality, and 8.1 for the finitely many small $L$. None of these depends on the value
    $\rho_0$, so replacing $\rho_0$ by any $r\in(0,1]$ is legitimate.
  - $\{w\in Q_L:|w|\ge r\}$ is compact and contains no lattice point $2\pi Ln\ne0$.
  - Numerics: the minimum determinant is positive and stable in $L$ at $r=1/16,1/4,1$, decaying like $|w|^{10}$ as $r\to0$ (§3).

  **The transplant is correct.**
- **Lemma 4.3.** (a) $\chi(k/L)\ne0\Rightarrow|k|\le L/4$, so $k\in\Lambda_L$ for both cutoffs, and the sum is over all of $\mathbb Z^m$. Poisson summation for
  $C_c^\infty$ functions holds, and the formula $\hat g(\xi)=L^m\hat\chi(y-L\xi)$ checks out. (b) is polarized (1.1). (c): for $y\in Q_L$ and $n\ne0$, $|y-2\pi Ln|\ge\pi L|n|_\infty$, so
  the aliased terms are $O_N(L^{-N-m})\le O_N((1+|y|)^{-N})$. (d): $\hat\chi(v)\ge\cos(1)\hat\chi(0)$ for $|v|\le4$. The error term in (d) is in fact
  $O_N(L^{-N})$ (remark R4). Correct.
- **Choice of sites.** $n_L\ge6$, $\rho'\in[\rho,2\rho]$, $J\ge(2\rho)^{-m}\operatorname{vol}$. Then:
  - (i)–(iv) with $N=m+1>m$, so all lattice sums converge.
  - In (iii), $|x-c_j|\ge\rho'(|v_j|_\infty-\frac12)$ for the sup-nearest site $c_0$ (correct), and the periodization bound gives $\int_{\mathbf M_L}|\Phi_c|\le\frac{L^m}{S_L}\|\hat\chi\|_1$.
  - In (iv), $|c_i-c_j|\ge8$ makes the distance on $c_i+\bar B(0,3)$ at least $|c_i-c_j|/2$.

  Constants are independent of $L$ and $\rho$. Correct. Numerics with a different (product) cutoff confirm exact Poisson summation, a
  bounded $\|G\|$, decaying tails and $\min\Phi\ge0.98$ (§3).
- **Theorem A, A′.** The hypotheses hold with $\mathcal L=\{L\ge2\}$ and $L(r)=2$. Theorem C gives $c_m=c_*(\pi/\rho_*)^m$ for both cutoffs. A′
  combines this with the verified item (3). Correct.

### 2.11 Theorem A and A′

Covered in 2.10. Both cutoffs are handled by the same constants' existence argument (the bump is literally the same function for
both cutoffs; only $D$ differs). **VALID.**

### 2.12 Lemma 5.1, Corollary B, B′ (hunt item: topology)

- The zero set is a closed two-sided hypersurface (a level set with $\nabla h\ne0$), and collars come from the normalized gradient flow.
- In the dual graph $\Gamma$, the two ends of each edge are distinct domains, by the signs. $\pi:\mathbb T^m\to|\Gamma|$ is continuous and onto, so $\Gamma$ is
  connected and $V-N=\chi(\Gamma)=1-b_1(\Gamma)$.
- Each $\Omega_l\setminus\bigcup\operatorname{int}C_j$ is a deformation retract of $\Omega_l$: push each half-collar $Z_j\times(0,1]$ to $Z_j\times\{1\}$; this is continuous because $\tau=0$
  is not in $\Omega_l$. Hence these sets are connected, and closed edge paths lift to loops that cross collars along fibres.
- $\omega_j=\beta'(\tau)d\tau$ vanishes off $\operatorname{int}C_j$, and $\int_{\text{fibre}}\omega_j=1$, so $\int_{\gamma_c}\sum a_j\omega_j=\langle a,c\rangle$. A cochain annihilating all cycles of a
  graph is a coboundary, so $\dim\operatorname{span}\{u_j\}\ge N-\dim\delta C^0=b_1(\Gamma)$.
- Isotropy: disjoint supports, and $\omega\wedge\omega=0$. In $\Lambda^*(\mathbb R^m)$, an isotropic subspace of degree-1 classes has dimension $\le1$.
- $m=1$: $H^1(\mathbb T^1)$ has dimension 1.
- Examples: $\cos x_1$ gives $N=V=2$. For $\sum\cos x_j-(m-\frac12)$, the critical values are $m-2k-(m-\frac12)\ne0$, and the positive set lies in
  $\{|x_j|<\pi/3\}$, where $h$ is concave, so it is convex; hence $N=1$, $V=2$.

**Correct.** Monte Carlo: $V-N\in\{0,1\}$ in all samples, and both values occur (§3).

Corollary B: $\operatorname{Var}\epsilon\le\frac14$ for $\epsilon\in\{0,1\}$; Minkowski gives $|\sqrt{\operatorname{Var}V}-\sqrt{\operatorname{Var}N}|\le\frac12$. Correct.

B′: $N\le V+m-1$ is [Roz, Proposition 4.5(1)], checked in arXiv:1604.00638v2: "If $f$ has $k$ nodal components and $r$ nodal domains,
then $r-1\le k\le r+d-1$", proved by Mayer–Vietoris in Appendix B.2; the introduction also says "they cannot differ by more than
$d-1$". [BW16, §1.2] (arXiv:1511.04382v3) says, for $\mathbb T^2$, "they may differ by at most 1", without proof. Both quotations are accurate.

### 2.13 §6

- **§6.1** is tagged conditional (the one-dimensional versions of Lemmas 3.4, 3.5 and of §4 are not written out). The sketch is
  consistent: on the circle a crossing at a non-degenerate local minimum changes the count by $2$, and an annulus cutoff
  $\{\frac18\le|\lambda|\le\frac14\}$ still gives $\hat\chi(y)\ge\cos(1)\int\chi>0$ for $|y|\le4$. It is not used anywhere, and [GW11] (abstract checked) proves
  more. No fix.
- **§6.2.** The trace identity $\operatorname{tr}\nabla^2F=-F$ kills (H3), and $T^0=\emptyset$ once $\delta\|\Phi\|_\infty<m$: correct. The (H5) obstructions are correct:
  $|h(p)|\le\|h\|_H$; flat spectral weights give $\|h\|_{L^2}^2=\operatorname{vol}\|h\|_H^2/r_m(n)$; $r_m(n)=o(n^{m/2})$ for $m\ge2$; the Gram rank is $\le r_m(n)$ and the
  trace is $\ge J/4$.

  **False sentence (l. 638–639):** "Non-degenerate local minima of a Laplace eigenfunction sit at negative levels bounded away from
  $0$ (maximum principle)". At a local minimum, $F(v)=-\operatorname{tr}\nabla^2F(v)\le-m\lambda_{\min}(\nabla^2F(v))<0$, which is not bounded away from $0$
  uniformly: a non-degenerate minimum with a small Hessian has value close to $0$. What is true is the quantitative statement, and
  that is all the bullet uses. Fix F2. Also, the absence of blinking ovals for Laplace eigenfunctions is already observed in [NS20]
  §14.3.1 for spherical harmonics, via Faber–Krahn; [NS20] gets its $L^\sigma$ bound there from saddle points (Bogomolny–Schmit loops)
  instead. The constructor's "our observation" (l. 757) must credit this (F3), and the failure of *this* route is not evidence against
  lower bounds for arithmetic random waves (remark R8).
- **§6.3:** remarks, not claimed. No verdict needed.

### 2.14 The constructor's weak points (§9)

1. Lemma 1.1(b), (c): checked (2.1); R1.
2. Lemma D (D0), (D2): $\mathcal S$ contains every admissible background covariance; $h$ is lower semicontinuous; (D2) uses (H2) up to order
   $3+s_m\le m+4$. Checked (2.6).
3. The non-symmetric clause is audited (2.3).
4. Measurability: checked (2.5); R2.
5. (E1): $U_\alpha$, (H4) at $r/4$, Lemma 6.2 on compact exhaustions, Borel non-compact $\mathcal A_\alpha$ allowed by Lemma 1.1(a). Checked (2.8).
6. Chart bookkeeping: the distance fact is right; the covering sentence cites the wrong inequality (F1).
7. Lemma 4.2: checked (2.10).
8. Lemma 5.1: the deformation retract and the lifting are checked (2.12).
9. Non-effective constants: allowed by the no-constant-chasing directive.

---

## 3. Independent numerics (evidence only; `code_audit_A/`, details in its `README.md`)

All runs used `nice -n 10`, one thread, at most two processes.

- `jets.py`, Part 1 builds the 2-jet covariance from the spectral sum, without the moment formula. $\gamma_L$ (cube): $0.175$ at $L=2$,
  decreasing to $0.0903$ at $L=128$. Ball: $0.0385$–$0.0481$ for $2\le L\le128$. The identity of Lemma 4.1 holds to $5\cdot10^{-16}$. This
  agrees with `code_A`.
- `jets.py`, Part 2: the minimum of $\det\operatorname{Cov}(U(0),U(w))$ over $r\le|w|\le3$ is positive and stable in $L$ for $2\le L\le32$:
  - cube: $\approx2\cdot10^{-19}$–$3\cdot10^{-18}$ at $r=\frac1{16}$; $2\cdot10^{-13}$–$3\cdot10^{-12}$ at $r=\frac14$; $2\cdot10^{-7}$–$2\cdot10^{-6}$ at $r=1$;
  - ball: $\approx10^{-20}$, $10^{-14}$ and $10^{-8}$ at the same radii.

  Over $|w|\ge3$ the minimum is $\ge1.7\cdot10^{-3}$ (cube) and $\ge2.4\cdot10^{-4}$ (ball). This is the behaviour Lemma 4.2 asserts.
- `bumps_check.py` uses the product cutoff $\chi=\psi(\lambda_1)\psi(\lambda_2)$ (different from `code_A`). The exact Gram norm is computed by DFT, since $G$
  is circulant.
  - Poisson summation is exact up to quadrature and truncation error ($10^{-13}$ at $L=256$).
  - $\|G\|\approx1100$–$1200$ ($\rho=16$), $280$–$300$ ($\rho=32$), $142$–$144$ ($\rho=64$) for the cube; about $\pi/4$ of these for the ball. Stable in $L$.
  - The $C^3$ tail sum is $12.6\to2.0\to0.32$ as $\rho$ doubles.
  - The site sum is $\le10.5$, and $\int|\Phi_c|\le2620$. Bounded in $L$.
  - $\min_{|v|\le4}\Phi_c(c+v)=0.98$.
- `mc_var.py` counts $N$ and $V$ on $\mathbb T^2$ with one consistent marching-squares rule, so that $V$ and $N$ describe the same curve system.
  The counter was validated on explicit functions.

  | | $L=4$ | 8 | 16 | 32 | 64 |
  |---|---|---|---|---|---|
  | cube, $\operatorname{Var}N/L^2$ | $0.158\pm0.007$ | $0.143\pm0.006$ | $0.135\pm0.006$ | $0.128\pm0.006$ | $0.129\pm0.008$ |
  | ball, $\operatorname{Var}N/L^2$ | $0.090\pm0.004$ | $0.093\pm0.004$ | $0.090\pm0.004$ | $0.095\pm0.004$ | $0.096\pm0.008$ |

  There were 1000 samples per entry (500 for the cube at $L=64$; 300 for the ball at $L=64$, grid $16L$), on grids of $20L$ points per side.
  A second cube run at $L=64$ (300 samples, grid $16L$) gave $0.110\pm0.009$, and a grid check at $L=16$ ($32L$) gave $0.135$. $\mathbb EN/L^2\to0.157$
  (cube) and $0.117$ (ball). $V-N\in\{0,1\}$ in all 10,100 samples, with $V-N=1$ in 58–67% of them, depending on the run.

  This is consistent with Theorem A, Lemma 5.1 and the sheet's numerics line. The cube values decrease slowly from $L=4$ and
  stabilize near $0.13$.
- I also re-ran the constructor's `code_A/two_jet.py` (6 s) and `code_A/bumps.py` (36 s). Both reproduce every number printed in
  `code_A/README.md` (that README abbreviates the last column label of `bumps.py` as `tail`).

---

## 4. Literature check

### 4.1 Sources read (full texts kept in `/tmp` only)

[NS20] arXiv:2006.07730v1; [BMM24] arXiv:2205.09085v2; [BMM25] arXiv:2303.07823v2; [McA26] arXiv:2601.04002v2; [Roz] arXiv:1604.00638v2;
[BW16] arXiv:1511.04382v3. Abstracts only: [NS16] 1507.02017, [GW11] 0809.1848, [BMR20] 1811.08169, [Pri] 2012.10302, [BMM22]
1908.10708, and the 2023–2026 items 2501.07356, 2505.22350, 2512.17076, 2606.15630, 2607.09946, 2403.03033.

### 4.2 Searches (December 21, 2026)

**arXiv API** (abstract field, newest first, 40 results per query; hits since 2022 inspected, since 2018 for the second batch):
1. `abs:variance AND abs:nodal AND abs:components`
2. `abs:variance AND abs:"nodal domains"`
3. `abs:trigonometric AND abs:nodal`
4. `abs:"lower bound" AND abs:variance AND abs:nodal`
5. `abs:fluctuations AND abs:nodal AND abs:components`
6. `abs:"excursion set" AND abs:components AND abs:variance`
7. `abs:"connected components" AND abs:variance AND abs:Gaussian`
8. `abs:"band-limited" AND abs:Gaussian AND abs:components`
9. `abs:torus AND abs:"nodal domains"`
10. `au:Sodin AND abs:nodal`, `au:Nazarov AND abs:nodal`, `au:McAuley`, `au:Muirhead AND abs:Gaussian`, `au:Beliaev AND abs:Gaussian`,
    `au:Wigman AND abs:nodal`, `au:Ingremeau`, `au:Rivera AND abs:nodal`
11. `abs:Kostlan AND abs:variance`, `abs:"Kostlan" AND abs:"nodal"`
12. `abs:"nodal components"`, `abs:"random waves" AND abs:"nodal components"`, `abs:"number of nodal domains" AND abs:variance`,
    `abs:"number of nodal domains" AND abs:fluctuations`
13. `abs:positivity AND abs:variance AND abs:components`, `abs:"component count" AND abs:variance`,
    `abs:"excursion" AND abs:"components" AND abs:"lower bound"`
14. `abs:"Bogomolny-Schmit"`, `abs:"trigonometric polynomials" AND abs:"nodal domains"`,
    `abs:"trigonometric" AND abs:"connected components" AND abs:"zero set"`, `abs:"nodal" AND abs:"variance" AND abs:"torus"`,
    `abs:"random trigonometric" AND abs:"components"`, `abs:"topological" AND abs:"variance" AND abs:"Gaussian fields" AND abs:"lower bound"`

Relevant hits beyond the constructor's list:
- Ingremeau–Rivera 1803.02228: a lower bound for the *mean* (Bogomolny–Schmit constant).
- Cheng–Liu–Shao–Xu 2610.37240: quantitative CLTs for the unbounded excursion component, Euclidean.
- Muirhead–Wigman 2406.09659: the giant component of spherical ensembles.
- Beliaev–Hegde 2606.15630: abstract checked; excursion *volumes*.
- Stecconi–Todino 2607.09946 and 2505.22350: nodal *volume*.
- Gass 2501.07356: local functionals.

None gives a variance lower bound for component counts of trigonometric or band-limited ensembles on a torus or a compact manifold
other than $\mathbb S^2$.

**Web searches** (three queries):
1. Variance of the number of nodal components of random trigonometric polynomials on the torus, lower bound, 2026.
2. "nodal domains"/"nodal components" variance lower bound, Gaussian ensemble, compact manifold, band-limited, 2025–2026.
3. Number of nodal domains versus nodal components on $\mathbb T^d$, at most one.

The hits were [NS20], [Pri], [Roz], [NS16], [BW16], [Wig22], 2607.09946, 2505.22350, 2406.09659 and Bourgain 1105.0018. The engines'
summaries attributed to some of these results they do not contain (e.g. a manifold-wide $L^\sigma$ lower bound). I disregarded the
summaries and checked the primary sources: none has a variance lower bound for trigonometric ensembles.

### 4.3 Findings

*Confirmed.*
- [NS20] abstract and theorem: regular isotropic ensembles on $\mathbb S^2(L)$ only.
- [BMM24] Assumption 1.1 ($f=q*W$, decay $\beta>9d$) and Theorem 1.3 ($\int q>0$), with positivity by level shifts (Remark 1.4).
- [BMM25] §1.2.1 and Question 1.
- [McA26] §1, "Variance asymptotics", and the [BMR20] route.
- [Roz] Proposition 4.5 (v2 numbering) and [BW16] §1.2, both quoted exactly.
- [GW11] (abstract).
- The constructor's search list is reproducible.

*Corrections.*
1. **[NS20] section numbers and mechanism** (l. 681–683, 745–746). §13 is "Tying loose ends together: proof of the theorem"; the
   spherical-harmonics case is **§14** ("The case of spherical harmonics"; §14.1: "we are just working on the projective space
   $\mathbb{RP}^2$"). The proof has **two** sources of fluctuations: Bogomolny–Schmit loops at saddle points near the zero level (§13.5; the
   "random loop ensemble on planar graphs of degree four" of the abstract) and blinking circles at extrema (§13.6). For spherical
   harmonics, §14.3.1 says that "the blinking circles cannot occur" (Faber–Krahn), so only the loops are used. The same "§13" slip is
   already on the sheet (`problem.tex` l. 194, "\cite[\S13]{NS20}").
2. **[BMM22]** (l. 741–742, and §8(e) l. 820–821). [BMM22] (arXiv:1908.10708, abstract) also proves fluctuations of order $R^{3/2}$, i.e.
   variance $\gtrsim R^3$, for the **random plane wave** at certain levels. That field has oscillating, non-integrable correlations.
   [BMM25] §1.2.1 records this ("if $f$ is the RPW then, under the same derivative condition but excluding level $\ell=0$,
   $\operatorname{Var}\ge cR^3$"). So "[BMM24], [BMM22] and [BMM25] concern … integrable (or positively correlated) covariance" is inaccurate for [BMM22].
   "A case for which [BMM25, McA26] record no lower bound" is inaccurate too: the recorded lower bounds for oscillating correlations
   are planar, Euclidean, and exclude the nodal level. The novelty conclusion is unaffected.
3. arXiv:2512.17076 has five authors (Gass, Marinucci, Peccati, Pistolato, Stecconi); §7.2 item 5 lists four (remark R7).

### 4.4 Novelty verdicts

- **Theorem A: NEW AS FAR AS WE CAN TELL** (agree). The only polynomial lower bounds for component counts on compact manifolds are
  $L^\sigma$ on $\mathbb S^2$ [NS20] and those of this project (sheet item (1)(b), Kostlan). The Euclidean results concern one stationary field on
  growing domains, and none treats the nodal level with non-integrable oscillating correlations: [BMM22, BMM24, BMM25, McA26] need
  fast decay or positive correlations, or for the random plane wave exclude level $0$.
- **A′: NEW** together with item (3) (agree).
- **Theorem C: NEW IN THIS FORM AS FAR AS WE CAN TELL; METHOD KNOWN** (agree). The method is the blinking-circle mechanism of
  [NS20, §13.6], the first-order Hoeffding projection over independent bumps of [KVL]/[BR], and resampling as in [BMM24].
- **Lemma 4.3: technique KNOWN** (smoothed spectral projectors, Poisson summation); its use here is new (agree).
- **Lemma 5.1 / Corollary B.** "Differ by at most 1" on $\mathbb T^2$ is KNOWN (remarked in [BW16]); $r-1\le k\le r+d-1$ is KNOWN [Roz]. The sharp form
  $0\le V-N\le1$ on $\mathbb T^m$, $m\ge3$, is probably folklore; I found no statement of it either (agree).
- **§6.1, $m=1$:** KNOWN [GW11] (agree).
- **§6.2:** the absence of blinking ovals for Laplace eigenfunctions is KNOWN in the spherical case ([NS20] §14.3.1, Faber–Krahn). The
  diagnosis via (H3) and (H5) for arithmetic random waves is the constructor's. "Our observation" (l. 757) needs this credit (F3).

---

## 5. Required fixes

- **F1 (Lemma 3.8, chart bookkeeping, l. 386–387).** Replace "because $|dE_q|\le2$" by: "because $|dE_q(v)\eta|\ge\frac12|\eta|$. A curve from $q$
  of length $<\frac12$ pulls back, as long as it stays in $E_q(B(0,4))$, to a curve from $0$ of Euclidean length $<1$, so it stays in
  $E_q(B(0,1))$; this is the argument of the distance fact below". The statement is true and nothing downstream changes.
- **F2 (§6.2, l. 638–639).** Replace "Non-degenerate local minima of a Laplace eigenfunction sit at negative levels bounded away from
  $0$ (maximum principle)" by: "At a local minimum $v$, $F(v)=-\operatorname{tr}\nabla^2F(v)\le-m\lambda_{\min}(\nabla^2F(v))<0$ when the minimum is non-degenerate.
  So minima with $\nabla^2F(v)\ge cI$ lie at level $\le-mc$, and a window of width $\delta<mc$ around $0$ contains none".
- **F3 ([NS20] citations and credit; l. 681–683, 745–746, 757, and the sheet).**
  - The spherical-harmonics case is [NS20] **§14** (§14.1 passes to $\mathbb{RP}^2$), not §13.
  - Describe [NS20]'s mechanism as Bogomolny–Schmit loops at near-zero saddles (§13.5) *and* blinking circles at near-zero extrema
    (§13.6); Theorem C uses the second.
  - In §6.2/§7.3, credit [NS20] §14.3.1 for the observation that blinking circles cannot occur for spherical harmonics (Faber–Krahn).
  - When the sheet is next edited, correct "\cite[\S13]{NS20}" at `problem.tex` l. 194 to "\cite[\S14]{NS20}" (a pre-existing slip,
    not in the audited file).
- **F4 ([BMM22] and the oscillating case; l. 741–742 and §8(e) l. 820–821).** Replace the claims that [BMM22] concerns only integrable or
  positively correlated covariance, and that [BMM25, McA26] record no lower bound in the oscillating case, by: "for oscillating
  long-range correlations the recorded lower bounds ([BMM22] for the random plane wave, quoted in [BMM25, §1.2.1]) are planar,
  Euclidean, and exclude the nodal level".
- **F5 (sheet status).** The header clause (a) and the first line (b) must not present item (4) under the label "verified" before
  `targets/trig-variance-lower/AUDIT.md` exists. Until then, item (4), its header clause and its bullets in "Proof in brief" and
  "Novelty and credit" carry "(claimed, audit pending)". The constructor's §8 preamble says this, but blocks (a)–(e) do not carry the
  marker. The text in §7 below includes it.

## 6. Optional remarks

- **R1 (Lemma 1.1(b), l. 126–128).** Say "for fixed $t$, by dominated convergence with majorant $\|g\|_\infty(\|R_t\|+\|\beta_t\|)^d$, $|z|\le1$; and
  $\mathcal J_z(t;|\det|)$ is bounded on $\bar O\times\bar B(0,1)$". The phrase "locally uniformly in $t$" is not needed; if kept, it is Vitali's theorem.
- **R2 (measurability, l. 285–292).** Add the one-line argument of 2.5: a random compact set, $T^0$ by countable approximation, and the
  lexicographic minimum as a measurable selection.
- **R3 (Lemma D (D0), l. 305–306).** "All entries bounded by $\Lambda_1$" holds in the basis of matrix units; in an orthonormal basis of
  $\operatorname{Sym}_m$ the bound is $2\Lambda_1$. Immaterial.
- **R4 (Lemma 4.3(d), l. 537).** The error is $O_N(L^{-N})$, not merely $O(L^{-1})$; harmless.
- **R5 (§4.4 parenthesis, l. 554–556).** The two-sided "$\asymp$" for $\int|k_L|$ uses the classical *lower* bounds for Lebesgue constants,
  while [TV] §9 proves the upper bounds. Cite a source for the lower bounds (e.g. [Lif], already in the sheet's bibliography), or write
  "$\gtrsim$ (classical)". The remark is not used.
- **R6 (§6.4).** The audit's numbers agree with `code_A`. The cube $\operatorname{Var}N/L^2$ decreases slowly from $L=4$ and stabilizes near $0.13$ (§3).
- **R7 (§7.2 item 5).** List all five authors of arXiv:2512.17076.
- **R8 (§6.2, last sentence).** Add that [NS20] does obtain $L^\sigma$ for spherical harmonics, from saddle points, so the failure of this
  route at (H3) and (H5) is not evidence against volume-order variance for arithmetic random waves.
- **R9 (Theorem C, Remark (2), l. 193).** (H2) is also used for the moment bounds of the conditional Hessians in Lemma 3.8, (R) with
  bounded entries. The remark says "and moment bounds", which covers this; fine as is.
- **R10 (numbering of [Roz]).** "Proposition 4.5" was checked in arXiv v2 (17 Sep 2016, the last arXiv version), while the sheet's
  `\bibitem{Roz}` cites the IMRN version first. Either write "\cite[Proposition~4.5]{Roz} (arXiv v2 numbering)" in block (e), as the
  constructor does in l. 612, or check the published numbering. The [BW16] item proposed in block (h) matches arXiv (title, authors;
  DOI 10.1007/s00023-016-0476-7).

---

## 7. Text I would accept for the N094 sheet

The constructor's §8, blocks (a)–(h), with these changes. "(claimed, audit pending)" stays until
`targets/trig-variance-lower/AUDIT.md` records verification, and is then deleted. The disclosure line of the sheet is unchanged
and not repeated here.

**(a) Header, "Our progress"** (replace the clause on trigonometric polynomials):

```latex
for random trigonometric polynomials on $\mathbb T^m$, $m\ge2$,
$c_mL^m\le\operatorname{Var}N(f_L)\le C_mL^m(1+\log L)^m$ (degree at most $L$ in each variable) and
$c_mL^m\le\operatorname{Var}N(f_L)\le C_mL^{(3m-1)/2}$ (frequencies in the ball $|k|\le L$), and the same lower bounds hold for
nodal domains (lower bounds: claimed, audit pending)
```

**(b) Section "Our progress", first line:** "partial results (the order of the variance for Kostlan's ensemble; upper bounds for
trigonometric ensembles; lower bounds for trigonometric ensembles: claimed, audit pending)". After verification: "partial results
(the order of the variance for Kostlan's ensemble; two-sided bounds for trigonometric ensembles)".

**(c) The new item, after item (3), and the sentence after the list** (as proposed, with the status marker):

```latex
\item[(4)] \emph{Trigonometric ensembles: lower bound} (claimed, audit pending). For both cutoffs,
$\operatorname{Var}N(f_L)\ge c_mL^m$ for every $L\ge L_0(m)$, with constants $c_m>0$ and $L_0(m)$ that are not effective. Hence
$L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^m(1+\log L)^m$ for the cube and
$L^m\lesssim\operatorname{Var}N(f_L)\lesssim L^{(3m-1)/2}$ for the ball. Almost surely the number of nodal domains of $f_L$
on $\mathbb T^m$ is $N(f_L)$ or $N(f_L)+1$, so the same bounds hold for nodal domains.
\end{itemize}
Since $\E N(f_L)\asymp L^m$, (3) and (4) determine the order of $\operatorname{Var}N(f_L)$ for the cube up to a factor
$(\log L)^m$. (The natural guess of the problem statement is stated for short-range ensembles; the trigonometric kernels
decay only like a power of the distance.)
```

**(d) Proof in brief**, new bullet after "On the torus (item (3))": the constructor's block (d), with two changes. First, "The lower
bound (4)" becomes "The lower bound (4) (claimed, audit pending)". Second, "The two-point input is the full-rank statement proved for
(3)" becomes "The two-point input is the non-degeneracy, at every fixed positive distance and uniformly in $L$, proved for (3)". The
rest is accurate as written.

**(e) Novelty and credit**, new bullet after "Item (3)" (corrected per F3, F4):

```latex
\item Item (4) (claimed, audit pending): we found no lower bound of order $L^m$, or of any power of $L$, for the variance of the
number of nodal components of random trigonometric polynomials on $\mathbb T^m$ (searches of Dec.~21, 2026). \cite{NS20} proves
$L^\sigma$ for isotropic ensembles on $\mathbb S^2$ and does not cover $\mathbb T^m$. \cite[Theorem~1.3]{BMM24} proves volume-order
positivity for stationary fields on $\R^d$ with fast decay of correlations, whereas the local limits of the trigonometric
ensembles have non-integrable oscillating correlations; for such correlations the lower bounds recorded in
\cite[\S1.2.1]{BMM25} (the random plane wave) are planar and exclude the nodal level, and \cite{McA26} records none. The
mechanism (ovals that blink at local minima near the zero level, \cite[\S13.6]{NS20}, and a Hoeffding projection over
independent bumps) is combined with the decomposition of (1)(b). New are the one-bump theorem without decay assumptions, the
band-limited bumps on $\mathbb T^m$, and the two-jet non-degeneracy uniform in $L$. The relation $N\le V\le N+1$ on
$\mathbb T^m$ is elementary; for $m=2$ it is remarked in \cite{BW16}, and \cite[Proposition~4.5]{Roz} gives
$V-1\le N\le V+m-1$.
```

**(f) What remains** (replace the third bullet; as proposed):

```latex
\item For trigonometric polynomials: sharpening the upper bounds of (3), i.e.\ removing $(\log L)^m$ (cube) and closing
$L^{(3m-1)/2}$ versus $L^m$ (ball); effective constants in (4).
```

**(g) Audit record** (append, once the file exists): `; item (4): \texttt{targets/trig-variance-lower/AUDIT.md}`.

**(h) Bibliography** (add, as proposed): `\bibitem{BW16} J.~Buckley, I.~Wigman, \emph{On the number of nodal domains of toral
eigenfunctions}, Ann.\ Henri Poincar\'e \textbf{17} (2016); arXiv:1511.04382.`

**(i) Existing sheet text** (F3): in the Kostlan novelty bullet (`problem.tex` l. 194) replace "\cite[\S13]{NS20}" by "\cite[\S14]{NS20}".
Optionally, append to the numerics line (l. 220): "In every sample the number of nodal domains was $N$ or $N+1$."

---

## Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 06:40 Start; reading.
- 06:47 Read the audited file and the dependencies; skeleton saved.
- 06:50 `jets.py` and `bumps_check.py` run; Monte Carlo (`mc_var.py`) validated on explicit functions and launched (two processes).
- 06:55 Monte Carlo done (cube and ball, $L=4$–$64$); arXiv API searches (22 queries) run.
- 06:58 Primary sources checked in `/tmp`: [Roz] Prop. 4.5, [BW16] §1.2, [BMM24] §§1.2–1.3, [BMM25] §1.2.1, [McA26] §1, [NS20] §§13–14.
  Found the §13/§14 slip and the two-mechanism point in [NS20]. Second batch of 10 arXiv queries; three web searches.
- 07:01 Extra cube run at $L=64$; numerics README written; [BMM22] abstract checked (random plane wave at non-zero levels).
- 07:06 Draft of all sections saved.
- 07:09 Re-ran `code_A/two_jet.py` and `code_A/bumps.py`; both reproduce `code_A/README.md`. Corrected the Monte Carlo sample count.
- 07:11 Checked the arXiv history of [Roz] and the DOI of [BW16] (R10); re-checked [TV] Lemmas 8.1, 8.5, 8.6 for the transplant. Final.

---

## Version 2 confirmation

**Verdict: CONFIRMED** (Mon Dec 21, 2026, 07:38 PST, from `TZ=America/Los_Angeles date`).

Checked: `constructor_A.md` version 2 (md5 d32cf67fd414a36f103096f178536889, 1010 lines, commit 1277f3ed) against version 1 (md5
5527513a37d28c13886757c22370725f, 916 lines, commit 407f3971), through all 24 hunks of
`git diff 407f3971 1277f3ed -- targets/trig-variance-lower/constructor_A.md`. Line numbers below refer to version 2. The sources were
re-read from fresh copies in `/tmp`.

**1. Required fixes F1–F4: all applied correctly.**
- **F1** (§3.6, l. 422–426). The covering sentence now uses the lower bound $|dE_q(v)\eta|\ge\frac12|\eta|$ and the lifting of curves of
  length $<\frac12$, as worded in §5 above. Correct.
- **F2** (§6.2, l. 681–684; summary, l. 46–47). The false sentence is replaced by $F(v)=-\operatorname{tr}\nabla^2F(v)\le-m\lambda_{\min}(\nabla^2F(v))<0$ at a
  non-degenerate minimum. So minima with $\nabla^2F\ge cI$ lie at level $\le-mc$, and a window of width $\delta<mc$ contains none. Correct, and
  this is exactly what Lemma D would need.
- **F3** (§6.2, l. 693–697; §7.1, l. 734–740; §7.3, l. 805–806 and 818–821; §8 blocks (e) and (i)). Checked against the source of [NS20]
  (arXiv:2006.07730):
  - §13 is "Tying loose ends together: proof of the theorem". Its §13.5 is "Fluctuations generated by the Bogomolny-Schmit loops"
    and its §13.6 is "Fluctuations generated by blinking circles".
  - §14 is "The case of spherical harmonics", and §14.1 passes to $\mathbb{RP}^2$.
  - §14.3.1 reads: "the blinking circles cannot occur: by the classical Faber-Krahn inequality the area of any nodal domain of a
    spherical harmonic on the sphere $\mathbb S^2(n)$ cannot be less than a positive numerical constant. So we need to treat only the
    Bogomolny-Schmit loops."

  The constructor's paraphrases match this, and the abstract phrase "random loop ensemble on planar graphs of degree four" is quoted
  exactly. No reference to "§13" for the spherical-harmonics case remains, in the file or on the sheet.
- **F4** (§7.3, l. 799–804; §8(e)). Checked against three sources:
  - [BMM25] §1.2.1: for the random plane wave, $\operatorname{Var}\ge cR^3$ at non-zero levels, from [BMM22];
  - [McA26] §1, "Variance asymptotics", which says nothing about oscillating correlations;
  - the arXiv record of [BMM22]: Prob. Math. Phys. 3 (2022) 105–144, and an abstract stating variance of order at least $R^3$ for the
    random plane wave at certain levels.

  The new sentence "for positively correlated long-range covariance, lower bounds from [BMM22] are recorded in [BMM25, §1.2.1] and
  [McA26, §1]" is accurate too. [BMM25] §1.2.1 attributes the bound for regularly varying covariances to [BMM22], and [McA26] §1 cites
  [BMM22] for the lower bound when $K(x)\sim|x|^{-\alpha}$.

**2. Optional remarks: correct where applied.**
- R1 (l. 158–160, 167–168): the majorant $\|g\|_\infty(\|R_t\|+\|\beta_t\|)^d$ for $|z|\le1$, the bound on $\mathcal J_z(t;|\det|)$ over $\bar O\times\bar B(0,1)$, and dominated
  convergence in $t$. Correct.
- R2 (l. 325–329): a random compact set, countable approximation, and the lexicographic minimum. This matches the definition of $T^0$
  (l. 318). Correct.
- R3 (l. 344–345). Correct.
- R4 (l. 577–578): $|v-2\pi Ln|\ge2\pi L|n|_\infty-4\ge\pi L|n|_\infty$ needs $\pi L|n|_\infty\ge4$, which holds for $L\ge2$; the error is then $O_N(L^{-N})$. Correct.
- R5 (l. 595–599): the lower bounds come from the product structure (cube) and from [Lif, Theorem 1.1] (ball), the citation the sheet
  uses for item (3). I could not reach the survey from here; the parenthesis is not used in any proof.
- R6 (l. 718–721): the numbers agree with §3 above.
- R7 (l. 776), R8 (l. 693–697, 818–821) and R10 (l. 757, 815, 905): applied.
- R9 asked for no change.

**3. No substantive change and no new error.** The diff touches only:
- the status line, the list of version 2 changes, and an audit-status note after the ledger;
- the summary sentence (F2);
- the proofs of Lemma 1.1(b) (R1) and Lemma 4.3(d) (R4);
- the measurability sentence (R2), the (D0) parenthesis (R3) and the covering sentence (F1);
- the remark on Lebesgue constants (R5);
- §6.2 (F2, F3, R8), §6.4 (R6), §7 (F3, F4, R7, R10) and §8 (the recorded text);
- a note in §9, two bibliography items ([BMM22], [Lif]) and one log line.

No statement of Theorem A, A′, Corollary B, B′, Theorem C, of the hypotheses (H0)–(H5) or of any lemma changed, and no constant or
order of choices changed. The time 07:16 PT in the status line matches the recording commit d73f10a2. Two items are outside this
audit and were not checked, since I have not read the blind files: the clause on the blind reconstruction in the audit-status note,
and the sentence on the blind route in block (d).

**4. §8 against the sheet: verbatim.** I checked this with a script run from `/tmp`.
- All six LaTeX blocks of §8 ((a), (c), (d), (e), (f), (h)) are exact substrings, line breaks included, of `problem.tex` both as
  recorded at commit d73f10a2 and as it stands now (HEAD 62cd33ff, md5 393856b3d3dbf84c4c8048aac497d649).
- At d73f10a2, the quoted plain-text changes (b), (g), (i) and (j) are also verbatim, up to line breaks.
- On the current sheet, (i), (j) and the item (4) entry of the audit record are unchanged. The later recording of item (5) (commit
  fd7630c6) inserted "and on every real projective manifold" into the progress line (b) and turned the audit record (g) into a list.
  That edit lies outside item (4) and is not a defect of `constructor_A.md`.

Optional, no action needed: §8 could say "as recorded at commit d73f10a2", since the progress line and the format of the audit
record have changed since then.
