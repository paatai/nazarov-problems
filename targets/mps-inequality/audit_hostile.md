# mps-inequality — hostile audit, with literature duty

Auditor: hostile auditor (fresh agent), 2026-12-06.

Version audited:
- `constructor_A.md` (435 lines, md5 63b59758b9485af8dc00d377fe2a8428): Theorem 1 (P1), Lemmas 2.1–2.2 and Theorem 2 (P2),
  Theorems 4–5 and Remark 4.2 (P3), Proposition 3 (P4); spot checks of §5–§6;
- `NOTE.md` (192 lines, md5 54842e7d8f6f2c7f4a7ebf49ea0cb189), the parts used by A (lines 9–10, K1, §4, SQ3–SQ4, C2, C5, C10);
- `code_A/core.py` (md5 061c0cf9be4109c79434c2b6088f2761), `code_A/check_constants.py` (md5 a61cf89690c751fae26ccd7d059dd853),
  `code_A/littlewood_N64.json`, `code_A/littlewood_N256.json`;
- Nazarov's proof: `data/pdf/arch_smith.tex` lines 95–276.

My independent code is in `/tmp/audit_mps/` and is not part of the repository (described in §7). Nothing in `code_A/` was
modified.

## 0. Verdict

**No error that invalidates a claim. One framing error in P2 (with a better constant available), two errors in NOTE.md.**

| Claim | Verdict | Novelty |
|---|---|---|
| P1 = Thm 1: C_N(1) > 0; C non-decreasing; C(1) = lim_{Δ↓1} C(Δ) | VALID | (a) KNOWN, in explicit form: C_N(1) ≥ 1/(2H_N) by Ingham 1950. (b), (c) elementary (folklore level) |
| P2 = Lemmas 2.1–2.2, Thm 2: C(Δ) ≤ 2/π² on [1,2); L_N(Δ) ≤ (2/π²) log N + (1/π) log log N + O(1) | VALID WITH FIXES (§2.6): "half of the integer value 4/π²" is misleading for C (4/π² is one integer example; C_Z ≤ 1/π), and the same lemma gives C(Δ) ≤ 1/(2π) | NEW AS FAR AS WE CAN TELL (elementary) |
| P3 = Thms 4, 5, Rem. 4.2: Nazarov's diagonal-dominance step is impossible at Δ = 1 | VALID (scope as stated; §3.4) | NEW AS FAR AS WE CAN TELL |
| P4 = Prop 3: lattices, (1+η)-separated sets, O(ε/j) perturbations | VALID | KNOWN / folklore |

Two findings outside P1–P4 matter for the ledger (§5).
- **F1. Uniform minimality at Δ = 1 is a known theorem**, not open (NOTE line 101 §4(d), SQ3, C10). Ingham (1950) proved
  ∫_I |f| ≥ ½ max_j |a_j| for every 1-separated Λ. Hence C_N(1) ≥ 1/(2H_N), and the target question is exactly whether the
  log N loss can be removed.
