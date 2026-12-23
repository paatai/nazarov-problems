Curated by Paata Ivanisvili

# Blind reconstruction A — target `bandlimited-variance-upper` (problem N094)

Level: **1** (hypotheses and claimed conclusions only; brief `blind_statements_A.md`).

## Verdicts

| Claim | Verdict | Main route |
|---|---|---|
| P1 | **VALID** | Theorem R (§1): the heat-flow / pivotal-identity bound on a closed manifold, with no a-priori bound on $N$ (the truncation $\min(N,n)$ replaces the Milnor bound) and with the pointwise normalized field $f/\sqrt{K(x,x)}$. Its hypotheses and the time integral come from verified band-limited inputs (local limits, (H1)–(H4), $\mathbb EN^2<\infty$) plus two new lemmas (§2): near-diagonal non-degeneracy (Lemma N) and $\tilde\sigma_2\ge c\min(1,Td)^2$ (Lemma B). |
| P2 | **VALID** | Cauchy–Schwarz, the reproducing identity $\int K_T(x,y)^2dy=K_T(x,x)$ and $K_T(x,x)\ge cT^m$ (§3). |
| P3 | **VALID** | P1 plus $L^1$ bounds for differences of ball Dirichlet kernels (§4). On the torus: Yudin's union-of-cubes comparison with the ball Fourier transform. On $\mathbb S^m$: the partial sum of zonal harmonics is $c_nP_n^{(m/2,(m-2)/2)}$ (proved by orthogonality), then Szegő's Theorem 7.32.2. |
| P4 | **VALID** | Near the diagonal (Lemma N): divided differences reduce to a limit-field vector $(F,\nabla F,\partial_e\nabla F,\partial_e^3F)(0)$, non-degenerate by polynomial independence on the interior of the annulus. Elsewhere: the verified (H4) (§2.3). |
| P5 | **VALID** | $\tilde K_T\ge\frac12$ when $d(x,y)\le r_*/T$, by the local limit (§5). |
| P6 | (a) **no counter-source found** (claim stands as far as the searches go); (b) **yes, in print**: Beliaev–McAuley–Muirhead, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025) 713–745 (arXiv 2303.07823), Theorem 4 with Remark 3 and Corollary 1 | §6 |

Nothing found contradicts any of P1–P5. Caveats for P6 are in §6: the only power savings in print concern monochromatic ensembles ($\alpha=1$; spherical harmonics on $\mathbb S^2$ via Nazarov–Sodin 2009), which are outside the band-limited class $0\le\alpha<1$.

**Reading record.** Read: the brief; `targets/ROLES.md`; `problems/N094-…/problem.tex`; the verified files
`targets/bandlimited-variance/constructor_A.md` (md5 54d47c94…, §§1–4, 6, 7) and its `AUDIT.md`;
`targets/trig-variance/constructor_A.md` (md5 faf2ef8b…, §§5–10) and its `AUDIT.md`;
`targets/kostlan-variance/constructor_A.md` (md5 6030a210…, Lemmas 3.5′, 3.5′.E, 3.5′.G, 3.6, §4, Lemmas 5.1–5.4′);
`targets/nodal-variance/constructor_A.md` (md5 ced9c2a9…, Lemma 3.6 and §4); and the Szegő/searches part of
`targets/bandlimited-variance/blind_reconstruction_A.md`. I opened no other file in `targets/bandlimited-variance-upper/`, no
in-flight folder, no `*_PASS_CANDIDATES.md`, `STATE.md` or `PROGRESS.md`. I used no git command. Third-party sources are in `/tmp/blindA`.

**Conventions.** $(M,g)$ closed connected, $m\ge2$, $V\in C^\infty$, $(\varphi_j)$ a real orthonormal eigenbasis of $P=-\Delta_g+V$ with
eigenvalues $\mu_j$, $0\le\alpha<1$, $f_T=\sum_{j\in\Lambda_T}\xi_j\varphi_j$ with $\Lambda_T=\{j:\alpha^2T^2\le\mu_j\le T^2\}$. For $\alpha=0$ both
conventions are covered: negative eigenvalues in the band or not (§2.7). $K_T(x,y)=\sum_{\Lambda_T}\varphi_j(x)\varphi_j(y)$ does not depend on the
choice of basis, and neither do $N$, $\Omega$, $\tilde K_T$. "$C,c,T_0$" depend on $(M,g,V,\alpha)$ and may change from line to line. They are
not effective (compactness), and no constants are chased.

---

## 1. Theorem R: an upper bound for one Gaussian field on a closed manifold

### 1.1 Setting

$(M,g)$ is a closed connected Riemannian $m$-manifold, $m\ge2$, with volume $dV$ and distance $d$. Let $Y=(Y_1,\dots,Y_D)\in C^\infty(M,\mathbb R^D)$
with $Y(p)\ne0$ for all $p$. Let $X\sim N(0,I_D)$, $f_\xi:=\langle\xi,Y\rangle$ for $\xi\in\mathbb R^D$, and $f:=f_X$.
Put $\hat Y:=Y/|Y|$ and $\hat f_\xi:=\langle\xi,\hat Y\rangle=f_\xi/|Y|$, so $Z(\hat f_\xi)=Z(f_\xi)$. Put
$$K(p,q):=\langle Y(p),Y(q)\rangle=\mathbb E f(p)f(q),\qquad \tilde K(p,q):=\langle\hat Y(p),\hat Y(q)\rangle=\frac{K(p,q)}{\sqrt{K(p,p)K(q,q)}} .$$
For $p\in M$ and an orthonormal basis $e=(e_1,\dots,e_m)$ of $T_pM$, let $\hat M(p)$ be the $(m+1)\times D$ matrix with rows
$\hat Y(p),\partial_{e_1}\hat Y(p),\dots,\partial_{e_m}\hat Y(p)$. Then $\hat U_\xi(p):=\hat M(p)\xi=(\hat f_\xi(p),e_1\hat f_\xi(p),\dots,e_m\hat f_\xi(p))$ and
$\hat A(p):=\hat M(p)\hat M(p)^T=\operatorname{Cov}\hat U_X(p)$. Since $|\hat Y|\equiv1$ we have $\langle\hat Y,\partial_{e_i}\hat Y\rangle=0$, so $\hat A=\operatorname{diag}(1,\hat A_\nabla)$.
Write $L_p:=\ker\hat M(p)$, let $\hat H_\xi(p):=(\nabla^2\hat f_\xi(p)(e_i,e_j))_{ij}$ be the covariant Hessian, and put
$\hat h(p):=\max_{|u|=|v|=1}\mathbb E[\nabla^2\hat f_X(p)(u,v)^2]$.
For $p,q\in M$ put $\hat B:=\hat M(p)\hat M(q)^T=\operatorname{Cov}(\hat U_X(p),\hat U_X(q))$, $\tilde B:=\hat A(p)^{-1/2}\hat B\hat A(q)^{-1/2}$ and
$\tilde S(p,q):=I_{m+1}-\tilde B^T\tilde B=\hat A(q)^{-1/2}\operatorname{Cov}(\hat U(q)\mid\hat U(p))\hat A(q)^{-1/2}$. Its eigenvalues are
$0\le\tilde\sigma_1\le\dots\le\tilde\sigma_{m+1}\le1$. The numbers $1-\tilde\sigma_i$ are the squared canonical correlations between $\hat U(p)$
and $\hat U(q)$. So the $\tilde\sigma_i$ depend only on the two linear spans (in $L^2(\mathbb P)$) of the coordinates of these vectors. They do not
change if $\hat U(p),\hat U(q)$ are replaced by invertible linear images, such as $(f,\nabla f)(p),(f,\nabla f)(q)$ or their chart versions. Also
$$\det\operatorname{Cov}(\hat U(p),\hat U(q))=\det\hat A(p)\det\hat A(q)\prod_i\tilde\sigma_i .\tag{1.0}$$

**Hypotheses.**
- **(R1)** $\hat A(p)$ is invertible for every $p\in M$.
- **(R2)** For $p\ne q$ the $2m+2$ rows of $\hat M(p)$ and $\hat M(q)$ are linearly independent. Equivalently, since the row space of $\hat M(p)$ is
  that of $(Y,\partial_{e_i}Y)(p)$, the Gaussian vector $((f,\nabla f)(p),(f,\nabla f)(q))$ is non-degenerate.
- **(R3)** $\mathbb EN(f)^2<\infty$. Here $N(\xi)$ is the number of connected components of $Z(f_\xi)$ for $\xi\notin\Delta$ (Step 1), and
  $N:=0$ on the Lebesgue-null set $\Delta$.

**Theorem R.** Under (R1)–(R3),
$$\operatorname{Var}N(f)\le c_m\iint_{M\times M}|\tilde K(p,q)|\,\frac{\hat h(p)^{m/2}\hat h(q)^{m/2}}{(\det\hat A(p)\det\hat A(q))^{1/2}}\,\mathcal J(p,q)\,dV(p)\,dV(q),
\qquad \mathcal J(p,q):=\int_0^1\prod_{i=1}^{m+1}\big(1-t^2+t^2\tilde\sigma_i(p,q)\big)^{-1/2}dt,$$
with $c_m:=(2\pi)^{-(m+1)}(m!)^2(2m-1)!!$. Moreover $\mathcal J(p,q)\le C'_m\,\tilde\sigma_2(p,q)^{-(m-1)/2}$ whenever $\tilde\sigma_2(p,q)>0$, with
$C'_m:=2^{m/2}+2^{(m-2)/2}\int_0^\infty v^{-1/2}(1+v)^{-m/2}dv<\infty$.

