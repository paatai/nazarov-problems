# Constructor C (third pass) — uncentered-maximal-dimension (N029): is the covering constant C^cov_n bounded in n?

Status: main question answered (C^cov_n < 2 for every n, proved, §2–§3). Extensions in §4, limits and open items in §5–§7. Code and outputs: `code_C/` (README there).

## 0. Setting (from `paper/uncentered-maximal-dimension/main.tex`, version 2)

- Cubes are closed and axis-parallel. For a voxel set V ⊂ ℝⁿ, 𝒬(V) = {cubes Q : Q ⊄ int V}.
- (FPL_C) for V: for every η > 0 there are Q_i ∈ 𝒬(V), λ_i > 0 (finitely or countably many) with Σλ_i 1_{Q_i} ≥ 1 a.e. on V and Σλ_i|Q_i| ≤ (C+η)|V|.
- C^cov_n = inf{C : every voxel set in ℝⁿ satisfies (FPL_C)} (Problem prob:fpl). Known before this pass: 1 + 1.454·10⁻⁵ ≤ C^cov_n ≤ 2^{n/2} (n ≥ 2), C^cov_1 = 1, and 1 + 1.454·10⁻⁵ ≤ C^cov_2 ≤ 2.
- Task: decide whether sup_n C^cov_n < ∞, or prove growth, or improve the bounds for n = 2, 3.

Notation. |x| = |x|_∞ unless said otherwise. For an open set U ⊊ ℝⁿ put δ(c) = δ_U(c) = dist_∞(c, ℝⁿ∖U) (so δ > 0 exactly on U), and for c ∈ U let B(c) = B̄_∞(c, δ(c)) = c + [−δ(c), δ(c)]ⁿ, the largest closed cube centred at c whose interior lies in U. Put

  κ_n = ∫₀¹ n u^{n−1}/(1+u) du = 1/2 + ∫₀¹ uⁿ/(1+u)² du,

so κ_1 = log 2 = 0.69314…, κ_2 = 2 − 2 log 2 = 0.61370…, κ_3 = 3 log 2 − 3/2 = 0.57944…, κ_4 = 10/3 − 4 log 2 = 0.56074…, and 1/2 + 1/(4(n+1)) ≤ κ_n ≤ 1/2 + 1/(n+1) (as 1/4 ≤ (1+u)^{−2} ≤ 1). In particular κ_n > 1/2 and 1/κ_n ≤ 4(n+1)/(2n+3) < 2 for every n.

## 1. Answer in one paragraph

**Yes: C^cov_n ≤ 1/κ_n < 2 for every n** [proved, §2–§3, no computer assistance]. The cover is a continuous average of maximal centred cubes: every centre c ∈ U = int V contributes the cube B(c) with weight dc/|B(c)|. The total mass is exactly |U|. The coverage at every point of U is at least κ_n, by a ray argument that uses only the fact that δ is 1-Lipschitz (Theorem C1). A Whitney discretisation turns the average into a countable family (Corollary C2). In the plane this gives C^cov_2 ≤ 1/(2 − 2 log 2) = 1.62944…, improving the bound 2, and in ℝ³ it gives C^cov_3 ≤ 1.72580…, improving 2^{3/2}. The same argument proves the level-set inequality directly for every symmetric convex body K and every λ ∈ (0,1], with constant 1/γ_n(λ) < (1+λ)/λ (Theorem C3). This gives dimension-free lower bounds for ‖M_λ f‖_p / ‖f‖_p for 1 < p < 1+λ, in particular for cubes and balls with λ = 1 and 1 < p < 2, and for indicators for all p.

## 2. The centred-cube transport and the pointwise bound

**Lemma C0 (transport bookkeeping)** [proved]. Let U ⊂ ℝⁿ be open, U ≠ ℝⁿ, |U| < ∞. Define the coverage function

  ρ_U(y) = ∫_U 1_{B(c)}(y) |B(c)|^{−1} dc  (y ∈ ℝⁿ).

Then (c, y) ↦ 1_{B(c)}(y) is Borel on U × ℝⁿ, ρ_U is supported in Ū, ∫ρ_U = |U|, and for every measurable g ≥ 0, ∫ g ρ_U = ∫_U ⟨g⟩_{B(c)} dc.

