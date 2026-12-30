Curated by Paata Ivanisvili

# N091 (also N225): large nodal components of random spherical harmonics. Statements for a blind reconstruction (level 1)

These statements belong to the sheet `problems/N091-*` (also `problems/N225-*`). **Do not open:** the sheets N088, N091, N093, N096, N225; in the exchange folder `targets/nodal-large-components-uncond/`, `targets/nodal-variance-power/`, `targets/large-components-flips/`, `targets/plane-wave-infinite-line/`, `older_texts/`, and every file whose name begins with `n091_` or `n096_` except this one; in the repository `catalog/recheck/sweep_2026_12_29_older/`, `targets/nodal-*`, `targets/large-components-lower/`, and the papers of this project on nodal sets.

**The sphere.** Let n ≥ 1 be an integer, N := n+½, and X the sphere of radius N in ℝ³ with its geodesic distance d. Let f be the random spherical harmonic of degree n on X: the centred Gaussian field with E f(x)f(y) = P_n(cos(d(x,y)/N)), P_n the Legendre polynomial. So Δf = −(n(n+1)/N²)f and f(−x) = (−1)ⁿf(x). The same function on the unit sphere is called f_n; a length L on X corresponds to the length L/N on the unit sphere.

**The plane.** Let F be the random plane wave: the centred stationary Gaussian field on ℝ² with E F(x)F(y) = J₀(|x−y|); so ΔF = −F.

Almost surely 0 is not a value of these fields at a critical point; so the zero sets are smooth one-dimensional manifolds. Their connected components are called *nodal components*. Diameters are taken with the geodesic distance on the sphere, and with the Euclidean distance in the plane. B(x,r) is the open disc with centre x and radius r (geodesic on X).

**Zero saddles and four arms.** Let g be f or F, and let x be a point with g(x) = 0, ∇g(x) = 0 and non-degenerate ∇²g(x). The trace of ∇²g(x) is 0; so x is a saddle, {g = 0} consists near x of two curves that cross at x, and a small disc about x without {g = 0} has four parts, the *sectors* at x: two positive and two negative ones, in alternating order. Two sectors of the same sign are *joined in a set S* if points of both, arbitrarily close to x, lie in one connected component of {g > 0}∩S (of {g < 0}∩S). For ρ > 0 let A_ρ(x) be the event that no two of the four sectors at x are joined in B(x,ρ).

**Palm law.** π₄(ρ) is the probability of A_ρ(x) under the law of g given g(x) = 0 and ∇g(x) = 0 (Gaussian conditioning on these values), weighted with |det∇²g(x)| and normalized to total mass 1. By invariance it does not depend on x. We write π₄^{(n)}(ρ) for g = f on X (radius N), n ≥ 2, and π₄^F(ρ) for g = F.

**Theorem A.** There are absolute constants C₂ < ∞, c₂ > 0, c > 0 and n₀ such that
(a) π₄^F(ρ) ≥ c ρ^{−C₂} for all ρ ≥ 1;
(b) π₄^{(n)}(ρ) ≥ c ρ^{−C₂} for all n ≥ n₀ (even or odd) and all ρ with 1 ≤ ρ ≤ n^{c₂};
(c) π₄^{(n)}(ρ) ≥ n^{−2} for all even n ≥ n₀ and all ρ with 0 < ρ < πN/2.

**Theorem B.** There are absolute constants C_* < ∞ and β₀ > 0 with the following properties.
(a) For every β with 0 < β ≤ β₀ there is n₀(β) such that for all n ≥ n₀(β) the mean number of nodal components of f_n on the unit sphere with diameter between n^{−1+β} and n^{−1+C_*β} is at least n^{2−C_*β}.
(b) There is R₀ such that for all R ≥ R₀ the mean number per unit area of the nodal components of F with diameter between R and R^{C_*} is at least R^{−C_*}. (Mean number per unit area: the lower limit, as T → ∞, of (πT²)^{−1} times the expected number of the components with this property that are contained in a disc of radius T.)

**Corollary.** For every α < 1 that is close enough to 1 there is n₀(α) such that for all n ≥ n₀(α) the mean number of nodal components of f_n on the unit sphere with diameter at least n^{−α} is at least n^{2−C_*(1−α)}; so it tends to infinity with n.

**Not claimed:** a bound for diameters in [n^{−α},2n^{−α}] for a given α; values of α far from 1; explicit values of the constants. Only the constant 1 in (c) of Theorem A is explicit.

**A fact that may be used without proof (Theorem 1 of another text of this project, which is checked separately).** There are absolute constants a > 0, C₁ < ∞ and κ₀ ∈ (0,1/16) such that π₄^F(R) ≤ C₁R^{−a} for all R ≥ 1; and for f_n, with discs of radius R/n on the unit sphere, the probability of four arms at a zero saddle is ≤ C₁R^{−a} for all n and 1 ≤ R ≤ κ₀n. Theorem B is claimed with this fact as an input (C_* and β₀ may depend on a and C₁). Theorem A is claimed without it. Say in your report where you use the fact.

**What else may be used.** Published theorems, if they are cited with their exact statements, for example the Kac–Rice formula, Bulinskaya's lemma, estimates for Legendre polynomials and Bessel functions, Łojasiewicz's inequality, and standard facts on Gaussian measures. Not allowed: unrefereed texts of December 2026 on zero saddles or on arms of random plane waves.

**Task.** Decide whether Theorems A and B and the Corollary are true, and prove or refute them independently. They can be treated separately; Theorem A may be used in the proof of Theorem B, also if you could not prove it (then say so). If only a part can be proved (for example only the plane wave, or only even n), say exactly which one.
