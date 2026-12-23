Curated by Paata Ivanisvili

# Constructor A: the $L^p$ Poincaré inequality with constant $1$ below $p=\frac43$: solved in Gauss space for $p\ge\frac87$; on the cube a new lower bound, and why the $q=4$ certificate does not repeat at $q=6$

Problem ids: **N207** (constants $c_p$, $T_p$ on the cube) and **N205** ($\kappa_p=c_p^{1/p}$, and its Gaussian version, item (vi)). Fixed target F2 of the sixteenth pass.
Times (PT, Monday 21 December 2026): start 14:35; first Gaussian certificate 15:12; exact verification 15:14; this version 15:59.

**STATUS: PARTIAL.** *The assigned statement, the dual inequality on the cube at $q=6$ and $q=8$, is not proved.* What is proved instead:

1. **Theorem 1 (Gauss space, every dimension).** For all $p\in[\frac87,2]$, all $N\ge1$ and all $\varphi\in W^{1,p}(\gamma_N)$,
$$\int|\varphi|^pd\gamma_N-\Bigl|\int\varphi\,d\gamma_N\Bigr|^p\le\int|\nabla\varphi|^pd\gamma_N .$$
   This is the central limit case of the target. It rests on the dual inequality in one Gaussian variable at $q=8$, proved by a certificate in exact rational arithmetic (two differently organised scripts, about one second each), on exact interpolation, and on Ehrhard's rearrangement.
   It was known before for $p\in[\frac43,2]$ (`targets/cube-poincare-duality`, audited) and near $p=2$ (N205, item (vi)). Numerically it fails for $p<1.1156$.
2. **Theorem 2 (cube).** For all $1<p\le\frac43$, all $n$ and all $f:\{-1,1\}^n\to\mathbb R$: $\ \mathbb E|f|^p-|\mathbb Ef|^p\le(\pi/2)^{4-3p}\,\mathbb E|\nabla f|^p$. So $c_p,T_p\ge(2/\pi)^{4-3p}$, which is larger than every bound on the sheets of N205 and N207 for $1<p<\frac43$, and tends to $1$ as $p\uparrow\frac43$.
   It uses the quartic inequality (Theorem Q) of `targets/cube-poincare-duality/constructor_A.md`.
3. **Where the certificate scheme stands at $q=6$ (numerical).** The scheme that proves $q=4$ (a flow parameter and sums of squares of local features) fails at $q=6$ for the natural analogues of the $q=4$ features, already in the central limit regime. With $30$ features and two flow parameters that regime becomes feasible, with a margin of about $3\%$. That success does not seem to carry over to the cube: with the same features, all their degenerations and the same flows, the program appears to have no solution there, even for mean-zero $g$. §7 gives the numbers and states the missing step.

Not claimed: $c_p=1$ or $T_p=1$ on the cube for any $p<\frac43$; anything about Gauss space for $p<\frac87$; optimality of $\frac87$ or of the exponent $4-3p$.

## 1. Claim ledger
| id | claim | tag |
|---|---|---|
| L | certificate for $q=6$ and $q=8$ in one Gaussian variable (Lemma 3.1) | [proved], exact finite computation |
| D | $\lvert\int g\rvert^q+\int\lvert Bg\rvert^qd\gamma\le\int\lvert g\rvert^qd\gamma$ for $2\le q\le8$, $g$ bounded continuous on $\mathbb R$ (Proposition 3.5) | [proved] §3 |
| T1 | Theorem 1 | [proved] §4; Ehrhard's theorem is cited |
| T2 | Theorem 2 | [proved] §5, given Theorem Q of `cube-poincare-duality` (hostile audit passed; blind reconstruction not finished when this was written) |
| T2' | $c_p,T_p\ge(2/\pi)^{(4-3p)/2}$ for $1<p\le\frac43$ | [conditional on] the bound $\lVert Tg\rVert_\infty\le\sqrt{\pi/2}\,\lVert g\rVert_\infty$ for real $g$, claimed in an unrefereed 2026 preprint (arXiv:2611.09620) |
| R | the dual inequality for every even $q$ if $g$ has non-negative Walsh coefficients (Remark 5.2) | [proved], immediate |
| O | at $q=6$, in the central limit regime, no certificate with the $18$ natural or with $24$ features for the flow parameters tried | [numerical] |
| O' | with $30$ features, the flows $c\in\{1.5,5\}$ and a static square there is one, with $\gamma\approx0.973<1$ | [numerical] |
| O'' | on the cube, for mean-zero $g$ and $\gamma=1$, the same scheme with these features and all their degenerations ($145$ in all) and the same flows appears to have no solution | [numerical], negative, not certified |
| F | dual inequality on the cube at $q=6$, $q=8$ | [failed], not proved |

# Part I. Gauss space

