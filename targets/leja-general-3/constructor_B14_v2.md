Curated by Paata Ivanisvili

# N162, part B14, version 2: the first point — classical normalization |x_0| = max_K|z|, and generic first points

Constructor B, 30 December 2026. Version 2 of `constructor_B14.md`, prepared by the integrator: completion 6 of the hostile audit is carried out (`CHANGES.md`).
**STATUS.** Hostile audit (`audit_hostile_B14_B15.md`): Lemma 1, the Theorem and the Supplement VALID, no gap. Blind reconstruction (`blind_reconstruction_B14_B15.md`): both statements PROVED at level 1, with another construction. **Computer-assisted step:** the proof uses the inequality (F2) of [B10], certified with ball arithmetic, through [B10], [B12], [B13].
Supplement to `constructor_B10_v2.md`, `constructor_B12_v2.md`, `constructor_B13_v2.md` (= [B10], [B12], [B13]). Lemma 1 was tested numerically by the constructor (`code_B/farthest_tip.py`: five combs on a disc, 9000 random centres and directions, no exception) and by the auditor (`code_audit_B14_B15/farthest.py`, 18 000 trials, no exception).

## 0. Statement

In [B10], [B12], [B13] the growth was proved for the Leja sequences with one special first point x_0. Often a Leja sequence is normalized by |x_0| = max_K|z|. We show that this normalization is covered, for every position of the origin, and that the set of the first points for which the growth is not polynomial is large in the sense of Baire. For a compact set G let
 𝓕(G) := {x ∈ G: there is R_0 ∈ ℂ with |x−R_0| = max_{z∈G}|z−R_0|}.
Let F(n) := c(log n)^{5/4}(log log n)^{−1/2} be the function of [B12].

> **Theorem.** There are a continuum K ⊂ ℂ with connected complement and a set S ⊂ ∂K which contains 𝓕(K) and a dense G_δ subset of ∂K, such that for *every* x_0 ∈ S and every Leja sequence (τ = 1) of K which starts at x_0 there are infinitely many n with
>  min_{0≤k<n}|w_n′(x_k)| ≤ e^{−F(n)}‖w_n‖_K.
> In particular this holds for every Leja sequence of K with |x_0| = max_K|z|, also after an arbitrary translation of K.
>
> *Supplement.* For every A ≥ 1 the same is true with n^{−A} instead of e^{−F(n)} for a continuum K with connected complement which has bounded turning with a constant ≤ A²/c ([B13]).

It remains open whether S can be all of K, or all of ∂K.

## 1. Farthest points are tips

**Lemma 1.** Let K_h be a set as in [B10], Section 2 (with the numbers of [B10], [B12] or [B13]), and M ≥ M_0 (for [B12]: p ≥ p_0(𝒪)). [Only m ≥ C_aa² is used.] Let D(z) = |z−R_0| with R_0 ∈ ℂ, or D(z) = Re(ē_0z) with |e_0| = 1. Every point of K_h at which D attains its maximum over K_h is a tip.
*Proof.* Let b be such a point. K_h has more than one point, so b ≠ R_0. Put n := (b−R_0)/|b−R_0|, or n := e_0. For all z, D(z) ≥ D(b)+Re(n̄(z−b)); so
 (1.1) Re(n̄(z−b)) ≤ 0 for all z ∈ K_h.
Hence b ∈ ∂K_h, and b = z(𝓏_b), 𝓏_b = −s+iy in the collar, 0 ≤ s ≤ a, where either y = 2πl (b lies on a tooth) or s = a. The map 𝓏 ↦ z is univalent in B_𝓏(𝓏_b,m/20). With ω := (dz/d𝓏)(𝓏_b), Koebe's distortion theorem gives z(𝓏_b+h)−b = ω(h+O(|h|²/m)) for |h| ≤ m/100, with an absolute constant. Write n̄ω = |ω|e^{iψ}. By (1.1)
 (1.2) Re(e^{iψ}h) ≤ C_a|h|²/m, if |h| ≤ m/100 and 𝓏_b+h ∈ {Re 𝓏 ≤ −a}∪⋃_l{2πil−s′: 0 ≤ s′ ≤ a}.
