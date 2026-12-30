Curated by Paata Ivanisvili

# N055-R3: third blind reconstruction (integers s >= 5; statements S1, S2)

Started: 30 December 2026, 02:57 AM PT. Input: EX/blind_inputs/n055_R3_blind_statements.md (md5 b7ca45f8ea54ff67505cbc01d0ba82d7). Used: my reports EX/n055_R_blind_reconstruction.md ([B1]) and EX/n055_R2_blind_reconstruction.md ([B2]), and the files allowed for them: constructor_G.md ([G]), reflectionless-square-function/constructor_A.md ([Ref]), the sheet of N055, paper/reflectionless-all-dimensions/main.tex. No other file on N055 was opened.

| Statement | Status | Level |
|---|---|---|
| S1 (integers s >= 5; growth faster than R^g, g < 2(s-1)/3) | **PROVED**, for the larger range s = 5, or s >= d-3, or d <= 19 (Theorem 1) | 1 |
| S2 (Liouville theorem on R^k, s = k) | **PROVED**, for k >= 3 and without the hypothesis 0 < A < 1 (Theorem 2) | 1 |

## 1. Results

(R): s <= 5, or s >= d-3, or d <= 19 (the range of [B2, Theorem 1]; it contains the range of the statement).

**Theorem 1 (S1).** Let s >= 3 be an integer, d >= s+2, and let (R) hold. Let μ ≠ 0 be nice and reflectionless for the s-Riesz transform in R^d. Then R^{-g}μ(B(0,R)) → ∞ for every g < 2(s-1)/3. *(2(s-1)/3 > s/2 exactly for s > 4. So Question 10.4 has the answer yes for the integers s >= 5 with (R).)*

**Theorem 2 (contains S2).** Let k >= 3 be an integer, K(v) = v|v|^{-k-1} on R^k, and let ν >= 0 be a measure on R^k with
(L1) ν(B(0,ρ)) <= C_1ρ^{k-a} for ρ >= 1, with some a > 0;
(L2) for one b in (0,2) and every ρ >= 1: ∬_0^∞(r^{-k}ν_ρ(B(x,r)))²r^b(dr/r)dν_ρ(x) < ∞, ν_ρ = χ_ρν;
(L3) ∬K(x-y)·(X(x)-X(y))dν(x)dν(y) = 0 for all X in Lip_0(R^k;R^k).
Then ν = 0.
*In S2 the hypotheses are stronger: the bound with 0 < A < 1 gives (L1) (take p = 0, r = ρ), the second one gives (L2). So S2 is true; neither A < 1 nor the growth in ρ of the double integral is needed.*

## 2. Proof of Theorem 2

**Notation.** All measures live on R^k, k >= 3; p_σ(x) = (4πσ)^{-k/2}e^{-|x|²/(4σ)}, q_σ = p_σ∗q; ω = χν, ν' = χ_{16}ν (so ω <= ν'); θ_λ(x,r) = r^{-k}λ(B(x,r)) for a measure λ. K is a principal value kernel on R^k (a multiple of the vector of Riesz transforms). ν(ρ·), ρ >= 1, satisfies (L1)–(L3) again, so what is proved for ω holds for every χ_ρν. Constants may depend on ν.

