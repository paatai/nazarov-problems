# Blind reconstruction C — mps-inequality (N138), third pass

**Level reached: 1**

Role: blind reconstructor, level 1 (statements only). Read: `targets/ROLES.md`, `targets/mps-inequality/blind_statements_C.md`,
`targets/mps-inequality/AUDIT.md` (first and second pass), `paper/mps-inequality/main.tex` (version 2). Not read: `constructor_C.md`,
`audit_hostile_C.md`, `code_C/`. No literature download was needed. Scripts and text outputs: `code_blind_C/`. Logarithms are natural.

## Verdicts

| | verdict | constant obtained here | constant claimed |
|---|---|---|---|
| R1 | **[proved]** | c_G(10⁻³) ≥ 1/66.46, c_G(5·10⁻³) ≥ 1/105.81 | 1/166.9, 1/687 |
| R2 | **[proved]** | C_H(10⁻³) ≤ 272.68 (C_H(5·10⁻³) ≤ 335.09) | 583.7 |
| R3 | **[proved]** (from R2) | W(a) ≤ (b+1)·C_H(κ)·∫_I\|f\|, e.g. (b+1)·272.68 for κ = 10⁻³ | (b+1)·583.7 |

- The constants obtained here are better than the claimed ones, so the claims hold with their exact constants.
- "κ small": the argument works for every 0 ≤ κ < κ₀ = 0.0336, with explicit formulas (5.1) and (5.2) for c_G(κ) and C_H(κ) (table in §5.4).
  As κ → 0, C_H(κ) → 260.07, the constant of Theorem D, and 1/c_G(κ) → 55.63.
- No extra hypothesis, except a formality in the "consequently" part of R3: it needs a ≠ 0. For a = 0 the hypothesis ∫|f| ≤ ρW(a) holds
  trivially and the conclusion can fail.
- I did not read the constructor's proof, so I cannot say where its extra loss comes from. The comparison is left to the coordinator.

**Idea.** Build the dual function of the paper's Proposition 6.7 directly from the twisted segment: dyadic pieces f_j with the true
(non-integer) frequencies, MPS factors g_j and the endpoint cutoffs φ_j. Twisting changes three things.
1. The L² norms of the pieces grow by at most the factor A = 2^{πκ/2} (Lemma 2.2).
2. The off-diagonal pairings sinc(γ − γ′) inside Γ no longer vanish.
3. The pairing of a lower dyadic piece with a higher coefficient no longer vanishes. For a lattice run it vanishes because the spectrum
   is one-sided. Here, by Lemma 6.3, it equals (sin π(γ−γ′)/π)∫₀¹ r^{γ−γ′−1}(g_jφ_j)(−r) dr, and |sin π(γ−γ′)| ≤ πκ log(R(γ)/R(γ′)) by
   hypothesis.

Without cutoffs the terms of type 3 add up to about κ(log R(γ))²/(2R(γ)). This is not O(1/R(γ)), so it would destroy the uniformity
in N; numerically the growth is visible (§6). With the cutoffs of the paper, the factor (1−r)/(1−r+δ_j) at z = −r reduces them to
≤ κ(2 log²(1/ε) + O(log 1/ε))/R(γ) (Lemma 4.1). The sup bound, the leakage to frequencies outside the segment and the absorption by
Ingham's inequality carry over from the proof of Theorem D.

---

## 0. Notation

- I = [−½, ½], identified with 𝕋 = ℝ/ℤ; e_x(t) = e^{2πixt}; ‖x‖ = dist(x, ℤ); ‖F‖₂ is the L²(I) norm.
- sinc(x) := ∫_I e_x = sin(πx)/(πx), with sinc(0) = 1. Since |sin πx| = sin(π‖x‖) ≤ π‖x‖, for x ≠ 0 we have
  |sinc x| ≤ min{1/(π|x|), ‖x‖/|x|}.
- k_M := (1 − 2^{−1/2})^{−1} = 2 + √2. This is the constant the paper calls κ in Lemma 6.4; I rename it to avoid a clash with the twist κ.
  Also E_η := (1 − e^{−η})^{−1}.
- For 0 < η ≤ 1, 0 < ε ≤ ½ and κ ≥ 0 put

      A := 2^{πκ/2} = e^{πκ(log 2)/2},          β := A·k_M·η + ε/√2,          L_ε := log(1 + ε⁻²),
      S(ε) := 2 + 3 log 2 + π²/12 + (1+ε²)(1+L_ε) + L_ε²/2,                       ρ₀ := 4Aβ + κ S(ε),
      L_up(ε) := (1/π)(ε⁻² + 2 log(1/ε) + 2.47),                                  L_down := 0.8420 + 2k_M β.