h = −a is allowed, so cosψ ≥ −C_aa/m.
*(i) b lies on a tooth and is not a tip:* y = 2πl, 0 < s ≤ a. h = s±2πi leads to the neighbouring tips; so s·cosψ+2π|sinψ| ≤ C_a(a+7)²/m, and |sinψ| ≤ C_aa²/m (a ≥ 1). As m/a² is large, cosψ ≥ ½. h = s leads to the tip of the same tooth: s·cosψ ≤ C_as²/m, so ½ ≤ C_aa/m, a contradiction.
*(ii) b lies on ∂K^a, not on a tooth:* s = a, and h = iY is allowed for all real Y, |Y| ≤ m/100; with Y = ±1, |sinψ| ≤ C_a/m, so cosψ ≥ ½ as before. Let 2πl < y < 2π(l+1). h_1 := a−i(y−2πl) and h_2 := a+i(2π(l+1)−y) lead to two tips, and a is a convex combination of h_1 and h_2. So (1.2) gives a·cosψ ≤ C_a(a+7)²/m, a contradiction for m ≥ C_aa². ∎

## 2. Proof of the Theorem

We repeat the construction in [B12], Section 4 (i.e. [B10], Section 5), or in [B13], Section 4, but do not follow a single first point. Each set G_j (j ≥ 2) is a similarity image of ∂K_h (in [B12]) or of K_h (in [B13]) for a set K_h as in Lemma 1; let Ĝ_j be the corresponding image of K_h itself, a continuum with connected complement, and 𝒯_j the finite set of its tips. Proposition 6′ of [B12] and Proposition 3 of [B13] hold for *every* tip as the first point, with the same n = N+pM−1. So there is n_j ≥ j such that for every x_0 ∈ 𝒯_j every Leja sequence of G_j which starts at x_0 satisfies min_{k<n_j}|w_{n_j}′(x_k)| ≤ θ_j‖w_{n_j}‖, where θ_j := e^{−(3/2)F(n_j)} (in the supplement θ_j := n_j^{−A−1}). By choosing M large in each step (for the sets of [B12]: by choosing p large) we also get
 (2.1) every point of ∂Ĝ_j has a distance ≤ 2^{−j} from 𝒯_j.

*Claim.* For j ≥ 2 there is η_{j+1} ∈ (0,2^{−j−3}], η_{j+1} ≤ η_j/2, as small as we like, such that the following holds. Let G̃ be compact with a Hausdorff distance ≤ 3η_{j+1} from G_j, let x̃_0 ∈ G̃, and let x̃_0 ∈ 𝓕(G̃) or dist(x̃_0,𝒯_j) ≤ 3η_{j+1}. Then every Leja sequence of G̃ which starts at x̃_0 satisfies min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2θ_j‖w_{n_j}‖_{G̃}.
*Proof.* Otherwise there are G̃_ν → G_j and Leja sequences of G̃_ν with such first points x̃_0^ν (with 3/ν instead of 3η_{j+1}) for which this is false. For a subsequence the first n_j+1 points converge, and the limits are the beginning of a Leja sequence of G_j with the first point x_0 = lim x̃_0^ν and with |w_{n_j}′(x_k)| ≥ 2θ_j‖w_{n_j}‖ > 0 for all k < n_j. We show x_0 ∈ 𝒯_j; this is a contradiction. It is clear, if dist(x̃_0^ν,𝒯_j) → 0 for a subsequence. Let x̃_0^ν ∈ 𝓕(G̃_ν) with the centres R_ν. If R_ν → R_0 for a subsequence, then |x_0−R_0| = max_{G_j}|z−R_0|. If |R_ν| → ∞, we may assume −R_ν/|R_ν| → e_0; since |z−R_ν|−|R_ν| → Re(ē_0z) uniformly on bounded sets, Re(ē_0z) attains its maximum over G_j at x_0. These maxima over G_j are also the maxima over Ĝ_j (the functions are subharmonic and ∂Ĝ_j ⊂ G_j). So x_0 ∈ 𝒯_j by Lemma 1. ∎