**2.1. Energy and the function V^χ.** By (L2), b < 2 and the Cauchy–Schwarz inequality ∬_{B(0,ρ)²}|x-y|^{1-k}dνdν < ∞ for all ρ. With (L1) the integral in (L3) converges absolutely; ν has no atoms. Let V^χ(x) = ∫K(x-y)(χ(y)-χ(x))dν(y) (absolutely convergent for ω-almost every x and for almost every x).
(a) For bounded Lipschitz fields X: ⟨𝒱,X⟩ := ½∬K(x-y)·(X(x)-X(y))dωdω = ∫X·V^χdω. (Use (L3) for χ²X; [G, 7.5(a)].)
(b) For x, z in B(0,2), ϱ = |x-z|: |V^χ(x)-V^χ(z)| <= Cϱ[N(x,ϱ)+N(z,ϱ)], N(x,ϱ) = ∫_ϱ^∞θ_ν(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ_ν(x,t)dt.
*Proof of (b).* Over |y-x| < 2ϱ use |K(x-y)(χ(y)-χ(x))| <= C|x-y|^{1-k}, and the same for z. Over |y-x| >= 2ϱ the difference of the integrands is [K(x-y)-K(z-y)](χ(y)-χ(x))+(χ(z)-χ(x))K(z-y), at most Cϱ|x-y|^{-k}. By (L1) all converges at infinity. ∎

**2.2. Step 1: b can be made small.** *Claim: h_κ(ω) := ∬_0^∞θ_ω(x,r)²r^{-κ}(dr/r)dω(x) < ∞ for every κ in (-b,0).*
Let Φ(r) = ∫θ_ω(x,r)²dω(x), H_κ(ε) = ∫_ε^∞Φ(r)r^{-κ}dr/r; by (L2) H_{-b}(0+) < ∞. Fix κ_2 in (0,b); constants below are uniform for κ in [-b,-κ_2]. Let c = (2+b)/2 in (b,2), 0 < λ < min(κ_2,2-b)/8, and ω_κ(t) = t^c for t <= 1, ω_κ(t) = t^{-κ-2λ} for t >= 1.
(2.1) H_κ(ε) <= C_0{1+ε^{-κ}∫_0^∞Φ(r)ω_κ(r/ε)dr/r} for 0 < ε <= 1, κ in [-b,-κ_2].
*Proof of (2.1).* This is the scheme of [Ref, Sections 3–6] with a negative κ. Let ω_ε = ω∗φ_ε, s' = k+κ, Ψ = K_{s'}∗ω_ε, F = Ψ∗φ_ε, 𝒥 = ∫(K∗ω_ε)·Ψ ω_εdx, 𝒥^0 = ½∬K(x-y)·(F(x)-F(y))dωdω.
(i) *Lower bound.* [Ref, Theorem 4, (3.7)] in R^{k+1} for the orders (k+κ,k), that is (s,κ) there is (k-|κ|,|κ|); (P) holds as k >= (k+1)-3, and k-|κ| > 1. Applied to thickenings of ω_εdx on R^k×{0} (as in [G, 7.2]) it gives Σ_{i<=N}∬_0^∞|V^{ψ_i}_rω_ε|²r^{-κ}(dr/r)ω_εdx <= C𝒥, for square functions with the moment condition at σ = k+κ/2 in (k-1,k). As σ is not an integer, [Ref, 5.3, 5.4] apply (their proofs do not use κ > 0) and H_κ(ε) <= C{𝒥+ε^{-κ}∫Φω_κ(r/ε)dr/r}.
(ii) *Error: |𝒥-𝒥^0| <= Cε^{-κ}∫Φω_κ(r/ε)dr/r.* As in [Ref, 4.2], 𝒥-𝒥^0 = ½∬dω(x)dω(y)∫φ_ε(v)[K^ε(x-y+v)-K(x-y)]·[Ψ(x+v)-Ψ(y-v)]dv, K^ε = K∗φ_ε. Write θ_r = θ_ω(x,r), ϱ = |x-y|; terms with θ_ω(y,r) are treated by symmetry.
 ϱ >= 4ε: the first bracket is <= Cεϱ^{-k-1}, the second <= C∫_ε^{10ϱ}θ_rr^{-κ}dr/r+C∫_ϱ^∞θ_r(ϱ/r)r^{-κ}dr/r. This gives <= Cε^{-κ}∫dω∫_ε^∞∫_ε^∞(ε/t)(ε/r)^κmin(1,t/r)θ_tθ_r(dt/t)(dr/r). With a = κ+2λ write the kernel as (ε/t)^{a/2}(ε/r)^{a/2}k̃, and t = εe^τ, r = εe^ϱ': k̃ = exp(-(1-κ/2-λ)τ-(κ/2-λ)ϱ'-(ϱ'-τ)_+). Since κ/2-λ < 0 < 1+κ/2-λ and κ/2+λ < 0, all the integrals ∫k̃dτ, ∫k̃dϱ' are bounded (Schur's test), so this part is <= Cε^{-κ}∫_ε^∞Φ(r)(ε/r)^adr/r.
 ϱ < 4ε, the term with K^ε: |K^ε| <= Cε^{-k} and |Ψ(x+v)-Ψ(y-v)| <= Cε∫_ε^∞θ_rr^{-κ-1}dr/r. ϱ < 4ε, the term with K: after integration in v it is ½K(x-y)·(F(x)-F(y)), at most Cϱ^{1-k}∫_ε^∞θ_rr^{-κ-1}dr/r, and ∫_{ϱ<4ε}ϱ^{1-k}dω(y) <= C∫_0^{8ε}θ_rr dr/r. In both cases we get at most
 Cε^{-κ}[∫_0^{8ε}θ_r(r/ε)dr/r+θ_{4ε}]·[∫_ε^∞θ_r(ε/r)^{1+κ}dr/r] <= Cε^{-κ}∫_0^∞θ_r²ω_κ(r/ε)dr/r
by the Cauchy–Schwarz inequality, because c < 2 and 2(1+κ)-(κ+2λ) = 2+κ-2λ > 0.
(iii) *|𝒥^0| <= CH_κ(ε)^{1/2}.* By 2.1(a) 𝒥^0 = ⟨𝒱,F⟩ = ∫F·V^χdω. F = K̃∗ω with the odd kernel K̃ = K_{s'}∗φ_ε∗φ_ε, |K̃(u)| <= C(ε+|u|)^{-k-κ}. So 𝒥^0 = ½∬K̃(x-z)·(V^χ(x)-V^χ(z))dωdω, and by 2.1(b), summing over dyadic shells |x-z| ~ r,
 |𝒥^0| <= C∫dω(x)∫_ε^{16}θ_ω(x,r)r^{1-κ}N_1(x,r)dr/r <= CH_κ(ε)^{1/2}(∬_0^{16}r^{2-κ}N_1(x,r)²(dr/r)dω(x))^{1/2}, N_1(x,r) = ∫_{r/4}^∞θ_νdt/t+r^{-1}∫_0^{6r}θ_νdt.
The last factor is finite: by Hardy's inequality for the first part of N_1, by (∫_0^{6r}θ_νdt)² <= Cr^{2-c}∫_0^{6r}θ_ν²t^cdt/t and -κ+2-c > 0 for the second one, it is bounded by C+C(∬_0^{100}θ_{χ_{200}ν}(x,t)²t^c(dt/t)dω)^{1/2} < ∞, by (L1), (L2) and c > b.
(i)–(iii) give H_κ(ε) <= C{H_κ(ε)^{1/2}+ε^{-κ}∫Φω_κ(r/ε)dr/r}, and (2.1) follows as H_κ(ε) < ∞.
*Absorption ([Ref, 6.2]).* There is γ_0 > 0 such that for κ in [-b,-κ_2] and 0 < γ <= γ_0: ∫_0^1Φ(r)r^{γ-κ}dr/r < ∞ implies H_κ(0+) < ∞. Otherwise H_κ(ε) > 2C_0 for ε <= ε_2, so H_κ(ε) <= 2C_0ε^{-κ}∫Φω_κ(r/ε)dr/r there. Multiply by ε^γ and integrate dε/ε over (0,ε_2). The left side is γ^{-1}𝒳, 𝒳 = ∫Φ(r)r^{-κ}min(r,ε_2)^γdr/r in (0,∞); the right side is <= CC_0𝒳, because ∫_0^{ε_2}ε^{γ-κ}ω_κ(r/ε)dε/ε <= C r^{-κ}min(r,ε_2)^γ (use c+κ-γ >= (2-b)/2-γ_0 > 0 and 2λ > 0). This is impossible for small γ.
Now start with κ = -b, where H_{-b}(0+) < ∞, and increase κ in steps of length <= γ_0 up to -κ_2. This proves the claim. ∎

**2.3. Consequence.** *For every ζ > 0 and σ <= 1: ‖ω_σ‖_{L³} <= C_ζσ^{-ζ}, also for ν' in place of ω. So g(σ) := ‖∇ω_σ‖_{L³} <= C_ζσ^{-1/2-ζ}; g is non-increasing.* Indeed h_{-6ζ}(ω) < ∞ gives ∫θ_ω(y,r)²dω(y) <= Cr^{-6ζ}, and ∫ω_σ³dx = ∬p_σ(x-y)ω_σ(x)²dxdω(y) <= CΣ_le^{-c4^l}∫(σ^{-k/2}ω(B(y,2^l√σ)))²dω(y) <= Cσ^{-3ζ}.

**2.4. Step 2: the positive form for s = k and κ in (0,1).** For q >= 0 smooth and rapidly decreasing with its derivatives let V[q] = K∗q, W[q] = K_{k+κ}∗q (principal values),
 T_κ(q) = ∫V[q]·W[q]q dx, I_κ[q] = ∫_0^∞σ^{(3-κ)/2}‖∇q_σ‖_3³dσ/σ. As in [G, (7.1)], with constants c_3, c_4 > 0 (c_4 bounded above and below for κ <= κ_* < 1),
(2.2) V[q] = -c_3∫_0^∞v^{-1/2}∇q_vdv, W[q] = -c_4∫_0^∞v^{(1-κ)/2-1}∇q_vdv.
*Claim: for κ_* < 1 there is c_7 = c_7(k,κ_*) > 0 with T_κ(q) >= c_7I_κ[q] for all κ in (0,κ_*].*
*Proof.* This is [G, 7.2, 7.3] for s = k; only the convergence at y = x changes. Let s' = k+κ, w = (1-s')^{-1}|·|^{1-s'}∗q, ∇w = W[q], and
 Q_x = lim_{δ→0}∫_{|y-x|>δ}[(y-x)·∇w(y)-(1-κ/2)(w(y)-w(x))]|y-x|^{-k-1}q(y)dy.
The bracket is (κ/2)(y-x)·∇w(x)+O(|y-x|²), so the limit exists, uniformly in x. In ∬_{|x-y|>δ} the second term is antisymmetric, and ∫_{|x-y|>δ}K(y-x)q(x)dx → V[q](y) uniformly; so ∫Q_xq(x)dx = T_κ(q). Split q(y) = q̃_x(y)+q(x): Q_x = Q̃_x+q(x)I_x. The integral Q̃_x converges absolutely (q̃_x = O(|y-x|)). For I_x let w̄(r) = O(r²) be the mean of w(x+rω)-w(x) over the sphere:
 I_x = |S^{k-1}|∫_0^∞[rw̄'-(1-κ/2)w̄]r^{-2}dr = |S^{k-1}|(κ/2)∫_0^∞w̄(r)r^{-2}dr = c_6κ(-Δ)^{κ/2}q(x), c_6 > 0,
since the last integral is a negative multiple of (-Δ)^{1/2}w(x) and w is a negative multiple of (-Δ)^{-(1-κ)/2}q. So T_κ(q) = ∫Q̃_xq dx+c_6κ𝓔(q), 𝓔(q) = c(k,κ)∬(q²(x)-q²(y))(q(x)-q(y))|x-y|^{-k-κ}dxdy >= 0, c(k,κ) >= cκ.
Q̃_x is the form of [Ref, Theorem 4] at x for the signed density q̃_x on R^k ⊂ R^{k+1}, for the orders (k,k+κ), k+κ < k+1. The majorants of [G, 7.2] are integrable also for s = k: near the origin because 2-κ > 0, at infinity because κ > 0, k+κ > k and k+1 > k, on the diagonal because k-1+κ < k; and |y|^{-k}min(1,|y|) is integrable near 0. So [G, (7.3)] holds. [G, Lemma 7.2] does not contain s. The proof of [G, 7.3] now applies word for word with κ' = κ (for κ >= 1/4 the term 𝓔 suffices, for κ <= 1/4 the square functions), with constants uniform in κ in (0,κ_*]. ∎

**2.5. Step 3: the commutator, uniformly for κ in (0,κ_*].** Let V_u = V[ω_u] and a_κ(σ) = σ^{(1-κ/3)/2}g(σ). For bounded smooth X with bounded derivatives and τ > 0
(2.3) ∫ω_τV_τ·X dx = ⟨𝒱,e^{τΔ}X⟩-2lim_{δ→0}∫_δ^τ∫(∂_iω_u∂_iV_u)·e^{(τ-u)Δ}X dxdu.
(d/du e^{(τ-u)Δ}(ω_uV_u) = -2e^{(τ-u)Δ}(∂_iω_u∂_iV_u); the limit δ → 0 of the boundary term is [B1, 6.2]: only finite energy is used.)
*Claim: with C_8 = C_8(k,κ_*) and ϖ(t) = min(t,1/t)^{1/4}, for κ in (0,κ_*], τ > 0*
(2.4) T_κ(ω_τ) <= ⟨𝒱,W[ω_{2τ}]⟩+C_8Θ_κ(τ), Θ_κ(τ) = ∫_0^∞ϖ(σ/τ)a_κ(σ)³dσ/σ.
*(The estimate in [G, 7.4] has a constant that explodes for s = k as κ → 0. Here the antisymmetry of K is used.)*
For a field Z let B_Z(f_1,f_2) = ½∬K(x-y)·(Z(x)-Z(y))f_1(x)f_2(y)dxdy; it is symmetric, and ∫(∂_iω_u∂_iV_u)·Z dx = Σ_iB_Z(∂_iω_u,∂_iω_u).
**Lemma 2.1.** Let v, w > 0, f_1 = ∂_lG_l, ‖f_1‖_3 <= A_1, ‖G‖_3 <= √v A_1, ‖f_2‖_3 <= A_2, ‖Z‖_3 <= A_3, ‖∇Z‖_3 <= w^{-1/2}A_3. Then |B_Z(f_1,f_2)| <= C(k)min{1,(v/w)^{1/4}}A_1A_2A_3.
*Proof.* The bound CA_1A_2A_3 holds because f ↦ K∗f is bounded on L³. Let v < w. In 2B_Z = ∬K(x-y)·(Z(x)-Z(y))f_2(x)f_1(y)dxdy put y = x+z and use a smooth partition of unity in z: |z| <~ √v; √v <~ |z| <~ √w; |z| >~ √w (cut-off η_3).
First part: <= ∫_{|z|<2√v}|z|^{-k}‖Z-Z(·+z)‖_3dz A_1A_2 <= C(v/w)^{1/2}A_1A_2A_3.
Second part: f_1(x+z) = ∂_{z_l}G_l(x+z); integration by parts in z gives <= C∫_{√v<|z|<2√w}|z|^{-k}‖∇Z‖_3dz‖G‖_3A_2 <= C(1+log(w/v))(v/w)^{1/2}A_1A_2A_3.
Third part, the term with Z(x): Z f_2 is paired with ∫η_3(z)K(-z)f_1(x+z)dz = -∫∂_l(η_3K(-·))(z)G_l(x+z)dz, whose L³-norm is <= Cw^{-1/2}‖G‖_3. The term with Z(y): it is ∫Z(y)f_1(y)·H(y)dy with H = (η_3K)∗f_2 up to sign, ‖H‖_3 <= CA_2 (truncated singular integrals), ‖∇H‖_3 <= Cw^{-1/2}A_2; since Zf_1 = ∂_l(ZG_l)-(∂_lZ)G_l, it is <= Cw^{-1/2}‖G‖_3A_2A_3. ∎
*Proof of (2.4).* Use (2.3) with X = W[ω_τ], so e^{(τ-u)Δ}X = Z_u := W[ω_{2τ-u}] = -c_4∫_0^∞ϱ^{(1-κ)/2-1}∇ω_{2τ-u+ϱ}dϱ. The field ∇ω_{2τ-u+ϱ} satisfies the hypothesis on Z with w = τ+ϱ, A_3 = Cg(w/2). Write ∂_iω_u = Σ_{j>=0}f_{2^ju}, f_v = ∂_i(ω_v-ω_{2v}) = -∂_l∫_v^{2v}∂_i∂_lω_{v'}dv'; so ‖f_v‖_3 <= Cg(v/2), and f_v = ∂_lG_l with ‖G‖_3 <= C√v g(v/2). By Lemma 2.1 and the symmetry of B_Z, with v = 2^ju, v' = 2^iv, m(t) = min(1,t^{1/4}), and ∫_τ^{2τ}(w-τ)^{(1-κ)/2-1}dw <= C(κ_*)τ^{(1-κ)/2} with the monotonicity of g near w = τ,
 |2∫_δ^τ∫(∂_iω_u∂_iV_u)·Z_udxdu| <= CΣ_{i,j>=0}∫_0^τ(du/u)∫_{τ/2}^∞(dw/w) u w^{(1-κ)/2}m(v/w)g(v/2)g(v'/2)g(w/2).
Insert g(σ) = σ^{-1/2+κ/6}a_κ(σ). As u = 2^{-j}v and v' = 2^iv, the powers combine to 2^{-j}2^{-i(1/2-κ/6)}(v/w)^{κ/3}, with 1/2-κ/6 >= 1/3. So the right side is
 <= CΣ_{i,j>=0}2^{-j-i/3}∫∫_{v<=2^jτ, w>=τ/2}(v/w)^{κ/3}m(v/w)a_κ(v/2)a_κ(v'/2)a_κ(w/2)(dv/v)(dw/w).
Here (v/w)^{κ/3}m(v/w) <= (v/w)^{1/4} for v <= w and <= 2^{(j+1)/3} for w < v <= 2^jτ. Use a a' a'' <= a³+a'³+a''³ and integrate (sum) over the other variables. The weight of a_κ(v/2)³ is <= C(v/τ)^{1/4} for v <= τ and <= CΣ_{2^j>=v/τ}2^{-2j/3}(1+log(v/τ)) <= C(τ/v)^{1/4} for v > τ. For a_κ(v'/2)³ one has to sum these weights at v = 2^{-i}v' against 2^{-i/3}: again <= C min(v'/τ,τ/v')^{1/4}. The weight of a_κ(w/2)³, w >= τ/2, is <= CΣ_j2^{-j}min(1,2^jτ/w)^{1/4}+CΣ_{2^j>w/τ}2^{-2j/3}(1+j) <= C(τ/w)^{1/4}. No constant depends on κ. This is (2.4). ∎

**2.6. Step 4: the boundary term.** *Let ζ > 0 be small, 3ζ < (1-κ_*)/2. Then |⟨𝒱,W[ω_{2τ}]⟩| <= C_{10} for 0 < τ <= 1, κ in (0,κ_*].*
*Proof.* V^χ_σ := p_σ∗V^χ = ∫k_σ(·,y)dν(y), k_σ(x,y) = ∫p_σ(x-z)K(z-y)(χ(y)-χ(z))dz. For |x-y| <= 12, |∇_xk_σ(x,y)| <= C(√σ+|x-y|)^{-k}: for |x-y| <= 2√σ put the derivative on p_σ and use |K(z-y)(χ(y)-χ(z))| <= C|z-y|^{1-k}; for |x-y| > 2√σ put it on K(z-y)(χ(y)-χ(z)) near z = x. So for |x| <= 4, |∇V^χ_σ(x)| <= C+CΣ_{2^l√σ<=12}(2^l√σ)^{-k}ν(B(x,2^{l+1}√σ)), and with 2.3, ‖∇V^χ_σ‖_{L³(B(0,4))} <= CΣ_l(4^lσ)^{-ζ/2} <= Cσ^{-ζ}; for |x| >= 4, |∇V^χ_σ(x)| <= C|x|^{-k-1}+(a Gaussian term). Hence
(2.5) ‖∇V^χ_σ‖_{L³(R^k)} <= C_ζσ^{-ζ}, 0 < σ <= 1.
As in [B1, (6.2)] (V^χ is in L¹(ω); only finite energy is used in the limit), p_σ∗(V^χω) = V^χ_σω_σ+2∫_0^σe^{(σ-u)Δ}(∂_iV^χ_u∂_iω_u)du. Therefore
(2.6) |∫V^χ·∇ω_{2σ}dω| = |-½∫(div V^χ_σ)ω_σ²dx+2∫_0^σ∫(∂_iV^χ_u∂_iω_u)·∇ω_{2σ-u}dxdu| <= C‖∇V^χ_σ‖_3‖ω_σ‖_3²+Cg(σ)∫_0^σ‖∇V^χ_u‖_3g(u)du <= Cσ^{-3ζ} (σ <= 1),
and the left side is <= Cσ^{-(k+1)/2} for σ >= 1. By 2.1(a) and (2.2), ⟨𝒱,W[ω_{2τ}]⟩ = -c_4∫_0^∞ϱ^{(1-κ)/2-1}(∫V^χ·∇ω_{2τ+ϱ}dω)dϱ, which is bounded. ∎

**2.7. Step 5: regularity up to κ_*.** *I_κ(0) := ∫_0^∞a_κ(σ)³dσ/σ < ∞ for all κ in (0,1).*
*Proof.* I_κ[ω_τ] >= cI_κ(2τ), I_κ(τ) := ∫_τ^∞a_κ³dσ/σ. So 2.4, (2.4) and 2.6 give I_κ(2τ) <= C_{11}Θ_κ(τ)+C_{12} for 0 < τ <= 1, κ <= κ_*, with C_{11} = C_{11}(k,κ_*). This is [G, (7.7)], and the absorption argument of [G, 7.6] gives γ_0 = γ_0(k,κ_*) > 0 such that ∫_0^1σ^{γ_0}a_κ(σ)³dσ/σ < ∞ implies I_κ(0) < ∞. By 2.3 with ζ < γ_0/6, a_κ(σ)³ <= Cσ^{-κ/2-3ζ}; so I_κ(0) < ∞ for κ <= γ_0. If I_κ(0) < ∞ and κ < κ̄ <= min(κ+2γ_0,κ_*), then σ^{γ_0}a_κ̄(σ)³ <= a_κ(σ)³ for σ <= 1, so I_κ̄(0) < ∞. After finitely many steps κ_* is reached; κ_* < 1 is arbitrary. ∎

**2.8. Step 6: the end point.** By 2.7, g(σ) <= C_κσ^{-1/2+κ/6} for σ <= 1 and every κ < 1. So ‖ω_σ‖_3 <= ‖ω_1‖_3+C∫_σ^1u^{-1/2}g(u/2)du <= C: ν has a density n in L³_loc(R^k); let n_1 = χn.
(a) *∇V^χ is in L³(R^k).* For |x| <= 4 write χ(y)-χ(x) = ∇χ(x)·(y-x)+R(x,y), |R| <= C|x-y|², |∇_xR| <= C|x-y|. The first term contributes Σ_l∂_lχ·(M_l∗(χ_{16}n)), M_l(z) = -K(z)z_l homogeneous of degree 1-k; its gradient is a Calderón–Zygmund operator, bounded on L³. The remainder has a gradient with kernel O(|x-y|^{1-k}); the far part is smooth.
(b) Let a_e(σ) = σ^{1/3}g(σ), I_e(τ) = ∫_τ^∞a_e³dσ/σ, Θ_e(τ) = ∫_0^∞min(σ/τ,τ/σ)^{1/3}a_e³dσ/σ. *Claim: I_e(0) < ∞, and* ∬|ω_τ(x)-ω_τ(y)|³|x-y|^{-k-1}dxdy <= C *for 0 < τ <= 1.*
For smooth q: div V[q](x) = ∫(q(x)-q(y))|x-y|^{-k-1}dy (principal value; div K = -|x|^{-k-1}). Take X = ∇ω_τ in (2.3):
 ¼∬(ω_τ²(x)-ω_τ²(y))(ω_τ(x)-ω_τ(y))|x-y|^{-k-1}dxdy = ½∫ω_τ²div V_τdx = -⟨𝒱,∇ω_{2τ}⟩+2∫_0^τ∫(∂_iω_u∂_iV_u)·∇ω_{2τ-u}dxdu.
The left side is >= ¼∬|ω_τ(x)-ω_τ(y)|³|x-y|^{-k-1}dxdy >= cI_e(2τ). As ‖∇V_u‖_3 = ‖K∗∇ω_u‖_3 <= Cg(u), the last term is <= C∫_0^τg(u)²g(τ)du = C∫_0^τ(u/τ)^{1/3}a_e(u)²a_e(τ)du/u <= CΘ_e(τ). By 2.1(a), the identity in (2.6), (a) and the bound for g, |⟨𝒱,∇ω_{2τ}⟩| <= C‖∇V^χ‖_3{‖ω_τ‖_3²+g(τ)∫_0^τg du} <= C. So I_e(2τ) <= C_{13}Θ_e(τ)+C with C_{13} = C_{13}(k), and as in 2.7 there is γ_1 = γ_1(k) > 0 such that ∫_0^1σ^{γ_1}a_e³dσ/σ < ∞ implies I_e(0) < ∞. Since a_e³ = σ^{-(1-κ)/2}a_κ³, this holds by 2.7 with 1-κ <= 2γ_1. Then Θ_e <= CI_e(0), and the second claim follows from the same identity. ∎

**2.9. Step 7: (-Δ)^{1/2}n <= 0.** *For 0 <= φ in C_c^∞(R^k): ∫n(y)𝓛φ(y)dy <= 0, 𝓛φ(y) = p.v.∫(φ(y)-φ(x))|x-y|^{-k-1}dx.*
*Proof.* By scaling supp φ ⊂ B(0,1). V := K∗n_1 is in L³, ⟨𝒱,X⟩ = ∫X·V n_1dx, so by 2.1(a) V = V^χ almost everywhere on {n_1 > 0}. Follow [G, 7.8]: G in C^∞(R) non-decreasing, G = 0 on (-∞,½], G = 1 on [1,∞), G_δ(q) = G(q/δ), Γ_δ' = G_δ'(q)/q, X = φ∇Γ_δ(ω_τ) in (2.3); ω_τX = φ∇G_δ(ω_τ), |X| <= C_δ|∇ω_τ|. The commutator is <= C_δΘ_e(τ), as in 2.8, and ⟨𝒱,e^{τΔ}X⟩ = ∫p_τ∗(V^χω)·X dx = -∫G_δ(ω_τ)(φdiv V^χ_τ+∇φ·V^χ_τ)dx+O_δ(g(τ)∫_0^τg du). Choose τ_j → 0 with Θ_e(τ_j) → 0. As ω_τ → n_1 a.e. and in L³, V_τ → V in L³, V^χ_τ → V^χ in L³_loc, div V^χ_τ → div V^χ in L³, and V = V^χ where G_δ(n_1) ≠ 0,
(2.7) lim_j∫φG_δ(ω_{τ_j})div V_{τ_j}dx = ∫φG_δ(n_1)div V^χdx.
The integral on the left is ½∬{φ(x)[G_δ(ω_τ(x))-G_δ(ω_τ(y))]+(φ(x)-φ(y))G_δ(ω_τ(y))}(ω_τ(x)-ω_τ(y))|x-y|^{-k-1}dxdy. The first part of the integrand is >= 0 (Fatou). The second part converges in L¹: for |x-y| >= η there is an integrable majorant, and for |x-y| < η Hölder's inequality and 2.8(b) give
 C∬_{|x|<3,|x-y|<η}|x-y|^{-k}|ω_τ(x)-ω_τ(y)|dxdy <= C(∬|ω_τ(x)-ω_τ(y)|³|x-y|^{-k-1}dxdy)^{1/3}(∬_{|x|<3,|x-y|<η}|x-y|^{-k+1/2}dxdy)^{2/3} <= Cη^{1/3}, uniformly in τ.
(For s = k the kernel min(1,|x-y|)|x-y|^{-k-1} is not integrable; this replaces the argument of [G].) On supp φ, div V^χ(x) = ∫|x-y|^{-k-1}(1-χ(y))n(y)dy >= 0. Let τ_j → 0, then δ → 0, with G_δ → 1_{(0,∞)}, Fatou for the first part and the same bound for the second:
 ½∬[φ(x)1_{n_1(x)>0}-φ(y)1_{n_1(y)>0}](n_1(x)-n_1(y))|x-y|^{-k-1}dxdy <= ∫φ(x)∫|x-y|^{-k-1}(1-χ(y))n(y)dydx.
The integrand on the left is >= (φ(x)-φ(y))(n_1(x)-n_1(y))|x-y|^{-k-1} (clear if n_1(x), n_1(y) are both positive or both 0; if n_1(x) > 0 = n_1(y) use φ(y) >= 0). So ∫n_1𝓛φ <= -∫(1-χ)n𝓛φ, since φ = 0 where χ < 1. ∎

**2.10. End of the proof.** Let n_ε = n∗φ_ε. By 2.9 and (L1) (∫n(y)(1+|y|)^{-k-1}dy < ∞) (-Δ)^{1/2}n_ε <= 0 on R^k. The mean value inequality for (-Δ)^β, β = 1/2 ([G, 7.9]), averaged over radii in [R_0,2R_0], gives
 n_ε(p) <= C∫_{|y|>R_0}R_0|y|^{-k-1}n_ε(p+y)dy <= CR_0^{-k}Σ_i2^{-(k+1)i}ν(B(0,2^{i+2}R_0)) <= CR_0^{-a} for R_0 >= 1+|p|.
Let R_0 → ∞: n_ε = 0. So ν = 0. ∎

*Remark.* The hypothesis (L2) is used as follows: b < 2 excludes H^{k-1} on hyperplanes (there θ ~ r^{-1}), which satisfies (L1) with a = 1 and (L3). A plate with a hole (n ~ dist^{-1/2} at the edge) solves the equation away from the edge; it is excluded by (L3) at the edge, and in the proof by the L³-bound of 2.8.

## 3. Proof of Theorem 1

s >= 3 is an integer, K = K_s in R^d, μ is 1-nice, reflectionless, 0 in supp μ; θ, 𝔇, χ_R as in [G].

**3.1. The cubic estimate for integer s.** For 0 < b < 2 let h(R) = ∬_0^∞θ_ν(x,r)²r^b(dr/r)dν(x), ν = χ_Rμ; trivially h(R) <= CR^{s+b}.
*(a) Positivity.* Under (R) there is b in (0,2), b close to 2, such that the phases of [Ref, (3.4)] for the orders (s-b,s) (that is s → s-b, κ → b there) lie in (0,π) for all l >= 0, ξ > 0; so [Ref, (3.6), (3.7)] hold for this pair.
*Proof.* Let δ' = (2-b)/4, 𝖠, 𝖳 as in [B2, 2.2], a_l = l/2-δ', M = (s-1)/2+2δ', N = (d-s+1)/2. The phase is θ_l = [𝖠(a_l+M)-𝖠(a_l)]-[𝖠(a_l+M+N)-𝖠(a_l+N)] > 0 ([Ref, 3.3]). *N <= 2 (s >= d-3), or s = 3, or s = 4 and b >= 1:* min(M,N) <= 2, see [Ref, 3.3]. *s = 5, N > 2:* here M = 2+2δ', and π-θ_l = [π-𝖳(a_l)-𝖳(a_l+1)]+E_l with a non-negative bracket and E_l = ∫_{N-δ'}^{N-δ'+M}𝖠'(v+l/2)dv-∫_{2-δ'}^{2+δ'}𝖠'(v+l/2)dv. As 𝖠'(v+l/2)/Ψ'(v) increases in v, E_l > 0 if ∫_{2-δ'}^{2+δ'}Ψ' < ∫_{N-δ'}^{N-δ'+M}Ψ' and 2+δ' < N-δ', which is true for small δ'. *d <= 19:* as in [B2, 2.2] θ_l is increasing in M and N and, for given M+N, largest for M = N (all arguments a_l+M, a_l+N are positive). M+N = d/2+2δ' <= 19/2+2δ'. So θ_l <= θ^*, the same expression for M = 5, N = 19/4+δ', which is arg Π_{j=0}^4(a_l+j+iη)(a_l+N+j-iη). The imaginary part of the product is η times a polynomial of degree 4 in η² with coefficients continuous in (a_l,N); for l >= 1 they are positive (a_l >= 0.4), for l = 0 the polynomial is close to q_0 of [B2, 2.2], q_0(y) >= c(1+y⁴). So for small δ' it is positive for all η > 0. For l = 0 and η → 0, θ^* = π-η/δ'+O(η) < π, for l >= 1 θ^* → 0. Hence 0 < θ_l <= θ^* < π. The lower bounds (3.6) for this fixed b follow as in [Ref, 3.4]. ∎
*(b)* **Proposition 3.1.** *For every λ > s+b and all R > 0: h(R) <= C_λΣ_{i>=0}4^{-λi}𝔇(4^iR)²μ(B(0,2·4^iR))(4^iR)^b. In particular h(R) <= C𝔇(R)³R^{s+b}.*
*Proof.* This is [G, 4.1] with κ_0 = -b; it is simpler, since no mollification and no induction on κ are needed. Let ν = χ_Rμ, F = K_{s-b}∗ν (bounded and Hölder continuous, as ν is nice), J = ½∬K(x-y)·(F(x)-F(y))dνdν (absolutely convergent).
*h(R) <= CJ.* Theorem 4 and (3.7) of [Ref] for the orders (s-b,s) and the densities ν∗φ_ε, ε → 0 (J is the limit of the left sides, because ν∗φ_ε is uniformly nice; Fatou's lemma on the right), give Σ_{i<=N}∬_0^∞|V^{ψ_i}_rν|²r^b(dr/r)dν <= CJ with the moment condition at σ = s-b/2, not an integer. [Ref, 5.3, 5.4] with ε = 0 (h(R) < ∞; read t^{s-b/2-1/4} in 5.3(iii)) give h(R) <= CΣ_{i<=N}∬|V^{ψ_i}_rν|²r^b(dr/r)dν.
*Upper bound for J.* As in [Ref, 4.3], J = lim_{δ→0}½∬K_{s-b}(x-z)·(V_δ(x)-V_δ(z))dνdν with the bound [G, (Q4)] for V_δ(x)-V_δ(z) (∫χ_R²F·S_δdμ → 0 also for Hölder F, by approximation, since |S_δ| <= C). [G, 4.1, Step 1] gives |J| <= C(h(R)𝔅)^{1/2}, where Hardy's inequality is replaced by
 ∫_0^{16R}r^{2+b}(∫_r^{2R}θdt/t)²dr/r+∫_0^{16R}r^b(∫_0^{6r}θdt)²dr/r <= CR^{2+b-c}∫_0^{100R}θ²t^cdt/t, c = (2+b)/2 < 2
(for the second integral (∫_0^{6r}θdt)² <= Cr^{2-c}∫_0^{6r}θ²t^cdt/t). So h(R) <= C𝔅, 𝔅 = R^{b-c}∬_0^{100R}θ²t^c(dt/t)dν+(𝔇(R)²+|S_R(0)|²)mR^b, m = ν(R^d). For t <= ηR, R^{b-c}t^c <= η^{c-b}t^b; so
 h(R) <= C{η^{(2-b)/2}h(4R)+C_η𝔇(R)²mR^b+|S_R(0)|²mR^b}, 0 < η <= 1.
Steps 2 and 3 of [G, 4.1] do not change; in Step 2 use (∫_0^{ηR_j}θdt)² <= C(ηR_j)^{2-b}∫θ²t^bdt/t (b < 2), in Step 3 h(4^iR) <= C(4^iR)^{s+b} and λ > s+b. The last statement follows from 𝔇(4^iR) <= C4^i𝔇(R), μ(B(0,2·4^iR)) <= C4^{i(s+1)}𝔇(R)R^s. ∎
*(c) Energy.* For E(R) = ∬_{B(0,R)²}|x-y|^{1-s}1_{|x-y|<R}dμdμ the Cauchy–Schwarz inequality with the weight r^b, b < 2, gives as in [B1, (4.3)]
(3.1) E(R) <= C[μ(B(0,R))h(4R)]^{1/2}R^{1-b/2}, R > 0.

**3.2. The one-centre bound at every scale.**
**Lemma 3.2.** *For all R > 0 and p in B(0,R): A_p(R) := (∫_0^R(μ(B(p,r))r^{1-s})²dr/r)^{1/2} <= C𝔇(R)R. Hence 𝔇(R)R >= c_μ > 0 for R >= 1.*
*Proof.* The derivation of the local equation ([G, 5.2]) works for every radius: for X in Lip_0, supp X ⊂ B(0,4R),
(3.2) ½∬_{B(0,8R)²}K(x-y)·(X(x)-X(y))dμdμ = -∫(q_R+F_R)·X dμ, F_R(x) = ∫_{|y|>=8R}[K(x-y)-K(-y)]dμ(y), |F_R| <= C𝔇(R) on B(0,4R),
and q_R = q_{R'}+∫_{8R<=|y|<8R'}K(-y)dμ(y) for R < R'. Use X = ϕ_R²X_p, X_p(x) = |x-p|^{1-s}(x-p), as in the proof of [B2, Proposition 3]; by [B2, 2.6] (range (R)), with m = μ(B(0,3R)), J = ∫_{B(p,2R)}|x-p|^{2-s}dμ <= C{A_p(R)ηR+(ηR)^{2-s}m} (0 < η <= 1) and E(8R) <= C𝔇(R)²R^{s+1} (from (3.1), 3.1(b)),
 A_p(R)² <= C{𝔇(R)²R²+Q_RJ}, Q_R := |q_R|+𝔇(R).
Since m <= C𝔇(R)R^s <= CQ_RR^s, we may take η^s = c m/(Q_RR^s) <= 1 and get A_p(R) <= C{𝔇(R)R+Q_R^{1-1/s}m^{1/s}}. It remains to show
(3.3) |q_R|^{s-1}m <= C(𝔇(R)R)^s.
Let λ_1 = 2s and let j >= 1 maximize 4^{-λ_1i}μ(B(0,4^iR)) over i >= 1. Put R_j = 4^jR, m_j = μ(B(0,R_j)). Then μ(B(0,4^lR_j)) <= 4^{λ_1l}m_j for l >= 0 and μ(B(0,4^iR)) <= 4^{-λ_1(j-i)}m_j for 1 <= i <= j. So 3.1(b) with λ = λ_1+5 gives h(16R_j) <= C𝔇(R_j)²m_jR_j^b, E(4R_j) <= C𝔇(R_j)m_jR_j, and testing (3.2) (radius R_j) with X = fe, f a cut-off between B(0,R_j) and B(0,2R_j), as in [B1, Lemma 2], gives |q_{R_j}| <= C𝔇(R_j). Moreover |q_R-q_{R_j}| <= CΣ_{1<=i<=j}(4^iR)^{-s}μ(B(0,4^{i+2}R)) <= CR_j^{-s}m_jΣ_i4^{(s-λ_1)(j-i)} <= C𝔇(R_j). So |q_R| <= C𝔇(R_j) <= C4^j𝔇(R), while m <= μ(B(0,4R)) <= C4^{-λ_1j}m_j <= C4^{-λ_1j}4^{j(s+1)}𝔇(R)R^s. The product in (3.3) is <= C4^{j(s-1+s+1-λ_1)}(𝔇(R)R)^s = C(𝔇(R)R)^s. ∎

**3.3. Scales and the first thinness.** Let g < 2(s-1)/3 and μ(B(0,T)) <= C_*T^g for a sequence T → ∞; we derive a contradiction. M, a <= C/T, t = (M/a)^{1/(s+1)} → ∞, q, F, 𝐀 as in [B1, 4.1]. If t >= T^{1-ε_0}, ε_0 < 1/4, then with ρ = T^{1-ε_0}/8 Lemma 3.2 and 𝔇(ρ) <= CMρ^{-s} give M >= cρ^{s-1} >= cT^{3(s-1)/4}, impossible for large T. So t < T^{1-ε_0}. Let ε_1 = ε_0(s-1)/(2s) < ε_0/2, T_1 = T^{1-ε_1}, ε_2 = ε_0/12, t_+ = T^{ε_2}t. With 3.1(b), (3.1) in place of [B1, (4.2), (4.3)] the following hold with the same proofs: h(ρ) <= C(aρ)²Mρ^b for t <= ρ <= T^{1-ε_1/2}; |q| <= CT^{ε_2/2}at ([B1, Lemma 2]); ∫_{|x-y|<4ρ}|x-y|^{1-s}dμ(y) <= Caρ²T^{-ε_2/2} for t_+ <= ρ <= T^{1-ε_1/2}/32, x in B(0,2ρ) ([B2, Proposition 3], range (R)).
Let α_1 <= … <= α_d be the eigenvalues of 𝐀, e_i the eigenvectors. For a p-dimensional P, tr_P𝐀 >= (p-s-1)a. So Σ_{i<=s+1}α_i >= 0 and α_{s+2} >= a/(s+2) (here d >= s+2). Put
 a_1 := α_{s+1} >= 0; then |α_i| <= sa_1 for i <= s+1. L' = span(e_1,…,e_{s+1}), N' = L'^⊥ ≠ 0.
[B1, Proposition 6] for N', with the constant 1/(s+2) in place of c_s (nothing else changes), gives with 𝐀b' = -q_{N'}
(3.4) |x_{N'}-b'| <= 8T^{ε_1-1}r² for x in supp μ, |x| <= r, t_+ <= r <= T_1; and |b'| <= 8T^{ε_1-1}t_+².
So on supp μ∩B(0,r), t_+ <= r <= T_1, the field satisfies
(3.5) |q+F(x)| <= |q_{L'}|+sa_1r+CaT^{ε_1-1}r² <= |q_{L'}|+Cf(r), f(r) := a_1r+aT^{ε_1-1}r².
f(r) <= 2ar for r <= T_1; f(r)/r increases, f(r)/r² decreases. Let r_0 be the solution of Mr^{-s} = f(r), t_1 = max(t_+,r_0). Then
(3.6) Mr^{-s} <= f(r)(t_1/r)^{s+1} for r >= t_1; f(t_1) <= 2T^{(s+1)ε_2}Mt_1^{-s}; t_1 <= T^{1-4ε_0/5}
(second: if t_1 = t_+ > r_0, f(t_+) <= 2at_+ and Mt_+^{-s} = at T^{-sε_2}; third: aT^{ε_1-1}r_0² <= Mr_0^{-s} gives r_0^{s+2} <= t^{s+1}T).

**3.4. The potential with the effective field.** Let F_*(r) = |q_{L'}|+f(r)+Mr^{-s}, A_p(ρ) as in Lemma 3.2.
**Proposition 3.3.** *Let 0 < ε_8 < ε_0/20. There is n_0 = n_0(ε_8,s) such that for large T: (a) for t_1T^{ε_8} <= ρ <= T_1/4^{n_0} and p in supp μ∩B(0,2ρ),*
(3.7) A_p(ρ)+∫_{|p-y|<4ρ}|p-y|^{1-s}dμ(y) <= T^{-ε_8/4}ρF_*(ρ);
*(b) |q_{L'}| <= Cf(t_2), t_2 := T^{2ε_8}t_1; so F_*(ρ) <= Cf(ρ) for ρ >= t_2.*
*Proof.* Let Â(ρ) = sup{A_p(ρ) : p in supp μ∩B(0,2ρ)}, X(ρ) = Â(ρ)/(ρF_*(ρ)), δ = δ(ρ) = Mρ^{-s}/F_*(ρ) <= min(1,(t_1/ρ)^{s+1}). F_*(4ρ) <= 16F_*(ρ). As a >= cT^{-s-1}, F_*(ρ) >= T^{-s-3}, so X(ρ) <= T^{s+4} (A_p(ρ) <= ρ, because θ <= 1). Splitting at r = T^{-s-5}ρ (θ <= 1 below, Cauchy–Schwarz above) one has for x in supp μ∩B(0,8ρ)
(3.8) ∫_{|x-y|<8ρ}|x-y|^{1-s}dμ(y) <= C{(log T)^{1/2}Â(4ρ)+ρF_*(ρ)(δ+T^{-1})}.
Use X = ϕ_ρ²X_p in [B1, (4.1)], p in supp μ∩B(0,2ρ), exactly as in [B2, Proposition 3]; only the values of the field on supp μ∩B(0,4ρ) enter, and there |q+F| <= CF_*(ρ) by (3.5). With E(8ρ) <= M·sup_{x in supp μ∩B(0,8ρ)}∫_{|x-y|<8ρ}|x-y|^{1-s}dμ(y), (3.8), and J <= C{A_p(ρ)ηρ+(ηρ)^{2-s}M} we get, after division by ρ²F_*(ρ)²,
(3.9) X(ρ)² <= C{δ(log T)^{1/2}X(4ρ)+δ+ηX(ρ)+η^{2-s}δ}, 0 < η <= 1, for t_1 <= ρ <= T_1/64.
With a small constant η: X(ρ)² <= C(log T)^{1/2}max(1,X(4ρ)). Iterating n times and using X <= T^{s+4}: X(ρ) <= C log T·T^{(s+4)2^{-n}} <= T^{ε_8/4} for t_1 <= ρ <= T_1/4^{n+3}, if 2^n >= 8(s+4)/ε_8. Insert this for X(4ρ) and take η = δ^{1/s}: X(ρ) <= CT^{ε_8/4}δ^{1/s}. For ρ >= T^{ε_8}t_1 we have δ^{1/s} <= T^{-ε_8(s+1)/s}, so X(ρ) <= T^{-ε_8/2}; with (3.8) for ρ in place of 4ρ this gives (3.7) (n_0 = n+4).
(b) Let λ_1 = s+2s/ε_8 and let i >= 0 maximize 4^{-λ_1i}μ(B(0,4^iT^{ε_8}t_1)); put ρ_1 = 4^iT^{ε_8}t_1. As in [B1, Lemma 2], ρ_1 <= t_2 and μ(B(0,4ρ_1)) <= Cμ(B(0,ρ_1)). If q_{L'} ≠ 0 let e = q_{L'}/|q_{L'}|, X = fe, f a cut-off between B(0,ρ_1) and B(0,2ρ_1). By (3.7) the left side of [B1, (4.1)] is <= C{T^{-ε_8/4}F_*(ρ_1)+Mρ_1^{-s}}μ(B(0,ρ_1)), and e·(q+F(x)) >= |q_{L'}|-Cf(ρ_1) on supp μ∩B(0,2ρ_1), because e is in L'. So |q_{L'}| <= Cf(ρ_1)+CT^{-ε_8/4}F_*(ρ_1), hence |q_{L'}| <= Cf(ρ_1) <= Cf(t_2) for large T. ∎

**3.5. A lower bound for M.** By Lemma 3.2 (p = 0), A_0(t_2) >= A_0(1) >= c_μ > 0. With (3.7): c <= t_2f(t_2) <= T^{6ε_8}t_1f(t_1), and (3.6) gives
(3.10) t_1f(t_1) >= cT^{-6ε_8}, M >= cT^{-6ε_8-(s+1)ε_2}t_1^{s-1}.
*Case II: a_1 <= T^{ε_9}aT^{ε_1-1}t_1* (ε_9 > 0 is fixed later, ε_9 >= 10ε_8). Then f(t_1) <= 2T^{ε_9+ε_1}at_1²/T <= CT^{ε_9+ε_1-2}t_1², so (3.10) gives t_1³ >= cT^{2-ε_9-ε_1-6ε_8} and
 M >= cT^{2(s-1)/3-C_s(ε_0+ε_9)}.
Since M <= C_*T^g with g < 2(s-1)/3, this is impossible for large T if ε_0, ε_9 are small. *So from now on we are in Case I:*
(3.11) a_1 > T^{ε_9}aT^{ε_1-1}t_1.

**3.6. The second thinness.** Let R_* = 4^{-n_0}(a_1/a)T^{1-ε_1} <= 4^{-n_0}T_1; by (3.11) R_* >= 4^{-n_0}T^{ε_9}t_1 >= T^{5ε_8}t_1. For r <= R_*, aT^{ε_1-1}r² <= a_1r, so a_1r <= f(r) <= 2a_1r. By (3.7) and 3.3(b)
(3.12) ∫_{|x-y|<4r}|x-y|^{1-s}dμ(y) <= CT^{-ε_8/4}a_1r² for x in supp μ∩B(0,2r), t_2 <= r <= R_*.
Let a_1b_1 = -q·e_{s+1}, z_1(x) = x·e_{s+1}-b_1; |b_1| <= Cf(t_2)/a_1 <= Ct_2, and e_{s+1}·(q+𝐀x) = a_1z_1(x).
**Proposition 3.4.** *For large T, |z_1(x)| <= 8r²/R_* for x in supp μ, |x| <= r, t_2 <= r <= R_*. Hence supp μ∩B(0,t_2) lies in the w_1-neighbourhood of the s-plane L = span(e_1,…,e_s), w_1 = Ct_2²/R_* <= CT^{4ε_8-ε_9}t_1.*
*Proof.* This is the proof of [B1, Proposition 6] with N replaced by the line R e_{s+1}, a by a_1 (the eigenvalue is exactly a_1), T_1 by R_*, t_+ by t_2 and [B1, (4.5)] by (3.12) (only points x in supp μ occur there). I list the estimates that contain a or T. Induction over r_i = 2^{-i}R_*, claim |z_1| <= Y_* := 2r_i²/R_* on supp μ∩B(0,r_i); start: |z_1(x)| <= R_*+Ct_2 <= 2R_*. For r = r_i >= t_2:
(i) *Field:* for X = φ_j²|z_1|^{p-2}z_1e_{s+1}, (q+F)·X >= φ_j²{a_1|z_1|^p-C(a/T)r²|z_1|^{p-1}}, and (a/T)r² <= T^{-ε_1}a_1r²/R_* <= T^{-ε_1}a_1Y_*, by the definition of R_*.
(iii) *Far charges:* ∫_{|y|>=3r/2,|y|<T/8}|z_1(y)||y|^{-s-1}dμ <= C{Y_*Mr^{-s-1}+MR_*^{-s}}. By (3.6) Mr^{-s} <= 2a_1r(t_1/r)^{s+1} for t_1 <= r <= R_*. So the first term is <= CT^{-2ε_8}a_1Y_*, and MR_*^{-s} <= 2a_1R_*(t_1/R_*)^{s+1} <= 2a_1(r²/R_*)(t_1/R_*)^{s-1}(t_1/r)² <= T^{-ε_8}a_1Y_*.
The rest (inequality (5.3) there, the iteration, Step 2 with [B1, Lemma 5]) is unchanged; a_1 >= T^{-s-3} and Y_* >= T^{-1} suffice for the choice of Λ_0. The last statement: |b_1| = |z_1(0)| <= 8t_2²/R_*, in the directions of N' use (3.4) with r = t_2, and T^{ε_1-1} <= 1/R_*. ∎

**3.7. Blow-up between w_1 and t_2.** Let a' = ε_4 = ε_0/8, h_+ = T^{ε_9/4}w_1, h_* = max(h_+,1); h_* <= T^{-ε_8}t_2. For r <= t_2 let 𝔏(r) = Σ_{j>=0, 2^jr<=2t_2}2^{-j}θ(0,2^jr). Then θ(0,r) <= 𝔏(r) <= CMr^{-s} <= Cf(t_2)(t_2/r)^s.
**Proposition 3.5.** *For large T: 𝔏(r) <= T^{ε_4}f(t_2)(t_2/r)^{a'} for all r in [h_*,t_2].*
*Proof.* Suppose that this fails for T = T_j → ∞. Choose r_j in [h_*,t_2] with 𝔏(r)r^{a'} <= 2𝔏(r_j)r_j^{a'} for all r in [h_*,t_2]. Then 2𝔏(r_j) >= T^{ε_4}f(t_2)(t_2/r_j)^{a'}, and so J_j := t_2/r_j >= cT^{ε_4/s}. Let ν_j(F) = μ(r_jF)/(r_j^s𝔏(r_j)). For 1 <= ρ <= J_j: ν_j(B(0,ρ)) <= 2ρ^{s-a'}; and ν_j(B(0,ρ_0)) >= c for a fixed ρ_0 (as in [G, 8.1]).
*Claim: for every ρ >= 1, limsup_jH_ρ^{(j)} < ∞, where H_ρ^{(j)} = ∬_0^∞θ_{χ_ρν_j}(x,r)²r^b(dr/r)d(χ_ρν_j)(x), b as in 3.1.* (3.1(b) does not give this, since 𝔇 contains the far charges; they act on the cluster only through the small field f.)
Let R = ρr_j <= t_2/256, ν = χ_Rμ, Ξ = K_{s-b}∗ν, J = ½∬K(x-y)·(Ξ(x)-Ξ(y))dνdν; h(R) <= CJ by 3.1(b). Let 𝖥 = q+F, V^χ(x) = ∫_{B(0,T/8)}K(x-y)(χ_R(y)-χ_R(x))dμ(y). The local equation for χ_R²Ξ gives, as in 2.1(a), J = ∫Ξ·V^χdν-∫χ_R𝖥·Ξdν, that is
(3.13) J = ½∬K_{s-b}(x-z)·(V^χ(x)-V^χ(z))dνdν-½∬K_{s-b}(x-z)·((χ_R𝖥)(x)-(χ_R𝖥)(z))dνdν.
*The second term of (3.13).* (χ_R𝖥)(x)-(χ_R𝖥)(z) = ½(χ_R(x)+χ_R(z))(𝖥(x)-𝖥(z))+½(χ_R(x)-χ_R(z))(𝖥(x)+𝖥(z)). On supp ν |𝖥| <= Cf(t_2) by (3.5), 3.3(b). And (x-z)·(𝖥(x)-𝖥(z)) >= (x-z)·𝐀(x-z)-C(a/T)R|x-z|² >= -C(a_1+aR/T)|x-z|² >= -C(f(t_2)/t_2)|x-z|²: the large eigenvalues of 𝐀, in the directions of N', are positive and *help*. So the second term is <= C(f(t_2)/R)∬|x-z|^{1-s+b}dνdν <= Ch(R)^{1/2}(f(t_2)²mR^b)^{1/2}, m = ν(R^d).
*The first term.* As in 2.1(b), for x, z in B(0,2R), ϱ = |x-z|: |V^χ(x)-V^χ(z)| <= C(ϱ/R)[N(x,ϱ)+N(z,ϱ)+D(R)], N(x,ϱ) = ∫_ϱ^{2R}θ(x,t)dt/t+ϱ^{-1}∫_0^{6ϱ}θ(x,t)dt, D(R) = Σ_{2^iR<=T/4}θ(0,2^iR). For 2^iR > t_2 use θ(0,2^iR) <= M(2^iR)^{-s}: D(R) <= CΣ_{2^iR<=t_2}𝔏(2^iR)+Cf(t_2) <= C𝔏(r_j), since f(t_2) <= 2T^{-ε_4}𝔏(r_j). As in 3.1(b) the first term is <= Ch(R)^{1/2}𝔅^{1/2}, 𝔅 = R^{b-c}∬_0^{100R}θ²t^c(dt/t)dν+D(R)²mR^b.
Together: h(R) <= C{η^{(2-b)/2}h(4R)+C_η(D(R)+f(t_2)+R^{-s}μ(B(0,128R)))²mR^b}, 0 < η <= 1. After division by r_j^{s+b}𝔏(r_j)³:
 H_ρ <= Cη^{(2-b)/2}H_{4ρ}+C_ηρ^{s+b} for 1 <= ρ <= J_j/256.
Let λ > s+b and take η with Cη^{(2-b)/2} <= 4^{-λ}. Iterate up to 4^iρ ~ J_j/256: H_ρ <= C_λρ^{s+b}+C_ρJ_j^{-λ}sup_{ρ'<=J_j}H_{ρ'}. Trivially H_{ρ'} <= T^{C_s}, because h(t_2) <= Ct_2^{s+b} and 𝔏(r_j) >= T^{-s-3}, r_j >= 1. As J_j >= cT^{ε_4/s}, a large λ = λ(s,ε_4) makes the last term tend to 0. This proves the claim. By (3.1) (for ν_j) the energies ∬_{B(0,ρ)²}|x-y|^{1-s}1_{|x-y|<τ}dν_jdν_j are <= C_ρτ^{1-b/2}, uniformly in j.
*The limit.* By Proposition 3.4, after rotations that take L to R^s×{0}, supp ν_j∩B(0,J_j) lies in {|x''| <= w_1/r_j}, w_1/r_j <= T^{-ε_9/4} → 0. A subsequence converges weakly to a measure ν ≠ 0 on R^s, with (L1) (a = a') and (L2) (h is lower semicontinuous). Let X in Lip_0(R^s;R^s), X̂(x',x'') = X(x')χ(x''), and move the charges with nr_j <= |y| < T/8 to the right side of [B1, (4.1)]:
 ½∬_{B(0,n)²}K(x-y)·(X̂(x)-X̂(y))dν_jdν_j = -∫𝖥_j·X̂dν_j, 𝖥_j(x) = 𝔏(r_j)^{-1}{𝖥(r_jx)+∫_{nr_j<=|y|<T/8}K(r_jx-y)dμ(y)}.
X̂ has values in L ⊂ L', and the L'-component of 𝖥 is <= Cf(t_2) on B(0,t_2); the integral is <= CΣ_{l>=0,2^lnr_j<=t_2}θ(0,2^{l+1}nr_j)+CMt_2^{-s} <= Cn^{-a'}𝔏(r_j)+Cf(t_2). So |𝖥_j·X̂| <= C(n^{-a'}+T^{-ε_4})|X̂|. Let j → ∞, then n → ∞: (L3) holds for ν. By Theorem 2 with k = s, ν = 0, a contradiction. ∎

**3.8. End of the proof of Theorem 1.** Let Γ = T^{ε_4}f(t_2)(t_2/h_*)^{a'}. *Claim: A_0(h_*) <= CΓh_*.*
By Proposition 3.5, θ(0,r) <= 𝔏(r) <= Γ for h_* <= r <= t_2 and D(4^ih_*) <= CΓ as long as 4^ih_* <= t_2; f(t_2) <= Γ. The inequality for h(R) in 3.7 (its proof works for all R <= t_2/256) and iteration as there give h(32h_*) <= CΓ³h_*^{s+b} (the last term of the iteration is <= T^{-1}Γ³ for λ large, since t_2/h_* >= T^{ε_8}). So E(8h_*) <= CΓ²h_*^{s+1} by (3.1). Now use X = ϕ²X_0, ϕ a cut-off between B(0,h_*) and B(0,2h_*), in [B1, (4.1)], as in Proposition 3.3 with ρ = h_*, p = 0: on supp μ∩B(0,4h_*) the field |q+F| is <= Cf(t_2) <= CΓ, and the charges h_* <= |y| < T/8 act with <= C D(h_*) <= CΓ. So
 A_0(h_*)² <= C{Γ²h_*²+ΓJ}, J <= C{A_0(h_*)h_*+h_*^{2-s}μ(B(0,2h_*))} <= C{A_0(h_*)h_*+Γh_*²},
which gives the claim. Since h_* >= 1, A_0(h_*) >= A_0(1) >= c_μ > 0. Hence
(3.14) c <= CΓh_* = CT^{ε_4}f(t_2)(t_2/h_*)^{a'}h_*.
*If h_* = 1:* f(t_2) <= 2at_2 <= CT^{-1}T^{2ε_8+1-4ε_0/5} by (3.6), so the right side of (3.14) is <= CT^{ε_4+a'+2ε_8-4ε_0/5} <= CT^{-ε_0/4} → 0, a contradiction.
*If h_* = T^{ε_9/4}w_1:* w_1 = Ct_2²/R_* = C(a/a_1)T^{ε_1-1}t_2² and f(t_2) <= 2a_1t_2 (as t_2 <= R_*). The unknown a_1 cancels:
 c <= CT^{ε_4+a'+ε_9/4+ε_1-1}a t_2³ <= CT^{ε_0+ε_9-2}t_2³.
So t_1 = T^{-2ε_8}t_2 >= cT^{2/3-C(ε_0+ε_9)}, and by (3.10) M >= cT^{2(s-1)/3-C_s(ε_0+ε_9)}. For ε_0, ε_9 small this contradicts M <= C_*T^g, g < 2(s-1)/3. ∎

**Order of the parameters:** g; ε_0, ε_9 (small, depending on g, s); b (3.1(a)); ε_1, ε_2, a' = ε_4 = ε_0/8, ε_8 = min(ε_0,ε_9)/100; n_0; λ, η; then T → ∞.

**Where d, s enter:** (R) in 3.1(a) and in [B2, 2.6]; d >= s+2 in 3.3 (N' ≠ 0). For s = 3, 4 the theorem holds, too, but 2(s-1)/3 <= s/2 there.

## 4. More pairs (d,s), and what is missing

**4.1. The range of Theorem 1.** Theorem 1 holds for every integer s >= 3, d >= s+2, for which the claim of [B2, 2.2] is true:
(R') 0 < Θ_l(η) < π for all l >= 0, η > 0, with h = (s-1)/2, D = (d-s+1)/2.
*Proof.* (R') gives [B2, Theorem 1, 2.6]. In 3.1(a) one needs some b < 2; this follows from (R') by continuity. With δ' = (2-b)/4 → 0 the phase θ_l of 3.1(a) tends to Θ_l. By (2.3) of [B2], Θ_l <= C/η and Θ_l → 0 for l → ∞ uniformly in η, and Θ_l = O(η) for l >= 1, η → 0; the same holds for θ_l uniformly in small δ'. So θ_l < π for small δ', except perhaps for l = 0 and η < η_0. There π-θ_0 = arctan(η/δ')-arctan(η/(1-δ'))+E_0 with |E_0| <= C_1η, and this is positive: for η <= δ' it is >= η/(2δ')-(C_1+2)η, for δ' <= η <= η_0 it is >= π/4-(C_1+2)η_0. ∎
*(R') holds in the following cases:* s <= 5, or s >= d-3, or d <= 19 ([B2]); moreover
- **d <= 30 and (s <= 7 or s >= d-5)**; **d <= 21 and (s <= 9 or s >= d-7)**.
*Proof.* Let h_1 <= L_1/2. If min(h,D) <= h_1 and h+D <= L_1, then Θ_l(h,D) <= Θ_l(h_1,L_1-h_1): Θ_l is symmetric in (h,D), increasing in both, and for a fixed sum L it increases in min(h,D) up to L/2 ([B2, 2.2]); so for L >= 2h_1 it is <= Θ_l(h_1,L-h_1), and for L < 2h_1 it is <= Θ_l(L/2,L/2) <= Θ_l(h_1,h_1). Use (h_1,L_1) = (3,15) and (4,21/2). For the integer h_1, Θ_l(h_1,D) = arg Π_{j<h_1}(a+j+iη)(a+D+j-iη), a = l/2. The imaginary parts of the products are η times (exact computation, `poly_R3.py`, y = η²)
 (3,12): 36y²+(72a²+1008a-744)y+(36a⁴+1008a³+7992a²+13104a+4368); for a = 0 the discriminant is 744²-144·4368 < 0, for a = 1/2 it is 222²-144·13046.25 < 0, for a >= 1 all coefficients are positive;
 (4,13/2): for a >= 1/2 all coefficients are positive; for a = 0 it is 26y³-65y²-(30563/8)y+188955/8 > 0 for y >= 0 (no zero there, by Sturm's theorem in exact arithmetic).
As in [B2, 2.2] it follows that 0 < Θ_l < π. ∎
Numerically (R') means min(s-1,d-s+1) < 2h_c(d) with the table of [B2, 3.2]: for d = 20 all integers except s = 11, for d = 24 s <= 7 or s >= 19, for d = 40 s <= 6 or s >= 36.

**4.2. All dimensions: not proved.** For s in the middle and large d the one-centre form with X = |x|^{1-s}x and the cubic forms are indefinite for signed measures; I do not know whether they are non-negative for positive measures. The inequality for positive measures in the all-dimensions paper (exponent κ = (s+1)/2) gives only θ(p,r) <= C(ρ/r)^{(s+1)/4}. With an exponent A in place of 1 the argument of Section 3 would give M >= T^{2(s-A)/(2+A)}, which exceeds T^{s/2} only for A < 2s/(s+4); (s+1)/4 is too large for every s.

**4.3. A better exponent.** The worst case in Section 3 is a_1 ~ at_1/T, when the far charges lie near the (s+1)-plane L'. A Liouville theorem on R^{s+1} for the order s (codimension one) would remove it and give every g < (2s-1)/3, hence also s = 3, 4. Formally |K∗ν|² is subharmonic in that case; I have no proof in the weak setting.

## 5. Self-check

**Used without a new proof.** [B1]: 4.1, Lemmas 2 and 5, Proposition 6, (6.2). [B2]: Theorem 1, 2.2, 2.6, Proposition 3. [G]: 4.1 (Steps 1–3), 5.2, 7.2, Lemma 7.2, 7.3, the absorption argument in 7.6, 7.8, 7.9, the facts on ρ_0 and on lower semicontinuity in 8.1. [Ref]: 3.3, 3.4, Theorem 4, (3.7), 4.2, 4.3, 5.1–5.4, 6.2. Where s = k or a negative κ changes a step, the change is written out above.

**Points to attack.**
1. 2.5: uniformity in κ → 0. The gain (v/w)^{1/4} in Lemma 2.1 comes from K(x-y)·(Z(x)-Z(y)); without it the first step of 2.7 fails for s = k.
2. 2.2: (L2) is used with t^c, b < c < 2, for t <= ε; this is why no pointwise bound is needed.
3. 2.4: principal values at y = x; the odd leading term cancels, and I_x is again a positive multiple of κ(-Δ)^{κ/2}q.
4. 2.9: near the diagonal the uniform B^{1/3}_{3,3}-bound of 2.8(b) replaces the integrability of the kernel.
5. 3.3: for integer s the trace gives only Σ_{i<=s+1}α_i >= 0; a_1 = α_{s+1} may be much smaller than a. All later estimates use the field on supp μ, f(r) = a_1r+aT^{ε_1-1}r², not a r.
6. Proposition 3.3: the recursion in ρ → 4ρ loses only log T, because the exponent of X(4ρ) is 1/2.
7. 3.7: 𝔇 contains the far charges (~ ar), so the cubic estimate had to be localized; the large positive eigenvalues of 𝐀 have the good sign in (3.13).
8. (3.14): a_1 cancels; both cases give t_1 >= T^{2/3-Cε}.

**Numerical checks (evidence only; EX/code_n055_R3_blind/).** `check_R3.py`: for all integers 3 <= s <= d-2, 5 <= d <= 19 the phases for the orders (s-b,s) lie in (0,π) for b in {1.8,…,1.999} (s-b > 1, l <= 13). `poly_R3.py`: the polynomials in 4.1.

**Test of Theorem 2.** H^{k-1} on a hyperplane: (L1) with a = 1 and (L3) hold, (L2) fails for every b < 2. Lebesgue measure on R^k: (L2), (L3) hold, (L1) fails.

**Consequence for Question 10.4.** The answer is yes for the integers s >= 5 with s = 5, or s >= d-3, or d <= 19 (and the further pairs in 4.1), if d >= s+2, i.e. s < d-1. Together with [B2, Theorem 2]: for d <= 11 the question is open only for s = 2, 3, 4 (as far as my reports go).

**Not claimed:** s = 2, 3, 4; all dimensions; exponents >= 2(s-1)/3.
Finished: 30 December 2026, 03:26 AM PT.
