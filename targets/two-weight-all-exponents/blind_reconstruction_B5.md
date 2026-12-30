Curated by Paata Ivanisvili

# Blind reconstruction B5, statements S1 to S3 (file n017_B5_blind_statements.md)

Input md5: 0e231d5e887035280c675d3bc310ae91. Started 2026-12-30 11:42 PT.
Read so far: lines 1 to 11 of the statement file (level 1 part). The key lemmas (line 12 on) are NOT opened. No other file on this topic was opened.

## Verdict table (updated as I go)

| Statement | Verdict | Level |
|---|---|---|
| S1a: Ω = exp(−1/sin²t), n = 2, p = 2 | answer NO (polynomials do not decide), PROVED (Step 4) | 1 |
| S1b: Ω = sin²t, n = 2, p = 2 | answer YES (polynomials decide), PROVED by quoting (Q2) (Step 4) | 1 |
| S2: Ω real-analytic, p irrational | PROVED: exactly the Ω without zeros (Step 2) | 1 |
| S3: flat log-concave zero, p = 2 | PROVED: polynomials do not decide (Step 3) | 1 |

## Theorems that may be quoted (positive halves)

- (Q1) Kernels without zeros, every 1 < p < ∞: the quadratic tests on indicators of cubes imply sup‖T_{a,b}‖ < ∞.
- (Q2) p = 2, kernel = polynomial times a kernel without zeros: the tests of some degree D imply sup‖T_{a,b}‖ < ∞.

## Log

- 2026-12-30 11:42 PT skeleton saved.

## Step 1 (2026-12-30 11:47 PT): Tools — PROVED

C_D etc. denote constants that do not depend on the block size N. 0 ≤ χ ≤ 1, so |k_{a,b}(x,y)| ≤ |F(x−y)| ≤ ‖Ω‖_∞|x−y|^{−n}.

