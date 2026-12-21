Curated by Paata Ivanisvili

# Constructor A — target `potential-clusters` (problem N092, reading (i) for a potential; also N095(b))

Started 2026-12-21 07:58 PT. Sections are saved as they are completed; the version stamp is at the end of the file.

## 0. STATUS and claim ledger

**STATUS: PROVED** for Theorem 1(a), Theorem 1(b) and the nodal-domain version. The stretch (c) (upper tail) is
**not** proved: §6 states exactly which step of the Nazarov–Sodin upper half fails, and proves (c) conditionally on the
smallest missing lemma (ML). Literature (§7): (a) is known in substance but not in print; (b) is not in print, but it is a short
consequence of the proof of NS09 Lemma 4.1 plus a coupling, so no new method is claimed for it.

**Setting.** $V\in C^\infty(S^2;\mathbb R)$ on the round unit sphere (area $4\pi$), $P_V=-\Delta+V$, $v_\infty:=\|V\|_\infty$.
For $n>v_\infty$ the spectrum of $P_V$ in $I_n=[n(n+1)-n,\,n(n+1)+n]$ consists of exactly $2n+1$ eigenvalues (Lemma 2.1);
$H_n^V$ is their span, $\Pi_n^V$ its orthogonal projection, $f_n^V=\sum_{j=1}^{2n+1}\xi_j\psi_j$ with $(\psi_j)$ an orthonormal
basis of $H_n^V$ and $\xi_j$ i.i.d. $N(0,1)$ (the law does not depend on the basis). $N(f)$ is the number of connected
components of $Z(f)$; $a>0$ is the constant of Nazarov–Sodin 2009, Theorem 1.1 [NS09]. $\Pi_n^0=:\Pi_n$ is the projection
onto the spherical harmonics $H_n$ of degree $n$.

| # | claim | tag | where |
|---|---|---|---|
| K1 | Cluster structure: for $n>v_\infty$, exactly $2n+1$ eigenvalues in $I_n$, all within $v_\infty$ of $n(n+1)$; every other eigenvalue is at distance $\ge 2n-v_\infty$ from $n(n+1)$ | [proved] | Lemma 2.1 |
| K2 | $\lVert\Pi_n^V-\Pi_n\rVert_{L^2\to L^2}\le v_\infty/n$ for $n>v_\infty$ | [proved] | Lemma 2.2 |
| K3 | Degree localisation: for every $M$ there are $C_M(V)$, $n_M(V)$ with $\lVert\Pi_k\Pi_n^V\rVert\le C_M n^{-1}(1+\lvert k-n\rvert)^{-M}$ for $k\ne n$, $n\ge n_M$ | [proved] | Lemma 2.4 |
| K4 | $C^r$ kernel comparison, uniform on $S^2\times S^2$: $\lvert W_xW'_y(\Pi_n^V-\Pi_n)(x,y)\rvert\le C_r(V)\,n^{\lvert W\rvert+\lvert W'\rvert}$ for all words $W,W'$ of length $\le r$ in the three rotation fields (equivalently, coordinate derivatives in the projection charts); in particular $\Pi^V_n(x,x)=\frac{2n+1}{4\pi}+O(1)$. Since $\Pi_n$ has derivatives of size $n^{1+\lvert W\rvert+\lvert W'\rvert}$, this is a relative error $O(1/n)$ | [proved] | Prop. 2.5 |
| K5 | Local limit with a rate: the exact identity $P_n(p\cdot q)=F_n(n^2\lvert p-q\rvert^2)$ with entire $F_n\to J_0(\sqrt{\cdot})$ at rate $O(1/n)$; in the projection charts at scale $1/n$, both $\frac{4\pi}{2n+1}\Pi_n^V$ and the normalised kernel $\Pi_n^V(x,y)/\sqrt{\Pi_n^V(x,x)\Pi_n^V(y,y)}$ converge to $J_0(\lvert u-v\rvert)$ in $C^r(\bar B_R\times\bar B_R)$ at rate $C(r,R,V)/n$, uniformly over base points and frames | [proved] | Prop. 2.7 |
| A | **Theorem 1(a)**: $\mathbb E\lvert N(f_n^V)/n^2-a\rvert\to0$; hence $N(f_n^V)/\lambda\to a$ in probability, $\lambda=n(n+1)$. Also $a=4\pi\nu_{\rm RPW}$ | [proved] (cites NS16 Thm 3 with every hypothesis verified, and NS09 Thm 1.1 only to identify the constant) | §3 |
| B | **Theorem 1(b)**: for every $\varepsilon>0$ there are $c=c(\varepsilon,V)>0$, $n_1=n_1(\varepsilon,V)$ with $\mathbb P\{N(f_n^V)<(a-\varepsilon)n^2\}\le e^{-cn}$ for $n\ge n_1$ | [proved] (cites NS16 Thm 1 and Gaussian isoperimetry; deterministic lemmas from the verified `trig-lower-tail` reconstruction, checked to be local) | §4 |
| PP | Plancherel–Pólya on $H_n^V$: $\sum_j\sup_{\bar C_j}\lvert u\rvert^2\le C_{PP}(V)\,n^2\lVert u\rVert^2_{L^2}$ for every $u\in H_n^V$ and every family of disjoint closed cells of chart side $\ge 1/n$; full proof, no localized-kernel estimate is cited | [proved] | Lemma 4.4 |
| D | Nodal domains: for $n\ge n_R(V)$, a.s. $0$ is a regular value of $f_n^V$ and #nodal domains $=N(f_n^V)+1$; so (a) and (b) hold verbatim for the number of nodal domains | [proved] | §5 |
| W | Round-sphere degree windows $\bigoplus_{n\le k\le n+w}H_k$ with $w/n\to0$: the lower tail of (b) at speed $\dim=(w+1)(2n+w+1)$ | [proved] (same proof as B) | Remark 4.8 |
| CPL | Coupling: $f_n^V=\eta+h$ with $\eta$ an exact Gaussian random spherical harmonic of degree $n$ (same coefficients, unitary change of basis) and $\sup_{S^2}\lvert h\rvert\le C(V)\lvert\xi\rvert\,n^{-1/2}$, also for first derivatives (with $n^{1/2}$) | [proved] | Prop. 6.1 |
| B2 | Second proof of Theorem 1(b): NS09 §4.2–4.4 prove their Lemma 4.1 for all continuous perturbations with $\sup\lvert g\rvert<\alpha$; apply it to the coupling CPL | [proved, given NS09 §4.2–4.4 as written] | Prop. 6.2 |
| C | **Theorem 1(c)** (upper tail $\mathbb P\{N>(a+\varepsilon)n^2\}\le e^{-cn}$) | [failed] — not proved. The NS09 upper half does not transplant: its deterministic inputs NS09 Claim 2.3 (nodal length $\le Cn$, via Bézout on great circles) and Claim 2.4 (nodal domains have area $\ge cn^{-2}$, via Faber–Krahn) are unavailable for $H_n^V$ | §6.2 |
| C′ | Theorem 1(c) holds if (ML) holds: outside probability $e^{-cn}$, (L) at most $\varepsilon n^2$ components have diameter $>R/n$, and (S) at most $\varepsilon n^2$ components of diameter $\le R/n$ meet any $\kappa n^2$ disks of radius $R/n$ | [conditional on (ML)] | §6.3 |
| R63 | Every nodal domain of $f^V_n=\eta+h$ with area $\le c_*/n(n+1)$ has $\sup\lvert f^V_n\rvert\le3\sup\lvert h\rvert$ ($c_*$ universal) | [proved] | Remark 6.3 |
| R64 | If the 2-jet map $H^V_n\to J^2_x$ is onto at some $x$, then $H^V_n$ contains functions with nodal domains of arbitrarily small area (impossible for $V=0$) | [proved] (implication); hypothesis [numerical] | Remark 6.4, §10 |
| NUM | For $V_1=4x+3yz-2z^2$, $V_2=6(x^2y-z^3)+3xz$ and $n\le80$: exactly $2n+1$ eigenvalues in the window; $n\lVert\Pi^V_n-\Pi_n\rVert\to1.42$, $1.71$; $\lVert\Pi_k\Pi^V_n\rVert\approx Cn^{-\lceil\lvert k-n\rvert/\deg V\rceil}$; the kernel-difference orders of K4 are attained; $N/n^2$ for $V_1$, $V_2$ matches $V=0$ within $1.5$ standard errors at each $n$, with fitted limits $0.058$–$0.059$; the 2-jet map is onto at all 36 tested triples (potential $V_1$ or $V_2$, $n$, point) | [numerical] | §10 |
| LIT | (a): known in substance, not in print for any potential (NS16 Thm 3 + kernel convergence, which also follows from the Weinstein–Guillemin conjugation). (b): not in print (new as far as we can tell as a statement), but a short consequence of the proof of NS09 Lemma 4.1 plus a coupling; no new method claimed | — | §7 |

**External results used, with exact hypotheses** (each is stated where it is used):
[NS16] Nazarov–Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
Gaussian random functions*, arXiv:1507.02017 — Theorem 1 (§1.1) and Theorem 3 (§1.5), quoted in §3.1;
[NS09] Nazarov–Sodin, *On the number of nodal domains of random spherical harmonics*, arXiv:0706.2409 — Theorem 1.1, quoted
in §3.4 (in the main proofs used only to identify the constant); the second proof of (b) (Prop. 6.2) and §6 also use the
proof of its Lemma 4.1 (§4.2–4.4);
Gaussian isoperimetry (Borell 1975; Sudakov–Tsirelson 1974), quoted in the proof of Theorem 4.6 (§4.5);
the transversality theorem and Alexander duality (§5); classical facts on spherical harmonics, Legendre polynomials and
$J_0$ (§1.2), each with a reference; for Remark 6.3 only, the on-diagonal heat kernel bound on $S^2$, Khasminskii's lemma
and the Feynman–Kac representation.
From the verified file `targets/trig-lower-tail/blind_reconstruction_A.md` (audited VALID in
`targets/trig-lower-tail/AUDIT.md`) I use its Lemmas 2–5 on stable sublevel counts verbatim; §4.1 explains why their proofs
are local to a closed Euclidean square and therefore apply in a chart of $S^2$.

---

## 1. Setting, notation, classical facts

### 1.1 The operator and the clusters
$L^2=L^2(S^2,dA)$, $\langle u,v\rangle=\int_{S^2}uv\,dA$, $\|\cdot\|$ the $L^2$ norm, $\|\cdot\|_\infty$ the sup norm.
$P_V=-\Delta+V$ with domain $H^2(S^2)$ is self-adjoint with compact resolvent; it has an orthonormal basis of real
eigenfunctions, which are $C^\infty$ by elliptic regularity. $\lambda_0\le\lambda_1\le\dots$ denote its eigenvalues with
multiplicity.

### 1.2 Spherical harmonics, Legendre polynomials, $J_0$
- **(SH1)** $L^2=\bigoplus_{k\ge0}H_k$ (orthogonal), $H_k$ = restrictions to $S^2$ of homogeneous harmonic polynomials of
  degree $k$ on $\mathbb R^3$, $\dim H_k=2k+1$, $-\Delta=k(k+1)$ on $H_k$. $\Pi_k$ is the orthogonal projection onto $H_k$; it
  commutes with $\Delta$. [Stein–Weiss, *Introduction to Fourier analysis on Euclidean spaces*, Ch. IV §2.]
- **(SH2)** $\Pi_k(x,y)=\sigma_k^2P_k(x\cdot y)$ with $\sigma_k^2:=\frac{2k+1}{4\pi}$ (addition theorem; Stein–Weiss Ch. IV §2;
  Müller, *Spherical harmonics*, LNM 17, Thm. 2). In particular $\Pi_k(x,x)=\sigma_k^2$ (this also follows from rotation
  invariance: $x\mapsto\Pi_k(x,x)$ is constant with integral $\dim H_k$), so for $Y\in H_k$,
  $|Y(x)|=|\langle\Pi_k(x,\cdot),Y\rangle|\le\sigma_k\|Y\|$.
- **(SH3)** If $p$ is a polynomial on $\mathbb R^3$ of degree $\le d$, then $p|_{S^2}\in\bigoplus_{i\le d}H_i$. (Every
  homogeneous $p$ of degree $d$ is $h_d+|x|^2h_{d-2}+|x|^4h_{d-4}+\dots$ with $h_j$ homogeneous harmonic of degree $j$;
  Stein–Weiss Ch. IV, Thm. 2.1 and its corollary.)
- **(SH4)** $P_n(t)=\sum_{m=0}^{n}\frac{(-n)_m(n+1)_m}{(m!)^2}\bigl(\frac{1-t}2\bigr)^m$ (hypergeometric form
  $P_n(t)={}_2F_1(-n,n+1;1;\frac{1-t}2)$; Szegő, *Orthogonal polynomials*, (4.21.2) with $\alpha=\beta=0$). Check: $n=1$ gives
  $1-(1-t)=t$; $n=2$ gives $1-3(1-t)+\frac32(1-t)^2=\frac{3t^2-1}2$.
- **(SH5)** $J_0(z)=\sum_{m\ge0}\frac{(-1)^m(z/2)^{2m}}{(m!)^2}$, so $J_0(\sqrt s)=F_\infty(s):=\sum_{m\ge0}\frac{(-1)^m(s/4)^m}{(m!)^2}$, an entire
  function of $s$; and $J_0(|y|)=\frac1{2\pi}\int_0^{2\pi}e^{i|y|\cos\theta}d\theta=\int_{S^1}e^{iy\cdot\omega}d\sigma(\omega)$, $\sigma$ the
  uniform probability measure on the unit circle.

### 1.3 Rotation fields and $C^r$ norms
$X_a(p):=e_a\times p$ ($a=1,2,3$), i.e. $X_1=x_2\partial_3-x_3\partial_2$, $X_2=x_3\partial_1-x_1\partial_3$,
$X_3=x_1\partial_2-x_2\partial_1$. They are tangent to $S^2$ and generate rotations.
- **(R1)** Each $X_a$ is divergence free on $S^2$ (rotations preserve area), so $\langle X_au,v\rangle=-\langle u,X_av\rangle$.
- **(R2)** $X_a$ commutes with the Laplacian of $\mathbb R^3$ and preserves homogeneity degree, hence maps $H_k$ into $H_k$.
- **(R3)** $X_1^2+X_2^2+X_3^2=\Delta$ on $S^2$. (On $\mathbb R^3$, $\sum_a X_a^2=|x|^2\Delta_{\mathbb R^3}-E^2-E$ with
  $E=\sum x_i\partial_i$; apply it to the $0$-homogeneous extension of $u$, for which $E=0$ and $\Delta_{\mathbb R^3}=\Delta_{S^2}$ on
  $|x|=1$.)
- **(R4)** For $Y\in H_k$: $\sum_a\|X_aY\|^2=-\langle\Delta Y,Y\rangle=k(k+1)\|Y\|^2$ by (R1), (R3). Hence for a word
  $W=X_{a_1}\cdots X_{a_s}$ of length $|W|=s$ (the empty word is the identity), (R2) gives
  $\|WY\|\le(k(k+1))^{s/2}\|Y\|$ and, with (SH2), $\|WY\|_\infty\le\sigma_k(k(k+1))^{s/2}\|Y\|$.
- **(R5)** For $p\in S^2$ and $v\in T_pS^2=p^\perp$: $v=(p\times v)\times p=\sum_a(p\times v)_a\,X_a(p)$, so the directional
  derivative is $D_vu(p)=\sum_a(p\times v)_a(X_au)(p)$.

$\mathcal W_r$ is the set of words of length $\le r$. For a function $K(x,y)$ on $S^2\times S^2$, $W_xW'_yK$ means $W$ acting
in $x$ and $W'$ in $y$.

### 1.4 Projection charts
For an orthonormal triple $(x;e_1,e_2)$ (call $e=(e_1,e_2)$ a frame at $x$) put
$$\Phi_{x,e}(w)=\sqrt{1-|w|^2}\,x+w_1e_1+w_2e_2,\qquad |w|<1 .$$
It is a diffeomorphism of the open unit disc onto the open hemisphere $\{p\cdot x>0\}$ (inverse $p\mapsto(p\cdot e_1,p\cdot e_2)$),
$D\Phi_{x,e}(0)=[e_1\ e_2]$ is an isometry, and the area element is $(1-|w|^2)^{-1/2}\ge1$. Moreover
$\Phi_{x,e}=O\circ\Phi_0$ with $\Phi_0:=\Phi_{e_3,(e_1,e_2)}$ and $O$ the orthogonal matrix with columns $(e_1,e_2,x)$; hence
$\Phi_{x,e}(w)\cdot\Phi_{x,e}(w')=\Phi_0(w)\cdot\Phi_0(w')$.

