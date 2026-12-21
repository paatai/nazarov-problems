Curated by Paata Ivanisvili

# The upper tail of the nodal count at natural speed (N095): brief for four constructors

Written Monday 21 December 2026, 13:30 PT. **Status: a plan, not a proof.** Nothing below is verified. Treat every step as a claim to be
tested; if a step is wrong, repair it or report exactly where it breaks.

## 0. Why, and what

All upper-tail results recorded on the N095 sheet run at the speed of the *linear* scale ($R$, $\sqrt n$, $T$), because the joint tails of the
component counts in unit cells are only known in the stretched form $e^{-c\kappa^{1/m}}$. The missing statement for the plane is **(OBT)** of
`targets/nodal-concentration-bf/constructor_B.md` §10: joint *exponential* tails of the counts in separated unit boxes. The plan below gives
joint tails strong enough for the speed (linear scale)$^2$ in every dimension $m\ge2$. For $m=2$ this is the natural (volume) speed, so
together with the recorded lower tails it would settle the question of the sheet in dimension two for each ensemble treated.

| who | ensemble | natural scale | target: $\mathbb P\{N>(\nu+\varepsilon)\mathrm{vol}\}\le$ | folder |
|---|---|---|---|---|
| A | Bargmann–Fock field on $\mathbb R^m$ | $1$ | $Ce^{-cR^2}$, $m\ge2$ | `targets/natural-upper-tail-bf/` |
| B | band-limited ensembles on $\mathbb T^m$ and $\mathbb S^m$ (and stationary band-limited fields on $\mathbb R^m$ if cheap) | $1/T$ | $Ce^{-cT^2}$, $m\ge2$ | `targets/natural-upper-tail-bandlimited/` |
| C | Kostlan ensemble on $\mathbb S^m$ | $1/\sqrt n$ | $Ce^{-cn}$, $m\ge2$ | `targets/natural-upper-tail-kostlan/` |
| D | stationary fields on $\mathbb R^m$ analytic in a tube, with a lower bound $\rho(\xi)\ge ce^{-a|\xi|}$ | $1$ | $Ce^{-cR^2}$, $m\ge2$ | `targets/natural-upper-tail-tube/` |

**Do $m=2$ first**, completely; then general $m$. In every case the bulk part of the argument (law of large numbers plus concentration for the
truncated counts of good cells, few bad cells, components crossing cell walls) is already available in this repository at the speed of the
volume; the only slow term is the truncated sum $\sum_a(N^*_a-M)_+$. So the new theorem to prove is the

> **Core estimate.** Let $\mathcal C$ be the set of unit cells (in natural coordinates) of the region, $|\mathcal C|=V$, and $N^*_a$ the number of
> *peaks* (Step 1) in the cell $a$. For every $\eta>0$ there are $M,c,C$ with
> $\mathbb P\{\sum_{a\in\mathcal C}(N^*_a-M)_+\ge\eta V\}\le Ce^{-cV^{2/m}}$ for all large $V$. For $m=2$ also the joint form (OBT).

Where to find the bulk part: A: `nodal-concentration-bf/constructor_B.md` §§8, 10 (Theorem 10.2: (OBT) ⇒ upper tail for BF, $m=2$, audited) and
`rm-upper-tail/constructor_A.md` for $m\ge3$; B: `bandlimited-upper-tail/constructor_A.md` (audited today); C: `kostlan-upper-tail/constructor_A.md`;
D: `analytic-upper-tail/constructor_A.md` ($m=2$), `rm-upper-tail/constructor_A.md` ($m\ge3$). You may cite those files (they passed audit) with exact
statement numbers; check that the statement you cite is what you need, in particular that every other exceptional probability there is at the
speed of the volume, or prove a replacement. A short self-contained route to the bulk is Gaussian isoperimetry: see §8 below.

## 1. Peaks
$F$ is a.s. $C^\infty$ with $\nabla F\ne0$ on $Z(F)$. For a bounded component $\Gamma$ of $Z(F)$ let $\Omega_\Gamma$ be the nodal domain adjacent to $\Gamma$ inside $\Gamma$. $\Gamma\mapsto\Omega_\Gamma$
is injective (a bounded domain has one outer boundary). Let $x_\Gamma$ be a maximum point of $|F|$ on $\overline{\Omega_\Gamma}$ (the *peak*): $\nabla F(x_\Gamma)=0$, $F(x_\Gamma)\ne0$. If $\Gamma$ lies in
a convex set $K$ then $x_\Gamma\in K$. So the number of components in $K$ is at most $N^*(K)=\#\{\text{peaks in }K\}$, and assigning $\Gamma$ to the cell containing $x_\Gamma$ removes
the boundary problem: no recursion over faces is needed for the slow term. On $\mathbb S^m$, $\mathbb T^m$ take one peak in every nodal domain (or adapt).

