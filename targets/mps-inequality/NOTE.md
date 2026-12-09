STATUS (2026-12-09 07:32 PT): third round VERIFIED (hostile C + blind C): Theorem G (slowly twisted sets, absolute constant), Theorem H (slowly twisted segments protected), Corollary I (a negative answer needs unboundedly many fast twist changes). N138 PARTIAL (stronger); missing: an L¹ junction estimate at jump ½.
STATUS (2026-12-09 02:36 PT): VERIFIED (hostile + blind), second pass: Nazarov's L¹ inequality at Δ = 1 holds with absolute constants for two-block sets (Theorem A, answers Question 7.1) and for unions of k lattice runs (ρ ≥ 1/(260k); every run protected, Theorem D) (AUDIT.md). N138 PARTIAL; C(1) > 0 open.
# mps-inequality — McGehee–Pigno–Smith inequality for 1-separated real frequencies on an interval of length exactly 1 (P007-Q1)

Status (2026-12-06, constructor A, audit pending): **still open.** No counterexample was found. A joint numerical optimisation
over frequencies and coefficients (N ≤ 128 terms) finds extremal configurations that are tapered dilations of Z, with all gaps in
[1.58, 1.98]. The separation constraint is never active. The best ratio is about 0.57 of the integer optimum and drifts towards
1/2. Proved:
- the optimal constant C(Δ) is non-decreasing and right-continuous at Δ = 1, so "Δ = 1 holds" ⟺ "Nazarov's constants stay
  bounded below as Δ ↓ 1";
- C(Δ) ≤ 2/π² on [1, 2), half of the integer Dirichlet-kernel value 4/π²;
- **Nazarov's diagonal-dominance step is impossible at Δ = 1**, for every fixed window and even for Λ-adapted windows. Two long
  integer blocks with a relative non-integer shift already defeat it.

Smallest missing lemma: the two-block case (§4, C11).

## 1. Source
- F. L. Nazarov, "Some remarks on the Smith–Pigno–McGehee proof of Littlewood's conjecture", Algebra i Analiz 7 (1995), no. 2,
  106–120. English translation: St. Petersburg Math. J. 7 (1996), no. 2, 265–275.
