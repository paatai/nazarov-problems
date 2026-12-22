Curated by Paata Ivanisvili

# Constant projections and constant maximal sections on almost all directions, in every dimension $d\ge3$

Problem id: N110. Third report of Constructor A, 22 December 2026, 11:20–12:05 PT. It continues `constructor_A2.md` (cited as [A2], md5 4e6fb612d4a3fa2815ff8188c901de4b), which is not changed and whose notation and lemmas are used.

**Status: PARTIAL (the weakened form of the question, now in every dimension; the question itself stays open).** [A2] treats $3\le d\le6$, where the second-order equation has a solution $g$ for which $W=g-\bar g$ has no zero on $(0,1)$. For $d\ge7$ we do not know this. Here we let $W$ change its sign many times, on very short intervals which are left out. This costs a set of directions of small measure and works in every dimension.
Not claimed: that for $d\ge7$ the set of good directions can be $\{a_0\le|\langle u,e\rangle|\le a_1\}$; anything about N110 itself or Lemma V. The bodies are bodies of revolution, so this is not a step towards a counterexample.

## 1. Claims

> **Theorem 4.** Let $d\ge3$, $e\in S^{d-1}$, $\delta>0$, and let $\mathcal W$ be a neighbourhood of $1$ in $C^\infty(S^{d-1})$. There are a closed set $\mathcal D\subset S^{d-1}$, invariant under all $T\in O(d)$ with $Te=\pm e$, whose complement has measure less than $\delta$, and a number $\delta'>0$ such that for every $c_1\in(\kappa_{d-1}-\delta',\kappa_{d-1})$ there is a convex body of revolution $K\subset\mathbb R^d$ with the axis $\mathbb Re$ and $C^\infty$ boundary of positive curvature, not a ball, with $h_K\in\mathcal W$,
> $$P_K=\kappa_{d-1}\ \text{ on }S^{d-1},\qquad M_K=c_1\ \text{ on }\mathcal D .$$

> **Theorem 5 (all dimensions of sections and projections).** Let $2\le k<n$ and $\delta>0$. There are a convex body $K\subset\mathbb R^n$ with $C^\infty$ boundary of positive curvature, not a ball, and constants $c_1<c_2$ such that $\mathrm{vol}_k(K|H)=c_2$ for all $k$-dimensional subspaces $H\subset\mathbb R^n$ and $\max_x\mathrm{vol}_k(K\cap(H+x))=c_1$ for all $H$ outside a set of measure less than $\delta$ in the Grassmannian (invariant probability measure).

**Ledger.** Theorems 4, 5, Proposition 10, Lemma 11 [proved], given the lemmas of [A2]. The effect used in Section 3 ($\Gamma$ tends to $0$ if the sign of $W$ alternates quickly) was also seen numerically for $d=8,12$ (`code_A3/sign_changes.py`) [numerical, not used].

For $3\le d\le6$ Theorem 4 follows from [A2, Theorem 1], with $\mathcal D=\{a_0\le|\langle u,e\rangle|\le a_1\}$. So let $d\ge7$ from now on.

## 2. Theorem 2 of [A2] for finitely many intervals

**Proposition 10.** Let $d\ge3$, and let $I_j=[S_j^-,S_j^+]$, $1\le j\le J$, be disjoint intervals in $(0,1)$, in increasing order. Let $g_0\in C^\infty[0,1]$ be constant near $0$ and satisfy (1.1) of [A2] for all $S\in I_1\cup\dots\cup I_J$. Then the conclusion of [A2, Theorem 2] holds for all $u$ with $\sqrt{1-\langle u,e\rangle^2}\in I_1\cup\dots\cup I_J$.

