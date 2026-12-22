Curated by Paata Ivanisvili

# Hostile audit A of `constructor_A.md`: N123, Theorems 1 and 2 (one density, bodies with rotational symmetry)

Auditor's times (PT, 21 December 2026): started 16:24; first version with verdicts 16:39; this version: see the end.

**Object.** Theorems 1 and 2 and Sections 1-6. The audit was started on md5 `b66410070b2338a9e0959671ea900f3f` (16:08 PT). During the audit the file was replaced by md5 `06c6374cdad84f79db43fbf976db91f4` (16:30 PT).
Comparison with `git show 7149417a:targets/flotation-homothety-revolution/constructor_A.md` (it has the first md5): **Sections 1-6 are identical byte for byte** (checked section by section). In CLAIMS the statement of Theorem 2 is the same; in Theorem 1 only a remark in special case (a) was added ("contained in Theorem 3; the proof here is independent").
**Theorem 3 (new Section 7) is outside this audit** and nothing below depends on it.

## 1. Verdicts

| Result | Verdict | Novelty |
|---|---|---|
| **Theorem 1** (`K_delta = lambda K` for one `delta` in `(0,\|K\|/2)`, `K` invariant under `O(p)xO(q)`, `p,q >= 1`) | **VALID**, given [MR91, Theorem 3]; its hypotheses are met, it needs no smoothness | NEW AS FAR AS WE CAN TELL (known before in this class: the balls of `l_r^2`, [WY11]; small `delta` depending on `K`, [WY11]) |
| Special cases (a) `n = 2`, an axis of symmetry, also an affine one; (b) origin-symmetric bodies of revolution | **VALID** | as above |
| **Theorem 2** (`B_delta(K) = lambda K` for one `delta` in `(0,\|K\|)`), proof | **VALID**, self-contained | PARTLY KNOWN. `delta != \|K\|/2`: NEW AS FAR AS WE CAN TELL. `delta = \|K\|/2`: **known in the plane; known near the ball for `n >= 3`; and for this whole class proved in an unrefereed preprint of November 2026** (I read that proof and found no error) |
| The report's novelty verdict for Theorem 2 | **needs a correction** (Fix 1) | |

No step of a proof fails, and no step needs a repair. All fixes concern credits, wording and the sheet text (Section 5 below).

## 2. Main finding: Theorem 2 at density 1/2 is the fixed point problem for the centroid body

For `K = -K` and `delta = |K|/2` the body of buoyancy is the centroid body `Gamma K`: `h = (2/|K|) int_{<x,theta> >= 0} <x,theta>dx = (1/|K|) int_K |<x,theta>|dx`; this is said explicitly in [Zaw25, Section 2.3, Remark]. So at this density Theorem 2 is: `Gamma K = c K` implies that `K` is an ellipsoid. Known:

