Curated by Paata Ivanisvili

# N110: the second-order equation has many Lipschitz solutions; a rigid class of $C^1$ functions

Problem id: N110. Constructor A, seventh file, Wednesday 30 December 2026, 1:35 AM PT. Self-contained.

**Status: PARTIAL for N110.** "Lemma V" says that an odd function $\varphi\in C^\infty(S^{d-1})$ with $V_\varphi$ constant is linear. It is proved for functions that are holomorphic on a fixed complex neighbourhood of the sphere (`constructor_A2.md`) and in some other classes. Here we show that it is **false for Lipschitz functions**, in every dimension $d\ge3$: there are uncountably many Lipschitz solutions, arbitrarily small in the uniform norm.
So a proof of Lemma V must use more than a bounded gradient. (Convex bodies near the ball with $P_K$ constant correspond to functions with bounded *second* derivatives; so this is not a counterexample to the question for bodies.) **[Note of 30 December 2026, audit issue 1: not exact. For an odd function $\varphi$ the function $1+t\varphi$ is a support function for small $t>0$ if and only if $\varphi$ is of class $C^{1,1}$: positivity of $t\nabla^2\varphi+(1+t\varphi)\mathsf g$ bounds $\nabla^2\varphi$ from below, and from above because $\varphi$ is odd. It is not proved that no function of Theorem 33 is of class $C^{1,1}$; the construction gives only Lipschitz functions.]** In the last section we prove Lemma V for an infinite-dimensional class of $C^1$ functions on $S^2$.

## 0. Claims

$d\ge3$, $n=d-1$, $S=S^{d-1}$, $C_u=S\cap u^\perp$, $|C|$ the $(d-2)$-dimensional measure of $C_u$, $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$ for $\theta\in C_u$. For a Lipschitz function $\varphi$ the function $\partial_u\varphi$ is defined almost everywhere on $C_u$ for almost every $u\in S$ (Fubini), and we put for these $u$
$$m_\varphi(u)=\frac1{|C|}\int_{C_u}\partial_u\varphi,\qquad V_\varphi(u)=\int_{C_u}(\partial_u\varphi)^2-|C|\,m_\varphi(u)^2 .$$
*Linear functions* are $\theta\mapsto\langle b,\theta\rangle$; for them $V_\varphi=0$.

> **Theorem 33.** Let $d\ge3$, $c>0$, $\varepsilon>0$. There is an odd Lipschitz function $\varphi$ on $S^{d-1}$ with $|\varphi|\le\varepsilon$ and $V_\varphi(u)=c$ for almost every $u\in S^{d-1}$. (There are uncountably many such functions, with a common Lipschitz constant that depends only on $c$ and $d$.)

> **Theorem 34.** Let $e\in S^2$, let $(\vartheta,\beta)$ be the polar coordinates with the pole $e$, and let $\varphi\in C^1(S^2)$ be real and odd, $\varphi=\sum_{|k|\le N}f_k(\vartheta)e^{ik\beta}$ for some $N<\infty$ and some functions $f_k$. Suppose that $\varphi$ is invariant under the rotation by the angle $\pi$ about some axis orthogonal to $e$. If $V_\varphi$ is constant on the great circle $\{u\perp e\}$, then $\varphi$ is linear.

**Ledger.** Theorems 33, 34 [proved]. Used from the literature: the stationary phase expansion with parameters; the Funk transform is an isomorphism of the space of even $C^\infty$ functions; Baire's theorem.

**The idea of Theorem 33.** This is the Baire category form of convex integration. Relaxed equation: $V_\varphi+I_T=c$ with a tensor $T\ge0$, $I_T(u)=\int_{C_u}T(u,u)$. A wave of high frequency with direction $e$ and slope $s$ changes $T$ to $T-(2as+s^2)\,e\otimes e$, $a=\partial_e\varphi-m_\varphi(e)$, up to an error that tends to $0$ *as a tensor*. The last point is the difficulty: $I$ is an averaging operator, and small oscillating errors of $V$ do not
come from small tensors in general. Here they do, because the wave is microlocalized at one direction in each point.

## 1. Notation and the net

