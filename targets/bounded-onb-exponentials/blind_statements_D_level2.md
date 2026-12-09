# Blind statements D, level 2 — bounded-onb-exponentials (N187)

Level 2 for R2 and R3 of `blind_statements_D.md` (R1 and R4 were reconstructed at level 1). Below are the STATEMENTS (no proofs) of the
key lemmas of the construction, in the notation of the paper `paper/bounded-onb-exponentials/main.tex` (version 2): the semicircle
weight W_L, the Chebyshev functions U_k, the remainder space V = (I − Π)(e_D·P_{m−1}) expressed in the U_k-basis, the one-point
remainder coefficients γ_k(Λ) of the paper (Λ = 0.62·D in the 'below' regime R0 with L = 1.24, D ≤ 1.17(n+1)), q_ν = J_{ν+1}(Λ)/J_ν(Λ),
and the constants θ, ρ, r, c′, c″, β, κ, b_L as in the paper's Theorem D / Lemma 3.3 set-up (where a constant is not defined in the
paper, treat its stated value as part of the claim). Task: prove each lemma (or find an error), and then deduce R2 (m = 3, all n, D)
and R3 (every fixed m, all n, D; the 'above' regime may use R4, the remaining finitely many n the trivial bound √(n+m)).

**Lemma S.**  Let $\Lambda\ne0$.

(a) For every polynomial $p$ and $k\ge0$: $\langle pE,U_k\rangle_\mu=[p(-i\partial_\Lambda)\gamma_k](\Lambda)$.
Hence $X_{kl}=[U_l(-i\partial_\Lambda)\gamma_k](\Lambda)$.

(b) For $k\ge n$, the coefficient sequences $(\langle v,U_k\rangle)_{k\ge n}$ of $v\in V$ are exactly the sequences
$\bigl(\sum_{j<m}b_j\,\partial_\Lambda^j\gamma_k\bigr)_{k\ge n}$, $b\in\mathbb C^m$.

(c) If $J_{k+1}(\Lambda)\ne0$, then $\partial_\Lambda\gamma_k=\sigma_k\gamma_k$ with
$\sigma_k=\frac k\Lambda-q_{k+1}$ and $q_\nu=J_{\nu+1}(\Lambda)/J_\nu(\Lambda)$. Hence
$\partial^j_\Lambda\gamma_k=\gamma_kY_j(\sigma_k,\partial\sigma_k,\dots,\partial^{j-1}\sigma_k)$ with the complete
Bell polynomials $Y_0=1$, $Y_1=\sigma$, $Y_2=\sigma^2+\sigma'$, $Y_3=\sigma^3+3\sigma\sigma'+\sigma''$. In particular
$$X_{k1}=-2i\sigma_k\gamma_k,\qquad X_{k2}=-4\partial^2_\Lambda\gamma_k-\gamma_k .$$

(d) If moreover $J_{k+2}(\Lambda)\ne0$, then $\partial_\Lambda\sigma_k=-\varepsilon_k$ with
$\varepsilon_k=\frac k{\Lambda^2}+\frac{q_{k+1}}\Lambda+q_{k+1}d_{k+1}$ and $d_\nu=q_\nu-q_{\nu+1}$.

**Lemma R1.**  For all $j\ge n+1$:

(a) $0<d_j\le c'\Lambda/((j+1)(j+2))$. Hence, for $k\ge n$,
$\Delta_k:=\sigma_{k+1}-\sigma_k=1/\Lambda+d_{k+1}\in[1/\Lambda,(1+c_\Delta)/\Lambda]$ with $c_\Delta=c'\theta^2$.

(b) $0<e_j:=d_j-d_{j+1}\le c''\Lambda/((j+1)(j+2)(j+3))$, with
$c''=(2+c'\theta^2)(4+2c'\theta^2)\beta^{-3}/(1-\kappa)$.

**Lemma H.**  In R0 with $L=1.24$, suppose there are $v^{(i)}\in V$ ($i<m$) whose coefficient vectors
satisfy $v^{(i)}_{n+j}=\delta_{ij}$ ($j<m$) and $\sum_{k\ge n}|v^{(i)}_k|\le1+T_i$. Then every orthonormal basis of
$V$ is bounded on $I$ by $B_V=b_L\bigl(\sum_{i<m}(1+T_i)^2\bigr)^{1/2}$.