- Φ(s, δ) := ∫₀¹ r^{s−1} (1−r)/(1−r+δ) dr for s, δ > 0. It is decreasing in s and in δ, and since (1−r)/(1−r+δ) ≤ min{1, (1−r)/δ},

      Φ(s, δ) ≤ min{ 1/s , 1/(δ s(s+1)) }.                                                    (0.1)

**Hypothesis (H_κ).** Λ is finite and 1-separated, Γ = {γ₁ < … < γ_m} consists of consecutive elements of Λ with ranks
R(γ_i) = ℓ + i, and ‖γ_k − γ_i‖ ≤ κ log((ℓ+k)/(ℓ+i)) for 1 ≤ i < k ≤ m. Equivalently, ‖γ − γ′‖ ≤ κ |log(R(γ)/R(γ′))| for all
γ, γ′ ∈ Γ. R2 assumes (H_κ). R1 is the case Γ = Λ, ℓ = 0, m = N. The ranks are always ranks in Λ.

Dyadic blocks: Γ_j := {γ ∈ Γ : 2^j ≤ R(γ) < 2^{j+1}}, j ≥ 0. Thus #Γ_j ≤ 2^j and 1/R(γ) ≤ 2^{−j} on Γ_j.

## 1. Results used from the paper (version 2, verified in the second pass)

- Ingham's inequality (1.2): max_λ |a_λ| ≤ 2 ∫_I |f| for 1-separated Λ.
- Lemma 6.1 (absorption): if |∫_I e_λT − u_λw_λ| ≤ ρ₀w_λ on Γ and Σ_{λ∈Λ∖Γ}|∫_I e_λT| ≤ L, then
  (1−ρ₀)Σ_Γ|a_λ|w_λ ≤ (‖T‖_∞ + 2L)∫_I|f|.
- Lemma 6.2 (Bessel): for 1-separated μ₁ < … < μ_p and F ∈ L²(I), Σ_k |∫_I F e_{μ_k}| ≤ (2p)^{1/2}‖F‖₂.
- Lemma 6.3 (contour identity): for V ∈ H^∞ and s > 0, ∫_I e_s V = (sin πs/π)∫₀¹ r^{s−1}V(−r)dr. Moreover, if K ≥ 0 is an integer and
  Σ ⊂ [K+1, ∞) is finite and 1-separated, then Σ_{s∈Σ}|∫_I e_sV| ≤ (1/π)∫₀¹ |V(−r)| r^K/(1−r) dr.
- §6.1: for real ψ ∈ L², ψ^♮ := ψ̂(0) + 2Σ_{k≥1}ψ̂(k)e_k satisfies Re ψ^♮ = ψ and ‖ψ^♮‖₂ ≤ √2‖ψ‖₂. If ψ ≥ 0, then exp(−ψ^♮) ∈ H^∞,
  its extension has modulus ≤ 1 in 𝔻, and its modulus on 𝕋 is e^{−ψ}.
- Lemma 6.5 (cutoffs): v_δ(z) = (1+z)/(1+z+δ) satisfies |v_δ| ≤ 1 on the closed disc, ‖v_δ − 1‖₂² ≤ δ/2 and
  v_δ(−r) = (1−r)/(1−r+δ).
- Lemma 6.6 and the computation in the proof of Proposition 6.7(c). With J(K,δ) := ∫₀¹ r^K/(1−r+δ)dr, ranks ℓ+i, and δ_{j(i)} ≥ ε²/(ℓ+i),
  0 < ε ≤ 1, it gives Σ_{i=1}^m J(m−i, δ_{j(i)})/(ℓ+i) ≤ ε⁻² + 2 log(1/ε) + 2.47. This computation uses only the ranks; Γ need not be
  contained in a coset.
- The double-sum bound in the proof of Proposition 6.7(d): (1/π)Σ_{k=1}^{ℓ}Σ_{i≥1} 1/((ℓ+i)(i+k−1)) ≤ (1 + π²/6)/π < 0.8420.

Lemma 6.4 and Proposition 6.7 themselves are stated for Γ ⊂ ℤ. The twisted versions needed here are proved in §3. Where a proof is
identical to the paper's, this is said and the argument is still written out.

## 2. Dyadic blocks of a slowly twisted segment

**Lemma 2.1.** Assume (H_κ) and Γ_j ≠ ∅. Then there are c_j ∈ ℝ, strictly increasing integers n_γ and reals τ_γ (γ ∈ Γ_j) such that
γ = c_j + n_γ + τ_γ and |τ_γ| ≤ (κ log 2)/2.