For a bounded measurable symmetric $2$-tensor field $T$ on $S$ that is even ($T_{-\theta}=T_\theta$ as forms on $\theta^\perp$) let $I_T(u)=\int_{C_u}T_\theta(u,u)\,d\theta$. If $\mathsf g$ is the metric of $S$ and $r$ an even function, $I_{r\mathsf g}=Rr$ is the Funk transform $\int_{C_u}r$. $R$ is an isomorphism of the space of even $C^\infty$ functions, and $\|R^{-1}F\|_{C^0}\le C\|F\|_{C^{l}}$ for some $l=l(d)$. By Fubini's theorem
$$\int_SI_T(u)du=\frac{|C|}n\int_S\operatorname{tr}T\,d\theta,\qquad\int_S\int_{C_u}(\partial_u\varphi)^2d\theta\,du=\frac{|C|}n\int_S|\nabla\varphi|^2d\theta .\tag{1.1}$$
For odd $\varphi$ we have $V_\varphi=I_{\nabla\varphi\otimes\nabla\varphi}-|C|m_\varphi^2$, and $m_\varphi$ is odd. If $\varphi$ is smooth, so is $m_\varphi$, and $|m_\varphi|\le\sup|\nabla\varphi|$.

*The net.* Let $y_i(\theta)=\frac{\theta_i}{1+\theta_d}$, $1\le i\le n$ (stereographic projection from $-e_d$; the hemisphere $\theta_d>0$ goes to the unit ball). It is conformal, so the vector fields $e_i=\nabla y_i/|\nabla y_i|$ are an orthonormal frame. Let $\Omega_+=\{\theta\in S:\theta_d>0,\ \theta_i\ne0\ (1\le i\le n)\}$ and $\Omega=\Omega_+\cup(-\Omega_+)$, an open set of full measure; let $e_i(-\theta)=e_i(\theta)$ (as vectors in $\mathbb R^d$) for $\theta\in\Omega_+$. So $e_i\otimes e_i$ is an even tensor field on $\Omega$.

**Lemma 35.** *Let $1\le i\le n$, $\theta_0\in\Omega_+$. The map $\theta\mapsto e_i(\theta)\in S$ is a diffeomorphism of a neighbourhood of $\theta_0$ onto an open set. For $u\in S$ a point $\theta\in C_u\cap\Omega_+$ is a critical point of $y_i|_{C_u}$ if and only if $u=\pm e_i(\theta)$, and then it is nondegenerate.*

*Proof.* The level set $Y$ of $y_i$ through $\theta$, $y_i=c\ne0$, is a piece of the sphere $S\cap\{x:x_i-cx_d=c\}$, which is not a great sphere. So it is umbilic: $\nabla_Xe_i=\kappa X$ for $X$ tangent to $Y$, $\kappa\ne0$. In $\mathbb R^d$ the derivative of $e_i$ is $D_Xe_i=\kappa X$ for $X\in T_\theta Y$, and $D_{e_i}e_i=-\theta+\nabla_{e_i}e_i$ with $\nabla_{e_i}e_i\in T_\theta Y$.
Since $e_i(\theta)^\perp=\mathbb R\theta\oplus T_\theta Y$, the derivative of $e_i:S\to S$ is invertible. The second claim: $\theta\in C_u$ is critical if and only if $\nabla y_i(\theta)$ is orthogonal to $u^\perp\cap\theta^\perp$, that is, parallel to $u$; and then the Hessian of $y_i|_{C_u}$ at $\theta$ is $|\nabla y_i|\langle\nabla_Xe_i,X\rangle=\kappa|\nabla y_i||X|^2$, as $C_u$ is totally geodesic. $\square$

## 2. Oscillating tensors

Fix $i$, write $e=e_i$, $\psi=y_i$, and let $B'\subset\Omega_+$ be an open ball on which $e$ is a diffeomorphism onto $e(B')$, with $e(B')\cap(-e(B'))=\emptyset$; let $B$ be a ball with $\overline B\subset B'$. For $u\in\pm e(B')$ let $\theta_u\in B'$ be the point with $e(\theta_u)=\pm u$. So $\theta_{-u}=\theta_u$.
An *oscillating function on $B$* is a function $F(\theta,\lambda\psi(\theta))$, $F(\theta,y)=\sum_{k\in\mathbb Z}F_k(\theta)e^{2\pi iky}$ smooth, $1$-periodic in $y$, with support in $\overline B\times\mathbb R$ ($\lambda\ge1$ is the large parameter); it is *of mean $0$* if $F_0=0$. For a function or a tensor $f$ with support in $\overline B$ let $[f]$ be its even extension to $-\overline B$, by $0$ elsewhere, and $[f]_{odd}$ the odd extension.

