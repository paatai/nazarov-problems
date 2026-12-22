Curated by Paata Ivanisvili

# The variance of the number of nodal components III: stationary fields on $\mathbb R^m$ with a bounded spectral density, all levels (supplement for N225 and N094)

Constructor A, third file. Written 22 December 2026, from 04:43 PT; two clarifications at 04:55 PT (Lemma 4: critical points on faces; Proposition 3: $\zeta_\infty^x$, and a remark). [I] = `constructor_A_v2.md`, [II] = `constructor_A2_v2.md`. The results of [I] and [II] do not depend on this file.

**STATUS: PROVED** (audit and blind reconstruction pending).
- *Theorem 13.* Let $F$ be a stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths and a bounded spectral density (in the sense that its Bessel constant is finite) that is bounded below on some open set. At every level, for level sets and for excursion sets, the number of the components in a large cube has a variance of volume order and satisfies the central limit theorem. For the nodal set, and at every level if the spectral density is continuous at $0$, the variance divided by the volume converges to a positive constant. The covariance need not be integrable.
- *Consequence for [I].* The constant $\sigma^2(F_p)$ in Theorem 2 of [I] is always the limiting variance per unit volume of the number of the nodal components of $F_p$ in large cubes.

This concerns Question 2 of Sodin's lecture notes (sheet N225). Known before: integrable covariances (Beliaev–McAuley–Muirhead, McAuley).

---

## 0. Claims

**Setting.** $F$ is a centred stationary Gaussian field on $\mathbb R^m$, $m\ge2$, with $C^3$ paths, $K(x)=\mathbb EF(0)F(x)=\int e^{ix\cdot\xi}d\mu(\xi)$, and $\mathcal H$ its reproducing kernel space. The *Bessel constant* $B_F$ is the smallest number with
$$\sum_{p\in\mathcal P}\ \sup_{|q-p|\le1}|h(q)|^2\le B_F\|h\|^2\qquad\text{for all }h\in\mathcal H\text{ and all }\mathcal P\subset\mathbb R^m\text{ with mutual distances}\ge1 .$$
Hypotheses: **(B)** $B_F<\infty$. **(O)** $\mu\ge\varepsilon_0\mathbf 1_Od\xi$ for some $\varepsilon_0>0$ and some non-empty open set $O$.

**Lemma 1.** (a) (B) holds if $\mu$ has a density $\rho$ with $\sum_{z\in\mathbb Z^m}\sup_{z+[0,1]^m}\rho<\infty$, for instance if $\rho$ is bounded with compact support, and also if $\tilde K(x)=\sup_{|y-x|\le1}|K(y)|$ is integrable. (b) If (B) holds, then $\mu$ has a density $\rho\le CB_F$, $\int\tilde K^2dx\le CB_FK(0)$, and $\partial^\alpha K(x)\to0$ as $|x|\to\infty$ for $|\alpha|\le6$.

*Notation.* $\Lambda_R=[-\frac R2,\frac R2]^m$. $\ell\in\mathbb R$ is a level and $\star\in\{\mathrm{LS},\mathrm{ES}\}$. $N_R=N_R(F)$ is the number of the connected components of $\{F=\ell\}$ ($\star=\mathrm{LS}$), respectively of $\{F\ge\ell\}$ ($\star=\mathrm{ES}$), that are contained in the interior of $\Lambda_R$. $V_R=\operatorname{Var}\int_{\Lambda_R}F\,dx$.

> **Theorem 13.** Assume (B) and (O). There are $c=c_\star(\ell)\in\mathbb R$ and $\sigma_o^2=\sigma_{o,\star}^2(\ell)\ge0$ such that, as $R\to\infty$:
> (a) $\operatorname{Var}N_R=c^2V_R+\sigma_o^2R^m+o(R^m)$; here $0\le V_R\le CR^m$, and $\liminf R^{-m}\operatorname{Var}N_R>0$.
> (b) $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}\Rightarrow\mathcal N(0,1)$.
> (c) $c_{\mathrm{LS}}(0)=0$. If $c=0$, or if $\rho$ (after a change on a null set) has a limit $\rho(0)$ at $\xi=0$, then $R^{-m}\operatorname{Var}N_R\to\sigma^2\in(0,\infty)$, $\sigma^2=\sigma_o^2+(2\pi)^m\rho(0)c^2$ (without the last term if $c=0$).
> (d) For $\star=\mathrm{LS}$ and $\ell=0$, $\sigma^2$ is the number $\sigma^2(F)$ of [I, Lemma 9.2].

($c_\star(\ell)=p_U(\ell,0)\,\mathbb E[\mathsf j\,|\det D^2F(0)|\,|\,F(0)=\ell,\nabla F(0)=0]$, $p_U$ the density of $U=(F(0),\nabla F(0))$, $\mathsf j$ the change of the number of components when $F$ is increased near $0$. $-c_\star(\ell)$ should be the derivative in $\ell$ of the mean number of components per unit volume, compare [BMM20]; we do not use this.)

**Corollary 14.** In Theorem 2 of [I] $\sigma^2(F_p)=\lim_{R\to\infty}R^{-m}\operatorname{Var}N_R(F_p)$ (nodal components in cubes) for almost every $p$.

### Claim ledger

