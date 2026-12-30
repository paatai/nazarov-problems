Curated by Paata Ivanisvili

# Blind reconstruction: dual Bargmann-type norm and heat smoothing

Input: only EX/blind_inputs/n213_W_blind_statements.md (md5 06d2d40c91375f86274b409c668420a4). Level 1: no key lemma was asked for, no other file about the problem was opened. Started 30 December 2026, 06:59 PT; last change 07:23 PT.

| Statement | State | Where | Written (PT) |
|---|---|---|---|
| 1. $\sigma\mapsto\log N^*_\sigma(f)$ is convex, $1<r<2$, all $n$ | **PROVED** | section 5, Appendix A | 07:18, corrected 07:22 |
| 2. $N^*_\sigma\le1$; $N^*_\sigma\ge1-\frac p2k\sigma-\frac{p^2}8A_f\sigma^2$ for all $\sigma>0$; $N^*_\sigma\le C_fe^{-\frac r2d\sigma}$ | **PROVED** (explicit constants $A_f=\sum\lvert m\rvert^4\lvert\hat f(m)\rvert$, $C_f=\sum\lvert\hat f(m)\rvert$) | section 2 | 07:14 |
| 3. Torus: $k\ge\frac d{p-1}\int\lvert f\rvert^p$ and $\lVert e^{t\Delta}f\rVert_p\le e^{-dt/(p-1)}\lVert f\rVert_p$, $p\ge2$ | **PROVED** (from 1 and 2) | section 3 | 07:14 |
| 4. Gauss space, rate $d/(p-1)$, $p\ge2$ | **PROVED** (from 3) | section 4 | 07:15 |

No statement had to be changed.

## 0. Main idea
- *Statement 2.* $N_\sigma\big(e^{\frac p2\sigma\Delta}G\big)\le\|G\|_{L^r(\mathbb T^n)}$ for every trigonometric polynomial $G$ (the left side is non-increasing in $\sigma$). By duality $\|e^{\frac p2\sigma\Delta}f\|_p\le N^*_\sigma(f)\le\|f\|_p$.
- *Statement 3.* A convex function that is $\le0$ and $\le C-\frac r2d\sigma$ is $\le-\frac r2d\sigma$. *Statement 4.* Central limit theorem.
- *Statement 1.* Let $K$ be extremal for $\sigma_0$. For the weight $w=\gamma_\sigma$ (or a regularised one) and a holomorphic direction $H$ consider $\Phi(t)=\iint|K+tH|^rw_{\sigma_0+\operatorname{Re}t}$, $t\in\mathbb C$. An exact computation gives $\partial_t\partial_{\bar t}\Phi(0)=\frac{r^2}4(\|H+\mathcal V\|^2-B)$ in $L^2(|K|^{r-2}w)$ with an explicit smooth $\mathcal V$, and $B$ is exactly the right side of Hörmander's $L^2$ estimate for $\bar\partial u=\bar\partial\mathcal V$ with the weight $|K|^{r-2}w$ (here $r\le2$ is used). So $H=u-\mathcal V$ gives $\partial_t\partial_{\bar t}\Phi(0)\le0$, and this is the sub-mean-value inequality for $\log N^*$ at $\sigma_0$. The regularised weight makes the space of admissible $K$ finite-dimensional, so that extremals exist and nothing is lost at infinity.

## 1. Notation and preliminaries

**1.1 Notation.** $z=y+i\eta$, $X=\mathbb T^n\times\mathbb R^n=\mathbb C^n/2\pi\mathbb Z^n$ with measure $dy\,d\eta$ ($dy$ normalised); $\iint$ is the integral over $X$. $\partial_j=\frac12(\partial_{y_j}-i\partial_{\eta_j})$, $\bar\partial_j=\frac12(\partial_{y_j}+i\partial_{\eta_j})$. $\mathcal O$ = entire functions, $2\pi$-periodic in the real directions; for $K\in\mathcal O$, $\partial_jK$ is the complex derivative, $\partial_{y_j}K=\partial_jK$, and $|\partial K|^2=\sum_j|\partial_jK|^2$. For a function $w(\eta)$ write $w_j,w_{jl}$ for its $\eta$-derivatives; then
$$\partial_jw=-\tfrac i2w_j,\qquad \bar\partial_jw=\tfrac i2w_j,\qquad \partial_j\bar\partial_lw=\tfrac14w_{jl}.\tag{1.1}$$
$e_m(z)=e^{im\cdot z}$, $m\in\mathbb Z^n$; $|e_m(y+i\eta)|=e^{-m\cdot\eta}$. Trigonometric polynomials are also regarded as elements of $\mathcal O$. $|\eta|_1=\sum|\eta_j|$. Always $1<r<2$, $p=r/(r-1)>2$. The zero set of $K\in\mathcal O$, $K\not\equiv0$, is a null set of $X$; functions like $|K|^{r-2}|\partial K|^2$ are defined outside it.

**1.2 Fourier coefficients.** For $K\in\mathcal O$ the number $\hat K(m)=e^{m\cdot\eta}\int K(y+i\eta)e^{-im\cdot y}dy=\int (Ke_{-m})(y+i\eta)dy$ does not depend on $\eta$, because $\partial_{\eta_j}(Ke_{-m})=i\partial_{y_j}(Ke_{-m})$ has integral $0$ over $\mathbb T^n$. By Hölder
$$|\hat K(m)|\,e^{-m\cdot\eta}\le\Big(\int|K(y+i\eta)|^rdy\Big)^{1/r}\quad(\eta\in\mathbb R^n).\tag{1.2}$$
$K=\sum\hat K(m)e_m$ (Laurent series in $e^{iz_j}$), and $\int fK\,dy=\sum_m\hat f(m)\hat K(-m)$ for a trigonometric polynomial $f$.

**1.3 Lemma (derivatives of $|K|^r$).** Let $K\in\mathcal O$, $K\not\equiv0$, $\epsilon\in(0,1]$, $U_\epsilon=(|K|^2+\epsilon)^{r/2}$. Then $\partial_j\bar\partial_lU_\epsilon=c_\epsilon\,\partial_jK\,\overline{\partial_lK}$ with $c_\epsilon=\frac r2(|K|^2+\epsilon)^{r/2-2}(\frac r2|K|^2+\epsilon)$, and $0<c_\epsilon\le\frac r2|K|^{r-2}$, $c_\epsilon\to\frac{r^2}4|K|^{r-2}$ outside the zero set. Consequently $|K|^{r-2}|\partial K|^2\in L^1_{loc}(X)$ and for every $\chi\in C_c^\infty(\mathbb R^n)$
$$\iint|K|^r\chi_{jl}(\eta)=r^2\iint|K|^{r-2}\partial_jK\,\overline{\partial_lK}\,\chi(\eta).\tag{1.3}$$
*Proof.* $\bar\partial_lU_\epsilon=\frac r2(|K|^2+\epsilon)^{r/2-1}K\overline{\partial_lK}$; one more derivative gives $c_\epsilon$. Since $r\le2$, $c_\epsilon\le\frac r2(|K|^2+\epsilon)^{r/2-1}\le\frac r2|K|^{r-2}$. Integrating by parts twice and using (1.1), $\iint c_\epsilon\partial_jK\overline{\partial_lK}\chi=\frac14\iint U_\epsilon\chi_{jl}$. For $\chi\ge0$, $j=l$, summed over $j$, the right side is bounded for $\epsilon\le1$, so Fatou gives $\iint|K|^{r-2}|\partial K|^2\chi<\infty$. Then dominated convergence ($\epsilon\to0$) gives (1.3). ∎

