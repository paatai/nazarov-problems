Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_supplement_A.md` (N054, Theorems 5 and 6)

Started 08:01 PT, 22 December 2026. Statements file: md5 4a62ebd17b0ae6d18b7f2b7b90f22526. "Part I" is my report `blind_reconstruction_A.md`; its facts (F1)–(F5), Lemma 4, Lemma 5 and (E1) are used here. Nothing else of the target folder was opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 5, "if" | **VALID**; true for all complex $\nu$ without atoms and all elementary solutions without atoms | §2 |
| Theorem 5, "only if", positive $\nu$ | **VALID** | §§3–8, 10 |
| Theorem 5, "only if", real $\nu$ | **VALID** | §§3–8, 10 |
| Theorem 6 | **VALID**, if "carried by the arcs $s_j$" means that the $s_j$ are the arcs that define $\nu'$ | §§1, 3–9 |

*Remark on the wording of Theorem 6.* If "carried by $s_1,\dots,s_N$" only means $|\nu'|(\mathbb C\setminus\bigcup s_j)=0$, uniqueness is false: replace the arcs $s_j$ by subarcs $s_j^*$; the elementary solution for the arcs $s_j^*$ with the same masses is also carried by $\bigcup s_j$. With the reading above, existence and uniqueness hold for **all** families of disjoint $C^1$ arcs and all masses (Lemma 1); the content of the theorem is $\|\nu'-\nu\|<d$.

**Route.** *"If"*: the Cauchy integral on a Lipschitz graph depends continuously, in the operator norm on $L^2$, on perturbations with a small Lipschitz constant. *"Only if" and Theorem 6*: work at one small scale $\ell$. Cut the good part of the curves into cells of length $\ell$, take in each cell one arc with a fixed relative gap $\theta$, and represent the rest of $\nu$ by very short arcs; every arc gets the exact mass of its cell. The model measure on the arcs is the periodic finite-gap measure, so the errors are dipoles and decay like (distance)$^{-2}$. The correction with zero mass on each arc is found from a linear system for the exterior fields $f_i$ of the arcs. It has an a priori bound in $\ell^2$ from the energy $\int_{\mathbb C}|C\tau|^2$, and because of the decay (distance)$^{-2}$ also in $\ell^\infty$, with a constant that depends only on $\theta$. Next to bad cells the relative length $\lambda_i$ of the arcs is decreased slowly (in the logarithm of the distance). Therefore the density of the exact solution is **uniformly** close to the model on **every** arc, and for real $\nu$ a small analytic change of the arcs makes it real.

**Notation.** For an arc $s$ with the end points $a,a'$ let $q_s(z)=((z-a)(z-a'))^{1/2}$ be the branch with the cut $s$ and $q_s(z)\sim z$. $c,C$ are absolute constants, $C_\theta,c_\theta$ depend only on $\theta$.

---

## 1. Existence and uniqueness for given masses

**Lemma 1.** Let $s_1,\dots,s_N$ be disjoint $C^1$ arcs. For every $(p_1,\dots,p_N)\in\mathbb C^N$ there is exactly one polynomial $P$ of degree $<N$ such that the elementary solution $\nu_P$, $C\nu_P=P/\rho$, satisfies $\nu_P(s_j)=p_j$ for all $j$.

*Proof.* The map $P\mapsto(\nu_P(s_j))_j$ is linear between spaces of dimension $N$; we show that it is injective. Let all $\nu_P(s_j)=0$ and $u=P/\rho$. Then $u=O(z^{-2})$ at infinity, and $\oint u\,dz=2\pi i\,\nu_P(s_j)=0$ around each arc. So $u=\Phi'$ with a single-valued bounded function $\Phi$ in $\mathbb C\setminus\bigcup s_j$. $u$ and $\Phi$ extend continuously to the two sides of the arcs ($u$ except at the end points, where $|u|\le C|z-a|^{-1/2}$). $u_-=-u_+$, so $\Phi_++\Phi_-$ is a constant $2k_j$ on $s_j$. By Green's formula
$$\int_{\mathbb C}|u|^2d\mathrm{area}=\pm\frac1{2i}\sum_j\int_{s_j}\big(\overline{\Phi_+}\,u_+-\overline{\Phi_-}\,u_-\big)dw=\pm\frac1{2i}\sum_j2\overline{k_j}\int_{s_j}u_+dw=0,$$
because $\int_{s_j}u_+dw=-\pi i\,\nu_P(s_j)=0$. So $u=0$. $\square$

---

## 2. Theorem 5, "if"

Let $\nu$ be a finite complex measure without atoms, $d_n\to0$, $\nu'_n$ elementary solutions without atoms with the arcs $A_n$ (finite unions), $\Psi_n$ motions of size $d_n$ and $\mu_n=(\Psi_n)_*\nu_n'$, $\|\mu_n-\nu\|\to0$. We may assume $\sum(\|\mu_n-\nu\|+d_n)<\infty$.

$\Psi_n$ is bi-Lipschitz, so $\mu_n$ is absolutely continuous with respect to $\mathcal H^1|_{\Psi_n(A_n)}$, and $\Psi_n(A_n)$ is a finite union of Lipschitz curves. So $\nu=g\,\mathcal H^1|_E$, $E=\bigcup\Psi_n(A_n)$. By (F5) it is enough to consider $x\in c$, where $c$ is contained in a graph $\Gamma$ over $\mathbb R$ (or over a rotated line) with Lipschitz constant $\le\frac1{10}$. Let $\Upsilon_n=\Psi_n^{-1}=\mathrm{id}+\epsilon_n$, $\operatorname{Lip}(\epsilon_n)\le2d_n$. For small $d_n$ $\Upsilon_n(\Gamma)$ is a graph with constant $\le\frac15$.

*(1)* By (F2), whose constant depends only on the Lipschitz constant of the graph, $\mathcal H^1\{x\in\Gamma:C_*\big((\Upsilon_n)_*(\mu_n-\nu)\big)(\Upsilon_n(x))>t\}\le C\|\mu_n-\nu\|/t$. So $C\big((\Upsilon_n)_*(\mu_n-\nu)\big)(\Upsilon_n(x))\to0$ for almost every $x\in\Gamma$ (Borel–Cantelli).

*(2)* *$D_n\eta(x):=C((\Upsilon_n)_*\eta)(\Upsilon_n(x))-C(\eta)(x)\to0$ in measure on $\Gamma$ for $\eta=\nu$.* By (F2) $\mathcal H^1\{|D_n\eta|>t\}\le C\|\eta\|/t$ for all finite $\eta$; so it is enough to prove this for a dense set. $\nu$ is the sum of $\nu|_\Gamma=\psi\,dw$, $\psi\in L^1(\Gamma)$, and $\nu|_{\mathbb C\setminus\Gamma}$. So it is enough to consider $\eta$ with a compact support disjoint from $\Gamma$, where the convergence is uniform, and $\eta=\psi\,dw$ with $\psi\in L^2(\Gamma)$. For the latter $\|D_n\eta\|_{L^2(\Gamma)}\le Cd_n\|\psi\|_{L^2}$: for complex $\kappa$, $|\kappa|\le\frac1{10}$, let $\Upsilon^\kappa=\mathrm{id}+\frac{\kappa}{2d_n}\epsilon_n$. $\Upsilon^\kappa(\Gamma)$ is a graph with constant $\le\frac14$, so by (F1) the operators $\mathcal C_\kappa\psi(x)=\mathrm{p.v.}\int_\Gamma\frac{\psi(w)dw}{\Upsilon^\kappa(x)-\Upsilon^\kappa(w)}$ are bounded on $L^2(\Gamma)$ uniformly in $\kappa$ (the density of the image measure with respect to $dw$ on $\Upsilon^\kappa(\Gamma)$ is comparable to $\psi$; the truncations $|x-w|>r$ and $|\Upsilon^\kappa(x)-\Upsilon^\kappa(w)|>r$ give the same limit at points of differentiability of $\Upsilon^\kappa|_\Gamma$ that are Lebesgue points of $\psi$). For Lipschitz functions $\psi,\varphi$ with compact support
$$\int_\Gamma\varphi\,\mathcal C_\kappa\psi\,dw=\frac12\iint\frac{\varphi(x)\psi(w)-\varphi(w)\psi(x)}{\Upsilon^\kappa(x)-\Upsilon^\kappa(w)}dx\,dw$$
converges absolutely and is an analytic function of $\kappa$, bounded by $C\|\varphi\|_2\|\psi\|_2$. By the Schwarz lemma it changes by at most $C|\kappa|\|\varphi\|_2\|\psi\|_2$ between $0$ and $\kappa=2d_n$. This is the claim.

*(3)* For a subsequence $D_n\nu\to0$ a.e. on $\Gamma$. The densities of $\mu_n$ with respect to $\mathcal H^1|_E$ converge to $g$ a.e. So for almost every $x\in c$ with $g(x)\ne0$ the density of $\mu_n$ at $x$ is $\ne0$ for all large $n$; then $\Upsilon_n(x)\in A_n$ and $C(\nu_n')(\Upsilon_n(x))=0$ (for all $x$ outside a null set). As $\nu'_n=(\Upsilon_n)_*\nu+(\Upsilon_n)_*(\mu_n-\nu)$,
$$0=C(\nu_n')(\Upsilon_n(x))=C(\nu)(x)+D_n\nu(x)+C\big((\Upsilon_n)_*(\mu_n-\nu)\big)(\Upsilon_n(x))\to C(\nu)(x).\qquad\square$$

---

## 3. The periodic profile and one arc

**The profile.** For $0<\lambda<1$ let $S=\sin\frac{\pi\lambda}2$ and
$$u_\lambda(\zeta)=\pi\cot(\pi\zeta)\Big(1-\frac{S^2}{\sin^2\pi\zeta}\Big)^{-1/2},\qquad\zeta\notin\bigcup_{n\in\mathbb Z}[n-\tfrac\lambda2,n+\tfrac\lambda2]$$
(principal branch). $u_\lambda$ is $1$-periodic, tends to $\mp\pi i$ as $\operatorname{Im}\zeta\to\pm\infty$, and $u_{\lambda,+}+u_{\lambda,-}=0$ on the cuts. Let $\mu_\lambda$ be the measure on $[-\frac\lambda2,\frac\lambda2]$ with the density $\frac i\pi u_{\lambda,+}=\frac{\cos\pi x}{\sqrt{S^2-\sin^2\pi x}}>0$. It is the image of $dF$ on $[0,1]$ under
$$F\mapsto\zeta_\lambda(F)=-\tfrac1\pi\arcsin(S\cos\pi F),\tag{3.1}$$
so it is a probability measure. We have
$$u_\lambda(\zeta)=\lim_{N\to\infty}\sum_{|n|\le N}C\mu_\lambda(\zeta-n),\tag{3.2}$$
since the difference has no jumps, is $1$-periodic, and tends to $0$ as $\operatorname{Im}\zeta\to\pm\infty$. Moreover:
- (3.3) $H_\lambda(\zeta)=u_\lambda(\zeta)(\zeta^2-\frac{\lambda^2}4)^{1/2}$ is analytic in $|\operatorname{Re}\zeta|<1-\frac\lambda2$, and its only zeros with $|\operatorname{Re}\zeta|\le\frac12$ are $\pm\frac12$.
- (3.4) $|\partial_\lambda\zeta_\lambda(F)|=\frac12\cos\frac{\pi\lambda}2|\cos\pi F|(1-S^2\cos^2\pi F)^{-1/2}\le\frac12$; so $|C\mu_\lambda(\zeta)-C\mu_{\lambda'}(\zeta)|\le\frac{|\lambda-\lambda'|}{2\,\delta^2}$ if $\zeta$ has the distance $\ge\delta$ from both supports.
- (3.5) The density of $\mu_\lambda$ is $\ge1$ on the arc, since $S\le1$. So $\eta(\theta):=\int_{-1/2}^{1/2}|\frac{d\mu_{1-\theta}}{dx}-1|dx=(1-(1-\theta))+\theta=2\theta$.

**One arc.** Let $s$ be a $C^1$ arc with end points $a,a'$, $|a-a'|=\lambda\ell$, and $f$ analytic in a neighbourhood of $s$. Put
$$T(z)=-\frac1{\pi i\,q_s(z)}\int_s\frac{f(t)\,q_{s,+}(t)}{t-z}\,dt .\tag{3.6}$$
Then $T_++T_-=-2f$ on $s$, $T=O(z^{-2})$ at infinity; so $T=C\tau$ with a measure $\tau=:K_sf$ on $s$ with $\tau(s)=0$ and $C(\tau)=-f$ on $s$ (Lemma 4 of Part I). $T$ depends linearly on $f$; it is the only function with these properties and the singularities $O(|z-a|^{-1/2})$. If the cut $s$ is replaced by another arc $s^*$ with the same end points such that $f$ is analytic in a simply connected domain that contains both, then $T$ does not change outside this domain. If $s\subset\mathbb R$ and $f(\bar z)=\overline{f(z)}$, then $\tau$ is real.

---

## 4. Straight arrays

Fix $0<\theta<\frac14$, $c_0=\frac\theta{16}$. Let $\mathcal I\subset\mathbb Z$ be finite, $0<\lambda_i\le1-\theta$, $s_i=[i-\frac{\lambda_i}2,i+\frac{\lambda_i}2]$,
$$N_i=\{\operatorname{dist}(z,s_i)<c_0\},\qquad N_i^+=\{\operatorname{dist}(z,s_i)<2c_0\}.$$
The sets $N_i^+$ are disjoint and convex; their mutual distances are $\ge\frac\theta2$. Let $\|\cdot\|_{N}$ be the sup norm on $N$.

**Lemma 2.** Let $e_i,f_i\in H^\infty(N_i^+)$ and $f_i=e_i+\sum_{j\ne i}T_j$ on $N_i^+$, $T_j=C(K_{s_j}f_j)$. Then
$$\sum_i\lambda_i^2\|f_i\|_{N_i}^2\le K_\theta^2\sum_i\lambda_i^2\|e_i\|_{N_i^+}^2 .$$

*Proof.* The sets $N_i^+$ are symmetric; so we may assume $f_i(\bar z)=\overline{f_i(z)}$, $e_i(\bar z)=\overline{e_i(z)}$ (write each function as $h_1+ih_2$ with such functions). Then $\tau=\sum K_{s_i}f_i$ is real, $\tau(s_i)=0$. Let $v=C\tau=\sum T_i$. On $s_i$ $C(\tau)=-f_i+\sum_{j\ne i}T_j=-e_i$. Let $U(x)=\int\log|x-y|d\tau(y)$ and $\hat e_i(z)=\int_i^ze_i$. Then $U'=-e_i$ on $s_i$, $U=-\hat e_i+$const, and since $\tau(s_i)=0$
$$\mathcal E:=\int_{\mathbb C}|v|^2d\mathrm{area}=-2\pi\int U\,d\tau=2\pi\sum_i\int_{s_i}\hat e_i\,d\tau .$$
For a contour $\sigma\subset N_i^+$ around $s_i$, $\int_{s_i}\hat e_id\tau=\frac1{2\pi i}\oint_\sigma\hat e_iT_i\,dz=\frac1{2\pi i}\oint_\sigma\hat e_i\,v\,dz$, because $v-T_i=f_i-e_i$ is analytic in $N_i^+$. Average this over the contours $\{\operatorname{dist}(z,s_i)=t\}$, $\lambda_ic_0<t<2\lambda_ic_0$. There $|\hat e_i|\le\lambda_i\|e_i\|_{N_i^+}$, and the area of the region is $\le C\lambda_i^2$. So $|\int_{s_i}\hat e_id\tau|\le C_\theta\lambda_i\|e_i\|_{N_i^+}(\int_{N_i^+}|v|^2)^{1/2}$. As the $N_i^+$ are disjoint, $\mathcal E\le C_\theta(\sum\lambda_i^2\|e_i\|^2)^{1/2}\mathcal E^{1/2}$, so $\mathcal E\le C_\theta\sum\lambda_i^2\|e_i\|^2_{N_i^+}$.
Let $w_i=v+e_i=f_i+T_i$ in $N_i^+\setminus s_i$. $f_i$ is analytic in $N_i^+$, $T_i$ is analytic off $s_i$ and $O(z^{-2})$. So for $z\in N_i$ and a contour around $s_i$ and $z$: $f_i(z)=\frac1{2\pi i}\oint\frac{w_i(\zeta)d\zeta}{\zeta-z}$. Averaging over the contours at the distances $t\in(\frac32c_0,2c_0)$ gives $\|f_i\|_{N_i}\le C_\theta(\int_{N_i^+}|w_i|^2)^{1/2}\le C_\theta\big((\int_{N_i^+}|v|^2)^{1/2}+\|e_i\|_{N_i^+}\big)$. Multiply by $\lambda_i\le1$, square and sum. $\square$

The constant does not depend on the number of arcs and on lower bounds for the $\lambda_i$.

---

## 5. Arrays on $C^1$ arcs

Let $\beta_1,\dots,\beta_K$ be disjoint $C^1$ arcs, $\Gamma_0=\bigcup\beta_k$. For small $\ell>0$ divide $\beta_k$ into $n_k$ cells $b_{k,1},\dots,b_{k,n_k}$ (consecutive subarcs) of the same length $\ell_k\in[\ell,2\ell]$. For $i=(k,n)$ and $0<\lambda_i\le1-\theta$ let $s_i\subset b_i$ be the subarc that is symmetric about the middle of $b_i$ (in arc length) and whose end points $a_i,a_i'$ satisfy $|a_i'-a_i|=\lambda_i\ell_k$. Let $\sigma_i=[a_i,a_i']$ be the chord, $x_i=\frac12(a_i+a_i')$, $a_i'-a_i=\lambda_i\ell_ke^{i\alpha_i}$,
$$N_i=\{\operatorname{dist}(z,\sigma_i)<c_0\ell_k\},\quad N_i^+=\{\operatorname{dist}(z,\sigma_i)<2c_0\ell_k\},\quad N_i^*=\{\operatorname{dist}(z,\sigma_i)<c_0\lambda_i\ell_k\}.$$
For $i=(k,n)$, $j=(k,n')$ write $i-j=n-n'$, $j=i+(n'-n)$. The tangent direction is uniformly continuous on $\Gamma_0$, so:
- (5.1) for every fixed $R'$, uniformly for $|i-j|\le R'$: after the similarity $z\mapsto(z-x_i)e^{-i\alpha_i}/\ell_k$ the arc $b_j$, parametrised by arc length, tends in $C^1$ to $[j-i-\frac12,j-i+\frac12]$ as $\ell\to0$. In particular $s_i\subset N_i^*$ for small $\ell$.
- (5.2) there are $\rho_1,\Delta_1>0$, depending on $\Gamma_0$, such that for small $\ell$ and $z\in N_i^+$: $\operatorname{dist}(z,s_j)\ge c_\theta|i-j|\ell$ for $j$ on the same $\beta_k$ with $0<|i-j|\ell\le\rho_1$, and $\operatorname{dist}(z,s_j)\ge\Delta_1$ for all other $j\ne i$. The same holds with the $3c_0\ell_k$-neighbourhood of $\sigma_i$.

For $f_j\in H^\infty(N_j^+)$ let $T_j=C(K_{s_j}f_j)$. From (3.6) and $|q_{s_j}(z)|\ge\operatorname{dist}(z,s_j)$
$$|T_j(z)|\le C\,\lambda_j^2\ell^2\,\|f_j\|_{N_j}\operatorname{dist}(z,s_j)^{-2}.\tag{5.3}$$

**Lemma 3.** There are $K'_\theta$ and $\ell_0=\ell_0(\Gamma_0,\theta)>0$ such that the following holds for $\ell<\ell_0$, for every set $\mathcal I$ of indices and all $\lambda_i\in(0,1-\theta]$. For all $e_i\in H^\infty(N_i^+)$, $i\in\mathcal I$, there is exactly one family $f_i\in H^\infty(N_i^+)$ with
$$f_i=e_i+\sum_{j\in\mathcal I,\,j\ne i}T_j\quad\text{on }N_i^+,\qquad i\in\mathcal I,\tag{5.4}$$
and $\ \sup_i\lambda_i\|f_i\|_{N_i}\le K_\theta'\,\sup_i\lambda_i\|e_i\|_{N_i^+}$.

*Proof.* *A priori estimate.* Let (5.4) hold, $V=\max_i\lambda_i\|f_i\|_{N_i}=\lambda_x\|f_x\|_{N_x}$, and $\varphi_i=(1+\frac{|i-x|}R)^{-3/4}$ for the $i\in\mathcal I$ on the arc $\beta_k$ of $x$; $R$ will depend on $\theta$ only. By scaling let $\ell_k=1$, and let $\sigma_x$ be centred at $0$ on the real axis. Let $R'>R$ and $\mathcal I'=\{i\in\mathcal I:|i-x|\le R'\}$. For $i\in\mathcal I'$ let $A_i$ be the rigid motion that maps $\sigma_i$ to $\sigma_i^0=[(i-x)-\frac{\lambda_i}2,(i-x)+\frac{\lambda_i}2]$, preserving the order of the end points; $A_x=\mathrm{id}$. By (5.1) $|A_i-\mathrm{id}|\le\epsilon$ on the $3c_0$-neighbourhood of $\sigma_i$, where $\epsilon=\epsilon(\ell,R')\to0$ as $\ell\to0$.
By Section 3 $T_j$ does not change if $s_j$ is replaced by the chord $\sigma_j$, and $T_j^0:=C(K_{\sigma_j^0}(f_j\circ A_j^{-1}))=T_j\circ A_j^{-1}$ (both sides have the characteristic properties). Let $g_i=\varphi_i\,f_i\circ A_i^{-1}$, $i\in\mathcal I'$. Then $g_i=\tilde e_i+\sum_{j\in\mathcal I',j\ne i}C(K_{\sigma_j^0}g_j)$ on $A_i(N_i^+)$ with
$$\tilde e_i=\varphi_ie_i\circ A_i^{-1}+\sum_{j\in\mathcal I',j\ne i}(\varphi_i-\varphi_j)T_j^0+\varphi_i\sum_{j\in\mathcal I',j\ne i}\big(T_j^0\circ A_jA_i^{-1}-T_j^0\big)+\varphi_i\sum_{j\in\mathcal I\setminus\mathcal I'}T_j\circ A_i^{-1}.$$
We estimate $\lambda_i|\tilde e_i|$. By (5.3), (5.2) $\lambda_i|T_j|\le C_\theta V|i-j|^{-2}$ for the near $j$, and the sum over the $j$ with $\operatorname{dist}\ge\Delta_1$ is at most $C(\Gamma_0)\ell\,V$, since there are at most $C(\Gamma_0)/\ell$ indices.
Since $1+\frac{|i-x|}R\le(1+\frac{|j-x|}R)(1+\frac{|i-j|}R)$, we have $|\varphi_i-\varphi_j|\le\varphi_i\big((1+\frac{|i-j|}R)^{3/4}-1\big)$, so $\sum_j\frac{|\varphi_i-\varphi_j|}{|i-j|^2}\le C\varphi_i\frac{\log R}R$. By Cauchy's estimate for $\nabla T_j^0$ the third sum is at most $\varphi_iC_\theta\epsilon V$. The fourth sum is at most $\varphi_iV(\frac{C_\theta}{R'}+C(\Gamma_0)\ell)$ for $|i-x|\le\frac{R'}2$ and at most $\varphi_iV(C_\theta+C(\Gamma_0)\ell)$ for $\frac{R'}2<|i-x|\le R'$. Finally $\sum_i\varphi_i^2\le CR$ and $\sum_{|i-x|>R'/2}\varphi_i^2\le CR^{3/2}R'^{-1/2}$. By Lemma 2
$$V=\lambda_x\|g_x\|_{N_x}\le K_\theta\Big(\sum_{i\in\mathcal I'}\lambda_i^2\|\tilde e_i\|^2\Big)^{1/2}\le K_\theta CR^{1/2}\sup_i\lambda_i\|e_i\|_{N_i^+}+K_\theta C_\theta V\Big[\tfrac{\log R}{R^{1/2}}+R^{1/2}\big(\epsilon+\tfrac1{R'}+C(\Gamma_0)\ell\big)+\tfrac{R^{3/4}}{R'^{1/4}}\Big].$$
Choose $R$ (depending on $\theta$), then $R'$ (depending on $\theta$), then $\ell_0$, such that the last term is $\le\frac V2$.
*Existence.* On $\bigoplus H^\infty(N_i)$ the operator $(f_i)\mapsto(\sum_{j\ne i}T_j|_{N_i})_i$ is compact, since the $T_j$ are bounded and analytic in the larger sets $N_i^+$. A solution in $\bigoplus H^\infty(N_i)$ extends to $N_i^+$ by (5.4). By the a priori estimate the homogeneous equation has only the solution $0$; so the claim follows from the Fredholm alternative. $\square$

---

## 6. The choice of the sets and of the scale

Let $\nu$ be a solution without atoms, $\nu\ne0$, and $d>0$. The parameters are chosen in the following order; each one may depend on the previous ones and on $\nu,d$:
$$\theta,\ \kappa,\ \varepsilon;\quad E',M;\quad R_1,\ D_0=4R_1,\ \lambda_0,\ \varepsilon_1,\ D_1;\quad\varepsilon';\quad\Gamma_0,E'';\quad\omega,\ R_\infty;\quad\ell;\quad s.$$

**(6.1)** As in Part I, Step 1 of Section 5, together with Lusin's theorem: there are a finite union $\Gamma_*$ of disjoint $C^1$ arcs, a compact $E'\subset E\cap\Gamma_*$ and $M\ge1$ with $|\nu|(\mathbb C\setminus E')<\varepsilon$, $\nu|_{E'}=g_1dw$, $g_1$ continuous on $E'$, $M^{-1}\le|g_1|\le M$, $|\nu|(B(x,\rho))\le M\rho$ for $x\in E'$, $\rho>0$, and $C(\nu)(x)=0$ for all $x\in E'$.

**(6.2)** As in Part I, Step 4: there is a finite union $\Gamma_0=\bigcup_{k\le K}\beta_k\subset\Gamma_*$ of disjoint $C^1$ arcs with $E'\subset\Gamma_0$, $\mathcal H^1(\Gamma_0\setminus E')<\varepsilon'$. For a finite measure $\mu$ with $\mu(E')=0$ we have $\lim_{r\to0}\mu(B(x,r))/r=0$ for $\mathcal H^1$-almost every $x\in E'$ (Vitali's covering theorem). So by Egorov's theorem there is a compact $E''\subset E'$ with $\mathcal H^1(E'\setminus E'')<\varepsilon'$ such that, uniformly for $x\in E''$,
$$C_r\nu(x)\to0,\qquad\frac{(|\nu|+\mathcal H^1|_{\Gamma_0})(B(x,r)\setminus E')}r\to0\qquad(r\to0).\tag{6.3}$$

**Cells.** For small $\ell$ take the cells $b_i$ of Section 5. $b_i$ is *good* if $b_i\cap E''\ne\emptyset$, otherwise *bad*. $\mathcal I$ is the set of all good $i$. The bad cells have the total length $\le\mathcal H^1(\Gamma_0\setminus E'')<2\varepsilon'$. For $i=(k,n)\in\mathcal I$ let
$$D_i=\min\{|n-n'|:\ b_{k,n'}\text{ is bad or }n'\notin\{1,\dots,n_k\}\}\ge1,\qquad I_i=E'\cap b_i,\quad p_i=\nu(I_i).$$
$$\lambda_i=\Lambda(D_i),\qquad\Lambda(D)=\min\big(1-\theta,\ \lambda_0+\varepsilon_1\log^+\tfrac D{D_0}\big),\qquad\Lambda(D)=1-\theta\iff D\ge D_1 .$$
As $|D_i-D_j|\le|i-j|$ and $D_i,D_j\ge1$, $|\lambda_i-\lambda_j|\le\varepsilon_1\log(1+|i-j|)$.
Take the squares $Q$ of a grid with the side $\ell$ that cover a large disc $\{|w|\le R_\infty\}$; $I_Q=Q\setminus\bigcup_{i\in\mathcal I}I_i$, $p_Q=\nu(I_Q)$; $\mathcal Q$ is the set of the $Q$ with $I_Q\ne\emptyset$. If $\ell$ is small, $\Gamma_0\cap 5Q$ is contained in an almost straight arc; so we can choose points $w_Q\in3Q$ with $\operatorname{dist}(w_Q,\Gamma_0)\ge\frac\ell4$, different from each other. All sets $I_a$, $a\in\mathcal I\cup\mathcal Q$, are disjoint Borel sets with $\operatorname{diam}I_a\le2\ell$.

**Sizes.** The cells with $D_i<D_1$ have the total length $\le2D_1\big(\mathcal H^1(\bigcup_{bad}b_i)+4K\ell\big)\le4D_1(\varepsilon'+2K\ell)$. If $\varepsilon'\le\frac{\varepsilon}{16MD_1}$ and $\ell$ is small, this is $\le\frac\varepsilon M$. So
$$\sum_{i\in\mathcal I,D_i<D_1}|\nu|(I_i)\le\varepsilon,\qquad\sum_{Q}|\nu|(I_Q)\le|\nu|(\mathbb C\setminus E')+|\nu|\Big(E'\cap\bigcup_{bad}b_i\Big)\le2\varepsilon.\tag{6.4}$$
For $i\in\mathcal I$ (6.3) at a point of $b_i\cap E''$ gives $\mathcal H^1(b_i\setminus E')=o(\ell)$; $g_1$ is uniformly continuous. So $G_i:=\frac{p_i}{\ell_k}e^{-i\alpha_i}$ satisfies, uniformly in $i\in\mathcal I$, as $\ell\to0$,
$$\sup_{x\in I_i}|g_1(x)-G_i|\to0,\qquad\tfrac1{2M}\le|G_i|\le2M .\tag{6.5}$$

---

## 7. The model measure and its field on the arcs

For $i\in\mathcal I$ let $\zeta=\zeta_i(z)=(z-x_i)e^{-i\alpha_i}/\ell_k$, $h_i(z)=p_iH_{\lambda_i}(\zeta)$ (see (3.3)), $q_i=q_{s_i}$, and let $\nu_i^{mod}=\frac i\pi\frac{h_i}{q_{i,+}}dw$ on $s_i$. If the cut is the chord $\sigma_i$, then $\frac{h_i}{q_i}=G_iu_{\lambda_i}(\zeta)$ and the measure is $p_i$ times the image of $\mu_{\lambda_i}$; so in all cases
$$\nu_i^{mod}(s_i)=p_i,\quad\|\nu_i^{mod}\|\le C|p_i|,\quad C\nu_i^{mod}(z)=G_i\,C\mu_{\lambda_i}(\zeta)\ (z\notin N_i^*),\quad C\nu_i^{mod}=\frac{h_i}{q_i}-G_i\sum_{n\ne0}C\mu_{\lambda_i}(\zeta-n)\ \text{on }N_i^+\setminus s_i.\tag{7.1}$$
Here $\sum_{n\ne0}$ is the limit of the symmetric sums, and the last formula is (3.2). For $Q\in\mathcal Q$ let $\nu_Q^{mod}=p_Q\delta_{w_Q}$. Let $\nu^{mod}=\sum_{a\in\mathcal I\cup\mathcal Q}\nu_a^{mod}$ and, on $N_i^+$, $i\in\mathcal I$,
$$e_i(z)=C(\nu^{mod}-\nu_i^{mod})(z)-G_i\sum_{n\ne0}C\mu_{\lambda_i}(\zeta-n).\tag{7.2}$$
$e_i$ is bounded and analytic in $N_i^+$; $C\nu^{mod}=\frac{h_i}{q_i}+e_i$ on $N_i^+\setminus s_i$, and $C(\nu^{mod})=e_i$ on $s_i$.

**Lemma 4.** With a suitable choice of the parameters, $\lambda_i\|e_i\|_{N_i^+}\le\frac\kappa M$ for all $i\in\mathcal I$.

*Proof.* Let $i=(k,n)\in\mathcal I$, $z\in N_i^+$, $y\in b_i\cap E''$; $|z-y|\le6\ell$. Choose $r\in(R_1\ell,2R_1\ell)$ with $|\nu|\{w:\big||w-y|-r\big|<20\ell\}\le CM\ell$; this is possible since $|\nu|(B(y,3R_1\ell))\le3MR_1\ell$ and there are $cR_1$ disjoint annuli of this kind. Every point of $\operatorname{supp}\nu_a^{mod}$ has the distance $\le10\ell$ from every point of $I_a$. Call $a$ *near* if $I_a\subset B(y,r)$. We claim
$$\Big|C(\nu^{mod}-\nu_i^{mod})(z)-\sum_{a\text{ near},a\ne i}C(\nu_a^{mod})(z)\Big|\le\frac{CM}{R_1}+\omega .\tag{7.3}$$
Indeed, compare the omitted terms with the parts of $C_r\nu(y)=\int_{|w-y|>r}\frac{d\nu(w)}{y-w}$, and $|C_r\nu(y)|\le\frac\omega2$ for small $\ell$ by (6.3). If $I_a\cap B(y,r)=\emptyset$, then $|C(\nu_a^{mod})(z)-C(\nu|_{I_a})(y)|\le C\ell\int_{I_a}\frac{d|\nu|(w)}{|w-y|^2}$, and $\ell\int_{|w-y|\ge R_1\ell}\frac{d|\nu|(w)}{|w-y|^2}\le\frac{CM}{R_1}$. The sets $I_a$ that meet $B(y,r)$ and its complement lie in the annulus and contribute $\le\frac C{R_1\ell}CM\ell$. The part of $\nu$ outside all $I_a$ lies in $\{|w|>R_\infty\}$ and contributes at most $\frac\omega2$, if $R_\infty$ is large.

*Crude bound.* By (7.3), $\sum_{a\,near}|\nu|(I_a)\le CMR_1\ell$ and since all supports have the distance $\ge c_\theta\ell$ from $N_i^+$, $\|e_i\|_{N_i^+}\le C_\theta MR_1$ for all $i\in\mathcal I$. We choose $\lambda_0=\frac\kappa{C_\theta M^2R_1}$; so the lemma holds if $D_i\le D_0$.

*The case $D_i>D_0=4R_1$.* Then all $b_j$ with $|i-j|\le4R_1$ exist and are good. So for small $\ell$ the near indices in $\mathcal I$ are $j=i+n$, $-n_-\le n\le n_+$, with $|n_\pm-\frac r{\ell_k}|\le C$, and at most $C$ further $n$ with $|n|\ge cR_1$, which contribute $\le\frac{CM}{R_1}$ (the other $\beta$'s have a positive distance from $\beta_k$). No bad cell meets $B(y,r)$, so the near squares satisfy $I_Q\cap E'=\emptyset$ and together carry at most $|\nu|(B(y,r)\setminus E')\le\omega R_1\ell$ by (6.3), for small $\ell$; the points $w_Q$ have the distance $\ge\frac\ell8$ from $N_i^+$; so they contribute $\le C\omega R_1$. For $1\le|n|\le4R_1$, $j=i+n$: by (7.1) $C(\nu_j^{mod})(z)=G_jC\mu_{\lambda_j}(\zeta_j(z))$; $|\zeta_j(z)-(\zeta-n)|+|G_j-G_i|\to0$ uniformly as $\ell\to0$ by (5.1), (6.5); and by (3.4) $|C\mu_{\lambda_j}(\zeta-n)-C\mu_{\lambda_i}(\zeta-n)|\le C_\theta\frac{|\lambda_i-\lambda_j|}{n^2}\le C_\theta\varepsilon_1\frac{\log(1+|n|)}{n^2}$. Hence, for small $\ell$,
$$\Big|\sum_{-n_-\le n\le n_+,n\ne0}\big(C(\nu_{i+n}^{mod})(z)-G_iC\mu_{\lambda_i}(\zeta-n)\big)\Big|\le\omega+C_\theta M\varepsilon_1 .$$
The remaining part of the symmetric sum in (7.2) is at most $\frac{CM}{R_1}$. Altogether $\|e_i\|_{N_i^+}\le\frac{CM}{R_1}+C_\theta M\varepsilon_1+C\omega R_1$. This is $\le\frac\kappa M$, if first $R_1=C\frac{M^2}\kappa$, $\varepsilon_1=\frac{\kappa}{C_\theta M^2}$, and then $\omega$ and $\ell$ are chosen. $\square$

---

## 8. The exact solution

For $Q\in\mathcal Q$ let $J_Q$ be the segment with the centre $w_Q$, a fixed direction and the half length $s$, and $\kappa_Q^s$ the probability measure on it with $C\kappa_Q^s=1/q_{J_Q}$. Let $N_Q$ be discs about $w_Q$, disjoint from each other and from all $N_i^+$; they do not depend on $s$. $\nu^{mod,s}=\sum_{\mathcal I}\nu_i^{mod}+\sum_{\mathcal Q}p_Q\kappa_Q^s$. Let $e_i^s$ be defined by (7.2) with $\nu^{mod,s}$, and $e_Q^s=C(\nu^{mod,s}-p_Q\kappa_Q^s)$ on $N_Q$. As $s\to0$, $e_i^s\to e_i$ uniformly on $N_i^+$ and $e_Q^s$ converges in $H^\infty(N_Q)$. We look for $f_a$, $a\in\mathcal I\cup\mathcal Q$, with
$$f_a=e_a^s+\sum_{b\ne a}T_b,\qquad T_i=C(K_{s_i}f_i),\ T_Q=C(K_{J_Q}f_Q).\tag{8.1}$$
Outside $N_Q$ $|T_Q|\le C(\mathcal Q)s^2\|f_Q\|$. So for $s\to0$ the system tends, in the operator norm on $\bigoplus_aH^\infty(N_a)$, to the triangular system in which the $T_Q$ are omitted, and this one is uniquely solvable by Lemma 3. Hence for small $s$ (8.1) has a unique solution, the $\|f_Q\|_{N_Q}$ remain bounded as $s\to0$, and by Lemma 4
$$\lambda_i\|f_i\|_{N_i}\le2K_\theta'\frac\kappa M\qquad(i\in\mathcal I).\tag{8.2}$$
Let $\nu''=\nu^{mod,s}+\sum_iK_{s_i}f_i+\sum_QK_{J_Q}f_Q$. On $s_i$ $C(\nu'')=e_i^s-f_i+\sum_{b\ne i}T_b=0$, and in the same way on $J_Q$. The densities are $O(\operatorname{dist}^{-1/2})$ at the end points. By Lemma 5 of Part I **$\nu''$ is the elementary solution without atoms for the arcs $s_i$ $(i\in\mathcal I)$, $J_Q$ $(Q\in\mathcal Q)$ with the masses $p_i,p_Q$.**

**Uniform control.** On $N_i\setminus s_i$ $C\nu''=\frac{h_i}{q_i}+e_i^s+\sum_bT_b=\frac{h_i}{q_i}+f_i+T_i$. $q_i(f_i+T_i)$ is analytic in $N_i$ (the boundary values from both sides agree, since $f_i+T_{i,+}=-(f_i+T_{i,-})$; the singularities at the end points are removable). At the points with $\operatorname{dist}(z,\sigma_i)=c_0\lambda_i\ell_k$ $|q_iT_i|\le C_\theta\lambda_i\ell\|f_i\|_{N_i}$ by (3.6) and $|q_i|\le C\lambda_i\ell$; by the maximum principle $|q_i(f_i+T_i)|\le C_\theta\lambda_i\ell\|f_i\|_{N_i}$ on $N_i^*$. By (3.3) $|h_i|\ge c_\theta|p_i|\ge c_\theta\frac\ell{2M}$ on $N_i^+$. So by (8.2)
$$C\nu''=\frac{h_i}{q_i}(1+\xi_i)\ \text{ on }N_i^*\setminus s_i,\qquad\xi_i\ \text{analytic in }N_i^*,\quad|\xi_i|\le C_\theta\kappa,\qquad\nu''|_{s_i}=(1+\xi_i)\,\nu_i^{mod}.\tag{8.3}$$
In the same way, if $p_Q\ne0$: $C\nu''=\frac{p_Q}{q_{J_Q}}(1+\xi_Q)$ in $\{|z-w_Q|<2s\}$ with $|\xi_Q|\le C\frac{s\|f_Q\|_{N_Q}}{|p_Q|}\to0$ as $s\to0$; and $\|\nu''|_{J_Q}\|\le|p_Q|+Cs\|f_Q\|_{N_Q}$ in all cases.

---

## 9. Theorem 6

Take the sets $I_a$ and the arcs $s_i,J_Q$, $a\in\mathcal I\cup\mathcal Q$. They have all required properties if $\ell$ is small: $|\nu|(\mathbb C\setminus\bigcup I_a)\le|\nu|\{|w|>R_\infty\}<d$, $\operatorname{diam}I_a\le2\ell$, and the distances of the arcs from the $I_a$ are $\le10\ell$. By Lemma 1 there is exactly one elementary solution without atoms for these arcs with the masses $\nu(I_a)$; it is $\nu''$. It remains to estimate $\|\nu''-\nu\|$. By (6.4), (8.3) all cells with $D_i<D_1$, all $Q$ and the outer part contribute at most $C\varepsilon+o(1)$ as $s\to0$. If $D_i\ge D_1$, then $\lambda_i=1-\theta$. By (8.3) $\|\nu''|_{s_i}-\nu_i^{mod}\|\le C_\theta\kappa|p_i|$. By (5.1) $\nu_i^{mod}$ differs by at most $o(1)|p_i|$, uniformly in $i$, as $\ell\to0$, from the image of the model measure on the chord $\sigma_i$ under the map $\sigma_i\to s_i$ that is affine in arc length (on $s_i$ $|q_i(z)|\ge c|z-a_i|^{1/2}|z-a_i'|^{1/2}$, so dominated convergence applies); by (3.5) and (6.5) $\|\nu_i^{mod}-\nu|_{I_i}\|\le(C\eta(\theta)+o(1))|p_i|$. So
$$\|\nu''-\nu\|\le C\varepsilon+(C\eta(\theta)+C_\theta\kappa)\|\nu\|+o(1).$$
Choose first $\theta$, then $\kappa$ and $\varepsilon$. $\square$

*Remark.* This is also a second proof of the "only if" part of Theorem 1(a).

---

## 10. Theorem 5, "only if"

Let $\nu\ne0$ be a real solution without atoms ($\nu=0$: take $\nu'=0$). Use the construction above, but omit all $Q$ with $p_Q=0$. This changes nothing in Sections 7, 8, and all masses $p_i$, $p_Q$ are real and different from $0$ ($|p_i|\ge\frac\ell{2M}$). If $\nu\ge0$, they are positive.

**Change of the arcs.** Let $i\in\mathcal I$ and $z_i(F)=x_i+\ell_ke^{i\alpha_i}\zeta_{\lambda_i}(F)$ with $\zeta_\lambda(F)=-\frac1\pi\arcsin(S\cos\pi F)$ from (3.1). $z_i$ is analytic near $\mathbb R$, even with respect to $F=0$ and $F=1$, and maps $[0,1]$ onto the chord $\sigma_i$. For $|\operatorname{Im}F|<c_\theta'$ we have $|\zeta_\lambda'(F)|=\big|\frac{S\sin\pi F}{(1-S^2\cos^2\pi F)^{1/2}}\big|\le C_\theta\lambda$, so $z_i(F)\in N_i^*$ (for a small $c'_\theta$). On $\sigma_i$ $\frac i\pi\frac{h_i}{q_{\sigma_i,+}}dz=p_i\,dF$. Let
$$\mathcal G_i(F)=\int_0^F\big(1+\xi_i(z_i(F'))\big)dF'\qquad(|\operatorname{Im}F|<c_\theta').$$
$\mathcal G_i$ is odd; $\mathcal G_i(1)=1$, because $\nu''(s_i)=p_i$ and moving the cut from $s_i$ to $\sigma_i$ does not change the mass; so $\mathcal G_i(1+F)-1$ is odd, too. $|\mathcal G_i'-1|\le C_\theta\kappa$. Hence $\mathcal G_i$ has an analytic inverse $F_i(t)$ in a neighbourhood of $\mathbb R$, $F_i(0)=0$, $F_i(1)=1$, with the same symmetries and
$$|F_i'(t)-1|\le C_\theta\kappa,\qquad|F_i(t)-t|\le C_\theta\kappa\min(t,1-t)\qquad(0\le t\le1).\tag{10.1}$$
Let $s_i'=\{z_i(F_i(t)):0\le t\le1\}\subset N_i^*$. This arc has the same end points as $s_i$. Let
$$\epsilon_i\big(z_i(F_i(t))\big)=z_i(t)-z_i(F_i(t)).$$
$z_i'(F)=\ell_ke^{i\alpha_i}\sin(\pi F)\,k_i(F)$ with $k_i=S(1-S^2\cos^2\pi F)^{-1/2}$, $|k_i'/k_i|\le C_\theta$. By (10.1) $\frac{z_i'(t)}{z_i'(F_i(t))F_i'(t)}=1+O(C_\theta\kappa)$ uniformly in $t\in(0,1)$. So the direction of the tangent of $s_i'$ differs from $e^{i\alpha_i}$ by at most $C_\theta\kappa$, and along $s_i'$ the derivative of $\epsilon_i$ is at most $C_\theta\kappa$. Near $t=0$ $z_i(F_i(t))-a_i$ is an even analytic function of $t$ with a non-vanishing second derivative, so an analytic function of $t^2$ with a non-vanishing derivative; the same at $t=1$. Hence $s_i'$ is a $C^1$ (even analytic) arc, and
$$|\epsilon_i|\le C_\theta\kappa\ell,\qquad|\epsilon_i(z)-\epsilon_i(w)|\le C_\theta\kappa|z-w|\quad(z,w\in s_i').\tag{10.2}$$
For $Q$ the same construction with $z_Q(F)=w_Q-se^{i\alpha}\cos\pi F$ and $\xi_Q$ gives arcs $J_Q'$ in $\{|z-w_Q|<2s\}$, if $s$ is small.

**The positive solution.** Let $\nu'$ be the elementary solution for the arcs $s_i',J_Q'$ whose Cauchy transform is obtained from $C\nu''$ by moving the cuts inside the sets $N_i^*$, $\{|z-w_Q|<2s\}$. (If $C\nu''=P/\rho$, then $C\nu'=P/\rho'$ with the same $P$, where $\rho'$ belongs to the new arcs.) By (8.3), in the parameter $t$ of $s_i'$,
$$d\nu'=\frac i\pi\frac{h_i}{q_{s_i',+}}(1+\xi_i)dz=p_i(1+\xi_i(z_i(F)))\,dF=p_i\,d\mathcal G_i(F)=p_i\,dt .$$
So $\nu'|_{s_i'}$ is $p_i$ times a probability measure, and the same holds on $J_Q'$. Hence $\nu'$ is real with a constant sign on each arc, and positive if $\nu\ge0$. Moreover $\mathrm{id}+\epsilon_i$ maps $\nu'|_{s_i'}$ to the image of $p_idF$ under $z_i$, which is the model measure on the chord $\sigma_i$.

**The motion.** Let $\varrho_i:\sigma_i\to s_i$ be the map that is affine in the arc length of $s_i$. By (5.1) $|\varrho_i-\mathrm{id}|\le o(1)\ell$ and $\operatorname{Lip}(\varrho_i-\mathrm{id})\le o(1)$, uniformly in $i$, as $\ell\to0$. Define $\epsilon=\varrho_i\circ(\mathrm{id}+\epsilon_i)-\mathrm{id}$ on $s_i'$ and $\epsilon=0$ on all $J_Q'$. On each $s_i'$ $\operatorname{Lip}(\epsilon)\le C_\theta\kappa+o(1)$ and $|\epsilon|\le(C_\theta\kappa+o(1))\ell$. Different arcs $s_i',s_j'$ have a distance $\ge c_\theta\ell$, and $\operatorname{dist}(s_i',J_Q')\ge\frac\ell{10}$. So $\epsilon$ has a Lipschitz constant $\le C_\theta\kappa+o_\theta(1)$ on the union of all arcs. Extend its real and imaginary parts to $\mathbb C$ with the same Lipschitz constants and the same bounds (McShane). For small $\kappa$ and then small $\ell$ $\Psi=\mathrm{id}+\epsilon$ satisfies $|\Psi(z)-z|\le d$ and $|\epsilon(z)-\epsilon(w)|\le d|z-w|$ with $d<\frac14$; so $\Psi$ is a homeomorphism of $\mathbb C$, a motion of size $d$.

**The distance.** $\Psi_*\nu'$ is, on $s_i$, the image of the model measure on $\sigma_i$ under $\varrho_i$. So, exactly as in Section 9, $\|\Psi_*\nu'-\nu\|\le C\varepsilon+C\eta(\theta)\|\nu\|+o(1)$. $\square$

---

## 11. Tests (evidence only), special cases

`code_blind_A/checks_supplement.py`, output `checks_supplement.out`:
- **A.** Lemma 3 on a curved arc with $\theta=0.1$, random $\lambda_i\in(0.009,0.9]$ and 15% of the cells missing: the norm of $(\lambda_ie_i)\mapsto(\lambda_if_i)$ in the sup norm, for constant $e_i$, is $1.9,2.2,2.1,2.1$ for $32,68,137,271$ arcs; it does not grow.
- **B.** Theorem 6 for a complex elementary solution on two curved arcs, cut into cells with exact masses: $\|\nu'-\nu\|$ decreases with the number of cells towards a value of the size $2\theta$: with $232$ arcs $0.51,0.27,0.15,0.07$ for $\theta=0.2,0.1,0.05,0.02$.
- **C.** Theorem 5 for a positive solution on two curved trajectories: the largest phase of the density of $\nu''$ relative to the direction of the chord, over **all** arcs, is $0.082,0.031,0.012$ for $36,95,238$ arcs ($\theta=0.1$).
- **D.** Gaps of different sizes, see the next remark.

*Why the relative gaps must not be too small.* Take $N$ intervals of the length $\frac{1-\theta}N$ with the gaps $\frac\theta N$, and masses $+\frac1N$ on the left half, $-\frac1N$ on the right half. A heuristic computation gives a total variation of the order $\min(N,\log\frac1\theta)$ for the elementary solution, and test D agrees with it. So for arcs with arbitrarily small gaps small changes of the masses can be expensive, and Theorem 6 does not follow from Theorem 1 by a correction of the masses. The fixed relative gap $\theta$ of the construction removes this difficulty.

*Why the $\lambda_i$ are graded.* If full arcs were adjacent to points, the field on these arcs would have an error of the order of the density itself, and nothing would force the density of $\nu''$ to be nearly positive there.

*Special cases.* $\nu=0$: $\nu'=0$, $P=0$. For $\nu\ge0$ on $\mathbb R$ Theorem 3(c) gives more: $\Psi=\mathrm{id}$, arcs in $\mathbb R$. The Lipschitz condition in the definition of a motion is essential for "if": let $\nu\ge0$ be any measure without atoms on $\mathbb R$. There are positive elementary solutions $\nu'$ on very short intervals $s_j$ close to short intervals $I_j$ with $\nu'(s_j)=\nu(I_j)$, and increasing homeomorphisms $h$ of $\mathbb R$ with $\sup|h-\mathrm{id}|$ and $\|h_*\nu'-\nu\|$ as small as we like. So $\Psi(x+iy)=h(x)+iy$ satisfies everything except the Lipschitz condition.

## 12. Literature (searched 08:40–08:55 PT, after the proofs had been written)

Positive elementary solutions are the "critical measures" of Martínez-Finkelshtein and Rakhmanov (Comm. Math. Phys. 302 (2011), arXiv:0902.0193) with finitely many fixed points, in the case of pairwise disjoint supporting arcs. In that paper it is asked whether every positive solution of finite energy is critical with respect to a polar set; Theorem 5 is an approximation theorem in this direction, without the assumption of finite energy. For the line see Poltoratski–Remling (arXiv:1005.2149). The step from an $\ell^2$ bound with off-diagonal decay to an $\ell^\infty$ bound is in the spirit of Jaffard's theorem on matrices with polynomial decay. I found no statement like Theorem 5 or Theorem 6. **Verdict:** apparently new.

## 13. Disclosures

The same as in Part I, Section 12. No file of the target folder except the two statements files was opened.
