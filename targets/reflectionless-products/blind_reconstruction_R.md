# Blind reconstruction R (level 1) — reflectionless-products (eighteenth pass)

Curated by Paata Ivanisvili

Level: **1** (statements only). Paper used: `paper/reflectionless-products/main.tex`, version 15.

| Statement | Verdict |
|---|---|
| R1 (closure under vague limits with uniform tails) | **PROVED** |
| R2 (regularly varying growth: single atom, or κ = 1+σ, or κ = 1+β) | **PROVED** |
| R3 (no growth cR^κ ≤ N(R) ≤ CR^κ with β < κ < 1+σ) | **PROVED**, and the optional case **κ = β is PROVED** too |

**Black boxes used (all unmarked in v15, cited by label):**
- The definitions of §`subsec:defs`: k, restricted growth, B_ν, ℓ_ν (whose value does not depend on ψ, as stated in the definition via Lemma `lem:local`), admissible point, field W_ν (`eq:field`), (H1).
- Remark `rem:dilation`: translations and dilations preserve k-reflectionlessness. The statement ℓ_{aν} = a²ℓ_ν for a > 0 is immediate from the definition.
- Theorem `thm:I`(iii): for −1 < γ < β, t_+^γ dt is k-reflectionless iff γ = β/2.
- Theorem `thm:K`: a nonzero k-reflectionless ν on [0,∞) with N(R) = O(R^a), a < β, is a single atom.
- Corollary `cor:H1all` (Corollary 21.7), first sentence: every k-reflectionless measure satisfies (H1).
- Lemma `lem:pointwise`: under (H1), ν-a.e. point is admissible, and ν is k-reflectionless iff W_ν is constant ν-a.e.
- Lemma `lem:kernelG` and Lemma `lem:symbol`(b),(d) of Section `sec:selfsim`, which concern only explicit functions.
- Standard facts: Potter's bounds for regularly varying functions; Stone–Weierstrass; Fourier inversion for L¹ functions.

No result marked † or ‡ is used. Theorem 19.13, Remark 21.9, Section 22 and Proposition G were read but not needed. R1 is used only for R2; the proof of R3 does not use R1.

**Files read:** `targets/ROLES.md`, `targets/reflectionless-products/blind_statements_R.md`, and `paper/reflectionless-products/main.tex`. In `main.tex` I read §1, Lemma `lem:pointwise`, Remark `rem:dilation`, Section `sec:selfsim` (the symbol, the kernel, and the proof of Theorem S), Corollary `cor:H1all`, Section 22, Section 23 and §`subsec:verification` (for the markers). A directory listing of `paper/reflectionless-products/` showed file names only; no audit file was opened. None of the forbidden files (`constructor_R.md`, `code_R/`, `audit_hostile_R.md`, `AUDIT.md`, `NOTE.md`, `STATE.md`) was opened. `code_blind_R/` was created but no code was needed.

Notation: σ = β/2, N(R) = ν([0,R]), and V_β is not used. "Vague" convergence means ∫φ dν_n → ∫φ dν for every φ ∈ C_c(ℝ).

---

## R1. Closure under vague limits — PROVED

**Claim.** Let ν_n be k-reflectionless with ν_n → ν vaguely, and let ε(T) := sup_n ∫_{|t|>T} |t|^{-1-β} dν_n(t) → 0 as T → ∞. Then ν is k-reflectionless.

**Step 0 (local bounds).** For each compact Q, sup_n ν_n(Q) < ∞. To see this, test against χ ∈ C_c with χ ≥ 1_Q. The finitely many n before convergence sets in are each finite on Q.

**Step 1 (ν has restricted growth, with the same tails).** Let T < M and φ ∈ C_c, 0 ≤ φ ≤ 1_{T<|t|<M}. Then ∫ φ|t|^{-1-β} dν = lim_n ∫ φ|t|^{-1-β} dν_n ≤ ε(T). Taking the supremum over such φ (monotone convergence) gives ∫_{|t|>T}|t|^{-1-β} dν ≤ ε(T) < ∞. Since ν is locally finite, it has restricted growth.

