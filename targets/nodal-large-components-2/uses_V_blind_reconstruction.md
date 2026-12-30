Curated by Paata Ivanisvili

# N096, variance: blind reconstruction (level 1)

Started Tuesday 29 December 2026, 23:05 PT. STATE: FINAL (Wednesday 30 December 2026, 00:52 PT; Sections 1–4 re-read once by the author, no independent check, no numerics). Only the statements file was opened; no help on level 2 was asked. For completeness: before this task a search for another problem had shown two status lines about N225 (that Q2 has the expected answer for bounded spectral densities); no proof was seen and nothing of it is used.

## 0. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 (π₄ ≤ CR^{−a}, sphere for R ≤ κ₀n and plane) | PROVED (Section 2), e.g. a = 1/2000, κ₀ = 1/10 |
| Theorem 2 (Var N(f_n) ≥ cn^{1+κ}, Var N(R;F) ≥ cR^{1+κ}) | PROVED (Section 4), e.g. κ = a/2 = 1/4000 |
| Theorem 3 (Var N(f_n) ≥ c_εn^{2−ε}/max Lπ₄(L)) | PROVED (Section 3), for every fixed κ₀ ∈ (0,1]; the plane version is Theorem 3′ (Section 4) |

**Idea of Theorem 1.** f = √(1−τ²)h+τg. Given h only the signs of the saddles with |h| ≲ τ are random. If they were independent, the argument of Aizenman–Kesten–Newman (in the form of Gandolfi–Grimmett–Russo) would give a power bound for the probability that a zero saddle separates two boundary components. They are not jointly independent when their number exceeds the number 2ρ of degrees of freedom in the disc. Way out: ≈ 1/γ noise levels τ_i = ρ^{−1+2γ−iγ}; at level i only components touching < k = ρ^{3γ} active saddles are explored, and ρ^{o(1)} saddles at distances ≥ ρ^{0.05} have nearly independent signs. No positive correlation (FKG) and no RSW theory is used.
**Idea of Theorem 3.** Test N against Ψ = Σ∫a(y;h)g(y)dy, where a = ± a local sign of near-zero saddles of h in a sparse set, with all chaos components of degree ≤ D removed. Then the far part of the sum seen from a saddle x has the variance tL/ℓ² only, and it is decorrelated from the part of the sign of x that is decided at distance ≤ Ln^{−θ₂}; Cauchy–Schwarz gives the error (π₄(L)·tL)^{1/2}.

**Published results used.** Bernstein's inequality for P_n (Szegő, *Orthogonal Polynomials*, (7.3.8)); the Kac–Rice formula with marks (Azaïs–Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Ch. 6; Adler–Taylor, *Random Fields and Geometry*, Ch. 11–12); Cameron–Martin formula; hypercontractivity on Gauss space; Azuma's inequality; Faber–Krahn inequality; interior elliptic estimates; the isotopy lemma for regular level sets. The idea of 2.6 is from Aizenman–Kesten–Newman (Comm. Math. Phys. 111 (1987)) and Gandolfi–Grimmett–Russo (Comm. Math. Phys. 114 (1988)); it is proved here.

## 1. Preliminaries

**1.1 Units.** S_n = sphere of radius n, d(x,y) = nΘ. In these units f_n has the covariance K(x,y) = P_n(cos(d/n)) and Δf_n = −(1+1/n)f_n. For the plane K = J₀(d). M is S_n or ℝ²; B(x,r) = {d < r}; so π₄(R) = 𝐏_x(A_R(x)) in both cases. C, c > 0 are absolute and may change; on S_n we take n ≥ n₀ (for n < n₀ Theorem 1 is trivial, since then R ≤ κ₀n₀). "Negligible" = O(ρ^{−A}) (or O(n^{−A})) for every A. A function with Δh = −(1+1/n)h (or −h) is called a wave.

**1.2 Covariance.** (sin θ)^{1/2}|P_n(cos θ)| < (2/(πn))^{1/2} (Bernstein; Szegő, *Orthogonal Polynomials*, (7.3.8)) and |J₀(r)| ≤ (2/(πr))^{1/2} give
 (1.1) |∇_x^i∇_y^jK(x,y)| ≤ C_{ij}(1+d(x,y))^{−1/2} for d(x,y) ≤ 1.7n;
the derivatives by interior elliptic estimates, K being a wave in x and in y. In normal coordinates K_n → J₀(|x−y|) with all derivatives, uniformly on compact sets (P_n(cos(√s/n)) → J₀(√s) locally uniformly in s ∈ ℂ).

**1.3 Non-degeneracy.** Let x₁,…,x_p be distinct points and L_{jk} finitely many differential operators such that for each j the functions ω ↦ e^{−iω·x_j}L_{jk}e^{iω·x}|_{x=x_j} =: p_{jk}(ω) are linearly independent on the unit circle (e.g. h, ∂₁h, ∂₂h, ∂₁²h−∂₂²h, ∂₁∂₂h, and a third derivative ∂_e³h). Then the vector (L_{jk}F(x_j)) is non-degenerate: a relation Σ_j p_j(ω)e^{iω·x_j} = 0 extends to ω = (cos z, sin z), z = α+iβ, where |e^{iω·x_j}| = exp(sinh β·(sin α, −cos α)·x_j); for generic α and β → ∞ the largest term dominates, so all p_j = 0. By (1.1), 1.2 and compactness the covariance matrices are bounded below uniformly in n ≥ n₀ and in all configurations with mutual distances ≥ s₀ > 0 (and ≤ 1.7n), for fixed s₀, p and operators.

**1.4 Close pairs.** Let s = d(x,x′) ≤ 1. The vector (h,∇h)(x),(h,∇h)(x′) has a density ≤ Cs^{−5}: with e the direction of x′−x replace (h,∇h)(x′) by
 A₁ = s^{−1}(∂_eh(x′)−∂_eh(x)), A₂ = s^{−1}(∂_⊥h(x′)−∂_⊥h(x)), A₃ = s^{−3}[h(x′)−h(x)−(s/2)(∂_eh(x)+∂_eh(x′))];
 this has the determinant s^{−5}, and (h,∇h)(x),A₁,A₂,A₃ tends for s → 0 to (h,∇h,∂_e²h,∂_e∂_⊥h,−∂_e³h/12)(x), which is non-degenerate (1.3). In the same way, on a circle ∂B(p,ρ), ρ ≥ 1, with arclength derivative ∂_s: (h,∂_sh)(z),(h,∂_sh)(z′) has a density ≤ Cs^{−4}, and (h,∂_sh)(z),(h,∇h)(w) has a density ≤ Cs^{−4}, s = d(z,w) (with e the direction of z−w, T the tangent at z, the variables 2s^{−2}(h(z)−h(w)−s∂_eh(w)) → ∂_e²h and s^{−1}(∂_Th(z)−∂_Th(w)) → ∂_e∂_Th have a covariance determinant ≥ cs²).

**1.5 Zero saddles.** c_* := p_{(h(x),∇h(x))}(0,0)·E[|det∇²h(x)| | h(x)=0,∇h(x)=0]; c ≤ c_* ≤ C. Let h, g be independent copies of the field, 0 < t ≤ 1/2, f = √(1−t²)h+tg. Then (f,h) and (h,f) have the same law, h = √(1−t²)f+tg̃ with g̃ independent of f. ℚ_x := law of (f,g̃) with f ∼ 𝐏_x and g̃ independent with the original law. For bounded Φ = Φ(x;f,h), disintegration with respect to h gives
 (1.2) c_*E_{ℚ_x}Φ = E_h[ p_{(f(x),∇f(x))|h}(0,0)·E(|det∇²f(x)|Φ | h, f(x)=0, ∇f(x)=0) ].
 Under ℚ_x: (h,∇h)(x) = t(g̃,∇g̃)(x).

## 2. Theorem 1

**2.1 Set-up.** γ := 10^{−3}, κ₀ := 1/10. ρ is large (on S_n: 2ρ ≤ κ₀n), p ∈ M, B := B(p,ρ), B′ := B(p,ρ−ρ^{0.9}), λ := log ρ. Levels τ_i := ρ^{−1+2γ−iγ}, i = 0,…,I := 1/γ+1, so τ_I = ρ^{−2+γ}; σ_i := 4λτ_i; k := ρ^{3γ}.
Let (f_s)_{s≥0} be the stationary Gaussian process of fields with covariance e^{−|s−s′|}K(x,x′); f := f₀, h_i := f_{s_i} with e^{−s_i} = √(1−τ_i²) (s_i decreases in i), 𝓔_i := σ(f_s: s ≥ s_i) ∋ h₀,…,h_i. By the Markov property
 f = √(1−τ_i²)h_i+τ_ig_i, g_i independent of 𝓔_i, with the law of the field.
ℚ_x: the law of the path when f ∼ 𝐏_x (same transitions). (1.2) holds with "given h" replaced by "given 𝓔_i". f̂ := f/√(1−τ_i²) = h_i+τ̂_ig_i has the same zero set.

**2.2 Good fields.** Fix a level (τ,σ,h). 𝒴 := critical points w ∈ B of h with |h(w)| ≤ σ; 𝒵 := critical points z of h|_{∂B} with |h(z)| ≤ σ. h is *good* if
 (H0) |∇^jh| ≤ λ on B(p,ρ+3), j ≤ 4;
 (H1) x ∈ B(p,ρ+2), |h(x)| ≤ 8σ, |∇h(x)| ≤ σ^{0.65} ⇒ |∇²h(x)| ≥ σ^{0.3};
 (H2) z ∈ ∂B, |h(z)| ≤ 8σ, |∂_sh(z)| ≤ σ^{0.6} ⇒ |∂_s²h(z)| ≥ σ^{0.2} and |∂_νh(z)| ≥ σ^{0.2}; no critical point w of h with |h(w)| ≤ 6σ has d(w,∂B) ≤ σ^{0.3};
 (H3) |𝒵| ≤ ρ^{4γ}, and d(z,w) > ρ^{0.05} for z ∈ 𝒵, w ∈ (𝒴∪𝒵)∖{z}.
