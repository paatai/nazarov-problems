Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): operators that almost intertwine two unitary operators (N013)

Statements file: `blind_statements_A.md`, md5 a1fecdd81bcaa923d2ab22c7371660d5. Started 00:13 PT, Tuesday 22 December 2026 (America/Los_Angeles). Only the statements file and the rules were read.

## 0. Verdicts

| Statement | Verdict | Proof |
|---|---|---|
| Theorem 1 | **VALID** | Section 2 |
| Theorem 2 | **VALID** | Section 4 (with Lemma 3.1) |
| Theorem 3 (a) | **VALID** | Section 3 |
| Theorem 3 (b) | **VALID**, with the wording C1 | Section 5 |
| Corollary 4 (a), (b) | **VALID** | Section 6; (a) follows from an identity, (6.1) |
| Corollary 5 | **VALID** | Section 6 |

**Corrections (wording only).**
- **C1.** Theorem 3 (b), "If $U_1,U_2$ are singular, then $\Sigma$ is singular": this must be read as "then $F,T_1,T_2,Y,c$ *can be chosen* so that $\Sigma$ is singular". For an arbitrary representation $X=Y+c\,T_2^*T_1$ the claim is false; example in 7.3.
- **C2.** Theorem 3 (b) is meant for $r\ge1$. For $r=0$ it says $X=Y$.

**Route.** After scaling, $\|X\|<1=c$. Put on $\mathcal H_1\oplus\mathcal H_2$ the inner product with the Gram operator $\begin{pmatrix}I&X^*\\X&I\end{pmatrix}$. The operator $W=U_1\oplus U_2$ is not unitary for it, but it is isometric on two closed subspaces $\mathcal L_1\supset\mathcal H_1$, $\mathcal L_2\supset\mathcal H_2$ of codimension $\operatorname{rank}K$.
Extend the first restriction to a unitary operator $W_1$, and correct $W_1$ by a unitary operator that differs from $I$ only on a subspace of dimension $\operatorname{rank}K$, so that the result $W_2$ extends the second restriction. For infinite rank use polar decompositions. For finite rank the pair $(W_1,W_2)$ has a Herglotz function $F$ for which $\operatorname{Re}F$ and $4\operatorname{Re}F^{-1}$ are the
Poisson integrals of the spectral measures of $W_1$ and $W_2$; restriction to $\mathcal H_1$, $\mathcal H_2$ makes the measures smaller, and this is Theorem 2.

## 1. Conventions

**1.1.** If $U,W$ are unitary and $TU=WT$, then $T\phi(U)=\phi(W)T$ and $T^*\phi(W)=\phi(U)T^*$ for all bounded Borel functions $\phi$ on $\mathbb T$. *Proof.* $TU=WT$ gives $W^{-1}T=TU^{-1}$, so the first identity holds for trigonometric polynomials. For fixed $h,g$ the complex measures $(\mathbf 1_E(U)h,T^*g)$ and $(\mathbf 1_E(W)Th,g)$ have the same Fourier coefficients,
hence they are equal. The second identity follows by taking adjoints. $\square$ In particular, if $T$ is an isometry, then $TT^*$ commutes with $W$, and $T^*\mathbf 1_E(W)T=\mathbf 1_E(U)$.

**1.2.** For a bounded operator $K$ let $\mathfrak S(K)$ be the set of all finite sums of operators $RKS$ and $RK^*S$ with bounded $R,S$ (between arbitrary Hilbert spaces). It is closed under sums, adjoints and multiplication by bounded operators. If $K$ is compact, or $K\in S_p$ for some $p\in(0,\infty)$, then all operators in $\mathfrak S(K)$ have the same property.

**1.3.** For $z\in\mathbb D$, $\zeta\in\mathbb T$: $\frac{1-|z|}{1+|z|}\le\frac{1-|z|^2}{|\zeta-z|^2}\le\frac{1+|z|}{1-|z|}$. So $P_z[M]\ge\frac{1-|z|}{1+|z|}M(\mathbb T)$ for a positive matrix measure $M$. If $M(E)=C^*\mathbf 1_E(U)C$, then $P_z[M]=(1-|z|^2)\,C^*(U-z)^{-1*}(U-z)^{-1}C$, and the two resolvents may be exchanged.

**1.4.** Let $H\in M_r(\mathbb C)$ with $\operatorname{Re}H\ge\beta I$, $\beta>0$. Then $H$ is invertible and $\|H^{-1}\|\le1/\beta$, since $\beta\|e\|^2\le\operatorname{Re}(He,e)\le\|He\|\|e\|$. Moreover $\operatorname{Re}(H^{-1})=H^{-1*}(\operatorname{Re}H)H^{-1}$.

## 2. Proof of Theorem 1

Replace $X$ by $X/c$ and $K$ by $K/c$. So let $\|X\|<1$ and $c=1$.

**2.1. The space.** Let $\mathcal G$ be the vector space $\mathcal H_1\oplus\mathcal H_2$ with the inner product
$$\langle(h_1,h_2),(h_1',h_2')\rangle=(h_1,h_1')+(h_2,h_2')+(Xh_1,h_2')+(h_2,Xh_1').$$
Since $2|(Xh_1,h_2)|\le\|X\|(\|h_1\|^2+\|h_2\|^2)$, the new norm is equivalent to the old one, so $\mathcal G$ is a Hilbert space. Let $\pi_i:\mathcal G\to\mathcal H_i$ be the (bounded) coordinate maps, and $J_1h_1=(h_1,0)$, $J_2h_2=(0,h_2)$. The $J_i$ are isometries, and $\langle J_1h_1,J_2h_2\rangle=(Xh_1,h_2)$, that is, $J_2^*J_1=X$. This is item 2.

**2.2. The operator $W$.** Let $W(h_1,h_2)=(U_1h_1,U_2h_2)$. It is a bounded and boundedly invertible operator on $\mathcal G$, and
$$WJ_1=J_1U_1,\qquad WJ_2=J_2U_2 .\tag{2.1}$$
Put $L=U_2^*K=U_2^*XU_1-X$. For $g,g'\in\mathcal G$ the definitions give
$$\langle Wg,Wg'\rangle=\langle g,g'\rangle+(L\pi_1g,\pi_2g')+(\pi_2g,L\pi_1g').\tag{2.2}$$

**2.3. Lemma (extension).** *Let $\mathcal L$ be a closed subspace of a Hilbert space $\mathcal G$ and $V:\mathcal L\to\mathcal G$ an isometry for which $\mathcal K_0=(V-I)\mathcal L$ has finite dimension. Then there is a unitary operator $\Theta$ on $\mathcal G$ with $\Theta|_{\mathcal L}=V$ and $\Theta=I$ on $\mathcal K_0^\perp$, $\Theta\mathcal K_0=\mathcal K_0$. In particular $\operatorname{rank}(I-\Theta)\le\dim\mathcal K_0$.*

