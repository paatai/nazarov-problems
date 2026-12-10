# Hostile audit of constructor A (busemann-petty-5-8; N112, N113)

Curated by Paata Ivanisvili

Version audited: `constructor_A.md` as of 2026-12-10 00:00 UTC (457 lines) and `code_A/` as of the same time. The blind
reconstruction was not read. Scratch: `code_hostile_A/` (own checks: `kink_formula_check.py`, `jet_recursion_check.py`,
`deficit_ratio_check.py`, each with a `.txt`; reruns of all constructor scripts in `code_hostile_A/rerun_A/`, `.out`/`.txt` only).
Audit finished 2026-12-10 ~00:45 UTC.

**Overall verdict: VALID WITH FIXES.** Every [proved] claim survives. No fatal error and no serious mathematical error was found.
The serious findings are novelty and attribution errors in headline claims:
1. "No polytope solves (BP5)" is known for $n=3$ as well (Campi 1999). The constructor attributes only $n\ge4$, to Zhang 1999.
2. "No double cones" is a published theorem (Martini–Mustafaev 2012, Thm 8). "No cylinders" has a two-line Brunn proof.
3. The $n=4$ strict-convexity theorem for bodies of revolution (Thm 3.5(b)) holds for every $n\ge4$ by combining the
   constructor's Theorem 1.2 with Alfonseca–Kim 2015, Thm 1. Its qualitative "equator is not a ridge" step is known in substance.

The minor findings are local proof gaps with one-line fixes, an overclaiming title, a scope slip in "Conjecture S implies MSY", and
one wrong numerical constant ($c_3\approx0.62$ should be $0.67$).

## 1. Verdict table

