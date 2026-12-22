Curated by Paata Ivanisvili

# $Sp(3)$-invariant convex bodies in $\mathbb R^{14}$: constant $P_K$ and $M_K$ force a ball, without any closeness assumption

Problem id: N110. Fourth report of Constructor A in this folder, 22 December 2026, 12:31–12:55 PT. It continues `constructor_A.md` ([A]), `constructor_A2.md` ([A2]) and `constructor_A3.md` ([A3]), which are not changed.

**Status: PARTIAL for N110 (the question stays open). For $Sp(3)$-invariant bodies in $\mathbb R^{14}$ the question is settled completely.** Together with [A3], the only symmetry classes of cohomogeneity one that are left are those in $\mathbb R^5$ and $\mathbb R^{26}$, and there only bodies that are not close to the ball ([A2]).
Not claimed: $\mathbb R^5$, $\mathbb R^{26}$ far from the ball; N110; Lemma V.

## 1. Claims

$\mathbb R^{14}$ is the space of traceless Hermitian $3\times3$ matrices over $\mathbb H$ with $\langle x,y\rangle=\operatorname{Re}\operatorname{tr}xy$; $G=Sp(3)$ acts by $g\cdot x=gxg^*$. So $m=4$, $n=13$ in the notation of [A].

> **Theorem 19.** Let $K\subset\mathbb R^{14}$ be a $G$-invariant convex body for which $P_K$ and $M_K$ are constant on $S^{13}$. Then $K$ is a ball.

No smoothness is assumed.

> **Corollary 20.** In Corollary 6 of [A2] the dimensions $8$ and $14$ can be removed from the list of exceptional dimensions. So a convex body $K\subset\mathbb R^d$ with $P_K$ and $M_K$ constant whose symmetry group has an orbit of codimension at most one in $S^{d-1}$ is a ball, except possibly if $d\in\{5,26\}$ and $K$ is not close to a ball.

> **Proposition 21 (section formula).** Let $\mathbb F=\mathbb R,\mathbb C,\mathbb H$, $m=1,2,4$, and let $K$ be an invariant convex body in the space of traceless Hermitian $3\times3$ matrices over $\mathbb F$, given by the function $z(\eta)$, $\eta_-\le\eta\le\eta_+$, of [A3, Lemma 15]. Let $u=\operatorname{diag}(u_1,u_2,u_3)$, $u_1>u_2>u_3$, be a unit vector, $a=u_1-u_2$, $b=u_2-u_3$, $\ell=\sqrt{\frac32}\,\eta$, $T=t+2\ell u_2$. With a constant $C>0$ that depends only on $m$
> $$\mathrm{vol}_n\big(K\cap(u^\perp+tu)\big)=\frac C{(ab(a+b))^{m-1}}\int_{\eta_-}^{\eta_+}\!\!d\eta\int_0^a\!\!dx\int_0^b\!\!dy\;W^{\frac m2-1}\int_0^{z(\eta)/2}\!\!p^m\Big(p-\frac{(T+2\ell x)(T-2\ell y)}{(x+y)^2}\Big)_+^{\frac m2-1}dp,\tag{1.1}$$
> $$W=xy(a-x)(a+y)(b+x)(b-y).$$

**Ledger.** Theorem 19, Corollary 20, Proposition 21 [proved], given [A], [A2] (Theorem 2 of [A] in the form of Lemma 8 of [A2]) and Lemma 15 of [A3]. The three elementary integrals (3.1) [computer algebra, `code_A4/integrals.py`; they are integrals of rational functions of two variables]. Numerical checks (Section 7) [numerical, not used].

**The idea.** As in $\mathbb R^8$ everything happens near $q=\frac1{\sqrt2}\operatorname{diag}(1,0,-1)$, where the largest section is central, so that $c_2-c_1=(P_K-A_K)(q)$. But for $m=4$ the linear relation of [A] contains the fourth derivative of $M_K-A_K$. The section formula (1.1), which uses the middle eigenvalue and its eigenline as coordinates, shows that the sections near $q$ depend on $t$ in a very simple way. The fourth-order terms that are not quadratic in the deviation from the ball have a favourable sign by convexity of $\tau\mapsto\tau^4$. The rest is the Cauchy–Schwarz inequality.

