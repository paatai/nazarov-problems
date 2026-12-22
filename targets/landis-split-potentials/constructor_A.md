Curated by Paata Ivanisvili

# Landis' conjecture for potentials that split off one variable (N097, N098)

## Claims (complete statements)

Notation: $n\ge2$, $x=(x_1,x')\in\mathbb R\times\mathbb R^{n-1}$, $\Delta=\partial_1^2+\Delta'$. All functions may be complex-valued unless "real" is said. Solutions are weak solutions in $H^1_{\rm loc}$ (they are then in $W^{2,q}_{\rm loc}$ for every $q<\infty$, hence $C^1$).

> **Theorem 1 (whole space, one-directional decay, sharp constant).** Let $V_1\in L^\infty(\mathbb R)$, $V_2\in L^\infty(\mathbb R^{n-1})$, $p\ge0$, $c\in\mathbb C$, and $|V_1(t)-c|\le p$ for a.e. $t$. Let $u$ solve
> $$\Delta u+\bigl(V_1(x_1)+V_2(x')\bigr)u=0\quad\text{in }\mathbb R^n,\qquad |u(x)|\le C_0e^{-\kappa|x_1|}\ \ (x\in\mathbb R^n)$$
> with some $C_0<\infty$ and some $\kappa>\sqrt{2p}$. Then $u\equiv0$. (For real $V_1$ one can take $2p=\operatorname{ess\,sup}V_1-\operatorname{ess\,inf}V_1$. Nothing is assumed about decay in $x'$, and the constant does not depend on $V_2$.)
>
> *Optimality.* For all $n\ge2$, $p>0$ and $0<\kappa<\sqrt{2p}$ there are real bounded $V_1,V_2$ with $|V_1|\le p$ and a real solution $u\not\equiv0$ with $|u(x)|\le Ce^{-\kappa|x_1|-|x'|}$.
>
> **Corollary 2 (Landis' conjecture in the whole space for split potentials, exponential form).** Let $|V|\le k^2$ a.e. in $\mathbb R^n$, $k>0$, let $\Delta u+Vu=0$ in $\mathbb R^n$ and $|u(x)|\le Ce^{-\kappa|x|}$. Then $u\equiv0$ in each of the following cases:
> (a) $V(x)=V_1(x_1)+V_2(x')$ with bounded complex-valued $V_1,V_2$, and $\kappa>\sqrt2\,k$;
> (b) $V(x)=\sum_{j=1}^nV_j(x_j)$ with bounded real $V_j$, and $\kappa>k\sqrt{2/n}$. (For $n=2$: $\kappa>k$, the constant in the question of Kondrat'ev and Landis, who pose it for the exterior of a ball.)
>
> **Theorem 3 (potentials that split only in the half-space $\{x_1>R_0\}$, where $x_1$ is the variable that splits off; superexponential form).** Let $R_0\in\mathbb R$, $\Omega\supset\{x_1>R_0\}$ a connected open set, $V\in L^\infty(\Omega)$ with $V(x)=V_1(x_1)+V_2(x')$ for a.e. $x$ with $x_1>R_0$, where $V_1\in L^\infty(R_0,\infty)$, $V_2\in L^\infty(\mathbb R^{n-1})$. Let $\Delta u+Vu=0$ in $\Omega$, and assume one of:
> (i) $V_2$ is real, and for every $\kappa>0$ there is $C_\kappa$ with $\|u(x_1,\cdot)\|_{L^2(\mathbb R^{n-1})}\le C_\kappa e^{-\kappa x_1}$ for $x_1>R_0$;
> (ii) $V_2$ is complex, and there are $C,c,\epsilon>0$ with $\|u(x_1,\cdot)\|_{L^2(\mathbb R^{n-1})}\le C\exp(-c\,|x_1|^{1+\epsilon})$ for $x_1>R_0$.
> Then $u\equiv0$ in $\Omega$. ($V_1$ may be complex in both cases. $V$ is an arbitrary bounded function outside the half-space.)
>
> **Proposition 4 (one variable cannot be replaced by two, for complex potentials).** There are $W\in L^\infty(\mathbb R^2;\mathbb C)$ and $u\not\equiv0$ on $\mathbb R^4=\mathbb R^2_y\times\mathbb R^2_z$ with $\Delta u+(W(y)+W(z))u=0$ and $|u(x)|\le C\exp(-c|x|^{4/3})$.

- **Problems.** N097 and N098 (catalog P128-Q1, P128-Q2): Landis' conjecture for real potentials in the plane and in dimension $n\ge3$. This is a natural special case.
- **Times (PT, Monday 21 December 2026).** Work started 15:44; last revision: see the last line.
- **STATUS: PROVED (constructor's proof, not yet audited).** Self-contained up to textbook facts and Meshkov's theorem (used only in Proposition 4).
- **Relation to the unrefereed claims on the two sheets.** Those claims are counterexamples for general real potentials. Our results are independent of them and remain new if they are right; combined with them (decay $e^{-c|x|\sqrt{\log|x|}}$ in the plane, $e^{-c|x|^{4/3}}$ for $n\ge3$) Theorem 3(i) says that for no unit vector $e$ and no $R$ does the potential there have the form $V_1(x\cdot e)+V_2(x-(x\cdot e)e)$ in the half-space $\{x\cdot e>R\}$.
- **Not claimed.** Nothing for general potentials. No sharp constant for decay in all directions (Corollary 2). Corollary 2 is about solutions in the whole space, not in the exterior of a ball. In case (b) for real continuous $V_j$ the result was announced earlier, without proof, also for exterior domains (Sitnik, see §7). The result is modest: for real $V_2$ and $u(x_1,\cdot)\in L^2$ it follows quickly from the spectral theorem (last remark of §3).

---

## 1. Claim ledger

| id | claim | tag |
|---|---|---|
| T1 | Theorem 1, uniqueness | [proved] §§2–3 |
| T1s | Theorem 1, optimality of $\sqrt{2p}$ | [proved] §4 |
| C2 | Corollary 2 | [proved] §4 |
| T3 | Theorem 3 | [proved] §5 |
| P4 | Proposition 4 | [proved], quoting Meshkov's theorem, §4 |

**Idea.** Separate the variable $x_1$: for each energy $E\in\mathbb C$ integrate $u$ against the solutions $\psi_E$ of the one-dimensional equation. The transform $\hat u(E,x')$ solves $(-\Delta'-V_2+E)\hat u=0$, so it vanishes for large $\operatorname{Re}E$ by the maximum principle, for any $V_2$. The decay of $u$ in $x_1$ makes $\hat u$ analytic in $E$ in a
region that contains the numerical range of the one-dimensional operator as soon as $\kappa>\sqrt{2p}$. So $\hat u=0$ there, and a Liouville argument gives $u=0$. In a half-space the same transform produces the local resolvent of the Cauchy data.

---

## 2. One-dimensional facts

Replacing $V_1,V_2$ by $V_1-c,V_2+c$ we assume $c=0$: $|V_1|\le p$ a.e. For $E\in\mathbb C$ consider $\psi''+(V_1+E)\psi=0$ on $\mathbb R$; let $\psi_{1,E},\psi_{2,E}$ be the solutions with $(\psi,\psi')(0)=(1,0)$ and $(0,1)$. For each $t$, $\psi_{j,E}(t)$ and $\psi_{j,E}'(t)$ are entire in $E$ (Picard series), and $\psi_1\psi_2'-\psi_1'\psi_2=1$. For $\nu>0$ let
$$g_\nu(E)=\frac1{2\nu}\operatorname*{ess\,sup}_{t\in\mathbb R}|\nu^2-E-V_1(t)|.$$

**Lemma 1.** If $\psi''+(V_1+E)\psi=0$ and $S=|\psi'|^2+\nu^2|\psi|^2$, then $S(t)\le S(\tau)e^{2g_\nu(E)|t-\tau|}$ for all $t,\tau$.
*Proof.* $S'=2\operatorname{Re}\bigl(\overline{\psi'}(\psi''+\nu^2\psi)\bigr)=2\operatorname{Re}\bigl(\overline{\psi'}(\nu^2-E-V_1)\psi\bigr)$, so $|S'|\le|\nu^2-E-V_1|\,2|\psi'||\psi|\le\frac{|\nu^2-E-V_1|}\nu S\le2g_\nu(E)S$. $\square$

Let $\mathcal O_\kappa=\{E\in\mathbb C:\ g_\nu(E)<\kappa\text{ for some }\nu>0\}$. It is open, since $|g_\nu(E)-g_\nu(E')|\le|E-E'|/2\nu$; and near each $E_0\in\mathcal O_\kappa$ there are $\nu,g<\kappa,C$ with $|\psi_{j,E}(t)|+|\psi_{j,E}'(t)|\le Ce^{g|t|}$. Let
$$\mathcal W=\{s+w:\ s\ge0,\ w\in\mathbb C,\ |w|\le p\}\quad\text{(closed, convex)}.$$

**Lemma 2.** Let $\kappa>\sqrt{2p}$. (a) $\mathcal W\subset\mathcal O_\kappa$. (b) For every $m>0$ there is $s_1$ such that for $E=s+w$, $s\ge s_1$, $|w|\le m$, and $\nu=\sqrt{s+1}$: $g_\nu(E)\le\frac\kappa2$.
*Proof.* (a) Let $E=s+w\in\mathcal W$. If $p>0$ take $\nu^2=s+2p$: $|\nu^2-E-V_1|\le|2p-w|+p\le4p$, so $g_\nu(E)\le\frac{4p}{2\sqrt{s+2p}}\le\frac{4p}{2\sqrt{2p}}=\sqrt{2p}<\kappa$. If $p=0$, then $E=s$, $V_1=0$; take $\nu^2=s+\eta^2$: $g_\nu(E)=\frac{\eta^2}{2\sqrt{s+\eta^2}}\le\frac\eta2<\kappa$ for small $\eta$. (b) $|\nu^2-E-V_1|\le1+m+p$. $\square$

Let $H=-\frac{d^2}{dt^2}-V_1$ in $L^2(\mathbb R)$ with domain $H^2(\mathbb R)$. For $\|\phi\|=1$, $\langle H\phi,\phi\rangle=\|\phi'\|^2-\langle V_1\phi,\phi\rangle\in\mathcal W$. So $\|(H-E)\phi\|\ge\operatorname{dist}(E,\mathcal W)\|\phi\|$, and $H-E$ is injective with closed range for $E\notin\mathcal W$; it is invertible for $E\to-\infty$ (Neumann series), and $\mathbb C\setminus\mathcal W$
is connected, so by stability of the index $\mathbb C\setminus\mathcal W\subset\rho(H)$ and
$$\|(H-E)^{-1}\|\le\frac1{\operatorname{dist}(E,\mathcal W)}\qquad(E\notin\mathcal W).\tag{2.1}$$

**Lemma 3 (completeness).** Let $\kappa>\sqrt{2p}$, let $\mathcal O'$ be the connected component of $\mathcal O_\kappa$ that contains $\mathcal W$, and let $f\in C(\mathbb R)$, $|f(t)|\le C_fe^{-\kappa|t|}$. If $\int_{\mathbb R}f\psi_{j,E}\,dt=0$ for $j=1,2$ and all $E\in\mathcal O'$, then $f\equiv0$.

*Proof.* For $E\in\mathcal O'$ let $k_E(t,\tau)=\psi_{1,E}(t)\psi_{2,E}(\tau)-\psi_{2,E}(t)\psi_{1,E}(\tau)$ and $g_E(t)=\int_{-\infty}^tk_E(t,\tau)f(\tau)d\tau$. As a function of $t$, $k_E(\cdot,\tau)$ solves the equation with $k_E(\tau,\tau)=0$, $\partial_tk_E(\tau,\tau)=-1$. So $-g_E''-V_1g_E-Eg_E=f$, and by Lemma 1 $|k_E(t,\tau)|\le\frac1\nu e^{g|t-\tau|}$,
where $\nu>0$ is chosen with $g:=g_\nu(E)<\kappa$. For $t\le0$ this gives $|g_E(t)|\le\frac{C_f}\nu\int_{-\infty}^te^{g(t-\tau)+\kappa\tau}d\tau=\frac{C_f}{\nu(\kappa-g)}e^{-\kappa|t|}$. The hypothesis says $\int_{\mathbb R}k_E(t,\tau)f(\tau)d\tau=0$, so $g_E(t)=-\int_t^\infty k_E(t,\tau)f(\tau)d\tau$ and the same bound holds for $t\ge0$. Hence
$$|g_E(t)|\le\frac{C_f}{\nu(\kappa-g_\nu(E))}\,e^{-\kappa|t|}\quad(t\in\mathbb R),\qquad g_E\in H^2(\mathbb R),\quad(H-E)g_E=f.\tag{2.2}$$
$E\mapsto g_E$ is analytic from $\mathcal O'$ to $L^2(\mathbb R)$ (pointwise analytic and locally bounded). For $E\in\mathcal O'\setminus\mathcal W$, $g_E=(H-E)^{-1}f$. Since $\mathcal W\subset\mathcal O'$, the function $\mathcal F(E)=g_E$ on $\mathcal O'$, $\mathcal F(E)=(H-E)^{-1}f$ on $\mathbb C\setminus\mathcal W$, is well defined and entire.

$\mathcal F$ is bounded: if $\operatorname{dist}(E,\mathcal W)\ge1$, then $\|\mathcal F(E)\|\le\|f\|$ by (2.1). If $\operatorname{dist}(E,\mathcal W)<1$, then $E=s+w$ with $s\ge0$, $|w|\le p+1$. Let $s_1$ be as in Lemma 2(b) with $m=p+1$. For $s<s_1$ these $E$ form a bounded set. The set $\{s+w:s\ge s_1,|w|\le p+1\}$ is connected, is contained in $\mathcal O_\kappa$ and meets
$\mathcal W$, so it lies in $\mathcal O'$, and (2.2) with $\nu=\sqrt{s+1}$ gives $|g_E(t)|\le\frac{2C_f}{\kappa}e^{-\kappa|t|}$. By Liouville's theorem $\mathcal F$ is constant, and by (2.1) it tends to $0$ as $E\to-\infty$. So $\mathcal F=0$ and $f=(H-E)\mathcal F(E)=0$. $\square$

---

## 3. Proof of Theorem 1 (uniqueness)

Let $u$ be as in Theorem 1, $c=0$. By interior estimates $|\nabla u(x)|\le C\sup_{B(x,1)}|u|\le C'e^{-\kappa|x_1|}$. For $E\in\mathcal O_\kappa$ put
$$\hat u_j(E,x')=\int_{\mathbb R}u(t,x')\psi_{j,E}(t)\,dt,\qquad j=1,2.$$
The integral converges absolutely, locally uniformly in $E$ and uniformly in $x'$. So $\hat u_j(E,\cdot)$ is bounded and continuous, and $\hat u_j(\cdot,x')$ is analytic in $\mathcal O_\kappa$.

**Step 1 (equation).** $(-\Delta'-V_2+E)\hat u_j(E,\cdot)=0$ in $\mathcal D'(\mathbb R^{n-1})$. Indeed, let $\varphi\in C_c^\infty(\mathbb R^{n-1})$ and $\psi=\psi_{j,E}$. As $u\in W^{2,2}_{\rm loc}$, Fubini and integration by parts give
$$\int_{-R}^R\!\int u\,\psi\,(-\Delta'\varphi-V_2\varphi+E\varphi)\,dx'dt=\int_{-R}^R\!\int(\partial_1^2u+V_1u+Eu)\,\psi\varphi\,dx'dt=\int\Bigl[\partial_1u\,\psi-u\,\psi'\Bigr]_{t=-R}^{t=R}\varphi\,dx',$$
because $-\Delta'u-V_2u=\partial_1^2u+V_1u$ and $\psi''+(V_1+E)\psi=0$. Let $R\to\infty$; the right-hand side tends to $0$ since $|\psi|+|\psi'|\le Ce^{g|t|}$, $g<\kappa$.

**Step 2 (large $\operatorname{Re}E$).** Let $b=\operatorname{ess\,sup}\operatorname{Re}V_2$ and $E\in\mathcal O_\kappa$, $\operatorname{Re}E\ge b+\delta$, $\delta>0$. Then $w=\hat u_j(E,\cdot)=0$. Indeed $w\in W^{2,q}_{\rm loc}$, $\Delta'w=(E-V_2)w$, so $v=|w|^2$ satisfies $\Delta'v=2|\nabla'w|^2+2\operatorname{Re}(E-V_2)|w|^2\ge2\delta v$, and $v$ is bounded. Let
$\Phi(x')=\sum_{i=1}^{n-1}\cosh(\sqrt{2\delta}\,x'_i)$, so $\Delta'\Phi=2\delta\Phi$ and $\Phi\to\infty$ at infinity. For $\eta>0$ the open set $\{v>\eta\Phi\}$ is bounded, and there $\Delta'(v-\eta\Phi)\ge2\delta(v-\eta\Phi)>0$; by the maximum principle it is empty. Let $\eta\to0$.

**Step 3 (continuation).** By Lemma 2(a) and the connectedness of $\mathcal W$, $\mathcal W$ lies in one component $\mathcal O'$ of $\mathcal O_\kappa$. Fix $x'$. The analytic function $\hat u_j(\cdot,x')$ vanishes on the open set $\mathcal O'\cap\{\operatorname{Re}E>b\}$, which is not empty since it contains large real numbers. So $\hat u_j(E,x')=0$ for all $E\in\mathcal O'$, $j=1,2$.

**Step 4.** By Lemma 3 with $f=u(\cdot,x')$, $u(\cdot,x')=0$ for every $x'$. $\square$

*Remark (cylinders).* The same proof works on $\mathbb R\times X$ for a compact Riemannian manifold $X$ without boundary (for example a flat torus), with $\Delta'=\Delta_X$: in Step 2 integrate $\bar w(-\Delta_Xw+(E-V_2)w)=0$ over $X$. So a nonzero solution for a split potential on a cylinder never decays faster than $e^{-\kappa|t|}$, $\kappa>\sqrt{2p}$, in both directions, while for general
real potentials on $\mathbb R\times\mathbb T^d$, $d\ge3$, decay $e^{-c|t|^{4/3}}$ is possible (Filonov–Krymskii).

*Remark (a shorter proof in the self-adjoint case, and a check of the constant).* Let $V_2$ be real and $\|u(t,\cdot)\|_{L^2(\mathbb R^{n-1})}\le Ce^{-\kappa|t|}$. A unitary map $\mathcal U:L^2(\mathbb R^{n-1})\to L^2(Y,\mu)$ turns $A=-\Delta'-V_2$ into multiplication by a real function $a(y)$. For $\mu$-a.e. $y$ the function
$\theta(t)=(\mathcal Uu(t,\cdot))(y)$ satisfies $\theta''+(V_1-a(y))\theta=0$ and, by Fubini, $\int(|\theta|^2+|\theta'|^2)e^{2\kappa'|t|}dt<\infty$ for $\kappa'<\kappa$. If $\theta\not\equiv0$, then $E=-a(y)$ is an eigenvalue of $H$, so $E\in\mathcal W$, and Lemmas 1 and 2(a) give $|\theta'|^2+\nu^2|\theta|^2\ge ce^{-2g|t|}$ with $g\le\sqrt{2p}$ (any $g>0$ if $p=0$), a contradiction for $\kappa'>g$.
This proves Theorem 1 for real $V_2$ under the extra $L^2$ assumption, hence Corollary 2 for real $V_2$; on a half-line the same argument with superexponential decay proves Theorem 3(i). The transform in $x_1$ is needed for complex $V_2$ and when nothing is assumed about $x'$.

---

## 4. Optimality, Corollary 2, Proposition 4

**Optimality.** Let $V_1=p$ for $|t|<L$, $V_1=-p$ for $|t|\ge L$. The essential spectrum of $H=-\partial_t^2-V_1$ is $[p,\infty)$, $H\ge-p$, and a Dirichlet test function on $(-L,L)$ gives $\inf\sigma(H)\le-p+(\frac\pi{2L})^2$. For $L$ large this is $<p$, so there is an eigenfunction $\phi_1$ with eigenvalue $E_L\le-p+(\frac\pi{2L})^2$, and
$\phi_1''=(p-E_L)\phi_1$ for $|t|>L$; hence $|\phi_1|\le Ce^{-\alpha|t|}$, $\alpha=\sqrt{p-E_L}\ge\sqrt{2p-(\pi/2L)^2}$. Choose $L$ with $\alpha\ge\kappa$. Let $\phi_2(x')=e^{-\sqrt{1+|x'|^2}}$ and $V_2=E_L-\frac{\Delta'\phi_2}{\phi_2}$, a bounded real function. Then $u=\phi_1(x_1)\phi_2(x')$ satisfies
$\Delta u=(-V_1-E_L)u+(E_L-V_2)u=-(V_1+V_2)u$ and $|u|\le Ce^{-\kappa|x_1|-|x'|}$. $\square$

**Corollary 2.** (a) By Fubini there is $x_0'$ with $|V_1(t)+V_2(x_0')|\le k^2$ for a.e. $t$. So the hypothesis of Theorem 1 holds with $c=-V_2(x_0')$, $p=k^2$, and $\sqrt{2p}=\sqrt2k$. (b) $\sum_j(\operatorname{ess\,sup}V_j-\operatorname{ess\,inf}V_j)=\operatorname{ess\,sup}V-\operatorname{ess\,inf}V\le2k^2$, so for some $j$ the oscillation of $V_j$ is $\le2k^2/n$. Apply Theorem 1 with $x_j$ in the role of
$x_1$ and $2p=2k^2/n$; $|u|\le Ce^{-\kappa|x|}\le Ce^{-\kappa|x_j|}$. $\square$

**Proposition 4.** Meshkov [Me] constructed $W\in L^\infty(\mathbb R^2;\mathbb C)$ and $f\not\equiv0$ with $\Delta f+Wf=0$ in $\mathbb R^2$ and $|f(y)|\le C\exp(-c|y|^{4/3})$. Let $u(y,z)=f(y)f(z)$. Then $\Delta u+(W(y)+W(z))u=0$, and $|y|^{4/3}+|z|^{4/3}\ge(|y|^2+|z|^2)^{2/3}$. $\square$

---

## 5. Proof of Theorem 3

Write $U(t)=u(t,\cdot)$. For $t_0>R_0+1$ interior estimates, $|u(x)|^2+|\nabla u(x)|^2\le C\int_{B(x,1)}|u|^2$, integrated over $x'$, show that $U(t),\partial_tU(t)\in L^2(\mathbb R^{n-1})$ for $t\ge t_0$, with decay in $t$ as in the hypothesis (for (ii) with another $c$). *We show $U(t_0)=0$ and $\partial_tU(t_0)=0$.* As $t_0>R_0+1$ is arbitrary, $u=0$ for $x_1>R_0+1$, and then $u\equiv0$ in the
connected set $\Omega$ by unique continuation for $\Delta u+Vu=0$ with bounded $V$.

Extend $V_1$ by $0$ to $\mathbb R$. Let $\psi_{1,E},\psi_{2,E}$ solve $\psi''+(V_1+E)\psi=0$ on $[t_0,\infty)$ with $(\psi,\psi')(t_0)=(1,0)$, $(0,1)$. With $\nu=\nu(E)=\sqrt{|E|+\|V_1\|_\infty+1}\ge1$ we have $g_\nu(E)\le\nu$, so by Lemma 1 $|\psi_{j,E}(t)|\le e^{\nu(t-t_0)}$ and $|\psi'_{j,E}(t)|\le\nu e^{\nu(t-t_0)}$. Hence
$$F_j(E)=\int_{t_0}^\infty U(t)\psi_{j,E}(t)\,dt\in L^2(\mathbb R^{n-1})$$
is an entire function of $E$ with values in $L^2(\mathbb R^{n-1})$. As in Step 1 of §3, now with a boundary term at $t_0$, for $A=-\Delta'-V_2$ with domain $H^2(\mathbb R^{n-1})$:
$$(A+E)F_1(E)=a_1:=-\partial_tU(t_0),\qquad(A+E)F_2(E)=a_2:=U(t_0)\tag{5.1}$$
(first in $\mathcal D'$; then $\Delta'F_j\in L^2$, so $F_j(E)\in H^2$).

**Case (i), $V_2$ real.** $\operatorname{Im}\langle(A+E)F,F\rangle=\operatorname{Im}E\,\|F\|^2$, so $\|F_j(E)\|\le\|a_j\|/|\operatorname{Im}E|$ for $\operatorname{Im}E\ne0$. An entire function with this bound is $0$: for real $x_0$ and $r>0$ let $G(E)=((E-x_0)^2-r^2)F_j(E)$. On $|E-x_0|=r$, $|(E-x_0)^2-r^2|=2r|\operatorname{Im}E|$, so $\|G\|\le2r\|a_j\|$ there, and by the maximum principle
$r^2\|F_j(x_0)\|=\|G(x_0)\|\le2r\|a_j\|$. Let $r\to\infty$: $F_j=0$ on $\mathbb R$, so $F_j\equiv0$ and $a_j=0$ by (5.1).

**Case (ii), $V_2$ complex.** Let $q=\|V_2\|_\infty$. For $F\in H^2$: $|\langle(A+E)F,F\rangle|\ge(|\operatorname{Im}E|-q)\|F\|^2$ and $\ge(\operatorname{Re}E-q)\|F\|^2$. So $\|F_j(E)\|\le\|a_j\|$ outside the half-strip $\Sigma=\{\operatorname{Re}E<q+1,\ |\operatorname{Im}E|<q+1\}$, and $\|F_j(E)\|\to0$ as $E\to+\infty$. In $\Sigma$,
$$\|F_j(E)\|\le C\int_0^\infty e^{\nu\tau-c'\tau^{1+\epsilon}}d\tau\le C\exp\bigl(C\nu^{(1+\epsilon)/\epsilon}\bigr)\le C\exp\bigl(C(1+|E|)^{(1+\epsilon)/(2\epsilon)}\bigr).$$
This is much smaller than $\exp(\exp(\frac{\pi|E|}{4(q+1)}))$, so by the Phragmén–Lindelöf principle in the half-strip $\Sigma$ (width $2(q+1)$), applied to $\langle F_j(E),\phi\rangle$, $\|\phi\|=1$, we get $\|F_j\|\le\|a_j\|$ in $\Sigma$. So $F_j$ is bounded and entire, hence constant, hence $0$; and $a_j=0$ by (5.1). $\square$

*Remark.* If $|u(x)|\le C_\kappa e^{-\kappa|x|}$ for every $\kappa$ (resp. $|u(x)|\le C\exp(-c|x|^{1+\epsilon})$) in the half-space, then (i) (resp. (ii)) holds. After a rotation: the weak form of Landis' conjecture (decay $\exp(-|x|^{1+\varepsilon})$) is true, also for complex potentials, for every bounded $V$ such that for some unit vector $e$ and some $R$, $V(x)=V_1(x\cdot e)+V_2(x-(x\cdot e)e)$ for $x\cdot e>R$; for example if in this half-space $V$ depends only on $x\cdot e$, or does not depend on $x\cdot e$. The direction of the half-space has to be the direction that splits off.

---

## 6. Bearing on the sheets

- **N097 (plane, real potentials, exponential form).** True in the whole plane for $V(x,y)=V_1(x)+V_2(y)$, with the constant of the original question ($|V|\le k^2$, decay $e^{-(k+\varepsilon)|x|}$). No sign, decay or smoothness of $V$ is needed. For general real potentials the known refereed theorem needs $e^{-C|x|\sqrt{\log|x|}}$.
- **N098 ($n\ge3$).** Strong and weak form hold for $V=V_1(x_1)+V_2(x')$ with arbitrary bounded $V_2$ of $n-1$ variables; the weak form holds if $V$ splits only in a half-space orthogonal to the direction that splits off.
- **What stays open.** General potentials. A natural next step: potentials $V_1(x_1)+V_2(x')+V_3(x)$ with a small or localized coupling $V_3$ on the whole space in the exponential form; and the exponential form in half-spaces or exterior domains (for $V=V_1(x_1)$ this is Sitnik's theorem; for sums of functions of one variable he announced it).

## 7. Literature, novelty, credit

**Closest known results.** S. M. Sitnik [S23] (full text read; also §7.2 of the monograph text arXiv:2210.02246 by V. V. Katrakhov and Sitnik): if $q=q(x_1)$ is continuous, $|q|\le\lambda^2$, $\Delta u-qu=0$ for $|x|\ge R_0$ and $|u|\le Ce^{-(\lambda+\varepsilon)|x|}$, then $u\equiv0$ (transmutation operators); the radial case is mentioned. In §3 of [S23] ("Possible generalizations") one sentence says, without
proof or constants, that the results "carry over to potentials that are sums of one-dimensional potentials of the considered types in each variable". His setting is an exterior domain with exponential decay in all directions, which is more general than Corollary 2 in this respect. So for real $V=\sum_jV_j(x_j)$ the statement was announced there, and for $n=2$ possibly with the same constant. For $V=V_1(x_1)$ alone his constant ($\lambda$, for decay in all directions) is better than Corollary 2(a).
L. Rossi (*The Landis conjecture with sharp rate of decay*, arXiv:1807.00341): dimension one and radial operators, real coefficients. D. Elton (arXiv:1703.06194): no superexponential decay for certain periodic potentials in exterior domains of $\mathbb R^2,\mathbb R^3$, and an abstract theorem (as quoted by Filonov–Krymskii, Theorem 0.4): if $A\ge0$ is self-adjoint, its positive spectrum has arbitrarily large gaps and $\|\phi''-A\phi\|\le C\|\phi\|$ on $(0,\infty)$, then a superexponentially decaying $\phi$ vanishes. In Theorem 3 no gaps are needed, because $V_1(x_1)$ commutes with $-\Delta'-V_2$. N. Filonov, S. Krymskii (arXiv:2311.14491): cylinders. S. Agmon, L. Nirenberg [AN]: uniqueness at infinity for abstract equations such as $U''=AU$, by Phragmén–Lindelöf arguments; for constant $V_1$ Theorem 3 is a statement of this type (we have not compared the hypotheses in detail). V. Z. Meshkov [Me]: the complex counterexample.

**Searched (21 December 2026).** arXiv: "Landis conjecture" (30 records, all titles and abstracts scanned for "separable", "separation of variables", sums), Landis with separable / separation of variables / half-space / Fourier / cylinder / periodic, "superexponentially decaying solutions"; the survey arXiv:2412.00788v2 (full text searched for the phrases "separable", "separation of variables", "one variable", "sum of", "product", "transmutation" and for Sitnik's name: no occurrence); one web search, which led to [S23]; zbMATH "Landis conjecture" (41 records, all titles read). Not searched: MathSciNet.

**Verdicts.** Theorem 1 with a general $V_2(x')$ of $n-1\ge2$ variables, with complex potentials, and with the sharp one-directional constant $\sqrt{2p}$: NEW AS FAR AS WE CAN TELL. Corollary 2(b): ANNOUNCED without proof for real continuous potentials in [S23]; we give a proof in the whole space, and the constant $k\sqrt{2/n}$ is new as far as we can tell for $n\ge3$. Theorem 3: NEW AS FAR AS WE CAN TELL for non-constant $V_1$; for constant $V_1$ close to classical abstract results [AN]. Proposition 4: an immediate
consequence of Meshkov's theorem. The tools (separation of variables, the spectral theorem, analytic continuation in the energy, numerical range, local resolvents) are standard; the results are not deep, but complete.

## 8. Points for the auditor

1. Lemma 2(a): the choice $\nu^2=s+2p$ and the resulting constant $\sqrt{2p}$, for complex $E$ and complex $V_1$.
2. Lemma 3: that the two definitions of $\mathcal F$ agree on $\mathcal O'\setminus\mathcal W$, and boundedness near the positive real direction (Lemma 2(b), connectedness).
3. §3, Step 1: boundary terms; Step 2: only boundedness of $w$ in $x'$ is used; Step 3: the region of large $\operatorname{Re}E$ and $\mathcal W$ lie in the same component.
4. §5: sign and form of (5.1); the growth of $F_j$ in case (ii) and the Phragmén–Lindelöf principle in a half-strip.
5. Corollary 2(b): additivity of the oscillation for sums of functions of different variables.
6. Novelty relative to the last paragraph of [S23], §3.

Weakest point: novelty of case (b) of Corollary 2 (announced before). Mathematically the most delicate step is Lemma 3.

## 9. Proposed sheet text (for N098; for N097 the same with $n=2$)

```latex
claimed, audit pending --- partial result: potentials that split off one variable.

\begin{quote}
\emph{Theorem.} Let $n\ge2$, $x=(x_1,x')\in\mathbb R\times\mathbb R^{n-1}$, and let $V_1\in L^\infty(\mathbb R)$, $V_2\in L^\infty(\mathbb R^{n-1})$ be complex-valued
with $|V_1-c|\le p$ a.e.\ for some $c\in\mathbb C$, $p\ge0$. If $\Delta u+(V_1(x_1)+V_2(x'))u=0$ in $\mathbb R^n$ and
$|u(x)|\le Ce^{-\kappa|x_1|}$ with $\kappa>\sqrt{2p}$, then $u\equiv0$. The constant $\sqrt{2p}$ is optimal, already for real potentials.
\emph{Consequences.} In the whole space, the exponential form of Landis' conjecture holds for all potentials $V=V_1(x_1)+V_2(x')$, $|V|\le k^2$, for decay
$e^{-\kappa|x|}$ with $\kappa>\sqrt2\,k$; for real $V=\sum_jV_j(x_j)$ it holds with $\kappa>k\sqrt{2/n}$, in particular in the plane with $\kappa>k$.
\emph{Half-spaces.} If a bounded $V$ has the form $V_1(x_1)+V_2(x')$ only for $x_1>R_0$ (the same variable $x_1$) and is arbitrary elsewhere, then
$|u(x)|\le\exp(-|x|^{1+\varepsilon})$ for large $|x|$ implies $u\equiv0$ (complex potentials allowed).

\emph{Proof in brief.} Integrate $u$ in $x_1$ against the solutions $\psi_E$ of $\psi''+(V_1+E)\psi=0$. The transform $\hat u(E,x')$ solves
$(-\Delta'-V_2+E)\hat u=0$, so it vanishes for large $\operatorname{Re}E$ by the maximum principle. If $\kappa>\sqrt{2p}$, it is analytic in a
connected neighbourhood of the numerical range of $-\partial_1^2-V_1$, so it vanishes there; then the resolvent of this operator applied to
$u(\cdot,x')$ extends to a bounded entire function, and $u=0$ by Liouville's theorem. In a half-space the same transform gives an entire
extension of the resolvent of $-\Delta'-V_2$ applied to the Cauchy data, which must vanish.

\emph{Credit.} For continuous $V=V_1(x_1)$, in exterior domains and for decay in all directions, Landis' conjecture was proved by Sitnik
\cite{Sit23}, who also announced, without proof, the case of sums of functions of one variable. For real $V_2$ and solutions in $L^2$ of $x'$ the
theorem follows quickly from the spectral theorem. By Meshkov's example \cite{Mes92} the theorem fails for complex potentials $W(x_1,x_2)+W(x_3,x_4)$.
\end{quote}

% new bibliography entry
\bibitem{Sit23} S.~M.~Sitnik, \emph{On the decay rate of solutions to the stationary Schr\"odinger equation with a potential depending on one
variable} (Russian), Itogi Nauki i Tekhniki. Sovrem.\ Mat.\ Pril.\ Temat.\ Obz.\ \textbf{225} (2023), 115--122;
DOI 10.36535/0233-6723-2023-225-115-122.
```

## 10. References

- [Me] V. Z. Meshkov, *On the possible rate of decay at infinity of solutions of second order partial differential equations*, Math. USSR Sb. 72 (1992), 343–360 (as cited on the sheets).
- [S23] S. M. Sitnik, Itogi Nauki i Tekhniki. Sovrem. Mat. Pril. Temat. Obz. 225 (2023), 115–122, DOI 10.36535/0233-6723-2023-225-115-122 (Russian; full text read).
- [AN] S. Agmon, L. Nirenberg, *Properties of solutions of ordinary differential equations in Banach space*, Comm. Pure Appl. Math. 16 (1963), 121–239 (not read; cited for comparison).
- V. V. Katrakhov, S. M. Sitnik, *Transmutation method and boundary-value problems for singular elliptic equations*, arXiv:2210.02246, §7.2.

Last revision: 16:08 PT, 21 December 2026 (after one internal read-through by a fresh reader, which found no error in the proofs; its corrections of scope and credit are included).