*Proof.* List Γ_j = {γ^{(1)} < … < γ^{(p)}}, with consecutive ranks x_1 < … < x_p in [2^j, 2^{j+1}). Let d_q ∈ (−½, ½] be the
representative of γ^{(q+1)} − γ^{(q)} modulo 1. Then |d_q| = ‖γ^{(q+1)} − γ^{(q)}‖ ≤ κ log(x_{q+1}/x_q) by (H_κ). Put σ_1 = 0,
σ_{q+1} = σ_q + d_q and n_q := γ^{(q)} − γ^{(1)} − σ_q. Then n_q ∈ ℤ, and n_{q+1} − n_q = (γ^{(q+1)} − γ^{(q)}) − d_q ≥ 1 − ½ > 0, so
the n_q are strictly increasing integers. For q < q′, |σ_{q′} − σ_q| ≤ Σ|d| ≤ κ log(x_{q′}/x_q) ≤ κ log((2^{j+1}−1)/2^j) < κ log 2.
With σ̄ the midpoint of [min σ, max σ], c_j := γ^{(1)} + σ̄ and τ_q := σ_q − σ̄, we get |τ_q| ≤ (κ log 2)/2. ∎

**Lemma 2.2.** Let γ = c + n_γ + τ_γ (γ ∈ G finite) with distinct integers n_γ and |τ_γ| ≤ δ. Then
‖Σ_{γ∈G} b_γ e_{−γ}‖₂ ≤ e^{πδ}(Σ_γ|b_γ|²)^{1/2}.

*Proof.* For t ∈ I, e_{−τ}(t) = Σ_{p≥0}(−2πiτt)^p/p! uniformly. So |Σ_γ b_γ e_{−γ}(t)| = |Σ_{p≥0}((−2πit)^p/p!) P_p(t)| with
P_p := Σ_γ b_γτ_γ^p e_{−n_γ}. Since |2πt| ≤ π on I and the e_{−n} (n ∈ ℤ) are orthonormal in L²(I), we have
‖P_p‖₂ = (Σ|b_γ|²τ_γ^{2p})^{1/2} ≤ δ^p‖b‖₂. Hence the norm is at most Σ_p (π^pδ^p/p!)‖b‖₂ = e^{πδ}‖b‖₂. ∎

**Corollary 2.3.** Under (H_κ), for unimodular u, the piece f_j := Σ_{γ∈Γ_j}(u_γ/R(γ))e_{−γ} satisfies ‖f_j‖_∞ ≤ 1 and ‖f_j‖₂ ≤ A·2^{−j/2}.

*Proof.* ‖f_j‖_∞ ≤ Σ_{Γ_j}1/R(γ) ≤ 2^j·2^{−j} = 1. Apply Lemmas 2.1 and 2.2 with δ = (κ log 2)/2, which gives e^{πδ} = A, and
Σ|b_γ|² ≤ 2^j·2^{−2j} = 2^{−j}. ∎

*Remark (fractional parts in log-rank).* The hypothesis controls only ‖·‖, and the twist may accumulate. For instance
γ_k = n_k + κ log(ℓ+k) drifts by κ log((ℓ+m)/(ℓ+1)), which is unbounded in m and makes all gaps non-integer. Nowhere below is Γ
compared with a single coset. Lemma 2.1 uses only consecutive pairs inside one dyadic block, where the accumulated twist is
< κ log 2 < ½, so the real lift σ of the fractional parts is unambiguous. Across blocks only |sin π(γ−γ′)| ≤ π‖γ−γ′‖ ≤
πκ|log(R(γ)/R(γ′))| is used.

## 3. The twisted dual function

Fix unimodular (u_γ)_{γ∈Γ}, 0 < η ≤ 1 and 0 < ε ≤ ½. Let f_j be as in Corollary 2.3, viewed as bounded measurable functions on
𝕋 = I. They need not be continuous at ±½; only boundedness is used. Define

    h_j := |f_j|^♮,   g_j := exp(−η Σ_{r>j} h_r),   δ_j := ε² 2^{−j},   φ_j := v_{δ_j},   T := Σ_j f_j g_j φ_j      (finite sums).

**Proposition 3.1.** Assume (H_κ). Then:
- (a) g_j ∈ H^∞ and |g_j| ≤ 1 in 𝔻, |g_j| = exp(−η Σ_{r>j}|f_r|) a.e. on 𝕋, and |T| ≤ E_η a.e. on I.
- (b) ‖g_j − 1‖₂ ≤ A k_M η 2^{−j/2} and ‖g_jφ_j − 1‖₂ ≤ β 2^{−j/2}.
- (c) |∫_I e_γ T − u_γ/R(γ)| ≤ ρ₀/R(γ) for every γ ∈ Γ, where ρ₀ = 4Aβ + κS(ε).
- (d) Σ_{μ∈Σ} |∫_I e_μ T| ≤ L_up(ε) for every finite 1-separated Σ ⊂ [γ_m + 1, ∞).
- (e) Σ_{σ∈Σ} |∫_I e_σ T| ≤ L_down for every 1-separated Σ ⊂ (−∞, γ₁ − 1] with at most ℓ elements.