## 2. Proof of the section formula

Let $x$ have the eigenvalues $\lambda_1>\lambda_2>\lambda_3$. Let $\lambda=\lambda_2$, let $v\in\mathbb FP^2$ be its eigenline, and let $Y=(x-\lambda)|_{v^\perp}$, a Hermitian operator on $v^\perp\cong\mathbb F^2$ with $\det Y=(\lambda_1-\lambda)(\lambda_3-\lambda)<0$ and $\operatorname{tr}Y=-3\lambda$. Let $Y_0$ be its traceless part, an element of $\mathbb R^{m+1}$ with $|Y_0|=\varrho$ if the eigenvalues of $Y_0$ are $\pm\varrho$. In the coordinates $(\lambda,v,Y_0)$
$$dx=\text{const}\cdot|\det Y|^m\,d\lambda\,dv\,dY_0 ,\tag{2.1}$$
because an infinitesimal rotation $w\in\operatorname{Hom}(v,v^\perp)\cong\mathbb F^2$ of $v$ changes $x$ by the off-diagonal block $-Yw$, and $w\mapsto Yw$ has the real determinant $|\det Y|^m$.
In the coordinates of [A3], $\eta=\frac{\sqrt6}2\lambda$ and $\xi^2-3\eta^2=2(\lambda_1-\lambda_2)(\lambda_2-\lambda_3)=-2\det Y$. So by [A3, Lemma 15] (its proof is the same for all $\mathbb F$) $x\in K$ if and only if $\eta_-\le\eta\le\eta_+$ and $0<p\le z(\eta)/2$, where $p:=-\det Y$.

Let $u_v$ be the compression of $u$ to $v^\perp$, with the eigenvalues $\alpha\ge\beta$, and $\varsigma=\frac{\alpha-\beta}2$. As $\operatorname{tr}u=0$, $\langle x,u\rangle=\operatorname{Re}\operatorname{tr}(Yu_v)=-\frac{3\lambda}2(\alpha+\beta)+2\varsigma Y_\parallel$, where $Y_\parallel$ is the component of $Y_0$ in the direction of the traceless part of $u_v$. So $\langle x,u\rangle=t$ means $Y_\parallel=\frac{t+\ell(\alpha+\beta)}{\alpha-\beta}$, $\ell=\frac32\lambda=\sqrt{\frac32}\eta$. If $Y_\perp\in\mathbb R^m$ is the rest of $Y_0$, then $p=\varrho^2-\frac94\lambda^2=|Y_\perp|^2+Y_\parallel^2-\ell^2$, and
$$|Y_\perp|^2=p+\ell^2-\frac{(t+\ell(\alpha+\beta))^2}{(\alpha-\beta)^2}=p-\frac{(t+2\ell\alpha)(t+2\ell\beta)}{(\alpha-\beta)^2},\qquad dY_\perp=\text{const}\cdot|Y_\perp|^{m-2}\,dp\,d\omega .$$
So the volume of the section is a constant times $\int d\eta\int_{\mathbb FP^2}\frac{dv}{\alpha-\beta}\int_0^{z/2}p^m\big(p-\frac{(t+2\ell\alpha)(t+2\ell\beta)}{(\alpha-\beta)^2}\big)_+^{\frac m2-1}dp$.
Finally the distribution of $(\alpha,\beta)$ for a random $v$: the numbers $a_i=|v_i|^2$ have the density const$\cdot(a_1a_2a_3)^{\frac m2-1}$ on the simplex, and $\alpha,\beta$ are the zeros of $\sum_ia_i\prod_{k\ne i}(u_k-\cdot)$. So $a_i=\frac{(u_i-\alpha)(u_i-\beta)}{\prod_{k\ne i}(u_i-u_k)}$, $u_1\ge\alpha\ge u_2\ge\beta\ge u_3$, and $\big|\frac{\partial(a_1,a_2)}{\partial(\alpha,\beta)}\big|=\frac{\alpha-\beta}{\prod_{i<k}(u_i-u_k)}$. The density of $(\alpha,\beta)$ is const$\cdot\frac{(\alpha-\beta)\prod_i|(u_i-\alpha)(u_i-\beta)|^{m/2-1}}{\prod_{i<k}(u_i-u_k)^{m-1}}$. With $\alpha=u_2+x$, $\beta=u_2-y$ this is (1.1). $\square$