* **`n = 2`, all origin-symmetric `K`.** C. M. Petty, *On the geometry of the Minkowski plane*, Riv. Mat. Univ. Parma 6 (1955), 269-292 (Theorem 5.6 according to [Reu26]; according to [BMS19] stated there without proof; I could not open it). Proof: V. Balestro, H. Martini, E. Shonoda, *Concepts of curvatures in normed planes*, Expo. Math. 37 (2019), Theorem 6.2 (read, arXiv:1702.01449).
  It is the planar case of Problem 8 of Busemann and Petty ([Zaw25], introduction: "Question 2 becomes simply equivalent to [10, Problem 8]"; [Reu26], introduction). Check: Dupin's formula gives for the radius of curvature of `Gamma K` a multiple of `rho(theta+pi/2)^3`, so `Gamma K = cK` is `h''+h = c' rho(.+pi/2)^3`, i.e. constant Minkowski curvature of the unit circle.
* **`n >= 3`, `K` near the ball.** C. Reuter, *Local fixed point results for centroid body operators*, Trans. Amer. Math. Soc. (electronically February 2026), arXiv:2312.10574, Theorem 1 (read).
* **All `n`, all bodies with an unconditional linear image.** S. Chen, *Rigidity and iteration of centroid bodies*, preprint, 3 November 2026, unrefereed, DOI 10.5281/zenodo.23903157, Theorem 1.4(ii) and Corollary 10.3 ("In particular, fixed origin-symmetric bodies of revolution are ellipsoids"). Every `O(p)xO(q)`-invariant body is unconditional, so this contains Theorem 2 at `delta = |K|/2`.
  A second unrefereed preprint of the same author and date (*Classification of fixed points of the centroid body operator*, DOI 10.5281/zenodo.23913896) claims the statement for all convex bodies. I read the proof of Theorem 10.1 and Corollary 10.3 in the first one (one page: for trace-free `A` the functions `<v,A grad h>/h` are eigenfunctions of a positive operator with the same eigenvalue; two of them are positive on a quarter of the sphere, hence proportional) and found no error; the other proofs I did not read.

Also to be credited for (b): V. Shaw, lecture *On the homothety conjecture for the body of buoyancy in the Euclidean plane* (BIRS, 30 April 2026, DOI 10.14288/1.0452427, abstract read): for every `delta` in `(0,|K|/2)`, planar `K` close to the disc, no symmetry assumed. The report cites it, but as "the nearest result to Theorem 2"; at density 1/2 the results above are nearer.

## 3. Check of the proof, by the seven points of the task

**Set-up (Section 1).** Rederived: evenness of `h, rho` about `0` and `pi/2` (reflections `xi -> -xi`, `eta -> -eta`; this is all that `O(1)` gives and all that is used); `h_K(theta_phi) = h_M`; (1.1); (1.2), with `X = h theta_phi+h'theta_phi'`; (1.3); (1.4). For (1.4): `x(psi) = g(psi)z(psi)tan(phi)/mu`, so `h_mu' = mu^{-1} sin(phi) z(psi)(g(psi)-mu^2)`: correct.
Ellipsoid with semi-axes `A` (in `R^p`), `B` (in `R^q`): `g = A^2/B^2` is constant, and `mu = A/B` gives the ball: consistent. A homothety is centred at 0 because both bodies are symmetric.

**Point 5: [MR91, Theorem 3].** Read in full (statement and proof). Verbatim: "Let K be a 0-symmetric convex body in R^n and 0 < delta < |K|/2. (a) There exists a 0-symmetric convex body K_delta in K with the following property: For every support hyperplane H of K_delta we have |H^+ n K| = delta [...]. (b) K_delta is strictly convex. (c) If, in addition, K is smooth and strictly convex then K_delta is smooth [...] C^2.
(d) Every point x of the boundary of K_delta is the centroid x(H) of the section H n K for every support hyperplane H of K_delta, at x." Smoothness is assumed in (c) only. The proof treats smooth strictly convex bodies first and then general ones by a decreasing approximation; there `K_delta` is the intersection of the half-spaces, i.e. the body of the report, and strict convexity follows because `t_delta` is `C^1` off 0. `n = 2` is included.
(a) says `h_{K_delta} = t_delta` for every direction. So (1.3) and "K is strictly convex, h is C^1" are justified for non-smooth `K`. (A remark there attributes the convexity independently to K. Ball.)

**Point 4: Lemma 1.** The two `R^q`-components have squared norms `(s cos phi -+ sigma sin phi)^2+|w_q|^2`; the difference is `4 s sigma sin phi cos phi > 0`, so the reflected point is nearer to `R^q` in angle, `rho` is not smaller there, and the norm is the same: the reflected point is in `K`. Components `w` orthogonal to `e,e'` are not changed. Equality: a point of `S` outside the closed set `R_phi S` would have a neighbourhood that meets the convex body `S` (non-empty relative interior, as `S` meets `int K`) in positive measure; so `S = R_phi S`. For `n = 2` `S` is a segment, and the argument is the same.
*Sign test with an ellipsoid.* The centroid of `{<x,theta> = t}` is `t AA^T theta/h^2`, hence `<c,theta'> = lambda(A^2-B^2)sin phi cos phi/h = lambda h'`. For `A < B` the radial function decreases with the angle from `R^q`, and the sign is negative, as Lemma 1 says. Numerically (`check_sections.py`, `phi = 0.6`, `lambda = 0.45`, `(p,q) = (1,1),(2,1),(2,2)`): `-0.119345 = -0.119345` for `(A,B) = (1,1.3)`, `+0.131005 = +0.131005` for `(1.3,1)`.

**Lemma 2.** (a) `rho'/rho = tan(beta-phi)` rederived; the direction of `X(phi)` is `phi+arctan(h'/h)`, so `rho'/rho = h'(phi)/h(phi) <= 0` a.e.; `rho` is Lipschitz; the normal is not at an end because by strict convexity the support sets at `0`, `pi/2` are single points on the axes. (b) correct, also at the ends of `J` by continuity of `h, h'`.

