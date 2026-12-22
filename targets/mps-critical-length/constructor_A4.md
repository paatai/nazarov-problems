Curated by Paata Ivanisvili

# N138 at the critical length, fourth report: one lattice coset with short defects, all complex coefficients

- Problem N138, target mps-critical-length. Continues `constructor_A.md`, `constructor_A2.md`, `constructor_A3.md`; none of them is changed here.
- Idea 11 of SKETCH.md, 03:05 PT; first complete version 03:28 PT, re-read and corrected 03:40 PT, 22 December 2026. **Status: PARTIAL for N138. Theorem 13 and Corollaries
  14, 15 proved [own check only, not audited].**

Notation. e(x) = e^{2πix}, I = [-1/2, 1/2], functions on I are also functions on the circle R/Z; ψ^♯(y) = ∫_Iψ(t)e(yt)dt, ‖·‖ = norm of L²(I),
û(n) = ∫_Iu(t)e(-nt)dt, sinc x = sin(πx)/(πx), κ = 2+√2, r(λ) = rank of λ in Λ, u_j = a_j/|a_j| (1 if a_j = 0).

    10|## 1. Statements

> **Theorem 13 (criterion).** Let K₁, K₂, K₃ ≥ 1. There is c = c(K₁, K₂, K₃) > 0 with the following property. Let Λ = {λ_1 < … < λ_N} be
> 1-separated, θ ∈ R, R = Λ∩(θ+Z), S = Λ∖R, and suppose there is a strictly increasing map m : S → (θ+Z)∖R such that
>   (M1) |m(λ)-λ| ≤ K₁ for λ ∈ S;   (M2) |Σ_{μ∈S, μ≤λ}(m(μ)-μ)| ≤ K₂ for λ ∈ S;
>   (M3) for every λ ∈ S there is σ ∈ (θ+Z)∖(R∪m(S)) with |σ-λ| ≤ K₃.
> Then ∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c Σ_j|a_j|/j for all a ∈ C^N.
>
> **Corollary 14 (one coset with short defects).** For every integer K₀ ≥ 0 there is c(K₀) > 0 such that the following holds. Let Λ be
> 1-separated and suppose that for some θ ∈ R every K₀+1 consecutive elements of Λ contain an element of θ+Z. Then
    20|> ∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c(K₀) Σ_j|a_j|/j for all a ∈ C^N. The constant does not depend on θ, on the lengths and the number of the
> runs in θ+Z, or on the positions and fractional parts of the other elements. (K₀ = 0 is the theorem of McGehee, Pigno and Smith.)
>
> **Corollary 15 (what small ratios need).** For all M, K₀ ∈ N and δ > 0 there is ρ₀ > 0 such that every 1-separated set Λ that admits
> a ≠ 0 with ∫_I|f| ≤ ρ₀Σ|a_j|/j contains M consecutive gaps < 1+δ (constructor_A3.md, Corollary 10) and, for every θ ∈ R, K₀+1 consecutive
> elements none of which lies in θ+Z. In particular, if C(1) = 0, near-minimizing sets have both properties for all M, K₀, δ.

Examples for Corollary 14: sets Λ ⊂ Z ∪ (φ+Z) whose runs in φ+Z have length ≤ K₀, with arbitrarily many arbitrarily long runs in Z
(Question 9.4(a) of the paper under this restriction); any set obtained from a set of integers by inserting points, keeping 1-separation, so
that no K₀+1 consecutive points are inserted ones. Compare Corollary E of the paper: k lattice runs in arbitrary cosets, constant 260.1k.
    30|
## 2. Proof of Theorem 13

### 2.1 Preparations
Multiplying f by e(-θt) we may assume θ = 0: R ⊂ Z, S∩Z = ∅. Put R_q = {n∈R : 2^q ≤ r(n) < 2^{q+1}} and S_q likewise; each has at most 2^q
elements. Since Λ is 1-separated, λ-λ' ≥ r(λ)-r(λ') for λ > λ' in Λ. For 1-separated y_i and u ∈ L²(I),
  Σ_i|u^♯(y_i)|² ≤ 2‖u‖²                                                                                                            (2.1)
