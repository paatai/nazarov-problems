Curated by Paata Ivanisvili

# Second check: N015 (Iwaniec's conjecture) and N016 (Burkholder's function without subordination)

Independent second check of the literature solution, done Dec 21, 2026 (evening, Pacific time), read-only for git. All papers, TeX sources and scripts were kept in `/tmp`. The verdicts below were written before the first check (`sweep2_A.md`) and the openness files were read; the comparison is in Section 8.

## 1. Verdict

- **N015: SOLVED** (unrefereed preprint; complete proof verified here line by line, for all test functions and all 1 < p < ∞).
- **N016: SOLVED as to its aim** (the question is methodological). Burkholder's function composed with the pair (φ, Bφ) has an integral of the right sign for every φ, without any subordination, and this gives the sharp constant. The literal wish of the source, composing it with *heat extensions*, is not carried out in the paper and is not needed; see Section 6 for what can be said about it.

No gap was found. Four small steps are left implicit in the paper (closedness of the constraint set, the mirror case h(x₀) < 0, a ball that embeds in the torus, the details of Corollary 2). All four are written out below. None of them changes a statement.

## 2. Source

- A. Agazzi, K. Astala, R. Bañuelos, G. Bruno, G. Cassese, D. Faraco, A. Guerra, M. Hormozi, B. Kirchheim, A. Koski, V. Kovač, J. Kristensen, F. Pasqualotto, I. Prause, E. Saksman, V. Šverák, L. Székelyhidi, R. Tione, A. Volberg, H. Yang, *Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform*, arXiv:2609.28311, v1 Sep 23, 2026, v2 Oct 8, 2026. TeX sources of both versions read.
- Preprint, unrefereed, no journal reference (Dec 21, 2026). Automated assistance disclosed by the authors.
- v1 → v2: author list 15 → 20 names, new wording in the introduction, the function `u` of Lemma 4 renamed `v`, and the characterization of the transform corrected from S∘∂_z = ∂_z̄ (v1, wrong way round) to S∘∂_z̄ = ∂_z (v2). The proof is the same.
- Numbering (v2): Theorem 1, Corollary 2, Lemma 3 (row representation), Lemma 4 (scalar projection).

## 3. Match with the sheets

**Quoted (v2).** With Az = a₊z + a₋z̄, |A| = |a₊| + |a₋| and L(A) = |a₊|² − |a₋|² if |A| ≤ 1, L(A) = 2|a₊| − 1 if |A| > 1:

> **Theorem 1.** Let Q = ℝ²/ℤ², with |Q| = 1. For all A ∈ ℝ^{2×2} and all φ ∈ C^∞_per(Q; ℝ²) we have ∫_Q [L(A + Dφ) − L(A)] dx ≥ 0.

> **Corollary 2.** For every 1 < p < ∞, for every A ∈ ℝ^{2×2} and every φ ∈ C^∞_per(Q; ℝ²), ∫_Q [B_p(A + Dφ) − B_p(A)] dx ≥ 0. Moreover, the Beurling–Ahlfors transform satisfies ‖S‖_{L^p(ℂ;ℂ)→L^p(ℂ;ℂ)} = p* − 1 = (p−1)^{-1} for 1 < p ≤ 2, p − 1 for 2 ≤ p < ∞.

Here B_p(A) = [(p*−1)|a₊| − |a₋|](|a₊|+|a₋|)^{p−1} for 1 < p < 2 and [(p*−1)|a₋| − |a₊|](|a₊|+|a₋|)^{p−1} for p ≥ 2.

| Item of the sheet N015 | Paper | Match |
| --- | --- | --- |
| ‖T‖_{p→p} = p − 1 for p ≥ 2 (formula (0.1) of Volberg–Nazarov); restated for 1 < p < ∞ as p* − 1 | Corollary 2, all 1 < p < ∞ | yes, full range, equality (upper and lower bound) |
| Operator with symbol ξ̄/ξ, complex-valued functions on ℂ | S∘∂_z̄ = ∂_z, norm on L^p(ℂ;ℂ) | yes, same operator (a sign or a conjugation does not change the norm) |
| No restriction to real-valued or radial functions | all of L^p(ℂ;ℂ) | yes |

