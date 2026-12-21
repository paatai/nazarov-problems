Curated by Paata Ivanisvili.

# Blind reconstruction A — target `kostlan-variance-limit` (problem N094), LEVEL 1

Started 2026-12-21 06:52 PT. Level-1 reconstruction: I was given only the hypotheses and claimed conclusions H1–H5
(`blind_statements_A.md`). I have not opened `constructor_A.md`, any `audit_*` file, `code_audit_A/` or `AUDIT.md` of this folder,
nor any forbidden folder or planning note, nor the git history of any of them. Every argument below is my own unless it is
explicitly cited; cited inputs are listed with hypotheses and exact references in §1.

## Reading record (every file opened, in order)

Repository files:
1. `targets/kostlan-variance-limit/blind_statements_A.md` (the brief; read twice)
2. `targets/ROLES.md`
3. `problems/N094-variance-of-the-total-number-of-nodal-components/problem.tex`
4. `problems/N096-order-of-growth-of-var-n-f-n-bogomolny-schmit-n/problem.tex`
5. `targets/kostlan-variance/AUDIT.md` (allowed verified folder)
6. `targets/kostlan-variance/constructor_A.md` (allowed verified folder): lines 1–~510 at 06:5x–07:0x PT, and again lines 36–79 and
   340–484 at about 07:16 PT (statements of Theorem B, Lemma 5.1, Prop. 5.2, Lemmas 5.3′, 5.4′, 6.1–6.4, §7).
7. At about 07:36 PT, for the numerics comparison in §9 only: a text search for the reported Monte Carlo values over the allowed verified
   folder `targets/kostlan-variance/`, which displayed single matching lines of its `AUDIT.md`, `constructor_A.md`, `blind_reconstruction_A.md`,
   `audit_hostile_A.md` and of run logs in its `code_A/` and `code_blind_A/`; then `targets/kostlan-variance/AUDIT.md` lines 85–90 again, and
   item 3 lines 290–305 again.

(Directory listings only, no file contents: `targets/kostlan-variance-limit/`, and the five allowed verified folders
`targets/kostlan-variance/`, `targets/kostlan-variance-lower/`, `targets/trig-variance/`, `targets/nodal-concentration/`,
`targets/nodal-variance/`.)

Third-party sources (downloaded to `/tmp/lit/` only, never into the repository; read by `grep` and by reading the cited statements):
- [BMM24] D. Beliaev, M. McAuley, S. Muirhead, *A central limit theorem for the number of excursion set components of Gaussian fields*,
  arXiv:2205.09085 v2 (TeX source), Ann. Probab. (2024), doi 10.1214/23-AOP1672. Read: Assumption 1.1, Theorems 1.2, 1.3, definition of
  $N_\star(R,\ell)$.
- [BMM25] D. Beliaev, M. McAuley, S. Muirhead, *A covariance formula for the number of excursion set components of Gaussian fields and
  applications*, arXiv:2303.07823 v2 (TeX source), Ann. Inst. H. Poincaré Probab. Statist. 61(1) (2025) 713–745, doi 10.1214/23-AIHP1430.
  Read: Assumption 1, Theorems 1–3, Lemmas 1–3 (§ "stability"), Definition 1, § "Asymptotic formula" (lemma `l:asymptotic`, the
  definition of $\hat I^{\pm\pm}_t$, proof of Theorem 3).
- [McA26] M. McAuley, *Limit theorems for non-local functionals of smooth Gaussian fields via quasi-association*, arXiv:2601.04002 v2
  (TeX source). Read: definitions of the pivotal measure and stabilised derivative, Theorem 2.3. (In the end used only as a cross-check;
  the published [BMM25, Thm 3] suffices.)
- [Sev] F. Severo, *Uniqueness of unbounded component for level sets of smooth Gaussian fields*, arXiv:2208.04340 v2 (TeX source).
  Read: Theorem 1.1, Corollary 1.2 and their hypotheses.
- [BG17] V. Beffara, D. Gayet, *Percolation of random nodal lines*, arXiv:1605.08605 v2 (TeX source), Publ. Math. IHÉS 126 (2017).
  Read: Theorem 1.1, Theorem 1.3, Corollary 1.4 (numbering of the arXiv v2 source: theorem, remark and corollary share one counter).
- arXiv API abstract searches for §6 (H5); abstracts read: 1404.5349, 2006.07730, 2512.17076, 2604.18350, 2406.09659, 2303.07823,
  2601.04002.

---

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| H4(a) $N(\mathbb S^m)=2N(\mathbb{RP}^m)-N_{self}$ | **VALID** (own proof) | §2.1 |
| H4(b) $n$ odd $\Rightarrow N_{self}=1$; $m=2$, $n$ even $\Rightarrow N_{self}=0$ | **VALID** (own proof) | §2.2 |
| H4(c) $m\ge3$, even $n\ge4$ $\Rightarrow\mathbb P(N_{self}(f_n)\ge2)>0$ | **VALID** (explicit example + openness) | §2.3 |
| H1 $n^{-m/2}\operatorname{Var}N(f_n)\to2|\mathbb S^m|\sigma^2_{BF}(m)$, every $m\ge2$ | **VALID** (own proof, using verified inputs and published results listed in §1) | §3 |
| H2 limit $>0$; nodal domains have the same limit | **VALID** (from H1, [BMM24, Thm 1.3], verified Cor. 2) | §4 |
| H3 $\mathbb{RP}^m$ version for $m=2$ (all $n$) and odd $n$ (all $m$) | **VALID** (from H1 and H4(a),(b)) | §5 |
| H5 novelty | **NEW AS FAR AS WE CAN TELL** (searches in §6) | §6 |

