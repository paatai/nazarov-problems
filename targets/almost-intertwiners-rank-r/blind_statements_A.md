Curated by Paata Ivanisvili

# Statements to be proved or refuted (level 1): operators that almost intertwine two unitary operators

This file contains statements only. A reader should be able to prove or refute them from this file alone.

## 1. Notation

- $\mathcal H_1,\mathcal H_2$ are complex Hilbert spaces, $U_1,U_2$ unitary operators on them, $X:\mathcal H_1\to\mathcal H_2$ a bounded operator, $K=XU_1-U_2X$. $(\cdot,\cdot)$ is linear in the first variable. $S_p$, $0<p<\infty$, are the Schatten classes (between any two Hilbert spaces); $S_\infty$ is the class of compact operators.
- A unitary operator is *singular* if its spectral measures are singular with respect to the arc length on the unit circle $\mathbb T$.
- $m$ is the normalized arc length. For a finite positive $r\times r$ matrix-valued Borel measure $M$ on $\mathbb T$ and $z\in\mathbb D$ put $P_z[M]=\int_{\mathbb T}\frac{1-|z|^2}{|\zeta-z|^2}\,dM(\zeta)$.
- For operators $A:\mathbb C^r\to\mathcal H_1$, $B:\mathbb C^r\to\mathcal H_2$ let $M_A(E)=A^*\mathbf 1_E(U_1)A$, $M_B(E)=B^*\mathbf 1_E(U_2)B$; these are $r\times r$ matrix measures on $\mathbb T$. Every $K$ of rank $r<\infty$ can be written as $K=BA^*$ with injective $A$ and $B$.
- For a square matrix $F$, $\operatorname{Re}F=\frac12(F+F^*)$; inequalities between self-adjoint matrices are in the sense of quadratic forms.

## 2. Main statements

**Theorem 1 (almost intertwiners are overlaps).** Let $X:\mathcal H_1\to\mathcal H_2$ be bounded, let $K=XU_1-U_2X$ be compact, and let $c>\|X\|$. Then there are a Hilbert space $\mathcal G$, unitary operators $W_1,W_2$ on $\mathcal G$ and isometries $J_i:\mathcal H_i\to\mathcal G$ such that

1. $J_1U_1=W_1J_1$ and $J_2U_2=W_2J_2$ (hence $J_i\mathcal H_i$ is a reducing subspace of $W_i$, on which $W_i$ is unitarily equivalent to $U_i$);
2. $X=c\,J_2^*J_1$;
3. $\operatorname{rank}(W_1-W_2)=\operatorname{rank}K$; $W_1-W_2$ is compact; and for every $p\in(0,\infty)$, $W_1-W_2\in S_p$ if and only if $K\in S_p$;
4. if $K\in S_1$ and $U_1,U_2$ are singular, then $W_1$ and $W_2$ are singular.

Conversely, if 1 and 2 hold for some unitary operators $W_1,W_2$ and isometries $J_1,J_2$, then $XU_1-U_2X=c\,J_2^*(W_1-W_2)J_1$.

**Theorem 2 (exact criterion for a commutator of finite rank).** Let $A:\mathbb C^r\to\mathcal H_1$ and $B:\mathbb C^r\to\mathcal H_2$ be injective, $1\le r<\infty$. The following are equivalent.

(i) There is an operator $X:\mathcal H_1\to\mathcal H_2$ with $\|X\|\le1$ and $XU_1-U_2X=BA^*$.

(ii) There is an analytic function $F:\mathbb D\to M_r(\mathbb C)$ with invertible values such that
$$\operatorname{Re}F(z)\ \ge\ P_z[M_A]\qquad\text{and}\qquad4\operatorname{Re}\bigl(F(z)^{-1}\bigr)\ \ge\ P_z[M_B]\qquad\text{for all }z\in\mathbb D .$$