N016 asks how to use Burkholder's function b(x,y) = (|x| − (p−1)|y|)(|x|+|y|)^{p−1} for x = second order Riesz transform of φ, y = φ, when no subordination is available; its aim is to remove the factor 2 in ‖B‖_p ≤ 2(p−1). For p ≥ 2, with y = φ = ∂̄f and x = Bφ = ∂f, B_p(Df) = −b(Bφ, φ), so Corollary 2 at A = 0 reads **∫_ℂ b(Bφ, φ) dA ≤ 0 for every φ ∈ L^p(ℂ)**. This is the direct use of Burkholder's function that the source wished for, and it yields p − 1.

## 4. The proof, line by line

| Item | Verdict | What was checked |
| --- | --- | --- |
| Conventions: a₊ = ½((A₁₁+A₂₂) + i(A₂₁−A₁₂)), \|A\| = \|a₊\|+\|a₋\|, det A = \|a₊\|²−\|a₋\|², det(A¹,A²) = JA¹·A² | VALID | recomputed; also numerically on 20000 random matrices (error < 3·10⁻¹⁴) |
| G_z(A¹,A²) = det(z,A²) + z·(A¹−z); F = sup_{\|z\|=1}G_z = \|A²+JA¹\| − 1 = 2\|a₊\| − 1, convex | VALID | for \|z\|=1, G_z = z·(A¹+JᵀA²) − 1; A²+JA¹ = (A₂₁−A₁₂, A₁₁+A₂₂), whose length is 2\|a₊\| |
| **Lemma 3**: L(A) = sup{G_z : z ∈ S¹, or z = A¹ if \|A¹\| ≤ 1} | VALID | G_{A¹} = det A; det A − F(A) = (1−\|a₊\|)² − \|a₋\|² factors as stated; \|A¹\| = \|Aᵀe₁\| lies between the singular values \| \|a₊\|−\|a₋\| \| and \|a₊\|+\|a₋\|. Three cases checked by hand; random test, also next to the interface \|A\| = 1: error < 4·10⁻¹⁶ |
| L ≥ F everywhere; case \|A\| > 1 of Theorem 1 by Jensen | VALID | S¹ ⊂ Z(A¹); F convex and ∫Dφ = 0 |
| **Lemma 4**, set-up: C = {ξ ∈ W^{1,∞}_per : p+Dξ ∈ K a.e.} nonempty, closed, convex in L²; projection ζ, ∫h(ξ−ζ) ≤ 0 for ξ ∈ C, h = η−ζ | VALID (closedness not argued) | fix 5.1; the projection statement is the standard Hilbert space fact |
| Lemma 4, dichotomy: Dw = Dv or Dw ∈ ∂K a.e. | VALID WITH FIXES (cosmetic) | Dh = 0 a.e. on {h=0}. On {h>0}: H(y) ≥ b₀·y+ρ\|y\| gives c−w ≤ ε−ρr/2 < 0 on ∂B_r and c(x₀) = w(x₀)+ε; D[−H(x₀−x)] = (DH)(x₀−x) ∈ K; the maximum of two Lipschitz functions with gradients in K has gradient in K; ∫h(c−w)₊ > 0 contradicts the variational inequality. Mirror case and ball: fixes 5.2, 5.3 |
| Lemma 4, (6): ∫Dw·(Dv−Dw) ≥ 0 | VALID | translates of ζ lie in C; the sum of the two inequalities is −∫Δ_t h Δ_t ζ ≤ 0 after a change of variables; divide by t² and use dominated convergence (h, ζ Lipschitz, difference quotients bounded and convergent a.e. by Rademacher); then ∫(p+Dζ)·Dh = ∫Dζ·Dh since ∫Dh = 0 |
| Theorem 1, case \|A\| ≤ 1: Dw ∈ Z(Du¹) a.e. and L(Du) ≥ det(Dw,Du²) + Dw·(Du¹−Dw) | VALID | if \|Dw\| = 1, then Dw ∈ S¹; if Dw = Du¹, then \|Du¹\| ≤ 1 and Dw = Du¹ is the extra point of Z(Du¹) |
| ∫det(Dw,Du²) = det A | VALID | det(Dζ,Dθ) = ∂₁(ζ∂₂θ) − ∂₂(ζ∂₁θ) for ζ Lipschitz periodic and θ smooth periodic; the mixed terms have mean zero |
| **Theorem 1** | VALID | adding up: ∫L(Du) ≥ det A = L(A). Only φ Lipschitz is used |
| **Corollary 2**, quasiconvexity of B_p | VALID (proof by reference in the paper) | Mellin identities of Baernstein–Montgomery-Smith re-derived, Fubini justified, fix 5.4 |
| Corollary 2, upper bound for the norm | VALID (proof by reference) | fix 5.4: pointwise inequality of Burkholder re-proved, passage from the torus to ℂ, density |
| Corollary 2, lower bound | VALID (classical) | recomputed with f_α = z\|z\|^{−2α} for \|z\| ≤ 1, 1/z̄ for \|z\| ≥ 1: ‖∂f‖_p^p/‖∂̄f‖_p^p → (p−1)^p as α → 1/p for every p; duality gives 1/(p−1) for p < 2 |