*Proof.* Let $P$ be the orthogonal projection onto $\mathcal K_0$. For $g\in\mathcal L$ we have $(I-P)Vg=(I-P)g$, hence
$\|PVg\|^2=\|Vg\|^2-\|(I-P)Vg\|^2=\|g\|^2-\|(I-P)g\|^2=\|Pg\|^2$. So $Pg\mapsto PVg$, $g\in\mathcal L$, is a well-defined linear isometry between two subspaces of the finite-dimensional space $\mathcal K_0$. Extend it to a unitary operator $\theta$ on $\mathcal K_0$, and let $\Theta=\theta$ on $\mathcal K_0$, $\Theta=I$ on $\mathcal K_0^\perp$.
For $g\in\mathcal L$: $\Theta g=\theta Pg+(I-P)g=PVg+(I-P)Vg=Vg$. $\square$

**2.4. $\operatorname{rank}K=r<\infty$.** Let
$$\mathcal L_1=\{g\in\mathcal G:L^*\pi_2g=0\}\supset J_1\mathcal H_1,\qquad\mathcal L_2=\{g\in\mathcal G:L\pi_1g=0\}\supset J_2\mathcal H_2 .$$
These are closed subspaces of codimension $r$ (the maps $\pi_i$ are onto and $\operatorname{rank}L=\operatorname{rank}L^*=r$). If $g\in\mathcal L_1$ or $g\in\mathcal L_2$, then $(L\pi_1g,\pi_2g)=(\pi_1g,L^*\pi_2g)=0$. So by (2.2) $W$ is isometric on $\mathcal L_1$ and on $\mathcal L_2$.

*Choice of $W_1$.* Since $W$ is a bijection of $\mathcal G$, the closed subspace $W\mathcal L_1$ has codimension $r$, too. Let $W_1=W$ on $\mathcal L_1$, and on $\mathcal L_1^\perp$ let $W_1$ be any unitary map onto $(W\mathcal L_1)^\perp$ (both have dimension $r$). Then $W_1$ is unitary, and $W_1J_1=WJ_1=J_1U_1$.

*Choice of $W_2$.* $V=W_1^{-1}W|_{\mathcal L_2}$ is an isometry $\mathcal L_2\to\mathcal G$ with $Vg=g$ for $g\in\mathcal L_1\cap\mathcal L_2$. The codimension of $\mathcal L_1\cap\mathcal L_2$ in $\mathcal L_2$ is at most the codimension of $\mathcal L_1$ in $\mathcal G$. So $\dim(V-I)\mathcal L_2\le r$. Let $\Theta$ be as in 2.3 and $W_2=W_1\Theta$. Then $W_2$ is unitary, $W_2=W$ on $\mathcal L_2$,
so $W_2J_2=WJ_2=J_2U_2$, and $\operatorname{rank}(W_1-W_2)=\operatorname{rank}(I-\Theta)\le r$. By 2.6 below $K=J_2^*(W_1-W_2)J_1$, so the rank is exactly $r$. Items 1–3 are proved (operators of finite rank belong to all $S_p$). Note also that $W_i-W$ vanishes on $\mathcal L_i$, so $\operatorname{rank}(W_i-W)\le r$.

**2.5. $K$ compact, $\operatorname{rank}K=\infty$.** Adjoints are now taken in $\mathcal G$. By (2.2), $\Delta:=W^*W-I=\pi_2^*L\pi_1+\pi_1^*L^*\pi_2\in\mathfrak S(K)$. With respect to $\mathcal G=J_1\mathcal H_1\oplus\mathcal N$, $\mathcal N=(J_1\mathcal H_1)^\perp$, we have by (2.1)
$$W=\begin{pmatrix}U&R\\0&S\end{pmatrix},\qquad W^*W-I=\begin{pmatrix}0&U^*R\\R^*U&R^*R+S^*S-I\end{pmatrix},$$
where $U$ is unitary (it is $J_1U_1J_1^*$ on $J_1\mathcal H_1$). $S$ is invertible, because $W$ is invertible and maps $J_1\mathcal H_1$ onto itself, so that it induces an invertible operator on $\mathcal G/J_1\mathcal H_1\cong\mathcal N$. The blocks of $\Delta$ are in $\mathfrak S(K)$; so $R\in\mathfrak S(K)$ and $S^*S-I\in\mathfrak S(K)$.
The operator $V=S(S^*S)^{-1/2}$ is unitary on $\mathcal N$. From $t^{-1/2}-1=-(t-1)\,\phi(t)$, $\phi(t)=t^{-1/2}(1+t^{1/2})^{-1}$, we get $V-S=-S(S^*S-I)\phi(S^*S)\in\mathfrak S(K)$. Let $W_1=U\oplus V$. Then $W_1$ is unitary, $W_1J_1=J_1U_1$ and $W_1-W\in\mathfrak S(K)$.
In the same way, with $J_2\mathcal H_2$ in place of $J_1\mathcal H_1$ (only $\Delta\in\mathfrak S(K)$ and (2.1) were used), we get a unitary $W_2$ with $W_2J_2=J_2U_2$ and $W_2-W\in\mathfrak S(K)$. So $W_1-W_2\in\mathfrak S(K)$. By 1.2 it is compact, and it is in $S_p$ if $K\in S_p$. Conversely, $K=J_2^*(W_1-W_2)J_1$ (2.6) shows that $K\in S_p$ if $W_1-W_2\in S_p$, and that
$\operatorname{rank}(W_1-W_2)=\infty=\operatorname{rank}K$ (both operators are compact, so both ranks are countably infinite).

**2.6. The converse identity.** Let 1 and 2 hold for some $\mathcal G,W_i,J_i$. By 1.1, $U_2J_2^*=J_2^*W_2$. So $XU_1-U_2X=c\,J_2^*J_1U_1-c\,U_2J_2^*J_1=c\,J_2^*W_1J_1-c\,J_2^*W_2J_1$.

