Curated by Paata Ivanisvili

# N084(b), smooth metrics, Part II: realization of a stratified profile by exact eigenfunctions

Constructor B. Started 14:04 PT, Tuesday 29 December 2026. Skeleton saved 14:17 PT.

**Status: PROVED (Theorem R: realization of stratified profiles), finite and power version; the existence of the profiles is an explicit hypothesis.** First complete version 14:45 PT; second and third reading finished 15:11 PT (no change of a statement; notation cleaned, two sentences in Section 15 made more careful). The plan of Section 5 of the brief was checked step by step (Section 2): no obstruction; two steps had to be repaired (coordinates at Σ, saddle functions) and two were added. The finite and the power version are proved together; the only difference is whether τ is fixed or τ ≈ N^{−b}. *Not claimed here:* the existence of stratified profiles (Part I), hence Theorems A and B of the brief without this hypothesis; any explicit exponent.

**Main idea.** (1) Inside the tube {r < t} around the sphere Σ of codimension 2 the envelope N log r of w_N = Re(x₁+ix₂)^N is replaced by NF_t(r) with F_t = const+const·r^{ε₁}. It has a singularity at Σ, so at the scale 1/N near a point of Σ it is const+H|y′|^{ε₁} with H ≈ N^{1−ε₁}, and there the stratified profile with τ ≈ N^{−b} is inserted: const+Hφ. (2) Below the envelope e^Φ live complex waves at every point where the Hessian inequality (J) holds; a Gaussian sum of them has size e^Φ and no common zeros with its gradient. On an island {φ ≤ ℓ} the waves are switched off and replaced by −e^{Hℓ+const}v₀ with one fixed positive solution v₀; both functions are present in a neighbourhood of the boundary of the island, and each one is exponentially small where the other one is cut off. At the saddle points of φ an explicit function takes over. The sum U solves the equation up to a relative error N^{−D}, satisfies |U|+|∇U| ≥ N^{−B}·(envelope) with B independent of D, and is negative on the islands outside thin layers. (3) So a change of the metric of size N^{−P} and division by a positive function make U an exact eigenfunction with the same signs. (4) Simplicity of the eigenvalue, persistence and nested neighbourhoods give one metric.

## 1. Interface changes (for Constructor A)

Part II uses exactly the following object: the profile of Section 3 of the brief, made precise. **The two changes that Constructor A asked for are accepted: the margin in (J) is only τA/ρ outside the saddle balls, and (S4) is stated as in A's Theorem 1, item 3.** (14:41 PT: I compared the definition with the version of Theorem 1 in `constructor_A.md` of that time. Theorem 1 implies Definition 1.1 for every τ ∈ (0,τ_*], with G = G₀, constants independent of τ, and V ≤ |Ω| ≤ C_Vτ^{c_V}. Nothing else is needed from Part I.)

**Definition 1.1 (stratified profile).** n ≥ 3, ε₁ ∈ (0,1), r₀ ∈ (0,1/8], y = (y′,y″) ∈ ℝ²×ℝ^{n−2}, Q₀ = {r₀ < |y′| < 1, |y″| < 1}. A *stratified profile of fineness τ ∈ (0,1] with constants c₀ ∈ (0,1], C_j ≥ 1 (j = 1,2,…)* consists of
- **(S1)** finitely many pairwise disjoint compact sets I_i ⊂ Q₀, i = 1,…,m (islands), with smooth boundary, each the closure of its interior; levels ℓ_i ∈ ℝ; finitely many points p_k and radii ρ_k ∈ [τ,1] such that the balls B_k = B(p_k,ρ_k) are pairwise disjoint and contained in Ω := Q₀ ∖ ⋃I_i;
- **(S2)** an open set G ⊃ closure(Ω) and a real φ ∈ C^∞(G) with φ = |y′|^{ε₁} in a neighbourhood of ∂Q₀ and on G ∖ Q₀, φ = ℓ_i on ∂I_i, and φ > ℓ_i at the points of Ω near ∂I_i;
- **(S3)** for every y ∈ closure(Ω) ∖ ⋃B_k a number ρ(y) ∈ [τ,1] with B(y,ρ(y)) ⊂ G such that, with A = |∇φ(y)|, τ² ≤ A ≤ τ^{−2}, |D^jφ| ≤ C_j A ρ(y)^{1−j} on B(y,ρ(y)) for all j ≥ 1, and **(J)** D²φ(ν,ν) + D²φ(v,v) ≥ τA/ρ(y) at y for some unit vector v ⊥ ν = ∇φ(y)/A;
- **(S4)** ∇φ(p_k) = 0; the eigenvalues of D²φ(p_k) are −a₂ < 0 < a_j ≤ a₁ =: A_k (j = 3,…,n), all of absolute value ≥ c₀A_k, with a₁ − a₂ ≥ c₀A_k and τ² ≤ A_k ≤ τ^{−4}; and on B_k: |D^jφ| ≤ C_jA_kρ_k^{2−j} for j ≥ 2, |∇φ(y)| ≥ c₀A_k|y−p_k|, and for y ≠ p_k D²φ(ν,ν) + D²φ(v,v) ≥ c₀A_k for some unit vector v ⊥ ν = ∇φ(y)/|∇φ(y)|.

Its *volume* is V = |Ω ∩ {|y′| < 1/2, |y″| < 1/2}| (Ω contains the balls B_k).

Remarks for Part I.
1. *Saddles.* The exact saddle function is used only at the scale (HA_k)^{−1/2}N^{δ}, much smaller than τ, and packets are used for all larger |y−p_k|. This is why the last two statements of (S4) are needed in the whole punctured ball, with constants independent of τ. They are automatic after shrinking ρ_k by a constant factor: by Lemma 4.6 the eigenvalue condition and |D³φ| ≤ C₃A_k/ρ_k imply them for |y−p_k| ≤ c_*ρ_k, c_* = c_*(n,c₀,C₃).
2. *Balls.* The bounds in (S3) are required on the ball B(y,ρ(y)). They follow from pointwise bounds and |ρ(x)−ρ(y)| ≤ |x−y|/10, after replacing ρ by a constant multiple of ρ.
3. *Not needed:* a bound on the diameter of the islands (one positive solution v₀ on the whole tube around Σ serves all islands); a lower bound for the distance between islands (it follows from (S3): Lemma 4.4); values of φ inside the islands away from their boundary; the size of the neighbourhood of ∂Q₀; slow variation of ρ. If Part I works in finitely many cubes inside Q₀, put φ = |y′|^{ε₁} outside the cubes; this part is then counted in V.
4. *Metric.* The profile is needed for the Euclidean metric only. The metric at the chosen point of Σ is made exactly Euclidean by a linear map, and the difference between r^{ε₁} and |y′|^{ε₁} is interpolated outside Q₀ (Lemma 4.1). So how close g must be to the round metric depends neither on the profile nor on τ. (With a margin that tends to 0 with τ this step is necessary.)

## 2. Check of the plan of the brief

| Step of the plan (Section 5 of the brief) | Result |
|---|---|
| Global profile F(r) near Σ, metrics close to the round one | Correct, but only for t² ≤ ε₁/4: on the round sphere the sum in (J) is (F′/r)(ε₁−(1+ε₁)r²) (Lemma 4.2). It is stable under C¹-small changes of the metric of size c(n)ε₁. |
| Coordinates N·exp^{−1} at x_* ∈ Σ | **Repaired.** For g ≠ g_* the sphere Σ is not totally geodesic, so it is not {y′=0} in these coordinates, and in coordinates with r = \|x′\| the metric at x_* is only close to the Euclidean one. A block triangular linear map makes it exactly Euclidean and keeps Σ = {y′=0}; r^{ε₁} and \|y′\|^{ε₁} are interpolated outside Q₀ (4.1, 4.2). The error of the metric is then O(1/N) with all derivatives; this is enough, and it is needed because the margin in (J) is only τ. |
| Matching with w_N at r = t | Correct. The cut-off of w_N lies in t₀′ ≤ r ≤ t₀ < t, where w_N is exponentially smaller than the envelope; U = w_N for r ≥ t₂ > t. |
| Packets uniform over all scales | Correct. After scaling by the local scale ϱ_z there is one class of data and one large parameter K_z = ϱ_z\|∇Φ\| (4.4). A margin μ = τ costs only powers of τ: the phase Hessian stays bounded, only the gap is cμ, and K_zμ³ ≥ N^{c} is all that is needed (Lemma 5.3). |
| Packets near islands | **Added.** A packet centred near an island reaches into it, and there one must know φ ≤ ℓ_i. This follows from (S3) alone (Lemmas 4.4, 4.5(b)). |
| Island functions | One positive solution v₀ on the tube {r < 4s₀/N} serves all islands (Lemma 7.1; y is measured in units of s₀/N, s₀ = 1/16). |
| Saddle functions | **Repaired.** Re exp(H(c+½A(z₂+iz₁)²)) has a residual that is not small for the true metric and with the zero order term, and a perturbation series at a scale ≥ τ does not converge (each factor z̄ costs a factor H). At the scale (HA_k)^{−1/2}N^{δ} it can be corrected to any order, by a polynomial identity that needs n ≥ 3 (Lemmas 6.1–6.4). For this (J) is needed in the punctured ball around the saddle, up to this scale. |
| No common zeros, exponent B independent of the residual order D | Correct (Proposition 9.1); B depends only on n. The parameter δ of the saddles depends on D, but no exponent depends on δ. |
| Exact correction in dimension n, coefficients on small scales | Correct with other exponents: density d = q^{n/(n−2)}, equation −div(b∇v)+Λb^{n/(n−2)}v^{(n+2)/(n−2)}−Λσv = 0. The small scales cost powers of N, which are paid by D (Section 11). |
| Positivity of v, simplicity, persistence | Correct for every n ≥ 3 (Lemma 11.2, Proposition 12.2, Lemma 14.1). |
| A zero of u with \|y′\| slightly larger than r₀ | The brief takes it for granted; proved with Harnack's inequality (Lemma 13.1). |


## 3. Claims and notation

**Theorem R (realization; conditional on the existence of profiles).** Let n ≥ 3, ε₁ ∈ (0,1), r₀ ∈ (0,1/8].

(1) *Finite version.* Suppose that for every ε > 0 there is a stratified profile (Definition 1.1) with V ≤ ε, of some fineness τ and with some constants, all of which may depend on ε. Then every C^∞ neighbourhood of the round metric on S^n contains a smooth metric g for which there are real eigenfunctions f_j with eigenvalues λ_j → ∞ and metric balls D_j centred at zeros of f_j, with radii between cλ_j^{−1/2} and λ_j^{−1/2}, c > 0 absolute, such that Vol({f_j>0} ∩ D_j)/Vol(D_j) → 0.

(2) *Power version.* Suppose that there are constants c₀, C_j, C_V, c_V > 0 and a sequence τ_i → 0 such that for every i there is a stratified profile of fineness τ_i with constants c₀, C_j and V ≤ C_V τ_i^{c_V}. Then the same holds with Vol({f_j>0} ∩ D_j) ≤ λ_j^{−c} Vol(D_j), c = (1−ε₁)min(1,c_V)/50.

(3) *One profile.* If there is one profile with volume V, then every C^∞ neighbourhood of the round metric contains a smooth metric with infinitely many f_j, D_j as in (1) and Vol({f_j>0} ∩ D_j) ≤ C_nV·Vol(D_j), C_n depending only on n.

**Claim ledger.** Theorem R: [proved] below. Theorems A and B of the brief: [conditional on the existence of the profiles, Part I]. Nothing numerical is used.

**3.1. Sphere.** S^n = {(ξ,η) ∈ ℂ×ℝ^{n−1}: |ξ|²+|η|² = 1}, ξ = x₁+ix₂ = re^{iϑ}, r = |ξ|, Σ = {r=0}, g_* the round metric, w_N = Re ξ^N = r^N cos Nϑ, Λ = Λ_N = N(N+n−1). Since ξ^N is a homogeneous harmonic polynomial of degree N in ℝ^{n+1}, whose real part has Euclidean gradient of length Nr^{N−1} and radial derivative Nw_N on S^n,

(3.1) Δ_{g_*}w_N = −Λw_N, |∇w_N|²_{g_*} = N²(r^{2N−2} − w_N²) ≥ N²r^{2N−2}(1−r²).

Also |∇r|²_{g_*} = 1−r², |∇ϑ|²_{g_*} = r^{−2}, ∇r ⊥ ∇ϑ, Δ_{g_*}r² = 4−2(n+1)r².

**3.2. Numbers.** θ = 1−ε₁, b = θ/20, s₀ = 1/16, R_* = √ε₁/2 (so R_* < 1/2). For η₀ > 0 let 𝒱(η₀) be the set of smooth metrics on S^n with ‖g−g_*‖_{C²} < η₀. A small η₀ = η₀(n,ε₁,r₀) is fixed in Section 4. C^k norms and coordinate derivatives refer to a fixed finite atlas of S^n; ∇ is the Levi-Civita connection of the metric under consideration.

**3.3. One stage.** Fixed are: a metric g ∈ 𝒱(η₀) with g = g_* on {r ≥ R}; numbers R_*/2 ≤ R < R⁺ ≤ R_* and R < t₀′ < t₀ < t < t₁ < t₂ < t₃ < t₄ < R⁺ (so t₄ < 2t); constants c₀, C_j. Then N → ∞, and for each N a stratified profile with these constants and fineness τ ≥ N^{−b} is given. In (1) and (3) the profile does not depend on N.

*Constants.* c, C > 0 may depend on n, ε₁, r₀, g, the numbers t_i, the constants c₀, C_j, and on finitely many orders (J, D, M, δ) that are fixed before N. They do **not** depend on N, τ, the point, the island or the saddle. "N large" means N ≥ N₀ with N₀ depending on the same data. *Exponents* written E₁, E₂,… depend only on n.

