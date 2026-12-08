# Hostile audit — N089 (P067-Q14), `constructor_A.md`

**Version audited.** `targets/spherical-harmonic-components/constructor_A.md` at commit `7d33e95`
(md5 `58db3c21060e90dfa4fd6d076b579f9f`, verified at the start of the audit: the working-tree file and
`git show 7d33e95:...` both hash to this value). `constructor_A_lemmaT.md` is out of scope (separate audit).
Also read: `NOTE.md` (same commit), `data/pdf/P067.txt` (Nazarov–Sodin, ICM 2010, §5.1–5.2, pp. 21–23),
`code_A/*.py`. Auditor scratch code: `code_hostile/` (outputs as `.txt`).

Status of this file: complete. Written incrementally during the audit; novelty (§7), the verdict table, the
overall verdict and the recommendation (§8) are at the end.

---

## 0. Statement checked against the source

`P067.txt` p. 21 (§5.1) defines $N(g)$ as the number of connected components of $Z(g)$, "(which is one less than the
number of nodal domains)"; p. 23 (§5.2): Theorem 5.6 $N\le n^2$, Pleijel $0.69n^2$, "the sharp asymptotic upper bound is
not known yet. Simple examples show that it cannot be less than $(\frac12+o(1))n^2$". NOTE.md §2 correctly observes that
the parenthetical identity $N=D-1$ holds only for nonsingular $g$, and fixes the literal component count
$c_N=\limsup n^{-2}\max N$; constructor A works with that interpretation. I agree with the reading; note for the record
that under the alternative reading "$N:=D-1$" the target is $c_D$ (lower bound $\frac12$ from separable harmonics), and
nothing in `constructor_A.md` bears on $c_D$. EJN's Theorem 2.1 (TeX source of arXiv:math/0611627 fetched to `/tmp`, §2
"Number of ovals") was re-read: in case iii) ($n=2m$) the rotation is "adjusted slightly" so that the perturbing harmonic
is also nonzero and positive at both poles, so their harmonic is nonsingular with $m(m+1)$ ovals (all crossings and both
poles merge the positive faces). So the sharpness claim of Theorem 3 for even $n$ is correct.

## 1. Preliminaries (§1) — line by line

- **Fact 1.1** (every zero is a sign change). Strong minimum principle for the superharmonic $g\ge0$ on a connected
  neighbourhood, then unique continuation. Correct.
- **Fact 1.2** (no nodal domain inside a cap of radius $<r_n$). $g\mathbf 1_\Omega\in H^1_0(\Omega)$ (standard for a
  continuous function vanishing on $\partial\Omega$), positive eigenfunction $\Rightarrow$ first eigenvalue, strict
  monotonicity in the cap radius. Correct.
