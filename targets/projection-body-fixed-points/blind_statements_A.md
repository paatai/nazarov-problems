# Blind statements A — projection-body-fixed-points (N108), first pass

Level 1: hypotheses and conclusions only. Reconstruct complete proofs independently, without reading `constructor_A.md`, `code_A/` or any audit
of them. You may read `NOTE.md` §1–§3 and cite classical facts with exact references (Schneider, *Convex Bodies: the Brunn–Minkowski Theory*,
2nd ed.: zonoids and generating measures, the formula $h_{\Pi K}(u)=\frac12\int|\langle u,v\rangle|\,dS_K(v)$, mixed volumes, Minkowski's inequality,
Petty's/Schneider's class reduction $V(K[d-1],\Pi^2K)=|\Pi K|$; Gardner, *Geometric Tomography*; Weil 1971; matroid theory, e.g. Greene's
hyperplane theorem; Sylvester–Gallai).

**Setting.** $d\ge3$ unless stated. $\Pi K$ = projection body, $h_{\Pi K}(u)=\mathrm{vol}_{d-1}(K|u^\perp)$. (FP): $\Pi K=TK$ for some $T\in GL(d)$. (P2): $\Pi^2K=cK$, $c>0$.
Every solution of (FP) or (P2) is an origin-symmetric zonoid $Z(\mu)$, $h_{Z(\mu)}(u)=\int_{S^{d-1}}|\langle u,v\rangle|\,d\mu(v)$, $\mu$ even.

**R1 ((FP) implies (P2)).** If $\Pi K=TK$ for some $T\in GL(d)$, then $\Pi^2K=\frac{|\Pi K|}{|K|}K$.

**R2 (products).** For convex bodies $K_i\subset\mathbb R^{d_i}$, $\Pi(K_1\times K_2)=|K_2|\,\Pi K_1\times|K_1|\,\Pi K_2$ (with the natural conventions when $d_i=1$). Hence
every linear image of a product of segments, planar centrally symmetric convex bodies and Euclidean balls solves (FP), and solves (P2) with
$c=|\Pi K|/|K|$. In particular, for planar symmetric $C$: $\Pi(C\times[-h,h])=(4hR_{90}C)\times[-|C|,|C|]$ ($R_{90}$ the rotation by $90^\circ$).

**R3 (zonotopes; Weil).** For a full-dimensional zonotope $Z\subset\mathbb R^d$ ($d\ge2$) the following are equivalent: (a) (FP); (b) (P2); (c) $Z$ is a linear
image of a product of segments and planar centrally symmetric polygons. Give a proof (any method).

**R4 (exclusions in $\mathbb R^3$).** Let $Z\ne\{0\}$ be a zonoid in $\mathbb R^3$ whose generating measure is diffuse (charges no great circle; then $Z$ is
strictly convex), $C$ a strictly convex centrally symmetric planar convex body, and $I$ a non-degenerate centred segment. None of $Z+C$, $Z+I$,
$Z+C+I$ (any relative position of $C$ and $I$) satisfies (P2); hence none satisfies (FP).

**R5 (bodies of revolution in $\mathbb R^3$).** If a body of revolution $K\subset\mathbb R^3$ satisfies (P2) or (FP), then $K$ is a linear image of the cylinder
$B^2\times[-1,1]$ or $K$ is strictly convex. Moreover, if such $K$ is not an ellipsoid and satisfies (FP), $T$ may be taken of the form $\mathrm{diag}(a,a,b)$.

**R6 (non-strictly-convex fixed points in $\mathbb R^3$; optional, hardest).** Let $K=Z(\mu)\subset\mathbb R^3$ satisfy (FP), where $\mu$ has finitely many atoms. Then
$K$ is strictly convex, or a linear image of a prism $C\times I$ ($C$ planar symmetric), or $\mu$ has a nonzero diffuse part together with $n\ge1$ atoms and
exactly $n$ great circles carrying continuous mass, in one of a few explicit incidence configurations (one atom and one circle; $n$ collinear atoms with
all circles through one of them; a near-pencil). State precisely what you can prove.

**R7 (linearization at the cylinder; optional).** For $K_\varepsilon=B^2\times[-1,1]+\varepsilon Z(m)$ with $m$ a diffuse rotation-invariant measure, the first-order
diffuse part of the generating measure of $T_0^{-1}\Pi K_\varepsilon$ ($T_0=\mathrm{diag}(4,4,\pi)$) is $\varepsilon Lm$ for a positive operator $L$ whose spectral
radius satisfies $\sqrt2\le r(L)\le\pi/2$ (so the cylinder repels small strictly convex summands).

For each Ri report: proved (with your proof), false (with a counterexample), or not reconstructed; state any extra hypothesis and check every
constant. Priority if time is short: R1, R2, R4, R5, R3, then R6, R7.
