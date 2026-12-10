STATUS (2026-12-10 04:35 PT): fifth pass VERIFIED (hostile E + blind E + blind E2 for R3): uniform local rigidity in C³ — K^D = λK, D ∈ (7/18, ½), ‖h_AK − 1‖_C³ < 1.87·10⁻⁹ ⟹ ellipse, uniformly in D; the tame estimate prob:tame holds. N123 PARTIAL (stronger); open: uniform C² rigidity, global case. See AUDIT.md.

STATUS (2026-12-09 10:33 PT): fourth pass VERIFIED as incremental (hostile D + blind D): explicit C³/C² rigidity with neighbourhoods ∝ (½−D), (½−D)² (qualitatively known at fixed D, ANRSY); chord identities; sharp order λ; obstruction. Not added to the paper. N123 PARTIAL (stronger); uniform C^m, m < 4, open.
STATUS (2026-12-08 19:17 PT): VERIFIED (hostile + blind), three passes: Theorem 9 and Corollary 10 (first pass); Theorem B, uniform local rigidity in C⁹ for D ∈ (23/50, ½) (second pass); Theorem C4, uniform local rigidity in C⁴ with explicit γ = 3.8·10⁻⁷ for D ∈ (7/18, ½), with the new Proposition C′ (third pass; AUDIT.md). N123 PARTIAL; open: the global symmetric case for a single D, m < 4, non-smooth Radon limits.
Earlier status line: STATUS (2026-12-08 07:48 PT): VERIFIED (hostile + blind): Theorem 9 (C² limits of symmetric solutions with D → 1/2 are ellipses) and Corollary 10 (the continuation route from non-elliptic Radon bodies fails in C²). N123 PARTIAL; open: global symmetric case for a single D, Lemma L*, non-smooth Radon limits.

# Target flotation-homothety — restricted homothety conjecture, origin-symmetric planar case near D = 1/2 (P144-Q1 / N123)

Status: literature verdict STILL OPEN (`catalog/openness/D_convex.md`, block "P144-Q1", lines 445–467). Note written 2026-12-08.
Claim tags: [proved] (pointer to a written proof; "unaudited" until AUDIT.md has a hostile audit and a blind reconstruction, both VALID),
[conditional on X], [numerical] (evidence only), [failed].

## 1. Source (verbatim, with locations)
M. A. Alfonseca, F. Nazarov, D. Ryabogin, A. Stancu, V. Yaskin (ANRSY), *Two results on the homothety conjecture for convex bodies of
flotation on the plane*, Rev. Un. Mat. Argentina 69 (2026), no. 1, 93–108, DOI 10.33044/revuma.5089 (open access). Local text:
`data/pdf/P144.txt` (journal), `data/pdf/P144_preprint.txt`. Page numbers are journal pages. No TeX in `data/src/P144/`.

- Definitions, p. 93: "If $0<D<1$, then for every $\theta\in\mathbb R$, there is a unique $t(\theta)$ such that
  $\mathrm{vol}_2(W^+(\theta,t(\theta))\cap K)=D\,\mathrm{vol}_2(K)$. The corresponding convex body of flotation $K^D$ is defined as
  $K^D=\bigcap_{\theta\in\mathbb R}W^-(\theta,t(\theta))$. Note that $K^D=\emptyset$ for all $D\in(\frac12,1)$." Here
  $W^\pm(\theta,t)=\{x:\pm(\langle x,e(\theta)\rangle-t)\ge0\}$, $e(\theta)=(\cos\theta,\sin\theta)$; p. 94: "We obviously have
  $K_\delta=K^D$ for $\delta=D\,\mathrm{vol}_2(K)$."
- The conjecture and the restricted versions, p. 94: "The homothety conjecture in $\mathbb R^2$ says that if a convex body is homothetic
  to one of its convex bodies of flotation, then it is an ellipse. To the best of our knowledge, the question was first raised in 1994
  (see [5]). The homothety condition means that $K^D=\lambda K$ for some $D\in(0,1)$, $\lambda>0$. While the full homothety conjecture
  looks too strong to be true (we will show that it is actually false in $\mathbb R^2$), one can also consider various restricted
  versions of it, imposing additional assumptions on $K$, $D$, and/or $\lambda$."
