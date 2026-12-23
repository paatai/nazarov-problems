Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): centroid, incentre and circumcentre of a convex body

First version 22 December 2026, 01:43 PT; final version 02:06 PT. Basis: `blind_statements_A.md` and the common rules only.

**Disclosure.** (1) Before I had read the rule against it, I listed the target folder once (01:00 PT). I saw the file names `constructor_A.md`, `MAIN_READY.txt`, `code_A`; I opened none of them. (2) In an earlier task of the same night (another problem) I had read a project note with one line saying that the planar bound $|g-o|\le0.4278\,R$ is due to Dutkevich (1976) and Scott (1989). It contains nothing about proofs or about $d\ge3$.

## 0. Verdicts

| claim | verdict | remark |
|---|---|---|
| Existence and uniqueness of $c_d$ | VALID | Section 1 |
| Theorem 1 (a)–(d), optimality | VALID | stronger: $d\langle g-i,v\rangle<(d-1)h_{K-i}(v)+r$ |
| Theorem 2, both bounds, optimality | VALID | stronger: $\lvert i-o\rvert\le R_1^2/R$ if $R\ge R_1:=\sqrt{(d-1)/(2d)}\operatorname{diam}K$ |
| Theorem 3, strictness for $d\ge3$ | VALID | strict also for $d=2$ if $\sigma>0$ |
| Theorem 3 (a), (b), optimality of $c_d$ | VALID | |
| Theorem 4, $c_d\le C_d\le\sqrt{(d-1)/(d+1)}$, $C_d=1-(1+o(1))/d$ | VALID | $c_d\ge1-\frac1d-3d^{-4/3}$ |
| Proposition 5 | VALID | |
| Proposition 6 | VALID | |

No correction of the statements is needed. All proofs below are complete.

**Notation.** $o=0$ or $i=0$ after a translation; $X$ is a uniformly distributed random point of $K$, so $g=\mathbb EX$; $\nu$ is the outer unit normal; $\kappa_d:=\frac1{(d-1)d(d+1)}$ is written $\kappa$.

## 1. Two tools

**Standard facts.** (F1) If $B(i,r)$ is a largest ball in $K$, there are unit vectors $u_1,\dots,u_m$ with $i+ru_j\in\partial K$ and $0\in\operatorname{conv}\{u_j\}$; the hyperplane through $i+ru_j$ with normal $u_j$ supports $K$. (F2) If $B(o,R)$ is the circumball, then $o\in\operatorname{conv}(K\cap\partial B(o,R))$, hence $o\in K$; by Carathéodory's theorem finitely many of these points suffice. (F3) If $p\in K$, then $X=p+\tau(Y-p)$ with $Y\in\partial K$, $\tau\in[0,1]$ independent, $\tau$ with density $d\,\tau^{d-1}$ (polar coordinates at $p$). So $\mathbb E\tau=\frac d{d+1}$, $\mathbb E\tau^2=\frac d{d+2}$. In particular the height of $g$ above the lowest point is at most $\frac d{d+1}$ of the width in that direction, with equality only for a cone whose apex is the only lowest point.

(F4) *Jung's theorem:* points $x_1,\dots,x_k\in\mathbb R^n$ with $|x_i-x_j|\le D$ lie in a ball of radius $\sqrt{\frac n{2(n+1)}}D$. (Proof: let $B(0,\rho')$ be their circumball; by (F2) and Carathéodory $0=\sum_{j\le n+1}\mu_jy_j$ with $y_j$ among the points, $|y_j|=\rho'$, $\mu_j\ge0$, $\sum\mu_j=1$. Take $l$ with $\mu_l\ge\frac1{n+1}$. Then $2\rho'^2=\sum_j\mu_j|y_j-y_l|^2\le(1-\mu_l)D^2$.)

(F5) *Minkowski's theorem on mixed volumes* (D. Hug, W. Weil, *A Course on Convex Geometry*, lecture notes, version of 24 January 2011, Theorem 3.3.5, looked up): for non-empty compact convex sets in $\mathbb R^n$ there are numbers $V(K_1,\dots,K_n)\ge0$, symmetric, linear in each argument for combinations with non-negative coefficients, monotone in each argument, with $V(K,\dots,K)=|K|$ and $|\sum_i\alpha_iK_i|=\sum_{i_1,\dots,i_n}\alpha_{i_1}\cdots\alpha_{i_n}V(K_{i_1},\dots,K_{i_n})$ for $\alpha_i\ge0$. This is the only theorem used beyond the list of black boxes; it enters in Theorem 3 only.