**2.7. Item 4.** Let $K\in S_1$ and let $U_1,U_2$ be singular. In both constructions $W_i-W\in S_1$. Let $\widetilde{\mathcal H}$ be the orthogonal sum $\mathcal H_1\oplus\mathcal H_2$ with its old inner product, $\widetilde U=U_1\oplus U_2$ on it (a singular unitary operator), and $Z:\mathcal G\to\widetilde{\mathcal H}$ the identity map, bounded with bounded inverse. Then $\widetilde UZ=ZW$, so $\widetilde UZ-ZW_1=Z(W-W_1)\in S_1$.
By Pearson's theorem (Appendix A) the strong limit $\Omega=\lim_{n\to\infty}\widetilde U^{-n}ZW_1^nP_{ac}(W_1)$ exists. It satisfies $\widetilde U\Omega=\Omega W_1$, and $\|\Omega g\|\ge\|Z^{-1}\|^{-1}\|g\|$ for $g\in\operatorname{ran}P_{ac}(W_1)$. For such $g$ and every Borel set $E$ with $m(E)=0$ we have by 1.1 $\mathbf 1_E(\widetilde U)\Omega g=\Omega\mathbf 1_E(W_1)g=0$.
So the spectral measure of $\Omega g$ with respect to $\widetilde U$ is absolutely continuous; it is also singular, hence $\Omega g=0$ and $g=0$. So $P_{ac}(W_1)=0$, that is, $W_1$ is singular. The same argument applies to $W_2$. $\square$

**2.8. Remarks.** (i) No dilation is needed: $\mathcal G=J_1\mathcal H_1+J_2\mathcal H_2$, a direct (not orthogonal) sum. (ii) Item 3 holds for every class of operators that is closed under sums, adjoints and multiplication by bounded operators, with the same $W_1,W_2$. (iii) For $\operatorname{rank}K<\infty$ items 1–3 are also true for $c=\|X\|>0$: take an ultraproduct of the spaces $\mathcal G_k$ and of the operators for
constants $c_k\downarrow\|X\|$; isometries, unitary operators, the relations 1 and 2, and the bound $\operatorname{rank}(W_1-W_2)\le r$ pass to the ultraproduct (write $W_{1,k}-W_{2,k}=\sum_{j\le r}s_{j,k}(\cdot,u_{j,k})v_{j,k}$ with unit vectors). Nothing is said about item 4 in this case.

## 3. Pairs of unitary operators with a difference of finite rank; Theorem 3 (a)

**3.1. Lemma.** *Let $W_1$ be a unitary operator on $\mathcal G$, $\mathfrak a:\mathbb C^r\to\mathcal G$ injective, $\Sigma(E)=\mathfrak a^*\mathbf 1_E(W_1)\mathfrak a$; so $\Sigma(\mathbb T)=\mathfrak a^*\mathfrak a>0$.*

*(a) Let $F_0\in M_r(\mathbb C)$, $\operatorname{Re}F_0=\Sigma(\mathbb T)$. Then $F_0$ is invertible, $W_2=W_1(I-2\mathfrak a(F_0^*)^{-1}\mathfrak a^*)$ is unitary, and $\operatorname{rank}(W_1-W_2)=r$.*

*(b) Conversely, let $W_2$ be unitary, $\operatorname{rank}(W_1-W_2)=r$, and $\operatorname{ran}\mathfrak a=\operatorname{ran}(I-W_1^{-1}W_2)$. Then there is exactly one $F_0$ with $\operatorname{Re}F_0=\Sigma(\mathbb T)$ and $W_2=W_1(I-2\mathfrak a(F_0^*)^{-1}\mathfrak a^*)$.*

*(c) In this situation let $\mathfrak b=2W_1\mathfrak a(F_0^*)^{-1}$, so that $W_1-W_2=\mathfrak b\mathfrak a^*$, let $M_{\mathfrak b}(E)=\mathfrak b^*\mathbf 1_E(W_2)\mathfrak b$, and*
$$F(z)=\tfrac12(F_0-F_0^*)+\int_{\mathbb T}\frac{\zeta+z}{\zeta-z}\,d\Sigma(\zeta),\qquad z\in\mathbb D .$$
*Then $F(0)=F_0$, $F(z)$ is invertible, and for all $z\in\mathbb D$*
$$\operatorname{Re}F(z)=P_z[\Sigma],\qquad4\operatorname{Re}\bigl(F(z)^{-1}\bigr)=P_z[M_{\mathfrak b}].\tag{3.1}$$

*Proof.* (a) $F_0$ is invertible by 1.4. Put $G=2(F_0^*)^{-1}$. Then $G^{-1}+(G^*)^{-1}=\frac12(F_0^*+F_0)=\mathfrak a^*\mathfrak a$. Multiplying by $G^*$ from the left and by $G$ from the right, or by $G$ from the left and by $G^*$ from the right, we get
$$G+G^*=G^*\mathfrak a^*\mathfrak aG=G\mathfrak a^*\mathfrak aG^*.\tag{3.2}$$
So $(I-\mathfrak aG\mathfrak a^*)^*(I-\mathfrak aG\mathfrak a^*)=I-\mathfrak a(G+G^*-G^*\mathfrak a^*\mathfrak aG)\mathfrak a^*=I$, and in the same way for the other order. $W_1-W_2=W_1\mathfrak aG\mathfrak a^*$ has rank $r$, because $\mathfrak a$ is injective, $\mathfrak a^*$ is onto $\mathbb C^r$ and $G$ is invertible.

(b) $I-\Theta$, $\Theta=W_1^{-1}W_2$, is a normal operator of rank $r$ with range $\mathcal E=\operatorname{ran}\mathfrak a$; so it vanishes on $\mathcal E^\perp$ and maps $\mathcal E$ bijectively onto itself. As $\mathfrak a:\mathbb C^r\to\mathcal E$ and $\mathfrak a^*:\mathcal E\to\mathbb C^r$ are bijective and $\mathfrak a^*=0$ on $\mathcal E^\perp$, there is exactly one $G\in M_r$ with $I-\Theta=\mathfrak aG\mathfrak a^*$, and $G$ is invertible.
$\Theta^*\Theta=I$ gives $\mathfrak a(G+G^*-G^*\mathfrak a^*\mathfrak aG)\mathfrak a^*=0$, so $G+G^*=G^*\mathfrak a^*\mathfrak aG$ and $(G^*)^{-1}+G^{-1}=\mathfrak a^*\mathfrak a$. Put $F_0=2(G^*)^{-1}$.