*Proof.* $W_0$ has a constant sign on each $I_j$; the signs may be different. Choose $\delta_0>0$ such that the intervals $[S_j^--4\delta_0,S_j^++4\delta_0]$ are disjoint, contained in $(0,1)$, and $W_0\ne0$ on them. In [A2, Section 4] put $x_*=(S_1^--4\delta_0)^2$, $x^*=(S_J^++4\delta_0)^2$, $y_1=S_1^--3\delta_0$, $\chi=1$ on $[S_1^--2\delta_0,S_J^++2\delta_0]$ with support in $(S_1^--3\delta_0,S_J^++3\delta_0)$, $\Omega=\bigcup\Omega_j$, $\Omega_j=((S_j^-)^2,(S_j^+)^2)$. Lemma 3 of [A2] does not change. We have to construct the right inverse of [A2, Lemma 4]. Write
$$\mathcal L_\varepsilon E=\frac{2m\kappa x^{\frac{3-d}2}}\varepsilon\big[\mathcal J_{-\varepsilon}E-\mathcal J_\varepsilon E\big]=-2m\kappa x^{\frac{3-d}2}\int_{-1}^1(\partial_\varepsilon\mathcal J_\varepsilon E)\big|_{\varepsilon\to\rho\varepsilon}\,d\rho .$$
The second form shows $\|\mathcal L_\varepsilon E\|_k\le C_k(\|E\|_{k+1}+\|v\|_{k+r}\|E\|_1)$ on $[x_*,(S_J^++\delta_0)^2]$, uniformly in $\varepsilon\in(0,\varepsilon_1)$.
Let $f\in C^\infty(\overline\Omega)$ and $E^{(0)}=0$. Suppose that $E^{(j-1)}\in C^\infty[0,S_J^++2\delta_0]$ vanishes on $[0,S_1^--2\delta_0]$ and that $\mathcal L_\varepsilon E^{(j-1)}=f$ on $\Omega_i$ for all $i<j$. The proof of [A2, Lemma 4] for the interval $I_j$ gives $E_j\in C^\infty[0,S_j^++2\delta_0]$ with $E_j=0$ on $[0,S_j^--2\delta_0]$ and $\mathcal L_\varepsilon E_j=f-\mathcal L_\varepsilon E^{(j-1)}$ on $\Omega_j$. (If $W_0<0$ on $I_j$, then $y(\varepsilon;x)-y(-\varepsilon;x)\ge c_1\varepsilon$; exchange the roles of $\varepsilon$ and $-\varepsilon$ in that proof, so $z=y(\varepsilon;x)$, $T(z)=y(-\varepsilon;x)$.)
Extend $E_j$ to $[0,S_J^++2\delta_0]$ by a fixed linear extension operator and put $E^{(j)}=E^{(j-1)}+E_j$. For $i<j$ and $x\in\Omega_i$ we have $y(\pm\varepsilon;x)\le S_i^++\delta_0<S_j^--2\delta_0$, so $\mathcal L_\varepsilon E_j=0$ on $\Omega_i$. After $J$ steps let $V_\varepsilon(v)f$ be the extension of $D^{m+1}E^{(J)}$ to a function in $C_c^\infty(\mathbb R)$, as in [A2]. It is a composition of finitely many maps with tame estimates that are uniform in $\varepsilon$; so (4.2) of [A2] holds, with $\|f\|_r$ instead of $\|f\|_0$, which is sufficient in [A2, Section 5]. The rest of the proof ([A2, Section 5]) does not change: in the Nash–Moser theorem only the norms of $H^s(\Omega)$ are used, and $\Omega$ may be a finite union of intervals (see `supplement_A2.md`). $\square$

## 3. The second-order equation with changes of sign

