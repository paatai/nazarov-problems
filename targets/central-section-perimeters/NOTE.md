COORDINATOR STATUS (2026-12-09 07:28 PT): VERIFIED (hostile A + blind A): Theorem A (C²-local uniqueness, stability) and Corollary A.1 (constant perimeter + C²-near ⟹ ball), C² families trivial, Lemma X, Theorem B (convex or C¹ bodies of revolution; C¹ case known, HNRZ), Theorem C (non-convex counterexamples). N114 PARTIAL; N115 PARTIAL (modest) by Theorem A. Open: Hausdorff-local convex case.
STATUS (2026-12-09, constructor A first pass complete; nothing audited): N114 remains OPEN (literature checked December 2026), and in
particular OPEN in Hausdorff neighbourhoods of the ball.
- New, unaudited: the ball is rigid in an explicit $C^2$ neighbourhood (Theorem A, which also gives $C^2$-local uniqueness and stability).
- New, unaudited: bodies of revolution have a zone-local proof needing only $C^1$, or convexity with no smoothness (Theorem B). So there is no
  non-ball solution of (Q) among bodies of revolution.
- New, unaudited: without convexity non-ball solutions exist. Non-convex Lipschitz star bodies of revolution, arbitrarily Hausdorff-close to the
  ball, have constant section perimeters (Theorem C). So any proof of (Q) or (Q-loc-H) must use convexity.
- Smallest missing lemma: an a priori curvature bound for convex bodies (ML, `constructor_A.md` §6).
See §6 for the ledger.

# Target central-section-perimeters — Gardner's Problem 7.6, existence version (N114)

Curated by Paata Ivanisvili

Claim tags: [proved] (pointer to a written proof; "unaudited" until `AUDIT.md` has a hostile audit and a blind reconstruction, both VALID),
[conditional on X], [numerical] (evidence only), [failed], [open].

## 1. Source (verbatim, with locations)
- R. J. Gardner, *Geometric Tomography*, 2nd ed., Encyclopedia Math. Appl. 58, Cambridge Univ. Press, 2006, **Problem 7.6, p. 289**
  (Problem 7.5, p. 258 in the 1st ed., 1995, as stated in Yaskin 2010, §1). Uniqueness form: are two origin-symmetric convex bodies in
  $\mathbb R^3$ whose sections by every plane through $o$ have equal perimeters equal? The existence form (N114) is the special case where one
  body is a ball.
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin (ANRY23), *Analysis and geometry near the unit ball: proofs, counterexamples, and open
  questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter, 2023, 445–468, DOI 10.1515/9783110775389-011 (local text
  `data/pdf/P137.txt`, preprint pages), §7, p. 22: "Problem 3. (Gardner [Ga, Problem 7.6]). Does there exist an origin-symmetric convex body
  $K\subset\mathbb R^3$ such that all perimeters of central sections of $K$ have the same length but $K$ is not a ball?" … "We do not know the
  answer to any of these questions even in a small neighborhood of the unit ball."
  **Topology of "small neighborhood":** ANRY23 §2 (p. 2): "The closeness of a convex body $K$ to the unit ball will be usually measured in the
  Hausdorff distance … $d(K,B)\le\varepsilon<1$ merely means that $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$." So the open local
  problem is the Hausdorff-local one.
- Problem files: `problems/N114-*/problem.tex` (this target), `problems/N115-*/problem.tex` (uniqueness counterpart, context only).
  Catalogue: `catalog/papers/P137.md` (P137-Q3, P137-Q4), `catalog/openness/D_convex.md`.

