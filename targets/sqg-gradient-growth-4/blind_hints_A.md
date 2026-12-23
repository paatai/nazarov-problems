Curated by Paata Ivanisvili

# N165, target sqg-gradient-growth-4: hints for the blind reconstruction (level 2)

Open this file only after an attempt with `blind_statements_A.md` alone. Read the parts one after the other and note in the report which part you opened and when. The file contains the main idea, the choices and the order of the lemmas with their statements. It contains no proofs. Check every statement; nothing here has been verified independently.

Notation: κ small, ε fixed, ℒ = log(1/κ), z = (x,y), b = κ^{1/3+10ε}. "A ≪ B" means A ≤ κ^c B with some c = c(ε) > 0.

## Part 1. The scenario
Statement 1 follows from Statement 2 by scaling and by the known fact (2). For Statement 2 take a steady state of size O(1) of the equation without dissipation with a hyperbolic point O = (0,0), velocity near O about (λ₀x, −λ₀y). Add a small front: the values b for y > 0 and −b for y < 0, with a transition of width b on y = 0. The strain compresses the front to the width κ at the time T with e^{λ₀T} ≈ b/κ. The gradient is then about b/κ. Argue by contradiction: suppose ‖∇θ‖_∞ ≤ c b/κ up to the time ℒ.
Main difficulty: the front moves with its own velocity, of size b·ℒ, and nothing is known about its regularity along itself.

## Part 2. The functional for the front
Let B(y,t) be the exact viscous front in the strain, B_t − λ(t)yB_y + κΛB = 0, odd and increasing in y. Let
 p(z,t) = ∫_{B(y,t)}^{θ(z,t)} (B^{-1}(q,t) − y) dq ≥ 0.
Look for a pointwise differential inequality for p along the flow that contains κΛp with the good sign and a decay term −λp. Then integrate over a box around O. Which part of the velocity drops out, and why?
Elementary facts that are needed: lower bounds for p by powers of w = θ − B, separately for |y| below and above the width of the front, and an upper bound for p by w² where |w| is much smaller than b − |B|.

## Part 3. The steady state
Use different periods in x and y, so that the plateau ±b does not have to change its sign on the line from which the fluid comes to O. Periods 8π/3 in x and 4π in y; class: odd in y, invariant under (x,y) ↦ (−x, 2π−y). With e = sin(3x/4) sin y, Λe = (5/4)e, σ(y) = sgn sin(y/2) and f(r) = (|r|−s)₊ sgn r (s a small constant) solve
 Λψ = (5/4) μ f(ψ) − bσ(y), ψ = e + small, μ = 1 + O(s).
The steady state is Θ_b = −Λψ. It equals bσ near all lines x ∈ (4π/3)ℤ and y ∈ πℤ, and it jumps only on y ∈ 2πℤ. The datum is Θ_b with the jump smoothed at the width b.

## Part 4. Order of the lemmas
1. *Pointwise inequality for p* (Part 2), in a form for a closed set D: replace θ by B outside D and estimate the error.
2. *The comparison front*: bounds for B, B_y and b₊ − B; the elementary inequalities for p.
3. *Existence and properties of ψ*: the part of ψ that is even in x is O(b); the strain at the points of the grid is ±3/4 up to a small error.
4. *Energy–Casimir functional*: ∫(s|F−bσ| + (F−bσ)²/(2·(5/4)μ)) − ½⟨F,Λ^{-1}F⟩. Its value at θ minus its value at Θ_b is the sum of a non-negative linear-type term and a quadratic form in ϑ = θ − Θ_b. It increases by at most Cκℒ² up to the time ℒ.
5. *Two bad modes*: in this class the quadratic form is negative only on sin(y/2) and cos(3x/4) sin(y/2). A suitable positive quadratic form P in their two coefficients satisfies (√P)′ ≤ 0.179·(3/4)·√P + small terms.
6. *Barrier*: as long as ‖ϑ‖₂ ≤ κ^{3/10}, |θ| ≤ Cb near the grid (finitely many nested level sets of ψ, each gains a power of κ; use the contradiction hypothesis at the end).
7. *Stability*: ‖ϑ(t)‖₂ ≤ κ^{0.36} up to slightly more than the time T, and ∫|θ − bσ| ≤ κ^{3/5} over a neighbourhood of the grid.
8. *Plateau, first bound*: near the line x = 0 and away from y ∈ 2πℤ, |θ − b| ≤ Cκℒ. (Maximum principle with cut-offs that move faster than the fluid. The fluid from the jumps has to pass two hyperbolic points; this is where b³ ≪ κ is used.)
9. *Velocity in the box* {|x| ≤ κ^{1/5}, |y| ≤ bκ^{−ε}}: u₂ = −λ(t)y + (velocity of θ − B in the box) + error ≤ κ^{1/3+ε}|y|, with an explicit λ(t) close to λ₀.
10. *Plateau, sharp bound* at the top of the box: |θ − B| ≤ 4κ^{4/3+ε} + (a term that is controlled by ∫p).
11. *Differential inequality for ∫p* over nested boxes, and a finite recursion over the boxes: ∫p at the time T is at most κ^{2ε}·bκ²·κ^{1/5}.
12. *Contradiction*: if ‖∇θ(T)‖_∞ ≤ c b/κ, then ∫p at the time T is at least c·bκ²·κ^{1/5}.

## Part 5. Where the exponent comes from
b³ ≪ κ is used twice: in step 8, and in step 10, where the dissipation changes the plateau by about κb while step 11 allows only κ(κ/b)^{1/2}. The gradient is b/κ, so every exponent below 2/3 is reached, and 2/3 is the limit of this construction.