**Notation.** Let $d\ge7$, $q=(1-S^2)^{-1}$, $\theta=S\frac d{dS}$, and let $\mathcal A_j$, $\mathcal B$, $\mathfrak k$ be as in [A2, Sections 6, 7]. Let $j_0\in\{3,4\}$ have the parity of $d$, $\beta=\frac{d-j_0}2$, $r_i=d-3-2i$. For a bounded measurable $g$ on $(0,b)$ let
$$x_i=\mathcal A_{d-2i}g\ (0\le i\le\beta),\qquad\bar g=x_0,\qquad W=g-\bar g,\qquad\mathcal V_d(g)=\mathcal A_d(g^2)-\bar g^2;\qquad\theta x_i=r_i(x_{i+1}-x_i)\ (i<\beta)\tag{3.1}$$
by (7.1) of [A2]. So $x_i$, $i<\beta$, is Lipschitz continuous as a function of $\log S$. Let $\mathcal B_d=\mathcal B_{j_0}\prod_{i<\beta}(1+\frac\theta{r_i})$ with $\mathcal B_4=1+\theta$, $\mathcal B_3=\mathcal B$. As in [A2], $\mathcal B_d\mathcal A_d=\mathrm{id}$ on smooth functions, $\mathcal B_d$ is injective on smooth functions that vanish near $0$, and hence $\mathcal A_d\mathcal B_dh=h$ for smooth $h$ that vanish near $0$.
"Piecewise smooth" means: bounded, constant near $0$, and smooth outside a finite set of jump points.

**(a) The functional $\Gamma$.** For a constant $c$ we have $\prod_{i<\beta}(1+\frac\theta{r_i})(x_0-c)^2=\mathcal P(x-c)$ with a quadratic form
$$\mathcal P(y)=2y_0y_\beta+\mathcal P_1(y_0,\dots,y_{\beta-1}).\tag{3.2}$$
(Induction: $(1+\frac\theta{r_0})y_0^2=2y_0y_1-y_0^2$, and $(1+\frac\theta{r_k})(2y_0y_k)=2y_0y_{k+1}+\frac{2r_0}{r_k}(y_1-y_0)y_k$.) For bounded $g$ and $c=x_0(S)$ let
$$\Gamma[g](S)=\begin{cases}\big[(1+\theta)\mathcal P(x-c)\big](S)&(d\text{ even}),\\[2pt]\mathcal P(x(S)-c)+\int_0^1\big[\mathcal P(x(S)-c)-\mathcal P(x(S\tau)-c)\big]\mathfrak k'(\tau)\,d\tau&(d\text{ odd}).\end{cases}$$
For even $d$ this is a quadratic form in $x_i(S)-x_0(S)$, $1\le i\le\beta$: the derivative $\theta x_\beta=g-x_\beta$ is multiplied by $2(x_0-c)=0$. For odd $d$ and $|g|\le M$ the bracket is $O(M^2|\log\tau|)$, by (3.2), because $x_i$, $i<\beta$, is Lipschitz and $x_0(S\tau)-c=O(M|\log\tau|)$. So the integral converges absolutely ($\mathfrak k'\sim(1-\tau)^{-3/2}$ at $1$, $\mathfrak k'\sim\tau$ at $0$).

**(b) An identity.** For bounded measurable $g$ that are constant near $0$
$$\mathcal V_d(g)=\mathcal A_d\big(W^2-\Gamma[g]\big).\tag{3.3}$$
For smooth $g$, constant near $0$: $\Gamma[g](S)=\mathcal B_d[(x_0-c)^2](S)$, so $\mathcal B_d\mathcal V_d(g)=W^2-\Gamma[g]$ as in [A2, Section 7], and we apply $\mathcal A_d$ ($\mathcal V_d(g)$ vanishes near $0$). In general take smooth $g_\nu$, uniformly bounded, equal to $g$ near $0$, $g_\nu\to g$ almost everywhere. Then the functions $x_i$ converge locally uniformly, $\Gamma[g_\nu]\to\Gamma[g]$ pointwise and boundedly by dominated convergence, and (3.3) passes to the limit.

