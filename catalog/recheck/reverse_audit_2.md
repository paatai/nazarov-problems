Curated by Paata Ivanisvili

# Reverse status audit, part 2 (22 problems, 22 December 2026)

Started 06:11 PT. First version with the table: 06:24 PT. Final version: 06:59 PT. Sources: the sheets, `problems.yaml`, the audit files and the new files of today in `targets/`. No sheet and no index entry was changed. Nothing here is a new claim; ideas are marked as ideas.

**Grades.** A = nothing missing in a fair reading. B = one lemma away, with a concrete idea. C = serious open problem. K = only constants or closed forms.

## 1. Table

| Problem | Question of the source (words that matter) | Missing statement in one line | Grade |
|---|---|---|---|
| N096 | "rigorous bounds we are aware of are much weaker" than n^(2±ε) for Var N(f_n) | n^(2−ε) ≤ Var N(f_n) ≤ n^(2+ε) for all large n; both halves | C |
| N100 | conjecture (Lin): h = 0 on U and ∇h = 0 on a set of positive measure imply h = 0, Lipschitz domains | the case where ∂Ω is not flat (slope ≤ τ₀) at a set of positive measure, d ≥ 3 | C |
| N104 | "it is not clear whether one can go in the opposit direction" (from (1.1) to (1.3)) | for n ≥ 2 a derivation of (1.3) from (1.1) without the proof by localization, or a theorem that there is none | C (question about a method) |
| N105 | "not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one" | nothing in the literal reading: n = 1 is Theorem 2 of the sheet, n ≥ 2 is item (d) there | **A** (decision needed) |
| N108 | "the general question of the description of all fixed points remains open" | d = 3: a strictly convex K with Π²K = cK is an ellipsoid; d ≥ 4: a classification | C |
| N110 | "Does there exist a convex body K ⊂ ℝ³" with constant maximal sections and constant projections, not a ball | non-existence (or an example) without symmetry; near the ball: Lemma V | C |
| N112 | "must K be an ellipsoid?" (fifth Busemann–Petty problem) | Conjecture S: \|IK\|\|(IK)°\| ≥ \|K\|\|K°\| with equality only for ellipsoids; or, for n = 3, C ≤ ¾\|K\| for solutions | **B** (weak) |
| N113 | "must K be an ellipsoid?" (eighth problem) | the same Conjecture S | **B** (weak), same lemma |
| N114 | "Does there exist an origin-symmetric convex body K ⊂ ℝ³" with constant perimeters of central sections, not a ball; not known "even in a small neighborhood of the unit ball" | near the ball: nothing (proved today, both checks VALID); far from the ball: everything | C (local form settled today) |
| N118 | conjecture: Busemann's inequality for I_kK, k < n/2 | \|I_kK\| ≤ \|I_kB_K\| when k does not divide n, first case (n,k) = (5,2) | **B** (weak) |
| N121 | "How far apart can" the two centroids be "relative to some natural linear size"; "one can also consider other pairs" | nothing for the first question; for the main other pair only the check of the new proof (constructor_A3) | **A** after that check (open-ended rest) |
| N122 | "finding the least volume body of constant width ... remains open for all n ≥ 3" | minimum and minimizers for every n ≥ 4 | C |
| N127 | conjecture for every 2 < p < ∞: (b)_p ⇒ (c)_(p−ε) and (c)_p ⇒ (b)_(p−ε) | nothing for the conjecture as printed: it is false for every p > 4; open: (b)_p ⇒ (c)_q | **A** ("disproved", decision needed) |
| N130 | "What happens if the condition ... is one-sided?" | (a) with both conditions in distribution, for some finite C; it contains N134 | C |
| N131 | "the conjectured inequality C ≤ A_δ e^((π/2+δ)μ(E)μ(Σ))" | nothing for the printed inequality: it is false for two intervals; open: exponent π for two general sets | **A** (printed statement), C (corrected statement) |
| N132 | "whether the estimate of C(E,Λ) depending only on the measure of E is possible" for a union of two spectra | the case μ(E) ≤ 1/2: a count of the bad directions, uniform in the pair of spectra | **B** (weak) |
| N133 | remark on the sharpness of the power 2; our question: β* | the bound exp(B/μ(E)^β) for one β < 2 and all sets E (β* < 2); the expected value is β* = 1 | C (our question) |
| N134 | "even the logarithmic factor might have been superfluous" | the lemma \|ĥ(N)\| ≤ Cⁿρ^ϑ for heads with several terms in each of many scales, \|F\| close to 1 | **B** |
| N138 | "we do not know whether one can take Δ = 1" | the inequality for chains of dyadic blocks in alternating cosets of ℤ, uniformly in the number of blocks | C |
| N141 | conjecture (believed false): X is large iff the dual condition holds | finite-dimensional core: L(K) ≤ φ(d(K)); and N142 | C |
| N142 | "nobody can prove or disprove" that finite subsystems decide largeness | the passage from uniformly solvable finite subsystems to ℓ² sequences for general Banach spaces | C |
| N149 | "We believe that ... (r2) should play an important role in a counterpart of Simon's conjecture" | a condition for zeros of multiplicity ≥ 4 in general | C; A only in a weak reading |