*Proof.* δ is continuous (1-Lipschitz), so {(c,y) ∈ U×ℝⁿ : |y−c| ≤ δ(c)} is relatively closed. Tonelli: ∫ g ρ_U = ∫_U |B(c)|^{−1} ∫_{B(c)} g dc. With g = 1 this is |U|. B(c) ⊂ Ū because its interior lies in U. ∎

**Theorem C1 (pointwise lower bound)** [proved]. For every open U ⊊ ℝⁿ and every y ∈ U, ρ_U(y) ≥ κ_n. Equality holds when U is an open cube and y is its centre.

*Proof.* Fix y ∈ U. Polar coordinates for the norm |·|_∞, whose unit ball K_∞ = [−1,1]ⁿ has volume 2ⁿ: every x ≠ y is uniquely x = y + sθ with s = |x − y| > 0 and θ ∈ ∂K_∞, and

  ∫_{ℝⁿ} h(x) dx = n 2ⁿ ∫_{∂K_∞} ∫₀^∞ h(y + sθ) s^{n−1} ds dσ(θ)  for measurable h ≥ 0,   (P)

where σ is the cone probability measure on ∂K_∞, σ(A) = |{tθ : 0 ≤ t ≤ 1, θ ∈ A}| / 2ⁿ. (Check (P) on the cone sets {y + tθ : a ≤ t ≤ b, θ ∈ A}: both sides equal (bⁿ − aⁿ) 2ⁿ σ(A). Then extend by the monotone class theorem.)

Fix θ ∈ ∂K_∞ and put g(s) = δ(y + sθ) − s for s ≥ 0, with δ := 0 off U. δ is 1-Lipschitz for |·|_∞ and |θ|_∞ = 1, so for s < s′ we have δ(y+s′θ) ≤ δ(y+sθ) + (s′−s), that is, g(s′) ≤ g(s): **g is continuous and non-increasing**, and g(0) = δ(y) > 0. Let s* = s*(θ) = sup{s ≥ 0 : g(s) ≥ 0} ∈ (0, ∞]. Since |y − (y+sθ)| = s, we have, for s > 0,

  y ∈ B(y + sθ) ⟺ s ≤ δ(y+sθ) ⟺ g(s) ≥ 0 ⟺ s ≤ s*,

and then δ(y+sθ) ≥ s > 0, so y + sθ ∈ U. If s* < ∞, continuity gives g(s*) = 0, that is, δ(y + s*θ) = s*, and the Lipschitz bound gives

  δ(y + sθ) ≤ δ(y + s*θ) + (s* − s) = 2s* − s  for 0 ≤ s ≤ s*.   (L)

By (P) with h(x) = 1_U(x) 1_{B(x)}(y) (2δ(x))^{−n},

  ρ_U(y) = ∫ dσ(θ) ∫₀^{s*(θ)} n s^{n−1} δ(y+sθ)^{−n} ds.

If s*(θ) < ∞, then by (L) and the substitution s = s* t, followed by u = t/(2−t),

  ∫₀^{s*} n s^{n−1} δ(y+sθ)^{−n} ds ≥ ∫₀^{s*} n s^{n−1} (2s* − s)^{−n} ds = ∫₀¹ n t^{n−1} (2−t)^{−n} dt = ∫₀¹ n u^{n−1}/(1+u) du = κ_n.

If s*(θ) = ∞, then δ(y+sθ) ≤ δ(y) + s and the inner integral is at least ∫₀^∞ n s^{n−1}(δ(y)+s)^{−n} ds = ∞. Since σ is a probability measure, ρ_U(y) ≥ κ_n.

Equality: for U = (−1,1)ⁿ and y = 0 we have δ(x) = 1 − |x| and s*(θ) = 1/2 for every θ, so δ(sθ) = 1 − s = 2s* − s and (L) is an equality on every ray. ∎

Remarks. (i) The constant does not depend on U: (L) is the only property of U that is used. (ii) The bound is also attained on sets with a tiny complement. For U = ℝⁿ ∖ {±r e_i : 1 ≤ i ≤ n} and y = 0, δ(sθ) = r − s for s ≤ r/2 on every ray, so ρ_U(0) = κ_n. Proposition C5 (§5) gives exact equality on a voxel set: a cube minus 2n unit cells. Hence κ_n cannot be improved for this particular transport, even on sets that are a cube up to a null fraction. (iii) In dimension 1 the theorem gives log 2, while C^cov_1 = 1 by the rising sun lemma. The transport is not optimal; its value is that it is dimension-free.