(c) $\operatorname{Re}F(z)=P_z[\Sigma]\ge\frac{1-|z|}{1+|z|}\Sigma(\mathbb T)>0$, so $F(z)$ is invertible; $F(0)=\frac12(F_0-F_0^*)+\operatorname{Re}F_0=F_0$. Since $\frac\zeta{\zeta-z}=\frac12\bigl(1+\frac{\zeta+z}{\zeta-z}\bigr)$,
$$\mathfrak a^*(W_1-z)^{-1}W_1\mathfrak a=\tfrac12\bigl(\operatorname{Re}F_0+F(z)-\tfrac12(F_0-F_0^*)\bigr)=\tfrac12(F(z)+F_0^*).$$
Using $W_2-z=(W_1-z)-\mathfrak b\mathfrak a^*$ and $\mathfrak bF_0^*=2W_1\mathfrak a$ we obtain
$$(W_2-z)\,(W_1-z)^{-1}W_1\mathfrak aF(z)^{-1}=W_1\mathfrak aF(z)^{-1}-\tfrac12\mathfrak b(F(z)+F_0^*)F(z)^{-1}=-\tfrac12\mathfrak b,$$
that is, $(W_2-z)^{-1}\mathfrak b=-2(W_1-z)^{-1}W_1\mathfrak aF(z)^{-1}$. By 1.3 (note that $W_1$ is unitary and commutes with its resolvent)
$$P_z[M_{\mathfrak b}]=4F(z)^{-1*}P_z[\Sigma]F(z)^{-1}=4F(z)^{-1*}(\operatorname{Re}F(z))F(z)^{-1}=4\operatorname{Re}(F(z)^{-1}).\qquad\square$$

**3.2. Theorem 3 (a).** Let $F$ be analytic in $\mathbb D$, $\operatorname{Re}F\ge0$, $\operatorname{Re}F(0)>0$. By the Herglotz representation $F(z)=\frac12(F(0)-F(0)^*)+\int\frac{\zeta+z}{\zeta-z}d\Sigma(\zeta)$ with a unique positive matrix measure, $\Sigma(\mathbb T)=\operatorname{Re}F(0)$. In $L^2(\Sigma)$ we have $\mathfrak a^*\mathbf 1_E(W_1^F)\mathfrak a=\Sigma(E)$, and $\mathfrak a$ is injective because $\Sigma(\mathbb T)>0$.
So Lemma 3.1 (a) with $F_0=F(0)$ gives the claim, and (3.1) holds for this $F$. $\square$

## 4. Proof of Theorem 2

**4.1. Lemma (comparison of spectral measures).** *Let $W$, $U$ be unitary operators on $\mathcal G$, $\mathcal H$ and $\mathfrak c:\mathbb C^r\to\mathcal G$, $C:\mathbb C^r\to\mathcal H$ linear with $C^*\mathbf 1_E(U)C\le\mathfrak c^*\mathbf 1_E(W)\mathfrak c$ for all Borel sets $E$. Then there is a contraction $T:\mathcal H\to\mathcal G$ with $TU=WT$ and $T^*\mathfrak c=C$.*

*Proof.* For a finite sum $f(\zeta)=\sum_k\zeta^kf_k$, $f_k\in\mathbb C^r$, $k\in\mathbb Z$, we have $\|\sum_kU^kCf_k\|^2=\sum_{k,l}(C^*U^{k-l}Cf_k,f_l)=\int(dM_Cf,f)$, $M_C(E)=C^*\mathbf 1_E(U)C$, and the same formula for $W,\mathfrak c$. (The integral is the limit of the sums $\sum_i(M_C(E_i)f(\zeta_i),f(\zeta_i))$ over fine partitions, so it is monotone in the matrix measure.)
Hence $\sum_kW^k\mathfrak cf_k\mapsto\sum_kU^kCf_k$ is a well-defined contraction. It extends to the closed linear span $\mathcal G_0$ of the vectors $W^k\mathfrak ce$. This space reduces $W$. Let $S_0$ be the extension by $0$ on $\mathcal G_0^\perp$. Then $S_0W=US_0$ and $S_0\mathfrak c=C$. Put $T=S_0^*$ and use 1.1. $\square$

**4.2. (i) ⟹ (ii).** Let $\|X\|\le1$, $K=XU_1-U_2X=BA^*$; so $\operatorname{rank}K=r$. Let $c>\|X\|$ and let $\mathcal G,W_i,J_i$ be as in Theorem 1. Let $\mathfrak a_0:\mathbb C^r\to\mathcal G$ be injective with range $\operatorname{ran}(I-W_1^{-1}W_2)$, and write $W_1-W_2=\mathfrak b_0\mathfrak a_0^*$ as in Lemma 3.1. Then
$$BA^*=c\,(J_2^*\mathfrak b_0)(\mathfrak a_0^*J_1).$$
The left side has rank $r$. So $J_2^*\mathfrak b_0$ is injective and $\mathfrak a_0^*J_1$ is onto $\mathbb C^r$, and $A^*$ and $\mathfrak a_0^*J_1$ have the same kernel $\ker K$. Both are onto $\mathbb C^r$; hence $\mathfrak a_0^*J_1=QA^*$ with an invertible $Q\in M_r$. Let $\mathfrak a=\mathfrak a_0(Q^*)^{-1}$. It has the same range as $\mathfrak a_0$, and $\mathfrak a^*J_1=A^*$. Let $\mathfrak b$ and $F=F_c$ belong to $\mathfrak a$ as in Lemma 3.1 (b), (c).
Then $BA^*=c\,J_2^*\mathfrak bA^*$, so
$$A=J_1^*\mathfrak a,\qquad B=c\,J_2^*\mathfrak b .\tag{4.1}$$
By 1.1 the projection $J_1J_1^*$ commutes with $W_1$ and $\mathbf 1_E(U_1)=J_1^*\mathbf 1_E(W_1)J_1$, so $M_A(E)=\mathfrak a^*J_1J_1^*\mathbf 1_E(W_1)\mathfrak a\le\mathfrak a^*\mathbf 1_E(W_1)\mathfrak a=\Sigma(E)$. In the same way $M_B\le c^2M_{\mathfrak b}$. By (3.1)
$$\operatorname{Re}F_c(z)\ge P_z[M_A],\qquad4c^2\operatorname{Re}\bigl(F_c(z)^{-1}\bigr)\ge P_z[M_B],\qquad z\in\mathbb D .\tag{4.2}$$
If $\|X\|<1$, take $c=1$. If $\|X\|=1$, let $c=c_k\downarrow1$. Let $\beta>0$ be the smallest eigenvalue of $B^*B=M_B(\mathbb T)$. By (4.2), 1.3 and 1.4 (for $H=F_c(z)^{-1}$), $\|F_c(z)\|\le\frac{4c^2}\beta\frac{1+|z|}{1-|z|}$. By Montel's theorem a subsequence converges locally uniformly to an analytic function $F$. Then $\operatorname{Re}F(z)\ge P_z[M_A]\ge\frac{1-|z|}{1+|z|}A^*A>0$, so $F(z)$ is invertible,
$F_{c_k}(z)^{-1}\to F(z)^{-1}$ along the subsequence, and (ii) follows.