So the inequality is proved for **every** A, **every** periodic Lipschitz φ and, through Corollary 2, **every** 1 < p < ∞. There is no smallness assumption, no large p, no class of special maps.

**Why it works, and why it does not prove too much.** The first component u¹ is replaced by the scalar function w closest to it in L² among functions with |Dw| ≤ 1. The term ∫Dw·(Du¹−Dw) has a sign because the constraint set is convex and translation invariant; the determinant keeps its mean because Dw is a gradient; and the pointwise dichotomy, which makes L(Du) ≥ G_{Dw}(Du) legitimate, comes from cutting off w with a cone, an operation available only for *scalar* functions. This last point is what fails for maps into ℝ⁴ (where Cassese, arXiv:2608.03488, Theorem 1.5, has rank-one convex p-homogeneous integrands that are not quasiconvex) and for B² (where ‖B²‖_p > p*−1).

## 5. Details supplied

**5.1 Closedness of C.** Let ξ_n ∈ C, ξ_n → ξ in L²(Q). Since K is bounded, Dξ_n is bounded in L^∞, so a subsequence of Dξ_n converges weakly-* to Dξ, and ξ ∈ W^{1,∞}_per. For each of countably many half-planes {z·e ≤ s} whose intersection is K, ∫g(p+Dξ_n)·e ≤ s∫g for all g ≥ 0 in L¹ passes to the limit. Hence p+Dξ ∈ K a.e.

**5.2 The case h(x₀) < 0.** The paper says "by changing signs". This is legitimate, because Lemma 4 is stated for an arbitrary compact convex K ∋ p: replace (η, ζ, p, K) by (−η, −ζ, −p, −K); then C becomes −C, the projection becomes −ζ, and h becomes −h. (An online machine review of v1 objects that C is not symmetric. The objection is unfounded, since K and p are changed too.) Explicitly: put c(x) = w(x₀) − ε + H(x−x₀), so Dc ∈ K. On ∂B_r(x₀), c − w ≥ −ε + ρr − ρr/2 > 0, while c(x₀) < w(x₀). Then min{w,c} = w − (w−c)₊ gives a competitor ξ = ζ − (w−c)₊ ∈ C with ∫h(ξ−ζ) = −∫h(w−c)₊ > 0, a contradiction.

**5.3 The ball.** Take r < 1/2, so that B_r(x₀) embeds in the torus. The function (c−w)₊ vanishes near ∂B_r(x₀) and is extended by zero and periodically.

**5.4 Corollary 2 in full.** Write x = |a₊|, y = |a₋|, s = x+y.