## 3. The sections near $q$ for $m=4$

From now on $m=4$. Let $u=u_\varepsilon=\cos\varepsilon\,q+\sin\varepsilon\,q'$ as in [A3], so $u_2=\frac{2\sin\varepsilon}{\sqrt6}$, $2\ell u_2=2\eta\sin\varepsilon$, $a+b=\sqrt2\cos\varepsilon$, $a-b=-\sqrt6\sin\varepsilon$, $ab=\cos2\varepsilon-\frac12$. Let $a(\varepsilon,t)=\mathrm{vol}_{13}(K\cap(u_\varepsilon^\perp+tu_\varepsilon))$. ($a$ without arguments is the number $u_1-u_2$.) The exponent $\frac m2-1$ is $1$. The integrals
$$\int_0^a\!\!\int_0^b\frac{W}{(x+y)^2}=\frac{a^3b^3}{12},\qquad\int_0^a\!\!\int_0^b\frac{2(x-y)W}{(x+y)^2}=\frac{a^3b^3(a-b)}{18},\qquad\int_0^a\!\!\int_0^b\frac{4xyW}{(x+y)^2}=\frac{a^4b^4}{18},\tag{3.1}$$
$\int_0^a\int_0^bW=\frac{a^3b^3}{144}(2(a+b)^2+ab)$ are elementary. Let $S=\int z^5d\eta$ and $J=\int\eta z^5d\eta$ (integrals without limits are over $[\eta_-,\eta_+]$). $U>0$ is a constant that depends only on $C$: $U=\frac2{1920}\cdot\frac C{2\sqrt2}$.

**Lemma 22.** For $|t|\le c|\varepsilon|$, uniformly as $\varepsilon\to0$,
$$a(\varepsilon,t)-a(\varepsilon,0)=-\frac U{2\cos^3\varepsilon}\big(S\,t^2+2J\,t\sin\varepsilon\big)+\frac54U\int z^4\big[(t+2\eta\varepsilon)^4-(2\eta\varepsilon)^4\big]d\eta+o(\varepsilon^4),\tag{3.2}$$
$$A_K(q)=a(0,0)=\frac U{64}\int z^5(5\xi^2+\eta^2)\,d\eta .\tag{3.3}$$