**4.3. (ii) ⟹ (i).** Let $F$ be as in (ii). Then $\operatorname{Re}F(0)\ge A^*A>0$ and $\operatorname{Re}F\ge0$. Take $L^2(\Sigma)$, $\mathfrak a$, $W_1=W_1^F$, $W_2=W_2^F$ from Theorem 3 (a), and $\mathfrak b=2W_1\mathfrak a(F(0)^*)^{-1}$. By (3.1), $P_z[\Sigma]=\operatorname{Re}F(z)\ge P_z[M_A]$ and $P_z[M_{\mathfrak b}]=4\operatorname{Re}(F(z)^{-1})\ge P_z[M_B]$ for all $z\in\mathbb D$.
A real measure $\nu$ with $P_z[\nu]\ge0$ for all $z\in\mathbb D$ is positive, because it is the weak-* limit of the measures $P_{\rho\zeta}[\nu]\,dm(\zeta)$, $\rho\to1$. Applied to $\nu(E)=((\Sigma-M_A)(E)e,e)$, $e\in\mathbb C^r$, and to $M_{\mathfrak b}-M_B$, this gives $\Sigma\ge M_A$ and $M_{\mathfrak b}\ge M_B$. By Lemma 4.1 there are contractions $T_i:\mathcal H_i\to L^2(\Sigma)$ with
$T_iU_i=W_iT_i$, $T_1^*\mathfrak a=A$, $T_2^*\mathfrak b=B$. Put $X=T_2^*T_1$. Then $\|X\|\le1$, and by 1.1
$$XU_1-U_2X=T_2^*W_1T_1-T_2^*W_2T_1=T_2^*\mathfrak b\,\mathfrak a^*T_1=BA^*.\qquad\square$$

**4.4. Remark.** Applied to $B/t$, the theorem says that the least norm of a solution $X$ of $XU_1-U_2X=BA^*$ is the least $t>0$ for which there is $F$ with $\operatorname{Re}F\ge P[M_A]$, $4t^2\operatorname{Re}F^{-1}\ge P[M_B]$, and that this minimum is attained if there is a bounded solution.

## 5. Proof of Theorem 3 (b)

Let $\operatorname{rank}(XU_1-U_2X)=r$, $1\le r<\infty$; then $X\ne0$. Let $c>\|X\|$ and take $\mathcal G,W_i,J_i$ from Theorem 1; so $\operatorname{rank}(W_1-W_2)=r$. Let $\mathfrak a:\mathbb C^r\to\mathcal G$ be injective with range $\operatorname{ran}(I-W_1^{-1}W_2)$, $\Sigma(E)=\mathfrak a^*\mathbf 1_E(W_1)\mathfrak a$, and let $F_0$, $F$ be as in Lemma 3.1 (b), (c). $F$ satisfies the hypotheses of (a), and $\Sigma$ is its measure.

*The space $L^2(\Sigma)$ inside $\mathcal G$.* As in 4.1, $\sum_k\zeta^kf_k\mapsto\sum_kW_1^k\mathfrak af_k$ is isometric from the trigonometric polynomials in $L^2(\Sigma)$ into $\mathcal G$. The trigonometric polynomials are dense in $L^2(\Sigma)$: if $\Sigma=\dot\Sigma\tau$, $\tau=\operatorname{tr}\Sigma$, and $h\in L^2(\Sigma)$ is orthogonal to all $\zeta^ke$, then the complex measures $(\dot\Sigma h,e)\tau$ have vanishing Fourier coefficients, so $\dot\Sigma h=0$
$\tau$-almost everywhere and $h=0$ in $L^2(\Sigma)$. So we get an isometry $V_0:L^2(\Sigma)\to\mathcal G$ with $V_0W_1^F=W_1V_0$ that maps the constant function $e$ to $\mathfrak ae$. Its range $\mathcal G_0$ is the closed span of the vectors $W_1^k\mathfrak ae$. If $\mathfrak a_F$ denotes the operator $\mathfrak a$ of (a), then $V_0\mathfrak a_F=\mathfrak a$, so $\mathfrak a_F=V_0^*\mathfrak a$, and
$$V_0W_2^F=W_1V_0(I-2\mathfrak a_F(F_0^*)^{-1}\mathfrak a_F^*)=W_1(V_0-2\mathfrak a(F_0^*)^{-1}\mathfrak a^*V_0)=W_2V_0 .$$
By 1.1 the projection $P_0=V_0V_0^*$ onto $\mathcal G_0$ commutes with $W_1$ and with $W_2$.

*The decomposition.* Let $T_i=V_0^*J_i$. These are contractions, and $T_iU_i=V_0^*W_iJ_i=W_i^FT_i$ by 1.1. Let
$$Y=X-c\,T_2^*T_1=c\,J_2^*J_1-c\,J_2^*P_0J_1=c\,J_2^*(I-P_0)J_1 .$$
As $W_1-W_2=\mathfrak b\mathfrak a^*$ and $\mathfrak a^*(I-P_0)=0$ (because $\operatorname{ran}\mathfrak a\subset\mathcal G_0$),
$$YU_1-U_2Y=c\,J_2^*(I-P_0)W_1J_1-c\,J_2^*W_2(I-P_0)J_1=c\,J_2^*(W_1-W_2)(I-P_0)J_1=0 .$$

*Singularity.* If $U_1,U_2$ are singular, then $W_1$ is singular by Theorem 1, item 4 ($K$ has finite rank), so $\Sigma$ is singular.

*Remark.* Every $c>\|X\|$ is possible here. If the statement on singularity is not needed, $c=\|X\|$ is possible, too: apply Theorem 2 to $X/\|X\|$; Section 4.3 gives $T_1,T_2$ for which $\|X\|T_2^*T_1$ has the same commutator as $X$.

*Converse.* If $X=Y+c\,T_2^*T_1$ with $YU_1=U_2Y$, $T_iU_i=W_i^FT_i$, then by 1.1 $XU_1-U_2X=c\,T_2^*(W_1^F-W_2^F)T_1$, and this has rank at most $r$. $\square$

## 6. Proofs of the corollaries

