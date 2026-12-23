Curated by Paata Ivanisvili

# Statements for the blind reader: maximal-sections-cartan, part A4 ($\mathbb R^{14}$)

(From `constructor_A4.md`, 22 December 2026, 12:55 PT. No proofs, no hints.)

**Setting.** $\mathbb R^{14}$ is the space of traceless Hermitian $3\times3$ matrices over the quaternions with $\langle x,y\rangle=\operatorname{Re}\operatorname{tr}xy$; $G=Sp(3)$ acts by $x\mapsto gxg^*$. For a convex body $K\subset\mathbb R^d$ and $u\in S^{d-1}$:
$P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$, $A_K(u)=\mathrm{vol}_{d-1}(K\cap u^\perp)$, $M_K(u)=\max_t\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$.
$q=\frac1{\sqrt2}\operatorname{diag}(1,0,-1)$, $q'=\frac1{\sqrt6}\operatorname{diag}(-1,2,-1)$. For an invariant $K$ the boundary points $\xi q+\eta q'$ with $\xi>\sqrt3|\eta|$ form a graph $\xi=\xi(\eta)$, $\eta_-<\eta<\eta_+$; $z(\eta)=\xi(\eta)^2-3\eta^2$.

**Statement 1.** Let $K\subset\mathbb R^{14}$ be a $G$-invariant convex body for which $P_K$ and $M_K$ are constant. Then $K$ is a ball. (No smoothness, no closeness to a ball is assumed.)

**Statement 2 (section formula).** Let $\mathbb F=\mathbb R,\mathbb C,\mathbb H$, $m=1,2,4$, let $K$ be a convex body in the space $\mathbb R^{3m+2}$ of traceless Hermitian $3\times3$ matrices over $\mathbb F$, invariant under conjugation by unitary matrices over $\mathbb F$. Let $u=\operatorname{diag}(u_1,u_2,u_3)$ be a unit vector, $u_1>u_2>u_3$, $a=u_1-u_2$, $b=u_2-u_3$, $\ell=\sqrt{\frac32}\eta$, $T=t+2\ell u_2$, $W=xy(a-x)(a+y)(b+x)(b-y)$. Then with a constant $C>0$ that depends only on $m$
$$\mathrm{vol}_{3m+1}\big(K\cap(u^\perp+tu)\big)=\frac C{(ab(a+b))^{m-1}}\int_{\eta_-}^{\eta_+}\!\!d\eta\int_0^a\!\!dx\int_0^b\!\!dy\;W^{\frac m2-1}\int_0^{z(\eta)/2}\!\!p^m\Big(p-\frac{(T+2\ell x)(T-2\ell y)}{(x+y)^2}\Big)_+^{\frac m2-1}dp .$$

**Statement 3.** For every invariant convex body $K\subset\mathbb R^{14}$, with a constant $U>0$ that does not depend on $K$,
$$A_K(q)=\frac U{64}\int z^5(5\xi^2+\eta^2)\,d\eta,\qquad(P_K-A_K)(q)\ge\frac U{40}\int\xi^2z^4\Big(\frac{z'}2+4\eta\Big)^2d\eta .$$

Known results that may be used: for an invariant convex body with $P_K$ constant and $M_K$ constant, $N=M_K-A_K$ is a function of $s=\sqrt6\operatorname{Re}\operatorname{tr}u^3$ of class $C^4$ near $s=0$, and $(P_K-M_K)=4[N]_2-\frac83[N]_4$, where $[N]_k$ is the Taylor coefficient of $s^k$ at $s=0$ (Theorem 2 of part A and Lemma 8 of part A2 of this folder).