**Lemma 1 (gluing blocks).** Let D, C_0 be fixed. For every m let σ^{(m)}, w^{(m)} be finite sums of point masses with disjoint supports such that the tests of degree D hold for them (T and adjoint, all a, b) with constant C_0, and sup_{a,b}‖T_{a,b}‖_{L^p(σ^{(m)})→L^p(w^{(m)})} ≥ m. Then polynomials of degree D do not decide for (Ω,p).
*Proof.* Translations of both measures change nothing (q(·+z) is again a polynomial of degree ≤ D). Choose translations z_m one after the other, so far apart that the supports are disjoint, only finitely many meet a bounded set, and for m ≠ m' the norm of T_{a,b}: L^p(σ^{(m)}) → L^p(w^{(m')}), which is ≤ ‖Ω‖_∞dist^{−n}σ^{(m)}(ℝⁿ)^{1/p'}w^{(m')}(ℝⁿ)^{1/p}, is ≤ 2^{−m−m'}. Let σ, w be the sums (locally finite, no common point masses).
Take cubes R_i and polynomials q_i. The diagonal part (block m of σ to block m of w): the p-th powers of the left sides add up over m, and so do the p-th powers of the right sides; constant C_0. The off-diagonal part is an operator of norm ≤ Σ2^{−m−m'} ≤ 1, and so is its ℓ²-valued extension (Marcinkiewicz–Zygmund). So the tests of degree D hold with C_0 + 1; the same for the adjoint. But ‖T_{a,b}‖ ≥ its norm from block m to block m, so the supremum is ∞. ∎

A cube is convex. So if the points of a block of σ (or of w) lie on a line z + ℝb, then the points in a cube R are consecutive, and q|_{line} is a polynomial of degree ≤ D of one variable.

**Lemma 2 (equidistant points).** Let s_j = s_0 + jh (h > 0), b_j > 0 with b_{j+1} ≥ 2b_j for all j (or b_{j+1} ≤ b_j/2 for all j). For every polynomial q, deg q ≤ D, and every finite interval I of indices: Σ_{j∈I}b_j|q(s_j)| ≤ C_D max_{j∈I}b_j|q(s_j)|.
*Proof.* By reflection let b_j increase, let m = max I, A = max_I b_j|q(s_j)|. The last D+1 terms give ≤ (D+1)A. For j ∈ I, j < m−D, Lagrange interpolation at s_{m−D},…,s_m gives |q(s_j)| ≤ (m−j)^DΣ_{i=0}^{D}|q(s_{m−i})|, and b_j ≤ 2^{−(m−D−j)}b_{m−i}. So b_j|q(s_j)| ≤ (D+1)(m−j)^D2^{−(m−D−j)}A. Sum over j. ∎

**Lemma 3 (geometric points).** Let ϑ ∈ ℝ∖{0,1,…,D}. For all polynomials q, deg q ≤ D, and all finite intervals I ⊂ ℤ, with c_j := 2^{jϑ}q(2^{−j}): Σ_{j∈I}|c_j| ≤ C(D,ϑ)max_{j∈I}|c_j|.
*Proof.* c_j = Σ_{k=0}^{D}q_kρ_k^j, ρ_k = 2^{ϑ−k}: distinct, positive, ≠ 1. This class of sequences is invariant under shifts, so I = {0,…,L}; L < D is trivial. Put q'_k := q_kρ_k^L if ρ_k > 1 and q'_k := q_k if ρ_k < 1. Claim: max_k|q'_k| ≤ C max_I|c_j| with C = C(D,ϑ). If not, there are L_ν and coefficients with max_k|q'_k| = 1 and max_I|c_j| → 0; pass to convergent q'_k.
If L_ν is bounded, let it be constant ≥ D: contradiction, as (q_k) ↦ (c_0,…,c_L) is injective (Vandermonde). If L_ν → ∞, then for each fixed j: c_j → Σ_{ρ_k<1}q'_kρ_k^j = 0 and c_{L_ν−j} → Σ_{ρ_k>1}q'_kρ_k^{−j} = 0, so all limits q'_k vanish (Vandermonde), contradiction.
Finally Σ_I|c_j| ≤ Σ_{ρ_k<1}|q'_k|/(1−ρ_k) + Σ_{ρ_k>1}|q'_k|/(1−ρ_k^{−1}). ∎
(If ϑ = k ∈ {0,…,D}, the lemma is false: q(s) = s^k gives c_j ≡ 1. This is why p = 2 is different.)

## Step 2 (2026-12-30 11:48 PT): S2 — PROVED (level 1)

**Answer.** Let Ω ≢ 0 be real-analytic, p irrational. Polynomials decide for (Ω,p) if and only if Ω has no zero on S^{n−1}.

**No zeros ⟹ decide.** F is smooth on ℝⁿ∖{0}, homogeneous of degree −n, |F(v)| ≥ c_0|v|^{−n}. This is (Q1): already the tests of degree 0 suffice.

**A zero ⟹ do not decide.** Fix D. We construct blocks as in Lemma 1.

*A direction with a zero of finite order.* Let F(a) = 0, |a| = 1. F ≢ 0 is real-analytic on the connected set ℝⁿ∖{0}, so F is not identically 0 near a; hence there is b with ε ↦ F(a−εb) not identically 0 near ε = 0, |b| = 1. By analyticity F(a−εb) = cε^M(1+O(ε)), c ≠ 0, M ≥ 1. b is not parallel to a, since F((1∓ε)a) = 0. Take ε_1 > 0 such that for 0 < ε ≤ ε_1 F(a−εb) has constant sign and ½|c|ε^M ≤ |F(a−εb)| ≤ 2|c|ε^M.

*The block.* s_j = 2^{−j}, y_j = s_jb; u_i = 2^i/ε_1, x_i = u_ia; i, j = 1,…,N. All s_j/u_i ≤ ε_1, and x_i ≠ y_j. By homogeneity F(x_i−y_j) = u_i^{−n}F(a−(s_j/u_i)b), so
(2.1) F(x_i−y_j) has constant sign and ½|c| ≤ |F(x_i−y_j)|·u_i^{n+M}s_j^{−M} ≤ 2|c|.
Put r = max(1/p,1/p') and
σ({y_j}) = s_j^{−Mp'}, w({x_i}) = κu_i^{(n+M)p}, κ := N^{−rp}. Let ϑ = M(p'−1) = M/(p−1), ϑ' = (n+M)(p−1).

*Large norm.* f(y_j) := s_j^{ϑ}. As ϑp = Mp', ‖f‖^p_{L^p(σ)} = N. For a small, b large (cut-offs = 1 on the block): |T_{a,b}f(x_i)| ≥ ½|c|u_i^{−n−M}Σ_js_j^{M−Mp'+ϑ} = ½|c|u_i^{−n−M}N, since M − Mp' + M(p'−1) = 0. So ‖T_{a,b}f‖^p_{L^p(w)} ≥ (½|c|N)^pκN, and
‖T_{a,b}‖ ≥ ½|c|κ^{1/p}N = ½|c|N^{1−r} → ∞, because 1−r = min(1/p,1/p') > 0.

*Tests for T.* Let (R_ν,q_ν) be a finite family, c_j^ν := s_j^{−ϑ}q_ν(y_j)1_{R_ν}(y_j). ϑ is irrational (M ≥ 1, p irrational), so Lemma 3 applies: Σ_j|c_j^ν| ≤ C_D max_j|c_j^ν|. As s_j^M·s_j^{−Mp'} = s_j^{−ϑ}, (2.1) gives for all a, b
|T_{a,b}(1_{R_ν}q_ν)(x_i)| ≤ 2|c|u_i^{−n−M}Σ_j|c_j^ν| ≤ C_Du_i^{−n−M}max_j|c_j^ν|.
Put z_j := Σ_ν|c_j^ν|². Then Σ_νmax_j|c_j^ν|² ≤ Σ_jz_j, and (Σ_jz_j)^{1/2} ≤ N^{(1/2−1/p)_+}(Σ_jz_j^{p/2})^{1/p}. Since s_j^{−Mp'} = s_j^{−ϑp}, ‖(Σ_ν|1_{R_ν}q_ν|²)^{1/2}‖_{L^p(σ)} = (Σ_jz_j^{p/2})^{1/p}. Since Σ_iw({x_i})u_i^{−(n+M)p} = κN,
‖(Σ_ν|T_{a,b}(1_{R_ν}q_ν)|²)^{1/2}‖_{L^p(w)} ≤ C_D(κN)^{1/p}N^{(1/2−1/p)_+}‖(Σ_ν|1_{R_ν}q_ν|²)^{1/2}‖_{L^p(σ)},
and (κN)^{1/p}N^{(1/2−1/p)_+} = N^{max(1/p,1/2)−r} ≤ 1.

*Tests for the adjoint.* d_i^ν := u_i^{ϑ'}q_ν(x_i)1_{R_ν}(x_i). In Lemma 3 (index −i, exponent −ϑ' < 0): Σ_i|d_i^ν| ≤ C_D max_i|d_i^ν|. As u_i^{−n−M}w({x_i}) = κu_i^{ϑ'}: |T*_{a,b}(1_{R_ν}q_ν)(y_j)| ≤ C_Dκs_j^M max_i|d_i^ν|. Here Σ_jσ({y_j})s_j^{Mp'} = N and, as ϑ'p' = (n+M)p, ‖(Σ_ν|1_{R_ν}q_ν|²)^{1/2}‖_{L^{p'}(w)} = κ^{1/p'}(Σ_i(Σ_ν|d_i^ν|²)^{p'/2})^{1/p'}. As before
‖(Σ_ν|T*_{a,b}(1_{R_ν}q_ν)|²)^{1/2}‖_{L^{p'}(σ)} ≤ C_DκN^{1/p'}N^{(1/2−1/p')_+}κ^{−1/p'}‖(Σ_ν|1_{R_ν}q_ν|²)^{1/2}‖_{L^{p'}(w)}, with factor κ^{1/p}N^{max(1/p',1/2)} = N^{max(1/p',1/2)−r} ≤ 1.

So the tests of degree D hold with a constant C(D,Ω,p) that does not depend on N, and the norms tend to ∞. Lemma 1 finishes the proof, D was arbitrary. ∎

**Remark.** The proof uses of p only that M/(p−1) is not an integer in {0,…,D}, and of Ω only one zero with F(a−εb) ~ cε^M on one side. For p = 2 the number ϑ = M is an integer, so this block is seen by q = s^M, in accordance with (Q2).

## Step 3 (2026-12-30 11:48 PT): S3 — PROVED (level 1): polynomials do not decide for (Ω,2)

**Lemma 4 (long almost linear pieces).** Let g: (0,τ_*) → ℝ be concave, g(τ)/log(1/τ) → −∞ for τ → 0. For every N ≥ 1 there are 0 < α < β < τ_* and λ > 0 with λ(β−α) ≥ N and
 g(α)+λ(τ−α)−1 ≤ g(τ) ≤ g(α)+λ(τ−α) for α ≤ τ ≤ β.
*Proof.* g' := right derivative, finite and nonincreasing on (0,τ_*). limsup_{τ→0}τg'(τ) = ∞: otherwise g' ≤ C/τ near 0, so g(τ) ≥ −C log(1/τ) − C', a contradiction. Choose τ_0 with τ_0λ_0 > N(N+1), λ_0 := g'(τ_0) > 0.
Suppose the claim fails for N. Define τ_{k+1} := τ_k − N/λ_k, λ_k := g'(τ_k). As long as τ_{k+1} > 0: λ_{k+1} ≥ λ_k and λ_{k+1}(τ_k−τ_{k+1}) ≥ N, the upper bound g(τ) ≤ g(τ_{k+1})+λ_{k+1}(τ−τ_{k+1}) holds by concavity, so the lower bound must fail for α = τ_{k+1}, β = τ_k, λ = λ_{k+1}: for some y ∈ (τ_{k+1},τ_k]
1 < ∫_{τ_{k+1}}^{y}(λ_{k+1}−g'(τ))dτ ≤ (λ_{k+1}−λ_k)N/λ_k, since g' ≥ λ_k on (τ_{k+1},τ_k). So λ_{k+1} > (1+1/N)λ_k.
Hence Σ_kN/λ_k ≤ (N/λ_0)(N+1) < τ_0: all τ_k stay above some τ_∞ > 0, while λ_k = g'(τ_k) → ∞. But g'(τ_k) ≤ g'(τ_∞/2) < ∞. Contradiction. ∎

**Proof of S3.** Ω is continuous and ≠ 0 on the arc 0 < t < t_0, so it has constant sign there. F(θ_0+τe) = (1+τ²)^{−n/2}Ω(cos t θ_0 + sin t e), t = arctan τ. f is concave and tends to −∞ at 0, so it increases near 0, and g(τ) := f(arctan τ) is concave on some (0,τ_*), τ_* ≤ 1; also g(τ)/log(1/τ) → −∞.
Let N ≥ 1. Lemma 4 with 2N instead of N gives α, β, λ, λ(β−α) ≥ 2N. Put h := (β−α)/(2N), so λh ≥ 1 and e^{λh} ≥ e > 2.
*Block:* y_j = jh e, x_i = θ_0 + (α+Nh+(i−1)h)e, i, j = 1,…,N. Then x_i−y_j = θ_0+τ_{ij}e, τ_{ij} = α+(N+i−1−j)h ∈ [α,β]. With A_i := e^{g(α)+λ(Nh+(i−1)h)}, B_j := e^{−λjh}, Lemma 4 gives
(3.1) F(x_i−y_j) has constant sign and c_nA_iB_j ≤ |F(x_i−y_j)| ≤ A_iB_j, c_n = e^{−1}2^{−n/2}.
σ({y_j}) := B_j^{−2}, w({x_i}) := N^{−1}A_i^{−2}.
*Large norm.* f(y_j) := B_j: ‖f‖²_{L²(σ)} = N; for a small, b large |T_{a,b}f(x_i)| ≥ c_nA_iΣ_jB_j·B_j·B_j^{−2} = c_nA_iN, so ‖T_{a,b}f‖²_{L²(w)} ≥ c_n²N², and ‖T_{a,b}‖ ≥ c_nN^{1/2}.
*Tests* (p = 2: the quadratic tests are the tests for single pairs (R,q)). For T: c_j := B_j^{−1}|q(y_j)|1_R(y_j), ‖1_Rq‖²_{L²(σ)} = Σc_j². B_j^{−1} = e^{λjh} grows with ratio ≥ e, the y_j are equidistant: Lemma 2 gives Σ_jc_j ≤ C_D max c_j. So |T_{a,b}(1_Rq)(x_i)| ≤ A_iΣ_jB_jB_j^{−2}|q(y_j)|1_R = A_iΣc_j ≤ C_DA_i‖1_Rq‖, and ‖T_{a,b}(1_Rq)‖²_{L²(w)} ≤ C_D²Σ_iN^{−1}‖1_Rq‖² = C_D²‖1_Rq‖².
For the adjoint: d_i := A_i^{−1}|q(x_i)|1_R(x_i), ‖1_Rq‖²_{L²(w)} = N^{−1}Σd_i², A_i^{−1} decreases with ratio ≤ e^{−1}: Σd_i ≤ C_D max d_i ≤ C_DN^{1/2}‖1_Rq‖. So |T*_{a,b}(1_Rq)(y_j)| ≤ B_jN^{−1}Σd_i ≤ C_DB_jN^{−1/2}‖1_Rq‖, and ‖T*_{a,b}(1_Rq)‖²_{L²(σ)} ≤ C_D²N^{−1}Σ_jB_j²B_j^{−2}‖1_Rq‖² = C_D²‖1_Rq‖².
The constants depend on D only, the norms are ≥ c_nN^{1/2}. Lemma 1 finishes the proof for every D. ∎

## Step 4 (2026-12-30 11:48 PT): S1 — PROVED (level 1)

**S1a, Ω = exp(−1/sin²t): polynomials do NOT decide for (Ω,2).** θ_0 = (1,0), e = (0,1), f(t) = −1/sin²t, f'' = −4cos²t/sin⁴t − 2/sin⁴t < 0 on (0,π/2), and f(t)/log(1/t) → −∞. So S3 applies. (Ω is continuous with Ω = 0 at t ∈ πℤ.)

**S1b, Ω = sin²t: polynomials DO decide for (Ω,2).** F(v) = v_2²|v|^{−4} is the product of the polynomial v_2² and of |v|^{−4}, a smooth homogeneous kernel without zeros, p = 2. This is (Q2).

## Step 5 (2026-12-30 11:50 PT): Self-check and scope

- **What is quoted, not proved here:** (Q2) for S1b; (Q1) for the "no zeros" half of S2. Everything negative (S1a, S2 with a zero, S3) is proved completely above.
- **Idea in one line:** on a block the kernel is, up to bounded factors, of rank one, A(x)B(y); the L^p extremizers are |B|^{p'−1} and |A|^{p−1}. If both are "geometric" and far from polynomials, a test of degree D sees only O_D(1) of the N equal contributions.
- **Re-read after writing:** the exponents of Step 2, the range of τ_ij and Lemma 4 of Step 3, the interpolation bound of Lemma 2.
- **Numerical plausibility test** (numpy, D = 2, F = v_2²/|v|⁴, M = 2, single tests, random search, N = 6, 12, 24, 48): p = 2: norm 2.45, 3.46, 4.90, 6.93, test for T 2.24, 3.16, 4.58, 6.48 (seen by q = s²). p = √5: norm 2.23, 3.04, 4.14, 5.65, tests 2.01, 2.68, 3.01, 2.84. p = √3: norm 2.13, 2.86, 3.83, 5.14, tests 1.95, 2.30, 2.34, 2.34. The tests for T* stay below 1.6. This agrees with Step 2.
- **Not done:** rational p ≠ 2 (not asked), and the case where Ω is not analytic and p is irrational. The key lemmas of the statement file (line 12 on) were not opened. Nobody else has checked the proofs.