The bounds do not depend on N, m, ℓ, the phases u, the number or position of the frequencies in Σ, or the size of the twist.

*Proof of (a).* As in the paper (§6.1 and Lemma 6.4(i), (iii)); those proofs use only ‖f_r‖_∞ ≤ 1. The function
ψ := ηΣ_{r>j}|f_r| is bounded and ≥ 0, and ψ^♮ = ηΣ_{r>j}h_r, so g_j = exp(−ψ^♮) ∈ H^∞ with |g_j| ≤ 1 in 𝔻 and |g_j| = e^{−ψ} on 𝕋.
Also |φ_j| ≤ 1 on 𝕋 (Lemma 6.5). Put s_j := Σ_{r≥j}|f_r|. Concavity of x ↦ 1 − e^{−ηx} gives x ≤ E_η(1 − e^{−ηx}) on [0,1]. With x = |f_j| ≤ 1,

    |T| ≤ Σ_j |f_j| e^{−ηs_{j+1}} ≤ E_η Σ_j (e^{−ηs_{j+1}} − e^{−ηs_j}) ≤ E_η.

*Proof of (b).* w := ηΣ_{r>j}h_r has Re w ≥ 0, so |1 − e^{−w}| = |w∫₀¹e^{−τw}dτ| ≤ |w|. By §6.1 and Corollary 2.3,
‖g_j − 1‖₂ ≤ ‖w‖₂ ≤ η√2Σ_{r>j}‖f_r‖₂ ≤ η√2·AΣ_{r>j}2^{−r/2} = A k_M η 2^{−j/2}. By Lemma 6.5, ‖φ_j − 1‖₂ ≤ (δ_j/2)^{1/2} =
(ε/√2)2^{−j/2}. Since |g_j| ≤ 1 on 𝕋, ‖g_jφ_j − 1‖₂ ≤ ‖φ_j − 1‖₂ + ‖g_j − 1‖₂ ≤ β2^{−j/2}.

*Proof of (c).* Fix γ ∈ Γ_J and put y := R(γ). Write Γ_{≥J} := ∪_{j≥J}Γ_j. Since Σ_{j≥J}∫_I e_γ f_j =
Σ_{γ′∈Γ_{≥J}}(u_{γ′}/R(γ′)) sinc(γ − γ′),

    ∫_I e_γT − u_γ/y = Σ_{j<J} ∫_I e_γ f_j g_jφ_j  +  Σ_{j≥J} ∫_I e_γ f_j (g_jφ_j − 1)  +  Σ_{γ′∈Γ_{≥J}∖{γ}} (u_{γ′}/R(γ′)) sinc(γ − γ′).

The three sums are bounded as follows.

1. *The C–S part (j ≥ J).* By Cauchy–Schwarz, Corollary 2.3 and (b), the second sum is at most
   Σ_{j≥J}‖f_j‖₂‖g_jφ_j − 1‖₂ ≤ AβΣ_{j≥J}2^{−j} = 2Aβ·2^{−J} < 4Aβ/y, because y < 2^{J+1}.
2. *Lower blocks (j < J), the twist leakage.* Let γ′ ∈ Γ_j with j < J, x := R(γ′) < 2^J ≤ y, and s := γ − γ′. By 1-separation,
   s ≥ y − x ≥ 1. Lemma 6.3 applies to V = g_jφ_j ∈ H^∞, and |V(−r)| ≤ |φ_j(−r)| = (1−r)/(1−r+δ_j) by (a) and Lemma 6.5. So
   |∫_I e_s g_jφ_j| ≤ (|sin πs|/π)Φ(s, δ_j) ≤ ‖s‖Φ(s, δ_j). Now ‖s‖ ≤ κ log(y/x) by (H_κ), Φ decreases in both arguments, s ≥ y − x and
   δ_j = ε²2^{−j} ≥ ε²/x (as 2^j ≤ x). Hence the contribution of γ′ to the first sum is at most (κ/x) log(y/x) Φ(y − x, ε²/x).
3. *Sinc part (γ′ ∈ Γ_{≥J}, γ′ ≠ γ).* With x := R(γ′), |sinc(γ−γ′)| ≤ ‖γ−γ′‖/|γ−γ′| ≤ κ|log(x/y)|/|x − y|. So the contribution of γ′
   is at most κ|log(x/y)|/(x|x−y|).

Now sort by x = R(γ′); distinct γ′ have distinct x.
- If x ≤ y/2, then x < 2^J, so γ′ lies in a lower block, and its term is at most (κ/x)log(y/x)Φ(y−x, ε²/x).
- If y/2 < x < y, then γ′ lies in a lower block (case 2, with Φ ≤ 1/(y−x)) or in Γ_J (case 3). In both cases the term is at most
  (κ/x)·log(y/x)/(y−x) ≤ κ/x², because log(y/x) ≤ (y−x)/x.
