Curated by Paata Ivanisvili

# N110: for smooth bodies near the ball the question follows from a power bound for polynomials

Problem id: N110. Constructor A, eleventh file (short), Wednesday 30 December 2026, 2:25 AM PT. It uses Lemma 18 of `constructor_A4.md` ([A4]) and (4.1) of `constructor_A2.md` ([A2]). Notation $V_\varphi$, $H_k$, $\mathcal O_L$, $\operatorname{osc}$, $M_K,P_K$ as in `constructor_A10.md`.

**Status: PARTIAL for N110; the theorem is conditional.** The sheet says that it is not known whether Lemma V for smooth functions would settle the question for smooth bodies near the ball: the exact equation contains a cubic error, and a smooth perturbation can have high frequencies. Here it is shown that the *quantitative* form of Lemma V with a power of the degree is sufficient. So near the ball, in the $C^k$ topology, the question is reduced to one inequality for odd spherical polynomials.

## 0. Claim

> **Theorem 47.** Let $d\ge3$, and suppose that there are $c_0>0$, $C_0<\infty$ with
> $$\operatorname{osc}V_p\ \ge\ c_0\,L^{-C_0}(\sup|p|)^2\qquad\text{for all }L\ge3\text{ and all real }p\in\mathcal O_L.\tag{0.1}$$
> Then there are $k=k(C_0,d)\in\mathbb N$ and $\varepsilon=\varepsilon(c_0,C_0,d)>0$ such that every convex body $K\subset\mathbb R^d$ with $\|h_K-1\|_{C^k(S^{d-1})}\le\varepsilon$ and constant $M_K$ and $P_K$ is a ball.

What is known about (0.1): the inequality with $e^{-C_dL}$ in place of $L^{-C_0}$ is true (`constructor_A6.md`, Theorem 29), and the inequality (0.1) is true for the component of degree $L$ of $p$ in place of $p$ (`constructor_A8.md`, Theorem 32). A constant that does not depend on $L$ is impossible, see Proposition 48.
Numerically, for $d=3$ and $L\le39$, the smallest quotient of the $L^2$ oscillation and the mean of $V_p$ is about $\frac{2.2}L$ (`log_A.md`, item 14) [numerical]. For real-analytic bodies the corresponding condition is $e^{-o(L)}$ (`constructor_A10.md` and [A2], Theorem 3).

> **Proposition 48.** Let $\kappa_L=\min\{\operatorname{osc}V_p:p\in\mathcal O_L\text{ real},\ \sup|p|=1\}$. Then $\kappa_L\to0$ for $L\to\infty$, for every $d\ge3$.

**Ledger.** Theorem 47 [proved, given [A4, Lemma 18]]; its hypothesis (0.1) is open. Proposition 48 [proved, given the stationary phase formula (2.1) and Lemma 35 of `constructor_A7.md`].

## 1. Proof

Constants $C$ depend on $d,k$ and may change; $k\ge40$ will be chosen at the end. Let $K$ be as in the theorem and not a ball. After a dilation and a translation, which change $h_K-1$ in $C^k$ by $O(\varepsilon)$, we have $P_K\equiv\kappa_{d-1}$ (the volume of the unit ball of $\mathbb R^{d-1}$) and $h_K=1+f$ with $f$ orthogonal to the linear functions, $\|f\|_{C^k}\le C\varepsilon\le1$. Let $s=\sup|f|\le C\varepsilon$; $s>0$. By interpolation
$$\|f\|_{C^j}\le Cs^{1-j/k}\|f\|_{C^k}^{j/k}\le Cs^{1-j/k},\qquad0\le j\le k .\tag{1.1}$$

*Step 1.* $P_K-M_K$ is constant, so [A4, Lemma 18] (with $k=0$ there) gives $\operatorname{osc}V_f\le C\|f\|_{C^{12}}^3$. Let $f=f_o+f_e$ be the decomposition into the odd and the even part. As $P_K\equiv\kappa_{d-1}$, (4.1) of [A2] gives $f_e=-(\Delta+n)^{-1}[\sum_{j\ge2}\sigma_j(\nabla^2f+f\,g)]_e$, so $\|f_e\|_{C^1}\le C\|f\|_{C^4}^2$. On $C_u$ the function $\partial_uf_o$ is even and $\partial_uf_e$ is odd, hence $V_f=V_{f_o}+V_{f_e}$ and
$$\operatorname{osc}V_{f_o}\le C\|f\|_{C^{12}}^3+C\|f\|_{C^4}^4\le Cs^{3-36/k},\qquad\sup|f_o|\ge s-Cs^{2-8/k}\ge\tfrac s2\tag{1.2}$$
if $\varepsilon$ is small.

*Step 2.* Let $p$ be the sum of the components of $f_o$ of degree $\le L$; $p\in\mathcal O_L$. The component of degree $l$ satisfies $\|(f_o)_l\|_{C^1}\le Cl^{k_1-2-k}\|f\|_{C^k}$ with $k_1=k_1(d)$, so $\|f_o-p\|_{C^1}\le CL^{-(k-k_1)}$. Let $L\ge3$ be the smallest integer with $L^{k-k_1}\ge s^{-3}$. Then
$$\|f_o-p\|_{C^1}\le Cs^3,\qquad L\le Cs^{-3/(k-k_1)},\qquad\sup|p|\ge\tfrac s2-Cs^3\ge\tfrac s4 .$$
$V$ is a quadratic form in the first derivatives, and $\|f_o\|_{C^1}\le C$; so $\operatorname{osc}V_p\le\operatorname{osc}V_{f_o}+Cs^3\le Cs^{3-36/k}$.

