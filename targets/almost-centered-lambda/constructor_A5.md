Curated by Paata Ivanisvili

# N029, question (b), the endpoint $p=\frac n{n-2}$ for balls: a flux inequality for all functions, and the exact order $\lambda$ on radial non-increasing functions

Problem: N029 (Ivanisvili--Jaye--Nazarov 2017, §1.1). Role: constructor A, eighteenth pass, 22 December 2026. Fifth file of this target.

**Status: PARTIAL (constructor's claim; not yet audited).** For balls, $n\ge3$, $p_0=\frac n{n-2}$, the first file has $c\lambda^2\le\varepsilon^*(n,p_0,\lambda)\le C\lambda$.
- [proved] A pointwise "flux" inequality for every $f$ and every $\lambda\in[0,1]$ (Theorem 1), and a quantitative form of the fact that $M_0$ has no fixed point in $L^{p_0}$ (Corollary 2).
- [proved] On radial non-increasing functions the order is exactly $\lambda$ (Theorem 3). The test functions of the first file belong to this class; so no function of this class can improve the upper bound $C\lambda$.
- **Not proved:** the order for all $f\in L^{p_0}$. We expect $\lambda$. The missing step is stated in §5.

## 1. Statements

$K=B$ is the unit ball of $\mathbb R^n$, $n\ge3$, $p_0=\frac n{n-2}$, $q=p_0-1=\frac2{n-2}$; $C,c>0$ depend only on $n$. For $0\le f\in L^{p_0}(\mathbb R^n)$ and $0\le\lambda\le1$ let $F=M_\lambda f$, $g=F-f\ge0$ a.e., and
$$b(x,r)=\frac1{|\mathbb S^{n-1}|}\int_{r/e<|y-x|<r}\frac{f(y)}{|y-x|^2}\,dy .$$
So $b(x,r)$ is comparable with $r^{n-2}$ times the mean of $f$ over the shell; for $f=a|y-x|^{2-n}$ it is equal to $a$ for all $r$.

> **Theorem 1.** There are $\lambda_0\in(0,1]$ and, for $0\le\lambda\le\lambda_0$, a number $\beta=\beta(\lambda)$ with $c\lambda\le\beta\le C\lambda$, such that for all $x\in\mathbb R^n$, $r>0$, $R\ge e^2r$
> $$b(x,er)\le C\Bigl(\frac rR\Bigr)^\beta b(x,R)+C\int_{r<|y-x|<R}\frac{g(y)}{|y-x|^2}\Bigl(\frac r{|y-x|}\Bigr)^\beta dy .$$

> **Corollary 2** ($\lambda=0$). $\displaystyle\sup_{x\in\mathbb R^n,\,r>0}\Bigl(r^{n-2}\,\frac1{|B(x,r)|}\int_{B(x,r)}f\Bigr)^{p_0}\le C\bigl(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0}\bigr)$ for all $0\le f\in L^{p_0}(\mathbb R^n)$.

> **Theorem 3.** If $f\in L^{p_0}(\mathbb R^n)$ is radial, non-negative and non-increasing in $|x|$, then $\|M_\lambda f\|_{p_0}^{p_0}\ge(1+c\lambda)\|f\|_{p_0}^{p_0}$ for $0\le\lambda\le1$. Consequently the best constant for this class is $1+\varepsilon$ with $c'\lambda\le\varepsilon\le(1+\lambda)^n-1$.

## 2. Proof of Theorem 1

