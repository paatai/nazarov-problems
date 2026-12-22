Curated by Paata Ivanisvili

# Hostile audit A of `busemann-petty-8-revolution` (N113, N112, N108)

Audited object: `constructor_A.md`, md5 `8e4e617cfaf0bf1b299a56ed875a35aa` (at the start, 15:29 PT, and at the end; the file did not change). Audit: 21 December 2026, 15:29-16:05 PT.
Written: this file and `code_audit_A/`. The blind reconstruction was not opened, no other file was changed, no git command that writes was used. Notation as in the report; n is the dimension.

## 1. Verdict

**No fatal error, no gap.** Every step of Sections 2-8 was re-derived by hand (summary in Section 3), the cited theorems were checked against their sources (exceptions named in Section 4), and the formulas and the monotonicity claims were tested with new programs.

| Theorem | Verdict | Novelty |
|---|---|---|
| **1** (Problem 8: bodies of revolution, all n >= 3, no regularity) | **VALID** | NEW AS FAR AS WE CAN TELL |
| **5** (strictly convex bodies of revolution with Pi^2 K = cK, all n >= 3; Corollary in R^3) | **VALID** (and the Corollary extends to all n >= 3, see A1) | NEW AS FAR AS WE CAN TELL |
| **2** (Problem 5: bodies of revolution, all n >= 3, no regularity) | **VALID** | even n: on the N112 sheet, items (vi), (vii); odd n: NEW AS FAR AS WE CAN TELL |
| **3** (volume products for solutions of Problem 8; equality only for ellipsoids) | **VALID** | KNOWN IN SUBSTANCE, including the equality case (credit: fix F2) |
| **4(a), 4(b)** (O(p)xO(q)-invariant bodies) | **VALID** (4(a) can be made self-contained, see A2) | NEW AS FAR AS WE CAN TELL |

Fixes (all minor, none touches a theorem): F1 a wrong sentence about the numerics, F2 credit for Theorem 3, F3 sheet texts, F4 wording. Additions, optional: A1 (Corollary of Theorem 5 in every dimension), A2 (elementary regularity for Theorem 4(a)).

## 2. Fixes and additions

**F1 (Section 10, second bullet).** "One turn of the loop maps `[min g, max g]` strictly into its interior, as the proofs predict" is true for Problem 8 and false for Problem 5. For an arbitrary body and `h~ = 1/a` one has exactly `g~(0) = g(pi/2)` (for solutions this is the relation `r_e r_p = RZ`
of the N112 sheet, item (iv)); so if the maximum or minimum of `g` is attained at the equator, one turn is not strict. The same holds for Pi: `g_{Pi Q}(0) = 1/g_Q(pi/2)`. The *proofs* are not affected: they use the equation twice (Section 5, Strictness: (c), then (d); Section 8, Step 5: (i), then (ii)).
Replacement text: "for arbitrary bodies of revolution (not solutions) one turn of the loop maps `[min g, max g]` into itself, for Problem 8 strictly into its interior. For Problem 5 the new value at the pole equals the old value at the equator, so strictness needs a second use of the equation, as in the proof."

**F2 (Section 11, verdict on Theorem 3; sheet N113, item 3).** The credit must say more. In the convention of Petty, Lutwak and Ivaki, `f_{Lambda M} = (|M|/|M°|) h_M^{-(n+1)}`; so (P8) says that `K` is a dilate of `Lambda M` with `M = (IK)°`. Ivaki, *Iterations of curvature images*, Section 1, recalls from Lutwak (1986) and derives
`|M||M°| <= (|Lambda M|/|M|)^{n-1} |Lambda M||(Lambda M)°|` and `|Lambda M| <= |M|`, and states that `Lambda` strictly increases the volume product unless `M` is a centred ellipsoid (with Marini-De Philippis). With `M = (IK)°` this **is** Theorem 3 with its equality case; only Busemann's theorem (convexity of `IK`) and the
application to Problem 8 are added. Replace in Section 11 "the inequality is known in substance, the application ... was not found stated" by "the inequality and its equality case are known (Lutwak 1986; stated by Ivaki 2020, Section 1); only the application to Problem 8 and to Conjecture S was not found stated". The proof in Section 6 is correct and may stay.

