Curated by Paata Ivanisvili

# Corrections to `constructor_A.md`, Section 5 (from the hostile audit; none concerns the validity)

The text itself is not changed, so that the md5 sum of the audited version stays. Places are in Section 5.

1. **5.5, d ≥ 1002, moments** (one line is missing). Replace the use of Jensen's inequality for (4 log y)^p by: "For p ≤ 2 the function y ↦ (4 log(y+e))^p is concave for y ≥ 0. So E(max w_k²)^p ≤ (4 log(√2 N+e))^p for p = 1, 3/2, 2, and log(√2 N+e) ≤ L+0.36 = L₁ for m ≥ 1001."
2. **5.5, d ≥ 1002, "every term … decreases in m, and the left side increases"** (a reason is missing). Add: "Indeed L^a m^(−b) decreases for L > a/b. κ_N, U, V are at most constant multiples of √L with non-increasing constants, C₋ ≤ m^(−1/4) e^(L/(4m)), tan α₊ ≤ √(2w)/(1−w) with w a multiple of L/m, and in W the moments are multiplied by m^(−1/2) or m^(−1); so UC₋, W and δ decrease. Further 2β(α₋)−ε ≥ m^(−1/4)L^(−1/2)(0.5094−4.05 L^(3/2)m^(−3/4)), and the bracket increases; so Δ(U+V+1)/γ is at most a decreasing function." The auditor also checked (5.8) for all real m between 1001 and 10¹² by a program.
3. *Cosmetic, 5.3 and 5.4(u).* Where the support point is not unique, y(·) is a fixed measurable choice; (5.6), (5.2) and the inequalities of 5.3 hold for every choice.
4. *Cosmetic, 5.2.* Existence of the contact normals: the compact set {ν : h_K(ν) = r} has 0 in its convex hull, since otherwise a larger ball about a nearby point would lie in K; Carathéodory's theorem gives N ≤ d+1. This holds for the centre of every largest ball.
5. *Cosmetic.* Title of 5.5: "End of the proof for d ≥ 100 (ball arithmetic for d ≤ 1001, by hand for d ≥ 1002)". The docstring of `thm5_check.py` should say Theorem 5. In 5.5, item 1 for the diameter: name the choice sin²α = 2L/(m−3); item 2: the step 1−cos α ≤ 2(1−𝓔′_d) ≤ 2.06 L/m.

These corrections are not needed for the paper `centres-two-distances`: it uses the proof of the blind reader, which is by hand for all d ≥ 8.
