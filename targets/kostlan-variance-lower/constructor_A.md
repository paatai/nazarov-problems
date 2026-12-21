**STATUS: PROVED** — main claim (Theorem 1): $\operatorname{Var}N(f_n)\ge c_m\,n^{m/2}$ for Kostlan's ensemble on $\mathbb S^m$, every $m\ge2$ and
$n\ge n_0(m)$, with ineffective constants $c_m,n_0(m)$; with the verified upper bound, $\operatorname{Var}N(f_n)\asymp n^{m/2}$ (also for the number of nodal domains). Constructor's claim,
audit pending. *(Saves 2026-12-21: shortly after 02:58, 03:08, 03:25 PST; final save 03:26 PST, see §15.)*

Version 2 (2026-12-21 04:18 PST): fixes of hostile audit A (`audit_hostile_A.md`, md5 6eb1160b…) applied, nothing else changed (version 1: md5
9687cdbf…). F1: §2 "Counts" (c), $u\in C^2$ on a neighbourhood of $\bar U$. F2: Theorem 3(a) now cites the non-symmetric clause of Lemma 5.2 (the
audit's first option; the sentence on pairs $\pm p$ kept as a remark). F3: §1 Remarks (1)–(3) reworded (sketch, not claimed; rank obstruction,
heuristically step (iii)). F4: ledger row L7.4, correct hypothesis. R1: the constants $c_m,n_0(m)$ are stated to be ineffective (STATUS line, §12).
R2: §11 observation (1), "not reproduced in audit A". R3: §12 verdict, novelty claimed for Theorem 1 and the big-bump lemma only; the decomposition
and the Hoeffding projection are an elementary reduction.

Summary. For the Kostlan ensemble $f_n$ on $\mathbb S^m$, $m\ge2$, we prove $\operatorname{Var}N(f_n)\ge c_m n^{m/2}$ for $n\ge n_0(m)$,
which together with the verified upper bound gives $\operatorname{Var}N(f_n)\asymp n^{m/2}$. The proof has three parts. (i) *Gershgorin
decomposition:* for a maximal $D_m/\sqrt n$-separated set of $J\asymp n^{m/2}$ projective centres $c_j$, the reproducing kernels
$K_{c_j}=(c_j\cdot x)^n$ have a Gram matrix of norm $\le2$, so $f_n\overset d=g+\tfrac12\sum_j\xi_jK_{c_j}$ with $g$ Gaussian independent of i.i.d.
$\xi_j\sim N(0,1)$. (ii) *Hoeffding projection:* $\operatorname{Var}N\ge\sum_j\operatorname{Var}\Psi(\xi_j)$, where
$\Psi(t)=\mathbb E N(f^{(j)}+\tfrac t2K_{c_j})$ and $f^{(j)}:=f_n-\tfrac12\xi_jK_{c_j}$. (iii) *Big-bump lemma:* there is $t_1=t_1(m)$ with
$\Psi(t)\le\mathbb EN(f_n)-1$ for all $t\in[t_1,t_1+1]$ and all $n\ge n_0(m)$. Part (iii) is new in the form needed here. It compares a big bump with
the typical field at $O(1)$ precision using only first moments: a deterministic accounting inequality (cut the bump off outside two antipodal caps,
then switch the cut-off back on along a one-parameter path) and three Kac–Rice expectations (critical points in the caps, the zero set on the cap
boundaries, and discriminant crossings along the path, weighted by the bump outside the caps), plus the local limit of the mean component count.

---

## 0. Claims ledger

| # | Claim | Tag | Depends on |
|---|---|---|---|
| T1 | **Main theorem.** $m\ge2$: $\operatorname{Var}N(f_n)\ge c_mn^{m/2}$ for $n\ge n_0(m)$; with (1) of the problem, $\operatorname{Var}N(f_n)\asymp n^{m/2}$ | [proved — audit pending] | L3.1, L3.2, L4.1, L4.2, T2 |
| T2 | **Big-bump lemma (Kostlan).** $\Psi(t)\le\mathbb EN(f_n)-1$ for $t\in[t_1,t_1+1]$, $n\ge n_0(m)$, uniformly in the centre | [proved — audit pending] | T3, L6.1, L7.1–L7.5, L8.1–L8.3 |
| T3 | **Accounting inequality** (deterministic, any closed manifold with or without a free involution) | [proved — audit pending] | L5.1, L5.2, superadditivity/locality (KLT 9.2) |
| P4 | **Stand-alone big-bump criterion** (Gaussian field + deterministic bump; three Kac–Rice integrals) | [proved — audit pending] | T3, L6.1, L7.1–L7.3, L7.5 |
| L3.1 | Gershgorin: $D_m$-separated centres have $\lVert G\rVert\le2$; $J\ge\kappa_mn^{m/2}$ | [proved — elementary] | packing |
| L3.2 | Decomposition $f_n\overset d=g+a\sum\xi_jK_{c_j}$, $a=\frac12$; $\operatorname{Cov}f^{(j)}\ge\frac34\operatorname{Cov}f_n$ | [proved — elementary] | L3.1 |
| L4.1 | Hoeffding: $\operatorname{Var}\Phi\ge\sum_j\operatorname{Var}\mathbb E[\Phi\mid\xi_j]$ | [proved — classical] | — |
| L4.2 | $\Psi\le\mathbb E\Psi(\xi)-1$ on $[t_1,t_1+1]$ $\Rightarrow$ $\operatorname{Var}\Psi(\xi)\ge P(\xi\in[t_1,t_1+1])$ | [proved — trivial] | — |
| L5.1 | Components of $Z(g)$ meeting a closed chart ball $\le\#\mathrm{Crit}(g;B^\circ)+\#\mathrm{Crit}(g|_{\partial B})$ ($m\ge3$), resp. $+\#(Z(g)\cap\partial B)$ ($m=2$) | [proved — elementary] | Jordan–Brouwer |
| L5.2 | Jump lemma for smooth one-parameter families with antipodal parity: $\lvert\Delta N\rvert\le2q$ at a time with $q$ Morse pairs | [proved — transplanted from KV Lemma 3.5′(b)] | KV 3.5′.E, 3.5′.G |
| L6.1 | Genericity: no singular zeros, no degenerate zeros of the path field (self-contained net arguments) | [proved — standard] | — |
| L7.1 | $\mathbb E\lvert\det(D+H)\rvert\le C_m\prod_i(1+\lvert\lambda_i(D)\rvert)$ | [proved — elementary] | — |
| L7.2 | Far-field crossing count (Kac–Rice in $(s,x)$) | [proved — audit pending] | Kac–Rice [AW09, Thm 6.2], L6.1, L7.1 |
| L7.3 | Near-field critical points of Gaussian field $+$ deterministic $\mu$: $\le C\int\prod_i(1+\lvert\lambda_i(\nabla^2\mu)\rvert+\lvert\nabla\mu\rvert)e^{-\lambda\lvert\nabla\mu\rvert^2/2}$ | [proved — audit pending] | Kac–Rice, L7.1 |
| L7.4 | Gaussian-shaped bump: the L7.3 integral over $B(0,R)$ is $\le C_m(1+R^{m-1})$ when $T\ge1$ and $T\ge e^{R^2/2-1}R^{-(m+2)}$ (constant $C(m,\lambda)$) | [proved — calculus] | explicit formulas |
| L7.5 | Boundary terms on a chart sphere | [proved — audit pending] | Kac–Rice, L7.1 |
| L8.1 | Chart covariance $k_n\to e^{-\lvert u-v\rvert^2/2}$ in $C^k_{loc}$; uniform non-degeneracy of $f^{(j)}$ in the chart | [proved — elementary] | — |
| L8.2 | Explicit bump derivatives (chart and global) | [proved — calculus] | — |
| L8.3 | Local mean count: $\mathbb EN(f_n;\text{cap of chart radius }R)\ge(\nu_m-\eta)\omega_mR^m$ for $R\ge R_0(\eta)$, $n\ge n_1(R,\eta)$ | [proved — audit pending] | NS16 Thm 1, KLT Lemma 11.1 + 9.2 |
| R10.1 | $m=1$ analogue reproves $\operatorname{Var}\ge c\sqrt n$ (Rolle replaces L5.1) | [conditional on the 1-D replacements of L5.1, L5.2 described in §10.1 — sanity check, not claimed] | as T1 |
| R10.2 | Bargmann–Fock analogue $\operatorname{Var}N(F;\Lambda_R)\ge cR^m$ (already known [BMM24]) | [conditional on a box version of L5.2 — sketch only] | — |
| R10.3 | The mechanism fails for spherical harmonics / random plane waves | [proved for the rank obstruction to step (i); heuristic for the remaining failure points] | — |
| N | Numerics: paired Monte Carlo of $\mathbb E[N\mid f_n(c)=y]-\mathbb EN$ on $\mathbb S^2$, and of the gain term vs. the loss | [numerical — evidence only] | `code_A/bigbump_s2.py`, `code_A/capcount_s2.py` |

Abbreviations for in-repo sources (cited by section; see §14): **KV** = `targets/kostlan-variance/constructor_A.md` (upper bound; facts F1–F5,
Lemma 3.5′); **KLT** = `targets/kostlan-lower-tail/constructor_A.md` (charts, locality/superadditivity, coupling Lemma 11.1).

---

## 1. Results

Throughout, $m\ge2$, $\mathcal H_n$ is the space of real homogeneous polynomials of degree $n$ in $m+1$ variables with the Bombieri–Weyl inner
product, $f_n$ is the standard Gaussian vector of $\mathcal H_n$, so that $\mathbb Ef_n(x)f_n(y)=(x\cdot y)^n$, and $N(f_n)$ is the number of
connected components of $Z(f_n)=\{x\in\mathbb S^m:f_n(x)=0\}$ (a.s. a smooth closed hypersurface, KV Lemma 3.1(a)).

**Theorem 1 (main).** For every $m\ge2$ there are $c_m>0$ and $n_0(m)$ such that
$$\operatorname{Var}N(f_n)\ \ge\ c_m\,n^{m/2}\qquad(n\ge n_0(m)).$$
Together with the verified upper bound $\operatorname{Var}N(f_n)\le C_mn^{m/2}$ (problem statement, (1)) this gives $\operatorname{Var}N(f_n)\asymp n^{m/2}$.
The number of nodal domains is $N(f_n)+1$ (Alexander duality with $\mathbb Z/2$ coefficients [Hat02, Thm 3.44]: for a closed smooth hypersurface
$Z\subset\mathbb S^m$ with $N$ components, $\tilde H_0(\mathbb S^m\setminus Z;\mathbb Z/2)\cong H^{m-1}(Z;\mathbb Z/2)\cong(\mathbb Z/2)^N$), so the same two-sided
bound holds for it.

**Theorem 2 (big-bump lemma for Kostlan).** Let $a=\frac12$, $c\in\mathbb S^m$, $K_c(x)=(c\cdot x)^n$, and let $\phi$ be a centred Gaussian
element of $\mathcal H_n$ with covariance operator $\operatorname{Cov}\phi=I-a^2|K_c\rangle\langle K_c|$ (as an operator on $\mathcal H_n$). Put
$\Psi(t):=\mathbb EN(\phi+atK_c)$. There are $t_1=t_1(m)$ and $n_0(m)$ such that for $n\ge n_0(m)$,
$$\Psi(t)\le\mathbb EN(f_n)-1\qquad\text{for all }t\in[t_1,t_1+1].$$
(Note $\phi+a\xi K_c\overset d=f_n$ for $\xi\sim N(0,1)$ independent of $\phi$, so $\mathbb E\Psi(\xi)=\mathbb EN(f_n)$.)

**Theorem 3 (accounting inequality; deterministic, stand-alone).** Let $M$ be a closed Riemannian $m$-manifold, $m\ge2$, with either no
symmetry or a fixed-point-free isometric involution $\iota$ and a sign $\varepsilon\in\{\pm1\}$; in the symmetric case all functions below satisfy
$u\circ\iota=\varepsilon u$ and $\chi\circ\iota=\chi$. Let $\varphi,k,\chi\in C^\infty(M)$ with $0\le\chi\le1$, let $B\subset M$ be a finite disjoint
union of closed chart balls (images of closed Euclidean balls under smooth embeddings of slightly larger open balls), $\iota(B)=B$ in the
symmetric case, with $\chi=0$ on $M\setminus B^\circ$. For $s_0,t\in\mathbb R$ put
$$h_s:=\varphi+sk,\qquad \gamma_s:=\varphi+\big(t\chi+s(1-\chi)\big)k\quad(s\in I:=[s_0\wedge t,s_0\vee t]),\qquad g:=\gamma_{s_0}.$$
Assume (G-i) $0$ is a regular value of $h_{s_0}$, $h_t$, $g$ and $g|_{\partial B}$; (G-ii) the map $Z(s,x):=(\gamma_s(x),\nabla\gamma_s(x))$ has finitely
many zeros in $I\times M$, none with $s\in\partial I$, and at each zero $(s',x')$: $(1-\chi(x'))k(x')\ne0$ and $\operatorname{Hess}\gamma_{s'}(x')$ is
non-degenerate. Then
$$N(h_t)-N(h_{s_0})\ \le\ \#Z^{-1}(0)\ +\ \#\mathrm{Crit}(g;B^\circ)\ +\ \beta(g;\partial B)\ -\ N(h_{s_0};B^\circ),$$
where $N(u;U)$ is the number of components of $Z(u)$ contained in $U$, and $\beta(g;\partial B):=\#\mathrm{Crit}(g|_{\partial B})$ if $m\ge3$,
$\beta(g;\partial B):=\#(Z(g)\cap\partial B)$ if $m=2$.

**Proposition 4 (stand-alone big-bump criterion).** In the setting of Theorem 3, let $\varphi$ be a centred Gaussian field on $M$ with $C^3$ paths
such that for every $x$, in orthonormal frames, $\operatorname{Cov}(\varphi(x),\nabla\varphi(x))\ge\lambda I_{m+1}$ and every entry of
$\operatorname{Hess}\varphi(x)$ has variance $\le\Lambda$; let $s_0=\xi\sim N(0,1)$ be independent of $\varphi$, and write $\Psi(t):=\mathbb EN(h_t)$.
Let $B=\bigsqcup_i\Phi_i(\bar B(0,r_i))$ with charts $\Phi_i$ in which $F_i:=\varphi\circ\Phi_i$ satisfies, on $\bar B(0,r_i)$,
$\operatorname{Cov}(F_i,\nabla F_i)\ge\lambda I_{m+1}$, $\operatorname{Cov}\nabla F_i\le\lambda^{-1}I_m$ and $\operatorname{Var}\partial_{ab}F_i\le\Lambda$.
Then, with $\mu_s:=(t\chi+s(1-\chi))k$, $\mu:=\mu_\xi$, $\mu_i:=\mu\circ\Phi_i$ and $C=C(m,\lambda,\Lambda)$,
$$\begin{aligned}\Psi(t)-\mathbb E\Psi(\xi)\ \le\ &C\,\mathbb E_\xi\!\int_{I}\!\!\int_M|(1-\chi)k|\big(1+\lVert\operatorname{Hess}\mu_s\rVert+|\mu_s|+|\nabla\mu_s|\big)^m\,dV\,ds\\
&+C\,\mathbb E_\xi\sum_i\int_{B(0,r_i)}\prod_{l=1}^m\big(1+|\lambda_l(\nabla^2\mu_i)|+|\nabla\mu_i|\big)e^{-\lambda|\nabla\mu_i|^2/2}\,du\\
&+C\,\mathbb E_\xi\sum_i\int_{\partial B(0,r_i)}\big(1+\lVert\nabla^2\mu_i\rVert+|\nabla\mu_i|+|\mu_i|\big)^{m-1}d\sigma\ -\ \mathbb EN(h_\xi;B^\circ)\end{aligned}$$
(provided $r_i\ge1$; the Euclidean quantities refer to the chart coordinates, and $\mathbb E\Psi(\xi)=\mathbb EN(h_\xi)$).

So a bump kills $\gtrsim$ volume-many components on average as soon as (a) the bump is *radially steep* inside $B$ (the second integral is
$o(\operatorname{vol}B)$), (b) it is *negligible outside* $B$ (the first integral is $o(1)$), and (c) the local mean count of the unperturbed field in
$B^\circ$ is of order $\operatorname{vol}B$. For Kostlan, $B$ is the pair of antipodal caps of chart radius $R'+1$ with
$R'^2\approx2\log t$, (a)–(c) give $O(R'^{m-1})$, $o(1)$ and $\asymp R'^m$ respectively (§9).

