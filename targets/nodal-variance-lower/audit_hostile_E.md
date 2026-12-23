Curated by Paata Ivanisvili

# Hostile audit E: the linear lower bound $\operatorname{Var}N(f_n)\ge c\,n$ (Theorems G and G′)

**Object:** `constructor_A5.md`, md5 `e6388307ba8e09618153bb1ac33b9f7d` (errata were appended later; at 02:40 PT a comparison showed that the text above them is the audited one; the errata 1–7 are F1–F7 of Section 4 and correct). Statements: `blind_statements_E.md`, md5 `484be72a334f3aabc6e2bd998b772dba`. The statements of the two files agree.
**Time:** 22 December 2026, 01:51–02:42 PT. **Code:** `code_audit_E/` (own code; nothing was taken from `code_A5/`).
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

**Section 3.** (a) $(-n)_j(n+1)_j=(-1)^j\prod_{i<j}(\nu^2-i(i+1))$ and $\sin^2\frac\theta2=|x-y|^2/(4\nu^2)$ give the stated series; $\int_{S^2}P_n^2=\frac{4\pi}{2n+1}$ gives $\iint K^2=(4\pi\nu^2)^2/(2n+1)\asymp n^3$; in the plane $\int_{B_R}\int_{B_R}J_0^2\le CR^2\cdot R$. (b) $\mathbb E|\nabla f|^2=-\mathbb Ef\Delta f=1$. (c) The relation is evaluated at $\zeta=\frac\pi2+it$, where $\xi_1=-i\sinh t$, $\xi_2=\cosh t$; the second group of terms carries the factor $e^{r\sinh t}$, and since all coefficients are real, $\lambda_1\sinh t+i\lambda_2\cosh t$ and $\mu_1\sinh t+i\mu_2\cosh t$ cannot cancel. So $\Sigma$ is non-degenerate. The limit of $\det\Sigma$ is $\frac1{16}$. For the sphere the case $1\le\bar d\le\varrho_0$ uses the convergence in (a) and the parity, the case $\bar d\ge\varrho_0$ the bound $|P_n(\cos\theta)|\le(\frac2{\pi n\sin\theta})^{1/2}$. The two-point statement is needed only at distances $\bar d\ge9$ (two points of $I$; $q\in I$ and $x\in\mathcal D^*$).