𝓑 := {w ∈ 𝒴: d(w,w′) ≤ ρ^{0.05} for some w′ ∈ 𝒴∖{w}} ("bad" saddles).

**Lemma 2.1.** (a) ℚ_x(h_i is not good) ≤ Cρ^{−γ/2} for x ∈ B′, all i. (b) E|𝒴| ≤ Cρ²σ, E[|𝒴|²; good] ≤ λ^C((ρ²σ)²+ρ²σ), E[|𝓑|; good] ≤ ρ^{2−0.05}σ.
*Proof.* |det∇²f(x)| has bounded moments given f(x) = 0, ∇f(x) = 0 =: event 0_x; so ℚ_x(E) ≤ C P(E|0_x)^{1/2}, and P(E|0_x) ≤ Cρ^{−γ} suffices. (H0) fails with negligible probability.
(H1): if x₀ violates it, then |h| ≤ 9σ, |∇h| ≤ 2σ^{0.65}, |∇²h| ≤ 2σ^{0.3} on B(x₀,σ^{0.36}) (Taylor, (H0)). For x′ with s = d(x,x′) ≥ ρ^{−0.01} the density of (h,∇h,∂₁²h−∂₂²h,∂₁∂₂h)(x′) given 0_x is ≤ Cs^{−8} ≤ Cρ^{0.08} (as in 1.4; the limit functionals are the characters 1, cos jθ, sin jθ (j ≤ 3), cos 4θ). So P(∃x₀ with d(x₀,x) ≥ 2ρ^{−0.01} | 0_x) ≤ Cρ^{2.08}σ^{1+1.3+0.6}/σ^{0.72} = Cρ^{2.08}σ^{2.18} ≤ ρ^{−0.09}. If d(x₀,x) < 2ρ^{−0.01}, then |∇²f(x)| ≤ Cλρ^{−0.01}, probability ≤ Cλ²ρ^{−0.02}.
(H2): ∂B is at distance ≥ ρ^{0.9} from x, all conditional densities there are bounded. If |∂_s²h(z₀)| < σ^{0.2}, the inequalities |h| ≤ 9σ, |∂_sh| ≤ 3σ^{0.6}, |∂_s²h| ≤ 2σ^{0.2} hold on an arc of length σ^{0.41}: probability ≤ Cρσ^{1+0.6+0.2}/σ^{0.41} = Cρσ^{1.39} ≤ ρ^{−0.3}. If |∂_s²h(z₀)| ≥ σ^{0.2} but |∂_νh(z₀)| < σ^{0.2}, there is a critical point z₁ of h|_{∂B} with d(z₀,z₁) ≤ 2σ^{0.4}, |h(z₁)| ≤ 12σ, |∂_νh(z₁)| ≤ 2σ^{0.2}; by Kac–Rice the probability is ≤ Cρσ^{1.2} ≤ ρ^{−0.19}. Second part: Kac–Rice, ≤ Cρσ^{0.3}σ.
(H3): E(|𝒵| | 0_x) ≤ Cρσ ≤ ρ^{3γ}. By (H0)–(H2) the distances in question are ≥ σ^{0.21}; by Kac–Rice for pairs, |∂_s²h|,|∇²h| ≤ λ and 1.4 the expected number of pairs with d ≤ ρ^{0.05} is ≤ λ^Cρσ²(∫_{σ^{0.21}}^1 s^{−4}ds+ρ^{0.1}) ≤ λ^Cρσ^{1.37} ≤ ρ^{−0.3}.
(b): Kac–Rice. If h is good, two points of 𝒴 have distance ≥ cσ^{0.3}/λ ≥ σ^{0.31}; pairs with d ≤ r (r ≥ 1): ≤ λ^Cρ²σ²(∫_{σ^{0.31}}^1 s^{−5}s ds+r²) ≤ λ^Cρ²σ(σ^{0.07}+σr²). ∎

**2.3 Topology at one level.** Let h be good, |∇^jg| ≤ λ on B(p,ρ+3) for j ≤ 4 (this fails with negligible probability), f̂ = h+τ̂g; so |τ̂∇^jg| ≤ σ/3. For a critical point w of h in B with |h(w)| ≤ 6σ put H_w = ∇²h(w), μ_w = |H_w| ≥ σ^{0.3} (its eigenvalues are ±μ_w(1+o(1)), since the trace is −(1+1/n)h(w)), r_w = (σ/μ_w)^{1/2}σ^{−0.01} ≤ σ^{0.34}, U_w = B(w,r_w). For a critical point z of h|_{∂B} with |h(z)| ≤ 6σ put r_z = (σ/|∂_s²h(z)|)^{1/2}σ^{−0.01} ≤ σ^{0.39}, U_z = B(z,r_z). By (H1), (H2) these discs are disjoint (distances ≥ σ^{0.31}, σ^{0.21}), and U_w ∩ ∂B = ∅.
 (T1) If x ∈ B∖∪U_w, |h(x)| ≤ 2σ, then |∇h(x)| ≥ cσ^{0.65}. Otherwise μ = |∇²h(x)| ≥ σ^{0.3} by (H1); if |∇h(x)| ≤ c(σμ)^{1/2}, Newton's method gives a critical point w with d(x,w) ≤ 2c(σ/μ)^{1/2} < r_w, |h(w)| ≤ 2σ+Cc²σ ≤ 6σ. In the same way |∂_sh| ≥ cσ^{0.6} at points of ∂B∖∪U_z with |h| ≤ 2σ.
 (T2) In U_w the quadratic part dominates on ∂U_w (μ_wr_w² = σ^{0.98} ≫ σ, λr_w³ ≪ μ_wr_w²). So f̂ has exactly one critical point w′ in U_w, a saddle, d(w,w′) ≤ 2σ/μ_w; {f̂ > 0}∩∂U_w consists of two arcs; {f̂ > 0}∩U_w is connected if f̂(w′) > 0 and has two components (one for each arc) if f̂(w′) < 0.
 (T3) In U_z we have |∂_νf̂| ≥ σ^{0.2}/2; so {f̂ = 0}∩U_z is a graph over the tangent, f̂|_{∂B∩U_z} has one critical point z′, and the topological type of the pair ({f̂>0}∩B̄∩U_z, {f̂>0}∩∂B∩U_z) depends only on h and on sgn f̂(z′).
 (T4) By (T1) zero is a regular value of h+sτ̂g (0 ≤ s ≤ 1) on K := B̄∖(∪U_w∪∪U_z) and on the pieces of ∂K; so an isotopy of K, preserving the pieces of ∂K, carries {h > 0}∩K onto {f̂ > 0}∩K.
 (T5) f̂(w′) = q_w+O(σ^{2.05}), q_w := h(w)+τ̂g(w)−(τ̂²/2)H_w^{−1}(∇g(w),∇g(w)) (displacement ≤ 2σ^{0.7}, cubic terms ≤ Cλσ^{2.1}); f̂(z′) = h(z)+τ̂g(z)+O(σ^{1.75}).
 Put ε_w := sgn q_w (w ∈ 𝒴), ε_z := sgn(h(z)+τ̂g(z)) (z ∈ 𝒵). Call w (z) *ambiguous* if |q_w| ≤ σ^{2.04} (|h(z)+τ̂g(z)| ≤ σ^{1.7}). If nothing is ambiguous, then ε_w = sgn f̂(w′), ε_z = sgn f̂(z′); for σ < |h(w)| ≤ 6σ the sign of f̂(w′) is that of h(w).
 *Conclusion.* If nothing is ambiguous, the components of {f̂>0}∩B̄, the fact which of them meet ∂B, and which component contains a given arc of {f̂>0}∩∂U_w are determined by h and the signs ε_w (w ∈ 𝒴), ε_z (z ∈ 𝒵). If x ∈ B(p,ρ−1) is a zero saddle of f, then |h(x)|,|∇h(x)| ≤ σ/3, so x = w′ for a w ∈ 𝒴.

**2.4 Percolation and sizes.** Let h₀,…,h_i be good, |∇^jg_l| ≤ λ, nothing ambiguous at level i. Work at level i (h = h_i etc.) and fix ε_z, z ∈ 𝒵. V := set of components of {f̂>0}∩B̄ in the (topological) configuration where every w ∈ 𝒴 is *closed*, i.e. has the sign −. The two arcs at w lie in vertices v₁(w), v₂(w) ∈ V. By (T2), (T4) the components of {f̂>0}∩B̄ are the clusters of the graph with vertex set V and edges v₁(w)v₂(w) for the *open* w (ε_w = +). "w touches C" means v₁(w) ∈ C or v₂(w) ∈ C.
For j ≤ i let N_j(C) := number of w̃ ∈ 𝒴_j such that C contains one of the two arcs of {f>0}∩∂U_{w̃}^{(j)} (discs of level j). At level i this is a function of the cluster C only, because the discs of level i do not meet ∂U_{w̃}^{(j)}, j < i: near ∂U_{w̃}^{(j)} we have |∇h_j| ≥ cσ_j^{0.65} at the points with |h_j| ≤ 2σ_j, and h_i is a perturbation of h_j of size Cσ_j in C³, whereas the discs of level i are centred at zero-near critical points of h_i and have much smaller radii. For j = i, N_i(C) is the number of w ∈ 𝒴_i touching C. Clearly Σ_CN_j(C) ≤ 2|𝒴_j|. Put
 φ_i(C) := 1{C meets ∂B, N_i(C) < k, N_j(C) ≥ k for all j < i}, s_i := φ₀+…+φ_i = 1{C meets ∂B, N_j(C) < k for some j ≤ i}.
