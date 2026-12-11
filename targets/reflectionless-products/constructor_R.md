# Constructor R (eighteenth pass): growth of half-line k-reflectionless measures (conj:growth)

Target: N060, Conjecture `conj:growth` of `paper/reflectionless-products/main.tex` (v15). Tags: **[proved]**,
**[conditional on X]**, **[failed]**, **[open]**. Labels are v15 labels. Notation: σ = β/2, N(R) = ν([0,R]),
ν ≠ 0 k-reflectionless with supp ν ⊂ [0,∞). Scratch dir `code_R/` (empty: no numerics were needed).

## 0. Summary

* **Lemma R.0 (vague limits)** [proved]. If ν_n are k-reflectionless, ν_n → ν vaguely and
  lim_{A→∞} sup_n ∫_{|t|>A} |t|^{-1-β} dν_n = 0, then ν is k-reflectionless. (Not in v15: rem:periodiclimits
  explicitly does not claim it.)
* **Theorem R.1 (regular variation at ∞)** [proved]. If N is regularly varying at ∞ with index κ and ν is not a
  single atom, then κ = 1+σ or κ = 1+β. Hence conj:growth holds whenever N is regularly varying with index < 1+σ
  (e.g. N(R) ~ C R^κ (log R)^m, κ < 1+σ). Left open: index exactly 1+σ with a slowly varying factor → 0.
* **Theorem R.2 (regular variation at the left end)** [proved]. If N(r) is regularly varying as r ↓ 0 with index
  κ ∈ (0,1+β), then κ = 1+σ (and 0 is not an atom).
* **Theorem R.3 (log-scale energy bound; self-improvement of growth)** [proved]. If β < κ < 1+σ and
  N(R) ≤ C R^κ for R ≥ 1, then ∫_1^∞ (N(R)/R^κ)^2 dR/R < ∞; in particular N(R) = o(R^κ).
* **Corollary R.4 (two-sided power growth)** [proved for β<κ<1+σ; κ = β: proved, with the uniformity of constants
  in κ ↓ β checked once only, §4(b)]. No k-reflectionless half-line measure satisfies c R^κ ≤ N(R) ≤ C R^κ for all large R with
  κ ∈ [β, 1+σ). With thm:K (κ < β), conj:growth holds for every ν with N(R) ≍ R^κ, κ < 1+σ, without
  self-similarity. This contains the case β ≤ κ < 1+σ of thm:S.
* **Not proved** [open]: the full conjecture. Remaining cases: (i) the critical index (N = R^{1+σ}ℓ(R), ℓ → 0),
  where the symbol vanishes at zero frequency; (ii) irregular growth with ∫_1^∞ (N/R^κ)^2 dR/R < ∞ at the sharp
  exponent κ. Smallest missing lemma: §5.

Cited v15 results, all stated as proved in v15 (verification status as recorded in v15 §subsec:verification and
AUDIT.md; not re-checked here): thm:I(iii); thm:K; lem:local; lem:pointwise; cor:H1all ((H1) for every
k-reflectionless measure, Section 21); lem:symbol(a),(b),(d) and lem:kernelG (Section 10, used in thm:S).
Everything below that depends on (H1) depends on cor:H1all.

## 1. Lemma R.0 (vague limits of k-reflectionless measures) [proved]

**Statement.** Let ν_n (n ≥ 1) be k-reflectionless, ν_n → ν vaguely on ℝ, and
τ(A) := sup_n ∫_{|t|>A} |t|^{-1-β} dν_n(t) → 0 as A → ∞. Then ν is k-reflectionless.

*Proof.* Restricted growth of ν: for A < B, ∫_{A<|t|<B}|t|^{-1-β}dν ≤ liminf_n ∫_{A<|t|<B}|t|^{-1-β}dν_n ≤ τ(A)
(lower semicontinuity on open sets for a nonnegative continuous weight); let B → ∞. If ν = 0 there is nothing to
prove (ℓ_0 ≡ 0). Let ν ≠ 0, g ∈ Lip_0(ℝ), ∫g dν = 0. Fix e ∈ Lip_0 with ∫e dν = 1; then ∫e dν_n → 1, and for large n
g_n := g − a_n e, a_n := ∫g dν_n / ∫e dν_n → 0, satisfies ∫g_n dν_n = 0, so ℓ_{ν_n}(g_n) = 0. Let S_0 = supp g ∪ supp e
⊂ [−A_1, A_1], δ > 0, and ψ ∈ Lip_0 with ψ = 1 on the 2δ-neighbourhood of S_0. By lem:local the same ψ may be used
for every ν_n and for ν.