**Remarks.** (1) $m=1$ (zeros of Kostlan polynomials on $\mathbb S^1$): the same scheme, with Rolle's theorem replacing Lemma 5.1 and jump $4$
instead of $2$, would give $\operatorname{Var}\ge c\sqrt n$ (sketch, not claimed; §10.1), matching the known order [Dal15]. (2) Bargmann–Fock on
$\mathbb R^m$: the same scheme would give $\operatorname{Var}N(F;\Lambda_R)\ge cR^m$ — known by [BMM24, Thm 1.3] — once the jump lemma is extended
to the box count (sketch, not claimed; §10.2). (3) For random spherical harmonics and random plane waves the scheme fails at step (i) (rank
obstruction, §10.3) and, heuristically, at step (iii), consistent with the fact that only $\operatorname{Var}\ge n^\sigma$ is known there [NS20].

---

## 2. Setting, notation, standing facts

- **Metric.** We work on the set $\mathbb S^m$ with the metric $g_n:=n\cdot g_{\rm round}$, i.e. on $\mathbb S^m(\sqrt n)$; $\nabla$, $\operatorname{Hess}$,
  $dV$ refer to $g_n$, and frames are $g_n$-orthonormal. $\delta(x,y):=\arccos|x\cdot y|\in[0,\pi/2]$ is the projective distance (round metric).
- **RKHS.** $\mathcal H_n$ has reproducing kernel $K(x,y)=(x\cdot y)^n$: $u(x)=\langle u,K_x\rangle$ for $u\in\mathcal H_n$. $K_c:=K(c,\cdot)$ has
  $\lVert K_c\rVert=1$ and $\langle K_c,K_{c'}\rangle=(c\cdot c')^n$. A centred Gaussian vector $\phi$ of $\mathcal H_n$ with covariance operator
  $\Sigma$ has $\operatorname{Cov}(L_1\phi,L_2\phi)=L_1\Sigma L_2^*$ for linear functionals $L_i$; $f_n$ has $\Sigma=I$.
- **F1, F2, F3 (KV §2).** $(f_n(x),\nabla f_n(x))$ has covariance $I_{m+1}$; each entry of $\operatorname{Hess}f_n(x)$ has variance $\le3$;
  $u(-x)=(-1)^nu(x)$ for $u\in\mathcal H_n$.
- **Kernel profile.** $|K_c(x)|=\cos^n\delta(x,c)$. Write $y:=\sqrt n\,\delta(x,c)$ (rescaled projective distance). By KV §2 ("geodesic process"),
  with $\theta$ the round angle from $c$ (or from $-c$), $K_c$ is a function of $\theta$ with
  $\partial_\rho K=-\sqrt n\sin\theta\cos^{n-1}\theta$, $\partial^2_\rho K=(n-1)\sin^2\theta\cos^{n-2}\theta-\cos^n\theta$ along unit-speed
  ($g_n$) geodesics from $c$, and tangential Hessian eigenvalue $\partial_\rho K\cdot\cot\theta/\sqrt n=-\cos^n\theta$ (multiplicity $m-1$).
- **Gnomonic chart.** For $c\in\mathbb S^m$ and $O$ an isometry $\mathbb R^m\to c^\perp$, $\psi_c(u):=(c+Ou/\sqrt n)/|c+Ou/\sqrt n|$, $u\in\mathbb R^m$
  (KLT Cor. 7.3). It maps $\mathbb R^m$ diffeomorphically onto $\{c\cdot x>0\}$, with $\sqrt n\tan\delta(\psi_c(u),c)=|u|$. For $u\in\mathcal H_n$,
  $u\circ\psi_c(v)=\varrho_n(v)\,u(c+Ov/\sqrt n)$ with
  $$\varrho_n(v):=(1+|v|^2/n)^{-n/2}=K_c(\psi_c(v)).$$
  **Caps.** $C(c,r):=\psi_c(B(0,r))$ (open), $\bar C(c,r)=\psi_c(\bar B(0,r))$, and the antipodal pairs
  $C^\pm(c,r):=C(c,r)\cup C(-c,r)=\{x:\sqrt n\tan\delta(x,c)<r\}$, $\bar C^\pm(c,r)=\{\sqrt n\tan\delta\le r\}$.
- **Counts.** For $u\in C^1(\mathbb S^m)$ with $0$ a regular value, $N(u)$ is the number of components of $Z(u)$, and $N(u;U)$ the number contained in
  an open $U$. We use from KLT 9.2: (a) *locality* — the components of $Z(u)$ contained in $U$ are exactly the components of $Z(u)\cap\bar U$ contained
  in $U$, so $N(u;U)$ depends only on $u|_{\bar U}$; (b) *superadditivity* — $N(u;U_1\cup U_2)\ge N(u;U_1)+N(u;U_2)$ for disjoint open $U_i$, and
  $N(u)\ge N(u;U)$; (c) *lower semicontinuity* — if $u\in C^2$ on a neighbourhood of $\bar U$, $|u|+|\nabla u|>0$ on $\bar U$ and $\bar U$ is compact, then $N(u;U)<\infty$
  and $N(v;U)\ge N(u;U)$ whenever $\sup_{\bar U}|v-u|$ is small enough. (These are purely topological, proved in KLT §9.2 for open subsets of
  $\mathbb R^m$; they transfer to $\mathbb S^m$ verbatim, or through charts by KLT Lemma 8.4.)
- **BF constant.** $F_{BF}$ is the centred Gaussian field on $\mathbb R^m$ with covariance $e^{-|u-v|^2/2}$; $\nu=\nu_m>0$ is its Nazarov–Sodin
  constant: $N(F_{BF};B(0,R))/(\omega_mR^m)\to\nu$ in $L^1$ as $R\to\infty$ [NS16, Thm 1] ($\omega_m:=|B(0,1)|$; positivity of $\nu$: [NS16, §1.2.2 and
  Thm 1], the field satisfies (ρ1)–(ρ4) of [NS16] as its spectral measure is a Gaussian).
- **Cutoff.** Fix $\chi_0\in C^\infty(\mathbb R)$ non-increasing with $\chi_0=1$ on $(-\infty,0]$, $\chi_0=0$ on $[1,\infty)$.
- **Constants.** $a:=\frac12$ throughout. $C,C_m,c_m$ denote positive constants depending only on $m$ (and on $\chi_0$, fixed once and for all),
  whose values may change from line to line; no attempt is made to optimise them (owner directive).

---

## 3. Step (i): Gershgorin decomposition

**Lemma 3.1 (separated centres).** There are $D_m\ge2$ and $\kappa_m>0$ such that for every $n\ge n_0(m)$ there is a set
$\{c_1,\dots,c_J\}\subset\mathbb S^m$ with $\delta(c_j,c_k)\ge D_m/\sqrt n$ for $j\ne k$, $J\ge\kappa_mn^{m/2}$, and
$$\max_j\sum_{k\ne j}|c_j\cdot c_k|^n\le1.$$
Consequently the Gram matrix $G=(\langle K_{c_j},K_{c_k}\rangle)_{j,k}$ has operator norm $\lVert G\rVert\le2$.

*Proof.* Let $D\ge2$ (fixed below) and let $\{\pm c_j\}$ be a maximal subset of $\mathbb S^m$, symmetric under $x\mapsto-x$, whose classes in
$\mathbb{RP}^m$ are $D/\sqrt n$-separated for $\delta$ (the metric of $\mathbb{RP}^m$ induced by $g_{\rm round}$); pick one representative $c_j$
per class. For $r\le\pi/2$, metric balls of radius $r$ in $\mathbb{RP}^m$ have volume between $v_mr^m$ and $V_mr^m$ (they lift to pairs of
round caps). *Count:* by maximality the balls of radius $D/\sqrt n$ around the $c_j$ cover $\mathbb{RP}^m$, so
$J\ge\operatorname{vol}(\mathbb{RP}^m)/(V_m(D/\sqrt n)^m)=:\kappa_mn^{m/2}$ (once $D/\sqrt n\le\pi/2$). *Row sums:* $|c_j\cdot c_k|=\cos\delta_{jk}$
and $\cos\delta\le e^{-\delta^2/2}$ on $[0,\pi/2]$, so $|c_j\cdot c_k|^n\le e^{-n\delta_{jk}^2/2}$. The balls of radius $D/(2\sqrt n)$ around the $c_k$
are disjoint, so the number of $k$ with $\ell D/\sqrt n\le\delta_{jk}<(\ell+1)D/\sqrt n$ is at most
$V_m((\ell+\frac32)D/\sqrt n)^m/(v_m(D/(2\sqrt n))^m)\le C_m(\ell+2)^m$ (for those $\ell$ with $(\ell+\frac32)D/\sqrt n\le\pi/2$; for larger $\ell$
use the total count $\operatorname{vol}(\mathbb{RP}^m)/(v_m(D/2\sqrt n)^m)\le C_mn^{m/2}$ together with $e^{-n\delta^2/2}\le e^{-n\pi^2/32}$ for
$\delta\ge\pi/4$, a total contribution $\le C_mn^{m/2}e^{-n\pi^2/32}\le\frac12$ for $n\ge n_0$). Hence
$$\sum_{k\ne j}|c_j\cdot c_k|^n\le\sum_{\ell\ge1}C_m(\ell+2)^me^{-\ell^2D^2/2}+\tfrac12\le C'_me^{-D^2/2}+\tfrac12\le1$$
for $D=D_m$ large. Finally $\lVert G\rVert\le\max_j\sum_k|G_{jk}|\le2$ (Schur test for the symmetric matrix $G$). $\square$ [proved — elementary]

**Lemma 3.2 (decomposition).** Let $T:=\sum_{j=1}^J|K_{c_j}\rangle\langle K_{c_j}|$ (operator on $\mathcal H_n$). Then $\lVert T\rVert=\lVert G\rVert\le2$,
so with $a=\frac12$ the operator $I-a^2T$ is positive semi-definite. Let $g$ be a centred Gaussian vector of $\mathcal H_n$ with covariance
$I-a^2T$, independent of i.i.d. $\xi_1,\dots,\xi_J\sim N(0,1)$. Then
$$f_n\overset d=g+a\sum_{j=1}^J\xi_jK_{c_j},$$
and for each $j$, $f^{(j)}:=g+a\sum_{k\ne j}\xi_kK_{c_k}$ is independent of $\xi_j$, centred Gaussian with covariance $I-a^2|K_{c_j}\rangle\langle K_{c_j}|$.
In particular $\operatorname{Cov}f^{(j)}\ge(1-a^2)I=\frac34I$, so for every linear map $L:\mathcal H_n\to\mathbb R^k$,
$\operatorname{Cov}(Lf^{(j)})\ge\frac34\operatorname{Cov}(Lf_n)$.

*Proof.* With $A:\mathbb R^J\to\mathcal H_n$, $Ae_j=K_{c_j}$, we have $T=AA^*$ and $G=A^*A$, so $\lVert T\rVert=\lVert G\rVert$. Covariances of independent
summands add: $(I-a^2T)+a^2T=I$, which is the covariance of $f_n$; both sides are centred Gaussian, so they have the same law. Likewise
$(I-a^2T)+a^2(T-|K_{c_j}\rangle\langle K_{c_j}|)=I-a^2|K_{c_j}\rangle\langle K_{c_j}|\ge(1-a^2\lVert K_{c_j}\rVert^2)I$. The last claim:
$L(I-a^2|K\rangle\langle K|)L^*\ge(1-a^2)LL^*$. $\square$ [proved — elementary]

