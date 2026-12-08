# Hostile audit — boundary-doubling-lipschitz (P132-Q1 / N099)

Auditor role: hostile auditor (targets/ROLES.md). Date: 2026-12-08.
Version audited: `constructor_A.md`, md5 `b2ed59bd3e00b20650e399dd6b5685fc` (410 lines), together with `NOTE.md` (locked note) and the
source TeX `data/src/P132/DnodalArxiv.tex` (LMNN, arXiv:2104.09012 v1; Lemma 2 = [KN] l. 237–243, Lemma 3 l. 168–182, Lemma 4 and its
proof l. 248–293). Scratch numerics: `code_hostile/` (three scripts, outputs `.txt`; see §10).

Status of this file: final (written incrementally, 2026-12-08). Sections §1–§7 audit the mathematics in the order of `constructor_A.md`, §8 covers
novelty, §9 gives the overall verdict, and §10 lists the numerics.

## 0. Summary of verdicts

| Result | Verdict | Novelty |
|---|---|---|
| Lemmas 1.1–1.3, Facts 1.4–1.5 | VALID | standard |
| Theorem A ($d=2$, any $L$) | VALID | NEW AS FAR AS WE CAN TELL as a statement; folklore-level, standard conformal method |
| Theorem B, Corollary B.1 | VALID WITH FIXES (one cosmetic wording fix) | KNOWN |
| Theorem C (Lemmas C.1–C.3, Prop. C.4) | VALID | KNOWN IN SUBSTANCE (Cai–Zhuge, arXiv:2403.00279) |
| Lemma D.1 (constant 84) | VALID | KNOWN (LMNN Lemma 4); only the explicit constant is new bookkeeping |
| Corollary D.2 | VALID | form KNOWN; explicit constant only |
| Corollary D.3 | VALID WITH FIXES (measurability of $\bar\tau$) | KNOWN: uniformly Dini-flat $\Leftrightarrow$ $C^{1,\rm Dini}$ (§5.3) |
| Corollary D.4 | VALID WITH FIXES (as D.3) | form KNOWN; explicit constants not found stated (minor) |
| Lemma G | sketch insufficient as written; standard; complete proof supplied in §6 (VALID WITH FIXES) | standard |
| (DF), Proposition E.1 | VALID | see Theorem E |
| Theorem E | VALID WITH FIXES ($\delta_p,r_p$ by cases) | NEW AS FAR AS WE CAN TELL (elementary combination) |
| E-ex (examples) | VALID WITH FIXES (insert §6 proof of Lemma G) | NEW AS FAR AS WE CAN TELL for complements of curved cones |
| Proposition E.2 | VALID WITH FIXES (Lemma G; write out the $\Lambda_\lambda$ rescaling) | NEW AS FAR AS WE CAN TELL (elementary) |

No fatal error was found. The main issue is novelty: Theorem C is substantially anticipated by Cai–Zhuge (2024), a paper the repository
catalogue already cites (`catalog/openness/C2_nodal.md` l. 76) but `constructor_A.md` and `NOTE.md` do not.

## 1. Preliminaries (§1): Lemmas 1.1–1.3, Facts 1.4–1.5 — VALID

- Lemma 1.1. Boundedness of $h$ on $\overline\Omega\cap\{\operatorname{dist}(\cdot,K)\le2b\}$ uses $h\in C(\overline\Omega)$, which is part of (H$_L$) (NOTE l. 36:
  $h\in C(\overline\Omega)$ harmonic in all of $\Omega$). The estimate $|H_h(x_0,r)-H_h(x_0',r')|\le A^2|B(x_0,r)\triangle B(x_0',r')|$ is correct. Positivity of
  $H_h$ uses that $\Omega$ is connected and that $h$ is harmonic in all of $\Omega$. This matters for $L\ge1$, where $\Omega\cap B$ can be disconnected (a tall
  spike of the graph can leave the ball), and $h$ could otherwise vanish on one component of $\Omega\cap B$. With (H$_L$) as stated this is harmless.
- Lemma 1.2. $K_0$ is compact; a finite subcover gives $r_*>0$; for $r\in[r_*,R/16)$ Lemma 1.1 applies. Correct.
- Lemma 1.3. With $|x_1-x_2|\le s\le r/2$: $2r+s\le4r$ and $r-s\ge r/2$; telescoping. Correct.
- Fact 1.4. The zero extension of $h^2$ is continuous on $B'$ because $h=0$ on $\partial\Omega\cap B'$; it satisfies the local sub-mean-value property
  at every point, hence is subharmonic. Correct.
- Fact 1.5. Classical (spherical-harmonic expansion, $\log H$ convex in $\log r$). Correct.

## 2. Theorem A ($d=2$) — VALID

Checked line by line; every constant was recomputed (`code_hostile/constants_check.txt`).
- Step 1. $G=\Phi(Q)\subset\Omega\cap B(p,R/8)$ since $|(t,y)-p|<(2+L)a=R/8$; $\Gamma\subset\partial G$ is an open arc of a Jordan curve. (iii): for
  $x_0\in\Gamma'$, $r<a/(8(1+L))$, any $z\in B(x_0,2r)\cap\Omega$ has $|t-t_p|<a/2$ and $0<y-f(t)<2(1+L)r<a/4$, so $z\in G$. Correct. (iv): $\partial G$ is the
  bilipschitz image of the boundary of a rectangle, hence of a circle, so it is a quasicircle. Correct.
- Step 2. Carathéodory plus Ahlfors extension; $\psi=\hat\varphi^{-1}$ is quasiconformal on $\C$, hence $\eta$-quasisymmetric (Gehring–Väisälä).
  The normalization $\hat\varphi(\infty)=\infty$ by post-composition with a quasiconformal map equal to the identity near $\overline G$ is legitimate
  (the complement of a closed neighbourhood of $\overline G$ is a topological disc containing $\infty$ and $\hat\varphi(\infty)$). Reflection across $I$ and the
  connectedness of $U$ are correct. $N^*<\infty$ by continuity on the compact $W\times\{3s_0\}$, since $\tilde u$ vanishes on no open subset of the connected $U$.