## 2. Definitions and precise statement
$K\subset\mathbb R^3$ an origin-symmetric star body with continuous radial function $\rho=\rho_K>0$ (even). $C_u=S^2\cap u^\perp$ (great
circle), $\tau$ its unit tangent, $\partial_\tau$ the derivative along $C_u$ at unit speed, $d\theta$ arc length. For $\rho$ Lipschitz on great
circles (in particular for convex $K$),
$$\mathrm{per}_K(u)=\int_{C_u}\sqrt{\rho^2+(\partial_\tau\rho)^2}\,d\theta\qquad(\text{length of }\partial(K\cap u^\perp)).$$
$Rf(u)=\int_{C_u}f$ (Funk transform, unnormalized, $R1=2\pi$; multiplier $2\pi P_k(0)$ on spherical harmonics $H_k$). Scaling:
$\mathrm{per}_{\lambda K}=\lambda\,\mathrm{per}_K$.
- **(Q)** Is there an origin-symmetric convex body $K\subset\mathbb R^3$, not a Euclidean ball (centred at $o$), with $\mathrm{per}_K$ constant on $S^2$?
- **(Q-loc-H)** Same, for $K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$, $\varepsilon$ small (open per ANRY23).
- **(Q-loc-$C^m$)** Same, for $K$ with $\|\rho_K/r-1\|_{C^m(S^2)}<\varepsilon$ for some $r>0$ (weaker; not addressed in the literature as far as we know).
- Variant **(Q-star)**: origin-symmetric star bodies with $C^1$ radial function (Rusu's and HNRZ's setting). With "Lipschitz" in place of $C^1$
  the answer is yes: non-ball examples exist (constructor A, Theorem C). With $C^1$ it is open in general and settled (no) for bodies of revolution.

## 3. Known results (exact hypotheses)
- **K1 (Funk; areas).** Origin-symmetric star bodies are determined by the areas of their central sections (Gardner 2006, Cor. 7.2.7); the
  spherical Radon (Funk) transform is injective on even continuous functions (Funk 1913; Minkowski for $n=3$; Helgason, as cited by Rusu 2008,
  Thm 9). Multipliers: $R|_{H_k}=2\pi P_k(0)$, $|P_k(0)|\asymp k^{-1/2}$ for even $k$, $0$ for odd $k$ (Funk–Hecke; Groemer 1996, §3.4).
- **K2 (bodies of revolution).** R. Howard, F. Nazarov, D. Ryabogin, A. Zvavitch, *Determining starlike bodies by the perimeters of their
  central sections*, preprint (unpublished; not found online): the uniqueness question has an affirmative answer for star bodies of
  revolution in $\mathbb R^3$ with $C^1$ radial functions (as reported in Ryabogin–Yaskin–Zvavitch 2013 survey, §3, and in Gardner's update
  V3.0, report on Problem 7.6). Consequence for (Q): no non-ball $C^1$ star body of revolution has constant section perimeters (compare with
  the ball of the same perimeter).
- **K3 (analytic families; Rusu).** A. Rusu, *Determining starlike bodies by their curvature integrals*, Ph.D. thesis, Univ. of South
  Carolina, 2008 (advisor R. Howard), Theorem 7 (= Theorem 16 of Ch. 1): if $\rho_t=1+\sum_{m\ge1}\rho_mt^m$ converges absolutely in
  $C^1(S^{n-1})$, each $K_t$ is origin-symmetric and $V_{k-1}(\partial K_t\cap P)=V_{k-1}(\partial B^n\cap P)$ for all $P\in G(n,k)$, then
  $\rho_t\equiv1$. Proof: Taylor-coefficient induction + injectivity of the Radon transform on even functions. Ch. 2 (Thm 10 / Thm 29):
  the same for "integral invariants of order two". Rusu, p. 2: "Unfortunately we have not been able to even settle this weaker conjecture
  [$K$ vs the ball] in full generality." Nothing on individual bodies near the ball.
- **K4 (polytopes; Yaskin).** V. Yaskin, *On perimeters of sections of convex polytopes*, J. Math. Anal. Appl. 371 (2010) 447–453,
  DOI 10.1016/j.jmaa.2010.05.050: origin-symmetric convex polytopes $P,Q\subset\mathbb R^n$, $n\ge3$, with $S(P\cap H)=S(Q\cap H)$ for all
  $H\in G(n,k)$, $2\le k\le n-1$, are equal ($S$ = boundary area). Method: $\xi\mapsto S(P\cap\xi^\perp)$ changes analytic formula when
  $\xi^\perp$ crosses a vertex. (Yaskin, §1: "it is not known whether the uniqueness holds if one of the bodies is the Euclidean ball.")