| item | verdict | one-line reason |
|---|---|---|
| Lemma 1.1(a) one-sided derivatives of $A$ along great circles | VALID | $A(\theta_t)=\frac1{n-1}\int_{S\cap u^\perp}\rho(R_t\xi)^{n-1}$; one-sided derivative of the gauge exists pointwise; quotients bounded by the Lipschitz constant since $|R_t\xi-\xi|\le t$; dominated convergence applies |
| Lemma 1.1(b) formula with $\bar m_u,\omega_u$ | VALID | sign identity $-\|\cdot\|'(\xi;-au)=a\bar m_u-\frac12|a|\omega_u$ checked by hand; matches finite differences to $\sim10^{-5}$ rel. on the cube and 4 random symmetric polytopes (`kink_formula_check.txt`) |
| Theorem 1.2 identity $F'_u=\frac h{2A}Z_u-\frac hA b_u$ | VALID | one-sided product rule on $h(\theta_t)A(\theta_t)\equiv C$ plus Schneider Thm 1.7.2; both sides are sublinear on $u^\perp$, so it is an identity of support functions; consistent under $u\mapsto-u$ |
| Theorem 1.2: $Z_u$ strictly convex | VALID | needs only absolute continuity of $\rho^n\omega_u\,d\sigma$ (great $(n-3)$-spheres are null); then $h_{Z_u}$ is differentiable on $u^\perp\setminus0$ and Schneider Cor. 1.7.3 applies; boundedness of the density is not needed |
| Theorem 1.2 (i)–(iii) | VALID WITH FIXES | (ii) as proved covers exposed faces only; add one line for non-exposed faces (M1) |
| Remark 1.3 (cube) | VALID | $h_{Z_u}(e_3)=4$ by hand; numerics give Lemma slope $-2.000046$, finite differences $-2.000000$ on both sides |
| Cor. 1.4 | VALID | follows from Thm 1.2 (novelty mislabelled: S1, S2) |
| Cor. 1.5 | VALID | the first sentence also has a direct one-line proof (Mo2) |
| Cor. 1.6 | VALID WITH FIXES | conclusion and $r_F=\frac4\pi Z\tan\nu_0$ correct (slope of $A$ at $e_3$ is $-4R^2\tan\nu_0$, recomputed); the face-classification sentence is garbled (M3) |
| Cited Theorem C (Caffarelli) | VALID as a citation | chart $u(x)=h(x,-1)$ gives $\det D^2u=f(\xi(x))(1+|x|^2)^{-(n+1)/2}$, bounded between positive constants on bounded sets; localization in a chart centred inside the (pointed) normal cone gives smoothness, then $C^{1,\alpha}$ and strict convexity; $C^{2,\alpha}$ for $C^\alpha$ data and Schauder bootstrap |
| Prop. 2.1 ((BP8) ⇒ $C^\infty_+$) | VALID (given C) | density $CA^{n+1}$ is continuous and between positive constants; Killing-field argument for the Funk transform is correct |
| Prop. 2.2 | VALID | algebra |
| Cor. 2.3 | VALID | Petty 1985 (constant centro-affine curvature for $C^2_+$ ⇒ centred ellipsoid) is exactly the needed statement; Prop. 2.1 supplies $C^2_+$ |
| Cor. 2.4 | VALID | MSY Thm 1.1 as quoted (star bodies, $n\ge3$, $I^2K=cK$ iff centred ellipsoid) is the published statement; $I(\lambda L)=\lambda^{n-1}IL$ |
| Remark 2.5 | VALID WITH FIXES | add Campi for $n=3$ (S1) |
| Prop. 2.6 [numerical; heuristic] | VALID as labelled | reproduced exactly; must cite Kim–Yaskin–Zvavitch 2011 (Mo1) |
| Prop. 2.7 [formal second-order expansion] | VALID WITH FIXES | algebra rechecked ($\Psi-1=\varepsilon^2[n^2\mathrm{Var}f-\frac n2\langle|\nabla f|^2\rangle]$; degree-2 term vanishes; $\mu_2=1$, $\mu_4=-3/(n+1)$, $\mu_6=15/((n+1)(n+3))$); the title "local monotonicity" overclaims (M4) |
| Conjecture S | correctly labelled | "implies (BP5)": VALID; "implies MSY": only MSY restricted to origin-symmetric convex bodies (M5) |
| Lemma 3.1, (3.1) | VALID | parametrisation and $c_n=2|S^{n-3}|/(n-1)$ rechecked ($c_3=2$, $c_4=4\pi/3$) |
| Lemma 3.2 | VALID | tangent $(\cos\alpha,-\sin\alpha)$ at $Y(\alpha)$, mirrored in the $r$-axis, is the radial direction at elevation $\alpha$; $\mathcal A_n[g](\sin\alpha)$ uses elevations $\le\alpha$ |
| Lemma 3.3 | VALID | $I_j'=2s(j-1)I_{j-1}$, $I_1'=g$; the equivalence uses that $D_k$ kills only terms that the $O(s^{2k-1})$ vanishing excludes; for $n=4$, $H\in C^1(0,1)$ automatically |
| Prop. 3.4 | VALID | evaluate (3.1) at $s=0,1$ |
| Thm 3.5(a) | VALID | $\Phi(\nu)=\frac{Z^2}{2R}\nu^2(1+o(1))$ rederived (novelty: S3) |
| Thm 3.5(b) | VALID | countable facets + Thm 1.2 + (a) (holds for all $n\ge4$: S3) |
| Thm 3.5(c) | VALID WITH FIXES | the proof assumes finite curvature radius at the pole; one-line fix (M2) |
| Thm 3.6 (jets; analytic case) | VALID WITH FIXES | recursion, pivots and ellipse jets verified in exact rational arithmetic to order 22 (`jet_recursion_check.txt`); the parenthetical "positive curvature automatic" needs the M2 fix |
| Remark 3.7 | no claim to verify | descriptive; the crossing angle $\alpha_*$ exists and is unique by monotonicity |
| Prop. 3.8 | VALID | $u-\frac s2u'=k\Rightarrow u=k+\lambda s^2$ |
| Linearised $n=4$ ODE (§3/§5) | VALID | $b_k=-3a_k/(2k+1)$, the $a_{k+1}$ formula and the $U_m$ identity rechecked; $\gamma_n=1-\mu_6=1-\frac{15}{(n+1)(n+3)}$ ($\gamma_3=0.375$, $\gamma_4=4/7$) |
| §4 numerics | VALID WITH FIXES | all 6 scripts rerun; outputs identical; one wrong constant in the §4.3 conclusion (M6) |

## 2. Findings by severity

### Fatal

None.

### Serious (novelty and attribution of headline claims)