**(c) Volterra equations.** Let $s$ be $\pm1$ and constant between finitely many points, and let $Q$ be a bounded function. Consider
$$g=\bar g+s\sqrt{Q+\Gamma[g]}\tag{3.4}$$
to the right of a point $b_0$, for given $g$ on $(0,b_0]$. If $g_1=g_2$ on $(0,b]$ and $|g_i|\le M$, then on $(0,b+\eta]$ the averages $x_i$ of $g_1$ and $g_2$ differ by at most $C\sqrt\eta\,\|g_1-g_2\|_\infty$, and $|\Gamma[g_1]-\Gamma[g_2]|\le C_M\eta^{1/4}\|g_1-g_2\|_\infty$ (for odd $d$ the difference of the brackets is bilinear in $g_1-g_2$, $g_1+g_2$ and at most $C_M\min(|\log\tau|,\sqrt\eta)\|g_1-g_2\|_\infty$). So the solution can be continued uniquely as long as $g$ stays bounded and $Q+\Gamma[g]\ge\frac14$.
If $Q$ is smooth and $s$ constant near some $S$, then the solution is smooth near $S$: $\Gamma$ gains almost half a derivative, since for odd $d$, by $\mathcal P(x-c)=\mathcal P(x)-2cx_\beta+c^2$, $\mathcal Bx_\beta=g$ and (3.2),
$$\Gamma[g](S)=x_0^2+\mathcal B[\mathcal P_1(x)]+2\int_0^1\big(x_0(S)-x_0(S\tau)\big)x_\beta(S\tau)\,\mathfrak k'(\tau)\,d\tau ,$$
and jumps of $g$ at a positive distance to the left of $S$ give smooth contributions.

**Lemma 11.** Let $0<S_0<S_1<1$ and $\delta_1>0$. There are a function $g_0\in C^\infty[0,1]$, constant near $0$, and finitely many disjoint closed intervals $I_1,\dots,I_J\subset[S_0,S_1]$ with $|[S_0,S_1]\setminus\bigcup I_j|<\delta_1$ such that (1.1) of [A2] holds on $I_1\cup\dots\cup I_J$.

*Proof.* Fix $S_1'\in(S_1,1)$ and $\sigma=\frac12S_0$. Let $a=\sqrt{\mathcal B_dq}$. By [A2, Section 7] $\mathcal B_dq=\sum S^{2n}/\mu_{2n}$; so $a$ is smooth on $[0,1)$, $a\ge1$, and $\mathcal A_d(a^2)=q$. $C$ denotes constants that do not depend on the number $h$ below.

