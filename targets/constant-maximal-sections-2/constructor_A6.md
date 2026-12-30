Curated by Paata Ivanisvili

# N110: solutions of the second-order equation are not close to polynomials; functions with gaps

> **Dated notes, 30 December 2026.** The notes in brackets **[Note of 30 December 2026, ...]** were inserted by the integrator. They carry out the hostile audit `audit_hostile_A346.md` and the blind reconstruction `blind_reconstruction_A346.md`. Nothing else was changed; both checks used the text with md5 38f46b38718af48e11700efa056fdfc8.

Problem id: N110. Constructor A, sixth file, Wednesday 30 December 2026, 0:10 AM PT. Notation and results of `constructor_A2.md` ([A2]) and of Lemma 18 of `constructor_A4.md` ([A4]).

**Status: PARTIAL.** [A2], Theorem 1, says that a solution $\varphi$ of $V_\varphi=$ const (real, odd, not linear) is not holomorphic on a fixed complex neighbourhood $Q_{\rho_d}$ of the sphere; so its approximation by polynomials of degree $L$ is bad for *infinitely many* $L$. Here we show that it is bad for *every* $L$. This excludes some functions that are smooth but not real-analytic, for example functions with a sufficiently lacunary expansion. There is a corresponding statement for convex bodies.

## 0. Claims

$H_k$ is the space of spherical harmonics of degree $k$ on $S^{d-1}$, $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$, $\operatorname{osc}F=\max F-\min F$, $\|\varphi\|_{C^1}=\sup|\varphi|+\sup|\nabla\varphi|$.

> **Theorem 29.** For every $d\ge3$ there is $C_d<\infty$ such that $\operatorname{osc}V_p\ge e^{-C_dL}\,(\sup|p|)^2$ for all $L\ge3$ and all real $p\in\mathcal O_L$.

> **Theorem 30.** Let $d\ge3$. There is $c_d>0$ such that the following holds. Let $\varphi\ne0$ be a real odd $C^1$ function on $S^{d-1}$ that is orthogonal to the linear functions, with $V_\varphi$ constant. Then for **every** $L\ge3$
> $$\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}\ \ge\ c_d\,e^{-C_dL}\,\frac{(\sup|\varphi|)^2}{\|\varphi\|_{C^1}} .$$

> **Theorem 31.** For every $d\ge3$ and $A<\infty$ there is $c=c(A,d)>0$ such that the following holds. Let $K\subset\mathbb R^d$ be a convex body, not a ball, with $M_K$ constant and $P_K\equiv\kappa_{d-1}$, and $h_K=1+f$, $f$ orthogonal to the linear functions, $\|f\|_{C^{12}}\le A\sup|f|$. Let $f_o$ be the odd part of $f$. If $L\ge3$ and $\sup|f|\le c\,e^{-C_dL}$, then
> $$\inf_{p\in\mathcal O_L}\|f_o-p\|_{C^1}\ \ge\ c\,e^{-C_dL}\sup|f| .$$

*Example.* Let $l_1<l_2<\dots$ be odd, $l_{j+1}\ge l_j^3$, $l_1\ge3$, $Y_j\in H_{l_j}$, $\sup|Y_j|=1$, and $\varphi=\sum_je^{-\sqrt{l_j}}Y_j$. This is a $C^\infty$ function, and it is not real-analytic, because its components of degree $l_j$ do not decay exponentially. The partial sum of degree $L=l_j$ has the error $\le Cl_{j+1}e^{-\sqrt{l_{j+1}}}\le CL^3e^{-L^{3/2}}$ in $C^1$. So $V_\varphi$ is not constant by Theorem 30.

**Ledger.** Theorems 29, 30, 31 [proved, given [A2] and Lemma 18 of [A4]].

## 1. Proofs

**Theorem 29.** Let $c_1,N_3,B,m,T=T_m$ be the numbers in the proof of Theorem 1 of [A2]; they depend only on $d$, and $B=1+2|S|/c_1$. Let $p\in\mathcal O_L$ be real, $\sup|p|=1$, $\eta=\operatorname{osc}V_p$ and $c=\min V_p\ge0$. $p$ is holomorphic on $Q$. If $N_p(T)<m$, then $M_p(T)\le e^{mT}M_p(0)$, and Lemma 5 of [A2] gives $\eta\ge\frac18\kappa_m^*$, a positive constant that depends only on $d$. Let $N_p(T)\ge m$.
As in [A2], Lemma 2 and Lemma 3 give $g\in SO(d,\mathbb C)$ with $d(g)=t\in[T,T+\frac12]$ and
$$|\mathcal V_p(g)|\ge c_1B\,M_p(T)^2\ge(c_1+2|S|)\,M_p(T)^2 .$$
On the other hand, $V_p-c$ is a spherical polynomial of degree at most $2L$ with values in $[0,\eta]$. On every great circle it is a trigonometric polynomial of degree at most $2L$; so its holomorphic extension to $Q$ satisfies $|V_p(z)-c|\le\eta e^{2Lt(z)}$ (1.2 of [A2]). As $\mathcal V_p(g)=V_p(ge_d)$ for all $g$ (both sides are holomorphic and agree on $SO(d)$), $|\mathcal V_p(g)|\le c+\eta e^{2L(T+1/2)}$. Finally $c\le|S|M_p(1)^2\le|S|M_p(T)^2$ by (1.4) of [A2]. Together
$$\eta\,e^{(2T+1)L}\ge|S|\,M_p(T)^2\ge|S| .$$
So $\eta\ge\min(\frac18\kappa_m^*,|S|)\,e^{-(2T+1)L}$, and we can take $C_d$ a little larger than $2T+1$. $\square$

