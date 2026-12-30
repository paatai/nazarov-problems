Curated by Paata Ivanisvili

# Reflectionless measures for the (d−1)-dimensional Riesz transform with polynomial growth are flat (constructor Z, third text)

30 December 2026. Problems: Question 4.10 of Tolsa (ICM 2026) for n = d−1, measures with polynomial growth; N052(b), N051 in codimension one without the lower mass bound. The text uses constructor_Z2.md (cited as Z2), only its §1, Lemmas 1–3, Lemma 5 for ε = 0 and Proposition 6.
Tags: [proved] = complete proof in this file (with Z2); nothing here is audited yet.

## 0. Result and claim ledger

**Theorem X.** Let d ≥ 3, and let μ be a measure on ℝ^d with μ(B(x,r)) ≤ Cr^{d−1} for all x ∈ ℝ^d, r > 0 that is reflectionless for the (d−1)-dimensional Riesz transform. Then μ = 0 or μ = c𝓗^{d−1}|_L with a hyperplane L and c > 0.

*Before:* known if in addition μ(B(x,r)) ≥ cr^{d−1} on the support (paper/flat-reflectionless-measures, Theorem 1; cited as [Flat]). There the lower bound is used in every step. (For d = 2 the statement is elementary: with F as below, F² is, as a complex function, bounded and entire.)

| Claim | Status | Where |
|---|---|---|
| X1. Compactness; support points in the limit | [proved] | Lemmas 1, 2 |
| X2. 1-homogeneous solutions are flat | [proved] | Lemma 3 |
| X3. Exact identities for the tilt F_⊥ (2.7), (2.8), (2.9), (2.10) | [proved], (2.7), (2.9) also checked numerically | §2 |
| X4. Almost monotone Weiss energy at penalized minimum points of the potential on the support | [proved] | Lemma 4 |
| X5. Improvement of flatness without lower density | [proved] | Proposition 5 |
| X6. Regularity near planes | [proved], last part as in [Flat] | Lemma 7 |
| Theorem X | [proved] | §6 |

**Idea.** Let u be the potential, F = ∇u, |F| ≤ 1; then Δu = ω_dμ and F⊗F−½|F|²I is divergence free. The scheme of [Flat] needs an improvement of flatness. Flatness is measured here by the tilt ∫_{B_ρ(z)}|F_⊥|², F_⊥ = F−(F·e)e, which is insensitive to the jump of F across the support. The only danger in the compactness argument is that the tilt concentrates on the hyperplane (a rough support at very small scales). There is an exact identity: 2·tilt in B_ρ(z) + 2ω_d∫_{B_ρ(z)}(u−u(z))dμ + ρ^dW_z(ρ) + (a square) = an integral over ∂B_ρ(z) which is of higher order. Here W_z is the Weiss energy; W_z ≥ 0 if u(z) is the minimum of u on the support. In general one takes z as the minimum point of u(q)+η|q−p|² on the support, with η small compared with the tilt. The linear part of this penalty costs nothing, because it gives exactly a mean value of F over a ball around z. A second exact identity shows that z is close to p. So the tilt cannot concentrate.

## 1. The class 𝒰

d ≥ 3, k = d−1, K(v) = v|v|^{−d}, ω_d = |S^{d−1}|, B_ρ(z) = B(z,ρ), B_ρ = B_ρ(0), ν = outer unit normal, σ = surface measure. C, c > 0 depend only on d unless other parameters are named. A measure is nonnegative and finite on bounded sets.

**Definition.** 𝒰 is the set of all pairs (μ,u), where μ is a measure and u a real function on ℝ^d with |∇u| ≤ 1 a.e. (u Lipschitz) and, with F = ∇u and T = F⊗F−½|F|²I,

(1.1) Δu = ω_dμ, div T = 0 in 𝒟′(ℝ^d).

