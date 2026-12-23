Curated by Paata Ivanisvili

# A bump condition for arbitrary measures — statements only (level 1)

Task for the reader: prove or refute each claim below from this file alone.

## 1. Definitions and normalizations

**Cubes.** A cube is a half-open cube Q = ∏_{i=1}^n [a_i, a_i+h) ⊂ R^n with side ℓ(Q) = h; |Q| = h^n.

**Measures.** μ, ν, σ are positive locally finite Borel measures on R^n, with no further assumption (they may be singular, may have atoms, and may have common atoms). ⟨σ⟩_Q = σ(Q)/|Q|. Lebesgue decomposition: σ = s dx + σ_sing, s ≥ 0 locally integrable, σ_sing ⊥ dx. For functions, ⟨f⟩_Q = |Q|^{−1}∫_Q f dx.

**Young functions.** A: [0,∞) → [0,∞) convex, A(0) = 0, not identically 0. No doubling is assumed. ‖f‖_{A,Q} = inf{λ > 0 : ⟨A(|f|/λ)⟩_Q ≤ 1}. The complementary function of A is A*(s) = sup_{t≥0}(st − A(t)).

**Admissible pairs.** (ψ, A) is admissible if
- ψ: (0,∞) → [1,∞) is nonincreasing on (0,1], nondecreasing on [1,∞), and Σ_{k∈Z} 1/ψ(2^k) < ∞ (example: ψ(t) = (1+|log t|)^{1+ε}, ε > 0);
- A is a Young function with ∫_1^∞ A(t)t^{−3}dt < ∞.

**The bump.** For an admissible pair (ψ,A), a measure σ = s dx + σ_sing and a cube Q with σ(Q) > 0 put

  Λ_Q(σ) = min{ ψ(⟨σ⟩_Q), ⟨σ⟩_Q / ‖s^{1/2}‖²_{A,Q} } and β_Q(σ) = ⟨σ⟩_Q Λ_Q(σ),

where the second entry of the minimum is +∞ if s = 0 a.e. on Q. If σ(Q) = 0 put β_Q(σ) = 0. For two admissible pairs (ψ_1,A_1), (ψ_2,A_2), with functionals β^{(1)}, β^{(2)}, put

  D(μ,ν) = sup_Q β^{(1)}_Q(μ) β^{(2)}_Q(ν), the supremum over all cubes.

For purely singular σ this uses only the numbers σ(Q)/|Q|: β_Q(σ) = ⟨σ⟩_Q ψ(⟨σ⟩_Q).

**Calderón–Zygmund operators.** T is linear and bounded on L²(R^n, dx), with a kernel K defined for x ≠ y such that |K(x,y)| ≤ C_K|x−y|^{−n}, and |K(x,y)−K(x′,y)| + |K(y,x)−K(y,x′)| ≤ ω(|x−x′|/|x−y|)|x−y|^{−n} for |x−y| > 2|x−x′|, where ω: [0,1] → [0,∞) is increasing, subadditive, ω(0) = 0, ‖ω‖_Dini = ∫_0^1 ω(t)dt/t < ∞; Tf(x) = ∫K(x,y)f(y)dy for x ∉ supp f. Put C_T = ‖T‖_{L²→L²} + C_K + ‖ω‖_Dini + ω(1).

**The operator with respect to a measure.** Fix χ ∈ C^∞(R), 0 ≤ χ ≤ 1, χ = 0 on (−∞,1], χ = 1 on [2,∞). For δ > 0 put K_δ(x,y) = K(x,y)χ(|x−y|/δ), K_δ(x,x) = 0, and T_{μ,δ}f(x) = ∫K_δ(x,y)f(y)dμ(y) for bounded Borel f with compact support (an absolutely convergent integral for every x). "T_μ is bounded from L²(μ) to L²(ν)" means that sup_{δ>0} sup_f ‖T_{μ,δ}f‖_{L²(ν)}/‖f‖_{L²(μ)} < ∞.

## 2. Claims

**Theorem 1 (sufficiency).** Let (ψ_1,A_1), (ψ_2,A_2) be admissible and D(μ,ν) < ∞. Then for every Calderón–Zygmund operator T, every δ > 0 and every bounded Borel f with compact support,

  ‖T_{μ,δ}f‖_{L²(ν)} ≤ C D(μ,ν)^{1/2} ‖f‖_{L²(μ)},

where C depends only on n, C_T, χ, ψ_1, A_1, ψ_2, A_2 (not on δ, μ, ν).