Let x ∈ B(p,ρ−1) be a zero saddle of f, x = w′, and a, b the components of {f>0}∩B̄ containing its positive sectors: these are the clusters of v₁(w), v₂(w) when w is closed. For a functional φ of clusters put Δφ(x) = Δφ(w) := 1{a≠b}(φ(a)+φ(b)−φ(a∪b)), a∪b being the cluster after opening w.
 (2.1) Δs_i(x) ≥ 0: if s_i(a∪b) = 1, then a or b meets ∂B, and N_j(a), N_j(b) ≤ N_j(a∪b) < k for some j ≤ i.

**Proposition 2.2.** |∫_{B′}E_{ℚ_x}[Δφ_i(x)]dx| ≤ Cρ^{2−γ/2} for i = 0,…,I. (On the exceptional events Δφ_i is any number in [−1,2].)

**2.5 Proposition 2.2 implies Theorem 1.** Summation gives ∫_{B′}E_{ℚ_x}Δs_I(x)dx ≤ C(I+1)ρ^{2−γ/2}. Let x ∈ B′ and A_{2ρ}(x) hold. As B̄ ⊂ B(x,2ρ), a ≠ b. Both meet ∂B: if a ⊂ B, then the nodal line which leaves x along one side of the sector of a, with a on its left, stays in B and returns to x along the other side of this sector; on its right it is accompanied by {f<0}, so it joins the two negative sectors in {f<0}∩B, contrary to A_{2ρ}(x). If moreover |𝒴_I| < k, then all N_I < k, so s_I(a) = s_I(b) = s_I(a∪b) = 1 and Δs_I(x) = 1. Finally E_{ℚ_x}[|𝒴_I|; h_I good] ≤ 1+λ^C(ρ²σ_I+σ_I^{0.07}) ≤ ρ^{2γ} (two-point densities as in Lemma 2.1), so ℚ_x(|𝒴_I| ≥ k) ≤ Cρ^{−γ/2}. By (2.1) and Lemma 2.1 (good events for all I+1 levels)
 π₄(2ρ)|B′| ≤ C ρ^{2−γ/2}, i.e. π₄(R) ≤ CR^{−a} with a = γ/2 = 1/2000
for R ≥ C, on S_n for R ≤ κ₀n; for bounded R it is trivial. ∎ (Theorem 1, given Proposition 2.2.)

**2.6 Independent signs: the Aizenman–Kesten–Newman argument.** Fix i and an environment 𝓔_i with h₀,…,h_i good. Let ℙ be the law under which J_w := (g(w),∇g(w)) (w ∈ 𝒴) and g(z) (z ∈ 𝒵) are independent, each with its true marginal law. Let ϕ be the standard normal density, θ_w := ϕ(h(w)/τ̂), m_w := E_ℙε_w, β_w := 2θ_w/(1−m_w²).
 *β_w ≤ Cλ.* Let u = h(w)/τ̂ ≥ 0 (u ≤ 5λ); 1−m_w² = 4ℙ(ε_w=+)ℙ(ε_w=−). By (H1) the quadratic term of q_w/τ̂ is ≤ Cσ^{0.7} if |∇g(w)| ≤ 1; so ℙ(ε_w=−) ≥ cP(N(0,1) > u+Cσ^{0.7}) ≥ cϕ(u)/(1+u) and ℙ(ε_w=+) ≥ c. For u < 0 exchange the signs.

**Lemma 2.3.** Let φ be a function of the clusters with values in {0,1}, and let M̄ ≥ #{C: φ(C) = 1, C touched by some w ∈ 𝒴} for all configurations. Then |Σ_{w∈𝒴}θ_wE_ℙΔφ(w)| ≤ λ⁴(M̄|𝒴|)^{1/2}+negligible.
*Proof.* Condition on the ε_z. For a cluster C let S_C := Σ_{w touches C}β_w(ε_w−m_w), N(C) := #{w: w touches C}. Then
 Σ_Cφ(C)S_C = Σ_wβ_w(ε_w−m_w)n_w, n_w := Σ_{C touched by w}φ(C).
Given the other signs, n_w = n_w^+ if w is open, n_w^− if w is closed, and n_w^+−n_w^− = −Δφ(w) (if a = b, then n_w does not depend on ε_w). As E_ℙ[(ε_w−m_w)n_w | others] = ½(1−m_w²)(n_w^+−n_w^−), we get E_ℙΣ_Cφ(C)S_C = −Σ_wθ_wE_ℙΔφ(w).
Upper bound: for v ∈ V explore the cluster of v: as long as there is an unexplored w touching the known part of the cluster, take the first one (in a fixed order) and reveal ε_w. The sums of β_w(ε_w−m_w) over the revealed w form a martingale with increments ≤ Cλ, and at the end the revealed set is {w: w touches C(v)}. By Azuma's inequality for each number j ≤ |𝒴| of steps, and a union bound over j and over the starting points v₁(w), v₂(w) (w ∈ 𝒴), we have |S_C| ≤ λ³N(C)^{1/2} for all C touched by some w, up to negligible probability (|𝒴| ≤ ρ⁴, since by (H1) its points have distances ≥ σ^{0.31}). So |E_ℙΣφS| ≤ λ³E_ℙΣ_Cφ(C)N(C)^{1/2}+negl. ≤ λ³(M̄·2|𝒴|)^{1/2}+negl., because Σ_CN(C) ≤ 2|𝒴|. ∎

*Application to φ = φ_i.* For i ≥ 1, φ_i(C) = 1 implies N_{i−1}(C) ≥ k, so M̄ = 2|𝒴_{i−1}|/k. For i = 0, M̄ = 1+|𝒵|+#{zeros of h₀ on ∂B}, E M̄ ≤ Cρ. With E|𝒴_j| ≤ Cρ²σ_j and σ_{i−1}/(kσ_i) = ρ^{−2γ}, ρσ₀ ≥ ρ^{2γ}:
 (2.2) E[1{h₀,…,h_i good}·|Σ_{w∈𝒴_i}θ_wE_ℙΔφ_i(w)|] ≤ Cλ⁵ρ²τ_i·ρ^{−γ}.
(i ≥ 1: λ⁴(ρ⁴σ_{i−1}σ_i/k)^{1/2} = λ⁴ρ²σ_iρ^{−γ}; i = 0: λ⁴(ρ·ρ²σ₀)^{1/2} = λ⁴ρ²σ₀(ρσ₀)^{−1/2}.)
This is the only place where many saddles are used at once, and there the signs are independent by definition of ℙ.

**2.7 Local exploration from one saddle.** Environment as in 2.6. Let w ∈ 𝒴∖𝓑, w ∈ B′. *Closing the bad saddles:* let ε⁰ be the configuration ε with all w̃ ∈ 𝓑 and w itself closed; a₀, b₀ := clusters of v₁(w), v₂(w) in ε⁰. Exploration: reveal g(z) for all z ∈ 𝒵; then explore a₀ as in 2.6, revealing J_{w̃} only for w̃ ∈ 𝒴∖(𝓑∪{w}), and stop as soon as the known part of a₀ is touched by at least k elements of 𝒴 (this can be seen from h); then the same for b₀. Each revealed w̃ touches the known part; so at most m := 2k+|𝒵| ≤ 3ρ^{4γ} points are revealed. w is *flagged* if for a₀ or for b₀ the exploration ends with fewer than k touching elements of 𝒴 and one of these lies in 𝓑.
 (i) *If w is not flagged, the exploration determines Δφ_i(w).* If ≥ k elements touch a₀, then N_i(a) ≥ k and φ_i(a) = φ_i(a∪b) = 0. Otherwise a₀ is touched by no bad saddle, so a = a₀ is known completely, and with it all N_j(a), j ≤ i. Same for b.
 (ii) *Few flags:* Σ_{w∈𝒴∖𝓑}θ_wℙ(w flagged) ≤ Cλk|𝓑|. Indeed the flag of w is independent of ε_w and θ_w ≤ Cλℙ(ε_w = −) (see 2.6); so the sum is ≤ Cλ E_ℙ#{w: ε_w = −, w flagged}. If ε_w = −, a₀ and b₀ are clusters of the configuration "ε with 𝓑 closed"; each w̃ ∈ 𝓑 touches at most 2 of these, and a cluster touched by fewer than k elements of 𝒴 can flag fewer than k saddles. So the number is ≤ 2k|𝓑|.
 (iii) *Comparison of laws.* Let x ∈ U_w with d(x,w) ≤ Cσ/μ_w and j = (j₀,j′) with |j| ≤ λ. Under the true conditional law of g given J_x := (g(x),∇g(x)) = j, let the exploration reveal the values u₁,…,u_m at w₁,…,w_m. These points and x have mutual distances ≥ ½ρ^{0.05} ((H3), definition of 𝓑). The covariance matrix of (J_x,J_{w₁},…) is Σ+O, Σ block diagonal (independent marginals), |O_{ab}| ≤ Cρ^{−0.025} by (1.1). The set of points is a function of the outcomes, so the density of the outcomes with respect to ℙ is
 det(1+Σ^{−1}O)^{−1/2}exp(−½U^T((Σ+O)^{−1}−Σ^{−1})U)·(1+O(m²ρ^{−0.025})), U = (j,u₁,…,u_m).
For |u_l| ≤ λ it is 1+O(m²λ²ρ^{−0.025}) = 1+O(ρ^{−0.01}); outcomes with some |u_l| > λ are negligible for both laws.
 (iv) *Ambiguous points:* given J_x = j, the probability that some element of 𝒴∖{w} or 𝒵 is ambiguous is ≤ Cλ(|𝒴|σ^{1.04}+|𝒵|σ^{0.7}): for w̃ ∉ 𝓑 the conditional density of g(w̃) (given ∇g(w̃) too) is bounded, |q_{w̃}| ≤ σ^{2.04} is an interval of length ≤ Cσ^{1.04}λ for g(w̃). For w̃ ∈ 𝓑, d(w̃,w) > ρ^{0.05}, and the same holds.
 Together, for |j| ≤ λ:
 (2.3) |E_g[Δφ_i(x) | J_x = j]−E_ℙΔφ_i(w)| ≤ C(ρ^{−0.01}+ℙ(w flagged)+λ|𝒴|σ^{1.04}+λ|𝒵|σ^{0.7})+negligible.

