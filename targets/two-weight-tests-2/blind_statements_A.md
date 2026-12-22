Curated by Paata Ivanisvili

# N017, second pass: statements for a blind reconstruction

No proofs and no hints here. Hints are in `blind_hints_A.md`.

## Definitions

n, m ≥ 1, s > 0, 1 < p < ∞, 1/p+1/p′ = 1. σ, w: positive locally finite Borel measures on ℝⁿ; common point masses are allowed. Cubes are closed, with sides parallel to the axes; ℓ(Q) is the side, c_Q the centre. |·| is the Euclidean norm.

*Kernels.* Let ω: (0,½] → (0,∞) be nondecreasing with ω(t) → 0 as t → 0, C_0, c_0 > 0. 𝒦 = 𝒦(n,m,s,ω,C_0,c_0) is the set of the kernels k: {(x,y): x ≠ y} → ℝ^m with
|k(x,y)| ≤ C_0|x−y|^{−s},
|k(x,y)−k(x′,y)| ≤ C_0 ω(|x−x′|/|x−y|)|x−y|^{−s} if 0 < |x−x′| ≤ ½|x−y|, and the same in the variable y,
|k(x,y)| ≥ c_0|x−y|^{−s} (non-degeneracy).
(For Calderón–Zygmund kernels s = n. No Dini condition is assumed.)

*Truncations.* χ ∈ C^∞([0,∞)) is fixed, nondecreasing, χ = 0 on [0,1], χ = 1 on [2,∞). For a > 0 and bounded f with bounded support
T_af(x) = ∫χ(|x−y|/a)k(x,y)f(y)dσ(y), T_a^tg(y) = ∫χ(|x−y|/a)k(x,y)g(x)dw(x) (the integrand is 0 for x = y).

*Local tests on indicators of cubes.*
𝒯 = sup_{a>0,R}‖1_RT_a1_R‖_{L^p(w)}σ(R)^{−1/p}, 𝒯^t = sup_{a>0,R}‖1_RT_a^t1_R‖_{L^{p′}(σ)}w(R)^{−1/p′} (R runs through the cubes for which the denominator is not 0).

*One-tailed Muckenhoupt conditions.*
𝒜 = sup_Qσ(Q)^{1/p′}(∫_{ℝⁿ∖Q}(ℓ(Q)+|x−c_Q|)^{−sp}dw(x))^{1/p}+sup_Qw(Q)^{1/p}(∫_{ℝⁿ∖Q}(ℓ(Q)+|y−c_Q|)^{−sp′}dσ(y))^{1/p′}.

*Norm.* N = sup_{a>0}‖T_a‖_{L^p(σ)→L^p(w)}.

## Statements

**1.** For all k ∈ 𝒦 and all σ, w: 𝒜 ≤ C(𝒯+𝒯^t), where C depends only on n, m, s, p, ω, C_0, c_0, χ.

**2.** Let Ω: S^{n−1} → ℝ^m be continuous (n = 1: S⁰ = {−1,1}) and k(x,y) = Ω((x−y)/|x−y|)|x−y|^{−s}. The following are equivalent:
(i) Ω(θ) ≠ 0 for every θ ∈ S^{n−1};
(ii) there is C with 𝒜 ≤ C(𝒯+𝒯^t) for all σ, w;
(iii) 𝒜 < ∞ for all σ, w with N < ∞.

**3.** Let σ, w be doubling: σ, w ≠ 0, σ(2Q) ≤ C_dσ(Q) and w(2Q) ≤ C_dw(Q) for all cubes Q. Let k satisfy the first two conditions of 𝒦 (size and continuity), and instead of non-degeneracy only: there is a unit vector e with |k(x,x+re)| ≥ c_0r^{−s} for all x ∈ ℝⁿ, r > 0. Then sup_Qσ(Q)^{1/p′}w(Q)^{1/p}ℓ(Q)^{−s} ≤ C min(𝒯,𝒯^t), C = C(n,m,s,p,ω,C_0,c_0,C_d,χ).

**4.** (Conditional.) Let p = 2, s = n, and let k have continuous derivatives in x and in y up to order n+1 with |D_x^jk|+|D_y^jk| ≤ C_0|x−y|^{−n−j}, and be elliptic in one direction as in Statement 3. Let N_sh and 𝒯_sh, 𝒯_sh^t be the norm and the local tests with the truncations χ(|x−y|/a)χ(b/|x−y|), 0 < a < b < ∞, in place of χ(|x−y|/a) (suprema also over b). Assume the following statement (H′): for all doubling σ, w and all such kernels N_sh ≤ C(A_2^{1/2}+𝒯_sh+𝒯_sh^t), A_2 = sup_Qσ(Q)w(Q)|Q|^{−2}, C depending also on C_d. Then N_sh and 𝒯_sh+𝒯_sh^t are comparable for all doubling σ, w and all such kernels.
