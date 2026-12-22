Curated by Paata Ivanisvili

# N076 (P067-Q6): the Jancovici–Lebowitz–Manificat law at the critical scale α = 1

Target `jlm-critical-scale`. Constructor A, Tuesday 22 December 2026 (Pacific time; started 22:04 PT on 21 December).

**Status: PROVED (awaiting hostile audit and blind reconstruction).** For every δ > 0 the limit L(1,δ) = lim r^{−1} log P{|n(r)−r²| > δr} exists; both one-sided limits exist and are equal to it. Its value is −2πI(δ/2π), where I is the rate function of a full large deviation principle, at speed T, for the flux Φ_T of (1/2π)∇U, U = log|F|−|z|²/2, through a straight segment of length T. I is convex, even, finite, continuous, strictly increasing on [0,∞), and it is the Legendre transform of p_1(θ) = lim T^{−1} log E e^{θΦ_T}. The function J(δ) = 2πI(δ/2π) = −L(1,δ) satisfies J(δ) ~ δ²/(2c_1) as δ → 0 and J(δ) = (2/3)δ³+O(δ log δ) as δ → ∞, so the case α = 1 matches both neighbouring regimes. Not claimed: a closed formula for I, differentiability of p_1, a rate of convergence. Together with the project's verified theorem for ½ < α < 1 and with the target `jlm-constants-2` (1 < α ≤ 2, under review) this answers the question of the sheet for the whole range ½ < α ≤ 2. The proof below does not use either of them, except that one estimate of `jlm-constants-2` is proved again in Section 9.

The proof is not the one that was planned (blocks of length (log r)² and the almost-independence lemmas of Nazarov, Sodin and Volberg). It uses instead an exact splitting of the Gaussian entire function into independent pieces, and one estimate for a boundary term.

---

## 1. Claims

> **Definitions.** ζ_0,ζ_1,… independent standard complex Gaussian variables (density π^{−1}e^{−|w|²}); F(z) = Σ_{k≥0}ζ_kz^k/√k!; n(r) = number of zeros of F in {|z|<r}; U(z) = log|F(z)|−|z|²/2; Φ_T = (1/2π)∫_0^T(∂U/∂y)(x+iy)|_{y=0}dx for T > 0; c_1 = ζ(3/2)/(4√π).
>
> **Theorem 1.** For every θ ∈ ℝ the limit p_1(θ) = lim_{T→∞}T^{−1}log E e^{θΦ_T} exists and is finite; p_1 is convex and even. As T → ∞, Φ_T/T satisfies the large deviation principle with speed T and good rate function I(x) = sup_θ(θx−p_1(θ)). I is finite on ℝ, convex, continuous, even, I(0) = 0, and strictly increasing on [0,∞).
>
> **Theorem 2.** As r → ∞, (n(r)−r²)/r satisfies the large deviation principle with speed r and good rate function J(x) = 2πI(x/2π). Hence for every δ > 0
>  lim r^{−1}log P{n(r)−r² > δr} = lim r^{−1}log P{n(r)−r² < −δr} = lim r^{−1}log P{|n(r)−r²| > δr} = −2πI(δ/2π),
> also with ≥, ≤ in place of >, <.
>
> **Theorem 3.** (a) J(δ)/δ² → 1/(2c_1) as δ → 0. (b) J(δ) = (2/3)δ³+O(δ log δ) as δ → ∞.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Lemmas 1–8, Propositions 9 and 10, Theorems 1, 2, 3 | [proved] |
| closed formula for I; smoothness of p_1; error terms | not claimed |

External facts used: the Gärtner–Ellis theorem; for Theorem 3(a) only, Var n(r) = (c_1+o(1))r (Forrester–Honner 1999; Nazarov–Sodin 2010); the covariance formula for log|·| of two Gaussian variables (Section 9; a weaker bound that needs no citation is also enough).

*Constants.* C, c > 0 are absolute constants whose value may change from line to line; numbered constants are absolute and fixed. "m large" means m ≥ m_0 with an absolute m_0. For a curve J and a continuous function f without zeros on J, Δ_J arg f is the increment of a continuous branch of arg f along J.

## 3. The splitting of the Gaussian entire function
Let K(z,w) = exp(zw̄−|z|²/2−|w|²/2), so |K(z,w)| = e^{−|z−w|²/2}, and e_k(z) = z^ke^{−|z|²/2}/√k!. Then K(z,w) = Σ_ke_k(z)ē_k(w) and π^{−1}∫e_kē_l dA = δ_{kl}.

Let W be a complex white noise on ℂ: φ ↦ W(φ), φ ∈ L²(ℂ,dA), is linear, the W(φ) are jointly Gaussian, centred, E W(φ)W(ψ)‾ = ∫φψ̄ dA, E W(φ)W(ψ) = 0. If Σ_1,Σ_2,… are disjoint Borel sets, the families {W(φ) : φ = 0 off Σ_j} are independent. For a Borel set Σ ⊂ ℂ put
 ζ_k^Σ = π^{−1/2}W(1_Σē_k), F_Σ(z) = Σ_{k≥0}ζ_k^Σz^k/√k!, F̂_Σ(z) = F_Σ(z)e^{−|z|²/2}.
As E|ζ_k^Σ|² ≤ 1, almost surely the series converges locally uniformly, and F_Σ is entire. The variables ζ_k^ℂ are independent standard complex Gaussian; so F_ℂ is a Gaussian entire function, and **from now on F := F_ℂ**. For fixed z, F̂_Σ(z) = π^{−1/2}W(1_ΣK(z,·)) almost surely. Therefore:
- (N1) F_{Σ∪Σ'} = F_Σ+F_{Σ'} for disjoint Σ, Σ', and F_Σ, F_{Σ'} are independent. F_Σ depends only on the noise in Σ, and not on null sets.
- (N2) E F̂_Σ(z)F̂_Σ(z')‾ = π^{−1}∫_ΣK(z,y)K(z',y)‾dA(y); in particular Var F̂_Σ(z) = π^{−1}∫_Σe^{−|z−y|²}dA(y) ≤ min{1, e^{−dist(z,Σ)²}}.
- (N3) For w ∈ ℂ let T_wf(z) = f(z+w)e^{−zw̄−|w|²/2}; then |T_wf(z)|e^{−|z|²/2} = |f(z+w)|e^{−|z+w|²/2}. The law of (T_wF_{Σ_1},T_wF_{Σ_2},…) is that of (F_{Σ_1−w},F_{Σ_2−w},…). For |ω| = 1 the law of (F_{Σ_j}(ω·))_j is that of (F_{ω̄Σ_j})_j. The law of (F_{Σ_j}(z̄)‾)_j is that of (F_{Σ̄_j})_j, where Σ̄ = {ȳ : y ∈ Σ}.

(N3) follows from K(z+w,y+w) = K(z,y)e^{i Im(zw̄)}e^{−i Im(yw̄)}, K(ωz,ωy) = K(z,y), K(z̄,ȳ) = K(z,y)‾ by comparing covariances; all families are jointly Gaussian, centred and circular.

**Cells.** We use two geometries.
(C) *Circle.* r ≥ 8 is fixed. For α < β ≤ α+2π: Σ = {ϱe^{iφ} : ϱ > 0, α < φ < β}, γ = {re^{iφ} : α ≤ φ ≤ β}, |γ| = r(β−α).
(L) *Line.* For −∞ ≤ a < b ≤ ∞: Σ = {a < Re y < b}, γ = {x ∈ ℝ : a ≤ x ≤ b}, |γ| = b−a.
A *cell* is a pair (Σ,γ) of one of these forms with |γ| ≥ 8. For β = α+2π the set Σ is ℂ minus a ray, F_Σ = F, and γ is the whole circle, with coinciding endpoints; for a = −∞, b = ∞ also F_Σ = F. "Arc distance" is distance along γ. Elementary facts:
- (G1) If z,z' ∈ γ have arc distance t (t ≤ πr in case (C)), then (2/π)t ≤ |z−z'| ≤ t.
- (G2) If z ∈ γ has arc distance ≥ t ≥ 0 from both endpoints of γ, then dist(z,ℂ∖Σ) ≥ t/π. In case (C): let a ≥ t/r be the smaller of the angles between z and the two boundary rays; t ≤ |γ|/2 ≤ πr. If a ≥ π/2 the distance is ≥ r ≥ t/π; if a < π/2 it is r sin a ≥ (2/π)ra ≥ (2/π)t. In case (L) it is ≥ t.
- (G3) For z ∈ γ the set Σ∩D(z,1) contains, up to a null set, a half disc of radius 1 centred at z. (One of the two parts of γ∖{z} has length ≥ 4, and D(z,1) lies in the sector |arg y−arg z| ≤ arcsin(1/r) ≤ π/(2r) < 4/r.)
- (G4) For every z ∈ γ there is w ∈ γ with |z−w| ≤ 4 and D(w,2) ⊂ Σ. (Take w at arc distance ≤ 4 from z and ≥ 4 from both endpoints; the argument for (G2) gives dist(w,ℂ∖Σ) ≥ min{r,8/π} > 2.)