*Proof.* Write $(p-k)_+=p-k+(k-p)_+$, $k=\frac{(T+2\ell x)(T-2\ell y)}{(x+y)^2}=\frac{T^2+2\ell T(x-y)-4\ell^2xy}{(x+y)^2}$. The part $p-k$ gives, by (3.1), $\int_0^{z/2}p^5dp=\frac{z^6}{384}$, $\int_0^{z/2}p^4dp=\frac{z^5}{160}$, and $(a+b)^3=2\sqrt2\cos^3\varepsilon$, the constant $C_1=\frac C{2\sqrt2}$ times
$$\frac1{\cos^3\varepsilon}\int\Big[\frac{z^6}{384}\cdot\frac{2(a+b)^2+ab}{144}+\frac{z^5}{160}\Big(\ell^2\frac{ab}{18}-\ell T\,\frac{a-b}{18}-\frac{T^2}{12}\Big)\Big]d\eta .$$
Here $-\ell T\frac{a-b}{18}=\frac{3\eta T\sin\varepsilon}{18}=\frac{2\eta T\sin\varepsilon}{12}$, and with $T=t+2\eta\sin\varepsilon$: $2\eta\sin\varepsilon\,T-T^2=-t\,T=-t^2-2\eta t\sin\varepsilon$. So the part that depends on $t$ is $-\frac1{1920\cos^3\varepsilon}\int z^5(t^2+2\eta t\sin\varepsilon)d\eta$; this is the first term of (3.2), because $U=\frac2{1920}C_1$.
For $\varepsilon=t=0$ we have $\ell^2=\frac32\eta^2$, $(a+b)^2=2$, $ab=\frac12$, and the bracket is $\frac{z^6}{384\cdot32}+\frac{z^5\eta^2}{160\cdot24}=\frac{z^5(5z+16\eta^2)}{61440}$, $5z+16\eta^2=5\xi^2+\eta^2$. This is (3.3), since $\frac{1}{61440}=\frac1{64}\cdot\frac{2}{1920}$.
*The part $(k-p)_+$.* We have $W=a^2b^2xy(1+O(x+y))$, $k\le\frac{T^2+2|\ell T|(x+y)}{(x+y)^2}$. On $\{k>p\}$ we have $x+y\le r_p:=\frac{|T|}{\sqrt p}+\frac{2|\ell T|}p$. So $\int\!\int W(k-p)_+\le C\int_0^{r_p}r^3\frac{T^2+2|\ell T|r}{r^2}dr\le CT^4(p^{-1}+p^{-3})$, and after multiplication with $p^4$ this is integrable on $(0,\frac z2)$ and bounded by $CT^4$. Put $x=|\varepsilon|\tilde x$, $y=|\varepsilon|\tilde y$, $t=\tau\varepsilon$; by dominated convergence, uniformly for bounded $\tau$, the contribution divided by $\varepsilon^4$ tends to
$$C\,\frac{(ab)^2}{(ab)^3(a+b)^3}\Big|_{\varepsilon=0}\int d\eta\int_0^{z/2}p^4\,g(p,\ell,\tau+2\eta)\,dp,\qquad g(p,\ell,\theta)=\int_0^\infty\!\!\int_0^\infty xy\Big(\frac{(\theta+2\ell x)(\theta-2\ell y)}{(x+y)^2}-p\Big)_+dxdy .$$
*Claim: $g=\frac{\theta^4}{24p}$ for all $\ell$.* By scaling and the symmetry $x\leftrightarrow y$ let $\theta=1$. Put $r=x+y$, $x-y=r\zeta$; $(1+2\ell x)(1-2\ell y)=(1+\ell r\zeta)^2-\ell^2r^2$. With $R=\sqrt{p+\ell^2}$, $r_\zeta=(R-\ell\zeta)^{-1}$:
$$g=\frac18\int_{-1}^1(1-\zeta^2)\int_0^{r_\zeta}\big[r(1+\ell\zeta r)^2-R^2r^3\big]dr\,d\zeta=\frac18\int_{-1}^1(1-\zeta^2)\Big[\frac{r_\zeta^2}4+\frac{\ell\zeta}6r_\zeta^3\Big]d\zeta .$$
As $2\ell r_\zeta^3=\frac d{d\zeta}r_\zeta^2$, integration by parts gives $\frac18\int_{-1}^1\big[\frac{1-\zeta^2}4-\frac{1-3\zeta^2}{12}\big]r_\zeta^2d\zeta=\frac1{48}\int_{-1}^1\frac{d\zeta}{(R-\ell\zeta)^2}=\frac1{48}\cdot\frac2{R^2-\ell^2}=\frac1{24p}$.
As $ab=\frac12$ at $\varepsilon=0$, the contribution is $C_1\cdot2\,\varepsilon^4\int\frac{(\tau+2\eta)^4}{24}\cdot\frac{(z/2)^4}4d\eta+o(\varepsilon^4)$, and $\frac{2}{24\cdot64}=\frac1{768}=\frac54\cdot\frac{2}{1920}$. This is the second term of (3.2) (for $t=0$ it is the term that is subtracted). $\square$

**Lemma 23.** Let $M_K$ be constant, $N(\varepsilon)=M_K(u_\varepsilon)-A_K(u_\varepsilon)$, $\tau=-J/S$. Then $N(\varepsilon)=N_2\varepsilon^2+n_4\varepsilon^4+o(\varepsilon^4)$,
$$N_2=\frac U2\tau^2S,\qquad n_4=\frac7{12}U\tau^2S+\frac54U\int z^4\big[(\tau+2\eta)^4-16\eta^4\big]d\eta .\tag{3.4}$$