(Selberg; dual form ∫_I|Σc_ie(y_it)|² ≤ 2Σ|c_i|²). If x ≥ 0 is Lipschitz on the circle, its analytic completion h = x̂(0)+2Σ_{n≥1}x̂(n)e(n·)
lies in the disc algebra, Re h = x and ‖h‖ ≤ √2‖x‖. If x_0, …, x_Q ∈ [0,1] are Lipschitz with completions h_q, 0 < ε ≤ 1 and
    40|G_q = exp(-εΣ_{l>q}h_l), then G_q is in the disc algebra (Ĝ_q(n) = 0 for n < 0), |G_q| = exp(-εΣ_{l>q}x_l) ≤ 1, and as in constructor_A3.md,
(2.5) and (2.6),
  ‖G_q-1‖ ≤ √2εΣ_{l>q}‖x_l‖,   Σ_qx_q|G_q| ≤ e/ε.                                                                                    (2.2)

### 2.2 Functions orthogonal to R and biorthogonal to S
For λ ∈ S let n(λ) be an integer nearest to λ. As |λ-n(λ)| ≤ 1/2, n(λ) ∉ Λ. Put σ(λ) := n(λ) if n(λ) ∉ m(S), and otherwise let σ(λ) be the
number σ of (M3). In both cases σ(λ) ∈ Z∖(R∪m(S)) and |σ(λ)-λ| ≤ K₃. Let
  Φ_λ(y) = Π_{μ∈S, μ≠λ} (y-μ)/(y-m(μ)),   c_λ = (λ-m(λ))(λ-σ(λ)) / (sin(πλ)Φ_λ(λ)),
  E_λ(y) = c_λ sin(πy) Φ_λ(y) / ((y-m(λ))(y-σ(λ))).                                                                                  (2.3)

    50|**Lemma 2.1.** There are constants C₁, C₂ ≥ 1 depending only on K₁, K₂, K₃ and trigonometric polynomials Ψ_λ (λ ∈ S) with frequencies in
-(m(S)∪{σ(λ)}) such that Ψ_λ^♯ = E_λ and
 (i) Ψ_λ^♯(n) = 0 for n ∈ R, and Ψ_λ^♯(μ) = δ_{λμ} for μ ∈ S;
 (ii) |Ψ_λ^♯(y)| ≤ C₁(1+(y-λ)²)^{-1} for all y ∈ R;
 (iii) ‖Ψ_λ‖_∞ ≤ C₂, and ‖Σ_λb_λΨ_λ‖ ≤ C₂‖b‖_{ℓ²(S)} for all b.

*Proof.* Let P = m(S)∪{σ(λ)}, a set of |S|+1 distinct integers. The rational function E_λ(y)/sin(πy) has simple poles in P, a numerator of
degree |S|-1 and a denominator of degree |S|+1, so it equals Σ_{n∈P}ρ_n/(y-n) with Σρ_n = 0. Since sin(πy) = (-1)^n sin(π(y-n)),
E_λ(y) = πΣ_{n∈P}(-1)^nρ_n sinc(y-n), which is Ψ_λ^♯ for Ψ_λ(t) = πΣ_{n∈P}(-1)^nρ_ne(-nt). (Moreover Ψ_λ(±1/2) = πΣρ_n = 0.)
(i) If n ∈ R, then n ∉ P and sin(πn) = 0. If μ ∈ S∖{λ}, then Φ_λ(μ) = 0 and μ is not a pole. For μ = λ use the definition of c_λ.
    60|(ii) Fix y and let N_y = {μ ∈ S∖{λ} : |y-m(μ)| < 2K₁+1}; it has at most 4K₁+3 elements. For μ ∉ N_y write
(y-μ)/(y-m(μ)) = 1+δ_μ/(y-m(μ)), δ_μ = m(μ)-μ; here |δ_μ/(y-m(μ))| < 1/2, so the logarithm of the modulus is δ_μ/(y-m(μ)) + O(K₁²(y-m(μ))^{-2}), and
the squares sum to at most 2, because the m(μ) are distinct integers. The first-order terms on one side of y are summed by Abel's inequality:
the weights 1/|y-m(μ)| are monotone in μ (m is increasing) and at most 1, and the partial sums of the δ_μ are at most 2K₂+K₁ by (M2). So
  |log Π_{μ∉N_y}|(y-μ)/(y-m(μ))|| ≤ L₀ := 2(2K₂+K₁)+2K₁².                                                                             (2.4)