## 2. Paragraphs

"Proved" means recorded on the sheet. "Today" means a file of this morning that is not on the sheet yet; its state of checking is given. Ideas are ideas, nothing more.

### N096, variance of the number of nodal components on the sphere: C
*Source.* A heuristic argument suggests "that, for any ε > 0 and n large enough, n^(2−ε) < Var[N(f_n)] < n^(2+ε). However, the rigorous bounds we are aware of are much weaker". No question is printed. The goals (a) and (b) of the sheet are ours.
*Proved.* c n ≤ Var N(f_n) ≤ C n^(5/2). For the components of diameter O(1/n) the order is n², up to a factor log n.
*Missing.* n^(2−ε) ≤ Var N(f_n) ≤ n^(2+ε) for every ε > 0 and all n ≥ n(ε).
*What would give it.* Upper half: the number of components of diameter about L/n in a disc of radius 4L/n has L² norm at most L^(1/2+o(1)); known is the bound CL. Lower half: a shift of f_n by s times the zonal harmonic, with s² ≤ ε log n, changes E N(f_n) by at least n^(−ε) (`nodal-variance-lower`, part A). There is no idea for a proof of either statement. A useful test is the sign and the size of this change for n = 50, 100, 200. Theorem 20 of today's `nodal-variance-general/constructor_A4.md` (not checked) needs two different wave numbers and does not apply here.

### N100, boundary uniqueness in Lipschitz domains: C
*Source.* It recalls a conjecture of Lin: "Let h be a bounded harmonic function in a Lipschitz domain Ω. Assume that h vanishes on a relatively open set U ⊂ ∂Ω and ∇h vanishes on a subset of U of positive surface measure. Then h = 0."
*Proved.* Literature: small Lipschitz constant (Tolsa), C¹, quasiconvex, planar domains. Ours: all domains for which almost every point of U has a neighbourhood where ∂Ω is a graph of slope at most τ₀(d).
*Missing.* The case where the points without such a neighbourhood have positive measure, d ≥ 3.
*Remark.* Almost every point has a tangent plane, but this gives no small slope in a whole neighbourhood. One needs a form of Tolsa's theorem that uses only the tangent planes. No idea.

