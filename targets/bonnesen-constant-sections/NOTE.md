STATUS (2026-12-09 05:14 PT): VERIFIED (hostile A + blind A): Theorem 2 / Cor. 2.1–2.2 (mirror hyperplane ⟹ ball; bodies of revolution excluded; symmetry of a counterexample), defect formula and second-order system, Theorem 5.1 (polynomial rigidity), Theorem 6.1 (finite-dimensional local theorem), §8.1 families. Theorem 1 known in substance (Petty–Martini CK ⊆ ΠK + Nazarov). N110 PARTIAL (modest); Lemma V open.
STATUS (2026-12-09, first pass): constructor A first pass complete (`constructor_A.md`); no claim audited yet. Literature status of
N110: STILL OPEN (checked December 2026). Best partial results: no counterexample with a mirror hyperplane (all bodies of revolution
excluded, globally); near the ball, second order reduces to $V_\varphi\equiv$ const, rigid for finitely many harmonics. Missing: Lemma V.

# Target bonnesen-constant-sections — constant maximal sections together with constant projections (N110)

Curated by Paata Ivanisvili

Claim tags: [proved] (pointer to a written proof; "unaudited" until AUDIT.md has a hostile audit and a blind reconstruction, both VALID),
[conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim, with locations)
- F. Nazarov, D. Ryabogin, A. Zvavitch (NRZ13), *Non-uniqueness of convex bodies with prescribed volumes of sections and projections*,
  Mathematika 59 (2013) 213–221, DOI 10.1112/S0025579312001027, arXiv:1112.3976 (local TeX `data/src/P073/NRZMBall2.tex`), §1, p. 2:
  "In 1929 T. Bonnesen asked whether *every* convex body $K\subset\mathbb R^3$ is uniquely defined by $P_K$ and $M_K$, (see [BF], page 51).
  We note that in any dimension $d\ge 3$, it is not even known whether the conditions $M_K\equiv c_1$, $P_K\equiv c_2$ are incompatible
  for $c_1<c_2$."
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (ANRY23), *Analysis and geometry near the unit ball: proofs, counterexamples, and
  open questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter 2023, 445–468, DOI 10.1515/9783110775389-011
  (local text `data/pdf/P137.txt`, preprint pages), §7, p. 22: "Problem 1. (Bonnesen [BF, page 51]). Does there exist a convex body
  $K\subset\mathbb R^3$ for which all maximal sections and all projections have the same area (possibly different for sections and
  projections) but which is not a ball?" … "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
- [BF] = Bonnesen–Fenchel, *Theorie der konvexen Körper* (1934), English transl. 1987, p. 51.
- Catalogue: `catalog/papers/P073.md` (P073-Q2), `catalog/papers/P137.md` (P137-Q1); openness block `catalog/openness/D_convex.md`
  ("P073-Q2 / P137-Q1"). Related (context only): N109 = Bonnesen–Klee uniqueness in odd dimensions.

## 2. Definitions and precise statement
For a convex body $K\subset\mathbb R^d$ (compact, convex, non-empty interior) and $u\in S^{d-1}$:
$A_K(u,t)=\mathrm{vol}_{d-1}(K\cap(u^\perp+tu))$ (parallel section function), $M_K(u)=\max_t A_K(u,t)$, $P_K(u)=\mathrm{vol}_{d-1}(K|u^\perp)$,
$A_K(u)=A_K(u,0)$; $h_K$ support function, $\rho_K$ radial function, $S_K$ surface area measure. $M_K,P_K$ are even, translation invariant,
and $M_K\le P_K$ (a section projects isometrically into the shadow).
- **(Q)** Let $d\ge3$ (main case $d=3$). Is there a convex body $K$, not a Euclidean ball, with $M_K\equiv c_1$ and $P_K\equiv c_2$ on
  $S^{d-1}$? (Then necessarily $c_1<c_2$, see F2.)
- **(Q-loc)** Same for $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $\varepsilon$ small (open per ANRY23); natural
  strengthenings: $\|h_K-1\|_{C^m}\le\varepsilon$.
