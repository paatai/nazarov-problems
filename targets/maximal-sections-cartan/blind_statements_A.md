Curated by Paata Ivanisvili

# Blind statements A: convex bodies with the symmetry of Cartan's cubic (problem N110)

Definitions, hypotheses and conclusions only. (If you want to work without any hint, do not open the other files of this folder.)

**Definitions.** For a convex body $K\subset\mathbb R^d$ (compact, convex, with interior points) and $u\in S^{d-1}$ let
$$M_K(u)=\max_{t\in\mathbb R}\mathrm{vol}_{d-1}\big(K\cap(u^\perp+tu)\big),\quad P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp),\quad A_K(u)=\mathrm{vol}_{d-1}(K\cap u^\perp).$$
$h_K$ is the support function on $S^{d-1}$. Put $n=d-1$, $C_u=S^n\cap u^\perp$. For a Lipschitz function $\varphi$ on $S^n$ let $m_\varphi(u)$ be the mean value over $C_u$ of the derivative $\partial_u\varphi$ in the direction $u$ (which is tangent to $S^n$ at the points of $C_u$), and
$$V_\varphi(u)=\text{mean value over }C_u\text{ of }(\partial_u\varphi-m_\varphi(u))^2 .$$

Let $m\in\{1,2,4,8\}$, $d=3m+2$, and let $\mathbb R^d$ be the space of traceless Hermitian $3\times3$ matrices over $\mathbb R,\mathbb C,\mathbb H,\mathbb O$ respectively, with $|x|^2=\operatorname{tr}x^2$. Let $G$ be the group $SO(3),SU(3),Sp(3),F_4$ with its natural action. *Invariant* means $G$-invariant. $F(x)=\sqrt6\operatorname{tr}x^3$. The orbits of $G$ on $S^n$ are the level sets of $F$, and $F(S^n)=[-1,1]$. An invariant function on $S^n$ is written as a function of $s=F(u)\in[-1,1]$.
For even functions $w$ of $s$ let
$$\ell_1(w)=w(0)-\int_0^1\frac{w(s)-w(0)}{s^2}ds,\qquad\ell_2(w)=w(0)-w''(0),\qquad\ell_4(w)=w(0)-2w''(0)+\tfrac19w^{(4)}(0),$$
$$\ell_8(w)=\sum_{k=0}^4\frac{(-4)(-3)\cdots(-5+k)}{\frac12\cdot\frac32\cdots(k-\frac12)}\cdot\frac{w^{(2k)}(0)}{(2k)!}\quad(\text{empty products are }1).$$

**Claim 1.** Let $\varphi\in C^{1,1}(S^n)$ be odd and invariant, and let $V_\varphi$ be constant. Then $\varphi=0$. (For each of the four $m$.)

**Claim 2.** Let $K$ be an invariant convex body with $C^2$ boundary of positive curvature. Then $\ell_m(P_K-A_K)=0$. If $P_K\equiv c_2$ and $M_K\equiv c_1$, then
$$c_2-c_1=\int_0^1\frac{M_K-A_K}{s^2}ds\ \ (m=1),\qquad c_2-c_1=\frac{d^2}{ds^2}(M_K-A_K)\Big|_{s=0}\ \ (m=2).$$

**Claim 3.** Let $k=2$ if $m=1$ and $k=m+4$ if $m\in\{2,4,8\}$. There is $\delta>0$ such that every invariant convex body $K$ with $\|h_K-1\|_{C^k(S^n)}<\delta$ for which $P_K$ and $M_K$ are constant is a ball.

**Claim 4.** Let $d\ge3$, and let $\Gamma\subset O(d)$ be a closed group with an orbit of codimension at most one in $S^{d-1}$. Let $K$ be a $\Gamma$-invariant convex body with $P_K$ and $M_K$ constant. If $d\notin\{5,8,14,26\}$, then $K$ is a ball. If $d\in\{5,8,14,26\}$, then $K$ is a ball provided that $\|h_K-1\|_{C^{12}}<\delta$, where $\delta>0$ does not depend on $\Gamma$ and $K$.

**Questions for the reader.** (a) Prove or refute each claim. (b) Can closeness to the ball in Claim 3 be omitted? (c) Is there a source for Claim 1 or 2?
