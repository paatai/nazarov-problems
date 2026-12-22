Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `singular-almost-intertwiners`, problem N013

Read: the brief `blind_statements_A.md`, `targets/ROLES.md`, the sheet `problems/N013-*/problem.tex`, and the literature listed in §8. Nothing else in the
target folder was opened. Bar = complex conjugate, hat = Fourier transform as defined where it is used.

## 0. Verdicts

| claim | verdict | where |
|---|---|---|
| P1 (rank 3 counterexample; every r ≥ 3) | **VALID**, own complete proof. The limit along a subsequence is the operator −(9/(2π))U^{−1}. For every r ≥ 3 the example can be taken with μ singular continuous. | Thm A (§2), Thm 1 (§3) |
| P2 (one-sided averages, rank ≤ 4) | **VALID**, own complete proof | Thm A, Thm 2 (§4) |
| P3 (not a finite sum of commutators with property (3)) | **VALID**, own complete proof (also for absolutely convergent infinite sums); K_ν must be integral operators for the statement to make sense | Thm 3 (§5) |
| P4 (rank one) | **VALID**, own complete proof | Thm 4 (§6) |
| P5 (literature) | **agrees with my search**: P1–P3 not found in print; P4 known in substance (Kapustin 2005/2010/2013/2015) | §8 |

**Mechanism.** Ω = ∏D_j is a product of finite sets of reals with the uniform product measure, θ(ω) = Σℓ_jω_j with scales ℓ_j ↓ 0 extremely fast, and μ is the law of e^{iθ}. A kernel
κ(ω,ω') = Σ_{i≤m}β_i(ω)(γ_i(ω')−γ_i(ω)) + δ(ω')−δ(ω) has rank ≤ m+2 and vanishes on the diagonal. One can choose β, γ, δ so that at scale j the kernel κ/(ξ−z) of X is a prescribed finite matrix M_j (a
"block"). If M_j has zero row and column sums, the parts of X at different scales are orthogonal (martingale differences), so X is bounded. The averages at time N ≈ ρ/ℓ_j see only the block M_j, and are close to a multiple of
U^{−1} given by an average over (0,ρ) or (−ρ,0) of e_j(x) = (M_je^{ixa},e^{ixa}). For rank 3 (m = 1) there is a 4-point block for which e is not even; for rank 4 (m = 2) there are blocks for which e is almost 0 on (0,∞) and not on
(−∞,0).

## 1. Conventions

(·,·) is linear in the first variable. "T has the kernel t(ξ,z)" means (Tf)(z) = ∫t(ξ,z)f(ξ)dμ(ξ) (first variable = input), as in arXiv:1504.03820. For a bounded kernel x(ξ,z) of X, XU−UX has the kernel (ξ−z)x(ξ,z) and
U^{−n}XU^n has the kernel (ξ/z)^nx(ξ,z), n ∈ ℤ.

**Lemma W (Wiener).** Let μ have no atoms and let T be compact on L²(μ). Then (1/N)Σ_{n=1}^N|(U^{∓n}TU^{±n}f,g)| → 0 for all f, g ∈ L²(μ).
*Proof.* For T = (·,u)v the n-th term is at most ‖v‖‖g‖·|∫ζ^{±n}fū dμ|. By Wiener's theorem the means of |∫ζ^nfū dμ|² tend to the sum of the squared masses of the atoms of fū·μ, i.e. to 0; use Cauchy–Schwarz. Finite sums
and norm limits give all compact T. ∎

## 2. The gluing theorem

**Blocks.** Let m ≥ 1. A *block* is 𝔟 = (D; B_1,…,B_m; G_1,…,G_m; Δ) with D ⊂ ℝ finite, |D| ≥ 2, and B_i, G_i, Δ: D → ℂ. Let ν be the uniform probability measure on D,

 κ_𝔟(a,b) = Σ_{i≤m}B_i(a)(G_i(b)−G_i(a)) + Δ(b)−Δ(a),  M_𝔟(a,b) = κ_𝔟(a,b)/(a−b) for a ≠ b,  M_𝔟(a,a) = 0.

M_𝔟 also denotes the operator (M_𝔟f)(b) = ∫M_𝔟(a,b)f(a)dν(a) on L²(ν). The block is *balanced* if Σ_aM_𝔟(a,b) = 0 for every b and Σ_bM_𝔟(a,b) = 0 for every a. Put

 e_𝔟(x) = ∫∫M_𝔟(a,b)e^{ix(a−b)}dν(a)dν(b) = (M_𝔟φ_x,φ_x), φ_x(a) = e^{ixa}, x ∈ ℝ.

Then |e_𝔟| ≤ ‖M_𝔟‖, and e_𝔟(0) = 0 if 𝔟 is balanced. Let L(𝔟) ≥ 1 be a number that dominates |a|, |B_i(a)|, |G_i(a)|, |Δ(a)|, |M_𝔟(a,b)| and 1/|a−b| (a ≠ b in D). Then |e_𝔟'| ≤ ∫∫|M_𝔟||a−b| ≤ 2L(𝔟)², so for a balanced block
|e_𝔟(x)| ≤ 2L(𝔟)²|x|.

