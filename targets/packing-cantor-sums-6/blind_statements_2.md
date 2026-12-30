Curated by Paata Ivanisvili

# N191 (packing-cantor-sums-6), second part: statements for a blind reconstruction (setting and claims only)

**Setting.** 0 < a, b < 1/2 with θ = log(1/a)/log(1/b) ∉ Q, λ = 1. An *exact coincidence* is (J, K, c) with integers J, K ≥ 0 and finite
digit strings (ε_0, …, ε_L), (ε'_0, …, ε'_{L'}) in {-1,0,1}, ε_0 = ε'_0 = 1, ε_L ≠ 0 ≠ ε'_{L'}, such that
(1-a)Σ_{i=0}^{L} ε_i a^{J+i} = (1-b)Σ_{j=0}^{L'} ε'_j b^{K+j}. Lev(a,b) is the set of J for which such a coincidence exists (for some K, c).
For units u of a number field F let l(u) = (n_v log|σ_v(u)|)_v over the archimedean places v of F.

**Claim 1.** If a and b are algebraically independent over Q, there is no exact coincidence.

**Claim 2.** Let a, b be algebraic and v a finite place of Q(a,b). If v(a) < 0 ≤ v(b) or v(b) < 0 ≤ v(a), there is no exact coincidence.
If two finite places v, w satisfy v(a), v(b), w(a), w(b) < 0 and v(a)w(b) ≠ w(a)v(b), there is no exact coincidence.

**Claim 3.** If a, b are algebraic and some finite place v has v(a) > 0 and v(b) > 0, then Lev(a,b) is finite.

**Claim 4.** If trdeg Q(a,b) = 1 and Γ is the Zariski closure of (a,b) over Q, every exact coincidence of (a,b) is (with the same J, K and
digits) an identity at every point (a', b') ∈ Γ(Q̄). If some point of Γ(Q̄) satisfies the hypothesis of Claim 2 (of Claim 3), then (a,b)
has no exact coincidence (Lev(a,b) is finite).

**Claim 5.** If a, b are units of a number field and |σ(a)|, |σ(b)| ∉ [1/2, 2] for every embedding σ, then Lev(a,b) is finite.

**Claim 6.** If trdeg Q(a,b) = 1 and Γ(Q̄) contains a pair of units (a', b') with |σ(a')|, |σ(b')| ∉ [1/2, 2] for every embedding σ of
Q(a',b'), then Lev(a,b) is finite.

**Claim 7.** In the setting of the packing problem (Theorem P of targets/packing-cantor-sums-5/constructor_A.md), exact coincidences at
finitely many levels do not affect positivity: any fixed finite set of levels can be removed, whatever the number and weights of the
coincidences at these levels.