- Notation on $S^2$: $C_u=S^2\cap u^\perp$ (great circle), $\partial_u f(\theta)$ = derivative of $f$ at $\theta\in C_u$ in the direction
  $u$ (normal to $C_u$), $Rf(u)=\int_{C_u}f$ (unnormalized Funk transform, $R1=2\pi$), $Cf(u)=\frac12\int_{S^2}|\langle u,v\rangle|f(v)\,dv$
  (cosine transform, $C1=\pi$), $Qf(u)=\int_{C_u}\partial_uf$, $H_k$ = spherical harmonics of degree $k$.

## 3. Known facts (exact hypotheses; proofs or citations)
- **F1 (central symmetry).** If $K$ is centrally symmetric (about any point) and $M_K\equiv c$, then $K$ is a ball: by Brunn's theorem
  $t\mapsto A_K(u,t)^{1/(d-1)}$ is concave on its support and even, so $M_K=A_K$; then $R[\rho_K^{d-1}]\equiv$ const and Funk's theorem
  (injectivity of the spherical Radon transform on even functions; Gardner, *Geometric Tomography*, 2nd ed. 2006, Ch. 7) gives
  $\rho_K\equiv$ const. Likewise constant $P_K$ + central symmetry ⟹ ball (Aleksandrov's projection theorem, Gardner 2006, Ch. 3).
  So any solution of (Q) is not centrally symmetric.
- **F2 ($c_1=c_2$).** Ryabogin–Yaskin–Zvavitch (RYZ12, Springer Proc. Math. Stat., DOI 10.1007/978-1-4614-4565-4_26, Question 10):
  "If the inner section function and the brightness function of a body $K$ are both equal to the same constant, then the answer is known to be
  affirmative. A simple proof … communicated to us by Nazarov." Constructor A gives a proof of the stronger pointwise statement
  $M_K(u)=P_K(u)\ \forall u\Rightarrow K$ ball ($d\ge3$, no regularity) — see ledger A1. In $d=2$ it fails (constant width).
- **F3 (constant brightness alone).** Non-spherical convex bodies of constant brightness exist in $\mathbb R^3$ (Blaschke, *Kreis und Kugel*,
  1916; Gardner 2006, §3.3 and notes; Firey, Mathematika 17 (1970) 21–27 for constant $k$-brightness). Mechanism: $P_K=C[S_K]$ and
  $\ker C$ = odd measures (Gardner 2006, Thm C.2.4, p. 381, as cited by Howard 2006), so $P_K\equiv$ const iff $S_K^{\rm even}$ is a multiple
  of $\sigma$; Minkowski's existence theorem with $S_K=(1+g)\sigma$, $g$ odd, small, $\perp H_1$, gives examples. **Bodies of revolution of
  constant brightness that are not balls exist** (take $g$ zonal, e.g. $g=\eta P_3(\cos\theta)$; Minkowski uniqueness + Steiner point make $K$
  rotation invariant) — ledger A3.
- **F4 (constant $M_K$ alone).** Non-ball bodies of revolution with $M_K\equiv$ const exist: $d=4$ (NRZ13, Thm 1, equimeasurable profiles),
  all $d\ge3$ (Nazarov–Ryabogin–Zvavitch, JAMS 27 (2014) 43–68, arXiv:1201.0393; "small perturbations of the Euclidean ball"), answering
  Klee (Amer. Math. Monthly 76 (1969) 539–542). For these $P_K$ is not constant (consistent with A2 below).
- **F5 (Nakajima-type results).** Constant width + constant brightness ⟹ ball in $\mathbb R^3$: Nakajima (= Matsumura) 1926 for $C^2$
  boundary (proofs in Bonnesen–Fenchel §68, Gardner 2006 p. 117); Howard, Adv. Math. 204 (2006) 241–261, Thm 1.1, no regularity;
  Howard–Hug, Mathematika 54 (2007) 15–24 (arXiv:math/0601499), constant width + constant $k$-brightness ⟹ ball for $2\le k<(n+1)/2$ or
  $k=3,n=5$. Key tool (Howard 2006, Thm 4.1): no odd $C^{1,1}$ function $p$ on $S^{n-1}$ with $\det(pI+\nabla^2p)\ge\delta>0$ a.e.
  Structure: constant width fixes $h^{\rm even}$, constant brightness fixes $S_K^{\rm even}$; in (Q) the second condition ($M_K$) has no
  linear description for non-symmetric $K$.
- **F6 (near the ball, ANRY23/NRZ13).** ANRY23 §6 (following NRZ13 Thm 2): in $\mathbb R^{2n}$, $n\ge2$, two non-congruent bodies of revolution
  near the ball with $A_{K_1}\equiv A_{K_2}$, $M_{K_1}\equiv M_{K_2}$, $P_{K_1}\equiv P_{K_2}$ (Borsuk–Ulam on moments; even $d$ only).
  Nothing is proved there about (Q); ANRY23 §7 states (Q) open even near the ball. Linearization at the ball: both $M_K$ and $P_K$ are
  blind to odd perturbations at first order (Funk and cosine transforms vanish on odd functions), so (Q-loc) is decided at order $\ge2$.
- **F7 (planar analogue).** In $d=2$, $P_K\equiv c$ means constant width and then $M_K\equiv c$; so $c_1<c_2$ is impossible in $d=2$ and
  $c_1=c_2$ has non-disc solutions.
- Citing works checked (OpenAlex, 2026-12-09): NRZ13 (8 citing works), ANRY23 (2), NRZ14 (13): none addresses (Q). Closest: arXiv:2608.29505
  (2026, simultaneous section/projection comparisons; uses a non-symmetric body of constant brightness), arXiv:2407.12310 (2024).

## 4. Case split
(a) $c_1=c_2$: ball (F2/A1). (b) $K$ centrally symmetric: ball (F1). (c) $K$ has a mirror hyperplane (in particular bodies of revolution):
ball (A2). Hence a counterexample has symmetry group (about its centroid) without reflections and without $-I$: in $\mathbb R^3$ a chiral
group ($C_n,D_n,T,O,I$) or a rotoreflection group $S_{4m}$. (d) Near the ball: perturbative; first order empty; second order reduces to one
quadratic equation $V_\varphi\equiv$ const for the odd part $\varphi$ (A4–A5); rigid on finite harmonic expansions (A6–A7); open for
infinite expansions and at the level of actual bodies (missing Lemma V / V-quant). (e) General bodies far from the ball: open.

## 5. Forbidden / false routes
- Bodies of revolution, or any class with a mirror hyperplane, cannot contain counterexamples (A2). NRZ-type constructions with bodies of
  revolution ("ears and cap", equimeasurable profiles) are useless for (Q) as they stand.
- First-order perturbation theory / implicit function theorem at the ball: both linearizations kill all odd perturbations; no information.
- Localized (bump) odd perturbations of the ball: at second order $V_\varphi(u)=0$ whenever $C_u$ misses $\mathrm{supp}\,\nabla\varphi$, which
  forces $V_\varphi\equiv0$, hence $\varphi\in H_1$ (A5); any near-ball counterexample must have an odd part seen non-trivially by every great circle.
- Borsuk–Ulam moment matching (NRZ13 Thm 2) produces *pairs* with equal functions, not constant functions.
- Expecting an $L^2$-coercive estimate $\|V_\varphi-\overline{V_\varphi}\|_{L^2}\ge\kappa\|\nabla\varphi\|^2_{L^2}$: false heuristically and
  numerically (high-frequency "compensator" near-solutions; the minimum of the normalized $L^2$ defect tends to 0 with the truncation
  degree); see constructor_A §7 [numerical]. Derivative-weighted versions ($H^s$ norm on $V$, $s\ge1$–$2$) remain plausible.
- Hoping for an elliptic/implicit-function argument for $V_\varphi\equiv c$: the linearization has order 3 and is not elliptic
  (constructor_A §7(iii), heuristic).
- Funk / Aleksandrov uniqueness need central symmetry; Blaschke's planar-shadow-boundary characterization needs $c_1=c_2$.

## 6. Claims ledger (constructor A, first pass; proofs in `constructor_A.md`; all unaudited)
- A1 [proved, unaudited] $M_K(u)=P_K(u)$ for all $u$, $d\ge3$, $K$ arbitrary convex body ⟹ $K$ is a ball. (constructor_A §2, Thm 1;
  constant case KNOWN (Nazarov, RYZ12), pointwise version NEW AS FAR AS WE CAN TELL.)
- A2 [proved, unaudited] If $K$ has a mirror hyperplane and $M_K,P_K$ are constant, $K$ is a ball; in particular bodies of revolution
  (global, all $d\ge3$); a counterexample has a chiral or $S_{4m}$ symmetry group. (§3, Thm 2, Cor 2.1–2.2; NEW AS FAR AS WE CAN TELL.)
- A3 [proved, unaudited] Non-ball bodies of revolution of constant brightness exist ($d\ge3$); profile formulas for $M_K,P_K$ of bodies
  of revolution. (§3, Prop 2.3–2.4; KNOWN in substance.)
- A4 [proved, unaudited; numerical check] Exact $P_K=\pi+Rf+\frac12R(f^2)-\frac12\int_{C_u}(\partial_\tau f)^2$ for $h_K=1+f$; second-order
  defect $P_K-M_K=\frac12V_f+O(\varepsilon^3)$, $V_f(u)=\int_{C_u}(\partial_uf)^2-\frac1{2\pi}\big(\int_{C_u}\partial_uf\big)^2$. (§4, Lemma 4.1, Prop 4.4.)
- A5 [proved, unaudited] Formal second-order system ⟺ $\varphi_{\rm even}$ const and $V_{\varphi_{\rm odd}}\equiv$ const;
  $V_\varphi\equiv0\Leftrightarrow\varphi\in H_0\oplus H_1$. (§4, Thm 4.5, Lemma 4.6.)
- A6 [proved, unaudited; numerical check] (polynomial rigidity) odd $\varphi$ with finite harmonic expansion and $V_\varphi\equiv$ const ⟹
  $\varphi\in H_1$; top degree $\mathrm{proj}_{2L}V_\varphi=\beta_L\mathrm{proj}_{2L}(\varphi_L^2)$, $\beta_L=2\pi L^2[P_{2L-2}(0)-P_{L-1}(0)^2]>0$. (§5, Thm 5.1.)
- A7 [proved, unaudited] (finite-dimensional local theorem) for each $L$ there is $\varepsilon_L>0$: $h_K-1\in\bigoplus_{k\le L}H_k$,
  $\|h_K-1\|<\varepsilon_L$, $M_K,P_K$ constant ⟹ ball. (§6, Thm 6.1; $\varepsilon_L$ not uniform in $L$.)
- A8 [open; numerical] **Lemma V**: odd $\varphi\in C^\infty(S^2)$ with $V_\varphi\equiv$ const ⟹ $\varphi\in H_1$; quantitative form
  V-quant$_s$: $\|V_\varphi-\overline{V_\varphi}\|_{H^s}\ge\kappa\|\varphi\|^2_{L^2}$ for odd $\varphi\perp H_1$. Numerics up to degree 17–19 find no
  solution; $L^2$ ($s=0$) coercivity fails numerically; $s=2$ consistent. (§7.)
- A9 [proved, unaudited, modulo routine $C^3$ remainder bound] Smooth families of solutions through the ball whose first non-zero
  normalized Taylor coefficient is a spherical polynomial are flat at the ball; real-analytic ones are trivial. (§8.1.)
- A10 [proved, unaudited; numerical check] Tensor Funk identity $\int_{C_u}T(u,u)=C[\operatorname{div}\operatorname{div}T+\operatorname{tr}T]$ and the
  resulting closed form of $V_\varphi$ / equation (E). (§7, Lemma 7.1.)
- A11 [conditional, proof sketched] Lemma V ⟹ local rigidity for bodies of bounded frequency ($\|f\|_{C^m}\le A\|f\|_{C^3}$); V-quant$_s$
  ⟹ (Q-loc) in $C^m$-neighbourhoods of the ball. (§7, Thm 7.2; tame remainder bounds (T1)–(T3) not written out.)