**Point 3: Lemma 3 and the normalization.**
* Monotonicity of `x`: from `<X(phi_2)-X(phi_1),theta_{phi_2}> >= 0 >= <X(phi_2)-X(phi_1),theta_{phi_1}>` one gets `(x(phi_2)-x(phi_1)) sin(phi_2-phi_1) >= 0`. So only small `phi` matter, for both bounds.
* (i): a point `w` of `K_{tau'}` in the relative boundary of `K_0` is a boundary point of `K` and the midpoint of a segment of length `2 tau' > 0` in `K`: excluded by strict convexity. By compactness and monotonicity in `tau'` the distance `d` is uniform for `tau' >= tau_min > 0`. Then `K_tau` contains `(1-s)K_{tau'}+s(K_{tau'}+dB) = K_{tau'}+sdB`, `s = (tau'-tau)/tau' >= (tau'-tau)/Z`. Correct; and this is the only place where the lower bound needs strict convexity (for a cylinder `x = 0` near `phi = 0`).
* (ii): `s = (tau'-tau)/(Z-tau) <= (tau'-tau)/(Z-tau_1)`, `|w-(1-s)w| = s|w| <= C(tau'-tau)`. Correct.
* Upper bound: `E` lies in `K_{tau_-}` minus `K_{tau_+}`, `tau_-+ = (t(phi) -+ R sin phi)/cos phi`, so `|E| <= |K_{tau_+}+C phi B|-|K_{tau_+}| <= C' phi`. Lower bound: rederived, including the exit point argument on lines parallel to `e`. `|S^|` tends to `|K_{lambda Z}| > 0`. Here `0 < lambda < 1` is used.
* `sup g` is finite by the upper bound for `x` and the lower bound for `z`; (N1) is then immediate; (N2) uses `z(psi) <= C cos psi` and `cos psi/cos phi` bounded by `max(1,mu)`; the sequence is `tan phi_j = mu tan psi_j` with `g(psi_j) -> sup g`. The new body satisfies the hypotheses with the same `lambda`, and `|det T_mu| delta < |T_mu K|/2`. Correct.

**Point 2: Lemma 4.**
* `s_j theta_{phi_j} -> lambda X(phi_*)` is interior, because `X(0) = Ze'`, `X(pi/2) = Re`, `lambda < 1`. The function "distance to the boundary from `y` in direction `v`" is continuous on `int K x S^{n-1}`, so `q_j -> q_*` uniformly and `q_j >= c > 0`.
* (4.1) with the factor `1/n` is correct (`dx = q^{n-2}dq d omega`, one more factor `q omega_1`). The integrand is `>= 0`; divided by `eps_j` it tends to 0 in `L^1`, so a.e. along a subsequence, and `(q^-)^n-(q^+)^n >= n c^{n-1}(q^- -q^+)`.
* *Components orthogonal to `e,e'`.* `|x^+_q|^2 = (A-B^+)^2+(q^+)^2|omega_{2,q}|^2`, `|x^-_q|^2 = (A+B^-)^2+(q^-)^2|omega_{2,q}|^2`. The extra terms differ by `((q^-)^2-(q^+)^2)|omega_{2,q}|^2 = o(eps_j)`: this is the `o(eps_j)` in the text. It is also true that `x^+`, `x^-` are not mirror images of each other for finite `j`; only their limits are, and only this is used.
* `(B^- +B^+)(2A+B^- -B^+) >= 2AB^- = 2 s_j q^- omega_1 eps_j >= c eps_j`, as `B^- >= B^+`, for both ends: at `phi_* = 0` `A` is of order 1 and `B` small, at `pi/2` the other way round. The product `sin phi_j cos phi_j` is exactly the right scale in both cases. As `|x^-|^2-|x^+|^2 = o(eps_j)`, also `cos^2 beta^- -cos^2 beta^+ >= c' eps_j`, and `cos^2` is 1-Lipschitz: `beta^+ -beta^- >= c' eps_j > 0`.
* `beta_*` is in the open interval: checked for both ends (`lambda Z > 0` or `lambda R > 0` for one component, `q_* omega_1 > 0` for the other).
* *`h'(beta_*) = 0` without smoothness.* The set `N` of normal angles at the boundary point in direction `beta_*` is a compact subset of `(0,pi/2)`; normal angles are upper semicontinuous. If `h'` vanishes at some `phi_0` in `N`, then `beta_* = phi_0`, so `h'(beta_*) = 0`. Otherwise `h'/h <= -2c` on `N`, hence `rho'/rho <= -c` a.e. near `beta_*`, so `rho(beta^-)-rho(beta^+) >= c''(beta^+ -beta^-)`, against `o(eps_j)`. Correct; corners of the boundary do no harm.