So each $f^{(j)}$ is exactly a field $\phi$ as in Theorem 2 with $c=c_j$, and by Lemma 3.2 and F1–F2: for every $x$, in $g_n$-orthonormal frames,
$$\operatorname{Cov}\big(f^{(j)}(x),\nabla f^{(j)}(x)\big)\ge\tfrac34I_{m+1},\qquad \operatorname{Var}\operatorname{Hess}f^{(j)}(x)_{ab}\le3.\tag{3.1}$$
(The upper bound holds because $\operatorname{Cov}f^{(j)}\le I$.)

---

## 4. Step (ii): Hoeffding projection; proof of Theorem 1 from Theorem 2

**Lemma 4.1 (first-order Hoeffding bound).** Let $Y,X_1,\dots,X_J$ be independent random elements and $\Phi=\Phi(Y,X_1,\dots,X_J)\in L^2$. Then
$\operatorname{Var}\Phi\ge\sum_{j=1}^J\operatorname{Var}\mathbb E[\Phi\mid X_j]$.

*Proof.* Put $\eta_j:=\mathbb E[\Phi\mid X_j]-\mathbb E\Phi$. For $j\ne k$, $\eta_j,\eta_k$ are independent and centred, so $\mathbb E\eta_j\eta_k=0$; and
$\mathbb E[(\Phi-\mathbb E\Phi)\eta_j]=\mathbb E\big[\mathbb E[\Phi-\mathbb E\Phi\mid X_j]\eta_j\big]=\mathbb E\eta_j^2$. Hence
$0\le\mathbb E\big(\Phi-\mathbb E\Phi-\sum_j\eta_j\big)^2=\operatorname{Var}\Phi-\sum_j\mathbb E\eta_j^2$. $\square$ [proved — classical]

**Lemma 4.2.** Let $\xi\sim N(0,1)$ and $\Psi$ be a bounded measurable function with $\Psi(t)\le\mathbb E\Psi(\xi)-1$ for $t\in[t_1,t_1+1]$. Then
$\operatorname{Var}\Psi(\xi)\ge p(t_1):=P(\xi\in[t_1,t_1+1])>0$.

*Proof.* $\operatorname{Var}\Psi(\xi)\ge\mathbb E\big[(\Psi(\xi)-\mathbb E\Psi(\xi))^2\mathbf 1\{\xi\in[t_1,t_1+1]\}\big]\ge p(t_1)$. $\square$ [proved — trivial]

*Proof of Theorem 1 (given Theorem 2).* Realise $f_n=g+a\sum_j\xi_jK_{c_j}$ as in Lemma 3.2, with the centres of Lemma 3.1. $N(f_n)$ is a.s. defined
and bounded by the Milnor bound (KV F4), hence in $L^2$. By Fubini and the independence of $f^{(j)}$ and $\xi_j$,
$\mathbb E[N(f_n)\mid\xi_j]=\Psi_j(\xi_j)$ a.s., with $\Psi_j(t):=\mathbb EN(f^{(j)}+atK_{c_j})$. By Theorem 2 (applied with $c=c_j$, $\phi=f^{(j)}$)
and Lemma 4.2, $\operatorname{Var}\Psi_j(\xi_j)\ge p(t_1)$ for $n\ge n_0(m)$. By Lemma 4.1 with $Y=g$, $X_j=\xi_j$,
$$\operatorname{Var}N(f_n)\ge\sum_{j=1}^J\operatorname{Var}\Psi_j(\xi_j)\ge J\,p(t_1)\ge\kappa_m\,p(t_1)\,n^{m/2}.\qquad\square$$
(By rotation invariance $\Psi_j$ does not depend on $j$, but this is not needed: Theorem 2 is uniform in the centre.)

---

## 5. Deterministic topology

**Lemma 5.1 (components meeting a ball).** Let $V\subset M$ be open, $\Phi:B(0,r+\epsilon)\to V$ a diffeomorphism onto $V$ (a chart), $B:=\Phi(\bar B(0,r))$,
and $g\in C^\infty(M)$ such that $0$ is a regular value of $g$ and of $g|_{\partial B}$. Let $\#\mathrm{meet}(g;B)$ be the number of components of $Z(g)$
that meet $B$. Then
$$\#\mathrm{meet}(g;B)\le\#\mathrm{Crit}(g;B^\circ)+b_0\big(Z(g)\cap\partial B\big)\le\#\mathrm{Crit}(g;B^\circ)+\beta(g;\partial B),$$
with $\beta$ as in Theorem 3. (If a right-hand count is infinite there is nothing to prove.)

*Proof.* Work in the chart, so $B=\bar B(0,r)\subset\mathbb R^m$ and $g$ is smooth near $B$. *(1) Reduction to $Z(g)\cap B$.* Each component $\Gamma$ of $Z(g)$
meeting $B$ contains a component of $Z(g)\cap B$ (any component of the non-empty compact set $\Gamma\cap B$ is a connected subset of
$Z(g)\cap B$, hence lies in a component of $Z(g)\cap B$, which in turn is a connected subset of $Z(g)$ meeting $\Gamma$, hence lies in $\Gamma$).
Distinct $\Gamma$ are disjoint, so $\#\mathrm{meet}(g;B)\le b_0(Z(g)\cap B)$. *(2) Components meeting $\partial B$.* Each component $K$ of $Z(g)\cap B$ with
$K\cap\partial B\ne\emptyset$ contains a component of $Z(g)\cap\partial B$ (same argument), and distinct $K$ are disjoint; so there are at most
$b_0(Z(g)\cap\partial B)$ of them. *(3) Components inside $B^\circ$.* Let $K$ be a component of $Z(g)\cap B$ with $K\subset B^\circ$. By locality
(KLT 9.2(a) with $U=B^\circ$), $K$ is a component of $Z(g)$; since $0$ is a regular value, $K$ is a compact connected smooth hypersurface in
$B^\circ\subset\mathbb R^m$. By the Jordan–Brouwer separation theorem [GP74, Ch. 2 §5], $\mathbb R^m\setminus K$ has exactly two components, a bounded
one $D_K$ and an unbounded one, each with boundary $K$; as $\mathbb R^m\setminus B^\circ$ is connected, unbounded and disjoint from $K$, $\bar D_K\subset B^\circ$.
Since $K$ is open and closed in the manifold $Z(g)\cap V$, $Z(g)\setminus K$ is closed and disjoint from the compact $K$; take a tubular
neighbourhood $W\cong K\times(-\epsilon',\epsilon')$ of $K$ with $W\cap Z(g)=K$. Of the two connected sets $K\times(0,\epsilon')$, $K\times(-\epsilon',0)$,
exactly one lies in $D_K$ (each lies in one component of $\mathbb R^m\setminus K$, and both components have $K$ in their boundary); call it the
inner collar of $K$. Let $V_K$ be the component of $B^\circ\setminus Z(g)$ containing the inner collar. Since $V_K$ is connected and avoids $K$, and
meets $D_K$, we have $V_K\subset D_K$; so $\bar V_K\subset\bar D_K\subset B^\circ$ is compact, and $\partial V_K\subset Z(g)$ (a boundary point of a component of
the open set $B^\circ\setminus Z(g)$ that lies in $B^\circ$ lies in $Z(g)$). As $g$ has no zero in $V_K$, $|g|$ attains a positive maximum on $\bar V_K$ at a
point $p_K\in V_K$, a local extremum of $g$: $p_K\in\mathrm{Crit}(g;B^\circ)$.