**2.8 Proof of Proposition 2.2.** Let 𝓖 = {h₀,…,h_i good}. By Lemma 2.1 ℚ_x(𝓖^c) ≤ Cρ^{−γ/2} for x ∈ B′, so we may insert 1_𝓖. By (1.2) (given 𝓔_i), with f = √(1−τ²)f̂, f̂ = h+τ̂g, j(x) := −(h(x),∇h(x))/τ̂ and p₀ = density of (g(x),∇g(x)),
 c_*∫_{B′}E_{ℚ_x}[Δφ_i(x)1_𝓖]dx = (1−τ²)^{−1/2}E[1_𝓖∫_{B′}τ̂^{−3}p₀(j(x))E_g(|det(∇²h+τ̂∇²g)(x)|Δφ_i(x) | J_x = j(x))dx].
 - Points with |j(x)| > λ contribute a negligible amount (p₀ ≤ e^{−cλ²}, all other factors are O(ρ^C)). If |j(x)| ≤ λ, then x ∈ B(w,2σ/μ_w) for exactly one w ∈ 𝒴 (2.3), and det(∇²h+τ̂∇²g)(x) = (1+O(σ^{0.6}))det∇²h(x) up to a negligible event, because |det∇²h(x)| ≈ μ_w² and σ/μ_w ≤ σ^{0.7}.
 - On B(w,2σ/μ_w) the map x ↦ −∇h(x)/τ̂ is injective with Jacobian τ̂^{−2}|det∇²h(x)|, and h(x) = h(w)+O(σ^{1.7}) where |∇h(x)| ≤ σ. Hence ∫_{B(w,2σ/μ_w)}τ̂^{−3}p₀(j(x))|det∇²h(x)|dx = τ̂^{−1}θ_w(1+O(σ^{0.5}))+negligible.