- Step 3. (a) The distance computation $\min_{\sigma\ge0}(\sigma^2+(r/2-L\sigma)_+^2)=(r/2)^2/(1+L^2)$ is correct, so $\operatorname{dist}(y,\partial G)\ge2c_0r$.
  (b) The two quasisymmetry triples are correct: $(x_0,z,y)$ gives the factor $\eta(2r/(r/2))=\eta(4)$; $(y,x_0,z_1)$ with $|y-z_1|\ge2c_0r$
  gives $\eta(1/(4c_0))$. So $\rho_2\le K_1\rho$. (c) Koebe with $1-|w|^2\in[\rho,2\rho]$ gives $c_0r/\rho\le|\varphi'(w)|\le2r/\rho$. The distortion
  factors at $|\xi|=1/2$ are $(1/2)/(3/2)^3=4/27$ and $(3/2)/(1/2)^3=12$ (checked numerically). (d) $24\kappa=2c_0$ with $\kappa=c_0/12$. (e) The
  scale bookkeeping $2^{m-1}<3K_1/\kappa\le2^m$ gives $2^{j}\kappa\rho\le3s_0$ for $j<m$ and $2^m\kappa\rho<6s_0$. Correct.
- Step 4. The lower bound uses $\varphi(D_w)\subset B(x_0,r)\cap G\subset B(x_0,r)\cap\Omega$; the upper bound uses Step 1(iii),
  $\psi(B(x_0,2r)\cap G)\subset\overline B(\zeta_0,\rho_2)$, the sub-mean-value inequality for $\tilde u^2$ at radius $\rho_2$, and $m$ applications of Fact 1.5
  inside $U$. Final bound $N_h(x_0,r)\le mN^*+\log(4(27/(4c_0))^2)$, using $\rho\le\rho_2$. Correct.
- The constants $K_1,m$ depend on $\eta$, hence on $G=G_p$; this is allowed, since Lemma 1.2 needs only one bound per $p$.
- Remarks. Remark (2) (chord-arc boundaries) is unproved; it is correctly tagged "[not written in detail]". The catalogue entry
  (`C2_nodal.md` l. 226, "even chord-arc") should carry the same tag.

## 3. Theorem B and Corollary B.1 — VALID WITH FIXES (cosmetic)

- Step 1. The Caccioppoli argument with $w=(h-\varepsilon)_+$ supported in $F_\varepsilon\subset T$ and the truncations $h^\varepsilon\to h$ in $W^{1,2}$ are correct.
  Wording: $h$ is only defined on $T\cap B(0,R)$, so the sentence about components should refer to components of $T\cap B(0,R)$. These are
  the sets $(0,R)\Sigma_i$, with $\Sigma_i$ the components of $\Sigma$; $\Sigma$ may be disconnected in Theorem B.
  **Fix (exact text, `constructor_A.md` l. 141).** Replace "On a component of $T$ where $h\not\equiv0$, $\{h=0\}$ is null (real analyticity); on a
  component where $h\equiv0$, $\nabla h=0$." by "On a component of $T\cap B(0,R)$ (the sets $(0,R)\Sigma_i$, $\Sigma_i$ the components of $\Sigma$) where
  $h\not\equiv0$, $\{h=0\}$ is null (real analyticity); on a component where $h\equiv0$, $\nabla h=0$."
- Step 2 (slices in $H^1_0(\Sigma)$), Step 3 (weak Euler equation: the test functions $\psi(\rho)\varphi_{k,j}(\omega)$ and the identity
  $\int_\Sigma\nabla_Sh_\rho\cdot\nabla_S\varphi_k=\lambda_ka_k(\rho)$ for a.e. $\rho$ are justified; boundedness at $0$ kills $\rho^{\alpha_k^-}$), and Step 4 (Parseval in
  the complete basis $(\varphi_k)$, Tonelli, Hölder for log-convexity) are correct.
- Special cases. Half-plane, $h=y$: $\alpha_1=1$, $N=(2+2)\log2=4\log2$; reproduced numerically to $10^{-13}$. Planar wedges of opening
  $4.07$, $2.21$ and $5.64$ with random 6-mode combinations: $\max N_h(0,\rho)/N_h(0,2\rho)\le0.9998<1$ (`code_hostile/d1_wedge_check.txt`).
- Corollary B.1. $T+sv=T$ for all $s\in\R$, so $T-v=T$ and Theorem B applies to $h(v+\cdot)$ on $T\cap B(0,R-|v|)$. Correct.
- Remark (1) after B.1 is confirmed numerically. At a lateral point $p$ of a reflex wedge ($a=3$ in $\{y>-a|x|\}$, opening $5.64$),
  $\max_h N_h(p,\rho)/N_h(p,2\rho)\approx1.96$ at $\rho=|p|/2$ (`code_hostile/lateral_large_L.txt`). So monotonicity fails off the vertex, and the
  compactness step (B2a) of Proposition C.4 is needed. For convex wedges ($a<0$) the ratio stays $<1$, as convexity predicts.

## 4. Theorem C (Lemmas C.1–C.3, Proposition C.4) — VALID

