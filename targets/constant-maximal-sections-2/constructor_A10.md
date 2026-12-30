Curated by Paata Ivanisvili

# N110: Lemma V for real-analytic functions is equivalent to a subexponential bound for polynomials

Problem id: N110. Constructor A, tenth file (short), Wednesday 30 December 2026, 2:10 AM PT. It uses Section 1 and Lemmas 2–4 of `constructor_A2.md` ([A2]).

**Status: PARTIAL for N110.** The statement "an odd real-analytic function with constant $V_\varphi$ is linear" is open for functions with a small radius of analyticity. Here it is shown to be *equivalent* to a statement on spherical polynomials: the smallest oscillation $\kappa_L$ of $V_p$ over the normalized odd polynomials of degree $\le L$ is $e^{-o(L)}$. More precisely, the exponential rate of $\kappa_L$ is between $\rho_*$ and $2\rho_*$, where $\rho_*$ is the largest radius of analyticity of a nonlinear solution.

## 0. Claims

$d\ge3$; $V_\varphi$, $H_k$, $Q_\rho$, $M_\varphi(t)=\max\{|\varphi(z)|:t(z)\le t\}$, $N_\varphi$ (the right derivative of $\log M_\varphi$) as in [A2]; $\mathcal O_L=\bigoplus_{3\le k\le L,\,k\text{ odd}}H_k$. A *solution on $Q_\rho$* is a real odd function $\varphi\ne0$ on $S^{d-1}$ that is orthogonal to the linear functions, holomorphic on $Q_\rho$, with $V_\varphi$ constant. Let
$$\kappa_L=\min\{\operatorname{osc}V_p:\ p\in\mathcal O_L\text{ real},\ \sup|p|=1\},\qquad\rho_*=\sup\{\rho>0:\text{ there is a solution on }Q_\rho\}$$
($\rho_*=0$ if there is none). $\kappa_L>0$ by [A2, Lemma 4], and $\rho_*\le\rho_d<\infty$ by [A2, Theorem 1].

> **Theorem 43.** For every $d\ge3$
> $$\rho_*\ \le\ \liminf_{L\to\infty}\Big(-\frac1L\log\kappa_L\Big)\ \le\ \limsup_{L\to\infty}\Big(-\frac1L\log\kappa_L\Big)\ \le\ 2\rho_* .$$
> In particular, every real-analytic odd function with constant $V_\varphi$ is linear if and only if $\kappa_L=e^{-o(L)}$ for $L\to\infty$.

> **Theorem 44 (a priori bound).** For $0<t<\rho$ there is $C=C(t,\rho,d)$ such that every solution $\varphi$ on $Q_\rho$ satisfies $M_\varphi(t)\le C\sup_{S^{d-1}}|\varphi|$. So the solutions on $Q_\rho$ with $\sup|\varphi|=1$ form a normal family on $Q_\rho$, and every limit is again a solution on $Q_\rho$; if $\rho_*>0$, there is a solution on $Q_{\rho_*}$.

> **Corollary 45.** Let $\rho>\rho_*$. There is $c=c(\rho,d)>0$ such that every real odd $C^1$ function $\varphi\ne0$ that is orthogonal to the linear functions, with $V_\varphi$ constant, satisfies $\inf_{p\in\mathcal O_L}\|\varphi-p\|_{C^1}\ge c\,e^{-2\rho L}\,(\sup|\varphi|)^2/\|\varphi\|_{C^1}$ for all $L\ge3$. If Lemma V holds for real-analytic functions, this is true for every $\rho>0$.

**Ledger.** All [proved, given [A2]]. The constants are not effective, because [A2, Lemma 3] is proved by compactness.

## 1. The basic estimate