**3.4. The outer envelope.** For 0 < r ≤ 2t put

(3.2) F_t(r) = log t + (1/(2ε₁))((r/t)^{ε₁} − 1), F_t′(r) = ½t^{−ε₁}r^{ε₁−1}, H = (1/(2ε₁))(s₀/t)^{ε₁}N^{θ}, Φ_* = N(log t − 1/(2ε₁)).

As d/dr(F_t − log r) = r^{−1}(½(r/t)^{ε₁} − 1) < 0 for r ≤ 2t, we have F_t > log r for r < t, F_t < log r for t < r ≤ 2t, and F_t − log r ≥ c > 0 for r ≤ t₀. For r ≤ 2t ≤ 1 also F_t′(r) ≥ ½t^{−ε₁}(2t)^{ε₁−1} ≥ 1/(4t) ≥ 1/2.

## 4. The envelope: regular points

**4.1. Coordinates near a point of Σ.** Let x_* = (0,(1,0,…,0)) ∈ Σ and use the chart x = (x′,x″) ∈ ℝ²×ℝ^{n−2}, |x| < 1/2, ↦ (ξ,η) = (x′,((1−|x|²)^{1/2},x″)). Here r = |x′|, Σ = {x′=0}, and g_* = |dx|² + (x·dx)²/(1−|x|²) is |dx|² at x = 0. The matrix G = (g_ij(0)) of g at x_* satisfies |G−I| ≤ C(n)η₀. Write G = 𝖳ᵗ𝖳 with 𝖳 = [[T₁,0],[T₂,T₃]] block lower triangular (T₃ = (G_{″″})^{1/2}, T₂ = T₃^{−1}G_{″′}, T₁ = (G_{′′}−T₂ᵗT₂)^{1/2}); then |𝖳−I| ≤ C(n)η₀. Put

(4.1) y = (N/s₀)𝖳x, hence y′ = (N/s₀)T₁x′ and r = (s₀/N)|T₁^{−1}y′|; g̃ = (N/s₀)²g.

In the coordinates y the metric g̃ has the matrix 𝖳^{−t}(g_ij(x))𝖳^{−1}, which is I at y = 0, so

(4.2) |∂_y^α(g̃_ij − δ_ij)| ≤ C_α N^{−1} for |y| ≤ 10 and every α; Δ_g + Λ = (N/s₀)²(Δ_g̃ + λ₀), λ₀ = s₀²Λ/N² ≤ 2s₀² (N ≥ n).

(So Σ is flattened and the metric at x_* is exactly Euclidean. The coordinates N·exp^{−1} of the brief do not do this: Σ is in general not totally geodesic for g.)

**4.2. Extension of the profile.** Let α₁(y′), α₂(y″) be fixed smooth functions with values in [0,1], α₁ = 0 for |y′| ≤ 5/4, α₁ = 1 for |y′| ≥ 2, the same for α₂(y″), χ₀ = 1−(1−α₁)(1−α₂), E(y) = I₂+χ₀(y)(T₁^{−1}−I₂), 𝔪(y) = |E(y)y′|. Let Q̂ = {|y′|<3,|y″|<3}, Q̂⁺ = {|y′|<4,|y″|<4}. Put φ = 𝔪^{ε₁} on Q̂⁺∖Q₀, y′ ≠ 0. By (S2), and since 𝔪 = |y′| for |y′|,|y″| ≤ 5/4, φ is now smooth on the open set Ĝ = (G∩Q₀) ∪ {y ∈ Q̂⁺∖Q₀: y′≠0}. Let I₀ = {y ∈ Q̂⁺: 𝔪(y) ≤ r₀}, ℓ₀ = r₀^{ε₁}, and Ω̂ = Q̂⁺∖⋃_{i≥0}I_i. For |y′| ≤ 5/4 the matrix E depends only on y″, so I₀ is a tube with elliptic cross-section and smooth boundary (it is |y′| ≤ r₀ for |y″| ≤ 5/4); it is disjoint from the other islands. For every i ≥ 0: φ = ℓ_i on ∂I_i, and φ > ℓ_i at the points of Ω̂ near ∂I_i.

**Lemma 4.1.** There is η₀ > 0 depending only on n, ε₁, r₀ such that for g ∈ 𝒱(η₀) and every y ∈ closure(Ω̂)∩Q̂ outside ⋃½B_k, ½B_k := B(p_k,ρ_k/2), there is ρ(y) ∈ [cτ,1/8] with B(y,ρ(y)) ⊂ Ĝ and, with A = |∇φ(y)| and a unit vector v ⊥ ν = ∇φ(y)/A,

(4.3) cτ² ≤ A ≤ Cτ^{−2}; |D^jφ| ≤ CAρ(y)^{1−j} on B(y,ρ(y)), j ≥ 1; D²φ(ν,ν)+D²φ(v,v) ≥ cτA/ρ(y) at y.

For y ∈ ½B_k∖{p_k} put ρ(y) = ½|y−p_k|. Then B(y,ρ(y)) ⊂ B_k and

(4.3′) cA_k|y−p_k| ≤ A ≤ CA_k|y−p_k|; |D^jφ| ≤ CAρ(y)^{1−j} on B(y,ρ(y)), j ≥ 1; D²φ(ν,ν)+D²φ(v,v) ≥ cA/ρ(y) at y.

*Proof.* (i) *The function 𝔪^{ε₁} on Q̂⁺∩{|y′| ≥ r₀/4}.* Its C^j norms are bounded by constants, and its C² distance to |y′|^{ε₁} is ≤ C(n,ε₁,r₀)η₀. For |y′|^{ε₁} the sum in (J) with v the angular unit vector is ε₁(ε₁−1)|y′|^{ε₁−2}+ε₁|y′|^{ε₁−2} = ε₁²|y′|^{ε₁−2}, and the gradient is ε₁|y′|^{ε₁−1}. So for small η₀ the sum in (J) for 𝔪^{ε₁} is ≥ c and its gradient is between c and C on this set, and ½|y′| ≤ 𝔪 ≤ 2|y′|.
(ii) *y ∈ closure(Ω)∖⋃B_k.* Replace the ρ(y) of (S3) by ρ(y)/8. The new ball lies in G; its part outside Q₀ lies in {|y′|,|y″| ≤ 9/8}, where 𝔪 = |y′|, and does not meet {y′=0}, because there |y′|^{ε₁} is not smooth, while φ = |y′|^{ε₁} is smooth on G∖Q₀. So (S3) gives (4.3).
(ii′) *y ∈ B_k∖½B_k.* By (S4), A ≈ A_kρ_k (two-sided bounds with constants). Let y₂ be the point of ∂B_k nearest to y. The balls B_j are open and disjoint, so y₂ ∈ closure(Ω)∖⋃B_j, (S3) holds at y₂, and |∇φ(y₂)| ≈ A_kρ_k ≈ A by continuity; hence cτ² ≤ A ≤ Cτ^{−2}. Take ρ(y) = τ/8. If |y−y₂| ≥ τ/2, the ball lies in B_k, where |D^jφ| ≤ CA_kρ_k^{2−j} ≤ CAτ^{1−j}; if |y−y₂| < τ/2, it lies in B(y₂,ρ(y₂)), where |D^jφ| ≤ CAρ(y₂)^{1−j} ≤ CAτ^{1−j}, and as in (ii) it lies in Ĝ. The sum in (J) is ≥ c₀A_k ≥ cA/ρ_k ≥ cA = (c/8)τA/ρ(y).
(ii″) *y ∈ ½B_k∖{p_k}.* B(y,ρ(y)) ⊂ B_k. (S4) and |D²φ| ≤ C₂A_k give the bounds for A; for j ≥ 2, |D^jφ| ≤ C_jA_kρ_k^{2−j} ≤ CA_k|y−p_k|^{2−j} ≤ CAρ(y)^{1−j}; and c₀A_k ≥ cA/ρ(y).
(iii) *y ∈ Q̂∖Q₀, 𝔪(y) ≥ r₀.* Then |y′| ≥ r₀/2, and near y (or by continuity at y, if y ∈ ∂Q₀) φ = 𝔪^{ε₁}, so A ≈ 1 and the sum in (J) is ≥ c. Let y₁ be a point of closure(Q₀) nearest to y. If |y−y₁| ≥ τ/8, the ball of radius r₀τ/8 about y does not meet Q₀ and lies in {|y′| ≥ r₀/4}; take ρ(y) = r₀τ/8. If |y−y₁| < τ/8, then y₁ ∈ ∂Q₀ ⊂ closure(Ω), y₁ ∉ ⋃B_k (B_k ⊂ Ω ⊂ Q₀), and B(y,τ/8) ⊂ B(y₁,τ/4) ⊂ B(y₁,ρ(y₁)) ∩ {|y′|,|y″| ≤ 5/4}; by (S3) at y₁, where |∇φ(y₁)| ≈ 1, |D^jφ| ≤ Cρ(y₁)^{1−j} ≤ Cτ^{1−j} on this ball, and as in (ii) it does not meet {y′=0}. Take ρ(y) = τ/8. In both cases τA/ρ(y) ≤ C, so (4.3) holds. ∎

**4.3. The global envelope.** Let 𝒵 ⊂ S^n be the set y ∈ Q̂. For x with 0 < r ≤ 2t put

(4.4) Φ(x) = Φ_*+Hφ(y) if x ∈ 𝒵, y ∈ Ĝ; Φ(x) = NF_t(r) if x ∉ 𝒵.

Where χ₀ = 1, 𝔪 = |T₁^{−1}y′| = Nr/s₀ and Φ_*+H(Nr/s₀)^{ε₁} = NF_t(r) by (3.2). So Φ is smooth where it is defined, and I₀ continues outside 𝒵 as {r ≤ r₀s₀/N}: a compact tube around Σ with smooth boundary. Let Φ_i = Φ_*+Hℓ_i, the value of Φ on ∂I_i, i ≥ 0.

**Lemma 4.2 (tube).** If η₀ = η₀(n,ε₁) is small and g ∈ 𝒱(η₀), then for 0 < r ≤ R_* the function f = F_t(r) satisfies ½F_t′ ≤ |∇_g f|_g ≤ 2F_t′ and, with ν = ∇_g f/|∇_g f|_g, there is a g-unit vector v ⊥ ν with Hess_g f(v,v) ≥ 0 and Hess_g f(ν,ν)+Hess_g f(v,v) ≥ (ε₁/4)F_t′(r)/r.

*Proof.* First g = g_*. With s = arcsin r, the distance to Σ, g_* = ds²+sin²s dϑ²+cos²s g_{S^{n−2}}, so for f = f(s): Hess f = f″ds²+f′ sin s cos s dϑ² − f′ sin s cos s g_{S^{n−2}}. Here f′ = F_t′cos s, f″ = F_t″cos²s−F_t′sin s, F_t″ = (ε₁−1)F_t′/r. For v = ∂_ϑ/sin s: Hess f(v,v) = f′cot s = (F_t′/r)(1−r²) ≥ ¾F_t′/r, and

(4.5) f″+f′cot s = (F_t′/r)[(ε₁−1)(1−r²)−r²+(1−r²)] = (F_t′/r)[ε₁−(1+ε₁)r²] ≥ (ε₁/2)F_t′/r, because r² ≤ R_*² = ε₁/4.

Also |∇f| = F_t′cos s ∈ [¾F_t′,F_t′] and |Hess f| ≤ 3F_t′/r. For general g: |Hess_g f−Hess_{g_*}f| ≤ Cη₀|df| ≤ Cη₀F_t′/r (Christoffel symbols), and ν and the normalized projection of v to ν^⊥ change by O(η₀). So all claims hold if η₀ ≤ c(n)ε₁. ∎

This is the only place where t must be small: t² ≤ ε₁/4.

**Lemma 4.3 (level sets).** Let φ be smooth on B(q,ρ), A = |∇φ(q)| > 0, ν = ∇φ(q)/A, |D²φ| ≤ K̄A/ρ on B(q,ρ), K̄ ≥ 1. Let 0 < c̃ ≤ 1/(8K̄) and 𝔅 = 𝔅(q,c̃ρ) = {q+w+sν: w ⊥ ν, |w| < c̃ρ, |s| < c̃ρ}. Then 𝔅 ⊂ B(q,2c̃ρ), |∇φ−Aν| ≤ A/4 on 𝔅, and there is a smooth function h on {|w| < c̃ρ} with |h| < c̃ρ/2 such that at x = q+w+sν ∈ 𝔅 the number φ(x)−φ(q) has the sign of s−h(w), and ¾A|s−h(w)| ≤ |φ(x)−φ(q)| ≤ (5/4)A|s−h(w)|.

*Proof.* On 𝔅 |∇φ−Aν| ≤ (K̄A/ρ)·2c̃ρ ≤ A/4, so ∂_sφ ∈ [¾A,(5/4)A]. As ∇φ·w = (∇φ−Aν)·w, |φ(q+w)−φ(q)| ≤ A|w|/4 < Ac̃ρ/4. So φ(q+w±(c̃ρ/2)ν)−φ(q) is > 0, respectively < 0, and there is a unique zero h(w) in between; h is smooth by the implicit function theorem. Integrate ∂_sφ from h(w) to s. ∎

**Lemma 4.4 (boundaries of islands).** Let i ≥ 0, q ∈ ∂I_i∩Q̂, B(q,ρ) ⊂ Ĝ with ρ ≤ 1/8, and let the hypotheses of Lemma 4.3 hold. Then I_i∩𝔅 = {s ≤ h(w)} = {φ ≤ ℓ_i}∩𝔅, ∂I_i∩𝔅 = {s = h(w)}, and 𝔅 meets no other island.

