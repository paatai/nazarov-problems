Curated by Paata Ivanisvili

# N138: a better rate in the counterexample, exponent ½ (Constructor A, supplement to `constructor_A.md`)

Time: Tuesday 29 December 2026, 17:54 PT.

**Status line: PROVED (complete proof below).** Supplement; the main theorem (C(1) = 0) does not need it. In Theorem 1 of `constructor_A.md` the rate (log log N)^{−1/6} is replaced by (log log N)^{−1/2+ε} for every ε > 0. Not claimed: that ½ is optimal.

## 1. Claim

**Theorem 8.** For every 0 < κ < 1 there is C_κ such that for every N ≥ 20 there are real λ_1 < … < λ_N with λ_{j+1}−λ_j ≥ 1 and a_j ∈ ℂ, not all 0, with
  ∫_{−1/2}^{1/2}|Σ a_je(λ_jt)|dt ≤ C_κ(log log N)^{−(1−κ)/2} Σ_j|a_j|/j.
Consequently c(Δ) ≤ C_κ(log log(1/(Δ−1)))^{−(1−κ)/2} for 1 < Δ ≤ 1.01 in Nazarov's inequality.

## 2. Weights inside a run

Let L ≥ 2, 0 < a ≤ ½, β_l = ∏_{i=1}^l(1−a/i), w_l = β_lβ_{L−1−l} (0 ≤ l ≤ L−1), W(τ) = Σ_{l=0}^{L−1}w_le(lτ). (W is a Gegenbauer polynomial C^{(1−a)}_{L−1}(cos πτ) times e((L−1)τ/2).) Let P = L+1−a, η = a/2, τ_m = (m−η)/P.

**Lemma 1.** (a) 0 < w_l ≤ 1, and w_l ≥ e^{−4a(1+log L)}. (b) For 1 ≤ m ≤ L: |W(τ_m)| ≤ 2+CaL·min(m,L+1−m)^{−3/2}, with an absolute constant C.

*Proof.* (a) −log(1−a/i) ≤ 2a/i for a ≤ ½, so β_l ≥ exp(−2a(1+log L)).
(b) β_l = Γ(l+1−a)/(Γ(1−a)l!) = ∫_0^1u^ldν(u) with the probability measure dν(u) = π^{−1}sin(πa)u^{−a}(1−u)^{a−1}du on [0,1]. For w ∈ ℂ∖[0,1] we have ∫_0^1dν(v)/(w−v) = w^{−1}(1−1/w)^{−(1−a)} (binomial series for |w| > 1, then analytic continuation; principal branch).
Let z = e(τ), 0 < τ < 1. Then
  W(τ) = ∬Σ_l(uz)^lv^{L−1−l}dν(u)dν(v) = ∬((uz)^L−v^L)/(uz−v)dν(u)dν(v) = ∫u^{L−a}[z^{L−1}(u−z̄)^{−(1−a)}+(u−z)^{−(1−a)}]dν(u),
because ∫dν(v)/(uz−v) = (uz)^{−1}(1−1/(uz))^{−(1−a)} = u^{−a}z^{−1}(u−z̄)^{−(1−a)} (note 1−1/(uz) = (u−z̄)/u) and ∫dν(u)/(uz−v) = −v^{−1}(1−z/v)^{−(1−a)} = −v^{−a}(v−z)^{−(1−a)}. Hence with ζ = e((L−1)τ/2)
  W(τ) = 2ζ Re[ζ∫u^{L−a}(u−z̄)^{−(1−a)}dν(u)].
The distance from z̄ to [0,1] is at least sin πτ. So |(u−z̄)^{−(1−a)}−(1−z̄)^{−(1−a)}| ≤ (1−u)(sin πτ)^{−(2−a)}, and ∫u^{L−a}(1−u)dν(u) ≤ a∫_0^1u^{L−1}(1−u)^adu ≤ CaL^{−1−a} (note u^{−2a}u^{L} ≤ u^{L−1}). With I = ∫u^{L−a}dν(u) ∈ (0,1],
  |W(τ)−2ζ Re[ζ(1−z̄)^{−(1−a)}]I| ≤ CaL^{−1−a}(sin πτ)^{−(2−a)}.
Now 1−z̄ = 2 sin(πτ)e^{i(π/2−πτ)}, so ζ(1−z̄)^{−(1−a)} = (2 sin πτ)^{−(1−a)}e^{iϑ} with ϑ = π(L−a)τ−(1−a)π/2. For τ = τ_m: (L−a)τ_m = (P−1)τ_m = m−η−τ_m and ϑ = πm−π/2−πτ_m, |cos ϑ| = sin πτ_m. So the main term is ≤ 2(2 sin πτ_m)^{−(1−a)}sin πτ_m ≤ 2.
Finally sin πτ_m ≥ 2min(τ_m,1−τ_m) ≥ c·min(m,L+1−m)/L, because P(1−τ_m) = L+1−m−η; so the error is ≤ CaL^{1−2a}min(m,L+1−m)^{−(2−a)}. ∎

## 3. One block