Let $x=0$, $\epsilon=\frac14$. For $y\ne0$ take the ball with centre $(1-\lambda\epsilon)y$ and radius $\epsilon|y|$; its centre has distance $\lambda\epsilon|y|$ from $y$, so it is admissible: the mean of $f$ over it is at most $F(y)=f(y)+g(y)$ for a.e. $y$. Take the mean over the sphere $|y|=\varrho$. With the spherical means $\bar f,\bar g$, a unit vector $e$, and a point $U$ uniformly distributed in $B$,
$$E\,\bar f(\varrho e^{u})\le\bar f(\varrho)+\bar g(\varrho),\qquad u=\log|(1-\lambda\epsilon)e+\epsilon U|\in(-1,1)\quad\text{(a.e. }\varrho>0).$$
Put $h(\ell)=e^{(n-2)\ell}\bar f(e^\ell)$ and $\gamma(\ell)=e^{(n-2)\ell}\bar g(e^\ell)$. Then $h(\ell)+\gamma(\ell)\ge E[e^{-(n-2)u}h(\ell+u)]$. Multiply by a bounded function $\psi\ge0$ with compact support and integrate:
$$\int h\,\mathsf L\psi\,d\ell+\int\psi\gamma\,d\ell\ge0,\qquad\mathsf L\psi(\ell)=\psi(\ell)-E\bigl[e^{-(n-2)u}\psi(\ell-u)\bigr].\tag{2.1}$$
*Exponentials.* $\mathsf L$ multiplies $e^{-a\ell}$ by $1-z(a)$ with $z(a)=E|(1-\lambda\epsilon)e+\epsilon U|^{a-(n-2)}$, a convex function of $a$. The ball $(1-\lambda\epsilon)e+\epsilon B$ does not contain $0$ and $|\cdot|^{2-n}$ is harmonic outside $0$, so $z(0)=(1-\lambda\epsilon)^{2-n}=:1+\kappa$, $\kappa\approx\lambda$, and $z(n-2)=1$. For $\lambda=0$, $z(0)=z(n-2)=1$ and $z$ is not constant; so $z(a_1)<1$ for $a_1=\frac{n-2}2$, and by continuity $z(a_1)\le1-c$ for $\lambda\le\lambda_0$, where $\lambda_0>0$ and $c>0$ depend only on $n$ (this condition is the only restriction on $\lambda$). Hence there is $\beta\in[0,a_1)$ with $z(\beta)=1$ ($\beta=0$ if $\lambda=0$). Convexity on $[0,a_1]$ gives $\beta\le\frac{\kappa a_1}{\kappa+c}\le C\lambda$, and $|z'(0)|\le C$ gives $\beta\ge c\kappa\ge c\lambda$.

*The test function.* Let $t=\ell-\log r$, $T=\log\frac Rr\ge2$, $\psi_1=e^{-\beta t}-e^{-a_1t}$ (positive for $t>0$, negative for $t<0$), and $\psi=\psi_1\mathbf 1_{0<t<T}$. Then:
- for $0<t<T-1$: $\ \mathsf L\psi\le\psi_1(t)-E[e^{-(n-2)u}\psi_1(t-u)]=-(1-z(a_1))e^{-a_1t}\le-c\,e^{-a_1t}$, because the values $\psi_1(t-u)$ that were replaced by $0$ are negative;
- for $T-1\le t<T$: $\ \mathsf L\psi\le\psi\le e^{-\beta t}\le C(r/R)^\beta$;
- for other $t$: $\ \mathsf L\psi\le0$, since $\psi=0$ there.

Insert this in (2.1): $c\int_{0<t<1}h\,d\ell\le C(r/R)^\beta\int_{T-1<t<T}h\,d\ell+\int_{0<t<T}e^{-\beta t}\gamma\,d\ell$. Now $\int_{0<t<1}h\,d\ell=b(0,er)$, $\int_{T-1<t<T}h\,d\ell=b(0,R)$, and $\gamma\,d\ell=\bar g(\varrho)\varrho^{n-3}d\varrho$ corresponds to $|\mathbb S^{n-1}|^{-1}g(y)|y|^{-2}dy$. ∎

## 3. A consequence, and proof of Corollary 2

**Lemma 4.** Let $0\le\lambda\le\lambda_0$, $0\le f\in L^{p_0}$. For all $x$ and $r>0$: $\ b(x,er)^{p_0}\le C\int_{|y-x|>r}g\,F^q\bigl(\frac r{|y-x|}\bigr)^\beta dy$.