### 1.2 Imported statements (verified targets), with exact hypotheses

- **[G] Gaussian disintegration** (N096 Lemma 5.1 = Kostlan Lemma 5.1 = trig-variance Lemma 7.1). *Let $W\sim N(0,\Gamma)$ on $\mathbb R^a$ with
  $\Gamma>0$ and density $\gamma_W$, let $T:\mathbb R^a\to\mathbb R^b$ be linear and onto, and let $\varphi\ge0$ be Borel. Then
  $\int_{\ker T}\varphi\gamma_W\,dH^{a-b}=\sqrt{\det TT^*}\,p_{TW}(0)\,\mathbb E[\varphi(W)\mid TW=0]$.* This is a statement about Gaussian vectors only.
- **[J] One-ball jump lemma** (trig-variance Lemma 6.5, transplanted from Kostlan Lemma 3.5′ with its sublemmas 3.5′.E, Ehresmann with
  boundary, and 3.5′.G, gluing). *Hypotheses used:* $\mathbf M$ is a closed manifold; $\partial_\xi f_\xi(x)=Y(x)\ne0$; at $\xi_0\in\Delta_{reg}$ the
  unique level-0 critical point $p_0$ is non-degenerate; and the perturbation $f_{\xi_0}+\kappa k_0$ has $k_0(p_0)>0$. *Conclusion:* $N$ is
  locally constant off $\Delta$, and on the two sides of a box at $\xi_0$ the values $N_\pm$ satisfy $|N_+-N_-|\le1$. The proof is local: a Morse
  chart for $g=f_{\xi_0}/k_0$, the model facts (M1)–(M3) about $Q=-|y'|^2+|y''|^2$, Ehresmann with boundary outside the ball, the gluing lemma
  and the case analysis (α)–(δ). It uses no flatness, no stationarity and no algebraicity.
- **[BV] BV structure and pivotal identity** (trig-variance Lemma 6.6 and Theorem 6.7 = Kostlan Lemma 3.6 and §4 = N096 Lemma 3.6 and §4). *For a
  function $\mathcal N:\mathbb R^D\to\mathbb Z$ such that (i) $\mathcal N$ is Borel and bounded; (ii) $\mathcal N$ is locally constant off a closed Lebesgue-null
  cone $\Delta$; (iii) $\Delta=\Delta_{reg}\sqcup\Delta_{sing}$, where $\Delta_{reg}$ is a relatively open smooth hypersurface with unit normal
  $\mathbf v$, locally of the form $\{c=0\}$ in boxes $\mathcal U$ whose two sides $\mathcal U_\pm=\{\pm c>0\}\cap\mathcal U$ are connected, with $\mathcal N\equiv\mathcal N_\pm$
  there and jump $J=\mathcal N_+-\mathcal N_-$, $|J|\le1$; (iv) $H^{D-1}(\Delta_{sing})=0$ and $H^{D-1}(\Delta\cap B_R)\le C R^{D-1}$. Then
  $\mathcal N\in BV_{loc}$, $D\mathcal N=J\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$, and $\Phi(t):=\mathbb E[\mathcal N(X)\mathcal N(X^t)]$ with
  $X^t:=tX+\sqrt{1-t^2}\tilde X$ ($\tilde X$ an independent copy) satisfies $\Phi\in C[0,1]\cap C^1(0,1)$,
  $\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)\langle\mathbf v(\xi),\mathbf v(\eta)\rangle\gamma_t\,dH^{D-1}dH^{D-1}$ and
  $\operatorname{Var}\mathcal N=\int_0^1\Phi'$,* where $\gamma_t$ is the density of $(X,X^t)$. In the verified proofs the a-priori bound
  $|N|\le M_L$ (Milnor; fact F4 of trig-variance, algebraic) enters only through (i): in the removal of $\Delta_{sing}$ (error
  $\le\|\mathcal N\|_\infty\|\psi\|_\infty C_D\delta$) and in the continuity of $\Phi$. Everything else is Gauss–Green in boxes, the heat identity
  $\partial_t\gamma_t=\sum_i\partial_{\xi_i}\partial_{\eta_i}\gamma_t$, integration by parts, and Mehler's formula.
- **[F] Area formula** (Federer 3.2.3, 3.2.5). *For $F:\Omega\to\mathbb R^N$ locally Lipschitz on an open $\Omega\subset\mathbb R^n$, $n\le N$, and Borel
  $h\ge0$: $\int_\Omega h\,J_F\,dx=\int_{\mathbb R^N}\sum_{x\in F^{-1}(y)}h(x)\,dH^n(y)$, $J_F=\det(DF^TDF)^{1/2}$.*

**Not used** (specific to the torus or the sphere in the verified files): F1 ($A=\operatorname{diag}(1,\kappa_LI)$ from the hyperoctahedral
symmetry), F3 (stationarity), F4 (Milnor's bound $N\le M_L$; algebraicity), trig-variance Lemma 8.1 (full two-point rank via a torus
recurrence), Lemmas 8.2–8.6 (Riemann sums, summation by parts, compactness over finitely many small $L$), the antipodal symmetry and the
two-ball version of Kostlan Lemma 3.5′. They are replaced by (R1)–(R3), the truncation of Step 3 below, and §2.

### 1.3 Proof of Theorem R

**Step 1 (the discriminant).** Let $C_0(\xi):=\{p:\hat f_\xi(p)=0,\ \nabla\hat f_\xi(p)=0\}=\{p:\xi\in L_p\}$. This is the set of singular zeros
of $f_\xi$, since at a zero $\nabla\hat f_\xi=\nabla f_\xi/|Y|$. Let $\Delta:=\{\xi:C_0(\xi)\ne\emptyset\}$ and
$\Delta_{reg}:=\{\xi\in\Delta:C_0(\xi)=\{p\},\ \det\hat H_\xi(p)\ne0\}$, $\Delta_{sing}:=\Delta\setminus\Delta_{reg}$.

(1a) $\Delta$ is a closed, Lebesgue-null cone. $\mathcal W:=\{(p,\xi):\hat M(p)\xi=0\}$ is closed and $\Delta$ is its projection along the compact
factor $M$. By (R1), $\hat M$ has constant rank $m+1$, so $\mathcal W$ is a smooth vector bundle of rank $D-m-1$ over $M$, a $(D-1)$-manifold. Its
smooth image $\Delta$ is Lebesgue-null. $\lambda\Delta=\Delta$ for $\lambda\ne0$.

(1b) Local structure at $\xi_0\in\Delta_{reg}$, $C_0(\xi_0)=\{p_0\}$. In a chart at $p_0$, apply the implicit function theorem to
$G(p,\xi):=$ chart gradient of $\hat f_\xi$ at $p$. At a critical point the chart Hessian is the covariant Hessian (the Christoffel terms
multiply $\nabla\hat f=0$), so $\partial_pG(p_0,\xi_0)$ is invertible. This gives a smooth $p(\xi)$ near $\xi_0$, the only critical point of
$\hat f_\xi$ near $p_0$, non-degenerate. Put $c(\xi):=\hat f_\xi(p(\xi))$. Then
$\nabla c(\xi)=\hat Y(p(\xi))+(D_\xi p)^T(\text{chart }\nabla\hat f_\xi)(p(\xi))=\hat Y(p(\xi))$, a **unit** vector. By compactness of $M$ there are no
other level-0 critical points for $\xi$ near $\xi_0$. Hence, verbatim as in trig-variance Lemma 6.1(b): $\Delta\cap\mathcal U=\{c=0\}\cap\mathcal U\subset\Delta_{reg}$;
$\Delta_{reg}$ is relatively open in $\Delta$ and is a smooth hypersurface with unit normal $\mathbf v(\xi)=\hat Y(p(\xi))$; $\Delta_{sing}$ is closed; and
there are boxes $\mathcal U=\Psi((-\varepsilon,\varepsilon)\times W)$ with $c(\Psi(\kappa,w))=\kappa$ and connected sides $\mathcal U_\pm$.

(1c) Area formula (proved in §1.4): for Borel $g:M\times\mathbb R^D\to[0,\infty]$,
$$\int_{\mathbb R^D}\sum_{p\in C_0(\xi)}g(p,\xi)\,dH^{D-1}(\xi)=\int_M\int_{L_p}g(p,\xi)\,\frac{|\det\hat H_\xi(p)|}{\det\hat A(p)^{1/2}}\,dH^{D-m-1}(\xi)\,dV(p).\tag{★}$$

(1d) Take $g=\mathbf 1_{B_R}(\xi)$. By compactness, $|\det\hat H_\xi(p)|\le C|\xi|^m$, and by (R1) and compactness $\det\hat A\ge c>0$. So
$H^{D-1}(\Delta\cap B_R)\le CR^{D-1}$. With $g=\mathbf 1\{\det\hat H_\xi(p)=0\}$, the set $\Delta_{deg}:=\{\xi:\exists p\in C_0(\xi),\det\hat H_\xi(p)=0\}$ is
$H^{D-1}$-null.