Σ = supp μ. (μ = 0 is allowed; then u is affine by Liouville's theorem.) From −∫F·∇ζ = ω_d∫ζdμ we get μ(B_ρ(x)) ≤ C_1ρ^k for all x, ρ. For z ∈ ℝ^d, ρ > 0 put u_{z,ρ}(x) = (u(z+ρx)−u(z))/ρ, μ_{z,ρ}(A) = ρ^{−k}μ(z+ρA); then (μ_{z,ρ},u_{z,ρ}) ∈ 𝒰.

**Lemma 1.** (a) Let μ ≠ 0 be reflectionless (s = d−1) with sup_{x,r}r^{−k}μ(B_r(x)) < ∞, let F_μ be its field (Z2, §1) and M = ess sup|F_μ|. Then 0 < M < ∞, and (μ/M,u) ∈ 𝒰 for a function u with ∇u = F_μ/M. (b) If (μ,u) ∈ 𝒰 and μ ≠ 0, then μ is reflectionless and ∇u is its field.

*Proof.* (a) Z2, Lemmas 1, 2 and 5(i) with ε = 0. (b) Let F̃ be the limit in Z2, §1, for some φ_0 with ∫φ_0dμ = 1. Then div F̃ = ω_dμ, curl F̃ = 0, and ⨍_{B_R}|F̃|dx ≤ C(1+log R)+C_μ for R ≥ 1: for x ∈ B_R the masses in B_{2R} give ∫_{B_{2R}}|x−y|^{−k}dμ(y), whose mean over B_R is ≤ C, the constant c_N restricted to these masses is O(log R), and the rest is O(1). So F−F̃ is a harmonic vector field with mean growth O(log R), hence a constant b. By the proof of Z2, Lemma 5(i), case ε = 0 (it uses only the growth of μ), 0 = ∫T:DX = −ω_d lim_δ∫X·F_δμ_δdx = −ω_d(⟨X·F̃⟩+b·∫Xdμ) for all X ∈ C_c^∞. So ⟨φF̃⟩ = −b∫φdμ; this vanishes if ∫φdμ = 0, and μ is reflectionless by Z2, (1.2). Then ⟨φF̃⟩ = 0 for all φ, and b = 0. ∎

**Lemma 2 (compactness).** Let (μ_j,u_j) ∈ 𝒰, Σ_j = supp μ_j, u_j(0) bounded. For a subsequence u_j → u locally uniformly, μ_j → μ weakly, ∇u_j → ∇u in L²_loc(ℝ^d), and (μ,u) ∈ 𝒰. If U is open and U∩Σ_j = ∅ for all j, then U∩supp μ = ∅ and ∇u_j → ∇u in C^∞_loc(U). If z_j ∈ Σ_j and z_j → z, then either z ∈ supp μ, or z ∉ supp μ and ∇u(z) = 0.

*Proof.* The first statement follows from Arzelà–Ascoli and μ_j(B_ρ(x)) ≤ C_1ρ^k. For a cut-off ζ the distributions Δ(ζu_j) are measures with bounded masses in a fixed ball that converge weakly; so ∇(ζu_j) = (ω_d^{−1}K)∗Δ(ζu_j) converges in L¹_loc, and, as |∇u_j| ≤ 1, in L²_loc. Hence (1.1) passes to the limit. In U the functions u_j are harmonic. For the last statement let z ∉ supp μ and b = ∇u(z) ≠ 0, τ = |b|/2. Lemma 3 of Z2 (no dust) holds with every τ ∈ (0,1] in place of ¼, with L, δ_0 depending on d and τ: in its proof replace ¼, 1/16, 1/8 by τ, τ/4, τ/2. Choose r > 0 with B(z,2Lr)∩supp μ = ∅ and |∇u−b| ≤ τ/2 on B(z,2r). Then μ_j(B(z_j,Lr)) → 0. By Lemma 1(b) the lemma applies to μ_j ≠ 0; so for large j the field F_j minus the field of the masses in B(z_j,3r) is < τ in modulus on B(z_j,r), while the latter field tends to 0 in L¹(B(z,r/2)). So |∇u| ≤ τ a.e. on B(z,r/2), a contradiction to |∇u| ≥ 3τ/2. ∎

## 2. Exact identities

Let (μ,u) ∈ 𝒰, z ∈ ℝ^d. Put v = x−z, ũ = u−u(z), and for ρ > 0

N_z(ρ) = ρ^{−d}∫_{B_ρ(z)}|F|²dx, y_z(ρ) = ρ^{−d−1}∫_{∂B_ρ(z)}ũ²dσ, W_z = N_z−y_z, M_z(ρ) = ω_d∫_{B_ρ(z)}ũ dμ, Y = F·ν−ũ/|v|, A_ρ(z) = ⨍_{B_ρ(z)}F dx.

So 0 ≤ N_z ≤ |B_1|, |W_z| ≤ C, |M_z(ρ)| ≤ Cρ^d. N_z, y_z are locally absolutely continuous on (0,∞). All statements about ∂B_ρ(z) are meant for a.e. ρ.

**Energy.** ½Δ(ũ²) = |F|²+ũω_dμ in 𝒟′. So ∫_{∂B_ρ}ũF·νdσ = ρ^dN_z(ρ)+M_z(ρ). As y_z(ρ) = ρ^{−2}∫_{S^{d−1}}ũ(z+ρω)²dω,

(2.1) y_z′ = (2/ρ)(W_z+ρ^{−d}M_z).

**Stress tensor.** div T = 0 with radial vector fields X = η(|v|)v gives (d−2)ρ^dN_z(ρ) = ρ∫_{∂B_ρ}(|F|²−2(F·ν)²)dσ, hence N_z′ = 2ρ^{−d}[∫_{∂B_ρ}(F·ν)²dσ−ρ^{d−1}N_z]. With (2.1) and the energy identity

(2.2) W_z′ = 2ρ^{−d}∫_{∂B_ρ(z)}Y²dσ+2ρ^{−d−1}M_z(ρ).

**Mean values and first moments.** Test Δu = ω_dμ with v_i(max(|v|,ρ_0)^{−d}−ρ^{−d})_+ and with v_i on B_ρ(z). As v_i|v|^{−d} and v_i are harmonic for v ≠ 0 and ∫_{∂B_ρ}uν_idσ = ∫_{B_ρ}∂_iu dx, we get for 0 < ρ_0 < ρ

(2.3) ∫_{B_ρ(z)}v[max(|v|,ρ_0)^{−d}−ρ^{−d}]dμ = A_ρ(z)−A_{ρ_0}(z), (2.4) ω_d∫_{B_ρ(z)}v dμ = ρ∫_{∂B_ρ(z)}νY dσ.

**The tilt.** Fix a unit vector e. Put h = v·e (the height over z), F_e = F·e, F_⊥ = F−F_ee; indices a, b, c denote components in an orthonormal basis of e^⊥, y ∈ e^⊥, and

T_ee = ½(F_e²−|F_⊥|²), P_bc = F_bF_c−|F_⊥|²δ_bc, ψ = ũ−hF_e.

Then |F|² = 2T_ee+2|F_⊥|², T_eb = F_eF_b, T_bc = P_bc−T_eeδ_bc, and div T = 0 reads

(2.5) ∂_hT_ee+∂_b(F_eF_b) = 0, ∂_h(F_eF_b)+∂_cP_bc−∂_bT_ee = 0; consequently (2.6) ΔT_ee = ∂_b∂_cP_bc.

**Key identity.** For every z, every unit vector e and a.e. ρ > 0

(2.7) 2∫_{B_ρ(z)}|F_⊥|²dx + 2M_z(ρ) + ρ^dW_z(ρ) + ρ^{−1}∫_{∂B_ρ(z)}ψ²dσ = ∫_{∂B_ρ(z)}[ρ|F_⊥|²ν_h²+2ψF_⊥·ν]dσ, ν_h = ν·e,

(2.8) N_z′(ρ) = 2ρ^{−d−1}{ρ∫_{∂B_ρ(z)}[(F_⊥·ν)²+|F_⊥|²ν_h²]dσ−2∫_{B_ρ(z)}|F_⊥|²dx}.

*Proof.* Let j(ρ) = ∫_{B_ρ(z)}T_eedx. Then (ρ^{−d}j)′ = ρ^{−d−1}∫_{B_ρ(z)}v·∇T_ee = ρ^{−d−1}⟨ΔT_ee,½(ρ²−|v|²)_+⟩ (mollify), and by (2.6) this is ρ^{−d−1}⟨P_bc,∂_b∂_c½(ρ²−|v|²)_+⟩ = ρ^{−d−1}{−∫_{B_ρ}tr P dx+ρ∫_{∂B_ρ}P_bcν_bν_cdσ}. Here tr P = −(k−1)|F_⊥|² and P_bcν_bν_c = (F_⊥·ν)²−|F_⊥|²(1−ν_h²). Since N_z = 2ρ^{−d}(j+∫_{B_ρ}|F_⊥|²) and k−1−d = −2, (2.8) follows. By (2.1), (2.2) N_z′ = W_z′+y_z′ = 2ρ^{−d}∫_{∂B_ρ}Y²dσ+4ρ^{−d−1}M_z+(2/ρ)W_z. Compare with (2.8) and multiply by ½ρ^{d+1}:

ρ^dW_z+2M_z+2∫_{B_ρ}|F_⊥|² = ρ∫_{∂B_ρ}[(F_⊥·ν)²+|F_⊥|²ν_h²−Y²]dσ.

On ∂B_ρ we have h = ρν_h and Y = F_⊥·ν+F_eν_h−ũ/ρ = F_⊥·ν−ψ/ρ. So ρ[(F_⊥·ν)²−Y²] = 2ψF_⊥·ν−ψ²/ρ. ∎

**Slope identity.** Let e_1 ⊥ e be a unit vector and let ξ ∈ C_c^∞(ℝ^d), as a function of v, be even in h. Put g_1(y,h) = ∫_{−∞}^hh′ξ(y,h′)dh′; then g_1 ∈ C_c^∞ and ∂_hg_1 = hξ. We have

(2.9) ω_d∫ũ∂_1ξ dμ = −∫ψF_1Δξ dx−2∫F_1F_⊥·∇_yξ dx+∫P_{1c}∂_cΔg_1dx−∫P_bc∂_1∂_b∂_cg_1dx.

*Proof.* The energy identity tested with ∂_1ξ and ∫T:D(ξe_1)dx = 0 give ω_d∫ũ∂_1ξdμ = ½∫ũ²∂_1Δξ−∫|F|²∂_1ξ = −∫ũF_1Δξ−2∫F_1F·∇ξ. Insert ũ = ψ+hF_e and hΔξ+2∂_hξ = Δ(hξ). The terms with F_eF_1 give −∫F_eF_1Δ(hξ) = −∫F_eF_1∂_hΔg_1, which by (2.5) and (2.6) is ⟨∂_1T_ee−∂_cP_{1c},Δg_1⟩ = −∫P_bc∂_1∂_b∂_cg_1+∫P_{1c}∂_cΔg_1. ∎

So every term on the right of (2.9) is of second order in the tilt, except the first one, which contains ψ.

**Slices.** Let χ ∈ C_c^∞(e^⊥), χ ≥ 0, and w(h) = ∫χ(y)[ψ²−h²|F_⊥|²](y,h)dy. For a.e. 0 < h_1 < h_2

(2.10) w(h_1) = w(h_2)+∫_{h_1<h<h_2}2h[2χ|F_⊥|²+ψF_⊥·∇χ]dx+2ω_d∫_{h_1<h≤h_2}hχũ dμ,

and the same holds for a.e. h_2 < h_1 < 0 with |h| in place of h.

*Proof.* Let s(h) = ∫χũ²dy, t(h) = 2∫χT_eedy. As s′ = 2∫χũF_edy, w = s−hs′+h²t. By (2.5) t′ = 2∫F_eF_⊥·∇χdy. By the energy identity s″ = 2∫χ|F|²dy+2∫ũF_⊥·∇χdy+2κ, where κ is the image of ω_dχũμ on ℝ_h; and 2∫χ|F|² = 2t+4∫χ|F_⊥|². So w′ = −hs″+2ht+h²t′ = −4h∫χ|F_⊥|²dy−2h∫ψF_⊥·∇χdy−2hκ. ∎

## 3. Homogeneous solutions and penalized minimum points

**Lemma 3.** Let (μ,u) ∈ 𝒰 with u(λx) = λu(x) for λ > 0. Then W_0 ≡ 0, and either μ = 0 and u(x) = b·x, or u(x) = m|x·e| with 0 < m ≤ 1, |e| = 1.

*Proof.* We have x·F = u a.e. Let ζ ∈ C_c^∞, F_δ = F∗ϖ_δ, u_δ = u∗ϖ_δ, μ_δ = μ∗ϖ_δ with a mollifier. For smooth functions div T[u_δ] = F_δΔu_δ, so ω_d∫ζx·F_δμ_δdx = −∫T[u_δ]:D(ζx)dx → −∫T:D(ζx)dx = 0. Since x·F_δ = (x·F)∗ϖ_δ+O(δ) = u_δ+O(δ) on supp ζ, it follows that ∫ζu dμ = 0. So u = 0 on Σ. The energy identity gives ρ^dN_0(ρ) = ∫_{∂B_ρ}uF·νdσ−ω_d∫_{B_ρ}u dμ = ρ^{−1}∫_{∂B_ρ}u²dσ, that is, W_0 ≡ 0.

If μ = 0, u is linear. Let μ ≠ 0 and z ∈ Σ. As u = 0 = u(z) on Σ, M_z ≡ 0, and W_z is nondecreasing by (2.2). For ρ → ∞ the functions u_{z,ρ} converge to u, so W_z(ρ) → W_0(1) = 0 (Lemma 2). As W_z is bounded, ∫_0^1t^{−d}∫_{∂B_t(z)}Y²dσdt < ∞; so there are ρ_i → 0 with ∫_{ρ_i/i}^{iρ_i}t^{−d}∫_{∂B_t(z)}Y²dσdt → 0, and for a subsequence u_{z,ρ_i} converges to a function u_0 with x·∇u_0 = u_0 a.e., which is 1-homogeneous. By the first part W_z(ρ_i) → 0. Hence W_z ≡ 0, and by (2.2) F(x)·(x−z) = u(x) for a.e. x. Subtract x·F = u: F·z = 0 a.e. for every z ∈ Σ. So u and μ are invariant under translations by the linear span S of Σ, and Σ = S. A nonzero translation invariant measure on S is c𝓗^{dim S}, and by μ(B_ρ) ≤ C_1ρ^k for small ρ, dim S ≥ k. If S = ℝ^d, then F = 0 and μ = 0. So S = e^⊥, and u is a function of t = x·e, linear for t > 0 and for t < 0: u = αt^++βt^−. By (1.1) T_ee = ½u′² is constant, so α² = β², and α+β > 0. Hence α = β =: m. ∎

**Penalized minimum points.** Let μ ≠ 0, p ∈ ℝ^d and η > 0. As u(q) ≥ u(p)−|q−p|, the function u(q)+η|q−p|² has a minimum on the closed set Σ. Let z be a minimum point. We call z *(η,p)-minimal* and put

(3.1) g(q) = u(q)+η|q−p|²−u(z)−η|z−p|² ≥ 0 (q ∈ Σ), so ũ(q) = g(q)−η[2(z−p)·v+|v|²], v = q−z.

**Lemma 4.** Let z ∈ Σ be (η,p)-minimal. Then for all ρ > 0

(3.2) M_z(ρ) ≥ ω_d∫_{B_ρ(z)}g dμ−2η|z−p|ρ|∫_{∂B_ρ(z)}νY dσ|−Cηρ^{d+1}, (3.3) W_z(ρ) ≥ −Cη(|z−p||A_ρ(z)|+ρ).

*Proof.* (3.2) follows from (3.1), (2.4) and ∫_{B_ρ(z)}|v|²dμ ≤ Cρ^{k+2}. For 0 < ρ_0 < ρ integrate (2.2): since 2∫_{ρ_0}^ρt^{−d−1}M_z(t)dt = (2ω_d/d)∫_{B_ρ(z)}ũ[max(|v|,ρ_0)^{−d}−ρ^{−d}]dμ, (3.1), (2.3) and ∫_{B_ρ(z)}|v|^{2−d}dμ ≤ Cρ give

W_z(ρ)−W_z(ρ_0) ≥ 2∫_{ρ_0}^ρt^{−d}∫_{∂B_t(z)}Y²dσdt−Cη[|z−p|(|A_ρ(z)|+|A_{ρ_0}(z)|)+ρ].

As |W_z| ≤ C and |A| ≤ 1, the integral of t^{−d}∫_{∂B_t}Y²dσ over (0,ρ) is finite. As in the proof of Lemma 3 there are ρ_i → 0 such that (μ,u)_{z,ρ_i} converges to a pair (μ_0,u_0) ∈ 𝒰 with a 1-homogeneous u_0, and W_z(ρ_i) → 0 by Lemma 3. Moreover A_{ρ_i}(z) → ⨍_{B_1}∇u_0dx. This is 0 if u_0 = m|x·e|. If u_0 = b·x and μ_0 = 0, then b = 0 by the last statement of Lemma 2, since 0 ∈ supp μ_{z,ρ_i} for all i. Put ρ_0 = ρ_i and let i → ∞. ∎

(The linear part of the penalty is multiplied by the vector ∫v|v|^{−d}dμ over an annulus, which is a difference of mean values of F; there is no logarithm.)

## 4. Improvement of flatness

For z ∈ ℝ^d, ρ > 0 let

Ex(z,ρ) = min_{|e|=1}ρ^{−d}∫_{B_ρ(z)}(|F|²−(F·e)²)dx, 𝓔(z,ρ) = sup_{R≥ρ}(ρ/R)^{1/2}Ex(z,R).

Both are at most |B_1|. The minimum is attained; if e is optimal, then the integrand is |F_⊥|², and ∫_{B_ρ(z)}F_eF_⊥dx = 0.

**Proposition 5.** For every a_0 > 0 there is ε_0 = ε_0(d,a_0) > 0 such that for (μ,u) ∈ 𝒰, z ∈ Σ and ρ > 0: if N_z(ρ) ≥ a_0 and 𝓔(z,ρ) ≤ ε_0, then Ex(z,s) ≤ ½𝓔(z,ρ) for ρ/4 ≤ s ≤ ρ.

*Proof.* Suppose that this is false. After translations, dilations and rotations there are (μ_j,u_j) ∈ 𝒰 with 0 ∈ Σ_j = supp μ_j, u_j(0) = 0, N_0(1) ≥ a_0 (for u_j), ε_j² := 𝓔_j(0,1) → 0, Ex_j(0,s_j) > ½ε_j² for some s_j ∈ [¼,1], and with one vector e that is optimal for Ex_j(0,1) for all j. In this proof x = (y,h) with h = x·e, F_⊥, F_e refer to e, and C may depend on a_0. We pass to subsequences without mention. We show

(4.1) ∫_{B_1}|F_{j,⊥}|²dx = o(ε_j²).

This is a contradiction to Ex_j(0,s_j) > ½ε_j².

**Step 0 (growth).** For all R ≥ 1

(4.2) ∫_{B_R}|F_{j,⊥}|²dx ≤ Cε_j²R^{d+1/2}, |N_0(R)−N_0(1)| ≤ Cε_j²R^{1/2}.

The second statement follows from the first one by (2.8) and integration by parts. For the first one let e_i be optimal for Ex_j(0,2^i), e_0 = e, e_i·e_{i+1} ≥ 0. For unit vectors e′, e″ we have |F|²(1−(e′·e″)²) ≤ 2(|F|²−(F·e′)²)+2(|F|²−(F·e″)²). If N_0(2^i) ≥ a_0/2, integrate this over B_{2^i}: |e_i−e_{i+1}|² ≤ C ε_j²2^{i/2}. As long as this holds for all smaller i, |e_i−e| ≤ Cε_j2^{i/4} and (4.2) follows for R ≤ 2^{i+1}; so N_0(2^{i+1}) ≥ a_0−Cε_j²2^{i/2} ≥ a_0/2 if ε_j²2^{i/2} ≤ c. So (4.2) holds for ε_j²R^{1/2} ≤ c. For larger R it is trivial, because |F| ≤ 1.

**Step 1 (first order).** Let N_0(1) → a²|B_1|, a > 0. Then

(4.3) u_j → a|h| locally uniformly, F_j → a sgn(h)e in L²_loc, ω_dμ_j → 2a𝓗^k|_{h=0}, and every compact subset of {h ≠ 0} is disjoint from Σ_j for large j.

Indeed, a limit u from Lemma 2 satisfies F_⊥ = 0. So u is a function of h, convex, and T_ee = ½u′² is constant by (2.5). Hence u′ = ±a, and u is affine or u = a|h−b|+const. As a > 0, Lemma 2 gives 0 ∈ supp μ, so u = a|h|. If points z_j ∈ Σ_j converge to z with h(z) ≠ 0, then ∇u(z) = 0 by Lemma 2, which is false.

*Claim: there are a_j → a and constants b_j^± such that, uniformly on compact subsets of {h ≠ 0},*

(4.4) F_{j,⊥} = o(ε_j), F_{j,e} = sgn(h)a_j+o(ε_j), u_j = a_j|h|+b_j^{sgn h}+o(ε_j).

Let f_j = sgn(h)F_{j,⊥}/ε_j. By (4.2) f_j is bounded in L²_loc(ℝ^d); by (4.3) it is harmonic on compact subsets of {h ≠ 0} for large j. So f_j → f weakly in L²_loc(ℝ^d) and in C^∞_loc({h ≠ 0}), and ∫_{B_R}|f|² ≤ CR^{d+1/2} for R ≥ 1. The fields F_{j,e}F_{j,⊥}/ε_j are bounded in L²_loc and converge weakly to af, since F_{j,e} → a sgn(h). As |P| ≤ C|F_⊥|², P_j/ε_j → 0 in L¹_loc. So by (2.5), in 𝒟′(ℝ^d), ∂_h(T_ee/ε_j) → −a div_yf and ∂_b(T_ee/ε_j) → a∂_hf_b. A limit of gradients is curl free; therefore −∂_b div_yf = ∂_h²f_b. Moreover ∂_bf_c = ∂_cf_b in 𝒟′(ℝ^d), because this holds for f_j. Hence Δf_b = ∂_h²f_b+∂_b div_yf = 0 in 𝒟′(ℝ^d). By Liouville's theorem and the growth of f, f is a constant vector w. Since e is optimal, 0 = ∫_{B_1}F_{j,e}F_{j,⊥}dx/ε_j → a|B_1|w. So w = 0. This is the first statement of (4.4), also for all derivatives. As ∂_bF_e = ∂_hF_b and ∂_hF_e = −div_yF_⊥ off Σ_j, F_{j,e} = ±a_j^±+o(ε_j) for ±h > 0 with constants a_j^±. Finally ∇(T_ee/ε_j) → 0 in 𝒟′(ℝ^d). Test with a function that is a difference of two translates of a bump, one in {h > 0} and one in {h < 0}: ((a_j^+)²−(a_j^-)²)/ε_j → 0. So we may take a_j = a_j^+. The last statement follows by integration. ∎ (Claim)

**Step 2 (penalized minimum points).** Fix κ ∈ (0,1], put η_j = κε_j², p = 0, and let z_j be (η_j,0)-minimal for u_j, with g_j from (3.1). As 0 ∈ Σ_j and u_j(0) = 0, η_j|z_j|² ≤ −u_j(z_j) ≤ |z_j|, so |z_j| ≤ 1/η_j. From (2.7) and Lemma 4 we have for every (η,p)-minimal z, every e and a.e. ρ (ψ, h, ν_h with respect to z)

(4.5) 2∫_{B_ρ(z)}|F_⊥|²dx+2ω_d∫_{B_ρ(z)}g dμ+ρ^{−1}∫_{∂B_ρ(z)}ψ²dσ ≤ ∫_{∂B_ρ(z)}[ρ|F_⊥|²ν_h²+2|ψ||F_⊥|]dσ+Cη{|z−p|[ρ|∫_{∂B_ρ(z)}νY dσ|+ρ^d|A_ρ(z)|]+ρ^{d+1}}.

Since 2|ψ||F_⊥| ≤ ½ρ^{−1}ψ²+2ρ|F_⊥|², also

(4.6) 4ω_d∫_{B_ρ(z)}g dμ+ρ^{−1}∫_{∂B_ρ(z)}ψ²dσ ≤ 6ρ∫_{∂B_ρ(z)}|F_⊥|²dσ+2Cη{…} with the same braces.

If (μ,u)_{z,1} is close to a|h|, then A_ρ(z) and the L²-norm of Y are small.

**Claim 1.** limsup_j|z_j| < ∞.

Suppose R_j := |z_j| → ∞. Consider (μ_j′,u_j′) = (μ_j,u_j)_{z_j,R_j}, and mark its quantities by ′. Put ε_j′ = ε_jR_j^{1/4}; as R_j ≤ 1/(κε_j²), ε_j′ ≤ κ^{−1/4}ε_j^{1/2} → 0. By (4.2), ∫_{B_r}|F_⊥′|²dx ≤ Cε_j′²(1+r)^{d+1/2}, and ∫_{B_2}|F′|²dx ≥ N_0(R_j) ≥ a_0/2 (for u_j) for large j. Since 0 ∈ Σ_j′, we get as in (4.3) u_j′ → a′|h|, F_j′ → a′sgn(h)e in L²_loc, with a′ > 0. The point 0 is (η_j′,p_j′)-minimal for u_j′ with p_j′ = −z_j/R_j, |p_j′| = 1, η_j′ = R_jη_j = κR_j^{1/2}ε_j′². So ε_j′² = o(η_j′). Further p_j′ ∈ Σ_j′, because 0 ∈ Σ_j; so h(p_j′) → 0. In (4.5), (4.6) for u_j′ and z = 0 the square bracket tends to 0 in L¹(dρ) on bounded intervals. Multiply (4.6) by ρ and integrate over (0,2); and integrate (4.6) over (ρ_0,2ρ_0):

∫_{B_2}ψ′²dx ≤ C(ε_j′²+η_j′) ≤ Cη_j′, ∫_{B_{ρ_0}}g_j′dμ_j′ ≤ Cη_j′ρ_0^{d+1}+o(η_j′) for fixed ρ_0 ∈ (0,1].

Let e_1 be the direction of the component of −p_j′ in {h = 0}; we may assume that it does not depend on j. Let ξ(x) = ξ_0(x/ρ_0), where ξ_0 ∈ C_c^∞(B_1), ξ_0 ≥ 0, is even in h and ∫_{h=0}ξ_0dy = 1. The right side of (2.9) is at most C(ρ_0)(‖ψ′‖_{L²(B_1)}‖F_⊥′‖_{L²(B_1)}+‖F_⊥′‖²_{L²(B_1)}) ≤ C(ρ_0)(η_j′^{1/2}ε_j′+ε_j′²) = o(η_j′). On the left insert ũ = g_j′−η_j′[−2p_j′·x+|x|²]. By (4.3), −η_j′ω_d∫(−2p_j′·x)∂_1ξdμ_j′ = −2η_j′·2a′∫_{h=0}y_1∂_1ξdy+o(η_j′) = 4a′ρ_0^kη_j′+o(η_j′). The term with |x|² is at most Cη_j′ρ_0^{k+1}, the term with g_j′ at most Cρ_0^{−1}∫_{B_{ρ_0}}g_j′dμ_j′ ≤ Cη_j′ρ_0^d+o(η_j′). As d = k+1, we get 4a′ρ_0^k ≤ Cρ_0^{k+1}+o(1). For small ρ_0 this is a contradiction. ∎

**Step 3 (no concentration of ψ).** By Claim 1 we may assume z_j → z_∞, and z_∞ ∈ {h = 0} by (4.3). From now on ψ_j, h_j′ = h−h(z_j), ν_h refer to the centre z_j. Constants may depend on κ until (4.9). Let D ≥ 1 be fixed. By (4.2), (4.6) (multiplied by ρ and integrated) and (3.1)

(4.7) ∫_{B_D(z_j)}|F_{j,⊥}|²dx+∫_{B_D(z_j)}ψ_j²dx+∫_{B_D(z_j)}|ũ_j|dμ_j ≤ C(D,κ)ε_j².

On compact subsets of {h ≠ 0}, (4.4) gives ψ_j = u_j−u_j(z_j)−(h−h(z_j))F_{j,e} = β_j^±+o(ε_j) for ±h > 0, with the constants β_j^± = b_j^±−u_j(z_j)±a_jh(z_j); by (4.7), |β_j^±| ≤ Cε_j. *We claim that for 0 < τ < ½ and j ≥ j(τ)*

(4.8) ∫_{B_D(z_j)∩{|h_j′|<τ}}ψ_j²dx ≤ Cτε_j².

Take (2.10) with a function χ that is 1 for |y−y(z_j)| ≤ D and 0 for |y−y(z_j)| ≥ 2D. By (4.7) (for 3D+1 in place of D), w(h_1) ≤ w(h_2)+Cτε_j² for a.e. 0 < h_1 < τ < h_2 < 2τ. Take the mean value over h_2 ∈ (τ,2τ): by the behaviour of ψ_j for h_j′ ≥ τ, τ^{−1}∫_τ^{2τ}w dh_2 ≤ τ^{−1}∫_{τ<h_j′<2τ}χψ_j²dx ≤ C(β_j^+)²+o(ε_j²) ≤ Cε_j². So w ≤ Cε_j² on (0,τ), and ∫_{0<h_j′<τ}χψ_j²dx ≤ ∫_0^τw dh+τ²∫χ|F_{j,⊥}|²dx ≤ Cτε_j². The same holds for h_j′ < 0. This is (4.8).

*Consequence.* For every fixed D

(4.9) ∫_{B_D(z_j)}|ψ_j||F_{j,⊥}|dx = o(ε_j²), and ∫_{B_D(z_j)∖B_{1/D}(z_j)}|F_{j,⊥}|²ν_h²dx = o(ε_j²).

For {|h_j′| ≥ τ} use ψ_j = O(ε_j) and F_{j,⊥} = o(ε_j); for {|h_j′| < τ} use (4.7), (4.8), the Cauchy–Schwarz inequality and ν_h² ≤ D²τ². Let j → ∞ and then τ → 0.

**Step 4 (end).** Let ρ > 0 be fixed. By (4.3), A_t(z_j) → 0 and the L²-norm of Y over B_{2ρ}(z_j) tends to 0. Integrate (4.5) for z = z_j over the radii in (ρ,2ρ). By (4.9)

(4.10) ∫_{B_ρ(z_j)}|F_{j,⊥}|²dx+∫_{B_ρ(z_j)}g_jdμ_j ≤ Cκε_j²ρ^{d+1}+o(ε_j²), with C independent of κ and ρ.

**Claim 2.** z_j → 0.

Suppose z_∞ ≠ 0 and let e_1 = z_∞/|z_∞|, ξ(x) = ξ_0((x−z_j)/ρ). By (4.9) and (4.10) the right side of (2.9) (centre z_j) is at most o(ε_j²)+Cρ^{−1}∫_{B_ρ(z_j)}|F_{j,⊥}|²dx ≤ Cκε_j²ρ^d+o(ε_j²). As in the proof of Claim 1, the left side is 4a|z_∞|ρ^kκε_j²+o(ε_j²) up to an error Cκε_j²ρ^{k+1}+Cρ^{−1}∫_{B_ρ(z_j)}g_jdμ_j. Divide by κε_j²ρ^k and let j → ∞: |z_∞| ≤ Cρ. As ρ > 0 is arbitrary, z_∞ = 0. ∎

We may assume from the beginning that L_0 = lim_jε_j^{−2}∫_{B_1}|F_{j,⊥}|²dx exists. For given κ pass to the subsequence used above. By Claim 2, B_1 ⊂ B_2(z_j) for large j, and (4.10) with ρ = 2 gives L_0 ≤ Cκ with C independent of κ. So L_0 = 0, which is (4.1). ∎ (Proposition 5)

(The points z_j depend on κ, the sequence (μ_j,u_j) does not. The order is: first j → ∞ for fixed κ, then κ → 0.)

**Corollary 6 (decay).** For a_0 > 0 there is ε_1 ∈ (0,1), depending on d and a_0, such that N_z(ρ) ≥ 2a_0, 𝓔(z,ρ) ≤ ε_1, z ∈ Σ, (μ,u) ∈ 𝒰 imply for 0 < s ≤ t ≤ ρ

(4.11) Ex(z,s) ≤ 𝓔(z,s) ≤ (s/ρ)^{1/2}𝓔(z,ρ), |N_z(s)−N_z(t)| ≤ C(t/ρ)^{1/2}𝓔(z,ρ), N_z(s) ≥ a_0.

*Proof.* Let ρ_i = 4^{−i}ρ. If N_z(ρ_i) ≥ a_0 and 𝓔(z,ρ_i) ≤ ε_0(a_0), then by Proposition 5 𝓔(z,ρ_{i+1}) ≤ max{½𝓔(z,ρ_i), sup_{ρ_{i+1}≤s≤ρ_i}Ex(z,s)} ≤ ½𝓔(z,ρ_i). By (2.8) with an optimal e for Ex(z,ρ_i), |N_z(s)−N_z(ρ_i)| ≤ CEx(z,ρ_i) for ρ_{i+1} ≤ s ≤ ρ_i. So by induction, if ε_1 is small, 𝓔(z,ρ_i) ≤ 2^{−i}𝓔(z,ρ) and N_z(ρ_i) ≥ 2a_0−CΣ2^{−l}ε_1 ≥ a_0 for all i. For ρ_{i+1} ≤ s ≤ ρ_i use 𝓔(z,s) ≤ (s/ρ_{i+1})^{1/2}𝓔(z,ρ_{i+1}). ∎

## 5. Regular points

**Lemma 7.** For a_0 > 0 there are ε_2 > 0 and δ_1 ∈ (0,1), depending on d and a_0, such that for (μ,u) ∈ 𝒰, z ∈ Σ with N_z(ρ) ≥ a_0 and 𝓔(z,ρ) ≤ ε_2 there is a harmonic function V on B = B_{δ_1ρ}(z) with

(5.1) u−u(z) = |V| on B, Σ∩B = {V = 0}. Moreover lim_{s→0}N_z(s) = |B_1||∇V(z)|².

*Proof.* Let z = 0, ρ = 1.

*(a) All points of Σ near 0.* As in the proof of (4.3) (with Lemma 2, by contradiction): if ε_2 is small, then u is close to u(0)+a|x·e| in B_4 with a²|B_1| ≥ a_0/2. So N_{z′}(¼) ≥ ca_0 =: 2a_0′ for z′ ∈ Σ∩B_{1/4}, and 𝓔(z′,¼) ≤ C𝓔(0,1), because B_R(z′) ⊂ B_{2R} for R ≥ ¼ and Ex(z′,R) ≤ 2^dEx(0,2R). By Corollary 6, for small ε_2, Ex(z′,s) ≤ 𝓔(z′,s) ≤ Cε_2s^{1/2} and N_{z′}(s) ≥ a_0′ for z′ ∈ Σ∩B_{1/4}, 0 < s ≤ ¼.

*(b) Comparison with planes.* For every θ > 0 there is θ′ > 0 such that z′ ∈ Σ, N_{z′}(s) ≥ a_0′ and 𝓔(z′,s) ≤ θ′ imply for e = e(z′,s) optimal for Ex(z′,s) and a number m ∈ [m_1,1], m_1 = m_1(d,a_0) > 0,

|u(z′+x)−u(z′)−m|x·e|| ≤ θs (|x| ≤ 10s), |(q−z′)·e| ≤ θs (q ∈ Σ∩B_{10s}(z′)), dist(q,Σ) ≤ θs (q ∈ B_{10s}(z′), (q−z′)·e = 0), μ(B_s(z′)) ≥ cm_1s^k.

Otherwise there is a sequence with 𝓔 → 0 for which this fails; after rescaling it converges as in (4.3) to m|x·e|, and all four statements hold for large indices. By (a), these statements hold for z′ ∈ Σ∩B_{1/4}, s ≤ ¼ with numbers θ(s) → 0 as s → 0, uniformly in z′, and θ(s) ≤ θ_0 as small as we like if ε_2 is small.

*(c) Directions.* As in Step 0 of §4, |e(z′,s)−e(z′,2s)| ≤ Cε_2^{1/2}s^{1/4} up to the sign, and |e(z′,s)−e(z″,s)| ≤ Cε_2^{1/2} for z′, z″ ∈ Σ∩B_{1/8}, 1/16 ≤ s ≤ 1/8. So with suitable signs |e(z′,s)−e(0,1/8)| ≤ 1/20 for z′ ∈ Σ∩B_{1/8}, s ≤ 1/8.

*(d) End of the proof.* From here on the argument is that of [Flat], proof of the lemma "local structure", parts (d)–(g), which uses only (b) and (c). For the convenience of the reader: let e_0 = e(0,1/8) and let π_0 be the projection to e_0^⊥. For y, q ∈ Σ∩B_{1/16} and s = |y−q| we get |(q−y)·e_0| ≤ θ_0s+s/20 ≤ s/10. So Σ∩B_{1/16} lies in the graph of a function with Lipschitz constant ≤ 1/9. By the third statement in (b) the projection of Σ∩B̄_{1/20} contains the disc {|π| ≤ 1/80}: if p is a point of the disc that is missed, q = π_0(y) a nearest point of the projection and t = |p−q|, then the plane through y orthogonal to e(y,t) contains a point over p at the distance ≤ 1.1t from y, and a point of Σ within θ_0t of it, which contradicts the choice of q. So for a constant δ_1 the set Γ = Σ∩B_{2δ_1} is a Lipschitz graph over a disc and separates B_{2δ_1} into an upper and a lower part. If y, q ∈ Γ, divide the segment between their projections into n equal parts; by the first two statements in (b), |u(q)−u(y)| ≤ Cθ(C/n)|q−y| → 0. So u = u(0) on Γ. If x ∈ B_{δ_1}∖Σ and z′ is a nearest point of Σ, s = |x−z′|, then |(x−z′)·e(z′,s)| ≥ (1−θ_0)s by the third statement in (b), and u(x)−u(0) ≥ m_1(1−θ_0)s−θ_0s > 0.

Let V = u−u(0) above Γ and V = −(u−u(0)) below Γ in B_{δ_1}, V^± = max(±V,0). These functions are Lipschitz and subharmonic, ΔV^+ and ΔV^- are measures on Γ with the sum ω_dμ, so ΔV^± = a^±ω_dμ with 0 ≤ a^± ≤ 1, a^++a^- = 1. By (b), V^±(z′+s·)/s−m(z′,s)(x·e(z′,s))^± → 0 uniformly on B_1 as s → 0 for each z′ ∈ Γ. So for a radial bump χ the integrals s^{−k}∫χ((q−z′)/s)dΔV^±(q) = ∫V^±(z′+sx)s^{−1}Δχ(x)dx have the quotient 1+o(1). As c s^k ≤ μ(B_s(z′)) ≤ C_1s^k on Γ, the differentiation theorem gives a^+ = a^- μ-a.e. Hence ΔV = 0. This is (5.1). Since F = ±∇V off Σ, the last statement is clear. ∎

## 6. Proof of Theorem X

Let μ ≠ 0 be as in the theorem. By Lemma 1(a) we may assume, after multiplication of μ by a constant, that (μ,u) ∈ 𝒰 with F = ∇u the field of μ and ess sup|F| = 1. By Z2, Corollary (2.3), sup_{ℝ^d∖Σ}|F| = 1. We use Z2, Proposition 6, in the following form:

(6.1) if (μ̂,û) ∈ 𝒰, μ̂ ≠ 0 and |∇û(p)| = 1 for some p ∉ supp μ̂, then û = |x·e−b|+const with |e| = 1.

(Lemma 1(b) shows that the hypotheses of that proposition hold.)

*The start.* Choose p_i ∉ Σ with |F(p_i)| → 1, put ρ_i = dist(p_i,Σ), and let z_i ∈ Σ with |p_i−z_i| = ρ_i. By Lemma 2, a subsequence of (μ,u)_{z_i,ρ_i} converges to some (μ̂,û) ∈ 𝒰; p̂_i = (p_i−z_i)/ρ_i → p̂, |p̂| = 1, the balls B_1(p̂_i) do not meet the supports, so |∇û(p̂)| = 1 and p̂ ∉ supp μ̂. By Z2, Corollary (2.2), μ̂ ≠ 0. By (6.1), û = |x·e−b|+const. Since |∇û| = 1 off supp μ̂, Lemma 2 gives 0 ∈ supp μ̂; so b = 0 and û = |x·e|.

Let ε_3 = min{ε_1,ε_2,½} for a_0 = ¼|B_1| in Corollary 6 and Lemma 7. For large i, Ex(z_i,ρ_i) < ε_3 and N_{z_i}(ρ_i) > ½|B_1|. Let S_i ∈ [1,∞] be the supremum of all S ≥ 1 such that

(6.2) Ex(z_i,tρ_i) ≤ ε_3 and N_{z_i}(tρ_i) ≥ ½|B_1| for 1 ≤ t ≤ S.

As the limit is |x·e|, S_i → ∞ (S_i = ∞ is allowed).

*Case B: S_i < ∞ for infinitely many i.* Let r_i = S_iρ_i and (μ_i,u_i) = (μ,u)_{z_i,r_i} → (μ̂,û) for a subsequence. Write N^i, Ex^i, 𝓔^i and N̂, Êx for the quantities of u_i and û with the centre 0. They depend continuously on the radius and on ∇u in L²_loc. So by (6.2), and since S_i is the supremum,

(6.3) Êx(t) ≤ ε_3, N̂(t) ≥ ½|B_1| for 0 < t ≤ 1, and Êx(1) = ε_3 or N̂(1) = ½|B_1|.

As 0 ∈ supp μ_i, Lemma 2 gives 0 ∈ supp μ̂; otherwise ∇û(0) = 0 and N̂(t) → 0 as t → 0. Let t_0 = (ε_3/|B_1|)² ≤ 1. For i with S_i^{-1} ≤ t_0 we have 𝓔^i(t_0) ≤ max{sup_{t_0≤R≤1}Ex^i(R), t_0^{1/2}|B_1|} ≤ ε_3, and likewise for û. By Corollary 6, for S_i^{-1} ≤ t_1 ≤ t_0, |N^i(t_1)−N^i(S_i^{-1})| ≤ C(t_1/t_0)^{1/2}. But N^i(S_i^{-1}) = N_{z_i}(ρ_i) → |B_1|. Let i → ∞: N̂(t_1) ≥ |B_1|−C(t_1/t_0)^{1/2} for 0 < t_1 ≤ t_0. By Lemma 7 (for û, z = 0, ρ = t_0) û = û(0)+|V| near 0 with a harmonic V, and |B_1||∇V(0)|² = lim_{t→0}N̂(t) = |B_1|. So |∇V(0)| = 1. Near 0, |∇V| = |∇û| ≤ 1 off the zero set of V, hence everywhere. The function |∇V|² is subharmonic and attains its maximum 1 at 0; so |∇V| = 1 in a neighbourhood of 0. In particular |∇û(p)| = 1 for a point p ∉ supp μ̂. By (6.1) û = |x·e−b|+const, and b = 0 because 0 ∈ supp μ̂. Then Êx(1) = 0 and N̂(1) = |B_1|, a contradiction to (6.3).

*Case A: S_i = ∞ for some i.* Then Ex(z_i,R) ≤ ε_3 and N_{z_i}(R) ≥ ½|B_1| for all R ≥ ρ_i. So 𝓔(z_i,R) ≤ ε_3 for all R ≥ ρ_i, and by Corollary 6, Ex(z_i,s) ≤ (s/R)^{1/2}ε_3 for 0 < s ≤ R. Let R → ∞: Ex(z_i,s) = 0 for all s > 0. So on every ball B_s(z_i) the field F is a.e. parallel to a fixed vector; these vectors agree up to the sign, since N_{z_i} > 0. Hence F = F_ee a.e. on ℝ^d with one unit vector e, u is a convex function of x·e, and T_ee = ½u′² is constant by (2.5). As μ ≠ 0, u = m|x·e−b|+const with m > 0, and μ = (2m/ω_d)𝓗^{d−1}|_{\{x·e=b\}}. ∎ (Theorem X)

## 7. Remarks, attack points, text for the sheets

**R1.** The proof gives more: every pair (μ,u) with (1.1), u Lipschitz and μ ≠ 0 is of the form u = m|x·e−b|+const. ("Stationary harmonic functions" with bounded gradient on ℝ^d are flat.) [Flat], Theorem 3, assumed in addition that u attains its infimum on supp μ.

**R2 (local form).** Proposition 5 needs the smallness of the tilt at all larger scales, with a weight. It is used for scales up to 1/(κε²) only, through the bound |z_j| ≤ 1/η_j.

**R3 (where the codimension enters).** (2.5)–(2.8) use Δu = ω_dμ, that is, s = d−1. For k ≤ d−2 there is no local equation for u.

**R4 (consequences).** For s = d−1 the hypothesis "AD regular" can be dropped in the classification on the sheets N051 and N052(b). By compactness: for every δ > 0, A > 1 there is δ′ > 0 such that a measure with μ(B(x,r)) ≤ r^{d−1} that is almost reflectionless (in the weak sense, up to δ′, on B(0,1/δ′)) is δ-close in B(0,A) to a multiple (possibly 0) of 𝓗^{d−1} on a hyperplane.

**R5 (numerical checks).** For u = |V| with a harmonic polynomial V of degree 3 on ℝ³ and several z, e, ρ the two sides of (2.7), (2.9), (2.3) and (2.10) agree up to the quadrature error (relative 10^{−4} for (2.7)): `code_Z/check_key_identity.py`, `check_slope_identity.py`, `check_slices.py`.

**Where to attack.**
1. Lemma 1(b): every solution of (1.1) is reflectionless, so that "no dust" (Z2, Lemma 3) and Z2, Proposition 6, apply to all limits.
2. (2.7) and (2.8): the derivation from ΔT_ee = ∂_b∂_cP_bc; signs. (2.2), (2.3): signs in Lemma 4.
3. Lemma 4: existence of radii ρ_i → 0 with W_z(ρ_i) → 0 and A_{ρ_i}(z) → 0 at *every* penalized minimum point; b = 0 in the last case.
4. Step 1 of Proposition 5: the first order limit f is harmonic across {h = 0} although F_⊥ may concentrate there; f_j is only bounded in L²_loc.
5. Claim 1: the rescaling by R_j up to 1/(κε_j²); the hypothesis with the weight (ρ/R)^{1/2} is used exactly here.
6. (4.8): ψ does not concentrate on the hyperplane; the levels ũ on the support enter with the measure |ũ_j|μ_j, bounded by (4.6).
7. Claim 2 and the order of the limits j → ∞, ρ → 0, κ → 0.
8. Section 6, case B: continuity at the radius S_i; use of Corollary 6 for u_i on the scales between S_i^{−1} and t_0.

**Credit.** Potential, stress tensor and the scheme of §6 (extremal sequence, first scale where flatness fails, regularity, strong maximum principle): [Flat]; for d = 2 Jaye–Nazarov. Weiss' monotonicity formula for (1.1): Weiss; Tavares–Terracini for potentials that are constant on the support. Improvement of flatness by compactness with a weight at large scales: Caffarelli–Roquejoffre–Savin; for reflectionless measures the preprint quoted in [Flat]. New as far as we can tell: the identities (2.7), (2.9), (2.10), the use of penalized minimum points, Proposition 5 without a lower mass bound, and Theorem X.

**Text for the sheets N051, N052 (b):** "**Theorem.** Let d ≥ 2, and let μ be reflectionless for the (d−1)-dimensional Riesz transform with μ(B(x,r)) ≤ Cr^{d−1} for all balls. Then μ = c𝓗^{d−1}|_L with a hyperplane L and c ≥ 0. No lower mass bound is assumed. This answers Question 4.10 of Tolsa (ICM 2026) for n = d−1." (For d = 2 see §0; the potential has to be formed with log|x|.)
