Curated by Paata Ivanisvili

# Hostile audit E: the linear lower bound $\operatorname{Var}N(f_n)\ge c\,n$ (Theorems G and G′)

**Object:** `constructor_A5.md`, md5 `e6388307ba8e09618153bb1ac33b9f7d`. Statements: `blind_statements_E.md`, md5 `484be72a334f3aabc6e2bd998b772dba`. The statements of the two files agree.
**Time:** 22 December 2026, 01:51–FINALTIME PT. **Code:** `code_audit_E/` (own code; nothing was taken from `code_A5/`).
**Not read:** `blind_reconstruction_*`, `AUDIT.md`, the other `audit_*` files, the other `blind_statements_*` files.

---

## 1. Verdict

| Claim | Verdict |
|---|---|
| **Theorem G**: $\operatorname{Var}N(f_n)\ge c\,n$ for $n\ge n_0$, also for the number of nodal domains | **VALID** |
| **Theorem G′**: $\operatorname{Var}N(R;F)\ge c\,R$ for $R\ge R_0$ | **VALID** |
| Lemma 3.1 (the field at one and at two points) | VALID |
| Lemma 4.1 (saddles with a loop) | VALID |
| Lemma 5.1 (count along a path; sign rule at a loop) | VALID |
| Lemma 6.1 (Chapman–Robbins), Lemma 6.2 (the operator $G$) | VALID |
| Lemma 7.1 (number of marked saddles, sum of the squared correlations) | VALID |
| Section 8, Steps 1–6 | VALID |
| Sections 2, 12 and 14 (idea, credit, sheet text) | VALID WITH FIXES (Section 4 below; wording and credit only) |
| Novelty of the order $n$ at the nodal level | no competitor found (Section 6) |

I found no gap in the proof. No fix below changes a statement or a step of the proof. Status that may be recorded, if the blind reconstruction agrees: the lower bound of order $n$ is proved; the problem N096 stays open (conjectured order $n^{2+o(1)}$).

---

## 2. The proof, step by step

All inequalities, exponents and quantifiers were recomputed. I list what was checked and the points where an error could hide.

**Section 3.** (a) $(-n)_j(n+1)_j=(-1)^j\prod_{i<j}(\nu^2-i(i+1))$ and $\sin^2\frac\theta2=|x-y|^2/(4\nu^2)$ give the stated series; $\int_{S^2}P_n^2=\frac{4\pi}{2n+1}$ gives $\iint K^2=(4\pi\nu^2)^2/(2n+1)\asymp n^3$; in the plane $\int_{B_R}\int_{B_R}J_0^2\le CR^2\cdot R$. (b) $\mathbb E|\nabla f|^2=-\mathbb Ef\Delta f=1$. (c) The relation is evaluated at $\zeta=\frac\pi2+it$, where $\xi_1=-i\sinh t$, $\xi_2=\cosh t$; the second group of terms carries the factor $e^{r\sinh t}$, and since all coefficients are real, $\lambda_1\sinh t+i\lambda_2\cosh t$ and $\mu_1\sinh t+i\mu_2\cosh t$ cannot cancel. So $\Sigma$ is non-degenerate. The limit of $\det\Sigma$ is $\frac1{16}$. For the sphere the case $1\le\bar d\le\varrho_0$ uses the convergence in (a) and the parity, the case $\bar d\ge\varrho_0$ the bound $|P_n(\cos\theta)|\le(\frac2{\pi n\sin\theta})^{1/2}$. In Section 8 the two-point statement is used only for points at distance $\bar d\ge9$.

