Curated by Paata Ivanisvili

# N214, almost sure uniqueness of global solutions in weak disorder: sketch

Started 22:20 PT, Monday 21 December 2026. This file: 23:11 PT.

## 1. What the source asks, and what is known

*Source* (Hurth–Khanin–Navarro Lameda–Nazarov, Section 1): for a fixed average velocity b, "with probability one there exists a unique (up to an additive constant) global solution"; solutions with initial data b·x+Ψ_i(x), Ψ_i of sublinear growth, "approach each other up to an additive constant as t → ∞".
*Bakhtin–Khanin*, Nonlinearity 2018 (arXiv:1708.02134v2, Conjecture 1): for every b a unique time-stationary (modulo constants) global solution b·x+ψ with ψ sublinear; p. 7: "The real meaning of 1F1S is that the global solutions play the role of one-point random pullback attractors". The authors of arXiv:2605.23222 (p. 3) quote the conjecture as "Almost surely, for all b".

*Already done in this repository* (`targets/global-solutions-she/`): (A) attraction **in probability** for each fixed b; (B) uniqueness among solutions that **do not anticipate** the noise; (D) almost sure convergence as t → ∞ is false for some Ψ = o(|x|).
*Literature* (opened in this run): arXiv:2605.23222 (lattice, b = 0, small β, |ln f| ≤ c|x|^{1−ε}, in probability; uniqueness for time-stationary solutions measurable with respect to the past); arXiv:2602.16126v5 (bounded second moments; invariant measures ↔ bounded harmonic functions: an annealed statement, on R^d only constants); arXiv:2611.08355 (existence for every b in every dimension; uniqueness, almost sure pullback attraction and uniqueness of infinite-volume polymers only in d = 1).

*Open on the sheet*, and the aim here: almost sure versions of (A); uniqueness for almost every **fixed** realisation, anticipating solutions included, with one null set for all b.

## 2. Ideas and their fate

1. **Random dynamical systems** (Ledrappier–Le Jan–Crauel correspondence, the method of arXiv:2605.23222). It turns attraction in probability into uniqueness for solutions that are Markov/past-measurable. An anticipating solution is not a skew-invariant past-measurable family. **Fails** for the fixed-realisation question.
2. **Choquet/Martin theory for fixed ω.** The positive global solutions form a cone with a base; its extreme rays are limits of Z^{y,t}_{x,s}/Z^{0,0}_{x,s} along sequences s → −∞. So one needs these limits *for almost every ω, for all sequences*. **Survives**: it reduces everything to a uniform statement about ratios of point-to-point partition functions. Second moments alone give only convergence in probability for each single x, while x ranges over a ball of radius T^{1+}: T^{d+} points.
3. **High moments through hypercontractivity.** For Gaussian noise the partition function at coupling β is the image of the one at coupling β√(p−1) under the Ornstein–Uhlenbeck operator with parameter (p−1)^{−1/2}. So the *power decay in L²* of the factorization error passes to L^p, p = p(d) as large as the union bound needs, if β ≤ β₀(d,φ). Together with sub-Gaussian lower tails, the ratio converges uniformly in |x| ≤ T^{3/2}. **Survives**, and is short. The source itself asks about small β. This is the main proof (`constructor_A.md`).
4. **Many windows instead of high moments** (for the whole L² region). x ↦ Z^{y,t}_{x,s}/Z^{0,0}_{x,s} is harmonic for the polymer that starts at x and is conditioned to end at (0,0). Call a point z at time −L_j *good* if factorization in the window (−L_j,−L_{j−1}), averaged over the later environment, works at z. Conditionally on the later environment a point is bad with probability ≤ L_j^{−c}; so the first moment of the partition function of paths that are bad in n windows is ≤ ∏L_j^{−c}, which beats T^{d+} once n ≥ n(d). No high moments are needed. **Survives on paper**; to be written after the main proof (`constructor_A2.md`).
5. **Analyticity in the velocity** (Biggins' argument for branching random walk) for uniformity in b. **Fails**: for a complex velocity a+ib the second moment grows like e^{|b|²S} with the horizon S, so the strip of analyticity shrinks like S^{−1/2}.
6. **Poisson or lattice noise** (lead L3). Hypercontractivity with moment-independent rate is not available for Poisson noise, and on Z^d there is no shear invariance, so b ≠ 0 would need a uniform local limit theorem for tilted walks. **Postponed**; idea 4 is the natural route there.

## 3. A warning (heuristic, not a claim)

Outside small β the function b ↦ 𝒢_b (normalised to mean one) should be discontinuous along random exceptional velocities when the partition function has fewer than 2+2/d moments: at distance S there are about S^{d+1} space-time cells, a cell with local partition function ≥ S^{d/2} changes 𝒢_b by O(1) for |b−b₀| ≤ S^{−1/2}, and such cells exist for all large S if S^{d+1−pd/2} → ∞. So "one null set for all b" with *normalised* 𝒢_b is a small-β statement, while the *ratios* 𝒢_b(y,t)/𝒢_b(0,0) may still behave well (idea 4).

## 4. Target

For small β, on one event of probability one:
(i) 𝒢_b exists for all b, with b·x+O(ln|x|); (ii) Z^{y,t}_{x,s}/Z^{0,0}_{x,s} → 𝒢_v(y,t)/𝒢_v(0,0) when s → −∞, x/s → v; (iii) *every* positive global solution for this ω is ∫𝒢_v μ(dv) with exactly one μ; (iv) so for all b at once uniqueness holds without any measurability assumption; (v) almost sure pullback attraction for all b and all sublinear Ψ at once; (vi) almost sure forward attraction for |Ψ| ≤ A(1+|x|)^σ, σ < 1 (β ≤ β₀(σ)).
Then, if time permits, idea 4.

## 5. Outcome (added 00:12 PT, Tuesday 22 December 2026)

- Idea 3 (hypercontractivity) → `constructor_A.md`: small β, complete.
- Idea 4 (many windows, badness measured against the later environment) → `constructor_A2.md`: Theorem 6(a) reduces everything to three estimates (W1)–(W3) for the point-to-point partition function; they hold in the whole L² region.
- `constructor_A3.md`: (W1)–(W3) for every β < β_c, i.e. the whole weak disorder phase (p* ≥ 1+2/d for the continuous model, strictness by hypercontractivity, negative moments by a differential inequality in β).
- Idea 6: the lattice Z^d with all b (`constructor_A4.md`, L² region; tilting makes the walk more transient, so one β works for all b) and Poissonian forcing with β > 0 (`constructor_A5.md`, L² region).
- Section 3 above: the normalised solutions 𝒢_v may be discontinuous in v, but the quotients are not; so "one null set for all b" holds for all β < β_c. The dependence of β on σ in the forward statement was an artefact of idea 3; with idea 4 one β works for all σ < 1.
- Not done: β = β_c; forcing correlated in time; repulsive Poisson points (negative moments).