**1.4 Lemma (convexity).** For $K\in\mathcal O$ the function $J_K(\eta)=\int_{\mathbb T^n}|K(y+i\eta)|^rdy$ is convex on $\mathbb R^n$. Hence for every even probability density $\lambda$ on $\mathbb R^n$ and every $\eta$
$$J_K(\eta)\le\int J_K(\eta+s)\lambda(s)\,ds.\tag{1.4}$$
*Proof.* $J_K$ is continuous. For $\xi\in\mathbb R^n$ and $0\le\chi\in C_c^\infty(\mathbb R^n)$, (1.3) gives $\int J_K\,\partial_\xi^2\chi\,d\eta=\sum_{jl}\xi_j\xi_l\iint|K|^r\chi_{jl}=r^2\iint|K|^{r-2}|\sum_j\xi_j\partial_jK|^2\chi\ge0$. So all second directional derivatives of the continuous function $J_K$ are $\ge0$ in the sense of distributions, and $J_K$ is convex (mollify: the smooth functions $J_K*\kappa_\delta$ have a non-negative Hessian and converge to $J_K$ locally uniformly). (1.4): $J_K(\eta)\le\frac12(J_K(\eta+s)+J_K(\eta-s))$; integrate against $\lambda$ (the right side may be $+\infty$). ∎

**1.5 Lemma (trigonometric polynomials suffice).** For every trigonometric polynomial $f$ and $\sigma>0$
$$N^*_\sigma(f)=\sup\Big\{\frac{|\int fK|}{N_\sigma(K)}:\ K\ne0\text{ a trigonometric polynomial}\Big\}.\tag{1.5}$$
*Proof.* Let $K\in\mathcal O$, $N_\sigma(K)\le1$, and let $F_R\ge0$ be the product Fejér kernel, $\hat F_R(m)=\prod_j(1-|m_j|/R)_+$, $\int F_R=1$. Put $K_R(z)=\int_{\mathbb T^n}F_R(x)K(z-x)dx=\sum_m\hat F_R(m)\hat K(m)e_m(z)$, a trigonometric polynomial. The measure $\gamma_\sigma(\eta)dy\,d\eta$ is invariant under $y\mapsto y-x$, so Minkowski's inequality gives $N_\sigma(K_R)\le N_\sigma(K)\le1$. By 1.2, $\int fK_R=\sum_m\hat f(m)\hat F_R(-m)\hat K(-m)\to\int fK$ as $R\to\infty$ (finite sum). ∎

## 2. Statement 2

Let $p>2$, $r=p/(p-1)\in(1,2)$. For $s\ge0$, $e^{s\Delta}$ is the multiplier $e^{-s|m|^2}$; $A_f=\sum_m|m|^4|\hat f(m)|$.

**2.1 Upper bound:** $N_\sigma^*(f)\le\|f\|_p$. By (1.4) with $\eta=0$, $\lambda=\gamma_\sigma$: $\int_{\mathbb T^n}|K(y)|^rdy=J_K(0)\le\int J_K\gamma_\sigma d\eta=N_\sigma(K)^r$. So $N_\sigma(K)\le1$ implies $|\int fK|\le\|f\|_p\|K\|_{L^r(\mathbb T^n)}\le\|f\|_p$. Also $N^*_\sigma(f)>0$ if $f\ne0$: take $K=e_{-m}$ with $\hat f(m)\ne0$. ∎

**2.2 Decay.** Let $N_\sigma(K)\le1$. Integrate the $r$-th power of (1.2) against $\gamma_\sigma$; since $\int e^{-rm\cdot\eta}\gamma_\sigma(\eta)d\eta=e^{r^2|m|^2\sigma/2}$, we get $|\hat K(m)|^re^{r^2|m|^2\sigma/2}\le1$, i.e. $|\hat K(m)|\le e^{-r|m|^2\sigma/2}$. If $\hat f(m)=0$ for $|m|^2<d$, then
$$\Big|\int fK\Big|\le\sum_{|m|^2\ge d}|\hat f(m)||\hat K(-m)|\le C_fe^{-\frac r2d\sigma},\qquad C_f=\sum_m|\hat f(m)|,\quad\text{for all }\sigma>0.\tag{2.1}$$ ∎

**2.3 Proposition (test functions).** Let $G$ be a trigonometric polynomial and $K^\sigma=\sum_m\hat G(m)e^{-\frac p2\sigma|m|^2}e_m\in\mathcal O$. Then $N_\sigma(K^\sigma)\le\|G\|_{L^r(\mathbb T^n)}$ for all $\sigma>0$.