*Injectivity.* Let $K\ne K'$ be two such components; we show $V_K\ne V_{K'}$, hence $V_K\cap V_{K'}=\emptyset$ (distinct components of the same open set)
and $p_K\ne p_{K'}$. Write $E_K:=\mathbb R^m\setminus\bar D_K$ for the unbounded component of $\mathbb R^m\setminus K$. Since $K'$ is connected and disjoint from
$K$, either $K'\subset D_K$ or $K'\subset E_K$, and symmetrically for $K$ with respect to $K'$.
- If $K'\subset D_K$: the set $\mathbb R^m\setminus D_K=E_K\cup K$ is connected, unbounded and disjoint from $K'$, so it lies in $E_{K'}$; hence
  $\bar D_{K'}\subset D_K$, a compact subset at positive distance from $K$. The inner collar of $K$ contains points arbitrarily close to $K$, hence
  points of $E_{K'}$; since $V_K$ is connected and avoids $K'$, $V_K\subset E_{K'}$, whereas $V_{K'}\subset D_{K'}$. So $V_K\ne V_{K'}$.
- If $K\subset D_{K'}$: the same with $K,K'$ exchanged.
- Otherwise $K'\subset E_K$ and $K\subset E_{K'}$. Then $\bar D_K$ is connected, avoids $K'$ and contains $K\subset E_{K'}$, so $\bar D_K\subset E_{K'}$, i.e.
  $D_K\cap D_{K'}=\emptyset$; as $V_K\subset D_K$ and $V_{K'}\subset D_{K'}$, $V_K\ne V_{K'}$.

Hence the number of components $K\subset B^\circ$ is at most $\#\mathrm{Crit}(g;B^\circ)$.

*(4) The boundary term.* For $m=2$, $\partial B$ is a circle on which $0$ is a regular value of $g|_{\partial B}$, so $Z(g)\cap\partial B$ is finite and
$b_0=\#(Z(g)\cap\partial B)$. For $m\ge3$, $\partial B\cong\mathbb S^{m-1}$ and $Z(g)\cap\partial B$ is a closed hypersurface of $\partial B$; if it is
non-empty pick $o\in\partial B\setminus Z(g)$ and apply step (3) on $\partial B\setminus\{o\}\cong\mathbb R^{m-1}$ (stereographic projection, $m-1\ge2$;
every component is compact and lies in a large ball) to $g|_{\partial B}$: $b_0(Z(g)\cap\partial B)\le\#\mathrm{Crit}(g|_{\partial B})$. $\square$
[proved — elementary]

**Lemma 5.2 (jump lemma for smooth families with antipodal parity).** Let $M=\mathbb S^m$ ($m\ge2$) with any smooth metric invariant under
$x\mapsto-x$, $\varepsilon\in\{\pm1\}$, and $\varphi_0,k\in C^\infty(M)$ with $\varphi_0(-x)=\varepsilon\varphi_0(x)$, $k(-x)=\varepsilon k(x)$.
Suppose the singular zero set $C_0:=\{x:\varphi_0(x)=0,\nabla\varphi_0(x)=0\}$ is finite, $C_0=\{\pm p_1,\dots,\pm p_q\}$, and for each $i$:
$\operatorname{Hess}\varphi_0(p_i)$ is non-degenerate and $k(p_i)\ne0$. Then there is $\kappa_0>0$ such that for $0<|\kappa|<\kappa_0$ the value $0$
is regular for $\varphi_\kappa:=\varphi_0+\kappa k$, $N(\varphi_\kappa)$ is constant on $(0,\kappa_0)$ and on $(-\kappa_0,0)$, and
$|N(\varphi_\kappa)-N(\varphi_{-\kappa})|\le2q$. Without the symmetry assumption (any closed $M$, $C_0=\{p_1,\dots,p_q\}$) the same holds with $2q$
replaced by $q$.

*Proof.* This is KV Lemma 3.5′(b), Steps 1–4, with $k_0=K(p_0,\cdot)$ replaced by $k$ and one pair of balls replaced by $q$ pairs. We check that
nothing else is used. *Step 1:* near $\pm p_i$, $|k|\ge\frac12|k(p_i)|>0$ and $Z(\varphi_\kappa)=\{g_i=-\kappa\}$ with $g_i:=\varphi_0/k$; $g_i$ is even
(same parity of $\varphi_0$ and $k$), $g_i(p_i)=0$, $\nabla g_i(p_i)=\nabla\varphi_0(p_i)/k(p_i)-\varphi_0(p_i)\nabla k(p_i)/k(p_i)^2=0$ and
$\operatorname{Hess}g_i(p_i)=\operatorname{Hess}\varphi_0(p_i)/k(p_i)$ is non-degenerate; the Morse lemma gives the model $Q$ in balls $E_i^\pm$, with
the same index at $\pm p_i$. Choose the $2q$ balls pairwise disjoint. *Step 2:* on $M':=M\setminus\bigcup\operatorname{int}E_i^\pm$, for $|\kappa|$ small,
$\nabla\varphi_\kappa\ne0$ on $Z(\varphi_\kappa)\cap M'$ (a limit point of violations would lie in $C_0\cap M'=\emptyset$; here $\varphi_\kappa\to\varphi_0$ in
$C^1$); transversality to $\partial M'$ is the model fact (M1); Ehresmann with boundary (KV 3.5′.E) and the labelling of ports go through
unchanged, since they only use that $(x,\kappa)\mapsto\varphi_\kappa(x)$ is smooth with $0$ a regular value on $M'\times I$ and on $\partial M'\times I$.
In particular $0$ is a regular value of $\varphi_\kappa$ for $0<|\kappa|<\kappa_0$ (inside the balls, $-\kappa\ne0$ is a regular value of $g_i$
because $p_i$ is the only critical point of $g_i$ in $E^\pm_i$, after shrinking). *Step 3:* the gluing lemma (KV 3.5′.G) expresses
$N(\varphi_\kappa)$ as $b_0$ of a graph with fixed $W$-side and ball parts depending only on $\operatorname{sign}\kappa$. *Step 4:* switching the
$2q$ balls one at a time from $\kappa<0$ to $\kappa>0$ changes $b_0$ by at most $1$ each (cases (α)–(δ) of KV 3.5′, which concern one ball and the rest of
the graph arbitrary). Total $\le2q$. Constancy on $(0,\kappa_0)$: Step 2 shows the incidence data are the same for all $\kappa$ of one sign. Without
symmetry, use $q$ balls. $\square$ [proved — transplanted; the only changes are listed above]

**Lemma 5.3 (constancy).** If $u_s=\varphi+\mu_s$ with $(s,x)\mapsto u_s(x)$ smooth on $I'\times M$, $I'$ an open interval, and $u_s$ has no
singular zero for $s\in I'$, then $N(u_s)$ is constant on $I'$.

*Proof.* $\mathcal Z=\{(x,s):u_s(x)=0\}$ is a smooth hypersurface of $M\times I'$ (its $x$-gradient never vanishes), and $\pi(x,s)=s$ restricted to
$\mathcal Z$ is a proper submersion (properness: $M$ compact; submersion: $\nabla_xu_s\ne0$ on $\mathcal Z$ gives a tangent vector of $\mathcal Z$ with
$d\pi=1$). By Ehresmann's theorem it is a trivial fibration over the interval $I'$, so the fibres $Z(u_s)$ are diffeomorphic. $\square$ [proved — standard]

*Proof of Theorem 3.* *(a) Along the path.* The zeros of $Z$ in $I\times M$ occur at finitely many times $s_1<\dots<s_r$ in $I^\circ$. On each
component of $I\setminus\{s_1,\dots,s_r\}$, $\gamma_s$ has no singular zero, so $N(\gamma_s)$ is constant there (Lemma 5.3; the formula for $\gamma_s$
makes sense for all $s\in\mathbb R$, and the set of $s$ at which $\gamma_s$ has a singular zero is closed, $M$ being compact, and misses the endpoints
of $I$ by (G-i), so the two end intervals can be enlarged to open intervals without singular zeros). At $s=s_i$, the singular
zeros of $\gamma_{s_i}$ are the $x$ with $Z(s_i,x)=0$; by (G-ii) they are non-degenerate critical points at which the direction
$k_*:=\partial_s\gamma_s=(1-\chi)k$ does not vanish. The non-symmetric clause of Lemma 5.2 (any closed $M$; $C_0=\{x:Z(s_i,x)=0\}$, finite by
(G-ii)) applied to $\varphi_0=\gamma_{s_i}$, $k=k_*$ (note $\gamma_{s_i+\kappa}=\gamma_{s_i}+\kappa k_*$) gives
$|N(\gamma_{s_i+\kappa})-N(\gamma_{s_i-\kappa})|\le\#\{x:Z(s_i,x)=0\}$ for small $\kappa>0$. (Remark: in the symmetric case these singular zeros come
in pairs $\pm p$, since $\gamma_s$ and $k_*$ have parity $\varepsilon$.) Since $\gamma_t=h_t$ and $\gamma_{s_0}=g$,
summing gives $|N(h_t)-N(g)|\le\#Z^{-1}(0)$.

*(b) Bookkeeping on the caps.* Let $O:=M\setminus B$ (open). Every component of $Z(g)$ is either contained in $O$ or meets $B$, so
$N(g)=N(g;O)+\#\mathrm{meet}(g;B)$. Since $\chi=0$ on $M\setminus B^\circ\supset\bar O$, $g=h_{s_0}$ on $\bar O$, so $N(g;O)=N(h_{s_0};O)$ by locality.
Since $O\cap B^\circ=\emptyset$, superadditivity gives $N(h_{s_0})\ge N(h_{s_0};O)+N(h_{s_0};B^\circ)$. Hence
$$N(g)-N(h_{s_0})\le\#\mathrm{meet}(g;B)-N(h_{s_0};B^\circ).$$
*(c)* Combine (a), (b) and Lemma 5.1 applied to each ball of $B$ (the balls are disjoint, so $\#\mathrm{meet}(g;B)\le\sum_i\#\mathrm{meet}(g;B_i)$, and
$\#\mathrm{Crit}$, $\beta$ add up). $\square$ [proved — audit pending]

---

## 6. Genericity

Two self-contained net arguments (Bulinskaya's lemma and its degenerate-zero variant; cf. [AW09, Prop. 6.5, 6.11]).

**Lemma 6.1 (no zeros in excess codimension).** Let $U\subset\mathbb R^d$ be open, $K\subset U$ compact, and $W:U\to\mathbb R^{d'}$, $d'>d$, a random field with
$C^1$ paths such that each $W(v)$ has a density bounded by $D_0$ on $\{|w|\le1\}$, uniformly in $v\in U$. Then a.s. $W$ has no zero in $K$.

*Proof.* Fix an open $U''$ with $K\subset U''$, $\bar U''\subset U$ compact, and $r_0:=\operatorname{dist}(K,\mathbb R^d\setminus U'')>0$. Let
$E_A:=\{\sup_{\bar U''}|DW|\le A\}$. If $E_A$ holds and $W(v_0)=0$ with $v_0\in K$, then $|W(v)|\le A|v-v_0|$ on $B(v_0,r_0)$, so for
$0<\epsilon\le\min(1,Ar_0)$: $\operatorname{Leb}\{v\in U'':|W(v)|\le\epsilon\}\ge\omega_d(\epsilon/A)^d$. But
$\mathbb E\operatorname{Leb}\{v\in U'':|W(v)|\le\epsilon\}=\int_{U''}P(|W(v)|\le\epsilon)\,dv\le\operatorname{Leb}(U'')D_0\omega_{d'}\epsilon^{d'}$, so by Markov's
inequality $P(E_A\cap\{\exists\text{ zero in }K\})\le\operatorname{Leb}(U'')D_0\omega_{d'}A^d\epsilon^{d'-d}/\omega_d\to0$ as $\epsilon\to0$. Finally
$P(E_A^c)\to0$ as $A\to\infty$. $\square$ [proved — standard]

**Lemma 6.2 (no degenerate zeros).** Same setting with $d'=d$ and $C^2$ paths. Then a.s. there is no $v\in K$ with $W(v)=0$ and $\det DW(v)=0$.

*Proof.* Let $E_A:=\{\sup_{\bar U''}(|DW|+|D^2W|)\le A\}$. Suppose $E_A$ holds, $v_0\in K$, $W(v_0)=0$ and $DW(v_0)e=0$ for a unit vector $e$. For
$v=v_0+\sigma e+w$ with $w\perp e$, $|\sigma|\le\sqrt{\epsilon/A}$, $|w|\le\epsilon/A$ (and $\epsilon$ small, so that $v\in B(v_0,r_0)$), Taylor's formula gives
$|W(v)|\le|DW(v_0)w|+\frac A2|\sigma e+w|^2\le\epsilon+\epsilon\le2\epsilon$. This set of $v$ has volume $\ge c_d\sqrt{\epsilon/A}(\epsilon/A)^{d-1}$, while
$\mathbb E\operatorname{Leb}\{v\in U'':|W(v)|\le2\epsilon\}\le\operatorname{Leb}(U'')D_0\omega_d(2\epsilon)^d$. Markov: the probability is
$\le C(A,d,D_0,U'')\epsilon^{1/2}\to0$; then $A\to\infty$. $\square$ [proved — standard]

**Corollary 6.3 (genericity in the Kostlan setting).** Let $\phi,c,a$ be as in Theorem 2, fix $t$ and $\xi\ne t$, let $\chi$ be any smooth even function,
$B=\bar C^\pm(c,r)$ for some $r>0$, and $\gamma_s=\phi+a(t\chi+s(1-\chi))K_c$, $h_s=\phi+asK_c$. Almost surely: (a) $0$ is a regular value of $h_\xi$,
$h_t$, $\gamma_\xi$ and $\gamma_\xi|_{\partial B}$; (b) the zeros of $Z(s,x)=(\gamma_s(x),\nabla\gamma_s(x))$ in $I\times\mathbb S^m$ are finitely many, none
with $s\in\partial I$, and each has $\det D_{(s,x)}Z\ne0$, i.e. $a(1-\chi(x))K_c(x)\ne0$ and $\operatorname{Hess}\gamma_s(x)$ non-degenerate; (c) all
critical points of $\gamma_\xi$ and of $\gamma_\xi|_{\partial B}$ are non-degenerate. Hence (G-i), (G-ii) of Theorem 3 hold a.s.

*Proof.* Work in finitely many charts. Each of the fields $(u,\nabla u)$ for $u\in\{h_\xi,h_t,\gamma_\xi\}$ is Gaussian with covariance (in orthonormal
frames) $\ge\frac34I_{m+1}$ by (3.1) — a deterministic shift does not change covariances — hence, in chart coordinates (where the gradient is
multiplied by an invertible matrix that is bounded with bounded inverse on compacts), has a bounded density; $d'=m+1>m=d$, so Lemma 6.1 gives (a)
for $h_\xi,h_t,\gamma_\xi$. For $\gamma_\xi|_{\partial B}$ use the field $(\gamma_\xi,\nabla_{\partial B}\gamma_\xi)$ on the $(m-1)$-manifold $\partial B$:
covariance $\ge\frac34I_m$, $d'=m>m-1$. (b) The field $Z$ on $I^\circ\times\mathbb S^m$ ($d=d'=m+1$) has covariance $\ge\frac34I_{m+1}$, independent of $s$;
Lemma 6.2 (on compact subsets exhausting $I^\circ\times$ chart domains) excludes degenerate zeros, and at a zero
$D_{(s,x)}Z=\begin{pmatrix}\partial_s\gamma_s&0\\ \ast&\operatorname{Hess}\gamma_s\end{pmatrix}$ (in an orthonormal frame; the connection term multiplies
$\nabla\gamma_s=0$), with $\partial_s\gamma_s=a(1-\chi)K_c$. Zeros with $s\in\partial I$ are excluded by (a) (for $s=t$: $\gamma_t=h_t$; for $s=\xi$:
$\gamma_\xi$). Non-degenerate zeros are isolated, the zero set is compact and avoids $\partial I\times\mathbb S^m$, so it is finite. (c) Lemma 6.2
for $\nabla\gamma_\xi$ (covariance $\ge\frac34I_m$) and for $\nabla_{\partial B}\gamma_\xi$ on $\partial B$. $\square$ [proved — standard]

---

## 7. Kac–Rice estimates

**Kac–Rice formula** [AW09, Thm 6.2], used in the following form. *Let $U\subset\mathbb R^d$ be open and $W:U\to\mathbb R^d$ a Gaussian field (mean
not necessarily $0$) with $C^1$ paths such that $\operatorname{Cov}W(v)$ is non-degenerate for every $v$ and
$P(\exists v\in U:W(v)=0,\det DW(v)=0)=0$. Then for every Borel $A\subset U$,
$\mathbb E\#\{v\in A:W(v)=0\}=\int_A\mathbb E\big[|\det DW(v)|\ \big|\ W(v)=0\big]\,p_{W(v)}(0)\,dv$* (conditional expectations in the Gaussian
regression sense). The last hypothesis is supplied by Lemma 6.2 (applied on compact exhaustions; both sides are monotone in $A$).

*Two Gaussian facts.* (R) If $(X,Y)$ is centred Gaussian, $X\in\mathbb R$, $Y\in\mathbb R^k$, $\operatorname{Cov}Y=\Sigma\ge\lambda I$, then
$\mathbb E[X\mid Y=y]=\operatorname{Cov}(X,Y)\Sigma^{-1}y$ and $|\mathbb E[X\mid Y=y]|=|\mathbb E[X\langle\Sigma^{-1}y,Y\rangle]|\le\sqrt{\operatorname{Var}X}\,|\Sigma^{-1/2}y|\le\sqrt{\operatorname{Var}X/\lambda}\,|y|$;
the conditional variance of $X$ is $\le\operatorname{Var}X$. (D) A Gaussian vector in $\mathbb R^k$ with covariance $\Sigma$, $\lambda I\le\Sigma\le\lambda^{-1}I$, has density
$\le(2\pi\lambda)^{-k/2}e^{-\lambda|z-\mathbb EZ|^2/2}$ at $z$.

**Lemma 7.1 (determinants).** Let $D$ be a real symmetric $m\times m$ matrix and $H$ a random symmetric matrix with centred jointly Gaussian entries of
variance $\le\Lambda$. Then $\mathbb E|\det(D+H)|\le C(m,\Lambda)\prod_{l=1}^m(1+|\lambda_l(D)|)\le C(m,\Lambda)(1+\lVert D\rVert)^m$.

*Proof.* Write $D=Q\,\mathrm{diag}(d_1,\dots,d_m)Q^T$ with $Q$ orthogonal; $\det(D+H)=\det(\mathrm{diag}(d)+H')$ with $H'=Q^THQ$, whose entries are centred
Gaussian with variance $\le m^2\Lambda$. Expanding the determinant multilinearly in the rows $d_ie_i+H'_i$,
$\det(\mathrm{diag}(d)+H')=\sum_{S\subset\{1..m\}}\prod_{i\in S}d_i\,\det H'_{S^cS^c}$ (Laplace expansion along the rows $e_i$, $i\in S$). By Hölder,
$\mathbb E|\det H'_{S^cS^c}|\le(m-|S|)!\,\max_{i,j}(\mathbb E|H'_{ij}|^m)\le C(m,\Lambda)$. Hence $\mathbb E|\det(D+H)|\le C\sum_S\prod_{i\in S}|d_i|=C\prod_i(1+|d_i|)$. $\square$
[proved — elementary]

**Lemma 7.2 (far-field crossing count).** Let $(M,g)$ be a closed Riemannian $m$-manifold and $\varphi$ a centred Gaussian field on $M$ with $C^3$ paths,
$\operatorname{Cov}(\varphi(x),\nabla\varphi(x))\ge\lambda I_{m+1}$ and $\operatorname{Var}\operatorname{Hess}\varphi(x)_{ab}\le\Lambda$ (orthonormal frames). Let
$k,\chi\in C^\infty(M)$, $s_0,t\in\mathbb R$, $I=[s_0\wedge t,s_0\vee t]$, $\mu_s:=(t\chi+s(1-\chi))k$ and $\gamma_s:=\varphi+\mu_s$. Then
$$\mathbb E\#\{(s,x)\in I^\circ\times M:\gamma_s(x)=0,\ \nabla\gamma_s(x)=0\}\le C(m,\lambda,\Lambda)\int_I\!\!\int_M|(1-\chi)k|\,\big(1+\lVert\operatorname{Hess}\mu_s\rVert+|\mu_s|+|\nabla\mu_s|\big)^m\,dV\,ds.$$

*Proof.* Partition $M$ into finitely many Borel sets $M_\alpha$, each inside the image of a chart $\Phi_\alpha:U_\alpha\to M$, and apply the Kac–Rice formula to
$W(s,v):=(G(s,v),\partial_vG(s,v))$, $G(s,v):=\gamma_s(\Phi_\alpha(v))$, on $I^\circ\times U_\alpha$ ($d=m+1$). $W$ is Gaussian with $C^2$ paths and
$\operatorname{Cov}W(s,v)=\mathrm{diag}(1,D\Phi_\alpha^T)\operatorname{Cov}(\varphi,\nabla\varphi)\,\mathrm{diag}(1,D\Phi_\alpha)$ (orthonormal frames on the right), which is non-degenerate;
the zeros of $W$ are those of $Z=(\gamma_s,\nabla\gamma_s)$; Lemma 6.2 applies. At a zero, $\partial_vG=0$, so
$\det DW=\partial_sG\cdot\det\partial_v^2G$, with $\partial_sG=((1-\chi)k)\circ\Phi_\alpha$ (deterministic) and $\partial_v^2G=D\Phi_\alpha^T\operatorname{Hess}\gamma_s\,D\Phi_\alpha$
(the chart's second derivatives multiply $\nabla\gamma_s=0$). Also $p_{W(s,v)}(0)=p_{(\gamma_s,\nabla\gamma_s)(x)}(0)/|\det D\Phi_\alpha|$, and
$|\det D\Phi_\alpha|\,dv=dV(x)$ ($x=\Phi_\alpha(v)$). So the Kac–Rice integrand is
$|(1-\chi)k|(x)\,\mathbb E[|\det\operatorname{Hess}\gamma_s(x)|\mid(\gamma_s,\nabla\gamma_s)(x)=0]\,p_{(\gamma_s,\nabla\gamma_s)(x)}(0)\,dV(x)\,ds$, the intrinsic form.
By (D), $p\le(2\pi\lambda)^{-(m+1)/2}$. The event is $\{(\varphi,\nabla\varphi)(x)=-y\}$ with $y=(\mu_s,\nabla\mu_s)(x)$; given it, $\operatorname{Hess}\gamma_s(x)$
is Gaussian with mean $\operatorname{Hess}\mu_s(x)-\mathcal R y$, where by (R) each entry of $\mathcal Ry$ is at most $\sqrt{\Lambda/\lambda}|y|$, and with
centred part of entry variances $\le\Lambda$. Lemma 7.1 (crude form) bounds the conditional expectation by
$C(m,\Lambda)(1+\lVert\operatorname{Hess}\mu_s\rVert+m\sqrt{\Lambda/\lambda}|y|)^m$. $\square$ [proved — audit pending]

**Lemma 7.3 (near-field critical points).** Let $U=B(0,r)\subset\mathbb R^m$, $F$ a centred Gaussian field with $C^3$ paths on a neighbourhood of $\bar U$
with $\lambda I\le\operatorname{Cov}\nabla F(u)\le\lambda^{-1}I$ and $\operatorname{Var}\partial_{ab}F(u)\le\Lambda$ on $U$, and $\mu\in C^3(\bar U)$ deterministic. Then
$$\mathbb E\#\mathrm{Crit}(F+\mu;U)\le C(m,\lambda,\Lambda)\int_U\prod_{l=1}^m\big(1+|\lambda_l(\nabla^2\mu(u))|+|\nabla\mu(u)|\big)\,e^{-\lambda|\nabla\mu(u)|^2/2}\,du .$$

*Proof.* Kac–Rice for $W=\nabla(F+\mu)$ (Gaussian, $C^2$ paths, non-degenerate; Lemma 6.2 on compact exhaustions):
$\mathbb E\#=\int_U\mathbb E[|\det\nabla^2(F+\mu)(u)|\mid\nabla F(u)=-\nabla\mu(u)]\,p_{\nabla F(u)}(-\nabla\mu(u))\,du$. By (D),
$p_{\nabla F(u)}(-\nabla\mu)\le(2\pi\lambda)^{-m/2}e^{-\lambda|\nabla\mu|^2/2}$. By (R), conditionally $\nabla^2(F+\mu)=\nabla^2\mu-\mathcal R\nabla\mu+\tilde H$ with
$\mathcal R\nabla\mu$ symmetric, $\lVert\mathcal R\nabla\mu\rVert\le m\sqrt{\Lambda/\lambda}|\nabla\mu|$, and $\tilde H$ centred Gaussian symmetric with entry variances
$\le\Lambda$. By Lemma 7.1 and Weyl's inequality $|\lambda_l(A+E)-\lambda_l(A)|\le\lVert E\rVert$ (eigenvalues in decreasing order),
$\mathbb E|\det|\le C\prod_l(1+|\lambda_l(\nabla^2\mu)|+m\sqrt{\Lambda/\lambda}|\nabla\mu|)$. $\square$ [proved — audit pending]

**Lemma 7.4 (a Gaussian-shaped bump is radially steep).** Let $\lambda\in(0,1]$, $R\ge2$, $n\ge R^2$, and $T\ge1$ with
$T\ge e^{R^2/2-1}R^{-(m+2)}$. Let $b(u):=T\varrho_n(u)$. Then
$$I(T,R):=\int_{B(0,R)}\prod_{l=1}^m\big(1+|\lambda_l(\nabla^2b)|+|\nabla b|\big)e^{-\lambda|\nabla b|^2/2}\,du\le C(m,\lambda)\,(1+R^{m-1}).$$

*Proof.* With $q:=1+|u|^2/n\in[1,2]$ on $B(0,R)$, direct differentiation gives
$$\nabla\varrho_n=-\frac{\varrho_n}{q}\,u,\qquad\nabla^2\varrho_n=\frac{\varrho_n}{q}\Big[\frac{1+2/n}{q}\,uu^T-I\Big],$$
so $|\nabla b|\in[\frac12b|u|,\,b|u|]$, the tangential eigenvalues ($m-1$ of them) are $-b/q$, of modulus $\le b$, and the radial one has modulus
$\le b(1+2|u|^2)$. Also $e^{-|u|^2/2}\le\varrho_n(u)\le1$ (as $\log(1+x)\le x$). Hence the integrand is at most
$$\big(1+b+2b|u|^2+b|u|\big)\big(1+b+b|u|\big)^{m-1}e^{-\lambda b^2|u|^2/8}.$$
*$|u|\le1$:* here $Te^{-1/2}\le b\le T$, so the integral over $B(0,1)$ is at most $(1+4T)^m\int_{\mathbb R^m}e^{-\lambda T^2e^{-1}|u|^2/8}du\le(1+4T)^m(8\pi e/(\lambda T^2))^{m/2}\le C(m,\lambda)$.
*$1\le|u|\le R$:* put $Y:=b|u|\ge b$. The integrand is $\le(1+3Y|u|+Y)(1+2Y)^{m-1}e^{-\lambda Y^2/8}\le C(m,\lambda)(1+Y|u|)e^{-\lambda Y^2/16}$. As $b$ is radial,
in polar coordinates ($\rho=|u|$, $Y(\rho)=T\rho\varrho_n(\rho)$) it suffices to bound $P_1:=\int_1^R\rho^{m-1}e^{-\lambda Y^2/16}d\rho$ and
$P_2:=\int_1^R\rho^mYe^{-\lambda Y^2/16}d\rho$.
- $P_2$: for $2\le\rho\le R$, $Y'(\rho)=T\varrho_n(1-\rho^2/q)\le T\varrho_n(1-\rho^2/2)\le-T\varrho_n\rho^2/4=-Y\rho/4$. So $Y$ decreases on $[2,R]$ and
  $\rho^mY\,d\rho\le4\rho^{m-1}|dY|$; thus $\int_2^R\rho^mYe^{-\lambda Y^2/16}d\rho\le4R^{m-1}\int_0^\infty e^{-\lambda Y^2/16}dY=4R^{m-1}\sqrt{4\pi/\lambda}$, and
  $\int_1^2\le2^m\sup_YYe^{-\lambda Y^2/16}$. So $P_2\le C(m,\lambda)(1+R^{m-1})$.
- $P_1$: $Y(\rho)\ge T\rho e^{-\rho^2/2}\ge Te^{-\rho^2/2}$. Let $Y_1:=\sqrt{16m\log(R+2)/\lambda}$ and $\rho_1:=\sqrt{2\log(T/Y_1)}$ if $T>Y_1e^{1/2}$,
  else $\rho_1:=1$. For $1\le\rho\le\rho_1$, $Y\ge Y_1$ and $e^{-\lambda Y^2/16}\le(R+2)^{-m}$, so that part of $P_1$ is $\le R^m(R+2)^{-m}\le1$. The rest is
  $\le R^{m-1}(R-\rho_1)_+\le R^{m-2}(R^2-\rho_1^2)_+$, and by the hypothesis on $T$,
  $R^2-\rho_1^2\le R^2-2\log T+2\log Y_1+2\le 2(m+2)\log R+4+\log(16m\log(R+2)/\lambda)\le C(m,\lambda)\log(R+2)$.
  So $P_1\le1+C(m,\lambda)R^{m-2}\log(R+2)\le C(m,\lambda)(1+R^{m-1})$. $\square$ [proved — calculus]

(The point: inside the "front" $\{b\ge1\}$ the gradient of the bump is so large that critical points are suppressed by the factor
$e^{-\lambda|\nabla b|^2/2}$, except in a shell of width $O(\log R/R)$ around the front and in the inner ball $|u|\le1$, whose contributions are
$O(R^{m-2}\log R)$, $O(R^{m-1})$ and $O(1)$.)

**Lemma 7.5 (boundary terms).** Let $S_r=\partial B(0,r)\subset\mathbb R^m$, $r\ge1$, $F$ a centred Gaussian field with $C^3$ paths near $S_r$ with
$\operatorname{Cov}(F(u),\nabla F(u))\ge\lambda I_{m+1}$, $\operatorname{Cov}\nabla F(u)\le\lambda^{-1}I$, $\operatorname{Var}\partial_{ab}F(u)\le\Lambda$ on $S_r$, and $\mu$ deterministic,
$G=F+\mu$. Then, with $C=C(m,\lambda,\Lambda)$:
- $m\ge3$: $\mathbb E\#\mathrm{Crit}(G|_{S_r})\le C\int_{S_r}(1+\lVert\nabla^2\mu\rVert+|\nabla\mu|)^{m-1}d\sigma$;
- $m=2$: $\mathbb E\#(Z(G)\cap S_r)\le C\int_{S_r}(1+|\nabla\mu|+|\mu|)\,d\sigma$.

*Proof.* $m\ge3$: Kac–Rice on the $(m-1)$-manifold $S_r$ through finitely many charts, exactly as in Lemma 7.2, gives the intrinsic integrand
$\mathbb E[|\det\operatorname{Hess}_{S_r}G|\mid\nabla_{S_r}G=0]\,p_{\nabla_{S_r}G(u)}(0)$ (non-degeneracy and Lemma 6.2: $\operatorname{Cov}\nabla_{S_r}F\ge\lambda I_{m-1}$).
Here $\nabla_{S_r}G=P_u\nabla G$ ($P_u$ the projection onto $u^\perp$) and $\operatorname{Hess}_{S_r}G=P_u\nabla^2G\,P_u-r^{-1}\partial_\nu G\,I_{u^\perp}$
($\nu=u/r$; the second fundamental form of $S_r$ is $r^{-1}$ times the metric). The density is $\le(2\pi\lambda)^{-(m-1)/2}$; conditionally on
$P_u\nabla F=-P_u\nabla\mu$, the Gaussian matrix $P_u\nabla^2FP_u-r^{-1}\partial_\nu F\,I$ has entries of variance $\le2\Lambda+2\lambda^{-1}$ and conditional means
bounded by $\sqrt{(2\Lambda+2\lambda^{-1})/\lambda}\,|\nabla\mu|$ (fact (R)); Lemma 7.1 (crude) gives the bound. $m=2$: parametrise $S_r$ by arclength $\tau$;
Kac–Rice for the zeros of the $C^1$ Gaussian process $\tau\mapsto G(\tau)$ ($\operatorname{Var}F\ge\lambda$; Lemma 6.1 with $d=1<d'=2$ excludes zeros
with $G=\partial_\tau G=0$): the integrand is $\mathbb E[|\partial_\tau G|\mid G=0]\,p_{G}(0)\le(2\pi\lambda)^{-1/2}\big(|\partial_\tau\mu|+\lambda^{-1}|\mu|+\lambda^{-1/2}\big)$
by (R) ($\operatorname{Var}\partial_\tau F\le\lambda^{-1}$). $\square$ [proved — audit pending]

---

## 8. The chart, the bump, and the local mean count

**Lemma 8.1 (chart covariance; uniform non-degeneracy).** Let $\phi$ be as in Theorem 2 and $F:=\phi\circ\psi_c$. Then
$$\mathbb E F(u)F(v)=r_n(u,v):=k_n(u,v)-a^2\varrho_n(u)\varrho_n(v),\qquad k_n(u,v):=\varrho_n(u)\varrho_n(v)\Big(1+\frac{u\cdot v}n\Big)^n ,$$
and for every $R\ge1$, $r_n\to r_\infty(u,v):=e^{-|u-v|^2/2}-a^2e^{-(|u|^2+|v|^2)/2}$ in $C^6(\bar B(0,R)\times\bar B(0,R))$. Consequently there is
$n_2(R)=n_2(R,m)$ such that for $n\ge n_2(R)$ and $|u|\le R$:
$$\operatorname{Cov}(F(u),\nabla F(u))\ge\tfrac12I_{m+1},\qquad\operatorname{Cov}\nabla F(u)\le2I_m,\qquad\operatorname{Var}\partial_{ab}F(u)\le4 .$$

*Proof.* $F(u)=\langle\phi,K_{\psi_c(u)}\rangle$, so $\mathbb EF(u)F(v)=\langle K_{\psi_c(u)},K_{\psi_c(v)}\rangle-a^2\langle K_{\psi_c(u)},K_c\rangle\langle K_c,K_{\psi_c(v)}\rangle
=(\psi_c(u)\cdot\psi_c(v))^n-a^2(c\cdot\psi_c(u))^n(c\cdot\psi_c(v))^n$, and $(c+Ou/\sqrt n)\cdot(c+Ov/\sqrt n)=1+u\cdot v/n$, $|c+Ou/\sqrt n|^{-n}=\varrho_n(u)$.
*Convergence:* for $|u|,|v|\le R$ and $n\ge8R^2$, $\log k_n=\ell_n(u\cdot v)-\frac12\ell_n(|u|^2)-\frac12\ell_n(|v|^2)$ with $\ell_n(z):=n\log(1+z/n)$,
holomorphic on $|z|<n$; on $|z|\le2R^2\le n/4$, $|\ell_n(z)-z|\le n\sum_{j\ge2}(2R^2/n)^j\le8R^4/n$, so by Cauchy's estimates
$\ell_n(z)-z\to0$ in $C^6(\{|z|\le R^2\})$. Composing with the polynomial maps $(u,v)\mapsto u\cdot v,|u|^2,|v|^2$ and exponentiating, $k_n\to e^{-|u-v|^2/2}$
and $\varrho_n=e^{-\ell_n(|u|^2)/2}\to e^{-|u|^2/2}$ in $C^6$. *Limits:* for the limit field $F_\infty$ (covariance $r_\infty$),
$\operatorname{Cov}(F_\infty(u),\nabla F_\infty(u))=I_{m+1}-a^2e^{-|u|^2}ww^T$ with $w=(1,-u)$, whose eigenvalues are $\ge1-a^2(1+|u|^2)e^{-|u|^2}\ge1-a^2=\frac34$;
$\operatorname{Cov}\nabla F_\infty\le I$; $\operatorname{Var}\partial_{ab}F_\infty(u)\le\partial_{u_a}\partial_{u_b}\partial_{v_a}\partial_{v_b}e^{-|u-v|^2/2}|_{u=v}=\mathbb E[\zeta_a^2\zeta_b^2]\le3$
($\zeta\sim N(0,I_m)$, the spectral measure). These quantities are derivatives of order $\le2$ in each variable of $r_n$ at $u=v$; for $n\ge n_2(R)$ they are
within $\frac14$ of their limits. $\square$ [proved — elementary]

**Lemma 8.2 (bump and cutoff derivatives).** Fix $R'\ge2$ and let $n\ge(R'+2)^4$.
- (a) *Chart.* $K_c\circ\psi_c=\varrho_n$, with the formulas of Lemma 7.4, valid for $|u|^2\le n$; moreover
  $e^{-|u|^2/2}\le\varrho_n(u)\le e^{-|u|^2/2+|u|^4/(4n)}\le2e^{-|u|^2/2}$ for $|u|\le R'+2$.
- (b) *Global* (metric $g_n$, $y:=\sqrt n\,\delta(x,c)$). If $\delta(x,c)\le\pi/3$: $|K_c(x)|\le e^{-y^2/2}$, $|\nabla K_c(x)|\le2ye^{-y^2/2}$,
  $\lVert\operatorname{Hess}K_c(x)\rVert\le(1+4y^2)e^{-y^2/2}$. If $\delta(x,c)\ge\pi/3$: $|K_c|\le2^{-n}$, $|\nabla K_c|\le2\sqrt n\,2^{-n}$,
  $\lVert\operatorname{Hess}K_c\rVert\le4n2^{-n}$.
- (c) *Cutoff.* $\chi(x):=\chi_0(\sqrt n\tan\delta(x,c)-R')$ (and $\chi:=0$ where $\delta=\pi/2$) is smooth and even, $\chi=1$ on $\bar C^\pm(c,R')$, $\chi=0$
  off $C^\pm(c,R'+1)$, $\chi\circ\psi_{\pm c}(u)=\chi_0(|u|-R')$, and $|\nabla\chi|+\lVert\operatorname{Hess}\chi\rVert\le C$ (with $C$ depending on $\chi_0$ only).
- (d) On $\operatorname{supp}(1-\chi)\cap\{\delta(x,c)\le\pi/3\}$ we have $y\ge R'-1/R'$, hence $e^{-y^2/2}\le e\cdot e^{-R'^2/2}$.

*Proof.* (a) Lemma 7.4's formulas; $x-x^2/2\le\log(1+x)\le x$. (b) Along a unit-speed $g_n$-geodesic from $c$ (or from $-c$), with $\theta$ the round
angle, KV §2 gives $\partial_\rho K=-\sqrt n\sin\theta\cos^{n-1}\theta$, $\partial_\rho^2K=(n-1)\sin^2\theta\cos^{n-2}\theta-\cos^n\theta$, and the tangential
Hessian eigenvalue is $\partial_\rho K\cot\theta/\sqrt n=-\cos^n\theta$. Use $|\cos\theta|=\cos\delta$, $\sin\delta\le\delta$, $\cos\delta\le e^{-\delta^2/2}$ and
$\cos\delta\ge\frac12$ (resp. $\le\frac12$). (c) Smoothness: $\chi=0$ on the neighbourhood $\{\sqrt n\tan\delta>R'+1\}$ of the equator $\{c\cdot x=0\}$, and
$x\mapsto\sqrt n\tan\delta(x,c)$ is smooth off the equator and off $\{\pm c\}$, while $\chi\equiv1$ near $\pm c$. Derivative bounds: the derivatives of
$\chi$ are supported in $\psi_{\pm c}(\{R'\le|u|\le R'+1\})$. On $|u|\le\sqrt n/2$ the gnomonic metric is $\psi_c^*g_n=q^{-1}(I-uu^T/(nq))$,
$q=1+|u|^2/n$ (pull back of the round metric $(1+|w|^2)^{-1}(|dw|^2-(w\cdot dw)^2/(1+|w|^2))$ with $w=u/\sqrt n$), whose eigenvalues lie in
$[q^{-2},1]\subset[\frac{16}{25},1]$ and whose first derivatives are $O(|u|/n)$. Hence intrinsic gradients and Hessians are bounded by $\frac54$, resp.
$\frac{25}{16}$, times the Euclidean ones plus $O(|u|/n)$ times the Euclidean gradient, and $\chi_0(|u|-R')$ has Euclidean derivatives bounded by
$\lVert\chi_0'\rVert_\infty+\lVert\chi_0''\rVert_\infty+\lVert\chi_0'\rVert_\infty/R'$. (d) $\sqrt n\tan\delta\ge R'$ gives $\delta\ge\arctan(R'/\sqrt n)\ge R'/\sqrt n-R'^3/(3n^{3/2})$, so
$y\ge R'-R'^3/(3n)\ge R'-1/R'$ and $y^2\ge R'^2-2$. $\square$ [proved — calculus]

**Lemma 8.3 (local mean count).** For every $\eta>0$ there is $R_0(\eta)$, and for every $R\ge R_0(\eta)$ there is $n_1(R,\eta)$, such that for
$n\ge n_1(R,\eta)$ and every $c\in\mathbb S^m$: $\mathbb EN(f_n;C(c,R))\ge(\nu-\eta)\,\omega_mR^m$.

*Proof.* By chart invariance (KLT Lemma 8.4), $N(f_n;C(c,R))=N(f_n\circ\psi_c;B(0,R))$, and $f_n\circ\psi_c$ has the law of $h_n$ (KLT Lemma 11.1(a)), so
$\mathbb EN(f_n;C(c,R))=\mathbb EN(h_n;B(0,R))$, independent of $c$. On the coupling of KLT Lemma 11.1(b), $h_n\to F_{BF}$ in $C^2(\bar B(0,R))$ a.s.;
a.s. $F_{BF}$ has no singular zero (Lemma 6.1, or KLT Lemma 10.2), so $|F_{BF}|+|\nabla F_{BF}|>0$ on $\bar B(0,R)$ and by lower semicontinuity
(KLT 9.2(c)) $\liminf_nN(h_n;B(0,R))\ge N(F_{BF};B(0,R))$ a.s. By Fatou, $\liminf_n\mathbb EN(h_n;B(0,R))\ge\mathbb EN(F_{BF};B(0,R))$. By [NS16, Thm 1],
$\mathbb EN(F_{BF};B(0,R))\ge(\nu-\eta/2)\omega_mR^m$ for $R\ge R_0(\eta)$. Choose $n_1$ accordingly. $\square$ [proved — audit pending; the KLT
inputs (Lemmas 8.4, 11.1 and §9.2) are VALID in KLT's hostile audit A, and KLT's main theorem is VERIFIED (coordinator verdict 2026-12-21 02:38 PT,
after a blind reconstruction)]

---

## 9. Proof of Theorem 2 (and Proposition 4)

*Proof of Proposition 4.* For fixed $\xi\ne t$ assume (G-i), (G-ii) a.s. (they hold under the hypotheses of Prop. 4 by Lemmas 6.1–6.2, exactly as in
Corollary 6.3, with $\frac34$ replaced by $\lambda$). Theorem 3 holds pathwise; take conditional expectations given $\xi$ and bound the three positive
terms by Lemma 7.2 (path count), Lemma 7.3 in each chart ball (critical points in $B^\circ$; the number of critical points of $g$ in $\Phi_i(B(0,r_i))$
equals that of $g\circ\Phi_i$ in $B(0,r_i)$) and Lemma 7.5 (boundary). Finally $\mathbb E N(h_t)=\Psi(t)$ and $\mathbb EN(h_\xi)=\mathbb E\Psi(\xi)$
by Fubini. $\square$ [proved — audit pending]

*Proof of Theorem 2.* All constants $C$ below depend only on $m$ (and $\chi_0$). Let $\phi$, $c$, $a=\frac12$ be as in Theorem 2.

*Parameters.* The function $R\mapsto R^{m+2}e^{-R^2/2}$ decreases on $[\sqrt{m+2},\infty)$ to $0$. For $t_1\ge2$ so large that
$a(t_1+1)(m+2)^{(m+2)/2}e^{-(m+2)/2}\ge1$, let $R'=R'(t_1)\ge\sqrt{m+2}$ be the unique solution of $a(t_1+1)R'^{m+2}e^{-R'^2/2}=1$. Since
$R'^{m+2}\ge1$, $R'^2\ge2\log(a(t_1+1))$, so $R'(t_1)\to\infty$ as $t_1\to\infty$. For $t\in[t_1,t_1+1]$, $T:=at$ satisfies
$$T\,R'^{m+2}e^{-R'^2/2}\le1,\qquad T\ge\tfrac{t_1}{t_1+1}R'^{-(m+2)}e^{R'^2/2}\ge e^{R'^2/2-1}R'^{-(m+2)},\qquad T\ge1 .\tag{9.1}$$
Let $\chi$ be the cutoff of Lemma 8.2(c), $B:=\bar C^\pm(c,R'+1)=\psi_c(\bar B(0,R'+1))\sqcup\psi_{-c}(\bar B(0,R'+1))$, and assume
$n\ge n_3(R'):=\max\{n_2(R'+2),(R'+2)^4\}$. Apply Theorem 3 (symmetric case, $\iota(x)=-x$, $\varepsilon=(-1)^n$) with $\varphi=\phi$, $k=aK_c$, $s_0=\xi$;
then $h_\xi=\phi+a\xi K_c\overset d=f_n$, $h_t=\phi+atK_c$, and (G-i), (G-ii) hold a.s. by Corollary 6.3. Taking expectations,
$$\Psi(t)-\mathbb EN(f_n)\le\underbrace{\mathbb E\#Z^{-1}(0)}_{(\mathrm I)}+\underbrace{\mathbb E\#\mathrm{Crit}(\gamma_\xi;B^\circ)}_{(\mathrm{II})}+\underbrace{\mathbb E\beta(\gamma_\xi;\partial B)}_{(\mathrm{III})}-\underbrace{\mathbb EN(h_\xi;B^\circ)}_{(\mathrm{IV})}.$$

*(I) Far field.* Lemma 7.2 with $\lambda=\frac34$, $\Lambda=3$ (by (3.1)), $k=aK_c$, conditionally on $\xi$:
$(\mathrm I)\le C\,\mathbb E_\xi\int_I\int|(1-\chi)aK_c|(1+\lVert\operatorname{Hess}\mu_s\rVert+|\mu_s|+|\nabla\mu_s|)^m\,dV\,ds$ with $\mu_s=a(t\chi+s(1-\chi))K_c$ and $|s|\le t+|\xi|$.
On $\operatorname{supp}(1-\chi)\cap\{\delta\le\pi/3\}$: by Lemma 8.2(b)–(d), $\lVert\operatorname{Hess}\mu_s\rVert+|\mu_s|+|\nabla\mu_s|\le Ca(2t+|\xi|)(1+y^2)e^{-y^2/2}$
(the terms with derivatives of $\chi$ are bounded by $Ca|t-s|(1+y)e^{-y^2/2}$), and since $(1+y^2)e^{-y^2/2}$ decreases for $y\ge1$ and $y\ge R'-1/R'$,
$at(1+y^2)e^{-y^2/2}\le eat(1+R'^2)e^{-R'^2/2}\le2eR'^{-m}\le C$ by (9.1). So the bracket is $\le C(1+|\xi|)$. Also, with $dV\le y^{m-1}dy\,d\omega$ in
geodesic polar coordinates around $c$ and around $-c$, $\int_{\operatorname{supp}(1-\chi)\cap\{\delta\le\pi/3\}}a|K_c|\,dV\le2a|\mathbb S^{m-1}|\int_{R'-1/R'}^\infty y^{m-1}e^{-y^2/2}dy\le CaR'^{m-2}e^{-R'^2/2}$.
Hence this part is $\le C\,\mathbb E_\xi[|t-\xi|(1+|\xi|)^m]\cdot aR'^{m-2}e^{-R'^2/2}$. By (9.1),
$aR'^{m-2}e^{-R'^2/2}=R'^{-4}\cdot aR'^{m+2}e^{-R'^2/2}\le R'^{-4}/t$, and $\mathbb E[|t-\xi|(1+|\xi|)^m]\le Ct$ (as $t\ge1$); so this part is $\le CR'^{-4}$.
On $\{\delta\ge\pi/3\}$ (where $\chi=0$, because $\operatorname{supp}\chi\subset\{\sqrt n\tan\delta<R'+1\}\subset\{\delta<\pi/3\}$ for $n\ge(R'+1)^2$): the integrand is
$\le a2^{-n}(1+C(2t+|\xi|)n2^{-n})^m$ and the volume is $|\mathbb S^m|n^{m/2}$, a contribution $\le C(t_1)n^{m/2}2^{-n}\le R'^{-4}$ for $n\ge n_4(t_1)$.
So $(\mathrm I)\le C$.

*(II) Critical points in the caps.* By the antipodal symmetry ($\gamma_\xi(-x)=\pm\gamma_\xi(x)$), $(\mathrm{II})=2\,\mathbb E\#\mathrm{Crit}(G;B(0,R'+1))$ with
$G:=\gamma_\xi\circ\psi_c=F+\tilde\mu$, $F=\phi\circ\psi_c$, $\tilde\mu(u)=a\big(t\chi_0(|u|-R')+\xi(1-\chi_0(|u|-R'))\big)\varrho_n(u)$. Lemma 8.1 gives the
hypotheses of Lemma 7.3 with $\lambda=\frac12$, $\Lambda=4$ on $B(0,R'+2)$. On $B(0,R')$, $\tilde\mu=T\varrho_n$ and Lemma 7.4 (with (9.1)) bounds the
integral by $C(1+R'^{m-1})$. On the annulus $R'\le|u|\le R'+1$: $|\tilde\mu|+|\nabla\tilde\mu|+\lVert\nabla^2\tilde\mu\rVert\le Ca(t+|\xi|)(R'+1)^2\cdot2e^{-R'^2/2}\le C(1+|\xi|)$
by Lemma 8.2(a) and (9.1), so the integrand is $\le C(1+|\xi|)^m$ and the annulus has volume $\le CR'^{m-1}$. Hence $(\mathrm{II})\le C(1+R'^{m-1})$.

*(III) Boundary.* By symmetry and Lemma 7.5 on $S_{R'+1}$ (hypotheses from Lemma 8.1), where $\tilde\mu=a\xi\varrho_n$ and
$|\tilde\mu|+|\nabla\tilde\mu|+\lVert\nabla^2\tilde\mu\rVert\le C|\xi|$: $(\mathrm{III})\le C\,\mathbb E(1+|\xi|)^{m-1}R'^{m-1}\le CR'^{m-1}$.

*(IV) Gain.* $B^\circ=C(c,R'+1)\sqcup C(-c,R'+1)$. By superadditivity, the symmetry $f_n(-x)=\pm f_n(x)$ (components in $C(-c,\cdot)$ are the antipodal
images of those in $C(c,\cdot)$), and Lemma 8.3 with $\eta=\nu/2$: $(\mathrm{IV})\ge2\,\mathbb EN(f_n;C(c,R'+1))\ge\nu\,\omega_m(R'+1)^m$, provided
$R'+1\ge R_0(\nu/2)$ and $n\ge n_1(R'+1,\nu/2)$.

*Conclusion.* With $C_1=C_1(m)$ collecting the constants in (I)–(III),
$$\Psi(t)-\mathbb EN(f_n)\le C_1(1+R'^{m-1})-\nu\,\omega_mR'^m\le-1\qquad\text{once }R'\ge R_*(m):=\max\Big\{R_0(\nu/2),\ \frac{2C_1+1}{\nu\,\omega_m},\ 2\Big\}.$$
Choose $t_1=t_1(m)$ with $R'(t_1)\ge R_*(m)$, and $n_0(m):=\max\{n_3(R'),n_4(t_1),n_1(R'+1,\nu/2)\}$. Nothing depends on $c$. $\square$
[proved — audit pending]

---

## 10. Consistency checks, and what transfers

**10.1 $m=1$ (sanity check) [conditional on the two 1-D replacements below — sketch, not claimed].** For $m=1$, $N$ is the number of zeros
of $f_n$ on $\mathbb S^1$ and $J\asymp\sqrt n$ in Lemma 3.1. In Theorem 3 replace Lemma 5.1 by Rolle's theorem (a function with $0$ as a regular
value has at most $\#\mathrm{Crit}(g;B^\circ)+1$ zeros in a closed arc $B$), and Lemma 5.2 by its one-dimensional version (at a non-degenerate
singular zero a pair of zeros is created or annihilated, at $p$ and at $-p$: $|\Delta N|\le4$ per antipodal pair, i.e. $\le2$ per zero of $Z$, so
$\#Z^{-1}(0)$ enters Theorem 3 with a factor $2$). Lemma 7.4 with $m=1$ gives a near-field cost $O(1)$, while the local mean count in an arc of
chart length $2R'$ is $\approx2R'/\pi$ (Kac–Rice: the BF zero density is $1/\pi$). So $\Psi(t)\le\mathbb EN-1$ on $[t_1,t_1+1]$ and
$\operatorname{Var}N(f_n)\ge c\sqrt n$, matching the known order $\operatorname{Var}\asymp\sqrt n$ [Dal15]. Consistent.

**10.2 Bargmann–Fock on $\mathbb R^m$ (consistency) [sketch only — conditional on a box version of Lemma 5.2].** For $F=F_{BF}$ and
$N_R:=N(F;\Lambda_R)$, $\Lambda_R=(-R/2,R/2)^m$: take centres $c_j\in D_m\mathbb Z^m\cap\Lambda_{R-2R''}$ ($\asymp R^m$ of them), shift directions
$k(\cdot-c_j)$ with $k(u)=e^{-|u|^2/2}$ (the RKHS kernel), Gram rows $\sum_{k\ne j}e^{-|c_j-c_k|^2/2}\le1$; Lemmas 3.2, 4.1, 4.2 are unchanged. In Theorem 3
the count $N(\cdot;\Lambda_R)$ changes along the path also when the zero set becomes tangent to a face of $\partial\Lambda_R$ or passes through an
edge/corner; these events have Kac–Rice densities on $\partial\Lambda_R$ weighted by $|k(x-c_j)|\le e^{-R''^2/2}$, hence are negligible for
$R''$ large. The rest of §§7–9 is the same (with $\varphi_n$ replaced by $e^{-|u|^2/2}$ exactly and no antipodal pair). This would give
$\operatorname{Var}N_R\ge cR^m$, which is known [BMM24, Thm 1.3] (BF is $q*W$ with Gaussian $q$, $\int q>0$). Consistent; not claimed.

**10.3 The mechanism fails for random spherical harmonics and random plane waves [proved: the rank obstruction; heuristic: the rest].**
Let $H_\ell$ be the degree-$\ell$
spherical harmonics on $\mathbb S^m$, $d_\ell=\dim H_\ell\asymp\ell^{m-1}$, with normalised kernels $\hat K_c$.
- *Step (i) fails (rank obstruction).* If $f\overset d=g+a\sum_{j=1}^J\xi_j\hat K_{c_j}$ with $g$ independent Gaussian, then $a^2T\le I$ with
  $T=\sum_j|\hat K_{c_j}\rangle\langle\hat K_{c_j}|$; but $\operatorname{tr}T=J$ and $\operatorname{rank}T\le d_\ell$, so $\lVert T\rVert\ge J/d_\ell$ and
  $a^2\le d_\ell/J$. With $J\asymp\ell^m$ (one centre per wavelength cell, as volume order requires) $a\lesssim\ell^{-1/2}\to0$. (For Kostlan,
  $\dim\mathcal H_n\asymp n^m\gg J\asymp n^{m/2}$, and Gershgorin works because $|K(c,c')|$ decays like a Gaussian on the scale $n^{-1/2}$.) Even with
  fewer centres Gershgorin fails: $|\hat K(c,c')|\asymp(\ell\theta)^{-(m-1)/2}$ (on average), so Gram row sums over a $D/\ell$-separated set diverge.
- *Step (iii) fails.* The local limit kernel ($J_0$-type, $|k(u)|\asymp|u|^{-(m-1)/2}$) is not integrable, so the far-field term of Proposition 4,
  $\asymp T\int|k|$, is infinite in the limit; and the bump is not radially monotone ($\nabla k$ vanishes on spheres), so Lemma 7.4 fails.
Both failures are consistent with the fact that only $\operatorname{Var}\ge n^\sigma$ is known there [NS20].

**10.4 What a constructor for white-noise fields $q*W$ on $\mathbb R^d$ can take from here** (BMM25's question whether $\sigma^2>0$ in general).
[conjectural — not proved here.] Theorem 3 (deterministic) and Lemmas 6.1–6.2, 7.1–7.3, 7.5 hold verbatim on $\mathbb R^d$ (locally); what must be
added is the box version of the jump bookkeeping (boundary events, as in 10.2). The shift direction may be any unit vector $h$ of the RKHS
$\{q*w:w\in L^2\}$, $\lVert q*w\rVert=\lVert w\rVert_{L^2}$, translated to the centres, as long as the Gram rows $\sum_k|\langle w(\cdot-c_j),w(\cdot-c_k)\rangle|$ are
summable (step (i)). Step (iii) then needs, for the bump $Th$: (a) *steepness* — the near-field integral of Lemma 7.3 over a ball $B_R$ is
$o(R^d)$ (true for radially decreasing Gaussian-type $h$ by Lemma 7.4; it fails if $h$ has critical points inside $\{T|h|\ge1\}$, since each such
critical sphere contributes $\asymp(T|\nabla^2h|)^{d-1}$); (b) *far field* — $T\int_{|x|>R}|h|(1+\dots)^d=o(R^d)$ where $R$ is the radius of
$\{T|h|\ge1\}$: true for stretched-exponential profiles $e^{-|x|^\alpha}$ ($\alpha>0$), *false for pure power decay* $|x|^{-\beta}$ (then
$T\int_{|x|>R}|x|^{-\beta}dx\asymp TR^{d-\beta}\asymp R^d$, the same order as the gain); (c) the local mean count, which on $\mathbb R^d$ is
[NS16, Thm 1]. Note that no condition $\int q>0$ is needed: the shift is the kernel bump, not a level shift (contrast [BMM24, HLR24]). So the
first-moment scheme of this file plausibly gives $\sigma^2>0$ at the nodal level for $q*W$ with fast-decaying, Gaussian-like RKHS bumps, and
it does *not* reach power-law decay; there one needs a second-moment or stabilisation control of the far field, as in [BMM24].

---

## 11. Numerics [numerical — evidence only; no step of the proof depends on it]

`code_A/bigbump_s2.py` and `code_A/capcount_s2.py` (at most 2 cores, `nice -n 10`). On $\mathbb S^2$ with $c=(1,0,0)$, write $f_n=bg+f_n(c)K_c$ with $bg$ independent of $f_n(c)$
($bg$ is $f_n$ conditioned on $f_n(c)=0$), and $\Phi(y):=\mathbb E[N(f_n)\mid f_n(c)=y]=\mathbb EN(bg+yK_c)$. Note
$\Psi(t)=\mathbb E\,\Phi(at+\sqrt{1-a^2}\,\zeta)$, $\zeta\sim N(0,1)$, so Theorem 2 says that $\Phi(y)$ falls well below $\mathbb EN$ for large $y$.
Each sample draws one $bg$ and counts $N(bg+yK_c)$ for all $y$ and $N(f_n)$ itself; the paired differences have small variance. Counting is on a
latitude–longitude grid of spacing $1/\text{res}$ in the metric of $\mathbb S^2(\sqrt n)$ ($N=\#$domains$-1$). Outputs: `code_A/bigbump_output.txt`,
`code_A/bigbump_output2.txt`. "Bulk" is the naive estimate $-2\pi r^2\cdot\mathbb EN/\mathrm{area}$ for two dead caps of radius $r=\sqrt{2\log y}$.

| $n$ | $M$ | $y$ | $\Phi(y)-\mathbb EN$ (s.e.) | bulk |
|---|---|---|---|---|
| 196 | 1000 | $4$ | $-0.28\ (0.07)$ | $-0.31$ |
| 196 | 1000 | $1024$ | $-0.68\ (0.10)$ | $-1.57$ |
| 400 | 600 | $10^4$ | $-0.68\ (0.14)$ | $-2.07$ |
| 400 | 600 | $10^8$ | $-1.71\ (0.17)$ | $-4.13$ |
| 400 | 600 | $10^{16}$ | $-4.26\ (0.22)$ | $-8.27$ |
| 900 | 300 | $10^{8}$ | $-2.50\ (0.23)$ | $-4.08$ |
| 900 | 300 | $10^{16}$ | $-5.07\ (0.33)$ | $-8.16$ |
| 900 | 300 | $10^{32}$ | $-10.05\ (0.42)$ | $-16.31$ |

Observations. (1) $\Phi(y)-\mathbb EN$ is negative for every $y\ge2$ tested (point estimates) and decreases without apparent bound, roughly
linearly in $\log y$ (i.e. in the dead area). Its dependence on $n$ at fixed $y$ is moderate: $n=400$ shows smaller losses than $n=900$ at
$y\ge10^4$ (by $2$–$3$ standard errors; not reproduced in audit A), while $n=900$ and $n=1600$ agree at $r=12$ ($-9.75\pm0.48$ and $-9.23\pm0.61$, second table below) — consistent
with a local limit as $n\to\infty$, which is the regime of Theorem 2. (2) $\Phi(0)-\mathbb EN$
is $0.09\pm0.03$ ($n=100$) and $0.00\pm0.05$ ($n=196$): conditioning on a zero at $c$ changes the count by $O(1)$ at most. (3) For cap radii $r\le12$
the loss is only $0.3$–$0.6$ of the naive bulk count. The reason is visible in a direct measurement of the two sides of the accounting inequality
(`code_A/capcount_s2.py`, output `code_A/capcount_output.txt`). On the same samples it records the gain term
$N_{\rm in}(r):=N(f_n;C^\pm(c,r))$ (components of the *unperturbed* zero set inside the two caps, counted through the bijection between domains
with closure in the caps and their outer boundary components) and the loss $-D(r)=N(f_n)-N(bg+e^{r^2/2}K_c)$:

| $r$ ($n=900$, $M=240$) | $\mathbb EN_{\rm in}(r)$ (s.e.) | $\mathbb E[-D(r)]$ (s.e.) | bulk $2\pi r^2\,\mathbb EN/\mathrm{area}$ | $\mathbb E[N_{\rm in}+D]$ (s.e.) |
|---|---|---|---|---|
| $3$ | $0.41\ (0.06)$ | $0.33\ (0.17)$ | $0.98$ | $0.08\ (0.17)$ |
| $4.5$ | $1.12\ (0.09)$ | $0.88\ (0.23)$ | $2.21$ | $0.24\ (0.21)$ |
| $6$ | $2.37\ (0.13)$ | $1.76\ (0.28)$ | $3.92$ | $0.61\ (0.25)$ |
| $8.5$ | $5.66\ (0.20)$ | $3.89\ (0.38)$ | $7.87$ | $1.77\ (0.31)$ |
| $12$ | $12.03\ (0.30)$ | $9.75\ (0.48)$ | $15.69$ | $2.28\ (0.36)$ |

So (a) the gain term itself is far below the bulk count at these radii but increases towards it ($\mathbb EN_{\rm in}/$bulk $=0.42,0.51,0.60,0.72,0.77$):
this is the slow convergence in [NS16, Thm 1] when the caps are only a few component diameters wide (the mean area per component is
$1/0.0174\approx57$); and (b) the loss is the gain minus a non-negative excess of order $r$ ($\mathbb E[N_{\rm in}+D]/r\approx0.03$–$0.21$), which is the
shape of the accounting inequality (loss $\ge$ gain $-\,O(R'^{m-1})$). The loss/bulk ratio also increases in this run ($0.34\to0.62$); the
apparent plateau in the first table is within its error bars. Larger caps, $n=1600$ ($M=160$, res $3.5$; `code_A/capcount_output2.txt`),
$r=4,8,12,16$: $\mathbb EN_{\rm in}/$bulk $=0.36,0.64,0.76,0.80$; loss/bulk $=0.06,0.42,0.58,0.64$; excess $\mathbb E[N_{\rm in}+D]=0.54,1.58,2.79,4.60$
(s.e. $\le0.47$), i.e. excess$/r^2=0.034,0.025,0.019,0.018$, decreasing. (No constants are extracted, by the owner directive.)

---

## 12. Literature and novelty

**Searches (2026-12-21, 02:47–02:49 PST; arXiv identifiers re-checked 03:11 and 03:15 PST).** arXiv API (titles/abstracts, 25 most recent per
query): `all:Kostlan`, `Kostlan AND variance`, `"nodal components" AND variance`, `"random real algebraic" AND variance`,
`"connected components" AND variance AND "Gaussian field"`, `"Bargmann-Fock" AND variance`, `"nodal domains" AND variance AND "lower bound"`,
`"component count" AND variance`, `"excursion set" AND variance AND positivity`; two general web searches on lower bounds for the variance of
component and nodal-domain counts; full sources of [BMM24], [NS20], [McA26], [HLR24] read (in `/tmp` only). Together with the problem file's search of Dec. 6, 2026 and `targets/SEVENTH_PASS_CANDIDATES.md` §1. **No lower bound for
$\operatorname{Var}N(f_n)$ of any power order for Kostlan's ensemble (or for any compact-manifold ensemble with $m\ge3$) was found.** Recent
papers on Kostlan-type ensembles found are about other questions: nests and large components of random real algebraic curves
(Kişisel–Bayraktar, arXiv:2604.18350), cumulants of zeros and critical points — local functionals (Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226),
the giant component of spherical excursion sets (Muirhead–Wigman, arXiv:2406.09659), tail bounds for the Kostlan–Shub–Smale field
(Azaïs–Dalmao–De Castro, arXiv:2606.17665, 2611.09459), variance of the volume of random real algebraic submanifolds (Letendre, arXiv:1608.05658;
Letendre–Puchol, arXiv:1707.09771).

**Closest prior work and credit.**
- **[BMM24, Thm 1.3 and its proof]** prove $\sigma>0$ (variance of volume order) at every level for $q*W$ on $\mathbb R^d$ with $\int q>0$ and
  $\beta>9d$. Their positivity argument shares the core idea used here: *a large local perturbation removes, on average, a volume-proportional number of
  components, while costing only boundary-order changes*; they implement it by conditioning on the white-noise average on a large box (a level
  shift, hence $\int q>0$), using stabilisation, quantitative stability with third moments of critical points, and $\mu(\ell)\to0$ as $\ell\to\infty$.
  This file must be read as a manifold/RKHS adaptation of that idea. **Differences:** (a) the independent pieces come from a Gershgorin
  decomposition of the RKHS (no white-noise structure, no stationarity, works on the sphere with its antipodal non-decay); (b) the perturbation is
  a single kernel bump of height $\asymp t$ whose dead region has radius $\asymp\sqrt{2\log t}$, so no level-shift condition like $\int q>0$ is
  needed; (c) the comparison with $\mathbb EN$ at $O(1)$ precision is done by a deterministic accounting inequality plus first-moment Kac–Rice
  counts only (no third moments, no stabilisation, no martingale CLT machinery); (d) only a variance lower bound is proved, not a CLT.
- **[HLR24]** (Hirsch–Lachièze-Rey, arXiv:2411.11429) extend BMM24's positivity proof to Betti numbers, again assuming $\int q\ne0$.
- **[BMM22]** (arXiv:1908.10708) obtain volume-order (and larger) fluctuations at non-zero levels through the first chaos/level derivative; at the
  nodal level this term vanishes by the symmetry $f\mapsto-f$, which is why a non-perturbative argument is needed. Note that here
  $\Psi$ is even ($\Psi(-t)=\Psi(t)$), so $\operatorname{Var}\Psi(\xi)$ lives in even chaoses; the proof detects it through the *tail* of $\Psi$, not the
  second chaos (whose non-vanishing is the obstacle described in KV §10).
- **[NS20]** prove $\operatorname{Var}N\ge L^\sigma$ on $\mathbb S^2$ for regular isotropic ensembles with power decay of correlations, via small
  perturbations near nearly-singular configurations ("blinking" components); it does not apply to Kostlan as stated (no antipodal decay) and gives
  only a small power. The mechanism here is different (large perturbations, first moments) and gives the volume order.
- **[McA26]** obtains limit theorems for stationary Euclidean fields via quasi-association; positivity of the variance is quoted from
  BMM22/BMM24/HLR24. Its remark that the BMR20 covariance formula holds on manifolds anticipates manifold results; the present proof does not use
  that formula.
- **[NS16]** (local means, Theorem 1) and **KLT** (coupling with Bargmann–Fock) supply the gain term; **KV** (Lemma 3.5′) supplies the jump bound.
- The bound "components meeting a ball $\le$ critical points + boundary critical points" (Lemma 5.1) and Kac–Rice upper bounds for critical points
  are standard tools (e.g. in [NS16] and [BMM24]); the "inner adjacent nodal domain" injection is classical.

**Verdict.** NEW AS FAR AS WE CAN TELL: Theorem 1 (the lower bound $\operatorname{Var}N(f_n)\gtrsim n^{m/2}$ for Kostlan, $m\ge2$, with
ineffective constants $c_m,n_0(m)$) and the big-bump lemma (Theorem 2, with Theorem 3 + Proposition 4 as the general first-moment criterion). The
Gershgorin decomposition and the first-order Hoeffding projection (§§3–4) are an elementary reduction (splitting a Gaussian vector by a covariance
inequality; a classical projection bound), not a separate new result. The core heuristic (large local perturbations kill volume-many components)
is due to [BMM24] and is credited as such.

---

## 13. Steps an auditor should attack hardest

1. **Theorem 3(a): the path through the discriminant.** The family $\gamma_s=\phi+a(t\chi+s(1-\chi))K_c$ is not polynomial; check that Lemma 5.2
   (KV 3.5′(b) with $k_0$ replaced by $k=(1-\chi)aK_c$) really uses only smoothness, parity and $k(p)\ne0$ at the singular zeros; that several pairs
   at one time are handled (one ball at a time, Step 4); and the constancy between events (Lemma 5.3).
2. **Corollary 6.3(b): genericity of the path.** The degenerate set $\{(s,x):(1-\chi(x))K_c(x)=0\}$ contains $\{c\cdot x=0\}\times I$ and the caps;
   Lemma 6.2 must exclude zeros of $Z$ there. Check that the covariance of $Z(s,x)$ is $\ge\frac34I$ uniformly (it does not depend on $s$) and that
   the net argument applies in $(s,x)$ with $C^2$ paths.
3. **Lemma 7.2: the $(m+1)$-dimensional Kac–Rice formula.** The Jacobian at a zero is $(1-\chi)k\cdot\det\operatorname{Hess}\gamma_s$ — check the block
   structure, the chart-to-intrinsic conversion, and the hypotheses of [AW09, Thm 6.2] for non-centred Gaussian fields.
4. **Lemma 7.4 and (9.1): the near-field calculus.** In particular $P_1$, which needs the *lower* bound $T\ge e^{R'^2/2-1}R'^{-(m+2)}$, and the
   monotonicity $Y'\le-Y\rho/4$ for $2\le\rho\le R'$, which needs $|u|^2\le n$. This is the step where the "radially steep" Gaussian shape of the
   Kostlan kernel is used, and where the $m$-dependence of the critical-point density enters (product of eigenvalues, not $\lVert\nabla^2\mu\rVert^m$).
5. **Theorem 2 (I): the far field.** The bound $\lVert\operatorname{Hess}\mu_s\rVert\le C$ on $\operatorname{supp}(1-\chi)$ uses
   $at\,R'^2e^{-R'^2/2}\lesssim R'^{-m}$, i.e. the upper half of (9.1); check Lemma 8.2(b) (global Hessian of $K_c$, the $\delta\ge\pi/3$ region) and (c)
   (intrinsic derivatives of $\chi$ through the gnomonic metric).
6. **Lemma 5.1: counting by critical points.** Injectivity of $K\mapsto V_K$ (three cases), and the boundary term for $m\ge3$ via stereographic
   projection (requires $0$ to be a regular value of $g|_{\partial B}$, Corollary 6.3(a)).
7. **Lemma 8.1: uniformity in the chart up to radius $R'+2$**, as $n\to\infty$ with $R'$ fixed; the order of quantifiers is $m\to C_1\to R_*\to t_1\to R'\to n_0$.
8. **Lemma 8.3: the gain** relies on KLT Lemma 11.1 (coupling), 9.2(c) (lower semicontinuity) and 8.4 (chart invariance), all VALID in KLT's
   hostile audit A (KLT is VERIFIED); check that they are used here with their exact hypotheses ($C^2$ convergence on a closed ball, no singular
   zero of the limit on the closed ball).
9. **Use of Theorem 2 in Theorem 1:** $\mathbb E[N\mid\xi_j]=\Psi_j(\xi_j)$ requires $f^{(j)}\perp\xi_j$ (Lemma 3.2), and Theorem 2 must hold for the
   law of $f^{(j)}$ — which is exactly the hypothesis $\operatorname{Cov}\phi=I-a^2|K_c\rangle\langle K_c|$.

---

## 14. References

- [AW09] J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley, 2009 (Ch. 6: Thm 6.2 Rice formula; Prop. 6.5,
  6.11 non-degeneracy/Bulinskaya — re-proved in §6 to avoid dependence on numbering).
- [BMM22] D. Beliaev, M. McAuley, S. Muirhead, *Fluctuations of the number of excursion sets of planar Gaussian fields*, arXiv:1908.10708.
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  Ann. Probab. (2024); arXiv:2205.09085.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025); arXiv:2303.07823.
- [Dal15] F. Dalmao, *Asymptotic variance and CLT for the number of zeros of Kostlan Shub Smale random polynomials*, C. R. Math. Acad. Sci. Paris
  353 (2015); arXiv:1504.05355 (arXiv title: *CLT for the zeros of Kostlan Shub Smale random polynomials*).
- [GP74] V. Guillemin, A. Pollack, *Differential Topology*, Prentice-Hall, 1974 (Jordan–Brouwer separation, Ch. 2 §5).
- [Hat02] A. Hatcher, *Algebraic Topology*, Cambridge, 2002 (Alexander duality, Thm 3.44 — for "nodal domains $=N+1$").
- [HLR24] C. Hirsch, R. Lachièze-Rey, *Functional central limit theorem for topological functionals of Gaussian critical points*, arXiv:2411.11429.
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002.
- [NS16] F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of Gaussian random
  functions*, J. Math. Phys. Anal. Geom. 12 (2016); arXiv:1507.02017.
- [NS20] F. Nazarov, M. Sodin, *Fluctuations in the number of nodal domains*, J. Math. Phys. 61 (2020); arXiv:2006.07730.
- In-repo: **KV** `targets/kostlan-variance/constructor_A.md` (F1–F5, Lemma 3.5′ with 3.5′.E, 3.5′.G; VERIFIED — Lemma 3.5′ VALID in hostile
  audit A, blind reconstruction A, coordinator verdict 2026-12-21 00:20 PT; see `targets/kostlan-variance/AUDIT.md`);
  **KLT** `targets/kostlan-lower-tail/constructor_A.md` (Cor. 7.3, Lemma 8.4, §9.2, Lemma 11.1; VERIFIED — every lemma VALID in hostile audit A,
  blind reconstruction A K0–K4 VALID, coordinator verdict 2026-12-21 02:38 PT; see `targets/kostlan-lower-tail/AUDIT.md`); problem file
  `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex` (upper bound (1)).

---

## 15. Progress log (Pacific time, from `TZ=America/Los_Angeles date`)

- 02:34: start; read ROLES.md, the candidate note, the problem file, KV, KLT and its AUDIT.md.
- 02:46–02:49: sources of BMM24 (positivity proof), NS20, McA26, HLR24 (in `/tmp` only); arXiv and web searches.
- 02:56: numerics script; 02:58: first paired Monte Carlo ($n=100,196$).
- shortly after 02:58: first save (statements, ledger, §§0–5). 03:08: second save (§§6–9).
- 03:08–03:20: larger Monte Carlo ($n=400,900$, $y$ up to $10^{32}$); §§10–15 written; arXiv identifiers verified (03:15).
- 03:20–03:25: consistency pass (audit status of KV and KLT re-read from their AUDIT.md files; timestamps taken from the session record);
  gain-versus-loss numerics `capcount_s2.py` ($n=900$, $1600$), which explain the sub-bulk loss at small caps (§11, observation (3)).
- 03:25: status set to PROVED (constructor's claim, audit pending). 03:26: final save (self-check of the Lemma 5.2 transplant against KV's
  proof of Lemma 3.5′(b); §11 tables checked against the raw outputs).