- **F2. The integer MPS constant satisfies C_Z ≤ 1/π < 4/π²** (Hardy's inequality is the case Λ = {0, …, N−1}). NOTE K1
  ("C_MPS ≤ 4/π²") and NOTE line 9 ("half of the integer Dirichlet-kernel value") should be corrected.

## 1. P1 (Theorem 1): VALID

I re-derived every line.

- **Scaling identity.** Correct: t = Δs; Λ ↦ ΔΛ preserves order, ranks and W(a), and maps 1-separated onto Δ-separated sets.
  So C(Δ) = inf{ρ(Λ, a) : Λ Δ-separated}, the definition used throughout.
- **(b).** Inclusion of admissible classes. Correct.
- **(c), handling of the infimum.** The proof fixes (N, Λ, a) first and uses C(Δ) ≥ c₊ for every Δ > 1. This lower bound is
  uniform in N and Λ by the definition of an infimum. It then lets Δ ↓ 1 in the continuous function
  Δ ↦ (1/Δ)∫_{−Δ/2}^{Δ/2} |f_{Λ,a}| (f is fixed and bounded). Only after that is the infimum over (N, Λ, a) taken. No
  interchange of limits is hidden. Correct.
- **Right-continuity at 1 is genuinely proved.** More generally C is right-continuous at every Δ₀ ≥ 1.
  - In the unscaled form, C(Δ) is an infimum of the continuous functions Δ ↦ (1/Δ)∫_{−Δ/2}^{Δ/2}|f_{Λ,a}|/W(a), so it is upper
    semicontinuous.
  - An upper semicontinuous non-decreasing function is right-continuous.
  - Left-continuity is not claimed and need not hold (A's §6.3 shows jumps at Δ = 2, 4 for N = 32).
- **(a).** Steps 1–6 are correct. Points checked:
  - |a_j| ≤ j W(a) ≤ N gives compactness, and W(a*) = 1 by continuity.
  - The splitting into runs (gaps with finite or infinite limits) is well defined after passing to a subsequence. Inside a run the
    limits ℓ_j are 1-separated, hence distinct.
  - g^n_c → g_c uniformly on I, and g_{c0} ≢ 0 on I (entire function; Bohr means).
  - Riemann–Lebesgue applies to the fixed L¹ function g_c ψ with |μ^n_c − μ^n_{c0}| → ∞. The error from g^n_c − g_c is uniformly
    o(1).
- **Remarks after the proof.** C_N(Δ) is non-increasing in N, and the Littlewood analogue holds. Both correct (for (c) of the
  Littlewood analogue, the normaliser log(N+1) is the same on both sides because Λ is fixed).

**Novelty.**
- (a) is KNOWN in a stronger, explicit form. Ingham's L¹ inequality at the critical length gives ∫_I |f| ≥ ½ max_j|a_j| for
  1-separated Λ (§5.1). Since W(a) ≤ H_N max_j|a_j|, this gives **C_N(1) ≥ 1/(2H_N) ≥ 1/(2(1 + log N))**. The compactness
  proof is correct but unnecessary.
- (b) is trivial. The survey (arXiv:2311.17714) remarks that the result for some T₀ gives it for all T ≥ T₀.
- (c) is elementary. We did not find it stated explicitly; the survey's Question 2 ("what is the right behaviour of the constants")
  implicitly assumes it. Folklore level.
- Suggested addition (optional): state the explicit bound in (a) and cite Ingham (1950).

## 2. P2 (Lemmas 2.1, 2.2, Theorem 2): VALID WITH FIXES

### 2.1 Proofs

- **Lemma 2.1.** Correct. The substitution s = gt gives 2m − 2 full periods, and the two end pieces of length 1 − ε are
  reassembled by periodicity, which needs ε ≤ 1/2 (assumed). The proof uses only 1-periodicity of D_N, so the identity holds for
  every 1-periodic integrable P (used in §2.4). Checked against direct integration in t: agreement to 20 digits (mpmath,
  N = 8, 16: 1.77362911950641291672 and 1.78882276141102026691) and to all 6 printed digits in float64 for N ≤ 4096.
- **Lemma 2.2.** Correct.
  - (i) |sin πNs| ≤ N sin πs.
  - (ii) r(s) = 1/sin πs − 1/(πs) is increasing on (0, 1/2]. This is equivalent to (sin x/x)² ≥ cos x on (0, π/2], which follows
    from sin x/x ≥ (cos x)^{1/3}. Also checked on a grid of 2·10⁶ points. So 0 ≤ r ≤ r(1/2) = 1 − 2/π.
  - (iii) [kπ, (k+1)π], k = 1, …, ⌈N/2⌉ − 1, cover [π, πN/2], and each contributes ≤ 2/(kπ). Then H_n ≤ 1 + log n with
    n = ⌈N/2⌉ − 1 ≤ N/2.
  - κ₀ = 2.4877430 (mpmath).
- **Theorem 2.** Correct.
  - Step 1: |D_N(s)| ≤ 1/sin π|s| and ∫_ε^{1/2} ds/sin πs = (1/π) log cot(πε/2) ≤ (1/π) log(2/(πε)).
  - Step 2 uses W = H_N > log N; the constant 1.244 is κ₀/2 = 1.24387.
  - Steps 3–5: λ_j = (2m − 2ε)j is Δ-separated once 2m − 2ε ≥ Δ. Correct.

### 2.2 Independent numerics (Littlewood example λ_j = g j, g = 2 − 2/log N, a_j = 1)

Rows N = 8, 16, 32, first two columns: mpmath (40-digit arithmetic, integration between consecutive zeros), quoted to 10
digits. Other entries: float64 Gauss–Legendre on panels between consecutive zeros, quoted to 6 digits (they agree with the
mpmath values to all printed digits where both were computed).

| N | L_N = ‖D_N‖_{L¹(T)} | ∫_I \|f\| | Thm 2(a) bound for ∫_I \|f\| | ρ = ∫_I\|f\|/H_N | Thm 2(a) bound for ρ |
|---|---|---|---|---|---|
| 8 | 1.8323840768 | 1.7736291195 | 3.379966 | 0.652584 | 1.625539 |
| 16 | 2.1131659711 | 1.7888227614 | 3.107300 | 0.529123 | 1.120794 |
| 32 | 2.3940528382 | 1.8911108251 | 3.089514 | 0.465964 | 0.891497 |
| 64 | 2.674966 | 2.008684 | 3.155239 | 0.423426 | 0.758715 |
| 256 | 3.236807 | 2.280135 | 3.378288 | 0.372307 | 0.609258 |
| 1024 | 3.798651 | 2.566803 | 3.647187 | 0.341822 | 0.526200 |
| 4096 | 4.360495 | 2.859365 | 3.932783 | 0.321454 | 0.472835 |
| 2¹⁴ | 4.922339 | 3.153353 | 4.225379 | 0.306707 | 0.435439 |
| 2¹⁶ | 5.484183 | 3.447667 | 4.521037 | 0.295491 | 0.407668 |
| 2¹⁸ | 6.046027 | 3.741771 | 4.817953 | 0.286641 | 0.386169 |
| 2²⁰ | 6.607871 | 4.035442 | 5.115241 | 0.279460 | 0.368997 |

- L_N − (4/π²) log N = 0.98962 (N = 8), 0.989431 (N ≥ 256): the classical constant. Lemma 2.2's bound (κ₀ = 2.488) holds with
  a large margin.
- Every inequality of Theorem 2(a) holds. They are loose: at N = 2²⁰ the true ρ is 0.2795 against the bound 0.3690.
  ρ approaches 2/π² = 0.2026 only at the rate (log log N)/log N.
- A's `check_constants.txt` agrees with this table.

### 2.3 Fix 1 (framing): "half the integer Dirichlet-kernel value 4/π²" is misleading as a statement about constants

The phrase is arithmetically true (2/π² = ½·4/π², and 4/π² is the Dirichlet kernel's ratio). What is compared, however, is one
integer example with its dilation, not the real constant with the integer constant.


- **4/π² is the MPS ratio of one integer example** (D_N with a_j = 1), **not the integer MPS constant C_Z.** In fact
  **C_Z ≤ 1/π = 0.3183 < 4/π² = 0.4053.**
  - For Λ = {0, 1, …, N−1} the rank of n is n + 1. So the MPS inequality for this Λ is exactly Hardy's inequality
    Σ_{n≥0} |P̂(n)|/(n+1) ≤ π ‖P‖_{H¹}, whose constant π is sharp (inequality: Duren, *Theory of H^p Spaces*, 1970, p. 48).
  - Extremal family: F_ε(z) = (1−z)^{ε−1}, with c_n = binom(n−ε, n) ≥ 0. Then W(F_ε) = ∫_0^1 (1−x)^{ε−1} dx = 1/ε and
    ‖F_ε‖_{L¹(T)} = ∫_T |2 sin πs|^{ε−1} ds = (2^{ε−1}/√π) Γ(ε/2)/Γ((1+ε)/2) ~ 1/(πε).
  - Values of ε‖F_ε‖_1: 0.468004 (ε = 0.3), 0.364243 (0.1), 0.331707 (0.03), 0.322740 (0.01), 0.318751 (0.001), tending to
    1/π = 0.318310.
  - Finite polynomials: damp by r^n (‖F_ε(r·)‖_1 ≤ ‖F_ε‖_1, by the Poisson integral) and truncate (the Taylor series of F_ε(r·)
    converges uniformly); W changes by o(1) as r ↑ 1.
- **Explicit finite certificate.** Take N = 2¹⁴ and P = Σ_{n<N} binom(n − 0.02, n)(1 − 4/N)ⁿ zⁿ. Then ‖P‖_1/W = 0.40098
  (trapezoid rule on 8N and 16N points agree to 5 digits), which is below 4/π² = 0.405285. The same family gives 0.37435 at
  N = 2²⁰. The coefficients are positive and strictly decreasing, so by Eneström–Kakeya P has no zeros in |z| ≤ 1; |P| is
  real-analytic on T and the trapezoid rule converges geometrically.
- Consequently "C(Δ) ≤ 2/π² = ½·(4/π²)" is not half of the integer constant. As a bound on C it is weaker than what the same
  lemma gives (§2.4).
- **For the Littlewood quantity (a_j = 1) the comparison "half of (4/π²) log N" is correct.** There the integer comparison
  object is ‖D_N‖_1 = (4/π²) log N + 0.9894 + o(1). If the unrefereed December 2026 preprint quoted in NOTE K1 is right, this is
  also the integer minimum to leading order.

### 2.4 Fix 2 (the constant): Lemma 2.1 applied to Hardy extremals gives C(Δ) ≤ 1/(2π) on [1, 2)

By §2.1, for every polynomial P = Σ_{n=0}^{N−1} c_n zⁿ and g = 2m − 2ε′ (0 < ε′ ≤ 1/2), the real set λ_j = g(j−1) is
g-separated and

∫_I |P(e^{2πigt})| dt = (1/g) [ (2m−1) ‖P‖_1 + ∫_{ε′≤|s|≤1/2} |P(e^{2πis})| ds ].

Apply this to truncations of F_ε(rz) with r ↑ 1.
- ‖·‖_1 → ‖F_ε‖_1 ~ 1/(πε) and W → 1/ε.
- The tail stays bounded: |F_ε(e^{2πis})| = |2 sin πs|^{ε−1} ≤ (2 sin πε′)^{ε−1} on ε′ ≤ |s| ≤ 1/2.
- Letting ε → 0: C(Δ) ≤ (2m−1)/(gπ) for every g ∈ [Δ, 2m). Hence

**C(Δ) ≤ (1 − 1/(2m))/π for 1 ≤ Δ < 2m; in particular C(Δ) ≤ 1/(2π) = 0.15915 on [1, 2)**, against A's 2/π² = 0.20264
(and (4/π²)(1 − 1/(2m)) in general).

Exact limit values R(ε, g) = ε [ (2m−1)‖F_ε‖_1 + ∫_{1−g/2≤|s|≤1/2} |F_ε| ] / g with m = 1. ‖F_ε‖_1 is the closed form
(cross-checked at ε = 0.1 by quadrature after the substitution s = u^{1/ε}: 15 digits); the tail is a smooth bounded integrand
(plain quadrature). Each value is an upper bound for C(Δ) for every Δ ≤ g.

| (ε, g) | (0.1, 1.9) | (0.05, 1.9) | (0.03, 1.95) | (0.01, 1.96) | (0.01, 1.98) | (10⁻³, 1.99) | (10⁻⁴, 1.999) | (10⁻⁵, 1.9999) |
|---|---|---|---|---|---|---|---|---|
| R(ε, g) | 0.23417 | 0.20063 | 0.18579 | 0.17026 | 0.16963 | 0.16095 | 0.15937 | 0.15918 |

So C(Δ) < 2/π² already for Δ ≤ 1.9, and C(Δ) ≤ 0.1703 for Δ ≤ 1.96.

Finite-N illustration, comparing the same family with A's numerical optima (A §6.2):
- **Integer, undilated:** 0.63910, 0.57922, 0.53611, 0.50429, 0.48018 for N = 8, 16, 32, 64, 128. These are above A's integer
  SOCP optima 0.6256, 0.5644, 0.5202, 0.4874, 0.4624.
- **Dilated** (ε = 0.02, best g on a grid, g = 1.78, 1.78, 1.76, 1.76, 1.80; direct integration in t): 0.50016, 0.44186,
  0.40043, 0.36716, 0.34220 for the same N. These are above A's joint real optima 0.4271, 0.3591, 0.3147, 0.2844, 0.2626.
- No inconsistency with A's numerics. At N = 2²⁰ the dilated family gives 0.23558, against 0.2795 for Theorem 2's dilated
  Dirichlet kernel.

Remark for SQ4 (lim C_N(1)/C_{Z,N} = 1/2?). Dilation divides the ratio of an integer example by ≈ 2 only when the L¹ mass of
|P| concentrates near s = 0: the tail term is then negligible. So C(Δ) ≤ C_Z/2 on [1, 2) would follow if C_Z is approached by
concentrating polynomials. We did not try to prove this.

### 2.5 The Littlewood part (Theorem 2(c))

- Correct as stated.
- **Optional sharpening.** On the tail, |sin πNs| has mean value 2/π against the monotone weight 1/sin πs. This gives
  ∫_{ε≤|s|≤1/2} |D_N| = (4/π²) log cot(πε/2) + O(log N/N) for ε = 1/log N, and hence
  L_N(Δ) ≤ (2/π²) log N + (2/π²) log log N + O(1). The stated (1/π) log log N is valid but not sharp.
- Numerically the best pure dilation exceeds (2/π²) log N by 1.0879, 1.1388, 1.1782, 1.2108 at N = 2⁸, 2¹², 2¹⁶, 2²⁰ (optimal
  g = 1.8139, 1.8552, 1.8814, 1.8989). This is consistent with the sharpened bound.
- A's Littlewood optima recomputed from the stored gaps: N = 64 gives 1.750778 (stored 1.75078039); N = 256 gives 2.0314146
  (stored 2.03141889). The gaps lie in [1.596, 1.975], as stated.
- Wording: "the real and integer Littlewood constants at Δ ∈ [1, 2) differ by a factor 2" (A §2, "Comparison with integers")
  should read "the real constant is at most half the integer one". Only an upper bound for the real constant is proved.

### 2.6 Fixes required (all minor, fully specified)

1. Replace "half of the integer Dirichlet-kernel value 4/π²" (NOTE line 9, and any summary of Thm 2(b) in these terms) by:
   "4/π² is the MPS ratio of the integer Dirichlet kernel; the integer constant satisfies C_Z ≤ 1/π (Hardy's inequality, sharp
   constant π)". A's own text in §2 ("The Dirichlet kernel gives ρ(Z ∩ [1,N], 1) = L_N/H_N → 4/π²") is literally correct.
2. Add to Theorem 2(b): "C(Δ) ≤ 1/(2π) on [1, 2), and C(Δ) ≤ (1 − 1/(2m))/π for Δ < 2m". Proof: §2.4 (Lemma 2.1 holds
   verbatim for every 1-periodic P; apply it to Hardy extremals). Keep the Dirichlet-kernel construction for L_N(Δ).
3. NOTE K1: "C_MPS ≤ 4/π² (Dirichlet kernel)" → "C_MPS ≤ 1/π (Hardy's inequality; the Dirichlet kernel gives 4/π²)".
4. (Optional) log log coefficient 2/π² in Thm 2(c); "differ by a factor 2" → "at most half".

**Novelty.**
- NEW AS FAR AS WE CAN TELL as explicit upper bounds for C(Δ) and L_N(Δ) with real frequencies near Δ = 1. None appear in
  arXiv:2303.10919, arXiv:2409.07093, the survey arXiv:2311.17714, C. Saba's thesis, or their citing works (§6). Elementary.
- Closely related classical fact: the same dilation (applied to the Fejér kernel) shows that Ingham's critical-length constant ½
  (§5.1) is sharp. The literature reports that Ingham proved this sharpness; we could not access his 1950 paper to see his example.

## 3. P3 (Theorems 4, 5; Remark 4.2): VALID

### 3.1 What "Nazarov's step" is (arch_smith.tex)

- Lines 96–98: indices are shifted to J_δ + 1, …, J_δ + N.
- Lines 100–108: the window φ = (π/2) η∗ψ, with η = cos(πt)·1_{(−1/2,1/2)} and ψ smooth (implicitly ≥ 0), supported in
  (−δ/2, δ/2), ∫ψ = 1. Line 105 has a typo, "φ = (π/2)φ∗ψ", which should be η∗ψ. Then φ̂(λ) = cos(πλ) ψ̂(λ)/(1−4λ²).
- Lines 109–113: the diagonal-dominance condition Σ_{j≠j0} |φ̂(λ_j − λ_{j0})|/j ≤ (1−η)/j0 for every j0 > J_δ.
- Lines 115–152: its proof. **Δ > 1 enters exactly through sup_{|λ|≥1} |ψ̂(λ)| ≤ 1 − 3η**, which needs δ = Δ − 1 > 0.
  - At δ = 0 the window degenerates to (π/2)cos(πt)1_I. Then |φ̂(k)| = 1/(4k²−1) and Σ_{k≠0} = 1 exactly, so the condition holds
    on Z only with η = 0.
  - Theorem 4 shows that this is not an artefact of the particular window.
- Lines 165–170: the condition's only use is |R_{j0}| ≤ Σ_{j≠j0} |φ̂(λ_j − λ_{j0})|/j for arbitrary unimodular b_j.
- Lines 256–273: with b_j = conj(sign a_j), the final constant is proportional to η/((J_δ+1)‖φ‖_∞). A's Remark 5.1 is
  correct: εη/(3‖φ‖_∞) before re-indexing, and 2εη/(3π) for ‖φ‖_∞ ≤ π/2.

A's (N_η) is exactly lines 109–113 together with 169–170, with J = J_δ. A's statement that the other ingredients (MPS
multipliers, the Salem/Bessel bound, J₂″) survive at Δ = 1 is not needed for P3 and was not audited in detail; the obstruction
concerns (N_η) only.

### 3.2 Theorem 4 and Remark 4.2

- **Lemma 4.1.** Correct.
- **Cases A and B1.** Correct.
- **Case B2.** Correct.
  - G_0 is continuous and φ = G_0 a.e. on I, so φ has the essential limit v at both ends.
  - g_{1/2} has the one-sided limits −iv and iv at 1/2. So it is not a.e. equal to a continuous function, and
    Σ_k |φ̂(k + 1/2)| = ∞.
  - {0} ∪ (1/2 + Z∖{−1, 0}) is 1-separated.
- **(ii), arithmetic.**
  - Cases A and B1: (1 − η/2)/(j0 + K) > (1 − η)/j0 ⟺ j0η/2 > (1 − η)K, which is guaranteed by j0 > 2K/η.
  - Case B2: 2/(j0 + K) ≥ 1/j0 ⟺ j0 ≥ K, true for j0 = J + K + 1.
- **Remark 4.2.** Correct. The Schur test takes row sums from Λ and column sums from −Λ. The conclusion is an L² Ingham bound at
  T = 1, which contradicts Ingham's counterexample (F4).

### 3.3 Theorem 5

- **(i), steps 1–5.** Correct. Points checked:
  - (a) gives Σ|φ̂(k)| < ∞, hence the endpoint limit v with |v| ≥ 1 − Σ_{k≠0}|φ̂(k)| > 0.
  - The jump of g_θ is −2iv sin πθ ≠ 0 for θ ∈ (0, 1).
  - h = g_θ − U is bounded with ĥ(k) = 0 for k ≥ 1. So h̄ is the boundary function of a bounded analytic function (F6).
  - A bounded analytic function cannot have boundary values with two different one-sided essential limits at a point. The
    ray-limit argument (Poisson integral of the two-step function, Vitali, then w·Lim′(w) = 0 by scale invariance) is a correct
    proof of this Lindelöf-type fact.
- **(ii).** Correct.
- **(iii).** Correct.
  - Weak-* compactness in L^∞(I) gives pointwise convergence φ̂_n → φ̂ and φ̂(0) = 1.
  - In-block estimate at j0 = J + ⌈M_n/2⌉: Σ_{k≠0} |φ̂(k)| ≤ 1 − η.
  - Cross-block estimate at j0 = J + M_n (1/j ≥ 1/(2j0) because j ≤ j0 + K ≤ 2j0): Σ_{k≥1} |φ̂(k + θ)| ≤ 2.
  - Together these contradict (i).

### 3.4 Scope (what is and is not proved)

- **Proved.** No choice of (φ, η, J) with sup ‖φ‖_∞ < ∞, η > 0 fixed and J fixed makes the absolute-value condition (N_η) hold
  uniformly.
  - For fixed windows this holds over all 1-separated Λ (Thm 4).
  - For Λ-adapted windows it holds already on the two-block family (Thm 5(iii)).
  - The final constant is proportional to η/((J+1)‖φ‖_∞) (Remark 5.1). So letting ‖φ‖_∞ → ∞, η → 0 or J → ∞ with N would destroy
    the uniform constant anyway. The theorems therefore cover exactly "Nazarov's window step with a uniform constant".
- **Not covered (and not claimed).** Schemes that exploit cancellation in R_{j0} for the specific signs b_j; different windows
  for different dyadic blocks f_m; weights other than 1/j; dual functions not of the form (multiplier) × (window).
- **Wording.** NOTE line 10, "even for Λ-adapted windows", should add "with bounded sup-norm, on two-block configurations". The
  ledger entry C5 and A's Theorem 5 already say this.
- **Non-quantitative M₀.** The obstruction is asymptotic, and M₀ in Thm 5(iii) is not quantified.
  - Numerical check (auditor's SOCP). Windows are complex step functions on n = 8(λ_max − λ_min + 2) equal cells of I.
    Restricting to step functions can only overestimate the true minimum.
  - Quantity: the minimal s := max_{j0} j0 Σ_{j≠j0} |φ̂(λ_j − λ_{j0})|/j over windows with ‖φ‖_∞ ≤ A, supp φ ⊂ I, φ̂(0) = 1. Family:
    two blocks, θ = 1/2, J = 0. (N_η) ⟺ s ≤ 1 − η.

| M (block length) | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|
| min s, A = 2 | 0.4633 | 0.5968 | 0.7054 | 0.7884 | 0.8508 |
| min s, A = 8 | 0.3960 | 0.5573 | 0.6825 | 0.7729 | 0.8367 |

  - min s increases towards 1: for A = 2, 1 − s shrinks by a factor 0.75, 0.73, 0.72, 0.70 per doubling of M. Raising the
    sup-norm bound from 2 to 8 helps little (0.8367 against 0.8508 at M = 128). This is consistent with Thm 5(iii).
  - Every minimiser has |φ| = A at both endpoints, the mechanism of A's Remark 5.2.
  - So for moderate block lengths the step works (η ≈ 0.15 at M = 128, A = 2), and the failure needs long blocks. This does not
    affect the theorem.

**Novelty.** NEW AS FAR AS WE CAN TELL. The literature only records that Nazarov's proof needs T > 1:
- the survey arXiv:2311.17714, §5 Question 2: "as observed by Nazarov, his proof requires this";
- arXiv:2303.10919 and C. Saba's thesis: the problem "is still open for T = 1"; the thesis adds that it is unclear whether
  Ingham's L² counterexample applies.

No analysis of the diagonal-dominance step at T = 1 was found.

## 4. P4 (Proposition 3): VALID

- **(a).** Correct. Ranks are preserved (g > 0). An interval of length g contains ⌊g⌋ full periods, and ⌊g⌋/g ≥ 1/2 for g ≥ 1.
- **(b).** The definition of C(1+η), plus Nazarov's theorem.
- **(c).** Correct: |e^{2πixt} − 1| = 2|sin πxt| ≤ π|x| for |t| ≤ 1/2; then apply MPS, or (a).
  - One implicit point is worth a sentence: W(a) uses the ranks of Λ.
  - These equal the ranks of μ when ε < 1/2, since then λ_{j+1} − λ_j ≥ 1 − 2ε > 0.
  - For ε ≥ 1/2 both bounds are vacuous, since C_Z ≤ 1/π < π/2.
- **Novelty.** KNOWN / folklore: immediate from MPS by periodicity, from Nazarov's theorem by scaling, and a one-line
  perturbation.

## 5. Findings outside P1–P4 (for the coordinator)

### 5.1 F1: uniform minimality at Δ = 1 is known

NOTE §4(d) (line 101), SQ3 (line 109) and C10 (line 178) call "∫_I |f| ≥ c|a_1|" open. It is a theorem.

- **Ingham.** A. E. Ingham, "A further note on trigonometrical inequalities", Proc. Cambridge Philos. Soc. 46 (1950), 535–537.
  If λ_{k+1} − λ_k ≥ γ and T = 1/γ, then max_k |a_k| ≤ (2/T)∫_{−T/2}^{T/2} |Σ a_k e^{2πiλ_k t}| dt. In our normalisation:
  **∫_I |f| ≥ ½ max_j |a_j| for every 1-separated Λ**, and every j, not only j = 1.
- **Mordell.** L. J. Mordell, "On Ingham's trigonometric inequality", Illinois J. Math. 1 (1957), 214–216, improves this.
- **Recent statement.** The result is stated as Theorem 1.4 in arXiv:2409.07093 (Jaming–Kellay–Saba–Wang), with A₁ = 1/2 at
  T = 1/γ.

Consequences:
- C_N(1) ≥ 1/(2H_N). The target question is exactly whether the log N loss can be removed.
- The C10 numerics (≈ 0.91 for a_1; ≈ 0.54 for a_16 at N = 32) are consistent with this bound.
- NOTE §4(d), SQ3 and C10, and A §6.5, should cite this.

### 5.2 F2: the reference value 4/π²

- NOTE K1 (line 66) lists "C_MPS ≤ 4/π² (Dirichlet kernel)". This is true but not the elementary optimum: **C_MPS ≤ 1/π** by
  Hardy's inequality (§2.3).
- A short note found online ("The non-periodic Littlewood conjecture", undated, unrefereed) says that the best constant in
  Σ|a_k|/k ≤ C ∫|f| "being C = π²/4 … is still conjectured". This is false for the same reason: C ≥ π.

### 5.3 OpenAlex limitation

OpenAlex does not index Nazarov's 1995 paper: the author's OpenAlex record has no 1995 work. So a "cites:" search was
impossible. Citing works of three papers that cite it were used as proxies (§6).

## 6. Literature search record

- **arXiv API, 15 queries.** Abstract and title searches combining Littlewood, McGehee–Pigno, Nazarov, Ingham,
  Hudson–Leckband, non-harmonic/nonharmonic, "real frequencies", non-integer, Besicovitch, "Dirichlet kernel", L1.
  - Relevant hits: 2311.17714 (Jaming–Saba survey), 2303.10919 (Jaming–Kellay–Saba), 2409.07093 (Jaming–Kellay–Saba–Wang).
  - Checked and irrelevant: 1002.2808 (flat trigonometric sums), 2610.14981 (Kahane's conjecture in the Wiener algebra),
    1110.2014 and 2003.01561 (integer Littlewood), 2602.16482 (Bloom–Green, inverse Littlewood for integers; improves the lower
    constant only). The other hits are off-topic.
- **OpenAlex citing works.** Jaming–Kellay–Saba (W4385636233): 9. Survey (W4399577380): 12. Jaming–Kellay–Saba–Wang
  (W4409415142): 3. Hudson–Leckband (W2019617219): no citing-work list returned.
  - None gives upper bounds for C(Δ) or L_N(Δ), dilation examples, or an analysis of T = 1.
- **Web.**
  - The survey (Adv. Pure Appl. Math. 15 (2024), no. 3, 12–76).
  - C. Saba's thesis (HAL tel-04646599, 2024).
  - A 2024 conference abstract by Ph. Jaming: "It is unknown if the condition T > 1 is necessary".
  - The short note of §5.2.
  - All state that T = 1 is open; none contains a P2- or P3-type result.
- **Konyagin; Nazarov's later work.** Nothing found on real frequencies at T = 1.
- **Not accessed.** The full texts of Ingham (1950) and Mordell (1957) are paywalled. Their content is taken from
  arXiv:2409.07093, Thm 1.4, and the survey.

## 7. Auditor's numerics (scratch code in /tmp/audit_mps, not in the repository)

- `dirichlet_check.py`: L_N and the dilated integrals.
  - Float64 Gauss–Legendre on panels between consecutive zeros, N = 8 … 2²⁰.
  - mpmath (40-digit arithmetic) for N = 8, 16, 32.
  - Lemma 2.1 checked against direct integration in t (float64 for N ≤ 4096; mpmath for N = 8, 16).
- `hardy_limit.py`: closed form for ε‖F_ε‖_1 (cross-checked by the substitution s = u^{1/ε}) and R(ε, g).
- `hardy_check.py`, `hardy_cert.py`: finite-N Hardy polynomials, by FFT trapezoid. Integer ratios agree on 8N and 16N points
  to 5 digits; dilated ratios at small N were also integrated directly in t (§2.4 quotes the direct values).
- `window_socp.py`: the window SOCP of §3.4 (cvxpy with the CLARABEL solver, 2 threads).
- **Spot checks of A's files.** `code_A/check_constants.txt` agrees with §2.2. `littlewood_N64.json` and `littlewood_N256.json`
  recomputed (§2.5). A's integer and real optima (§6.2) are below every explicit family value computed here, so there is no
  inconsistency.