*Proof.* S = {s=h(w)} = {φ=ℓ_i}∩𝔅 is a connected hypersurface. ∂I_i∩𝔅 is a non-empty closed subset of S; it is open in S, because ∂I_i and S are smooth hypersurfaces and one is contained in the other. So ∂I_i∩𝔅 = S. Each of the connected sets {s<h}, {s>h} does not meet ∂I_i, so it lies in I_i or in its complement; near q exactly one side belongs to I_i, and on the other side φ > ℓ_i. This gives the first two claims.
Suppose that I_j, j ≠ i, meets 𝔅. Then I_j∩𝔅 ⊂ 𝔅₊ := {s>h}. If ∂I_j∩𝔅₊ = ∅, then 𝔅₊ ⊂ I_j, and S ⊂ closure(𝔅₊) gives a point of I_i∩I_j, a contradiction. Otherwise take q′ = q+w+s′ν ∈ ∂I_j∩𝔅₊. Since ∇φ(q′) ≠ 0, near q′ the set ∂I_j is {φ=ℓ_j} and I_j is {φ≤ℓ_j}; so q+w+sν ∈ I_j for s < s′ close to s′. On h(w) ≤ s < s′ we have φ < ℓ_j, so this segment does not meet ∂I_j and stays in I_j, down to s = h(w), a point of I_i. Contradiction. ∎

**4.4. Normalized data and regular points.** Let 𝔹 = {X ∈ ℝⁿ: |X| ≤ 1}. For μ ∈ (0,1], β₀ and K̄ = (K̄_j) let 𝒟(μ,β₀,K̄) be the set of all (h,ψ,β,v) with: h a smooth metric on 𝔹, h_ij(0) = δ_ij, ∂h_ij(0) = 0, ½I ≤ (h_ij) ≤ 2I; ψ ∈ C^∞(𝔹) real, ψ(0) = 0, e := ∇ψ(0) a unit vector; |∂^αh_ij|, |∂^αψ| ≤ K̄_{|α|} on 𝔹; 0 ≤ β ≤ β₀; v ⊥ e a unit vector; and

(4.6) ∂²ψ(0)(e,e)+(1+β²)∂²ψ(0)(v,v) ≥ μ.

A point z ∈ S^n is **regular at scale ϱ ∈ (0,1] with margin μ** if Φ is smooth on the closed ball B_g(z,ϱ), ∇Φ(z) ≠ 0 and, with a g-orthonormal basis E_i of T_zS^n,

(4.7) Ψ_z(X) = exp_z(ϱΣX_iE_i), h = ϱ^{−2}Ψ_z^*g, K = K_z = ϱ|∇_gΦ(z)|_g, ψ = K^{−1}(Φ∘Ψ_z−Φ(z)), β = Λ^{1/2}/|∇_gΦ(z)|_g

form, with some v, an element of 𝒟(μ,β₀,K̄); β₀ = 6 and K̄ (constants) are fixed below. In these coordinates

(4.8) Δ_g+Λ = ϱ^{−2}(Δ_h+K²β²).

Let δ ∈ (0,θ/20]. For a saddle p_k let 𝒰_k = {y: HA_k|y−p_k|² < c₉N^{2δ}}, c₉ = 1/12; for large N this is a small part of ½B_k. **The set 𝒰 of centres** consists of all x with r(x) ≤ t₁ that do not lie in any 𝒰_k and that lie either outside ⋃_{i≥0} int I_i, or in some I_i with d_g(x,∂I_i) ≤ c₈τ²/N.

**Lemma 4.5 (regular points).** For suitable constants c₈, c₁₀, K̄ and all large N, every z ∈ 𝒰 is regular at a scale ϱ_z ∈ [N^{−2},c₁₀] with a margin μ_z ∈ (0,1], and
(a) N/4 ≤ |∇_gΦ(z)|_g ≤ N³, K_z ≤ N², K_zμ_z³ ≥ cN^{2δ};
(b) if x ∈ B_g(z,ϱ_z)∩I_i, then Φ(x) ≤ Φ_i; if moreover Φ(x) ≥ Φ_i−E log N, where E is a constant, then d_g(x,∂I_i) ≤ C(log N)τ^{−2}H^{−1}N^{−1};
(c) B_g(z,ϱ_z) ⊂ {r < t₂}.

*Proof.* Note β² ≤ 2N²·16/N² < 36 by (a). (c) holds if c₁₀ is small compared with t₂−t₁. We write y = y(z).

*Case 1: z not in {|y′|<5/2, |y″|<5/2}.* Put ϱ_z = c₁₀r(z). Since r(z) ≥ c/N, for small c₁₀ the ball does not meet {|y′|≤2, |y″|≤2}, so Φ = NF_t(r) on it. In charts in which r = |x′| near Σ, |∂^αF_t(r)| ≤ C_αF_t′(r(z))r(z)^{1−|α|} on the ball, |α| ≥ 1; with Lemma 4.2 this bounds the derivatives of ψ, and (4.6) holds with μ_z = c₁₀ε₁/8, because its left side is (ϱ/|∇_gΦ|)[Hess Φ(ν,ν)+(1+β²)Hess Φ(v,v)]. By (3.2), Lemma 4.2 and 3.4: N/4 ≤ ½NF_t′ ≤ |∇_gΦ(z)| ≤ 2NF_t′ ≤ CN^{1+θ}, and K_z ≥ cN(r/t)^{ε₁} ≥ cN^{θ}. In (b) only I₀ = {r ≤ r₀s₀/N} can occur, Φ increases with r, and |∇_gΦ| ≥ cN^{1+θ} for r ≤ r₀s₀/N.

*Case 2: |y′|,|y″| < 5/2, z ∉ int I_i for all i, y ∉ ⋃½B_k.* Take ρ = ρ(y) from Lemma 4.1 and ϱ_z = (s₀/N)c₁₀ρ, so that B_g(z,ϱ_z) = B_g̃(y,c₁₀ρ) ⊂ B(y,2c₁₀ρ). By (4.2) the normal coordinates of g̃ at y differ from affine ones by O(N^{−1}) in every C^j. So |∇_gΦ(z)| = (N/s₀)HA(1+O(1/N)), K_z = c₁₀ρHA(1+O(1/N)), and the derivatives of ψ are bounded by (4.3). The left side of (4.6) is c₁₀ρ|∇_g̃φ|^{−1}[Hess_g̃φ(ν̃,ν̃)+(1+β²)Hess_g̃φ(ṽ,ṽ)]; the replacement of the Euclidean by g̃-quantities costs C A/(ρN) in the bracket, and β²|Hess_g̃φ| ≤ C(HA)^{−2}A/ρ ≤ Cτ^{−4}H^{−2}A/ρ. Both are small compared with τA/ρ, because τ ≥ N^{−θ/20}. So (4.6) holds with μ_z = cτ. Further K_zμ_z³ ≥ cHρAτ³ ≥ cHτ⁶ ≥ cN^{θ−6b} ≥ N^{2δ} for large N, and the other bounds in (a) and ϱ_z ≥ cτ/N ≥ N^{−2} follow from cτ² ≤ A ≤ Cτ^{−2}.

*Case 3: y ∈ ½B_k∖𝒰_k.* The same with (4.3′), ρ = ½|y−p_k|, margin μ_z = c. Now HA ≥ cHA_k|y−p_k| ≥ c(HA_k)^{1/2}N^{δ} → ∞, K_z ≥ cHA_k|y−p_k|² ≥ cN^{2δ}, |∇_gΦ| ≤ CN·HA_k ≤ CN^{1+θ}τ^{−4} ≤ N³, and ϱ_z ≥ cN^{−1}(HA_k)^{−1/2} ≥ N^{−2}.

*Case 4: |y′|,|y″| < 5/2, z ∈ I_i, d_g(z,∂I_i) ≤ c₈τ²/N.* Let q ∈ ∂I_i be a nearest point, |y−q| ≤ Cc₈τ². As q ∈ closure(Ω̂) and q ∉ ⋃B_k, Lemma 4.1 applies at q; put ρ = ρ(q)/2, so ρ ≥ cτ and B(y,ρ) ⊂ B(q,ρ(q)). From q to y the gradient of φ changes by at most CA(q)|y−q|/ρ, the Hessian by at most CA(q)|y−q|/ρ² ≤ Cc₈τA(q)/ρ, and ν, v by at most C|y−q|/ρ ≤ Cc₈τ. So for small c₈ the bounds (4.3) hold at y, with ρ and with half of the margin, and one proceeds as in Case 2.

*(b) in Cases 2–4.* Let ρ be the number used at z: φ is smooth on B(y,ρ) and |D²φ| ≤ CA(y)/ρ there. Let y_x = y(x), |y_x−y| ≤ 2c₁₀ρ. If z ∉ I_i, let q ∈ ∂I_i be a point of the segment from y to y_x; in Case 4 let q be the point used there. If c₈ is small compared with c₁₀, then |q−y|, |q−y_x| ≤ 4c₁₀ρ, B(q,ρ/2) ⊂ B(y,ρ) and A(q) ≥ A(y)/2. So Lemma 4.4 applies at q with the radius ρ/2 and a constant K̄, and y_x ∈ 𝔅(q,c̃ρ/2) if c₁₀ is small. Hence φ(y_x) ≤ ℓ_i, and by Lemma 4.3 the distance from y_x to ∂I_i is at most (4/3)(ℓ_i−φ(y_x))/A(q) ≤ C(E log N/H)τ^{−2}; here A(q) ≥ cτ² by Lemma 4.1. ∎

**Lemma 4.6 (saddles; for Part I).** Suppose ∇φ(p_k) = 0, the eigenvalues of Q = D²φ(p_k) are as in (S4), and |D³φ| ≤ C₃A_k/ρ_k on B_k. There is c_* = c_*(c₀,C₃) > 0 such that for 0 < |y−p_k| ≤ c_*ρ_k: ½c₀A_k|y−p_k| ≤ |∇φ(y)| ≤ 2A_k|y−p_k|, and D²φ(ν,ν)+D²φ(v,v) ≥ ½c₀A_k ≥ ¼c₀|∇φ(y)|/|y−p_k| for some unit v ⊥ ν = ∇φ(y)/|∇φ(y)|.

*Proof.* Put z = y−p_k. |∇φ(y)−Qz| ≤ C₃A_k|z|²/ρ_k and c₀A_k|z| ≤ |Qz| ≤ A_k|z| give the first claim. Let f₁, f₂, f₃,… be unit eigenvectors for −a₂, a₁, a₃,…. For every unit ν there is a plane Π ∋ ν with tr(Q|_Π) ≥ c₀A_k: if ν ≠ ±f₂, let Π be spanned by f₂ and the unit vector ν₁ in the direction of the component of ν orthogonal to f₂; tr(Q|_Π) = a₁+Q(ν₁,ν₁) ≥ a₁−a₂ ≥ c₀A_k. If ν = ±f₂, take f₂, f₃ (n ≥ 3); the trace is a₁+a₃. Let v ∈ Π, v ⊥ ν. Since |D²φ(y)−Q| ≤ C₃A_k|z|/ρ_k, the claim follows for small c_*. ∎

## 5. Packets

**Lemma 5.1 (phase Hessian).** Let 𝓗 be a real symmetric n×n matrix, e, v orthonormal, 1 ≤ a ≤ 2, a ≤ q ≤ C′, p = ae+iqv, m = a²𝓗(e,e)+q²𝓗(v,v). There is a complex symmetric Q with Qp = 0, Re Q = 𝓗−(m/(a²+q²))I and |Q| ≤ C(n,C′)|𝓗|.

*Proof.* U = 𝓗−(m/(a²+q²))I satisfies a²U(e,e)+q²U(v,v) = 0. Let D be the real symmetric matrix with D(e,e) = −(q/a)U(e,v), D(v,v) = (a/q)U(e,v), D(e,v) = (a/q)U(e,e) = −(q/a)U(v,v), D(e,w) = −(q/a)U(v,w), D(v,w) = (a/q)U(e,w), D(w,w′) = 0 for w, w′ ⊥ e, v. Then De = −(q/a)Uv, Dv = (a/q)Ue, and Q = U+iD satisfies Qp = (aUe−qDv)+i(qUv+aDe) = 0. ∎

**Lemma 5.2.** Let p be as in Lemma 5.1 and 𝒫_m the space of complex homogeneous polynomials of degree m on ℝⁿ. Then p·∂: 𝒫_{m+1} → 𝒫_m has a right inverse with norm ≤ C(n,m,C′).

*Proof.* In orthonormal coordinates with first axes e, v: p·∂ = a(∂₁+κ∂₂), κ = iq/a. Let I₁f = ∫₀^{X₁}f dX₁. The operator T = κ∂₂I₁ maps 𝒫_m to itself and lowers the degree in X₂, so T^{m+1} = 0, and (∂₁+κ∂₂)I₁Σ_{j≤m}(−T)^j = (1+T)Σ_{j≤m}(−T)^j = 1. ∎

**Lemma 5.3 (packets, normalized).** Let β₀ ≥ 1, a sequence K̄, a number ϵ₀ ∈ (0,1) and integers J, D ≥ 1 be given. There are R₁ ∈ (0,1/2] and K₀, C, c > 0 such that for every (h,ψ,β,v) ∈ 𝒟(μ,β₀,K̄), μ ∈ (0,1], and every K ≥ K₀ with Kμ³ ≥ K^{ϵ₀} there are Z₁,…,Z_n ∈ C_c^∞(B(0,R₁μ);ℂ) with

(5.1) |∂^αZ_a| ≤ CK^{|α|}e^{Kψ} (|α| ≤ J+2), |∂^α(Δ_h+K²β²)Z_a| ≤ CK^{−D}e^{Kψ} (|α| ≤ J);

(5.2) Σ_a|λZ_a(X)+K^{−1}w·∇Z_a(X)|² ≥ c(μ/K)e^{2Kψ(X)}(λ²+|w|²) for |X| ≤ K^{−2}, λ ∈ ℝ, w ∈ ℝⁿ.

