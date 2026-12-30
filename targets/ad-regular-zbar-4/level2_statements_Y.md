Curated by Paata Ivanisvili

# N053, Theorem Y: level 2 (statements of the key lemmas, without proofs). To be given only on request

Suppose that γ is entire. E = supp ν, X = ℂ∖E, C = C_ν, u = u_ν − λ, δ(z) = dist(z,E). The aim is a contradiction. Then E is purely unrectifiable, totally disconnected, X is connected; the set 𝒦 of all weak limits of rescaled translates r^{−1}ν(x+rA), x ∈ E, is compact, and its elements have the same γ.

L1 (compactness). There is c_0 > 0 with ∫_σ|C′||dz| ≥ c_0 for every z ∈ X and every path σ from z to the circle |w−z| = δ(z)/4. Consequence: the points that can be joined to a compact set Q ⊂ X by a path σ with ∫_σ|C′||dz| ≤ L form a set with compact closure in X; segments and rays in the plane of the values of C can be lifted to X from every starting point.
L2 (direction). Fix φ, p = Re(e^{iφ}C). An ascending line from z is a lift ℓ of the ray C(z)+e^{−iφ}x, x ≥ 0. It exists for every z, and it has an end e(ℓ) = lim ℓ(x) ∈ E∪{∞}. Limits of ascending lines are ascending lines.
L3. sup p = ∞ on D∖E for every bounded Jordan domain D that meets E with ∂D∩E = ∅.
L4. There are ρ, a > 0 such that for every z ∈ X there are ascending lines with two different ends in B(z,ρδ(z)), whose starting points are joined inside B(z,ρδ(z)) by a curve on which p ≥ p(z)−a.
L5 (choice of the curve). For generic φ there is a convex polygon b off E, cut off by a line {⟨n,z⟩ = a_0} from a parallelogram P̃ whose boundary misses E, such that the largest height M_0 of a critical point of C whose ascending lines have ends both inside and outside of b is attained, is larger than max p on ∂P̃, and all these ends lie in P̃.
L6 (saddle points). Let ζ_j be the critical points of this height (they have the same value w_0), ℓ_j^i the ascending lines from ζ_j in cyclic order, e_j^i their ends, ω = 1 inside b and 0 outside. With the integers n_j^i = ω(e_j^{i+1})−ω(e_j^i) and v_j^i the descending line between ℓ_j^i and ℓ_j^{i+1}: ∫_b e^{tC}dF = e^{tw_0}∫_0^ε e^{−rx} d(Σ n_j^i F(v_j^i(x))) + O(e^{(M_0−c)r}) for t = re^{iφ} and every holomorphic F on X.
L7. Σ n_j^i ℓ_j^i(x) does not vanish identically, because its limit for x → ∞ is Σ n_j^i e_j^i and ⟨n, Σ n_j^i e_j^i⟩ < 0.
L8. So |γ(re^{iφ})| = O(r^κ) for generic φ, and γ is a polynomial.
L9. If γ is a polynomial, then on the ascending rays the conjugate of R = Σ n_j^i ℓ_j^i equals −Σ n_j^i u(ℓ_j^i)·dℓ_j^i/dw + γ(−d/dw)R′; for almost every φ the right side tends to 0 in the mean for x → ∞. So Σ n_j^i e_j^i = 0, a contradiction to L7.