*Proof.* $a(0,\cdot)$ is even since $-q\in Gq$, $a(0,\cdot)^{1/13}$ is concave, and $a(0,t)-a(0,0)=-\frac U2St^2+O(t^4)$; so $0$ is the only maximum point of $a(0,\cdot)$, and the maximum points $t(\varepsilon)$ of $a(\varepsilon,\cdot)$ tend to $0$. The formulas in the proof of Lemma 22 (the part $(k-p)_+$ is $O(T^4)=O(t^4+\varepsilon^4)$) give $a(\varepsilon,t)-a(\varepsilon,0)\le-\frac U4St^2+C'(|\varepsilon t|+\varepsilon^4)$ for small $\varepsilon,t$. At $t(\varepsilon)$ the left side is $\ge0$, so $t(\varepsilon)=O(\varepsilon)$, and (3.2) can be used. The first term in (3.2) has the maximum $\frac U2\frac{J^2}S\frac{\sin^2\varepsilon}{\cos^3\varepsilon}=\frac U2\tau^2S(\varepsilon^2+\frac76\varepsilon^4)+O(\varepsilon^6)$ at $t=\tau\sin\varepsilon$; the second term changes the maximum by its value at $t=\tau\varepsilon$, up to $o(\varepsilon^4)$. With $\tau^2S=J^2/S$ this is (3.4). $\square$

## 4. Projection minus central section at $q$

**Lemma 24.** For $x=\xi q+\eta q'\in\overline{D^+}$, $x\ne0$, with $C_W$ from Weyl's formula $\int_{\mathbb R^{14}}g\,dx=C_W\int_{D^+}g\,\pi^4d\xi d\eta$:
$$f_*(x):=\int_G|\langle x,g\cdot q\rangle|\,dg=\frac U{960\,C_W}\cdot\frac{139\xi^4+66\xi^2\eta^2-9\eta^4}{\xi^3}.$$

*Proof.* Let $e_*(x)=\int_G\delta_0(\langle x,g\cdot q\rangle)dg$, so $A_K(q)=\int_Ke_*dx=C_W\int_{K\cap D^+}e_*\pi^4d\xi d\eta$ for all $K$. Compare with (3.3). As $z=\xi^2-3\eta^2$ vanishes on the walls, $C_W\pi^4e_*=\frac U{64}\partial_\xi[z^5(5\xi^2+\eta^2)]=\frac{5U}{16}\xi z^4(3\xi^2-\eta^2)$. As $\pi=\xi z$, $e_*=\frac{5U}{16C_W}\frac{3\xi^2-\eta^2}{\xi^3}$. We have $\Delta f_*=2e_*$.
On $D^+$ the Laplacian of invariant functions is $\partial_\xi^2+\partial_\eta^2+\frac{4}{\pi}(\pi_\xi\partial_\xi+\pi_\eta\partial_\eta)$, $\frac{\pi_\xi}\pi=\frac{3(\xi^2-\eta^2)}{\xi z}$, $\frac{\pi_\eta}\pi=-\frac{6\eta}z$. For $g=139\xi+66\frac{\eta^2}\xi-9\frac{\eta^4}{\xi^3}$ we get
$$g_{\xi\xi}+g_{\eta\eta}=\frac{132\xi^4+24\xi^2\eta^2-108\eta^4}{\xi^5},\qquad\frac4\pi(\pi_\xi g_\xi+\pi_\eta g_\eta)=\frac{4(417\xi^4-156\xi^2\eta^2+27\eta^4)}{\xi^5},$$
so $\Delta g=600\,\frac{3\xi^2-\eta^2}{\xi^3}$, and $\Delta\big(\frac U{960C_W}g\big)=2e_*$. The difference $f_*-\frac U{960C_W}g$ (extended as an invariant function) is continuous on $\mathbb R^{14}$, homogeneous of degree $1$, and harmonic outside the set of matrices with a double eigenvalue, which has codimension $5$; so it is harmonic on $\mathbb R^{14}$, hence linear, and $0$ by invariance. $\square$

**Lemma 25.** With $\Lambda=\xi\xi'+\eta=\frac{z'}2+4\eta$ along the arc,
$$(P_K-A_K)(q)\ \ge\ \frac U{40}\int\xi^2z^4\Lambda^2\,d\eta .$$

