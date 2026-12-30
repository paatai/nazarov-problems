Curated by Paata Ivanisvili

# Blind statements for constructor_B2.md (N017, Part B2). Prove or refute. Do not open constructor_B2.md.

**Definitions.** σ, w locally finite positive Borel measures on ℝⁿ; cubes have sides parallel to the axes, ℓ(R), c_R = side and centre. k: {x ≠ y} → ℂ smooth with |D_x^jk(x,y)|+|D_y^jk(x,y)| ≤ C_j|x−y|^{−n−j}, j ≥ 0. k_{a,b}(x,y) = χ(|x−y|/a)χ(b/|x−y|)k(x,y), 0 < a < b < ∞, χ ∈ C^∞ nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞). T_{a,b}f(x) = ∫k_{a,b}(x,y)f(y)dσ(y), T*_{a,b}g(y) = ∫conj k_{a,b}(x,y) g(x)dw(x).
*Quadratic tests* with constant K for (T,σ,w,p): ‖(Σ_i|a_i|²|T1_{R_i}|²)^{1/2}‖_{L^p(w)} ≤ K‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)} for all finite families of cubes R_i and numbers a_i.
*Quadratic A_p* with constant A: ‖(Σ_i|a_i|²(σ(R_i∖{x})(ℓ(R_i)+|x−c_{R_i}|)^{−n})²)^{1/2}‖_{L^p(w)} ≤ A‖(Σ_i|a_i|²1_{R_i})^{1/2}‖_{L^p(σ)}, and the same with (w,σ,p′) in place of (σ,w,p).
*Doubling:* w ≠ 0, w(2R) ≤ D w(R) for all cubes R.
**You may use (Theorem A):** for 1 < p < ∞, all σ, w and all such k: if the quadratic A_p condition holds with A and the quadratic tests for (T_{a,b},σ,w,p) and (T*_{a,b},w,σ,p′) with K, uniformly in a, b, then sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} ≤ C(A+K), C = C(n,p,C_0,C_1,…).

**S1.** Let 1 < p < ∞, k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−n}, Ω ∈ C^∞(S^{n−1}) not identically zero (zeros of any kind allowed). Let one of the measures σ, w be doubling, the other one arbitrary. Then the T_{a,b} are uniformly bounded from L^p(σ) to L^p(w) if and only if the quadratic tests hold, uniformly in a, b, for (T_{a,b},σ,w,p) and (T*_{a,b},w,σ,p′).

**S2.** Let p = 2, k(x,y) = (x_i−y_i)/|x−y|^{n+1}, σ arbitrary, and let w satisfy inf_{c∈ℝ}∫_R|x_i−c|²dw(x) ≥ c₁ℓ(R)²w(R) for all cubes R. If, uniformly in a, b, ‖T_{a,b}(1_Rq)‖_{L²(w)} ≤ K‖1_Rq‖_{L²(σ)} and ‖T*_{a,b}(1_Rq)‖_{L²(σ)} ≤ K‖1_Rq‖_{L²(w)} for all cubes R and all q(x) = α+βx_i, α, β ∈ ℂ, then ‖T_{a,b}‖_{L²(σ)→L²(w)} ≤ C(n,c₁)K.

**S3 (a finite model; no analysis).** Let 0 < β < 2. 𝒮 is a finite dyadic tree of cubes, σ a finite measure on the top cube with σ(S) > 0 for the cubes that are used, f_P = the average of f over P with respect to σ. A finite set of leaves is given; the leaf ℓ has a cube Q(ℓ) ∈ 𝒮, a mass r_ℓ > 0, a number κ_ℓ and numbers X_ℓ(P) for P ∈ 𝒮, P ⊋ Q(ℓ); ℓ ∈ S means Q(ℓ) ⊆ S; d(ℓ,P) = the number of generations between Q(ℓ) and P. Let y^S_ℓ = κ_ℓ+Σ_{S⊇P⊋Q(ℓ)}X_ℓ(P) and Vf(ℓ) = κ_ℓf_{Q(ℓ)}+Σ_{P⊋Q(ℓ)}f_PX_ℓ(P). Claim: there is a constant K = K(β) such that for every M there are such data with
 (a) Σ_{ℓ∈S}r_ℓ|y^S_ℓ|² ≤ Kσ(S) for all S; (b) Σ_{ℓ∈P}2^{βd(ℓ,P)}r_ℓ|X_ℓ(P)|² ≤ Kσ(P) for all P; (c) X_ℓ(P) = A_P(t_ℓ−τ_P) with real numbers A_P, τ_P, t_ℓ;
and nevertheless Σ_ℓr_ℓ|Vf(ℓ)|² ≥ M∫|f|²dσ for some f ≠ 0.
