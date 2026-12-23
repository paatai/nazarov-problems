Curated by Paata Ivanisvili

# Hostile audit A: the body of buoyancy in the plane, and the short proof for the body of flotation

Written 21 December 2026, 17:04-17:29 PT. Audited files (md5, unchanged during the audit):

- (1) `constructor_A.md`: `a8c77384510dd26a5e66ea9bbc5e273a`
- (2) `short_proofs.tex`: `1b654dd600c61091fa7be7b687fe1cda`

Not opened: `blind_reconstruction_A.md`, `code_blind_A/`. Checks: `code_audit_A/`. Statements of the paper that (2) refers to (`thm:plane`, `thm:buoyplane`, `lem:eq`) were read in the draft `paper/flotation-homothety-symmetric/main.tex`.

## 0. Verdict table

| File | Statement | Verdict |
|---|---|---|
| (2) | Lemma `lem:notell` (forms on the boundary), Proposition `prop:open` | **VALID** (F1: one word) |
| (2) | Flotation: `K = -K` in the plane, `K_delta = lambda K` for one `delta` in `(0,\|K\|/2)` and some `lambda > 0` implies that `K` is an ellipse | **VALID WITH FIXES** (F2-F5: reasons and wording; no change of the argument) |
| (2) | Theorem 2, second proof: centroid 0, `B_delta(K) = lambda K` for one `delta` in `(0,\|K\|)` and some `lambda != 0` implies that `K` is an ellipse | **VALID WITH FIXES** (F6-F10: reasons and wording; F7 replaces a heuristic derivation of a correct formula by a proof) |
| (1) | Theorem 1 (`K = -K`), Lemmas 1-4 | **VALID** |
| (1) | Theorem 2 (centroid 0), Lemma 5, component argument | **VALID** (C5, C6: wording) |
| (1) | Corollary 3 (a), (b) | **VALID** |
| (1) | Statements on the literature | **THREE CORRECTIONS** (C1-C4): the "thesis" is a recorded lecture; the case `delta = \|K\|/2` was announced by Petty in 1955; Theorem 2 for `delta = \|K\|/2` and Corollary 3(a) are not new |

No step fails, and no gap was found. The two proofs of Theorem 2 share the integral identities and the test with affine functions (Lemma 5 in (1), Lemma `lem:nodeg` in (2)); they differ in the way a degenerate zero is produced and excluded. The second proof is shorter and should be the one in the paper: it needs no border position in `SL(2)` and no arcs of constancy.

**Novelty.** Flotation theorem: new as far as we can tell (audited separately in `targets/flotation-homothety-revolution/`). Theorems 1 and 2 and Corollary 3(b) for `delta != |K|/2`: NEW AS FAR AS WE CAN TELL. For `delta = |K|/2`: KNOWN (Section 5).

## 1. File (2), section "Quadratic forms on a symmetric curve"

* *Set-up.* `dX = e' dsigma` and (eq:fG) hold because `Q(X)` is a `C^1` function of the arc length; `sigma` has no atoms because `X` is continuous (strict convexity), and it is positive on intervals because `X` is injective (one normal at each boundary point). Correct.
* *Unimodal functions.* The definition contains the constants. `{f > c}` is an interval in `[m,m+pi]` that contains `M`, or it is empty, or it is everything. Limits: `(m_j,M_j)` lies in a compact set; monotonicity on `[m,M]` and on `[M,m+pi]` passes to the limit, first for interior points, then by continuity. If one of the two intervals degenerates, `f` is monotone on a period and hence constant. Correct.
* *(i).* If `f_Q = c != 0`, then `Q/c = 1` on `dK`, so `Q/c > 0` on every ray and `dK` is the ellipse `{Q/c = 1}`. Uses only that 0 is an interior point. Correct.
* *(ii), the dimension argument.* `Q -> f_Q` is injective and no nonzero constant is of the form `f_Q`, both by (i); so `dim V = 4`. A function in `V` that vanishes at all points is 0, so the evaluations span `V*`, and four of them form a basis; they belong to four different points. Prescribing `1,-1,1,-1` makes `{f_Q > c}` disconnected on the circle `R/pi Z`. `Q != 0`, because a constant cannot take both signs. Correct. (For an ellipse `dim V = 3`, and the argument does not apply, as it must.)
* *(iii), countability.* At most two elements of `S` for each interval with rational end points; the points `X(phi)`, `phi` in `J`, are infinitely many, and each line through 0 contains only two points of `dK`. Correct; the symmetry of `K` is not used, and neither is the assumption that `K` is not an ellipse.
* *Path without the countable set.* `S` is homeomorphic to the round sphere. Through two points there are uncountably many circular arcs that meet only at the ends; each point of `Z` lies on at most one of them. Correct. Density: no nonempty open subset of `S` is countable.
* *Proposition.* `Q_0` is in `U`: `<X(phi),e(0)>` runs strictly from `-h(0)` to `h(0)` on `[-pi,0]` and back on `[0,pi]`, so its square has one minimum (value 0) and one maximum in a period. Closedness of `{s : Q_s in U}` uses `Q_s` not in `Z` twice (not constant; strict monotonicity). The last step (density, limits, (ii)) is correct.