- **Fact 1.3** ($D=1+b_1(Z)$, $D\ge N+1$, equality iff nonsingular). Alexander duality for the compact graph $Z$; local
  structure at a zero of order $k$ ($2k$ equiangular arcs: Bers/Cheng — the file uses it without citation; add "Cheng,
  Comment. Math. Helv. 51 (1976)"); a component with $V\ge1$ singular vertices of degrees $2k_v\ge4$ has
  $E\ge2V$, so $b_1=E-V+1\ge V+1\ge2$. Correct.

Verdict §1: **VALID** (add the Bers/Cheng citation).

## 2. Proposition 1 — lower semicontinuity; maximisers nonsingular

Checked: disjoint connected $d/3$-neighbourhoods $U_i$, $\delta_0>0$ by compactness, both signs in every $U_i$ (Fact
1.1), so every $g'$ with $\|g'-g\|_\infty<\eta$ has a zero in each $U_i$ and each component of $Z(g')$ lies in one
$U_i$. Max of the integer-valued bounded $N$ is attained; perturb a maximiser to a nonsingular $g'$ (density: the
evaluation map $(x,g)\mapsto g(x)$ is a submersion because $\sum_j Y_j(x)^2=(2n+1)/4\pi>0$, so parametric transversality
applies). Correct. Edge case $N=1$ ($d=\infty$) trivial.

Minor: the citations "EJN [12] / Uhlenbeck" and later "[2]" point to a reference list that does not exist in the file.

Verdict: **VALID** (fix: add a bibliography or replace the dangling numbers). Novelty: folklore (the same stability
argument is used for nodal components in the literature on random nodal sets, e.g. Nazarov–Sodin's ICM survey §6.3);
not to be claimed as new.

## 3. Lemma 3.1 and Proposition 2 — resolutions of a singular nodal graph

**Lemma 3.1.** (i) and (iii) are correct: transversality of $Z(g)$ to $\partial B(v,\rho)$ in exactly $2k_v$ points for
$g$ $C^1$-close (true for $Y$ by the local form $r^k\cos(k\phi+c)+O(r^{k+1})$); no closed component inside
$B(v,\rho)$ because it would bound a disc containing a whole nodal domain, excluded by Fact 1.2 when $\rho<r_n$; disjoint
arcs in a disc realise a non-crossing perfect matching. I also checked that *every* non-crossing perfect matching is
sign-consistent (a chord joins boundary points whose index difference is odd, so the two sides of each chord carry
opposite signs), and that every region of the ball meets $\partial B$ (disjoint chords cannot bound a region alone). So
the model "at a vertex of degree $2k$: $k$ arcs, $k+1$ regions, each region collects face-ends of one sign; at a crossing
exactly one diagonal pair merges" is right, including at higher-order vertices (poles).

*Defect (minor, fully fixable).* (ii) uses tubes $T_e$ of the **same** width $\rho$ as the vertex balls. Just outside
$B(v,\rho)$ two adjacent edges are only $\approx2\rho\sin(\pi/2k_v)<2\rho$ apart (already for $k_v=2$), so the
$\rho$-tubes of adjacent edges overlap there and "$Z(g)\cap T_e$ is a single arc" is false as literally stated (the tube
also contains the end of the neighbouring arc). Fix: use tubes of width $\rho'\le\rho\sin(\pi/4k_{\max})$ and shrink $U$
so that (i) holds with $\rho'$ in place of $\rho$ outside the balls. Nothing else changes.

**Proposition 2** ($D_+=c(M_+)$, $D_-=1+\mathrm{cyc}(M_+)$). Checked: $\{g\ge0\}$ is a union of discs (shrunken positive
faces; positive ball regions) glued along arcs, one arc per face-end, hence homotopy equivalent to the bipartite
face/region graph, and replacing each star (region with $j$ positive ends) by a path with $j-1$ edges preserves $c$ and
$\mathrm{cyc}$. Alexander duality for the compact set $\{g\ge0\}$ gives $D_-=1+b_1$. The algebra
$D=1+f_++\sum_K(|E_K|-2|V_K|+2)$ is correct. Two hypotheses are used silently and should be stated: faces must be open
discs (an annular face would add a cycle not seen by $M_+$; the "Setting" does say "topological discs", fine), and $M_+$
must be allowed to have loops/multi-edges (a face touching a vertex twice, or $m=1$ in Theorem 3 where two faces share two
crossings). Both are harmless.

Verdict: **VALID WITH FIXES** (tube width; state the loop/multi-edge convention). Novelty: the identity
$c(M_-)=1+\mathrm{cyc}(M_+)$ is planar duality, the same bookkeeping as in the Bogomolny–Schmit percolation model of nodal
domains (crossings of a separable grid resolved one way or the other = bond percolation on the lattice of positive faces
and its dual); I found no written version for spherical harmonics with higher-order vertices, but it is elementary and
should be presented as a lemma, not a result.

## 4. Theorem 3 — near $Y_{n,m}$, $N(g)\le m(n-m+1)$

Checked line by line.
- Structure of $Z(Y_{n,m})$: $R=n-m$ simple zeros of $p_n^m$, $2m$ half-meridians, $2mR$ crossings, poles of degree $2m$.
  Hessian at a crossing in the frame $(\partial_\theta,\sin^{-1}\theta\,\partial_\varphi)$: I recomputed it with the
  Christoffel symbols $\Gamma^\theta_{\varphi\varphi}=-\sin\theta\cos\theta$, $\Gamma^\varphi_{\theta\varphi}=\cot\theta$; the
  diagonal entries vanish because $\cos m\varphi_j=0$ and $p_n^m(\theta_i)=0$, the off-diagonal entry is
  $\mp m\,(p_n^m)'(\theta_i)/\sin\theta_i\neq0$. Correct.
- Faces: $(R+1)\times2m$, discs, $f_+=f_-=m(R+1)$. Correct.
- Merge graph degrees: a crossing between rows $i-1,i$ can only join diagonal positive faces in these two rows; a
  non-polar face has $\le4$ crossing corners, a polar one 2 crossing corners plus its pole-forest degree; the pole merges
  give a forest (one path per region of the non-crossing matching), so $\le t_0-1$ edges inside a component.
- Deficits: if $K$ meets $\ge2$ rows, its top and bottom rows are distinct; in a non-polar extreme row every face has
  $K$-degree $\le2$ (an edge through an outer corner would put a face of the next row into $K$), deficit $2t\ge2$; in a
  polar extreme row with $t_0$ faces of $K$ the degree sum is $\le2t_0+2(t_0-1)=4t_0-2$, deficit $\ge2$. So
  $\sum_K\deg\le4|V_K|-4$. The one-row cases and
  $R=0$ (lunes, two pole forests) are handled correctly. Hence every term of Proposition 2 is $\le0$ and
  $N=D-1\le f_+=m(n-m+1)$ for nonsingular $g\in U$; singular $g\in U$ by Proposition 1 with $U$ open. Correct.
- $\max_m m(n-m+1)=\lfloor(n+1)^2/4\rfloor$; equality $m(m+1)$ for $n=2m$ is attained by EJN (their rotation is tilted
  so that the perturbation is positive at the poles as well; see §0). Correct.

Small points (all minor): (1) for $m=1$ the poles are *regular* points of $Z(Y)$ (degree 2), not vertices; the proof
still works (empty pole forest) but the sentence "the two poles (degree $2m$)" should say "$m\ge2$". (2) "Separable"
must mean separable in spherical coordinates, up to rotation (Lamé/sphero-conal harmonics are not covered; NOTE.md says
so). (3) **Scope of "near".** $U=U_{n,m}$ is not quantified, and it is necessarily tiny: Theorem 4's harmonic is
$Y_{n,n/2}+O(n^{-6})$ in sup norm and (if Lemma T holds) has more than $m(m+1)$ components, so $U$ cannot contain the
$2n^{-6}$-ball. Moving the cap cut from $\theta_1-n^{-1/2}$ to $\theta_1-\delta$ ($\delta>0$ fixed, small) the same proof
runs with $t=n^{O(1)}2^{-n}e^{-5\delta n}$ and $\varepsilon=n^{O(1)}e^{-5\delta n}$ ($|S'|\ge5$ on $(0,\theta_1]$; the
cap and band conditions of Lemma D and Lemma T only improve),
so $U$ cannot even contain a sup-norm ball of radius $e^{-cn}$ for some $c>0$ and large $n\in28\mathbb N$. Theorem 3 is a
statement about an unquantified neighbourhood only; the phrase in NOTE.md §5 "Perturbing separable harmonics cannot beat
1/4" and Remark 4(c) ("cannot come from small perturbations") must be qualified accordingly — Theorem 4 *is* a small
perturbation of a separable harmonic.

Verdict: **VALID WITH FIXES** (the three wording fixes above, plus the Lemma 3.1 tube fix it inherits).

### Remarks 4(a)–(c) and §7 item 2
- 4(a): correct as stated: equality $D=1+f_+$ forces $|E_K|=2|V_K|-2$ for every $K$, and $M_+=\emptyset$ (every
  crossing and both poles merge negative faces) achieves it. That needs a perturbation of one sign at all $2mR$ crossings,
  which exists for $n=2m$. The claim that such a perturbation is "not available for odd $n$ with $m=(n+1)/2$" is asserted
  without proof; label it heuristic.
- **4(b) is false.** Claim: "for any singular $Y$ whose faces all have at most 4 crossing corners (pole-type vertices
  allowed), small perturbations give $N\le\min(f_+,f_-)$; to beat $f/2$ one needs faces of one colour with $\ge5$
  corners." Counterexample at the level of the combinatorial model that Proposition 2 makes exact: the cuboctahedral
  checkerboard (12 four-valent vertices, 6 squares $=F_+$, 8 triangles $=F_-$, all faces $\le4$ corners). Resolving every
  crossing so that the squares merge gives $M_+=$ octahedron graph, $c=1$, $\mathrm{cyc}=7$, so $D=9$ and $N=8>\min=6$
  and $>f/2=7$ (`code_hostile/remark4b_counterexample.txt`). The degree count only gives $|E_K|\le2|V_K|$ for 4-cornered
  faces; the deficit of 4 per component in Theorem 3 comes from the *row structure* of the separable grid, not from the
  corner count. The correct mechanism is colour imbalance (as NOTE.md (A3) itself says: few-cornered faces of one colour).
  Whether a spherical harmonic realises such a graph is open, so the remark is false as a combinatorial statement and
  unproved as a statement about harmonics. **§7 item 2** ("any substantial improvement needs nodal graphs with faces of
  $\ge5$ corners of one colour") rests on 4(b) and must be deleted or replaced by "needs unbalanced colour classes or
  non-perturbative constructions".
- 4(c): see scope point (3) above.

## 5. Theorem 4 — two-scale construction (conditional on Lemma T)

### 5.1 Construction and signs (S1), (S2)
$n\in4k\mathbb N$, $m=n/2$ (even), $m'=n/4k$, $g=Y+\varepsilon E+th$, $\varepsilon=n^{-6}$, $t=2^{-n}n^{-10}$.
- Sup bounds: $|p_n^\mu|^2\le(2n+1)/2$ from the addition theorem with the stated $L^2$ normalisation — correct.
  Derivative bounds $\|D^jf\|_\infty\le C_jn^j\|f\|_\infty$: correct (restriction of a homogeneous polynomial of degree $n$
  to a great circle is a trigonometric polynomial of degree $\le n$, so Bernstein gives $|\nabla_Sf|\le n\|f\|$ and
  $|\partial_s^2f|\le n^2\|f\|$ along geodesics; the non-symmetric part of $\nabla^3f$ is curvature times lower
  derivatives). In the charts used later (coordinates $(\theta-\theta_0,\ \sin\theta_0(\varphi-\varphi_0))$) the constants
  pick up powers of $1/\sin\theta_0$: harmless in the band, and in the caps $\sin\theta_0\ge\mu'$, so all cap constants
  depend on $k$ (the file writes $c_\eta$; should be $c_{\eta,k}$).
- (S1): $\sin\theta_i^Y>\alpha_{n,m}=\sqrt{n^2-1}/(2n+1)\ge\frac12(1-\frac1n)$ (checked: equivalent to
  $4n^3+4n^2\ge4n^3-3n-1$); $\cos n\varphi_j=-1$, $E(p)=\sin^n\theta_i^Y\ge2^{-n}/4$; $\partial_\varphi E(p)=0$;
  $t\sqrt{n+1}\le\varepsilon E(p)/8\iff32\sqrt{n+1}\le n^4$. Correct.
- (S2): $\cos m\varphi'_j=(-1)^{k(2j+1)}=-1$ ($k$ odd), $\cos n\varphi'_j=+1$, so $Y(q)=-p_n^m(\theta'_i)<0$ and
  $E(q)=-\sin^n\theta'_i<0$; southern cap by $p_n^\mu(\pi-\theta)=(-1)^{n-\mu}p_n^\mu(\theta)$ with $n,m$ even. Correct.
  (Oddness of $k$ is a convenience: it makes both terms negative, so no *lower* bound on $p_n^m$ is ever needed.)

### 5.2 Lemma A (forbidden zone)
- Transformation $u=\sqrt{\sin\theta}\,p$, $Q=(n+\frac12)^2-(\mu^2-\frac14)/\sin^2\theta$: recomputed, correct.
- (i) Riccati comparison $v=w-s$, $v'=-v(w+s)+|s'|$, $\theta v\to\mu+\frac12-\sqrt{\mu^2-\frac14}>0$: correct.
- (ii) The supersolution inequality $V'>-2sV+|s'|$ for $V=1/\sin\theta$ reduces exactly to
  $A(2-\cos\theta)/\sin\theta-2B\sin\theta>s\cos\theta$ (re-derived); sufficient condition true for $\theta\le0.1$,
  $n\ge4$ ($3.75-0.405>2$ at $n=4$). Limit at 0 below 1: correct. Conclusion $|p'|\le\frac{n+4}{2\sin\theta}p$ (in fact
  $n+2$ suffices). Numerically the ratio $|p'/p|/\frac{n+4}{2\sin\theta}$ on $[0.005,0.1]$ is $0.933,\dots,0.998$ for
  $n=56,\dots,2016$ (`code_hostile/lemma_checks.txt`): the bound is nearly sharp but holds.
- (iii) $n^2\sigma^2-s^2=\frac1{4\sin^2t}+n+\frac14$ (re-derived); $\int_0^{\pi/6}dt/\sigma=\log\sqrt3=0.549306$
  (closed form via $x=\cos t$, confirmed to 12 digits); $\pi/6-\theta_c\approx1/(2\sqrt3n)$,
  $\sigma(\theta_c)=O(n^{-1/2})$. Correct. Cosmetic: $0.5493(1+\frac1{4n})\le0.55$ only for $n\ge197$; for smaller $n$ the
  excess is absorbed in $Cn^{-1/2}$ (fine, $C$ is unspecified). Numerically the true log-excess over
  $\sqrt{(2n+1)/(4\sin\theta)}e^{-nS}$ is about $-3$ to $-5.5$, far below the allowance $\approx0.55$.

Verdict Lemma A: **VALID**.

### 5.2 (continued) Lemma P (oscillatory zone)
- (i) $F'=-u'^2Q'/Q^2$: correct (Sonin–Pólya with $k\equiv1$, $\phi=Q$ increasing). Equatorial values: I re-derived
  the odd case from $(1-x^2)P_n^{\mu\prime}=(n+\mu)P^\mu_{n-1}-nxP_n^\mu$, giving
  $\bar P_n^{\mu\prime}(0)^2=\frac{2n+1}{2n-1}(n^2-\mu^2)\bar P^\mu_{n-1}(0)^2\ge\frac{(2n+1)\sqrt{n^2-\mu^2}}\pi$, as
  claimed; Wallis bound $w_{2a}\ge(\pi(a+\frac12))^{-1/2}$ is the classical one. Numerically $F(\pi/2)=0.735$
  ($\mu=n/2$) and $0.637$ ($\mu=n/28$) for $n=56..2016$, $\ge1/\pi$.
- (ii) Modified Prüfer equation $\psi'=Q^{1/2}+\frac{Q'}{4Q}\sin2\psi$: re-derived, correct; (a), (b), (c) correct
  (for (c) I checked the case where the next multiple of $\pi$ is not reached inside $J$: then the distance to $\partial J$
  controls it, as stated).
- (iii) Sturm–Wronskian argument with $v=\cos(\sqrt K(\theta-\theta_c))$, $W(\theta_c)=u'(\theta_c)>0$: correct;
  $Q(\theta_1)\ge Q'(\theta_1)(\theta_1-\theta_c)$ uses $Q'$ decreasing: correct; $Q'(\pi/4)=4A=n^2-1$: correct.
  Numerically $Q(\text{first zero})/n^{4/3}=4.3\to5.24$ ($n=56\to2016$), consistent with the Airy prediction
  $\approx2.34\,(2\sqrt3)^{2/3}\approx5.4$.
- Notation clash: in (iii) "$\theta_1$" is the first zero of $u$, while in §5 "$\theta_1$" is the cap edge
  $S(\theta_1)=\log2$ (and $\theta_1^Y$ is the first zero of $p_n^m$). Rename.

Verdict Lemma P: **VALID** (rename $\theta_1$ in (iii)).

### 5.3 Lemma D (resolving a nondegenerate crossing)
Checked every constant: contraction factor $\frac1{10}$; $|T(0)|\le\gamma/\sigma$, image in $\bar B(0,2\gamma/\sigma)$ since
$1.2\le2$; $2\gamma/\sigma\le r/10$; uniqueness by the integral form of the mean value theorem on the convex disc;
$|G(z_*)-P(0)|\le(\gamma+1.1\sigma\cdot\frac{2\gamma}\sigma)\frac{2\gamma}\sigma=6.4\gamma^2/\sigma<\pi_0$; on $\partial B$:
$Mr^3/6+\sigma r^2/10<\sigma r^2/8$; arcs $|\sin2\phi|<\frac14$ have half-width $\frac12\arcsin\frac14=0.1263<0.13$;
$|\partial_\phi G|\ge\sigma r^2(\sqrt{15}/4-\frac1{20}-\frac1{40})>0$ (uses $|\nabla F-Az|\le Mr^2/2$); no closed component
(an enclosed extremum would be a second critical point); diagonal $\Lambda$: $sG\ge\pi_0-\gamma^2/(1.96\sigma)>0$.

Verdict Lemma D: **VALID**.

### 5.4 Assembly
**Band crossings.** $\sigma_p\ge\frac n2\pi^{-1/2}Q^{1/2}\ge\frac{1}{2\sqrt\pi}n^{5/3}=0.282\,n^{5/3}$ (Lemma P(i),(ii)(b),(iii));
numerically $\sigma_p/n^{5/3}\approx2.5\to6.0$ at the first zero. In the chart $(\theta-\theta_i,\sin\theta_i(\varphi-\varphi_j))$
the coordinate Hessian of $Y$ at $p$ is exactly $\begin{pmatrix}0&a\\a&0\end{pmatrix}$ (no metric correction at $p$); flip
one axis if $a<0$. $M\le C_3n^{7/2}$, $r_p=\sigma_p/20M\ge cn^{-11/6}$, $\gamma\le6n\varepsilon E(p)$,
$\rho\le Cn^{-4}$, $\pi_0\in[\frac78,\frac98]\varepsilon E(p)$; the four checks (exponents $n^{-1/6}$, $n^{-2}$ and the
constant $1030=8\cdot36/0.28$) are right. **Correct.**

**Cap crossings.** $Q_{n,m'}\ge n^2(1-\mu'^2/\sin^2\theta)\ge c_\eta n^2$ on $I_n$, $\kappa_{I_n}=O(1/n)$,
$\sigma_q\ge c_\eta tn^2$, $M\le Ctn^{7/2}$, $r_q=cn^{-3/2}$; the variation of $p_n^m$ and $\sin^n$ over $B(q,r_q)$ is
$e^{O(n^{-1/2})}$ by Lemma A(ii); I re-derived that the four Lemma D conditions reduce to
$\pi_0\le ct$, $ctn^{-1/2}$, $ct\sin^2\theta$, $ctn^{-1}$, i.e. to $\pi_0\le c'tn^{-1}$ as stated. $\sin^n\theta\le
2^{-n}e^{-nS(\theta)}$: the derivative of $\log\frac1{\sin\theta}-S$ is $\sigma-\cot\theta\le0$ (since
$\cot^2\theta\ge\frac1{4\sin^2\theta}-1$) and the value at $\pi/6$ is $\log2$ — correct (grid minimum $=\log2$ to 11
digits). $S'(\theta_1)=-5.06\le-4$, so $p_n^m\le Cn^{1/2}2^{-n}e^{-4\sqrt n}\ll tn^{-1}$ on $I_n$. **Correct.** (Finite-$n$
illustration, constructor's script rerun: at $n=2016$, $\log_{10}p_n^m=-719.6$ at the top of $I_n$ versus
$\log_{10}t=-639.9$.)

