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