(1e) $H^{D-1}(\Delta_{sing})=0$. If $\xi\in\Delta\setminus\Delta_{deg}$ has exactly one level-0 critical point, then $\xi\in\Delta_{reg}$. So
$\Delta_{sing}\subset\Delta_{deg}\cup\pi_3(\mathcal W_2)$ with $\mathcal W_2:=\{(p,q,\xi):p\ne q,\ \hat M(p)\xi=0=\hat M(q)\xi\}$. By (R2) this is a smooth
vector bundle of rank $D-2m-2$ over the $2m$-manifold $\{p\ne q\}$, i.e. a $\sigma$-compact $(D-2)$-manifold. Its smooth image has $\sigma$-finite
$H^{D-2}$-measure, hence $H^{D-1}$-measure $0$ (as in trig-variance Lemma 6.4, with (R2) in place of its Lemma 8.1).

(1f) By [J], $N$ is finite and locally constant on $\mathbb R^D\setminus\Delta$: $0$ is a regular value of $\hat f_\xi$, so $Z$ is a compact
hypersurface. On the sides of each box of (1b), $N\equiv N_\pm$ with $|N_+-N_-|\le1$. In [J] take $\mathbf v_0:=\hat Y(p_0)$ and
$k_0:=\hat f_{\mathbf v_0}=\tilde K(p_0,\cdot)$. Then $k_0(p_0)=1$ and $c(\xi_0+\kappa\mathbf v_0)=\kappa+o(\kappa)$ because $\nabla c(\xi_0)=\mathbf v_0$ is a unit
vector. The "+" side is the one into which $\mathbf v$ points.

**Step 2 (time integral, own proof).** Let $0\le\sigma_1\le\dots\le\sigma_{m+1}\le1$ with $\sigma_2>0$. Each factor
$(1-t^2+t^2\sigma_i)^{-1/2}$ is decreasing in $\sigma_i$. On $[0,2^{-1/2}]$ every factor is $\le\sqrt2$, so that part of the integral is
$\le2^{(m+1)/2}2^{-1/2}=2^{m/2}$. On $[2^{-1/2},1]$ put $s=1-t^2\in[0,\frac12]$, with $dt=ds/(2t)$ and $2t\ge\sqrt2$. There the product is
$\le s^{-1/2}(s+\sigma_2/2)^{-m/2}$. Substituting $s=(\sigma_2/2)v$ gives
$$\int_{2^{-1/2}}^1\le2^{-1/2}\Big(\frac{\sigma_2}2\Big)^{-\frac{m-1}2}\int_0^\infty v^{-1/2}(1+v)^{-m/2}dv ,$$
finite for $m\ge2$. As $\sigma_2\le1$, $\mathcal J\le C'_m\sigma_2^{-(m-1)/2}$.

**Step 3 (truncation).** For $n\in\mathbb N$ let $N^{(n)}:=\min(N,n)$. It is Borel and bounded by $n$, locally constant off $\Delta$, and
$\equiv\min(N_\pm,n)$ on $\mathcal U_\pm$. Its jump is $J_n=\min(N_+,n)-\min(N_-,n)$, so $|J_n|\le|N_+-N_-|\le1$ because $x\mapsto\min(x,n)$
is 1-Lipschitz. With (1a), (1b), (1d), (1e), the hypotheses (i)–(iv) of [BV] hold for $\mathcal N=N^{(n)}$. Since
$\langle\mathbf v(\xi),\mathbf v(\eta)\rangle=\tilde K(p(\xi),p(\eta))$,
$$\operatorname{Var}N^{(n)}=\int_0^1\!\!\iint_{\Delta_{reg}^2}J_n(\xi)J_n(\eta)\tilde K(p(\xi),p(\eta))\gamma_t\,dH^{D-1}dH^{D-1}dt
\le\int_0^1\!\!\iint_{\Delta_{reg}^2}|\tilde K(p(\xi),p(\eta))|\gamma_t\,dH^{D-1}dH^{D-1}dt ,\tag{1.1}$$
uniformly in $n$.

**Step 4 (two-point formula).** Fix $0<t<1$. On $\Delta_{reg}$, $C_0(\xi)=\{p(\xi)\}$, so the integrand in (1.1) is at most
$\sum_{p\in C_0(\xi)}\sum_{q\in C_0(\eta)}|\tilde K(p,q)|\gamma_t(\xi,\eta)$. Apply (★) in $\xi$ and then in $\eta$ (Tonelli). Then apply [G] with
$W=(X,X^t)$, $\Gamma=\begin{pmatrix}I&tI\\tI&I\end{pmatrix}>0$ and $T=\hat M(p)\oplus\hat M(q)$, which is onto by (R1). Here
$\ker T=L_p\times L_q$ (and $H^{D-m-1}\llcorner L_p\otimes H^{D-m-1}\llcorner L_q=H^{2D-2m-2}\llcorner(L_p\times L_q)$), $TT^*=\hat A(p)\oplus\hat A(q)$
and $TW=(\hat U_X(p),\hat U_{X^t}(q))$. The factor $(\det\hat A(p)\det\hat A(q))^{-1/2}$ from (★) cancels $\sqrt{\det TT^*}$. Hence
$$\iint_{\Delta_{reg}^2}|\tilde K(p(\xi),p(\eta))|\gamma_t\le\iint_{M^2}|\tilde K(p,q)|\,\hat p_t(p,q)\,dV\,dV,\qquad
\hat p_t:=\frac{\mathbb E\big[|\det\hat H_X(p)||\det\hat H_{X^t}(q)|\ \big|\ \hat U_X(p)=0,\hat U_{X^t}(q)=0\big]}{(2\pi)^{m+1}(\det\hat\Sigma_t)^{1/2}},$$
where $\hat\Sigma_t=\begin{pmatrix}\hat A(p)&t\hat B\\t\hat B^T&\hat A(q)\end{pmatrix}=T\Gamma T^T>0$. By the Schur complement,
$\det\hat\Sigma_t=\det\hat A(p)\det\hat A(q)\det(I-t^2\tilde B^T\tilde B)=\det\hat A(p)\det\hat A(q)\prod_i(1-t^2+t^2\tilde\sigma_i)$.

**Step 5 (Hessian factor).** Conditionally on $(\hat U_X(p),\hat U_{X^t}(q))=0$, the pair $(\hat H_X(p),\hat H_{X^t}(q))$ is centred Gaussian, and
its covariance is the unconditional one minus a positive semidefinite matrix. Since $X^t\sim N(0,I_D)$, every entry of $\hat H_X(p)$ (resp.
$\hat H_{X^t}(q)$) has conditional variance $\le\hat h(p)$ (resp. $\hat h(q)$). For an $m\times m$ matrix $H$ with centred Gaussian entries of variance
$\le h$:
$$\mathbb E(\det H)^2\le m!\sum_\pi\mathbb E\prod_iH_{i\pi(i)}^2\le m!\sum_\pi\prod_i(\mathbb EH_{i\pi(i)}^{2m})^{1/m}\le(m!)^2(2m-1)!!\,h^m,$$
by Cauchy–Schwarz over the $m!$ terms and Hölder over the $m$ factors. Cauchy–Schwarz again for the product of the two determinants gives
the conditional expectation $\le(m!)^2(2m-1)!!\,\hat h(p)^{m/2}\hat h(q)^{m/2}$. (This is trig-variance Lemma 7.3 with variance bound $h$ instead of $1$.)

**Step 6 (conclusion).** Steps 4–5 and Tonelli in $t$ bound the right side of (1.1) by the right side of Theorem R. Since $N\in L^2$ by (R3)
and $0\le N^{(n)}\uparrow N$, monotone convergence gives $\mathbb EN^{(n)}\to\mathbb EN$ and $\mathbb E(N^{(n)})^2\to\mathbb EN^2$, so
$\operatorname{Var}N=\lim_n\operatorname{Var}N^{(n)}$. $\square$

### 1.4 Proof of (★)

Work on a chart domain $U$ with coordinates $x$ and coordinate fields $\partial_i$. Let $M^c(p)$ be the matrix with rows
$\hat Y,\partial_1\hat Y,\dots,\partial_m\hat Y$ at $p$ and $A^c:=M^c(M^c)^T$. Then $\ker M^c(p)=L_p$. Take a smooth orthonormal frame
$b_1,\dots,b_{D-m-1}$ of the bundle $L_p$ over $U$ and put $F(p,z):=\sum_jz_jb_j(p)$. Then $F(p,z)=\xi$ iff $p\in C_0(\xi)$ and
$z_j=\langle\xi,b_j(p)\rangle$, so $F^{-1}(\xi)\cong C_0(\xi)\cap U$. Let $w_i:=\partial_{x_i}F=\sum_jz_j\partial_ib_j$ and $\xi=F(p,z)$.
Differentiating $\langle b_j,\hat Y\rangle\equiv0$ and $\langle b_j,\partial_k\hat Y\rangle\equiv0$ gives
$\langle w_i,\hat Y\rangle=-\partial_i\hat f_\xi(p)=0$ and $\langle w_i,\partial_k\hat Y\rangle=-\partial_i\partial_k\hat f_\xi(p)=-H^c_{ik}$. Here $H^c$ is the
coordinate Hessian, equal to the covariant Hessian in the basis $(\partial_i)$ at a critical point. So $M^cW=\binom{0}{-H^c}$ with
$W=[w_1,\dots,w_m]$. As $DF=[W,B]$ with $B=[b_j]$ orthonormal and spanning $L_p$,
$$J_F^2=\det(W^T(I-BB^T)W)=\det\big((M^cW)^T(A^c)^{-1}(M^cW)\big)=\det\big(H^{c\,T}[(A^c)^{-1}]_{\nabla\nabla}H^c\big),$$
because $I-BB^T=(M^c)^T(A^c)^{-1}M^c$ is the projection onto $L_p^\perp$. Since $\langle\hat Y,\partial_k\hat Y\rangle=0$, $A^c=\operatorname{diag}(1,A^c_\nabla)$ and
$J_F=|\det H^c|(\det A^c)^{-1/2}$. Now pass to an orthonormal frame $e_a=\sum_iE_{ia}\partial_i$ at $p$, so $E^TGE=I$ with $G=(g_{ij})$. Then
$\hat H=E^TH^cE$, $\hat A=\operatorname{diag}(1,E^T)A^c\operatorname{diag}(1,E)$ and $dV=\sqrt{\det G}\,dx=|\det E|^{-1}dx$. This gives
$|\det H^c|(\det A^c)^{-1/2}dx=|\det\hat H|(\det\hat A)^{-1/2}dV$. Apply [F] with $h(p,z)=g(p,F(p,z))$; since $F(p,\cdot)$ is an isometry onto
$L_p$, the right side becomes the inner integral over $L_p$. Sum over a countable Borel partition of $M$ into chart pieces. $\square$
(For the flat torus, $\hat A=\operatorname{diag}(1,\kappa_LI)$ and (★) is trig-variance (★).)

