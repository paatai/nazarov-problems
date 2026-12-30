Curated by Paata Ivanisvili

# N234 and N129 on measurable sets: ideas of the coordinator (29 December 2026, not checked, not audited)

Setting: p = sum of n exponentials with real frequencies, |p| ≤ 1 on I∖G, |G| = x, H = (1/n) log|p|. Wanted: sup H ≤ B(x) + o(1), B(0+) = 0.

**New theorem to use** (`targets/turan-exact-l2/constructor_A.md`, in check): for n complex frequencies with Im λ ≤ 0 and an interval [a, b],
|p(0)|² ≤ κ_n(a,b) ∫_a^b |p|², κ_n = value for polynomials of degree n−1 (Theorem 1); one polynomial q of degree ≤ n−1 with q(0) = p(0) and
∫_a^b|q|² ≤ ∫_a^b|p|² for ALL a ∈ [0, b) (Theorem 2). So for two intervals the polynomials are extremal, for every n.

1. *Arithmetic progression of shifts in the rank inequality* (Section 7, item 5 there). With shifts a_i = iv only the points x_0 + kv, 0 < |k| < r, matter;
 for random v one needs r·D ≤ c (D = density of the w-neighbourhood of {|p| > A} in a window around x_0) instead of r²D ≤ c.
 So the local degree above the level A at scale w is ≤ C n D, not C n √D.
2. *One scale at a time.* M(ℓ) = maximal height of bumps of scale ≤ ℓ (scale v(y) = largest v such that {H > H(y) − θ} has density ≥ 1/2 in [y−v, y+v]).
 Then M(Rℓ) ≤ M(ℓ) + C_R·(density of bumps of scale ≥ ℓ and height ≥ M(ℓ) in the best window) + o(1). To be proved: a kernel operator with at most m
 large singular values and a good set of proportion 1/2 gives growth ≤ e^{Cm}·poly(n). The only enemy is accumulation over an unbounded number of scales.
3. *Trace bound.* tr W_G = |G| n, so at most 2|G'|n independent functions of H_Λ are concentrated on a set G' (exact for the group version).
 S_σ(F) = log det(1 + σ^{-2} W_F) is monotone, submodular and translation invariant (Shearer-type bounds).
4. *Discounting coarser bumps.* At level k use p∗β with β ∈ L²(0, v_k) orthogonal to polynomials of degree ≤ j; if p is smooth at scale v_k on the coarser
 bumps, these functions live only on the level-k bumps (measure ζ_k), so the height increment is δ_k ≤ C ζ_k and Σ δ_k ≤ C x.
 Remaining case: coarse bumps that oscillate with ≥ c δ_k n separated frequencies at finer scales.
5. *Torus model* (independent variables, n-term sum f, |f| ≤ s on a set of measure 1−x). For "caterpillar" structures f_j = z_j^d (f_{j−1} + ζ_j(z_j)) one
 fibre z_0 has good measure ≥ 1−x, so f_{j−1} is within s of a constant without inflation of x; then ζ_j + const ≤ 2s on measure 1−2x and its
 coefficients are ≤ 2s·e^{b_1(2x)(e_j+1)}. So B(x) ≤ b_1(2x) uniformly in the number of levels. General trees are open; naive induction inflates x at each
 level. Independence gives rigidity (Kolmogorov–Rogozin type).
6. *For the polynomial comparison on measurable sets.* For bounded normalized spread E may be replaced by a union of N intervals, N fixed, n → ∞; missing is
 an analogue of the exact interval theorem for finite unions. Induction in the left end point t of E ∩ [t, T]: adding mass at the base point preserves the
 bound; the problem is the free evolution through gaps. m_θ(s) = 1/⟨v, (s−Λ)^{-1}v⟩ with a random unit vector v (link with random compressions, HCIZ).
 For p with |p| decreasing from its maximum at 0 the comparison follows from Theorem 2 of the exact paper.
7. A bound e^{o(n)} ρ̃(|I|/|E|)^n with ρ̃(1+) = 1 (for all measurable E and all real frequencies) settles N234 as well.