**S1. "No polytope satisfies (BP5)" is KNOWN for every $n\ge3$, not only $n\ge4$.**
- Source: S. Campi, *Convex intersection bodies in three and four dimensions*, Mathematika 46 (1999) 15–27. Abstract: "no
  origin-symmetric convex polyhedron in $\mathbb R^3$ is the intersection body of a star body". It appears in the same issue as the
  Zhang paper the constructor cites (pp. 29–34).
- Why it applies: (BP5) gives $K^\circ=I(C^{-1/(n-1)}K)$, and $K$ is a polytope iff $K^\circ$ is.
- Exact fix, part 1: in Summary item 1 replace "except that no polytope solves (BP5) for $n\ge4$, which already follows from Zhang
  1999" by "except: no polytope solves (BP5), KNOWN IN SUBSTANCE for all $n\ge3$ (Campi 1999 for $n=3$, Zhang 1999 for $n\ge4$,
  applied to $K^\circ=I(C^{-1/(n-1)}K)$)".
- Exact fix, part 2: in §1 *Novelty*, Remark 2.5 and the §7 table rows (lines 425–426), replace "$n\ge4$ … Zhang" by
  "$n\ge3$ … Campi ($n=3$), Zhang ($n\ge4$)". Delete "$n=3$" from the NEW row.
- Exact fix, part 3: add to §8 "[Ca99] S. Campi, *Convex intersection bodies in three and four dimensions*, Mathematika 46 (1999)
  15–27".
- The proof through Theorem 1.2 is still a valid and independent proof.

**S2. "No double cones" is KNOWN, and "no cylinders" is KNOWN IN SUBSTANCE.**
- Double cones: H. Martini, Z. Mustafaev, *On unit balls and isoperimetrices in normed spaces*, Colloq. Math. 127 (2012) 133–142,
  Theorem 8 (full text checked): "If $B$ is a centered convex body of the type of a double cone in $\mathbb R^d$ with $d\ge3$, then
  $B$ and $\hat I^{Bus}_B$ … cannot be homothetic." Since $I^{Bus}_B=\kappa_{d-1}(IB)^\circ$, this is exactly "double cones do not
  satisfy (BP5)". Their double cones $\mathrm{conv}(B_0\cup\{\pm p\})$ contain the constructor's class.
- Cylinders: their ineq. (3), $\mathrm{vol}K\le 2h_K(u)A_K(u)$ (Brunn), has equality iff $K$ is a cylinder in direction $u$. The
  two-line argument:
  - If $K=B\times[-1,1]$ satisfies (BP5), then $u=e_n$ gives $2C=\mathrm{vol}K$.
  - Pick $u$ with $F(K,u)$ a point (a.e. $u$). Then $A_K(u,t)\to0$ as $t\to h_K(u)$, so the inequality is strict and
    $\mathrm{vol}K<2C$.
  - More generally, no (BP5) body is a (possibly oblique) cylinder in any direction. Martini–Mustafaev state the cylinder case only
    for the Holmes–Thompson isoperimetrix (their Thm 3).