Let φ ∈ C_c^∞((0,1)), 0 ≤ φ ≤ 1, φ = 1 on [¼,¾], φ̃(x) = ∫φ(t)e(−xt)dt; so |φ̃(x)| ≤ C_A(1+|x|)^{−A} for all A. Let n ≥ 10 be an integer and
  g(τ) = Σ_{i∈ℤ}Σ_{l=0}^{L−1}φ((iP+l)/(nP))·w_le(iη)·e((iP+l)τ).
The frequencies iP+l lie in (0,nP); they form runs of L consecutive elements with gaps 2−a (Lemma 2(1) of `constructor_A.md`). For fixed l we apply Poisson's summation formula to Σ_iF(iP+l)e(iη) with F(x) = φ(x/(nP))e(xτ), whose transform is ∫F(x)e(−xξ)dx = nPφ̃(nP(ξ−τ)):
  Σ_iF(iP+l)e(iη) = Σ_{m∈ℤ}P^{−1}e(lτ_m)·nPφ̃(nP(τ_m−τ)),  hence  g(τ) = Σ_{m∈ℤ}W(τ_m)·nφ̃(nP(τ_m−τ)).   (1)

**Lemma 2.** On (0,1) we have g = u+v with ∫_0^1|u|² ≤ Cn and ∫_0^1|v| ≤ Ca+C_A(na)^{−A} for every A ≥ 2.

*Proof.* For 1 ≤ m ≤ L write W(τ_m) = W'_m+W''_m, |W'_m| ≤ 2, |W''_m| ≤ CaL min(m,L+1−m)^{−3/2} (Lemma 1). Let u = Σ_{m=1}^LW'_mnφ̃(nP(τ_m−·)). The points nPτ_m = n(m−η) have mutual distances n; so |u| ≤ Cn, and ∫_ℝ|u| ≤ 2L·n‖φ̃‖_1/(nP) ≤ C. So ∫|u|² ≤ Cn.
The terms with W''_m contribute to ∫_ℝ|v| at most Σ_m|W''_m|‖φ̃‖_1/P ≤ Ca. For m ≤ 0 we have |W(τ_m)| ≤ L and −Pτ_m = |m|+η, so ∫_0^1|W(τ_m)nφ̃(nP(τ_m−τ))|dτ ≤ (L/P)∫_{|x|≥n(|m|+η)}|φ̃| ≤ C_A(n(|m|+η))^{−A}. For m ≥ L+1 we have P(τ_m−1) = m−L−1+η, and the same bound holds with m−L−1 in place of |m|.
The sum over these m is ≤ C_A(nη)^{−A}. ∎

## 4. Proof of Theorem 8

Let 10 ≤ k ≤ K, L_k = 2^k, a_k = 1/(2k), n_k = ⌈k(log k)^κ⌉, δ_k = 1/n_k, P_k = L_k+1−a_k; let g_k = u_k+v_k be the function of Section 3. Put R_{10} = 0, R_{k+1} = R_k+n_kP_k+1 and, for signs σ_k, f = Σ_kσ_kδ_ke(R_kτ)g_k(τ). The k-th block of frequencies lies in R_k+(0,n_kP_k); so the set of all frequencies is 1-separated.
*Right-hand side.* The k-th block has at most n_kP_k+1 ≤ 2n_kL_k elements; so all ranks in the k-th block are ≤ Σ_{j≤k}2n_jL_j ≤ 4n_kL_k. As a_k log L_k ≤ ½, Lemma 1(a) gives w_l ≥ e^{−4}, and at least n_kL_k/8 frequencies of the k-th block lie in R_k+[¼n_kP_k,¾n_kP_k]. So Σ|a_λ|/rank(λ) ≥ cΣ_kδ_k = cM with M = Σ_{k=10}^K1/n_k ≥ c(log K)^{1−κ}.
*Left-hand side.* By Lemma 2 with A = ⌈2/κ⌉, n_ka_k ≥ ½(log k)^κ, so ∫_0^1|v_k| ≤ C_κ(1/k+(log k)^{−2}) and Σ_kδ_k∫_0^1|v_k| ≤ C_κ. The mean over all signs of ∫_0^1|Σσ_kδ_ke(R_kτ)u_k|²dτ is Σδ_k²∫_0^1|u_k|² ≤ CΣδ_k²n_k = CM. So for suitable signs ∫_0^1|f| ≤ C_κ+CM^{1/2}.
The quotient is ≤ C_κM^{−1/2} ≤ C_κ(log K)^{−(1−κ)/2}. The number of frequencies is ≤ 4n_KL_K ≤ 2^{3K}, and we conclude as in `constructor_A.md`, §4. For c(Δ) see the proof of Corollary 2(c) there (|f| ≤ Σ|a_λ| ≤ 2^{K+3}). ∎

## 5. Heuristic remark on the exponent ½ [heuristic]

A block k that is "invisible" near the ends of (0,1) down to the distance 1 must have ≥ ck jumps (the potential Σ_i a_i log(1/|x−p_i|) of the jumps has to stay bounded on k dyadic scales); each jump costs one missing frequency, so ∫|g_k|² ≥ ck. With this restriction the best choice of the coefficients δ_k gives
min(Σkδ_k²)^{1/2}/Σδ_k ≈ (Σ_{k≤K}1/k)^{−1/2} = (log log N)^{−1/2}. So we expect that the best constant for N frequencies is (log log N)^{−1/2+o(1)}. No lower bound better than c/log N is proved for general 1-separated sets.
