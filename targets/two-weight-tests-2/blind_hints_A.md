Curated by Paata Ivanisvili

# N017, second pass: hints (routes, no proofs)

**Statement 1, order of the lemmas.**
(1) *One point.* For every ε there are finitely many cubes R_j ⊂ [−1,1]ⁿ with 0 in the interior and numbers a_j such that, for all σ, x_0, r and all x close to x_0, σ(Q(x_0,r)∖Q(x_0,εr)) ≤ εσ(Q(x_0,r))+Kr^sΣ_j|T_{a_jr}1_{x_0+rR_j}(x)|. Argue by contradiction and compactness. In the limit one has a nonzero measure ν on the cube [−1,1]ⁿ, not only at 0, with ∫_Rχ(|y|/a)k(0,y)dν(y) = 0 for all cubes R ∋ 0 inside [−1,1]ⁿ and all a > 0. What do the functions χ(·/a), a > 0, generate? Which signed combination of the 2ⁿ cubes ∏[v_i^±−h,v_i^±] is supported near the points with coordinates v_i or v_i−h, and why can one choose the side h so that these points have different distances to 0? Why is it useful that all cubes lie inside [−1,1]ⁿ?
(2) *One cube.* Use (1) with a fixed ε. Either the test gives a bound for σ(Q(x,2ℓ))^{p−1}w(small cube around x), or the mass of σ in Q(x,2ℓ) is concentrated near x. How far apart can two points of the second kind be? Do the same for w and compare the two kinds of exceptional points. Iterate on cubes of half the side; get σ(E)^{1/p′}w(F)^{1/p} ≤ C(𝒯+𝒯^t)ℓ(Q)^s for disjoint E, F ⊂ Q.
(3) *Tails.* Let σ(2^mQ) ≤ 2σ(Q). Write 1_Q as a combination of cubes of side 2^{m−2}ℓ(Q), up to a function that lives far away. How should the cubes be chosen for a given point x ∉ Q, so that x lies in all of them? Then group the dilates 2^iQ by the growth of σ.

**Statement 2.** (i) ⟹ (ii): Statement 1. (iii) ⟹ (i): one unit mass of σ and one unit mass of w at distance t in the direction θ_0, on very small balls, for many t at once.

**Statement 3.** Repeat the compactness argument of (1). What happens to the limit measure ν if the measures are doubling? Where can k(0,·)ν = 0 then hold? This gives a stronger form of (1); use it for one cube and the doubling property of the other measure.

**Statement 4.** Statement 3 with p = 2, s = n; compare the tests for the two kinds of truncations on one cube.