*Proof.* As in [A3, Proposition 16], $(P_K-A_K)(q)=\frac12\int_{\partial K}[f_*(N)-\langle N,\nabla f_*(x)\rangle]d\mathcal H^{13}$. Let $v=\frac\eta\xi$, $w=\frac{N_\eta}{N_\xi}=-\xi'$; $|v|,|w|\le\frac1{\sqrt3}$. With $\varphi(v)=139+66v^2-9v^4$ the integrand is $\frac{U}{960C_W}N_\xi[\varphi(w)-\varphi(v)-\varphi'(v)(w-v)]=\frac U{960C_W}N_\xi(w-v)^2[66-9(w^2+2wv+3v^2)]$, and $w^2+2wv+3v^2\le2$. So the bracket is at least $48$. Finally $d\mathcal H^{13}=C_W\pi^4ds$, $N_\xi ds=d\eta$, $\pi^4(w-v)^2=\xi^2z^4\Lambda^2$, and $\frac12\cdot\frac{48}{960}=\frac1{40}$. $\square$

## 5. The linear relation

Let $P_K\equiv c_2$ and $M_K\equiv c_1$. As $-q\in Gq$, the largest section orthogonal to $q$ is central, so $c_2-c_1=(P_K-A_K)(q)$. By Theorem 2 of [A] (Lemma 8 of [A2] for bodies without smoothness), $c_2-c_1=-\ell_4(N)$, where $N=M_K-A_K$ is a function of $s=F(u)$, of class $C^4$ near $s=0$, $N(0)=0$, and by (1.1) of [A] $-\ell_4(N)=4[N]_2-\frac83[N]_4$, $[N]_k$ the Taylor coefficient of $s^k$ at $0$. For $u=u_\varepsilon$ we have $s=-\sin3\varepsilon$, so $\varepsilon^2=\frac{s^2}9+\frac{s^4}{27}+\dots$, $[N]_2=\frac{N_2}9$, $[N]_4=\frac{N_2}{27}+\frac{n_4}{81}$. So
$$c_2-c_1=\frac{28}{81}N_2-\frac8{243}n_4=U\Big\{\frac{112}{729}\,\tau^2S-\frac{10}{243}\int z^4\big[(\tau+2\eta)^4-16\eta^4\big]d\eta\Big\}.\tag{5.1}$$

## 6. Proof of Theorem 19

