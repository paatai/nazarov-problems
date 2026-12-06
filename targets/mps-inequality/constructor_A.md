# mps-inequality — Constructor A

Target: P007-Q1. See `NOTE.md` §1–§2 for the source and the precise statement. Notation is as there:
- I = [−1/2, 1/2] and e_λ(t) = e^{2πiλt}; f_{Λ,a} = Σ_{j=1}^N a_j e_{λ_j};
- W(a) = Σ_j |a_j|/j, with j the rank of λ_j in increasing order;
- ρ(Λ, a) = ∫_I |f_{Λ,a}| / W(a);
- C(Δ) = inf{ρ(Λ, a) : Λ Δ-separated}. This equals Nazarov's optimal normalised constant on intervals of length Δ (NOTE §2).
- C_N(Δ) is the same infimum with #Λ = N. C_Z is the optimal integer (MPS) constant.
- L_N(Δ) is the Littlewood minimum (all a_j = 1).

**Summary.**
- The question stays open. The numerical search (§6) finds no counterexample.
  - Its extremals are tapered dilations λ_j ≈ g_j·j with gaps g_j ∈ [1.58, 1.98] → 2, never touching the constraint.
  - They beat the integer optimum by a factor that drifts from 0.68 (N = 8) to 0.57 (N = 128), apparently towards 1/2.
  - As a function of Δ the computed constant is flat on [1, 1.64] (N = 32), with jumps at Δ = 2 and 4.
- Proved:
  - **Thm 1** (structure of C): C_N(1) > 0; C is non-decreasing; C(1) = lim_{Δ↓1} C(Δ).
  - **Thm 2** (dilated Dirichlet kernels): C(Δ) ≤ 2/π² on [1, 2), with explicit finite-N bounds. More generally
    C(Δ) ≤ (4/π²)(1 − 1/(2m)) for Δ < 2m, and L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1) for Δ < 2.
  - **Prop 3**: trivial positive classes.
  - **Thm 4 / Thm 5** (forbidden route): Nazarov's diagonal-dominance step is impossible at Δ = 1, for every fixed window and,
    for two-block configurations, for every Λ-adapted window with bounded sup-norm.
  - **Lemma 6**: an untwisting identity for the two-block case.
- Smallest missing lemma: the two-block lemma (§7).
- Every claim is tagged. "[proved]" means a complete written proof here by constructor A; the hostile audit and blind
  reconstruction are pending (ROLES.md). Numerics are evidence only.

---------------------------------------------------------------------------------------------------------------------------------

## §0. Conventions and cited facts

- Fourier transform on R: φ̂(x) = ∫ φ(t) e^{−2πixt} dt. On T = R/Z: ĝ(k) = ∫_0^1 g(x) e^{−2πikx} dx.
- **(F1) Lebesgue constants.** With D_N(s) = Σ_{j=1}^N e^{2πijs}, |D_N(s)| = |sin πNs / sin πs|. The constant
  L_N := ∫_{−1/2}^{1/2} |D_N| satisfies L_N = (4/π²) log N + O(1) (Zygmund, *Trigonometric Series*, Ch. II). Only the upper
  bound is used, and it is proved in Lemma 2.2.
- **(F2) MPS.** C_Z > 0 (McGehee–Pigno–Smith 1981; Konyagin 1981). Admissible values are listed in NOTE K1.
- **(F3) Nazarov.** C(Δ) > 0 for Δ > 1 (draft §1). Quantitatively, C(1+δ) ≳ δ^{15/2} (Jaming–Saba survey, Thm "t2").
- **(F4) Ingham at T = 1.** There is a 1-separated sequence for which no inequality ∫_I |f|² ≥ c Σ|a_j|² holds (survey §2.2).
- **(F5) Vitali.** A locally bounded sequence of analytic functions on a domain that converges pointwise on the domain converges
  locally uniformly, and the limit is analytic.
- **(F6)** Absolutely convergent Fourier series have continuous sums. Bounded functions on T with ĝ(k) = 0 for k < 0 are boundary
  values of bounded analytic functions: their Poisson integrals.

## §1. Structure of the optimal constant

**Theorem 1 [proved].**
- (a) C_N(1) > 0 for every N.
- (b) The function Δ ↦ C(Δ) is non-decreasing on [1, ∞).
- (c) C(1) = inf_{Δ>1} C(Δ) = lim_{Δ↓1} C(Δ).

Consequently P007-Q1 ⟺ inf_{Δ>1} C(Δ) > 0. If Q holds, then C(Δ) ≥ C(1) > 0 for all Δ ≥ 1, so no lower bound decaying as
Δ ↓ 1 (such as C(1+δ) ≳ δ^{15/2}) reflects the truth. If Q fails, C(1+δ) → 0. In the survey's Question 2 ("what is the right
behaviour of the constants") there is no third possibility.

*Scaling identity.* For Λ = (λ_j) and Δ > 0, the substitution t = Δs gives
(1/Δ)∫_{−Δ/2}^{Δ/2} |f_{Λ,a}(t)| dt = ∫_I |f_{ΔΛ,a}(s)| ds.
The map Λ ↦ ΔΛ preserves order, hence ranks and W(a), and maps 1-separated sets onto Δ-separated sets. This proves
C(Δ) = inf{ρ(Λ,a) : Λ Δ-separated}.