(a) Local term. F(t,τ) = k(t−τ)H_{g,ψ}(t,τ) satisfies |F| ≤ C|t−τ|^{1−β} (since |H| ≤ C|t−τ|), so F is continuous on
ℝ² (F = 0 on the diagonal, consistent with k(0) = 0) with compact support. ν_n ⊗ ν_n → ν ⊗ ν vaguely on ℝ² (masses of
compacts are bounded; sums of products are dense in C_c by Stone–Weierstrass). Hence B_{ν_n}(g,ψ) → B_ν(g,ψ), and
B_{ν_n}(g_n,ψ) = B_{ν_n}(g,ψ) − a_n B_{ν_n}(e,ψ) → B_ν(g,ψ).

(b) Far term. Φ_n(t) = k(g_nν_n)(t)(1−ψ(t)), Φ(t) = k(gν)(t)(1−ψ(t)) (both 0 where ψ = 1). On K = {dist(t,S_0) ≥ 2δ}
the functions τ ↦ k(t−τ)g(τ), t ∈ K ∩ [−B,B], are equicontinuous, supported in supp g and uniformly bounded, so
k(gν_n) → k(gν) uniformly on K ∩ [−B,B]; the a_n e part tends to 0 uniformly. So Φ_n → Φ uniformly on compacts, and
Φ is continuous. For |t| ≥ 2A_1+1, using ∫g_n dν_n = 0, |k(g_nν_n)(t)| = |∫[k(t−τ)−k(t)]g_n dν_n| ≤
β A_1 (|t|/2)^{-1-β} ‖g_n‖_∞ ν_n([−A_1,A_1]) ≤ C|t|^{-1-β}, uniformly in n (same for Φ). With χ_A ∈ C_c, 0 ≤ χ_A ≤ 1,
χ_A = 1 on [−A,A]: ∫Φ_nχ_A dν_n → ∫Φχ_A dν, and |∫Φ_n(1−χ_A)dν_n| ≤ Cτ(A), |∫Φ(1−χ_A)dν| ≤ Cτ(A).
Hence 0 = ℓ_{ν_n}(g_n) → ℓ_ν(g). ∎

