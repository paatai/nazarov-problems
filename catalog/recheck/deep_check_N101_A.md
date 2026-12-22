Curated by Paata Ivanisvili

# Deep check A (first independent check): N101, Reinhardt's conjecture

**Verdict: SOLVED (preprint), as far as one reader can decide it.** The text T. C. Hales, *Streamlining Three Recent Proofs of the Reinhardt Conjecture* (2611.01057v1), together with the results it quotes from Hales–Vajjha, is a complete human-readable proof of the conjecture with the equality case. I read all of it line by line, re-derived every computation, opened every quoted result, and repeated every finite computation with my own programs. I found no gap in the text itself. Three quoted inputs (geometric reduction, margin bound $2/15$, critical determinant of the reconstructed disc) are only sketched, or only stated, in the quoted sources; complete proofs of them are in Section 6.
The status policy asks for two independent readers; this is the first reading. **Until the second one is done the sheet stays UNCLEAR.**
Working time: 21 December 2026, 22:19 PT, to 22 December 2026, 00:27 PT. Sources and scripts only in `/tmp/n101`.

## 1. Choice of the text and citations
- **(d), chosen.** T. C. Hales, *Streamlining Three Recent Proofs of the Reinhardt Conjecture*, identifier 2611.01057v1, hexagonmath.org, 25 November 2026, 39 pages, Theorem 1. TeX source and PDF compared: same text. Unrefereed. It is short enough to be read completely, uses no formalization, and its finite computations are small.
- Quoted by (d): T. C. Hales, K. Vajjha, *Packings of Smoothed Polygons*, arXiv:2405.04331v1 (2024), called PSP below: Chapters 2–5 (geometric reduction, compact core), Sections 6.2–6.7 (maximum principle), Section 7.5 (octagon data), Theorem 8.1.4 (edge problem). Also K. Vajjha, arXiv:2208.04443 (thesis), Theorem 2.3.15; T. C. Hales, arXiv:1703.01352, Sections 2.2–2.3; L. Fejes Tóth, Acta Sci. Math. (Szeged) 12 A (1950), 62–67 (p. 63, consequence of Theorem 1: a packing by congruent centrally symmetric domains "cannot exceed the density of the closest lattice"). Refereed background for the geometric reduction: T. C. Hales, Vietnam J. Math. 39 (2011), 287–307, arXiv:1103.4518.
- (a) Machine-checked formal proof (T.-A. Vu-Le, 9 November 2026): not used, not sufficient under the policy.
- (b) F. Xue, arXiv:2611.21470v2 (22 November 2026, 430 pages) and (c) L. Schmutz, DOI 10.5281/zenodo.24268922 (v1.0, 16 November 2026; 33 pages plus about 6 GB of certificates): **not checked line by line.** From (c) only Sections 1–3 were read (Section 2 has its corrections of PSP). None of these three is needed for the verdict.

## 2. Match with the sheet
Theorem 1, verbatim: "Every centrally symmetric planar convex disk $K$ satisfies $\delta(K)\ge\delta_{\rm oct}:=\frac{8-4\sqrt2-\log2}{2\sqrt2-1}$, with equality exactly for the invertible affine images of $K_{\rm oct}$." Here $\delta(K)$ is the supremum of the densities of packings by congruent copies.
- Class: all centrally symmetric compact convex sets with interior points, no smoothness, as on the sheet.
- The proof works with the lattice density $\delta_L(K)=|K|/(4\Delta(K))$ of the sheet. Fejes Tóth's theorem $\delta=\delta_L$ is used only to pass to packings by congruent copies, so the sheet's question does not depend on it.
- Value, minimizer and uniqueness up to affine maps are the ones of the sheet. $K_{\rm oct}$ in the text (corner arcs $\operatorname{dist}_{r-1}\operatorname{dist}_{r+2}=\sqrt2/4$ in the octagon of inradius one) is Reinhardt's smoothed octagon; I checked numerically that the four-arc trajectory traces it (Section 7).
- Every part of the question is answered. Nothing stays open.