**F3 (Section 14).** Use `code_audit_A/n113_text.tex`, `n112_text.tex`, `n108_text.tex` instead. Differences: header lines, credits, audit records and the bibliography are included; the sentence of N108 (v) on positive solutions of the scalar equation is updated; `O(p)xO(q)` without smoothness is named as open for Problem 5; the exact old lines are quoted.

**F4 (wording).** Section 8, Step 3: replace "`H_phi` is `C^1` in `phi`, uniformly in `v`," by "`H_phi` is `C^1` in `phi`, uniformly in `v` for `phi` in compact subintervals of `(0,pi/2)`,". Section 11, last sentence of the references: the locations in [GT] and [Caf90] are now confirmed, delete "are quoted from memory; everything else was checked".

**A1 (optional, Theorem 5): the non-strictly convex case in every dimension.** *For every n >= 3 a body of revolution with Pi^2 K = cK that is not strictly convex is a circular cylinder.* So for every n >= 3 the bodies of revolution with (P2), in particular those with `Pi K = TK`, are exactly the centred ellipsoids of revolution and the centred circular cylinders.
For n = 3 this is an independent proof of item (iv) of the N108 sheet. This addition was found during the audit and has been checked by the auditor only.
*Proof.* For a body of revolution `Q` let `d_Q >= 0` be the radius of its disc facet with normal `e_n` (0 if there is none), `e_Q >= 0` the half length of its vertical edges, `R_Q`, `Z_Q` equatorial radius and height. `S_Q` has the mass `kappa_{n-1}d_Q^{n-1}` at each pole and the mass `2e_Q R_Q^{n-2}|S^{n-2}|` on the equator. Since
`h_{Pi Q}(u) = (1/2) int |<u,v>|dS_Q(v)`, the pole part contributes a vertical segment and the equatorial part a horizontal ball to `Pi Q`; the rest contributes neither a facet at `e_n` nor a vertical edge (n >= 3). As `int_{S^{n-2}}|omega_1| = 2kappa_{n-2}`, this gives `e_{Pi Q} = kappa_{n-1}d_Q^{n-1}` and `d_{Pi Q} = 2kappa_{n-2}R_Q^{n-2}e_Q`.
Let `Pi^2Q = cQ`, `N = Pi Q`, and suppose `d_Q > 0`. Then `c d_Q = d_{Pi N} = 2kappa_{n-2}R_N^{n-2}e_N = 2kappa_{n-2}kappa_{n-1}R_N^{n-2}d_Q^{n-1}`, and `cZ_Q = |N|e_n^perp| = kappa_{n-1}R_N^{n-1}`. Dividing, `R_N = 2kappa_{n-2}d_Q^{n-2}Z_Q`. But `R_N = |Q|e_1^perp|`, and `Q` contains the cylinder `{|x'| <= d_Q, |x_n| <= Z_Q}`, whose shadow on
`e_1^perp` has the volume `2kappa_{n-2}d_Q^{n-2}Z_Q`. Equality forces `Q` to be this cylinder. Finally let `K` be a solution that is not strictly convex and `L = Pi K` (so `Pi^2L = c'L`). By Step 1 of Section 8, `d_L > 0` or `e_L > 0`. If `d_L > 0`, then `L` is a cylinder and so is `K = c^{-1}Pi L`. If `e_L > 0`, then `c d_K = 2kappa_{n-2}R_L^{n-2}e_L > 0`, and `K` is a cylinder. []

**A2 (optional, Section 7, "Regularity" in case (a)): no Monge-Ampere theory is needed.** Let `p,q >= 2` and let `K` be a solution of (P8) with `f(phi) = CA_K(theta_phi)^{n+1}`, positive and continuous. For Borel sets `B` in `[0,pi/2]` compare the two expressions of `S_K` on the directions with `phi` in `B`:
`int_{Gamma_B} x^{p-1}z^{q-1}ds = int_B f sin^{p-1} cos^{q-1} d phi`, where `Gamma_B` is the set of points of the boundary of `M` in the closed quadrant with a normal `theta_phi`, `phi` in `B`. For `B = {phi_0}` the right side is 0, so all support sets of `M` are points and `h` is `C^1`; `x(0) = 0`, `z(pi/2) = 0`. If `x(phi_0) = 0`, `phi_0 > 0`, the left side vanishes for
`B = (0,phi_0)`, a contradiction; so `x,z > 0` on `(0,pi/2)`. There `h+h''`, the arc length measure of `M`, has the continuous positive density `r = f (sin/x)^{p-1}(cos/z)^{q-1}`, so `h` is `C^2`. As `x' = r cos phi`, `x^p = p int_0^phi f sin^{p-1}s cos s (cos s/z)^{q-1}ds`; hence `x/sin phi -> l = (f(0)Z^{1-q})^{1/p}` and `r -> f(0)l^{1-p}Z^{1-q} = l > 0` as `phi -> 0`;
the same at `pi/2`. So `h` is `C^2` with `h+h'' > 0` on the closed interval, which is all that the cases `phi_0 = 0, pi/2` need. For `0 < phi_0 < pi/2` one needs one more derivative: `rho` is `C^2` (Lemma 2), so `a` and `f` are `C^1` by the formula for `a'` in the proof of (b), and (7.2) gives `h''` in `C^1(0,pi/2)`. []
With this, Theorem 4 rests only on the strong maximum principle.