- Exact fix: in Summary item 1, §1 *Novelty* and the §7 table, mark "no double cones" KNOWN (Martini–Mustafaev 2012, Thm 8) and
  "no cylinders" KNOWN IN SUBSTANCE (two-line Brunn argument, as in Martini–Mustafaev's Thm 3). Add both to §8. Keep "NEW AS FAR AS
  WE CAN TELL" only for Theorem 1.2 itself, for "no faces of dimension $1..n-2$", for non-strictly-convex facets, for meridians with
  non-horizontal segments, and for $F+rB^n$-type bodies.

**S3. Theorem 3.5(b) (strict convexity) holds for all $n\ge4$, and its key step (a) "the equator is not a ridge" is KNOWN IN
SUBSTANCE.**
- Source: M. A. Alfonseca, J. Kim, *On the local convexity of intersection bodies of revolution*, Canad. J. Math. 67 (2015) 3–27
  (arXiv:1304.3359), Theorem 1. For every origin-symmetric convex body of revolution $L\subset\mathbb R^n$, $n\ge4$, the modulus of
  convexity of $IL$ at the equator is $\delta^e_{IL}(\varepsilon)=c_L\varepsilon^2+O(\varepsilon^3)$ with $c_L>0$.
- Why it applies:
  - Under (BP5), $K^\circ=C^{-1}IK$, and $\delta^e$ is dilation invariant.
  - An equatorial ridge of half-angle $\nu_0>0$ gives $h_K=R\cos\nu$ for $|\nu|\le\nu_0$. Then $\partial K^\circ$ contains the band
    $\{|x'|=1/R,\ |x_n|\le\tan\nu_0/R\}$, so $\delta^e_{K^\circ}\equiv0$ near $0$, a contradiction.
  - The constructor's proof of 3.5(b) then gives strict convexity verbatim in every $\mathbb R^n$, $n\ge4$: countably many facets,
    so only polar facets; a polar facet needs an equatorial ridge by Thm 1.2(iii) and symmetry; other faces are excluded by
    Thm 1.2(ii).
- Exact fix, part 1: restate Thm 3.5(b) as "Let $K\subset\mathbb R^n$, $n\ge4$, be a body of revolution satisfying (BP5). Then $K$
  is strictly convex. [proved, given Alfonseca–Kim 2015, Thm 1; for $n=4$ also by (a)]".
- Exact fix, part 2: in §7 mark the qualitative part of (a) KNOWN IN SUBSTANCE (Alfonseca–Kim + (BP5)). Keep the exact values
  $Z^2/R$ and $R^2/Z$ for $n=4$ as NEW AS FAR AS WE CAN TELL.
- Exact fix, part 3: in Summary item 3 replace "In $\mathbb R^4$ [proved]: (BP5) bodies of revolution are strictly convex" by "In
  $\mathbb R^n$, $n\ge4$: … strictly convex (Thm 1.2 + Alfonseca–Kim 2015)".
- Exact fix, part 4: in §6 (lines 406–407) replace "For $\mathbb R^4$ bodies of revolution this pair is excluded (Theorem 3.5)" by
  "For bodies of revolution in $\mathbb R^n$, $n\ge4$, this pair is excluded (Thm 1.2 + Alfonseca–Kim 2015, Thm 1)".
- The $n=3$ case stays open, as the constructor says. Alfonseca–Kim have no $n=3$ convex statement, and the cylinder shows why: in
  $\mathbb R^3$, $I(\text{cylinder})$ has a cylindrical equatorial band (the constructor's own `test_rev.py` closed form
  $1/\cos\alpha$). Cor. 1.6 is therefore the right $n=3$ statement.

### Moderate

**Mo1. Prop. 2.6 omits the prior question and partial answer.**
- Kim–Yaskin–Zvavitch, *The geometry of p-convex intersection bodies*, Adv. Math. 226 (2011) 5320–5337 (arXiv:1006.1546), ask
  explicitly "Does $IK$ have to be closer to the ball than $K$?".
- Their Thm 5 answers no for $p$-convex bodies, $p<1$, in large dimension ($d_{BM}(IK,B)>c^n d_{BM}(K,B)$). They note that
  $d_{BM}(IK,B)$ is bounded for convex $K$.
- Fish–Nazarov–Ryabogin–Zvavitch 2011 (arXiv:1003.4056) never claim a one-step Banach–Mazur contraction (they work in $L^2$/$C^2$
  after smoothing).
- Exact fix: add to Prop. 2.6 "The question is from [KYZ11], where it is answered negatively for $p$-convex bodies ($p<1$, $n$
  large); Prop. 2.6 gives the convex, near-ball case in $\mathbb R^3$ and $\mathbb R^4$ [numerical]". Change the §7 row to "NEW AS
  FAR AS WE CAN TELL for convex bodies near the ball [numerical]; question and $p$-convex answer KNOWN (KYZ11)".

**Mo2. The first sentence of Cor. 1.5 ($C^1$ ⇒ strictly convex) does not need Theorem 1.2.**
- Direct proof: $\partial K\in C^1\Rightarrow\rho\in C^1\Rightarrow A_K\in C^1$ (Killing fields commute with the Funk transform, as
  in the proof of Prop. 2.1) $\Rightarrow h_K=C/A_K\in C^1\Rightarrow$ every face is a point (Schneider Cor. 1.7.3).
- Exact fix: give this proof and label it "elementary".

**Mo3. Cor. 2.4 is KNOWN IN SUBSTANCE.**
- MSY derive their Cor. 1.2 ($IL=cL$ ⇒ ball) by exactly the same step, $I(cL)=c^{n-1}IL$ followed by Thm 1.1. Gardner's 2026 update
  (v3.0, Problem 8.7) reproduces it.
- Exact fix: in §7 change "immediate from MSY; not found stated" to "KNOWN IN SUBSTANCE (same step as MSY Cor. 1.2)".

### Minor

**M1 (Thm 1.2(ii), non-exposed faces).** Add after (ii): "Every face $G$ of $K$ is a face of the exposed face $F(K,u)$ for $u$ in
the relative interior of the normal cone of $G$. By (i)–(iii), $F(K,u)$ is a point or a strictly convex $(n-1)$-dimensional body,
whose only faces are points and itself; hence $\dim G\notin\{1,\dots,n-2\}$."

**M2 (Thm 3.5(c) and Thm 3.6, curvature at the pole).**
- Problem: (c) uses $H(s)=Z+\frac{r_p-Z}2s^2+o(s^2)$, which presupposes $r_p<\infty$. A $C^2$ meridian may a priori have zero
  curvature at the pole.
- Exact fix: insert at the start of the proof of (c): "$C^2$ at the equator gives $g(z)=R^3+O(z^2)$, so $G(s)=R^3s+O(s^3)$ and
  $H(s)=C's/G(s)=Z+O(s^2)$. A flat point at the pole would force $(H(s)-Z)/s^2\to\infty$, since $h$ near $\alpha=0$ is a Legendre
  transform of an $o(r^2)$ function. Hence the curvature at the pole is positive and $r_p<\infty$."
- In Thm 3.6, replace "(positive curvature automatic in the analytic case by Theorem 3.5(a),(c))" by "(automatic in the analytic
  case: Thm 3.5(a) at the equator, and $H-Z=O(s^2)$ from the proof of (c) at the pole)".

