Curated by Paata Ivanisvili

# SKETCH — factorization formula for fields correlated in time (N215)

Started 02:05 PT, 22 December 2026. Question: Hurth, Khanin, Navarro Lameda, Nazarov (2023), Section 1, remark 2: a factorization formula in the fully continuous case, for fields whose correlations decay sufficiently fast. Settled before: fields that are independent in time (Gaussian white in time; Poisson points). Missing: a field that is really correlated in time.

## Literature check (02:10–02:25 PT)
No factorization formula or point-to-point local limit theorem for noise correlated in time was found (about 25 arXiv queries, 4 web searches). Closest: Gu–Ryzhik–Zeitouni (2018), Dunlap–Gu–Ryzhik–Zeitouni (2021): Gaussian noise of finite range in space-time, small coupling, macroscopic smooth data, L² and weak convergence, stationary solution, effective diffusivity; Mukherjee (Ann. Appl. Probab. 2022): central limit theorem for the annealed path measure; Kotitsas (2024): the same questions in d = 2; J. Chen, arXiv:2412.14712: free energy and localization for lattice polymers in time-correlated Markovian fields, no local limit theorem. So no literature solution.

## Ideas

1. **Shear invariance** (the proof for white noise). Fails: the law of a field correlated in time is not invariant under shears, and the annealed kernel ⟨Z⟩ is not the heat kernel. What survives: an exponential tilt e^{θ·(y−x)} multiplies every weight by a function of the end points only. *Tilting replaces shearing.* The tilt θ is chosen so that the annealed measure has the velocity (y−x)/(t−s).

2. **Opposite direction.** Is the formula false for coloured noise? Three tests. (a) With the heat kernel in place of ⟨Z⟩ it is false (different exponential rate and different diffusion matrix; for |y−x| ≥ (t−s)^{3/4} no Gaussian works). (b) The junction: noise just before and just after the cut is dependent, so a constant could appear in front of Z^∞Z_{−∞}. It does not: the renewal structure gives the same constant in ⟨Z²⟩ and in ⟨Z⟩² (checked exactly, `code_A/check_identities.py`). (c) A field without reflection symmetry has an effective drift m; then the formula holds around y−x = m(t−s), not around y = x, unless m = 0. So the formula survives with the annealed kernel, and m has to be mentioned. (d) Slow decay in space (power ≤ 2) destroys the L² theory, so "sufficiently fast" has to exclude it.

3. **Markov chain of Gu–Ryzhik–Zeitouni** in the space of trajectories, for the pair of replicas under the annealed measure. Works for finite range and Gaussian noise, but the chain for two replicas has to be controlled uniformly in the tilt and for the bridge; awkward. Replaced by 4.

4. **Exact expansion in intervals (chosen).** Cut time into blocks of length h ∈ [1,2]. Write the block weight as E_k = φ_k(1+η_k), φ_k the mean, η_k = O(β) in every L^p. For a field of range 1 in time the mean of a product of η's factorizes over runs of consecutive blocks. *One replica:* renewal structure with weights O(β)^n for runs of length n; generating function with one simple pole; local limit theorem for the annealed kernel by Fourier inversion. *Two replicas:* compare with two independent copies of the noise; the difference is carried by runs D_I in which the replicas interact; |D_I| ≤ (Cβ)^{|I|} and it decays in the distance of the replicas. Between such runs the sum over everything else is again a product of two annealed weights. So the second moment is an absolutely convergent series, as for a walk with a small defect at 0; it is transient for d ≥ 3.
   Then ⟨X²⟩, ⟨XY⟩, ⟨Y²⟩ have the same limit for X = Z/⟨Z⟩ and Y = product of the point-to-line functions on two windows at the ends; so ⟨(X−Y)²⟩ is small, with a power rate.

5. **Gaussian fields of infinite range in time.** The mean of the exponentials is explicit: a product over pairs of blocks. Expansion in pairs (edges), components = irreducible collections of edges, exponentially small in their length if the covariance decays exponentially in time. The same proof. (For non-Gaussian fields that are only mixing in time the many-point correlations need not decay in the total length: one can have correlations of parity type that see only the largest gap. So a general mixing condition is not treated.)

Decision (02:40 PT): route 4 for general fields of finite range in time (class F), route 5 for Gaussian fields (class G), one common proof after the expansion.