| # | Claim | Where | Tag |
|---|---|---|---|
| 1 | Lemma 1 | §1 | [proved] |
| 2 | Lemma 2 (local jumps), Proposition 3 (locality at every level) | §2 | [proved]; the second one by the proof of Theorem 3 of [I] |
| 3 | Lemmas 4–6 (smoothed count, its derivative, replacement) | §3 | [proved]; uses the covariance formula of [BMM25] through Theorem 12 of [II] |
| 4 | Theorem 13 | §4 | [proved]; the lower bound in (a) is Theorem B of the sheet N225 (verified) |
| 5 | Corollary 14 | §4 | [proved] |

---

## 1. Proof of Lemma 1

(a) The first case is shown in the proof of Theorem 12(b) of [II]. In the second case, for points $q_p$ with $|q_p-p|\le1$ and $\|h\|\le1$, $\sum_p|h(q_p)|^2$ is at most the norm of the matrix $(K(q_p-q_{p'}))$, hence at most $\sup_p\sum_{p'}|K(q_p-q_{p'})|\le C\int\tilde{\tilde K}$ with $\tilde{\tilde K}(x)=\sup_{|y-x|\le3}|K(y)|$, which is integrable with $\tilde K$. (b) Cover $\mathbb R^m$ by cubes $Q_a$ of diameter $\frac12$. For $\phi\in C_c(\mathbb R^m)$ by duality
$$\int|\hat\phi|^2d\mu=\Big\|\int\phi(x)K(x-\cdot)dx\Big\|_{\mathcal H}^2=\sup_{\|h\|\le1}\Big|\int\phi h\,dx\Big|^2\le\sup_h\Big(\sum_a\sup_{Q_a}|h|\int_{Q_a}|\phi|\Big)^2\le CB_F\|\phi\|_{L^2}^2 .\tag{1.1}$$
So $\int|\hat\phi|^2d\mu\le C'B_F\int|\hat\phi|^2d\xi$ for all $\phi$, which gives $\mu\le C'B_Fd\xi$. For the second claim take $h=K$, $\|h\|^2=K(0)$. As $F$ has $C^3$ paths, $\int|\xi|^6\rho\,d\xi<\infty$, and the last claim is the Riemann–Lebesgue lemma. $\square$

By (b) the field satisfies Assumption 1 of [BMM25] under (B) and (O). By [I, Lemma 6.1(b)] derivatives of $F$ of order $\le3$ at finitely many points are linearly independent under (O).

*Constants.* $C,c'$ depend on $F$ and $\ell$; $C_s$ also on $s$.

---

## 2. Local jumps at the level $\ell$

We use [I, Lemma 5.1] ($\varrho$-regular functions, $a_\varrho^\pm,b_\varrho^\pm$) and the sets $\mathsf T_\varrho$ of [I, Section 11.1]. Let
$$\mathsf G_\varrho=\{g:\ g\text{ is }\varrho\text{-regular},\ g\notin\mathsf T_\varrho,\ -g\notin\mathsf T_\varrho\}.$$
This set is open in $\{g\in C^3(\bar B_\varrho):g(0)=0,\nabla g(0)=0\}$ in the $C^2$ topology. For $g\in\mathsf G_\varrho$ let $n_+$ be the number of the positive eigenvalues of $D^2g(0)$ and define
- $\mathsf j_\varrho^{\mathrm{LS}}(g)=a_\varrho^+(g)-a_\varrho^-(g)$;
- $\mathsf j_\varrho^{\mathrm{ES}}(g)=1$ if $n_+=0$; $=0$ if $n_+\ge2$; and if $n_+=1$: $=-1$ if the two components $\mathsf D_1,\mathsf D_2$ of $\{g-\varepsilon p>0\}$ near $0$ lie in different components of $\{g-\varepsilon p>0\}\cap\bar B_\varrho$, $=0$ otherwise.

We write $\mathsf j_\varrho$ for $\mathsf j_\varrho^\star$.

**Lemma 2.** (a) $\mathsf j_\varrho$ is locally constant on $\mathsf G_\varrho$ ($C^2$ topology). If $\varrho<\varrho'$, $g\in\mathsf G_\varrho$ and $g$ is $\varrho'$-regular, then $g\in\mathsf G_{\varrho'}$ and $\mathsf j_{\varrho'}(g)=\mathsf j_\varrho(g)$. $\mathsf j_\varrho^{\mathrm{LS}}(-g)=-\mathsf j_\varrho^{\mathrm{LS}}(g)$.
(b) Let $\bar B(x,\varrho)\subset\operatorname{int}\Lambda_R$ and let $A$ be a $C^3$ function near $\Lambda_R$ with $A(x)=\ell$, $\nabla A(x)=0$, such that neither $A$ nor its restrictions to the open faces of $\Lambda_R$ have another critical point with the value $\ell$, and $A(x+\cdot)-\ell\in\mathsf G_\varrho$. If $p\in C^2$, $p(x)>0$ and $\varepsilon>0$ is small, then $N_R(A+\varepsilon p)-N_R(A-\varepsilon p)=\mathsf j_\varrho(A(x+\cdot)-\ell)$.

*Proof.* *Level sets.* By the proof of [I, Lemma 11.1] $b_\varrho^-(g)\ge2$ implies $g\in\mathsf T_\varrho$ and $b_\varrho^+(g)\ge2$ implies $-g\in\mathsf T_\varrho$; so $\mathsf G_\varrho\subset\mathsf{Good}_\varrho$, and (a) is contained in [I, Lemmas 5.1, 5.3]; ($\mathsf T_{\varrho'}\subset\mathsf T_\varrho$ on functions that are regular for both radii). (b) Outside a small ball about $x$ the sets $\{A\pm\varepsilon p=\ell\}\cap\Lambda_R$ correspond to each other by an isotopy that preserves the faces of $\Lambda_R$ and the sphere $\partial B(x,\varrho)$ (stratified isotopy, [BMM25, Lemma 1]). The components counted by $a_\varrho^\pm$ are contained in $\operatorname{int}\Lambda_R$. If there is an arm from the small ball to $\partial B(x,\varrho)$, then exactly one more component meets the small ball, it contains all arms, and it meets $\partial\Lambda_R$ if and only if there is an arm from the small ball to $\partial\Lambda_R$; this does not depend on the sign. All other components correspond to each other.
*Excursion sets.* The case $n_+=0$ is the birth of a component. If $n_+\ge2$, then the positive set near $0$ is connected and non-empty before and after the passage (for $n_+=m$ it is a ball with, respectively without, a small hole), so the number of components that are contained in $\operatorname{int}\Lambda_R$ does not change. Let $n_+=1$; the passage joins $\mathsf D_1$ and $\mathsf D_2$. If they lie in one component of $\{g-\varepsilon p>0\}\cap\bar B_\varrho$, nothing changes. Otherwise one of the two components in $\bar B_\varrho$, say $\mathcal C_1\supset\mathsf D_1$, does not meet $\partial B_\varrho$, since $g\notin\mathsf T_\varrho$. So $\mathcal C_1$ is a component of the excursion set, contained in $\operatorname{int}\Lambda_R$, and it is joined to another component, whose position with respect to $\partial\Lambda_R$ does not change; the number decreases by $1$. The same description proves (a). $\square$

Let $U=(F(0),\nabla F(0))$ and let $G^\ell$ be $F-\ell$ under the condition $U=(\ell,0)$: $G^\ell(y)=F(y)-\ell-\mathbb E[F(y)U^T](\operatorname{Cov}U)^{-1}(U-(\ell,0)^T)$.

**Proposition 3.** Under (O), $G^\ell$ is almost surely $\varrho$-regular for every fixed $\varrho$, and $\mathbb P(G^\ell\in\mathsf G_\varrho)\to1$ as $\varrho\to\infty$.

*Proof.* The first claim is proved as [I, Lemma 6.1(c)]; the mean of $G^\ell$ plays no role. For the second one we show $\mathbb P(G^\ell\in\mathsf T_\varrho)\to0$ for every $\ell$; since $-F$ has the law of $F$, $-G^\ell$ has the law of $G^{-\ell}$, so this suffices. The proof of $\mathbb P(G\in\mathsf T_R)\to0$ in [I, Sections 11.2, 11.3] applies with the following changes: $U_H(x)=(H(x)-\ell,\nabla H(x))$ in place of $(H(x),\nabla H(x))$ for all fields $H$; "singular zero" means critical point with the value $\ell$; $\{F_s>\ell\}$ in place of $\{F_s>0\}$. All covariances are the same. The level enters only in the values of Gaussian densities, which are bounded by the same constants, and in conditional means, which are bounded (in Step 2 the regression on $U_{F_s}(x)$ produces the additional deterministic term $\ell$ times a difference of regression coefficients, which is as small as the other terms of $\mathcal D$). In Step 2 the variable $\zeta_\infty^x$ has a density: $\zeta=\langle W,e\rangle$ is not a linear function of $U_F(x)$, because $e$ is discontinuous and $q$ is smooth. The symmetry $F\mapsto-F$ is not used in these sections. $\square$

*Remark (not used below).* For almost every $\ell$ Proposition 3 also follows from the statement of Theorem 3 of [I], applied to $\tilde F=F+\eta\xi_0$, where $\xi_0\sim\mathcal N(0,1)$ is a constant random variable, independent of $F$, and $\eta>0$; the spectral measure of $\tilde F$ is $\mu+\eta^2\delta_0$. Under the condition $\tilde F(0)=0$, $\nabla\tilde F(0)=0$ the field $\tilde F$ is a mixture of the fields $G^\ell$, $\ell=-\eta\xi_0$, with a positive density in $\ell$, and $\mathbb P(G^\ell\in\mathsf{Good}_\varrho)$ is non-decreasing in $\varrho$. Moreover $\mathsf{Good}_\varrho=\mathsf G_\varrho$: let $g\in\mathsf T_\varrho$, and let $C_1,C_2$ be the components of $Z(g-\varepsilon p)\cap\bar B_\varrho$ that contain the two sheets near $0$. $C_1\ne C_2$, since the positive side of a component is connected and $\mathsf D_1,\mathsf D_2$ are not connected. If $C_1$ did not meet $\partial B_\varrho$, it would separate $\mathsf D_1$ from $\mathsf D_2$, and one of them would lie in the region enclosed by $C_1$ and could not be connected with $\partial B_\varrho$. So $C_1$, and in the same way $C_2$, meets $\partial B_\varrho$, and $b_\varrho^-(g)\ge2$.

By Proposition 3 and Lemma 2(a), for a fixed sequence $\varrho_k\to\infty$, almost surely $G^\ell\in\mathsf G_{\varrho_k}$ and $\mathsf j_{\varrho_k}(G^\ell)=:\mathsf j_\infty(G^\ell)$ is constant for large $k$.

---

## 3. The smoothed count and its derivative

*Faces.* $v$ is the sum of the Lebesgue measures on the open faces of $\Lambda_R$ of dimension $1,\dots,m$; $\nabla_x,\nabla_x^2$ are the gradient and the Hessian along the open face that contains $x$. $\mathcal A_x(A)$ is the condition $A(x)=\ell$, $\nabla_xA(x)=0$. If $A$ satisfies $\mathcal A_x(A)$ and $x$ is non-degenerate, let $\sigma_x(A)\in\{-1,0,1\}$ be the change of $N_R$ when $A$ is increased near $x$ ([BMM25, Lemma 2]).

Let $0<s<1$, $s'=(1-s^2)^{1/2}$, $F'$ an independent copy of $F$, $A=sF+s'F'$ and $S=\mathbb E[N_R(A)|F]$. Let $\mathsf p(x;F)$ be the density at $(\ell,0)$ of $(A(x),\nabla_xA(x))$ given $F$; $\mathsf p\le C_s$. For a random variable $Z$ put $\langle Z\rangle_x=\mathsf p(x;F)\,\mathbb E[Z\,|\,F,\mathcal A_x(A)]$. By Jensen's inequality, for $q\ge1$,
$$\mathbb E|\langle Z\rangle_x|^q\le C_s^{q-1}\,\mathbb E\langle|Z|^q\rangle_x=C_s^{q-1}\,\mathsf p_x\,\mathbb E\big[|Z|^q\,\big|\,\mathcal A_x(A)\big],\tag{3.1}$$
$\mathsf p_x\le C$ being the density of $(A(x),\nabla_xA(x))$ at $(\ell,0)$. Let $\theta(x)=\theta(x;F)=\langle\sigma_x(A)|\det\nabla_x^2A(x)|\rangle_x$; so $\mathbb E|\theta(x)|^q\le C_{s,q}$.

*Norms in $\mathcal H$.* For $\varphi\in L^2(v)$ (supported in $\Lambda_R$) let $\mathcal I[\varphi]=\int\varphi(x)K(x-\cdot)\,dv(x)\in\mathcal H$. As in (1.1), and because $v(Q_a)\le C$,
$$\|\mathcal I[\varphi]\|^2\le CB_F\int|\varphi|^2dv .\tag{3.2}$$

**Lemma 4.** $S\in\mathbb D^{1,2}$ and $DS=s\,\mathcal I[\theta]$.

*Proof.* $N_R\in L^2$ [BMM25, (3)]. $S$ is the image of $N_R$ under the Ornstein–Uhlenbeck semigroup at the time $\log\frac1s$; so $S\in\mathbb D^{1,2}$. Let $h\in\mathcal H$. By the Cameron–Martin theorem $S(F+\varepsilon h)-S(F)=\int_0^\varepsilon\langle DS(F+uh),h\rangle du$ almost surely. Now compute the left side given $F$. Let $A_u=A+ush$, $0\le u\le\varepsilon$. *Events* are the pairs $(u,x)$ such that $\mathcal A_x(A_u)$ holds. By Bulinskaya's lemma and [AW, Proposition 6.5], given $F$, almost surely all events are non-degenerate zeros of $(u,x)\mapsto(A_u(x)-\ell,\nabla_xA_u(x))$ on the faces, no two of them occur at the same time, no point of a face is a critical point with the value $\ell$ of $A_u$ along a face of higher dimension (these are at least $k+2$ equations on a face of dimension $k$, with the $k+1$ variables $u,x$), and there is no event at $u=0,\varepsilon$; here one uses that $(F'(x),\nabla F'(x),F'(y),\nabla F'(y))$ is non-degenerate for $x\ne y$. At an event the Jacobian determinant is $\pm sh(x)\det\nabla_x^2A_u(x)$; so $h(x)\ne0$, and $A_u$ increases near $x$ if and only if $h(x)>0$. By [BMM25, Lemmas 1, 2] $N_R(A_u)$ is constant between the events (when $A_u=\ell$ at a vertex, it does not change either) and changes by $\sigma_x(A_u)\operatorname{sgn}h(x)$ at an event. So by the Kac–Rice formula with marks
$$S(F+\varepsilon h)-S(F)=\int_0^\varepsilon s\int h(x)\,\theta(x;F+uh)\,dv(x)\,du .$$
Divide both formulas by $\varepsilon$ and let $\varepsilon\to0$. For $\Xi\in L^2(\Omega)$, $\Xi(F+uh)\to\Xi(F)$ in $L^1$ as $u\to0$. So $\langle DS,h\rangle=s\int h\,\theta\,dv=\langle s\mathcal I[\theta],h\rangle$ almost surely, for every $h$. $\square$

**Lemma 5.** $\limsup_{R\to\infty}R^{-m}\mathbb E|N_R-S|^2\le\delta(s)$ with $\delta(s)\to0$ as $s\to1$.

*Proof.* Let $\Phi(t)=\mathbb E[N_R(F)N_R(F^t)]$, $F^t=tF+(1-t^2)^{1/2}F'$. As in [I, Lemma 7.1(a)] $\mathbb E|N_R-S|^2=\Phi(1)-2\Phi(s)+\Phi(s^2)\le\Phi(1)-\Phi(s)$. By [BMM25, Theorem 2] and [II, Section 10(a)] (with $B(R)\le B_F$) this is at most $CB_F\int_s^1\sum_a\iint_{Q_a\times Q_a}I_t\,dv\,dv\,dt$. The pairs $(x,y)$ in the interior of $\Lambda_R$ contribute at most $CR^m\int_s^1\int_{|u|\le1}\hat I_t(0,u)\,du\,dt$, where $\int_0^1\int_{|u|\le1}\hat I_t(0,u)dudt<\infty$ by [BMM25, Proposition 3]. The other pairs contribute at most $CR^{m-1}$ by [BMM25, Proposition 2]. $\square$

*The stationary functional.* For $x\in\mathbb R^m$ let $\Theta(x)=\Theta(x;F)=\langle\mathsf j_\infty(A(x+\cdot)-\ell)\,|\det D^2A(x)|\rangle_x$, with the full gradient in the condition $\mathcal A_x$. (Under $\mathcal A_x(A)$, averaged over $F$, $A(x+\cdot)-\ell$ has the law of $G^\ell$.) $\Theta$ is a stationary field, and $\mathbb E|\Theta(0)|^q\le C_{s,q}$.

**Lemma 6.** $DS=s\,\mathcal I[\Theta\mathbf 1_{\operatorname{int}\Lambda_R}]+E_R$ with $\mathbb E\|E_R\|^2=o(R^m)$ as $R\to\infty$.

*Proof.* The faces of dimension $<m$ contribute to $\mathbb E\int|\theta|^2dv$ at most $C_sR^{m-1}$. Let $x\in\operatorname{int}\Lambda_R$ have a distance $>\varrho=\varrho_k$ from $\partial\Lambda_R$. By Lemma 2(b), under $\mathcal A_x(A)$ almost surely (no other critical point of $A$ on $\Lambda_R$ or of its restrictions to the faces has the value $\ell$, by Bulinskaya's lemma) $\sigma_x(A)=\mathsf j_\varrho(A(x+\cdot)-\ell)=\mathsf j_\infty(A(x+\cdot)-\ell)$ if $A(x+\cdot)-\ell\in\mathsf G_\varrho$. So by (3.1) $\mathbb E|\theta(x)-\Theta(x)|^2\le C_s\,\mathbb E\big[\mathbf 1\{G^\ell\notin\mathsf G_\varrho\}|\det D^2G^\ell(0)|^2\big]=:\epsilon_\varrho$, and $\epsilon_\varrho\to0$ as $\varrho=\varrho_k\to\infty$ by Proposition 3. Hence $\int_{\operatorname{int}\Lambda_R}\mathbb E|\theta-\Theta|^2dx\le C_s\varrho R^{m-1}+\epsilon_\varrho R^m$. Use Lemma 4 and (3.2), let $R\to\infty$ and then $\varrho\to\infty$. $\square$

Let $c=\mathbb E\Theta(0)=p_U(\ell,0)\,\mathbb E[\mathsf j_\infty(G^\ell)|\det D^2G^\ell(0)|]$. This number does not depend on $s$. Let $\Theta^o=\Theta-c$. For $\star=\mathrm{LS}$, $\ell=0$ we have $\Theta(x;-F)=-\Theta(x;F)$ by Lemma 2(a), so $c=0$.

---

## 4. Proof of Theorem 13

*Approximation.* Let $\varepsilon>0$. There are points $v_1,\dots,v_n\in\mathbb R^m$ and $h\in C^\infty(\mathbb R^n)$, bounded with all derivatives, such that $\tilde\Theta(x)=h(F(x+v_1),\dots,F(x+v_n))$ satisfies $\mathbb E\tilde\Theta(0)=0$ and $\mathbb E|\Theta^o(0)-\tilde\Theta(0)|^2\le\varepsilon$ (subtract the mean value from an approximating function). By stationarity the same holds at every $x$.

*Lemma 8.3 of [I] for functions with mean $0$.* The two estimates in [I, Lemma 8.3] hold if the oddness of the functions $A_i$ is replaced by $\mathbb EA_i(G_i)=0$: the proof uses only that $\mathbb EA_i(G_i')=0$, where $G_i'$ has the law of $G_i$.

*Kernels.* Let $\chi$ be the radial cut-off of [I, Section 8] on $\mathbb R^m$, $K^{\le b}(x)=K(x)\chi(x/b)$, $K^{>b}=K-K^{\le b}$. The convolution operators with the kernels $K$, $K^{\le b}$, $K^{>b}$ on $L^2(\mathbb R^m)$ have norms $\le C$, uniformly in $b$ (the first one is the multiplication of $\hat\varphi$ by $(2\pi)^m\rho$; for the others see [I, Lemma 8.1]). Let $\eta(b)=\int_{|x|\ge b}\tilde K^2dx$; it tends to $0$ as $b\to\infty$ (Lemma 1). Let $\tilde\rho(u)=\max_{i,j\le n}|K(u+v_i-v_j)|$; so $\int_{|u|\ge b}\tilde\rho^2\le C_\varepsilon\,\eta((b-C_\varepsilon)_+)$. Write $\Lambda=\Lambda_R$ and $\mathcal I_R[\varphi]=\int_\Lambda\varphi(x)K(x-\cdot)dx$; so $\langle\mathcal I_R[\varphi],\mathcal I_R[\psi]\rangle=\iint_{\Lambda^2}K(x-y)\varphi(x)\psi(y)dxdy$ and $V_R=\|\mathcal I_R[1]\|^2$.

### 4.1 The variance
$\operatorname{Var}S=\int_0^1\mathbb E\langle DS(F),DS(F^r)\rangle dr$. By Lemma 6 and (3.2), up to $o(R^m)$ this is $s^2\int_0^1\mathbb E\langle\mathcal I_R[c+\Theta^o],\mathcal I_R[c+\Theta^{o,r}]\rangle dr$ with $\Theta^{o,r}(x)=\Theta^o(x;F^r)$. As $\mathbb E\Theta^o=0$,
$$\operatorname{Var}S=s^2c^2V_R+s^2\int_0^1\iint_{\Lambda^2}K(x-y)\,\mathsf r_r(y-x)\,dxdydr+o(R^m),\qquad\mathsf r_r(u)=\mathbb E[\Theta^o(0;F)\Theta^o(u;F^r)].\tag{4.1}$$
For the kernel $K^{\le b}$ the double integral divided by $R^m$ tends to $\int K^{\le b}(u)\mathsf r_r(u)du$, uniformly in $r$. For the kernel $K^{>b}$, and also for $K^{\le b'}-K^{\le b}$, $b'>b$, it is, divided by $R^m$, at most $C_s\varepsilon^{1/2}+C_\varepsilon\eta((b-C_\varepsilon)_+)$ in modulus: replace $\Theta^o$ by $\tilde\Theta$ (operator norms), and use $|\mathbb E\tilde\Theta(x;F)\tilde\Theta(y;F^r)|\le C_\varepsilon\tilde\rho(x-y)$ and the Cauchy–Schwarz inequality, as in [I, (9.4)]. So the limit $\tau_s=s^2\int_0^1\lim_{b\to\infty}\int K^{\le b}\mathsf r_r\,du\,dr$ exists and
$$R^{-m}\big(\operatorname{Var}S-s^2c^2V_R\big)\longrightarrow\tau_s\qquad(R\to\infty).\tag{4.2}$$
The projection of $S$ to the first Wiener chaos has the variance $\|\mathbb EDS\|^2=s^2c^2V_R+o(R^m)$; so $\tau_s\ge0$. By (3.2) $V_R\le CR^m$. By Lemma 5 $\limsup_R\big|(R^{-m}\operatorname{Var}N_R)^{1/2}-(R^{-m}\operatorname{Var}S)^{1/2}\big|\le\delta(s)^{1/2}$, and all these quantities are bounded as $R\to\infty$, uniformly in $s$ close to $1$ ([II, Theorem 12(a)]). So $\limsup_R|R^{-m}(\operatorname{Var}N_R-c^2V_R)-\tau_s|\le C(\delta(s)^{1/2}+1-s^2)$. Hence $R^{-m}(\operatorname{Var}N_R-c^2V_R)$ converges, and its limit is $\sigma_o^2:=\lim_{s\to1}\tau_s\ge0$. The lower bound $\operatorname{Var}N_R\ge c'R^m$ for large $R$ is Theorem B(a) of the sheet N225 ([NL6]; it holds at every level, for both counts and in cubes, for all fields with $C^3$ paths whose spectral measure is not singular). This proves (a).

(c) $V_R=\int|\widehat{\mathbf 1_\Lambda}|^2\rho\,d\xi$, and $R^{-m}|\widehat{\mathbf 1_\Lambda}(\xi)|^2$ has the integral $(2\pi)^m$ and concentrates at $\xi=0$ as $R\to\infty$; as $\rho$ is bounded, $R^{-m}V_R\to(2\pi)^m\rho(0)$ if $\rho$ has the limit $\rho(0)$ at $0$. (d) If $\star=\mathrm{LS}$ and $\ell=0$, then $c=0$, $\Theta^o=\Theta$ is the functional $\Theta_F$ of [I, Section 7] (with $n_N=1$; $\mathsf j_\infty$ agrees with the one there, since $\mathsf G_\varrho\subset\mathsf{Good}_\varrho$), and $\tau_s=\sigma_s^2(F)$ in the notation of [I, Lemma 9.2] (its proof uses only the properties of the kernels listed above). So $\sigma_o^2=\lim_{s\to1}\sigma_s^2(F)=\sigma^2(F)$.

### 4.2 The central limit theorem
Fix $s<1$ and let $\Gamma=\int_0^1\langle DS,P_rDS\rangle dr$, where $P_r\phi(F)=\mathbb E[\phi(rF+(1-r^2)^{1/2}F'')|F]$. Then $\mathbb E\Gamma=\operatorname{Var}S$ and $\mathbb E[(S-\mathbb ES)\phi(S)]=\mathbb E[\phi'(S)\Gamma]$ for $\phi\in C_c^\infty(\mathbb R)$ [NP, Theorem 2.9.1].

*Claim: $\mathbb E|\Gamma-\mathbb E\Gamma|=o(R^m)$.* Let $\bar\Theta^o=\int_0^1P_r\Theta^odr$. By Lemma 6 and (3.2), up to terms with $\mathbb E|\cdot|=o(R^m)$,
$$\Gamma=s^2c^2V_R+s^2c\int_\Lambda g_R\,(\Theta^o+\bar\Theta^o)\,dx+s^2\iint_{\Lambda^2}K(x-y)\Theta^o(x)\bar\Theta^o(y)\,dxdy,\qquad g_R(x)=\int_\Lambda K(x-y)dy .$$
The first term is a constant. *Second term.* $\|g_R\|_{L^2(\Lambda)}^2\le CR^m$ (operator norm). So $\mathbb E|\int_\Lambda g_R(\Theta^o-\tilde\Theta)|\le C\varepsilon^{1/2}R^m$. By [I, Lemma 8.3] (mean $0$), Young's and Hölder's inequalities
$$\mathbb E\Big|\int_\Lambda g_R\tilde\Theta\,dx\Big|^2\le C_\varepsilon\iint_{\Lambda^2}|g_R(x)||g_R(y)|\tilde\rho(x-y)\,dxdy\le C_\varepsilon\|g_R\|_{L^{4/3}(\Lambda)}^2\|\tilde\rho\|_{L^2}\le C_\varepsilon R^{m/2}\|g_R\|_{L^2(\Lambda)}^2\le C_\varepsilon R^{3m/2}.$$
The same holds for $\bar\Theta^o$ and $\bar{\tilde\Theta}$. So the second term is $o(R^m)$ in $L^1$. *Third term.* For the kernel $K^{>b}$ the estimates of [I, Section 10, Step 1] apply word for word ($R$ in place of $L$, $dx$ on $\Lambda$ in place of $dV_L$): replace $\Theta^o$ by $\tilde\Theta$ with an error $C_s\varepsilon^{1/2}R^m$, and estimate the second moment by the matchings and stars; the result is $\limsup_{b\to\infty}\limsup_{R\to\infty}R^{-m}\mathbb E|\cdot|=0$. For the kernel $K^{\le b}$ let $\mathsf Q(x)=\Theta^o(x)\int_{\mathbb R^m}K^{\le b}(x-y)\bar\Theta^o(y)dy$. This is a stationary field with $\mathbb E\mathsf Q(0)^2<\infty$. As the spectral measure of $F$ has no atoms, $F$ is ergodic, and by the mean ergodic theorem $R^{-m}\int_\Lambda\mathsf Q\,dx\to\mathbb E\mathsf Q(0)$ in $L^2$. The points $y\notin\Lambda$ matter only for $x$ at a distance $\le2b$ from $\partial\Lambda$ and contribute at most $C_{s,b}R^{m-1}$ in $L^1$. This proves the claim.

*Conclusion.* For $s$ close to $1$ and large $R$, $\operatorname{Var}S\ge\frac12c'R^m$, by Lemma 5 and the lower bound for $\operatorname{Var}N_R$. Let $\bar S=(S-\mathbb ES)/(\operatorname{Var}S)^{1/2}$. Then $|\mathbb E\bar S\phi(\bar S)-\mathbb E\phi'(\bar S)|\le\|\phi'\|_\infty\mathbb E|\Gamma-\mathbb E\Gamma|/\operatorname{Var}S\to0$ for $\phi\in C_c^\infty(\mathbb R)$, and as in [I, Section 10] $\bar S\Rightarrow\mathcal N(0,1)$ as $R\to\infty$. The $L^2$ distance of $(N_R-\mathbb EN_R)/(\operatorname{Var}N_R)^{1/2}$ and $\bar S$ has an upper limit $\le C\delta(s)^{1/2}$ as $R\to\infty$. Let $s\to1$. This proves (b). $\square$

**Proof of Corollary 14.** Let $p$ be a point as in $(\mathrm S4)$, $(\mathrm S5)$ of [I]. For a finite set $\mathcal P\subset\mathbb R^m$ with mutual distances $\ge1+\epsilon$ and points $q_z$, $|q_z-z|\le1-\epsilon$ ($z\in\mathcal P$), the matrix $(k_p(q_z-q_{z'}))$ is the limit of the matrices $(K_L(E_pq_z,E_pq_{z'}))$ (in frames), whose norms are at most $B_L$ for large $L$; so $B_{F_p}\le C\liminf B_L<\infty$ (a set with mutual distances $\ge1$ is the union of $C$ sets with mutual distances $\ge2$, and the unit balls can be covered by $C$ smaller balls). $F_p$ has $C^3$ paths by [I, Lemma 6.1(a)], and (O) is $(\mathrm S5)$. Apply Theorem 13(c), (d). $\square$

---

## 5. Bearing on the sheets

*N225, Question 2* ("Find the asymptotics of the variance of $N(R;F)$ … It is likely that under some assumptions, similar to those of Theorem 1, the variance also grows as $\operatorname{vol}B(R)$"). For all fields with a bounded spectral density (with the mild decay in Lemma 1(a)) that is bounded below on an open set the variance in cubes is asymptotically $\sigma^2R^m$ with $\sigma^2>0$ for the nodal set, and the central limit theorem holds; at levels $\ell\ne0$ the same is true if the density is continuous at $0$. The limit fields of the band-limited ensembles are examples: $\rho=\mathbf 1_{\{\alpha\le|\xi|\le1\}}$, $0\le\alpha<1$, with a covariance of the order $|x|^{-(m+1)/2}$, which is not integrable. For unbounded spectral densities and for singular spectral measures the variance can be larger than the volume (items (9), (10), (13) of the sheet), and Theorem 12(c) of [II] gives the upper bound $CR^{m+1}$ for monochromatic waves.

*Not covered:* balls instead of cubes (the covariance formula of [BMM25] is about boxes; it is used in Lemma 5 only).

## 6. Literature

For fields $F=q*W$ with rapidly decaying $q$: [BMM24]. For integrable covariances: the asymptotic formula [BMM25, Theorem 3], the central limit theorem [McA26, Theorem 2.3]. For slower decay McAuley writes that precise asymptotics have not been established. **Theorem 13 is new as far as we can tell** (searches of 22 December 2026 as in [I, Section 14]). Credit: the covariance formula and the bounds for the two-point densities are those of [BMM25]; the positivity is Theorem B of the sheet N225; the argument for locality goes back to [AKN]; Stein's method on the Gaussian space to [NP], [NPR].

## 7. Steps that an auditor should attack

1. Lemma 2(b) for excursion sets, in particular $n_+=1$ and $n_+=m$.
2. Proposition 3: that [I, Sections 11.2, 11.3] never use the level $0$ or the symmetry of the law.
3. Lemma 4: the identification of $DS$; events on the faces and at the vertices.
4. The constant part $c$ of $\Theta$ at levels $\ell\ne0$: it must be separated before the estimate of the far part.
5. Second term of $\Gamma$: $\|g_R\|_{L^2}^2\le CR^m$ although $\int|K|=\infty$.

## 8. Proposed text for the sheet N225

```latex
\begin{quote}
\textbf{Theorem C (Q2, bounded spectral densities: asymptotic formula and central limit theorem at every level).} Let $d\ge2$, and let $F$ be a
stationary centred Gaussian field on $\R^d$ with $C^3$ paths whose spectral measure has a density $\rho$ such that
$\sum_{z\in\Z^d}\sup_{z+[0,1]^d}\rho<\infty$ and $\rho$ is bounded below by a positive constant on some open set. (Instead of the first condition one can
assume that $\sup_{|y-x|\le1}|K(y)|$ is integrable in $x$, $K$ the covariance.) Let $N_\star(R)$, $\star\in\{\mathrm{LS},\mathrm{ES}\}$, be the number of components of
$\{F=\ell\}$, respectively $\{F\ge\ell\}$, inside a cube of side $R$. Then for every $\ell$
$\operatorname{Var}N_\star(R)=c_\star(\ell)^2\operatorname{Var}\int_{[0,R]^d}F\,dx+\sigma_o^2R^d+o(R^d)\asymp R^d$, and
$(N_\star(R)-\E N_\star(R))/(\operatorname{Var}N_\star(R))^{1/2}$ converges in law to $\mathcal N(0,1)$. For the nodal set ($\star=\mathrm{LS}$, $\ell=0$) $c_\star=0$, and
$R^{-d}\operatorname{Var}N(R)\to\sigma^2>0$; the same holds at every level if $\rho$ is continuous at $0$. The covariance need not be integrable:
examples are $\rho=\mathbf 1_{\{\alpha\le|\xi|\le1\}}$, $0\le\alpha<1$.
\end{quote}
```

## 9. References

As in [I] and [II], and
- [BMM20] D. Beliaev, M. McAuley, S. Muirhead, *Smoothness and monotonicity of the excursion set density of planar Gaussian fields*, Electron. J. Probab. 25 (2020), paper no. 93; arXiv:1905.09759.
- [NL6] `targets/nodal-variance-lower/constructor_A6.md` (Theorem B of the sheet N225).

## Errata after the audit (22 December 2026, 05:34 PT)

The hostile audit and the blind reconstruction found no error in the proofs; nothing above was changed.

- **F1** (Lemma 2(b)). Assume also that $A\ne\ell$ at the vertices of $\Lambda_R$; this holds almost surely.
- **F2** (Sections 5 and 8). Question 2 is about balls. Theorem 13 is about cubes. For balls see E1.
- **F3** (Section 6). "Theorem 2.3" of [McA26] is the number in version 2; there $C^4$ paths and the integrability of $\tilde K$ are assumed.
- **S1** (audit, Section 6; reconstruction, Section 5.4). Proposition 3, and with it Theorem 3 of [I], is not needed for Theorem 13(a)–(c). Only components contained in $\Lambda_R$ are counted, and an unbounded component is contained in no bounded domain. So a non-degenerate critical point of a fixed function at the level $\ell$ changes the count by the same number in all sufficiently large domains ([BMM25, Lemma 3] for boxes). This gives $\mathsf j_\infty$ and Lemma 6 directly.
- **S2** (audit, Section 6). With S1 the hypothesis (O) is not needed in (a)–(c): (B) gives a density $\rho\ne0$, and a non-zero exponential polynomial does not vanish on a set of positive measure.
- **R1** (audit, Section 6; reconstruction, Section 7). $c_\star(\ell)=-\nu_\star'(\ell)$ for almost every $\ell$, where $\nu_\star(\ell)$ is the mean number of components per unit volume; under (O) for every $\ell$, and $\nu_\star\in C^1(\mathbb R)$. So the expectation after Theorem 13 is true.
- **E1** (audit, Section 6). Theorem 13(a)–(c) holds in the same form for balls, with the same constants.

S2 and E1 were read by the auditor only.