## 3. What was checked by hand

**Statements against the sheets.** Problem 8 in the source (arXiv:2101.08384, p. 1): "If for an origin-symmetric convex body K in R^n, n >= 3, we have f_K(theta) = C(vol_{n-1}(K n theta^perp))^{n+1} for all theta, where the constant C is independent of theta, must K be an ellipsoid?", and p. 3: "(2) is understood in the sense that the surface area measure of K is absolutely continuous ... and its Radon-Nikodym density is
equal to the right-hand side". Theorem 1 answers exactly this for bodies of revolution. N108 asks for "the description of all fixed points" (arXiv:1003.4056, p. 2); Theorem 5 settles the first item of "Still open". Nothing beyond the proofs is claimed.

**Theorem 1.**
* Invariance: `S_{TK}` is the image of `S_K` under `theta -> T^{-t}theta` with weight `|det T||T^{-t}theta|`; I get the constant `C|det T|^{1-n}`, as in the source. `K = -K` and `n >= 3` give the symmetry `x_n -> -x_n`.
* (2.1): `|s|` has the density `(1-s^2)^{(n-4)/2}`; for n = 3 it is `(1-s^2)^{-1/2}`, integrable and positive on (0,1), and `P` is continuous on [0,1]. Nothing else about the density is used, so n = 3 is not special in Theorem 1. (2.2), (2.3): re-derived; `g_{T_lambda K}(phi) = g(psi)/lambda^2`, and `h' = z sin(phi)(g-1)` for every body.
* Lemma 1: the null sets are right (points over the rim of the base ball have measure 0; the base points with normal angle `<= phi` fill the ball of radius `x^+`). Absolute continuity is used three times: parallels, poles, equator. (3.1) holds up to `pi/2` because `x` is continuous. `h'` is C^1 off the poles and the equator with equal one-sided limits of `h''`, so `h` is C^2 there too: at the pole both principal radii tend to
  `f(0)^{1/(n-1)}`, at the equator `h+h'' -> f(pi/2)R^{2-n}`. So `g` is continuous and positive on the closed interval, and `max g` exists.
* Step 1: `z(psi)/cos phi = (z(psi)/cos psi) lambda/sqrt(lambda^2cos^2 phi+sin^2 phi)`, continuous and positive also at `pi/2`; so `zeta` has a zero, also if `max g` is attained at 0 or `pi/2`.
* Step 2: directions of all monotonicities checked: h decreasing in phi => rho decreasing in beta (`rho'/rho = h'/h`) => P increasing in t = cos beta => a, f increasing in phi => p < R => h > R > p => zeta < 0. Strictness: from `a(phi) = a(pi/2)` follows `P(s) = P(s sin phi)` for all s, hence P constant; `R^{n-1} < f(pi/2)` is what makes `zeta(pi/2) < 0`; `zeta(0) = p(0)-h(0) < 0`. The boundary
  term in (4.2) vanishes because `h-R = O(cos^2 phi)`. For ellipsoids `g` is constant and the normalized body is the ball, so there is no conflict with the known solutions.