**Lemma 1.1 (chart derivatives).** (i) For every $r$ there is $C_r$ such that for every frame $(x,e)$, every
$u\in C^r(S^2)$, $|w|\le\frac12$ and $|\alpha|\le r$:
$|\partial^\alpha_w(u\circ\Phi_{x,e})(w)|\le C_r\max_{W\in\mathcal W_{|\alpha|}}|(Wu)(\Phi_{x,e}(w))|$. The same holds for functions
of two variables, $|\partial^\alpha_w\partial^\beta_{w'}K(\Phi_{x,e}(w),\Phi_{x',e'}(w'))|\le C_r^2\max_{W\in\mathcal W_{|\alpha|},W'\in\mathcal W_{|\beta|}}|W_xW'_yK|$.
(ii) For a $C^2$ chart $\pi:U\to S^2$ ($U\subset\mathbb R^2$ open) and a compact $Q\subset U$ there is $C(\pi,Q)$ with the same
bound for $|\alpha|\le2$, $w\in Q$.

*Proof.* By (R5), $\partial_{w_i}(u\circ\pi)(w)=\sum_ac^\pi_{ia}(w)(X_au)(\pi(w))$ with $c^\pi_{ia}(w)=(\pi(w)\times\partial_i\pi(w))_a$.
Iterating, $\partial^\alpha(u\circ\pi)=\sum_{W\in\mathcal W_{|\alpha|}}c_{\alpha,W}(w)(Wu)(\pi(w))$ where the $c_{\alpha,W}$ are polynomials
in the $c^\pi_{ia}$ and their derivatives of order $<|\alpha|$. For (ii), $\pi\in C^2$ makes $c^\pi_{ia}\in C^1$, enough for
$|\alpha|\le2$, and continuity on the compact $Q$ bounds the coefficients. For (i), $\Phi_{x,e}\times\partial_i\Phi_{x,e}=
(\det O)\,O(\Phi_0\times\partial_i\Phi_0)$, so all $w$-derivatives of $c^{\Phi_{x,e}}_{ia}$ on $|w|\le\frac12$ are bounded by those
of $\Phi_0$, independently of $(x,e)$. Two variables: apply the one-variable statement in each variable. ∎

### 1.5 The random plane wave
$F$ denotes the centred stationary Gaussian field on $\mathbb R^2$ with $\mathbb E F(u)F(v)=J_0(|u-v|)$ (random plane wave,
RPW). By (SH5), in the convention $k(x)=\int e^{2\pi i x\cdot\lambda}d\rho(\lambda)$ of NS16 its spectral measure $\rho$ is the
uniform probability measure on the circle of radius $1/2\pi$: compact support, so $(\rho1)$ $\int|\lambda|^4d\rho<\infty$; no atoms
$(\rho2)$; not supported on a line $(\rho3)$; and $(\rho4)$ holds by NS16 §1.1.2 ("if $\mathrm{spt}(\rho)$ is a sphere in
$\mathbb R^m$ centered at the origin then $(\rho4)$ is still satisfied"). $\nu_{\rm RPW}>0$ is the constant of NS16 Theorem 1
for $F$. The 1-jet: $\mathbb E\,\partial_iF(0)\partial_jF(0)=-\partial_i\partial_jJ_0(|z|)|_{z=0}=\frac12\delta_{ij}$ and
$\mathbb E F(0)\partial_iF(0)=0$, so $(F(0),\nabla F(0))\sim N(0,\mathrm{diag}(1,\frac12,\frac12))$.

---

## 2. Step 1: kernel comparison (full proofs)

Throughout, $n>v_\infty$; further lower bounds on $n$, each depending only on $V$ (and on the indicated parameters), are
introduced as needed. $\Pi^V:=\Pi^V_n$, $\Pi^0:=\Pi_n$, $D:=\Pi^V-\Pi^0$, $\sigma_n^2=\frac{2n+1}{4\pi}$.

### Lemma 2.1 (clusters)
For $n>v_\infty$, the eigenvalues of $P_V$ in $I_n$ are exactly $\lambda_i$, $n^2\le i\le n^2+2n$; they satisfy
$|\lambda_i-n(n+1)|\le v_\infty$, and every other eigenvalue $\lambda$ satisfies $|\lambda-n(n+1)|\ge2n-v_\infty>n$.

*Proof.* As quadratic forms $-\Delta-v_\infty\le P_V\le-\Delta+v_\infty$, so by min–max $|\lambda_i-\lambda_i^0|\le v_\infty$, where
$\lambda^0_i=k(k+1)$ for $k^2\le i\le k^2+2k$ (SH1). For $k\ne n$, $|k(k+1)-n(n+1)|=|k-n|(k+n+1)\ge2n$: for $k>n$ since
$k+n+1\ge2n$, and for $0\le k<n$ since $(n-k)(n+k+1)$ is concave in $k$ with values $n(n+1)\ge 2n$ at $k=0$ and $2n$ at
$k=n-1$. Hence eigenvalues from other blocks are at distance $\ge2n-v_\infty>n$, and those of block $n$ at distance
$\le v_\infty<n$. ∎

So $H_n^V$ has dimension $2n+1$; $A_n:=(P_V-n(n+1))|_{H_n^V}$ is self-adjoint on $H_n^V$ with $\|A_n\|\le v_\infty$.

### Lemma 2.2 (operator norm)
(i) $\|(1-\Pi^0)\Pi^V\|\le v_\infty/n$; (ii) $\|(1-\Pi^V)\Pi^0\|\le v_\infty/(2n-v_\infty)\le v_\infty/n$; (iii)
$\|\Pi^V-\Pi^0\|\le v_\infty/n$.

*Proof.* (i) For $\psi\in H_n^V$ (smooth): $(-\Delta-n(n+1))\psi=A_n\psi-V\psi$ has norm $\le2v_\infty\|\psi\|$, while by (SH1)
$\|(-\Delta-n(n+1))\psi\|^2=\sum_k(k(k+1)-n(n+1))^2\|\Pi_k\psi\|^2\ge(2n)^2\|(1-\Pi^0)\psi\|^2$ (Lemma 2.1's computation).
(ii) For $Y\in H_n$: $(P_V-n(n+1))Y=VY$ has norm $\le v_\infty\|Y\|$; expanding in an orthonormal eigenbasis $(\phi_i)$ of $P_V$,
$\|(P_V-n(n+1))Y\|^2=\sum_i(\lambda_i-n(n+1))^2|\langle Y,\phi_i\rangle|^2\ge(2n-v_\infty)^2\|(1-\Pi^V)Y\|^2$ by Lemma 2.1.
(iii) For orthogonal projections $P,Q$: $(P-Q)u=P(1-Q)u-(1-P)Qu$ is an orthogonal sum, so
$\|(P-Q)u\|^2\le\|P(1-Q)\|^2\|(1-Q)u\|^2+\|(1-P)Q\|^2\|Qu\|^2\le\max(\|P(1-Q)\|,\|(1-P)Q\|)^2\|u\|^2$. With $P=\Pi^V$, $Q=\Pi^0$:
$\|\Pi^V(1-\Pi^0)\|=\|(1-\Pi^0)\Pi^V\|$ (adjoints). ∎

### Lemma 2.3 (multiplication by $V$ is band-dominated)
Let $V_\ell:=\Pi_\ell V$. (i) For every $M\ge0$ there is $C_M(V)$ with $\|V_\ell\|_\infty\le C_M(1+\ell)^{-M}$; $\sum_\ell V_\ell=V$
uniformly. (ii) $\Pi_kM_{V_\ell}\Pi_j=0$ if $|k-j|>\ell$ ($M_g$ = multiplication by $g$). (iii)
$\|\Pi_kM_V\Pi_j\|\le v(|k-j|):=\sum_{\ell\ge|k-j|}\|V_\ell\|_\infty\le C'_M(1+|k-j|)^{-M}$ for every $M$.

*Proof.* (i) For $\ell\ge1$, $s\in\mathbb N$: $V_\ell=(\ell(\ell+1))^{-s}\Pi_\ell(-\Delta)^sV$ (self-adjointness of $\Pi_\ell$ and
(SH1)), so by (SH2) $\|V_\ell\|_\infty\le\sigma_\ell(\ell(\ell+1))^{-s}\|\Delta^sV\|$; take $2s-\frac12\ge M$. The series converges
absolutely in sup norm and to $V$ in $L^2$, hence uniformly to $V$. (ii) $V_\ell Y$ for $Y\in H_j$ is the restriction of a
product of homogeneous polynomials of degrees $\ell$ and $j$, so lies in $\bigoplus_{i\le\ell+j}H_i$ by (SH3); this is
orthogonal to $H_k$ if $k>\ell+j$. If $j>k+\ell$ use $\langle V_\ell Y,Z\rangle=\langle Y,V_\ell Z\rangle$. (iii)
$M_V=\sum_\ell M_{V_\ell}$ in operator norm, and by (ii) only $\ell\ge|k-j|$ contribute; finally
$\sum_{\ell\ge m}C_{M+2}(1+\ell)^{-M-2}\le2C_{M+2}(1+m)^{-M}$. ∎

### Lemma 2.4 (degree localisation)
For every $M\ge0$ there are $C_M=C_M(V)$ and $n_M=n_M(V)$ such that for $n\ge n_M$ and $k\ne n$:
$$a_k:=\|\Pi_k\Pi^V\|\le C_M\,n^{-1}(1+|k-n|)^{-M}.$$

*Proof.* Let $\psi\in H_n^V$. Applying $\Pi_k$ to $(-\Delta-n(n+1))\psi=A_n\psi-V\psi$ and using
$\Pi_k(V\psi)=\sum_j\Pi_kM_V\Pi_j\psi$ ($\psi=\sum_j\Pi_j\psi$ in $L^2$, $M_V$ bounded):
$$(k(k+1)-n(n+1))\Pi_k\psi=\Pi_kA_n\psi-\sum_j\Pi_kM_V\Pi_j\psi .$$
Here $A_n\psi\in H_n^V$ with $\|A_n\psi\|\le v_\infty\|\psi\|$, so $\|\Pi_kA_n\psi\|\le a_kv_\infty\|\psi\|$, and
$\|\Pi_kM_V\Pi_j\psi\|=\|\Pi_kM_V\Pi_j\cdot\Pi_j\Pi^V\psi\|\le v(|k-j|)a_j\|\psi\|$. Taking the sup over $\|\psi\|\le1$,
$$|k(k+1)-n(n+1)|\,a_k\le v_\infty a_k+\sum_jv(|k-j|)a_j .$$
For $k\ne n$, $|k(k+1)-n(n+1)|\ge|k-n|(n+1)$, and if $n+1\ge2v_\infty$ then $|k-n|(n+1)-v_\infty\ge|k-n|(n+1)/2$, so
$$a_k\le\frac{2}{(n+1)|k-n|}\sum_jv(|k-j|)a_j\qquad(k\ne n).\tag{2.1}$$
Put $b_k:=(1+|k-n|)^Ma_k$. By Peetre's inequality $1+|k-n|\le(1+|k-j|)(1+|j-n|)$ and Lemma 2.3(iii) with $M+2$,
$(1+|k-n|)^Mv(|k-j|)a_j\le C'_{M+2}(1+|k-j|)^{-2}b_j$; since $\sum_j(1+|k-j|)^{-2}<1+2(\pi^2/6-1)<3$, (2.1) gives
$$b_k\le\frac{6C'_{M+2}}{n+1}\sup_jb_j\qquad(k\ne n).$$
$\sup_jb_j<\infty$: $a_j\le\|\Pi_j\Pi^V\|_{HS}=(\sum_i\|\Pi_j\psi_i\|^2)^{1/2}$ over an orthonormal basis $(\psi_i)$ of $H_n^V$, and
$\|\Pi_j\psi_i\|\le(j(j+1))^{-s}\|\Delta^s\psi_i\|$ for every $s$ (smooth $\psi_i$). With $S:=\sup_{k\ne n}b_k$ and $b_n=a_n\le1$:
$S\le\frac{6C'_{M+2}}{n+1}(1+S)$, so $S\le\frac{12C'_{M+2}}{n+1}$ once $n+1\ge12C'_{M+2}$. Take $C_M=12C'_{M+2}$ and
$n_M=\max(2v_\infty,12C'_{M+2})$. ∎

### Proposition 2.5 ($C^r$ kernel comparison, uniform on $S^2\times S^2$)
For every $r\ge0$ there are $C_r=C_r(V)$ and $n_r'=n_r'(V)$ such that for $n\ge n_r'$, all $W,W'\in\mathcal W_r$ and all
$x,y\in S^2$:
$$|W_xW'_y(\Pi^V_n-\Pi_n)(x,y)|\le C_r\,n^{|W|+|W'|}.$$
In particular $|\Pi^V_n(x,x)-\sigma_n^2|\le C_0$. By Lemma 1.1(i) the same bound holds for the coordinate derivatives
$\partial^\alpha_w\partial^\beta_{w'}$ ($|\alpha|,|\beta|\le r$) of $D(\Phi_{x,e}(w),\Phi_{x',e'}(w'))$ on $|w|,|w'|\le\frac12$, uniformly in the
frames.

*Proof.* *Expansion.* For an orthonormal basis $(\psi_i)$ of $H_n^V$, $\Pi^V(x,y)=\sum_i\psi_i(x)\psi_i(y)$, and each
$\psi_i=\sum_k\Pi_k\psi_i$ with $\sum_k\|W\Pi_k\psi_i\|_\infty\le\sum_k\sigma_k(k(k+1))^{|W|/2}(k(k+1))^{-s}\|\Delta^s\psi_i\|<\infty$ (R4), so
the expansion converges in every $C^r$. Hence
$W_xW'_yD(x,y)=\sum_{k,l}W_xW'_yD_{kl}(x,y)$, absolutely, where $D_{kl}:=\Pi_kD\Pi_l$ has kernel
$\sum_i(\Pi_k\psi_i)(x)(\Pi_l\psi_i)(y)-\delta_{kn}\delta_{ln}\Pi_n(x,y)$.

*Each term.* $W_xW'_yD_{kl}(x,y)=\langle W_x\Pi_k(x,\cdot),\,D\,W'_y\Pi_l(\cdot,y)\rangle$. Writing $\Pi_k(x,z)=\sum_mY_m(x)Y_m(z)$ (orthonormal
basis of $H_k$), $W_x\Pi_k(x,\cdot)=\sum_m(WY_m)(x)Y_m\in H_k$ has norm $\sup_{Y\in H_k,\|Y\|\le1}|WY(x)|\le g_{|W|}(k):=\sigma_k(k(k+1))^{|W|/2}$
by (R4). Therefore $|W_xW'_yD_{kl}(x,y)|\le d_{kl}\,g_{|W|}(k)\,g_{|W'|}(l)$ with $d_{kl}:=\|\Pi_kD\Pi_l\|$.

*The matrix $d_{kl}$.* If $k,l\ne n$: $\Pi_kD\Pi_l=(\Pi_k\Pi^V)(\Pi_l\Pi^V)^*$, so $d_{kl}\le a_ka_l$. If $k=n\ne l$:
$\Pi_nD\Pi_l=\Pi_n\Pi^V\Pi_l$, so $d_{nl}\le a_l$; symmetrically $d_{kn}\le a_k$. If $k=l=n$:
$\Pi_nD\Pi_n=-((1-\Pi^V)\Pi_n)^*((1-\Pi^V)\Pi_n)$, so $d_{nn}\le v_\infty^2/n^2$ (Lemma 2.2(ii)). With Lemma 2.4 (and $a_k\le1$):
$$d_{kl}\le C''_M\,n^{-1}(1+|k-n|)^{-M}(1+|l-n|)^{-M}\quad\text{for all }k,l,\qquad C''_M:=\max(C_M,C_M^2,v_\infty^2).$$

*Summation.* $g_s(k)\le(k+1)^{s+1/2}\le(n+1)^{s+1/2}(1+|k-n|)^{s+1/2}$. Taking $M=r+3$,
$\sum_k(1+|k-n|)^{-M}g_s(k)\le3(n+1)^{s+1/2}$ for $s\le r$. Hence
$|W_xW'_yD(x,y)|\le9C''_Mn^{-1}(n+1)^{|W|+|W'|+1}\le9\cdot2^{|W|+|W'|+1}C''_M\,n^{|W|+|W'|}$, for $n\ge n'_r:=n_{r+3}$. ∎

*Comparison.* For $V=0$, $|W_xW'_y\Pi_n(x,y)|=|\langle W_x\Pi_n(x,\cdot),W'_y\Pi_n(\cdot,y)\rangle|\le\sigma_n^2(n(n+1))^{(|W|+|W'|)/2}$, with
equality order attained (e.g. $W=W'=\emptyset$ on the diagonal); Prop. 2.5 is a gain of one power of $n$.

### Proposition 2.6 (the Legendre identity)
For all $p,q\in S^2$ and $n\ge1$: $P_n(p\cdot q)=F_n(n^2|p-q|^2)$, where
$$F_n(s)=\sum_{m=0}^n(-1)^m\gamma_{n,m}\frac{(s/4)^m}{(m!)^2},\qquad\gamma_{n,m}=\prod_{i=0}^{m-1}\Bigl(1+\frac1n-\frac{i(i+1)}{n^2}\Bigr).$$
For every $S>0$ there is $C(S)$ with $\sup_{|s|\le S}|F_n(s)-F_\infty(s)|\le C(S)/n$ ($s\in\mathbb C$), and then by Cauchy's
estimates $\sup_{|s|\le S}|F^{(j)}_n(s)-F^{(j)}_\infty(s)|\le j!\,S^{-j}C(2S)/n$.

*Proof.* $(-n)_m(n+1)_m=(-1)^m\prod_{i<m}(n-i)(n+1+i)=(-1)^m\prod_{i<m}(n(n+1)-i(i+1))=(-1)^mn^{2m}\gamma_{n,m}$, and
$\frac{1-p\cdot q}2=\frac{|p-q|^2}4$ for unit vectors; insert in (SH4). Each factor of $\gamma_{n,m}$ equals $(n-i)(n+1+i)/n^2\in[0,\frac94]$
for $i\le n$ (AM–GM), and $\gamma_{n,m}=0$ for $m>n$ (factor $i=n$), so $|\gamma_{n,m}|\le(9/4)^m$ for all $m$. For
$m\le n^{1/3}$ the factors are $1+z_i$ with $|z_i|\le\frac1n+\frac{m^2}{n^2}\le\frac2n$, so
$|\gamma_{n,m}-1|\le e^{\sum|z_i|}-1\le e^2\cdot2m/n$. Hence for $|s|\le S$:
$|F_n(s)-F_\infty(s)|\le\frac{2e^2}n\sum_mm\frac{(S/4)^m}{(m!)^2}+2\sum_{m>n^{1/3}}\frac{(9S/16)^m}{(m!)^2}$, and the last sum decays faster than any
power of $n$. ∎

### Proposition 2.7 (local limit with a rate)
Let $r\ge0$, $R\ge1$. Define, for a frame $(x,e)$ and $|u|,|v|\le R<n/2$,
$$r_n^{x,e}(u,v):=\sigma_n^{-2}\Pi_n^V\bigl(\Phi_{x,e}(\tfrac un),\Phi_{x,e}(\tfrac vn)\bigr),\qquad
k_n^{x,e}(u,v):=K_n\bigl(\Phi_{x,e}(\tfrac un),\Phi_{x,e}(\tfrac vn)\bigr),$$
with $K_n(p,q):=\Pi^V_n(p,q)/\sqrt{\Pi^V_n(p,p)\Pi^V_n(q,q)}$ (defined once $\sigma_n^2\ge2C_0$). There are $C=C(r,R,V)$ and
$n_*=n_*(r,R,V)$ such that for $n\ge n_*$ and all frames,
$$\|r_n^{x,e}-J_0(|u-v|)\|_{C^r(\bar B_R\times\bar B_R)}+\|k_n^{x,e}-J_0(|u-v|)\|_{C^r(\bar B_R\times\bar B_R)}\le\frac Cn .$$
Moreover, for every $C^1$ chart $\pi:U\to S^2$, $w\in U$, and $u,v\in\mathbb R^2$:
$K_n(\pi(w+\frac un),\pi(w+\frac vn))\to J_0(|D\pi(w)(u-v)|)$ as $n\to\infty$, uniformly for $u,v$ in compacts.

*Proof.* *The $V=0$ part.* $\sigma_n^{-2}\Pi_n(p,q)=P_n(p\cdot q)=F_n(n^2|p-q|^2)$ (SH2, Prop. 2.6). In the chart,
$n^2|\Phi_{x,e}(\frac un)-\Phi_{x,e}(\frac vn)|^2=Q_n(u,v):=n^2|\Phi_0(\frac un)-\Phi_0(\frac vn)|^2=|u-v|^2+q_n(u,v)$ with
$q_n=n^2(s(|u|^2/n^2)-s(|v|^2/n^2))^2$, $s(t)=\sqrt{1-t}$. Writing $s(\tau_1)-s(\tau_2)=(\tau_1-\tau_2)\mu(\tau_1,\tau_2)$,
$\mu=\int_0^1s'(\tau_2+\theta(\tau_1-\tau_2))d\theta$ smooth on $[0,\frac14]^2$:
$q_n=n^{-2}(|u|^2-|v|^2)^2\mu(|u|^2/n^2,|v|^2/n^2)^2$, so $\|q_n\|_{C^r(\bar B_R^2)}\le C(r,R)n^{-2}$ and $q_n\ge0$. With
$S:=4R^2+1$, $Q_n$ and $|u-v|^2$ take values in $[0,S]$ for $n\ge n(R)$. By Faà di Bruno,
$\|(F_n-F_\infty)\circ Q_n\|_{C^r}\le C_r\max_{j\le r}\sup_{[0,S]}|F_n^{(j)}-F^{(j)}_\infty|(1+\|Q_n\|_{C^r})^r\le C/n$ (Prop. 2.6), and
$F_\infty\circ Q_n-F_\infty(|u-v|^2)=q_n\int_0^1F'_\infty(|u-v|^2+\theta q_n)d\theta$ has $C^r$ norm $\le Cn^{-2}$. So
$\|P_n(\Phi(\frac un)\cdot\Phi(\frac vn))-J_0(|u-v|)\|_{C^r}\le C/n$.

*The perturbation.* $r^{x,e}_n=P_n(\Phi(\frac un)\cdot\Phi(\frac vn))+\sigma_n^{-2}D(\Phi(\frac un),\Phi(\frac vn))$. By the chain rule
$\partial^\alpha_u\partial^\beta_v[D(\Phi(\frac un),\Phi(\frac vn))]=n^{-|\alpha|-|\beta|}(\partial^\alpha_w\partial^\beta_{w'}D(\Phi(w),\Phi(w')))|_{w=u/n,w'=v/n}$, which is
$\le C n^{-|\alpha|-|\beta|}n^{|\alpha|+|\beta|}$ by Prop. 2.5 and Lemma 1.1(i). Since $\sigma_n^{-2}\le4\pi/(2n)$, the second term is $O(1/n)$
in $C^r$. *Normalisation.* $r^{x,e}_n(u,u)=1+\epsilon_n(u)$ with $\epsilon_n(u)=\sigma_n^{-2}D(\Phi(\frac un),\Phi(\frac un))$; as
before $\|\epsilon_n\|_{C^r(\bar B_R)}\le C/n$. Then $k_n^{x,e}=r_n^{x,e}(u,v)(1+\epsilon_n(u))^{-1/2}(1+\epsilon_n(v))^{-1/2}$ and
$t\mapsto(1+t)^{-1/2}$ is smooth on $|t|\le\frac12$, so $\|k_n^{x,e}-r_n^{x,e}\|_{C^r}\le C/n$ ($r_n^{x,e}$ is bounded in
$C^r$). All constants are independent of the frame (Lemma 1.1(i), Prop. 2.5).

*General charts.* $|K_n(p,q)-P_n(p\cdot q)|\le C/n$ uniformly on $S^2\times S^2$ (the $r=0$ case of the two previous steps, which
did not use the chart), and $P_n(p\cdot q)=F_n(n^2|p-q|^2)$. For $p=\pi(w+\frac un)$, $q=\pi(w+\frac vn)$,
$n^2|p-q|^2\to|D\pi(w)(u-v)|^2$ locally uniformly ($\pi\in C^1$), $F_n\to F_\infty$ locally uniformly, and
$F_\infty(|D\pi(w)(u-v)|^2)=J_0(|D\pi(w)(u-v)|)$. ∎

**Remark 2.8.** For $V=0$ the rate $1/n$ is attained: $F_n(s)-F_\infty(s)=\frac1n sF_\infty'(s)+O(n^{-2})$ on compacts (from
$\gamma_{n,m}=1+\frac mn+O(m^3/n^2)$), an artefact of rescaling by $n$ rather than $\sqrt{n(n+1)}$. For $V\ne0$ the bound
$\sigma_n^{-2}D=O(1/n)$ is what Prop. 2.5 gives; I do not claim it is sharp. Nothing below needs a rate.

---

## 3. Part (a): the law of large numbers

### 3.1 What is used from NS16 (arXiv:1507.02017), with the exact definitions
- *Parametric Gaussian ensemble* (NS16 Def. 1): a family $(f_L)$ of continuous Gaussian functions on $U\subset\mathbb R^m$ open
  (or on an $m$-manifold $X$ without boundary) indexed by a countable set of numbers $L\ge1$ accumulating only at $+\infty$.
  All ensembles are assumed *normalised*, $K_L(x,x)=\mathbb E f_L(x)^2=1$ (NS16 §1.2.2: if $K(x,x)>0$ one replaces $f$ by
  $f/\sqrt{K(x,x)}$, "without affecting the zero set $Z(f)$ in any way").
- *Scaled kernels and translation-invariant limits* (NS16 Def. 2): $K_{x,L}(u,v)=K_L(x+\frac uL,x+\frac vL)$; they have a
  translation-invariant limit at $x$ if there is a continuous $k_x:\mathbb R^m\to\mathbb R$ with $K_{x,L}(u,v)\to k_x(u-v)$ for
  each $u,v$; $\rho_x$ is the spectral measure of $k_x$.
- For $g\in C^{k,k}(U\times U)$, a compact $Q\subset U$: $\|g\|_{L,Q,k}=\max_{|\alpha|,|\beta|\le k}\max_{x,y\in Q}L^{-(|\alpha|+|\beta|)}|\partial^\alpha_x\partial^\beta_yg(x,y)|$.
- *Locally uniformly non-degenerate* (NS16 Def. 3): $K_L\in C^{1,1}(U\times U)$ and for every compact $Q\subset U$,
  $\liminf_{L\to\infty}\inf_{x\in Q}\det C_{x,L}>0$, where $C_{x,L}(i,j)=L^{-2}\partial_{x_i}\partial_{y_j}K_L(x,y)|_{y=x}$.
- *Locally uniformly controllable* (NS16 Def. 4): locally uniformly non-degenerate and $\limsup_{L\to\infty}\|K_L\|_{L,Q,2}<\infty$ for
  every compact $Q\subset U$.
- *Tame on $U$* (NS16 Def. 5): (i) locally uniformly controllable, and there is a Borel $U'\subset U$ of full Lebesgue measure
  such that for all $x\in U'$: (ii) the scaled kernels $K_{x,L}$ have translation-invariant limits; (iii) $\rho_x$ has no
  atoms. The point intensity is $\bar\nu(x):=\nu(F_x)$, $F_x$ the limiting field (well defined on $U'$ by NS16 Thm. 1).
- *Tame on a manifold* (NS16 Def. 6): $X$ is an $m$-dimensional $C^2$ manifold without boundary covered by countably many
  (open, $C^2$) charts; $(f_L)$ is tame on $X$ if for **every** chart $\pi:U\to X$, $(f_L\circ\pi)$ is tame on $U$.
- *Component counting measure*: a Borel measure $n$ with $\mathrm{spt}(n)\subset Z(f)$ giving mass $1$ to each component of
  $Z(f)$.
- **NS16 Theorem 1** (§1.1): if the spectral measure $\rho$ of a continuous Gaussian translation-invariant $F$ on $\mathbb R^m$
  satisfies $(\rho1)$ $\int|\lambda|^4d\rho<\infty$, $(\rho2)$ no atoms, $(\rho3)$ not supported on a linear hyperplane, then there
  is $\nu\ge0$ such that for every bounded open convex $S\ni0$, $N_S(R;F)/\mathrm{vol}\,S(R)\to\nu$ a.s. and in $L^1$
  ($N_S(R;F)$ = number of components of $Z(F)$ contained in $S(R)=RS$); $\nu>0$ under $(\rho4)$.
- **NS16 Theorem 3** (§1.5): if $(f_L)$ is a tame parametric Gaussian ensemble on $X$, then (i) there is a locally finite Borel
  measure $n_\infty\ge0$ on $X$ such that for every choice of component counting measures $n_L$ of $f_L$ and every
  $\phi\in C_0(X)$, $\lim_{L\to\infty}\mathbb E^*\bigl|L^{-m}\int\phi\,dn_L-\int\phi\,dn_\infty\bigr|=0$; (ii) on $\pi(U)$, $n_\infty=\pi_*(\bar\nu_\pi\,\mathrm{vol})$;
  (iii) if $\mathrm{vol}_X$ is a volume compatible with the smooth structure (for every chart, $\pi_*\mathrm{vol}$ and $\mathrm{vol}_X$ are
  mutually absolutely continuous with continuous Radon–Nikodym densities), then $n_\infty\ll\mathrm{vol}_X$ and there is
  $X'\subset X$ of full $\mathrm{vol}_X$ measure such that for every $x\in X'$ the quantity
  $\mathfrak n(x)=\bar\nu_\pi(\pi^{-1}(x))\frac{d\pi_*\mathrm{vol}}{d\mathrm{vol}_X}(x)$ is well defined and does not depend on the chart
  $\pi$ with $x\in\pi(U)$; and $dn_\infty=\mathfrak n\,d\mathrm{vol}_X$.

I do **not** use the informal "observations" of NS16 §1.4.1 (atlases, preferred charts): tameness is verified below directly
in every $C^2$ chart, as Def. 6 requires.

### 3.2 The ensemble
Let $n_a=n_a(V)$ be such that for $n\ge n_a$ all statements of §2 with $r\le4$ hold and $\sigma_n^2\ge2C_0$, so
$\Pi_n^V(x,x)\ge\sigma_n^2/2>0$ (Prop. 2.5). For $n\ge n_a$ put $f_n:=f_n^V/\sqrt{\Pi^V_n(x,x)}$: a centred Gaussian function
with $C^\infty$ paths and covariance $K_n$ (Prop. 2.7), normalised, with $Z(f_n)=Z(f^V_n)$. The index set
$\{n\in\mathbb N:n\ge n_a\}$ is countable and accumulates only at $\infty$; $m=2$, $L=n$, $X=S^2$ (a $C^\infty$ manifold
covered by finitely many charts).

### 3.3 Tameness in every $C^2$ chart
**Lemma 3.1.** There is $C(V)$ with $|W_pW'_qK_n(p,q)|\le C\,n^{|W|+|W'|}$ for $W,W'\in\mathcal W_2$, $p,q\in S^2$, $n\ge n_a$.

*Proof.* $K_n(p,q)=r(p,q)\rho(p)\rho(q)$ with $r:=\sigma_n^{-2}\Pi^V_n$ and $\rho(p):=r(p,p)^{-1/2}$. First,
$|W_pW'_q\sigma_n^{-2}\Pi_n(p,q)|\le(n(n+1))^{(|W|+|W'|)/2}$ (the comparison after Prop. 2.5) and
$|W_pW'_q\sigma_n^{-2}D(p,q)|\le C n^{|W|+|W'|-1}$ (Prop. 2.5), so $|W_pW'_qr|\le Cn^{|W|+|W'|}$. Next
$r(p,p)=1+\epsilon(p)$, $\epsilon(p)=\sigma_n^{-2}D(p,p)$, $|\epsilon|\le\frac12$; a word $W$ applied to $p\mapsto G(p,p)$ is the sum of the
$2^{|W|}$ terms $(W_1)_x(W_2)_yG|_{(p,p)}$ obtained by distributing the letters, so $|W\epsilon|\le C n^{|W|-1}$, and by the
chain rule $|W\rho|\le Cn^{|W|-1}$ for $1\le|W|\le2$, $|\rho|\le\sqrt2$. The Leibniz rule finishes. ∎