*Proof.* Constants depend on β₀, K̄, ϵ₀, J, D, not on the datum, μ, K. Note Kμ ≥ K^{ϵ₀}.
*Step 1: initial data.* Let 𝓗 = ∂²ψ(0), δ_K = (μ/K)^{1/2} = μ(Kμ)^{−1/2}, e, v, e₃,…,e_n an orthonormal basis, η = c′μ, v₂ = v, v_j = (v+ηe_j)/(1+η²)^{1/2} (3 ≤ j ≤ n), and

p_j = e+i(1+β²)^{1/2}v_j (2 ≤ j ≤ n), p₁ = (1+δ_K)e+i((1+δ_K)²+β²)^{1/2}v.

Then p_a·p_a = −β² (bilinear). For p_j, p₁ the number m of Lemma 5.1 is ≥ μ−Cη, respectively ≥ μ−Cδ_K, by (4.6); so it is ≥ μ/2 for small c′ and large K. Lemma 5.1 gives Q_a with Q_ap_a = 0, |Q_a| ≤ C and Re Q_a ≤ 𝓗−4c₁μI. (The bound for Q_a does not deteriorate as μ → 0; only the gap does.)
*Step 2: phase.* Let L ≥ 4. There is a polynomial S = S_a = p·X+½Q(X,X)+S₃+…+S_L, S_j ∈ 𝒫_j, with bounded coefficients, such that 𝓔 = h^{ij}∂_iS∂_jS+β² vanishes to order L at 0 (all Taylor coefficients of degree < L are 0). Degree 0: p·p+β² = 0. Degree 1: 2(Qp)·X = 0, since ∂h(0) = 0. In degree m, 2 ≤ m ≤ L−1, S_{m+1} enters only through 2p·∂S_{m+1}, and the other terms are known; use Lemma 5.2.
*Step 3: amplitudes.* Let 𝒯f = 2h^{ij}∂_iS∂_jf+(Δ_hS)f. In the same way there are polynomials V₀,…,V_{J₁} of degree ≤ L with bounded coefficients, V₀(0) = 1, V_i(0) = 0 for i ≥ 1, such that 𝒯V_i+Δ_hV_{i−1} (V_{−1} = 0) vanishes to order L at 0 for 0 ≤ i ≤ J₁: V_{i,m+1} enters in degree m ≤ L−1 only through 2p·∂V_{i,m+1}, and V_{i−1} is already known. Put V = ΣK^{−i}V_i. Direct differentiation gives

(5.3) e^{−KS}(Δ_h+K²β²)(e^{KS}V) = K²𝓔V+Σ_{i=0}^{J₁}K^{1−i}(𝒯V_i+Δ_hV_{i−1})+K^{−J₁}Δ_hV_{J₁}.

*Step 4: localization.* Re S−ψ has linear part 0 or δ_Ke·X, quadratic part ≤ −2c₁μ|X|², and a remainder ≤ C|X|³. So for |X| ≤ R₁μ with R₁ = R₁(L) small, Re S−ψ ≤ δ_K|X|−c₁μ|X|², and since Kδ_K² = μ,

(5.4) |e^{KS}| ≤ Ce^{Kψ−½c₁Kμ|X|²} (|X| ≤ R₁μ).

Put Z = ω(X/(R₁μ))e^{KS}V with a fixed cut-off ω, ω = 1 for |X| ≤ 1/2, supp ω ⊂ {|X| < 1}. A derivative costs at most CK (on ω: C/μ ≤ CK). This is the first part of (5.1). For the second part: where ω = 1, a derivative of order |α| ≤ J of e^{KS} times a function vanishing to order L is at most CK^{J}(Kμ)^{−(L−J)/2}e^{Kψ}, because sup_X|X|^me^{−½c₁Kμ|X|²} ≤ C_m(Kμ)^{−m/2}. So the residual is ≤ C(K^{J+2−ϵ₀(L−J)/2}+K^{J−J₁})e^{Kψ}. Take J₁ = J+D and L ≥ J+2(J+D+2)/ϵ₀. Where ω is not constant, |X| ≥ R₁μ/2 and |e^{KS}| ≤ Ce^{Kψ−cKμ³} ≤ Ce^{Kψ−cK^{ϵ₀}}, which beats all powers of K.
*Step 5: jets.* For |X| ≤ K^{−2}: ω = 1, K|S|+K|ψ| ≤ C/K, V = 1+O(1/K), ∇S = p+O(K^{−2}). So e^{−Kψ}(Z_a,K^{−1}∇Z_a) = (1,p_a)+O(1/K). Let T = max_a|λ+w·p_a|. The real parts of a = 1, 2 give δ_K|w·e| ≤ 2T and |λ| ≤ T+2T/δ_K; the imaginary parts give |w·v_j| ≤ T, hence |w·v| ≤ T and |w·e_j| ≤ 3T/η. As δ_K ≤ Cη, |λ|+|w| ≤ CT/δ_K. The error O(1/K) changes T by at most (C/K)(|λ|+|w|), which is small compared with δ_K(|λ|+|w|), because 1/(Kδ_K) = (Kμ)^{−1/2}. This gives (5.2). ∎

**Lemma 5.4 (packets on S^n).** Let J, D ≥ 1 be given. For all large N, every z ∈ 𝒰 has functions Z_{z,1},…,Z_{z,n} ∈ C_c^∞(B_g(z,ϱ_z);ℂ) with

(5.5) |∇^jZ_{z,a}| ≤ CN^{4j}e^{Φ} (j ≤ J+2), |∇^j(Δ_g+Λ)Z_{z,a}| ≤ N^{−D}e^{Φ} (j ≤ J);

(5.6) Σ_a|λZ_{z,a}(x)+dZ_{z,a}(x)(ζ)|² ≥ N^{−3}e^{2Φ(x)}(λ²+|ζ|_g²) for d_g(x,z) ≤ N^{−9}, λ ∈ ℝ, ζ ∈ T_xS^n.

*Proof.* Let K = K_z, μ = μ_z. By Lemma 4.5, K^{δ/2} ≤ N^{δ} ≤ Kμ³ and K ≥ cN^{2δ} → ∞. Apply Lemma 5.3 with ϵ₀ = δ/2 and D₀ ≥ (D+2J+6)/(2δ) in place of D, and put Z_{z,a}(Ψ_z(X)) = e^{Φ(z)}Z_a(X); note e^{Φ(z)+Kψ} = e^{Φ}. A derivative in x costs ϱ_z^{−1} compared with one in X, K/ϱ_z = |∇_gΦ(z)| ≤ N³, and by (4.8) the residual is ≤ Cϱ_z^{−2−J}K^{−D₀}e^{Φ} ≤ CN^{4+2J−2δD₀}e^{Φ}. For (5.6): |X| ≤ N^{−9}/ϱ_z ≤ N^{−7} ≤ K^{−2}, and dZ(ζ) = e^{Φ(z)}(K/ϱ_z)K^{−1}w·∇_XZ_a with |w| ≈ |ζ|_g; use (5.2), K/ϱ_z ≥ N/4 and μ/K ≥ cτN^{−2}. ∎

## 6. Saddle functions

At a critical point the packets are useless (∇S = 0), and the function Re exp(H(c+½A(z₂+iz₁)²)) of the brief solves only Laplace's equation for the flat metric: its residual for (4.2) is not small. It can be corrected to any order, but at a scale only slightly larger than (HA_k)^{−1/2}. This uses n ≥ 3 a second time.

**Lemma 6.1.** Let n ≥ 3, Z = (Z₁,Z₂,Z″) ∈ ℝⁿ, ζ = Z₂+iZ₁, f = e^{ζ²/2}. For every polynomial R ∈ ℂ[Z] there is a polynomial P with Δ(Pf) = Rf; its degree and coefficients are bounded in terms of n, the degree of R and the size of the coefficients of R.

*Proof.* Let Δ″ be the Laplacian in Z″ ∈ ℝ^{n−2}. Then Δ = 4∂_ζ∂_{ζ̄}+Δ″, and ∂_{ζ̄}f = 0, ∂_ζf = ζf give Δ(Pf) = f·(Δ″+𝖬)P with 𝖬 = 4∂_{ζ̄}(∂_ζ+ζ). On polynomials in Z″ the operator Δ″ has a right inverse Γ: with J₃ = ∫₀^{Z₃} and Δ″ = ∂₃²+Δ‴ put Γ = Σ_j(−1)^jJ₃^{2(j+1)}(Δ‴)^j, a finite sum on every polynomial. Extend Γ linearly over ℂ[ζ,ζ̄]; it commutes with 𝖬. Since ∂_{ζ̄} commutes with ∂_ζ+ζ, 𝖬^{d+1}R = 0 if R has degree d in ζ̄. So P = Σ_{j=0}^{d}(−1)^jΓ^{j+1}𝖬^jR satisfies (Δ″+𝖬)P = Σ_j(−1)^jΓ^j𝖬^jR+Σ_j(−1)^jΓ^{j+1}𝖬^{j+1}R = R. ∎

(Every power of ζ̄ in R costs a factor ζ in P, i.e. a power of HA_k at a fixed scale. This is why the correction is made at the small scale.)

**6.2. Coordinates at a saddle.** Fix p = p_k ∈ B_k. Let z be normal coordinates of g̃ at p along eigenvectors of Hess_g̃φ(p) = D²φ(p), with the eigenvalues −â₂ < 0 in the direction z₁, the largest one â₁ in the direction z₂, and â_j > 0 for j ≥ 3. By (4.2) they differ from those in (S4) by O(A_k/N), so â₁−â₂ ≥ ½c₀A_k, â_j ≥ ½c₀A_k. Put

(6.1) 𝖺 = ½(â₁+â₂), κ = H𝖺, Z = Z_k = κ^{1/2}z, M₀ = N^{2δ}, Φ_k^c = Φ(p)+M₀+½(Z₂²−Z₁²).

Then 0.45A_k ≤ 𝖺 ≤ 1.1A_k, and by (S4) and (3.2) cN^{0.9θ} ≤ κ ≤ CN^{1.2θ}. The set 𝒰_k of 4.4 is defined with c₉ = 1/12.

**Lemma 6.2.** With c₅ = c₀/10 and for large N: c₅|Z|²−M₀−1 ≤ Φ−Φ_k^c ≤ 3|Z|²−M₀+1 for |Z| ≤ N^{2δ}. Hence, with 𝔯₁ = N^{δ}/3 and 𝔯₂ = 2c₅^{−1/2}N^{δ}:

(6.2) Φ−Φ_k^c ≤ −½M₀ if |Z| ≤ 𝔯₁; Φ−Φ_k^c ≥ 2M₀ if 𝔯₂ ≤ |Z| ≤ N^{2δ}; 𝒰_k ⊂ {|Z| ≤ 𝔯₁} and {|Z_k| ≤ 2𝔯₂} ⊂ {|y−p_k| ≤ N^{−θ/4}} ⊂ B(p_k,τ/2).

*Proof.* For |Z| ≤ N^{2δ}, |z| ≤ CN^{2δ−0.45θ} ≤ CN^{−0.35θ}, much less than τ ≤ ρ_k. By Taylor's formula and (S4), H(φ−φ(p)) = ½H(−â₂z₁²+â₁z₂²+Σ_{j≥3}â_jz_j²)+O(HA_k|z|³/ρ_k), and the last term is O(|Z|³κ^{−1/2}τ^{−1}) = O(N^{6δ−0.4θ}) = o(1). As ½(Z₂²−Z₁²) = ½H𝖺(z₂²−z₁²) and 𝖺−â₂ = â₁−𝖺 = ½(â₁−â₂),
Φ−Φ_k^c = ½H[½(â₁−â₂)(z₁²+z₂²)+Σ_{j≥3}â_jz_j²]−M₀+o(1).
The bracket lies between ¼c₀A_k|z|² and 1.1A_k|z|², and |Z|² = H𝖺|z|². This gives the first claim (⅛·c₀/1.1 ≥ c₀/10, 0.55/0.45 ≤ 3) and the first two in (6.2). On 𝒰_k, |Z|² ≤ 1.2HA_k|y−p_k|² ≤ N^{2δ}/10. ∎

**Lemma 6.3.** Let M ≥ 2. There are polynomials P₁,…,P_M in Z (they depend on N, k), with degrees and coefficients bounded by constants, such that F = f·(1+Σ_{m=1}^{M}κ^{−m/2}P_m), f = e^{ζ²/2}, ζ = Z₂+iZ₁, satisfies for |Z| ≤ N^{2δ}, |α| ≤ J+2, with a constant E(M,J)

(6.3) |∂_Z^α(Δ_g̃+λ₀)F| ≤ Cκ^{−(M−1)/2}(1+|Z|)^{E(M,J)}|f|, |∂_Z^α(F−f)| ≤ Cκ^{−1/2}(1+|Z|)^{E(M,J)}|f|.

*Proof.* In the coordinates z, Δ_g̃ = a^{ij}(z)∂_i∂_j+b^i(z)∂_i with a^{ij}(0) = δ_ij and derivatives bounded by constants, by (4.2). So κ^{−1}(Δ_g̃+λ₀) = a^{ij}(κ^{−1/2}Z)∂_{Z_i}∂_{Z_j}+κ^{−1/2}b^i(κ^{−1/2}Z)∂_{Z_i}+κ^{−1}λ₀, and Taylor expansion of a^{ij} to order M and of b^i to order M−1 gives

κ^{−1}(Δ_g̃+λ₀) = Δ_Z+Σ_{m=1}^{M}κ^{−m/2}L_m+κ^{−(M+1)/2}𝓡,

