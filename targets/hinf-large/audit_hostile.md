STATUS (2026-12-08 01:30 UTC): FINAL — hostile audit pass 1, with literature check, of `constructor_A.md` (version with STATUS line
stamped 2026-12-08 01:35 UTC, 486 lines, md5 prefix 3daad51bb685). **No fatal error found.** Theorem 3.1, Corollary 3.8, Corollary 3.10
and Theorem 4.4 are VALID as proved. The document as a whole is VALID WITH FIXES: all fixes are expository or concern the
interpretation of numerics, and none touches a proof. Under ROLES.md a blind reconstruction is still required before ledger
items L6, L7, L11 and L11b count as proved.

# Hostile audit — hinf-large (N140 / catalogue P014-Q2)

Audited: `constructor_A.md` §0–§7, `code_A/` (read), and `NOTE.md` (interpretations A1–A7 and the literature items). Independent
code: `code_audit/` (single-threaded, run with `taskset -c 0`, about 50 KB in total). Source: Nazarov's AMS-TeX draft `coe.tex` and
the survey source (arXiv:2203.05540), both kept in `/tmp` only.

Notation as in the constructor's file: ⟨u,v⟩ = ∫u\bar v dm; K = L² ⊖ H²; ‖ψ‖_* = sup{|⟨f,ψ⟩| : f ∈ B_{H^∞}}; φ(z) = Φ₀(|z|);
I(g) = ∫φ(g); c₁ = π/4 − ½log 2; c₂ = 1/(2c₁); K₀ = 4(1 + 32√2c₂²/e) ≈ 90.456.

---------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| Item | Verdict | Comment / fix |
|---|---|---|
| NOTE A1 (real vs complex Bessel) | VALID | Source uses real c_j (src L289–306). Complex Bessel implies (B_ℝ), and the proof uses only sign sums (H1). |
| NOTE A2 (sesquilinear pairing) | VALID | Supported by the zbMATH review (Zbl 0908.42002, reviewer S. V. Kislyakov): complex ψ_j, pairing ∫f\barψ_j dμ. The bilinear reading ∫Fψ_j is covered too, by applying the theorem to \barψ_j (same (B_ℝ) constant). |
| NOTE A3 (meaning of ‖·‖_{(H^∞)*}) | VALID | Matches src L313–314 ("‖ψ_j‖_{X*} ≥ β"). Necessity argument correct. |
| NOTE A4–A7 | VALID | "Large" = Nazarov's definition (src L48–53); uniformity src L58–68; J countable; β ≤ 1. |
| NOTE §1 source quotes | VALID | Verbatim and correctly located (src L20–53, L58–68, L289–314, L325–370, L888–897). |
| Lemma 1.1 (dual norm; attained; same over A) | VALID | Standard. |
| Lemma 1.2 (reduction to H²) | VALID | |
| Prop. 1.3 (complex L^∞; BMOA / H^p weak conclusions) | VALID | Realification and constants re-checked. Known in substance (immediate from Nazarov + Riesz projection). |
| Lemma 2.1 (properties of φ) | VALID | All six items re-derived. Gradient convention consistent (see §3.2). |
| Lemma 2.2 (integral functional) | VALID | |
| Lemma 3.2 (partial minimization, λ > 0) | VALID | As stated (λ > 0). Fix F1 concerns surrounding text, not the lemma. |
| Lemma 3.3 (splitting identity) | VALID | Exact. Numerical error ≤ 1e−9 in an independent implementation. |
| Lemma 3.4 (sign maximization) | VALID | |
| Lemma 3.5 (Bregman term tested on H^∞) | VALID | |
| Lemma 3.6 (outer test function) | VALID | |
| Lemma 3.7 (integral bounds) | VALID | Both bounds are sharp (two-point distributions). |
| Theorem 3.1, Step 1 (constants) | VALID | K₀ arithmetic re-done (§3.3). |
| Theorem 3.1, Steps 2–3 (λ → 0) | VALID | Weak-limit argument correct. Analyticity and boundedness hold only for the limit F*. |
| Corollary 3.8 (countable systems; H^∞ large, C(β) < 143β^{−4}) | VALID | Nazarov's definition met verbatim, for every (B_ℝ) system with (N_β). |
| Corollary 3.10 (non-uniform version) | VALID | Per-j choice of R_j is legitimate: τ is chosen after the optimizer. |
| Remark 3.9 | VALID WITH FIXES | Bullet 1 asserts properties at λ = 0 that need a minimizer, whose existence is not proved (fix F1). Bullet 3 (novelty): update with §6 of this audit (fix F6). |
| Header "Mechanism" paragraph | FIX | Same issue as Remark 3.9 bullet 1 (fix F1). |
| §4.1 special classes | VALID | (c): add the Kislyakov reference (fix F3). |
| §4.2 lower bound C(β) ≥ 1/β; F = 1 + iz example | VALID | |
| §4.3 conditional exponent 2 (Hyp. 4.3) | VALID as conditional | The heuristic bullet is right and can be made quantitative (§5.2): with only I ≤ ½ the chain cannot beat β⁴log²(1/β). "(analytic when λ = 0)" needs "if a minimizer exists" (fix F1). |
| Theorem 4.4 (disc algebra large) | VALID | Weights, compactness of {±1}^ℕ, per-scale use of Step 1, diagonal limits and sup-norm convergence all checked (§3.6). |
| §5 [failed] routes | N/A (no claim) | Correctly tagged [failed] / heuristic. Nothing in §3–§4 depends on §5. |
| §6.1 numerics | VALID (evidence) | Reproduced independently at λ > 0 with a different frequency split (§5.1). |
| §6.2 interpretation "consistent with Q ≳ β², i.e. exponent 2 being the truth for this step" | INVALID (interpretation only) | Admissible V give Q ≈ 1.25β⁴log²(1/β), so Q/β² → 0 (§5.2). Replace the sentence (fix F2). |
| §6.3 numerics (Hyp. 4.3) | VALID (weak evidence, one family) | |
| NOTE §3 item 3 wording | FIX | "solves the H^∞ coefficient problem with F ∈ BMOA": F is in BMOA, not H^∞ (fix F4). |
| NOTE §3 item 5, ledger L14 | FIX | Kislyakov reference confirmed (fix F3). L14 must drop the exponent-2 reading of the stress test (fix F2). |