- Text used: archived English draft `data/pdf/arch_smith.tex`, §1 ("Smith-Pinio-McGehee inequality for 'well-separated'
  exponents"), lines 73–93. The proof is at lines 95–276. Catalogue entry `catalog/papers/P007.md` (P007-Q1). Openness block
  `catalog/openness/E1_uncertainty.md` (P007-Q1: STILL OPEN).
- Verbatim (AMS-TeX), draft lines 73–93:
  > It was conjectured by Littlewood that $\dsize{\int_{-1/2}^{1/2}\biggl|\sum_{j=1}^Ne^{2\pi im_jt}\biggr|\,dt\ge c\,\log N}$,
  > where $m_1<m_2<\dots\in\Bbb Z$ are arbitrary different integers. It was proved independently by Koniagin [1] and Smith, Pinio
  > and McGehee [2]. In [2] essentially more general result was obtained:
  > $$\int_{-1/2}^{1/2}\biggl|\sum_{j=1}^Na_je^{2\pi im_jt}\biggr|\,dt\ge c\sum_{j=1}^N\frac {|a_j|}j\qquad (a_j\in\Bbb C)$$
  > We are going to show that the same inequality is true for arbitrary exponential polynomial
  > $\dsize{p(t)=\sum_{j=1}^Na_je^{2\pi i\la_jt}}$ with real exponents $\la_j\in \Bbb R$ satisfying $\la_{j+1}-\la_j\ge 1$ if we
  > replace the integral over $[-1/2,1/2]$ by that over $I=[-\Delta/2,\Delta/2]$ with any $\Delta>1$, the constant $c$ in the
  > right hand part depending on $\Delta$ only (~unfortunately I don't know whether it is possible to take $\Delta=1$~).

## 2. Precise statement
Notation:
- I = [−1/2, 1/2] and e_λ(t) = e^{2πiλt}.
- Λ = (λ_1 < λ_2 < … < λ_N) ⊂ R is **Δ-separated** if λ_{j+1} − λ_j ≥ Δ for all j.
- f_{Λ,a} = Σ_{j=1}^N a_j e_{λ_j}, with a ∈ C^N ∖ {0}.
- W(a) = Σ_{j=1}^N |a_j|/j. The index j is the rank of λ_j in increasing order.
- ρ(Λ, a) = ∫_I |f_{Λ,a}| dt / W(a).

**Q (P007-Q1).** Is there an absolute c > 0 with ∫_I |f_{Λ,a}| ≥ c W(a) for every N, every 1-separated Λ and every a? In other
words, is C(1) > 0?

**Optimal constants.** For Δ ≥ 1 (Nazarov's normalised form, with the length absorbed by scaling):
- C(Δ) := inf over N, 1-separated Λ and a of (1/Δ)∫_{−Δ/2}^{Δ/2} |f_{Λ,a}| / W(a).
- Substituting t = Δs gives (1/Δ)∫_{−Δ/2}^{Δ/2}|f_{Λ,a}(t)|dt = ∫_I |f_{ΔΛ,a}(s)| ds. Hence **C(Δ) = inf{ρ(Λ, a) : Λ
  Δ-separated}**.
- C_N(Δ) is the same infimum with N fixed. C_N(Δ) is non-increasing in N (append a far frequency with coefficient 0), and
  C(Δ) = inf_N C_N(Δ).
- C_Z is the integer case: inf over finite Λ ⊂ Z, which equals the optimal MPS constant on T = R/Z.

**Littlewood version.** L_N(Δ) := inf{∫_I |Σ_{λ∈Λ} e_λ| : Λ Δ-separated, #Λ = N}. Is L_N(1) ≥ c log N?

Ambiguities and the fixed interpretation:
- Weights. The weight 1/j uses the rank from the bottom. Applying the statement to the complex conjugate (frequencies −λ_j)
  gives the weight 1/(N+1−j). So Q is equivalent, up to a factor 2 in c, to the version with weights 1/min(j, N+1−j). The
  two-sided-in-Z version is a different question (Jaming–Saba Question 1) and is not treated here.
- Position. ∫ over any interval of length 1 gives the same infimum: translating t by τ multiplies a_j by e_{λ_j}(τ). The
  draft's "I = [−Δ/2, Δ/2]" with Δ = 1 is our I.
- "Absolute c" means independent of N, Λ and a. For fixed N, C_N(1) > 0 holds trivially (C1).
- Nazarov's "λ_{j+1} − λ_j ≥ 1" is taken as stated. The variant |λ_k − λ_l| ≥ |k − l| in Jaming–Kellay–Saba is the same
  condition.

## 3. Known results
- **K1 (integer case, Δ = 1).** McGehee–Pigno–Smith, Ann. of Math. 113 (1981) 613–618; S. V. Konyagin, Izv. Akad. Nauk SSSR
  Ser. Mat. 45 (1981) 243–265. C_Z > 0.
  - Constants as recorded in the Jaming–Saba survey (arXiv:2311.17714, Thm "Mc Gehee, Pigno, Smith" and the remark after it):
    C_MPS ≤ 4/π² (Dirichlet kernel). Admissible values are 1/96 (survey's proof), 1/30 (refs. [dvl, TB] there) and 1/26
    (Jaming–Kellay–Saba).
  - Littlewood form, via the Stegeman–Yabuta modification (survey, Thm 1.1(ii), Besicovitch-mean form): (4/π³) ln N.
  - The Dirichlet kernel gives ‖D_N‖_{L¹(T)} = (4/π²) log N + O(1). An unrefereed December 2026 preprint (arXiv:2612.03970,
    quoted in the openness block) claims the sharp integer bound (4/π² − o(1)) log N.
- **K2 (Nazarov 1995, draft lines 84–276).** C(Δ) > 0 for every Δ > 1.
  - The proof combines a window φ = (π/2)·(cos πt·1_{|t|<1/2}) ∗ ψ, with ψ smooth and supported in (−δ/2, δ/2), δ = Δ − 1,
    and the MPS multiplier F = Σ_m f_m e^{−εH_m}.
  - The window must satisfy the diagonal dominance (draft lines 109–113):
    Σ_{j≠j0} |φ̂(λ_j − λ_{j0})|/j ≤ (1−η)/j0 for all j0 > J_δ.
  - That inequality comes from |ψ̂(λ)| ≤ 1 − 3η for |λ| > 1 together with the identity Σ_{k≠0} 1/(4k²−1) = 1. This needs δ > 0.
- **K3 (Jaming–Kellay–Saba, arXiv:2303.10919; Jaming–Saba survey, arXiv:2311.17714, Thm 1.1(iii) and Thm "t2").**
  Constants, with weights 1/(k+1), k = 0..N:
  - (1/T)∫_{−T/2}^{T/2}|Σ a_k e_{λ_k}| ≥ (1/122) Σ_{k=1}^N |a_k|/(k+1) for T ≥ 72.
  - For 0 < δ < δ_*: Σ_{k=0}^N |a_k|/(k+1) ≤ c_* δ^{−15/2} ∫_{−(1+δ)/2}^{(1+δ)/2} |Σ a_k e_{λ_k}|. So C(1+δ) ≳ δ^{15/2}. The
    survey says δ^{15/2} can be replaced by δ^{7+η}, and that "the estimate shown here is not optimal".
  - Besicovitch mean (T → ∞), arbitrary distinct real λ: ≥ (1/26) Σ_{k=1}^N |a_k|/(k+1).
  - JKS (lines 264–284): "the question of the validity of this result when T=1 is open."
- **K4 (Ingham; survey §2.2).** For T > 1, Ingham's two-sided L² inequality holds. At T = 1 it fails: the sequence is
  λ_k = k + (1+α)/2 for k ≥ 0 and k + (1−α)/2 for k < 0, with one gap 1+α and all other gaps 1. So **the L² analogue of Q is
  false**.
- **K5 (openness).**
  - Jaming–Kellay–Saba–Wang, arXiv:2409.07093 (2024): "Also its validity for T = 1/γ is an open question".
  - Jaming–Saba survey, Question 2: "Is the condition T>1 necessary in Nazarov's Theorem. If yes, what is the right behaviour of
    the constants." The authors "are tempted to conjecture that T > 1 is requested".

## 4. Case split and sub-questions
- (a) Δ > 1: known (K2, K3).
- (b) Δ = 1:
  - Λ ⊂ Z, or Λ contained in an arithmetic progression of step g ≥ 1: true with constant C_Z/2 (C3).
  - Λ (1+η)-separated: true with C(1+η) (C3).
  - Twists |λ_j − μ_j| ≤ ε/j of such μ, with ε small: true (C3).
- (c) Δ = 1 with long runs of near-unit gaps whose "twists" λ_j − j differ across runs: **open**. Examples are Ingham-type
  junctions, two-block configurations and dyadic twists. This is exactly where Nazarov's method breaks (C4, C5).
  - **Smallest open case (C11):** the two-block configuration Λ = A ∪ (θ + B), with A < B integer sets, both large, θ ∈ (0,1).
- (d) Uniform minimality (the j = 1 term alone): ∫_I |f| ≥ c|a_1|. Open in general; numerically c ≈ 0.91 (C10).
- (e) Littlewood version L_N(1) ≥ c log N: open. Upper bound (2/π²) log N + O(log log N) (C2).
- (f) Δ-dependence (Jaming–Saba Q2): C is non-decreasing with C(1) = lim_{Δ↓1} C(Δ) (C1). Numerically C_N(Δ) is *constant* on
  [1, ≈1.65], with a staircase at Δ = 2, 4, … (C8).

Sub-questions:
- **SQ1.** Is C(Δ_0) = C(1) for some Δ_0 > 1? Numerically yes, with Δ_0 ≈ 1.65. This would give Q via K2.
- **SQ2.** Two-block lemma (C11).
- **SQ3.** Uniform minimality ∫_I|f| ≥ c|a_1|.
- **SQ4.** Is lim C_N(1)/C_{Z,N} = 1/2? Numerically the ratio is 0.57 at N = 128 and decreasing.

## 5. Forbidden and false routes
- **Nazarov's window step at Δ = 1** [proved impossible].
  - No fixed window φ ∈ L¹, supp φ ⊂ I, φ̂(0) = 1 satisfies the weighted diagonal dominance uniformly over 1-separated Λ (C4).
    Continuous windows vanishing at ±1/2 already fail for Λ = Z ∩ [1, N], by Poisson summation: Σ_k (−1)^k φ̂(k) = 0. These
    include cos πt·1_I and every smoothing of it rescaled to fit inside I.
  - Λ-adapted windows with ‖φ‖_∞ ≤ A fail too, already for two long integer blocks with a relative shift θ ∉ Z (C5). The cause:
    in-block dominance forces φ(±1/2) ≠ 0, the resulting jump makes Σ_{k≥1}|φ̂(k+θ)| = ∞, and that contradicts cross-block
    dominance. The last step is a Lindelöf-type argument: a bounded analytic function cannot have a jump in its boundary values.
  - Consequence: any proof must use a dual function that is not of the form (MPS multiplier) × (window with diagonal dominance).
- **L² routes are false at Δ = 1.** Diagonal dominance in unweighted form (row sums < φ̂(0)), via the Schur test, would give an
  Ingham lower bound ∫_I|f|² ≥ c Σ|a_j|², which is false (K4). So no window argument passing through an L² lower bound can work.
- **Kadec-type perturbation from Z in L¹ fails.** Writing e_{j+ε_j} = e_j Σ_k (2πiε_j t)^k/k! needs (ε_j^k)_j to be
  L¹(T)-multipliers. Monotone bounded sequences are not; the Riesz projection is an example. Only twists ε_j = O(1/j) are
  perturbative (C3).
- **Scaling to Δ > 1** works only for (1+η)-separated Λ. The polynomial-loss variant (compare ∫_{I_{1+δ}} with ∫_I using
  ‖f‖_∞ ≤ Σ|a_j|) gives nothing, because δ^{15/2} ≪ δN.
- **The counterexample search along Kadec/Ingham lines is unpromising** [numerical, C7]. Ingham junctions, constant or dyadic
  twists and chirps all give ratios ≥ 0.92 of the integer optimum. The only gain comes from dilation, at most a factor ≈ 1/2.

## 6. Claims ledger
"[proved — §k]" means a full written proof in `constructor_A.md` §k by constructor A. **The hostile audit and blind
reconstruction are pending** (ROLES.md).
- **C1** [proved — §1] Structure of C.
  - C_N(1) > 0 for each N (compactness).
  - C is non-decreasing on [1, ∞).
  - C(1) = lim_{Δ↓1} C(Δ). Hence Q ⟺ inf_{Δ>1} C(Δ) > 0, and any lower bound C(1+δ) ≥ c δ^κ with κ > 0 is not sharp unless Q
    fails.
- **C2** [proved — §2] Dilated Dirichlet kernels.
  - For N ≥ 8, λ_j = (2 − 2/log N) j, a_j = 1:
    ∫_I |f| ≤ (1 − 1/log N)^{−1} [(2/π²) log N + 1.244 + (1/π) log((2/π) log N)].
  - Hence C(Δ) ≤ 2/π² for every Δ ∈ [1, 2), and L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1).
  - More generally C(Δ) ≤ (4/π²)(1 − 1/(2m)) for Δ < 2m.
  - Integer comparison: ‖D_N‖_{L¹(T)} = (4/π²) log N + O(1).
- **C3** [proved — §3] Trivial positive classes at Δ = 1.
  - Λ ⊂ gZ + c with g ≥ 1: ρ ≥ C_Z/2.
  - Λ (1+η)-separated: ρ ≥ C(1+η).
  - |λ_j − μ_j| ≤ ε/j with μ ⊂ Z increasing: ρ ≥ C_Z − πε.
- **C4** [proved — §4] No fixed window.
  - For every φ ∈ L^∞(R) with supp φ ⊂ I and φ̂(0) = 1, there is a 1-separated Λ ∋ 0 with Σ_{λ∈Λ∖0} |φ̂(λ)| ≥ 1.
  - Nazarov's weighted condition fails for every φ, every η > 0 and every J (draft lines 109–113 at δ = 0).
- **C5** [proved — §4] No Λ-adapted window. Fix A < ∞, η > 0, J ∈ N and θ ∈ (0,1).
  - For M ≥ M_0(A, η, J, θ) no φ with ‖φ‖_∞ ≤ A, supp φ ⊂ I, φ̂(0) = 1 satisfies the weighted condition for the 1-separated
    configuration λ_{J+i} = i (1 ≤ i ≤ M), λ_{J+M+i} = M + i + θ (1 ≤ i ≤ M).
  - The qualitative core: for Λ_θ = Z_{≤0} ∪ (θ + Z_{≥1}), sup_{λ0}Σ_{λ≠λ0}|φ̂(λ−λ0)| < 1 is impossible.
- **C6** [proved — §5] Untwisting identity for two blocks.
  - On I, e_θ = (1+z)^θ (1+z̄)^{−θ} with z = e^{2πit}. So (1+z̄)^θ (P + e_θ Q) = (1+z̄)^θ P + (1+z)^θ Q.
  - The two terms have spectra ⊂ (−∞, M] and ⊂ [M+1, ∞) when spec P ⊂ [1, M] and spec Q ⊂ [M+1, ∞).
  - A reformulation only. What it does and does not give is in §5 there.
- **C7** [numerical — §6] Joint search over (Λ, a).
  - Best ρ found: 0.4271, 0.3591, 0.3310, 0.3147, 0.2957, 0.2844, 0.2709, 0.2626 for N = 8, 16, 24, 32, 48, 64, 96, 128.
  - Integer optima: 0.6256, 0.5644, 0.5368, 0.5202, 0.4999, 0.4874, 0.4720, 0.4624.
  - Ratio to integer: 0.683 → 0.568, decreasing roughly like 1/2 + 0.35/log N.
  - Minimisers are symmetric tapered dilations, gaps in [1.58, 1.98]. The smallest gap grows with N: 1.58 at N = 8, 1.665 at
    N = 128. No counterexample.
  - Kadec/Ingham/junction/dyadic/chirp families: ratio ≥ 0.92 of the integer value.
- **C8** [numerical — §6] Δ-profile, N = 32.
  - C_32(Δ) ≤ 0.31474 constant for Δ ∈ [1, 1.64], because the minimiser is 1.641-separated. Further values: 0.31476 (1.65),
    0.3169 (1.75), 0.3255 (1.85), 0.3790 (1.95).
  - Jump at Δ = 2 to 0.43095, constant on [2, 3.9]. Jump at Δ = 4 to 0.4642.
  - Levels relative to the integer optimum: 0.605, 0.829, 0.892. The dilated-Dirichlet heuristic predicts 1/2, 3/4, 5/6
    asymptotically.
- **C9** [numerical — §6] Littlewood case.
  - L_N(1) ≈ 1.3335, 1.4649, 1.5993, 1.7508, 1.8920, 2.0314 for N = 8, …, 256. The increment per doubling is
    ≈ 0.14 ≈ (2/π²) log 2, half the integer increment 0.2809 = (4/π²) log 2. L_N(1) − (2/π²) log N ≈ 0.91 (0.908, 0.909 and
    0.908 at N = 64, 128 and 256).
  - Minimisers are 1.56-separated: the smallest gap is 1.568 at N = 8 and 1.596 at N = 256.
- **C10** [numerical — §6] Uniform minimality.
  - min{∫_I|f| : a_1 = 1} ≈ 0.934, 0.924, 0.917, 0.913, 0.910 for N = 4, 8, 16, 32, 64.
  - min{∫_I|f| : a_16 = 1}, N = 32: ≈ 0.540, attained by a near-dilation with steps ≈ 1.76–1.88. For comparison, a pure
    dilation of step g ∈ [1, 2] gives at least 1/g ≥ 1/2.
- **C11** [to prove] **Two-block lemma (smallest missing lemma).** There is an absolute c > 0 such that for all integers
  M ≥ 1, finite A ⊂ [1, M] ∩ Z, B ⊂ [M+1, ∞) ∩ Z, θ ∈ (0,1), P = Σ_{n∈A} p_n e_n and Q = Σ_{n∈B} q_n e_n:
  ∫_I |P + e_θ Q| ≥ c·W(coefficients of P then Q, ranked in A ∪ B).
  - By C5, Nazarov's scheme cannot prove it.
  - Numerically it holds with the integer constant (C7, junction family).
- **C12** [to prove; numerical support C7, C8] SQ1: C(Δ_0) = C(1) for some Δ_0 > 1, which would imply Q.
- **C13** [failed — §5] Attempts on C11:
  - untwisted MPS duals for the two blocks: cross terms vanish exactly only when the multipliers of both blocks point in
    incompatible directions;
  - Kadec-type expansion;
  - L²/Schur window arguments.

## Ledger updates (coordinator)
- 2026-12-06 06:32 PT — hostile audit (`audit_hostile.md`) + blind reconstruction (`blind_reconstruction.md`): P1, P2 (wording fix), P3 (bounded
  windows) **verified (passed hostile audit and blind reconstruction)**; P4 folklore. Correction: uniform minimality is NOT open — Ingham (1950)
  proves ∫_I|f| ≥ ½ max_j|a_j|; and P1(a) is known in the stronger form C_N(1) ≥ 1/(2H_N) (Ingham 1950). New candidate (hostile auditor):
  C(Δ) ≤ 1/(2π) on [1,2) via Hardy's extremal functions — under check.