- Lemma C.1. For $|\xi|<\rho'$, $X(\xi)\in\partial V\cap B(z,\rho)\subset\bigcup P_i$. On a component $C$ of $\R^{d-1}\setminus Z'$ (an open convex cone),
  no vertical $P_i$ is met and the $\ell_i$ ($n_{i,d}\ne0$) are pairwise distinct. The sets $\{G=\ell_i\}\cap C\cap B'(0,\rho')$ are relatively closed and
  disjoint, and they cover the connected set $C\cap B'(0,\rho')$, so $G$ is linear on each $C\cap B'(0,\rho')$. By continuity $G$ is positively homogeneous on
  $B'(0,\rho')$. Then $g_z$ is well defined, homogeneous and $L$-Lipschitz (rescale any two points into $B'(0,\rho')$). For $y\in B(z,\rho')$, $|y'-z'|<\rho'$. Correct.
  The piecewise-linear structure is derived, not assumed, and hyperplanes containing no boundary point near $z$ are harmless.
- Lemma C.2. Hyperplanes not containing $z$ miss $B(z,\rho)$. The invariance of $T_z$ under $\R z$ (by the dilation identity) and under $S(T)$ is correct, and
  $z\notin S(T)$ gives $\dim S(T_z)\ge\dim S(T)+1$.
- [BH]. Classical. Lipschitz graph domains are NTA with constants depending only on $(d,L)$; in Lemma C.3 the cone $T$ is fixed anyway.
- Lemma C.3. Checked:
  - normalization $H_{h_n}(0,6)=1$;
  - $|h_n|\le A$ on $T\cap B(0,5.5)$ (Fact 1.4 with $B(y,1/2)\subset B(0,6)$);
  - $H_{h_n}(0,3/4)\ge e^{-3M}$;
  - equi-Hölder bounds on $K=\overline T\cap\overline B(0,5)$ from [BH] with $s=1/8$ ($|z|<5.07$, $B(z,1/4)\subset B(0,5.5)$), plus the interior gradient estimate;
  - Arzelà–Ascoli;
  - non-degeneracy of the limit, because $T\cap B(0,5)=(0,5)\Sigma_T$ is connected;
  - continuity of $H$ under joint convergence of centre, radius and function.

  Correct.
- Proposition C.4. Induction on $k=d-\dim S(T)$.
  - Base case ($T$ a half-space): correct.
  - $(*)$: $B(v,8)\subset B(0,12)$ and $B(v,4)\supset B(0,3)$. Correct.
  - (B1): $6M$. Correct.
  - (B2): $|v|+31s\le32$, so $h_{v,s}$ is defined on $T\cap B(0,31)$, and $N_h(v,st)\le2M$ for $st\le3$. So $h_{v,s}|_{T\cap B(0,8)}\in\mathcal H_T(2M)$.
  - (B2a): $r/s\in[\rho_{z_j}/128,2)\subset[\rho_*,2]$.
  - (B2b):
    - $32\lambda=s\rho_{z_j}\le1$ and $|p_j|\le2$, so $B(p_j,32\lambda)\subset B(0,3)$;
    - Lemma C.2 transported by $y\mapsto v+sy$;
    - $N_g(0,8)=N_{h_{v,s}}(z_j,\rho_{z_j}/4)$ with $\rho_{z_j}/4\in[\rho_*,1/4]$;
    - $|y_q|<\frac{s\rho_{z_j}/64}{s\rho_{z_j}/32}=\frac12$ and $r/\lambda<\frac14$.

    The induction hypothesis is applied with $M'=\Psi_T(2M,\rho_*)$. This is legitimate because the claim is quantified over all $M$.
  - The three ranges $[2s,1/4]$, $[s\rho_{z_j}/128,2s)$ and $(0,s\rho_{z_j}/128)$ cover $(0,1/4]$.
  - Uniformity: $\Phi_T(M)$ depends only on $T$ and $M$ (through $J$, $\rho_*$, $\Psi_T$ and the finitely many $\Phi_{T_{z_j}}$). The recursion terminates because $k$
    strictly decreases, so only finitely many cones occur.
- Theorem C. $B(p,\rho)\subset B$ (as $\rho\le R/2$, $|p|\le R/4$); McShane extension; Lemma C.1 at $p$. $g_p$ is harmonic in $T_p\cap B(0,32)$ and $g_p\not\equiv0$.
  $M_p=N_h(p,\rho'/4)<\infty$. Lemma 1.2 with $\delta_p=\lambda$, $r_p=\lambda/4$ (the bound holds on $\overline B(p,\lambda)$ and for $r\le\lambda/4$). Correct.
- Attacks tried and rejected:
  - $\Omega\cap B$ disconnected for large $L$: harmless, since $h$ is harmonic in the connected $\Omega$ and Proposition C.4 works in the connected $T\cap B(0,32)$.
  - Tangent cones with non-polyhedral spherical cross-sections: impossible, by Lemma C.1.
  - Dependence of $\rho_z$ on $z$ blowing up near $S(T)$: avoided by working on the compact $\Lambda\subset S^{d-1}\cap S(T)^\perp$ after rescaling by $s$.
- Remark (3) of §4 (novelty) must be replaced; the exact text is in §8.

## 5. Theorem D

### 5.1 Lemma D.1 — VALID (constant re-derived)
- The cited [KN] agrees with LMNN Lemma 2 (TeX l. 237–243): $B_1$ centred on $\partial\Omega$ with $\partial\Omega\cap B_1$ of class $C^3$, $x\in\Omega$,
  $\Omega\cap B(x,R)$ star-shaped w.r.t. $x$, $B(x,R)\subset B_1$, $h\in C(\overline\Omega)$, $h=0$ on $\partial\Omega\cap B_1$, $0<r_1<r_2<r_3<R$.
- $\tau_D(p,\cdot)$ is nondecreasing: restrict the graph representation centred at $p$ to the smaller ball. Correct.
- (i) Re-derived. $k(t)\le2\tau|y'-a'|(1-t)$ because $k(1)=0$ and $k$ is $2\tau|y'-a'|$-Lipschitz. Hence
  $(z_t)_d-g(z_t')\ge(1-t)(\gamma-2\tau|y'-a'|)+t(y_d-g(y'))>0$, using $|y'-a'|<8\rho$ and $\gamma\ge16\tau\rho$. Correct.
- (ii) With $|x_1-x_0'|=u_*\rho$: $r_1+u_*\rho=\rho$, $2\rho+u_*\rho=r_2$, $r_3+u_*\rho=4\rho$, and $r_3<8\rho=R_1$. Correct.
- (iii) All conditions re-checked:
  - $f\le f_n<f+34\tau\rho/n$;
  - $x_0'=\varepsilon e_d\in D_n$ once $34\tau\rho/n\le\varepsilon$;
  - $|x_1-z_n|\le\varepsilon+u_*\rho<\rho$, so $B(x_1,8\rho)\subset B(z_n,16\rho)=B_1$;
  - $B_1\subset B(0,(1-\frac1n)17\rho)$ once $n>17+34\tau$, so $\partial D_n\cap B_1=\Gamma_n\cap B_1$ is $C^\infty$;
  - $\gamma\ge u_*\rho$;
  - $B(x_1,8\rho)\subset B(0,\varrho)$, $\varrho=(1-\frac1n)17\rho$.

  LMNN's convergence $N_{h_n}(x_0,r)\to N_h(x_0,r)$ (TeX l. 270–292) is for a fixed interior $x_0$, as used. The final limit $\varepsilon\to0$ uses
  Lemma 1.1 for $D$, which needs $u\in C(\overline D)$ and $D$ connected (both hypotheses of D.1). Correct.
- (iv) $\kappa-1\le\frac{(11/6+23/30)u_*}{\log2-\frac{23}{30}u_*}\le2(\tfrac{11}6+\tfrac{23}{30})u_*=5.2u_*=83.2\tau\le84\tau$. Both elementary inequalities
  hold on $(0,1/4]$ (checked on a grid of $2\cdot10^5$ points). The sharp constant is $\max_{0<\tau\le1/64}(\kappa-1)/\tau=73.64$, attained at
  $\tau=1/64$; as $\tau\to0$, $(\kappa-1)/\tau\to36/\log2\approx51.94$. So 84 is valid but not sharp (`code_hostile/constants_check.txt`).
- Stress test. Exact wedges $\{y>-a|x|\}$ with $|a|\le0.015$ (every boundary ball is $Lip(|a|)$), at a lateral point $p$, with
  $\rho/|p|\in[0.02,4]$ and random 6-mode harmonic functions: $\max N(p,\rho)/N(p,2\rho)\le1.000000$, well inside $1+84|a|$ (`d1_wedge_check.txt`).

### 5.2 Corollary D.2 — VALID
The factors $1+84\tau_j$ are $\ge1$ and $N\ge0$, so the one-step bounds chain. Then $1+x\le e^x$. Monotonicity of $\tau_D(p,\cdot)$ gives
$\tau_D(p,2^jr)\log2\le\int_{2^jr}^{2^{j+1}r}\tau_D(p,t)\,dt/t$, and $84/\log2=121.19<122$.

### 5.3 Corollaries D.3 and D.4 — VALID WITH FIXES; D.3 is exactly the $C^{1,\rm Dini}$ case
- **Fix (measurability; exact text, `constructor_A.md` l. 292).** Replace "and $\bar\tau:(0,\rho_0]\to[0,1/64)$ with" by "and a measurable
  $\bar\tau:(0,\rho_0]\to[0,1/64)$ (for instance the nondecreasing function $\tau^*(t):=\sup\{\tau_\Omega(x_0,t):x_0\in\partial\Omega\cap\frac14B\}$, whenever
  $\tau^*<1/64$ on $(0,\rho_0]$) with".
  D.4 inherits the fix through "Same hypotheses".
- D.3 proof. $\rho_0\le R/100$ and $|x_0|<R/4$ give $B(x_0,17\rho_0)\subset B$. D.2 is applied with $D=\Omega$, $u=h$, which is legitimate because (H$_L$)
  gives $h\in C(\overline\Omega)$ harmonic in the connected $\Omega$. Correct.
- D.4. The three examples were re-computed in closed form and numerically:
  - $\int_r^{\rho_0}\frac{c}{\log(e\rho_0/t)}\frac{dt}t=c\log\log(e\rho_0/r)$;
  - $\int_r^{\rho_0}c(\log(e\rho_0/t))^{-\gamma}\frac{dt}t\le\frac c{1-\gamma}(\log(e\rho_0/r))^{1-\gamma}$.

  The implicit constraint $c<1/64$ comes from $\bar\tau<1/64$. Correct.
- **Proposition H (auditor): uniformly Dini-flat $\Leftrightarrow$ $C^{1,\rm Dini}$.** Work in the coordinates of §1. Let
  $\tau^*(t):=\sup\{\tau_\Omega(x_0,t):x_0\in\partial\Omega\cap\frac14B\}$ and $r_L:=R/(4\sqrt{1+L^2})$.
  - (a) If $\int_0^{\rho_0}\tau^*(t)\,dt/t<\infty$, then $f\in C^1(B^{d-1}(0,r_L))$ and $|\nabla f(y')-\nabla f(z')|\le4(1+L^2)\,\tau^*(\sqrt{1+L^2}\,|y'-z'|/16)$
    for $|y'-z'|\le16\rho_0/\sqrt{1+L^2}$. This modulus is Dini.
  - (b) Conversely, if $f\in C^1$ and $\nabla f$ has a Dini modulus $\omega$, then $\tau_\Omega(x_0,t)\le\frac43\omega(25t)$ for small $t$, uniformly in $x_0$ (Lemma G, §6).

  *Proof of (a).*
  1. $\tau^*$ is nondecreasing, hence measurable. Moreover $\tau^*(t)\log2\le\int_t^{2t}\tau^*(s)\,ds/s\to0$.
  2. Let $E$ be the set of points where $f$ is differentiable (full measure, by Rademacher). For $y'\in E$ put $Y=(y',f(y'))$ and
     $\nu(y')=(-\nabla f(y'),1)/\sqrt{1+|\nabla f(y')|^2}$.
  3. Fix $x_0\in\partial\Omega\cap\frac14B$, $t\le\rho_0$, and $\tau\in(\tau^*(t),1)$ with $\partial\Omega\cap B(x_0,17t)\in Lip(\tau)$, via an isometry $\Theta$; put $e:=d\Theta(e_d)$.
     For $y'\in E$ with $Y\in B(x_0,17t)$, the boundaries of $(\Omega-Y)/\epsilon$ converge locally in Hausdorff distance, as $\epsilon\to0$, to the
     tangent hyperplane $\nu(y')^\perp$. In the $\Theta$-frame these boundaries are graphs of $\tau$-Lipschitz functions, so by Arzelà–Ascoli the tangent
     hyperplane is the graph of a linear map of norm $\le\tau$, with $\Omega$ on the side of $\nu(y')$. Hence $\angle(\nu(y'),e)\le\arctan\tau$.
  4. So for $y',z'\in E$ with $Y,Z\in B(x_0,17t)$: $|\nu(y')-\nu(z')|\le2\tau^*(t)$.
  5. For $y',z'\in E\cap B^{d-1}(0,r_L)$, $Y,Z\in\partial\Omega\cap\frac14B$. Take $x_0:=Y$ and $t:=\sqrt{1+L^2}|y'-z'|/16$; then $|Y-Z|<17t$.
  6. The map $\nu\mapsto-\nu'/\nu_d$ is $2(1+L^2)$-Lipschitz on $\{\nu\in S^{d-1}:\nu_d\ge(1+L^2)^{-1/2}\}$. Together with step 4 this gives the stated bound on $E$.
  7. Since $\tau^*(0+)=0$, $\nabla f|_E$ extends to a continuous $G$. A Lipschitz function whose a.e. gradient agrees a.e. with a continuous $G$ is $C^1$ with
     $\nabla f=G$ (fundamental theorem of calculus on almost every segment parallel to the axes, then continuity).

  The Dini integral of the modulus is $4(1+L^2)\int_0\tau^*(t)\,dt/t<\infty$. ∎
- Consequences.
  - D.3 is a reformulation of the uniform $C^{1,\rm Dini}$ boundedness of Adolfsson–Escauriaza (1997) and Kukavica–Nyström (1998), recalled
    in LMNN's remark (Q) (TeX l. 255–257). It is new only in the explicit factor $e^{122I}$.
  - "Uniformly Dini-flat" is not weaker than $C^{1,\rm Dini}$. In particular, $C^{1,\rm DMO}$ graphs that are not $C^{1,\rm Dini}$ are not covered by D.3.
  - The ledger and NOTE should say "equivalent to $C^{1,\rm Dini}$ (Proposition H of the hostile audit)".
- D.4 compared with LMNN.
  - LMNN give $N_h(x_0,2^{-k}r_0)\le(1+\varepsilon)^kN_h(x_0,r_0)$ for $\tau<\tau_\varepsilon$, i.e. growth $\lesssim r^{-\log_2(1+\varepsilon)}$. D.1 makes $\varepsilon=84\tau$
    explicit, so $a=\log_2(1+84\tau)\le122\tau$. This is consistent with D.4's $(\rho_0/r)^{122\tau_0}$.
  - The general form $N(r)\le C\exp(C\int_r^{r_0}\theta(t)\,dt/t)$, and $N(r)\le C_1r^{-C_2\theta(r_0)}$ for non-Dini $\theta$, is standard in the Rellich/frequency
    approach. See Tao, Studia Math. 151 (2002), Lemma 3.4 and Theorem 1.2 (there $\theta$ is a modulus for the lower-order coefficients, on boundaries
    star-shaped w.r.t. the centre).
  - So D.4 is correct, and only its explicit constant for the boundary modulus is new bookkeeping.

## 6. Lemma G — standard; the sketch must be replaced by a proof (VALID WITH FIXES)

Lemma G is standard: it is a quantitative implicit function theorem. The sketch has three problems:
- it states the conclusion with unspecified $C(d,L)$ and $t_1$;
- it needs a local version, which E-ex and E.2 actually use: the graph is $C^1$ only near $p$, not on all of $B$;
- it is tagged [sketch].

Since E-ex and E.2 depend on it, I supply a complete proof. It has absolute constants and no dependence on $L$, so E.2 and E-ex need not be
labelled conditional.

**Replacement text (`constructor_A.md` l. 301–304, the statement and the parenthetical sketch).**
"**Lemma G (flatness from a modulus of continuity)** [proved]. Let $\Omega$ be a domain, $x_0=(a',f(a'))$, $t>0$, and suppose
$\Omega\cap B(x_0,25t)=\{y\in B(x_0,25t):y_d>f(y')\}$ with $f\in C^1(B^{d-1}(a',25t))$, $|\nabla f(y')-\nabla f(a')|\le\omega(|y'-a'|)$ there, $\omega$ nondecreasing,
and $\omega(25t)\le\frac14$. Then $\tau_\Omega(x_0,t)\le\frac43\,\omega(25t)$.
*Proof.* Let $m:=\sqrt{1+|\nabla f(a')|^2}$, $\nu:=(-\nabla f(a'),1)/m$, let $Q$ be a rotation with $Qe_d=\nu$, and put $F(y):=y_d-f(y')$ and $\tilde F(\eta):=F(x_0+Q\eta)$
for $|\eta|<25t$. Then $\nabla\tilde F(0)=me_d$ and $|\nabla\tilde F(\eta)-\nabla\tilde F(0)|=|\nabla f((x_0+Q\eta)')-\nabla f(a')|\le\omega(|\eta|)$. Let $\varrho:=17t$,
$Z:=\{(\xi,\zeta)\in\R^{d-1}\times\R:|\xi|<\varrho,|\zeta|<\varrho\}\subset B(0,\sqrt2\varrho)\subset B(0,25t)$, and $\omega_1:=\omega(25t)$. On $Z$, $\partial_\zeta\tilde F\ge m-\omega_1\ge\frac34$
and $|\nabla_\xi\tilde F|\le\omega_1$. As $\tilde F(0)=0$, we get $\pm\tilde F(0,\pm\varrho)\ge\frac34\varrho$ and $|\tilde F(\xi,\zeta)-\tilde F(0,\zeta)|\le\omega_1\varrho\le\frac14\varrho$, so
$\tilde F(\xi,\varrho)>0>\tilde F(\xi,-\varrho)$ for $|\xi|<\varrho$. Since $\tilde F(\xi,\cdot)$ is strictly increasing, there is a unique $\tilde f(\xi)\in(-\varrho,\varrho)$ with
$\tilde F(\xi,\tilde f(\xi))=0$, and for $\eta\in Z$, $\tilde F(\eta)>0\iff\zeta>\tilde f(\xi)$. By the implicit function theorem, $\tilde f\in C^1$ and
$\nabla\tilde f=-\nabla_\xi\tilde F/\partial_\zeta\tilde F$, so $|\nabla\tilde f|\le\frac43\omega_1$; also $\tilde f(0)=0$. As $B(0,\varrho)\subset Z$,
$\Omega\cap B(x_0,17t)=x_0+Q\{\eta\in B(0,17t):\zeta>\tilde f(\xi)\}$, i.e. $\partial\Omega\cap B(x_0,17t)\in Lip(\tau)$ for every $\tau\in(\frac43\omega_1,1)$. ∎
In particular, under (H$_L$) with $\partial\Omega\cap B$ a $C^1$ graph whose gradient has modulus $\omega$: $\tau_\Omega(x_0,t)\le\frac43\omega(25t)$ for all
$x_0\in\partial\Omega\cap\frac14B$ and $0<t\le3R/100$ with $\omega(25t)\le\frac14$."

The sentence "With D.3: uniformly $C^{1,\rm Dini}$ graphs have $S(h)<\infty$ …" (l. 304–305) is then correct. Take $\bar\tau(t):=\frac43\omega(25t)$ on
$(0,\rho_0]$, with $\rho_0\le R/100$ chosen so that $\frac43\omega(25\rho_0)<\frac1{64}$.

## 7. (DF), Proposition E.1, Theorem E, E-ex, Proposition E.2

### 7.1 (DF) and Proposition E.1 — VALID
- (DF). Similarities preserve the classes $Lip(\tau)$ and map balls to balls, so $\tau_T(v+\lambda p,\lambda\rho)=\tau_T(p,\rho)$. Every
  $q\in\partial T\setminus S(T)$ is $v+\lambda p$ with $v$ the projection of $q$ on $S(T)$, $\lambda=\operatorname{dist}(q,S(T))$ and $p\in\Lambda$. Correct.
- E.1, (B2b). $17\rho_0=17c_1s/2\le17/64$, so $B(q,17\rho_0)\subset B(0,2)$. Also $\rho\le\rho_0=c_1s/2\le c_1\operatorname{dist}(q,S(T))$ is in the (DF) range.
  $D=T\cap B(0,31)$ is a domain with $h\in C(\overline D)$ and $q\in\partial D$. The doubling indices w.r.t. $D$ and $T$ agree for radii $\le4\rho_0$. D.2 gives
  $2^kr\in(c_1s/4,c_1s/2]$, which lies in the (B2a) range, and $\int_0^{\rho_0}\bar\omega(t/s)\,dt/t=\int_0^{c_1/2}\bar\omega(u)\,du/u\le I_T$.
- The ranges (B1) $[2s,1/4]$, (B2a) $[c_1s/4,2s)$ and (B2b) $(0,c_1s/4)$ cover $(0,1/4]$. Case A gives $2M\le6M$. Correct.

### 7.2 Theorem E — VALID WITH FIXES
- Defect. The last line sets $\delta_p:=\min(\lambda,s_p/2)$ and $r_p:=\min(\lambda/4,\rho_0/2)$. In case (i), $s_p=0$, so $\delta_p=0$, which Lemma 1.2 does not
  allow; and $\rho_0$ is not defined in case (i). Each case is correct separately.
- **Fix (exact text, `constructor_A.md` l. 334).** Replace "Lemma 1.2 with $\delta_p:=\min(\lambda,s_p/2)$, $r_p:=\min(\lambda/4,\rho_0/2)$ gives $S(h)<\infty$." by
  "Lemma 1.2, with $\delta_p:=\lambda$, $r_p:=\lambda/4$ in case (i) and $\delta_p:=s_p/2$, $r_p:=\rho_0/2$ in case (ii), gives $S(h)<\infty$."
- Other checks.
  - Case (i): $B(p,32\lambda)=B(p,R/2)\subset B$, $T-p=T$, $N_g(0,8)=N_h(p,R/8)$, and $N_h(x_0,r)=N_g((x_0-p)/\lambda,r/\lambda)$.
  - Case (ii):
    - $\sigma>s_p/2$;
    - $B(x_0,17\rho)\subset B(0,\frac R4+\frac R8+\frac{17R}{512})\subset B$;
    - $\rho\le\rho_0=c_1s_p/4\le c_1\sigma/2$, inside the (DF) range;
    - $2\rho/s_p\le c_1/2$, so $\bar\omega(2\rho/s_p)$ is defined;
    - $\int_0^{\rho_0}\bar\omega(2t/s_p)\,dt/t\le I_T$;
    - $A_p<\infty$ by Lemma 1.1, with $x_0\in B(0,3R/8)$ and $2^kr\in(\rho_0/2,\rho_0]$.

  Correct.

### 7.3 Examples E-ex — VALID WITH FIXES (insert the proof below)
Replace "Examples [sketch: Lemma G and compactness of $\Lambda$]" by "Examples [proved via Lemma G]", and add the following text.
"For $T=\{y_d>g(y')\}$ with $g(y')=|y'|\psi(y'/|y'|)$ and $\psi\in C^{1,\rm Dini}(S^{d-2})$, every $p\in\Lambda$ has $|p'|\ge\mu:=(1+L^2)^{-1/2}$ and
$\operatorname{dist}(p,S(T))=1$. On $\{|y'-p'|<\mu/2\}$, $g$ is $C^1$, and $\nabla g(y')=\psi(\theta)\theta+\nabla_S\psi(\theta)$ ($\theta=y'/|y'|$) has a Dini modulus $\omega_g$
independent of $p$, because $y'\mapsto y'/|y'|$ is $4/\mu$-Lipschitz on $\{|y'|\ge\mu/2\}$. Lemma G (with $\Omega=T$, $25\rho\le\mu/2$, $\omega_g(25\rho)\le\frac14$) gives
$\tau_T(p,\rho)\le\frac43\omega_g(25\rho)$. Hence (DF) holds with $\bar\omega(u):=\frac43\omega_g(25u)$ and $c_1:=\min\{\frac1{32},\frac\mu{50},u_0\}$, where
$\frac43\omega_g(25u_0)<\frac1{64}$. For products $T_0\times\R^m$, the graph function and its modulus are unchanged."
The circular cones $\{y_d>a|y'|\}$ ($\psi\equiv a$) are covered. For $a<0$ this is the complement of a convex circular cone, with constant $|a|$.

### 7.4 Proposition E.2 — VALID WITH FIXES
- (DF) w.r.t. the vertex. $g(y')=|y'|\psi(\theta-\beta\log|y'|)$ is Lipschitz and $C^2$ off $0$, with uniform $C^2$ bounds on $\{|y'-p'|<\mu/2\}$ for
  $p\in\partial T\cap S^2$. Lemma G gives $\tau_T(p,\rho)\le C\rho$ for $\rho\le c$, and invariance under $\Lambda_s$ gives $\tau_T(p,\rho)\le C\rho/|p|$ for
  $\rho\le c|p|$. Take $c_1$ with $Cc_1<1/64$. Correct, once Lemma G is proved (§6).
- **Fix (rescaling at the vertex).** $T$ is invariant under $\Lambda_s$, but not under the dilations $y\mapsto sy$ when $\beta\ne0$. Case (i) of the proof of
  Theorem E uses $g(y):=h(p+\lambda y)$, which must be replaced. Exact text to append to the sentence "Now repeat Proposition E.1 and Theorem E with …"
  (l. 341–343): "; in case (i) of the proof of Theorem E ($p=0$) use $g:=h\circ\Lambda_\lambda$ on $T\cap B(0,32)$, $\lambda=R/64$ (note
  $\Lambda_\lambda(T\cap B(0,32))=T\cap B(0,R/2)$ and $N_g(y,t)=N_h(\Lambda_\lambda y,\lambda t)$), with $M_0:=\sup_{0<t\le R/8}N_h(0,t)$ in place of
  $N_h(0,R/8)$, since Theorem B (monotonicity at the vertex) is not available at a spiral vertex."
- Other checks.
  - Connectedness of $T\cap B(0,5)$: the orbit $s\mapsto\Lambda_sy$ stays in $T\cap B(0,5)$; vertical upward segments stay in the epigraph; the horizontal
    segment at height $c'+s_0y_3\ge c'-5s_0>5Ls_0\ge g$ stays in $T$. Correct.
  - Lemma C.3 for this $T$: it uses only Fact 1.4, [BH] and connectedness. Correct.
  - (B1) via Lemma 1.3 with $x_2=0$. Correct.
  - $N_{h\circ\Lambda_s}(y,t)=N_h(\Lambda_sy,st)$, since $\Lambda_s$ is a similarity. Correct.
- Verdict: E.2 need not be labelled conditional once the §6 proof of Lemma G is inserted. The same holds for E-ex.

## 8. Novelty

### 8.0 Searches performed (2026-12-08)
- **arXiv.** The export API returned HTTP 429 (rate limit), so I fetched abs/html pages directly. Read or grepped:
  - 2104.09012 (LMNN; source in `data/src/P132/`);
  - 2403.00279 (Cai–Zhuge; §§1–5 read in full);
  - 2405.04388 (Vita);
  - 2512.07297 (Cai–Zhu–Zhuge);
  - 2610.15465 (planar sublinear Robin problem, 2026);
  - 2307.10517 (Kriventsov–Li);
  - 2402.08881 (Kenig–Zhao, critical sets near the boundary);
  - 1107.4518 (Felli–Ferrero);
  - 2305.00612 (asymptotics without monotonicity formulas).
- **OpenAlex.**
  - Works citing LMNN (W3153145902): 35 records (2022–2026); all titles scanned, and abstracts read for W7110873921, W4414921258, W4407231295 and
    W7151528022.
  - Works citing Cai–Zhuge (W4392426193): 3 records, namely W7110873921 (planar Neumann), W7235096540 (clamped plate) and W7241631106
    (Denjoy–Carleman). None treats curved cones or general planar Lipschitz Dirichlet domains.
  - The record W4392426193 lists only the arXiv location. The second author's publication list gives "Math. Res. Lett., to appear".
- **Web searches** (general engine). Queries:
  - "doubling index boundary harmonic function exterior of a cone vertex uniform bound lateral boundary points frequency function conical domain Dirichlet";
  - "doubling index OR frequency harmonic functions vanishing on boundary planar Lipschitz OR chord-arc domain bounded conformal map quasisymmetric";
  - "nodal sets Dirichlet eigenfunctions planar Lipschitz domain sharp upper bound conformal mapping doubling index boundary two dimensions";
  - "Felli Ferrero Almgren monotonicity formula conical boundary point Dirichlet harmonic C^{1,1} perturbation of cone";
  - "Cai Zhu Zhuge Quantitative unique continuation for Neumann problem in planar … doubling index conformal";
  - "Cai Zhuge sharp estimate of nodal sets for Dirichlet Laplace eigenfunctions in polytopes journal".

  Earlier searches in the same session located Vita, Kriventsov–Li, the survey Kenig–Zhao, "Interior and Boundary Unique Continuation",
  La Matematica (2026), and Tao, Studia Math. 151 (2002). The survey has no statement on polyhedral domains or on planar Lipschitz doubling.

### 8.1 Theorem A — NEW AS FAR AS WE CAN TELL (folklore-level)
- Vita (Bull. LMS 58 (2026), arXiv:2405.04388) uses the conformal method for boundary Cauchy uniqueness on chord-arc domains, and for finiteness of
  critical points near a Dirichlet patch on $C^{1,\rm DMO}$ boundaries. He makes no doubling statement on general Lipschitz boundaries.
- Kenig–Zhao (arXiv:2402.08881, §3 "Two-dimensional case", Theorem 1.6) map planar $C^1$-Dini domains conformally to the half-plane and use odd
  reflection. They count critical points by the frequency of the reflected function, with no Lipschitz doubling statement.
- arXiv:2610.15465 (Lemma 2.3: conformal maps at Lipschitz boundary points; Proposition 1.2) gives finite vanishing order at each point for a Robin
  problem. That is neither uniform doubling nor the Dirichlet problem.
- Cai–Zhu–Zhuge (J. Funct. Anal. 2026, arXiv:2512.07297) treat Neumann problems on planar $C^{1,\alpha}$ and quasiconvex domains. They remark that
  complex-analytic tools alone give no quantitative estimates for variable coefficients.
- Zhu–Zhuge (quasiconvex) and Cai–Zhuge (polytopes) do not cover general planar Lipschitz domains.
- Credit: an observation, an elementary consequence of conformal invariance of the Laplacian (Riemann map, Schwarz reflection, Koebe distortion,
  quasisymmetry of the boundary correspondence), with the method credited to the works above. It is qualitative and specific to the Laplacian;
  (Q-quant) remains open even for $d=2$.

### 8.2 Theorem B, Corollary B.1 — KNOWN
- Classical separation of variables on the spherical cross-section.
- Kriventsov–Li, Rev. Mat. Iberoam. (online 2024-12-17), DOI 10.4171/rmi/1513 (arXiv:2307.10517): monotonicity of the doubling index at the vertex
  of a Lipschitz graph cone (Lemma 2.2, called standard; Appendix B).
- Cai–Zhuge, Lemma 2.3 (monotonicity at centres w.r.t. which the domain is star-shaped, after Kukavica–Nyström). Every cone is star-shaped w.r.t. its
  vertex; the constructor's Remark (2) after B.1 notes this route.
- Felli–Ferrero (Proc. Roy. Soc. Edinburgh A, 2013; arXiv:1107.4518): Almgren monotonicity at conical boundary points.

### 8.3 Theorem C — KNOWN IN SUBSTANCE (Cai–Zhuge 2024)
- **The paper.** Cai–Zhuge, "The sharp estimate of nodal sets for Dirichlet Laplace eigenfunctions in polytopes", arXiv:2403.00279 (v1 2024-03-01;
  Math. Res. Lett., to appear). It treats bounded $n$-dimensional Lipschitz polytopes with any Lipschitz constant, not necessarily quasiconvex. Relevant parts:
  - Lemma 2.3: monotonicity in star-shaped Lipschitz domains.
  - Lemma 2.4: propagation along curves.
  - §3: the face structure, the maximal star-shape radius $R^*(x)$, and (3.7): $R^*(x)\ge\operatorname{dist}(x,\mathscr F^{n-2})$.
  - **Lemma 4.1.** If $B_{r_0}(0)\cap P$ is star-shaped w.r.t. $0$ and $u$ is harmonic with $u=0$ on $B_{r_0}\cap\partial P$, then
    $N_u(x,r)\le C\,N_u(0,r_0/2)$ ($c_1=c_1(L)$; $C$ independent of $u$, $x$, $r$) for every $x\in B_{r_0/8}(0)\cap P$ and $0<r<c_1(R^*(x)\wedge r_0/4)$. The proof descends through lower-dimensional faces
    (the points $z_{n-j}$), which is the same mechanism as the spine induction of Proposition C.4.
  - Their introduction says: "the difficulty … lies in the uniform control of the doubling index centered at any points, particularly when the points are
    close to the corners or ridges."
- **Differences.**
  - Their bound is quantitative (linear in $N_u(0,r_0/2)$); Theorem C is not (its Remark (1)).
  - They state it only for $r<c_1R^*(x)$ and for whole polytopes. Passing to all $r<R/16$ and to a local polyhedral portion is routine (Lemma 1.3 plus a
    bounded-ratio step such as Lemma C.3), but it is not written in their paper.
  - The constructor's proof (exact separation of variables at vertices, compactness at unit scale, induction on the spine) is genuinely different.
- **Oversight.** The repository catalogue already lists Cai–Zhuge for polytopes (`catalog/openness/C2_nodal.md` l. 76, 78). Remark (3) of §4
  ("we found no statement in the sources at hand") is therefore an oversight.
- **Fix (exact text, `constructor_A.md` l. 252–253).** Replace "(3) Novelty: for $d\ge3$, non-convex polyhedral domains with large Lipschitz constant, we
  found no statement in the sources at hand; literature check needed." by
  "(3) Prior work: Cai–Zhuge (arXiv:2403.00279, 2024; Math. Res. Lett., to appear) treat bounded Lipschitz polytopes of any Lipschitz constant and prove
  $N_u(x,r)\le C\,N_u(0,r_0/2)$ ($c_1=c_1(L)$; $C$ independent of $u$, $x$, $r$) for all $x\in B_{r_0/8}(0)\cap P$ and $0<r<c_1(R^*(x)\wedge r_0/4)$, $R^*$ the maximal star-shape radius (their
  Lemma 4.1), from which they deduce $\mathcal H^{n-1}(Z(\varphi_\lambda))\le C(P)\sqrt\lambda$. Theorem C is a qualitative variant (all scales, local
  polyhedral portion) of their Lemma 4.1; the proof above (separation of variables at vertices, compactness, induction on the spine) is different and
  non-quantitative."

### 8.4 Theorem D and Lemma G
- D.1: KNOWN. It is LMNN Lemma 4 (TeX l. 249–293) with the constant tracked; the value 84 (sharp value 73.64) is bookkeeping.
- D.2: form KNOWN (LMNN's iteration; NOTE l. 60).
- D.3: KNOWN. By Proposition H it is the $C^{1,\rm Dini}$ case (Adolfsson–Escauriaza 1997; Kukavica–Nyström 1998; LMNN remark (Q)).
- D.4: the explicit statement was not found. The form is standard (Tao 2002, Lemma 3.4); D.4 is worth a remark, not a claim.
- Lemma G: standard (implicit function theorem); proof supplied in §6.

### 8.5 Theorem E, E.1, E-ex, E.2 — NEW AS FAR AS WE CAN TELL (elementary)
- Prior work at conical points concerns a single point:
  - Kriventsov–Li: at a conical point the doubling index has a limit in $[0,\infty]$, with expansions under quantitative hypotheses;
  - Felli–Ferrero: Almgren monotonicity at a perturbed-cone vertex;
  - arXiv:2305.00612 (survey).

  None of these gives bounds uniform over lateral points approaching the vertex.
- Theorem E is not covered by:
  - Cai–Zhuge: the boundary is not polyhedral, and for the complement of a convex circular cone, $\Omega\cap B(p,r)$ is not star-shaped w.r.t. a lateral
    boundary point $p$;
  - Zhu–Zhuge: the complement of a convex cone is not quasiconvex at its vertex;
  - $C^{1,\rm Dini}$ results: the boundary is not $C^1$ at the vertex;
  - Adolfsson–Escauriaza–Kenig: the domain is not convex.
- Cai–Zhuge write that their "approach may also apply to general second order elliptic equations in piecewise smooth/convex domains", without
  pursuing it. Theorem E should cite this remark.
- Assessment: Theorem E is a correct but elementary combination of vertex monotonicity, scale-invariant almost monotonicity at lateral points
  (D.1/D.2), and compactness at unit scale. E.2 (log-spiral cones reduce to the vertex) is new as far as we can tell, and equally elementary given E.1.

## 9. Overall verdict and recommendation

- **No fatal error found.** Every result is VALID or VALID WITH FIXES. All fixes are minor and fully specified above:
  - Theorem B wording (§3);
  - D.3/D.4 measurability (§5.3);
  - the Lemma G proof (§6), after which E-ex and E.2 are unconditional;
  - Theorem E's $\delta_p,r_p$ (§7.2);
  - the E-ex text (§7.3);
  - the E.2 rescaling at the vertex (§7.4).
- P132-Q1/N099 remains OPEN for $d\ge3$. The constructor does not claim otherwise, and the claims ledger is honest on this point.
- **What can be claimed, and how to credit it.**
  1. Theorem A: as an observation ("not found stated"), credited to the standard conformal method (Kenig–Zhao arXiv:2402.08881 §3; Vita).
     It is qualitative only.
  2. Theorem B, D.1, D.2, D.3: not new. Cite the classical expansion, Kriventsov–Li, Cai–Zhuge Lemma 2.3, LMNN Lemma 4 and
     Adolfsson–Escauriaza/Kukavica–Nyström. State D.3 as "equivalent to $C^{1,\rm Dini}$". D.4's explicit constants may be kept as a remark.
  3. Theorem C: not new. Present it as a qualitative variant of Cai–Zhuge, Lemma 4.1, with an independent proof (replacement Remark (3), §8.3).
  4. Theorem E (with E.1, E-ex) and E.2: the only candidates for modest new statements. Cite Cai–Zhuge's remark on piecewise smooth domains,
     Felli–Ferrero and Kriventsov–Li, and describe them as an elementary combination of known tools.
- **Recommended edits outside this file** (for the constructor or editor; not made by me):
  - `NOTE.md` §3: add Cai–Zhuge (2024), Kriventsov–Li, Cai–Zhu–Zhuge (2026) and the Kenig–Zhao survey (2026).
  - `NOTE.md` ledger row C3 and `constructor_A.md` §7 item 4 ("not polyhedral (C)"): attribute the polyhedral case to Cai–Zhuge.
  - `NOTE.md` row C6 and `constructor_A.md` §0: say that D.3 is equivalent to $C^{1,\rm Dini}$.
  - `catalog/openness/C2_nodal.md` l. 249: the "polyhedral … with large constant" angle is already settled by Cai–Zhuge.
  - Remaining per ROLES.md: a blind reconstruction, mainly of Proposition C.4/E.1 (compactness and case split) and of Theorem A.

## 10. Scratch numerics (`code_hostile/`; single thread, `nice -n 10`)
- `d1_wedge_check.py` → `d1_wedge_check.txt`. Exact planar wedges, exact angular integrals of products of wedge eigenmodes, and composite
  Gauss–Legendre quadrature in $r$; random 6-mode combinations plus local ascent. Results:
  - half-plane check $N=4\log2$ to $10^{-13}$;
  - Theorem B at the vertex: $\max N(0,\rho)/N(0,2\rho)\le0.9998$;
  - Lemma D.1 at lateral points ($|a|\le0.015$): $\max N(p,\rho)/N(p,2\rho)\le1.000000$.
- `lateral_large_L.py` → `lateral_large_L.txt`. For reflex wedges $a=1,3$ the lateral ratio reaches $1.19$ and $1.96$ (monotonicity fails off the vertex);
  for convex wedges it stays below 1.
- `constants_check.py` → `constants_check.txt`:
  - D.1: the sharp constant 73.64 at $\tau=1/64$, and $36/\log2$ as $\tau\to0$;
  - the elementary inequalities of D.1(iv);
  - $84/\log2=121.19$;
  - the D.4 integrals;
  - the Theorem A distortion factors $4/27$ and $12$.