*Proof.* Fix $\epsilon\in(0,1]$ and write $K=K^\sigma$, $Q=|K|^2+\epsilon$, $\Phi_\epsilon(\sigma)=\iint Q^{r/2}\gamma_\sigma$. On compact $\sigma$-intervals $K^\sigma$ and all its derivatives are $O(e^{C|\eta|})$, so $\Phi_\epsilon$ is $C^1$ on $(0,\infty)$ and we may differentiate under the integral and integrate by parts without boundary terms. We have $\partial_\sigma\gamma_\sigma=\frac12\Delta_\eta\gamma_\sigma=2\sum_j\partial_j\bar\partial_j\gamma_\sigma$ and $\partial_\sigma K=\frac p2\sum_j\partial_j^2K$. Hence $\Phi_\epsilon'=I_1+I_2$ with
$$I_1=2\sum_j\iint\partial_j\bar\partial_j(Q^{r/2})\gamma_\sigma=\iint Q^{r/2-2}\,r\big(\tfrac r2|K|^2+\epsilon\big)|\partial K|^2\gamma_\sigma\quad\text{(Lemma 1.3)},$$
$$I_2=\iint rQ^{r/2-1}\operatorname{Re}(\bar K\partial_\sigma K)\gamma_\sigma=\frac{rp}2\operatorname{Re}\sum_j\iint Q^{r/2-1}\bar K\,\partial_{y_j}(\partial_jK)\,\gamma_\sigma .$$
Integrate by parts in $y_j$; $\partial_{y_j}Q=2\operatorname{Re}(\bar K\partial_jK)$, so
$$I_2=-\frac{rp}2\sum_j\iint Q^{r/2-2}\big\{Q|\partial_jK|^2-(2-r)(\operatorname{Re}\bar K\partial_jK)^2\big\}\gamma_\sigma\le-\frac{rp}2\iint Q^{r/2-2}\big\{(r-1)|K|^2+\epsilon\big\}|\partial K|^2\gamma_\sigma .$$
As $p(r-1)=r$, the terms with $|K|^2$ cancel and $\Phi_\epsilon'\le r\epsilon(1-\frac p2)\iint Q^{r/2-2}|\partial K|^2\gamma_\sigma\le0$. Therefore
$$\Phi_\epsilon(\sigma)\le\lim_{\sigma'\to0}\Phi_\epsilon(\sigma')=\lim_{\sigma'\to0}\iint\big(|K^{\sigma'}(y+i\sqrt{\sigma'}x)|^2+\epsilon\big)^{r/2}\gamma_1(x)\,dy\,dx=\int_{\mathbb T^n}(|G|^2+\epsilon)^{r/2}dy$$
(dominated convergence, majorant $Ce^{C|x|}\gamma_1(x)$). Let $\epsilon\to0$. ∎

**2.4 Lower bound.** For every trigonometric polynomial $f$ and $\sigma>0$
$$N^*_\sigma(f)\ge\|e^{\frac p2\sigma\Delta}f\|_{L^p(\mathbb T^n)}.\tag{2.2}$$
Indeed, for a trigonometric polynomial $G$ with $\|G\|_r\le1$, Prop. 2.3 gives $N^*_\sigma(f)\ge|\int fK^\sigma dy|=|\sum_m\hat f(m)\hat G(-m)e^{-\frac p2\sigma|m|^2}|=|\int(e^{\frac p2\sigma\Delta}f)\,G\,dy|$; trigonometric polynomials are dense in $L^r(\mathbb T^n)$, so the supremum over $G$ is the $L^p$ norm.

Now let $\|f\|_p=1$ and $g=|f|^{p-2}\bar f$. Then $|g|^r=|f|^p$, $\|g\|_r=1$, $\int fg=1$, $\operatorname{Re}\int g\,\Delta f=-k$, $\|g\|_1\le1$. Since $|e^{-x}-1+x|\le x^2/2$ for $x\ge0$, $\|e^{s\Delta}f-f-s\Delta f\|_\infty\le\frac{s^2}2A_f$. By (2.2) and Hölder, with $s=\frac p2\sigma$,
$$N^*_\sigma(f)\ge\operatorname{Re}\int(e^{s\Delta}f)g\ge1-sk-\tfrac{s^2}2A_f=1-\tfrac p2k\sigma-\tfrac{p^2}8A_f\sigma^2\qquad\text{for all }\sigma>0.\tag{2.3}$$
**Statement 2 is proved** (with explicit constants in both error terms). ∎

## 3. Statement 3 (from Statements 1 and 2)

**3.1 Lemma.** Let $F$ be convex on $(0,\infty)$, $F\le0$, and $F(\sigma)\le C-a\sigma$ for all $\sigma>0$ with constants $C,a\in\mathbb R$. Then $F(\sigma)\le-a\sigma$ for all $\sigma>0$.
*Proof.* $h(\sigma)=F(\sigma)+a\sigma$ is convex and bounded above by $C$ on $(0,\infty)$. A convex function on $(0,\infty)$ that is bounded above is non-increasing (if $h(\sigma_2)>h(\sigma_1)$ with $\sigma_1<\sigma_2$, then $h(\sigma)\ge h(\sigma_2)+\frac{h(\sigma_2)-h(\sigma_1)}{\sigma_2-\sigma_1}(\sigma-\sigma_2)\to\infty$). So $h(\sigma)\le h(\sigma')\le a\sigma'$ for $0<\sigma'<\sigma$; let $\sigma'\to0$. ∎

**3.2 Proof of Statement 3, $p>2$.** Let $f\ne0$ satisfy $\hat f(m)=0$ for $|m|^2<d$. Both claims are homogeneous in $f$, so let $\|f\|_p=1$. $F(\sigma)=\log N^*_\sigma(f)$ is finite and $\le0$ (section 2.1), convex on $(0,\infty)$ (Statement 1), and $F(\sigma)\le\log C_f-\frac r2d\sigma$ by the decay estimate (2.1). Lemma 3.1 with $a=\frac r2d$ and (2.2) give for all $\sigma>0$
$$\|e^{\frac p2\sigma\Delta}f\|_p\le N^*_\sigma(f)\le e^{-\frac r2d\sigma}.\tag{3.1}$$
*Semigroup estimate.* Put $\sigma=2t/p$, $t>0$: $\frac r2d\sigma=\frac rp\,dt=\frac{dt}{p-1}$. So $\|e^{t\Delta}f\|_p\le e^{-dt/(p-1)}\|f\|_p$.

*Dirichlet form estimate.* By (2.3) and (3.1), $1-\frac p2k\sigma-O_f(\sigma^2)\le e^{-\frac r2d\sigma}=1-\frac r2d\sigma+O(\sigma^2)$. Subtract $1$, divide by $\sigma$, let $\sigma\to0$: $\frac p2k\ge\frac r2d$, i.e. $k\ge\frac rpd=\frac d{p-1}$. ∎

(Only Statement 2 as written, without (2.2), is enough as well: the Dirichlet form estimate for $f_t=e^{t\Delta}f$, which satisfies the same spectral condition, gives $\frac d{dt}\int|f_t|^p=-p\operatorname{Re}\int|f_t|^{p-2}\bar f_t(-\Delta f_t)\le-\frac{pd}{p-1}\int|f_t|^p$; here $z\mapsto|z|^p$ is $C^1$, so one may differentiate under the integral. Integrate this differential inequality.)

**3.3 $p=2$.** By Parseval $\operatorname{Re}\int\bar f(-\Delta f)=\sum|m|^2|\hat f(m)|^2\ge d\sum|\hat f(m)|^2$ and $\|e^{t\Delta}f\|_2^2=\sum e^{-2t|m|^2}|\hat f(m)|^2\le e^{-2dt}\|f\|_2^2$. For $f=0$ everything is trivial. **Statement 3 is proved, given Statement 1** (section 5). ∎

## 4. Statement 4 (from Statement 3)

Let $H_k$ be the Hermite polynomials given by $\sum_kH_k(x)\frac{s^k}{k!}=e^{sx-s^2/2}$, $H_\alpha(x)=\prod_jH_{\alpha_j}(x_j)$, $NH_\alpha=|\alpha|H_\alpha$, and $f=\sum_{|\alpha|\ge d}c_\alpha H_\alpha$ a finite sum, $c_\alpha\in\mathbb C$, $G=(G_1,\dots,G_n)$ a standard Gaussian vector.

**4.1 Model on the torus.** For $L\in\mathbb N$ let $y=(y_{j,l})_{j\le n,\,l\le L}$ be uniform on $\mathbb T^{nL}$; $\xi_{j,l}=\sqrt2\cos y_{j,l}$ are independent, with mean $0$, variance $1$, $|\xi_{j,l}|\le\sqrt2$. Put
$$E_{j,k}=k!\,L^{-k/2}\sum_{l_1<\dots<l_k}\xi_{j,l_1}\cdots\xi_{j,l_k}\ (E_{j,0}=1),\qquad f^{(L)}=\sum_\alpha c_\alpha\prod_{j=1}^nE_{j,\alpha_j}.$$
Each product $\prod_jE_{j,\alpha_j}$ is a linear combination of products of $|\alpha|$ cosines of *different* variables, so all its frequencies $m\in\{-1,0,1\}^{nL}$ have $|m|^2=|\alpha|$. Hence $f^{(L)}$ is a trigonometric polynomial with $\widehat{f^{(L)}}(m)=0$ for $|m|^2<d$, and $e^{t\Delta}f^{(L)}=(e^{-tN}f)^{(L)}$. Statement 3 on $\mathbb T^{nL}$ gives
$$\|(e^{-tN}f)^{(L)}\|_{L^p(\mathbb T^{nL})}\le e^{-\frac{dt}{p-1}}\|f^{(L)}\|_{L^p(\mathbb T^{nL})}\qquad(p\ge2,\ t\ge0).\tag{4.1}$$

**4.2 Limit $L\to\infty$.** Put $P_{j,i}=L^{-i/2}\sum_l\xi_{j,l}^i$. As formal power series in $s$
$$\sum_kE_{j,k}\frac{s^k}{k!}=\prod_{l=1}^L\Big(1+\frac{s\,\xi_{j,l}}{\sqrt L}\Big)=\exp\Big(\sum_{i\ge1}\frac{(-1)^{i-1}}is^iP_{j,i}\Big),$$
so $E_{j,k}=Q_k(P_{j,1},\dots,P_{j,k})$ with a universal polynomial $Q_k$, and $Q_k(x,1,0,\dots,0)=H_k(x)$ (generating function of $H_k$). For $L\to\infty$: $(P_{1,1},\dots,P_{n,1})\to G$ in distribution (central limit theorem, independent coordinates); $P_{j,2}\to\mathbb E\xi_{j,1}^2=1$ in probability (law of large numbers); $|P_{j,i}|\le2^{i/2}L^{1-i/2}\to0$ for $i\ge3$. By Slutsky's theorem the vector of all $P_{j,i}$ (finitely many $i$) converges in distribution to $(G_j,1,0,\dots,0)_{j}$, and by the continuous mapping theorem $f^{(L)}\to f(G)$ in distribution.

*Moments.* $\mathbb E e^{\lambda\xi_{j,l}}=\sum_k\frac{(\lambda^2/2)^k}{(k!)^2}\le e^{\lambda^2/2}$, so $\mathbb Ee^{\lambda P_{j,1}}\le e^{\lambda^2/2}$ for all $\lambda\in\mathbb R$ and all $L$; hence all moments of $P_{j,1}$ are bounded uniformly in $L$. As $|P_{j,i}|\le2^{i/2}$ for $i\ge2$, $\sup_L\mathbb E|f^{(L)}|^{2p}<\infty$. So $|f^{(L)}|^p$ is uniformly integrable and
$$\|f^{(L)}\|_{L^p(\mathbb T^{nL})}\to\big(\mathbb E|f(G)|^p\big)^{1/p}=\|f\|_{L^p(\text{Gauss})}.$$
The same holds for the finite Hermite sum $e^{-tN}f$ in place of $f$. Letting $L\to\infty$ in (4.1) proves $\|e^{-tN}f\|_p\le e^{-dt/(p-1)}\|f\|_p$. **Statement 4 is proved, given Statement 1.** ∎

## 5. Statement 1

Fix $1<r<2$ and a trigonometric polynomial $f\ne0$. Plan: replace $\gamma_\sigma$ by a weight that still solves the heat equation and is log-concave, but for which only finitely many frequencies are admissible (5.1, 5.2); move the extremal function $K$ holomorphically in a complex parameter $t$, $\operatorname{Re}t$ = change of $\sigma$ (5.3–5.5); the direction $H$ comes from an $L^2$ estimate for $\bar\partial$ with the weight $|K|^{r-2}w$ (this uses $r\le2$).

**5.1 The weight.** Let $M>0$, $\lambda_M(u)=\frac M2e^{-M|u|}$ on $\mathbb R$, $\omega_\sigma(s)=\int_{\mathbb R}\lambda_M(u)\,\gamma^{(1)}_\sigma(s-u)\,du$ with the one-dimensional Gauss density $\gamma^{(1)}_\sigma$ of variance $\sigma$, and $w_\sigma(\eta)=\prod_{j=1}^n\omega_\sigma(\eta_j)$, $\varphi_\sigma=-\log w_\sigma$.

**Lemma 5.1.** (a) $w_\sigma(\eta)$ is positive, smooth on $(0,\infty)\times\mathbb R^n$, even in $\eta$, has integral $1$, and $\partial_\sigma w=\frac12\Delta_\eta w$. (b) For every compact $I\subset(0,\infty)$ and all $k,\beta$ there is $C$ with $|\partial_\sigma^k\partial_\eta^\beta w_\sigma(\eta)|\le Ce^{-M|\eta|_1}$ and $w_\sigma(\eta)\ge C^{-1}e^{-M|\eta|_1}$ for $\sigma\in I$, $\eta\in\mathbb R^n$. (c) $\varphi_\sigma$ has diagonal Hessian in $\eta$ with entries $0<\varphi_{jj}\le C(\sigma)$, and $|\varphi_j|\le M$.

*Proof.* (a) $w_\sigma$ is the convolution of the even probability density $\prod_j\lambda_M(\eta_j)$ with $\gamma_\sigma$. (b) Let $I\subset[a,b]$. Then $|\partial_\sigma^k\partial_v^\beta\gamma^{(1)}_\sigma(v)|\le C\gamma^{(1)}_{2b}(v)$ for $\sigma\in I$, and $e^{-M|s|-M|v|}\le e^{-M|s-v|}\le e^{-M|s|+M|v|}$; so the derivatives of $\omega_\sigma$ are $\le C'e^{-M|s|}\int e^{M|v|}\gamma^{(1)}_{2b}(v)dv$, and $\omega_\sigma(s)\ge\frac M2e^{-M|s|}\int e^{-M|v|}\gamma^{(1)}_\sigma(v)dv$. Take products. (c) $\varphi_\sigma(\eta)=\sum_j\psi(\eta_j)$, $\psi=-\log\omega_\sigma$. As $|\lambda_M'|=M\lambda_M$ a.e., $|\omega_\sigma'|\le M\omega_\sigma$, so $|\psi'|\le M$; $\psi''=\psi'^2-\omega_\sigma''/\omega_\sigma$ is bounded by (b). *Positivity.* Fix $s$ and let $u$ be a random variable with density proportional to $e^{-\Psi(u)}$, $\Psi(u)=M|u|+\frac{(s-u)^2}{2\sigma}$. As $\omega_\sigma(s)=c_{M,\sigma}\int e^{-\Psi(u)}du$, two differentiations in $s$ give $\psi''(s)=\frac1\sigma-\frac1{\sigma^2}\operatorname{Var}(u)$. Integration by parts gives $1=\mathbb E[(u-\mathbb Eu)\Psi'(u)]=M\operatorname{Cov}(u,\operatorname{sgn}u)+\frac1\sigma\operatorname{Var}(u)$. Hence, with an independent copy $u'$ of $u$,
$$\psi''(s)=\tfrac M\sigma\operatorname{Cov}(u,\operatorname{sgn}u)=\tfrac M{2\sigma}\,\mathbb E\,(u-u')(\operatorname{sgn}u-\operatorname{sgn}u')>0.\ ∎$$

**5.2 The finite-dimensional space.** Let $\mu=\max\{k\in\mathbb Z:rk<M\}$, so $r\mu<M$, and $V=\operatorname{span}\{e_m:\ |m_j|\le\mu\ \text{for all }j\}$. For $K\in V$
$$|K(y+i\eta)|+|\partial K(y+i\eta)|\le C_Ke^{\mu|\eta|_1}.\tag{5.1}$$

**Lemma 5.2.** If $K\in\mathcal O$ and $\iint|K|^rw_\sigma<\infty$ for some $\sigma>0$, then $K\in V$.
*Proof.* By (1.2), $|\hat K(m)|^r\int e^{-rm\cdot\eta}w_\sigma(\eta)d\eta\le\iint|K|^rw_\sigma<\infty$. By Lemma 5.1(b) the integral on the left is $\ge C^{-1}\prod_j\int e^{-rm_js-M|s|}ds$, which is $+\infty$ if $r|m_j|\ge M$ for some $j$. So $\hat K(m)=0$ unless $|m_j|\le\mu$ for all $j$. ∎

For $K\in V$ put $\mathcal N_\sigma(K)=(\iint|K|^rw_\sigma)^{1/r}<\infty$, a norm on $V$, continuous in $K$, and
$$\mathcal N^*_\sigma(f)=\max\{|\smallint fK|:K\in V,\ \mathcal N_\sigma(K)\le1\},\qquad F_M(\sigma)=\log\mathcal N^*_\sigma(f);$$
the maximum exists since $\dim V<\infty$. Let $M$ be so large that $e_{-m}\in V$ for some $m$ with $\hat f(m)\ne0$; then $\mathcal N_\sigma^*(f)>0$.

**Lemma 5.3.** $F_M$ is continuous on $(0,\infty)$. *Proof.* For $\sigma,\sigma'$ in a compact interval, Lemma 5.1(b) gives $|w_{\sigma'}-w_\sigma|\le C|\sigma'-\sigma|e^{-M|\eta|_1}\le C'|\sigma'-\sigma|w_\sigma$. So $\mathcal N_{\sigma'}(K)^r\le(1+C'|\sigma'-\sigma|)\mathcal N_\sigma(K)^r$ for all $K\in V$, hence $F_M(\sigma)\le F_M(\sigma')+\frac1r\log(1+C'|\sigma'-\sigma|)$. ∎

**5.3 Three integral formulas.** Fix $\sigma_0>0$, $0\ne K\in V$; $w=w_{\sigma_0}$, $\varphi=\varphi_{\sigma_0}$. For measurable $A,B$ on $X$ put $\langle A,B\rangle=\iint A\bar B\,|K|^{r-2}w$, $\|A\|^2=\langle A,A\rangle\in[0,\infty]$. Let
$$\mathcal V=\tfrac i2\sum_j\varphi_j\,\partial_jK\in C^\infty(X).$$

**Lemma 5.4.** (a) $\|\partial K\|^2:=\sum_j\|\partial_jK\|^2<\infty$; hence $\|\mathcal V\|\le\frac{\sqrt n}2M\|\partial K\|<\infty$.
(b) $\displaystyle\iint|K|^r\,\Delta_\eta^2w=r^2\iint|K|^{r-2}\sum_{j,l}\partial_jK\,\overline{\partial_lK}\,w_{jl}$.
(c) If $H\in V$ and $\|H\|<\infty$, then $\displaystyle\iint|K|^{r-2}\bar KH\,\Delta_\eta w=2r\,\langle H,\mathcal V\rangle$.

*Proof.* Let $0<\epsilon\le1$, $Q=|K|^2+\epsilon$, and $U_\epsilon=Q^{r/2}$, $c_\epsilon$ as in Lemma 1.3. By (5.1), $U_\epsilon\le Ce^{r\mu|\eta|_1}$ with $C$ independent of $\epsilon$, and $r\mu<M$. Let $\chi(\eta)$ be smooth with all derivatives of order $\le2$ of size $O(e^{-M|\eta|_1})$. We want
$$\iint c_\epsilon\,\partial_jK\,\overline{\partial_lK}\,\chi=\tfrac14\iint U_\epsilon\,\chi_{jl}.\tag{$*$}$$
By Lemma 1.3 this holds with $\chi\kappa_R$ instead of $\chi$, where $\kappa_R(\eta)=\kappa(|\eta|/R)$, $\kappa\in C_c^\infty$ non-increasing on $[0,\infty)$, $\kappa=1$ near $0$. As $R\to\infty$ the right side converges by dominated convergence.
(a) For $\chi=w$ and $l=j$ the left side converges by monotone convergence. Sum over $j$: $\iint c_\epsilon|\partial K|^2w=\frac14\iint U_\epsilon\Delta_\eta w$, which is bounded for $\epsilon\le1$. Fatou ($\epsilon\to0$) gives $\frac{r^2}4\|\partial K\|^2<\infty$. ($|\mathcal V|\le\frac12\sum_j|\varphi_j||\partial_jK|\le\frac{\sqrt n}2M|\partial K|$.)
(b) If in addition $|\chi|\le Cw$, then $|c_\epsilon\partial_jK\overline{\partial_lK}\chi|\le\frac r2C|K|^{r-2}|\partial K|^2w$, integrable by (a). So the left side of ($*$) also converges as $R\to\infty$, ($*$) holds, and $\epsilon\to0$ gives (1.3) for this $\chi$. By Lemma 5.1(b) $\chi=w_{jl}$ is allowed; sum over $j,l$ and use $\sum_{jl}\partial_{\eta_j}^2\partial_{\eta_l}^2w=\Delta_\eta^2w$.
(c) We have $\bar\partial_j(Q^{r/2-1}\bar K)=Q^{r/2-2}\big(Q-(1-\tfrac r2)|K|^2\big)\overline{\partial_jK}=\tfrac2rc_\epsilon\,\overline{\partial_jK}$, $\bar\partial_jH=0$, $\Delta_\eta w=4\sum_j\bar\partial_j\partial_jw$ and $\partial_jw=-\frac i2w_j=\frac i2\varphi_jw$ by (1.1). Integrate by parts; there are no boundary terms, since $Q^{r/2-1}|K||H||\partial_jw|\le|K|^{r-1}|H||\partial_jw|=O(e^{-(M-r\mu)|\eta|_1})$ and all integrals converge absolutely (majorants below):
$$\iint Q^{r/2-1}\bar KH\,\Delta_\eta w=-4\sum_j\iint\tfrac2rc_\epsilon\,\overline{\partial_jK}\,H\,\tfrac i2\varphi_jw .$$
Let $\epsilon\to0$. Left: majorant $|K|^{r-1}|H||\Delta_\eta w|$, integrable by (5.1). Right: $\frac2rc_\epsilon\le|K|^{r-2}$, $\frac2rc_\epsilon\to\frac r2|K|^{r-2}$, majorant $\frac M2|K|^{r-2}|\partial K||H|w$, integrable by Cauchy–Schwarz. The limit of the right side is $2r\iint|K|^{r-2}H\,\overline{\tfrac i2\sum_j\varphi_j\partial_jK}\,w=2r\langle H,\mathcal V\rangle$. ∎

**5.4 Second-order expansion.** For $H\in V$, $t\in\mathbb C$, $|t|<\sigma_0$, put $K_t=K+tH$ and $\Phi(t)=\mathcal N_{\sigma_0+\operatorname{Re}t}(K_t)^r=\iint|K+tH|^r\,w_{\sigma_0+\operatorname{Re}t}$. Let
$$B=\tfrac14\sum_j\iint|K|^{r-2}\varphi_{jj}\,|\partial_jK|^2\,w\ \in[0,\infty)\quad\text{(finite by Lemmas 5.1(c), 5.4(a)).}$$

**Lemma 5.5.** If $H\in V$ and $\|H\|<\infty$, then for $\rho\to0$
$$\frac1{2\pi}\int_0^{2\pi}\Phi(\rho e^{i\theta})\,d\theta=\Phi(0)+\frac{r^2}4\,\rho^2\big(\|H+\mathcal V\|^2-B\big)+o(\rho^2).$$
*Proof.* (i) *Elementary inequality:* $0\le|1+\zeta|^r-1-r\operatorname{Re}\zeta\le\frac r2|\zeta|^2$ for $\zeta\in\mathbb C$, $1\le r\le2$. Right: $|1+\zeta|^r=(1+x)^{r/2}\le1+\frac r2x$ with $x=2\operatorname{Re}\zeta+|\zeta|^2\ge-1$. Left: Bernoulli for $1+\operatorname{Re}\zeta\ge0$; otherwise $1+r\operatorname{Re}\zeta<1-r\le0$.
(ii) Outside the zero set of $K$ put $E(t)=|K_t|^r-|K|^r-r|K|^{r-2}\operatorname{Re}(t\bar KH)$. By (i) with $\zeta=tH/K$: $0\le E(t)\le\frac r2|t|^2|K|^{r-2}|H|^2$. At a fixed point with $K\ne0$, $|1+\zeta|^r=(1+\zeta)^{r/2}(1+\bar\zeta)^{r/2}=1+r\operatorname{Re}\zeta+2\operatorname{Re}\binom{r/2}2\zeta^2+\frac{r^2}4|\zeta|^2+O(|\zeta|^3)$, so $\frac1{2\pi}\int_0^{2\pi}E(\rho e^{i\theta})d\theta=\frac{r^2}4\rho^2|K|^{r-2}|H|^2+O(\rho^3)$ there.
(iii) By Lemma 5.1, for real $|s|\le\sigma_0/2$: $w_{\sigma_0+s}=w+s\dot w+\frac{s^2}2\ddot w+R_s$, $\dot w=\frac12\Delta_\eta w$, $\ddot w=\frac14\Delta_\eta^2w$, $|R_s|\le C|s|^3e^{-M|\eta|_1}$, $|\dot w|+|\ddot w|\le Ce^{-M|\eta|_1}\le C'w$.
(iv) Insert $|K_t|^r=|K|^r+r|K|^{r-2}\operatorname{Re}(t\bar KH)+E(t)$ and (iii) with $t=\rho e^{i\theta}$, $s=\rho\cos\theta$, and average over $\theta$. By (5.1), $|K|^r$ and $|K|^{r-1}|H|$ are integrable against $e^{-M|\eta|_1}$.
– Terms with $|K|^r$: $\Phi(0)+\frac{\rho^2}4\iint|K|^r\ddot w+O(\rho^3)$.
– Terms with $\operatorname{Re}(t\bar KH)$: the average of $\operatorname{Re}(e^{i\theta}c)\cos^k\theta$ is $0,\frac12\operatorname{Re}c,0$ for $k=0,1,2$; so they give $\frac{\rho^2}2r\operatorname{Re}\iint|K|^{r-2}\bar KH\,\dot w+O(\rho^4)$.
– Terms with $E(t)$: against $w$: $\rho^2\big(\frac{r^2}4\|H\|^2+o(1)\big)$ by (ii) and dominated convergence, majorant $\frac r2|K|^{r-2}|H|^2w$; against $w_{\sigma_0+s}-w=O(\rho)w$: $O(\rho^3)\|H\|^2$.
Hence the coefficient of $\rho^2$ is
$$\tfrac1{16}\iint|K|^r\Delta_\eta^2w+\tfrac r4\operatorname{Re}\iint|K|^{r-2}\bar KH\,\Delta_\eta w+\tfrac{r^2}4\|H\|^2 .\tag{5.2}$$
Now $w_{jl}=(\varphi_j\varphi_l-\varphi_{jl})w$ and $\varphi_{jl}=0$ for $j\ne l$. So Lemma 5.4(b) gives $\frac1{16}\iint|K|^r\Delta_\eta^2w=\frac{r^2}4\big(\iint|K|^{r-2}\frac14|\sum_j\varphi_j\partial_jK|^2w-B\big)=\frac{r^2}4(\|\mathcal V\|^2-B)$, and Lemma 5.4(c) gives $\frac r4\operatorname{Re}\iint|K|^{r-2}\bar KH\Delta_\eta w=\frac{r^2}4\,2\operatorname{Re}\langle H,\mathcal V\rangle$. The sum (5.2) is $\frac{r^2}4(\|H+\mathcal V\|^2-B)$. ∎

**5.5 The choice of $H$.** We use Hörmander's $L^2$ theorem in the following form (proof in Appendix A).

**Theorem A.** Let $\phi\in C^\infty(X)$ be real and let $a_1,\dots,a_n>0$ be continuous functions on $X$ with $\sum_{jl}(\partial_j\bar\partial_l\phi)\xi_j\bar\xi_l\ge\sum_ja_j|\xi_j|^2$ for all $\xi\in\mathbb C^n$. Let $\alpha_l\in C^\infty(X)$, $\bar\partial_k\alpha_l=\bar\partial_l\alpha_k$, $\iint\sum_l|\alpha_l|^2e^{-\phi}<\infty$ and $C_\alpha:=\iint\sum_l\frac{|\alpha_l|^2}{a_l}e^{-\phi}<\infty$. Then there is $u\in L^2(X,e^{-\phi})$ with $\bar\partial_lu=\alpha_l$ for all $l$ (distributions) and $\iint|u|^2e^{-\phi}\le C_\alpha$.

**Proposition 5.6.** There is $H\in V$ with $\|H+\mathcal V\|^2\le B$; in particular $\|H\|\le\sqrt B+\|\mathcal V\|<\infty$.

*Proof.* For $0<\epsilon\le1$ let $\phi_\epsilon=\varphi+\frac{2-r}2\log(|K|^2+\epsilon)\in C^\infty(X)$, so $e^{-\phi_\epsilon}=(|K|^2+\epsilon)^{(r-2)/2}w\le|K|^{r-2}w$. Since
$$\partial_j\bar\partial_l\log(|K|^2+\epsilon)=\frac{\epsilon\,\partial_jK\,\overline{\partial_lK}}{(|K|^2+\epsilon)^2}$$
is positive semidefinite, $r\le2$ and $\partial_j\bar\partial_l\varphi=\frac14\varphi_{jl}$ is diagonal, the hypothesis of Theorem A holds for $\phi_\epsilon$ with $a_j=\frac14\varphi_{jj}>0$ (Lemma 5.1(c)). Take
$$\alpha_l=\bar\partial_l\mathcal V=\tfrac i2\sum_j(\bar\partial_l\varphi_j)\partial_jK=\tfrac i2\cdot\tfrac i2\,\varphi_{ll}\,\partial_lK=-a_l\,\partial_lK .$$
Then $\bar\partial_k\alpha_l=\bar\partial_l\alpha_k$; $\iint\sum|\alpha_l|^2e^{-\phi_\epsilon}\le(\sup_la_l)^2\|\partial K\|^2<\infty$; and $C_\alpha=\iint\sum_la_l|\partial_lK|^2e^{-\phi_\epsilon}\le B$. So there is $u_\epsilon$ with $\bar\partial u_\epsilon=\bar\partial\mathcal V$ and $\iint|u_\epsilon|^2e^{-\phi_\epsilon}\le B$. Put $H_\epsilon=u_\epsilon-\mathcal V$. Then $\bar\partial H_\epsilon=0$ in the sense of distributions, so (Weyl's lemma) $H_\epsilon\in\mathcal O$ after a change on a null set, and $\iint|H_\epsilon|^2e^{-\phi_\epsilon}\le2B+2\|\mathcal V\|^2$. By Hölder with exponents $\frac2r,\frac2{2-r}$
$$\iint|H_\epsilon|^rw\le\Big(\iint|H_\epsilon|^2e^{-\phi_\epsilon}\Big)^{r/2}\Big(\iint(|K|^2+\epsilon)^{r/2}w\Big)^{1-r/2}\le C\quad(0<\epsilon\le1).$$
By Lemma 5.2 $H_\epsilon\in V$, and the $H_\epsilon$ are bounded in the finite-dimensional normed space $(V,\mathcal N_{\sigma_0})$. So for a sequence $\epsilon\to0$, $H_\epsilon\to H\in V$ pointwise on $X$, and Fatou's lemma gives
$$\|H+\mathcal V\|^2\le\liminf_{\epsilon\to0}\iint|H_\epsilon+\mathcal V|^2(|K|^2+\epsilon)^{(r-2)/2}w=\liminf_{\epsilon\to0}\iint|u_\epsilon|^2e^{-\phi_\epsilon}\le B.\ ∎$$

**5.6 $F_M$ is convex.** Let $\sigma_0>0$. Choose $K\in V$ with $\mathcal N_{\sigma_0}(K)=1$ and $\int fK=\mathcal N^*_{\sigma_0}(f)>0$ (compactness, and a constant phase). Take $H$ from Prop. 5.6 for this $K$, and $K_t=K+tH$, $\Phi$ as in 5.4; $\Phi(0)=1$. By Lemma 5.5
$$\frac1{2\pi}\int_0^{2\pi}\Phi(\rho e^{i\theta})d\theta\le1+o(\rho^2)\qquad(\rho\to0).\tag{5.3}$$
For small $\rho$, $K_t\ne0$ for $|t|\le\rho$. The function $\ell(t)=\int fK_t\,dy=\int fK+t\int fH$ is affine in $t$, so $\log|\ell|$ is subharmonic. By definition of the dual norm $\log|\ell(t)|\le F_M(\sigma_0+\operatorname{Re}t)+\frac1r\log\Phi(t)$. With Jensen's inequality for $\log$ and (5.3):
$$F_M(\sigma_0)=\log|\ell(0)|\le\frac1{2\pi}\int_0^{2\pi}\log|\ell(\rho e^{i\theta})|d\theta\le\frac1{2\pi}\int_0^{2\pi}F_M(\sigma_0+\rho\cos\theta)\,d\theta+\frac1r\log\Big(\frac1{2\pi}\int_0^{2\pi}\Phi(\rho e^{i\theta})d\theta\Big),$$
$$\text{hence}\qquad F_M(\sigma_0)\le\frac1{2\pi}\int_0^{2\pi}F_M(\sigma_0+\rho\cos\theta)\,d\theta+o(\rho^2)\qquad\text{for every }\sigma_0>0.\tag{5.4}$$

**Lemma 5.7.** A continuous function $F$ on $(0,\infty)$ with property (5.4) at every $\sigma_0>0$ is convex.
*Proof.* If not, there are $0<a<c<b$ and an affine $\ell$ with $F(a)=\ell(a)$, $F(b)=\ell(b)$, $F(c)>\ell(c)$. For small $\delta>0$ the continuous function $G(\sigma)=F(\sigma)-\ell(\sigma)-\delta(\sigma-a)(b-\sigma)$ satisfies $G(a)=G(b)=0<G(c)$, so $\max_{[a,b]}G$ is attained at some $\sigma_0\in(a,b)$. For small $|s|$, $G(\sigma_0+s)\le G(\sigma_0)$ reads $F(\sigma_0+s)\le F(\sigma_0)+\kappa s-\delta s^2$ with a constant $\kappa$. Put $s=\rho\cos\theta$ and average: $\frac1{2\pi}\int F(\sigma_0+\rho\cos\theta)d\theta\le F(\sigma_0)-\frac\delta2\rho^2$, a contradiction to (5.4) for small $\rho$. ∎

By Lemma 5.3, (5.4) and Lemma 5.7, **$F_M=\log\mathcal N^*_\sigma(f)$ is convex on $(0,\infty)$ for all large $M$.**

**5.7 $M\to\infty$.** Write $w^M_\sigma$, $V_M$, $\mathcal N^M_\sigma$, $\mathcal N^{M,*}_\sigma$ to show the dependence on $M$. Fix $\sigma>0$.
*Upper bound.* For $K\in V_M$, (1.4) with the even density $\lambda=\prod_j\lambda_M(s_j)$ gives $\iint|K|^r\gamma_\sigma=\int J_K\gamma_\sigma\le\iint J_K(\eta+s)\lambda(s)\gamma_\sigma(\eta)\,ds\,d\eta=\int J_Kw_\sigma^M$, i.e. $N_\sigma(K)\le\mathcal N^M_\sigma(K)$. Hence $\mathcal N^{M,*}_\sigma(f)\le N^*_\sigma(f)$ (finite by 2.1).
*Lower bound.* Let $K\ne0$ be a trigonometric polynomial, $|K(y+i\eta)|\le Ce^{\mu|\eta|_1}$. For $M>r\mu$, $K\in V_M$, and the substitution $s=u/M$ gives
$$\mathcal N^M_\sigma(K)^r=\int_{\mathbb R^n}\iint|K(y+i\eta+\tfrac{iu}M)|^r\,\gamma_\sigma(\eta)\,2^{-n}e^{-|u|_1}\,dy\,d\eta\,du\ \longrightarrow\ N_\sigma(K)^r\qquad(M\to\infty)$$
by dominated convergence (majorant $C^re^{r\mu|\eta|_1+|u|_1/2}\gamma_\sigma(\eta)e^{-|u|_1}$ for $M\ge2r\mu$). So $\liminf_M\mathcal N_\sigma^{M,*}(f)\ge|\int fK|/N_\sigma(K)$ for each such $K$, and by (1.5) $\liminf_M\mathcal N^{M,*}_\sigma(f)\ge N^*_\sigma(f)$.

So $\log\mathcal N^{M,*}_\sigma(f)\to\log N^*_\sigma(f)\in\mathbb R$ for every $\sigma>0$. A pointwise limit of convex functions is convex. **Statement 1 is proved.** ∎

## Appendix A. Proof of Theorem A

(L. Hörmander, Acta Math. 113 (1965); with the inverse of the Levi form on the right side: J.-P. Demailly, Ann. Sci. ÉNS 15 (1982), and his book *Complex analytic and differential geometry*, Ch. VIII, for complete Kähler manifolds; $X$ with the flat metric is one. For completeness here is the proof in our case.)

$L_q$, $q=0,1,2$: Hilbert spaces of $(0,q)$-forms with coefficients in $L^2(X,e^{-\phi})$, $\|\beta\|^2=\sum_l\|\beta_l\|^2$ for $q=1$, $\sum_{k<l}\|\beta_{kl}\|^2$ for $q=2$; scalar product $(\cdot,\cdot)$. $\bar\partial:L_0\to L_1$, $(\bar\partial u)_l=\bar\partial_lu$, and $\bar\partial:L_1\to L_2$, $(\bar\partial\beta)_{kl}=\bar\partial_k\beta_l-\bar\partial_l\beta_k$, with their maximal domains (derivatives in the sense of distributions); they are closed, densely defined and $\bar\partial\bar\partial=0$. $\bar\partial^*$ is the adjoint of $\bar\partial:L_0\to L_1$. Put $\delta_jb=\partial_jb-(\partial_j\phi)b$. For smooth compactly supported $a,b$: $(\bar\partial_ja,b)=-(a,\delta_jb)$; so $\bar\partial^*\beta=-\sum_j\delta_j\beta_j$ (for $\beta\in C_c^\infty$, and in the sense of distributions for all $\beta\in\operatorname{Dom}\bar\partial^*$). Also $\bar\partial_k\delta_j=\delta_j\bar\partial_k-(\partial_j\bar\partial_k\phi)$.

**Step 1.** For $\beta\in C_c^\infty(X)$,
$$\|\bar\partial^*\beta\|^2=\sum_{jk}(\delta_j\beta_j,\delta_k\beta_k)=-\sum_{jk}(\bar\partial_k\delta_j\beta_j,\beta_k)=\sum_{jk}(\bar\partial_k\beta_j,\bar\partial_j\beta_k)+\sum_{jk}\big((\partial_j\bar\partial_k\phi)\beta_j,\beta_k\big),$$
$\|\bar\partial\beta\|^2=\sum_{kj}\|\bar\partial_k\beta_j\|^2-\sum_{jk}(\bar\partial_k\beta_j,\bar\partial_j\beta_k)$. Adding and using the hypothesis on $\phi$:
$$\sum_j\iint a_j|\beta_j|^2e^{-\phi}\le\|\bar\partial^*\beta\|^2+\|\bar\partial\beta\|^2.\tag{A.1}$$

**Step 2.** (A.1) holds for all $\beta\in\operatorname{Dom}\bar\partial\cap\operatorname{Dom}\bar\partial^*$. Let $\chi_R(\eta)=\chi(|\eta|/R)$ be cut-off functions, $|\nabla\chi_R|\le C/R$. Then $\bar\partial(\chi_R\beta)=\chi_R\bar\partial\beta+\bar\partial\chi_R\wedge\beta$ and $\bar\partial^*(\chi_R\beta)=\chi_R\bar\partial^*\beta-\sum_j(\partial_j\chi_R)\beta_j$, so $\chi_R\beta\to\beta$ in the graph norms. If $\beta$ has compact support, convolve on the group $X$ with a smooth approximate identity $\kappa_\nu$: $\bar\partial$ commutes with the convolution, and $\bar\partial^*(\beta*\kappa_\nu)-(\bar\partial^*\beta)*\kappa_\nu=\sum_j\{(\partial_j\phi)(\beta_j*\kappa_\nu)-((\partial_j\phi)\beta_j)*\kappa_\nu\}\to0$ in $L^2$, since $\partial_j\phi$ is uniformly continuous on compact sets. So (A.1) follows from Step 1 (Fatou on the left).

**Step 3.** Let $\beta\in\operatorname{Dom}\bar\partial^*$; write $\beta=\beta'+\beta''$, $\bar\partial\beta'=0$, $\beta''\perp\ker(\bar\partial|_{L_1})$. As $\bar\partial L_0\subset\ker(\bar\partial|_{L_1})$, $\beta''\in\operatorname{Dom}\bar\partial^*$ with $\bar\partial^*\beta''=0$; so $\beta'\in\operatorname{Dom}\bar\partial^*$ and $\bar\partial^*\beta'=\bar\partial^*\beta$. Since $\alpha\in L_1$, $\bar\partial\alpha=0$, Cauchy–Schwarz and (A.1) give
$$|(\beta,\alpha)|^2=|(\beta',\alpha)|^2\le C_\alpha\sum_l\iint a_l|\beta'_l|^2e^{-\phi}\le C_\alpha\|\bar\partial^*\beta'\|^2=C_\alpha\|\bar\partial^*\beta\|^2 .$$
So $\bar\partial^*\beta\mapsto(\beta,\alpha)$ is a well-defined linear functional of norm $\le C_\alpha^{1/2}$ on the range of $\bar\partial^*$; by Hahn–Banach and Riesz there is $u\in L_0$, $\|u\|^2\le C_\alpha$, with $(\beta,\alpha)=(\bar\partial^*\beta,u)$ for all $\beta\in\operatorname{Dom}\bar\partial^*$. For $\beta\in C_c^\infty(X)$ this says $\bar\partial u=\alpha$ in the sense of distributions. ∎

## 6. Remarks (not part of the proofs)

**6.1 Where the hypotheses are used.** $r\ge1$: $N_\sigma$ is a norm, left inequality in Lemma 5.5(i). $r\le2$: $\phi_\epsilon$ is plurisubharmonic (Prop. 5.6), right inequality in Lemma 5.5(i), bound for $c_\epsilon$. Of the weight only: heat equation $\partial_\sigma w=\frac12\Delta_\eta w$, log-concavity in $\eta$, decay.

**6.2 Standard facts used.** Fatou, dominated convergence, Hölder, Minkowski, Jensen; density of trigonometric polynomials in $L^r(\mathbb T^n)$, Fejér kernel (1.5, 2.4); Weyl's lemma for $\bar\partial$ (5.6); Hörmander's $L^2$ theorem (Theorem A, proved in the appendix); subharmonicity of $\log|\ell|$ (5.6); central limit theorem, law of large numbers, Slutsky, continuous mapping, uniform integrability (4.2).

**6.3 Numerical checks** (one core, small; they decided nothing in the proof). (a) $n=1$, the finite-dimensional problem of 5.2, six random $f$, $r\in\{1.1,1.2,1.3,1.5,1.6,1.8\}$: all second differences of $\log\mathcal N^*_\sigma(f)$ on $\sigma\in[0.1,1.3]$ are positive. (b) $\min_{H\in V}\|H+\mathcal V\|^2/B$ for random $K$, 18 cases with $n=1$ and 3 with $n=2$: between $0.71$ and $0.998$ (Prop. 5.6 says $\le1$). (c) Lemma 5.5: predicted coefficient $2.6682$, finite differences $2.6741$ ($\rho=0.04$), $2.6697$ ($\rho=0.02$). (A first run with the range $|\eta|\le10$ showed a difference of about 1 %; this was the cut-off of a slowly decaying integrand and disappeared for $|\eta|\le40$.) (d) $N_\sigma(K^\sigma)$ in Prop. 2.3 decreases in $\sigma$ from $\|G\|_r$. (e) Lemma 5.4(b) for $n=2$ and random $K$ (with zeros): $738.716/738.738$, $1650.31/1650.33$, $314.75/314.66$; the mixed terms $j\ne l$ are about half of the sum. (f) Statement 3, $n=1$, $p=2.5,4,8$: the smallest value of $k(p-1)/(d\int|f|^p)$ found by descent was $1.46$, $2.51$, $4.22$ ($\ge1$).

**6.4 Consistency.** For $f=e_m$: $N^*_\sigma(f)=e^{-\frac r2|m|^2\sigma}$ (upper bound 2.2, lower bound $K=e_{-m}$), so $\log N^*_\sigma$ is affine and Statement 1 is an equality there. For $n=1$ and $f=\operatorname{sgn}(\cos Dy)|\cos Dy|^{2/p}$ (only frequencies $\pm D,\pm3D,\dots$, $d=D^2$) one computes $k=\frac{4(p-1)}{p^2}\,d\int|f|^p$; this is compatible with Statement 3 because $\frac{4(p-1)}{p^2}\ge\frac1{p-1}$ for $p\ge2$, and it shows that the constant $\frac1{p-1}$ cannot be improved beyond $\frac{4(p-1)}{p^2}$ (approximate $f$ by $f_\epsilon=\cos(Dy)\,(\cos^2(Dy)+\epsilon)^{1/p-1/2}$, for which $|f_\epsilon|^{p-2}|f_\epsilon'|^2\le D^2$, and $f_\epsilon$ in $C^1$ by its Fejér means).

**6.5 Related published work (from memory, not used as a black box).** The weight $|K|^{r-2}$ for $L^r$ norms with $r\le2$ goes back to B. Berndtsson and M. Păun (Duke Math. J. 2008); positivity of direct images: B. Berndtsson (Ann. of Math. 2009). These theorems do not apply directly, because $-\log\gamma_\sigma(\eta)$ is not jointly convex in $(\sigma,\eta)$ (term $\frac n2\log\sigma$); the exact identity in Lemma 5.5 replaces them.

**6.6 Not treated.** Functions other than trigonometric polynomials / finite Hermite sums, $1<p<2$, sharpness of $1/(p-1)$.