**M3 (Cor. 1.6, face classification).**
- Problem: the sentence "a planar 2-face … lies in a plane invariant under the rotations fixing its normal, hence is a disc" is
  wrong as written. For $u\ne\pm e_3$ the only symmetry fixing $u$ is a reflection.
- Exact fix: "A convex body has countably many facets, so by rotation invariance a 2-face has normal $\pm e_3$. It is then invariant
  under all rotations about the axis, hence a disc centred on the axis."
- The rest of the proof stands.

**M4 (Prop. 2.7 title).** Rename "Santaló functional: local monotonicity" to "Santaló functional: second-order expansion at the
ball". The bracketed caveat already concedes that the $O(\varepsilon^3)$ remainder is not compared with the quadratic gap, and the
gap can be $\ll\varepsilon^3$ when $f$ is nearly ellipsoidal to first order.

**M5 (Conjecture S ⇒ MSY).**
- Problem: Conjecture S is stated for origin-symmetric convex bodies, whereas MSY's theorem is for star bodies.
- Exact fix: at lines 31, 214, 218 and 403 replace "implies … MSY('s theorem)" by "implies … MSY's theorem for origin-symmetric
  convex bodies".
- The implication itself is right: $IK$ is convex by Busemann's theorem, so S applies twice, giving
  $\Psi(K)\le\Psi(IK)\le\Psi(I^2K)=\Psi(K)$.

**M6 (§4.3 constant).**
- Problem: "support Conjecture S in the quantitative form $1-\Psi(IK)\le c_n(1-\Psi(K))$ … $c_3\approx0.62$" quotes the maximum of
  $q=\log\Psi(IK)/\log\Psi(K)$, which is a different statistic.
- The deficit ratio on the same data, over cases with $1-\Psi(K)>10^{-3}$ (`deficit_ratio_check.txt`):
  - $\mathbb R^3$ non-revolution: $0.670$ (octahedron, $(1-0.73721)/(1-0.60792)$).
  - Bodies of revolution, $n=3,4,5,6$: $0.601$, $0.392$, $0.282$, $0.216$.
- Exact fix: replace by "…with $c_n<1$; on this sample $c_3\approx0.67$ (octahedron), and for bodies of revolution $c_n\approx0.60,
  0.39, 0.28, 0.22$ ($n=3..6$). Equivalently $\Psi(IK)\ge\Psi(K)^{q_n}$ with $q_3\le0.613$".

**M7 (wording).**
- Line 135: "can be met numerically by a one-parameter choice" has no supporting script. Replace by "is one scalar relation between
  $r_F$ and $\nu_0$".