**Lemma 1 (cell field).** Let $Q\subset\mathbb R^n$ be a convex body, $n\ge1$, and let $q_1,\dots,q_m$ be distinct vectors of the same length $\rho>0$ with $0\in\operatorname{conv}\{q_j\}$. Put $N(x)=\max_j\langle x,q_j\rangle$, $Q_j=\{x\in Q:\langle x,q_j\rangle=N(x)\}$ and $y(x)=N(x)q_j$ on $Q_j$. Then $N\ge0$, and for every Lipschitz $F\ge0$ on $Q$
$$\int_{\partial Q}F\langle y,\nu\rangle\,dS\ \ge\ \int_Q\big(\rho^2F+\langle y,\nabla F\rangle\big)dx .$$
*Proof.* $\sum\lambda_j\langle x,q_j\rangle=0$ for suitable weights, so $N\ge0$. The $Q_j$ are convex and cover $Q$. For $j\ne k$, $Q_j\cap Q_k$ lies in a hyperplane, and triple intersections have codimension $2$, because three different points of a sphere are not collinear. On $Q_j$ the field $y(x)=\langle x,q_j\rangle q_j$ is linear with divergence $\rho^2$. Add the divergence theorem for $Fy$ over all $Q_j$. On $Q_j\cap Q_k$ the normal from $Q_j$ to $Q_k$ is $(q_k-q_j)/|q_k-q_j|$, so the two contributions add up to $-\int FN|q_k-q_j|\,dS\le0$. Hence $\int_Q\operatorname{div}(Fy)=\int_{\partial Q}F\langle y,\nu\rangle-\sum_{j<k}\int_{Q_j\cap Q_k}FN|q_j-q_k|\,dS$. $\square$

**The constant $c_d$.** With $\gamma=\frac{dh}{d+1}$, $0<h<1$, the equation says $\Psi_0(h)=0$ for
$$\Psi_0(h)=\int_h^1\Big(t-\frac{dh}{d+1}\Big)t^{d-2}\sqrt{1-t^2}\,dt-\kappa h^d .$$
$\Psi_0(0^+)>0>\Psi_0(1)$ and $\Psi_0'(h)=-\frac{h^{d-1}}{d+1}\sqrt{1-h^2}-\frac d{d+1}\int_h^1t^{d-2}\sqrt{1-t^2}dt-\kappa dh^{d-1}<0$. So there is exactly one root.

## 2. Theorem 1

Let $i=0$, $u_j$ as in (F1) (distinct), $N(x)=\max_j\langle x,u_j\rangle$, $y(x)=N(x)u_j$ on the cell of $u_j$. On $K$: $0\le N\le r$, so $y(x)\in[0,ru_j]\subset B(0,r)\subset K$. Since $y(x)\in K$, $\langle x-y(x),\nu(x)\rangle\ge0$ for almost all $x\in\partial K$. For Lipschitz $F\ge0$, Lemma 1 ($\rho=1$) and the divergence theorem for $Fx$ give
$$\int_K(F+\langle y,\nabla F\rangle)\le\int_{\partial K}F\langle y,\nu\rangle\le\int_{\partial K}F\langle x,\nu\rangle=\int_K(dF+\langle x,\nabla F\rangle),$$
$$\text{that is}\qquad\int_K\big[(d-1)F+\langle x-y(x),\nabla F\rangle\big]dx\ge0.\tag{2.1}$$
Take $F(x)=M-\langle x,v\rangle$, $M=h_K(v)$. Then $(d-1)(M-\langle g,v\rangle)-\langle g,v\rangle+\mathbb E\langle y(X),v\rangle\ge0$. As $|y(X)|=N(X)<r$ almost surely,
$$d\,\langle g,v\rangle<(d-1)M+r .$$
With $m=h_K(-v)\ge r$ and $d-1\ge1$ this gives $\langle g,v\rangle<\frac{d-1}d(M+m)=\frac{d-1}dw_K(v)$. The same for $-v$ proves (a).

(b), (c): take $v=(g-i)/|g-i|$ and $w_K(v)\le\operatorname{diam}K\le2R$. (d): $K$ contains a segment of length $\operatorname{diam}K$ and $\bar w$ is monotone, so $\gamma_d\operatorname{diam}K\le\bar w(K)$. If $g=i$ all claims are trivial.

**Optimality.** For small $\varepsilon>0$ let
$$K_\varepsilon=\{(t,y,z)\in\mathbb R\times\mathbb R^{d-2}\times\mathbb R:\ 0\le t\le1,\ |y|\le\varepsilon t,\ |z|\le\varepsilon^2(1-\varepsilon t)\}$$
(no $y$ if $d=2$). $K_\varepsilon$ is an intersection of half-spaces, so the radius of the largest ball with centre $(t,y,z)$ is the least distance to their boundaries. It is at most $\min\{\varepsilon t/\sqrt{1+\varepsilon^2},\ \varepsilon^2(1-\varepsilon t)/\sqrt{1+\varepsilon^6}\}$ (for $d=2$ the first number is replaced by $t$), with equality for $y=0,z=0$ as long as $t\le\frac12$. So the incentre is unique, $i=(t_0,0,0)$, $t_0\le2\varepsilon$. The density of $t$ under the uniform measure is proportional to $t^{d-2}(1-\varepsilon t)$, so $g\to\frac{d-1}de_1$ and $|g-i|\to\frac{d-1}d$. $K_\varepsilon$ converges to a segment of length $1$, so $w(e_1)$, $\operatorname{diam}$, $2R$ and $\bar w/\gamma_d$ tend to $1$. All four constants are optimal. $\square$

## 3. Theorem 2