*Further condition on η_{j+1}.* Near a tip x ∈ 𝒯_j the set Ĝ_j is a smooth arc which ends at x, and ℂ∖Ĝ_j is connected. So there is a curve from x to ∞ in ℂ∖Ĝ_j (except for x) which begins with a segment on which dist(z,Ĝ_j) = |z−x|. 𝒯_j is finite; hence, if η_{j+1} is small, there is for every x ∈ 𝒯_j a point z_x with |z_x−x| = (5/2)η_{j+1} which can be joined with ∞ outside the set {z: dist(z,Ĝ_j) ≤ 2η_{j+1}}.

Now G_{j+1} is constructed with a Hausdorff distance ≤ η_{j+1} from G_j. Let K_∞ be the limit of the G_j in the Hausdorff metric; its Hausdorff distance from G_j is ≤ Σ_{i>j}η_i ≤ 2η_{j+1}. Let K be the polynomially convex hull of K_∞, a continuum with connected complement, ∂K ⊂ K_∞. As in [B10], ‖P‖_K = ‖P‖_{K_∞} for polynomials P, and a Leja sequence of K whose first point is in K_∞ is a Leja sequence of K_∞. Put
 S′ := ⋂_{J≥2}⋃_{j≥J}{x ∈ ∂K: dist(x,𝒯_j) < 3η_{j+1}}, S := 𝓕(K)∪S′.

*(a) The growth.* The functions D of Lemma 1 are subharmonic and have no local maximum in the interior of K; so 𝓕(K) ⊂ ∂K ⊂ K_∞, and 𝓕(K) ⊂ 𝓕(K_∞). Let x_0 ∈ S. By the Claim with G̃ = K_∞, for all j ≥ 2 (if x_0 ∈ 𝓕(K)) or for infinitely many j (if x_0 ∈ S′) every Leja sequence of K which starts at x_0 satisfies min_{k<n_j}|w_{n_j}′(x_k)| ≤ 2θ_j‖w_{n_j}‖_K, and 2θ_j ≤ e^{−F(n_j)} (or ≤ n_j^{−A}) for large j.
*(b) S′ is a dense G_δ subset of ∂K.* It is a G_δ set by definition. Let x ∈ ∂K, ε > 0, J ≥ 2. There is z_0 ∉ K with |z_0−x| < ε/10, and z_0 can be joined with ∞ by a curve outside K; this curve has a positive distance from K_∞, so for large j it does not meet G_j, i.e. z_0 ∉ Ĝ_j. As x ∈ K_∞, there is g ∈ G_j with |g−x| ≤ 2η_{j+1} < ε/10. The segment [g,z_0] contains a point of ∂Ĝ_j, and by (2.1) there is a tip τ ∈ 𝒯_j with |τ−x| < ε/2, if j ≥ J is large. There is k ∈ K_∞ with |k−τ| ≤ 2η_{j+1}. The point z_τ of the further condition can be joined with ∞ outside {dist(·,Ĝ_j) ≤ 2η_{j+1}} ⊃ K_∞; so z_τ ∉ K. The segment [k,z_τ] lies in B(τ,3η_{j+1}) and contains a point y ∈ ∂K. So y ∈ ∂K, dist(y,𝒯_j) < 3η_{j+1} and |y−x| < ε/2+3η_{j+1} < ε for large j. So each of the open sets ⋃_{j≥J}{…} is dense in ∂K, and S′ is dense by Baire's theorem.
The bounded turning in the supplement is proved in [B13], Section 4. ∎

## 3. Remarks

1. The first point enters the proofs of [B10], [B12], [B13] only through the condition that it is a tip. If x_0 is not a tip, the first node is an additional charge at an arbitrary place of K_h. In numerical experiments with a comb (`code_B/comb_defect.py`, 800 teeth, three runs with first points on the base curve and in the middle of a tooth) the Leja process still visited only unvisited tips until these were exhausted; so S = K is plausible for a suitable K, but it is not proved.
2. *One number n_j for all first points.* For different origins the farthest points lie on different teeth. This does no harm: every tip is admissible as the first point, with the same n = N+pM−1 (hostile auditor, Section 3.1).
3. *Tips are not swallowed by the hull.* This is the delicate point in part (b): K is a hull, and a tip of G_j could lie in its interior. The point z_τ in front of the tip has a path to ∞ outside the 2η_{j+1}-neighbourhood of Ĝ_j, so it does not belong to K.