**6.1. Corollary 4 (a).** Fix $z\in\mathbb D$ and let $V_i=(I-\bar zU_i)(U_i-z)^{-1}$, a unitary operator because $|1-\bar z\zeta|=|\zeta-z|$ on $\mathbb T$. From $\frac{1-\bar z\zeta}{\zeta-z}+\bar z=\frac{1-|z|^2}{\zeta-z}$ we get $(1-|z|^2)(U_i-z)^{-1}=V_i+\bar zI$. As $K=X(U_1-z)-(U_2-z)X$,
$$(1-|z|^2)(U_2-z)^{-1}K(U_1-z)^{-1}=(1-|z|^2)\bigl[(U_2-z)^{-1}X-X(U_1-z)^{-1}\bigr]=V_2X-XV_1 .$$
Let $C_A=(1-|z|^2)^{1/2}(U_1-z)^{-1*}A$, $C_B=(1-|z|^2)^{1/2}(U_2-z)^{-1}B$. By 1.3, $C_A^*C_A=P_z[M_A]$ and $C_B^*C_B=P_z[M_B]$. The left side above is $C_BC_A^*$. By polar decomposition $\|C_BC_A^*\|=\|(C_B^*C_B)^{1/2}(C_A^*C_A)^{1/2}\|$. So
$$\bigl\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\bigr\|=\|V_2X-XV_1\|\le2\|X\| .\tag{6.1}$$
(It also follows from Theorem 2: if $P\le\operatorname{Re}F$ and $0<Q\le\operatorname{Re}(F^{-1})$, then $F^*QF\le\operatorname{Re}F$ by 1.4, so $\operatorname{Re}(Fe,e)\le\|Q^{1/2}Fe\|\|Q^{-1/2}e\|\le\operatorname{Re}(Fe,e)^{1/2}\|Q^{-1/2}e\|$, hence $P\le Q^{-1}$.)

**6.2. Corollary 4 (b).** The measures $E\mapsto(M_A(E)e,e)$, $(M_B(E)e,e)$ are at most $\|e\|^2\tau$. By Doob's theorem and polarization, $P_{\rho\zeta}[M_A]/P_{\rho\zeta}[\tau]\to\dot M_A(\zeta)$ and $P_{\rho\zeta}[M_B]/P_{\rho\zeta}[\tau]\to\dot M_B(\zeta)$, $\rho\to1$, for $\tau$-almost every $\zeta$. The same theorem with $m$ in the numerator shows that $1/P_{\rho\zeta}[\tau]=P_{\rho\zeta}[m]/P_{\rho\zeta}[\tau]$ tends $\tau$-almost
everywhere to the density $h$ of the $\tau$-absolutely continuous part of $m$. If $N$ is a Borel set with $m(N)=0$ that carries $\tau_s$, then $\int_Nh\,d\tau\le m(N)=0$; so $P_{\rho\zeta}[\tau]\to\infty$ for $\tau_s$-almost every $\zeta$. Divide (6.1) for $z=\rho\zeta$ by $P_z[\tau]$ and let $\rho\to1$. The square root is continuous on positive matrices, so $\dot M_A(\zeta)^{1/2}\dot M_B(\zeta)^{1/2}=0$, and $\dot M_A(\zeta)\dot M_B(\zeta)=0$,
for $\tau_s$-almost every $\zeta$. Then $\operatorname{ran}\dot M_B(\zeta)\subset\ker\dot M_A(\zeta)$, and the sum of the ranks is at most $r$.

*The remark on multiplicities.* $\operatorname{ran}K^*=\operatorname{ran}AB^*=\operatorname{ran}A$ and $\operatorname{ran}K=\operatorname{ran}B$, since $A^*$ and $B^*$ are onto $\mathbb C^r$. The restriction of $U_1$ to the closed span of the spaces $U_1^k\operatorname{ran}A$, $k\in\mathbb Z$, is unitarily equivalent to multiplication by $\zeta$ on $L^2(M_A)=\int^\oplus\operatorname{ran}\dot M_A(\zeta)\,d\tau(\zeta)$ (see Section 5), so its multiplicity function is
$\operatorname{rank}\dot M_A(\zeta)$ with respect to $\tau$. The same holds for $U_2$, $B$.

**6.3. Corollary 5.** Let $c>\|X\|$ and take $\mathcal G,W_i,J_i$ from Theorem 1. $W_1,W_2$ are singular by item 4, and $\operatorname{rank}(W_1-W_2)=r$. By 1.1, $U_2^nXU_1^{-n}=c\,U_2^nJ_2^*J_1U_1^{-n}=c\,J_2^*W_2^nW_1^{-n}J_1$ for all $n\in\mathbb Z$. So
$$\frac1N\sum_{n=1}^N\bigl(U_2^nXU_1^{-n}-U_2^{-n}XU_1^n\bigr)=c\,J_2^*\Bigl[\frac1N\sum_{n=1}^N\bigl(W_2^nW_1^{-n}-W_2^{-n}W_1^n\bigr)\Bigr]J_1 .$$
If the averages in brackets tended to $0$ in the weak operator topology, so would the left side. $\square$

## 7. Special cases and sharpness

**7.1. One-dimensional spaces.** $U_1=\zeta_1$, $U_2=\zeta_2\ne\zeta_1$, $X=x\in\mathbb C$; $A=1$, $B=x(\zeta_1-\zeta_2)$. Let $F(z)=\frac{\zeta_1+z}{\zeta_1-z}-\frac{\zeta_1+\zeta_2}{\zeta_1-\zeta_2}$; then $\operatorname{Re}F=P_z[\delta_{\zeta_1}]$, $F(\zeta_2)=0$, and $4\operatorname{Re}F(z)^{-1}=|\zeta_1-\zeta_2|^2P_z[\delta_{\zeta_2}]$ (check at $z=0$: $F(0)=\frac{-2\zeta_2}{\zeta_1-\zeta_2}$ and
$4\operatorname{Re}F(0)^{-1}=-2\operatorname{Re}(\zeta_1\bar\zeta_2-1)=|\zeta_1-\zeta_2|^2$). So (ii) holds for $|x|\le1$. For $\zeta_2=-\zeta_1$ and $z=0$ condition (ii) implies $4|x|^2\le4\operatorname{Re}F(0)^{-1}\le4/\operatorname{Re}F(0)\le4$, so it fails for $|x|>1$, as it should.

**7.2. The Riesz projection; the constants $4$ and $2$ are sharp.** Let $U_1=U_2$ be multiplication by $\zeta$ on $L^2(m)$, and $P_\pm$ the projections onto $\overline{\operatorname{span}}\{\zeta^k:k\ge0\}$ and onto its complement. For $X=\frac12(P_+-P_-)=P_+-\frac12I$ we get $Kf=\hat f(-1)\cdot1$, so $r=1$, $A=\bar\zeta$, $B=1$, $M_A=M_B=m$. A function $F$ with $\operatorname{Re}F\ge1$, $4t^2\operatorname{Re}F^{-1}\ge1$ exists if and only if $t\ge\frac12$ ($F=1$ for the "if"
part; for the "only if" part $1\le4t^2\operatorname{Re}F^{-1}\le4t^2/\operatorname{Re}F\le4t^2$). So the least norm of a solution is $\frac12$ (Remark 4.4), and $\|X\|=\frac12$. In (6.1) both sides are $1=2\|X\|$.