where L_m is an operator of order ≤ 2 whose coefficients are polynomials of degree ≤ m with bounded coefficients, and the coefficients of 𝓡 and their derivatives up to order J+2 are ≤ C(1+|Z|)^{M+1}. Put P₀ = 1 and let P_m be given by Lemma 6.1 such that Δ_Z(P_mf) = −Σ_{j=1}^{m}L_j(P_{m−j}f), 1 ≤ m ≤ M; the right side is a polynomial with bounded coefficients times f. Since Δ_Zf = 0, all terms of κ^{−1}(Δ_g̃+λ₀)F of order κ^{−m/2}, m ≤ M, cancel; the others are O(κ^{−(M+1)/2}(1+|Z|)^E|f|), with all derivatives, because ∂^αf is a polynomial times f. ∎

**Lemma 6.4 (saddle function).** Let J, D ≥ 1. There are M and δ ∈ (0,θ/20], depending only on n, θ, J, D, such that for large N the function 𝖲_k = e^{Φ(p_k)+M₀}Re F satisfies on {|Z_k| ≤ 2𝔯₂}

(6.4) |∇^j𝖲_k| ≤ N^{2j+1}e^{Φ_k^c} (j ≤ J+2), |∇^j(Δ_g+Λ)𝖲_k| ≤ N^{−D}e^{Φ_k^c} (j ≤ J), |𝖲_k|+|∇_g𝖲_k|_g ≥ ½e^{Φ_k^c}.

*Proof.* Note |f| = e^{½(Z₂²−Z₁²)}, so e^{Φ(p_k)+M₀}|f| = e^{Φ_k^c}. A derivative in x costs at most Cκ^{1/2}N ≤ CN^{1.6} compared with one in Z, and Δ_g+Λ = (N/s₀)²(Δ_g̃+λ₀). By (6.3) the residual is ≤ CN^{2+1.6J−0.45θ(M−1)+E(M,J)δ}e^{Φ_k^c}. First choose M with 0.45θ(M−1) ≥ D+2J+4, then δ ≤ θ/20 with E(M,J)δ ≤ 0.1θ; the first two bounds follow. For the third: ∂_{Z₂}f = ζf and ∂_{Z₁}f = iζf give |∇_Z Re f| = |ζ||f|, and Re f = |f|cos(Z₁Z₂). If |ζ| ≥ 1, the gradient is ≥ |f|; if |ζ| ≤ 1, then |Z₁Z₂| ≤ ½ and Re f ≥ 0.87|f|. By (6.3) F−f changes this by O(κ^{−1/2}N^{0.1θ})|f| = o(|f|), and |∇_g𝖲_k|_g ≥ |∇_Z𝖲_k| because κ^{1/2}N/s₀ is large. ∎

## 7. The positive solution in the tube

**Lemma 7.1.** Let η₀ = η₀(n) be small, g ∈ 𝒱(η₀) and N large. On 𝒯 = {x ∈ S^n: r < 4s₀/N} there is a smooth v₀ with (Δ_g+Λ)v₀ = 0, 1 ≤ v₀ ≤ 9/8, and |∇^jv₀| ≤ C_jN^j on {r ≤ 3s₀/N}.

*Proof.* On 𝒯, Δ_{g_*}r² = 4−2(n+1)r² ≥ 7/2, so Δ_gr² ≥ 3 for g ∈ 𝒱(η₀). Let 𝖡 = 1+2(16s₀²−N²r²); then 1 ≤ 𝖡 ≤ 1+32s₀² = 9/8 and (−Δ_g−Λ)𝖡 ≥ 6N²−2N²·9/8 > 0 on closure(𝒯). Let μ₁, e₁ > 0 be the first Dirichlet eigenvalue and eigenfunction of −Δ_g−Λ on 𝒯. By Green's formula, with ν the outer normal and ∂_νe₁ ≤ 0,
0 < ∫e₁(−Δ_g−Λ)𝖡 = μ₁∫e₁𝖡+∫_{∂𝒯}𝖡∂_νe₁ ≤ μ₁∫e₁𝖡, so μ₁ > 0. Hence the Dirichlet problem for −Δ_g−Λ on 𝒯 is uniquely solvable, and if (−Δ_g−Λ)u ≥ 0 in 𝒯 and u ≥ 0 on ∂𝒯, then u ≥ 0 (test with the negative part of u). Let v₀ be the solution with v₀ = 1 on ∂𝒯. Apply this to v₀−1, where (−Δ_g−Λ)(v₀−1) = Λ, and to 𝖡−v₀. The derivative bounds are interior elliptic estimates on balls of radius s₀/N, after scaling to unit size. ∎

All islands I_i, i ≥ 0, lie in {r ≤ 2s₀/N}, by (4.1) and the definition of I₀.

## 8. The approximate solution U and the weight W

**8.1. Cut-offs.** χ_w is a smooth function of r, χ_w = 0 for r ≤ t₀′, χ_w = 1 for r ≥ t₀. For a saddle, ω_k is a smooth function of |Z_k|/𝔯₂, equal to 1 for |Z_k| ≤ 𝔯₂ and to 0 for |Z_k| ≥ 2𝔯₂.

**Lemma 8.1 (cut-offs of the islands).** There are constants c₄, c₁₃ > 0 and χ_i ∈ C^∞(S^n;[0,1]), i ≥ 0, with: χ_i = 1 on I_i; at points of supp χ_i∖I_i, Φ is defined, Φ_i ≤ Φ ≤ Φ_i+c₄Hτ³, and Φ ≥ Φ_i+½c₄Hτ³ if χ_i < 1; supp χ_i lies within distance c₁₃τ/N of I_i; |∇^jχ_i| ≤ C_jN^{2j}. The supports of the χ_i are pairwise disjoint and do not meet {r ≥ t₀′} and {|Z_k| ≤ 2𝔯₂}.

*Proof.* Put χ_i = 1 on I_i, χ_i = ω₀((Φ−Φ_i)/(c₄Hτ³)) at points outside I_i whose distance d to ∂I_i (in the coordinates y; near ∂I₀ outside 𝒵 use Nd_g/s₀) is < c₁₃τ, and χ_i = 0 elsewhere; here ω₀ is smooth, ω₀(s) = 1 for s ≤ ½, ω₀(s) = 0 for s ≥ 1. For a point y ∉ I_i with d < c₁₃τ let q ∈ ∂I_i be nearest. If c₁₃ is small, Lemmas 4.1 and 4.4 apply at q with ρ(q) ≥ cτ and y ∈ 𝔅(q,c̃ρ(q)); by Lemma 4.3 φ(y)−ℓ_i ≥ ¾A(q)|s−h(w)| ≥ ¾A(q)d ≥ cτ²d. So φ−ℓ_i ≥ c₄τ³ if d ≥ ½c₁₃τ, for small c₄. Hence χ_i is smooth and supp χ_i ⊂ I_i∪{d ≤ ½c₁₃τ}. (Near ∂I₀ outside 𝒵 the same follows from Φ = NF_t(r).) By (4.3), |∂_y^j(φ/(c₄τ³))| ≤ Cτ^{−4−j}, so |∂_y^jχ_i| ≤ Cτ^{−5j} ≤ CN^{j} and |∇^jχ_i| ≤ CN^{2j}.
If supp χ_i∩supp χ_j ∋ y, i ≠ j, say y ∉ I_i; then there are q ∈ ∂I_i and q′ ∈ I_j with |y−q|, |y−q′| ≤ ½c₁₃τ, so q′ ∈ 𝔅(q,c̃ρ(q)), against Lemma 4.4. The balls B(p_k,ρ_k) lie in Ω, so dist(p_k,I_i) ≥ τ, and {|Z_k| ≤ 2𝔯₂} ⊂ B(p_k,τ/2) by (6.2). ∎

**8.2. Definition of U.** Let 𝒩 be a maximal subset of 𝒰 with mutual distances ≥ N^{−9}; it has at most CN^{9n} points, and every point of 𝒰 is within N^{−9} of 𝒩. Let γ_{z,a} (z ∈ 𝒩, 1 ≤ a ≤ n) be independent complex random variables with independent standard normal real and imaginary parts. With the packets of Lemma 5.4 put

(8.1) U = χ_w w_N − Σ_{i≥0}e^{Φ_i}v₀χ_i + Σ_kω_k𝖲_k + 𝖦, 𝖦 = Σ_{z∈𝒩}Σ_{a=1}^{n}Re(γ_{z,a}Z_{z,a}).

**8.3. The weight.** Let W > 0 be the following function on S^n: W = r^N for r ≥ t; for r ≤ t: W = e^{Φ_i} on I_i, W = max(e^{Φ},e^{Φ_k^c}) on {|Z_k| ≤ 2𝔯₂}, and W = e^{Φ} at all other points.

**Lemma 8.2.** (a) |log W(x)−log W(x′)| ≤ N⁴d_g(x,x′). (b) e^{Φ} ≤ W on the support of every packet; e^{Φ_i} ≤ W on supp χ_i; e^{Φ_k^c} ≤ W on supp ω_k; r^N ≤ W on supp χ_w.

*Proof.* (b) For a packet: Lemma 4.5(b) at points of I_i; NF_t(r) ≤ N log r for t ≤ r ≤ 2t; trivial elsewhere. For χ_i: Lemma 8.1. For χ_w: NF_t(r) ≥ N log r for t₀′ ≤ r ≤ t.
(a) log W is continuous: Φ = Φ_i on ∂I_i, Φ > Φ_k^c for |Z_k| near 2𝔯₂ by (6.2), and NF_t(t) = N log t. S^n is covered by finitely many closed sets, on each of which log W equals one of the functions N log r, Φ_i, Φ, max(Φ,Φ_k^c); these functions are locally Lipschitz near the respective set with constant ≤ CN³ (Lemma 4.5(a) outside ⋃𝒰_k; inside 𝒰_k, |∇_gΦ| ≤ CNHA_k|y−p_k| ≤ N³; |∇_gΦ_k^c| ≤ CNκ^{1/2}|Z_k| ≤ N³). So along a geodesic log W is continuous with upper derivative numbers ≤ CN³ in absolute value, which gives (a). ∎

**Proposition 8.3.** Let J ≥ 2, D ≥ 1. Fix M, δ by Lemma 6.4 with D+1 in place of D, and then the packets by Lemma 5.4 with D+9n+3 in place of D. Let 𝒢 be the event that |γ_{z,a}| ≤ N for all z, a. Then P(𝒢) → 1 and on 𝒢, for large N, with E₁ = 9n+4:

(8.2) |∇^j𝖦(x)| ≤ N^{4j+E₁−1}e^{Φ(x)} (j ≤ J+2) if x lies in the support of some packet, and 𝖦 = 0 near x otherwise;
(8.3) |∇^jU| ≤ N^{4j+E₁}W (j ≤ J+2), |∇^j(Δ_g+Λ)U| ≤ N^{−D}W (j ≤ J); U = w_N on {r ≥ t₂}.

*Proof.* P(|γ_{z,a}| > N) = e^{−N²/2} and there are at most CN^{9n} variables. (8.2) follows from (5.5). *Bounds for U:* |∇^jw_N| ≤ C_jN^jr^N for r ≥ t₀′; |∇^j(v₀χ_i)| ≤ CN^{2j}; |∇^j(ω_k𝖲_k)| ≤ CN^{2j+1}e^{Φ_k^c}, as |∇^jω_k| ≤ C(Nκ^{1/2})^j ≤ CN^{2j}. The supports of χ_w, of the χ_i and of the ω_k are disjoint. With Lemma 8.2(b) and (8.2) this gives the first bound.
*Residual.* (i) Packets: at most CN^{9n+1}·N^{−D−9n−3}W. (ii) For r ≥ t₀′ > R the metric is g_*, so (Δ_g+Λ)(χ_ww_N) = 2⟨∇χ_w,∇w_N⟩+w_NΔχ_w lives in t₀′ ≤ r ≤ t₀, where r^N ≤ e^{−cN}e^{NF_t(r)} = e^{−cN}W by 3.4. (iii) (Δ_g+Λ)(v₀χ_i) = 2⟨∇v₀,∇χ_i⟩+v₀Δ_gχ_i lives where χ_i < 1 outside I_i, so there e^{Φ_i} ≤ e^{−½c₄Hτ³}W with Hτ³ ≥ cN^{0.85θ}. (iv) Where |Z_k| ≤ 𝔯₂, ω_k𝖲_k = 𝖲_k and (6.4) applies; for 𝔯₂ ≤ |Z_k| ≤ 2𝔯₂, e^{Φ_k^c} ≤ e^{−2N^{2δ}}W by (6.2). In (ii)–(iv) derivatives of order ≤ J+2 cost only powers of N. Finally, U = w_N for r ≥ t₂ by Lemma 4.5(c). ∎

## 9. No common zeros of U and ∇U

**Proposition 9.1.** There is an exponent B depending only on n (not on J, D, M, δ, the profile, or g) such that, for every choice of J, D, the probability of the event

(9.1) 𝒢 holds and |U|+|∇U|_g ≥ N^{−B}W everywhere on S^n

tends to 1 as N → ∞. One can take B = nE₃+(n+1)(E₂+2), E₂ = E₁+6, E₃ = E₁+10.

*Proof.* Split S^n into
𝒜₁ = {r ≥ t₁} ∪ {t ≤ r ≤ t₁, N log r ≥ NF_t(r)+E₂log N};
𝒜₂ = the points x of ⋃_{i≥0}I_i with x ∉ 𝒰 or Φ(x) ≤ Φ_i−E₂log N (i the island of x);
𝒜₃ = ⋃_k{|Z_k| ≤ 2𝔯₂, Φ ≤ Φ_k^c−E₂log N};
𝒜₄ = the rest.

