STATUS (2026-12-10 02:45 PT): sixth pass VERIFIED (hostile F + blind F) → Lemma M: every fixed point ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism (one uniform exact certificate excludes the near-pencil type (𝒫_n) for every n ≥ 3). N108 stays PARTIAL (stronger). See AUDIT.md.

STATUS (2026-12-09 14:40 PT): VERIFIED (hostile + blind) → N108 PARTIAL (modest): ℝ³ structure of non-strictly-convex fixed points (prisms, restricted mixed types; Z+C, Z+I, Z+C+I excluded); bodies of revolution are cylinders or strictly convex; the cylinder repels strictly convex summands; Weil via matroids (known in substance). See AUDIT.md.

STATUS (2026-12-09, note-writer + constructor A, first pass complete; nothing audited). Main new items: (FP) ⇒ (P2); a matroid
proof of Weil's theorem; $\mathbb R^3$ trichotomy for non-strictly-convex fixed points; bodies of revolution solving (P2) are
cylinders or strictly convex. Smallest missing lemma: Lemma S (`constructor_A.md` §8).

# Target projection-body-fixed-points — fixed points of the projection body operator (N108 = P068-Q2 / P076-Q2)

Curated by Paata Ivanisvili

Claim tags: [proved] (pointer to a written proof in `constructor_A.md`; "unaudited" until `AUDIT.md` has a hostile audit and a
blind reconstruction, both VALID), [conditional on X], [numerical] (evidence only), [failed], [to prove], [open].
Novelty labels: KNOWN (citation) / NEW AS FAR AS WE CAN TELL (searches listed in `constructor_A.md`).

## 1. Source (verbatim, with locations)
A. Fish, F. Nazarov, D. Ryabogin, A. Zvavitch, *The behavior of iterations of the intersection body operator in a small
neighborhood of the unit ball*, arXiv:1003.4056 (2010), §1, p. 2 (local TeX `data/src/P068/main.tex`, lines 148–153); published
as *The unit ball is an attractor of the intersection body operator*, Adv. Math. 226 (2011) 2629–2642, §1, p. 2631
(local text `data/pdf/P076.txt`, lines 106–108):

> We also note that a similar question for projection bodies (see [Ga], [K]) is much better understood. It is quite easy to
> observe that the projection body of a cube is again (a dilation of) a cube. W. Weil (see [W]) described the polytopes that are
> stable under the projection body operation. Still the general question of the description of all fixed points remains open.

[Ga] = Gardner, *Geometric Tomography*; [K] = Koldobsky, *Fourier Analysis in Convex Geometry*; [W] = W. Weil, *Über die
Projektionenkörper konvexer Polytope*, Arch. Math. (Basel) 22 (1971) 664–672. Problem sheet:
`problems/N108-fixed-points-of-the-projection-body-operator/problem.tex`; catalogue: `catalog/papers/P068.md`, `P076.md`,
openness block "P068-Q2 / P076-Q2" in `catalog/openness/D_convex.md` (STILL OPEN, checked 2026-12-06).

## 2. Notation and precise statement
- Convex body = compact convex set with non-empty interior. $h_K$ support function, $S_K$ surface area measure on $S^{d-1}$,
  $|\cdot|$ volume, $K|u^\perp$ orthogonal projection, $\kappa_m=|B^m|$.
- Projection body: $h_{\Pi K}(u)=|K|u^\perp|_{d-1}=\frac12\int_{S^{d-1}}|\langle u,v\rangle|\,dS_K(v)$ (Cauchy).
  $\Pi(TK)=|\det T|\,T^{-t}\Pi K$ ($T\in GL(d)$), $\Pi(K+x)=\Pi K$.
- Zonoid with (even) generating measure $\mu$: $h_Z(u)=\int_{S^{d-1}}|\langle u,v\rangle|\,d\mu(v)$. Thus $\Pi K$ is the zonoid with
  generating measure $\frac12 S_K$. For $M\in GL(d)$ and a measure $\mu$ on $S^{d-1}$ put
  $(M\star\mu)(f)=\int f(Mv/|Mv|)\,|Mv|\,d\mu(v)$; then $TZ$ has generating measure $T\star\mu$, and $S_{TK}=|\det T|\,(T^{-t})\star S_K$.
- **(FP)** $\Pi K=TK$ for some $T\in GL(d)$ ("fixed point modulo linear maps"). **(P2)** $\Pi^2K=cK$ for some $c>0$.
  Both classes are $GL(d)$-invariant: $\Pi^2(TK)=|\det T|^{d-2}\,T\,\Pi^2K$. Every solution of (FP) or (P2) is (a translate of)
  a zonoid, since $K=T^{-1}\Pi K$, resp. $K=c^{-1}\Pi(\Pi K)$.