**Theorem 30.** Let $s=\sup|\varphi|$, $\Lambda=\|\varphi\|_{C^1}\ge s$, $p\in\mathcal O_L$, $r=\varphi-p$, $E=\|r\|_{C^1}$. We may assume $E\le\frac s2$. Then $\sup|p|\ge\frac s2$. As $V$ is a quadratic form in the first derivatives, $|V_\varphi-V_p|\le C(\Lambda E+E^2)\le2C\Lambda E$ on $S^{d-1}$. $V_\varphi$ is constant, so by Theorem 29 $\frac{s^2}4e^{-C_dL}\le\operatorname{osc}V_p\le4C\Lambda E$. $\square$

**Theorem 31.** Let $s=\sup|f|$; constants $C$ depend on $d$. **[Note of 30 December 2026, audit issue 4, the choice of $c$: note that $A\ge1$, because $\|f\|_{C^{12}}\ge\sup|f|$. We choose $c=c(A,d)\le1$ so small that $s\le c$ implies $As\le\epsilon$ ($\epsilon$ from Lemma 18 of [A4] for $k=0$) and $CA^2s\le\frac12$, and that $CA^4c\le\frac1{32}$. Since $e^{-C_dL}\le1$, the hypothesis $s\le ce^{-C_dL}$ gives all conditions "for small $s$" below and also $CA^4s\le\frac1{32}e^{-C_dL}$. The paper `paper/constant-maximal-sections-rotations` proves the theorem with $\|f\|_{C^2}\le A\sup|f|$ in place of $\|f\|_{C^{12}}\le A\sup|f|$.]** As $f\ne0$ ($K$ is not a ball) and $s$ is small, Lemma 18 of [A4] with $k=0$ gives $|P_K-M_K-\frac12V_f|\le C\|f\|_{C^{12}}^3\le CA^3s^3$, and $P_K-M_K$ is constant; so $\operatorname{osc}V_f\le4CA^3s^3$. By (4.1) of [A2] the even part of $f$ is $f_e=-(\Delta+n)^{-1}[\sum_{j\ge2}\sigma_j(\nabla^2f+f\,g)]_e$, so $\|f_e\|_{C^1}\le C\|f\|_{C^4}^2\le CA^2s^2$.
On the sphere $C_u$ the function $\partial_uf_o$ is even and $\partial_uf_e$ is odd. So $V_f=V_{f_o}+V_{f_e}$, and $\operatorname{osc}V_{f_o}\le CA^4s^3$ for $s\le1$. Moreover $\sup|f_o|\ge\frac s2$ for small $s$. Let $p\in\mathcal O_L$ and $E=\|f_o-p\|_{C^1}$. If $E\le\frac s4$, then $\sup|p|\ge\frac s4$ and by Theorem 29
$$\tfrac{s^2}{16}e^{-C_dL}\le\operatorname{osc}V_p\le\operatorname{osc}V_{f_o}+CAsE\le CA^4s^3+CAsE .$$
If $CA^4s\le\frac1{32}e^{-C_dL}$, then $E\ge\frac{s}{32CA}e^{-C_dL}$. $\square$

## 2. Remarks

1. Theorem 29 is a quantitative form of the theorem that polynomials of degree $\ge3$ are not solutions ([A2], Lemma 4). The exponential loss comes from the use of a complex neighbourhood of fixed size. For functions with frequencies in $[\delta L,L]$, $\delta>0$ fixed, a loss of a power of $L$ should be sufficient: use the radius $C\frac{\log L}L$ instead of a fixed one. By Theorem 14 of [A4] a power of $L$ is always lost. [heuristic]

**[Note of 30 December 2026, audit issue 2: the last sentence is not correct for $3\le d\le6$. Read: By Lemma 17 of [A4] there are $p\in H_L$ with $\operatorname{osc}V_p\le CL^{-(d-2)/2}(\log L)\,v$, where $v\ge cL^2$ is the mean size of $V_p$ and the mean of $p^2$ is about $1$. So relative to the natural size $L^2(\sup|p|)^2$ a power of $L$ is always lost; relative to $(\sup|p|)^2$, as in Theorem 29, this gives a loss for $d\ge7$. [heuristic]]**
2. A bound $e^{-o(L)}$ in Theorem 29 would prove Lemma V for all real-analytic functions, and a bound $L^{-C}$ for all $C^\infty$ functions (`log_A.md`, item 20).

## 3. Steps that an auditor should attack

(1) Theorem 29: that Lemmas 2 and 3 of [A2] do not use that $V$ is constant; the extension of $V_p-c$ and the bound by $\eta e^{2Lt}$. (2) Theorem 31: Lemma 18 of [A4] and the parity argument.

## 4. Proposed sentence for the sheet

> A solution $\varphi\ne0$ of the second-order equation (odd, without linear part, of class $C^1$) satisfies $\operatorname{dist}_{C^1}(\varphi,\mathcal O_L)\ge c(\varphi)e^{-C_dL}$ for every $L$, $\mathcal O_L$ the odd polynomials of degree at most $L$; so also some smooth functions that are not real-analytic are excluded, for example $\sum_je^{-\sqrt{l_j}}Y_{l_j}$ with $l_{j+1}\ge l_j^3$.