**Point 1: Section 5.**
* Lemma 5: `[phi-gamma] = |phi-gamma|`; `|phi-gamma| < [phi+gamma]` because `2 phi < pi` and `2 gamma < pi`. Correct.
* Lemma 6: `phi < |phi-gamma|` forces `gamma > 2phi`, `phi < pi/4`; `phi > [phi+gamma]` forces the folded case and `2phi > pi-gamma > pi/2`. `max U`, `min D` exist because `Zer` is closed in `(0,pi/2)` and misses `pi/4`. `min J(u) = gamma_u-u` is in `(0,pi/2)`, and `max J(d) = pi-d-gamma_d` is in `(0,d)`; so both are points of `Zer`, in `D` and `U`, and `pi-gamma_d <= u+d <= gamma_u`: contradiction. Correct.
* End: `r_phi = r` on `I` (open and closed), hence `gamma_phi = gamma_0` and (5.1). Case `a > 0`: `a < gamma_0`; `gamma_0 <= b` is impossible; so `b < gamma_0 < pi/2` and `b` is in `I`; `a+b <= gamma_0`; `[b+gamma_0] <= b` forces folding; the intermediate value `phi+gamma_0 = pi/2` would give `b >= pi/2`; so `a+gamma_0 > pi/2` and `a+b >= pi-gamma_0`; together `gamma_0 >= pi/2`: contradiction. Case `a = 0`, `b < pi/2`: `phi = pi/2-gamma_0` is in `(0,b)`: contradiction. All correct, also when `b = pi/2` or `a = 0` is not in `I`.
* *Independent exact check* (`check_section5.py`): on integer grids with `N = 2,...,80` steps the largest set that violates Lemma 6 (greatest fixed point, all choices of `gamma(phi)`) is empty, and for `N <= 60` only `[a,b] = [0,pi/2]` satisfies (5.1). If `gamma = pi/2` is allowed, both statements fail, as they must (Radon curves).
* `n = 2`, and `p = 1` or `q = 1`: the group is used only through `xi -> -xi`, `eta -> -eta` and through transitivity on spheres; `w`, `omega_2` have fewer components or none. No step needs `p >= 2` or `q >= 2`.

**Point 6: Theorem 2 for every density.**
* Reduction: `delta h_{B_delta}(theta) = (|K|-delta)h_{B_{|K|-delta}}(theta)` rederived (`int_K x = 0` and `K = -K`). It changes `lambda` into `lambda delta/(|K|-delta) > 0`. So `t >= 0`, with `t = 0` for all `phi` if `delta = |K|/2`.
* `B_delta(K)` is the convex, compact set of the points `(1/delta) int f x dx`, `0 <= f <= 1`, `int_K f = delta`; each support set is one point (the maximizer is unique a.e.); so it is strictly convex, and `K` is, too.
* Lemma 3: `L` is nonincreasing and 1-Lipschitz in `tau`; upper bound `2<w,e>tan phi` for the difference; lower bound with equality on a compact set. With `t(0) = 0` the condition is `f > 0`, and `-f < tau(w) < tau(w*) < f` holds for small `phi`. Uniformity on the compact set is correct because `f` is continuous on `K_0`: `f = 0` on the relative boundary by strict convexity.
* Lemma 4: all inner integrals with `s > 0` have the same sign, so each part of the `s`-integral is `o(eps_j)`; the levels `[s_1,s_2]` have a positive distance from 0, which Lemma 1 and `2AB^- >= c eps_j` need. Correct for `t = 0`.
* Propagation: `r_s` is constant in `s`; `gamma_s` runs through `(0,arccos(t/h))`; every angle `alpha != phi` in `(phi-gamma(phi),phi+gamma(phi)) n (0,pi/2)` is an end direction for `gamma_s = |alpha-phi|`; so `rho = h(phi)` there. `gamma_* > 0` because `t < h` on `[0,pi/2]`. Correct for `gamma(phi) = pi/2`.