*Proof of (b).* A Δ'-separated set is Δ-separated when Δ ≤ Δ', so the infimum defining C(Δ') is over a smaller class. ∎

*Proof of (c).* "≤" follows from (b). For "≥", put c₊ := inf_{Δ>1} C(Δ) and fix a 1-separated Λ and a. For Δ > 1,
(1/Δ)∫_{−Δ/2}^{Δ/2}|f_{Λ,a}| ≥ C(Δ) W(a) ≥ c₊ W(a). The left side is continuous in Δ because f is bounded. Letting Δ ↓ 1 gives
∫_I |f_{Λ,a}| ≥ c₊ W(a). Take the infimum over (Λ, a). The limit exists by (b). ∎

*Proof of (a).* Suppose C_N(1) = 0. Then there are 1-separated Λ^n and a^n with W(a^n) = 1 and ∫_I |f_n| → 0, where
f_n = f_{Λ^n,a^n}.
1. Translating frequencies multiplies f_n by a unimodular function, so we may take λ^n_1 = 0. Since |a^n_j| ≤ j W(a^n) ≤ N,
   after passing to a subsequence a^n → a* with W(a*) = 1, and every gap λ^n_{j+1} − λ^n_j converges in [1, +∞].
2. Split {1, …, N} into maximal runs S_1, …, S_r of consecutive indices joined by finitely-converging gaps. Put
   μ^n_c := λ^n_{min S_c}. Then λ^n_j − μ^n_c → ℓ_j ∈ [0, ∞) for j ∈ S_c, and |μ^n_c − μ^n_{c'}| → ∞ for c ≠ c'.
3. Put g^n_c(t) := Σ_{j∈S_c} a^n_j e^{2πi(λ^n_j − μ^n_c)t}. Then g^n_c → g_c := Σ_{j∈S_c} a*_j e_{ℓ_j} uniformly on I. Within
   a run the ℓ_j are distinct (they are 1-separated).
4. Choose c0 with (a*_j)_{j∈S_{c0}} ≠ 0. Then g_{c0} ≢ 0 on I: a finite exponential sum with distinct real frequencies vanishing
   on an interval vanishes on C (it is entire), and then all its coefficients vanish (take Bohr means).
5. For ψ ∈ L^∞(I) with ‖ψ‖_∞ ≤ 1,
   ∫_I |f_n| ≥ |∫_I f_n e_{−μ^n_{c0}} ψ| ≥ |∫_I g^n_{c0} ψ| − Σ_{c≠c0} |∫_I g^n_c e_{μ^n_c − μ^n_{c0}} ψ|.
   The first term tends to |∫ g_{c0} ψ|. Each term of the sum is |∫_I g_c e_{μ^n_c−μ^n_{c0}} ψ| + o(1), which tends to 0 by the
   Riemann–Lebesgue lemma because |μ^n_c − μ^n_{c0}| → ∞.
6. With ψ = \overline{sgn g_{c0}}, liminf ∫_I|f_n| ≥ ‖g_{c0}‖_{L¹(I)} > 0, a contradiction. ∎

*Remarks.*
- C_N(Δ) is non-increasing in N: append a frequency above λ_N with coefficient 0, which does not change the ranks of the
  others. Hence C(Δ) = lim_N C_N(Δ), and Q is purely a question of uniformity in N.
- The same three statements hold, with the same proofs, for the Littlewood quantity
  inf_N L_N(Δ)/log(N+1) (for (c), apply the argument to fixed Λ with a = 1).

## §2. Upper bounds from dilated Dirichlet kernels

**Lemma 2.1 (exact identity) [proved].** Let m ≥ 1, 0 < ε ≤ 1/2, g = 2m − 2ε, and λ_j = g j (1 ≤ j ≤ N). Then
∫_I |Σ_{j=1}^N e_{λ_j}| dt = (1/g) [ (2m−1) L_N + ∫_{ε≤|s|≤1/2} |D_N(s)| ds ].

*Proof.*
1. The substitution s = gt gives ∫_I |D_N(gt)| dt = (1/g)∫_{−m+ε}^{m−ε} |D_N|.
2. The interval [−m+1, m−1] consists of 2m−2 full periods and contributes (2m−2)L_N.
3. By 1-periodicity, ∫_{m−1}^{m−ε}|D_N| = ∫_0^{1/2}|D_N| + ∫_{−1/2}^{−ε}|D_N| and
   ∫_{−m+ε}^{−m+1}|D_N| = ∫_{−1/2}^{0}|D_N| + ∫_{ε}^{1/2}|D_N|.
4. Adding gives the claim. ∎

**Lemma 2.2 (explicit Lebesgue constant) [proved].** For N ≥ 2: L_N ≤ (4/π²) log N + κ₀, where
κ₀ := 3 − 2/π + (4/π²)(1 − log 2) < 2.488.

*Proof.* Write L_N = 2∫_0^{1/2} |sin πNs| / sin πs ds.
- (i) On [0, 1/N], |sin πNs| ≤ N sin πs, so this piece is ≤ 1.
- (ii) On [1/N, 1/2], write 1/sin πs = 1/(πs) + r(s). Here 0 ≤ r(s) ≤ 1 − 2/π, since r is increasing on (0, 1/2]. So
  ∫_{1/N}^{1/2} |sin πNs| r(s) ds ≤ (1 − 2/π)/2.
- (iii) Substituting u = πNs,
  ∫_{1/N}^{1/2} |sin πNs|/(πs) ds = (1/π)∫_π^{πN/2} |sin u|/u du ≤ (1/π) Σ_{k=1}^{⌈N/2⌉−1} 2/(kπ) ≤ (2/π²)(1 + log(N/2)).
- Adding: L_N ≤ 2[1 + (1 − 2/π)/2 + (2/π²)(1 + log(N/2))] = (4/π²) log N + κ₀.
- Numerically κ₀ = 3 − 0.63662 + 0.40528·0.30685 = 2.48774. ∎

**Theorem 2 [proved].**
- (a) For N ≥ 8, take ε = 1/log N (so ε ≤ 1/2), g = 2 − 2ε, λ_j = g j and a_j = 1. Then
  ∫_I |f| ≤ (1−ε)^{−1} [ (2/π²) log N + κ₀/2 + (1/π) log(2/(πε)) ],
  and ρ(Λ, 1) ≤ (1 − 1/log N)^{−1} [ 2/π² + (1.244 + (1/π) log((2/π) log N)) / log N ].
- (b) C(Δ) ≤ 2/π² for every Δ ∈ [1, 2). More generally, C(Δ) ≤ (4/π²)(1 − 1/(2m)) whenever 1 ≤ Δ < 2m.
- (c) For each fixed Δ ∈ [1, 2): L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1).

*Proof.*
1. On 0 < |s| ≤ 1/2, |D_N(s)| ≤ 1/sin π|s|. Hence
   ∫_{ε≤|s|≤1/2}|D_N| ≤ 2∫_ε^{1/2} ds/sin πs = (2/π) log cot(πε/2) ≤ (2/π) log(2/(πε)), using tan x ≥ x.
2. With Lemmas 2.1 (m = 1) and 2.2, (a) follows, using W = H_N ≥ log(N+1) > log N and g = 2(1−ε).
3. For (b) with m = 1: λ_j = (2 − 2ε) j is Δ-separated as soon as ε ≤ 1 − Δ/2. This holds for ε = 1/log N and N large, since
   Δ < 2. Let N → ∞ in (a).
4. For general m, Lemma 2.1 gives ρ ≤ [(2m−1)((4/π²) log N + κ₀) + (2/π) log(2/(πε))] / ((2m − 2ε) log N). With ε = 1/log N
   this tends to (2m−1)/(2m) · 4/π². The set is Δ-separated once 2m − 2ε ≥ Δ.
5. (c) is (a) with the bound for ∫_I|f| read directly. ∎

*Comparison with integers.*
- The Dirichlet kernel gives ρ(Z ∩ [1,N], 1) = L_N / H_N → 4/π² (F1).
- So for real 1-separated frequencies on a unit interval the Littlewood sum can be made **half as large**,
  (2/π²) log N + O(log log N), as for arithmetic progressions of integers.
- If the sharp integer bound (4/π² − o(1)) log N claimed in an unrefereed 2026 preprint (NOTE K1) holds, then the real and integer
  Littlewood constants at Δ ∈ [1, 2) differ by a factor 2.
- Theorem 2 says nothing about whether C(1) > 0. The same factor 1/2 is available for every Δ < 2, so it carries no information on
  Δ → 1. Numerically (§6) the dilation mechanism is the only gain found.

## §3. Trivial positive classes at Δ = 1

**Proposition 3 [proved].** Let a ∈ C^N.
- (a) If Λ ⊂ gZ + c with g ≥ 1, then ∫_I |f_{Λ,a}| ≥ (⌊g⌋/g) C_Z W(a) ≥ (1/2) C_Z W(a).
- (b) If Λ is (1+η)-separated, then ∫_I |f_{Λ,a}| ≥ C(1+η) W(a), and C(1+η) > 0 by (F3).
- (c) If μ_1 < … < μ_N are integers, or lie in gZ + c with g ≥ 1, and |λ_j − μ_j| ≤ ε/j, then
  ∫_I |f_{Λ,a}| ≥ (C_Z − πε) W(a), respectively ≥ (C_Z/2 − πε) W(a).

*Proof.*
- (a) Write λ_j = g n_j + c with n_1 < n_2 < … integers and P = Σ a_j e_{n_j}. Then
  ∫_I |f| = (1/g)∫_{−g/2}^{g/2} |P| ≥ (⌊g⌋/g)∫_T |P| ≥ (⌊g⌋/g) C_Z W(a). Also ⌊g⌋/g ≥ 1/2 for g ≥ 1.
- (b) This is the definition of C(1+η) (§1).
- (c) |e^{2πixt} − 1| ≤ π|x| for |t| ≤ 1/2. Hence ‖f_{Λ,a} − f_{μ,a}‖_{L¹(I)} ≤ π Σ_j |a_j| ε/j = πε W(a). Apply MPS, or (a), to
  f_{μ,a}. ∎

So a counterexample must have twists λ_j − (nearest admissible lattice point) that are **not** O(1/j), and must not be uniformly
(1+η)-separated. This is consistent with the Kadec/Ingham intuition (NOTE §5) and with case (c) of NOTE §4.

## §4. Nazarov's diagonal-dominance step is impossible at Δ = 1

Nazarov's proof (draft lines 100–170) needs a window φ ∈ L^∞(R) with supp φ ⊂ [−Δ/2, Δ/2] and φ̂(0) = 1, together with η > 0
and J, such that for the 1-separated Λ = (λ_j)_{j=J+1}^{J+N} under consideration:

(N_η) Σ_{j≠j0} |φ̂(λ_j − λ_{j0})| / j ≤ (1−η)/j0 for every j0.

The identity behind (N_η) is ∫ e_{−λ_j} e_{λ_{j0}} φ = φ̂(λ_j − λ_{j0}) (draft lines 165–170). The remaining steps of the proof
work at Δ = 1:
- the MPS multiplier F = Σ f_m e^{−εH_m} with 1-periodic analytic H_m;
- the Bessel bound ‖f_m‖_{L²(I)} ≲ 2^{−m/2}, valid on intervals of any length;
- the J₂'' estimate.

The J₂' estimate also needs fast decay of φ̂. We show that (N_η) itself is impossible at Δ = 1.

**Lemma 4.1 (twisted periodisation) [proved].** Let φ ∈ L¹(R) with supp φ ⊂ I, and θ ∈ R. The 1-periodic function
g_θ(x) := Σ_n φ(x+n) e^{−2πiθ(x+n)}, which equals φ(x) e^{−2πiθx} for x ∈ (−1/2, 1/2), satisfies ĝ_θ(k) = φ̂(k+θ) for k ∈ Z.

*Proof.* ∫_0^1 g_θ(x) e^{−2πikx} dx = ∫_R φ(y) e^{−2πi(k+θ)y} dy. ∎

**Theorem 4 (no fixed window) [proved].** Let φ ∈ L¹(R), supp φ ⊂ I, φ̂(0) = 1.
- (i) There is a 1-separated Λ ∋ 0 with Σ_{λ∈Λ∖{0}} |φ̂(λ)| ≥ 1.
- (ii) For every η ∈ (0,1) and J ≥ 0 there is a finite 1-separated configuration (λ_j)_{j=J+1}^{J+N} for which (N_η) fails.

*Proof.* Three cases.
- **Case A: Σ_{k∈Z} |φ̂(k)| = ∞.** Take Λ = Z.
- **Case B: Σ_k |φ̂(k)| < ∞.** Then g_0 = G_0 a.e., where G_0(x) = Σ_k φ̂(k) e^{2πikx} is continuous on T (F6). Put
  v := G_0(1/2) = Σ_k (−1)^k φ̂(k).
  - **B1: v = 0.** Then 1 = φ̂(0) = −Σ_{k≠0} (−1)^k φ̂(k), so Σ_{k≠0} |φ̂(k)| ≥ 1. Take Λ = Z.
  - **B2: v ≠ 0.** φ = G_0 a.e. on (−1/2, 1/2), and G_0 is continuous at ±1/2 ≡ 1/2 (mod 1). So φ has essential limit v at
    1/2− and at −1/2+. By Lemma 4.1, g_{1/2} has essential one-sided limits v e^{−iπ/2} = −iv at 1/2− and v e^{iπ/2} = iv at
    1/2+. These differ, so g_{1/2} is not a.e. continuous, and Σ_k |φ̂(k+1/2)| = ∞ (F6). Take
    Λ = {0} ∪ {k + 1/2 : k ∈ Z, k ∉ {−1, 0}}. It is 1-separated (the gaps next to 0 are 3/2) and Σ_{λ≠0} |φ̂(λ)| = ∞.

This proves (i). For (ii):
- **Cases A and B1.** Choose K with Σ_{0<|k|≤K} |φ̂(k)| ≥ 1 − η/2. Take λ_j = j for J < j ≤ J + N, with j0 > max(J + K, 2K/η)
  and N ≥ j0 + K − J. Then Σ_{j≠j0} |φ̂(j−j0)|/j ≥ (1 − η/2)/(j0 + K) > (1−η)/j0, because j0 η/2 > (1−η)K.
- **Case B2.** Choose K with Σ_{i=1}^K (|φ̂(i + 1/2)| + |φ̂(−i − 1/2)|) ≥ 2. Take j0 = J + K + 1, λ_{j0} = 0,
  λ_{j0±i} = ±(i + 1/2) for 1 ≤ i ≤ K. Then Σ_{j≠j0} |φ̂(λ_j−λ_{j0})|/j ≥ 2/(j0 + K) ≥ 1/j0 > (1−η)/j0. ∎

*Remark 4.2 (an L² proof of the unweighted form, for bounded φ) [proved].* Suppose
Σ_{λ∈Λ∖λ0} |φ̂(λ − λ0)| ≤ 1 − η for every 1-separated Λ and λ0 ∈ Λ. Apply this to Λ and to −Λ (for the column sums). The Schur
test gives
|∫_I |f|² φ| = |Σ_{j,k} a_j ā_k φ̂(λ_k − λ_j)| ≥ Σ|a_j|² − (1−η) Σ|a_j|².
Hence ∫_I |f|² ≥ (η/‖φ‖_∞) Σ|a_j|², an Ingham lower bound at T = 1, contradicting (F4).

Theorem 4 still allows a window that depends on Λ. For Λ ⊂ θ + Z, the window φ = 1_I satisfies (N_η) trivially, since
φ̂(k) = 0 for k ∈ Z∖{0}. Two cosets already break this.

**Theorem 5 (no Λ-adapted window for two blocks) [proved].** Fix θ ∈ (0,1).
- (i) No φ ∈ L^∞(R) with supp φ ⊂ I and φ̂(0) = 1 satisfies both
  - (a) Σ_{k≠0} |φ̂(k)| < 1, and
  - (b) Σ_{k≥1} |φ̂(k+θ)| < ∞.
- (ii) Consequently, for Λ_θ = Z_{≤0} ∪ (θ + Z_{≥1}) (1-separated), every such φ has
  sup_{λ0∈Λ_θ} Σ_{λ∈Λ_θ∖λ0} |φ̂(λ−λ0)| ≥ 1.
- (iii) Let A < ∞, η ∈ (0,1) and J ≥ 0. There is M_0 such that for every M ≥ M_0, no φ with ‖φ‖_∞ ≤ A, supp φ ⊂ I and
  φ̂(0) = 1 satisfies (N_η) for the two-block configuration
  λ_{J+i} = i (1 ≤ i ≤ M), λ_{J+M+i} = M + i + θ (1 ≤ i ≤ M).

*Proof of (i).*
1. **The jump.** By (a), Σ_k |φ̂(k)| < ∞. As in Case B of Theorem 4, φ has essential limits v at ±1/2, where
   |v| = |Σ_k (−1)^k φ̂(k)| ≥ φ̂(0) − Σ_{k≠0} |φ̂(k)| > 0.
   Hence g_θ has essential one-sided limits ℓ₋ = v e^{−iπθ} at 1/2− and ℓ₊ = v e^{iπθ} at 1/2+. Their difference is
   ℓ₋ − ℓ₊ = −2iv sin πθ ≠ 0.
2. **An anti-analytic function with a jump.** By (b), U(x) := Σ_{k≥1} φ̂(k+θ) e^{2πikx} converges absolutely, so U ∈ C(T).
   Then h := g_θ − U ∈ L^∞(T) has ĥ(k) = 0 for k ≥ 1, and essential one-sided limits ℓ₋ − U(1/2) ≠ ℓ₊ − U(1/2) at 1/2.
   Put F := h̄. Then F̂(k) = 0 for k < 0, so F(z) := Σ_{k≥0} F̂(k) z^k is the Poisson integral P[F]: bounded, analytic in 𝔻, with
   boundary function F (F6). The boundary function has distinct one-sided limits α ≠ β at ζ0 = −1.
3. **Move to the half-plane.** Compose with a Möbius map from the upper half-plane H onto 𝔻 sending 0 to ζ0. This gives a bounded
   analytic G on H whose boundary function k ∈ L^∞(R) has essential limits α' at 0+ and β' at 0−, with {α', β'} = {α, β}. The
   Poisson integral transforms naturally and harmonic measure is conformally invariant.
4. **Limit along rays.** For w ∈ H, P[1_{(0,∞)}](w) = 1 − arg(w)/π. The function
   k₀ := k − α'1_{(0,∞)} − β'1_{(−∞,0)} is bounded with essential limit 0 at 0. Hence P[k₀](rw) → 0 as r → 0+ for each fixed
   w ∈ H: the Poisson kernel at rw has mass 1 − O(r/δ) on (−δ, δ). Therefore
   G(rw) → Lim(w) := α' + (β' − α') arg(w)/π for every w ∈ H.
5. **Contradiction.** The functions w ↦ G(rw) are uniformly bounded and analytic on H. By Vitali (F5), Lim is analytic on H. But
   Lim(sw) = Lim(w) for s > 0, so w·Lim'(w) = (d/ds) Lim(sw)|_{s=1} = 0, hence Lim is constant and α' = β'. This contradicts
   step 2. ∎

*Proof of (ii).* If the supremum is s < 1:
- For λ0 = −n ∈ Z_{≤0}, the differences to the other points of Z_{≤0} are k ∈ (−∞, n]∖{0}. So Σ_{k≤n, k≠0} |φ̂(k)| ≤ s for every
  n, which gives (a).
- For λ0 = 0, the differences to θ + Z_{≥1} are k + θ with k ≥ 1, which gives (b) with bound s.

This contradicts (i). ∎

*Proof of (iii).*
1. Suppose not. Then there are M_n → ∞ and admissible φ_n satisfying (N_η) for the configuration with M = M_n. By
   Banach–Alaoglu (L^∞(I) = L¹(I)*, with L¹(I) separable), a subsequence converges weak-* to some φ with ‖φ‖_∞ ≤ A and
   supp φ ⊂ I. Testing against e_{−x}1_I ∈ L¹(I) gives φ̂_n(x) → φ̂(x) for every x, and φ̂(0) = 1.
2. **(a) holds for φ.** Fix K. For n large take j0 = J + ⌈M_n/2⌉, so that j0 ± k lies in block 1 for |k| ≤ K. Then (N_η) gives
   Σ_{0<|k|≤K} |φ̂_n(k)|/(j0+k) ≤ (1−η)/j0, so Σ_{0<|k|≤K} |φ̂_n(k)| ≤ (1−η)(j0+K)/j0. Let n → ∞ (j0 → ∞) to get
   Σ_{0<|k|≤K} |φ̂(k)| ≤ 1−η. K is arbitrary, so Σ_{k≠0} |φ̂(k)| ≤ 1 − η < 1.
3. **(b) holds for φ.** Fix K. For n large take j0 = J + M_n, with λ_{j0} = M_n. For 1 ≤ k ≤ K, j = j0 + k lies in block 2 with
   λ_j − λ_{j0} = k + θ and 1/j ≥ 1/(2j0). (N_η) gives Σ_{k=1}^K |φ̂_n(k+θ)| ≤ 2(1−η) ≤ 2. Let n → ∞ to get
   Σ_{k=1}^K |φ̂(k+θ)| ≤ 2 for all K.
4. This contradicts (i). ∎

*Remarks.*
- (5.1) The bound ‖φ‖_∞ ≤ A is natural. Nazarov's last step uses |∫ f F φ| ≥ (η/3) Σ|a_j|/j and |Fφ| ≤ ‖φ‖_∞/ε, so his
  constant is εη/(3‖φ‖_∞) before re-indexing. With his window ‖φ‖_∞ ≤ π/2, this is the 2εη/(3π) of draft lines 256–272,
  divided by J+1 after re-indexing. Theorem 5 therefore says that Nazarov's scheme, with **any** window chosen after seeing Λ,
  cannot give a uniform constant on the two-block family. Theorem 4 says the same for fixed windows over all 1-separated Λ.
- (5.2) The mechanism is a tension:
  - in-block dominance on a long run of unit gaps forces the window not to vanish at the endpoints (Theorem 4, Case B1);
  - the resulting jump gives φ̂ sinc-like 1/x tails, which make the twisted coefficients φ̂(k+θ) non-summable (Theorem 5 (i));
  - cross-block dominance forbids exactly that.
- (5.3) This obstructs the method, not the inequality. Numerically, two-block (junction) configurations are no better than
  integer ones (§6.3).

## §5. The two-block case: untwisting, and what fails

**Lemma 6 (untwisting) [proved].** Let z = e^{2πit} with t ∈ (−1/2, 1/2), and take principal branches. Then
1 + z = 2cos(πt) e^{iπt} with 2cos πt > 0, and for θ ∈ R:
e^{2πiθt} = (1+z)^θ (1+z̄)^{−θ}.

Let A ⊂ [1, M] ∩ Z and B ⊂ [M+1, ∞) ∩ Z be finite, with P = Σ_{n∈A} p_n e_n, Q = Σ_{n∈B} q_n e_n and f = P + e_θ Q
(0 < θ < 1). Put G := (1+z̄)^θ f. Then:
- G = G₋ + G₊ with G₋ := (1+z̄)^θ P and G₊ := (1+z)^θ Q;
- spec G₋ ⊂ (−∞, M] and spec G₊ ⊂ [M+1, ∞);
- ∫_I |G| ≤ 2^θ ∫_I |f|.

If Ψ₁ ∈ L^∞(T) has spec Ψ₁ ⊂ [−M, ∞) and Ψ₂ ∈ L^∞(T) has spec Ψ₂ ⊂ (−∞, −M−1], then
∫ G (Ψ₁ + Ψ₂) = ∫ G₋ Ψ₁ + ∫ G₊ Ψ₂.

*Proof.*
- The formula for 1 + z is elementary. It gives (1+z)^θ = (2cos πt)^θ e^{iπθt} and (1+z̄)^θ = (2cos πt)^θ e^{−iπθt}.
- (1+z)^θ = Σ_{k≥0} binom(θ,k) z^k, with absolute convergence on |z| = 1 since |binom(θ,k)| ≍ k^{−1−θ}. This gives the spectral
  inclusions. |1 + z̄|^θ ≤ 2^θ.
- The cross terms are Σ_m Ĝ₊(m) Ψ̂₁(−m) and Σ_m Ĝ₋(m) Ψ̂₂(−m) (Parseval for L² functions). They vanish termwise by the spectral
  supports. ∎

Hence the two-block lemma (§7, ML1) would follow from two "one-sided MPS duals compatible with the untwisting factors":
- **(S1)** Ψ₁ bounded, spec Ψ₁ ⊂ [−M, ∞), with Re ∫ (1+z̄)^θ P Ψ₁ ≥ c W_A(p);
- **(S2)** Ψ₂ bounded, spec Ψ₂ ⊂ (−∞, −M−1], with Re ∫ (1+z)^θ Q Ψ₂ ≥ c W_B(q).

Here W_A and W_B are the parts of W with the ranks of A ∪ B. Then
∫_I |f| ≥ 2^{−θ} c (W_A + W_B)/(‖Ψ₁‖_∞ + ‖Ψ₂‖_∞).

**Failed attempts [failed].**
- (5.a) *Plain MPS duals.*
  - The standard MPS dual Ξ_P for P, built from the bottom of A with analytic multipliers, has
    spec ⊂ ∪_m(−A_m + [0, ∞)) ⊂ [−M, ∞), so it is admissible in (S1).
  - But ∫ (1+z̄)^θ P Ξ_P = Σ_{k≥0} binom(θ,k) (P Ξ_P)^(k). The k ≥ 1 terms involve Ξ̂_P at shifted frequencies, where Ξ_P is
    again ≈ b_{n−k}/rank. These terms are of the size of the main term because Σ_{k≥1} |binom(θ,k)| = 1 for every θ ∈ (0,1):
    the signs of binom(θ,k) alternate and (1+x)^θ vanishes at x = −1. No gain, even for small θ.
  - For (S2), an MPS dual for G₊ (spectrum bounded below) needs analytic multipliers. Its spectrum is then unbounded above, so it
    is not admissible. With anti-analytic multipliers (admissible spectrum) the MPS estimate for the low blocks fails: the error
    Σ_{m ≤ m0} ε ‖f_m‖ ‖H_m‖ is O(ε), not O(ε/j0).
- (5.b) *Kadec-type expansion* e_{j+ε_j} = e_j Σ (2πiε_j t)^k/k!. It needs L¹-boundedness of the multipliers (ε_j^k), which fails
  (NOTE §5).
- (5.c) *Window and Schur arguments.* Impossible by Theorem 5 and Remark 4.2.

## §6. Numerical evidence [numerical]

Scripts are in `code_A/`. All runs use single-threaded BLAS with `OMP_NUM_THREADS=1` and an 8-process pool.

### 6.1 Methods
- **Objective.** ρ(Λ, a), computed by Gauss–Legendre quadrature on I with M ≥ 16 λ_max + 600 nodes (`core.py`).
  Cross-check on the N = 128 optimum: GL with M = 4566 and M = 9133 gives 0.26263408 both times; composite 400×32 and 1600×32
  rules give 0.26263409 and 0.26263408.
- **Quadrature accuracy.**
  - Plain GL is accurate when f has no real zeros, which is the generic case for the complex tapered optima. It is **not**
    accurate for real-symmetric polynomials (Littlewood case, integer D_N). There |f| has ≈ λ_max kinks, and GL converges only
    like M^{−2}. Example: at N = 256, GL with 4N + 400 nodes gives ‖D_N‖_1 = 3.2220 against the true 3.2368.
  - `l1norm_acc` uses 32-node GL on ≈ 8 panels per unit of frequency span, and reports the change on doubling the panels as an
    error estimate. `check_constants.py` integrates |D_N| = |sin πNx / sin πx| on panels between consecutive zeros.
  - Every value in §6.2 (saved in `search_N*.json` and `cont_N*.json`) and the integer optima for N = 16, 32, 64 agree with
    `l1norm_acc` to 6 digits. The §6.5 values agree to 5 digits (`um_first_check.txt`). §6.4 uses `l1norm_acc` and the closed
    form throughout.
- **Fixed Λ (exact inner problem).** Alternating SOCP (`best_coeffs`). For unimodular b, minimise Σ_k w_k |f(t_k)| subject to
  Re Σ b̄_j a_j/j = 1 (convex, CLARABEL), then set b ← a/|a|. The ratio never increases.
- **Joint (Λ, a).** Smoothed |f| ≈ (|f|² + ε²)^{1/2}, first with ε = 10^{−3}, then 10^{−5}. L-BFGS-B over the gaps
  λ_{j+1} − λ_j − 1 ∈ [0, 3] (or [Δ−1, …] for Δ-separation) and over (Re a, Im a), with analytic gradients (`optimize_joint`).
  - Starts: random gaps, near-integer, near-dilation, linear chirps, random twisted blocks (`search.py`, 64–200 starts per N).
  - Continuation in N: interpolate the optimal gap profile and j·a_j (`continuation.py`).
  - Final values are re-polished by the exact SOCP and re-evaluated with fine quadrature.
- **Structured families** (`families.py`): Ingham sequences λ_j = j + θ_±, junctions, dyadic twists (shift 1/2 on alternate
  dyadic blocks), dilations λ_j = g j.

### 6.2 Results: the MPS ratio
| N | 8 | 16 | 24 | 32 | 48 | 64 | 96 | 128 |
|---|---|---|---|---|---|---|---|---|
| best real ρ (joint) | 0.4271 | 0.3591 | 0.3310 | 0.3147 | 0.2957 | 0.2844 | 0.2709 | 0.2626 |
| integer optimum C_{Z,N} (SOCP) | 0.6256 | 0.5644 | 0.5368 | 0.5202 | 0.4999 | 0.4874 | 0.4720 | 0.4624 |
| real / integer | 0.683 | 0.636 | 0.617 | 0.605 | 0.592 | 0.584 | 0.574 | 0.568 |
| min gap of minimiser | 1.580 | 1.619 | 1.633 | 1.641 | 1.650 | 1.655 | 1.661 | 1.665 |
| max gap of minimiser | 1.751 | 1.858 | 1.899 | 1.922 | 1.945 | 1.957 | 1.970 | 1.977 |

- Each minimiser is symmetric, with a smooth gap profile rising from ≈ 1.6 at both ends to ≈ 2 in the middle: a "tapered
  dilation".
- Random multi-start at N = 48 and 64 also finds worse local minima containing isolated unit gaps ("defects"), with values 0.3052
  and 0.2958. Continuation removes them.
- The real/integer ratio fits roughly 1/2 + 0.35/log N.
- Structured families, as ρ / C_{Z,N} at N = 16 / 32 / 64 / 128 (files `fam_*.txt`):

| family | N = 16 | N = 32 | N = 64 | N = 128 |
|---|---|---|---|---|
| Ingham θ = 0.75 | 1.001 | 1.009 | 1.010 | 1.011 |
| junction γ = 0.5 | 1.001 | 1.009 | 1.010 | 1.011 |
| dyadic twist 1/2 | 0.993 | 1.019 | 0.925 | 0.923 |
| dilation g = 1.8 | 0.674 | 0.645 | 0.627 | 0.614 |

- **No counterexample.** Nothing found degrades faster than the integer optimum, and the only mechanism that gains is dilation.

### 6.3 Results: dependence on Δ (N = 32, `delta_profile.py`, 6 starts per Δ)
| Δ | 1.00–1.50 | 1.65 | 1.75 | 1.85 | 1.95 | 2.0–3.0 | 3.9 | 4.0 |
|---|---|---|---|---|---|---|---|---|
| computed C_32(Δ) | 0.31474 | 0.31476 | 0.31694 | 0.32546 | 0.37895 | 0.43095 | 0.43894 | 0.46424 |
| gaps of minimiser | [1.641, 1.922] | [1.650, 1.922] | [1.750, 1.924] | [1.850, 1.929] | 1.950 | [3.726, 3.931] | [3.900, 3.941] | [5.743, 5.879] |

- The function is flat until the constraint becomes active at Δ ≈ 1.64.
- It then rises steeply before Δ = 2 and jumps at 2 (minimisers switch to gaps near 4) and at 4 (gaps near 6).
- The levels, relative to C_{Z,32} = 0.5202, are 0.605, 0.829 and 0.892. These match the dilated-Dirichlet levels
  (2m−1)/(2m) = 1/2, 3/4, 5/6 (Theorem 2), approached from above at finite N.
- **Numerical answer to "the dependence on Δ near 1": none.** The computed constant is locally constant at Δ = 1.

### 6.4 Results: Littlewood case a_j = 1 (`littlewood.py`, 16 starts per N)
Values come from `l1norm_acc`, with error estimates ≤ 6·10^{−6}. The integer and dilation rows use the closed form
(`check_constants.py`). Gaps are saved in `littlewood_N*.json`.

| N | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| L_N(1) (best found) | 1.33354 | 1.46491 | 1.59929 | 1.75078 | 1.89196 | 2.03142 |
| best pure dilation λ_j = g j | 1.40175 (g = 1.788) | 1.57016 (1.773) | 1.73520 (1.764) | 1.89672 (1.788) | 2.05518 (1.800) | 2.21151 (1.814) |
| integer ‖D_N‖_{L¹(T)} | 1.83238 | 2.11317 | 2.39405 | 2.67497 | 2.95589 | 3.23681 |
| real / integer | 0.728 | 0.693 | 0.668 | 0.655 | 0.640 | 0.628 |
| gaps of minimiser | [1.568, 1.828] | [1.588, 1.897] | [1.592, 1.945] | [1.594, 1.941] | [1.595, 1.960] | [1.596, 1.975] |

- Increments per doubling are 0.131, 0.134, 0.151, 0.141, 0.139, against (2/π²) log 2 = 0.1405. For the integers they are
  0.2808, 0.2809, 0.2809, 0.2809, 0.2809, against (4/π²) log 2 = 0.2809.
- L_N(1) − (2/π²) log N = 0.912, 0.903, 0.897, 0.908, 0.909, 0.908 for N = 8, …, 256. So L_N(1) ≈ (2/π²) log N + 0.91: the
  leading term of the upper bound in Theorem 2(c) has the right slope and seems sharp. For comparison,
  ‖D_N‖_1 − (4/π²) log N → 0.989.
- The lower bound L_N(1) ≥ c log N is open.

### 6.5 Uniform minimality (`um.py`)
- min{∫_I |f| : a_1 = 1, Λ 1-separated} ≈ 0.9342, 0.9239, 0.9173, 0.9131, 0.9102 for N = 4, 8, 16, 32, 64. For integers the
  value is 1.
- The minimisers are integer runs with occasional extra gaps ≈ 1.73–1.86, and λ_2 − λ_1 ≈ 1.42–1.45.
- min{∫_I |f| : a_16 = 1}, N = 32: ≈ 0.5400, attained by a dilation with gaps ≈ 1.76–1.88. Compare 1/g ≈ 0.535 for the dilated
  lattice, since (1/g)∫_{−g/2}^{g/2}|P| ≥ (1/g)|P̂(16)|.

## §7. What is missing: the smallest concrete lemmas

**ML1 (two-block lemma) [to prove].** There is an absolute c > 0 such that, for all M, all finite A ⊂ [1, M] ∩ Z and
B ⊂ [M+1, ∞) ∩ Z, all θ ∈ (0,1) and all coefficients,
∫_I |Σ_{n∈A} p_n e_n + e_θ Σ_{n∈B} q_n e_n| ≥ c W(p, q),
where W uses the ranks in A ∪ B.

Why this is the right next target:
- (i) It is the simplest configuration class outside Prop 3. Write λ_j = j + ε_j, with ε non-decreasing. Prop 3 covers a
  constant ε, a lattice coset with an initial offset, and ε_j = (g−1)j + c. ML1 is the first case with two different constant
  values of ε on two long runs. General Λ can have many runs, or ε varying at every step.
- (ii) Nazarov's method provably cannot reach it (Theorem 5).
- (iii) Numerically it holds with the integer constant (§6.2, junction family).
- (iv) By Lemma 6 it reduces to constructing the one-sided duals (S1) and (S2), with spectral constraints dictated by the
  untwisting factors (1+z̄)^θ and (1+z)^θ.

The concrete sub-lemma is (S1):
- **(S1)** For P with spectrum in [1, M] there is Ψ₁ ∈ L^∞(T), ‖Ψ₁‖_∞ ≤ C, spec Ψ₁ ⊂ [−M, ∞), with
  Re ∫ (1+z̄)^θ P Ψ₁ ≥ c Σ_{n∈A} |p_n|/rank(n).
- (S2) is the mirror statement.
- Plain MPS duals fail (§5.a). The difficulty is exactly that (1+z̄)^θ has ℓ¹ mass 1 off the diagonal.

**ML2 (structural).** Prove C(Δ_0) = C(1) for some Δ_0 > 1, which suffices for Q by (F3). Numerically Δ_0 ≈ 1.64. Equivalent
formulation: some "gap-opening" operation maps 1-separated (Λ, a) to (1+η)-separated (Λ', a') without increasing ρ by more than a
bounded factor.
- Dilation does this for arithmetic progressions, at most a factor 2. For general Λ it does not, because ∫ over a longer interval
  is not controlled.
- So ML2 is not easier than Q. It identifies the extremal mechanism, though: dilation of integer runs, never compression to unit
  gaps.

**Expected answer.**
- [conjecture, numerical support §6] P007-Q1 holds.
- Moreover C(Δ) = C(1) on an interval [1, Δ_0] (at least for each fixed N), and C(1) is close to C_Z/2. The ratio is 0.568 at
  N = 128 and decreasing; that the limit is exactly 1/2 is only suggested.

**Smallest missing step for the full problem.** A dual-function construction at Δ = 1 that is **not** of the form
(MPS multiplier) × (window): by Theorems 4–5 no window has the needed diagonal dominance. ML1 is the first test case.
