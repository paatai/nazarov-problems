Curated by Paata Ivanisvili

# Blind reconstruction B7 and B8: local tests (files n017_B7_blind_statements.md, n017_B8_blind_statements.md)

Input md5: B7 4670125af5efbf80504c5384698297d2. Started 2026-12-30 12:26 PT.
Input md5: B8 845d8623290d19c2018d153d798a1679.
Read so far: lines 1 to 8 of the B7 file (the key lemma, line 9 on, is NOT opened) and the B8 file (it contains no lemma). No other file on this topic was opened.

## Verdict table (updated as I go)

| Statement | Verdict | Level |
|---|---|---|
| B7-S1: p = 2, local tests, no common point masses | PROVED: yes, comparable (Steps 5 to 9) | 1 |
| B7-S2: 1 < p < ∞, 𝒜 + local quadratic tests | PROVED: yes, comparable (Steps 8, 9) | 1 |
| B8-S1: 1 < p < ∞, only local quadratic tests | PROVED: yes, comparable (Steps 5 to 10) | 1 |
| B8-S2: p = 2 | PROVED: yes, comparable (same as B7-S1) | 1 |

## Theorem that may be used

- (G) global tests: my reconstruction n017_A_blind_reconstruction.md (S1 to S3 there), with its proof scheme: random grid, terms (i) to (iii), Theorem C (core), Theorem A.

## Where the proofs are

Step 2 (necessity), Steps 5 to 7 (A_p from the local tests), Steps 8, 9 (Theorem L), Step 10 (quadratic condition for p ≠ 2), Step 11 (constants, sources, self-check). Steps 1, 3, 4 are the working log (plans); nothing in them is used as proved.

## Log

- 2026-12-30 12:26 PT skeleton saved.

## Step 1 (2026-12-30 13:40 PT): Plan (NOT a proof yet; expected answer: local tests suffice in all four statements)