For μ ∈ N_y, |(y-μ)/(y-m(μ))| ≤ 1+K₁/|y-m(μ)|. At most one integer n₀ ∈ P has |y-n₀| < 1/2. If n₀ = m(μ₀), μ₀ ≠ λ, then
|sin(πy)|(1+K₁/|y-n₀|) ≤ π(1+K₁). If n₀ ∈ {m(λ), σ(λ)}, then |sin(πy)|/|y-n₀| ≤ π and |y-λ| ≤ K₁+K₃+1. All other factors of N_y are ≤ 1+2K₁, and all
other distances |y-m(λ)|, |y-σ(λ)| are ≥ 1/2. If |y-λ| ≥ 2(K₁+K₃+1), then |y-m(λ)|, |y-σ(λ)| ≥ |y-λ|/2. In all cases
|E_λ(y)| ≤ C|c_λ|(1+(y-λ)²)^{-1} with C = C(K₁, K₂, K₃). It remains to bound c_λ. By (2.4) with y = λ, and since |λ-μ| ≥ 1 and |λ-m(μ)| ≤ 2K₁+1 for
    70|μ ∈ N_λ, |Φ_λ(λ)| ≥ c₀ := e^{-L₀}(2K₁+1)^{-(4K₁+3)}; if n(λ) = m(μ₀) with μ₀ ≠ λ, then the factor of μ₀ is ≥ 1/|λ-n(λ)|, so even
|Φ_λ(λ)| ≥ c₀/|λ-n(λ)|. Also |sin(πλ)| ≥ 2|λ-n(λ)|. By the choice of σ(λ), either n(λ) ∈ {m(λ), σ(λ)}, and then |c_λ| ≤ max(K₁,K₃)/(2c₀); or
n(λ) = m(μ₀) with μ₀ ≠ λ, and then |c_λ| ≤ K₁K₃/(2c₀).
(iii) For integers n the coefficient of e(-nt) in Ψ_λ is Ψ_λ^♯(n), which is ≤ C₁(1+(n-λ)²)^{-1} by (ii). Hence ‖Ψ_λ‖_∞ ≤ ΣC₁(1+(n-λ)²)^{-1} ≤ 5C₁. As
the frequencies are integers, ‖Σb_λΨ_λ‖ is the ℓ² norm of n ↦ Σ_λb_λΨ_λ^♯(n), and Schur's test applies, since S and Z are 1-separated. ∎

### 2.3 The lattice part and its leakage onto S
Let 0 < ε ≤ 1, f_q = Σ_{n∈R_q}(ū_n/r(n))e(-nt), so |f_q| ≤ Σ_{R_q}1/r ≤ 1 and ‖f_q‖ ≤ 2^{-q/2}. Let G_q be the damping factors of (2.2) for x_q = |f_q|, and
F_R = Σ_qf_qG_q. By (2.2), |F_R| ≤ Σ_q|f_q||G_q| ≤ e/ε and ‖G_q-1‖ ≤ κε2^{-q/2}.
  |F_R^♯(n) - ū_n/r(n)| ≤ 4κε/r(n)   (n ∈ R).                                                                                       (2.5)
    80|Indeed F_R^♯(n) - ū_n/r(n) = Σ_q∫_If_q(G_q-1)e(nt)dt, and f_q(G_q-1) has only frequencies -n'+s with n' ∈ R_q, s ≥ 0. So the q-th integral vanishes