**Lemma E.**  For $k\ge n$, $-a_-/\Lambda^2\le\varepsilon_{k+1}-\varepsilon_k\le1/\Lambda^2$, with
$a_-=c'\theta^2+rc''\theta^3+c'^2\theta^4-1=0.160706$.

**Proposition HD$_3$.**  In the below regime with $n\ge2$, the dual vectors $v^{(i)}$ ($i=0,1,2$) of
Lemma H exist and satisfy $T_0\le21.976$, $T_1\le91.913$ and $T_2\le96.472$.

**Lemma A (the Bessel ratio as an analytic function of the order).**  For complex $\mu,\Lambda'$ put
$a_j(\mu,\Lambda')=\Lambda'^2/(4(\mu+j)(\mu+j+1))$, $j\ge1$. For real $\mu_0\ge n+1$ let
$\mathcal D(\mu_0)=\{(\mu,\Lambda'):|\mu-\mu_0|\le\rho\mu_0,\ |\Lambda'-\Lambda|\le\rho\mu_0\}$.

(a) $|a_j|\le\frac14$ on $\mathcal D(\mu_0)$ for all $j\ge1$.

(b) The continued fraction
$$Q(\mu;\Lambda')=\cfrac{\Lambda'/(2(\mu+1))}{1-\cfrac{a_1}{1-\cfrac{a_2}{1-\cdots}}}$$
converges uniformly on $\mathcal D(\mu_0)$ to an analytic function with $|Q|\le|\Lambda'|/|\mu+1|<1$.

(c) For real $\mu\ge n+1$ and real $0<\Lambda'\le\theta(n+1)$:
$Q(\mu;\Lambda')=J_{\mu+1}(\Lambda')/J_\mu(\Lambda')$, $0<Q\le r$, and
$Q(\mu;\Lambda')=\Lambda'/(2(\mu+1)-\Lambda'Q(\mu+1;\Lambda'))$.

**Lemma T (the node function).**  For real $\nu\ge n$ let $\tau(\nu)=\nu-\Lambda Q(\nu+1;\Lambda)$. Then
$\tau(k)=\Lambda\sigma_k$ for integers $k\ge n$, $\tau$ is real-analytic, and

(a) $1\le\tau'\le1+c_\Delta$, where $c_\Delta=2r^2/(1-r^2)=c'\theta^2=0.4528$;

(b) $|\tau^{(l)}(\nu)|\le l!\,\theta\rho^{-l}(\nu+1)^{1-l}$ for $l\ge2$.

So $\tau$ is an increasing bijection $[n,\infty)\to[\tau(n),\infty)$. Its inverse $\nu(x)$ satisfies
$(1+c_\Delta)^{-1}\le\nu'\le1$ and $|\nu^{(l)}(x)|\le C_l(\nu(x)+1)^{1-l}$.

**Lemma Z (Bell corrections).**  For $j\ge0$ and integers $k\ge n$ let
$\mathcal Y_j(k)=\Lambda^jY_j(\sigma_k,\partial_\Lambda\sigma_k,\dots,\partial_\Lambda^{j-1}\sigma_k)$. Then
$\partial_\Lambda^j\gamma_k=\Lambda^{-j}\gamma_k\mathcal Y_j(k)$ (Lemma S(c)). There are real-analytic functions
$\zeta_j$ on $[n,\infty)$ with
$$\mathcal Y_j(k)=\tau(k)^j+\zeta_j(k)\quad(k\ge n),\qquad\bigl|(\zeta_j\circ\nu)^{(l)}(x)\bigr|\le C_{j,l}\,(\nu(x)+1)^{j-1-l}\quad(x\ge\tau(n),\ l\ge0).\tag{6.4}$$

**Proposition HD$_m$.**  For every $m\ge1$ there are $N(m)$ and $T(m)$ such
that, for $n\ge N(m)$ and $0<\Lambda\le\theta(n+1)$, every $w\in V$ satisfies
$$\sum_{k\ge n+m}|w_k|\le T(m)\max_{n\le k<n+m}|w_k| .$$
Hence the dual vectors of Lemma H exist with $T_i\le T(m)$, and every orthonormal basis of $V$ is bounded on $I$ by
$b_{1.24}\sqrt m\,(1+T(m))$.