## 2. File (2), section "The body of flotation in the plane"

* *Lemma `lem:eq`* is quoted. I re-proved it for `n = 2`: with the ends `E_+- = c +- l e'` of the chord at the level `t`, `E_+' = (t''+t+l')e' - l e` and `E_-' = (t''+t-l')e' + l e`; hence `t''+t = -l dL/ds` at `s = t`, where `2L(s)` is the length of the chord with the normal `e` at the level `s`. For `K = -K` the function `L` is concave and even, and `t > 0`; so `t''+t >= 0` (smooth `K`; the general case by approximation). So `t` is the support function of `K_delta`; as `t` is `C^1`, `K_delta` is strictly convex, and its point with the normal `e` is `te+t'e' = c`.
* *Lemma `lem:normal`.* Points of `dK n (dK+v)` correspond to chords `[y-v,y]`; strict convexity of `K` makes the length strictly concave in the position, so there are at most two. Both ends of a chord with the midpoint `lambda p` belong to `dK n (dK+2 lambda p)`. Correct. Uses `K = -K` and `lambda != 0`.
* *Numbers `alpha_+-`.* The statement `phi-pi < alpha_- < phi < alpha_+ < phi+pi` is correct but was given without a reason: `det(X,E_+-) = +-l <X,e> = +-lh`. (F2)
* *`alpha_+ - alpha_- < pi`.* The arc over `[alpha_-,alpha_+]` contains `X(phi)`, so it is the part of `dK` above the chord; `-E_-` is at the level `-lambda h < lambda h`. Correct; uses `lambda > 0`.
* *Monotonicity.* `p = E_-(phi)` is outside `lambda K`, since `lambda < 1`; the line through `p` with the direction `e'(phi)` is the support line with `lambda K` on its left, and there is only one such line. So `p` determines `phi` mod `2 pi`; with `alpha_-(phi+pi) = alpha_-(phi)+pi` this gives injectivity on `R` (F3). Correct.
* *Identity (eq:main).* `Q(E_+)-Q(E_-) = Q(2l e', 2 lambda X)`. Correct.
* *Step 1, cases (I) and (II).* A strictly unimodal function takes equal values at two different points of `R/pi Z` only if they lie in the two open arcs `(m,M)`, `(M,m+pi)`. If `alpha_-` is in `(m,M)`, then `alpha_+` is in `(m,M+pi)`, hence in `(M,m+pi)`: case (I). If `alpha_-` is in `(M-pi,m)`, then `alpha_+` is in `(M-pi,m+pi)`, hence in `(m,M)`: case (II). The sets of `phi` with (I) or (II) are open intervals (preimages of intervals under increasing functions), and `f(alpha_+)-f(alpha_-)` is strictly decreasing or increasing there. So there is at most one zero of each kind, and it is a sign change. Correct.
* *Step 2.* Correct. The point of the step is that `alpha_-(phi_i)` and `alpha_+(phi_i)` are not critical points of `f`.
* *Step 3, openness.* `G_{Q'}` is close to `G_Q` in `C`, so its sign is known outside `U_1 u U_2`, at the ends of `U_1`, `U_2` and on the four images; in `U_1` and `U_2` the zero is unique by monotonicity, not by a derivative. Correct. The intervals must be disjoint modulo `pi`, not only disjoint. (F4)
* *Where the hypotheses are used.* `K = -K`: Lemma `lem:eq`, Lemma `lem:normal`, the period `pi` of `f_Q` (`f_{Q_0}` has only one maximum, and a strictly unimodal function takes a value at most twice). `lambda > 0`: Lemma `lem:normal`, (eq:main), `alpha_+ - alpha_- < pi`. (F5)
* *Does it prove too much?* No. (a) `K` not symmetric: `f_Q` has the period `2 pi`, already `Q_0` has two maxima; a value can be taken four times, so `alpha_-` and `alpha_+` can lie on two arcs on which `f_Q` increases, `f(alpha_+)-f(alpha_-)` is not monotone, and Step 1 breaks down. This is where the solutions of [ANRSY26, Theorem 1.2] live: near the disc the mode `k` is in the kernel if `tan(k gamma) = k tan(gamma)`, for instance `k = 5`, `delta/|K| = 0.4058`, and my search program finds approximations of such bodies (Section 4). (b) `lambda = 0`: (eq:main) reads `0 = 0` and `alpha_+ - alpha_- = pi`; nothing follows, in agreement with the Radon curves. (c) No step is uniform as `lambda -> 0`, and none needs to be; the hypothesis is one fixed `lambda > 0`.