- **K5 (no symmetry; Ryabogin–Yaskin).** D. Ryabogin, V. Yaskin, *On counterexamples in questions of unique determination of convex bodies*,
  Proc. AMS 141 (2013) 2869–2874, DOI 10.1090/S0002-9939-2013-11539-X, arXiv:1201.0544, Theorem 2.4: there are non-congruent convex bodies
  $K,L\subset\mathbb R^n$ containing $o$ in their interiors with $V_i(K\cap H)=V_i(L\cap H)$ for all $H\in G(n,k)$, $1\le i\le k\le n-1$
  ($C^\infty_+$ bodies of revolution, or polytopes). Their bodies satisfy $\{\rho_K(\xi),\rho_K(-\xi)\}=\{\rho_L(\xi),\rho_L(-\xi)\}$, so they
  give no non-ball solution of (Q) (with $L$ a ball this forces $K=L$).
- **K6 (surveys / openness).** D. Ryabogin, V. Yaskin, A. Zvavitch, *Harmonic analysis and uniqueness questions in convex geometry*, Springer
  Proc. Math. Stat. 2013, 327–337, DOI 10.1007/978-1-4614-4565-4_26, Question 1 ($V_i$ of $k$-dimensional central sections; Gardner's problem
  is $n=3,k=2,i=1$). ANRY23 §7 Problems 3–4. R. J. Gardner, *Geometric Tomography, Second Edition: Corrections and Update*, Version 3.0
  (Sept. 14, 2026), report on Problem 7.6: "The problem as stated, in all its versions, is still open."
- **K6′ (star-body formulations).** Rusu's thesis (abstract and Ch. 1) states the conjecture for origin-symmetric starlike bodies with $C^1$
  boundary. An AIM workshop problem list (item 20, attributed to Gardner, as reproduced in an online problem archive, seen 2026-12-09) states it
  for "origin-symmetric star bodies" with no regularity condition. Constructor A's Theorem C answers the latter in the negative if Lipschitz
  radial functions are allowed. Gardner's convex formulation and the $C^1$ starlike one are unaffected.
- **K7 (related, different problems).** Busemann–Petty problem for surface areas of sections: H. König, A. Koldobsky, Adv. Math. 346 (2019)
  (maximal perimeter of sections of the cube); M. Stephen, *Maximal perimeters of polytope sections and origin-symmetry*, Discrete Comput.
  Geom. (2022), arXiv:1803.01506; *On a version of the slicing problem for the surface area of convex bodies*, Trans. AMS (2022),
  DOI 10.1090/tran/8666. None addresses (Q).
- Citing works checked (OpenAlex, 2026-12-09): Yaskin 2010 (4 citing works), Ryabogin–Yaskin 2013 (7, incl. two 2026 items); arXiv API
  searches on perimeters/intrinsic volumes/mean widths of central sections (no relevant hits). Nothing on (Q-loc-H) or (Q-loc-$C^m$).

## 4. Case split
(a) **Bodies of revolution:** excluded globally among $C^1$ star bodies (K2, unpublished). The problem reduces to a 1-D nonlinear
Volterra–Abel equation for the profile. Constructor A §7 solves it exactly by Abel inversion. It proves a zone-local version for $C^1$ profiles and for
all convex bodies of revolution without smoothness (A7), so (Q) is **settled (no) for bodies of revolution**. It also shows that for Lipschitz
non-convex star bodies of revolution the answer flips: non-ball solutions exist, arbitrarily close to $B$ (A7'', Theorem C).
(b) **Polytopes:** uniqueness among polytopes is K4; a polytope with constant $\mathrm{per}$ should be excluded by Yaskin's vertex-crossing
argument with $Q$ replaced by a ball (only real-analyticity of $\mathrm{per}_Q$ near $\xi_0$ is used) — not stated in the literature (A9).
(c) **Near the ball, smooth topologies:** real-analytic families are rigid (K3). For individual bodies, constructor A proves rigidity in the explicit
$C^2$-neighbourhood $\lVert\rho/r-1\rVert_{C^2}\le0.09$ (A5). This implies that every $C^2$-continuous family through the ball is trivial (A2).
(d) **Near the ball in the Hausdorff metric (ANRY's local question):** open for convex bodies, false for star bodies (Theorem C). Between $C^2$
and Hausdorff the linearized weight $\rho\kappa$ (curvature of the sections) is no longer close to $1$. See the missing estimate (ML) in A6, which
must use convexity.
(e) **No symmetry:** Gardner's uniqueness question fails (K5); the existence question without symmetry is a different problem (odd
perturbations are invisible to the linearization) and is not treated here.
(f) **General bodies far from the ball:** open; numerics in finite harmonic spaces (A8).