**Lemma T — plausibility and sufficiency** (the proof file `constructor_A_lemmaT.md` is out of scope).
*Sufficiency.* Given Lemma D at every band crossing (positive faces merge) and every cap crossing with both parallels in
$I_n$ (negative $h$-cells merge), Lemma T(a),(b) imply exactly what the count uses: the boundary of each negative band
face in rows $1..m-1$, resp. of each positive $h$-cell with both parallels in $I_n$, is a closed curve of $Z(g)$ (4 tube
arcs, 4 ball arcs), the only other zeros in its neighbourhood are the second arcs in the corner balls, which are disjoint
from it; so it is clopen in $Z(g)$, i.e. a component. Two clarifications are needed in the statement: (1) "in a
neighbourhood of $\mathcal F_{\rm band}$" must mean the $w$-collar *including the polar side* of $\theta_1^Y$ and
$\theta_m^Y$ (rows 0 and $m$ are not controlled otherwise); (2) the tube/ball matching needs $w\le0.12\,r$ so that tube
ends hit $\partial B$ inside the four arcs of Lemma D(b). The simplest way: take the *uniform* radius $r_p:=cn^{-11/6}$ at
all band crossings (I checked Lemma D still holds: $\gamma\le6n^{-5}\le\sigma_pr/20\gtrsim n^{-1/6}$,
$\pi_0\le2n^{-6}\le\sigma_pr^2/20\gtrsim n^{-2}$) and $r_q:=cn^{-3/2}$ in the caps, with $w=r/10$.
*Plausibility.* I re-derived the four lower bounds of the outline with exponents: parallel tubes
$|\partial_\theta Y|\ge\frac12|p'(\theta_i)|\cdot\frac2\pi m\cdot\frac{r_p}2\gtrsim n^{2/3}\cdot n\cdot n^{-11/6}=n^{-1/6}$ (needs
$w\lesssim n^{2/3}/n^{5/2}$, i.e. $w\lesssim n^{-11/6}$ — consistent); meridian tubes
$|\partial_\varphi Y|/\sin\theta\ge c\,n\cdot n^{2/3}r_p\gtrsim n^{-1/6}$; off tubes $|Y|\gtrsim n^{-7/6}\cdot n^{-5/6}=n^{-2}$;
against $\|P_{\rm band}\|_{C^1}\le2n^{-5}$, $|P_{\rm band}|\le2n^{-6}$. Caps: $|\partial_\nu(th)|\gtrsim tn^{1/2}$,
off-tube $|th|\gtrsim tn^{-1}$, against $\|P_{\rm cap}\|_{C^1}\lesssim n^{3/2}2^{-n}e^{-3.9\sqrt n}$. All margins are
polynomial (band) or super-polynomial (caps); I found no obstruction. **Lemma T as stated is plausible and (with the two
clarifications) sufficient.** It remains unproved in the audited file.

