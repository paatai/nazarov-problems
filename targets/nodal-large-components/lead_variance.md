Curated by Paata Ivanisvili

# Lead for N225 (Question 2) and N096 (NOT CHECKED): the variance of the number of level components is at most C R³, and at most C n^{8/3} for nodal components on the sphere

Written by the recorder of `nodal-large-components`, 22 December 2026 (PT). **Status: claims with proofs that nobody else has read.** Not part of the verified record of N091; nothing of it is on a sheet. A blind reader must see neither this file nor the two proofs of this target.
[B] = `blind_reconstruction_A.md`; notation as there: X = ℝ² (F isotropic, spectral measure ρ in {a ≤ |ω| ≤ b}) or X = nS² with F(x) = f_n(x/n); 𝓐_M = the σ-algebra of the angular modes |m| ≤ M about a base point; μ(ℓ) = mean number of components of {F = ℓ} per unit area in the plane.

## Claims
> **V1 (plane, every level).** N_ℓ(R) = number of components of {F = ℓ} contained in the disc B(0,R). Then Var N_ℓ(R) ≤ C R³ for all R ≥ 1 and ℓ ∈ ℝ, C independent of R and ℓ.
> **V2 (sphere, every level).** Var #{components of {f_n = ℓ}} ≤ C n³ for all n ≥ 1, ℓ ∈ ℝ.
> **V3 (sphere, nodal level).** Var N(f_n) ≤ C n^{8/3}.
> **V4 (random plane wave, exact asymptotics).** lim_{R→∞} R^{−3} Var N_ℓ(R) = (8/3)(ℓμ′(ℓ))² for every ℓ. In particular Var N_0(R) = o(R³).

*What is known.* Plane wave: Var ≤ CR^{7/2} (Beliaev–McAuley–Muirhead, arXiv:2303.07823, Corollary 2); Var ≥ cR³ if ℓ ≠ 0 and μ′(ℓ) ≠ 0 (same authors, arXiv:1908.10708, Theorem 2.15). They write that order R^{d+1} "one might expect". This project: C_γR^{10/3+γ} (N225) and, for nodal components on the sphere, C_γn^{10/3+γ} (N096; conjecture n^{2±ε}). So V1 would give the exact order R³ at most levels, V4 the constant, V3 a better exponent for N096.

## Tools
(T1) *Averages.* Let Δ ∈ L² be 𝓐_M-measurable and Δ(y) its translates (rotations). Plane: Δ(·) has a spectral measure μ_Δ of mass Var Δ with μ_Δ(D) ≤ (r/a)(M+½) Var Δ for discs D of radius r < a (`constructor_A.md`, Lemma 4.1; or [B], Lemmas 2.1, 2.2). As |1̂_{B(0,R)}(ζ)|² ≤ C min(R⁴, R|ζ|^{−3}), summing over |ζ| ~ 2^k/R gives **Var ∫_{B(0,R)}Δ(y)dy ≤ C R³(M+1) Var Δ**. Sphere: in [B], Lemma 2.1, take the Haar measure on SO(3); then T_μ commutes with an irreducible representation, so T_μ = (2M+1)/(2n+1)·I, and **Var(average of Δ over all rotations) ≤ (2M+1)/(2n+1)·Var Δ**.
(T2) *Moments.* ‖H¹(Z∩B(x,s))‖_{L^q} ≤ C_qs² for s ≥ 1 ([B], (1.3)). The number K of critical points of F in B(x,4) that are isolated zeros of ∇F in ℂ² has moments of all orders, uniformly in x: K ≤ C(1+log(M_1/m))², M_1 = max|∇F| on a larger complex ball, m = min|∇F| on the complex sphere |z−x| = 5. (Monge–Ampère mass of log|∇F|: it depends only on the boundary values, so log|∇F| may be replaced by max(log|∇F|, log m −1); then the Chern–Levine–Nirenberg inequality.) And P(m ≤ δ) ≤ Cδ^c, because the real and the imaginary part of ∇F(x+iy) are independent with covariances ≥ c and ≥ c|y|², and the sphere has dimension 3.
(T3) *Stability.* If |F−ℓ|+|∇F| ≥ β on a disc and ‖F−F^{[M]}‖_{C¹} ≤ β³, the closed components of the two level sets correspond to each other and move by at most β ([B], proof of Lemma 4.1).

