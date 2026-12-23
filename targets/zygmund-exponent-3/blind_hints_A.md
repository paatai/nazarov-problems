Curated by Paata Ivanisvili

# Hints (level 2) for the blind reconstruction, target zygmund-exponent-3

Open this file only if the reconstruction from `blind_statements_A.md` fails.

1. *Growth, scale.* Work at the median component length: choose δ* such that components of length ≥ 8δ* carry at least half of |G| and components of length ≤ 8δ* carry at least half of |G|.
2. *Growth, relations.* For every tuple of shifts in [0,4δ*] the intersection of the shifted copies of G contains, for each long component, all points except those within 4δ* of its right end. So it has measure ≥ |G|/4, and (F1) gives a unit combination of n+1 shifts, n = ⌊16R/|G|⌋, with small norm.
3. *Growth, filling.* Apply (F2) to the arcs of length 2h_c centred at the end points of each component c, with h_c = (θ/2)min(ℓ_c, δ*). Because no gap is θ-thin, these arcs are pairwise disjoint, and the added measure is θΣ_c min(ℓ_c, δ*) ≥ θ|G|/16.
4. *Reduction.* Alternate the closure and the growth step. A θ-thick arc-set has measure at most 1/(1+2θ), so the scheme stops at 𝕋. The measures grow by the factor 1 + θ/16, so the costs form a geometric series. Reduce general E to arc-sets with (F3).
5. *Closure.* For monotonicity show: if G′ is θ-thick, H ⊂ G′ is an arc-set and g is a θ-thin gap of H, then g ⊂ G′. Otherwise look at the gaps of G′ inside g that are next to the components of G′ containing the neighbours of g.
6. *Dense form.* Filling one θ-thin gap of a set H adds at most 2θ|H|. Fill gaps one at a time and start a new stage whenever the measure has grown by the factor 1 + ε/2.