### N104, from the dimension-free to the sharp dilation inequality: C (question about a method)
*Source.* "Although it is not clear whether one can go in the opposit direction, the difference between (1.1) and (1.3) seems to be very similar to that between the Brunn–Minkowski inequality and its log-concave variant." Both inequalities are theorems. Only the derivation of (1.3) from (1.1) is in question.
*Proved.* The log-concave form of (1.1), used only for the pair (A, A_δ), cannot give more than (1.1). With one extension property of the core it gives (1.3). For n = 1 a change of scale is a derivation, but there (1.3) is elementary. Checked and recorded this morning as partial.
*Missing.* For n ≥ 2: a derivation of (1.3) that applies (1.1) to other bodies and sets and does not repeat the proof by localization; or a theorem that there is none. The second one needs a definition of "derivation" first.
*An idea that fails.* Put A in a frustum with the slices ((1−t)a + tb)K and choose a new δ. This is the rescaling that works for Brunn–Minkowski. It fails if K∖A is spread evenly along the segments.

### N105, sharp dilation inequalities by transport: A in the literal reading, decision needed
*Source.* "It is, however, not known whether one may reach sharp dilation-type inequalities by virtue of suitable transference plans, even in dimension one. Instead, here we apply the Lovász–Simonovits localization lemma".
*Proved.* n = 1: yes, by one increasing plan. n ≥ 2: for the map that is optimal for the cost |x−y| and increasing on the transport rays, the density of A on the initial pieces of the segments gives (1.5) in every dimension (item (d) of the sheet; smooth positive densities with finite first moment). For the Knothe map and the Brenier map the same information is not enough.
*Missing.* Literal reading: NOTHING MISSING. In every dimension there is a suitable plan.
*Objection.* The source contrasts plans with localization, and the sheet says about item (d): "It is a localization argument, so we do not count it as an answer". The route is also known in substance (Klartag, Tsuji). In this strict reading one still needs, for n ≥ 2, a map that is not built from needles, or a proof with the Knothe or Brenier map that uses the density of A on more segments. No idea for that (grade C).
*Recommendation.* Both verdicts can be defended. If only safe changes are wanted, keep "partial". If the status is changed, say "new in dimension one; for n ≥ 2 by needle decomposition, known in substance".

### N108, fixed points of the projection body operator: C
*Source.* "Still the general question of the description of all fixed points remains open."
*Proved.* In ℝ³ every solution of Π²K = cK that is not strictly convex is a linear image of a prism C × [−1,1]. Ellipsoids are isolated among the solutions. Solutions of revolution are known for all d ≥ 3.
*Missing.* d = 3: every strictly convex solution is an ellipsoid. d ≥ 4: a classification. Direct sums of solutions are solutions, so a natural guess (ours) is: up to linear maps all solutions are direct sums of balls, planar bodies and segments.
*One concrete check for d = 3.* The solutions are the critical points of |ΠK|·|K|^(1−d). A preprint of 2026 (Chen, Feng, Li, Xi, Xu; not refereed) proves Petty's inequality in ℝ³. If its proof moves K along a path on which this functional changes to first order, except at ellipsoids and prisms, the classification follows. If it does not, there is no idea. Reading that proof for this purpose is short work, but it needs a copy: the server of the preprint refused our network. A positive answer would raise d = 3 to B.

### N110, Bonnesen's question on sections and projections: C
*Source.* "Does there exist a convex body K ⊂ ℝ³ for which all maximal sections and all projections have the same area (possibly different for sections and projections) but which is not a ball?" This is not known "even in a small neighborhood of the unit ball".
*Proved.* No such body has a mirror plane. Near the ball the problem reduces at second order to one quadratic equation.
*Missing.* Non-existence, or an example, for bodies without a mirror plane. First step: Lemma V, a smooth odd φ on S² for which ∫(∂_uφ)² − (1/2π)(∫∂_uφ)² over the circle u^⊥ does not depend on u is linear. It would settle only smooth bodies near the ball.
*Today.* `ball-chords-brightness/constructor_A.md` (complete since 06:47 PT, not checked): bodies of any size with constant projections and constant sections, or chords, through one fixed point are balls. This is Gardner's question printed next to Bonnesen's, not N110. The same file proves Lemma V without the second term and says why the second term, which is non-local, stops the method. Near-solutions exist (`bonnesen-constant-2`), so there is no stability version. Numerics support Lemma V.