Let $o=0$, $D=\operatorname{diam}K$, $R_1=\sqrt{\frac{d-1}{2d}}D$. $B(i,r)\subset B(0,R)$ gives $|i|\le R-r<R$. If $R\le R_1$ the second bound follows.

Let $R>R_1$. Take $p_1,\dots,p_m\in K$, $|p_j|=R$, $\mu_j>0$, $\sum\mu_j=1$, $\sum\mu_jp_j=0$. Let $n$ be a unit vector and $P$ the orthogonal projection onto $n^\perp$. By (F4) in dimension $d-1$ there is $c\in n^\perp$ with $|Pp_j-c|\le R_1$ for all $j$. Averaging, $\sum\mu_j|Pp_j|^2+|c|^2\le R_1^2$, so
$$\sum_j\mu_jt_j^2\ge R^2-R_1^2=:k,\qquad t_j=\langle p_j,n\rangle,\quad\sum\mu_jt_j=0 .$$
Let $a=\max t_j$, $-b=\min t_j$. From $(a-t_j)(b+t_j)\ge0$ we get $ab\ge\sum\mu_jt_j^2\ge k$, and $b\le R$, so $h_K(n)\ge a\ge k/R$. This holds for all $n$: $B(0,k/R)\subset K$ and $r\ge k/R$. Hence
$$|i-o|\le R-r\le R-\frac{R^2-R_1^2}R=\frac{R_1^2}R<R_1 .$$