## 3. Consequence: (FPL_{n, 1/κ_n}) for every voxel set

**Corollary C2** [proved]. Let U ⊂ ℝⁿ be a bounded open set, U ≠ ∅. For every ε ∈ (0, 1/2] there are countably many closed cubes Q_j ⊄ U and weights λ_j > 0 with

  Σ_j λ_j 1_{Q_j} ≥ 1 on U  and  Σ_j λ_j |Q_j| ≤ ((1+ε)/(1−ε/2))ⁿ |U| / κ_n.

Consequently every voxel set V satisfies (FPL_C) with C = 1/κ_n (apply this to U = int V, using |V ∖ int V| = 0 and letting ε → 0). So **C^cov_n ≤ 1/κ_n ≤ 4(n+1)/(2n+3) < 2** for every n ≥ 1. In particular C^cov_2 ≤ 1/(2 − 2 log 2) = 1.629445…, C^cov_3 ≤ 1/(3 log 2 − 3/2) = 1.725799…, C^cov_4 ≤ 1/(10/3 − 4 log 2) = 1.783343…, C^cov_5 ≤ 1.821263….

*Proof.* (a) *Whitney partition.* Let 𝒟 be the half-open dyadic cubes of ℝⁿ. Call P ∈ 𝒟 *good* if P̄ ⊂ U and ℓ(P) ≤ ε·dist_∞(P̄, ℝⁿ∖U). For x ∈ U, the dyadic cubes P ∋ x with ℓ(P) → 0 satisfy dist_∞(P̄, ℝⁿ∖U) ≥ δ(x) − ℓ(P) → δ(x) > 0, so they are eventually good. Good cubes have ℓ(P) ≤ ε·diam_∞(U) < ∞. Hence the dyadic chain through x contains a largest good cube. The maximal good cubes are pairwise disjoint (dyadic cubes are nested or disjoint) and their union is U. List them as P_1, P_2, …, with centres p_j and half-sides r_j = ℓ(P_j)/2. Goodness gives δ(p_j) ≥ dist_∞(P̄_j, ℝⁿ∖U) ≥ ℓ(P_j)/ε, so r_j ≤ (ε/2) δ(p_j).

(b) *The family.* Put Q_j = B̄_∞(p_j, δ(p_j) + 2r_j) and λ_j = κ_n^{−1} ∫_{P_j} |B(c)|^{−1} dc > 0. Q_j contains B(p_j), which contains a point of ℝⁿ∖U (the distance δ(p_j) is attained because ℝⁿ∖U is closed). So Q_j ⊄ U.

(c) *Coverage.* If c ∈ P_j and y ∈ B(c), then |y − p_j| ≤ |y − c| + |c − p_j| ≤ δ(c) + r_j ≤ δ(p_j) + 2r_j, so y ∈ Q_j. Hence, for y ∈ U, by Theorem C1,

  Σ_j λ_j 1_{Q_j}(y) ≥ κ_n^{−1} Σ_j ∫_{P_j} 1_{B(c)}(y) |B(c)|^{−1} dc = κ_n^{−1} ρ_U(y) ≥ 1.

(d) *Mass.* For c ∈ P_j we have δ(c) ≥ δ(p_j) − r_j, so |Q_j| / |B(c)| ≤ ((δ(p_j)+2r_j)/(δ(p_j)−r_j))ⁿ ≤ ((1+ε)/(1−ε/2))ⁿ. Hence Σ_j λ_j|Q_j| = κ_n^{−1} Σ_j ∫_{P_j} |Q_j|/|B(c)| dc ≤ κ_n^{−1} ((1+ε)/(1−ε/2))ⁿ |U|.

For a voxel set V and η > 0, choose ε with ((1+ε)/(1−ε/2))ⁿ ≤ 1 + ηκ_n. The family covers int V, hence a.e. point of V, and its mass is at most (1/κ_n + η)|V|. A cube Q ⊄ int V lies in 𝒬(V). ∎