**Theorem 3 (canonical form for finite rank).** (a) Let $F:\mathbb D\to M_r(\mathbb C)$ be analytic with $\operatorname{Re}F\ge0$ and $\operatorname{Re}F(0)>0$, and let $\Sigma$ be the matrix measure with $\operatorname{Re}F(z)=P_z[\Sigma]$. On $L^2(\Sigma)$ (functions $f:\mathbb T\to\mathbb C^r$ with $\int(d\Sigma f,f)<\infty$) let $W_1^Ff(\zeta)=\zeta f(\zeta)$, let $\mathfrak a:\mathbb C^r\to L^2(\Sigma)$ map $e$ to the constant function $e$, and $W_2^F=W_1^F\bigl(I-2\,\mathfrak a\,(F(0)^*)^{-1}\mathfrak a^*\bigr)$. Then $W_2^F$ is unitary and $\operatorname{rank}(W_1^F-W_2^F)=r$.
(b) Let $\operatorname{rank}(XU_1-U_2X)=r<\infty$. Then there are $F$ as in (a), contractions $T_i:\mathcal H_i\to L^2(\Sigma)$ with $T_iU_i=W_i^FT_i$, $i=1,2$, an operator $Y$ with $YU_1=U_2Y$, and a constant $c$ such that $X=Y+c\,T_2^*T_1$. If $U_1,U_2$ are singular, then $\Sigma$ is singular with respect to $m$. Conversely, for all such $F,T_1,T_2,Y,c$ the operator $X=Y+cT_2^*T_1$ satisfies $\operatorname{rank}(XU_1-U_2X)\le r$.

## 3. Consequences

**Corollary 4 (necessary conditions).** Let $XU_1-U_2X=BA^*$ with $A,B:\mathbb C^r\to\mathcal H_i$ injective. (a) $\|P_z[M_A]^{1/2}P_z[M_B]^{1/2}\|\le2\|X\|$ for all $z\in\mathbb D$. (b) Let $\tau=\operatorname{tr}M_A+\operatorname{tr}M_B$, $M_A=\dot M_A\tau$, $M_B=\dot M_B\tau$, and let $\tau_s$ be the singular part of $\tau$. Then $\dot M_A(\zeta)\dot M_B(\zeta)=0$ for $\tau_s$-almost every $\zeta$; in particular $\operatorname{rank}\dot M_A(\zeta)+\operatorname{rank}\dot M_B(\zeta)\le r$ for $\tau_s$-almost every $\zeta$. (These ranks are the spectral multiplicity functions of the restrictions of $U_1$ and $U_2$ to the smallest reducing subspaces that contain $\operatorname{ran}K^*$ and $\operatorname{ran}K$.)

**Corollary 5 (averaged wave operators).** Let $r\ge1$. Suppose that there are singular unitary operators $U_1,U_2$ and a bounded operator $X$ with $\operatorname{rank}(XU_1-U_2X)=r$ for which the averages $\frac1N\sum_{n=1}^N(U_2^nXU_1^{-n}-U_2^{-n}XU_1^n)$ do not tend to $0$ in the weak operator topology as $N\to\infty$. Then there are singular unitary operators $W_1,W_2$ on one Hilbert space with $\operatorname{rank}(W_1-W_2)=r$ for which $\frac1N\sum_{n=1}^N(W_2^nW_1^{-n}-W_2^{-n}W_1^n)$ do not tend to $0$ in the weak operator topology.

## 4. Published theorems that may be used

- The spectral theorem; the Herglotz representation of matrix functions with positive real part.
- Pearson's theorem in the form: if $U,W$ are unitary, $Z$ is bounded and $UZ-ZW\in S_1$, then the strong limit of $U^{-n}ZW^nP_{ac}(W)$, $n\to\infty$, exists ($P_{ac}(W)$ is the projection onto the absolutely continuous subspace of $W$). Only for Theorem 1, item 4, and the last statement on singularity in Theorem 3 (b).
- Doob's relative Fatou theorem: if $u,v$ are Poisson integrals of finite positive measures $\mu_u,\mu_v$ on $\mathbb T$ and $v>0$, then $u/v\to d\mu_u/d\mu_v$ radially $\mu_v$-almost everywhere. Only for Corollary 4 (b).

## 5. What is not claimed

- No criterion in terms of testing conditions (indicator functions of arcs) is claimed for $r\ge2$.
- Nothing is claimed about the uniqueness of $\mathcal G$, $W_i$, $J_i$, or of $F$.
- In Theorem 1 the constant $c=\|X\|$ is not claimed.