**7.3. Why C1 is needed.** $r=1$, $\mathcal H_1=\mathcal H_2=\mathbb C$, $U_1=1$, $U_2=-1$, $X=1$; so $K=2$. Let $F(z)=\frac{1+z}{1-z}+(1+z)=\frac{(1+z)(2-z)}{1-z}$. Its measure is $\Sigma=\delta_1+(1+\operatorname{Re}\zeta)\,m$, which is not singular. Take $A=1$, $B=2$. $\Sigma\ge\delta_1=M_A$. The measure of $4F^{-1}$ has at $-1$ the mass $\lim_{\rho\to1}\frac{1-\rho}2\cdot\frac{4(1+\rho)}{(1-\rho)(2+\rho)}=\frac43$, so
$3M_{\mathfrak b}\ge4\delta_{-1}=M_B$. By 4.3 for $B/\sqrt3$ there are contractions $T_i:\mathbb C\to L^2(\Sigma)$ with $T_iU_i=W_i^FT_i$ and $\sqrt3\,T_2^*T_1U_1-U_2\sqrt3\,T_2^*T_1=BA^*=2$, that is, $\sqrt3\,T_2^*T_1=1=X$. So $X=Y+c\,T_2^*T_1$ with $Y=0$, $c=\sqrt3$, $U_1,U_2$ are singular, and $\Sigma$ is not. (With $F(z)=\frac{1+z}{1-z}$, $c=1$ one gets a representation with $\Sigma=\delta_1$.)

**7.4. Degenerate cases.** $K=0$: $W_1=W_2=W$ is unitary on $\mathcal G$. $X=0$, any $c>0$: $\mathcal G=\mathcal H_1\oplus\mathcal H_2$. A common eigenvalue: for $U_1=U_2=1$ on $\mathbb C$ and $A,B\ne0$ the equation has no solution; (6.1) fails for $z\to1$, and so does (ii). If $U_1$ and $U_2$ have disjoint spectra, the solution $X$ is unique, and Theorem 2 is an exact formula for its norm.

## Appendix A. Pearson's theorem for unitary operators (proof, so that nothing is imported)

**Theorem.** *Let $U$, $W$ be unitary on $\mathcal K$, $\mathcal G$, let $Z:\mathcal G\to\mathcal K$ be bounded and $C=UZ-ZW\in S_1$. Then the strong limit of $\Omega_n=U^{-n}ZW^n$ on $\operatorname{ran}P_{ac}(W)$, $n\to\infty$, exists.*

*Proof.* Let $\mathcal M$ be the set of $g\in\mathcal G$ for which there is $\kappa$ with $(\mathbf 1_E(W)g,g)\le\kappa^2m(E)$ for all Borel $E$. It is dense in $\operatorname{ran}P_{ac}(W)$ (replace $g$ by $\mathbf 1_{\{w\le k\}}(W)g$, $w$ the density of its spectral measure). Since $\|\Omega_n\|\le\|Z\|$, it is enough to show that $\Omega_ng$ converges for $g\in\mathcal M$. Let $h\in\mathcal G$. The complex measure $\mu_{g,h}(E)=(\mathbf 1_E(W)g,h)$ satisfies
$|\mu_{g,h}(E)|\le\kappa\,m(E)^{1/2}\mu_{h,h}(E)^{1/2}$. So it is absolutely continuous, and its density is at most $\kappa(d\mu_{h,h}/dm)^{1/2}$ almost everywhere (differentiate on arcs), hence in $L^2(m)$ with norm at most $\kappa\|h\|$. By Parseval's identity
$$\sum_{n\in\mathbb Z}|(W^ng,h)|^2\le\kappa^2\|h\|^2 .\tag{A.1}$$
Write $C=\sum_js_j(\cdot,\phi_j)\psi_j$ with orthonormal systems and $\sum_js_j<\infty$, and let $\epsilon(k)=\sum_js_j\bigl(\sum_{n\ge k}|(W^ng,\phi_j)|^2\bigr)^{1/2}$. By (A.1) and dominated convergence $\epsilon(k)\to0$ as $k\to\infty$.

Fix $k,l\ge0$. $\Omega_{j+1}-\Omega_j=-U^{-j-1}CW^j$, so $\Omega_k-\Omega_l$ is compact, and so is $D=\Omega_k^*(\Omega_k-\Omega_l)$. By (A.1) $W^ng\to0$ weakly, so $(DW^ng,W^ng)\to0$ and
$$(Dg,g)=\sum_{n\ge0}\bigl((D-W^{-1}DW)W^ng,W^ng\bigr).\tag{A.2}$$
From $ZW=UZ-C$ and $W^{-1}Z^*=Z^*U^{-1}-C^*$ we get $W^{-1}Z^*U^{k-l}ZW=Z^*U^{k-l}Z-Z^*U^{k-l-1}C-C^*U^{k-l}ZW$, hence for $\Omega_k^*\Omega_l=W^{-k}Z^*U^{k-l}ZW^l$
$$\Omega_k^*\Omega_l-W^{-1}\Omega_k^*\Omega_lW=W^{-k}\bigl(Z^*U^{k-l-1}C+C^*U^{k-l}ZW\bigr)W^l .$$
The first term contributes to (A.2) at most $\sum_js_j\sum_{n\ge0}|(W^{n+l}g,\phi_j)|\,|(W^{n+k}g,Z^*U^{k-l-1}\psi_j)|\le\kappa\|Z\|\epsilon(l)$, by the Cauchy–Schwarz inequality and (A.1); the second one at most $\kappa\|Z\|\epsilon(k)$. The same holds with $l$ replaced by $k$. So $|(\Omega_k^*(\Omega_k-\Omega_l)g,g)|\le\kappa\|Z\|(3\epsilon(k)+\epsilon(l))$. Exchanging $k$ and $l$ and adding,
$\|(\Omega_k-\Omega_l)g\|^2\le4\kappa\|Z\|(\epsilon(k)+\epsilon(l))\to0$. $\square$

## Appendix B. Radial limits of ratios of Poisson integrals