Remarks. (i) With Theorem CE(c) of the paper: 1 + 1.454·10⁻⁵ ≤ C^cov_n ≤ 1/κ_n < 2 for every n ≥ 2. (Monotonicity of C^cov_n in n is not claimed here. The paper proves the lower bound in each dimension separately.) (ii) The paper's Theorem B then gives c_cube(n,p) ≥ κ_n p/(p−1) > p/(2(p−1)) for every n, and Remark rem:indicator gives R_p(1_E) ≥ 1 + κ_n^p/(p−1) > 1 + 2^{−p}/(p−1). §4 proves these directly, for every symmetric convex body. (iii) The family in Corollary C2 is countable, with weights; Definition def:fpl allows this. The paper's Theorem D used unit weights and η = 0. Corollary C2 needs η > 0, because the discretisation factor ((1+ε)/(1−ε/2))ⁿ only tends to 1. Whether the constant 1/κ_n is attained with η = 0 is not addressed.

## 4. The level-set inequality directly, for every body K and every λ ∈ (0,1]

Setting of the paper: K ⊂ ℝⁿ a centrally symmetric convex body, ‖·‖ = ‖·‖_K its norm, 𝒦 = {c + rK}, λS = c + λrK for S = c + rK, and M_λ f(x) = sup{⟨|f|⟩_S : S ∈ 𝒦, x ∈ λS}. Put

  γ_n(λ) = nλⁿ ∫₀¹ t^{n−1}(1+λ−t)^{−n} dt = λⁿ ∫₀^{1/λ} n u^{n−1}/(1+u) du = λ/(1+λ) + λⁿ ∫₀^{1/λ} uⁿ/(1+u)² du.

(Substitute u = t/(1+λ−t), then integrate by parts.) So γ_n(1) = κ_n, and γ_n(λ) > λ/(1+λ) for every n. Numerically γ_2(1/2) = 0.4507, γ_10(1/2) = 0.3562, γ_100(1/2) = 0.3356, against λ/(1+λ) = 1/3.

**Theorem C3** [proved]. Let λ ∈ (0,1], t > 0, f ≥ 0 locally integrable, and assume that U = {M_λ f > t} has finite measure. Then

  ∫_U f ≤ t |U| / γ_n(λ) < ((1+λ)/λ) t |U|.

*Proof.* (1) *U is open.* If x ∈ λS, S = c + rK and ⟨f⟩_S > t, then S_ε = c + (r+ε)K has ⟨f⟩_{S_ε} > t for small ε > 0 (dominated convergence, f ∈ L¹_loc). Also λS_ε ⊇ x + λεK is a neighbourhood of x. If U = ∅ there is nothing to prove, and U ≠ ℝⁿ because |U| < ∞.

(2) *Transport.* Let δ(c) = inf{‖c − z‖ : z ∉ U}. It is 1-Lipschitz for ‖·‖, positive exactly on U, and attained, because ℝⁿ∖U is closed and the balls of ‖·‖ are compact. For c ∈ U put S(c) = c + (δ(c)/λ)K ∈ 𝒦. Then λS(c) = c + δ(c)K contains a point z ∉ U, so ⟨f⟩_{S(c)} ≤ M_λ f(z) ≤ t. With ρ(y) = ∫_U 1_{S(c)}(y)|S(c)|^{−1} dc, Tonelli gives ∫ f ρ = ∫_U ⟨f⟩_{S(c)} dc ≤ t|U|. So it suffices to show that ρ ≥ γ_n(λ) on U: then ∫_U f ≤ γ_n(λ)^{−1} ∫ f ρ ≤ t|U|/γ_n(λ).

(3) *Rays.* Fix y ∈ U. Polar coordinates for ‖·‖: ∫h = n|K| ∫_{∂K} ∫₀^∞ h(y+sθ) s^{n−1} ds dσ_K(θ), with σ_K the cone probability measure of K (same check as (P)). Fix θ ∈ ∂K and let g(s) = δ(y+sθ) − λs. It is continuous with g(0) > 0. Let s* = sup{s : g ≥ 0 on [0,s]} ∈ (0,∞]. For 0 < s ≤ s* we have δ(y+sθ) ≥ λs > 0, so y + sθ ∈ U, and ‖y − (y+sθ)‖ = s ≤ δ(y+sθ)/λ, so y ∈ S(y+sθ). (By symmetry of K, ‖−sθ‖ = s.) If s* < ∞, then g(s*) = 0 and the Lipschitz bound gives δ(y+sθ) ≤ λs* + (s* − s) on [0, s*]. Since |S(c)| = (δ(c)/λ)ⁿ|K|,

  ρ(y) ≥ ∫ dσ_K(θ) ∫₀^{s*} n λⁿ s^{n−1} ((1+λ)s* − s)^{−n} ds = γ_n(λ)