**Theorem 2.**
* (5.1) from `<X',theta_phi> = 0`; `|P'| <= C(1-t^2)^{-1/2}` because rho is Lipschitz. Lemma 3(a): Fubini on `[0,y_2]`, continuity by L^1-continuity of dilations; for n = 3 the bound is the complete elliptic integral. Lemma 3(b): the left derivative of h at `pi/2` is `-z_0`, so there is no vertical edge.
* Lemma 4(i): the cylinder has `a(phi) = r^{n-1}/cos phi`; uniqueness for `int_0^y D(t)(y^2-t^2)^{(n-4)/2}dt = 0` is Abel's theorem (order `(n-2)/2 >= 1/2`), D continuous.
* Lemma 4(ii), Step B: `phi > beta` gives `z(phi) = rho(beta)t`; the inversion of `cos phi l(cos phi)^j >= ct` is right; `P'(t) <= (n-1)P(t)t(1-eta(t)/2)` needs only `t^2 << eta(t)`; `(n-1) int s^2 d mu = 1` produces the cancellation, and the error O(y) is absorbed because `y << eta(y)`. The step from j = 1 to j = 0 for n = 3: `sin phi <= C beta l(beta)`, `P' <= C log(e/(1-t^2))`, integrable against w; only the upper bound of
  `A'` is needed. No circularity.
* Normalization by `inf g` (only a lower bound for g is available): `zeta(phi_j) -> 0` uses `z/cos` bounded. Strictness (a)-(d): (a) at `phi(beta) = 0` the sign is still right; (c) uses that P is not constant near 0 and w >= c on [0,1/2]; (d) uses (c) for the same body, i.e. the equation a second time. Together `inf zeta > 0`. For n = 2 step (a) fails, as it must (Radon curves).

**Theorem 3.** `V_1(K,(IK)°) = C|IK|`; Hoelder with exponents (n+1)/n and n+1; `|K|^{n-1}|IK||(IK)°| <= C^n|IK|^{n+1} <= |K|^n|K°|`. Equality gives `h_KA_K` constant on the sphere (both sides continuous), hence a positive continuous curvature function `c h_K^{-n-1}`: exactly the hypothesis of Marini-De Philippis, Theorem 1.1. For n = 2, `IK` is 2K rotated, so equality holds. Correct.

**Theorem 4.** (7.1): `|R^q-component of v|^2 = s^2sin^2 phi+(1-s^2)|omega_2|^2`. (b): `a' = sin cos E[s^2Q(t_phi)]`; at a zero of zeta, Q = 0 on [0,1] because `|omega_2|` takes all values in [0,1] (this needs p,q >= 2); also right at `phi_0 = 0, pi/2`. (a): (7.2) and the end values; the coefficient b_0 may be replaced by `-b_0^-` because k <= 0. At `phi_0 = 0`: `D^2H` has the eigenvalues `(h+h'')cos^3`,
`(x/sin)cos`, and `H-u.grad H = z`, so the power of the cosine is `3+(p-1)+(q-1) = n+1`; `f >= f(0) = h(0)^{n-1}` gives N[H] >= N[G], H <= G, contact at u = 0. At `pi/2` all inequalities are reversed consistently. The zero-order coefficient of L is >= 0 and has the right sign for the trick. Caffarelli's theorem is applied away from the origin to the entire, strictly convex solution `h_K^2/2`; its right-hand side is
Lipschitz there. Correct.

**Theorem 5.**
* Step 1: `h_{Pi Q}` is differentiable at u iff `S_Q(u^perp) = 0`; for n >= 3 a hyperplane not orthogonal to the axis meets each parallel in a null set. So atoms at the poles and mass on the equator are the only obstructions, and no absolute continuity of `S_K` is needed. L = Pi K is strictly convex.
* Step 2: (8.3) by the two reflections. (a) area of the steep part `<= C z`. (b) `P(|omega_1| < r)` is comparable with min(1,r) (n = 3: (2/pi)arcsin r); `min(1,e'/alpha) = e' int_{max(alpha,e')}^infinity t^{-2}dt`. (c) `Y <= C+C int x_K Y dt/t`, `x_K -> 0` because there is no facet; backward Gronwall gives `phi^{-1/4}`, then integrability of `x_K^2/t^2`. The roles of K and L may be exchanged because `Pi^2L = c^{n-1}L`.
* Step 3: the telescoping formula with mixed area measures is right and gives (8.5); H_phi is C^1 in phi uniformly in v on compact subsets of (0,pi/2), which suffices.
* Step 5: (i) for `phi_* = 0` the shadow tends to a ball and the mean value of `s^2 zeta_L` tends to 0, which gives alpha_j -> pi/2; for `phi_* > 0` (also `pi/2`) the limit is taken on 0 < |s| < 1, where everything is continuous, and `S_{L_{phi_*}}({0<s<s_0}) > 0` because the height `>= c_1 s sin^2 phi_*` is positive and tends to 0: the strip between two heights is non-degenerate even if `S_L` has gaps or atoms on
  parallels. (ii) gives `h_K' = 0` only on the support of the surface area measure of the meridian body; on a gap `h_K'' = -h_K < 0`, which is incompatible with `h_K' = 0` at both ends. This settles the case of measures that are not absolutely continuous.
