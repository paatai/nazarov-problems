Curated by Paata Ivanisvili

# Blind reconstruction, level 1, of `blind_statements_A.md` (problem N118): the sharp inequality for the Fourier transform of homogeneous functions, and $k$-intersection bodies

Statements file: md5 `e52dc60600d9fcbded621f1ad491064e`. Read: only this file and the common rules. The hints file was not opened. No other file of the folder, no other `busemann` folder, no sheet and no git history was read.

## Verdicts

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, inequality with $A_{n,k}$ | **VALID**, complete proof | Sections 1–3 |
| Theorem 1, cases of equality | **VALID**, complete proof | Section 4 |
| Corollary 4 (a), (b) with equality | **VALID** | Section 5 |
| Corollary 2 with equality | **VALID** | Sections 6, 7 |
| Corollary 3 with equality | **VALID** | Sections 6, 7 |

Level 1. The proof was complete at 08:16 PT, 22 December 2026, before any numerical test and before any search. No correction of the statements is necessary. One published theorem is used: the sharp Hausdorff–Young inequality on $\mathbb R^n$ (Beckner 1975), without its cases of equality. Everything else is proved below.

**The idea in one paragraph.** Write $|F(x)|=\|x\|_K^{-(n-k)}$ with a "gauge" $\|\cdot\|_K$ and replace $F$ by the generalized Gaussian $f=\operatorname{sgn}F\cdot e^{-\pi\|x\|_K^2}$; $F$ is the integral of the dilates of $f$. In the same way $G$ leads to $g$. Then $\int_S\hat FG\,d\theta$ is a positive multiple of $\int_{\mathbb R}j(t)e^{\kappa t}dt$, where $\kappa=\frac n2-k>0$ and $j(t)=\int\hat f\cdot U_tg$ with the unitary dilations $U_t$. For $t\ge0$ the sharp Hausdorff–Young inequality, with an exponent that depends on $t$, gives exactly $|j(t)|\le j_0(t)$, the value for balls. For $t<0$ this is false in general. But $e^{\kappa t}=e^{-\kappa|t|}+2\sinh(\kappa t)\mathbf 1_{\{t>0\}}$, and $e^{-\kappa|t|}$ is a positive definite function; so its contribution is a positive quadratic form in $g$ and $\overline{\hat f}$, and by Cauchy–Schwarz and Plancherel it is at most the value for balls. Both parts are sharp, and the sum is the theorem.

## 0. Conventions and the imported theorem

$\operatorname{sgn}z=z/|z|$ for $z\in\mathbb C\setminus\{0\}$ and $\operatorname{sgn}0=0$. $\langle h_1,h_2\rangle=\int_{\mathbb R^n}h_1\overline{h_2}\,dx$. Throughout $0<k<n/2$ in Sections 1–4, and
$$p=\frac n{n-k}\in(1,2),\qquad q=\frac nk>2,\qquad\frac1p+\frac1q=1,\qquad\kappa=\frac n2-k>0,\qquad\gamma=\pi^{-\frac{n-k}2}\,\Gamma\Bigl(\frac{n-k}2\Bigr),\qquad a_k=\pi^{\frac n2-k}\frac{\Gamma(\frac k2)}{\Gamma(\frac{n-k}2)} .$$
So $A_{n,k}=a_k\,\omega^{\frac{2k}n-1}$. A function $F\in L^p(S)$ is represented by a function that is finite everywhere.

**(HY)** (Beckner, Ann. of Math. 102 (1975); see Section 9.) *Let $1<r\le2$, $\frac1r+\frac1{r'}=1$ and let $h\in L^r(\mathbb R^n)$ be complex-valued. Then $\|\hat h\|_{r'}\le\bigl(r^{1/r}\,r'^{-1/r'}\bigr)^{n/2}\|h\|_r$.*

## 1. Generalized Gaussians

For $F\in L^p(S)$ with its extension of degree $-n+k$ let
$$f(x)=\operatorname{sgn}F(x)\,\exp\bigl(-\pi|F(x)|^{-\frac2{n-k}}\bigr)\qquad(x\ne0),$$
with $f(x)=0$ if $F(x)=0$. The function $|F|^{-2/(n-k)}$ is homogeneous of degree $2$ and $\operatorname{sgn}F$ is homogeneous of degree $0$. The formula $\int_0^\infty e^{-\pi\tau A}\tau^{m-1}d\tau=\Gamma(m)(\pi A)^{-m}$ and polar coordinates give the following identities.

(1.1) $\displaystyle\int_0^\infty f(\sqrt\tau\,x)\,\tau^{\frac{n-k}2-1}\,d\tau=\gamma F(x)$ for $x\neq0$, and the integral of $|f(\sqrt\tau x)|\tau^{\frac{n-k}2-1}$ is $\gamma|F(x)|$.

(1.2) $\displaystyle\int_{\mathbb R^n}|f|^r\,dx=r^{-n/2}\,\frac1\omega\int_S|F|^p\,d\theta$ for all $r>0$. Indeed, $\int_0^\infty e^{-\pi rAs^2}s^{n-1}ds=\frac12\Gamma(\frac n2)(\pi rA)^{-n/2}$, $\frac12\Gamma(\frac n2)\pi^{-n/2}=\frac1\omega$, and $A^{-n/2}=|F(\theta)|^{n/(n-k)}$ for $A=|F(\theta)|^{-2/(n-k)}$.