- Optional strengthening of Thm 1.2/Cor. 1.4: the identity says every facet is a translate of a zonoid. So facets are centrally
  symmetric, and for $n\ge4$ a strictly convex facet that is not a zonoid (e.g. a 3-dimensional $\ell_{3/2}$ ball) is also excluded.

## 3. Numerics

Everything was rerun single-threaded (`OMP/OPENBLAS/MKL_NUM_THREADS=1`, `nice -n 10`) on copies in `code_hostile_A/rerun_A/`, so
the constructor's outputs were not overwritten.

| script | result |
|---|---|
| `test_rev.py` | identical; ellipsoid residuals $\le1.0\cdot10^{-7}$, cylinder closed form $3\cdot10^{-9}$ |
| `lyapunov_test.py` | text identical; JSON differs by $\le3.7\cdot10^{-16}$ rel.; band $\varepsilon=2\cdot10^{-4}$: $d(K)-1=1.923\cdot10^{-4}$, $d(IK)-1=3.043\cdot10^{-4}$ ($n=3$), $4.105\cdot10^{-4}$ ($n=4$) |
| `santalo_3d.py` | identical; cube $0.60792\to0.81033$, octahedron $0.60792\to0.73721$ ($q=0.613$) |
| `rev_iterate.py` | identical (15 starts, $n=3,4$); residual ratio per 5 steps $\approx0.23\approx(3/4)^5$ for $n=3$ and $\approx0.6^{40}$ scaling at $n=4$, consistent with $|\mu_4|=3/(n+1)$ |
| `santalo_random.py` (31 s) | identical; min margins $7.1\cdot10^{-6}$, $1.38\cdot10^{-5}$, $2.06\cdot10^{-5}$, $2.78\cdot10^{-5}$ ($n=3..6$); max $q$ $0.593$, $0.385$, $0.270$, $0.199$ |
| `newton_rev.py` | identical; 28/30 runs reach the ball (residual $\le3.3\cdot10^{-16}$); $n=3$ trial 7 stops at $6.7\cdot10^{-3}$ and $n=4$ trial 5 at $8.1\cdot10^{-3}$, as reported (the restart file was not rerun) |

The counts check out: $224+32=256$ bodies-of-revolution cases and $15$ in $\mathbb R^3$ give 271. Ellipsoid controls are excluded
correctly.

Labels: all §4 items are tagged [numerical] and none is used as a proof. Prop. 2.6 is tagged "numerical; heuristic proof" and is
used only as a [failed route]. The single numerical error is M6.

Independent checks:
- `kink_formula_check`: Lemma 1.1(b) quadrature (400k points) versus Richardson finite differences on exact polytope section
  areas, for the cube and 4 random symmetric polytopes in two directions each. Agreement is about $10^{-5}$ relative for $d^+(w)$,
  $d^+(-w)$ and the kink $-h_{Z_u}(w)$.
- `jet_recursion_check`: exact rational truncated series, 26 terms, $J=11$, for $(R,Z)=(1,\frac35),(2,\frac73),(\frac54,\frac54)$:
  - the recursion is triangular and affine at every order, with slopes $-C'/E_0^2$ for (ii) and $+C'/P_0^2$ for (i) (nonzero pivots);
  - it reproduces the ellipse jets through order 22;
  - the control $C'\to1.1C'$ is inconsistent at the first order.

## 4. Novelty

Searches (2026-12-10) and what they showed:

| source | relevance |
|---|---|
| Campi 1999 (Mathematika 46, 15–27; abstract) | S1 |
| Zhang 1999 (same issue, 29–34) | S1 |
| Martini–Mustafaev 2012 (full text) | S2 |
| Gardner, *Geometric Tomography*, update v3.0 (Sept 14, 2026; full text) | no BP5/BP8 entries; Problems 8.6/8.7: MSY Thm 1.1, Cor. 1.2, Spektor 2026, Lin–Xiong |
| Spektor 2026 (arXiv:2607.09412) | local stability of $I^2$, multipliers $\mu_d$ and spectral gap $1-9/(n+1)^2$; no Santaló functional, no Banach–Mazur monotonicity |
| Fish–Nazarov–Ryabogin–Zvavitch 2011 (arXiv:1003.4056) | no one-step Banach–Mazur claim |
| Kim–Yaskin–Zvavitch 2011 (arXiv:1006.1546) | Mo1 |
| Alfonseca–Kim 2015 (arXiv:1304.3359) | S3 |
| ANRY21 (`data/src/P130`) | lines 370–409 and 530–556: perturbative, avoids regularity theory |
| ANRY23 survey (`data/pdf/P137_kent.txt`) | bodies of revolution only as local counterexamples |
| "volume product" + "intersection body" searches | no prior statement of Conjecture S found |
| Yaskin 2024 JFA, Reuter 2024, Zawalski 2025 | not re-searched by this auditor; the constructor reports no Problem 5/8 content in them, and nothing found here contradicts that |