- Theorem 1.1, p. 94: "For every compact interval $I\subset(0,\frac12)$, there exists $\gamma>0$ such that if $K^D=\lambda K$ for some
  $D\in I$ and $\lambda>0$, $K\subset\mathbb R^2$ is origin-symmetric, and $(1-\gamma)B\subset K\subset(1+\gamma)B$, then $K$ is an
  ellipse." Remark after it (p. 94): $D$ may be replaced by $\lambda$ in a compact $J\subset(0,1)$; closeness may be measured in
  Banach–Mazur distance.
- Theorem 1.2, p. 94: "The equation $K^D=\lambda K$ has infinitely many affinely non-equivalent asymmetric convex solutions
  $K\subset\mathbb R^2$. Moreover, these solutions can be chosen as small perturbations of the unit disk with the corresponding densities
  $D$ and homothety coefficients $\lambda$ accumulating at $\frac12$ and $0$, respectively."
- Proof of Thm 1.1, p. 101, (3.1): the symmetric linearization at the disc is the multiplier $\mu_k(\alpha)=\cos\alpha-\frac{\sin k\alpha}{k\sin\alpha}$
  on even $k$, with "$c(\alpha)=\min_{k\ge4,\ k\ \mathrm{even}}\bigl(\cos\alpha-\frac{\sin(k\alpha)}{k\sin\alpha}\bigr)^2>0$"; here $\lambda\approx\cos\alpha$,
  $\delta(\alpha)=\alpha-\sin\alpha\cos\alpha$. As $\alpha\to\frac\pi2$ ($D\to\frac12$), $c(\alpha)\to0$ (see §6).