**Lemma 46.** *Let $0<t<r$. There is $N_*=N_*(t,r,d)$ with the following property. Let $\psi\ne0$ be real and odd on $S^{d-1}$, holomorphic on $Q_r$, and suppose that there is a constant $c\ge0$, $c\le\sup_{S^{d-1}}V_\psi$, with $|\mathcal V_\psi(g)-c|\le(\sup_{S^{d-1}}|\psi|)^2$ for all $g\in G$ with $d(g)<r$. Then $N_\psi(t)\le N_*$, and $M_\psi(t)\le e^{tN_*}\sup|\psi|$.*

*Proof.* Let $\kappa_0=\min(1,r-t)$, let $c_1,N_3$ be the numbers of [A2, Lemma 3] for $t_1=t$, let $B=1+(|S|t^{-2}+1)/c_1$, and $N_*=\max(1,N_3,N_4(B,\kappa_0,d))$ with $N_4$ from [A2, Lemma 2]. Suppose $N_\psi(t)>N_*$. [A2, Lemma 2] with $L=\log M_\psi$ on $[t,t+\kappa_0)$ gives a radius $t'\in[t,t+\kappa_0/2]$ that is good for $N_\psi$, with $N_\psi(t')^{3-d/2}M_\psi(t')^2\ge B\,M_\psi(t)^2$.
By [A2, Lemma 3] there is $g$ with $d(g)=t'<r$ and $|\mathcal V_\psi(g)|\ge c_1BM_\psi(t)^2>(|S|t^{-2}+1)M_\psi(t)^2$. On the other hand, [A2, (1.4)] with $g=1$, $\delta=t$ gives $c\le\sup V_\psi\le|S|t^{-2}M_\psi(t)^2$, so $|\mathcal V_\psi(g)|\le c+(\sup|\psi|)^2\le(|S|t^{-2}+1)M_\psi(t)^2$, a contradiction. The second claim follows from the convexity of $\log M_\psi$. $\square$

*Proof of Theorem 44.* For a solution on $Q_\rho$ with $V_\varphi=c$ we have $\mathcal V_\varphi=c$ on $\{d(g)<\rho\}$ ([A2, 1.5]). Apply Lemma 46 with $r=\rho$. So the solutions with $\sup|\varphi|=1$ are locally bounded on $Q_\rho$. If $\varphi_j\to\varphi$ locally uniformly on $Q_\rho$, then $\varphi$ is real, odd, orthogonal to the linear functions, $\sup|\varphi|=1$, and $V_\varphi=\lim V_{\varphi_j}$ is constant. If $\rho_*>0$, take solutions $\varphi_j$ on $Q_{\rho_j}$, $\rho_j\uparrow\rho_*$, $\sup|\varphi_j|=1$; a diagonal sequence converges locally uniformly on $Q_{\rho_*}$ to a solution. $\square$

## 2. Proof of Theorem 43

*The first inequality.* Let $\varphi$ be a solution on $Q_\rho$, $\sup|\varphi|=1$, $0<t'<t<\rho$, and let $p$ be the sum of its components of degree $\le L$. By [A2, (1.1)] $\|\varphi-p\|_{C^1}\le C\sum_{k>L}(1+k)^{A_d}e^{-kt}M_\varphi(t)\le C'e^{-t'L}$. So for large $L$ $\sup|p|\ge\frac12$, and as $V$ is a quadratic form in the first derivatives and $V_\varphi$ is constant, $\operatorname{osc}V_p\le C''e^{-t'L}$. Hence $\kappa_L\le4C''e^{-t'L}$, and $\liminf(-\frac1L\log\kappa_L)\ge t'$. Let $t'\to\rho$ and $\rho\to\rho_*$. **[Note of 30 December 2026, audit issue 1: if $\rho_*=0$, the inequality is trivial, since $\kappa_L\le\kappa_3$.]**

*The last inequality.* Let $0<r<\frac12\limsup(-\frac1L\log\kappa_L)$. There are $L_j\to\infty$ with $\kappa_{L_j}\le e^{-2rL_j}$. Let $p_j\in\mathcal O_{L_j}$ be real with $\sup|p_j|=1$ and $\eta_j=\operatorname{osc}V_{p_j}=\kappa_{L_j}$, $c_j=\min V_{p_j}$. $V_{p_j}-c_j$ is a spherical polynomial of degree at most $2L_j$ with values in $[0,\eta_j]$; on every great circle it is a trigonometric polynomial of degree at most $2L_j$, so $|V_{p_j}(z)-c_j|\le\eta_je^{2L_jt(z)}$ on $Q$. As $\mathcal V_{p_j}(g)=V_{p_j}(ge_d)$ and $t(ge_d)\le d(g)$,
$$|\mathcal V_{p_j}(g)-c_j|\le e^{-2rL_j}e^{2L_jd(g)}\le1=(\sup|p_j|)^2\qquad\text{for }d(g)<r .$$
By Lemma 46 the functions $p_j$ are locally bounded on $Q_r$. A subsequence converges locally uniformly on $Q_r$ to a function $\varphi$, which is real, odd, orthogonal to the linear functions, with $\sup|\varphi|=1$; and $\operatorname{osc}V_\varphi=\lim\eta_j=0$. So $\varphi$ is a solution on $Q_r$, and $\rho_*\ge r$. $\square$

*Proof of Corollary 45.* By Theorem 43 $\kappa_L\ge c\,e^{-2\rho L}$ for all $L\ge3$ with some $c>0$. As in the proof of Theorem 30 in `constructor_A6.md`: let $s=\sup|\varphi|$, $\Lambda=\|\varphi\|_{C^1}$, $p\in\mathcal O_L$, $E=\|\varphi-p\|_{C^1}$. If $E>\frac s2$, then $E\ge\frac{s^2}{2\Lambda}$. If $E\le\frac s2$, then $\sup|p|\ge\frac s2$ and $\kappa_L\frac{s^2}4\le\operatorname{osc}V_p\le C\Lambda E$. $\square$

## 3. Remarks

1. For $C^\infty$ functions one direction is clear: if $\kappa_L\ge cL^{-C}$ for all $L$ and some $C$, then every odd $C^\infty$ function with constant $V_\varphi$ is linear (apply the inequality to the partial sums). By `constructor_A4.md`, Theorem 14, $\kappa_L\to0$ after normalization by the mean of $V_p$, so some loss is unavoidable. **[Note of 30 December 2026, audit issue 2: this means that the minimum over $p\in\mathcal O_L$ of $\operatorname{osc}V_p$ divided by the mean of $V_p$ tends to $0$. For $\kappa_L\to0$ see Proposition 48 in `constructor_A11.md`.]**
2. *Numerical data* [numerical, not used]. The best odd polynomials found for $d=3$, $L\le39$ (`log_A.md`, items 14 and 46), have an $L^2$ oscillation of $V_p$ relative to its mean of about $\frac2L$. There is no sign of an exponential decay, that is, no sign of a solution with $\rho_*>0$.
3. Theorem 44 shows that the set of all solutions on $Q_\rho$ is a locally compact cone on which $SO(d)$ acts; if it is not empty, it contains a solution with the largest possible radius. We could not derive a contradiction from this.

## 4. Steps that an auditor should attack

(1) Lemma 46: the constants of [A2, Lemma 3] for $t_1=t$, the use of (1.4) with $\delta=t$, and that $t'+K/N<r$ is contained in "good" ([A2, Lemma 1]: the interval lies in $[t,t+\kappa_0)$). (2) The bound for $V_{p_j}$ on $Q_r$. (3) In the first inequality: the loss from $t$ to $t'$.

## 5. Proposed sentence for the sheet

> Let $\kappa_L$ be the smallest oscillation of $V_p$ over the odd spherical polynomials $p$ of degree $\le L$ without linear part, $\sup|p|=1$. Then Lemma V for real-analytic functions is equivalent to $\kappa_L=e^{-o(L)}$; the exponential rate of $\kappa_L$ lies between $\rho_*$ and $2\rho_*$, where $\rho_*$ is the largest $\rho$ for which there is a nonlinear solution on $Q_\rho$.