### N112 and N113, Busemann–Petty problems 5 and 8: B (weak), one lemma for both
*Source.* Problem 5: h_K(θ)·vol(K∩θ^⊥) = C for all θ, "must K be an ellipsoid?" Problem 8: the same question for f_K(θ) = C·vol(K∩θ^⊥)^(n+1), f_K the curvature function. K is origin-symmetric and convex, n ≥ 3.
*Proved.* Yes for all bodies with the symmetry O(p) × O(q). Yes near the ball (literature, 2021).
*Missing.* One inequality settles both (it is Conjecture S of our papers):
|IK|·|(IK)°| ≥ |K|·|K°| for origin-symmetric convex K ⊂ ℝⁿ, n ≥ 3, with equality only for ellipsoids.
Problem 5 says IK = cK°, so equality holds. For Problem 8 every solution satisfies the opposite inequality, with equality only for ellipsoids (proved).
*Alternative for Problem 5, n = 3.* Show C ≤ ¾|K| for solutions. The proof must use the equation, because the polytope with 38 vertices violates min h_K(u)|K∩u^⊥| ≤ ¾|K|.
*Idea.* Let Q(K) = |IK|·|(IK)°| / (|K|·|K°|). (1) Q is continuous and invariant under linear maps, so it has a minimizer. (2) Show that for every K that is not an ellipsoid some Steiner symmetrization lowers Q. Then every minimizer is an ellipsoid, and this is the inequality with its equality case. In the plane Q = 1 for every K, so step 2 must use n ≥ 3.
*Test made for this report* (`code_reverse_audit_2/quotient_symmetrization.py`; numerical, ℝ³, error of Q about 2·10^(−4)). Not every direction works: for the octahedron with the vertices ±e_i and the direction (1,2,3), Q grows from 1.199 to 1.211. But for all 13 bodies tested (cube, octahedron, cuboctahedron, cylinder, prism, double cones, random polytopes; 24 random directions each) many directions lower Q, and so does the average over the directions, if the body is in isotropic position (mean factor between 0.92 and 0.99). The average goes down from the start of the motion: after 12 percent of the way the mean factor lies between 0.973 and 0.997. The octahedron is the closest to 1. So the statement to try first is the averaged one.
*First step.* Compute the derivative of log Q at the start of the symmetrization (a shadow system) and average it over all directions.
*Where it may fail.* |K|·|K°| and |IK| grow under symmetrization, which is known. As far as I know, nothing is known for |(IK)°|.
*Counterexample to the inequality?* Not plausible: it is true to second order at the ball, and in all 271 bodies tested earlier. The smallest margin was 7·10^(−6), for thin bodies in ℝ³.

### N114, constant perimeters of central sections: C; the local form is settled today
*Source.* "Does there exist an origin-symmetric convex body K ⊂ ℝ³ such that all perimeters of central sections of K have the same length but K is not a ball?" and, for all five problems of the survey: "We do not know the answer to any of these questions even in a small neighborhood of the unit ball."
*Proved.* No such body among the bodies of revolution and in a C² neighbourhood of the ball. Without convexity there are examples.
*Today.* `central-section-perimeters-3`: a convex body with constant perimeters that is close to the ball in the Hausdorff metric is a ball. Hostile audit VALID (final, 06:50 PT), blind reconstruction VALID. This answers the local form, with the Hausdorff distance that the survey uses.
*Missing.* The same for convex bodies far from the ball, or an example. The local proof needs that the radial function is almost constant. By the negative answer to N115 two different convex bodies can have equal perimeters, so a general injectivity theorem is false and the constant right side must be used. No idea. The status stays partial.