(substitute s = s* t). For rays with s* = ∞ the inner integral is ∞, since δ(y+sθ) ≤ δ(y) + s. ∎

For λ < 1, g need not be monotone, and the set of s with y ∈ S(y+sθ) can be larger than [0, s*]. Only [0, s*] is used. For λ = 1, g is non-increasing, and for K = [−1,1]ⁿ the proof is that of Theorem C1.

**Corollary C4** [proved]. For every symmetric convex body K ⊂ ℝⁿ, every λ ∈ (0,1] and 1 < p < ∞:
- (a) ‖M_λ f‖_p^p ≥ γ_n(λ) (p/(p−1)) ‖f‖_p^p for 0 ≤ f ∈ L^p. Hence c_K(n,p,λ) ≥ γ_n(λ) p/(p−1) > λp/((1+λ)(p−1)), and

  ε*_K(n,p,λ) ≥ (γ_n(λ) p/(p−1))^{1/p} − 1 > (λp/((1+λ)(p−1)))^{1/p} − 1,

  which is positive, independently of n, for 1 < p < 1 + λ. For λ = 1 (the uncentered operator, cubes and balls included): **ε*_K(n,p,1) > (p/(2(p−1)))^{1/p} − 1 > 0 for 1 < p < 2, in every dimension.** In dimension n the bound is positive for p < 1/(1−κ_n), and 1/(1−κ_n) ≥ 2 + 2/(2n+1).
- (b) For measurable E with 0 < |E| < ∞ and 0 < t < 1: |{M_λ 1_E > t}| ≥ γ_n(λ)|E|/t. Hence ‖M_λ 1_E‖_p^p ≥ (1 + γ_n(λ)^p/(p−1))|E| > (1 + (λ/(1+λ))^p/(p−1))|E| for every p > 1.

*Proof.* M_λ ≤ M_1 (λS ⊂ S), and M_1 is of weak type (1,1) and (p,p), so the level sets have finite measure for f ∈ L^p, or f = 1_E with |E| < ∞. M_λ f ≥ M_0 f ≥ f a.e. by Lebesgue's differentiation theorem for the dilates of K. (a) is the paper's Lemma lem:levelset (whose proof only uses Mf ≥ f a.e.) with C = 1/γ_n(λ), by Theorem C3. (b): almost every point of E is a density point, where M_λ 1_E = 1 > t, so |E ∖ U_t| = 0. Theorem C3 with f = 1_E gives |E| = |E ∩ U_t| ≤ t|U_t|/γ_n(λ). The L^p bound is the computation of Remark rem:indicator: since M_λ 1_E ≤ 1 and |U_t| ≥ |E| for t < 1, ‖M_λ1_E‖_p^p ≥ |E| ∫₀¹ p t^{p−1} max{1, γ/t} dt = |E|(1 + γ^p/(p−1)). ∎