## 3. File (2), section "The body of buoyancy in the plane"

* *Complementary caps.* `t_{|K|-delta}(phi+pi) = -t_delta(phi)`, `delta g(phi)+(|K|-delta)g^*(phi+pi) = 0`. So `delta B_delta(K) = -(|K|-delta)B_{|K|-delta}(K)`; the sign is correct, and `lambda` changes its sign. Correct. (F6)
* *Lemma `lem:cap`.* The formulas are correct for every convex body and every continuous `F`: a point with the coordinate `tau` enters with the speed `d/dphi <y,e(phi)> = tau`. The text gives only this heuristic reason, and it uses the continuity of `c` and `l` before `t` is known to be continuous. A full proof (polar coordinates with the centre at the intersection of two lines) is in F7.
* *(eq:Xg).* `delta g' = int(c+ue')u du = (2/3)l^3 e'`. `<g,e>' = <g,e'>`, so `lambda h' = <g,e'>` and `lambda X = g`. `r = 2l^3/(3 lambda delta)`. Correct. The injectivity of `X` needs `X' != 0`. (F8)
* *Identity 1.* `2 lambda delta G_Q = int_C 2Q(y,e')dy = oint Q<n,e'>ds`; the chord has the normal `-e`; on `dK`, `<n,e'(phi)>ds = -d<y,e(phi)>` (for `n = e(psi)`: `sin(psi-phi)` against `<e'(psi),e(phi)> = -sin(psi-phi)`); the boundary term `Qw` vanishes at both ends. Correct.
* *Identity 2.* `d/dphi (<y,e(phi)>-t(phi)) = <y,e'>-<c,e'> = v`. The two end points form a null set for `|dQ| = 2r|G_Q|dphi`. Correct.
* *Closed curve.* `int L dQ = int_K 2Q(y,e')dy = 0` for `L = <y,e(phi)>`; this is the only place, apart from `lambda > 0` and `0 in int K`, where the centroid is used. Correct.
* *Sign test (disc, `Q = y_1^2`, half-angle `gamma`).* `2 lambda delta G_Q = -(4/3)sin^3(gamma) sin(phi)cos(phi) = int_A w dQ` and `2 lambda delta G_Q' = -(4/3)sin^3(gamma)cos(2 phi) = int_A v dQ`. Both signs agree. Numerically, for six random non-symmetric bodies, both identities hold with errors `4e-10` and `4e-6` (the second one with a difference quotient).
* *Lemma `lem:nodeg`.* Checked for all positions of the nodes. `A` without a node: `w > 0`, `dQ` of one sign. `A` with one node `p`: the line through `c` and `p` leaves `K` in `A^*`, because `w(c) = 0 < w(p)`; so `L` changes its sign on `A` only at `p`. The same on `A^*` with `w < 0`. A node at an end point of `A` belongs to neither arc, and then one of the two arcs has at most one node; so this case is excluded as well. With two nodes in each arc: `L(c)` is the mean of the values at the ends of `A`, which are negative; `L dQ > 0` on the three parts of `A`; so `int_A dQ < 0`. On `A^*` the sign pattern is the same (increasing from `p_3` to `p_4`, decreasing outside), so `int_{A^*} dQ < 0`. The sum is 0. Correct. The strict inequalities use that `Q` is constant on no arc.
* *Step 1.* `Q_0`: `<X,e(0)>` is strictly monotone on `(0,pi)` and on `(pi,2 pi)` with values of both signs at the ends; so there is one simple zero in each interval, and `sin` gives two more simple zeros at which `<X,e(0)> != 0`. `N` is open by `C^1`-stability. Limits have at most four sign changes; by the lemma all zeros are simple; then the number is stable, so it is four. Correct. (F9: the number of sign changes should be defined.)
* *Step 2.* `G_Q = hb+h'd`, `G_Q' = rd-ha-h'b`; the solution space is a line for every `phi` (if `d = 0`, then `b = 0` and `a = 0`), and `Q^phi` is continuous because `h, h', r` are. A continuous map of a connected space into a countable metric space is constant. Correct.
* *Hidden use of symmetry?* None. Only Lemma `lem:notell`(i), (iii) and the path are used from the first section, not (ii) and not unimodality. (F10)
* *Remark (optional).* The proof is direct: `Z` is countable for every `K`, also for an ellipse, so "Suppose that `K` is not an ellipse" is not needed before Step 2.

## 4. Tests against known examples, the linearization, and numerics