### N118, Busemann's inequality for k-intersection bodies: B (weak)
*Source.* "It has been conjectured (see [KPZ]) that an analogue of Busemann's intersection inequality holds for k-intersection bodies when k ≤ n/2". The original question: is |I_k(K)| ≤ |I_k(D_n)| for symmetric star bodies K of volume 1 for which I_k(K) exists?
*Proved.* Yes if k divides n; for K near ellipsoids in volume; for real k near n/m, m even; asymptotically for all k. For n = 2k+1 there is a sharp inequality with the centroid body.
*Missing.* The inequality for k < n/2 that does not divide n. The first case is (n,k) = (5,2).
*Idea.* The quotient in question is at least as large for I_kK as for K, with equality only if I_k(I_kK) is a dilate of K (Proposition G of `busemann-k-intersection-2`). So: (1) show that the supremum over all functions is attained, modulo linear maps (a compactness proof as for the Hausdorff–Young inequality); (2) a maximizer satisfies I_k(I_kK) = cK, or the same equation for functions; (3) show that only ellipsoids solve this equation.
*Where it may fail.* Step 3. For k = 1 it is the theorem of Milman, Shabelman and Yehudayoff, and its proof uses that |IK| grows under Steiner symmetrization. For k that does not divide n such a growth is not known, and it would already imply the conjecture. In step 2 the maximizer could change sign.
*Counterexample?* Not plausible. A quick look for this report, (5,2), twelve bodies of revolution that are not ellipsoids (`code_reverse_audit_2/busemann_5_2_revolution.py`): the quotient stays below 1. Test first: solutions of I₂(I₂K) = cK among bodies in ℝ⁵ with the symmetry O(4)×O(1) and O(3)×O(2), by iteration from many starting bodies.

### N121, distances between centres of a convex body: A after the check of the new proof
*Source.* "How far apart can the centers of mass c(Ω) and c(∂Ω) of the body Ω and its boundary ∂Ω be relative to some natural linear size of Ω?" and "One can also consider other pairs of distinguished points and other notions of 'linear size'". So the text is open-ended; only the first sentence is a question.
*Proved.* The first question, sharp, in every dimension d ≥ 2, for the width, the diameter, the circumradius and the mean width (partly in the literature: Myroshnychenko, Ryabogin, Tatarko, Yaskin). Several other pairs are on the sheet.
*Today.* `centroid-circumcentre/constructor_A3.md`: |g − o| < c_d·R for every convex body, d ≥ 3, sharp. The proof ends with a finite computation in ball arithmetic. The hostile audit says VALID in its early version; the blind reconstruction is not there yet (06:55 PT).
*Missing.* Fair reading, after this check: NOTHING MISSING. The first question is answered, and so is the first example of another pair that the source names (centroid and circumcentre) for the circumradius.
*Objection.* The source names two planar theorems on this pair, one for the diameter and one for the circumradius. For the diameter and d ≥ 3 the sharp constant is open. It should be named as open in the text of the status. The other gaps (Steiner point against circumcentre, boundary centroid against incentre) are goals of ours.

### N122, bodies of constant width of least volume: C
*Source.* "the problem of finding the least volume body of constant width (Blaschke–Lebesgue problem) is more difficult and remains open for all n ≥ 3".
*Proved.* Literature: n = 3 (preprint of M. Liu, read twice in this project). Ours: only the exponential rate, 0.7919 < r_∞ < 0.8908, and its existence.
*Missing.* The minimum and the minimizers for every n ≥ 4. No idea. The value of r_∞ is a question of Schramm, not of this source, and computing it would be a hunt for a constant.

