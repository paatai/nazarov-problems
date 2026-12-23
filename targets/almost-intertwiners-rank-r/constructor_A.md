Curated by Paata Ivanisvili

# N013: a description of the operators that almost intertwine two unitary operators, for commutators of every rank

Problem: N013 (Nazarov--Volberg 2002, §7, item 1: "what can be said about $Z$ if it almost intertwines two singular unitary operators?"), item (c) of the list "Open" on the sheet: a description of the operators $Z$ with $\operatorname{rank}(ZU_1-U_2Z)\ge2$; lead L5 of the literature sweep. Role: constructor A, eighteenth pass. Started 23:46 PT, 21 December 2026; report complete 00:05 PT, 22 December 2026.

**Status: PROVED (constructor's claim; not yet audited).** Three results.

1. *Structure (compact commutators, all Schatten classes, every rank).* A bounded operator $X$ for which $K=XU_1-U_2X$ is compact is, up to a scalar factor, the **overlap $J_2^*J_1$ of two reducing subspaces of two unitary operators $W_1,W_2$ on one space that differ by an operator of the same class as $K$**: $J_iU_i=W_iJ_i$, $\operatorname{rank}(W_1-W_2)=\operatorname{rank}K$, $W_1-W_2\in S_p\Leftrightarrow K\in S_p$. If $U_1,U_2$ are singular and $K$ is of trace class, $W_1,W_2$ are singular. So the theory of almost intertwiners is the theory of pairs $(W_1,W_2)$ with $Z=I$.
2. *Exact criterion for finite rank $r$ (the two-matrix-weight problem of lead L5).* Given $A,B:\mathbb C^r\to\mathcal H_i$, there is $X$ with $\|X\|\le1$ and $XU_1-U_2X=BA^*$ if and only if there is an analytic $r\times r$ matrix function $F$ on the disc with $\operatorname{Re}F\ge P[M_A]$ and $4\operatorname{Re}F^{-1}\ge P[M_B]$, where $M_A,M_B$ are the matrix spectral measures of $A$, $B$ and $P$ is the Poisson integral. The constants are exact.
3. *Canonical form for finite rank:* $X=Y+c\,T_2^*T_1$ with an exact intertwiner $Y$ and exact intertwining contractions $T_i$ into an explicit pair of unitary operators built from $F$ (a Clark pair).

Necessary conditions follow: a matrix Poisson $A_2$ condition and the bound $m_1+m_2\le r$ for the multiplicities on the singular part.

*Not claimed:* a real-variable (testing) criterion for $r\ge2$; anything on the open items (a), (b) of the sheet.

## 1. Claims (self-contained)

**Notation.** $\mathcal H_1,\mathcal H_2$ complex Hilbert spaces, $U_1,U_2$ unitary, $X:\mathcal H_1\to\mathcal H_2$ bounded, $K=XU_1-U_2X$; $S_p$ Schatten classes, $S_\infty$ = compact operators. $P_z[M]=\int_{\mathbb T}\frac{1-|z|^2}{|\zeta-z|^2}dM(\zeta)$ for a matrix measure $M\ge0$ on $\mathbb T$. $M_A(E)=A^*\mathbf 1_E(U_1)A$, $M_B(E)=B^*\mathbf 1_E(U_2)B$ for $A:\mathbb C^r\to\mathcal H_1$, $B:\mathbb C^r\to\mathcal H_2$. $\operatorname{Re}F=\frac12(F+F^*)$. Singular = with spectral measures singular to the arc length $m$. Every $K$ of rank $r$ is $BA^*$ with injective $A,B$.

> **Theorem 1.** Let $K=XU_1-U_2X$ be compact and $c>\|X\|$. There are a Hilbert space $\mathcal G$, unitary $W_1,W_2$ on $\mathcal G$ and isometries $J_i:\mathcal H_i\to\mathcal G$ with
> (1) $J_iU_i=W_iJ_i$, $i=1,2$; (2) $X=c\,J_2^*J_1$; (3) $\operatorname{rank}(W_1-W_2)=\operatorname{rank}K$, $W_1-W_2$ is compact, and $W_1-W_2\in S_p\Leftrightarrow K\in S_p$ for all $p\in(0,\infty)$; (4) if $K\in S_1$ and $U_1,U_2$ are singular, $W_1,W_2$ are singular. Conversely (1), (2) imply $K=c\,J_2^*(W_1-W_2)J_1$.

> **Theorem 2.** Let $A:\mathbb C^r\to\mathcal H_1$, $B:\mathbb C^r\to\mathcal H_2$ be injective. Equivalent: (i) there is $X$ with $\|X\|\le1$, $XU_1-U_2X=BA^*$; (ii) there is an analytic $F:\mathbb D\to M_r(\mathbb C)$ with invertible values, $\operatorname{Re}F(z)\ge P_z[M_A]$ and $4\operatorname{Re}(F(z)^{-1})\ge P_z[M_B]$ for all $z\in\mathbb D$.

> **Theorem 3.** (a) Let $F:\mathbb D\to M_r(\mathbb C)$ be analytic, $\operatorname{Re}F\ge0$, $\operatorname{Re}F(0)>0$, $\operatorname{Re}F(z)=P_z[\Sigma]$. On $L^2(\Sigma)$ let $W_1^Ff(\zeta)=\zeta f(\zeta)$, $\mathfrak ae=e$ (constant function), $W_2^F=W_1^F(I-2\mathfrak a(F(0)^*)^{-1}\mathfrak a^*)$. Then $W_2^F$ is unitary and $\operatorname{rank}(W_1^F-W_2^F)=r$.
> (b) If $\operatorname{rank}(XU_1-U_2X)=r<\infty$, there are $F$ as in (a), contractions $T_i:\mathcal H_i\to L^2(\Sigma)$ with $T_iU_i=W_i^FT_i$, an operator $Y$ with $YU_1=U_2Y$ and a constant $c$ with $X=Y+c\,T_2^*T_1$. If $U_1,U_2$ are singular, $\Sigma\perp m$. Conversely all $X=Y+cT_2^*T_1$ of this form have $\operatorname{rank}(XU_1-U_2X)\le r$.

> **Corollary 4.** Let $XU_1-U_2X=BA^*$, $A,B$ injective. (a) $\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\|\le2\|X\|$, $z\in\mathbb D$. (b) With $\tau=\operatorname{tr}(M_A+M_B)$, $M_A=\dot M_A\tau$, $M_B=\dot M_B\tau$: $\dot M_A\dot M_B=0$ and $\operatorname{rank}\dot M_A+\operatorname{rank}\dot M_B\le r$ almost everywhere with respect to the singular part of $\tau$.

> **Corollary 5.** If for some singular $U_1,U_2$ and some $X$ with $\operatorname{rank}(XU_1-U_2X)=r$ the averages $\frac1N\sum_{n\le N}(U_2^nXU_1^{-n}-U_2^{-n}XU_1^n)$ do not tend weakly to $0$, then there are singular $W_1,W_2$ on one space with $\operatorname{rank}(W_1-W_2)=r$ for which $\frac1N\sum_{n\le N}(W_2^nW_1^{-n}-W_2^{-n}W_1^n)$ do not tend weakly to $0$.

With the verified rank-three example of `targets/singular-almost-intertwiners/` Corollary 5 gives: *Kapustin's conjecture is false already for $X=I$, that is, for pairs of singular unitary operators that differ by an operator of rank three* (and of every rank $r\ge3$).

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| C1 | Theorem 1 | [proved], §3; item (4) uses Pearson's theorem |
| C2 | Lemma 1 (perturbation formula) and Theorem 3 (a) | [proved], §4; known in substance (Clark, Aleksandrov; matrix version Liaw--Treil) |
| C3 | Theorem 2 | [proved], §5 |
| C4 | Theorem 3 (b) | [proved], §6 |
| C5 | Corollary 4 | [proved], §7; for perturbation pairs known (Liaw--Treil, self-adjoint case) |
| C6 | Corollary 5; failure of Kapustin's conjecture for $X=I$, rank $\ge3$ | [proved] (the last statement given the verified Theorem 1 of the other target) |
| C7 | Numerical check of all identities and of both inequalities in Theorem 2 for random finite matrices (`code_A/overlap_check.py`) | [numerical] |

**The idea.** Let $\|X\|<1$. On $\mathcal H_1\oplus\mathcal H_2$ take the inner product with the Gram operator $\begin{pmatrix}I&X^*\\X&I\end{pmatrix}$ (the coupling space of Adamyan and Arov). Then $X=J_2^*J_1$ for the two natural embeddings. If $XU_1=U_2X$, then $U_1\oplus U_2$ is unitary for the new inner product. In general it is not, but its defect is $2\operatorname{Re}(A^*h_1,B^*U_2h_2)$, a difference of two squares of $r$-dimensional forms $u$ and $w$. So $(h,u(h))\mapsto((U_1\oplus U_2)h,w(h))$ is isometric; extend it to a unitary "colligation" on $\mathcal G\oplus\mathbb C^r$ and close the loop in two ways, output $=$ input and output $=-$input. This gives two unitary operators $W_1,W_2$ on $\mathcal G$ that differ by an operator of rank $r$; and since $w=u$ on $\mathcal H_1$, $w=-u$ on $\mathcal H_2$, $W_1$ extends $U_1$ and $W_2$ extends $U_2$. The function $F$ of Theorem 2 is the resolvent function of the pair.

## 3. Proof of Theorem 1

**Converse.** If (1), (2) hold, then $XU_1-U_2X=c(J_2^*J_1U_1-U_2J_2^*J_1)=c(J_2^*W_1J_1-J_2^*W_2J_1)$, because $U_2J_2^*=J_2^*W_2$ (take adjoints in $J_2U_2^*=W_2^*J_2$, which follows from $J_2U_2=W_2J_2$ and unitarity).

**Step 0 (normalization, factorization).** Replacing $X$ by $X/c$ we may assume $c=1$, $\|X\|<1$. Let $K=V_0|K|$ be the polar decomposition, $\mathcal K=\overline{\operatorname{ran}}\,|K|$, $A=|K|^{1/2}|_{\mathcal K}:\mathcal K\to\mathcal H_1$, $B=V_0|K|^{1/2}|_{\mathcal K}:\mathcal K\to\mathcal H_2$. Then $K=BA^*$, $\dim\mathcal K=\operatorname{rank}K$, $A,B$ are compact, and $A,B\in S_{2p}$ if $K\in S_p$. (In the case of finite rank $r$ we shall also use a given factorization $K=BA^*$ with injective $A,B:\mathbb C^r\to\mathcal H_i$; the following steps are valid for it, with $\mathcal K=\mathbb C^r$.)

**Step 1 (coupling space).** Let $\mathcal G$ be the vector space $\mathcal H_1\oplus\mathcal H_2$ with
$$\langle h,g\rangle=(h_1,g_1)+(h_2,g_2)+(Xh_1,g_2)+(h_2,Xg_1).$$
Since $2|(Xh_1,h_2)|\le\|X\|(\|h_1\|^2+\|h_2\|^2)$, this is an inner product whose norm is equivalent to the norm of $\mathcal H_1\oplus\mathcal H_2$. So $\mathcal G$ is a Hilbert space. From now on adjoints of operators from or into $\mathcal G$ refer to $\langle\cdot,\cdot\rangle$. $J_1h_1=(h_1,0)$ and $J_2h_2=(0,h_2)$ are isometries, and $\langle J_1h_1,J_2h_2\rangle=(Xh_1,h_2)$, i.e. $J_2^*J_1=X$.

Let $V(h_1,h_2)=(U_1h_1,U_2h_2)$; this is a bounded invertible operator on $\mathcal G$. Define $u,w:\mathcal G\to\mathcal K$ by
$$u(h)=\tfrac1{\sqrt2}(A^*h_1+B^*U_2h_2),\qquad w(h)=\tfrac1{\sqrt2}(A^*h_1-B^*U_2h_2).$$
They are compact, and in $S_{2p}$ if $K\in S_p$. We have
$$\langle Vh,Vh\rangle-\langle h,h\rangle=2\operatorname{Re}\bigl[(XU_1h_1,U_2h_2)-(U_2Xh_1,U_2h_2)\bigr]=2\operatorname{Re}(BA^*h_1,U_2h_2)=2\operatorname{Re}(A^*h_1,B^*U_2h_2)=\|u(h)\|^2-\|w(h)\|^2,$$
$$\|Vh\|^2+\|w(h)\|^2=\|h\|^2+\|u(h)\|^2\qquad(h\in\mathcal G).\tag{3.1}$$

**Step 2 (unitary colligation).** Let $\mathcal D=\{(h,u(h))\}$ and $\mathcal R=\{(Vh,w(h))\}=\{(g,\tilde wg)\}$, $\tilde w=wV^{-1}$, closed subspaces of $\mathcal G\oplus\mathcal K$. By (3.1) $\mathcal V:(h,u(h))\mapsto(Vh,w(h))$ is a unitary map of $\mathcal D$ onto $\mathcal R$. We have $\mathcal D^\perp=\{(-u^*k,k):k\in\mathcal K\}$, $\mathcal R^\perp=\{(-\tilde w^*k,k)\}$, and
$$R_uk=(-u^*,I)(I+uu^*)^{-1/2}k,\qquad R_{\tilde w}k=(-\tilde w^*,I)(I+\tilde w\tilde w^*)^{-1/2}k$$
are unitary maps of $\mathcal K$ onto $\mathcal D^\perp$ and $\mathcal R^\perp$. For $\omega\in\mathbb T$ let $\tilde{\mathcal V}=\mathcal V\oplus\omega R_{\tilde w}R_u^{-1}$, a unitary operator on $\mathcal G\oplus\mathcal K$, and write
$$\tilde{\mathcal V}=\begin{pmatrix}\mathcal A_0&\mathcal B_0\\\mathcal C_0&\mathcal D_0\end{pmatrix}.$$
*Claim: $I-\mathcal D_0$ and $I+\mathcal D_0$ are invertible for all but countably many $\omega$.* Let $k\in\mathcal K$. The projection of $(0,k)$ onto $\mathcal D$ is $(h,u(h))$ with $h=(I+u^*u)^{-1}u^*k$, and $R_u^*(0,k)=(I+uu^*)^{-1/2}k$. Hence
$$\mathcal D_0=\mathcal D_{00}+\omega E,\qquad\mathcal D_{00}=w(I+u^*u)^{-1}u^*,\qquad E=(I+\tilde w\tilde w^*)^{-1/2}(I+uu^*)^{-1/2}.$$
$\mathcal D_{00}$ and $E-I$ are compact, $E$ is invertible. $I-\mathcal D_0=\bigl[(I-\mathcal D_{00})E^{-1}-\omega\bigr]E$ is invertible unless $\omega\in\sigma((I-\mathcal D_{00})E^{-1})$, and this spectrum is countable, since the operator is the identity plus a compact operator. In the same way $I+\mathcal D_0=[(I+\mathcal D_{00})E^{-1}+\omega]E$ is invertible unless $-\omega\in\sigma((I+\mathcal D_{00})E^{-1})$. Fix $\omega$ such that both are invertible.

**Step 3 (closing the loop).** Put
$$W_1=\mathcal A_0+\mathcal B_0(I-\mathcal D_0)^{-1}\mathcal C_0,\qquad W_2=\mathcal A_0-\mathcal B_0(I+\mathcal D_0)^{-1}\mathcal C_0 .$$
For $g\in\mathcal G$ let $k_1(g)=(I-\mathcal D_0)^{-1}\mathcal C_0g$ and $k_2(g)=-(I+\mathcal D_0)^{-1}\mathcal C_0g$. These are the unique vectors in $\mathcal K$ with
$$\tilde{\mathcal V}(g,k_1(g))=(W_1g,k_1(g)),\qquad\tilde{\mathcal V}(g,k_2(g))=(W_2g,-k_2(g)).\tag{3.2}$$
Hence $\|W_ig\|=\|g\|$. $W_1$ is onto: for $g'\in\mathcal G$ let $k=(I-\mathcal D_0^*)^{-1}\mathcal B_0^*g'$; then $\tilde{\mathcal V}^*(g',k)=(g,k)$ for some $g$, so $\tilde{\mathcal V}(g,k)=(g',k)$, $k=k_1(g)$ and $W_1g=g'$. For $W_2$ take $k=-(I+\mathcal D_0^*)^{-1}\mathcal B_0^*g'$; then $\tilde{\mathcal V}^*(g',k)=(g,-k)$, so $\tilde{\mathcal V}(g,-k)=(g',k)$ and $W_2g=g'$. So $W_1,W_2$ are unitary.

For $h=J_1h_1$ we have $w(h)=u(h)$, so $\tilde{\mathcal V}(h,u(h))=(Vh,u(h))$ and by uniqueness $W_1h=Vh=J_1U_1h_1$, $k_1(h)=u(h)$. For $h=J_2h_2$, $w(h)=-u(h)$, so $W_2h=Vh=J_2U_2h_2$ and $k_2(h)=u(h)$. This is (1); (2) was shown in Step 1.

**Step 4 (rank and Schatten classes).** From $k_2=-(I+\mathcal D_0)^{-1}(I-\mathcal D_0)k_1$ we get $k_1-k_2=2(I+\mathcal D_0)^{-1}k_1$. Hence
$$W_1-W_2=\mathcal B_0(k_1-k_2)=\mathfrak b\,\mathfrak a^*,\qquad\mathfrak a^*=\sqrt2\,(I-\mathcal D_0)^{-1}\mathcal C_0,\qquad\mathfrak b=\sqrt2\,\mathcal B_0(I+\mathcal D_0)^{-1},\tag{3.3}$$
where $\mathfrak a,\mathfrak b:\mathcal K\to\mathcal G$. Moreover $\mathfrak a^*J_1h_1=\sqrt2\,k_1(J_1h_1)=\sqrt2\,u(J_1h_1)=A^*h_1$, so $J_1^*\mathfrak a=A$. From $BA^*=K=J_2^*(W_1-W_2)J_1=J_2^*\mathfrak b\,A^*$ and the density of $\operatorname{ran}A^*$ in $\mathcal K$ we get $J_2^*\mathfrak b=B$. So
$$J_1^*\mathfrak a=A,\qquad J_2^*\mathfrak b=B.\tag{3.4}$$
$\operatorname{rank}(W_1-W_2)\le\dim\mathcal K=\operatorname{rank}K$, and $\ge$ by the converse part. From $\mathcal C_0h+\mathcal D_0u(h)=w(h)$, $\mathcal C_0=w-\mathcal D_0u$; from $\tilde{\mathcal V}^*(Vh,w(h))=(h,u(h))$, $\mathcal B_0^*=(u-\mathcal D_0^*w)V^{-1}$. So $\mathcal B_0,\mathcal C_0$ are compact, and in $S_{2p}$ if $K\in S_p$; then $W_1-W_2\in S_p$ by (3.3) and Hölder's inequality. If $W_1-W_2\in S_p$, then $K=J_2^*(W_1-W_2)J_1\in S_p$. This is (3).

**Step 5 (singular operators).** Let $K\in S_1$ and $U_1,U_2$ be singular. $W_1-V=\mathcal B_0(k_1-u)$ because $Vh=\mathcal A_0h+\mathcal B_0u(h)$; and $k_1$, $u$, $\mathcal B_0$ belong to $S_2$; so $W_1-V\in S_1$. Let $Z:\mathcal G\to\mathcal H_1\oplus\mathcal H_2$ be the identity map (bounded and invertible, not unitary) and $U=U_1\oplus U_2$, a singular unitary operator. $UZ-ZW_1=Z(V-W_1)\in S_1$. By Pearson's theorem $\Omega=\text{s-}\lim U^{-n}ZW_1^nP_{ac}(W_1)$ exists. $U\Omega=\Omega W_1$, so for $f$ in the absolutely continuous subspace of $W_1$ the spectral measure of $\Omega f$ is absolutely continuous; since $U$ is singular, $\Omega f=0$. But $\|U^{-n}ZW_1^nf\|\ge\|Z^{-1}\|^{-1}\|f\|$. Hence $P_{ac}(W_1)=0$. The same for $W_2$. ∎

## 4. A formula for pairs of unitary operators

**Lemma 1.** Let $W_1$ be unitary on $\mathcal G$, $\mathfrak a:\mathbb C^r\to\mathcal G$ injective, $N=\mathfrak a^*\mathfrak a$, $N_0=N_0^*\in M_r$, $F_0=N+iN_0$, and
$$F(z)=iN_0+\mathfrak a^*(W_1+z)(W_1-z)^{-1}\mathfrak a,\quad z\in\mathbb D;\qquad\Gamma=2(F_0^*)^{-1},\quad\mathfrak b=W_1\mathfrak a\Gamma,\quad W_2=W_1-\mathfrak b\mathfrak a^* .$$
Then $F(0)=F_0$, $\operatorname{Re}F(z)=P_z[\mathfrak a^*E_{W_1}\mathfrak a]$, $F(z)$ is invertible, $W_2$ is unitary, and
$$\mathfrak b^*(W_2+z)(W_2-z)^{-1}\mathfrak b=4F(z)^{-1}-2F_0^{-1}+2(F_0^*)^{-1},\qquad P_z[\mathfrak b^*E_{W_2}\mathfrak b]=4\operatorname{Re}F(z)^{-1} .\tag{4.1}$$
Conversely, let $W_1,W_2$ be unitary and $W_1-W_2=\mathfrak b\mathfrak a^*$ with injective $\mathfrak a,\mathfrak b:\mathbb C^r\to\mathcal G$. Then there is $N_0=N_0^*$ such that $\mathfrak b=2W_1\mathfrak a(F_0^*)^{-1}$, $F_0=\mathfrak a^*\mathfrak a+iN_0$.

*Proof.* $\operatorname{Re}\frac{\zeta+z}{\zeta-z}=\frac{1-|z|^2}{|\zeta-z|^2}$ gives the formula for $\operatorname{Re}F$; so $\operatorname{Re}F(z)\ge\frac{1-|z|}{1+|z|}N>0$ and $F(z)$ is invertible. $\Gamma^{-1}+\Gamma^{*-1}=\frac12(F_0^*+F_0)=N$; multiplying by $\Gamma^*$ and $\Gamma$, or by $\Gamma$ and $\Gamma^*$, we get $\Gamma+\Gamma^*=\Gamma^*N\Gamma=\Gamma N\Gamma^*$. Hence $I-\mathfrak a\Gamma\mathfrak a^*$ is unitary, and so is $W_2=W_1(I-\mathfrak a\Gamma\mathfrak a^*)$. Let $R=(W_1-z)^{-1}$. Then $(W_1+z)R=I+2zR$, so $\mathfrak a^*R\mathfrak a=\frac{F(z)-F_0}{2z}$ (for $z=0$ the following formulas are obvious or hold by continuity). As $RW_1=I+zR$,
$$\mathfrak a^*R\mathfrak b=\bigl(N+\tfrac12(F-F_0)\bigr)\Gamma=\tfrac12(F+F_0^*)\Gamma=F(F_0^*)^{-1}+I .$$
From $W_2-z=W_1-z-\mathfrak b\mathfrak a^*$: $(W_2-z)^{-1}\mathfrak b=R\mathfrak b(I-\mathfrak a^*R\mathfrak b)^{-1}=-R\mathfrak b\,F_0^*F^{-1}$. Next, $\mathfrak b^*R\mathfrak b=\Gamma^*\mathfrak a^*W_1^*RW_1\mathfrak a\Gamma=\Gamma^*\mathfrak a^*R\mathfrak a\Gamma=4F_0^{-1}\frac{F-F_0}{2z}(F_0^*)^{-1}$. Therefore
$$2z\,\mathfrak b^*(W_2-z)^{-1}\mathfrak b=-4F_0^{-1}(F-F_0)F^{-1}=4F^{-1}-4F_0^{-1},$$
and $\mathfrak b^*\mathfrak b=\Gamma^*N\Gamma=\Gamma+\Gamma^*=2(F_0^*)^{-1}+2F_0^{-1}$. The sum is the first formula of (4.1). Since $-2F_0^{-1}+2(F_0^*)^{-1}$ is skew-adjoint, taking real parts gives the second one.

*Converse.* $I-W_1^*W_2=\mathfrak c\mathfrak a^*$ with $\mathfrak c=W_1^*\mathfrak b$, and $I-\mathfrak c\mathfrak a^*$ is unitary; so $\mathfrak c\mathfrak a^*+\mathfrak a\mathfrak c^*=\mathfrak a\mathfrak c^*\mathfrak c\mathfrak a^*$ and $\mathfrak c\mathfrak a^*=\mathfrak a(\mathfrak c^*\mathfrak c\mathfrak a^*-\mathfrak c^*)$. As $\mathfrak a^*$ is onto $\mathbb C^r$, $\operatorname{ran}\mathfrak c\subset\operatorname{ran}\mathfrak a$, $\mathfrak c=\mathfrak a\Gamma$ with $\Gamma\in M_r$, invertible since $\mathfrak c$ is injective. The same identity gives $\mathfrak a(\Gamma+\Gamma^*-\Gamma^*N\Gamma)\mathfrak a^*=0$, so $\Gamma+\Gamma^*=\Gamma^*N\Gamma$ and $\Gamma^{-1}+\Gamma^{*-1}=N$. Put $F_0=2\Gamma^{*-1}$. Then $\operatorname{Re}F_0=N$, and $\Gamma=2(F_0^*)^{-1}$. ∎

*Theorem 3 (a)* is the special case $\mathcal G=L^2(\Sigma)$, $W_1=W_1^F$: here $\mathfrak a^*E_{W_1}\mathfrak a=\Sigma$, $\mathfrak a^*\mathfrak a=\Sigma(\mathbb T)=\operatorname{Re}F(0)>0$, so $\mathfrak a$ is injective, and with $N_0=\operatorname{Im}F(0)$ the function of Lemma 1 is the given $F$ (Herglotz). $W_1^F-W_2^F=\mathfrak b\mathfrak a^*$ has rank $r$, since $\mathfrak a$ and $\mathfrak b=W_1\mathfrak a\Gamma$ are injective.

## 5. Proof of Theorem 2

**(ii)⟹(i).** Let $F$ be as in (ii). $\operatorname{Re}F\ge P[M_A]\ge0$ and $\operatorname{Re}F(0)\ge M_A(\mathbb T)=A^*A>0$. Let $\operatorname{Re}F(z)=P_z[\Sigma]$ and use the notation of Theorem 3 (a) and Lemma 1, $W_i=W_i^F$, $\mathcal G=L^2(\Sigma)$. From $P_z[\Sigma]\ge P_z[M_A]$ for all $z\in\mathbb D$, $\Sigma\ge M_A$ (let $|z|\to1$ in the weak sense). By (4.1) $P_z[\Sigma_2]=4\operatorname{Re}F(z)^{-1}\ge P_z[M_B]$ for $\Sigma_2=\mathfrak b^*E_{W_2}\mathfrak b$, so $\Sigma_2\ge M_B$.

For trigonometric polynomials $p=\sum\zeta^ne_n$ put $L_1p=\sum U_1^nAe_n$. $\|L_1p\|^2=\int(dM_Ap,p)\le\int(d\Sigma p,p)=\|p\|^2$. The trigonometric polynomials are dense in $L^2(\Sigma)$; so $L_1$ extends to a contraction $L_1:\mathcal G\to\mathcal H_1$ with $L_1W_1=U_1L_1$, $L_1\mathfrak a=A$. On the span of the vectors $W_2^n\mathfrak be$ put $L_2\sum W_2^n\mathfrak be_n=\sum U_2^nBe_n$; again $\|\sum U_2^nBe_n\|^2=\int(dM_Bp,p)\le\int(d\Sigma_2p,p)=\|\sum W_2^n\mathfrak be_n\|^2$. Extend $L_2$ by continuity and by zero on the orthogonal complement (which reduces $W_2$): $L_2:\mathcal G\to\mathcal H_2$ is a contraction, $L_2W_2=U_2L_2$, $L_2\mathfrak b=B$.

Let $X=L_2L_1^*$. Then $\|X\|\le1$, and since $L_1^*U_1=W_1L_1^*$,
$$XU_1-U_2X=L_2W_1L_1^*-L_2W_2L_1^*=L_2\mathfrak b\,\mathfrak a^*L_1^*=(L_2\mathfrak b)(L_1\mathfrak a)^*=BA^* .$$

**(i)⟹(ii), case $\|X\|<1$.** Apply Theorem 1 with $c=1$ and with the given factorization $K=BA^*$. By (3.3), (3.4) $W_1-W_2=\mathfrak b\mathfrak a^*$, $J_1^*\mathfrak a=A$, $J_2^*\mathfrak b=B$; so $\mathfrak a,\mathfrak b$ are injective. Let $F_0$, $F$ be as in the converse part of Lemma 1. $J_1$ intertwines $U_1$ and $W_1$, so $J_1E_{U_1}=E_{W_1}J_1$, and
$$M_A=A^*E_{U_1}A=\mathfrak a^*J_1E_{U_1}J_1^*\mathfrak a=\mathfrak a^*E_{W_1}J_1J_1^*\mathfrak a\le\mathfrak a^*E_{W_1}\mathfrak a,$$
because $J_1J_1^*$ is an orthogonal projection that commutes with $E_{W_1}$. Similarly $M_B\le\mathfrak b^*E_{W_2}\mathfrak b$. By Lemma 1, $\operatorname{Re}F=P[\mathfrak a^*E_{W_1}\mathfrak a]\ge P[M_A]$ and $4\operatorname{Re}F^{-1}=P[\mathfrak b^*E_{W_2}\mathfrak b]\ge P[M_B]$.

**Case $\|X\|=1$.** For $0<t<1$ apply the previous case to $tX$, whose commutator is $(tB)A^*$. We get $F_t$ with $\operatorname{Re}F_t\ge P[M_A]$ and $4\operatorname{Re}F_t^{-1}\ge t^2P[M_B]$. If $\operatorname{Re}G\ge g_0I>0$ then $\|G^{-1}\|\le1/g_0$. Since $\operatorname{Re}F_t(0)\ge A^*A$ and $4\operatorname{Re}F_t(0)^{-1}\ge t^2B^*B$, the matrices $F_t(0)^{\pm1}$ are bounded for $\frac12\le t<1$. The functions $F_t$ and $F_t^{-1}$ have nonnegative real parts and are bounded at $0$; so they form normal families. Along a sequence $t\to1$, $F_t\to F$ and $F_t^{-1}\to G$ locally uniformly, $FG=I$, and $F$ satisfies (ii). ∎

**Remark (two matrix weights).** Let $M,N$ be finite $r\times r$ matrix measures on $\mathbb T$ with $M(\mathbb T)>0$, $N(\mathbb T)>0$. Take $\mathcal H_1=L^2(M)$, $\mathcal H_2=L^2(N)$, $U_i$ = multiplication by $\zeta$, and $A,B$ = embedding of the constants. The equation $XU_1-U_2X=BA^*$ reads $X(\zeta f)(w)-w(Xf)(w)=\int dM\,f$; formally $Xf(w)=\int\frac{dM(\zeta)f(\zeta)}{\zeta-w}$, the Cauchy transform from $L^2(M)$ to $L^2(N)$. By Theorem 2 such an $X$ with $\|X\|\le1$ exists iff there is $F$ with $\operatorname{Re}F\ge P[M]$, $4\operatorname{Re}F^{-1}\ge P[N]$. For $r=1$ this is a complex-analytic companion of the real-variable two-weight theorem of Lacey, Sawyer, Shen, Uriarte-Tuero and Hytönen; for $r\ge2$ no real-variable theorem is known.

## 6. Proof of Theorem 3 (b)

Let $\operatorname{rank}K=r$, $K=BA^*$, $c>\|X\|$. Apply Theorem 1 to $X/c$ and $K/c=(B/c)A^*$. We get $\mathcal G,W_i,J_i,\mathfrak a,\mathfrak b$ with $W_1-W_2=\mathfrak b\mathfrak a^*$, and by Lemma 1 $\mathfrak b=W_1\mathfrak a\Gamma$. Let $\mathcal G_0$ be the closed span of $W_1^n\mathfrak a\mathbb C^r$, $n\in\mathbb Z$; it reduces $W_1$ and contains $\operatorname{ran}\mathfrak a$ and $\operatorname{ran}\mathfrak b$. If $g\perp\mathcal G_0$, then $\mathfrak a^*g=0$, $\mathfrak b^*g=0$, so $W_2g=W_1g$ and $W_2^*g=W_1^*g$. Hence $\mathcal G_0$ reduces $W_2$ too, and $W_1=W_2$ on $\mathcal G_0^\perp$. Let $P_0$ be the projection onto $\mathcal G_0$, $T_i=P_0J_i$, $Y=c\,J_2^*(I-P_0)J_1$. $T_iU_i=P_0W_iJ_i=W_iT_i$. $X=cJ_2^*J_1=Y+c\,T_2^*T_1$, and
$$YU_1=cJ_2^*(I-P_0)W_1J_1=cJ_2^*W_1(I-P_0)J_1=cJ_2^*W_2(I-P_0)J_1=U_2Y .$$
With $\Sigma=\mathfrak a^*E_{W_1}\mathfrak a$ the map $\sum W_1^n\mathfrak ae_n\mapsto\sum\zeta^ne_n$ extends to a unitary map of $\mathcal G_0$ onto $L^2(\Sigma)$ that carries $W_1|_{\mathcal G_0}$ to $W_1^F$, $\mathfrak a$ to the embedding of the constants, and $W_2|_{\mathcal G_0}=W_1(I-\mathfrak a\Gamma\mathfrak a^*)$ to $W_2^F$, where $F$ is the function of Lemma 1. If $U_1,U_2$ are singular, $W_1$ is singular (Theorem 1 (4)), so $\Sigma\perp m$. *Conversely*, $XU_1-U_2X=c(T_2^*T_1U_1-U_2T_2^*T_1)=c\,T_2^*(W_1^F-W_2^F)T_1$ has rank $\le r$. ∎

*Remark (Clark operators).* If $\Phi=(F-I)(F+I)^{-1}$, then $\Phi$ is a contractive analytic function, $F=(I+\Phi)(I-\Phi)^{-1}$, and $\Sigma$ and $\frac14\mathfrak b^*E_{W_2}\mathfrak b$ are the matrix Aleksandrov--Clark measures of $\Phi$ at the points $1$ and $-1$. If $\Sigma\perp m$, $\Phi$ is inner, and $W_1^F,W_2^F$ are the corresponding Clark unitary operators on the model space of $\Phi$. So (b) says: *up to exact intertwiners, every almost intertwiner of rank $r$ of singular unitary operators is $T_2^*T_1$, where $T_1,T_2$ map $\mathcal H_1,\mathcal H_2$ to one model space $K_\Phi$, $\Phi$ an $r\times r$ inner function, and intertwine $U_1$, $U_2$ exactly with two Clark operators of $\Phi$.*

## 7. Proofs of the corollaries

**Corollary 4.** (a) By homogeneity (replace $X,B$ by $X/\|X\|$, $B/\|X\|$; $X\ne0$ since $K\ne0$) let $\|X\|=1$, and take $F$ from Theorem 2. For $F=R+iS$, $R=\operatorname{Re}F>0$, $S=S^*$, we have $\operatorname{Re}F^{-1}=F^{-1}RF^{*-1}=(F^*R^{-1}F)^{-1}=(R+SR^{-1}S)^{-1}\le R^{-1}$. So $P_z[M_B]\le4\operatorname{Re}F(z)^{-1}\le4(\operatorname{Re}F(z))^{-1}\le4P_z[M_A]^{-1}$, which is the assertion.
(b) By (a), $\operatorname{tr}(P_z[M_A]P_z[M_B])\le4r\|X\|^2$. Let $z=\varrho\zeta$, $\varrho\to1$. For $\tau_s$-almost every $\zeta$, $P_z[\tau]\to\infty$, and by the relative Fatou theorem, applied to the entries, $P_z[M_A]/P_z[\tau]\to\dot M_A(\zeta)$, $P_z[M_B]/P_z[\tau]\to\dot M_B(\zeta)$. Hence $\operatorname{tr}(\dot M_A(\zeta)\dot M_B(\zeta))\le\lim4r\|X\|^2P_z[\tau]^{-2}=0$. For positive matrices this means $\dot M_A(\zeta)\dot M_B(\zeta)=0$, so the ranges are orthogonal subspaces of $\mathbb C^r$. ∎
(The smallest reducing subspace of $U_1$ that contains $\operatorname{ran}K^*=\operatorname{ran}A$ is unitarily equivalent to $L^2(M_A)$ with the multiplication by $\zeta$; its multiplicity function is $\operatorname{rank}\dot M_A$. For $r=1$ we recover Kapustin's result that the two measures are mutually singular on the singular part.)

**Corollary 5.** Let $c=2\|X\|$ and take $W_i,J_i$ from Theorem 1; $\operatorname{rank}(W_1-W_2)=r$, $W_1,W_2$ are singular. As $U_2^nJ_2^*=J_2^*W_2^n$ and $J_1U_1^{-n}=W_1^{-n}J_1$ for all $n\in\mathbb Z$, $U_2^nXU_1^{-n}=c\,J_2^*W_2^nW_1^{-n}J_1$. If the averages of $W_2^nW_1^{-n}-W_2^{-n}W_1^n$ tended weakly to $0$, so would those of $U_2^nXU_1^{-n}-U_2^{-n}XU_1^n$. ∎

## 8. Sanity checks

1. *Dimension one.* $U_1=\alpha\ne U_2=\beta$, $A=a$, $B=b$, $X=\frac{b\bar a}{\alpha-\beta}$. Take $F(z)=|a|^2\frac{\alpha+z}{\alpha-z}+iy$ with $y$ chosen so that $F(\beta)=0$. Then $\operatorname{Re}F=|a|^2P_z[\delta_\alpha]$ and $\operatorname{Re}F^{-1}=\frac{|\alpha-\beta|^2}{4|a|^2}P_z[\delta_\beta]$. So $4\operatorname{Re}F^{-1}\ge|b|^2P_z[\delta_\beta]$ iff $|b|^2|a|^2\le|\alpha-\beta|^2$ iff $\|X\|\le1$. The constant 4 is right.
2. *Exact intertwiners.* $K=0$: $\mathcal K=0$, $W_1=W_2=U_1\oplus U_2$ on the coupling space of Adamyan and Arov.
3. *Clark pairs.* If $\mathcal H_1=\mathcal H_2=\mathcal G$, $X=I$: $J_1,J_2$ are the identity (for the limit $c=\|X\|=1$).
4. *$A_2$ is not sufficient* already for $r=1$ (known); consistent, since (ii) is stronger than Corollary 4 (a).
5. *Numerics* (`code_A/overlap_check.py`, evidence only): random diagonal unitary matrices, $(n_1,n_2,r)=(3,4,2),(5,5,1),(6,7,3),(2,3,2)$, $\|X\|=0.95,0.9,0.99,0.5$: $W_1,W_2$ unitary, (3.3), (3.4), (1), (2) up to $10^{-12}$; the smallest eigenvalues of $\operatorname{Re}F-P[M_A]$ and $4\operatorname{Re}F^{-1}-P[M_B]$ over 400 points of the disc are positive.

## 9. Match with the sheet, and what stays open

*Verbatim question:* "... what can be said about $Z$ if it almost intertwines two singular unitary operators? Even if 'almost' means 'up to rank-one operator' the question is quite interesting. ... it leads again to two-weight Hilbert transform and to the criteria of its boundedness." In the source "almost" means "up to a compact operator". Theorem 1 answers in this generality: $Z$ is a multiple of the overlap of two reducing subspaces of a pair of unitary operators with compact difference. For trace class commutators of singular operators the pair is singular. Theorems 2 and 3 treat every finite rank: the criterion of boundedness is one inequality for one analytic matrix function; for rank one it is a criterion for the two-weight Hilbert transform between arbitrary measures.

*Item (c) of the sheet* ("a description of the operators $Z$ with rank $\ge2$") is answered in this sense. *What stays open:* a real-variable criterion (testing on arcs) for $r\ge2$; items (a) and (b) of the sheet (examples for every singular continuous $U$; two different averaged wave operators).

*A consequence for the earlier passes:* by Corollary 5 the counterexamples to Kapustin's conjecture can be taken with $X=I$.

## 10. Literature and novelty

*Read:* Bessonov--Kapustin, arXiv:1504.03820 (introduction; Pearson's theorem in the unitary form is quoted there). *Extracts:* Liaw--Treil, arXiv:1806.08856 (J. Spectral Theory 10 (2020)), Theorems 6.2 and 6.7: for a finite rank perturbation of a self-adjoint operator the matrix spectral measures are "vector mutually singular" on the singular part and satisfy a matrix Poisson $A_2$ condition; Liaw--Treil, arXiv:1706.01993 (Analysis & PDE 12 (2019)): the Clark model for finite rank perturbations. *From the literature sweep:* Kapustin 2015 (the commutator equation is solvable iff regularized operators are uniformly bounded), Poltoratski 2000, Gamal' 2020 (rank one).
*Searched* (21 December 2026): arXiv API: "finite rank perturbations" with "matrix-valued" (5), "almost intertwining" (2, unrelated), "two weight" with "Cauchy transform" (4), "Clark" with "finite rank" (4), "finite rank commutator" (10), "displacement rank" (28), "wave operators" with "singular spectrum" (2), "commutator", "finite rank", "dilation" (0); two web searches (overlaps, unitary couplings, Cotlar--Sadosky type criteria; matrix $A_2$ for finite rank perturbations).

*Credits.* The coupling space is due to Adamyan and Arov (exact intertwiners). Extending an isometry given by a finite rank defect to a unitary colligation is the method of the abstract interpolation problem (Katsnelson, Kheifets, Yuditskii). Lemma 1 is the classical Aronszajn--Krein/Clark computation, in matrix form. Function-theoretic criteria for two-weight inequalities for the Hilbert transform go back to Cotlar and Sadosky (1979); their theorem has the form $\int|Hf|^2d\omega_1\le C\int|f|^2d\omega_2$ and does not cover the transform $f\mapsto\int\frac{f\,d\mu}{\zeta-w}$ for singular $\mu$.

*Verdict.* Theorem 1, Theorem 2, Theorem 3 (b), Corollary 5: NEW AS FAR AS WE CAN TELL. Lemma 1, Theorem 3 (a): KNOWN in substance. Corollary 4: for perturbation pairs KNOWN (Liaw--Treil, self-adjoint setting); for general almost intertwiners new as a consequence of Theorem 1.

## 11. The steps an auditor should attack hardest

1. §3, Step 2: the invertibility of $I\mp\mathcal D_0$ for some $\omega$ (compactness of $K$ is used here), and Step 3: uniqueness in (3.2).
2. §3, Step 4: the Schatten class statement for $p<1$ (Hölder for quasi-norms), $J_2^*\mathfrak b=B$.
3. §4: the order of factors in (4.1) for $r\ge2$; $\Gamma=2(F_0^*)^{-1}$, not $2F_0^{-1}$.
4. §5: that $L_2$ is well defined and intertwines $W_2$ and $U_2$; the limit $t\to1$.
5. §7 (b): Doob's theorem with $\tau$ in the denominator and matrix entries (complex measures) in the numerator.

## 12. Proposed sheet text (LaTeX)

```latex
\medskip\noindent\textbf{A description for every rank} (eighteenth pass). Let $U_1,U_2$ be unitary operators, $X$ bounded, $K=XU_1-U_2X$.
\begin{itemize}
\item \emph{Structure.} If $K$ is compact and $c>\|X\|$, there are unitary operators $W_1,W_2$ on a Hilbert space $\mathcal G$ and isometries
$J_i:\mathcal H_i\to\mathcal G$ with $J_iU_i=W_iJ_i$ and $X=c\,J_2^*J_1$, such that $W_1-W_2$ is compact, $\operatorname{rank}(W_1-W_2)=\operatorname{rank}K$, and
$W_1-W_2\in S_p$ if and only if $K\in S_p$, $0<p<\infty$. If $U_1,U_2$ are singular and $K\in S_1$, then $W_1,W_2$ are singular. Conversely every such
overlap has $K=c\,J_2^*(W_1-W_2)J_1$. So almost intertwiners are, up to a factor, the overlaps of reducing subspaces of two unitary operators that are
close in the same sense.
\item \emph{Boundedness for finite rank.} Let $K=BA^*$ with injective $A,B:\mathbb C^r\to\mathcal H_i$, and let $M_A=A^*E_{U_1}A$, $M_B=B^*E_{U_2}B$ be the
matrix spectral measures. There is $X$ with $\|X\|\le1$ and $XU_1-U_2X=BA^*$ if and only if there is an analytic function $F:\mathbb D\to M_r(\mathbb C)$ with
invertible values, $\operatorname{Re}F\ge P[M_A]$ and $4\operatorname{Re}F^{-1}\ge P[M_B]$ in $\mathbb D$ ($P$ is the Poisson integral). For $r=1$ this is a
complex-analytic criterion for the two-weight Hilbert transform between arbitrary measures.
\item \emph{Canonical form.} If $\operatorname{rank}K=r$ and $U_1,U_2$ are singular, then $X=Y+c\,T_2^*T_1$, where $YU_1=U_2Y$ and $T_1,T_2$ are contractions into one
model space $K_\Phi$, $\Phi$ an $r\times r$ inner function, that intertwine $U_1,U_2$ exactly with two Clark unitary operators of $\Phi$.
\item \emph{Necessary conditions.} $\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\|\le2\|X\|$, and on the singular part of the spectrum the multiplicities of the parts of
$U_1,U_2$ that are generated by $\operatorname{ran}K^*$, $\operatorname{ran}K$ satisfy $m_1+m_2\le r$; for $r=1$ this is Kapustin's theorem on mutual singularity. (For pairs
$W_1,W_2$ with $W_1-W_2$ of finite rank such conditions are due to Liaw and Treil.)
\item \emph{Consequence.} The counterexamples to Kapustin's conjecture described above can be taken with $X=I$: for every $r\ge3$ there are singular unitary
operators $W_1,W_2$ with $\operatorname{rank}(W_1-W_2)=r$ for which the averages of $W_2^nW_1^{-n}-W_2^{-n}W_1^n$ do not tend weakly to $0$.
\end{itemize}
\emph{Idea of the proof.} For $\|X\|<1$ take on $\mathcal H_1\oplus\mathcal H_2$ the inner product with the Gram matrix $\bigl(\begin{smallmatrix}I&X^*\\X&I\end{smallmatrix}\bigr)$.
The operator $U_1\oplus U_2$ has the defect $2\operatorname{Re}(A^*h_1,B^*U_2h_2)=\|u(h)\|^2-\|w(h)\|^2$, so $(h,u(h))\mapsto((U_1\oplus U_2)h,w(h))$ is isometric. Extend it to a
unitary operator on $\mathcal G\oplus\mathbb C^r$ and close the loop by $w=u$ and by $w=-u$; this gives $W_1$ and $W_2$. The function $F$ is
$iN_0+\mathfrak a^*(W_1+z)(W_1-z)^{-1}\mathfrak a$, $W_1-W_2=\mathfrak b\mathfrak a^*$.
```
Bibliography entries (checked with Crossref): V. M. Adamjan, D. Z. Arov, *On unitary couplings of semiunitary operators*, Amer. Math. Soc. Transl. (2) 95 (1970), 75--129, DOI 10.1090/trans2/095/06 (Russian original: Mat. Issled. 1 (1966), no. 2, 3--64); C. Liaw, S. Treil, *Matrix measures and finite rank perturbations of self-adjoint operators*, J. Spectr. Theory 10 (2020), no. 4, 1173--1210, DOI 10.4171/JST/324, arXiv:1806.08856; C. Liaw, S. Treil, *General Clark model for finite-rank perturbations*, Anal. PDE 12 (2019), no. 2, 449--492, DOI 10.2140/apde.2019.12.449, arXiv:1706.01993; D. B. Pearson, *A generalization of the Birman trace theorem*, J. Funct. Anal. 28 (1978), no. 2, 182--186, DOI 10.1016/0022-1236(78)90084-8; J. L. Doob, *A relativized Fatou theorem*, Proc. Nat. Acad. Sci. U.S.A. 45 (1959), no. 2, 215--222, DOI 10.1073/pnas.45.2.215.

## 13. Errata after the audit (22 December 2026)

The text above is the audited version (md5 726c8017fdecf4002d0a8dd0760f6063). F = item of `audit_hostile_A.md`, C = item of `blind_reconstruction_A.md`, R = found while recording. No proof changes. These corrections replace the sentences in question, also in Section 12; the text on the sheet N013 is a new one.

- **E1 (F1).** *Theorem 2 for r = 1 and singular U₁ is known in substance.* By Clark's theorem the Cauchy transform L²(μ) → L²(ν) has the same norm as the embedding of K_θ into L²(|1−θ|^{−2}ν), θ the inner function with the Clark measure μ (this is in the source itself, Nazarov–Volberg 2002, §1, (1.1)–(1.4)). The embeddings of norm at most one are described by Aleksandrov's theorem on isometric embeddings (1998) together with Theorem 2.1 of Baranov–Bessonov–Kapustin (2011). In the novelty verdict read "Theorem 2: new for r ≥ 2, as far as we can tell; for all r the symmetric form, for arbitrary unitary operators".
- **E2 (F2).** Further credits for the matrix form of Clark's theory (Lemma 1, Theorem 3 (a)): V. Kapustin, A. Poltoratski, J. Funct. Anal. 238 (2006); R. T. W. Martin, Complex Anal. Oper. Theory 7 (2013); C. Liaw, R. T. W. Martin, S. Treil, J. Funct. Anal. 280 (2021), whose Corollary 4.6 is Corollary 4 (b) for pairs of unitary operators (X = I).
- **E3 (F3).** Sections 9 and 12: "for the two-weight Hilbert transform between arbitrary measures" must read "for the two-weight Cauchy transform between finite measures on 𝕋 without common atoms". For a common atom neither X nor F exists.
- **E4 (F4, C2).** Theorem 3 (b): 1 ≤ r < ∞; for r = 0 it says X = Y. In Theorem 2 the words "with invertible values" are superfluous.
- **E5 (C1).** Theorem 3 (b), "If U₁, U₂ are singular, Σ ⊥ m": this means that F, T₁, T₂, Y, c *can be chosen* with Σ ⊥ m. For an arbitrary representation X = Y + cT₂*T₁ it is false (`blind_reconstruction_A.md`, 7.3).
- **E6 (F5).** Introduction, item 1, last sentence: almost intertwiners are *compressions to reducing subspaces* of the pairs (W₁, W₂) with Z = I. The pair is not unique; in the construction it depends on c and ω.
- **E7 (F6).** Singularity of W₁, W₂ is proved for K ∈ S₁ only. For other compact K the properties (1)–(3) do not imply it (`audit_hostile_A.md`, 4.1), and nothing is claimed.
- **E8 (F7).** The criterion of Theorem 2 asks for the existence of an analytic function. It is not a testing condition. For r = 1 testing conditions are known.
- **E9 (F8).** Corollary 5: an earlier example of this project with X = I has rank six (Remark 4.2 of `paper/almost-intertwiners-singular`; remark 4 after Theorem 1 in `targets/singular-almost-intertwiners/blind_reconstruction_A.md`). New here: rank exactly r for every r ≥ 3. In the earlier example the operators have no eigenvalues and are unitarily equivalent; this is not claimed here.
- **E10 (R).** Corollary 4 (b) is in substance Theorem 6.1 of V. V. Kapustin, Zap. Nauchn. Sem. POMI 376 (2010): if μ is singular and the trace class operator K = Σ(·,ū_k)v_k on L²(μ) is of the form XU − UX, then Σu_kv_k = 0 μ-a.e. For finite rank the general case follows if one realizes the parts of U₁, U₂ generated by ran A, ran B in L²(τ_s; ℂ^r) by the densities Ṁ_A^{1/2}, Ṁ_B^{1/2} and applies the theorem to the matrix entries of X. So Corollary 4 (b) is not new. Corollary 4 (a) has a direct proof: (1−|z|²)(U₂−z)^{−1}K(U₁−z)^{−1} = C₂X − XC₁ with the unitary operators C_i = (I−z̄U_i)(U_i−z)^{−1} (`blind_reconstruction_A.md`, 6.1).
- **E11 (F10).** The regularization criterion of Kapustin 2015 has a precursor for self-adjoint operators and arbitrary bounded right-hand sides: M. Rosenblum, Proc. Amer. Math. Soc. 20 (1969), 115–120, Theorem 1.
- **E12 (F9).** The sentences on the sheet that said that the operators with rank ≥ 2 are not described have been replaced, and item (c) of its list "Open" is now the question of testing conditions for r ≥ 2.