* Known solutions: cylinders have `g` unbounded; products such as B^2xB^2 are neither strictly convex nor bodies of revolution; the plane is excluded because the averages disappear. No contradiction. In R^3 the Corollary uses items (i), (iv) of the N108 sheet (or A1).

## 4. Cited theorems (sources opened)

* Marini-De Philippis, Kodai Math. J. 37 (2014), published version: Theorem 1.1 ("Let K be a convex body which possesses a curvature function f_K; if equation (1.1) is satisfied for some positive constant c_K, then K is an ellipsoid"; a curvature function is there positive and continuous), Theorem 3.1, Corollary 2.4. Numbers and hypotheses are as used.
* Caffarelli, Ann. of Math. 131 (1990), 135-150: the C^{2,alpha} estimate for Hoelder right-hand sides is in this paper. I did not open the paper itself; this is confirmed by its review in the MaRDI/Zentralblatt database and by the survey of De Philippis and Figalli (Theorem 2.20 and the text before it, which cite it).
* Gilbarg-Trudinger, Theorem 3.5: as quoted, valid for locally uniformly elliptic operators in unbounded domains.
* ANRY21, Sections 1, 2: statement, weak form, invariance. Ivaki, arXiv:1911.04534, Section 1, and Lutwak 1986: see F2. Milman-Shabelman-Yehudayoff, arXiv:2408.08171, Section 9.2: Problem 5 "remains open for n >= 3", and (9.6) `Pi^2K = cK`: only Weil's and local results.
* Not opened: Petty 1955 (planar case; quoted from ANRY21), Busemann 1949 (standard).

## 5. Numerics (evidence only; own programs in `code_audit_A/`, 1 core)

* `loops.py`: 720 random bodies of revolution (n = 3,4,5,6,8,11; half of them with a step function as curvature radius, some with corners). Bodies with `log(max g/min g) < 0.02` are skipped. Problem 8: `[min g, max g]` is always mapped strictly inside, the logarithmic length is multiplied by at most 0.23 (a solution would have the factor 1). Problem 5 and Pi: always inside, not strictly at the pole;
  the identities `g~(0) = g(pi/2)`, `g_{Pi Q}(0) = 1/g_Q(pi/2)` of F1 are confirmed. Ellipsoids: `g` is reproduced to 10^{-5}.
* `pi_twice.py`: 180 random bodies: Pi^2 maps the range of `g` strictly inside. The identities used in A1 are confirmed for a body with facet and vertical edge (n = 3,4,5).
* `direct_tests.py`: for the non-ellipsoidal body `h = 1+0.05 cos 4phi`, `f_K/A_K^{n+1}` varies by the factor 49 (n = 3), 276 (n = 4), 1642 (n = 5): not a solution, as Theorem 1 says. (2.1) against Monte Carlo sections, (3.1), (4.2), (7.1), (7.2), the operator N for (p,q) = (2,2),(2,3),(3,2),(3,3),(1,3),(4,1) against finite differences in R^n, (8.5) for n = 3,4,6: agreement to 5-10 digits (Monte Carlo: within the error).
  The general inequality behind Theorem 3 holds for 400 random bodies.
* `linearization.py` (exact): for `h = 1+eps Y_k`, k even up to 200, n = 3..12, the first-order residual of each of the three equations vanishes exactly for k = 2 (ellipsoids) and for no k >= 4; for n = 2 Problem 5 and Pi^2 have the expected extra zeros, Problem 8 has none. So perturbations of ellipsoids are no counterexamples, and the hypothesis n >= 3 enters where it should.
* The five programs in `code_A/` were re-run in a copy: all numbers of Section 10 are reproduced. For Problem 5 the reported largest excess is between -10^{-6} and -10^{-7}, i.e. equality up to discretization, as F1 says.