**Count.** Rows $1..m-1$ give $m(m-1)$ negative faces; each cap gives $m'$ positive $h$-cells per row and $\rho_n-1$
rows; Lemma P(ii)(a) with $\sqrt{Q_{n,m'}}\ge n\sqrt{1-\mu'^2/\sin^2\theta}$ gives
$\rho_n\ge\frac n\pi\int_{\arcsin\mu'+\eta}^{\theta_1}\!\sqrt{1-\mu'^2/\sin^2\theta}\,d\theta-O_\eta(\sqrt n)$ (the
$n^{-1/2}$ cut costs $O(\sqrt n)$ rows). Disjointness band/caps clear. $N(g)\ge m(m-1)+2m'(\rho_n-1)$ and the limit
$n\to\infty$ then $\eta\to0$ give $c_N\ge\frac14+c_0(\mu')$. **Correct given Lemma T.** (The poles are singular zeros of
order $m'$ of $g$; irrelevant, only certified ovals are counted.)

### 5.5 Recomputed constants (independent mpmath code, `code_hostile/c0_recompute.txt`)
| quantity | constructor | auditor |
|---|---|---|
| $\theta_1$ ($S(\theta_1)=\log2$) | 0.097063 | 0.0970632485 |
| $c_0(1/12)$ | 0.000257 | 0.0002570960 |
| $c_0(1/20)$ | 0.001008 | 0.0010083270 |
| $c_0(1/24)$ | 0.001079 | 0.0010789864 |
| $c_0(1/28)$ | 0.001082 | **0.0010820723** |
| $c_0(1/36)$ | 0.001015 | 0.0010154195 |
| $\sup_\mu c_0$ | 0.001086 at 0.0382 | 0.0010859828 at $\mu=0.038234$ |
| $\frac14+c_0(1/28)$ | 0.251082 | 0.2510820723 |
| Remark (3) ratio | 72% | 72.2% |

The formula for $c_0$ is the right density: two caps $\times\ m'=\mu'n$ positive cells per row $\times\
\frac n\pi\int\sqrt{1-\mu'^2/\sin^2\theta}$ rows. The constructor's finite-$n$ table was reproduced exactly at $n=2016$
(17 rows in $I_n$, count $1017360$ versus EJN $1017072$).

### 5.6 Remarks of §5.4
- **Remark (2) is wrong (numerically negligible).** Claim: sacrificing near-caustic band rows (resolver $s_*^n$ instead of
  $2^{-n}$) does not pay; optimum at $s_*=\frac12$. But the band row density vanishes like $\sqrt{\sin\theta-\frac12}$ at
  the caustic, so the loss is $O(\delta^{3/2})$ while the cap gain is linear: with $s_*=\frac12+\delta$,
  $\text{net}(\delta)-c_0\approx0.00835\,\delta-0.490\,\delta^{3/2}$, maximal near $\delta=1.3\cdot10^{-4}$ with gain
  $+3.6\cdot10^{-7}$ (exact quadrature: `code_hostile/tradeoff_remark2.txt`). Replace by "the optimum is at
  $s_*=\frac12+O(10^{-4})$ and improves $c_0$ only in the 7th decimal". No effect on Theorem 4.
- Remarks (1), (3), (4): correct / harmless.

Verdict Theorem 4: the conditional implication "Lemma T $\Rightarrow c_N\ge\frac14+c_0(\frac1{28})$" is **VALID WITH
FIXES** (Lemma T's two clarifications; notation $p_n^{m\prime}$ in §5.4 means $(p_n^m)'$ but reads as the Ferrers
function of order $m'=n/4k$ — write $(p_n^m)'$; constants depending on $k$). Theorem 4 itself is **not yet proved**: its
status [conditional on Lemma T] in the file and in NOTE.md (C3) is accurate.

## 6. Constructor numerics (§6 of `constructor_A.md`) — rerun

All runs at `nice -n 10`, at most 2 threads.
- `code_A/validate_ejn.py`: reproduced exactly ($n=4$: $N=6$; $n=6$: $N=12$; $n=8,\dots,16$ rejected because the two grid
  resolutions disagree). The file correctly concludes that grid counting certifies nothing for these nearly singular harmonics.
- `code_A/check_thm4.py` ($k=7$, $\eta=0.002$), both table rows reproduced to all printed digits:
  $n=2016$: $\log_{10}p_n^m(\theta_1)=-607.00$ vs $\log_{10}t=-639.92$, 17 rows in $I_n$ (prediction 17.3), count
  $1017360$ vs EJN $1017072$, ratio $0.250319$ / $0.250638$ (empirical edge 0.08924, 26 rows);
  $n=8064$: $-2427.63$ vs $-2466.57$, 95 rows (94.7), count $16307136$ vs $16261056$, ratio $0.250771$ / $0.250948$
  (edge 0.09468, 115 rows).
  These check one-dimensional inputs only; they certify no nodal count, as the file says.
- Auditor checks (`code_hostile/lemma_checks.txt`, $n=56,112,224,448,896,2016$): the Lemma A(ii) ratio is $\le0.998$; the
  Lemma A(iii) log-excess is between $-5.5$ and $-2.3$ (allowance $0.55$); Lemma P(i) gives $F(\pi/2)=0.733$–$0.735$ for
  $\mu=n/2$ and $0.637$ for $\mu=n/28$; for Lemma P(iii) the gap from $\theta_c$ to the first zero is more than twice
  $\pi/(2\sqrt Q)$, with $Q/n^{4/3}=4.34\to5.24$; $\sigma_p/n^{5/3}=2.52\to5.95$, against the $0.28$ used. No discrepancy.

## 7. Novelty

### Searches performed
- **arXiv API**, 18 queries (results in `code_hostile/arxiv_search.txt`): `ovals AND "spherical harmonic(s)"`;
  `"spherical harmonics" AND "connected components" AND nodal`; `ti:"nodal domains" AND ti:"spherical harmonics"`;
  `"nodal domains" AND "spherical harmonics" AND maximal`; `"number of nodal domains" AND sphere`; `Leydold AND nodal`;
  `"nodal set" AND "spherical harmonics" AND components`; `"nodal lines" AND "spherical harmonics" AND perturbation`;
  `"harmonic polynomials" AND ovals`; `"nodal domains" AND separable AND perturbation AND crossings`;
  `"avoided crossings" AND "nodal lines"`; `Pleijel AND sphere AND "nodal domains"`; `Eremenko AND Jakobson AND Nadirashvili`;
  `Courant AND "spherical harmonics" AND "nodal domains"`; `"nodal components" AND "Laplace eigenfunctions" AND maximal`;
  `"many nodal domains"`; `"nodal set" AND "spherical harmonic" AND "number of components"`. Hits: Nazarov–Sodin
  (0706.2409, 2006.07730), EJN (math/0611627), Bérard–Helffer (1409.2333, 1506.02374), Magee (1310.7977), Jung–Zelditch
  (1908.00979), Sartori (2208.04208), Monastra–Smilansky–Gnutzmann (nlin/0212006), Buhovsky–Logunov–Sodin (1811.03835),
  discrete nodal domain papers. None bounds the maximal number of components beyond $n^2/4$, and none states Theorem 3.
- **OpenAlex citing works** (`code_hostile/openalex_citing.txt`), all titles screened: EJN (W2656397757), 36 works;
  Nazarov–Sodin ICM 2010 (W2158396684), 37 works; Leydold, Topology 35 (1996) (W1964276313), 41 works. Opened: Gu–Yau,
  arXiv 2612.03571 (Dec 2026; critical points, not components); Kozhasov, PhD thesis SISSA 2018 (critical points; restates
  Leydold's 1996 domain conjecture as open beyond degree 6); Bérard–Helffer, Sémin. Théor. Spectr. Géom. 32 (2015) and
  arXiv 1407.5564 (Stern-type constructions; restate Leydold's conjecture and say Leydold built regular harmonics with
  $\approx\ell^2/4$ domains); Badger–Jeznach (caloric polynomials, cited in NOTE.md).
- **Web** (recorded terms): "Leydold conjecture nonsingular spherical harmonics maximal number nodal domains k^2+k+1
  disproved"; "spherical harmonic degree n nodal set more than n^2/4 connected components construction 2025 2026";
  "Eremenko Jakobson Nadirashvili ovals spherical harmonics n^2/4 improved lower bound number of nodal components";
  "perturbation of separable spherical harmonic nodal set crossings resolution maximal number of components optimal";
  "Nazarov Sodin ICM 2010 maximal number of nodal components spherical harmonic degree n open problem";
  "Extremal and typical results in Real Algebraic Geometry thesis spherical harmonics nodal"; plus five earlier exploratory
  searches whose hits are subsumed by these. Extra hits: Sodin's Ascona slides ("the sharp asymptotic upper bound is not known
  yet (likely, $\frac12n^2$)"), Jakobson's talk slides ("examples (E-J-N, 2006) with $\sim n^2/4$ disjoint components"),
  Mukherjee–Saha arXiv 2003.04833 (metric perturbations; irrelevant). (The search engine's own summaries twice asserted
  that later constructions exceed $n^2/4$; the cited sources do not say so, and I disregarded those summaries.)
- **Leydold.** PhD thesis, Vienna 1993, *Nodal properties of spherical harmonics* (full text from the department's paper
  server, read in `/tmp`). Chapter "Non-singular curves": Theorem 1 (p. 63) constructs non-singular harmonics of degree
  $\ell=2k$ with $k^2+k+1$ nodal domains (i.e. $m(m+1)$ components, $m=k$: the even case of EJN, by the same mechanism) and
  of odd degree; Theorems 2/2a give global upper bounds $(\ell-1)(\ell-2)+3$ and $(\ell-1)(\ell-3)+4$; the Remark on p. 66
  reads: *"After making a lot of numerical experiments we can conjecture that (i) gives the maximal number of nodal domains
  for non-singular spherical harmonics of even degree. If the degree is odd (ii) this might remain true at least for
  spherical harmonics of higher degree."* The "nodal pattern" chapter (dual graph is a tree iff nonsingular) contains no
  analogue of Proposition 2 or Theorem 3. Leydold, Topology 35 (1996): domain conjecture $\frac12(\ell+1)^2$, $\frac12\ell(\ell+2)$
  (proved for $\ell\le6$).
- **Lewy** (Comm. PDE 1977) and Stern / Bérard–Helffer: constructions with the *minimal* number of components (1 or 2), by
  perturbing separable or zonal harmonics; no maximal-count statement.

### Verdicts
| Result | Novelty |
|---|---|
| Facts 1.1–1.3 | KNOWN (Courant; Cheng, Comment. Math. Helv. 51 (1976); Alexander duality; Faber–Krahn) |
| Prop 1 | KNOWN / folklore (stability of nodal components; density of nonsingular harmonics) |
| Lemma 3.1, Prop 2 | Elementary planar duality, the deterministic version of the Bogomolny–Schmit percolation picture (Phys. Rev. Lett. 88 (2002) 114102). This exact formulation, with higher-order vertices, is NEW AS FAR AS WE CAN TELL; present it as a lemma |
| **Theorem 3** | **NEW AS FAR AS WE CAN TELL.** Not in EJN (construction only), Leydold 1993/1996 (constructions, global bounds, conjectures), Bérard–Helffer, Nazarov–Sodin, or any citing work screened. It is a local, sharp confirmation of Leydold's 1993 non-singular conjecture in a neighbourhood of every separable harmonic |
| Lemmas A, P | KNOWN techniques (Liouville–Green/Riccati comparison, Sonin–Pólya, modified Prüfer, Sturm); the quantitative forms are routine |
| Lemma D | Routine (quantitative Morse lemma) |
| **Theorem 4** (if Lemma T holds) | **NEW AS FAR AS WE CAN TELL.** No improvement of $\frac14$ for components was found anywhere. If true, it **disproves Leydold's 1993 conjecture** for non-singular harmonics of even degree $n\in28\mathbb N$, $n$ large: Proposition 1 gives a nonsingular $g'$ with $N(g')+1\ge(\frac14+c_0-o(1))n^2>\frac{n^2}4+\frac n2+1$ domains (Leydold's $k^2+k+1$ with his $k=n/2$). This must be stated and cited |

**Attribution of the lower bound $\frac14$.** For even degree it is in Leydold's 1993 thesis (Theorem 1, p. 63), predating
EJN (2007, Theorem 2.1, all $n$). NOTE.md and `constructor_A.md` cite only EJN; add Leydold 1993 and his non-singular
conjecture.

## 8. Summary of verdicts

| Result | Verdict |
|---|---|
| §1 Facts 1.1–1.3 | **VALID** (add the Bers/Cheng citation) |
| Prop 1 | **VALID** (replace the dangling reference numbers) |
| Lemma 3.1 + Prop 2 | **VALID WITH FIXES**: tube width $\rho'\le\rho\sin(\pi/4k_{\max})$; faces must be discs; allow loops/multi-edges in $M_+$ |
| Theorem 3 | **VALID WITH FIXES**: for $m=1$ the poles are regular points; "separable" means in spherical coordinates up to rotation; $U$ is unquantified and necessarily exponentially small (conditional on Lemma T), so qualify Remark 4(c) and NOTE.md §5 |
| Remark 4(a) | the "not available for odd $n$" part is unproved; label it heuristic |
| Remark 4(b), §7 item 2 | **FALSE** (cuboctahedral counterexample: $N=8>\min(f_\pm)=6$, $f/2=7$, all faces $\le4$ corners); delete or replace by the colour-imbalance mechanism of NOTE.md (A3) |
| Lemma A (i)–(iii) | **VALID** |
| Lemma P (i)–(iii) | **VALID** (rename $\theta_1$ in (iii)) |
| Lemma D | **VALID** |
| §5.4 band and cap assembly | **VALID** (write $(p_n^m)'$; constants depend on $k$) |
| Lemma T | **NOT PROVED** in the audited file (outline). Plausible: four lower bounds re-derived, with polynomial and super-polynomial margins. Sufficient, given two clarifications: the collar on the polar side of $\theta_1^Y,\theta_m^Y$, and uniform radii $r_p=cn^{-11/6}$, $r_q=cn^{-3/2}$ with $w\le0.1r$ for the tube/ball matching |
| Theorem 4, reduction "Lemma T $\Rightarrow c_N\ge\frac14+c_0(\frac1{28})$" | **VALID WITH FIXES** (the fixes above) |
| Theorem 4, unconditional | not established; status [conditional on Lemma T] is correct |
| Remark 5.4(2) | **FALSE but negligible**: the optimum is at $s_*=\frac12+1.3\cdot10^{-4}$ and gains only $3.6\cdot10^{-7}$ |
| $c_0(\frac1{28})$ | **confirmed**: $0.0010820723$; $\sup_\mu c_0=0.0010859828$ at $\mu=0.038234$; $\frac14+c_0(\frac1{28})=0.2510820723$ |

**Overall verdict.** I found **no fatal error**. Every proved step of `constructor_A.md` (commit `7d33e95`) survives
line-by-line checking, after the minor fixes listed above. Two remarks are false (4(b) together with §7 item 2, and
5.4(2)); neither is used in a proof. Theorem 3 is a correct and, as far as we can tell, new sharp local result. Theorem 4 is
a correct reduction to Lemma T. Lemma T is plausible and sufficient but unproved here, so $c_N>\frac14$ remains
**conditional**.

**Recommendation.**
1. Apply the fixes in the table. Delete or replace Remark 4(b) and §7 item 2, and correct Remark 5.4(2).
2. NOTE.md: reword the §5 forbidden route "Perturbing separable harmonics cannot beat $\frac14$" to "within the
   (unquantified, necessarily very small) neighbourhood $U$ of Theorem 3 nothing beats $m(n-m+1)$". Qualify C2's "near
   separable harmonics" the same way.
3. Cite Leydold 1993 (Theorem 1, and the non-singular conjecture of p. 66) and Leydold 1996. State explicitly that
   Theorem 4, once Lemma T is proved, disproves Leydold's 1993 conjecture for large even degree.
4. Send Theorem 3 (with Lemma 3.1/Prop 2) to blind reconstruction now.
5. Keep C3 conditional until `constructor_A_lemmaT.md` passes its own audit. That audit should check the polar-side collar,
   the tube/ball matching ($w$ versus $r$ and the arcs of Lemma D(b)), and the explicit constants in the four lower bounds.