The form of Doob's theorem used in 6.2 (radial limits) follows from the differentiation theorem for centred arcs: for finite positive measures $\mu,\nu$ on $\mathbb T$ and $I_t(\zeta)=\{\zeta e^{is}:|s|\le t\}$ the limit $\lim_{t\to0}\mu(I_t(\zeta))/\nu(I_t(\zeta))=d\mu/d\nu(\zeta)$ exists for $\nu$-almost every $\zeta$ (Besicovitch). Indeed, let $p_\rho(t)=\frac{1-\rho^2}{1-2\rho\cos t+\rho^2}$, which is decreasing on $[0,\pi]$. Then
$P_{\rho\zeta}[\mu]=p_\rho(\pi)\mu(\mathbb T)+\int_0^\pi\mu(I_t(\zeta))(-p_\rho'(t))\,dt$, and the same formula holds for $\nu$. For fixed $\epsilon>0$ the parts with $t\ge\epsilon$, together with the first term, are at most $p_\rho(\epsilon)\mu(\mathbb T)$, which tends to $0$ as $\rho\to1$. The theorem for $m$ in place of $\mu$ shows that for $\nu$-almost every $\zeta$ there is $a>0$ with $\nu(I_t(\zeta))\ge at$ for small $t$, so
$\liminf_{\rho\to1}P_{\rho\zeta}[\nu]>0$. So only $t<\epsilon$ matters in the quotient, and there the quotient of the integrals lies between the infimum and the supremum of $\mu(I_t(\zeta))/\nu(I_t(\zeta))$, $t<\epsilon$.

## 8. Numerical sanity checks (not part of the proof; scripts in /tmp, not in the repository)

- *Finite rank.* 24 random examples, $(\dim\mathcal H_1,\dim\mathcal H_2,r)$ from $(1,1,1)$ to $(8,5,4)$, $\|X\|=0.3,\,0.9,\,0.99$. The construction of 2.4 was carried out as written: $W_1,W_2$ are unitary, items 1 and 2 hold, $\operatorname{rank}(W_1-W_2)=r$, $K=J_2^*(W_1-W_2)J_1$. With $F$ from Lemma 3.1 both identities (3.1), both inequalities of (ii) and the identity (6.1) hold at 40 random points
  $z$ in each example (errors below $10^{-8}$).
- *Polar decompositions.* 6 examples in dimension $30+30$ with rapidly decaying singular values of $K$: the relations of 2.5 hold up to $2\cdot10^{-14}$, and the $S_p$ quasinorms of $W_1-W_2$ and $K$, $p=\frac12,1,2$, are comparable when $K$ is multiplied by $10^{-2}$ and $10^{-4}$.

## 9. Literature (searched after Sections 1–7 and the appendices were written, 00:23–00:30 PT)

- *Background of the statements.* V. V. Kapustin, *On wave operators on the singular spectrum*, Zap. Nauchn. Sem. POMI 376 (2010), 48–63 (J. Math. Sci. 172 (2011), 207–214); *Averaged wave operators on singular spectrum*, Funct. Anal. Appl. 46 (2012), no. 2; R. V. Bessonov, arXiv:1106.5203; R. Bessonov, V. Kapustin, arXiv:1504.03820. The last paper states the conjecture that the averages in Corollary 5 tend to $0$ whenever $U_1,U_2$ are
  singular and $\operatorname{rank}K<\infty$; it is known for rank at most $2$, and the paper calls it open for rank $\ge3$. These papers reduce the question to $U_1=U_2$ on $L^2(\mu)$; a representation $X=c\,J_2^*J_1$ or a criterion as in Theorem 2 was not found in them. (Read for this purpose: the papers of 2012 and 2015, and arXiv:1106.5203 up to the proof of its Theorem 1. The paper of 2010 was not accessible.)
- *Corollary 4 (b) is known in special cases.* For $r=1$ it is part 4) of the main theorem of V. V. Kapustin, *Boundary values of Cauchy type integrals*, St. Petersburg Math. J. 16 (2005), 691–702 (read; the theorem is stated for multiplication by $\zeta$ on two spaces $L^2(\mu)$, $L^2(\nu)$, and the general case $r=1$ reduces to it by restriction to the reducing subspaces generated by $\operatorname{ran}A$ and $\operatorname{ran}B$). For $U_1=U_2$ = multiplication by $\zeta$ on $L^2(\mu)$, $\mu$ singular, and any finite rank it is Theorem 6.1 of the paper of 2010, as quoted in the paper of 2012: if $K=\sum(\cdot,\bar u_k)v_k$, then $\sum u_kv_k=0$ $\mu$-almost everywhere.
- *Methods.* The Gram operator of 2.1 and the extension of isometric operators to unitary ones are the standard tools of the theory of unitary couplings (Adamyan–Arov) and of the abstract interpolation problem of V. Katsnelson, A. Kheifets, P. Yuditskii (arXiv:0706.1896, Section 3). In fact (2.2) with $L=U_2^*BA^*$ reads
  $\|g\|^2-\|Wg\|^2=\frac12\|A^*\pi_1g-B^*U_2\pi_2g\|^2-\frac12\|A^*\pi_1g+B^*U_2\pi_2g\|^2$, and this is the "fundamental identity" of that problem for the operator $W$. So Theorem 2 is close to a special case of their theorem that the problem is solvable; for finite spectra it is a boundary Nevanlinna–Pick problem. The formulas (3.1) belong to matrix-valued Aleksandrov–Clark theory (for example C. Liaw, R. T. W. Martin, S. Treil,
  arXiv:2005.02897; D. Frymark, C. Liaw, arXiv:1904.09833, Section 7). For $r=1$ condition (ii) is a criterion for a two-weight inequality for the Cauchy transform; F. Nazarov and A. Volberg (J. Anal. Math. 87 (2002), 385–414; only the abstract and descriptions in later papers were seen) relate this problem to embeddings of model spaces.
- *Verdict.* I found no statement of Theorems 1, 2, 3 or of Corollary 5. As far as I can tell they are new as statements; the method is standard for specialists in interpolation problems, and Theorem 2 should be credited accordingly. Corollary 4 (b) should be credited to Kapustin for $r=1$ and for multiplicity one. The bound (a) is an exercise (6.1).
- *Searches.* arXiv: averaged wave operators [2], almost intertwining [2], wave operators and singular spectrum [2], unitary operators with commutator of finite rank [3], rank one perturbations with Cauchy transform [3], finite rank perturbations with Clark measures [1], abstract interpolation problem [5], two-weight with Cauchy transform [4], and four queries without hits; six web searches.

## 10. Disclosures and points to check

*Files.* Of this target only `blind_statements_A.md` was opened. The sheet N013, the constructor, audit and code files of this target, and the earlier target and paper on almost intertwining operators were not opened, listed or searched. No git command was used in this task. None of the search results came from a copy of this repository.

*Where an auditor should look first.* (1) The extension lemma 2.3 and the estimate $\dim(V-I)\mathcal L_2\le r$ in 2.4: this is where the exact rank in item 3 comes from. (2) 2.7: $W_1-W$ is of trace class, and $W$ is similar to a singular unitary operator. (3) The normalization (4.1) and the sign conventions in Lemma 3.1 ($F(0)=F_0$, and $F_0^*$ in the formula for $W_2$). (4) Appendix A, if Pearson's theorem is not taken from the literature.

Finished 00:30 PT, Tuesday 22 December 2026.