- Openness block (`catalog/openness/D_convex.md`, P144-Q1): "If an origin-symmetric planar convex body K satisfies K^D = λK for some
  D ∈ (0, 1/2) and λ > 0, with no closeness to the disc assumed, must K be an ellipse?" Suggested angle (same block): "for symmetric K, the
  rescaled K^D tends, as D → 1/2, to a multiple of the polar intersection body (Zawalski's limiting case), so the limit equation is the
  planar fifth Busemann–Petty problem. Its non-elliptic Radon-curve solutions may continue to symmetric counterexamples for D near 1/2,
  which ANRSY's local theorem does not exclude."

## 2. Definitions and normalizations
- *Body*, $W^\pm$, $t(\theta)$, $K^D$, $K_\delta$ as in §1. $D\in(0,\frac12)$ is the **area fraction** of the cut-off cap; $\delta=D|K|$
  the cut-off area; $|\cdot|=\mathrm{vol}_2$. Scaling: $(sK)_{s^2\delta}=sK_\delta$; affine bijections: $(AK)^D=A(K^D)$.
- *Origin-symmetric*: $K=-K$. Then $t(\theta+\pi)=t(\theta)$, $K^D=-K^D$, and the half-planes through $0$ cut area $|K|/2$.
- $h_K(\theta)=\max_{x\in K}\langle x,e(\theta)\rangle$ (support function), $\rho_K(\varphi)=\max\{r:re(\varphi)\in K\}$ (radial function),
  chord function $\ell_K(\theta,u)=\mathrm{vol}_1(K\cap\{\langle x,e(\theta)\rangle=u\})$, cap area $A_K(\theta,t)=|K\cap W^+(\theta,t)|$.
  For symmetric $K$: $\ell_K(\theta,0)=2\rho_K(\theta+\frac\pi2)$ and $\ell_K(\theta,-u)=\ell_K(\theta,u)$.
- *Homothety relation*: $K^D=\lambda K$ with $D\in(0,\frac12)$, $\lambda>0$. For the disc: $\lambda=\cos\alpha$, $D=\delta(\alpha)/\pi$,
  $\delta(\alpha)=\alpha-\sin\alpha\cos\alpha$; $D\to\frac12\iff\lambda\to0$.
- *Limit functional* (fifth Busemann–Petty, planar): $\Phi_0(K)(\theta)=h_K(\theta)\rho_K(\theta+\frac\pi2)=\frac12h_K(\theta)\,\mathrm{vol}_1(K\cap e(\theta)^\perp)$.
  In the plane the intersection body of a symmetric $K$ is $IK=2R_{\pi/2}K$, and the polar intersection body is $(IK)^\circ=\frac12R_{\pi/2}K^\circ$.
- *Radon body*: origin-symmetric convex $K$ with $\Phi_0(K)\equiv c$ (equivalently $R_{\pi/2}K=c\,K^\circ$; its boundary is a Radon curve;
  Birkhoff orthogonality in the norm of $K$ is symmetric). The class is $GL(2)$-invariant and infinite-dimensional (an arbitrary convex
  arc in one quadrant, completed by rotated polarity). Examples: ellipses; affine-regular hexagons; the curve made of an $\ell_p$ arc and an
  $\ell_q$ arc ($1/p+1/q=1$) in alternate quadrants ($C^1$, not $C^2$, for $p\ne2$); smooth (analytic) ones near the disc.
- *Centro-affine curvature* of a $C^2_+$ curve: $k(x)=\kappa(x)/h(x)^3$, $\kappa$ = curvature, $h(x)$ = distance from $0$ to the tangent at $x$;
  $SL(2)$-invariant, $k(Ax)=k(x)/\det(A)^2$ under $A\in GL(2)$; $k\equiv$ const $>0$ for a symmetric curve iff ellipse centred at $0$.
- For a Radon body, the *conjugate* $x^*$ of $x\in\partial K$ is the boundary point in the direction of the tangent at $x$ (oriented
  counterclockwise); $x^{**}=-x$. On normal angles: $\psi(\theta)$ = normal angle at $y(\theta)=\rho_K(\theta+\frac\pi2)e(\theta+\frac\pi2)$.

## 3. Known results (citations; exact hypotheses)
- Schütt–Werner, *Homothetic floating bodies*, Geom. Dedicata 49 (1994) 335–348: origin of the question; $K$ is an ellipsoid if $K_{\delta_k}$
  is homothetic to $K$ (common centre) along a sequence $\delta_k\to0$ (as stated in the verified project paper `paper/flotation-continuum/main.tex`, §1.1).
- Stancu, Bull. London Math. Soc. 38 (2006) 839–846: boundary of class $C^{\ge4}$ and $\delta$ sufficiently small ⟹ ellipsoid (same source).
- Werner–Ye, *On the homothety conjecture*, Indiana Univ. Math. J. 60 (2011) 1–20, Thm 4.1: every convex body, a single $\delta<\delta(K)$ ⟹ ellipsoid;
  also all $\delta$ for $\ell_p^n$ balls. (Not uniform in $K$; says nothing near $D=\frac12$.)
- ANRSY Thm 1.1 (symmetric, near the disc, $D$ in a compact $I\subset(0,\frac12)$; the neighbourhood $\gamma(I)$ is not uniform as $I\to\frac12$);
  ANRSY Thm 1.2 (asymmetric counterexamples near the disc, $D\to\frac12$, $\lambda\to0$, mechanism: odd $l=4k+1\ge5$).
- Project result N124 (`paper/flotation-continuum/`, verified, FINAL): the ANRSY asymmetric branch is a Lipschitz curve of pairwise affinely
  non-equivalent bodies. **Caution:** it concerns non-symmetric bodies with $D\approx0.4058$ ($l=5$); it is *not* a family of solutions
  of the $D\to\frac12$ limit problem and gives no symmetric solutions.
- FRSY (Fish–Ryabogin–Sun–Yaskin), arXiv:2610.10229 (as reported in the openness block, not re-read here): planar $K_\delta=\lambda(\delta)K$ for
  all $\delta$ in an interval ⟹ ellipse; for $n\ge3$, origin-symmetric smooth $K$ homothetic for all $\delta\in(\delta_0,|K|/2)$ ⟹ ellipsoid.
- Zawalski, arXiv:2507.11850 (2025): related characterizations of ellipses; the openness block attributes the $D\to\frac12$ limit to him
  (not re-read; the planar limit is reproved in `constructor_A.md` §2).
- Meyer–Reisner, Geom. Dedicata 37 (1991) 327–337 (to be checked by Literature): for origin-symmetric $K$ and $0<\delta<|K|/2$ every support
  line of $K_\delta$ cuts off exactly $\delta$ (convex = Dupin floating body).
- Busemann–Petty, Math. Scand. 4 (1956) 88–94, Problems 5 and 8; Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021) 107920 (P130):
  both hold near the ball for $n\ge3$; in the plane BP5 fails (Radon curves) while planar BP8 has only ellipses ("[P, Theorem 5.6]", Petty), as recorded in `CATALOG.md` (P130).
