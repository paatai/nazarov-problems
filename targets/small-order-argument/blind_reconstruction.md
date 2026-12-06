# Blind reconstruction — small-order-argument (N061, P031-Q1)

Role: blind reconstructor, **level 2** (I had the claims plus the statements of the key lemmas (L1)–(L3), but none of their proofs).
Date: 2026-12-06.

Read: `targets/ROLES.md`; `NOTE.md` §§1–3 only (plus its status lines); `problems/N061-*/problem.tex`; the source TeX
`data/src/P031/main.tex` (Nazarov–Sodin 2004). **Not opened:** `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, `code_A/`.
All scratch code lives in `/tmp/blind/` and is not part of the repository. I wrote all proofs below before running any numerics.

## 0. Verdicts

| Claim | Verdict | Remarks |
|---|---|---|
| (A) 1 − κ\*(ρ) ≤ Cρ with an absolute constant C | **VALID** | Independent complete proof in §2. My constant is **C = 43** (§2.7); an asymmetric split gives ≈ 33. The claimed C ≈ 85.2 is plausible (cruder bookkeeping in the same scheme gives 78–100), but I could not verify the exact value. |
| Lemma chain (L1)–(L3) as summarized | **VALID WITH FIXES** | (L1) is exactly right. (L2) is true as stated, but in the stated form it is too weak to give a *linear* rate. (L3) is right only for a *truncated* ratio. See §5, items D1–D3. |
| (B) κ\*(ρ) < 1 for every ρ ∈ (0,1), and 1 − κ\*(ρ) ≥ exp(−3.85/ρ − 3.5) for ρ ≤ 1/2 | **VALID** | §4. My own estimate beats the claimed bound by a factor of at least e^{1.93}. The asymptotic exponent is 2e^{−1}/(1−e^{−1})² + 2 = 3.8413 < 3.85. The example also works for ρ ∈ (1/2, 1) with larger T. |
| (C) order zero: deficit ε, multiplicative | **VALID** | §3. It also recovers NS04 Thm 1.2 (both sides) at the same radii. |

## 1. Setup and notation

Let f be non-constant entire of order ρ < 1. By Hadamard's theorem (genus 0), f(z) = c z^m ∏_k (1 − z/a_k) with
Σ 1/|a_k| < ∞. Write n(t) = m + #{k : |a_k| ≤ t}, which is right-continuous and nondecreasing, and
ρ₁ = limsup log n(t)/log t ≤ ρ (the convergence exponent). Only n(t) = O(t^{ρ₁+ε}) is used.

For s > 0 with no zero on |z| = s, let F_s(θ) be a continuous branch of arg f(se^{iθ}), and for measurable
Ω ⊂ ℝ/2πℤ put μ_s(Ω) = |{θ ∈ [0,2π) : F_s(θ) ∈ Ω + 2πℤ}|. In polar coordinates (Fubini),

  Area{z ∈ rD : f(z) ≠ 0, arg f(z) ∈ Ω} = ∫_0^r μ_s(Ω) s ds.          (1.1)

So it suffices to find radii r and a measurable b(s) ∈ [0,1], **independent of Ω**, with μ_s ≥ (1 − b(s))·Leb for a.e. s
and (2/r²)∫_0^r b(s) s ds ≤ Cρ + ε. For a sector S = {θ₁ < arg w < θ₁ + α}, take Ω = (θ₁, θ₁ + α), so that |Ω| = α and
A(r,S,f) = Area/(πr²).

Also, d/dθ log f(se^{iθ}) = i z f'(z)/f(z), so F_s'(θ) = Re(z f'(z)/f(z)) = m + Σ_k q_k(θ), where q_k(θ) = Re(z/(z − a_k)) and z = se^{iθ}.

## 2. Proof of (A)

### 2.1 Lemma 1 (= L1)
*Let F ∈ C¹(J) on a compact interval J, with F' ≥ λ > 0. Then for every measurable Ω ⊂ ℝ/2πℤ the set
{θ ∈ J : F(θ) ∈ Ω + 2πℤ} has measure ≥ |Ω|·(|J|/2π − 1/λ − V_J(1/F')). If instead J is a full circle, F(θ+2π) = F(θ) + 2πW
with W ≥ 1 and F' > 0, then the measure is ≥ |Ω|(1 − V(1/F')).*

*Proof.* Put g = (1/F') ∘ F^{−1} on I = F(J) = [a, b]. By change of variables the measure equals ∫_I 1_{Ω̃} g, where Ω̃ = Ω + 2πℤ.
Let k = ⌊(b − a)/2π⌋ and P_j = [a + 2πj, a + 2π(j+1)) for j < k. On each P_j,
∫_{P_j} 1_{Ω̃} g ≥ |Ω| inf_{P_j} g ≥ |Ω|((1/2π)∫_{P_j} g − osc_{P_j} g). Moreover Σ_j osc_{P_j} g ≤ V_I(g) = V_J(1/F'), since
variation is invariant under monotone reparametrization. The leftover piece satisfies ∫_{a+2πk}^{b} g ≤ 2π sup g ≤ 2π/λ, while ∫_I g = |J|.
On a full circle there are exactly W full periods and no leftover piece. ∎

### 2.2 Lemma 2 (one zero on a circle)
Let |z| = s, a ≠ 0, |a| ≠ s, q(θ) = Re(z/(z − a)), and let P(θ) = (1 − σ²)/(1 − 2σ cos(θ − arg a) + σ²) be the Poisson kernel
(positive, unimodal, ∫P dθ = 2π, values in [(1−σ)/(1+σ), (1+σ)/(1−σ)]).
- (a) If |a| < s, put σ = |a|/s. Then q = (1 + P)/2, so 1/(1+σ) ≤ q ≤ 1/(1−σ), ∫q = 2π, and the total variation of q on the circle is
  4σ/(1 − σ²).
- (b) If |a| > s, put σ = s/|a|. Then q = (1 − P)/2, so −σ/(1−σ) ≤ q ≤ σ/(1+σ), ∫q = 0, ∫q₋ = ∫q₊ ≤ π, ∫|q| ≤ 2π, and the
  total variation is 4σ/(1 − σ²).

*Proof.* (a) z/(z−a) = 1/(1 − w) with w = a/z, and Re(1/(1−w)) = (1 − Re w)/|1 − w|² = (1 + P)/2. (b) z/(z−a) = 1 − 1/(1 − w) with w = z/a.
The bounds follow from the range of P. Since P is unimodal, the variation of q is 2(max − min). ∎

### 2.3 Lemma 3 (per-circle lemma; refined form of L2)
Fix K > 1 and s with no zero on |z| = s. Define:
- N = m + #{|a_k| < s/K} (near zeros, including the z^m factor);
- M = #{s/K ≤ |a_k| ≤ Ks} (middle zeros), and M_out = #{s < |a_k| ≤ Ks};
- Φ = s Σ_{|a_k| > Ks} 1/|a_k| (far-zero sum).

Let τ > 0 and assume λ := NK/(K+1) − KΦ/(K−1) − τ > 0. Then μ_s(Ω) ≥ (1 − δ)|Ω| for every Ω, with

  **δ = M_out/(2τ) + 5M/λ + V/λ²,  V := 4K(N + KΦ)/(K² − 1).**

*Proof.* Write F' = N + e + E, where e = Σ_near (q_k − 1) + Σ_far q_k and E = Σ_mid q_k. Each origin zero contributes q ≡ 1.

By Lemma 2, near zeros satisfy q − 1 ≥ −σ/(1+σ) ≥ −1/(K+1), and far zeros satisfy q ≥ −σ/(1−σ) ≥ −(K/(K−1))σ with Σσ = Φ.
Hence e ≥ −N/(K+1) − KΦ/(K−1). Also ∫_0^{2π}|e'| ≤ Σ_near 4K/(K²−1) + Σ_far 4σK²/(K²−1) = V; the far series of derivatives
converges uniformly.

*Case M = 0.* Then F' ≥ λ + τ, and the full-circle case of Lemma 1 gives δ ≤ V(1/F') ≤ ∫|e'|/λ² ≤ V/λ².

*Case M ≥ 1.* Put u = E + τ and G = {u ≥ 0}. On G we have F' ≥ λ + u ≥ λ.
1. **Measure of G^c.** E ≥ −Σ_{mid, out}(q_k)₋, so Chebyshev and Lemma 2(b) give |G^c| ≤ πM_out/τ.
2. **Number of arcs of G.** On |z| = s we have z̄ = s²/z, so 2E + 2τ = Q(z) := Σ_mid [z/(z−a) + s²/(s² − āz)] + 2τ. Over the
   common denominator ∏(z−a)(s² − āz), the numerator of Q has degree ≤ 2M, and Q ≢ 0 because the mean of E is M_in ≥ 0 > −τ. So Q has
   at most 2M zeros on the circle, counted with multiplicity. Hence G is either the whole circle, or p ≤ M closed non-degenerate arcs
   plus finitely many points.
3. **Critical points of E.** 2E'(θ) = i z H₁(z), where H₁ = Σ_mid [−a/(z−a)² + s²ā/(s² − āz)²]. The numerator of H₁ has degree ≤ 4M − 2.
   So either E is constant, or E has at most 4M − 2 critical points and at most 2M − 1 local maxima on the circle. E is constant, for
   example, when the middle zeros come in pairs (a, s²/ā); then the M = 0 argument applies.
4. **Lemma 1 on each arc J of G.** V_J(1/F') = ∫_J |F''|/F'² ≤ ∫_J |e'|/λ² + ∫_J |u'|/(λ + u)² = ∫_J |e'|/λ² + V_J(1/(λ + u)).
   Since u = 0 at both ends of J and u ≥ 0 on J, h = 1/(λ+u) starts and ends at its maximum 1/λ. Its monotone pieces pair off at the
   k_J interior local maxima of u, so V_J(h) ≤ 2k_J/λ.
5. **Summing over arcs.** μ_s(Ω) ≥ |Ω|(|G|/2π − p/λ − V/λ² − 2(2M−1)/λ) ≥ |Ω|(1 − M_out/(2τ) − (5M − 2)/λ − V/λ²). If G is the
   whole circle, use the full-circle case of Lemma 1 instead: δ ≤ (4M−2)/λ + V/λ². ∎

*Remarks.*
- Near and far zeros enter only through the threshold λ and through V/λ². On a good circle (Φ ≤ φ₀N) this is O(1/(KN) + Φ/N²) = o(1).
  There is no additive O(1/K) term.
- The linear term is sharp in order. For f = z^N(z − a) with |a| ↓ 1 on the unit circle, the numerics give deficit → 1/(2N).

### 2.4 Lemma 4 (rising sun, one-sided maximal inequality)
*Let ν be nondecreasing and right-continuous on [a,b], and γ > 0. Let U = {x ∈ [a,b) : ∃ y ∈ (x,b], ν(y) − ν(x) > γ(y − x)}.
Then |U| ≤ (ν(b) − ν(a))/γ.*

*Proof.* Γ = ν − γ·id is upper semicontinuous, so U is open; write it as ⊔(c_i, d_i). Fix x ∈ (c_i, d_i) and suppose Γ(x) > Γ(d_i).
A maximum x\* of Γ on [x, d_i] exists by upper semicontinuity, and x\* ≠ d_i. But x\* ∈ U, so some y > x\* has Γ(y) > Γ(x\*). Such a y
cannot lie in (x\*, d_i], because x\* is the maximum there. Nor can y lie beyond d_i, because Γ ≤ Γ(d_i) on (d_i, b] (d_i ∉ U). This is a
contradiction, so Γ(x) ≤ Γ(d_i). Letting x ↓ c_i and using right-continuity gives ν(d_i) − ν(c_i) ≥ γ(d_i − c_i). Now sum over i. ∎

### 2.5 Lemma 5 (log-averaging)
*Let b : ℝ → [0,1] be measurable and D(X) = ∫_0^∞ 2e^{−2u} b(X − u) du. If limsup_{Λ→∞} Λ^{−1}∫_{X₀}^{X₀+Λ} b ≤ β, then for every
ε > 0 and every X₀' there is X ≥ X₀' with D(X) ≤ β + ε.*

*Proof.* By Fubini, ∫_{X₀'}^{X₀'+Λ} D ≤ ∫_{−∞}^{X₀'} e^{−2(X₀'−x)}dx + ∫_{X₀'}^{X₀'+Λ} b ≤ 1/2 + ∫_{X₀'}^{X₀'+Λ} b. Divide by Λ and let
Λ → ∞. ∎

With r = e^X and s = re^{−u}, we have (2/r²)∫_0^r b̃(s) s ds = D(X) for b̃(s) = b(log s).

### 2.6 Theorem A and its proof
**Theorem A.** Let K > 1, γ ∈ (ρ₁, 1) and t > 0, and set φ₀ = K^{2γ−1}/(1−γ) − 1/K and λ₀ = K/(K+1) − t − Kφ₀/(K−1). Assume
λ₀ > 0, and put A₁ = 1/(2t) + 5/λ₀ and c = 1/log(1 + 1/A₁). Then for every ε > 0 there are arbitrarily large r such that, **for all
measurable Ω simultaneously**,

  Area{z ∈ rD : f(z) ≠ 0, arg f ∈ Ω} ≥ (1 − [2c log K + 1/(γ − ρ₁)] ρ₁ − ε)·|Ω| r²/2.

*Proof.*

**Polynomials** (degree d ≥ 1). With K(s) = s/(1 + max|a_k|) → ∞, every zero is near, so M = Φ = 0. Lemma 3 (τ ↓ 0) gives
δ(s) ≤ V/λ² = 4K(K+1)²/((K²−1)K²d) → 0, so D(X) → 0.

**Transcendental f.** Now n(t) → ∞. Let L = log K and ν(x) = log n(e^x), and pick X\* with n(e^{X\*−L}) ≥ 1. Define the bad set
𝔅 = {x ≥ X\* : ∃ h ≥ 2L with ν(x − L + h) − ν(x − L) > γh}. It is measurable: by right-continuity the supremum over h may be taken over
rational h and h = 2L.

*Good circles.* Integration by parts (n(t)/t → 0) gives Φ(s) = ∫_L^∞ (n(se^v) − n(Ks)) e^{−v} dv. If x = log s ≥ X\* and x ∉ 𝔅, then
n(se^v) ≤ N e^{γ(v+L)} for v ≥ L, and n(Ks) ≥ N, so Φ/N ≤ ∫_L^∞ (e^{γ(v+L)} − 1)e^{−v} dv = φ₀. With τ = tN this gives λ ≥ λ₀N, and Lemma 3
yields δ(s) ≤ A₁ M/N + A₂/N, where A₂ = 4K(1 + Kφ₀)/((K²−1)λ₀²). Here M/N = e^{y(x)} − 1 with y(x) = ν(x + L) − ν(x − L).

*Deficit function.* Set b(x) = 1 if x < X\* or x ∈ 𝔅. Otherwise set b(x) = min{1, A₁(e^{y(x)} − 1)} + A₂/n(e^{x−L}). Then
μ_s ≥ (1 − b(log s))·Leb for a.e. s.

*Means over [X₀, X₁], with Λ = X₁ − X₀ → ∞.*
- (i) The chord bound for the convex function min{1, A₁(e^y − 1)} on [0, log(1 + 1/A₁)] gives min{1, A₁(e^y − 1)} ≤ c·y. Also
  ∫_{X₀}^{X₁} y = ∫_{X₁−L}^{X₁+L} ν − ∫_{X₀−L}^{X₀+L} ν ≤ 2L(ν(X₁+L) − ν(X₀−L)). So this part contributes at most 2Lcρ₁.
- (ii) Fix ε' > 0 and put η = (ρ₁+ε')/(γ − ρ₁ − ε'). For X₀ large, ν(X) ≤ (ρ₁ + ε')X for X ≥ X₀ − L. Then h ≥ ηX₁ is impossible in the
  definition of 𝔅, because ν(x−L+h) − ν(x−L) ≤ (ρ₁+ε')(X₁ + h) ≤ γh. Applying Lemma 4 on [X₀ − L, (1+η)X₁] to x − L, the measure of
  𝔅 ∩ [X₀, X₁] is ≤ γ^{−1}(ν((1+η)X₁) − ν(X₀ − L)). Its mean is at most (1+η)ρ₁/γ = ρ₁/(γ − ρ₁ − ε').
- (iii) A₂/n(e^{x−L}) → 0.

Hence limsup mean(b) ≤ 2Lcρ₁ + ρ₁/(γ − ρ₁). Lemma 5 and (1.1) finish the proof. ∎

### 2.7 Constants
For (K, γ, t) = (1.6, 0.08, 0.08): φ₀ = 0.1074, λ₀ = 0.2490, A₁ = 26.33, c = 26.83, and 2c log K = 25.22. For ρ₁ ≤ 1/43,
C(ρ₁) ≤ 25.22 + 1/(0.08 − 1/43) = 42.84 < 43. For ρ₁ > 1/43 the bound is trivial. Hence **κ\*(ρ) ≥ 1 − 43ρ for all ρ < 1**.

Numerical optimization over (K, γ, t) gives C_min = 42.85 for the symmetric split. With an asymmetric split (near < s/K₁, far > K₂s,
K₁ → 1⁺, K₂ ≈ 1.62; same proof, with A₂ ~ 2/(K₁ − 1), which is still o(1) after division by N) it gives ≈ 32.7. Cruder bookkeeping in
the same scheme (all rows below also drop the −1/K refinement of φ₀) gives the following:

| Variant | C |
|---|---|
| M/(2τ), 6M/λ, bad-set density 1/γ | 77.5 |
| M/τ, 6M/λ, bad-set density 1/γ | 89.6 |
| M/τ, 6M/λ, bad-set density 2/γ | 99.7 |

So **C ≈ 85.2 is plausible** for a version of this argument with somewhat cruder constants. I cannot certify the exact figure without
seeing the bookkeeping.

## 3. Proof of (C)
If f has order 0, then ρ₁ = 0, and Theorem A gives arbitrarily large r with A(r,S,f) ≥ (1 − ε)α/2π for every S. Applied to the
complementary sector, this also gives A(r,S,f) ≤ (α + 2πε)/2π at the same r. That recovers NS04 Thm 1.2 with a multiplicative lower bound. ∎

## 4. Proof of (B) (Fryntov-type example)
Let P(z) = ∏_{k≥1}(1 − z/T^k)^{m_k} with m_k = ⌊T^{kρ}⌋ and ρ ∈ (0,1), and f = 1 + P. Since Σ m_k T^{−k} < ∞ and n_P(t) ≍ t^ρ, P is a
genus-0 canonical product of order ρ. Since |M(r,f) − M(r,P)| ≤ 1, f also has order exactly ρ.

**Smallness of P on D_j.** Let D_j = {|z − T^j| < ϱT^j}. For z ∈ D_j:
- for k < j, log|1 − z/T^k| ≤ log(1 + (1+ϱ)T^{j−k});
- for k > j, log|1 − z/T^k| ≤ (1+ϱ)T^{j−k};
- for k = j, m_j log|1 − z/T^j| ≤ (T^{jρ} − 1) log ϱ.

Hence log|P| ≤ T^{jρ}·Br(ρ,ϱ,T) − log ϱ, where
Br = Σ_{i≥1} T^{−iρ} log(1 + (1+ϱ)T^i) + log ϱ + (1+ϱ)Σ_{i≥1} T^{−i(1−ρ)}.
For fixed ρ < 1 and ϱ < 1, Br < 0 once T is large. Then sup_{D_j}|P| → 0.

**Complementary-sector argument.** Fix β > 0 and let S₀ = {|arg w| < β} and S₁ = {β < arg w < 2π − β}. For j ≥ j₀(β) we have
|P| < sin β on D_j, so D_j ⊂ f^{−1}S₀. For r ∈ [(1+ϱ)T^j, (1+ϱ)T^{j+1}] this gives A(r,S₀,f) ≥ c₀ := ϱ²/((1+ϱ)T)². Therefore
A(r,S₁,f) ≤ 1 − c₀ for **all** large r, whereas κ requires A ≥ κ(1 − β/π). So κ\*(ρ) ≤ (1 − c₀)/(1 − β/π) for every β, and
**1 − κ\*(ρ) ≥ c₀ > 0** for every ρ ∈ (0,1). ∎

**Quantitative form.** Take T = e^{1/ρ}, so that m_k = ⌊e^k⌋. Then
Br = Σ e^{−i}(i/ρ + log(1 + ϱ + e^{−i/ρ})) + log ϱ + (1+ϱ)Σ e^{−i(1/ρ−1)}. As ρ → 0 the largest admissible ϱ is
≈ exp(−0.92067/ρ), so log c₀ = −(2·0.92067 + 2)/ρ + O(1) = −3.8413/ρ + O(1). Numerically (largest ϱ with Br < 0, on a grid of 492
values of ρ in [0.01, 0.5]), log c₀ − (−3.85/ρ − 3.5) ≥ **1.935**, with the minimum at ρ = 1/2, where c₀ = 9.5·10⁻⁵ against the claimed
1.4·10⁻⁵. For ρ < 0.01 the margin is 0.0087/ρ + 3.5 + o(1). **The claimed bound holds.**

For ρ ∈ (1/2, 1), optimizing T gives, for example, c₀ = 1.8·10⁻⁴ (ρ = 0.6), 6.9·10⁻⁵ (0.8), 3.8·10⁻⁶ (0.9) and 1.1·10⁻¹⁷ (0.99).
The source restricts Fryntov's example to ρ ≤ 1/2, but it works for every ρ < 1.

## 5. Discrepancies and points the written proof must handle
- **D1 (L2 as stated is too weak for a linear rate).** The statement "δ = O(M/N' + 1/K + Φ/N')" contains an additive 1/K. With K fixed,
  that term does not tend to 0. Letting K → ∞ instead costs ρ log K, which would give only 1 − O(ρ log(1/ρ)). The fix is Lemma 3:
  the near-zero error is really O(1/(KN')) → 0, and the far zeros enter only through the threshold λ (good circles Φ ≤ φ₀N').
  - Even with that fix, Φ/N' ≤ φ₀ ≈ 0.1 on good circles is not small. An additive Φ/N' term therefore needs its own averaging. In fact
    mean(Φ/N' on good set) ≤ ρK^{2γ−1}/(1−γ)², and the bad set has log-density ≤ ρ/(γ − ρ) by the rising-sun lemma.
  - (L3) as summarized averages only the middle-zero ratio, so this far-zero step must appear somewhere in the written proof.
- **D2 (L3 must use a truncated ratio).** The log-average of the raw ratio M/N' is *not* O(ρ) uniformly over f. Take zero clusters of
  multiplicity Q^j at radii R^j (ρ = log Q/log R). Then M/N' ≈ Q − 1 on a log-fraction 2L/log R of scales, so the mean is
  ≈ 2L(Q−1)ρ/log Q, which is unbounded in Q at fixed ρ. The correct statement averages min(1, A·M/N') ≤ c·log(n(Ks)/n(s/K)), whose mean is
  ≤ 2cρ log K.
- **D3 (normalization, cosmetic).** "Density ≥ (1 − δ)/(2π)" refers to the push-forward of dθ/2π. For dθ itself the density is ≥ 1 − δ.
- **D4 (constant).** I did not verify C ≈ 85.2. My own scheme gives 43 (or ≈ 33 asymmetric); cruder variants give 78–100.
- The rest of the summary matches my reconstruction:
  - (L1) is exactly right.
  - ‖E_mid‖₁ ≤ 2πM is right; Lemma 2(b) gives ∫|q| ≤ 2π.
  - The rational-degree bounds O(M) are right: arcs ≤ M, critical points ≤ 4M − 2.
  - The per-circle loss is genuinely linear in M/N', with no square root.

## 6. Numerical sanity checks (evidence only)
Code is in `/tmp/blind/`. Circle densities use the exact push-forward of the piecewise-linear interpolant of F_s on 2^16–2^20 nodes,
averaged over bins (1024 bins per circle, 256 for areas). Bin averaging makes the computed minima slightly optimistic.

| Check | Result |
|---|---|
| L1, 3000 random interval instances + full-period instances | min(measure − bound) = +1.6·10⁻⁴ and +2.4·10⁻³ (no violation) |
| Lemma 3 vs actual deficit: 300 random configs (K = 4) + 250 stress configs (K ∈ {1.2, 1.58, 2}, far zeros up to Φ ≈ 0.3N, middle zeros clustered just outside) | 0 violations; median actual/bound = 0.013 |
| True per-circle constant sup δ/(M/N) | ≈ 0.49 (adversarial search), 0.545 (stress set); z^N(z−a), \|a\| = 1.002: 2N·δ = 0.95, 0.97, 0.91 for N = 10, 40, 160 |
| Near zeros only, (z − s/K)^N | δ ≤ 10⁻³ (N = 5, K = 2), ≤ 10⁻⁷ for N ≥ 20 (far below O(1/(KN))) |
| Random genus-0 products, n(t) ≈ t^ρ, best/median area deficit over a window of r | ρ = 0.4: 0.0030/0.0052; 0.2: 0.0014/0.0026; 0.1: 0.0008/0.0016; 0.05: 0.0004/0.0009; 0.025: 0.0001/0.0005 (≈ 0.01ρ, far below 43ρ) |
| Clustered zeros (mult. Q^j at R^j, ρ = 0.05–0.1) | best-r deficit < 10⁻⁴; worst r in window ≤ 0.033 |
| Fryntov P, ρ = 0.5 (ϱ = 0.07) and 0.3 (ϱ = 0.035) | sup log\|P\| on D_j for j = 2..6: −19 → −632 and −18 → −214, always below my analytic bound; area of {\|P\| < 0.01} ∩ rD: 1.4·10⁻² to 8·10⁻² (ρ = 0.5) and 3.8·10⁻⁵ to 4·10⁻³ (ρ = 0.3), above c₀ (7.8·10⁻⁵ and 1.5·10⁻⁶) at every r tested |

The numerics agree with all three claims. They also suggest that the true deficits are far smaller than any constant these proofs give.
