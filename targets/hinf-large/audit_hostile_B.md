STATUS (2026-12-08 10:45 UTC): FINAL — hostile audit B, with literature check, of
`constructor_B.md` (417 lines, md5 prefix ebd24eb5d025, STATUS line stamped 2026-12-08 10:25 UTC, file mtime 10:08 UTC).
**No fatal error found.** Lemma B.1, Corollary B.2, Lemma B.4, Theorem B.3 (C_*(β) ≤ 27.09β^{−2}, and ≤ 24.19β^{−2}),
Corollaries B.4 and B.5 and Proposition B.10 are VALID as proved. The document as a whole is VALID WITH FIXES. The fixes are
expository, concern credit, correct a ledger status, or concern side claims of §7. None touches the proof of Theorem B.3.
The status "[open]" of Remark B.9 (Hypothesis 4.3) is obsolete. The same Euler–Lagrange identity, tested against every zⁿ,
gives a uniform L² bound (Lemma L2 of blind reconstruction B, re-derived here). The paper's own Remark 9.3 then gives order
β^{−2}, which independently corroborates the exponent (fix F9). Literature: exponent 2 for H^∞ is new as far as we can
tell. Proposition B.10 is known in substance (Nazarov's Remark 1; paper Prop. 1.7(b)). Under ROLES.md a blind
reconstruction is still required before B1–B5 count as proved. Blind reconstruction B (level 1, statements E1–E4) was
recorded while this audit ran; its comparison with this audit is left to the coordinator.

# Hostile audit B — hinf-large (N140 / P014-Q2), second pass: the exponent

Audited: `constructor_B.md` §0–§9. From `code_B/`, `constants_B.py` and `apriori_B.py` were read; no `code_B` script was
rerun, because the independent code below covers the same claims. Reference: the final paper `paper/hinf-large/main.tex`
("paper"), numbered as in constructor_B L8–11. "Hypothesis 4.3" is the hypothesis of constructor_A §4.3, which is the
hypothesis of paper Remark 9.3. Independent code: `code_auditB/` (single-threaded, run with `taskset`, about 50 KB). Sources:
Nazarov's AMS-TeX draft `coe.tex` and the survey source, both kept in `/tmp` only.

Notation as in the constructor's file. X_R(u) = ∫(u − R)_+ dm. N(x) = m{v > x}. The paper's functional is φ' = arctan.
Φ_{α,s} is the new functional, with φ'' = ω_{α,s} = (1 + r²/s²)^{−α}.

Scope. The paper's own lemmas were audited in pass 1 (`audit_hostile.md`). Here only their transfer to the assumptions (G)
is checked (§2.2), together with every new statement of constructor B. Not audited: Remark B.7 (a sketch, unused) and the
`code_B` scripts as code (their claims are evidence only, and §3 re-tests them independently).

---------------------------------------------------------------------------------------------------------------------

## 1. Verdict table

| Item | Verdict | Comment / fix |
|---|---|---|
| (G) and Lemma 1.1 (G1)–(G5) | VALID WITH FIXES | All five re-derived. "At z = 0 the Hessian is the identity" (L56) needs ω(0) = 1. In general the Hessian there is ω(0)I, which is all (G2) needs (fix F1). |
| Φ_{α,s} satisfies (G), C^∞ (L77–85) | VALID | ω_{α,s} is even and real-analytic, ω(0) = 1, decreasing, ≤ 1. M_φ = s m_α < ∞ iff α > ½. m_α closed form checked to 15 digits. |
| Transfer of paper Lemmas 3.2, 4.2–4.6(ii), §4.8, Lemma 4.9 (L61–74) | VALID | Each proof uses only convexity, C², \|∇Φ\| < M_φ, (G3), (G4) and H² ⊥ K. Splitting identity and the weighted Cauchy–Schwarz form of Lemma 4.5 re-derived (§2.2). |
| Lemma B.1(a), the Euler–Lagrange equation tested against F_λ(O − 1) | VALID | Test function in H² (not bounded, which is not needed). Identity (3.1) exact. All integrals absolutely convergent. Signs re-checked. |
| Lemma B.1(b), weak-L² tails | VALID | Uniform in λ: the only λ-dependence is the additive 8√λ‖f‖²/φ'(R). Never violated numerically (worst ratio 0.158 over 20 input/functional pairs, Szegő kernels included). Weaker than the uniform L² bound that the same identity gives (§2.9). |
| Cor. B.2, moment bound | VALID | Layer cake and integration by parts legitimate (X_x Lipschitz, X' = −N a.e.). σ_α independent of s by scaling. The integral is finite iff α < 1. |
| Lemma B.4, new key estimate | VALID | The defect bound equals θ²b₀²/4 + 3θ²b₀²/4 exactly (checked symbolically and numerically). Pointwise weight bound for V > Y, and subadditivity, correct. |
| Thm. B.3: C_*(β) ≤ s m_α(1 + 2σ_α/s²)β^{−2} | VALID | Y and λ₀ depend only on (α, s, θ, β). The limit λ → 0, countable J and θ → 0 are correct. Proves the real-part form. |
| Constants 27.09 (α = ¾) and 24.19 (α = 0.8407) | VALID | Recomputed independently: σ_{3/4} = 13.3375433, C = 27.0847690. Upper bound by monotone Riemann sums plus explicit tail: C ≤ 27.08492. Optimum α = 0.84067, C = 24.18133. |
| Cor. B.4, non-uniform version | VALID WITH FIXES | m_α√(2σ_α) = 13.54238 ≤ 13.543. The §0 table says 13.55 (fix F4). |
| Cor. B.5, disc algebra | VALID | b₀ = (1−η)β makes Y and λ₀ uniform in j and k. D_r is a contraction of H². λ_i = min(1/i, λ₀). |
| Remark B.6 (arctan plus Lemma B.1: log loss) | VALID | Constant re-derived: 2π(33 + 2c₂) = 221.66 ≤ 222 and 64π = 201.06 ≤ 202. The term "c₂ + 16" can be c₂ + 8 (loose; no fix needed). |
| Remark B.7 (β^{−5/2}) | NOT AUDITED | Sketch, not used, correctly tagged. It must not enter the ledger as proved. |
| Remark B.8 | VALID | 0.10667776 + 5.2602581·(3·10^{−4}) = 0.10825584 < 0.10830989. The margin is 5.4·10^{−5}, small but real. |
| Remark B.9; "Hypothesis 4.3 is no longer needed" | VALID; status of B.9 obsolete | Theorem B.3 never uses a uniform L² bound on the minimizers, so "not needed" is correct. But the hypothesis is not open. Testing the constructor's own identity (3.1) against every zⁿ gives ‖g‖₂² ≤ 2M_φ²‖f‖²/φ'(1)² + 1/(2φ(1)), uniformly in λ (§2.9). This is Lemma L2 of blind reconstruction B, recorded while this audit ran, and re-derived here. Fix F9. |
| Prop. B.10, real-part lower bound | VALID; KNOWN IN SUBSTANCE | Fix F2: credit Nazarov's Remark 1 (coe.tex L336–370) and paper Prop. 1.7(b). What is new is the remark that the real-part form constrains every F ∈ H^∞, and the value β = (3/(2n))^{1/2} in place of n^{−1/2}. |
| The profile ω = (1 + r²)^{−α} | VALID; credit missing | It is Nazarov's L^p functional Φ'' = (1+x²)^{2/p−1} with α = 1 − 2/p (coe.tex L410–442); α = ¾ is p = 8. Its use here (bounded gradient for α > ½, integrable against weak-L² tails for α < 1) differs from Nazarov's. Fix F3. |
| §7(a), (b) | VALID | |
| §7(c), "local certificates are quadratic" | VALID WITH FIXES | Q_ω(ψ,V) ≤ ‖P_+ψ‖₂² is proved. The add-on "with ‖F‖_∞ ≤ M_φ at best C ≍ β^{−2}" is not proved for all functionals and scales (§2.11). Fix F5. |
| (ME_γ), lower bounds for the modulus form, §9 | VALID as stated (open) | "The exponent κ" is never defined (fix F6). |
| §8 numerics | VALID as evidence | Corroborated by independent code with a different grid, Nyquist placement and inputs (§3). |

---------------------------------------------------------------------------------------------------------------------

## 2. Detailed checks

### 2.1 (G) and Lemma 1.1

- (G1). ∇Φ(z) = φ'(|z|)z/|z|, and φ'(r) = ∫_0^r ω ∈ (0, M_φ) because ω > 0. Hence φ' is strictly increasing. ✓
- (G2). The eigenvalues are ω(r) (radial) and φ'(r)/r (tangential). Since ω is nonincreasing and ≤ 1,
  ω(r) ≤ r^{−1}∫_0^r ω ≤ 1. At z = 0, ∇²Φ(0) = ω(0)I, because Φ ∈ C² and φ'(r)/r → ω(0). This equals I only when ω(0) = 1,
  which holds for Φ_{α,s} and for arctan (fix F1).
- (G3). Taylor expansion at 0 with ∇²Φ ≤ I; Φ ≥ 0 by convexity. ✓
- (G4). D_Φ(z',z) = ∫_0^1(1−t)∇²Φ(z_t)[z'−z]²dt with |z_t| ≤ max(|z|,|z'|) ≤ (|z|²+|z'|²)^{1/2}. Then use that ω is
  nonincreasing, and ∫_0^1(1−t)dt = ½. ✓
- (G5). φ(r)/r² = ∫_0^1(1−t)ω(rt)dt is nonincreasing, which gives r ≤ 1. φ(r)/r is nondecreasing, which gives r ≥ 1. ✓
- Φ_{α,s}. ω_{α,s} is even and real-analytic, with ω(0) = 1. It is strictly decreasing on [0,∞), and 0 < ω ≤ 1.
  M_φ = s m_α, where m_α = ∫_0^∞(1+t²)^{−α}dt = ½B(½, α−½) = (√π/2)Γ(α−½)/Γ(α) is finite iff α > ½. Smoothness: φ even and
  real-analytic gives φ(r) = h(r²) with h real-analytic near 0, so Φ(z) = h(|z|²) near 0. ✓

### 2.2 Transfer of the paper's lemmas to functionals satisfying (G)

- *Lemma 3.2.* Lipschitz with constant M_φ; Gâteaux derivative by dominated convergence (difference quotients ≤ M_φ|h|);
  Br ≥ ½∫|g'−g|²ω(V) from (G4). ✓
- *Lemma 4.2.* J_f is strictly convex, continuous and coercive on K, so the minimizer exists and is unique. Euler–Lagrange:
  Re⟨G + λk, h⟩ = 0 for all h ∈ K, so F_λ := G + λk ∈ H² and P_−G = −λk. Comparing with k = 0 gives (λ/2)‖k‖² ≤ I(f) ≤ ½‖f‖².
  So ‖P_−G‖ = λ‖k‖ ≤ √λ‖f‖. ✓
- *Lemma 4.3, splitting identity.* With g' = f' + k', I(g') = I(g) + Re⟨G, g'−g⟩ + Br(g',g) and
  (λ/2)‖k'‖² = (λ/2)‖k‖² + λRe⟨k, k'−k⟩ + (λ/2)‖k'−k‖². Using F_λ ⊥ K and k ⊥ H²,
  Ψ_λ(f') = Ψ_λ(f) + Re⟨F_λ, f'−f⟩ + Br(g',g) + (λ/2)‖k'−k‖². This uses only differentiability and convexity. ✓
- *Lemma 4.4.* With f'_j − f = −2ε̄_ja_jψ_j and Ψ_λ(f) ≥ Ψ_λ(f'_j): 2a_jε̄_jRe⟨F_λ,ψ_j⟩ ≥ Br(g'_j,g). ✓
- *Lemma 4.5, general form.* τ ∈ H^∞ ⊂ H² is orthogonal to h ∈ K, so |t||⟨τ,ψ⟩| = |⟨τ, g'−g⟩|. By weighted
  Cauchy–Schwarz this is ≤ (∫|g'−g|²ω(V))^{1/2}(∫|τ|²ω(V)^{−1})^{1/2}. The second factor is finite because
  ω_{α,s}(V)^{−1} = (1+V²/s²)^α ≤ 1 + V²/s² ∈ L¹. ✓
- *Lemma 4.6(ii).* It does not involve Φ. The norming function exists by weak-* compactness of B_{H^∞}, since ⟨·,ψ⟩ is
  weak-* continuous for ψ ∈ H² ⊂ L¹. ✓
- *§4.8 and Lemma 4.9.* |G| ≤ M_φ pointwise, ‖P_−G‖ → 0, and ⟨G,ψ⟩ = ⟨F_λ,ψ⟩ for ψ ∈ H². The weak L²-limits lie in M_φB_{H^∞}
  (a closed convex set, together with the closed subspace H²). Lemma 4.9 is functional-independent. ✓
- *Analyticity.* For λ > 0 the gradient G itself is not analytic; only F_λ = G + λk is. The constructor uses only
  ⟨G,ψ⟩ = ⟨F_λ,ψ⟩ and analyticity of the weak limits, never analyticity of G. ✓

### 2.3 Lemma B.1 (audit target (i))

*Test function.* H = F_λ(O − 1) ∈ H², since F_λ ∈ H² and O − 1 ∈ H^∞ (H²·H^∞ ⊂ H²). H is not bounded, and need not be: (3.1)
is an identity between L² inner products. ⟨g,H⟩ − ⟨f,H⟩ = ⟨k,H⟩ = 0 because k ∈ K = L² ⊖ H². ✓

*Expansion and signs.* ⟨g,H⟩ = ∫g\bar G(\bar O − 1) + λ∫f\bar k(\bar O − 1) + λ∫|k|²(\bar O − 1). Every integrand is in L¹:
|g\bar G| ≤ M_φ|g|, and f\bar k, |k|² ∈ L¹. g\bar G = |g|φ'(|g|) ≥ 0 by (G1). Re(\bar O − 1) = −(1 − Re O). So
Re⟨g,H⟩ = −∫|g|φ'(|g|)(1−Re O) − λ∫|k|²(1−Re O) + λRe∫f\bar k(\bar O−1). Equating with Re⟨f,H⟩ gives the displayed
identity (L118). ✓

*Bounds.* |λ∫f\bar k(\bar O−1)| ≤ 2λ‖f‖‖k‖. |⟨f,G(O−1)⟩| ≤ ‖f‖‖G‖_∞‖O−1‖₂. |λ⟨f,k(O−1)⟩| ≤ 2λ‖f‖‖k‖. And λ‖k‖ ≤ √λ‖f‖. Total
M_φ‖f‖‖1−O‖ + 4√λ‖f‖². ✓

*Part (b).* log⁺(|g|/R) ≤ |g|/R ∈ L¹, so O exists, with O(0) = exp(−∫log⁺(|g|/R)) > 0. Since Re O ≤ |O| = min(1, R/|g|),
1 − Re O ≥ (1 − R/|g|)_+. So ∫|g|φ'(|g|)(1−Re O) ≥ ∫φ'(|g|)(|g|−R)_+ ≥ φ'(R)X_R, since φ' is increasing. Also
‖1−O‖² = 1 − 2O(0) + ‖O‖² ≤ 2(1 − O(0)) ≤ 2∫log⁺(|g|/R) ≤ 2X_R/R. Solving the quadratic inequality:
X ≤ (b + (b² + 4φ'c)^{1/2})²/(4φ'²) ≤ b²/φ'² + 2c/φ'. ✓

*Uniformity in λ.* M_φ, φ'(R) and ‖f‖ do not depend on λ. The additive 8√λ‖f‖²/φ'(R) vanishes as λ → 0 for every fixed
R. This is exactly what Lemma B.4 needs, because there R = Y/√2 is fixed before λ → 0. ✓

*Attempts to break it.*
1. *The configuration of paper Remark 9.2* (u = H1_E, m(E) = ℓ → 0, I(u) = ½). For arctan this is Remark B.8, re-checked
   (§2.9). The same holds for Φ_{α,s}. φ_{α,s}(H) ≤ s m_α H gives H ≥ 1/(2s m_α ℓ), so X_R(u) ≥ 1/(2s m_α) − Rℓ. Lemma B.1(b)
   gives X_R ≤ 2m_α²/(p_α(R/s)²R) + o_λ(1) → 0 as R → ∞. So u = |g| is impossible for small ℓ.
2. *The Szegő kernel* ψ_r = (1−r²)^{1/2}/(1−rz) (the ψ of Remark 9.2), used as input f, at r = 0.9, 0.99, 0.998: max|g| up
   to 46, with X_R at most 0.085 × the bound (s = 1).
3. *Spikes P₊(1_{arc})* of width 1–16 grid cells, half-order kernels, multi-kernels with random phases, nested spikes, and a
   kernel plus a spike at the same point. Worst X_R/bound 0.158. Worst LHS/RHS of (a) 0.664, over 11 test functions O. The
   1/R shape of the bound is approached by the narrowest spikes.
No input came within a factor of 6 of violating (b), or within a factor of 1.5 of violating (a).

### 2.4 Corollary B.2 (audit target (iii))

- (4.1). ∫_{v>1}v = N(1) + X_1, and s²q_α(1)∫min(v,v²) ≤ I(g) ≤ ½ by (G5). ✓
- (4.2). X_x(v) = X_{sx}(|g|)/s, φ'(sx) = s p_α(x) and M_φ = s m_α. Substituting gives ε b_α(x) + 8ε√λ/p_α(x). ✓
- *Layer cake.* For v > 1, Ψ(min(v,Y')) = Ψ(1) + ∫_1^{Y'}Ψ'(x)1_{x<v}dx. Tonelli gives Ψ(1)N(1) + ∫_1^{Y'}Ψ'N. Integration by
  parts is legitimate because X_x = ∫_x^∞N is Lipschitz and X' = −N a.e. The boundary term −Ψ'(Y')X_{Y'} ≤ 0 is dropped. ✓
- *Ψ_α(x) ≤ (2^α−1)x² on [0,1].* Ψ_α(x)/x² is nonincreasing because y ↦ (1+y)^α − 1 is concave and vanishes at 0. ✓
- *Step (iv).* (2^α−1)(εA₁ − X_1) + α2^αX_1 = (2^α−1)εA₁ + (1 − (1−α)2^α)X_1. Here 0 < 1 − (1−α)2^α ≤ 1 on (½,1), because
  (1−α)2^α is decreasing and equals 2^{−1/2} at α = ½. Then min(a, b + c) ≤ min(a, b) + c. The two error terms add up to at
  most 8ε√λ(1 + Ψ'(Y'))/p_α(1) = εe. ✓
- *Finiteness.* Ψ''(x)b(x) ~ 2α(2α−1)x^{2α−2}·2/x as x → ∞, so ∫_1^∞Ψ''b < ∞ iff α < 1. For α = 1 the integral diverges
  logarithmically, which is the log of Remark B.6. ✓
- *Scaling.* By (4.1)–(4.2) everything scales with ε = s^{−2}, so σ_α does not depend on s. Consistency check: for s → ∞,
  ∫Ψ(v) ≈ α‖g‖²/s²; for s → 0, ∫Ψ(v) ≈ s^{−2α}∫|g|^{2α} ≤ s^{−2}·O(1). ✓
- *min(A₁, B₁) = A₁* for every α tested (B₁ = 19.92 ≫ A₁ = 1.105 at α = ¾). With it, σ_α = α2^αA₁ + ∫_1^∞Ψ''b.

### 2.5 Lemma B.4 (audit target (ii))

- *Defect.* V ≤ √2 max(u₁,u₂), so log⁺(V/Y) ≤ Σ_i(√2u_i/Y − 1)_+ and ∫(√2u_i/Y − 1)_+ = (√2/Y)X_{Y/√2}(u_i). Lemma B.1(b) at
  R = Y/√2 ≥ s, with φ'(R) ≥ φ'(s) = s p_α(1), gives X ≤ 2√2m²/(p(1)²Y) + 8√λ/(s p(1)). Hence
  ‖1−O‖² ≤ 16m²/(p(1)²Y²) + 32√2√λ/(s p(1)Y). The first term is ≤ θ²b₀²/4 iff Y ≥ 8m/(p(1)θb₀). The second is ≤ 3θ²b₀²/4
  iff λ ≤ λ₀. Both are exact (code: 0.000441 = θ²b₀² at λ = λ₀, θ = 0.3, b₀ = 0.07). ✓
- *Lower bound for the pairing.* |⟨τ,ψ⟩| ≥ b − ‖1−O‖‖ψ‖ ≥ b − θb₀ ≥ (1−θ)b, since b₀ ≤ b and ‖ψ‖ ≤ 1. ✓
- *Weight for V ≤ Y.* |τ| ≤ 1 and ω(V)^{−1} = 1 + Ψ(V/s). ✓
- *Weight for V > Y.* |τ|² ≤ Y²/V², so |τ|²ω^{−1} ≤ Y²(1+V²/s²)^α V^{−2}. The function x ↦ (1+x²/s²)^α x^{−2} =
  (x^{−2/α} + s^{−2}x^{2−2/α})^α is nonincreasing, because both exponents are negative for α < 1. So the bound is at most
  (1+Y²/s²)^α = 1 + Ψ(Y/s). ✓
- *Subadditivity.* y ↦ (1+y)^α − 1 is concave, increasing and vanishes at 0, hence subadditive. Also
  min(V,Y)² ≤ min(u₁,Y)² + min(u₂,Y)². If V ≤ Y, then u_i ≤ Y and both sides equal V². If V > Y and some u_i ≥ Y, the right
  side is ≥ Y². If V > Y and both u_i < Y, the right side is V² > Y². ✓
- *Corollary B.2 for g and g'.* Both are λ-minimizers of inputs of norm ≤ 1. Y' = Y/s ≥ √2 ≥ 1. ✓
- *Quantifiers.* Y and λ₀ depend on (α, s, θ, b₀) only, not on f, ψ or t. ✓

### 2.6 Theorem B.3

- *Finite J.* Lemma B.4 with ψ = ψ_j, t = 2ε̄_ja_j and b₀ = β gives Br ≥ 2a_j²(1−θ)²b_j²/D_λ. Lemma 4.4 then gives
  ε̄_jRe⟨F_λ,ψ_j⟩ ≥ a_j(1−θ)²b_j²/D_λ. ‖f'_j‖ ≤ 1 holds because f'_j is another signed sum. ✓
- *λ → 0.* G_i is bounded in L^∞ by s m_α and ‖P_−G_i‖ ≤ √λ_i. A weak-L² limit F* lies in H^∞ with ‖F*‖_∞ ≤ s m_α, and
  ⟨F*,ψ_j⟩ = lim⟨F_{λ_i},ψ_j⟩. The maximizing signs may change with i; the statement uses |Re⟨F*,ψ_j⟩| only, and for finite J a
  subsequence with constant signs exists anyway. e(λ_i, Y/s) → 0 for fixed Y. ✓
- *Countable J; θ → 0.* The finite bound does not depend on n, so Lemma 4.9 applies. Then weak-* compactness as θ → 0:
  Re⟨·,ψ_j⟩ is weak-* continuous, so the inequalities |Re⟨F_θ,ψ_j⟩| ≥ a_j pass to the limit. ✓
- *Where the hypotheses enter* (L223–225). Correct. (B_ℝ) enters only through ‖f‖, ‖f'_j‖ ≤ 1 and ‖ψ_j‖ ≤ 1, and (N_β) only
  through b_j ≥ β.
- *Constants.* Minimizing s m(1 + 2σ/s²) over s gives s = √(2σ) and C = 2m√(2σ). Independent values are in §3.1.
- *Sanity checks.* For β = √3/2: 0.675·(4/3) − 0.451 = 0.449 ≤ C_*^{Re} ≤ 36.1. Nazarov's real L^∞ constant is
  (3π/2)β^{−2} ≈ 4.71β^{−2} (paper §1, the display of Nazarov's theorem), so 24.19β^{−2} for the harder analytic problem
  is plausible. The two extreme
  regimes s → 0 and s → ∞ blow up, as they must.

### 2.7 Corollary B.4

b₀ := ‖ψ_j‖_* ≤ ‖ψ_j‖₁ ≤ ‖ψ_j‖₂ ≤ 1 is admissible. With finitely many j, λ ≤ min_j λ₀(j) is positive, and D_λ(j) →
1 + 2σ/s² for each j. The limits λ → 0, θ → 0 and Lemma 4.9 are as in Theorem B.3. With s = √(2σ): ‖F‖ ≤ m√(2σ) = 13.54238 and
1 + 2σ/s² = 2. Indices with a_j = 0 or ‖ψ_j‖_* = 0 are trivial. ✓ Only the rounding 13.55 in the §0 table differs from 13.543
in the statement (fix F4; both are valid upper bounds).

### 2.8 Corollary B.5 (audit target (vi))

Steps 0–3 of the paper's proof of Theorem 5.1 were re-read in this pass. Lemma 4.8 enters only in Step 2, for k ≥ k(j) with
b = ‖D_{r_k}ψ_j‖_* ≥ (1−η)β. Step 1 uses only that Ψ_λ is Lipschitz and 0 ≤ Ψ_λ(D_rf) ≤ ½. Step 3 uses only |G| ≤ M_φ and
‖P_−G‖ ≤ √λ. So the three changes listed are the only ones needed, and they are correct. The new (5.2) carries
(1−θ)²(1−η)²β² in place of (1−η)⁴β⁴/K₀. M_φ replaces π/2 everywhere (Lipschitz constant of I and
Ψ_λ; bounds for |G^{(k)}| and ‖H‖_∞). b₀ = (1−η)β makes Y and λ₀ independent of j and k. D_{r_k} is a contraction of H², so
‖D_{r_k}f‖, ‖D_{r_k}f'_j‖, ‖D_{r_k}ψ_j‖ ≤ 1, and ‖D_{r_k}ψ_j‖_* ≥ (1−η)β for k ≥ k(j), as in the paper. λ_i := min(1/i, λ₀)
respects Lemma B.4. The continuity of the multi-scale functional uses only that Ψ_λ is M_φ-Lipschitz in L¹. ✓

### 2.9 Remarks B.6–B.9 and "Hypothesis 4.3 is no longer needed"

- *B.6.* Lemma B.1 for arctan at x ≥ 1: X_x ≤ 2(π/2)²/((π/4)²x) + 32√λ/π = 8/x + 32√λ/π. ✓ The cutoff R = 16/β gives
  64/R² = β²/4. ✓ |τ|²(1+V²) ≤ 1 + min(V,R)² ✓, and min(V,R)² ≤ Σmin(u_i,R)² ✓. Layer cake:
  ∫min(u,R)² ≤ [∫_{u≤1}u² + N(1) + X_1] + X_1 + 2∫_1^R X_x ≤ c₂ + 8 + 16 log R + o(1). The text has c₂ + 16, which is looser
  but valid. The final constant 2π(33 + 2c₂ + 32 log(16/β)) uses c₂ + 16 and is correct as written: 221.66 ≤ 222,
  201.06 ≤ 202.
- *B.7.* A sketch; not audited, not used.
- *B.8.* H ≥ 1/(πℓ) since φ(H) ≤ (π/2)H. Lemma B.1(b) at R = 20 gives 0.10667776 + 5.2602581√λ. At λ = 9·10^{−8} this is
  0.10825584 < 1/π − 0.21 = 0.10830989. ✓ The claim is limited to "the regime Remark 9.2 is about" (ℓ → 0), which is
  correct. Remark 9.2 itself never claimed that such u are minimizers ("We do not know whether functions like u can occur as
  minimizers").
- *B.9 and Hypothesis 4.3.* Hypothesis 4.3 (paper Remark 9.3) asks for ‖g‖² + ‖g'_j‖² ≤ S uniformly. Theorem B.3 uses only
  Lemma B.1 (weak-L²) and Corollary B.2, and never an L² bound on g. So "no longer needed" is correct for the exponent-2
  conclusion.
  **However, the hypothesis is true, and B.9's "[open]" is obsolete.** The identity behind it is Lemma L2 of
  `blind_reconstruction_B.md`, which was recorded at 10:40 UTC while this audit ran; only its status block was read. I
  re-derived the identity and the crude bound below independently. g\bar F_λ = |g|φ'(|g|) + λ|k|² + λf\bar k, so
  R := |g|φ'(|g|) + λ|k|² = f\bar G + k\bar F_λ. For n ≥ 0, (k\bar F_λ)^(n) = ⟨k, z^nF_λ⟩ = 0, because z^nF_λ ∈ H² and k ⊥ H².
  This is the constructor's (3.1) tested against every zⁿ instead of the single function F_λ(O−1). So R̂(n) = (f\bar G)^(n)
  for n ≥ 0. Since R is real, ‖R‖₂² + R̂(0)² = 2‖P₊(f\bar G)‖₂² ≤ 2M_φ²‖f‖₂² (R ∈ L¹ with ℓ² coefficients, hence R ∈ L²).
  For |g| ≥ 1, |g| ≤ |g|φ'(|g|)/φ'(1). For |g| < 1, (G5) and I(g) ≤ ½ apply. Together, for ‖f‖ ≤ 1:
  ‖g‖₂² ≤ 2M_φ²/φ'(1)² + 1/(2φ(1)), uniformly in λ.
  For arctan this is 8 + c₂ ≈ 9.14. So Hypothesis 4.3 holds with S ≈ 18.3, and the paper's own Remark 9.3 gives
  C_*(β) ≤ (π/2)(1+S)β^{−2} ≈ 30.3β^{−2} with the paper's functional. This is a second, independent route to exponent 2.
  It corroborates Theorem B.3, and it shows that the α < 1 device and Lemma B.1 are correct but not needed for the exponent.
  The blind reconstruction's sharper constants (‖g‖² ≤ 3‖f‖², K = π√6) are not audited here. Numerical spot check in §3.5.
  Fix F9.
- *Remark on paper Remark 9.5.* Theorem B.3 also improves the constant of paper Remark 9.5 (Ball's question, Z = L¹/H¹_0)
  from 143‖w‖ to 24.19‖w‖, at β = 1 in the real-part form. That is a consequence for a revised paper, not a claim of
  constructor B.

### 2.10 Proposition B.10 (audit target (vii))

- *(B_ℝ).* Σ_j e_je_j^T = (n/2)I, since Σcos 2α_j = Σsin 2α_j = 0 for n ≥ 2. ✓ (Numerically the eigenvalues of Σψ_jψ_j^T are
  exactly [1, 1] for n = 2,…,100.)
- *(N_β).* The Möbius map h has h(0) = σ₁x and h'(0) = σ₂(1−x²) (re-derived). sup_x(x|cos α| + (1−x²)|sin α|) ≥ √3/2 by the
  two cases; the minimum √3/2 is at |sin α| = 1/√3. So ‖ψ_j‖_* ≥ (3/(2n))^{1/2} ≥ β. ✓ (Numerically, the exact dual norm of
  c₀ + c₁z, namely sup_x(|c₀|x + |c₁|(1−x²)), is ≥ (3/(2n))^{1/2}; for example 0.50518 ≥ 0.5 at n = 6.)
- *Lower bound.* Re⟨F,ψ_j⟩ = (2/n)^{1/2}ρcos(α_j − ϑ) depends only on (Re F̂(0), Re F̂(1)). Some α_j is within π/(2n) of
  ϑ + π/2 modulo π. So ρ ≥ 1/(√2 sin(π/(2n))) ≥ √2n/π, and ‖F‖_∞ ≥ ‖F‖₂ ≥ ρ. With n ≥ 3/(2β²) − 1 this gives
  (3/(√2π))β^{−2} − √2/π = 0.67524β^{−2} − 0.45016. ✓ The minimal margin over a β-grid is 4.4·10^{−3} ≥ 0.
- *Novelty.* This is Nazarov's two-dimensional example (coe.tex L336–370, Remark 1: ψ_j = (2/n)^{1/2}(cos πj/n, sin πj/n) on
  T = {1,2}) placed on the coefficients (F̂(0), F̂(1)). The paper's Prop. 1.7(b) already does the computation for
  F ∈ span{1,z} with real coefficients, with β = n^{−1/2}. What is new: (i) the remark that Re⟨F,ψ_j⟩ sees only
  (Re F̂(0), Re F̂(1)), so the real-part form needs no restriction on F; (ii) the better value β = (3/(2n))^{1/2}, which gives
  the constant 0.675 instead of √2/π = 0.450. Both are one-line observations. The proposition is VALID and should be credited
  as known in substance (fix F2).

### 2.11 §7: consequences, local certificates, (ME_γ)

- *(a).* Valid: every argument that proves the real-part form is bounded below by B.10.
- *(b).* Valid: F = (1+iz)/√2 solves the modulus problem on the B.10 system with ‖F‖_∞ = √2 (paper Prop. 1.7(b)).
- *(c).* The derivation of r_j ≥ a_jQ_ω(ψ_j,V_η) is correct. Im w = 0 follows from η → 1 on both sides; with w = r_j ≥ 0,
  Re((1−η̄)r_j) = r_j|1−η|²/2 and |t|² = a_j²|1−η|². Q_ω(ψ,V) ≤ ‖P_+ψ‖₂² holds because ω ≤ 1 and τ ∈ H². These parts are
  proved.
  The conclusion "and with ‖F‖_∞ ≤ M_φ at best C ≍ β^{−2}" is not proved. The certified constant is M_φ/min_j Q_ω(ψ_j,V),
  and Q_ω ≤ ‖ψ_j‖² does not bound it from below unless M_φ is bounded below relative to Q_ω. A functional with small M_φ
  (fast-decaying ω) or a large input scale changes both numerator and denominator. Heuristically, for typical |g| ≍ A one
  has Q_ω ≍ β²ω(A) and the ratio stays ≳ β^{−2}, but this is not shown. Fix F5: either state (c) as "the lower bound
  r_j ≥ a_jQ_ω(ψ_j,V_η) never exceeds a_j‖ψ_j‖₂²" [proved], with the C ≍ β^{−2} sentence tagged [heuristic], or restrict it
  to a fixed functional and scale. The same applies to B11 in the §0 table.
- *(ME_γ).* The check for ψ = β·1 is correct: k = 0 by Jensen, since ∫k = 0, so G = φ'(β) is constant and
  |⟨G,ψ⟩| = β‖G‖_∞. "Fails for every γ < 2 for real signs" is correct. Real signs on the B.10 system give real Taylor
  coefficients, by uniqueness of the minimizer and conjugation symmetry, so |⟨G,ψ_j⟩| = |Re⟨G,ψ_j⟩| and B.10 applies.
- *Exponent κ.* It is never defined (fix F6). Suggested: "β^{−1} ≲ C_*(β) ≲ β^{−2}", or define
  κ := limsup_{β→0} log C_*(β)/log(1/β), and similarly κ_Re.

---------------------------------------------------------------------------------------------------------------------

## 3. Independent numerics (evidence only)

All scripts are in `code_auditB/`, single-threaded, outputs in `*_out.txt`, about 50 KB in total. None reuses code from
`code_B/`.

### 3.1 Constants (`constants_auditB.py`; mpmath, 30 digits)

p_α is computed by the regularized incomplete beta function, p_α(x) = ½B(u; ½, α−½) with u = x²/(1+x²). This is a different
route from the hypergeometric form in `constants_B.py`. It is cross-checked against plain quadrature, and m_α against the Gamma
closed form. The σ-integral is computed directly (x = e^y) and also after integration by parts, with
b' = −2m²(2p'/p + 1/x)/(p²x).

| α | m_α | σ_α | s_opt = √(2σ) | C = 2m√(2σ) |
|---|---|---|---|---|
| 0.75 | 2.62205755429212 | 13.3375433167413 | 5.16479299038041 | **27.0847689535639** |
| 0.8406684404 (optimum) | 2.06941249144 | 17.0677425393 | 5.84255 | **24.1813254022** |

At α = ¾: p(1) = 0.830896216180937, q(1) = 0.452481986175495, A₁ = 1.10501636590252, B₁ = 19.9168601397606, and the integral
is 11.9437368654151 by both routes. The non-uniform constant of Cor. B.4 is m√(2σ) = 13.5423844767819. The C(α) grid:
207.5 (0.55), 71.5 (0.60), 32.1 (0.70), 27.08 (0.75), 24.75 (0.80), 24.18 (0.84), 25.69 (0.90), 46.7 (0.98). The constructor's
values (σ = 13.337543, C = 27.0848; optimum 24.18133 at α = 0.84067) agree to all printed digits.

### 3.2 An upper bound for σ_{3/4} (`constants_upper_auditB.py`)

Ψ_α'' is decreasing on (0,∞) for every ½ < α < 1: d/dx log Ψ'' = 2x(α−1)(3 + (2α−1)x²)/((1+x²)(1+(2α−1)x²)) < 0. b_α is
decreasing too. So h = Ψ''b is decreasing, and the left Riemann sum on a geometric grid of 4·10⁶ points on [1, 10^{16}] is an
upper bound for ∫_1^{10^{16}}h. The tail is bounded by Ψ''(x) ≤ 2αx^{2α−2} and b(x) ≤ 2m²/(p(X)²x), which gives ≤ 6·10^{−8}.
q(1) is bounded from below by a right Riemann sum (decreasing integrand), and p is shrunk by a relative 10^{−9}. One pitfall
was found and fixed: for x ≳ 10⁸, u = x²/(1+x²) rounds to 1 in float64 and p(x) is overestimated. The script uses the
complementary form p = m(1 − I_{1/(1+x²)}(α−½, ½)). Result: **σ_{3/4} ≤ 13.337686 and C ≤ 27.084914 < 27.09**. The arithmetic
is float64 with explicit margins, not interval arithmetic.

### 3.3 Lemma B.1, Corollary B.2 and the Lemma B.4 chain (`tails_auditB.py`)

*Model.* M = 2048 grid points. The analytic side is frequencies 0..M/2−1 and the Nyquist frequency is put on the anti-analytic
side, the opposite convention to `code_B`. Partial minimization by L-BFGS-B over k̂ on the anti-analytic frequencies, with
the exact gradient P_−(G + λk). Discrete outer function exp(2P₊log w − mean log w). λ = 10^{−6}. Euler–Lagrange residuals
≤ 3·10^{−8}.

*Inputs* (‖f‖₂ = 1): Szegő kernels r = 0.9, 0.99, 0.998; P₊ of spikes of width 1, 4, 16; (1−rz)^{−1/2} with r = 0.995;
12 kernels with random phases; nested spikes; a kernel plus a spike at the same point.

*Results* (each ratio must be ≤ 1):

| Functional | worst LHS/RHS of B.1(a), 11 test functions O | worst max_R X_R/bound of B.1(b) | worst ∫Ψ(min(v,Y'))/(ε(σ+e)) of B.2 |
|---|---|---|---|
| (α, s) = (¾, 1) | 0.664 (P₊ spike, width 1) | 0.158 (same) | 0.039 |
| (α, s) = (¾, 5.165) | 0.522 (same) | 0.067 (same) | 0.052 |

The test functions are 0, z, z⁵, a Blaschke factor with zero 0.9, and the outer cutoffs at R = 0.5, 1, …, 32. B.1(b) was tested
at 50 geometric R values in [0.25, max|g|]. Corollary B.2 is far from tight on these inputs (≤ 5%), as §8.2 also reports.
The constructor's §8.1 ratios for B.1(b) (0.106 at s = 1, 0.042 at s = 5.165, narrowest spike of width 2) are of the same
size as ours. Ours are a little larger (0.158, 0.067) because they include a spike of width 1.

*Lemma B.4 chain.* ψ = Szegő kernel (ν_ψ = 1, b = (1−r²)^{1/2}), f = 0.5ψ + 0.7·spike at the same point, f' = f − tψ, for
(r,t) ∈ {(0.98, 0.5), (0.995, 0.5), (0.995, 1)}, θ ∈ {0.3, 0.5}, s ∈ {1, 5.165}. In all 12 cases
Br ≥ (Cauchy–Schwarz bound with the actual weight) ≥ (Lemma B.4 bound). The actual weight integral is 1.31–1.39 at s = 1
(bound ≈ 28.2) and 1.02–1.03 at s = 5.165 (bound ≈ 2.01). In these runs the outer cutoff is never active
(Y = 254–843 > max V ≈ 31–41).

*Lemma B.4 with the cutoff active* (`cutoff_auditB.py`). ψ = 1 (b = 1, ν_ψ = 1) makes Y = 8m/(p(1)θ) ≈ 26.6–28.1 for
θ ∈ {0.9, 0.95}, below max V = 42–84 for inputs f = c₀ + c₁e^{0.4i}h, where h is the mean-zero analytic part of a spike of
width 1–2, and f' = f − t. Four (w, c₀, t) configurations, two functionals and two θ give 16 cases, with m{V > Y} = 1–2 grid
points. Every link held in all 16 cases:
‖1−O‖² ≤ 2∫log⁺(V/Y) ≤ 2Σ_i(√2/Y)X_{Y/√2}(u_i) ≤ 16m²/(p(1)²Y²) + 32√2√λ/(s p(1)Y) ≤ θ², together with
|⟨τ,ψ⟩| ≥ 1−θ, weight ≤ D_λ and Br ≥ CS ≥ the Lemma B.4 bound. Typical sizes: ‖1−O‖² ≈ 4–9·10^{−4}, against the Lemma B.1
bound ≈ 0.20 and θ² ≥ 0.81.

### 3.4 Proposition B.10 (`prop_b10_auditB.py`)

For n ∈ {2, 3, 4, 6, 10, 25, 100}: the frame operator is exactly I₂; min_j‖ψ_j‖_* ≥ (3/(2n))^{1/2}, with the dual norm of
c₀ + c₁z computed exactly; the brute-force minimal ρ equals 1/(√2 sin(π/(2n))). The final inequality holds on a β-grid, with
minimal margin 4.4·10^{−3}.

### 3.5 The identity behind the uniform L² bound (`l2identity_auditB.py`)

Same model and inputs as §3.3, with α = ¾ and s ∈ {1, 5.165}, 20 cases. ‖R‖₂² + (∫R)² and 2‖P₊(f\bar G)‖₂² agree to a
relative 10^{−14}–2·10^{−9} on smooth inputs: Szegő kernels r ≤ 0.99, the half-order kernel, multi-kernels, and a kernel
plus a spike. They differ by up to a factor 2.7 for full-band spikes. That is aliasing of the product k\bar F_λ on the
periodic grid, which the continuum argument does not see. The inequality ‖R‖₂² ≤ 2M_φ²‖f‖₂² held in all 20 cases (worst
9.87 ≤ 13.75 at s = 1), and ‖g‖₂² ≤ 1.77 throughout.

---------------------------------------------------------------------------------------------------------------------

## 4. Literature

Searched: the arXiv listing and full-text API (rate-limited during the final pass), an open scholarly-metadata index (title,
abstract and author queries, including recency-filtered queries 2015–2026 for "coefficient problem", "plank problem Hardy
space", "de Leeuw Kahane Katznelson analytic" and Bessel-system variants; Nazarov's
paper is not indexed there, so citing-works queries are impossible, as `audit_hostile.md` already found), the zbMATH review
and citing query recorded in `audit_hostile.md`, the survey source (arXiv:2203.05540, versions 1–2), and Nazarov's draft
`coe.tex`. A second citation index was rate-limited and gave nothing.

| Work | What it gives | Bearing on B3 / B10 |
|---|---|---|
| F. Nazarov, "The Bang solution of the coefficient problem", Algebra i Analiz 9 (1997); St. Petersburg Math. J. 9 (1998) | Real L^p(μ): ‖F‖_p ≤ (3π/2)^{1−2/p}β^{−2}, with Φ'' = (1+x²)^{2/p−1} (draft L410–442). Remark 1: order β^{−2} is sharp, via the planar system (L336–370). Poses the H^∞ and U(𝕋) questions | Source of the profile ω_{α,1} (α = 1 − 2/p) and of the B.10 example. No H^∞ bound |
| T. Bang, Proc. AMS 2 (1951); K. Ball, "The plank problem for symmetric bodies", Invent. Math. 104 (1991); K. Ball, "The complex plank problem", Bull. LMS 33 (2001) 433 | Real planks: ℓ¹ condition. Complex planks: ℓ² condition | B.10 and B.3 mirror the real/complex distinction: the real-part form is a real-plank-type statement and is forced to order β^{−2} |
| S. V. Kislyakov, Trudy MIAN 155 (1981); Ann. Inst. Fourier 38 (1988) | Disc algebra: every ℓ² sequence is dominated by Taylor coefficient moduli. ℤ₊ is "massive" | System z^j, β = 1. No β-dependence, so no exponent question |
| E. D. Gluskin, M. Meyer, A. Pajor, Israel J. Math. 87 (1994) 225–242 | Zeros of analytic functions and norms of inverse matrices (Schäffer's question) | Unrelated to the β-exponent |
| F. Lust-Piquard, "On the coefficient problem: a version of the Kahane–Katznelson–de Leeuw theorem for spaces of matrices", J. Funct. Anal. 149 (1997) 352–376 | Noncommutative coefficient problem, order β^{−3} | Different setting; no H^∞ |
| W. Verreault, "Plank theorems and their applications: a survey", Bull. London Math. Soc. (2025); arXiv:2203.05540, §5.3 | Presents Nazarov's theorem; no Hardy spaces | Confirms no H^∞ result as of the survey |
| G. Ajjanagadde, thesis "Fourier analysis on the hypercube, the coefficient problem, and applications" (2020), and a 2019 signal-processing conference paper with coauthors | Applications of Nazarov's real theorem on the Boolean cube | Real setting; no H^∞, no exponent question |
| Kulikov–Saucedo–Tikhonov (2026 preprint, sparse spectra); Saucedo–Tikhonov (2025) | de Leeuw–Kahane–Katznelson-type results | Unrelated to the exponent |
| Project paper (`paper/hinf-large`) | 1.144β^{−1} ≤ C_*(β) < 143β^{−4}; Remark 9.3: β^{−2} conditional on Hypothesis 4.3 | B3 is the unconditional version of Remark 9.3 |

**Assessment.**
- *Exponent 2 for H^∞, C_*(β) ≤ 27.09β^{−2}, and also for the disc algebra and the non-uniform version:* **new as far as we
  can tell.** No prior or later work on the H^∞ coefficient problem with Bessel systems was found besides the project's paper.
- *Lemma B.1, the a priori weak-L² estimate obtained by testing the Euler–Lagrange equation against F_λ(O − 1):* no prior source
  found. Its ingredients (outer functions with prescribed modulus, analytic multipliers, partial minimization) are classical.
- *The functional Φ_{α,s}:* the profile is Nazarov's L^p functional (α = 1 − 2/p). Its use here as an L^∞-type functional
  (bounded gradient, α > ½) against weak-L² tails (α < 1) is new as far as we can tell. In Nazarov's real setting ∫g² ≤ 2
  holds trivially, so α = 1 is best there. Credit needed (fix F3).
- *Proposition B.10, the real-part form is of exact order β^{−2}:* **known in substance** (Nazarov's Remark 1; paper
  Prop. 1.7(b)). The observation that it applies to all F ∈ H^∞ in the real-part form is immediate.
- *The modulus form:* the exponent remains open between 1 and 2. No literature addresses it.
- *The uniform L² bound for the partial minimizers (§2.9):* no prior source found. It is a short consequence of the
  Euler–Lagrange equation and Parseval.

---------------------------------------------------------------------------------------------------------------------

## 5. Required fixes (all minor; none affects Theorem B.3)

- **F1** (Lemma 1.1, L56). Replace "at z = 0 the Hessian is the identity" by "at z = 0 the Hessian is ω(0)I, which
  satisfies (G2) because ω(0) ≤ 1" (or add ω(0) = 1 to (G); it holds for every functional used).
- **F2** (Prop. B.10, §0 B10, §7). Add: "This is Nazarov's example (Remark 1, coe.tex L336–370) on the coefficients
  (F̂(0), F̂(1)); the computation is the paper's Prop. 1.7(b). New here: the real-part form constrains every F ∈ H^∞, and
  β = (3/(2n))^{1/2}." Tag: [proved; known in substance].
- **F3** (§1, "The functionals used here"). Add: "For s = 1, ω_{α,1}(x) = (1+x²)^{−α} is the profile Φ'' = (1+x²)^{2/p−1} of
  Nazarov's L^p proof with α = 1 − 2/p (Part 2, L410–442). There it is used via Hölder against ‖ψ_j‖_q; here α ∈ (½,1) is
  chosen for a bounded gradient and for integrability against weak-L² tails."
- **F4** (§0 table B4). "13.55" → "13.543" (the value is 13.54238).
- **F5** (§7(c) and §0 B11). Keep "Q_ω(ψ,V) ≤ ‖P_+ψ‖₂², so the certified bound r_j ≥ a_jQ_ω never exceeds a_j‖ψ_j‖₂²"
  as [proved]. Tag "certificates of this kind … at best C ≍ β^{−2}" as [heuristic]: the trade-off between M_φ and Q_ω over all
  functionals and scales is not proved.
- **F6** (STATUS, §0 B3/B11, §5, §7, §9). Define κ (for example κ := limsup_{β→0} log C_*(β)/log(1/β)), or write
  "β^{−1} ≲ C_*(β) ≲ β^{−2}" and "C_*^{Re}(β) ≍ β^{−2}".
- **F7** (optional; §0 B3, §5). If the numerical constant is to be published, state that 27.09 and 24.19 come from quadrature
  of explicit, convergent one-dimensional integrals. Cite the upper bound σ_{3/4} ≤ 13.33769 (C ≤ 27.0850), obtained by
  monotone Riemann sums (Ψ_α'' and b_α are decreasing), or redo it in interval arithmetic. The exponent 2 needs only
  σ_α < ∞, which is proved analytically.
- **F8** (Remark B.6, optional). "c₂ + 16 + 16 log R" can be "c₂ + 8 + 16 log R". The stated constants remain valid as they
  are.
- **F9** (Remark B.9, §0 B9, the remarks after Lemma B.1, §2, Remark B.6's last sentence, §9 item 4). Replace "[open]" for
  the uniform L² bound with the following [proved] statement, crediting blind reconstruction B, Lemma L2. Testing (3.1)
  against every zⁿ gives R̂(n) = (f\bar G)^(n) for n ≥ 0, where R = |g|φ'(|g|) + λ|k|². Hence ‖R‖₂² ≤ 2M_φ²‖f‖₂² and
  ‖g‖₂² ≤ 2M_φ²/φ'(1)² + 1/(2φ(1)) for ‖f‖ ≤ 1. State that the paper's Remark 9.3 then already gives order β^{−2} with the
  paper's functional. Lemma B.1 and the α < 1 functional remain valid but are not needed for the exponent; "This is the
  reason for α < 1" holds only for the Lemma B.1 route. Theorem B.3 is unaffected.