- Radon curves: J. Radon, Leipziger Ber. 68 (1916) 131–134; M. M. Day, Trans. AMS 62 (1947) 320–337; Martini–Swanepoel, *Antinorms and
  Radon curves*, Aequationes Math. 72 (2006) 110–138 (survey).

## 4. Precise statements to attack
- **(Q)** (global; open): origin-symmetric $K\subset\mathbb R^2$, $K^D=\lambda K$, $D\in(0,\frac12)$ ⟹ $K$ ellipse?
- **(Q−)** (counterexample near $\frac12$): there are $D_n\to\frac12$ and non-elliptic origin-symmetric $K_n$ with $K_n^{D_n}=\lambda_nK_n$.
  *Strong form (continuation):* for a smooth non-elliptic Radon body $K_0$ there are solutions $K_\lambda$, $\lambda\in(0,\lambda_0)$,
  with $K_\lambda\to K_0$ as $\lambda\to0$ (suggested angle).
- **(Q+w)** (rigidity of smooth limits): if $K_n$ are origin-symmetric, $K_n^{D_n}=\lambda_nK_n$, $D_n\to\frac12$, and $A_nK_n\to K_0$ in $C^2$
  (support functions) for some $A_n\in GL(2)$ with $K_0$ of class $C^2_+$, then $K_0$ is an ellipse.
- **(Q+loc)** (local rigidity uniform up to $\frac12$): there are $m,\gamma>0$ such that every origin-symmetric solution with $D\in[\frac14,\frac12)$
  whose normalized support function is $\gamma$-close in $C^m$ to an ellipse is an ellipse.
- **(Q+)** (rigidity near $\frac12$ in a regular class): for every $M$ there is $\varepsilon(M)>0$ such that every origin-symmetric solution with
  $D>\frac12-\varepsilon(M)$ whose normalized (John position) support function has $C^{2,\alpha}$-norm $\le M$ and curvature radius $\ge1/M$ is an
  ellipse. (Q+w) + (Q+loc) ⟹ (Q+) by compactness.

## 5. Case split
(a) $D$ in a compact subset of $(0,\frac12)$, $K$ near the disc: ANRSY Thm 1.1. (b) $D\to\frac12$, $C^2_+$ limits: (Q+w), constructor A.
(c) $D\to\frac12$, limits that are non-smooth Radon bodies (corners ↔ flat pieces at conjugate points; e.g. affine-regular hexagon, $\ell_p/\ell_q$
curves): open, the remaining room for (Q−). (d) $D\to\frac12$, solutions collapsing onto ellipses: needs (Q+loc). (e) $D$ bounded away from $\frac12$,
$K$ far from ellipses: global, out of reach of perturbation methods. (f) $D\to0$: Werner–Ye (non-uniform).