**Step 2 (product convergence).** For F ∈ C_c(ℝ²), ∬F dν_n⊗ν_n → ∬F dν⊗ν. Proof: let supp F ⊂ [−M,M]², and let χ ∈ C_c, 0 ≤ χ ≤ 1, with χ = 1 on [−M,M] and supp χ ⊂ Q' = [−M−1,M+1]. By Stone–Weierstrass, for ε > 0 there is P = Σ_i a_i⊗b_i with a_i, b_i ∈ C(Q') and |F − P| < ε on Q'². Then F = (χ⊗χ)F and
|∬F dν_n⊗ν_n − Σ_i ∫χa_i dν_n ∫χb_i dν_n| ≤ ε ν_n(Q')².
The same holds for ν. Each product converges, and ν_n(Q') is bounded by Step 0.

**Step 3 (the identity).** If ν = 0 there is nothing to prove. Otherwise fix g ∈ Lip_c with ∫g dν = 0. Fix h ∈ Lip_c with h ≥ 0 and ∫h dν > 0 (a bump on an interval of positive mass). Then ∫h dν_n → ∫h dν > 0. For large n put c_n = ∫g dν_n / ∫h dν_n, so that c_n → 0, and put g_n = g − c_n h. Then ∫g_n dν_n = 0, so ℓ_{ν_n}(g_n) = 0.

Let S = supp g ∪ supp h ⊂ [−A, A]. Fix η > 0 and ψ ∈ Lip_c with 0 ≤ ψ ≤ 1, ψ = 1 on {dist(·,S) < 2η} and supp ψ ⊂ [−M,M]. Fix T ≥ max(2A, M) + 1 and χ_T ∈ C_c with 0 ≤ χ_T ≤ 1, χ_T = 1 on [−T,T] and supp χ_T ⊂ [−2T,2T]. For f ∈ {g, h} and every measure λ ∈ {ν_n, ν}:

ℓ-formula pieces: B_λ(f,ψ) = ∬ F_f dλ⊗λ, where F_f(t,τ) = k(t−τ)H_{f,ψ}(t,τ);
near part: ∬ Φ_f dλ⊗λ, where Φ_f(t,τ) = χ_T(t)(1−ψ(t))k(t−τ)f(τ);
far part: ∫(1−χ_T(t)) k(fλ)(t) dλ(t), for which ψ(t) = 0 because |t| ≥ T > M.

- F_f is continuous with compact support. Off the diagonal k is continuous. Near the diagonal |F_f| ≤ C|t−τ|^{1−β}, because H_{f,ψ} is Lipschitz and vanishes on the diagonal, and F_f = 0 on the diagonal since k(0) = 0. The support lies in supp ψ × supp ψ.
- Φ_f is continuous with compact support. If f(τ) ≠ 0 and |t−τ| < 2η, then ψ(t) = 1. So Φ_f ≡ 0 on {|t−τ| < 2η}, and off the diagonal k is continuous. The support lies in [−2T,2T] × S.
- Far part bound. For |t| ≥ T ≥ 2A and λ-mean-zero f̃ ∈ {g_n (with λ = ν_n), g (with λ = ν)}, we have k(f̃λ)(t) = ∫[k(t−τ) − k(t)] f̃(τ) dλ(τ). Since |τ| ≤ A ≤ |t|/2, the mean value theorem gives |k(t−τ) − k(t)| ≤ β2^{1+β}A|t|^{-1-β}. Hence |k(f̃λ)(t)| ≤ C_0|t|^{-1-β}, where C_0 = β2^{1+β}A·sup_n(‖g‖_∞ + |c_n|‖h‖_∞)·sup_n λ([−A,A]) < ∞. So the far part is bounded by C_0 ε(T − 1), uniformly in n, and also for ν (Step 1).

By linearity in f, for each n,
0 = ℓ_{ν_n}(g_n) = [∬(F_g + Φ_g) dν_n⊗ν_n] − c_n[∬(F_h + Φ_h) dν_n⊗ν_n] + far_n,
with |far_n| ≤ C_0 ε(T−1). The first bracket converges to ∬(F_g + Φ_g) dν⊗ν by Step 2. The second bracket is bounded by Step 2, and c_n → 0. Also ℓ_ν(g) = ∬(F_g + Φ_g) dν⊗ν + far(ν), with |far(ν)| ≤ C_0 ε(T−1). The same ψ is allowed because ψ = 1 near supp g, and all integrals converge absolutely because ν has restricted growth.

Hence |ℓ_ν(g)| ≤ 2C_0 ε(T−1) for every large T, so ℓ_ν(g) = 0. Together with Step 1, ν is k-reflectionless. ∎

---

## R2. Regularly varying growth — PROVED

Let ν be k-reflectionless with supp ν ⊂ [0,∞), and let N be regularly varying at ∞ with index κ. In particular N > 0 eventually, so ν ≠ 0, and κ ≥ 0 because N is nondecreasing.

**(a) κ ≤ 1+β.** Suppose κ > 1+β. Then N(2x)/N(x) → 2^κ > 1, and Potter's bound gives N(x) ≥ x^{κ−δ} for large x, with κ − δ > 1+β. So
∫_{(x,2x]}(1+t)^{-1-β} dν ≥ (1+2x)^{-1-β}(N(2x) − N(x)) ≳ x^{κ−δ−1−β} → ∞,
which contradicts restricted growth.

**(b) κ = 0.** N is slowly varying, so N(R) = O(R^a) for every a > 0. Theorem `thm:K` with a < β gives that ν is a single atom.

**(c) 0 < κ < 1+β (blow-down).** For R > 0 let ν_R(A) = ν(RA)/N(R), i.e. ν_R = N(R)^{-1}(D_{1/R})_#ν. By Remark `rem:dilation` and positive homogeneity, ν_R is k-reflectionless, and it is supported in [0,∞).

- *Vague convergence.* ν_R([0,x]) = N(Rx)/N(R) → x^κ for each x > 0, and the values are locally bounded. Since x_+^κ is continuous, ν_R → μ := κ t_+^{κ−1} dt vaguely as R → ∞ (Helly–Bray). In particular ν_R({0}) ≤ ν_R([0,ε]) → ε^κ.
- *Uniform tails.* By Tonelli,
∫_{(x,∞)} s^{-1-β} dν(s) = (1+β)∫_x^∞ u^{-2-β} ν((x,u]) du ≤ (1+β)∫_x^∞ u^{-2-β}N(u) du.
Hence, substituting u = Rv,
∫_{t>T} t^{-1-β} dν_R(t) = (R^{1+β}/N(R)) ∫_{(RT,∞)} s^{-1-β} dν(s) ≤ (1+β)∫_T^∞ v^{-2-β} N(Rv)/N(R) dv.
Take δ = (1+β−κ)/2. Potter's bound gives N(Rv)/N(R) ≤ 2v^{κ+δ} for R ≥ X_δ and v ≥ 1. So for R ≥ X_δ and T ≥ 1 the tail is at most 2(1+β)T^{κ+δ−1−β}/(1+β−κ−δ), which tends to 0 as T → ∞ uniformly in R.
- *Conclusion.* By R1, applied along any sequence R_n ≥ X_δ with R_n → ∞, μ = κ ν_{κ−1} is k-reflectionless, and so is ν_{κ−1} = t_+^{κ−1} dt. Since −1 < κ−1 < β, Theorem `thm:I`(iii) gives κ − 1 = β/2, i.e. κ = 1+σ.

So κ ∈ {0, 1+σ, 1+β}, and κ = 0 forces a single atom. This proves R2. In particular, if κ < 1+σ, then ν is a single atom. (For 0 < κ < 1+β with κ ≠ 1+σ, no such ν exists.) ∎

---

## R3. No intermediate power growth — PROVED (including κ = β)

**Claim.** Let β ≤ κ < 1+σ. No k-reflectionless ν with supp ν ⊂ [0,∞) satisfies cR^κ ≤ N(R) ≤ CR^κ for all R ≥ R_0.

Suppose such a ν exists.

**Step 0 (normalization).** The translate ν(· − 1) is k-reflectionless (Remark `rem:dilation`), is supported in [1,∞), and satisfies the same two-sided bounds with other constants, since N(R−1) ≍ R^κ. So assume supp ν ⊂ [1,∞). Then ν ≠ 0, ν satisfies (H1) by Corollary `cor:H1all`, and by Lemma `lem:pointwise` there are c ∈ ℝ and a ν-null set N_0 such that every t ∉ N_0 is admissible with W_ν(t) = c.

**Step 1 (the renormalized field).** For admissible t ≥ 1 put V(t) = ∫[k(t−τ) + τ^{-β}] dν(τ). This converges absolutely:
- for τ ≤ 2t, τ^{-β} ≤ 1, ν([1,2t]) < ∞, and k(t−·) is integrable at admissible t;
- for τ > 2t, |k(t−τ) + τ^{-β}| = (τ−t)^{-β} − τ^{-β} ≤ β2^{1+β} t τ^{-1-β}, which is integrable by restricted growth.

Compare with `eq:field`. For τ > 1 the integrands of V and W_ν coincide, because −k(−τ) = τ^{-β}. At τ = 1 they differ by 1. Hence V = W_ν + ν({1}), and V(t) = c' := c + ν({1}) for every t ∉ N_0.

**Step 2 (logarithmic coordinates).** Put α = κ − β ∈ [0, 1−σ), so in particular 0 ≤ α < 1. Let ρ be the image of τ^{-κ}dν(τ) under τ ↦ log τ, a locally finite measure on [0,∞). Let G(u) = e^{−αu}[1 + k(e^u − 1)]. With t = e^x and τ = e^y, k(t−τ) + τ^{-β} = e^{−βy}[1 + k(e^{x−y} − 1)] and dν = e^{κy} dρ(y), so

V(e^x) = e^{αx} ∫ G(x−y) dρ(y)  and  ∫ |k(t−τ) + τ^{-β}| dν(τ) = e^{αx} ∫ |G(x−y)| dρ(y).

This is the computation in the proof of Theorem S; it uses only these two identities. By Step 1,

(★) ∫ G(x−y) dρ(y) = c' e^{−αx} for ρ-a.e. x ≥ 0.

*Bounds on ρ.* For x ≥ 0, ρ([x,x+1]) ≤ e^{−κx}N(e^{x+1}), so B := sup_{x≥0} ρ([x,x+1]) < ∞ by the upper bound and local finiteness. Choose ℓ with Ce^{−κℓ} ≤ c/2. Then for x ≥ log R_0,
ρ((x,x+ℓ]) ≥ e^{−κ(x+ℓ)}(N(e^{x+ℓ}) − N(e^x)) ≥ c − Ce^{−κℓ} ≥ c/2.
Hence ρ([0,L]) ≥ c_1L for all L ≥ L_1, for some c_1 > 0.

*Absolute convergence for fixed L.* We have
∫_{[0,L]}∫|G(x−y)| dρ(y) dρ(x) = ∫_{[1,e^L]} t^{−α−κ}∫|k(t−τ) + τ^{-β}| dν(τ) dν(t) < ∞.
For τ ≤ 2e^L this follows from (H1) on [0, 2e^L + 1] and from τ^{-β} ≤ 1. For τ > 2e^L the integrand is at most β2^{1+β}e^L τ^{-1-β}. So Fubini's theorem applies below.

**Step 3 (the window identity on the log scale).** Fix L and let ρ_L = ρ|_{[0,L]}. Integrating (★) over [0,L] gives

I_L := c'∫_{[0,L]} e^{−αx} dρ(x) = Main_L + E_L, where
Main_L = ∬ G(x−y) dρ_L(x) dρ_L(y) and E_L = ∫_{[0,L]}∫_{(L,∞)} G(x−y) dρ(y) dρ(x).

Here |I_L| ≤ |c'|B/(1 − e^{−α}) if α > 0, and |I_L| ≤ |c'|B(L+1) if α = 0. Exchanging x and y, Main_L = ∬ G_e(x−y) dρ_L dρ_L, where G_e(u) = ½(G(u) + G(−u)).

**Step 4 (the boundary term is O(1) for good L).** For x ≤ L < y write u = x − y < 0. Then G(u) = e^{−αu}[1 − (1−e^u)^{-β}].
- For u ≤ −1: |1 − (1−v)^{-β}| ≤ βv(1−e^{-1})^{-1-β} for v = e^u ≤ e^{-1}, so |G(u)| ≤ C_1e^{(1−α)u}.
- For −1 ≤ u < 0: 1 − e^u ≥ |u|e^{-1}, so |G(u)| ≤ e^α(1 + e^β)|u|^{-β}.

The part of E_L with y − x ≥ 1 is at most C_1B² Σ_{i,j≥0} e^{−(1−α)max(i+j,1)} =: C_2. This sum is finite because α < 1, and it does not depend on L.

The part with y − x < 1 is N_L ≤ C_3 ∬_{x≤L<y<x+1} |y−x|^{-β} dρ dρ. By Tonelli, using that |{L : x ≤ L < y}| ≤ y − x and |y−x|^{1−β} ≤ 1,
∫_M^{2M} N_L dL ≤ C_3 ∬_{x∈[M−1,2M], x<y<x+1} dρ dρ ≤ 2C_3B²(M+2).
So for every M ≥ 1 there is L ∈ [M,2M] with N_L ≤ 6C_3B², and hence |E_L| ≤ C_2 + 6C_3B² =: C_4.

**Step 5a (β < κ < 1+σ, so 0 < α < 1−σ).** By Lemma `lem:kernelG`, G ∈ L¹, Ĝ(ξ) = 𝔅(κ+iξ), and G_e is continuous with |G_e(u)| ≤ Ce^{−c|u|}. Since G is real, Ĝ_e(ξ) = Re Ĝ(ξ) = Re 𝔅(κ+iξ), which is > 0 for every real ξ by Lemma `lem:symbol`(b),(d), because β < κ < 1+β/2. Continuity gives m_0 := min_{[−1,1]} Ĝ_e > 0.

Ĝ_e is integrable. Indeed, ∫Ĝ_e(ξ)e^{−εξ²} dξ = 2π∫G_e γ_ε → 2πG_e(0) = 2π, where γ_ε is the Gaussian density of variance 2ε; monotone convergence then gives ∫Ĝ_e = 2π. So by Fourier inversion G_e(u) = (2π)^{-1}∫Ĝ_e(ξ)e^{iuξ} dξ for every u. By Fubini, for the finite measure ρ_L,

Main_L = (2π)^{-1}∫Ĝ_e(ξ)|ρ̂_L(ξ)|² dξ ≥ (m_0/2π)∫_{−1}^{1}|ρ̂_L|² dξ.

Let φ(u) = (2π)^{-1}∫(1−|ξ|)_+ e^{iuξ} dξ = (2π)^{-1}(sin(u/2)/(u/2))². Then φ ≥ 0, and φ ≥ 0.146 on [−1,1]. So
(2π)^{-1}∫_{−1}^{1}|ρ̂_L|² ≥ ∬φ(x−y) dρ_L dρ_L ≥ 0.146 Σ_{j<L} ρ([j,j+1)∩[0,L])² ≥ 0.146 ρ([0,L])²/(L+1) ≥ 0.07c_1²L.
Hence Main_L ≥ 0.07m_0c_1²L for L ≥ L_1.

For the good L ∈ [M,2M] of Step 4,
0.07m_0c_1²M ≤ Main_L = I_L − E_L ≤ |c'|B/(1−e^{−α}) + C_4,
which is false for large M. Contradiction.

**Step 5b (κ = β, so α = 0; the optional case).** Here G(u) = 1 + k(e^u − 1). For u > 0, (e^u−1)^{-β} = e^{−σu}(2sinh(u/2))^{-β} and (1−e^{−u})^{-β} = e^{σu}(2sinh(u/2))^{-β}, so
G_e(u) = 1 − sinh(σ|u|)(2sinh(|u|/2))^{-β} for u ≠ 0, and G_e(0) = 1.
This function is continuous: the second term is O(|u|^{1−β}) at 0. Also sinh(σu)(2sinh(u/2))^{-β} = ½(1 − e^{−βu})(1 − e^{−u})^{-β} = ½ + O(e^{−βu}), so |G_e(u) − ½| ≤ C_5e^{−β|u|}.

Therefore
Main_L ≥ ½ρ([0,L])² − C_5 Σ_{i,j} ρ_iρ_j e^{−β max(|i−j|−1,0)} ≥ ½c_1²L² − C_6B²(L+1).
For the good L ∈ [M,2M] of Step 4,
½c_1²L² − C_6B²(L+1) ≤ |I_L| + |E_L| ≤ |c'|B(L+1) + C_4,
which is false for large M. Contradiction.

So no such ν exists for β ≤ κ < 1+σ. ∎

**Remarks.**
1. The argument is Theorem S's Fourier proof with the period replaced by windows [0,L]. The ingredients are the strict positivity of Re 𝔅 on the whole line Re z = κ, the averaging over the cut point L (which handles the near-diagonal interaction across L uniformly), and the translation-boundedness of ρ (from the upper bound). The lower bound N(R) ≥ cR^κ is used only to get ρ([0,L]) ≳ L. Neither R1 nor any blow-down is needed for R3.
2. At κ = 1+σ, Re 𝔅(1+σ) = 0, so Step 5a gives nothing, consistent with t_+^σ dt. For κ > 1+σ, 𝔅(κ) < 0, consistent with Theorems L/Q.
3. The upper bound N(R) ≤ CR^κ is used essentially, through the translation-boundedness B < ∞ of ρ, in Steps 4 and 5. Growth such as R^κ log R is not covered by this proof.
