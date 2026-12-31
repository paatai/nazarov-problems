Curated by Paata Ivanisvili

# Check of the formal proof of the bound of B. Cortooms on product spaces (31 December 2026, 03:40–03:46 PT)

**What was checked.** The theorems `HeatCube.Replicas.coordinateBound` and `HeatCube.Replicas.coordinateHilbertBound` in the formal project that accompanies B. Cortooms, *Almost linear heat smoothing on the Hamming cube for exponents at least two* (Hexagon preprint 2612.03357, version 2; address of the project: see the preprint, Section 8), at the commit 11a0561 of 17 December 2026. It is the same commit as in `targets/heat-smoothing-8/code_integrator/formal_check_smallTimeBound.md`.

**How.** Lean 4.37.0; the libraries at the versions fixed by the project; the module `HeatSmoothing.Products` and what it imports were built from the source, in a folder outside this repository.

**Result.** The build is complete without errors, and

    'HeatCube.Replicas.coordinateBound' depends on axioms: [propext, Classical.choice, Quot.sound]
    'HeatCube.Replicas.coordinateHilbertBound' depends on axioms: [propext, Classical.choice, Quot.sound]

These are the three standard axioms; so the proofs contain no gap that is marked by `sorry`.

**The statement of `coordinateBound`** (definition `CoordinateBound` in `ExpectedProduct.lean`):

    ∀ (Ω : Type*) (n m d : ℕ) (p t : ℝ) (C : Coordinates Ω n m p) (f : ArrayFn Ω n),
      1 ≤ d → 2 ≤ p → 0 ≤ t → f ∈ C.P → C.tail d f →
      let F := fun a x => signedPower (p/2) (f a x)
      let c := 4 * (p-1) / p^2 * eRate d
      eRate d * eMoment C.law p f ≤ dot C.law (C.gen F) F ∧
      c * eMoment C.law p f ≤ dot C.law (C.gen f) (fun a x => signedPower (p-1) (f a x)) ∧
      c * eMoment C.law p f ^ (1/p) ≤ eMoment C.law p (C.gen f) ^ (1/p) ∧
      eMoment C.law p (C.flow t f) ≤ Real.exp (-(p*c)*t) * eMoment C.law p f

with `eRate d = d / (262144 * (Nat.log 2 d + 1)^2)`. So c = (p−1)d/(65536p²(1+⌊log₂d⌋)²).

**Meaning** (read by the integrator). `Coordinates` is an abstract list of properties of m independent coordinates: an average that is linear and nonnegative on nonnegative integrable functions, the averages `keep S` over all coordinates outside S, and the rule for a fresh independent sample. `C.gen f` = Σ_i(f − mean of f in the i-th coordinate), that is Nf; `C.flow t` = e^{−tN}; `C.tail d f` = for every set S of fewer than d coordinates the average of f over all coordinates outside S vanishes, that is, f has no Efron–Stein component of order less than d. So for real f in L^p, p ≥ 2, without components of order less than d:

E|f|^{p−2}fNf ≥ c·E|f|^p, ‖Nf‖_p ≥ c‖f‖_p, ‖e^{−tN}f‖_p ≤ e^{−ct}‖f‖_p, c = (p−1)d/(65536p²(1+⌊log₂d⌋)²).

`coordinateHilbertBound` contains the second and the third bound for functions with values in a real inner product space.

**What is not in the formal proof.** That every product of probability spaces satisfies the list `Coordinates` is a written argument of the author (`Product.md` in the project). The integrator has read it once and found no gap. The factors are arbitrary; no lower bound for the size of atoms is needed.

**Consequence for this folder.** On product spaces a rate with two logarithms was known before our texts. See `AUDIT.md`, Section 3.