**Lemma 3.2 (gradient covariance).** There is $n_g(V)\ge n_a$ such that for $n\ge n_g$, $p\in S^2$ and $v\in T_pS^2$:
$n^{-2}\,\mathbb E\,(D_vf_n(p))^2\ge\frac14|v|^2$.

*Proof.* For an orthonormal frame $e$ at $p$, $\partial_{u_i}[g(\Phi_{p,e}(\frac un))]|_{u=0}=n^{-1}D_{e_i}g(p)$, so
$n^{-2}\mathbb E[D_{e_i}f_n(p)D_{e_j}f_n(p)]=\partial_{u_i}\partial_{v_j}k_n^{p,e}(0,0)$, which by Prop. 2.7 ($r=2$, $R=1$) equals
$\partial_{u_i}\partial_{v_j}J_0(|u-v|)|_{0}+O(1/n)=\frac12\delta_{ij}+O(1/n)$ uniformly in $(p,e)$ (§1.5). ∎

**Proposition 3.3.** For $n\ge n_g$, $(f_n)$ is tame on $S^2$ in the sense of NS16 Def. 6. For every $C^2$ chart $\pi:U\to S^2$
and every $w\in U$, the translation-invariant limit at $w$ exists with $k_w(z)=J_0(|D\pi(w)z|)$.