*Deterministic part.* We show that on 𝒢 |U|+|∇U| ≥ ¼W on 𝒜₁∪𝒜₂∪𝒜₃.
On 𝒜₁, U = w_N+𝖦, and by (3.1) w_N²+N^{−2}|∇w_N|² = r^{2N−2} (the metric is g_* there), so |w_N|+|∇w_N| ≥ r^{N−1} ≥ W. By 3.4, e^{Φ} ≤ N^{−E₂}W at points of 𝒜₁ in the support of a packet (for t₁ ≤ r ≤ t₂, F_t−log r ≤ −c). By (8.2), |𝖦|+|∇𝖦| ≤ 2N^{4+E₁−1−E₂}W ≤ N^{−2}W.
On 𝒜₂, U = −e^{Φ_i}v₀+𝖦 near x. If x lies in the support of a packet, then Φ(x) ≤ Φ_i−E₂log N: otherwise Lemma 4.5(b) gives d_g(x,∂I_i) ≤ C(log N)τ^{−2}H^{−1}N^{−1} < c₈τ²/N, so x ∈ 𝒰 (x is in no 𝒰_k ⊂ Ω), and x ∉ 𝒜₂. So |𝖦| ≤ N^{−2}W and |U| ≥ ½W.
On 𝒜₃, |Z_k| < 𝔯₂ by (6.2), so U = 𝖲_k+𝖦 near x, W = e^{Φ_k^c}, and |U|+|∇U| ≥ ½W−N^{−2}W by (6.4) and (8.2).

*Gaussian part.* Let x ∈ 𝒜₄. We claim x ∈ 𝒰 and e^{Φ(x)} ≥ N^{−E₂}W(x). Indeed r(x) < t₁. If x ∈ I_i, both statements hold because x ∉ 𝒜₂. If |Z_k(x)| ≤ 2𝔯₂, then Φ > Φ_k^c−E₂log N, so by (6.2) |Z_k| > 𝔯₁ and x ∉ 𝒰_k; the points of the sets {|Z_k| ≤ 2𝔯₂} lie in Ω, so x ∈ 𝒰, and W ≤ N^{E₂}e^{Φ}. If r ≥ t, use x ∉ 𝒜₁. At all other points x ∉ ⋃I_i, x ∉ ⋃𝒰_k and W = e^{Φ}.
So there is z ∈ 𝒩 with d_g(x,z) ≤ N^{−9}. For a real linear functional 𝓁 the variance of 𝓁(Re(γZ)) is |𝓁(Z)|². Hence by (5.6), for λ ∈ ℝ and ζ ∈ T_xS^n,
Var(λU(x)+dU(x)ζ) ≥ Σ_a|λZ_{z,a}(x)+dZ_{z,a}(x)ζ|² ≥ N^{−3}e^{2Φ(x)}(λ²+|ζ|²) ≥ N^{−3−2E₂}W(x)²(λ²+|ζ|²).
So the Gaussian vector 𝖩(x) = W(x)^{−1}(U(x),∇U(x)) ∈ ℝ^{n+1} (∇U in an orthonormal frame) has a density ≤ N^{(n+1)(E₂+3/2)}, whatever its mean, i.e. whatever the deterministic part of U is, and
P(|𝖩(x)| ≤ 2N^{−B}) ≤ CN^{(n+1)(E₂+3/2−B)}.
On 𝒢, by (8.3) for j ≤ 2 and Lemma 8.2(a), |𝖩(x)−𝖩(x′)| ≤ CN^{8+E₁}d_g(x,x′) for d_g(x,x′) ≤ N^{−4} (in finitely many local frames). Let 𝒴 be a maximal subset of 𝒜₄ with mutual distances ≥ N^{−B−E₃}; it has at most CN^{n(B+E₃)} points. The probability that |𝖩| ≤ 2N^{−B} at some point of 𝒴 is at most CN^{n(B+E₃)+(n+1)(E₂+3/2−B)} = CN^{−(n+1)/2} → 0. Outside this event and on 𝒢, |𝖩| ≥ 2N^{−B}−CN^{8+E₁−B−E₃} ≥ N^{−B} on 𝒜₄. ∎

## 10. Signs on the islands

**Proposition 10.1.** On the event 𝒢 and for large N: U < 0 at every point x of every island I_i, i ≥ 0, with d_g(x,∂I_i) > d_N := C(log N)τ^{−2}H^{−1}N^{−1}. The set 𝓛 of the remaining points of ⋃_{i≥0}I_i with |y′|, |y″| ≤ 1/2 has Lebesgue measure at most C(log N)τ^{−3}H^{−1} ≤ N^{−θ/2} in the coordinates y.

*Proof.* Let C be the constant of Lemma 4.5(b) for E = E₂. If d_g(x,∂I_i) > d_N, then every packet whose support contains x has Φ(x) < Φ_i−E₂log N, so U(x) ≤ −e^{Φ_i}(1−N^{−2}) < 0 by (8.2).
For the measure we work in the coordinates y; put d = 2(N/s₀)d_N ≤ C(log N)τ^{−2}H^{−1}, which is much smaller than τ. For q ∈ ∂I_i, |q′|,|q″| ≤ 3/4, i ≥ 0, let ρ(q) ∈ [cτ,1/8] be as in Lemma 4.1 and c̃ a constant for which Lemma 4.4 applies with ρ = ρ(q). By Vitali's lemma there are finitely many such points q_m, with ρ_m = ρ(q_m), such that the balls B(q_m,c̃ρ_m/20) are disjoint and the balls B(q_m,c̃ρ_m/4) cover all the balls B(q,c̃ρ(q)/20). Let y ∈ 𝓛, y ∈ I_i, and q ∈ ∂I_i with |y−q| ≤ d. Then y ∈ B(q,c̃ρ(q)/20) ⊂ B(q_m,c̃ρ_m/4) for some m, and y, q ∈ 𝔅(q_m,c̃ρ_m). By Lemma 4.4, i is the island of q_m, and by Lemma 4.3 |φ(y)−ℓ_i| ≤ (5/4)A(q_m)d, so |s−h(w)| ≤ 2d for the coordinates (w,s) of y at q_m. Therefore |𝓛| ≤ Σ_mCρ_m^{n−1}d ≤ C(d/τ)Σ_mρ_m^n ≤ Cd/τ, because the balls B(q_m,c̃ρ_m/20) are disjoint and lie in a bounded set. Finally τ^{−3}H^{−1} ≤ CN^{0.15θ−θ}. ∎

## 11. Exact correction of the metric in dimension n

The method is that of [A1, Section 4] (n = 3); here it is carried out for every n ≥ 3, with full proofs. Put p* = (n+2)/(n−2), q* = n/(n−2).

**Proposition 11.1.** Let g be a smooth metric on S^n, 0 < t₂ < t₃ < 1, g = g_* on {r ≥ t₂}; let k ≥ 1, P ≥ 1 and exponents B, E₁ be given. There are J = J(n,k) and D = D(n,k,P,B,E₁) such that the following holds for all large N. Let U be real and smooth, W > 0 any function on S^n, and

(11.1) |U|+|∇U| ≥ N^{−B}W; |∇^jU| ≤ N^{4j+E₁}W (j ≤ J+2); |∇^j(Δ_g+Λ)U| ≤ N^{−D}W (j ≤ J); U = w_N on {r ≥ t₂}.

Then there are a smooth metric ĝ and a smooth function ṽ > 0 with (Δ_ĝ+Λ)(U/ṽ) = 0, ‖ĝ−g‖_{C^k} ≤ N^{−P}, ‖ṽ−1‖_{C¹} ≤ N^{−P}, and ĝ = g_*, ṽ = 1 on {r ≥ t₃}.

*Step 1: conductivity and density.* Let R = (Δ_g+Λ)U, 𝒟 = N²U²+|∇U|² ≥ ½N^{−2B}W² > 0, f = R/𝒟, and

(11.2) β_c = 1−fU, σ = 1−Λ^{−1}(N²fU−div(f∇U)).

Then div(β_c∇U)+ΛσU = Δ_gU−U div(f∇U)−f|∇U|²+ΛU−N²fU²+U div(f∇U) = R−f𝒟 = 0. A derivative of order j of 1/𝒟 is a sum of terms 𝒟^{−1−m}∇^{j₁}𝒟⋯∇^{j_m}𝒟 with j_i ≥ 1, Σj_i = j, m ≤ j, and |∇^j𝒟| ≤ CN^{4j+10+2E₁}W². So |∇^j(1/𝒟)| ≤ CN^{(j+1)(2B+14+2E₁)}W^{−2}: all powers of W cancel, W itself is never differentiated. Hence there is E₄ = E₄(B,E₁) with

(11.3) ‖β_c−1‖_{C^{J−1}}+‖σ−1‖_{C^{J−1}} ≤ N^{−D+E₄(J+2)}, and β_c = σ = 1 on {r ≥ t₂}, where R = 0.

The coefficients vary on scales that are fixed powers of 1/N (≥ N^{−3} by Lemma 4.5(a)); this costs only the exponent E₄(J+2), which is paid by D.

**Lemma 11.2 (conjugating factor).** Let l > n/2 be an even integer, Q ≥ 3. For large N the following holds: if ‖β_c−1‖_{C^l}+‖σ−1‖_{C^l} ≤ N^{−Q−3}, there is v ∈ C^∞(S^n), v > 0, with ‖v−1‖_{H^l} ≤ N^{−Q} and

(11.4) −div(β_c∇v)+Λβ_c^{q*}v^{p*}−Λσv = 0.

*Proof.* Put v = 1+h and 𝖫 = −Δ_g+(p*−1)Λ, p*−1 = 4/(n−2) > 0. With 𝔤(h) = (1+h)^{p*}−1−p*h, (11.4) reads

𝖫h = 𝒩(h) := div((β_c−1)∇h)−Λ{(β_c^{q*}−σ)+[p*(β_c^{q*}−1)−(σ−1)]h+β_c^{q*}𝔤(h)}.

In the norms ‖u‖_{H^l} = ‖(1−Δ_g)^{l/2}u‖_{L²} the operator 𝖫^{−1}: H^{l−2} → H^l has norm sup_{μ≥0}(1+μ)/(μ+(p*−1)Λ) ≤ 1 for large N: there is no resonance, because the linearization has the good sign. H^l is an algebra, and 𝔤 is given by a power series that starts with h² and converges for small ‖h‖_{H^l}. So on the ball ‖h‖_{H^l} ≤ N^{−Q} the map 𝖫^{−1}𝒩 has Lipschitz constant ≤ CN²(N^{−Q−3}+N^{−Q}) ≤ C/N, and ‖𝖫^{−1}𝒩(0)‖_{H^l} ≤ CΛN^{−Q−3} ≤ CN^{−Q−1}. It maps the ball into itself and has a fixed point h. By Sobolev's embedding |h| < ½. Elliptic regularity gives h ∈ C^∞. ∎

**Lemma 11.3 (metric with given conductivity).** Let 𝖠 be a smooth positive g-selfadjoint endomorphism field and d > 0 a smooth function with det 𝖠 = d^{n−2}. Then ĝ(X,Y) = g(d𝖠^{−1}X,Y) is a metric with dV_ĝ = d·dV_g and Δ_ĝf = d^{−1}div_g(𝖠∇_gf).

*Proof.* det(d𝖠^{−1}) = dⁿ/d^{n−2} = d², so the volume density is d, and the inverse of d𝖠^{−1} is d^{−1}𝖠. So ∫ĝ(∇_ĝf,∇_ĝh)dV_ĝ = ∫g(𝖠∇_gf,∇_gh)dV_g; integrate by parts. ∎

*Step 2: proof of Proposition 11.1.* Let l be an even integer > n/2+k+2, Q = P+k+3, J = l+1, D ≥ Q+4+E₄(J+2). By (11.3) and Lemma 11.2 we get v with (11.4) and ‖v−1‖_{C^{k+2}} ≤ CN^{−Q}. Let t₂ < a < a′ < t₃, χ a smooth function of r, χ = 1 for r ≤ a, χ = 0 for r ≥ a′, and

ṽ = 1+χ(v−1), u = U/ṽ, q = β_cṽ², d = σṽ²+Λ^{−1}ṽ div(β_c∇ṽ).

Since q∇u = β_c(ṽ∇U−U∇ṽ), div(q∇u) = ṽ div(β_c∇U)−U div(β_c∇ṽ) = −Λσṽ U−U div(β_c∇ṽ), that is

(11.5) div(q∇u)+Λdu = 0; moreover ‖q−1‖_{C^k}+‖d−1‖_{C^k} ≤ CN^{−Q}.

For r < a, (11.4) gives d = ṽ·β_c^{q*}ṽ^{p*} = (β_cṽ²)^{q*} = q^{n/(n−2)}, because p*+1 = 2q*. For r > a′, q = d = 1. In 𝒜′ = {t₂ < r < t₃} the metric g is round and U = w_N. With ξ = re^{iϑ}, ∇w_N = Nr^Nα_N, α_N = cos(Nϑ)r^{−1}∇r−sin(Nϑ)∇ϑ, |α_N|² = r^{−2}−cos²(Nϑ) ≥ t₃^{−2}−1 > 0. So ∇u = Nr^Nβ_N with β_N = ṽ^{−1}α_N−N^{−1}cos(Nϑ)ṽ^{−2}∇ṽ, |β_N| ≥ c and |∇^jβ_N| ≤ C_jN^j for j ≤ k. Hence the orthogonal projection P_⊥ = Id−|β_N|^{−2}β_N⊗β_N^♭ onto (∇u)^⊥ is smooth in 𝒜′ and |∇^jP_⊥| ≤ C_jN^j. Put

(11.6) 𝖠 = q(Id+(m−1)P_⊥) in 𝒜′, 𝖠 = q·Id elsewhere, m = (d^{n−2}q^{−n})^{1/(n−1)}.