| item | verdict |
|---|---|
| Lemma 1.1 (one-sided section-function derivative) | NEW AS FAR AS WE CAN TELL (elementary) |
| Theorem 1.2 (kink balance; faces are points or strictly convex zonoid facets; no faces of dim $1..n-2$) | NEW AS FAR AS WE CAN TELL |
| Remark 1.3 (cube) | elementary example; not searched further |
| Cor. 1.4: no polytopes, $n\ge4$ | KNOWN (Zhang 1999) |
| Cor. 1.4: no polytopes, $n=3$ | KNOWN (Campi 1999) |
| Cor. 1.4: no double cones | KNOWN (Martini–Mustafaev 2012, Thm 8) |
| Cor. 1.4: no cylinders | KNOWN IN SUBSTANCE (Brunn equality, two lines) |
| Cor. 1.4: other face exclusions (dims $1..n-2$, non-strictly-convex facets, meridian segments, $F+rB^n$) | NEW AS FAR AS WE CAN TELL |
| Cor. 1.5 first part ($C^1$ ⇒ strictly convex) | elementary (Mo2); not found stated |
| Cor. 1.5 second part; Cor. 1.6 ($r_F=\frac4\pi Z\tan\nu_0$) | NEW AS FAR AS WE CAN TELL |
| Prop. 2.1 | KNOWN IN SUBSTANCE (folklore consequence of Caffarelli), as the constructor says |
| Prop. 2.2, Cor. 2.3 | KNOWN IN SUBSTANCE (Petty 1985) |
| Cor. 2.4 | KNOWN IN SUBSTANCE (same step as MSY Cor. 1.2) |
| Remark 2.5 | KNOWN ingredients (Koldobsky; Gardner 1994; Zhang 1999; Campi 1999) |
| Prop. 2.6 | question and $p$-convex answer KNOWN (KYZ 2011); convex near-ball case NEW AS FAR AS WE CAN TELL [numerical] |
| Prop. 2.7 | NEW AS FAR AS WE CAN TELL (second-order computation with known multipliers) |
| Conjecture S | NEW AS FAR AS WE CAN TELL |
| Lemma 3.1, (3.1); linearised ODE and multipliers | standard; KNOWN (ANRY21) |
| Lemmas 3.2, 3.3; Prop. 3.4 | NEW AS FAR AS WE CAN TELL |
| Thm 3.5(a), qualitative "equator not a ridge" | KNOWN IN SUBSTANCE for all $n\ge4$ (Alfonseca–Kim 2015 + BP5) |
| Thm 3.5(a), exact radius $Z^2/R$; Thm 3.5(c) ($R^2/Z$) | NEW AS FAR AS WE CAN TELL ($n=4$) |
| Thm 3.5(b) | NEW AS FAR AS WE CAN TELL as the combination Thm 1.2 + Alfonseca–Kim, valid for all $n\ge4$ (S3) |
| Thm 3.6 (infinite-order contact; analytic $\mathbb R^4$ bodies of revolution are ellipsoids); Prop. 3.8 | NEW AS FAR AS WE CAN TELL |
| §5 sketch | KNOWN IN SUBSTANCE (easy case of ANRY21), as the constructor says |

Recommended ledger corrections in `NOTE.md`, made by the constructor or the referee and not by this auditor:
- row 2 (faces): replace "NEW AFAWCT (n=3 and the non-polytope cases)" per S1 and S2;
- Section-3 row: cite Alfonseca–Kim and extend strict convexity to $n\ge4$ (S3);
- Prop. 2.6 row: cite KYZ 2011 (Mo1);
- Conjecture S row: add "MSY for convex bodies" (M5).
