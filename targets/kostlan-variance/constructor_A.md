# kostlan-variance — Constructor A

**STATUS: PROVED** — main claim: $\operatorname{Var}N(f_n)\le C_m\,n^{m/2}$ for every $m\ge2$ and every $n\ge1$, with $C_m$ effective
(Theorem 1). Hostile audit and blind reconstruction are pending; until both are done nothing here counts as proved in the sense of
`targets/ROLES.md`. The optional stretch item, a lower bound for $m=2$, is **not proved** (§10).

Timestamp: Sun Dec 20 11:15 PM PST 2026 (from `TZ=America/Los_Angeles date`). Working state at this time: full proof written; the
numerics in `code_A/` are done; constructor self-review pass done (progress log at the end, §14).

Problem N094 (Nazarov–Sodin [NS16, §1.5.2]: variance of the total number of nodal components of a tame ensemble on a compact
manifold), Kostlan case. Curated by Paata Ivanisvili. Tags as in `targets/ROLES.md`. The template is the verified N096 proof
`targets/nodal-variance/constructor_A.md` (hostile audit VALID WITH FIXES, blind reconstruction VALID; `targets/nodal-variance/AUDIT.md`),
cited below as "N096".

## 0. Claims ledger

| # | Claim | Status | Depends on |
|---|---|---|---|
| T1 | Theorem 1: $\operatorname{Var}N(f_n)\le C_mn^{m/2}$ for all $m\ge2$, $n\ge1$; $C_m$ effective | [proved — full proof below; audit pending] | Thm B, Prop 5.2, Lem 5.3′, Lem 5.4′, Lem 6.1–6.3, §7; F4 for $n\le2$ |
| C2 | Corollary 2: the same bound for the number of nodal domains | [proved — full proof below; audit pending] | T1, Alexander duality |
| B | Theorem B (pivotal identity) for Kostlan, every $m\ge2$, $n\ge3$ | [proved — full proof below; audit pending] | Lem 3.1, 3.2, 3.4′, 3.5′, 3.6, §4 |
| F1–F6 | standing facts (one-point covariance $A=I$; Hessian variances $\le3$; antipodal symmetry; Milnor bound; rotation invariance; homogeneity) | [proved — elementary/classical] | — |
| 3.1, 3.2, 3.3 | structure of $\Delta$; area formula (★) with Jacobian $\lvert\det H\rvert$; finiteness of $H^{D-1}(\Delta\cap B_R)$ | [proved — TRANSPLANTED from N096, dimension changes only] | F1, F3, F6 |
| 3.4′ | $H^{D-1}(\Delta_{sing})=0$ for $n\ge3$ | [proved — NEW proof; weaker input than N096's (ND$_n$)] | Lem 6.4, Cor 3.3 |
| 3.5′ | $N$ locally constant off $\Delta$; jump $\lvert J\rvert\le2$ across $\Delta_{reg}$, all Morse indices, all $m\ge2$ | [proved — NEW for $m\ge3$ and for indices $0,m$] | Morse lemma, Lem 3.5′.E (Ehresmann with boundary), Lem 3.5′.G (gluing) |
| 3.6 | $N\in BV_{loc}$, $DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$ | [proved — TRANSPLANTED; Courant bound replaced by F4] | 3.1, 3.3, 3.4′, 3.5′, F4 |
| 5.1 | Gaussian disintegration on a kernel | [proved — TRANSPLANTED unchanged] | — |
| 5.2 | two-point Kac–Rice formula, constant $\frac14$ | [proved — TRANSPLANTED, constants recomputed] | 5.1, (★), 3.4′ |
| 5.3′ | Hessian factor $\le c^H_m=(m!)^2(2m-1)!!\,3^m$ | [proved — NEW (replaces N096 Lemma 5.3)] | F2 |
| 5.4′ | $\int_0^1(\det\Sigma_t)^{-1/2}dt\le C_m\,\sigma_2(S)^{-(m-1)/2}$ | [proved — NEW (replaces N096 Lemma 5.4, which fails for $m\ge3$)] | — |
| 6.1 | block structure of the two-point covariance | [proved — NEW] | F1, F5, (C0)–(C2) |
| 6.2 | $\sigma_2(S)\ge\rho^2/6$ for $0<\rho\le\rho_*=\sqrt{2/7}$, all $n\ge3$ | [proved — NEW, explicit] | 6.1, spectral moments |
| 6.3 | $\sigma_2(S)\ge c_*>0$ for $\rho_*\le\rho\le\pi\sqrt n/2$, all $n\ge3$ | [proved — NEW, explicit] | 6.1 |
| 6.4 | $\sigma_2(S)>0$ on $(0,\pi\sqrt n)$; $s_n$ real-analytic, $s_n(\pi\sqrt n/2)=1$ | [proved — NEW] | 6.1–6.3 |
| L | lower bound $\operatorname{Var}N(f_n)\ge n^{\sigma/2}$ on $\mathbb S^2$ (stretch) | [open] — [NS20] does not apply as stated | — |
| Num | numerical checks of §6, §5.4′, §7 and Monte Carlo $\operatorname{Var}N/n\approx0.38$ on $\mathbb S^2$ | [numerical] | `code_A/` |
| Nov | novelty: no variance bound for Kostlan component counts in the literature | NEW AS FAR AS WE CAN TELL (§11) | searches of 2026-12-20 |

---

## 1. Results

**Kostlan ensemble.** For $m\ge2$ and $n\ge1$ let
$$f_n(u)=\sum_{|\alpha|=n}\Big(\frac{n!}{\alpha!}\Big)^{1/2}\xi_\alpha u^\alpha,\qquad u\in\mathbb S^m\subset\mathbb R^{m+1},$$
with $\alpha\in\mathbb N^{m+1}$ and $\xi_\alpha$ i.i.d. $N(0,1)$, so that $\mathbb E f_n(u)f_n(v)=(u\cdot v)^n$. Almost surely $Z(f_n)=\{f_n=0\}\subset\mathbb S^m$
is a smooth closed hypersurface (Lemma 3.1(a)); $N(f_n)$ is its number of connected components.

**Theorem 1.** For every $m\ge2$ there is $C_m<\infty$ such that
$$\operatorname{Var}N(f_n)\le C_m\,n^{m/2}\qquad\text{for all }n\ge1 .$$
$C_m$ is effective: every constant in the proof is explicit, and no compactness argument is used. [proved — full proof below; audit pending]

**Corollary 2.** The same bound holds for the number of nodal domains (connected components of $\mathbb S^m\setminus Z(f_n)$), which equals
$N(f_n)+1$ almost surely (§8.1). [proved — full proof below; audit pending]

*Order.* $\mathbb EN(f_n)\asymp n^{m/2}$ (upper and lower bounds of Gayet–Welschinger [GW16], [GW14]; the asymptotics
$(n_\infty+o(1))n^{m/2}$ with $n_\infty>0$ follow from [NS16, Thm 3], Kostlan being one of the examples listed there). So Theorem 1 is the
volume-order bound, $\operatorname{sd}N\lesssim(\mathbb EN)^{1/2}$, which matches the order $\operatorname{Var}N(f_L)\asymp L^m$
($L=\sqrt n$) that the problem file `problems/N094-…/problem.tex` names as the natural guess for short-range ensembles. Before this, only the trivial bound
$\operatorname{Var}N\le(\max N)^2\lesssim n^{2m}$ was available ($\max N\lesssim n^m$ by Milnor's bound applied in an affine chart of
$\mathbb R\mathbf P^m$; the cruder F4, $\max N\lesssim n^{m+1}$, is all the proof below needs). The matching lower bound is open (§10). [numerical] On $\mathbb S^2$, Monte Carlo gives
$\operatorname{Var}N/n=0.35$–$0.40$, flat for $16\le n\le1024$ (§9).

**Theorem B (pivotal identity; Kostlan version).** Let $m\ge2$ and $n\ge3$, with the notation of §2. Then:
- $H^{D-1}(\Delta_{sing})=0$;
- $N\in BV_{loc}(\mathbb R^D)\cap L^\infty$ and $DN=J\,\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, where $\mathbf v(\xi)=Y(p(\xi))$ for a choice
  $p(\xi)\in C_0(\xi)$, $J(\xi)\in\mathbb Z$ with $|J|\le2$ is the jump of $N$ across $\Delta_{reg}$ in direction $\mathbf v(\xi)$, and $J\mathbf v$ does not depend on the choice;
- $\Phi\in C([0,1])\cap C^1((0,1))$, and for $0<t<1$
  $$\Phi'(t)=\iint_{\Delta_{reg}\times\Delta_{reg}}J(\xi)J(\eta)\,K\big(p(\xi),p(\eta)\big)\,\gamma_t(\xi,\eta)\,dH^{D-1}(\xi)\,dH^{D-1}(\eta),\qquad
  \operatorname{Var}N=\int_0^1\Phi'(t)\,dt .$$

[proved — full proof below; audit pending]

**What is transplanted and what is new.**

| Piece | Source | What changes |
|---|---|---|
| F1 ($A=I$), F2 (Hessian variances) | new computation for Kostlan | replaces N096 F1, F2 (Bochner/traceless structure is specific to harmonics) |
| F3, F5, F6 | N096 F3, F5, F6 | the representation $\varrho$ is now reducible; irrelevant, since N096 Prop. C is not used |
| F4 | Milnor [Mil64] | replaces Courant (N096 F4); only finiteness of $N$ for each $n$ is used |
| Lemma 3.1, Lemma 3.2 (★), Cor. 3.3 | N096 Lemma 3.1, 3.2, Cor. 3.3 | rank $m+1$; fibres $L_p$ of dimension $D-m-1$; Jacobian $\lvert\det H\rvert/\lambda_1^{m/2}$ with $\lambda_1=1$ |
| Lemma 3.4′ | N096 Lemma 3.4 | new proof: needs only $\sigma_2(S)>0$ and $s_n\not\equiv0$ (Lemma 6.4), not full (ND$_n$) |
| Lemma 3.5′(a) | N096 Lemma 3.5(a) | none |
| Lemma 3.5′(b) | N096 Lemma 3.5(b) covers $m=2$, index 1 | NEW: all $m\ge2$ and all Morse indices $0,\dots,m$ (level-0 extrema occur for Kostlan); gluing lemma; proof of Ehresmann with boundary included |
| Lemma 3.6, §4 (Theorem B) | N096 Lemma 3.6, §4 | Courant bound $n^2$ replaced by the Milnor bound $M_{n,m}$; otherwise verbatim (dimension-free) |
| Lemma 5.1, Prop. 5.2 | N096 Lemma 5.1, Prop. 5.2 | constants: $\frac14\lambda_1^{-2}\det A=\frac14$, $(2\pi)^{-(m+1)}$ |
| Lemma 5.3′ | — | NEW: crude Gaussian bound in dimension $m$ |
| Lemma 5.4′ | — | NEW: eigenvalue bound; N096's Minkowski bound gives a non-integrable diagonal singularity for $m\ge3$ (Remark 5.5) |
| §6 | — | NEW: Kostlan two-point structure, explicit bounds for all $n\ge3$ |
| §7 | — | NEW: integration against the Gaussian decay of $K$ |

N096 §9.3 sketched the case $m=2$ as an unproved side remark, along the N096 route (Minkowski bound, divided differences, compactness).
That route does not extend to $m\ge3$ (Remark 5.5); the route used here works for every $m\ge2$ and needs no compactness.

---

## 2. Setting, notation, standing facts

- $m\ge2$, $n\ge1$, $D:=\binom{n+m}{m}$ (the number of $\alpha\in\mathbb N^{m+1}$ with $|\alpha|=n$).
- $\mathbf M:=\mathbb S^m(\sqrt n)\subset\mathbb R^{m+1}$, the sphere of radius $\sqrt n$, with geodesic distance $d$ and volume $dV$;
  $\operatorname{Vol}(\mathbf M)=|\mathbb S^m|\,n^{m/2}$. For $p,q\in\mathbf M$: $\rho:=d(p,q)\in[0,\pi\sqrt n]$, $\theta:=\rho/\sqrt n$.
- $Y_\alpha(x):=(n!/\alpha!)^{1/2}\,n^{-n/2}x^\alpha$ for $x\in\mathbf M$. By the multinomial theorem
  $$\textstyle\sum_\alpha Y_\alpha(x)Y_\alpha(y)=(x\cdot y/n)^n=\cos^n\!\big(d(x,y)/\sqrt n\big)=:K(x,y).$$
- $f_\xi:=\langle\xi,Y\rangle$ for $\xi\in\mathbb R^D$. The map $\xi\mapsto f_\xi$ is a linear isomorphism of $\mathbb R^D$ onto the space of restrictions
  to $\mathbf M$ of real homogeneous polynomials of degree $n$ (a homogeneous polynomial vanishing on a sphere centred at $0$ vanishes identically).
  With $X\sim N(0,I_D)$ we have $f_X(\sqrt n\,u)=f_n(u)$ for $u\in\mathbb S^m$, so $Z(f_n)=n^{-1/2}Z(f_X)$ and $N(f_n)=N(X)$, where for
  $\xi\notin\Delta$ (below) $N(\xi)$ is the number of components of $Z(f_\xi)$.
- $(e_1,\dots,e_m)$: an orthonormal frame of $T_p\mathbf M$; $H_\xi(p)$: the Riemannian Hessian of $f_\xi$ at $p$, an $m\times m$ symmetric matrix in that frame.
- $U_\xi(p):=(f_\xi(p),e_1f_\xi(p),\dots,e_mf_\xi(p))=M(p)\xi$, where $M(p)$ is the $(m+1)\times D$ matrix with rows $Y(p),e_1Y(p),\dots,e_mY(p)$.
- $C_0(\xi):=\{p\in\mathbf M:U_\xi(p)=0\}$ (critical points on the zero level); $L_p:=\ker M(p)$.
- Discriminant $\Delta:=\{\xi:C_0(\xi)\ne\emptyset\}$; $\Delta_{reg}:=\{\xi\in\Delta: C_0(\xi)=\{p,-p\}$ for some $p$, and $H_\xi(p)$ is non-degenerate$\}$;
  $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$.
- $X,\tilde X$ independent $N(0,I_D)$; $X^t:=tX+\bar t\tilde X$ with $\bar t:=\sqrt{1-t^2}$; $\gamma_t$ the density of $(X,X^t)$ ($0\le t<1$);
  $\Phi(t):=\mathbb E[N(X)N(X^t)]$.
- $A:=\operatorname{Cov}U_X(p)$, $B(p,q):=\operatorname{Cov}(U_X(p),U_X(q))=M(p)M(q)^T$, $S(p,q):=A-B^TA^{-1}B=\operatorname{Cov}(U_X(q)\mid U_X(p))$,
  $s_n:=\det S$, and $0\le\sigma_1\le\sigma_2\le\dots\le\sigma_{m+1}$ the eigenvalues of $S$.

**Ambient covariance formulas.** Each $Y_\alpha$ is the restriction of a polynomial on $\mathbb R^{m+1}$, and for $x\in\mathbf M$, $u\in T_x\mathbf M$ the
tangential derivative $\partial_uf_\xi(x)$ equals the ambient directional derivative. Differentiating the polynomial $(x\cdot y/n)^n$ on
$\mathbb R^{m+1}\times\mathbb R^{m+1}$ gives, for $x,y\in\mathbf M$, $u\in T_x\mathbf M$, $w\in T_y\mathbf M$ and $f=f_X$:
$$\begin{aligned}
&(C0)\quad \operatorname{Cov}(f(x),f(y))=(x\cdot y/n)^n,\\
&(C1)\quad \operatorname{Cov}(f(x),\partial_wf(y))=(x\cdot y/n)^{n-1}(x\cdot w),\qquad \operatorname{Cov}(\partial_uf(x),f(y))=(x\cdot y/n)^{n-1}(u\cdot y),\\
&(C2)\quad \operatorname{Cov}(\partial_uf(x),\partial_wf(y))=\tfrac{n-1}{n}(x\cdot y/n)^{n-2}(u\cdot y)(x\cdot w)+(x\cdot y/n)^{n-1}(u\cdot w).
\end{aligned}$$
[numerical] (C0)–(C2) agree with a direct computation in the monomial basis to $7\cdot10^{-15}$ (`code_A/two_point.py`(d)).

**F1 (one-point covariance).** $A=I_{m+1}$; in particular $|Y(p)|=1$ and the gradient variance is $\lambda_1:=1$.
*Proof.* Put $x=y=p$ and $u,w\perp p$ in (C0)–(C2): $\operatorname{Var}f(p)=1$, $\operatorname{Cov}(f(p),\partial_wf(p))=p\cdot w=0$,
$\operatorname{Cov}(\partial_uf(p),\partial_wf(p))=u\cdot w$. $\square$ [proved — elementary]

**Geodesic process and spectral moments.** For a unit-speed geodesic $\gamma(s)=\cos(s/\sqrt n)\,p+\sqrt n\sin(s/\sqrt n)\,u$
($|u|=1$, $u\perp p$), (C0) gives $\operatorname{Cov}(f(\gamma(s)),f(\gamma(s')))=\cos^n((s-s')/\sqrt n)$. So $X(s):=f_X(\gamma(s))$ is a centred
stationary Gaussian process with covariance $k(s-s')$, where
$$k(\rho):=\cos^n(\rho/\sqrt n)=\mathbb E\,e^{i\rho\Lambda},\qquad \Lambda:=\frac{\varepsilon_1+\dots+\varepsilon_n}{\sqrt n},$$
with $\varepsilon_i$ i.i.d. uniform on $\{\pm1\}$ (expand $\cos^n\theta=2^{-n}\sum_j\binom nje^{i(n-2j)\theta}$). Hence $k^{(j)}(\rho)=\mathbb E[(i\Lambda)^je^{i\rho\Lambda}]$ (real, as $\Lambda$ is symmetric),
and the moments $m_{2j}:=\mathbb E\Lambda^{2j}$ are
$$m_2=1,\qquad m_4=3-\tfrac2n,\qquad m_6=15-\tfrac{30}n+\tfrac{16}{n^2}\le15$$
(from $\mathbb E(\sum\varepsilon_i)^4=3n^2-2n$ and $\mathbb E(\sum\varepsilon_i)^6=15n^3-30n^2+16n$). Explicitly
$$k'(\rho)=-\sqrt n\sin\theta\cos^{n-1}\theta,\qquad k''(\rho)=(n-1)\sin^2\theta\cos^{n-2}\theta-\cos^n\theta,\qquad \theta=\rho/\sqrt n .$$

**F2 (Hessian entries).** For $p\in\mathbf M$ and orthonormal $u,w\in T_p\mathbf M$: $\operatorname{Var}H_X(p)(u,u)=3-\frac2n$ and
$\operatorname{Var}H_X(p)(u,w)\le3$.
*Proof.* With $\gamma$ as above, $H_X(p)(u,u)=(f_X\circ\gamma)''(0)=X''(0)$ because $\gamma$ is a geodesic, and $\operatorname{Var}X''(0)=k^{(4)}(0)=m_4=3-\frac2n$.
With $u_\pm:=(u\pm w)/\sqrt2$, $H(u,w)=\frac12\big(H(u_+,u_+)-H(u_-,u_-)\big)$, so $\operatorname{Var}H(u,w)\le\frac14(\sqrt3+\sqrt3)^2=3$. $\square$
[proved — elementary] [numerical] In fact $\operatorname{Var}H(u,w)=1-\frac1n$ and $\operatorname{Cov}(H(u,u),f(p))=-1$ (`code_A/two_point.py`(d)).

**F3 (antipodal symmetry).** $f_\xi(-x)=(-1)^nf_\xi(x)$. Hence $Y(-x)=(-1)^nY(x)$, $C_0(\xi)=-C_0(\xi)$, $|K(\pm p,\pm q)|=|K(p,q)|$, and in
frames transported by $x\mapsto-x$: $U_\xi(-p)=(-1)^nU_\xi(p)$ and $H_\xi(-p)=(-1)^nH_\xi(p)$. [proved — elementary]

**F4 (a priori bound; replaces Courant).** For $\xi\notin\Delta$, $N(\xi)\le M_{n,m}:=d(2d-1)^m$ with $d:=\max(n,2)$.
*Proof.* $n^{-1/2}Z(f_\xi)$ is the real algebraic set $\{u\in\mathbb R^{m+1}:f_\xi(\sqrt nu)=0,\ |u|^2-1=0\}$, defined by polynomials of degree
$\le d$. By Milnor [Mil64, Thm 2], the sum of the Betti numbers of a real algebraic subset of $\mathbb R^{m+1}$ defined by polynomials of degree
$\le d$ is at most $d(2d-1)^{m}$; $b_0$ is one of them. $\square$ [proved — classical] Only finiteness for each fixed $n$ is used.

**F5 (rotation invariance).** For $R\in O(m+1)$ there is $\varrho(R)\in O(D)$ with $f_\xi\circ R^{-1}=f_{\varrho(R)\xi}$. Indeed $K(R^{-1}x,R^{-1}y)=K(x,y)$,
so $Y\circ R^{-1}$ and $Y$ are bases of the same space with the same Gram kernel, hence $Y\circ R^{-1}=QY$ with $Q$ orthogonal, and
$\varrho(R):=Q^T$. Consequently $N\circ\varrho(R)=N$, $\varrho(R)\Delta=\Delta$ and the law of $X$ is $\varrho$-invariant. $O(m+1)$ acts
transitively on $\{(p,q):d(p,q)=\rho\}$, and changing orthonormal frames at $p$ and $q$ conjugates $A,B,S$ by orthogonal matrices
$\operatorname{diag}(1,O_p)$, $\operatorname{diag}(1,O_q)$. So $A$ is frame-independent, and the spectrum of $S(p,q)$ and $|K(p,q)|$ depend
only on $\rho$. ($\varrho$ is reducible, $\mathcal P_n=\bigoplus_j|x|^{2j}\mathcal H_{n-2j}$; this is harmless because N096 Prop. C is not used.)
[proved — classical]

**F6 (homogeneity).** $Z(f_{\lambda\xi})=Z(f_\xi)$ for $\lambda\ne0$, so $N(\lambda\xi)=N(\xi)$ and $\lambda\Delta=\Delta$. [proved — trivial]

---

## 3. The discriminant and the structure of $N$

**Lemma 3.1 (regular part) [TRANSPLANTED: N096 Lemma 3.1].**
- (a) $\Delta$ is closed, $\lambda\Delta=\Delta$ for $\lambda\ne0$, and $\Delta$ is Lebesgue-null, for every $n\ge1$.
- (b) Let $\xi_0\in\Delta_{reg}$ with $C_0(\xi_0)=\{\pm p_0\}$. There are an open $\mathcal U\ni\xi_0$ and a smooth $p:\mathcal U\to\mathbf M$ with $p(\xi_0)=p_0$
  such that $p(\xi)$ is a non-degenerate critical point of $f_\xi$, $c(\xi):=f_\xi(p(\xi))$ satisfies $\nabla c(\xi)=Y(p(\xi))$ (a unit vector), and
  $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$. Consequently $\Delta_{reg}$ is relatively open in $\Delta$ and is a smooth hypersurface
  with unit normal $\mathbf v(\xi)=Y(p(\xi))$, and $\Delta_{sing}$ is closed. Shrinking $\mathcal U$, one may take $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ with $W$
  a ball in $\mathbb R^{D-1}$ and $\Psi$ a diffeomorphism with $c(\Psi(\kappa,w))=\kappa$; then $\mathcal U_\pm:=\{\pm c>0\}\cap\mathcal U$ are connected.

*Proof.* As in N096. (a) $W:=\{(p,\xi):M(p)\xi=0\}$ is closed and $\Delta=\pi_2(W)$ is the projection along the compact factor $\mathbf M$, hence closed. By
F1, $M(p)$ has rank $m+1$ for every $p$, so $W$ is a smooth vector bundle of rank $D-m-1$ over the $m$-manifold $\mathbf M$, a $(D-1)$-manifold, and
its smooth image $\Delta$ is Lebesgue-null. Homogeneity is F6. (b) Implicit function theorem for $G(p,\xi)=\nabla f_\xi(p)$ at $(p_0,\xi_0)$, where
$\partial_pG=H_{\xi_0}(p_0)$ is invertible. The chain rule gives $\partial_\xi c=Y(p(\xi))$, with $|Y|=1$ by F1. By F3, $-p(\xi)$ is the unique critical point in
$-\mathcal V$, with value $\pm c(\xi)$. Compactness and continuity exclude other level-0 critical points for $\xi$ near $\xi_0$. The straightening $\Psi$
exists since $\nabla c\neq0$. $\square$ [proved — full proof below; audit pending]

**Lemma 3.2 (area formula for $\Delta$) [TRANSPLANTED: N096 Lemma 3.2; constant now $1$].** For every Borel $g:\mathbf M\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_{\mathbf M}\int_{L_p}g(p,\xi)\,|\det H_\xi(p)|\,dH^{D-m-1}(\xi)\,dV(p).\tag{★}$$

*Proof.* As in N096. On a chart domain $U\subset\mathbf M$ with smooth orthonormal frames $(e_1,\dots,e_m)$ of $T\mathbf M$ and $(b_1,\dots,b_{D-m-1})$ of
$L_p$ (Gram–Schmidt applied to $\Pi_pb^0_j$, $\Pi_p=I-M(p)^TM(p)$), put $F(p,z)=\sum_jz_jb_j(p)$, so that $F^{-1}(\xi)\cong C_0(\xi)\cap U$. Apply the area formula
(Federer [Fed, 3.2.3, 3.2.46]). Jacobian: for $\xi=F(p,z)$ and $v\in T_p$, $w_v:=\partial_vF$ satisfies $\langle w_v,Y(p)\rangle=-\partial_vf_\xi(p)=0$ and
$\langle w_v,e_iY(p)\rangle=-H_\xi(p)(v,e_i)$ (the connection term multiplies $\nabla f_\xi(p)=0$). By F1, $(e_1Y,\dots,e_mY,Y,b_1,\dots,b_{D-m-1})$ is an
orthonormal basis of $\mathbb R^D$. In it and in $(e_1,\dots,e_m,\partial_{z_1},\dots)$,
$$DF=\begin{pmatrix}-H_\xi(p)&0\\0&0\\P&I_{D-m-1}\end{pmatrix},\qquad DF^TDF=\begin{pmatrix}H^2+P^TP&P^T\\P&I\end{pmatrix},$$
so $\det(DF^TDF)=\det H^2$ (Schur complement) and $J_F=|\det H_\xi(p)|$. Since $F(p,\cdot)$ is an isometry onto $L_p$, the area formula with $h(p,z)=g(p,F(p,z))$
gives (★) on $U$; sum over a countable Borel partition of $\mathbf M$. $\square$ [proved — full proof below; audit pending]

**Corollary 3.3 [TRANSPLANTED: N096 Cor. 3.3].** (a) $H^{D-1}(\Delta\cap B_R)=R^{D-1}H^{D-1}(\Delta\cap B_1)<\infty$. (b)
$\Delta_{deg}:=\{\xi:\exists p\in C_0(\xi),\ \det H_\xi(p)=0\}$ is $H^{D-1}$-null.
*Proof.* (a) Take $g=\mathbf 1_{B_R}(\xi)$ in (★); on $\Delta$, $\#C_0\ge1$, and $|\det H_\xi(p)|\le C_n|\xi|^m$, so the right side is at most
$\operatorname{Vol}(\mathbf M)\,C_nR^m\,\omega_{D-m-1}R^{D-m-1}$. Scaling is F6. (b) Take $g=\mathbf 1\{\det H_\xi(p)=0\}$. $\square$
[proved — full proof below; audit pending]

**Lemma 3.4′ (singular part is null) [NEW proof].** For $n\ge3$, $H^{D-1}(\Delta_{sing})=0$.

*Proof.* If $\xi\in\Delta\setminus\Delta_{deg}$ and $C_0(\xi)\subset\{p,-p\}$, then $C_0(\xi)=\{p,-p\}$ by F3, so $\xi\in\Delta_{reg}$. Hence
$$\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(W_2),\qquad W_2:=\{(p,q,\xi):(p,q)\in\Omega,\ M(p)\xi=0=M(q)\xi\},\qquad \Omega:=\{(p,q)\in\mathbf M^2:q\ne\pm p\}.$$
The Gram matrix of the $2(m+1)$ rows of $\binom{M(p)}{M(q)}$ is $\Sigma_1=\begin{pmatrix}I&B\\B^T&I\end{pmatrix}$ (F1), and
$\operatorname{rank}\Sigma_1=(m+1)+\operatorname{rank}S$ (Schur complement). By Lemma 6.4, for $(p,q)\in\Omega$: $\sigma_2(S)>0$, so $\operatorname{rank}S\ge m$ and the
rank is $\ge2m+1$; and the rank is $2m+2$ exactly when $s_n(d(p,q))\ne0$. Let $Z_n:=\{\rho\in(0,\pi\sqrt n):s_n(\rho)=0\}$, a countable set closed in
$(0,\pi\sqrt n)$ (Lemma 6.4(b)). Split $\Omega=\Omega_{reg}\cup\bigcup_{\rho_0\in Z_n}\Sigma_{\rho_0}$ with $\Sigma_{\rho_0}:=\{(p,q):d(p,q)=\rho_0\}$ and
$\Omega_{reg}:=\Omega\setminus\bigcup_{\rho_0\in Z_n}\Sigma_{\rho_0}$, which is open.
- Over $\Omega_{reg}$ (a $2m$-manifold) the rank is $2m+2$, so $W_2\cap(\Omega_{reg}\times\mathbb R^D)$ is a smooth vector bundle of rank $D-2m-2$: a
  $(D-2)$-manifold. ($D\ge2m+2$ holds because the rank equals $2m+2$ at $\rho=\pi\sqrt n/2$.)
- For $0<\rho_0<\pi\sqrt n$, $\Sigma_{\rho_0}$ is a smooth compact $(2m-1)$-submanifold: it is a level set of $(p,q)\mapsto p\cdot q$, whose differential
  $(u,w)\mapsto u\cdot q+p\cdot w$ on $T_p\times T_q$ vanishes only if $q=\pm p$. On $\Sigma_{\rho_0}$ with $\rho_0\in Z_n$ the rank is exactly $2m+1$, so the
  kernels form a smooth vector bundle of rank $D-2m-1$ (constant-rank kernel bundle): again a $(D-2)$-manifold.

Thus $W_2$ is a countable union of $(D-2)$-manifolds, and its image under the smooth map $\pi_3$ has $\sigma$-finite $H^{D-2}$-measure, hence
$H^{D-1}$-measure zero. Combine with Cor. 3.3(b). $\square$ [proved — full proof below; audit pending]

(N096 Lemma 3.4 assumed (ND$_n$): rank $2m+2$ everywhere on $\Omega$. That is not needed here, so no compactness argument enters
Theorem B.)

**Lemma 3.5′ (constancy and jump) [NEW for $m\ge3$ and for Morse indices $0$ and $m$].**
- (a) $N$ is locally constant on $\mathbb R^D\setminus\Delta$.
- (b) Let $n\ge3$, $\xi_0\in\Delta_{reg}$, and $\mathcal U,c,\mathcal U_\pm$ as in Lemma 3.1. Then $N\equiv N_\pm$ on $\mathcal U_\pm$, and $J(\xi_0):=N_+-N_-$ satisfies
  $|J(\xi_0)|\le2$. Here $+$ is the side into which $\mathbf v=\nabla c$ points. Changing $p(\xi)$ to $-p(\xi)$ multiplies both $\mathbf v$ and $J$ by
  $(-1)^n$, so $J\mathbf v$ is well defined.

Two standard tools first.

**Lemma 3.5′.E (Ehresmann with boundary).** Let $\mathcal Z$ be a smooth manifold with boundary and $\pi:\mathcal Z\to I=(-\kappa_0,\kappa_0)$ a proper smooth
map such that $\pi$ and $\pi|_{\partial\mathcal Z}$ are submersions. Then there is a smooth flow $\Phi_s$, defined on
$\{(z,s):\pi(z)+s\in I\}$, with $\pi(\Phi_s(z))=\pi(z)+s$, $\Phi_s(\partial\mathcal Z)\subset\partial\mathcal Z$ and $\Phi_s(\operatorname{int}\mathcal Z)\subset\operatorname{int}\mathcal Z$. In particular,
$\Theta_\kappa:=\Phi_\kappa|_{\pi^{-1}(0)}$ is a diffeomorphism of pairs $(\pi^{-1}(0),\partial\pi^{-1}(0))\to(\pi^{-1}(\kappa),\partial\pi^{-1}(\kappa))$.

*Proof.* Build a smooth vector field $V$ with $d\pi(V)=1$ that is tangent to $\partial\mathcal Z$ along $\partial\mathcal Z$. Near an interior point, take any local lift of
$\partial_\kappa$. Near a boundary point, take a boundary chart with $\partial\mathcal Z=\{x_1=0\}$; since $\pi|_{\partial\mathcal Z}$ is a submersion there is $j\ge2$ with
$\partial_{x_j}\pi\ne0$, and $V:=(\partial_{x_j}\pi)^{-1}\partial_{x_j}$ works. Both conditions are preserved by convex combinations, so a partition of unity glues
the local fields. Extend $V$ across $\partial\mathcal Z$ in a collar. $\partial\mathcal Z$ is then an invariant submanifold, and by uniqueness of integral
curves no trajectory crosses it, so the interior and the boundary are both invariant. Along trajectories $\pi$ increases at unit speed; since $\pi$ is proper,
a trajectory cannot leave every compact set while $\pi$ stays in a compact subinterval of $I$. Hence $\Phi_s(z)$ exists while $\pi(z)+s\in I$, and
$\Theta_\kappa^{-1}=\Phi_{-\kappa}|_{\pi^{-1}(\kappa)}$. $\square$ [proved — standard]

**Lemma 3.5′.G (gluing).** Let $Z=W\cup I$ be a compact space, where $W$ and $I$ are compact manifolds with boundary, $W\cap I=\partial W=\partial I=:\Sigma$,
and $\Sigma$ has finitely many components. Let $\mathcal G$ be the bipartite multigraph with vertex set $\pi_0(W)\sqcup\pi_0(I)$ and one edge for each
$\sigma\in\pi_0(\Sigma)$, joining the component of $W$ containing $\sigma$ to the component of $I$ containing $\sigma$. Then $b_0(Z)=b_0(\mathcal G)$.

*Proof.* Send each vertex (a component of $W$ or of $I$, a connected set) to the component of $Z$ containing it. The two ends of an edge $\sigma$ both
contain $\sigma\ne\emptyset$, so they go to the same component; this gives a map $\pi_0(\mathcal G)\to\pi_0(Z)$, onto since $Z=W\cup I$. For a component $C$ of
$\mathcal G$, let $U_C$ be the union of its pieces. $U_C$ is connected (connected pieces chained by non-empty intersections) and closed. Suppose a point $x$ lies in a piece $P$ of $C$ and a piece $P'$ of $C'\ne C$. Distinct components of $W$
(or of $I$) are disjoint, so one of $P,P'$ is a $W$-piece and the other an $I$-piece, and $x\in W\cap I=\Sigma$. Then the component $\sigma\ni x$
of $\Sigma$ lies in both, so $\sigma$ is an edge joining $P$ and $P'$, contradicting $C\ne C'$. Hence $Z$ is the disjoint union of finitely many closed connected sets $U_C$, which are therefore exactly its
components. $\square$ [proved — elementary]

*Proof of Lemma 3.5′.* (a) As in N096: for a ball $B\subset\mathbb R^D\setminus\Delta$, $\{(x,\xi)\in\mathbf M\times B:f_\xi(x)=0\}$ is a smooth manifold
($\partial_\xi f_\xi(x)=Y(x)\ne0$), and its projection to $B$ is a proper submersion ($\nabla_xf_\xi\ne0$ there). Ehresmann's theorem makes it a trivial fibration over the
contractible $B$.

(b) Constancy on the connected sets $\mathcal U_\pm\subset\mathbb R^D\setminus\Delta$ follows from (a). Let $\mathbf v_0:=Y(p_0)$, $k_0:=f_{\mathbf v_0}=K(p_0,\cdot)$, and
$f_\kappa:=f_{\xi_0+\kappa\mathbf v_0}=f_{\xi_0}+\kappa k_0$. Since $c(\xi_0+\kappa\mathbf v_0)=\kappa+o(\kappa)$, $N_\pm=N(f_{\pm\kappa})$ for small $\kappa>0$.

*Step 1 (local model).* $k_0(\pm p_0)=(\pm1)^n$. On small neighbourhoods of $\pm p_0$ we have $|k_0|\ge\frac12$, and there
$Z(f_\kappa)=\{g=-\kappa\}$ with $g:=f_{\xi_0}/k_0$. By F3, $f_{\xi_0}$ and $k_0$ have the same parity, so **$g$ is even**: $g(-x)=g(x)$. At $p_0$, $g$ has
a non-degenerate critical point with $g(p_0)=0$ and $\operatorname{Hess}g(p_0)=H_{\xi_0}(p_0)$, of some index $k\in\{0,\dots,m\}$. (Unlike spherical
harmonics, $k=0$ or $k=m$ — a level-0 extremum — is possible.) By the Morse lemma [Mil63, Lemma 2.2] there is a chart $\phi$ near $p_0$ with
$\phi(p_0)=0$ and $g\circ\phi^{-1}(y)=Q(y):=-|y'|^2+|y''|^2$, $y=(y',y'')\in\mathbb R^k\times\mathbb R^{m-k}$. Take $\delta>0$ with $\bar B_\delta$ inside the chart image,
put $E_+:=\phi^{-1}(\bar B_\delta)$ and $E_-:=-E_+$ with chart $\phi\circ(-\mathrm{id})$, in which $g$ is again $Q$ because $g$ is even. Shrink $\delta$ so that
$E_+\cap E_-=\emptyset$ and $|k_0|\ge\frac12$ on $E_\pm$. Model facts, for $|c|<\delta^2$ (with $S^{-1}:=\emptyset$, $D^0:=$ point):
- (M1) $\{Q=c\}$ meets $S_\delta=\partial B_\delta$ transversally. On $\{Q=c\}\cap S_\delta$ we have $|y'|^2=\frac{\delta^2-c}2>0$ and $|y''|^2=\frac{\delta^2+c}2>0$,
  so $\nabla Q=2(-y',y'')$ and $\nabla|y|^2=2(y',y'')$ are independent.
- (M2) $\Sigma_c:=\{Q=c\}\cap S_\delta=S^{k-1}(r'_c)\times S^{m-k-1}(r''_c)$ with $r'_c=\sqrt{(\delta^2-c)/2}$, $r''_c=\sqrt{(\delta^2+c)/2}$. The map
  $(\omega',\omega'',c)\mapsto(r'_c\omega',r''_c\omega'')$ trivializes $\bigcup_{|c|<\delta^2}\Sigma_c\times\{c\}$, so each component of $\Sigma_c$ has a
  continuous continuation in $c$, through $c=0$.
- (M3) $I_c:=\{Q=c\}\cap\bar B_\delta$ is diffeomorphic to $D^k\times S^{m-k-1}$ if $c>0$ (via $y\mapsto(y',y''/|y''|)$) and to $S^{k-1}\times D^{m-k}$ if
  $c<0$, with boundary $\Sigma_c$.

*Step 2 (outside).* $M':=\mathbf M\setminus\operatorname{int}(E_+\cup E_-)$ is a compact manifold with boundary $\partial E_+\sqcup\partial E_-$. There is
$\kappa_0\in(0,\delta^2/2)$ such that for $|\kappa|<\kappa_0$, $\nabla f_\kappa\neq0$ on $Z(f_\kappa)\cap M'$; otherwise a limit point would lie in
$C_0(\xi_0)\cap M'=\emptyset$. By (M1), $Z(f_\kappa)\pitchfork\partial M'$. So
$\mathcal Z:=\{(x,\kappa)\in M'\times(-\kappa_0,\kappa_0):f_\kappa(x)=0\}$ is a smooth manifold with boundary. (The function $(x,\kappa)\mapsto f_\kappa(x)$ has
$0$ as a regular value on $M'\times I$ and on $\partial M'\times I$.) The projection $\pi(x,\kappa)=\kappa$ is proper, and both it and its restriction
to $\partial\mathcal Z$ are submersions, because $\nabla_xf_\kappa\ne0$ and $\nabla_{\partial M'}f_\kappa\ne0$ on the zero set. Let $W_\kappa:=Z(f_\kappa)\cap M'$ and
$\Sigma^\pm_\kappa:=Z(f_\kappa)\cap\partial E_\pm$, so that $\partial W_\kappa=\Sigma^+_\kappa\sqcup\Sigma^-_\kappa$. Lemma 3.5′.E gives diffeomorphisms of pairs
$\Theta_\kappa:(W_0,\partial W_0)\to(W_\kappa,\partial W_\kappa)$.

*Labelling.* For each component $\sigma$ of $\partial W_0$, let $\sigma(\kappa)$ be its continuation in the model (M2), and put
$\Gamma_\sigma:=\bigcup_\kappa\sigma(\kappa)\times\{\kappa\}$. Since $\partial\mathcal Z=\bigcup_\kappa(\Sigma^+_\kappa\sqcup\Sigma^-_\kappa)\times\{\kappa\}$, the model
trivialization (M2), applied in both balls, is a diffeomorphism $\partial W_0\times(-\kappa_0,\kappa_0)\to\partial\mathcal Z$ carrying $\sigma\times(-\kappa_0,\kappa_0)$ onto
$\Gamma_\sigma$. So the $\Gamma_\sigma$ are exactly the components of $\partial\mathcal Z$. The trajectory of $\sigma$ under the flow is a connected subset of $\partial\mathcal Z$ meeting
$\Gamma_\sigma$, so $\Theta_\kappa(\sigma)\subset\Gamma_\sigma\cap\pi^{-1}(\kappa)$, hence $\Theta_\kappa(\sigma)=\sigma(\kappa)$. Consequently the incidence data
— the set $\pi_0(W_\kappa)$, and for each port $\sigma\in\pi_0(\partial W_0)$ the component of $W_\kappa$ containing $\sigma(\kappa)$ — is the same for all
$|\kappa|<\kappa_0$ under these identifications.

*Step 3 (count).* For $0<|\kappa|<\kappa_0$, $Z(f_\kappa)=W_\kappa\cup I^+_\kappa\cup I^-_\kappa$ with $I^\pm_\kappa:=Z(f_\kappa)\cap E_\pm$, which is the model $I_{-\kappa}$ in each ball
(Step 1). Lemma 3.5′.G gives $N(f_\kappa)=b_0(\mathcal G_\kappa)$. Here $\mathcal G_\kappa$ has a fixed $W$-side (Step 2) and, at each ball, $I$-vertices
and port incidences given by the model with $c=-\kappa$; these depend only on $\operatorname{sign}\kappa$ and on the common index $k$ at $\pm p_0$
($g$ is even).

*Step 4 (one ball changes $b_0$ by at most 1).* Fix one ball and switch its inner part from $c<0$ to $c>0$, keeping the rest of the graph fixed. Let
$\mathcal G^0$ be the graph with that ball's $I$-vertices and port edges removed. By (M2)–(M3):
- ($\alpha$) $k=0$ (or $k=m$): there are no ports. The inner part is a small sphere $S^{m-1}$ for one sign of $c$ and empty for the other, so an isolated
  vertex appears or disappears: change exactly $1$.
- ($\beta$) $2\le k\le m-2$ (only if $m\ge4$): one port, and the inner part is connected for both signs ($D^k\times S^{m-k-1}$, resp. $S^{k-1}\times D^{m-k}$).
  The graphs are isomorphic: change $0$.
- ($\gamma$) $m\ge3$, $k=1$: two ports $\sigma_1,\sigma_2$ (from $S^0\times S^{m-2}$), with $W$-ends $w_1,w_2$. For $c>0$ the inner part $D^1\times S^{m-2}$ is one vertex
  joined to both ports, so $b_0=b_0(\mathcal G^0)-\mathbf 1[w_1\not\sim w_2\text{ in }\mathcal G^0]$. For $c<0$ it is two vertices ($S^0\times D^{m-1}$), each a leaf on one
  port, so $b_0=b_0(\mathcal G^0)$. Change $\le1$. The case $k=m-1$ is the same with the signs of $c$ swapped.
- ($\delta$) $m=2$, $k=1$: four ports (from $S^0\times S^0$) with $W$-ends $w_1,\dots,w_4$; for either sign the inner part is two arcs, i.e. two degree-2 vertices
  realizing a perfect matching $\mathsf M_\pm$ of the four ports. Let $\mathsf P$ be the partition of $\{1,2,3,4\}$ induced by connectivity in
  $\mathcal G^0$. Then $b_0=b_0(\mathcal G^0)-\#\mathsf P+\#(\mathsf P\vee\mathsf M_\pm)$. Every block of $\mathsf P\vee\mathsf M$ is a union of matching pairs, so
  $\#(\mathsf P\vee\mathsf M)\in\{1,2\}$: change $\le1$. (This is N096's perfect-matching claim.)

Switching $E_+$ and then $E_-$ gives $|N_+-N_-|=|b_0(\mathcal G_\kappa)-b_0(\mathcal G_{-\kappa})|\le2$. The sign rule follows from $Y(-p)=(-1)^nY(p)$. $\square$
[proved — full proof below; audit pending]

**Lemma 3.6 (BV structure) [TRANSPLANTED: N096 Lemma 3.6, with $n^2$ replaced by $M_{n,m}$].** For $n\ge3$:
$N\in BV_{loc}(\mathbb R^D)\cap L^\infty$, $DN=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, and $|DN|(B_R)\le2H^{D-1}(\Delta\cap B_R)\le C_nR^{D-1}$.

*Proof.* Verbatim N096 Lemma 3.6. Step 1: Gauss–Green on the boxes $\mathcal U_\pm$ of Lemma 3.1, plus local constancy (Lemma 3.5′(a)), for test fields supported
off the closed set $\Delta_{sing}$. Step 2: remove the compact $H^{D-1}$-null set $\Delta_{sing}\cap\bar B_R$ (Lemma 3.4′) with cut-offs $\varphi_\delta$ satisfying
$\int|\nabla\varphi_\delta|\le C_D\delta$. The error term is bounded by $M_{n,m}\|\psi\|_\infty C_D\delta$ (F4 in place of Courant). Dominated convergence uses $|J|\le2$
(Lemma 3.5′) and Cor. 3.3(a). Nothing in that argument depends on $m$. $\square$ [proved — full proof below; audit pending]

---

## 4. Proof of Theorem B [TRANSPLANTED: N096 §4, verbatim up to $n^2\to M_{n,m}$]

The first two items are Lemmas 3.4′, 3.5′ and 3.6. The rest is N096 §4, which never uses the dimension:
- *Continuity of $\Phi$ on $[0,1]$*: $X^{t_0}$ avoids the Lebesgue-null closed set $\Delta$ a.s. (Lemma 3.1(a)), $N$ is locally constant off $\Delta$, and
  $|N|\le M_{n,m}$; dominated convergence.
- *Heat identity*: $\gamma_t(x,y)=\prod_{i=1}^Dg_t(x_i,y_i)$ with $\partial_tg_t=\partial_a\partial_bg_t$, hence $\partial_t\gamma_t=\sum_i\partial_{x_i}\partial_{y_i}\gamma_t$, with
  Gaussian bounds $C(1+|x|+|y|)^4e^{-(|x|^2+|y|^2)/4}$ on $t\in[t_1,t_2]\subset(0,1)$. So $\Phi\in C^1((0,1))$ and
  $\Phi'(t)=\sum_i\iint N(x)N(y)\partial_{x_i}\partial_{y_i}\gamma_t$.
- *Two integrations by parts* using $DN=J\mathbf v H^{D-1}\llcorner\Delta_{reg}$, $|N|\le M_{n,m}$ and $|DN|(B_R)\le C_nR^{D-1}$. They give
  $\Phi'(t)=\iint J(\xi)J(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t$, and $\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=K(p(\xi),p(\eta))$.
- *Variance*: Mehler's formula $\Phi(t)=\sum_kt^k\|\Pi_kN\|^2$ [Jan, Ch. 4] gives $\Phi'\ge0$ and $\int_0^1\Phi'=\Phi(1)-\Phi(0)=\operatorname{Var}N$.

The integrand $J(\xi)J(\eta)K\gamma_t$ is absolutely integrable for $t<1$, since $|JJK|\le4$, $\gamma_t\le C_te^{-(|\xi|^2+|\eta|^2)/4}$ and
$H^{D-1}(\Delta\cap B_R)\le CR^{D-1}$. $\square$ [proved — full proof below; audit pending]

---

## 5. Two-point Kac–Rice bound

**Lemma 5.1 (Gaussian disintegration on a kernel) [TRANSPLANTED unchanged: N096 Lemma 5.1].** Let $W\sim N(0,\Gamma)$ on $\mathbb R^a$ with
$\Gamma>0$ and density $\gamma_W$, $T:\mathbb R^a\to\mathbb R^b$ linear and onto, and $\varphi\ge0$ Borel. Then
$\int_{\ker T}\varphi\gamma_W\,dH^{a-b}=\sqrt{\det TT^*}\,p_{TW}(0)\,\mathbb E[\varphi(W)\mid TW=0]$ (Gaussian-regression version).
[proved — see N096; coarea formula for the linear map $T$]

**Proposition 5.2 (two-point formula) [TRANSPLANTED: N096 Prop. 5.2; constants recomputed].** Let $n\ge3$ and $0<t<1$. Then
$$\iint_{\Delta_{reg}^2}|K(p(\xi),p(\eta))|\,\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}=\frac14\iint_{\mathbf M^2}|K(p,q)|\,p_t(p,q)\,dV(p)\,dV(q),$$
$$p_t(p,q):=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}\,\mathbb E\big[|\det H_X(p)|\,|\det H_{X^t}(q)|\ \big|\ U_X(p)=0,\ U_{X^t}(q)=0\big],\qquad
\Sigma_t:=\begin{pmatrix}I&tB\\tB^T&I\end{pmatrix}.$$

*Proof.* On $\Delta_{reg}$, $C_0(\xi)=\{\pm p(\xi)\}$ and $|K|$ is invariant under $p\mapsto-p$ (F3). So the double sum of $|K|$ over
$C_0(\xi)\times C_0(\eta)$ is $4|K(p(\xi),p(\eta))|$, and $\Delta_{sing}$ is null (Lemma 3.4′). Apply (★) in $\xi$, then in $\eta$ (Tonelli; constant $1$ each time).
Then apply Lemma 5.1 with $W=(X,X^t)$, $\Gamma=\begin{pmatrix}I&tI\\tI&I\end{pmatrix}>0$, $T=M(p)\oplus M(q)$ (onto, by F1), $\ker T=L_p\times L_q$,
$TT^*=A\oplus A=I$, $TW=(U_X(p),U_{X^t}(q))$ with covariance $\Sigma_t$, and $p_{TW}(0)=(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$. The total constant is
$\frac14\cdot1\cdot1$. $\square$ [proved — full proof below; audit pending]

**Lemma 5.3′ (Hessian factor) [NEW].** For all $p,q\in\mathbf M$ and $t\in(0,1)$, the conditional expectation in $p_t$ is at most
$c^H_m:=(m!)^2(2m-1)!!\,3^m$.

*Proof.* Conditionally on $(U_X(p),U_{X^t}(q))=0$, the pair $(H_X(p),H_{X^t}(q))$ is a centred Gaussian vector (regression version). Its conditional
covariance is the unconditional one minus a positive semidefinite matrix, so every entry of $H_X(p)$ has conditional variance $\le3$ (F2); the same
holds for $H_{X^t}(q)$, since $X^t\sim N(0,I_D)$. For an $m\times m$ matrix $H$ with centred Gaussian entries of variance $\le3$, the expansion
$\det H=\sum_\pi\operatorname{sgn}\pi\prod_iH_{i\pi(i)}$, Cauchy–Schwarz over the $m!$ terms and Hölder with $m$ factors give
$$\mathbb E(\det H)^2\le m!\sum_\pi\prod_{i=1}^m\big(\mathbb EH_{i\pi(i)}^{2m}\big)^{1/m}\le (m!)^2\,(2m-1)!!\,3^m .$$
Cauchy–Schwarz for the product of the two determinants finishes. $\square$ [proved — full proof below; audit pending]

**Lemma 5.4′ (time integral) [NEW].** Let $S$ be symmetric with eigenvalues $0\le\sigma_1\le\sigma_2\le\dots\le\sigma_{m+1}\le1$ and $\sigma_2>0$, let
$S=I-B^TB$, and let $\Sigma_t$ be as in Prop. 5.2. Then, for $m\ge2$,
$$\int_0^1(\det\Sigma_t)^{-1/2}\,dt\ \le\ \tfrac12\big(\tfrac43\big)^{\frac{m+1}2}+2^m\mathcal I_m\,\sigma_2^{-\frac{m-1}2}\ \le\ C^{(1)}_m\,\sigma_2^{-\frac{m-1}2},
\qquad \mathcal I_m:=\int_0^\infty\frac{du}{(1+u^2)^{m/2}}<\infty,$$
with $C^{(1)}_m:=\frac12(\frac43)^{(m+1)/2}+2^m\mathcal I_m$.

*Proof.* By the Schur complement, $\det\Sigma_t=\det(I-t^2B^TB)=\det\big((1-t^2)I+t^2S\big)=\prod_{i=1}^{m+1}\big(1-t^2+t^2\sigma_i\big)$.
- On $[0,\frac12]$ every factor is $\ge\frac34$, giving at most $\frac12(\frac43)^{(m+1)/2}$.
- On $[\frac12,1)$ put $\varepsilon:=\sqrt{1-t^2}\in(0,\frac{\sqrt3}2]$. The $i=1$ factor is $\ge\varepsilon^2$, and each factor with $i\ge2$ is $\ge\varepsilon^2+\sigma_2/4$. Since
  $dt=-(\varepsilon/t)\,d\varepsilon$ and $t\ge\frac12$,
  $$\int_{1/2}^1(\det\Sigma_t)^{-1/2}dt\le\int_0^{\sqrt3/2}\frac1\varepsilon\Big(\varepsilon^2+\frac{\sigma_2}4\Big)^{-\frac m2}\frac{\varepsilon}{t}\,d\varepsilon
  \le2\int_0^\infty\Big(\varepsilon^2+\frac{\sigma_2}4\Big)^{-\frac m2}d\varepsilon=2\Big(\frac{\sigma_2}4\Big)^{\frac{1-m}2}\mathcal I_m=2^m\mathcal I_m\,\sigma_2^{-\frac{m-1}2}.$$

Finally use $\sigma_2\le1$. $\square$ [proved — full proof below; audit pending]

The point is that the smallest eigenvalue $\sigma_1$ (which is $\asymp\rho^6$ near the diagonal) enters only through the integrable factor
$\varepsilon^{-1}\cdot\varepsilon\,d\varepsilon$; only $\sigma_2$ matters.

**Remark 5.5 (why N096 Lemma 5.4 does not suffice for $m\ge3$).** Minkowski's inequality
$\det((1-t^2)I+t^2S)\ge(1-t^2+t^2s^{1/(m+1)})^{m+1}$ gives $\int_0^1(\det\Sigma_t)^{-1/2}dt\lesssim s^{-(m-1)/(2(m+1))}$ with $s=\det S$. For Kostlan
$s\asymp\rho^{2m+6}$ as $\rho\to0$ ([numerical] log-slopes $2m+6$ for $m=2,3,4$; `code_A/two_point.py`(e)). Hence the Minkowski bound is
$\asymp\rho^{-(m-1)(m+3)/(m+1)}$, and against the volume element $\rho^{m-1}d\rho$ this leaves $\rho^{-2(m-1)/(m+1)}$. That is integrable only for $m=2$
($\rho^{-2/3}$, the N096 case); for $m=3$ it is $\rho^{-1}$ (logarithmic divergence), and worse for $m\ge4$. Lemma 5.4′ with $\sigma_2\asymp\rho^2$ gives
$\rho^{1-m}$, so the integrand $\rho^{m-1}\cdot\rho^{1-m}$ is bounded for every $m$. [numerical] `code_A/time_integral.py`(1)–(2): the actual
integral is $\le0.21\times$ the bound of Lemma 5.4′, $\rho^{m-1}\int_0^1(\det\Sigma_t)^{-1/2}dt$ tends to a finite limit, while the Minkowski
quantity grows like $\rho^{-2(m-1)/(m+1)}$, for $m=2,3,4,6$.

---

## 6. Two-point non-degeneracy for Kostlan [NEW]

**Lemma 6.1 (block structure).** Let $q\ne\pm p$, $\rho=d(p,q)$, $\theta=\rho/\sqrt n$. Let $\gamma$ be the unit-speed geodesic from $p$ to $q$, with frames
$e_1(p)=\gamma'(0)$ and $e_1(q)=\gamma'(\rho)$, and let $e_2,\dots,e_m$ be an orthonormal basis of $\operatorname{span}(p,q)^\perp$ (tangent at both points). Order
$U=(f,\partial_1f,\partial_2f,\dots,\partial_mf)$ at each point. Then
$$B=\begin{pmatrix}k&k'&0\\-k'&-k''&0\\0&0&\tilde q\,I_{m-1}\end{pmatrix},\qquad \tilde q:=\cos^{n-1}\theta,$$
with $k,k',k''$ evaluated at $\rho$, and
$$S=I-B^TB=S_2\oplus\tau I_{m-1},\qquad \tau:=1-\tilde q^2,\qquad S_2=\begin{pmatrix}1-k^2-k'^2&-k'(k+k'')\\-k'(k+k'')&1-k'^2-k''^2\end{pmatrix}.$$
So $s_n(\rho)=\det S_2\cdot\tau^{m-1}$, and the eigenvalues of $S$ are $\sigma_-\le\sigma_+$ (those of $S_2$) and $\tau$ with multiplicity $m-1$. Moreover:
- (c) the spectrum of $S$ at $\rho$ equals the spectrum at $\pi\sqrt n-\rho$, and $|K|$ takes the same value at both.

*Proof.* The $(f,\partial_1f)$ block is the covariance of $(X(0),X'(0);X(\rho),X'(\rho))$ for the geodesic process, with $r(s,s')=k(s-s')$:
$\operatorname{Cov}(X(0),X(\rho))=k(\rho)$, $\operatorname{Cov}(X(0),X'(\rho))=\partial_{s'}r(0,\rho)=k'(\rho)$, $\operatorname{Cov}(X'(0),X(\rho))=-k'(\rho)$ and
$\operatorname{Cov}(X'(0),X'(\rho))=-k''(\rho)$ ($k$ even). For $j\ge2$, $e_j\perp p,q$, so by (C1)–(C2) every covariance between $\partial_jf$ (at $p$ or $q$) and
$f,\partial_1f$ (at $p$ or $q$) vanishes, and $\operatorname{Cov}(\partial_jf(p),\partial_lf(q))=(p\cdot q/n)^{n-1}\delta_{jl}=\cos^{n-1}\theta\,\delta_{jl}$. With $A=I$ (F1),
$S=I-B^TB$, and $B_2^TB_2=\begin{pmatrix}k^2+k'^2&kk'+k'k''\\kk'+k'k''&k'^2+k''^2\end{pmatrix}$.

(c) By F3 and F5, $U(-q)=(-1)^nU(q)$ in transported frames and $d(p,-q)=\pi\sqrt n-\rho$, so $\operatorname{Cov}(U(-q)\mid U(p))=\operatorname{Cov}(U(q)\mid U(p))$
up to an orthogonal change of frame. Directly: under $\theta\mapsto\pi-\theta$, the diagonal entries of $S_2$ and $\tau$ are unchanged and the off-diagonal entry of $S_2$
changes sign. $\square$ [proved — full proof below; audit pending]
[numerical] The ambient formulas in random adapted frames reproduce $B$ to $5\cdot10^{-14}$, and the spectrum of $S$ is frame-independent to
$2\cdot10^{-15}$, for $m=2,3,5$ (`code_A/two_point.py`(a),(b)).

Since there are $m-1\ge1$ copies of $\tau$, at most one eigenvalue ($\sigma_-$) can be smaller than $\min(\sigma_+,\tau)$, so
$$\sigma_2(S)\ \ge\ \min(\sigma_+,\tau),\qquad \sigma_+\ \ge\ \tfrac12\operatorname{tr}S_2\ \ge\ \tfrac12\max\big((S_2)_{11},(S_2)_{22}\big).\tag{6.0}$$

**Lemma 6.2 (near diagonal).** For $n\ge3$ and $0<\rho\le\rho_*:=\sqrt{2/7}$: $\sigma_2(S)\ge\rho^2/6$.

*Proof.* We have $k'(\rho)=-\mathbb E[\Lambda\sin(\rho\Lambda)]$ and $k''(\rho)=-\mathbb E[\Lambda^2\cos(\rho\Lambda)]$, with $m_4\in[\frac73,3]$ ($n\ge3$) and $m_6\le15$.
- From $x-x^3/6\le\sin x\le x$ ($x\ge0$) and the symmetry of $\Lambda$: $\rho-\rho^3m_4/6\le-k'(\rho)\le\rho$. The left side is $\ge0$ for $\rho^2\le2/7$,
  so $k'^2\le\rho^2$.
- From $1-x^2/2\le\cos x\le1-x^2/2+x^4/24$: $1-a\le-k''(\rho)\le1-a+b$ with $a:=\rho^2m_4/2\le1$ and $b:=\rho^4m_6/24\le a$ (since $\rho^2\le\frac{28}{15}\le12m_4/m_6$). So
  $k''^2\le(1-(a-b))^2\le1-2a+2b+a^2$.

Hence $(S_2)_{22}=1-k'^2-k''^2\ge\rho^2(m_4-1)-\rho^4\big(\frac{m_6}{12}+\frac{m_4^2}4\big)\ge\frac43\rho^2-\frac72\rho^4\ge\frac13\rho^2$ for $\rho^2\le\frac27$. By (6.0),
$\sigma_+\ge\rho^2/6$. For $\tau$: $\theta=\rho/\sqrt n\le0.31$, and $\cos\theta\le e^{-\theta^2/2}$ on $[0,\frac\pi2)$ (since $\frac d{d\theta}(\log\cos\theta+\frac{\theta^2}2)=\theta-\tan\theta\le0$). So
$\tilde q^2=\cos^{2n-2}\theta\le e^{-(n-1)\rho^2/n}\le e^{-2\rho^2/3}$, and with $1-e^{-x}\ge x/(1+x)$,
$\tau\ge\frac{2\rho^2/3}{1+4/21}=\frac{14}{25}\rho^2$. By (6.0), $\sigma_2\ge\rho^2/6$. $\square$ [proved — full proof below; audit pending]
[numerical] $\min\sigma_2/\rho^2$ on $(0,\rho_*]$ is $0.616$ at $n=3$, rising to $0.870$ as $n\to\infty$; the log-slope of $\sigma_2$ as $\rho\to0$ is $2$
(`code_A/two_point.py`(c),(e)).

**Lemma 6.3 (middle and far range).** For $n\ge3$ and $\rho_*\le\rho\le\pi\sqrt n/2$:
$$\sigma_2(S)\ \ge\ c_*:=\tfrac12\big(1-(1+x_*)e^{-x_*}\big)>0,\qquad x_*:=\frac{16}{21\pi^2}\qquad(c_*\approx1.4\cdot10^{-3}).$$

*Proof.* Put $u:=\sin^2\theta\in(0,1]$ and $x:=(n-1)u$. Then
$$k^2+k'^2=\cos^{2n-2}\theta\,(\cos^2\theta+n\sin^2\theta)=(1-u)^{n-1}(1+(n-1)u)\le(1+x)e^{-x},\qquad \tau=1-(1-u)^{n-1}\ge1-e^{-x}.$$
By Jordan's inequality $\sin\theta\ge2\theta/\pi$ on $[0,\frac\pi2]$, $x\ge\frac{4(n-1)}{\pi^2n}\rho^2\ge\frac{8}{3\pi^2}\rho_*^2=x_*$. Both $x\mapsto1-(1+x)e^{-x}$ and
$x\mapsto1-e^{-x}$ are increasing, and $\frac12(1-(1+x)e^{-x})\le1-e^{-x}$. With (6.0), using $(S_2)_{11}=1-k^2-k'^2$:
$\sigma_2\ge\min\big(\frac12(1-(1+x_*)e^{-x_*}),\,1-e^{-x_*}\big)=c_*$. $\square$ [proved — full proof below; audit pending]
[numerical] The true minimum of $\sigma_2$ on this range is $0.176$ ($n=3$) to $0.2485$ ($n\to\infty$) (`code_A/two_point.py`(c)).

**Lemma 6.4 (qualitative non-degeneracy, used in Lemma 3.4′).** Let $n\ge3$.
- (a) $\sigma_2(S(\rho))>0$ for every $\rho\in(0,\pi\sqrt n)$.
- (b) $s_n$ is real-analytic on $(0,\pi\sqrt n)$ and $s_n(\pi\sqrt n/2)=1$. Hence the zero set $Z_n$ of $s_n$ in $(0,\pi\sqrt n)$ is discrete there, so it is countable
  and closed in $(0,\pi\sqrt n)$.

*Proof.* (a) Lemma 6.2 on $(0,\rho_*]$, Lemma 6.3 on $[\rho_*,\pi\sqrt n/2]$, and Lemma 6.1(c) on $[\pi\sqrt n/2,\pi\sqrt n)$. (b) $k,k',k'',\tilde q$ are
polynomials in $\cos\theta,\sin\theta$. At $\theta=\frac\pi2$: $k=k'=\tilde q=0$, and $k''=(n-1)\cos^{n-2}\frac\pi2-0=0$ because $n\ge3$. So $B=0$,
$S=I$ and $s_n=1$. A real-analytic function on an interval that is not identically zero has isolated zeros. $\square$ [proved — full proof below; audit pending]

(At $p\perp q$ the $2(m+1)$ values and gradients are uncorrelated. [numerical] $|B(\pi\sqrt n/2)|\le10^{-16}$; `code_A/two_point.py`(c).)

---

## 7. Proof of Theorem 1

*Case $n\le2$.* By F4, $N\le M_{2,m}=2\cdot3^m$ a.s., so $\operatorname{Var}N\le4\cdot9^m$. (For $n=1$, $N=1$.)

*Case $n\ge3$.* By Theorem B, $|J|\le2$, Prop. 5.2, Lemma 5.3′ and Tonelli,
$$\operatorname{Var}N=\int_0^1\Phi'\le4\int_0^1\!\!\iint_{\Delta_{reg}^2}|K|\gamma_t=\int_0^1\!\!\iint_{\mathbf M^2}|K|\,p_t\le(2\pi)^{-(m+1)}c^H_m\iint_{\mathbf M^2}|K(p,q)|\,\mathcal J(p,q)\,dV(p)\,dV(q),$$
where $\mathcal J(p,q):=\int_0^1(\det\Sigma_t(p,q))^{-1/2}dt$. For $q\ne\pm p$ put $\rho':=\min(\rho,\pi\sqrt n-\rho)$. Lemma 5.4′ together with
Lemmas 6.2, 6.3 and 6.1(c) gives
$$\mathcal J\le C^{(1)}_m\max\big(6^{\frac{m-1}2}\rho'^{\,1-m},\ c_*^{-\frac{m-1}2}\big)\le C^{(2)}_m\big(1+\rho'^{\,1-m}\big).$$
The sets $\{q=\pm p\}$ are null. Polar coordinates about $p$ ($dV(q)=(\sqrt n\sin(\rho/\sqrt n))^{m-1}d\rho\,d\omega$), rotation invariance (F5) and
the symmetry $\rho\mapsto\pi\sqrt n-\rho$ of $|\cos(\rho/\sqrt n)|^n$, of $\rho'$ and of $\sin(\rho/\sqrt n)$ give
$$\iint|K|\,\mathcal J\le2\,|\mathbb S^m|\,|\mathbb S^{m-1}|\,C^{(2)}_m\,n^{m/2}\int_0^{\pi\sqrt n/2}\cos^n\!\Big(\frac\rho{\sqrt n}\Big)\big(1+\rho^{1-m}\big)\Big(\sqrt n\sin\frac\rho{\sqrt n}\Big)^{m-1}d\rho .$$
On $[0,\frac\pi2]$, $\cos^n\theta\le e^{-n\theta^2/2}=e^{-\rho^2/2}$ and $\sqrt n\sin(\rho/\sqrt n)\le\rho$, so the integral is at most
$\int_0^\infty e^{-\rho^2/2}(\rho^{m-1}+1)\,d\rho=2^{\frac m2-1}\Gamma(\frac m2)+\sqrt{\pi/2}$. Therefore
$$\operatorname{Var}N(f_n)\le C'_m\,n^{m/2}\quad(n\ge3),\qquad C'_m:=(2\pi)^{-(m+1)}c^H_m\cdot2|\mathbb S^m||\mathbb S^{m-1}|\,C^{(2)}_m\big(2^{\frac m2-1}\Gamma(\tfrac m2)+\sqrt{\pi/2}\big).$$
Take $C_m:=\max(C'_m,4\cdot9^m)$. Every constant is explicit. $\square$ [proved — full proof below; audit pending]

[numerical] $V_n:=n^{-m/2}\iint|K|\mathcal J$ equals $307,\,303,\,307,\,308$ for $n=3,10,100,1000$ and $308.2$ in the Bargmann–Fock limit ($m=2$);
for $m=3$ it is $963,\,996,\,1068,\,1078$ and $1079$ (`code_A/time_integral.py`(3)). So the $n^{m/2}$ scaling of the bound is exact. Its constant
($\approx(2\pi)^{-3}\cdot108\cdot308\approx134$ for $m=2$) exceeds the Monte Carlo value $\operatorname{Var}N/n\approx0.38$ by a large factor, as expected from
$|J|\le2$, the crude Lemma 5.3′, and the absolute values. No constant is optimized (owner directive).

---

## 8. Remarks

**8.1 Nodal domains (Corollary 2).** For $\xi\notin\Delta$, $Z=Z(f_\xi)$ is a closed smooth hypersurface of $\mathbf M\cong\mathbb S^m$. Each component is a closed connected
$(m-1)$-manifold, two-sided (a closed hypersurface of a simply connected manifold is separating, hence two-sided), so $H^{m-1}(Z)\cong\mathbb Z^{N}$. Alexander
duality [Hat, Thm 3.44] gives $\tilde H_0(\mathbb S^m\setminus Z)\cong\tilde H^{m-1}(Z)=H^{m-1}(Z)$ for $m\ge2$, so the number of components of
$\mathbb S^m\setminus Z$ is $N+1$. Hence Corollary 2 follows from Theorem 1. [proved — full proof below; audit pending]

**8.2 Relation to the literature.**
- For stationary Gaussian fields on $\mathbb R^d$, Beliaev–McAuley–Muirhead [BMM25, variance upper bound] prove
  $\operatorname{Var}N(\Lambda_R)\le cR^d\int_{\Lambda_{2R}}\tilde K$ with $\tilde K(x)=\sup_{|y-x|\le1}|K(y)|$ (under their standing smoothness and
  non-degeneracy assumptions). That is $O(R^d)$ whenever $\tilde K$ is integrable, for instance for the Bargmann–Fock field. Their proof goes through the covariance formula for topological events of [BMR20]. Theorem 1 is the corresponding bound for the
  Kostlan ensemble on $\mathbb S^m$, the compact-manifold model whose local limit is the Bargmann–Fock field. It is best described as a
  spherical adaptation of BMM's method, carried out with N096's finite-dimensional BV/heat-flow identity (Theorem B) in place of the covariance formula.
- [BMR20, §on the Kostlan ensemble] prove strong mixing for the Kostlan ensemble on an open hemisphere ($\alpha\le c_1e^{-c_2n}$) and a lower concentration
  inequality $\mathbb P[N_n(B)/(n^{d/2}\operatorname{Vol}B)\le c_N-\varepsilon]\le c_1e^{-c_2n^{d/(d+2)}}$; they note that $f_n$ is degenerate at antipodal points. A one-sided
  tail bound does not control the variance.
- [AGLS25] give cumulant asymptotics and CLTs for zeros (nodal volume) and critical points of Gaussian fields; for Kostlan polynomials they treat the
  nodal volume (moments and CLT, their Thms 1.15–1.16). These are local functionals; the component count is not.

**8.3 Antipodal degeneracy.** This is exactly as in N096. The zero set is symmetric, level-0 critical points come in pairs $\pm p$
(F3), the Kac–Rice double counting gives the factor $\frac14$ (Prop. 5.2), and every two-point bound is symmetric under $\rho\mapsto\pi\sqrt n-\rho$
(Lemma 6.1(c)). No passage to $\mathbb R\mathbf P^m$ is needed.

**8.4 What the proof uses.** Only: rotation invariance; $A=I$ (any fixed $A>0$ would do); uniform bounds on Hessian variances; a priori finiteness of $N$;
$\sigma_2(S(\rho))\gtrsim\min(\rho,\pi L-\rho,1)^2$; and $\int_0^{\pi L/2}|k_L(\rho)|(1+\rho^{1-m})\rho^{m-1}d\rho=O(1)$. Any isotropic ensemble on
$\mathbb S^m(L)$ with these properties (and a non-degeneracy input for Lemma 3.4′) satisfies $\operatorname{Var}N\lesssim L^m$. [remark — not needed; not
checked for any other ensemble]

---

## 9. Numerics [numerical — evidence only; no step of the proof depends on it]

All scripts are in `code_A/`, with outputs saved next to them (`*_output.txt`, `mc_run.log`). Python with numpy/scipy/mpmath.

1. `two_point.py` → `two_point_output.txt`:
   - (a) The ambient-formula covariance of $(U(p),U(q))$ in random adapted frames matches the block formulas of Lemma 6.1 ($\max$ error
     $5\cdot10^{-14}$), with $A=I$, for $m=2,3,5$, $n\in\{3,4,7,20,100\}$ and six distances.
   - (b) The spectrum of $S$ is invariant under random frame rotations ($2\cdot10^{-15}$).
   - (c) The bounds of Lemma 6.2 ($\min\sigma_2/\rho^2\ge0.616>\frac16$) and Lemma 6.3 ($\min\sigma_2\ge0.176>c_*$) hold, together with symmetry under
     $\rho\mapsto\pi\sqrt n-\rho$ and $B(\pi\sqrt n/2)=0$, for $m=2,3,5$ and $n\in\{3,\dots,10^5\}$ (12 values).
   - (d) An explicit monomial-basis computation for $m=2$, $n\in\{3,5,9,14\}$ confirms (C0)–(C2), $\operatorname{Var}H(u,u)=3-\frac2n$,
     $\operatorname{Var}H(u,w)=1-\frac1n$ and $\operatorname{Cov}(H(u,u),f)=-1$.
   - (e) At 60 digits, as $\rho\to0$: $\sigma_2\sim\rho^2$ and $\det S\sim\rho^{2m+6}$ ($m=2,3,4$).
2. `time_integral.py` → `time_integral_output.txt`:
   - (1) $\int_0^1(\det\Sigma_t)^{-1/2}dt\le0.21\times$ the bound of Lemma 5.4′, and $\rho^{m-1}\int_0^1(\det\Sigma_t)^{-1/2}dt$ tends to a finite limit
     ($m=2,3,4,6$; $n=3,10,1000$, Bargmann–Fock).
   - (2) The Minkowski-route quantity grows like $\rho^{-2(m-1)/(m+1)}$ (Remark 5.5).
   - (3) $V_n$ is bounded and converges to its Bargmann–Fock value (§7).
3. `mc_kostlan_s2.py` → `mc_run.log`: Monte Carlo for Kostlan on $\mathbb S^2$. Sampling uses the exact Legendre expansion
   $t^n=\sum_lw_lP_l(t)$, dropping degrees with $w_l<10^{-15}$ (dropped weight $\le2.2\cdot10^{-15}$, kernel error $\le5.1\cdot10^{-13}$, as printed in `mc_run.log`). Components are counted on a
   latitude-longitude grid of spacing $\frac1{10}$ in the rescaled metric. A resolution check at $n=64$ with spacings $\frac16,\frac1{10},\frac1{16}$ agrees within
   error. With $4000$ samples per $n$:

   | $n$ | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
   |---|---|---|---|---|---|---|---|
   | $\mathbb EN$ | 5.34 | 9.02 | 16.06 | 30.26 | 58.10 | 113.3 | 224.9 |
   | $\operatorname{Var}N/n$ | 0.351(8) | 0.376(8) | 0.363(8) | 0.398(9) | 0.380(9) | 0.393(9) | 0.382(9) |

   $\mathbb EN/(4\pi n)$ decreases from $0.027$ to $0.0175$. $\operatorname{Var}N/n$ is flat at about $0.38$, consistent with Theorem 1 and with the
   conjecture $\operatorname{Var}N\asymp n$. This is evidence only; it proves nothing about lower bounds.

---

## 10. The $m=2$ lower bound (stretch item): status [open]

**Is the Kostlan ensemble on $\mathbb S^2$ "regular" in the sense of [NS20]?** No. [NS20, §2] calls an isotropic ensemble $(f_L)$ on $\mathbb S^2(L)$
*regular* if (1) $K_L\in C^{3+\nu,3+\nu}$ uniformly in $L$, and (2) $|k_L(d)|\lesssim(1+d)^{-\gamma}$ for $0\le d\le\pi L$, uniformly in $L$. For Kostlan,
$L=\sqrt n$ and $k_L(d)=\cos^n(d/\sqrt n)$. Condition (1) holds, but (2) fails at the antipode: $|k_L(\pi L)|=1$. This is exactly the obstruction that
[NS20] point out for spherical harmonics ($f(-x)=\pm f(x)$): "our theorem cannot be applied to this ensemble directly". So the theorem of [NS20] does not
give $\operatorname{Var}N(f_n)\ge n^{\sigma/2}$ for Kostlan.

**Does the [NS20] modification for spherical harmonics transfer?** Not as written. [NS20, last section] outlines the modifications (working on
$\mathbb R\mathbf P^2$: symmetric pairs of critical points, symmetric graph, avoiding cycles through antipodal vertices, Lemma "SphTopology"), but only
for spherical harmonics. It uses a simplification specific to them: "blinking circles" cannot occur, because by Faber–Krahn every nodal domain of a
spherical harmonic on $\mathbb S^2(n)$ has area bounded below. This fails for Kostlan: small ovals around level-0 extrema occur with positive
probability (case ($\alpha$) of Lemma 3.5′). A proof for Kostlan would have to combine the regular-case treatment of blinking circles with the
antipodal modifications. That is plausible but has not been checked, and we claim nothing.

**What the present framework does not give.** Unlike N096, the second Wiener chaos of $N$ need not vanish, since $\varrho$ is reducible (F5). One has
$\Pi_2N=\frac12\sum_jc_j(|P_jX|^2-\dim_j)$ over the harmonic pieces $\mathcal P_n=\bigoplus_j|x|^{2j}\mathcal H_{n-2j}$, with $\sum_jc_j\dim_j=0$. A
heuristic count suggests $\|\Pi_2N\|^2$ could already be of order $n^{m/2}$ if $\mathbb EN$ depends non-trivially on the spectral profile. Proving
$c_j\ne0$ is a non-universality statement of Kurlberg–Wigman type and is not attempted. [sketch — not proved]

[numerical] $\operatorname{Var}N/n\approx0.38$ for $16\le n\le1024$ (§9) supports $\operatorname{Var}N\asymp n$ on $\mathbb S^2$.

---

## 11. Novelty check (done first, about 30 minutes, 2026-12-20) — verdict: NEW AS FAR AS WE CAN TELL

The bound $\operatorname{Var}N(f_n)=O(n^{m/2})$ (or any $O(n^{a})$ with $a<2m$) for the component count of Kostlan zero sets was not found.
- *arXiv API* (full-text fields; sorted by date; through Dec 2026): Kostlan (46 hits overall; all 2024–26 hits read), Kostlan AND variance, Kostlan AND
  components, Kostlan AND Betti, Kostlan AND "central limit", "number of nodal components", "random real algebraic" (AND variance), "excursion set
  components", "Bargmann-Fock" AND (variance | components | sphere), "nodal domains" AND variance, Betti AND variance AND Gaussian; author queries
  (math.PR) for McAuley, Muirhead, Beliaev, Letendre, Ancona, Stecconi, Gayet, Welschinger, Gass, Lerario, Wigman, Vanneuville, Rivera, Sodin.
- *Citing works (OpenAlex `cites:`):*

  | Work | OpenAlex id | citing works |
  |---|---|---|
  | [BMR20] | W2900881716 | 23 |
  | [BMM25] | W4407379190 | 5 |
  | [BMM24] | W4395111901 | 18 |
  | [McA26] | W7119506317 | 2 |
  | [NS20] | W3034997319 | 14 |
  | [GW16] | W1944813039 | 64 |
  | [NS16] | W2964120864 | 165 (all 2025–26 entries read) |

- *Web searches*: two general searches on the variance of Kostlan component counts.
- *What exists instead:*
  - expectations of Betti numbers ([GW14], [GW16], [FLL15], Wigman arXiv:1903.00538), and expected numbers of long components and deep nests of
    Kostlan plane curves (Kişisel–Bayraktar arXiv:2604.18350, abstract re-read 2026-12-20: expectations and one probability lower bound only);
  - variance and CLT for the nodal *volume* and zero counts (Letendre [Let19]; Letendre–Puchol [LP19]; Ancona–Letendre arXiv:1911.12182; Armentano–Azaïs–Dalmao–León
    arXiv:1801.06331, 1808.02967; Dalmao arXiv:1504.05355; [AGLS25]; Stecconi–Todino arXiv:2607.09946);
  - mixing and one-sided concentration for Kostlan component counts ([BMR20]);
  - giant-component volume concentration (Muirhead–Wigman arXiv:2406.09659);
  - Euclidean component-count variance and CLTs ([BMM24], [BMM25], [McA26], Cheng–Liu–Shao–Xu arXiv:2610.37240);
  - suprema and critical points of the Kostlan field (Azaïs–Dalmao–De Castro arXiv:2606.17665, 2611.09459).
- *Explicit confirmations of openness:* [McA26] lists manifolds as a "further extension" ("may offer a route to establishing limit theorems for
  ensembles of Gaussian fields on manifolds with suitable stationary local limits"). The problem file notes that searches of 2026-12-06
  found nothing for Kostlan on $\mathbb S^m$.
- *Expected objection:* the result is the "expected outcome of a known method" (BMM in the Euclidean setting). Our answer: it is new as a
  theorem; it needs a manifold version of the method (Theorem B, transplanted from N096), a jump lemma in every dimension, a new time-integral
  bound (the N096 route fails for $m\ge3$), and explicit two-point non-degeneracy for Kostlan.

---

## 12. Where an auditor should attack

1. **Lemma 3.5′(b), the jump bound in dimension $m$.** Check:
   - the Morse-model topology (M1)–(M3) and the case analysis ($\alpha$)–($\delta$), especially ($\gamma$) for $m\ge3$ and the claim that the index is
     the same at $\pm p_0$ ($g$ even);
   - the gluing lemma 3.5′.G;
   - the use of Ehresmann with boundary (Lemma 3.5′.E), including the claim that the trivialization carries each boundary component to its model continuation
     (Labelling step).
2. **Lemma 3.4′.** It replaces full non-degeneracy by "rank $\ge2m+1$ everywhere and $s_n\not\equiv0$". Check:
   - constant rank $2m+1$ on each $\Sigma_{\rho_0}$, $\rho_0\in Z_n$;
   - that $\Sigma_{\rho_0}$ is a smooth $(2m-1)$-manifold;
   - countability of $Z_n$;
   - the $\sigma$-finite $H^{D-2}$ image argument.
3. **Lemma 5.4′.** It is elementary but load-bearing: check $\det\Sigma_t=\prod_i(1-t^2+t^2\sigma_i)$ (which needs $A=I$) and the change of variables
   $\varepsilon=\sqrt{1-t^2}$.
4. **Lemma 6.1.** Check:
   - the signs in $B$ and in the off-diagonal entry of $S_2$;
   - the block decoupling of $e_2,\dots,e_m$;
   - that the frame choice at $q$ is irrelevant for the spectrum.
5. **Lemmas 6.2–6.3.** Check the Taylor-remainder inequalities and their uniformity in $n\ge3$ ($m_4\in[\frac73,3]$, $m_6\le15$); Jordan's inequality; and that
   (6.0) needs $m\ge2$ (at least one copy of $\tau$).
6. **Lemma 5.3′ and Prop. 5.2.** Check:
   - domination of conditional by unconditional variances;
   - the constant $\frac14$, which uses $\sqrt{\det TT^*}=\det A=1$ and the $\pm p$ double counting;
   - that (★) has Jacobian $|\det H|$ with no extra factor.
7. **The transplanted §4 and Lemma 3.6.** Confirm that nothing there used $m=2$, and that the Milnor bound (any finite bound) is all that replaces Courant.
8. **§7.** Check the polar-coordinate formula on $\mathbb S^m(\sqrt n)$ and the use of $\cos^n\theta\le e^{-n\theta^2/2}$ only on $[0,\frac\pi2]$ (after the
   antipodal symmetrization).

---

## 13. References

- [AGLS25] M. Ancona, L. Gass, T. Letendre, M. Stecconi, *Zeros and critical points of Gaussian fields: cumulants asymptotics and limit theorems*,
  arXiv:2501.10226 (v2, Dec. 2025).
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  Ann. Probab. 52 (2024), no. 3, 882–922, DOI 10.1214/23-AOP1672; arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745, DOI 10.1214/23-AIHP1430; arXiv:2303.07823.
- [BMR20] D. Beliaev, S. Muirhead, A. Rivera, *A covariance formula for topological events of smooth Gaussian fields*, Ann. Probab. 48 (2020);
  arXiv:1811.08169.
- [Fed] H. Federer, *Geometric Measure Theory*, Springer 1969: 3.2.3, 3.2.22, 3.2.46.
- [FLL15] Y. V. Fyodorov, A. Lerario, E. Lundberg, *On the number of connected components of random algebraic hypersurfaces*, J. Geom. Phys. 95
  (2015); arXiv:1404.5349.
- [GW14] D. Gayet, J.-Y. Welschinger, *Lower estimates for the expected Betti numbers of random real hypersurfaces*, J. London Math. Soc. 90 (2014).
- [GW16] D. Gayet, J.-Y. Welschinger, *Betti numbers of random real hypersurfaces and determinants of random symmetric matrices*, J. Eur. Math. Soc.
  18 (2016).
- [Hat] A. Hatcher, *Algebraic Topology*, Cambridge 2002, Thm 3.44 (Alexander duality).
- [Jan] S. Janson, *Gaussian Hilbert Spaces*, Cambridge 1997, Ch. 4 (Mehler's formula).
- [Kos93] E. Kostlan, *On the distribution of roots of random polynomials*, in: From Topology to Computation (Smale Festschrift), Springer 1993.
- [Let19] T. Letendre, *Variance of the volume of random real algebraic submanifolds*, Trans. Amer. Math. Soc. 371 (2019); arXiv:1608.05658.
- [LP19] T. Letendre, M. Puchol, *Variance of the volume of random real algebraic submanifolds II*, Indiana Univ. Math. J. 68 (2019); arXiv:1707.09771.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 (2026).
- [Mil63] J. Milnor, *Morse Theory*, Ann. of Math. Studies 51, Princeton 1963, Lemma 2.2.
- [Mil64] J. Milnor, *On the Betti numbers of real varieties*, Proc. Amer. Math. Soc. 15 (1964), 275–280, Thm 2.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian
  random functions*, J. Math. Phys. Anal. Geom. 12 (2016), no. 3, 205–278; arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020), 123302; arXiv:2006.07730.
- N096: `targets/nodal-variance/constructor_A.md` and `targets/nodal-variance/AUDIT.md` (this repository).

---

## 14. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- Sun Dec 20 11:10 PM PST 2026 — full document saved: claims ledger, complete proof of Theorem 1, Corollary 2 and Theorem B, novelty check,
  numerics (`code_A/`), audit attack points.
- Sun Dec 20 11:15 PM PST 2026 — constructor self-review pass. Every step re-derived; no mathematical change. Edits: wording of the Labelling step in
  Lemma 3.5′ (components of $\partial\mathcal Z$ via the model trivialization); the trivial prior bound $n^{2m}$ in §1 now attributed correctly; the
  [BMM25] and [AGLS25] descriptions in §8.2 made precise; the Kişisel–Bayraktar entry in §11 re-checked against its abstract (expectations only);
  journal data for [BMM24], [BMM25] completed from the problem files; the Monte Carlo kernel-error figure in §9 corrected to the logged $5.1\cdot10^{-13}$.