- If x > y, then γ′ ∈ Γ_{≥J} (case 3), with term at most κ log(x/y)/(x(x−y)).

Thus the first and third sums together are at most (κ/y)Ψ_ε(y), with Ψ_ε as in Lemma 4.1. That lemma gives Ψ_ε(y) ≤ S(ε), and adding
the C–S part gives (c).

*Proof of (d).* For μ ∈ Σ, ∫_I e_μT = Σ_jΣ_{γ∈Γ_j}(u_γ/R(γ))∫_I e_{μ−γ}g_jφ_j. Fix γ = γ_i ∈ Γ_j. The set {μ − γ_i : μ ∈ Σ} is
1-separated and lies in [γ_m − γ_i + 1, ∞) ⊂ [m − i + 1, ∞), because γ_m − γ_i ≥ m − i. The second part of Lemma 6.3, with K = m − i
and |(g_jφ_j)(−r)| ≤ (1−r)/(1−r+δ_j), gives Σ_μ|∫_I e_{μ−γ_i}g_jφ_j| ≤ (1/π)J(m−i, δ_j). Hence
Σ_μ|∫_I e_μT| ≤ (1/π)Σ_{i=1}^m J(m−i, δ_{j(i)})/(ℓ+i), and since δ_{j(i)} ≥ ε²/(ℓ+i), the computation of Proposition 6.7(c) (§1)
bounds this by L_up(ε). The twist plays no role here; the bound |sin| ≤ 1 is used.

*Proof of (e).* This is the argument of Proposition 6.7(d). Write T = T₀ + D with T₀ := Σ_jf_j = Σ_{γ∈Γ}(u_γ/R(γ))e_{−γ} and
D := Σ_jf_j(g_jφ_j − 1). List Σ as σ₁ > σ₂ > … > σ_p with p ≤ ℓ. Then γ₁ − σ_k ≥ k and γ_i − γ₁ ≥ i − 1, so γ_i − σ_k ≥ i + k − 1
and |∫_I e_{σ_k−γ_i}| ≤ 1/(π(i+k−1)). This gives Σ_k|∫_I e_{σ_k}T₀| ≤ (1/π)Σ_{k≤ℓ}Σ_{i≥1}1/((ℓ+i)(i+k−1)) < 0.8420 (§1).

For D, let j₀ := ⌊log₂(ℓ+1)⌋ be the smallest index with Γ_j ≠ ∅. Then
‖D‖₂ ≤ Σ_{j≥j₀}‖f_j‖_∞‖g_jφ_j − 1‖₂ ≤ βΣ_{j≥j₀}2^{−j/2} = k_Mβ·2^{−j₀/2}. Lemma 6.2 gives
Σ_k|∫_I e_{σ_k}D| ≤ (2ℓ)^{1/2}‖D‖₂ < 2k_Mβ, since 2ℓ < 2^{j₀+2}. If ℓ = 0, then Σ = ∅. ∎

## 4. The twist-leakage lemma

**Lemma 4.1.** Let 0 < ε ≤ ½ and let y ≥ 1 be an integer. Then, with sums over integers x,

    Ψ_ε(y) := y Σ_{1≤x≤y/2} (log(y/x)/x) Φ(y−x, ε²/x)  +  y Σ_{y/2<x<y} x^{−2}  +  y Σ_{x>y} log(x/y)/(x(x−y))  ≤  S(ε).

*Proof.* The three parts are bounded by I(ε) := (1+ε²)(1+L_ε) + L_ε²/2 + π²/12, by 2, and by 3 log 2; these add up to S(ε).

*First part.* Let 1 ≤ x ≤ y/2 and u := x/y ∈ (0, ½]. Then y − x = y(1−u). By (0.1), Φ(y−x, ε²/x) ≤ min{1/(y(1−u)), x/(ε²(y−x)²)},
and the second entry equals u/(ε²y(1−u)²). Since log(y/x)/x = log(1/u)/(uy), the summand is at most G(u)/y², where

    G(u) := (log(1/u)/u) · min{ 1/(1−u), u/(ε²(1−u)²) } = min{ A₁(u), B₁(u) },
    A₁(u) := log(1/u)/(u(1−u)),     B₁(u) := log(1/u)/(ε²(1−u)²).

G is non-increasing on (0, ½]. Indeed, B₁ ≤ A₁ exactly when u ≤ u* := ε²/(1+ε²) ≤ 1/5. On [u*, ½] we have G = A₁, and
A₁′(u) = [−(1−u) + (1−2u)log u]/(u−u²)² < 0. On (0, u*] we have G = B₁, and
B₁′(u) = (1−u)^{−3}u^{−1}[−(1−u) + 2u log(1/u)] < 0, because u log(1/u) increases on (0, 1/e) ⊃ (0, 1/5], so
2u log(1/u) ≤ (2/5)log 5 = 0.644 < 0.8 ≤ 1 − u. G is continuous at u*, so it is non-increasing.

