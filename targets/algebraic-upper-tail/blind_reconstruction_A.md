Curated by Paata Ivanisvili

# Blind reconstruction A — target `algebraic-upper-tail` (N095(b), real algebraic ensembles, upper tail)

Role: BLIND RECONSTRUCTOR, **level 1** (hypotheses and claimed conclusions only, from `blind_statements_A.md`).
No file of `targets/algebraic-upper-tail/` other than the brief was opened; no in-flight folder, no pass-candidate file, no `STATE.md`,
no `PROGRESS.md`, no git history of the target was read.

## 0. Verdicts

| Claim | Verdict | Main route (details in the section named) |
|---|---|---|
| P1 (upper tail, $m\ge2$, speed $\sqrt d$) | **VALID** | Item-(10) architecture (cells, truncation, refined Bézout, minimal faces, Jensen, summation lemma) in holomorphic real charts; bulk by Gaussian isoperimetry from the mean and lower tail of item (15) (speed $d^{m/2}$); complex suprema by a Gaussian quadratic form (on-diagonal Bergman asymptotics only); real values decorrelated by Ma–Marinescu at real points. Speed $\sqrt d$ from the cell-count tails $e^{-ck^{1/m}}$. §8 |
| P2 (components of diameter $\ge\delta d^{-1/2}$, speed $d^{s_m}$) | **VALID** | As P1; a large component in a cell meets the $(m-1)$-skeleton of a $\delta$-fine subdivision, so its count has tails $e^{-ck^{1/(m-1)}}$ (exponential for $m=2$). §9 |
| P3 (double cover) | **VALID** | $\tilde N_d\le2N_d$, and $\tilde N^{\ge\delta}_d\le2N^{\ge\delta}_d$ for $d\ge(\delta/\rho_0)^2$ (small components lift isometrically over convex balls). §10 |
| P4 (two-sided, $m\ge2$) | **VALID** | P1 plus the lower tail of item (15) (speed $d^{m/2}$). §10 |
| P5 (real zeros, $m=1$) | **VALID** | Same as P1 with $m=1$: no seam or grid faces (finite sets, a.s. no zeros), edge counts with exponential tails (Jensen), bulk by isoperimetry; two-sided with item (15). §11 |
| P6 (novelty) | **VALID as far as the searches reach** | 34 arXiv queries plus abstracts; closest: Ancona (real curves, faster than every power, not exponential), rarefaction (counts $\asymp d^m$), AGLS25 (volumes). §12 |

## Reading record
- 10:15 PT: `targets/ROLES.md`, the brief.
- 10:15–10:22 PT: the sheet `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex` (items (1)–(21), proofs in brief,
  credits, "Still open").
- 10:22–10:28 PT (allowed): `targets/kostlan-upper-tail/blind_reconstruction_A.md` in full (cited below as **KUT-B**);
  `targets/kodaira-lower-tail/AUDIT.md` (first 60 lines) and `targets/kodaira-lower-tail/blind_reconstruction_A.md` §§0–5 (cited as **KLT15-B**);
  `targets/nodal-concentration-bf/constructor_B.md`, the lines on (B6), (B11) and Lemma T (cited as **BF-B**).
- 10:25 PT: arXiv source of Ma–Marinescu arXiv:1310.3776 downloaded to `/tmp` (my own folder `/tmp/aut_blindA_7q/`), Theorem 0.1 and the
  definition of the $\mathcal C^k$-seminorm read (lines 170–235 of the source).
- 10:26–10:31 PT: arXiv API searches (`code_blind_A/lit_search.py`, `lit_search2.py`; raw output in `/tmp/aut_blindA_7q/` only).
- 10:38–10:42 PT: the brief's claims section re-read; KUT-B Proposition 5.1 and Proposition 6.1, Steps 1–4, re-read; the sheet's lines on BDFZ20, ANW25 and the
  bibliography entry of ANW25; abstracts of arXiv:2402.08773 and 1709.06760 fetched to `/tmp/aut_blindA_7q/`.
- 10:49–10:51 PT: KLT15-B §7 (L4, real curves) and §9 (literature check of item (15)).
- Not opened: every other file under `targets/` (in particular nothing else in `targets/algebraic-upper-tail/`).

## 1. Setting and notation

$m=\dim_{\mathbb C}X$; $c_X,c_L,h$, $\omega=\frac i{2\pi}R^h>0$, $g_\omega=\omega(\cdot,J\cdot)$ on $X$, $g=\pi g_\omega$ on $\mathbb RX$; $dV=\omega^m/m!$;
$\langle s,t\rangle=\int_Xh^d(s,t)\,dV$. $H_d:=\mathbb RH^0(X,L^d)$, $D_d=\dim_{\mathbb R}H_d$, $(S_j)$ a real orthonormal basis, $f=s_d=\sum_j\xi_jS_j$ with
$\xi\sim N(0,I_{D_d})$; $H_d$ is identified with $\mathbb R^{D_d}$ through $(S_j)$, so the $L^2$ norm $\|\cdot\|$ is the Euclidean norm of coefficient vectors
(the Cameron–Martin norm of $f$). $B_d(z):=\sum_j|S_j(z)|^2_{h^d}$ and $P_d(z,z'):=\sum_jS_j(z)\otimes S_j(z')^*$ for $z,z'\in X$.
$d_X$ is the $g_\omega$-distance on $X$, $d_g$ the intrinsic $g$-distance on $\mathbb RX$, $B_X(z,r)$ a $d_X$-ball. $Z:=Z(f)\cap\mathbb RX$; $N_d$, $N^{\ge\delta}_d$,
$\tilde N_d$, $\tilde N^{\ge\delta}_d$, $\nu=\nu_{BF}$ and $V_d=\operatorname{vol}_g(\mathbb RX)d^{m/2}$ are as in the brief. For a function $u$ and a compact $K$ (in a domain of $u$),
$N(u;K)$ is the number of components of $Z(u)$ contained in $K$; for $A\subset\mathbb RX$, $N(f;A)$ is the number of components of $Z$ contained in $A$.
For a section $s$ and a frame $e$ of $L^d$ on an open set, $s/e$ is the function $a$ with $s=a\,e$. Constants called $C,c$ depend only on
$(X,c_X,L,c_L,h)$ and on the parameters named; they may change from line to line.

## 2. Imported results: exact statements and hypothesis checks

### 2.1 Real structure (KLT15-B §1, F1–F3; general $(X,c_X,L,c_L,h)$, nothing specific to $\mathbb CP^m$)
- **F1.** $c_X^*\omega=-\omega$ and $c_X$ is a $g_\omega$-isometry; $\mathbb RX=\operatorname{Fix}(c_X)$ is a closed totally geodesic submanifold of $(X,g_\omega)$ of real dimension $m$.
- **F2.** The Chern connection of $(L,h)$ commutes with the real structure.
- **F3.** A real orthonormal basis of $H_d$ is a complex orthonormal basis of $H^0(X,L^d)$, so $P_d$ is the Schwartz kernel (for $dV$) of the
  orthogonal projection $L^2(X,L^d)\to H^0(X,L^d)$, and for $x,y\in\mathbb RX$ and real unit vectors $e_x\in\mathbb RL^d_x$, $e_y\in\mathbb RL^d_y$:
  $\mathbb E[h^d(f(x),e_x)h^d(f(y),e_y)]=h^d(P_d(x,y)e_y,e_x)\in\mathbb R$, and $\operatorname{Var}h^d(f(x),e_x)=B_d(x)$.

*Consequence used below.* If $e,e'$ are real frames of $L^d$ near $x,y\in\mathbb RX$ (real: $c_L\circ e=e\circ c_X$), then $f/e=h^d(f,e)/|e|^2$ and
$$\mathbb E[(f/e)(x)(f/e')(y)]=\frac{h^d(P_d(x,y)e'(y),e(x))}{|e(x)|^2|e'(y)|^2},\qquad\Bigl|\mathbb E[(f/e)(x)(f/e')(y)]\Bigr|\le\frac{|P_d(x,y)|}{|e(x)||e'(y)|}.\tag{2.1}$$

### 2.2 Bergman-kernel estimates (with normalisations)
- **(BK0) On the diagonal, at all points of $X$ (complex points included).** Dai–Liu–Ma, Thms 0.1/0.3, as quoted and checked in KLT15-B I1:
  $d^{-m}B_d(z)=1+O(1/d)$ uniformly in $z\in X$. Hypotheses (checked in KLT15-B I1 and re-checked here): $X$ compact Kähler, $g^{TX}=g_\omega$, so the
  almost complex structure $\mathbf J$ defined by $\omega(u,v)=g^{TX}(\mathbf Ju,v)$ equals $J$; $(L,h)$ holomorphic with its Chern connection and
  $\frac{\sqrt{-1}}{2\pi}R^L=\omega$; $E=\mathbb C$; $dv_X=dV$; $n=m$, $p=d$. *Use:* $B_d(z)\le2d^m$ for all $z\in X$ and $d\ge d_0$; $B_d$ is the variance
  of $f$ at $z$ measured in $h^d$.
- **(BK1) Near the diagonal, at real points (local limit).** KLT15-B L0 (from Dai–Liu–Ma Thm 3.18′ with $k=0$, $q\le2$; the model kernel has no phase on
  $T_{x_0}\mathbb RX$ because $\omega|_{T\mathbb RX}=0$): for $x_0\in\mathbb RX$, a $g$-orthonormal basis $(\varepsilon_j)$ of $T_{x_0}\mathbb RX$, $x_u=\exp_{x_0}(\sum_ju_j\varepsilon_j/\sqrt d)$
  and the real unit frame $e$ of $\mathbb RL^d$ obtained by parallel transport along radial geodesics,
  $c_d(u,v):=d^{-m}\mathbb E[(f/e)(x_u)(f/e)(x_v)]$ satisfies $\sup_{x_0\in\mathbb RX}\|c_d-e^{-|u-v|^2/2}\|_{C^q(B_R\times B_R)}\le C(R,q)d^{-1/2}$.
  With the chain-rule step of KLT15-B Lemma 4.4: if $\varphi$ is a chart of $\mathbb RX$, $p=\varphi(y_p)$ with $y_p$ in a fixed compact set, $G(y)$ the matrix of $g$ in the chart
  and $A_p=G(y_p)^{1/2}$, then $F_p(y):=d^{-m/2}(f/e^{\rm DLM}_p)(\varphi(y_p+y/\sqrt d))$ has covariance $k_p(y,y')$ with
  $$\sup_p\|k_p(y,y')-e^{-|A_p(y-y')|^2/2}\|_{C^2(\{|y|,|y'|\le R\})}\to0\qquad(d\to\infty).\tag{2.2}$$
  [KLT15-B write this for base points that are grid points of cells, but the proof uses only L0, which is uniform in the base point, and the smoothness of
  $(y,p)\mapsto\exp_p^{-1}(\varphi(y))$ (in a $g$-orthonormal frame at $p$) near the diagonal: $\varphi(y_p+y/\sqrt d)=x_{\Psi_p(y)}$ with
  $\Psi_p(y)=B_py+d^{-1/2}R_p(y)$, $B_p^TB_p=G(y_p)$, $R_p$ bounded in $C^3$ uniformly in $p$, so $k_p(y,y')=c_d(\Psi_p(y),\Psi_p(y'))$; it holds verbatim for every base
  point in a compact subset of the chart.]
- **(BK2) Off the diagonal (Ma–Marinescu, arXiv:1310.3776, Theorem 0.1; statement read in the source).** Let $(X,\omega)$ be symplectic of real dimension
  $2n$, $(L,h^L,\nabla^L)$ with $R^L=-2\pi\sqrt{-1}\,\omega$, $J$ compatible with $\omega$, $g^{TX}$ a $J$-invariant metric, $(X,g^{TX})$ complete, $R^L,R^E,J,g^{TX}$ of
  bounded geometry, and $\sqrt{-1}R^L(\cdot,J\cdot)>\varepsilon g^{TX}$. Then there are $c_{\rm MM}>0$, $p_0$ and, for every $k$, $C_k$ with
  $|P_p(x,x')|_{\mathcal C^k}\le C_kp^{n+k/2}\exp(-c_{\rm MM}\sqrt p\,d(x,x'))$ for all $p\ge p_0$ and all $x,x'\in X$, where $P_p$ is the kernel (for $dv_X$) of the
  projection onto $\ker D_p$ and $|\cdot|_{\mathcal C^k}$ is the sum of the norms of the derivatives of order $\le k$ taken with the connections induced by $\nabla^L$ and
  the Levi-Civita connection. *Check:* $X$ compact, so complete with bounded geometry; $R^L=-2\pi\sqrt{-1}\omega$ is $\omega=\frac i{2\pi}R^h$; $J$ is the complex
  structure and $g^{TX}=g_\omega$; $\sqrt{-1}R^L(\cdot,J\cdot)=2\pi g_\omega>\pi g_\omega$; $E=\mathbb C$; in the Kähler case with $g^{TX}=g_\omega$ and the Chern connection
  $\ker D_p=H^0(X,L^p)$ for large $p$ (DLM §4.1, (d1), quoted in KLT15-B I1), so $P_p=P_d$ ($n=m$, $p=d$). *Use:* only at **real** points $x,x'\in\mathbb RX$ and
  with $k\le2$. No off-diagonal estimate at complex points is used anywhere (complex points enter only through (BK0) and §2.3).

### 2.3 Sub-mean-value inequality at scale $d^{-1/2}$ (KLT15-B Lemma 4.2)
There are $C_0,d_0$ depending only on $(X,L,h)$ such that for $d\ge d_0$, every $s\in H^0(X,L^d)$ and **every $z\in X$**:
$|s(z)|^2_{h^d}\le C_0d^m\int_{B_X(z,d^{-1/2})}|s|^2_{h^d}\,dV$. (Proof there: plurisubharmonicity of $|F e^{-dQ_z/2}|^2$ in a holomorphic frame, with $Q_z$
the holomorphic part of the second-order Taylor polynomial of the potential at $z$; only holomorphy and the local Kähler potential are used.)

### 2.4 Results of item (15) (verified; KLT15-B L1, L2, §5; general $(X,L,h)$)
- **(M1)** For every $m\ge1$ and $\eta>0$ there are $c,C$ with $\mathbb P\{N_d<(\nu-\eta)V_d\}\le Ce^{-cd^{m/2}}$ for all $d\ge1$.
- **(M2)** $\mathbb EN_d=(\nu+o(1))V_d$ (for $m=1$: $\nu=1/\pi$, $V_d=\operatorname{length}_g(\mathbb RX)\sqrt d$).
- **(M3)** For $d\ge d_0$ the set $R_d$ of coefficient vectors for which $0$ is a regular value of $f|_{\mathbb RX}$ is open and of full measure, and $N_d$ is measurable.
- **(M4) Consequence: $N_d/V_d\to\nu$ in probability.** Let $X_d=N_d/V_d$ and $0<\eta'<\eta$. Then
  $\mathbb EX_d\ge(\nu-\eta')\mathbb P\{X_d\ge\nu-\eta'\}+(\eta+\eta')\mathbb P\{X_d>\nu+\eta\}$, so by (M1), (M2)
  $\limsup_d\mathbb P\{X_d>\nu+\eta\}\le\eta'/(\eta+\eta')$; let $\eta'\downarrow0$. With (M1) this gives $X_d\to\nu$ in probability.

### 2.5 Tools that are not specific to any ensemble
- **(T1) Tall and short components** (KUT-B Lemma 4.1, generalising BF-B Lemma T; uses Jordan–Brouwer, a flow box, Sard and the refined Bézout theorem).
  Let $k\ge2$, $K\subset\mathbb R^k$ compact convex, $O\supset K$ open, $u\in C^2(O)$ with $\nabla u\ne0$ on $Z(u)$. (i) $N(u;K)\le\#\{x\in K$ local extremum of
  $u$, $u(x)\ne0\}$; (ii) if $P$ is a real polynomial of degree $\le D$ ($D\ge1$) and $|u-P|\le\tau$ on $K$, then $N(u;K)\le2(D-1)^k+E_{2\tau}(u;K)$, where
  $E_\eta(u;K)=\#\{x\in K$ local extremum of $u$, $0<|u(x)|\le\eta\}$. (Its proof uses the flow box of the KLT stability lemma 9.1, a deterministic construction;
  nothing in it depends on the ensemble.) Here it is applied with $O=(-2,2)^k\supset K_\sigma$, where $\nabla u_\sigma\ne0$ on $Z(u_\sigma)$ a.s. by Lemma 4.5.