---

## 2. Band-limited ensembles: P4 and P1

### 2.1 Imported statements (verified: `targets/bandlimited-variance/constructor_A.md`, md5 54d47c94…)

*Setting there (§1.2–1.3):* $c:=1+\max(0,-\min V)$, $\tau_j:=(\mu_j+c)^{1/2}$, $\mathcal K_T[w](x,y)=\sum_jw(\tau_j/T)\varphi_j(x)\varphi_j(y)$,
$K_T=\mathcal K_T[\mathbf 1_{I_T}]$ with $I_T=[a_T/T,b_T/T]$. Also $\kappa=4$, $r_0\in(0,1]$ with $4r_0<\operatorname{inj}(M,g)$, and $d_T:=\kappa Td$.
The rescaled charts are $E^R_{q,e}(u)=\exp_{q,e}(u/(\kappa T))$ and $E_p:=E^4_{p,e(p)}$, with $d_T(E_pu,p)=|u|$ and
$\frac12|\eta|\le|dE_p(u)\eta|_{g_T}\le2|\eta|$. Write $\tilde f_T:=(\kappa T)^{-m/2}f_T$, $F_p:=\tilde f_T\circ E_p$,
$K_{T,p}(u,v):=\mathbb EF_p(u)F_p(v)$ and $J_p(v):=(F_p(v),\nabla F_p(v))$. The limit kernel is $k:=k_{\mathbf 1_{[\alpha,1]}}$: the covariance of the
stationary field $F_\infty$ on $\mathbb R^m$ with spectral measure $\mu=(2\pi)^{-m}\mathbf 1_{\mathcal A}d\zeta$, $\mathcal A=\{\alpha/\kappa\le|\zeta|\le1/\kappa\}$,
an annulus (a ball if $\alpha=0$) with **non-empty interior**.

- **[I1]** (Lemma 2.4(d), (2.2)) *For every $R\ge4$ and $k\in\mathbb N$,
  $\sup_{(q,e)\in O(M)}\|\mathcal K^R_{T,q,e}[\mathbf 1_{I_T}]-k(u-v)\|_{C^k(\bar B(0,R)^2)}\to0$ as $T\to\infty$.* Hypotheses: $(M,g)$ closed,
  $V\in C^\infty$, $0\le\alpha<1$. The proof uses the heat-kernel expansion (Berline–Getzler–Vergne, Theorem 2.30), Stone–Weierstrass, a
  window bound, and moving sharp edges. It is manifold-general.
- **[I2]** ((3.1) and Lemma 3.1) *$\operatorname{Var}\sum c_{\gamma,z}\partial^\gamma F_\infty(z)=\int|\sum c_{\gamma,z}(i\zeta)^\gamma e^{i\langle\zeta,z\rangle}|^2d\mu$; (a)
  $\operatorname{Cov}(F_\infty(0),\nabla F_\infty(0))=\operatorname{diag}(\sigma_0,\sigma_1I)$, $\sigma_0=\mu(\mathbb R^m)>0$, $\sigma_1>0$.*
- **[I3]** (Proposition 4.1) *There is $T_1$ such that for $T\ge T_1$ and all $p$: (H1) $\operatorname{Cov}J_p(v)\ge\lambda_1I$ for $|v|\le2$; (H2)
  $|\partial_v^\alpha\partial_w^\beta K_{T,p}(v,w)|\le\Lambda_1$ for $|\alpha|,|\beta|\le m+4$, $v,w\in\bar B(0,3)$; (H3)
  $\operatorname{Var}(\langle A,\nabla^2F_p(v)\rangle\mid J_p(v))\ge\lambda_3|A|^2$ for $A\in\operatorname{Sym}_m$, $|v|\le2$.*
- **[I4]** (Proposition 4.2, via Bulinskaya and Gass–Stecconi Theorem 1.6 with $p=2$) *For $T\ge T_1$, $0$ is a.s. a regular value of $f_T$, and
  $\mathbb EN(f_T)^2<\infty$, $\mathbb E\Omega(f_T)^2<\infty$.*
- **[I5]** (Proposition 4.5, (H4)) *For every $r\in(0,1]$ there are $c(r)>0$ and $L(r)$ such that $\det\operatorname{Cov}(J_p(v),J_q(w))\ge c(r)$ whenever
  $T\ge L(r)$, $|v|,|w|\le2$ and $d_T(E_pv,E_qw)\ge r$.* The proof splits into a middle range (Proposition 4.4, the local limit and Lemma 3.1(c))
  and far decorrelation (Proposition 4.3: a smooth multiplier, by finite propagation speed, plus band edges of size $O(\delta)$ by
  Cauchy–Schwarz against the diagonal). It uses no geodesic-flow assumption.