## 4. Gaussian estimates
**Lemma 1.** Let Σ ⊂ ℂ be a Borel set.
(a) If v > 0 and Var F̂_Σ(z') ≤ v² for |z'−z| ≤ 2, then P{max_{|z'−z|≤1}|F̂_Σ(z')| ≥ t} ≤ 2e^{−c_0t²/v²} for t ≥ 0, c_0 = 1/(8e⁴).
(b) There are absolute s_0 ≥ 3 and C_1 such that if (Σ,γ) is a cell, z_1,…,z_n ∈ γ and |z_i−z_j| ≥ s_0|i−j| for all i,j, then (F̂_Σ(z_1),…,F̂_Σ(z_n)) has a density on ℂⁿ that is ≤ C_1ⁿ.
(c) If D(w,2) ⊂ Σ, then P{max_{|z−w|≤1}|F̂_Σ(z)| ≤ e^{−t}} ≤ exp(−ct²/log t) for t ≥ t_0.
(d) Let (Σ,γ) be a cell and J ⊂ γ an arc with |J| ≤ 1. Then P{min_J|F̂_Σ| < δ} ≤ Cδ^{3/4} for 0 < δ ≤ 1. In particular almost surely F_Σ has no zeros on γ.

*Proof.* (a) By (N3) let z = 0. For |z'| ≤ 1, |F̂_Σ(z')|² ≤ |F_Σ(z')|² ≤ π^{−1}∫_{D(z',1)}|F_Σ|²dA ≤ π^{−1}e⁴∫_{D(0,2)}|F̂_Σ|²dA, that is, M² := max_{|z'|≤1}|F̂_Σ(z')|² ≤ 4e⁴·(mean of |F̂_Σ|² over D(0,2)). By Jensen's inequality for exp, E exp(M²/(8e⁴v²)) ≤ sup_{|y|≤2}E exp(|F̂_Σ(y)|²/(2v²)) ≤ 2, since |F̂_Σ(y)|² is Var F̂_Σ(y) times an exponential variable of mean 1. Use Markov's inequality.
(b) Let a_1,…,a_n ∈ ℂ and let H_i ⊂ Σ be the half disc of (G3) at z_i; the H_i are disjoint. For y ∈ H_i and j ≠ i, |K(z_j,y)| ≤ exp(−(s_0|i−j|−1)²/2) ≤ q_{|i−j|}, q_k := e^{−(s_0−1)²k²/2}. As |x+x'|² ≥ ½|x|²−|x'|²,
 E|Σ_ia_iF̂_Σ(z_i)|² = π^{−1}∫_Σ|Σ_ja_jK(z_j,y)|²dA(y) ≥ Σ_iπ^{−1}∫_{H_i}[½|a_i|²e^{−1}−(Σ_{j≠i}q_{|i−j|}|a_j|)²]dA ≥ (1/4e)Σ|a_i|²−½(2Σ_{k≥1}q_k)²Σ|a_i|²,
by Young's inequality for convolutions. Choose s_0 with (2Σ_kq_k)² ≤ 1/(4e). Then the covariance matrix is ≥ 1/(8e), and the density is ≤ (8e/π)ⁿ.
(c) By (N3) let w = 0, D = D(0,2). By (N1) ζ_k^Σ = ζ_k^D+ζ_k^{Σ∖D}, with independent summands. The ζ_k^D are independent (the e_k are orthogonal on D) with variances v_k = (1/k!)∫_0^4x^ke^{−x}dx ≥ e^{−4}/(k+1)!. So, conditionally on the noise in Σ∖D, the density of (ζ_k^Σ)_{k<n} is ≤ Π_{k<n}(πv_k)^{−1}. If |F̂_Σ| ≤ e^{−t} on {|z| ≤ 1}, then |F_Σ| ≤ e^{1/2−t} there and Cauchy's inequalities give |ζ_k^Σ| ≤ √k! e^{1/2−t} for all k. Hence the probability is at most Π_{k<n}(k!e^{1−2t}/v_k) ≤ Π_{k<n}(k!(k+1)!e^{5−2t}) ≤ exp(n(2n log n+5−2t)). Take n = ⌊t/(4 log t)⌋: then 2n log n ≤ t/2, so for t ≥ 10 the exponent is ≤ n(5−(3/2)t) ≤ −nt; and nt ≥ t²/(5 log t) for large t.
(d) Let z be a point of J, f = T_zF_Σ, f̂ = fe^{−|·|²/2}, and L = max_{|x|≤1}|∇f̂(x)| (norm of the real differential of the map f̂ : ℝ² → ℂ). By Cauchy's inequality L ≤ C max_{|x|≤2}|f̂(x)|, so by (a) (cover {|x| ≤ 2} by finitely many unit discs; v = 1)
 (4.1) P{L ≥ t} ≤ Ce^{−ct²}, t ≥ 0.
Let N ⊂ J be a set of at most 2δ^{−5/4} points such that every point of J is within δ^{5/4} of N. If L ≤ δ^{−1/4} and min_J|F̂_Σ| < δ, then |F̂_Σ(x)| ≤ δ+δ^{5/4}δ^{−1/4} = 2δ for some x ∈ N (note |F̂_Σ(z+x)| = |f̂(x)|). By (b) with n = 1 the probability of this is ≤ 2δ^{−5/4}·C_1π(2δ)² = Cδ^{3/4}. With (4.1) for t = δ^{−1/4} the claim follows. Let δ → 0 for the last statement. ∎

**Lemma 2 (increments of the argument).** There is an absolute C_2 such that the following holds. Let (Σ,γ) be a cell, R ≥ 8, J ⊂ γ an arc of length ≤ R, w ∈ J, f = T_wF_Σ. Then for m ≥ C_2R²
 P{|Δ_{J−w}arg f| ≥ m} ≤ C_2 exp(−m²/(C_2 log m)).

*Proof.* Let f̂ = fe^{−|·|²/2}. By (G4) there is u, |u| ≤ 4, with D(w+u,2) ⊂ Σ. Let z_0 be a point of the closed disc D̄(u,1) at which |f̂| is maximal there; |z_0| ≤ 5. Then J−w ⊂ D̄(0,R) ⊂ D̄(z_0,2R). Put ϱ = 2R, M = max_{|z−z_0|≤4ϱ}log|f|, V = M−log|f(z_0)| ≥ 0. Let ξ_1,…,ξ_n be the zeros of f in D(z_0,3ϱ). By Jensen's formula in D(z_0,4ϱ), n log(4/3) ≤ V.
Let B_j be the Blaschke factor of D(z_0,3ϱ) with zero ξ_j, B_j(z) = 3ϱ(z−ξ_j)/(9ϱ²−(ξ_j−z_0)‾(z−z_0)), and g = f/ΠB_j. g has no zeros in D(z_0,3ϱ); by the maximum principle log|g| ≤ M there; log|g(z_0)| ≥ log|f(z_0)|. So H = M−log|g| is a non-negative harmonic function in D(z_0,3ϱ) with H(z_0) ≤ V. For |z−z_0| ≤ ϱ Harnack's inequality gives H(z) ≤ 2V, and |∇H(z)| ≤ 2H(z)/(2ϱ) ≤ 2V/ϱ. As |∇arg g| = |∇log|g||, |Δ_{J−w}arg g| ≤ R·2V/(2R) = V.
For each j, |Δ_{J−w}arg B_j| ≤ 3π. Indeed 9ϱ²−(ξ_j−z_0)‾(z−z_0) has positive real part for |z−z_0| ≤ ϱ, so its argument changes by less than π. And |Δ_Jarg(z−ξ)| ≤ 2π for every ξ ∉ J: this is clear for a segment; for an arc of {|z| = r} parametrized by z = re^{iφ} one has (d/dφ)arg(z−ξ) = Re(1−ξ/z)^{−1}, which is positive if |ξ| < r (and the increment over the whole circle is 2π) and equal to ½ if |ξ| = r, while for |ξ| > r the points z−ξ stay in a half plane.
Altogether |Δ_{J−w}arg f| ≤ 3πn+V ≤ 34V. Since |z| ≤ 8R+5 ≤ 9R for |z−z_0| ≤ 4ϱ,
 V ≤ 41R²+max_{|z|≤9R}log|f̂(z)|−max_{|z−u|≤1}log|f̂(z)|.