Weakest points (details in §8): the Palm transfer lemma (§3.5, my own argument: it transfers Severo's uniqueness and
Beffara–Gayet's non-percolation from the BF field to the two-point Palm field), and the routine-but-unwritten-in-full
isotopy/Morse-chart details in §3.4.

---

## 1. Notation and inputs

**Model.** $f_n(u)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha u^\alpha$ on $\mathbb S^m$, $\xi_\alpha$ i.i.d. $N(0,1)$; $\mathbb E f_n(u)f_n(v)=(u\cdot v)^n$.
As in the verified file, work on $\mathbf M:=\sqrt n\,\mathbb S^m$ with $X(p):=f_n(p/\sqrt n)$, so $K(p,q):=\mathbb EX(p)X(q)=\cos^n(\rho/\sqrt n)$,
$\rho=d(p,q)$, $|\mathbf M|=|\mathbb S^m|n^{m/2}$. $U_X(p)=(X(p),\nabla X(p))\in\mathbb R^{m+1}$ (orthonormal frame) has covariance $A=I$ (verified F1).
$X^t:=tX+\sqrt{1-t^2}\tilde X$ with $\tilde X$ an independent copy. $N=N(f_n)$ = number of components of $Z(f_n)\subset\mathbb S^m$.

**BF.** $F$ = centred stationary Gaussian field on $\mathbb R^m$ with $K_{BF}(x)=e^{-|x|^2/2}$; $F^t:=tF+\sqrt{1-t^2}\tilde F$.
$N_{BF}(\Lambda_R)$ = number of components of $\{F=0\}$ contained in the cube $\Lambda_R$ (meeting it but not its boundary), the convention
of [BMM24], [BMM25]; $\sigma^2_{BF}(m):=\lim_R\operatorname{Var}N_{BF}(\Lambda_R)/\operatorname{vol}\Lambda_R$.

**Inputs used (hypotheses checked for BF or Kostlan, exact references).**

- (V) Verified file `targets/kostlan-variance/constructor_A.md` (VERIFIED per `targets/kostlan-variance/AUDIT.md`), for $m\ge2$, $n\ge3$:
  - Theorem B: $H^{D-1}(\Delta_{sing})=0$; $DN=J\,\mathbf v\,H^{D-1}\llcorner\Delta_{reg}$ with $\mathbf v(\xi)=Y(p(\xi))$, $J(\xi)\in\mathbb Z$,
    $|J|\le2$, the jump of $N$ across $\Delta_{reg}$ in direction $\mathbf v$, $J\mathbf v$ independent of the choice $p(\xi)\in C_0(\xi)=\{\pm p(\xi)\}$;
    $\operatorname{Var}N=\int_0^1\Phi'(t)dt$, $\Phi'(t)=\iint_{\Delta_{reg}^2}J(\xi)J(\eta)K(p(\xi),p(\eta))\gamma_t(\xi,\eta)\,dH^{D-1}dH^{D-1}$.
  - Lemma 3.2 (★) (area formula, Jacobian $|\det H|$), Lemma 5.1 (Gaussian disintegration on $\ker T$), Prop. 5.2 and its proof (two-point
    formula, constant $\frac14$), Lemma 5.3′ (conditional Hessian factor $\le c^H_m$), Lemma 5.4′ and its proof
    ($\det\Sigma_t=\prod_i(1-t^2+t^2\sigma_i)$, pointwise bounds on $[0,\frac12]$ and $[\frac12,1)$), Lemmas 6.1–6.4 ($\sigma_2(S)\ge\rho^2/6$
    for $\rho\le\sqrt{2/7}$, $\sigma_2(S)\ge c_*$ for $\sqrt{2/7}\le\rho\le\pi\sqrt n/2$; spectrum symmetric under $\rho\mapsto\pi\sqrt n-\rho$),
    Lemma 3.5′ (jump lemma: $J$ is computed from the local Morse resolution at $\pm p$ and the unchanged part of the zero set), and
    Corollary 2 / §8.1 (nodal domains $=N+1$ a.s.), Lemma 3.1(a) (0 is a.s. a regular value).
- [BMM25] Assumption 1 (f is $C^3$; $\max_{|\alpha|\le2}|\partial^\alpha K|\to0$; spectral support contains an open set — all true for BF).
  - Lemma 2 ("change near critical points"): for $g\in C^2$ with a non-degenerate critical point at $x$ at level $\ell$ and a box $B$, there is a
    unique $(k,k')$, $|k-k'|\le1$, with $N_\star(B,g-\delta h,\ell)=k$, $N_\star(B,g+\delta h,\ell)=k'$ for every small neighbourhood $W\ni x$,
    every $h\in C^2_c(W)$ with $h(x)>0$ and every small $\delta>0$.
  - Lemma 3 ("asymptotic topological stabilisation") and the lemma labelled `l:asymptotic` in § "Asymptotic formula" (for $K\in L^1$, a.s. for
    the two-point conditioned pair $(f,f^t\mid f(x)=f^t(y)=\ell,\nabla f(x)=\nabla f^t(y)=0)$ the pivotal signs $\Delta^t_x,\Delta^t_y\in\{+,-,0\}$
    are the same for all boxes containing $x+\Lambda_{r_x}$, $y+\Lambda_{r_y}$).
  - Theorem 3: if $K\in L^1$ then $\operatorname{Var}N_\star(R)=\sigma^2R^d+o(R^d)$ ($\Lambda_R=[-R/2,R/2]^d$) with
    $$\sigma^2=\int_0^1\!\!\int_{\mathbb R^d}K(x)\big(\hat I^{++}_t+\hat I^{--}_t-\hat I^{+-}_t-\hat I^{-+}_t\big)(0,x)\,dx\,dt,\qquad
    \hat I^{\pm\pm}_t(x,y)=\hat\varphi_t(x,y)\,\hat{\mathbb E}\big[|\det\nabla^2f(x)||\det\nabla^2f^t(y)|\mathbf 1_{(\Delta^t_x,\Delta^t_y)=(\pm,\pm)}\big],$$
    $\hat\varphi_t(x,y)$ = density of $(f(x),f^t(y),\nabla f(x),\nabla f^t(y))$ at $(\ell,\ell,0,0)$, $\hat{\mathbb E}$ = expectation under that conditioning.
    Equivalently (signs as numbers $\pm1,0$): $\sigma^2=\int_0^1\int K(x)\hat\varphi_t(0,x)\hat{\mathbb E}[|\det\nabla^2f(0)||\det\nabla^2f^t(x)|\Delta^t_0\Delta^t_x]dxdt$.
- [BMM24] Assumption 1.1 ($f=q*W$, $q\ne0$, $\partial^\alpha q\in L^1\cap C$ for $|\alpha|\le4$, $K\in C^{10}$, $\max_{|\alpha|\le2}|\partial^\alpha q(x)|\le c|x|^{-\beta}$,
  $\beta>9d$; BF satisfies it with Gaussian $q$), Theorem 1.2 (existence of $\sigma^2_\star(\ell)=\lim\operatorname{Var}N_\star/\operatorname{Vol}$), Theorem 1.3
  (if moreover $\int q>0$ then $\sigma_\star(\ell)>0$; true for BF, $q>0$). Both for $\star=\mathrm{LS}$, $\ell=0$.
- [Sev] Corollary 1.2: for a centred stationary Gaussian field on $\mathbb R^d$, $d\ge2$ (the statement is used for $d\ge3$), with covariance
  $\kappa\in C^8$, $(f(0),\nabla f(0))$ non-degenerate, and spectral measure with a density bounded below near $0$ ("tame spectrum" / the
  hypotheses of Theorem 1.1), for every $\ell$ the level set $\{f=\ell\}$ has at most one unbounded component a.s. BF satisfies all hypotheses
  ([Sev, Remark 1.3] says so explicitly). The arXiv metadata gives no journal reference; I could not check a journal version (the
  OpenAlex and Crossref APIs were rate-limited at about 07:38 PT), so I cite arXiv v2.
- [BG17] Corollary 1.4 (arXiv v2 numbering): for the planar BF field, a.s. none of $f^{-1}(0)$, $f^{-1}(\mathbb R_+^*)$, $f^{-1}(\mathbb R_-^*)$ has an
  unbounded connected component. (For nodal lines this is due to K. S. Alexander, *Boundedness of level lines for two-dimensional random
  fields*, Ann. Probab. 24 (1996) 1653–1674, as [BG17] note right before the corollary.)
- Standard tools: Gaussian regression (conditioning); Bulinskaya's lemma; Borell–TIS; Borel–Cantelli; Jordan–Brouwer separation, Schoenflies,
  Brouwer fixed point; Ehresmann/Thom isotopy for regular level sets (with boundary, as in verified Lemma 3.5′.E); Skorokhod representation.

---

## 2. H4 — antipodal bookkeeping (VALID)

Let $f$ be real homogeneous of degree $n\ge1$ on $\mathbb R^{m+1}$, $m\ge2$, with $0$ a regular value of $f|_{\mathbb S^m}$; $Z:=Z(f)\cap\mathbb S^m$,
$a(u)=-u$, $\pi:\mathbb S^m\to\mathbb{RP}^m$. Since $f(-u)=(-1)^nf(u)$, $aZ=Z$ and $a$ permutes the components of $Z$ (a homeomorphism maps
components onto components).

### 2.1 H4(a)
Orbits of $a$ on $\pi_0(Z)$ are singletons $\{C\}$, $aC=C$ ($N_{self}$ of them), or pairs $\{C,aC\}$, $aC\ne C$ (say $N_{pair}$ of them), so
$N(\mathbb S^m)=N_{self}+2N_{pair}$. The zero set in $\mathbb{RP}^m$ is $\pi(Z)$. For each orbit $O$, $\pi(\bigcup O)$ is compact and connected
(continuous image of the connected set $C$, since $\pi(aC)=\pi(C)$). Distinct orbits have disjoint images: if $\pi(x)=\pi(x')$ with $x\in C$,
$x'\in C'$ then $x'=\pm x$, so $C'\in\{C,aC\}$. Hence $\pi(Z)$ is a finite disjoint union of compact connected sets indexed by orbits; each is
closed, hence also open in $\pi(Z)$, so these are exactly its components. So $N(\mathbb{RP}^m)=N_{self}+N_{pair}$ and
$N(\mathbb S^m)=2N(\mathbb{RP}^m)-N_{self}$. $\square$

### 2.2 H4(b)
**Dual tree.** Each component $C$ of $Z$ is a compact connected smooth hypersurface of $\mathbb S^m$, so (Jordan–Brouwer) $\mathbb S^m\setminus C$ has
exactly two components $U_C,V_C$, and the two local sides of $C$ (in a tubular neighbourhood) lie in $U_C$ and $V_C$ respectively. Let $T$ be
the graph whose vertices are the nodal domains (components of $\mathbb S^m\setminus Z$) and whose edges are the components $C$ of $Z$, $C$ joining
the domain on its $U_C$-side to the domain on its $V_C$-side (two distinct domains, since they lie in different components of
$\mathbb S^m\setminus C$). $T$ is connected ($\mathbb S^m$ is connected and every component of $Z$ is adjacent to domains on both sides). Every edge
$C$ is a bridge: every other component $C'$ is connected and disjoint from $C$, so $C'$ and both of its adjacent domains lie in $U_C$, or all
lie in $V_C$; thus no other edge joins a domain in $U_C$ to one in $V_C$. A connected graph in which every edge is a bridge is a tree.
(This also reproves #domains $=N+1$.) The antipodal map induces an automorphism $\alpha$ of $T$ with $\alpha^2=\mathrm{id}$ (it maps $Z$ to $Z$ and
domains to domains, preserving adjacency), and $C$ is self-antipodal iff the edge $C$ is fixed by $\alpha$.

**$n$ odd.** Then $f(-u)=-f(u)$. No domain is fixed: $f$ has a constant sign $s$ on a domain $D$, and sign $-s$ on $aD$, so $aD\ne D$.
*Claim: an involution $\alpha$ of a finite tree with no fixed vertex fixes exactly one edge.* Existence: the centre of a finite tree (vertices
of minimal eccentricity) is one vertex or one edge, and it is invariant under every automorphism; no vertex is fixed, so the centre is an edge
and it is fixed. Uniqueness: realize $T$ as a metric tree (edges of length 1); $\alpha$ is an isometric involution. Its fixed-point set is
convex: if $x,y$ are fixed, $\alpha$ maps the unique geodesic $[x,y]$ onto itself and, being an isometry fixing $x$, fixes it pointwise. If
two distinct edges $e_1,e_2$ were fixed, their midpoints would be fixed, and the geodesic between the midpoints passes through an endpoint of
$e_1$, a vertex, which would then be fixed — contradiction. Hence $N_{self}=1$ for every such $f$ with $n$ odd, every $m\ge2$.

**$m=2$, $n$ even.** Then $f(-u)=f(u)$. Let $C$ be a component with $aC=C$. $C$ is a smooth Jordan curve in $\mathbb S^2$; $\mathbb S^2\setminus C=U\sqcup V$
with $\bar U,\bar V$ closed discs (Schoenflies). $a$ permutes $\{U,V\}$. If $aU=U$ then $a|_{\bar U}$ is a continuous self-map of a closed disc with
no fixed point, contradicting Brouwer. So $aU=V$. Since $\nabla_{\mathbb S^2}f\ne0$ on $C$, $f$ has one sign $s$ on the $U$-side of $C$ near $C$ and the
opposite sign on the $V$-side. But $a$ maps points of $U$ near $C$ to points of $V$ near $C$ and $f\circ a=f$ — contradiction. Hence $N_{self}=0$. $\square$

(For $m\ge3$ and $n$ even the second argument fails because $\mathbb S^m\setminus C$ need not consist of balls; §2.3 shows that it really fails.)

### 2.3 H4(c)
Let $m\ge3$, $n=2k\ge4$, $u=(u',u'')\in\mathbb R^2\times\mathbb R^{m-1}$, $q(u):=|u'|^2-|u''|^2$, and
$$g(u):=\big(q(u)+\tfrac12|u|^2\big)\big(q(u)-\tfrac12|u|^2\big)\,|u|^{2(k-2)},$$
a real form of degree $n$. On $\mathbb S^m$, $q=2|u'|^2-1$, so $Z(g)\cap\mathbb S^m=\{|u'|^2=\frac14\}\sqcup\{|u'|^2=\frac34\}$. Each piece is
$\{|u'|=r,\ |u''|=\sqrt{1-r^2}\}\cong\mathbb S^1\times\mathbb S^{m-2}$, connected because $m-2\ge1$, and invariant under $a$; so each is a
self-antipodal component and $N_{self}(g)=2$. Regularity: on $\{q=\mp\frac12\}$ the spherical gradient of $g$ is $(\mp1)\nabla_{\mathbb S}q$
(up to the factor $|u|^{2(k-2)}=1$), and $\nabla_{\mathbb S}q=0$ only where $u'=0$ or $u''=0$, i.e. $q=\pm1$. So $0$ is a regular value.

*Openness.* Let $h$ be any form of degree $n$ with $0$ regular on $\mathbb S^m$, with components $C_1,\dots,C_N$. Take $\varepsilon>0$ so that the
metric tubes $T_j=\{x\in\mathbb S^m:d(x,C_j)<\varepsilon\}$ are disjoint normal tubes and $|h|\ge c>0$ off $\bigcup T_j$. For $h'$ of degree $n$ with
$\|h'-h\|_{C^1(\mathbb S^m)}<\delta$ (small), $Z(h')\subset\bigcup_jT_j$ and $Z(h')\cap T_j$ is a normal graph over $C_j$, hence one component. As $a$ is an
isometry with $aC_j=C_{j'}$, $aT_j=T_{j'}$; since $aZ(h')=Z(h')$, $a(Z(h')\cap T_j)=Z(h')\cap T_{j'}$. So $N_{self}(h')=N_{self}(h)$: $N_{self}$ is
locally constant on the open set of forms with $0$ regular. The law of $f_n$ is a non-degenerate Gaussian measure on the space of forms of
degree $n$ ($\xi\mapsto f_\xi$ is a linear isomorphism), so it charges the open neighbourhood of $g$ on which $N_{self}\ge2$:
$\mathbb P(N_{self}(f_n)\ge2)>0$ for every $m\ge3$ and every even $n\ge4$. $\square$

(With $\prod_{j=1}^{k}(q-a_j|u|^2)$, distinct $a_j\in(-1,1)$, one gets $N_{self}=k=n/2$ with positive probability.)

---

## 3. H1 (VALID)

**Theorem (H1).** For every $m\ge2$, $\ n^{-m/2}\operatorname{Var}N(f_n)\to2|\mathbb S^m|\,\sigma^2_{BF}(m)$ as $n\to\infty$ (all $n$, no parity restriction).

Plan: (3.1) keep the signs in the verified two-point formula; (3.2) fold by rotations and the antipodal map; (3.3) dominate uniformly in $n$
with the verified bounds; (3.4) identify the pointwise limit of the integrand with four times the BMM25 integrand (jump localization);
(3.5) prove the witness property needed in 3.4 (Palm transfer of Severo / Beffara–Gayet); (3.6) conclude.

### 3.1 Signed two-point formula
For $\xi\in\Delta_{reg}$ with $C_0(\xi)=\{\pm p\}$ write $J_p(\xi)$ for the jump of $N$ across $\Delta_{reg}$ at $\xi$ in the direction $Y(p)$, i.e. $J(\xi)$ of
Theorem B computed with the choice $p(\xi)=p$. Since $J\mathbf v$ does not depend on the choice and $Y(-p)=(-1)^nY(p)$ (F3),
$J_{-p}(\xi)=(-1)^nJ_p(\xi)$; also $K(-p,q)=(-1)^nK(p,q)$. Hence $(p,q)\mapsto J_p(\xi)J_q(\eta)K(p,q)$ is constant on $C_0(\xi)\times C_0(\eta)$ and
$$J(\xi)J(\eta)K(p(\xi),p(\eta))=\tfrac14\sum_{p\in C_0(\xi)}\sum_{q\in C_0(\eta)}J_p(\xi)J_q(\eta)K(p,q).$$
Put $J_p:=0$ on $L_p\setminus\Delta_{reg}$ (a null set of $L_p$, see (3.4.0) below). Applying (★) in $\xi$ and in $\eta$ and Lemma 5.1, exactly as in the proof of
Prop. 5.2 but with the signed weight $\varphi=J_pJ_q|\det H||\det H|$ (split into positive and negative parts; both are integrable because the
absolute version is finite by §7 of the verified file), gives for $n\ge3$, $0<t<1$:
$$\Phi'(t)=\frac14\iint_{\mathbf M^2}K(p,q)\,P_t(p,q)\,dV(p)\,dV(q),$$
$$P_t(p,q):=(2\pi)^{-(m+1)}(\det\Sigma_t(p,q))^{-1/2}\,\mathbb E\Big[J_p(X)\,J_q(X^t)\,|\det H_X(p)|\,|\det H_{X^t}(q)|\ \Big|\ U_X(p)=0,\ U_{X^t}(q)=0\Big].$$
(The $\frac14$ is the antipodal double count, as in Prop. 5.2.)

### 3.2 Folding
By rotation invariance (F5) the inner integral does not depend on $p$. By the antipodal relations above, $U_{X^t}(-q)=(-1)^nU_{X^t}(q)$ in
transported frames, $|\det H(-q)|=|\det H(q)|$ and $\det\Sigma_t(p,-q)=\det\Sigma_t(p,q)$ (Lemma 6.1(c)), so $K(p,-q)P_t(p,-q)=K(p,q)P_t(p,q)$.
The equator is null. With $p_0$ fixed, $q_y:=\exp_{p_0}(y)$ and $dV(q_y)=a_n(|y|)dy$, $a_n(r):=(\sqrt n\sin(r/\sqrt n)/r)^{m-1}\in(0,1]$:
$$n^{-m/2}\operatorname{Var}N(f_n)=\frac{|\mathbb S^m|}{2}\int_0^1\!\!\int_{|y|<\pi\sqrt n/2}\Psi_n(t,y)\,dy\,dt,\qquad \Psi_n(t,y):=K(p_0,q_y)P_t(p_0,q_y)\,a_n(|y|).\tag{3.2}$$

### 3.3 Domination, uniform in $n$ (answer to "uniformly enough for dominated convergence", part 1)
Let $c_0:=\min(\frac16,c_*)$, $\varepsilon:=\sqrt{1-t^2}$, and
$$g_0(t,r):=\Big(\tfrac43\Big)^{\frac{m+1}2}\mathbf 1_{t\le\frac12}+\mathbf 1_{t>\frac12}\,\varepsilon^{-1}\Big(\varepsilon^2+\tfrac{c_0}4\min(r,1)^2\Big)^{-\frac m2},\qquad
G(t,y):=4(2\pi)^{-(m+1)}c^H_m\,e^{-|y|^2/2}\,g_0(t,|y|).$$
**Claim.** $|\Psi_n(t,y)|\le G(t,y)$ for all $n\ge3$, $t\in(0,1)$, $0<|y|<\pi\sqrt n/2$, and $\int_0^1\int_{\mathbb R^m}G<\infty$.

*Proof.* $|J|\le2$ (Theorem B) and Lemma 5.3′ bound the conditional expectation by $4c^H_m$. From the proof of Lemma 5.4′,
$\det\Sigma_t=\prod_i(1-t^2+t^2\sigma_i)\ge(\frac34)^{m+1}$ for $t\le\frac12$ and $\ge\varepsilon^2(\varepsilon^2+\sigma_2/4)^m$ for $t>\frac12$. By Lemmas 6.2 and 6.3,
$\sigma_2\ge c_0\min(\rho,1)^2$ for $0<\rho\le\pi\sqrt n/2$ (for $\rho\le\sqrt{2/7}$: $\rho^2/6\ge c_0\rho^2$; for larger $\rho$: $c_*\ge c_0$). Also
$|K(p_0,q_y)|=\cos^n(|y|/\sqrt n)\le e^{-|y|^2/2}$ on $|y|\le\pi\sqrt n/2$ and $a_n\le1$. Integrability: with $dt=(\varepsilon/t)d\varepsilon$,
$\int_0^1g_0(t,r)dt\le\frac12(\frac43)^{\frac{m+1}2}+2\int_0^\infty(\varepsilon^2+\frac{c_0}4\min(r,1)^2)^{-m/2}d\varepsilon\le C_m(1+\min(r,1)^{1-m})$, and
$\int_{\mathbb R^m}e^{-|y|^2/2}(1+\min(|y|,1)^{1-m})dy<\infty$. $\square$

So by dominated convergence it suffices to find the pointwise limit of $\Psi_n(t,y)$ for every fixed $t\in(0,1)$, $y\ne0$.
Local convergence is needed **only pointwise**; all uniformity comes from the verified two-point bounds.

### 3.4 Pointwise limit
**Proposition 3.4.** For every $t\in(0,1)$ and $y\in\mathbb R^m\setminus\{0\}$,
$$\lim_{n\to\infty}\Psi_n(t,y)=4\,e^{-|y|^2/2}\,\Pi_t(y),\qquad \Pi_t(y):=\hat\varphi_t(0,y)\,\hat{\mathbb E}\big[|\det\nabla^2F(0)||\det\nabla^2F^t(y)|\,\Delta^t_0\,\Delta^t_y\big],$$
the BF integrand of [BMM25, Thm 3] ($d=m$, $\ell=0$, $\star=\mathrm{LS}$), i.e. $\Pi_t=(\hat I^{++}_t+\hat I^{--}_t-\hat I^{+-}_t-\hat I^{-+}_t)(0,\cdot)$.

**(3.4.0) The Palm laws.** Fix $t,y$. On the sphere the conditioning vector $(U_X(p_0),U_{X^t}(q_y))$ has covariance $\Sigma_t$ with
$\det\Sigma_t=\prod(1-t^2+t^2\sigma_i)\ge(1-t^2)^{m+1}$; the same holds for BF ($A=I$ there too). Gaussian regression gives the conditioned pair
$(\hat X_n,\hat X^t_n)$ and $(\hat F,\hat F^t)$. The marginal law of $\hat X_n$ is a non-degenerate Gaussian on $L_{p_0}$ (conditioning on the noisy
observation $U_{X^t}(q_y)$, $t<1$, does not reduce the support), and $\Delta_{reg}\cap L_{p_0}$ has full measure in $L_{p_0}$: by (★) applied to
$\mathbf 1_{\Delta_{sing}}$ (null by Theorem B) and to $\{\det H_\xi(p)=0\}$, this holds for a.e. $p$, hence by rotation invariance for $p_0$. Same for
$\hat X^t_n$ on $L_{q_y}$. For BF, a.s.: $0$ is a non-degenerate critical point of $\hat F$ ([BMM25], proof of lemma `l:asymptotic`), and $0$ is
the only critical point of $\hat F$ on $\{\hat F=0\}$ (Bulinskaya on compacts of $\mathbb R^m\setminus\{0\}$, where $(\hat F(x),\nabla\hat F(x))$ is
non-degenerate because BF evaluations at distinct points are non-degenerate and the $F^t$-constraint carries independent noise; plus 3.5(T1) at
infinity). Same for $\hat F^t$ at $y$.

**(3.4.1) Local convergence.** In the chart $\exp_{p_0}$, $\mathbb E[X(\exp z)X(\exp z')]=\cos^n(d(\exp z,\exp z')/\sqrt n)\to e^{-|z-z'|^2/2}$ in
$C^\infty_{loc}$ (both are analytic and $n\log\cos(s/\sqrt n)=-s^2/2+O(s^4/n)$; $d(\exp z,\exp z')^2=|z-z'|^2+O((|z|+|z'|)^4/n)$ locally uniformly with
derivatives), and the same for the cross-covariance $t\,\cos^n(\cdot)$. The conditioning data (covariances of the conditioning vector with the
fields, in the orthonormal frame at $q_y$ transported from the chart) converge, and $\Sigma_t(p_0,q_y)\to\Sigma^{BF}_t(0,y)$, which is invertible.
Hence the covariances of $(\hat X_n\circ\exp,\hat X^t_n\circ\exp)$ converge in $C^\infty_{loc}$ to those of $(\hat F,\hat F^t)$, and (Kolmogorov
tightness + Gaussian fdd convergence) the laws converge in $C^3_{loc}(\mathbb R^m)^2$ (use a cutoff equal to $1$ on $B(0,\sqrt n)$ to regard them as
$C^3(\mathbb R^m)$-valued). Skorokhod gives a coupling with a.s. $C^3_{loc}$ convergence; since a polynomial is determined by its restriction to
any ball, the whole sphere fields are measurable functions of the chart restrictions, so the coupling carries the sphere fields with their
correct laws. At a critical point the Riemannian Hessian is the chart Hessian and $g_{q_y}\to I$, so $|\det H_{\hat X_n}(p_0)||\det H_{\hat X^t_n}(q_y)|\to
|\det\nabla^2\hat F(0)||\det\nabla^2\hat F^t(y)|$ a.s. These products are uniformly integrable: conditional Hessian entries have variance $\le3$
(proof of Lemma 5.3′), so fourth moments of the determinants are bounded uniformly in $n$. Prefactors: $K(p_0,q_y)\to e^{-|y|^2/2}$, $a_n\to1$,
$(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}\to\hat\varphi_t(0,y)$. Since $|J|\le2$, Proposition 3.4 follows from
$$J_{p_0}(\hat X_n)\to2\Delta^t_0(\hat F),\qquad J_{q_y}(\hat X^t_n)\to2\Delta^t_y(\hat F^t)\qquad\text{a.s. in the coupling.}\tag{3.4.1}$$

**(3.4.2) Gluing graphs (how the jump is computed).** Let $\xi\in\Delta_{reg}$, $C_0(\xi)=\{\pm p\}$, index $k$ at $p$. Take $r_0>0$ with $B(\pm p,2r_0)$
disjoint Morse charts. *Link* $\Lambda:=Z(f_\xi)\cap\partial B(p,r_0)\cong\mathbb S^{k-1}\times\mathbb S^{m-k-1}$; its components are the *link pieces*
(none if $k\in\{0,m\}$; one if $2\le k\le m-2$; two, each $\cong\mathbb S^{m-2}$, if $k\in\{1,m-1\}$ and $m\ge3$; four points if $m=2$, $k=1$).
$W:=Z(f_\xi)\setminus(B(p,r_0)\cup B(-p,r_0))$. By verified Lemma 3.5′, for small $\kappa>0$ the zero set of $f_\xi\pm\kappa f_{Y(p)}$ is, up to
isotopy, $W$ glued along $\Lambda\cup a\Lambda$ to the *local pieces* (components of the Morse resolution inside $B(\pm p,r_0)$, which link pieces
they join depends only on $k$ and on the sign, since $f_{Y(p)}(p)=1>0$, $\nabla f_{Y(p)}(p)=0$), and components of $W$ not meeting $\Lambda\cup a\Lambda$
are unchanged. Let $\mathcal G_\pm$ be the bipartite graph with vertices = local pieces at $p$ and $-p$, and $W$-components meeting $\Lambda\cup a\Lambda$;
edges = link pieces. Then $J_p(\xi)=b_0(\mathcal G_+)-b_0(\mathcal G_-)$. Let $G_\pm$ be the analogous graph at $p$ alone. The resolution at $-p$ is the
$a$-image of that at $p$ (the perturbed function has parity $n$), so the part of $\mathcal G_\pm$ at $-p$ is $aG_\pm$.

**Lemma A (antipodal doubling).** Suppose the $W$-components meeting $\Lambda$ are $S_1,\dots,S_r$ with $S_i\cap a\Lambda=\emptyset$, plus at most
one further one, $B$. Then $J_p(\xi)=2\big(b_0(G_+)-b_0(G_-)\big)$.

*Proof.* The $W$-components meeting $a\Lambda$ are $aS_i$ and $aB$. $aS_i$ does not meet $\Lambda$ (else $S_i$ meets $a\Lambda$). If $B$ meets $a\Lambda$
then $B\in\{aS_i\}\cup\{aB\}$, and $B\ne aS_i$ because $B$ meets $\Lambda$; so $B=aB$. Hence $\mathcal G_\pm$ is either the disjoint union
$G_\pm\sqcup aG_\pm$ ($B$ absent or $B\ne aB$), or $G_\pm\cup aG_\pm$ glued at the single common vertex $B=aB$. So $b_0(\mathcal G_\pm)=2b_0(G_\pm)-\epsilon$
with the same $\epsilon\in\{0,1\}$ for both signs ($W$ does not depend on the sign). $\square$

**Witness property (Wit) for BF.** For $g\in C^3(\mathbb R^m)$ with a non-degenerate critical point at $0$, $g(0)=0$, no other critical point on $Z(g)$,
and link pieces $L_i\subset Z(g)\cap\partial B(0,r_0)$ with $W$-components $A_i$ (components of $Z(g)\setminus B(0,r_0)$ containing $L_i$): say $g$ has
(Wit) with radius $R_*$ if every bounded $A_i$ lies in $B(0,R_*)$ and all $L_i$ with unbounded $A_i$ lie in one component of
$Z(g)\cap\bar B(0,R_*)\setminus B(0,r_0)$. (For $m=2$ this forces: no $A_i$ is unbounded, see 3.5.)

**Lemma B (localization and identification).** Let $g$ be as above with (Wit) for $R_*$, with $Z(g)\pitchfork\partial B(0,R_*+1)$ (true for a.e.
radius). Let $\xi_n\in\Delta_{reg}\cap L_{p_0}$ with $h_n:=f_{\xi_n}\circ\exp_{p_0}\to g$ in $C^3(\bar B(0,R_*+2))$. Then for all large $n$ the
hypothesis of Lemma A holds for $\xi_n$ at $p_0$ and $b_0(G^{(n)}_+)-b_0(G^{(n)}_-)=\Delta_0(g)$, the [BMM25] asymptotic pivotal sign
(Lemma 3 there). Hence $J_{p_0}(\xi_n)=2\Delta_0(g)$.

*Proof.* (1) *Morse chart.* $\nabla h(x)=\nabla^2h(0)x+O(\|h\|_{C^3}|x|^2)$, so for $r_0$ small (depending on $g$) and $n$ large, $0$ is the only
critical point of $h_n$ and of $g$ in $B(0,2r_0)$, with the same index, $|\nabla h_n(x)|\ge c|x|$ there, and $Z(h_n)\pitchfork\partial B(0,r_0)$. The
local resolutions are isotopic to the Morse model for both, so the same local pieces join the same link pieces (under the identification
of links from (2)). The two identifications of links (via the Morse charts of $g$ and $h_n$, and via the $C^0$-small isotopy of (2)) agree on link
pieces: for index $1$ or $m-1$ with $m\ge3$ one resolution joins both pieces and the other joins none, so nothing depends on labels; for $m=2$,
index $1$, the four link points keep their cyclic order and their side of the (nearby) eigendirections under a $C^0$-small isotopy.
(2) *Annulus.* On $\mathcal A:=\bar B(0,R_*+1)\setminus B(0,r_0)$, $0$ is a regular value of $g$, of $g|_{\partial B(0,r_0)}$ and of $g|_{\partial B(0,R_*+1)}$.
Along $g+s(h_n-g)$, $s\in[0,1]$, this persists for $n$ large, and the Ehresmann/Thom argument with boundary (as in verified Lemma 3.5′.E)
gives an ambient isotopy of $\mathcal A$, preserving both boundary spheres, carrying $Z(g)\cap\mathcal A$ to $Z(h_n)\cap\mathcal A$. So components of
$Z\cap\mathcal A$ correspond, with the link pieces they contain and with whether they meet $S_{out}:=\partial B(0,R_*+1)$.
(3) *BF side.* A bounded $A_i$ is a component of $Z(g)\cap\mathcal A$ missing $S_{out}$. The $L_i$ with unbounded $A_i$ lie in one component of
$Z(g)\cap\mathcal A$, and that component meets $S_{out}$: a component of $A_i\cap\mathcal A$ missing $S_{out}$ is open and closed in $A_i$, hence equal
to $A_i$, which is unbounded — impossible.
*Sphere side.* A component of $Z(h_n)\cap\mathcal A$ missing $S_{out}$ is open and closed in $W^{(n)}$, hence a whole $W^{(n)}$-component contained in
$B(p_0,R_*+1)$; so the bounded $A_i$ correspond to whole $W^{(n)}$-components (these are the $S_i$ of Lemma A; for $n$ large
$B(p_0,R_*+1)\cap B(-p_0,r_0)=\emptyset$), and the $L_i$ with unbounded $A_i$ lie in one $W^{(n)}$-component (the $B$ of Lemma A). Hence
$G^{(n)}_\pm\cong G^{BF}_\pm(g)$, where $G^{BF}_\pm(g)$ has vertices = local pieces of $g\pm\delta h$ at $0$ and $W$-components of $g$ meeting the link,
the unbounded ones forming one vertex by (Wit).
(4) *BMM25's sign.* For a bump $h\in C^2_c(B(0,r_0/2))$, $h(0)>0$, and small $\delta$, the components of $Z(g\pm\delta h)$ meeting $B(0,r_0)$ are the
components of $G^{BF}_\pm(g)$ (after gluing); the others are the $W$-components missing the link, the same for both signs. For all large boxes
$B$, a component is counted in $N_{\mathrm{LS}}(B,\cdot)$ iff it is bounded; in $G^{BF}_\pm$ exactly the graph component containing the unbounded vertex
(if it exists) is unbounded. So $N(B,g+\delta h)-N(B,g-\delta h)=(b_0(G^{BF}_+)-u)-(b_0(G^{BF}_-)-u)$ with the same $u\in\{0,1\}$, i.e.
$\Delta_0(g)=b_0(G^{BF}_+)-b_0(G^{BF}_-)$. Combine with (3) and Lemma A. $\square$

**Answer to "localization of the jump near a singular point".** The sphere jump is a global quantity; Lemma B shows that on the event
(Wit) it is determined by the field on $B(p_0,R_*+2)$: bounded arms are seen completely inside, and all escaping arms are already joined
inside $B(0,R_*)$, so no far-away connection (possibly through the antipodal region) can change the count. The only way this can fail is two
distinct escaping arms at an index-$1$ (or $m-1$) point in $m\ge3$, or any escaping arm in $m=2$; §3.5 shows these have probability $0$ under
the BF Palm law. (This is exactly where Severo's uniqueness and planar non-percolation enter.)

**Proof of (3.4.1).** In the coupling of (3.4.1), a.s. $\hat F$ satisfies the hypotheses of Lemma B (by (3.4.0) and §3.5, (Wit) holds a.s.),
and $\hat X_n\circ\exp\to\hat F$ in $C^3_{loc}$, $\hat X_n\in\Delta_{reg}$ a.s.; so $J_{p_0}(\hat X_n)=2\Delta^t_0(\hat F)$ for $n\ge n_0(\omega)$. The same argument at
$q_y$ (Morse chart around $y$ in the chart $\exp_{p_0}$; the jump does not depend on the choice of small neighbourhoods) gives the second
limit, using (Wit) for $\hat F^t$ at $y$, which follows from §3.5 by the symmetry $(F,F^t)\overset d=(F^t,F)$ and translation. $\square$

### 3.5 Palm transfer lemma (witness property a.s.)

Fix $t\in[0,1)$, $y\ne0$. $V:=(F(0),F^t(y),\nabla F(0),\nabla F^t(y))\in\mathbb R^{2m+2}$ is non-degenerate. Regression:
$F=\hat F+\sum_jV_jc_j$ with $\hat F$ independent of $V$ and deterministic smooth $c_j(x)=\sum_k\operatorname{Cov}(F(x),V_k)(\Sigma^{-1})_{kj}$, so
$|c(x)|+|\nabla c(x)|\le Ce^{-|x|^2/4}$ for $|x|\ge C$. $F_u:=\hat F+\sum u_jc_j$ has the conditional law of $F$ given $V=u$; $F_0=\hat F$. Since $F_u(0)=u_1$ and
$\nabla F_u(0)=(u_3,\dots,u_{m+2})$ identically in $u$: $c_1(0)=1$, $\nabla c_1(0)=0$. Let $\mathcal N(g)$ be the number of unbounded components of $Z(g)$,
and $E:=\{\mathcal N\ge2\}$ if $m\ge3$, $E:=\{\mathcal N\ge1\}$ if $m=2$. Then $\mathbb P(F\in E)=0$ by [Sev, Cor. 1.2] ($m\ge3$) and [BG17, Cor. 1.4]
($m=2$).

**(T1) Lower bound at infinity.** For every $u$, a.s. there is $R_1<\infty$ with $|F_u(x)|+|\nabla F_u(x)|\ge|x|^{-(2m+2)}$ for $|x|\ge R_1$.
*Proof.* For $|x|\ge R_0$ the covariance of $(F_u(x),\nabla F_u(x))$ is $\ge\frac12I$ (it tends to $I$), so its density is $\le C$. Let $Q_z$ be the unit cube
at $z\in\mathbb Z^m$, $|z|\ge R_0+1$, $\eta:=|z|^{-(2m+2)}$, $M_0:=\eta^{-1/(2m)}$, and $\mathcal M:=\|F_u\|_{C^2(Q_z)}$. On $\{\mathcal M\le M_0\}$, a point of $Q_z$
with $|F_u|,|\nabla F_u|\le\eta$ has a point of the grid of mesh $\eta/M_0$ within distance $\sqrt m\,\eta/M_0$ where $|F_u|,|\nabla F_u|\le C\eta$. The grid
has $\le C\eta^{-m-1/2}$ points, each bad with probability $\le C\eta^{m+1}$. With Borell–TIS ($\mathbb P(\mathcal M>M_0)\le Ce^{-cM_0^2}$ uniformly in
$z$): $\mathbb P(Q_z\text{ bad})\le C|z|^{-(m+1)}+Ce^{-c|z|^{2+2/m}}$, summable over $z$. Borel–Cantelli. $\square$

**(T2) Flow lemma (deterministic).** Let $g\in C^3$ have $0$ as a regular value and satisfy the bound of (T1) for $|x|\ge R_1$. Then there is
$\varepsilon_0>0$ such that for every unit $w\in\mathbb R^{2m+2}$ and $0\le\lambda\le\varepsilon_0$, $g_\lambda:=g+\lambda\,w\cdot c$ has $0$ as a regular value and
$Z(g_\lambda)$ is homeomorphic to $Z(g)$ by a homeomorphism moving points by $\le C\lambda$; in particular $\mathcal N(g_\lambda)=\mathcal N(g)$.
*Proof.* For $|x|\ge R_2$: $|g_\lambda|+|\nabla g_\lambda|\ge|x|^{-a}-2\lambda Ce^{-|x|^2/4}\ge\frac12|x|^{-a}$ ($a=2m+2$). On $\bar B(0,R_2+1)$, $|g|+|\nabla g|\ge c>0$ and
this persists for small $\lambda$. So $\nabla g_\lambda\ne0$ on $Z(g_\lambda)$, $\mathcal Z:=\{(x,\lambda):g_\lambda(x)=0\}$ is a $C^2$ manifold, and
$(x,\lambda)\mapsto(-(w\cdot c(x))\nabla g_\lambda(x)/|\nabla g_\lambda(x)|^2,\,1)$ is tangent to $\mathcal Z$ with $x$-speed
$\le\max(\sup|c|/c,\ \sup_{|x|\ge R_2}2Ce^{-|x|^2/4}|x|^a)<\infty$. Bounded speed means no escape to infinity; the time-$\lambda$ map is the homeomorphism
(inverse: backward flow). $\square$

**(T3) Every $u$ with $0$ a.s. regular for $F_u$ has $\mathbb P(F_u\in E)=0$.** By (T1)–(T2) applied to $g=F_u(\omega)$ there is $\varepsilon(\omega)>0$ with
$\mathcal N(F_{u'})=\mathcal N(F_u)$ for all $|u'-u|\le\varepsilon(\omega)$ (same $\omega$, $F_{u'}=\hat F+\sum u'_jc_j$). Hence for every $\varepsilon>0$
$$\mathbb P(F_u\in E,\ \varepsilon(\omega)>\varepsilon)\,|B(u,\varepsilon)|\le\mathbb E\int_{B(u,\varepsilon)}\mathbf 1\{F_{u'}\in E\}\,du'=\int_{B(u,\varepsilon)}\mathbb P(F_{u'}\in E)\,du'=0,$$
because $0=\mathbb P(F\in E)=\int\mathbb P(F_{u'}\in E)p_V(u')du'$ with $p_V>0$ everywhere forces $\mathbb P(F_{u'}\in E)=0$ for a.e. $u'$. Let $\varepsilon\downarrow0$. $\square$
(Measurability: $E$ is an event for continuous fields — this is implicit in [Sev], [BG17] — and $(u',\omega)\mapsto F_{u'}(\omega)=\hat F(\omega)+\sum u'_jc_j$ is
continuous in $u'$ and measurable in $\omega$, hence jointly measurable; so Tonelli applies in both displayed equalities.)

**(T4) Palm witness.** For $s\ne0$, $u(s):=(s,0,\dots,0)$ gives $F_{u(s)}=\hat F+sc_1$, for which $0$ is a.s. regular ($F_{u(s)}(0)=s\ne0$; Bulinskaya
elsewhere). By (T3), a.s. $\hat F+sc_1\notin E$ for all rational $s\ne0$. For $0<|s|<s_0(\omega)$, $\hat F+sc_1$ has no critical point at level $0$
(in $B(0,2r_0)$ the only critical point is $0$, with value $s$; elsewhere by regularity of $0$ for $\hat F$ off $B(0,r_0)$ and (T1)), so the flow of
(T2) run in $s$ over compact subintervals of $(0,s_0)$ or $(-s_0,0)$ (on $Z(\hat F+sc_1)\cap B(0,2r_0)$, $|\nabla|\ge c\sqrt{|s|}$) shows $\mathcal N(\hat F+sc_1)$ is
constant on each side: a.s. $\hat F+sc_1\notin E$ for all $0<|s|<s_0$.
Now let $L_i,A_i$ be as in (Wit) for $g=\hat F$. For $|s|$ small, the same flow on the closed domain $\mathbb R^m\setminus B(0,r_0)$ (with the boundary
vector field kept tangent to $\partial B(0,r_0)$, possible since $Z(\hat F+\lambda c_1)\pitchfork\partial B(0,r_0)$ for $|\lambda|\le|s|$; cf. verified Lemma 3.5′.E)
maps $W=Z(\hat F)\setminus B(0,r_0)$ homeomorphically, with bounded displacement and link pieces to link pieces, onto
$Z(\hat F+sc_1)\setminus B(0,r_0)$.
- $m=2$: if some $A_i$ were unbounded, the component of $Z(\hat F+sc_1)$ containing its image would be unbounded: $\hat F+sc_1\in E$. Contradiction.
- $m\ge3$, index $1$ (index $m-1$ is symmetric under $g\mapsto-g$): two link pieces; for the sign of $s$ for which the Morse resolution is two
  discs $D_1\ni L_1$, $D_2\ni L_2$ ($\{x_1^2-|x'|^2=\text{const}>0\}$), if $A_1\ne A_2$ were both unbounded, the two components containing
  $A'_1\cup D_1$ and $A'_2\cup D_2$ would be distinct (any connection must pass through $W$ or through $B(0,r_0)$) and unbounded: $\mathcal N\ge2$.
  Contradiction. So escaping link pieces lie in one $W$-component, and a compact path in it joins them; enlarge $R_*$ to contain it.
- Other indices: at most one link piece; nothing to prove.
With $R_*$ also larger than all bounded $A_i$, (Wit) holds a.s. $\square$

This is my own argument; the inputs are only [Sev, Cor. 1.2], [BG17, Cor. 1.4], Gaussian regression, Bulinskaya, Borell–TIS and
Borel–Cantelli. It is the weakest point of the reconstruction (§8).

### 3.6 Conclusion and the factor 2
By (3.2), §3.3 (domination) and Proposition 3.4 (pointwise limit, every $t\in(0,1)$, $y\ne0$):
$$\lim_n n^{-m/2}\operatorname{Var}N(f_n)=\frac{|\mathbb S^m|}{2}\cdot4\int_0^1\!\!\int_{\mathbb R^m}e^{-|y|^2/2}\,\Pi_t(y)\,dy\,dt=2|\mathbb S^m|\,\sigma^2_{BF}(m),$$
the last equality being [BMM25, Thm 3] for BF ($K\in L^1$, Assumption 1 holds) with $d=m$, $\star=\mathrm{LS}$, $\ell=0$; its $\sigma^2$ is
$\lim\operatorname{Var}N_{\mathrm{LS}}(R)/R^d$, the same constant as in [BMM24, Thm 1.2] and as $\sigma^2_{BF}(m)$ of the brief. $\square$

**Answer to "identification of the limit with $\sigma^2_{BF}$ including the factor 2".** Bookkeeping of constants:
- $\frac14$ in 3.1: each regular discriminant point has two singular points $\pm p$, counted in both variables;
- $\times2$ in 3.2: folding $q$ onto the hemisphere of $p_0$ (the integrand is invariant under $q\mapsto-q$);
- $\times|\mathbb S^m|n^{m/2}=|\mathbf M|$ from rotation invariance;
- $\times4$ in 3.4: each sphere jump is twice the BF pivotal sign ($J=2\Delta$, Lemma A — the antipodal mirror resolution at $-p$ changes the
  count by the same amount; when the escaping component is self-antipodal the two graphs share one vertex, which changes $b_0$ by the same
  $1$ for both signs and cancels).
Total: $\frac14\cdot2\cdot4=2$, so the limit is $2|\mathbb S^m|\sigma^2_{BF}$. Also the normalizations agree: $A=I$ both on the sphere and for BF, the
densities $(2\pi)^{-(m+1)}(\det\Sigma_t)^{-1/2}$ and $\hat\varphi_t$ are densities of the same $(2m+2)$-vectors at $0$, and the Hessians are in orthonormal
frames. Heuristic check: $\frac12\cdot4=2$ is the variance of "twice a count on half the sphere", i.e. $\operatorname{Var}(2N_{half})=4\cdot\frac{|\mathbb S^m|}{2}\sigma^2$.

---

## 4. H2 (VALID, given H1)

*Positivity.* BF satisfies [BMM24, Assumption 1.1] with $q=\mathcal F^{-1}[\sqrt{\mathcal F K}]$ a positive Gaussian (so $q\ne0$, all smoothness and any
polynomial decay hold, $K\in C^\infty$), and $\int q>0$. So [BMM24, Thm 1.3] ($\star=\mathrm{LS}$, $\ell=0$, $d=m$) gives $\sigma_{BF}(m)>0$; hence the limit
$2|\mathbb S^m|\sigma^2_{BF}(m)>0$. In particular $\operatorname{Var}N(f_n)\ge c_mn^{m/2}$ for $n\ge n_0(m)$ (non-effective: $n_0$ comes from a compactness /
dominated-convergence argument).
*Nodal domains.* A.s. $0$ is a regular value (verified Lemma 3.1(a)) and then #domains $=N+1$ (verified Cor. 2 / §8.1; also reproved by the
dual-tree argument of §2.2). So the variances are equal for every $n$ and the limits coincide. $\square$

## 5. H3 (VALID, given H1 and H4)

A.s. $0$ is a regular value of $f_n$ on $\mathbb S^m$. By H4(a), $N_{\mathbb{RP}^m}=(N+N_{self})/2$. By H4(b), $N_{self}\equiv1$ a.s. when $n$ is odd (every
$m\ge2$) and $N_{self}\equiv0$ a.s. when $m=2$ and $n$ is even. In these cases $N_{self}$ is a.s. constant, so
$\operatorname{Var}N_{\mathbb{RP}^m}(f_n)=\frac14\operatorname{Var}N(f_n)$ and, by H1,
$$n^{-m/2}\operatorname{Var}N_{\mathbb{RP}^m}(f_n)\to\tfrac14\cdot2|\mathbb S^m|\sigma^2_{BF}(m)=\tfrac{|\mathbb S^m|}2\sigma^2_{BF}(m)=\operatorname{vol}(\mathbb{RP}^m)\,\sigma^2_{BF}(m).$$
So for $m=2$ this holds along all $n$, and for every $m\ge2$ along odd $n$. $\square$

*Remark (why the restriction is needed).* For $m\ge3$ and even $n$, H4(c) shows $N_{self}$ is not a.s. constant, so $\operatorname{Var}N_{\mathbb{RP}^m}=\frac14(\operatorname{Var}N+2\operatorname{Cov}(N,N_{self})+\operatorname{Var}N_{self})$ and
the two extra terms are not controlled by anything above. (If one showed $\operatorname{Var}N_{self}=o(n^{m/2})$ — plausible, since a self-antipodal
component must be "large" — the $\mathbb{RP}^m$ limit would follow for all $n$ by Cauchy–Schwarz. I did not attempt this; it is not claimed.)

## 6. H5 — novelty: NEW AS FAR AS WE CAN TELL

Searches (2026-12-21, 07:08–07:24 PT):
- arXiv API, full text/abstract: `Kostlan AND variance` (7 hits: CLT and variance for numbers of real roots of Kostlan systems, variance of
  volumes of random real algebraic submanifolds, concentration of zero sets — none about component counts); `Kostlan AND "connected
  components"` (4 hits: expectation of $b_0$ [Fyodorov–Lerario–Lundberg 1404.5349], Betti numbers of hypersurface arrangements,
  nests/large components of random curves [2604.18350], lemniscates); `abs:Kostlan AND abs:components` (10 hits, incl. expected Betti numbers,
  the giant component of spherical ensembles [Muirhead–Wigman 2406.09659: existence/uniqueness/volume concentration of the giant in
  supercritical excursion sets]); `"number of connected components" AND variance`, `"nodal components" AND variance`,
  `"Bargmann-Fock" AND variance AND components`, `"component count" AND variance`, `"number of components" AND variance AND Gaussian`,
  `"Betti numbers" AND variance AND Gaussian`, `"random real algebraic" AND fluctuations`.
- OpenAlex: all works citing [BMM25] (5) and [BMM24] (18). They concern stationary fields on $\mathbb R^d$ (CLTs for the unbounded excursion
  component, quasi-association limit theorems [McA26], Gaussian free field clusters, critical points/zeros cumulants, Malliavin
  differentiability, the Nazarov–Sodin constant), or uniform random waves on the sphere (2512.17076, variance of excursion component counts
  above a fixed threshold for a norm-constrained non-Gaussian model; not Kostlan, not the nodal level).
- Closest known results: Nazarov–Sodin, *Fluctuations in the number of nodal domains* (2006.07730; J. Math. Phys. 2020): $\operatorname{Var}\ge n^{\eta}$ for
  invariant ensembles on $\mathbb S^2$; [BMM24]/[BMM25]/[McA26]: variance asymptotics for stationary fields on growing Euclidean domains; the
  allowed verified targets in this repository (order-$n^{m/2}$ upper bound, and the lower bound).
No paper found states the exact limit $n^{-m/2}\operatorname{Var}N(f_n)\to2|\mathbb S^m|\sigma^2_{BF}(m)$ (or any exact variance asymptotics for component counts
of a spherical/projective ensemble), nor the $\mathbb{RP}^m$ version or the self-antipodal bookkeeping H4. The ingredients (pivotal/interpolation
formula, stable pivotal signs, uniqueness/non-percolation) are known; the combination on the compact manifold, the antipodal factor and the
Palm transfer appear to be new. Searches were limited (two databases, ~20 queries); a missed preprint is possible.

## 7. Published inputs actually used (summary)

| Input | Exact reference | Used for | Hypotheses checked |
|---|---|---|---|
| Theorem B, (★), Lemma 5.1, Prop. 5.2, Lemmas 5.3′, 5.4′ (proof), 6.1–6.4, 3.1(a), 3.5′, Cor. 2 | verified `targets/kostlan-variance/constructor_A.md` | §3.1–3.3, 3.4.2, §4 | $m\ge2$, $n\ge3$ |
| Lemmas 2, 3; lemma `l:asymptotic`; Definition 1; Theorem 3 | [BMM25] Ann. Inst. H. Poincaré Probab. Statist. 61(1) (2025) 713–745; arXiv:2303.07823 v2 | definition of $\Delta^t$, $\hat I$, formula for $\sigma^2_{BF}$ | Assumption 1, $K\in L^1$ (BF) |
| Theorems 1.2, 1.3 | [BMM24] Ann. Probab. (2024), doi 10.1214/23-AOP1672; arXiv:2205.09085 v2 | existence, positivity of $\sigma^2_{BF}$ | Assumption 1.1, $\int q>0$ (BF) |
| Corollary 1.2 | [Sev] arXiv:2208.04340 v2 | at most one unbounded nodal component, $m\ge3$ | $\kappa\in C^8$, non-degenerate $(f,\nabla f)$, spectral density positive near 0 (BF) |
| Corollary 1.4 (arXiv v2 numbering) | [BG17] arXiv:1605.08605 v2, Publ. Math. IHÉS 126 (2017); also Alexander, Ann. Probab. 24 (1996) | no unbounded nodal component, $m=2$ | planar BF |

[McA26, Thm 2.3(1)] gives the same formula for $\sigma^2$ in terms of stabilised derivatives; I used it only as a cross-check of normalizations
(it is an unrefereed preprint; [BMM25, Thm 3] is published).

## 8. Weakest points (for a level-2 check)

1. **Palm transfer lemma §3.5 (own argument).** Load-bearing for H1. Points to check: (i) (T1) the discretization/Borell–TIS/Borel–Cantelli
   bound for the conditioned field (uniformity of the density bound and of the $C^2$-norm tails over cubes); (ii) (T2) the flow homeomorphism on
   non-compact zero sets (bounded speed ⇒ global existence; bounded displacement ⇒ unboundedness preserved); (iii) (T3) the Fubini step
   $\mathbb E\int_{B(u,\varepsilon)}\mathbf 1\{F_{u'}\in E\}du'=\int_{B(u,\varepsilon)}\mathbb P(F_{u'}\in E)du'$ (joint measurability of $(u',\omega)\mapsto\mathbf 1\{F_{u'}(\omega)\in E\}$, which follows
   from local constancy in $u'$); (iv) (T4) the version of the flow with the boundary sphere $\partial B(0,r_0)$; (v) the index-$1$ case analysis
   (which sign splits the saddle).
2. **Lemma B, steps (1)–(2).** Stated with standard differential-topology justifications (Morse chart with $C^3$ control; isotopy of the annulus
   pair under $C^1$-small perturbation with transversality on both boundary spheres); not written out in full detail.
3. **Identification $\Delta_0=b_0(G_+)-b_0(G_-)$ with the [BMM25] sign.** Depends on the counting convention (components contained in the box,
   boundary-touching ones excluded) and on the fact that the jump is the same for a compactly supported bump and for the sphere's global
   perturbation $\kappa f_{Y(p)}$ (both only raise the value at the critical point; verified Lemma 3.5′ for the sphere, [BMM25, Lemma 2] for BF).
4. **Pointwise convergence (3.4.1).** Uses a Skorokhod coupling of the whole sphere fields via chart restrictions (fine because a polynomial is
   determined by any restriction to a ball), and the claim that the marginal Palm law of $\hat X_n$ is non-degenerate on $L_{p_0}$ and charges only
   $\Delta_{reg}$.
5. **Definition of $\sigma^2_{BF}$.** I use the [BMM24]/[BMM25] convention (components contained in the cube). If the brief intends another
   boundary convention, the identification needs the (standard but unproved here) fact that boundary conventions do not change the limit.
6. **Domination.** Relies on the verified Lemmas 5.3′, 5.4′ (pointwise-in-$t$ form of its proof), 6.2, 6.3; these are verified, and I only
   rearranged them into an $n$-independent majorant $G(t,y)$.

## 9. Numerics (evidence only; not used in any proof)

`code_blind_A/check_factor2.py` (fixed seeds; `nice -n 10`, one thread per process, two processes; outputs `bf.json`, `sphere.json`, < 1 kB
each). Test of the constant for $m=2$: H1 predicts $\operatorname{Var}N(f_n)/n\to2|\mathbb S^2|\sigma^2_{BF}(2)=8\pi\sigma^2_{BF}(2)$.

| quantity | value (± one s.e. of the variance) |
|---|---|
| BF, $\operatorname{Var}N_{BF}(\Lambda_L)/L^2$, grid step $0.25$: $L=32$ / $64$ / $128$ | $0.01287\pm0.00047$ / $0.01405\pm0.00049$ / $0.01430\pm0.00077$ |
| $1/L$ extrapolation from $L=32,64$ | $\sigma^2_{BF}(2)\approx0.0152$ |
| predicted $8\pi\sigma^2_{BF}(2)$ | $\approx0.36$ ($L=128$ value) to $0.38$ (extrapolated) |
| Kostlan on $\mathbb S^2$, $\operatorname{Var}N/n$: $n=24$ / $n=48$ | $0.372\pm0.014$ / $0.369\pm0.014$ |

The sphere values agree with $8\pi\sigma^2_{BF}(2)$ within the errors; $4\pi\sigma^2_{BF}$ ($\approx0.19$) or $16\pi\sigma^2_{BF}$ ($\approx0.77$) are excluded. (The
verified file reports $\operatorname{Var}N/n\approx0.35$–$0.40$ for $16\le n\le1024$, consistent with my runs.) The counts use sign clusters on a square grid
(4-/8-connectivity matching pair) for BF and on the convex-hull triangulation of Fibonacci points for the sphere ($N$ = #clusters $-1$).

Test of the constant for $m=3$ (`code_blind_A/check_bf3d.py` → `bf3d.json`; `code_blind_A/check_s3.py` → `s3.json`, `s3b.json`; same
resource limits). H1 predicts $\operatorname{Var}N(f_n)/n^{3/2}\to2|\mathbb S^3|\sigma^2_{BF}(3)=4\pi^2\sigma^2_{BF}(3)$. BF counts: clusters contained in the cube
(6-connectivity for $+$, 26-connectivity for $-$, grid step $0.25$); this is the number of nodal components contained in the cube, since a
component inside a convex box encloses exactly one domain that lies inside the box. $\mathbb S^3$ counts: sign clusters on the convex-hull
triangulation of uniform random points, $N$ = #clusters $-1$ (the PL zero set has the tree property).

| quantity | value (± one s.e.) |
|---|---|
| BF, $\operatorname{Var}N_{BF}(\Lambda_L)/L^3$: $L=12$ / $18$ / $24$ | $2.59(22)$ / $2.72(19)$ / $3.11(25)$ $\times10^{-4}$ |
| least-squares $1/L$ extrapolation | $\sigma^2_{BF}(3)\approx3.5\times10^{-4}$ (rough) |
| predicted $4\pi^2\sigma^2_{BF}(3)$ | $\approx0.012$ ($L=24$ value) to $0.014$ (extrapolated) |
| Kostlan on $\mathbb S^3$, $\operatorname{Var}N/n^{3/2}$: $n=8$ / $12$ / $16$ / $20$ (30k / 40k / 80k / 110k points) | $0.0123(29)$ / $0.0106(12)$ / $0.0127(13)$ / $0.0117(13)$ |
| verified folder (`targets/kostlan-variance/AUDIT.md`), $16\le n\le400$, finer synthesis | $0.013$–$0.015$ |

Again the factor-2 prediction fits; $2\pi^2\sigma^2_{BF}(3)\approx0.006$–$0.007$ and $8\pi^2\sigma^2_{BF}(3)\approx0.025$–$0.028$ do not. The 3D values carry
larger finite-size and resolution errors (the BF values still rise with $L$; my $\mathbb S^3$ triangulation is coarse), so this is a check of the
constant to about $20\%$, not more.

## Log (PT, from `TZ=America/Los_Angeles date`)
- 06:52 start; reading record items 1–4.
- ~07:00 verified folder `targets/kostlan-variance/` read; literature downloaded to /tmp.
- 07:08 Beffara–Gayet corollary located; 07:11 arXiv searches; 07:14 [BMM25] located and read (Theorem 3 replaces [McA26] as the published
  identification).
- 07:23 §0–§3 saved. 07:24 OpenAlex searches done; §4–§8 saved.
- 07:28 $m=2$ numerics finished (`bf.json`, `sphere.json`); §9 written.
- 07:32 3D BF numerics finished (`bf3d.json`); 07:35 $\mathbb S^3$ numerics finished (`s3.json`, `s3b.json`); 07:36 §9 $m=3$ part added.
- 07:36–07:40 re-check of §3.3–§3.5 against the sources: [BMM25] Theorem 3 (formula, $\Lambda_R=[-R/2,R/2]^d$, "contained in" convention,
  meaning of "positively pivotal" = a local positive bump raises the count by one, the same orientation as $J_p$), [Sev] Cor. 1.2 and
  Remark 1.3, [BG17] corollary; corrected one cross-reference in (3.4.0) ((T1), not (T2)); reading-record item 7 added.
- 07:40 file final; report to coordinator.