- **[I6]** (Lemma 6.1) *If $0$ is a regular value of $f\in C^\infty(M)$: $\Omega-1\le N\le\Omega-1+b_1(M;\mathbb F_2)$.*
- **[I7]** (Remark 7.4(a)) *If for $\alpha=0$ the negative eigenvalues are included, then $K_T=\mathcal K_T[\mathbf 1_{[0,b_T/T]}]$ and [I1]–[I5] hold
  verbatim* (Lemma 2.4(d) with $a=a'_T=0$; Proposition 4.3 with the left window at $0$).

I checked these statements against their proofs in the verified file. All constants depend only on $(M,g,V,\alpha)$.

### 2.2 Lemma N (near-diagonal non-degeneracy) [new]

**Lemma N.** There are $\rho_1\in(0,1]$, $\gamma_0>0$ and $T_2\ge T_1$ such that for $T\ge T_2$, every $p\in M$ and $0<|w|\le\rho_1$, the Gaussian
vector $(J_p(0),J_p(w))\in\mathbb R^{2m+2}$ is non-degenerate. In fact its covariance has determinant $\ge\gamma_0^{2m+2}|w|^{2m+6}$.

*Proof.* Let $s:=|w|$ and $e:=w/s$, and write $F=F_p$. Define
$$Z_1:=F(0),\quad Z_2:=\nabla F(0),\quad Z_3:=\frac{\nabla F(w)-\nabla F(0)}s,\quad Z_4:=\frac{F(w)-F(0)-\frac s2(\partial_eF(0)+\partial_eF(w))}{s^3}.$$
$Z=\mathcal L_s(J_p(0),J_p(w))$ with $\mathcal L_s$ linear, invertible and $\det\mathcal L_s=s^{-m-3}$ (triangular: $\nabla F(w)=sZ_3+\nabla F(0)$,
$F(w)=s^3Z_4+F(0)+\frac s2(\partial_eF(0)+\partial_eF(w))$).

*Taylor in $L^2(\mathbb P)$.* Sample paths are smooth (finite sums). With $\phi(\tau):=F(\tau w)$, $\phi^{(k)}(\tau)=s^k\partial_e^kF(\tau w)$:
$Z_3-\partial_e\nabla F(0)=s\int_0^1(1-\tau)\partial_e^2\nabla F(\tau w)\,d\tau$. The trapezoid identity
$\phi(1)-\phi(0)-\frac12(\phi'(0)+\phi'(1))=-\frac1{12}\phi'''(0)+\int_0^1\big[\frac{(1-\tau)^3}6-\frac{(1-\tau)^2}4\big]\phi''''(\tau)d\tau$
(Taylor expansions of $\phi(1)$ and $\phi'(1)$ at $0$) gives $Z_4+\frac1{12}\partial_e^3F(0)=s\int_0^1[\dots]\partial_e^4F(\tau w)d\tau$. By (H2),
$\|\partial_e^kF(v)\|_{L^2}\le m^{k/2}\Lambda_1^{1/2}$ for $k\le4$ and $|v|\le3$ (expand $\partial_e^k$ in coordinates; $|e|_1\le\sqrt m$). By
Minkowski's integral inequality, every coordinate satisfies $\|Z_i-Z_i^0\|_{L^2}\le C_4s$, where
$Z^0:=(F(0),\nabla F(0),\partial_e\nabla F(0),-\frac1{12}\partial_e^3F(0))$; also $\|Z_i\|,\|Z^0_i\|\le C_4$ for $s\le1$. Hence
$\|\operatorname{Cov}Z-\operatorname{Cov}Z^0\|_{op}\le(2m+2)\cdot2C_4^2\,s$.

*The limit vector.* $\operatorname{Cov}Z^0$ is a fixed polynomial (with coefficients polynomial in $e$) in the derivatives of $K_{T,p}$ at $(0,0)$ of
order $\le(3,3)$. By [I1] (with $k=6$) it converges, uniformly in $p$ and $e\in\mathbb S^{m-1}$, to $\Gamma_\infty(e):=\operatorname{Cov}Z^0_\infty(e)$, the
same expression for $F_\infty$. *Claim: $\Gamma_\infty(e)>0$ for every unit $e$.* By [I2], a real combination
$c_0F_\infty(0)+c_1\cdot\nabla F_\infty(0)+c_2\cdot\partial_e\nabla F_\infty(0)+c_3\partial_e^3F_\infty(0)$ has variance
$\int|\psi|^2d\mu$ with symbol
$$\psi(\zeta)=c_0+i\,c_1\cdot\zeta-(e\cdot\zeta)(c_2\cdot\zeta)-i\,c_3(e\cdot\zeta)^3 .$$
If the variance is $0$, then $\psi=0$ $\mu$-a.e., hence on the interior of $\mathcal A$ (continuity), hence on $\mathbb R^m$ (its real and imaginary
parts are polynomials vanishing on a non-empty open set). Real part: $c_0=0$ (at $\zeta=0$) and $(e\cdot\zeta)(c_2\cdot\zeta)\equiv0$. Since
$|\operatorname{sym}(ec_2^T)|^2=\frac12(|c_2|^2+(e\cdot c_2)^2)$, this forces $c_2=0$. Imaginary part: its homogeneous parts of degrees $1$ and $3$
vanish separately, so $c_1=0$ and $c_3=0$. So $\Gamma_\infty(e)>0$. It is continuous in $e$ on the compact sphere, so
$\lambda_{\min}(\Gamma_\infty(e))\ge2\gamma_0>0$.

*Conclusion.* Take $T_2\ge T_1$ with $\lambda_{\min}(\operatorname{Cov}Z^0)\ge\frac32\gamma_0$ for $T\ge T_2$, all $p$ and $e$. Take
$\rho_1:=\min(1,\gamma_0/(8(m+1)C_4^2))$. For $0<s\le\rho_1$, $\lambda_{\min}(\operatorname{Cov}Z)\ge\gamma_0$, so
$\det\operatorname{Cov}(J_p(0),J_p(w))=s^{2m+6}\det\operatorname{Cov}Z\ge\gamma_0^{2m+2}s^{2m+6}$. $\square$

### 2.3 Proof of P4

Let $T_0^{(4)}:=\max(T_2,L(\rho_1),\rho_1/(\kappa r_0))$ and $T\ge T_0^{(4)}$. Let $p\ne q$ and $s:=d_T(p,q)$.
- If $s\le\rho_1$, then $d(p,q)<r_0$, so $q=\exp_{p,e(p)}(a)$ with $|a|=d(p,q)$, i.e. $q=E_p(w)$ with $|w|=s$. Now $(f_T,\nabla f_T)(p)$ is an
  invertible linear image of $J_p(0)$ (factor $(\kappa T)^{m/2}$, chart differential $(\kappa T)^{-1}\times$ isometry). Likewise
  $(f_T,\nabla f_T)(q)$ is an invertible linear image of $J_p(w)$, since $dE_p(w)$ is invertible. By Lemma N the pair is non-degenerate.
- If $s\ge\rho_1$: by [I5] with $r=\rho_1$ and $v=w=0$, $\det\operatorname{Cov}(J_p(0),J_q(0))\ge c(\rho_1)>0$.

So the covariance of $((f_T,\nabla f_T)(p),(f_T,\nabla f_T)(q))$ is non-degenerate for every $p\ne q$. The same holds under the other
$\alpha=0$ convention by [I7]. $\square$ **P4: VALID.**

### 2.4 Lemma B (two-point spectral gap) [new]

**Lemma B.** There are $c_B>0$ and $T_3$ such that for $T\ge T_3$ and all $p\ne q$: $\tilde\sigma_2(p,q)\ge c_B\min(1,d_T(p,q))^2$. Here $\tilde\sigma_i$
are the eigenvalues of §1.1 for the field $f_T$; by invariance they are those for the pair $(J_p(0),J_q(0))$.

*Proof.* Let $\rho_2:=\min\big(\rho_1,\sqrt{\lambda_3/2}\,/(m^{3/2}\Lambda_1^{1/2})\big)$, $T_3:=\max(T_0^{(4)},L(\rho_2),\rho_2/(\kappa r_0))$ and $s:=d_T(p,q)$.

*Near, $s\le\rho_2$.* Write $q=E_p(w)$ with $|w|=s$ and $F=F_p$. Let $\mathsf P$ be the orthogonal projection in $L^2(\mathbb P)$ onto the span of the
coordinates of $J_p(0)$, and let $S:=\operatorname{Cov}(J_p(w)\mid J_p(0))$. For $z=(0,v)$, $v\in\mathbb R^m$: $z^TSz=\|(I-\mathsf P)(v\cdot\nabla F(w))\|^2$ and
$v\cdot\nabla F(w)=v\cdot\nabla F(0)+Q+R$. Here $Q:=\langle\operatorname{sym}(wv^T),\nabla^2F(0)\rangle$ and $R:=\int_0^1(1-\tau)\,\partial_w^2(v\cdot\nabla F)(\tau w)d\tau$,
with $\|R\|\le\frac12m^{3/2}\Lambda_1^{1/2}|w|^2|v|$ by (H2). Also $(I-\mathsf P)(v\cdot\nabla F(0))=0$, and by (H3) at $v=0$,
$\|(I-\mathsf P)Q\|^2\ge\lambda_3|\operatorname{sym}(wv^T)|^2\ge\frac{\lambda_3}2|w|^2|v|^2$. Hence
$\sqrt{z^TSz}\ge\sqrt{\lambda_3/2}\,|w||v|-\frac12m^{3/2}\Lambda_1^{1/2}|w|^2|v|\ge\frac12\sqrt{\lambda_3/2}\,|w||v|$. Also
$z^T\operatorname{Cov}(J_p(w))z\le m\Lambda_1|v|^2$. The matrix $\mathsf A_w^{-1/2}S\mathsf A_w^{-1/2}=I-\tilde B^T\tilde B$ ($\mathsf A_w:=\operatorname{Cov}J_p(w)$) has
Rayleigh quotient $\ge\lambda_3|w|^2/(8m\Lambda_1)$ on the $m$-dimensional subspace $\mathsf A_w^{1/2}(\{0\}\times\mathbb R^m)$. By Courant–Fischer,
$\tilde\sigma_2\ge\lambda_3s^2/(8m\Lambda_1)$.

*Far, $s\ge\rho_2$.* By [I5], $\det\operatorname{Cov}(J_p(0),J_q(0))\ge c(\rho_2)$, and $\det\operatorname{Cov}J_p(0)\le((m+1)\Lambda_1)^{m+1}$. By (1.0) and
$\tilde\sigma_i\le1$: $\tilde\sigma_2\ge\tilde\sigma_1\ge\prod_i\tilde\sigma_i\ge c(\rho_2)/((m+1)\Lambda_1)^{2m+2}$.

Take $c_B:=\min\big(\lambda_3/(8m\Lambda_1),\,c(\rho_2)((m+1)\Lambda_1)^{-2m-2}\big)$ (recall $\rho_2\le1$). $\square$

### 2.5 Lemma S (one-point factors)

**Lemma S.** There are $T_4$ and $C_S$ such that for $T\ge T_4$ and all $p$: $K_T(p,p)>0$, $\det\hat A(p)\ge C_S^{-1}(\kappa T)^{2m}$ and
$\hat h(p)\le C_S(\kappa T)^4$. Here $\hat A$ and $\hat h$ are those of §1.1 for $Y=(\varphi_j)_{j\in\Lambda_T}$; they do not change if $Y$ is rescaled.

*Proof.* $(\kappa T)^{-m}K_T(p,p)=K_{T,p}(0,0)\to k(0)=\sigma_0>0$ uniformly by [I1]. In the chart,
$\hat F_p(u):=\hat f(E_pu)=F_p(u)\varrho_p(u)$ with $\varrho_p(u):=K_{T,p}(u,u)^{-1/2}$, and $\varrho_p\to\sigma_0^{-1/2}$ in $C^2(\bar B(0,1))$ uniformly in $p$
by [I1]. So the covariance of $(\hat F_p(0),\nabla\hat F_p(0))$ tends to $\operatorname{diag}(1,(\sigma_1/\sigma_0)I)$ uniformly ([I2](a)), and
$\operatorname{Var}\partial_a\partial_b\hat F_p(0)\le C$ by (H2). $E_p$ is a normal chart at $p$ scaled by $(\kappa T)^{-1}$, whose Christoffel symbols
vanish at the centre. So $e_a\hat f(p)=\kappa T\,\partial_a\hat F_p(0)$ and $\nabla^2\hat f(p)(e_a,e_b)=(\kappa T)^2\partial_a\partial_b\hat F_p(0)$. Hence
$\hat A(p)=\operatorname{diag}(1,\kappa TI)\operatorname{Cov}(\hat F_p(0),\nabla\hat F_p(0))\operatorname{diag}(1,\kappa TI)$, so
$\det\hat A(p)\ge(\kappa T)^{2m}(\sigma_1/(2\sigma_0))^m$ for $T$ large, and $\hat h(p)\le m^2C(\kappa T)^4$. $\square$

### 2.6 Proof of P1

Let $T\ge T_0:=\max(T_0^{(4)},T_3,T_4)$. Apply Theorem R with $Y=(\varphi_j)_{j\in\Lambda_T}$: $Y\ne0$ and (R1) hold by Lemma S, (R2) is P4
(§2.3), and (R3) is [I4]. By Lemma S,
$\hat h(p)^{m/2}\hat h(q)^{m/2}(\det\hat A(p)\det\hat A(q))^{-1/2}\le C_S^{m+1}(\kappa T)^{4m-2m}=C(\kappa T)^{2m}$. By Lemma B and Step 2 of §1.3,
$\mathcal J(p,q)\le C'_mc_B^{-(m-1)/2}\max(1,d_T(p,q)^{1-m})$ for $p\ne q$ (the diagonal is $dV\otimes dV$-null). Therefore
$$\operatorname{Var}N(f_T)\le C\,T^{2m}\Big[\iint_{d_T(p,q)<1}d_T(p,q)^{1-m}\,dV\,dV+\iint_{M^2}|\tilde K_T|\,dV\,dV\Big],$$
using $|\tilde K_T|\le1$ in the first integral. In normal coordinates at $p$, $dV\le2^m\,da$ on $B(p,r_0)$, so
$\int_{d(p,q)<\varepsilon}d(p,q)^{1-m}dV(q)\le2^m|\mathbb S^{m-1}|\varepsilon$ for $\varepsilon\le r_0$. With $\varepsilon=(\kappa T)^{-1}$ the first integral is
$\le(\kappa T)^{1-m}2^m|\mathbb S^{m-1}|(\kappa T)^{-1}\operatorname{vol}(M)=CT^{-m}$. Hence
$$\operatorname{Var}N(f_T)\le C\,T^m\Big(1+T^m\iint_{M\times M}|\tilde K_T(x,y)|\,dV(x)\,dV(y)\Big)\qquad(T\ge T_0).\qquad\square$$
**P1: VALID.**

### 2.7 Nodal domains and conventions

*Nodal domains.* For $T\ge T_0$, $0$ is a.s. a regular value ([I4]), so by [I6] $\mathcal E:=N-\Omega+1\in[0,b]$ a.s., with $b:=b_1(M;\mathbb F_2)$. Since all second
moments are finite, $\operatorname{Var}\Omega\le(\sqrt{\operatorname{Var}N}+b/2)^2\le2\operatorname{Var}N+b^2/2$. So every upper bound below for $\operatorname{Var}N$
of order $\ge T^m$ also holds for $\operatorname{Var}\Omega$, with a different constant.

*The two $\alpha=0$ conventions.* Everything above uses only [I1]–[I7], and [I7] gives them for the convention including negative eigenvalues.
Lemmas N, B and S use only [I1]–[I5]. So P1 and P4 hold for both conventions.

*What is used about the band.* Only the verified inputs [I1]–[I5], i.e. a local limit with spectral measure of non-empty interior, uniform
over $M$, and (H4). Nothing about the geodesic flow, conjugate points or isometries is used.

---

## 3. P2: $\iint|\tilde K_T|\le CT^{-m/2}$

By [I1], $(\kappa T)^{-m}K_T(y,y)=K_{T,y}(0,0)\to\sigma_0>0$ uniformly in $y$. So there are $c_0>0$ and $T_0$ with $K_T(y,y)\ge c_0T^m$ for all $y$
and $T\ge T_0$. By orthonormality, $\int_MK_T(x,y)^2dV(y)=\sum_{j\in\Lambda_T}\varphi_j(x)^2=K_T(x,x)$ (the reproducing identity). By
Cauchy–Schwarz,
$$\int_M|\tilde K_T(x,y)|\,dV(y)\le\frac{\operatorname{vol}(M)^{1/2}K_T(x,x)^{1/2}}{K_T(x,x)^{1/2}(c_0T^m)^{1/2}}=\operatorname{vol}(M)^{1/2}(c_0T^m)^{-1/2},$$
and integrating in $x$ gives $\iint|\tilde K_T|\le\operatorname{vol}(M)^{3/2}c_0^{-1/2}T^{-m/2}$. With P1 and §2.7:
$\operatorname{Var}N(f_T),\operatorname{Var}\Omega(f_T)\le CT^m(1+CT^{m/2})\le CT^{3m/2}$ for $T\ge T_0$. Both conventions ([I7]). $\square$ **P2: VALID.**

(P1 with only $|\tilde K_T|\le1$ gives $CT^{2m}$; P2 gains the factor $T^{-m/2}$ using nothing but the reproducing identity.)

---

## 4. P3: the round sphere and the flat torus, $V$ constant

In both cases P1 applies: they are instances of $(M,g,V)$. It remains to show $\iint|\tilde K_T|\le CT^{-(m+1)/2}$. Then
$\operatorname{Var}N,\operatorname{Var}\Omega\le CT^m(1+CT^{(m-1)/2})\le CT^{(3m-1)/2}$.

### 4.1 Flat torus $\mathbb R^m/2\pi\mathbb Z^m$

The eigenfunctions are $e^{ik\cdot x}$, $k\in\mathbb Z^m$, with eigenvalues $|k|^2+V$. The band is the lattice set
$\mathsf A_T=\{k:a\le|k|^2\le b\}$ with $a=\alpha^2T^2-V$ and $b=T^2-V$. This covers every $\alpha$, including $\alpha=0$ without negative
eigenvalues. For $\alpha=0$ with negatives, $\mathsf A_T=\{k:|k|^2\le b\}$. The projection kernel is
$K_T(x,y)=(2\pi)^{-m}\sum_{k\in\mathsf A_T}e^{ik\cdot(x-y)}$ (real since $\mathsf A_T=-\mathsf A_T$; the same for the real basis of cosines and sines).
So $K_T(x,x)=(2\pi)^{-m}D_T$ with $D_T:=\#\mathsf A_T\ge cT^m$ (by §3, or by counting lattice points), and
$$\iint|\tilde K_T|=(2\pi)^mD_T^{-1}\int_{[-\pi,\pi]^m}\Big|\sum_{k\in\mathsf A_T}e^{ik\cdot w}\Big|dw .$$
Let $\mathcal D_R(w):=\sum_{|k|\le R}e^{ik\cdot w}$. Now $\{k:|k|^2<a\}=\{k:|k|\le R'\}$ with $R':=\max\{|k|:|k|^2<a\}$ (a finite set), so
$\sum_{\mathsf A_T}e^{ik\cdot w}=\mathcal D_{\sqrt b}-\mathcal D_{R'}$ (or $\mathcal D_{\sqrt b}$), with $R'\le\sqrt b\le2T$ for $T$ large.

**Lemma T (Yudin's argument).** $\|\mathcal D_R\|_{L^1([-\pi,\pi]^m)}\le C_m(1+R)^{(m-1)/2}$ for all $R\ge0$.

*Proof.* For $R<1$, $\mathcal D_R\equiv1$. Let $R\ge1$. Put $\mathcal A_R:=\bigcup_{|k|\le R}(k+[-\frac12,\frac12)^m)$ and $\widehat{\mathbf 1_E}(w):=\int\mathbf 1_E(u)e^{iu\cdot w}du$.
Then $\widehat{\mathbf 1_{\mathcal A_R}}(w)=\mathcal D_R(w)\Pi(w)$ with $\Pi(w)=\prod_j\frac{\sin(w_j/2)}{w_j/2}\ge(2/\pi)^m$ on $[-\pi,\pi]^m$ (since $\sin y/y\ge2/\pi$ for
$|y|\le\pi/2$). So $\|\mathcal D_R\|_1\le(\pi/2)^m\big(\|\widehat{\mathbf 1_{B_R}}\|_{L^1([-\pi,\pi]^m)}+\|\widehat{\mathbf 1_{\mathcal A_R\triangle B_R}}\|_{L^1([-\pi,\pi]^m)}\big)$. By
Cauchy–Schwarz on a set of measure $(2\pi)^m$ and Plancherel ($\int|\hat g|^2=(2\pi)^m\int|g|^2$), the second term is $\le(2\pi)^m|\mathcal A_R\triangle B_R|^{1/2}$.
Since $\mathcal A_R\triangle B_R\subset\{R-\sqrt m/2\le|u|\le R+\sqrt m/2\}$, this is $\le CR^{(m-1)/2}$. For the first term,
$\widehat{\mathbf 1_{B_R}}(w)=R^m\widehat{\mathbf 1_{B_1}}(Rw)$ with $\widehat{\mathbf 1_{B_1}}(y)=(2\pi)^{m/2}|y|^{-m/2}J_{m/2}(|y|)$, and $|J_\nu(r)|\le C_\nu r^{-1/2}$ for $r\ge1$
(standard Bessel bound, e.g. Stein–Weiss, Ch. IV §3). So $|\widehat{\mathbf 1_{B_1}}(y)|\le C\min(1,|y|^{-(m+1)/2})$ and
$\int_{[-\pi,\pi]^m}|\widehat{\mathbf 1_{B_R}}|=\int_{[-\pi R,\pi R]^m}|\widehat{\mathbf 1_{B_1}}|\le C\big(1+\int_1^{\pi\sqrt mR}r^{-(m+1)/2}r^{m-1}dr\big)\le CR^{(m-1)/2}$. $\square$

Hence $\iint|\tilde K_T|\le(2\pi)^mD_T^{-1}\cdot2C_m(1+2T)^{(m-1)/2}\le CT^{-(m+1)/2}$ for every $0\le\alpha<1$ and both conventions. (Lemma T is
the argument of trig-variance Lemma 9.2, reproved here for real radii.)

### 4.2 Round sphere $\mathbb S^m\subset\mathbb R^{m+1}$

The eigenvalues of $-\Delta+V$ are $l(l+m-1)+V$, $l\ge0$, on the space $\mathcal H_l$ of spherical harmonics of degree $l$, of dimension $d_l$.
As $l\mapsto l(l+m-1)$ is increasing, the band is an integer interval $l_0\le l\le l_1$, with $l_1=T+O(1)$ and $l_0\le\alpha T+O(1)$. Under
either $\alpha=0$ convention, $l_0=0$ or $l_0=O(1)$. By the addition theorem,
$K_T(x,y)=|\mathbb S^m|^{-1}\big(S_{l_1}(x\cdot y)-S_{l_0-1}(x\cdot y)\big)$, where
$$S_n(t):=\sum_{l=0}^nd_l\,G_l(t),\qquad G_l:=C_l^{(\lambda)}/C_l^{(\lambda)}(1),\ \lambda=\tfrac{m-1}2,\qquad S_{-1}:=0 .$$
$\frac1{|\mathbb S^m|}S_n(x\cdot y)$ is the reproducing kernel of $\bigoplus_{l\le n}\mathcal H_l$, which is the space $\mathcal P_n|_{\mathbb S^m}$ of restrictions of
polynomials of degree $\le n$. Also $K_T(x,x)=D_T/|\mathbb S^m|$ with $D_T:=\sum_{l_0}^{l_1}d_l\ge cT^m$ (§3), and
$S_n(1)=\dim\mathcal P_n|_{\mathbb S^m}=\binom{n+m}m+\binom{n+m-1}m\le Cn^m$. By rotation invariance,
$$\iint|\tilde K_T|=|\mathbb S^m|\,D_T^{-1}\int_{\mathbb S^m}|S_{l_1}(\mathbf e\cdot y)-S_{l_0-1}(\mathbf e\cdot y)|\,d\sigma(y)\le|\mathbb S^m|D_T^{-1}(\Lambda_{l_1}+\Lambda_{l_0-1}),\qquad
\Lambda_n:=\int_{\mathbb S^m}|S_n(\mathbf e\cdot y)|\,d\sigma(y).$$

**Lemma J.** (i) $S_n=c_nP_n^{(a,b)}$ with $a=\frac m2$, $b=\frac{m-2}2$ and $c_n=S_n(1)/P_n^{(a,b)}(1)$. (ii) $\Lambda_n\le C_m(1+n)^{(m-1)/2}$.

*Proof.* (i) Let $q$ be a polynomial of degree $\le n-1$. The function $Q(y):=(1-\mathbf e\cdot y)q(\mathbf e\cdot y)$ lies in $\mathcal P_n$ and $Q(\mathbf e)=0$.
By the reproducing property, $\int_{\mathbb S^m}S_n(\mathbf e\cdot y)Q(y)d\sigma(y)=|\mathbb S^m|Q(\mathbf e)=0$. By the slice formula
$\int_{\mathbb S^m}h(\mathbf e\cdot y)d\sigma=|\mathbb S^{m-1}|\int_{-1}^1h(t)(1-t^2)^{(m-2)/2}dt$, this says
$\int_{-1}^1S_n(t)q(t)(1-t)^{m/2}(1+t)^{(m-2)/2}dt=0$. So $S_n$ has degree $\le n$ and is orthogonal to all polynomials of degree $\le n-1$ for the
Jacobi weight $(1-t)^a(1+t)^b$. Hence $S_n$ is a multiple of $P_n^{(a,b)}$; evaluate at $t=1$.
(ii) $P_n^{(a,b)}(1)=\binom{n+a}n\ge c\,n^a$ (Szegő (4.1.1)), so $|c_n|\le Cn^{m-m/2}=Cn^{m/2}$. We use **Szegő, Theorem 7.32.2**: *for real $\alpha,\beta$
and a fixed $c>0$, $P_n^{(\alpha,\beta)}(\cos\theta)=\theta^{-\alpha-1/2}O(n^{-1/2})$ for $c/n\le\theta\le\pi/2$, and $=O(n^{\alpha})$ for
$0\le\theta\le c/n$* (we use it only with $\alpha\ge0$). We also use the symmetry $P_n^{(\alpha,\beta)}(-x)=(-1)^nP_n^{(\beta,\alpha)}(x)$ (Szegő (4.1.3)). Here $a=\frac m2\ge1$ and $b=\frac{m-2}2\ge0$.
With $t=\cos\theta$, $(1-t^2)^{(m-2)/2}dt=\sin^{m-1}\theta\,d\theta$. The four ranges give:
$\int_0^{c/n}n^{m/2}\theta^{m-1}d\theta\le Cn^{-m/2}$;
$\int_{c/n}^{\pi/2}\theta^{-\frac{m+1}2}n^{-1/2}\theta^{m-1}d\theta\le Cn^{-1/2}$ (exponent $\frac{m-3}2>-1$);
$\int_{c/n}^{\pi/2}\varphi^{-\frac{m-1}2}n^{-1/2}\varphi^{m-1}d\varphi\le Cn^{-1/2}$ (with $\varphi=\pi-\theta$, using $P_n^{(b,a)}$);
$\int_0^{c/n}n^{(m-2)/2}\varphi^{m-1}d\varphi\le Cn^{-m/2-1}$.
So $\int_{-1}^1|P_n^{(a,b)}|(1-t^2)^{(m-2)/2}dt\le Cn^{-1/2}$ and $\Lambda_n=|\mathbb S^{m-1}||c_n|\int|P_n^{(a,b)}|(1-t^2)^{\frac{m-2}2}dt\le Cn^{(m-1)/2}$. $\square$

Hence $\iint|\tilde K_T|\le C\,T^{-m}\big(T^{(m-1)/2}+(1+\alpha T)^{(m-1)/2}\big)\le CT^{-(m+1)/2}$, for every $m\ge2$, every $0\le\alpha<1$, constant $V$ and
both conventions. $\square$ **P3: VALID** (torus and sphere).

*Remarks.* (1) The exponent matches the Euclidean scaling limit. The limit kernel $k$ is the Fourier transform of the normalized
annulus (or ball) indicator. It decays like $|z|^{-(m+1)/2}$ (Bessel), so $\int_{|z|\le T}|k|\asymp T^{(m-1)/2}$. (2) Near antipodal points of $\mathbb S^m$
the normalized kernel is of order $1/T$ (for $\mathbb S^2$ see verified bandlimited-variance Remark 7.2). That region has measure $O(T^{-m})$, so it
is harmless, and it is included in Lemma J. (3) I do not claim that $T^{-(m+1)/2}$ is sharp for $\iint|\tilde K_T|$; sharpness is not needed
for P3. The numerics of §7 are consistent with the order $T^{-(m+1)/2}$ ($\mathbb S^2$, $\mathbb S^3$, $\mathbb T^2$).

---

## 5. P5: $\iint|\tilde K_T|\ge cT^{-m}$

By [I1], $\tilde K_T(p,E_pw)=K_{T,p}(0,w)/\sqrt{K_{T,p}(0,0)K_{T,p}(w,w)}\to k(w)/k(0)$ uniformly in $p$ and $|w|\le4$. As $k$ is continuous with
$k(0)=\sigma_0>0$, there is $r_*\in(0,1]$ with $k(w)/k(0)\ge\frac34$ for $|w|\le r_*$. For $T\ge T_0$ the error is $\le\frac14$, so $\tilde K_T(p,q)\ge\frac12$
whenever $d_T(p,q)\le r_*$, i.e. $d(p,q)\le r_*/(\kappa T)$. In normal coordinates $dV\ge2^{-m}da$, so
$$\iint|\tilde K_T|\ge\tfrac12\int_M\operatorname{vol}B\big(p,r_*/(\kappa T)\big)dV(p)\ge\tfrac12\operatorname{vol}(M)\,2^{-m}\omega_m\,(r_*/\kappa)^mT^{-m}.$$
So the right side of P1 is $\ge CT^m\cdot cT^m\cdot T^{-m}\asymp T^m$ for every $(M,g,V,\alpha)$: P1 can never give a bound better than order $T^m$.
(Order $T^m$ is also the verified lower bound $\operatorname{Var}N\ge cT^m$ of bandlimited-variance Theorem 2.) Both conventions. $\square$
**P5: VALID.**

---

## 6. P6: literature

### 6(a) Power-saving upper bounds for band-limited ensembles ($0\le\alpha<1$): none found

| Source | What it gives | Relevance to P6(a) |
|---|---|---|
| Nazarov–Sodin, Amer. J. Math. 131 (2009) 1337–1357 (arXiv 0706.2409) | Exponential concentration of $N/n^2$ for random **spherical harmonics** of degree $n$ on $\mathbb S^2$ (Theorem 1.1; $c(\varepsilon)\gtrsim\varepsilon^{15}$, Remark 1.2). They write that the tools "may work in a more general setting", which is a belief, not a theorem. | Monochromatic ($\alpha=1$), a single eigenspace; not band-limited |
| Nazarov–Sodin, J. Math. Phys. 61 (2020) 123302 (arXiv 2006.07730) | Introduction: $n^\sigma\lesssim\operatorname{Var}N\lesssim n^{4-\sigma}$, *"the upper bound with $\sigma=2/15$ follows from the exponential concentration"* (of the 2009 paper). The paper proves the **lower** bound, for isotropic regular ensembles on $\mathbb S^2$. | The upper bound is for spherical harmonics only |
| Nazarov–Sodin, J. Math. Phys. Anal. Geom. 12 (2016) 205–278 (arXiv 1507.02017) | Law of large numbers (in mean) for component counts, including manifold ensembles with translation-invariant local limits | No rate |
| Sarnak–Wigman (arXiv 1312.7858 / 1510.08500), topologies of nodal sets of band-limited functions | Limits in mean of counts by topological type, on general manifolds, $0\le\alpha\le1$ | No variance or rate (full text checked: no concentration statement) |
| Beliaev–Wigman, Probab. Theory Relat. Fields (2018) (arXiv 1606.05766) | Volume distribution of nodal domains of band-limited functions | No variance bound |
| Muirhead–Wigman (arXiv 2406.09659) | Giant component of **excursion sets at non-zero levels** for spherical band-limited ensembles; volume concentration | Not nodal component counts |
| Wigman's survey, J. Appl. Comput. Topology (2023) | Survey of a decade of nodal results | No such bound reported |
| arXiv 2607.09946 (variance asymptotics for nodal volume, "statistics on Yau's conjecture"), arXiv 2312.09962 (Laguerre expansion for nodal volumes), Canzani–Hanin (arXiv 1610.09438) | Nodal **volume** / local universality | Not component counts |

*Searches done* (Dec 21, 2026):
- Web searches. Before 11:10 PT, on variance and fluctuations of nodal component counts, band-limited functions, and the
  Beliaev–McAuley–Muirhead covariance formula. I did not keep those query strings; they surfaced the survey, Nazarov–Sodin 2016 and 2020,
  Beliaev–Wigman, Canzani–Hanin, arXiv 2607.09946, 2312.09962, 2406.09659 and arXiv 2303.07823. Between 11:11 and 11:15 PT, the query
  "exponential concentration number of nodal domains random band-limited functions manifold".
- arXiv API full-text queries (newest first): `nodal AND variance AND components`, `"band-limited" AND nodal`,
  `"nodal domains" AND variance`, `"random waves" AND "number of nodal"`. Besides the items in the table, these returned only unrelated
  or expectation-level papers: arXiv 2501.07356 (spectral criteria for nodal volumes and critical points), 2207.13028 (level-curve length
  on the sphere), 1910.14622 (expected counts for monochromatic waves), 2302.01156 (nodal length, band-limited on the sphere), 2102.11689
  (expected nodal volume, non-Gaussian) and 1910.10784 (directions of components).

The automatic summary of one web search asserted "exponential concentration" for band-limited functions on general manifolds. I checked
the full texts it cited (Sarnak–Wigman; Beliaev–Wigman): neither contains such a statement. The assertion was an artifact of the summary.
**Verdict for (a):** consistent with the claim. I found no published power-saving bound for band-limited ensembles with $0\le\alpha<1$,
neither on general manifolds nor on round spheres. The only power savings in print are monochromatic (spherical harmonics on $\mathbb S^2$).
Searches cannot prove absence.

### 6(b) Euclidean counterpart of P1: **yes, in print**

D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025), no. 1, 713–745; arXiv 2303.07823. Checked in the source (`/tmp/blindA/bmm25`):
- *Setting:* $f$ is a stationary centred Gaussian field on $\mathbb R^d$, and $N_\star(R)$, $\star\in\{\mathrm{ES},\mathrm{LS}\}$, is the number of components
  of $\{f\ge\ell\}$ or of $\{f=\ell\}$ **contained in** $\Lambda_R=[-R/2,R/2]^d$ (meeting $\Lambda_R$ but not its boundary).
- *Assumption 1:* $f$ is a.s. $C^3$; $\max_{|\alpha|\le2}|\partial^\alpha K(x)|\to0$ as $|x|\to\infty$; and the support of the spectral measure contains an
  open set or a sphere $a\mathbb S^{d-1}$.
- *Corollary 1:* $\operatorname{Var}N_\star(R)\le\int_0^1\iint_{\Lambda_R^2}|K(x-y)|\,dp_t(x,y)\,dt$. Here $p_t(x,y)$ is the two-point density of
  non-degenerate critical points of $(f,f^t)$ with critical value $(\ell,\ell)$, including boundary strata of the box, and
  $f^t=tf+\sqrt{1-t^2}\tilde f$ is the same interpolation as ours (their (e:int)). This is the Euclidean analogue of Steps 3–4 of Theorem R.
- *Theorem 4:* $\operatorname{Var}N_\star(R)\le cR^d\int_{\Lambda_{2R}}\tilde K$, with $\tilde K(x)=\sup_{|y-x|\le1}|K(y)|$.
- *Remark 3:* the right side may be replaced by $\iint_{\Lambda_R\times\Lambda_R}|K(x-y)|dxdy$, including the boundary faces of the box, and
  $c=c'(1+\ell^{2d})$.
- *Corollary 2:* regularly varying fields give $R^{2d-\beta}L(R)$; the monochromatic wave gives $R^{(3d+1)/2}$.

This is the Euclidean form of P1, with $R^d$ in the role of $T^m$ and $\iint|K|$ unnormalized for a fixed field. The differences are that it
counts components contained in a box, uses one fixed field and not a family, and needs decay of $K$ and its derivatives (Assumption 1).
For the annulus limit field $k$ of §2.1 (decay $|z|^{-(d+1)/2}$), Theorem 4 gives $R^{(3d-1)/2}$. That is the Euclidean analogue of the
exponent in P3, although Corollary 2 states only the monochromatic case. I found no manifold version in print.

---

## 7. Numerics (evidence only; not used in any proof)

Script: `code_blind_A/check_l1_and_rank.py` (md5 45413d18…; numpy/scipy; run with `OMP_NUM_THREADS=2 nice -n 10`, about 7 s). Output:

| Check | Result |
|---|---|
| $\mathbb S^2,\mathbb S^3$: $S_n=c_nP_n^{(m/2,(m-2)/2)}$ at random points, $n=3,8,20$ | max relative error $1.3\cdot10^{-16}$, $2.5\cdot10^{-16}$ |
| $\mathbb S^2$: $\Lambda_n/n^{1/2}$, $n=16,\dots,512$ | $18.83,\ 19.07,\ 19.29,\ 19.48,\ 19.63,\ 19.75$ (increments shrinking about geometrically: bounded) |
| $\mathbb S^3$: $\Lambda_n/n$, $n=16,\dots,512$ | $17.36,\ 16.68,\ 16.34,\ 16.17,\ 16.09,\ 16.04$ |
| $\mathbb S^2$, $\alpha=\frac12$: $T^{3/2}\iint|\tilde K_T|$, $T=16,\dots,512$ | $333,\ 346,\ 356,\ 363,\ 368,\ 371$ (increments $13,10,7,5,3.5$) |
| $\mathbb S^3$, $\alpha=\frac12$: $T^{2}\iint|\tilde K_T|$, $T=16,\dots,512$ | $1095,\ 1122,\ 1137,\ 1144,\ 1148,\ 1150$ |
| $\mathbb T^2$, annulus $\alpha=\frac12$: $T^{3/2}\iint|\tilde K_T|$, $T=8,\dots,128$ (FFT, grid $16T$) | $1358,\ 1440,\ 1477,\ 1513,\ 1534$ (increments shrinking) |
| $\mathbb T^2$, annulus: $\min\tilde\sigma_2/(T|w|)^2$ on $T|w|\le1$; $\min\tilde\sigma_2$ on $T|w|\ge1$; $\min\tilde\sigma_1$ on $T|w|\ge3$; $T=8,16,32$ | $0.154/0.158/0.160$; $0.180/0.213/0.276$; $0.079/0.086/0.091$. Also $\min\tilde\sigma_1$ on $T|w|\ge1$ is positive: $1.8\cdot10^{-4}$, $3.1\cdot10^{-4}$, $7.3\cdot10^{-4}$, attained at short range $T|w|\approx1.1$–$1.35$ (as $T|w|\to0$, $\tilde\sigma_1\to0$ polynomially; compare the $|w|^{2m+6}$ of Lemma N). |

All of this is consistent with Lemma J, Lemma T, P3 and Lemma B/P4 (polar grid of 9 angles in $[0,\pi/4]$ and about 440 radii, using the
symmetries of the lattice).

---

## Progress log (PT)

- 2026-12-21 11:01 PT — started; read `targets/ROLES.md` and the brief; skeleton written.
- 11:10 PT — allowed reading done (N094 sheet; verified folders listed above); BMM25 source downloaded to `/tmp/blindA/bmm25`.
- 11:15 PT — further literature searches (web, arXiv API); imported statements re-checked against the verified files.
- 11:21 PT — §1 (Theorem R) written.
- 11:23 PT — §2 (Lemma N, P4, Lemma B, Lemma S, P1), §3 (P2), §4 (P3 torus and sphere) and §5 (P5) written.
- 11:25 PT — numerics run (`code_blind_A/check_l1_and_rank.py`, 2 threads, nice 10, about 7 s); results in §7.
- 11:26 PT — §6 (P6) written; BMM25 statements re-checked in the source; the Nazarov–Sodin 2020 introduction checked for the $2/15$
  statement.
- 11:28 PT — full re-read. Corrections: torus band description, Szegő statement, P2 remark, BMM25 interpolation ($f^t=tf+\sqrt{1-t^2}\tilde f$
  confirmed in the source). Scan: no disallowed names; no `__pycache__`. Done. Verdicts: P1–P5 VALID; P6(a) no counter-source; P6(b) yes
  (BMM25).
