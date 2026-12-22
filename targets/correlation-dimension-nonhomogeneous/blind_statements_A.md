Curated by Paata Ivanisvili

# Statements for the blind reconstruction (level 1): hypotheses and conclusions only

Allowed reading: this file, `targets/ROLES.md` (role "Blind reconstructor"), and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the sheet `problems/N188*`, git history, and keyword searches of the repository.

## Setting
For a finite Borel measure ν on ℝ put 𝒞_ν(r) = ∫ ν(B(x,r)) dν(x). The lower and upper correlation dimensions are D_−(ν) = liminf_{r→0} log 𝒞_ν(r)/log r and D_+(ν) = limsup_{r→0} log 𝒞_ν(r)/log r; D(ν) is the common value if they agree. More generally, for q > 1 let D_q^±(ν) be the lower and upper limits of log ∫ν(B(x,r))^{q−1}dν(x) / ((q−1) log r); q = 2 is the correlation dimension.
A self-similar measure μ on ℝ is given by maps f_i(x) = λ_i x + t_i, 0 < λ_i < 1, and weights p_i > 0, Σp_i = 1: μ = Σ p_i f_i μ. "Strongly separated" means that the images f_i(E) of the attractor E are pairwise disjoint. S_λ(x) = λx.

Background question (Nazarov, Peres, Shmerkin): is D(μ ∗ S_λμ′) = min(D(μ)+D(μ′), 1) for every λ ≠ 0, for arbitrary self-similar measures μ, μ′ without resonance? For sets and for the Hausdorff dimension of measures the analogous identity holds for every λ ≠ 0 as soon as log λ_i/log λ′_j ∉ ℚ for some pair i, j.

## Claims
**Theorem 1 (some pair incommensurable is not enough).** Let μ be the self-similar measure of the maps x/3, (x+2)/3, x/4 + 3/8 with the weights 19/40, 19/40, 1/20, and let μ′ be the Cantor measure (maps x/3, (x+2)/3, weights 1/2, 1/2). Both systems are strongly separated and log 4/log 3 ∉ ℚ. Then D(μ) and D(μ′) exist, D(μ) + D(μ′) > 1.3, but D_+(μ ∗ μ′) ≤ 0.987 < 1. So the identity fails for λ = 1.
More generally, for every q > 1 there are weights (p, p, 1−2p) for the same maps such that D_q^+(μ ∗ μ′) < 1 < D_q(μ) + D_q(μ′).

**Theorem 2 (Hausdorff measures).** Let E be the attractor of x/3, (x+2)/3, cx + t with 0 < c ≤ 1/100, log c/log 3 ∉ ℚ and [t, t+c] ⊂ (1/3, 2/3), let s = dim E, let μ be the normalized measure ℋ^s|_E, and let μ′ be the normalized Hausdorff measure on the middle-third Cantor set C. Then D(μ) + D(μ′) = dim E + dim C > 1 but D_+(μ ∗ μ′) < 1.

**Theorem 3 (all pairs incommensurable is not enough).** Let μ be the self-similar measure of the four maps x/16, x/16 + 1/2, x/36 + 1/4, x/36 + 3/4 with the weights ½16^{−σ}, ½16^{−σ}, ½36^{−σ}, ½36^{−σ}, where σ > 0 is defined by 16^{−σ} + 36^{−σ} = 1, and let μ′ be the self-similar measure of x/24, x/24 + 1/2 with the weights 1/2, 1/2. Both systems are strongly separated; log 16/log 24 and log 36/log 24 are irrational. Then D(μ) = 2σ, D(μ′) = log 2/log 24, D(μ) + D(μ′) < 1, and

    D_+(μ ∗ μ′) ≤ D(μ) + D(μ′) − log(9/8)/(2 log 24).

So the identity fails for λ = 1 although every ratio of the first system is incommensurable with the ratio of the second.

## What to deliver
Complete proofs or refutations of the three theorems, and a statement on the literature: is it already recorded somewhere that the correlation-dimension (or L^q) identity for non-homogeneous self-similar measures fails under these non-resonance conditions? (Look in particular at Shmerkin–Usuki, 2026, and at the papers of Shmerkin, Hochman–Shmerkin, Galicer–Saglietti–Shmerkin–Yavicoli.)