*Proof.* Let $x=0$, $b(r)=b(0,r)$, $b(er)>0$, and let $C_1\ge1$ be the constant of Theorem 1. By Hölder's inequality $b(R)\le C\|f\mathbf 1_{\{R/e<|y|<R\}}\|_{p_0}\to0$ as $R\to\infty$, and $b$ is continuous. Let $R$ be the smallest number $\ge e^2r$ with $b(R)\le\frac{b(er)}{2C_1}$. Theorem 1 gives $b(er)\le2C_1\int_{r<|y|<R}g|y|^{-2}(\frac r{|y|})^\beta dy$. For these $y$ we have
$$F(y)\ge c\,|y|^{2-n}\,b(er).\tag{3.1}$$
Indeed the ball $B(y,4|y|)$ contains $B(0,3|y|)$. If $|y|\le e^2r$, use the shell $r<|z|<er$, on which $\int f\ge cr^2b(er)$; if $e^2r<|y|<R$, use the shell $|y|/e<|z|<|y|$, on which $\int f\ge c|y|^2b(|y|)\ge c|y|^2b(er)$. As $(n-2)q=2$, (3.1) says $|y|^{-2}b(er)^q\le CF(y)^q$. Multiply the inequality for $b(er)$ by $b(er)^q$. ∎

*Corollary 2.* For $F\ge f\ge0$ and $g=F-f$ we have $F^{p_0}-f^{p_0}\ge gF^q$, since $F^{p_0}-f^{p_0}-gF^q=f(F^q-f^q)\ge0$. So Lemma 4 with $\lambda=\beta=0$ gives $b(x,r)^{p_0}\le C\int gF^q\le C(\|M_0f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0})$. Finally $r^{n-2}|B(x,r)|^{-1}\int_{B(x,r)}f=c\sum_{j\ge0}\int_{B(x,e^{-j}r)\setminus B(x,e^{-j-1}r)}r^{-2}f\le C\sum_je^{-2j}b(x,e^{-j}r)\le C\sup_\varrho b(x,\varrho)$. ∎

## 4. Proof of Theorem 3

$M_\lambda f$ increases with $\lambda$, so we may assume $0<\lambda\le\lambda_0$. Let $f$ be radial and non-increasing, $b(r)=b(0,r)$, $h(\ell)=e^{(n-2)\ell}f(e^\ell)$. Integrate Lemma 4 ($x=0$) over $\frac{dr}r$:
$$\int_0^\infty b(er)^{p_0}\frac{dr}r\le C\int gF^q\Bigl(\int_0^{|y|}\Bigl(\frac r{|y|}\Bigr)^\beta\frac{dr}r\Bigr)dy=\frac C\beta\int gF^q\,dy\le\frac C\lambda\bigl(\|M_\lambda f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0}\bigr).$$
Since $f$ is non-increasing, $h(\ell)\ge e^{-(n-2)}h(\log(er))$ for $\log r<\ell<\log(er)$, so $b(er)\ge c\,h(\log(er))$. Finally $h^{p_0}d\ell=\varrho^nf(\varrho)^{p_0}\frac{d\varrho}\varrho$, so $\int h^{p_0}d\ell=|\mathbb S^{n-1}|^{-1}\|f\|_{p_0}^{p_0}$. This proves the lower bound. The upper bound: first file, §6, with $f=\min(1,|x|^{-(n-2+\tau)})$, $\tau\to0$. ∎

## 5. What is missing for general $f$

Let $\mathcal G=\int gF^q\le\|M_\lambda f\|_{p_0}^{p_0}-\|f\|_{p_0}^{p_0}$. Lemma 4 controls each "pole" of $f$ separately. If $f$ has many poles with fluxes $a_1,a_2,\dots$ inside a ball of radius $R$, which merge at larger scales, one needs that the fluxes add up:
> **Missing step (additivity of fluxes).** If $B(x_i,r_i)\subset B(x,R)$ are disjoint balls in which $f$ has fluxes $a_i$ of its own (that is, $f$ drops by a fixed factor from $B(x_i,r_i)$ to a fixed multiple of it), then $\sum_ia_i\le C\,R^{n-2}\frac1{|B(x,2R)|}\int_{B(x,2R)}f$ plus an error that is controlled by $g$ near the $x_i$, summed over all scales without a logarithmic loss.

