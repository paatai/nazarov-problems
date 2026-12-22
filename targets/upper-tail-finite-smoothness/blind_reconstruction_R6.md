Curated by Paata Ivanisvili

# Blind reconstruction R6 (level 1), target `upper-tail-finite-smoothness`, problem N095

Monday 21 December 2026, started 17:22 PT, first complete version 17:43 PT, final version 17:49 PT. **[CA]** = `constructor_A.md` of the target (md5 `df87282ecaf0c9a6d70573834657c1b5`), **[BF]** = `targets/natural-upper-tail-bf/constructor_A.md`. Read: the brief, the rules, `ROLES.md`, the problem sheet, [CA], [BF].

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| **R6-1**: Theorem 2 of [CA] (joint exponential tails of the numbers of peaks, no separation, uniform in $\ell$) for every $s>\frac m2+2$ | **VALID**, complete proof below | §§2–7 |
| **R6-2**: Theorems 1, 3, Corollary 4 of [CA], finite range, Matérn fields, for every $s>\frac m2+2$ | **VALID** | §8 |
| **R6-3**: which sections of [CA] use more than $s>\frac m2+2$ | list in §9: only §8 of [CA] uses it in an essential way; three further places use it for convenience and are repaired in one line | §9 |

**The missing argument in short.** [CA] pays for the positions of the small cubes inside a ball of radius $\delta_i$ by a union bound, $(M\delta_i/r_i)^m$, against the gain $(r_i/(M\delta_i))^{\gamma}$, $\gamma=s-\frac m2$; this needs $\gamma>m$. Here the positions are not specified at all: for a given *shape* of the tree (scales and genealogy only) we bound the **expected number of tuples**
of critical points $(x_1,\dots,x_L)$ with this shape and with low values. By the Kac–Rice inequality this is an integral over the positions of a Gaussian expectation, which is computed scale by scale, from the finest to the coarsest scale, along a decomposition of $F$ into *independent* fields $F_k$ living on blocks of $\mathsf b$ dyadic scales. The Bézout bound of [CA] Lemma 5.1 then makes the integral over the position of
each new point $O(1)$. The price is a constant factor $C_*$ for each point and each *block*; since $C_*$ does not depend on $\mathsf b$, the total price $C_*^{\log_2(M\delta_i/r_i)/\mathsf b}$ is at most $(M\delta_i/r_i)^{\gamma/2}$ for $\mathsf b$ large. So half of the gain survives, and only $\gamma>2$ is needed.

## 1. Conventions

Standing assumptions: (S) of [CA] and $\gamma:=s-\frac m2>2$. (Given (S) this is equivalent to $C^2$ paths: if $\gamma\le2$ then $\int|\xi|^4\rho\,d\xi=\infty$, so $D^2F$ cannot exist as a Gaussian variable; if $\gamma>2$ see [CA] Lemma 3.2.) **We fix an integer $D$ with $D+1\ge\gamma+m+1$** (in [CA] $D=\lceil s\rceil$; a larger $D$ is allowed everywhere in [CA] §§2–5, 7: these sections use only $D+1>s$).
$K_B(g)$ is the roughness seminorm of [CA] §2.2 with this $D$. Directly from the definition,
$$\varrho'^{\gamma}K_{B(c',\varrho')}(g)\le\varrho^\gamma K_{B(c,\varrho)}(g)\qquad\text{if }B(c',\varrho')\subset B(c,\varrho).\tag{1.1}$$
$r_*=2^{-j_*}\le1/(16\sqrt m)$, $Q_a$, $z_a$, "sparse", $\mathcal D=\bigcup_{a\in\mathcal C}B^\circ(z_a,2\sqrt mr_*)$ are as in [CA] §3 ($r_*$ is fixed by [CA] Lemma 3.4); peaks, $Y$, $N^*$, $\Omega_*$ as in [CA] §4.

*Constants.* $C,c>0$ depend only on $m$ and the field (through $s,A,c_0,C_0$; also $D$ and $r_*$). $\mathsf b\in\mathbb N$ is the block length, $\lambda:=2^{-\mathsf b}$; $C_{\mathsf b}$ may depend also on $\mathsf b$. **No constant $C$ depends on $\mathsf b$, and neither $C$ nor $C_{\mathsf b}$ depends on $M$, $\ell$, $\mathcal C$ or the shape.** Order of choice: $\theta_1,C_*$, then $\mathsf b$, then $\theta$, then $M$. We assume from the start
$\mathsf b\ge\max(3,j_*,2/(\gamma-2))$.

*Textbook theorems used.* Sard; the area formula for $C^1$ maps between open sets of $\mathbb R^n$ (Federer 3.2.3; location quoted from [CA]). Looked up in the source: *Milnor* (Proc. AMS 15 (1964), Lemma 1): if $V_0\subset\mathbb R^n$ is a zero-dimensional variety $f_1=\dots=f_n=0$ and the gradients $df_1,\dots,df_n$ are linearly independent at each point of $V_0$, then $|V_0|\le\prod\deg f_i$. *Borell–TIS* (Adler–Taylor, Thm 2.1.1): for a centred a.s. bounded Gaussian
process $f_t$ with $\sigma_T^2=\sup\mathbb Ef_t^2$, $\mathbb E\sup f<\infty$ and $\mathbb P\{\sup f-\mathbb E\sup f>u\}\le e^{-u^2/2\sigma_T^2}$, $u>0$. *Cameron–Martin* (Bogachev, *Gaussian Measures*, Cor. 2.4.3): for a centred Gaussian measure with Cameron–Martin space $H_X$ and $y\in H_X$, the law of $X+y$ has the density $\exp(\hat y-\frac12\|y\|^2)$ with respect to the law of $X$, $\hat y$ the measurable linear functional of variance $\|y\|^2$
attached to $y$.

## 2. Removing the low frequencies

**Lemma 2.1 (domination).** Let $X$ be a centred Gaussian random element of a separable Fréchet space $E$ with Cameron–Martin space $H_X$, and $Y$ a centred Gaussian random element of $E$, independent of $X$, with $Y\in H_X$ a.s. and $\mathbb E\|Y\|_{H_X}^2\le\tau<\infty$. Then $\mathbb P\{X\in\mathfrak E\}\le e^{\tau/2}\,\mathbb P\{X+Y\in\mathfrak E\}$ for all Borel $\mathfrak E\subset E$; the same holds for outer probabilities and all $\mathfrak E$.
*Proof.* Let $(e_n)$ be an orthonormal basis of $H_X$ and $\hat Y(x)=\sum_n\langle Y,e_n\rangle\hat e_n(x)$ (convergence in $L^2$ of the product measure, as $\mathbb E\|Y\|^2<\infty$). By Fubini and the Cameron–Martin theorem $\mathbb P\{X+Y\in\mathfrak E\}=\mathbb E_X\big[\mathbf 1_{\mathfrak E}(X)\,\mathbb E_Y\exp(\hat Y(X)-\frac12\|Y\|^2)\big]$. For almost every $x$, $\hat Y(x)$ is
integrable and symmetric, so $\mathbb E_Y\hat Y(x)=0$, and by Jensen's inequality the inner expectation is $\ge e^{-\tau/2}$. For outer probabilities take Borel covers. $\square$

**Lemma 2.2.** Let $\mathcal C$ be finite and sparse and $F'=F+F_{\rm ad}$, $F_{\rm ad}$ independent of $F$, stationary, centred, with spectral density $\mathbf 1\{|\xi|\le A\}$. Then $\mathbb P^*\{F|_{\mathcal D}\in\mathfrak E\}\le C^{|\mathcal C|}\,\mathbb P^*\{F'|_{\mathcal D}\in\mathfrak E\}$ for all $\mathfrak E\subset C^2(\mathcal D)$.
*Proof.* The Cameron–Martin space of $X=F|_{\mathcal D}$ is $\{h|_{\mathcal D}:h\in H\}$ with the quotient norm. Let $\upsilon$ be the cut-off of the proof of [CA] Lemma 3.4: smooth, $\upsilon=1$ on $\mathcal D$, supported in the disjoint balls $B(z_a,\frac14)$, all derivatives bounded. $F_{\rm ad}$ is smooth, and $\mathcal E(\upsilon F_{\rm ad})\in H$ equals $F_{\rm ad}$ on $\mathcal D$ ([CA] Lemma 3.4, valid for every
$s$). So $\mathbb E\|F_{\rm ad}|_{\mathcal D}\|_{H_X}^2\le C\,\mathbb E\|\upsilon F_{\rm ad}\|_{H^{\lceil s\rceil}}^2\le C\sum_{|\alpha|\le\lceil s\rceil}\mathbb E\int|\partial^\alpha(\upsilon F_{\rm ad})|^2dx\le C|\mathcal C|$. Use Lemma 2.1. $\square$

