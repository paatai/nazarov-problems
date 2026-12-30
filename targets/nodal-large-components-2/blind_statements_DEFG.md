Curated by Paata Ivanisvili

# N091, second round: statements of Parts D and E for a blind reconstruction (no proofs)

**D.** Let G be a stationary random field on ℝ² with C² paths, almost surely without critical zeros, for which the mean number of points of [0,1)² with G = ∂₁G = 0 is finite. Suppose that almost surely all components of {G = 0} and of {G ≠ 0} are bounded. Let ν(r) be the mean number, per unit area, of components of {G = 0} of diameter ≥ r (each counted at its lowest point). Prove: ∫_1^∞ rν(r)dr = ∞. Hence for every ε > 0: ν(r) ≥ r^{−2}(log r)^{−1−ε} for arbitrarily large r.

**D′.** Let F be the random plane wave (covariance J₀(|x−y|)), H a closed half-plane. Known (may be used): almost surely all components of {x ∈ H: F(x) ≠ 0} are bounded. Let λ(r) be the mean number, per unit length of ∂H, of components of {F = 0}∩H with two end points on ∂H at distance ≥ r. Prove: ∫_1^∞ λ(r)dr = ∞.

**E.** Let F = q∗W, W white noise on ℝ², q ∈ C⁵(ℝ²) real, not 0, |∂^αq(x)| ≤ C(1+|x|)^{−β} for |α| ≤ 5 with some β > 5, and q invariant under the rotation by 90°. (No sign condition on the covariance.) A zero saddle x of F has four arms to distance R if it is non-degenerate, the only critical zero in B(x,R), and no two of the four sectors of {F ≠ 0} at x are joined by a path in {F > 0}∩B(x,R) or {F < 0}∩B(x,R). Let π₄(R) be the probability of this event under the law of F conditioned (Kac–Rice, weight |det∇²F(0)|) to have a critical zero at 0. Prove: there is c > 0 with π₄(R) ≥ cR^{−2} for all R ≥ 1.

# N091, second round: statement of Part F for a blind reconstruction (no proofs)

S_n = sphere of radius n, H_n = space of spherical harmonics of degree n, n odd, f_n the random one (E f_n(x)² = 1). A zero saddle y of g ∈ H_n has four arms to distance r (A_r(y)) if it is non-degenerate, the only critical zero of g in B(y,r), and no two of the four sectors of {g ≠ 0} at y are joined by a path in {g > 0}∩B(y,r) or in {g < 0}∩B(y,r).

**F.** There is n₀ such that for odd n ≥ n₀ and independent copies f₁,…,f₄ of f_n almost surely some g = Σθ_if_i, θ ∈ S³, has exactly one pair ±y of critical zeros, and A_{n/2}(y) holds.
**F.1.** P(there is g ∈ H_n with a zero saddle y, A_{n/2}(y), and ‖g−f_n‖_{C²} ≤ ε) ≥ cε³(log n)^{−3/2} for 0 < ε ≤ 1, n ≥ n₀ odd.
**F.2.** For every δ > 0 there is c_δ > 0 such that for all large n (even or odd) and 0 < r ≤ c_δn the probability of A_r(o) under the Palm law of f_n at a critical zero o is at least n^{−6−δ}.

# N091, second round: statement of Part G for a blind reconstruction (no proofs)

F = random plane wave in ℝ². May be used: for ℓ ≠ 0 all components of {F = ℓ} are bounded almost surely; every unbounded nodal domain has infinite area almost surely. For a saddle y with v = F(y) "four arms to distance r at its own level" means: no two of the four sectors of {F ≠ v} at y are joined in B(y,r) by a path in {F > v} or in {F < v}. χ(r,ℓ₀) = mean number per unit area of saddles y with 0 < F(y) < ℓ₀ that have four arms to distance r at their own level.
**G.** Suppose that F has an unbounded nodal domain with positive probability. Then for all ε, ℓ₀ > 0 there are arbitrarily large r with χ(r,ℓ₀) ≥ r^{−2}(log r)^{−1−ε}.
