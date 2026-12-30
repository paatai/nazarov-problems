Curated by Paata Ivanisvili

# Statements for a blind reconstruction (setting, facts that may be used, claims)

**Setting.** 1 ≤ n < d integers, K(x) = x|x|^{−n−1} on ℝᵈ∖{0}. Measures are nonnegative Radon measures on ℝᵈ, B(x,r) is an open ball. μ with E = supp μ, D_E = diam E ∈ (0,∞], is *n-AD-regular* (constants 0 < c₀ ≤ C₀) if c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for x ∈ E, 0 < r < D_E. R_{μ,ε}f(x) = ∫_{|x−y|>ε}K(x−y)f(y)dμ(y). For x ∈ E, r > 0
  b_μ(x,r) = r^{−1} inf_P [ sup_{y∈E∩B(x,r)} dist(y,P) + sup_{p∈P∩B(x,r)} dist(p,E) ], P affine n-planes.
For a Lipschitz φ with bounded support and ∫φdμ = 0 and a ball B = B(a,ϱ) with φ = 0 off B(a,ϱ/2)
  ⟨φ⟩_μ = ½∬_{B×B}K(x−y)(φ(y)−φ(x))dμ(x)dμ(y)+∫_{ℝᵈ∖B}∫K(x−y)φ(y)dμ(y)dμ(x) (independent of B).
𝓡 = 𝓡(d,n,c₀,C₀): all μ ≠ 0 with c₀rⁿ ≤ μ(B(x,r)) ≤ C₀rⁿ for all x ∈ supp μ and all r > 0, and ⟨φ⟩_μ = 0 for all such φ. *Flat*: μ = cℋⁿ|_L with an affine n-plane L, c > 0.

**Facts that may be used (proved in an audited paper of the project).**
(1) If μ_j ∈ 𝓡, 0 ∈ supp μ_j, a subsequence converges weakly to some μ ∈ 𝓡 with 0 ∈ supp μ; limits of points of supp μ_j lie in supp μ, and every point of supp μ is such a limit. 𝓡 is invariant under A ↦ r^{−n}μ(a+rA).
(2) If μ ∈ 𝓡, z ∈ supp μ, |z−p| = ϱ, B(p,ϱ)∩supp μ = ∅, e = (p−z)/ϱ, then ∫_{B(z,ϱ)}|(y−z)·e||y−z|^{−n−1}dμ(y) < ∞.
(3) If μ ∈ 𝓡 and supp μ is contained in an affine n-plane, then μ is flat.
(4) There is ε_B = ε_B(d,n,c₀,C₀) > 0 such that μ ∈ 𝓡 is flat if liminf_{R→∞} inf_P (R^{−n−2}∫_{B(x₀,R)}dist(y,P)²dμ(y))^{1/2} < ε_B for one x₀ ∈ supp μ.
Also allowed: dyadic cells (David, Christ); the theorem of David and Semmes that the bilateral weak geometric lemma (for every ε > 0 the set {(x,r) : b_μ(x,r) > ε} is a Carleson set) implies uniform rectifiability. NOT allowed: any theorem that contains the claim below (Mattila-Melnikov-Verdera, Nazarov-Tolsa-Volberg, or preprints on the David-Semmes problem in higher codimension).

**Claim 1.** For every ε > 0 there is λ ∈ (0,¼), depending only on ε, d, n, c₀, C₀, such that for all μ ∈ 𝓡, x ∈ supp μ, r > 0 there are z ∈ supp μ∩B(x,r/2) and s ∈ [λr,r/4] with b_μ(z,s) < ε.

**Claim 2.** Let μ be n-AD-regular with constants c₀, C₀ and ‖R_{μ,ε}‖_{L²(μ)→L²(μ)} ≤ C_R for all ε > 0. Then for every ε > 0 the set {(x,r) ∈ E×(0,D_E) : b_μ(x,r) > ε} is a Carleson set, with a constant that depends only on ε, d, n, c₀, C₀, C_R. Consequently μ is uniformly n-rectifiable.
(Claim 2 is to be proved by a limiting argument that leads to measures of the class 𝓡, from the facts (1)-(4) and Claim 1.)