So by (2.3) the inner integral is τ̂^{−1}Σ_{w∈𝒴}θ_wE_ℙΔφ_i(w) up to an error
 (C/τ)[ Σ_{w∈𝒴∖𝓑}θ_w(ρ^{−0.01}+ℙ(w flagged)+λ|𝒴|σ^{1.04}+λ|𝒵|σ^{0.7}+σ^{0.5})+|𝓑|+#(𝒴∖B(p,ρ−2ρ^{0.9})) ]+negligible.
 The main term is ≤ Cλ⁵ρ^{2−γ} in expectation, by (2.2). For the error we use 2.7(ii), |𝒵| ≤ ρ^{4γ} and Lemma 2.1(b); its expectation on 𝓖 is at most
 λ^C[ρ^{2−0.01}+ρ^{2+3γ−0.05}+(ρ²σ)²σ^{0.04}+ρ²σ·σ^{0.04}+ρ^{2+4γ}σ^{0.7}+ρ²σ^{0.5}+ρ^{1.9}] ≤ ρ^{2−0.005};
here (ρ²σ)²σ^{0.04} = ρ⁴σ^{2.04} ≤ λ^Cρ^{4−2.04(1−2γ)} ≤ ρ^{1.97}. So |∫_{B′}E_{ℚ_x}Δφ_i dx| ≤ Cρ^{2−γ/2}. ∎

This proves Proposition 2.2 and Theorem 1, for the plane (all R ≥ 1) and on the sphere (1 ≤ R ≤ n/10), with a = 1/2000.

*Remark.* Used about the field: Gaussian, stationary, smooth, |K| ≤ C(1+d)^{−1/2} with derivatives (any power would do), local non-degeneracy, trace ∇²h = O(h) at critical points. No positive correlation, no Russo–Seymour–Welsh theory. The idea of the many levels: at level τ_i a component with fewer than k active saddles is explored completely with ρ^{o(1)} nearly independent signs, although the ≈ ρ²τ_i ≫ ρ signs of level i (i small) are not jointly independent (the disc has only ≈ 2ρ degrees of freedom).

## 3. Theorem 3

Units as in 1.1; λ := log n; n ≥ n₀(ε); "negligible" = O(n^{−A}) for all A.

**3.1 Switching a saddle.** Let f ∈ H have singular zeros exactly at x and −x, non-degenerate saddles (recall f(−·) = (−1)^nf). K_x := K(x,·), K_x(x) = 1, K_x(−x) = (−1)^n. For small η > 0 put σ(x;f) := N(f+ηK_x)−N(f−ηK_x). If A_r(x) fails (r ≤ n), let s_r(x;f) := +1 if the positive sectors at x are joined in {f>0}∩B(x,r), −1 if the negative ones are joined in {f<0}∩B(x,r) (not both, by planarity); s_r := 0 if A_r(x) holds.
**Lemma 3.1.** σ(x;f) does not depend on small η, |σ| ≤ 2, and σ(x;f) = 2s_r(x;f) if s_r(x;f) ≠ 0, r ≤ n.
*Proof.* Let ρ₁,…,ρ₄ be the nodal rays at x in cyclic order, the negative sectors being (ρ₁ρ₂), (ρ₃ρ₄). Fix the resolution of the crossing at −x. The complement of a small disc at x is a disc, so the four ends are joined outside without crossings: ρ₁ρ₂ & ρ₃ρ₄, or ρ₂ρ₃ & ρ₄ρ₁. Raising f at x joins ρ₁ρ₂ and ρ₃ρ₄ at x, lowering joins ρ₂ρ₃ and ρ₄ρ₁. So the two resolutions at x give numbers of components that differ by exactly 1; same at −x; hence |σ| ≤ 2. If a path Γ ⊂ {f>0}∩B(x,r) joins the positive sectors, one negative sector, say (ρ₁ρ₂), lies inside the Jordan curve Γ∪{x}, in B(x,r) ∌ −x. The nodal arc starting with ρ₁ is trapped there and returns by ρ₂. So raising at x gives one component more than lowering, whatever happens at −x. At −x the same holds for (−1)^nf, which is raised there, since (−1)^nK_x(−x) = 1. So σ = 2. The other case: exchange signs. ∎

**3.2 Test variables.** h, g independent, f = √(1−t²)h+tg, 0 < t ≤ 1/2. Let a(y;h) be bounded by a polynomial in the values and derivatives of h, 𝒟 ⊂ S_n measurable, Ψ := ∫_𝒟 a(y;h)g(y)dy, Z(x;h) := ∫_𝒟 a(y;h)K(x,y)dy. EΨ = 0, E[Ψ²] = ∫∫_{𝒟×𝒟}E[a(y;h)a(y′;h)]K(y,y′)dydy′, and
 (3.1) Var N(f) ≥ (E[N(f)Ψ])²/E[Ψ²].
**Lemma 3.2.** For every open hemisphere 𝓗: E[N(f)Ψ] = tc_*∫_𝓗E_{ℚ_x}[σ(x;f)Z(x;h)]dx.
*Proof.* Fix h and put v := Z(·;h) ∈ H. By the Cameron–Martin formula E_g[N(f)Ψ] = (d/ds)|_{s=0}E_gN(f+stv), and s ↦ E_gN(f+stv) is smooth (N is bounded: N ≤ Cn²). For almost every g the function f_s = f+stv has, for s in a bounded interval, only finitely many instants with singular zeros; there it has one pair ±x of non-degenerate zero saddles, and v(x) ≠ 0: these pairs (x,s) are the solutions of the three equations f_s(x) = 0, ∇f_s(x) = 0 in (x,s) ∈ S_n×ℝ, their Jacobian at a solution is t v(x)det∇²f_s(x), and degenerate solutions have probability 0 (Bulinskaya's lemma). At such an instant N jumps by sgn v(x)·σ(x;f_s). The Kac–Rice formula for these three equations gives
 E_g[N(f_{s₁})−N(f₀)] = ∫₀^{s₁}ds∫_𝓗dx p_{(f_s,∇f_s)(x)|h}(0,0)E_g[|t v(x)det∇²f_s(x)|sgn v(x)σ(x;f_s) | h, f_s(x)=0, ∇f_s(x)=0].
(One point of each pair ±x lies in 𝓗.) Divide by s₁ → 0 and use (1.2). ∎

**3.3 The local functional.** Identify B(y,25) with B(0,25) ⊂ ℝ² by normal coordinates (a measurable orthonormal frame is fixed at each y). For u ∈ C³(B(0,25)) let T u(v) := u(v)−u(0)−∇u(0)·v. For η > 0 let u ∈ E^+_η if ∇²u(0) has a positive and a negative eigenvalue and there is a closed path Γ ⊂ B(0,20) from 0 to 0, leaving 0 in one positive sector of the form ∇²u(0) and returning in the other one, with Tu(v) ≥ η|v|² on Γ; u ∈ E^−_η if −u ∈ E^+_η. E^+_η ∩ E^−_{η′} = ∅ by planarity.
**Lemma 3.3.** There are absolute η, c₁, p₁ > 0 with P(h ∈ E^+_{2η}(y), |∇²h(y)| ≥ 2c₁ | h(y) = v₀, ∇h(y) = v′) ≥ p₁ for |v₀|,|v′| ≤ p₁, n ≥ n₀.
*Proof.* u₀ = sin(x₁/√2)sin(x₂/√2) is a wave, u₀ = x₁x₂/2+… at 0. With b = π√2 its positive cells (0,b)², (b,2b)×(−b,0), (0,b)×(−2b,−b), (−b,0)² meet successively at the corners (b,0), (b,−b), (0,−b). By 1.3 there is a wave w (finite sum of plane waves) with w(0) = 0, ∇w(0) = 0 and w > 0 at these three corners. For small δ > 0 the function u = u₀+δw is positive near the corners, so its positive sectors at 0 are joined around the cell (0,b)×(−b,0) by a path in B(0,3b) ⊂ B(0,20) on which u > 0 except at 0, and u ≥ c|v|² near 0. So u ∈ E^+_{4η} for some η > 0. As |Tu(v)−Tu′(v)| ≤ |v|²‖u−u′‖_{C²}, all u′ that are C²-close to u are in E^+_{2η}. The law of F given F(0) = 0, ∇F(0) = 0 charges every C²(B(0,25))-neighbourhood of u (the waves ∫φ(ω)e^{iω·x}dω, φ ∈ L², are dense in the finite sums of plane waves). By 1.2 the same holds for h on S_n and small v₀, v′. ∎
Choose A such that P(‖h‖_{C³(B(y,30))} > A | h(y) = v₀, ∇h(y) = v′) ≤ c₂p₁ (c₂ absolute, fixed in 3.7). Let z₁,…,z_m be a ζ-net of B(0,25)∖{0} and X_y := (h(y), ∇h(y), traceless part of ∇²h(y), h(y+z₁),…,h(y+z_m)); its covariance is non-degenerate (1.3). If ζ = ζ(A,η) is small, two functions with C³-norm ≤ A and the same data X differ by ≤ η in C²(B(0,21)) (interpolation), so if one is in E^±_{2η}, the other is in E^±_η. Let G(X) := ±1 if there is u with ‖u‖_{C³(B(0,25))} ≤ A and data X, and all such u belong to E^±_η; G := 0 otherwise. So P(|G(X_y)| = 1, |∇²h(y)| ≥ c₁ | h(y) = v₀, ∇h(y) = v′) ≥ p₁/2, and G(X_y) = ±1, ‖h‖_{C³(B(y,25))} ≤ A imply h ∈ E^±_η(y). Now A, m are absolute constants, and
 a₀(y;h) := t^{−2}1{|h(y)| ≤ t, |∇h(y)| ≤ t}1{|∇²h(y)| ≥ c₁}G(X_y), a := a₀−b, b := Π_{≤D}a₀,
Π_{≤D} = projection of L²(X_y) onto the polynomials of degree ≤ D in X_y; D is chosen in 3.7.
 (3.2) E|a₀(y)|^q ≤ C_qt^{3−2q}; ‖b(y)‖₂ ≤ C_Dtλ^D.
The second bound: ‖b‖₂² = E[a₀b] ≤ ‖a₀‖_{q′}‖b‖_q ≤ C t^{1−3/q}(q−1)^{D/2}‖b‖₂ (hypercontractivity, 1/q+1/q′ = 1); take q = 2+log(1/t).

**3.4 Decorrelation. Lemma 3.4.** Let X ∼ N(0,1_m) and X = Bα+(1−BB^T)^{1/2}X′ with α ∼ N(0,1_q), X′ ∼ N(0,1_m) independent of α (q arbitrary), ‖B‖_{HS} ≤ η₀ ≤ c. If a ∈ L²(N(0,1_m)) is orthogonal to all polynomials of degree ≤ D, then |E[a(X) | α]| ≤ C(|Bα|+η₀)^{D+1}‖a‖₂ for all α with |Bα| ≤ c. (c, C depend on m, D.)
*Proof.* For complex ζ let q_ζ be the density of N(ζBα, 1−ζ²BB^T) (continued analytically) divided by that of N(0,1_m). For |ζ| ≤ R := c′/(|Bα|+η₀) it is analytic in ζ and ‖q_ζ‖_{L²(N(0,1))} ≤ C. The coefficient of ζ^k in q_ζ(x) is a polynomial of degree ≤ k in x. So F(ζ) := ∫a q_ζ dN(0,1_m) is analytic, |F| ≤ C‖a‖₂ on |ζ| ≤ R, with a zero of order ≥ D+1 at 0; hence |F(1)| ≤ C‖a‖₂R^{−D−1}. ∎
(X_y is not normalized, but a fixed invertible matrix normalizes it.)

**3.5 Modes about a point.** For x ∈ S_n with polar coordinates (r,φ) around x let e_k(p) = R_{|k|}(r)·{√2 cos kφ (k>0), 1 (k=0), √2 sin|k|φ (k<0)}, |k| ≤ n, be the orthonormal basis of H adapted to x, Σ_ke_k(p)² = 1; f = Σξ_ke_k with ξ_k = ξ_k(f) i.i.d. N(0,1). R_k vanishes at x of order k; so f(x) = 0, ∇f(x) = 0 means ξ₀ = ξ_{±1} = 0, and ∇²f(x) is then given by ξ_{±2}.
**Lemma 3.5.** (a) Σ_{|k|≤Q}e_k(p)² ≤ C(Q/r)^{1/2} for 1 ≤ Q ≤ r = d(x,p) ≤ 1.7n; the same (r ≥ 2Q) for the derivatives of the e_k of order ≤ 2. (b) Σ_{|k|≥Q}e_k(p)² ≤ Ce^{−Q} if Q ≥ 10(r+2), r = d(x,p).
*Proof.* With p′ = rotation of p by the angle α about x: Σ_ke_k(p)²cos kα = K(p,p′) = P_n(1−2s(α)), s(α) = sin²(r/n)sin²(α/2).
(a) Let F(α) = Σ_{|k|≤2Q}(1−|k|/2Q)e^{ikα} ≤ min(2Q, C/(Qα²)), F ≥ 0. The sum is ≤ 2·(1/2π)∫_{−π}^πF(α)|P_n(1−2s(α))|dα. For |α| ≤ π/2 the distance d(p,p′) is ≥ cr|α| and ≤ 1.7n, so |P_n| ≤ C(1+r|α|)^{−1/2} and this part is ≤ C(Q/r)^{1/2}. For π/2 ≤ |α| ≤ π: F ≤ C/Q, and sin Θ(p,p′) ≥ c(r/n)(π−|α|), so |P_n| ≤ C(r(π−|α|))^{−1/2}; contribution ≤ CQ^{−1}r^{−1/2}. Derivatives: the vector (e_k)_{|k|≤Q} is a wave; elliptic estimate.
(b) P_n(1−2s) = Σ_j(−1)^j(n+j)!/((n−j)!(j!)²)s^j, so |P_n(1−2s)| ≤ Σ_j(n(n+1)|s|)^j/(j!)² ≤ exp(2(n(n+1)|s|)^{1/2}). Shift α to α+2i: |s| ≤ (r/n)²e²; so e_k²+e_{−k}² ≤ 2e^{−2|k|}exp(5.5r) ≤ Ce^{−1.4|k|} for |k| ≥ 10r. ∎
For r ≥ 1 put Q_r := 10(r+3), f^{[x,r]} := Σ_{|k|≤Q_r}ξ_ke_k. By (b) and Gaussian tails |f−f^{[x,r]}| ≤ e^{−2r} in C³(B(x,r+1)) up to probability ≤ C exp(−e^{r}). Put ŝ_r(x) := s_r(x;f^{[x,r]}), a function of (ξ_k)_{|k|≤Q_r}.
**Lemma 3.6.** For n^{θ₀} ≤ r ≤ n/10 (θ₀ > 0 fixed): 𝐏_x(σ(x;f) ≠ 2ŝ_r(x)) ≤ π₄(r/2)+negligible.
*Proof.* Under 𝐏_x the following fail only with negligible probability: |∇^jf| ≤ λ in B(x,r+1) (j ≤ 3); |∇²f(x)| ≥ e^{−r/40}; no p ∈ B(x,r) with d(x,p) ≥ e^{−r/20}, |f(p)| ≤ e^{−r/2}, |∇f(p)| ≤ e^{−r/4}. (For the last one: such a p gives a disc of radius ce^{−r/4}/λ with the double bounds; the densities are ≤ Cd^{−5} ≤ Ce^{r/4}; probability ≤ Cλ²r²e^{r/4}e^{−r/2}e^{−r/2}e^{r/2} = Cλ²r²e^{−r/4}.) f and f^{[x,r]} have the same 2-jet at x. So on B(x,r) the zero sets of f+s(f^{[x,r]}−f), 0 ≤ s ≤ 1, form an isotopy fixing x with displacements ≤ e^{−r/4}. If A_{r/2}(x) fails for f, a path in B(x,r/2) joining two sectors of the same sign is carried to such a path for f^{[x,r]} in B(x,r); so 2ŝ_r = 2s_{r/2}(x;f) = σ by Lemma 3.1. ∎

**3.6 Parameters.** ε ∈ (0,1), θ := ε/3, 𝐌 := max{Lπ₄(L): 1 ≤ L ≤ κ₀n}. c ≤ 𝐌 ≤ n (π₄(1) ≥ c by the local limit). t := n^{−θ}/𝐌, ℓ := n^{θ/8}, θ₂ := θ/20. p₀ ∈ S_n fixed, 𝓗 := B(p₀,πn/2), Y := maximal subset of B(p₀,n/10) with mutual distances ≥ ℓ, so |Y| ≥ cn²ℓ^{−2}; 𝒟 in 3.2 is ∪_{y₀∈Y}B(y₀,1). (Then d(x,y) ≤ 1.7n for x ∈ 𝓗 and all y used.) Z = Σ_{y₀∈Y}Z_{y₀}, Z_{y₀}(x;h) = ∫_{B(y₀,1)}a(y;h)K(x,y)dy. The degree D in 3.3 is ≥ 2400/θ.

**3.7 Second moment and main term. Lemma 3.7.** E[Ψ²] ≤ Ct|Y|.
*Proof.* y₀ ≠ y₀′: the cross-covariances of X_y and X_{y′} are ≤ Cℓ^{−1/2}; by Lemma 3.4 (α = normalized X_{y′}) and (3.2) |E[a(y)a(y′)]| ≤ C(λℓ^{−1/2})^{D+1}‖a‖₂²+negl. ≤ n^{−20}. y₀ = y₀′: terms with b are ≤ Ct²λ^{2D} by (3.2) and Hölder. For a₀a₀′ let N₃ := 1+‖h‖_{C³(B(y₀,3))}. The set {y′ ∈ B(y₀,1): |∇h(y′)| ≤ t, |h(y′)| ≤ t, |∇²h(y′)| ≥ c₁} is covered by CN₃² discs of radius c/N₃ on each of which ∇h is injective with Jacobian ≥ c; so its area is ≤ CN₃²t², ∫_{B(y₀,1)}|a₀(y′)|dy′ ≤ CN₃², and ∫∫E|a₀(y)a₀(y′)| ≤ C∫E[|a₀(y)|N₃²]dy ≤ Ct. ∎

**Lemma 3.8.** 𝓝(y₀) := c_*∫_{B(y₀,2)}E_{ℚ_x}[σ(x;f)Z_{y₀}(x;h)]dx ≥ c₀ > 0 (c₀ absolute, n ≥ n₀(ε)).
*Proof.* Given 0_x, X_y is Gaussian with smaller covariance than unconditionally, and b is a polynomial with coefficients ≤ Ctλ^D; so the part of b is O(tλ^C) = o(1). For a₀ we may assume ‖h‖_{C³}, ‖g‖_{C³} ≤ λ near y₀. Let a₀(y;h) ≠ 0 and let x be a zero saddle of f; then |∇h(y)| ≤ t, |h(x)|, |∇h(x)| ≤ 2tλ, so d(x,y) ≤ Ctλ ("near") or d(x,y) ≥ c/λ ("far"). *Far:* the density of (h,∇h)(y) given 0_x is ≤ Cλ⁵, so E_{ℚ_x}[|a₀(y)|1_far] ≤ λ^Ct. *Near:* if moreover ‖h‖_{C³(B(y,30))} ≤ A and G(X_y) = 1, then h ∈ E^+_η(y), and |f(x+v)−Th(v)| = |∫₀¹(1−s)(∇²f(x+sv)−∇²h(y+sv))(v,v)ds| ≤ C|v|²(A d(x,y)+tλ) = o(|v|²), so f(x+v) ≥ ½η|v|² on Γ: s₂₁(x;f) = 1 and σ(x;f) = 2 = 2G(X_y) (Lemma 3.1). Same for G = −1. So
 𝓝(y₀) ≥ (1−o(1))∫_{B(y₀,1)}dy c_*∫dx E_{ℚ_x}[1_near|a₀(y)|(2−4·1{‖h‖_{C³(B(y,30))} > A})]−o(1).
By (1.2), c_*∫E_{ℚ_x}[1_nearΦ(h)]dx = E[Φ(h)ν_y(h)], and, when a₀(y;h) ≠ 0, ν_y(h) = ∫_{near}p_{(f,∇f)(x)|h}(0,0)E(|det∇²f(x)| | h,0_x)dx = (1+o(1))t^{−1}ϕ(h(y*)/t), y* the critical point of h next to y, |h(y*)| ≤ 2t (the computation of 2.8). So c/t ≤ ν_y ≤ C/t. By 3.3, E|a₀(y)| ≥ ct^{−2}t³p₁ and E[|a₀(y)|; ‖h‖_{C³(B(y,30))} > A] ≤ Ct^{−2}t³c₂p₁. Hence 𝓝(y₀) ≥ cp₁−Cc₂p₁−o(1), and we fix c₂ small. ∎

**3.8 The remaining terms.** By Lemma 3.2, E[N(f)Ψ] = tΣ_{y₀}𝓝(y₀)+t c_*∫_𝓗E_{ℚ_x}[σ(x;f)Σ_{y₀: d(x,y₀)≥2}Z_{y₀}(x;h)]dx.
 (E1) *2 ≤ d(x,y₀) < ℓ/4.* For given x there is at most one such y₀. The density of (h,∇h)(y) given 0_x is bounded, so |E_{ℚ_x}[σZ_{y₀}]| ≤ λ^Ct. Integral over x: ≤ |Y|ℓ²λ^Ct ≤ |Y|n^{θ/4−θ}λ^C = o(|Y|).
 (E2) *L ≤ d(x,y₀) < 2L, L = 2^jℓ/4 ≤ 2n.* Let W_L(x) be the sum of these Z_{y₀}(x;h); it has ≤ C(L/ℓ)² terms. r := Ln^{−θ₂}; then n^{θ/20} ≤ r ≤ n/10, 1 ≤ r/2 ≤ κ₀n, Q_r ≤ L/4. Write σ = 2ŝ_r(x)+(σ−2ŝ_r(x)).
 *First part.* 0_x means ξ₀ = ξ_{±1} = 0 for the modes ξ_k = ξ_k(f) of f about x; ŝ_r(x) and det∇²f(x) are functions of α := (ξ_k)_{|k|≤Q_r}. The covariance of X_y(h) with α has, by Lemma 3.5(a), Hilbert–Schmidt norm ≤ η₀ := C(Q_r/L)^{1/4} ≤ Cn^{−θ₂/4}. Hence Lemma 3.4 gives |E[a(y;h) | α]| ≤ C(|Bα|+η₀)^{D+1}‖a‖₂, |Bα| ≤ λη₀ up to a negligible event (also given 0_x). As ‖a‖₂ ≤ Ct^{−1/2} and D ≥ 2400/θ: |E_{ℚ_x}[2ŝ_r(x)W_L(x)]| ≤ n^{−10}.
 *Second part.* By Cauchy–Schwarz and Lemma 3.6
 |E_{ℚ_x}[(σ−2ŝ_r)W_L]| ≤ 4(π₄(r/2)+negl.)^{1/2}(E_{ℚ_x}W_L²)^{1/2}.
 In E_{ℚ_x}W_L² = Σ∫∫K(x,y)K(x,y′)E_{ℚ_x}[a(y)a(y′)]dydy′ the terms with y₀ ≠ y₀′ are ≤ n^{−20} (Lemma 3.4 with α = normalized (X_{y′}(h), (ξ_k(f))_{|k|≤2}), cross-covariances ≤ Cℓ^{−1/2}); for y₀ = y₀′ we have |K|² ≤ C/L and ∫∫E_{ℚ_x}|a(y)a(y′)| ≤ Ct as in Lemma 3.7. So
 E_{ℚ_x}W_L² ≤ C(L/ℓ)²·L^{−1}·t+n^{−10} = CLt/ℓ²+n^{−10}.
 As L = 2n^{θ₂}·(r/2), L·π₄(r/2) ≤ 2n^{θ₂}𝐌, and 𝐌t = n^{−θ}, the second part is ≤ Cℓ^{−1}n^{(θ₂−θ)/2}+n^{−4}.
 Sum over the ≤ Cλ values of L, integral over 𝓗 (area ≤ Cn² ≤ Cℓ²|Y|): total (E2) ≤ C|Y|λℓn^{(θ₂−θ)/2}+o(|Y|) = C|Y|λn^{θ/8+θ/40−θ/2}+o(|Y|) = o(|Y|).
**3.9 Conclusion.** E[N(f)Ψ] ≥ ½c₀t|Y| for n ≥ n₀(ε). By (3.1) and Lemma 3.7
 Var N(f_n) ≥ (½c₀t|Y|)²/(Ct|Y|) = ct|Y| ≥ cn²ℓ^{−2}t = cn^{2−5θ/4}/𝐌 ≥ c_εn^{2−ε}/𝐌. ∎ (Theorem 3; any fixed κ₀ ∈ (0,1] is allowed.)

*Remark.* The gain compared with the known bound cn: the smooth (low-chaos) part of the test variable is removed; so for each saddle x only the variance Lt/ℓ² of the far part W_L enters, and it is multiplied by the probability π₄ that the sign of x is not decided locally.

## 4. The plane; Theorem 2

**Theorem 3′.** For every ε > 0 there are c_ε > 0, R₀(ε) with Var N(R;F) ≥ c_εR^{2−ε}/𝐌, 𝐌 := max{Lπ₄^F(L): 1 ≤ L ≤ R}, for R ≥ R₀(ε).
*Proof.* As in Section 3, with these changes. 𝔻 := B(0,R), λ := log R, t := R^{−θ}/𝐌, ℓ := R^{θ/8}, θ₂ := θ/20, θ := ε/3, Y := maximal ℓ-separated subset of B(0,R/2), |Y| ≥ cR²ℓ^{−2}.
 (1) N(R;f) ≤ CR²: a closed nodal curve in 𝔻 is the outer boundary of a nodal domain in 𝔻, whose first Dirichlet eigenvalue is 1, so its area is ≥ πj_{0,1}² (Faber–Krahn).
 (2) *Switching.* For a zero saddle x ∈ 𝔻 let σ_R(x;f) be the jump of N(R;·) when f is raised at x. The nodal rays at x end at x or on ∂𝔻; rays joined with each other are neighbours (planarity). If all four reach ∂𝔻, σ_R = 0; otherwise one resolution gives one closed curve more than the other: σ_R = ±1; and σ_R = s_r(x;f) if s_r(x;f) ≠ 0 and B(x,r) ⊂ 𝔻 (proof of Lemma 3.1).
 (3) *Tangencies.* N(R;f_s) also jumps (by 0, ±1) when f_s(z) = 0 = ∂_sf_s(z) for a z ∈ ∂𝔻. So Lemma 3.2 becomes
 E[N(R;f)Ψ] = tc_*∫_𝔻E_{ℚ_x}[σ_R(x;f)Z(x;h)]dx+t∫_{∂𝔻}O(E^∂_z|Z(z;h)|)dz,
 E^∂_z: law with f conditioned on f(z) = 0, ∂_sf(z) = 0 and weighted with |∂_s²f(z)|.
 (4) *Modes:* e_k = J_{|k|}(r)·(…), K(p,p′) = J₀(2r sin(α/2)); Lemma 3.5 holds with the same proof (|J₀(z)| ≤ e^{|z|}); Lemma 3.6 too (with s_{r/2}(x;f) instead of σ/2).
 (5) *Main term:* 𝓝(y₀) ≥ c₀ as in Lemma 3.8 (σ_R = G there). (E1) is unchanged.
 (6) *(E2):* let d_x := R−|x|, L ≤ 2R dyadic, r := min(LR^{−θ₂}, d_x). If r ≥ R^{θ/20}, the argument of 3.8 gives |E_{ℚ_x}[σ_RW_L]| ≤ C(π₄(r/2)Lt)^{1/2}/ℓ+R^{−4}.
 – If d_x ≥ LR^{−θ₂}, this is ≤ Cℓ^{−1}R^{(θ₂−θ)/2}+R^{−4}, as before.
 – If R^{θ/20} ≤ d ≤ d_x < 2d, d_x < LR^{−θ₂} (area ≤ CRd), then r = d_x, π₄(r/2) ≤ C𝐌/d, and the integral over these x is ≤ CRd(𝐌Lt/d)^{1/2}/ℓ ≤ CR²(𝐌t)^{1/2}/ℓ = CR^{2−θ/2}/ℓ.
 – If d_x < R^{θ/20} (area ≤ CR^{1+θ/20}), use (E_{ℚ_x}W_L²)^{1/2} ≤ C(Rt)^{1/2}/ℓ: total ≤ CR^{3/2+θ/20}t^{1/2}/ℓ.
 After summation over the dyadic L, d everything is ≤ Cλ²ℓ|Y|R^{(θ₂−θ)/2}+Cλ|Y|ℓR^{−1/2+θ/20}t^{1/2} = o(|Y|).
 (7) *Boundary term:* z has distance ≥ R/2 from all y₀, so (E^∂_zZ²)^{1/2} ≤ C(|Y|t/R)^{1/2}+R^{−4} (as in 3.8); total ≤ CR(Rt)^{1/2}/ℓ = o(|Y|).
 So Var N(R;F) ≥ (ct|Y|)²/(Ct|Y|) = ct|Y| ≥ cR^{2−5θ/4}/𝐌. ∎

**Theorem 2.** By Theorem 1, 𝐌 ≤ C max_{L≤n}L^{1−a} = Cn^{1−a} on the sphere and 𝐌 ≤ CR^{1−a} in the plane. Theorems 3 and 3′ with ε = a/2 give Var N(f_n) ≥ cn^{1+a/2} (n ≥ n₀) and Var N(R;F) ≥ cR^{1+a/2} (R ≥ R₀): Theorem 2 with κ = a/2 = 1/4000. ∎

## Appendix. Working log
**Step 1 (heuristic plan).** Notation: H = space of spherical harmonics with reproducing kernel K(x,y) = P_n, |K| ≲ (1+n|x−y|)^{−1/2}; lengths in units 1/n, L = n·distance.
(a) *Every saddle with the value 0 changes N by exactly ±1 on S²*: the nodal set near x is a cross with four ends; outside they are joined in pairs without crossings, (12)(34) or (14)(23); one resolution of the cross gives one loop more than the other. Let s(x) = ±1 be this sign. It is decided inside B(x,r) unless A_r(x) occurs. s(x;−f) = −s(x;f).
(b) *Lower bound by duality:* Var N ≥ (E[NΨ])²/E[Ψ²] with Ψ = δ(Z) (divergence), E[NΨ] = E⟨DN,Z⟩, DN = Σ_{saddles with value 0} s(x)δ(f(x))K_x. With Z = Σ_x s(x)ψ(f(x)/t)K_x (saddles with |f(x)| ≲ t): E⟨DN,Z⟩ ≈ n² (diagonal), E[Ψ²] ≈ n²/t + n²·Σ_y K(x,y)²·(correlation of signs or pivotality at distance L). As K² ~ 1/L and there are L dL points: n²∫ρ(L)dL.
 - ρ ≤ 1 gives t ~ 1/n and Var N ≥ cn (the known bound).
 - ρ ≈ π₄(L) gives t ~ n^{−ε}/max Lπ₄(L) and Var N ≥ n²t = Theorem 3.
(c) *Theorem 2 on S²* follows from Theorems 1 and 3 with κ < a.
(d) *To do:* make (b) rigorous (signs depend on the whole field; replace s by local versions; divergence of order k to kill the terms with K instead of K²); prove Theorem 1; the plane.
**Step 2 (why K² and not K; heuristic).** Var N ≥ E Var_g N(√(1−t²)h+tg), h, g independent copies. If two saddles x, y (distance L) are both near level 0 and each decides the sign of the other, then N = α+βε_x+γε_y+δε_xε_y, ε = sign of f at the saddle. The term δε_xε_y has mean 0 in the value of f at y; the correlation of the increments at x and y gives one factor K(x,y), the product with the local sign ŝ(x) a second one. So the error is n²·Σ_y K²·P(4 arms from x and from y to distance ~L) ≲ n² Σ_L Lπ₄(L). This explains the denominator in Theorem 3. A direct expansion in many saddles is combinatorially heavy; I look for a trick (choice of Ψ, or a second-order formula) that uses only pairs of saddles.
**Step 3 (a test functional that needs only PAIRS of saddles).** Take Ψ(h,g) = Σ_x ŝ(x;h)θ(h(x)/t)g(x), linear in g; the sum is over the saddles x of h, θ ≥ 0 an even bump, ŝ = LOCAL sign (radius L₀/n, value 0 if not decided there). With f = √(1−t²)h+tg:
 E[N(f)Ψ] = tΣ_{x,y}K(x,y)E[ŝ(x;h)θ(h(x)/t)s(y;f)δ(f(y))], E[Ψ²] = EΣ_{x,x′}ŝŝ′θθ′K(x,x′), and Var N ≥ E[N(f)Ψ]²/E[Ψ²].
- *Symmetry fact:* the first chaos of ŝ(x)θ(h(x)/t) (integrated over saddles at x) is invariant under rotations about x, so it is c·h(x) with c = E[ŝθ(h(x)/t)h(x)]; for s(y)δ(f(y)) the coefficient is 0. If c = 0, two local odd functionals at distance L have covariance O(K³) = O(L^{−3/2}), so E[Ψ²] ≤ Cn²t(1+t log n).
- Diagonal y = x: ≥ cn²t if L₀ is large (needs only π₄(L₀) small).
- Off the diagonal: n²t·t∫L^{1/2}corr(L)dL, corr ≲ L^{−3/2}+P(y has 4 arms to ~L and the disc B(x,L₀) is pivotal for s(y)). With π₄² this gives Var N ≥ n^{2−ε}/max L^{3/2}π₄(L)²: good only if π₄(L) ≲ L^{−1/2}. To reach L·π₄(L) one must use the oscillation of K (one more factor L^{−1/2}).
**Step 4 (KEY IDEA for Theorem 3; the pairs are enough).** Keep Ψ(h,g) = ⟨Z(h),g⟩, Z(h) = Σ_y ŝ(y;h)θ(h(y)/t)K_y, f = √(1−t²)h+tg.
 E[N(f)Ψ] = t·EΣ_{x: saddle of f, f(x)=0} σ(x;f)Z(h)(x). Diagonal: ≥ c n²t. Off-diagonal at dyadic distance L: W^{(L)}_x = Σ_{|y−x|~L} ŝ(y;h)θ(h(y)/t)K(x,y).
 - W^{(L)} is a sum of ~tL² terms of size L^{−1/2}: moments ‖W^{(L)}‖_q ≲ n^{ε}[(tL)^{1/2}+tL] (first term: "diagonal", second: smooth part).
 - Split the sign: s = s_{L/10} + (s−s_{L/10}); second part lives on the event A_{L/10}, probability π₄(L/10): Hölder with q large gives n^{ε}π₄(L)[(tL)^{1/2}+tL] ≤ n^{ε}(tLπ₄(L))^{1/2} if tLπ₄ ≤ 1.
 - s_r−s_{r/2}, r ≤ L/10 (measurable w.r.t. the disc of radius r, lives on A_{r/2}): only E[W^{(L)}|disc r] counts; the modes |m| ≲ r have size (r/L)^{1/2} at distance L and the first chaos is absent, so the size is ≲ t·L²·L^{−1/2}(r/L)^{3/2} with cancellation of the phases ≲ t·r. Contribution ≲ n^{ε}·t·rπ₄(r).
 Sum over dyadic r, L: error/main ≲ n^{2ε}(t·max Lπ₄(L))^{1/2} → 0 for t = n^{−5ε}/max Lπ₄(L). This is Theorem 3 with Var ≥ cn²t. 
 - Antipodes: f(−x) = (−1)^n f(x), so a perturbation in H switches x and −x together; N changes by σ(x) ∈ {−2,0,2}, and σ(x) = 2s_r(x) if the sign is decided in B(x,r), r < hemisphere. (Corrects (a) of Step 1.)
 TO DO: rigorous proofs of the moment bounds and of the estimate for E[W^{(L)}|disc r]. Then Theorem 1.
**Step 5 (Theorem 3 becomes short; skeleton of the proof).** Two simplifications of Step 4; the loss n^{−ε} in the statement pays for both.
 (1) *Sparse test set:* Y = ℓ-separated set (units 1/n), ℓ = n^{ε}, one point of each antipodal pair; Z(h) = Σ_{y∈Y} a(y;h)K_y, where a(y;·) uses only the saddles in the unit disc at y. So there are no clusters.
 (2) *No low chaoses:* a = a₀ − Π_{≤D}a₀, a₀(y;h) = Σ_{saddles y′∈B(y,1) of h^{[y]}} ŝ(y′)θ(h^{[y]}(y′)/t), h^{[y]} = part of h with the modes |m| ≤ M = log²n about y (b_m(y) are exactly i.i.d.). ‖Π_{≤D}a₀‖₂ ≤ C t log^{D/2}(1/t) (hypercontractivity), so nothing is lost in the main term.
 *Decorrelation:* the correlation matrix of (b_m(y))_{|m|≤M} and (a_k(x))_{|k|≤K} has entries d^n_{mk}(Θ), size ≤ C L^{−1/2}; HS-norm η ≤ C(MK/L)^{1/2}. A functional without chaoses ≤ D has conditional expectation ≤ η^{D+1}‖·‖₂. With K = L n^{−ε²} and D = D(ε) large everything of this type is ≤ n^{−100}.
 *Consequences:* E[Ψ²] = E‖Z‖² ≤ C t|Y|; for a zero saddle x of f: E_x|W^{(L)}|² ≤ C ℓ^{−2}tL (only the diagonal survives), E_x[ŝ_r(x)W^{(L)}] ≈ 0 for r = L n^{−ε²}, and |E_x[(σ−2ŝ_r)W^{(L)}]| ≤ C π₄(r/2)^{1/2}(tL)^{1/2}/ℓ by Cauchy–Schwarz. Sum over x (n²) and dyadic L; main term c t|Y| = c t n²/ℓ²; ratio ≲ ℓ n^{ε²}(t max Lπ₄)^{1/2} → 0 for t = n^{−10ε}/max Lπ₄(L). Hence Var N ≥ c t|Y| ≥ n^{2−12ε}/max Lπ₄(L).
 *Plane:* same with Y in the disc D_R; boundary tangencies (≲ R of them, each with an error (tR)^{1/2}) and saddles at distance d from ∂D_R (error Rd(π₄(d)tL)^{1/2}/ℓ, d ≤ L ≤ R) are harmless. So Var N(R;F) ≥ c_ε R^{2−ε}/max_{1≤L≤R} Lπ₄^F(L), and Theorem 2 (both parts) follows from Theorem 1.
 So the remaining problem is Theorem 1.
**Step 6 (Theorem 1: the L²-argument for monotone functionals; heuristic, partial).** Raising a zero saddle merges positive components: definite sign. Let X be a functional of f in B_R with DX = Σ_x c(x)δ(f(x))K_x, c ≥ 0 (or ≤ 0) for the saddles x of the bulk. Test with Z = Σ_{y∈bulk}θ(f(y)/t)K_y, t = R^{−1−3b}: Z(x) = 1+W_x at x, W_x small ((tR)^{1/2} = R^{−3b/2}), and sd δ(Z) ≈ R t^{−1/2}. Hence
   E Σ_x c(x)δ(f(x)) ≲ sd(X)·R^{3/2+}, i.e. P_x(x pivotal for X) ≲ sd(X)·R^{−1/2+}.
 (The analogue of "total influence ≤ √N" for monotone Boolean functions; no FKG, no RSW.) With X = min(k₀, number of positive components of {f>0}∩B_R meeting both B_{R/2} and ∂B_R): for x ∈ B_{R/4}
   P_x(A_{2R}(x) and at most k₀ crossing components) ≲ k₀R^{−1/2+Cb}.
 So a slow decay of π₄ is possible only if the annulus is crossed by ≥ R^{1/2−Cb} different components. MISSING: exclude so many arms (P ≤ R^{−c}), or find a monotone functional with Var ≤ R^{1−c} that sees every 4-arm saddle.
**Step 7 (Theorem 1: skeleton that seems complete — Aizenman–Kesten–Newman / Gandolfi–Grimmett–Russo argument with two noise levels).**
 Work in a disc B_ρ. f = √(1−t²)h+tg. Given h, only the signs ε_y of the saddles y with |h(y)| ≲ t·log ρ ("active") are random. For a positive component C of {f>0}∩B_ρ put S_C = Σ_{y active, y touches C}(ε_y−E ε_y). For the exploration of C the sum S_C is (almost) a stopped martingale, so |S_C| ≲ √|C|, |C| = number of active saddles touching C. If the two positive sectors at y lie in different components a ≠ b that both meet ∂B_ρ, then y is counted twice when closed and once when open; so for independent signs
   E Σ_{C meets ∂B_ρ} S_C = −½E Σ_y (1−m_y²)1_{A(y)},   hence   E#{active 4-arm saddles} ≲ E Σ_C |S_C| ≲ (E#C · V)^{1/2}, V = tρ².
 As #C ≤ Cρ this gives π₄ ≲ (tρ)^{−1/2}: we need t = ρ^{−1+c}, but the disc has only 2ρ degrees of freedom, so V > ρ signs are NOT independent. Way out: two levels.
 (B′) t′ = ρ^{−1+c}: only SMALL components (touching ≤ k₀ = ρ^{c+3c″} active saddles) are explored. The Gram matrix (K(y_i,y_j)) of ≤ k₀ points at mutual distance ≥ ρ^{c₃} is close to I, so the signs met in ONE exploration are almost independent. Gives: the 4-arm saddles with a small component, and the saddles whose opening makes a small boundary component large, have probability ≤ ρ^{−c/2+}.
 (A′) t = ρ^{−1−c″}: now the Gram matrix of ALL active saddles of B_ρ is close to I (trace method), everything can be explored; the number of LARGE components is ≤ 2V′/k₀ ≲ ρ^{1−3c″} ≪ V = ρ^{1−c″}. Gives: 4-arm saddles between two large components have probability ≤ ρ^{−c″/2+} + P(threshold events), and the threshold events are controlled by (B′).
 So π₄(ρ) ≤ ρ^{−a} with a small explicit a > 0. TO DO: details (boundary of the disc, degenerate saddles, passage from "|f(y)| ≲ t" to "f(y) = 0", bias).
**Step 8 (Theorem 1: final scheme, many levels; each exploration meets only ρ^{small} saddles).** Levels τ₀ = ρ^{−1+2c} > τ₁ = τ₀ρ^{−δ} > … > τ_I ≈ ρ^{−2+δ}. Take the stationary Ornstein–Uhlenbeck path of fields f_s, f = f₀, h_i = f_{s_i}, so f = √(1−τ_i²)h_i + τ_i g_i with g_i independent of h₀,…,h_i. 𝒴_i = saddles of h_i in B_ρ with |h_i| ≤ σ_i = 2τ_iλ, λ = log ρ. For a component C of {f>0}∩B_ρ: N_i(C) = number of y ∈ 𝒴_i touching C; s_i(C) = 1 if C meets ∂B_ρ and N_j(C) < k for some j ≤ i (k = ρ^{c₂}, c₂ = δ+2c). s_i is decreasing under merging, so D_i(x) = 1{a≠b}(s_i(a)+s_i(b)−s_i(a∪b)) ≥ 0 at a zero saddle x (a, b = components of the two positive sectors).
 - φ_i = s_i − s_{i−1} = 1{C meets ∂B_ρ, N_i<k, N_j ≥ k ∀j<i} is decided after ≤ 2k signs of level i. Number of C with φ_i = 1: ≤ 2|𝒴_{i−1}|/k (i ≥ 1), ≤ Cρ (i = 0).
 - Given h_i: compare g_i at the active saddles with an i.i.d. family (law ℙ). Under ℙ exact AKN identity with weights: |Σ_y φ_N(h_i(y)/τ_i) E_ℙ Δφ_i(y)| ≤ λ^C (#{φ_i=1}·|𝒴_i|)^{1/2}.
 - The exploration from y meets ≤ 4k saddles at mutual distances ≥ ρ^{c₃}: likelihood ratio true/ℙ = 1+O(ρ^{−c₉}). Saddles with a near neighbour ("bad") are kept closed; each spoils ≤ 4k others.
 - Result: |∫_{B_ρ}E_x[D_i − D_{i−1}]dx| ≤ ρ^{2−c₁₀}, same for D₀. As |𝒴_I| < k w.h.p., D_I(x) = 1 on A_{2ρ}(x). Hence π₄(2ρ) ≤ Cρ^{−c₁₀}.
 This uses only |K| ≤ C(1+|x−y|)^{−1/2} (no FKG, no RSW). Next: write all details (Parts I–IV).
**Step 9 (Theorem 3 and the plane: details decided).**
 - Units 1/n; Y = ℓ-separated set in a cap of radius n/10; Ψ = Σ_{y₀∈Y}∫_{B(y₀,1)} a(y;h)g(y)dy. a₀(y;h) = t^{−2}χ(h(y)/t)χ(|∇h(y)|/t)1{|∇²h(y)| ≥ c₁}G(X_y), X_y = finitely many values/derivatives of h near y, G ∈ {−1,0,1} = "loop sign readable from X_y for every function with C³-norm ≤ A". So all local data are FINITE-dimensional: correlations ≤ C d^{−1/2}. a = a₀ − Π_{≤D}a₀. E[Ψ²] ≤ Ct|Y|, main term ≥ c t|Y|.
 - Formula: E[N(f)Ψ] = t c_* ∫_{hemisphere} E_x[σ(x;f)Z(x;h)]dx, Z(x;h) = Σ∫aK(x,y)dy (Cameron–Martin + Kac–Rice in (x,s)).
 - Modes about x: Σ_{|k|≤K₀} e_k(p)² ≤ C(K₀/d(x,p))^{1/2} (Fejér kernel in the rotation angle + Bernstein's bound |P_n(cos θ)| ≤ (2/(πn sin θ))^{1/2}); the modes |k| ≥ 10r are ≤ e^{−|k|} in B(x,r) (power series of P_n). So ŝ_r (sign computed from the modes ≤ 10r) is decorrelated from a(y;h), d(x,y) = L ≥ r n^{θ₂}.
 - Existence of a decided saddle with positive probability: sin(x/√2)sin(y/√2)+δw, w > 0 at three corners of the grid, w = O(|x|²) at 0.
 - Plane: tangency points z ∈ ∂D_R give an error R(Rt)^{1/2}/ℓ; saddles at distance d from ∂D_R are treated with r = min(LR^{−θ₂}, d).
 PLAN OF THE TEXT: §1 preliminaries, §2 Theorem 1, §3 Theorem 3, §4 plane and Theorem 2.
