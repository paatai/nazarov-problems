Curated by Paata Ivanisvili

# Blind reconstruction A — target `kostlan-upper-tail` (problem N095(b), upper tail for Kostlan's ensemble)

Level 1 (hypotheses and claimed conclusions only). Started 2026-12-21 03:42 PST.

## 0. Verdicts

U1 **VALID**, U2 **VALID**, U3 **VALID**, U4 **VALID** (own complete proofs, §§3–10, modulo the cited statements of §2.2; U2 and U4 for the outer
probability unless $N^{\ge\delta}$ is measurable); U5 **NEW AS FAR AS WE CAN TELL** (§11). Level-1 reconstruction. Mechanism, transplant table and weakest
points: §13.

## 1. Reading record (kept up to date)
- 03:42 PST: `targets/ROLES.md`; the brief `targets/kostlan-upper-tail/blind_statements_A.md`.
- 03:42 PST: listed the file names in `targets/kostlan-upper-tail/` (to create `code_blind_A/`); no other file there opened.
- 03:43–03:56 PST (allowed reading): the sheet `problems/N095-exponential-concentration-of-the-number-of-nodal/problem.tex`;
  `targets/nodal-concentration-bf/AUDIT.md`; `targets/nodal-concentration-bf/constructor_B.md` §§0–9 (cited below as BF-B:
  (B1)–(B11), Lemma T, Proposition E, Lemma C, Proposition J, Lemmas H, H′, Theorems B, B′);
  `targets/kostlan-lower-tail/AUDIT.md`; `targets/kostlan-lower-tail/constructor_A.md` §§5–12′ (cited below as KLT with its
  numbering: Lemmas 6.1–6.4, 7.1–7.4, 8.1–8.4, tools 9.1–9.6, Lemmas 10.1–10.2, 11.1, Propositions 11.3–11.4).