If |Δ_{J−w}arg f| ≥ m ≥ 2788R², then V−41R² ≥ m/34−m/68 = m/68, so max_{|z|≤9R}log|f̂| ≥ m/136 or max_{|z−u|≤1}log|f̂| ≤ −m/136. f̂ has the law of F̂_{Σ−w}. By Lemma 1(a) with v = 1 and a covering by CR² unit discs the first event has probability ≤ CR² exp(−c_0e^{m/68}) ≤ Ce^{−m²}. By Lemma 1(c) (D(u,2) ⊂ Σ−w) the second has probability ≤ exp(−cm²/log m) if m ≥ 136t_0; this holds for m ≥ 64C_2 if C_2 is large. ∎

## 5. The leak
**Lemma 3.** Let (Σ,γ), (Σ',γ') be cells of the same geometry (with the same r in case (C)), Σ' ⊂ Σ, |γ'| < ∞. Then D = Δ_{γ'}arg F_Σ−Δ_{γ'}arg F_{Σ'} satisfies
 P{|D| ≥ m} ≤ C_3 exp(−m^{1.1}/C_3) for all m ≥ 1.

The point is that C_3 depends neither on the length of γ' nor on r.

*Proof.* Cut γ' at its midpoint; D = D_1+D_2. Consider the half that starts at the endpoint e of γ'; let z(t), 0 ≤ t ≤ h = |γ'|/2, be its point at arc distance t from e. The other endpoint is at arc distance ≥ t from z(t), and h ≤ πr in case (C). Let G = F_Σ−F_{Σ'} = F_{Σ∖Σ'} and J_i = {z(t) : i ≤ t ≤ i+1, t ≤ h}, i = 0,1,…, i < h. By (G2) and (N2), for |z'−z(i)| ≤ 2: Var Ĝ(z') ≤ exp(−(i/π−2)_+²) ≤ e⁴e^{−2bi²}, b := 1/(4π²), since (x−2)_+² ≥ x²/2−4. Put
 δ_i = e^{−bi²/4}, A_i = {min_{J_i}|F̂_{Σ'}| < δ_i}, B_i = {max_{J_i}|Ĝ| > δ_i²}.
As J_i ⊂ D̄(z(i),1), Lemma 1(a) gives P(B_i) ≤ 2exp(−c_0δ_i⁴e^{−4}e^{2bi²}) = 2exp(−ce^{bi²}).
On J_i we have F_Σ/F_{Σ'} = 1+G/F_{Σ'}, and off A_i∪B_i |G/F_{Σ'}| ≤ δ_i < 1 on J_i for i ≥ 1; so the contribution of J_i to D_1 is at most 2arcsin δ_i ≤ πδ_i. Since T_z multiplies F_Σ and F_{Σ'} by the same factor, the contribution of an arc J ∋ z of γ' to D is always at most |Δ_{J−z}arg T_zF_Σ|+|Δ_{J−z}arg T_zF_{Σ'}|. We write X_i for this quantity with J = J_i, z = z(i).
Let m be large, i_0 = ⌈m^{0.45}⌉, k = ⌈m^{0.2}⌉, 𝓑 = {i : i_0 ≤ i < h, A_i∪B_i occurs}, and X_* the same quantity for J = {z(t) : t ≤ min(i_0,h)}, z = e. Then
 (5.1) |D_1| ≤ X_*+πΣ_{i≥1}δ_i+Σ_{i∈𝓑}X_i.
(i) *X_*.* Lemma 2 with R = max(8,i_0) applies at level m/8, because i_0² ≤ 4m^{0.9}: P{X_* ≥ m/4} ≤ C exp(−cm²/log m).
(ii) *Rare events.* Let L_i be the quantity L of the proof of Lemma 1(d) for Σ' and z = z(i). Let Ω_0 be the event that B_i or {L_i > δ_i^{−1/4}} occurs for some i ≥ i_0, or A_i occurs for some i ≥ m. By the bound for P(B_i), (4.1) and Lemma 1(d), P(Ω_0) ≤ Σ_{i≥i_0}(2exp(−ce^{bi²})+C exp(−ce^{bi²/8}))+Σ_{i≥m}Ce^{−3bi²/16} ≤ Ce^{−cm²}.
(iii) *Many small values.* Let s_1 = ⌈πs_0/2⌉+1. Let B ⊂ [i_0,m) be a set of k' indices in one residue class modulo s_1, and x_i ∈ J_i for i ∈ B. For i < j in B the arc distance of x_i and x_j is ≥ j−i−1 ≥ (j−i)(1−1/s_1), so by (G1) |x_i−x_j| ≥ (2/π)(j−i)(s_1−1)/s_1 ≥ s_0(j−i)/s_1. So Lemma 1(b) applies to the points x_i in their natural order. If L_i ≤ δ_i^{−1/4} and A_i occurs, then |F̂_{Σ'}(x)| ≤ 2δ_i for some x in a set N_i ⊂ J_i of ≤ 2δ_i^{−5/4} points (proof of Lemma 1(d)). Hence
 P(⋂_{i∈B}(A_i∩{L_i ≤ δ_i^{−1/4}})) ≤ Π_{i∈B}(2δ_i^{−5/4}·C_1π(2δ_i)²) = Π_{i∈B}Cδ_i^{3/4}.
If A_i∩{L_i ≤ δ_i^{−1/4}} occurs for at least k indices i ∈ [i_0,m), then k' = ⌈k/s_1⌉ of them lie in one residue class. So the probability of this is at most s_1(Σ_{i≥i_0}Cδ_i^{3/4})^{k'} ≤ s_1(C'e^{−ci_0²})^{k'} ≤ exp(−cm^{0.9}·m^{0.2}) = exp(−cm^{1.1}) for large m.
(iv) *Few small values.* Off the events of (ii) and (iii), 𝓑 ⊂ [i_0,m) and |𝓑| < k. If then Σ_{i∈𝓑}X_i ≥ m/4, some i < m has X_i ≥ m/(4k) ≥ m^{0.8}/8. By Lemma 2 with R = 8 this has probability ≤ m·C exp(−cm^{1.6}/log m).
As πΣδ_i ≤ m/4 for large m, (5.1) gives |D_1| < m off all these events, and P{|D_1| ≥ m} ≤ C exp(−cm^{1.1}) for m ≥ m_0. The same holds for D_2. Finally adjust the constant to cover 1 ≤ m ≤ 2m_0. ∎

**Corollary 4.** In the situation of Lemma 3, E(1+D²)e^{λ|D|} ≤ exp(C(1+λ)^{11}) for all λ ≥ 0.
*Proof.* E(1+D²)e^{λ|D|} ≤ 2e^λ+∫_1^∞(d/dm)[(1+m²)e^{λm}]C_3e^{−m^{1.1}/C_3}dm, and λm ≤ m^{1.1}/(2C_3)+Cλ^{11} by Young's inequality (the exponents 1.1 and 11 are conjugate). ∎

## 6. Decomposition into independent blocks
Let (Σ,γ) be a cell with |γ| < ∞, and let N ≥ 1 with |γ|/N ≥ 8. Cut γ into N arcs γ_1,…,γ_N of equal length, in their natural order; let (Σ_k,γ_k) be the corresponding cells (sectors or strips); they are disjoint and fill Σ up to a null set. Put
 𝓔 = (1/2π)[Δ_γarg F_Σ−Σ_{k=1}^NΔ_{γ_k}arg F_{Σ_k}].

**Lemma 5.** There is an absolute C_5 such that
(a) log E e^{λ|𝓔|} ≤ C_5(1+λ)^{11}N for λ ≥ 0, and Var 𝓔 ≤ C_5N;
(b) in the line geometry 𝓔 has a symmetric law and log E e^{λ𝓔} ≤ C_5λ²(1+|λ|)^9N for λ ∈ ℝ.

*Proof.* If N = 1, 𝓔 = 0. Let N ≥ 2 and 2^{n−1} < N ≤ 2^n. Consider the binary tree whose root is {1,…,N} and in which a node with M ≥ 2 elements is divided into its first ⌈M/2⌉ and its last ⌊M/2⌋ elements. A node of depth j has at most ⌈2^{−j}N⌉ elements, so nodes of depth n are singletons. A node ν corresponds to the cell (Σ_ν,γ_ν), the union of the cells of its elements. For a node ν with children ν',ν'' put
 E_ν = (1/2π)Σ_{μ∈{ν',ν''}}[Δ_{γ_μ}arg F_{Σ_ν}−Δ_{γ_μ}arg F_{Σ_μ}].
Then (1/2π)Δ_{γ_ν}arg F_{Σ_ν} = Σ_μ(1/2π)Δ_{γ_μ}arg F_{Σ_μ}+E_ν, and by induction 𝓔 = Σ_{j=0}^{n−1}Σ_{ν∈𝓝_j}E_ν, 𝓝_j the set of nodes of depth j with at least two elements; |𝓝_j| ≤ 2^j. *E_ν depends only on the white noise in Σ_ν; so for fixed j the variables E_ν, ν ∈ 𝓝_j, are independent.* By Corollary 4 (both children are cells) and the Cauchy–Schwarz inequality
 (6.1) log E e^{λ|E_ν|} ≤ C(1+λ)^{11}, E E_ν² ≤ C.
Let q_j = Q2^{(n−1−j)/20}, 0 ≤ j ≤ n−1, Q = Σ_{i=0}^{n−1}2^{−i/20} ∈ [1,C]; so Σ_j1/q_j = 1 and q_j ≥ 1. By Hölder's inequality and independence
 log E e^{λ|𝓔|} ≤ Σ_jq_j^{−1}Σ_{ν∈𝓝_j}log E e^{λq_j|E_ν|} ≤ Σ_j2^jq_j^{−1}C(1+λq_j)^{11} ≤ C(1+λ)^{11}Σ_j2^jq_j^{10} ≤ C(1+λ)^{11}Σ_{i≥0}2^{n−1−i}Q^{10}2^{i/2} ≤ C(1+λ)^{11}2^n,
and 2^n < 2N. By Minkowski's inequality and independence (Var 𝓔)^{1/2} ≤ Σ_j(Σ_{ν∈𝓝_j}Var E_ν)^{1/2} ≤ CΣ_j2^{j/2} ≤ C2^{n/2}.
(b) In the line geometry Σ̄_ν = Σ_ν. By (N3) replacing every F_Σ by F_Σ(z̄)‾ does not change the joint law; this changes the sign of every Δ_Jarg F_Σ, J ⊂ ℝ. So 𝓔 and all E_ν have symmetric laws. Hence E e^{λE_ν} = E cosh(λE_ν) ≤ 1+½λ²E E_ν²e^{|λE_ν|}, and with Corollary 4, log E e^{λE_ν} ≤ Cλ²(1+|λ|)^9 for all real λ (for |λ| ≤ 1 from this inequality, for |λ| ≥ 1 from (6.1)). Hölder's inequality as before gives log E e^{λ𝓔} ≤ Σ_j2^jq_j^{−1}Cλ²q_j²(1+|λ|q_j)^9 ≤ Cλ²(1+|λ|)^9Σ_j2^jq_j^{10}. ∎

**The two decompositions.** For ℓ ≥ 8 let S_ℓ = {0 < Re y < ℓ} and
 Φ_ℓ^S = −(1/2π)Δ_{[0,ℓ]}arg F_{S_ℓ}, g_ℓ(θ) = ℓ^{−1}log E e^{θΦ_ℓ^S}.
*Segment.* By the Cauchy–Riemann equations, and since ∂(|z|²/2)/∂y = 0 on ℝ, Φ_T = −(1/2π)Δ_{[0,T]}arg F. For T ≥ ℓ let N = ⌊T/ℓ⌋, and cut S_T into N strips of width T/N ∈ [ℓ,ℓ(1+1/N)]. Then
 (6.2) Φ_T = Σ_{k=1}^NΦ_{T,k}+𝓔_T, Φ_{T,k} independent copies of Φ^S_{T/N},
where 𝓔_T is the sum of −(1/2π)(Δ_{[0,T]}arg F−Δ_{[0,T]}arg F_{S_T}), to which Corollary 4 applies (Σ = ℂ, Σ' = S_T), and of −𝓔 for the cell S_T. The strips are translates of each other by real numbers w, and T_w with real w does not change arguments on ℝ; so the Φ_{T,k} are identically distributed. By Lemma 5 and the Cauchy–Schwarz inequality
 (6.3) log E e^{λ|𝓔_T|} ≤ C(1+λ)^{11}N (λ ≥ 0), log E e^{λ𝓔_T} ≤ Cλ²(1+|λ|)^9N (λ ∈ ℝ).
*Circle.* Almost surely F has no zeros on {|z| = r}, and n(r) = (1/2π)Δ_{|z|=r}arg F (counterclockwise). For r ≥ 8, r ≥ ℓ let N = ⌊2πr/ℓ⌋ and cut the circle, starting at the point r, into N arcs γ_k of length ℓ_r = 2πr/N; ℓ_r → ℓ as r → ∞. Then
 (6.4) n(r)−r² = Σ_{k=1}^NΦ_{r,k}+𝓔_r, Φ_{r,k} = (1/2π)(Δ_{γ_k}arg F_{Σ_k}−rℓ_r).
The Φ_{r,k} are independent, and identically distributed by rotation invariance (N3). By Lemma 5(a) with (Σ,γ) = (ℂ minus a ray, circle)
 (6.5) log E e^{λ|𝓔_r|} ≤ C(1+λ)^{11}N (λ ≥ 0), Var 𝓔_r ≤ CN.

**Lemma 6.** Let ℓ ≥ 8. (a) For all θ ∈ ℝ: E e^{θ|Φ_ℓ^S|} < ∞, lim_{r→∞}E e^{θΦ_{r,1}} = E e^{θΦ_ℓ^S}, and lim_{ℓ'→ℓ}E e^{θΦ^S_{ℓ'}} = E e^{θΦ_ℓ^S}. (b) Var Φ_{r,1} → Var Φ_ℓ^S as r → ∞. (c) Φ_ℓ^S has a symmetric law.
*Proof.* (c) is the reflection argument above.
*Uniform tails.* Let w be the midpoint of γ_1. For z+w = we^{iu}, |u| ≤ ℓ_r/2r, one has arg F_{Σ_1}(z+w) = arg T_wF_{Σ_1}(z)+Im(zw̄) and Im(zw̄) = r²sin u. So 2πΦ_{r,1} = Δ_{γ_1−w}arg T_wF_{Σ_1}+2r²sin(ℓ_r/2r)−rℓ_r, and the deterministic part is O(ℓ³/r). By Lemma 2 with R = 2ℓ, P{|Φ_{r,1}| ≥ m} ≤ C_ℓexp(−m²/(C_ℓlog m)) for m ≥ C_ℓ, uniformly in r ≥ r_ℓ. The same holds for Φ_{ℓ'}^S, ℓ' ∈ [8,2ℓ]. So e^{θ|Φ|} is uniformly integrable along these families, for every θ, and it suffices to prove convergence in distribution.
*Convergence.* By (N3) we may rotate and assume w = ir. Then T_wF_{Σ_1} has the law of F_Λ, Λ = Σ_1−ir. As r → ∞, 1_Λ → 1_S almost everywhere, S = {|Re y| < ℓ/2}, and γ_1−ir converges to [−ℓ/2,ℓ/2] in the C¹ sense, with the orientation from right to left. By (N1) F_Λ−F_S = F_{Λ∖S}−F_{S∖Λ}, and by (N2) and dominated convergence the variances of F̂_{Λ∖S}(z), F̂_{S∖Λ}(z) tend to 0 uniformly for |z| ≤ ℓ+2. By Lemma 1(a) F_Λ → F_S in probability, uniformly on {|z| ≤ ℓ}. By Lemma 1(d) F_S has almost surely no zeros on [−ℓ/2,ℓ/2]. So Δ_{γ_1−ir}arg F_Λ → −Δ_{[−ℓ/2,ℓ/2]}arg F_S in probability, and −(1/2π)Δ_{[−ℓ/2,ℓ/2]}arg F_S has the law of Φ_ℓ^S (translation by ℓ/2). The last limit in (a) is proved in the same way, and (b) follows from (a)'s uniform integrability. ∎

## 7. A lemma on large deviations without differentiability
**Lemma 7.** Let Z_t (t ≥ t_*) be real random variables and, for ℓ = 8,9,…, let Z_{t,ℓ} (t ≥ t_ℓ) be random variables on the same probability space, such that
(H1) for all ℓ and θ ∈ ℝ, Λ_ℓ(θ) = lim_{t→∞}t^{−1}log E e^{θtZ_{t,ℓ}} exists and is finite, and Λ_ℓ is differentiable on ℝ;
(H2) for every λ ≥ 0, ε_ℓ(λ) := limsup_{t→∞}t^{−1}log E e^{λt|Z_t−Z_{t,ℓ}|} → 0 as ℓ → ∞.
Then for every θ ∈ ℝ the limit Λ(θ) = lim_{t→∞}t^{−1}log E e^{θtZ_t} exists, is finite, and equals lim_ℓΛ_ℓ(θ). For every closed A, limsup t^{−1}log P{Z_t ∈ A} ≤ −inf_AΛ*. If Λ* is finite on ℝ, then (Z_t) satisfies the large deviation principle with speed t and good rate function Λ*.

*Proof.* Let Λ̄(θ), Λ̲(θ) be the upper and lower limits of t^{−1}log E e^{θtZ_t}, and p > 1, q = p/(p−1). Hölder's inequality gives
 (7.1) Λ̄(θ) ≤ p^{−1}Λ_ℓ(pθ)+q^{−1}ε_ℓ(q|θ|), Λ_ℓ(θ/p) ≤ p^{−1}Λ̲(θ)+q^{−1}ε_ℓ(q|θ|/p).
So Λ̄ and Λ̲ are finite. Let λ⁺ = limsup_ℓΛ_ℓ, λ⁻ = liminf_ℓΛ_ℓ. By (7.1) and (H2), λ⁺(θ/p) ≤ p^{−1}Λ̲(θ) and Λ̄(θ/p) ≤ p^{−1}λ⁻(θ) (replace θ by θ/p in the first inequality). Hence λ^± are finite (for λ⁻ from below use the second inequality). λ⁺ and Λ̄ are convex, as upper limits of convex functions, hence continuous. Let p ↓ 1: λ⁺ ≤ Λ̲ ≤ Λ̄ ≤ λ⁻ ≤ λ⁺. This proves the first claim.
The upper bound for closed sets is part (a) of the Gärtner–Ellis theorem (Dembo–Zeitouni, Theorem 2.3.6), which needs only the existence of Λ and 0 ∈ int{Λ < ∞}; Λ* is a good rate function because Λ is finite.
*Lower bound.* Let Λ* < ∞ on ℝ. *Claim:* limsup_ℓΛ_ℓ*(y) ≤ Λ*(y) for y ∈ ℝ. Let B = max(Λ*(y+1),Λ*(y−1)). As Λ(θ) ≥ θ(y±1)−B, we get yθ−Λ(θ) ≤ B−|θ|. Let Θ = B+2. For large ℓ, yθ−Λ_ℓ(θ) ≤ −1 at θ = ±Θ; this function of θ is concave and vanishes at 0, so it is negative for |θ| ≥ Θ. Hence Λ_ℓ*(y) = max_{|θ|≤Θ}(yθ−Λ_ℓ(θ)) → max_{|θ|≤Θ}(yθ−Λ(θ)) ≤ Λ*(y), because pointwise convergence of convex functions is uniform on compact sets.
Let G be open, y ∈ G, (y−2η,y+2η) ⊂ G. Then P{Z_t ∈ G} ≥ P{|Z_{t,ℓ}−y| < η}−P{|Z_t−Z_{t,ℓ}| ≥ η}. By (H1) and the Gärtner–Ellis theorem (Λ_ℓ is finite and differentiable on ℝ) the lower limit of t^{−1}log of the first probability is ≥ −Λ_ℓ*(y). By Markov's inequality the upper limit of t^{−1}log of the second is ≤ −λη+ε_ℓ(λ) for every λ ≥ 0. Fix λ = (Λ*(y)+2)/η; for all large ℓ, ε_ℓ(λ) ≤ ½ and Λ_ℓ*(y) ≤ Λ*(y)+½, so the second probability is negligible and liminf t^{−1}log P{Z_t ∈ G} ≥ −Λ_ℓ*(y). Let ℓ → ∞ and use the claim. (The Gärtner–Ellis theorem is stated for sequences; apply it along arbitrary sequences t_j → ∞.) ∎

## 8. Proof of Theorems 1 and 2
**(H1), (H2).** *Segment:* t = T, Z_T = Φ_T/T, Z_{T,ℓ} = T^{−1}Σ_kΦ_{T,k}. By (6.2) and Lemma 6(a), T^{−1}log E e^{θΣΦ_{T,k}} = (N/T)log E e^{θΦ^S_{T/N}} → ℓ^{−1}log E e^{θΦ_ℓ^S} = g_ℓ(θ), which is finite for all θ and therefore a real-analytic function. By (6.3) ε_ℓ(λ) ≤ C(1+λ)^{11}/ℓ → 0.
*Circle:* t = r, Z_r = (n(r)−r²)/r, Z_{r,ℓ} = r^{−1}Σ_kΦ_{r,k}. By (6.4) and Lemma 6(a) the limit in (H1) is 2πg_ℓ(θ), and by (6.5) ε_ℓ(λ) ≤ 2πC(1+λ)^{11}/ℓ → 0.
So by Lemma 7 the limits p_1(θ) = lim T^{−1}log E e^{θΦ_T} and lim r^{−1}log E e^{θ(n(r)−r²)} exist, are finite, and
 (8.1) p_1 = lim_ℓg_ℓ, lim_{r→∞}r^{−1}log E e^{θ(n(r)−r²)} = 2πp_1(θ).
The Legendre transform of 2πp_1 is J(x) = sup_θ(θx−2πp_1(θ)) = 2πI(x/2π).
**Finiteness of I.** By Proposition 10 below, for every δ ≥ δ_0, −∞ < liminf r^{−1}log P{n(r)−r² ≥ δr}, which by the upper bound of Lemma 7 is ≤ −inf_{x≥δ}J(x). So J is finite at some points of [δ,∞), for every δ. J is even, because p_1 is even (Φ_T has a symmetric law, by reflection). As J is convex, it is finite on ℝ; and so is I. Lemma 7 gives the two large deviation principles.
**Properties of I.** I is convex, even and finite, hence continuous. By symmetry E Φ_T = 0, so p_1 ≥ 0 by Jensen's inequality, and p_1(0) = 0; so I(0) = 0 ≤ I. By (6.2) with ℓ = 8, Hölder's inequality with p = q = 2, (6.3), and log E e^{2θΦ_8^S} = log E cosh(2θΦ_8^S) ≤ Cθ² for |θ| ≤ 1,
 (8.2) p_1(θ) ≤ Cθ² for |θ| ≤ 1.
So I(x) ≥ sup_{|θ|≤1}(θx−Cθ²) > 0 for x ≠ 0. A finite convex function with I(0) = 0 < I(x), x ≠ 0, is strictly increasing on [0,∞). **Theorem 1 is proved.**
**Theorem 2.** Let δ > 0. By continuity and monotonicity inf_{x>δ}J = inf_{x≥δ}J = J(δ), so the large deviation principle gives the limit −J(δ) for P{n(r)−r² > δr} and P{n(r)−r² ≥ δr}; since J is even, also for P{n(r)−r² < −δr} and P{n(r)−r² ≤ −δr}. The two-sided probability lies between the maximum and twice the maximum of the one-sided ones. **Theorem 2 is proved**, up to Proposition 10. ∎

## 9. Proof of Theorem 3
**(a) Small δ.** By (6.2), (6.3) and Hölder's inequality as in (7.1), for p > 1, q = p/(p−1), ℓ ≥ 8, |θ| ≤ 1/q:
 p_1(θ) ≤ p^{−1}g_ℓ(pθ)+Cqθ²/ℓ, g_ℓ(θ/p) ≤ p^{−1}p_1(θ)+Cqθ²/ℓ.
Let V_ℓ = ℓ^{−1}Var Φ_ℓ^S. As E Φ_ℓ^S = 0, g_ℓ(θ) = (½V_ℓ+o(1))θ² as θ → 0. So
 V_ℓ/(2p)−Cpq/ℓ ≤ liminf_{θ→0}p_1(θ)/θ² ≤ limsup_{θ→0}p_1(θ)/θ² ≤ ½pV_ℓ+Cq/ℓ.
Let ℓ → ∞, then p → 1: V_ℓ converges to a limit v (finite by (8.2)), and p_1(θ) = (½v+o(1))θ² as θ → 0.
*Value of v.* By (6.4), (6.5) and Minkowski's inequality |(Var n(r))^{1/2}−(N Var Φ_{r,1})^{1/2}| ≤ CN^{1/2}. Divide by √r and let r → ∞, using N/r → 2π/ℓ, Lemma 6(b) and Var n(r)/r → c_1: |√c_1−√(2πV_ℓ)| ≤ Cℓ^{−1/2}. Let ℓ → ∞: v = c_1/(2π) > 0.
*Legendre transform.* Let 0 < η < ½ and let θ_η > 0 be such that |p_1(θ)−½vθ²| ≤ ½ηvθ² for |θ| ≤ θ_η. By convexity and p_1(0) = 0, p_1(θ) ≥ (|θ|/θ_η)·½(1−η)vθ_η² for |θ| ≥ θ_η, so for |x| ≤ ½(1−η)vθ_η only |θ| ≤ θ_η matter in the supremum (the others give values ≤ 0), and I(x) ≤ x²/(2(1−η)v). With θ = x/v, I(x) ≥ x²/v−(1+η)x²/(2v) = (1−η)x²/(2v) for |x| ≤ vθ_η. Hence I(x) ~ x²/(2v) and J(δ) = 2πI(δ/2π) ~ δ²/(4πv) = δ²/(2c_1). ∎

**(b) Large δ, lower bound for J.** Notation: λ_k = e^{−r²}r^{2k}/k!, Σλ_k = 1, ψ(x) = x log x−x+1 (ψ(0) = 1), A_r = (1/2π)∫_0^{2π}U(re^{iφ})dφ. By Stirling's formula −log λ_k = r²ψ(k/r²)+½log(2πk)+O(1/k), k ≥ 1.

**Lemma 8** (from the target `jlm-constants-2`, with proof). Let s ≥ 1, M ∈ ℕ, W a set of M consecutive non-negative integers. Then P{A_r ≤ −s} ≤ e^{−2Ms+M}(1+2s)^MΠ_{k∈W}(Mλ_k)^{−1}.
*Proof.* Let G_j = F̂(re^{2πij/M}), 0 ≤ j < M, and 0 < τ < 2. A_r is the mean over φ of M^{−1}Σ_jlog|F̂(re^{i(φ+2πj/M)})|, so by convexity of exp and rotation invariance E e^{−τMA_r} ≤ E Π_j|G_j|^{−τ}. The covariance matrix Γ of (G_j) is circulant with diagonal entries 1 and eigenvalues MΣ_{k≡l(M)}λ_k, 0 ≤ l < M; W contains exactly one element of each residue class, so det Γ ≥ Π_{k∈W}(Mλ_k). Write |x|^{−τ} ≤ 1+|x|^{−τ}1_{|x|≤1} and expand over subsets S ⊂ {0,…,M−1}; the density of G_S is ≤ (π^{|S|}det Γ_S)^{−1}, det Γ ≤ det Γ_S (Fischer, Hadamard), and ∫_{|x|≤1}|x|^{−τ}dA = 2π/(2−τ). So E Π|G_j|^{−τ} ≤ (1+2/(2−τ))^M/det Γ. Take τ = 2−1/s and use Chebyshev's inequality. ∎

**Proposition 9.** There are δ_1 ≥ e and C such that limsup_{r→∞}r^{−1}log P{n(r) ≥ r²+δr} ≤ −(2/3)δ³+Cδ log δ for δ ≥ δ_1.
*Proof.* Let μ = r²+δr, ρ = √μ. If n(r) ≥ μ, then n(t) ≥ μ for r ≤ t ≤ ρ and Jensen's formula gives A_ρ−A_r = ∫_r^ρn(t)dt/t−½(ρ²−r²) ≥ μ log(ρ/r)−½(μ−r²) = ½r²ψ(μ/r²) =: s_0(r), and s_0(r) → δ²/4 as r → ∞. So {n(r) ≥ μ} ⊂ {A_ρ ≥ 2log δ}∪{A_r ≤ −s_0(r)+2log δ}.
*First event.* By Jensen's inequality 2A_ρ ≤ log Σ_kλ_k(ρ)|ζ_k|², λ_k(ρ) = e^{−ρ²}ρ^{2k}/k!, and max_kλ_k(ρ) ≤ 1/(2ρ) for large ρ (it is asymptotic to 1/(√(2π)ρ)). As −log(1−x) ≤ 2x on [0,½], E exp(ρΣλ_k(ρ)|ζ_k|²) = Π(1−ρλ_k(ρ))^{−1} ≤ e^{2ρ}. So P{A_ρ ≥ 2log δ} ≤ exp(2ρ−ρδ⁴), and ρ/r → 1.
*Second event.* Let s = δ²/4−3log δ ≥ 1 (δ ≥ δ_1); for large r the event is contained in {A_r ≤ −s}. Apply Lemma 8 with W = {k ≥ 0 : r²ψ(k/r²) ≤ 2s}. As ψ(1+x) = ½x²+O(x³), for fixed s and r → ∞, M = |W| = (4√s+o(1))r, Σ_{k∈W}(2s−r²ψ(k/r²)) = (1+o(1))r∫_{|y|≤2√s}(2s−½y²)dy = (16/3+o(1))s^{3/2}r, and ½log(2πk)−log M → log(√(2π)/(4√s)) < 0 uniformly for k ∈ W. So limsup r^{−1}log P{A_r ≤ −s} ≤ −(16/3)s^{3/2}+4√s(1+log(1+2s)). Finally (16/3)s^{3/2} = (2/3)δ³(1−12δ^{−2}log δ)^{3/2} ≥ (2/3)δ³−Cδ log δ, and δ⁴−2 ≥ (2/3)δ³ for δ ≥ δ_1. ∎

**Proposition 10.** There are δ_0 ≥ 2 and C such that liminf_{r→∞}r^{−1}log P{n(r) ≥ r²+δr} ≥ −(2/3)δ³−Cδ log δ for δ ≥ δ_0.
*Proof.* *The tilted law.* Let a ≥ 2, A = 4log a, m = ⌈r²+ar⌉. Let Q be the law under which the ζ_k are independent, ζ_k ~ N_ℂ(0,σ_k²), σ_k² = min{1,e^{−A}λ_m/λ_k} for k < m, σ_k = 1 for k ≥ m. As r → ∞, for k = r²+yr with y in a bounded set, log(λ_k/λ_m) = ½(a²−y²)+o(1) uniformly; and λ_k/λ_m < e^{−A−1} for k < r²−2(a+A+2)r if r is large, because λ_k increases for k < r². So the relative entropy satisfies
 r^{−1}H(Q|P) = r^{−1}Σ_{k<m}(σ_k²−1−log σ_k²) ≤ r^{−1}Σ_{k<m}(log(λ_k/λ_m)+A)_+ → ∫_{−∞}^a(½(a²−y²)+A)_+dy ≤ (2/3)(a²+2A)^{3/2}.
*Mean of n(t) under Q.* Let K_Q(t) = Σσ_k²t^{2k}/k!, μ_k(t) = σ_k²t^{2k}/(k!K_Q(t)), and N_Q(t) = Σkμ_k(t) = (t/2)(d/dt)log K_Q(t), a non-decreasing function of t. Let 0 < η ≤ 1. For k = r²+yr, (1−η/r)^{2k} = e^{−2ηr−η²−2ηy+o(1)}. So as r → ∞, (N_Q(r−η)−r²)/r → m_η := ∫ye^{−2ηy}ω(y)dy/∫e^{−2ηy}ω(y)dy, where ω(y) = e^{−y²/2} for y ≥ a and ω(y) = min{e^{−y²/2},e^{−A−a²/2}} for y < a. (The sums are dominated by Gaussian sums.) And m_η → m_0 as η → 0. With b = √(a²+2A), ω = e^{−A−a²/2} on [−b,a] and ω = e^{−y²/2} on (−∞,−b]; so
 ∫yω = e^{−a²/2}[1−(1+A)e^{−A}], ∫ω ≤ e^{−a²/2}[1/a+e^{−A}(a+b+1/b)].
Since e^{−A} = a^{−4}, m_0 ≥ a(1−Ca^{−2}) = a−C/a for a ≥ 2.
*Concentration.* Let A_t^F = (1/2π)∫log|F(te^{iφ})|dφ. By Jensen's formula and monotonicity of n, n(r) log(r/(r−η)) ≥ ∫_{r−η}^rn(t)dt/t = A_r^F−A_{r−η}^F. Under Q, E_QA_t^F = ½log K_Q(t)−γ/2, so E_Q(A_r^F−A_{r−η}^F) = ∫_{r−η}^rN_Q(t)dt/t ≥ N_Q(r−η)log(r/(r−η)). The correlation coefficient of F(te^{iφ}) and F(te^{iφ'}) under Q is κ_t(φ−φ') = Σ_kμ_k(t)e^{ik(φ−φ')}, and |Cov(log|X|,log|Y|)| = ¼Li_2(|κ|²) ≤ (π²/24)|κ|² for a circular Gaussian pair with correlation coefficient κ (Nazarov–Sodin, IMRN 2011, Lemma 2.2). So
 Var_QA_t^F ≤ (π²/24)(1/2π)∫|κ_t|²dφ = (π²/24)Σ_kμ_k(t)² ≤ max_kμ_k(t) ≤ C(a)/r for t ∈ {r−η,r} and large r.
For the last inequality note that μ_k(t)/μ_m(t) = (σ_k²λ_k/λ_m)(t/r)^{2(k−m)}. For m ≤ k ≤ m+r this ratio is ≥ c(a); so 1 = Σμ_k(t) ≥ c(a)rμ_m(t). And the ratio is ≤ C(a) for all k: for k ≥ m both factors are ≤ 1 (λ_k is decreasing for k ≥ r²); for k = r²+yr < m the first factor is ≤ C(a)e^{−y²/4}, since r²ψ(k/r²) ≥ ½y² for k ≤ r² and ½log(r²/k) ≤ ¼y²+C, and the second is (1−η/r)^{−2(m−k)} ≤ e^{4η(a+1+|y|)}. (With the Kolmogorov–Rozanov bound |Cov| ≤ C|κ| instead of the exact formula one gets Var_QA_t^F ≤ C(a)r^{−1/2}, which is also enough.) As log(r/(r−η)) ≥ η/r, Chebyshev's inequality gives Q{n(r) ≥ N_Q(r−η)−r^{0.9}} → 1 for fixed η, a.
*Conclusion.* Let δ ≥ δ_0 and a = δ+C'/δ with C' an absolute constant so large that a−C/a > δ. Choose η with m_η > δ. Then Q(E) → 1 for E = {n(r) ≥ r²+δr}. By the entropy inequality log P(E) ≥ log Q(E)−(H(Q|P)+e^{−1})/Q(E) (Jensen's inequality for Q(·|E)), liminf r^{−1}log P(E) ≥ −(2/3)(a²+8log a)^{3/2} ≥ −(2/3)δ³−Cδ log δ. ∎

**Theorem 3(b)** follows from Propositions 9 and 10 and Theorem 2. ∎ (Proposition 10 does not depend on Sections 5–8, so its use in Section 8 is not circular.)

## 10. Edge cases and sanity checks
1. *What replaces the plan.* The almost-independence lemma of Nazarov, Sodin and Volberg gives independent Gaussian entire functions near separated discs, with errors e^{−ρ²}; at speed r one would need gaps and blocks of bounded length, and then exceptional events of positive probability per block. Here the independent pieces F_{Σ_k} are not Gaussian entire functions but have exactly additive structure, F_Σ = ΣF_{Σ_k}, there are no gaps, and the error is a sum of boundary terms, organized in a tree so that the terms of one level are independent.
2. *Why the tree.* The boundary terms of all N blocks are dependent (each E_ν involves the noise in a long sector). Hölder's inequality between the ≈ log N levels with weights q_j growing geometrically towards the root costs only a constant, because level j has 2^j terms; it needs log E e^{λ|D|} to grow at most polynomially in λ, hence the superlinear exponent in Lemma 3. Any exponent > 1 in place of 1.1 would do.
3. *Tail exponent in Lemma 3.* One small value of |F_{Σ'}| at distance i from the end costs e^{−ci²} but contributes at most O(1) to D; this is why single events are not enough and part (iii) is needed.
4. *Consistency.* α ↑ 1: δ²/(2c_1) is the constant of the project's theorem for ½ < α < 1. α ↓ 1: (2/3)δ³ is the constant of `jlm-constants-2`. For the Ginibre process Fenzl and Lambert found the same picture with an explicit Legendre transform.
5. *Symmetry of J.* It is not visible for fixed r (an excess and a deficiency are different events) and comes from the reflection symmetry of the straight segment.
6. *The Gaussian tilts of Proposition 10 are not optimal for small δ:* minimizing the entropy among such tilts gives 2√π δ², larger than δ²/(2c_1) = 2√π δ²/ζ(3/2) by the factor ζ(3/2) = 2.612….
7. *r ≥ 8 and |γ| ≥ 8* are only used in (G3), (G4).
8. *Numerical check (evidence only; `code_A/mc_winding.py`).* Monte Carlo estimates of r^{−1}log E e^{θ(n(r)−r²)} from 40 000 to 200 000 samples of the winding number: at r = 10 the values for θ = ±0.5, ±1, ±1.5 are 0.0462/0.0459, 0.183/0.182, 0.410/0.402 (statistical errors 0.0003, 0.001, 0.007), and c_1θ²/2 = 0.0461, 0.1842, 0.4145; the values at r = 5, 20, 40 agree with these within about two standard errors for |θ| ≤ 0.5 (for |θ| = 1.5 and r ≥ 20 the sample is too small). This is consistent with the existence of the limit, with its symmetry in θ and with Theorem 3(a).

## 11. Match with the sheet
Verbatim question: "to show that for α ≤ 2 and for δ > 0 there exists the limit lim_{r→∞} log P{|n(r)−r²| > δr^α}/r^{φ(α)} and to find its value." The sheet lists α = 1 as open (existence and value). **Answered here for α = 1**: existence for every δ > 0, one-sided versions included, and the value −2πI(δ/2π) with I = p_1*, p_1(θ) = lim T^{−1}log E e^{θΦ_T}: a thermodynamic description, not a closed formula. The source quotes for comparison that no expression is known even for the one-component plasma at this scale. With ½ < α < 1 (verified) and 1 < α ≤ 2 (`jlm-constants-2`) the whole range ½ < α ≤ 2 is covered. *Stays open:* a closed formula for I; the endpoint α = ½ is the central limit theorem and is not a deviation regime.

## 12. Literature and novelty
*Read (22 December 2026):* F. Nazarov, M. Sodin, Proc. ICM 2010, vol. III, 1450–1484, arXiv:1003.4237, Section 1.4 ("The point α = 1 corresponds to the classical large deviations principle"; no theorem beyond the exponent). F. Nazarov, M. Sodin, A. Volberg, Comm. Math. Phys. 284 (2008) 833–865, arXiv:0707.3863 (exponents; their Lemmas 5, 10–12 are the model for the estimates of Section 4). S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268, Section 5 ("It seems that no such expression is known for a = 1", said of the one-component plasma). J. Buckley, N. Feldheim, *The winding of stationary Gaussian processes*, Probab. Theory Related Fields (2018), DOI 10.1007/s00440-017-0816-7, arXiv:1606.08208 (variance and central limit theorem for the increment of the argument; the process x ↦ F̂(x), x ∈ ℝ, is an example). R. Basu, A. Dembo, N. Feldheim, O. Zeitouni, *Exponential concentration for zeroes of stationary Gaussian processes*, IMRN 2020, no. 23, 9769–9796: P{|N[0,T]−αT| ≥ ηT} ≤ Ce^{−c(η)T} for real zeros; their Remark 1.5 recalls the large deviation principle for bounded continuous functionals of a discrete-time stationary Gaussian sequence (Baxter–Jain; Bryc–Dembo) and says that it "may be extended … by suitable approximations", which they do not carry out. J.-M. Azaïs, F. Dalmao, J. R. León, arXiv:2004.10333 (abstract; central limit theorem for winding numbers). B. Tsirelson, arXiv:1612.08396, Sections 1 and 2 (splittable processes, chain of Hölder inequalities).
*Searched:* arXiv abstracts for "Gaussian entire function" (22 items, all titles read, newest 16 October 2026), "random complex zeroes", "Gaussian analytic functions" with "zeros" (40 newest), "large deviation principle" with "zeros" and "Gaussian" (16), "disk counting statistics" (6), winding of Gaussian processes; two web searches. X. Zhu, F. Guo, arXiv:2610.34229 (October 2026) is a central limit theorem for another model. No large deviation principle for n(r), or for the increment of the argument of a Gaussian analytic function, was found. For determinantal processes the corresponding statements are known: M. Fenzl, G. Lambert, IMRN 2022, no. 10, 7420–7494, arXiv:2003.07776 (abstract read; for the Ginibre process with an explicit rate at this scale, as quoted in the project's paper).
*Verdict:* Theorems 1–3: NEW AS FAR AS WE CAN TELL. *Credit.* The statement was suggested by the project's paper on ½ < α < 1 (Section 6.3 there) and by lead 2 of the sweep. Coupling a stationary process with two independent halves, with control of the "leak", and iterating Hölder's inequality over doubled scales is Tsirelson's method for splittable processes (arXiv:1612.08396 and its sequels, for moderate deviations); there only a small exponential moment of the leak is assumed. The use of exponentially good approximations is standard. Lemma 2 follows the proof of Lemma 10 of Nazarov–Sodin–Volberg. Lemma 8 is due to the target `jlm-constants-2` (method of Sodin–Tsirelson and Nishry). New here: the exact splitting F = ΣF_{Σ_k} used together with a leak estimate that is uniform in the size of the cells and gives all exponential moments (Lemma 3), hence large deviations and not only moderate ones; the comparison with independent blocks (Lemma 5); the tilt in Proposition 10.

## 13. Steps an auditor should attack hardest
1. Lemma 3, parts (iii) and (iv): the joint small-value estimate, the choice of the exponents 0.45 and 0.2, and uniformity in |γ'| and r.
2. Lemma 5: independence of the E_ν of one level; the identity 𝓔 = ΣE_ν; the choice q_j.
3. Lemma 2: that the constant does not depend on the cell; the use of a point z_0 depending on f.
4. Lemma 6: the convergence of the law of a block of the circle to that of a strip, orientation and signs.
5. Lemma 7: that the lower bound holds although Λ may be non-differentiable.
6. Proposition 10: the limit of (N_Q(r−η)−r²)/r and the bound for Var_QA_t^F.

## 14. Proposed sheet text
```latex
\textbf{Theorem.} Let $U=\log|F|-\frac12|z|^2$ and let $\Phi_T=\frac1{2\pi}\int_0^T\partial_yU(x)\,dx$ be the flux of $\frac1{2\pi}\nabla U$ through
the segment $[0,T]$. The limit $p_1(\theta)=\lim_{T\to\infty}T^{-1}\log\mathbb E e^{\theta\Phi_T}$ exists for every real $\theta$, and with
$I(x)=\sup_\theta(\theta x-p_1(\theta))$,
\[
\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2>\delta r\}}r=\lim_{r\to\infty}\frac{\log\mathbb P\{n(r)-r^2<-\delta r\}}r
=L(1,\delta)=-2\pi I\Bigl(\frac\delta{2\pi}\Bigr)\qquad(\delta>0).
\]
$I$ is finite, convex, even and strictly increasing on $[0,\infty)$, and $J(\delta)=-L(1,\delta)$ satisfies $J(\delta)\sim\delta^2/(2c_1)$ as
$\delta\to0$ and $J(\delta)=\frac23\delta^3+O(\delta\log\delta)$ as $\delta\to\infty$.

\emph{Proof in brief.} Write $F=\sum_kF_{\Sigma_k}$, where $F_\Sigma$ is built from the white noise in $\Sigma$ and the $\Sigma_k$ are $N\asymp r/\ell$
equal sectors. The $F_{\Sigma_k}$ are independent. The increment of $\arg F$ along the circle equals the sum of the increments of $\arg F_{\Sigma_k}$ along
the arcs plus boundary terms. The boundary term that arises when a sector is cut in two has a tail $\exp(-cm^{1.1})$, uniformly in the sector, and
summing over a binary tree of sectors shows that the total error has exponential moments $\exp(C_\lambda r/\ell)$. So $n(r)-r^2$ is exponentially well
approximated by sums of independent identically distributed variables, whose laws tend to that of the flux through a segment of length $\ell$.
```

## 15. Errata after the audit (22 December 2026, added by the recorder)
The audited version of this file has the md5 b0cc41b67fbfa517b70432cca1d2078a. No statement and no proof is changed; no gap was found. The points below concern credits and wording (`audit_hostile_A.md`, Section 2) and are applied on the sheet N076.
1. (F1) *The splitting is not new.* Section 12 and the status paragraph present the exact splitting F = ΣF_{Σ_k} as new. It is due to B. Tsirelson: *Moderate deviations for random fields and random complex zeroes*, arXiv:0801.1050 (2008), Section 4 (the process on the line with covariance e^{−|s−t|²/2}) and Sections 6, 7 (the Gaussian entire function, the noise is cut into quadrants); again in *Linear response and moderate deviations: hierarchical approach. V*, arXiv:1909.03238 (2019), Theorem 5.25. The iteration of Hölder's inequality over doubled scales is also in the paper of 2008 (Section 1). He uses a small exponential moment of the leak and smooth test functions and obtains moderate deviations. New here: the leak of the argument along a curve (Lemma 3), uniform in the cell and with all exponential moments (Corollary 4), the comparison with independent blocks at a fixed θ (Lemma 5), and Theorems 1–3.
2. (F2) *Credits for the observable.* Increments of arg F along curves: J. Buckley, M. Sodin, J. Stat. Phys. 168 (2017), 300–330 (variance and asymptotic normality). The same quantity as electric flux: M. Sodin, A. Wennman, O. Yakir, J. Stat. Phys. 190 (2023), Paper No. 164. Variance of the winding number of a stationary Gaussian process: P. Le Doussal, Y. Etzioni, B. Horovitz, J. Stat. Mech. (2009) P07012; J. Buckley, N. Feldheim, Probab. Theory Related Fields 172 (2018), 583–614; it gives v = c_1/2π in Section 9(a) directly.
3. (F3) *Section 14 (sheet text).* The sheet says that p_1 is defined as a limit and that no closed formula is known; it describes Φ_T as the number of turns of the stationary Gaussian process F(x)e^{−x²/2}; and it states what "exponentially well approximated" means.
4. (F4) *Section 11.* "The whole range is covered" is meant for the powers r^α of the question. For general scales t_r the theorems of this file concern only t ≍ r.
5. *Prediction.* The formula of Theorem 2 and the two asymptotics of Theorem 3 were stated as a heuristic in `paper/jlm-constants` (Section "The case α = 1").