*Step 1: a solution with jumps.* Let $h=\sigma/N$, $N\in\mathbb N$, $z_j=jh$, and $s^0=(-1)^j$ on $[z_j,z_{j+1})$. Put $g^0=1$ on $(0,h]$ and $g^0=s^0a$ on $(h,\sigma]$. Because of the alternating signs, for $S\le\sigma$
$$|x_i(S)|\le C\min\big(1,(h/S)^{1/2}\big),\quad0\le i\le\beta,\qquad|\Gamma[g^0](S)|\le C\min\big(1,(h/S)^{1/2}\big).\tag{3.5}$$
(The densities $\rho_{d-2i}$ are bounded and monotone except $\rho_3$, which is $O((1-t)^{-1/2})$; this gives the first bound. For odd $d$ the bracket in $\Gamma$ is $\le C\min(|\log\tau|,\frac h{S\tau})$, and $\int_0^1\min(|\log\tau|,\frac h{S\tau})\mathfrak k'd\tau\le C(h/S)^{1/2}$ for $S\ge h$.)
On $(0,\sigma]$ let $Q^0:=W^2-\Gamma[g^0]$. For $h<S\le\sigma$ we have $a^2-Q^0=2x_0g^0-x_0^2+\Gamma[g^0]$, so by (3.5) $\int_0^\sigma|a^2-Q^0|dz\le Ch^{1/2}$. Therefore $e_\sigma(S):=\mathcal A_d[(a^2-Q^0)1_{(0,\sigma]}](S)$ is smooth for $S>\sigma$, and for $S\ge\frac32\sigma$ all $|\theta^ke_\sigma|\le C_kh^{1/2}$. Let $\zeta$ be smooth, $\zeta=0$ for $S\le\frac32\sigma$, $\zeta=1$ for $S\ge S_0$, and
$$Q^0:=a^2+\mathcal B_d[\zeta e_\sigma]\quad\text{on }(\sigma,S_1'].$$
$Q^0$ is smooth there, $|Q^0-a^2|\le Ch^{1/2}$, and $q^0:=\mathcal A_dQ^0=q-e_\sigma+\zeta e_\sigma$ on $(\sigma,S_1']$. So
$$q^0\ \text{is smooth on }(\sigma,S_1'],\qquad q^0=q\ \text{on }[S_0,S_1'].\tag{3.6}$$
To the right of $\sigma$ let $g^0$ be the solution of (3.4) with $s=s^0$, $Q=Q^0$. Let $Y(S)=\max_i\sup_{[\sigma,S]}|x_i|$. As long as $Y\le1$ and $Q^0+\Gamma[g^0]\ge\frac14$, the argument for (3.5) gives $|\Gamma[g^0]|\le C(Y+h^{1/2})$ on $[\sigma,S]$ (for odd $d$ the bracket is $\le C\min(|\log\tau|,Y^2+\frac h{S\tau})$, and $\int_0^1\min(|\log\tau|,Y^2)\mathfrak k'd\tau\le CY$). So $|g^0-s^0a|\le|x_0|+|\sqrt{Q^0+\Gamma[g^0]}-a|\le C(Y+h^{1/2})$ on $(\sigma,S]$.
On the other hand the averages of the function which is $g^0$ on $(0,\sigma]$ and $s^0a$ on $(\sigma,S_1']$ are $O(h^{1/2})$ for $S\ge\sigma$. Hence
$$Y(S)\le Ch^{1/2}+C\int_\sigma^S\frac{Y(z)+h^{1/2}}{\sqrt{S-z}}\,dz,\qquad\text{so}\qquad Y(S)\le Ch^{1/2}.$$
Therefore, if $h$ is small, $g^0$ exists on $(0,S_1']$ and $W^2=Q^0+\Gamma[g^0]\ge\frac12$ on $(\sigma,S_1']$. By (3.3) $\mathcal V_d(g^0)=\mathcal A_dQ^0=q^0$ on $(\sigma,S_1']$. By (c) $g^0$ is piecewise smooth with the jump points $z_j$. We fix such an $h$; let $z_1<\dots<z_n$ be the jump points in $(0,S_1')$.

*Step 2: smoothing.* Let $0<\kappa'<\frac h8$ be fixed and let $0<\kappa<\frac{\kappa'}8$; $o(1)$ is a quantity that tends to $0$ if $\kappa\to0$ ($h,\kappa'$ fixed). We construct a smooth function $g=g_\kappa$ on $(0,S_1']$, bounded independently of $\kappa$, with
$$|g-g^0|\le o(1)\ \text{ outside }\bigcup_i(z_i-\kappa,z_i+\kappa).\tag{3.7}$$
On $(0,\sigma-\kappa]$ let $g=g^0$ outside the intervals $(z_i-\kappa,z_i+\kappa)$, $z_i<\sigma$, and a smooth bounded interpolation on these intervals. Suppose that $z_j\ge\sigma$ and that $g$ is constructed on $(0,z_j-\kappa]$. On $(z_j-\kappa,z_j+\kappa)$ let $g$ be a smooth bounded interpolation between $g$ and $g^0$, and on $[z_j+\kappa,z_j+\kappa']$ let $g=g^0$ (preliminary definition; $g$ will be changed to the right of $z_j+\frac12\kappa'$). Let $\zeta_j$ be smooth, $\zeta_j=0$ for $S\le z_j+\frac12\kappa'$, $\zeta_j=1$ for $S\ge z_j+\frac34\kappa'$, and
$$q_j=(1-\zeta_j)\mathcal V_d(g)+\zeta_jq^0\ \text{ on }(0,z_j+\kappa'],\qquad q_j=q^0\ \text{ on }[z_j+\kappa',S_1'],\qquad Q_j=\mathcal B_dq_j .$$
$q_j$ is smooth. *Claim: $|Q_j-Q^0|\le o(1)$ on $[z_j+\frac12\kappa',S_1']$.* The functions $g$ and $g^0$ are bounded and agree on $[z_j+\kappa,z_j+\kappa']$, and $g-g^0\to0$ almost everywhere on $(0,z_j)$. So for $S\in[z_j+\frac14\kappa',z_j+\kappa']$ the differences of $\mathcal A_i(g^2)$, $\mathcal A_i(g)$ and $\mathcal A_i((g^0)^2)$, $\mathcal A_i(g^0)$ are integrals over $z\le z_j+\kappa$ with smooth kernels; they are $o(1)$ in every $C^k$. So $\mathcal V_d(g)-q^0=o(1)$ in every $C^k$ on this interval, by $q^0=\mathcal V_d(g^0)$. We have $Q^0=\mathcal B_dq^0$ on $(\sigma,S_1']$, because $q^0=\mathcal A_dQ^0$ and $Q^0$ is smooth there. For even $d$ this proves the claim, because $\mathcal B_d$ is a differential operator.
For odd $d$ let $\Theta=\prod_{i<\beta}(1+\frac\theta{r_i})(q_j-q^0)$, where for $S\le z_j$ the function $q^0$ means $\mathcal V_d(g^0)$. On $(0,z_j+\frac12\kappa']$ it is the difference of the functions $\mathcal A_3(g^2)-\mathcal P(x)$ for $g$ and $g^0$, so it is $o(1)$ uniformly ($\mathcal A_3$ maps bounded functions which tend to $0$ in $L^1$ to functions that tend to $0$ uniformly; near $S=0$ the two functions are equal). On $[z_j+\frac14\kappa',S_1']$ it is $o(1)$ in $C^1$. So $Q_j-Q^0=\mathcal B\Theta=o(1)$ on $[z_j+\frac12\kappa',S_1']$ by (6.2) of [A2].

On $[z_j+\kappa,z_j+\frac12\kappa']$ we have $\mathcal B_d\mathcal V_d(g)=Q_j$, that is, $W^2=Q_j+\Gamma[g]$, and $W$ has the sign $s^0$ for small $\kappa$, because $W$ is $o(1)$-close to the corresponding function of $g^0$. So $g$ satisfies (3.4) with $s=s^0$, $Q=Q_j$ there. To the right of $z_j+\frac12\kappa'$ we now define $g$ as the solution of this equation, up to $z_{j+1}-\kappa$ (or up to $S_1'$ if $j=n$). Compare with $g^0$, which solves (3.4) with $Q^0$: the averages of $(g-g^0)1_{(0,z_j+\frac12\kappa']}$ are $o(1)$, so for $\Delta(S)=\sup|g-g^0|$ over $[z_j+\frac12\kappa',S]$ we get, as long as $\Delta\le1$,
$$\Delta(S)\le o(1)+C\int_{z_j}^S\frac{\Delta(z)}{(S-z)^{3/4}}\,dz ,$$
because the difference of the functions $\Gamma$ is bilinear in $g-g^0$, $g+g^0$, and by (c) the part of $g-g^0$ in $[z,S]$ contributes at most $C(S-z)^{1/4}$ times its maximum; decompose $[z_j,S]$ dyadically towards $S$ and use that $\Delta$ is nondecreasing. So $\Delta\le o(1)$, the solution exists up to $z_{j+1}-\kappa$, and (3.7) holds on $(0,z_{j+1}-\kappa]$. $g$ is smooth by (c).
Moreover $\mathcal B_d(\mathcal V_d(g)-q_j)=0$ to the right of $z_j+\frac12\kappa'$ and $\mathcal V_d(g)=q_j$ to the left; so $\mathcal V_d(g)=q_j$, and this is $q^0$ on $[z_j+\kappa',z_{j+1}-\kappa]$.

After finitely many steps $g$ is defined on $(0,S_1']$. It is constant near $0$, and for small $\kappa$ we have $|W|\ge\frac12$ and, by (3.6), $\mathcal V_d(g)=q$ on the intervals $[z_j+\kappa',z_{j+1}-\kappa']\cap[S_0,S_1]$. Let $g_0$ be a smooth function on $[0,1]$ with $g_0=g$ on $(0,S_1]$. The rest of $[S_0,S_1]$ has length at most $2n\kappa'$, and $\kappa'$ was arbitrary. $\square$

## 4. Proofs of Theorems 4 and 5

*Theorem 4, $d\ge7$.* The image of the surface measure of $S^{d-1}$ under $u\mapsto\sqrt{1-\langle u,e\rangle^2}$ is absolutely continuous. So we can choose $S_0,S_1,\delta_1$ such that for the intervals of Lemma 11 the closed set $\mathcal D=\{u:\sqrt{1-\langle u,e\rangle^2}\in\bigcup I_j\}$ has a complement of measure less than $\delta$. Apply Proposition 10, with $\varepsilon=(2(\kappa_{d-1}-c_1)/|S^{d-2}|)^{1/2}$. $K$ is not a ball because $M_K\ne P_K$ on $\mathcal D$. $\square$

*Theorem 5.* Let $d=k+1$ and let $K$ be the body of revolution in $\mathbb R^n$ with the meridian of a body $K_0\subset\mathbb R^d$ of Theorem 4. As in the proof of [A2, Theorem 3], $\mathrm{vol}_k(K|H)=c_2$ for all $H$, and $\max_x\mathrm{vol}_k(K\cap(H+x))=M_{K_0}(u)$ with $|\langle u,e\rangle|=\sin\angle(e,H)$. For a random $H$ the distribution of $\sin\angle(e,H)$ is absolutely continuous on $[0,1]$, so it is sufficient to choose the intervals $I_j$ (for $d\le6$ the numbers $a_0,a_1$) such that the Lebesgue measure of the exceptional set in $(0,1)$ is small. $\square$

## 5. Steps an auditor should attack hardest

1. (3.3) for functions with jumps, and the choice of $Q^0$ in Step 1 (that $\mathcal A_dQ^0=q$ on $[S_0,S_1']$).
2. The bound $|\Gamma|\le C(Y+h^{1/2})$ for odd $d$ and the Gronwall argument.
3. Step 2: the claim $Q_j-Q^0=o(1)$, and the order of the choices ($h$, then $\kappa'$, then $\kappa$).
4. Proposition 10: that later intervals do not disturb earlier ones, and the case $W_0<0$.

## 6. Text for the sheet

Replace in the text of [A2, Section 13] the sentence on $\mathbb R^n$ by:

```latex
In every dimension $d\ge3$ there are such bodies with $P_K\equiv c_2$ on $S^{d-1}$ and $M_K(u)=c_1<c_2$ for all $u$ outside a set of arbitrarily small measure (for $3\le d\le6$ one can take $\{a_0\le|\langle u,e\rangle|\le a_1\}$ as the set of good directions), and the same
holds for sections and projections of every dimension $k$, $2\le k\le n-1$, in $\R^n$.
```

# Errata after the audit (22 December 2026; appended by the recorder, the text above is unchanged)

The hostile audit (`audit_hostile_A3.md`) and the blind reconstruction (`blind_reconstruction_A3.md`) found all claims VALID. No proof changes.

* **E1 (title, Section 6: "almost all directions").** This means: all directions outside a set of positive but arbitrarily small measure, not outside a null set (see E1 in the errata of `constructor_A2.md`). The same holds for the subspaces $H$ in Theorem 5: the largest section parallel to $H$ and the projection on $H$ have the same volume if $e\in H$ or $e\perp H$, so the exceptional set has positive measure.
* **E2 (Section 6).** The text on the sheet is the one accepted by the audits, not the proposal of Section 6.
* **E3 (reference).** `constructor_A2.md` is cited with the md5 value of its text before the errata were appended; its text did not change otherwise.
* **E4 (Lemma 11, Step 1).** The bound $|\Gamma[g^0]|\le C(Y+h^{1/2})$ uses a bound for $|g^0|$ that does not depend on $h$. So read "as long as $Y\le1$, $|\Gamma[g^0]|\le\frac12$ and $Q^0+\Gamma[g^0]\ge\frac14$". The conclusion is $|\Gamma[g^0]|\le C'h^{1/2}$, so the usual continuity argument closes for small $h$.