(a) *Quasiconvexity of B_p.* For 1 < p < 2, splitting ∫₀^∞ t^{p−1}L(A/t)dt at t = s,

∫₀^∞ t^{p−1}L(A/t)dt = (x²−y²)s^{p−2}/(2−p) + 2x s^{p−1}/(p−1) − s^p/p = (2/(p(2−p))) B_p(A).

For p > 2 put M = L − det, so M = 0 for |A| ≤ 1 and M = y² − (x−1)² for |A| > 1; then ∫₀^∞ t^{p−1}M(A/t)dt = (2/(p(p−1)(p−2))) B_p(A). (Both identities also tested numerically, relative error < 5·10⁻¹¹.) Since |L(X)| ≤ |X|² for |X| ≤ 1, |L(X)| ≤ 3|X| for |X| > 1, |M(X)| ≤ C|X|²1_{|X|>1}, these integrals converge absolutely and are O(|A|^p), so Fubini applies on Q × (0,∞). Apply Theorem 1 to A/t and φ/t, multiply by t^{p−1} and integrate; det is a null Lagrangian. For p = 2, B₂ = −det.

(b) *Pointwise inequality* (Burkholder). With α_p = p(1−1/p*)^{p−1}:
for p > 2, α_pB_p ≤ (p−1)^p y^p − x^p; for 1 < p < 2, α_pB_p ≤ (p*−1)^p x^p − y^p.
Proof for p > 2: normalize x+y = 1 and let g(y) = (p−1)^p y^p − (1−y)^p − α_p(py−1). Then g(1/p) = g′(1/p) = 0, and g″ = p(p−1)[(p−1)^p y^{p−2} − (1−y)^{p−2}] changes sign once, from − to +, at a point y₁ < 1/p. So g ≥ 0 on [y₁,1] by convexity. On [0,y₁] g is concave with g(y₁) ≥ 0 and g(0) = α_p − 1 ≥ 0, because (log α_p)′ = 2/p + log(1−1/p) > 0 for p ≥ 2 and α₂ = 1. For 1 < p < 2 the same argument works with q = p*−1 = 1/(p−1), α_p = p^{2−p}, double zero at x = (p−1)/p, and end-point condition q^{p−1} ≥ p^{2−p}. With s = p−1 this reads −s log s ≥ (1−s)log(1+s) on (0,1), and it holds because the difference is concave (its second derivative is (s−1)/(s(1+s)²)) and vanishes at 0 and 1.

(c) *From Q to ℂ.* Let f ∈ C_c^∞(ℂ). After a dilation (which multiplies the integral by a constant) the support lies in the unit square, so ∫_ℂB_p(Df) ≥ 0. With (b): ‖∂f‖_p ≤ (p−1)‖∂̄f‖_p for p > 2; for 1 < p < 2 one gets ‖∂̄f‖_p ≤ (p*−1)‖∂f‖_p, and applying this to f̄ exchanges the two derivatives. The set {∂̄f : f ∈ C_c^∞} is dense in L^p(ℂ): if g ∈ L^{p′} annihilates it, then ∂̄g = 0 in the sense of distributions, so g is an entire function in L^{p′}, that is, g = 0. As S is bounded on L^p (Calderón–Zygmund), ‖S‖_p ≤ p*−1.

## 6. N016: what about the heat extension itself?