*Proof.* Fix a $C^2$ chart $\pi:U\to S^2$ (an injective $C^2$ immersion, homeomorphism onto an open set) and a compact
$Q\subset U$. *Regularity:* $K_n\circ(\pi\times\pi)\in C^{2,2}(U\times U)$ since $K_n\in C^\infty$ and $\pi\in C^2$.
*Controllability bound:* by Lemma 1.1(ii) in each variable and Lemma 3.1,
$|\partial^\alpha_w\partial^\beta_{w'}K_n(\pi(w),\pi(w'))|\le C(\pi,Q)\,n^{|\alpha|+|\beta|}$ for $|\alpha|,|\beta|\le2$, $w,w'\in Q$, i.e.
$\sup_n\|K_n\circ(\pi\times\pi)\|_{n,Q,2}<\infty$. *Non-degeneracy:* by the first-order chain rule,
$C_{w,n}(i,j)=n^{-2}\mathbb E[D_{\partial_i\pi(w)}f_n(p)\,D_{\partial_j\pi(w)}f_n(p)]$ with $p=\pi(w)$, so by Lemma 3.2
$C_{w,n}\ge\frac14D\pi(w)^TD\pi(w)$ as quadratic forms and $\det C_{w,n}\ge\frac1{16}\det(D\pi(w)^TD\pi(w))\ge c(\pi,Q)>0$ on $Q$
(continuous positive Gram determinant of an immersion). *(ii):* by Prop. 2.7 (general charts), for **every** $w\in U$ (take
$U'=U$) and all $u,v$, $K_n(\pi(w+\frac un),\pi(w+\frac vn))\to k_w(u-v)$, $k_w(z)=J_0(|D\pi(w)z|)$, continuous. *(iii):* with
$G_w:=(D\pi(w)^TD\pi(w))^{1/2}$ (invertible), $|D\pi(w)z|=|G_wz|$ and by (SH5)
$k_w(z)=\int_{S^1}e^{iG_wz\cdot\omega}d\sigma(\omega)=\int e^{2\pi iz\cdot\lambda}d\rho_w(\lambda)$ with $\rho_w$ the image of $\sigma$ under the injective
map $\omega\mapsto G_w\omega/2\pi$; it has no atoms. ∎

### 3.4 Conclusion and identification of the constant
**Theorem 3.4 (= Theorem 1(a)).** For every $V\in C^\infty(S^2;\mathbb R)$,
$\mathbb E\bigl|N(f_n^V)/n^2-4\pi\nu_{\rm RPW}\bigr|\to0$, and $4\pi\nu_{\rm RPW}=a$. Hence $\mathbb E|N(f_n^V)/n^2-a|\to0$ and
$N(f_n^V)/\lambda\to a$ in probability, $\lambda=n(n+1)$.

*Proof.* Apply NS16 Thm. 3(i) to $(f_n)_{n\ge n_g}$ (tame by Prop. 3.3) with $\phi\equiv1\in C_0(S^2)$ and $n_n$ = one unit point mass
on each component of $Z(f_n)$ (any choice on the null event $N=\infty$): $\int1\,dn_n=N(f_n)=N(f_n^V)$, so
$\mathbb E^*|N(f^V_n)/n^2-n_\infty(S^2)|\to0$. By §5 (Lemma 5.1) $N(f^V_n)$ is a random variable for large $n$, so $\mathbb E^*=\mathbb E$.
Apply Thm. 3(iii) with $\mathrm{vol}_X$ = area (in a chart the density $d\pi_*\mathrm{Leb}/dA=1/J_\pi$ is continuous and positive,
$J_\pi=\det(D\pi^TD\pi)^{1/2}$). For $x\in X'$ use the chart $\pi=\Phi_{x,e}$ on the open unit disc: $\pi^{-1}(x)=0$,
$D\pi(0)$ is an isometry, so $k_0(z)=J_0(|z|)$, the limiting field at $0$ is the RPW and $\bar\nu_\pi(0)=\nu_{\rm RPW}$; and
$\frac{d\pi_*\mathrm{Leb}}{dA}(x)=1/J_\pi(0)=1$. So $\mathfrak n=\nu_{\rm RPW}$ a.e. and $n_\infty(S^2)=4\pi\nu_{\rm RPW}$.
*The constant.* For $V=0$, $f^0_n$ is a positive multiple of the Gaussian spherical harmonic of NS09, whose Theorem 1.1 reads:
"There exists a constant $a>0$ such that, for every $\varepsilon>0$, we have $\mathbb P\{|N(f)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)n}$."
So $N(f^0_n)/n^2\to a$ in probability, and $\to4\pi\nu_{\rm RPW}$ in $L^1$ by the above; limits in probability are unique, so
$a=4\pi\nu_{\rm RPW}$. Finally $n^2/\lambda\to1$. ∎

**Remarks 3.5.** (1) Only Prop. 2.5 and Prop. 2.7 with $r\le2$ (plus Lemma 1.1) were used; no rate is needed. (2) The proof of
(b) in §4 with zero perturbation gives $\liminf\mathbb E N(f^V_n)/n^2\ge4\pi\nu_{\rm RPW}$ without Theorem 3 (it uses NS16
Theorem 1 only). (3) Nothing changes for the constant: the cluster ensembles for all $V$ have the same local limit (RPW) at
every point, so the same density $\nu_{\rm RPW}$; in particular the limit does not see $V$. (4) Status in the literature: §7.

---

## 4. Part (b): the exponential lower tail

The route is the isoperimetric form of the lower half of the NS09 argument, as in the verified
`targets/trig-lower-tail/blind_reconstruction_A.md` (§2–§4 there). What is new here: there is no translation invariance on
$S^2$ (cells are built by hand, and the mean bound must be uniform over base points), and the band-limitation step is
replaced by a Plancherel–Pólya inequality on $H_n^V$, proved in full.

Notation: $d_n:=2n+1=\dim H_n^V$; fix an orthonormal basis $(\psi_j)$ of $H_n^V$; for $\zeta\in\mathbb R^{d_n}$,
$f[\zeta]:=\sum_j\zeta_j\psi_j$, so $\|f[\zeta]\|=|\zeta|$ and $f_n^V=f[\xi]$, $\xi\sim\gamma_{d_n}$ (standard Gaussian measure).
$Q_T:=(-\frac T2,\frac T2)^2$, $\bar Q_T$ its closure.

### 4.1 Stable counts (deterministic; from the verified reconstruction)
For a bounded open square $Q\subset\mathbb R^2$, $g\in C^1(\bar Q)$ and $\mu>0$: $O^\mu_Q(g)=\{u\in Q:|g(u)|<\mu\}$;
$\mathcal U^\mu_Q(g)$ = the components $U$ of $O^\mu_Q(g)$ with (a) $\bar U\subset Q$, (b) $U\cap Z(g)\neq\emptyset$, (c) $\nabla g\ne0$ on
$\bar U$; $S^\mu_Q(g):=\#\mathcal U^\mu_Q(g)\in\{0,1,\dots,\infty\}$. I use, verbatim, from `blind_reconstruction_A.md`:
- **Lemma 2(i),(ii)** (persistence): if $g\in C^1(\bar Q)$, $U\in\mathcal U^\mu_Q(g)$, $h\in C(\bar U)$ with $|h|<\mu$ on $\partial U$,
  then $g+h\ne0$ on $\partial U$ and $g+h$ has a zero in $U$.
- **Lemma 3** (lower semicontinuity): $S^\mu_Q$ and $\min(S^\mu_Q,M)$ are lower semicontinuous on $C^1(\bar Q)$.
- **Lemma 4** (recovery): if $g\in C^1(\mathbb R^2)$ and $\nabla g\ne0$ on $Z(g)\cap\bar Q$, then $N_Q(g)<\infty$ and $S^\mu_Q(g)=N_Q(g)$ for
  all small $\mu>0$ ($N_Q(g)$ = number of components of $Z(g)$ contained in $Q$).
- **Lemma 5** (no critical zeros): for a stationary Gaussian field $F$ on $\mathbb R^2$ with a $C^{1+\alpha}$ version for some
  $\alpha>2/3$ and $(F(0),\nabla F(0))$ with bounded density, $\mathbb P\{\exists u\in K:F(u)=0,\nabla F(u)=0\}=0$ for compact $K$.

*Why these apply here.* The statements and proofs of Lemmas 2(i)(ii), 3, 4 involve only one fixed bounded open square
$Q\subset\mathbb R^2$ (Lemma 4 also a function on $\mathbb R^2$), never the ambient space $\Omega$ of that file; only the "consequently"
part of its Lemma 2 refers to $\Omega$, and I replace it by Lemma 4.1 below. Lemma 5's proof uses exactly the two listed
properties; the RPW has them: $(\rho1)$ gives a $C^{1+\alpha}$ version for all $\alpha<1$ (NS16 §1.1.1: "Condition $(\rho1)$
guarantees that $F\in C^{2-}(\mathbb R^m)$"), and $(F(0),\nabla F(0))\sim N(0,\mathrm{diag}(1,\frac12,\frac12))$ (§1.5).

**Lemma 4.1 (transfer to a cell of $S^2$).** Let $(x,e)$ be a frame, $T\le n/2$, $\iota(u):=\Phi_{x,e}(u/n)$, $C:=\iota(Q_T)$, and let
$f\in C^1(S^2)$, $h\in C(S^2)$, $\mu>0$ with $\sup_{\iota(\bar Q_T)}|h|<\mu$. Then the number of components of $Z(f+h)\subset S^2$ that
are contained in $C$ is $\ge S^\mu_{Q_T}(f\circ\iota)$.

*Proof.* $\iota$ is a homeomorphism of $\bar Q_T$ onto its (compact) image and a diffeomorphism of $Q_T$ onto the open set
$C$ ($n^{-1}\bar Q_T\subset\{|w|\le\frac1{\sqrt2}\cdot\frac Tn\}\subset\{|w|<1\}$). For $U\in\mathcal U^\mu_{Q_T}(f\circ\iota)$, Lemma 2 with
$g=f\circ\iota$ and $h\circ\iota$ gives a zero $z_U\in U$ of $(f+h)\circ\iota$ and $(f+h)\circ\iota\ne0$ on $\partial U$. The component
$\Gamma_U$ of $Z(f+h)$ through $\iota(z_U)$ misses $\iota(\partial U)=\iota(\bar U)\setminus\iota(U)$, so
$\Gamma_U=(\Gamma_U\cap\iota(U))\sqcup(\Gamma_U\setminus\iota(\bar U))$, two relatively open sets ($\iota(U)$ open, $\iota(\bar U)$ compact);
the first is nonempty, so $\Gamma_U\subset\iota(U)\subset C$ by connectedness. Distinct $U$ are disjoint, so the $\Gamma_U$ are
distinct. ∎

### 4.2 Cells on $S^2$
Spherical coordinates $p(\theta,\varphi)=(\sin\theta\cos\varphi,\sin\theta\sin\varphi,\cos\theta)$, frame
$e_\theta=(\cos\theta\cos\varphi,\cos\theta\sin\varphi,-\sin\theta)$, $e_\varphi=(-\sin\varphi,\cos\varphi,0)$.
Parameters $T\ge1$, $\eta\in(0,\frac1{10}]$, $\theta_0\in(0,\frac\pi4]$. Put $h:=(1+\eta)T/n$, $I:=\lfloor(\pi-2\theta_0)/h\rfloor$,
$\theta_i:=\theta_0+(i+\frac12)h$ ($0\le i<I$), $K_i:=\lfloor2\pi\sin\theta_i/h\rfloor$, $\varphi_{ik}:=2\pi k/K_i$ ($0\le k<K_i$),
$p_{ik}:=p(\theta_i,\varphi_{ik})$ with frame $e_{ik}:=(e_\theta,e_\varphi)(p_{ik})$, and cells $C_{ik}:=\Phi_{p_{ik},e_{ik}}(n^{-1}Q_T)$. Let $J$ be
the index set of all cells.

**Lemma 4.2.** There is $n_c=n_c(T,\eta,\theta_0)$ such that for $n\ge n_c$: (i) the closed cells $\bar C_{ik}$ are pairwise
disjoint; (ii) $\#J\ge\bigl(\frac{\cos\theta_0}{(1+\eta)^2}-\frac{5T}{4n}\bigr)\frac{4\pi n^2}{T^2}$; (iii) $\#J\le\frac{4\pi n^2}{T^2}$.

*Proof.* (iii) Each closed cell has area $\ge T^2/n^2$ (area element $\ge1$, §1.4) and they are disjoint by (i).
(ii) For $h\le1$ (true for $n\ge2T$): $\theta_i\in[\theta_0,\pi-\theta_0]$ since $\theta_0+Ih\le\pi-\theta_0$; the midpoint rule gives
$h\sum_{i<I}\sin\theta_i\ge\int_{\theta_0}^{\theta_0+Ih}\sin-\frac{\pi h^2}{24}$, and $\theta_0+Ih\ge\pi-\theta_0-h$, so
$h\sum_i\sin\theta_i\ge\cos\theta_0+\cos(\theta_0+h)-\frac{\pi h^2}{24}\ge2\cos\theta_0-2h$. Hence
$\#J=\sum_iK_i\ge\frac{2\pi}{h^2}(2\cos\theta_0-2h)-I\ge\frac{4\pi\cos\theta_0}{h^2}-\frac{5\pi}h$, which is the claim.
(i) The map $(\theta_c,w)\mapsto(\vartheta,\phi)(w):=(\theta(\Phi(w))-\theta_c,\ \varphi(\Phi(w))-\varphi_c)$, $\Phi=\Phi_{p(\theta_c,\varphi_c),(e_\theta,e_\varphi)}$,
does not depend on $\varphi_c$ (rotation about the $z$-axis) and is smooth on $\{\theta_c\in[\theta_0,\pi-\theta_0],|w|\le\theta_0/4\}$ (there
$\Phi(w)$ has polar angle in $[\theta_0/2,\pi-\theta_0/2]$, away from the poles); let $B=B(\theta_0)$ bound its second
$w$-derivatives there. It vanishes at $w=0$ with $w$-differential $\mathrm{diag}(1,1/\sin\theta_c)$. So by Taylor, for
$w\in n^{-1}\bar Q_T$ (which lies in $|w|\le\theta_0/4$ once $n\ge4T/\theta_0$): $|\vartheta|\le\frac T{2n}+\frac{BT^2}{2n^2}<\frac h2$ and
$|\phi|\le\frac T{2n\sin\theta_c}+\frac{BT^2}{2n^2}<\frac{(1+\eta)T}{2n\sin\theta_c}\le\frac\pi{K_i}$ as soon as $BT/n<\eta$ (using
$K_i\le2\pi\sin\theta_i/h$). Hence $\bar C_{ik}\subset R_{ik}:=\{p(\theta,\varphi):|\theta-\theta_i|<\frac h2,\ |\varphi-\varphi_{ik}|<\frac\pi{K_i}\ (\mathrm{mod}\ 2\pi)\}$, and
the $R_{ik}$ are pairwise disjoint (disjoint $\theta$-intervals for different $i$, disjoint arcs for different $k$). Also
$K_i\ge1$ once $2\pi\sin\theta_0\ge h$. ∎

### 4.3 Local fields: convergence in law, uniformly in the base point
For a frame $(x,e)$ and $T\le n/4$ let $G^{x,e}_n(u):=\sigma_n^{-1}f_n^V(\Phi_{x,e}(u/n))$, $u\in\bar Q_T$; its covariance is
$r^{x,e}_n(u,v)$ of Prop. 2.7.

**Lemma 4.3.** Fix $T\ge1$. For every sequence $n_j\to\infty$ and frames $(x_j,e_j)$, the laws of $G^{x_j,e_j}_{n_j}$ on $C^1(\bar Q_T)$
converge weakly to the law of $F|_{\bar Q_T}$ ($F$ the RPW).

*Proof.* *Tightness.* For a closed square of side $s$ and $\psi\in C^2$:
$\sup|\psi|^2\le4\bigl(s^{-2}\int|\psi|^2+\int|\partial_1\psi|^2+\int|\partial_2\psi|^2+s^2\int|\partial_1\partial_2\psi|^2\bigr)$ (apply
$|g(t)|\le s^{-1}\int_0^s|g|+\int_0^s|g'|$ in each variable, then Cauchy–Schwarz on the four terms). With $s=T$ and
$\psi=\partial^\alpha G$, $|\alpha|\le2$: $\mathbb E\sup_{\bar Q_T}|\partial^\alpha G^{x,e}_n|^2\le4(1+2T^2+T^4)\max_{|\gamma|\le4}\sup_{u\in\bar Q_T}\mathbb E|\partial^\gamma G^{x,e}_n(u)|^2$,
and $\mathbb E|\partial^\gamma G^{x,e}_n(u)|^2=\partial^\gamma_u\partial^\gamma_vr^{x,e}_n(u,v)|_{v=u}$ is bounded uniformly in $n\ge n_*(8,T,V)$ and the frame
(Prop. 2.7). So $\mathbb E\|G^{x,e}_n\|^2_{C^2(\bar Q_T)}\le C(T)$; balls of $C^2(\bar Q_T)$ are relatively compact in $C^1(\bar Q_T)$
(Arzelà–Ascoli), and Chebyshev gives tightness. *Finite-dimensional distributions* are centred Gaussian with covariances
$r^{x_j,e_j}_{n_j}(u,v)\to J_0(|u-v|)$ (Prop. 2.7). *Identification:* the Borel $\sigma$-algebra of the separable space
$C^1(\bar Q_T)$ is generated by point evaluations (derivatives are limits of difference quotients, norms are suprema over
countable sets), so a law on it is determined by its finite-dimensional distributions; the RPW has a $C^\infty$ version
(compactly supported spectral measure). By Prokhorov the whole sequence converges. ∎

**Lemma 4.4' (choice of $T,M,\mu$; = Lemma 7 of the reconstruction).** Let $\nu=\nu_{\rm RPW}$ and $\delta>0$. There are $T\ge1$,
$M\in\mathbb N$, $\mu\in(0,1]$, depending only on $\delta$, with $\mathbb E\min(S^\mu_{Q_T}(F),M)\ge(\nu-3\delta)T^2$.

*Proof.* NS16 Thm. 1 with $S=(-\frac12,\frac12)^2$ (so $S(T)=Q_T$; no stationarity shift is needed): $\mathbb E N_{Q_T}(F)/T^2\to\nu$, where
$N_{Q_T}(F)=\lim_kS^{1/k}_{Q_T}(F)$ a.s. (Lemmas 4, 5) is a limit of Borel functions of $F|_{\bar Q_T}$ (Lemma 3). Choose $T$ with
$\mathbb E N_{Q_T}(F)\ge(\nu-\delta)T^2$, then $M$ by monotone convergence, then $\mu$ by bounded convergence. ∎

**Lemma 4.5' (uniform mean bound for the cluster).** With $T,M,\mu$ from Lemma 4.4' there is $n_8=n_8(\delta,V)$ such that
for all $n\ge n_8$ and **all frames** $(x,e)$: $\mathbb E\min(S^\mu_{Q_T}(G^{x,e}_n),M)\ge(\nu-4\delta)T^2$.

*Proof.* Otherwise there are $n_j\to\infty$ and frames $(x_j,e_j)$ violating it. $\phi:=\min(S^\mu_{Q_T},M)$ is lower semicontinuous
on $C^1(\bar Q_T)$ with values in $[0,M]$; if $X_j\to X$ in law then $\liminf\mathbb E\phi(X_j)\ge\mathbb E\phi(X)$ (write
$\mathbb E\phi=\int_0^M\mathbb P\{\phi>s\}ds$, portmanteau for the open sets $\{\phi>s\}$, Fatou). By Lemma 4.3,
$\liminf_j\mathbb E\phi(G^{x_j,e_j}_{n_j})\ge\mathbb E\phi(F)\ge(\nu-3\delta)T^2$, a contradiction. ∎

### 4.4 Plancherel–Pólya on $H_n^V$ (full proof)
**Lemma 4.4 (PP).** There are $C_{PP}=C_{PP}(V)$ and $n_{PP}(V)$ such that for $n\ge n_{PP}$, every $1\le T\le n/2$, every
family of frames $(x_j,e_j)_{j\in J}$ whose closed cells $\bar C_j=\Phi_{x_j,e_j}(n^{-1}\bar Q_T)$ are pairwise disjoint, and every
$u\in H_n^V$:
$$\sum_{j\in J}\sup_{\bar C_j}|u|^2\le C_{PP}\,n^2\|u\|^2 .$$

*Proof.* Split $n^{-1}\bar Q_T$ into $\lceil T\rceil^2$ closed squares $q$ of side $s=T/(n\lceil T\rceil)\in[\frac1{2n},\frac1n]$. For
$\psi=u\circ\Phi_j$ on such a square, the inequality in the proof of Lemma 4.3 gives
$\sup_q|\psi|^2\le4\bigl(4n^2\int_q|\psi|^2+\int_q|\partial_1\psi|^2+\int_q|\partial_2\psi|^2+n^{-2}\int_q|\partial_{12}\psi|^2\bigr)$, and by Lemma 1.1(i) ($|w|\le\frac12$)
$|\partial_i\psi|\le C\sum_{|W|=1}|Wu|\circ\Phi_j$, $|\partial_{12}\psi|\le C\sum_{1\le|W|\le2}|Wu|\circ\Phi_j$. Summing over the squares of
cell $j$ (sup over a union $\le$ sum of sups; the squares have disjoint interiors) and using that the area element of $\Phi_j$
is $\ge1$:
$\sup_{\bar C_j}|u|^2\le C\int_{C_j}\bigl(n^2|u|^2+\sum_{|W|=1}|Wu|^2+n^{-2}\sum_{|W|\le2}|Wu|^2\bigr)dA$. Summing over the disjoint cells,
$\sum_j\sup_{\bar C_j}|u|^2\le C\bigl(n^2\|u\|^2+\sum_{|W|=1}\|Wu\|^2+n^{-2}\sum_{|W|\le2}\|Wu\|^2\bigr)$. Finally, for $u\in H_n^V$ and $|W|\le2$,
$\|Wu\|^2=\sum_k\|W\Pi_ku\|^2\le\sum_k(k(k+1))^{|W|}\|\Pi_ku\|^2=\|(-\Delta)^{|W|/2}u\|^2$ (R2, R4), and
$\langle-\Delta u,u\rangle=\langle(P_V-V)u,u\rangle\le(n(n+1)+2v_\infty)\|u\|^2$, $\|\Delta u\|=\|(P_V-V)u\|\le(n(n+1)+2v_\infty)\|u\|$, both
$\le2n^2\|u\|^2$-type bounds for $n\ge1+2v_\infty$. ∎

(No localized-kernel estimate is used. The constant does not depend on $T$ or on the family of cells.)

### 4.5 The truncated stable count and the good set
**Theorem 4.6 (= Theorem 1(b)).** For every $\varepsilon>0$ there are $c=c(\varepsilon,V)>0$ and $n_1=n_1(\varepsilon,V)$ such that
$\mathbb P^*\{N(f_n^V)<(a-\varepsilon)n^2\}\le e^{-cn}$ for all $n\ge n_1$.

*Proof.* If $\varepsilon\ge a$ the event is empty. Let $0<\varepsilon<a$, $\nu=\nu_{\rm RPW}=a/4\pi$ (Theorem 3.4) and $\delta:=\varepsilon/(28\pi)$, so
$\delta<\nu/7$. *Parameters, in this order:* $T,M,\mu$ from Lemma 4.4' (depending on $\varepsilon$ only); $\eta:=\delta/(8\nu)\le\frac1{10}$
and $\theta_0:=\min(\frac\pi4,\sqrt{\delta/(2\nu)})$, so $\frac{\cos\theta_0}{(1+\eta)^2}\ge1-\frac{\theta_0^2}2-2\eta\ge1-\frac\delta{2\nu}$;
$t:=(\delta\mu^2/(MC_{PP}))^{1/2}$; $p_0:=\delta T^2/M$; $a_0:=-\Phi_N^{-1}(p_0)$ ($\Phi_N$ the standard normal distribution
function). Let $n\ge n_1:=\max\bigl(n_c,\ n_8,\ n_{PP},\ n_*(8,T,V),\ 4T,\ \lceil\frac{5T\nu}{2\delta}\rceil,\ \lceil2a_0^2/t^2\rceil\bigr)$ and take
the cells $C_j$, $j\in J$, of Lemma 4.2; then $\frac{4\pi n^2}{T^2}\ge\#J\ge(1-\frac\delta\nu)\frac{4\pi n^2}{T^2}$.

*The functional.* $G_j[\zeta](u):=\sigma_n^{-1}f[\zeta](\Phi_j(u/n))$, $u\in\bar Q_T$, and
$$\mathcal N_*(\zeta):=\sum_{j\in J}\min\bigl(S^\mu_{Q_T}(G_j[\zeta]),M\bigr),\qquad\zeta\in\mathbb R^{d_n}.$$
$\zeta\mapsto G_j[\zeta]\in C^1(\bar Q_T)$ is linear, so $\mathcal N_*$ is lower semicontinuous (Lemma 3), integer valued, and
$0\le\mathcal N_*\le M\#J\le4\pi Mn^2/T^2$.

*Its mean.* $G_j[\xi]$ has the law of $G^{x_j,e_j}_n$, so by Lemma 4.5'
$\mathbb E\mathcal N_*(\xi)\ge\#J(\nu-4\delta)T^2\ge(1-\frac\delta\nu)(\nu-4\delta)4\pi n^2\ge(\nu-5\delta)4\pi n^2$.

*The good set.* $A:=\{\zeta:\mathcal N_*(\zeta)\ge(\nu-6\delta)4\pi n^2\}$ is open (integer-valued and lower semicontinuous). Reverse
Markov: $\mathbb E\mathcal N_*\le(\nu-6\delta)4\pi n^2+\frac{4\pi Mn^2}{T^2}\gamma_{d_n}(A)$, so $\gamma_{d_n}(A)\ge p_0=\delta T^2/M$, independent of
$n$; $p_0<\frac14$ since $M\ge\mathbb E\min(S^\mu_{Q_T}(F),M)\ge(\nu-3\delta)T^2>4\delta T^2$.

*Deterministic step.* Let $\zeta\in\mathbb R^{d_n}$, $\alpha\in A$ with $|\zeta-\alpha|\le t\sqrt{d_n}$, and $h:=\sigma_n^{-1}f[\zeta-\alpha]\in H_n^V$. By
Lemma 4.4, $\sum_j\sup_{\bar C_j}|h|^2\le\sigma_n^{-2}C_{PP}n^2|\zeta-\alpha|^2\le4\pi C_{PP}t^2n^2$ (as $d_n/\sigma_n^2=4\pi$), so
$J_{\rm bad}:=\{j:\sup_{\bar C_j}|h|\ge\mu\}$ has $\#J_{\rm bad}\le4\pi C_{PP}t^2n^2/\mu^2=4\pi\delta n^2/M$. For $j\notin J_{\rm bad}$, Lemma 4.1
(with $f=\sigma_n^{-1}f[\alpha]$, perturbation $h$) shows that $Z(f[\zeta])=Z(\sigma_n^{-1}f[\alpha]+h)$ has at least
$S^\mu_{Q_T}(G_j[\alpha])\ge\min(S^\mu_{Q_T}(G_j[\alpha]),M)$ components inside $C_j$. Components inside disjoint cells are distinct, so
$$N(f[\zeta])\ge\mathcal N_*(\alpha)-M\#J_{\rm bad}\ge(\nu-6\delta)4\pi n^2-4\pi\delta n^2=(\nu-7\delta)4\pi n^2=(a-\varepsilon)n^2 .$$
Hence, with $r:=t\sqrt{d_n}$ and the open set $A_r:=A+r\bar B$, $\{\zeta:N(f[\zeta])<(a-\varepsilon)n^2\}\subset\mathbb R^{d_n}\setminus A_r$.

*Gaussian isoperimetry* (Borell, Invent. Math. 30 (1975); Sudakov–Tsirelson, Zap. LOMI 41 (1974)): for Borel
$A\subset\mathbb R^d$ and $r\ge0$, $\gamma_d(A+r\bar B)\ge\Phi_N(\Phi_N^{-1}(\gamma_d(A))+r)$. With $\gamma_{d_n}(A)\ge p_0$ and
$r\ge2a_0$ (true as $r^2=t^2(2n+1)\ge2t^2n\ge4a_0^2$): $\gamma_{d_n}(\mathbb R^{d_n}\setminus A_r)\le1-\Phi_N(r-a_0)\le1-\Phi_N(r/2)\le e^{-r^2/8}\le e^{-t^2n/4}$.
So the claim holds with $c:=t^2/4$, which depends only on $\varepsilon$ (through $\delta,\mu,M$) and $V$ (through $C_{PP}$). ∎

**Remarks 4.7.** (1) The event is contained in the Borel set $\mathbb R^{d_n}\setminus A_r$, so the bound holds for the outer
probability; $N(f^V_n)$ is in fact measurable for large $n$ (Lemma 5.1). (2) As in the reconstruction (its Remark (2)), no
decay of correlations is used: $J_0$ is not integrable on $\mathbb R^2$, and the speed $n$ is the dimension $d_n$ of the
coefficient space. (3) Taking $h=0$: $\mathbb E N(f^V_n)\ge\mathbb E\mathcal N_*(\xi)\ge(\nu-5\delta)4\pi n^2$, i.e.
$\liminf\mathbb E N(f^V_n)/n^2\ge4\pi\nu_{\rm RPW}$, independently of NS16 Theorem 3. (4) Where the cluster structure enters: only
through Prop. 2.7 (local limit, uniform in the frame; used in Lemmas 4.3, 4.5') and through Lemma 4.4 (which needs only
$\|\Delta u\|\lesssim n^2\|u\|$ and $\langle-\Delta u,u\rangle\lesssim n^2\|u\|^2$ on $H_n^V$), together with $d_n/\sigma_n^2=4\pi$.

**Remark 4.8 (round-sphere degree windows — the fallback of the brief, by the same proof).** Let $0\le w=w(n)$ with
$w/n\to0$, $\mathcal H=\bigoplus_{n\le k\le n+w}H_k$, $d=\dim\mathcal H=(w+1)(2n+w+1)$, and $f$ the Gaussian function generated by
$\mathcal H$. Its kernel is $\sum_{k=n}^{n+w}\sigma_k^2P_k(x\cdot y)$, with constant diagonal $\sigma^2:=d/4\pi$, so $d/\sigma^2=4\pi$. In the
chart at scale $1/n$, $P_k(\Phi(\frac un)\cdot\Phi(\frac vn))=F_k((k/n)^2Q_n(u,v))$ with $k/n\in[1,1+w/n]$, so the normalised kernel (a
convex combination of these) converges to $J_0(|u-v|)$ in $C^r(\bar B_R^2)$ uniformly in the frame (Prop. 2.6 and the
composition step of Prop. 2.7). Lemma 4.4 holds with the same proof ($\|\Delta u\|\le(n+w)(n+w+1)\|u\|\le4n^2\|u\|$ for large $n$).
The proof of Theorem 4.6 then gives, for $0<\varepsilon<a$, $\mathbb P\{N(f)<(a-\varepsilon)n^2\}\le e^{-t^2d/8}$ for $n\ge n_1(\varepsilon)$,
i.e. speed $d\asymp(w+1)n$. (If $w/n\not\to0$ the local limit is no longer $J_0$ and the constant changes.) This is the
fallback (b) for windows; it is proved by the same argument but is not needed for the main claims.

---

## 5. Regularity and the nodal-domain version

**Lemma 5.1.** There is $n_R(V)$ such that for $n\ge n_R$:
(i) for every $x\in S^2$ the linear map $\zeta\mapsto(f[\zeta](x),d f[\zeta](x))\in\mathbb R\times T^*_xS^2$ is onto;
(ii) $\mathcal O:=\{\zeta\in\mathbb R^{d_n}:0\text{ is a regular value of }f[\zeta]\}$ is open and $\gamma_{d_n}(\mathcal O)=1$;
(iii) for $\zeta\in\mathcal O$, $Z(f[\zeta])$ is a finite disjoint union of smooth embedded circles (possibly none), $N(f[\zeta])$ is
locally constant on $\mathcal O$ (so $N(f^V_n)$ is a random variable), and $S^2\setminus Z(f[\zeta])$ has exactly $N(f[\zeta])+1$
components.

*Proof.* (i) For an orthonormal frame $e$ at $x$, the covariance matrix of $(f_n(x),n^{-1}D_{e_1}f_n(x),n^{-1}D_{e_2}f_n(x))$ ($f_n$ the
normalised field of §3.2) is the matrix of first derivatives at $(0,0)$ of $k^{x,e}_n$, which tends to $\mathrm{diag}(1,\frac12,\frac12)$
uniformly (Prop. 2.7, $r=2$), so it is nonsingular for $n\ge n_R$. It equals $MM^T$, $M$ the $3\times d_n$ matrix of the linear map
$\zeta\mapsto$ this vector; so $M$ has rank $3$. Passing from $f_n$ to $f^V_n=\sqrt{\Pi^V(x,x)}f_n$ is an invertible linear change
of the 1-jet at $x$. (ii) $F(x,\zeta):=f[\zeta](x)$ is smooth on $S^2\times\mathbb R^{d_n}$ and, by (i), $\partial_\zeta F(x,\zeta)$ is onto $\mathbb R$;
so $F$ is a submersion, hence transversal to $\{0\}$, and by the parametric transversality theorem (Guillemin–Pollack,
*Differential topology*, Ch. 2 §3) $f[\zeta]\pitchfork\{0\}$ for Lebesgue-a.e. $\zeta$, i.e. $\gamma_{d_n}(\mathcal O)=1$. Openness: if 0 is a
regular value of $f[\zeta_0]$, then $|f[\zeta_0]|+|df[\zeta_0]|\ge c>0$ on the compact $S^2$, which persists for $\zeta$ near $\zeta_0$.
(iii) For $\zeta\in\mathcal O$, $Z=Z(f[\zeta])$ is a compact 1-dimensional submanifold of $S^2$. Local constancy: for $\zeta_0,\zeta_1$ in a
convex neighbourhood contained in $\mathcal O$, $\mathcal Z=\{(x,s):f[\zeta_0+s(\zeta_1-\zeta_0)](x)=0\}\subset S^2\times[0,1]$ is a compact
surface on which $(x,s)\mapsto s$ is a submersion (the $x$-differential never vanishes on $\mathcal Z$), so by Ehresmann's theorem
$Z(f[\zeta_0])\cong Z(f[\zeta_1])$. Components of the complement: Alexander duality (Hatcher, *Algebraic topology*, Thm. 3.44)
for the compact, locally contractible, proper subset $K=Z\ne\emptyset$ of $S^2$ gives
$\tilde H_0(S^2\setminus K;\mathbb Z)\cong\tilde H^1(K;\mathbb Z)=\mathbb Z^{N}$, so $S^2\setminus K$ has $N+1$ components; if $Z=\emptyset$, $S^2$ is
connected. ∎

**Theorem 5.2 (nodal domains).** Let $N_{\rm dom}(f)$ be the number of nodal domains (components of $S^2\setminus Z(f)$). For
$n\ge n_R$, a.s. $N_{\rm dom}(f^V_n)=N(f^V_n)+1$. Hence $\mathbb E|N_{\rm dom}(f^V_n)/n^2-a|\le\mathbb E|N(f^V_n)/n^2-a|+n^{-2}\to0$, and
$\{N_{\rm dom}<(a-\varepsilon)n^2\}\subset\{N<(a-\varepsilon)n^2\}$, so Theorem 1(a),(b) hold verbatim for nodal domains. (The same
holds for (c) if (c) is ever proved, with $\varepsilon$ replaced by $\varepsilon/2$.) ∎

---

## 6. Stretch (c): the upper tail — what transplants, what fails, the missing lemma

**Tag: [failed]** — I do not prove $\mathbb P\{N(f^V_n)>(a+\varepsilon)n^2\}\le e^{-cn}$.

### 6.1 A coupling with spherical harmonics [proved]
**Proposition 6.1.** Let $T:=\Pi_n|_{H^V_n}:H^V_n\to H_n$ and $\Sigma_0:=TT^*=\Pi_n\Pi^V_n|_{H_n}$. For $n>\sqrt2\,v_\infty$ and $n\ge n_3(V)$:
$\|\Sigma_0-I\|\le v^2_\infty/n^2<1$, $U:=\Sigma_0^{-1/2}T$ is unitary $H_n^V\to H_n$, and $\eta:=Uf^V_n$ is a standard Gaussian random
spherical harmonic of degree $n$ (with the same coefficients $\xi_j$ in the orthonormal basis $(U\psi_j)$). The error
$h:=f^V_n-\eta$ satisfies, for words $|W|\le1$,
$\|Wh\|_\infty\le C(V)\,|\xi|\,n^{|W|-1/2}$; relative to the typical size $\sigma_n\asymp n^{1/2}$ of $f^V_n$ (and $|\xi|\approx\sqrt{2n}$) this is
$O(n^{-1/2})$.

*Proof.* $\|\Sigma_0-I\|=\|\Pi_n(1-\Pi^V)\Pi_n\|=\|(1-\Pi^V)\Pi_n\|^2\le v_\infty^2/n^2$ (Lemma 2.2(ii)). $T$ is injective
($\|(1-\Pi_n)\psi\|\le\frac{v_\infty}n\|\psi\|$) between spaces of equal dimension, so invertible; $UU^*=\Sigma_0^{-1/2}TT^*\Sigma_0^{-1/2}=I$, hence $U$
is unitary. $\eta=\sum\xi_jU\psi_j$ with $(U\psi_j)$ orthonormal in $H_n$, and the law of the Gaussian function generated by
$H_n$ does not depend on the basis. Next, $\Pi_nf^V_n=Tf^V_n=\Sigma_0^{1/2}\eta$, so
$h=(1-\Pi_n)f^V_n+(\Sigma_0^{1/2}-I)\eta$. The second term lies in $H_n$ with $L^2$ norm $\le\frac{v_\infty^2}{n^2}|\xi|$ (spectrum of
$\Sigma_0$ in $[1-\frac{v_\infty^2}{n^2},1]$, $|\sqrt s-1|\le|s-1|$), so by (R4) its $W$-derivatives are $\le\sigma_n(n+1)^{|W|}\frac{v_\infty^2}{n^2}|\xi|$. The
first is $\sum_{k\ne n}\Pi_kf^V_n$, and by (R4), Lemma 2.4 ($M=4$) and $\sqrt{k+1}(k+1)^{|W|}\le(n+1)^{|W|+1/2}(1+|k-n|)^{|W|+1/2}$:
$\|W(1-\Pi_n)f^V_n\|_\infty\le\sum_{k\ne n}\sigma_k(k+1)^{|W|}a_k|\xi|\le C|\xi|n^{|W|+1/2}n^{-1}$. ∎

So $f^V_n$ is an exact Gaussian spherical harmonic plus an error that is small in $C^1$ at scale $1/n$ (relative size
$n^{-1/2}$). This yields a second, shorter proof of (b), which uses the *proof* (not the statement) of NS09 Lemma 4.1:

**Proposition 6.2 (second proof of Theorem 1(b)) [proved, given NS09 §4.2–4.4 as written].** NS09 §4.2–4.4 prove the
following stronger form of their Lemma 4.1 (normalisation of NS09: $f=c_n\eta$ with $\mathbb E\|f\|^2_{L^2}=1$): *for every $\varepsilon>0$
there are $\alpha>0$ and exceptional sets $E\subset H_n$ with $\mathbb P(E)\le C(\varepsilon)e^{-c(\varepsilon)n}$ such that $N(f+g)\ge N(f)-\varepsilon n^2$ for all
$f\in H_n\setminus E$ and all $g\in C(S^2)$ with $\sup|g|<\alpha$.* Indeed, in NS09 §4.3 the perturbation enters only through Corollary 4.3
("suppose that $G\in C(D)$ with $\sup|G|<\mu$", applied on stable disks with $F=f$, $G=g$, $\mu=\alpha$) and through the count of
disks where $\max_{3D_j}|g|\ge\alpha$ (bounded there via Claim 2.2 by $C\rho^2\alpha^{-2}n^2$, and equal to $0$ when $\sup|g|<\alpha$); Claims 2.3
and 2.4 are applied to $f$ only; $E$ (more than $\delta n^2$ unstable disks) depends on $f$ only, and the constraints of NS09 §4.4
other than $\rho^2\ll\varepsilon\alpha^2R^{-2}$ do not involve $g$. Apply this with $f=c_n\eta$ and $g=c_nh$ from Prop. 6.1: on
$\{|\xi|\le2\sqrt{d_n}\}$ (probability $\ge1-e^{-cn}$), $\sup|c_nh|\le C'n^{-1/2}<\alpha$ for large $n$. Hence
$\mathbb P\{N(f^V_n)<N(\eta)-\varepsilon n^2\}\le C(\varepsilon)e^{-c(\varepsilon)n}$, and with NS09 Theorem 1.1 for $\eta$,
$\mathbb P\{N(f^V_n)<(a-2\varepsilon)n^2\}\le C(\varepsilon)e^{-c(\varepsilon)n}$. ∎

The two proofs of (b) are independent: §4 uses NS16 Theorem 1, Gaussian isoperimetry on $\mathbb R^{d_n}$ and the uniform local
limit; Prop. 6.2 uses the internals of NS09 §4 and the coupling. The coupling does **not** give (c): see 6.3.

### 6.2 NS09's upper half and what transplants
NS09 derives both tails from its **Lemma 4.1**: "For every $\varepsilon>0$, there exists $\rho>0$ and an exceptional set $E\subset H_n$ of
probability $\mathbb P(E)\le C(\varepsilon)e^{-c(\varepsilon)n}$ such that for all $f\in H_n\setminus E$ and for all $g\in H_n$ satisfying $\|g\|\le\rho$, we have
$N(f+g)\ge N(f)-\varepsilon n^2$." (Upper tail: if $F=\{N>(a_n+\varepsilon)n^2\}$, $a_n$ a median, then $(F\setminus E)_{+\rho}\subset\{N>a_nn^2\}$, so
$\mathbb P(F\setminus E)\le2e^{-c\rho^2n}$ by Lévy concentration.) The lower tail only needs Lemma 4.1 at base points with many
*stable* components, which is what §4 does with $\mathcal N_*$. The upper tail needs it at base points $f$ with $N(f)$ large,
where **all but $\varepsilon n^2$** components must survive. The proof of Lemma 4.1 (NS09 §4.2–4.3), checked line by line for
$H_n^V$ in place of $H_n$:
- §4.2 ("unstable spherical harmonics are exponentially rare"): uses Claim 2.2 only in the summed form
  $\sum_jM_j^2\le C_1n^6\|f\|^2$ over disjoint disks of radius $\sim1/n$ — true on $H^V_n$ by the proof of Lemma 4.4 applied to second
  derivatives. That proof needs $\|Wu\|\le C(V)n^{|W|}\|u\|$ for $|W|\le4$ on $H^V_n$, which holds because $\|Wu\|^2\le\langle(-\Delta)^{|W|}u,u\rangle$
  and $\|\Delta u\|\le C n^2\|u\|$, $\|\Delta^2u\|\le C(V)n^4\|u\|$ (expand $\Delta^2u=(P_V-V)^2u$ and use $\|\Delta(Vu)\|\le C(V)(\|\Delta u\|+\|u\|_{H^1}+\|u\|)$),
  with $\langle(-\Delta)^3u,u\rangle\le\|\Delta u\|\|\Delta^2u\|$. Claim 2.10 (tail of $\|f\|$) — trivially true; Claim 2.12 and rotation
  invariance only to get $\mathbb P\{|h(x)|\le A,|\nabla h(x)|\le Bn\}\le C_4AB^2$ uniformly in $x$ — true on $H^V_n$ because the normalised
  1-jet has covariance $\to\mathrm{diag}(1,\frac12,\frac12)$ uniformly (Prop. 2.7). **Transplants.**
- §4.3, step "discard components of diameter $>R/n$": uses **Claim 2.3** (length of $Z(f)$ is $\le Cn$ for every $f\in H_n\setminus0$;
  proof: $f$ restricted to a great circle is a trigonometric polynomial of degree $n$, plus integral geometry). For $f\in H^V_n$
  the restriction to a great circle is not a trigonometric polynomial of bounded degree (it has all frequencies, with rapidly
  decaying weights beyond $n$), and no deterministic bound on the number of its zeros, hence on the nodal length, is
  available. **Fails as stated.**
- §4.3, steps "unstable disks contain at most $CR^2$ small components" and "disks where $\max|g|\ge\alpha$": use **Claim 2.4**
  (every nodal domain has area $\gtrsim n^{-2}$; proof: Faber–Krahn, since $f$ is a Dirichlet eigenfunction with eigenvalue
  $n(n+1)$ on each nodal domain). For $f\in H^V_n$ one only has $-\Delta f-n(n+1)f=-Vf+A_nf$ on a nodal domain, with
  $A_nf\in H^V_n$ not controlled pointwise by $f$, so Faber–Krahn gives nothing. **Fails as stated.** (Remark 6.4 explains why
  small domains are genuinely possible.)
- Claim 4.2 / Corollary 4.3 (annuli around components in stable disks): deterministic for $C^1$ functions. **Transplants.**

### 6.3 The smallest missing lemma
Fix a covering of $S^2$ by $\asymp R^{-2}n^2$ disks $D_j$ of radius $R/n$ with bounded multiplicity, as in NS09 §4.2.

**(ML)** For every $\varepsilon>0$ there are $R\ge1$, $\kappa>0$, $c>0$, $n_0$ such that for $n\ge n_0$, outside an event of probability
$\le e^{-cn}$: (L) at most $\varepsilon n^2$ components of $Z(f^V_n)$ have diameter $>R/n$; and (S) for every set $J'$ of at most
$\kappa n^2$ indices, at most $\varepsilon n^2$ components of $Z(f^V_n)$ of diameter $\le R/n$ meet $\bigcup_{j\in J'}D_j$.

For $H_n$, (L) and (S) hold deterministically (Claims 2.3, 2.4: (L) with $Cn^2/R$, (S) with $C\kappa R^2n^2$). With (ML) in
place of Claims 2.3–2.4, the argument of NS09 §4.1–4.4 runs on $H^V_n$ (the other inputs transplant, 6.2), with $\kappa$ the
bound $\delta+C\rho^2\alpha^{-2}$ on the number of unstable disks plus disks where $\max|g|\ge\alpha$; it gives Lemma 4.1 for $H^V_n$
and then both tails. So: **Theorem 1(c) [conditional on (ML)]**, the reduction being NS09 §4 with the substitutions listed in
6.2 (I have checked each use of an eigenfunction property in NS09 §4; an auditor should redo this check).

Both parts of (ML) are themselves upper-tail statements (for long components and for the local counts in a few disks), so
(ML) is genuinely the missing piece, not a technicality. This is the obstruction NS16 §1.6.3 names: "We were unable to prove
the exponential concentration for other ensembles considered here. The difficulty is caused by the small components, which
do not exist when $f_L$ is an eigenfunction of the Laplacian."

**Remark 6.3 (what the coupling gives toward (S)) [proved].** Write $f=f^V_n=\eta+h$ (Prop. 6.1), $\tau:=\sup|h|$, $\lambda=n(n+1)$.
There is a universal $c_*>0$ such that every nodal domain $\Omega$ of $f$ with $\mathrm{Area}(\Omega)\le c_*/\lambda$ satisfies $\sup_\Omega|f|\le3\tau$.
*Proof.* Let $(B_t)$ be Brownian motion on $S^2$ with generator $\Delta$ and $\tau_\Omega$ its exit time from $\Omega$. (1) *Exit times:* the
heat kernel satisfies $p_t(y,z)\le C_1/t$ for $0<t\le1$, so for $s:=2C_1\mathrm{Area}(\Omega)\le1$ and every $y$,
$\mathbb P_y\{\tau_\Omega>s\}\le\mathbb P_y\{B_s\in\Omega\}\le\frac12$; by the Markov property $\mathbb P_y\{\tau_\Omega>ks\}\le2^{-k}$, so
$\sup_y\mathbb E_y\tau_\Omega\le2s=4C_1\mathrm{Area}(\Omega)$. (2) *Khasminskii's lemma:* if $\lambda\sup_y\mathbb E_y\tau_\Omega\le\frac12$ then
$\sup_y\mathbb E_ye^{\lambda\tau_\Omega}\le2$; this holds when $\mathrm{Area}(\Omega)\le c_*/\lambda$, $c_*:=1/(8C_1)$. (3) *Feynman–Kac:* $(\Delta+\lambda)\eta=0$, so
$e^{\lambda t}\eta(B_t)$ is a martingale, and with the exponential moment, optional stopping gives
$\eta(y)=\mathbb E_y[e^{\lambda\tau_\Omega}\eta(B_{\tau_\Omega})]$. On $\partial\Omega\subset Z(f)$, $\eta=-h$, so $|\eta|\le\tau$ there and $|\eta(y)|\le2\tau$ in $\Omega$. Hence
$|f|\le|\eta|+|h|\le3\tau$ on $\Omega$. ∎ So every nodal domain of $f$ of area $\le c_*/\lambda$ contains a local extremum of $f$ (the interior
maximum of $|f|$) at level $\le3\tau=O(n^{-1/2}\sigma_n)$; the disk around it is unstable in the sense of NS09 §4.2 for every fixed
$(\alpha,\beta)$. By 6.2 the number of unstable disks is $\le\delta n^2$ outside $e^{-cn}$. What is still missing for (S) is a
bound, with exponentially small exceptional probability, on the number of low-level local extrema of $f$ inside $\le\kappa n^2$
disks (their expected total number is $O(n^{3/2})$ by Kac–Rice, but an expectation bound is not enough); and (L) is untouched.

**Remark 6.4 (small nodal domains do occur for cluster functions) [proved implication; the hypothesis holds numerically at
every tested point, §10 item 7].** If for some $x$ the 2-jet map $H^V_n\to J^2_x$ (value, gradient, Hessian at $x$; 6-dimensional) is onto, then
$H^V_n$ contains functions with nodal domains of arbitrarily small area. *Proof.* Take $f_0\in H^V_n$ with $f_0(x)=0$, $\nabla f_0(x)=0$
and positive definite Hessian at $x$, so $f_0\ge c|y-x|^2$ near $x$ (chart distance); take $\psi\in H^V_n$ with $\psi(x)>0$ (exists as
$\Pi^V(x,x)>0$). For small $s>0$, $f_s=f_0-s\psi$ has $f_s(x)<0$ and $f_s>0$ on the circle $|y-x|=(2s\|\psi\|_\infty/c)^{1/2}$, so the
nodal domain of $f_s$ containing $x$ lies inside that circle. ∎ For $V=0$ the hypothesis always fails, because
$\mathrm{tr\,Hess}f(x)=\Delta f(x)=-n(n+1)f(x)$ (the 2-jet image is 5-dimensional) — that is the maximum principle behind Claim 2.4.
For $V\ne0$ the relation becomes $\Delta f(x)+n(n+1)f(x)=V(x)f(x)-(A_nf)(x)$, which involves the non-local term $A_nf$, and
nothing forces the 2-jet image to stay 5-dimensional. Whenever the hypothesis holds, no deterministic area estimate of NS09
type is true on $H^V_n$, so (S) has to be proved probabilistically.

**Remark 6.5 (optimality of the speed; open for $V\ne0$, not claimed).** For spherical harmonics NS09 (§6) show
$\mathbb P\{N(f^0_n)<\kappa n^2\}\ge e^{-C(\kappa)n}$, so the speed $n$ in (b) is optimal when $V=0$. Their event puts $f$ near
$\xi_0Y_0$ ($Y_0$ zonal, stable, with $n$ nodal circles) only in $L^2$: the remainder $g$ has $\|g\|\le\rho$ and is large on
$\lesssim\rho^2n^2$ "bad" disks. The components of $Z(f)$ that are long, or that lie in bad disks, are then bounded by Claims 2.3
and 2.4, which are exactly the inputs that fail on $H^V_n$ (6.2); the coupling of Proposition 6.1 does not help there, because
$\eta=\xi_0Y_0+g$ has the same bad disks. Avoiding bad disks would need $g$ small in $C^1$ at scale $1/n$ on all of $S^2$, and
the argument gives no $e^{-O(n)}$ lower bound for that event. A possible route, which I have not checked, is a Kac–Rice
bound for the critical points of $f^V_n$ in the bad disks and for its nodal length, conditionally on the NS09 event. So
whether the speed $n$ is optimal for $V\ne0$ is open here; nothing in this file uses it.

## 7. Literature

The searches were run on 2026-12-21 by a helper working only from public sources (arXiv full texts and listings, an open
scholarly citation index, publisher abstracts); third-party texts were kept in `/tmp`. The two verdicts:

* **(a): known in substance, not in print — it follows from published theorems with routine checks.** No source states a law
  of large numbers (or any nodal-count statement) for clusters of $-\Delta+V$ with $V\ne0$, on any manifold. It follows from
  NS16 Theorem 3 as soon as the rescaled cluster kernel converges in $C^k$ to $J_0(|u-v|)$, uniformly on $\mathbb S^2$, and that
  kernel statement can be derived from the averaging conjugation of Weinstein (Duke Math. J. 44 (1977), Theorem 1.2) in the
  form of Guillemin (Adv. Math. 42 (1981), Lemma 1): in the sign convention of this file, there are a unitary
  pseudodifferential $F$ with $F-I$ of order $-1$ and a zeroth-order $Q^\#$ commuting with $\Delta$ such that
  $F(-\Delta+Q)F^{-1}=-\Delta+Q^\#$. With $Q=V$, the operator $-\Delta+Q^\#$ preserves each $H_k$, so its $n$-th cluster is $H_n$
  and $\Pi^V_n=F^*\Pi^0_nF$ for large $n$; Mehler–Heine plus $L^2\to C^k$ cluster bounds then give the $C^k$ convergence. No source
  writes this out, so the kernel statement is folklore at best. §2 is an elementary, self-contained proof of it, with a rate.
  For the clusters of **Zoll Laplacians** the kernel statement is a theorem of Canzani–Galkowski–Keeler (J. Spectr. Theory 15
  (2025) 995–1044, arXiv:2211.09644, Theorem 2 and Corollary 1.2; on $\mathbb S^2$ it applies at every point of every Zoll
  metric). They remark: "In the language of Nazarov–Sodin [NS16], if the asymptotics in (1.17) hold at every $x_0$ in $M$, then
  the random waves $\psi_{\lambda,w}$ have translation invariant local limits" — and they cite NS16 among works on component
  counts — but they do not state a nodal law of large numbers. Their arXiv v1 (2022) was more explicit: "Corollary 1.2 shows
  that Zoll manifolds have translation invariant local limits and hence that the corresponding results about statistics of
  nodal sets and critical points extend to the case of Zoll manifolds." Before them the Zoll kernel limit was a conjecture
  (Canzani–Hanin, Anal. PDE 8 (2015), §1.3: "we conjecture that the scaling asymptotics (8) hold for the spectral projectors onto
  these clusters"). NS16 itself never mentions potentials, clusters or Zoll manifolds; its closing remark in §2 is that "establishing
  the asymptotics for the number of nodal domains for parametric Gaussian ensembles is about as easy (or, if the reader prefers,
  as hard) as establishing the convergence of the scaled kernels and investigating the resulting limiting processes". The N092
  sheet already records reading (i) as "plausibly known but not written up" for generic metrics; for a potential, §2–§3 write
  it up.
* **(b): not in print — new as far as we can tell as a statement, but a short consequence of published results.** No
  lower-tail bound for nodal counts, at any speed (exponential, stretched-exponential or polynomial), was found for any cluster
  ensemble other than exact spherical harmonics, for any Zoll or band-limited ensemble on a non-round metric, or for any
  potential. However, by Proposition 6.2, (b) follows from the *proof* (not the statement) of NS09 Lemma 4.1 together with a
  coupling of $f^V_n$ to a Gaussian spherical harmonic with a sup-norm error $O(n^{-1/2})$ relative to $\sigma_n$. The helper
  reached the same reduction independently, using the Weinstein–Guillemin operator $F$ instead of the coupling of
  Proposition 6.1, and labelled (b) "follows from published results (not in print; borderline new)". Either coupling needs
  more than the operator-norm bound K2 — the degree localisation (Lemma 2.4) or the order $-1$ structure of $F-I$ — since
  K2 combined with a Sobolev inequality gives only $\sup|h|=O(\sigma_n)$, which is not small. **Recommended credit:** (b) is a consequence of
  NS09's method (its Lemma 4.1 read for sup-norm-small continuous perturbations) together with the Weinstein–Guillemin
  conjugation or Proposition 6.1, not a new method. §4 is a second, independent proof through NS16 Theorem 1 and Gaussian
  isoperimetry.

**Sources checked, with what they contain.**

1. Zelditch, *Real and complex zeros of Riemannian random waves*, Contemp. Math. 484 (2009), arXiv:0803.4334: defines Zoll
   random waves through cluster decompositions (Laplacian only). Proposition 2.3 gives only on-diagonal asymptotics of the
   projector and its first two derivatives, and the main theorem is about the expected nodal *length*. The Bessel scaling limit
   is anticipated in §0.4 ("should give back the Euclidean plane wave model"), not proved. No potentials.
2. Canzani–Hanin, Anal. PDE 8 (2015) (arXiv:1411.0658); J. Geom. Anal. (2018) (arXiv:1602.00730); Comm. Math. Phys. 378
   (2020) (arXiv:1610.09438): $C^\infty$ scaling limits for windows $(\lambda,\lambda+1]$ at non-self-focal points, and local
   universality of zeros. No point of the round sphere or of a Zoll surface is non-self-focal.
3. Canzani–Galkowski–Keeler, J. Spectr. Theory 15 (2025): Zoll Laplacian clusters, as described in the first verdict. They
   mention $-\Delta+V$ only through the clustering phenomenon (citing Weinstein 1977).
4. Zelditch, *Fine structure of Zoll spectra*, J. Funct. Anal. 143 (1997): on-diagonal cluster asymptotics; no random waves.
5. Weinstein, Duke Math. J. 44 (1977); Guillemin, Adv. Math. 27 (1978), Adv. Math. 42 (1981); Colin de Verdière, Comment.
   Math. Helv. 54 (1979); Widom, Adv. Math. 31 (1979); Uribe, Adv. Math. 58 (1985); Pérez-Esteva–Uribe–Villegas-Blas,
   arXiv:2412.16652 (2024): band asymptotics for $-\Delta+V$ on spheres and Zoll manifolds; purely spectral. A citation-index
   list of about 200 of the roughly 230 works citing Weinstein (1977) contains no paper on random waves or nodal counts.
6. Sarnak–Wigman, Comm. Pure Appl. Math. 72 (2019), arXiv:1510.08500: windows $[T-\eta(T),T]$ with $\eta(T)\to\infty$ on
   arbitrary metrics, plus exact spherical harmonics ("Our discussion above does not apply directly to the interesting special
   case of ... spherical harmonics of a given degree. In that case the classical Mehler–Heine asymptotics ... yield a version
   of (2.3)"). A single cluster of a perturbed sphere is not covered. No concentration.
7. Gayet–Welschinger, arXiv:1406.0934 and Comm. Math. Phys. (2016), arXiv:1503.01582: low-pass ensembles of elliptic
   pseudodifferential operators (which includes $-\Delta+V$); bounds on expected Betti numbers. No clusters, no concentration.
8. Hanin–Zelditch–Zhou, arXiv:1310.4532, arXiv:1602.06848, arXiv:2008.04273: random Hermite eigenfunctions (exact
   eigenspaces of the harmonic oscillator); nodal-length densities only.
9. Muirhead–Wigman, arXiv:2604.22567 (2026) and arXiv:2406.09659: sign balance, and the giant component of excursion sets.
   Not nodal counts, and no clusters beyond the round sphere.
10. Exponential concentration of nodal component counts is known for random spherical harmonics (NS09, both tails), arithmetic
    random waves (Rozenshein, arXiv:1604.00638, IMRN 2017; $d\ge3$, and $d=2$ for generic $n$), and spherical harmonics and
    arithmetic waves on geodesic balls and the monochromatic plane wave on growing balls (Lakshmi Priya, arXiv:2012.10302,
    Ann. Inst. Henri Poincaré Probab. Stat. 2026). All
    three rely on properties of exact Laplace eigenfunctions. Lakshmi Priya writes that the strategy "relies mainly on the
    properties of Laplace eigenfunctions which are presented in Section 3.3". Within this project, items (8) (Kostlan),
    (13) (trigonometric ensembles on the torus) and (15) (real algebraic sections) of the N095 sheet are lower tails for
    non-eigenfunction ensembles; none of them is a cluster of a perturbed sphere.
11. Weaker lower concentration for non-eigenfunction fields: Rivera–Vanneuville, arXiv:1711.05009 (Ann. Inst. Henri Poincaré
    Probab. Stat. 2019); Beliaev–Muirhead–Rivera, arXiv:1811.08169 (Ann. Probab. 48 (2020)), Corollary 1.6 (stationary fields)
    and Corollary 2.18 (Kostlan, stretched exponential in $n^{d/(d+2)}$). Beliaev–Muirhead–Wigman, arXiv:1901.09000 (Adv.
    Math. 2021), §2.1.3, about band-limited ensembles: "it is not known ... whether the nodal lower concentration property (1.11)
    holds. We believe that the nodal lower concentration property should hold ..." — and (1.11) is only an $o(L^{-d})$ bound.
12. NS16, §1.6.3: "We were unable to prove the exponential concentration for other ensembles considered here. The difficulty
    is caused by the small components, which do not exist when $f_L$ is an eigenfunction of the Laplacian."
13. McAuley, arXiv:2601.04002 (Jan. 2026), §1: NS09 and Lakshmi Priya "both ... rely heavily on specific properties of Laplace
    eigenfunctions. For general Gaussian fields, somewhat weaker lower concentration bounds were proven [Rivera–Vanneuville,
    Beliaev–Muirhead–Rivera]". He mentions ensembles on manifolds with stationary local limits only as a possible future route.
    Nazarov–Sodin (J. Math. Phys. 61 (2020)) and Wigman's survey of the decade's results mention exponential concentration
    only for random spherical harmonics.
14. Eswarathasan–Greenleaf–Keeler, arXiv:2411.10401 (Forum Math. 2026), §1.4.2: "We believe that QCI systems are a setting in
    which the exponential concentration of nodal domain counting functions might be possible ... This an interesting question
    for further research." Stecconi–Todino, arXiv:2607.09946 (2026), §3.9: nodal-length variance only; their Remark 3.9.1 says
    non-degeneracy is unclear "for monochromatic windows $[l-O(1),l]$ on general manifolds". Nguyen–Zeitouni, arXiv:1912.12051:
    exponential concentration for real roots of random trigonometric polynomials (dimension one).

**Searches** (helper's log, 2026-12-21). arXiv API abstract and title queries, with result counts, including: Zoll AND
random (2, irrelevant), Zoll AND nodal (0), Zoll AND Gaussian (1), Zoll AND cluster AND projector (1: Canzani–Galkowski–Keeler),
Zoll AND Schrodinger (0), Zoll AND potential (9, none random), "eigenvalue clusters" AND random (3), clusters AND nodal AND
sphere (3), Schrodinger AND sphere AND nodal (1), "spherical harmonics" AND potential AND random (7), "Laplacian plus a
potential" (2), nodal AND "exponential concentration" (4: Lakshmi Priya, Funano–Sakurai, NS09, Rozenshein), nodal AND
concentration AND Gaussian (8), nodal AND "large deviation" (4, all nodal length), nodal AND "lower tail" (0), "lower
concentration" (141; relevant: Rivera–Vanneuville, Beliaev–Muirhead–Rivera), "component count" AND concentration (5),
Hermite AND nodal AND random (6), "harmonic oscillator" AND nodal AND random (4), hemisphere AND nodal AND random (2), and the
newest 60 abstracts with "nodal domains" AND random and with nodal AND components AND Gaussian. Citation index: the 78 works
citing NS09 in 2021–2026 and about 200 of the roughly 230 works citing Weinstein (1977) were scanned by title; the citing works of
Canzani–Hanin (2015) could not be obtained (rate limit). Seven general web searches combined Zoll, Schrödinger, potential,
eigenvalue cluster, Hermite and band-limited with nodal domains, exponential concentration and Nazarov–Sodin. Not read
directly (paywalled): Weinstein (1977), Guillemin (1976, 1978), Colin de Verdière (1979); Guillemin (1981) was read in a
scanned copy, and its Lemma 1 is also stated as Theorem 3.1 of arXiv:2412.16652.

## 8. Steps an auditor should attack hardest

In decreasing order of risk:

1. **Lemma 2.4 (degree localisation).** Three things need checking. First, that the recursion (2.1) holds for *every*
   $k\ne n$, including $k$ far from $n$ and including the term $j=n$ of the sum, where only $a_n\le1$ is available. Second,
   that $\sup_jb_j<\infty$ for each fixed $n$, which the bootstrap needs. Third, the Peetre step
   $(1+|k-n|)^Mv(|k-j|)\le C'_{M+2}(1+|k-j|)^{-2}(1+|j-n|)^M$. Everything in §2 after Lemma 2.2 rests on this lemma.
2. **Proposition 2.5.** Check that the double degree expansion of $W_xW'_y(\Pi^V-\Pi^0)$ converges absolutely, so that
   derivatives may be taken term by term. Check the case analysis for $d_{kl}=\|\Pi_k(\Pi^V-\Pi^0)\Pi_l\|$, especially
   $k=l=n$, where $\Pi_n(\Pi^V-\Pi^0)\Pi_n=-((1-\Pi^V)\Pi_n)^*((1-\Pi^V)\Pi_n)$, and the summation with $M=r+3$. The claimed
   bound is $n^{|W|+|W'|}$, one power of $n$ below the size of $\Pi_n$'s own derivatives; if a power were lost here, Prop. 2.7
   would fail.
3. **Propositions 2.6–2.7.** Check the identity $(-n)_m(n+1)_m=(-1)^mn^{2m}\gamma_{n,m}$, the bound $|\gamma_{n,m}|\le(9/4)^m$
   for all $m$, the split at $m\le n^{1/3}$, the chart identity $n^2|\Phi(\frac un)-\Phi(\frac vn)|^2=|u-v|^2+q_n$ with
   $\|q_n\|_{C^r}=O(n^{-2})$, and that every constant is uniform over frames (Lemma 1.1(i): $\Phi_{x,e}=O\circ\Phi_0$).
4. **§3: the hypotheses of NS16 Theorem 3.** Check that "every chart" in Def. 6 is met with $C^2$ charts only, which matters
   for the $C^{2,2}$ regularity and for Lemma 1.1(ii). Check that non-degeneracy follows from Lemma 3.2 through the Gram
   matrix, and that the limit $k_w(z)=J_0(|D\pi(w)z|)$ has a non-atomic spectral measure. In the use of Theorem 3(iii), check
   the density $1/J_\pi$ and the choice of chart at each point, and check that NS16's normalisation $K_L(x,x)=1$ is applied
   to $f_n=f^V_n/\sqrt{\Pi^V(x,x)}$, not to $f^V_n$. The identification $a=4\pi\nu_{\rm RPW}$ uses only uniqueness of limits in
   probability; check that NS09's $f$ is a positive multiple of $f^0_n$.
5. **§4: transfer and uniformity.**
   * Lemma 4.1: check that the components found in different cells are distinct components of $Z(f+h)$ on the whole
     sphere.
   * Lemma 4.2: check the disjointness of the cells (Taylor bound with $B(\theta_0)$, and the role of $\eta$) and the
     midpoint-rule count.
   * Lemma 4.3: check the elementary sup inequality, the order of derivatives used (covariance derivatives of total order
     $\le8$), and the identification of the limit law on $C^1(\bar Q_T)$.
   * Lemma 4.5': check the uniformity over frames, which is obtained by contradiction along sequences $(n_j,x_j,e_j)$.
   * Lemma 4.4 (Plancherel–Pólya): check that the constant depends neither on $T$ nor on the family of cells, that a cell of
     chart side $T/n$ is split into $\lceil T\rceil^2$ squares of side in $[\frac1{2n},\frac1n]$, and that
     $\|Wu\|^2\le\langle(-\Delta)^{|W|}u,u\rangle$ holds for words of length $\le2$ on $H^V_n$, which is not a sum of eigenspaces
     of $\Delta$.
   * Theorem 4.6: check the order in which the parameters are chosen ($\delta\to T,M,\mu\to\eta,\theta_0\to t,p_0,a_0\to n_1$),
     that $A$ is open, the reverse-Markov step, and that $r=t\sqrt{d_n}\ge2a_0$.
6. **Proposition 6.2 (the second proof of (b)).** It rests on my reading of NS09 §4.3: that the perturbation $g$ enters only
   through Corollary 4.3 on stable disks and through the count of disks where $\max|g|\ge\alpha$. Check this against the
   published text, including §4.4's constraints on the parameters. If the reading is wrong, (b) still stands by §4.
7. **§5.** Check that parametric transversality applies, which needs the 1-jet surjectivity of Lemma 5.1(i) only for the
   value component, and that Alexander duality gives $N+1$ domains for a disjoint union of $N\ge1$ smooth circles.
8. **§6.3 (conditional (c)).** Check the claim that (ML) is the only missing input, by going through NS09 §4 for every use
   of an eigenfunction property. In Remark 6.3, check the heat kernel bound $p_t\le C_1/t$ for $t\le1$, Khasminskii's lemma,
   and the optional stopping (uniform integrability from the exponential moment).
9. **§7 (credit).** Proposition 6.2, and the helper's independent reduction, make (b) a short consequence of the proof of
   NS09 Lemma 4.1 plus a coupling. The proposed sheet texts (§9) therefore say "not stated in the literature as far as we can
   tell" and claim no new method. Decide whether even that is too strong, e.g. if an expert source states the reduction.

## 9. Proposed text for the sheets

Item numbers are left as (N). The progress label is the one the sheets allow before the audits: "claimed, audit pending".

### 9.1 N092 (`problems/N092-*/problem.tex`)

Header line (replaces "No progress yet."):

```latex
\textbf{Our progress:} claimed, audit pending --- partial result: reading (i) for a potential (law of large numbers and
exponential lower tail for the eigenvalue clusters of $-\Delta+V$); see the section \emph{Our progress} below.
```

Section *Our progress* (replaces "No progress yet."):

```latex
\section{Our progress}
claimed, audit pending --- partial result.

\begin{quote}
\textbf{Answer (partial): reading (i) holds for the eigenvalue clusters of $-\Delta+V$ for every smooth real potential $V$, not
necessarily small: $N(f)/\lambda\to a$ in $L^1$, and $\P\{N(f)<(a-\varepsilon)\lambda\}$ is exponentially small in
$\sqrt\lambda$. The upper tail, reading (ii) and the perturbed-metric version remain open.}
\end{quote}

Let $V\in C^\infty(\mathbb S^2)$ be real, $P_V=-\Delta+V$ on the round sphere, and $n>\|V\|_\infty$. The spectrum of $P_V$ in
$[n(n+1)-n,n(n+1)+n]$ consists of exactly $2n+1$ eigenvalues, all within $\|V\|_\infty$ of $n(n+1)$. Let $H^V_n$ be their span,
$\Pi^V_n$ the orthogonal projection onto it, $\Pi_n$ the projection onto the spherical harmonics of degree $n$, and
$f^V_n=\sum_{j=1}^{2n+1}\xi_j\psi_j$ with $(\psi_j)$ an orthonormal basis of $H^V_n$ and $\xi_j$ i.i.d.\ $N(0,1)$; $\lambda=n(n+1)$.
\begin{itemize}
\item[(N)] \emph{Kernel comparison.} $\|\Pi^V_n-\Pi_n\|\le\|V\|_\infty/n$ on $L^2$. For every $r$ there is $C_r(V)$ such that every
derivative of total order $s$, at most $r$ in each variable, of the kernel $\Pi^V_n(x,y)-\Pi_n(x,y)$ is bounded by $C_rn^s$ on
$\mathbb S^2\times\mathbb S^2$ (a relative error $O(1/n)$). The normalised kernel, rescaled by $1/n$ around any point, converges to
$J_0(|u-v|)$ in every $C^r$ on compacts, uniformly in the point, at rate $O(1/n)$.
\item[(N)] \emph{Law of large numbers.} $\E|N(f^V_n)/n^2-a|\to0$; hence $N(f^V_n)/\lambda\to a$ in probability.
\item[(N)] \emph{Exponential lower tail.} For every $\varepsilon>0$ there are $c=c(\varepsilon,V)>0$ and $n_1$ with
$\P\{N(f^V_n)<(a-\varepsilon)n^2\}\le e^{-cn}$ for $n\ge n_1$.
\item[(N)] \emph{Nodal domains.} For large $n$, almost surely $0$ is a regular value of $f^V_n$ and the number of nodal domains is
$N(f^V_n)+1$; so the two previous items hold for nodal domains.
\end{itemize}
The upper tail $\P\{N(f^V_n)>(a+\varepsilon)n^2\}\le e^{-cn}$ remains open. For spherical harmonics it rests on the nodal-length
bound and the Faber--Krahn area bound of \cite{NS09}, which are not available for cluster functions (numerically, cluster
spaces with $V\ne0$ contain functions with arbitrarily small nodal domains). It would follow from exponential bounds for the
number of long components and for the number of small components in a few disks.

\emph{Proof in brief.} Kernel comparison: project the eigenvalue equation onto degree $k$. Multiplication by $V$ is
band-dominated between degrees (exactly banded when $V$ is a polynomial), and a bootstrap gives
$\|\Pi_k\Pi^V_n\|\le C_Mn^{-1}(1+|k-n|)^{-M}$ for $k\ne n$. Summing the degree expansion of the kernel against the sup-norm bounds
for spherical harmonics gives the $C^r$ bound. The exact identity $P_n(p\cdot q)=F_n(n^2|p-q|^2)$, with explicit entire functions
$F_n\to J_0(\sqrt\cdot)$, gives the local limit. Law of large numbers: the kernel comparison verifies the hypotheses of
\cite[Theorem~3]{NS16} in every $C^2$ chart. The limiting density is that of the random plane wave, and comparison with $V=0$ and
\cite[Theorem~1.1]{NS09} identifies the constant as $a$. Lower tail: the lower-deviation step of \cite{NS09} in its isoperimetric
form, as for item (13) of problem N095. It uses bounded counts of stable components in $\asymp n^2$ disjoint cells of size $T/n$
laid out along latitude bands; the mean bound, uniformly over cells, from the local limit; a Plancherel--P\'olya inequality
$\sum_j\sup_{C_j}|u|^2\le C(V)n^2\|u\|_2^2$ on $H^V_n$; and Gaussian isoperimetry in the $(2n+1)$-dimensional coefficient space.
Second proof: $(\Pi_n\Pi^V_n\Pi_n)^{-1/2}\Pi_n$ maps $H^V_n$ unitarily onto $H_n$. So $f^V_n=\eta+h$ with $\eta$ a Gaussian spherical
harmonic and, outside an event of probability $e^{-cn}$, $\sup|h|=O(n^{-1/2})$ relative to the typical size of $f^V_n$. The proof of
\cite[Lemma~4.1]{NS09} uses the perturbation only through its sup norm. Nodal domains: parametric transversality and Alexander
duality.

\emph{Credit.} The law of large numbers is not stated in the literature for any potential. It follows from
\cite[Theorem~3]{NS16} once the kernel comparison is known, and the kernel comparison can also be derived from the averaging
conjugation of Weinstein and Guillemin \cite{Wei77,Gui81}. For the clusters of Zoll metrics the analogous kernel limit is
\cite[Theorem~2 and Corollary~1.2]{CGK25}, whose authors point to \cite{NS16} for nodal statistics. Our proof of the kernel
comparison is elementary. The exponential lower tail is not stated in the literature as far as we can tell (no lower-tail bound
at any speed was known for any perturbation of the round sphere), but no new method is claimed: it follows from the proof of
\cite[Lemma~4.1]{NS09}, read for perturbations that are small in sup norm, together with a coupling to spherical harmonics, which
can be obtained from the conjugation of \cite{Wei77,Gui81} or from the degree localisation above. The first proof is a second,
independent route through \cite[Theorem~1]{NS16} and Gaussian isoperimetry.

Audit record: \texttt{targets/potential-clusters/AUDIT.md}.
```

Bibliography additions:

```latex
\bibitem{Wei77} A.~Weinstein, \emph{Asymptotics of eigenvalue clusters for the Laplacian plus a potential}, Duke Math.\ J.\
\textbf{44} (1977), 883--892.
\bibitem{Gui81} V.~Guillemin, \emph{Band asymptotics in two dimensions}, Adv.\ Math.\ \textbf{42} (1981), 248--282.
\bibitem{CGK25} Y.~Canzani, J.~Galkowski, B.~Keeler, \emph{Asymptotics for the spectral function on Zoll manifolds}, J.\ Spectr.\
Theory \textbf{15} (2025), 995--1044; arXiv:2211.09644.
```

### 9.2 N095 (`problems/N095-*/problem.tex`)

Sentence to add to the *Answer (partial)* quote:

```latex
the same lower tail holds, at speed $n$, for the eigenvalue clusters of $-\Delta+V$ on the round $\mathbb S^2$ for every smooth
potential $V$ (claimed, audit pending);
```

Item in *Our progress*:

```latex
\item[(N)] \emph{Part (b): the lower tail for the eigenvalue clusters of $-\Delta+V$ on $\mathbb S^2$.} Let $V\in C^\infty(\mathbb S^2)$
be real, $n>\|V\|_\infty$, and let $f^V_n$ be the Gaussian random combination, with i.i.d.\ $N(0,1)$ coefficients, of an
orthonormal basis of eigenfunctions of $-\Delta+V$ on the round sphere with eigenvalues in $[n(n+1)-n,n(n+1)+n]$ (there are
exactly $2n+1$ of them); $N(f^V_n)$ is the number of components of $Z(f^V_n)$ and $a$ the constant of \cite[Theorem~1.1]{NS09}.
Then $\E|N(f^V_n)/n^2-a|\to0$, and for every $\varepsilon>0$ there are $c=c(\varepsilon,V)>0$ and $n_1$ with
\[
\P\{N(f^V_n)<(a-\varepsilon)n^2\}\le e^{-cn}\qquad(n\ge n_1).
\]
The same holds for the number of nodal domains. For $V=0$ this is the lower half of \cite[Theorem~1.1]{NS09}; for $V\ne0$ the
ensemble is not an eigenfunction ensemble of the Laplacian. See problem N092.
```

*Proof in brief* paragraph:

```latex
(N): the lower-deviation step of \cite{NS09} in its isoperimetric form, as for (13). The ensemble is not stationary; the
inputs that replace stationarity are as follows. Projecting the eigenvalue equation onto degree $k$ gives the
degree-localisation bound $\|\Pi_k\Pi^V_n\|\le C_Mn^{-1}(1+|k-n|)^{-M}$ for $k\ne n$. It yields a $C^r$ comparison of the
cluster kernel with the degree-$n$ kernel, uniform on $\mathbb S^2\times\mathbb S^2$, and hence the local limit $J_0(|u-v|)$
uniformly over base points. The cells have size $T/n$ and are laid out along latitude bands. Sobolev's inequality on squares of
side $\asymp1/n$, together with $\|\Delta u\|_2\le(n(n+1)+2\|V\|_\infty)\|u\|_2$, gives a Plancherel--P\'olya inequality
$\sum_j\sup_{C_j}|u|^2\le C(V)n^2\|u\|_2^2$ on the cluster. The law of large numbers is \cite[Theorem~3]{NS16}, whose hypotheses
the kernel comparison verifies. Second proof: a unitary map of the cluster onto $H_n$ couples $f^V_n$ with a Gaussian spherical
harmonic, with a sup-norm error of relative size $O(n^{-1/2})$, and the proof of \cite[Lemma~4.1]{NS09} needs only perturbations
that are small in sup norm.
```

*Credit* paragraph:

```latex
(N) is not stated in the literature as far as we can tell: no lower-tail bound at any speed was found for a cluster ensemble
other than spherical harmonics, or for any perturbation of the round sphere, and \cite[\S1.6.3]{NS16} record that exponential
concentration could not be proved beyond eigenfunction ensembles. It is nevertheless a short consequence of published results,
and no new method is claimed: the proof of \cite[Lemma~4.1]{NS09}, read for perturbations that are small in sup norm, applies
once $f^V_n$ is coupled to a Gaussian spherical harmonic, and such a coupling follows from the averaging conjugation of
Weinstein and Guillemin \cite{Wei77,Gui81} or from the degree-localisation bound. The first proof is an independent route
through \cite[Theorem~1]{NS16} and Gaussian isoperimetry; what it adds is the uniform $C^r$ comparison of the cluster kernel
with the spherical-harmonic kernel and the Plancherel--P\'olya inequality on the cluster.
```

Audit-record addition: `item (N): \texttt{targets/potential-clusters/AUDIT.md}`.

## 10. Numerics [numerical] — evidence only

**Files** (all in `code_A/`, each under 1 MB). `cluster_numerics.py` (written by a numerics helper) computes the clusters by
Galerkin, compares the kernels and counts nodal components; `results.txt` holds every table, the exact commands and the PT
run times; `raw_counts_final.txt` and `raw_counts_ext.txt` hold the raw counts. `jet_rank.py` and `jet_rank.txt` (mine) give the
2-jet ranks for Remark 6.4. All runs used `nice -n 10` and 2 threads. After the runs I corrected one explanatory note in
`results.txt` (on the parity of $N$ for $V=0$; marked there); no data were changed.

**Setup.** $V_1=4x+3yz-2z^2$ ($\|V_1\|_\infty=4.230$) and $V_2=6(x^2y-z^3)+3xz$ ($\|V_2\|_\infty=6.246$). The Galerkin basis is
the real spherical harmonics of degree $\le n+14$; the matrix of $V$ is computed by quadrature that is exact for these
polynomials. Raising the truncation to $n+22$ moves the cluster eigenvalues by less than $6\cdot10^{-13}$ and the cluster
space by less than $8\cdot10^{-13}$. The basis was checked against an independent library implementation ($1.4\cdot10^{-14}$),
and the nodal counter returns $N=n$ on $P_n(x\cdot e)$.

**Findings.**
1. *Clusters (K1).* For $n=10,20,30,40,50,60,80$ and both potentials there are exactly $2n+1$ eigenvalues in
   $[n(n+1)-n,n(n+1)+n]$. Their spread $\max|\lambda-n(n+1)|$ tends to $1.39$ ($V_1$) and $0.74$ ($V_2$), far below
   $\|V\|_\infty$, and agrees with the first-order prediction $\max|\mathrm{eig}(\Pi_nV\Pi_n)|$ up to about $2/n^2$.
2. *Operator norm (K2).* $n\|\Pi^V_n-\Pi_n\|$ rises slowly and saturates: $1.360\to1.425$ ($V_1$) and $1.602\to1.705$ ($V_2$)
   for $n=10\to80$, i.e. about $0.34\|V_1\|_\infty$ and $0.27\|V_2\|_\infty$, within the bound $v_\infty$ of Lemma 2.2.
3. *Degree localisation (K3).* $a_k=\|\Pi_k\Pi^V_n\|$ behaves like $Cn^{-\lceil|k-n|/\deg V\rceil}$: $na_{n\pm1}\to1.00$ ($V_1$)
   and $1.20$ ($V_2$); $na_{n\pm2}\to0.22$ and $0.19$; for $V_2$, $na_{n\pm3}\to0.15$. The mass in degrees $\ge n+11$ is at most
   $2.4\cdot10^{-9}$. For polynomial $V$ this is faster in $n$ than Lemma 2.4 asserts, as expected from the exact banding of
   Lemma 2.3(ii).
4. *Kernel (K4, K5).* $\sup_x|\Pi^V_n(x,x)-\frac{2n+1}{4\pi}|$ is about $0.25n^{-3}$ ($V_1$) and $0.45n^{-3}$ ($V_2$), far below
   the $O(1)$ of Prop. 2.5. But $\sup_{x,y}|\Pi^V_n-\Pi_n|$ stays at $0.37$–$0.38$ for every $n$ and is attained at nearly
   antipodal pairs, so the order $n^0$ of Prop. 2.5 for $r=0$ is attained; restricted to geodesic distance $\le\pi/2$ it decays
   like $0.44n^{-1/2}$. $\sup|\nabla_x(\Pi^V_n-\Pi_n)|/n$ stays at $0.32$–$0.34$ and $\sup\|\nabla_x\nabla_y(\Pi^V_n-\Pi_n)\|/n^2$
   at $0.27$–$0.31$, flat in $n$: the orders $n^{|W|+|W'|}$ of Prop. 2.5 are attained for $|W|,|W'|\le1$. These sups are over
   402 base points against a full grid, so they are lower bounds.
5. *Nodal counts (A).* Grid $12n\times24n$, 4-connectivity; also a variant that resolves grid saddles by the bilinear saddle
   value, and recounts on grids 2 and 4 times finer. With 200–1000 samples per pair $(V,n)$, the means of $N/n^2$ for $V=0$ are
   $0.0689, 0.0649, 0.0633, 0.0619, 0.0614, 0.0608$ at $n=20,30,40,60,80,100$. A fit $a+b/n$ over $n\ge30$ gives
   $a=0.0591\pm0.0003$ (4-connectivity) and $0.0586\pm0.0003$ (saddle variant); adding $c/n^2$ gives $0.0595$ and $0.0590$ with
   error $\pm0.0010$. This is consistent with published numerical estimates of about $0.059$ and below the Bogomolny–Schmit
   prediction $0.0624$. For $V_1$ and $V_2$ the means agree with $V=0$ at every $n$ within $1.5$ standard errors of the
   difference; the fitted limits are $0.0584$–$0.0589$ ($V_1$) and $0.0576$–$0.0581$ ($V_2$), with error $\pm0.0005$. The
   4-connectivity count overcounts by about $1\%$ at $n\ge60$, well below the sample standard deviation.
6. *Lower tail (B).* The fraction of samples with $N/n^2<0.8\times$(mean for $V=0$) is $0.22$–$0.26$ ($n=20$), $0.12$–$0.14$
   ($30$), $0.07$–$0.08$ ($40$), $0.01$–$0.02$ ($60$) and at most $0.005$ ($80$), alike for all three potentials; the minimum of
   $N/n^2$ rises from $0.020$ to $0.045$. There is no sign of a lower tail caused by $V$. (Sample sizes this small cannot test an
   exponential rate.)
7. *2-jet rank (Remark 6.4).* At the six points $\pm e_1,\pm e_2,\pm e_3$, for $n=10,20,40$, consider the singular values
   $s_1\ge\dots\ge s_6$ of the $6\times(2n+1)$ matrix $(f(p)/\sigma_n,\ \nabla f(p)/(n\sigma_n),\ \mathrm{Hess}f(p)/(n^2\sigma_n))$
   over an orthonormal basis of $H^V_n$, with the jet taken in the projection chart.
   * $V=0$: $s_6/s_1\le5\cdot10^{-17}$ (rank 5, as it must be).
   * $V_2$: $s_6/s_1$ is in $[5.2,9.3]\cdot10^{-5}$ ($n=10$), $[3.1,6.6]\cdot10^{-6}$ ($n=20$) and $[1.8,4.3]\cdot10^{-7}$ ($n=40$).
   * $V_1$: $s_6/s_1$ is in $[3.9\cdot10^{-7},7.9\cdot10^{-6}]$ ($n=10$), $[3.6\cdot10^{-9},5.0\cdot10^{-7}]$ ($n=20$) and
     $[3.0\cdot10^{-11},3.2\cdot10^{-8}]$ ($n=40$).

   These values are stable to 4–5 digits when the truncation is raised from $n+14$ to $n+30$; they lie above the accuracy of
   the computed cluster spaces (about $10^{-12}$; the smallest value, $3.0\cdot10^{-11}$, by a factor of 30), and the same
   computation for $V=0$ gives $\le5\cdot10^{-17}$. So the hypothesis of Remark 6.4 holds numerically at all 36
   tested triples (potential $V_1$ or $V_2$, $n$, point); by the remark, the corresponding spaces $H^V_n$ contain functions with
   arbitrarily small nodal domains. The sixth direction is
   very weak, though: $s_6/s_1$ decays roughly like $n^{-4}$ for $V_2$ and faster for $V_1$.
   A possible explanation of the much smaller values for $V_1$, which I have not checked: to first order $A_n\approx\Pi_nV\Pi_n$,
   and for $\deg V\le2$ (as for $V_1$; $V_2$ has degree 3) the operator $\Pi_nV\Pi_n$ on $H_n$ is a polynomial of degree $\le2$ in
   the rotation fields (a rank-$\le2$ tensor operator). Then the leading part of the defect $\Delta f(p)+n(n+1)f(p)$ lies in the
   span of the other jet components.
   This fits Remark 6.3: small nodal domains need atypical, finely tuned functions.

---

Version: 2026-12-21 08:55 PT — complete version (§0–§10). STATUS: PROVED for Theorem 1(a), 1(b) and the nodal-domain
version; (c) [failed], proved conditionally on (ML).