m = 1 for r < a and for r > a′, so 𝖠 is smooth. Since P_⊥ has rank n−1, det 𝖠 = qⁿm^{n−1} = d^{n−2} everywhere, and 𝖠∇u = q∇u. Let ĝ = g(d𝖠^{−1}·,·). By Lemma 11.3 and (11.5), Δ_ĝu = d^{−1}div(q∇u) = −Λu. Finally ‖𝖠−Id‖_{C^k} ≤ CN^{k−Q}, so ‖ĝ−g‖_{C^k} ≤ CN^{−P−3} ≤ N^{−P}; and for r ≥ a′ we have ṽ = 1, 𝖠 = Id, d = 1. ∎

## 12. Simplicity of the eigenvalue

The argument is that of [A1, Lemma 5.1, Proposition 5.2], written for all n ≥ 3.

**Lemma 12.1.** Let 𝖵 be a finite-dimensional real vector space and 𝖫 a linear space of symmetric bilinear forms on 𝖵 such that for every v ≠ 0 there is B ∈ 𝖫 with B(v,v) ≠ 0. Then 𝖫 contains a nondegenerate form.

*Proof.* Let A ∈ 𝖫 have maximal rank ρ and suppose 0 ≠ v ∈ ker A. A is nondegenerate on some ρ-dimensional subspace 𝖶, v ∉ 𝖶. Take B ∈ 𝖫 with B(v,v) ≠ 0. In a basis of 𝖶⊕ℝv, det(A+εB) = εB(v,v)det(A|_𝖶)+O(ε²) ≠ 0 for small ε ≠ 0, so A+εB has rank ≥ ρ+1, a contradiction. ∎

**Proposition 12.2.** Let n ≥ 3, N ≥ 2, 0 < t₃ < t₄ < 1, h a smooth metric on S^n and u ≠ 0 real and smooth with −Δ_hu = Λu, h = g_* and u = w_N on 𝒜 = {t₃ < r < t₄}. Every C^∞ neighbourhood of h contains a smooth metric h′ such that h′−h has compact support in 𝒜, −Δ_{h′}u = Λu, and Λ is a simple eigenvalue of −Δ_{h′}.

*Proof.* Let 𝖤₀ be the space of all v with −Δ_hv = Λv, ∫vu dV_h = 0; it is finite-dimensional. Assume 𝖤₀ ≠ 0. On 𝒜 ∇u ≠ 0 by (3.1); let P be the orthogonal projection onto (∇u)^⊥, a field of rank n−1.

(i) *If 0 ≠ v ∈ 𝖤₀, then P∇v ≢ 0 on 𝒜.* Suppose P∇v = 0 on 𝒜. Near a point of 𝒜 with sin Nϑ ≠ 0 the differentials du and dr are independent; take coordinates (u,r,z₃,…,z_n) on a small box. As dv is a multiple of du, v = 𝖥(u) there. By (3.1), Δ_hv = 𝖥″(u)N²(r^{2N−2}−u²)−Λu𝖥′(u) = −Λ𝖥(u). Differentiation in r at fixed u gives 𝖥″(u)·2N²(N−1)r^{2N−3} = 0, so 𝖥″ = 0, and then u𝖥′ = 𝖥, so v = cu on the box. By unique continuation (Aronszajn, J. Math. Pures Appl. 36 (1957), 235–249: a solution of a second order elliptic equation with smooth coefficients that vanishes on an open set of a connected manifold is 0) v = cu on S^n. Since v ⊥ u, v = 0.

(ii) *Trace-free variations.* Let 𝖪 be the space of smooth h-symmetric endomorphism fields K with compact support in 𝒜, K∇u = 0, tr K = 0, and M(K)(v,z) = ∫h(K∇v,∇z)dV_h on 𝖤₀. For 0 ≠ v ∈ 𝖤₀ let p = P∇v on 𝒜, χ ≥ 0 a cut-off with compact support in 𝒜 and ∫χ|p|⁴ > 0, and K = χ(p⊗p^♭−|p|²P/(n−1)). Then K ∈ 𝖪 and M(K)(v,v) = ((n−2)/(n−1))∫χ|p|⁴ > 0; here n ≥ 3 is used. By Lemma 12.1 there is K ∈ 𝖪 with M(K) nondegenerate on 𝖤₀.

(iii) *The perturbation.* Let h_ε(X,Y) = h(e^{−εK}X,Y). By Lemma 11.3 with 𝖠 = e^{εK}, det 𝖠 = 1, d = 1: dV_{h_ε} = dV_h and Δ_{h_ε}f = div_h(e^{εK}∇f). As e^{εK}∇u = ∇u, −Δ_{h_ε}u = Λu. We claim that Λ is simple for all small ε ≠ 0. Otherwise there are ε_j → 0, ε_j ≠ 0, and z_j with −Δ_{h_{ε_j}}z_j = Λz_j, ∫z_ju dV_h = 0, ∫z_j²dV_h = 1. The z_j are bounded in H¹, so for a subsequence z_j → z weakly in H¹ and strongly in L²; z ∈ 𝖤₀ and ‖z‖ = 1. For v ∈ 𝖤₀, testing the equations of z_j and v with each other gives ∫h(ε_j^{−1}(e^{ε_jK}−Id)∇z_j,∇v)dV_h = 0, and in the limit M(K)(z,v) = 0 for all v ∈ 𝖤₀. This contradicts the nondegeneracy. Take h′ = h_ε with ε ≠ 0 small. ∎

## 13. Zeros near the first island and the ball D

Let N be large, U a realization for which (9.1) holds, and ĝ, ṽ, u = U/ṽ as in Proposition 11.1 with k ≥ 1, P ≥ 1. Put ϱ_N = s₀/(8N) = 1/(128N).

**Lemma 13.1.** The set {u=0} has measure 0. There is x₀ with u(x₀) = 0, ∇u(x₀) ≠ 0 and |y(x₀)−y₀| ≤ N^{−θ/2}, y₀ = (r₀,0,…,0), and

(13.1) Vol_ĝ({u>0}∩B_ĝ(x₀,ϱ_N)) ≤ (1+o(1))·8ⁿω_n^{−1}(V+N^{−θ/2})·Vol_ĝ(B_ĝ(x₀,ϱ_N)), ω_n = |B(0,1)|.

*Proof.* From u = U/ṽ and ‖ṽ−1‖_{C¹} ≤ N^{−1}: |u|+|∇u| ≥ ¼(|U|+|∇U|) ≥ ¼N^{−B}W > 0. So {u=0} is a smooth hypersurface.
*Existence of a zero.* We have y₀ ∈ ∂I₀, φ = |y′|^{ε₁} near y₀, A(y₀) = ε₁r₀^{ε₁−1} ≥ ε₁, ν = (1,0,…,0). Let 𝖱 = E₅(log N)/H with a large constant E₅; 𝖱 ≤ N^{−0.9θ}, much smaller than ρ(y₀) ≥ cτ. Suppose that u has no zero in the ball B(y₀,𝖱) (coordinates y). In these coordinates ĝ̃ = (N/s₀)²ĝ is C¹-close to the Euclidean metric and (Δ_ĝ̃+λ₀)u = 0. After scaling the ball to unit size, Harnack's inequality for ±u > 0 and the interior gradient estimate give at y₁ = y₀+(𝖱/4)ν
|u(y₁)|+|∇u(y₁)| ≤ C(1+N/(s₀𝖱))|u(y₀)| ≤ N³·2|U(y₀)| ≤ 2N^{3+E₁}e^{Φ_0}, where Φ_0 = Φ_*+Hr₀^{ε₁} is the value on ∂I₀ (W(y₀) = e^{Φ_0}).
By Lemmas 4.3, 4.4 at q = y₀, y₁ lies in no island and φ(y₁)−ℓ₀ ≥ ¾A(y₀)𝖱/4; it is in no {|Z_k| ≤ 2𝔯₂}, whose distance to I₀ is ≥ τ/2. So W(y₁) = e^{Φ(y₁)} ≥ e^{Φ_0}N^{(3/16)ε₁E₅} and |u(y₁)|+|∇u(y₁)| ≥ ¼N^{−B+(3/16)ε₁E₅}e^{Φ_0}. For E₅ = 6(B+E₁+4)/ε₁ this is a contradiction. So there is a zero x₀ in B(y₀,𝖱), and ∇u(x₀) ≠ 0.
*Volume.* In the coordinates y, B_ĝ(x₀,ϱ_N) differs from B(y₀,1/8) only in a shell of thickness O(N^{−θ/2}), so it lies in {|y′| < 1/2, |y″| < 1/2}, as r₀ ≤ 1/8. Every point of this set lies in Ω or in some I_i, i ≥ 0. The sign of u is that of U. By Proposition 10.1, {u>0} is there contained in Ω∪𝓛, of Lebesgue measure ≤ V+N^{−θ/2}. The volume density of ĝ̃ is 1+O(1/N). ∎

## 14. Persistence, one metric, proof of Theorem R

For a smooth metric h on S^n, N ≥ 1 and ε > 0 let **𝖯(h;N,ε)** be the statement: there are λ ∈ (Λ_N−1,Λ_N+1), a real f ≠ 0 with −Δ_hf = λf, and a point x with f(x) = 0 and Vol_h({f>0}∩B_h(x,ϱ_N)) < ε·Vol_h(B_h(x,ϱ_N)), ϱ_N = 1/(128N).

**Lemma 14.1 (persistence).** Let g′ be a smooth metric, u a real eigenfunction of −Δ_{g′} with simple eigenvalue Λ_N, {u=0} of measure 0, u(x₀) = 0, ∇u(x₀) ≠ 0 and Vol_{g′}({u>0}∩B_{g′}(x₀,ϱ_N)) < ε·Vol_{g′}(B_{g′}(x₀,ϱ_N)). Then 𝖯(h;N,ε) holds for all h in a C^∞ neighbourhood of g′.

*Proof.* Otherwise there are h_m → g′ in C^∞ for which 𝖯(h_m;N,ε) fails. By the min–max principle the ordered eigenvalues converge, so for large m there is exactly one eigenvalue λ_m of −Δ_{h_m} near Λ_N, it is simple, and λ_m → Λ_N. Let f_m be a real eigenfunction with ∫f_m²dV_{h_m} = 1. The elliptic estimates for Δ_{g′} hold for Δ_{h_m} with uniform constants (absorb Δ_{h_m}−Δ_{g′}), so (f_m) is bounded in every Sobolev space; a subsequence converges in C^∞ to a normalized eigenfunction of −Δ_{g′} for Λ_N, that is, after a choice of signs, to cu with c > 0. We may assume c = 1. Since ∇u(x₀) ≠ 0, u takes both signs in every neighbourhood of x₀; so f_m has zeros x_m → x₀. The indicator functions of B_{h_m}(x_m,ϱ_N) converge a.e. to that of B_{g′}(x₀,ϱ_N) (small geodesic spheres have measure 0), and 1_{f_m>0} → 1_{u>0} where u ≠ 0, that is a.e. So Vol_{h_m}({f_m>0}∩B_{h_m}(x_m,ϱ_N))/Vol_{h_m}(B_{h_m}(x_m,ϱ_N)) tends to the ratio for u, which is < ε. Hence 𝖯(h_m;N,ε) holds for large m, a contradiction. ∎

**Proposition 14.2 (one stage).** Let g ∈ 𝒱(η₀) with g = g_* on {r ≥ R}, R_*/2 ≤ R < R⁺ ≤ R_*, let 𝒪 be a C^∞ neighbourhood of g and N̄ ≥ 1.
(1) If there is a stratified profile with volume V, there are N ≥ N̄ and a smooth metric g′ ∈ 𝒪∩𝒱(η₀), g′ = g_* on {r ≥ R⁺}, such that 𝖯(h;N,C_nV) holds for all h in a C^∞ neighbourhood of g′; C_n = 2·8ⁿ/ω_n.
(2) Under the hypothesis of Theorem R(2) the same holds with Λ_N^{−c₁₄} in place of C_nV, c₁₄ = θ·min(1,c_V)/45.

*Proof.* (V > 0 always, because Ω contains the points of Q₀ near |y′| = r₀.) There are k ≥ 1 and P ≥ 1 such that ‖ĝ−g‖_{C^k} ≤ N^{−P} and N large imply ĝ ∈ 𝒪∩𝒱(η₀). Fix R < t₀′ < t₀ < t < t₁ < … < t₄ < R⁺. The order of the choices is: E₁, E₂, E₃, B (they depend on n only); J, D by Proposition 11.1 with these k, P, B, E₁; M and δ by Lemma 6.4; the orders and constants of the packets by Lemmas 4.5, 5.3, 5.4; N. In (1) take any large N with N^{−b} ≤ τ. In (2) take the profile with index i and N = ⌈τ_i^{−1/b}⌉, i large; then N^{−b} ≤ τ_i ≤ 2N^{−b}, and N → ∞ as i → ∞.
By Proposition 9.1 there is a realization U with (9.1); by (8.3) it satisfies (11.1). Proposition 11.1 gives ĝ ∈ 𝒪∩𝒱(η₀) and u = U/ṽ with −Δ_ĝu = Λ_Nu, ĝ = g_* and u = w_N on {r ≥ t₃}. Lemma 13.1 gives x₀. By Proposition 12.2 with h = ĝ there is g′, as close to ĝ as we like, with g′ = ĝ outside a compact subset of {t₃ < r < t₄}, for which u is still an eigenfunction and Λ_N is simple. Near x₀ nothing has changed, so (13.1) holds for g′. For large N the right side of (13.1) is, relative to the volume of the ball, < C_nV in case (1). In case (2) it is ≤ C(N^{−bc_V}+N^{−θ/2}) ≤ CN^{−θmin(1,c_V)/20} ≤ CΛ_N^{−θmin(1,c_V)/40} < Λ_N^{−c₁₄}. Apply Lemma 14.1. ∎