Hence G(x/y) ≤ y∫_{(x−1)/y}^{x/y}G, and the first part is at most y·Σ_{x≤y/2}G(x/y)/y² ≤ ∫₀^{1/2}G(u)du. Next,
∫₀^{u*}B₁ ≤ (ε²(1−u*)²)^{−1}·u*(1 + log(1/u*)) = (1+ε²)(1+L_ε), using 1 − u* = 1/(1+ε²) and log(1/u*) = L_ε. Also

    ∫_{u*}^{1/2}A₁ = ∫_{u*}^{1/2} log(1/u)/u du + ∫_{u*}^{1/2} log(1/u)/(1−u) du ≤ (L_ε² − log²2)/2 + ∫₀^{1/2} log(1/u)/(1−u) du.

Integration by parts gives ∫₀^{1/2}log(1/u)/(1−u)du = log²2 + Li₂(½) = π²/12 + log²2/2. So ∫₀^{1/2}G ≤ I(ε).

*Second part.* There are fewer than y/2 integers in (y/2, y), each with x^{−2} < 4/y². So the second part is < 2.

*Third part.* Write x = y + d, so the term is log(1+d/y)/((y+d)d). For d ≤ y, log(1 + d/y) ≤ d/y, so the term is ≤ 1/(y(y+d)),
and y times the sum over d ≤ y is ≤ Σ_{d=1}^{y}1/(y+d) ≤ log 2. For d > y, the term is ≤ log(1+d/y)/d². This is decreasing in d,
because v/(1+v) ≤ log(1+v) < 2 log(1+v) for v = d/y. So the sum over d > y is at most
∫_y^∞ log(1+v/y)v^{−2}dv = (1/y)∫₁^∞ log(1+w)w^{−2}dw = (2 log 2)/y, and y times it is ≤ 2 log 2. Together the third part is
≤ 3 log 2. ∎

*Size of the bound.* With the exact Φ, the first part converges as y → ∞ to an integral of the same type, of order 2 log²(1/ε). The
numerics of §6 show that the lower-block sum is nearly attained with alternating phases, so the size of the twist leakage is not an
artefact of the estimates. Without cutoffs (δ = 0, Φ(s,0) = 1/s) the first part is ≈ ∫_{1/y}^{1/2}log(1/u)/(u(1−u))du ≈ ½log²y,
which is unbounded in y.

## 5. Proofs of R1–R3 and the constants

### 5.1 R1

Under the hypothesis of R1, (H_κ) holds for Γ = Λ, ℓ = 0. Take u_λ := ā_λ/|a_λ| (or 1 if a_λ = 0) and T as in §3. By
Proposition 3.1(c),

    Re ∫_I f T = Re Σ_λ a_λ ∫_I e_λ T ≥ Σ_λ |a_λ|/R(λ) − ρ₀ Σ_λ |a_λ|/R(λ) = (1−ρ₀) W(a).

By (a), |∫_I fT| ≤ E_η∫_I|f|. Hence, whenever ρ₀ < 1,

    ∫_I |f| ≥ c_G(κ) W(a),     c_G(κ) := sup_{0<η≤1, 0<ε≤1/2} (1 − 4Aβ − κS(ε))/E_η.                               (5.1)

No Ingham absorption is needed, since there are no frequencies outside Γ. The cutoffs are needed only for the twist leakage, which
is why a much smaller ε is optimal than in R2.

- κ = 10⁻³, η = 0.0332, ε = 0.0076: A = 1.0010894, E_η = 30.62325, β = 0.1188494, S(ε) = 63.28350,
  ρ₀ = 0.4759154 + 0.0632835 = 0.5391989, so c_G ≥ 0.4608011/30.62325 = 1/66.4566. **c_G(10⁻³) ≥ 1/66.46 > 1/166.9.**
- κ = 5·10⁻³, η = 0.0262, ε = 0.0285: A = 1.0054588, E_η = 38.67012, β = 0.1100932, S(ε) = 38.34740,
  ρ₀ = 0.4427769 + 0.1917370 = 0.6345139, so c_G ≥ 1/105.8047. **c_G(5·10⁻³) ≥ 1/105.81 > 1/687.**

These values were recomputed with mpmath at the rounded parameters (`code_blind_C/constants_blind_C.py`) and checked by hand.

### 5.2 R2