**Optimality.** First bound: $\{(t,z)\in\mathbb R\times\mathbb R^{d-1}:0\le t\le1,|z|\le\varepsilon(1-\varepsilon t)\}$; the unique incentre tends to the end $t=0$, $o$ to the midpoint, $R\to\frac12$. Second bound: let $\Delta\subset\mathbb R^{d-1}$ be a regular simplex of edge $1$, $p$ a vertex, $e$ the unit vector from $p$ to its centre, $K=\{(x,z):x\in\Delta,\ |z|\le\varepsilon(1-\varepsilon\langle x-p,e\rangle)\}$. With $s=\langle x-p,e\rangle$ the mean of the distances of $x$ to the $d-1$ facets through $p$ is $c's$ with a constant $c'>0$, so the radius of a ball with centre $(x,z)$ is at most $\min\{c's,\varepsilon(1-\varepsilon s)/\sqrt{1+\varepsilon^4}\}$, with equality on the axis for small $s$. The unique incentre has $s=O(\varepsilon)$ and tends to $p$, $o$ tends to the centre of $\Delta$, $\operatorname{diam}K\to1$, so $|i-o|/\operatorname{diam}K\to\sqrt{\frac{d-1}{2d}}$ (circumradius of $\Delta$; for $d=2$, $\Delta=[0,1]$). $\square$

## 4. Theorem 3

Let $o=0$, $R=1$, $\gamma:=c_d$, $n=d-1$, $x=(x',t)$ with $t=\langle x,v\rangle$, $x'\in v^\perp=\mathbb R^n$; $K_t$ is the section at height $t$, $A(t)=|K_t|_n$, $T=h_K(v)\le1$, $R_t=\sqrt{1-t^2}$. Put $\rho=\sqrt{1-\sigma^2}$ and
$$h=\frac{(d+1)\gamma+\sigma}d,\qquad\text{that is}\quad h+\sigma=\frac{d+1}d(\gamma+\sigma).$$
We show $\int_K(t-\gamma)dx\le0$. Points below $t=-\sigma$ contribute negatively, so consider $K^+=K\cap\{t\ge-\sigma\}$ (if it has no interior the claim is trivial).

**Step 1: $\rho=0$ or $T\le h$.** By (F3) the centroid of $K^+$ has height at most $-\sigma+\frac d{d+1}(T+\sigma)$. If $T\le h$ this is $\le\gamma$; it is $<\gamma$ if $\rho>0$, because then $K^+$ has at least two lowest points. If $\rho=0$, then $\sigma=1$ and the height is $\le\frac{d-1}{d+1}<c_d$ (the last inequality follows from Step 5). From now on $\rho>0$ and $h<T\le1$.

**Step 2: sections.** Let $q_j=p_j'$. Then $|q_j|=\rho$, $\sum\lambda_jq_j=0$, and $C=\operatorname{conv}\{q_j\}\ni0$ satisfies $C\subset K_{-\sigma}$. For a convex body $Q\subset\mathbb R^n$ let $S(Q)=nV(Q,\dots,Q,C)$ with $n-1$ entries $Q$ (for $n=1$: the length of $C$). By (F5), for $0\le\theta\le1$,
$$|\theta Q+(1-\theta)C|\ge\theta^n|Q|+(1-\theta)\theta^{n-1}S(Q),\qquad S(\theta Q)=\theta^{n-1}S(Q),\qquad Q\subset Q'\Rightarrow S(Q)\le S(Q').$$
Moreover
$$S(Q)\ge\int_{\partial Q}h_C(\nu)\,dS\tag{4.0}$$
(in fact with equality, which is not needed). *Proof of (4.0).* Let $w:Q\to C$ be a Lipschitz map. For small $\varepsilon>0$ the map $x\mapsto x+\varepsilon w(x)$ is injective with values in $Q+\varepsilon C$, so $|Q+\varepsilon C|\ge\int_Q\det(I+\varepsilon Dw)=|Q|+\varepsilon\int_Q\operatorname{div}w+O(\varepsilon^2)$. On the other hand $|Q+\varepsilon C|=|Q|+\varepsilon S(Q)+O(\varepsilon^2)$. So $S(Q)\ge\int_{\partial Q}\langle w,\nu\rangle dS$. Every measurable $w:\partial Q\to C$ is an $L^1$ limit of such maps (approximate it by Lipschitz maps, extend them to $Q$, compose with the nearest-point map onto $C$). Choose for $w(x)$ a vertex of $C$ with $\langle w(x),\nu(x)\rangle=h_C(\nu(x))$. $\square$

**Lemma 2.** If $Q\subset B^n(0,\bar R)$ then $\int_{\partial Q}h_C(\nu)dS\ge\frac\rho{\bar R}|Q|$, with strict inequality if $n\ge2$. By (4.0) the same holds for $S(Q)$.
*Proof.* Lemma 1 with $F=1$: $\int_{\partial Q}\langle N(x)q_j,\nu\rangle dS\ge\rho^2|Q|$. Here $0\le N\le\rho\bar R$, so $\frac{N(x)}{\rho\bar R}q_j\in[0,q_j]\subset C$ and $\langle\frac N{\rho\bar R}q_j,\nu\rangle\le h_C(\nu)$. This gives the inequality. Let $n\ge2$ and suppose equality. Then $\frac N{\rho\bar R}\langle q_j,\nu\rangle=h_C(\nu)$ almost everywhere on $\partial Q$, and $N<\rho\bar R$ outside the finite set $\{\bar Rq_j/\rho\}$. If $\langle q_j,\nu\rangle>0$, the left side is $<\langle q_j,\nu\rangle\le h_C(\nu)$. So $\langle q_j,\nu\rangle\le0$ and $0\le h_C(\nu)\le0$ almost everywhere, and the integral is $0$, a contradiction. $\square$

**Step 3: two monotone quantities.** For $-\sigma<t<T$ put $\tau=t+\sigma$, $a(t)=A(t)/\tau^{d-2}$, $\beta(t)=S(K_t)/\tau^{d-2}$. For $-\sigma<t<s<T$ let $\theta=\frac{t+\sigma}{s+\sigma}$; convexity gives $K_t\supset\theta K_s+(1-\theta)C\supset\theta K_s$. With Step 2:
$$\beta(t)\ge\beta(s),\qquad a(t)\ge\theta a(s)+(1-\theta)\beta(s),\qquad a(s)\le\frac{R_s}\rho\beta(s).\tag{4.1}$$
Let $\beta=\beta(h)$; $\beta>0$ by Lemma 2, because $h<T$ and so $K_h$ has interior points. Then:
- for $h\le s<T$: $a(s)\le\frac{R_s}\rho\beta$, strictly if $d\ge3$;
- $e(t):=\frac{a(t)-\beta}\tau$ is non-increasing on $(-\sigma,h]$, because $a(t)-\beta\ge\theta a(s)+(1-\theta)\beta-\beta=\theta(a(s)-\beta)$ for $t<s\le h$.

**Step 4: integration.** Let $\tau_h=h+\sigma$ and $\bar\gamma=\gamma+\sigma=\frac d{d+1}\tau_h$. Then
$$\int_0^{\tau_h}(\tau-\bar\gamma)\tau^{d-1}d\tau=0,\qquad\int_0^{\tau_h}(\tau-\bar\gamma)\tau^{d-2}d\tau=-\kappa\tau_h^d.\tag{4.2}$$
As $A=\tau^{d-2}a=\beta\tau^{d-2}+\tau^{d-1}e$ and $e$ is non-increasing, (4.2) gives $\int_{-\sigma}^h(t-\gamma)A\,dt\le-\beta\kappa\tau_h^d+e(\gamma)\cdot0$. On $[h,T)$ we have $t>\gamma$. Together
$$\int_{K^+}(t-\gamma)dx\le\frac\beta\rho\Psi(\sigma),\qquad\Psi(\sigma)=\int_h^1(t-\gamma)(t+\sigma)^{d-2}\sqrt{1-t^2}\,dt-\kappa\rho(h+\sigma)^d,\tag{4.3}$$
strictly if $d\ge3$. For $\sigma=0$, $\Psi(0)=0$ by the definition of $c_d$. This proves the theorem for $\sigma=0$.

**Step 5: $\Psi(\sigma)<0$ for $\sigma>0$, $h<1$.** The condition $h<1$ means $\sigma<\sigma_0:=d-(d+1)c_d$.

*(i) $\sigma_0<\frac{2d+2}{3d+2}$,* equivalently $c_d>f_d:=\frac{3d^2-2}{(3d+2)(d+1)}$. Let $m_k=\int_0^1t^k\sqrt{1-t^2}dt$, $e_d=m_{d-1}/m_{d-2}$. The function $(\sqrt{1-t^2}-1)/t$ is decreasing, so the computation of Step 4 with $\sigma=0$, $a(t)=\sqrt{1-t^2}$, $\beta=1$ gives $\int_0^1(t-c_d)t^{d-2}\sqrt{1-t^2}dt\le\Psi(0)=0$, that is $c_d\ge e_d$. From $m_{k+2}=\frac{k+1}{k+4}m_k$ and $m_{d-2}^2\le m_{d-3}m_{d-1}$: $e_{d-1}e_d=\frac{d-2}{d+1}$ and $e_{d-1}\le e_d$, so $e_d^2\ge\frac{d-2}{d+1}$ for $d\ge3$. Now $(d-2)(d+1)(3d+2)^2-(3d^2-2)^2=3d^3-14d^2-28d-12>0$ for $d\ge7$. For $d=2,\dots,6$: $e_d=\frac4{3\pi},\frac{3\pi}{16},\frac{32}{15\pi},\frac{15\pi}{64},\frac{256}{105\pi}=0.4244,0.5890,0.6790,0.7363,0.7760$ and $f_d=0.4167,0.5682,0.6572,0.7157,0.7572$. (Also $f_d>\frac{d-1}{d+1}$, which was used in Step 1.)

*(ii) Derivative.* Let $X_\sigma(t)=\rho+(R_h-\rho)\frac\tau{\tau_h}$ for $-\sigma\le t\le h$ and $X_\sigma(t)=R_t$ for $h\le t\le1$. By (4.2), $\Psi(\sigma)=\int_{-\sigma}^1(t-\gamma)\tau^{d-2}X_\sigma dt$. In the derivative the dependence of $h$ on $\sigma$ contributes nothing: $\partial_hX_\sigma$ is a multiple of $\tau$ on $[-\sigma,h]$ and $0$ above, see (4.2). For fixed $h$, using $\rho'=-\sigma/\rho$, one finds $\partial_\sigma X_\sigma=-c\,(h-t)$ on $[-\sigma,h]$, $c=\frac1{\tau_h}\big(\frac\sigma\rho+\frac{\rho-R_h}{\tau_h}\big)$. So $\Psi'=T_1+T_2$ with
$$T_2=c\int_0^{\tau_h}(\bar\gamma-\tau)\tau^{d-2}(\tau_h-\tau)d\tau=c\kappa\tau_h^{d+1}=\kappa\tau_h^{d-1}\Big(\frac{\sigma\tau_h}\rho+\rho-R_h\Big),$$
$T_1=(d-2)\int_{-\sigma}^1(t-\gamma)\tau^{d-3}X_\sigma dt$ for $d\ge3$, and $T_1=-(\gamma+\sigma)\rho=-4\kappa\tau_h\rho$ for $d=2$ (moving end point). Let $d\ge3$ and suppose $\Psi(\sigma)\le0$. With $\frac{\tau-\bar\gamma}\tau=\frac{\tau-\bar\gamma}{\bar\gamma}-\frac{(\tau-\bar\gamma)^2}{\bar\gamma\tau}$,
$$T_1=\frac{d-2}{\bar\gamma}\Big(\Psi-\int_{-\sigma}^1(\tau-\bar\gamma)^2\tau^{d-3}X_\sigma dt\Big)\le-\frac{d-2}{\bar\gamma}\int_0^{\tau_h}(\tau-\bar\gamma)^2\tau^{d-3}\Big(\rho\big(1-\tfrac\tau{\tau_h}\big)+R_h\tfrac\tau{\tau_h}\Big)d\tau .$$
Since $\int_0^1(x-\frac d{d+1})^2x^{d-3}dx=\frac{d^2+d+2}{d(d-1)(d-2)(d+1)^2}$ and $\int_0^1(x-\frac d{d+1})^2x^{d-2}dx=\frac1{(d-1)(d+1)^2}$, the right side is $-\kappa\tau_h^{d-1}\big((3+\frac2d)\rho+(d-2)R_h\big)$. For $d=2$ this formula is exact. So for all $d\ge2$: if $\Psi(\sigma)\le0$, $0\le\sigma<\sigma_0$, then
$$\Psi'(\sigma)\le\kappa\tau_h^{d-1}\Big(\frac{\sigma\tau_h}\rho-\big(2+\tfrac2d\big)\rho-(d-1)R_h\Big)<0,$$
because $\tau_h<1+\sigma$, $\rho^2=(1-\sigma)(1+\sigma)$ and $\sigma<(2+\frac2d)(1-\sigma)$ by (i).

*(iii) Conclusion.* $\Psi(0)=0$ and $\Psi'(0)<0$. If $\Psi$ were positive somewhere on $(0,\sigma_0)$, let $\sigma_1>0$ be the infimum of such points. Then $\Psi\le0$ on $[0,\sigma_1]$, $\Psi(\sigma_1)=0$, so $\Psi'(\sigma_1)<0$ and $\Psi>0$ immediately to the left of $\sigma_1$, a contradiction. So $\Psi\le0$, then $\Psi'<0$, and $\Psi<0$ on $(0,\sigma_0)$. This proves Theorem 3, with strict inequality if $d\ge3$ or $\sigma>0$. $\square$

**(a)** Let $E=\operatorname{aff}P\ni0$ and $g\notin E$, $v=(g-P_Eg)/|g-P_Eg|$. Then $\langle p,v\rangle=0$ on $P$, and $0$ is a convex combination of points of $P$. Theorem 3 with $\sigma=0$ gives $\operatorname{dist}(g,E)=\langle g,v\rangle\le c_d$.

**(b)** Let $H$ be the half-turn about the line $\ell$. $H(K)=K$, so $H$ fixes $o$ and $g$, and $o,g\in\ell$. Let $g\ne o$, $v=(g-o)/|g-o|$. As $o\in\operatorname{conv}(K\cap\partial B)$, some $z\in K\cap\partial B$ has $\langle z-o,v\rangle=-\sigma R\le0$. $z$ and $Hz$ have the same height, and $\frac12(z+Hz)-o=-\sigma Rv$. Theorem 3 applies to $\{z,Hz\}$.

**Optimality of $c_d$ in (a) and (b).** Let $h=\frac{d+1}dc_d$, let $L\subset\mathbb R^2$ be the convex hull of $(\pm1,0)$ and $\{(x_1,t):x_1^2+t^2\le1,t\ge h\}$, and
$$K_\varepsilon=\{(x_1,y,t)\in\mathbb R\times\mathbb R^{d-2}\times\mathbb R:\ (x_1,t)\in L,\ |y|\le\varepsilon t\}\cap B(0,1).$$
$K_\varepsilon$ is a convex body in $B(0,1)$ that contains $\pm e_1$, so $o=0$, $R=1$; it is invariant under the half-turn about the $t$-axis. The section at height $t$ has volume $(1+o(1))\cdot2X_0(t)\cdot\omega_{d-2}(\varepsilon t)^{d-2}$, where $\omega_k$ is the volume of the unit ball of $\mathbb R^k$ and $X_0$ is from Step 5 with $\sigma=0$; by dominated convergence the height of $g$ tends to the centroid of the density $t^{d-2}X_0(t)$, which is $c_d$ because $\Psi(0)=0$. With $P=\{\pm e_1\}$ the distance in (a) is $|g|$. For $d=2$, $K=L$ attains $c_2$. $\square$

## 5. Theorem 4

Let $o=0$, $R=1$. By (F2), $0\in K$, and there are $p_j\in K$, $|p_j|=1$, $\lambda_j>0$, $\sum\lambda_j=1$, $\sum\lambda_jp_j=0$.

*Upper bound of $\mathbb E|X|^2$.* $0\in K$ gives $\langle x,\nu\rangle\ge0$ on $\partial K$, so $0\le\int_{\partial K}(1-|x|^2)\langle x,\nu\rangle dS=\int_K(d-(d+2)|x|^2)dx$, that is $\mathbb E|X|^2\le\frac d{d+2}$.

*Lower bound.* For $p\in K$, (F3) gives $\mathbb E|X-p|^2=\frac d{d+2}\mathbb E|Y-p|^2>\frac d{d+2}|\mathbb E(Y-p)|^2=\frac d{d+2}\big(\frac{d+1}d\big)^2|g-p|^2$; strict, since $Y$ is not constant. Take $p=p_j$ and average with $\lambda_j$:
$$1+\mathbb E|X|^2>\frac{(d+1)^2}{d(d+2)}\,(1+|g|^2).$$
Together $1+|g|^2<\frac{d(d+2)}{(d+1)^2}\cdot\frac{2(d+1)}{d+2}=\frac{2d}{d+1}$, so $|g|^2<\frac{d-1}{d+1}$. $\square$

*Consequences.* $C_d\ge c_d$ by the bodies $K_\varepsilon$ of Section 4. $C_d\le\sqrt{1-\frac2{d+1}}\le1-\frac1{d+1}$. For the lower bound let $0<h'<1$, $r'=\sqrt{1-h'^2}$, and let $a$ be linear on $[0,h']$ from $1$ to $r'$ and $a(t)=\sqrt{1-t^2}$ on $[h',1]$. $a$ is concave, so $(a-1)/t$ is non-increasing, and as in Step 5 (i) $c_d$ is at least the centroid of $t^{d-2}a(t)$, hence at least the centroid of its restriction to $[0,h']$. There $a=r'+(1-r')(1-t/h')$, and the mean of $h'-t$ is at most
$$\frac{r'\frac{h'^d}{(d-1)d}+(1-r')\frac{2h'^d}{(d-1)d(d+1)}}{r'\frac{h'^{d-1}}{d-1}}\le\frac1d+\frac2{r'd^2}.$$
With $1-h'=d^{-4/3}$ we have $r'\ge d^{-2/3}$ and $c_d\ge1-\frac1d-3d^{-4/3}$. So $c_d$ and $C_d$ are $1-(1+o(1))/d$. $\square$

## 6. Proposition 5

$\nabla h_K(u)\in K$ for almost all $u$, so the mean $s(K)$ is in $K$; with $i\in\operatorname{int}K$ this gives the strict trivial bound. Let $d\ge3$, $L>0$, $\Delta_L\subset\mathbb R^2$ the triangle with vertices $a=(0,0)$, $b_\pm=(\pm L,1)$, and
$$K=\{(x,s,z)\in\mathbb R\times\mathbb R\times\mathbb R^{d-2}:\ (x,s)\in\Delta_L,\ |z|\le\varepsilon(1-\varepsilon s)\},\qquad v=e_s,\quad w_K(v)=1 .$$
*Incentre.* The mean distance of $(x,s)$ to the two sides through $a$ is $c's$, $c'=L/\sqrt{1+L^2}$. As in Section 3 the radius of a ball with centre $(x,s,z)$ is at most $\min\{c's,\varepsilon(1-\varepsilon s)/\sqrt{1+\varepsilon^4}\}$, with equality on the axis for small $s$. The unique incentre has height $O(\varepsilon)$.
*Steiner point.* $s(\cdot)$ is continuous in the Hausdorff metric (second formula), so for $\varepsilon\to0$ it tends to $s(\Delta_L)$. For a polytope $s=\sum_p\sigma(N_p)p$, where $N_p$ is the normal cone of the vertex $p$ in the unit sphere. $h_{\Delta_L}(u)$ depends only on the projection of $u$ to the plane, whose direction is uniformly distributed, so $\sigma(N_p)$ is the outer angle divided by $2\pi$. The angle at $a$ is $2\arctan L$; so $\sigma(N_a)=\frac1\pi\arctan\frac1L$ and the height of $s(\Delta_L)$ is $1-\frac1\pi\arctan\frac1L$.
Letting $\varepsilon\to0$ and then $L\to\infty$, $\langle s(K)-i,v\rangle/w_K(v)\to1$. $\square$

## 7. Proposition 6

$\pm p\in L_h\subset B(0,1)$, so $o=0$, $R=1$; by symmetry $g$ is on the axis $\mathbb Ru$. Let $r=\sqrt{1-h^2}$. For $0\le t\le h$, $\theta=t/h$, the section is $(1-\theta)[-p,p]+\theta B^2(0,r)$, of area $\pi\theta^2r^2+4\theta(1-\theta)r$; above $h$ it is a disc of area $\pi(1-t^2)$. Integration gives
$$g(h)=\frac{\frac\pi4r^2+\frac13h^2r}{\frac{2\pi}3(1-h)+\frac23hr}.$$
$g(h)<0.58$ is equivalent (divide by $\sqrt{1-h}$; $0.58\cdot\frac23=0.38\overline6$) to
$$l(h):=\pi\sqrt{1-h}\,\big(\tfrac h4-0.136\overline6\big)<q(h):=h\sqrt{1+h}\,\big(0.38\overline6-\tfrac h3\big).$$
$q>0$ on $(0,1]$, and $l\le0$ for $h\le0.5466$. $l$ has its maximum $0.0923$ at $h=0.8489$ and decreases afterwards. $q'/q=\frac1h+\frac1{2(1+h)}-\frac1{1.16-h}$ changes sign once, from $+$ to $-$. So on $[0.5466,0.9]$: $q\ge\min(q(0.5466),q(0.9))>0.107>0.0923$; on $[0.9,0.95]$: $l\le l(0.9)=0.0878<0.0928=q(0.95)$; on $[0.95,1]$: $l\le l(0.95)=0.0709<0.0754=q(1)$. $g$ extends continuously to $[0,1]$ with $g(0)=\frac38$, $g(1)=\frac12$, so the supremum is the maximum over a compact interval and is $<0.58$. By Step 5 (i), $c_3\ge e_3=\frac{3\pi}{16}>0.589$. $\square$

## 8. Numerical checks

Floating point; used as tests only, no proof above depends on them. Code in `code_blind_A/`.

- `constants.py`: $c_2,c_3,c_4,c_5,c_{10}=0.4278734,\,0.5970825,\,0.6896416,\,0.7481239,\,0.8719470$, in agreement with the statement; $c_d>e_d>f_d$ for $d=2,\dots,12,20,50,100,300$; $\Psi<0$ on a grid of $(0,\sigma_0)$ for $d=2,3,4,6,10,30$; maximum of $g(h)$ in Proposition 6: $0.56692$ at $h=0.9115$.
- `check_formulas.py`: (4.2), the formulas for $T_1$, $T_2$, $\partial_\sigma X_\sigma$, the bound of $\Psi'$, the second moments and the polynomial of Step 5 (i), and the lower bound for $c_d$ in Section 5: all confirmed.
- `test_random.py`: 5319 polytopes in dimensions 2 to 5 (hulls of random points, simplices, needles, cones, the wedges of Section 2, the prisms of Section 3, caps); centroid from a triangulation, incentre by linear programming, circumball by Welzl's algorithm; no run failed. Largest quotient left side / right side:

| $d$ | Thm 1 (a) | (b) | (c) | Thm 2, $R$ | Thm 2, diam | Thm 4 |
|---|---|---|---|---|---|---|
| 2 | 0.992 | 0.992 | 0.992 | 0.995 | 0.995 | 0.729 (cap) |
| 3 | 0.988 | 0.912 | 0.911 | 0.989 | 0.989 | 0.701 (cone) |
| 4 | 0.987 | 0.922 | 0.920 | 0.987 | 0.987 | 0.769 (cone) |
| 5 | 0.983 | 0.926 | 0.922 | 0.984 | 0.984 | 0.812 (cone) |

  The stronger inequality of Theorem 1 was never violated. For the case $R>R_1$ of Theorem 2, which is rare in these families if $d\ge3$, 400 further simplices with $R>R_1$ were tested: $R(R-r)/R_1^2\le0.665,\,0.749,\,0.800,\,0.833$ for $d=2,\dots,5$ (regular simplices have $\frac d{d+1}$); it must be $\le1$. Theorem 1 (d) follows from (b) and was not tested separately.
- `test_contact.py`, Theorem 3 with random contact points (630 bodies): largest (height of $g$)$/c_d$ $=0.990,\,0.763,\,0.537$ for $d=2,3,4$. Hill climbing for $d=3$, $\sigma=0$: up to $0.984$ for $P=\{\pm e_1\}$ and $0.715$ for an equilateral triangle $P$. The bodies $K_\varepsilon$ of Section 4 with $\varepsilon=0.3,\,0.1,\,0.03,\,0.01$: $0.958,\,0.995,\,0.9995,\,0.9999$ for $d=3$ and for $d=4$; the analogous bodies with $\sigma=0.05,\,0.2,\,0.4$, $\varepsilon=0.01$: $0.969,\,0.874,\,0.734$ ($d=3$) and $0.979,\,0.915,\,0.813$ ($d=4$). Lemma 2: smallest quotient $1.297$ ($n=2$), $2.135$ ($n=3$).

**Two defects of my tests, both repaired.** (1) The first run reported the quotient $1.347$ for Theorem 4 in the family "cones, $d=2$". The generator had produced triangles with two equal base points, that is, bodies of area $0$. Genuine triangles give at most $0.577$. (2) The generator of contact sets waited for three random vectors of $\mathbb R^3$ to be coplanar and did not terminate; such sets are now drawn in a random plane.

## 9. Literature (searched 01:45–02:05 PT, after Sections 1–7 had been saved)

Web search, the arXiv interface (last query 02:04 PT), zbMATH, lists of citing papers. No search showed text from a copy of this repository.

- **Centroid and circumcentre, plane: known.** Yu. G. Dutkevich, Mat. Zametki 19 (1976), 161–164 (Math. Notes 19 (1976), 97–99) and P. R. Scott, Quart. J. Math. Oxford (2) 40 (1989), 111–117, proved the sharp bound $|g-o|\le\frac{2z}3R$, $2z\arccos z+z^2=2\sqrt{1-z^2}$, for all planar convex bodies, with a truncated half-disc as the only extremal body. For $d=2$ the equation of $c_2$ with $h=z$ is the same equation, so $c_2=\frac{2z}3=0.427873\ldots$ and $C_2=c_2$. (I saw the abstract of the first paper and the statement as quoted in an appendix of S. S. Dragomir and G. Keady, report of 1998 on Hadamard's inequality and the torsion problem; not the two proofs.) Relative to the diameter: H. G. Eggleston, Compositio Math. 21 (1969), 125–136.
- **Centroid and circumcentre, $d\ge3$:** no result found. The paper arXiv:2305.15646 (Discrete Comput. Geom. 73 (2025), 1016–1036), on the centroids of a planar body and of its boundary, quotes only planar results for this pair and says that many natural questions of this type are open even in the plane. The question of that paper was solved in all dimensions very recently (arXiv:2611.11635, 8 November 2026); that paper does not mention incentre or circumcentre.
- **Centroid and incentre; Steiner point and incentre:** nothing found, in any dimension. Related, but different: the centroid and the centre of the John or Löwner ellipsoid are at distance at most $1-\frac2{d+1}$ times the chord through them (E. Safronenko, arXiv:1908.01058, after O. Mordhost), and arXiv:1605.06881 compares the centroid with multiples of the John ellipsoid. (One automatic summary of a search claimed $|g-i|\le\frac{d-1}d\,r$ without a source. This is false: see the wedges of Section 2.)
- **Incentre and circumcentre:** $|i-o|\le R-r$ is standard; for triangles and tetrahedra there are the relations of Euler and of Grace and Danielsson. A bound relative to the diameter was not found. Close to the proof of Theorem 2 are sharp lower bounds of $r$ in terms of $\operatorname{diam}$ and $R$: L. Santaló (1961) for $d=2$, R. Brandenberg, B. González Merino and M. Runge, arXiv:2509.05028, for $d=3$; according to arXiv:2606.15823 the sharp bound is unknown for $d\ge4$. Theorem 2 needs only the simple bound $r\ge(R^2-R_1^2)/R$ of Section 3.
- M. Baronti, E. Casini and P. L. Papini, Geom. Dedicata 68 (1997), 157–168, compare centres of finite sets in normed spaces; this is a different question.

**Verdict.** Known: the planar case of the pair $(g,o)$ relative to $R$, that is Theorem 3 (b) and the value of $C_d$ for $d=2$. Theorems 1 and 2, Theorems 3 and 4 for $d\ge3$, and Propositions 5 and 6 were not found.