## 2. Setting
$\gamma=\gamma_1$ is the standard Gaussian measure on $\mathbb R$, with density $\rho(x)=(2\pi)^{-1/2}e^{-x^2/2}$; $\gamma_N$ is its $N$-fold product. $W^{1,p}(\gamma_N)$ is the space of weakly differentiable $\varphi$ with $\int(|\varphi|^p+|\nabla\varphi|^p)d\gamma_N<\infty$. Let $\mathcal G$ be the space of bounded continuous $g:\mathbb R\to\mathbb R$. For $g\in\mathcal G$ put $m=\int g\,d\gamma$ and
$$Bg(x)=e^{x^2/2}\int_x^\infty(g(y)-m)e^{-y^2/2}dy=-e^{x^2/2}\int_{-\infty}^x(g(y)-m)e^{-y^2/2}dy .$$
Then $b=Bg$ is $C^1$ and
$$g=m+xb-b'. \tag{2.1}$$
Moreover $|b|\le\sqrt{\pi/2}\,\|g-m\|_\infty$, because $e^{x^2/2}\int_x^\infty e^{-y^2/2}dy$ is decreasing for $x\ge0$ (use the second formula for $x\le0$); by (2.1), $|b'|\le|x||b|+\|g-m\|_\infty$ grows at most linearly. $B$ is linear. (On the cube the corresponding field is $\nabla\Delta^{-1}(g-\mathbb Eg)$; here $b=u'$ with $xu'-u''=g-m$.)

## 3. The dual inequality in one variable
### 3.1 The certificate
**Lemma 3.1.** Let $q\in\{6,8\}$. There are rational numbers $c_{kl}$ ($1\le k\le q$, $0\le l\le k+1$, $k+l$ odd), a positive definite symmetric rational matrix $G$ and a vector $v$ of polynomials with integer coefficients such that, with
$$s(x,b,m)=\frac1{1+x^2}\sum_{k,l}c_{kl}\,b^kx^lm^{q-k},\qquad P(g,m,b,x)=g^q-b^q-m^q+\partial_bs\,(g-m-xb)-\partial_xs+xs,$$
one has $b^4(1+x^2)^2P=\langle v,Gv\rangle$ identically in $g,m,b,x$. Consequently $P\ge0$ for all real $g,m,b,x$.

*Proof.* The numbers $c_{kl}$, the matrix $G$ and the vector $v$ are in `code_A/certificate_q6.json` (md5 5141df6e68fb035c78d567592580932d; $18$ numbers $c_{kl}$, $G$ of size $37$) and `code_A/certificate_q8.json` (md5 c98b1c32c5c7f754db7296735f967443; $28$ numbers, $G$ of size $62$). The denominators in $G$ are at most $2^{17}$. The entries of $v$ are forms of degree $\frac q2+2$ in the four variables $g,m,z,b$ with $z=xb$: monomials $g^im^jz^kb^l$ with $k+l\ge3$, and differences of two monomials with the same $z^kb^l$, $k+l=2$. Note that $b^4(1+x^2)^2=(b^2+z^2)^2$, so both sides of the identity are forms of degree $q+4$ in $(g,m,z,b)$.
The identity and the positive definiteness are finite checks in rational arithmetic, done twice:
`code_A/verify_gauss_1.py` (standard library only) substitutes $z=xb$ by hand, compares the coefficients of the two forms, and computes the pivots of the exact $LDL^T$ factorisation of $G$ (all positive);
`code_A/verify_gauss_2.py` (computer algebra) enters $s$ as a function, differentiates it symbolically, expands $b^4(1+x^2)^2P-\langle v,Gv\rangle$ in $\mathbb Z[g,m,b,x]$ to $0$, and checks that all leading principal minors of $G$ are positive with the fraction-free algorithm of Bareiss.
The last statement: $P\ge0$ for $b\ne0$, and $P$ is continuous. $\square$

*Remark.* $P(m,m,0,x)=0$, which corresponds to equality for constant $g$; this forces $\partial_bs(x,0,m)=-qm^{q-1}$, as both certificates have. $s$ is a calibration: the term added to $g^q-b^q-m^q$ integrates to zero along every admissible $b$.

**Proposition 3.2.** Let $q\in\{6,8\}$ and $g\in\mathcal G$, $m=\int g\,d\gamma$, $b=Bg$. Then $|m|^q+\int|b|^qd\gamma\le\int|g|^qd\gamma$.

*Proof.* $S(x)=s(x,b(x),m)\rho(x)$ is $C^1$, and since $b$ is bounded and $s$ grows polynomially in $x$, $S(x)\to0$ as $|x|\to\infty$. Hence
$$0=\int_{\mathbb R}S'(x)dx=\int(\partial_xs+b'\partial_bs-xs)\,d\gamma ,$$
the integrand being of polynomial growth. By (2.1) $b'=m+xb-g$, so subtracting this from $\int(g^q-b^q-m^q)d\gamma$ gives $\int P(g(x),m,b(x),x)\,d\gamma(x)\ge0$. $\square$

