Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `bandlimited-upper-tail`, problem N095(b), claims P1–P5

Started 2026-12-21 12:33 PT. **Level 1**: only the hypotheses and the claimed conclusions of the brief `blind_statements_A.md` were given.
The proofs are my own; imported results are listed in §10 with their exact hypotheses.

## 0. Reading record

In order:
1. `targets/bandlimited-upper-tail/blind_statements_A.md` (the brief) and `targets/ROLES.md`.
2. Directory listings (names only) of the allowed folders `problems/N095-*`, `problems/N094-*`, `targets/kostlan-lower-tail`,
   `targets/kostlan-upper-tail`, `targets/trig-lower-tail`, `targets/trig-upper-tail`, `targets/bandlimited-lower-tail`,
   `targets/algebraic-upper-tail`, `targets/bandlimited-variance`, `targets/nodal-concentration-bf`; line counts of their files.
3. The sheet `problems/N095-*/problem.tex` in full; of `problems/N094-*/problem.tex` only the lines around item (7).
4. `targets/kostlan-upper-tail/constructor_A.md` (item (10)), `targets/trig-upper-tail/constructor_A.md` and
   `targets/trig-upper-tail/blind_reconstruction_A.md` (item (14)), in full.
5. `targets/bandlimited-lower-tail/constructor_A.md` and `AUDIT.md` (item (19)) in full, and lines 1–330 of its `blind_reconstruction_A.md`.
6. `targets/algebraic-upper-tail/blind_reconstruction_A.md` (item (22)) in full.
7. Literature: see §11 (own folder under /tmp only).
8. /tmp: one listing of the first 50 entry names (no file of another process was opened); afterwards only my own folder. The web search tool saved some result pages
   in its own output folder outside the repository; they were not opened.

No other file of `targets/bandlimited-upper-tail/` was opened, and that folder was never listed (only my own `code_blind_A/` was used). No file of `targets/highlevel-variance-order/`,
`targets/dini-threshold/`, `targets/bandlimited-variance-lebesgue/` or of any folder not named above, no `*_PASS_CANDIDATES.md`, no `STATE.md`,
no `PROGRESS.md` and no git history was opened. No git command was run.

## 1. Verdicts

| Claim | Verdict | Route |
|---|---|---|
| **P2** (𝕊², 0 ≤ α < 1; speeds T and T²) | **VALID**, complete proof | Theorem G (§§2–5) with (H1)–(H5) verified in §6 |
| **P3** (𝕊^m, m ≥ 3; speeds T and T^{m/(m−1)}) | **VALID**, complete proof | the same text, §6 is written for every m ≥ 2 |
| **P1** (𝕋^m, 0 < α < 1; speeds T and T^{s_m}) | **VALID**, complete proof | Theorem G with (H1)–(H5) verified in §7 |
| **P4** (two-sided, nodal domains) | **VALID** | P1–P3, the lower tail of item (19), the adjacency graph (§8); on 𝕋^m even N ≤ Ω ≤ N + 1 |
| **P5** (literature) | **VALID** as far as the searches reach | §11: quotation of [NS16, §1.6.3] checked; 32 arXiv queries and three web searches found nothing that contradicts it |

*Structure.* One general theorem (Theorem G, §2) gives both tail bounds from five hypotheses on the ensemble. The hypotheses are then checked for
the sphere (§6) and for the annulus on the torus (§7). The points the brief asks to be careful about are treated as follows.
- *Joint bounds for complex suprema, uniform in T, without decay of the covariance:* the harmonic extension of f_T to ℝ^{m+1} and its values at
  complex points obey a Plancherel–Pólya inequality on the whole spectral space (Lemma 6.2); by duality this bounds the variance of every
  linear combination that enters the Borell–TIS inequality (Lemma 4.1). No covariance is summed.
- *Independence at finite range:* not used. The bulk of the cells is controlled by Gaussian isoperimetry (§5), from the law of large numbers of item
  (19) and the same Plancherel–Pólya inequality.
- *Joint densities at separated points:* a smooth spectral minorant of the band has a kernel that decays faster than any power, uniformly up to the
  antipodal point, by finite propagation speed (Lemma 6.4); adding the independent rest only raises the covariance matrix (Lemma 6.5).
- *Components that meet cell boundaries:* counted deterministically. The cells are cut out by O(T/s) great subspheres, and f_T restricted to a great
  subsphere is a polynomial of degree ≤ T, so it has O(T^{m−1}) nodal components there (Lemma 6.1).
- *Parameter order:* fixed in §5.5; no constant of an earlier step depends on a later parameter.

---

## 2. Set-up and the general theorem

### 2.1 Notation
"Component" means connected component; $Z(u)=u^{-1}(0)$; for an open set $U$, $N(u;U)$ is the number of components of $Z(u)$ contained in $U$, and
$N(u)=N(u;\text{whole space})$. $|\cdot|$ is the Euclidean norm on $\mathbb R^k$ and $\mathbb C^k$, $|\cdot|_\infty$ the maximum norm. For a box
$K=\prod_{i\le k}[-a_i,a_i]$ and $t\ge0$, $K^{+t}=\prod[-a_i-t,a_i+t]$. For $y_0\in\mathbb R^k$, $P(y_0,\rho)=\{y\in\mathbb C^k:|y-y_0|_\infty\le\rho\}$. For
$I=\{i_1<\dots<i_k\}\subset\{1,\dots,m\}$, $O_I:\mathbb R^k\to\mathbb R^m$ (or $\mathbb C^k\to\mathbb C^m$) is the coordinate embedding $O_Iy=\sum_ry_re_{i_r}$. Constants never
depend on $T$; their dependence on other parameters is stated.

### 2.2 The hypotheses
Let $m\ge2$, $M$ a closed connected Riemannian $m$-manifold with geodesic distance $d$, $\mathcal T\subset[1,\infty)$ unbounded, and for $T\in\mathcal T$ let $V_T\ne0$ be a
finite-dimensional subspace of $C^\infty(M;\mathbb R)$ with the $L^2(M)$ inner product. $D_T=\dim V_T$, $f_T$ is the standard Gaussian vector of $V_T$
($f_T=\sum\xi_j\varphi_j$ for an orthonormal basis), $\gamma_T$ its law, $\sigma_T=(D_T/\operatorname{vol}M)^{1/2}$, and $\nu\ge0$ is a number.

*Cells.* There is $s_*\ge8$ such that for $s\ge s_*$ and $T\in\mathcal T$, $T\ge T_1(s)$, a finite set $\mathcal C=\mathcal C(T,s)$ of cells is given. A cell $C$ carries a cube
$K_C=[-a_C,a_C]^m$, $\frac s4\le a_C\le\frac s2$, and a $C^\infty$ embedding $\varphi_C$ of the open cube $O_C:=\operatorname{int}K_C^{+4}$ onto an open subset of $M$. Put
$C^\circ=\varphi_C(\operatorname{int}K_C)$, $x_C=\varphi_C(0)$ and, for $f\in V_T$, $f_C:=\sigma_T^{-1}f\circ\varphi_C:O_C\to\mathbb R$.

- **(H1)** The sets $C^\circ$ are pairwise disjoint; $c_1(T/s)^m\le|\mathcal C|\le c_2(T/s)^m$; and for every $f\in V_T\setminus\{0\}$ at most $c_3T^m/s$ components of $Z(f)$ are
  contained in none of the $C^\circ$. Here $c_1,c_2,c_3>0$ do not depend on $s$ or $T$.
- **(H2)** For every $\eta>0$: $\mathbb P\{N(f_T)\le(\nu+\eta)\operatorname{vol}(M)T^m\}\to1$ as $T\to\infty$, $T\in\mathcal T$.
- **(H3)** For $s\ge s_*$ and $\rho\ge1$ there are $A=A(s,\rho)\ge1$ and $T_3(s,\rho)$ such that for $T\ge T_3$, $C\in\mathcal C$, $y_0\in K_C$ and $f\in V_T$, there is a holomorphic function on a
  neighbourhood of $P(y_0,\rho)\subset\mathbb C^m$ that agrees with $f_C$ at the real points of $P(y_0,\rho)\cap O_C$ and is real at real points; write $f_C$ for it too, and
  $\Psi^\rho_{C,y_0}[f]:=\max_{P(y_0,\rho)}|f_C|$. Moreover $\mathbb E\,\Psi^\rho_{C,y_0}[f_T]^2\le A$, and for every finite family $(C_j,y_j)_{j\in S}$, $y_j\in K_{C_j}$, whose points
  $\varphi_{C_j}(y_j)$ are pairwise at distance $\ge1/T$,
  $$\sum_{j\in S}\Psi^\rho_{C_j,y_j}[f]^2\le A\,\|f\|^2_{L^2(M)}\qquad\text{for all }f\in V_T.\tag{2.1}$$
- **(H4)** For $s\ge s_*$ there are $\lambda_*>0$, $D_*\ge1$, $T_4$ (depending on $s$) such that for $T\ge T_4$ and every finite family $(C_j,y_j)_{j\in S}$, $y_j\in K_{C_j}^{+3}$, with points
  $\varphi_{C_j}(y_j)$ pairwise at distance $\ge D_*/T$, the covariance matrix of the Gaussian vector $\big(f_{C_j}(y_j),\nabla f_{C_j}(y_j)\big)_{j\in S}$ ($f=f_T$) has smallest eigenvalue
  $\ge\lambda_*$. Consequently every sub-vector (any choice of coordinates) of dimension $n$ has a density bounded by $(2\pi\lambda_*)^{-n/2}$.