**Point 7: what is answered.**
* The Question of the sheet (planar, `K = -K`, one `D` in `(0,1/2)`, no closeness to the disc) gets a positive answer from Theorem 1 **for bodies with an affine axis of symmetry only** (`SK = K`, `S` linear, `S^2 = Id`, `S != +-Id`). Definitions agree (`K^D = K_delta`, `delta = D|K|`).
* The remark on the sheet about `R^n`, `n >= 3`, is answered for `O(p)xO(q)`-invariant bodies and their linear images; for bodies of revolution only if they are origin-symmetric.
* [Zaw25, Question 2] is about all convex bodies and all `delta` in `(0,vol)`; Theorem 2 answers it for the same class. The definitions of `B_delta` agree.
* The proposed statement "Radon curves with two axes are not limits of non-elliptic solutions with these symmetries" is trivially true (there are no such solutions). It does not exclude that such curves are limits of solutions **without** an axis. The sheet text below says this.

## 4. Numerics (evidence only, 1 core)

* `check_sections.py`: `t_delta' = <c,theta'>` for random bodies with `h' <= 0`, `(p,q) = (1,1),(2,1),(1,2),(2,2),(3,1)`, 48 cases: difference at most `5.7e-5` (finite differences); the sign of `<c,theta'>` was never positive (Lemmas 1, 2).
* `search_r3.py` (the report has no numerics for `n >= 3`): bodies of revolution in `R^3`, Gauss-Newton from random starts with `max|h-1|` up to 0.2. Flotation, `lambda = 0.7, 0.4, 0.15`: 22 of 24 runs converged, all to the ball. Buoyancy, `D = 0.5, 0.3, 0.1`: 15 of 15 converged, all to the ball.
* The report's `search_planar.py` was run again with its default seed: 14, 15, 11, 9 of 15 runs converged for `lambda = 0.7, 0.4, 0.2, 0.05`, all to the disc. The report gives 15, 15, 13, 9 (no seed is stated); the conclusion is the same.

## 5. Fixes (all minor; exact text)

**Fix 1 (required; credits for Theorem 2).** In the section "Literature" replace "Theorems 1, 2 and 3: NEW AS FAR AS WE CAN TELL." by
> "Theorems 1 and 3, and Theorem 2 for `delta != |K|/2`: NEW AS FAR AS WE CAN TELL. Theorem 2 for `delta = |K|/2` is not new: then `B_delta(K)` is the centroid body of `K`, and that only ellipsoids are homothetic to their centroid body is known in the plane (Petty 1955; Balestro-Martini-Shonoda 2019, Theorem 6.2; planar case of Problem 8 of Busemann and Petty), known near the ball for `n >= 3` (Reuter, arXiv:2312.10574, Theorem 1), and proved, in an unrefereed preprint of November 2026 (DOI 10.5281/zenodo.23903157, Corollary 10.3), for all bodies with an unconditional linear image; these include the bodies of Theorem 2."

(What is said there about Theorem 3 is not my subject.) In the same section replace "This is the nearest result to Theorem 2" by "For `delta != |K|/2` this is the nearest result to Theorem 2". In the section "How this bears on the sheet" add to the bullet on Theorem 2: "(for `delta = |K|/2`, the centroid body, this was known, see the section on the literature)".

**Fix 2 (required; one sentence).** "Before, for a single `D` that is not small, only bodies near ellipses were covered": add "and the unit balls of `l_r^n` ([WY11], Theorem 1 of the arXiv version, every `delta`)"; the same in the bullet on `n >= 3`.

**Fix 3 (optional; clarity).** Lemma 3, after "By (ii) `|E| <= C phi`": add "(`E` is contained in `K_{tau_-}` minus `K_{tau_+}`, `tau_-+ = (t(phi) -+ R sin phi)/cos phi`)". Section 6, "Choose a compact set of positive measure in ...": add "(`f` is continuous on `K_0`, because it vanishes on the relative boundary by strict convexity)".

**Fix 4 (required; wording).** Theorem 1, special case (b): replace "`q = 1`: every origin-symmetric convex body of revolution in `R^n`, `n >= 2`" by "`q = 1`, `n >= 3`: every origin-symmetric convex body of revolution in `R^n`". For `n = 2` rotations about an axis say nothing (`SO(1)` is trivial), and the mirror symmetry `O(1)` that is needed is case (a). For `n >= 3` a body that is invariant under `SO(n-1)` has balls as sections orthogonal to the axis, so it is invariant under `O(n-1)`, and with `K = -K` under `O(n-1)xO(1)`: correct.