## 3. Table of the whole proof
Numbers as in the PDF. V = VALID, VF = VALID WITH FIXES (fix in Section 6). "CAS" = confirmed by my own exact computer algebra.

| statement | verdict | what was checked |
|---|---|---|
| §2.1 margins (2.1), control matrices, $P_{\mathbf u}$, contact labels | V | CAS: $p_i=-\sqrt3\operatorname{tr}(XZ_{e_i})$; $R^{-1}Z_{e_i}R=Z_{e_{i+1}}$; only the contacts $\pm\mathbf s^*_{-i}$ bend under control $i$; area of the circumscribed hexagon $4\det(\mathbf s_0^*,\mathbf s_1^*)=\sqrt{12}$ |
| Lemma 2.1 (dictionary) | V | CAS: $p_0p_1+p_1p_2+p_2p_0=4\det X$; distance to the circular side through $w=(z+a_*)/(a_*-z)$ |
| (2.3) control problem, offset | V | $X'=[P,X]$ is equivalent to $D^{-1}\dot D=-2P$ for $D=gX$; convexity says $\det(\mathbf s,D^{-1}\dot D\mathbf s)\ge0$, which is exactly $u_i\ge0$ |
| (2.4) area functional | V | Green's formula, $\sum_r\mathbf s_r^*\mathbf s_r^{*t}=3I$ |
| Lemma 2.2 (polar speed, one circuit, reconstruction) | VF | $\dot\theta=\operatorname{tr}(B^{-1}(-JX))/\operatorname{tr}B$, Cayley–Hamilton, Cauchy–Schwarz re-derived, 3000 random tests; advance in $(0,2\pi/3)$ and $\equiv\pi/3$; simple curve, turning number one. The critical determinant $\sqrt3/2$ is only quoted: F3 |
| §2.3 geometric reduction (PSP Ch. 2–4) | VF | PSP calls its proofs sketches; complete proof in F1 |
| (2.5) all margins $\ge2/15$ at a minimizer (PSP Thm 5.0.2) | VF | the thesis has only a non-explicit compact set, PSP ends with an unproved numerical statement; hand proof in F2 |
| §2.4 maximum principle, (2.6), (2.7), transversality | V | derived again on the five-dimensional manifold $SL_2\times\mathfrak h^*$ with the coupled end condition $X(t_f)=R^{-1}X(0)R$; linearization of $[P_{\mathbf u}(X),X]$ by CAS; $\mathcal H_{\mathbf u}$ is a convex combination of the vertex values |
| Lemma 4.1 (elliptic area bound) | V | comparison control $P_{\mathbf u}=-X/2$ (positive coefficients, CAS) gives $2d_1r'\le3r$, hence $(d_1+\frac32)\dot\theta\le\alpha(X)$ and $A\ge(d_1+\frac32)\pi/3$ |
| Lemma 4.2 (one-sided edges) | V | first and second order expansion of $\Lambda_R$; the vertex values are separated because the $P_{e_i}$ span $\mathfrak{sl}_2$; the case $\Lambda_R=0$, $[L,X]=0$ forces $L=0$, $k_0>0$, and then $X=J$ is the only exception |
| PSP Theorem 8.1.4 (edge problem) | V | source read; shorter proof with at most three switches in F4. (PSP Theorem 8.3.1 is false as printed, as (c) says; it is not used) |
| Proposition 4 (finitely many vertex arcs) | V | the exceptional point has $\Lambda_1=-\frac32J$, so $A\ge\pi>A_{\rm oct}$: this excludes the circle, singular arcs and chattering at once; splicing with fixed $x,y,\int dt/y$; compactness |
| §4.3 restart, reflection with time reversal | V | all equations, $\mathcal H$, $\sigma_k$ and the switch signs are preserved |
| Lemmas 5.1, 5.2 (arc evolution, factors, signed area sum) | V | CAS; 200 random walks with 1–10 arcs and all sign patterns, error $<10^{-49}$ |
| Lemma 5.3 (tangent transport, closure (5.5)) | V | re-derived; 50 random walks to $10^{-49}$. One broken sentence in the proof ("so / Choose integer representatives") |
| Lemma 5.4 (switch form, (5.7), (5.8)) | V | re-derived with all label and sign conventions; 60 random walks to $10^{-49}$ |
| **Lemma 5.5** (multiplier rule (5.10)) | V | adjoint identity (5.11) and boundary terms re-derived; tested by differentiating $g(t_f)$ on 25 closed walks with mixed signs and random momentum, error $10^{-32}$ |
| **Lemma 5.6** (secant relation (5.19) and (a)–(c)) | V | inserted visit of zero length, derivative of its duration $\epsilon s/(2(p[k]+s))$; both entry signs; (5.15), (5.16) CAS; confirmed on integrated extremals |
| Lemma 5.7 (stationarity (5.20)–(5.22)) | V | re-derived from (5.10); CAS |
| Lemma 5.8 and **Proposition 5** (no abnormal lift) | V | monotone ratio $\lvert z_k\rvert:\lvert x_k\rvert$ in null coordinates; there is always a visit that is not a turn; $S=0$ excluded; case $\det S=0$ by perturbation |
| Lemma 6.1 (reverse window) | V | (6.1), $\Omega\le0$, reduction to $(q-1)\eta_{\log}((qp'-p)^2+2qp^2)>0$: by hand and CAS; $7\cdot10^5$ random samples |
| Lemma 6.2 (three arcs) | V | factorization CAS; equality case by strict quasiconvexity |
| Lemma 6.3, Proposition 3.1 (reverse runs have length two) | V | runs of length $1$, $\ge3$ and the all-reverse walk, also across the period cut |
| Lemmas 6.4, 6.5, 6.6 ($\sigma_k\ge\frac3{32}$, $S>0$, data at a reverse centre) | V | if $\det S\le0$ then $\lvert16\sigma_{k-1,k}\rvert\ge\frac32$, against $>-1$ (forward) and $<1$ (reverse); so all signs are those of Lemma 5.8 |
| Lemma 7 ($\det S<\frac{9193}{50000}$) | V | interval arithmetic: cap $=0.1838088\ldots$ |
| Lemma 7.1 (winding identity (7.3)) | V | time shifts $\Delta t_k-\epsilon_kt_f$; tested with random positive forms on regular and mixed closed walks, error $10^{-49}$ |
| Lemma 7.2 (forward switch comparison (7.4)) | V | CAS: (7.4) equals the two stationarity equations up to the factor $(1+m)^2/(z+m)$ |
| Lemma 7.3 (forward minimum $>2/\sqrt3$), Corollary 7.3 | V | case $m\ge1$: identity CAS; case $m<1$: all monotonicity and convexity steps, rational sign with own coordinates (2772 positive coefficients) |
| Proposition 8.1 (order of the turns) | V | $f_e(p)>f_x(z)$ pointwise along the two parametrizations |
| Lemma 8.1 (loss (8.3)) | V | (8.1), (8.2), the three ceilings, $r>r_*$ in both cases; V6 repeated |
| **Proposition 8.2** (exactly two turns) | V | derivatives of $r_2$ (CAS), signs along the whole comparison path, (8.6); V7 repeated |
| Lemma 8.3 ($\gamma_k<\frac3{20}$ at reverse centres) | V | monotonicity of the Gram expression, $0<c_0\le\ldots$, $b_{\rm ctr}'\ge0$ (CAS), $b_{\rm ctr}(\frac3{20})=\frac{851}{4624}>\frac{9193}{50000}$ |
| **Proposition 3.2** (no mixed periods) | V | transport to visit 3, derivatives of $r_3$ (CAS), all four bounds in (8.9), the two necessary inequalities of V8; V8 repeated |
| **Lemma 9.1** (adjacent angles $<4\pi/7$) | V | all $\varphi_j$ acute; (9.3)–(9.7) CAS, also for the mirrored visit; box (9.9); V11 repeated |
| Proposition 9 ($N=4$) | V | $\sum\varphi_k=(N-1)\pi/3$, $N\equiv1$ mod $3$, $N\ne1$ |
| Lemma 10.1 (four-arc closure) | V | CAS; the state path is unique because a $2\times2$ minor equals $2(\bar q_0-1)(\bar q_0+\bar q_1-1)/(\bar q_0\bar q_1)\ne0$ |
| Lemma 10.2 (minimum area) | V | (10.5), (10.8) and the octagon value by CAS; $w_c'\ge(c-2)/(2x)$ |
| Propositions 10, 3.3 and **Theorem 1** | V | logical assembly, equality case, relabelling by $R^r$ |
| Remarks 8.3, 9; Lemma 11.1 | V, not used | numbers confirmed ($N=7$: $A=3.138655$, $\det S=0.186108$) |

## 4. The finite computations, repeated independently
| claim | my computation | result |
|---|---|---|
| V6 (loss) | own polynomial, exact tensor Bernstein form, 2700 coefficients | minimum $\frac{23}{768}$, as stated |
| V7 (forward visit) | own rational functions; twelve inequalities, exact Bernstein forms | all hold; one needs three boxes |
| V8 (second reverse centre) | own formulas with the factor $\xi$ removed; mean value forms, directed rounding, nonnegative multipliers for the constraints; formulas and derivatives compared with a direct evaluation from the definitions | everything excluded: 996 156 cells, 498 134 leaves. The authors' program works differently (integer endpoints); I replayed it: 87 404 leaves, as stated. The two inequalities are missed by only about $10^{-3}$ |
| V9 (forward minimum) | own coordinates, exact | all coefficients positive |
| V11 (adjacent angles) | weights retyped from the table, exact, 576 coefficients | maximum $-\frac{12977579752000390297}{84375000000000000000}$, as stated |
| V1, V2, V4, V10, V12 | CAS, see Section 3 | hold |
| V3, V5 | not needed for the proof (a second derivation of Lemma 6.1; examples) | V5 numbers confirmed, V3 not repeated |

Negative controls: my V8 program fails, as it must, when the scale bound $\frac3{20}$ is weakened to $0.17$, when the lower midpoint bound is dropped, or when the loss $\eta$ is dropped.

## 5. The proof in my own words
1. *Geometry.* A minimizer $K$, normalized to $\Delta(K)=\sqrt3/2$, is traced by the six points $g(t)\mathbf s_r^*$, $g\in SL_2(\mathbb R)$, $\dot g=gX$. The state $X$ is a point of an ideal triangle in the hyperbolic plane; $p_i=2\sinh(\text{distance to side }i)$. Area $=\frac{\sqrt3}2\int(p_0+p_1+p_2)dt$. The control says which of the three pairs of contacts bends.
2. *Finitely many arcs.* Along an extremal the control lies in an edge of the control triangle on each side of every time, except at $X=J$ with vanishing costates; there the area is at least $\pi$. On an edge the minimizer has finitely many vertex arcs. So $K$ is a closed walk $i_0\to i_1\to\cdots$ with steps $\pm1$ mod $3$ and active margins $p[k]$.
3. *One quadratic form.* The conserved momentum is a quadratic form $S$. Its values $\sigma_k$ on the straight edges satisfy: $8\sigma_k\ge f(p[k],p[k+1])$ at forward steps, $\le$ at reverse steps, $f(a,b)=1-\frac{ab}{(a+b)^2}$; at a turn $8\sigma_k$ is the mean of $f(p[k],\cdot)$ between the two neighbouring margins; and one linear stationarity equation holds at each other visit.
4. *Signs.* These relations exclude abnormal lifts, force reverse steps to come in pairs with a small margin in the middle, and give $S>0$.
5. *Two global bounds.* Area at most $A_{\rm oct}$ gives $\det S<0.18386$. The turning of the tangent fixes the sum of the angles between consecutive edges in the metric $S$; for a forward walk it is $(N-1)\pi/3$.
6. *Mixed walks.* At a least margin (a reverse centre) the preceding turn costs a definite amount $\eta$. On the side of the smaller neighbour this forces a second reverse centre after exactly two turns, and stationarity there contradicts the bound on $\det S$ (V8; here the margins $\ge2/15$ enter).
7. *Forward walks.* All margins exceed $2/\sqrt3$; with the bound on $\det S$ two consecutive angles add up to less than $4\pi/7$. So $N<7$, hence $N=4$.
8. *Four arcs.* Closure leaves one parameter, $q_0^{-2}+q_1^{-2}=1$, and the area is strictly minimal at $q_0=q_1=\sqrt2$, the smoothed octagon.

## 6. Fixes and additions (complete proofs)
**F1. Geometric reduction.** Let $K$ minimize $\delta_L$ (it exists: affine invariance, Blaschke selection, continuity of area and $\Delta$). $K$ is not a parallelogram, since a parallelogram has density 1. Let $D=\Delta(K)$, $[u,v]=\det(u,v)$; hexagons are centrally symmetric.
- (G1) A hexagon or parallelogram $H\supset K$ has $|H|\ge4D$: $H$ tiles by a lattice $2\Lambda_H$, $|H|=4\det\Lambda_H$, and $\Lambda_H$ is $K$-admissible. If $H$ is a parallelogram then $|H|>4D$, because $K\ne H$ and two opposite corners can be cut off.
- (G2) Let $\Lambda$ be critical, $\pm s_0,\pm s_1,\pm s_2\in\Lambda\cap\partial K$, $s_1=s_0+s_2$, $[s_0,s_1]=D$ (Minkowski). In coordinates $s_0=(1,0)$, $s_2=(0,1)$ any support lines at $s_0,s_1,s_2$ are $x-\alpha y=1$, $\beta x+(1-\beta)y=1$, $y-\gamma x=1$ with $\alpha,\beta,\gamma\in[0,1]$. They and their reflections bound $H\supset K$ with $\frac{|H|}D=4-\frac{(\alpha Q-\gamma P)^2}{PQ(1-\alpha\gamma)}$, $P=1-\beta+\alpha\beta$, $Q=\beta+\gamma-\beta\gamma$ (checked exactly). By (G1), $\alpha Q=\gamma P$, that is $\alpha\beta(1-\gamma)=\gamma(1-\alpha)(1-\beta)$. If one parameter is $0$ or $1$, this equation makes $H$ a parallelogram of area $4D$, against (G1). So $0<\alpha,\beta,\gamma<1$ and each of them is determined by the other two: the support line at each $s_j$ is unique, $s_j$ is the midpoint of its side, and the tangent points strictly into the cone between $s_{j+1}-s_j$ and $s_{j+1}$. (No degenerate hexagons; all $p_i>0$.)
- (G3) $\Lambda$ has no other point on $\partial K$: a further point $as_0+bs_1$, $a,b\ge1$, would put $s_0$ or $s_1$ into the interior, or ($a=b=1$) make $K$ a parallelogram. Two critical lattices through $s_0$ would give one tangent line at $s_1$ and $s_2$, against (G2). *Interlacing:* the open arc $A_j$ of $\partial K$ from $s_j$ to $s_{j+1}$ lies in the interior of the triangle $T_j=(s_j,s_{j+1},s_j+s_{j+1})$ by (G2). On $T_j\times T_j$ the bilinear form is $\le D$, with $<D$ at interior points. So two neighbours $s_i',s_{i+1}'$ of another critical hexagon never lie in the same arc; hence $s'_0\in A_0$ implies $s_j'\in A_j$ for all $j$.
- (G4) *Every boundary point is on a critical lattice.* Let $C$ be the closed set of such points. An extreme point $u$ is in $C$: cut off small caps at $\pm u$; by minimality $\Delta$ drops, so critical lattices of the cut discs have points in the caps, and a limit is a critical lattice of $K$ through $u$. A component of $\partial K\setminus C$ is therefore an open segment with ends $v,w\in C$ and common tangent. The critical hexagons through $s_0=v$ and $s_0'=w$ are different and interlace, and no point of $C$ lies between $s_j$ and $s_j'$ (otherwise its hexagon would have a vertex between $v$ and $w$). So both hexagons have the same six side lines; the vertices are the midpoints, so $v=w$, a contradiction.
- (G5) So $s_0\mapsto s_1$ is a homeomorphism of $\partial K$, and $\partial K$ is $C^1$. If the sides through $\pm s_0$ are replaced by support lines of nearby direction, (G1) shows that near $s_0$ the disc contains the convex side of the hyperbola that touches at $s_0$ and has the neighbouring sides as asymptotes. The second symmetric differences are then bounded, so $\partial K$ is $C^{1,1}$. By the implicit function theorem for $[s_0(t),s_2(t)]=D$ the frame is $C^{1,1}$ and $X$ is Lipschitz. $\det X>0$ by (G2); in the time with $\det X=1$ one gets (2.3).

**F2. All margins of a minimizer exceed $2/15$.** Put $\rho=p/2$, so $\rho_0\rho_1+\rho_1\rho_2+\rho_2\rho_0=1$. PSP, Chapter 5 (argument checked, triangle areas confirmed) gives $\delta\ge\frac34+\frac14F$ with $F=(\rho_0\rho_2-2\rho_1\sqrt{\rho_0\rho_2})_++(\rho_0\rho_1-2\rho_2\sqrt{\rho_0\rho_1})_++(\rho_1\rho_2-2\rho_0\sqrt{\rho_1\rho_2})_+$ at every time; $\delta_{\rm oct}$ needs $F\le0.6097$. Let $\rho_1=\varepsilon\le\frac1{15}$ (other sides by symmetry), $\rho_0\ge\rho_2$, $s=\sqrt{\rho_0\rho_2}$, so $\rho_0+\rho_2=(1-s^2)/\varepsilon$. If $s\ge0.87$, the first term is $\ge s^2-\frac{2s}{15}\ge0.640$. If $s\le0.87$, the first two terms give $F\ge1-\varepsilon(2s+\rho_2)-2\rho_2\sqrt{1-s^2}$; here $\rho_2$ and $\rho_2\sqrt{1-s^2}$ are largest for $\varepsilon=\frac1{15}$, $s=0.87$ ($\rho_2\le0.221$), so $F\ge0.651$. Both exceed $0.6097$.

**F3. Reconstructed discs have critical determinant $\sqrt3/2$.** For $u\in\partial K$ all $v\in\partial K$ with $v-u\in\partial K$ and $[u,v]>0$ have the same $[u,v]$, because the length of the chords parallel to $u$ is concave in the distance from $0$ and equals $2|u|$ at $0$. For $u=g\mathbf s_0^*$ one such $v$ is $g\mathbf s_1^*$, so every critical lattice has determinant $[u,v]=\sqrt3/2$.

**F4. Edge problem.** On an edge ($u_0=0$) $\dot x=y$, and $\phi=\log y$ as a function of $x$ has $\phi'=-v/(a_*-xv)$, $v\in[-1,1]$. State and frame at the end are fixed by $x,y$ and $\int y^{-2}dx$; the cost is $\frac32\int x^2y^{-2}dx$ plus a constant. The costate of $\phi$ satisfies $\zeta'=2(\lambda-kx^2)y^{-2}$ with $(k,\lambda,\zeta)\ne0$, so $\zeta$ has at most three zeros and $v=\pm1$ between them.

**F5. Maximum principle.** PSP states it on $SL_2\times\mathfrak{sl}_2$, where it is empty (multiplier $\Lambda_2=X$). The text uses the correct five-dimensional state space and the coupled boundary condition. PSP Problem 3.6.2 prints $X(t_f)=RX_0R^{-1}$; correct is $R^{-1}X_0R$, as in the text.

Classical results used without a new proof: Minkowski's and Mahler's facts on critical lattices, Blaschke selection, Pontryagin's maximum principle, Hopf's turning number theorem.

## 7. Attempts to refute
- *Closed walks.* Area minimized over closed walks for every sign pattern with at most 7 visits: never below $A_{\rm oct}$. The minimizers found degenerate to the octagon; the only exception is the walk of five equal reverse visits ($A_{\rm oct}+0.0248$). For seven patterns no closed walk was found.
- *True extremals.* About $6\cdot10^6$ visits of the normal Pontryagin system, integrated numerically, against the window lemmas of Sections 6–8: no violation. The relations across two reverse centres hold on an integrated extremal with error $2\cdot10^{-11}$.
- *Section 8 with exact relations instead of the estimates of the text.* Windows $x,e,a,b,c,\dots$ are parametrized by five margins.
  - Lemma 8.1: in $2\cdot10^6$ windows $x/a-1\ge2.5\,r_*$ and the loss is $\ge1.9\,\eta$.
  - Proposition 8.2: $3.3\cdot10^6$ windows, none in which $c$ has two forward switches. Without the arc bound (5.18) at $c$, which the text uses in (8.6), such windows would exist.
  - Two reverse centres $a$, $d$: if the visit $x$ is ignored, windows with $\det S=0.18392$ were found (cap $0.18381$), so Lemma 8.1 is really needed. With the exact relations at $x$ no window is left in $2\cdot10^7$ samples.
- *Smoothed $(6k+2)$-gons.* They are normal extremals ($14$-gon: $A-A_{\rm oct}=0.0126$). The text excludes them only by area, as it must; for the $\det S$ of the $14$-gon the adjacent-angle bound fails.
- *Circle, singular arcs, chattering.* Excluded by $A\ge\pi$ (Lemma 4.1), also when the exceptional point is met only once. Walls (two maximizing vertices on an interval) are covered by the edge minimality, not by the maximum principle.
- *Degenerate hexagons, boundary of the state space.* Impossible for a minimizer (G2) and quantitatively excluded (F2).
- *Mixed walks close to the octagon.* Their areas tend to $A_{\rm oct}$ from above (Remark 8.3), so area alone cannot exclude them; the text uses stationarity, correctly.
- *Direct test without control theory.* $\delta_L$ minimized over centrally symmetric polygons with up to 96 sides (176 runs): smallest value $0.90264>0.902414$.

## 8. Provenance and reception
- Provenance statement of (d): text primarily generated by automated tools, prompted by the named author; "Some parts of this contribution, but not all, have been checked and understood by a human." In neutral words: automated assistance disclosed by the author. T. C. Hales is an established author on this problem. (b) and (c) disclose automated assistance too.
- Searches on 21 December 2026, 23:36–23:42 PT (server of (d), arXiv, Zenodo, the public code repositories of (a) and (c), web): no objection, withdrawal, correction or later version of (d); (b) is still at v2, (c) at v1.0. No refereed version of any of them. An unrefereed note (DOI 10.5281/zenodo.24644597, November 2026) repeats V6 and V11 with the same extreme values.
- The earlier entries of this project (E.md, sweep2_D.md) list the same four texts and did not check proofs. No disagreement.

## 9. Proposed text for the sheet
*Now (one reader):* keep UNCLEAR and add: "The proof in \cite{Hal26} was read line by line by one checker of this project on 21 December 2026; no gap; second reading pending."

*After a positive second reading (at most 10 lines):*
> **Literature status:** SOLVED (preprint). T. C. Hales \cite{Hal26}, Theorem 1 (25 November 2026, version 1): every centrally symmetric convex disc $K$ satisfies $\delta_L(K)\ge(8-4\sqrt2-\ln2)/(2\sqrt2-1)$, with equality exactly for the invertible affine images of the smoothed octagon.
> The proof reduces the problem to optimal control \cite{Hal11,HV24}; a minimizer is a closed chain of finitely many hyperbolic arcs, chains with switches in both directions and chains with seven or more arcs are excluded, and among four-arc chains the octagon is the unique minimum.
> Unrefereed; automated assistance disclosed by the author; proof checked independently twice by this project, finite computations repeated with own programs.
> Parallel claims of November 2026, not checked here: a machine-checked formal proof; F. Xue \cite{Xue26}; L. Schmutz \cite{Sch26}.

Bibliography: `[Hal26]` T. C. Hales, *Streamlining three recent proofs of the Reinhardt conjecture*, preprint, 25 November 2026, hexagonmath.org, identifier 2611.01057v1. `[HV24]`, `[Hal11]`, `[Xue26]`, `[Sch26]` as on the sheet.