- **(T2) Minimal faces** (KUT-B Lemma 4.2). KUT-B state it for closed subsets of $\mathbb S^m$; the proof uses only the definitions and holds verbatim in any
  Hausdorff space $E$ (here $E=\mathbb RX$): let $\mathfrak F$ be a finite family of closed subsets $\sigma\subset E$, each with $\dim\sigma\in\{0,\dots,m\}$ and a subset
  $\operatorname{relint}\sigma$, such that $\sigma\setminus\operatorname{relint}\sigma$ is a union of members of smaller dimension and $\operatorname{relint}\sigma=\sigma$ when $\dim\sigma=0$; let $Z\subset E$ be
  closed and disjoint from the $0$-dimensional members, and $\mathcal G$ a set of components of $Z$ meeting $\bigcup_{\mathfrak F}\sigma$. Then
  $\#\mathcal G\le\sum_{\sigma\in\mathfrak F,\dim\sigma\ge1}\#\{\text{components of }Z\cap\sigma\text{ contained in }\operatorname{relint}\sigma\}$; moreover a $\Gamma\in\mathcal G$ whose minimal face
  $\sigma_\Gamma$ has dimension $m=\dim E$ satisfies $\Gamma\subset\operatorname{relint}\sigma_\Gamma$.
- **(T3) Truncated sums** (KUT-B Lemma 7.1). Let $a\in(0,1]$, $C\ge1$, $c>0$, $P\in\mathbb N$, $\eta>0$, $(S_j)_{j\in J}$ $\mathbb Z_{\ge0}$-valued, $J=J_1\sqcup\dots\sqcup J_P$, and
  suppose $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BCe^{-ck_j^a}$ for each $l$, $B\subset J_l$ and integers $k_j\ge1$. (i) There is $M_0(C,c,a,\eta,P)$ such that for
  integers $M\ge M_0$ and $|J|\ge P/\eta$: $\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$. (ii) If $\eta\ge\eta_0(C,c,a,P):=2PC\sum_{k\ge1}e^{-(c/2)k^a}$
  and $|J|\ge P/\eta$, then $\mathbb P\{\sum_JS_j\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$.
- **(T4) Jensen** (BF-B (B6)): if $\phi$ is holomorphic near $\{|\zeta|\le\varrho\}$ and $\phi(0)\ne0$, the number of zeros in $\{|\zeta|\le\varrho/2\}$ is at most
  $\log_2(\max_{|\zeta|=\varrho}|\phi|/|\phi(0)|)$.
- **(T5) Gaussian isoperimetry** (Sudakov–Tsirelson, Borell; KLT15-B G1): for the standard Gaussian measure $\gamma$ on $\mathbb R^D$ and a Borel set $A$ with
  $\gamma(A)\ge\Phi(a)$, $\gamma(\{x:\operatorname{dist}(x,A)<\varrho\})\ge\Phi(a+\varrho)$. It extends to sets $A$ measurable for the completion of $\gamma$ (apply it to a Borel
  $A'\subset A$ with $\gamma(A\setminus A')=0$; the neighbourhood of $A'$ is contained in that of $A$).
- **(T6) Bulinskaya** (NS16 §5.3, KLT15-B I2): for a centred Gaussian field with $C^{1+}$ paths on an open subset of $\mathbb R^k$ whose vector $(u(x),\nabla u(x))$ is
  non-degenerate, a.s. $0$ is not a critical value.
- **(T7) Measurability** (BF-B (B11)): for a field with $C^2$ paths and a.s. $|u|+|\nabla u|>0$ on $\bar U$ ($U$ bounded open), $N(u;U)$ is an a.s. finite random
  variable; counts in closed boxes are decreasing limits of counts in open neighbourhoods, hence random variables.
- **(T8) Gaussian quadratic forms** (elementary). If $T$ is symmetric on $\mathbb R^D$ with $0\le T\le I$ and $\xi\sim N(0,I_D)$, then
  $\mathbb Ee^{\langle\xi,T\xi\rangle/4}=\prod_i(1-\lambda_i/2)^{-1/2}\le e^{\operatorname{tr}T/2}$ (eigenvalues $\lambda_i\in[0,1]$, and $-\log(1-y)\le2y$ for $y\in[0,\frac12]$).
- **(T9) Cauchy estimates** (as in the proof of KUT-B Lemma 3.1(iii),(iv), which uses only holomorphy on polydiscs). For $\Psi$ holomorphic near the closed
  polydisc $D_k(2\varrho)=\{w\in\mathbb C^k:|w_l|\le2\varrho\}$, $\varrho\ge1$, with $\Psi^*=\max_{D_k(2\varrho)}|\Psi|$: the Taylor polynomial $T_n$ of degree $<n$ at $0$ satisfies
  $\sup_{[-\varrho,\varrho]^k}|\Psi-T_n|\le C_k2^{-n/2}\Psi^*$. Cauchy's inequality: $|\partial^\beta\Psi(t)|\le\beta!\,r^{-|\beta|}\max_{t+D_k(r)}|\Psi|$; in particular
  $|\nabla\Psi(t)|^2\le k\max_{t+D_k(1)}|\Psi|^2$ and $\|D^2\Psi(t)\|_{\rm op}\le2k\max_{t+D_k(1)}|\Psi|$.

### 2.6 What in KUT-B is specific to Kostlan's ensemble or to the round sphere, and is not used here
KUT-B Lemmas 3.1–3.4 (exact kernel $(z\cdot w)^n$, projective angle, the KLT white-noise kernel), KLT 6.2–6.4 (white noise and finite-range cut-off),
7.3–7.4, 8.1–8.3 (cube-sphere cells, gnomonic charts and transition maps, great $k$-spheres as faces), 9.4–9.5 (Hoeffding over colour classes, few
bad cells for the remainder), 10.1–10.2 (uniform moment and Bulinskaya bounds for Kostlan), the antipodal symmetry (H3), NS16 Theorem 3 for Kostlan's
mean, and Proposition 8.2. KUT-B Propositions 5.1, 6.1, Corollaries 6.2–6.3 and Lemma 8.1 rest on these; they are re-proved below (§§5–7) with
the inputs of §§2.2–2.4, keeping their deterministic skeleton (T1)–(T3). The KLT stability lemma 9.1 is replaced by my Lemma S (§5.1). The
inputs taken from KLT15-B (§§2.1–2.4) concern the general real algebraic setting; none is specific to $\mathbb CP^m$.

## 3. Geometry: charts, normalised frames, cells, faces

### 3.1 Holomorphic real charts and real frames
**Lemma 3.1.** There are finitely many holomorphic embeddings $\phi_\alpha:\Omega_\alpha\to X$ ($1\le\alpha\le I$), $\Omega_\alpha\subset\mathbb C^m$ open and invariant under
conjugation, with $\phi_\alpha(\bar\zeta)=c_X(\phi_\alpha(\zeta))$, and real holomorphic frames $e_\alpha$ of $L$ on $\phi_\alpha(\Omega_\alpha)$ ($c_L\circ e_\alpha=e_\alpha\circ c_X$), such that
with $T:=[-4,4]^m+i[-r_0,r_0]^m\subset\Omega_\alpha$ ($r_0\in(0,1]$): $\mathbb RX=\bigcup_\alpha\phi_\alpha((-1,1)^m)$; $\phi_\alpha$ maps $\Omega_\alpha\cap\mathbb R^m$ onto an open subset of
$\mathbb RX$; $\psi_\alpha:=-\log|e_\alpha|^2_h\circ\phi_\alpha$ satisfies $\psi_\alpha(\bar\zeta)=\psi_\alpha(\zeta)$ and $\|\psi_\alpha\|_{C^3(T)}\le A$; and there is $L_0\ge1$ with
$d_X(\phi_\alpha(\zeta),\phi_\alpha(\zeta'))\le L_0|\zeta-\zeta'|$ on $T$ and $L_0^{-1}|y-y'|\le d_g(\phi_\alpha(y),\phi_\alpha(y'))\le L_0|y-y'|$ on $[-4,4]^m$.

*Proof.* At $x\in\mathbb RX$ take holomorphic coordinates $w$ centred at $x$ with $dw_x(T_x\mathbb RX)=\mathbb R^m$ (possible after a complex-linear change, since
$T_x\mathbb RX$ is totally real of dimension $m$, F1). Then $z:=\frac12(w+\overline{w\circ c_X})$ is holomorphic ($c_X$ is antiholomorphic), $z\circ c_X=\bar z$, and
$dz_x$ is complex-linear and equals $\operatorname{Re}dw_x$ on $T_x\mathbb RX$, an isomorphism onto $\mathbb R^m$; as $T_xX=T_x\mathbb RX\otimes\mathbb C$, $z$ is a local biholomorphism, and its
inverse, rescaled, is a chart with $\phi(\bar\zeta)=c_X\phi(\zeta)$. Real points of the chart domain map into $\operatorname{Fix}c_X=\mathbb RX$, and $\phi|_{\mathbb R^m}$ is an embedding
into the $m$-manifold $\mathbb RX$, hence open. For a holomorphic frame $e$ near $x$ with $e(x)\in\mathbb RL_x$, $e':=\frac12(e+c_L\circ e\circ c_X)$ is holomorphic, real and
non-vanishing near $x$. $|e_\alpha(c_Xp)|_h=|c_Le_\alpha(p)|_h=|e_\alpha(p)|_h$ gives $\psi_\alpha(\bar\zeta)=\psi_\alpha(\zeta)$. Compactness of $\mathbb RX$ gives finitely many charts, and
shrinking/rescaling gives the uniform bounds (the bi-Lipschitz bounds hold on a neighbourhood of the compact $[-4,4]^m$ where $\phi_\alpha$ is an embedding; the upper
bound for $d_g$ is the length of the image of the segment). $\square$

*Distances.* On $\mathbb RX$: $d_X\le\pi^{-1/2}d_g$ (paths in $\mathbb RX$ are paths in $X$, $g=\pi g_\omega$), and $d_g\le C_Xd_X$: for $d_X(x,y)<\operatorname{inj}(X)$ the minimising
$g_\omega$-geodesic is unique, $c_X$ maps it to a minimising geodesic with the same endpoints (F1), so it lies in $\mathbb RX$ and $d_g=\sqrt\pi d_X$; otherwise
$d_g\le\operatorname{diam}_g(\mathbb RX)\le\frac{\operatorname{diam}_g\mathbb RX}{\operatorname{inj}X}\,d_X$. **Packing:** there are $v_1,v_2>0$ with $v_1r^m\le\operatorname{vol}_gB_g(x,r)\le v_2r^m$ for $x\in\mathbb RX$, $r\le r_1$, hence
for points $x_l\in\mathbb RX$ pairwise at $d_g$-distance $\ge D/\sqrt d$ ($D\ge1$) and every $x\in\mathbb RX$, $t\ge0$:
$$\#\{l:\sqrt d\,d_g(x,x_l)\le t\}\le B_*(1+t/D)^m,\qquad \sum_le^{-c\sqrt d\,d_g(x,x_l)}\le S_*(c),\qquad\sum_{l:\sqrt d d_g(x,x_l)\ge t_0}e^{-c\sqrt d\,d_g(x,x_l)}\le B_*\!\!\sum_{t\ge\lfloor t_0\rfloor}\!\!(2+t)^me^{-ct}\tag{3.1}$$
with $B_*,S_*$ independent of $D\ge1$, $d$ and the points (compare volumes of disjoint balls of radius $\frac D{2\sqrt d}$; for radii $>r_1$ use $\operatorname{vol}_g\mathbb RX<\infty$; sum over unit shells).

### 3.2 Frames normalised at a real point; the rescaled holomorphic coefficient
For $c=\phi_\alpha(y_c)$ with $y_c\in[-3,3]^m$ put $g_c(\zeta):=\frac12\bigl(\psi_\alpha(y_c)+\sum_j\partial_{x_j}\psi_\alpha(y_c)(\zeta_j-y_{c,j})\bigr)$ (real coefficients),
$e_c:=e_\alpha\,e^{g_c\circ\phi_\alpha^{-1}}$ (a real holomorphic frame) and $\varphi_c:=-\log|e_c|^2_h\circ\phi_\alpha=\psi_\alpha-2\operatorname{Re}g_c$. Then $\varphi_c(y_c)=0$ and $d\varphi_c(y_c)=0$:
the $x$-derivatives cancel by construction, and the $\operatorname{Im}\zeta$-derivatives of $\psi_\alpha$ vanish on $\mathbb R^m$ because $\psi_\alpha(\bar\zeta)=\psi_\alpha(\zeta)$, while those of
$\operatorname{Re}g_c$ vanish because $g_c$ has real coefficients. As $T$ is convex and $\|\psi_\alpha\|_{C^3(T)}\le A$,
$$|\varphi_c(\zeta)|\le A_1|\zeta-y_c|^2,\qquad|d\varphi_c(\zeta)|\le A_1|\zeta-y_c|\qquad(\zeta\in T).\tag{3.2}$$
The **rescaled holomorphic coefficient** of $f$ at $c$ is $\Phi_c(w):=d^{-m/2}(f/e_c^d)(\phi_\alpha(y_c+w/\sqrt d))$ for $w\in\mathbb C^m$ with $y_c+w/\sqrt d\in T$, i.e. for
$|w|\le r_0\sqrt d$ when $d$ is large. It is holomorphic, real for real $w$ (real section, real frame), and
$$|\Phi_c(w)|^2=d^{-m}|f(z)|^2_{h^d}e^{d\varphi_c(\zeta)}\le d^{-m}|f(z)|^2_{h^d}e^{A_1|w|^2},\qquad z=\phi_\alpha(\zeta),\ \zeta=y_c+w/\sqrt d.\tag{3.3}$$
For a section $s$ (e.g. a perturbation) we write $\Phi_c[s]$ for the same expression with $s$ in place of $f$. On $\mathbb R^m$, $Z(\Phi_c)=\sqrt d(\phi_\alpha^{-1}(Z)-y_c)$
(the frame does not vanish).

### 3.3 Seams and cells
Fix $s\in4\mathbb N$, $s\ge16L_0$ (so centres of grid cubes of one chart are $\ge s/(L_0\sqrt d)\ge1/\sqrt d$ apart in $d_g$), and put $\ell=s/\sqrt d$. Let $W_\alpha:=\phi_\alpha((-1,1)^m)\setminus\bigcup_{\beta<\alpha}\phi_\beta([-1,1]^m)$ (open) and $\Sigma:=\bigcup_\alpha\phi_\alpha(\partial[-1,1]^m)$.
(a) The $W_\alpha$ are pairwise disjoint; (b) $\mathbb RX\setminus\bigcup_\alpha W_\alpha\subset\Sigma$; (c) $\partial W_\alpha\subset\Sigma$. [(a): $W_\alpha$ misses $\phi_\beta([-1,1]^m)\supset W_\beta$ for $\beta<\alpha$.
(b): for $x\notin\Sigma$ let $\alpha$ be minimal with $x\in\phi_\alpha([-1,1]^m)$ (exists by the covering); then $x\in\phi_\alpha((-1,1)^m)$, so $x\in W_\alpha$. (c): $\partial(U\setminus F)\subset\partial U\cup\partial F$,
and the boundary in $\mathbb RX$ of $\phi_\beta([-1,1]^m)$ and of $\phi_\beta((-1,1)^m)$ is $\phi_\beta(\partial[-1,1]^m)$.]

Let $G_\alpha$ be the set of grid cubes $Q=p_Q+[0,\ell]^m$, $p_Q\in\ell\mathbb Z^m$, with $Q\cap[-1,1]^m\ne\varnothing$ (so $Q\subset[-2,2]^m$ for $d\ge s^2$). **Bulk cells**:
$J_\alpha:=\{Q\in G_\alpha:\phi_\alpha(Q)\subset W_\alpha\}$, $J:=\bigsqcup_\alpha J_\alpha$. **Boundary cubes**: $J^\partial_\alpha:=\{Q\in G_\alpha:Q\cap\phi_\alpha^{-1}(W_\alpha)\ne\varnothing,\ \phi_\alpha(Q)\not\subset W_\alpha\}$,
$J^\partial:=\bigsqcup_\alpha J^\partial_\alpha$. For $Q\in G_\alpha$: $C_Q:=\phi_\alpha(Q)$, $C_Q^\circ:=\phi_\alpha(\operatorname{int}Q)$, $y_Q$ the centre of $Q$, $c_Q:=\phi_\alpha(y_Q)$, and $Q^{+}:=p_Q+[-1,s+1]^m/\sqrt d$,
$C_Q^+:=\phi_\alpha(Q^+)$. The **cell function** is $u_Q(t):=\Phi_{c_Q}(t)$, $t\in[-\frac s2-1,\frac s2+1]^m$ (so $u_Q(\sqrt d(y-y_Q))$ is the rescaled coefficient of $f$
at $y\in Q^+$, and $N(f;C_Q)=N(u_Q;[-\frac s2,\frac s2]^m)$, $N(f;C_Q^+)=N(u_Q;[-\frac s2-1,\frac s2+1]^m)$ by the chart homeomorphism, KUT-B §2.1 "counts in charts").

**Lemma 3.2 (cells).** For $d\ge d_1(s)$: (i) the sets $C_Q^\circ$, $Q\in J$, are pairwise disjoint; (ii) each $C_Q$ contains $B_g(c_Q,\frac{s}{2L_0\sqrt d})$ and lies in
$B_g(c_Q,\frac{L_0\sqrt ms}{\sqrt d})$, and $C_Q^+\subset B_g(c_Q,\frac{2L_0\sqrt ms}{\sqrt d})$; (iii) $c_Js^{-m}d^{m/2}\le|J|\le C_Js^{-m}d^{m/2}$ with $c_J,C_J$ independent of $s$;
(iv) $|J^\partial|\le C_\Sigma s^{1-m}d^{(m-1)/2}$; (v) for $D\ge1$, $J$ (and $J^\partial$) splits into $P(D,s)\le1+I\,B_*(1+2L_0^2D)^m$ classes in each of which the centres
are pairwise at $d_g$-distance $>D/\sqrt d$.

*Proof.* (i) Interiors of distinct grid cubes are disjoint, and cells of different charts lie in disjoint $W_\alpha$. (ii) Bi-Lipschitz bounds of Lemma 3.1
(the $d_g$-distance from $c_Q$ to $\phi_\alpha(\partial Q)$ is $\ge L_0^{-1}\ell/2$, and $\phi_\alpha(\operatorname{int}Q)$ is open and connected). (iii) Upper bound: disjoint cells contain
disjoint balls of volume $\ge v_1(s/(2L_0))^md^{-m/2}$. Lower bound: $\phi_\alpha^{-1}(\partial W_\alpha)\cap[-2,2]^m\subset\phi_\alpha^{-1}(\Sigma)$ is contained in a finite union of images
of $(m-1)$-dimensional boxes under the Lipschitz maps $\phi_\alpha^{-1}\circ\phi_\beta$, so its Euclidean $\sqrt m\ell$-neighbourhood has volume $\le C\ell$; a point of
$\phi_\alpha^{-1}(W_\alpha)$ outside it lies in a cube of $J_\alpha$. Hence $\operatorname{vol}_g(\mathbb RX\setminus\bigcup_JC_Q)\le\operatorname{vol}_g\Sigma+C\ell=C\ell$ and
$|J|\ge(\operatorname{vol}_g\mathbb RX-C\ell)/\max\operatorname{vol}_gC_Q\ge c_Js^{-m}d^{m/2}$ for $d\ge d_1(s)$. (iv) A cube of $J^\partial_\alpha$ is connected and meets $\phi_\alpha^{-1}(W_\alpha)$ and
its complement, hence meets $\phi_\alpha^{-1}(\partial W_\alpha)\subset\phi_\alpha^{-1}(\Sigma)$; a Lipschitz image of an $(m-1)$-box meets $\le C\ell^{1-m}$ grid cubes. (v) By (ii) and (3.1)
(centres of cells of one chart are $\ge\ell/L_0$ apart), each centre has at most $I\,B_*(1+2L_0^2D)^m-1$ others within $D/\sqrt d$; greedy colouring. For $J^\partial$
the same holds chart by chart. $\square$

**Lemma 3.3 (decomposition).** Every component $\Gamma$ of $Z$ satisfies at least one of: (i) $\Gamma\cap\Sigma\ne\varnothing$; (ii) $\Gamma\subset W_\alpha$ for some $\alpha$ and
$\phi_\alpha^{-1}(\Gamma)$ meets the grid hyperplanes $H_\ell:=\{y:y_i\in\ell\mathbb Z$ for some $i\}$; (iii) $\Gamma\subset C^\circ_Q$ for some $Q\in J$; (iv) $\Gamma\subset C^\circ_Q$ for some $Q\in J^\partial$.

*Proof.* If $\Gamma\cap\Sigma=\varnothing$, then $\Gamma\subset\bigcup_\alpha W_\alpha$ by (b), hence $\Gamma\subset W_\alpha$ for one $\alpha$ by (a) and connectedness. If $\phi_\alpha^{-1}(\Gamma)\subset(-1,1)^m$
misses $H_\ell$, it lies in one open grid cube $\operatorname{int}Q$ ($\mathbb R^m\setminus H_\ell$ is the disjoint union of these), and $Q\in J_\alpha\cup J^\partial_\alpha$. $\square$

### 3.4 Faces
Let $h\in(0,\frac14]$ with $s/h\in\mathbb N$ and $1/h\in\mathbb N$. A **face** is a pair $(\alpha,\sigma)$ with $\sigma\subset[-3,3]^m$ a closed box of dimension $k\in\{0,\dots,m\}$ of the form
$y_\sigma+O_\sigma([-a_1,a_1]\times\dots\times[-a_k,a_k])/\sqrt d$, where $O_\sigma:\mathbb R^k\to\mathbb R^m$ is a coordinate isometry (a choice of $k$ coordinate axes) and
$0<a_i\le h$; its image is $\phi_\alpha(\sigma)$, its relative interior $\phi_\alpha(\operatorname{relint}\sigma)$, its centre $c_\sigma:=\phi_\alpha(y_\sigma)$, and its **face function**
$u_\sigma(t):=\Phi_{c_\sigma}(O_\sigma t)$, $t\in\mathbb R^k$, $|t|\le r_0\sqrt d$; $K_\sigma:=\prod_i[-a_i,a_i]\subset\bar B(0,\sqrt kh)$. The image of the $k$-plane $y_\sigma+O_\sigma\mathbb R^k$ is a
$k$-dimensional real-analytic submanifold $P_\sigma$ of $\mathbb RX$ in which $\phi_\alpha(\operatorname{relint}\sigma)$ is open; so (locality, KUT-B §2.1) a component of $Z\cap\phi_\alpha(\sigma)$
contained in $\phi_\alpha(\operatorname{relint}\sigma)$ is a component of $Z\cap P_\sigma$, and
$$\#\{\text{components of }Z\cap\phi_\alpha(\sigma)\text{ contained in }\phi_\alpha(\operatorname{relint}\sigma)\}\le N_\sigma:=N(u_\sigma;K_\sigma)\quad(k\ge2),\qquad\le N_\sigma:=\#\{t\in K_\sigma:u_\sigma(t)=0\}\quad(k=1).\tag{3.4}$$
The families used: $\mathfrak F^\Sigma_\alpha(h)$, the faces of dimension $\le m-1$ contained in $\partial[-1,1]^m$ of the box complex $\mathcal B_\Sigma$ that subdivides $[-1,1]^m$ by the
points $((h/\sqrt d)\mathbb Z\cap(-1,1))\cup\{\pm1\}$ in each coordinate (a subcomplex, so closed under taking faces; all side lengths $\le h/\sqrt d$, possibly smaller near
$\pm1$); $\mathfrak F^H_\alpha(h)$, the faces of dimension $\le m-1$ of the grid $(h/\sqrt d)\mathbb Z^m$ contained in $\bigcup_{Q\in G_\alpha}\partial Q$
(the coarse grid is a sub-grid since $s/h\in\mathbb N$); for $Q\in G_\alpha$, $\mathfrak K_Q(h)$, all faces of the subdivision of $Q$ by $(h/\sqrt d)\mathbb Z^m$, and $\mathfrak C_Q$, the faces of
the subdivision of the collar $\overline{Q^+\setminus Q}$ by $(\frac14/\sqrt d)\mathbb Z^m$ (shifted by $p_Q$). Counts (for $d\ge d_1(s)$):
$$|\mathfrak F^\Sigma_\alpha(h)|\le C_mh^{1-m}d^{\frac{m-1}2},\quad|\mathfrak F^H_\alpha(h)|\le C_mh^{1-m}s^{-1}d^{\frac m2},\quad|\mathfrak K_Q(h)|\le3^m(s/h)^m,\quad|\mathfrak C_Q|\le C_ms^{m-1}.\tag{3.5}$$
**Local finiteness.** In one chart, all these faces are faces of three box complexes: the grid $(h/\sqrt d)\mathbb Z^m$ (it contains all $\mathfrak K_Q(h)$ and $\mathfrak F^H_\alpha$,
since $p_Q\in\ell\mathbb Z^m\subset(h/\sqrt d)\mathbb Z^m$), the grid $(\frac14/\sqrt d)\mathbb Z^m$ (all collars, since $s\in4\mathbb N$), and $\mathcal B_\Sigma$; each face is listed for at most $3^m$ cubes $Q$, and a
Euclidean ball of radius $r/\sqrt d$ contains the centres of at most $C_m(3+4r/h)^m$ faces of each complex. With Lemma 3.1, for every $x\in\mathbb RX$ and $t\ge0$:
$\#\{\text{faces }\sigma\text{ of }\bigcup_\alpha(\mathfrak F^\Sigma_\alpha\cup\mathfrak F^H_\alpha)\cup\bigcup_Q(\mathfrak K_Q\cup\mathfrak C_Q):\sqrt d\,d_g(x,c_\sigma)\le t\}\le A_h(1+t)^m$, with $A_h$ independent of $s$ and $d$. Greedy colouring: for $D\ge1$ any subfamily splits into
$\le1+A_h(1+D)^m$ classes with centres pairwise at $d_g$-distance $>D/\sqrt d$.

## 4. Uniform estimates for the rescaled coefficients

Throughout, "a real point $c$" means $c=\phi_\alpha(y_c)$ with a chosen chart $\alpha$ and $y_c\in[-3,3]^m$; $D_k(r)\subset\mathbb C^k$ is the closed polydisc of polyradius $r$,
$C_1:=2L_0\sqrt m$, and $v_X$ is a constant with $\operatorname{vol}B_X(z,r)\le v_Xr^{2m}$ for all $z\in X$, $r>0$.

**Lemma 4.1 (local suprema; uses (BK0) and §2.3 at complex points).** For $\rho\ge1$ there are $C_A(\rho)=C_0e^{A_1m\rho^2}$ and $d_A(\rho)$ such that for $d\ge d_A(\rho)$,
every real point $c$ and every $s\in H^0(X,L^d)$: $\max_{D_m(\rho)}|\Phi_c[s]|^2\le C_A(\rho)\int_{B_X(c,C_1\rho/\sqrt d)}|s|^2_{h^d}dV$. Moreover
$\mathbb E|\Phi_c(w)|^2\le2e^{A_1|w|^2}$ for $w\in D_m(\rho)$.

*Proof.* For $w\in D_m(\rho)$, $\zeta=y_c+w/\sqrt d\in T$ once $\sqrt m\rho\le r_0\sqrt d$, and $z=\phi_\alpha(\zeta)$ has $d_X(z,c)\le L_0\sqrt m\rho/\sqrt d$. By (3.3) and §2.3,
$|\Phi_c[s](w)|^2\le e^{A_1m\rho^2}d^{-m}|s(z)|^2\le C_0e^{A_1m\rho^2}\int_{B_X(z,d^{-1/2})}|s|^2$, and $B_X(z,d^{-1/2})\subset B_X(c,C_1\rho/\sqrt d)$. For the second claim,
$\mathbb E|\Phi_c(w)|^2=d^{-m}B_d(z)e^{d\varphi_c(\zeta)}\le2e^{A_1|w|^2}$ by (BK0) and (3.2). $\square$

**Lemma 4.2 (joint control of complex suprema by a Gaussian quadratic form).** Let $\rho\ge1$, $d\ge d_A(\rho)$, $S$ a finite set of real points, $U_c:=B_X(c,C_1\rho/\sqrt d)$,
$M_S:=\max_{z\in X}\#\{c\in S:z\in U_c\}$ and $\Psi^*_c:=\max_{D_m(\rho)}|\Phi_c|$. Then with $\theta=(4C_A(\rho)M_S)^{-1}$ and $C_B(\rho):=v_X(C_1\rho)^{2m}$,
$$\mathbb E\exp\Bigl(\theta\sum_{c\in S}(\Psi^*_c)^2\Bigr)\le e^{C_B(\rho)|S|},\qquad\text{hence}\qquad\mathbb P\{\Psi^*_c>t_c\ \forall c\in S\}\le\prod_{c\in S}e^{C_B(\rho)-\theta t_c^2}.$$
If the points of $S$ are pairwise at $d_g$-distance $\ge1/\sqrt d$, then $M_S\le M(\rho):=B_*(1+2C_XC_1\rho)^m$; for a subfamily of face centres of §3.4, $M_S\le A_h(1+2C_XC_1\rho)^m$.

*Proof.* By Lemma 4.1, $\sum_S(\Psi^*_c)^2\le C_A\sum_S\int_{U_c}|f|^2\le C_AM_SQ$ with $Q:=\int_U|f|^2dV$, $U=\bigcup_SU_c$. For real coefficients,
$Q=\langle\xi,T\xi\rangle$ with $T_{jk}=\operatorname{Re}\int_Uh^d(S_j,S_k)dV$, and $0\le\langle\eta,T\eta\rangle=\int_U|\sum\eta_jS_j|^2\le\|\sum\eta_jS_j\|^2=|\eta|^2$, so $0\le T\le I$; and
$\operatorname{tr}T=\int_UB_d\,dV\le2d^m|S|v_X(C_1\rho)^{2m}d^{-m}$ by (BK0). (T8) gives $\mathbb Ee^{Q/4}\le e^{\operatorname{tr}T/2}\le e^{C_B|S|}$, and the first claim follows; the
second is Chebyshev's inequality for $e^{\theta\sum(\Psi^*)^2}$. Overlap: points $c\in S$ with $z\in U_c$ are pairwise within $d_X$-distance $2C_1\rho/\sqrt d$, hence (§3.1) within
$d_g$-distance $2C_XC_1\rho/\sqrt d$ of one of them, and (3.1) (resp. local finiteness in §3.4) bounds their number. $\square$

*Remark.* This replaces the Borell–TIS step of KUT-B (Prop. 5.1, Step 3($\alpha$) of Prop. 6.1), which needed variance bounds for $\Phi_c(w)$ at **complex** $w$, i.e.
off-diagonal decay of $P_d$ at complex points; here only (BK0) and §2.3 are used at complex points.

**Lemma 4.3 (real values and gradients: non-degeneracy, decorrelation).** For a real point $c_a$ and a coordinate isometry $O_a:\mathbb R^{k_a}\to\mathbb R^m$ ($1\le k_a\le m$) put
$v_a(t):=\Phi_{c_a}(O_at)$, $t\in\mathbb R^{k_a}$. Let $\rho\ge1$.
(i) There are $\lambda_0(\rho)\in(0,1)$ and $d_C(\rho)$ such that for $d\ge d_C(\rho)$, all $(c_a,O_a)$ and $t\in[-\rho,\rho]^{k_a}$, the covariance of $(v_a(t),\nabla v_a(t))\in\mathbb R^{1+k_a}$ has
all eigenvalues in $[2\lambda_0,(2\lambda_0)^{-1}]$.
(ii) There are $C_C(\rho)$ and $c_2:=c_{\rm MM}/C_X$ such that for $d\ge d_C(\rho)$, all $a,b$, $t\in[-\rho,\rho]^{k_a}$, $t'\in[-\rho,\rho]^{k_b}$, every entry of the cross-covariance of
$(v_a(t),\nabla v_a(t))$ and $(v_b(t'),\nabla v_b(t'))$ is at most $C_C(\rho)e^{-c_2\sqrt d\,d_g(c_a,c_b)}$ in absolute value.
(iii) There is $D_C(\rho)\ge1$ such that if the $c_a$, $a\in B$, are pairwise at $d_g$-distance $\ge D_C(\rho)/\sqrt d$ and $t_a\in[-\rho,\rho]^{k_a}$, then the covariance of
$(v_a(t_a),\nabla v_a(t_a))_{a\in B}$ has smallest eigenvalue $\ge\lambda_0$; hence this vector, and each of its sub-vectors (e.g. $(v_a(t_a))_{a\in B}$), has density at most
$(2\pi\lambda_0)^{-\dim/2}$.

*Proof.* (i) Let $p=c_a=\phi_\alpha(y_p)$ and let $e^{\rm DLM}_p$ be the real unit frame of (BK1) with $e^{\rm DLM}_p(p)=e_p^d(p)/|e_p^d(p)|$. On real points near $p$ both
$e_p^d$ and $e^{\rm DLM}_p$ are real frames of $\mathbb RL^d$, so $e_p^d=|e_p^d|e^{\rm DLM}_p$ (the sign is constant), and $|e_p^d|=e^{-d\varphi_p/2}$. Hence for real $y$,
$\Phi_p(y)=F_p(y)E_d(y)$ with $E_d(y):=e^{d\varphi_p(y_p+y/\sqrt d)/2}$ and $F_p$ as in (2.2). By (3.2) and $\|\psi_\alpha\|_{C^3}\le A$ (the Hessian of $\varphi_p$ at $y_p$ in real
directions is that of $\psi_\alpha$, since $g_p$ is affine), $E_d\to E_\infty(y):=e^{D^2\psi_\alpha(y_p)[y,y]/4}$ in $C^2([-\rho,\rho]^m)$, uniformly in $p$. With (2.2), the
covariance $K_p(y,y')=E_d(y)E_d(y')k_p(y,y')$ converges in $C^2$ on $[-\rho,\rho]^{2m}$, uniformly in $p$, to $E_\infty(y)E_\infty(y')e^{-|A_p(y-y')|^2/2}$, the covariance of $E_\infty F$
with $F$ stationary, $\operatorname{Cov}(F(y),\nabla F(y))=\operatorname{diag}(1,G(y_p))$. As $(E_\infty F,\nabla(E_\infty F))=M_y(F,\nabla F)$ with $M_y=\begin{pmatrix}E_\infty&0\\\nabla E_\infty&E_\infty I\end{pmatrix}$, the limit
covariance $M_y\operatorname{diag}(1,G(y_p))M_y^T$ has eigenvalues in $[4\lambda_0,(4\lambda_0)^{-1}]$ for some $\lambda_0(\rho)>0$, uniformly over $y_p\in[-3,3]^m$, $|y|\le\sqrt m\rho$
($G$ is uniformly positive definite on $[-3,3]^m$, $E_\infty$ and $\nabla E_\infty$ are bounded, $\det M_y=E_\infty^{m+1}\ge e^{-Cm\rho^2}$). The covariance of $(v_a(t),\nabla v_a(t))$ is the
compression by $\operatorname{diag}(1,O_a^T)$ of that of $(\Phi_p,\nabla\Phi_p)$ at $y=O_at$, and compressions by isometries keep eigenvalues in the same interval (interlacing). The
$C^2$-convergence then gives (i) for $d\ge d_C(\rho)$.
(ii) Write $G_a(x):=d^{-m/2}(f/e_a^d)(x)=d^{-m/2}h^d(f(x),e_a^\sharp(x))$ for real $x$ near $c_a$, where $e_a:=e_{c_a}$ and $e^\sharp:=e^d/|e^d|^2$ (real). Then
$v_a(t)=G_a(x_a(t))$, $x_a(t)=\phi_{\alpha_a}(y_a+O_at/\sqrt d)$, and by F3, $\mathbb E[G_a(x)G_b(x')]=d^{-m}h^d(P_d(x,x')e_b^\sharp(x'),e_a^\sharp(x))$. Derivatives in $t$ bring factors
$d^{-1/2}D\phi_{\alpha}(O_ae_i)$ (norm $\le L_0d^{-1/2}$) and covariant derivatives (Chern connection, metric and real) of $P_d$ and of $e^\sharp$; mixed derivatives in $t$ and $t'$
involve no second derivative of the charts. Since $\nabla e^d=-d\,\partial\varphi\otimes e^d$ in the chart (holomorphic frame, Chern connection), $|\nabla e^\sharp|\le d|d\varphi_{c}||e^\sharp|$,
and by (3.2) $|d\varphi_{c_a}(\zeta)|\le A_1\sqrt m\rho/\sqrt d$, $|e_a^\sharp(x)|=e^{d\varphi_{c_a}(\zeta)/2}\le e^{A_1m\rho^2/2}$ at $x=x_a(t)$. By (BK2) with $k\le2$,
$|\nabla^jP_d(x,x')|\le C_2d^{m+j/2}e^{-c_{\rm MM}\sqrt d\,d_X(x,x')}$ ($j\le2$). Each entry is therefore $\le C(\rho)e^{-c_{\rm MM}\sqrt d\,d_X(x,x')}$, and
$d_X(x,x')\ge C_X^{-1}d_g(x,x')\ge C_X^{-1}(d_g(c_a,c_b)-2L_0\sqrt m\rho/\sqrt d)$; absorb $e^{2c_{\rm MM}L_0\sqrt m\rho/C_X}$ into $C_C(\rho)$.
(iii) By (3.1) (centres $D_C/\sqrt d$-separated), the off-diagonal blocks have absolute row sums $\le(m+1)C_C(\rho)B_*\sum_{t\ge\lfloor D_C\rfloor-1}(2+t)^me^{-c_2t}\le\lambda_0$ for
$D_C(\rho)$ large; by Schur's test the off-diagonal part has operator norm $\le\lambda_0$, so by (i) the smallest eigenvalue is $\ge2\lambda_0-\lambda_0$. Principal sub-matrices keep this
lower bound, and a Gaussian density is $\le(2\pi\lambda_{\min})^{-\dim/2}$. $\square$

**Lemma 4.4 (Plancherel–Pólya at scale $d^{-1/2}$).** For $s\ge16L_0$ there is $C_{PP}(s)$ such that for $d\ge d_1(s)$ and every $\mathfrak h\in H_d$, with $u_Q[\mathfrak h](t):=\Phi_{c_Q}[\mathfrak h](t)$:
$$\sum_{Q\in J\cup J^\partial}\ \sup_{t\in[-\frac s2-1,\frac s2+1]^m}\bigl(|u_Q[\mathfrak h](t)|^2+|\nabla u_Q[\mathfrak h](t)|^2\bigr)\le C_{PP}(s)\|\mathfrak h\|^2.$$
*Proof.* Let $\rho_s:=\frac s2+3$. Cauchy's estimate on the unit polydisc around $t$ gives $|\nabla u_Q[\mathfrak h](t)|^2\le m\max_{D_m(\rho_s)}|\Phi_{c_Q}[\mathfrak h]|^2$, so the left side is
$\le(1+m)C_A(\rho_s)\sum_Q\int_{U_Q}|\mathfrak h|^2\le(1+m)C_A(\rho_s)\,I\,M(\rho_s)\|\mathfrak h\|^2$ by Lemma 4.1 and the overlap bound of Lemma 4.2 (centres of each chart are
$\ge1/\sqrt d$ apart; $I$ charts). $\square$

**Bad cells.** For $\mu\in(0,1]$ and $Q\in J\cup J^\partial$ let $\mathrm{Bad}^\mu_Q:=\{\exists t\in[-\frac s2-1,\frac s2+1]^m:|u_Q(t)|\le\mu,\ |\nabla u_Q(t)|\le\mu\}$ (a closed set of coefficient
vectors, since $\xi\mapsto u_Q\in C^1$ is continuous) and $\mathrm{Good}^\mu_Q$ its complement.

**Lemma 4.5 (uniform Bulinskaya bound).** For $s\ge16L_0$ there are $C_E(s)$, $d_E(s)$ with $\mathbb P(\mathrm{Bad}^\mu_Q)\le C_E(s)\mu^{1/2}$ for $\mu\in(0,1]$, $d\ge d_E(s)$, $Q\in J\cup J^\partial$.
Moreover, for $d\ge d_E(s)$, almost surely every cell function $u_Q$ has $0$ as a regular value on $K'=[-\frac s2-1,\frac s2+1]^m$, every face function $u_\sigma$ ($\dim\sigma\ge1$)
has $0$ as a regular value on $[-2,2]^{\dim\sigma}$, and $u_\sigma(0)\ne0$ for every $0$-dimensional face.

*Proof.* Let $K'=[-\frac s2-1,\frac s2+1]^m$, $\rho_s=\frac s2+3$, $\Lambda=\mu^{-1/(2m)}\ge1$. Cauchy's estimates give $\|D^2u_Q\|_{\rm op}\le2m\Psi^*_{Q}$ on $K'$ with
$\Psi^*_Q=\max_{D_m(\rho_s)}|\Phi_{c_Q}|$, and by Lemma 4.2 ($|S|=1$, $M_S=1$) $\mathbb P\{2m\Psi^*_Q>\Lambda\}\le e^{C_B-\theta\Lambda^2/(4m^2)}$. On $\{\|D^2u_Q\|\le\Lambda\text{ on }K'\}\cap\mathrm{Bad}^\mu_Q$,
the point $y$ of the grid $(\mu/\Lambda)\mathbb Z^m$ nearest to the bad point $t$ has $|y-t|\le\sqrt m\mu/\Lambda$, $|\nabla u_Q(y)|\le(1+\sqrt m)\mu$ and
$|u_Q(y)|\le\mu+\sqrt m\mu^2/\Lambda+m\mu^2/(2\Lambda)\le(1+2m)\mu$. By Lemma 4.3(i) the density of $(u_Q(y),\nabla u_Q(y))$ is $\le(4\pi\lambda_0)^{-(m+1)/2}$, so the probability
of this is $\le(s+3)^m(2\Lambda/\mu)^m(4\pi\lambda_0)^{-(m+1)/2}(2(1+2m)\mu)^{m+1}=C(s)\Lambda^m\mu=C(s)\mu^{1/2}$; and $e^{C_B-\theta\mu^{-1/m}/(4m^2)}\le C\mu^{1/2}$.
The almost-sure statements: (T6) applies to $u_Q$ on $(-\rho_s,\rho_s)^m$ and to each $u_\sigma$ on $(-3,3)^{\dim\sigma}$ (real-analytic; $(u,\nabla u)$ non-degenerate at every point there
by Lemma 4.3(i) with $\rho=\rho_s$, resp. $\rho=3$), and $u_\sigma(0)=\Phi_{c_\sigma}(0)$ is a non-degenerate Gaussian; there are countably many faces. $\square$

## 5. Deterministic lemmas

**Lemma 5.1 (stability; my replacement of KLT 9.1).** Let $K\subset\mathbb R^m$ be compact, $K^{+1}=\{t:\operatorname{dist}(t,K)\le1\}$, $O\supset K^{+1}$ open, $u,\mathfrak g\in C^2(O)$, $\mu\in(0,1]$.
If no $t\in K^{+1}$ has $|u(t)|\le\mu$ and $|\nabla u(t)|\le\mu$, and $\sup_{K^{+1}}|\mathfrak g|<\mu$, then $N(u+\mathfrak g;K^{+1})\ge N(u;K)$.

*Proof.* Let $\Gamma\subset K$ be a component of $Z(u)$. On $\Gamma$, $|\nabla u|>\mu$, so $\Gamma$ is a compact embedded hypersurface without boundary. On the compact set
$F=\{t\in K^{+1}:|u(t)|\le\mu\}$ we have $|\nabla u|>\mu$, so $X=\nabla u/|\nabla u|^2$ is $C^1$ near $F$, $|X|<1/\mu$ on $F$, and $\frac d{d\tau}u(\gamma(\tau))=1$ along its flow $\gamma_x$,
$\gamma_x(0)=x\in\Gamma$. As long as $|\tau|\le\mu$ and $\gamma_x$ stays in $F$, $\operatorname{dist}(\gamma_x(\tau),K)\le\int_0^{|\tau|}|X|<|\tau|/\mu\le1$; a continuation argument shows that $\gamma_x$ exists on
$[-\mu,\mu]$, stays in $F\cap\{\operatorname{dist}(\cdot,K)<1\}$, and $u(\gamma_x(\tau))=\tau$. The map $\Gamma\times[-\mu,\mu]\to\mathbb R^m$, $(x,\tau)\mapsto\gamma_x(\tau)$, is a continuous injection
($\tau=u(\gamma_x(\tau))$, and the flow is injective), so its image $T_\Gamma$ is compact with boundary (invariance of domain) $\gamma_\Gamma(\mu)\cup\gamma_\Gamma(-\mu)$, where
$v:=u+\mathfrak g$ is $>0$, resp. $<0$. Hence $Z(v)\cap T_\Gamma=Z(v)\cap\operatorname{int}T_\Gamma$ is open and closed in $Z(v)$, i.e. a union of components of $Z(v)$, each contained in
$T_\Gamma\subset K^{+1}$, and it is non-empty (each flow line changes sign of $v$). Distinct $\Gamma$ give disjoint tubes (a common point has the same $\tau$, then the same $x$). $\square$

**Lemma 5.2 (counting decomposition).** Let $h\in(0,\frac14]$ with $1/h,s/h\in\mathbb N$. Almost surely (for $d\ge d_E(s)$), with $\mathfrak F^\Sigma:=\bigcup_\alpha\mathfrak F^\Sigma_\alpha(h)$, $\mathfrak F^H:=\bigcup_\alpha\mathfrak F^H_\alpha(h)$:
$$N_d\le\sum_{\sigma\in\mathfrak F^\Sigma\cup\mathfrak F^H,\ \dim\sigma\ge1}N_\sigma+\sum_{Q\in J}N(f;C_Q)+\sum_{Q\in J^\partial}N(f;C_Q),\tag{5.1}$$
$$N^{\ge\delta}_d\le\sum_{\sigma\in\mathfrak F^\Sigma\cup\mathfrak F^H,\ \dim\sigma\ge1}N_\sigma+\sum_{Q\in J}N^{\ge\delta}(f;C_Q)+\sum_{Q\in J^\partial}N^{\ge\delta}(f;C_Q),\tag{5.2}$$
where $N^{\ge\delta}(f;C_Q)$ counts the components of $Z$ of $g$-diameter $\ge\delta d^{-1/2}$ contained in $C_Q$. Moreover, for $Q\in J\cup J^\partial$:
(a) $N(f;C_Q)\le S_Q(h):=\sum_{\sigma\in\mathfrak K_Q(h),\ \dim\sigma\ge1}N_\sigma$;
(b) if $h<\delta/(L_0\sqrt m)$, then $N^{\ge\delta}(f;C_Q)\le S^{(m-1)}_Q(h):=\sum_{\sigma\in\mathfrak K_Q(h),\ 1\le\dim\sigma\le m-1}N_\sigma$;
(c) $N(f;C^+_Q)\le N(f;C^\circ_Q)+R_Q$, $R_Q:=\sum_{\sigma\in\mathfrak C_Q,\ \dim\sigma\ge1}N_\sigma$, and $\sum_{Q\in J}N(f;C_Q^\circ)\le N_d$.

*Proof.* (5.1), (5.2): by Lemma 3.3 every component is of type (i)–(iv). Type (i): (T2) in $E=\mathbb RX$ for the family $\{\phi_\alpha(\sigma):\sigma\in\mathfrak F^\Sigma_\alpha\}_\alpha$ (closed under
taking faces; its union is $\Sigma$; $Z$ misses its vertices a.s.) and (3.4). Type (ii) for a fixed $\alpha$: (T2) for $\{\phi_\alpha(\sigma):\sigma\in\mathfrak F^H_\alpha\}$, whose union contains
$\phi_\alpha(H_\ell\cap[-1,1]^m)$ (since $H_\ell\cap[-1,1]^m\subset\bigcup_{G_\alpha}\partial Q$). Types (iii), (iv): counted by $N(f;C_Q)$, resp. by $N^{\ge\delta}(f;C_Q)$ for components of
diameter $\ge\delta/\sqrt d$. (a): every component contained in $C_Q$ meets $\bigcup\mathfrak K_Q(h)=C_Q$; (T2). (b): a component $\Gamma\subset C_Q$ missing the $(m-1)$-skeleton of
$\mathfrak K_Q(h)$ lies in the interior of one small cube, of $g$-diameter $\le L_0\sqrt mh/\sqrt d<\delta/\sqrt d$; so components of diameter $\ge\delta/\sqrt d$ meet the skeleton
(closed under faces), and (T2) applies to it. (c): a component contained in $C_Q^+$ either lies in $C_Q^\circ$ or meets $\phi_\alpha(\overline{Q^+\setminus Q})=\bigcup\mathfrak C_Q$; (T2). The
$C^\circ_Q$, $Q\in J$, are disjoint (Lemma 3.2(i)). $\square$

## 6. Joint tails of face and cell counts (KUT-B Propositions 5.1, 6.1, Corollaries 6.2–6.3, re-proved with §4)

All faces below are faces of §3.4 (so $K_\sigma\subset\bar B(0,\sqrt m/4)$ and $c_\sigma$ is a real point); "$D$-separated" means centres pairwise at $d_g$-distance $\ge D/\sqrt d$.

**Proposition 6.1 (edges; Jensen).** There are $\theta_E>0$, $C_E^{\rm e}<\infty$ (depending on $h$ through $A_h$ only) such that for $d\ge d_C(1)$ and every set $E$ of edges
(1-dimensional faces) of the families of §3.4: $\mathbb E\exp(\theta_E\sum_{e\in E}N_e)\le(C^{\rm e}_E)^{|E|}$. Hence $\mathbb P\{N_e\ge k_e\ \forall e\in E\}\le\prod_E C^{\rm e}_Ee^{-\theta_Ek_e}$.

*Proof.* $\Phi_e(\zeta):=\Phi_{c_e}(\zeta O_e1)$ is holomorphic in one variable, $\Phi_e(0)=v_e(0)\ne0$ a.s., and real zeros in $K_e\subset[-\frac12,\frac12]$ lie in $\{|\zeta|\le\frac12\}$. By (T4),
$N_e\le\log_2(\Psi^*_e/|\Phi_e(0)|)$ with $\Psi^*_e:=\max_{D_m(1)}|\Phi_{c_e}|$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$\mathbb Ee^{\theta\sum_EN_e}\le(\mathbb E\prod_E(\Psi^*_e)^{2a})^{1/2}(\mathbb E\prod_E|v_e(0)|^{-2a})^{1/2}$. *First factor:* AM–GM gives $\prod_E(\Psi^*_e)^{2a}\le y^{a|E|}$, $y=\sum_E(\Psi^*_e)^2/|E|$;
with $p=a|E|$, $\lambda=\theta_1|E|$ ($\theta_1$ the $\theta$ of Lemma 4.2 for $\rho=1$ and $M_S\le A_h(1+2C_XC_1)^m$), $y^p\le(p/(e\lambda))^pe^{\lambda y}$, so by Lemma 4.2
$\mathbb Ey^{p}\le[(a/(e\theta_1))^ae^{C_B(1)}]^{|E|}$. *Second factor:* split $E$ into $P_E\le1+A_h(1+D_C(1))^m$ classes, each $D_C(1)$-separated (§3.4); Hölder over the classes
reduces to $\mathbb E\prod_{E_l}|v_e(0)|^{-b}$, $b=2aP_E\le\frac12$; with $|x|^{-b}\le|x|^{-b}1_{|x|\le1}+1$, expansion of the product and Lemma 4.3(iii),
$\mathbb E\prod_{E_l}|v_e(0)|^{-b}\le\sum_{B\subset E_l}((2\pi\lambda_0)^{-1/2}\cdot4)^{|B|}=(1+4(2\pi\lambda_0)^{-1/2})^{|E_l|}$. Take $\theta_E=\log2/(4P_E)$. $\square$

**Proposition 6.2 ($k$-dimensional faces, $2\le k\le m$; refined Bézout).** There are $D_0\ge1$, $C_J<\infty$, $c_J>0$, $d_J$ (depending on $h$ only through the face shape,
$K_\sigma\subset[-\frac14,\frac14]^k$) such that for $d\ge d_J$, every $D_0$-separated family $B$ of $k$-dimensional faces and all integers $k_\sigma\ge1$:
$\mathbb P\{N_\sigma\ge k_\sigma\ \forall\sigma\in B\}\le\prod_BC_Je^{-c_Jk_\sigma^{1/k}}$.

*Proof* (KUT-B Prop. 6.1, Steps 1–4, with my Lemmas 4.2–4.3). A.s. $0$ is a regular value of each $u_\sigma$ (Lemma 4.5). It suffices to treat $k_\sigma\ge k_0$ (drop the other
indices; enlarge $C_J$). *Step 1.* $d_\sigma:=2+\lfloor(k_\sigma/4)^{1/k}\rfloor$; $P_\sigma$ = Taylor polynomial of $u_\sigma$ at $0$ of degree $<d_\sigma$; $\Psi^*_\sigma:=\max_{D_m(2)}|\Phi_{c_\sigma}|\ge\max_{D_k(2)}|\Phi_{c_\sigma}(O_\sigma\cdot)|$.
By (T9) ($\varrho=1$), $|u_\sigma-P_\sigma|\le\tau_\sigma:=C_k2^{-d_\sigma/2}\Psi^*_\sigma$ on $[-1,1]^k\supset K_\sigma$, and (T1)(ii) gives $N_\sigma\le k_\sigma/2+E_{2\tau_\sigma}(u_\sigma;K_\sigma)$: on $\{N_\sigma\ge k_\sigma\}$ there is
$x\in K_\sigma$ with $\nabla u_\sigma(x)=0$, $0<|u_\sigma(x)|\le2\tau_\sigma$. *Step 2.* $t_\sigma=2^{d_\sigma/(4(k+1))}$, $\Lambda_\sigma=2kt_\sigma$, $\eta_\sigma=2C_k2^{-d_\sigma/2}t_\sigma$, $\vartheta_\sigma=\eta_\sigma/(\Lambda_\sigma\sqrt k)$;
$\alpha_\sigma=\{\Psi^*_\sigma>t_\sigma\}$, $\gamma_\sigma=\{\exists y\in\vartheta_\sigma\mathbb Z^k\cap[-2,2]^k:|u_\sigma(y)|\le2\eta_\sigma,|\nabla u_\sigma(y)|\le\eta_\sigma\}$. Off $\alpha_\sigma$, $|u_\sigma(x)|\le\eta_\sigma$ and
$\|D^2u_\sigma\|\le2k\Psi^*_\sigma\le\Lambda_\sigma$ on $[-1,1]^k$ (Cauchy on $D_k(t,1)\subset D_k(2)$), so the nearest grid point $y$ has $|\nabla u_\sigma(y)|\le\eta_\sigma/2$, $|u_\sigma(y)|\le2\eta_\sigma$:
a.s. $\{N_\sigma\ge k_\sigma\}\subset\alpha_\sigma\cup\gamma_\sigma$. *Step 3($\alpha$):* by Lemma 4.2 ($\rho=2$, $D_0\ge1$ so $M_S\le M(2)$),
$\mathbb P(\bigcap_S\alpha_\sigma)\le\prod_Se^{C_B(2)-\theta t_\sigma^2}\le\prod_Se^{-\theta t_\sigma^2/2}$ for $k_\sigma\ge k_0$. *Step 3($\gamma$):* for fixed grid points $y_\sigma$, $|y_\sigma|_\infty\le2$, the vector
$(u_\sigma(y_\sigma),\nabla u_\sigma(y_\sigma))_{\sigma\in S}$ is exactly the vector of Lemma 4.3(iii) ($\rho=2$, $D_0\ge D_C(2)$), with density $\le(2\pi\lambda_0)^{-(k+1)|S|/2}$; **no Jacobian
is needed**, because Lemma 4.3 is stated for the rescaled holomorphic coefficient itself. The probability that all $|u_\sigma(y_\sigma)|\le2\eta_\sigma$, $|\nabla u_\sigma(y_\sigma)|\le\eta_\sigma$ is
$\le\prod_SC\eta_\sigma^{k+1}$; with $\le\prod_S(5/\vartheta_\sigma)^k$ choices, $\mathbb P(\bigcap_S\gamma_\sigma)\le\prod_SC\Lambda_\sigma^k\eta_\sigma=\prod_SC'2^{-d_\sigma/4}$.
*Step 4.* $\bigcap_B(\alpha_\sigma\cup\gamma_\sigma)=\bigcup_{B=A\sqcup G}(\bigcap_A\alpha_\sigma\cap\bigcap_G\gamma_\sigma)$ and $\mathbb P(U\cap V)\le(\mathbb P(U)\mathbb P(V))^{1/2}$ give
$\mathbb P\{N_\sigma\ge k_\sigma\ \forall B\}\le\prod_B(e^{-\theta t_\sigma^2/4}+C'^{1/2}2^{-d_\sigma/8})\le\prod_BC''e^{-\frac{\log2}8(k_\sigma/4)^{1/k}}$. $\square$

**Corollary 6.3 (means; mixed dimensions; cells).** (a) $\mathbb EN_\sigma\le C_F$ for every face of dimension $\ge1$ ($d\ge d_J$), with $C_F$ independent of $s$ and $h$.
(b) For $k_{\max}\in\{1,\dots,m\}$ and a $D_F$-separated family $B$ ($D_F:=\max(D_0,D_C(1))$) of faces with $1\le\dim\sigma\le k_{\max}$: $\mathbb P\{N_\sigma\ge k_\sigma\ \forall B\}\le\prod_BC_Fe^{-c_Fk_\sigma^{1/k_{\max}}}$.
(c) Cells: if $B\subset J\cup J^\partial$ is $D$-separated with $D\ge D_F+2L_0\sqrt ms+1$, then for all integers $k_Q\ge1$,
$\mathbb P\{S_Q(h)\ge k_Q\ \forall Q\in B\}\le\prod_BC_F(s)e^{-c_F(s)k_Q^{1/m}}$ and $\mathbb P\{S^{(m-1)}_Q(h)\ge k_Q\ \forall Q\in B\}\le\prod_BC_F(s)e^{-c_F(s)k_Q^{1/(m-1)}}$ ($m\ge2$), with
$C_F(s)=n_sC_F$, $c_F(s)=c_Fn_s^{-1/m}$ resp. $c_Fn_s^{-1/(m-1)}$, $n_s:=|\mathfrak K_Q(h)|\le3^m(s/h)^m$.

*Proof.* (a) Sum the single-face tails of 6.1–6.2. (b) Split by dimension, $\mathbb P(\bigcap_jE_j)\le\prod_j\mathbb P(E_j)^{1/k_{\max}}$, and $k^{1/j}\ge k^{1/k_{\max}}$ for $j\le k_{\max}$, $k\ge1$.
(c) If $S_Q\ge k_Q$ then some $\sigma_Q\in\mathfrak K_Q(h)$ has $N_{\sigma_Q}\ge\lceil k_Q/n_s\rceil$; faces of distinct cells of $B$ have centres $\ge D_F/\sqrt d$ apart (Lemma 3.2(ii)), so a
union bound over $(\sigma_Q)_{Q\in B}$ and (b) give the claim. $\square$

## 7. The bulk of the cells: Gaussian isoperimetry (no finite-range cut-off)

Fix $h=\frac14$ for the face families and the collars. $\gamma$ is the standard Gaussian measure on $H_d\cong\mathbb R^{D_d}$; for $\xi\in H_d$ and $\mathfrak h\in H_d$,
$u_Q[\xi+\mathfrak h]=u_Q[\xi]+u_Q[\mathfrak h]$ (same frame). $K:=[-\frac s2,\frac s2]^m$, $K':=[-\frac s2-1,\frac s2+1]^m\supset K^{+1}$, so $N(f;C_Q)=N(u_Q;K)$ and
$N(u_Q;K^{+1})\le N(u_Q;K')=N(f;C_Q^+)$.

**Proposition 7.1 (bulk upper bound at speed $d^{m/2}$; all $m\ge1$).** For $\eta\in(0,1]$ there is $s_0(\eta)$ such that for $s\ge s_0(\eta)$ ($s\in4\mathbb N$, $s\ge16L_0$), $M\in\mathbb N$,
$\mu\in(0,1]$ there are $c>0$, $d_0$ with
$$\mathbb P\Bigl\{Y:=\sum_{Q\in J}\min(N(f;C_Q),M)\,\mathbf 1[\mathrm{Good}^\mu_Q]\ge(\nu+3\eta)V_d\Bigr\}\le e^{-cd^{m/2}}\qquad(d\ge d_0).$$
*Proof.* Let $A=\{Y\ge(\nu+3\eta)V_d\}$ and $Y':=\sum_{Q\in J}\min(N(f;C_Q^+),M)$ (both measurable for the completed measure: counts by (T7), Good by closedness).
*Step 1 (perturbation).* Let $\xi\in A$, $\|\mathfrak h\|<\varrho$, $\varrho^2:=\eta\mu^2V_d/(MC_{PP}(s))$. By Lemma 4.4 the set $\mathcal E$ of $Q\in J$ with $\sup_{K'}|u_Q[\mathfrak h]|\ge\mu$ has
$|\mathcal E|\le C_{PP}\varrho^2/\mu^2=\eta V_d/M$. For $Q\notin\mathcal E$ with $\mathrm{Good}^\mu_Q(\xi)$, Lemma 5.1 ($u=u_Q[\xi]$, $\mathfrak g=u_Q[\mathfrak h]$) gives
$N(f+\mathfrak h;C_Q^+)\ge N(u_Q[\xi+\mathfrak h];K^{+1})\ge N(u_Q[\xi];K)=N(f;C_Q)$. Hence $Y'(\xi+\mathfrak h)\ge Y(\xi)-M|\mathcal E|\ge(\nu+2\eta)V_d$, i.e. $A_\varrho\subset A':=\{Y'\ge(\nu+2\eta)V_d\}$.
*Step 2 ($\gamma(A')\le\frac12$).* By Lemma 5.2(c), $Y'\le N_d+\sum_JR_Q$; by Corollary 6.3(a) and (3.5), $\mathbb E\sum_JR_Q\le C_Js^{-m}d^{m/2}\cdot C_ms^{m-1}C_F\le\frac14\eta V_d$ if
$s\ge s_0(\eta):=4C_JC_mC_F/(\eta\operatorname{vol}_g\mathbb RX)$. So $\gamma(A')\le\mathbb P\{N_d\ge(\nu+\eta)V_d\}+\frac14\le\frac12$ for $d\ge d_0$, by (M4).
*Step 3.* If $\gamma(A)=\Phi(a)>0$, (T5) gives $\Phi(a+\varrho)\le\gamma(A_\varrho)\le\gamma(A')\le\frac12$, so $a\le-\varrho$ and $\gamma(A)\le\Phi(-\varrho)\le e^{-\varrho^2/2}=e^{-cd^{m/2}}$ with
$c=\eta\mu^2\operatorname{vol}_g(\mathbb RX)/(2MC_{PP}(s))$. $\square$

**Proposition 7.2 (few bad cells, speed $d^{m/2}$).** For $s$ as above and $\delta'>0$ let $\mu_0:=\min(\frac12,\delta'^2/(128C_E(s)^2))$. For $\mu\le\mu_0$ and $d\ge d_0(s,\delta')$,
$$\mathbb P\{\#\{Q\in J:\mathrm{Bad}^\mu_Q\}\ge\delta'|J|\}\le\exp\bigl(-\delta'\mu^2|J|/(4C_{PP}(s))\bigr)\le e^{-cd^{m/2}}.$$
*Proof.* Let $B$ be the event and $\varrho'^2:=\delta'|J|\mu^2/(2C_{PP})$. For $\xi\in B$ and $\|\mathfrak h\|<\varrho'$, fewer than $\delta'|J|/2$ cells have
$\sup_{K'}(|u_Q[\mathfrak h]|^2+|\nabla u_Q[\mathfrak h]|^2)\ge\mu^2$ (Lemma 4.4); for the others, a bad point of $u_Q[\xi]$ is a $2\mu$-bad point of $u_Q[\xi+\mathfrak h]$. So
$B_{\varrho'}\subset B':=\{\#\{Q\in J:\mathrm{Bad}^{2\mu}_Q\}>\delta'|J|/2\}$, and $\gamma(B')\le\frac14$ by Markov and Lemma 4.5 ($\mathbb E\#\mathrm{Bad}^{2\mu}\le|J|C_E(2\mu)^{1/2}\le\delta'|J|/8$).
Conclude as in Step 3 above; $|J|\ge c_Js^{-m}d^{m/2}$. $\square$

*Remark (why isoperimetry).* KUT-B obtained the bulk bound from the finite-range cut-off of the KLT white-noise representation of Kostlan's kernel and Hoeffding's
inequality over colour classes. For a general $(X,L,h)$ no exact finite-range representation is available; the isoperimetric argument needs only the
convergence in probability (M4) and the Plancherel–Pólya inequality (Lemma 4.4), and it gives the bulk at the volume speed $d^{m/2}$. The slower speeds in
P1–P2 come only from the truncation remainders and the faces.

## 8. Proof of P1 ($m\ge2$): VALID

Fix $\varepsilon>0$ and put $\eta=\varepsilon/7$, $h=\frac14$. *Parameters, in this order:* $s\in4\mathbb N$, $s\ge\max(16L_0,s_0(\eta),s_1(\eta))$ with $s_1$ from $E_4$ below; the
colouring distance $D:=D_F+2L_0\sqrt ms+1$ and the numbers $P$ of classes (Lemma 3.2(v)) and $P_F$ (§3.4, distance $D_F$); the cell constants $C_F(s),c_F(s)$ (Cor. 6.3(c));
$M\ge M_0$ from (T3)(i); $\delta':=\eta\operatorname{vol}_g(\mathbb RX)s^m/(MC_J)$; $\mu:=\mu_0(\delta',s)$; finally $d_0$ (all thresholds $d_A,d_C,d_E,d_J,d_1$ and those of Props. 7.1–7.2).
For $d<d_0$ the bound holds with $C=e^{c\sqrt{d_0}}$.

*Decomposition.* With $N_Q:=N(f;C_Q)\le S_Q:=S_Q(\frac14)$ (Lemma 5.2(a)) and $N_Q\le\min(N_Q,M)\mathbf 1[\mathrm{Good}^\mu_Q]+(N_Q-M)_++M\mathbf 1[\mathrm{Bad}^\mu_Q]$, (5.1) gives a.s.
$$N_d\le F+Y+\sum_{Q\in J}(S_Q-M)_++M\#\{Q\in J:\mathrm{Bad}^\mu_Q\}+\sum_{Q\in J^\partial}S_Q,\qquad F:=\sum_{\sigma\in\mathfrak F^\Sigma\cup\mathfrak F^H,\dim\sigma\ge1}N_\sigma.$$
*Exceptional events.*
- $E_1=\{Y\ge(\nu+3\eta)V_d\}$: $\mathbb P(E_1)\le e^{-cd^{m/2}}$ (Proposition 7.1).
- $E_2=\{\sum_J(S_Q-M)_+\ge\eta V_d\}$. Since $\eta V_d\ge\eta_*|J|$ with $\eta_*:=\eta\operatorname{vol}_g(\mathbb RX)s^m/C_J$, (T3)(i) with the $P$ classes of Lemma 3.2(v) and the joint tails
  of Corollary 6.3(c) ($a=1/m$) gives $\mathbb P(E_2)\le P\exp(-\frac{c_F(s)}8(\eta_*|J|/P)^{1/m})\le e^{-c\sqrt d}$, as $|J|\ge c_Js^{-m}d^{m/2}$.
- $E_3=\{M\#\{Q\in J:\mathrm{Bad}^\mu_Q\}\ge\eta V_d\}\subset\{\#\mathrm{Bad}^\mu\ge\delta'|J|\}$: $\mathbb P(E_3)\le e^{-cd^{m/2}}$ (Proposition 7.2).
- $E_4=\{F\ge\eta V_d\}$. The family $\mathfrak F^\Sigma\cup\mathfrak F^H$ (dimensions $1,\dots,m-1$) has $n_F\le2IC_m4^{m-1}s^{-1}d^{m/2}$ members (3.5) and splits into $P_F$ classes that are
  $D_F$-separated; Corollary 6.3(b) gives joint tails with $a=1/(m-1)$ and constants independent of $s$. As $\eta V_d/n_F\ge\eta\operatorname{vol}_g(\mathbb RX)s/(2IC_m4^{m-1})\ge\eta_0(C_F,c_F,a,P_F)$
  for $s\ge s_1(\eta)$, (T3)(ii) gives $\mathbb P(E_4)\le P_F\exp(-\frac{c_F}8(\eta V_d/P_F)^{1/(m-1)})\le e^{-cd^{m/(2(m-1))}}$.
- $E_5=\{\sum_{J^\partial}S_Q\ge\eta V_d\}$. $|J^\partial|\le C_\Sigma s^{1-m}d^{(m-1)/2}$, so $\eta V_d/|J^\partial|\to\infty$ exceeds $\eta_0(C_F(s),c_F(s),1/m,P)$ for $d\ge d_0$; (T3)(ii) and
  Corollary 6.3(c) give $\mathbb P(E_5)\le P\exp(-\frac{c_F(s)}8(\eta V_d/P)^{1/m})\le e^{-c\sqrt d}$.

Off $E_1\cup\dots\cup E_5$ (and a null set), $N_d<(\nu+7\eta)V_d=(\nu+\varepsilon)V_d$. Since $m/(2(m-1))\ge\frac12$ and $m/2\ge\frac12$, $\mathbb P\{N_d>(\nu+\varepsilon)V_d\}\le Ce^{-c\sqrt d}$
for all $d\ge1$. $\square$

*Where the speed $\sqrt d$ comes from:* only $E_2$ and $E_5$, i.e. the tails $e^{-ck^{1/m}}$ of the count in one cell (refined Bézout in dimension $m$), summed over
$\asymp d^{m/2}$ cells. The faces cost $d^{m/(2(m-1))}$, the bulk and the bad cells $d^{m/2}$.

## 9. Proof of P2 ($m\ge2$): VALID

Fix $\varepsilon>0$, $\delta\in(0,1]$, $\eta=\varepsilon/7$. Let $n_\delta\in\mathbb N$ be minimal with $h_\delta:=1/(4n_\delta)<\delta/(L_0\sqrt m)$ (then $1/h_\delta$, $s/h_\delta\in\mathbb N$). Choose
$s,M,\delta',\mu$ as in §8, the cell constants now for $S^{(m-1)}_Q(h_\delta)$ (Corollary 6.3(c), exponent $1/(m-1)$; they depend on $s$ and $\delta$). By (5.2) (faces with $h=\frac14$),
Lemma 5.2(b) and $N^{\ge\delta}(f;C_Q)\le N(f;C_Q)$:
$$N^{\ge\delta}_d\le F+Y+\sum_{Q\in J}(S^{(m-1)}_Q(h_\delta)-M)_++M\#\{Q\in J:\mathrm{Bad}^\mu_Q\}+\sum_{Q\in J^\partial}S^{(m-1)}_Q(h_\delta)$$
(on $\mathrm{Good}^\mu_Q$: $N^{\ge\delta}(f;C_Q)\le\min(N(f;C_Q),M)+(N^{\ge\delta}(f;C_Q)-M)_+$; on $\mathrm{Bad}^\mu_Q$: $\le M+(N^{\ge\delta}(f;C_Q)-M)_+$). The events $E_1,E_3,E_4$ are those of §8
(speeds $d^{m/2}$, $d^{m/2}$, $d^{m/(2(m-1))}$). $E_2^\delta=\{\sum_J(S^{(m-1)}_Q(h_\delta)-M)_+\ge\eta V_d\}$ and $E_5^\delta=\{\sum_{J^\partial}S^{(m-1)}_Q(h_\delta)\ge\eta V_d\}$ now have, by (T3)(i),(ii)
with $a=1/(m-1)$, probabilities $\le e^{-c(d^{m/2})^{1/(m-1)}}=e^{-cd^{m/(2(m-1))}}$. Hence, with outer probability (the event is contained in $E_1\cup E_2^\delta\cup E_3\cup E_4\cup E_5^\delta$ up to a null set),
$$\mathbb P^*\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}\le Ce^{-cd^{m/(2(m-1))}},$$
which is $Ce^{-cd}$ for $m=2$ ($s_2=1$; for $m=2$ the faces of dimension $\le m-1$ are edges, with exponential tails by Proposition 6.1) and $Ce^{-cd^{s_m}}$, $s_m=\frac m{2(m-1)}$, for
$m\ge3$. $\square$

## 10. Proofs of P3 and P4: VALID

*Reading of the definitions.* $\tilde X=\{v\in\mathbb RL:|v|_h=1\}$, $\pi:\tilde X\to\mathbb RX$ the 2-sheeted covering, with the metric $\pi^*g$ and its intrinsic distance $\tilde d$; the lift of
$Z_d$ is $\pi^{-1}(Z_d)$ (the zero set of $v\mapsto h^d(s_d(\pi v),v^{\otimes d})$); $\operatorname{vol}(\tilde X)=2\operatorname{vol}_g(\mathbb RX)$.

**P3.** Almost surely $Z_d$ is a compact hypersurface with finitely many components $\Gamma$, each open and closed in $Z_d$; $\pi^{-1}(\Gamma)\to\Gamma$ is a 2-sheeted covering, so it has one or
two components, and every component of $\pi^{-1}(Z_d)$ lies in exactly one $\pi^{-1}(\Gamma)$. Hence $\tilde N_d\le2N_d$. For the large components let $\rho_0>0$ be the convexity radius of
$(\mathbb RX,g)$ and $d\ge(\delta/\rho_0)^2$. If $\operatorname{diam}_g\Gamma<\delta/\sqrt d$, then $\Gamma\subset B:=B_g(x,r)$ for $x\in\Gamma$ and some $r<\delta/\sqrt d\le\rho_0$; $B$ is strongly convex and
contractible, so $\pi^{-1}(B)=B_1\sqcup B_2$ with $\pi|_{B_i}$ a homeomorphism; for $y,y'\in B$ the minimising geodesic lies in $B$ and lifts to $B_i$, so $\tilde d=d_g\circ\pi$ on $B_i$
($\pi$ is 1-Lipschitz for the other inequality). Each component of $\pi^{-1}(\Gamma)$ is connected, hence lies in one $B_i$ and has $\tilde d$-diameter $\operatorname{diam}_g\Gamma<\delta/\sqrt d$. So a
component of the lift of diameter $\ge\delta/\sqrt d$ lies over a component of diameter $\ge\delta/\sqrt d$, and $\tilde N^{\ge\delta}_d\le2N^{\ge\delta}_d$. Therefore
$\{\tilde N_d>(\nu+\varepsilon)2V_d\}\subset\{N_d>(\nu+\varepsilon)V_d\}$ and $\{\tilde N^{\ge\delta}_d>(\nu+\varepsilon)2V_d\}\subset\{N^{\ge\delta}_d>(\nu+\varepsilon)V_d\}$ (for $d\ge(\delta/\rho_0)^2$; smaller $d$ go into $C$),
and P1, P2 give P3. $\square$

**P4.** $\mathbb P\{|N_d-\nu V_d|>\varepsilon V_d\}\le\mathbb P\{N_d>(\nu+\varepsilon)V_d\}+\mathbb P\{N_d<(\nu-\varepsilon)V_d\}\le Ce^{-c\sqrt d}+Ce^{-cd^{m/2}}$ by P1 and (M1). $\square$
(No two-sided statement for $\tilde N_d$ is claimed or proved: $\tilde N_d\ge N_d$ only gives the lower bound $(\nu-\varepsilon)V_d$, not $2(\nu-\varepsilon)V_d$.)

## 11. Proof of P5 ($m=1$): VALID

Now $\mathbb RX$ is a finite union of circles, components of $Z$ are points, $\nu=1/\pi$ (Bargmann–Fock process with covariance $e^{-(x-y)^2/2}$: $\pi^{-1}\sqrt{-k''(0)}=1/\pi$
zeros per unit length) and $V_d=\operatorname{length}_g(\mathbb RX)\sqrt d$. All of §§2–7 hold for $m=1$ (charts on $[-4,4]+i[-r_0,r_0]$; (BK0)–(BK2), §2.3 and (M1)–(M4) hold for every
$m\ge1$; (T1) and Proposition 6.2 are not needed). Here $\Sigma=\{\phi_\alpha(\pm1)\}$ and the grid hyperplanes are grid points: finitely many fixed points, which a.s. are not zeros
(Lemma 4.5), so types (i), (ii) of Lemma 3.3 do not occur and $F=0$ in (5.1). Also $|J^\partial|\le C_\Sigma$ and $|J|\asymp s^{-1}\sqrt d$. The cell counts satisfy $N(f;C_Q)\le S_Q(\frac14)$, a sum
of edge counts with joint **exponential** tails (Proposition 6.1, Corollary 6.3(c) with exponent $1/m=1$). The proof of §8 then gives: $E_1,E_3$ at speed $d^{1/2}$ (Propositions 7.1,
7.2); $E_2$ at speed $|J|\asymp\sqrt d$ by (T3)(i) with $a=1$; $E_4=\varnothing$; $\mathbb P(E_5)\le\sum_{Q\in J^\partial}\mathbb P\{S_Q\ge\eta V_d/C_\Sigma\}\le C_\Sigma C_F(s)e^{-c_F(s)\eta V_d/C_\Sigma}$. Hence
$\mathbb P\{N_d>(\frac1\pi+\varepsilon)\operatorname{length}_g(\mathbb RX)\sqrt d\}\le Ce^{-c\sqrt d}$, and with (M1) (speed $d^{m/2}=\sqrt d$),
$\mathbb P\{|N_d-\frac1\pi\operatorname{length}_g(\mathbb RX)\sqrt d|>\varepsilon\sqrt d\}\le Ce^{-c\sqrt d}$. $\square$
(For $m=1$ the speed $\sqrt d$ is the volume speed $d^{m/2}$; whether it is sharp is not addressed here.)

## 12. P6 (novelty): VALID as far as the searches reach (no counterexample found)

P6 is a negative statement about the literature; it cannot be proved, only tested. *Searches done* (arXiv API, sorted by submission date, up to
60 hits per query; code in `code_blind_A/lit_search.py`, `lit_search2.py`; raw output only in `/tmp/aut_blindA_7q/`), 34 queries:
`"real algebraic"` combined with nodal/concentration, `"large deviation"`, components/deviation, `"upper tail"`, Betti/probability, `"connected components"`/random,
nodal/tail, components; `"real zeros"` with `"real algebraic curve"`, `"Riemann surface"`, `"line bundle"`, `"large deviations"`; `"random real sections"`;
`"real sections"`/concentration; `"Betti numbers"`/`"random real"` with deviation and exponential; rarefaction (also with `au:Ancona`); `"exponential concentration"`/nodal;
`"upper tail"`/nodal; `"nodal components"`/concentration; `"Bergman kernel"` with `"real zeros"`/concentration and with nodal/components; `"real projective manifold"`/random;
Kostlan with concentration and with `"upper tail"`; `"number of real roots"`/exponential; `"real roots"`/concentration/polynomials; `"real Riemann surface"`/zeros;
`"line bundle"`/random/concentration/real; `"random real algebraic"` with hypersurfaces/probability and with components; author queries `au:Ancona`, `au:Letendre`,
`au:Gayet AND au:Welschinger`; abstracts fetched for arXiv:1806.10481, 2501.10226, 1911.12182, 2009.11951, 1005.3228, 2303.11924, 2604.18350, 2110.03198, 2311.15446,
2402.08773, 1709.06760.

*Findings (closest results).*
- **Real zeros on real curves ($m=1$).** Ancona, arXiv:1806.10481 (IMRN 2021; the sheet's Anc21, Theorem 1.1): deviations of $\#Z_s$ from the mean are rare, with
  asymptotics of all central moments; the deviation bounds are moment-based and **not exponential** (the sheet describes them as faster than every power of $d$;
  KLT15-B §9 quotes $O(c(d)^{-k}d^{-(1+\alpha)/2})$; I did not open the full text to decide between these readings, and either way they are not exponential). Ancona–Letendre, arXiv:1911.12182: moments,
  strong law, CLT for Kostlan's roots and real zeros on real curves in the Fubini–Study model; no exponential tail. Aguirre–Nguyen–Wang, arXiv:2402.08773 (the sheet's
  ANW25): concentration for several one-variable polynomial models; according to KLT15-B §9 its Thm. 2.9 covers the one-variable Kostlan (elliptic) ensemble at speed
  $\sqrt n/\mathrm{polylog}(n)$, i.e. $(\mathbb CP^1,\mathcal O(1),h_{FS})$ only. These are polynomial models on $\mathbb R$ or $\mathbb RP^1$, not sections over a general real curve with a
  general metric, so they do not contradict the $m=1$ part of P6. Ancona's abstract (arXiv:1806.10481) and KLT15-B §9 quote the bound
  $\mathbb P\{|\#Z-\mathbb E\#Z|>c(d)\sqrt d\}=O(c(d)^{-k}d^{-(1+\alpha)/2})$ and a remark that an exponential bound for real-analytic metrics was work in progress; my author search
  `au:Ancona` (13 hits, up to 2025) shows no such later preprint. Basu–Dembo–Feldheim–Zeitouni,
  arXiv:1709.06760: stationary processes on $\mathbb R$, not real algebraic curves. Can–Nguyen, arXiv:2311.15446 (Kac polynomials): polynomial tails.
- **Upper tails far above the mean (from the abstracts, and from the literature section §9 of KLT15-B, which I read but whose cited papers I did not open).**
  Gayet–Welschinger, arXiv:1005.3228 (GW11): Thm. 1 (near-maximal curves on surfaces) and Thm. 2 for real curves, $\mathbb P\{N_d\ge\varepsilon(d)\sqrt d\}\le Cd^{3/2}e^{-D\varepsilon(d)^2}$,
  which is useful only for $\varepsilon(d)\gg\sqrt{\log d}$, i.e. for counts $\gg$ the mean; Ancona, arXiv:2009.11951 (Anc20, JEMS 2024; also Diatta–Lerario DL22, cited
  by the sheet): exponential rarefaction of maximal and near-maximal hypersurfaces, counts $\asymp d^m$; Ancona–Letendre (Ann. Henri Lebesgue 2021, real curves): an
  upper tail for $\#Z_d>\varepsilon_d\sqrt d$ only with $\varepsilon_d\to\infty$; Bayraktar–Karaca, arXiv:2212.02343: maximal curves are exponentially rare. None is at the level of
  the mean ($\varepsilon\cdot\mathbb EN_d$ with fixed $\varepsilon$). Gayet–Welschinger arXiv:1107.2288, 1207.1579, 1303.3035,
  1307.5287 and Letendre arXiv:1408.2107, 1608.05658, 1707.09771: expectations and variances. Ancona–Gass–Letendre–Stecconi arXiv:2501.10226 (AGLS25):
  cumulant asymptotics, strong law and CLT for nodal volumes (super-polynomial, not exponential, concentration of volumes; no component counts).
  Kişisel–Bayraktar arXiv:2604.18350, 2110.03198: expectations for Kostlan plane curves. arXiv:2303.11924: variance concentration for polynomial systems as the
  number of variables grows. Nazarov–Sodin-type exponential concentration exists for eigenfunction ensembles only (spherical harmonics arXiv:0706.2409, arithmetic
  waves arXiv:1604.00638, Laplace eigenfunctions arXiv:2012.10302), not for real algebraic sections.
- **Kostlan ($\mathbb CP^m$, $\mathcal O(1)$, $h_{FS}$).** Only N095 item (10) itself (KUT-B) gives the exponential upper tail at the mean level.

*Conclusion.* No published exponential upper-tail bound at the level of the mean for $N_d$ was found, either for $m\ge2$ beyond Kostlan's hypersurfaces or for real
zeros on a general real algebraic curve. Caveats: arXiv abstracts only (no full-text search of journals); Ancona's Theorem 1.1 was taken from the sheet and the
abstract, not from the full text.

## 13. Numerics (evidence only)

`code_blind_A/toric_m1.py` (2 BLAS threads, `nice -n 10`, about 40 s): the setting of P5 on $(\mathbb CP^1,\mathcal O(1))$ with the real structure $z\mapsto\bar z$ and a
**toric, non-Fubini–Study** metric, weight $\psi=\Psi(\log|z|^2)$, $\Psi(t)=\log(1+e^t)+\frac12\chi(t)$, $\chi=e^t/(1+e^t)^2$ (smooth on $\mathbb CP^1$; $\Psi''>0$). Monomials are
orthogonal, so the real orthonormal basis is explicit; $\operatorname{length}_g(\mathbb RP^1)=\int\sqrt{\Psi''}\,dt=3.30839$ (Fubini–Study: $\pi$). Zeros counted by sign changes on a
cyclic grid of $\mathbb RP^1$ with $g$-spacing $1/(40\sqrt d)$, $d$ even.

| $d$ | samples | $\mathbb EN_d/(V_d/\pi)$ | sd$/d^{1/4}$ | $\mathbb P\{N_d>(\frac1\pi+0.06)V_d\}$ | $-\log\mathbb P/\sqrt d$ | $\mathbb P\{N_d>(\frac1\pi+0.1)V_d\}$ | $-\log\mathbb P/\sqrt d$ |
|---|---|---|---|---|---|---|---|
| 64 | 40000 | 0.9972 | 0.773 | 1.1e-1 | 0.275 | 1.1e-1 | 0.275 |
| 256 | 40000 | 0.9986 | 0.775 | 8.8e-2 | 0.152 | 2.3e-2 | 0.237 |
| 1024 | 20000 | 0.9990 | 0.769 | 4.5e-2 | 0.097 | 4.5e-3 | 0.169 |
| 4096 | 6000 | 0.9994 | 0.783 | 1.4e-2 | 0.066 | 8.3e-4 | 0.111 |

Reading: the mean matches $\nu V_d$ with $\nu=1/\pi$ for a non-Fubini–Study metric ((M2)), and the standard deviation is $\approx0.78\,d^{1/4}$. At these degrees the
upper tail is in the moderate-deviation range: the Gaussian approximation predicts $-\log\mathbb P/\sqrt d\to(\varepsilon L/0.78)^2/2\approx0.033$ ($\varepsilon=0.06$), $0.091$ ($\varepsilon=0.1$),
plus a prefactor correction of order $\log d/\sqrt d$, which matches the slow decrease in the table. This is consistent with an upper tail at speed $\sqrt d$ (P5), but
it cannot distinguish speeds at these sizes and proves nothing.

## 14. Summary of the route; inputs that are specific to Kostlan's ensemble; weakest points

*Route.* The architecture of item (10) (KUT-B): cells of size $s/\sqrt d$, truncation at level $M$, joint stretched-exponential tails of cell and face counts
(Taylor polynomials, refined Bézout (T1), minimal faces (T2)), Jensen on edges, and the summation lemma (T3). Three replacements make it work for general
$(X,c_X,L,c_L,h)$:
1. **Bulk by Gaussian isoperimetry** (Proposition 7.1): the truncated good-cell count cannot exceed $(\nu+3\eta)V_d$ except with probability $e^{-cd^{m/2}}$,
   from (M4) (mean and lower tail of item (15)), the Plancherel–Pólya inequality (Lemma 4.4) and the stability Lemma 5.1. This replaces the KLT finite-range
   cut-off and Hoeffding, which used the exact Kostlan kernel. Bad cells are handled the same way (Proposition 7.2) with a uniform Bulinskaya bound (Lemma 4.5).
2. **Complex suprema by a Gaussian quadratic form** (Lemma 4.2): $\sum_c(\Psi^*_c)^2\le C\langle\xi,T\xi\rangle$, $0\le T\le I$, $\operatorname{tr}T\le C|S|$. It uses only the on-diagonal
   asymptotics (BK0) and the sub-mean-value inequality (§2.3) at complex points, so no off-diagonal Bergman estimate at complex points is needed (KUT-B used the
   exact kernel and Borell–TIS).
3. **Holomorphic real charts with normalised real frames** (§3.1–3.2) and seams $\Sigma$ (§3.3): the rescaled holomorphic coefficient $\Phi_c$ plays the role of
   Kostlan's chart polynomial; its real values and gradients are non-degenerate by the near-diagonal limit (BK1) and decorrelated by Ma–Marinescu (BK2) at real points
   (Lemma 4.3). Cube-sphere cells are replaced by grid cubes in finitely many charts; the seam faces and boundary cubes cost
   $O(s^{-1}d^{m/2})$ and $O(s^{1-m}d^{(m-1)/2})$ terms with fast tails.

*Kostlan- or sphere-specific inputs of the verified targets that were not used:* see §2.6 (KUT-B Lemmas 3.1–3.4, KLT 6.2–6.4, 7.3–7.4, 8.1–8.3, 9.4–9.5,
10.1–10.2, (H3), NS16 Theorem 3 for Kostlan, Proposition 8.2). The inputs used from KLT15-B (F1–F3, I1/L0, Lemma 4.2, the chain-rule step of Lemma 4.4, L1, L2)
are for general real algebraic $(X,L,h)$.

*Weakest points (where an auditor should look).*
- (2.2): the uniform $C^2$ local limit at an arbitrary real base point in a holomorphic real chart. I took it from KLT15-B L0 and the chain-rule step of their
  Lemma 4.4 (base points there are cell corners; the argument is uniform in the base point). The derivation via $\exp_p^{-1}\circ\phi_\alpha$ is one line but was not
  rechecked against DLM's text.
- Lemma 4.3(ii): derivatives of the cross-covariance through (BK2) with $k\le2$; the frames $e^\sharp$ contribute factors $d|d\varphi_c|\le C\rho\sqrt d$, which the
  $d^{-1/2}$ per derivative absorbs. The constant $c_{\rm MM}$ is used only qualitatively.
- (T2) is used in $\mathbb RX$ for families of chart images. KUT-B state it on $\mathbb S^m$; its proof is purely topological, which I checked at the level of the
  statement, not line by line.
- (T1) for $k\ge3$ is imported from KUT-B Lemma 4.1 (verified with item (10)); KUT-B itself records that some steps of its transplant of the planar lemma
  were checked for dimension dependence by reading. P1 uses it for $k=2,\dots,m$; P5 does not use it.
- Prop. 7.1 needs only $\gamma(A')\le\frac12$, i.e. (M4); the isoperimetric speed is $d^{m/2}$, so for P1–P2 the bottleneck is truncation and faces, as in item (10).

## Progress log (PT)
- 10:15 PT: started; read the brief, `targets/ROLES.md`, the N095 sheet.
- 10:28 PT: route fixed (see §14): the proof of item (10) (KUT-B) with three replacements — Gaussian isoperimetry for the bulk of the cells
  (no finite-range cut-off), a Gaussian quadratic form for complex suprema (no off-diagonal decay at complex points), and holomorphic real
  charts of $X$ with seams for the cells.
- 10:30 PT: first arXiv batch done (22 queries); second batch started (12 queries plus abstracts).
- 10:33 PT: §§1–3 written and saved (setting, imported results with hypothesis checks, charts, normalised frames, cells, faces).
- 10:41 PT: §§4–6 written and saved (uniform estimates, stability lemma, decomposition, joint tails); KUT-B Prop. 5.1/6.1 re-read for the exact steps.
- 10:44 PT: §§7–11 written and saved (isoperimetric bulk and bad cells; proofs of P1–P5).
- 10:46 PT: numerics run (`toric_m1.py`, about 40 s, 2 threads, `nice -n 10`); §§12–14 written and saved.
- 10:47–10:51 PT: audit pass over the whole file; KLT15-B §7 (L4, the case $m=1$ of item (15)) and §9 (its literature check) read; fixes: the seam
  subdivision includes the corners $\pm1$, local finiteness restated for three box complexes, two-sided bi-Lipschitz bound in Lemma 3.1, the chain-rule
  step behind (2.2) written out, Cauchy's inequality in (T9), P6 extended (Gayet–Welschinger Thm. 2, Ancona JEMS, Ancona–Letendre, Bayraktar–Karaca, ANW25 Thm. 2.9);
  domains of regularity in Lemma 4.5 made explicit; (T1) inherited weak point recorded.
- 10:51 PT: finished. Verdicts: P1–P5 VALID (own proofs, §§3–11); P6 VALID as far as the searches reach (§12). No contradiction to any claim was found.