Comparison with the paper and the literature (as summarised in the paper, §1.2 and Remark rem:besicovitch):
- IJN give c_K(n,p) ≥ 1 + 1/((p−1)B(n)), with B(n) ≥ 2ⁿ for cubes.
- The paper's Theorem D(c) gives c_cube(n,p) ≥ p/((p−1)2^{n/2}). Corollary C4(a) improves it for every n ≥ 2, since κ_n > 1/2 ≥ 2^{−n/2}.
- Corollary C4(a) is dimension-free for every K and beats IJN whenever κ_n p/(p−1) > 1 + 1/((p−1)B(n)), in particular for 1 < p ≤ 2 − 2/B(n). For p ≥ 2 and large n it is trivial, and IJN's bound remains the only one for general f.
- For balls this is, as far as the paper's survey goes, the first lower bound for general f that does not decay with n. It is consistent with Conjecture conj:ball (growth).
- For λ → 0 it complements Theorem G(a), whose factor ((1+λ)/2)ⁿ decays exponentially: Corollary C4(a) is dimension-free for each λ > 0, but only in the range p < 1 + λ.
- It is consistent with Theorem G(b), which, for balls, n ≥ 3, p > n/(n−2) and 0 < λ ≤ 1/6, gives c_ball(n,p,λ) ≤ κ_n(λ)^p (the paper's κ_n(λ), a different quantity), with κ_n(λ)^p ≥ 1 + nλ. Near p = n/(n−2), Corollary C4(a) gives c_ball(n,p,λ) ≥ γ_n(λ)·n/2 ≈ λn/(2(1+λ)), which is below that upper bound.

## 5. Limits of the method, and routes not taken

**Proposition C5 (the constant κ_n is sharp for this transport, already on voxel sets with 2n unit holes)** [proved]. Let r ≥ 1 and m ≥ r be integers, L = 2m+1, and let V = [0,L]ⁿ with the 2n unit cells H_{i,±} = {x : x_i ∈ [m ± r, m ± r + 1], x_j ∈ [m, m+1] (j ≠ i)} removed. Let y = (m + 1/2, …, m + 1/2). Then ρ_{int V}(y) = κ_n.

*Proof.* Let x = y + sθ with |θ|_∞ = 1 and 0 ≤ s ≤ (r − 1/2)/2. Pick i and a sign with θ_i = ±1, say +1. In coordinate i the cell H_{i,+} is at distance r − 1/2 − s. In the other coordinates it is at distance (s|θ_j| − 1/2)_+ ≤ s ≤ r − 1/2 − s. So dist_∞(x, H_{i,+}) = r − 1/2 − s. Every other removed cell H_{k,±} is at distance at least r − 1/2 − s|θ_k| ≥ r − 1/2 − s in coordinate k. The outer boundary is at distance at least m + 1/2 − s ≥ r − 1/2 − s. Hence δ(y + sθ) = (r − 1/2) − s on [0, (r−1/2)/2], so s*(θ) = (r − 1/2)/2 on every ray and (L) is an equality. ∎

So the coverage κ_n is attained on sets that are a cube up to 2n unit cells. For such sets the optimal FPL constant is presumably close to 1: in the plane, filling 3 of the 4 holes and tiling the resulting annulus (Trotter's Theorem 2) gives C(V) ≤ 1 + 3/|V|. **Going below 1/κ_n requires a kernel that is not the maximal centred cube**, for instance one that sends the mass of the small cubes near a peak of δ to the large cube at the peak. This is the limit of the present argument.

**Lattice version (failed route for exact discrete certificates)** [proved, elementary count]. The first attempt (`code_C/centered_transport.py`) worked on the cell lattice: centres at cell centres, cubes of odd side 2d − 1, where d is the chessboard depth. This version decays exponentially. For the orthant corner, the cell diagonally adjacent to the corner receives exactly (2ⁿ − 1) Σ_{m≥1} (2m+1)^{−n} ≈ (2/3)ⁿ. More generally, cells at odd distance j ≪ n along the diagonal receive about ((j+1)/(j+2))ⁿ. The reason is a parity effect: the continuum transport uses cubes of half-side about j/2, which a lattice of odd cubes cannot represent. The sanity run on full cubes gave minima 0.693, 0.609, 0.362, 0.220, 0.140 for n = 1, …, 5, the last three attained at the cell (1,…,1). So exact lattice certificates of this kind degrade like (2/3)ⁿ. The continuum statement with the Whitney discretisation of Corollary C2 avoids the issue entirely. Away from corners, the lattice sums behave like the continuum: on refined random and two-hole sets, the minimum over cells of depth ≥ 16 (refinement 8) was 0.62–0.67 in the plane, and the minimum over cells of depth ≥ 8 (refinement 6) was 0.54–0.62 in ℝ³ (`code_C/explore_rho.py`; this is Riemann-sum evidence only).

**Routes in the plan that were not needed.** Refining the dyadic stopping time of Lemma lem:cover was not pursued, since Theorem C1 already beats 2^{n/2} for every n ≥ 2. LP lower bounds in n = 3, 4 were not pursued either: since C^cov_n < 2, growth beyond 2 is impossible, and growth of C^cov_n inside [1, 2) is not decidable by small LPs.

## 6. Numerical evidence (not used in any proof)

`code_C/mc_rho.py` and `code_C/run_mc.py` compute ρ_{int V}(y) for voxel sets V, with δ computed exactly (ℓ∞ distance to the closed complement cells), in two ways:
- Cartesian: plain Monte Carlo over the centres c ∈ B(y, D);
- Polar: 1500 random rays θ from the cone measure, s* found by bisection, and the inner integral computed by composite Gauss–Legendre on the true δ. Inequality (L) is not used.

Output in `code_C/mc_results.txt`; the run stopped at its time limit after the 3D random sets.

| set | n | κ_n | polar min over tested y (± s.e.) | min over all rays of the ray integral | Cartesian at first y |
|---|---|---|---|---|---|
| cube, centre | 2 | 0.613706 | 0.61371 (exact on every ray) | 0.613706 | 0.6124 ± 0.0018 |
| cube, centre | 3 | 0.579442 | 0.57944 | 0.579442 | 0.5819 ± 0.0026 |
| cube, centre | 4 | 0.560745 | 0.56074 | 0.560745 | 0.5573 ± 0.0038 |
| cube, centre | 5 | 0.549069 | 0.54907 | 0.549069 | 0.5467 ± 0.0053 |
| cube L=21 minus 2n unit holes (Prop. C5), centre | 3 | 0.579442 | 0.57944 | 0.579442 | 0.5787 ± 0.0031 |
| same | 4 | 0.560745 | 0.56074 | 0.560745 | 0.5641 ± 0.0047 |
| random 14×14, density 0.85, 27 points | 2 | 0.613706 | 0.6328 ± 0.0010 | 0.613706 | – |
| random 14×14, density 0.85, 30 points | 2 | 0.613706 | 0.6419 ± 0.0012 | 0.613706 | – |
| random 8³, density 0.85, 27 points | 3 | 0.579442 | 0.6099 ± 0.0021 | 0.579442 | – |

All values are consistent with Theorem C1, and both equality cases (cube centre; Prop. C5) are reproduced. On random sets the per-ray bound κ_n is attained on some rays, but the average over rays stays clearly above κ_n.

## 7. What remains open, and the smallest missing lemmas

1. **The value of C^cov_n.** Now 1 + 1.454·10⁻⁵ ≤ C^cov_n ≤ 1/κ_n = 2 − 1/n + O(1/n²). Is sup_n C^cov_n < 2? Proposition C5 shows that the centred-cube kernel cannot give this. Missing lemma (M1): *there is κ > 1/2 such that for every n and every bounded open U ⊂ ℝⁿ there is a family of probability measures (ν_c)_{c∈U} on cubes Q ⊄ U with ∫_U ∫ 1_Q(y)|Q|^{−1} dν_c(Q) dc ≥ κ for all y ∈ U.* (By Lemma C0 and the discretisation of Corollary C2, this would give C^cov_n ≤ 1/κ. By weak duality it is necessary up to the discretisation.) Evidence: the paper's lattice LPs give τ(V) = 1 to floating-point accuracy on more than 1400 voxel sets in n = 2, 3, 4 (Table tab:fpl). Positive excess appears only for the two-hole squares with unit holes and gaps ≥ 12 (Table tab:twohole). The largest certified constant is 1 + 1.454·10⁻⁵ (for V_*, whose own constant is at most 1 + 6.105·10⁻⁵). So the truth may well be far below 2, but no argument for (M1) is known.
2. **Dimension-free bounds for p ≥ 2 (general f).** A dimension-free level-set constant C gives dimension-free bounds exactly for p < C/(C−1). Theorem C3 gives this for p < 2. (M1) with κ > 1/2 would extend the range to p < 1/(1−κ). Since the level-set constant is at least 1 + 1.454·10⁻⁵ for n ≥ 2 (Theorem CE(d)), the level-set route can never reach p ≥ 6.9·10⁴. What is missing for all p is a gain inequality of IJN type. Missing lemma (M2): *there is c > 0 independent of n with t·|{Mf > t} ∖ {f > t}| ≥ c ∫_{\{f>t\}} (f − t) for all f ≥ 0 and t > 0.* This would give c_K(n,p) ≥ 1 + c/(p−1) for all p. IJN prove it with c = 1/B(n). The centred transport gives only ∫_{\{f>t\}}(f−t) ρ ≤ t ∫_{\{Mf>t\}∖\{f>t\}} ρ. It fails to give (M2) because ρ is unbounded near flat parts of ∂{Mf > t}: for the slab {0 < x_n < 1}, ρ(y) = (1/2) log(1/y_n) + O(1) as y_n → 0.
3. **Lerner's local constant C_n(λ).** The transport does not transfer directly, because the centres must lie in Q_0. Take Q_0 = [0,1]ⁿ, U = [0,a)ⁿ with a ≤ 1/2, and δ(c) = dist_∞(c, Q_0∖U) = a − max_i c_i. Push the cubes B̄(c, δ(c)) into Q_0. The pushed cube contains the corner 0 iff max_i c_i ≤ a/2. So the coverage at 0 is ∫_{[0,a/2]ⁿ} (2(a − max_i c_i))^{−n} dc = 2^{−n} ∫₀^{1/2} n m^{n−1}(1−m)^{−n} dm = 2^{−n} κ_n. (For this U the single cube [0,a]ⁿ is an exact cover; only the transport is bad.) So Theorem D(d) of the paper, C_n(λ) ≥ 2^{−n/2}/λ, is not improved here. The obvious fix, reflecting U across the faces of Q_0 and folding the cubes back, loses the number of folded preimages, which is up to 2ⁿ.
4. **Countable inside covers.** The continuous transport uses only cubes contained in V̄ that meet ∂V, so the *measure* version of the inside problem (Theorem CE(a) setting) has constant ≤ 1/κ_n. The countable discretisation in Corollary C2 enlarges the cubes slightly, so it leaves V. A countable inside version needs a different discretisation [not proved].

## 8. Pointers for the literature role (not a novelty verdict)

Quick searches only (three web searches, 2026-12-10):
- dimension-free reverse weak-type / level-set inequality for uncentered maximal operators;
- the IJN question on the dependence on n;
- reverse weak type with constants independent of the dimension.

Nothing found states Theorem C3 or any dimension-free version of it. IJN's own abstract and §1.1 say that their constant decays exponentially, through Besicovitch. Lerner's 2026 preprint on C_n(λ) (arXiv 2601.19272) calls the Calderón–Zygmund bound C_n(λ) ≥ 1/(2ⁿλ) "the only classical lower bound" for the local constant. A work of Grafakos and Kinnunen on general measures treats the forward estimate μ({Mf > λ}) ≤ (c_n/λ)∫_{\{Mf>λ\}} f with the Besicovitch constant. That is the opposite direction.

The averaging device itself might exist elsewhere: each point of the level set contributes its maximal centred body with weight dc/|B(c)|, and coverage is bounded below along rays using that δ is 1-Lipschitz. It resembles continuous partitions of unity and the cone-measure decompositions used for convex bodies. The literature role should search under "averaging over centres", "continuous Besicovitch", "Whitney-type averaging", and in the works citing IJN and Lerner (2010).

## Ledger

| # | statement | tag |
|---|---|---|
| C0 | transport bookkeeping: mass |U|, ∫gρ = ∫_U⟨g⟩_{B(c)} | proved |
| C1 | ρ_U ≥ κ_n on U for every open U ⊊ ℝⁿ; equality at a cube centre | proved |
| C2 | every voxel set satisfies (FPL_{1/κ_n}); C^cov_n ≤ 1/κ_n ≤ 4(n+1)/(2n+3) < 2; C^cov_2 ≤ 1.62945, C^cov_3 ≤ 1.72580 | proved |
| C3 | ∫_{\{M_λ f>t\}} f ≤ t|{M_λ f>t}|/γ_n(λ) for every symmetric convex body K, λ ∈ (0,1]; γ_n(1) = κ_n, γ_n(λ) > λ/(1+λ) | proved |
| C4 | c_K(n,p,λ) ≥ γ_n(λ)p/(p−1) > λp/((1+λ)(p−1)); ε*_K(n,p,1) > (p/(2(p−1)))^{1/p} − 1 for 1 < p < 2, all n, all K; indicators: R_p ≥ 1 + γ_n(λ)^p/(p−1) for all p | proved |
| C5 | κ_n is attained by the transport on a cube minus 2n unit cells | proved |
| – | lattice (odd-cube) version decays like (2/3)ⁿ at convex corners | proved (count); route failed |
| – | Monte Carlo / quadrature of ρ on cubes, holed cubes, random sets in n = 2–5 | numerical |
| M1 | uniform kernel with coverage κ > 1/2 (would give sup_n C^cov_n < 2) | open |
| M2 | dimension-free IJN-type gain inequality (would give all p) | open |