## Proof of V1 and V2
For a closed component γ let D(γ) be its diameter and p(γ) the centre of the smallest disc containing it; both are continuous in the Hausdorff distance and commute with isometries. Let Σ_{j≥0}h_j = 1 be a smooth partition of unity on (0,∞), supp h_0 ⊂ (0,2], supp h_j ⊂ [2^{j−1},2^{j+1}]. Let w_j ≥ 0 be a smooth radial weight with ∫w_j = 1, supported in B(0,2^j), w_j ≤ C4^{−j}. Put
  X_j(y) = Σ_γ h_j(D(γ)) w_j(y−p(γ)).
*Size.* For j ≥ 1 the components counted in X_j(y) have length ≥ 2^j and lie in B(y,3·2^j); so **‖X_j(y)‖_{L^q} ≤ C_q 4^{−j}·2^{−j}·4^j = C_q2^{−j}** by (T2). For j = 0 use that the domain just inside a closed component contains an extremum of F, and that these domains are disjoint; so (T2) for critical points gives the same bound.
*Dependence on few modes.* For M ≥ C2^j there is an 𝓐_M-measurable Y with ‖X_j−Y‖_2 ≤ Ce^{−cM}: take X_j of the field F^{[M]}, cut off at e^{cM}; use (T3) with β = e^{−cM}, P(bad event) ≤ Ce^{−cM}, and Hölder with the moments of X_j. (h_j and w_j are smooth, so the correspondence of components changes X_j only by O(β^{1/2}) times the number of components.) With M_i = 2^i·⌈C2^j⌉ and P_i = E[X_j|𝓐_{M_i}] write X_j = Σ_{i≥0}Δ_i, Δ_0 = P_0, Δ_i = P_i−P_{i−1}. Then ‖Δ_0‖_2 ≤ C2^{−j} and ‖Δ_i‖_2 ≤ C exp(−c2^{i+j}), i ≥ 1.
*Plane.* By (T1), ‖∫_{B(0,R)}(X_j−EX_j)dy‖_2 ≤ CR^{3/2}Σ_iM_i^{1/2}‖Δ_i‖_2 ≤ **C R^{3/2}2^{−j/2}**. Sum over 2^j ≤ R/8. The difference between Σ_j∫_{B(0,R)}X_j and N_ℓ(R) comes from components of diameter ≥ R/16 (their number has L² norm ≤ CR) and, for each j, from components of diameter ~2^j within C2^j of ∂B(0,R) (L² norm ≤ C2^{−j}·R2^j = CR). Total ≤ CR log R. So Var N_ℓ(R) ≤ CR³. ∎
*Sphere.* ∫_XX_jdy = Σ_γh_j(D(γ)), no boundary. ‖∫_X(X_j−EX_j)‖_2 ≤ 4πn²Σ_i(CM_i/n)^{1/2}‖Δ_i‖_2 ≤ C n^{3/2}2^{−j/2}. Components of diameter ≥ κn number at most Cn. So Var ≤ Cn³. ∎