**Data.** Let 𝔟_1, 𝔟_2, … be balanced blocks with the same m and Λ := sup_j‖M_j‖ < ∞ (index j instead of 𝔟_j). Put n_j = |D_j|, L_j = L(𝔟_j), w_1 = 1, w_j = 1/(n_1⋯n_{j−1}), Ω = ∏D_j, P = ⊗ν_j. For scales ℓ_j > 0 put
η_j = (ℓ_j/w_j)^{1/2} and

 θ(ω) = Σ_jℓ_jω_j, θ^{<j} = Σ_{k<j}ℓ_kω_k, Z(ω) = e^{iθ(ω)}, μ = law of Z under P,
 β_i(ω) = Σ_jη_jB_{j,i}(ω_j), β_i^{<j} = Σ_{k<j}η_kB_{k,i}(ω_k), γ_i(ω) = Σ_jη_jG_{j,i}(ω_j),
 δ(ω) = Σ_j[η_j²Δ_j(ω_j) − η_jΣ_iβ_i^{<j}(ω)G_{j,i}(ω_j)],
 κ(ω,ω') = Σ_iβ_i(ω)(γ_i(ω')−γ_i(ω)) + δ(ω')−δ(ω).

**Smallness conditions.** Each is an upper bound for ℓ_j in terms of 𝔟_1,…,𝔟_j and ℓ_1,…,ℓ_{j−1} (minima over k < j are void for j = 1):

- (C1) L_jη_j ≤ 2^{−j−2}·min{1, min_{k<j}2^{−k}ℓ_k/((5m+2)L_k)};
- (C2) L_jℓ_j ≤ 2^{−j}·min{1, min_{k<j}ℓ_k²};
- (C3) 12L_j⁴ℓ_j/w_j ≤ 2^{−j−1};
- (C4) ℓ_j ≤ 4^{−j}·min_{k<j}ℓ_k/(4πjL_k²L_j²).

**Theorem A.** Under (C1)–(C4):

(a) Z is injective on Ω; μ has no atoms and its closed support has Lebesgue measure zero. So L²(μ) = L²(Ω,P), and U is multiplication by Z.

(b) There is a bounded X on L²(μ), ‖X‖ ≤ Λ+1, such that XU−UX is the operator with the bounded continuous kernel κ. In particular rank(XU−UX) ≤ m+2.

(c) Let I_N = {0,…,N−1} or I_N = {1,…,N}, and A_N^± = (1/N)Σ_{n∈I_N}U^{∓n}XU^{±n}. There are integers j(N) → ∞ and numbers π_j(n) ∈ [0,1] such that for all f, g ∈ L²(μ), as N → ∞,

 (A_N^±f,g) = −i(U^{−1}f,g)·a^±_{j(N)}(N) + o(1), where a_j^±(N) = (1/N)Σ_{n∈I_N}π_j(n)e_j(±nℓ_j).

(d) Let ρ > 0 and suppose N_j := ρ/ℓ_j ∈ ℕ for infinitely many j. Along these j, for all f, g ∈ L²(μ),

 (A^±_{N_j}f,g) = −i(U^{−1}f,g)·(1/ρ)∫_0^ρe_j(±x)dx + o(1).

*Proof.* By (C1), (C2) all series converge uniformly, Σ_jη_jL_j ≤ 1/4, |θ| ≤ Σ_jℓ_jL_j ≤ 1 and |β_i|, |β_i^{<j}|, |γ_i| ≤ 1. By (C3), 12L_j³ℓ_j ≤ 1/4. Also

 t_j := Σ_{k>j}η_kL_k ≤ 2^{−j−2}ℓ_j/((5m+2)L_j), s_j := Σ_{k>j}ℓ_kL_k ≤ ℓ_j².  (2.1)

*Step 1 (κ at scale j).* For ω ≠ ω' let j = j(ω,ω') be the first index with ω_j ≠ ω'_j, and a = ω_j, b = ω'_j. Then

 κ(ω,ω') = η_j²κ_j(a,b) + r_1, |r_1| ≤ (5m+2)t_j.  (2.2)

Indeed γ_i(ω')−γ_i(ω) = η_j(G_{j,i}(b)−G_{j,i}(a)) + O_1, |O_1| ≤ 2t_j, and β_i(ω) = β_i^{<j}+η_jB_{j,i}(a)+O_2, |O_2| ≤ t_j, where β_i^{<j} is the same for ω and ω'. So
β_i(ω)(γ_i(ω')−γ_i(ω)) = (β_i^{<j}+η_jB_{j,i}(a))·η_j(G_{j,i}(b)−G_{j,i}(a)) + O_3 with |O_3| ≤ |β_i(ω)|·2t_j + t_j·2η_jL_j ≤ 3t_j. In δ(ω')−δ(ω) the terms of index < j cancel, the term of index j is
η_j²(Δ_j(b)−Δ_j(a)) − η_jΣ_iβ_i^{<j}(G_{j,i}(b)−G_{j,i}(a)), and the terms of index k > j contribute at most 2Σ_{k>j}(η_k²L_k+mη_kL_k) ≤ 2(1+m)t_j. Adding up, the terms with β_i^{<j} cancel, and the error is at most
(3m+2(1+m))t_j = (5m+2)t_j. (For ω = ω' both sides of (2.2) vanish, for every j.)

*Step 2 (ξ−z at scale j).* θ(ω) = θ^{<j}+ℓ_ja+τ and θ(ω') = θ^{<j}+ℓ_jb+τ' with |τ|, |τ'| ≤ s_j ≤ ℓ_j². As |e^{iy}−1−iy| ≤ y²/2,

 Z(ω)−Z(ω') = e^{iθ^{<j}}(iℓ_j(a−b)+r_2), |r_2| ≤ 2s_j+(ℓ_jL_j+s_j)² ≤ 6L_j²ℓ_j².

Since |a−b| ≥ 1/L_j, |r_2|/(ℓ_j|a−b|) ≤ 6L_j³ℓ_j ≤ 1/8. So Z(ω) ≠ Z(ω'), and

 1/(Z(ω)−Z(ω')) = −ie^{−iθ^{<j}}(ℓ_j(a−b))^{−1}(1+r_3), |r_3| ≤ 12L_j³ℓ_j.  (2.3)

*Proof of (a).* Injectivity is Step 2. A cylinder with ω_1,…,ω_j prescribed has measure 1/(n_1⋯n_j) ≤ 2^{−j}, so points of Ω are P-null and, by injectivity, μ has no atoms. For each j the compact set θ(Ω) is covered by 1/w_j intervals
of length 2Σ_{k≥j}ℓ_kL_k ≤ 2Σ_{k≥j}2^{−k}w_k ≤ 2^{2−j}w_j (by (C3) and w_k ≤ w_j), so |θ(Ω)| ≤ 2^{2−j} for every j, and |θ(Ω)| = 0. The support of μ is the image of θ(Ω) under t ↦ e^{it}. Z is a homeomorphism onto it. ∎(a)

*Step 3 (the kernel of X).* Put x = κ/(Z(ω)−Z(ω')) off the diagonal (the diagonal is P⊗P-null). As η_j²/ℓ_j = 1/w_j, (2.2) and (2.3) give, with j = j(ω,ω'),

 x(ω,ω') = −ie^{−iθ^{<j}}w_j^{−1}M_j(ω_j,ω'_j) + r_4,
 |r_4| ≤ w_j^{−1}L_j·12L_j³ℓ_j + 2(5m+2)t_jL_j/ℓ_j ≤ 2^{−j−1}+2^{−j−1} = 2^{−j}

by (C3) and (2.1). Let x_j(ω,ω') = −ie^{−iθ^{<j}}w_j^{−1}M_j(ω_j,ω'_j) if ω_k = ω'_k for all k < j, and x_j = 0 otherwise. As M_j(a,a) = 0, x_j lives on Θ_j := {j(ω,ω') = j}. The sets Θ_j are disjoint and cover the complement of the
diagonal. So x = Σ_jx_j+r_4 with |r_4| ≤ 2^{−j} on Θ_j.

*Step 4 (boundedness).* L²(Ω) = L²(D_1×⋯×D_{j−1})⊗L²(D_j)⊗L²(∏_{k>j}D_k), and w_j^{−1}1{ω_k = ω'_k, k<j} is the kernel of the identity of the first factor. So the operator with kernel x_j is

 X_j = −ie^{−iθ^{<j}}·(Id⊗M_j⊗E), E = orthogonal projection onto the constants.

Let Q_j be the orthogonal projection of L²(ν_j) onto {1}^⊥ and Π_j = Id⊗Q_j⊗E. Balanced means M_j1 = 0 and ran M_j ⊥ 1, that is M_j = Q_jM_jQ_j. Multiplication by e^{−iθ^{<j}} commutes with Π_j. So X_j = Π_jX_jΠ_j and ‖X_j‖ = ‖M_j‖ ≤ Λ. The
Π_j are mutually orthogonal: for j < k, in the coordinate k, Π_j has the factor E and Π_k has the factor Q_k, and EQ_k = 0. Hence for finite F, ‖Σ_{j∈F}X_jf‖² = Σ_{j∈F}‖X_jΠ_jf‖² ≤ Λ²Σ_{j∈F}‖Π_jf‖². So ΣX_j converges
strongly, with norm ≤ Λ. The operator R with kernel r_4 satisfies ‖R‖²_{HS} ≤ Σ_j4^{−j}(P⊗P)(Θ_j) ≤ 1/4. Put X = R+Σ_jX_j.

*Step 5 (commutator).* Let X^{(J)} have the kernel x·1{j(ω,ω') ≤ J}. It equals Σ_{j≤J}X_j plus the operator with kernel r_4·1{j(ω,ω') ≤ J}, so X^{(J)} → X strongly. Its kernel is bounded, so X^{(J)}U−UX^{(J)} has the kernel
(Z(ω)−Z(ω'))x·1{j ≤ J} = κ·1{j(ω,ω') ≤ J} → κ in L²(P⊗P). Hence XU−UX has the kernel κ. Expanding, κ(ω,ω') = [−Σβ_iγ_i−δ](ω)·1 + Σ_{i≤m}β_i(ω)γ_i(ω') + 1·δ(ω'), which has rank ≤ m+2. ∎(b)

*Step 6 (exact formula for the averages).* Let f, g depend only on ω_1,…,ω_{J−1}, let j ≥ J, n ∈ ℤ. If ω_k = ω'_k for k < j, then f(ω)ḡ(ω')e^{−iθ^{<j}} = (fḡe^{−iθ^{<j}})(ω) and θ(ω)−θ(ω') = ℓ_j(ω_j−ω'_j)+Σ_{k>j}ℓ_k(ω_k−ω'_k). By
independence of the coordinates,

 (U^{−n}X_jU^nf,g) = ∫∫x_j(ω,ω')e^{in(θ(ω)−θ(ω'))}f(ω)ḡ(ω')dPdP = −i·c_j(f,g)·e_j(nℓ_j)·π_j(n),  (2.4)
 c_j(f,g) = ∫fḡe^{−iθ^{<j}}dP, π_j(n) = ∏_{k>j}|∫e^{inℓ_ka}dν_k(a)|² ∈ [0,1], π_j(−n) = π_j(n).

*Step 7 (which scale matters).* By (2.4), the average of (U^{∓n}X_jU^{±n}f,g) over n ∈ I_N is −ic_j(f,g)a_j^±(N) for j ≥ J. Moreover, for all j and N ≥ 1,

 |a_j^±(N)| ≤ 2L_j²Nℓ_j,  |a_j^±(N)| ≤ 2πL_j²/(Nℓ_j).  (2.5)

The first bound is |e_j(x)| ≤ 2L_j²|x|. For the second one, by independence a_j^±(N) = ∫∫M_j(ω_j,ω'_j)D^±(θ_{≥j}(ω)−θ_{≥j}(ω'))dPdP with θ_{≥j} = Σ_{k≥j}ℓ_kω_k and D^±(t) = (1/N)Σ_{n∈I_N}e^{±int}. For 0 < |t| ≤ π,
|D^±(t)| ≤ 2/(N|e^{it}−1|) ≤ π/(N|t|); and if ω_j ≠ ω'_j, then t = θ_{≥j}(ω)−θ_{≥j}(ω') satisfies |t| ≤ 2 < π and |t| ≥ ℓ_j/L_j−2ℓ_j² ≥ ℓ_j/(2L_j).

Put N_j^− = 2^{−j}/(2L_j²ℓ_j). By (C4) with k = j−1 this is strictly increasing to ∞. For N ≥ N_1^− let j(N) be the largest j with N_j^− ≤ N; j(N) → ∞. Let j = j(N). If k > j, then N < N_{j+1}^− ≤ N_k^− and |a_k^±(N)| ≤ 2^{−k}. If k < j, then
|a_k^±(N)| ≤ 2πL_k²/(N_j^−ℓ_k) = 4π2^jL_k²L_j²ℓ_j/ℓ_k ≤ 2^{−j}/j by (C4). So Σ_{k≠j(N)}|a_k^±(N)| ≤ 2·2^{−j(N)} → 0.

*Proof of (c).* Let f, g be as in Step 6. R is compact and X_1,…,X_{J−1} have finite rank (the D_k are finite), so their averages tend to 0 by Lemma W. As ΣX_j converges strongly, (A_N^±f,g) = o(1)−iΣ_{k≥J}c_k(f,g)a_k^±(N) =
o(1)−ic_{j(N)}(f,g)a^±_{j(N)}(N), because |c_k| ≤ ‖f‖‖g‖. Finally c_j(f,g) → ∫fḡe^{−iθ}dP = (U^{−1}f,g), and |a_j^±| ≤ Λ. This proves (c) for functions of finitely many coordinates. They are dense, and both sides of (c) are sesquilinear forms
bounded by (Λ+1)‖f‖‖g‖, so (c) holds for all f, g. ∎(c)

*Proof of (d).* Let N = ρ/ℓ_j. For large j, N_j^− ≤ N because 2^{−j}/(2L_j²) ≤ ρ, and N < N_{j+1}^− because N_{j+1}^− = 2^{−j−2}/(L_{j+1}²ℓ_{j+1}) ≥ 2^{−j−2}·4^{j+1}·4π(j+1)L_j²/ℓ_j by (C4). So j(N) = j. For 0 ≤ n ≤ N, since
1−∏x_k ≤ Σ(1−x_k) on [0,1] and 1−|∫e^{iya}dν_k(a)|² = ∫∫(1−cos y(a−b))dν_kdν_k ≤ 2L_k²y²,

 0 ≤ 1−π_j(n) ≤ 2Σ_{k>j}(nℓ_kL_k)² ≤ 2(ρ/ℓ_j)²s_j² ≤ 2ρ²ℓ_j² → 0.

And |(1/N)Σ_{n∈I_N}e_j(±nℓ_j)−(1/ρ)∫_0^ρe_j(±x)dx| ≤ ℓ_jsup|e_j'| ≤ 2L_j²ℓ_j → 0 by (C3). Insert both in (c). ∎

## 3. P1

**The block 𝔟_*.** m = 1, D = {−7,−1,1,7}, σ(±7) = 1, σ(±1) = −1, so that a²−25 = 24σ(a) on D, and

 B(a) = (a+5)σ(a), G(a) = (a−5)σ(a), Δ(a) = 5a/3 − a²/2.

**Lemma 1.** For a ≠ b in D, M_*(a,b) = σ(a)σ(b)(b−5) + (a+b)/2 − 5/3. The block is balanced, κ_* has rank 3, and

 e_*(−x) − e_*(x) = −i(d/dx)S(x)², S(x) = ∫σ(a)e^{ixa}dν(a) = (cos 7x − cos x)/2.

*Proof.* B(a)G(a) = a²−25 = 24σ(a) = σ(a)σ(b)·24σ(b) = σ(a)σ(b)(b²−25), so B(a)(G(b)−G(a)) = σ(a)σ(b)(b−5)[(a+5)−(b+5)] = (a−b)σ(a)σ(b)(b−5). Also Δ(b)−Δ(a) = (a−b)((a+b)/2−5/3). This is the formula for M_*. Over D,
Σσ(a) = Σaσ(a) = Σa = 0. So Σ_{b≠a}M_*(a,b) = −σ(a)²(a−5)+(3a−a)/2−5 = 0 and Σ_{a≠b}M_*(a,b) = −σ(b)²(b−5)+(3b−b)/2−5 = 0.
Rank: κ_* = −(BG+Δ)⊗1+B⊗G+1⊗Δ. If c_0+c_1G+c_2Δ = 0 on D, its odd part is c_1aσ(a)+(5/3)c_2a = 0; a = 7 and a = 1 give c_1+(5/3)c_2 = 0 = −c_1+(5/3)c_2, so c_1 = c_2 = c_0 = 0. The relation c_0+c_1B+c_2(BG+Δ) = 0
has the same odd part (BG = 24σ is even), so again all c_i = 0. Both triples are linearly independent, so rank κ_* = 3.
Finally M_*(a,b)−M_*(b,a) = −(a−b)σ(a)σ(b), hence e_*(−x)−e_*(x) = −2i∫∫M_*(a,b)sin(x(a−b)) = i∫∫(a−b)σ(a)σ(b)sin(x(a−b)) = −i(d/dx)∫∫σ(a)σ(b)cos(x(a−b)) = −i(d/dx)|S(x)|². ∎

**Theorem 1 (P1).** Take all blocks equal to 𝔟_* and ℓ_j = π/(6N_j), N_j ∈ ℕ, so small that (C1)–(C4) hold (possible, because these are only upper bounds). Then μ is singular continuous, X is bounded on L²(μ), rank(XU−UX) = 3, and for
V_N = (1/N)Σ_{n=1}^N(U^nXU^{−n}−U^{−n}XU^n)

 V_{N_j} → −(9/(2π))·U^{−1} in the weak operator topology; in particular (V_{N_j}z,1) → −9/(2π) ≠ 0.

*Proof.* V_N = A_N^−−A_N^+ with I_N = {1,…,N}. By Theorem A(d) with ρ = π/6 and Lemma 1,
(V_{N_j}f,g) → −i(U^{−1}f,g)·(1/ρ)∫_0^ρ(e_*(−x)−e_*(x))dx = −i(U^{−1}f,g)·(−i/ρ)(S(ρ)²−S(0)²) = −(S(ρ)²/ρ)(U^{−1}f,g),
and S(0) = 0, S(π/6) = −√3/2, so S(ρ)²/ρ = (3/4)(6/π) = 9/(2π). For f = z, g = 1 we have (U^{−1}z,1) = 1.
Rank: it is ≤ 3 by Theorem A(b). If it were ≤ 2, all 3×3 minors of κ would vanish P-a.e., hence everywhere, since κ is continuous and P has full support. Fix all coordinates except the j-th one and let ω^a be the point with j-th coordinate a ∈ D. By
(2.2) and (2.1), |η_j^{−2}κ(ω^a,ω^b)−κ_*(a,b)| ≤ 7t_jw_j/ℓ_j ≤ 2^{−j}. As κ_* has a non-zero 3×3 minor, so has κ for large j: a contradiction. ∎

**Remarks.** 1. *Values, and no limit at all.* Multiplying X by positive constants gives every negative number as a subsequential limit of (V_Nz,1); the factor 128/135 gives −64/(15π). With ℓ_j = π/(24N_j') both ρ = π/6 and ρ = π/4 are
admissible, and S(π/4) = 0, so V_N → 0 along N = π/(4ℓ_j), while V_N → −(9/(2π))U^{−1} along N = π/(6ℓ_j).

2. *Every r > 3.* (i) As in the brief: V = diag(1,−1), Y = ((0,1),(0,0)) on ℂ² have YV−VY = −2Y of rank 1. The direct sum of (U,X) and r−3 copies of (V,Y) is a singular unitary operator with a commutator of rank exactly r, and its averages restricted
to L²(μ) are those of Theorem 1. (ii) One can also keep the measure μ of Theorem 1, which has no atoms. Let C_1 ≠ C_2 be first-generation cylinders and add to X the operator Y' with the kernel Σ_{i≤r−3}p_i(ω)q_i(ω')/(Z(ω)−Z(ω')), p_i ∈ L^∞ supported in
C_1, q_i ∈ L^∞ supported in C_2. The kernel is bounded (|Z(ω)−Z(ω')| is bounded below on C_1×C_2), so Y' is compact and by Lemma W its averages tend to 0. The new commutator has the kernel κ+Σp_i⊗q_i. Its rank is exactly r if p_1,…,p_{r−3} are linearly
independent modulo span{βγ+δ, β, 1} and q_1,…,q_{r−3} are linearly independent modulo span{1, γ, δ}; such p_i, q_i exist since L^∞(C_1), L^∞(C_2) are infinite dimensional.

3. *Where the block comes from.* For m = 1 the part of M that matters is ½(M(a,b)−M(b,a)) = −½(B(a)−B(b))(G(a)−G(b))/(a−b), and balance forces its row sums to vanish. With B = 1/(a−r), G = 1/(a+r) (up to factors) it becomes proportional to
(a−b)σ(a)σ(b), σ ~ 1/(a²−r²), and its row sums vanish if and only if Σσ = Σaσ = 0. On {±p,±q} with r² = (p²+q²)/2 this holds. Then Δ is found from a linear system. Two consistency checks: if B or G is constant, then κ_𝔟(b,a) = −κ_𝔟(a,b),
κ_𝔟 has rank ≤ 2, M is symmetric and e is even, in agreement with Bessonov's theorem; and if G is real and B = cG+d with c ≠ 0, then all terms in the row sum for the largest a have the same sign up to the factor c, so a balanced block of this form has G constant.

4. *The case X = Id also fails for finite-rank perturbations.* There are unitarily equivalent unitary operators V_1, V_2 with singular continuous spectral measure and rank(V_2−V_1) ≤ 6 for which the Cesàro means of V_2^nV_1^{−n}−V_2^{−n}V_1^n do not tend
to 0 weakly. *Proof.* On L²(μ)⊕L²(μ) let V_1 = U⊕U and A = ((0,X),(X^*,0)) = A^*, X from Theorem 1. The rank of AV_1−V_1A is 3+3, since X^*U−UX^* = U(XU−UX)^*U. For small real t let W = (1+itA)(1−itA)^{−1} = −1+2S, S = (1−itA)^{−1}, a
unitary operator, and V_2 = WV_1W^*. Then WV_1−V_1W = 2(SV_1−V_1S) = 2it·S(AV_1−V_1A)S has rank ≤ 6, and V_2−V_1 = (WV_1−V_1W)W^*. Moreover V_2^nV_1^{−n}−V_2^{−n}V_1^n = W(V_1^nW^*V_1^{−n}−V_1^{−n}W^*V_1^n) and W^* = 1−2itA+O(t²) in
norm. The Cesàro means of V_1^nAV_1^{−n}−V_1^{−n}AV_1^n along N_j tend weakly to an operator 𝒱 with corner −(9/(2π))U^{−1}, so every weak cluster point of the means in question along N_j is W(−2it𝒱+O(t²)) ≠ 0 for small t ≠ 0. ∎

## 4. P2

**The blocks 𝔟^{(n)}, n ≥ 2.** m = 2. Let dν(b) = db/(π(1+b²)) (Cauchy distribution), v(b) = (b+i)/(b−i), |v| = 1. Let D^{(n)} = {b_k = −cot(π(k−½)/n): 1 ≤ k ≤ n} (the quantiles of ν of orders (k−½)/n), let ν_n be uniform on D^{(n)}, and

 B_1(a) = a·v̄(a), G_1(b) = v(b), B_2(a) = −v̄(a), G_2(b) = b·v(b), Δ(b) = −b/(n−1).

Put v̂_n(x) = ∫v(b)e^{−ixb}dν_n(b), v̂(x) = ∫v(b)e^{−ixb}dν(b).

**Lemma 2.** (i) M(a,b) = v̄(a)v(b)+1/(n−1) for a ≠ b. The block is balanced, ‖M‖ ≤ 1, and |e(x)−|v̂_n(x)|²| ≤ 1/(n−1) for all real x.
(ii) v̂_n → v̂ uniformly on compact sets; v̂(x) = 0 for x ≥ 0 and v̂(x) = 2xe^x for x < 0.
(iii) Let ℓ(n) = 1/(2max_{D^{(n)}}|b|). Then sup_{0<ℓ≤ℓ(n)}sup_{N≥1}(1/N)Σ_{k=0}^{N−1}|v̂_n(kℓ)|² → 0 as n → ∞.

*Proof.* (i) B_1G_1+B_2G_2 = a|v|²−a|v|² = 0, so κ(a,b) = a·v̄(a)v(b)−v̄(a)·b·v(b)+(a−b)/(n−1) = (a−b)(v̄(a)v(b)+1/(n−1)). For b = −cot φ, v(b) = (−cos φ+i sin φ)/(−cos φ−i sin φ) = e^{−2iφ}, so v(b_k) = e^{−2πi(k−½)/n} and Σ_kv(b_k) = 0. Hence
Σ_{b≠a}M(a,b) = v̄(a)(0−v(a))+1 = 0 and Σ_{a≠b}M(a,b) = (0−v̄(b))v(b)+1 = 0. The full kernel v̄(a)v(b)+1/(n−1) has the constant diagonal n/(n−1), and removing it subtracts (1/n)(n/(n−1))Id. So M = (·,v)v+(n−1)^{−1}((·,1)1−Id). Since v and 1 are orthonormal
in L²(ν_n), M is self-adjoint with eigenvalues 1−1/(n−1), 0 and −1/(n−1). Finally e(x) = (Mφ_x,φ_x) = |(φ_x,v)|²+(n−1)^{−1}(|(φ_x,1)|²−1), and |(φ_x,v)| = |v̂_n(x)|.
(ii) v̂_n(x) is the midpoint Riemann sum with n nodes of Ψ_x(s) = e^{−2πis}e^{ix cot πs} on (0,1), and ∫_0^1Ψ_x(s)ds = v̂(x) (substitute b = −cot πs). For 0 < τ < 1/4 the Ψ_x with |x| ≤ R are equicontinuous on [τ,1−τ], so the parts of the sums over [τ,1−τ]
converge uniformly in |x| ≤ R; the rest of the sum is at most 2τ+2/n, that of the integral at most 2τ. This gives the uniform convergence. Next, v̂(x) = π^{−1}∫e^{−ixb}(b−i)^{−2}db. For x ≥ 0 close the contour in the lower half-plane, where the integrand is analytic and
|e^{−ixb}| ≤ 1: the integral is 0. For x = −y < 0 close it in the upper half-plane: π^{−1}·2πi·(iy)e^{−y} = −2ye^{−y}.
(iii) Let R ≥ 1. If Nℓ ≤ R, the mean is at most sup_{[0,R]}|v̂_n|², which tends to 0 by (ii). If Nℓ > R, write |v̂_n(x)|² = ∫∫v̄(a)v(b)e^{ix(a−b)}dν_ndν_n. As ℓ|a−b| ≤ 1 < π, the mean is at most (see Step 7)
∫∫min(1,π/(Nℓ|a−b|))dν_ndν_n ≤ sup_aν_n([a−R^{−1/2},a+R^{−1/2}])+πR^{−1/2} ≤ 2R^{−1/2}+1/n+πR^{−1/2},
because an interval containing q of the points b_k has ν-measure ≥ (q−1)/n, and ν(I) ≤ |I|/π. Let n → ∞ and then R → ∞. ∎

**Theorem 2 (P2).** Take 𝔟_j = 𝔟^{(j+1)} and ℓ_j = 1/N_j, N_j ∈ ℕ, with (C1)–(C4). Then μ is singular continuous, X is bounded on L²(μ), rank(XU−UX) ≤ 4, and in the weak operator topology

 (1/N)Σ_{n=0}^{N−1}U^{−n}XU^n → 0, while (1/N)Σ_{n=1}^NU^nXU^{−n} → −iF(1)U^{−1} along N = N_j and → −iF(2)U^{−1} along N = 2N_j,

where F(ρ) = (1/ρ)∫_0^ρ4y²e^{−2y}dy = (1−(2ρ²+2ρ+1)e^{−2ρ})/ρ; F(1) = 1−5e^{−2} ≈ 0.323 ≠ F(2) = (1−13e^{−4})/2 ≈ 0.381. So the second sequence of means has no weak limit.

*Proof.* Λ ≤ 1 and m = 2, so Theorem A applies. By Lemma 2(i) and 0 ≤ π_j ≤ 1, for I_N = {0,…,N−1}, |a_j^+(N)| ≤ (1/N)Σ_{n<N}|v̂_{j+1}(nℓ_j)|²+1/j. By Lemma 2(iii) this tends to 0 as j → ∞, uniformly in N (ℓ_j ≤ ℓ(j+1) by (C3)). As
j(N) → ∞, Theorem A(c) gives the first claim. The second one is Theorem A(d) with ρ = 1 and ρ = 2, since (1/ρ)∫_0^ρe_j(−x)dx → (1/ρ)∫_0^ρ|v̂(−x)|²dx = F(ρ) by Lemma 2(i),(ii). ∎

*Remark.* By Bessonov's theorem rank ≥ 3 is necessary in P2. Whether rank 3 is possible was not needed and is not decided here.

## 5. P3

**Theorem 3.** (i) [= Theorem, part 1), of arXiv:1504.03820, there for l ∈ L²(μ×μ).] Let μ have no atoms, let Y be bounded on L²(μ), and let L = YU−UY be an integral operator with the kernel l, ∫|l(ξ,z)|dμ(ξ) < ∞ for a.e. z. If
γ(z)l(ξ,z) = −γ(ξ)l(z,ξ) a.e. for a measurable γ with 0 < |γ| < ∞ a.e., then V_N[Y] := (1/N)Σ_{n=1}^N(U^nYU^{−n}−U^{−n}YU^n) → 0 weakly.
(ii) The rank 3 commutator K = XU−UX of Theorem 1 is not a finite sum of commutators as in (i). It is not even a sum ΣK_ν, K_ν = X_νU−UX_ν as in (i), with Σ‖X_ν‖ < ∞.

*Proof.* (i) *Reduction.* φ_1 = min(1,1/|γ|) and φ_2 = γφ_1 are bounded by 1 and non-zero a.e. Let E_m = {z: ∫|l(ξ,z)|dμ(ξ) ≤ m}, χ_m its indicator, Y_m = (χ_mφ_2)(U)Y(χ_mφ_1)(U). The commutator L_m of Y_m with U has the kernel
l_m(ξ,z) = χ_m(z)φ_2(z)l(ξ,z)φ_1(ξ)χ_m(ξ) ∈ L¹(μ×μ), and l_m(z,ξ) = −l_m(ξ,z), because φ_2(ξ)l(z,ξ)φ_1(z) = −φ_2(ξ)φ_1(z)γ(z)l(ξ,z)/γ(ξ) = −φ_1(ξ)φ_2(z)l(ξ,z). Further (V_N[Y_m]f,g) = (V_N[Y]χ_mφ_1f,χ_mφ̄_2g). For fixed m the functions χ_mφ_1f, and also
χ_mφ̄_2g, with f, g Lipschitz are dense in χ_mL²(μ), and the subspaces χ_mL²(μ) increase to a dense subspace of L²(μ). As ‖V_N[Y]‖ ≤ 2‖Y‖, it is enough to show (V_N[Y_m]f,g) → 0 for Lipschitz f, g.
*Kernel of V_N[Y_m].* By telescoping, U^nY_mU^{−n}−Y_m = −Σ_{k=1}^nU^{k−1}L_mU^{−k} and U^{−n}Y_mU^n−Y_m = Σ_{k=0}^{n−1}U^{−k−1}L_mU^k. So U^nY_mU^{−n}−U^{−n}Y_mU^n has the kernel l_mh_n, h_n(ξ,z) = −z^{−1}Σ_{k=−n}^{n−1}(ξ/z)^k, and
(ξ−z)h_n(ξ,z) = (z/ξ)^n−(ξ/z)^n. Hence h_n(ξ,z) = h_n(z,ξ), the means H_N = (1/N)Σ_{n≤N}h_n satisfy |H_N| ≤ 2/|ξ−z|, and H_N → 0 for ξ ≠ z, since the means of ζ^{±n} tend to 0 for ζ = z/ξ ≠ 1.
*Conclusion.* Symmetrizing, (V_N[Y_m]f,g) = ∫∫H_Nl_m(ξ,z)f(ξ)ḡ(z) = ½∫∫H_Nl_m(ξ,z)[f(ξ)ḡ(z)−f(z)ḡ(ξ)]. The bracket is O(|ξ−z|), so the integrand is dominated by C|l_m| ∈ L¹(μ×μ) and tends to 0 off the diagonal, which is μ×μ-null. By dominated convergence the limit is 0.
(ii) If K = ΣK_ν with Σ‖X_ν‖ < ∞, then X−ΣX_ν commutes with U, so V_N[X] = ΣV_N[X_ν]. By (i) and ‖V_N[X_ν]‖ ≤ 2‖X_ν‖ this tends to 0 weakly, which contradicts Theorem 1. ∎

*Remark.* K has finite rank. So, for the measure μ of Theorem 1, Theorem 3 answers negatively the question of arXiv:1504.03820 whether the linear span of the commutators with property (3) contains all commutators of class 𝔖_2, of class 𝔖_1, or of finite rank.

## 6. P4

**Theorem 4.** Let Z: H_1 → H_2 be bounded, ZU_1−U_2Z = (·,a)b, and let U_1 or U_2 be singular. (i) μ_a ⊥ ν_b. (ii) If μ_a(𝕋∖A) = 0 = ν_b(A), then T = E_2(𝕋∖A)ZE_1(A) satisfies TU_1−U_2T = (·,a)b, so Z_0 = Z−T satisfies Z_0U_1 = U_2Z_0.
(iii) (1/N)Σ_{n=M+1}^{M+N}U_2^{−n}ZU_1^n → Z_0 in the weak operator topology, uniformly in M ∈ ℤ.

*Proof.* (i) Suppose not. By the Lebesgue decomposition of ν_b with respect to μ_a there are a Borel set S, C > 1 and a function h with μ_a(S) > 0, ν_b|_S = hμ_a|_S and 1/C ≤ h ≤ C on S. Let μ = μ_a|_S ≠ 0. It is singular: μ ≤ μ_a if U_1 is singular,
μ ≤ Cν_b if U_2 is singular. The maps J_1φ = φ(U_1)E_1(S)a from L²(μ) to H_1 and J_2φ = φ(U_2)E_2(S)b from L²(hμ) to H_2 are isometries and intertwine multiplication by the variable, U, with U_1 and U_2. Also J_1^*a = 1, J_2^*b = 1, and J_2^*U_2 = UJ_2^*. So
Y = J_2^*ZJ_1: L²(μ) → L²(hμ) is bounded, ‖Y‖ ≤ ‖Z‖, and (YU−UY)φ = (∫φdμ)·1. Write μ̂(k) = ∫ζ^{−k}dμ. By telescoping (as in §5), applied to the function 1,

 z·(U^{−n−1}YU^{n+1}−Y)1 − z·(U^nYU^{−n}−Y)1 = Σ_{k=0}^nμ̂(−k)z^{−k}+Σ_{k=1}^nμ̂(k)z^k = S_n(z) := Σ_{|k|≤n}μ̂(k)z^k.

Hence ‖S_n‖_{L²(hμ)} ≤ 4‖Z‖μ(𝕋)^{1/2} for all n, and Σ_{|k|≤n}|μ̂(k)|² = ∫S_ndμ ≤ μ(𝕋)^{1/2}‖S_n‖_{L²(μ)} ≤ 4C^{1/2}‖Z‖μ(𝕋). So Σ|μ̂(k)|² < ∞ and μ has a density in L² of the circle. As μ is singular, μ = 0, a contradiction.
(ii) E_1(A)a = a, E_2(𝕋∖A)b = b, and spectral projections commute with U_1, U_2. So TU_1−U_2T = E_2(𝕋∖A)((·,a)b)E_1(A) = (·,E_1(A)a)E_2(𝕋∖A)b = (·,a)b.
(iii) U_2^{−n}ZU_1^n = Z_0+U_2^{−n}TU_1^n. Let T_{N,M} be the average of U_2^{−n}TU_1^n over M < n ≤ M+N. If T_{N,M} → 0 weakly, uniformly in M, fails, there are f, g, ε > 0, N_i → ∞ and M_i with |(T_{N_i,M_i}f,g)| ≥ ε. Balls of B(H_1,H_2) are compact in the
weak operator topology, so there is a cluster point T_∞, and |(T_∞f,g)| ≥ ε. As ‖U_2^{−1}T_{N,M}U_1−T_{N,M}‖ ≤ 2‖T‖/N, we get T_∞U_1 = U_2T_∞, hence T_∞E_1(·) = E_2(·)T_∞. Also T_{N,M} = E_2(𝕋∖A)T_{N,M}E_1(A). So
T_∞ = E_2(𝕋∖A)T_∞E_1(A) = T_∞E_1(𝕋∖A)E_1(A) = 0, a contradiction. ∎

*Sharpness.* Singularity is needed: for the bilateral shift U_1 = U_2 = U on L²(𝕋) and the Riesz projection Z = P_+, ZU−UZ = (·,z̄)1 has rank one, μ_a = ν_b = Lebesgue measure, and U^{−n}P_+U^n tends to Id for n → +∞ and to 0 for n → −∞.

## 7. Numerics (evidence only; folder `code_blind_A/`)

- `block_check.py` (exact rational arithmetic): 𝔟_* is balanced, rank κ_* = 3, ‖M_*‖ = 5.13523…, limit value −9/(2π).
- `p1_multiscale.py` (400 digits; truncated products with 2 and 3 levels, κ and κ/(ξ−z) computed from the definitions; the scales used are 1.6e−9, 9.9e−31, 5.9e−75): ‖X‖ = 5.135231383779, equal to ‖M_*‖. (V_Nz,1) at N = π/(6ℓ_j) is −1.43239448251, −1.43239448783,
  −1.43239448783 for j = 1, 2, 3 (−9/(2π) = −1.43239448783), and |(V_Nz,1)| < 2e−9 at N = π/(4ℓ_j).
- `p2_block.py`: 𝔟^{(n)}, n = 4, 16, 64, 256, 1024: balanced up to rounding, norms 1−1/(n−1). For n = 4, 16, 64 the largest mean of |v̂_n|² over (0,ρ), ρ ≤ 400, is 0.253, 0.062, 0.015, about 1/n. The means over (−ρ,0), ρ = 1, 2, tend to F(1), F(2) (0.3233 and 0.3808 for n = 1024).
- `p2_multiscale.py` (220 digits, two levels, n = 12 and 24): ‖X‖ = 22/23 = 1−1/(n−1) with n = 24. At the second level the forward means of (·z,1) are at most 0.032 in modulus, the backward ones are −0.305i, −0.363i at ρ = 1, 2 (limits −0.323i, −0.381i, error O(1/n)).
- `perturbation_check.py`: rank count of §3, Remark 4, on a random finite-dimensional example: ranks 3 and 6.

## 8. P5: literature

**What is known, with the numbering of the versions read.**

- *The conjecture.* Stated in Bessonov–Kapustin, arXiv:1504.03820 (Complex Anal. Oper. Theory, DOI 10.1007/s11785-015-0496-1), quoting Conjecture 1.2 of Kapustin, Zap. Nauchn. Sem. POMI 376 (2010), 48–63 (J. Math. Sci. 172 (2011), 207–214). They write that it is formulated for finite rank "because
  the question is open for rank three and higher", and that it "contains the assertion that if one of the weak averaged wave operators of past or future exists, then the other exists as well". Theorem 1 above refutes the conjecture; Theorem 2 refutes this last assertion.
- *Rank ≤ 2.* Bessonov, arXiv:1106.5203, Theorem 1 (every s-regular summation method). One-sided limits can fail for rank 2: Kapustin, Funct. Anal. Appl. 46 (2012), 100–109, main theorem (in P2 only one of the two fails).
- *P3.* The span question is posed in arXiv:1504.03820 after its Theorem. The rank 3 kernel 1−Re(ξ̄z) discussed there violates (3), but it is a sum of two rank-two commutators with (3), so it does not give P3.
- *P4(i)* is the one-term case of Theorem 6.1 of Kapustin 2010, quoted in Kapustin 2012, in Kapustin, St. Petersburg Math. J. 24 (2013), 743–757, and in arXiv:1504.03820: if μ is singular and XU−UX = Σ(·,ū_k)v_k (finite sum), then Σu_kv_k = 0 μ-a.e. For perturbations it is the
  Aronszajn–Donoghue theorem. Liaw–Treil, arXiv:0810.2750, remark after Theorem 3.4, note that uniform boundedness of the regularized Cauchy transforms L²(μ) → L²(ν) forces the singular parts of μ, ν to be mutually singular, which is P4(i) in another language. Finite-rank and trace
  class versions ("vector mutual singularity") are in Liaw–Treil, arXiv:1806.08856, Theorem 6.2, and Liaw–Saksman–Treil, arXiv:2608.22563, Theorem 8.2 and Lemma 8.4.
- *P4(iii).* Existence of the averaged limits for rank one: Kapustin, St. Petersburg Math. J. 16 (2005), 691–702, and explicitly Theorem 7.1 of Kapustin 2010 (so stated in Kapustin 2012, §1, and in arXiv:1504.03820). The mechanism of (iii) is Lemma 5.1 of Kapustin 2013: if the spectral
  measures of U_1, U_2 are mutually singular, the Cesàro means of U_2^nXU_1^{−n} tend weakly to 0 for every bounded X; the reduction of rank one to this case is mentioned in Kapustin, Publ. Inst. Math. (Beograd) 97 (2015), 125–137, after Conjecture 2.1. I did not find the formula
  T = E_2(𝕋∖A)ZE_1(A) or the uniformity in M in print, but both follow at once from these results. So P4 should be presented as known in substance.

**Search for P1–P3.** I checked the citation lists of the five papers of Bessonov and Kapustin on averaged wave operators in two open citation indexes (neither lists any work citing the 2015 paper that restates the conjecture), Kapustin's publication list on Math-Net.Ru up to 2025
(nothing on this conjecture after 2015), arXiv listings (wave operators with singular spectrum or singular unitary operators; averaged wave operators; finite-rank commutators; almost intertwining; Clark measures; vector mutual singularity), and general web searches. The only citing work found
outside this group's own papers concerns scattering for quantum walks (arXiv:1912.04960). Kapustin–Poltoratski, J. Funct. Anal. 238 (2006), 313–326, show by a direct sum example that a.e. boundary convergence can fail for vector-valued pseudocontinuable functions; they do not treat averaged
wave operators. The papers around Clark measures that I looked at (Poltoratski's theorem on boundary values σ_α-a.e., as quoted in Kapustin 2013, and the Liaw–Treil papers above) concern rank one, or spectral measures, and not the difference of the two averages for higher rank. I found no
paper that contains or implies P1, P2 or P3. **Verdict: not in print, as far as I can tell.**
*Limits of the search:* the full texts of Kapustin 2005 and 2010 were not accessible; their Theorems 6.1 and 7.1 and Conjecture 1.2 are quoted here from the later papers. Subscription review databases were not searched.

## 9. Corrections and comments on the statements

- P1, P2, P4: correct as stated. In P1 the averages do not merely fail to tend to 0: along the subsequence they tend weakly to a non-zero multiple of U^{−1}, and they have no limit at all (§3, Remark 1).
- P3: say that the K_ν are integral operators (for example of class 𝔖_2), so that the kernels k_ν are defined; the conclusion also holds for absolutely convergent infinite sums.
- P5: agreed. For P4 cite Kapustin 2005/2010/2013/2015 as above.
- Degenerate cases: if U has pure point spectrum, both sequences of means tend weakly to ΣE({λ})XE({λ}) for every bounded X, so atoms cannot produce a counterexample; if μ is Lebesgue measure, X = P_+ has a rank one commutator and U^nXU^{−n}−U^{−n}XU^n → −Id. So the conjecture is neither
  trivially true nor trivially false: the singular continuous part and rank ≥ 3 are both essential.
- Imported results used in the proofs: only textbook facts (Wiener's theorem on Fourier coefficients of measures, the spectral theorem, the Lebesgue decomposition, weak operator compactness of balls). Bessonov's theorem is used only in remarks.
