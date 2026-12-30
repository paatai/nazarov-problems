Curated by Paata Ivanisvili

# N110: every solution of the second-order equation controls its component of degree $L$ by the approximation error, with a loss of a power of $L$ only

Problem id: N110. Constructor A, eighth file (short), Wednesday 30 December 2026, 1:36 AM PT. It continues `constructor_A6.md` ([A6]) and uses 1.1, 1.4 and the proof of Lemma 4 of `constructor_A2.md` ([A2]) and Lemma 18 of `constructor_A4.md` ([A4]).

**Status: PARTIAL.** Theorem 30 of [A6] bounds the distance of a solution to the polynomials of degree $\le L$ from below by $e^{-C_dL}$. If one looks at the component of degree $L$ only, the exponential factor can be replaced by a power of $L$. So also functions with *finitely many derivatives* are excluded if they have large gaps in the spectrum.

## 0. Claims

$d\ge3$, $n=d-1$; $V_\varphi$, $C_u$, $H_k$, $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$, $\operatorname{osc}$ and $\|\varphi\|_{C^1}=\sup|\varphi|+\sup|\nabla\varphi|$ as in [A2], [A6].

> **Theorem 32.** For every $d\ge3$ there is $C_d<\infty$ such that the following holds for all odd $L\ge3$.
> (a) If $p\in\mathcal O_L$ is real and $p_L$ is its component in $H_L$, then $\operatorname{osc}V_p\ge C_d^{-1}L^{-C_d}(\sup|p_L|)^2$.
> (b) If $\varphi$ is a real odd $C^1$ function that is orthogonal to the linear functions, with $V_\varphi$ constant, and $\varphi_L$ is its component in $H_L$, then
> $$(\sup|\varphi_L|)^2\le C_dL^{C_d}\,\|\varphi\|_{C^1}\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}.$$
> (c) For every $A<\infty$ there are $s_0>0$ and $C<\infty$, depending on $A,d$, such that the following holds. Let $K\subset\mathbb R^d$ be a convex body with $M_K$ constant and $P_K\equiv\kappa_{d-1}$, $h_K=1+f$, $f$ orthogonal to the linear functions, $s=\sup|f|\le s_0$, $\|f\|_{C^{12}}\le As$, let $f_o$ be the odd part of $f$ and $f_{o,L}$ its component in $H_L$. Then
> $$(\sup|f_{o,L}|)^2\le C\,L^{C_d}\Big(s\inf_{p\in\mathcal O_L}\|f_o-p\|_{C^1}+s^3\Big).$$

*Example.* Let $3\le l_1<l_2<\dots$ be odd, $l_{j+1}\ge l_j^3$, $Y_j\in H_{l_j}$, $\sup|Y_j|=1$, $\varphi=\sum_jl_j^{-\sigma}Y_j$ with $\sigma>C_d+3$. This function is of class $C^k$ for $k<\sigma$, and in general not better. With $L=l_j$ the left side in (b) is $L^{-2\sigma}$, and the right side is at most $CL^{C_d}\sum_{i>j}l_i^{1-\sigma}\le CL^{C_d+3(1-\sigma)}$. For large $j$ this is a contradiction. So $V_\varphi$ is not constant.
More generally, if a solution of class $C^k$ has no components with degrees in $(L,L')$, then $\sup|\varphi_L|^2\le C\,L^{C_d}(L')^{C-k}\|\varphi\|_{C^k}^2$.

**Ledger.** Theorem 32 [proved, (c) given Lemma 18 of [A4]].

## 1. Proof

(a) Let $p_L$ be the restriction of the harmonic homogeneous polynomial $\Phi$ of degree $L$. $V_p$ is a spherical polynomial of degree at most $2L$ (the integrals over $C_u$ of $(\partial_up)^2$ and of $\partial_up$ are polynomials in $u$ of degree at most $2+2(L-1)$ and $1+(L-1)$); let $W$ be the harmonic homogeneous polynomial whose restriction is the component of $V_p$ in $H_{2L}$. Let $\nu=e_1-ie_d$, $S=S^{d-1}\cap e_d^\perp$, $a_t$ as in [A2, 1.1], $k\in SO(d)$. The proof of Lemma 4 of [A2] gives, as $t\to\infty$,
$$\mathcal V_p(ka_t)=-L^2\beta_L(e^t/2)^{2L}\Phi(k\nu)^2+O(e^{(2L-1)t}),\qquad\beta_L=\int_Sx_1^{2L-2}d\sigma-\frac1{|S|}\Big(\int_Sx_1^{L-1}d\sigma\Big)^2 .$$
Also $\mathcal V_p(ka_t)=V_p(ka_te_d)$ (both sides are holomorphic in the group element and agree on $SO(d)$), and $a_te_d=\frac{e^t}2\,i\nu+O(e^{-t})$; so $\mathcal V_p(ka_t)=(e^t/2)^{2L}i^{2L}W(k\nu)+O(e^{(2L-1)t})$, and $i^{2L}=-1$ for odd $L$. Hence
$$W(k\nu)=L^2\beta_L\,\Phi(k\nu)^2\qquad\text{for all }k\in SO(d).\tag{1.1}$$
For a harmonic homogeneous polynomial $\Psi$ of degree $j$ we have
$$c\,(1+j)^{-d^2}\,2^j\sup_{S^{d-1}}|\Psi|\ \le\ \sup_{k\in SO(d)}|\Psi(k\nu)|\ \le\ 2^j\sup_{S^{d-1}}|\Psi| .\tag{1.2}$$
Second inequality: for $g\in SO(d)$, $\nu_g=ge_1-ige_2$, the Fourier coefficient $\frac1{2\pi}\int_0^{2\pi}\Psi(\cos\beta\,ge_1+\sin\beta\,ge_2)e^{-ij\beta}d\beta$ is $2^{-j}\Psi(\nu_g)$. First inequality: by (1.2) of [A2], $\Psi(x)=\frac1{2^jI_j}\int\Psi(\nu_g)(\overline{\nu_g}\cdot x)^jdg$ with $I_j\ge c(1+j)^{-d^2}$, and $|\overline{\nu_g}\cdot x|\le1$ for $x\in S^{d-1}$. (The vectors $k\nu$ and $\nu_g$ run through the same set.)