* *Linearization at the disc for non-symmetric perturbations.* Let `h = 1+eps cos(k phi)`, half-angle `gamma` in `(0,pi)`, `delta = gamma-sin gamma cos gamma`. Identity 1 gives for the mode `k` the condition `D_k(gamma) = lambda delta = D_2(gamma) = (2/3)sin^3 gamma`, where `D_k(gamma) = int_{-gamma}^{gamma}(cos b-cos gamma)cos(kb)db`. From `D_k(gamma) = (2/k)int_0^gamma sin s sin(ks)ds` one gets
  `D_k(gamma)/D_2(gamma) = C_{k-2}(cos gamma)/C_{k-2}(1)`, with the Gegenbauer polynomials `C_n = C_n^{(2)}`.
  This is smaller than 1 in absolute value for all `k >= 3` and all `gamma` in `(0,pi)`. So the kernel consists of the modes `k = +-2` only (ellipses); the mode `k = 1` (translations) has `D_1 = delta != lambda delta`. There is no bifurcation from the disc for any density. This agrees with Theorem 2 and with the lecture of V. Shaw. For flotation the corresponding condition is `U_{k-1}(c) = kc`, `c = cos gamma`, i.e. `tan(k gamma) = k tan(gamma)`. It has a solution `c` in `(0,1)` for `k = 5, 9, 13, ...` (compare the values near `c = 0` and `c = 1`), with densities that tend to 1/2. So the two problems are really different, and the counterexamples for flotation give none for buoyancy.
* *Bodies that float in equilibrium in every position* (Auerbach, Zindler curves, Wegner): `B_delta(K)` is a disc and `K` is not; then `K` and `B_delta(K)` are not homothetic. No conflict.
* *Search for solutions* (`code_audit_A/search_solutions.py`; least squares, Fourier modes up to 7, prescribed size of the modes `k >= 3`, density free). Buoyancy without symmetry, density in `[0.2,0.8]`: 9 starts, smallest residual divided by the size `0.63`. Positive control, flotation without symmetry, density in `[0.38,0.43]`: the program goes to `k = 5`, density `0.406`, and the residual divided by the size tends to 0 with the size (`0.028` at size `0.012`, and `0.001` if the modes 5, 10, 15, 20 are used). Flotation with `K = -K`, density in `[0.1,0.45]`: 6 starts, `0.56`. Evidence only.
* The numbers of Section 7 of `constructor_A.md` were reproduced with `code_A/check_lemma.py`.

## 5. Literature

* **Zawalski, arXiv:2507.11850** (source read). Question 2, exact wording: "Let $K\subset\mathbb R^n$ be a convex body, and let $\delta\in(0,\mathrm{Vol}_n(K))$ be such that the body of buoyancy $B_\delta(K)$ and $K$ are homothetic. Is $K$ an ellipsoid?" The quotation in (1) is correct. Homothetic is defined there by: "there exists a point and a dilation with center at this point that maps one set to the other". So the centre is free, and Theorem 2 answers the question for `n = 2` only when the centre is the centroid of `K`; for `K = -K` this is automatic, because `B_delta(K) = -B_delta(K)`. File (1) says this correctly. The introduction also says that by a personal communication of V. Shaw the answer to Question 2 is positive near the ball, and that for symmetric `K` in the plane and density 1/2 Question 2 is "simply equivalent" to Problem 8 of Busemann and Petty. I found no result on Question 2 in the paper.
* **DOI 10.14288/1.0452427** is **not a thesis**. The DOI record says: type "MovingImage", publisher "Banff International Research Station for Mathematical Innovation and Discovery", 2026; it is the recording of the lecture of V. Shaw in workshop 26w5574. Abstract: for fixed `delta` in `(0,|K|/2)` there is `eps(delta) > 0` such that `K` is an ellipse if `(1-eps)B c K c (1+eps)B` and `B_delta(K)` is homothetic to `K`. No symmetry. I found no written proof.
* **Petty 1955** (Riv. Mat. Univ. Parma 6, 269-292; read, scan on the site of the journal). Theorem (5.5), p. 278: the curve of constant curvature 1 is the centroid curve of the unit disc `U`, multiplied by `3 pi/4`. So "`K = -K` is homothetic to `B_{|K|/2}(K)`" means that the unit circle has constant Minkowski curvature. P. 279, after Theorem (5.8): "It is also true that if a Minkowski circle has constant curvature then the geometry is euclidean. However, this will be shown elsewhere." So Petty announced the case `K = -K`, `delta = |K|/2`, without proof. Theorem (5.6), to which arXiv:2312.10574 refers for this statement, is a different one (an inequality for the area of the centroid curve, with equality only for ellipses); it does not give the statement directly.
* **Balestro, Martini, Shonoda, Theorem 6.2** (Expo. Math. 37 (2019), 347-381; arXiv:1702.01449 read): "If the unit circle of a normed plane has constant Minkowski curvature, then the plane is Euclidean." They say that Petty mentioned it without proof. For curves of constant Minkowski curvature the support function satisfies `h''+h = c rho(.+pi/2)^3` (Petty, (5.3)); for the unit circle this is (eq:Xg) for `K = -K`, `delta = |K|/2`. By (eq:Xg) `K` is then smooth and strictly convex, as their proof requires. So this is the planar case of the eighth Busemann-Petty problem.
* **`delta = |K|/2` without symmetry**: `B_delta(K) = -B_delta(K)`, so `K` is symmetric and the known case applies. So Theorem 2 for `delta = |K|/2` and Corollary 3(a) are KNOWN up to one line.
* **All dimensions, `delta = |K|/2`, `K = -K`**: C. Reuter, arXiv:2312.10574 (near the ball); an unrefereed 2026 preprint claims the classification of the fixed points of the centroid body operator for all `n` (abstract read, not checked). Not needed here.
* **Small `delta`**: Rodriguez Marcondes and Stancu (2026, text read) compare the floating body with the surface of centres for small `delta`, smooth `K`; Alfonseca, Ryabogin, Stancu, Yaskin (Acta Math. Sci. 45 (2025), 280-290; only the abstract and the key words "surface of centers", "floating body" were accessible) have results of the same kind for smooth `K`. A version of Question 2 for `delta < delta(K)` may be contained there; so the paper should not claim anything for small `delta` depending on `K` as new without reading it. I found no statement for one arbitrary `delta`.
* **Searches** (17:08-17:28 PT): web searches on the body, surface and curve of buoyancy with homothety, on centroid bodies homothetic to the body in the plane, and on characterizations of the ellipse by centroids of segments of constant area; workshop programme 26w5574. arXiv interface (17:27): "body of buoyancy" (1 hit, Zawalski), "homothety conjecture" (3 hits: Werner-Ye, Zawalski, Fish-Ryabogin-Sun-Yaskin), "curve of buoyancy", "surface of centers" with "convex body", "centroid body" with "homothetic" (0 hits each), "surface of buoyancy" (no relevant hit).