The spectral density $\rho+\mathbf 1\{|\xi|\le A\}$ of $F'$ satisfies
$$c\langle\xi\rangle^{-2s}\le\rho'(\xi)\le C\langle\xi\rangle^{-2s}\qquad\text{for a.e. }\xi\in\mathbb R^m.\tag{S$'$}$$
**In §§3, 4 and 6 $F$ denotes a field with (S$'$).** The passage to general $F$ is made in §7.

## 3. Independent scales

**3.1 The pieces $F^{(j)}$.** Let $t_1=D+1+m$, $t_2=t_1+m$ (so $t_2>s$), $w^{(j)}(\xi)=2^{-2js}(1+2^{-j}|\xi|)^{-2t_2}$, $j\ge0$. As $t_2>s$, $\sum_jw^{(j)}$ lies between two constant multiples of $\langle\xi\rangle^{-2s}$. Hence $\rho^{(j)}:=\rho\,w^{(j)}/\sum_iw^{(i)}$ satisfies $cw^{(j)}\le\rho^{(j)}\le Cw^{(j)}$ and $\sum_j\rho^{(j)}=\rho$: in law $F=\sum_{j\ge0}F^{(j)}$ with **independent** stationary fields $F^{(j)}$
of spectral densities $\rho^{(j)}$. The Cameron–Martin space $H^{(j)}$ of $F^{(j)}$ is $H^{t_2}$ with
$$c\|h\|_{H^{(j)}}^2\le2^{2js}\sum_{|\alpha|\le t_2}2^{-2j|\alpha|}\|\partial^\alpha h\|_{L^2}^2\le C\|h\|_{H^{(j)}}^2.\tag{3.1}$$
Let $N_j(h;y)=\max_{|\alpha|\le D+1}2^{j(\gamma-|\alpha|)}\sup_{B(y,64\cdot2^{-j})}|\partial^\alpha h|$. By the Sobolev embedding $H^{t_1}\subset C^{D+1}$ on a ball of radius $65$ ($t_1>D+1+\frac m2$), scaled by $2^{-j}$, and $2\gamma+m=2s$,
$$N_j(h;y)^2\le C2^{2js}\sum_{|\beta|\le t_1}2^{-2j|\beta|}\int_{B(y,65\cdot2^{-j})}|\partial^\beta h|^2 .\tag{3.2}$$
Consequences. (a) $\mathbb EN_j(F^{(j)};y)^2\le C$, because $\mathbb E|\partial^\beta F^{(j)}|^2=\int\xi^{2\beta}\rho^{(j)}\le C2^{-2js+2j|\beta|+jm}$ for $|\beta|\le t_1$ ($2t_2-2t_1>m$); in particular $F^{(j)}\in C^{D+1}$. (b) If every point lies in at most $n_1$ of the balls $B(y_a,65\cdot2^{-j})$, then $\sum_aN_j(h;y_a)^2\le Cn_1\|h\|_{H^{(j)}}^2$.

**Lemma 3.1 (innovations at one scale).** Let $\chi$ be as in [CA] Lemma 3.5 ($\chi\in C_c^\infty(B^\circ(0,2))$, $\chi=1$ on $B(0,1)$). There is $\sigma\in(0,1]$ depending only on the field such that for all $j\ge0$ and all $y_1,\dots,y_n$ with $|y_i-y_l|\ge4\cdot2^{-j}$ $(i\ne l)$, in law,
$$F^{(j)}=F^{(j),-}+\sum_{i=1}^nG_i,\qquad G_i(x)=\sigma2^{-j\gamma}\chi(2^j(x-y_i))\Big(\zeta_{i,0}+\sum_{q=1}^m\zeta_{i,q}2^j(x-y_i)_q\Big),$$
$\zeta_{i,q}$ independent standard normal, independent of the centred Gaussian field $F^{(j),-}$.
*Proof.* Let $\varphi_{i,0}=2^{-j\gamma}\chi(2^j(\cdot-y_i))$, $\varphi_{i,q}=\varphi_{i,0}2^j(\cdot-y_i)_q$. The supports for different $i$ have disjoint interiors, so by (3.1) $\|\sum\mathsf c_{i,q}\varphi_{i,q}\|_{H^{(j)}}^2\le C2^{2js}2^{-2j\gamma}2^{-jm}|\mathsf c|^2=C|\mathsf c|^2=:\sigma^{-2}|\mathsf c|^2$. The rest is the duality argument at the end of the proof of [CA] Lemma 3.5. $\square$ (No almost orthogonality between different scales is needed.)

**3.2 Blocks.** $\lambda=2^{-\mathsf b}$, $J_0=\{0,1,2,3\}$, $J_k=\{\mathsf b(k-1)+4,\dots,\mathsf bk+3\}$ for $k\ge1$, $F_k=\sum_{j\in J_k}F^{(j)}$; $F=\sum_{k\ge0}F_k$ with independent $F_k$. For $j\in J_k$: $2^{-j}\ge\lambda^k/8$, and $2^{-j}\le\lambda^{k-1}/16$ if $k\ge1$. Define, for $k\ge1$,
$$Y_k(h;y)=\max\Big\{\max_{|\alpha|\le2}\lambda^{-(k-1)(\gamma-|\alpha|)}\sup_{B(y,8\lambda^k)}|\partial^\alpha h|,\ \max_{|\alpha|=D+1}\lambda^{k(D+1-\gamma)}\sup_{B(y,8\lambda^k)}|\partial^\alpha h|\Big\},$$
$Y_0(h;y)=\max_{|\alpha|\le D+1}\sup_{B(y,8)}|\partial^\alpha h|$. (Derivatives of order $\le2$ are normalised by the *coarsest* scale of the block, those of order $D+1$ by the *finest*.) As $B(y,8\lambda^k)\subset B(y,64\cdot2^{-j})$, for $h=\sum_{j\in J_k}h_j$
$$Y_k(h;y)\le C\sum_{j\in J_k}\omega_{jk}N_j(h_j;y),\qquad\omega_{jk}=2^{-(\gamma-2)(j-\mathsf b(k-1))}+2^{-(D+1-\gamma)(\mathsf bk-j)}\ (k\ge1),\quad\omega_{j0}=1,\tag{3.3}$$
and $\sum_j\omega_{jk}\le C$ **independently of $\mathsf b$** (here $\gamma>2$ is used). By Cauchy–Schwarz $Y_k(h;y)^2\le C\sum_j\omega_{jk}N_j(h_j;y)^2$, so by (a)
$$\mathbb E\,Y_k(F_k;y)^2\le C\quad\text{(independently of }\mathsf b,k,y).\tag{3.4}$$
For $0\le e<k$ and $0<R\le\lambda^e/16$ let $\ Y_{k,e}(h;y,R)=\lambda^{\frac12(k-1-e)(\gamma-2)}\max_{|\alpha|\le2}\lambda^{-(k-1)(\gamma-|\alpha|)}\sup_{B(y,R)}|\partial^\alpha h|$.

**Lemma 3.2 (joint exponential moments).** There are $\theta_1\in(0,1)$ and $C$ depending only on the field and, for every $\mathsf b$, $\theta_{\mathsf b}\in(0,1)$ and $C_{\mathsf b}$, such that the following holds for all $k\ge0$. Let $\mathcal O$ be a finite set of points with mutual distances $\ge\frac34\lambda^{k-1}$ ($\mathcal O=\varnothing$ if $k=0$), $\mathcal P$ a finite set of points with mutual distances $\ge\frac34\lambda^k$, $\mathcal Q$ a finite set of
triples $(y,R,e)$, $e<k$, $R\le\lambda^e/16$, with disjoint balls $B(y,R+\lambda^k)$. Let $0\le\vartheta_o\le\theta_1$ on $\mathcal O$ and $0\le\vartheta_p\le\theta_{\mathsf b}$ on $\mathcal P\cup\mathcal Q$. Then
$$\mathbb E\exp\Big(\sum_{y\in\mathcal O}\vartheta_yY_k(F_k;y)^2+\sum_{y\in\mathcal P}\vartheta_yY_k(F_k;y)^2+\sum_{(y,R,e)\in\mathcal Q}\vartheta_{(y,R,e)}Y_{k,e}(F_k;y,R)^2\Big)\le\exp\Big(C\sum_{\mathcal O}\vartheta+C_{\mathsf b}\sum_{\mathcal P\cup\mathcal Q}\vartheta\Big).$$
*Proof.* Let $S(h)^2$ be the exponent as a function of $h=(h_j)_{j\in J_k}$ (with $\sum_jh_j$ in place of $F_k$); $S$ is a continuous seminorm on $\prod_jC^{D+1}$. *Variance.* Let $\sum_j\|h_j\|_{H^{(j)}}^2\le1$. The points of $\mathcal O$ are $12\cdot2^{-j}$-separated for all $j\in J_k$, so (b) holds with $n_1\le C$ and $\sum_{\mathcal O}Y_k(h;y)^2\le C\sum_j\omega_{jk}\sum_{\mathcal O}N_j(h_j;y)^2\le C$. For $\mathcal P$ the overlap is
$n_1\le C_{\mathsf b}$, so $\sum_{\mathcal P}Y_k(h;y)^2\le C_{\mathsf b}$. For $(y,R,e)\in\mathcal Q$ cover $B(y,R)$ by the balls $B(y',8\lambda^k)$, $y'\in\frac{\lambda^k}{\sqrt m}\mathbb Z^m$, $y'\in B(y,R+\lambda^k)$; different elements of $\mathcal Q$ use different $y'$, so $\sum_{\mathcal Q}Y_{k,e}(h;y,R)^2\le\sum_{y'}Y_k(h;y')^2\le C_{\mathsf b}$. Hence $\tau_S^2:=\sup S(h)^2\le C\theta_1+C_{\mathsf b}\theta_{\mathsf b}\le\frac18$ for
suitable $\theta_1$, $\theta_{\mathsf b}$; and also $\tau_S^2\le C\sum_{\mathcal O}\vartheta+C_{\mathsf b}\sum_{\mathcal P\cup\mathcal Q}\vartheta$, since each single $Y^2$ is $\le C$ (resp. $C_{\mathsf b}$). *Mean.* By (3.4), $\mathbb E\sum_{\mathcal O\cup\mathcal P}\vartheta Y_k(F_k;y)^2\le C\sum\vartheta$. For $\mathcal Q$: by Borell–TIS and (3.4), $\mathbb P\{Y_k(F_k;y')>C+t\}\le e^{-ct^2}$, the number of $y'$ is at
most $C\lambda^{-(k-e)m}$, so $\mathbb E\max_{y'}Y_k(F_k;y')^2\le C(1+\mathsf b(k-e))$ and $\mathbb EY_{k,e}(F_k;y,R)^2\le C\lambda^{(k-1-e)(\gamma-2)}(1+\mathsf b(k-e))\le C_{\mathsf b}$. So $(\mathbb ES)^2\le\mathbb ES^2\le C\sum_{\mathcal O}\vartheta+C_{\mathsf b}\sum_{\mathcal P\cup\mathcal Q}\vartheta$. *Conclusion.* As in [CA] Lemma 3.3, $S$ of the Gaussian vector is the supremum of a countable centred Gaussian family with
variances $\le\tau_S^2$; by Borell–TIS $\mathbb P\{S>\mathbb ES+t\}\le e^{-t^2/(2\tau_S^2)}$. With $S^2\le2(\mathbb ES)^2+2(S-\mathbb ES)_+^2$ and $\tau_S^2\le\frac18$,
$$\mathbb Ee^{S^2}\le e^{2(\mathbb ES)^2}\Big(1+\int_0^\infty4te^{2t^2-t^2/(2\tau_S^2)}dt\Big)\le e^{2(\mathbb ES)^2}\Big(1+\int_0^\infty4te^{-t^2/(4\tau_S^2)}dt\Big)=e^{2(\mathbb ES)^2}(1+8\tau_S^2)\le e^{2(\mathbb ES)^2+8\tau_S^2}.\ \square$$

## 4. The weights

For $k\ge0$, $g\in C^2$ near $x\in\mathbb R^m$, let ($I,J\subset\{1,\dots,m\}$; the term $I=J=\varnothing$ has $\det=1$)
$$\mathfrak b_k[g](x)=\frac{\lambda^{-km(\gamma-1)}}{(1+\lambda^{-k(\gamma-1)}|\nabla g(x)|)^{m+1}}\sum_{|I|=|J|}\lambda^{k(\gamma-2)(m-|I|)}\big|\det(\partial_i\partial_jg(x))_{i\in I,j\in J}\big|,\qquad\mathfrak W_k[g](x)=\frac{\lambda^{-k\gamma}\,\mathfrak b_k[g](x)}{(1+\lambda^{-k\gamma}|g(x)|)^2}.$$
$\mathfrak W_k[F-\ell](x)$ is a smeared version, at the scale $\lambda^k$, of the Kac–Rice weight $\delta_0(F(x)-\ell)\,\delta_0(\nabla F(x))|\det D^2F(x)|$.

- **(W1)** If $|\partial^\alpha h(x)|\le Y\lambda^{k(\gamma-|\alpha|)}$ for $|\alpha|\le2$, then $\mathfrak W_k[g+h](x)\le C(1+Y)^{2m+3}\mathfrak W_k[g](x)$ and $\mathfrak b_k[g+h](x)\le C(1+Y)^{2m+1}\mathfrak b_k[g](x)$. (Use $1+|a|\le(1+|a+b|)(1+|b|)$ and the Laplace expansion of the minors of $D^2g+D^2h$: replacing $n$ rows of a minor costs $(CY\lambda^{k(\gamma-2)})^n$, exactly the ratio of the coefficients.)
- **(W2)** $\mathfrak W_k\le\lambda^{-(m+1)\gamma}\mathfrak W_{k-1}$ for $k\ge1$ (all factors except the powers $\lambda^{-k\gamma}$, $\lambda^{-km(\gamma-1)}$ do not decrease when $k$ is replaced by $k-1$).
- **(W3) (Bézout; compare [CA] Lemma 5.1)** For every polynomial $P$ of degree $\le D$, every $k\ge0$ and every ball $B'$ of radius $\le2\lambda^k$: $\ \int_{B'}\mathfrak b_k[P](x)dx\le C$, with $C=C(m,D)$.
  *Proof.* With $P(\lambda^ky)=\lambda^{k\gamma}\tilde P(y)$ the integral becomes $\int_{\tilde B'}(1+|\nabla\tilde P|)^{-m-1}\sum_{I,J}|\det(\partial_i\partial_j\tilde P)_{I,J}|dy$, $\tilde B'$ of radius $\le2$. Fix $I,J$, $|I|=|J|=n\ge1$, and $y_{I^c}$. The minor is the Jacobian of $\Psi:y_I\mapsto(\partial_j\tilde P)_{j\in J}$, $\mathbb R^n\to\mathbb R^n$. For almost every $v$ (regular values, Sard) all solutions of $\Psi=v$ are nondegenerate, and by Milnor's lemma there are at most $(D-1)^n$ of them. As $|\nabla\tilde P|\ge|\Psi|$, by the area formula the integral over $y_I$ is at most
  $(D-1)^n\int_{\mathbb R^n}(1+|v|)^{-m-1}dv<\infty$ ($n\le m$). Integrate over $y_{I^c}$ in a set of diameter $\le4$. The term $n=0$ is trivial. $\square$
- **(W4) (one block costs a constant)** Let $k\ge1$, $\zeta=(\zeta_0,\zeta')$ standard normal in $\mathbb R^{1+m}$, $\mathsf A(x')=\sigma16^{-\gamma}\lambda^{(k-1)\gamma}\big(\zeta_0+16\,\zeta'\cdot(x'-x)\lambda^{-(k-1)}\big)$. Then $\mathbb E\big[e^{|\zeta|^2/4}\,\mathfrak W_k[g+\mathsf A](x)\big]\le C\,\mathfrak W_{k-1}[g](x)$, **$C$ independent of $\mathsf b$**.
  *Proof.* $D^2\mathsf A=0$, and the sum over minors does not decrease if $k$ is replaced by $k-1$. The value and the gradient factors depend on $\zeta_0$ and $\zeta'$ separately, so it is enough to show, for $(n,p,\kappa)=(1,2,\gamma)$ and $(m,m+1,\gamma-1)$, fixed $c_1>0$ and all $b\in\mathbb R^n$,
  $$\int_{\mathbb R^n}e^{-|z|^2/4}\,\lambda^{-n\kappa}(1+\lambda^{-\kappa}|b+c_1z|)^{-p}dz\le C(1+|b|)^{-p}.$$
  Without the exponential the integral is $c_1^{-n}\int(1+|t|)^{-p}dt\le C$ ($p>n$); this settles $|b|\le1$. If $|b|>1$, the part $|b+c_1z|<|b|/2$ has $|z|>|b|/(2c_1)$ and contributes $\le Ce^{-c|b|^2}$; on the rest the kernel is $\le\lambda^{(p-n)\kappa}(|b|/2)^{-p}\le2^p|b|^{-p}$. $\square$

## 5. The selection, with parents of strictly larger scale

$M$ is a power of 2 with $M\ge2^{\mathsf b+8}\sqrt m$, $N_0=5(D+1)^mM^m$; $\mathcal T$ is the set of crowded cubes of [CA] §7, so (7.1) of [CA] holds.

**Shapes.** A *shape* $\mathfrak s$ is a finite rooted forest with nodes $1,\dots,L$ (parents have smaller numbers; $p(i)$ is the parent of $i$), a cell $a(i)\in\mathcal C$ for every root, and for every node a number $\delta_i\in\{2^{-n}r_*:n\ge0\}$ and $u_i\in\mathbb N_0$; $r_i:=2^{-u_i}\delta_i$, $s_i:=2\sqrt mr_i/M$. Rules: $\delta_i=r_*$ for roots; $r_{p(i)}\le\delta_i\le\frac12\delta_{p(i)}$ for the others; every node has at most $5^m$ children with
the same $\delta$, every cell at most $\kappa_m$ roots ($\kappa_m$ = maximal number of points with mutual distances $\ge1$ in a unit cube). Let $\mathcal G(\mathfrak s)$ be the open set of all $x\in(\mathbb R^m)^L$ with
$$\text{(G1) }|x_i-x_l|>\tfrac34\max(r_i,r_l),\ |x_i-x_l|>\tfrac34\min(\delta_i,\delta_l)\ (i\ne l);\qquad\text{(G2) }|x_i-x_{p(i)}|<2\delta_i\text{ (non-roots)},\ |x_i-z_{a(i)}|<\sqrt mr_*\text{ (roots)},$$
and $\mathcal N(\mathfrak s)=\mathcal N(\mathfrak s,F)$ the number of $x\in\mathcal G(\mathfrak s)$ with, for all $i$,
$$\nabla F(x_i)=0,\qquad\det D^2F(x_i)\ne0,\qquad|F(x_i)-\ell|<s_i^\gamma\big(1+2K_{B(x_i,s_i)}(F)\big).\tag{5.1}$$

**Lemma 5.1.** On $\Omega_*\cap\{\mathcal T\ne\varnothing\}$ there are a shape $\mathfrak s$ with $|\mathcal T|\le9^m\sum_i(1+u_i)$ and a point $x\in\mathcal G(\mathfrak s)$ with $x_i\in\bigcup_{\mathcal C}Q_a$ and (5.1).
*Proof.* Take the peaks $x_1,\dots,x_L$, the numbers $d_1=\infty\ge d_2\ge\dots$, $\delta_i$, $r_i$ of the proof of [CA] Lemma 7.1 ($d_{i+1}$ = maximal distance of a remaining point to $\{x_1,\dots,x_i\}$, attained at $x_{i+1}$). There it is proved that $|x_i-x_l|\ge\max(r_i,r_l)$, $|x_i-x_l|\ge\delta_i$ for $l<i$, and $|\mathcal T|\le9^m\sum(1+u_i)$; none of this involves parents or $\gamma>m$. Low values: the
selected peak $x_i$ lies in a cube $Q_i'$ of side $r_i/M$ and $|F(x_i)-\ell|\le2K_{B'}(F)\varrho'^\gamma$, $B'=B(c(Q_i'),\varrho')$, $\varrho'=\sqrt mr_i/M$; as $B'\subset B(x_i,s_i)$, (1.1) gives (5.1); $\det D^2F(x_i)\ne0$ on $\Omega_*$.
*New choice of the parents.* $i$ is a root if $d_i\ge r_*$. Let $d_i<r_*$; then $\delta_i\le d_i<2\delta_i\le r_*$. Let $n_i$ be the number of indices $l$ with $d_l\ge2\delta_i$; they form an initial segment, $1\le n_i<i$, and $\delta_l\ge2\delta_i$ for $l\le n_i$. By the maximality in the choice of $x_{n_i+1}$ every point $x_{i'}$, $i'>n_i$, in particular $x_i$, has distance $\le d_{n_i+1}<2\delta_i$ to $\{x_1,\dots,x_{n_i}\}$. Let $p(i)\le n_i$ be the
index of a nearest point. Then $\delta_i\le d_i\le|x_i-x_{p(i)}|<2\delta_i$, $\delta_{p(i)}\ge2\delta_i$, and $r_{p(i)}\le|x_i-x_{p(i)}|<2\delta_i$, so $r_{p(i)}\le\delta_i$ (powers of 2). Children of one node with the same $\delta$ have mutual distances $\ge\delta$ and lie in a ball of radius $2\delta$: at most $5^m$. Roots in one $Q_a$ have mutual distances $\ge r_*$. $\square$

## 6. The expected number of tuples of a given shape

> **Proposition 6.1.** Let $F$ satisfy (S$'$). There are $\mathsf b$ and $C_5$, depending only on the field, such that for every $M$ as in §5, every sparse $\mathcal C$, every shape $\mathfrak s$ and every $\ell$
> $$\mathbb E\,\mathcal N(\mathfrak s)\le\prod_{i=1}^LC_5\Big(\frac{2^{-u_i}}M\Big)^{\gamma/2}.$$

(The expectation of $\mathcal N$ is meant as the bound (6.6) by a measurable majorant.) The rest of this section is the proof. Fix $\mathfrak s$; write $\mathcal G=\mathcal G(\mathfrak s)$.

**6.1 Indices.** Let $q_i\ge1$ be defined by $\lambda^{q_i}\le\delta_i<\lambda^{q_i-1}$, and $e_i$ the largest integer with $\lambda^{e_i}\ge16s_i$. As $M\ge2^{\mathsf b+8}\sqrt m$,
$$\lambda^{e_i}<16s_i/\lambda\le r_i/8,\qquad s_i\le r_i/128,\qquad e_i\ge q_i,\qquad e_i-q_i\le\tfrac1{\mathsf b}\log_2(\delta_i/s_i).\tag{6.1}$$
(Third: $\lambda^{e_i}<\delta_i<\lambda^{q_i-1}$. Fourth: $\lambda^{q_i-e_i}\le\delta_i/(16s_i)$.) Node $i$ is *born* at time $q_i$, *active* at the times $q_i\le k\le e_i$, *finished* afterwards. Roots have $q_i=1$, since $\lambda\le r_*<1$; $q_{p(i)}\le q_i$ always. By (G1), *nodes born up to time $k$ have mutual distances $>\frac34\lambda^k$.*

*Anchors.* For $k\ge1$ let $a_k(i)=i$ if $q_i\le k$, and otherwise the first ancestor $a$ of $i$ with $q_a\le k$ (it exists: roots have $q=1$); $y_k(i)=x_{a_k(i)}$. For $k=0$ let $y_0(i)=z_a$, $a$ the cell of the root above $i$. If $1\le k<q_i$, the nodes on the path from $i$ to $a_k(i)$, except the last one, have $\delta<\lambda^k$, hence $\le\lambda^k/2$, and the $\delta$'s at least double at each step; so by (G2)
$$|x_i-y_k(i)|\le2\lambda^k,\quad|x_{p(i)}-y_k(i)|\le2\lambda^k\qquad(k<q_i;\ \text{for }k=0\text{ also, as }\sqrt mr_*+2r_*\le1).\tag{6.2}$$
Moreover $a:=a_k(i)$ is active at time $k$, with $k<e_a$, if $1\le k<q_i$: the child $l$ of $a$ on the path has $r_a\le\delta_l<\lambda^k$, so $\lambda^{e_a}<r_a/8<\lambda^k$.

*Exponents.* $b_{ik}:=\lambda^{(q_i-1-k)(D+1-\gamma)}$ for $k<q_i$; $b_{ik}:=\lambda^{(e_i-k)(D+1-\gamma)}$ for $q_i\le k\le e_i$; $b_{ik}:=\lambda^{\frac12(k-1-e_i)(\gamma-2)}$ for $k>e_i$. Then $b_{ik}\le1$, $\sum_kb_{ik}\le C$, and for each $k$ and each point $y$
$$\sum_{i:\,k\le e_i,\ y_k(i)=y}b_{ik}\le C_{\mathsf b}:\tag{6.3}$$
the nodes $i$ with $q_i=k+n$, $n\ge1$, and $y_k(i)=y$ lie in $B(y,2\lambda^k)$ and are $\frac34\lambda^{k+n}$-separated, so there are at most $C\lambda^{-nm}$ of them, and $\sum_{n\ge1}\lambda^{-nm}\lambda^{(n-1)(D+1-\gamma)}\le\lambda^{-m}\sum_{n\ge1}\lambda^{n-1}$ **by the choice $D+1-\gamma\ge m+1$**; at most one more node (the anchor itself) has $q_i\le k$.

**6.2 The field for given positions.** Fix $x\in\mathcal G$. For $k\ge1$ apply Lemma 3.1 with $j=\mathsf b(k-1)+4\in J_k$, i.e. $2^{-j}=\lambda^{k-1}/16$, to the points $x_i$ with $q_i<k\le e_i+1$; they have mutual distances $>\frac34\lambda^{k-1}=12\cdot2^{-j}$. In law, jointly for all $k$ (the $F_k$ are independent),
$$F_k=F_k^-+\sum_{i:q_i<k\le e_i+1}G_{k,i},\qquad\hat F_k:=F_k^-+\sum_{i:q_i<k\le e_i}G_{k,i},\qquad\hat F:=\sum_k\hat F_k,\qquad F=\hat F+\sum_{i=1}^LG_{e_i+1,i}\tag{6.4}$$
($\hat F_0=F_0$). (The covariances of the $F_k^-$ depend continuously on $x$, so all expectations below are measurable functions of the positions.) $G_{k,i}$ is supported in $B(x_i,\lambda^{k-1}/8)$, is affine on $B(x_i,\lambda^{k-1}/16)$, equal there to $\mathsf A$ of (W4) with $x=x_i$ and $\zeta=\zeta_{k,i}$; all $\zeta_{k,i}$ and $F_k^-$ are independent. For $k\le e_i$ the function $G_{k,i}$ vanishes near every $x_l$ with $q_l<k$, $l\ne i$. *The law of $(\hat F_0,\dots,\hat F_k)$ depends only on the $x_i$ with $q_i<k$.* Write $\hat F_{\le k}=\sum_{k'\le k}\hat F_{k'}$ and
$$\mathcal Y_{ik}=Y_k(\hat F_k;y_k(i))\ (k\le e_i),\qquad\mathcal Y_{ik}=Y_{k,e_i}(\hat F_k;x_i,s_i)\ (k>e_i),\qquad\mathfrak W_{(i,k)}=\mathfrak W_k[\hat F_{\le k}-\ell](x_i).$$

**6.3 The Kac–Rice inequality and the end of the active period.** Let $\mathfrak O\subset\mathcal G$ be the (random) set of $x$ with $\det D^2F(x_i)\ne0$ and the last condition of (5.1) for all $i$; it is open, as $F\in C^2$ and $x\mapsto K_{B(x,s)}(F)$ is continuous. Let $\Phi(x)=(\nabla F(x_i))_i$, $|\det D\Phi|=\prod|\det D^2F(x_i)|$. If $x^1,\dots,x^n\in\mathfrak O$ are distinct zeros of $\Phi$, disjoint neighbourhoods of them in
$\mathfrak O$ are mapped diffeomorphically onto neighbourhoods of $0$. So with $\mathsf B_\epsilon=\{v\in\mathbb R^m:|v|<\epsilon\}$ and the area formula $\mathcal N(\mathfrak s)\le\liminf_{\epsilon\to0}|\mathsf B_\epsilon|^{-L}\int_{\mathfrak O}\mathbf 1\{|\nabla F(x_i)|<\epsilon\,\forall i\}|\det D\Phi|dx$, and by Fatou and Tonelli
$$\mathbb E\,\mathcal N(\mathfrak s)\le\liminf_{\epsilon\to0}\int_{\mathcal G}\mathbb E\prod_{i=1}^L\Big[|\mathsf B_\epsilon|^{-1}\mathbf 1\{|\nabla F(x_i)|<\epsilon\}\,|\det D^2F(x_i)|\,\mathbf 1\{|F(x_i)-\ell|<s_i^\gamma(1+2K_i)\}\Big]dx,\quad K_i=K_{B(x_i,s_i)}(F).\tag{6.5}$$
Fix $x\in\mathcal G$ and use (6.4). The function $G_{e_i+1,i}$ is affine on $B(x_i,\lambda^{e_i}/16)\supset B(x_i,s_i)$ and vanishes on $B(x_l,s_l)$ for $l\ne i$, because $\lambda^{e_i}/8+s_l\le r_i/64+r_l/128<\frac34\max(r_i,r_l)<|x_i-x_l|$. So $K_i=K_{B(x_i,s_i)}(\hat F)$, $D^2F(x_i)=D^2\hat F(x_i)$, and given $\hat F$ the $L$ factors in (6.5) are independent. $\nabla F(x_i)-\nabla\hat F(x_i)$ and $F(x_i)-\hat F(x_i)$ are independent
Gaussian with standard deviations $c\lambda^{e_i(\gamma-1)}$ and $c\lambda^{e_i\gamma}$. For $\epsilon\le\min_i\lambda^{e_i(\gamma-1)}$ the conditional expectation of the $i$-th factor is therefore at most
$$C\,|\det D^2\hat F(x_i)|\,\frac{\lambda^{-e_im(\gamma-1)}}{(1+\lambda^{-e_i(\gamma-1)}|\nabla\hat F(x_i)|)^{m+1}}\cdot\frac{s_i^\gamma(1+K_i)^3\lambda^{-e_i\gamma}}{(1+\lambda^{-e_i\gamma}|\hat F(x_i)-\ell|)^2}\le Cs_i^\gamma(1+K_i)^3\,\mathfrak W_{e_i}[\hat F-\ell](x_i)$$
(density of a normal variable at distance $|a|-|w|$, $|w|\le s_i^\gamma(1+2K_i)\le\lambda^{e_i\gamma}(1+2K_i)$). Next, $\hat F=\hat F_{\le e_i}+\sum_{k>e_i}\hat F_k$, and for $k>e_i$, $|\alpha|\le2$, by the definition of $Y_{k,e}$: $|\partial^\alpha\hat F_k(x_i)|\le\lambda^{e_i(\gamma-|\alpha|)}b_{ik}\mathcal Y_{ik}$. So by (W1) $\mathfrak W_{e_i}[\hat F-\ell](x_i)\le C(1+\sum_{k>e_i}b_{ik}\mathcal Y_{ik})^{2m+3}\mathfrak W_{(i,e_i)}$. Finally
$K_i\le\sum_kK_{B(x_i,s_i)}(\hat F_k)\le C_{\mathsf b}\sum_kb_{ik}\mathcal Y_{ik}$: for $k\le e_i$ take the Taylor polynomial of degree $D$ at $x_i$, $K_{B(x_i,s_i)}(\hat F_k)\le Cs_i^{D+1-\gamma}\sup_{B(x_i,s_i)}|\nabla^{D+1}\hat F_k|\le C(s_i\lambda^{-k})^{D+1-\gamma}\mathcal Y_{ik}\le Cb_{ik}\mathcal Y_{ik}$ (by (6.2) $B(x_i,s_i)\subset B(y_k(i),8\lambda^k)$); for $k>e_i$ take $P=0$ and use $s_i>\lambda^{e_i+1}/16$.
Let $\theta=\theta(\mathsf b)\in(0,1)$, to be fixed in 6.4. As $(1+x)^n\le e^{nx}$, $C_{\mathsf b}b\mathcal Y\le b(\theta\mathcal Y^2+C_{\mathsf b}^2/(4\theta))$ and $\sum_kb_{ik}\le C$, we get
$$\mathbb E\,\mathcal N(\mathfrak s)\le\prod_i\big(C_{\mathsf b,\theta}\,s_i^\gamma\big)\cdot\sup_K\mathfrak J_K,\tag{6.6}$$
$$\mathfrak J_K:=\int_{\mathcal G_K}\mathbb E\Big[\prod_{i:q_i\le K}\mathfrak W_{(i,\min(K,e_i))}\cdot\exp\Big(\theta\sum_{k=0}^K\sum_{i=1}^L\varepsilon_i^Kb_{ik}\mathcal Y_{ik}^2\Big)\Big]dx^{(K)},\qquad\varepsilon_i^K=1\ (q_i\le K),\ \ \varepsilon_i^K=2\ (q_i>K).$$
Here $x^{(K)}=(x_i)_{q_i\le K}$ and $\mathcal G_K$ is the set of all $x^{(K)}$ satisfying (G1), (G2) for the nodes born up to time $K$. The integrand of $\mathfrak J_K$ depends on $x^{(K)}$ only (for $q_i>K\ge k$ the anchor $a_k(i)$ is born up to time $k$, and $k\le K<q_i\le e_i$). (6.6) follows by monotone convergence, $K\to\infty$.

**6.4 One step.**

> **Claim.** There is $C_*$ depending only on the field, *not on $\mathsf b$*, and for every $\mathsf b$ there are $\theta$, $C_{\mathsf b}$ such that for $K\ge1$
> $$\mathfrak J_K\le C_*^{\#\{i:\,q_i<K\le e_i\}}\ \prod_{i:q_i=K}\big(C_{\mathsf b}\delta_i^{-\gamma}\big)\ \exp\Big(C_{\mathsf b}\sum_{i=1}^Lb_{iK}\Big)\ \mathfrak J_{K-1},\qquad\mathfrak J_0\le\exp\Big(C_{\mathsf b}\sum_ib_{i0}\Big).\tag{6.7}$$

*Proof.* Fix $x^{(K)}\in\mathcal G_K$ and condition on $\hat F_0,\dots,\hat F_{K-1}$. Let $\mathcal O=\{i:q_i<K\le e_i\}$ (old active nodes), $\mathcal P=\{i:q_i=K\}$ (new nodes), $\mathcal Q=\{i:e_i<K\}$ (finished nodes). The factors $\mathfrak W_{(i,e_i)}$, $i\in\mathcal Q$, do not depend on $\hat F_K$.

*(i) New nodes.* By (W2) and (W1) at level $K-1$ (with $h=\hat F_K$, $|\partial^\alpha\hat F_K(x_i)|\le\lambda^{(K-1)(\gamma-|\alpha|)}\mathcal Y_{iK}$): $\ \mathfrak W_{(i,K)}\le C_{\mathsf b}(1+\mathcal Y_{iK})^{2m+3}\mathfrak W_{K-1}[\hat F_{\le K-1}-\ell](x_i)\le C_{\mathsf b,\theta}e^{\theta\mathcal Y_{iK}^2}\,\mathfrak W_{(i,K-1)}$, where we put $\mathfrak W_{(i,K-1)}:=\mathfrak W_{K-1}[\hat F_{\le K-1}-\ell](x_i)$ also for $i\in\mathcal P$.

*(ii) Exponents at time $K$.* Now the exponent of the terms with $k=K$ is at most $\sum_a\vartheta_a\mathcal Y_{aK}^2$, $a$ running over the born nodes, with $\vartheta_a\le\theta(1+2\sum_{i:a_K(i)=a}b_{iK})\le C_{\mathsf b}\theta$ for $a\in\mathcal O\cup\mathcal P$ by (6.3), $\vartheta_a=\theta b_{aK}$ for $a\in\mathcal Q$, and
$\sum_a\vartheta_a\le\theta(|\mathcal P|+2\sum_ib_{iK})$. Recall $\hat F_K=F_K^-+\sum_{i\in\mathcal O}G_{K,i}$. In the normalisation of $Y_K$ every $G_{K,i}$ has size $\le C|\zeta_{K,i}|$; the ball $B(x_a,8\lambda^K)$ meets the supports of at most $C$ of the $G_{K,i}$ (they are $\frac34\lambda^{K-1}$-separated and $8\lambda^K\le\lambda^{K-1}$); and for $a\in\mathcal Q$ the ball $B(x_a,s_a)$ meets none of them
($|x_i-x_a|>\frac34r_a$, while $\lambda^{K-1}/8+s_a\le\lambda^{e_a}/8+s_a<r_a/32$). So $\mathcal Y_{aK}^2\le2(\mathcal Y_{aK}^-)^2+C\sum_{i\in\mathcal O,\,\operatorname{supp}G_{K,i}\cap B(x_a,8\lambda^K)\ne\varnothing}|\zeta_{K,i}|^2$, $\mathcal Y^-_{aK}$ being formed with $F_K^-$. For given $i$ at most $C\lambda^{-m}$ born nodes $a$ occur. Hence
$$\sum_a\vartheta_a\mathcal Y_{aK}^2\le2\sum_a\vartheta_a(\mathcal Y_{aK}^-)^2+\tfrac14\sum_{i\in\mathcal O}|\zeta_{K,i}|^2\qquad\text{if }\theta\le\theta(\mathsf b).$$

*(iii) Old active nodes.* For $i\in\mathcal O$, near $x_i$: $\hat F_{\le K}=\hat F_{\le K-1}+F_K^-+G_{K,i}$. Integrate over the independent variables $\zeta_{K,i}$, $i\in\mathcal O$, with the weights $e^{|\zeta_{K,i}|^2/4}$. By (W4), then (W1) at level $K-1$,
$$\mathbb E_{\zeta}\big[e^{|\zeta_{K,i}|^2/4}\mathfrak W_{(i,K)}\big]\le C\,\mathfrak W_{K-1}[\hat F_{\le K-1}+F_K^--\ell](x_i)\le C(1+\mathcal Y^-_{iK})^{2m+3}\,\mathfrak W_{(i,K-1)}\le C(\theta_1)\,e^{\theta_1(\mathcal Y^-_{iK})^2/2}\,\mathfrak W_{(i,K-1)},$$
$\theta_1$ from Lemma 3.2; **all constants here are independent of $\mathsf b$.**

*(iv) Average over $F_K^-$.* It remains to bound $\mathbb E\exp\big(\sum_a(2\vartheta_a+\frac{\theta_1}2\mathbf 1_{a\in\mathcal O})(\mathcal Y_{aK}^-)^2\big)$. The function in the expectation is convex in $F_K^-$, and $F_K=F_K^-+$(independent centred field), so by Jensen's inequality $F_K^-$ may be replaced by $F_K$. Lemma 3.2 applies for $\theta\le\theta(\mathsf b)$: the points $x_i$, $i\in\mathcal O$, are $\frac34\lambda^{K-1}$-separated, those with $i\in\mathcal P$ are $\frac34\lambda^K$-separated, and for
$a,a'\in\mathcal Q$ the balls $B(x_a,s_a+\lambda^K)$ are disjoint, since $\lambda^K\le\lambda^{e_a+1}<r_a/64$. For $a\in\mathcal O$ the exponent is $\le\frac{\theta_1}2+2\vartheta_a\le\theta_1$. The result is at most $e^{C\theta_1|\mathcal O|}\exp(C_{\mathsf b}\sum_a\vartheta_a)$. (For $K=1$, $\mathcal O=\mathcal Q=\varnothing$.)

Together: with $C_*:=C(\theta_1)e^{C\theta_1}$ the integrand of $\mathfrak J_K$, averaged over $\hat F_K$, is at most
$$C_*^{|\mathcal O|}\,C_{\mathsf b}^{|\mathcal P|}\,e^{C_{\mathsf b}\sum_ib_{iK}}\cdot\prod_{i\in\mathcal P}\mathfrak W_{(i,K-1)}\cdot\prod_{i:q_i\le K-1}\mathfrak W_{(i,\min(K-1,e_i))}\cdot\exp\Big(\theta\sum_{k<K}\sum_i\varepsilon_i^Kb_{ik}\mathcal Y_{ik}^2\Big).$$

*(v) Integration over the positions of the new nodes.* The law of $(\hat F_0,\dots,\hat F_{K-1})$ and all factors except $\prod_{\mathcal P}\mathfrak W_{(i,K-1)}$ do not depend on $x_i$, $i\in\mathcal P$ (for $k<K$ no anchor $a_k(l)$ is new). Fix a realisation and integrate over $x_i$, $i\in\mathcal P$, children before parents, over the ball $B_i=B(x_{p(i)},2\delta_i)$, for roots $B(z_{a(i)},\sqrt mr_*)$; its radius is $\le2\lambda^{K-1}$. Let
$P$ be the sum over $k<K$ of the Taylor polynomials of degree $D$ of $\hat F_k-\ell\mathbf 1_{k=0}$ at the centre of $B_i$. By (6.2) $B_i\subset B(y_k(i),8\lambda^k)$, so for $|\alpha|\le2$ on $B_i$
$$|\partial^\alpha(\hat F_{\le K-1}-\ell-P)|\le C\sum_{k<K}\lambda^{(K-1)(D+1-|\alpha|)}\lambda^{-k(D+1-\gamma)}\mathcal Y_{ik}=C\lambda^{(K-1)(\gamma-|\alpha|)}\sum_{k<K}b_{ik}\mathcal Y_{ik}\qquad(q_i=K).$$
Since $\mathfrak W_{K-1}\le\lambda^{-(K-1)\gamma}\mathfrak b_{K-1}\le\delta_i^{-\gamma}\mathfrak b_{K-1}$, (W1) and (W3) give
$$\int_{B_i}\mathfrak W_{(i,K-1)}dx_i\le C\delta_i^{-\gamma}\Big(1+\sum_{k<K}b_{ik}\mathcal Y_{ik}\Big)^{2m+1}\le C_{\mathsf b}\,\delta_i^{-\gamma}\exp\Big(\theta\sum_{k<K}b_{ik}\mathcal Y_{ik}^2\Big),\tag{6.8}$$
**whatever the polynomial $P$ is.** The right side does not depend on the positions of new nodes. It raises $\varepsilon_i$ from $1$ to $2$ for $i\in\mathcal P$. This is (6.7). For $\mathfrak J_0=\mathbb E\exp(2\theta\sum_ib_{i0}Y_0(F_0;y_0(i))^2)$ use (6.3) and Lemma 3.2 with $k=0$ and the $1$-separated points $z_a$. $\square$

**6.5 End of the proof.** Multiply (6.7) over $K\ge1$; for $K>\max e_i$ only the convergent factors $\exp(C_{\mathsf b}\sum_ib_{iK})$ occur. With $\sum_kb_{ik}\le C$ and (6.6), (6.1),
$$\mathbb E\,\mathcal N(\mathfrak s)\le\prod_iC_{\mathsf b}\Big(\frac{s_i}{\delta_i}\Big)^\gamma C_*^{\,e_i-q_i}\le\prod_iC_{\mathsf b}\Big(\frac{s_i}{\delta_i}\Big)^{\gamma-\frac1{\mathsf b}\log_2C_*}.$$
As $C_*$ does not depend on $\mathsf b$, **we may fix $\mathsf b$ with $\frac1{\mathsf b}\log_2C_*\le\frac\gamma2$.** Since $s_i/\delta_i=2\sqrt m\,2^{-u_i}/M$, Proposition 6.1 follows. $\square$

## 7. Proof of R6-1

Let $F$ satisfy (S), $\gamma>2$, and let $\mathcal C$ be finite and sparse. Let $\mathfrak E(\mathfrak s)$ be the event that there is $x\in\mathcal G(\mathfrak s)$ with $x_i\in\bigcup_{\mathcal C}Q_a$ and (5.1). It depends on $F|_{\mathcal D}$ only ($B(x_i,s_i)\subset\mathcal D$). By Lemma 5.1, Lemma 2.2 and Proposition 6.1 for the field $F'$ of Lemma 2.2, for $T>0$
$$\mathbb P^*\{|\mathcal T|\ge T\}\le C^{|\mathcal C|}\,\mathbb P^*\Big\{F'\in\bigcup_{\mathfrak s:\,9^m\sum(1+u_i)\ge T}\mathfrak E(\mathfrak s)\Big\}\le C^{|\mathcal C|}e^{-9^{-m}\theta_5T}\sum_{\mathfrak s}\prod_iw(u_i)e^{\theta_5(1+u_i)},\quad w(u)=C_5(2^{-u}/M)^{\gamma/2},\ \theta_5:=\tfrac{\gamma\log2}8 .$$
*Sum over the shapes.* Let $W_n$ be the supremum over $\delta$ of the sum of $\prod w(u_i)e^{\theta_5(1+u_i)}$ over all trees with at most $n$ generations whose root has the scale $\delta$ (the rules of §5; $W_0=0$). A node with parameter $u$ can have children at the $u$ scales $r,2r,\dots,\delta/2$, at most $5^m$ at each. If $W_n\le\min(\frac12,\frac{\theta_5}2)$, then $\sum_{\nu\le5^m}W_n^\nu\le1+2W_n\le e^{\theta_5}$, and
$$W_{n+1}\le\sum_{u\ge0}w(u)e^{\theta_5(1+u)}\Big(\sum_{\nu\le5^m}W_n^\nu\Big)^u\le C_5M^{-\gamma/2}e^{\theta_5}\sum_{u\ge0}2^{-\gamma u/2}e^{2\theta_5u}=C_5M^{-\gamma/2}e^{\theta_5}\sum_{u\ge0}2^{-\gamma u/4}\le\min(\tfrac12,\tfrac{\theta_5}2),$$
**if $M$ is large enough; we fix such an $M$** ($C_5$, $\mathsf b$ do not depend on $M$). So $W_n\le\frac{\theta_5}2$ for all $n$, and with at most $\kappa_m$ roots in each cell the sum over all shapes is at most $(\sum_{\nu\le\kappa_m}W^\nu)^{|\mathcal C|}\le e^{\theta_5|\mathcal C|}$, $W=\sup W_n$. Thus
$$\mathbb P^*\{|\mathcal T|\ge T\}\le\exp(-9^{-m}\theta_5T+C|\mathcal C|)\qquad(\mathcal C\text{ finite and sparse},\ T>0),\tag{7.1}$$
which is [CA] Proposition 8.2 with other constants. The "Proof of Theorem 2" in [CA] §8 uses only this and (7.1) of [CA], and gives Theorem 2 for all finite $\mathcal C\subset\mathbb Z^m$. All constants are independent of $\ell$. **So Theorem 2 of [CA] holds for every $s>\frac m2+2$.** $\square$

## 8. R6-2: Theorems 1, 3, Corollary 4, examples, for every $s>\frac m2+2$

**Theorem 1.** [CA] §9 with Theorem 2 of the new range. 9.1, 9.3 and 9.5 use Theorem 2, stationarity, isoperimetry, the deterministic lemmas [BF] 11.1, 11.3 and [CA] Lemma 3.6 (valid for $\gamma>2$). 9.2 needs an integer in $(\frac m2+1,s]$: it exists since $s-(\frac m2+1)>1$. The only change is in 9.4 (*Means*): for a face $\sigma$ of dimension $k$, $2\le k\le m-1$, the restriction $F|_\sigma$ has the spectral density $\rho_k(\xi')=\int_{\mathbb R^{m-k}}\rho(\xi',\xi'')d\xi''$, which satisfies (S) in
$\mathbb R^k$ with the same $A$ and $s_k=s-\frac{m-k}2$ (upper bound: $2s>m-k$; lower bound for $|\xi'|\ge A$: $\int|\xi|^{-2s}d\xi''=c|\xi'|^{-2s_k}$), and
$$s_k-\tfrac k2=s-\tfrac m2=\gamma>2:$$
*the number $\gamma$ is the same on all faces*, so $s_k>\frac k2+2$ and the new Theorem 2 in dimension $k$ applies. For $\dim\sigma=1$ nothing changes ([CA] Lemma 3.5 with one ball, and $\mathbb E|\nabla F|<\infty$). $\square$

**Theorem 3.** The proof in [CA] §10 uses (2.1), $C^2$ paths, the finiteness of $\nu(\ell)$ and the Cameron–Martin formula. No condition beyond $\gamma>2$ enters. $\square$

**Corollary 4.** The hypotheses of sheet item (16) were compared with the sheet: $\int|\xi|^{2+2\alpha}\rho\,d\xi<\infty$ for some $\alpha>\frac m{m+1}$ holds because $2s-m=2\gamma>4>2+2\alpha$ for every $\alpha<1$; the spectral measure has a density; $\sum_k\sup|h|^2\le C\|h\|_H^2$ is 9.2; and the supremum defining $\nu(\ell)$ there is the limit here by 9.3. The proof of item (16) itself was not rechecked. $\square$

**Finite range.** $F=q*W$ with $q\in L^1\cap L^2$ real, $C^{-1}|\xi|^{-s}\le|\hat q|\le C|\xi|^{-s}$ for $|\xi|\ge A$: (S) holds. For every $s>\frac m2+2$ such a compactly supported $q$ exists: $q=\chi G_s$ ($G_s\in L^1$ for $s>0$, $G_s\in L^2$ for $2s>m$; $(1-\chi)G_s$ is a Schwartz function). **Matérn fields** on $\mathbb R^m$: $\rho=c(1+|\xi|^2)^{-s}$, smoothness parameter $\nu_{\rm M}=s-\frac m2=\gamma$. So the theorems hold for *all*
Matérn fields with $\nu_{\rm M}>2$ in every dimension $m\ge2$, i.e. for all Matérn fields with $C^2$ paths. For $m=2$ the range $s>3$ is the one of [CA]; the gain is in dimensions $m\ge3$. $\square$

## 9. R6-3: where [CA] uses more than $s>\frac m2+2$ (and $D+1>s$)

| section of [CA] | used | remark |
|---|---|---|
| 2.1 | "$\gamma=s-\frac m2>m$" is declared as a standing assumption | only $\gamma>2$ is needed for §§2–7 |
| 2.2, (2.1), 3.1–3.3 | $\gamma>2$ and $D+1>s$ | Lemma 3.1: $\beta_1=\min(\gamma-2,D+1-s)>0$; Lemma 3.2: $2\gamma-4>0$, $D+1>\gamma$ |
| 3.4, 3.5 | any $s>\frac m2$ (3.4: any $s$) | $C^2$ version of $F$: $\gamma>2$ |
| 3.6, §4 | $\gamma>2$ ($C^2$ paths) only | |
| 5 (Lemma 5.1) | nothing on $s$ (scaling with any $\gamma$) | |
| 6 (Prop. 6.1) | $\gamma>2$ (sum over finer bumps, step (1), and $\sum_l\kappa_l^2$) | |
| 7 (Lemma 7.1, (7.1)) | nothing on $s$ beyond $C^2$ | combinatorial; any $D$ |
| **8, Lemma 8.1** | $\gamma>m$: $\varepsilon_1=\frac{\gamma-m}{2\gamma}>0$, $\beta=\frac{\gamma-m}2>0$ | essential in that proof |
| **8, Prop. 8.2** | $\gamma>m$: sum over the $C(2^uM)^m$ cubes $Q_i'$ | **the only essential place**; replaced by §§2–7 above |
| 8, "Proof of Theorem 2" | only Prop. 8.2 | |
| 9.1–9.3, 9.5 | $\gamma>2$ | 9.2: an integer in $(\frac m2+1,s]$ |
| 9.4 (*Means*) | $s_k>\frac{3k}2$, deduced from $s>\frac{3m}2$ | convenience; replace by $s_k-\frac k2=\gamma>2$ and the new Theorem 2 |
| 10, Theorem 3 | $\gamma>2$ | |
| 10, Corollary 4 | "$2s-m>2m\ge4$" | convenience; replace by $2s-m=2\gamma>4$ |
| 10, finite range | "for every $s>\frac{3m}2$" | the construction works for every $s>\frac m2+2$ |
| Claims box, 1, 11, 14, 15 | the range $s>\frac{3m}2$ in statements, heuristics and sheet text | wording only; "Not claimed (i)" and open point (1) of §11 are settled by R6-1, R6-2 |

## 10. Where an auditor should attack

1. **Independence of $C_*$ from $\mathsf b$** (6.4 (iii), (iv)): it rests on (W4), on (3.3)–(3.4) (this is why $Y_K$ is normalised by the coarsest scale of the block for derivatives of order $\le2$), and on the separation $\frac34\lambda^{K-1}$ of the *old* nodes. Constants depending on $\mathsf b$ occur only once per node (birth, end, (6.6)) or with the summable weights $b_{ik}$.
2. **The order of integration in 6.4**: first $\hat F_K$ for fixed positions of the new nodes, then these positions; $P$ in (v) depends only on $\hat F_{<K}$. The bumps $G_{K,i}$ of old nodes only are used at time $K$; new nodes need none.
3. **Condition $D+1-\gamma\ge m+1$** in (6.3): one bad coarse field may spoil up to $\lambda^{-nm}$ later nodes at depth $n$; the decay $\lambda^{(n-1)(D+1-\gamma)}$ of its influence must beat this number, i.e. $D+1-\gamma>m$. With $D=\lceil s\rceil$ this is false in general (for $m\ge4$ always), so $D$ has to be chosen larger; this changes only the constants $N_0$ and $K_B$ of [CA].
4. **Lemma 2.1**: direction of the inequality (the rougher law is dominated by the law with an additional smooth independent summand), constant $C^{|\mathcal C|}$.
5. **Lemma 5.1**: parents of strictly larger scale; the anchors need $\sum\delta\le\lambda^k$ along a path.

*Self-check.* After the first version every step was read again line by line against the definitions; no gap was found, only the wording of (W3) and a remark on measurability were added. *Numerics* (evidence only; `code_blind_R6/check_weights.py`, output `check_weights.out`; $m=2$): the integral in (W3) stays between about 3 and 13 for random polynomials of degree 2, 3, 5 with coefficients of size $1$ to $10^3$ and near 6 for the valleys $S(y-qx^2)^2+\dots$, $S=1$ to $10^4$ (where
$|D^2P|$ is of size $S$); the constants in (W4) converge as $\mathsf b$ grows from 3 to 16.

*Novelty* (two web searches, read in excerpts; no full literature check). No exponential or stretched-exponential upper tail for critical points or components of fields of finite smoothness was found, besides what is recorded in [CA] §13; one search summary attributes such a bound to arXiv:2403.03033, but in its full text the word "exponential" occurs only for decay of correlations and of connection probabilities (this confirms [CA] §13). The extension to $s>\frac m2+2$ is new as far as we can tell.
*Credits:* everything quoted from [CA] and [BF]; Kac–Rice inequality via the area formula: [BF] Lemma 8.1; Bézout bound for $\int|\det D^2P|\mathbf 1\{|\nabla P|\le1\}$: [CA] Lemma 5.1; expected numbers instead of positions was named as the desired statement in [CA] §11 (open point 1). New here: the independent-block decomposition with one constant per block, the smeared weights $\mathfrak W_k$, the anchors, the domination Lemma 2.1 in this use, parents of strictly larger scale.

*Protocol.* The names (not the contents) of the files in the target folder were displayed twice: by one directory listing made in the same step in which the rules were first read, and by one read-only status command after the final version was finished. No forbidden file was opened; no search for keywords of the claims was made in the repository; no git history was used. The proof of sheet item (16) and the proofs of the lemmas of [BF] §11 were not rechecked.