unless some n' ∈ R_q has n' ≥ n, and then 2^{q+1} > r(n') ≥ r(n). These integrals are ≤ ‖f_q‖‖G_q-1‖ ≤ κε2^{-q}, and their sum is ≤ 4κε/r(n).
*Leakage.* Let t_λ := F_R^♯(λ) for λ ∈ S. Then, with C₃ = 9,
  (Σ_{λ∈S_q}|t_λ|²)^{1/2} ≤ (C₃/ε)2^{-q/2}   (q ≥ 0).                                                                                (2.6)
Proof. Write F_R = Σ_lU_l, U_l = f_lG_l, ‖U_l‖ ≤ 2^{-l/2}. The blocks l ≥ q-1: by (2.1) their contributions have ℓ²(S_q) norms ≤ √2·2^{-l/2}, in total
≤ 2κ2^{-q/2}. The blocks l ≤ q-2: fix λ ∈ S_q, let R_l ≠ ∅ and n_l = max R_l. Then X_l := λ-n_l ≥ r(λ)-r(n_l) > 2^q-2^{l+1} ≥ D := 2^{q-1}. The function
V_l = e(n_l·)U_l belongs to the disc algebra, V_l = Σ_{s≥0}v_se(s·), and since sin(π(X_l+s)) = (-1)^s sin(πX_l),
  U_l^♯(λ) = Σ_{s≥0}v_s sinc(X_l+s) = (sin(πX_l)/π) Σ_{s≥0}(-1)^sv_s/(X_l+s) = (sin(πX_l)/π) ∫_0^∞ e^{-X_lτ}Ṽ_l(-e^{-τ})dτ,                          (2.7)
where Ṽ_l(z) = Σv_sz^s (Fubini, since Σ|v_s|/(X_l+s) < ∞). By subharmonicity |Ṽ_l(-e^{-τ})| ≤ ∫_IP_{e^{-τ}}(t-½)|f_l(t)||G_l(t)|dt with the Poisson
    90|kernel P. Summing over l ≤ q-2 and using Σ_l|f_l||G_l| ≤ e/ε,
  Σ_{l≤q-2}|U_l^♯(λ)| ≤ (1/π)∫_0^∞e^{-Dτ}(e/ε)dτ = 2e/(π2^qε).
The ℓ²(S_q) norm of this is ≤ (2e/π)2^{-q/2}/ε. ∎ (Near the ends of long runs |t_λ| itself can be of order (log r)/r; only the block ℓ²
norms are needed.)

### 2.4 Damped sums of the Ψ_λ
**Lemma 2.2.** There is C₄ = C₄(K₁, K₂, K₃) such that for β > 0, 0 < η ≤ 1 and b = (b_λ)_{λ∈S} with (Σ_{S_q}|b_λ|²)^{1/2} ≤ β2^{-q/2} for all q ≥ 0
there is F_b ∈ L^∞(I) with
  ‖F_b‖_∞ ≤ C₄β/η,  |F_b^♯(n)| ≤ C₄ηβ/r(n) for n ∈ R,  |F_b^♯(λ)-b_λ| ≤ C₄ηβ/r(λ) for λ ∈ S.
   100|*Proof.* Let p_l = Σ_{λ∈S_l}b_λΨ_λ. As Σ_{S_l}|b_λ| ≤ 2^{l/2}β2^{-l/2} = β, Lemma 2.1(iii) gives |p_l| ≤ C₂β and ‖p_l‖ ≤ C₂β2^{-l/2}. Let x_l = |p_l|/(C₂β), G_l
the damping factors (2.2) with η in place of ε, and F_b = Σ_lp_lG_l. Then ‖F_b‖_∞ ≤ C₂βe/η and ‖G_l-1‖ ≤ κη2^{-l/2}. Let λ ∈ Λ, r = r(λ),
2^m ≤ r < 2^{m+1}. Expanding G_l,
  F_b^♯(λ) = Σ_lΣ_{s≥0}Ĝ_l(s)p_l^♯(λ+s).                                                                                            (2.8)
*s = 0:* by Lemma 2.1(i), p_l^♯(λ) = b_λ if λ ∈ S and l = m, and 0 otherwise (also for λ ∈ R). The error Ĝ_m(0)b_λ-b_λ is at most
‖G_m-1‖β2^{-m/2} ≤ κηβ2^{-m}. *s ≥ 1, l ≥ m-1:* by Cauchy–Schwarz and (2.1), at most ‖G_l-1‖√2‖p_l‖ ≤ √2κC₂ηβ2^{-l}, in total ≤ 4√2κC₂ηβ2^{-m}.
*s ≥ 1, l ≤ m-2:* for λ' ∈ S_l, λ+s-λ' ≥ r(λ)-r(λ')+s ≥ 2^{m-1}+s, so |p_l^♯(λ+s)| ≤ C₁β(2^{m-1}+s)^{-2} by Lemma 2.1(ii), and
(Σ_{s≥1}|p_l^♯(λ+s)|²)^{1/2} ≤ 2C₁β2^{-3m/2}. The l-th term is ≤ 2κC₁ηβ2^{-l/2-3m/2}, and the sum over l is ≤ 2κ²C₁ηβ2^{-3m/2} ≤ 2κ²C₁ηβ2^{-m}. As
2^{-m} < 2/r, the lemma follows. ∎

   110|### 2.5 Conclusion
Let F_{b'} be the function of Lemma 2.2 for b'_λ = t_λ, β' = C₃/ε (by (2.6)) and a parameter η'; let F_{b''} be the one for b''_λ = ū_λ/r(λ), β'' = 1
(as Σ_{S_q}r^{-2} ≤ 2^{-q}) and η''. Put F := F_R - F_{b'} + F_{b''}. By (2.5) and Lemma 2.2, for n ∈ R
  |F^♯(n) - ū_n/r(n)| ≤ (4κε + C₃C₄η'/ε + C₄η'')/r(n),
and for λ ∈ S, since F_R^♯(λ) = t_λ, |F^♯(λ) - ū_λ/r(λ)| ≤ (C₃C₄η'/ε + C₄η'')/r(λ). (The leakage t_λ is cancelled, not absorbed.) With
ε = 1/(16κ), η' = ε/(8C₃C₄), η'' = 1/(8C₄) both errors are at most 1/(2r). Moreover ‖F‖_∞ ≤ M := e/ε + C₃C₄/(εη') + C₄/η''. For f = Σa_je(λ_j·),
  ½Σ_j|a_j|/j ≤ ReΣ_ja_jF^♯(λ_j) = Re∫_IFf dt ≤ M∫_I|f|dt.   ∎
If S = ∅, take F = F_R.

*Remark.* The only new difficulty compared with the lattice case is the leakage of the lattice dual onto the defects. It is not small
(a logarithm near run ends), so it cannot be absorbed; it is removed by the functions Ψ_λ, which vanish at t = ±1/2 and therefore do
not leak back. Vanishing at the end points costs one free lattice point per defect block; short blocks always have one (Section 3).
   120|

## 3. Proof of Corollaries 14 and 15

*Corollary 14.* For K₀ = 0, S = ∅. Let K₀ ≥ 1 and (after translation) θ = 0. Let B be a maximal set of consecutive elements of Λ outside Z;
so |B| ≤ K₀. Let H_B be the set of integers in [⌊min B⌋, ⌈max B⌉]. If n ∈ R and n < min B, then n ≤ min B - 1 < ⌊min B⌋; similarly on the
other side, and no element of R lies between elements of B. Hence H_B∩R = ∅, and the sets H_B are disjoint. As the elements of B are
1-separated and not integers, ⌈max B⌉-⌊min B⌋ > |B|-1, so |H_B| ≥ |B|+1.
*(M1), (M2).* Treat the blocks from left to right and write s for the sum of m(μ)-μ over all earlier elements; suppose |s| ≤ 1/2. Let
B = {β_1 < … < β_L} and for 0 ≤ p ≤ L let m_p(β_i) = ⌊β_i⌋ for i ≤ L-p and ⌈β_i⌉ for i > L-p. This is strictly increasing with values in H_B,
   130|because ⌊β_{i+1}⌋ ≥ ⌊β_i⌋+1. Its displacement sum is p - Σ_i(β_i-⌊β_i⌋), and these L+1 numbers increase by steps of 1 from a negative to a positive
value. So s plus one of them lies in [-1/2, 1/2]; take that p. The new sum is again ≤ 1/2 in modulus, and inside the block the partial sums
change by at most L ≤ K₀. Hence K₁ = 1 and K₂ = K₀+1, and m is increasing across blocks because the H_B are disjoint and ordered.
*(M3) with K₃ = K₀+1.* Let λ ∈ B and W = Z∩[⌈λ⌉-K₀-1, ⌊λ⌋+K₀+1], 2K₀+2 integers at distance ≤ K₀+1 from λ. Since H_B is an interval of
integers containing ⌊λ⌋ and ⌈λ⌉, one of the following holds: H_B ⊃ W, and then W has more than |B| elements; H_B ⊂ W, and |H_B| ≥ |B|+1;
or H_B∩W contains [⌈λ⌉-K₀-1, ⌈λ⌉]∩Z or [⌊λ⌋, ⌊λ⌋+K₀+1]∩Z, that is, at least K₀+2 integers. In each case H_B∩W contains an integer outside
m(B), and it is outside m(S), since m(S)∩H_B = m(B). ∎

*Corollary 15.* Let ρ₀ be smaller than the constants of Corollary 10 of constructor_A3.md (for M, δ) and of Corollary 14 (for K₀). If one of
the two properties fails, the corresponding corollary gives ∫_I|f| > ρ₀Σ|a_j|/j for all a ≠ 0. ∎

## 4. Where this method stops
For one long defect block S = {i+f : 0 ≤ i < L} between two integer runs there is exactly one spare integer, so the functions Ψ_λ are
determined up to a factor, and (by Stirling's formula) |Ψ_{j+f}^♯(n)| ≈ (w(n)/w(j))/|n-j-f| for the missing integers n, with w(y) = (y+1)^{-f}(L-y+1)^{f-1}. For 0 < f < 1 one of the exponents -f, f-1 is
≤ -1/2, and for f = 1/2 both are equal to -1/2. By the theory of weighted Hilbert transforms the ℓ² bound of Lemma 2.1(iii) then fails: like
L^{|f-1/2|} for f ≠ 1/2 and logarithmically for f = 1/2. Numerically (`code_A/bessel_growth.py`; L = 8, 32, 128, 512) the ℓ² norms are
1.37, 1.59, 1.84, 2.10 for f = 1/2; 1.75, 2.48, 3.57, 5.13 for f = 1/4; 2.34, 3.94, 6.81, 11.8 for f = 0.1, while the sup norms of the Ψ_λ stay
≤ 1.9. For chains of many long runs the conflict is structural [heuristic]: the decay used in Lemma 2.2 (terms l ≤ m-2) requires the
accumulated exponent of w, averaged over the dyadic scales between block l and block m, to be < -1/2, while ℓ² bounds require it to stay
inside (-1/2, 1/2). The dyadic chains of Question 9.2 with cosets Z and ½+Z are exactly critical for both requirements.

## 5. Numerics [numerical, evidence only]
`code_A/lattice_defect_dual_check.py` builds F_R, the Ψ_λ from the product formula (2.3), F_{b'} and F_{b''} (ε = 0.05, η' = 0.3ε, η'' = 0.05) for four sets
and four phase patterns (random; e(λ/2); constant; e(λ/2) times a sign that changes from dyadic block to dyadic block). Biorthogonality
holds to 3·10⁻⁹, orthogonality to R to 2·10⁻¹⁴, max|Ψ_λ| ≤ 1.9, Ψ_λ(±1/2) = 0 to 2·10⁻¹³.

| Λ (N, \|S\|) | max r·error on R | on S | sup\|F\| | error on S without F_{b'} |
|---|---|---|---|---|
| one half-integer defect per dyadic block (123, 6) | 0.079 | 0.015 | 5.7 | 2.85 |
| random defect blocks of 1–2 elements (130, 31) | 0.084 | 0.075 | 5.4 | 1.72 |
| integer runs 2^i, half-integer blocks of 4 (150, 24) | 0.069 | 0.068 | 5.45 | 2.65 |
| random defect blocks of 1–5 elements (252, 61) | 0.092 | 0.063 | 5.8 | 2.19 |

The proof needs errors ≤ 1/2 on both parts. The last column shows that the leakage of the lattice dual alone is too large.

## 6. Literature
The lattice part is the construction of McGehee, Pigno and Smith (Ann. of Math. 113 (1981), 613–618) in Nazarov's form. The paper of
the project has the case of k lattice runs in arbitrary cosets with constant 260.1k (Corollary E) and slowly drifting runs (Theorem G,
Corollary I); Corollary 14 allows unboundedly many runs of one coset with a constant that does not depend on their number. The
functions (2.3) are of the type of generating functions in the theory of exponential bases (Kadec, Avdonin, Pavlov); their use to
cancel the leakage of the lattice dual is, as far as I know, new. I made no separate literature search for Theorem 13.

## 7. Steps an auditor should attack hardest
1. Lemma 2.1(ii): the Abel summation (order of S, monotone m, partial sums from (M2)), and the bound of c_λ when λ is close to an integer.
2. (2.6), blocks l ≤ q-2: the formula (2.7), Fubini, and the summation over l inside the Poisson integral.
3. Lemma 2.2, s ≥ 1 and l ≤ m-2: decay from Lemma 2.1(ii) at λ+s for λ in R and in S.
4. Section 2.5: that F_R and F_{b'} are built from the same t_λ (computed first), and the order of the choices ε, η', η''.
5. Section 3, (M3): the three cases for H_B and W.