## Proof of V3
Let ℓ = 0 and A_j = average of X_j over all rotations. A_j is invariant under rotations, under f → −f and under f → tf, t > 0. So its chaos components of odd order vanish, and so does the one of order 2: its kernel is a multiple of the identity on the irreducible space of spherical harmonics, with the factor E[A_j(|ξ|²−d)]/(2d) = 0, since A_j depends only on ξ/|ξ| (ξ = coefficient vector, d = 2n+1). Let q ≥ 4 and Φ ∈ (modes ≤ M)^{⊗q}. The projection of Φ to the invariant tensors has norm² ∫⟨π(g)^{⊗q}Φ,Φ⟩dg ≤ ∫κ(g)^4dg·‖Φ‖², κ(g) = ‖P_Mπ(g)P_M‖ ≤ 1. By [B], Section 2, (a) and the bound sin θ·h² ≤ C∫h² sin θ dθ for θ ≥ πM/n (energy argument there), κ(g)² ≤ CM²/(n sin β), β the angle by which g moves the pole. So ∫κ⁴dg ≤ C(M⁴/n²)log n. With the decomposition of X_j above and Theorem 1 (‖X_j‖_2 ≤ C2^{−j(1+c)}; the proof gives it at the scale 2^j),
  Var Σ_γh_j(D(γ)) ≤ C n⁴·min(r/n, r⁴ log n/n²)·r^{−2−2c}, r = 2^j,
which is largest for r ~ n^{1/3}. The sum over j gives Var N(f_n) ≤ C n^{8/3−2c/3}(log n)^{1/3} ≤ C′n^{8/3}. ∎ (Without Theorem 1 one gets n^{8/3}(log n)^{1/3}. Counting only the directions in which wave packets overlap should give M³/n² instead of M⁴/n², hence n^{5/2}.)

## Proof of V4
By the bound CR^{3/2}2^{−j/2} it is enough to treat fixed j and i. For an 𝓐_M-measurable Δ the first chaos contributes O(R), since its spectral measure lives in |ζ| ≥ a. For q ≥ 3 the kernels are bounded and the sum of q independent uniform unit vectors has mass O(δ² log(1/δ)) near 0, so these orders contribute o(R³) (tails in q by (T1)). For q = 2 the integral concentrates on ω_2 = −ω_1, where the kernel φ_2(ω,−ω) of a rotation invariant observable is a constant c_Δ; the contribution is 2c_Δ²∬_{B(0,R)²}J_0(|x−y|)²dxdy = 2c_Δ²(16/3+o(1))R³. Moreover c_Δ = ½(d/dt)EΔ[tF] at t = 1. The bound CR^{3/2}2^{−j/2} also gives |c| ≤ C2^{−j/2} for the part at scale 2^j, uniformly in ℓ; so the sum over j and i converges uniformly, μ is C¹ on ℝ∖{0}, and the sum is c = ½(d/dt)μ(ℓ/t) = −½ℓμ′(ℓ) (0 for ℓ = 0). ∎

*A lower bound on the sphere.* Cauchy–Schwarz with |ξ|² gives, for every n and ℓ, Var #{f_n = ℓ} ≥ (ℓ ∂_ℓ E#{f_n = ℓ})²/(2(2n+1)); this is of order n³ when ℓμ′(ℓ) ≠ 0.

## Numerical test
`code_record/variance_test.py`: squares of side L = 50, 100, 200, 400, 200–400 samples. At ℓ = 0.45 the ratio of the empirical variance to the prediction ½(ℓμ′)²∬J_0² is 3.84, 2.04, 1.61, 1.30, with a remainder ≈ 0.005L². At ℓ = 0 and near ℓ = 1, where μ′ ≈ 0, Var/L² is 0.003–0.006.

## What to check first
1. (T2), the number of small components (only j = 0 needs it), and that it is uniform in n on the sphere.
2. "Dependence on few modes": Hölder needs a moment of order > 2 of X_j for F only, not for F^{[M]}.
3. The summation over j: the gain 2^{−j/2} comes from ‖X_j‖_2² · 2^j = 2^{−j}.
4. V3: that the order 2 cancels after summing over i (it need not vanish for a single Δ_i).
5. Literature. McAuley, arXiv:2601.04002 (2026), Theorem 2.3, gives variance asymptotics for integrable covariances only and writes that for slower decay "precise asymptotics have not been established". The works citing the two papers of Beliaev, McAuley and Muirhead (3 and 17) contain no other result on the plane wave. A full search is still to be done.
6. Consistency: by Corollary 2.17 of arXiv:1908.10708 μ′(ℓ) ≠ 0 for |ℓ| ≥ 1; in the simulation μ′(1) is about −0.0005, so the R³ term is there but very small.