- **Problem (N108).** For $d\ge3$ describe all convex bodies satisfying (FP), and all satisfying (P2).
- **Conjecture C3 (natural, formulated here).** In $\mathbb R^3$ the solutions of (FP) are exactly the ellipsoids and the linear
  images of prisms $C\times[-1,1]$, $C$ a planar centrally symmetric convex body.
- **Conjecture Cd.** In $\mathbb R^d$ the solutions of (FP) are exactly the linear images of products
  $K_1\times\dots\times K_m$ with each $K_i$ a segment, a planar centrally symmetric convex body, or a Euclidean ball $B^{k}$
  ($k\ge3$). (All of these are solutions of (FP) and of (P2): `constructor_A.md` §1.) Variant: same for (P2).
- Ambiguity: "fixed point" in the source is not formalised; we use (FP) (the problem sheet's reading) and treat (P2) separately.
  The sheet notes that (FP) and (P2) are not known to be equivalent. In fact **(FP) ⇒ (P2)** with $c=|\Pi K|/|K|$: this is the
  equality case of Schneider's class reduction, since Petty's functional is affine invariant (`constructor_A.md` Prop. 1.5,
  [proved]). The converse is open.

## 3. Known results (exact references)
- **Ellipsoids, cubes.** $\Pi B^d=\kappa_{d-1}B^d$; $\Pi[-1,1]^d=2^{d-1}[-1,1]^d$.
- **Planar case.** For $C\subset\mathbb R^2$, $\Pi C=R_{90}(C-C)$; so every centrally symmetric planar body satisfies (FP) and
  $\Pi^2C=4C$ (classical).
- **Weil 1971** (Arch. Math. 22, 664–672; paper not accessed; statement as quoted by Saroglou–Zvavitch, JFA 272 (2017),
  arXiv:1511.03381, §1): a polytope $P\subset\mathbb R^d$ has $\Pi^2P$ homothetic to $P$ iff $P$ is a linear image of a cartesian
  product of planar symmetric polygons and segments.
- **Near the ball.** Saroglou–Zvavitch (JFA 2017): if some linear image of $K$ has curvature function close to 1 (in $L^\infty$),
  then $\Pi^mK\to$ ball in Banach–Mazur distance and (P2) forces an ellipsoid there. Ivaki (Mathematika 64 (2018) 1–19): in a
  $C^2$ neighbourhood of the ball, (P2) forces an origin-centred ellipsoid. Ortega-Moreno–Schuster (Adv. Math. 392 (2021)
  108017): the same for regular even Minkowski valuations.
- **Schneider's observation** (as recalled in Milman–Shabelman–Yehudayoff, Invent. Math. 241 (2025), §9.2): minimisers of Petty's
  functional $|\Pi K||K|^{1-d}$ satisfy $\Pi^2K=\frac{|\Pi K|}{|K|}K$. Petty's projection inequality: reported proved for $d=3$
  (an AI-assisted 2026 paper by Chen, Feng, Li, Xi, Xu, as reported in Gardner's update V3.0; not checked) and for bodies of
  revolution (Mielke-Sulz, arXiv:2609.13517). Neither classifies (FP) or (P2).
- **Most recent confirmation of openness:** MSY 2025 §9.2 ("It is therefore very interesting to classify those convex bodies $K$
  in $\mathbb R^n$ ($n\ge3$) such that $\Pi^2K=cK$ … The polytopes … were completely classified by Weil"); Gardner's update V3.0
  (Sep 2026), report on Problem 4.4, lists only the local results.

## 4. Case split / sub-questions
1. Products: which products of lower-dimensional solutions solve (FP)/(P2). (Tractable.)
2. Zonotopes / finitely atomic generating measures (Weil's case) — combinatorial (matroid) structure. (Tractable.)
3. $\mathbb R^3$, non-strictly-convex solutions: structure of atoms / great circles carrying mass of the generating measure.
4. Bodies of revolution in $\mathbb R^3$: reduction to (atom at the pole, mass on the equator, diffuse density); fixed points of the
   induced map; are ellipsoids and cylinders the only ones?
5. Local rigidity near the cylinder / prisms / cube (linearisation on generating measures; the cube is not isolated: three prism
   families pass through it).
6. Strictly convex / $C^2_+$ solutions: is every one an ellipsoid? (Hard; only local results known.)

## 5. Forbidden / false routes
- Spherical-harmonic linearisation applies only at the ball; at the cube, cylinder, prisms the generating measure is singular.
- Rigidity statements "near the ball ⇒ ellipsoid" cannot be globalised by continuity alone: non-smooth solutions (prisms) exist.
- Support/incidence arguments alone cannot exclude bodies of the form (strictly convex zonoid) + (planar body) + (segment):
  this class is invariant under $\Pi$. It is excluded analytically, by evaluating $h_{\Pi^2K}$ at the face normal and comparing
  mixed areas (`constructor_A.md` Thm 3.5). The self-dual configurations $[\mathrm{col}_n]$, $[\mathrm{np}_n]$ likewise survive
  all counting arguments (Lemma M).
- Petty-type extremal results (Mielke-Sulz for bodies of revolution; the 3-dimensional case) identify minimisers of
  $|\Pi K||K|^{1-d}$, not all solutions of (P2). By Prop. 1.5 every (P2) solution is an equality case of the class reduction,
  which every solution satisfies; this gives no extra information.
- Undamped Newton–Krylov on the discretised revolution equation overflows ([failed]); use the damped least-squares solver.

## 6. Claims ledger (details and proofs in `constructor_A.md`; none audited)
| id | claim | tag | novelty |
|---|---|---|---|
| F1 | product formula $\Pi(K_1\times K_2)=|K_2|\Pi K_1\times|K_1|\Pi K_2$; prism formula $\Pi(C\times[-h,h])=(4hR_{90}C)\times[-|C|,|C|]$ (constant $4$) — Prop. 1.1, Cor. 1.2 | [proved] | KNOWN in substance (Weil bodies; Saroglou 2015) |
| F2 | (P2) constant is $c=|\Pi K|/|K|$; products of (FP)/(P2) solutions are (FP)/(P2) solutions — Prop. 1.3, Cor. 1.4 | [proved] | KNOWN in substance |
| F2' | (FP) ⇒ (P2) — Prop. 1.5 | [proved] | elementary (class reduction, KNOWN); not found stated |
| F3 | Weil's theorem for zonotopes, hence polytopes, all $d$, both (FP) and (P2), via Greene's theorem + Sylvester–Gallai — Thm 2.2 | [proved] | result KNOWN (Weil 1971); proof NEW AS FAR AS WE CAN TELL |
| F4 | $\mathbb R^3$, (FP), finitely many atoms: strictly convex / prism / mixed types $[1_\perp],[1_\parallel],[\mathrm{col}_n],[\mathrm{np}_n]$ — Thm 3.3 | [proved] | NEW AS FAR AS WE CAN TELL |
| F4' | (P2) has no solution $Z+C$, $Z+I$, $Z+C+I$ ($Z\ne0$ strictly convex, $C$ strictly convex planar, $I$ in either position) — Thm 3.5; hence Cor. 3.6 | [proved] | NEW AS FAR AS WE CAN TELL |
| F4'' | Lemma M: types $[\mathrm{col}_n]$, $[\mathrm{np}_n]$ impossible | [open] | — |
| F5 | bodies of revolution in $\mathbb R^3$ solving (P2) or (FP): cylinder or strictly convex — Thm 4.1; normal form $T=\mathrm{diag}(a,a,b)$ | [proved] | NEW AS FAR AS WE CAN TELL |
| F5' | Lemma S: strictly convex zonoid of revolution with $\Pi Z=\mathrm{diag}(a,a,b)Z$ is an ellipsoid | [open]; [numerical] support | — |
| F6 | cylinder linearisation (diffuse direction, revolution class): growth rate $r(L)\in[\sqrt2,\pi/2]$; numerically $r\approx1.4144\approx\sqrt2$ — Prop. 4.2 | [proved] bounds, [numerical] value | NEW AS FAR AS WE CAN TELL |
| F7 | cube: first variation supported on coordinate circles; kernel contains the prism families; second-order obstruction | [proved] first order (formal); [heuristic] beyond | NEW AS FAR AS WE CAN TELL |
| N1 | iteration of the normalised $\Pi$ on 13 bodies of revolution: all converge to the ball; damped Newton: only the ball | [numerical] | — |
| N2 | zonotope direction counts; prism-formula check | [numerical] | — |

Conditional consequences: [conditional on Lemma S] the bodies of revolution solving (FP) are exactly the ellipsoids of revolution
and the cylinders. [conditional on Lemma M] every non-strictly-convex (FP) solution in $\mathbb R^3$ whose generating measure
has finitely many atoms is a linear image of a prism.

## 7. Second-pass ledger (constructor B; VERIFIED by hostile audit B + blind reconstruction B, level 1; see `AUDIT.md`)

| # | Claim | Tag | Novelty |
|---|---|---|---|
| S1 | $K=Z(\psi(v_3^2)\sigma)$: $\Pi K=2\pi^2K$ iff $\psi(1-s)=U(s)W(s)$ iff $sW(s)^2=\int_{1-s}^1\psi$ (shadow of every polar cap $=2\pi\times$ flux) — Thm 3.2, Prop. 3.3 | [proved, verified] | NEW AFAWCT (ingredients known in substance: Weil 1976, Mielke–Sulz 2026) |
| S2 | Jensen: $\Pi K=\pi K$, $f$ continuous positive $\Rightarrow\log f\ge\frac1\pi\mathcal R\log f$, $\int\log f\le0$, equality only for the ball — Thm 2.3 | [proved, verified] | NEW AFAWCT |
| S3 | $\psi\in L^p$, $p>2$ $\Rightarrow\psi\in C^\infty[0,1]$, $\psi>0$, $K\in C^\infty_+$ — Thm 4.1 | [proved, verified] | NEW AFAWCT |
| S4 | $\|\psi\|_p\le M$ and $d_H(K,2\pi B)<\varepsilon(M)$ $\Rightarrow K=2\pi B$ (Ivaki 2018) — Cor. 4.2 (Banach–Mazur form: remark) | [proved, verified] | NEW AFAWCT |
| S5 | monotone running mean (e.g. monotone $\psi$) $\Rightarrow$ ball — Thm 5.1, Cor. 5.2 (L¹ densities with the hostile's lemma) | [proved, verified] | NEW AFAWCT |
| S6 | polynomial $\psi$ $\Rightarrow\psi\equiv1$; jet recursion $b_k=C_k/4^k$ — Thm 6.1, Prop. 6.2 | [proved, verified] | NEW AFAWCT |
| S7 | type $(\mathcal C_n)$ (= [col_n]) impossible for every $n\ge2$ — Thm 9.1; Cor. 9.2 | [proved, verified] | NEW AFAWCT |
| S8 | type $(\mathcal P_n)$ (= [np_n]), $n\ge3$: necessary area conditions — Prop. 9.3 | [proved, hostile + blind (necessary conditions)] | NEW AFAWCT |
| S9 | sign-changing real-analytic solutions (ψ(0) = 5.0700347870293, −1.5250987175, −10.988483295, 28.580147893); no positive nonconstant solution found | [numerical] | NEW AFAWCT |
| S* | reverse Jensen $\int_0^1\log\psi\,t^{-1/2}dt\ge0$ for positive smooth solutions (would give Lemma S for $L^p$ densities) | [open] | — |

F4'' is now: type $(\mathcal P_n)$, $n\ge3$, open (type $(\mathcal C_n)$ excluded by S7). F5' (Lemma S) is open; reduced to S* (or monotonicity of the running mean).

## 8. Third to sixth passes (constructors C, D, E, F; C and D VERIFIED by hostile audit CD + blind reconstruction CD, E by hostile E + blind E, F by hostile F + blind F)

| # | Claim | Tag | Novelty |
|---|---|---|---|
| T1 | Structure of ΠK for type (𝒫₃) (C Lemma 2.1) and the twelve conditions (A_i), (L_ij), (D_i) (C Prop. 2.2) | [proved, verified] | NEW AFAWCT |
| T2 | Lemma F3: the twelve conditions have no positive solution (D's exact certificate; independent certificates by both verification passes) | [proved, verified] | NEW AFAWCT (technique known) |
| T3 | No convex body of type (𝒫₃) satisfies Π²K = cK | [proved, verified] | NEW AFAWCT |
| T4 | Every fixed point ΠK = TK in ℝ³ with at most three atoms is strictly convex or a linear image of a prism | [proved, verified] | NEW AFAWCT |
| T5 | For (𝒫_n), n ≥ 4, the matching conditions close into 5n − 3 equations in 6n − 2 unknowns (D §6; non-coordinate quantities enter for n ≥ 4) | [proved] | NEW AFAWCT |
| T6 | (𝒫₄) excluded (constructor E's exact certificate, masses free); fixed points ΠK = TK with ≤ 4 atoms are strictly convex or prisms | [proved, verified] (hostile E + blind E) | NEW AFAWCT |
| T7 | (𝒫_n) excluded for every n ≥ 3 by one uniform exact certificate (constructor F, Thms 5.3–5.4; (𝒫₅) also with θ and masses free, Thm 2.1) | [proved, verified] (hostile F + blind F) | NEW AFAWCT (technique known) |
| T8 | Lemma M: every fixed point ΠK = TK in ℝ³ whose generating measure has finitely many atoms is strictly convex or a linear image of a prism (for Π²K = cK exclusions only) | [proved, verified] (hostile F + blind F) | NEW AFAWCT |