(1.3) $\displaystyle\int_{\mathbb R^n}e^{nt/2}f(e^tx)\overline{f(x)}\,dx=(2\cosh t)^{-n/2}\,\frac1\omega\int_S|F|^p\,d\theta$ for $t\in\mathbb R$. Indeed, $f(e^tx)\overline{f(x)}=|f(x)|^{1+e^{2t}}$; use (1.2) with $r=1+e^{2t}=2e^t\cosh t$.

In particular $f\in L^r(\mathbb R^n)$ for all $0<r<\infty$. So $\hat f$ is continuous and bounded, and by (HY) $\hat f\in L^r(\mathbb R^n)$ for all $2\le r<\infty$.

**Lemma 1.** *Let $F\in L^p(S)$ and $H_F(\eta)=\int_0^\infty|\hat f(s\eta)|s^{k-1}ds$ for $\eta\in S$. Then $H_F\in L^q(S)$. The tempered distribution $\hat F$ is the locally integrable function*
$$\hat F(y)=\frac2\gamma\,|y|^{-k}\int_0^\infty\hat f(s\eta)\,s^{k-1}\,ds,\qquad y=|y|\eta .\tag{1.4}$$
*It is homogeneous of degree $-k$, and $|\hat F|\le\frac2\gamma H_F$ on $S$.*

*Proof.* Let $N_r(\eta)=(\int_0^\infty|\hat f(s\eta)|^rs^{n-1}ds)^{1/r}$; then $N_r\in L^r(S)$ for $2\le r<\infty$. Fix $2\le r_0<q<r_1<\infty$. For $R>0$ Hölder's inequality gives
$$\int_0^R|\hat f(s\eta)|s^{k-1}ds\le C\,N_{r_1}(\eta)\,R^{k-n/r_1},\qquad\int_R^\infty|\hat f(s\eta)|s^{k-1}ds\le C\,N_{r_0}(\eta)\,R^{k-n/r_0},$$
because $k-\frac n{r_1}>0>k-\frac n{r_0}$ (the exponent is found as follows: $\int_0^R s^{(k-1-(n-1)/r)r'}ds$ converges if and only if $k-\frac nr>0$, and is then a multiple of $R^{r'(k-n/r)}$). We choose $R$ such that both right sides are equal and get $H_F\le C\,N_{r_0}^{1-\vartheta}N_{r_1}^{\vartheta}$ with $\frac kn=\frac{1-\vartheta}{r_0}+\frac\vartheta{r_1}$. As $\frac kn=\frac1q$, the numbers $\frac{(1-\vartheta)q}{r_0}$ and $\frac{\vartheta q}{r_1}$ have the sum $1$, and by Hölder's inequality
$$\int_SH_F^q\,d\eta\le C\Bigl(\int_SN_{r_0}^{r_0}\Bigr)^{(1-\vartheta)q/r_0}\Bigl(\int_SN_{r_1}^{r_1}\Bigr)^{\vartheta q/r_1}<\infty .$$
(If $N_{r_0}(\eta)=0$ or $N_{r_1}(\eta)=0$, then $\hat f(s\eta)=0$ for all $s>0$ and $H_F(\eta)=0$.)

For $0<\epsilon<1$ let $F_\epsilon(x)=\int_\epsilon^{1/\epsilon}f(\sqrt\tau x)\tau^{\frac{n-k}2-1}d\tau$. By (1.1) $|F_\epsilon|\le\gamma|F|$ and $F_\epsilon\to\gamma F$ pointwise on $\mathbb R^n\setminus\{0\}$. Since $\|f(\sqrt\tau\,\cdot)\|_1=\tau^{-n/2}\|f\|_1$, $F_\epsilon\in L^1(\mathbb R^n)$, and by Fubini's theorem and the substitution $s=\tau^{-1/2}|y|$
$$\hat F_\epsilon(y)=\int_\epsilon^{1/\epsilon}\hat f(\tau^{-1/2}y)\,\tau^{-\frac k2-1}d\tau=2|y|^{-k}\int_{\sqrt\epsilon|y|}^{|y|/\sqrt\epsilon}\hat f(s\eta)s^{k-1}ds .$$
So $|\hat F_\epsilon(y)|\le2|y|^{-k}H_F(\eta)$. This bound is locally integrable and of polynomial growth in the mean, because $H_F\in L^1(S)$ and $k<n$. For a Schwartz function $\varphi$ dominated convergence, used on both sides, gives
$$\gamma\langle\hat F,\varphi\rangle=\gamma\int F\hat\varphi=\lim_{\epsilon\to0}\int F_\epsilon\hat\varphi=\lim_{\epsilon\to0}\int\hat F_\epsilon\,\varphi=\int2|y|^{-k}\Bigl(\int_0^\infty\hat f(s\eta)s^{k-1}ds\Bigr)\varphi(y)\,dy .\qquad\square$$

## 2. The function $j$

Let $F,G\in L^p(S)$ with
$$\int_S|F|^p\,d\theta=\int_S|G|^p\,d\theta=\omega ,\tag{2.1}$$
and let $f,g$ be their generalized Gaussians. Let $U_th(x)=e^{nt/2}h(e^tx)$, $t\in\mathbb R$. These operators are unitary on $L^2(\mathbb R^n)$, and $\widehat{U_{-t}h}=U_t\hat h$. Put
$$j(t)=\int_{\mathbb R^n}\hat f(y)\,(U_tg)(y)\,dy=\langle U_tg,\overline{\hat f}\,\rangle,\qquad j_0(t)=(2\cosh t)^{-n/2},\qquad v(t)=e^{-\kappa|t|}.$$
For $F=G=1$ we have $f=g=\hat f=e^{-\pi|x|^2}$ and $j=j_0$, by (1.3).