**Stationary phase.** Let $f\in C_c^\infty(B')$ have support in $\overline B$ and depend smoothly on $u$ as a parameter. By Lemma 35 $\psi|_{C_u}$ has in $B'$ no critical point if $u\notin\pm e(B')$, and only the critical point $\theta_u$, a nondegenerate one, if $u\in\pm e(B')$. So for $\mu=2\pi k\lambda$, $k\ne0$, and every $\mathcal N$
$$\int_{C_u\cap B}f(\theta,u)\,e^{i\mu\psi(\theta)}d\theta=|\mu|^{-\frac{d-2}2}e^{i\mu\psi(\theta_u)}\sum_{j<\mathcal N}\mu^{-j}\big(L_j^{\pm}f\big)(\theta_u,u)+E_{\mathcal N},\qquad\|E_{\mathcal N}\|_{C^l(S)}\le C|\mu|^{l-\mathcal N},\tag{2.1}$$
where the sum is $0$ for $u\notin\pm e(\overline B)$, $L_j^\pm$ ($\pm$ = sign of $k$) are differential operators in $\theta$ of order $2j$ with smooth coefficients on $B'$, $L_0^\pm$ is the multiplication by a function without zeros, and $C$ depends on $\mathcal N,l$ and on finitely many derivatives of $f$.

**Lemma 36.** *Let $F$ be an oscillating function of mean $0$ on $B$, $\mathsf S$ a smooth symmetric $2$-tensor field on $B'$, $b$ an odd smooth function on $S$, and let $w=[\lambda^{-1}G(\theta,\lambda\psi)]_{odd}$ with an oscillating function $G(\theta,\lambda\psi)$ on $B$, $s:=|\nabla\psi|\,(\partial_yG)(\theta,\lambda\psi)$. For $\lambda\to\infty$ there are smooth functions $f$ with support in $\overline B$ and smooth even functions $r$ on $S$ (different ones in the three formulas, depending on $\lambda$), with $\sup|f|+\sup|r|\le C\lambda^{-1/2}$, such that*
$$\text{(i)}\ \ I_{[F\,\mathsf S]}=I_{[(F\,\mathsf S(e,e)+f)\,e\otimes e]}+Rr,\qquad\text{(ii)}\ \ 2|C|\,b\,m_w=I_{[(2b(e)s+f)\,e\otimes e]}+Rr,\qquad\text{(iii)}\ \ |C|\,m_w^2=I_{[f\,e\otimes e]}+Rr .$$
*(Here $b(e)$ is the function $\theta\mapsto b(e(\theta))$.)*

*Proof.* Let $\mathcal O$ be the set of families of even functions on $S$ of the form
$$A_\lambda(u)=\lambda^{-\frac{d-2}2}\sum_{k\ne0}e^{2\pi ik\lambda\psi(\theta_u)}\sum_{j<\mathcal N}\lambda^{-j}A_{k,j}(\theta_u)+O_{C^l}(\lambda^{l-\mathcal N})\qquad\text{for every }\mathcal N,l,\tag{2.2}$$
with $A_{k,j}\in C^\infty$ with support in $\overline B$, decreasing rapidly in $k$ together with their derivatives (the main sum is $0$ for $u\notin\pm e(\overline B)$).

*Claim.* For $A_\lambda\in\mathcal O$ there are $f,r$ with $A_\lambda=I_{[f\,e\otimes e]}+Rr$, $\sup|r|\le C\lambda^{-1}$, $f=\sum_{k\ne0}e^{2\pi ik\lambda\psi}\frac{|2\pi k|^{(d-2)/2}}{2L_0^\pm}A_{k,0}+O(\lambda^{-1})$. To see this, let $f=\sum_{k\ne0}e^{2\pi ik\lambda\psi}\sum_{j<\mathcal N}\lambda^{-j}f_{k,j}(\theta)$. Then $I_{[f\,e\otimes e]}(u)=2\int_{C_u\cap B}f\,\langle e(\theta),u\rangle^2d\theta$, and by (2.1) this is in $\mathcal O$ with the coefficients
$$A'_{k,0}=2|2\pi k|^{-\frac{d-2}2}L_0^\pm f_{k,0},\qquad A'_{k,j}=2|2\pi k|^{-\frac{d-2}2}L_0^\pm f_{k,j}+(\text{terms with }f_{k,j'},\ j'<j),$$
because $\langle e(\theta_u),u\rangle^2=1$. So we can determine the $f_{k,j}$ one after the other such that $A'_{k,j}=A_{k,j}$ for $j<\mathcal N$. With $\mathcal N=l+1$ and $l=l(d)$ the difference $A_\lambda-I_{[fe\otimes e]}$ is even and $O(\lambda^{-1})$ in $C^l$; so it is $Rr$ with $\sup|r|\le C\lambda^{-1}$.

(i) $I_{[F\mathsf S]}(u)=2\int_{C_u\cap B}F\,\mathsf S_\theta(u,u)d\theta$ is in $\mathcal O$ by (2.1), and its leading coefficient at $\theta_u$ is that of $F\,\mathsf S(e,e)$ in place of $f$, since $\mathsf S(u,u)=\mathsf S(e,e)$ at $\theta=\theta_u$. (ii) As $w$ is odd, $\partial_uw$ is even, and $|C|m_w(u)=2\int_{C_u\cap B}[(\partial_yG)\,\partial_u\psi+\lambda^{-1}(\partial_uG)]d\theta$. Here the function $\partial_yG$ has mean $0$ (in $y$), and the mean of the second term gives
only a function that is $O(\lambda^{-1})$ in every $C^l$, which is of the form $Rr$ after multiplication by $b$. At $\theta_u$, $u=\sigma e(\theta_u)$, $\sigma=\pm1$, we have $\partial_u\psi=\sigma|\nabla\psi|$ and $b(u)=\sigma\,b(e(\theta_u))$. So $2|C|b\,m_w$ is, up to $Rr$, in $\mathcal O$, and it has the same leading coefficients as $I_{[2b(e)s\,e\otimes e]}$.
(iii) By (ii) and its proof, $m_w(u)=\lambda^{-\frac{d-2}2}\sum_{k\ne0}e^{2\pi ik\lambda\psi(\theta_u)}a_k(u)+O(\lambda^{-1})$ with expansions as in (2.2), where the last term is non-oscillating, and all remainders are as in (2.2). In the square the products with total frequency $k+k'\ne0$ form $\lambda^{-(d-2)/2}$ times an element of $\mathcal O$, plus $\lambda^{-1}$ times such an element; those with $k+k'=0$ and the square of the last term are $O(\lambda^{-1})$ in every $C^l$. $\square$

## 3. The class $\mathcal X_0$ and one wave

Let $c>0$, $\Lambda^2=1+\frac{nc}{|C|}$. For a smooth odd $\varphi$ let $b_\varphi=\sum_{i=1}^nm_\varphi(e_i)\,e_i$, a vector field on $\Omega$. Let $\mathcal X_0$ be the set of pairs $(\varphi,T)$ with

* $\varphi\in C^\infty(S)$ odd, $\sup_S|m_\varphi|<1$;
* $T=\sum_iT_i\,e_i\otimes e_i$ on $\Omega$, $T_i$ bounded, continuous and even on $\Omega$, $\inf_\Omega T_i>0$;
* $V_\varphi(u)+I_T(u)=c$ for almost all $u$;
* $\sup_\Omega\big(|\nabla\varphi-b_\varphi|^2+\operatorname{tr}T\big)<\Lambda^2$.

$(0,\frac c{|C|}\mathsf g)\in\mathcal X_0$. If $(\varphi,T)\in\mathcal X_0$, then $|\nabla\varphi|\le\Lambda+\sqrt n$, because $|b_\varphi|\le\sqrt n$.

**Lemma 37.** *Let $(\varphi,T)\in\mathcal X_0$, $1\le i\le n$, $\theta_0\in\Omega_+$. If $B$ is a sufficiently small ball with centre $\theta_0$ and $\kappa=\frac12\min_{\overline B}T_i$, then for every $\varepsilon>0$ there is $(\varphi',T')\in\mathcal X_0$ with $\varphi'=\varphi$ outside $B\cup(-B)$, $|\varphi'-\varphi|\le\varepsilon$, $|m_{\varphi'}-m_\varphi|\le\varepsilon$ on $S$, $|T'_j-T_j|\le\varepsilon$ on $\Omega\setminus(B\cup(-B))$ for all $j$, and*
$$\int_B|\nabla\varphi'-\nabla\varphi|^2\ge\tfrac12\kappa|B| .$$

*Proof.* Let $e=e_i,\psi=y_i$, $a=\partial_e\varphi-m_\varphi(e)$, a continuous function on $\Omega$, $a_0=a(\theta_0)$, and let $s_-<0<s_+$ be the roots of $s^2+2a_0s=\kappa$; $s_-s_+=-\kappa$. We take $B$ so small that Section 2 applies and $s^2+2a(\theta)s\le\frac32\kappa$ for $\theta\in\overline B$, $s_-\le s\le s_+$.
(This is possible: $\kappa$ is bounded from below, and $s_\pm$ are bounded, when $B$ shrinks to $\theta_0$.) The function with the values $s_\pm$ on two intervals of a period $1$ and with mean $0$ has the mean square $-s_-s_+=\kappa$. So there is a smooth $1$-periodic function $q$ with mean $0$, $s_-\le q\le s_+$, $\int_0^1q^2\ge\frac45\kappa$. Let $\mathsf q$ be a periodic primitive of $q$,
let $\chi\in C_c^\infty(B)$, $0\le\chi\le1$, $\int\chi^2\ge\frac45|B|$, and
$$w=\Big[\lambda^{-1}\frac{\chi}{|\nabla\psi|}\,\mathsf q(\lambda\psi)\Big]_{odd},\qquad\varphi'=\varphi+w,\qquad s:=\chi\,q(\lambda\psi),\qquad\nabla w=s\,e+O(\lambda^{-1})\ \text{ in }B .$$
We have $V_{\varphi'}-V_\varphi=I_{\nabla\varphi\otimes\nabla w+\nabla w\otimes\nabla\varphi+\nabla w\otimes\nabla w}-2|C|m_\varphi m_w-|C|m_w^2$. Let $\nabla\varphi=(\partial_e\varphi)e+p$, $p\perp e$. In $B$ the tensor in the first term is
$$(2s\,\partial_e\varphi+s^2)\,e\otimes e+s\,(p\otimes e+e\otimes p)+\lambda^{-1}\mathsf S_\lambda ,$$
where the components of $\mathsf S_\lambda$ in a smooth frame are oscillating functions on $B$ (with bounded coefficients). Lemma 36 (i) with $\mathsf S=p\otimes e+e\otimes p$, $\mathsf S(e,e)=0$, applies to the second term. It applies also to the part of $\mathsf S_\lambda$ of mean $0$; the mean part of $\lambda^{-1}\mathsf S_\lambda$ gives a function $O(\lambda^{-1})$ in every $C^l$, that is, $Rr$ with $r=O(\lambda^{-1})$.
With Lemma 36 (ii) for $b=m_\varphi$ and (iii) we get functions $f_\lambda$ with support in $\overline B$ and $r_\lambda$ on $S$, both $O(\lambda^{-1/2})$ uniformly, such that
$$V_{\varphi'}-V_\varphi=I_{[(2as+s^2+f_\lambda)\,e\otimes e]}+Rr_\lambda .$$
Therefore $T'=T-[(2as+s^2+f_\lambda)\,e\otimes e]-r_\lambda\mathsf g$ satisfies $V_{\varphi'}+I_{T'}=c$. It is diagonal in the frame $(e_j)$, with continuous even coefficients on $\Omega$, since $r_\lambda\mathsf g=\sum_jr_\lambda e_j\otimes e_j$. We check that $(\varphi',T')\in\mathcal X_0$ for large $\lambda$.

*Positivity.* At a point of $B$ let $q=q(\lambda\psi)\in[s_-,s_+]$; the convex function $\chi\mapsto2a\chi q+\chi^2q^2$ is $0$ at $\chi=0$ and at most $\frac32\kappa$ at $\chi=1$. So $2as+s^2\le\frac32\kappa\le\frac34T_i$ and $T'_i\ge\frac14\inf T_i-O(\lambda^{-1/2})$. For $j\ne i$, and outside of $\pm B$, $T'_j=T_j+O(\lambda^{-1/2})$.
*The bound $\Lambda$.* By (2.1) $m_w=O(\lambda^{-1/2})$ uniformly (note that $\lambda^{-1}\mathsf q$ contributes only through the derivative, and $q$ has mean $0$). So $\nabla\varphi'-b_{\varphi'}=\nabla\varphi-b_\varphi+s\,e+O(\lambda^{-1/2})$ in $B$, and since $\langle\nabla\varphi-b_\varphi,e\rangle=\partial_e\varphi-m_\varphi(e)=a$,
$$|\nabla\varphi'-b_{\varphi'}|^2+\operatorname{tr}T'=|\nabla\varphi-b_\varphi|^2+2as+s^2+\operatorname{tr}T-(2as+s^2)+O(\lambda^{-1/2}) .$$
So the strict inequality is preserved for large $\lambda$. The same holds for $\sup|m_{\varphi'}|<1$.
*Size.* $|w|=O(\lambda^{-1})$, and $\int_B|\nabla w|^2=\int\chi^2q(\lambda\psi)^2+O(\lambda^{-1})\to\int\chi^2\int_0^1q^2\ge\frac{16}{25}\kappa|B|$. $\square$

**Lemma 38.** *For $(\varphi,T)\in\mathcal X_0$ and $\varepsilon>0$ there is $(\varphi',T')\in\mathcal X_0$ with $|\varphi'-\varphi|\le\varepsilon$ and $\int_S|\nabla\varphi'-\nabla\varphi|^2\ge\frac1{5n}\int_S\operatorname{tr}T$.*

*Proof.* Choose $i$ with $\int_\Omega T_i\ge\frac1n\int\operatorname{tr}T$, and finitely many disjoint small closed balls $\overline{B_1},\dots,\overline{B_M}\subset\Omega_+$, as in Lemma 37, with $\sum_l|B_l|\min_{\overline{B_l}}T_i\ge\frac{9}{10}\int_{\Omega_+}T_i$ (Vitali's covering theorem and continuity of $T_i$). Apply Lemma 37 successively in $B_1,\dots,B_M$. The step in $B_l$ changes $T_i$ and $a$ on the other balls by arbitrarily small amounts ($\varphi$ is not changed there, $m_\varphi$ only a little);
so the conditions of smallness of $B_{l+1},\dots$, which are strict inequalities, remain true if the parameters $\varepsilon$ of the steps are small. At the end $\int_S|\nabla\varphi'-\nabla\varphi|^2\ge2\sum_l\frac12\cdot\frac{9}{10}\cdot\frac12|B_l|\min_{\overline{B_l}}T_i\ge\frac{81}{200}\int_{\Omega_+}T_i\ge\frac1{5n}\int_S\operatorname{tr}T$. $\square$

## 4. Proof of Theorem 33

Let $X$ be the closure of $\{\varphi:(\varphi,T)\in\mathcal X_0\text{ for some }T\}$ in $C^0(S)$. All elements of $X$ are odd and Lipschitz with the constant $\Lambda+\sqrt n$. $X$ is a complete metric space with the uniform distance, and $0\in X$. The map $\nabla:X\to L^2(S)$ is the pointwise limit of the continuous maps $\varphi\mapsto\nabla(e^{\Delta/j}\varphi)$, $j\to\infty$; so it is of the first Baire class, and the set $X_c$ of its points of continuity is a dense $G_\delta$ in $X$.

*Every $\varphi\in X_c$ satisfies $V_\varphi=c$ almost everywhere.* Let $(\varphi_j,T^{(j)})\in\mathcal X_0$ with $\varphi_j\to\varphi$ uniformly. By Lemma 38 there are $(\varphi'_j,\cdot)\in\mathcal X_0$ with $|\varphi'_j-\varphi_j|\le\frac1j$ and $\int|\nabla\varphi'_j-\nabla\varphi_j|^2\ge\frac1{5n}\int\operatorname{tr}T^{(j)}$. As $\varphi_j,\varphi'_j\to\varphi$ uniformly and $\varphi$ is a point of continuity, $\nabla\varphi_j\to\nabla\varphi$ and $\nabla\varphi'_j\to\nabla\varphi$ in $L^2$. So $\int_S\operatorname{tr}T^{(j)}\to0$, and by (1.1) $I_{T^{(j)}}\to0$ in $L^1(S)$.
By (1.1) for $\varphi_j-\varphi$ the functions $\partial_u\varphi_j$ converge to $\partial_u\varphi$ in $L^2(\{(\theta,u):\theta\perp u\})$; as $V_\varphi(u)$ is a quadratic form in $\partial_u\varphi|_{C_u}$ that is bounded by $\int_{C_u}(\partial_u\varphi)^2$, $V_{\varphi_j}\to V_\varphi$ in $L^1(S)$. Since $V_{\varphi_j}=c-I_{T^{(j)}}$, $V_\varphi=c$ almost everywhere.

$X_c$ is dense in $X$, so it contains functions with $|\varphi|\le\varepsilon$. $X_c$ is uncountable: $0\notin X_c$, because $V_0=0$; so $X$ has no isolated points (if $\varphi\in X_c$ were isolated in $X$, then $(\varphi,T)\in\mathcal X_0$ for some $T$, and Lemma 38 would give other elements arbitrarily close to it), and a dense $G_\delta$ in a complete metric space without isolated points is uncountable. $\square$ **[Note of 30 December 2026, audit issue 3: for uncountably many solutions with $|\varphi|\le\varepsilon$ apply the same argument to the open subset $\{\sup|\varphi|<\varepsilon\}$ of $X$.]**

*Remarks.* 1. The same proof gives solutions near every $\varphi_0$ with $(\varphi_0,T_0)$ as in $\mathcal X_0$ (with other constants), that is, near every strict "subsolution". 2. The solutions are not of class $C^1$ in general: in the construction $\partial_e\varphi-m_\varphi(e)$ jumps between $\pm\sqrt{a^2+\kappa}$. We do not know whether there are solutions of class $C^1$ or $C^{1,\alpha}$ (heuristically yes for small $\alpha$, `log_A.md`, item 39) **[Note of 30 December 2026, audit issue 2: there is no argument for this in the text; it is not used on the sheet.]**, and nothing here applies to functions with bounded second derivatives.
3. For odd functions that are holomorphic on $Q_{\rho_d}$ the equation has only linear solutions ([A2], Theorem 1). So the class of functions decides about Lemma V.

## 5. Proof of Theorem 34

Here $d=3$. We measure $\beta$ from the twofold axis $v\perp e$. The rotation by $\pi$ about $v$ is $(\vartheta,\beta)\mapsto(\pi-\vartheta,-\beta)$, and $-1$ is $(\vartheta,\beta)\mapsto(\pi-\vartheta,\beta+\pi)$. $f_k$ is determined by $\varphi$, $f_k(\vartheta)=\frac1{2\pi}\int_0^{2\pi}\varphi(\vartheta,\beta)e^{-ik\beta}d\beta$, and $f_{-k}=\overline{f_k}$. The invariance and the oddness give
$$f_k(\pi-\vartheta)=f_{-k}(\vartheta)=\overline{f_k(\vartheta)},\qquad(-1)^kf_k(\pi-\vartheta)=-f_k(\vartheta) .$$
So $\overline{f_k}=(-1)^{k+1}f_k$: $f_k$ is real for odd $k$ and purely imaginary for even $k$; $f_0=0$.

Let $u\perp e$ be the vector $\hat\beta$ (direction of increasing $\beta$) at the points with longitude $\beta_0$. $C_u$ is the great circle through $\pm e$ with the longitudes $\beta_0$ and $\beta_0+\pi$. At $(\vartheta,\beta_0)$ $\partial_u\varphi=g(\vartheta):=\frac{\varphi_\beta(\vartheta,\beta_0)}{\sin\vartheta}$, a bounded function; and $\partial_u\varphi$ is even on $C_u$, so
$$V_\varphi(u)=2\Big[\int_0^\pi g^2d\vartheta-\frac1\pi\Big(\int_0^\pi g\,d\vartheta\Big)^2\Big],\qquad g=\sum_{|k|\le N}ik\,\frac{f_k(\vartheta)}{\sin\vartheta}\,e^{ik\beta_0}.$$
Let $N\ge1$ and $f_N\not\equiv0$. If $V_\varphi$ is constant for $u\perp e$, the Fourier coefficient of order $2N$ in $\beta_0$ vanishes. Only $f_N$ contributes:
$$\int_0^\pi\Big(\frac{f_N}{\sin\vartheta}\Big)^2d\vartheta-\frac1\pi\Big(\int_0^\pi\frac{f_N}{\sin\vartheta}d\vartheta\Big)^2=0 .$$
$f_N$ is real or $i$ times a real function; so the left side is, up to the sign, $\pi$ times the variance of a real function, and $f_N=C\sin\vartheta$ with a constant $C\ne0$. The function $f_N(\vartheta)e^{iN\beta}$ is an average of rotated copies of $\varphi$ with the weight $e^{-iN\cdot}$, so it is of class $C^1$. But $\sin\vartheta\,e^{iN\beta}$ is, in the plane coordinates $x'=(\sin\vartheta\cos\beta,\sin\vartheta\sin\beta)$ near $e$, homogeneous of degree $1$ and not linear if $N\ge2$, so it is not
differentiable at $e$. Hence $N=1$, and $\varphi=2\operatorname{Re}(C\sin\vartheta\,e^{i\beta})$ is linear. (If all $f_k$ with $k\ne0$ vanish, then $\varphi=f_0=0$.) $\square$

*Remark.* For $\varphi=\operatorname{Re}(C\sin\vartheta\,e^{iN\beta})$ all $V_\varphi(u)$, $u\perp e$, are $0$; this Lipschitz function shows that the regularity at the poles is needed in Theorem 34. No condition on the functions $f_k$ is used except $\varphi\in C^1$; so the class is infinite-dimensional and contains functions with no other regularity.

*Numerical check of the one-wave step (not used).* `code_A/lip_check.py`, $d=3$, a cubic harmonic $\varphi$, one wave as in Lemma 37 with two harmonics: the maximum over 60 directions $u=e(\theta)$ of $|V_{\varphi+w}-V_\varphi-I_{[(2as+s^2)e\otimes e]}|$ is $0.064,0.029,0.022,0.0100,0.0039,0.0019$ for $\lambda=40,80,160,320,640,1280$ (order $\lambda^{-1}$, as it should be for $I_{[fe\otimes e]}+Rr$ with $f,r=O(\lambda^{-1/2})$);
with $\partial_e\varphi$ in place of $a=\partial_e\varphi-m_\varphi(e)$ it is of order $\lambda^{-1/2}$.

## 6. Steps that an auditor should attack

(1) (2.1) and Lemma 36: uniformity in $u$ near the boundary of $\pm e(\overline B)$ and in $k$; that $\langle e(\theta_u),u\rangle^2=1$ gives the triangular system; the parity in $u$. (2) Lemma 37: the sign of the term $-2|C|m_\varphi m_w$, which changes $\partial_e\varphi$ to $a=\partial_e\varphi-m_\varphi(e)$; that $T'$ stays diagonal; the preservation of $\Lambda$. (3) Lemma 38: the order of the choices. (4) Section 4: $\nabla$ is of the first Baire class; the passage to the limit in $V$.
(5) Theorem 34: the reality of $f_k$ and the regularity at the poles.

## 7. Proposed sentences for the sheet

> *Lemma V needs regularity.* For every $d\ge3$ there are nonlinear odd Lipschitz functions $\varphi$ on $S^{d-1}$, arbitrarily small in $C^0$, with $V_\varphi(u)=c>0$ for almost all $u$ (Baire category method; waves of high frequency change the relaxed equation $V_\varphi+\int_{C_u}T(u,u)=c$ by a rank-one tensor up to an error that is small as a tensor). They are not of class $C^{1,1}$, which is the class that belongs to convex bodies. **[Note of 30 December 2026, audit issue 1: replace this sentence by: The construction gives only Lipschitz functions. For an odd function $\varphi$, $1+t\varphi$ is a support function for small $t>0$ if and only if $\varphi$ is of class $C^{1,1}$; whether there are nonlinear solutions of this class is open.]** On the other hand, on $S^2$ an odd $C^1$ function with finitely many Fourier modes in the longitude about $e$ and a twofold axis orthogonal to $e$ is linear if $V_\varphi$ is constant on $e^\perp$.