- 04:00–04:12 PST: re-read the same allowed files (the sheet in full; KLT §§5–12′; BF-B §§1, 4–9) to quote exact statements.
- 04:22 PST: my own session log of this run (only to recover the actual save times).
- 04:23 PST: the save stamps after §3 and §4 had been mistyped (as later times); corrected to the actual save times 04:16 and 04:19
  (from the file's modification time).
- 04:27 PST (allowed reading): KLT 9.1 (statement and proof sketch) and BF-B §8 (setting, (8.0′), parameters, (8.1)–(8.2), steps (a)–(c)) re-read
  for the exact bookkeeping.
- Third-party sources, all saved in `/tmp` only: arXiv API listings and abstracts (two passes); the arXiv HTML full text of arXiv:2601.04002; OpenAlex
  lists of the works citing NS16, with abstracts of the matches; see §11.
- Not opened: every other file of `targets/kostlan-upper-tail/`, `targets/analytic-upper-tail/`, the pass-candidate files,
  `STATE.md`, `PROGRESS.md`. No git command that writes was run. One read-only `git --no-optional-locks status --porcelain` at 04:37 PST confirmed
  that I changed no other file. It printed file names only, including new files of other agents in `targets/kostlan-upper-tail/` (an audit file and its
  code directory). None of them was opened, and all sections of this file had already been written.

## 2. Setting, notation, cited facts and their hypotheses

### 2.1 Setting
$m\ge2$, $n\ge1$, $f=f_n(x)=\sum_{|\alpha|=n}(n!/\alpha!)^{1/2}\xi_\alpha x^\alpha$ ($\alpha\in\mathbb Z_{\ge0}^{m+1}$, $\xi_\alpha$ i.i.d. $N(0,1)$),
regarded as a polynomial on $\mathbb R^{m+1}$ and on $\mathbb C^{m+1}$ (same formula). With $z\cdot w=\sum_iz_iw_i$ (bilinear) and
$|z|^2=z\cdot\bar z$, the multinomial formula and the reality of the coefficients give, for all $z,w\in\mathbb C^{m+1}$,
$$\mathbb E f(z)f(w)=(z\cdot w)^n,\qquad \mathbb E f(z)\overline{f(w)}=(z\cdot\bar w)^n .\tag{2.1}$$
$N(g;A)$ = number of connected components of $Z(g)$ contained in $A$ ($A$ open or compact); $N(f)=N(f;\mathbb S^m)$;
$N^{\ge\delta}(f)$ = number of components of geodesic diameter $\ge\delta/\sqrt n$. $V_n=\operatorname{vol}(\mathbb S^m)n^{m/2}$, $\nu=\nu_{BF}$.
$\delta(x,y)=\arccos\frac{|x\cdot y|}{|x||y|}\in[0,\frac\pi2]$ is the projective angle (KLT §5); $\delta(A,B)=\inf\delta(x,y)$; $d$ is the geodesic distance.
$\operatorname{vol}_n=n^{m/2}\operatorname{vol}$. Constants $C_m$ depend only on $m$ (and on the fixed cut-off $\chi$ of KLT §5).

*Charts.* Face charts $y_i(v)=(e_i+v)/|e_i+v|$, $f^{(i)}(u)=f(y_i(u/\sqrt n))$ (KLT §8). Centred charts: for $c\in\mathbb S^m$ and a
linear isometry $O:\mathbb R^k\to c^\perp$ ($1\le k\le m$; for $k<m$ the image is a proper subspace) put
$$\psi_{c,O}(w)=\frac{c+Ow/\sqrt n}{|c+Ow/\sqrt n|}\ (w\in\mathbb R^k),\qquad \Phi_{c,O}(w)=f\bigl(c+Ow/\sqrt n\bigr)\ (w\in\mathbb C^k),$$
with $O$ extended complex-linearly. $\Phi_{c,O}$ is a polynomial of degree $\le n$ in $w$ (the *chart polynomial*); for real $w$,
$\Phi_{c,O}(w)=(1+|w|^2/n)^{n/2}f(\psi_{c,O}(w))$, so $Z(\Phi_{c,O}|_{\mathbb R^k})=\psi_{c,O}^{-1}(Z(f))$. $\psi_{c,O}$ is a homeomorphism of
$\mathbb R^k$ onto the open hemisphere $\{x\cdot c>0\}$ of the great $k$-sphere $S_{c,O}=\mathbb S^m\cap\operatorname{span}(c,O\mathbb R^k)$, and
$f|_{S_{c,O}}$ is Kostlan's ensemble on $\mathbb S^k$ (restrict (2.1) to an orthonormal basis of $\operatorname{span}(c,O\mathbb R^k)$).
For $k=m$ and $O$ onto $c^\perp$, $\Phi_{c,O}$ is the unnormalised version of KLT's $f^{c,O}$.

*Counts in charts.* If $Y:\mathbb R^k\to H$ is a homeomorphism onto an open subset $H$ of a sphere and $A\subset H$ is compact (or open with
compact closure in $H$), then $N(g;A)=N(g\circ Y;Y^{-1}(A))$. This is KLT Lemma 8.4 (open sets); for compact $A$ the same proof works:
a component $\Gamma\subset A$ of $Z(g)$ pulls back to a component of $Z(g\circ Y)$, and conversely the image $K$ of a compact component of
$Z(g\circ Y)$ is a compact component of $Z(g)\cap H$, hence a component of $Z(g)$ (KLT 9.2(a): choose an open $V$ with $K\subset V\subset\bar V\subset H$; in the
compact space $Z(g)\cap\bar V$ the component $K$ is an intersection of clopen sets, so some clopen $U\supset K$ misses $\partial V$; then $U$ is clopen in
$Z(g)$, so the component of $Z(g)$ through $K$ lies in $U\subset H$ and equals $K$).

### 2.2 Cited facts (statements exactly as used)
- **KLT 6.2–6.4** (white noise, truncation). For $r\ge1$ there is a decomposition $f=F_r+G_r$ into centred Gaussian fields with $C^3$ paths on
  $\mathbb R^{m+1}\setminus\{0\}$, all $n$-homogeneous with $g(-x)=(-1)^ng(x)$; the law of $(f,F_r,G_r)$ is $O(m+1)$-invariant; if $2r\le\sqrt n$ and
  $\theta_0=\arcsin(2r/\sqrt n)$, then for compact sets $E_1,\dots,E_k\subset\mathbb S^m$ that are closures of their interiors and satisfy
  $\delta(E_a,E_b)>2\theta_0$ ($a\ne b$), the restrictions $F_r|_{E_a}$ (with derivatives) are independent. Explicitly $G_r(x)=W(\Phi_x)$ with
  $\Phi_x=\varphi_x(1-\chi(\kappa_x))$, $\varphi_x(z)=(n!)^{-1/2}(x\cdot\bar z)^n$, $W$ isonormal on $H=L^2(\mathbb C^{m+1},\gamma)$, and derivatives commute with $W$.
- **KLT 7.3**: $(f^{c,O}(0),\nabla f^{c,O}(0))\sim N(0,I_{m+1})$; equivalently $(f(c),n^{-1/2}\nabla_Sf(c))\sim N(0,I_{m+1})$ in an orthonormal frame of $c^\perp$.
- **KLT 7.4**: $|\mathbb EG_r(x)G_r(y)|\le3\exp(-n\delta(x,y)^2/(2\pi^2))$.
- **KLT 8.1** (transition $T$ from the face chart at $u_0$ to the centred chart at $c=y_i(u_0/\sqrt n)$): $y_i(u/\sqrt n)=\psi_{c,O}(T(u))$ on a half-space
  $H\supset B(u_0,\sqrt n\varrho_0)$, $\varrho_0=|e_i+u_0/\sqrt n|$; $T(u_0)=0$; $L=DT(u_0)$ has singular values in $[\varrho_0^{-2},\varrho_0^{-1}]$;
  $|D^jT(u_0)|\le j!$; $T$ is a linear-fractional map. **KLT 8.2** (face-chart variance bounds, density bound $D_m$). **KLT 8.3** (cells $C_j$, $j\in J$:
  (a) $\pm C_j$ tile $\mathbb S^m$ with disjoint interiors, $\sum_J\operatorname{vol}_n(C_j)=V_n/2$; (b) $v_{\min}:=(1+m)^{-(m+1)/2}(s/2)^m\le\operatorname{vol}_n(C_j)\le s^m$;
  (c) $\#\{k:\delta(C_j,C_k)\le t/\sqrt n\}\le A_m(2t/s+2\sqrt m)^m$; (d) colouring; (e) $\sum_ke^{-n\delta(C_j,C_k)^2/(2\pi^2)}\le S_m$).
- **KLT 9.1** (stability lemma in $\mathbb R^m$), **9.2** (locality, superadditivity, measurability), **9.4** (Hoeffding over colour classes; we use it
  for $M-X_j$, i.e. the upper form $\mathbb P\{\sum X_j\ge\sum\mathbb EX_j+t|J|\}\le e^{-2t^2|J|/(PM^2)}$), **9.5** (few bad cells: for a centred continuous
  Gaussian field $H$ on a metric space and compact $E_j$, if $\mu\sqrt{\delta'}\ge2m_H$ then $\mathbb P\{\#\{j:\sup_{E_j}|H|\ge\mu\}\ge\delta'|J|\}\le
  \exp(-\mu^2\delta'|J|/(8\sigma_H^2))$, $m_H^2=\max_j\mathbb E\sup_{E_j}H^2$, $\sigma_H^2=\max_j\sum_k\sup_{E_j\times E_k}|K_H|$).
- **KLT 10.1–10.2**: moments of suprema of $\partial^\alpha g^{(i)}$ ($|\alpha|\le2$, $g\in\{f,F_r,G_r\}$) on a cube of side $\le s$, with $V_{G_r}=e^{-r^2/32}$; uniform
  Bulinskaya: $\mathbb P\{\mathrm{Crit}_\mu(f^{(i)};Q)\ne\varnothing\}\to0$ as $\mu\to0$ uniformly in $n$ and the cube; a.s. $f_n$ has no point with $f_n=0$,
  $\nabla_Sf_n=0$ (every $n\ge1$, every $m\ge1$).
- **NS16, Theorem 3 and §2.2** (as quoted in the brief and in KLT §5): $\mathbb EN(f_n)=(\nu+o(1))V_n$.
- **BF-B**: (B6) Jensen's formula; Lemma T (planar tall/short lemma, Steps 1–7); Proposition E (Jensen + Borell–TIS + Gershgorin);
  Lemma C; Proposition J; Lemmas H, H′; the bookkeeping (8.0′), (8.1), (8.2), (9.1) of Theorems B and B′; (B11) (counts in closed
  squares as decreasing limits; outer probability for $N^{\ge\delta}$).
- **External, standard**: Jordan–Brouwer separation theorem for compact connected $C^1$ hypersurfaces of $\mathbb R^k$; Sard's theorem; the refined
  Bézout theorem (W. Fulton, *Intersection theory*, Example 8.4.6 and §12.3): for hypersurfaces $V_1,\dots,V_k\subset\mathbb P^k$ the irreducible components
  $Z$ of $\bigcap V_j$ satisfy $\sum\deg Z\le\prod\deg V_j$, so a system of $k$ polynomials of degrees $\le D$ in $k$ variables has at most $D^k$ isolated
  common zeros in $\mathbb C^k$; Borell–TIS; Cauchy estimates on polydiscs.

### 2.3 Hypothesis checks for the transplanted KLT statements
*(H1) Enlarged cubes.* KLT 8.1–8.2 and 10.1–10.2 are stated for $u_0\in[-\sqrt n,\sqrt n]^m$. Their proofs use only $\varrho_0\ge1$ and an upper
bound for $\varrho_0$. For $u_0\in[-\sqrt n-3,\sqrt n+3]^m$ and $n\ge36$: $\varrho_0^2=1+|u_0|^2/n\le1+m(1+3/\sqrt n)^2\le1+4m$. So all four statements hold
on the enlarged cubes $Q_j^{+a}=Q_j+[-a,a]^m$ ($a\le3$), with $(1+m)$ replaced by $(1+4m)$ in the singular-value bounds and in $D_m$, and with $s$ replaced
by $s+6$ in Lemma 10.1–10.2. The enlarged cells $C_j^{+a}:=y_i(Q_j^{+a}/\sqrt n)$ lie in the open hemisphere $\{x_i>0\}$ and are closures of their interiors.
Since $y_i$ is $1$-Lipschitz (KLT (8.1)), $C_j^{+a}$ lies in the geodesic $a\sqrt m/\sqrt n$-neighbourhood of $C_j$; with KLT 8.3(c),(e) this gives
$$\#\{k:\delta(C^{+3}_j,C^{+3}_k)\le t/\sqrt n\}\le A_m(2(t+6\sqrt m)/s+2\sqrt m)^m,\qquad \sum_ke^{-n\delta(C_j^{+3},C_k^{+3})^2/(2\pi^2)}\le S_m'<\infty .\tag{2.2}$$
*(H2) Colouring.* By (2.2) and greedy colouring, for every $D\ge0$ the index set $J$ splits into $P(D)\le1+A_m(2(D+6\sqrt m)/s+2\sqrt m)^m$ classes with
$\delta(C^{+3}_j,C^{+3}_k)>D/\sqrt n$ inside each class. With $D=2\pi r$ (as $2\theta_0\sqrt n\le2\pi r$) the fields $F_r|_{C^{+2}_j}$, $j$ in one class,
are independent (KLT 6.3).
*(H3) Antipodal symmetry.* $Z(f)=-Z(f)$, so $x\mapsto-x$ permutes the components and $N(f;-A)=N(f;A)$.

(Saved 04:14 PST.)

## 3. Uniform estimates (replacing stationarity) [own proofs]

**Lemma 3.1 (complexified charts).** Let $n\ge1$, $c,c'\in\mathbb S^m$, $O:\mathbb R^k\to c^\perp$, $O':\mathbb R^{k'}\to c'^\perp$ linear isometries,
$\Phi=\Phi_{c,O}$, $\Phi'=\Phi_{c',O'}$, $w\in\mathbb C^k$, $w'\in\mathbb C^{k'}$.
(i) $\mathbb E|\Phi(w)|^2=(1+|w|^2/n)^n\le e^{|w|^2}$.
(ii) If $|\operatorname{Im}w|,|\operatorname{Im}w'|\le\sqrt n$, then $|\mathbb E\Phi(w)\Phi'(w')|$ and $|\mathbb E\Phi(w)\overline{\Phi'(w')}|$ are at most
$\exp\bigl(2|w|^2+2|w'|^2-n\delta(c,c')^2/\pi^2\bigr)$.
(iii) Let $D_k(\rho)=\{w\in\mathbb C^k:|w_l|\le\rho\ \forall l\}$ and $\Psi^*(\rho)=\max_{D_k(\rho)}|\Phi|$. Then $\mathbb E\Psi^*(\rho)^2\le4^ke^{4k\rho^2}$.
(iv) If $T_d$ is the Taylor polynomial of $\Phi|_{\mathbb R^k}$ at $0$ of degree $<d$ ($d\ge1$), then $\sup_{[-\rho,\rho]^k}|\Phi-T_d|\le C_k2^{-d/2}\Psi^*(2\rho)$, and
$\|D^2\Phi(t)\|_{\rm op}\le2k\,\Psi^*(\rho+2)$ for $t\in[-\rho-1,\rho+1]^k$.
(v) The real process $X(w,\varphi)=\operatorname{Re}(e^{i\varphi}\Phi(w))$ satisfies $\sup_\varphi X(w,\varphi)=|\Phi(w)|$ and
$|\operatorname{Cov}(X(w,\varphi),X'(w',\varphi'))|\le\max(|\mathbb E\Phi\Phi'|,|\mathbb E\Phi\overline{\Phi'}|)$.

*Proof.* (i) By (2.1), $\mathbb E|\Phi(w)|^2=(z\cdot\bar z)^n$, $z=c+Ow/\sqrt n$; as $c\perp O\mathbb C^k$ and $O$ is isometric, $z\cdot\bar z=1+|w|^2/n$.
(ii) Write $z=a+ib$, $a=c+O\operatorname{Re}w/\sqrt n$, $b=O\operatorname{Im}w/\sqrt n$, and $z'=a'+ib'$ likewise. Then
$z\cdot z'=(a\cdot a'-b\cdot b')+i(a\cdot b'+b\cdot a')$ and $z\cdot\bar z'=(a\cdot a'+b\cdot b')+i(b\cdot a'-a\cdot b')$, so both moduli squared are
$\le(|a\cdot a'|+|b||b'|)^2+(|a||b'|+|b||a'|)^2$. Put $\beta=|b|/|a|$, $\beta'=|b'|/|a'|$ (both $\le1$ since $|b|\le1\le|a|$) and
$\delta_a=\delta(a,a')$, so $|a\cdot a'|=|a||a'|\cos\delta_a$. Expanding, with $2\beta\beta'\le\beta^2+\beta'^2$ and $\beta^2\beta'^2\le(\beta^2+\beta'^2)/2$:
$$|z\cdot z'|^2,\ |z\cdot\bar z'|^2\le|a|^2|a'|^2\bigl(1-\sin^2\delta_a+\tfrac72(\beta^2+\beta'^2)\bigr).$$
Raise to the power $n/2$; use $|a|^2=1+|\operatorname{Re}w|^2/n$, $n\beta^2\le n|b|^2=|\operatorname{Im}w|^2$ and $1+y\le e^y$:
both moduli are $\le\exp(\frac12|\operatorname{Re}w|^2+\frac12|\operatorname{Re}w'|^2+\frac74(|\operatorname{Im}w|^2+|\operatorname{Im}w'|^2)-\frac n2\sin^2\delta_a)$. Since
$a-c\perp c$ has length $|\operatorname{Re}w|/\sqrt n$, $\delta(a,c)\le|\operatorname{Re}w|/\sqrt n$; $\delta$ is a metric on lines, so
$\sqrt n\delta_a\ge(\sqrt n\delta(c,c')-|\operatorname{Re}w|-|\operatorname{Re}w'|)_+$, and $(x-y)_+^2\ge x^2/2-y^2$ gives
$n\delta_a^2\ge n\delta(c,c')^2/2-2|\operatorname{Re}w|^2-2|\operatorname{Re}w'|^2$. With $\sin\delta_a\ge2\delta_a/\pi$:
$-\frac n2\sin^2\delta_a\le-\frac{2n\delta_a^2}{\pi^2}\le-\frac{n\delta(c,c')^2}{\pi^2}+\frac4{\pi^2}(|\operatorname{Re}w|^2+|\operatorname{Re}w'|^2)$; and $\frac12+\frac4{\pi^2}<2$, $\frac74<2$.
(iii) For $w\in D_k(\rho)$, Cauchy's formula on the torus $\{|\zeta_l|=2\rho\}$ ($|\zeta_l-w_l|\ge\rho$, $|d\zeta_l|=2\rho\,d\theta_l$) gives
$|\Phi(w)|\le2^k\operatorname{avg}_{\rm torus}|\Phi|$; square, use Cauchy–Schwarz, take expectations and (i) ($|\zeta|^2=4k\rho^2$ on the torus).
(iv) Cauchy's estimates on $D_k(2\rho)$ give $|\partial^\alpha\Phi(0)|/\alpha!\le\Psi^*(2\rho)(2\rho)^{-|\alpha|}$, so each monomial of degree $j$ is
$\le\Psi^*(2\rho)2^{-j}$ on $[-\rho,\rho]^k$; there are $\le(j+1)^{k-1}\le C'_k2^{j/2}$ of them, and $\sum_{j\ge d}C'_k2^{-j/2}\le C_k2^{-d/2}$. For the second
derivatives use Cauchy on $D(t,1)\subset D_k(\rho+2)$ ($\alpha!\le2$ for $|\alpha|=2$) and $\|\cdot\|_{\rm op}\le k\max|\text{entries}|$.
(v) $\mathbb E[\operatorname{Re}A\operatorname{Re}B]=\frac12\operatorname{Re}(\mathbb EA\bar B+\mathbb EAB)$ (BF-B (B2)). $\square$

*What this replaces.* In BF-B (B1)–(B2) stationarity gave $|\mathbb E\Psi(z)\Psi(w)|\le e^{-|a-c|^2/2+|b|^2+|d|^2}$. Lemma 3.1(ii) is the same bound with
Euclidean distance of centres replaced by $\sqrt n\,\delta(c,c')$; it is uniform in $n$, in the chart centres and in the slice dimension.
The polynomial $\Phi$ is its own analytic continuation (no white-noise complexification is needed).

**Lemma 3.2 (normalised values and gradients).** For $x\in\mathbb S^m$ and unit $a\perp x$ put $V_0(x)=f(x)$, $V_a(x)=n^{-1/2}\partial_af(x)$.
For an orthonormal frame of $x^\perp$ the vector $(V_0(x),V_{a_1}(x),\dots,V_{a_m}(x))$ is $N(0,I_{m+1})$ (KLT 7.3). For $n\ge3$, $x,y\in\mathbb S^m$, unit
$a\perp x$, $b\perp y$, $p\in\{0,a\}$, $q\in\{0,b\}$: $|\mathbb EV_p(x)V_q(y)|\le9e^{-n\delta(x,y)^2/\pi^2}$. Consequently, if $x_1,\dots,x_N\in\mathbb S^m$ satisfy
$$9(m+1)\textstyle\sum_{l'\ne l}e^{-n\delta(x_l,x_{l'})^2/\pi^2}\le\frac12\qquad(1\le l\le N),\tag{3.1}$$
then for any orthonormal frames the covariance matrix of the concatenated vectors $(V_0(x_l),V_{a_{l,1}}(x_l),\dots)$ and each principal submatrix
have smallest eigenvalue $\ge\frac12$, and each $D$-dimensional subvector has a density bounded by $\pi^{-D/2}$.

*Proof.* Differentiating $(x\cdot y)^n$: $\mathbb E\partial_af(x)f(y)=n(x\cdot y)^{n-1}(a\cdot y)$ and
$\mathbb E\partial_af(x)\partial_bf(y)=n(n-1)(x\cdot y)^{n-2}(a\cdot y)(x\cdot b)+n(x\cdot y)^{n-1}(a\cdot b)$. Here $|x\cdot y|=\cos\delta$ and $|a\cdot y|,|x\cdot b|\le\sin\delta$
($\delta=\delta(x,y)$). So with $y_*=\sqrt n\sin\delta$ all four entries are $\le(1+y_*+y_*^2)\cos^{n-2}\delta\le(1+y_*+y_*^2)e\,e^{-y_*^2/2}\le3e\,e^{-y_*^2/4}$
(using $\cos^{n-2}\delta\le e^{-(n-2)\sin^2\delta/2}$ and $(1+y+y^2)e^{-y^2/4}\le3$), and $y_*^2/4\ge n\delta^2/\pi^2$. Gershgorin (BF-B (B5)) and Cauchy interlacing give
the eigenvalue bound; the density of $N(0,\Sigma)$ in dimension $D$ is $\le(2\pi)^{-D/2}\det\Sigma^{-1/2}\le\pi^{-D/2}$. $\square$

**Lemma 3.3 (packing).** If $x_1,\dots,x_N\in\mathbb S^m$ are pairwise at projective distance $\ge D/\sqrt n$, $1\le D\le\sqrt n$, then for every
$x\in\mathbb S^m$ and $t\ge0$, $\#\{l:\sqrt n\,\delta(x,x_l)\le t\}\le B_m(1+2t/D)^m$. Hence $\sum_le^{-n\delta(x,x_l)^2/\pi^2}\le S^*_m$ and
$\sum_{l:\sqrt n\delta(x,x_l)\ge t_0}e^{-n\delta(x,x_l)^2/\pi^2}\le B_m\sum_{t\ge\lfloor t_0\rfloor}(3+2t)^me^{-t^2/\pi^2}\to0$ ($t_0\to\infty$), uniformly in $D\ge1$ and $n$.

*Proof.* The sets $\{y:\delta(y,x_l)<D/(2\sqrt n)\}$ (pairs of antipodal geodesic balls of radius $\le\frac12$) are disjoint, and those with
$\sqrt n\delta(x,x_l)\le t$ lie in $\{y:\delta(y,x)<(t+D/2)/\sqrt n\}$; compare volumes ($c_m\rho^m\le\operatorname{vol}B_d(\rho)\le C_m\rho^m$ for $\rho\le\pi$, and
$\operatorname{vol}\mathbb S^m\le C_m\rho^m$ for $\rho\ge\pi/2$). Then sum over unit shells. $\square$

**Lemma 3.4 (the normalised derivative field of the remainder).** On the unit tangent bundle $T^1\mathbb S^m=\{(x,a):x\in\mathbb S^m,a\perp x,|a|=1\}$ put
$H(x,a)=n^{-1/2}\partial_aG_r(x)$, a centred Gaussian field with continuous paths. For all $n\ge1$, $r\ge1$:
$|\mathbb EH(x,a)H(y,b)|\le C_\chi e^{-n\delta(x,y)^2/(2\pi^2)}$, $C_\chi$ depending only on $\chi$.

*Proof.* By KLT 6.2, $\mathbb EH(x,a)H(y,b)=\langle n^{-1/2}\partial_a\Phi_x,n^{-1/2}\partial_b\Phi_y\rangle_H$. Since $\Phi_x=\varphi_x\omega_x$, $\omega_x=1-\chi(\kappa_x)\in[0,1]$, and
$|n^{-1/2}\partial_a\kappa_x|\le4/r\le4$ wherever $\chi'(\kappa_x)\ne0$ (proof of KLT 7.2), pointwise
$|n^{-1/2}\partial_a\Phi_x(z)|\le(n!)^{-1/2}\bigl(\sqrt n|x\cdot z|^{n-1}|a\cdot z|+B|x\cdot z|^n\bigr)$, $B=4\|\chi'\|_\infty$. Differentiating
$G_r(-x)=(-1)^nG_r(x)$ gives $H(-y,b)=\pm H(y,b)$, so we may assume $t:=x\cdot y\ge0$. As in KLT 7.4 let $\alpha=\sqrt{(1+t)/2}$, $\beta=\sqrt{(1-t)/2}$, $p,q$
orthonormal with $x=\alpha p+\beta q$, $y=\alpha p-\beta q$, $P=p\cdot z$, $Q=q\cdot z$, $U=|P|^2$, $V=|Q|^2$ (independent $\mathrm{Exp}(1)$ under $\gamma$),
$a_0=\alpha^2=\cos^2\frac\delta2$, $b_0=\beta^2=\sin^2\frac\delta2$. Then $|x\cdot z||y\cdot z|\le a_0U+b_0V$ and $|x\cdot z|^2,|y\cdot z|^2\le2(a_0U+b_0V)$. With the
unit vectors $e=\beta p-\alpha q\perp x$, $e'=\beta p+\alpha q\perp y$ of $\Pi=\operatorname{span}(p,q)$, $a\cdot z=(a\cdot e)(e\cdot z)+a_\perp\cdot z_\perp$, where $z_\perp$ is the component of
$z$ orthogonal to $\Pi_{\mathbb C}$ (independent of $(P,Q)$), $|a\cdot e|,|a_\perp|\le1$, $|e\cdot z|^2\le2(b_0U+a_0V)$; likewise for $b\cdot z$ with $e'$. Integrating first in
$z_\perp$ ($\mathbb E|a_\perp\cdot z_\perp|^2\le1$) and using $(u+1)(v+1)\le u^2+v^2+2$, $\sqrt n|y\cdot z|(|e\cdot z|+1)\le\frac12|y\cdot z|^2+\frac n2(|e\cdot z|+1)^2$:
$$|\mathbb EH(x,a)H(y,b)|\le\frac{1}{n!}\mathbb E\Bigl[\bigl(n(4(b_0U+a_0V)+2)+2Bn(2(b_0U+a_0V)+1)\bigr)(a_0U+b_0V)^{n-1}+(2B+B^2)(a_0U+b_0V)^n\Bigr].$$
By the binomial formula and $\mathbb EU^iV^j=i!j!$: $\mathbb E(a_0U+b_0V)^N=N!\,S_N$, $S_N=\sum_{j\le N}a_0^jb_0^{N-j}$, and
$\mathbb E[(b_0U+a_0V)(a_0U+b_0V)^{n-1}]=(n-1)!\sum_{j<n}a_0^jb_0^{n-1-j}\bigl(b_0(j+1)+a_0(n-j)\bigr)$.
If $\delta\le\pi/3$: $a_0-b_0=\cos\delta\ge\frac12$, $b_0/a_0\le\frac13$, so $S_N\le2a_0^N$ and the last sum is $\le2nb_0a_0^{n-1}+\frac94a_0^n$; the whole bound is
$\le C_B(1+nb_0)a_0^{n-1}\le C_B(1+y)e^{-y}e^{1/4}$ with $y=n\sin^2\frac\delta2\ge n\delta^2/\pi^2$, hence $\le C'_Be^{-n\delta^2/(2\pi^2)}$. If $\pi/3<\delta\le\pi/2$:
$a_0\le\frac34$, $b_0\le\frac12$, every sum is $\le(n+1)^2(\frac34)^{n-1}$, and the bound is $\le C_Bn^3(\frac34)^{n}\le C''_Be^{-n/8}\le C''_Be^{-n\delta^2/(2\pi^2)}$. $\square$

*What this replaces.* BF-B §8 step (c) used the decay of $\partial_iq$ for the gradient of the planar remainder. Lemma 3.4 is the spherical
analogue, proved from the explicit kernels; KLT proved only the value bound (KLT 7.4). This is the one place where the derivative of $G_r$ must
decorrelate (it enters through the bad-cell count $D^+$ in §9).

(Saved 04:16 PST.)

## 4. Deterministic lemmas [own proofs; Lemma 4.1 transplanted from BF-B Lemma T]

For $u\in C^1$, a set $Q$ and $\eta>0$: $E_\eta(u;Q)=\#\{x\in Q:x$ a local extremum of $u$, $0<|u(x)|\le\eta\}$.

**Lemma 4.1 (tall and short components, dimension $k\ge2$).** Let $K\subset\mathbb R^k$ be compact and convex, $O\supset K$ open, $u\in C^2(O)$ with
$\nabla u\ne0$ on $Z(u)$. Then (i) $N(u;K)\le\#\{x\in K:x$ a local extremum of $u$, $u(x)\ne0\}$; (ii) if $P$ is a real polynomial of degree $\le D$
($D\ge1$) and $|u-P|\le\tau$ on $K$, then $N(u;K)\le2(D-1)^k+E_{2\tau}(u;K)$.

*Proof.* BF-B Lemma T, Steps 1–7, with these changes. Step 1: a component $\Gamma\subset K$ of $Z(u)$ is a compact connected embedded $C^2$
hypersurface; by the Jordan–Brouwer separation theorem $\mathbb R^k\setminus\Gamma$ has exactly two components, $D_\Gamma$ bounded and $E_\Gamma$ unbounded, with
$\partial D_\Gamma=\partial E_\Gamma=\Gamma$; open half-spaces replace half-planes, so $\bar D_\Gamma\subset\operatorname{conv}\Gamma\subset K$. Step 2: the flow-box map
$\Psi:\Gamma\times(-\mu,\mu)\to W_\Gamma$ is that of KLT 9.1 (the $m$-dimensional stability lemma), an injective local diffeomorphism with $u(\Psi(p,s))=s$;
$A^\pm=\Psi(\Gamma\times(0,\pm\mu))$ are connected. Steps 3–6 use only connectedness, boundaries and compactness and hold verbatim. Step 7 (a real
polynomial $p$ of degree $\le D$ has at most $(D-1)^k$ bounded components of $\{p>t\}$): for distinct bounded components $V_1,\dots,V_N$, $p=t$ on $\partial V_i$
(a boundary point with $p>t$ would have a neighbourhood in $\{p>t\}$ meeting $V_i$); with $p_a=p+a\cdot x$, $|a|$ small, $p_a$ has an interior maximum
$z_i\in V_i$ over $\bar V_i$, so $\nabla p(z_i)=-a$; by Sard choose $a$ with $-a$ a regular value of $\nabla p$. Then $z_1,\dots,z_N$ are distinct common zeros of
$g_l=\partial_lp+a_l$ ($l\le k$, degrees $\le D-1$) with invertible Jacobian $D^2p(z_i)$, hence isolated points of $\{g_1=\dots=g_k=0\}\subset\mathbb C^k$ (holomorphic
inverse function theorem). If some $g_l$ is a nonzero constant there are no common zeros; if some $g_l\equiv0$, row $l$ of $D^2p$ vanishes identically and
no $z_i$ exists; if $D=1$, $D^2p\equiv0$. Otherwise each isolated affine common zero is an irreducible component of $\bigcap_lV(G_l)\subset\mathbb P^k$ ($G_l$ the
homogenisation of $g_l$), and the refined Bézout theorem gives $N\le\prod_l\deg G_l\le(D-1)^k$. Steps 5–7 give (ii): short components ($|u(x_\Gamma)|\le2\tau$) are
counted by $E_{2\tau}$, tall ones injectively by bounded components of $\{\pm P>\tau\}$. $\square$

**Lemma 4.2 (minimal faces).** Let $\mathfrak F$ be a finite family of closed subsets $\sigma$ of $\mathbb S^m$, each with a dimension $\dim\sigma\in\{0,\dots,m\}$ and a
subset $\operatorname{relint}\sigma\subset\sigma$, such that $\sigma\setminus\operatorname{relint}\sigma$ is a union of members of $\mathfrak F$ of smaller dimension, and
$\operatorname{relint}\sigma=\sigma$ if $\dim\sigma=0$. Let $Z\subset\mathbb S^m$ be closed and disjoint from all $0$-dimensional members, and let $\mathcal G$ be a set of components
of $Z$ each of which meets $\bigcup_{\mathfrak F}\sigma$. For $\Gamma\in\mathcal G$ let $\sigma_\Gamma$ be a member of minimal dimension with $\Gamma\cap\operatorname{relint}\sigma_\Gamma\ne\varnothing$.
Then $\Gamma\cap\sigma_\Gamma\subset\operatorname{relint}\sigma_\Gamma$, the component $K_\Gamma$ of $Z\cap\sigma_\Gamma$ through a point of $\Gamma\cap\operatorname{relint}\sigma_\Gamma$ satisfies
$K_\Gamma\subset\Gamma\cap\operatorname{relint}\sigma_\Gamma$, and $\Gamma\mapsto(\sigma_\Gamma,K_\Gamma)$ is injective. Hence
$$\#\mathcal G\le\sum_{\sigma\in\mathfrak F,\ \dim\sigma\ge1}\#\{\text{components of }Z\cap\sigma\text{ contained in }\operatorname{relint}\sigma\}.$$

*Proof.* If $\Gamma$ met $\sigma_\Gamma\setminus\operatorname{relint}\sigma_\Gamma$, it would meet a member of smaller dimension, hence (descending) the relative interior of a
member of smaller dimension, or a $0$-dimensional member; both are excluded. Every point of $\bigcup\sigma$ lies in the relative interior of some member
(descend), so $\sigma_\Gamma$ exists. $K_\Gamma$ is a connected subset of $Z$ through a point of $\Gamma$, so $K_\Gamma\subset\Gamma$; and $K_\Gamma\subset\sigma_\Gamma$. The $\Gamma$
are disjoint, so the $K_\Gamma$ are distinct. $\square$

*Counting the right-hand side.* If $\sigma$ is the image of a closed $k$-dimensional box (or face) under a chart that maps affine $k$-planes into great
$k$-spheres, and $\operatorname{relint}\sigma$ is the image of the relative interior, then $\operatorname{relint}\sigma$ is open in the great $k$-sphere $S_\sigma\supset\sigma$, and by locality
(KLT 9.2(a)) a component of $Z(f)\cap\sigma$ contained in $\operatorname{relint}\sigma$ is a component of $Z(f|_{S_\sigma})$. So the summand is at most
$$N_\sigma:=\#(Z(f)\cap\sigma)\ (\dim\sigma=1),\qquad N_\sigma:=N(f|_{S_\sigma};\sigma)\ (\dim\sigma\ge2).\tag{4.1}$$
For $\dim\sigma=m$, $N_\sigma=N(f;\sigma)$, and a component $\Gamma$ with $\dim\sigma_\Gamma=m$ satisfies $\Gamma=K_\Gamma\subset\operatorname{relint}\sigma_\Gamma$ (a component of $Z(f)\cap\sigma$
contained in the open set $\operatorname{relint}\sigma$ is a component of $Z(f)$).

**Box complexes on cells.** Let $s\ge16$, $n\ge n_*(s)$ large, cells as in KLT §8, and $h\in(0,\frac14]$. For $j=(i,k)\in J$ with lower corner $p_j$ of $Q_j$, partition
$[-2,s'+2]$ into: $[-2,0]$ in $\lceil2/h\rceil$ equal parts, $[0,s']$ in $\lceil s'/h\rceil$ equal parts, $[s',s'+2]$ in $\lceil2/h\rceil$ equal parts (all of length in
$[h/2,h]$). The product partition, shifted by $p_j$, is a box complex $\mathcal K_j(h)$ on $Q_j^{+2}$; $Q_j$, $\partial Q_j$ and the *collar* $\overline{Q_j^{+2}\setminus Q_j}$ are
unions of its faces. Its faces are mapped by $Y_i=y_i(\cdot/\sqrt n)$ into $C_j^{+2}$; we write $\sigma$ also for $Y_i(\sigma)$, with $\operatorname{relint}$ the image of the
relative interior; the family of faces of $\mathcal K_j(h)$, or of any subcomplex, satisfies the hypothesis of Lemma 4.2. Counts:
$$\#\{\text{faces of }\mathcal K_j(h)\}\le3^m\bigl((s+8)/h\bigr)^m,\quad\#\{\text{boxes in the collar}\}\le C_mh^{-m}s^{m-1},\quad\#\{\text{faces in }\partial Q_j\}\le C_m(s/h)^{m-1}.\tag{4.2}$$

**Lemma 4.3 (faces in centred charts; local finiteness).** Let $\sigma\in\mathcal K_j(h)$ have dimension $k\ge1$ and centre $u_\sigma$, put $c_\sigma=Y_i(u_\sigma)$, and let $T_\sigma$ be the map of
KLT 8.1 with base point $u_\sigma$ (admissible by (H1)). (a) $T_\sigma$ maps $\sigma$ onto a compact convex set $K'_\sigma$ in the $k$-dimensional linear subspace $L_\sigma(E_\sigma)$
($E_\sigma$ the direction space of $\sigma$, $L_\sigma=DT_\sigma(u_\sigma)$), and $K'_\sigma\subset\bar B(0,2\operatorname{diam}\sigma)$ once $\sqrt n\ge2\operatorname{diam}\sigma$. With a linear isometry
$O_\sigma:\mathbb R^k\to c_\sigma^\perp$ onto $O L_\sigma(E_\sigma)$ ($O$ the isometry in $T_\sigma$), $\sigma=\psi_{c_\sigma,O_\sigma}(K_\sigma)$ for a compact convex $K_\sigma\subset\mathbb R^k$, $|K_\sigma|\le2\operatorname{diam}\sigma$,
and $S_\sigma=S_{c_\sigma,O_\sigma}$. Hence $N_\sigma=N(\Phi_{c_\sigma,O_\sigma}|_{\mathbb R^k};K_\sigma)$ ($k\ge2$) and $N_\sigma=\#\{t\in K_\sigma:\Phi_{c_\sigma,O_\sigma}(t)=0\}$ ($k=1$).
The same holds for $k=m$, $\sigma=Q_j^{+2}$, base point the centre $u_j$ of $Q_j$: $C_j^{+2}=\psi_{c_j,O_j}(K_j)$ with $K_j$ compact convex, $K_j\subset\bar B(0,\rho_s)$, $\rho_s=\sqrt m(s+4)$.
(b) For every $x\in\mathbb S^m$ and $t\ge0$: $\#\{\sigma\in\bigcup_j\mathcal K_j(h):\sqrt n\,\delta(x,c_\sigma)\le t\}\le A_{m,h}(1+t)^{2m}$, with $A_{m,h}$ independent of $s\ge16$ and $n$.

*Proof.* (a) $T_\sigma$ is linear-fractional with $T_\sigma(u_\sigma)=0$: $T_\sigma(u)=(Mu+m_0)/(\ell\cdot u+l_0)$ with $Mu_\sigma+m_0=0$, so for $u\in u_\sigma+E_\sigma$ the numerator
lies in the linear space $ME_\sigma$, and $T_\sigma(u_\sigma+E_\sigma)\subset ME_\sigma=L_\sigma(E_\sigma)$; linear-fractional maps send segments to segments where the denominator is
positive, so convexity is preserved; $|T_\sigma(u_\sigma+\delta')|\le|\delta'|/(1-|\delta'|/\sqrt n)$ (KLT Prop. B proof). By KLT 8.1(a), $Y_i=\psi_{c_\sigma,O}\circ T_\sigma$; restrict to
$L_\sigma(E_\sigma)\cong\mathbb R^k$. The identities for $N_\sigma$ follow from §2.1 (counts in charts) applied on $S_\sigma$.
(b) Faces of $\mathcal K_j(h)$ have centres $c_\sigma\in C^{+2}_j\subset\{x_i\ge(1+4m)^{-1/2}\}$. On this set the inverse chart $x\mapsto\sqrt n(x/x_i-e_i)$ is
$2(1+4m)\sqrt n$-Lipschitz for the chordal, hence the geodesic, distance. Let $t\le\pi\sqrt n/8$. Cells $j$ with $\delta(x,C_j^{+2})\le t/\sqrt n$ number at most
$A_m(2t+14\sqrt m)^m$ by (2.2); for each such $j$ the relevant centres are within geodesic distance $2t/\sqrt n$ of each other (all near the same one of
$\pm x$, as $\operatorname{diam}C_j^{+2}\le\sqrt m(s+4)/\sqrt n<\pi/8$ for large $n$), hence their chart centres lie in a ball of radius $4(1+4m)t$; face centres of
$\mathcal K_j(h)$ form a product grid of spacing $\ge h/4$, so there are $\le(32(1+4m)t/h+1)^m$ of them. If $t>\pi\sqrt n/8$, the total number of faces,
$\le|J|3^m((s+8)/h)^m\le C_mh^{-m}n^{m/2}$ (KLT 8.3(b)), is $\le C'_mh^{-m}t^m$. $\square$

*Consequence (colouring).* By Lemma 4.3(b) and greedy colouring, for every $D\ge1$ the faces of $\bigcup_j\mathcal K_j(h)$ (of any fixed set of dimensions) split
into $P\le1+A_{m,h}(1+D)^{2m}$ classes whose centres are pairwise at projective distance $>D/\sqrt n$; $P$ does not depend on $s$.

(Saved 04:19 PST.)

## 5. Zeros on arcs: joint exponential moments [transplant of BF-B Proposition E]

An *arc family* is a finite family $\mathfrak E$ of triples $e=(c_e,a_e,I_e)$: $c_e\in\mathbb S^m$, $a_e\perp c_e$ a unit vector ($O_e:t\mapsto ta_e$, $k=1$), and
$I_e\subset[-\frac12,\frac12]$ a compact interval; $\Phi_e:=\Phi_{c_e,O_e}$ (a polynomial in one complex variable) and $N_e:=\#(Z(f)\cap\psi_{c_e,O_e}(I_e))=\#\{t\in I_e:\Phi_e(t)=0\}$.
By Lemma 4.3(a), every edge $\sigma$ of $\mathcal K_j(h)$ ($h\le\frac14$) is of this form with $I_\sigma=K_\sigma\subset[-2\operatorname{diam}\sigma,2\operatorname{diam}\sigma]\subset[-\frac12,\frac12]$ and $N_\sigma=N_e$.

**Proposition 5.1.** Let $A\ge1$. There are $\theta_E>0$ and $C_E<\infty$, depending only on $m$ and $A$, such that for all $n\ge1$ and every arc family with
$$\#\{e'\in\mathfrak E:\sqrt n\,\delta(c_e,c_{e'})\le t\}\le A(1+t)^{2m}\qquad(e\in\mathfrak E,\ t\ge0),\tag{5.1}$$
and every $E\subset\mathfrak E$: $\mathbb E\exp(\theta_E\sum_{e\in E}N_e)\le C_E^{|E|}$. Consequently $\mathbb P\{N_e\ge k_e\ \forall e\in E\}\le\prod_{e\in E}C_Ee^{-\theta_Ek_e}$ for all integers $k_e\ge0$.

*Proof.* Almost surely $\Phi_e(0)=f(c_e)\ne0$ for all $e$. Jensen's formula (BF-B (B6)) on the unit disc, each zero in $\{|\zeta|\le\frac12\}$ contributing $\ge\log2$, gives
$N_e\le\log_2(\Psi^*_e/|f(c_e)|)$ with $\Psi^*_e=\max_{|\zeta|\le1}|\Phi_e(\zeta)|$. With $a=\theta/\log2$ and Cauchy–Schwarz,
$$\mathbb Ee^{\theta\sum_EN_e}\le\Bigl(\mathbb E\prod_E(\Psi^*_e)^{2a}\Bigr)^{1/2}\Bigl(\mathbb E\prod_E|f(c_e)|^{-2a}\Bigr)^{1/2}.$$
*First factor.* Let $\mathsf m^2:=4e^4\ge\sup_e\mathbb E(\Psi^*_e)^2$ (Lemma 3.1(iii), $k=1$, $\rho=1$). By AM–GM, $\prod_E(\Psi^*_e)^{2a}\le(\Upsilon^2/|E|)^{a|E|}$ with
$\Upsilon=(\sum_E(\Psi^*_e)^2)^{1/2}=\sup\{\sum_E\beta_eX_e(\zeta_e,\varphi_e):\beta\ge0,\ |\beta|\le1,\ |\zeta_e|\le1,\ \varphi_e\in\mathbb R\}$, a supremum of a centred Gaussian family
(Lemma 3.1(v); countably many parameters suffice by continuity). By Lemma 3.1(ii),(v) ($|\zeta|\le1\le\sqrt n$) and Schur's test, every member has variance
$\le\sigma_E^2:=e^4\sup_e\sum_{e'}e^{-n\delta(c_e,c_{e'})^2/\pi^2}\le e^4A\sum_{t\ge0}(2+t)^{2m}e^{-t^2/\pi^2}$ (group $e'$ by $\lfloor\sqrt n\delta\rfloor$ and use (5.1)).
Also $\mathbb E\Upsilon\le(\mathbb E\Upsilon^2)^{1/2}\le\mathsf m|E|^{1/2}$. With $Y=(\Upsilon-\mathbb E\Upsilon)_+$, Borell–TIS gives $\mathbb P\{Y>u\}\le e^{-u^2/(2\sigma_E^2)}$, and
$\Upsilon^2/|E|\le2\mathsf m^2+2Y^2/|E|$, so $\mathbb E(\Upsilon^2/|E|)^{a|E|}\le(2\mathsf m^2)^{a|E|}\mathbb E\exp(aY^2/\mathsf m^2)\le2(2\mathsf m^2)^{a|E|}$ provided $a\le\mathsf m^2/(4\sigma_E^2)$
(as $\mathbb Ee^{Y^2/(4\sigma^2)}\le1+\int_0^\infty\frac{u}{2\sigma^2}e^{u^2/(4\sigma^2)}e^{-u^2/(2\sigma^2)}du=2$).
*Second factor.* Choose $D=D(m,A)\ge1$ with $A\sum_{t\ge\lfloor D\rfloor}(2+t)^{2m}e^{-2t^2/\pi^2}\le\frac12$; by (5.1) and greedy colouring split $E$ into $P_E\le1+A(1+D)^{2m}$
classes with centres pairwise at projective distance $>D/\sqrt n$. Hölder over the classes reduces to $\mathbb E\prod_{E_l}|f(c_e)|^{-b}$, $b=2aP_E$. In a class,
$(f(c_e))$ is $N(0,\Sigma)$ with $\Sigma_{ee}=1$, $|\Sigma_{ee'}|=|c_e\cdot c_{e'}|^n=\cos^n\delta\le e^{-2n\delta^2/\pi^2}$; Gershgorin and interlacing give marginal densities
$\le\pi^{-|B|/2}$ for every sub-vector indexed by $B$. Using $|x|^{-b}\le|x|^{-b}1_{|x|\le1}+1$ and expanding the product,
$\mathbb E\prod_{E_l}|f(c_e)|^{-b}\le\sum_{B\subset E_l}\pi^{-|B|/2}(2/(1-b))^{|B|}\le4^{|E_l|}$ if $b\le\frac12$. Hence the second factor is $\le4^{|E|}$ when $2aP_E\le\frac12$.
With $\theta_E=\log2\cdot\min(\mathsf m^2/(4\sigma_E^2),1/(4P_E))$ and $C_E=2\sqrt2(2\mathsf m^2)^{a/2}$ the claim follows; the tail bound is Chebyshev's inequality. $\square$

*What this replaces.* BF-B Proposition E used stationarity for the covariance bounds (B1)–(B2) and a lattice of centres. Here Lemma 3.1 supplies
the covariance bounds and the abstract local finiteness (5.1) replaces the lattice; the values $f(c_e)$ are handled with the exact covariance $(c_e\cdot c_{e'})^n$.

## 6. Joint tails for components in slices [transplant of BF-B Proposition J and Lemma C]

**Proposition 6.1.** Fix $k\in\{2,\dots,m\}$ and $\rho\ge1$. There are $D_0\ge1$, $C_J<\infty$, $c_J>0$ and $n_J$, depending only on $m,k,\rho$, such that for all
$n\ge n_J$: for every finite family $(c_a,O_a,K_a)_{a\in\mathcal A}$ with $c_a\in\mathbb S^m$, $O_a:\mathbb R^k\to c_a^\perp$ a linear isometry, $K_a\subset\bar B(0,\rho)\subset\mathbb R^k$
compact convex, and $\delta(c_a,c_b)\ge D_0/\sqrt n$ ($a\ne b$), the counts $N_a:=N(u_a;K_a)$, $u_a:=\Phi_{c_a,O_a}|_{\mathbb R^k}$, satisfy for all integers $k_a\ge1$
$$\mathbb P\{N_a\ge k_a\ \forall a\in\mathcal A\}\le\prod_{a\in\mathcal A}C_J\exp(-c_Jk_a^{1/k}).$$
($N_a=N(f|_{S_a};\psi_a(K_a))$ with $S_a=S_{c_a,O_a}$, $\psi_a=\psi_{c_a,O_a}$, by §2.1; the events are measurable by (B11).)

*Proof.* *Regularity.* $f|_{S_a}$ is Kostlan's ensemble on $\mathbb S^k$, so a.s. it has no point with $f=0=\nabla_{S_a}f$ (KLT 10.2, last clause, applied on $\mathbb S^k$);
since $u_a=g\cdot f\circ\psi_a$ with $g(w)=(1+|w|^2/n)^{n/2}>0$ and $D\psi_a$ injective, a.s. $\nabla u_a\ne0$ on $Z(u_a)$ for all $a$.
*Reduction.* There is $k_0(m,k,\rho)$ such that it suffices to treat $k_a\ge k_0$ for all $a$: indices with $k_a<k_0$ are dropped from the event, and $C_J\ge e^{c_Jk_0^{1/k}}$.
*Step 1 (Taylor and Lemma 4.1).* Let $d_a=2+\lfloor(k_a/4)^{1/k}\rfloor$, so $2(d_a-2)^k\le k_a/2$. Let $P_a$ be the Taylor polynomial of $u_a$ at $0$ of degree $<d_a$, and
$\Psi^*_a=\max_{D_k(2\rho+2)}|\Phi_{c_a,O_a}|$. By Lemma 3.1(iv), $|u_a-P_a|\le\tau_a:=C_k2^{-d_a/2}\Psi^*_a$ on $[-\rho,\rho]^k\supset K_a$. Lemma 4.1(ii) ($D=d_a-1$) gives
$N_a\le k_a/2+E_{2\tau_a}(u_a;K_a)$. So on $\{N_a\ge k_a\}$ there is $x\in K_a$ with $\nabla u_a(x)=0$ and $0<|u_a(x)|\le2\tau_a$.
*Step 2 (two events; BF-B Lemma C in dimension $k$).* Put $t_a=2^{d_a/(4(k+1))}$, $\Lambda_a=2kt_a$, $\eta_a=2C_k2^{-d_a/2}t_a$, $\vartheta_a=\eta_a/(\Lambda_a\sqrt k)$; for $k_a\ge k_0$,
$\eta_a\le\Lambda_a$. Let $\alpha_a=\{\Psi^*_a>t_a\}$ and $\gamma_a=\{\exists y\in\vartheta_a\mathbb Z^k\cap(K_a+\bar B(0,1)):|u_a(y)|\le2\eta_a,\ |\nabla u_a(y)|\le\eta_a\}$. Off $\alpha_a$:
$|u_a(x)|\le\eta_a$ and, by Lemma 3.1(iv), $\|D^2u_a\|\le2k\Psi^*_a\le\Lambda_a$ on $[-\rho-1,\rho+1]^k\supset K_a+\bar B(0,1)$. The nearest $y\in\vartheta_a\mathbb Z^k$ to $x$ has
$|y-x|\le\vartheta_a\sqrt k/2=\eta_a/(2\Lambda_a)\le\frac12$, so $|\nabla u_a(y)|\le\eta_a/2$ and $|u_a(y)|\le\eta_a+\eta_a^2/(8\Lambda_a)\le2\eta_a$. Hence a.s. $\{N_a\ge k_a\}\subset\alpha_a\cup\gamma_a$.
*Step 3 ($\alpha$).* Let $\mathsf m_\alpha=2^ke^{2k(2\rho+2)^2}\ge\sup_a\mathbb E\Psi^*_a$ (Lemma 3.1(iii)) and assume $t_a\ge2\mathsf m_\alpha$ ($k_a\ge k_0$). For $S\subset\mathcal A$ let
$T=(\sum_St_a^2)^{1/2}$, $\beta_a=t_a/T$, $\Upsilon=\sum_S\beta_a\Psi^*_a$, the supremum of the centred Gaussian family $\sum_S\beta_aX_a(w_a,\varphi_a)$, $w_a\in D_k(2\rho+2)$. For $n\ge n_J$,
$|\operatorname{Im}w_a|\le\sqrt k(2\rho+2)\le\sqrt n$, so Lemma 3.1(ii),(v), Schur's test and Lemma 3.3 ($D_0\ge1$) bound every variance by
$\sigma_\alpha^2:=e^{16k(\rho+1)^2}S^*_m$. As $\mathbb E\Upsilon\le\mathsf m_\alpha\sum\beta_a\le T/2$ and $\Upsilon>T$ on $\bigcap_S\alpha_a$, Borell–TIS gives
$\mathbb P(\bigcap_S\alpha_a)\le e^{-T^2/(8\sigma_\alpha^2)}=\prod_Se^{-t_a^2/(8\sigma_\alpha^2)}$.
*Step 3 ($\gamma$).* Fix grid points $y_a\in\vartheta_a\mathbb Z^k\cap\bar B(0,\rho+1)$ ($a\in S$) and put $x_a=\psi_a(y_a)$, $W_a=(f(x_a),n^{-1/2}\nabla_{S_a}f(x_a))$ in an orthonormal
frame of $T_{x_a}S_a$ (a sub-vector of the vector of Lemma 3.2 at $x_a$). By the chain rule $(u_a(y_a),\nabla u_a(y_a))=M_aW_a$ with
$M_a=\begin{pmatrix}g&0\\\nabla g&g\,(\sqrt nD\psi_a(y_a))^{T}\end{pmatrix}$, $g\ge1$, and $\sqrt nD\psi_a(y_a)$ has singular values in $[(1+|y_a|^2/n)^{-1},1]\subset[\frac12,1]$ (KLT (8.1) for the
gnomonic chart, restricted to the slice), so $|\det M_a|\ge2^{-k}$. Since $\psi_a$ is $n^{-1/2}$-Lipschitz, $\delta(x_a,c_a)\le(\rho+1)/\sqrt n$, so the $x_a$ are
$D_1/\sqrt n$-separated with $D_1=D_0-2\rho-2$. Choose $D_1(m)\ge1$ with $9(m+1)B_m\sum_{t\ge\lfloor D_1\rfloor}(3+2t)^me^{-t^2/\pi^2}\le\frac12$ and $D_0=D_1+2\rho+2$: then
(3.1) holds (Lemma 3.3), $(W_a)_{a\in S}$ has density $\le\pi^{-(k+1)|S|/2}$ (Lemma 3.2), and $(u_a(y_a),\nabla u_a(y_a))_{a\in S}$ has density $\le2^{k|S|}\pi^{-(k+1)|S|/2}$. So the
probability that all $|u_a(y_a)|\le2\eta_a$, $|\nabla u_a(y_a)|\le\eta_a$ is $\le\prod_SC_k\eta_a^{k+1}$. There are $\le\prod_S(4(\rho+1)/\vartheta_a)^k$ choices of grid points; hence
$\mathbb P(\bigcap_S\gamma_a)\le\prod_SC_k(\rho+1)^kk^{k/2}\Lambda_a^k\eta_a=\prod_Sg_a$, $g_a:=C_{k,\rho}2^{-d_a/4}$ (as $\Lambda_a^k\eta_a=C'_k2^{-d_a/2}t_a^{k+1}=C'_k2^{-d_a/4}$).
*Step 4.* $\bigcap_{\mathcal A}(\alpha_a\cup\gamma_a)=\bigcup_{\mathcal A=A\sqcup G}(\bigcap_A\alpha_a\cap\bigcap_G\gamma_a)$ and $\mathbb P(U\cap V)\le(\mathbb P(U)\mathbb P(V))^{1/2}$, so
$\mathbb P\{N_a\ge k_a\ \forall a\}\le\prod_a(e^{-t_a^2/(16\sigma_\alpha^2)}+g_a^{1/2})\le\prod_aC''2^{-d_a/8}\le\prod_aC''\exp(-\tfrac{\log2}8(k_a/4)^{1/k})$. $\square$

*What this replaces.* BF-B Proposition J used translation invariance (identical laws on all squares, density of the planar value/gradient vector).
Here the chart polynomials $\Phi_{c,O}$ are uniformly controlled by Lemma 3.1 (Borell–TIS step), and the joint density comes from Lemma 3.2 (Gershgorin
for normalised values and gradients at separated points) and the explicit Jacobian $M_a$. The planar degree count $(d-2)^2$ becomes $(d-2)^k$ (Lemma 4.1),
which produces the exponent $1/k$.

**Corollary 6.2 (uniform single-face means).** For $k\in\{2,\dots,m\}$, $\rho\ge1$, $n\ge n_J$ and $(c,O,K)$ as in Proposition 6.1,
$\mathbb EN(\Phi_{c,O}|_{\mathbb R^k};K)\le C_*(m,k,\rho):=\sum_{l\ge1}C_Je^{-c_Jl^{1/k}}$. For a single arc $e$ ($A=1$ in (5.1)), $\mathbb EN_e\le\theta_E^{-1}\log C_E$.

**Corollary 6.3 (faces of mixed dimensions).** Fix $h\in(0,\frac14]$ and $k_{\max}\in\{1,\dots,m\}$; let $\mathfrak F_h$ be the set of faces $\sigma$ of $\bigcup_{j\in J}\mathcal K_j(h)$ with
$1\le\dim\sigma\le k_{\max}$. There are $D_F\ge1$, $C_F$, $c_F>0$, $n_F$ depending only on $m,h,k_{\max}$ (not on $s$) such that for $n\ge\max(n_F,n_*(s))$, every
$B\subset\mathfrak F_h$ whose centres are pairwise at projective distance $>D_F/\sqrt n$, and all integers $k_\sigma\ge1$:
$\mathbb P\{N_\sigma\ge k_\sigma\ \forall\sigma\in B\}\le\prod_{\sigma\in B}C_F\exp(-c_Fk_\sigma^{1/k_{\max}})$.

*Proof.* By Lemma 4.3(a), $N_\sigma$ is a slice count with $K_\sigma\subset\bar B(0,2\sqrt mh)\subset\bar B(0,\sqrt m)$. Split $B=\bigsqcup_{d\le k_{\max}}B_d$ by dimension and let $E_d$ be the
event for $B_d$. For $d\ge2$ use Proposition 6.1 ($k=d$, $\rho=\sqrt m$, $D_F\ge D_0$); for $d=1$ use Proposition 5.1 for the arc family of all edges of
$\bigcup_j\mathcal K_j(h)$, which satisfies (5.1) with $A=A_{m,h}$ by Lemma 4.3(b). Then $\mathbb P(\bigcap_dE_d)\le\min_d\mathbb P(E_d)\le\prod_d\mathbb P(E_d)^{1/k_{\max}}$, and
$k^{1/d}\ge k^{1/k_{\max}}$, $k\ge k^{1/k_{\max}}$ for $k\ge1$. $\square$

## 7. Truncated sums with joint stretched-exponential tails [transplant of BF-B Lemmas H, H′]

**Lemma 7.1.** Let $a\in(0,1]$, $C\ge1$, $c>0$, $P\in\mathbb N$, $\eta>0$. Let $(S_j)_{j\in J}$ be $\mathbb Z_{\ge0}$-valued, $J=J_1\sqcup\dots\sqcup J_P$, and assume that for each $l$,
each $B\subset J_l$ and all integers $k_j\ge1$: $\mathbb P\{S_j\ge k_j\ \forall j\in B\}\le\prod_BCe^{-ck_j^a}$.
(i) There is $M_0=M_0(C,c,a,\eta,P)$ such that for all integers $M\ge M_0$ and $|J|\ge P/\eta$:
$\mathbb P\{\sum_J(S_j-M)_+\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$.
(ii) If $\eta\ge\eta_0(C,c,a,P):=2PC\sum_{k\ge1}e^{-(c/2)k^a}$ and $|J|\ge P/\eta$, then $\mathbb P\{\sum_JS_j\ge\eta|J|\}\le P\exp(-\frac c8(\eta|J|/P)^a)$.

*Proof.* Let $Y_j=(S_j-M)_+$ ($M=0$ in (ii)), $x=\eta|J|/P\ge1$, $\theta=\frac c4x^{a-1}$. If $\sum_JY_j\ge\eta|J|$ then $\sum_{J_l}\min(Y_j,x)\ge x$ for some $l$ (if every class
sum is $<x$, then every $Y_j<x$, so $\min(Y_j,x)=Y_j$ and $\sum_JY_j<Px=\eta|J|$). For an integer $y\ge0$,
$e^{\theta\min(y,x)}=1+\sum_{k\ge1}w_k1_{y\ge k}$ with $w_k=e^{\theta\min(k,x)}-e^{\theta\min(k-1,x)}\in[0,\theta e^{\theta\min(k,x)}]$, and $w_k=0$ for $k>x+1$. For $k\le x+1$,
$\theta\min(k,x)\le\frac c4k^a$ (if $k\le x$: $x^{a-1}k=k^a(k/x)^{1-a}\le k^a$; if $x<k$: $\theta x=\frac c4x^a\le\frac c4k^a$). Expanding the product and using the joint
tail hypothesis with $k_j'=M+k_j$:
$\mathbb E\prod_{J_l}e^{\theta\min(Y_j,x)}\le(1+\beta)^{|J_l|}$, $\beta=\sum_{k\ge1}\theta e^{(c/4)k^a}Ce^{-c(M+k)^a}$. In (ii), $\beta\le\theta C\sum_ke^{-(c/2)k^a}=\theta\eta_0/(2P)\le\theta\eta/(2P)$. In (i),
$(M+k)^a\ge2^{a-1}(M^a+k^a)$ and $2^{a-1}>\frac12$, so $\beta\le\theta A_M$ with $A_M=Ce^{-c2^{a-1}M^a}\sum_ke^{-c(2^{a-1}-1/4)k^a}\to0$; take $M_0$ with $A_{M_0}\le\eta/(2P)$.
In both cases Chebyshev gives $\mathbb P\{\sum_{J_l}\min(Y_j,x)\ge x\}\le e^{-\theta x}(1+\beta)^{|J_l|}\le e^{-\theta x+\theta\eta|J|/(2P)}=e^{-\theta x/2}=e^{-(c/8)x^a}$; sum over $l$. $\square$

*What this replaces.* BF-B Lemmas H, H′ (truncation of the cell counts at level $M$, tails $e^{-ck^{1/2}}$ in the plane). Lemma 7.1 is the same argument
for a general exponent $a$; part (ii) ($M=0$) is used for the boundary term, whose mean is small because there are few boundary faces.

(Saved 04:24 PST.)

## 8. Cells: decomposition, comparison with $F_r$, and the mean [own; bookkeeping transplanted from BF-B §8]

Throughout, $s\ge16$, $n\ge n_*(s)$, the cells $C_j=Y_i(Q_j)$ ($j=(i,k)\in J$) are those of KLT 8.3, $h\in(0,\frac14]$, and $\mathcal K_j(h)$ is the box complex of §4.
Recall $V_n/(2s^m)\le|J|\le V_n/(2v_{\min})$ (KLT 8.3(a),(b)). Let
$B_+:=\#\{\text{components of }Z(f)\text{ meeting }\bigcup_j\partial C_j\}$ ($\partial C_j:=Y_i(\partial Q_j)$), $\mathfrak F_\partial:=\bigcup_j\{\sigma\in\mathcal K_j(\frac14):\sigma\subset\partial Q_j,\ \dim\sigma\ge1\}$,
$S_j:=N(f;C_j^{+2})=N(f^{(i)};Q_j^{+2})$, and for $\delta\in(0,1]$, $h_\delta:=\min(\frac14,\frac{\delta}{2\sqrt m})$ and $S^{(\delta)}_j:=\sum\{N_\sigma:\sigma\in\mathcal K_j(h_\delta),\ 1\le\dim\sigma\le m-1\}$.

**Lemma 8.1 (decomposition).** Almost surely:
(a) $N(f)\le2\sum_jN(f;C_j)+2B_+$; (b) $B_+\le\sum_{\sigma\in\mathfrak F_\partial}N_\sigma$; (c) $N^{\ge\delta}(f)\le2\sum_jN^{\ge\delta}(f;C_j)+2B_+$;
(d) $R_j:=N(f;C_j^{+2})-N(f;\operatorname{int}C_j)\le\sum\{N_\sigma:\sigma$ a face of a box of $\mathcal K_j(\frac14)$ contained in the collar, $\dim\sigma\ge1\}$;
(e) $N^{\ge\delta}(f;C_j^{+2})\le S^{(\delta)}_j$.

*Proof.* (a) The $2|J|$ sets $\pm\operatorname{int}C_j$ are disjoint and open and the $\pm C_j$ cover $\mathbb S^m$ (KLT 8.3(a)). A component of $Z(f)$ lies in one of them or
meets $\bigcup_j\partial(\pm C_j)$. The first kind is counted by $\sum_j(N(f;\operatorname{int}C_j)+N(f;-\operatorname{int}C_j))=2\sum_jN(f;\operatorname{int}C_j)$ (H3); the second kind by
$B_++B_-$, with $B_-=B_+$ by (H3). (b) Lemma 4.2 with $\mathfrak F=\mathfrak F_\partial$ together with the vertices of the faces in $\partial Q_j$ (a.s. $f\ne0$ at these countably many
points), $Z=Z(f)$, $\mathcal G$ = the components meeting $\bigcup_j\partial C_j=\bigcup_{\mathfrak F}\sigma$; overlaps between members coming from different $j$ are allowed by
Lemma 4.2. Then (4.1). (c) As (a); $x\mapsto-x$ is an isometry, so $N^{\ge\delta}(f;-C_j)=N^{\ge\delta}(f;C_j)$. (d) A component $\Gamma\subset C_j^{+2}$ with $\Gamma\not\subset\operatorname{int}C_j$
either misses $\operatorname{int}C_j$, so it lies in $Y_i(\overline{Q_j^{+2}\setminus Q_j})$, or meets $\operatorname{int}C_j$ and its complement, hence $\partial C_j$; in both cases it meets the union of
the collar boxes. Apply Lemma 4.2 to the faces of the collar boxes and use (4.1). (e) A box of $\mathcal K_j(h_\delta)$ has chart diameter $\le\sqrt mh_\delta\le\delta/2$, and $Y_i$
is $n^{-1/2}$-Lipschitz, so a component of geodesic diameter $\ge\delta/\sqrt n$ cannot lie in the relative interior of a box; by Lemma 4.2 and the remark after
(4.1) its minimal face has dimension in $[1,m-1]$. $\square$

*The comparison with $F_r$ (BF-B (8.0′) in face charts).* Let $\mu\in(0,1]$, $r\ge1$, $2r\le\sqrt n$. With $\mathrm{Crit}_\mu(u;Q)=\{x\in Q:|u(x)|\le\mu,|\nabla u(x)|\le\mu\}$, put
$\mathrm{Good}_j:=\{\mathrm{Crit}_{2\mu}(f^{(i)};Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G^{(i)}_r|<\mu,\ \sup_{Q_j^{+2}}|\nabla G^{(i)}_r|<\mu\}$ (which implies $\mathrm{Crit}_\mu(F^{(i)}_r;Q_j^{+2})=\varnothing$),
$\tilde Y_j:=N(F_r^{(i)};Q_j^{+1})$ and $\tilde X_j:=\min(\tilde Y_j,M)\,1[\mathrm{Crit}_\mu(F_r^{(i)};Q_j^{+2})=\varnothing]$, a $[0,M]$-valued function of $F_r|_{C_j^{+2}}$ (with derivatives).
KLT 9.1 with $(u,g)=(f^{(i)},-G_r^{(i)})$, thresholds $2\mu,2\mu$, $\ell=1$, and then with $(u,g)=(F_r^{(i)},G_r^{(i)})$, thresholds $\mu,\mu$, $\ell=1$, gives exactly as in BF-B:
$$N(f;C_j)\le\tilde Y_j\le S_j\ \text{on }\mathrm{Good}_j,\qquad\tilde Y_j\le S_j\ \text{on }\{\mathrm{Crit}_\mu(F^{(i)}_r;Q_j^{+2})=\varnothing,\ \sup_{Q_j^{+2}}|G^{(i)}_r|<\mu\},\tag{8.1}$$
$$N(f;C_j)\le\tilde X_j+(S_j-M)_++M\,1[\mathrm{Good}_j^c],\qquad N^{\ge\delta}(f;C_j)\le\tilde X_j+(S^{(\delta)}_j-M)_++M\,1[\mathrm{Good}_j^c].\tag{8.2}$$
(The second inequality of (8.2) is BF-B (9.1): on $\mathrm{Good}_j$, $N^{\ge\delta}(f;C_j)\le\min(\tilde Y_j,S^{(\delta)}_j)\le\min(\tilde Y_j,M)+(S^{(\delta)}_j-M)_+$ by (8.1) and Lemma 8.1(e);
off $\mathrm{Good}_j$, $N^{\ge\delta}(f;C_j)\le S^{(\delta)}_j$.) The gradient bounds in the face chart and on the sphere are related by
$|\nabla G_r^{(i)}(u)|\le n^{-1/2}|\nabla_SG_r(x)|=\sup_{a}|H(x,a)|\le(1+4m)|\nabla G_r^{(i)}(u)|$, $x=Y_i(u)$, as $Dy_i$ has singular values in $[(1+4m)^{-1},1]$ on
$Q_j^{+2}/\sqrt n$ (H1).

**Proposition 8.2 (mean of the enlarged cell counts).** For every $\eta\in(0,1]$ there is $s_1(m,\eta)$ such that for every $s\ge s_1$ there is $n_2(s,\eta)$ with
$\sum_j\mathbb ES_j\le(\nu+2\eta)V_n/2$ for $n\ge n_2$.

*Proof.* $\sum_jS_j=\sum_jN(f;\operatorname{int}C_j)+\sum_jR_j$. By superadditivity over the disjoint open sets $\pm\operatorname{int}C_j$ and (H3), $2\sum_jN(f;\operatorname{int}C_j)\le N(f)$, so by
NS16 Theorem 3, $\sum_j\mathbb EN(f;\operatorname{int}C_j)\le(\nu+\eta)V_n/2$ for $n\ge n_2$. By Lemma 8.1(d), (4.2) with $h=\frac14$, Lemma 4.3(a) ($K_\sigma\subset\bar B(0,\sqrt m)$) and
Corollary 6.2, $\mathbb ER_j\le3^mC_m4^ms^{m-1}\max(\max_{2\le k\le m}C_*(m,k,\sqrt m),\theta_E^{-1}\log C_E)=:C_Rs^{m-1}$ for $n\ge n_J$. Hence
$\sum_j\mathbb ER_j\le C_Rs^{m-1}V_n/(2v_{\min})=C'_Rs^{-1}V_n/2\le\eta V_n/2$ for $s\ge s_1:=C'_R/\eta$. $\square$

*What this replaces.* In the plane, BF-B obtained $\mathbb E\tilde X_j\le(\nu+2\eta)s^2$ from stationarity and the limit $\mathbb EN(F;\Lambda(0,L))/L^2\to\nu$ on one square.
On the sphere the cells are not congruent and no single-cell limit is available, so only the **global** mean $\mathbb EN(f_n)=(\nu+o(1))V_n$ (NS16) is used: the
components inside cells are bounded by superadditivity and antipodal symmetry, and the extra components of the enlarged cells (the collar term $R_j$) cost
$O(s^{m-1})$ per cell, uniformly in $n$, by Lemma 4.2 and the single-face means of Corollary 6.2. No Kac–Rice formula and no local limit are used.

(Saved 04:28 PST.)

## 9. Proof of U3 (and of U1, the case $m=2$)

**Theorem 9.1.** For $m\ge2$ and $\varepsilon>0$ there are $c,C>0$ (depending only on $m,\varepsilon$) with $\mathbb P\{N(f_n)>(\nu+\varepsilon)V_n\}\le Ce^{-c\sqrt n}$ for all $n\ge1$.

We may assume $\varepsilon\le1$ (the probability decreases in $\varepsilon$). *Parameters,* chosen in this order:
- ($\eta$) $\eta=\varepsilon/8$.
- (s) $s\ge\max(16,s_1(m,\eta),2C_\partial\lambda_0/\eta)$. Here $C_F,c_F,D_F$ are the constants of Corollary 6.3 for $h=\frac14$, $k_{\max}=m-1$ (they do not depend on $s$);
  $a_\partial=\frac1{m-1}$; $P_\partial=1+A_{m,1/4}(1+D_F)^{2m}$; $\lambda_0=\eta_0(C_F,c_F,a_\partial,P_\partial)$ of Lemma 7.1(ii); and $C_\partial=C_\partial(m)$ is such that
  $|\mathfrak F_\partial|\le C_\partial s^{-1}V_n/2$ (by (4.2), $|\mathfrak F_\partial|\le C_m(4s)^{m-1}|J|$, and $|J|\le V_n/(2v_{\min})$).
- (J) $\rho_s=\sqrt m(s+4)$; $D_0,C_J,c_J$ from Proposition 6.1 with $k=m$, $\rho=\rho_s$; $P_1=P(D_0)$ from (H2).
- (M) $M\in\mathbb N$, $M\ge\max(\eta v_{\min},M_0(C_J,c_J,\frac1m,\eta v_{\min},P_1))$ (Lemma 7.1(i)); then $\delta':=\eta v_{\min}/(3M)\in(0,1]$.
- ($\mu$) $\mu\in(0,1]$ with $\mathbb P\{\mathrm{Crit}_{6\mu}(f^{(i)};Q_j^{+2})\ne\varnothing\}\le\eta v_{\min}/(4M)$ for all $n\ge n_*(s)$ and all $j$ (KLT 10.2 with (H1)).
- (r) $r\ge1$ such that for all $n\ge\max(n_*(s),4r^2)$ and all $j$: $M\,\mathbb P\{\sup_{Q_j^{+2}}|G^{(i)}_r|\ge\mu\}\le\eta v_{\min}/2$;
  $\mathbb P\{\sup_{Q_j^{+2}}|G^{(i)}_r|\ge3\mu\}+\mathbb P\{\sup_{Q_j^{+2}}|\nabla G^{(i)}_r|\ge3\mu\}\le\eta v_{\min}/(4M)$; and $m_G:=\max_j(\mathbb E\sup_{C_j^{+2}}G_r^2)^{1/2}\le\mu\sqrt{\delta'}/2$,
  $m_H:=\max_j(\mathbb E\sup_{T^1C_j^{+2}}H^2)^{1/2}\le\mu\sqrt{\delta'}/2$ ($T^1A:=\{(x,a)\in T^1\mathbb S^m:x\in A\}$). Possible by KLT 10.1 ($V_{G_r}=e^{-r^2/32}$, uniform in $n$ and in
  the cube) with (H1) and the gradient comparison after (8.2). Then $P_2=P(2\pi r)$ from (H2).
- (n) $n_0$ larger than $n_*(s)$, $n_2(s,\eta)$, $n_J(m,k,\rho)$ for $k\in\{2,\dots,m\}$ and $\rho\in\{\sqrt m,\rho_s\}$, $n_F$, $4r^2$, $36$, and such that $|J|\ge P_1/(\eta v_{\min})$
  and $\eta V_n/4\ge P_\partial$ for $n\ge n_0$.

*Exceptional events* (for $n\ge n_0$), with their probabilities:
- $E_1=\{\sum_j\tilde X_j\ge(\nu+4\eta)V_n/2\}$. By (8.1), $\tilde X_j\le\min(S_j,M)$ on $\{\mathrm{Crit}_\mu(F_r^{(i)};Q_j^{+2})=\varnothing,\ \sup|G_r^{(i)}|<\mu\}$, $\tilde X_j\le M$ always, and $\tilde X_j=0$ if
  $\mathrm{Crit}_\mu(F^{(i)}_r;Q_j^{+2})\ne\varnothing$; so $\mathbb E\tilde X_j\le\mathbb ES_j+\eta v_{\min}/2$ by (r), and $\sum_j\mathbb E\tilde X_j\le(\nu+3\eta)V_n/2$ by Proposition 8.2 and $v_{\min}|J|\le V_n/2$.
  The $\tilde X_j$ in one class of the colouring with $D=2\pi r$ are independent (KLT 6.3, (H2)); KLT 9.4 (upper form, $t=\eta v_{\min}$) gives $\mathbb P(E_1)\le e^{-2\eta^2v_{\min}^2|J|/(P_2M^2)}$.
- $E_2=\{\sum_j(S_j-M)_+\ge\eta v_{\min}|J|\}$. By Lemma 4.3(a), $S_j=N(\Phi_{c_j,O_j}|_{\mathbb R^m};K_j)$ with $K_j\subset\bar B(0,\rho_s)$ convex; the centres $c_j\in C_j$ of one class of the
  colouring with $D=D_0$ are $D_0/\sqrt n$-separated, so Proposition 6.1 gives the joint tails $\prod C_Je^{-c_Jk_j^{1/m}}$, and Lemma 7.1(i) gives
  $\mathbb P(E_2)\le P_1\exp(-\frac{c_J}8(\eta v_{\min}|J|/P_1)^{1/m})$.
- $E_3=\{\sum_jb_j\ge\eta v_{\min}|J|/M\}$, $b_j=1[\mathrm{Crit}_{3\mu}(F_r^{(i)};Q_j^{+2})\ne\varnothing]$. A point of $\mathrm{Crit}_{3\mu}(F_r^{(i)})$ at which $|G_r^{(i)}|,|\nabla G_r^{(i)}|<3\mu$ lies in
  $\mathrm{Crit}_{6\mu}(f^{(i)})$, so $\mathbb Eb_j\le\eta v_{\min}/(2M)$ by ($\mu$), (r); KLT 9.4 ($[0,1]$-valued, $t=\eta v_{\min}/(2M)$) gives $\mathbb P(E_3)\le e^{-\eta^2v_{\min}^2|J|/(2P_2M^2)}$.
- $E_4=\{\#\{j:\sup_{C_j^{+2}}|G_r|\ge\mu\}\ge\delta'|J|\}$ and $E_5=\{\#\{j:\sup_{T^1C_j^{+2}}|H|\ge\mu\}\ge\delta'|J|\}$. KLT 9.5 with $\sigma^2_{G}\le3S'_m$ (KLT 7.4, (2.2)) and
  $\sigma^2_H\le C_\chi S'_m$ (Lemma 3.4 on the metric space $T^1\mathbb S^m$, (2.2)) and (r): $\mathbb P(E_4)\le e^{-\mu^2\delta'|J|/(24S'_m)}$, $\mathbb P(E_5)\le e^{-\mu^2\delta'|J|/(8C_\chi S'_m)}$.
- $E_6=\{\sum_{\sigma\in\mathfrak F_\partial}N_\sigma\ge\eta V_n/4\}$. Colour $\mathfrak F_\partial$ by Lemma 4.3(b) with $D=D_F$ ($P_\partial$ classes); Corollary 6.3 gives the joint tails inside a class;
  Lemma 7.1(ii) at level $\lambda=\eta V_n/(4|\mathfrak F_\partial|)\ge\eta s/(2C_\partial)\ge\lambda_0$ gives $\mathbb P(E_6)\le P_\partial\exp(-\frac{c_F}8(\eta V_n/(4P_\partial))^{1/(m-1)})$.

*Conclusion.* $\mathrm{Good}_j^c\subset\{b_j=1\}\cup\{\sup_{C_j^{+2}}|G_r|\ge\mu\}\cup\{\sup_{T^1C_j^{+2}}|H|\ge\mu\}$ (a point of $\mathrm{Crit}_{2\mu}(f^{(i)})$ where $|G_r^{(i)}|,|\nabla G^{(i)}_r|<\mu$ lies in
$\mathrm{Crit}_{3\mu}(F^{(i)}_r)$, and $\sup|\nabla G^{(i)}_r|\le\sup|H|$). Off $E_3\cup E_4\cup E_5$: $M\#\{j:\mathrm{Good}_j^c\}<\eta v_{\min}|J|+2M\delta'|J|=\frac53\eta v_{\min}|J|$. Off $E_1\cup\dots\cup E_6$,
Lemma 8.1(a),(b) and (8.2) give
$$N(f)<2\Bigl[(\nu+4\eta)\frac{V_n}2+\eta v_{\min}|J|+\frac53\eta v_{\min}|J|\Bigr]+\frac{\eta V_n}2\le\Bigl(\nu+4\eta+\frac83\eta+\frac12\eta\Bigr)V_n<(\nu+8\eta)V_n=(\nu+\varepsilon)V_n .$$
Hence $\mathbb P\{N(f)>(\nu+\varepsilon)V_n\}\le\sum_{i\le6}\mathbb P(E_i)$ for $n\ge n_0$. Since $|J|\ge V_n/(2s^m)=c_{m,s}n^{m/2}$, the speeds are $n^{m/2}$ for $E_1,E_3,E_4,E_5$,
$|J|^{1/m}\asymp\sqrt n$ for $E_2$, and $V_n^{1/(m-1)}\asymp n^{m/(2(m-1))}\ge\sqrt n$ for $E_6$. So $\mathbb P\{N>(\nu+\varepsilon)V_n\}\le C'e^{-c\sqrt n}$ for $n\ge n_0$; for $n<n_0$ use $\mathbb P\le1$
and enlarge $C$. $\square$

**U1** is Theorem 9.1 with $m=2$ ($V_n=4\pi n$). The bottleneck is $E_2$ (truncation tails of the cell counts, $e^{-ck^{1/m}}$ per cell from the Bézout count $(d-2)^m$).

## 10. Proof of U2 ($m=2$) and U4 ($m\ge3$)

**Theorem 10.1.** For $m\ge2$, $\varepsilon>0$, $\delta\in(0,1]$ there are $c,C>0$ (depending only on $m,\varepsilon,\delta$) with
$\mathbb P^*\{N^{\ge\delta}(f_n)>(\nu+\varepsilon)V_n\}\le C\exp(-c\,n^{m/(2(m-1))})$ for all $n\ge1$ ($\mathbb P^*$ = outer probability; it is $\mathbb P$ whenever $N^{\ge\delta}$ is measurable).
For $m=2$ this is $Ce^{-cn}$ (U2); for $m\ge3$ it is U4 ($n^{3/4}$ for $m=3$).

*Proof.* As Theorem 9.1, with these changes. (J) and (M) are replaced by: $D^\delta_F,C^\delta_F,c^\delta_F$ = the constants of Corollary 6.3 for $h=h_\delta$, $k_{\max}=m-1$;
$F_\delta:=3^m((s+8)/h_\delta)^m\ge\#\{\text{faces of }\mathcal K_j(h_\delta)\}$; $P_3=P(D^\delta_F)$ from (H2); $a=\frac1{m-1}$, $C'=F_\delta C^\delta_F$, $c'=c^\delta_FF_\delta^{-a}$; and
$M\ge\max(\eta v_{\min},M_0(C',c',a,\eta v_{\min},P_3))$. ($\mu$), (r), (n) are then chosen as before (in (n), $P_3$ replaces $P_1$, and $n_F$ is taken
for $h=\frac14$ and $h=h_\delta$). $E_2$ is replaced by $E^\delta_2=\{\sum_j(S^{(\delta)}_j-M)_+\ge\eta v_{\min}|J|\}$.
*Joint tails of $S^{(\delta)}_j$.* Let $B$ lie in one class of the colouring with $D=D^\delta_F$ and $k_j\ge1$. If $S^{(\delta)}_j\ge k_j$, some face $\sigma_j$ of $\mathcal K_j(h_\delta)$ with
$1\le\dim\sigma_j\le m-1$ has $N_{\sigma_j}\ge k_j/F_\delta$. Faces of different cells of the class have centres (in $C^{+2}_j$, $C^{+2}_{j'}$) at projective distance $>D^\delta_F/\sqrt n$,
so by Corollary 6.3 and a union bound over the choices of $(\sigma_j)_{j\in B}$:
$\mathbb P\{S^{(\delta)}_j\ge k_j\ \forall j\in B\}\le\prod_BF_\delta C^\delta_F\exp(-c^\delta_F(k_j/F_\delta)^{a})=\prod_BC'e^{-c'k_j^a}$. Lemma 7.1(i) gives
$\mathbb P(E^\delta_2)\le P_3\exp(-\frac{c'}8(\eta v_{\min}|J|/P_3)^{1/(m-1)})$.
*Conclusion.* Off $E_1\cup E^\delta_2\cup E_3\cup\dots\cup E_6$ and a null set, Lemma 8.1(c),(b) and the second inequality of (8.2) give, with the same arithmetic,
$N^{\ge\delta}(f)<(\nu+\varepsilon)V_n$. These events are measurable (all quantities are counts on compact sets, (B11), or suprema of continuous fields), so the outer
probability is at most the sum of their probabilities. The speeds: $n^{m/2}$ for $E_1,E_3,E_4,E_5$; $|J|^{1/(m-1)}\asymp n^{m/(2(m-1))}$ for $E^\delta_2$; and for $E_6$,
$V_n^{1/(m-1)}$ (which is $\asymp n$ when $m=2$). The minimum is $n^{m/(2(m-1))}$ ($=n$ for $m=2$). $\square$

*What this replaces.* BF-B Theorem B′ (planar, $m=2$): $S^{(\delta)}_j$ was the number of zeros on the grid edges (Proposition E, exponential). For $m=2$ the
same holds here (edges are arcs, §5). For $m\ge3$ the minimal face of a component of diameter $\ge\delta/\sqrt n$ has dimension between $1$ and $m-1$,
so the tails are governed by faces of dimension $m-1$ (Proposition 6.1 with $k=m-1$), and the speed is $|J|^{1/(m-1)}$.

(Saved 04:29 PST.)

## 11. U5: literature check

**Finding: NEW AS FAR AS WE CAN TELL.** No source found states an upper-tail bound at any exponential (or stretched-exponential) speed for
$N(f_n)$ or $N^{\ge\delta}(f_n)$ of Kostlan's ensemble at level $(\nu+\varepsilon)V_n$; the problem sheet (N095, "Still open") lists exactly this as open.

*Searches done* (all raw output in `/tmp` only):
1. arXiv API, two passes (scripts `code_blind_A/lit_search.py`, `lit_search2.py`; 38 queries, newest first, up to 50 hits each), combining "Kostlan" with
   concentration / nodal / connected components / large deviation / upper tail / exponential / fluctuations / Betti; "nodal components" with
   deviation / upper; "number of components" with excursion and concentration; "real algebraic" with tail / probability / Betti; rarefaction;
   "Bargmann-Fock" with concentration / tail; "Gayet" and "Welschinger"; "Nazarov", "Sodin" and concentration; quasi-association; low degree approximation.
2. Abstracts of the closest hits; full text (arXiv HTML) of McAuley, arXiv:2601.04002, searched for "Kostlan", "sphere", "upper", "concentration".
3. OpenAlex: all 164 works citing Nazarov–Sodin (2016, "Asymptotic laws for the spatial distribution and the number of connected components of zero
   sets of Gaussian random functions"), filtered by title/abstract for tail / deviation / concentration / rarefaction / fluctuation together with
   Kostlan / real algebraic / random polynomial; the 7 matches were read (abstracts).

*Closest results, and why they do not give U1–U4:*
- Two-sided exponential concentration of the nodal component count is known for random spherical harmonics (Nazarov–Sodin 2009, arXiv:0706.2409),
  arithmetic random waves (Rozenshein, arXiv:1604.00638), and monochromatic waves / spherical harmonics / arithmetic waves on small balls (Priya,
  arXiv:2012.10302). These use properties of Laplace eigenfunctions (as McAuley's survey section also notes); Kostlan's ensemble is not covered.
- Stationary fields on $\mathbb R^d$: lower-tail bounds $\mathbb P(\bar\Phi<-\epsilon R^d)\le\exp(-cR^{d\alpha/(d+\alpha)})$ for covariance decay $e^{-c|x|^\alpha}$, attributed in McAuley's
  introduction to Rivera–Vanneuville (AIHP 2019, arXiv:1711.05009) and Beliaev–Muirhead–Rivera (Ann. Probab. 2020) (these two papers were not read
  here), and super-polynomial two-sided concentration $O(R^{-N})$ (McAuley 2026, arXiv:2601.04002, Corollary 2.5). These are lower-tail only or not
  exponential, and they concern Euclidean stationary fields, not Kostlan (the McAuley text never mentions Kostlan).
- Kostlan, far above the mean: exponential rarefaction of curves/hypersurfaces with many components or maximal topology (Gayet–Welschinger,
  arXiv:1005.3228; Ancona, arXiv:2009.11951; Bayraktar–Karaca, arXiv:2212.02343) and of rich topology via low degree approximation (Diatta–Lerario,
  arXiv:1812.10137). These concern levels of order $n^m$ (or far above $V_n\asymp n^{m/2}$), not $(\nu+\varepsilon)V_n$.
- Kostlan, other quantities: expected component counts (Fyodorov–Lerario–Lundberg, arXiv:1404.5349), expected numbers of large components and nests
  (Kişisel–Bayraktar, arXiv:2604.18350), the giant component of supercritical excursion sets (Muirhead–Wigman, arXiv:2406.09659), RSW estimates
  (Beliaev–Muirhead–Wigman, arXiv:1709.08961), concentration of zero counts of polynomial systems via variance (Subag, arXiv:2303.11924), cumulants of
  zeros and critical points (Ancona–Gass–Letendre–Stecconi, arXiv:2501.10226; Ancona–Letendre, arXiv:1911.12182), tail bounds for the supremum
  (Azaïs–Dalmao–De Castro, arXiv:2606.17665). None bounds the upper tail of the component count.
*Limits of the check.* arXiv and OpenAlex only (no MathSciNet/zbMATH); matching on titles and abstracts, plus one full text. A result stated inside a
paper on a different main topic, or not on arXiv, could have been missed.

## 12. Numerical evidence (evidence only)

`code_blind_A/check_lemmas.py` (one core, `nice -n 10`, ~6 s): random tests of the explicit inequalities of Lemma 3.1(ii) and Lemma 3.2, and an exact
evaluation of the final binomial bound of Lemma 3.4. Output (`/tmp/check_lemmas_out.txt`):
- Lemma 3.1(ii), 20000 random cases ($m\le5$, slices $k\le m$, $n\le10^4$, $|w|$ up to $\approx3\sqrt{2k}$): $\max(\text{lhs}-\text{rhs})=-0.003\le0$ (in the logarithmic form).
- Lemma 3.2, 20000 cases ($3\le n\le3000$): $\max|\text{entry}|/(9e^{-n\delta^2/\pi^2})=0.111$ (attained at $\delta=0$).
- Lemma 3.4: $\sup_{\delta\in[0,\pi/2]}(\text{displayed bound})\,e^{n\delta^2/(2\pi^2)}$ equals $15$ ($B=1$) and $186$ ($B=10$) for every $n\in[10,3\cdot10^4]$ tested (at most $24$, resp. $229$, for $n<10$):
  bounded in $n$, as the proof claims. (This checks only the last step, not the kernel bounds before it.)
No simulation of $N(f_n)$ was attempted: at accessible degrees it could not distinguish the claimed speeds.

## 13. Verdicts, transplant table, weakest points

| claim | verdict | proof |
|---|---|---|
| U1 ($m=2$, speed $\sqrt n$) | **VALID** | Theorem 9.1 with $m=2$ |
| U2 ($m=2$, $N^{\ge\delta}$, speed $n$) | **VALID** | Theorem 10.1 with $m=2$ (outer probability if $N^{\ge\delta}$ is not known to be measurable, as in BF-B (B11)) |
| U3 ($m\ge2$, speed $\sqrt n$) | **VALID** | Theorem 9.1 |
| U4 ($m\ge3$, $N^{\ge\delta}$, speed $n^{m/(2(m-1))}$) | **VALID** | Theorem 10.1 (same measurability remark) |
| U5 | **NEW AS FAR AS WE CAN TELL** | §11 |

Level-1 reconstruction: built from the claims in the brief only, without the constructor's text. All four proofs are complete modulo the cited
statements of §2.2 (KLT 6.2–6.4, 7.3–7.4, 8.1–8.3, 9.1–9.5, 10.1–10.2; NS16 Theorem 3; standard external theorems).

*Mechanism, in short.* Cut $\mathbb S^m$ into the KLT cells (side $s/\sqrt n$). Every component either lies inside a cell or meets a cell boundary. Inside
cells, compare $f$ with the finite-range truncation $F_r$ (KLT 9.1) and use Hoeffding over colour classes. The mean comes from the global NS16 mean,
plus a collar correction of order $1/s$. Large cell counts are truncated at level $M$; their joint tails $e^{-ck^{1/m}}$ (Proposition 6.1, from a Bézout count of
degree-$d$ Taylor polynomials, $d\approx k^{1/m}$, plus a Gaussian-supremum event and a near-critical-point event) feed Lemma 7.1 at speed
$|J|^{1/m}\asymp\sqrt n$; this is the bottleneck in U1/U3. Components meeting cell boundaries, and in U2/U4 all components of diameter $\ge\delta/\sqrt n$, are
assigned injectively to faces of dimension $1,\dots,m-1$ of box complexes (Lemma 4.2). The count on a face of dimension $d\ge2$ has joint tails $e^{-c\,\ell^{1/d}}$
(Proposition 6.1), and zeros on arcs have exponential tails (Jensen's formula, Proposition 5.1). For these terms this gives speed $n^{m/(2(m-1))}$, which is
$n$ for $m=2$. Since the diameter-$\delta$ counts never use cell counts with tails $e^{-c\ell^{1/m}}$, that is the speed in U2/U4.

*Transplant table (what replaces stationarity and planar geometry).*
| BF-B statement used | here | replacement |
|---|---|---|
| (B1)–(B2) covariance of the complexified field | Lemma 3.1 | exact kernel $(z\cdot w)^n$ in centred charts; distance $\sqrt n\,\delta(c,c')$ |
| density of (value, gradient) at separated points | Lemma 3.2 | Gershgorin for normalised values/gradients, decay $9e^{-n\delta^2/\pi^2}$ |
| decay of $\partial_iq$ (gradient of the planar remainder) | Lemma 3.4 | explicit bound for $n^{-1/2}\partial_aG_r$ via the KLT kernel |
| Lemma T (planar, $(d-2)^2$) | Lemma 4.1 | Jordan–Brouwer, KLT flow box, refined Bézout: $(d-2)^k$ |
| Proposition E (edges of $\mathbb Z^2$) | Proposition 5.1 | arcs of great circles; abstract local finiteness (5.1) |
| Proposition J, Lemma C (squares) | Proposition 6.1 | convex sets in $k$-slices of centred charts; Jacobian $M_a$ |
| Lemmas H, H′ (exponent $\frac12$) | Lemma 7.1 | any exponent $a\in(0,1]$; part (ii) with $M=0$ |
| (8.0′), (8.2), (9.1); tiles of $S(R)$; grid term (8.1) | §8, Lemma 8.1 | KLT cells in face charts; boundary term via faces in $\partial Q_j$ (Lemma 4.2) |
| (a): stationarity + single-square limit for $\mathbb E\tilde X_j$ | Proposition 8.2 | global NS16 mean + superadditivity + antipodal symmetry + collar $O(s^{m-1})$ |
| independence via $\operatorname{supp}\chi_r$, residues mod $p$ | (H2) | KLT 6.3 finite range $2\theta_0$; greedy colouring by (2.2) |

*Weakest points* (most to least serious):
1. **Lemma 3.4** is a new computation on the KLT white-noise kernel. It relies on the KLT representation $G_r(x)=W(\Phi_x)$, on derivatives commuting
   with $W$, and on the cut-off bound $|n^{-1/2}\partial_a\kappa_x|\le4/r$ quoted from the proof of KLT 7.2. Numerics checked only its last (binomial) step. It enters
   only through the bad-cell count $E_5$; any bound $\sigma_H^2<\infty$ uniform in $n$ would do.
2. **Enlarged cubes (H1).** KLT 8.1–8.2 and 10.1–10.2 are used on $Q_j^{+3}$ by inspecting their proofs (only bounds on $\varrho_0$ enter), not by quoting them.
3. **Lemma 4.1 for $k\ge3$.** The planar Lemma T is transplanted step by step (Jordan–Brouwer, the flow box of KLT 9.1, Sard, refined Bézout from Fulton).
   The steps marked "verbatim" were checked for dimension-dependence by reading, not rewritten in full.
4. **Faces in centred charts (Lemma 4.3).** This combines the KLT 8.1 linear-fractional map with the box complexes, and needs (H1) at face centres. The
   local-finiteness constant is crude but independent of $s$, which is what the boundary term needs.
5. **Mean input.** Everything about the level $\nu$ comes from NS16 Theorem 3 for $\mathbb EN(f_n)$, used as a black box. The collar estimate needs
   only uniform single-face means (Corollary 6.2), not a local limit.
6. **Measurability** of $N^{\ge\delta}$ is not proved; U2/U4 are stated for the outer probability, as in BF-B (B11).
7. **Literature (U5)**: arXiv and OpenAlex only; see the limits at the end of §11.
8. The speeds are those the method gives. Lower bounds on the true speed were not examined.

(Saved 04:34 PST. Final save 04:37 PST, after proofreading §§5–13.)
