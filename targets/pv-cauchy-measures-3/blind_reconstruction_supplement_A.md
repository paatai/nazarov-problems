Curated by Paata Ivanisvili

# Blind reconstruction (level 1) of `blind_statements_supplement_A.md` (N054, Theorems 5 and 6)

Started 08:01 PT, 22 December 2026. Statements file: md5 4a62ebd17b0ae6d18b7f2b7b90f22526. "Part I" is my report `blind_reconstruction_A.md`; its facts (F1)–(F5), Lemma 4, Lemma 5 and (E1) are used here. Nothing else of the target folder was opened.

## 0. Verdicts

| Statement | Verdict | Where |
|---|---|---|
| Theorem 5, "if" | **VALID**; true for all complex $\nu$ without atoms and all elementary solutions without atoms | §2 |
| Theorem 5, "only if", positive $\nu$ | **VALID** | §§3–8 |
| Theorem 5, "only if", real $\nu$ | **VALID** | §§3–8 |
| Theorem 6 | **VALID**, if "carried by the arcs $s_j$" means that the $s_j$ are the arcs that define $\nu'$ | §§1, 3–7 |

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
- (3.5) As $\lambda\to1$, the density tends to $1$ on $(-\frac12,\frac12)$, so $\eta(\theta):=\int_{-1/2}^{1/2}|\frac{d\mu_{1-\theta}}{dx}-1|dx\to0$ as $\theta\to0$ (Scheffé).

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
$$\theta,\ \kappa,\ \varepsilon;\quad E',M;\quad R_1,\ D_0=4R_1,\ \lambda_0,\ \varepsilon_1,\ D_1;\quad\varepsilon';\quad\Gamma_0,E'';\quad\omega;\quad\ell;\quad s.$$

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