## 5. Forbidden / false routes
- "The derivative loss defeats perturbation theory in $C^m$": **false.** After integrating by parts along each great circle, the nonlinearity is
  a *weighted* X-ray transform of $f$ itself, $N(f)(u)=\int_{C_u}m\,f$, with a weight $m$ depending on $(f,\partial_\tau f,\partial_\tau^2f)$; the
  X-ray transform on the unit tangent bundle gains $1/2$ derivative on functions with one bounded fibre derivative (A4). The genuine obstacle
  is curvature control, not derivatives of $f$.
- Taylor-coefficient induction alone does not reach individual bodies: it gives flatness of $C^\infty$ families, not triviality (A2).
- Hausdorff-local perturbation theory: if $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ then $|\nabla\log\rho|\lesssim\sqrt\varepsilon$ only, so
  $N(f)\sim\int(\partial_\tau f)^2$ is of the same size $\varepsilon$ as $Rf$: no small parameter. Corrugations of frequency $k$ and amplitude
  $k^{-2}$ (Hausdorff distance $k^{-2}$, slopes $k^{-1}$, curvature deviation $O(1)$) balance linear and nonlinear terms (constructor A §6).
- Sectionwise isoperimetric inequality + Funk-type averaging: $\mathrm{per}^2\ge4\pi\,\mathrm{area}(K\cap u^\perp)$, $R\rho\le\mathrm{per}\le Rh_K$ give
  $R(\rho^2)\le c^2/2\pi$, $R\rho\le c\le Rh_K$: all consistent with the ball, no contradiction (constructor A §9). Adding Busemann's intersection
  inequality does not help: it also bounds section areas from above and is sharp at the ball, and a contradiction would need a reverse inequality.
- Crofton average: $\int_{S^2}\mathrm{per}_K=2\int_{\{\ell\cap K\ne\emptyset\}}\mathrm{dist}(o,\ell)^{-1}d\ell$ (lines in $\mathbb R^3$) is Cauchy's formula
  in disguise; no extremal property found (constructor A §9).
- Energy arguments: $\langle Rf,f\rangle=\sum_k2\pi P_k(0)\lVert f_k\rVert^2$ is indefinite ($\mathrm{sgn}\,P_k(0)=(-1)^{k/2}$). One must invert $R$ (half-derivative
  gain), not test against $f$ (constructor A §9).
- Positivity alone: convexity makes the gauge-path weight $\tilde W\ge0$, in fact $\tilde W\ge\frac12(1-C\varepsilon)$ (constructor A, Remark 1.5 and Lemma 6.1). But
  weighted Radon transforms with smooth positive weights can be non-injective (J. Boman, J. Anal. Math. 61 (1993) 395–401). Any Hausdorff-local proof
  must use the geometric form of the weight.

## 6. Claims ledger (constructor A, first pass; proofs in `constructor_A.md`; all unaudited)