- **(H5)** $d(\varphi_C(y),\varphi_C(y'))\le|y-y'|/T$ for $y,y'\in O_C$; the points $x_C$, $C\in\mathcal C$, are pairwise at distance $\ge1/T$; and for every $D\ge1$ every ball of radius $D/T$ in $M$
  contains at most $P_s(D)$ of the points $x_C$, with $P_s(D)$ independent of $T$.

(The last sentence of (H4): a sub-vector has a principal submatrix as covariance, whose smallest eigenvalue is at least that of the full matrix.)

### 2.3 The theorem
For $\delta\in(0,1]$ let $N^{\ge\delta}(f)$ be the number of components of $Z(f)$ of geodesic diameter $\ge\delta/T$.

> **Theorem G.** Assume (H1)–(H5). For every $\varepsilon>0$ and $\delta\in(0,1]$ there are $c,C>0$ such that for all $T\in\mathcal T$
> (a) $\mathbb P\{N(f_T)>(\nu\operatorname{vol}(M)+\varepsilon)T^m\}\le Ce^{-cT}$,
> (b) $\mathbb P\{N^{\ge\delta}(f_T)>(\nu\operatorname{vol}(M)+\varepsilon)T^m\}\le Ce^{-cT^{m/(m-1)}}$.

It is enough to find $T_0$ such that the bounds hold for $T\ge T_0$; for $T<T_0$ enlarge $C$ (probabilities are $\le1$). For $m=2$ the exponent in (b) is $2$, so
$m/(m-1)=s_m$ for every $m\ge2$ in the notation of the brief. In both parts the event is shown to lie in a measurable event of the stated probability, so no
measurability of the counts is needed for the bounds (see also Remark 5.4).

---

## 3. Deterministic lemmas

**Lemma 3.1 (tubes).** Let $\mathcal X$ be a $k$-manifold without boundary ($k\ge1$), $u\in C^2(\mathcal X)$, $v\in C(\mathcal X)$, $\mu>0$, $\varphi:O\to\mathcal X$ a $C^\infty$ embedding of an open set
$O\subset\mathbb R^k$ onto an open set, $K\subset O$ compact with $B:=\{y:\operatorname{dist}(y,K)\le1\}\subset O$, and $\tilde u=u\circ\varphi$. Suppose
$$\text{(i) no }y\in B\text{ satisfies }|\tilde u(y)|\le\mu\text{ and }|\nabla\tilde u(y)|\le\mu;\qquad\text{(ii) }|v-u|<\mu\text{ on }\varphi(B).$$
Let $\Gamma\subset\varphi(K)$ be a component of $Z(u)$ and $U_\Gamma$ the component of the open set $\{|u|<\mu\}\subset\mathcal X$ that contains $\Gamma$. Then $U_\Gamma\cap Z(u)=\Gamma$;
the closure of $U_\Gamma$ is a compact subset of $\varphi(B)$; $v\ne0$ on $\partial U_\Gamma$; and $U_\Gamma$ contains a component of $Z(v)$.

*Proof.* $\Gamma$ is closed in $\mathcal X$ and contained in $\varphi(K)$, so $\tilde\Gamma=\varphi^{-1}(\Gamma)\subset K$ is compact and connected. On $\{y\in B:|\tilde u(y)|\le\mu\}$ we have $|\nabla\tilde u|>\mu$, so the
vector field $X=\nabla\tilde u/|\nabla\tilde u|^2$ is $C^1$ near this set and $|X|<1/\mu$ on it. For $y\in\tilde\Gamma$ let $\gamma_y$ be the maximal solution of $\dot\gamma=X(\gamma)$, $\gamma(0)=y$, in
$\{\nabla\tilde u\ne0\}\subset O$. As $\frac d{d\tau}\tilde u(\gamma_y(\tau))=1$, $\tilde u(\gamma_y(\tau))=\tau$. *Claim: $\gamma_y$ is defined on $[-\mu,\mu]$ and $\operatorname{dist}(\gamma_y(\tau),K)<1$ there.* Let $\tau^*$ be the
supremum of the $\tau\in[0,\mu]$ such that $\gamma_y$ is defined on $[0,\tau]$ with values in $B$. On $[0,\tau^*)$ the curve stays in the compact set $F=\{y\in B:|\tilde u|\le\mu\}$, on which $X$ is
defined and bounded, so it is defined at $\tau^*$ too, $\gamma_y(\tau^*)\in F$, and $\operatorname{dist}(\gamma_y(\tau),K)\le\int_0^\tau|X(\gamma_y)|<\tau/\mu\le1$ for $0<\tau\le\tau^*$. If $\tau^*<\mu$, the curve could
be continued a little beyond $\tau^*$ inside $B$, a contradiction. So $\tau^*=\mu$; the same for negative $\tau$.

Let $E(y,\tau)=\gamma_y(\tau)$ on $\tilde\Gamma\times[-\mu,\mu]$. $E$ is continuous, and injective: $\tau=\tilde u(E(y,\tau))$, and then $y$ is recovered by flowing back. Since $\nabla\tilde u\ne0$ on $\tilde\Gamma$,
near each point of $\tilde\Gamma$ the set $Z(\tilde u)$ is a connected $C^2$ graph, which lies in $\tilde\Gamma$ (a connected subset of $Z(u)$ meeting the component $\Gamma$ lies in it). So $\tilde\Gamma$ is a
$(k-1)$-manifold and, by invariance of domain, $\mathbf T:=E(\tilde\Gamma\times(-\mu,\mu))$ is open in $\mathbb R^k$. It is connected, contained in $\{|\tilde u|<\mu\}\cap B$, and its closure is contained in the
compact set $E(\tilde\Gamma\times[-\mu,\mu])\subset B$; hence $\partial\mathbf T\subset E(\tilde\Gamma\times\{\pm\mu\})\subset\{|\tilde u|=\mu\}$. So $\varphi(\mathbf T)$ is connected, open, and relatively closed in $\{|u|<\mu\}$, i.e.
$\varphi(\mathbf T)=U_\Gamma$; and $U_\Gamma\cap Z(u)=\varphi(E(\tilde\Gamma\times\{0\}))=\Gamma$. At $\varphi(E(y,\mu))$ we have $u=\mu$, so $v>0$; at $\varphi(E(y,-\mu))$, $v<0$. Hence $v\ne0$ on $\partial U_\Gamma$, and $v$
vanishes at some $z\in U_\Gamma$ (on the curve $\tau\mapsto\varphi(E(y,\tau))$). The component of $Z(v)$ through $z$ is connected, meets $U_\Gamma$ and misses $\partial U_\Gamma$, so it lies in $U_\Gamma$. $\square$

**Lemma 3.2 (global comparison).** Let $u\in C^2(M)$, $v\in C(M)$, $\mu>0$, and let $\mathcal C'$ be a set of cells such that (i), (ii) of Lemma 3.1 hold for $\varphi=\varphi_C$, $K=K_C$, every
$C\in\mathcal C'$. Then $\sum_{C\in\mathcal C'}N(u;C^\circ)\le N(v)$.
*Proof.* Let $\Gamma$ range over all components of $Z(u)$ contained in some $C^\circ$, $C\in\mathcal C'$; since the $C^\circ$ are disjoint, their number is the left side. The sets $U_\Gamma$ are components of the
one set $\{|u|<\mu\}$, and $U_\Gamma\cap Z(u)=\Gamma$, so they are pairwise distinct, hence pairwise disjoint; each contains a component of $Z(v)$. $\square$

(The point is that the $U_\Gamma$ are defined globally, without reference to the cell: no overlap of neighbouring cells has to be paid for.)

**Lemma 3.3 (comparison with a polynomial).** Let $K=\prod_{i\le k}[-a_i,a_i]\subset\mathbb R^k$, $O\supset K^{+1}$ open, $u\in C^2(O)$, $\mu>0$, and let $P$ be a real polynomial on $\mathbb R^k$ of degree $\le D$,
$D\ge1$, with $\sup_{K^{+1}}|u-P|<\mu$. If no $y\in K^{+1}$ has $|u(y)|\le\mu$ and $|\nabla u(y)|\le\mu$, then $N(u;\operatorname{int}K)\le(2D)^k$.
*Proof.* Apply Lemma 3.1 with $\mathcal X=O$, $\varphi=\mathrm{id}$, $v=P|_O$ (the Euclidean 1-neighbourhood of $K$ lies in $K^{+1}$). For each component $\Gamma\subset\operatorname{int}K$ of $Z(u)$ there is $z_\Gamma\in U_\Gamma$ with
$P(z_\Gamma)=0$, and $P\ne0$ on $\partial U_\Gamma$, where $\overline{U_\Gamma}$ is compact in $O$; so the component of $Z(P)\subset\mathbb R^k$ through $z_\Gamma$ lies in $U_\Gamma$. The $U_\Gamma$ are disjoint, so
$N(u;\operatorname{int}K)\le b_0(Z(P))$. If there is a $\Gamma$ at all, then $\partial U_\Gamma\ne\varnothing$, so $P\not\equiv0$, and $Z(P)\ne\varnothing$. By Milnor's theorem (§10, I2)
$b_0(Z(P))\le D(2D-1)^{k-1}\le(2D)^k$. $\square$

**Lemma 3.4 (minimal faces).** Let $K=[-a,a]^m$, $O\supset K$ open, $Z\subset O$ relatively closed, and let $\mathcal K$ be the box complex on $K$ obtained by cutting $[-a,a]$ in each coordinate into $q$ equal
intervals. For a face $\sigma\in\mathcal K$ of dimension $k$ let $P_\sigma$ be the affine $k$-plane spanned by it, $\operatorname{relint}\sigma$ its interior in $P_\sigma$, and $n_\sigma$ the number of components of $Z\cap P_\sigma$ contained
in $\operatorname{relint}\sigma$. Suppose $Z$ contains no vertex of $\mathcal K$. Let $\mathcal G$ be a set of components of $Z$, each contained in $\operatorname{int}K$ and meeting the union of the faces of dimension $\le m-1$. Then
$\#\mathcal G\le\sum_{\sigma\in\mathcal K,\,1\le\dim\sigma\le m-1}n_\sigma$.
*Proof.* Every point of $K$ lies in the relative interior of exactly one face. For $\Gamma\in\mathcal G$ let $\sigma=\sigma_\Gamma$ be a face of smallest dimension with $\Gamma\cap\operatorname{relint}\sigma\ne\varnothing$; then $1\le\dim\sigma\le m-1$. If
$\Gamma$ met $\sigma\setminus\operatorname{relint}\sigma$, it would meet the relative interior of a face of smaller dimension; so $\Gamma\cap\sigma\subset\operatorname{relint}\sigma$. Let $\kappa$ be the component of $Z\cap\sigma$ through a point of
$\Gamma\cap\operatorname{relint}\sigma$. It is a connected subset of $Z$ meeting $\Gamma$, so $\kappa\subset\Gamma\cap\sigma\subset\operatorname{relint}\sigma$. The map $\Gamma\mapsto(\sigma_\Gamma,\kappa)$ is injective, because distinct $\Gamma$ are disjoint. It remains to
see that $\kappa$ is a component of $Z\cap P_\sigma$. $Z\cap\sigma$ is compact, so $\kappa$ is the intersection of the relatively clopen subsets of $Z\cap\sigma$ containing it (§10, I8); by compactness one of them, $A$,
satisfies $\kappa\subset A\subset\operatorname{relint}\sigma$. $A$ is compact, and it is open in $Z\cap\operatorname{relint}\sigma$, hence open in $Z\cap P_\sigma$. So the component of $Z\cap P_\sigma$ containing $\kappa$ is contained in $A\subset\sigma$, hence it is
a connected subset of $Z\cap\sigma$ containing $\kappa$, i.e. equal to $\kappa$. $\square$

**Lemma 3.5 (sums of variables with joint stretched-exponential tails).** Let $a\in(0,1]$, $C\ge1$, $c>0$, $p\in\mathbb N$, $\eta>0$. There is $M_0=M_0(C,c,a,\eta,p)$ such that the following holds for every integer
$M\ge M_0$. Let $(S_j)_{j\in J}$ be random variables with values in $\mathbb Z_{\ge0}\cup\{\infty\}$, $J=J_1\sqcup\dots\sqcup J_p$ finite, with
$$\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_{j\in B}Ce^{-ck_j^a}\qquad(B\subset J_l,\ l\le p,\ k_j\in\mathbb N).$$
Then $\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le p\exp\big(-\frac c8(\eta|J|/p)^a\big)$.
*Proof.* (This is the summation lemma of the verified files of items (10) and (14), [KU] Lemma H$_a$(i) and [TU-B] Lemma 3.5; I reprove it.) Let $Y_j=(S_j-M)_+$, $x=\eta|J|/p$, $\theta=\frac c4x^{a-1}$. If
$\sum_JY_j\ge px$, then $\sum_{J_l}\min(Y_j,x)\ge x$ for some $l$: some class has $\sum_{J_l}Y_j\ge x$, and either all its $Y_j$ are $<x$ or one of them is $\ge x$. For $Y\in\mathbb Z_{\ge0}\cup\{\infty\}$,
$e^{\theta\min(Y,x)}=1+\sum_{k\ge1}w_k\mathbf 1[Y\ge k]$ with $w_k=e^{\theta\min(k,x)}-e^{\theta\min(k-1,x)}\in[0,\theta e^{\theta\min(k,x)}]$ and $w_k=0$ for $k\ge x+1$. Since $a\le1$, $\theta\min(k,x)\le\frac c4\min(k,x)^a\le\frac c4k^a$. Expand
the product over $J_l$ and use the hypothesis with $k_j$ replaced by $M+k_j$:
$$\mathbb E\prod_{j\in J_l}e^{\theta\min(Y_j,x)}\le\Big(1+\sum_{k\ge1}\theta e^{\frac c4k^a}\,Ce^{-c(M+k)^a}\Big)^{|J_l|}\le e^{\theta\alpha_M|J|},\qquad\alpha_M:=Ce^{-\frac c2M^a}\sum_{k\ge1}e^{-\frac c4k^a},$$
because $(M+k)^a\ge\frac12(M^a+k^a)$. Choose $M_0$ with $\alpha_{M}\le\eta/(2p)$ for $M\ge M_0$. By Chebyshev, $\mathbb P\{\sum_{J_l}\min(Y_j,x)\ge x\}\le e^{-\theta x+\theta x/2}=e^{-\frac c8x^a}$. Sum over $l$. $\square$

---

## 4. Joint estimates for the ensemble

Throughout $s\ge s_*$ is fixed, $f=f_T$, and (H1)–(H5) are assumed.

**Lemma 4.1 (joint tails of complex suprema; no decay of the covariance is used).** Let $\rho\ge1$, $T\ge T_3(s,\rho)$, $A=A(s,\rho)$, and let $(C_j,y_j)_{j\in S}$ be a finite family with $y_j\in K_{C_j}$ and
$\varphi_{C_j}(y_j)$ pairwise at distance $\ge1/T$. Put $\Psi_j=\Psi^\rho_{C_j,y_j}[f_T]$. If $t_j\ge2A^{1/2}$ for all $j$, then $\mathbb P\{\Psi_j>t_j\ \forall j\in S\}\le\prod_{j\in S}\exp(-t_j^2/(8A))$.
*Proof.* Let $\mathbf t=(\sum t_j^2)^{1/2}$, $\beta_j=t_j/\mathbf t$ and $\Upsilon=\sum_j\beta_j\Psi_j$. $\Upsilon$ is the supremum of the centred Gaussian variables
$$X[f_T],\qquad X[f]:=\sum_{j\in S}\beta_j\operatorname{Re}\big(e^{i\vartheta_j}f_{C_j}(w_j)\big),\qquad\vartheta_j\in\mathbb R,\ w_j\in P(y_j,\rho),$$
and a countable dense set of parameters suffices. $X$ is a linear functional on $V_T$ and $f_T$ is standard Gaussian in $V_T$, so $\operatorname{Var}X[f_T]=\sup\{X[f]^2:\|f\|\le1\}$, and by Cauchy–Schwarz and (2.1)
$X[f]^2\le\sum_j\beta_j^2\sum_j\Psi^\rho_{C_j,y_j}[f]^2\le A$ for $\|f\|\le1$. Also $\mathbb E\Upsilon\le\sum\beta_jA^{1/2}\le\frac12\sum\beta_jt_j=\frac12\mathbf t$. On the event, $\Upsilon>\sum\beta_jt_j=\mathbf t$. The Borell–TIS inequality gives
probability $\le\exp(-(\mathbf t/2)^2/(2A))$. $\square$

**Lemma 4.2 (near-critical points in one cell).** There are $T_5=T_5(s)$ and a function $p_s$ on $(0,1]$ with $p_s(\mu)\to0$ as $\mu\to0$ such that for $T\ge T_5$, $C\in\mathcal C$, $\mu\in(0,1]$:
$\mathbb P\{\exists y\in K_C^{+1}:|f_C(y)|\le\mu,|\nabla f_C(y)|\le\mu\}\le p_s(\mu)$.
*Proof.* Let $\rho=s+3$, $\Psi=\Psi^\rho_{C,0}[f_T]$, $\Lambda=\mu^{-1/(2m)}\ge1$, $T\ge\max(T_3(s,\rho),T_4(s))$. For $y\in K_C^{+2}$, $P(y,1)\subset P(0,\rho)$, so by Cauchy's inequality $|\partial_p\partial_qf_C(y)|\le2\Psi$ and
$\|D^2f_C(y)\|_{\rm op}\le2m\Psi$. Let $\Psi\le\Lambda$ and let $y$ be a point as in the event. The point $y'$ of the grid $\vartheta\mathbb Z^m$, $\vartheta=\mu/(2m^{3/2}\Lambda)$, nearest to $y$ has
$|y-y'|\le\frac{\sqrt m}2\vartheta=\frac\mu{4m\Lambda}\le\frac14$, so $y'\in K_C^{+2}$, $|\nabla f_C(y')|\le\mu+2m\Lambda|y-y'|\le2\mu$ and $|f_C(y')|\le\mu+2\mu|y-y'|\le2\mu$. For a fixed $y'$ this has probability at most
$(4\mu)^{m+1}(2\pi\lambda_*)^{-(m+1)/2}$ by (H4), and there are at most $(4\rho/\vartheta)^m$ grid points in $K_C^{+2}$. With Chebyshev for $\Psi$ ((H3)), the probability is at most
$C_s(\Lambda/\mu)^m\mu^{m+1}+A\Lambda^{-2}=C_s\mu^{1/2}+A\mu^{1/m}=:p_s(\mu)$. $\square$

**Faces.** A *$k$-face* ($1\le k\le m$) is $\sigma=(C,y_\sigma,I,(a_r)_{r\le k})$ with $C\in\mathcal C$, $|I|=k$, $0<a_r\le\frac s2$, $K_\sigma:=\prod_r[-a_r,a_r]$ and $y_\sigma+O_IK_\sigma\subset K_C$. Its centre is
$x_\sigma=\varphi_C(y_\sigma)$, its face function is $u_\sigma(y)=f_C(y_\sigma+O_Iy)$, defined for $y\in\mathbb R^k$ with $y_\sigma+O_Iy\in O_C$ (in particular on $K_\sigma^{+3}$), and $N_\sigma:=N(u_\sigma;\operatorname{int}K_\sigma)$. For $k=1$ this is the
number of zeros of $u_\sigma$ in an open interval (if finite; $N_\sigma$ counts components in any case). The whole cell is the $m$-face with $y_\sigma=0$, $K_\sigma=K_C$, and
$$N(f;C^\circ)\le N(f_C;\operatorname{int}K_C)=N_C\tag{4.1}$$
(for a component $\Gamma\subset C^\circ$ of $Z(f)$, $\varphi_C^{-1}(\Gamma)$ is a component of $Z(f_C)$: a connected subset of $Z(f_C)$ containing it is mapped to a connected subset of $Z(f)$).

**Proposition 4.3 (joint tails of face counts).** There are $D_J,T_J,C_J<\infty$ and $c_J>0$, depending only on $s$, $m$ and the constants of (H3), (H4) for this $s$, such that for $T\ge T_J$ and every finite family
$\mathcal B$ of faces (dimensions may differ, $k_\sigma=\dim\sigma\in\{1,\dots,m\}$) with centres pairwise at distance $\ge D_J/T$ there are measurable random variables $N^*_\sigma\ge N_\sigma$ with
$$\mathbb P\{N^*_\sigma\ge n_\sigma\ \forall\sigma\in\mathcal B\}\le\prod_{\sigma\in\mathcal B}C_J\exp\big(-c_Jn_\sigma^{1/k_\sigma}\big)\qquad(n_\sigma\in\mathbb N).$$
$N^*_\sigma$ depends only on $\sigma$ (and $f_T$), not on the family $\mathcal B$.
*Proof.* Let $\rho=s+3$, $A=A(s,4\rho)$, $D_J=D_*+2\sqrt m\rho$ and $T_J\ge\max(T_3(s,4\rho),T_4(s))$. For a face $\sigma$ of dimension $k$ let $\Psi_\sigma=\Psi^{4\rho}_{C,y_\sigma}[f_T]$. Then $u_\sigma$ extends holomorphically to a
neighbourhood of $\{y\in\mathbb C^k:|y|_\infty\le4\rho\}$ with modulus $\le\Psi_\sigma$, and $K_\sigma^{+2}\subset[-\rho,\rho]^k$.

*Step 1 (one face, deterministic).* Let $n\ge2^{m+1}$ and $D=D(n)=\lfloor\frac12(n/2)^{1/k}\rfloor\ge1$, so $(2D)^k\le n/2<n$. Let $P$ be the Taylor polynomial of $u_\sigma$ at $0$ of degree $\le D$. By Cauchy's
inequality $|\partial^\beta u_\sigma(0)|/\beta!\le\Psi_\sigma(4\rho)^{-|\beta|}$, and there are at most $(j+1)^{k-1}$ multi-indices of order $j$, so on $[-\rho,\rho]^k$
$$|u_\sigma-P|\le\Psi_\sigma\sum_{j>D}(j+1)^{k-1}4^{-j}\le b\,2^{-D}\Psi_\sigma,\qquad b=b_m:=\sum_{j\ge0}(j+1)^{m-1}2^{-j}.$$
Put $t=2^{D/(4(k+1))}$ and $\mu=2b\,2^{-D}t$. If $\Psi_\sigma\le t$ and $u_\sigma$ has no point in $K_\sigma^{+1}$ with $|u_\sigma|\le\mu$, $|\nabla u_\sigma|\le\mu$, then Lemma 3.3 gives $N_\sigma\le(2D)^k<n$. Hence
$$\{N_\sigma\ge n\}\subset\{\Psi_\sigma>t\}\cup\{\Psi_\sigma\le t,\ \exists y\in K_\sigma^{+1}:|u_\sigma(y)|\le\mu,|\nabla u_\sigma(y)|\le\mu\}.$$
Let $n_0=n_0(s,m,A)\ge2^{m+1}$ be such that $\mu\le1$ and $t\ge2A^{1/2}$ for $n\ge n_0$ and all $k\le m$. On the second event let $y'$ be the point of $\vartheta\mathbb Z^k$, $\vartheta=\mu/(2k^{3/2}t)$, nearest to $y$. As in Lemma 4.2,
$\|D^2u_\sigma\|_{\rm op}\le2k\Psi_\sigma\le2kt$ on $K_\sigma^{+2}$, $|y-y'|\le\mu/(4kt)\le\frac14$, so $y'\in K_\sigma^{+2}$, $|\nabla u_\sigma(y')|\le2\mu$, $|u_\sigma(y')|\le2\mu$. So, for $n\ge n_0$, $\{N_\sigma\ge n\}\subset E_\sigma(n):=\alpha_\sigma(n)\cup\gamma_\sigma(n)$ with
$$\alpha_\sigma(n)=\{\Psi_\sigma>t\},\qquad\gamma_\sigma(n)=\{\exists y'\in\vartheta\mathbb Z^k\cap K_\sigma^{+2}:|u_\sigma(y')|\le2\mu,\ |\nabla u_\sigma(y')|\le2\mu\}.$$
For $n<n_0$ let $E_\sigma(n)$ be the whole probability space. Define $N^*_\sigma=\sup\{n\ge0:\ E_\sigma(n')\text{ occurs for all }1\le n'\le n\}$. It is measurable, $N^*_\sigma\ge N_\sigma$, and $\{N^*_\sigma\ge n\}\subset E_\sigma(n)$. So it suffices to bound
$\mathbb P(\bigcap_{\sigma\in\mathcal B}E_\sigma(n_\sigma))$, and the $\sigma$ with $n_\sigma<n_0$ may be dropped if $C_J\ge e^{c_Jn_0}$. Let all $n_\sigma\ge n_0$, and write $D_\sigma,t_\sigma,\mu_\sigma,\vartheta_\sigma$ for the parameters belonging to $n_\sigma$.

*Step 2 ($\alpha$-events).* The centres are $\ge1/T$ apart and $t_\sigma\ge2A^{1/2}$, so Lemma 4.1 gives $\mathbb P(\bigcap_{\mathcal A}\alpha_\sigma)\le\prod_{\mathcal A}a_\sigma$ for $\mathcal A\subset\mathcal B$, $a_\sigma:=\exp(-2^{D_\sigma/(2(k_\sigma+1))}/(8A))\le C2^{-3D_\sigma/4}$.

*Step 3 ($\gamma$-events).* For $\mathcal A'\subset\mathcal B$ fix grid points $y'_\sigma\in K_\sigma^{+2}$, $\sigma\in\mathcal A'$. The points $z_\sigma=\varphi_C(y_\sigma+O_Iy'_\sigma)$ have $y_\sigma+O_Iy'_\sigma\in K_C^{+2}$ and $d(z_\sigma,x_\sigma)\le\sqrt m\rho/T$ (H5), so
they are pairwise $\ge D_*/T$ apart, and $(u_\sigma(y'_\sigma),\nabla u_\sigma(y'_\sigma))_{\mathcal A'}$ is a sub-vector of $(f_C(y_\sigma+O_Iy'_\sigma),\nabla f_C(y_\sigma+O_Iy'_\sigma))_{\mathcal A'}$. By (H4) the probability that $|u_\sigma(y'_\sigma)|\le2\mu_\sigma$ and
$|\nabla u_\sigma(y'_\sigma)|\le2\mu_\sigma$ for all $\sigma\in\mathcal A'$ is at most $\prod(2\pi\lambda_*)^{-(k_\sigma+1)/2}(4\mu_\sigma)^{k_\sigma+1}$. There are at most $\prod(4\rho/\vartheta_\sigma)^{k_\sigma}$ choices, so
$$\mathbb P\Big(\bigcap_{\mathcal A'}\gamma_\sigma\Big)\le\prod_{\mathcal A'}C\,(t_\sigma/\mu_\sigma)^{k_\sigma}\mu_\sigma^{k_\sigma+1}=\prod_{\mathcal A'}C\,t_\sigma^{k_\sigma}\mu_\sigma=\prod_{\mathcal A'}2bC\,2^{-D_\sigma}t_\sigma^{k_\sigma+1}=\prod_{\mathcal A'}g_\sigma,\qquad g_\sigma:=C'2^{-3D_\sigma/4}.$$

*Step 4 (combination).* $\bigcap_{\mathcal B}(\alpha_\sigma\cup\gamma_\sigma)$ is the union over the splittings $\mathcal B=\mathcal A\sqcup\mathcal A'$ of $\bigcap_{\mathcal A}\alpha_\sigma\cap\bigcap_{\mathcal A'}\gamma_\sigma$, and $\mathbb P(U\cap U')\le(\mathbb P(U)\mathbb P(U'))^{1/2}$. So the probability is
$\le\prod_{\mathcal B}(a_\sigma^{1/2}+g_\sigma^{1/2})\le\prod_{\mathcal B}C''2^{-3D_\sigma/8}$. As $D_\sigma\ge\frac12(n_\sigma/2)^{1/k_\sigma}-1\ge\frac14n_\sigma^{1/k_\sigma}-1$, this is $\le\prod C_J\exp(-c_Jn_\sigma^{1/k_\sigma})$ with $c_J=\frac{3\log2}{32}$. $\square$

---

## 5. The bulk, the bad cells, and the proof of Theorem G

For $f\in V_T$ and $\mu\in(0,1]$ a cell $C$ is *$\mu$-bad for $f$* if some $y\in K_C^{+1}$ has $|f_C(y)|\le\mu$ and $|\nabla f_C(y)|\le\mu$, and *$\mu$-good* otherwise; $\mathcal B_\mu(f)$ and $\mathcal G_\mu(f)$ are the sets of bad and good cells.
$V_T$ is identified with $\mathbb R^{D_T}$, so $\gamma_T$ is the standard Gaussian measure and $\|\cdot\|$ the Euclidean norm.

**Lemma 5.1 (Plancherel–Pólya in $C^1$).** For $T\ge T_3(s,s+3)$ and $h\in V_T$: $\sum_{C\in\mathcal C}\sup_{y\in K_C^{+1}}\big(|h_C(y)|+|\nabla h_C(y)|\big)^2\le A_1\|h\|^2$, $A_1:=(1+\sqrt m)^2A(s,s+3)$.
*Proof.* For $y\in K_C^{+1}$, $P(y,1)\subset P(0,s+3)$, so $|h_C(y)|\le\Psi$ and $|\nabla h_C(y)|\le\sqrt m\Psi$ with $\Psi=\Psi^{s+3}_{C,0}[h]$ (Cauchy). Apply (2.1) to $(C,0)_{C\in\mathcal C}$; the points $x_C$ are $\ge1/T$ apart (H5). $\square$

**Isoperimetry** (§10, I4). If $\mathcal A\subset V_T$ is measurable, $\gamma_T(\mathcal A)\ge\frac12$ and $\mathcal A_r=\{f:\operatorname{dist}(f,\mathcal A)<r\}$, then $\gamma_T(V_T\setminus\mathcal A_r)\le\frac12e^{-r^2/2}$.

**Proposition 5.2 (the bulk of the cells, at speed $T^m$).** Let $\eta>0$, $M_1\in\mathbb N$, $\mu\in(0,1]$. There are $c>0$ and $T_6$ (depending on $\eta,M_1,\mu,s$) such that for $T\ge T_6$, outside an event of probability $\le e^{-cT^m}$,
$$Y(f_T):=\sum_{C\in\mathcal G_\mu(f_T)}\min\big(N(f_T;C^\circ),M_1\big)\le(\nu+\eta)\operatorname{vol}(M)T^m.$$
*Proof.* Let $\mathcal A=\{a\in V_T:N(a)\le(\nu+\frac\eta2)\operatorname{vol}(M)T^m\}$; it is measurable up to a null set (Remark 5.4) and $\gamma_T(\mathcal A)\ge\frac12$ for large $T$ by (H2). Let $r=\varrho T^{m/2}$, $\varrho^2=\eta\operatorname{vol}(M)\mu^2/(2M_1A_1)$. Let
$f\in\mathcal A_r$, $f=a+h$ with $a\in\mathcal A$, $\|h\|<r$. By Lemma 5.1 the set $\mathcal E$ of cells with $\sup_{K_C^{+1}}|h_C|\ge\mu$ has $|\mathcal E|\le A_1r^2/\mu^2=\frac\eta{2M_1}\operatorname{vol}(M)T^m$. For $C\in\mathcal G_\mu(f)\setminus\mathcal E$ the hypotheses of Lemma 3.1 hold with
$u=f/\sigma_T$, $v=a/\sigma_T$, $\varphi=\varphi_C$, $K=K_C$: (i) is goodness, and $|v-u|=|h|/\sigma_T<\mu$ on $\varphi_C(K_C^{+1})$. So by Lemma 3.2
$$Y(f)\le\sum_{C\in\mathcal G_\mu(f)\setminus\mathcal E}N(f;C^\circ)+M_1|\mathcal E|\le N(a)+M_1|\mathcal E|\le(\nu+\eta)\operatorname{vol}(M)T^m.$$
Thus $\{Y>(\nu+\eta)\operatorname{vol}(M)T^m\}\subset V_T\setminus\mathcal A_r$, whose measure is $\le\frac12e^{-\varrho^2T^m/2}$. $\square$

**Proposition 5.3 (few bad cells, at speed $T^m$).** For every $\delta'\in(0,1)$ there are $\mu\in(0,1]$, $c>0$ and $T_7$ (depending on $\delta',s$) such that $\mathbb P\{|\mathcal B_\mu(f_T)|>\delta'|\mathcal C|\}\le e^{-cT^m}$ for $T\ge T_7$.
*Proof.* Choose $\mu\le\frac12$ with $p_s(2\mu)\le\delta'/4$ (Lemma 4.2). $\mathcal A=\{a:|\mathcal B_{2\mu}(a)|\le\frac{\delta'}2|\mathcal C|\}$ is Borel ($\{C\in\mathcal B_{2\mu}(a)\}$ is closed) and $\gamma_T(\mathcal A)\ge\frac12$ by Markov. Let $r=\varrho T^{m/2}$ with
$A_1\varrho^2T^m/\mu^2\le\frac{\delta'}2|\mathcal C|$, possible with $\varrho>0$ independent of $T$ by (H1). If $f=a+h$, $a\in\mathcal A$, $\|h\|<r$, then by Lemma 5.1 at most $\frac{\delta'}2|\mathcal C|$ cells have $\sup_{K_C^{+1}}(|h_C|+|\nabla h_C|)\ge\mu$; every other cell that is
$\mu$-bad for $f$ is $2\mu$-bad for $a$. So $|\mathcal B_\mu(f)|\le\delta'|\mathcal C|$ on $\mathcal A_r$. $\square$

**Remark 5.4 (measurability).** Let $\mathcal R_T\subset V_T$ be the set of $f$ that have $0$ as a regular value; it is open (compactness of $M$). In §§6–7 the vector $(f_T(x),\nabla f_T(x))$ is non-degenerate at every $x$ as soon as $V_T$ contains a
non-constant function; then $\gamma_T(\mathcal R_T)=1$ (the set $\{(x,f):f(x)=0,\nabla f(x)=0\}$ is a submanifold of dimension $D_T-1$ of $M\times V_T$, and its projection to $V_T$ is null). On $\mathcal R_T$, if $f'\to f$ in $V_T$ then
$Z(f')$ is, for $f'$ close to $f$, a normal graph over $Z(f)$; so $N$ is locally constant on $\mathcal R_T$, and the diameters of the components depend continuously on $f'$, so $N^{\ge\delta}$ is upper semicontinuous on $\mathcal R_T$. Hence
both counts are measurable for the completed measure and $\mathbb P$ in Theorem G is the ordinary probability.

### 5.5 Proof of Theorem G
The events shrink as $\varepsilon$ grows, so let $\varepsilon\in(0,1]$; $\delta\in(0,1]$. Parameters, in this order (each depends only on the previous ones):
1. $s\ge s_*$ with $c_3/s\le\varepsilon/8$.
2. $D_J,C_J,c_J$ from Proposition 4.3 for this $s$; $D'=D_J+2\sqrt ms$ and $p=P_s(D')+1$. By (H5) and greedy colouring, $\mathcal C=\mathcal C_1\sqcup\dots\sqcup\mathcal C_p$ with the points $x_C$ of one class pairwise at distance $>D'/T$.
3. $\eta_1=\varepsilon s^m/(8c_2)$, so that $\eta_1|\mathcal C|\le\frac\varepsilon8T^m$.
4. $M_1\in\mathbb N$, $M_1\ge M_0$ from Lemma 3.5 with $\eta=\eta_1$, $p$, and the tail constants $(C_J,c_J,a=\frac1m)$ for (a), resp. $(C_\delta,c_\delta,a=\frac1{m-1})$ of (5.3) below for (b).
5. $\delta'=\min(\frac12,\varepsilon s^m/(8c_2M_1))$, so that $M_1\delta'|\mathcal C|\le\frac\varepsilon8T^m$; then $\mu$ from Proposition 5.3; $\eta=\varepsilon/(8\operatorname{vol}M)$.
6. $T_0$ larger than all thresholds that have occurred.

*(a).* A component of $Z(f_T)$ is contained in one $C^\circ$ or in none, so by (H1), almost surely ($f_T\ne0$),
$$N(f_T)\le\tfrac{c_3}sT^m+\sum_{C\in\mathcal C}N(f_T;C^\circ),\qquad N(f_T;C^\circ)\le\min(N(f_T;C^\circ),M_1)\mathbf 1[C\in\mathcal G_\mu]+M_1\mathbf 1[C\in\mathcal B_\mu]+(N^*_C-M_1)_+,\tag{5.1}$$
where $N^*_C\ge N_C\ge N(f_T;C^\circ)$ is the variable of Proposition 4.3 for the $m$-face $K_C$ ((4.1)). Outside the events
- $\mathcal E_1$: $Y(f_T)>(\nu+\eta)\operatorname{vol}(M)T^m$ (Proposition 5.2, probability $\le e^{-cT^m}$),
- $\mathcal E_2$: $|\mathcal B_\mu(f_T)|>\delta'|\mathcal C|$ (Proposition 5.3, probability $\le e^{-cT^m}$),
- $\mathcal E_3$: $\sum_{\mathcal C}(N^*_C-M_1)_+\ge\eta_1|\mathcal C|$ (Proposition 4.3 with $k=m$ on each class, Lemma 3.5 with $a=\frac1m$: probability $\le p\exp(-\frac{c_J}8(\eta_1|\mathcal C|/p)^{1/m})\le Ce^{-cT}$, since $|\mathcal C|\ge c_1(T/s)^m$),

$N(f_T)\le(\nu\operatorname{vol}(M)+4\cdot\frac\varepsilon8)T^m<(\nu\operatorname{vol}(M)+\varepsilon)T^m$. This proves (a). The only term slower than $e^{-cT^m}$ is $\mathcal E_3$.

*(b).* Let $q=\lceil2\sqrt ms/\delta\rceil$ and let $\mathcal K_C$ be the box complex on $K_C$ obtained by cutting each side into $q$ equal intervals (Lemma 3.4). An open $m$-box of $\mathcal K_C$ has Euclidean diameter $\sqrt m\cdot2a_C/q\le\sqrt ms/q\le\delta/2$, so by (H5) its
image has geodesic diameter $\le\delta/(2T)$. Hence a component of $Z(f_T)$ contained in $C^\circ$ of diameter $\ge\delta/T$ meets a face of dimension $\le m-1$. Almost surely $f_C\ne0$ at all vertices of all $\mathcal K_C$ (finitely many, and $f_C(y)$ is
non-degenerate by (H4)). The faces of $\mathcal K_C$ of dimension $k\in[1,m-1]$ are $k$-faces in the sense of §4, and the number $n_\sigma$ of Lemma 3.4 (for $Z=Z(f_C)$) is $N_\sigma$. So Lemma 3.4 gives, a.s.,
$$N^{\ge\delta}(f_T;C^\circ)\le S_C:=\sum_{\sigma\in\mathcal K_C,\,1\le\dim\sigma\le m-1}N^*_\sigma,\tag{5.2}$$
where $N^{\ge\delta}(f;C^\circ)$ counts the components of diameter $\ge\delta/T$ contained in $C^\circ$. *Joint tails of $S_C$.* Let $n_f=(2q+1)^m$, at least the number of faces of $\mathcal K_C$, let $\mathcal B$ be a subset of one class $\mathcal C_l$, and $k_C\in\mathbb N$. If $S_C\ge k_C$ then some face
$\sigma_C$ has $N^*_{\sigma_C}\ge\lceil k_C/n_f\rceil$. The centre of a face of $\mathcal K_C$ is within $\sqrt ms/(2T)$ of $x_C$, so for each choice $(\sigma_C)_{C\in\mathcal B}$ the centres are pairwise $\ge D_J/T$ apart. By Proposition 4.3, a union over the at most $n_f^{|\mathcal B|}$ choices, and
$\lceil x\rceil^{1/k}\ge x^{1/(m-1)}$ for $x>0$, $1\le k\le m-1$,
$$\mathbb P\{S_C\ge k_C\ \forall C\in\mathcal B\}\le\prod_{C\in\mathcal B}C_\delta\exp\big(-c_\delta k_C^{1/(m-1)}\big),\qquad C_\delta=n_fC_J,\quad c_\delta=c_Jn_f^{-1/(m-1)}.\tag{5.3}$$
For $C\in\mathcal G_\mu$: $N^{\ge\delta}(f_T;C^\circ)\le\min(N(f_T;C^\circ),S_C)\le\min(N(f_T;C^\circ),M_1)+(S_C-M_1)_+$; for $C\in\mathcal B_\mu$: $N^{\ge\delta}(f_T;C^\circ)\le M_1+(S_C-M_1)_+$. So (5.1) holds for $N^{\ge\delta}$ with $S_C$ in place of $N^*_C$, the events
$\mathcal E_1,\mathcal E_2$ are as before, and $\mathcal E_3$ is replaced by $\{\sum_{\mathcal C}(S_C-M_1)_+\ge\eta_1|\mathcal C|\}$, of probability $\le p\exp(-\frac{c_\delta}8(\eta_1|\mathcal C|/p)^{1/(m-1)})\le Ce^{-cT^{m/(m-1)}}$ by Lemma 3.5 with $a=\frac1{m-1}$. As $m\ge\frac m{m-1}$, (b) follows. $\blacksquare$

*Where the speeds come from.* The bulk and the bad cells run at the speed $T^m\asymp D_T$ of the dimension. The loss comes only from the tails $e^{-cn^{1/k}}$ of the count on a $k$-dimensional face: $k=m$ gives $|\mathcal C|^{1/m}\asymp T$; for large components only $k\le m-1$ enters, which gives
$|\mathcal C|^{1/(m-1)}\asymp T^{m/(m-1)}$, and for $m=2$ this is the natural speed $T^2$.

---

## 6. The round sphere: P2 (m = 2) and P3 (m ≥ 3)

### 6.0 Setting
$M=\mathbb S^m\subset\mathbb R^N$, $N=m+1$, $m\ge2$, $0\le\alpha<1$, $\omega=\operatorname{vol}(\mathbb S^m)$. $H_l$ is the space of restrictions to $\mathbb S^m$ of the real homogeneous harmonic polynomials of degree $l$ on $\mathbb R^N$,
$d_l=\dim H_l$, $-\Delta=l(l+m-1)$ on $H_l$, $L^2(\mathbb S^m)=\bigoplus_lH_l$. With an orthonormal basis $(Y_{l,k})_k$ of $H_l$ put $Z_l(x,y)=\sum_kY_{l,k}(x)Y_{l,k}(y)$; by rotation invariance $Z_l(x,x)=d_l/\omega$. Let
$$\mathfrak B_T=\{l\in\mathbb Z_{\ge0}:\alpha^2T^2\le l(l+m-1)\le T^2\},\qquad V_T=\bigoplus_{l\in\mathfrak B_T}H_l,\qquad\mathcal T=\{T\ge1:\mathfrak B_T\ne\varnothing\};$$
$f_T$ is the ensemble of the brief, $\mathbb Ef_T(x)f_T(y)=\sum_{\mathfrak B_T}Z_l(x,y)$, and $\sigma_T^2=D_T/\omega=\operatorname{Var}f_T(x)$. We use:
$$l\le T\ \text{ for }l\in\mathfrak B_T;\qquad c\,l^{m-1}\le d_l\le C(1+l)^{m-1}\ (l\ge1);\qquad c_\alpha T^m\le D_T\le CT^m\ (T\ge T_\alpha).\tag{6.1}$$
(First: $l^2\le l(l+m-1)$. Second: $d_l=\binom{l+m}m-\binom{l+m-2}m$. Third: every integer $l\in[\alpha T,T-m]$ is in $\mathfrak B_T$, as $(T-m)(T-1)\le T^2$, and $\mathfrak B_T\subset[0,T]$.)
For $m=2$: $d_l=2l+1$, $H_l$ is the space of spherical harmonics of degree $l$, and nothing below simplifies essentially.

### 6.1 Cells: (H1) and (H5)
For $i\in\{0,\dots,m\}$, $\varsigma\in\{1,-1\}$ and $v\in e_i^\perp\cong\mathbb R^m$ let $\chi(v)=\chi_{i,\varsigma}(v)=(\varsigma e_i+v)/(1+|v|^2)^{1/2}$ (gnomonic projection), a diffeomorphism of $\mathbb R^m$ onto the open hemisphere $\{\varsigma x_i>0\}$. *Facts:*
$$\frac{|h|}{1+|v|^2}\le|D\chi(v)h|\le|h|;\qquad d(\chi(v),\chi(v'))\le|v-v'|;\qquad|\chi(v)-\chi(v')|\ge\frac{|v-v'|_\infty}{m+1}\ \text{ for }v,v'\in[-1,1]^m.\tag{6.2}$$
*Proof.* With $x=\chi(v)$, $D\chi(v)h=(h-(x\cdot h)x)/(1+|v|^2)^{1/2}$, and $|h-(x\cdot h)x|^2=|h|^2-(x\cdot h)^2$ with $(x\cdot h)^2=(v\cdot h)^2/(1+|v|^2)\le|h|^2|v|^2/(1+|v|^2)$. This gives the first fact, and the second follows by
integrating along segments. For the third let $x'=\chi(v')$; then $v_k=x_k/(\varsigma x_i)$, $|x_i|,|x'_i|\ge(m+1)^{-1/2}$, so $|v_k-v'_k|\le(m+1)|x_kx'_i-x'_kx_i|=(m+1)|x_k(x'_i-x_i)+x_i(x_k-x'_k)|\le(m+1)|x-x'|$ by Cauchy–Schwarz. $\square$

Let $s_*=\max(8,3(m+1))$, $s\ge s_*$, $T\ge s+6$, $\mathsf K=\lceil2T/s\rceil$, $\ell=2/\mathsf K$; since $2T/s\le\mathsf K\le3T/s$, $\frac{2s}{3T}\le\ell\le\frac sT$. For each $(i,\varsigma)$ divide $[-1,1]^m$ into the $\mathsf K^m$ closed cubes $Q$ of side $\ell$ of the grid
$-\mathbf 1+\ell\mathbb Z^m$. The cell belonging to $(i,\varsigma,Q)$ has, with $v_Q$ the centre of $Q$,
$$a_C=\tfrac12T\ell\in[\tfrac s3,\tfrac s2],\qquad\varphi_C(y)=\chi_{i,\varsigma}(v_Q+y/T),\qquad C^\circ=\chi_{i,\varsigma}(\operatorname{int}Q).$$
$\varphi_C$ is an embedding of all of $\mathbb R^m$. $|\mathcal C|=2(m+1)\mathsf K^m$, so $c_1(T/s)^m\le|\mathcal C|\le c_2(T/s)^m$ with $c_1,c_2$ depending on $m$ only.

*Disjointness.* $\chi_{i,\varsigma}((-1,1)^m)=\{x\in\mathbb S^m:\varsigma x_i>|x_k|\ \forall k\ne i\}$; these sets are disjoint for different $(i,\varsigma)$, and $\chi_{i,\varsigma}$ is injective. So the $C^\circ$ are pairwise disjoint.

*What is left out lies in few great subspheres.* Let $x\in\mathbb S^m\setminus\bigcup C^\circ$, let $|x_i|$ be maximal among the $|x_k|$ and $\varsigma=\operatorname{sign}x_i$. Then $x=\chi_{i,\varsigma}(v)$ with $v_k=\varsigma x_k/x_i\in[-1,1]$, and $v$ lies on the boundary of a grid cube, so
$v_k=-1+j\ell$ for some $k\ne i$, $0\le j\le\mathsf K$. The grid values are symmetric about $0$, so $x$ lies in one of the hyperplanes $\{x_k=(-1+j\ell)x_i\}$, $i\ne k$, $0\le j\le\mathsf K$, of which there are at most $m(m+1)(\mathsf K+1)\le4m(m+1)T/s$.

**Lemma 6.1 (deterministic boundary count).** Let $f\in V_T\setminus\{0\}$ and let $H\subset\mathbb R^N$ be a hyperplane through $0$. At most $2(4T)^{m-1}$ components of $Z(f)$ meet the great $(m-1)$-sphere $S_H=\mathbb S^m\cap H$.
*Proof.* $f$ is the restriction of a polynomial $F$ of degree $\le n:=\lfloor T\rfloor$, $n\ge1$ ((6.1)). If $f\equiv0$ on $S_H$, then $S_H$, which is connected as $m\ge2$, lies in one component of $Z(f)$. Otherwise every component of $Z(f)$ that meets $S_H$ contains a component of $Z(f)\cap S_H$, and different
ones contain different ones; so it suffices to bound $b_0(Z(f)\cap S_H)$. Fix $p\in S_H$ and the stereographic parametrization $x(v)=(2v+(|v|^2-1)p)/(|v|^2+1)$, $v\in H\cap p^\perp\cong\mathbb R^{m-1}$, of $S_H\setminus\{p\}$. $G(v)=(1+|v|^2)^nF(x(v))$ is a polynomial of degree
$\le2n$, $G\not\equiv0$. A component of $Z(f)\cap S_H$ that does not contain $p$ corresponds to a component of $Z(G)$. By Milnor's theorem (§10, I2), $b_0(Z(f)\cap S_H)\le1+2n(4n-1)^{m-2}\le1+(4T)^{m-1}$. $\square$
(For $m=2$: on a great circle $f_T$ has at most $2T+1$ zeros or vanishes identically. This holds for every realization; no moment bound for zeros on arcs is needed.)

*(H1).* A component of $Z(f)$ contained in none of the $C^\circ$ meets $\mathbb S^m\setminus\bigcup C^\circ$ (a connected subset of the disjoint union of the open sets $C^\circ$ lies in one of them). So there are at most $4m(m+1)\frac Ts\cdot2(4T)^{m-1}=c_3T^m/s$ of them, $c_3=2m(m+1)4^m$. $\square$

*(H5).* The Lipschitz bound is (6.2). By the third fact in (6.2) and $d\ge|\cdot|$, the points of $\chi(\partial Q)\supset\partial C^\circ$ are at distance $\ge r_0:=\ell/(2(m+1))$ from $x_C$, so the open ball $B(x_C,r_0)$ is contained in $C^\circ$; and $r_0\ge\frac s{3(m+1)T}\ge\frac1T$. As the $C^\circ$ are
disjoint, so are these balls. Hence $d(x_C,x_{C'})\ge r_0\ge1/T$, and since $c\,r^m\le\operatorname{vol}B(x,r)\le C\,r^m$ for $0<r\le\pi$, a ball of radius $D/T$ contains at most $C_m(D/T+r_0)^m/r_0^m\le C_m(1+D)^m=:P(D)$ of the $x_C$. $\square$

### 6.2 The harmonic extension: (H3)
**Lemma 6.2.** (i) Let $u$ be a real harmonic polynomial on $\mathbb R^N$, extended to $\mathbb C^N$, $x_0\in\mathbb R^N$, $r>0$, $\kappa_N=1/(2^{N+2}eN^2)$, $\omega_N$ the volume of the unit ball. Then
$|u(x_0+w)|^2\le\frac4{\omega_Nr^N}\int_{|x-x_0|<r}u^2dx$ for all $w\in\mathbb C^N$, $|w|\le\kappa_Nr$.
(ii) For $h=\sum_{l\le T}h_l$, $h_l\in H_l$, let $h^\sharp(x)=\sum_l|x|^lh_l(x/|x|)$, a harmonic polynomial that equals $h$ on $\mathbb S^m$. For $x\in\mathbb S^m$, $R>0$ put $S^R_x[h]=\max\{|h^\sharp(x+w)|:w\in\mathbb C^N,|w|\le R/T\}$. There is $C(R)=C(m,R)$ such that for all $T\ge1$, all such $h$ and all
finite families $(x_j)$ in $\mathbb S^m$ with pairwise geodesic distances $\ge1/T$:
$$\sum_jS^R_{x_j}[h]^2\le C(R)\,T^m\,\|h\|^2_{L^2(\mathbb S^m)}.\tag{6.3}$$
(iii) $\mathbb E\,S^R_x[f_T]^2\le4e^{2R/\kappa_N}\sigma_T^2$ for $T\in\mathcal T$.
*Proof.* (i) The standard estimate for derivatives of harmonic functions (§10, I5) is $|\partial^\beta u(x_0)|\le\frac{(2^{N+1}Nk)^k}{\omega_Nr^{N+k}}\|u\|_{L^1(B(x_0,r))}$, $k=|\beta|$ (with $0^0=1$). The Taylor expansion of the polynomial $u$ at $x_0$ is finite and exact for complex $w$, and
$\sum_{|\beta|=k}1/\beta!=N^k/k!$, $k^k\le e^kk!$. So $|u(x_0+w)|\le\frac{\|u\|_{L^1(B(x_0,r))}}{\omega_Nr^N}\sum_{k\ge0}\big(2^{N+1}eN^2|w|/r\big)^k\le\frac{2\|u\|_{L^1(B(x_0,r))}}{\omega_Nr^N}$; apply Cauchy–Schwarz.
(ii) Let $r=R/(\kappa_NT)$. The balls $B(x_j,r)\subset\mathbb R^N$ lie in the shell $\Sigma=\{\,||x|-1|<r\}$. The $x_j$ have pairwise Euclidean distance $\ge\frac2{\pi T}$, so every point lies in at most $(1+\pi R/\kappa_N)^N$ of these balls. In polar coordinates, by orthogonality of the $H_l$ and $l\le T$,
$$\int_\Sigma(h^\sharp)^2dx=\sum_l\|h_l\|^2\int_{(1-r)_+}^{1+r}\varrho^{2l+m}d\varrho\le2r(1+r)^{2T+m}\|h\|^2\le2r\,e^{(m+2)R/\kappa_N}\|h\|^2.$$
With (i) the left side of (6.3) is at most $\frac4{\omega_Nr^N}(1+\pi R/\kappa_N)^N\cdot2r\,e^{(m+2)R/\kappa_N}\|h\|^2$, and $r^{1-N}=(\kappa_NT/R)^m$.
(iii) $\mathbb E f_T^\sharp(x)^2=\sum_{\mathfrak B_T}|x|^{2l}d_l/\omega\le(1+r)^{2T}\sigma_T^2\le e^{2R/\kappa_N}\sigma_T^2$ for $|x|\le1+r$; insert this in (i). $\square$

*(H3).* For $v\in\mathbb C^m$ let $q(v)=1+\sum_kv_k^2$ and $\chi^{\mathbb C}(v)=(\varsigma e_i+v)q(v)^{-1/2}$. If $v_0\in[-1,1]^m$ and $\zeta\in\mathbb C^m$, $|\zeta|\le\zeta_m:=\frac1{2(2\sqrt m+1)}$, then $|q(v_0+\zeta)-q(v_0)|\le(2\sqrt m+1)|\zeta|\le\frac12$, so $\operatorname{Re}q(v_0+\zeta)\ge\frac12$: $\chi^{\mathbb C}$ (principal
branch) is holomorphic there, with derivative bounded by some $C'_m$, and $|\chi^{\mathbb C}(v_0+\zeta)-\chi(v_0)|\le C'_m|\zeta|$. Let $\rho\ge1$, $T\ge\sqrt m\rho/\zeta_m$, $y_0\in K_C$, $v_0=v_Q+y_0/T\in Q\subset[-1,1]^m$. For $y\in P(y_0,\rho)$ we have $|(y-y_0)/T|\le\sqrt m\rho/T\le\zeta_m$. So
$$y\mapsto\sigma_T^{-1}f^\sharp\big(\chi^{\mathbb C}(v_Q+y/T)\big)\quad\text{is holomorphic near }P(y_0,\rho)\text{, equals }f_C\text{ at real points, and}\quad\Psi^\rho_{C,y_0}[f]\le\sigma_T^{-1}S^{R}_{\varphi_C(y_0)}[f],\quad R:=C'_m\sqrt m\,\rho.\tag{6.4}$$
By (6.3), (6.1) and Lemma 6.2(iii), (H3) holds with $A=A(\rho)=\max\big(C(R)\sup_{T\ge T_\alpha}T^m/\sigma_T^2,\ 4e^{2R/\kappa_N},1\big)<\infty$ and $T_3=\max(T_\alpha,s+6,\sqrt m\rho/\zeta_m)$. $\square$

*Remark.* This is where the constants could have grown with $T$. The kernel of $f_T$ decays only like $(1+Td)^{-(m+1)/2}$ (and is of size $T^{m-1}$ at the antipodal point), so its row sums over $1/T$-separated points are unbounded; (6.3) replaces them by the operator norm, which is $O(T^m)=O(\sigma_T^2)$.

### 6.3 A smooth spectral minorant: (H4)
Let $\beta=\frac{m-1}2$ and $\mathsf A=(-\Delta+\beta^2)^{1/2}$, so $\mathsf A=\lambda_l:=l+\beta$ on $H_l$. For a function $w$ on $\mathbb R$ let $K^w(x,y)=\sum_lw(\lambda_l/T)Z_l(x,y)$, the kernel of $w(\mathsf A/T)$, when the sum converges absolutely.

**Lemma 6.3 (finite propagation speed).** Let $\phi\in C^\infty(\mathbb S^m)$ vanish on $B(x_0,r)$, $0<r\le\pi$. Then $(\cos(t\mathsf A)\phi)(x_0)=0$ for $|t|<r$.
*Proof.* $g(t,\cdot)=\cos(t\mathsf A)\phi$ is smooth, $g_{tt}=\Delta g-\beta^2g$, $g(0)=\phi$, $g_t(0)=0$. For $0\le t<r$ let $\mathsf E(t)=\frac12\int_{B(x_0,r-t)}(g_t^2+|\nabla g|^2+\beta^2g^2)$; the balls $B(x_0,\varrho)$, $0<\varrho<\pi$, have smooth boundary, so by Green's formula
$\mathsf E'(t)=\int_{\partial B}g_t\partial_ng-\frac12\int_{\partial B}(g_t^2+|\nabla g|^2+\beta^2g^2)\le0$. As $\mathsf E(0)=0$ and $\beta>0$, $g(t,\cdot)=0$ on $B(x_0,r-t)$. $\cos$ is even. $\square$

**Lemma 6.4 (rapid decay, uniform up to the antipodal point).** Let $w\in C_c^\infty(\mathbb R)$ be even. For every $\mathsf n\ge0$ there is $C$ such that for $T\ge1$, $a,b\in\{0,1\}$, $x,y\in\mathbb S^m$ and unit tangent vectors $X$ at $x$, $X'$ at $y$ (derivative of order $a$ along $X$ in the first and of order $b$ along $X'$ in the
second variable):
$$|X^a_xX'^b_yK^w(x,y)|\le C\,T^{m+a+b}(1+Td(x,y))^{-\mathsf n}.$$
*Proof.* *Size of the terms.* $X^aX'^bZ_l(x,y)=\mathbb E[X^ag_l(x)X'^bg_l(y)]$ for $g_l=\sum_k\xi_kY_{l,k}$, and $\mathbb E|\nabla g_l(x)|^2=l(l+m-1)d_l/\omega$ (from $0=\frac12\Delta\mathbb Eg_l^2=\mathbb E[g_l\Delta g_l]+\mathbb E|\nabla g_l|^2$). So by Cauchy–Schwarz
$|X^aX'^bZ_l(x,y)|\le\lambda_l^{a+b}d_l/\omega$. Hence, for every function $w_2$ with $|w_2(\tau)|\le B(1+|\tau|)^{-m-a-b-1}$, $|X^aX'^bK^{w_2}|\le CB\,T^{m+a+b}$. $\quad(6.5)$
In particular the claim holds for $Td(x,y)\le2$. Let $d_0=d(x,y)>2/T$ and $R_0=\frac12Td_0\ge1$. *Splitting.* $w(\tau)=\frac1{2\pi}\int\hat w(z)\cos(z\tau)dz$ with $\hat w$ an even Schwartz function. Let $\theta\in C_c^\infty((-1,1))$ be even, $\theta=1$ on $[-\frac12,\frac12]$, and
$w=w_1+w_2$ with $\hat w_1=\hat w\,\theta(\cdot/R_0)$. For every $\mathsf p$, $(1+\tau^2)^{\mathsf p}w_2(\tau)=\frac1{2\pi}\int(1-\partial_z^2)^{\mathsf p}\big[\hat w(1-\theta(\cdot/R_0))\big]e^{iz\tau}dz$, where the integrand is supported in $|z|\ge R_0/2$ and bounded by $C(1+|z|)^{-\mathsf n-2}$ uniformly in
$R_0\ge1$. So $|w_2(\tau)|\le C R_0^{-\mathsf n}(1+|\tau|)^{-m-3}$, and (6.5) gives $|X^aX'^bK^{w_2}|\le CR_0^{-\mathsf n}T^{m+a+b}$ everywhere. *$K^{w_1}$ vanishes near $(x,y)$.* $w_1$ is a Schwartz function, so $K^{w_1}$ is smooth, and for $\phi\in C^\infty(\mathbb S^m)$,
$\int K^{w_1}(x_0,\cdot)\phi=\frac1{2\pi}\int_{-R_0}^{R_0}\hat w_1(z)(\cos(\tfrac zT\mathsf A)\phi)(x_0)dz$, which is $0$ by Lemma 6.3 if $\phi$ vanishes on $B(x_0,r)$ for some $r>R_0/T$. Hence $K^{w_1}(x_0,y_0)=0$ whenever $d(x_0,y_0)>R_0/T=\frac12d_0$, in particular near $(x,y)$, and $X^aX'^bK^w=X^aX'^bK^{w_2}$ at
$(x,y)$. $\square$
(The antipodal point is not special: a wave needs time $\pi$ to reach it, so it is only seen by $\hat w(z)$ with $|z|\ge\pi T$.)

**Lemma 6.5.** There are $\lambda_0>0$, $D_0\ge2$ and $T'_4$, depending on $m,\alpha$ only, such that for $T\ge T_4'$ and points $x_j\in\mathbb S^m$, $j\in S$, pairwise at distance $\ge D_0/T$, the covariance matrix $\Gamma$ of the vector $\sigma_T^{-1}\big(f_T(x_j),T^{-1}\nabla f_T(x_j)\big)_{j\in S}$ (gradients in orthonormal bases of the
tangent spaces) satisfies $\lambda_{\min}(\Gamma)\ge\lambda_0$.
*Proof.* Fix $\alpha<\alpha_1<\alpha_2<1$, $\alpha_1>0$, and an even $w\in C_c^\infty(\mathbb R)$, $0\le w\le1$, $w\not\equiv0$, with support in $\{\alpha_1<|\tau|<\alpha_2\}$. If $w(\lambda_l/T)\ne0$ then $l(l+m-1)=\lambda_l^2-\beta^2\in(\alpha_1^2T^2-\beta^2,\alpha_2^2T^2)$, so $l\in\mathfrak B_T$ for $T\ge T'_4$. Write the components of the vector as
$L_\iota f_T$ with linear functionals $L_\iota$. For real $c=(c_\iota)$,
$$c^{\mathsf T}\Gamma c=\sum_{l\in\mathfrak B_T}\sum_k\Big|\sum_\iota c_\iota L_\iota Y_{l,k}\Big|^2\ge\sum_lw(\lambda_l/T)\sum_k\Big|\sum_\iota c_\iota L_\iota Y_{l,k}\Big|^2=:c^{\mathsf T}\Gamma^wc,$$
i.e. $\Gamma\succeq\Gamma^w$, and $\Gamma^w$ has the entries $L_\iota\otimes L_{\iota'}K^w$. *Diagonal blocks.* $\mathbb Eg_l(x)\nabla g_l(x)=\frac12\nabla Z_l(x,x)=0$, and $\mathbb E\,\partial_pg_l(x)\partial_qg_l(x)=\delta_{pq}\frac{l(l+m-1)d_l}{m\omega}$ (invariance under the rotations fixing $x$, and the trace computed above). So the block is
$\operatorname{diag}(\mathsf a,\mathsf bI_m)$ with $\mathsf a=\sum_lw(\lambda_l/T)\frac{d_l}{\omega\sigma_T^2}$, $\mathsf b=\sum_lw(\lambda_l/T)\frac{l(l+m-1)d_l}{m\omega T^2\sigma_T^2}$. There is an interval on which $w\ge w_0>0$, so $\asymp T$ integers $l$ with $l\asymp T$, $d_l\asymp T^{m-1}$ contribute, and $\sigma_T^2\asymp T^m$: $\mathsf a,\mathsf b\ge2\lambda_0$ for
$T\ge T'_4$, with $\lambda_0>0$ depending on $m,\alpha$. *Off-diagonal blocks.* By Lemma 6.4 with $\mathsf n=m+1$ the entries for $j\ne j'$ are $\le C(Td(x_j,x_{j'}))^{-m-1}$. The balls $B(x_j,\frac{D_0}{2T})$ are disjoint, so at most $C_m2^{(q+2)m}$ of the points have $2^qD_0\le Td(x_j,x_{j'})<2^{q+1}D_0$, and
$\sum_{j'\ne j}(Td(x_j,x_{j'}))^{-m-1}\le C_m\sum_{q\ge0}2^{(q+2)m-q(m+1)}D_0^{-m-1}\le C'_mD_0^{-m-1}$. By Schur's test the off-diagonal part has norm $\le C''D_0^{-m-1}\le\lambda_0$ for a suitable $D_0$. $\square$

*(H4).* Let $T\ge T_4:=\max(T_4',s+6)$ and $y_j\in K_{C_j}^{+3}$, $x_j=\varphi_{C_j}(y_j)=\chi(v_j)$, $|v_j|_\infty\le1+(\frac s2+3)/T\le2$. Then $f_{C_j}(y_j)=\sigma_T^{-1}f(x_j)$ and $\nabla f_{C_j}(y_j)=\mathsf L_j^{\mathsf T}\big(\sigma_T^{-1}T^{-1}\nabla f(x_j)\big)$, $\mathsf L_j=D\chi(v_j):\mathbb R^m\to T_{x_j}\mathbb S^m$, whose singular values are
$\ge(1+4m)^{-1}$ by (6.2). With $\mathsf L=\operatorname{diag}(1,\mathsf L_j)_j$ the covariance matrix in (H4) is $\mathsf L^{\mathsf T}\Gamma\mathsf L\succeq\lambda_0\mathsf L^{\mathsf T}\mathsf L\succeq\lambda_0(1+4m)^{-2}$. So (H4) holds with $\lambda_*=\lambda_0(1+4m)^{-2}$ and $D_*=D_0$ (independent of $s$). $\square$

### 6.4 The law of large numbers: (H2)
Item (19) of the sheet (imported, §10, I1) with $M=\mathbb S^m$, $V=0$: $\mathbb E|N(f_T)/T^m-\nu_\alpha\operatorname{vol}(\mathbb S^m)|\to0$ as $T\to\infty$, for every $0\le\alpha<1$. By Chebyshev, (H2) holds with $\nu=\nu_\alpha$. (Cross-check of the constant and of the local limit: $Z_l(x,y)=\frac{d_l}\omega P_l(\cos d(x,y))$ with $P_l$ the
Gegenbauer polynomial normalized by $P_l(1)=1$, and by the Mehler–Heine formula $P_l(\cos\frac rT)\to\int_{\mathbb S^{m-1}}e^{i\tau r\theta_1}d\theta$ (normalized measure) when $l/T\to\tau$, locally uniformly in $r$. Averaging over $l\in\mathfrak B_T$ with the weights $d_l/D_T$, which converge to
$\frac{m\tau^{m-1}}{1-\alpha^m}d\tau$ on $[\alpha,1]$, gives $\int e^{ir\xi_1}d\hat\rho_\alpha(\xi)$: the covariance of the brief's limit field, in the scale $x\mapsto Tx$.)

### 6.5 Conclusion
(H1)–(H5) hold for $M=\mathbb S^m$, every $m\ge2$ and every $0\le\alpha<1$, with $\nu=\nu_\alpha$. Theorem G gives, for all $T\ge1$ with non-empty band,
$$\mathbb P\{N(f_T)>(\nu_\alpha\operatorname{vol}(\mathbb S^m)+\varepsilon)T^m\}\le Ce^{-cT},\qquad\mathbb P\{N^{\ge\delta}(f_T)>(\nu_\alpha\operatorname{vol}(\mathbb S^m)+\varepsilon)T^m\}\le Ce^{-cT^{m/(m-1)}}.$$
For $m=2$ the speeds are $T$ and $T^2$: **P2 is VALID.** For $m\ge3$ they are $T$ and $T^{m/(m-1)}$: **P3 is VALID.** $\blacksquare$

*The case $\mathbb S^2$ in one paragraph.* Six families of $\mathsf K+1\asymp T/s$ great circles cut $\mathbb S^2$ into $\asymp(T/s)^2$ cells of size $s/T$; each circle carries at most $2T+1$ zeros of $f_T$, so at most $c_3T^2/s$ components meet the circles. In the cells with no near-critical point (all but a fraction $\delta'$, outside probability $e^{-cT^2}$)
the components, truncated at $M_1$ per cell, are compared with those of a function $a$ with $N(a)\le(\nu_\alpha+\frac\eta2)4\pi T^2$ at coefficient distance $\varrho T$ (isoperimetry in $\mathbb R^{D_T}$, $D_T\asymp T^2$). What remains is $\sum_C(N(f_T;C^\circ)-M_1)_+$. The count in one cell is $\ge n$ only if a Taylor polynomial of degree $\asymp\sqrt n$ of $f_T$ in the
cell fails to capture its zero set, i.e. if $f_T$ has a nearly critical zero at the level $2^{-c\sqrt n}$ or is of size $2^{c\sqrt n}$ there; in separated cells this has probability $\prod Ce^{-c\sqrt{n_C}}$, which sums to $e^{-cT}$. For components of diameter $\ge\delta/T$ the count in a cell is replaced by the number of zeros on a $\delta$-fine net of arcs of great circles,
where a Taylor polynomial of degree $\asymp n$ is needed, the tails are $\prod Ce^{-cn_C}$, and the sum is $e^{-cT^2}$.

---

## 7. The annulus on the flat torus: P1

$M=\mathbb T^m=\mathbb R^m/2\pi\mathbb Z^m$, $0<\alpha<1$ (everything below also holds for $\alpha=0$). $\Lambda_T=\{k\in\mathbb Z^m:\alpha T\le|k|\le T\}$, $V_T=\operatorname{span}\{\cos k\cdot x,\sin k\cdot x:k\in\Lambda_T\}$, $\mathcal T=\{T\ge1:\Lambda_T\ne\varnothing\}$, $D_T=\#\Lambda_T$, $\sigma_T^2=(2\pi)^{-m}D_T$, $c_\alpha T^m\le D_T\le CT^m$ for $T\ge T_\alpha$.
For $h\in V_T$ write $h=\sum_{\Lambda_T}\hat h_ke^{ik\cdot x}$, $\|h\|^2=(2\pi)^m\sum|\hat h_k|^2$. For a linear functional $L$ on $V_T$ with real values,
$$\operatorname{Var}L[f_T]=(2\pi)^{-m}\sum_{k\in\Lambda_T}|L[e^{ik\cdot}]|^2\tag{7.1}$$
($L$ extended complex-linearly; $(2\pi)^{-m/2}e^{ik\cdot x}$, $k\in\Lambda_T$, is an orthonormal basis of the complexification).

*Cells, (H5).* $s\ge s_*=8$, $T\ge s+6$, $\mathsf K=\lceil2\pi T/s\rceil$, $\ell=2\pi/\mathsf K$. The cells are the $\mathsf K^m$ closed cubes of side $\ell$ of the grid $\ell\mathbb Z^m/2\pi\mathbb Z^m$, with centres $x_C$, $\varphi_C(y)=x_C+y/T$, $a_C=\frac12T\ell$. As $2\pi T/s\le\mathsf K\le(2\pi+1)T/s$, $0.43s\le a_C\le\frac s2$. Since $\frac s2+4<\pi T$, $\varphi_C$ is
an embedding of $O_C$; it is $T^{-1}$ times an isometry on small scales and $d(\varphi_C(y),\varphi_C(y'))\le|y-y'|/T$. The centres are $\ge\ell\ge0.86s/T\ge1/T$ apart, and a ball of radius $D/T$ contains at most $(2D+1)^m$ of them.

*(H1).* The open cubes are disjoint and their complement is the union of the $m\mathsf K$ subtori $\{x_i=\ell j\}$.
**Lemma 7.1.** Let $G\not\equiv0$ be a real trigonometric polynomial on $\mathbb T^d$, $d\ge1$, of degree $\le n$ in each variable, $n\ge1$. Then $b_0(Z(G))\le A_dn^d$, $A_1=2$, $A_d=(4d)^d+dA_{d-1}$.
*Proof* (as [TU-B] Lemma 3.1). $d=1$: at most $2n$ zeros. $d\ge2$: off $Y=\bigcup_j\{x_j=\pi\}$ use $\tau_j=\tan(x_j/2)$, a homeomorphism $\mathbb T^d\setminus Y\to\mathbb R^d$; $\cos x_j=\frac{1-\tau_j^2}{1+\tau_j^2}$, $\sin x_j=\frac{2\tau_j}{1+\tau_j^2}$, so $G\prod_j(1+\tau_j^2)^n$ is a polynomial of degree $\le2dn$, $\not\equiv0$. Components missing $Y$ correspond to
components of its zero set, so there are at most $2dn(4dn-1)^{d-1}\le(4dn)^d$ of them (Milnor). A component meeting $\{x_j=\pi\}\cong\mathbb T^{d-1}$ contains a component of $Z(G|_{x_j=\pi})$; so there are at most $A_{d-1}n^{d-1}$ of them, or at most one if $G|_{x_j=\pi}\equiv0$. $\square$
The restriction of $f\in V_T$ to $\{x_i=\ell j\}\cong\mathbb T^{m-1}$ is a real trigonometric polynomial of degree $\le\lfloor T\rfloor$ in each variable. So at most $A_{m-1}T^{m-1}$ components of $Z(f)$ meet it (one, if the restriction vanishes identically), and at most $m\mathsf KA_{m-1}T^{m-1}\le c_3T^m/s$ components of $Z(f)$ are contained in no open cube. $\square$

*(H3).* $h\in V_T$ is entire on $\mathbb C^m$. By the sub-mean-value property of $|h|^2$ in each variable, $|h(z)|^2\le(T^2/\pi)^m\int_{P(z,1/T)}|h|^2$, and by Parseval $\int_{\mathbb T^m}|h(x+iy)|^2dx=(2\pi)^m\sum|\hat h_k|^2e^{-2k\cdot y}\le e^{2T|y|}\|h\|^2$. Let $x_j=\varphi_{C_j}(y_j)$ be pairwise $\ge1/T$ apart and $(\rho+1)/T<\pi$. The holomorphic
extension of $h_{C_j}$ is $y\mapsto\sigma_T^{-1}h(x_{C_j}+y/T)$, so $\Psi^\rho_{C_j,y_j}[h]^2\le\sigma_T^{-2}(T^2/\pi)^m\int_{P(x_j,(\rho+1)/T)}|h|^2$. Every real point lies in at most $C_m(\rho+1)^m$ of the cubes $\{|x-x_j|_\infty\le(\rho+1)/T\}$, hence
$$\sum_j\Psi^\rho_{C_j,y_j}[h]^2\le\sigma_T^{-2}\Big(\frac{T^2}\pi\Big)^mC_m(\rho+1)^m\Big(\frac{2(\rho+1)}T\Big)^me^{2\sqrt m(\rho+1)}\|h\|^2\le A(\rho)\|h\|^2.$$
By (7.1) $\mathbb E|f_T(x+iy)|^2=(2\pi)^{-m}\sum_{\Lambda_T}e^{-2k\cdot y}\le e^{2T|y|}\sigma_T^2$, and the volume of $P(x_j,(\rho+1)/T)$ is $(\pi(\rho+1)^2/T^2)^m$, so $\mathbb E\Psi^\rho_{C,y_0}[f_T]^2\le(\rho+1)^{2m}e^{2\sqrt m(\rho+1)}$. $\square$

*(H4).* Let $w\in C_c^\infty(\mathbb R^m)$ be radial, $0\le w\le1$, $w\not\equiv0$, supported in the open annulus $\{\alpha<|\xi|<1\}$. By (7.1), the covariance matrix $\Gamma$ of $\big(f_{C_j}(y_j),\nabla f_{C_j}(y_j)\big)_j$ satisfies $\Gamma\succeq\Gamma^w$, where $\Gamma^w$ is obtained by replacing $\mathbf 1_{\Lambda_T}(k)$ by $w(k/T)\le\mathbf 1_{\Lambda_T}(k)$. Its entries are
$\pm(2\pi)^{-m}\sigma_T^{-2}\sum_{k\in\mathbb Z^m}w(k/T)(ik/T)^{\beta}e^{ik\cdot(x_j-x_{j'})}$, $|\beta|\le2$. By Poisson summation the sum equals $T^m\sum_{n\in\mathbb Z^m}W_\beta(T(x_j-x_{j'}+2\pi n))$, $W_\beta(z)=\int w(\xi)(i\xi)^\beta e^{i\xi\cdot z}d\xi$, a Schwartz function; so, representing $x_j-x_{j'}$ in $[-\pi,\pi]^m$, the entries are $\le C(1+Td(x_j,x_{j'}))^{-m-1}$. For
$j=j'$: the entries with $|\beta|=1$ vanish ($w$ is even), those with $\beta=e_p+e_q$, $p\ne q$, vanish ($w$ is invariant under sign changes of coordinates), and the block is $\operatorname{diag}(\mathsf a,\mathsf bI)$ with $\mathsf a\to(2\pi)^{-m}\frac{T^m}{\sigma_T^2}\int w$ and $\mathsf b\to(2\pi)^{-m}\frac{T^m}{m\sigma_T^2}\int w|\xi|^2$ in the sense of ratios
tending to 1; so $\mathsf a,\mathsf b\ge2\lambda_0>0$ for large $T$. The Schur test as in Lemma 6.5 gives (H4) with $\lambda_*=\lambda_0$ and a suitable $D_*$, both independent of $s$. $\square$

*(H2).* Item (19) (§10, I1) with $M=\mathbb T^m$, $V=0$, $0<\alpha<1$: $\mathbb E|N(f_T)/T^m-\nu_\alpha(2\pi)^m|\to0$.

So Theorem G applies with $\nu=\nu_\alpha$: **P1 is VALID**, for every $m\ge2$, with the speeds $T$ and $T^{m/(m-1)}=T^{s_m}$. $\blacksquare$

*What the annulus changes compared with the ball of item (14).* Only three points see the shape of the band: the smooth minorant must be supported in the open annulus, so it vanishes near the frequency $0$ ((H4); the diagonal block stays non-degenerate because $w>0$ on an open set, and a polynomial of degree $\le1$ does not vanish on an open set);
$D_T\asymp T^m$ needs $\alpha<1$; and the mean is taken from item (19) instead of item (14)'s tameness check. The degree bound, the tube integral and the cells are the same as for the ball.

---

## 8. P4: two-sided concentration and nodal domains

Let $M=\mathbb S^m$ ($0\le\alpha<1$) or $\mathbb T^m$ ($0<\alpha<1$), $m\ge2$.

**8.1 The count $N$.** Item (19) (§10, I1): for every $\varepsilon>0$ there are $c>0$, $T_0$ with $\mathbb P\{N(f_T)<(\nu_\alpha\operatorname{vol}(M)-\varepsilon)T^m\}\le e^{-cD_T}$ for $T\ge T_0$, and $D_T\ge c_\alpha T^m\ge c_\alpha T$. With P1–P3,
$$\mathbb P\{|N(f_T)-\nu_\alpha\operatorname{vol}(M)T^m|>\varepsilon T^m\}\le Ce^{-cT}\qquad\text{for all }T\ge1\text{ with non-empty band}.\tag{8.1}$$

**8.2 Regularity.** *For every $T\in\mathcal T$, almost surely $0$ is a regular value of $f_T$.* If $V_T$ consists of constants ($\alpha=0$, $\mathfrak B_T=\{0\}$ on $\mathbb S^m$), $f_T$ is a non-zero constant a.s. and $Z(f_T)=\varnothing$. Otherwise the band contains some $l\ge1$ (resp. some $k\ne0$), and $(f_T(x),\nabla f_T(x))$ has the covariance
$\operatorname{diag}(\sigma_T^2,\mathsf b_TI_m)$ with $\mathsf b_T>0$: on $\mathbb S^m$ by the computation in Lemma 6.5 with $w=1$ on the band, and on $\mathbb T^m$ because $\Lambda_T$ is invariant under sign changes and permutations of the coordinates. So the map $V_T\times M\ni(f,x)\mapsto(f(x),\nabla f(x))$ is a submersion in $f$, and Remark 5.4 applies.

**8.3 The graph.** Let $0$ be a regular value of $f$ and $Z(f)=\Gamma_1\sqcup\dots\sqcup\Gamma_N$. $f$ has opposite signs on the two sides of each $\Gamma_i$, so $\Gamma_i$ is two-sided and borders exactly two different nodal domains. Let $\mathsf G$ be the graph with the nodal domains as vertices and the $\Gamma_i$ as edges. It is finite, and connected because
$M$ is. Hence $\Omega-N=1-b_1(\mathsf G)$. Collapsing each fibre of the tubular neighbourhoods $\Gamma_i\times(-1,1)\to(-1,1)$ and each remaining piece of a domain to a point gives a continuous map $\pi:M\to\mathsf G$. Removing the tubular neighbourhoods from a domain leaves it
non-empty and connected (a deformation retract of the domain). Choose a point in each of these remaining pieces and, for each $i$, an arc that joins the chosen points of the two domains adjacent to $\Gamma_i$, runs through the remaining pieces and crosses the neighbourhood of $\Gamma_i$
once, along a fibre; this gives a map $\iota:\mathsf G\to M$ with $\pi\circ\iota$ homotopic to the identity. So $\pi_*:\pi_1(M)\to\pi_1(\mathsf G)$ is surjective, and $\pi_1(\mathsf G)$ is free of rank $b_1(\mathsf G)$.
- $M=\mathbb S^m$, $m\ge2$: $\pi_1(M)=1$, so $b_1(\mathsf G)=0$ and $\Omega(f_T)=N(f_T)+1$ almost surely.
- $M=\mathbb T^m$: $\pi_1(M)=\mathbb Z^m$ is abelian, so the free group $\pi_1(\mathsf G)$ is abelian, i.e. $b_1(\mathsf G)\le1$ and $N(f_T)\le\Omega(f_T)\le N(f_T)+1$ almost surely.

This is stronger than the claim $N+1-m\le\Omega\le N+1$ of the brief (which follows from $b_1(\mathsf G)\le b_1(M)=m$, and also from the line above since $m\ge1$); $\Omega=N$ occurs, e.g. for $f=\cos x_1$, where $N=\Omega=2$.

**8.4 The count $\Omega$.** $|\Omega-N|\le1$ a.s., so for $T^m\ge2/\varepsilon$, $\{|\Omega(f_T)-\nu_\alpha\operatorname{vol}(M)T^m|>\varepsilon T^m\}\subset\{|N(f_T)-\nu_\alpha\operatorname{vol}(M)T^m|>\frac\varepsilon2T^m\}$ up to a null set, and (8.1) applies; smaller $T$ go into $C$. **P4 is VALID.** $\blacksquare$

---

## 9. Attempts to break the claims

The question of the task: is there a cheap event on which $N(f_T)$ exceeds the mean by $\varepsilon T^m$ with probability larger than $e^{-cT}$?
1. *Unbounded counts.* There are none: the argument of Lemma 6.1 on all of $\mathbb S^m$ (resp. Lemma 7.1 with $d=m$) gives $N(f)\le C_mT^m$ for every $f\in V_T\setminus\{0\}$. So for $\varepsilon\ge C_m$ the probability is $0$, and no single cell can contribute more than $C_mT^m$.
2. *Shifts and re-weighting of the spectrum.* To change $f_T/\sigma_T$ by order one on a positive fraction of the cells one needs a shift $h$ with $\|h\|^2\ge cT^m$ (Lemma 5.1), i.e. cost $e^{-cT^m}$. Making a thin sub-band dominate (its own Nazarov–Sodin constant may be larger than $\nu_\alpha$) requires its coefficients to carry $L^2$ mass $\gtrsim T^m$, or the
   other coefficients to be small, again at cost $e^{-cT^m}$. Proposition 5.2 is the proof that nothing of this kind is cheaper.
3. *Concentration of the excess in few cells.* If $J_0$ cells carry $n=\varepsilon T^m/J_0$ components each, Proposition 4.3 bounds the probability by $\exp(-cJ_0n^{1/m})$ up to the choice of the cells, and $J_0n^{1/m}=\varepsilon^{1/m}TJ_0^{1-1/m}$ is smallest, $\asymp T$, for $J_0=1$. So the only scenario that the proof does not exclude at a faster speed is one cell of size
   $s/T$ containing $\asymp T^m$ components. Heuristically this is far more expensive than $e^{-cT}$: for $D^m$ components in a cell the $\asymp D^m$ Taylor coefficients of order $<D$ must be as small as those of order $D$, which are smaller by factors $\approx j!/D!$, so the cost is about $e^{-cD^{m+1}\log D}$, with $D\asymp T$. I found no scenario of probability
   $\ge e^{-o(T)}$, and none of probability $\ge e^{-o(T^m)}$; the bounds are not claimed to be sharp.
4. *Antipodal points.* For a single degree $f(-x)=\pm f(x)$ and (H4) fails at antipodal pairs. For $\alpha<1$ the band contains both parities, $K_T(x,-x)=\sum_{\mathfrak B_T}(-1)^ld_l/\omega=O(T^{m-1})=O(\sigma_T^2/T)$, and Lemma 6.4 at $d=\pi$ gives $O(T^{-\infty})$ for the smooth part. So antipodal points count as separated points, as used.
5. *Bands with few frequencies* (small $T$, $\alpha$ near 1): only $T<T_0(\alpha,\varepsilon,\delta,m)$ is affected, and this range is absorbed in $C$. The constants degenerate as $\alpha\to1$, $\varepsilon\to0$, $\delta\to0$, as they must: for $\alpha=1$ (windows) $D_T\ll T^m$ and (H3), (H4) fail in this form.
6. *The step where a hidden dependence on $T$ would hurt:* (2.1). A test: for $h=K_T(x_0,\cdot)$ the left side of (6.3) is at least $\sum_jK_T(x_0,x_j)^2$, and $\|h\|^2=K_T(x_0,x_0)\asymp T^m$; the inequality says $\sum_jK_T(x_0,x_j)^2\le CT^{2m}$ although $\sum_j|K_T(x_0,x_j)|/T^m$ is unbounded in $T$. This is consistent with the decay
   $(1+Td)^{-(m+1)/2}$, whose square is summable over $1/T$-separated points. See also the numerics in §12.

---

## 10. Imported results, with their exact hypotheses

**I1. Item (19) of the N095 sheet** (verified; `targets/bandlimited-lower-tail/`: Theorem 3(a) and Proposition I of `constructor_A.md`, W1 and W5 of its blind file, `AUDIT.md`). *Hypotheses:* $(M,g)$ a closed connected Riemannian manifold of dimension $m\ge2$, $V\in C^\infty(M)$ real, $0\le\alpha<1$,
$f_T=\sum\xi_j\varphi_j$ over $\alpha^2T^2\le\lambda_j\le T^2$ ($\lambda_j$, $\varphi_j$ the eigenvalues and a real orthonormal eigenbasis of $-\Delta_g+V$), $\xi_j$ i.i.d. $N(0,1)$; $\nu_\alpha$ the Nazarov–Sodin constant of the field with covariance $\int e^{i\langle x,\xi\rangle}d\hat\rho_\alpha(\xi)$. *Statements used:*
(a) for every $\varepsilon>0$ there are $c>0$, $T_0$ with $\mathbb P\{N(f_T)<(\nu_\alpha\operatorname{vol}_g(M)-\varepsilon)T^m\}\le e^{-cD_T}$, $T\ge T_0$; (b) $\mathbb E|N(f_T)/T^m-\nu_\alpha\operatorname{vol}_g(M)|\to0$ as $T\to\infty$. *Check:* the round $\mathbb S^m$ and the flat $\mathbb T^m$, $m\ge2$, are closed and connected, $V=0$, and ensemble,
normalization and constant are literally those of the brief. (b) rests on [NS16, Theorem 3] for tame ensembles, whose hypotheses are checked in that file from Hörmander's pointwise Weyl law, for all such $M$; for $V=0$ it is also in print ([BW18, (1.6)], in probability [SW19, (1.4)]). *Use:* (b) for (H2) only; (a) for P4 only. No other verified target
is an input of the proofs.

**I2. Milnor** (*On the Betti numbers of real varieties*, Proc. AMS 15 (1964), Theorem 2). If $V\subset\mathbb R^k$ is defined by real polynomial equations of degree $\le D$, $D\ge1$, the sum of the Betti numbers of $V$ is $\le D(2D-1)^{k-1}$. Used for one equation and for $b_0$ (Lemmas 3.3, 6.1, 7.1); $k\ge1$.

**I3. Borell–TIS.** For a centred Gaussian family $(X_\iota)$ on a countable set with $\sup X_\iota<\infty$ a.s.: $\mathbb E\sup X_\iota<\infty$ and $\mathbb P\{\sup X_\iota-\mathbb E\sup X_\iota>u\}\le e^{-u^2/(2\sigma^2)}$, $\sigma^2=\sup\operatorname{Var}X_\iota$, $u>0$. Used in Lemma 4.1 (the family is indexed by a countable dense set of parameters; the supremum is
finite since $V_T$ is finite-dimensional).

**I4. Gaussian isoperimetry** (Borell; Sudakov–Tsirelson). For the standard Gaussian measure $\gamma$ on $\mathbb R^D$ and a Borel set $\mathcal A$ with $\gamma(\mathcal A)\ge\Phi(a)$: $\gamma(\mathcal A_r)\ge\Phi(a+r)$. With $a=0$ and $1-\Phi(r)\le\frac12e^{-r^2/2}$ this is the form used in §5. For $\mathcal A$ measurable for the completed measure apply
it to a Borel subset of the same measure.

**I5. Derivatives of harmonic functions** (Evans, *Partial Differential Equations*, §2.2.3, Theorem 7). $u$ harmonic in $U\subset\mathbb R^N$, $B(x_0,r)\subset U$: $|\partial^\beta u(x_0)|\le\frac{C_k}{r^{N+k}}\|u\|_{L^1(B(x_0,r))}$ for $|\beta|=k$, $C_0=1/\omega_N$, $C_k=(2^{N+1}Nk)^k/\omega_N$.

**I6. Spherical harmonics** (Stein–Weiss, *Introduction to Fourier Analysis on Euclidean Spaces*, Ch. IV §2). $L^2(\mathbb S^m)=\bigoplus H_l$, $\dim H_l=\binom{l+m}m-\binom{l+m-2}m$, $H_l$ is rotation invariant and consists of eigenfunctions of $-\Delta$ with eigenvalue $l(l+m-1)$; the restrictions of polynomials of degree $\le n$ lie in $\bigoplus_{l\le n}H_l$, and conversely.

**I7. Standard analysis:** Cauchy's inequalities and the sub-mean-value property on polydiscs, Poisson summation for $C_c^\infty$ functions, Schur's test, Green's formula, invariance of domain, existence, uniqueness and continuous dependence for $C^1$ vector fields. **I8.** In a compact Hausdorff space the component of a point is the intersection of
the clopen sets containing it.

*How these were checked.* I1: against the text of the constructor file (Theorem 3(a), Proposition I), the blind file (W1, Theorem A) and `AUDIT.md` of that target. I2: against the text of Milnor's paper (Theorem 2; his Betti numbers are ranks of Čech cohomology, and for real algebraic sets, which can be triangulated, the zeroth one is the number of components). The quotation of
[NS16, §1.6.3]: against the arXiv text. I3–I8 are textbook statements quoted from memory; I5 also follows in two lines from the mean value property ($k=1$: $|\partial_iu(x_0)|\le\frac{2N}r\max_{|x-x_0|=r/2}|u|$ and $|u(x)|\le\frac{2^N}{\omega_Nr^N}\|u\|_{L^1(B(x_0,r))}$ there; then induction on $k$ over the radii $r/k$), and only the form $|\partial^\beta u(x_0)|\le(C|\beta|/r)^{|\beta|}r^{-N}\|u\|_{L^1}$ matters.

**What is specific to other ensembles in the verified files, and is not used here.** From item (10): the kernel $(x\cdot y)^n$ and its complexified decay, the white-noise representation and its finite-range cut-off, the antipodal symmetry of the cells, the exponential moments of zeros on arcs. From item (14): stationarity (means by packing translates), the exact Fourier
diagonalization of the tube integral and of the shell, the periodized white noise, and the DFT remarks. *Mechanisms* shared with these files, reproved here in the form needed: the summation lemma (Lemma 3.5), Taylor polynomial plus topological bound plus near-critical grid points plus $\mathbb P(U\cap U')\le(\mathbb P(U)\mathbb P(U'))^{1/2}$ (Proposition 4.3; compare [KU] §7, 12.3, and
Proposition 5.1 of [TU-B]), minimal faces (Lemma 3.4). Controlling the bulk by isoperimetry instead of Hoeffding's inequality was used in the blind file of item (22), §7, which I had read; the version here compares the counts globally (Lemma 3.2), so that no collar or frame term appears. ([KU] = `targets/kostlan-upper-tail/constructor_A.md`,
[TU-B] = `targets/trig-upper-tail/blind_reconstruction_A.md`.)

---

## 11. P5: literature

**Verdict: VALID as far as the searches reach.** No published exponential (or stretched-exponential) upper-tail bound at the level of the mean was found for the nodal component count of band-limited ensembles with $0\le\alpha<1$ on $\mathbb S^m$ or with $0<\alpha<1$ on $\mathbb T^m$, $m\ge2$. As a negative statement this can only be tested, not proved.

*The quotation.* [NS16, §1.6.3] (arXiv:1507.02017, pp. 14–15; read in my own download): "The exponential concentration of $N(f_L)/L^2$ is interesting since this model has slowly decaying correlations. We were unable to prove the exponential concentration for other ensembles considered here. The difficulty is caused by the small components, which do not exist
when $f_L$ is an eigenfunction of the Laplacian." So the second half of P5 is correct: concentration is recorded there as not proved for the other ensembles, i.e. those that do not consist of eigenfunctions. ("Considered here" refers to the examples of that paper, the trigonometric ensemble with a cube cutoff, §2.1, and Kostlan's ensemble, §2.2, and to its Theorem 3 in general; the band-limited ensembles are not named in §1.6.3, but §2 cites Sarnak–Wigman for further examples.)

*Searches* (2026-12-21, 12:50–12:55 PT). arXiv API, 32 abstract, full-record and author queries, among them: band-limited ∧ nodal; "nodal components" ∧ concentration; "nodal domains" ∧ "exponential concentration"; nodal ∧ "upper tail" (0 hits); nodal ∧ "large deviation"; "number of nodal" ∧ deviation; "spherical harmonics" ∧ "nodal domains" ∧ random;
"random waves" ∧ concentration ∧ nodal; "Nazarov-Sodin"; "trigonometric polynomials" ∧ nodal ∧ random; excursion ∧ components ∧ Gaussian ∧ concentration; "Gaussian ensembles" ∧ nodal; "Riemannian random waves" ∧ nodal; author queries for Muirhead, Wigman, McAuley, Priya, Beliaev, Sodin. Three web searches (band-limited functions on the sphere, upper tail, 2026; large deviations
of nodal counts for non-eigenfunction ensembles; trigonometric polynomials with frequencies in an annulus).

*Closest results.*
- Exponential concentration of the count, both tails: eigenfunction ensembles only — spherical harmonics of one degree on $\mathbb S^2$ (Nazarov–Sodin, arXiv:0706.2409), arithmetic random waves (Rozenshein, arXiv:1604.00638), and both on balls slightly larger than the wavelength, with the planar monochromatic wave (Lakshmi Priya, arXiv:2012.10302). They use the absence of small components.
- Band-limited ensembles: law of large numbers and distribution results without rates (Sarnak–Wigman, arXiv:1510.08500; Beliaev–Wigman, arXiv:1606.05766; arXiv:1910.10784); the nodal *length* (arXiv:2302.01156) and *volume* (arXiv:2102.11689, 2607.09946), not the count. Beliaev–Muirhead–Wigman (arXiv:1901.09000, §2.1.3) state that even the lower concentration property is not known for the limit field and
  believe it for the ensembles.
- Muirhead–Wigman (arXiv:2406.09659, Theorems 1.4–1.5): for the band-limited ensembles on $\mathbb S^2$, $\alpha\in[0,1)$, the *area of the giant component* of $\{f\le t\}$, $t>0$, concentrates with probability of failure $<\exp(-c\ell^{1-\delta})$. This is a different functional and a level $t\ne0$; the number of components is not treated. Their finite-range approximation (their §3) is not needed here.
- General fields: lower-tail bounds only (Rivera–Vanneuville, arXiv:1711.05009; Beliaev–Muirhead–Rivera, arXiv:1811.08169) and super-polynomial two-sided bounds for stationary fields on $\mathbb R^d$ with fast covariance decay (McAuley, arXiv:2601.04002, Corollary 2.5), which exclude the limit field of the bands, whose covariance decays like $|x|^{-(m+1)/2}$. McAuley's introduction (January 2026)
  records that the known concentration results "rely heavily on specific properties of Laplace eigenfunctions".
- One variable: roots of random trigonometric polynomials (Nguyen–Zeitouni, arXiv:1912.12051), $m=1$ only.

*Scope of the novelty.* The ball ensemble on $\mathbb T^m$ ($\alpha=0$) is item (14) of the sheet; P1–P3 are the statements for the sphere and for the annulus. *Limits of the check:* abstracts and the listed texts only; no search of journals that are not indexed on the arXiv.

---

## 12. Numerics (evidence only)

`code_blind_A/checks_s2.py` (output `checks_s2_out.txt`; 2 threads, `nice -n 10`, 80 s), all on $\mathbb S^2$.
1. *Inequality (6.3).* Largest eigenvalue of the Gram matrix of $f_T/\sigma_T$ at a $1/T$-separated set covering $\mathbb S^2$: $8.36,\,8.38,\,8.38$ for $T=6,12,24$ ($\alpha=0$; up to 4825 points), and $11.16,\,11.18,\,11.17$ for $\alpha=\frac12$; at complex points $x_j+w_j$, $|w_j|=1/T$: $19.8,\,20.3,\,21.2$ ($\alpha=0$) and $25.4,\,27.4,\,28.9$ ($\alpha=\frac12$) for random $w_j$. For $w_j=x_j/T$ (`checks_s2_radial.py`) the values are $39,\,49,\,55$ ($\alpha=0$), i.e. $8.38\,(1+\frac1T)^{2l_{\max}}$, which increases to the finite limit $8.38\,e^2\approx62$: this is the factor
   $(1+r)^{2T+m}$ of Lemma 6.2, bounded in $T$. In the same range the maximal absolute row sum of the covariance grows:
   $28.0,\,41.5,\,60.7$ for $\alpha=0$ (like $T^{1/2}$, as expected from the decay $(1+Td)^{-3/2}$). This is the reason for replacing row sums by (6.3).
2. *(H4), with antipodal pairs.* Smallest eigenvalue of the covariance of $(f,T^{-1}\nabla f)/\sigma_T$ at $D/T$-separated points of $\mathbb S^2$ together with their antipodes: $0$ for $D=5$ (more functionals than dimensions), then $0.085,\,0.13,\,0.17$ for $D=7,9,12$ ($\alpha=0$) and $0.024,\,0.14,\,0.21$ ($\alpha=\frac12$), the same for $T=20$ and $T=40$.
3. *Lemma 6.1.* On great circles through the poles at most $30$ (resp. $32$) sign changes were seen for $T=20$, below $2T=40$.
4. *Counts.* Monte Carlo of $N(f_T)$: $N/T^2\approx0.053,\,0.043,\,0.040$ for $T=10,20,30$ ($\alpha=0$; 4000, 3000, 1500 samples) and $0.047,\,0.035,\,0.032$ ($\alpha=\frac12$); the standard deviation is $\approx0.18\,T$ and $0.16\,T$; the frequency of $N>1.15\,\mathbb EN$ decreases from $0.25$ to $0.17$ and from $0.29$ to $0.16$. These sizes are in the Gaussian range and do not test the exponential
   tail. `validate_counter.py` checks the counter: single degrees $20,30,40$ give $N/l^2=0.071,0.065,0.064$ (known limit about $0.06$), and refining the grid does not change the band counts.
5. *The annulus on $\mathbb T^2$* (`checks_t2_annulus.py`, output `checks_t2_annulus_out.txt`, 12 s). For $\alpha=\frac12$ the constant of (2.1) at $1/T$-separated points is $15.6,\,16.9,\,16.6$ for $T=6,12,24$ (complex points: $41.9,\,43.8,\,43.9$), while the row sums of the covariance are $77,\,126,\,179$; for $\alpha=0.8$: $31,\,38,\,35$ against $154,\,286,\,398$.
   The smallest eigenvalue in (H4) for random $D/T$-separated sets is, for $T=15$ and $T=30$: $\alpha=\frac12$: $0.12,\,0.15$ ($D=9$), $0.21,\,0.20$ ($D=12$), $0.25,\,0.24$ ($D=16$); $\alpha=0.8$: $0.01,\,0.02$ ($D=9$), $0.12,\,0.08$ ($D=12$), $0.23,\,0.20$ ($D=16$). For square grids a larger $D$ is needed (aliasing), e.g. $D=16$ for $\alpha=0.8$. This is
   consistent with a separation $D_*$ that does not depend on $T$ and grows as the annulus becomes thinner. At most $22$ (resp. $26$) zeros were seen on circles $x_1=\text{const}$ for $T=15$, bound $30$.

---

## 13. Comparison with items (10) and (14), and the weakest points

**What the sphere and the annulus change.**

| Step | item (10), Kostlan | item (14), torus ball/cube | here |
|---|---|---|---|
| bulk of the cells | finite-range white noise, Hoeffding | Poisson-periodized white noise plus shell, Hoeffding | Gaussian isoperimetry from the law of large numbers, global comparison (Lemma 3.2, Prop. 5.2) |
| few bad cells | Lemma N, Hoeffding, Borell–TIS | shell and remainder estimates | isoperimetry and a one-cell bound (Prop. 5.3) |
| complex suprema | covariance row sums of $(z\cdot\bar w)^n$ | tube integral, diagonal in Fourier | harmonic extension, (6.3), duality (Lemma 4.1); torus: tube integral |
| joint densities | exact kernel, Gershgorin | smooth minorant, Poisson | smooth minorant, finite propagation speed up to the antipode (Lemmas 6.3–6.5); torus: Poisson with the minorant inside the annulus |
| cell boundaries | zeros on arcs, recursion over faces | same, or deterministic ([TU-B]) | deterministic: great subspheres and the degree (Lemma 6.1) |
| means | [NS16] plus a frame bound | packing of translates | none needed beyond the law of large numbers |
| box counts | refined Bézout | refined Bézout, or Milnor | Milnor (Lemma 3.3, Prop. 4.3) |

**Corrections to the statements.** None is needed. Two remarks: on $\mathbb T^m$ the bound of P4 can be sharpened to $N\le\Omega\le N+1$ (§8.3); and $s_m=m/(m-1)$ also for $m=2$. In P1–P3 "for all $T\ge1$" costs only a larger $C$, since $T_0$ does not depend on $T$ and probabilities are $\le1$.

**Weakest points, for an auditor.**
1. (H2) is imported from item (19) (Proposition I there), i.e. ultimately from [NS16, Theorem 3]; the lower tail in P4 is item (19) itself. Everything else is proved here from textbook facts.
2. Lemma 3.1: the identification of the component of $\{|u|<\mu\}$ with the flow tube, and Lemma 3.2, which makes the comparison global. If this failed, the bulk bound would need a collar term as in the other files.
3. Lemma 6.2(ii) and the duality in Lemma 4.1: the constant must not depend on $T$. The two places where $T$ enters are $r^{1-N}$ and $(1+r)^{2T+m}$ with $r\asymp1/T$.
4. Lemma 6.4: the splitting of $\hat w$ at $R_0=\frac12Td$, uniformly in $R_0\ge1$, and the use of finite propagation speed for smooth kernels.
5. Proposition 4.3: the balance $t=2^{D/(4(k+1))}$, $\mu\asymp2^{-D}t$, the separation $D_J$ of the centres versus the grid points, and the majorants $N^*_\sigma$, which replace a discussion of measurability.
6. Order of the parameters in §5.5: $s$ is fixed by the deterministic constant $c_3$ alone; $D_J$, $C_J$, $c_J$, $p$ depend on $s$; $M_1$ on these; $\delta'$ on $M_1$; $\mu$ on $\delta'$ and $s$; the radii of the isoperimetric step on $\mu,M_1,s$; $T_0$ last.
7. The upper tail at the speed $T^m$ is not proved: it would follow from joint exponential tails $\prod Ce^{-cn}$ in Proposition 4.3 for $k=m$ (for $N^{\ge\delta}$: for $2\le k\le m-1$), the analogue of the open Lemma U.

**Comparison with the constructor.** Not possible under the brief: no file of the constructor or of an audit of this target was opened.

## Progress log (PT, 2026-12-21)
- 12:33 started: brief, roles, sheet, verified files. 12:43 route fixed (Theorem G with five hypotheses).
- 12:46 §§2–5 saved; 12:49 §§6–9 saved; 12:50–12:55 literature searches; 12:53–12:55 numerics on $\mathbb S^2$; 12:57 §§10–13 saved.
- 12:57–13:04 line-by-line check of the whole file by myself (stray line-number prefixes from the editor removed, numbering of §§5–6 cleaned, the base points in §8.3 specified, the paragraph on $\mathbb S^2$, the torus numerics and the check at deterministic complex points added; no mathematical step changed).