### N127, Λ(p)-sets and logarithmic integrability: A ("disproved as printed"), decision needed
*Source.* A conjecture (cautious version): for 2 < p < ∞ the statements (b)_p "Λ is an S_p-system" and (c)_p "∫log^((p−2)/2)(1+1/|f|) is bounded for normalized f with spectrum in Λ" are almost equivalent, "that is, (b)_p ⇒ (c)_(p−ε), (c)_p ⇒ (b)_(p−ε) for every ε > 0" (our translation).
*Proved.* The second implication is false for every p > 4: one Λ(4)-set satisfies (c)_p for all p and is not a Λ(q)-set for any q > 4. The loss ε in the first implication is necessary.
*Missing.* For the conjecture as printed: NOTHING MISSING. It claims both implications for all p, and one of them fails.
*Objection.* The two halves are independent, and the author adds that no implication of either type is known. The half (b)_p ⇒ (c)_q is open for every pair 2 < q < p. It is the one that extends Zygmund's theorem. (c)_p ⇒ (b)_q for q ≤ 4 is open too.
*Recommendation.* The change to "disproved" is safe if the text says "the conjecture as printed; the implication from Λ(p) to logarithmic integrability stays open". As a separate problem that half is C.

### N130, one-sided decay in distribution: C
*Source.* "What happens if the condition of fast distribution decrease is one-sided (i.e., it holds only on one of the semiaxis)?" (1993). The paper of 1992 says that no good analogue for decay in distribution could be obtained. The precise goals (a) to (c) are ours.
*Proved.* If one of the two conditions is a tail condition, the form with e^(Cab) holds for C > 4π² and fails for C < 4π². A sharp one-sided Morgan theorem with one condition in distribution.
*Missing.* (a) with both conditions in distribution, for some finite C.
*Remark.* (a) with a constant C implies N134 with the same C (`distributional-uncertainty-3/NOTE.md`, Fact 1, checked). So N130 is at least as hard as N134, and N134 should come first.

### N131, the exponent in the Amrein–Berthier–Nazarov inequality: A for the printed inequality, C for the corrected one
*Source.* The bound with the exponent w + δ, w < 10.6, "is nevertheless very far from the conjectured inequality C ≤ A_δ e^((π/2+δ)μ(E)μ(Σ)) (the latter cannot be essentially improved, which can be shown by the example f = e^(−πx²), E = Σ = [−a,a])".
*Proved.* The printed inequality is false: for two intervals the exponent is π, by the classical asymptotics of Fuchs and Slepian. The Gaussian is not extremal for intervals. If one set is an interval, π + δ is right.
*Missing.* Printed statement: NOTHING MISSING. Corrected statement: C(E,Σ) ≤ A_δ e^((π+δ)μ(E)μ(Σ)) for all sets of finite measure. Known: the sharp exponent lies between π and 10.6.
*Today.* `distributional-uncertainty-3` (both checks VALID): the exponent is right for every set E if Σ lies in boundedly many intervals that are far apart compared with their length; and if Σ lies in boundedly many intervals, then E can be replaced by a union of boundedly many intervals. No route to two sets with many pieces each.
*Recommendation.* Do not call the problem solved. The refutation is classical, and a reader of the source wants the sharp exponent. The sheet could say in the first line "printed value π/2 false; is π right?".

### N132, Zygmund's theorem for a union of two spectra: B (weak)
*Source.* "It remains unclear, for example, whether the estimate of the constant C(E,Λ) depending only on the measure of E is possible if Λ is a union of two spectra, each of them satisfying (3.1)."
*Proved.* Yes if μ(E) > 1/2 (recorded this morning). Yes for special pairs of spectra and for special sets.
*Missing.* A bound by a function of μ(E) and of the two constants R for sets with μ(E) ≤ 1/2. It is enough to bound the number of bad directions, uniformly in the pair of spectra.
*Idea.* (`zygmund-union-2/NOTE_below_half.md`) Let σ: 𝕋 → {±1} have a mean of size at most ε₀, and let P₁, P₂ be the projections on the two spectra. Show that P₂M_σP₁ has at most N₀(R) singular values ≥ 1 − ε₀. This gives the claim for μ(E) > 1/2 − cε₀², the first step below 1/2. If the singular value is exactly 1, the relation g₁k₂ = k₁g₂ leaves at most one direction. One needs a stable form of this relation.
*Where it may fail.* For functions whose coefficients are spread over many frequencies. The two properties of the spectra that the present proof uses cannot give more than 1/2; this is proved.
*Counterexample?* Possible, not seen. Test first: a Sidon set and a displaced copy, with E slightly smaller than one half; then the cube model with pairs of points at small relative Hamming distance.