**Lemma 4.1.** $\nabla w_0=(\sin y_1,-\sin y_2)$; $w_0=\nabla w_0=0$ exactly on $\mathcal L$; the four corners of the square $\mathcal S$ belong to $\mathcal L$; the moduli of the points of $\mathcal L$ up to $11$ are $4.44,\ 6.28,\ 8.89,\ 9.93$, and none lies in $(10,11]$. The linear independence of the functionals $u(0),\partial_1u(0),\partial_2u(0),u(z)$ $(z\in\mathcal L')$ on the span of the plane waves follows from the different exponential rates $|z|\sin(\zeta_0-\arg z)$; the term at $z=0$ is $\lambda_0+\frac12e^{t-i\zeta_0}(i\lambda_1-\lambda_2)+O(e^{-t})$ and needs that the coefficients are real, which is the case. So $w$ exists. The critical values of $\mathsf u=w_0+\eta w$ near the other points of $\mathcal L'$ are $-\eta+O(\eta^2)$, because $w_0$ has a critical point with the value $0$ there. The order of the constants is $\eta$, $r_0$, $c_3$, $\epsilon_0$. The bound $|v(y_v)-v(0)|\le C_3|\nabla v(0)|^2$ is Taylor's formula at $y_v$. The direction of the loop is right: at a corner $z\ne0$ the critical value is negative, so the two components of $\{\mathsf u>0\}$ near $z$ are separated and the two sides of $\mathcal S$ at $z$ are joined.

**Lemma 5.1.** Jacobians: at an interior event $\pm\partial_tu_t\det\nabla^2u_t$, at a boundary event $\pm\partial_tu_t\,\partial_s^2u_t$. The vector field between events exists and is tangent to $\partial\mathcal D$, because $\partial_su_t\ne0$ at the points of $Z_t\cap\partial\mathcal D$. In case (b), if two components pass through $D_i$, at most one of them can meet $\partial\mathcal D$ or both do; in every case $|j|\le1$. In case (c), $g''=-\partial_s^2u/\partial_\rho u\ne0$; if the arc lies outside $\mathcal D$, only an arc with ends on $\partial\mathcal D$ is created or removed, so $j=0$; if it lies inside, a closed component is cut ($j=-1$), or two ends are joined ($j\in\{0,1\}$). The number of components of $\{F=0\}$ contained in the *open* disc is the number of closed components of $Z_t$ that do not meet the circle, also at the times where the circle is touched from outside. The sign rule: for a critical value $\mathsf c<0$ each arc in $D_i$ bounds one component of $\{u>0\}\cap D_i$, so the loop is closed; for $\mathsf c>0$ the loop is part of the component that contains the other two ends. The statement stays true if other events occur at the same time, since the discs are changed one after the other and the outer part of the loop avoids the other discs; on the sphere the event at the antipodal point is at a distance $\ge9$ from the loop.

**Lemma 6.1.** The covariance operator of $(1+\tau G)f_2$ is $(1+\tau G)(1+\tau G^*)=1+S$. $\|S\|_{op}\le\frac14+\frac1{64}<\frac3{10}$, $\|S\|_{HS}\le(2+\frac18)\tau\|G\|_{HS}$, and $(\frac{17}8)^2=4.52<5$. The second moment of the density of $N(0,1+\sigma)$ with respect to $N(0,1)$ is $(1-\sigma^2)^{-1/2}$, which is $\le e^{\sigma^2}$ for $\sigma^2\le\frac34$. In (P) the space $\mathcal H$ has infinite dimension and $f_2\notin\mathcal H$; this does no harm, since $G$ has finite rank, $Gf_2$ is a finite combination of the functions $k_p$, and $S$ is Hilbert–Schmidt.

**Lemma 6.2.** (a) $\|(\Gamma_P^{-1})^{1/2}\|\le\sqrt2$, $\|P\,\mathrm{ev}\|\le\sqrt{3/2}$, so $\|G\|_{op}\le\sqrt3$ and $\|G\|_{HS}^2\le3\|PDP\|_{HS}^2\le3k$. This holds for every $\Gamma$, also for a singular one. (b) $\mathrm{ev}\,G=\Gamma\Gamma_P^{-1}PDP\,\mathrm{ev}=PDP\,\mathrm{ev}$; $\|G^*k_x\|^2\le\frac32\cdot4|K_x|^2$. (c) $D-PDP=D(1-P)+(1-P)DP$, and the three diagonal sums are at most $\sqrt{k\mathcal E}$, $\operatorname{tr}(1-P)\le\min(k,4\mathcal E)\le2\sqrt{k\mathcal E}$ and $(\operatorname{tr}(1-P))^{1/2}k^{1/2}\le2\sqrt{k\mathcal E}$. (The last one is $\min(k,2\sqrt{k\mathcal E})$.) So the constant $5$ is right.

**Lemma 7.1.** The distance $\ge9$ follows from the uniqueness in Lemma 4.1, on the sphere also for $-q$. The upper bounds use the Kac–Rice formula for critical points with $|f_1|\le2\delta$ and Lemma 3.1(c); the factor for a pair is $\delta^2$. For the lower bound the conditional law of $f_1\circ\exp_x$ given $f_1(x)=s$, $\nabla f_1(x)=0$ is that of $sm_n+g_n$, it converges to that of $g_\infty$ as $n\to\infty$ uniformly in $|s|\le2\delta$, and $\mathsf u$ is in the support of $g_\infty$, because the regression map is continuous and fixes $\mathsf u$ ($\mathsf u(0)=0$, $\nabla\mathsf u(0)=0$). On the event the Hessian determinant is bounded from below. The length of the $s$-interval is $\delta/\alpha$. So $\mathbb Ek\ge2c_4\delta n^2$ with $c_4$ independent of $c_1$. The constants in the upper bounds do not depend on $c_1$ either.

**Step 1.** $I$, $\varsigma_p$, $\theta_p$, $d_p$, $\Gamma$, $P$, $G$ and $\mathcal A$ are functions of $f_1$ alone; $f_2$ is independent of $f_1$. So Lemma 6.1 can be applied for fixed $f_1$. $X=N$ is bounded by $Cn^2$ (Courant; in the plane Faber–Krahn, one nodal domain for each component), so it is square integrable. $K_0$ is chosen from the constants of Lemma 7.1 only.

**Step 2.** The covariance matrix of $(g_t,\nabla g_t)(x)$ is $(\langle(1+t\tau G^*)a_i,(1+t\tau G^*)a_j\rangle)$ with $a_i\in\{k_x,\partial_1k_x,\partial_2k_x\}$; so it is $\operatorname{diag}(1,\frac12,\frac12)+O(\tau)$, uniformly in $x,t,f_1$. Genericity: zeros with vanishing Jacobian are excluded by Azaïs–Wschebor, Proposition 6.5; events with $t\in\{0,1\}$ or (interior events) with $x\in\partial B_R$ by Bulinskaya's lemma, with the dimensions $2<3$, $1<2$ and $2<3$.

**Step 3.** $\varsigma_pU_t\circ\exp_p$ has the distance at most $\epsilon_0+\frac{\epsilon_0}2+C\delta^2$ from $\mathsf u$. $\nabla U_t(p)=\delta\nabla g_t(p)$, because $\nabla f_1(p)=0$; this gives the square in (8.3). An event in $B(p,9)$ is a critical point with the value $0$, so it is the point $p(t)$. The loop is closed exactly if $\varsigma_p\mathsf c_p<0$, i.e. $\beta_p\mathsf c_p>0$. The sum $J_p$ is a telescoping sum, since the zeros of $\mathsf c_p$ are simple. At $-p$ one has $\varsigma_{-p}\mathsf c_{-p}=\varsigma_p\mathsf c_p$, so the sum is the same.

**Step 4.** $\pi_p=\Phi(-\beta_p\theta_pv^{-1/2})$, $H'(1)=\frac12\beta_p\theta_p\varphi(\theta_p)$, and with $v-1=2\tau(d_p+e_p)+\tau^2e_p'$ the first order term is $\tau|\theta_p|\varphi(\theta_p)+\tau\beta_p\theta_p\varphi(\theta_p)e_p$. On $\frac12\le|\theta|\le1$ one has $|\theta|\varphi(\theta)\ge\frac12\varphi(\frac12)>\frac12\varphi(1)$. The replacement of $\mathsf c_p(t)$ by $\delta(g_t(p)-\theta_p)$ costs at most $C\delta\,\mathbb E|\nabla g_t(p)|^2$ in probability. All signs are right; see also the end-to-end test in Section 5.

**Step 5.** At a zero of $Y$ the Jacobian is $\delta\tau(Gf_2)(x)\det\nabla^2U_t(x)$. The density of $Y(t,x)$ at $0$ is $\delta^{-3}$ times the density of $(g_t,\nabla g_t)(x)$ at $z(x)$. Powers of $\delta$: $\mathcal I_1\le Cn^2\delta^{-2}\delta^3$; $\mathcal I_2\le C\delta^{-2}\cdot\delta\cdot\delta^3\iint K^2$, where the factor $\delta$ comes from $|f_1(q)|\le2\delta$ and $\delta^3$ from $|z(x)|=O(1)$; $\tau(\mathcal I_1\mathcal I_2)^{1/2}\le C\tau(\delta n^2)^{1/2}\delta n^{3/2}=C\delta n^{3/2}$. The set $\mathcal D^*$ depends on $f_1$ only, so the conditional Kac–Rice formula may be used on it. The points of $\mathcal D^*$ have the distance $\ge9$ from $I\cup(-I)$. Boundary events: $\delta^{-2}\cdot\delta\tau\cdot\delta^2\cdot R=\tau\delta R=\delta^{1/2}\to0$; here only $\mathbb E_1|(Gf_2)(x)|^2\le3$ is used, so points of $I$ near the circle would do no harm.

**Step 6.** On $\mathcal G^c$ the trivial bound $Cn^2$ is enough, because $\mathbb P_1(\mathcal G^c)\le Cke^{-c/\delta^2}$ and $\delta\le1/n$. The negative terms may be estimated without the factor $\mathbf 1_{\mathcal A}$. The order of the choices ($\mathsf u,\epsilon_0,c_3$; $c_4$; $K_0$; $c_5,C_6$; $c_1$; $n_0$) contains no circle. $\operatorname{Var}N(f)\ge\mathbb E\operatorname{Var}(N(U_0)\,|\,f_1)$, and Jensen's inequality gives $(\mathbb E[Q\mathbf 1_{\mathcal A}])^2\le\mathbb E[Q^2\mathbf 1_{\mathcal A}]$. The number of the domains is $N+1$ on the sphere, because the components are disjoint smooth Jordan curves.

---

## 3. The points of attack named in the task

1. *Where the logarithm was lost before.* In `constructor_A2.md` the values of $f_2$ at all saddles with $|f_1|\le C\delta\sqrt{\log n}$ were fixed, and $\delta$ had to be of the order $1/(n\log n)$. Here no supremum of the field over the whole domain is used. A point with $|f_1|\ge s\delta$ enters Step 5 with the weight $e^{-cs^2}$, which is integrated. The only suprema are those over discs around the marked saddles (the event $\mathcal G_p$); they are compared with a constant, $\delta\|g_t\|\le\frac{\epsilon_0}2$, and not with $\delta$, so no logarithm appears.
2. *Conditioning, Cameron–Martin shifts.* No shift and no conditioning on values of $f_2$ is used. The only conditional laws are those of $(Gf_2)(x)$ and $\nabla^2g_t(x)$ given $(g_t,\nabla g_t)(x)$, and of $g_t(p)$ given $\nabla g_t(p)$. By Step 2 the conditioning vector has a covariance matrix close to $\operatorname{diag}(1,\frac12,\frac12)$.
3. *Uniformity in $n$.* All constants are absolute. Only $n_0$ depends on $c_1$, and $c_1$ is chosen from absolute constants.
4. *Bands, annuli, independence.* There is no decomposition of the field and no independence of far regions. The only information on correlations is $\mathbb E\mathcal E\le C\delta^2n^3$, a first moment.
5. *Lower bound for the influence.* There is one scale, $\delta=c_1/n$. The marked saddles are a positive proportion of the near-critical points (Lemma 7.1), and each contributes at least $c_5\tau$ up to errors whose sum is controlled in the mean. A bound for a single saddle is not claimed and not needed: if $\Gamma$ is far from the identity, single $e_p$ may be of order $1$.
6. *Local configurations.* Lemma 4.1 and the support argument in Lemma 7.1; confirmed numerically (Section 5).
7. *Regularity.* Step 2. The path is generic for almost every $f_1$ and almost surely in $f_2$.
8. *From components to domains.* $N+1$ on the sphere.
9. *The disc.* Components that are cut by the circle are not counted; the count changes at a tangency by at most $1$; the mean number of all tangencies along the path is $O(\delta^{1/2})$.

*A consistency test.* For a sum of $M$ plane waves with generic fixed directions, $\iint_{B_R\times B_R}K^2\asymp R^4/M$, and the argument would give $\delta\asymp M/R^2$ and a variance of at least $cM$. This is not in conflict with the truth, since there the variance is of the order $R^4$. For fields without closed components there are no marked saddles, and nothing is claimed. For $n=1,2$ the variance is $0$; the theorem is for $n\ge n_0$.

---

## 4. Fixes (text and credit; no fix concerns a proof)

- **F1 (Section 12, wrong credit).** "The Chapman–Robbins inequality … for component counts it was used by Beliaev, McAuley and Muirhead" is not correct. Their paper (arXiv:1908.10708, Section 2.3) uses a lemma of Chatterjee (Ann. Probab. 47 (2019), 2140–2171): $\mathbb P(a\le X\le b)\le\frac12(1+\mathbb P(|X-Y|\le b-a)+d_{TV}(X,Y))$. The names Chapman and Robbins do not occur in it. Correct: the *scheme* (compare the count with its value under a second law that is close to the first one, and bound the unwanted changes of the count) is theirs, with the total variation distance; they also suggest to look for other variables to compare (end of Section 2.3).
- **F2 (Section 14, missing credit).** The count of all other changes of the topology is the method of Beliaev, McAuley and Muirhead, Section 4: the number of components of $\{F-\alpha p=0\}$, $\alpha\in[0,1]$, changes by at most one at a "quasi-critical point", i.e. a zero of $(x,\alpha)\mapsto(F-\alpha p,\nabla(F-\alpha p))(x)$, and the number of these points is estimated by the Kac–Rice formula, where the Jacobian is $|p|\,|\det\nabla^2(F-\alpha p)|$ (Theorem 4.2, Proposition 4.3, proof of Lemmas 3.9 and 3.11; also for random $p$). Section 12 mentions this in general words; the sheet text does not mention it. It has to be added there. New compared with that paper: the exact identity with signs in Lemma 5.1, the sign rule at a loop, and a perturbation that depends on $f_1$.
- **F3 (Section 14, wrong reason).** "Since the values $f_2(p)$ are almost uncorrelated on average, the new law is at bounded $\chi^2$-distance from the old one" gives the wrong reason. The bounded distance follows from $\|G\|_{HS}^2\le3k$ for *arbitrary* correlations. The small correlations are needed for two other things: that the variances really change as prescribed ($\sum|e_p|\le5\sqrt{k\mathcal E}$), and that $f_2$ changes little away from the marked saddles (Lemma 6.2(b), Step 5).
- **F4 (Sections 2 and 14, factor 2).** By Lemma 6.2(c) the *variances* change by the relative amount $\pm2\tau$ to first order; the *standard deviations* change by $\pm\tau$. The text says "the variances … by the relative amount $\pm\tau$".
- **F5 (status line and Section 11).** "The lower bound $n^\sigma$ of Nazarov and Sodin holds with $\sigma=1$": add "for the spherical harmonics". Their theorem is for all regular ensembles, which are not treated in `constructor_A5.md`.
- **F6 (Section 10, item 4).** The value $\operatorname{Var}N(f_n)\approx0.12\,n^2$ needs a source: it is the Monte Carlo result of `targets/nodal-variance/constructor_A.md` (tag [numerical]).

---

## 5. Own numerical tests (`code_audit_E/`)

NUMERICS

---

## 6. Literature and novelty

LITERATURE

---

## 7. Accepted wording for the sheets

WORDING

---

## 8. Where this audit is least independent

LEAST

## 9. Protocol

PROTOCOL