**Scaling** (rem:dilation / rem:J). For R, m > 0, ν^{R,m}(A) := ν(RA)/m is k-reflectionless: ℓ_{(D)_#ν}(g) =
R^β ℓ_ν(g∘D) for D(t) = t/R, ∫g d(D_#ν) = ∫ g∘D dν, and ℓ is homogeneous of degree 2 in ν.

## 2. Theorems R.1 and R.2 (blow-down and blow-up of regularly varying measures) [proved]

**Theorem R.1.** Let ν ≠ 0 be k-reflectionless, supp ν ⊂ [0,∞), and let N be regularly varying at ∞ with index κ
(N(tR)/N(R) → t^κ for every t > 0). Then: κ = 0 ⇒ ν is a single atom; κ ∈ (0,1+β) ⇒ κ = 1+σ; κ > 1+β is impossible.
In particular conj:growth holds for regularly varying N whose index is not 1+σ.

*Proof.* κ ≥ 0 since N is nondecreasing. Restricted growth gives N(R)R^{-1-β} → 0 (N(R)R^{-1-β} ≤ R^{-1-β}N(a) +
∫_{(a,∞)} t^{-1-β}dν), so κ ≤ 1+β. κ = 0: by Potter's bound N(R) ≤ C R^{β/2} (R ≥ 1), so by the formula at the end of
the proof of thm:K, ∫_{[1,∞)}τ^{-β}dν < ∞, and thm:K gives a single atom. Let 0 < κ < 1+β and ν_R := ν^{R,N(R)}.
Then ν_R([0,t]) = N(tR)/N(R) → t^κ for every t > 0, and ν_R({0}) = ν({0})/N(R) → 0 (N(R) → ∞ as κ > 0); the limit
distribution function is continuous, so ν_R → ν_∞ := κ t_+^{κ−1}dt vaguely. Tails: integrating by parts,
∫_{(x,∞)}τ^{-1-β}dN ≤ (1+β)∫_x^∞ τ^{-2-β}N(τ)dτ. Fix ε > 0 with κ+ε < 1+β; Potter: N(y)/N(x) ≤ 2(y/x)^{κ+ε} for
y ≥ x ≥ R_0. For R ≥ R_0, A ≥ 1:
∫_{t>A}t^{-1-β}dν_R = (R^{1+β}/N(R))∫_{(AR,∞)}τ^{-1-β}dN ≤ (1+β)(R^{1+β}/N(R))·2N(R)R^{-κ-ε}(AR)^{κ+ε-1-β}/(1+β−κ−ε)
= C A^{κ+ε−1−β} → 0 uniformly in R. By Lemma R.0 and scaling, ν_∞ = κ t_+^{κ−1}dt is k-reflectionless; it is
ν_γ with γ = κ−1 ∈ (−1,β). By thm:I(iii), γ = β/2, i.e. κ = 1+σ. ∎

*Remark.* κ = 1+β is not excluded (blow-down limit fails restricted growth; tails not uniform). Theorem L's
measures ν_{λ,κ} are not regularly varying (log-periodic), consistent with κ ∈ (1+σ,1+β).

**Theorem R.2.** Let ν be k-reflectionless, supp ν ⊂ [0,∞), and let N(r) = ν([0,r]) be regularly varying as r ↓ 0
with index κ ∈ (0,1+β). Then κ = 1+σ.

*Proof.* N(r) → 0, so ν({0}) = 0. ν_r := ν^{r,N(r)} → κ t_+^{κ−1}dt vaguely as r ↓ 0, as above. Tails: for A ≥ 1,
∫_{t>A}t^{-1-β}dν_r = (r^{1+β}/N(r))[∫_{(Ar,r_0]}+∫_{(r_0,∞)}]τ^{-1-β}dν. The second part is a constant times
r^{1+β}/N(r) → 0 (Potter at 0: N(r) ≥ c r^{κ+ε} with κ+ε < 1+β). The first is ≤ (r^{1+β}/N(r))[N(r_0)r_0^{-1-β} +
(1+β)∫_{Ar}^{r_0}τ^{-2-β}N(τ)dτ], and Potter (N(y)/N(x) ≤ 2(y/x)^{κ+ε}, 0 < x ≤ y ≤ r_0) bounds it by
o(1) + C A^{κ+ε−1−β}. Lemma R.0 and thm:I(iii) conclude. ∎

## 3. Theorem R.3 (log-scale energy bound) [proved]

**Theorem R.3.** Let ν ≠ 0 be k-reflectionless, supp ν ⊂ [0,∞), β < κ < 1+σ, and N(R) ≤ C R^κ for R ≥ 1. Then for
every λ > 1, Σ_{j≥0} (λ^{-jκ} ν([λ^j, λ^{j+1})))^2 < ∞. Equivalently ∫_1^∞ (N(R)/R^κ)^2 dR/R < ∞; in particular
N(R) = o(R^κ).

*Setup (log coordinates; as in the proof of thm:S, without self-similarity).* α = κ−β ∈ (0,1−σ). Let ϱ be the image
of τ^{-κ}dν(τ)|_{(1,∞)} under τ ↦ log τ; ϱ lives on [0,∞), and M := sup_{n≥0} ϱ([n,n+1]) ≤ C e^κ by the growth
bound. 𝒢(u) = e^{-αu}[1+k(e^u−1)] (lem:kernelG): 𝒢 ∈ L¹, 𝒢^(ξ) = 𝓑(κ+iξ), 𝒢_e = even part continuous, and
𝒢_e^(ξ) = Re 𝓑(κ+iξ) (𝒢 real). By lem:symbol(b),(d): Re𝓑(κ+iξ) > 0 for all ξ and 𝓑(κ) > 0. Elementary bounds:
|𝒢(u)| ≤ 2e^{-αu} (u ≥ 1); |𝒢(u)| ≤ C e^{(1−α)u} (u ≤ −1, since |1−(1−e^u)^{-β}| ≤ Ce^u); |𝒢(u)| ≤ e^α(1+e^β|u|^{-β})
(|u| ≤ 1, since |e^u−1| ≥ |u|/e there).

*Step 1 (pointwise equation).* By cor:H1all and lem:pointwise there is c with W_ν = c ν-a.e. (every such point
admissible). For t = e^x > 1, W_ν(t) = Φ_0(t) + ∫_{(1,∞)}[k(t−τ)+τ^{-β}]dν(τ), Φ_0(t) := ∫_{[0,1]}(t−τ)^{-β}dν ∈
[0, N(1)(t−1)^{-β}]. The identity τ^κ[k(t−τ)+τ^{-β}] = e^{αx}𝒢(x−y) (t = e^x, τ = e^y; proof of thm:S) gives
(𝒢*ϱ)(x) = r(x) := e^{-αx}(c − Φ_0(e^x)) for ϱ-a.e. x ≥ 1, with |r(x)| ≤ C_1 e^{-αx}, C_1 = |c| + N(1)(e−1)^{-β}.

*Step 2 (absolute convergence).* For T > 1, ∫_{[1,T]}∫|𝒢(x−y)|dϱ(y)dϱ(x) = ∫_{[e,e^T]}t^{-α-κ}∫_{(1,∞)}
|k(t−τ)+τ^{-β}|dν(τ)dν(t) < ∞: for τ ≤ 2e^T use (H1) (cor:H1all) and τ^{-β} ≤ 1; for τ > 2e^T,
|k(t−τ)+τ^{-β}| ≤ βt(τ−t)^{-1-β} ≤ C_T τ^{-1-β}, integrable by restricted growth (as in eq:Eabs).

*Step 3 (the identity).* Let ϱ_T = ϱ|_{[1,T]}. By Steps 1–2 and Fubini (swap x,y and average),
Q_T := ∫∫𝒢_e(x−y)dϱ_T dϱ_T = ∫∫_{[1,T]^2}𝒢(x−y)dϱdϱ = ∫_{[1,T]} r dϱ − X_L(T) − X_R(T),
X_L(T) = ∫_{x∈[1,T]}∫_{y∈[0,1)}𝒢(x−y)dϱdϱ, X_R(T) = ∫_{x∈[1,T]}∫_{y>T}𝒢(x−y)dϱdϱ.
Bounds: |∫_{[1,T]} r dϱ| ≤ C_1 M Σ_n e^{-αn}. |X_L(T)| ≤ ∫_{x∈[1,2]}∫_{y∈[0,1)}|𝒢| (finite by Step 2) +
2e^{α}ϱ([0,1))∫_{x≥2}e^{-αx}dϱ ≤ C. For X_R: pairs with y−x ≥ 1 give ≤ C Σ_{i,j≥0}e^{-(1−α)(i+j)}M^2 ≤ CM^2; pairs
with 0 < y−x < 1 give ≤ C M^2 + C E_s(T), E_s(T) := ∫∫_{T−1<x≤T<y<x+1}|x−y|^{-β}dϱdϱ. Averaging,
∫_{T_0}^{T_0+1}E_s(T)dT ≤ ∫∫_{x,y∈[T_0−1,T_0+2],0<y−x<1}|x−y|^{1−β}dϱdϱ ≤ 9M^2, so every [T_0,T_0+1] contains a
"good" T with E_s(T) ≤ 9M^2. Hence Q_T ≤ C_2 for all good T, with C_2 independent of T.

*Step 4 (coercivity).* 𝒢_e^ is continuous; pick δ > 0 with 𝒢_e^ ≥ 𝓑(κ)/2 on [−δ,δ]. Fejér kernel
F_δ(u) = (δ/2π)(sin(δu/2)/(δu/2))^2 ≥ 0, F_δ^ = (1−|ξ|/δ)_+. H := 𝒢_e − (𝓑(κ)/2)F_δ is continuous, integrable, with
H^ ≥ 0; then H^ ∈ L¹ (∫H^(ξ)e^{-εξ²}dξ → 2πH(0), monotone convergence) and ∫∫H dμdμ = (2π)^{-1}∫H^|μ^|² ≥ 0 for
finite μ ≥ 0. Partition [1,∞) into blocks B_j of length L = π/δ; F_δ(u) ≥ 2δ/π³ for |u| ≤ L. So for good T,
C_2 ≥ Q_T ≥ (𝓑(κ)/2)∫∫F_δ dϱ_Tdϱ_T ≥ (𝓑(κ)δ/π³) Σ_{B_j⊂[1,T]} ϱ(B_j)^2.
Letting T → ∞ along good T: Σ_j ϱ(B_j)^2 < ∞. Any other block length is handled by splitting into ≤ m sub-blocks
((Σ sub)^2 ≤ m Σ sub^2). Since ϱ([a,b]) ≥ e^{-κb}ν([e^a,e^b]), this gives Σ_j(λ^{-jκ}ν([λ^j,λ^{j+1})))^2 < ∞ for
every λ > 1. Finally, with m_j := λ^{-jκ}ν([λ^j,λ^{j+1})) ≤ λ^κ ϱ([j log λ,(j+1)log λ)) ∈ ℓ²,
N(λ^J)λ^{-Jκ} ≤ N(1)λ^{-Jκ} + Σ_{0≤j≤J} m_j λ^{-(J−j)κ}, a convolution of ℓ² with ℓ¹, so Σ_J(N(λ^J)λ^{-Jκ})² < ∞, i.e. ∫_1^∞(N/R^κ)^2dR/R < ∞ (N monotone), and m_j → 0 gives N(R) = o(R^κ). ∎

*Sanity checks.* (i) t_+^σdt (κ = 1+σ) and ν_{λ,κ} (κ ∈ (1+σ,1+β), thm:L, thm:Q) lie outside the range β<κ<1+σ,
consistent with R.3. (ii) For self-similar ν, ϱ is periodic and Σ_jϱ(B_j)² = ∞, so R.3 reproves the case
β < κ < 1+σ of thm:S. (iii) (H1) (cor:H1all) is used only on bounded windows (Steps 2–3), never uniformly in T;
the uniformity comes from the straddle averaging of Step 3.

## 4. Corollary R.4 (two-sided growth)

**(a) β < κ < 1+σ** [proved]. If cR^κ ≤ N(R) ≤ CR^κ for R ≥ R_0, then ∫_1^∞(N/R^κ)^2dR/R = ∞, contradicting R.3.

**(b) κ = β** [proved; κ-uniformity of constants checked once, flag for the audit]. Suppose cR^β ≤ N(R) ≤ CR^β (R ≥ R_0). Apply Steps 1–4 with
κ ∈ (β, β+ε_0] and track constants. By lem:symbol(a), 𝓑(z) = 1/(z−β) + H_0(z), H_0 holomorphic near β, so for
δ = κ−β and |ξ| ≤ δ: Re𝓑(κ+iξ) ≥ 1/(2δ) − C_H ≥ 1/(4δ). Then Q_T ≥ (1/2π³)Σ_jϱ_κ(B_j)², blocks of length π/(κ−β).
Lower bound: by parts, ϱ_κ([a,a+L]) ≥ −Ce^{-(κ−β)a} + (κc/(κ−β))e^{-(κ−β)a}(1−e^{-π}) ≥ (c'/(κ−β))e^{-(κ−β)a},
so Σ_jϱ_κ(B_j)² ≥ c''/(κ−β)². Upper bound: |r| ≤ C_1e^{-αx} with C_1 independent of κ; ∫_{x≥1}e^{-αx}dϱ_κ =
∫_{τ>e}τ^{β−2κ}dν ≤ C/(κ−β); X_L ≤ C/(κ−β) (the part x ∈ [1,2] is bounded by an (H1) quantity independent of κ,
since τ^{-κ} ≤ τ^{-β} for τ ≥ 1); M_κ ≤ Ce^{κ} uniformly; for fixed κ > β the blocks of ϱ_κ decay, so X_R(T) → 0
along good T. Hence c''/(κ−β)² ≤ 2π³C/(κ−β) for all small κ−β: contradiction. The item to audit: that C_H, C and the
(H1) bound are uniform for κ ∈ (β,β+ε_0] (they are, by the explicit formulas above, but this was not checked twice).

**Consequence.** With thm:K (N = O(R^a), a < β): conj:growth holds for every ν with N(R) ≍ R^κ for some κ < 1+σ
[proved for κ ≠ β; κ = β as in (b)]. Theorem S (β ≤ κ < 1+σ part) is the special case of self-similar ν.

## 4'. Lemma R.5 (window inequality without a growth bound) [proved, same proof as Steps 1–4]

Let β < κ < 1+σ, α = κ−β, ϱ as in §3, a_n := ϱ([n,n+1)), and assume ∫_{τ>1}τ^{β−2κ}dν < ∞ (true if
N(R) = O(R^{p}) with p < 2κ−β). Then Σ_j e^{-(1−α)j}a_{T+j} < ∞ for every T (this is restricted growth), and for all
1 ≤ T_1 < T that are straddle-good (E_s(T_1), E_s(T) ≤ 9 max of a_m² over |m−T_i| ≤ 2, which holds for some T_i in
every unit interval),
c_*(κ) Σ_{B_j⊂[T_1,T]} ϱ(B_j)² ≤ C_1 Σ_{n≥T_1−1} e^{-αn}a_n + C[P_α(T_1) + P_{1−α}(T) + max_{|m−T_1|≤2}a_m² +
max_{|m−T|≤2}a_m²],
where P_γ(S) := (Σ_{i≥0}e^{-γi}a_{S−1−i})(Σ_{j≥0}e^{-γj}a_{S+j}), c_*(κ) = 𝓑(κ)δ(κ)/π³, and C depends only on β,κ.
(Step 3 with the cross terms bounded by the decay of 𝒢 on both sides; the r-term by |r| ≤ C_1e^{-αx}; Step 4
unchanged.)

*Limits of R.5* [failed as a full proof]. (i) Critical case: for N = R^{1+σ}ℓ(R) and κ = 1+σ−γ, both sides are
of order e^{2γT}ℓ(e^T)² up to factors that do not depend on ℓ, and c_*(κ) ≍ γ as γ ↓ 0 (𝓑(1+σ) = 0); so R.5 cannot
distinguish R^{1+σ}/log R from R^{1+σ}. (ii) Spiky growth: if a is concentrated on sparse spikes, both sides are
≍ a_T² and the comparison is one of absolute constants.

*Heuristic about spikes* [heuristic, not proved]. For a purely atomic ν with atoms p_j of weights w_j and very sparse
positions (say p_{j+1} ≥ p_j^A, A large), the equations W(p_j) = c at leading order read c = A_j − B_j with
A_j ≈ N(p_{j−1})p_j^{-β} ≈ w_{j−1}p_j^{-β} → 0 and B_j ≈ βp_j w_{j+1}p_{j+1}^{-1-β} → 0. So c = 0 and
w_{j+1} ≈ β^{-1}w_{j−1}(p_{j+1}/p_j)^{1+β}. (This is compatible with restricted growth: t_j := w_jp_j^{-1-β} satisfies
t_{j+1} ≈ β^{-1}t_{j−1}(p_{j−1}/p_j)^{1+β}, which is summable.) Then N(p_{j+1})/p_{j+1}^{1+σ} ≈
β^{-1}w_{j−1}p_j^{-1-β}p_{j+1}^{σ} → ∞ once A > (1+β)/σ. So such sparse configurations, if they exist at all, are
far from o(R^{1+σ}) at the spike scales. They are the configurations whose blow-downs at the spike scales are δ_1,
which suggests that a quantitative balance-of-forces argument can exclude δ_1-type blow-downs under o(R^{1+σ}).

## 5. What is missing; the smallest missing lemma [open]

1. *Critical index.* At κ = 1+σ, 𝒢_e^(ξ) = Re𝓑(1+σ+iξ) ≈ C ξ² near 0 (lem:symbol(d)) and 𝓑(1+σ) = 0, so Step 4
   gives only finiteness of a low-frequency-weighted energy of ϱ, compatible with ϱ([n,n+1]) ~ 1/n (N = R^{1+σ}/log R).
   [failed] to get a contradiction from the even part. The odd part 𝒢_o(u) has the sign of u, and 𝓑(1+σ+iξ) ≈ −iC'ξ:
   at large scales the equation 𝒢*ϱ = r on supp ϱ reads "ϱ' ≈ 0", i.e. ϱ ≈ const (the Martin profile t^σ).
   **Missing Lemma (critical Liouville in log scale).** Let ϱ ≥ 0 on [0,∞) with ϱ([n,n+1]) → 0 and
   𝒢_{1+σ}*ϱ = r ϱ-a.e. on [1,∞), |r(x)| ≤ Ce^{-(1−σ)x}, and with the field monotonicity on gaps (lem:gap). Then ϱ = 0
   on [1,∞). Together with R.3 and a reduction of irregular growth (item 2) this would give conj:growth.
2. *Irregular growth below 1+σ.* R.3 only says that at the sharp exponent κ, N/R^κ is in L²(dR/R). Missing: a
   tangent-measure argument producing, from a counterexample, one with two-sided power bounds (then R.4 applies).
   Lemma R.0 gives closedness of the class under blow-downs with uniform tails, but Pólya peaks give only one-sided
   bounds; the limit could a priori be δ_1. [open]
