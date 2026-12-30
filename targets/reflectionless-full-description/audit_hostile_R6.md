Curated by Paata Ivanisvili

# Hostile audit of constructor_R6.md (N060, Theorem F)

Text: EX/targets/reflectionless-full-description/constructor_R6.md, md5 ceb2faf494c19aaf58192eca61a0ed0b. Auditor: the reader who audited R2 and integrated R, R2, R3 (not the reader of R4, R5). Started Wednesday 30 December 2026, 01:04 PT. Rules: briefs/CHECK_BRIEF.md. No blind report on R6 was opened.

## Verdict

**Theorem F is VALID. The Corollary of Section 6 is VALID WITH FIXES** (its statement is true; the proof has a gap, and the consequence "not described by finitely many parameters" needs an exact form; complete replacement in issue 1). No fatal error was found.

| Claim | Verdict |
|---|---|
| Lemma F.1 (lattice stiffness, Green function) | VALID |
| Lemma F.2 (the force is analytic between the weighted spaces) | VALID |
| Lemma F.3 (base configuration, one simple critical mode) | VALID (one identity to be added, issue 3) |
| Theorem F(a) | VALID; the reference to [R1], Section 7, needs three lines for n ≥ 2 (issue 2) |
| Theorem F(b), (c) | VALID |
| Corollary, "not a countable union of finite-dimensional sets" | VALID WITH FIXES (issue 1) |
| "Outside the symmetric class the ordered masses do not determine the measure" | VALID (mu_{om,eps} and mu_{om,eps'}, \|eps\| ≠ \|eps'\|, have the same masses and are not congruent; they are not similar either, because the spacing tends to 1 at infinity for both) |
| Numbers in Section 7 | confirmed at eps → 0 by an own program |
| FINAL_FORM.md | the table needs corrections in row 2, the paragraph "Reading" in two of its three statements; see below |

## Steps checked

| Step | What I checked | Result |
|---|---|---|
| F.1, symbol | b(z) = 2βc_1Σv^{−1−β}(1−cos zv); expansion of Li_{1+β}(e^{iz}) at 0 gives c\|z\|^β + even analytic, c > 0; b is smooth and > 0 off 2πZ | correct |
| F.1, decay | G_0(v) = (2π)^{−1}∫e^{izv}/b: O(<v>^{β−1}); difference: symbol (e^{iz}−1)/b ~ \|z\|^{1−β}, O(<v>^{β−2}); no boundary terms (periodicity) | correct |
| F.1, bounds for π | convolution of <·>^{−p}, <·>^{−q} with (p,q) = (1−β,1+β) and (2−β,1+β); cases \|i\| < \|j\|/2, \|i−j\| < \|j\|/2, rest | correct; δ_1 = min(2−β,1+β) > 1 for all β in (0,1) |
| F.1, H_0G_0f = f | f in l_γ is summable (γ > 1), so f^ is continuous and f^/b is in L¹; H_0 is a convolution with a summable kernel; symbols may be multiplied | correct; π → 0, so PP contains no constants and vertical translations are fixed |
| Section 3, G^i | own computation: G^i = −k∇_θ(V∘X_i), V the potential, X_i(θ) = (θ/k,p_i+h_i(θ)); only differences of V converge, but that is enough; gradients form a closed subspace of C^α | correct |
| F.2, self-force | with v = rω and the signed quotient (h_i(θ)−h_i(θ−rω))/r the kernel is sgn(r)\|r/k\|^{−s}(ω,kq)(1+k²q²)^{−(s+1)/2}, times r^{n−1}dr: exponent −1−β, factor k^β; this is the one-dimensional lemma with 1+β for s, α in (0,1−β), η = β+α, uniform in ω | correct |
| F.2, weights | an analytic map f with f(0) = 0 and a uniform radius acts on sequences with the weight <i>^{−γ}, since <i>^{−mγ} ≤ <i>^{−γ} | correct |
| F.2, T_1 | multiplier of the kernel in u at kν ≠ 0 is a Bessel function K_μ(k\|ν\|\|D\|) times powers; mean zero of h_j, σ_j removes ν = 0; Σ_je^{−k\|D\|/4}<j>^{−γ} ≤ C<i>^{−γ} | correct |
| F.2, T_2, T_3 | ∫\|(u,D)\|^{−s−m}du = C\|D\|^{−β−m}. The mean of T_2 is of exact order \|D\|^{−1−β}, so γ = 1+β is the largest possible weight, and it is attained | correct |
| F.2 (1) | M_i/c_1 = w_*[i^{−β} − βΣ_m(i+m)^{−1−β}] + O(w_*²i^{−1−β}); the sum over m = 1/2, 3/2, … is the midpoint rule for ∫_i^∞, error O(i^{−2−β}) | correct; the shift w_*/2 is exactly what cancels the term w_*i^{−β} |
| F.2 (2) | Σω_j[k(q_i−q_j)−k(q_i)]: \|j\| < \|i\|/2: \|i\|^{−1−β}Σ\|j\|\|ω_j\|; the rest O(\|i\|^{−2−β}) | correct; Σω_j = 0 is needed and assumed |
| F.2 (3), (4) | light layer; opposite sides: Σ_{ij<0}(\|i\|+\|j\|)^{−2−β}(\|π_i\|+\|π_j\|); order m ≥ 2: near part <i>^{1−β−mδ_1}, and 1−β−2δ_1 < −1−β because δ_1 > 1; far part Σ_{\|v\|>\|i\|/2}<v>^{−2−β} | correct for every β in (0,1), also for the polarized (bilinear) terms, which gives (1) |
| F.3 (i) | at w_* = 0, ω = 0: ∂M_0/∂p_0 = −βc_1Σ_J\|j\|^{−1−β} < 0, ∂M_i/∂p_0 = 0 (i in J), ∂M/∂π = −H_0, of norm 1 with norm 1 inverse by definition of PP; ∂M_0/∂π bounded on PP; perturbation O(w_*+\|ω\|+\|z\|) uniformly in w_*; residual O(w_*+\|ω\|) | correct; the smallness needed in F.2 does not depend on w_*, so the zero lies in the domain of F.2 |
| F.3 (ii), diagonal | F_y: w_ih∫(1−cos ξ·u)\|u\|^{−s−1}du = w_ic_2ξ^{s+1−n} = w_ic_2ξ^{1+β}; flat neighbours −S_i; G: potential of order β−1; no a_i in the second row because M_i = 0 at the base point | correct |
| F.3 (ii), non-critical blocks | i in J: ξ ≥ k_- → ∞; i = 0, \|ν\| ≥ √2: w_*c_2ξ^{1+β} ≥ (√2/1.1)^{1+β}S_0 > S_0 (n = 1: \|ν\| ≥ 2) | correct |
| F.3 (ii), \|ν\| = 1 | even and permutation invariant functions with frequencies ±e_l: one-dimensional, spanned by S | correct |
| F.3 (ii), smallness | couplings of the row 0 are divided by w_*; they are O((1+k)²e^{−k\|p_j\|/2}), \|p_j\| ≥ 1/2, k_- ~ w_*^{−1/(1+β)}; so w_*^{−1}e^{−k_-/8} → 0 | correct |
| F.3 (ii), d(k) | Schur complement, derived again below (point 2); d(k_-) < 0 < d(k_+), d' ≥ (1+β)1.1^{−1−β}S_0/k_+ − small > S_0/(2k_+) since (1+β)1.1^{−1−β} ≥ 1/1.1 | correct |
| F.3 (ii), Hölder spaces | L_k = (isomorphism, diagonal in i with bounds uniform in i) + (multiple of h_0 ↦ h_0, compact) + (couplings, small and smoothing); so Fredholm of index 0; the kernel is found on Fourier coefficients (allowed, elements are functions); so isomorphism for k ≠ k_c | correct |
| F.3 (ii), transversality | (dL_k/dk)e is not in the range: with the left null vector ℓ one has ℓ(L_k'e) = d'(k_c) ≠ 0 (point 2) | correct; the text says only "simple", the identity should be added (issue 3) |
| Section 5, bifurcation | Ψ analytic since Φ(ω,k,z(ω)) = 0; derivative in (k,ψ): block diagonal, means ↔ (p_0,π), oscillating parts ↔ (h,σ); e not in Z_1; so an isomorphism R × Z_1 → Y_1 × Y_2. L_k e' uses z(0) independent of k | correct |
| (a) diffuse, growth | μ(B(X,r)) ≤ C(r^n+r^{n+1}); 1−s > −n; Σ over dyadic shells R^{−s−1+n+1} = R^{−β} | correct |
| (a) reflectionless | [R1], Section 7, is written for curves in the plane; I derived it again for n ≥ 2 (polar coordinates, cut-off in each direction) | correct after the obvious changes (issue 2) |
| (b) | components of the support = layers; a continuous path stays in one component; bounded distance gives R_t = diag(R_t',1); c_t = 0 by the mean of h_0; the spectrum of h_0(k·) is countable and invariant under R_t'^T, so R_t'^T fixes ke_l; then translations: exp(iktv_l) = 1 for all t | correct for all one-parameter groups of rigid motions, also screw motions in d ≥ 3 |
| (c) | g maps layers to layers, preserves or reverses the order, mean densities are invariants; the light layer is the only one below 1/4; \|ε\|/2 is the modulus of the Fourier coefficients of lowest frequency | correct; ε = 0 included |
| Corollary, ω(t) | indices 2m±1/2 are different elements of J; sum 0; <j>³m^{−5} → 0, so t ↦ ω(t) is continuous from the product topology; t ↦ μ_{ω(t),ε} is vaguely continuous; reflection excluded by the support of ω(t) | correct |
| Corollary, "homeomorphism onto its image" | a continuous injection of a compact space is an embedding only into a Hausdorff space. The quotient of the measures by the non-compact group of rigid motions is not a Hausdorff space in general | gap, to be fixed (issue 1); the statement is true, proof below |
| Section 7 (numbers) | own program (Bessel functions, Hurwitz zeta) for the linearization, w = (0.2,1,1) and (0.2,1.2,0.9): exactly one critical k in [2,9]: 4.329032 and 4.472885; the table of R6 extrapolated to ε = 0: 4.329073 and 4.472924; kernel a_1/a_0 = −0.00465; −0.00225, −0.00702; p_1 = 0.823588; 0.901642 | agrees (the values of k in R6 are again too large by about 10⁻⁵, as in R1) |

**Order of the constants.** β, n; α, η, γ, δ_1; the constants of F.1 and of the mean part of F.2 (independent of w_*); w_*; then ξ_0, k_±, k_c; the radius of analyticity of F.2 for k in [k_-,k_+]; then del and eps_0 from the implicit function theorem. Consistent.

## Points that decide the validity, with my own derivation

**1. No compatibility condition for the vertical forces.** In the periodic case ([R1], [R3]) the sum of the forces over a period vanishes, and one equation has to be dropped. Here one could fear the same: formally Σ_iw_iM_i = 0. But the sum converges only conditionally in (i,j). For π = G_0f one has Σ_i(H_0π)_i = Σf_i, which need not be 0: π decays only like f^(0)|j|^{β−1}, and the flux Σ_{|i|≤N}Σ_{|j|>N}|i−j|^{−1−β}(π_i−π_j) tends to a constant multiple of f^(0). This works because 1/b is integrable, that is, because β < 1. So M maps onto R × l_γ, and there is no lost equation. Also no unknown is lost: PP contains no constants, and p_0 is a separate unknown with ∂M_0/∂p_0 < 0.

**2. The critical mode is simple and is crossed with speed ≠ 0.** Fix |ν| = 1 and write the block of L_k on (a_0; all other coefficients) as [[δ(k),R],[C,N]] with δ = w_*c_2k^{1+β}−S_0. After division of the rows by w_ik^{1+β}, w_ik^{β−1} the part N is a diagonal, bounded above and below, plus an operator of norm ≤ Cw_*^{−1}e^{−k_-/8}; so it is invertible on the sequences with the weight <i>^{−γ}. Let e_k = (1,−N^{−1}C), ℓ_k = (1,−RN^{−1}), d = δ−RN^{−1}C. Then L_ke_k = (d,0), ℓ_kL_k = (d,0). At d = 0 differentiate ℓ_kL_ke_k = d: since ℓ_k' = (0,*) and e_k' = (0,*), the terms ℓ'L e and ℓL e' vanish, so ℓ(L_k'e) = d'(k_c) > 0. The range of L_{k_c} is the kernel of ℓ (applied to the |ν| = 1 coefficients), so (dL_k/dk)e is not in the range. Together with the Fredholm property in the Hölder spaces this is what the implicit function theorem needs. The check with an independent program (table, last row) confirms the matrix, the root and the kernel.

**3. The corollary.** See issue 1.

## Issues

**1. (to be fixed; Corollary in Section 6)** *Gap.* "The cube is compact, so this is a homeomorphism onto its image" needs that the image is a Hausdorff space. The quotient of the space of measures by the non-compact group of rigid motions is not Hausdorff in general (for instance, vertical translates of a measure mu_{om,eps} converge to a product). *Second point.* "No description by finitely many real parameters" is not implied by the corollary if the parametrization is only continuous: the Hilbert cube is a continuous image of [0,1] (Hahn–Mazurkiewicz). The exact form is needed, as in Corollary D' of R3. *Complete replacement:*

> **Corollary.** Let eps ≠ 0 be small. (i) Let (nu^i_t), t in O_i, i = 1, 2, ..., be countably many families of locally finite measures on R^d, O_i open in R^{n_i}, n_i arbitrary (not necessarily bounded), such that t ↦ ∫f dnu^i_t is locally Lipschitz for every Lipschitz f with compact support. Then there is om such that mu_{om,eps} is not the image of any nu^i_t under a rigid motion. (ii) The set of the reflectionless measures without a one-parameter symmetry group, modulo rigid motions, with the quotient of the vague topology, contains a subset homeomorphic to the Hilbert cube.
>
> *Proof.* Let Q = [0,1]^N, om(t) as in the text, mu_t = mu_{om(t),eps}. The map t ↦ mu_t is continuous and injective from Q into the metrizable space of all locally finite measures with the vague topology; so K = {mu_t} is homeomorphic to Q.
> (i) Let f_1, f_2, ... be Lipschitz functions with compact support whose integrals determine a measure. As in the proof of Corollary D' of R3, (t,g) ↦ ∫f_m d(g_#nu^i_t) is locally Lipschitz on O_i × G, G the group of rigid motions. Cover the disjoint union of the sets O_i × G by countably many compact sets P_1, P_2, ... on each of which all these functions are Lipschitz; let L_m(r) be the Lipschitz constant and B_m(r) the maximum of the m-th function on P_r, and A_m its maximum on K. Choose c_m > 0 with c_m(A_m+L_m(r)+B_m(r)) ≤ 2^{−m} for all r ≤ m, and put Theta(mu) = (c_m∫f_m dmu)_m. Then Theta is a homeomorphism of K onto a compact subset of l^infinity, and Theta(g_#nu^i_t), as a function on P_r, is Lipschitz with values in l^infinity. So its image T_r is compact and has finite Hausdorff dimension, hence finite topological dimension. If the assertion were false, Theta(K) would be the union of the compact sets Theta(K) ∩ T_r. By Baire's theorem one of them would have an interior point in Theta(K), which is homeomorphic to Q; but every non-empty open subset of Q contains cubes [0,1]^N for all N, a contradiction.
> (ii) Let p be the quotient map; it is open. We show that the inverse of the continuous bijection Q → p(K), t ↦ p(mu_t), is continuous. As p is open and the space of measures is metrizable, p(K) is first countable, and p(mu_{t_i}) → p(mu_t) implies that there are rigid motions g_i with (g_i)_#mu_{t_i} → mu_t. Every subsequence has a further one with t_i → t'. Let (x_i,y_i) = g_i^{−1}(0). The measure mu_{t_i} is invariant under the translations by (2pi/k_i)Z^n × {0}, so we may assume that x_i is bounded. If |y_i| → infinity along a subsequence, then, because w_j → 1, h_j → 0, sigma_j → 0 and p_{j+1}−p_j → 1 as |j| → infinity, uniformly in t, a subsequence of (g_i)_#mu_{t_i} converges to the image of m_n × sum_{j in Z}delta_j under a rigid motion. This is a product and mu_t is not, a contradiction. So y_i is bounded, the g_i lie in a compact set, g_i → g along a subsequence, and mu_t = g_#mu_{t'}. By Theorem F(c), t' = t. So t_i → t. QED

By (ii) the set modulo rigid motions is not a countable union of subsets that are metrizable and finite-dimensional (Hurewicz: the Hilbert cube is not such a union). In the header, in the first bullet of Section 6 and in the sheet text "not described by finitely many parameters" and "families" should refer to (i) or (ii).

**2. (to be fixed, small; Section 5(a))** "[R1], Section 7, applies word for word" is not quite right for n ≥ 2, because that section treats a curve in the plane. Add: *in polar coordinates u = r om on the layer the domain |X−X'| > delta is, in each direction om, r > delta' + O(delta^{1+eta}) and r < −delta' + O(delta^{1+eta}), delta' = delta(1+k²(om·∇h_i)²)^{−1/2}; so it differs from a domain that is symmetric in every direction by a set on which |K|r^{n−1} ≤ Cdelta^{−1−beta} and whose length in r is O(delta^{1+eta}), which gives O(delta^{alpha}); the symmetric part converges at the rate O(delta^{alpha}) by the proof of Lemma F.2. For fixed J, int_{S_J,|X−X'|>1}|X−X'|^{−s}dmu(X') < infinity because s > n. For large J the set S_J contains exactly the layers |j| ≤ J, because p_J+p_{−J} → 0.*

**3. (cosmetic; Lemma F.3(ii))** Add the identity ℓ(L_k'e) = d'(k_c) (point 2 above) as the proof of "(dL_k/dk)e is not in the range".

**4. (cosmetic)** Theorem F(a): for |ν| = 1 the class SS contains only S, so the h_0-component of e is exactly S; "S+(small terms without S-component)" can be replaced by "S". Section 6, second bullet: "complete invariants only within the class" should read "complete invariants within the class ...; outside it they do not determine the measure" (nothing is proved for other classes). Section 7: the values of k are too large by about 4·10⁻⁵ (compare the errata of R1).

## FINAL_FORM.md, sentence by sentence (md5 f2dc19c51772428a2a79caa013813dec)

R4 and R5 are audited by other readers; for them I only compared the table with the statements in the texts.

| Sentence | Judgement |
|---|---|
| "Reflectionless measures ... are the critical points of the renormalized Riesz energy under displacements of mass." | Correct with two additions: the displacement field f(X)v has compact support, and ∫f dμ = 0 (the centre of mass is fixed). Without the second condition one would get "field = 0" instead of "field = constant". With both, the derivative of the energy along X ↦ X+tf(X)v is −v·<R(f mu),1>_mu, and it exists because mu is diffuse |
| Row 1, local minimizers | Agrees with Theorem M of R5 (c > 0, mu ≠ 0). "Local" means there: against all changes with compact support that keep mass and centre of mass, not only small ones; say so. State: audit running |
| Row 2, hyperplanes: "exactly one measure for every ordered mass datum, up to similarity" | **To be corrected twice.** (a) Only data of infinite total mass occur; with finite mass there is only one hyperplane with a constant weight (two atoms, for instance, are impossible). (b) Not "up to similarity": a dilation of R^d multiplies all weights by b^{1−d}. The freedom is y ↦ p+by in the normal variable. "Audited: VALID; blind: proved" is correct |
| Row 3, spheres and cylinders: "the same statement" | Agrees with Theorems E, E′ of R4 with the same correction (infinite mass). Here dilations of R^m do keep the masses, because the spheres carry probability measures. State: audit running |
| Row 4, no one-parameter symmetry | Correct. "Exists for every d and s": d ≥ 2, d−1 < s < d. "Not a countable union of finite-dimensional sets": correct modulo rigid motions, in the form of the corollary in issue 1. "Ordered masses do not determine the measure": correct (mu_{om,eps} for different \|eps\|). New state: hostile audit VALID WITH FIXES (this report) |
| Row 5, near the lattice of equal hyperplanes | Correct. For d ≥ 3 these measures still have a (d−2)-dimensional translation symmetry. R3 has passed the blind reconstruction as well |
| "Reading: the problem ... has the answer 'ordered masses' exactly as far as the problem is one-dimensional." | "As far as" is proved (R2; R4 if confirmed). "Exactly" is an interpretation: proved is that outside these classes there are examples in which the masses do not suffice (R, R3, R6) |
| "Beyond that the solution set is infinite-dimensional in an essential way" | **Not correct as written.** Inside the one-dimensional classes the solution set is infinite-dimensional too (the masses are free). In R6 the infinitely many parameters are again the ordered masses, and only one more parameter, the amplitude, appears. Whether the reflectionless measures with *given* ordered masses can form an infinite-dimensional set is not shown |
| "and rigidity returns only under stability" | **Not correct.** "Only" is wrong: if the field is continuous and bounded (or satisfies the growth condition), then mu = c m_d or a half-space measure, without any minimality (sheet, item (33)); and products with full support are c m_d. "Stability" is not what R5 treats: it treats minimizers under changes with compact support, not the second variation under small displacements |
| "Open: a parametrization of all ... without a (d-1)-dimensional symmetry" | Correct |
| "whether full support implies c m_d without symmetry" | Correct; known for products and for continuous fields with the growth condition |
| "reflectionless measures supported in a slab (is the support in one hyperplane?)" | Correct as an open question in general. Known for products (sheet, item (5)). A partial answer is easy, see below |

**Partial answer to the slab question (my remark, not in the texts).** Let mu be reflectionless with supp mu in {|y| ≤ A}. Then all integrals with K_y converge absolutely, and there is a constant c with ∬K_y(X−X')[f(X)−f(X')]dmu dmu = 2c∫f dmu for all f in Lip_0. Take f = φ_R(x')²(y−m), where φ_R is a cut-off to |x'| ≤ R and m makes ∫f dmu = 0. With D_R = ½∬(φ_R²+φ_R'²)(y−y')²|X−X'|^{−s−1}dmu dmu the Cauchy–Schwarz inequality gives D_R ≤ CA²∬(φ_R−φ_R')²|X−X'|^{−s−1}dmu dmu. If mu(B(X,r)) ≤ Cr^{d−1} for r ≥ 1 and ∫_{B(X,1)}|X−X'|^{1−s}dmu(X') ≤ C for all X in the support, the right side is O(R^{d−2−beta}). So for d = 2 the support lies in one line; and for every d it lies in one hyperplane if mu is periodic in all directions x' (then D_R ≥ cR^{d−1} unless D_R = 0). For d ≥ 3 without periodicity the question remains.

**Corrected version of the text below the table.** *Reading: in the classes in which the problem is one-dimensional (a connected group of isometries with (d−1)-dimensional orbits), the answer to "describe all" is: the ordered masses, with infinite total mass, or one single hyperplane. Outside these classes there are many more reflectionless measures, also without any continuous symmetry, and the ordered masses do not determine them; the known examples have at least one further parameter. The measures that minimize the energy under changes with compact support, and those with a continuous field (bounded or with a growth condition), are only the multiples of m_d and the half-space measures.*

## Consistency tests of the statement

- Jaye and Nazarov (arXiv:1309.6661, Proposition 1.3) show that for s in (d−1,d) there are no non-trivial reflectionless measures. Their definition requires mu(B(x,r)) ≤ Cr^s and boundedness in L²(mu). The measures of Theorem F have mu(B(x,r)) ~ r^{d−1} for small r; no contradiction.
- Virial identity: a finite number of layers, periodic in x', is impossible unless they all coincide with one hyperplane (see the remark on slabs). Theorem F uses infinitely many layers in both directions; the compression from outside, which holds the light layer, needs them.
- Sheet item (33): the field of a reflectionless measure that is neither c m_d nor a half-space measure is discontinuous or grows fast. Here the field is unbounded near every layer: at the distance t from a layer its normal component is about ±c_1w_jt^{−β}.
- Infinite Wolff energy (item (35)): layers of dimension d−1 < s have it.

## The question of the sheet, and what is open

The source asks for a full description of all reflectionless measures. Theorem F does not give one. It shows that the measures without any continuous symmetry are at least as many as the sequences of masses, and that for them the ordered masses are not enough. Open: a description of these measures; whether the measures with given ordered masses can form an infinite-dimensional set; the slab question for d ≥ 3; full support without symmetry.

## Novelty and credit (two short searches)

I found no example of a reflectionless measure of this kind in the literature; the sources on reflectionless measures for s in (d−1,d) list only products. The method is bifurcation from a simple eigenvalue as in Cabré, Fall and Weth, and the closest known construction is that of Minlend, Niang and Thiam (hypersurfaces with constant nonlocal mean curvature near infinitely many parallel slabs, periodic in all horizontal directions). A critical mode that is isolated because one layer of a periodic structure is different is standard in physics ("defect modes" of layered media, for instance Figotin and Gorentsveig, Phys. Rev. B 58 (1998), 180) and in the theory of periodic Schrödinger operators (Hoefer and Weinstein, arXiv:1009.0922; Duchêne, Vukićević and Weinstein, arXiv:1407.8403). The combination with free masses, and the infinite-dimensional family, are new as far as I can tell.

Finished: 30 December 2026, 01:13 PT. Program: own check of the linearization (Bessel functions and Hurwitz zeta), stored as code_audit_R6/lin.py next to this report.