*Proof of Theorem R.* Let 𝒪 be a C^∞ neighbourhood of g_*. Let 𝖽 be a complete translation-invariant metric for the C^∞ topology on the space of smooth symmetric 2-tensors, for example 𝖽(S,T) = Σ_m2^{−m}min(1,‖S−T‖_{C^m}). Put R_j = R_*(1−2^{−j−1}), g₀ = g_*, and let 𝔹₀ ⊂ 𝒪∩𝒱(η₀) be a closed 𝖽-ball about g₀. We construct metrics g_j ∈ 𝒱(η₀) with g_j = g_* on {r ≥ R_j}, integers N_j > N_{j−1} and closed 𝖽-balls 𝔹_j about g_j of radius < 2^{−j} with 𝔹_j ⊂ 𝔹_{j−1}, such that 𝖯(h;N_j,ε_j) holds for all h ∈ 𝔹_j. Here ε_j = 1/j in part (1), with a profile of volume V < 1/(jC_n) at stage j; ε_j = Λ_{N_j}^{−c₁₄} in part (2); ε_j = C_nV in part (3). Stage j is Proposition 14.2 for g = g_{j−1}, R = R_{j−1}, R⁺ = R_j, 𝒪 = the interior of 𝔹_{j−1}; the ball 𝔹_j is then chosen inside the interior of 𝔹_{j−1} and inside the neighbourhood of persistence.
The g_j form a Cauchy sequence; the limit g_∞ is a smooth tensor and lies in every 𝔹_j, so g_∞ ∈ 𝒪∩𝒱(η₀) is a smooth metric and 𝖯(g_∞;N_j,ε_j) holds for every j ≥ 1. This gives eigenfunctions f_j of −Δ_{g_∞} with eigenvalues λ_j ∈ (Λ_{N_j}−1,Λ_{N_j}+1), λ_j → ∞, zeros x_j of f_j, and balls D_j = B_{g_∞}(x_j,1/(128N_j)) with Vol({f_j>0}∩D_j) < ε_jVol(D_j). Since λ_j = N_j²(1+O(1/N_j)), the radii are (1+o(1))λ_j^{−1/2}/128. In part (2), Λ_{N_j}^{−c₁₄} ≤ λ_j^{−c} for large j, because c = θmin(1,c_V)/50 < c₁₄. ∎

## 15. Consequences for the question, literature, credit

**15.1. What follows with Part I.** Theorem 1 of `constructor_A.md` gives (I read its proof once, in the version of 14:48 PT, and found no gap; this is not an audit), for every n ≥ 3, ε₁ ∈ (0,1), r₀ ∈ (0,1/8], stratified profiles of every fineness τ ≤ τ_* with constants independent of τ and V ≤ C_Vτ^{c_V}, c_V = c_V(n) > 0. With Theorem R(2) this is

**Theorem B [conditional on Part I].** *Let n ≥ 3. Every C^∞ neighbourhood of the round metric on S^n contains a smooth metric g for which there are c > 0, eigenfunctions f_j with eigenvalues λ_j → ∞, and metric balls D_j centred at zeros of f_j, of radius (1+o(1))λ_j^{−1/2}/128, with Vol({f_j>0}∩D_j) ≤ λ_j^{−c}Vol(D_j).* Here c can be any number < min(1,c_V(n))/50. In the same way Theorem R(1) and Corollary 2 of Part I give the finite version (one metric, ratios → 0), which needs much less of Part I.

So for smooth metrics in every dimension n ≥ 3 the lower bound a(log λ)^{1−n}, which holds for real-analytic metrics, is false, and no bound a·λ^{−o(1)} holds. Together with the lower bound c_gλ^{−(n−1)/2} of Mangoubi this shows that the optimal lower bound for the class of smooth metrics lies between two negative powers of λ. In dimension 2 the bound is a/(log λ·(log log λ)^{1/2}) for all smooth metrics (Nazarov, Polterovich, Sodin, Theorem 1.4). −f_j gives the same for the sets {f<0}. *Products.* If (S,h) is a closed manifold of dimension m, the functions f_j(x) on (S^n,g)×(S,h) have the same property for the balls of radius r_j about (x_j,z), because such a ball is contained in D_j×B_h(z,r_j) and contains a product of balls of radius r_j/2: the ratio is ≤ C(m,n)λ_j^{−c}.

**15.2. Consistency.** (i) The metrics are not real-analytic: they are round on {r ≥ R_*}. (ii) Charron and Mangoubi: for every smooth metric each nodal domain contains a ball of radius cλ^{−1/2}(log λ)^{−(n−2)/2}. No conflict, but a consequence: since {f_j>0} fills only a fraction λ_j^{−c} of D_j, no positive nodal domain contains such a ball inside D_j, so every positive nodal domain that meets D_j is thin inside D_j and continues outside D_j. (iii) The doubling exponent of f_j on D_j is about N^{1−ε₁}τ^{−O(1)}, below the bound C√λ of Donnelly and Fefferman. (iv) At the scale of D_j the metric is very close to a flat one, and the ratio for harmonic functions in ℝⁿ is ≥ c_n(log β)^{1−n} (Wang 2026). No conflict: f_j is as small as e^{−cN^{1−ε₁}} times its maximum on parts of D_j, so a change of the metric of size λ^{−P} is not negligible there. The exact correction (Section 11) is essential.

**15.3. What stays open.** The best exponent (also for n = 3); generic metrics; other closed manifolds (the construction needs one explicit family of eigenfunctions with a logarithmic envelope and a round collar); balls whose radius is large compared with λ^{−1/2}; the question of quasi-symmetry for a fixed ball and smooth metrics, n ≥ 3.

**15.4. Literature.** Read completely: [A1] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, 23 September 2026, DOI 10.83295/duty-da3s, Sections 1–6 (S³) and the beginning of Section 7; [A2] *Power-law violations of Yau's nodal upper bound*, 23 September 2026, DOI 10.83295/pfjx-26d3; both checks of these manuscripts by this project. Both manuscripts are unrefereed. Only the statements were looked up in: Mangoubi, arXiv:math/0703663 (Theorem 1.2); Charron–Mangoubi, arXiv:2306.00159 (Theorem 1.1); Nazarov–Polterovich–Sodin, arXiv:math/0402412 (Theorems 1.4, 1.5); Muirhead–Wigman, arXiv:2604.22567v2 (introduction); Wang, arXiv:2609.11444v2 (Theorem 1.6). Web searches on 29 December 2026 (local asymmetry, volume of the positivity set, sign distribution, smooth metrics, higher dimension, power of the eigenvalue): nothing on upper bounds for the positivity volume for smooth non-analytic metrics in dimension ≥ 3. *Verdict:* Theorem R and Theorem B are NEW AS FAR AS WE CAN TELL.

**15.5. Credit.** The method is that of [A1] and [A2]: a logarithmic envelope with a strict Hessian inequality, complex packets below it, a Gaussian sum whose value and gradient have no common zero, exact correction of the metric by a conductivity, a density and a positive factor, a round collar for the simplicity of the eigenvalue, and nested neighbourhoods. No statement of [A1] or [A2] is used without proof. New here: envelopes with islands on which one signed positive solution replaces the packets; the outer envelope r^{ε₁} at Σ, which produces the large parameter H at the wavelength scale; packets that are quantitative in the margin of (J); the saddle functions (Section 6); the correction in every dimension n ≥ 3; and the conclusion about signs.

**15.6. Tests (not used in the proofs), folder `code_B/`.** `check_identities.py`: the identities of Section 11 on a curved background for n = 3, 4, 5 (exact); 900 random phase Hessians with margin μ = 10^{−1}, 10^{−2}, 10^{−3}: |Q| ≤ 3.6, gap ≥ 0.07μ, least singular value of the jet matrix ≥ 0.61(μ/K)^{1/2}. `check_saddle.py`: Lemma 6.1, and the corrected saddle function of Lemma 6.3 for a random operator with variable coefficients (n = 3, 45 digits): the residual divided by κ decays like κ^{−(M+1)/2} for M = 0,…,4, as in the proof.

## 16. Where an auditor should attack

1. *Lemma 5.3, margin μ → 0.* Is the matrix Q_a really bounded uniformly in μ, and is Kμ³ ≥ K^{ϵ₀} enough for all error terms (Step 4) and for the jets (Step 5)?
2. *Section 6.* Lemma 6.1 (the operator 𝖬 is nilpotent on polynomials of bounded degree in ζ̄, Γ commutes with it); the order of the choices M, then δ; the two-sided comparison (6.2) and the use of (J) in the punctured ball down to |y−p_k| ≈ (HA_k)^{−1/2}N^{δ} (Lemma 4.5, Case 3).
3. *Lemma 4.4 and Lemma 4.5(b).* φ ≤ ℓ_i on the part of an island that is reached by a packet; no other island nearby. Everything about signs depends on this.
4. *Lemma 4.1.* The interpolation between r^{ε₁} and |y′|^{ε₁} and the claim that η₀ does not depend on the profile.
5. *Proposition 9.1.* The four regions; the exponents; independence of B from J, D, M, δ.
6. *Section 11.* The determinant condition det 𝖠 = d^{n−2}, the annulus, the uniform invertibility of −Δ_g+4Λ/(n−2) in H^l.
7. *The order of the choices in Proposition 14.2:* B depends only on n; D depends on B; M, δ on D; the packets on δ; N last. In part (2) also τ depends on N.
8. *Definition 1.1 against Theorem 1 of Part I* (word by word).

## 17. Proposed text for the sheet (Parts I and II together; only after both parts are audited)

```latex
\textbf{Part (b), smooth metrics.} \emph{Theorem 3.} Let $n\ge3$. Every $C^\infty$ neighbourhood of the round metric on $\mathbb S^n$ contains a
smooth metric $g$ for which there are $c>0$, eigenfunctions $f_j$ with eigenvalues $\lambda_j\to\infty$, and metric balls $D_j$ centred at zeros
of $f_j$, of radius comparable to $\lambda_j^{-1/2}$, such that
\[
\operatorname{Vol}(\{f_j>0\}\cap D_j)\ \le\ \lambda_j^{-c}\,\operatorname{Vol}(D_j).
\]
So the bound of Theorem~1 is false for smooth metrics in every dimension $n\ge3$. With Mangoubi's bound $c_g\lambda^{-(n-1)/2}$ \cite{Man08} it
follows that the optimal lower bound for the class of smooth metrics lies between two negative powers of $\lambda$, in contrast with dimension two.
The exponent $c$ is small and not explicit; the best exponent is open.

\emph{Proof in brief.} \emph{(i) Envelopes.} A complex wave $e^{NS}$ with $\nabla S\cdot\nabla S=-1$ whose modulus touches $e^{N\varphi}$ from below at a point
exists if $\varphi_{\nu\nu}+(1+|\nabla\varphi|^{-2})\varphi_{vv}>0$ there for \emph{one} direction $v\perp\nu=\nabla\varphi/|\nabla\varphi|$. For $n\ge3$ this allows
envelopes with many \emph{islands}: compact sets on whose boundary $\varphi$ equals a constant $\ell$ and outside of which it is larger. An iteration
(a corrugation in one variable, then a potential with a minimum and one saddle in each cell, then smaller cubes) gives for every small $\tau$ an
envelope of this kind on the unit cube whose islands fill the cube up to volume $C\tau^{c}$, with all derivatives controlled by powers of $\tau$.
\emph{(ii) The large parameter.} Near the sphere $\Sigma=\{x_1=x_2=0\}$ of codimension two we use the envelope $N\cdot\mathrm{const}\cdot r^{\varepsilon_1}$,
$r=|x_1+ix_2|$, which for $r$ close to a fixed $t$ crosses the envelope $N\log r$ of $\operatorname{Re}(x_1+ix_2)^N$. At the scale $1/N$ near $\Sigma$ it is
$H|y'|^{\varepsilon_1}$ with $H\approx N^{1-\varepsilon_1}$; there the envelope of (i) with $\tau=N^{-b}$ is inserted.
\emph{(iii) Waves.} A Gaussian sum of localized waves below the envelope, plus $\operatorname{Re}(x_1+ix_2)^N$ outside, plus $-e^{H\ell}v_0$ on each island, where
$v_0>0$ is a positive solution near $\Sigma$, plus an explicit solution at each saddle, solves the equation up to a relative error $O(N^{-D})$ for every $D$, and
$|u|+|\nabla u|\ge N^{-B}\cdot(\text{envelope})$ with $B$ independent of $D$. It is negative on the islands except in thin layers.
\emph{(iv) Exact solution.} A change of the metric that is $O(N^{-P})$ in $C^k$, and division by a positive function close to $1$, make $u$ an exact
eigenfunction, without change of signs. \emph{(v) One metric.} The eigenvalue is made simple; then the property persists for nearby
metrics, and nested neighbourhoods give one metric with infinitely many such $f_j$.

\emph{Credit.} The method (envelopes with a strict Hessian inequality, Gaussian sums of complex waves, exact correction of the metric, nested neighbourhoods) is
that of the manuscripts \cite{CE26,PL26} on Yau's conjecture. New are the islands, the iteration that fills the cube, the singular envelope at $\Sigma$, the saddle
solutions, the correction in all dimensions, and the application to signs. We found no earlier result of this kind (searches up to 29~December 2026).

\bibitem{CE26} \emph{Smooth counterexamples to Yau's nodal upper bound in dimensions three and four}, manuscript without named human authors, 23 September
2026, DOI 10.83295/duty-da3s, unrefereed; automated assistance disclosed.
\bibitem{PL26} \emph{Power-law violations of Yau's nodal upper bound}, manuscript without named human authors, 23 September 2026, DOI 10.83295/pfjx-26d3,
unrefereed; automated assistance disclosed.
```

"Still open" on the sheet would become: the best exponent for smooth metrics; whether such metrics exist on every closed manifold of dimension ≥ 3; balls much larger than the wavelength.