"Report A" = n017_A_blind_reconstruction.md (mine). There the global tests were used only for (1) A₂ for disjoint neighbours, (2) |⟨T1_{I'},1_{J'}⟩| for disjoint close cubes of comparable size. The core (Theorem C) needs only ∫_P|T1_P|²dw ≤ Cσ(P), a local test.
1. *A₂ from local tests (removal of 𝒜).* Alternating sums of 2^n translates of one cube give a signed sum of 2^n small corner cubes; with a thin annulus as truncation only one corner is seen, so there is no cancellation. This gives α(R,R')³ ≤ C·A₂(Q), R, R' ⊂ Q of size ~ℓ(Q) (p = 2). Summing over a Whitney decomposition of Q×Q minus the diagonal (null set, since there are no common atoms) gives A₂(Q) ≤ CΣ_k2^{−nk}sup A₂^{1/3}(cubes of side ≥ 2^{−k}ℓ(Q)); iterate from a trivial a priori bound. For p ≠ 2 the same with the weights u, U of Report A, Step 11.
2. *Close cubes of comparable size:* two independent random grids for f and g and a third one for small cubes; surgery with the a priori norm N of T_{a,b} on a big cube; absorb. Only local tests on small cubes S are used.
3. *Everything else:* Report A, Steps 6 to 12, checked for two grids.
4. *Necessity* with different truncations (a_i,b_i): χ(|x−y|/a) is a Schur multiplier with integrable Fourier transform (minus 1), so {T_{a,b}} is ℓ²-bounded.

## Step 2 (2026-12-30 13:58 PT): Notation and the necessity directions — PROVED

N := sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)}. 𝒬 := constant of B8-S1 (truncations (a_i,b_i) may differ). 𝒬_c(T) := the same constant for one fixed operator T = T_{a,b} (common truncation, B7-S2). 𝒜 as in B7-S2 (maximum of the two inequalities), 𝒜_0 := the maximum of the constant 𝒜_0 of Report A, Step 11 (pairs of disjoint cubes P', P'' of side ℓ in a cube of side 2ℓ), and of the dual one. 𝒜_0 ≤ C_n𝒜.

**Lemma 2.1.** For a finite family (a_i,b_i) and f_i ∈ L^p(σ): ‖(Σ|T_{a_i,b_i}f_i|²)^{1/2}‖_{L^p(w)} ≤ C(n,p,χ)N‖(Σ|f_i|²)^{1/2}‖_{L^p(σ)}. The same for the adjoints.
*Proof.* φ(v) := 1 − χ(|v|) and ψ(v) := χ(1/|v|) (ψ(0) := 1) are in C_c^∞(ℝⁿ), so φ̂, ψ̂ ∈ L¹. Let a ≤ min a_i/2, b ≥ 2max b_i. On the support of k_{a_i,b_i} we have a_i < |x−y| < b_i, there k_{a,b} = k, so
k_{a_i,b_i}(x,y) = (1−φ((x−y)/a_i))ψ((x−y)/b_i)k_{a,b}(x,y).
Write ψ(v/b_i) = ∫ψ̂(ζ)e^{2πix·ζ/b_i}e^{−2πiy·ζ/b_i}dζ (v = x−y), the same for φ. So T_{a_i,b_i}f_i(x) is a superposition, with total mass ≤ (1+‖φ̂‖_1)‖ψ̂‖_1, of functions e_i(x)T_{a,b}(\bar e_if_i)(x) with unimodular e_i. Minkowski's inequality (integral outside of L^p(w;ℓ²)) and the ℓ²-extension of T_{a,b} (Marcinkiewicz–Zygmund, norm ≤ C_pN, also for ℂ^m-valued T) give the claim. ∎

**Corollary 2.2.** 𝒬 ≤ CN and 𝒬_c(T_{a,b}) ≤ C_pN. (f_i = c_i1_{R_i}; the factor 1_{R_i} on the left side only helps.)

**Lemma 2.3.** If |k| ≥ c_0|x−y|^{−n}, then 𝒜 ≤ C(n,p,c_0,C_1)N.
*Proof.* Let A be as in Report A, Step 13. (i) x with dist(x,R_i) ≥ Aℓ(R_i): there |T_{a,b}1_{R_i}(x)| ≥ cσ(R_i)|x−c_{R_i}|^{−n} as soon as a is small and b ≥ 2 sup_{y∈R_i}|x−y|; restrict to |x| ≤ X, use the global quadratic test (≤ C_pN), let X → ∞.
(ii) x in the cube R_i^* = C_AR_i that contains the other x. The products R'×R of dyadic subcubes R' ⊂ R_i^*, R ⊂ R_i of side 2^{−j}ℓ(R_i), maximal with dist(R,R') ≥ A2^{−j}ℓ(R_i), partition {(x,y) ∈ R_i^*×R_i : x ≠ y} (the pairs that are separated already at j = 0 are included), so
σ(R_i∖{x})ℓ(R_i)^{−n}1_{R_i^*}(x) = Σ_{j≥0}2^{−jn}Σ_{(R',R)∈𝒲_j(i)}(2^{−j}ℓ(R_i))^{−n}σ(R)1_{R'}(x),
with at most C_A pairs for each R (each R') and each j. The estimate of Report A, Step 13, applies word by word. The dual inequality: same proof for T*. ∎

So "≳" holds in all four statements: 𝒬, 𝒬_c(T_{a,b}), 𝒜 ≤ CN. It remains to prove
- **Theorem L.** For a scalar kernel of the class (no lower bound) and T = T_{a,b}: ‖T‖_{L^p(σ)→L^p(w)} ≤ C(𝒜_0+𝒬_c(T)), C = C(n,p,C_j).
- **Theorem N.** If |k| ≥ c_0|x−y|^{−n} and σ, w have no common point masses, then 𝒜_0 ≤ C𝒬, C = C(n,m,p,c_0,C_1).
A ℂ^m-valued T has m scalar components T_i, and 𝒬_c(T_i) ≤ 𝒬_c(T) ≤ 𝒬. So Theorem L for each component gives B7-S2, and with Theorem N B8-S1; p = 2 gives B7-S1 = B8-S2 (for p = 2 the quadratic tests are the single tests).

## Step 3 (2026-12-30 14:08 PT): Correction of the plan for A₂ (outline, proof in the next steps)

**Trap.** Item 1 of the plan bounds α(R,R') by the A₂-quotient of a cube Q̂ that may be C_n times larger than the pair. For measures that grow very fast at infinity the iteration escapes to infinity, so it proves nothing (n ≥ 2; for n = 1 the cube Q̂ can be taken of the size of the pair).
**Repair.**
(a) *Sharp isolation:* for x_0 and D use only cubes Q ∋ x_0 of side ≤ (1+η)D. Then Q lies in the sup-norm ball B(x_0,(1+η)D). Alternating sums over the coordinates in which the target z differs from x_0 isolate z up to points that have fewer coordinates close to those of x_0. So choose z with a substantial mass and the least number of such coordinates: then nothing can cancel it. All constants are powers of η.
(b) *Choice of the radius:* D_{i+1} = (1+2^{−i})D_i stays bounded, σ(B(x_0,D_{i+1})) > K σ(B(x_0,D_i)) cannot hold for all i, since σ is locally finite. At the first i where it fails, (a) applies; the loss 2^{Ci} is paid by the gained factor K^i.
(c) *Mass of σ near x_0:* go down to smaller radii; this stops for w-almost every x_0, since otherwise x_0 would be an atom of σ, and there are no common atoms.
Result: the single-cube condition σ(Q)^{1/p'}w(Q)^{1/p} ≤ C𝒬ℓ(Q)^n for all cubes. It bounds the growth at infinity by a power, and then the bootstrap works for the quadratic version (p ≠ 2).

## Step 4 (2026-12-30 14:13 PT): Structure of the A_p proof (outline; Lemma I and the selection are proved in the next steps)

x_0 = 0, radius r = 1. For one coordinate the windows (−s,L−s] ∋ 0 of length L span exactly the functions h with h(y)+h(y−L) = h(0), 0 < y < L. So a target coordinate z_i can only be separated from its *flip* z_i − L·sgn z_i up to sign.
- For |z_i| not small use differences d_i = 1_{near z_i} − 1_{near flip}; for |z_i| small use an even function b, b = 1 near 0, b(t)+b(L−t) = 1.
- Φ(y) = Σψ(y_i), ψ(t) = |t|(L−|t|)/L, is invariant under flips and ψ > 0 for 0 < |t| < L. Choose the target z as the maximizer of σ(cell)·e^{ΛΦ}. Then all points of the support with y_i not small for a small coordinate i of z are negligible. Only pure flips of z are left.
- Pure flips have Euclidean radii different from |z| for suitable L ∈ [1+η/2,1+η] (gap ~η). They are removed by finitely many truncations (interpolation in the radius).
(For L = 1 exactly and n ≥ 3 this is impossible: the 8 points (1,±.7,±.3), (1,±.3,±.7) with signs ±ε_2ε_3 are invisible for all cubes of side 1 containing 0. So the enlargement by η is really needed.)
- Losses are at most exp(η^{−c}). With η_i = η_0λ^i, λ < 1 close to 1, they are paid by growth factors K_i = exp(Bλ^{−ci}); the radii stay ≤ 2D.

## Step 5 (2026-12-30 14:17 PT): Lemma R (radial functions made from truncations) — PROVED

(Improvement over Step 4: instead of Φ = Σψ the number of non-small coordinates is used, all losses are powers of η.)

φ_{a,b}(t) := χ(t/a)χ(b/t), t > 0, so k_{a,b}(x,y) = φ_{a,b}(|x−y|)k(x,y).

**Lemma R.** Let M ∈ ℕ, ω > 0. There are η_0, C (depending on M, ω, χ) such that: let 0 < η ≤ η_0, 1/4 ≤ ρ ≤ 2√n, w := C'η² (C' a given constant), and let ρ_1,…,ρ_M > 0 satisfy |ρ_i−ρ| ≥ γ := η^{5/4}. Then there is g = Σ_jc_jφ_{a_j,b_j} (at most C terms, a_j < b_j) with Σ|c_j| ≤ η^{−C}, supp g ⊂ [e^{−ω}ρ,e^{ω}ρ], |g−1| ≤ 1/4 for |t−ρ| ≤ w, |g| ≤ η^{1/8} for |t−ρ_i| ≤ w, i = 1,…,M.
*Proof.* Let t_0 := max{s : χ(s) = 0} ∈ [1,2), X(s) := χ(t_0e^s): C^∞, X = 0 for s ≤ 0, X > 0 for s > 0. With t = ρe^θ, a = ρe^{−α}/t_0, b = ρt_0e^β: φ_{a,b}(t) = X(θ+α)X(β−θ), support −α ≤ θ ≤ β (α, β > 0, then a < b).
(1) *Independence.* For every ν > 0 and N_1 the functions X, X',…,X^{(N_1)} are linearly independent on (0,ν): a nontrivial relation is a linear ODE with constant coefficients, and X has zero data at s = 0, so X = 0 on (0,ν), a contradiction. So there are α_0,…,α_{N_1} ∈ (0,ν) with det[X^{(i)}(α_j)] ≠ 0.
(2) *Space V.* Fix ν, N_1, these α_j, β = ν/2, and V := span{X(·+α_j)X(β−·)}. By the Leibniz rule and (1), g ↦ (g(0),…,g^{(N_1)}(0)) is an isomorphism V → ℂ^{N_1+1} (the factor X(β−θ) is ≠ 0 at θ = 0). Let ν' ≤ ν'(ν,N_1,χ) be small, and let θ_1,…,θ_{N_1} ∈ [−ν',ν'] be points, listed with multiplicity. A nonzero g ∈ V vanishing at them exists (dimension). Normalise max_i|g^{(i)}(0)| = 1. By Rolle, g^{(i)} has a zero in [−ν',ν'] for i < N_1, so |g^{(i)}(0)| ≤ Cν' for i < N_1, so |g^{(N_1)}(0)| = 1. By the divided-difference formula
(5.1) g(θ) = Π_i(θ−θ_i)·g[θ_1,…,θ_{N_1},θ], g[…] = (1+O(ν'))g^{(N_1)}(0)/N_1! for |θ| ≤ ν' (real and imaginary parts separately).
So g/g(0) = (1+O(ν'))Π_i(θ−θ_i)/(−θ_i), with coefficients bounded by C/Π|θ_i|.
(3) *Choice of the window.* Put N_1 := 3+3²+…+3^M, ν_0 := ω, ν_{q+1} := ν'(ν_q,N_1,χ) (and ≤ ν_q/4). With ϑ_i := log(ρ_i/ρ), by pigeonhole there is q ≤ 2M such that no |ϑ_i| lies in (ν_{q+1}/2,2ν_q] (2M+1 intervals, each point lies in at most two of them). Use ν = ν_q. The points with |ϑ_i| > 2ν_q lie, with their neighbourhoods, outside of supp g. Order the others: f_1 ≤ f_2 ≤ …, f_j := |ϑ_{i_j}| ≥ cη^{5/4}. Give ϑ_{i_j} the multiplicity 3^j (add dummy zeros at distance ν_{q+1}/2 … ν_{q+1} from 0 to reach N_1).
(4) *Estimates.* Near 0, |θ| ≤ Cη²: each factor is 1+O(η²/f_j) = 1+O(η^{3/4}); so |g/g(0)−1| ≤ 1/4 (ν_{q+1} small). Near ϑ_{i_j}: own factor ≤ (Cη²/f_j)^{3^j}; factors with larger or comparable f: ≤ C; factors with smaller f_i: ≤ (Cf_j/f_i)^{3^i}, together ≤ (Cf_j/η^{5/4})^{(3^j−3)/2}. If f_j ≥ η^{5/4}c the product is ≤ C(η²/f_j)^{3^j}(f_j/η^{5/4})^{3^j/2} = Cη^{(11/8)3^j}f_j^{−3^j/2} ≤ Cη^{(3/4)3^j} ≤ η^{1/8}.
The dummy zeros give bounded factors. Σ|c_j| ≤ C/Πf_j^{3^j} ≤ η^{−C}. ∎

## Step 6 (2026-12-30 14:19 PT): Lemma I (sharp isolation) — PROVED

B(r) := {|y|_∞ < r}. All hyperplanes {y_i = const} used are assumed σ-null (arranged in Step 7), so half-open or closed cubes make no difference. |k| ≥ c_0|x−y|^{−n}, k may be ℂ^m-valued.

**Lemma I.** There are η_0, C_2 (depending on n, c_0, C_0, C_1, χ) such that: if 0 < η ≤ η_0 and σ(B(1)∖B(3/4)) ≥ ησ(B(1)) > 0, there is a complex measure μ on triples (Q,a,b), |μ| ≤ η^{−C_2}, with B(η²) ⊂ Q ⊂ B(1+η) for all cubes Q, and |∫T_{a,b}1_Q(x)dμ| ≥ η^{C_2}σ(B(1)) for all |x|_∞ ≤ η².
*Proof.* S := σ(B(1)); A large, e^Λ := η^{−A}; ϱ := 1/⌈η^{−2}⌉. *Lengths:* L_1 < … < L_q in [1+η/2,1+η], multiples of ϱ, with equal gaps Δ ≥ cη/q, q = 2^nq_0+1, q_0 := ⌈C A log(1/η)⌉; so Δ ≥ 16nη^{5/4}.
*Cells for L* (τ := L−1): products of intervals from the partition of (−1,1) into the central one (−τ,τ) and the intervals ±(jϱ,(j+1)ϱ], τ ≤ jϱ < 1. For a cell R: J(R) = central coordinates, I(R) = the others, Φ_L(R) := |I(R)|, z_R = centre (z_i = 0 on J). At most N' ≤ η^{−3n} cells. 𝒞_L := {cells with |z_R| ≥ 1/4}, M(L) := max_{𝒞_L}σ(R)e^{ΛΦ_L(R)}. Cells meeting B(1)∖B(3/4) are in 𝒞_L, so η^{3n+1}S ≤ M(L) ≤ e^{nΛ}S.
(1) *M(L') ≤ 2M(L) for L < L'.* Let R' be a maximizer for L' and R'_L := {y ∈ R' : |y_i| < L−1, i ∈ J(R')}. The other L-cells in R' have Φ_L ≥ Φ_{L'}(R')+1. If σ(R'_L) < ½σ(R'), then ½σ(R') ≤ N'M(L)e^{−Λ(Φ_{L'}(R')+1)}, so M(L') ≤ 2N'e^{−Λ}M(L) ≤ M(L).
(2) By pigeonhole there are k_0, k_1 = k_0+2^n with M(L_{k_1}) ≥ ½M(L_{k_0}). Let R' be a maximizer for L' := L_{k_1}, I := I(R'), J := J(R'), T_i (i ∈ I) its intervals, z its centre. For k_0 ≤ k < k_1, L = L_k: M(L) ≤ 2M(L_{k_0}) ≤ 4M(L'), so σ(R'_L) ≥ ½σ(R') by (1) (else M(L') ≤ 8N'e^{−Λ}M(L')). With R_L := R'_L, for all cells R ∈ 𝒞_L:
(6.1) σ(R)e^{ΛΦ_L(R)} ≤ 8σ(R_L)e^{Λ|I|}, and σ(R_L) ≥ ½e^{−nΛ}η^{3n+1}S ≥ η^{C}S.
(3) *Gap.* f_{I'}(L) := Σ_{i∈I'}(L−2|z_i|), ∅ ≠ I' ⊂ I, has slope ≥ 1 in L, so |f_{I'}(L_k)| < Δ/2 for at most one k. There are < 2^n sets I' and 2^n numbers k. Fix k with |f_{I'}(L_k)| ≥ Δ/2 for all I'; L := L_k, τ := L−1.
(4) *Test functions.* For i ∈ I, d_i := 1_{T_i} − 1_{T_i−L·sgn z_i} is a difference of two windows of length L; for i ∈ J, b := the average of 1_{(−s,L−s]} over s ∈ [τ,1]: 0 ≤ b ≤ 1, b = 1 on |t| < τ, b = 0 on |t| ≥ 1. G(y) := Π_Id_i(y_i)Π_Jb(y_i) is a superposition of 1_Q with mass ≤ 2^n, B(η²) ⊂ Q ⊂ B(1+η). For t ∈ T_i we have |t| ∈ [L'−1,1] and L−|t| ∈ [τ,1]. So supp G ⊂ B(1), and |y_i| ≥ τ for i ∈ I on supp G.
(5) *Case |z| ≥ 1/3.* ρ := |z|, ρ_{I'}² := ρ²+Lf_{I'}(L) = Σ_{I∖I'}z_i²+Σ_{I'}(L−|z_i|)², |ρ_{I'}−ρ| ≥ η^{5/4}. Take g from Lemma R (M = 2^n, ω small) for ρ and the ρ_{I'} and F(x) := ∫G(y)g(|x−y|)k(x,y)dσ(y), |x|_∞ ≤ η². If the integrand is ≠ 0, y lies in a cell of 𝒞_L. Three classes:
 (α) |y_i| ≥ τ for some i ∈ J: the cell has Φ_L ≥ |I|+1, by (6.1) all these cells together have mass ≤ 8N'e^{−Λ}σ(R_L). (β_{I'}), I' ≠ ∅: |y_i| < τ on J, y_i ∈ T_i for i ∈ I∖I', y_i ∈ T_i−L·sgn z_i for i ∈ I': one cell, Φ_L = |I|, mass ≤ 8σ(R_L), and ||x−y|−ρ_{I'}| ≤ C'η² (if ρ_{I'} is near the window), so |g| ≤ η^{1/8}. (β_∅) = R_L: G = 1, |g−1| ≤ 1/4, |y−z| ≤ Cη.
 With e := k(0,z)/|k(0,z)|: Re⟨F(x),e⟩ ≥ ½|k(0,z)|σ(R_L) − C(η^{−C}N'e^{−Λ}+η^{1/8})σ(R_L) ≥ cσ(R_L) for A large, η ≤ η_0.
(6) *Case 1/4 ≤ |z| < 1/3.* Take g = φ_{a,b}/φ_{a,b}(ρ) with support in [e^{−ω}ρ,e^ωρ]. A flipped coordinate has |y_i| ≥ L−1/3 > 2/3−η², outside of supp g. So y_i ∈ T_i on I, and |y_J|² ≤ C(ω+η), so |y−z| ≤ C(ω+η)^{1/2}: k(x,y) is close to k(0,z), G, g ≥ 0, and G = 1, g ≥ ½ on R_L. So Re⟨F(x),e⟩ ≥ cσ(R_L).
In both cases |F| ≥ cσ(R_L) ≥ η^{C_2}S, and F = ∫T_{a,b}1_Q dμ with |μ| ≤ 2^nη^{−C}. ∎

## Step 7 (2026-12-30 14:19 PT): Theorem N1 (single-cube A_p from the local tests) — PROVED

**Theorem N1.** Let |k| ≥ c_0|x−y|^{−n}, σ, w without common point masses, and ‖1_QT_{a,b}1_Q‖_{L^p(w)} ≤ 𝒬σ(Q)^{1/p} for all cubes Q, 0 < a < b (only this one inequality). Then
(7.1) σ(Q)^{p−1}w(Q) ≤ C𝒬^pℓ(Q)^{np} for all cubes Q, C = C(n,p,c_0,C_0,C_1,χ).

*Proof.* Normalise 𝒬 = 1 (replace w by a multiple). For x_0 ∈ ℝⁿ put S(r) := σ(x_0+B(r)), W(r) := w(x_0+B(r)). Lemma I, scaled (r^nk(x_0+rx,x_0+ry) has the same constants), Minkowski's inequality in L^p(w) and the test give:
(7.2) if S(r)−S(3r/4) ≥ ηS(r) > 0 and η ≤ η_0, then S(r)r^{−n}W(η²r)^{1/p} ≤ η^{−2C_2}S((1+η)r)^{1/p}.
Fix Q with σ(Q)w(Q) > 0, D := ℓ(Q)(1+δ), δ ∈ (0,1) generic. Parameters: η_i^{(l)} := η_0λ^i(l+1)^{−2} (i, l ≥ 0), λ < 1 and η_0 so small that Π_i(1+η_0λ^i) ≤ 7/6 and η_0Σ(l+1)^{−2} ≤ ½; K large (chosen last).

*Algorithm for x_0 ∈ Q.* D^{(0)} := D. Given D^{(l)}: r_0 := D^{(l)}, r_{i+1} := (1+η_i^{(l)})r_i ≤ (7/6)D^{(l)}. As σ is locally finite and S(D^{(l)}) > 0, there is a first i with S(r_{i+1}) ≤ KS(r_i); then S(r_i) ≥ K^iS(D^{(l)}). Call it i_l, r := r_{i_l}, η := η_{i_l}^{(l)}.
 If S(r)−S(3r/4) ≥ ηS(r): stop. Otherwise D^{(l+1)} := 3r/4 ≤ (7/8)D^{(l)}, and S(D^{(l+1)}) ≥ (1−η_0(l+1)^{−2})K^{i_l}S(D^{(l)}).
If the algorithm never stops, then S(D^{(l)}) ≥ ½S(D) ≥ ½σ(Q) for all l and D^{(l)} → 0, so x_0 is an atom of σ. The atoms of σ are countably many and none is an atom of w, so for w-almost every x_0 ∈ Q the algorithm stops.

*Choice of x_0.* The radii ϱ = η²r at which W is needed are determined by finite sequences (i_0,…,i_l). Let κ_0 ∈ (0,1) be so small that (7/8)^{n(p−1)} ≤ (1−κ_0)², v_0 := 1−κ_0, v_i := κ_02^{−i} (i ≥ 1), and θ_ϱ := ¼3^{−n}(l+1)^{−2}v_{i_0}⋯v_{i_l}; Σθ_ϱ ≤ ½3^{−n}. For E_ϱ := {x ∈ Q : w(x+B(ϱ)) < θ_ϱ(ϱ/D)^nw(Q)} cover Q by ≤ (3D/ϱ)^n cubes of side < ϱ; each one that meets E_ϱ has w-mass < θ_ϱ(ϱ/D)^nw(Q). So w(∪E_ϱ) ≤ ½w(Q), and there is x_0 ∈ Q∖∪E_ϱ for which the algorithm stops. (All hyperplanes used are σ-null for this x_0: for fixed x_0 only countably many δ are bad, so by Fubini a.e. δ is good for w-a.e. x_0.)

*Estimate.* Let it stop at level l, i := i_l. (7.2) and S(r_{i+1}) ≤ KS(r) give S(r)^{p−1}W(η²r) ≤ Kη^{−2pC_2}r^{np}. Insert S(r) ≥ ½K^{i_0+…+i_l}σ(Q), W(η²r) ≥ θ_ϱ(η²r/D)^nw(Q), r ≤ (7/6)D^{(l)} ≤ (7/6)(7/8)^lD:
σ(Q)^{p−1}w(Q) ≤ C K D^{np}·η^{−2pC_2−2n}(l+1)²·(7/8)^{ln(p−1)}Π_{k≤l}(v_{i_k}^{−1}K^{−(p−1)i_k}).
For k < l: (7/8)^{n(p−1)}v_{i_k}^{−1}K^{−(p−1)i_k} ≤ 1−κ_0 (clear for i_k = 0; for i_k ≥ 1 if K^{p−1} ≥ 4/κ_0). For k = l: η^{−2pC_2−2n} = [η_0λ^i(l+1)^{−2}]^{−2pC_2−2n}, and λ^{−(2pC_2+2n)i}v_i^{−1}K^{−(p−1)i} ≤ C if K is large. So the right side is ≤ C_KD^{np}(l+1)^{C}(1−κ_0)^l ≤ C'D^{np}. ∎

**Corollary 7.1 (p = 2).** (A₂) σ(Q)w(Q) ≤ C𝒬²ℓ(Q)^{2n} for all cubes Q. In particular (A2'') of Report A, Step 9.
**Corollary 7.2.** If σ(Q_0) > 0 and w(Q_0) > 0, then σ(tQ_0) + w(tQ_0) ≤ C(Q_0)t^{C} for t ≥ 1 (apply (7.1) to tQ_0). So the measures grow at most like a power.

## Step 8 (2026-12-30 14:22 PT): Theorem L, part 1: reduction and close cubes — PROVED

**Hypotheses.** T = T_{a,b} scalar, fixed. (H1) local quadratic tests with constant 𝒬_c for T and T*. (H2) for m ≥ 1 and finite families of disjoint pairs S_i, S'_i of cubes of equal side s_i in a common cube of side 2^ms_i: ‖(Σ|c_i|²(σ(S_i)s_i^{−n})²1_{S'_i})^{1/2}‖_{L^p(w)} ≤ C_m𝒜‖(Σ|c_i|²1_{S_i})^{1/2}‖_{L^p(σ)}, and the dual inequality. (H3) σ(Q)^{p−1}w(Q) ≤ C𝒜^pℓ(Q)^{np} for all cubes.
In B7-S2, (H2) is immediate from the definition of 𝒜 (x ∈ S'_i is not in S_i), and (H3) follows with R_1 = Q: σ(Q∖{x}) ≥ ½σ(Q) except for at most two atoms x of σ, which are w-null. Normalise 𝒜+𝒬_c ≤ 1.
**Claim (Theorem L).** ‖T‖_{L^p(σ)→L^p(w)} ≤ C(n,p,C_j).

**A priori norm.** N(Q) := ‖1_QT1_Q‖_{L^p(σ)→L^p(w)} ≤ Ca^{−n}σ(Q)^{1/p'}w(Q)^{1/p} ≤ C_aℓ(Q)^n by (H3). So for each cube Q_* there are arbitrarily large t with N(3tQ_*) ≤ 3^{n+1}N(tQ_*) (if N(Q_*) > 0). It suffices to bound N(Q_0) for such Q_0 := tQ_*. Take f, g bounded, supported in Q_0, ‖f‖_p = ‖g‖_{p'} = 1, |⟨Tf,g⟩| ≥ ½N(Q_0), and N := N(3Q_0) ≤ 3^{n+1}N(Q_0).

**Grids.** 𝒟, 𝒟', 𝒟'' independent random grids (Report A, Step 9), 2^L ≤ ℓ(Q_0) < 2^{L+1}. f is expanded in 𝒟 (σ), g in 𝒟' (w), from side 2^L down to 2^{−N_1}; the top averages f_Q1_Q, g_{Q'}1_{Q'} are counted as differences of the generation above. All pieces live in 3Q_0. N_1 → ∞ at the end (dominated convergence, T is bounded on bounded functions with support in 3Q_0).
J ∈ 𝒟' is *good* if dist(J,∂P) ≥ 2^{−γd}ℓ(P) for all P ∈ 𝒟 with ℓ(J) = 2^{−d}ℓ(P), d ≥ r, ℓ(P) ≤ 2^L; I ∈ 𝒟 good: the same with 𝒟'. Top averages count as good. P(bad) ≤ ε_r → 0.
(8.1) *If ξ_k(x) ∈ {0,1} are random with 𝔼ξ_k(x) ≤ ε, A_k(x) ≥ 0 not random: 𝔼‖(ΣA_kξ_k)^{1/2}‖_p^p ≤ ε^{min(1,p/2)}‖(ΣA_k)^{1/2}‖_p^p* (Jensen for p ≤ 2; for p > 2 (ΣA_kξ_k)^{p/2} ≤ (ΣA_k)^{p/2−1}ΣA_kξ_k).
With Burkholder's inequality: 𝔼‖f_bad‖_p, 𝔼‖g_bad‖_{p'} ≤ Cε_r^ϑ, ϑ = ϑ(p) > 0. So 𝔼|⟨Tf,g⟩−⟨Tf_good,g_good⟩| ≤ Cε_r^ϑN.

**Close pairs.** Let 𝒫 be a family of pairs (I',J'), I' ∈ 𝒟, J' ∈ 𝒟' (children of good I, J, or top cubes), sides comparable up to 2^{r+1}, both in a cube of side ≤ C2^rℓ(J'), each cube in at most C_r pairs; Δ_If = Σc_{I'}1_{I'}, Δ_Jg = Σd_{J'}1_{J'}.
**Lemma 8.1.** 𝔼|Σ_𝒫c_{I'}\bar d_{J'}⟨T1_{I'},1_{J'}⟩| ≤ C(r,δ,δ') + (C_rδ^ϑ+C_{r,δ}δ'^ϑ)N for all dyadic δ, δ' ∈ (0,1/8).
*Proof.* Split 𝒫 into C_r families with a fixed ratio of the sides, in which I' and J' determine each other. s := δmin(ℓ(I'),ℓ(J')); S, S' ∈ 𝒟'' of side s; distances in |·|_∞. A := ∪{S∩I' : dist(S,∂J') ≤ 8s}, B := ∪{S∩J' : dist(S,∂I') ≤ 8s}, I'_r := I'∖A, J'_r := J'∖B:
⟨T1_{I'},1_{J'}⟩ = ⟨T1_A,1_{J'}⟩ + ⟨T1_{I'_r},1_B⟩ + Σ_{S,S'}⟨T1_{S∩I'_r},1_{S'∩J'_r}⟩.
If S = S', or S, S' are neighbours, and both sets are not empty, then S and S' are full cubes contained in I'∩J' (no boundary of I' or J' is within 6s of them). For neighbours split S' = S'_°∪(S'∩V), V := {x : dist(x,∂S'') < δ's for the S'' ∈ 𝒟'' of side s that contains x}. Four types of terms:
(a) *Small sets* A; B; S'∩V. With independent random signs ε, |Σc\bar d⟨T1_E,1_F⟩| = |𝔼_ε⟨T(Σεc1_E),Σεd1_F⟩| ≤ CN‖(Σ|c|²1_E)^{1/2}‖_p‖(Σ|d|²1_F)^{1/2}‖_{p'} (Khintchine). A lies in the 9s-layer of the boundary of 𝒟' (cubes of side ℓ(J')), which is independent of 𝒟 and c; |c_{I'}| for good I is ≤ the coefficient of f. B: the same with 𝒟; V: independent of 𝒟, 𝒟'. By (8.1): the terms with N.
(b) *Diagonal* S = S' ⊂ I'∩J': Σ|c||d|∫_S|T1_S|dw ≤ ‖(Σ|c|²1_S|T1_S|²)^{1/2}‖_{L^p(w)}‖(Σ|d|²1_S)^{1/2}‖_{p'} ≤ C𝒬_c.
(c) *Separated* E ⊂ I', F ⊂ J', dist(E,F) ≥ δ's: cover E by cubes I'' ∈ 𝒟, I'' ⊂ I', F by J'' ∈ 𝒟', J'' ⊂ J' of the same side ≤ δ's/4; |⟨T1_E,1_F⟩| ≤ C(δ's)^{−n}Σσ(I'')w(J''), I''∩J'' = ∅. Cauchy–Schwarz and (H2): ≤ C(r,δ,δ')𝒜. ∎

## Step 9 (2026-12-30 14:23 PT): Theorem L, part 2: all other pairs, end of the proof — PROVED

By symmetry (T,σ,w,p) ↔ (T*,w,σ,p') let p ≥ 2; then only the first inequality in (H2) is used (also in Lemma 8.1). The grids 𝒟, 𝒟' are fixed now; f, g stand for f_good, g_good.

**Weights.** For p = 2 put u = U = 1; (H2) and (H3) give σ(S)w(S') ≤ C_ms^{2n} for the pairs in (H2). For p > 2 Report A, Corollary 11.3, with the following changes: the maximal function is the maximum of those of 𝒟 and 𝒟', so (W1), (W2) hold on all cubes of both grids, for u with respect to w and for U with respect to σ; Lemma 11.2 is applied to the *local* tests and to (H2). Result, with q = (p/2)':
(a) ∫|g|²u^{−1}dw ≤ 2‖g‖²_{p'}, ∫|φ|²U dσ ≤ C‖φ‖_p²; (b) ∫_P|T1_P|²u dw ≤ C∫_PU dσ, ∫_P|T*1_P|²U^{−1}dσ ≤ C∫_Pu^{−1}dw for P in 𝒟 or 𝒟';
(c) ∫_{P''}U^{−1}dσ·∫_{P'}u dw ≤ Cℓ(P')^{2n} for disjoint cubes P', P'' of equal side of one of the grids that are siblings, or top cubes in 3Q_0 ((H2) and (W1) on P'').
(a), (b), (c) are symmetric under (T,σ,U,w,u) ↔ (T*,w,u^{−1},σ,U^{−1}). By (Fa) the L²(Uσ)-norm of f_good is ≤ C‖f‖_p (martingale multiplier), and ‖g_good‖_{p'} ≤ C‖g‖_{p'}.

**Classes of pairs** (I,J), I ∈ 𝒟, J ∈ 𝒟' good: (A) ℓ(J) ≤ 2^{−r−1}ℓ(I); (B) ℓ(I) ≤ 2^{−r−1}ℓ(J); (C) the others. (B) is (A) for T*. If 2^rℓ(J) ≤ 2^L, the good J lies in a cube Q(J) ∈ 𝒟 of side 2^rℓ(J). In (C) call (I,J) close if I ⊂ Q(J), or if 2^rℓ(J) > 2^L. Close pairs form a family 𝒫 as in Step 8.
*Separated pairs:* I∩Q(J) = ∅ in (A) or (C). Let P_1 ⊃ Q(J), P_2 ⊃ I be siblings in 𝒟 or different top cubes, a = d(J,P_1) ≥ r, b = d(I,P_2) ≤ a+r+1. The estimate of Report A, Steps 9 (ii) and 12, applies: it uses ∫Δ_Jg dw = 0, dist(J,P_1^c) ≥ 2^{−γa}ℓ(P_1) (J good for 𝒟), Σ_{J⊂P_1}∫_Ju dw ≤ ∫_{P_1}u dw and (c). The sum over a, b is Σ(a+r+2)2^{−a/2} ≤ C_r. The same for the children of I that do not contain J, if J ⊂ I in (A). (Top averages of g have ℓ(J) = 2^L, so they occur only in (B) and in close pairs.)
*Core:* what remains of (A) is Σ_{J good}Σ_{P∈𝒟,P⊃Q(J)}Δf_P⟨T1_P,Δ_Jg⟩ (Δf_P := f_P for top cubes P).

**The core for two grids.** This is Report A, Theorem C (Steps 7, 8, weighted form Step 12, core 1.–5.) with leaves (J,i), J ∈ 𝒟' good for 𝒟, adapted Haar functions h_{J,i} of 𝒟' and locations Q(J) ∈ 𝒟. I checked every place where J enters: (F1) uses dist(J,P'^c) ≥ 2^{−γd(J,P')}ℓ(P') for P' ∈ 𝒟, that is goodness for 𝒟; (X2) uses that the J with Q(J) = R are disjoint subsets of R; Σ|G_{J,i}|² ≤ C∫|g|²u^{−1}dw and (b) use (Fc) in 𝒟'; everything else (stopping cubes, Λ_P, ρ_P, f̃^S, Theorem A) concerns cubes of 𝒟 only.
**Only local tests are needed:** if Q(J) ⊂ P, then ⟨T1_P,h_{J,i}⟩ = ⟨1_PT1_P,h_{J,i}⟩, so Σ_{Q(J)⊂P}u_{J,i}|⟨T1_P,h_{J,i}⟩_w|² ≤ C∫_P|T1_P|²u dw ≤ C∫_PU dσ.
So the core is ≤ C‖f‖_{L²(Uσ)}‖g‖_{L²(u^{−1}w)} ≤ C‖f‖_p‖g‖_{p'}.

**End of the proof of Theorem L.** With Step 8: ½N(Q_0) ≤ Cε_r^ϑN + C(r,δ,δ') + (C_rδ^ϑ+C_{r,δ}δ'^ϑ)N and N ≤ 3^{n+1}N(Q_0). Choose r (after γ from Report A), then δ, then δ' so that the terms with N are ≤ ¼N(Q_0). So N(Q_0) ≤ C for arbitrarily large Q_0 = tQ_*, hence ‖T‖ ≤ C. ∎

**B7-S2 is PROVED** (Theorem L for the m components, Step 2 for the converse). **B7-S1 = B8-S2 is PROVED:** for p = 2, (H2) and (H3) follow from (A₂) in Corollary 7.1, with 𝒜 ≤ C𝒬.

## Step 10 (2026-12-30 14:24 PT): Theorem N2 (removal of 𝒜 for all p), B8-S1 — PROVED

**Theorem N2.** Let |k| ≥ c_0|x−y|^{−n}, σ, w without common point masses, 1 < p < ∞, 𝒬 as in B8-S1. Then (H2) and (H3) of Step 8 hold with 𝒜 replaced by C𝒬. (For p > 2 the first inequality in (H2), for p < 2 the dual one; this is what Step 9 uses.)
For p = 2 this is Corollary 7.1. By symmetry p > 2; 𝒬 = 1. (H3) is Theorem N1. It remains: for every bounded u_0 ≥ 0 with bounded support, ‖u_0‖_{L^q(w)} ≤ 1, q = (p/2)', and every finite set of pairs (S,S') as in (H2) there is U ≥ 0, ‖U‖_{L^q(σ)} ≤ C, with
(10.1) (σ(S)s^{−n})²∫_{S'}u_0dw ≤ C_m∫_SU dσ.
(Then ∫Σ|c_i|²(σ(S_i)s_i^{−n})²1_{S'_i}u_0dw ≤ C_m∫Σ|c_i|²1_{S_i}U dσ ≤ C‖Σ|c_i|²1_{S_i}‖_{L^{p/2}(σ)}; take the supremum over u_0.) Let σ, w ≠ 0.

**Lemma 10.1 (isolation with enlargement).** There are A, C with: for cubes R, R' of side ϱ with centres y_0, x_0, t = |x_0−y_0| ≥ Aϱ, there are 0 < a < b and at most 2^n cubes Q ⊃ R' of side 4t, contained in the cube of side C_nt around x_0, with t^{−n}σ(R) ≤ CΣ_Q|T_{a,b}1_Q(x)| for x ∈ R'; the same for T*.
*Proof.* Small η = η(n,c_0,C_1), A = η^{−2}, v = y_0−x_0, I = {i : |v_i| ≥ ηt} ≠ ∅, say v_i > 0 on I, T_i = (c_i−ϱ,c_i] the i-th side of R. Take Q with i-th side (c_i−4t,c_i] or (c_i−ϱ−4t,c_i−ϱ] for i ∈ I, and (x_{0,i}−2t,x_{0,i}+2t] for i ∉ I. All contain R'. The alternating sum G of the 1_Q is Π_I(1_{T_i}−1_{T_i−4t})(y_i)·Π_{i∉I}1_{|y_i−x_{0,i}|<2t}. With t_0 as in Lemma R, a = t/4, b = t_0(1+η)t: φ_{a,b}(|x−y|) ≠ 0 only for |x−y| < (1+η)t; so no y_i lies in T_i−4t (there |x−y| ≥ 2t). So y_i ∈ T_i on I, |x−y| ≥ (1−Cη²)t, hence |y_i−x_i| ≤ Cη^{1/2}t for i ∉ I and |y−y_0| ≤ Cη^{1/2}t: k(x,y) is close to k(x_0,y_0), G ≥ 0, φ_{a,b} ≥ 0, and φ_{a,b} ≥ c_η on R. ∎

**Weights.** Let 𝒢 be the union of C_n dyadic grids such that every cube K lies in some K̃ ∈ 𝒢 with ℓ(K̃) ≤ C_nℓ(K). Let u ≥ u_0 be the majorant of Report A, Lemma 11.1 (maximal function over all grids of 𝒢); then also ‖u‖_∞ ≤ C‖u_0‖_∞. Let Q_1 be a cube that contains supp u_0 and all S, S', with σ(Q_1)w(Q_1) > 0, and Q^{(j)} := C_5^jQ_1. Let R, R' run through the dyadic subcubes of cubes of 𝒢, and take the countably many triples (Q,a,b) of Lemma 10.1 for T and T*. For each E ∈ ℕ there is U = U_E ∈ 𝒲(σ;K,η_*) (on 𝒢), ‖U‖_q ≤ C, U ≥ ε_E := (1+σ(Q^{(E)}))^{−1/q} on Q^{(E)}, with
(10.2) ∫_Q|T_{a,b}1_Q|²u dw ≤ C∫_QU dσ, ∫_Q|T*_{a,b}1_Q|²U^{−1}dσ ≤ C∫_Qu^{−1}dw for these triples.
(Report A, Lemma 11.2 for the local tests with different truncations; for countable families pass to a weak limit in L^q(σ): the first inequality is linear, the second is convex and weakly lower semicontinuous in U.)

**Self-improvement.** σ_U := Uσ, σ^♮ := U^{−1}σ, w_u := uw, w^♮ := u^{−1}w, A^♮(P) := σ^♮(P)w_u(P)ℓ(P)^{−2n} for P ∈ 𝒢. Let R, R' ⊂ P be as in Lemma 10.1, P̃ ∈ 𝒢 the cube that contains all Q, ℓ(P̃) ≤ Ct, r := σ(R)/σ(P̃), r' := w(R')/w(P̃), β := σ^♮(R)w_u(R')t^{−2n}. (10.2) and Lemma 10.1: σ(R)²t^{−2n}w_u(R') ≤ Cσ_U(P̃), w(R')²t^{−2n}σ^♮(R) ≤ Cw^♮(P̃). With (W1) on P̃:
β ≤ Cσ^♮(P̃)σ_U(P̃)/σ(R)² ≤ Cr^{−2}, β ≤ Cw_u(P̃)w^♮(P̃)/w(R')² ≤ Cr'^{−2}; and by (W2) β ≤ Cr^{η_*}r'^{η_*}A^♮(P̃).
With min(r,r') this gives β ≤ CA^♮(P̃)^θ, θ := 2/(2+η_*) < 1.
Whitney decomposition of P×P minus the diagonal (the diagonal has σ×w measure Σσ({x})w({x}) = 0): at scale 2^{−j}ℓ(P) there are ≤ C2^{jn} pairs. So
(10.3) A^♮(P) ≤ C_6Σ_{j≥0}2^{−jn}sup{A^♮(P̃)^θ : P̃ ∈ 𝒢, 2^{−j}ℓ(P) ≤ ℓ(P̃) ≤ C2^{−j}ℓ(P), P̃ ⊂ C_5P}.

**A priori bound and iteration.** By (H3), σ(P)w(P) = (σ(P)^{p−1}w(P))^{p'−1}w(P)^{2−p'} ≤ Cℓ(P)^{np'}w(P)^{2−p'}. By Corollary 7.2, w(Q^{(E)}) and ε_E^{−1} are ≤ H^{E}. So for P ⊂ Q^{(E)}: A^♮(P) ≤ ε_E^{−1}‖u‖_∞σ(P)w(P)ℓ(P)^{−2n} ≤ H_1^{E}ℓ(P)^{−τ}, τ := n(2−p') < n, H_1 independent of E.
Insert into (10.3) E times (each step enlarges the region by C_5): for P ⊂ Q_1, A^♮(P) ≤ C_7^{1/(1−θ)}H_1^{Eθ^E}ℓ(P)^{−τθ^E}, where C_7 := C C_6Σ_j2^{−j(n−τ)}. As E → ∞ the last two factors tend to 1. So for E large A^♮(P) ≤ C for the finitely many P that are needed.
Finally S, S' ⊂ P ∈ 𝒢, ℓ(P) ≤ C2^ms: σ(S)²w_u(S') ≤ σ_U(S)σ^♮(S)w_u(S') ≤ σ_U(S)A^♮(P)ℓ(P)^{2n} ≤ C_ms^{2n}σ_U(S), and u ≥ u_0. This is (10.1). ∎

**B8-S1 is PROVED:** Theorem N2 and Theorem L (Steps 8, 9; 𝒬_c(T_{a,b}) ≤ 𝒬) give sup‖T_{a,b}‖ ≤ C𝒬; Corollary 2.2 is the converse. (Theorem N2 also gives 𝒜-free B7-S2 if the truncations in the tests may differ.)

## Step 11 (2026-12-30 14:26 PT): order of the constants, sources, self-check

**Order.** Steps 5 to 7: ω (from n, c_0, C_1) → constants of Lemma R → A → η_0, C_2 → λ, κ_0 → K. Steps 8, 9: m, θ, κ, γ (Report A, Step 14) → r → δ → δ'. Step 10: η, A of Lemma 10.1 → K, η_*, θ → C_7; E (number of iterations) last, it does not enter the constants. All depend on n, p, m, c_0, C_j and the fixed χ only.

**What is used.** Report A (my own reconstruction: Theorem A, Theorem C, weights, (Fa) to (Fc)), so everything here is as reliable as that report. Published: Burkholder's and Khintchine's inequalities, Marcinkiewicz–Zygmund extension, Sion's minimax theorem, Thiele–Treil–Volberg (Adv. Math. 285 (2015), Theorem 3.1), random grids and surgery with an a priori norm (Nazarov–Treil–Volberg). No unrefereed preprint.

**Not opened:** the key lemma in the B7 file (line 9 on). No level 2 hint for B8 was requested. Level 1.

**Self-check.** Steps 5 to 9 were re-read in the saved file after writing (one correction: the number of scales in Lemma R, 2M+1 instead of M+1); Step 10 was checked once. Three combinatorial claims were tested by a random program without violation: the invisible 8-point configuration in Step 4, the stability of [L'−1,1] under flips in Lemma I (4), the full-cube claim for neighbours in Lemma 8.1. No numerical test of the theorems themselves. Nobody else has checked the proofs.
**To audit first:** Lemma I (choice of L and the maximizer, (6.1), class (β)), Lemma R (4), the algorithm in Step 7, the statement in Step 9 that Theorem C holds for two grids, (10.3) and its iteration.