### N133, the power of 1/μ(E) in Zygmund's theorem: C
*Source.* "As to the sharpness of Theorem 3.6, it is not so bad as one could think": there are spectra for which C(E,Λ) cannot be taken less than exp{B/μ(E)^(1−ε)}, even for arcs. This is a remark. The question for the best power β* in [1,2] is ours.
*Proved.* The power 2 without the loss ε. The power 1 with a factor log K for unions of K arcs.
*Today.* `zygmund-exponent-3` reduces the question to a statement on sets with thin gaps. The hostile audit (first version) finds the equivalence correct but trivial as stated: the statement on thin gaps contains the original inequality at once. So this is no progress on the exponent yet.
*Missing.* C(E,Λ) ≤ exp(B(R)/μ(E)^β) for one β < 2 and all sets E of positive measure would give β* < 2. The expected value is β* = 1, up to a logarithm. Only the value of β* would be "solved". No idea. Since the question is ours, I would not put it first.

### N134, semi-one-sided uniqueness without the logarithm: B
*Source.* After Theorem 2.4, with the exponent 97·ab·log(ab): "The constant 97 in the exponent can be replaced by 1+ε, but this is of no value because even the logarithmic factor might have been superfluous." The question is whether e^(Cab) is enough.
*Proved.* Yes in special cases: tail conditions, spectral sets of short intervals at lacunary distances, boundedly many dyadic scales. Any admissible constant is larger than π.
*Missing.* One lemma of Turán type. There are absolute C, ϑ > 0 and ν < 1 with: h ∈ H²(𝕋), ‖h‖ ≤ 1, ∫_F|h|² ≤ ρ² on a set F with |F| ≥ ν, and at most n nonzero coefficients ĥ(k) with k < N imply |ĥ(N)| ≤ Cⁿρ^ϑ. It is known if the head is lacunary, and for F an arc or a comb.
*Idea.* Remove the head cluster by cluster, from the top. For a polynomial P with m terms in one cluster of frequencies in (L,k], and δ outer with |δ| large on F, compare the coefficients of P·conj(δ) in [0,k] with those in (L,k]. The loss should be C^m times a quotient that telescopes over the clusters. Proposition 6 of `semi-one-sided-4` is one step of this kind, for a full block.
*Where it may fail.* With several terms in each of many scales the quotients need not cancel, and then the losses multiply to n^(cn). This corresponds to the logarithm, that is, to the present bound.
*Counterexample?* None in exact computations up to n = 20. Test first: two or three terms at each of about ten scales, with F a level set of the extremal function or a random union of short arcs.

### N138, the McGehee–Pigno–Smith inequality on an interval of length 1: C
*Source.* The inequality ∫_I|Σa_j e^(2πiλ_j t)|dt ≥ c Σ|a_j|/j for 1-separated real λ_j holds on every interval of length Δ > 1. "Unfortunately, we do not know whether one can take Δ = 1" (our translation).
*Proved.* Yes if the arguments of the coefficients lie in a fixed arc shorter than π, in particular for Littlewood's case a_j = 1. Yes for all coefficients if, outside one coset of ℤ and boundedly many runs, the frequencies are locally sparser than ℤ.
*Missing.* The inequality for all complex a_j. The critical case is a chain of long blocks that lie alternately in ℤ and in ½+ℤ, with a constant that does not depend on the number of blocks.
*What is needed.* An L¹ estimate at one junction of two blocks, with decay away from the junction. The L² method is exactly critical there. No idea beyond this. Numerics (dual constants below 1.85) suggest that the answer is yes.