## 2. Deterministic counts (any $m$; $Y$ is any finite set of peaks)
(a) If $|F-P|\le\tau$ on a ball $B$, $\deg P\le D$, then at most $C_mD^m$ points $x\in Y\cap B$ have $|F(x)|>2\tau$: the component of $\{\pm P>\tau\}\cap B$ containing $x$ lies in the nodal
domain of $x$; different peaks have different nodal domains; count components with Milnor–Thom–Warren.
(b) Two peaks at distance $\le\rho$ (segment inside the domain where $|D^2F|\le K$) have $|F|\le K\rho^2$ at both.

## 3. Growth, and the "half of the peaks" property
Order $q$: $q=2$ for Bargmann–Fock and Kostlan (growth $e^{|\mathrm{Im}z|^2}$), $q=1$ for band-limited fields (growth $e^{|\mathrm{Im}z|}$). For a ball $\mathfrak B$ of radius $r\ge1$ and a load
$\mathcal K\ge C_0r^{qm}$ let $M_{\mathfrak B}=\sup|F(z)|e^{-A|\mathrm{Im}z|^q}$ over the complex ball with the same centre and radius $\asymp(\mathcal K^{1/m})^{1/q}$ (use a constant $A$ larger than the true one when
this makes the supremum local). The Taylor polynomial of degree $D$ at $x$ has error $\le M_{\mathfrak B}\exp(-\frac Dq\log\frac D{C'\rho^q})$ on $B(x,\rho)$ when $D\ge C'\rho^q$ (Cauchy on the radius $D^{1/q}$).
On $\{M_{\mathfrak B}\le M_*\}$ put $G(y)=\log(M_*/|F(y)|)\ge0$. With $n=\#Y\cap B(x,\rho)$ and $D\asymp n^{1/m}$, (a) and (b) give:

> **(H)** if $n\ge2$ and $\lambda:=\log\frac{n^{1/m}}{C'\rho^q}\ge1$, then $G(y)\ge c\,n^{1/m}\lambda$ for at least half of the $y\in Y\cap B(x,\rho)$. This holds for every finite set $Y$ of peaks.

## 4. Averaging lemma (combinatorial)
Let $Y$ be the set of the $\mathcal K$ peaks in a ball of radius $r$, $\mathcal K\ge C_0r^{qm}$, $C_0$ large, with (H). Let $\ell(x,y)=\log(1+Cr/|x-y|)$. Then, averages being over $Y$ and over ordered pairs $x\ne y$,
$$\operatorname{avg}G\ \ge\ c\,\mathcal K^{1/m}\max(\lambda_0,\ \operatorname{avg}\ell),\qquad\lambda_0=c\log C_0.\tag{4.1}$$
*Sketch.* Let $\rho_t=2r2^{-t}$, $n_t(x)=\#Y\cap B(x,\rho_t)$, $\eta_t(x)=\frac{n_t(x)-1}{\mathcal K-1}$, $g(t)=\operatorname{avg}\eta_t$.
1. $\sum_{x\in B(y,\rho)}1/n(x,\rho)\le C_m$ (cover $B(y,\rho)$ by $C_m$ balls of radius $\rho/2$). Hence $\operatorname{avg}G\ge c\operatorname{avg}_x[n_t(x)^{1/m}\lambda(x,\rho_t)\mathbf 1_{\lambda\ge1}]$ for every $t$. At $t=0$ this is the bound with $\lambda_0$.
2. If $\eta_t(x)\ge e^{-\beta mt}$ ($\beta$ small) then $\lambda(x,\rho_t)\ge\lambda_0+c t$. So with $s=C\operatorname{avg}G/\mathcal K^{1/m}$: $\operatorname{avg}[\eta_t^{1/m}\mathbf 1_{\eta_t\ge e^{-\beta mt}}]\le w_t:=\frac s{\lambda_0+ct}$.
3. $\max\eta_{t+1}\le g(t)^{1/2}$ (if $n_{t+1}(x)=n'$, every $y\in B(x,\rho_{t+1})$ has $n_t(y)\ge n'$). So $g(t+1)\le e^{-\beta m(t+1)}+g(t)^{\theta}w_{t+1}$, $\theta=\frac{m-1}{2m}$, whence $g(t)\le C(w_t^{p}+e^{-c't})$ with $p=\frac1{1-\theta}=\frac{2m}{m+1}$.
4. $p>1$ exactly because $m\ge2$, so $\operatorname{avg}\ell\le C(1+\sum_tg(t))\le C(1+s)$. $\square$
Scales $\rho_t$ far below the smallest spacing contribute nothing ($\eta_t=0$ there); check $\lambda\ge1$ for the scales where $n_t(x)\ge2$ but $\eta_t(x)<e^{-\beta mt}$ is not needed.

**Choice of $k$ points.** Let $k=\lceil r^q\rceil$ and let $S$ be a uniform random $k$-subset of $Y$. $\mathbb E[\sum_SG-C_3\sum_{\{x,y\}\subset S}\ell]\ge k\operatorname{avg}G-\frac{C_3k^2}2\operatorname{avg}\ell\ge\frac k2\operatorname{avg}G$ if $C_0^{1/m}\ge C\,C_3$. So some
$S\subset Y$, $|S|=k$, has
$$\sum_SG-C_3\sum_{\{x,y\}\subset S}\ell\ \ge\ \mathsf Y:=c_4\,r^q\mathcal K^{1/m}\lambda_0.\tag{4.2}$$
If moreover $\mathcal K<C_0(3r)^{qm}$ (true for the boxes of §7), then $\mathsf Y\ge c\,C_0^{-1/m}\lambda_0\mathcal K^{2/m}$ and $\mathsf Y\ge cC_0^{1/m}\lambda_0r^{2q}$. A uniform random subset is what avoids a logarithmic loss.

## 5. Densities
$H$ = Cameron–Martin space (reproducing kernel space) of $F$. Tool: for functionals $u_1,\dots,u_n\in H^*$ and $h_1,\dots,h_n\in H$, $|\det(u_a(h_b))|^2\le\det\mathrm{Gram}(u)\det\mathrm{Gram}(h)$.
If $F=F_0+F_1$ with independent summands, the joint density of $F$ at points is bounded by that of $F_0$; so $H$ may be replaced by a smaller space.

**One box.** $x_1,\dots,x_k$ distinct in a ball of radius $r$, $k=\lceil r^q\rceil$. The density of $(F,\nabla F)(x_i)_{i\le k}$ is $\le\exp(C_3'\sum_{i<j}\ell(x_i,x_j)+C_3'kr^q)$. Test functions, triangular in the order of the points:
$h_{b,0}=W\cdot\prod_{b'<b}\big(\frac{\langle x-x_{b'},e\rangle}{|x_b-x_{b'}|}\big)^2$, $e=\frac{x_b-x_{b'}}{|x_b-x_{b'}|}$, $h_{b,j}=(x-x_b)_jh_{b,0}$, with a window $W$, $W(x_b)=1$: $W=e^{-|x-x_b|^2/2}$ for Bargmann–Fock; for band-limited fields a product of $N\asymp r$ factors
of type $\asymp1/N$ (for instance $\prod_j\mathrm{sinc}(x_j/(CN))^N$), which beats the polynomial of degree $2k$. The second term $C_3'kr^q$ is harmless: $kr^q\ll\mathsf Y$.

**Many boxes.** Boxes $\mathfrak B_i$, centre $c_i$, radius $r_i$, with disjoint $L$-dilates ($L$ an absolute constant); $S_i\subset\mathfrak B_i$, $|S_i|=k_i=\lceil r_i^q\rceil$. Claim:
$$\text{joint density at }\textstyle\bigcup S_i\ \le\ \prod_i\big(\text{one-box density bound at }S_i\big)\,e^{C k_ir_i^q}.\tag{5.1}$$
*Mechanism.* $U_i\subset H^*$ = span of the values and gradients at the points of $S_i$. *Kergin–window lemma:* for $f$ holomorphic on $B_{\mathbb C}(c_i,C_7r_i)$ let $f^{(i)}=W_i\cdot\mathcal K_i[f/W_i]$, $\mathcal K_i$ the Kergin interpolation polynomial of degree $2k_i-1$
with every point of $S_i$ taken twice (so values and gradients agree: $u(f^{(i)})=u(f)$ for $u\in U_i$). Kergin's formula (Micchelli) gives $\sup_{|z-c|\le\rho}|\mathcal K g|\le2\sup_{|z-c|\le r+2(\rho+r)}|g|$, *whatever the positions of the nodes*. Hence $\|f^{(i)}\|_H\le e^{Cr_i^q}\sup_{B_{\mathbb C}(c_i,C_7r_i)}|f|$, and
$f^{(i)}$ decays away from the box: like $e^{Cr_i^2-d^2/4}$ for $q=2$, like $e^{Cr_i}(C r_i/d)^{N_i/2}$, $N_i\asymp r_i$, for $q=1$.
Take orthonormal bases $(u_a)$ of the $U_i$, Riesz representatives $h_a$, and $\tilde h_a=h_a^{(i)}$. Then $u_a(\tilde h_b)=\delta_{ab}$ inside a box, and for $u\in U_{i'}$ of norm one $|u(\tilde h_b)|=|u((\tilde h_b)^{(i')})|\le e^{Cr_{i'}^q}\sup_{B_{\mathbb C}(c_{i'},C_7r_{i'})}|\tilde h_b|$.
So the matrix is $I+E$, with block norms $\|E_{i'i}\|\le e^{C(r_i+r_{i'})}(Cr_i/d_{ii'})^{N_i/2}$ for $q=1$ (row box $i'$, column box $i$). The factor $e^{Cr_{i'}}$ of a large row box is not beaten by the decay belonging to a small column box; **conjugate with
$\Delta=\mathrm{diag}(e^{\kappa r_i})$**: the determinant does not change and $\|(\Delta^{-1}E\Delta)_{i'i}\|\le e^{(C-\kappa)r_{i'}}\cdot e^{(C+\kappa)r_i}(Cr_i/d_{ii'})^{N_i/2}$, small and summable in $i$ and in $i'$ when $\kappa=4C$, $N_i=C_9r_i$, $C_9$ and then $L$ large. Schur's test: $\|\Delta^{-1}E\Delta\|\le\frac12$, so
$|\det(I+E)|\ge2^{-\dim}$, and (5.1) follows from the determinant inequality because $\|\tilde h_a\|\le e^{Cr_i^q}$. For $q=2$ the Gaussian decay $e^{C(r_i^2+r_{i'}^2)-d^2/4}$ makes the conjugation unnecessary.

## 6. Kac–Rice for the chosen points
Fix the boxes and loads. On $\{N^*(\mathfrak B_i)=\mathcal K_i,\ M_{\mathfrak B_i}\le M_{*,i}\ \forall i\}$ there are $S_i$ with (4.2) for all $i$. The expected number of tuples of distinct critical points with values in the region described by (4.2) is at most (Hessian determinants $\le(CM_{*,i})^{mk_i}$;
$\int_{\sum G\ge Y'}\prod2M_*e^{-G_i}dG_i\le(4M_*)^ke^{-Y'/2}$ with $Y'=\mathsf Y+C_3\sum\ell$; choose $C_3\ge2C_3'$)
$$\prod_i(CM_{*,i}^{m+1}r_i^m)^{k_i}e^{Ck_ir_i^q}e^{-\mathsf Y_i/2}\ \le\ \prod_ie^{-\mathsf Y_i/4},\qquad M_{*,i}=\exp(c'\mathcal K_i^{1/m}),\ c'\text{ small}.$$
*Large suprema:* $\mathbb P\{M_{\mathfrak B_i}>M_{*,i}\ \forall i\in I\}\le\prod_Ie^{-\mathsf Y_i}$ because $M_{*,i}$ is huge: $\Phi=(\sum_i\theta_iM_{\mathfrak B_i}^2)^{1/2}$ with weights such as $\theta_i=c(C_0r_i)^{-1}$ is 1-Lipschitz on $H$ (Plancherel–Pólya with overlapping balls of all scales; check the multiplicity) and Gaussian concentration applies. Combine the two events by
$\mathbb P\le\sum_I\min(p_I,q_{I^c})\le2^{\#}\prod_ie^{-\mathsf Y_i/8}$.

## 7. Big boxes and the union bound
For a cell $a$ with $\kappa_a=N^*_a\ge C_0$ let $r_a=\max\{r\in3^{\mathbb N_0}:N^*(\mathfrak B_r(a))\ge C_0r^{qm}\}$ (so $r_a\ge1$). Vitali: choose greedily, by decreasing radius, boxes with disjoint $L$-dilates; every loaded cell lies in $\mathfrak B_{2Lr_i}(a_i)$ for a chosen $i$, and by maximality the load of $\mathfrak B_{(2L+1)r_i}(a_i)$ is
$\le C_L\mathcal K_i$. So $\sum_i\mathcal K_i\ge c_L\sum_{\kappa_a\ge C_0}\kappa_a$, and $C_0r_i^{qm}\le\mathcal K_i<C_0(3r_i)^{qm}$. Union over the families $(a_i,r_i,\mathcal K_i)$:
- $m=2$: $\sum\prod_i2e^{-c_6\mathcal K_i}$ over families with $\sum\mathcal K_i\ge c_L\eta V$ is $\le e^{-c_6c_L\eta V/2}\exp(CVe^{-c_6C_0/4})$, where $c_6\asymp C_0^{-1/2}\log C_0$, $c_L$ absolute: take $C_0=C_0(\eta)$ large, $M=C_0$. For (OBT) let only the cells of the given family carry load.
- $m\ge3$: exponents $c\mathcal K_i^{2/m}$; pigeonhole over dyadic load classes (as in the summation lemmas for stretched tails, e.g. Lemma 3.5 in `bandlimited-upper-tail/`): speed $(\eta V)^{2/m}$.

*Compact manifolds:* a box with $r\ge c_0T/L$ ($c_0\sqrt n/L$ for Kostlan) would have load $\ge C_0(c_0/L)^{qm}T^{qm}$, more than the deterministic maximum $CT^{m}$ of the number of nodal domains of a polynomial of degree $T$ (Kostlan: $Cn^m=C(\sqrt n)^{2m}$). Since $L$ is absolute, such boxes do not occur for $C_0$ large, and all boxes used are small enough to live in one chart.

## 8. Bulk (volume speed), for reference
Tile by cells of side $s$. $N\le\sum_C\min(a_C,M)+\sum_C\min(b_C,M)+\sum_C(N^*_C-M)_+$, where $a_C$ counts components inside $C$ and $b_C$ those with peak in $C$ that meet the grid; $b_C\le1+\sum_{\sigma\subset\partial C}N(F|_\sigma;\mathrm{relint}\,\sigma)$ over faces of dimension $1,\dots,m-1$ (smallest face met; at most one component surrounding $C$ has its peak in $C$).
First and second sum: Gaussian isoperimetry. If $f=a+h$, $\|h\|_H\le\varrho V^{1/2}$, then $|h|+|\nabla h|\ge\mu$ happens in at most a small proportion of the cells (Plancherel–Pólya $\sum_C\sup_{C^{+1}}(|h|+|\nabla h|)^2\le A\|h\|_H^2$), and in the other cells where $f$ is $\mu$-regular the counts of $f$ are bounded by those of $a$ (slightly enlarged cells and faces). Take for $a$ the event
of probability $\ge\frac12$ given by the law of large numbers (Markov for the second sum, whose mean is $O(V/s)$ relative). Few bad cells: same argument. All at speed $V$.

## 9. Ensemble-specific notes
- **A (Bargmann–Fock).** $K=e^{-|x-y|^2/2}$; $H$ = Gaussian times polynomials with the Fock norm; $q=2$, boxes $\mathcal K\ge C_0r^{2m}$, $k=\lceil r^2\rceil$. If time permits: the same for spectral densities $ce^{-a|\xi|^2}\le\rho\le Ce^{-b|\xi|^2}$, and every level.
- **B (band-limited).** Start with $\mathbb T^m$ (cube or ball cutoffs, flat coefficients or coefficients bounded above and below), then polynomials of degree $\le T$ on $\mathbb S^m$, in the generality of `bandlimited-upper-tail/`. $q=1$, boxes $\mathcal K\ge C_0r^m$, $k=\lceil r\rceil$. On the torus make test functions on $\mathbb R^m$ (type $\le c$) and periodise
  (Poisson summation: a trigonometric polynomial; the far copies go into $E$). On the sphere use polynomials in the coordinates of the orthogonal projection to the tangent plane at $c_i$ times a power of a Jackson/Fejér-type kernel in $\langle x,c_i\rangle$. Local supremum: write $h=h*V$ with $\hat V=1$ on the spectrum, $V$ Schwartz of exponential type; then $\sup|h(z)|e^{-2|\mathrm{Im}z|}$ over a complex
  ball is controlled by real values with rapidly decaying weights.
- **C (Kostlan).** Covariance $\langle x,y\rangle^n$; chart $f(x)=x_0^ng(x'/x_0)$ at $c_i$; $H$ = homogeneous polynomials with the Bombieri norm; the "window" is $x_0^{n-\deg}$; interpolation polynomials have degree $2k_i-1\le n/2$. $q=2$ in the coordinate $\sqrt n\,x'/x_0$.
- **D (tube class).** Hypotheses such as: $\rho$ bounded, $\rho(\xi)\le Ce^{-b|\xi|}$, $\rho(\xi)\ge ce^{-a|\xi|}$ (examples: $q*W$ with $q=(1+|x|^2)^{-\gamma}$, $\gamma>m/2$; choose the exact class so that the bulk argument applies). Here **§7 and the many-box part of §5 are not needed**: with $\psi_{x_{b'}}(x)=\tanh^2(\alpha\langle x-x_{b'},e\rangle)$, $\alpha$ small, the test functions $W\prod_{b'<b}\psi_{x_{b'}}(x)/\psi_{x_{b'}}(x_b)$ are
  bounded in a strip of the width needed for $H$ (tanh maps the strip $|\mathrm{Im}|<\pi/4$ into the unit disc), so for **all** finite point sets $\det\mathrm{Cov}\ge c^k\prod_{b'<b}\tanh(\alpha|x_b-x_{b'}|)^{4(m+1)}$. Use small cells (side $r_0\ll$ width of the strip): Taylor polynomials on them have error $M(\rho/R_0)^D$, so $G\ge cn^{1/m}\log(R_0/\rho)$. Take $k_a\asymp\theta\kappa_a^{1/m}$ points in each loaded cell; the interaction between
  cells is $\le C\sum_{a\ne a'}k_ak_{a'}e^{-2\alpha|a-a'|}\le C\sum k_a^2$, absorbed for $\theta$ small. Result: joint tails $\prod_aCe^{-c\kappa_a^{2/m}}$, hence (OBT) for $m=2$.

## 10. Where I expect trouble (attack these first)
1. (4.1): the recursion for $g$, the case of clusters at very small distances, $n_t$ between 2 and a constant.
2. The Kergin–window lemma: Kergin interpolation with doubled nodes reproduces gradients (state the source with exact hypotheses, or prove it from Micchelli's formula), the bound independent of the nodes, complex norms of derivatives, zero-free region of $W_i$.
3. (5.1) for $q=1$ with boxes of very different sizes; the conjugation; Schur's test over all boxes.
4. The order of the constants: $C_3',C_3$; $C_7,C_9,\kappa,L$ (absolute); then $C_0$; then $c_4,c_6$ (depend on $C_0$ as stated); $M_*$.
5. Kac–Rice as an inequality for $k$-tuples off the diagonal with a restriction on the values and on $M$ (nondegeneracy: $\det\mathrm{Cov}>0$ from §5).
6. Whether the bulk files give volume speed for every term except the truncated sum, and the passage from peaks to components on $\mathbb S^m$ and $\mathbb T^m$.

## 11. Rules and timetable
- Write only in your folder: `constructor_A.md`, optional `code_A/`. First line "Curated by Paata Ivanisvili". No names of technology companies, AI labs or AI products, no e-mail addresses. No git write commands. No other file may be changed.
- The report must be **self-contained and complete**: full statement with all hypotheses, full proofs of every step (this brief is not a citable source), cited theorems with exact hypotheses and location, a claim ledger with tags [proved] / [conditional on X] / [failed], and a list of the steps an auditor should attack. Format as in `targets/FOURTEENTH_PASS_BRIEF.md`, role "Constructor" in `targets/ROLES.md`.
- No explicit constants. Qualitative constants with a clear order of dependence are enough.
- Proposed sheet text for `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` at the end (statement, idea of proof in 15 lines, what stays open).
- Literature: check quickly whether an exponential upper tail at volume speed for your ensemble is known (McAuley arXiv:2601.04002; Beliaev–Muirhead–Rivera; Rivera–Vanneuville; Lakshmi Priya; Nazarov–Sodin; anything from 2025–2026).
- Save the report early and extend it. **Core estimate for $m=2$ by 14:25 PT, complete report by 14:50 PT, hard stop 15:00 PT.** If something fails, say exactly what is proved and what is missing; a correct one-box theorem $\mathbb P\{N^*(B_1)\ge\kappa\}\le Ce^{-c\kappa^{2/m}\log\kappa}$ or (OBT) alone is already a result.