| Statement | Status |
|---|---|
| Theorem 1, `delta != \|K\|/2` | NEW AS FAR AS WE CAN TELL |
| Theorem 1, `delta = \|K\|/2` | KNOWN: announced by Petty 1955, proved by Balestro-Martini-Shonoda 2019 |
| Theorem 2, `delta != \|K\|/2` | NEW AS FAR AS WE CAN TELL (near the disc: announced in the lecture of V. Shaw) |
| Theorem 2, `delta = \|K\|/2`, and Corollary 3(a) | KNOWN up to one line (reduction to `K = -K`) |
| Corollary 3(b), `delta != \|K\|/2` | NEW AS FAR AS WE CAN TELL |
| Flotation theorem and the method of (2) (forms on the boundary) | NEW AS FAR AS WE CAN TELL |

Credits that the sheet and the paper must give: Zawalski (question), Petty and Balestro-Martini-Shonoda (`delta = |K|/2`), V. Shaw (near the disc, lecture), Dupin (tangent and radius of curvature of the curve of buoyancy, i.e. `delta g' = (2/3)l^3 e'`), Meyer-Reisner (Lemma `lem:eq`), [ANRSY26] (local case and counterexamples for flotation).

## 6. File (1): record

* *Lemma 1, (1.3), (1.4)*: re-derived; correct. `x = rho theta_beta = h theta_phi+h' theta_phi'` gives `h = rho cos(beta-phi)`, `h' = rho sin(beta-phi)`.
* *Lemma 2*: the case `Q = |x|^2` of the identities above; correct, also the sign on the chord.
* *Lemma 3.* (i) `h_{TK}'(phi) = mu^{1/2} R_0 (x_2 cos psi-mu^{-2}x_1 sin psi)` with `(cos phi, mu sin phi) = R_0(cos psi, sin psi)`; the four zeros of `x_2 cos psi` are simple, since `x_2(+-pi/2) != 0`. (ii) `det T = 1`, `T X(0) = (ah,0)`, radius of curvature `R/a^3 = ah` because `a^4 = R/h`; so `h_{TK}''(0) = 0`. (iii) `G` is open, not empty and not everything, and `SL(2)` is connected; a limit of functions with four sign changes has at most four; if all zeros were simple, their number would be four. Correct.
* *Lemma 4.* Three consecutive nodes span `pi >= |W|`, so an open interval `W` contains at most two. Two nodes: `c < 0`, because `alpha_+-` are outside `[p,p']`; `[alpha_+,alpha_- +pi]` lies in `[p',p+pi]`, where `eps q <= 0`. Correct, also for `|W| = pi` (`delta = |K|/2`).
* *Section 4.* `phi` is in `W(phi)`, since `X(phi) = h theta_phi` and `h(phi) > t(phi)`; `W(phi)` is an open part of `Z` by (1.4). Correct.
* *Lemma 5, case (2,2).* `eps int_W q <= 0` and `eps int_{W^c} q <= 0` with sum 0. Correct; nodes at `alpha_+-` lead to the first cases.
* *Component of maximal length.* Exists, because only finitely many components are longer than a given `eps > 0`, and one has positive length (C5). `P = P_1`: the end point `b` would be an interior point. `P = P_2`: the arcs `A(phi)` form a connected family, so `rho` has one value `r` on their union; the part of `K` below the chord is the segment of the disc of radius `r`, its area fixes `t(phi)`; the union of the arcs is longer than `P`, since `gamma < pi`. Correct.
* *Reduction to `lambda > 0`*: correct; it uses the centroid (C6).
* *Corollary 3.* (a) `B = -B`; `K` is symmetric about `-a/lambda`, which is the centroid. (b) `S` is linear after the translation, `|det S| = 1`, `S B_delta(K) = B_delta(K)`; `Sa = a` gives `a = 0`. Correct, also for `lambda < 0`. In (b) the only possible `S` are conjugate to rotations.
* *Open part.* The claim that `a = 0` is missing for the full question is correct. Moreover the centre `z = a/(1-lambda)` of the homothety is always an interior point of `K`, and the two identities hold with 0 replaced by `z`; only `int_{dK} L dQ = 0` is lost.