### N141, the duality conjecture for large spaces: C
*Source.* "Conjecture: X is large iff there is a constant c > 0 such that for every sequence {b_j} of positive numbers satisfying Σb_j² = 1 one can find f ∈ X such that ‖f‖_X = 1 and Σb_j|(f,ψ_j)| ≥ c." "So, a lot of people now (me among them) believe that it is false."
*Proved.* True in every Banach space up to a power of a logarithm. True without loss in many classes.
*Missing.* The finite-dimensional core: for symmetric convex bodies K in the Euclidean unit ball of ℝ^m, the constant L(K) is bounded by a function of the dual constant d(K) that does not depend on m; and N142. A sequence of bodies with bounded d(K)^(−1) and L(K) → ∞ would disprove the conjecture. One result in either direction is worth the same.
*Cheapest test* (`large-spaces-4/SKETCH.md`, today). M is a matrix with unit diagonal and norm at most A on ℓ²_m. Is there x with |x_j| ≤ R(A) and |(Mx)_j| ≥ 1 for all j? By the logarithmic theorem R grows at most like a power of log m, so numerics in small dimension say little.

### N142, finite subsystems: C
*Source.* "nobody can prove or disprove [...] whether it is always enough to check that X is large with respect to all finite subsystems of the system {ψ_j} [...] with uniform estimate for the norm to conclude that X is large".
*Proved.* Yes for all sequences in ℓ^p, p < 2, and a little more, in every Banach space. Yes without loss in many classes, among them the spaces C(𝕋), U(𝕋) and the disc algebra.
*Missing.* General Banach spaces and all square-summable sequences. A positive answer to N141 would give a positive answer here, because uniformly solvable finite subsystems imply the dual condition. So a counterexample here would also disprove the conjecture of N141. No idea of its own.

### N149, a Jacobi counterpart of Simon's conjecture: C
*Source.* A belief, not a question: "We believe that related to this quadratic form condition (r2) ⟨A(J₀)dj,dj⟩ < ∞ should play an important role in a counterpart of Simon's conjecture".
*Proved.* If the zeros of A in [−2,2] are at most double, the exact condition is (r2) with dj ∈ ℓ⁴. If A has an interior zero of multiplicity at least 4, no condition "(r2) with ℓ^r" is exact, apart from one exceptional configuration. There is an exact condition for A = x⁴, with a quadratic correction of (r2).
*Missing.* An exact condition for all weights with zeros of multiplicity at least 4. For the smaller question "for which A is (r2) with some ℓ^r exact?" two cases are left: high zeros only at ±2, and the exceptional configuration. This is technical work, closer to reach than the full question, but it does not give "solved".
*Weak reading.* As a belief the sentence is confirmed for double zeros and needs a correction for higher ones. A strict reader would not call this solved.

## 3. What this means for today

**Decisions (no further mathematics needed).**
1. N127: "disproved as printed" is safe if the open half is named in the same sentence.
2. N121: a change is fair as soon as `constructor_A3` of `centroid-circumcentre` has passed both checks. The text should name the diameter, d ≥ 3, as open.
3. N105: a literal "yes" is possible for n ≥ 2 only if needle decompositions count as plans. The cautious choice is "partial".
4. N131: the printed inequality is false, but the problem is not solved.

**Problems that one lemma would settle, in the order in which I would try them.**
1. N112 and N113: the inequality for the volume product of IK. One inequality, two problems, no counterexample in sight. The averaged symmetrization has passed its first numerical test.
2. N134: the lemma for heads with several terms in each of many scales. The statement is precise and local, and numerical experiments are cheap.
3. N132: the count of bad directions just below measure 1/2. Even a full success of the first step gives only sets of measure slightly below 1/2; the problem needs all measures.
4. N118: the plan with maximizers. Its third step contains most of the difficulty.

**One short reading task.** N108, d = 3: look in the preprint on Petty's inequality in ℝ³ (a copy is needed) for a first-order version of the monotonicity. This could settle ℝ³, but not the classification in all dimensions that the source asks for.

**Settled today in its local form:** N114 (bodies near the ball). The status stays partial, because the source asks about all convex bodies.