**Fix 5 (required).** The proposed sheet text on the body of buoyancy has no credits for `delta = |K|/2`. Use the text of Section 6.

## 6. Sheet text

`code_audit_A/n123_text.tex`: PART 1 is the new item (12) (statement, outline, credit; only macros of the sheet). PART 2 gives, as comments with old and new text, the changes in the header lines, in "Statement", "Previous results", "Our progress", "Credit", "Still open", the audit record, and the bibliography (new: BMS19, Che26, Pet55, Reu26, RMS26, Sha26).
`code_audit_A/test_sheet.py` applies all of it to a copy of the sheet (md5 `7e44af2093ead37899c6b6905e286d8b`) under /tmp and compiles: 13 changes, each old text found exactly once, 8 pages, no overfull box, no undefined reference.
PART 3 gives the variant for the case that the theorem for all origin-symmetric planar bodies is accepted and becomes item (12): then this item is (13), the sentence on `n = 2` is replaced, and "Still open" is shorter. This variant compiles, too (`test_sheet.py /tmp/<folder> B`, with a dummy item (12)).
The header of the sheet was out of date (it did not mention items (10), (11)); the new lines repair this. The wording "verified" in PART 2 is only correct when the blind reconstruction of Theorems 1 and 2 has also succeeded.

## 7. Novelty: searches

arXiv API (21 December 2026): "homothety conjecture" (3 hits: [WY11], [Zaw25], [FRSY26]), "floating body" with "homothetic", "body/bodies of flotation", "body/bodies of buoyancy", "floating bodies" with "ellipsoid", with "bodies of revolution" (0), with "Ulam", the 26 titles with "floating bodies" in math.MG, "centroid body" with "fixed", "homothetic". Citing works (OpenAlex) of [SW94] (38), [WY11] (21), [Sta06] (25), [Sta09] (32), [MR91] (46; those since 2019), [ANRSY26] (4), and its 26 hits for "homothety conjecture"; titles read, texts or abstracts where relevant (among them three preprints of November and December 2026 that cite the conjecture and prove nothing on it for floating bodies). Web searches on the conjecture for bodies of revolution, on centroid bodies, on sections of `K` tangent to `lambda K`, on outer billiards with an invariant curve homothetic to the table.
Read: [MR91] (all), [Zaw25] (Sections 1, 2.3), [FRSY26] (statements of Section 5), [WY11] (statements of Theorems 1, 2), [ANRSY26] (introduction), the 2026 manuscript of Rodriguez Marcondes and Stancu (now available in full: smooth bodies, small `delta`, `K_delta` homothetic to `B_delta(K)`; nothing for a density that is not small), Huang-Slomka-Werner, *Ulam floating bodies* (the same construction as `B_delta`; no homothety statement).
Different problems: Alfonseca-Ryabogin-Stancu-Yaskin on bodies of revolution in `R^4` whose floating body and body of centres are balls; [Schuett-Werner 1994], [Meyer-Reisner 1989] (a sequence `delta -> 0`; all `delta`).

**Not done.** Petty 1955 and the 2026 survey on flotation could not be opened; of the two centroid body preprints only the proof of Corollary 10.3 was read; Theorem 3 was not audited.

## 8. Remark: a second proof of Theorem 2 and a stronger form (not part of the verdicts, not used in the sheet text)

The method of that Corollary 10.3 extends to every density. For trace-free `A` and `B_delta(K) = lambda K` one has `delta lambda <u,Ax(u)> = int_{bd K}(<x,u>-t(u))_+<Ax,nu>dS`; for two coordinate reflections the doubly odd part of this kernel is a second difference of a convex function, so it is nonnegative, and the maximum principle for the quotient of the two positive fixed functions gives rotational symmetry in each coordinate plane (up to scaling).
This confirms Theorem 2 by an argument that shares no step with Section 6 of the report except the reduction to `delta <= |K|/2`, and it gives more: **`B_delta(K) = lambda K` for one `delta` in `(0,|K|)` implies that `K` is an ellipsoid for every convex body with an unconditional linear image.** Full proof (one page; it needs a connectivity argument for `delta != |K|/2`): `code_audit_A/buoyancy_unconditional.md`.
It has been checked by me only. If it is wanted on the sheet, it needs its own audit and blind reconstruction. The method does not apply to flotation (Theorem 1): there the kernel changes sign.

Last change: 16:54 PT.