## 7. Corrections for (1), exact texts

**C1.** In "Known before", replace "For bodies close to the disc: thesis of 2026, DOI 10.14288/1.0452427 (abstract read)." by
> For bodies close to the disc (depending on `delta`), without symmetry: V. Shaw, lecture at the Banff International Research Station, 2026 (recording, DOI 10.14288/1.0452427; abstract read, no written proof found).

**C2.** In "Known before", replace the first sentence ("For `K = -K` and `delta = |K|/2` ... for a proof).") by
> For `delta = |K|/2` the hypothesis of Theorem 2 implies `K = -K` (proof of Corollary 3(a)), and Theorems 1 and 2 are then the planar case of Problem 8 of Busemann and Petty. This case was announced by C. M. Petty (Riv. Mat. Univ. Parma 6 (1955), p. 279) and proved by V. Balestro, H. Martini and E. Shonoda (Expo. Math. 37 (2019), 347-381, Theorem 6.2).

**C3.** In Section 8, replace the paragraphs "Abstract only." and "Not read." by
> **Abstract only.** V. Shaw, *On the homothety conjecture for the body of buoyancy in the Euclidean plane*, lecture, Banff International Research Station, 2026, DOI 10.14288/1.0452427: bodies close to the disc, one `delta` in `(0,|K|/2)`.
> **Read by the auditor.** V. Balestro, H. Martini, E. Shonoda, *Concepts of curvatures in normed planes*, Expo. Math. 37 (2019), 347-381, Theorem 6.2; C. M. Petty, *On the geometry of the Minkowski plane*, Riv. Mat. Univ. Parma 6 (1955), 269-292, p. 279.

**C4.** In Section 8, replace the verdict by
> **Verdict.** For `delta != |K|/2`, Theorems 1 and 2 and Corollary 3(b) are NEW AS FAR AS WE CAN TELL. For `delta = |K|/2` everything reduces in one line to the known case `K = -K`.

**C5.** In the proof of Theorem 2, replace "(it exists: the components are disjoint arcs)" by
> (it exists: the components are disjoint arcs, so for every `eps > 0` only finitely many of them are longer than `eps`)

**C6.** In Section 6, first item, replace "the centroid condition is used only through the second formula in (2.2), i.e. whenever `W` contains two or more nodes" by
> the centroid condition is used in the reduction to `lambda > 0`, for `0` in the interior of `K`, and through the second formula in (2.2)

**C7.** Replace the proposed sheet text (Section 10) by `code_audit_A/n123_buoyancy_text.tex`.

## 8. Corrections for (2), exact texts in LaTeX

They are also in `code_audit_A/fixes.py`, which applies them to a copy (each old text occurs exactly once; the result compiles with the macros of the paper). None of them changes the argument. The draft of the paper (`paper/flotation-homothety-symmetric/main.tex`, state of 17:28, md5 `a62faf677aa763cea1bb422a3d2e1957`) already contains F1-F6 and F8-F10 in the same or in equivalent words. In place of F7 it has its own Lemma `lem:moving` (first order expansion of the area integral in both variables, dominated convergence); I checked its proof, it is correct. So F7 is needed only if `short_proofs.tex` is used as it is.

**F1 (proof of Proposition `prop:open`).** Replace
```latex
Let $Q_0\in S$ be a multiple of $y\mapsto\ip y{e(0)}^2$. As $K$ is strictly convex,
```
by
```latex
Let $Q_0\in S$ be a positive multiple of $y\mapsto\ip y{e(0)}^2$. As $K$ is strictly convex,
```