## 6. Novelty (own search, 21 December 2026)

Searched: arXiv API (abstracts with Busemann-Petty; Busemann and ellipsoid; intersection bodies; projection bodies; curvature image; characterization(s) of ellipsoids; bodies of revolution; Radon curves; isoperimetrix; newest first), the 10 works citing ANRY21 and the 15 listed works citing Ivaki's local theorem for `Pi^2K = cK` (OpenAlex), DataCite (titles and abstracts 2024-2026, including deposits outside arXiv), Crossref, a new
preprint server for mathematics, about ten web searches, Gardner's update of 14 September 2026 (Problems 4.4, 8.6, 8.9, 9.1).

* **Problems 5 and 8, n >= 3:** only the local theorem of ANRY21. Milman-Shabelman-Yehudayoff (2025) and a repository deposit of 4 December 2026 on centroid sections state that Problem 5 is open globally. No paper treats bodies of revolution or O(p)xO(q)-invariant bodies for these equations. (Martini and Mustafaev, 2012, exclude double cones for Problem 5; on the sheet.)
* **`Pi^2 K = cK`:** Weil (polytopes), Saroglou-Zvavitch, Ivaki, Ortega-Moreno-Schuster (local). Mielke-Sulz (arXiv:2609.13517) proves Petty's inequality for bodies of revolution and states that solutions of `Pi^2K = alpha K` need not be ellipsoids; it has no result on solutions of revolution. A minimizer of Petty's functional solves (P2), but not conversely, so Theorem 5 does not follow from it.
* **Different equations, not to be confused:** `Pi K = cK°` (Petty's polar projection problem, "dual Problem 5") was settled in November 2026 (Zhang, arXiv:2611.17926; independently an unrefereed preprint of S. Chen, also for the second iterate of the polar projection body operator); `Gamma K = cK` for all n is claimed in another unrefereed preprint of S. Chen (for n = 2 this equation is Problem 8). `f_K = c h_K^{-n-1}` for bodies of revolution: Petty (1985).
* **Theorem 3:** known in substance, see F2.
* **Method.** Monotone profile, noncompact invariance, normalization at the point of contact, strict improvement: a sliding argument. No earlier use for these equations was found.

Credits the sheets must give: ANRY21; for Theorem 3 Petty, Lutwak 1986, Ivaki 2020, Marini-De Philippis 2014, Busemann 1949; Caffarelli 1990 for Theorem 4(a) unless A2 is used; Petty 1985 for the related equation. All are in the texts.

## 7. Sheet texts

`code_audit_A/n113_text.tex` (header line, whole section, six bibliography entries checked on Crossref), `code_audit_A/n112_text.tex` (header line, item (viii), "Still open", credits, audit record), `code_audit_A/n108_text.tex` (header line, item (ix), end of (v), "Still open", credits, audit record; the stronger version with A1 is given as a comment). They were compiled in copies of the three sheets under /tmp: no error, no undefined
reference, no new overfull box, 5 pages each. The label is "claimed, audit pending" until the blind reconstruction is in; the final label is given in the comments.

## 8. Not done

Petty's 1955 paper and Busemann's 1949 paper were not opened (both statements are standard and are quoted from later sources). A1 and A2 were found in this audit and have been checked by the auditor only; no text depends on them.

## Addendum: check of the strengthenings in the blind reconstruction (16:08-16:20 PT)

Read: `blind_reconstruction_A.md`, md5 `edc89ce1812eef653e8ccadf9e734339` (the first pass was made on md5 `c823c6ebe29f1470de61fea11edfc49e`; Sections 1, 3 and 4.1-4.2 were read again in the later version). The body of this report was written before I opened that file. New program: `code_audit_A/check_theoremB.py`.

| Statement | Verdict |
|---|---|
| 1. Theorem B (Problem 5 for O(p)xO(q)-invariant bodies, all p,q >= 1, p+q >= 3, no smoothness, no curvature assumption) | **VALID** |
| 2. Theorem C(b) (`Pi^2K = cK`, body of revolution, not strictly convex => circular cylinder, all n >= 3) | **VALID**, and it agrees with A1 |

### A. Theorem B, step by step

Notation of the blind report: `kappa = (x/z)cot phi`, `lambda = x/sin phi`, `mu = z/cos phi`, `g(v) = rho_K^{n-1}` at directions whose R^q-component has squared length v. No step fails and nothing has to be repaired.

* *Assumption p >= 2.* Harmless: (P5) and the group are symmetric in the two factors, and p+q >= 3. It is used twice, both times correctly: in Step 1 (the variable a exists, so `w = |b|^2+c^2s` is not constant) and in Step 2 (exponent (p-1)/2 > 0).
* *(1.3), Lemma 1.* `X'.N = 0` holds at every point where rho is differentiable, for every outer normal there; so corners of M cause no problem, and only almost every v is used. Outer normals at points of the open quadrant lie in the closed quadrant (reflections). The case of the normal angle `pi/2` (a vertical edge) is allowed in Lemma 1.
* *Step 1 (edges with normal angle in (0,pi/2)).* `w >= c^2s_1` and `1-w >= c^2(1-s_2)` cancel the factor `c^2`, so the difference quotients are bounded uniformly in (a,b,c), also for n = 3. The preimage of a null set under a nonconstant polynomial on a connected sphere is null (its critical set is null by analyticity). So (3.1) holds at **every** phi in (0,pi/2), `h = C/A` is differentiable
  there, and M has no such edge. Corners are not excluded and need not be.
* *Step 2 (kappa near the equator).* (3.2) is right: `u^perp` is a graph over `R^{p-1}xR^q` with Jacobian `1/sin phi`. Only `|y| <= delta` is used for the quantitative decrease, the rest is monotone. `d(h/sin phi)/dphi = -z/sin^2 phi` gives `dH/dtau = mu sin(phi)/2`, hence `mu >= 2c_2` up to `pi/2`. This excludes a conical ridge at the equator. For p = 2 the exponent (p-3)/2 is negative; the mean value estimate still has the right
  direction because `zeta <= Q^2`. For `phi <= pi/4` monotonicity of z suffices.
* *Step 3 (kappa near the pole).* The one-sided bound `g' >= -C_2` is the key point, and it is right: for v away from 0 from `tan(psi-phi) <= tan psi`; for small v from `rho cos psi = z = mu cos phi >= mu_0 cos phi`, which uses Step 2 and the uniqueness of the support point; `phi = 0` is excluded for small v. Then `x <= C sin phi`; so there is no facet at the pole, and `0 < sup kappa <= lambda_1/mu_0 < infinity`. There is no circularity: Step 2 does not use Step 3.
  Vertical edges at the equator are not excluded in advance; I checked that Steps 4 and 5 do not need it.
* *Step 4.* (3.3) follows from `h'/h = -A'/A` and (1.1). `(mu-lambda)(phi_j) -> 0` uses that lambda is bounded; Steps 1-3 apply to the normalized body because it solves (P5) too.
* *Step 5a (p,q >= 2).* The Dirichlet density is bounded below on the compact set used, uniformly in s in [0,1]; for fixed `c^2` the change from `|b|^2` to w has Jacobian 1. So `int c^2g' >= c_eps(g(1-eps)-g(eps))` with a constant independent of phi; it does not matter whether the supremum is attained, or where it is approached (pole and equator included). Hence g is constant.
* *Step 5b (q = 1, p = n-1 >= 2).* (i), (ii), (iii) are complete. (ii): on the circular arc the normal is radial, so kappa = 1 up to the equator. (iii): the mean of `g'` over `(s_j/4,3s_j/4)` tends to 0, so there are normals `phi'_j -> pi/2` with `kappa -> 1`; if there were a vertical edge, `g'` would be bounded below near 0, so this case is consistent. This is a second, shorter proof of Theorem 2 (no logarithms, no Abel equation).
* *Equality case.* `g` constant means that the normalized body is a centred ball; undoing `diag(I_p,cI_q)` gives an ellipsoid. For n = 2 the average degenerates, as it must (Radon curves).
* *Numerics.* For polygonal meridians with corners, edges and facets, (1.4), (3.1), (3.2) agree to 4-5 digits for (p,q) = (2,1),(3,1),(2,2),(3,2),(2,3). For `h~ = 1/A_K` the quotient `mu~/h~` stays above 0.16 up to `phi = 1.55` for a double cone, a polygon and a cylinder. For p,q >= 2 one turn `h~ = 1/A_K` maps `[inf kappa, sup kappa]` strictly inside for 240 random bodies, half of them with step-function curvature (factor <= 0.63).

Status of the evidence: for q = 1 there are now two independent proofs (constructor, blind); for p,q >= 2 without smoothness there is one proof (blind) and this check, and for C^2 bodies of positive curvature also the constructor's proof.

*Remark (not asked).* I also checked Theorem A: **VALID**. Its Step 4 (`(z^q)' <= (a^q cos^q phi)'` on `(phi_0,pi/2)`, `(x^p)' <= (a^p sin^p phi)'` on `(0,phi_0)`, with equality at both ends) proves Theorem 1 and Theorem 4(a) at once, without Monge-Ampere regularity and without the maximum principle. So [Caf90] and [GT] are not needed for Problem 8, and A2 is superseded.

### B. Theorem C(b) and Addition A1

The two proofs agree identity by identity, with `(r,H,Q,P,omega)` of the blind report equal to `(d,e,R,Z,kappa)` of A1:
`r_{Pi N} = 2omega_{n-2}Q_N^{n-2}H_N`, `H_{Pi N} = omega_{n-1}r_N^{n-1}`; for a solution with `r_K > 0`: `c = 2omega_{n-2}omega_{n-1}Q_L^{n-2}r_K^{n-2}` and `cP_K = omega_{n-1}Q_L^{n-1}`, hence `Q_L = 2omega_{n-2}r_K^{n-2}P_K`; and `Q_L = |K|e_1^perp|` is at least the volume of the shadow of the inscribed cylinder, with equality only for the cylinder. The only difference is the case without facet: the blind report shows that it
does not occur, A1 passes to `Pi K`; both are right. "Not strictly convex" means exactly "facet at the pole or vertical edge" for solutions, because of `K = c^{-1}Pi L` and (4.1) (this is where n >= 3 enters). The converse (cylinders and ellipsoids are solutions) and 4.2(c), `Pi K = TK => Pi^2K = cK` for every n, are also correct.
**So the classification may be stated for every n >= 3:** the convex bodies of revolution with `Pi^2K = cK`, and those with `Pi K = TK`, are exactly the centred ellipsoids of revolution and the centred circular cylinders. The strictly convex part is Theorem 5 (audited above for all n >= 3). The optional wording in `code_audit_A/n108_text.tex` is correct as it stands.

### C. Replacements in `code_audit_A/n112_text.tex`

(1) In item (viii), replace the last two sentences ("The same monotonicity argument gives: ... is an ellipsoid. (For the same results on Problem~8 see problem N113.)") by

```latex
The same holds for bodies with two rotational blocks: if $p,q\ge1$, $p+q=n\ge3$, then every solution $K\subset\R^p\times\R^q$ of (1) that is
invariant under $O(p)\times O(q)$ is an ellipsoid; again no smoothness is assumed. \emph{Proof idea} ($p\ge2$): let $x,z$ be the lengths of the
$\R^p$- and $\R^q$-components of the boundary point with normal at angle $\phi$ to $\R^q$, and $\varrho_K^{n-1}=g(v)$, $v$ the squared length of the
$\R^q$-component of the direction. Sections are graphs over $\R^{p-1}\times\R^q$, so (1) gives successively $z\ge c\cos\phi$, $g'\ge-C$,
$x\le C\sin\phi$; normalise $\sup x/(z\tan\phi)=1$. Then $g'\ge0$, and by (1) $z/\cos\phi-x/\sin\phi$ is a positive multiple of an average of $g'$ over $(0,1)$,
or over $(0,\sin^2\phi)$ if $q=1$. Near the supremum it tends to $0$, so $g$ is constant (for $q=1$ in two steps).
(For the same results on Problem~8 see problem N113.)
```

(2) Replace the line "Still open" by

```latex
\noindent\emph{Still open:} the problem itself, for bodies that are not linear images of $O(p)\times O(q)$-invariant bodies with $p+q=n$.
```

(3) Optional, header line: replace "every body of revolution solving (1) is an ellipsoid" by "every body of revolution, and more generally every $O(p)\times O(q)$-invariant body ($p+q=n$), solving (1) is an ellipsoid".

The sheet N112 with (1)-(3) and the sheet N108 with the optional wording were compiled in copies under /tmp: no error, no undefined reference, no new overfull box; the proof idea takes six lines.