*Step 3.* By (0.1) $c_0L^{-C_0}\frac{s^2}{16}\le\operatorname{osc}V_p\le Cs^{3-36/k}$. With the bound for $L$: $c'\,s^{2+3C_0/(k-k_1)}\le Cs^{3-36/k}$, $c'>0$, that is
$$1\le C'\,s^{\,1-\frac{36}k-\frac{3C_0}{k-k_1}} .$$
Choose $k=k(C_0,d)$ such that the exponent is at least $\frac12$. Then $s\ge s_0>0$, which is impossible if $\varepsilon$ is small. So $K$ is a ball. $\square$ **[Note of 30 December 2026, audit issues 1, 2: $C'$ depends on $c_0,C_0,d,k$; $k$ is chosen first, then $\varepsilon$. With the paper `constant-maximal-sections-analytic`, Proposition 6.15 and (6.5), only the $C^2$ norm is needed in Step 1; then $\operatorname{osc}V_{f_o}\le Cs^{3-6/k}$.]**

*Proof of Proposition 48.* Let $\varphi_0\ne0$ be a smooth odd function, orthogonal to the linear functions, so small that $\tau:=R^{-1}(1-V_{\varphi_0})>0$, where $R$ is the Funk transform on even functions ($R^{-1}1=\frac1{|C|}$). So $V_{\varphi_0}+I_{\tau g}=1$ with $I_T(u)=\int_{C_u}T(u,u)$. We cover the sphere by finitely many pairs of small antipodal balls $\pm B_j$, on each of which there is, after a rotation, the orthogonal net of `constructor_A7.md`, and take even functions $\chi_j\in C_c^\infty(B_j\cup(-B_j))$ with $\sum\chi_j^2=1$. Then $\tau g=\sum_\alpha\tau_\alpha^2\,e_\alpha\otimes e_\alpha$, a finite sum,
$\alpha=(j,i)$, $\tau_\alpha=\sqrt\tau\chi_j$, $e_\alpha=\nabla\psi_\alpha/|\nabla\psi_\alpha|$. Add successively the odd waves $w_\alpha=[\sqrt2\,\lambda_\alpha^{-1}\tau_\alpha|\nabla\psi_\alpha|^{-1}\sin(\lambda_\alpha\psi_\alpha)]_{odd}$. If $\varphi$ is the sum of $\varphi_0$ and the previous waves, a fixed smooth function, then $\nabla w_\alpha=\sqrt2\,\tau_\alpha\cos(\lambda_\alpha\psi_\alpha)e_\alpha+O(\lambda_\alpha^{-1})$, and all integrals over $C_u$ of oscillating functions with phases $\lambda_\alpha\psi_\alpha,2\lambda_\alpha\psi_\alpha$ are $O(\lambda_\alpha^{-(d-2)/2})$ uniformly in $u$. So
$V_{\varphi+w_\alpha}=V_\varphi+I_{\tau_\alpha^2e_\alpha\otimes e_\alpha}+O(\lambda_\alpha^{-1/2})$ uniformly, where $O$ depends on $\varphi$. Choosing $\lambda_1,\lambda_2,\dots$ one after the other we get, for every $\delta>0$, a smooth odd $\psi$ with $|\psi-\varphi_0|\le\delta$ and $|V_\psi-1|\le\delta$. Subtract the linear part of $\psi$, which is $O(\delta)$, and approximate by partial sums in $C^1$. $\square$

## 2. Remarks

1. The same proof gives a statement for every class of functions that is invariant under rotations by a group: if (0.1) holds for the polynomials with a certain symmetry, then the conclusion holds for the bodies with this symmetry.
2. [sketch] If (0.1) is replaced by $\operatorname{osc}V_p\ge c_0e^{-L^\vartheta}(\sup|p|)^2$, $0<\vartheta<1$, the same argument gives uniqueness for bodies near the ball in Gevrey classes of order smaller than $\frac1\vartheta$; for $\vartheta=1$ one is in the situation of [A2]. **[Note of 30 December 2026, this remark is a sketch; it was not checked and is not used on the sheet.]**
3. We do not know whether Lemma V for $C^\infty$ functions implies (0.1). A sequence of polynomials that violates (0.1) for every $C_0$ need not converge to a smooth function.

## 3. Steps that an auditor should attack

(1) The normalization (dilation, translation) and (1.1). (2) The count of derivatives in Step 1. (3) The choice of $L$ and of $k$. (4) Proposition 48: the order of the choices, and uniformity in $u$ near the boundary of the set of tangent directions.

## 4. Proposed sentence for the sheet

> For smooth bodies near the ball a quantitative form of Lemma V is sufficient: if $\operatorname{osc}V_p\ge c_0L^{-C_0}\sup|p|^2$ for all odd spherical polynomials $p$ of degree at most $L$ without linear part, then for some $k$ the ball is the only convex body in a $C^k$ neighbourhood of the ball with constant $M_K$ and $P_K$. Known is the inequality with $e^{-C_dL}$, and with a power of $L$ for the component of the highest degree; a bound that does not depend on $L$ is impossible.