---------------------------------------------------------------------------------------------------------------------

## 2. Interpretation checks against the source (NOTE §1–§2)

- **Question** (src L888–897, Part 5 "Concluding remarks (written a year later)"): "even a simpler question about ``largeness''
  of X=H^∞(𝔻) in H=H²(𝔻) remains unanswered". The question is "simpler" than the U(𝕋) question, which is stated for systems with
  the real-coefficient Bessel bound and a trivial necessary condition. So the natural reading is: for every system in H² with
  the a priori Bessel bound and the trivial necessary condition ‖ψ_j‖_{(H^∞)*} ≥ β (src L313–314: "In general it is
  ‖ψ_j‖_{X*} ≥ β > 0"), is H^∞ large? Statement (Q) of NOTE §2 is exactly this.
- **Readings covered by Corollary 3.8.**
  - Real or complex Bessel: the proof uses only (H1) ‖Σε_ja_jψ_j‖ ≤ 1 and (H2) ‖ψ_j‖ ≤ 1.
  - ψ_j ∈ L²(𝕋) rather than H²: Lemma 1.2.
  - Orthonormal systems: a special case.
  - Bilinear pairing ∫Fψ_j dm: apply the theorem to \barψ_j.
  - Uniform constant: C(β) = (π/2)K₀β^{−4}, independent of the system, of n, and of (a_j).
  - Since (N_β) is necessary (NOTE A3), the result gives a characterization: for a (B_ℝ) system, H^∞ is large if and only if
    inf_j ‖ψ_j‖_* > 0.
- **L¹ reading of the necessary condition** (‖ψ_j‖_1 ≥ β instead of ‖ψ_j‖_* ≥ β; not the source's condition, recorded for
  completeness). Write \barψ = P_{≤0}u with u = \barψ − h and h ∈ H¹_0. Kolmogorov's weak-(1,1) bound for the Riesz projection,
  together with ‖ψ‖_2 ≤ 1, gives ‖ψ‖_1 ≤ 2ε(1 + log(1/ε)) with ε = C‖u‖_1. Hence ‖ψ‖_* ≥ cβ/log(e/β), and Corollary 3.8 gives
  C ≲ β^{−4}log⁴(e/β).
  - The log loss in ‖ψ‖_* versus ‖ψ‖_1 does occur: ψ = δ^{−1/2}P_+1_I with m(I) = δ has ‖ψ‖_2 ≤ 1, ‖ψ‖_* ≤ δ^{1/2}, and
    ‖ψ‖_1 ≍ δ^{1/2}log(1/δ).
  - This is an audit remark (sketch), not needed for N140.

---------------------------------------------------------------------------------------------------------------------

## 3. Detailed line-by-line checks

### 3.1 §1 (preliminaries)
- **Lemma 1.1(a)–(b).** Y = H¹_0 is closed in L¹, and Y^⊥ = H^∞ under ∫fh dm. The test h = z^n kills f̂(−n) for n ≥ 1;
  conversely ∫fh = (fh)(0) = 0. Hahn–Banach gives dist = max over the ball of Y^⊥, and the maximum is attained. Correct.
- **Lemma 1.1(c).** f_r ∈ A, ‖f_r‖_∞ ≤ ‖f‖_∞, and ⟨f_r,ψ⟩ = Σ_{n≥0} r^n f̂(n)\overline{ψ̂(n)} → ⟨f,ψ⟩, dominated by
  Σ|f̂(n)ψ̂(n)| < ∞. Correct.
- **Lemma 1.1(d).** Correct.
- **Lemma 1.2.** ‖Σc_jP_+ψ_j‖ ≤ ‖Σc_jψ_j‖ for real c. Correct.
- **Prop. 1.3(a)**, realification T' = 𝕋 × {1,2}.
  - For real c: ‖Σc_jψ̃_j‖²_{L²(μ)} = ∫|Σc_jψ_j|².
  - ∫|ψ̃_j|dμ = 2^{−1/2}∫(|Re ψ_j| + |Im ψ_j|) ≥ 2^{−1/2}‖ψ_j‖_1.
  - Nazarov (src L325–333, p = ∞) with β' = β/√2 gives ‖G̃‖_∞ ≤ (3π/2)·2β^{−2} = 3πβ^{−2}.
  - G = (G̃₁ + iG̃₂)/√2 has |G| ≤ ‖G̃‖_∞, and Re⟨G,ψ_j⟩ = 2^{−1/2}∫(G̃₁Re ψ_j + G̃₂Im ψ_j) = ∫G̃ψ̃_j dμ.

  All correct.
- **Prop. 1.3(b).** Hollenbeck–Verbitsky (J. Funct. Anal. 175 (2000)): ‖P_+‖_p = 1/sin(π/p). Jordan's inequality gives
  sin(π/p) ≥ 2/p for p ≥ 2. Correct.

### 3.2 §2 (the convex function φ)
- **Lemma 2.1(iii).** Radial Hessian Φ₀''e_re_r^T + (Φ₀'/r)(I − e_re_r^T), with r/(1+r²) ≤ arctan r ≤ r, so
  (1+r²)^{−1} ≤ eigenvalues ≤ 1. Correct.
- **Lemma 2.1(v).** |z_s|² ≤ ((1−s)|z| + s|z'|)² ≤ (1−s)|z|² + s|z'|² ≤ |z|² + |z'|², and ∫_0^1(1−s)ds = ½. Correct.
- **Lemma 2.1(vi).** u(r) = log(1+r²) − r·arctan r has u' = r/(1+r²) − arctan r ≤ 0, so Φ₀(r)/r² decreases.
  (Φ₀/r)' = log(1+r²)/(2r²) > 0. Hence Φ₀(r) ≥ c₁min(r², r). Correct.
- **Gradient convention (hostile point "is |∇φ| ≤ π/2 right for the complex gradient?").** With the real inner product
  Re(z\bar w), the gradient is ∇φ = 2∂φ/∂\bar z = arctan(|z|)z/|z|. The first variation is d/dt φ(z + th)|₀ = Re(∇φ(z)\bar h),
  and this is the form used in Lemma 2.2 and Lemma 3.2(a). So |∇φ| = arctan|z| < π/2 is the right bound for the object G that
  appears in ⟨G,ψ_j⟩. A factor-2 convention error would have shown up in the identity check; the independent code (§5.1)
  uses this convention and reproduces Lemma 3.3 to 1e−9 to 1e−13.
- **Lemma 2.2.** Gâteaux differentiability: the difference quotients are dominated by (π/2)|h| ∈ L¹. The bound A(|g|) ≤ c₂
  follows from I(g) ≥ c₁A(|g|). Correct.

### 3.3 §3 (Theorem 3.1)
- **Lemma 3.2.**
  - Midpoint inequality J((k₁+k₂)/2) ≤ ½J(k₁) + ½J(k₂) − (λ/8)‖k₁−k₂‖²: convexity of I plus the parallelogram law.
    Correct.
  - Cauchy minimizing sequence, continuity, uniqueness: correct.
  - (a): real directional derivative Re⟨G+λk, κ⟩ = 0; K is a complex subspace, so iκ is admissible and the imaginary part
    vanishes too. Hence G + λk ∈ H², P_−G = −λk and F_λ = P_+G. Correct.
  - Not claimed, and not true in general: G is analytic (false for λ > 0), F_λ ∈ H^∞ (F_λ ∈ H² only).
- **Lemma 3.3.** Re-derived:
  - Φ_λ(f') − Φ_λ(f) = Re⟨G, g'−g⟩ + D_I + λRe⟨k, k'−k⟩ + (λ/2)‖k'−k‖².
  - With g'−g = (f'−f) + (k'−k): Re⟨G+λk, k'−k⟩ = 0, since k'−k ∈ K and G+λk ∈ H².
  - Re⟨G, f'−f⟩ = Re⟨F_λ, f'−f⟩ − λRe⟨k, f'−f⟩, and the last term vanishes since k ∈ K ⊥ H² ∋ f'−f.

  Exact. The identity uses f, f' ∈ H² (true: ψ_j ∈ H²).
- **Lemma 3.4.**
  - Maximality: 0 ≤ Φ_λ(f) − Φ_λ(f'_j). The term −(λ/2)‖k'−k‖² ≤ 0 is dropped in the right direction.
  - I(g) ≤ Φ_λ(f) ≤ I(f) ≤ ½‖f‖² ≤ ½, and the same for f'_j, which is again some f_ε.

  Correct.
- **Lemma 3.5.**
  - g'_j − g = −tψ_j + κ with κ ∈ K, and τ ∈ H^∞ ⊂ H² ⊥ K, so ⟨g'_j−g, τ⟩ = −t⟨ψ_j,τ⟩.
  - Cauchy–Schwarz with weight w = (1+V²)^{−1}, then D_I ≥ ½∫|g'−g|²w from Lemma 2.2.
  - Finiteness: V ∈ L² because g, g' ∈ L².

  Correct.
- **Lemma 3.6.**
  - log|O| = −log⁺(V/R) ∈ L¹ because V ∈ L¹, so O is a well-defined outer function in H^∞ with ‖O‖_∞ ≤ 1, boundary
    modulus min(1, R/V), and O(0) = e^{−L} > 0.
  - (a): case split V ≤ R or V > R. Correct.
  - (b): ‖O−1‖² = ‖O‖² − 2Re⟨O,1⟩ + 1 = ‖O‖² − 2e^{−L} + 1 ≤ 2(1 − e^{−L}) ≤ 2L. Then
    |⟨φ_ψ(O−1),ψ⟩| ≤ ‖O−1‖_2‖ψ‖_2 ≤ ‖O−1‖_2, and ⟨φ_ψ,ψ⟩ = ‖ψ‖_* ≥ β.

  Correct, elementary.
- **Lemma 3.7.**
  - (a): min(u²,R²) ≤ u² on {u < 1} and ≤ Ru on {u ≥ 1} (R ≥ 1). Correct.
  - (b): V ≤ √2max(u₁,u₂); log⁺(√2u/R) ≠ 0 forces u > R/√2 ≥ 1; and log x ≤ x/e. Correct.
  - Both bounds are attained per term by two-point laws u ∈ {0, x} with P(u = x) = c₂/x: x = R gives (a), x = eR/√2 gives (b).
    So the lemma cannot be improved; only the information fed into it can.
- **Step 1, constants.**
  - R = 16√2c₂/(eβ²) ≥ 9.48 ≥ √2, using β ≤ 1.
  - ‖O−1‖² ≤ 2·2√2c₂/(eR) = 4√2c₂/(eR) = β²/4, so |⟨τ,ψ_j⟩| ≥ β/2.
  - ∫|τ|²(1+V²) ≤ 1 + 2c₂R = 1 + 32√2c₂²/(eβ²) ≤ (K₀/4)β^{−2}, using β ≤ 1.
  - D_I ≥ (t²/2)(β²/4)(4β²/K₀) = 2a_j²β⁴/K₀. With Lemma 3.4: 2a_j|⟨F_λ,ψ_j⟩| ≥ 2a_j²β⁴/K₀, i.e.
    |⟨F_λ,ψ_j⟩| ≥ a_jβ⁴/K₀.
  - Numerically: c₁ = 0.4388246, c₂ = 1.1394172, 32√2c₂²/e = 21.6140, K₀ = 90.456, (π/2)K₀ = 142.09 < 143.

  All correct.
- **Step 2 (λ = 1/m → 0).**
  - |G_m| ≤ π/2.
  - ⟨G_m,ψ_j⟩ = ⟨F_λ,ψ_j⟩, because ⟨P_−G_m, ψ_j⟩ = 0.
  - (λ/2)‖k_m‖² ≤ Φ_λ(f) ≤ ½ gives ‖P_−G_m‖ = λ‖k_m‖ ≤ √λ.
  - Bounded in L², so a weakly convergent subsequence exists. P_− is weakly continuous and P_−G_m → 0 in norm, so P_−F* = 0.
  - {|G| ≤ π/2} is convex and norm-closed, hence weakly closed. ⟨G_m,ψ_j⟩ → ⟨F*,ψ_j⟩.
  - The sign pattern ε̄ = ε̄(λ) may change with λ. This is harmless: only the bounds pass to the limit.

  Correct.
- **Step 3.** Correct.
- **Hostile attempts that failed.**
  - Hidden dependence on n: K₀ is absolute.
  - Hidden use of complex Bessel, or of orthogonality: none.
  - Small a_j: the lower bound is linear in a_j.
  - R depending on V: it does not, and it could, since τ is chosen after g, g'.
  - The unknown anti-analytic difference k'_j − k: removed exactly by H² ⊥ K.
  - "F_λ bounded?": not needed; only G_m (bounded by π/2) and its weak limit are used.

### 3.4 Corollaries 3.8 and 3.10
- **Cor. 3.8.** C·B_{H^∞} = H² ∩ {|G| ≤ C} is convex and L²-closed, hence weakly closed. F_N ⇀ F along a subsequence, and
  |⟨F,ψ_j⟩| ≥ a_j for each fixed j. Correct; this is Nazarov's definition verbatim.
- **Cor. 3.10.**
  - β_j = ‖ψ_j‖_* ≤ 1 and R_j = 16√2c₂/(eβ_j²) ≥ √2.
  - Indices with β_j = 0 or a_j = 0 are trivial.
  - The bound |G_m| ≤ π/2 is β-free, so the weak limits keep every per-j bound.

  Correct.

### 3.5 §4.1–§4.3
- **§4.1.** (a): ⟨F,ψ_j⟩ = (1−|λ_j|²)^{1/2}F(λ_j), and ‖ψ_j‖_* = (1−|λ_j|²)^{1/2}. (b): ‖ψ_j‖_* ≥ ‖ψ_j‖²_2/M. (c): ‖z^j‖_* = 1.
  All correct.
- **§4.2.** (a): the single function ψ₁ ≡ β satisfies (B_ℝ) and ‖ψ₁‖_* = β, and |⟨F,ψ₁⟩| = β|F(0)|. (b): (B_ℝ) via
  ‖Σc_jψ_j‖ ≤ n^{−1/2}Σ|c_j| ≤ ‖c‖; (N_β) with β = (2n)^{−1/2}; F = 1 + iz gives |⟨F,ψ_j⟩| = n^{−1/2} = a_j. All correct.
- **§4.3.** Correct as a conditional statement. The heuristic bullet ("cannot do better than ≍ β^{−2} in the denominator") is
  confirmed quantitatively in §5.2.

### 3.6 Theorem 4.4 (disc algebra)
- **Step 0.**
  - D_r is a self-adjoint contraction on H², and D_r(B_{H^∞}) ⊂ B_A.
  - ‖D_rψ_j‖_* ≥ |⟨φ_{ψ_j}, D_rψ_j⟩| → ‖ψ_j‖_* ≥ β, so m(j) < ∞.
- **Step 1 (weights).**
  - S_1 = 1 and T_{m(j)} ≥ B_{m(j)}^θ ≥ b_j^{2θ} > 0.
  - Σ_ja_j² = (1−2θ)Σ_m(S_m − S_{m+1})S_m^{−2θ} ≤ (1−2θ)∫_0^1 s^{−2θ}ds = 1, since s^{−2θ} ≥ S_m^{−2θ} on (S_{m+1}, S_m].

  Correct.
- **Step 2.**
  - ε ↦ f_ε is continuous from {±1}^ℕ to L²: tails are bounded by 2(Σ_{j>N}a_j²)^{1/2}.
  - Ψ is continuous: |Ψ(ε) − Ψ(ε')| ≤ (π/2)‖f_ε − f_{ε'}‖_2, since Φ_λ is (π/2)-Lipschitz in L¹ and D_r is an L²
    contraction. So a maximizer exists.
  - Summing Lemma 3.3 over m with weights w_m is legitimate: absolutely convergent, each term ≤ ½ + π/2.
  - For m ≥ m(j), Step 1 of Theorem 3.1 applies verbatim to ψ = D_{r_m}ψ_j, with ‖ψ‖_2 ≤ 1, ‖ψ‖_* ≥ (1−η)β,
    I(g^{(m)}), I(g'^{(m)}_j) ≤ ½, and g'^{(m)}_j − g^{(m)} = −2ε̄_ja_jD_{r_m}ψ_j + κ with κ ∈ K. Step 1 is a pure lower bound
    for D_I and does not use maximality.
  - Hence Σ_m w_mD_I^{(m)} ≥ T_{m(j)}·2a_j²(1−η)⁴β⁴/K₀, and |c_j| ≥ (1−2θ)^{1/2}(1−η)⁴β⁴b_j/K₀.

  Correct.
- **Step 3.** Diagonal extraction over countably many m. Dominated convergence for the series in m: terms ≤ π/2, Σw_m = 1.
  The lower bound survives. Correct.
- **Step 4.** Σ_m w_mD_{r_m}F^{(m)} converges absolutely in sup norm; each term is in A with norm ≤ π/2, and A is closed.
  The pairing passes to the limit (L² convergence). Correct.
- **Conclusion.** A is large with any uniform constant C > (π/2)K₀β^{−4}. VALID.

---------------------------------------------------------------------------------------------------------------------

## 4. What is NOT proved (for the record; all correctly labelled in the constructor's file)
- Existence of a minimizer of k ↦ I(f + k) on K at λ = 0. I grows only linearly, so minimizing sequences are bounded in L¹
  but not obviously compact. It might follow from an F. and M. Riesz-type argument, but this is unproved and **not used**.
- The sharp exponent κ: 1 ≤ κ ≤ 4, and κ = 2 is conditional on Hypothesis 4.3.
- U(𝕋) (N139): not addressed.

---------------------------------------------------------------------------------------------------------------------

## 5. Independent numerics (evidence only)

### 5.1 Full pipeline of Theorem 3.1 at λ > 0 (`code_audit/pipeline_lambda.py`)
The constructor ran only λ = 0. This is an independent implementation at λ > 0.
- **Discrete model:** M = 256; analytic = frequencies 0..M/2, with the Nyquist frequency on the **analytic** side (the
  constructor put it on the anti-analytic side); anti-analytic = −(M/2−1)..−1.
- **Partial minimization:** L-BFGS with an analytic gradient, convention as in §3.2.
- **Dual norms:** convex program (CLARABEL).
- **Outer function:** discrete conjugate function.
- **Systems:** n = 6 functions, normalized to real synthesis norm 1, in three families: random (degree 12); normalized Szegő
  kernels at radius 0.93 with centres about 0.3 rad apart and random phases; P_+ of sparse random real spikes. Seeds 0 and 1; λ ∈ {10^{−1}, 10^{−2}, 10^{−3}}. That makes
  18 runs, with all 64 sign patterns per run.
- **Outputs:** `code_audit/pipeline_random_out.txt` and `code_audit/pipeline_kernels_spikes_out.txt`.

| Check (maximizing sign pattern) | Observed over all 18 runs | Proved |
|---|---|---|
| Euler–Lagrange residual ‖P_KG + λk‖ | ≤ 1.6e−8 | 0 |
| ‖P_KG‖ versus √λ | ≤ 2.6e−4 at λ = 1e−3 (√λ = 3.2e−2) | ≤ √λ |
| max\|G\| | 0.98–1.40 | < π/2 |
| Lemma 3.3 identity, absolute error | ≤ 1.0e−9 | 0 |
| min_j 2a_j\|⟨F_λ,ψ_j⟩\| / D_I(g'_j,g) | 1.034 (spikes) to 1.50 (kernels) | ≥ 1 |
| min_j D_I / (Lemma 3.5 right side with τ = P_an(φ_ψO)) | 1.71 to 9.3 | ≥ 1 |
| min_j \|⟨F_λ,ψ_j⟩\| / (a_jβ_j⁴/K₀) | 153 (random) to 11,220 (spikes) | ≥ 1 |
| I(g), A(\|g\|) | ≤ 0.328, ≤ 0.654 | ≤ ½, ≤ c₂ |

Discrete β_j ranged over 0.18–0.85. The minimum over all runs and indices of |⟨F_λ,ψ_j⟩|/(a_jβ_j²) was 1.22.

Limitation: in every run max|g| ≤ 5.9 < R, so the outer factor was trivial (O ≡ 1). The outer-function part (Lemmas 3.6–3.7) is
verified by proof only; it is elementary (§3.3), and Lemma 3.7 is sharp.

### 5.2 Sharpness of the weighted step (`code_audit/sharpness_Q.py`; output in `sharpness_Q_out.txt`)
Q(ψ,V) := min_{κ∈K}∫|ψ+κ|²/(1+V²) = sup_{τ∈H²}|⟨ψ,τ⟩|²/∫|τ|²(1+V²). This is exactly what Lemmas 3.5–3.7 bound from below by
β⁴/K₀.

**Test case.**
- ψ = normalized Szegő kernel at r, so β = (1−r²)^{1/2}.
- V = √2·H·1_I, with I an arc of measure ℓ centred at 1. This is |g| = |g'| = H·1_I.
- Szegő's infimum for the weight W = 1+V² gives the exact formula Q = exp(−∫log W·P_r dm) = (1+2H²)^{−ω}, where
  ω = (2/π)arctan(((1+r)/(1−r))tan(πℓ/2)) is the harmonic measure of I at r.

**Check of the formula.** A direct discrete weighted least-squares computation (M = 2048, r = 0.97) agrees:
1.9175e−3 vs 1.9176e−3, 2.2294e−3 vs 2.2399e−3, and 5.3856e−3 vs 5.3874e−3.

| 1−r | β | Part 1: H = c₂/ℓ (A(u) = c₂), min_ℓ Q/β⁴ | Part 3: ℓΦ₀(H) = ½ (I(u) = ½), min_ℓ Q/β⁴ | Part 3: Q/(β⁴log²(1/β)) | Part 3: Q/β² |
|---|---|---|---|---|---|
| 1e−2 | 0.141 | 0.709 | 4.85 | 1.27 | 9.7e−2 |
| 1e−4 | 0.0141 | 2.35 | 22.7 | 1.25 | 4.5e−3 |
| 1e−6 | 1.41e−3 | 5.10 | 54.2 | 1.26 | 1.1e−4 |
| 1e−8 | 1.41e−4 | 9.01 | 100.1 | 1.27 | 2.0e−6 |

The minimizing ℓ is ≍ (1−r).

**Conclusion.**
- Even with the full constraint I(|g|) = I(|g'|) = ½ that the proof has, Q can be as small as ≈ 1.25β⁴log²(1/β).
- So Lemmas 3.5–3.7 cannot give better than exponent 4 (up to log²) without further information on the actual optimizers.
- This refutes the reading of constructor §6.2 ("consistent with Q ≳ β²"). It does not affect validity, since 1/K₀ ≈ 0.011 is
  below every value in the table.
- Whether actual optimizers can realize such V is open. That is exactly Hypothesis 4.3 / NOTE gap (ii).

---------------------------------------------------------------------------------------------------------------------

## 6. Literature check

**Searches done.**
- OpenAlex: Nazarov's paper is not indexed, so cites: queries are impossible.
- zbMATH: the review Zbl 0908.42002, and its citing query (one entry).
- Math-Net.Ru: aa774, 11 citations; the list is not retrievable.
- Crossref: metadata and the 91 references of the published survey.
- arXiv API: abs:"coefficient problem" AND Hardy; Nazarov AND "coefficient problem"; plank AND analytic; "de Leeuw" AND
  Katznelson; and others.
- WebSearch: several queries on Nazarov / coefficient problem / H^∞ / disc algebra / cited-by.
- Semantic Scholar: rate-limited, no result.
- Sources of the survey and of two citing papers read in /tmp.

**Findings.**
1. **The question is open in the source**: "remains unanswered" (src L896–897).
2. **Verreault's survey** (Bull. Lond. Math. Soc. 58 (2026) e70230; arXiv:2203.05540, version of Oct. 2025): §5.3 presents
   Nazarov's theorem. The words "Hardy" and "H^∞" never occur in it. The survey is **silent** on the question; it neither
   lists it as open nor resolves it. The catalogue's "STILL OPEN" rests on the absence of later work, which this audit confirms.
3. **Citing works found**, none of which treats H^∞ for general Bessel systems:
   - K. Ball, *The complex plank problem*, Bull. LMS 33 (2001): complex Hilbert space;
   - F. Lust-Piquard, J. Funct. Anal. (1997): matrix and noncommutative versions, abstract coefficient problem;
   - V. V. Peller, arXiv:math/0703716 (2007): cites Nazarov next to Kislyakov's analytic de Leeuw–Kahane–Katznelson theorem;
   - J.-P. Kahane's chapter "Commutative harmonic analysis" in *A Panorama of Hungarian Mathematics* I;
   - C. Esser, S. Jaffard, B. Vedel, Theor. Probab. Math. Statist. 110 (2024): random wavelet series;
   - M. Saucedo, S. Tikhonov, arXiv:2503.14133 (2025): smoothness-space versions of de Leeuw–Kahane–Katznelson;
   - S. V. Bochkarev, Proc. Steklov Inst. Math. (2021), orthogonal series and the Carleman–Olevskii theorem (the only entry
     of the zbMATH citing query);
   - the survey above;
   - an engineering application of Nazarov's theorem (ICASSP 2019, coded apertures).
4. **Special case ψ_j = z^j is classical and stronger.** S. V. Kislyakov, *Fourier coefficients of boundary values of functions
   that are analytic in the disc and bidisc*, Trudy Mat. Inst. Steklov. 155 (1981) 77–94 gives the disc algebra with |f̂(n)| ≥ a_n;
   see also Kislyakov, Ann. Inst. Fourier 38 (1988) 147–183, and the use in Peller 2007, Lemma "kis".
5. **Banach-space structure of H^∞** (Bourgain 1984: L¹/H¹_0 has cotype 2; H^∞ and A satisfy Grothendieck-type theorems)
   predates Nazarov's remark, so in the author's view it did not settle the question.
   - The Grothendieck/Maurey route that gives Ball's L¹ corollary of Nazarov's theorem reduces, for H^∞, to a weighted Hardy
     space rather than to L². We know of no abstract argument that settles the H^∞ case.
6. **Techniques.**
   - Outer functions with prescribed modulus min(1, R/V) as cutoffs: standard (Garnett, Ch. II; used throughout Bourgain's and
     Kislyakov's correction theorems).
   - Partial minimization over the anti-analytic part, i.e. the L¹/H¹_0 ↔ H^∞ duality, with an Euler–Lagrange equation that
     makes the gradient analytic: in the spirit of classical H^p extremal problems (Macintyre–Rogosinski–Shapiro–Havinson
     duality).
   - Weighted Szegő infimum (used in this audit only): classical.
   - Combining these with Bang–Nazarov sign maximization, a smooth inf-projected functional, and bounded analytic test
     functions in the second-order term: **not found** in the literature.

**Literature verdicts.**
- Theorem 3.1 / Corollary 3.8 (H^∞ large, uniform C(β) ≲ β^{−4}) and Theorem 4.4 (disc algebra): **NEW AS FAR AS WE CAN TELL**.
  They answer N140 affirmatively if the blind reconstruction agrees.
- Case z^j: **KNOWN** (Kislyakov 1981; stronger).
- Prop. 1.3: **KNOWN IN SUBSTANCE** (Nazarov + Riesz projection).
- §4.1(a) kernels: trivial.
- Mechanism: **PARTLY KNOWN** ingredients (outer cutoffs, L¹/H¹_0 duality), **NEW** combination.

---------------------------------------------------------------------------------------------------------------------

## 7. Required fixes (all minor and fully specified; none changes a proof or a constant)

- **F1 (λ = 0 statements).**
  - Header lines 8–9 and Remark 3.9 bullet 1: replace "The gradient of the inf-projection is automatically analytic and
    bounded" / "Its gradient at f is ∇φ(f + k_opt), which is automatically analytic (Lemma 3.2(a) with λ = 0) and bounded by
    π/2" with: "For λ > 0 the minimizer exists (Lemma 3.2). G = ∇φ(g) satisfies |G| ≤ π/2 but has anti-analytic part
    P_−G = −λk with ‖P_−G‖_2 ≤ √λ, and F_λ = P_+G lies in H² but need not be bounded. Analyticity and boundedness hold for
    weak limits as λ → 0 (Step 2). Existence of a minimizer at λ = 0 is not claimed and not used."
  - In §4.3, change "(analytic when λ = 0)" to "(analytic when λ = 0, if a minimizer exists)".
- **F2 (§6.2 and ledger L14).**
  - Replace "The observed values are consistent with Q ≳ β², i.e. with exponent 2 being the truth for this step" with: "These
    values do not indicate exponent 2. For ψ the normalized Szegő kernel and V = √2H·1_I with I(|g|) = I(|g'|) = ½, one has
    min Q ≈ 1.25β⁴log²(1/β) (audit_hostile.md §5.2). So Lemmas 3.5–3.7 with only I ≤ ½ cannot beat exponent 4 up to log², and
    exponent 2 needs information on the actual optimizers (Hyp. 4.3)."
  - In NOTE ledger L14, drop the exponent-2 reading of the stress test.
- **F3 (Kislyakov reference).** In NOTE §3 item 5 and constructor §4.1(c), replace "cited from memory" with S. V. Kislyakov,
  Trudy Mat. Inst. Steklov. 155 (1981) 77–94 (Russian).
- **F4 (NOTE §3 item 3).** Change "solves the H^∞ coefficient problem with F ∈ BMOA" to "solves the coefficient problem with
  F ∈ BMOA (not necessarily bounded)".
- **F5 (optional remark after Cor. 3.8).**
  - For (B_ℝ) systems, H^∞ (and A) is large if and only if inf_j‖ψ_j‖_* > 0.
  - Under the L¹ reading ‖ψ_j‖_1 ≥ β, one gets ‖ψ_j‖_* ≳ β/log(e/β) and C ≲ β^{−4}log⁴(e/β); the log loss in the comparison
    is attained (§2).
- **F6 (novelty wording).** Remark 3.9 bullet 3 and NOTE §3 item 7 should cite §6 of this audit:
  - the survey is silent on H^∞, rather than listing it open;
  - no later resolution was found;
  - the z^j case is Kislyakov 1981;
  - the combination of ingredients is new as far as we can tell.

**For the blind reconstructor** (per ROLES.md, still required). The steps carrying the weight are:
- Lemma 3.2(a): the complex-subspace step;
- Lemma 3.3: orthogonality of H² and K, with f, f' ∈ H²;
- Lemma 3.5: H^∞ ⊥ K removes the unknown k'_j − k exactly;
- Lemma 3.6: properties of the outer function, and ‖O−1‖² ≤ 2L;
- Step 2: weak closedness of the bounded part of H²;
- Theorem 4.4 Step 2: compactness of {±1}^ℕ and continuity of Ψ.