**Theorem 2 (relation to the A_2 condition and to Orlicz bumps).**
- (i) For every admissible (ψ,A) there is c > 0, depending only on A, with Λ_Q(σ) ≥ c for all σ and all Q with σ(Q) > 0. Hence sup_Q μ(Q)ν(Q)/|Q|² ≤ C(A_1,A_2) D(μ,ν).
- (ii) Let Φ be a Young function with ∫^∞ dt/Φ(t) < ∞, and let A be the complementary function of the Young function t ↦ Φ(t²). Then (ψ,A) is admissible for every ψ as above, and for every absolutely continuous σ = s dx and every cube Q, β_Q(σ) ≤ 4‖s‖_{Φ,Q}.
- (iii) Consequently, if μ = w dx, ν = v dx, ∫^∞dt/Φ_i(t) < ∞ (i = 1, 2), and A_i is the complementary function of t ↦ Φ_i(t²), then D(μ,ν) ≤ 16 sup_Q ‖w‖_{Φ_1,Q}‖v‖_{Φ_2,Q}. So for absolutely continuous measures the hypothesis of Theorem 1 follows from the Orlicz bump condition.
- (iv) There are purely singular measures μ, ν on R^n, both with infinitely many atoms, and admissible pairs with D(μ,ν) < ∞ and Σ_{x≠y} μ({x})ν({y})|x−y|^{−2n} = ∞. (So Theorem 1 covers pairs of singular measures for which the kernel |x−y|^{−n} is not Hilbert–Schmidt.)

**Theorem 3 (sharpness in a model case).** Let μ = δ_0 (unit mass at the origin) and ν = v dx, where v ≥ 0 is locally integrable, not a.e. zero, and satisfies ⟨v⟩_Q ≤ C_v⟨v^{1/2}⟩_Q² for all cubes Q containing 0 (for instance, v an A_∞ weight). Put a_k = 4^{−kn} ν([−2^k,2^k)^n), k ∈ Z.
- (i) The following are equivalent: (α) T_μ is bounded from L²(μ) to L²(ν) for every Calderón–Zygmund operator T; (β) the same for the n Riesz transforms, with kernels (x_j−y_j)|x−y|^{−n−1}; (γ) ∫|x|^{−2n}dν(x) < ∞.
- (ii) If D(μ,ν) < ∞ for some admissible pairs, then (γ) holds. Conversely, assume that there is C_0 such that a_j ≤ C_0 a_k whenever 0 ≤ k ≤ j and whenever j ≤ k ≤ 0. Then (γ) implies that D(μ,ν) < ∞ for some admissible pairs (ψ_1,A_1), (ψ_2,A_2).
- (iii) The summability of 1/ψ cannot be dropped: for ψ_1(t) = 1+|log t|, for which Σ_k 1/ψ_1(2^k) = ∞, for every Young function A_1, every admissible (ψ_2,A_2), μ = δ_0 and dν = |x|^n(1+|log|x||)^{−1}dx, one has D(μ,ν) < ∞ (D formed with these ψ_1, A_1, ψ_2, A_2), but ∫|x|^{−2n}dν = ∞, so T_μ is not bounded for at least one Riesz transform.

## 3. What may be used

As black boxes, with their exact hypotheses:
- Pointwise sparse domination: A. K. Lerner, *On pointwise estimates involving sparse operators*, New York J. Math. 22 (2016), 341–349 (arXiv:1512.07247), Theorem 3.1. For T as above and every compactly supported f ∈ L¹(R^n, dx) there is a family S of cubes and pairwise disjoint measurable sets E_Q ⊂ Q (Q ∈ S) with |E_Q| ≥ η_n|Q|, such that |Tf(x)| ≤ c_n(‖T‖_{L²→L²}+C_K+‖ω‖_Dini) Σ_{Q∈S}⟨|f|⟩_Q1_Q(x) for Lebesgue-a.e. x.
- The Carleson embedding theorem; facts on dyadic lattices (A. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265, arXiv:1508.05639); textbook facts on Orlicz norms, maximal functions and Calderón–Zygmund operators (e.g. Cotlar's inequality).

## 4. What is NOT claimed

- D(μ,ν) < ∞ is not claimed to be necessary for the boundedness of any operator, except as stated in Theorem 3.
- No claim that Λ is the smallest or the only reasonable bump for measures, and no invariance under (μ,ν) → (tμ,t^{−1}ν) is claimed.
- No separated version (bumping one measure at a time), and nothing for exponents other than 2, is claimed.
- No claim about principal values or about ν-almost everywhere convergence of T_{μ,δ}f as δ → 0.