| # | Claim (short) | Tag | Novelty | Where |
|---|---|---|---|---|
| A1 | $\mathrm{per}=2\pi+Rf+N(f)$, $N\ge0$; $N(f)=\int_{C_u}m(f,f_t,f_{tt})f$; first variation $\int\rho\kappa h$; $N_2=C[\lvert\nabla f\rvert^2-\det\nabla^2f]$ | [proved] + [numerical] | first variation classical; rest NEW AS FAR AS WE CAN TELL (elementary) | §1 |
| A2 | Analytic families trivial; $C^\infty$ families flat; $C^2$-continuous families trivial | [proved] | analytic KNOWN (Rusu 2008, Thm 7); $C^2$ families NEW AS FAR AS WE CAN TELL | §4 |
| A3 | Finite-dimensional theorem in $E_L$, radius $0.04/((L^2+1)\sqrt{d_L})$; convexity automatic there | [proved] | NEW AS FAR AS WE CAN TELL (corollary of A5) | §5 |
| A4 | Lemma X: $\lVert IF\rVert_{H^{1/2}}\le14.57\lVert(1+\lvert D_\psi\rvert)F\rVert_{L^2(SS^2)}$; multipliers $\lvert d^l_{q0}(\pi/2)\rvert^2=\beta_a\beta_b$ | [proved] + [numerical] | multipliers standard; estimate NEW AS FAR AS WE CAN TELL | §2 |
| A5 | Theorem A: $C^2$-local uniqueness with stability ($\lVert\nabla\rho_i\rVert,\lVert\nabla^2\rho_i\rVert\le0.1\min\rho$). Corollary: $\lVert\rho/r-1\rVert_{C^2}\le0.09$ and constant perimeters imply $K=rB$; convexity not assumed | [proved, unaudited] | NEW AS FAR AS WE CAN TELL | §3 |
| A6 | Hausdorff-local (Q-loc-H) | [open]; solved inside every $C^{2,\alpha}$-bounded class (Cor. A.3, [proved, unaudited], NEW AS FAR AS WE CAN TELL). Lemma 6.1 [proved]: convexity gives the gauge-path weight $\tilde W\ge\frac12(1-C\varepsilon)$ with circle averages $\le1+C\varepsilon$. Prop. 6.2 [proved, unaudited]: infinitesimal rigidity at any body implies $C^2$-local rigidity there | missing estimate (ML): a priori $\lVert\nabla^2\rho_K\rVert_\infty\le\omega(\varepsilon)$ for constant-perimeter convex $K$ with $d_H(K,B)\le\varepsilon$, implied by any uniform $C^{2,\alpha}$ bound; (ML) and A5 imply (Q-loc-H) | §6 |
| A7 | Theorem B: bodies of revolution, zone-local, for $C^1$ profiles or Lipschitz profiles with $zR'\ge-(2-c)R$ (all convex bodies of revolution, no smoothness): perimeter $2\pi R(0)$ for all planes within angle $\arcsin s_1$ of the equator implies $R\equiv R(0)$ on $\lvert z\rvert<s_1$; exact Abel identity | [proved, unaudited] + [numerical] | $C^1$ global KNOWN (HNRZ, unpublished); non-smooth convex case, zone-local form and proof NEW AS FAR AS WE CAN TELL | §7 |
| A7'' | Theorem C: for each $z_*\in(0,1)$ and small $\varepsilon$, a non-convex origin-symmetric Lipschitz star body of revolution, not a ball, with all central section perimeters $2\pi$ and $(1-C\varepsilon)B\subset K_\varepsilon\subset(1+C\varepsilon)B$ (sphere near the equator, a fold with two corner circles above). (Q-loc-H) is false for star bodies; $C^1$ or convexity is needed in A7 | [proved, unaudited] + [numerical] | NEW AS FAR AS WE CAN TELL | §7 |
| A7' | Theorem B′: zone-local uniqueness among $C^1$ bodies of revolution with $(zR_1)'\ne0$ (e.g. strictly convex) | [proved, unaudited] | statement KNOWN in stronger form (HNRZ, unpublished); proof NEW AS FAR AS WE CAN TELL | §7.4 |
| A8 | Numerics: bilinear estimate needs $C^2$; stability ratio 0.16–0.20; convex search in $E_L$, $L\le16$, finds no near-solution (ratio $\ge0.79$); (ML-X) operator uniformly injective (ratio $\ge0.61$) at corrugated convex bodies | [numerical] | — | §10 |
| A9 | No origin-symmetric convex polytope has constant section perimeters | [conditional on Yaskin's Case 1 using only analyticity of $S(Q\cap\xi^\perp)$] | not stated in the literature as far as we can tell | §8 |
| A10 | Energy identity, sign of $N$, isoperimetry with Funk, Busemann's intersection inequality, Crofton, Taylor induction alone, positivity of weights alone (Boman 1993) | [failed] | — | §9 |

**Smallest missing lemma (for (Q-loc-H)).** (ML): there are $\varepsilon_1>0$ and $\omega(\varepsilon)\to0$ such that every origin-symmetric convex
$K$ with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ ($\varepsilon\le\varepsilon_1$) and constant $\mathrm{per}_K$ satisfies $\lVert\nabla^2\rho_K\rVert_{L^\infty}\le\omega(\varepsilon)$.
- It is implied by any uniform $C^{2,\alpha}$ bound for such bodies, i.e. by a regularity theorem for $\mathrm{per}_K\equiv c$.
- It must use convexity: it fails for star bodies (Theorem C).
- An alternative analytic target is a weighted X-ray inequality for the gauge-path weight, which is bounded below by $\frac12$ and has circle averages
  close to $1$, but has no pointwise upper bound (`constructor_A.md` §6, (ML-X) and Lemma 6.1).