Let f_t be the heat extension of f. Corollary 2 applies to f_t for each t, so ∫B_p(Df_t)dx ≥ 0 at every time. A "Bellman function" proof in the sense of the source would show that t ↦ I(t) = ∫B_p(Df_t)dx is nonincreasing. **This is not true in general** (own remark, numerical). Take p ≥ 2, f = z in the unit disc and f = 1/z̄ outside, and replace f in the disc |z−a| < r inside the unit disc by the stretch a + (z−a)|(z−a)/r|^{−2α}, 0 < α < 1/p. By Baernstein–Montgomery-Smith, Section 6, I(0) = 0. For p = 4, a = r = 1/2, α = 0.23 the computed values are I(0.0025) = 5.8·10⁻⁵, I(0.01) = 4.3·10⁻⁴, I(0.03) = 6.7·10⁻⁴, I(0.1) = 4.6·10⁻⁵ (two grids agree to 10⁻⁶; the same code gives |I| < 10⁻⁶ in the concentric cases, where I ≡ 0 because the heat flow preserves the class of these stretches). A second code, which convolves the derivatives of f instead of f, agrees within 2·10⁻⁵. So I first increases from 0 and then decays. (Added when the result was recorded, Dec 21, 2026, 22:16 PT: the sheet N016 now has a short proof that for every p ≠ 2 there is such an f with I(0) = 0 and I(t) > 0 for all large t. That proof has had one check only.) The obstruction described in the source is real for the monotone-in-time method; the paper avoids it by leaving the heat flow aside.

## 7. Attempts to refute; provenance and reception

Numerical tests (own code; integrals of piecewise affine periodic maps are exact):
- Minimization of ∫[Φ(A+Dφ)−Φ(A)] by quasi-Newton descent over piecewise affine periodic φ, Φ = L (1072 runs) and Φ = B_p, p = 1.5, 2.5, 3, 4, 6 (2609 runs), meshes 6² to 32², random, trigonometric, laminate and radial starts, A = 0 and random A, |A| < 1, = 1, > 1: the minimum is 0 up to rounding (worst −3·10⁻¹⁴).
- The same from 1337 perturbed *exact extremals* (A = a·Id, disjoint discs filled with radial stretches, zero excess energy), meshes up to 64²: no negative value (worst −2·10⁻¹⁶).
- Lemma 4 solved numerically on 64², 128², 256² meshes: ∫Dw·(Dv−Dw) > 0, the chain ∫L(Du) ≥ ∫G_{Dw}(Du) ≥ det A holds, and the area where neither alternative of the dichotomy holds halves with the mesh size.
- ‖∂f‖_p/‖∂̄f‖_p maximized over trigonometric polynomials (p = 4, 6, exact quadrature): 2.04 < 3 and 3.00 < 5 for degree ≤ 16.

Consistency with known facts:
- *Morrey's problem.* L is rank-one convex, so quasiconvexity of L contradicts nothing; a failure would have solved the 2×2 case. Baernstein–Montgomery-Smith (Section 8) had found no counterexample numerically. The known counterexamples (Šverák 3×2; Cassese 2×3, 4×2 and others) are not of size 2×2.
- *Lower bounds.* The real part has norm exactly p*−1 (Geiss–Montgomery-Smith–Saksman), which is ≤ ‖B‖_p; now there is equality. Dragičević's lower bound for B², (2p−1)(p−1)/(p+1) (4.2 at p = 4, recomputed from power functions), is below (p−1)², as it must be.
- *Quasiconformal maps.* The norm p−1 gives Df ∈ L^p for k(p−1) < 1, exactly Astala's sharp range, and invertibility of I−μS in the range of Astala–Iwaniec–Saksman; both are known to be true and optimal.
- *Weak type.* Theorem 1 gives |{|Sh| > λ}| ≤ (2/λ)‖h‖₁; the constants known from radial functions (1/log 2) and from laminates (2, Guerra) do not exceed 2.
- *Symmetric matrices.* Guerra (arXiv:2608.23388) proved the case φ = Du by a different method (Morse theory).