**Lemma 3.3.** For $g\in\mathcal G$: $m^2+\int b^2d\gamma\le\int g^2d\gamma$.

*Proof.* $\int(g-m)^2d\gamma=\int(xb-b')^2d\gamma=\int(x^2b^2-x(b^2)'+b'^2)d\gamma$, and integration by parts gives $\int x(b^2)'d\gamma=\int(x^2-1)b^2d\gamma$. So the left side equals $\int(b^2+b'^2)d\gamma$. $\square$

### 3.2 Exact interpolation
The following is Lemma 4.1 of `targets/cube-poincare-duality/constructor_A.md` with $q_1$ in place of $4$; the proof is repeated.

**Lemma 3.4.** Let $2<q_1<\infty$, let $\mu,\nu$ be finite measures on $X$, $Y$, and let $\mathcal D$ be a vector space of bounded measurable real functions on $X$ such that $\operatorname{sgn}(g)\,a(|g|)\in\mathcal D$ whenever $g\in\mathcal D$ and $a:[0,\infty)\to[0,\infty)$ is continuous and nondecreasing with $a(t)\le t$. Let $R$ be a linear map from $\mathcal D$ to bounded measurable functions on $Y$ with values in a Euclidean space, with $\int|Rg|^2d\nu\le\int g^2d\mu$ and $\int|Rg|^{q_1}d\nu\le\int|g|^{q_1}d\mu$ for all $g\in\mathcal D$. Then $\int|Rg|^qd\nu\le\int|g|^qd\mu$ for all $g\in\mathcal D$ and $q\in[2,q_1]$.

*Proof.* For $r>0$, $t\ge0$ let $\ell_r(t)=\min_{0\le a\le t}((t-a)^2+ra^{q_1})$. The minimiser $a_r(t)$ is unique (strict convexity) and is the inverse function of $a\mapsto a+\frac{rq_1}2a^{q_1-1}$, so it is continuous, increasing and at most $t$. If $h=h_0+h_1$ in the Euclidean space, then $|h_0|^2+r|h_1|^{q_1}\ge\ell_r(|h|)$: if $|h_1|\le|h|$ use $|h_0|\ge|h|-|h_1|$, otherwise the left side is at least $r|h|^{q_1}\ge\ell_r(|h|)$. For $g\in\mathcal D$ let $g_1=\operatorname{sgn}(g)a_r(|g|)$ and $g_0=g-g_1$, both in $\mathcal D$. Then
$$\int\ell_r(|g|)d\mu=\int g_0^2d\mu+r\int|g_1|^{q_1}d\mu\ge\int(|Rg_0|^2+r|Rg_1|^{q_1})d\nu\ge\int\ell_r(|Rg|)d\nu .$$
Since $\ell_r(t)=t^2\ell_{rt^{q_1-2}}(1)$, for $0<\theta<1$ we have $\int_0^\infty\ell_r(t)r^{-1-\theta}dr=\gamma_\theta t^{2+(q_1-2)\theta}$ with $\gamma_\theta=\int_0^\infty\ell_\sigma(1)\sigma^{-1-\theta}d\sigma\in(0,\infty)$, because $0<\ell_\sigma(1)\le\min(1,\sigma)$. Multiply the inequality by $r^{-1-\theta}$, integrate over $r$ (Tonelli) and divide by $\gamma_\theta$: this is the claim for $q=2+(q_1-2)\theta$. $\square$

**Proposition 3.5.** For all $q\in[2,8]$ and $g\in\mathcal G$: $\ |\int g\,d\gamma|^q+\int|Bg|^qd\gamma\le\int|g|^qd\gamma$.

*Proof.* Apply Lemma 3.4 with $q_1=8$, $X=\mathbb R$, $\mu=\gamma$, $\mathcal D=\mathcal G$, $Y=\mathbb R\sqcup\{*\}$, $\nu=\gamma+\delta_*$, $Rg=Bg$ on $\mathbb R$ and $Rg(*)=\int g\,d\gamma$. The two hypotheses are Lemma 3.3 and Proposition 3.2 for $q=8$. $\square$

## 4. Proof of Theorem 1
For $p=2$ this is the classical Gaussian Poincaré inequality. Let $\frac87\le p<2$ and $q=p/(p-1)\in(2,8]$.

*Step 1: $N=1$, $\varphi\in C^1$, $\varphi$ and $\varphi'$ bounded.* Let $\varphi\ne0$, $\psi=|\varphi|^{p-2}\varphi$ ($\psi=0$ where $\varphi=0$). As $p>1$, $\psi\in\mathcal G$, and $|\psi|^q=|\varphi|^p=\varphi\psi$. Let $m=\int\psi\,d\gamma$, $b=B\psi$. Since $\varphi b\rho\to0$ at $\pm\infty$ and $(\varphi b\rho)'=(\varphi'b+\varphi b'-x\varphi b)\rho$, (2.1) gives $\int\varphi(\psi-m)d\gamma=\int\varphi(xb-b')d\gamma=\int\varphi'b\,d\gamma$. By Hölder's inequality on $\mathbb R\sqcup\{*\}$ and Proposition 3.5,
$$\int|\varphi|^pd\gamma=\Bigl(\int\varphi\Bigr)\Bigl(\int\psi\Bigr)+\int\varphi'\,B\psi\,d\gamma\le\Bigl(\Bigl|\int\varphi\Bigr|^p+\int|\varphi'|^p\Bigr)^{1/p}\Bigl(\Bigl|\int\psi\Bigr|^q+\int|B\psi|^q\Bigr)^{1/q}\le\Bigl(\Bigl|\int\varphi\Bigr|^p+\int|\varphi'|^p\Bigr)^{1/p}\Bigl(\int|\varphi|^p\Bigr)^{1-1/p}$$
(all integrals with respect to $\gamma$). Divide by the last factor and take the $p$-th power.

*Step 2: $N=1$, $\varphi\in W^{1,p}(\gamma)$.* $C_c^\infty(\mathbb R)$ is dense in $W^{1,p}(\gamma)$ (cut off and mollify; $\rho$ is bounded above and below on bounded intervals), and $\int|\varphi|^p$, $\int\varphi$, $\int|\varphi'|^p$ are continuous in the norm of $W^{1,p}(\gamma)$.

*Step 3: $N\ge1$.* By Ehrhard's theorem (A. Ehrhard, Math. Scand. 53 (1983) and Ann. Sci. École Norm. Sup. (4) 17 (1984); stated, with a sketch of proof, for signed functions and $1<p<\infty$ in `paper/poincare-cube-lp/main.tex`, theorem "Ehrhard", §"Reduction to dimension one", verified by two passes), for $\varphi\in W^{1,p}(\gamma_N)$ the nondecreasing rearrangement $\varphi^\sharp$ on $(\mathbb R,\gamma)$ has the same law as $\varphi$, belongs to $W^{1,p}(\gamma)$, and $\int|(\varphi^\sharp)'|^pd\gamma\le\int|\nabla\varphi|^pd\gamma_N$. Apply Step 2 to $\varphi^\sharp$. $\square$

# Part II. The cube

## 5. Theorem 2
Notation as in `cube-poincare-duality/constructor_A.md`: $\Omega=\{-1,1\}^n$, $\mathbb E$ the uniform average, $D_jf(x)=\frac12(f(x)-f(S_jx))$, $\nabla f=(D_jf)_j$, $\Delta=\sum_jD_j$, $Tg=\nabla\Delta^{-1}(g-\mathbb Eg)$. We use:
(Q) $|\mathbb Eg|^4+\mathbb E|Tg|^4\le\mathbb Eg^4$ for real $g$ (Theorem Q there);
(D) $\mathbb Efg=(\mathbb Ef)(\mathbb Eg)+\mathbb E\,\nabla f\cdot Tg$ (its (2.1), Parseval's identity);
(I) $\|Tg\|_\infty\le\frac\pi2\|g\|_\infty$.
*Proof of (I)* (Ivanisvili--Li--van Handel--Volberg, arXiv:1811.05584, §3). For $0<r<1$ let $\xi$ have independent coordinates with $\mathbb P(\xi_j=\pm1)=\frac{1\pm r}2$, $N_rg(x)=\mathbb E_\xi g(x\xi)$ (it multiplies the Walsh function $\chi_S$ by $r^{|S|}$) and $\eta_j=(\xi_j-r)/\sqrt{1-r^2}$, which are orthonormal. Then $D_jN_rg(x)=r(1-r^2)^{-1/2}\mathbb E_\xi[\eta_jg(x\xi)]$, so $|\nabla N_rg(x)|\le r(1-r^2)^{-1/2}\|g\|_\infty$ by Bessel's inequality, and $Tg=\int_0^1\nabla N_rg\,\frac{dr}r$. $\square$

**Proposition 5.1.** For $q\ge4$ and real $g$ on $\Omega$: $\ |\mathbb Eg|^q+(\frac2\pi)^{q-4}\mathbb E|Tg|^q\le\mathbb E|g|^q$.

*Proof.* Let $q>4$ and $C=\frac\pi2$. For $\lambda>0$ let $g_1=\max(-\lambda,\min(g,\lambda))$ and $g_0=g-g_1$, so $|g_0|=(|g|-\lambda)_+$ and $\|g_1\|_\infty\le\lambda$. By (I), $|Tg|\le|Tg_0|+C\lambda$, and $|\mathbb Eg|\le|\mathbb Eg_0|+\lambda$. So by (Q) for $g_0$
$$(|\mathbb Eg|-\lambda)_+^4+\mathbb E(|Tg|-C\lambda)_+^4\le|\mathbb Eg_0|^4+\mathbb E|Tg_0|^4\le\mathbb E(|g|-\lambda)_+^4 .$$
Multiply by $\lambda^{q-5}$ and integrate over $\lambda\in(0,\infty)$. For $t\ge0$ and $A>0$, $\int_0^\infty(t-A\lambda)_+^4\lambda^{q-5}d\lambda=A^{-(q-4)}\beta\,t^q$ with $\beta=\int_0^1(1-\mu)^4\mu^{q-5}d\mu\in(0,\infty)$. Divide by $\beta$. $\square$

*Proof of Theorem 2.* Let $1<p\le\frac43$, $q=p/(p-1)\ge4$, $f\ne0$, $\psi=|f|^{p-2}f$, $C=\frac\pi2$ and $\kappa=C^{(q-4)/q}$. By (D), Hölder's inequality (one extra atom for the product of the means) and Proposition 5.1,
$$\mathbb E|f|^p=(\mathbb Ef)(\mathbb E\psi)+\mathbb E(\kappa\nabla f)\cdot(\kappa^{-1}T\psi)\le\bigl(|\mathbb Ef|^p+\kappa^p\mathbb E|\nabla f|^p\bigr)^{1/p}\bigl(|\mathbb E\psi|^q+\kappa^{-q}\mathbb E|T\psi|^q\bigr)^{1/q}\le\bigl(|\mathbb Ef|^p+\kappa^p\mathbb E|\nabla f|^p\bigr)^{1/p}(\mathbb E|f|^p)^{1-1/p}.$$
Hence $\mathbb E|f|^p\le|\mathbb Ef|^p+\kappa^p\mathbb E|\nabla f|^p$, and $\kappa^p=C^{p(1-4/q)}=C^{4-3p}$. $\square$

*Comparison with the known bounds.* For $1<p<\frac43$: $(2/\pi)^{4-3p}>(2/\pi)^p$ since $4-3p<p$. Also $(2/\pi)^{4-3p}>s_{p'}^p$, where $s_\alpha\le1$ decreases in $\alpha$: for $\frac65\le p<\frac43$, $s_{p'}^p\le s_4^{6/5}=(3-\sqrt6)^{3/5}<0.70$ and $(2/\pi)^{4-3p}\ge(2/\pi)^{2/5}>0.83$; for $1<p<\frac65$, $s_{p'}^p\le s_6<0.617$ and $(2/\pi)^{4-3p}>2/\pi>0.636$. So the bound beats $\max\{(2/\pi)^p,s_{p'}^p\}$ for $T_p$, and $\max\{\frac12(2/\pi)^p,s_{p'}^p\}$ for $c_p$.
*Conditional improvement.* If (I) holds with $\sqrt{\pi/2}$ in place of $\frac\pi2$, the same proof gives $c_p,T_p\ge(2/\pi)^{(4-3p)/2}$. This sharp form of (I) is what the unrefereed preprint arXiv:2611.09620 claims (its Theorem 1.1 for $q=2$, in the dual form of its Theorem 2.4); see N206.

**Remark 5.2.** If $q$ is an even integer and all Walsh coefficients of $g$ are non-negative (or become so after changing the signs of some coordinates), then $|\mathbb Eg|^q+\mathbb E|Tg|^q\le\mathbb Eg^q$. Indeed, with $v_S=\hat g(S)/\max(1,|S|)\ge0$, the difference is a sum over $q$-tuples of sets with empty symmetric difference, not all empty, of $\prod_iv_{A_i}$ times
$\prod_i\max(1,|A_i|)-\operatorname{av}_M\prod_{\{i,j\}\in M}|A_i\cap A_j|\ge0$ (average over the perfect matchings $M$ of the $q$ indices), because $|A\cap B|\le|A||B|$. So violations of the dual inequality, which exist for $q=10$ (because $\kappa_{10/9}<1$ by item (iv) of N205), need coefficients of both signs.

## 6. What this says about the sheets
- **N205, item (vi)** (Gauss space): the constant $1$ holds for $p\in[\frac87,2]$ in every dimension. In the notation of the open problem in `paper/poincare-cube-lp/main.tex` (§"Open problems"), $p_G\le\frac87=1.1428\ldots$; its numerical value is $p_*\approx1.1156$, which I reproduced ($R_p=1.00002$ at $p=1.1156$, $1.0246$ at $\frac87$, $0.9944$ at $1.11$).
- **N205 and N207 on the cube.** $c_p=T_p=1$ is known for $p\ge\frac43$. For $\frac87\le p<\frac43$ the central limit theorem gives no obstruction to $c_p=1$, by Theorem 1, and $c_p\ge(2/\pi)^{4-3p}$ by Theorem 2. Whether $c_p=1$ there is open.

## 7. Obstruction: the $q=4$ scheme at $q=6$ [numerical]
*The scheme.* Let $F(g)=\mathbb Eg^6-(\mathbb Eg)^6-\mathbb E|Tg|^6$, $v_S=\hat g(S)/|S|$. As for $q=4$, $F(g)$ is a sum over ordered sextuples $(A_1,\dots,A_6)$ with empty symmetric difference of $\frac1{15}X\prod v_{A_i}$, $X=15\prod_i\max(1,|A_i|)-\sum_M\prod_{\{i,j\}\in M}|A_i\cap A_j|$ (the $15$ perfect matchings $M$), and $F$ along the heat semigroup gives the factor $\frac s6$, $s=\sum|A_i|$. One looks for positive semidefinite $G$ with
$$(\tfrac s6+c)X=\sum_{\text{splittings into two triples}}K_G ,\tag{7.1}$$
$K_G$ the kernel of a sum of squares of *local cubic features*: products $u_{I_1}u_{I_2}u_{I_3}$ of iterated differences of $u=\Delta^{-1}(g-\mathbb Eg)$ and of $\Delta u$, with some indices free and the others summed. In the table below $b_i$, $b_{ij}$ are first and second differences of $u$, $g$ stands for $\Delta u$, and the features have total degree at most six, where a free index counts one, a summed index and a factor $\Delta$ count two (one more for $g^2\partial_ig$).
*Test case.* A dimension-free identity (7.1) can be restricted to sextuples in which every element lies in exactly two of the sets. This is the central limit regime; only $15$ of the $31$ region counts remain. Replace $X$ by $X_\gamma$, in which the number $15$ is replaced by $15\gamma$ (so that a certificate gives $\mathbb E|b|^6\le\gamma\,\mathbb Eg^6$ for mean-zero $g$), and allow several flows at once:
$$\prod_j(\tfrac s6+c_j)\,X_\gamma=\sum_j\prod_{i\ne j}(\tfrac s6+c_i)\sum K_{G_j}+\prod_j(\tfrac s6+c_j)\sum K_{G_0},\qquad G_0,G_j\succeq0. \tag{7.2}$$
The smallest $\gamma$ (`code_A/gaussian_limit_sdp.py`; double precision, trace of the matrices bounded by $100$ for normalised features, residual of the equations below $3\cdot10^{-7}$):

| features | flow $2$ | flows $1,4$ | flows $1.5,5$ | flows $2,6$ | flows $0,1,2,4,8$ |
|---|---|---|---|---|---|
| 18: the analogues of those used for $q=4$, and $\lvert D^2u\rvert^2$ times $g$, $b_i$, $b_{ij}$ | $1.210$ | $1.229$ | $1.179$ | $1.193$ | $1.126$ |
| 24: all with at most one free index; with two: $b_{ij}\lvert b\rvert^2$, $(D^2u\,b)_ib_j$, $gb_ib_j$, $g^2b_{ij}$, $gb_i\partial_jg$; and $b_ib_jb_k$ | $1.157$ | $1.200$ | $1.140$ | $1.126$ | not reliable |
| 30: in addition all with two free and two summed indices | $1.079$ | $1.009$ | $\mathbf{0.973}$ | $\mathbf{0.976}$ | not reliable |

The value $0.973$ did not change (between $0.9729$ and $0.9742$) when the bound on the trace varied from $3$ to $100$ and when a second random set of test sextuples was used. "Not reliable": the solver stops with residuals of order $10^{-5}$ and returns values below $0.71$, which are impossible by the test functions of `code_A/two_block_search.py`; the same happens for $43$ features. (My first runs, with a looser stopping rule, had such artefacts.)
Mixtures of $\mathbb Eg^6$ with $\mathbb Eg^4|b|^2$ and $\mathbb Eg^2|b|^4$, which would suffice for mean-zero $g$ by Hölder's inequality, improve the value for $18$ features and one flow to $\frac76$, not to $1$.

*On the cube* (`code_A/cube_meanzero_sdp.py`; mean-zero $g$, $\gamma=1$). Together with all their degenerations (coinciding indices, enlarged difference sets) the $30$ features become $145$. With the flows $1.5,5$ and a static square the program has $5583$ unknowns; $4429$ random sextuples give $2936$ independent equations. **This program appears to have no solution (double precision, not certified).** Many of the equations are badly conditioned, so the archived run keeps only the $2005$ equations with relative singular value above $10^{-6}$. This relaxes the program. The residual stalls at $4\cdot10^{-7}$ and the dual value grows beyond $10^{20}$. By weak duality the printed numbers of iteration $50$ show that every solution has trace at least $5.9\cdot10^4$. In a control run in the central limit regime, where the table above gives a solution, trace and dual value settle at $0.75$ and $0.84$. *Limits of this evidence:* the strict test built into the script (a dual vector that excludes all solutions with relative margin $10^{-8}$) was not met; the effect of rounding on the bound was not measured; the control has only $124$ equations, and the solver stalls there too, at a residual of $8\cdot10^{-8}$. With all $2936$ equations the dual value diverges in the same way (run not archived).
So the success in the central limit regime does not seem to carry over to these features on the cube. It is one choice of features and one pair of flows; nothing else with two flows was tried on the cube. The terms with $\mathbb Eg\ne0$ were not looked at; they can only make the problem harder.

**Missing lemma (q = 6).** *There are $c_1,c_2>0$, local cubic features on the cube, positive semidefinite rational matrices $G_0,G_1,G_2$ and polynomials $Q_1,Q_2$ in the $31$ region counts with $(\frac s6+c_j)Q_j=\sum K_{G_j}$ and $X=\sum K_{G_0}+Q_1+Q_2$ for all sextuples of finite sets, not all empty.* Then $F\ge0$: each $Q_j$ is the kernel of a form that is non-negative by the argument of §3.3 of `cube-poincare-duality`. This would give $c_p=T_p=1$ for $\frac65\le p\le2$.
*For it:* the test case above; Remark 5.2; Theorem 1 at $p=\frac65$; the searches of `cube-poincare-duality/code_A` (all functions for $n\le7$, functions of the Hamming weight for $n\le200$) and of `code_A/two_block_search.py` (functions of two or three block weights on cubes of dimension up to $60$): away from the trivial cases the ratio of the two sides stays below $0.79$ for $q=6$ and below $0.83$ for $q=8$. *Against it:* the margin of the test case is small, and the natural candidate on the cube (the $145$ features above) appears to fail. If so, the lemma needs more features or other flows, and it is not known whether any finite list suffices.
*A practical plan:* first enlarge the features or change the flows until the mean-zero program on the cube becomes feasible (letting summed index pairs grow to triples gives $194$ features; the script has this option, but it was not run to the end). An interior point code with the dense Schur complement handles this size (a few thousand equations, blocks of size at most about $45$). Then add the terms with $\mathbb Eg\ne0$ and round as in Lemma 3.1; verify each identity $(\frac s6+c_j)Q_j=\sum K_{G_j}$ separately, so that all polynomials have degree at most $7$ or $8$ in the region counts, on the orbits of the symmetric group $S_6$ of the points with small coordinate sum (some $10^5$ orbits).

*Why the one-variable proof of Part I does not transfer directly.* In one variable $b'=xb-(g-m)$ is available as a factor without free index and can be combined with $g^3$, $gb^2$ in the same square. Its analogue in several variables is the trace of $D^2u$. On the cube $D_i^2=D_i$, so the trace is $\Delta u=g-\mathbb Eg$ itself and gives nothing new; $D^2u$ enters only with free or contracted indices. Ehrhard's rearrangement has no analogue on the cube.

## 8. Literature
Searched on 21 December 2026, in addition to the searches in `cube-poincare-duality` (constructor and audit): web searches for sharp $L^p$ Poincaré constants in Gauss space for $1<p<2$ and for the Gaussian $p$-Laplacian.
- S. Bobkov, B. Volzone, Electron. J. Probab. 29 (2024), no. 45 (arXiv:2311.03506), p. 3, on the best constant $c_p$ in $\int|f-\int f|^pd\gamma_n\le c_p\int|\nabla f|^pd\gamma_n$: "the best constants $c_p$ are unknown except for $p=1,2$". Their constant is $(\pi/2)^p\mathbb E|\xi|^p$, larger than $1$ on $[1,2]$. Theorem 1 gives $c_p\le1$ for $\frac87\le p\le2$ (apply it to $f-\int f$).
- P. Ivanisvili, A. Volberg, Anal. PDE 10 (2017): non-negative functions only, with a better constant. B. Brandolini, F. Chiacchio, A. Henrot, C. Trombetti, Math. Res. Lett. 20 (2013), and recent papers on the Gaussian $p$-Laplacian (arXiv:2602.05968, arXiv:2603.28188; abstracts and introductions looked at) treat $p=2$ on domains or Dirichlet eigenvalues.
- Y. Zhang, Y. Yang (arXiv:2609.26287, Theorem 2.5): the dual inequality on the cube with constant $\frac\pi2$ in the norm, $q\ge2$. Proposition 5.1 has the constant $(\frac\pi2)^{1-4/q}$ for $q\ge4$ and real $g$.

**Verdict.** Theorem 1 for $\frac87\le p<\frac43$ and sign-changing functions: NEW AS FAR AS WE CAN TELL. Theorem 2 for $1<p<\frac43$: NEW AS FAR AS WE CAN TELL (for $T_p$ the same bound was noted by the hostile audit of `cube-poincare-duality`, §7, item 3, with the same truncation argument; the version with $|\mathbb Ef|^p$, i.e. for $c_p$, is added here).
**Credit.** The reduction to one variable is Ehrhard's. Calibrations (null Lagrangians) and sums of squares are standard tools; real interpolation with constant $1$ is classical. The truncation argument in Proposition 5.1 is Marcinkiewicz's.

## 9. Points an auditor should attack hardest
1. Lemma 3.1: that the scripts check exactly the stated identity (sign of $\partial_xs$ and $xs$; the substitution $z=xb$; the factor $b^4(1+x^2)^2$), and positive definiteness.
2. Proposition 3.2: vanishing of the boundary terms and the use of (2.1).
3. Lemma 3.4: that $g_0,g_1$ stay in the class $\mathcal G$, and the constant $1$.
4. Step 3 of §4: the exact form of Ehrhard's theorem for signed functions.
5. Proposition 5.1: the constant $1$ (not $C$) in front of $|\mathbb Eg|^q$, which is what gives $c_p$ and not only $T_p$.

## 10. Other targets considered
None: F2 was a fixed target. Within it I tried, in this order: (a) one-flow local certificates on the cube at $q=6$ with about $100$ to $300$ features; (b) mixtures with $\mathbb Eg^4|b|^2$ and $\mathbb Eg^2|b|^4$; (c) several flows, and multipliers of second order in $\frac s6$, in the central limit regime, and one program with two flows on the cube (§7); (d) the one-variable Gaussian problem, which succeeded.

## 11. Proposed sheet text
### 11.1 N205
Replace the range in item (vi) and add the reason:
```latex
\item[(vi)] \emph{The Gaussian version.} For every $p\in[\frac87,2]$, every $n$ and every $\varphi\in W^{1,p}(\gamma_n)$,
$\int|\varphi|^p\,d\gamma_n-|\int\varphi\,d\gamma_n|^p\le\int|\nabla\varphi|^p\,d\gamma_n$. Ehrhard's Gaussian rearrangement (known) reduces this to one variable.
There it is dual to $|\int g\,d\gamma|^q+\int|b|^q\,d\gamma\le\int|g|^q\,d\gamma$, where $g-\int g\,d\gamma=xb-b'$ and $q=p/(p-1)$. For $q=8$ this follows from a
calibration $s(x,b)$, rational in $x$ and polynomial in $b$, and a sum of squares certificate with rational coefficients, verified in exact arithmetic by two
scripts; exact real interpolation with $q=2$ gives $2\le q\le8$. Numerically the inequality holds exactly for $p\ge p_*\approx1.1156$. So the Gaussian limit is no
obstruction to $\kappa_p=1$ for $p\ge\frac87$.
\item[(viii)] \emph{A lower bound below $\frac43$.} For $1<p\le\frac43$, $\kappa_p^p=c_p\ge(2/\pi)^{4-3p}$; this is larger than $s_{p'}^p$ and $\frac12(2/\pi)^p$ for
$1<p<\frac43$ and tends to $1$ as $p\to\frac43$. It follows from the case $q=4$ of the dual inequality, the bound $\|\nabla\Delta^{-1}(g-\E g)\|_\infty\le\frac\pi2\|g\|_\infty$
and truncation.
```
"Still open": "$\kappa_p$ for $1<p<\frac43$ on the cube, in particular whether $\kappa_p=1$ for $p\ge p_*$."
### 11.2 N207
New item in "Our progress":
```latex
\item[(5)] For $1<p\le\frac43$, $n\ge1$ and $f:\{-1,1\}^n\to\R$: $\E|f|^p-|\E f|^p\le(\pi/2)^{4-3p}\,\E|\nabla f|^p$. Hence $c_p,T_p\ge(2/\pi)^{4-3p}$, which
improves $T_p\ge\max\{(2/\pi)^p,s_{p'}^p\}$ and $c_p\ge\max\{\frac12(2/\pi)^p,s_{p'}^p\}$ on the whole interval $(1,\frac43)$. In Gauss space the constant $1$ is admissible
for all $p\in[\frac87,2]$ (see N205, item (vi)), so by the central limit theorem no Gaussian obstruction to $c_p=1$ exists for $p\ge\frac87$.
```
Bibliography entry to add on N205 if not present: S.~G.~Bobkov, B.~Volzone, \emph{On Gilles Pisier's approach to Gaussian concentration, isoperimetry, and Poincar\'e-type inequalities}, Electron.\ J.\ Probab.\ \textbf{29} (2024), article no.~45, 1--27; arXiv:2311.03506.
