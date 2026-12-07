STATUS: IN PROGRESS (2026-12-07 22:55 UTC). Constructor B. Second save. Proved so far: gradient formula (all N), conjugacy h ~ 1/w^2 (N = 3), barrier lemma, region counts, location of all critical points for every configuration (Theorem A below, including the position of the extra max-saddle pair). Remaining for Conjecture C: the endpoint statement (B) for the extra saddle. Write-up being expanded.

# constructor_B — sphere-skeletons (N069), Conjecture C for N = 3

Curated by Paata Ivanisvili

## 0. Summary of results (current)

* [proved] Gradient formula, all N: −∇_S U(x) = (N/2) cot(d(x,h(x))/2) · e(x → h(x)), where h(z) = z − N p(z)/p'(z) (relaxed Newton map) and e(x → y) is the unit initial tangent of the shorter great-circle arc from x to y. Critical points ⇔ h(x) = −x.
* [proved] N = 3: h = φ ∘ h0 ∘ φ^{-1} with h0(w) = 1/w^2 and φ the Möbius map with φ(ω^k) = a_{k+1}. Labelled configurations modulo rotations ≅ H^3 (three real parameters), c = φ^{-1}(origin); the full symmetry group is D3h (order 12) acting on H^3; fundamental chamber Ch0.
* [proved] In w-coordinates, w is a critical point of U for the configuration c iff c lies on the hyperbolic geodesic γ_w joining w and h0(w); it is degenerate iff c = c*(w), an explicit point of γ_w; on γ_w the critical point is a maximum on the side of c*(w) towards w, a saddle on the side towards h0(w).
* [proved] Barrier lemma: the four mirror circles of h0 (unit circle and the three lines R·e^{ikπ/3}) are one-way barriers of the descending flow for every configuration with c off the corresponding wall.
* [proved] Theorem A (location of the critical points). For c in the open chamber Ch0: exactly one maximum m0 in S_0^out, exactly one saddle s2 in S_2^in, exactly one saddle s5 in S_5^in, and either nothing else (M = 1) or exactly one further maximum m' and one further saddle s' in S_0^in (M = 2). Key computation: c*(w) ∈ Ch0 ⇔ w ∈ S_0^in.
* [proved] Consequences: δ(s2) joins ω and ω², δ(s5) joins 1 and ω² (tube lemma). For M = 1 the skeleton is the figure-eight. For M = 2 the skeleton is the theta iff δ(s') joins 1 and ω.
* [open, numerical evidence] Statement B: for M = 2, δ(s') joins 1 and ω. Numerically true in all samples (3000 random configurations, 137 with M = 2, and probes up to distance 1e-6 from the fold surface).

Sections with full proofs follow (being written).