Let Λ₋ := Λ ∩ (−∞, γ₁) and Λ₊ := Λ ∩ (γ_m, ∞). Because Γ consists of consecutive elements, Λ∖Γ = Λ₋ ∪ Λ₊. By 1-separation,
Λ₋ ⊂ (−∞, γ₁ − 1] has exactly ℓ elements and Λ₊ ⊂ [γ_m + 1, ∞); the size of Λ₊ is arbitrary. Apply Lemma 6.1 with w_γ = 1/R(γ),
‖T‖_∞ ≤ E_η from (a), ρ₀ from (c), and L = L_up(ε) + L_down from (d) and (e). Ingham's inequality (1.2) enters through Lemma 6.1 and
bounds the coefficients on Λ∖Γ by 2∫_I|f|. Hence, whenever ρ₀ < 1,

    Σ_{λ∈Γ} |a_λ|/R(λ) ≤ C_H(κ) ∫_I |f|,     C_H(κ) := inf_{0<η≤1, 0<ε≤1/2} (E_η + 2L_up(ε) + 2L_down)/(1 − 4Aβ − κS(ε)).   (5.2)

- κ = 10⁻³, η = 0.0163, ε = 0.1194: A = 1.0010894, E_η = 61.85105, β = 0.1401409, S(ε) = 19.33554, ρ₀ = 0.5805096,
  L_up = 24.46679, L_down = 1.798942. So C_H ≤ (61.85105 + 48.93358 + 3.59788)/0.4194904 = 272.6702.
  **C_H(10⁻³) ≤ 272.68 < 583.7.**
- κ = 5·10⁻³, η = 0.0146, ε = 0.1166: C_H ≤ 335.0844, so C_H(5·10⁻³) ≤ 335.09.
- κ = 0 with the parameters of Theorem D (η = 0.0167, ε = 0.1201) gives 260.0688, the paper's constant. This checks the
  implementation.

### 5.3 R3

Let λ_{l₁+1} − λ_{l₁}, …, λ_{l_b+1} − λ_{l_b} be the κ-fast gaps. Cutting Λ at them gives b+1 segments of consecutive elements. Take
one segment, with ranks ℓ+1, …, ℓ+m. Its internal gaps are slow: ‖λ_{l+1} − λ_l‖ ≤ κ log((l+1)/l) for ℓ+1 ≤ l < ℓ+m. Since
‖x+y‖ ≤ ‖x‖ + ‖y‖, for ℓ+1 ≤ i′ < k′ ≤ ℓ+m we get ‖λ_{k′} − λ_{i′}‖ ≤ κΣ_{l=i′}^{k′−1}log((l+1)/l) = κ log(k′/i′). This is (H_κ) for
the segment, with the ranks in Λ. Applying R2 to each segment and adding gives W(a) ≤ (b+1)C_H(κ)∫_I|f|.

If a ≠ 0 and ∫_I|f| ≤ ρW(a), then W(a) > 0, so 1 ≤ (b+1)C_H(κ)ρ, that is, b ≥ 1/(C_H(κ)ρ) − 1. For κ = 10⁻³ the constant is 272.68.

### 5.4 Constants for other κ (from (5.1), (5.2); optimised in floating point, `code_blind_C/constants_blind_C.txt`)

| κ | 0 | 10⁻⁴ | 5·10⁻⁴ | 10⁻³ | 2·10⁻³ | 5·10⁻³ | 10⁻² | 2·10⁻² | 2.5·10⁻² |
|---|---|---|---|---|---|---|---|---|---|
| 1/c_G(κ) | 55.63 | 57.26 | 61.68 | 66.46 | 75.60 | 105.80 | 180.91 | 667.77 | 1804.6 |
| C_H(κ) | 260.07 | 261.28 | 266.24 | 272.67 | 286.33 | 335.08 | 455.16 | 1130.2 | 2511.2 |

The method needs ρ₀ < 1, which is possible for some (η, ε) exactly when inf_{ε≤1/2}(2√2Aε + κS(ε)) < 1, that is, for κ < κ₀ = 0.0336.
I make no claim for larger κ. The question for all κ includes questions of the paper's §8 type and is not addressed.

## 6. Numerical checks (evidence only; the proofs do not use them)

All runs used at most 2 threads at nice 10.
- `constants_blind_C.py` → `constants_blind_C.txt`: the optimisation and mpmath recomputation of §5; it reproduces Theorem D's 260.0688
  at κ = 0.
- `twist_sums_check.py` → `twist_sums_check.txt`: the exact quantity S_true(y) behind Prop. 3.1(c). This is y times the lower-block
  sum with the exact Φ and the actual cutoff scales δ_{j(x)}, plus the two sinc sums, with s = |y − x| and ‖·‖ = κ log as worst
  cases. It is compared with the intermediate bound S_min(y) of the proof and with S(ε), for 177 values of y up to 2¹⁵. The
  quadrature for Φ agrees with mpmath to 3·10⁻¹⁶. For every tested y, S_true ≤ S_min ≤ S(ε):

  | ε | 0.0076 | 0.0285 | 0.1166 | 0.1194 | 0.25 |
  |---|---|---|---|---|---|
  | max_y S_true | 43.86 | 25.08 | 11.32 | 11.15 | 6.90 |
  | max_y S_min | 58.69 | 36.67 | 17.98 | 17.73 | 11.05 |
  | S(ε) | 63.28 | 38.35 | 19.58 | 19.34 | 12.99 |

  For ε = 0.0076 both are still increasing at y = 2¹⁵ (the scale is 1/ε² ≈ 1.7·10⁴). The analytic bound covers all y.