Reception (searches of Dec 21, 2026): no withdrawal, no erratum, no published objection; the only objection found is the machine review answered in 5.2. The public table of optimization constants maintained by T. Tao and collaborators lists the constant as settled (entry 54a, since Dec 7, 2026). Memana–Trudinger–Yung (arXiv:2610.19410, Section on the inequality for L_t) reprove the pointwise bound of Lemma 3 and Theorem 1 in their own notation, quoting Lemma 4, and use them; Braides–Kristensen–Scalabrino (2610.32444), Moen–Pérez Moreno (2610.31888), Cantero–Clop–Faraco–Horas (2611.23073) quote the result. A public Lean 4 formalization of all numbered results exists (repository lean4-iwaniec, November 2026). I read its formal statements: the definitions of a₊, a₋, L, B_p, of the transform (multiplier ξ̄/ξ) and of its norm (supremum over Schwartz functions) are faithful. I also **rebuilt it from source** (commit f310788a42, in `/tmp`): the build succeeds, and Theorem 1 and both parts of Corollary 2 depend only on the three standard axioms (propext, Classical.choice, Quot.sound). This is additional evidence; the verdict rests on the proof read in Section 4. The report of the formalization finds the same implicit steps as Section 5 and no error.

Sources opened: both versions of the paper; Baernstein–Montgomery-Smith (arXiv:math/9709215, Sections 1, 5, 6, 8); Guerra (arXiv:2608.23388); Cassese (arXiv:2608.03488). Kinderlehrer–Stampacchia, Chapter I, Lemma 2.1 and Theorem 2.3, was not available to me; it is quoted only for the existence and characterization of the projection onto a closed convex set, which is standard.

## 8. Comparison with the first check

First check: `sweep2_A.md`, blocks N015 and N016 (proposal SOLVED for both). Read after the text above was written.

- *Verdict:* the same for both problems. The outline of the proof there (steps 1–4) agrees with Section 4 in every formula; its Mellin identity ∫₀^∞t^{−p−1}L(tA)dt is mine after t → 1/t.
- *Where this check goes further:* the first check quotes Burkholder's pointwise inequality, the passage from the torus to the plane and the density argument; they are proved in 5.4. New here: closedness of the constraint set, the explicit mirror case and the answer to the online objection (5.2), the search for counterexamples from exact extremals, the comparison with the known failures of quasiconvexity in other sizes, and the rebuilt formal proof.
- *Small correction to the first check:* it says that the paper calls itself a preliminary version. This notice is in v1 only; v2 does not have it.
- *N016:* both checks note that the composition with heat extensions is not treated in the paper. Section 6 adds that the monotone-in-time version is false in general (numerical evidence), so the most obvious form of the literal route does not work.
- *Openness check* (quoted in the sheet N015): no conflict; it found no gap either.

## 9. Proposed text for the sheets

**N015.** *Literature status: SOLVED (preprint, checked twice in this project).* Agazzi, Astala, Bañuelos and seventeen coauthors [AAB] prove that the Burkholder–Šverák integrand L is quasiconvex on all 2×2 matrices (Theorem 1). By the Mellin transform argument of [BMS] this gives ∫B_p(Df) ≥ 0 and ‖B‖_p = p*−1 for all 1 < p < ∞ (Corollary 2). The proof is one page long: L(A) is a supremum of det(z,A²)+z·(A¹−z) over |z| = 1 and z = A¹, and z is chosen as the gradient of the L²-projection of the first component onto the functions with gradient in the unit disc. The preprint is unrefereed; automated assistance disclosed by the authors. Two independent checks found the proof complete (`catalog/recheck/second_check_N015_N016.md`).

**N016.** *Literature status: SOLVED as to its aim.* By [AAB, Corollary 2], ∫b(Bφ,φ)dA ≤ 0 for Burkholder's function b and every φ ∈ L^p(ℂ), p ≥ 2, without subordination and without heat extensions; this gives ‖B‖_p = p−1. The monotonicity of the same integral along the heat flow, the literal form of the question, fails in general (numerical example in the check).

- [AAB] A. Agazzi, K. Astala, R. Bañuelos, et al. (20 authors), *Sharp Higher Integrability Theory, Part I: The L^p-norm of the Beurling–Ahlfors transform*, arXiv:2609.28311v2 (2026), unrefereed.
- [BMS] A. Baernstein II, S. J. Montgomery-Smith, *Some conjectures about integral means of ∂f and ∂̄f*, Acta Univ. Upsaliensis Skr. Uppsala Univ. C Organ. Hist. 64 (1999), 92–109; arXiv:math/9709215.