For superharmonic $f$ this is the additivity of the Riesz measure. With it, the argument of §4 along each pole and a summation over the merging tree would give $\mathcal G\ge c\lambda\|f\|_{p_0}^{p_0}$ for all $f$. We do not have a complete proof, and we have no example that suggests a smaller order. So the order at the endpoint for all $f$ stays open between $\lambda^2$ and $\lambda$.

## 6. Sanity checks

1. $f=a|y|^{2-n}$ on $r_0<|y|<R_0$, zero elsewhere, $\lambda=0$: $b=a$ inside, and $g\approx a|y|^{2-n}$ only for $|y|\approx R_0$ (and near $|y|=r_0$). Lemma 4 for $r_0<r<R_0$ says $a^{p_0}\le C\int_{|y|\approx R_0}gF^q\approx a^{p_0}$: the right order.
2. The same $f$ with $\lambda>0$, $\log\frac{R_0}{r_0}\gg\frac1\lambda$: $\|f\|_{p_0}^{p_0}\approx a^{p_0}\log\frac{R_0}{r_0}$ and the gain is $\approx\lambda$ times this. Theorem 3 is attained.
3. Superharmonic $f$, $\lambda=0$: $g=0$, so Corollary 2 gives $f=0$: no fixed point of $M_0$ in $L^{p_0}$ (Korry).
4. Numerical test of Theorem 1 (evidence only; `code_A/flux_check.py`, output in `code_A/flux_check_output.txt`): $n=3$, ten random radial $f$, for each $\lambda$ the same ten. The largest ratio of the two sides without $C$ is 3.3, 4.2, 6.3, 9.9, 15.3 for $\lambda=0,\ 0.0025,\ 0.005,\ 0.0075,\ 0.01$. This growth is the one of the constant in the proof, $C\approx(1-z(a_1))^{-1}$: the ratio times $1-z(a_1)$ stays between 0.0051 and 0.0064. For $n=3$ and the radius $|y|/4$ one has $1-z(a_1)>0$ only for $\lambda<0.0125$, so $\lambda_0$ is small, and $\beta\approx39\lambda$ there.

## 7. Steps to attack hardest

1. §2: the sign of $\mathsf L\psi$ for $0<t<1$, where some values $\psi_1(t-u)$ with $t-u<0$ are replaced by $0$; the root $\beta$ of $z(\beta)=1$ and its size.
2. §3: (3.1) in the whole range $r<|y|<R$, and the choice of $R$.

*Literature:* Corollary 2 and Theorems 1, 3 were not found in the literature (searches of 22 December 2026, see the first file). Theorem 1 is a discrete version of the monotonicity of the flux of a superharmonic function through spheres.

## Errata after the audit

22 December 2026, 06:36 PT. Hostile audit (`audit_hostile_A5.md`) and blind reconstruction (`blind_reconstruction_A5.md`, level 1): Theorem 1, Lemma 4, Corollary 2 and Theorem 3 are VALID. No change in a proof is needed.
- E1 (cosmetic). §6, item 4: for $n=3$ the number $1-z(a_1)$ vanishes at $\lambda=0.0127$, not $0.0125$. Nothing depends on it.
- E2 (remark of the blind reconstruction). In Theorem 1 one may take $\lambda_0=1$: for $\lambda_0<\lambda\le1$ use $\beta(\lambda_0)$, since $g$ increases with $\lambda$.
- E3. The status line "not yet audited" refers to the time of writing. The result is item (xv) of the sheet N029.
- E4 (22 December 2026, 09:39 PT). §5: for n = 3 the missing step is proved in `constructor_A6.md` (Lemma B there), and the order is λ for all f. For n ≥ 4 the last sentence of §5 stays true.
- E5 (22 December 2026, 11:27 PT). §5 and E4: the order at the endpoint is λ for all f and every n ≥ 3, `constructor_A7.md`.