**F2 (after Lemma `lem:normal`).** Replace
```latex
So $K$ satisfies the assumptions of Section~\ref{s:forms}. There are unique numbers $\alpha_\pm(\ph)$ with
```
by
```latex
So $K$ satisfies the assumptions of Section~\ref{s:forms}. The line through $0$ and $X(\ph)$ meets $\partial K$ in $X(\ph)$ and $X(\ph+\pi)=-X(\ph)$, and it contains $\lambda X(\ph)$. If it is directed from $0$ to $X(\ph)$, then $e'(\ph)$ points to its left side, because $\ip{X(\ph)}{e(\ph)}=h(\ph)>0$. So $E_+(\ph)$ lies on the open arc of $\partial K$ that runs counterclockwise from $X(\ph)$ to $X(\ph+\pi)$, and $E_-(\ph)$ lies on the complementary open arc. Hence there are unique numbers $\alpha_\pm(\ph)$ with
```

**F3a (proof of Lemma `lem:alpha`, continuity).** Replace
```latex
Continuity is clear, and the formula for $\ph+\pi$ follows from $E_\pm(\ph+\pi)=-E_\pm(\ph)$.
```
by
```latex
The functions $\alpha_\pm$ are continuous, since $E_\pm$ and the inverse of the homeomorphism $X$ are continuous. The formula for $\ph+\pi$ follows from $E_\pm(\ph+\pi)=-E_\pm(\ph)$.
```

**F3b (proof of Lemma `lem:alpha`, injectivity).** Replace
```latex
So $p$ determines $\ph$ modulo $2\pi$, and the continuous function $\alpha_-$ is injective. As $\alpha_-(\ph+\pi)=\alpha_-(\ph)+\pi$, it is increasing.
```
by
```latex
So $p$ determines $\ph$ modulo $2\pi$. As $\alpha_-(\ph+\pi)=\alpha_-(\ph)+\pi$, the continuous function $\alpha_-$ is injective on $\R$, and it is increasing.
```

**F4 (proof of Lemma `lem:open`, Step 3).** Replace
```latex
Let $U_1,U_2$ be disjoint compact intervals with $\ph_1$ and $\ph_2$ in their interiors, so small that $G>0$
```
by
```latex
Let $U_1,U_2$ be compact intervals with $\ph_1$ and $\ph_2$ in their interiors, so small that they are disjoint modulo $\pi$ and that $G>0$
```

**F5 (remark at the end of the section on flotation).** Replace
```latex
The hypothesis $\lambda>0$ is used in \eqref{eq:main} and in $\alpha_+-\alpha_-<\pi$. For $\lambda=0$,
```
by
```latex
The hypothesis $\lambda>0$ is used in the proof of Lemma~\ref{lem:normal}, in \eqref{eq:main} and in $\alpha_+-\alpha_-<\pi$; the symmetry $K=-K$ is used in Lemma~\ref{lem:eq}, in Lemma~\ref{lem:normal} and through the period $\pi$ of $f_Q$. For $\lambda=0$,
```

**F6 (first paragraph of the section on buoyancy).** Replace
```latex
we get $\delta\,B_\delta(K)=-(|K|-\delta)B_{|K|-\delta}(K)$. So we may assume that $\lambda>0$.
```
by
```latex
we get $\delta\,B_\delta(K)=-(|K|-\delta)B_{|K|-\delta}(K)$. Hence $B_{|K|-\delta}(K)=\lambda^*K$ with $\lambda^*=-\lambda\delta/(|K|-\delta)$, and we may assume that $\lambda>0$.
```

**F7a (before Lemma `lem:cap`).** Replace
```latex
Let $c(\ph)$ be the midpoint and $2l(\ph)>0$ the length of its chord; $c$ and $l$ are continuous.
```
by
```latex
Let $c(\ph)$ be the midpoint and $2l(\ph)>0$ the length of its chord.
```

**F7b (statement of Lemma `lem:cap`).** Replace
```latex
$t$ is of class $C^1$ and $t'(\ph)=\ip{c(\ph)}{e'(\ph)}$. If $F$ is a continuous function on $K$,
```
by
```latex
The functions $c$ and $l$ are continuous, $t$ is of class $C^1$, and $t'(\ph)=\ip{c(\ph)}{e'(\ph)}$. If $F$ is a continuous function on $K$,
```