The important point is that on the null cone the supremum of $|\Phi^2|$ is the square of the supremum of $|\Phi|$. By (1.1) and (1.2)
$$2^{2L}\sup|W|\ \ge\ L^2\beta_L\sup_k|\Phi(k\nu)|^2\ \ge\ c\,L^2\beta_L(1+L)^{-2d^2}\,2^{2L}\,(\sup|p_L|)^2 .$$
$\beta_L$ is $|S|$ times the variance of $x_1^{L-1}$ on $S$; it is positive for $L\ge3$, and $\int_Sx_1^{2L-2}\sim cL^{-(d-2)/2}$, $(\int_Sx_1^{L-1})^2\sim cL^{-(d-2)}$. So $\beta_L\ge cL^{-(d-2)/2}$ for all odd $L\ge3$. Finally, $W|_{S^{d-1}}$ is the projection of $V_p-\mathrm{const}$ to $H_{2L}$, so $\sup|W|\le\frac12\dim H_{2L}\,\operatorname{osc}V_p\le CL^{d-2}\operatorname{osc}V_p$. This proves (a).

(b) Let $\Lambda=\|\varphi\|_{C^1}$, $p\in\mathcal O_L$, $E=\|\varphi-p\|_{C^1}$. Projection to $H_L$ gives $\sup|\varphi_L-p_L|\le CL^{d-2}E$ and $\sup|\varphi_L|\le CL^{d-2}\Lambda$. If $E\ge\Lambda$, the claim follows from the second bound. Let $E\le\Lambda$. $V$ is a quadratic form in the first derivatives, so $|V_\varphi-V_p|\le C(\Lambda E+E^2)\le2C\Lambda E$, and as $V_\varphi$ is constant, $\operatorname{osc}V_p\le4C\Lambda E$. By (a) $\sup|\varphi_L|^2\le2\sup|p_L|^2+CL^{2(d-2)}E^2\le CL^{C}\Lambda E$.

(c) In the proof of Theorem 31 in [A6] it is shown that $\operatorname{osc}V_{f_o}\le CA^4s^3$ for $s\le s_0(A,d)$: Lemma 18 of [A4] with $k=0$ gives $\operatorname{osc}V_f\le CA^3s^3$; the even part satisfies $\|f_e\|_{C^1}\le CA^2s^2$; and $V_f=V_{f_o}+V_{f_e}$, because $\partial_uf_o$ is even and $\partial_uf_e$ is odd on $C_u$. Let $p\in\mathcal O_L$, $E=\|f_o-p\|_{C^1}$. If $E\ge s$, the claim is trivial. If $E\le s$, then $\operatorname{osc}V_p\le CA^4s^3+CAsE$, and we conclude as in (b). $\square$

## 2. Remarks

1. Check of (1.1): for $\Phi(x)=(\mu\cdot x)^L$, $\mu\in\mathbb C^d$, $\mu\cdot\mu=0$, the projection $\mu'$ of $\mu$ to $u^\perp$ has $\mu'\cdot\mu'=-(\mu\cdot u)^2$, and $\int_{C_u}(\mu'\cdot\theta)^{2j}d\theta=(\mu'\cdot\mu')^j\int_Sx_1^{2j}d\sigma$; so $V_\Phi(u)=L^2\beta_L(\mu\cdot u)^{2L}$ exactly ($V$ extended as a complex quadratic form).
2. (b) holds for *every* $L$ and every $C^1$ solution. It does not exclude, for example, sequences $\sup|\varphi_L|\approx e^{-\rho L}$ or $L^{-\sigma}$ without gaps.

## 3. Steps that an auditor should attack

(1) The identity (1.1) and its sign. (2) (1.2). (3) In (c): the parity argument and the use of Lemma 18 of [A4]. **[Note of 30 December 2026, audit issue 1: by the paper `constant-maximal-sections-analytic`, Proposition 6.15 and (6.5), the $C^{12}$ norm in (c) can be replaced by the $C^2$ norm; the proof is the same. The hypothesis in (b) that $\varphi$ is orthogonal to the linear functions is not needed.]**

## 4. Proposed sentence for the sheet

> Let $\varphi$ be a $C^1$ solution of the second-order equation without linear part. For every $L$ its component $\varphi_L$ of degree $L$ satisfies $\sup|\varphi_L|^2\le C_dL^{C_d}\|\varphi\|_{C^1}\operatorname{dist}_{C^1}(\varphi,\mathcal O_L)$. So functions with large gaps in the spectrum are not solutions, also if they have only finitely many derivatives, for example $\sum_jl_j^{-\sigma}Y_{l_j}$ with $l_{j+1}\ge l_j^3$ and $\sigma\ge\sigma_d$.