**Lemma 4.1.** $\nabla w_0=(\sin y_1,-\sin y_2)$; $w_0=\nabla w_0=0$ exactly on $\mathcal L$; the four corners of the square $\mathcal S$ belong to $\mathcal L$; the moduli of the points of $\mathcal L$ up to $11$ are $4.44,\ 6.28,\ 8.89,\ 9.93$, and none lies in $(10,11]$. The linear independence of the functionals $u(0),\partial_1u(0),\partial_2u(0),u(z)$ $(z\in\mathcal L')$ on the span of the plane waves follows from the different exponential rates $|z|\sin(\zeta_0-\arg z)$; the term at $z=0$ is $\lambda_0+\frac12e^{t-i\zeta_0}(i\lambda_1-\lambda_2)+O(e^{-t})$ and needs that the coefficients are real, which is the case. So $w$ exists. The critical values of $\mathsf u=w_0+\eta w$ near the other points of $\mathcal L'$ are $-\eta+O(\eta^2)$, because $w_0$ has a critical point with the value $0$ there. The order of the constants is $\eta$, $r_0$, $c_3$, $\epsilon_0$. The bound $|v(y_v)-v(0)|\le C_3|\nabla v(0)|^2$ is Taylor's formula at $y_v$. The direction of the loop is right: at a corner $z\ne0$ the critical value is negative, so the two components of $\{\mathsf u>0\}$ near $z$ are separated and the two sides of $\mathcal S$ at $z$ are joined.

**Lemma 5.1.** Jacobians: at an interior event $\pm\partial_tu_t\det\nabla^2u_t$, at a boundary event $\pm\partial_tu_t\,\partial_s^2u_t$. The vector field between events exists and is tangent to $\partial\mathcal D$, because $\partial_su_t\ne0$ at the points of $Z_t\cap\partial\mathcal D$. Case (b): outside $D_i$ the four ends are joined in pairs by two arcs (then the components through $D_i$ are closed, one or two before and after), or two ends are joined and the other two lead to $\partial\mathcal D$ (then there is at most one closed component before and after), or all four lead to $\partial\mathcal D$ (then there is none); so $|j|\le1$. Case (a) does not occur for the fields considered here: $\Delta u=-u$ gives $\operatorname{tr}\nabla^2u=0$ at a zero of $u$. In case (c), $g''=-\partial_s^2u/\partial_\rho u\ne0$; if the arc lies outside $\mathcal D$, only an arc with ends on $\partial\mathcal D$ is created or removed, so $j=0$; if it lies inside, a closed component is cut ($j=-1$), or two ends are joined ($j\in\{0,1\}$). If there is no event at the time $t$, the components of $\{u_t=0\}$ contained in the *open* disc are exactly the closed components of $Z_t$. The sign rule: for a critical value $\mathsf c<0$ each arc in $D_i$ bounds one component of $\{u>0\}\cap D_i$, so the loop is closed; for $\mathsf c>0$ the loop is part of the component that contains the other two ends. The statement stays true if other events occur at the same time, since the discs are changed one after the other and the outer part of the loop avoids the other discs; on the sphere the event at the antipodal point is at a distance $\ge9$ from the loop.

**Lemma 6.1.** The covariance operator of $(1+\tau G)f_2$ is $(1+\tau G)(1+\tau G^*)=1+S$. $\|S\|_{op}\le\frac14+\frac1{64}<\frac3{10}$, $\|S\|_{HS}\le(2+\frac18)\tau\|G\|_{HS}$, and $(\frac{17}8)^2=4.52<5$. The second moment of the density of $N(0,1+\sigma)$ with respect to $N(0,1)$ is $(1-\sigma^2)^{-1/2}$, which is $\le e^{\sigma^2}$ for $\sigma^2\le\frac34$. In (P) the space $\mathcal H$ has infinite dimension and $f_2\notin\mathcal H$; this does no harm, since $G$ has finite rank, $Gf_2$ is a finite combination of the functions $k_p$, and $S$ is Hilbert–Schmidt.

**Lemma 6.2.** (a) $\|(\Gamma_P^{-1})^{1/2}\|\le\sqrt2$, $\|P\,\mathrm{ev}\|\le\sqrt{3/2}$, so $\|G\|_{op}\le\sqrt3$ and $\|G\|_{HS}^2\le3\|PDP\|_{HS}^2\le3k$. This holds for every $\Gamma$, also for a singular one. (b) $\mathrm{ev}\,G=\Gamma\Gamma_P^{-1}PDP\,\mathrm{ev}=PDP\,\mathrm{ev}$; $\|G^*k_x\|^2\le\frac32\cdot4|K_x|^2$. (c) $D-PDP=D(1-P)+(1-P)DP$, and the three diagonal sums are at most $\sqrt{k\mathcal E}$, $\operatorname{tr}(1-P)\le\min(k,4\mathcal E)\le2\sqrt{k\mathcal E}$ and $(\operatorname{tr}(1-P))^{1/2}k^{1/2}\le2\sqrt{k\mathcal E}$. (The last one is $\min(k,2\sqrt{k\mathcal E})$.) So the constant $5$ is right.

**Lemma 7.1.** The distance $\ge9$ follows from the uniqueness in Lemma 4.1, on the sphere also for $-q$. The upper bounds use the Kac–Rice formula for critical points with $|f_1|\le2\delta$ and Lemma 3.1(c); the factor for a pair is $\delta^2$. For the lower bound the conditional law of $f_1\circ\exp_x$ given $f_1(x)=s$, $\nabla f_1(x)=0$ is that of $sm_n+g_n$, it converges to that of $g_\infty$ as $n\to\infty$ uniformly in $|s|\le2\delta$, and $\mathsf u$ is in the support of $g_\infty$, because the regression map is continuous and fixes $\mathsf u$ ($\mathsf u(0)=0$, $\nabla\mathsf u(0)=0$). The formula with marks is stated for marks that are continuous in the topology of uniform convergence; here one takes as the mark the vector of all derivatives of $f_1\circ\exp_x$ up to order $3$, so that $\chi$ is continuous. If $\chi>0$, the Hessian determinant is bounded from below. The length of the $s$-interval is $\delta/\alpha$. So $\mathbb Ek\ge2c_4\delta n^2$ with $c_4$ independent of $c_1$. The constants in the upper bounds do not depend on $c_1$ either.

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

*A remark outside the verdict (heuristic, not proved, not needed).* In general the gain is $c(\delta|\mathcal D|)^{1/2}$ and the bound for the other events is $C\delta(\iint_{\mathcal D\times\mathcal D}K^2)^{1/2}$, so the balance is at $\delta\asymp|\mathcal D|/\iint K^2$ and suggests $\operatorname{Var}N\ge c\,|\mathcal D|^2/\iint K^2$. For a regular ensemble on the sphere of radius $L$ with $|K|\lesssim(1+d)^{-\gamma}$ this would be $L^{\min(2\gamma,2)}$ for $\gamma\ne1$, an explicit exponent for goal (b) of N096 also for these ensembles. The present text does not prove this: the local pattern has to be found in all local limits of the ensemble, and in Step 4 the error $C\delta$ per saddle is small compared with $\tau$ only if $\delta^3|\mathcal D|\to0$; for faster decay ($\gamma\ge\frac23$) this step needs a finer estimate, for the difference of the two probabilities.

---

## 4. Fixes (text and credit; no fix concerns a proof)

- **F1 (Section 12, wrong credit).** "The Chapman–Robbins inequality … for component counts it was used by Beliaev, McAuley and Muirhead" is not correct. Their paper (arXiv:1908.10708, Section 2.3) uses a lemma of Chatterjee (Ann. Probab. 47 (2019), 2140–2171): $\mathbb P(a\le X\le b)\le\frac12(1+\mathbb P(|X-Y|\le b-a)+d_{TV}(X,Y))$. The names Chapman and Robbins do not occur in it. Correct: the *scheme* (compare the count with its value under a second law that is close to the first one, and bound the unwanted changes of the count) is theirs, with the total variation distance; they also suggest to look for other variables to compare (end of Section 2.3).
- **F2 (Section 14, missing credit).** The count of all other changes of the topology is the method of Beliaev, McAuley and Muirhead, Section 4: the number of components of $\{F-\alpha p=0\}$, $\alpha\in[0,1]$, changes by at most one at a "quasi-critical point", i.e. a zero of $(x,\alpha)\mapsto(F-\alpha p,\nabla(F-\alpha p))(x)$, and the number of these points is estimated by the Kac–Rice formula, where the Jacobian is $|p|\,|\det\nabla^2(F-\alpha p)|$ (Theorem 4.2, Proposition 4.3, proof of Lemmas 3.9 and 3.11; also for random $p$). Section 12 mentions this in general words; the sheet text does not mention it. It has to be added there. New compared with that paper: the exact identity with signs in Lemma 5.1, the sign rule at a loop, and a perturbation that depends on $f_1$.
- **F3 (Section 14, wrong reason).** "Since the values $f_2(p)$ are almost uncorrelated on average, the new law is at bounded $\chi^2$-distance from the old one" gives the wrong reason. The bounded distance follows from $\|G\|_{HS}^2\le3k$ for *arbitrary* correlations. The small correlations are needed for two other things: that the variances really change as prescribed ($\sum|e_p|\le5\sqrt{k\mathcal E}$), and that $f_2$ changes little away from the marked saddles (Lemma 6.2(b), Step 5).
- **F4 (Sections 2 and 14, factor 2).** By Lemma 6.2(c) the *variances* change by the relative amount $\pm2\tau$ to first order; the *standard deviations* change by $\pm\tau$. The text says "the variances … by the relative amount $\pm\tau$".
- **F5 (status line and Section 11).** "The lower bound $n^\sigma$ of Nazarov and Sodin holds with $\sigma=1$": add "for the spherical harmonics". Their theorem is for all regular ensembles, which are not treated in `constructor_A5.md`.
- **F6 (Section 10, item 4).** The value $\operatorname{Var}N(f_n)\approx0.12\,n^2$ needs a source: it is the Monte Carlo result of `targets/nodal-variance/constructor_A.md` (tag [numerical]).
- **F7 (Section 14, and the text on the sheets; precision of the credit; added after the first version of this report).** "New …: the local construction, which gives a positive proportion of such saddles". Nazarov and Sodin also obtain an additive term at a positive proportion of their near-critical saddles (Lemma 21, Sections 12.4–12.8: $N_G\ge d(p_0)|V|$), by a combinatorial argument on the graph of the nodal lines, for independent signs. New is that the loops are *local*: they have bounded size, and the additive effect does not depend on what happens at the other saddles. The wording in Section 7 says this.

---

## 5. Own numerical tests (`code_audit_E/`)

The tests are for the points where a sign or a constant could be wrong. They prove nothing.

1. **Pattern of Lemma 4.1** (`pattern.py`, `pattern.out`). $\mathsf u=w_0+\eta w$ was computed with $60$ directions. The interpolation problem is badly conditioned (smallest singular value $2.3\cdot10^{-4}$), $\sup_{|y|\le10}|w|\approx300$; so $\eta$ must be small compared with $1/300$ in the perturbation argument. For $\eta=3.3\cdot10^{-4}$ and $\eta=10^{-3}$: exactly one critical point in $|y|\le9$ with $|\mathsf u|\le\eta/2$, namely $0$; the critical values near the $12$ points of $\mathcal L'$ with modulus below $9$ are between $-1.007\,\eta$ and $-0.984\,\eta$; the zero set has a loop that starts at $0$ in the direction $(1,1)$ and returns in the direction $(1,-1)$, with length about $17.6$ (the perimeter of $\mathcal S$ is $4\sqrt2\pi\approx17.8$), inside $|y|\le6.3$. The same structure is present for $\eta=0.1$. There, $20$ random perturbations by plane waves (sup norm $0.005$ and $0.01$): always exactly one critical point $y_v$ with a small value, $|v(y_v)-v(0)|\le0.49\,|\nabla v(0)|^2$, and always exactly one closed component more for $\mathsf c<0$ than for $\mathsf c>0$.
2. **Two-point determinant, Lemma 3.1(c)** (`second_law.py`, part A). $\min_{r\ge1}\det\Sigma(r)=6.6\cdot10^{-7}$ at $r=1$; for $r\ge8.5$ the minimum is $0.043$ (limit $\frac1{16}=0.0625$). Only distances $\ge9$ are needed.
3. **Lemmas 6.1 and 6.2** (`second_law.py`, parts B and C). Hostile point sets: random sets, triangular lattices with the distances $9$ and $10.17$ (a maximum of $J_0$), up to $k=547$ points in a disc of radius $110$, where $\Gamma$ is nearly singular and $P$ has the rank $30$; the sphere with $n=60$, $k=60$ and $160$. Signs: random, all equal, and the signs of eigenvectors of $\Gamma$. All inequalities hold: $\|G\|_{op}\le1.33$ (bound $1.73$), $\|G\|_{HS}^2\le0.19\cdot3k$, $\mathbb E|(Gf_2)(x)|^2\le0.16\cdot6\sum K^2$, $|e_p|\le1.04$, $0\le e_p'\le0.70$, $\sum|e_p|\le0.27\cdot5\sqrt{k\mathcal E}$; the exact value of $\log\mathbb EL^2$ is at most $0.46$ of the bound $5\tau^2\|G\|_{HS}^2$; the formula for $\operatorname{Var}f_2'(p)$ holds up to rounding.
4. **Lemma 5.1** (`path_count.py`, `path_count.out`). $14$ straight paths between independent random plane waves in the disc of radius $14$; $435$ events with $0<t<1$ were found (interior ones by Newton's method, boundary events by bisection): $125$ saddles with a loop inside the disc, $215$ saddles without one, $95$ boundary events, $6$ of them with $j\ne0$; no extremum, as it must be. For every event $j$ was predicted from the rules of the lemma. $N(u_t)$ was counted on a triangulated grid between the events ($177$ events one by one, the others in groups that the grid cannot separate). No mismatch; $N(u_1)-N(u_0)=\sum j$ on all $14$ paths. (In a first version two events next to the circle were misjudged by the grid, because the rule for "touches the circle" was too coarse; this was a fault of the test.)
5. **End-to-end test of Section 8 on the sphere** (`mechanism.py`, `mechanism.out`, `mech_*.txt`). $f_1$ is sampled; $I$ is the set of the saddles with $\frac\delta2\le\alpha|f_1|\le\delta$ at which a level arc returns inside the disc of radius $12$, without a second near-critical point on it; $G$ is built as in (6.1), with $\varsigma_p$, $\beta_p$, $d_p$ as in the text; $f_2$ is sampled, and $D=N(U_1)-N(U_0)$ is counted on a grid. "Resolved" are the samples in which all critical values are large enough for the grid.

| $n$, $c_1$, $\tau$, $k$, samples | predicted $2\sum(\pi_p(1)-\pi_p(0))$ | mean of $2\sum J_p$ | mean of $D$ | resolved samples: $\lvert D-2\sum J_p\rvert\le$ number of the other events | resolved, no other event: $D=2\sum J_p$ |
|---|---|---|---|---|---|
| $30$, $1.5$, $0.149$, $3$, $250$ | $0.194$ | $0.200\pm0.040$ | $0.220\pm0.068$ | $94$ of $94$ | $94$ of $94$ |
| $30$, $1.5$, $0.596$, $3$, $250$ (first $f_1$) | $0.807$ | $0.792\pm0.076$ | $0.812\pm0.137$ | $73$ of $73$ | $54$ of $54$ ($20$ with $\sum J_p\ne0$) |
| $30$, $1.5$, $0.596$, $3$, $250$ (second $f_1$) | $0.805$ | $0.736\pm0.072$ | $0.600\pm0.149$ | $43$ of $43$ | $21$ of $21$ ($5$ with $\sum J_p\ne0$) |

In the first line $\tau=(\delta n^2)^{-1/2}$; in the other two $\tau$ is four times larger, so that more loops change. The signs $d_p$, $\beta_p$, $\varsigma_p$ and the factor $m_0=2$ are confirmed. In an earlier run without the condition "no second near-critical point on the loop" ($n=24$, $c_1=2$, `mechanism_relaxed.out`) one of $54$ resolved samples violated the inequality: a second saddle, with $\alpha f_1/\delta=-0.77$, lay on the loop of the marked saddle ($\alpha f_1/\delta=-0.98$); under $U_0$ it was on the other side of the loop level, and the loop was a different one. The uniqueness statement in Lemma 4.1 excludes exactly this case; so this part of the lemma is really needed.

6. **Orders in $n$ and $c_1$** (`mechanism.py` with the option `all`, `scaling.out`). For this test all saddles with $\frac\delta2\le\alpha|f_1|\le\delta$ were taken, with random signs $\varsigma_p$, because Steps 4 and 5 do not use which near-critical saddles belong to $I$. The table gives conditional means given $f_1$ of the gain $2\sum(\pi_p(1)-\pi_p(0))$ and of the number of the other events (at near-critical points outside $I\cup(-I)$), averaged over a few samples of $f_1$.

| $n$, $c_1$ (number of samples of $f_1$) | mean $k$ | gain$/\sqrt n$ | other events$/\sqrt n$ |
|---|---|---|---|
| $24$, $1$ (6) | $6$ | $0.073$ | $0.063$ |
| $48$, $1$ (6) | $10$ | $0.069$ | $0.066$ |
| $96$, $1$ (3) | $20$ | $0.071$ | $0.061$ |
| $96$, $0.25$ (3) | $3$ | $0.023$ | $0.009$ |
| $96$, $0.5$ (3) | $7$ | $0.045$ | $0.026$ |
| $96$, $2$ (3) | $40$ | $0.062$ | $0.104$ |

Both numbers are of the order $\sqrt n$; the second one grows about like $c_1$; for small $c_1$ the gain is larger, for $c_1=2$ it is smaller. This is the balance of Step 6. (For $c_1=2$ the gain does not grow any more, because many eigenvalues of $\Gamma$ leave the interval $[\frac12,\frac32]$.)

---

## 6. Literature and novelty

**Result.** I found no lower bound for the variance of the component count at the nodal level that is better than $n^\sigma$ with an unquantified $\sigma>0$ (or $R^\eta$ in the plane). The order $n$ is new as far as I can tell.

| Source | What it contains | Relation |
|---|---|---|
| Nazarov, Sodin, J. Math. Phys. 61 (2020), 123302 (arXiv:2006.07730) | $\operatorname{Var}\ge L^\sigma$, $\sigma$ not quantified, for regular ensembles and spherical harmonics. Section 3: $\sqrt{1-\alpha_0^2}f+\alpha_0g$ and the set of near-critical points; Lemma 21 and Sections 12.4–12.8: marked cycles; Section 14.3.3: the factor 2 for antipodal pairs | origin of the resampling, of the role of the near-critical saddles and of the additive terms; the credit in Section 12 is right |
| Beliaev, McAuley, Muirhead, Probab. Math. Phys. 3 (2022), 105–144 (arXiv:1908.10708) | random plane wave: $\operatorname{Var}\ge cR^3$ at levels $\ell\ne0$ (Theorem 2.15, Corollary 2.17); the level $0$ is excluded | the scheme and the path count, see F1 and F2 |
| Beliaev, McAuley, Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), 713–745 (arXiv:2303.07823) | $\operatorname{Var}\le cR^{7/2}$ at the nodal level; for lower bounds at the nodal level of the plane wave only Nazarov–Sodin is quoted ("not quantified but is small") | no overlap |
| McAuley, arXiv:2601.04002v2 (February 2026) | limit theorems for short-range fields; for lower bounds without a condition on the level only Nazarov–Sodin is quoted ("with a small exponent") | no overlap |
| Gass, Marinucci, Peccati, Pistolato, Stecconi, arXiv:2512.17076 (2025) | the parts of order 1 and 2 of the chaos expansion vanish, also for Betti numbers; no bound for the variance of a component count | no overlap |
| Priya, arXiv:2012.10302 | concentration, upper bounds | no overlap |
| arXiv:2501.14707 (2025) | clusters of the Gaussian free field on $\mathbb Z^d$, $d\ge3$: variance of at least volume order, also at the critical level | lattice field; no result for plane waves or spherical harmonics |
| arXiv:2606.15630 (June 2026) | excursion *volumes* of the random plane wave at levels $\ne0$ | no overlap |

*Searches (22 December 2026, 01:55–02:26 PT).* arXiv API: about 25 queries with the words nodal, components, domains, excursion sets, level sets, variance, fluctuations, lower bound, random plane wave, random spherical harmonics, random waves, Laplace eigenfunctions, Nazarov–Sodin, up to December 2026. Semantic Scholar: all listed works that cite arXiv:2006.07730 (14) and arXiv:1908.10708 (17). Four general web searches. OpenAlex could not be used (daily limit).

*Citations of theorems.* Adler–Taylor, Lemma 11.2.10 (Bulinskaya), and Azaïs–Wschebor, Theorem 6.2 and Proposition 6.5, are quoted with the same numbers and for the same purpose in the two papers of Beliaev, McAuley and Muirhead (for a field on $\mathcal D\times[0,1]$ with values in $\mathbb R^3$, exactly as in Step 2 and Step 5). Theorems 6.3 (higher moments) and 6.4 (marks) of Azaïs–Wschebor I know from memory; I had no access to the book. The bound for $P_n$ is Szegő, Theorem 7.3.3.

---

## 7. Accepted wording for the sheets

The recording began with the first version of this report (02:20 PT). At 02:40 PT the text on the sheets N096 and N225 agreed with the wording below, F7 included. Nothing in the report requires a further change of these passages.

The paragraphs on a second proof come from the blind reconstruction; they are not checked here. The upper bounds on the sheets are not part of this audit.

**N096, Theorem 1.**

```latex
\textbf{Theorem 1 (lower bound).} There are $c>0$ and $n_0$ such that $\operatorname{Var}N(f_n)\ge c\,n$ for all $n\ge n_0$. The same holds
for the number of nodal domains. So for the spherical harmonics goal (b) holds with $\sigma=1$. (General regular ensembles are not treated, and
no values of $c$ and $n_0$ are given.)
```

```latex
\emph{Idea of the proof of Theorem 1.} In law, $f_n=\alpha u+\delta v$ with independent copies $u,v$ of $f_n$, $\alpha^2+\delta^2=1$ and
$\delta=c_1/n$. Condition on $u$. Consider the saddles $p$ of $u$ with $\frac\delta2\le\alpha|u(p)|\le\delta$ at which one of the two ways to
resolve the crossing cuts off a small loop. By a local construction and the Kac--Rice formula their number $k$ has a mean of at least
$c\,\delta n^2$. Whether the loop at $p$ is cut off is decided by the sign of the critical value of $\alpha u+\delta v$ near $p$, which is
$\alpha u(p)+\delta v(p)$ up to a negligible error, and this enters $N(f_n)$ additively. Replace $v$ by a second Gaussian function $v'$, a linear
image of $v$ that depends on $u$: the standard deviations of the values $v(p)$ at these saddles change by the relative amount $\pm\tau$ to first
order, $\tau=(\delta n^2)^{-1/2}$, with the signs for which every loop becomes more likely. The linear map differs from the identity by an operator
of Hilbert--Schmidt norm at most $\tau\sqrt{3k}$, whatever the correlations of the values $v(p)$ are. So the $\chi^2$-distance of the two laws is
bounded as long as $k\le K\delta n^2$. The correlations $\E v(p)v(q)=P_n(\langle p,q\rangle)$ are small on average: the sum of their squares over
the pairs of these saddles has the mean $O(\delta^2n^3)$. Therefore the standard deviations change as prescribed up to errors with a small sum, and
the mean number of the closed loops grows by at least $c\,\tau\,\delta n^2=c\sqrt{c_1n}$. All other changes of the topology along the straight path from
$\alpha u+\delta v$ to $\alpha u+\delta v'$ are counted with the Kac--Rice formula; their mean number is at most $C\delta n^{3/2}=Cc_1\sqrt n$, which
is smaller than the gain if $c_1$ is small. By the Chapman--Robbins inequality the conditional variance is at least a constant times the square of the
change of the mean, that is, of order $c_1n$. Nothing about the large components is used. The method stops at the order $n$: if $\delta$ is much
larger than $1/n$, the bound for the number of the other changes exceeds the gain.
```

```latex
\smallskip\noindent\emph{Credit for Theorem 1.} The resampling, the role of the near-critical saddles, and the additive term at a saddle where a nodal
line returns to itself are due to Nazarov and Sodin \cite{NS20}, who obtain $n^\sigma$ with an unquantified $\sigma>0$. Lower bounds for the
fluctuations of a component count by comparison with a second law, and the count of the changes of the topology along a straight path by the
Kac--Rice formula, are due to Beliaev, McAuley and Muirhead \cite[\S2.3 and \S4]{BMM22}; they use a lemma of Chatterjee \cite{Cha19} with the total
variation distance, and for the random plane wave they obtain bounds at levels $\ell\ne0$. New as far as we can tell: the order $n$; the local construction, by which a
positive proportion of the near-critical saddles has such a loop of bounded size, whatever happens at the other saddles (in \cite{NS20} there is a
combinatorial argument for independent signs); and the second law, which depends on $u$ and needs no independence or separation of the saddles.
```

```latex
\bibitem{Cha19} S.~Chatterjee, \emph{A general method for lower bounds on fluctuations of random variables}, Ann.\ Probab.\ \textbf{47} (2019),
no.~4, 2140--2171.
```

*Other places on N096:* the head (lower bound $c\,n$); "What remains open": "already a lower bound $n^\sigma$ with some $\sigma>1$ is open"; the audit records (Theorem 1: `constructor_A5.md`).

**N225, item (11) and its proof in brief.**

```latex
\item[(11)] \emph{All components.} There are $c>0$ and $R_0$ such that $\operatorname{Var}N(R)\ge c\,R$ for all $R\ge R_0$.
```

```latex
\item \emph{(11).} In law, $F=\alpha F_1+\delta F_2$ with independent copies $F_1,F_2$ of $F$, $\alpha^2+\delta^2=1$ and $\delta=c_1/R$. Condition on
$F_1$. By a local construction and the Kac--Rice formula there are on average at least $c\,\delta R^2$ saddles $p$ of $F_1$ with
$\frac\delta2\le\alpha|F_1(p)|\le\delta$ and $|p|<R-20$ at which the sign of the critical value of $F$ near $p$, which is $\alpha F_1(p)+\delta F_2(p)$ up to
a negligible error, decides whether a small loop is cut off. These signs enter $N(R)$ additively. Compare $F_2$ with a second Gaussian function, a linear
image of $F_2$ that depends on $F_1$: the standard deviations of the values $F_2(p)$ at these saddles are changed by the relative amount $\pm\tau$ to first
order, $\tau=(\delta R^2)^{-1/2}$, such that every loop becomes more likely. The $\chi^2$-distance of the two laws is bounded, and the mean number of the
closed loops grows by at least $c(\delta R^2)^{1/2}=c\sqrt{c_1R}$. All other changes along the straight path between the two functions, tangencies of the zero
set to the circle $|x|=R$ included, are counted with the Kac--Rice formula; their mean number is at most $C\delta R^{3/2}+C\delta^{1/2}=Cc_1\sqrt R+o(1)$.
For small $c_1$ the gain is larger, and the Chapman--Robbins inequality gives a conditional variance of order $\delta R^2=c_1R$.
```

*Other places on N225:* the head, the sentence after (12) and the item in "What remains" (lower bound $c\,R$); the credit as on N096.

**N088 and N094:** lower bounds $c\,n$ and $c\,R$ in place of $c\,n/\log n$ and $c\,R/\log R$ (done on both sheets by 02:40 PT). **For the coordinator:** `catalog/openness/C2_nodal.md`, `catalog/openness/ATT_attributed.md` (N225), and in `README.md` the rows N088, N096, N225 and the dated list.

*What must not be written:* that the conjecture is reached or nearly reached; that regular ensembles are covered; that the exponent $1$ is optimal; numerical values of $c$ (the constant of this proof is extremely small, because the pattern of Lemma 4.1 is very rare).

---

## 8. Where this audit is least independent

- The audit follows the proof of the constructor. It is not an independent proof; this is the task of the blind reconstruction.
- Theorems 6.3 and 6.4 of Azaïs–Wschebor were not checked in the book. The formulas used are the standard ones, and their hypotheses hold here: smooth Gaussian fields, bounded densities, marks that are continuous functionals of the field and its derivatives (indicator functions of intervals by monotone convergence).
- The numerical tests of Section 8 use $n\le96$ and a weaker definition of the marked saddles, since the pattern of Lemma 4.1 with its small tolerance does not occur in samples of this size. They test the signs, the second law, the count and the orders in $n$ and $c_1$, not the lower bound for the density of the marked saddles (Lemma 7.1), which was checked by reading only.

## 9. Protocol

- Files written: this report and `code_audit_E/`. No other file of the repository was changed; no git command that writes was run.
- Read in the target: `constructor_A5.md`, `blind_statements_E.md`, `constructor_A2.md` (Sections 1–4, 9–15 and errata), `code_A5/lemma62.py` and its output; after the verdict was fixed, the first 34 lines of `constructor_A6.md` (only to see whether regular ensembles are treated there; they are not). Sheets N088, N094, N096, N225 (passages on the lower bound; the paragraphs on the second proof on N096 and N225 were seen there at 02:39 PT, after the verdict).
- Computations: one core, `nice -n 10`.
- Papers were stored outside the repository only. No page with an older copy of this repository was opened.