**F7c (proof of Lemma `lem:cap`).** Replace
```latex
Let $J(\ph,s)=\int_{\{y\in K:\,\ip y{e(\ph)}\ge s\}}F(y)\,dy$. When $\ph$ increases, the point $s\,e(\ph)+\tau e'(\ph)$ of the line $\{\ip y{e(\ph)}=s\}$ enters the half-plane with the speed $\tau$. So, as long as the line meets the interior of $K$, $J$ is of class $C^1$ with $\partial_\ph J=\int F\,\tau\,d\tau$ and $\partial_sJ=-\int F\,d\tau$, where the integrals are taken over the chord. For $F=1$ and $J(\ph,t(\ph))=\delta$ the implicit function theorem gives $t\in C^1$, and $t'$ is the mean value of $\tau$ over the chord.
```
by
```latex
Let $J(\ph,s)=\int_{\{y\in K:\,\ip y{e(\ph)}\ge s\}}F(y)\,dy$, and let $U$ be the open set of all $(\ph,s)$ for which the line $\{\ip y{e(\ph)}=s\}$ meets the interior of $K$. For $(\ph,s)\in U$ the chord of $K$ on this line depends continuously on $(\ph,s)$. We write its points as $s\,e(\ph)+\tau e'(\ph)$. We claim that $J$ is of class $C^1$ on $U$ with $\partial_\ph J=\int F\,\tau\,d\tau$ and $\partial_sJ=-\int F\,d\tau$, where the integrals are taken over the chord. The second formula follows from Fubini's theorem. For the first one let $\eps>0$ be small, and let $q$ be the intersection point of the lines that belong to $(\ph,s)$ and $(\ph+\eps,s)$. The two half-planes differ by the points $q+\tau e'(\ph+\omega)$ with $0<\omega<\eps$, where $\tau>0$ for the points that enter and $\tau<0$ for the points that leave when $\ph$ is replaced by $\ph+\eps$. So in polar coordinates
\[
J(\ph+\eps,s)-J(\ph,s)=\int_0^\eps\int F(q+\tau e'(\ph+\omega))\,\tau\,d\tau\,d\omega ,
\]
where the inner integral is taken over all real $\tau$ with $q+\tau e'(\ph+\omega)\in K$. As $q\to s\,e(\ph)$ for $\eps\to0$, this gives the right derivative; it is continuous on $U$, and so $J$ is of class $C^1$. For $F=1$ we have $J(\ph,t(\ph))=\delta$ and $\partial_sJ<0$. So the implicit function theorem gives $t\in C^1$, hence $c$ and $l$ are continuous, and $t'$ is the mean value of $\tau$ over the chord.
```

**F8 (after (eq:Xg)).** Replace
```latex
So $X$ is a $C^1$ diffeomorphism of $\R/2\pi\Z$ onto $\partial K$, and $h=\ip Xe>0$, since $0$ is an interior point of $K$.
```
by
```latex
If a point of $\partial K$ had two different outer unit normals, then $X$ would be constant on an interval, contrary to $X'\ne0$. So $X$ is a $C^1$ diffeomorphism of $\R/2\pi\Z$ onto $\partial K$. We have $h=\ip Xe>0$, since the centroid $0$ is an interior point of $K$.
```

**F9 (before Lemma `lem:nodeg`).** Replace
```latex
A zero $\ph$ of $G_Q$ is called degenerate if $G_Q'(\ph)=0$, and simple otherwise.
```
by
```latex
A zero $\ph$ of $G_Q$ is called degenerate if $G_Q'(\ph)=0$, and simple otherwise. We say that a continuous function on $\R/2\pi\Z$ has at most four sign changes if there are no six points in cyclic order at which it is alternately positive and negative. This property is preserved under uniform limits.
```

**F10 (proof of Theorem `thm:buoyplane`, beginning).** Replace
```latex
The proof of Lemma~\ref{lem:notell}(i), (iii) did not use the symmetry of $K$.
```
by
```latex
In the proof of Lemma~\ref{lem:notell}(i), (iii) we used only that $0$ is an interior point of $K$ and that $X$ is injective on $\R/2\pi\Z$.
```


For the paper, subsection "What was known": cite the recording by its DOI and call it a lecture; for `n = 2`, `delta = |K|/2` write
```latex
For $n=2$ the answer is positive: this was announced by Petty \cite[p.~279]{Pet55}, and a proof is in \cite[Theorem~6.2]{BMS19}.
```

## 9. Sheet text

`code_audit_A/n123_buoyancy_text.tex`: item (14) (the number is provisional), 431 pt high at a text height of 650 pt (less than two thirds of a page). It compiles in a copy of the sheet under /tmp and uses only macros and citation keys of the sheet. It says "audit pending"; this has to be changed after the blind reconstruction.

## 10. Not done

The recording of the lecture was not watched. The preprint on the centroid body operator for all `n` was not checked. The original of Meyer and Reisner was not opened; Lemma `lem:eq` was re-proved for `n = 2` instead (Section 2). The open case (centre of homothety different from the centroid) was not attacked, except for one negative remark: the kernel `max(<X(psi),e(phi)>-t(phi),0)` is not cyclically totally positive of order 5, already for the disc (numerically), so the standard variation diminishing theorem does not settle it.