- `dual_twisted_check.py` → `dual_twisted_check.txt`: the dual function T of §3, computed on 2²⁰ midpoints of I, with the analytic
  completion by FFT and the pairings by FFT plus 24-point interpolation. The interpolation agrees with direct sums to 7·10⁻¹³.
  - Twisted sets: γ_k = (k−1) + κ log k, and a "zigzag" twist that reverses direction on alternate dyadic blocks. Both satisfy (H_κ),
    which is checked. Phases: random, alternating and constant; κ ∈ {10⁻³, 10⁻², 0.05, 0.1}.
  - Measured relative diagonal errors are 0.04–0.16 for κ ≤ 10⁻² (bound ρ₀ = 0.58 at κ = 10⁻³), and at most 0.76 for κ = 0.1 with
    alternating phases. Sup norms are at most 5.9 (bound E_η = 61.9).
  - The lower-block twist leakage max_γ R(γ)|Σ_{j<J}∫_I e_γf_jg_jφ_j| stays below κS(ε) in every case. For example, at ε = 0.1194:
    0.0088 against 0.0193 for κ = 10⁻³ with alternating phases, and 0.420 against 0.967 for κ = 0.05.
  - R2 setting (a twisted segment with ℓ frequencies below and 2048–4096 frequencies above): upward leakage ≤ 0.81 (bound L_up = 24.5),
    downward leakage ≤ 0.28 (bound L_down = 1.84).
  - The contour identity of Lemma 6.3 holds to 6 digits for V = g_jφ_j and s = 0.3, 1.7, 5.25, 40.9, and
    max_r |V(−r)|/((1−r)/(1−r+δ_j)) = 0.990 ≤ 1.
- `growth_alt.py` → `growth_alt.txt`: necessity of the cutoffs (κ = 0.05, log twist, alternating phases, which make the lower
  contributions add coherently). With cutoffs (ε = 0.25) the lower-block twist leakage stays at 0.21–0.24 for m = 32…2048, below
  κS(0.25) = 0.65. Without cutoffs it grows from 0.44 (m = 32) to 1.35 (m = 2048), and the increase per doubling of m itself grows
  (0.128, 0.140, 0.150, 0.158, 0.164, 0.168). This is consistent with growth of order κ log²m. So for this kind of dual function the
  cutoffs are what makes the bound uniform in N.

## 7. Points that needed care

1. **Uniformity in N and in the coefficients.** Every bound in Proposition 3.1 depends only on (κ, η, ε). In particular, the twist
   leakage of each coefficient is O(κ/R(γ)) uniformly in R(γ), by Lemma 4.1. The phases enter only through |u_γ| = 1. A proof that
   bounds the lower-block pairings without the decay of the cutoffs at z = −1 loses a factor ≍ log²R(γ). This is not uniform: the
   relative error per coefficient would grow without bound, and §6 shows the growth numerically.
2. **Fractional parts in log-rank.** See the remark after Corollary 2.3. The twist may drift without bound, and only ‖γ − γ′‖ enters,
   through |sin π(γ−γ′)| ≤ π‖γ−γ′‖. The real lift is used only inside one dyadic block, for the L² bound.
3. **Leakage from outside the segment (R2).** The dual function is built from Γ alone, with the ranks in Λ, and its pairings with
   Λ∖Γ are absorbed by Ingham's inequality (1.2) through Lemma 6.1. This needs Σ_{μ∈Λ₊}|∫e_μT| to be bounded independently of #Λ₊,
   which the cutoffs provide (L_up(ε), (d)). The frequencies below are handled by the T₀/D splitting and the Bessel bound, using that
   there are exactly ℓ of them (e). The twist does not affect (d) or (e): both use only 1-separation and the ranks. Inside Γ there is
   new internal leakage, the off-diagonal sinc terms and the lower-block terms; it is not absorbed by Ingham but put into the relative
   error ρ₀ through Lemma 4.1.
4. **Dyadic blocks are cut by the ranks in Λ** (2^j ≤ ℓ+i < 2^{j+1}), matching the form of the hypothesis of R2.
5. **R1 directly versus R1 via R2.** R2 with Γ = Λ gives c_G = 1/C_H(κ). The direct argument of §5.1 (no outside frequencies, hence no
   L_up and a small ε) gives the better constant 1/66.46.
