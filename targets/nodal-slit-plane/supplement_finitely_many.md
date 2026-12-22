Curated by Paata Ivanisvili

# Supplement to `nodal-slit-plane` (N093, part (a), m = 2): finitely many unbounded nodal domains are enough

22 December 2026, 02:25 PT. Found in the third reading. **Status: complete proof, not yet checked by a second reader; not on the sheet.**
References: Lemmas 1–4, the tree T, the class M(S) and Theorem A are those of `blind_reconstruction_A.md` (Sections 2–5).

## Statement

**Theorem A′.** Let F be a real centred stationary Gaussian field on ℝ² with ∫|ω|⁶dρ < ∞ whose spectral measure ρ ≠ 0 has no atoms. Suppose that

(ii′) almost surely only finitely many components of {F > 0} are unbounded.

Then almost surely, for every path to infinity γ in ℝ²∖Z(F) or in Z(F) and every x, the upper and the lower limit of the argument of γ − x are infinite. So, as in Theorem 2, almost surely for all rays r simultaneously all components of {x ∉ r : F(x) ≠ 0} and of {x ∉ r : F(x) = a}, a ∈ ℝ, are bounded.

Condition (ii) of Theorem A ("at most one") is the special case. No symmetry is assumed.

## Proof

*Preliminaries.* ρ is not carried by a line through 0; otherwise F(x) = f(⟨x,e⟩) with a stationary ergodic process f ≠ 0, which changes its sign infinitely often, and {F > 0} would have infinitely many unbounded components (strips). So Sections 1–4 of the reconstruction apply.

*The chain has an even number of members.* Let n₊ and n₋ be the numbers of unbounded components of {F > 0} and {F < 0}. They are translation-invariant and almost surely finite ((ii′) and F ↦ −F), so they are almost surely constant. As −F has the law of F, n₊ = n₋ =: n. If n = 0, there is no path to infinity in ℝ²∖Z(F) and no line, and nothing is to be proved. Let n ≥ 1. By Lemmas 2 and 3, T is almost surely a finite path with 2n ≥ 2 vertices. An edge of T is a line of Z(F), and F has different signs on the two domains next to it. So the signs alternate along T. As the number of vertices is even, the two vertices at the ends of T have different signs. Let D⁺ be the one on which F > 0. It has exactly one boundary line ℓ among the lines of Z(F). Let S⁺ be the side of ℓ that contains D⁺.

*No finite limits.* Let 𝓑 be the event that some end of some line has a finite upper limit of the argument. It is translation-invariant. Suppose that it has probability 1. By the Corollary in Section 2, all ends of all lines have finite upper limits, so M(S⁺) ∈ ℝ/2πℤ is defined. It is translation-invariant, hence almost surely equal to a constant M₀. The field F⁻(x) = F(−x) has the law of F. Its domain D⁺ and its side S⁺ are the images of those of F under x ↦ −x, and M(−S) = M(S) + π. So M₀ = M₀ + π in ℝ/2πℤ, a contradiction. Hence P(𝓑) = 0. For the lower limits apply this to F(x₁,−x₂), which also satisfies (ii′).

*Conclusion.* Steps 3 and 4 of the proof of Theorem A and Section 7 (rays, levels, half-planes, sectors) do not change. ∎

## Remarks

1. For n = 1 this is case (ii) of Theorem A, and Lemma 3 is not needed. For n ≥ 2 the only new point is the parity: a chain with an odd number of members would have two ends of the same sign, and then there would be no way to distinguish one of them.
2. *One-sided infinite chains do not occur.* The sign of their only end domain would be translation-invariant, hence constant, but F and −F have the same law. So (ii′) fails only if the chain is infinite in both directions. Then the conclusion can be false: F(x) = f(x₂).
3. *Relation to `nodal-half-plane`.* Theorem 1 there assumes that only finitely many components of ℝ²∖Z(F) are unbounded, and (G); (G) implies that ρ has no atoms and is not carried by a line. So Theorem 1 there is contained in Theorem A′, which treats all half-planes (of all directions) and all slit planes at once. Corollary 2 there is contained as well: a path to infinity with unbounded argument meets every ray at arbitrarily late times, so every unbounded component of Z(F) or of ℝ²∖Z(F) meets every ray, hence every line, in an unbounded set. The two proofs there are independent of this one. Theorem 3 there (rates) is not contained.
4. The example F₀ + ξ in Section 9 of the reconstruction (atom at 0) shows that "no atoms" cannot be dropped.