By convexity $(\tau+2\eta)^4-16\eta^4\ge32\eta^3\tau$. Let $J_3=\int\eta^3z^4d\eta$. As $\tau=-J/S$, (5.1) gives
$$c_2-c_1\le\frac U{729\,S}\,J\,(112J+960J_3).\tag{6.1}$$
$z$ vanishes at $\eta_\pm$. So $\int z^5\Lambda=\int z^5(\frac{z'}2+4\eta)=4J$, and $\int z^4\eta^2\Lambda=\frac1{10}\int(z^5)'\eta^2+4J_3=-\frac15J+4J_3$, that is, $J_3=\frac14\int z^4\Lambda(\eta^2+\frac z{20})d\eta$. Hence $112J+960J_3=\frac14\int z^4\Lambda(160z+960\eta^2)d\eta=40\int z^4\Lambda(\xi^2+3\eta^2)d\eta$, and
$$c_2-c_1\le\frac{10\,U}{729\,S}\int z^5\Lambda\,d\eta\int z^4(\xi^2+3\eta^2)\Lambda\,d\eta .\tag{6.2}$$
*Two integrals.* (i) $\int\frac{z^6}{\xi^2}d\eta\le S$, since $z\le\xi^2$. (ii) $\int z^4\frac{(\xi^2+3\eta^2)^2}{\xi^2}d\eta\le\frac{13}5S$. Proof of (ii): $\xi^2+3\eta^2=z+6\eta^2$, $\xi^2=z+3\eta^2$, and $(z+6\eta^2)^2\le(z+3\eta^2)(z+12\eta^2)$; so the left side is at most $S+12\int z^4\eta^2$. By parts, $S=-5\int z^4z'\eta=30\int z^4\eta^2-10\int z^4\eta\xi\xi'$. As $|\xi'|\le\frac1{\sqrt3}$, $\eta\xi\xi'\le\frac{|\eta|\xi}{\sqrt3}\le\frac{\xi^2}6+\frac{\eta^2}2=\frac z6+\eta^2$. So $30\int z^4\eta^2\le S+\frac{10}6S+10\int z^4\eta^2$, that is, $\int z^4\eta^2\le\frac2{15}S$, and $1+\frac{24}{15}=\frac{13}5$.

By the Cauchy–Schwarz inequality for the two factors in (6.2), with the weight $\xi^2z^4\Lambda^2$, and by Lemma 25,
$$c_2-c_1\le\frac{10\,U}{729}\sqrt{\frac{13}5}\int\xi^2z^4\Lambda^2d\eta\le\frac{400}{729}\sqrt{\frac{13}5}\,(P_K-A_K)(q)=\frac{400}{729}\sqrt{\frac{13}5}\,(c_2-c_1),\qquad\frac{400}{729}\sqrt{\frac{13}5}<0.89 .$$
As $c_2\ge c_1$, we get $c_2=c_1$ and $(P_K-A_K)(q)=0$. By Lemma 25 $\Lambda=\xi\xi'+\eta=0$, so $\xi^2+\eta^2$ is constant along the arc and $K$ is a ball. $\square$

*Corollary 20* follows from [A2, Corollary 6], [A3, Corollary 13] and Theorem 19, because in $\mathbb R^{14}$ the isoparametric families with three principal curvatures are the orbits of $G$ up to an isometry [Car39]. $\square$

**Remarks.** 1. The constant $0.89$ is not sharp: numerically the largest value of the right side of (5.1) divided by $(P_K-A_K)(q)$ over all invariant convex bodies is $0.394$; for bodies near the ball with $\varphi=F$ it is $\frac5{13}$.
2. $\mathbb R^{26}$ ($F_4$, $m=8$): the relation of [A] has order $8$. The method should work with the exponent $3$ in (1.1), but we have not done it (also (2.1) would have to be justified for octonions). $\mathbb R^5$ ($m=1$): (1.1) has the exponent $-\frac12$, and the relation $c_2-c_1=\int_0^1(M_K-A_K)s^{-2}ds$ involves all directions.

## 7. Numerical checks (not used)

`code_A4/check_r14.py`: $A_K(q)$, $(P_K-A_K)(q)$, $a_{tt}(0,0)$, $a_{t\varepsilon}(0,0)$, $N_2$ and $n_4$ from the formulas above, against independent quadrature over 13-dimensional hyperplanes, for two bodies: agreement in 8 digits for $A_K(q)$ and $(P_K-A_K)(q)$, in 6 digits for the derivatives, in 4 to 5 digits for $N_2$ and in 3 digits for $n_4$ (which is found by extrapolation). `code_A4/integrals.py`: the integrals (3.1) by computer algebra. `code_A4/supremum.py`: for bodies far from the ball (among them bodies with nearly a vertex, and random ones) the inequalities (6.2), Lemma 25 and the final one, and the number $0.394$ of Remark 1.

## 8. Steps an auditor should attack hardest

1. Proposition 21: (2.1), the constraint $\langle x,u\rangle=t$, the density of $(\alpha,\beta)$.
2. (3.1); Lemma 22: the part $(k-p)_+$, dominated convergence, and the claim $g=\theta^4/(24p)$; the ratio $\frac54$.
3. Lemma 23: the order $\varepsilon^4$ of the maximum.
4. Lemma 24: $\Delta g$ and the uniqueness argument.
5. (5.1): conversion from $s$ to $\varepsilon$ and the coefficients of $\ell_4$.
6. Section 6: signs in (6.1) ($\tau=-J/S$), the integrations by parts, (ii).

## 9. Proposed text for the sheet N110 (after item (vi) of [A3])

```latex
The same is true for the $Sp(3)$-invariant convex bodies in the space $\R^{14}$ of traceless Hermitian $3\times3$ matrices over the quaternions: if $P_K$ and $M_K$ are constant, then $K$ is a ball, without any assumption on smoothness or closeness to a ball. So among the
symmetry groups with an orbit of codimension at most one in the sphere only two classes are left, $SO(3)$ in $\R^5$ and $F_4$ in $\R^{26}$, and there only bodies that are not close to a ball.
```

Bibliography: as in `constructor_A.md` and `constructor_A3.md` ([Car39]: É. Cartan, *Sur des familles remarquables d'hypersurfaces isoparamétriques dans les espaces sphériques*, Math. Z. 45 (1939), 335–367).