## 6. Forbidden / false routes
- Treating ANRSY's $\gamma(I)$ as uniform up to $D=\frac12$: their constant $c(\alpha)\to0$; on $k\equiv2\ (\mathrm{mod}\ 4)$, $k\ge6$, the multiplier is
  $\mu_k\approx\beta^3(k^2-4)/6$, $\beta=\frac\pi2-\alpha$, while $\mu_k\approx2\beta$ for $k\equiv0\ (4)$.
- A plain implicit function theorem at a Radon body in one fixed space: the limit map has infinite-dimensional kernel and cokernel, and the
  $\lambda^2$-correction is a second-order (curvature) operator — derivative loss.
- Using N124's continuum as limit solutions (it is asymmetric and at $D\approx0.41$).
- Using "cap areas at levels $\lambda h_K$ constant" for non-symmetric $K$ (needs symmetry: $t(\theta)$ is $\pi$-periodic only then).
- Confusing $K^D$ (area fraction) and $K_\delta$ (area) in scaling.

## 7. Claims ledger (constructor A, first pass; proofs in `constructor_A.md`)
- A1 [proved, unaudited; §1 Lemma 1] For origin-symmetric $K$ and $\lambda\in(0,1)$: if $A_K(\theta,\lambda h_K(\theta))\equiv\delta$ then $K_\delta=\lambda K$;
  for $C^1$ strictly convex $K$ this holds iff for every $\theta$ the chord $K\cap\{\langle x,e(\theta)\rangle=\lambda h_K(\theta)\}$ has midpoint $\lambda x(\theta)$.
- A2 [proved, unaudited; §2 Prop 2] $\Phi_\lambda(K):=\frac{|K|/2-A_K(\cdot,\lambda h_K)}{2\lambda}\to\Phi_0(K)$ uniformly (symmetric $K$), and Hausdorff limits of
  normalized symmetric solutions with $D_n\to\frac12$ are Radon bodies; $\frac12-D=\frac{2\lambda c}{|K|}(1+O(\lambda^2))$ at solutions near a Radon body.
- A3 [proved, unaudited; §3 Lemma 4] For $C^2_+$ symmetric $K$: $\Phi_\lambda=\Phi_0+\lambda^2\Psi_2+o(\lambda^2)$ uniformly, $\Psi_2(\theta)=-\frac{h^3(\theta)\kappa(y(\theta))}{6a(\theta)^3}$,
  $a$ = sine of the angle between the tangent at $y(\theta)$ and $0y(\theta)$; also $\Phi_\lambda'-\Phi_0'=O(\lambda^2)$. [numerical check: `code_A/check_expansion.py`]
- A4 [proved, unaudited; §4 Lemmas 5–7] On a $C^2_+$ Radon body: tangent at $y(\theta)$ $\parallel x(\theta)$; $\psi\circ\psi=\mathrm{id}+\pi$;
  $d\Phi_0[\delta h]=c(g+g\circ\psi)$, $g=\delta h/h$ (kernel = $\psi$-odd, range = $\psi$-even); $k(x)k(x^*)=c^{-4}$; $\Psi_2=-\frac{c^3}6k(x^*)$ at $\theta$.
  [numerical check to $10^{-9}$: `code_A/radon_newton.py`]
- A5 [proved, unaudited; §4 Lemma 8] Quadratic defect: for every $C^2_+$ symmetric $K$, $0\le\Phi_0(K)-\Phi_0(K)\circ\psi_K\le C_K|\Phi_0(K)'|^2$.
- A6 [proved, unaudited; §5 Theorem 9] **(Q+w) holds.** Consequently the continuation route to (Q−) from smooth non-elliptic Radon bodies **[failed]**:
  the order-$\lambda^2$ solvability condition is $k(x^*)=k(x)$, incompatible with $k(x)k(x^*)=c^{-4}$ unless $k$ is constant (ellipse).
- A7 [conditional on Lemma L* (§7)] (Q+loc), hence (Q+).
- A8 [numerical] Levenberg–Marquardt for $K^D=\lambda K$ ($\lambda=0.05,0.1$) started at a non-elliptic Radon body: see `constructor_A.md` §8.