**Lemma 2.** *Assume (2.1).*

*(a) $|j(t)|\le2^{-n/2}$ for all $t$, and $|j(t)|\le j_0(t)$ for $t\ge0$.*

*(b) $\displaystyle\int_{\mathbb R}j(t)\,e^{\kappa t}\,dt=\frac{\gamma^2}4\int_S\hat F\,G\,d\eta$; both integrals converge absolutely.*

*(c) $\displaystyle\Bigl|\int_{\mathbb R}j(t)\,v(t)\,dt\Bigr|\le\int_{\mathbb R}j_0(t)\,v(t)\,dt$.*

*Proof.* (a) By the Cauchy–Schwarz inequality, Plancherel's theorem and (1.2) with $r=2$, $|j(t)|\le\|f\|_2\|g\|_2=2^{-n/2}$. Let $t\ge0$, $\tau=e^{2t}\ge1$ and $r=1+\frac1\tau\in(1,2]$; so $r'=1+\tau$, $\frac1r=\frac\tau{1+\tau}$, $\frac1{r'}=\frac1{1+\tau}$. By (1.2) $\|f\|_r=\|g\|_r=r^{-\frac n{2r}}$, and $\|U_tg\|_r=e^{\frac{nt}2-\frac{nt}r}\|g\|_r$. By Hölder's inequality and (HY)
$$|j(t)|\le\|\hat f\|_{r'}\|U_tg\|_r\le\bigl(r^{\frac1r}r'^{-\frac1{r'}}\bigr)^{\frac n2}r^{-\frac nr}\,e^{\frac{nt}2-\frac{nt}r}=\Bigl(r^{-\frac1r}\,r'^{-\frac1{r'}}\,\tau^{-\frac1r}\,e^{t}\Bigr)^{\frac n2}.$$
Here $r^{-\frac1r}r'^{-\frac1{r'}}=\bigl(\frac\tau{1+\tau}\bigr)^{\frac1r}\bigl(\frac1{1+\tau}\bigr)^{\frac1{r'}}=\frac{\tau^{1/r}}{1+\tau}$. So $|j(t)|\le\bigl(\frac{e^t}{1+e^{2t}}\bigr)^{n/2}=j_0(t)$.

(b) By (1.1) for $G$ and the substitution $\tau=e^{2t}$, $\int_{\mathbb R}e^{\kappa t}(U_tg)(y)\,dt=\int_{\mathbb R}e^{(n-k)t}g(e^ty)\,dt=\frac\gamma2G(y)$, and with absolute values the result is $\frac\gamma2|G(y)|$. In polar coordinates
$$\int_{\mathbb R^n}|\hat f(y)||G(y)|\,dy=\int_S|G(\eta)|\int_0^\infty|\hat f(s\eta)|\,s^{-n+k}s^{n-1}\,ds\,d\eta=\int_S|G|\,H_F\,d\eta\le\|G\|_{L^p(S)}\|H_F\|_{L^q(S)}<\infty .$$
So Fubini's theorem may be used, and by (1.4)
$$\int_{\mathbb R}j(t)e^{\kappa t}dt=\frac\gamma2\int_{\mathbb R^n}\hat f\,G\,dy=\frac\gamma2\int_SG(\eta)\int_0^\infty\hat f(s\eta)s^{k-1}ds\,d\eta=\frac{\gamma^2}4\int_SG\,\hat F\,d\eta .$$

(c) Let $V=\int_{\mathbb R}v(t)U_t\,dt$, a bounded self-adjoint operator on $L^2(\mathbb R^n)$. *$V$ is positive, and $\langle Vh,h\rangle=0$ only for $h=0$.* To see this put $\tilde h(s,\theta)=e^{ns/2}h(e^s\theta)$. The map $h\mapsto\tilde h$ is unitary from $L^2(\mathbb R^n)$ onto $L^2(\mathbb R\times S)$, and it transforms $U_t$ into the translation $\tilde h(\cdot,\theta)\mapsto\tilde h(\cdot+t,\theta)$. After a Fourier transform in $s$ (dual variable $\sigma$), $V$ is the multiplication by
$$\int_{\mathbb R}e^{-\kappa|t|}e^{2\pi it\sigma}dt=\frac{2\kappa}{\kappa^2+4\pi^2\sigma^2}>0 .$$
Hence $\langle V\cdot,\cdot\rangle$ is a scalar product, and
$$\Bigl|\int_{\mathbb R}jv\,dt\Bigr|=\bigl|\langle Vg,\overline{\hat f}\,\rangle\bigr|\le\langle Vg,g\rangle^{1/2}\,\langle V\overline{\hat f},\overline{\hat f}\,\rangle^{1/2}.$$
By (1.3) $\langle U_tg,g\rangle=j_0(t)$. By Plancherel's theorem and (1.3) $\langle U_t\overline{\hat f},\overline{\hat f}\,\rangle=\overline{\langle U_t\hat f,\hat f\,\rangle}=\overline{\langle U_{-t}f,f\rangle}=j_0(-t)=j_0(t)$. So
$$\langle Vg,g\rangle=\langle V\overline{\hat f},\overline{\hat f}\,\rangle=\int_{\mathbb R}v\,j_0\,dt .\tag{2.2}$$
This proves (c). $\square$

## 3. Theorem 1: the inequality

For $t\in\mathbb R$
$$e^{\kappa t}=v(t)+2\sinh(\kappa t)\,\mathbf 1_{\{t>0\}} ,$$
and the second term is non-negative. Assume (2.1). By Lemma 2 (a) and (c)
$$\operatorname{Re}\int_{\mathbb R}je^{\kappa t}dt=\operatorname{Re}\int_{\mathbb R}jv\,dt+\operatorname{Re}\int_0^\infty j\cdot2\sinh(\kappa t)\,dt\le\int_{\mathbb R}j_0v\,dt+\int_0^\infty j_0\cdot2\sinh(\kappa t)\,dt=\int_{\mathbb R}j_0e^{\kappa t}dt .\tag{3.1}$$
All integrals converge absolutely, since $j_0(t)e^{\kappa t}\le e^{-kt}$ for $t>0$ and $|j|\le2^{-n/2}$ for $t<0$. For $F=G=1$ formula (1.4) with $\hat f=e^{-\pi|y|^2}$ gives $\hat F(y)=\frac2\gamma|y|^{-k}\cdot\frac12\Gamma(\frac k2)\pi^{-k/2}=a_k|y|^{-k}$. So by Lemma 2 (b) the right side of (3.1) is $\frac{\gamma^2}4a_k\omega$, and (3.1) says $\operatorname{Re}\int_S\hat FG\,d\eta\le a_k\omega$. We may multiply $G$ by a number of modulus $1$, and $F$, $G$ by positive numbers, and for $F=0$ or $G=0$ there is nothing to prove. Hence for all $F,G\in L^p(S)$
$$\Bigl|\int_S\hat FG\,d\eta\Bigr|\le a_k\,\omega^{1-\frac2p}\,\|F\|_{L^p(S)}\|G\|_{L^p(S)},\qquad1-\frac2p=\frac{2k}n-1 .\tag{3.2}$$
As $\hat F\in L^q(S)$ and $q=p'$, this is $\|\hat F\|_{L^q(S)}\le A_{n,k}\|F\|_{L^p(S)}$. $\square$

## 4. Theorem 1: equality

*Sufficiency.* Let $F=c\langle Mx,x\rangle^{-(n-k)/2}$, $c\ne0$. We may multiply $F$ by a positive number, so let (2.1) hold for $F$. Then $f(x)=\operatorname{sgn}(c)\,e^{-\pi\langle M'x,x\rangle}$ with a positive definite $M'$, and $\det M'=1$ by (1.2). So $\hat f(y)=\operatorname{sgn}(c)\,e^{-\pi\langle M'^{-1}y,y\rangle}$, and (1.4) gives $\hat F(y)=\operatorname{sgn}(c)\,a_k\langle M'^{-1}y,y\rangle^{-k/2}$. By polar coordinates, as in (1.2), $\int_S\langle M'^{-1}\eta,\eta\rangle^{-n/2}d\eta=\omega\int_{\mathbb R^n}e^{-\pi\langle M'^{-1}y,y\rangle}dy=\omega$. So $\|\hat F\|_{L^q(S)}=a_k\omega^{1/q}=A_{n,k}\,\omega^{1/p}=A_{n,k}\|F\|_{L^p(S)}$.

*Necessity.* Let $F\ne0$ and $\|\hat F\|_{L^q(S)}=A_{n,k}\|F\|_{L^p(S)}$. We may assume (2.1) for $F$. Let $G=\lambda|\hat F|^{q-2}\overline{\hat F}\in L^p(S)$, where $\lambda>0$ is such that (2.1) holds for $G$. Then $\int_S\hat FG=\|\hat F\|_q\|G\|_p=a_k\omega$. So there is equality in (3.1), hence in both of its parts, and $\operatorname{Re}\int jv=\int j_0v$. With (2.2) this gives
$$\bigl\langle V(g-\overline{\hat f}),\,g-\overline{\hat f}\,\bigr\rangle=2\int j_0v\,dt-2\operatorname{Re}\langle Vg,\overline{\hat f}\,\rangle=0 ,$$
and therefore $g=\overline{\hat f}$ almost everywhere, because $V$ is strictly positive. So
$$\hat f(y)=\overline{\operatorname{sgn}G(y)}\;e^{-\pi N(y)}\quad\text{for a.e. }y,\qquad N=|G|^{-\frac2{n-k}} .$$

*The phases are constant.* Both $f$ and $\hat f$ are integrable. So $\hat f$ is continuous and $f$ is almost everywhere equal to a continuous function $\tilde f$. For almost every $\theta\in S$ we have $f(r\theta)=\tilde f(r\theta)$ for almost every $r>0$, and $f(r\theta)\to\operatorname{sgn}F(\theta)$ as $r\to0$. So $\operatorname{sgn}F(\theta)=\tilde f(0)=:c$ for almost every $\theta$. As $F\ne0$, $|c|=1$; thus $F\neq0$ almost everywhere. In the same way $\overline{\operatorname{sgn}G}=\hat f(0)=\int f$ almost everywhere, and $\int f=c\int|f|=c$ by (1.2).

*The gauge is quadratic.* Let $Y$ be a random vector with the density $e^{-\pi N}$; its integral is $1$ by (1.2). By the inversion formula $\tilde f(x)=c\,\mathbb E\,e^{2\pi ix\cdot Y}$. Hence for almost every $\theta\in S$, with $m(\theta)=|F(\theta)|^{-2/(n-k)}\in(0,\infty)$,
$$\mathbb E\,e^{2\pi ir\,\theta\cdot Y}=e^{-\pi r^2m(\theta)}\qquad\text{for all }r\geq0 ,$$
first for almost every $r>0$ and then for all $r\ge0$ by continuity; for $r<0$ take complex conjugates. So $\theta\cdot Y$ is a centred Gaussian variable with the variance $\frac{m(\theta)}{2\pi}$. This holds for $n$ linearly independent vectors $\theta$; so $\mathbb E|Y|^2<\infty$, and with the covariance matrix $\Sigma$ of $Y$ we have $m(\theta)=2\pi\langle\Sigma\theta,\theta\rangle$ for almost every $\theta$. $\Sigma$ is positive definite, since $Y$ has a density. Therefore $F(\theta)=c\,m(\theta)^{-(n-k)/2}=c\,\langle M\theta,\theta\rangle^{-(n-k)/2}$ for almost every $\theta$, with $M=2\pi\Sigma$. $\square$

So the characterization of the cases of equality in (HY) (E. H. Lieb, Invent. Math. 102 (1990), 179–208) is not needed.

## 5. Corollary 4

Let $K$ be an origin-symmetric star body and $F_K=\|\cdot\|_K^{-n+k}$. On $S$ we have $F_K=\rho_K^{n-k}$ and
$$\int_SF_K^{\frac n{n-k}}d\theta=\int_S\rho_K^n\,d\theta=n|K| .\tag{5.1}$$

**(a)** Let $k<\frac n2$. By Theorem 1 and (5.1) $\int_S|\hat F_K|^{n/k}\le A_{n,k}^{n/k}(n|K|)^{q/p}$, and $\frac qp=\frac{n-k}k=\frac nk-1$. For centred balls there is equality, so the constant is $c_{n,k}$. Equality for $K$ means $F_K=c\langle Mx,x\rangle^{-(n-k)/2}$ almost everywhere, hence everywhere by continuity, with $c>0$; that is, $\|x\|_K^2=c^{-2/(n-k)}\langle Mx,x\rangle$, and $K$ is a centred ellipsoid.

**Two facts on homogeneous distributions.** (H1) The Fourier transform of a homogeneous tempered distribution of degree $d$ is homogeneous of degree $-n-d$. (H2) A distribution that is supported in $\{0\}$ and homogeneous of degree $d>-n$ is $0$; for it is a finite sum of derivatives $\partial^\alpha\delta$, which are homogeneous of the degrees $-n-|\alpha|\le-n$.

**(b)** Let $k>\frac n2$, and let the restriction of $\hat F_K$ to $\mathbb R^n\setminus\{0\}$ be a locally integrable function $G$. By (H1) $\hat F_K$ is homogeneous of degree $-k$, so for almost every $\theta\in S$ the function $r^kG(r\theta)$ is almost everywhere constant in $r>0$; after a change on a null set $G$ is homogeneous of degree $-k$, and $G|_S\in L^1(S)$. If $\int_S|G|^{n/k}=\infty$, then (b) holds with strict inequality. Let $\int_S|G|^{n/k}<\infty$. As $-k>-n$, $G$ is locally integrable on $\mathbb R^n$ and defines a homogeneous tempered distribution of degree $-k$. The difference $\hat F_K-G$ is supported in $\{0\}$ and homogeneous of degree $-k>-n$; by (H2) $\hat F_K=G$ on $\mathbb R^n$. Let $k'=n-k\in(0,\frac n2)$. Then $G$ is homogeneous of degree $-n+k'$, and $G\in L^{n/(n-k')}(S)$, because $\frac n{n-k'}=\frac nk$. By Theorem 1 with $k'$ in place of $k$ and by the inversion formula $\hat G=F_K(-\,\cdot)=F_K$,
$$(n|K|)^{\frac{n-k}n}=\Bigl(\int_SF_K^{\frac n{k'}}d\theta\Bigr)^{\frac{k'}n}\le A_{n,n-k}\Bigl(\int_S|G|^{\frac nk}d\theta\Bigr)^{\frac kn} .$$
This is (b): $\int_S|\hat F_K|^{n/k}\ge A_{n,n-k}^{-n/k}(n|K|)^{\frac nk-1}$. By Theorem 1 there is equality if and only if $G=c\langle Mx,x\rangle^{-k/2}$ almost everywhere. By the computation in Section 4 (with $k'$) this holds if and only if $F_K=c'\langle M^{-1}x,x\rangle^{-(n-k)/2}$, with $c'>0$ since $F_K>0$, that is, if and only if $K$ is a centred ellipsoid. In particular there is equality for centred balls, so the constant is $c_{n,k}$. $\square$

## 6. The Fourier transform and $k$-intersection bodies

The next three lemmas are known in substance (Koldobsky's Fourier-analytic characterization of $k$-intersection bodies). I give complete proofs, so that nothing has to be quoted. In this section $1\le k\le n-1$ is an integer, and functions on $S$ are extended to $\mathbb R^n\setminus\{0\}$ with the degree that is stated. $S\cap H$ carries the surface measure (the counting measure if $\dim H=1$).

(H3) *If $\Theta\in C^\infty(\mathbb R^n\setminus\{0\})$ is homogeneous of degree $d\in(-n,0)$, then $\hat\Theta\in C^\infty(\mathbb R^n\setminus\{0\})$.* Proof: let $\chi\in C_c^\infty(\mathbb R^n)$ be $1$ near $0$. $\widehat{\chi\Theta}$ is smooth, because $\chi\Theta$ is integrable with compact support. Let $\Theta_1=(1-\chi)\Theta$. For every multi-index $\beta$ and $2N>n+d+|\beta|$ the function $\Delta^N(x^\beta\Theta_1)$ is integrable; so $|\xi|^{2N}\partial^\beta\hat\Theta_1$ is continuous. $\square$

**Lemma 3.** *Let $F\in C(S)$ be extended with the degree $-n+k$, and suppose that $\hat F$ is a continuous function on $\mathbb R^n\setminus\{0\}$. Then for every $k$-dimensional subspace $H$*
$$\int_{S\cap H}\hat F=\int_{S\cap H^\perp}F .$$

*Proof.* By (H1) and (H2) $\hat F$ is homogeneous of degree $-k$ and is equal to this function as a distribution on $\mathbb R^n$ (as in Section 5). *Claim.* Let $E$ be a subspace of dimension $m\in\{1,\dots,n-1\}$ and $\Theta$ a continuous function on $\mathbb R^n\setminus\{0\}$, homogeneous of degree $-m$. Then, as $\epsilon\to0$,
$$\int_{\mathbb R^n}\Theta(x)\,e^{-\pi|x_{E^\perp}|^2-\pi\epsilon^2|x_E|^2}dx=\log\frac1\epsilon\,\Bigl(\int_{S\cap E}\Theta+o(1)\Bigr) .$$
Here $x_E$ is the orthogonal projection of $x$ to $E$. The part $|x_E|\le1$ of the integral is bounded, since $\Theta$ is locally integrable and bounded for $|x|\ge1$. For $|x_E|>1$ write $x=r\theta+u$, $\theta\in S\cap E$, $r>1$, $u\in E^\perp$. This part is
$$\int_1^\infty\Bigl[\int_{S\cap E}\int_{E^\perp}\Theta\bigl(\theta+\tfrac ur\bigr)e^{-\pi|u|^2}du\,d\theta\Bigr]e^{-\pi\epsilon^2r^2}\frac{dr}r .$$
As $|\theta+\frac ur|\ge1$, $|\Theta(\theta+\frac ur)|\le\max_S|\Theta|$; so the bracket is bounded and tends to $\int_{S\cap E}\Theta$ as $r\to\infty$. Since $\int_1^\infty e^{-\pi\epsilon^2r^2}\frac{dr}r=\log\frac1\epsilon+O(1)$, the claim follows.

Let $\varphi_\epsilon(y)=\epsilon^{-(n-k)}e^{-\pi|y_H|^2-\pi\epsilon^{-2}|y_{H^\perp}|^2}$. Then $\hat\varphi_\epsilon(x)=e^{-\pi|x_H|^2-\pi\epsilon^2|x_{H^\perp}|^2}$. By the claim with $E=H^\perp$, $\int F\hat\varphi_\epsilon=\log\frac1\epsilon(\int_{S\cap H^\perp}F+o(1))$. With $y=\epsilon z$ and the claim for $E=H$
$$\int\hat F\varphi_\epsilon\,dy=\int\hat F(z)\,e^{-\pi\epsilon^2|z_H|^2-\pi|z_{H^\perp}|^2}dz=\log\frac1\epsilon\Bigl(\int_{S\cap H}\hat F+o(1)\Bigr).$$
The two left sides are equal. $\square$

*Regularization.* For $F\in C(S)$ and $0\le\alpha\in C^\infty(SO(n))$ with $\int\alpha=1$ let $F_\alpha(\theta)=\int_{SO(n)}F(\sigma\theta)\alpha(\sigma)d\sigma$. $F_\alpha$ is smooth, it is even if $F$ is even, and $F_\alpha\to F$ uniformly if the supports of $\alpha$ shrink to the identity. A relation $\int_{S\cap H}G=c\int_{S\cap H^\perp}F$ for all $k$-dimensional $H$ is inherited by $F_\alpha,G_\alpha$, because $(\sigma H)^\perp=\sigma H^\perp$.

**Lemma 4.** *If $g\in C(S)$ is even and $\int_{S\cap H}g=0$ for every $k$-dimensional subspace $H$, then $g=0$.*

*Proof.* For a hyperplane $E$ we average over all $k$-dimensional $H\subset E$ and get $\int_{S\cap E}g=0$. By regularization we may assume that $g$ is smooth. Extend $g$ with the degree $-n+1$. By (H3) $\hat g$ is smooth outside $0$, and it is even. By Lemma 3 with $k=1$ and $H=\mathbb R\theta$, $2\hat g(\theta)=\int_{S\cap\theta^\perp}g=0$. So $\hat g=0$ outside $0$, hence $\hat g=0$ by (H1), (H2), and $g=0$. $\square$

**Lemma 5.** *Let $K,L$ be origin-symmetric star bodies with $L=I_kK$. Then $\hat F_K=\frac{n-k}k\,\|\cdot\|_L^{-k}$ as tempered distributions on $\mathbb R^n$, where $F_K=\|\cdot\|_K^{-n+k}$. Hence*
$$\int_S|\hat F_K|^{\frac nk}d\theta=\Bigl(\frac{n-k}k\Bigr)^{\frac nk}n\,|I_kK| .\tag{6.1}$$

*Proof.* Let $F=\rho_K^{n-k}$ and $G=\rho_L^k$ on $S$, with the degrees $-n+k$ and $-k$. In polar coordinates the definition of $I_kK$ says $\frac1k\int_{S\cap H}G=\frac1{n-k}\int_{S\cap H^\perp}F$ for all $H$. The same holds for $F_\alpha,G_\alpha$. By (H3) $\hat F_\alpha$ is smooth outside $0$, and it is even. By Lemma 3 $\int_{S\cap H}\hat F_\alpha=\int_{S\cap H^\perp}F_\alpha=\frac{n-k}k\int_{S\cap H}G_\alpha$ for all $H$, so $\hat F_\alpha=\frac{n-k}kG_\alpha$ by Lemma 4, first on $S$ and then, by (H1) and (H2), as distributions on $\mathbb R^n$. As $F_\alpha\to F$ and $G_\alpha\to G$ uniformly on $S$ and both degrees are larger than $-n$, the extensions converge as tempered distributions, and $\hat F=\frac{n-k}kG$. Now (6.1) follows from $\int_S\rho_L^n=n|L|$. $\square$

## 7. Corollaries 2 and 3

Let $L=I_kK$ exist. By Lemma 5 $\hat F_K$ is a continuous function on $\mathbb R^n\setminus\{0\}$, and (6.1) holds for $K$ and for the ball $B_K$.

*Corollary 2* ($k<\frac n2$). By Corollary 4 (a), with equality for $B_K$ and $|B_K|=|K|$,
$$\Bigl(\frac{n-k}k\Bigr)^{\frac nk}n|I_kK|\le c_{n,k}|K|^{\frac nk-1}=c_{n,k}|B_K|^{\frac nk-1}=\Bigl(\frac{n-k}k\Bigr)^{\frac nk}n|I_kB_K| .$$

*Corollary 3* ($k>\frac n2$). The hypothesis of Corollary 4 (b) is satisfied, and the same computation gives $|I_kK|\ge|I_kB_K|$.

In both cases there is equality if and only if $K$ is a centred ellipsoid, by Corollary 4. (For $k=\frac n2$ there is equality for every $K$, by Parseval's formula for homogeneous functions of degree $-\frac n2$; so this case is excluded.) $\square$

## 8. Tests

**Special cases by hand.** (i) The proof does not use $n\ge2$. For $n=1$, $0<k<\frac12$, $S=\{\pm1\}$ the theorem is the two-point inequality $\|(\frac{u+v}2\pm i\varrho\frac{u-v}2)\|_{\ell^{p'}}\le2^{1/p'-1/p}\|(u,v)\|_{\ell^p}$ with $\varrho=\tan\frac{\pi k}2$ and $p-1=\frac k{1-k}$; it agrees with the known condition $\varrho\le\sqrt{p-1}$. (ii) Second variation at $F=1$: the eigenvalue of $F\mapsto\hat F|_S$ on spherical harmonics of degree $m$ is $\lambda_m=(-i)^m\pi^{\frac n2-k}\Gamma(\frac{m+k}2)/\Gamma(\frac{m+n-k}2)$. A local maximum at $F=1$ needs $|\lambda_m/\lambda_0|\le p-1$ for even $m\geq2$ and $|\lambda_m/\lambda_0|\le\sqrt{p-1}$ for odd $m$. For $m=2$ the quotient is $-\frac k{n-k}=-(p-1)$: equality, as it must be, because of the ellipsoids. (iii) For $k=1$ and even $F$ Lemma 3 says that $\hat F$ is half of the spherical Radon transform of $F$, and Corollary 2 is Busemann's intersection inequality.

**Numerically** (evidence only, written after the proof; script for (iv) and (v) in the appendix). (iv) $n=2$, $k=0.1,\dots,0.97$, 300 random functions for each $k$, complex-valued, strongly oscillating or strongly peaked: the quotient of the two sides of Theorem 1 is below $1$; for an ellipse it is $1$ up to $10^{-10}$. (v) Zonal functions for $(n,k)=(3,1),(3,1.4),(5,2),(7,2),(7,3),(8,3)$, 12 random starts each, half of them with changes of sign; the iteration $F\mapsto D(D(F))$, $D(F)=|\hat F|^{q-2}\overline{\hat F}$, does not decrease the quotient. It starts between $0.63$ and $0.999$, ends between $0.999997$ and $1$ in all 72 runs, and never exceeds $1$. (vi) $n=2$, the function $j$ for three pairs $F,G$: for $t\ge0$ the largest values of $|j|/j_0$ are $1.000$, $0.880$, $0.899$; for $t<0$ this quotient reaches $2.5$ if $G$ is the extremal partner of $F$. So the pointwise bound fails for $t<0$, and part (c) of Lemma 2 is really needed. Lemma 2 (b) was confirmed within the error of truncation of the integral.

## 9. The imported theorem and the literature

**Source of (HY).** W. Beckner, *Inequalities in Fourier analysis*, Ann. of Math. (2) 102 (1975), 159–182. I could not open this paper. Quotation from M. Christ, *On an extremization problem concerning Fourier coefficients*, arXiv:1506.00153, Section 1.1: "Consider the Fourier transform $\hat f(\xi)=\int_{\mathbb R^d}e^{-2\pi ix\cdot\xi}f(x)\,dx$ of a function $f:\mathbb R^d\to\mathbb C$. Let $q\in(2,\infty)$ and let $p=q'=q/(q-1)\in(1,2)$ be the exponent conjugate to $q$. The sharp Hausdorff-Young inequality of Beckner [2] states that (1.1) $\|\hat f\|_q\le\mathbf C_q^d\|f\|_{q'}$ for all $f\in L^{q'}(\mathbb R^d)$, where $\mathbf C_q=p^{1/2p}q^{-1/2q}$." The same statement is in Christ, *A sharpened Hausdorff-Young inequality*, arXiv:1406.1210, (1.2), (1.3). With $d=n$, $p=r$, $q=r'$ this is (HY) for $1<r<2$; for $r=2$ (HY) is Plancherel's theorem.

**Literature** (arXiv and web, 08:20–08:24 PT, after the proof had been written down).

- For $k<\frac n2$ Corollary 2 answers Question 3 of A. Koldobsky, G. Paouris and M. Zymonopoulou, *Isomorphic properties of intersection bodies* (arXiv:1105.2629). They ask for $|I_kK|\le|I_kB_K|$ for all $1\le k\le n-1$; for $k>\frac n2$ the inequality is reversed (Corollary 3).
- Corollary 4 is Question 1 of V. Yaskin, *On a generalization of Busemann's intersection inequality*, J. Funct. Anal. 287 (2024), no. 8, Paper No. 110561 (arXiv:2208.03882), for real exponents; he proves it for bodies that are close to the Euclidean ball. His relation (4), quoted from Koldobsky's book, is Lemma 5 in another normalization of the Fourier transform.
- I found no later paper with the general case, and no inequality like Theorem 1. As far as I could find out, Theorem 1 and the general case of the corollaries are new. This was a short search, not a complete one.

**Disclosure.** The searches showed no text from an older copy of this repository. At 08:17 PT, after the proof was complete, a search in `/tmp` for a copy of a paper on the Hausdorff–Young inequality listed the names of two scratch folders of other workers on this problem that contain arXiv:1406.1210. I did not open them and took the paper from arXiv.

## Appendix: script for (iv) and (v)

```python
import numpy as np
from scipy.special import gammaln, roots_jacobi, eval_jacobi
rng = np.random.default_rng(1); om = lambda n: 2*np.pi**(n/2)/np.exp(gammaln(n/2))
lam = lambda n, k, m: (-1j)**m*np.exp((n/2-k)*np.log(np.pi)+gammaln((m+k)/2)-gammaln((m+n-k)/2))   # eigenvalues of F -> F^ on S
A = lambda n, k: lam(n, k, 0).real*om(n)**(2*k/n-1)
N = 2048; m = np.abs(np.fft.fftfreq(N, 1/N)).astype(int); th = np.arange(N)*2*np.pi/N               # n = 2
def quot2(F, k):
    H = np.fft.ifft(np.fft.fft(F)*lam(2, k, m)); nr = lambda f, e: np.mean(abs(f)**e*2*np.pi)**(1/e)
    return nr(H, 2/k)/nr(F, 2/(2-k))/A(2, k)
for k in (.1, .3, .5, .7, .9, .97):
    r = []
    for i in range(300):
        d = rng.integers(1, 40); c = rng.normal(size=2*d+1)+1j*rng.normal(size=2*d+1)*(i % 2)
        F = sum(c[j+d]*np.exp(1j*j*th) for j in range(-d, d+1)); r.append(quot2(np.exp(5*F.real/abs(F).max()) if i % 3 == 0 else F, k))
    print(k, 'random: %.5f   ellipse: %.10f' % (max(r), quot2((7*np.cos(th)**2+np.sin(th)**2)**(-(2-k)/2), k)))
def zonal(n, k, M=110):                                                                             # functions of theta_1
    al = (n-3)/2; x, w = roots_jacobi(160, al, al); P = np.array([eval_jacobi(j, al, al, x)/eval_jacobi(j, al, al, 1.) for j in range(M)])
    T = (P.T*(np.array([lam(n, k, j) for j in range(M)])/(P**2*w).sum(1)))@(P*w); q = n/k; out = []
    nr = lambda F, e: (np.sum(abs(F)**e*w)*om(n-1))**(1/e); dual = lambda F: abs(T@F)**(q-2)*(T@F).conj()
    for s in range(12):
        F = np.exp(sum(2*rng.normal()*P[j] for j in range(9)))*(np.sign(sum(rng.normal()*P[j] for j in range(6))) if s % 2 else 1)+0j; h = []
        for i in range(400): h.append(nr(T@F, q)/nr(F, n/(n-k))/A(n, k)); F = dual(dual(F)); F /= nr(F, 2)
        out.append((h[0], h[-1], max(h)))
    return 'start %.3f to %.3f, end %.6f to %.6f, largest %.9f' % (min(o[0] for o in out), max(o[0] for o in out), min(o[1] for o in out), max(o[1] for o in out), max(o[2] for o in out))
for n, k in ((3, 1.), (3, 1.4), (5, 2.), (7, 2.), (7, 3.), (8, 3.)): print(n, k, zonal(n, k))
```
