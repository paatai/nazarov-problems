Curated by Paata Ivanisvili

# N096 (also N225): the number of nodal components of random spherical harmonics. Statements for a blind reconstruction (level 1)

These statements belong to the sheet `problems/N096-*` (also `problems/N225-*`). **Do not open:** the sheets N088, N091, N093, N096, N225; in the exchange folder `targets/nodal-variance-power/`, `targets/nodal-large-components-uncond/`, `targets/large-components-flips/`, `targets/plane-wave-infinite-line/`, `older_texts/`, and every file whose name begins with `n096_` or `n091_` except this one; in the repository `catalog/recheck/sweep_2026_12_29_older/`, `targets/nodal-*`, and the papers of this project on nodal sets.

**The sphere.** Let n ≥ 1 be an integer and X = X_n the sphere of radius n in ℝ³ with its geodesic distance d; so |X| = 4πn². Let f_n be the random spherical harmonic of degree n: the centred Gaussian field on the unit sphere with E f_n(ξ)f_n(ξ′) = P_n(cos∠(ξ,ξ′)), P_n the Legendre polynomial. Put f(x) = f_n(x/n), x ∈ X. Then E f(x)f(y) = P_n(cos(d(x,y)/n)), Δf = −(1+1/n)f and f(−x) = (−1)ⁿf(x). N(f_n) is the number of connected components of {f_n = 0}, which is also the number of components of {f = 0} ⊂ X.

**The plane.** Let F be the random plane wave: the centred stationary Gaussian field on ℝ² with E F(x)F(y) = J₀(|x−y|); so ΔF = −F. For R > 0, N(R;F) is the number of connected components of {F = 0} that are contained in the open disc {|x| < R}.

Almost surely 0 is not a value of these fields at a critical point; so the zero sets are smooth one-dimensional manifolds. B(x,r) is the open disc with centre x and radius r (geodesic on X, Euclidean in the plane). All distances on X are measured on the sphere of radius n.

**Zero saddles and four arms.** Let g be f or F, and let x be a point with g(x) = 0, ∇g(x) = 0 and non-degenerate ∇²g(x). The trace of ∇²g(x) is 0; so x is a saddle, {g = 0} consists near x of two curves that cross at x, and a small disc about x without {g = 0} has four parts, the *sectors* at x: two positive and two negative ones, in alternating order. Two sectors of the same sign are *joined in a set S* if points of both, arbitrarily close to x, lie in one connected component of {g > 0}∩S (of {g < 0}∩S). For r > 0 let A_r(x) be the event that no two of the four sectors at x are joined in B(x,r).

**Palm law.** For an event A put 𝔼_x[1_A] = E[ |det∇²g(x)|·1_A | g(x) = 0, ∇g(x) = 0 ] (Gaussian conditioning on the values g(x) = 0, ∇g(x) = 0; the Hessian at a critical point does not depend on the coordinates), and
π₄(r) = 𝔼_x[1_{A_r(x)}] / 𝔼_x[1].
By invariance this does not depend on x. We write π₄^{(n)}(r) for g = f, and π₄^F(r) for g = F. (For n = 1 there are no zero saddles, and nothing is claimed.)

**Theorem 1.** There are absolute constants κ₀ ∈ (0,1/16), a > 0 and C < ∞ such that
π₄^{(n)}(R) ≤ C R^{−a} for all n ≥ 1 and all real R with 1 ≤ R ≤ κ₀n, and
π₄^F(R) ≤ C R^{−a} for all R ≥ 1.

**Theorem 2.** There are absolute constants κ > 0, c > 0, n₀ and R₀ such that
Var N(f_n) ≥ c n^{1+κ} for all n ≥ n₀, and Var N(R;F) ≥ c R^{1+κ} for all R ≥ R₀.

**Theorem 3.** Let κ₀ be as in Theorem 1. For every ε > 0 there are c_ε > 0 and n₀(ε) such that for all n ≥ n₀(ε)
Var N(f_n) ≥ c_ε n^{2−ε} / max{ L·π₄^{(n)}(L) : 1 ≤ L ≤ κ₀n }.

**Not claimed:** explicit values of a, κ or the other constants (a and κ may be extremely small); the order n² of the variance; an upper bound for the variance. *Known before:* c·n ≤ Var N(f_n) ≤ C·n^{5/2} for large n; so the point of Theorem 2 is the exponent larger than 1.

**What may be used.** No theorem is needed to formulate the statements. Published theorems may be used if they are cited with their exact statements, for example the Kac–Rice formula, Bulinskaya's lemma, estimates for Legendre polynomials and Bessel functions, and standard facts on Gaussian measures. Not allowed: unrefereed texts of December 2026 on zero saddles or on arms of random plane waves (one of them contains a weaker form of Theorem 1, without a rate).

**Task.** Decide whether Theorems 1, 2 and 3 are true, and prove or refute them independently. They can be treated separately; Theorem 1 may be used in the proofs of Theorems 2 and 3, also if you could not prove it (then say so). If only a part can be proved (for example only the plane wave, or π₄(R) → 0 without a rate), say exactly which one.
