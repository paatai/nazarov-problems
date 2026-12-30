Curated by Paata Ivanisvili

# Hostile audit of `constructor_A.md`, Parts B (N055) and C (N060)

- Audited file: `targets/riesz-reflectionless-additions/constructor_A.md`, md5 `a926d7b889a00a9a312260ff7bddbf7b` (computed before reading, 29 December 2026, 11:44 PT). Short and long versions of both parts were read.
- Statements for the blind reader: `blind_statements_A.md`, md5 `e375985257d8491c8c3e34bbd7e947cf`.
- Files `blind_reconstruction_*` were not opened.
- Status of this file: complete (29 December 2026). Numerical and exact checks: folder `code_audit_BC/`.

## 0. Verdicts
| Claim | Verdict |
|---|---|
| Part B, Theorem A (B1 for s ≤ 5 or s ≥ d−3) | **VALID**; presentation fixes B-1, B-3 to B-5, and one mandatory credit (B-2) |
| Part B, Lemma 1 (B4; B1 for d ≤ 19) | **VALID**; exact arithmetic redone |
| Part B, Theorem A′ | **VALID**; notation fix B-3 |
| Part B, Lemma 2 (B2, B3) | **VALID** |
| Part C, Theorem, bounded field (C1) | **VALID WITH FIXES** C-1, C-2, C-3 |
| Part C, Theorem, condition (G) (C2) | **VALID WITH FIXES** C-1, C-2, C-3 |
| Part C, second proof for bounded fields, no continuity (sketch) | gap in step (b); **VALID WITH FIX** C-4 (fully specified) |
| Part C, Corollary on cones (C3) | **VALID WITH FIXES** C-1, C-5 |
| Blind statements B1–B4 | true and correctly formulated |
| Blind statements C1–C3 | **wrongly formulated**: "nice" makes them vacuous (S-1); true after the correction |

No fatal error was found. Literature: B1–B3 and C1–C3 are new as far as I can tell, but the key inequality of Part B (positivity of Q_p for σ ≤ 2 or τ ≤ 2) is a theorem of S. Eilertsen (J. Funct. Anal. 2001), and the mechanism of Part C is known from obstacle problems for the fractional Laplacian (Section 5).

## 1. Part B, Theorem A, line by line

Notation as in the text. To avoid a clash I write c₀ for the constant called κ in "(−Δ)^σU = κν" (in Theorem A′ κ is also the exponent of the test field).

**Absolute convergence of Q_p.** |X(x)−X(y)| ≤ C|x−y|(|x|^{1−s}+|y|^{1−s}): let |x| ≤ |y|. If |x−y| ≤ |x|/2, use |∇X| ≤ C|z|^{1−s} on the segment. If |x−y| > |x|/2, then |X(x)| = |x||x|^{1−s} ≤ 2|x−y||x|^{1−s} and |y| ≤ 3|x−y|. ✓ With ∫_{|x−y|<r}|x−y|^{1−s}dν(y) ≤ CΛr the double integral is at most C(Λ diam)². ✓ ν has no atoms, so the diagonal and the point p are null. ✓

**Step 1, constants and signs.** 1−s = 2σ−d and 0 < 2σ < d (as s > 1), so (−Δ)^σ|x|^{1−s} = c₀δ with c₀ = 4^σπ^{d/2}Γ(σ)/Γ(d/2−σ) > 0. ✓ ∇|x|^{1−s} = −(s−1)K. ✓ Q_0(ν) = 2∫X·(K∗ν)dν = −(2/(s−1))∫|x|^{1−s}V dν = −(2/((s−1)c₀))∫|x|^{1−s}V(−Δ)^σU dx. ✓
- *Multiplier.* A_l is right: for σ = 1 it gives (l−a)(l+a+d−2), a = iξ, which is −Δ on r^aY_l. ✓ The powers of r cancel: 1−s−2σ+d = 0. ✓ V̂ = iξÛ; the pole at ξ = 0 does no harm, because A_0(0) = 0 (factor 1/Γ(−iξ/2)) and, for l ≥ 1, V̂_{lm}(0) = U_{lm}(∞)−U_{lm}(0) = 0. ✓ The real part of A_l/(iξ) is Im A_l/ξ, the odd part drops out; this gives the formula with the constant 1/(π(s−1)c₀) and the sign −Im A_l/ξ. ✓
- *Phase.* −arg A_l = θ(a+σ)+θ(a+τ)−θ(a)−θ(a+σ+τ). ✓ θ′(b) = Im ψ(b+iη) = Ση/((b+k)²+η²). ✓ P_l > 0 by strict concavity (τ > 0). P_l < θ(a+2)−θ(a) = arg(a+iη)+arg(a+1+iη) < π/2+π/2 for σ ≤ 2, and by symmetry for τ ≤ 2. ✓ σ ≤ 2 ⇔ s ≥ d−3, τ ≤ 2 ⇔ s ≤ 5. ✓
- *l = 0.* −Im A_0/ξ has the limit 4^σΓ(σ)Γ(d/2)/(2Γ(d/2−σ)) > 0 at 0. Stirling: P_l = στ/η+O(η^{−2}), |A_0| ~ ξ^{2σ}, so the function grows like ξ^{2σ−2} with σ > 1 (this is where s < d−1 is used). A continuous positive function with these limits is ≥ c > 0. ✓
- *Spherical mean.* V_0(r) = |S^{d−1}|^{−1}r^{2−d}∫_{B_r}ΔU, (−Δ)|x|^{1−s} = (s−1)(d−1−s)|x|^{−s−1}, locally integrable since s+1 < d. ✓ For y ∈ B_r, ∫_{B_r}|x−y|^{−s−1}dx ≥ (2r)^{−s−1}|B_r|, so −V_0(r) ≥ cr^{1−s}ν(B_r). ✓ Last step: integrate over (t,2t). ✓
- *General ν.* (Fix B-1; the short text says only "remove, mollify, pass to the limit".) ν_δ = 1_{|x|>δ}ν and ν_{δ,ε} = ν_δ∗φ_ε, ε < δ/2, have the same growth constant Λ. On {|x|,|y| ≥ δ/2} the kernel of Q_0 is continuous off the diagonal and at most C_δ|x−y|^{1−s}, so the pairs with |x−y| < δ′ contribute ≤ C_δΛδ′ν(ℝ^d) uniformly in ε; hence Q_0(ν_{δ,ε}) → Q_0(ν_δ), and Q_0(ν_δ) → Q_0(ν) by dominated convergence. On the right use Fatou and liminf ν_{δ,ε}(B(0,r)) ≥ ν_δ(B(0,r)) for open balls. ✓
- *Remark.* For 1 < s ≤ 2 the integrand of Q_p is pointwise ≥ 0, since X = ∇|x|^{3−s}/(3−s) is monotone. This agrees with Step 1.

**Step 2.** Jaye–Nazarov II, Lemma 10.1, read in arXiv:1507.08329 (TeX source). Hypotheses: μ reflectionless; *uniform diffuseness at infinity* (for every η there is δ with μ(B(0,R))^{−1}∬_{x,y∈B(0,R),|x−y|<δR}R^{−1}|x−y|^{1−s}dμdμ < η for all large R); ∫(1+|x|)^{−s}dμ < ∞. Conclusion: ⟨T(φμ),1⟩_μ = 0 for all φ ∈ Lip_0.
- For a nice μ the diffuseness holds: the inner integral is ≤ CΛδR. ✓ The integral is finite because g < s. ✓ With a cut-off, ⟨T(φμ),1⟩_μ = ½∬K(x−y)(φ(y)−φ(x))dμdμ, absolutely convergent; apply it to the components of φ and sum. ✓
- I also checked the lemma directly in the case needed: with M(R) ≤ CR^g, ∫_{|x−y|<6R}|x−y|^{1−s}dμ(y) ≤ CR^{g/s} = o(R), so the correction term tends to 0 along doubling radii. ✓
- φ = χ²X_p is not Lipschitz at p. Take φ_δ = χ²X_pζ(|x−p|/δ), ζ = 0 on [0,1], ζ = 1 on [2,∞): |∇φ_δ| ≤ C|x−p|^{1−s} uniformly in δ, and the bound C|x−y|^{1−s}(|x−p|^{1−s}+|y−p|^{1−s}) near, |x−p|^{2−s}|x−y|^{−s} far, is integrable. ✓
- Algebra: χ(x)χ(y)(X(x)−X(y))−χ²(x)X(x)+χ²(y)X(y) = (χ(y)−χ(x))(χ(x)X(x)+χ(y)X(y)); symmetrization gives the formula for Q_p(χμ), with this sign and the factor 2. ✓

**Step 3.** The integrand is ≤ 2|χ(x)−χ(y)|χ(x)|x−p|^{2−s}|x−y|^{−s}.
- (a) |χ(x)−χ(y)| ≤ 2|x−y|/ρ, |x−p| ~ ρ, |x| ≤ 3ρ, |x−y| ≤ 6ρ. For t = 2^{−j}6ρ: t^{1−s}μ(B(x,t)) ≤ min{A(6ρ),Λt}, and Σ_jmin{A(6ρ),6Λρ2^{−j}} ≤ CA(6ρ)(1+log⁺(Λρ/A(6ρ))). ✓
- (b) χ(x) = 1 and χ(y) ≠ 1 force |x−y| ≥ ρ/2. The shell of radius 2^{−j}ρ contributes ≤ C2^{−j}ρA(ρ) (centre p, |p| ≤ ρ). ✓
- (c) |x−y| ≥ |y−p|/2, |y| > 3ρ, |y−p| ≥ 2|y|/3; ∫_{|y|>3ρ}|y|^{−s}dμ ≤ Cρ^{g−s} because g < s. ✓
- The sum is C₂ρ^{g+1−s}(1+log⁺(Λρ/A(6ρ)))A(6ρ). ✓ All constants are independent of p.

**Step 4.** χ = 1 on B(p,ρ), so Step 1 gives (t^{1−s}μ(B(p,t)))² ≤ CQ_p(χμ) for t ≤ ρ, and A(ρ)² ≤ ε(ρ)A(6ρ). A is non-decreasing and A(6ρ) ≥ a₀ > 0, so the logarithm is ≤ log(2+ρ)+C(μ), and ε(ρ) → 0 exactly because g < s−1. Then A(6ρ) ≥ (a₀/ε(ρ))A(ρ) ≥ 36A(ρ), against A(6^jρ₁) ≤ Λ6^jρ₁. ✓

**Special cases.** (i) Integer s, μ = H^s on an s-plane: growth R^s, no conflict; there ∫(1+|x|)^{−s}dμ = ∞, so Step 2 does not apply, as it should be. (ii) Compactly supported or finite-energy μ: agrees with Jaye–Nazarov II, Proposition 10.2. (iii) s ≥ d−1: σ ≤ 1, V_0 has no sign and the growth of the multiplier is lost; the theorem does not claim this range. (iv) s ≤ 2: the exponent s−1 ≤ s/2 gives nothing for Question 10.4, as the text says.

## 2. Lemma 1, Theorem A′, Lemma 2

**Lemma 1.** ∂_σP = θ′(a+σ)−θ′(a+σ+τ) > 0; the maximum for fixed σ+τ is at σ = τ (concavity); P(a;τ,m) = Σ_{k<m}[T(a+k)−T(a+k+τ)] is non-increasing in a, because T″ = 2ηx/(x²+η²)² ≥ 0. So P_l ≤ P(l/2;d/4,d/4) ≤ P(l/2;19/4,5) ≤ P(0;19/4,5) = π/2+G. ✓
- *Exact arithmetic redone* (`code_audit_BC/lemma1_exact.py`, rational polynomials): 1024·Re N = 24320t⁴+410400t³−2175405t²−24507625t+307245960; the decomposition 24320(t²−49)²+410400t(t−7)²+[5953555t²−44617225t+248853640] is an identity; 44617225² = 1990696766700625 < 5926255330760800 = 4·5953555·248853640. A Sturm count gives no real root in [0,∞). ✓ Since G(0) = 0 and Re N > 0 for all η, |G| < π/2 and P_l < π. ✓
- *d = 20, s = 11:* the polynomial with 5 for 19/4 is 25t⁴+350t³−4655t²−45300t+362880 = −15840 at t = 8 ✓, negative exactly for 6.912… < t < 9.088…; numerically P_0 = 1.00104π at t = 8, so the lemma is false there. ✓ Grid values: max P_l/π = 0.958 for d = 19 and 1.001 for d = 20 (`phase_checks.py`).

**Theorem A′.** With the exponent −γ+iξ: (l−a)/2 = a′−iη, (l+d+a)/2 = a′+σ+κ/2+iη with a′ = (l+γ)/2, because τ−γ = κ/2. So A_l and its argument −P(a′;σ,κ/2) are as stated; arg(γ+iξ) = T(γ/2). ✓ Powers of r: −κ−2γ−2σ+d = 0. ✓ −γ lies in the strip (1−s,0) in which U_{00}(r)r^γ decays at 0 and at ∞. ✓ The total argument is in (−π/2,π/2) by P > 0, T ≤ π/2 and (∗). ✓ For l = 0, Re[…]/(γ²+ξ²) → A_0(−γ)/γ > 0 at 0 and ~ C(γ+σκ)ξ^{2σ−2} at ∞. ✓ Step 3 with |x−p|^{1−κ}: (a) Cρ^{−κ}M(5ρ)A(6ρ)^{1/(1+γ)}; (b) shell exponent s−κ−γ = 1+γ, total Cρ^{−κ−γ}M(5ρ)A(ρ); (c) Cρ^{1+γ+g−s}A(6ρ), and 1+γ−s = −κ−γ; A(6ρ) ≤ C_Λρ^γA(6ρ)^{1/(1+γ)}. ✓ Step 4: A(6ρ) ≥ A(ρ)a₀^{1+2γ}(cρ^{κ−g})^{1+γ} ≥ 6^{2+γ}A(ρ), against Λρ^{1+γ}. ✓ (γ > 0 here; γ = 0 is Theorem A with the logarithm.)

**Lemma 2.** (i) κ = 4 ≤ s−1 ⇔ s ≥ 5; P(a;σ,2) = T(a)+T(a+1)−T(a+σ)−T(a+σ+1) < T(γ/2)+π/2. ✓ (ii) κ = (s+1)/2 ≤ s−1 ⇔ s ≥ 3; σ ≤ 4 ⇔ s ≥ d−7; γ/2 = (s−3)/8 = b, κ/2 = 2b+1; the telescoped sum and the bound arctan(b/√((b+k)(3b+k))) < π/6 (0 if b = 0) are right. ✓ Numerically the margin in (∗) is ≥ 0.28 in (i) and ≥ 0.53 in (ii) on a grid with d ≤ 200.

**Numerical tests of Step 1** (`Q_multiplier.py`, `Q_montecarlo.py`). For ρ = h_l(x)e^{−|x|²}, U is an explicit ₁F₁. The formula for Q_0 with its constant and sign agrees with direct integration to relative error < 2·10^{−9} in 17 cases (d from 4 to 30; l = 0,1,2,3; κ = s−1 and κ < s−1). The definition as a double integral was tested by Monte Carlo in 5 cases (agreement within 1.5 standard errors).
**The remark on d ≤ 37** ((∗) with some κ > s/2 for all s ∈ [8,d−7]) is confirmed on a grid (step 0.5 in s and κ): it holds for d ≤ 37 and fails for d = 38, s ≈ 18.5–20. It is numerical only, as the text says. For fixed s ≥ 8 and d → ∞, P → θ(a+κ/2)−θ(a) → πκ/4 > π as η → ∞, so (∗) fails, as stated.

**Exact check at σ = 2 (s = d−3).** (l−iξ)(l+2−iξ)(l+d−2+iξ)(l+d−4+iξ) gives −Im A_l/ξ = 2(d−4)[ξ²+l(l+d−2)+(d−2)], which is the right side 4∫(|D∂_Xu|²|X|^{2−d}+(d−2)|∂_Xu|²|X|^{−d})dx of the monotonicity formula for stationary biharmonic maps, up to the constant factor. ✓ (Formula as quoted in arXiv:2605.14052, after (1.3), read.)

## 3. Part C, Theorem (short version = Theorem B of the long version)

**Lemma 8 of Bogdan–Kulczycki–Kwaśnicki** (arXiv:math/0607561v2, text and proof read): "For every η > 0 there exists r > 0 such that RO_{D∩B_r}(P_D[λ₁]/P_D[λ₂]) ≤ 1+η for all open D ⊂ B and nonzero nonnegative measures λ₁, λ₂ on B^c satisfying (10)"; (10) is finiteness of the Poisson integral at one point of D. Here d = 1,2,…, 0 < α < 2, D is any non-empty open set (possibly disconnected), P_D(x,y) = ∫G_D(x,v)ν(v,y)dv, RO := 1 on the empty set. The quotation in the text is correct. ✓ The set is scale invariant ((34), (35) there). ✓

**Step (1).** 1−s = α−d, 1 < s, so α < d and |x|^{1−s} is a multiple of the Riesz kernel; c₁ = κ_α/(1−s) with (−Δ)^{α/2}|x|^{α−d} = κ_αδ. ✓
- *Convergence.* Let ε_R = ∫_{|y|>R}|y|^{−s−1}dμ → 0. For |x| < R/2 the tail ∫_{|y|>R}[K(x−y)−K(−y)]dμ is ≤ C|x|ε_R. On a shell |x| ~ ρ ≥ R/2 its mean is ≤ C[ρε_R + ρ^{−s}μ(B(0,4ρ)∖B(0,R)) + ∫_{R<|y|<4ρ}|y|^{−s}dμ] ≤ C′ρε_R (s < d is used for the mean of |x−y|^{−s}). So the L¹((1+|x|)^{−d−α}) norm of the tail is ≤ Cε_R, because α > 1. ✓ The same estimate gives F ∈ L¹((1+|x|)^{−d−α}). ✓
- *Mean value property.* (Self-contained proof, instead of the reference.) w_ε = w∗φ_ε is smooth and Δ^{α/2}w_ε = 0 near Ū. With η ∈ C_c^∞(D), η = 1 near Ū, Dynkin's formula for ηw_ε and the Ikeda–Watanabe formula for (1−η)w_ε give w_ε(x) = E_xw_ε(X_{τ_U}); let ε → 0 (w continuous, integrable tail). ✓

**Step (2).** Let U_n ↑ D_R, Ū_n ⊂ D_R compact, T = lim τ(U_n). If T < τ(D_R), then X_T ∈ D_R lies in some U_m, but X_{τ(U_n)} → X_T (quasi-left-continuity) and X_{τ(U_n)} ∉ U_n, a contradiction. So T = τ(D_R) < ∞ a.s. ✓ w(X_{τ(U_n)}) → w(X_{τ(D_R)}), dominated by sup_{B(0,2R)}|w| + |w(X_{τ(D_R)})|1_{|X_{τ(D_R)}|>2R}: a jump beyond 2R already leaves B(0,R), and its law has density ≤ P_{B(0,R)}(x,y) ≤ C|y|^{−d−α}. ✓ No regularity of boundary points is used; irregular points of supp μ do no harm, because w is continuous there.

**Step (3).** w_R^± ≥ w^± is Jensen's inequality for t ↦ t^±. With τ = inf{t ≥ 0: X_t ∉ ·} the first exit from D_{R′} after τ(D_R) is τ(D_{R′}) pathwise, so w_{R′}^±(x) = E_xw_{R′}^±(X_{τ(D_R)}) ≥ w_R^±(x) for R′ > R. ✓ (G) gives finite limits at x₀. Harnack: for R ≥ R₀, w_R^± = P_{D_{R₀}}[1_{|y|≥R₀}w_R^±dy], and BKK Lemma 3 (valid for disconnected D) gives a constant independent of R. ✓ Monotone convergence gives W^±(x) = E_xW^±(X_{τ(D_R)}) for all R. ✓ W^± = 0 on supp μ, w = W⁺−W⁻. ✓

**Step (4).** The exit law of D_R on {|y| ≥ R} is P_{D_R}(x,y)dy, without mass on the sphere ((19), (22) in BKK), so W^± = P_{D_R}[1_{|y|≥R}W^±dy]. If W_e^± ≢ 0, the measure is non-zero for every large R. Lemma 8 with R → ∞ and η → 0: the ratio of two non-zero functions among the W_e^± is constant on every D∩B(0,ρ), hence on D. ✓ So F·e = c_eM for all e, F = Mλ, M ≥ 0. ✓

**Step (5).** F = 0 ⇒ ∂_eμ = 0 for all e ⇒ μ = c·m_d. ✓ Otherwise ∂_eμ = 0 for e ⊥ λ and μ = m_{d−1}⊗ν. ✓ No atoms: an atom w at p gives f(p+δ)−f(p−δ) ≥ (2w−o(1))δ^{−β} for the average over δ ∈ (r,2r), since r^β·(contribution of 0 < |τ−p|) → 0. ✓
- *Gap in the text (small).* Items (17), (19) of the sheet are about reflectionless ν; the text does not show that ν is reflectionless. It is: with K^{(ε)} = K∗φ_ε the pairing of f with μ is −∫f(F∗φ_ε)dμ, and ε → 0 gives −∫fF dμ = 0. Item (19) without (H1) is marked in our paper as checked by one pass only (Corollary "Supports without isolated points"). Fix C-2 avoids both items.

**Fix C-2: step (5) without the sheet.** Let μ = m_{d−1}⊗ν ≠ 0, F(x) = c_{d,s}f(x_d)e_d, f continuous, f = 0 on supp ν (c_{d,s} > 0; Fubini, the tangential part vanishes by oddness).
1. On every component of ℝ∖supp ν, f′(t) = −β∫|t−τ|^{−β−1}dν(τ) < 0, β = s−d+1.
2. A bounded component (a,b) is impossible: f(a) = f(b) = 0. So supp ν is a closed interval.
3. If supp ν = [p,q] is bounded, then ν is finite and f has the same limit c′ at ±∞. f decreases from c′ to 0 on (−∞,p), so c′ > 0, and from 0 to c′ on (q,∞), so c′ < 0: impossible. (p = q, a single atom, is included.)
4. If supp ν = ℝ, then F = 0 and μ = c·m_d.
5. If supp ν = [p,∞), then f > 0 on (−∞,p) and f = 0 on [p,∞). The functions F·e_d and (p−x_d)_+^{α/2} are both continuous, non-negative, α-harmonic in {x_d < p} and 0 elsewhere; steps (2)–(4) (Lemma 8) apply to both, so F·e_d = c(p−x_d)_+^{α/2}. The measure μ₀ = (x_d−p)_+^{β/2}dx has the field c₀(p−x_d)_+^{α/2}e_d, c₀ > 0 (α/2 = 1−β/2). So ∂_d(μ−(c/c₀)μ₀) = 0, both measures vanish on {x_d < p}, and μ = (c/c₀)μ₀.
So the only classical input besides Lemma 8 is that t_+^{β/2} has a constant field on (0,∞); it is the identity Γ(1+β/2)/Γ(2−β/2) = Γ(β/2−1)/Γ(−β/2), checked by the reflection formula and numerically.

**Special cases and degenerate situations.**
- *Empty complement.* D = ∅: F = 0 on supp μ = ℝ^d, μ = c·m_d. ✓ *Bounded D* (or D with τ_D < ∞ a.s. and w bounded): w_R^± = 0 for large R, so F = 0; no contradiction arises. *Unbounded D*: treated by D_R. ✓
- *m_d:* F = 0. *Half-space:* F = c(x_d)_−^{α/2}e_d is ≥ 0 and α-harmonic, so E_{x₀}|F(X_{τ(R)})| = |F(x₀)| and (G) holds; F is unbounded, so it does not contradict the first statement. ✓ *Hyperplanes and spheres:* the field is of size dist^{−β} near the support, not continuous; correctly excluded. ✓ *Slab with a smooth density:* excluded by item 3 above.
- *Bounded F, short direct check.* For bounded F, |w(x)| ≤ S·P_x(|X_{τ(D_R)}| ≥ R) → S·P_x(τ_D = ∞). If μ = m_{d−1}⊗ν ≠ 0, supp μ contains a hyperplane, which the process with α > 1 hits a.s.; so F = 0. This agrees with the theorem.
- *"The class".* ρ ∈ L^p_loc with p > d/(d−s) means p′ < d/s, K ∈ L^{p′}_loc, so F is continuous; reflectionless ⇒ F constant on supp μ. ✓

**Hypotheses to state (Fix C-1).** μ is a locally finite measure, not assumed nice and not assumed diffuse. "Nice" would make the theorem empty: by Jaye–Nazarov II, Proposition 3.3, the only nice reflectionless measure is 0 for d−1 < s < d.

**Condition (G)** is used only for the finiteness of W^±. I did not find an argument that it follows from the other hypotheses (they give only w = o(|x|) in the mean), and no example where it fails. The text claims neither. ✓

Verdict for the Theorem (C1, C2): **VALID WITH FIXES** (C-1, C-2, C-3 credits).

### 3.1. The "second, independent proof" for bounded fields (long version; sketch)
Claim: a reflectionless μ (diffuse, restricted growth) with F ∈ L^∞ is c·m_d; continuity is not assumed.
- (a) ✓. U is Lipschitz, (−Δ)^{α/2}U = c′μ−λ₀ with c′ > 0 after a choice of sign; testing with cut-offs of B(x,2r) gives μ(B(x,r)) ≤ C(Sr^s+|λ₀|r^d) (α > 1, d+1−α = s), and letting r → ∞ gives λ₀ ≥ 0. (The sign of λ₀ is not discussed in the text.)
- (b) **Gap.** "The mean of F over μ near z_k is nearly the constant far field" needs a doubling scale comparable to dist(x_k,supp μ); a doubling scale need not exist there (μ(B(z,r)) may decay faster than every power). Also, density tending to 0 does not give continuity (no Dini condition).
- *Fix C-4.* (b1) Θ(r) = sup_{x,t≤r}t^{−s}μ(B(x,t)) → 0: otherwise blow-ups μ_k = r_k^{−s}μ(x_k+r_k·) satisfy μ_k(B(x,r)) ≤ C(r^s+r_k^{d−s}r^d); they are uniformly diffuse with uniformly restricted growth (s+1 > d), so by Jaye–Nazarov I, Corollary 8.5, a weak limit is reflectionless, nice and non-zero, against II, Proposition 3.3. (b2) Use the Collapse Lemma: Jaye–Nazarov I, Lemma 6.4 and Corollaries 6.5, 6.6 at small scales. Their proofs (Lemmas 5.1–5.3, Proposition 6.1, Lemmas 6.2, 6.3) use niceness only through μ(B(y,t)) ≤ Λt^s and ∫(δ+|x−y|)^{−s−1}dμ(y) ≤ C/δ for t, δ ≤ M(ε)r. By (a) both hold with fixed constants if M(ε)r ≤ 1, because ∫_0^∞t^{d−1}(δ+t)^{−s−1}dt < ∞ for d < s+1. So |F(x)| > ε and r = dist(x,supp μ) ≤ r₀(ε) imply μ(B(x,M′r)) ≥ τ′r^s, which (b1) forbids for small r; and F = 0 almost everywhere on supp μ. So F → 0 uniformly at supp μ.
- (c) ✓ after (b): dist(x_k,supp μ) ≥ r > 0; the translates converge (α > 1 allows Lipschitz growth); in B(0,r) the gradients converge uniformly; 0 = c∫(S−w)|y|^{−d−α}dy forces ∇U_∞ = Se; c′μ_∞ = λ₀m_d, μ_∞(B(0,r)) = 0, so λ₀ = 0 and μ is nice, hence 0.
Verdict: as written a sketch with a gap in (b); **VALID WITH FIX C-4**. It is not needed for C1 as stated (continuous F).

### 3.2. Corollary (cones), C3
- μ(rE) = r^gμ(E), μ ≠ 0 locally finite: g > 0 or μ = cδ₀ (no continuous field); restricted growth ⇔ g < s+1. ✓ 0 ∈ supp μ, so F(0) = 0; F(rx)−r^{g−s}F(x) does not depend on x and is 0 at x = 0; so F is homogeneous of degree a = g−s < 1, and continuity at 0 gives a > 0 or F = 0. ✓
- Extension with weight z^{1−α}, 1−α ∈ (−1,0) (an A₂ weight), converges since a < 1 < α. For a homogeneous solution the eigenvalue is a(a+d−α) (radial part ρ^{α−d−1}∂_ρ(ρ^{d+1−α}∂_ρ·)). ✓
- Without a Dirichlet part, the homogeneous solutions, reflected evenly, are polynomials, the eigenvalues are k(k+d−α), k = 0,1,2,…; the second one is 1+d−α (x₁,…,x_d). ✓ a ↦ a(a+d−α) increases for a > 0 (d > α), so a < 1 gives an eigenvalue < 1+d−α. ✓
- *Detail to add (Fix C-5).* The trace φ_e of the extension ũ of F·e must lie in the form domain of the mixed problem (closure of the Lipschitz functions vanishing near E = supp μ∩S^{d−1}). ũ is continuous up to z = 0 and vanishes on supp μ, so (ũ∓ε)^± vanishes near supp μ; test the equation with η²(ũ−ε)^+ : ∫z^{1−α}η²|∇(ũ−ε)^+|² ≤ 4∫z^{1−α}((ũ−ε)^+)²|∇η|² uniformly in ε; let ε → 0. By homogeneity φ_e is in the form domain and is a weak eigenfunction. ✓
- Min–max: the form domain is smaller than H¹(S^d_+;z^{1−α}), so λ₂(E) ≥ 1+d−α. Then φ_e ≠ 0 belongs to λ₁(E), which is simple (S^d_+ is connected). So F·e = c_eM for all e. ✓ Step (5)/Fix C-2 applies; homogeneity forces p = 0. ✓
- *Numerics* (`partC_checks.py`, d = 2, α = 1.2, 1.5, 1.8, Dirichlet arcs of relative length 0, 1/16, …, 1): λ₂(∅) = 1+d−α, λ₂(E) ≥ λ₂(∅) in all cases; λ₁(half circle) ≈ (α/2)(α/2+d−α), the half-space solution; λ₁(full circle) = 2α.
- *Test with radial densities.* For |x|^γ, γ < β, the field is a non-zero multiple of |x|^{γ+d−s−1}x times Γ(1−(γ+α)/2)Γ((d+γ)/2)/(Γ(−γ/2)Γ((d+γ+α)/2)), which for −d < γ < β = 2−α vanishes only at γ = 0. Agrees with C3.
Verdict: **VALID WITH FIXES** (C-1, C-5; both only add detail).

## 4. The blind statements
| Statement | True? | Correctly formulated? |
|---|---|---|
| B1 (g < s−1 if s ≤ 5 or s ≥ d−3 or d ≤ 19) | yes | yes |
| B2 (s ≥ 5, g < 4) | yes | yes |
| B3 (s ≥ max(3,d−7), g < (s+1)/2) | yes | yes |
| B4 (phase in (0,π) for d ≤ 19; false for d = 20, s = 11) | yes | yes; for b = 0 the limit b → 0+ is −π/2+arg Γ(1+iη), as intended |
| C1 (bounded F ⇒ c·m_d) | the intended statement is true | **no**: "nice" makes it vacuous |
| C2 ((G) ⇒ c·m_d or half-space) | the intended statement is true | **no**, same reason |
| C3 (homogeneous μ) | the intended statement is true | **no**, same reason |

**Defect in Part C of `blind_statements_A.md`.** "Let μ ≠ 0 be nice with ∫(1+|x|)^{−s−1}dμ < ∞", where "nice" means μ(B(x,r)) ≤ Λr^s for all balls. For d−1 < s < d neither m_d nor (x_d)_+^{β/2}dx is nice (growth r^d, r^{d+β/2}). A nice μ with a continuous field vanishing on supp μ is reflectionless (Section 3, step (5)), so it is 0 by Jaye–Nazarov II, Proposition 3.3. So no μ ≠ 0 satisfies the hypotheses, and C1–C3 can be "proved" in one line. **Correction:** "Let μ ≠ 0 be a locally finite measure on ℝ^d (not assumed nice) with ∫(1+|x|)^{−s−1}dμ < ∞." The remaining text of Part C is right, including the hint about the line. A blind reconstruction made from the old wording counts only if it does not use niceness or Proposition 3.3. (Reported to the coordinator during the audit, 29 December, about 12:05 PT.)

**Small wording point in "Notation".** "∫(1+|x|)^{−s}dμ < ∞ (μ is 'diffuse at infinity')" mixes the two hypotheses of Lemma 10.1. Uniform diffuseness at infinity is a separate condition; every nice μ satisfies it. The conclusion quoted there is correct for nice μ. The same mix-up is in Step 2 of the short proof of Theorem A ("Then ∫(1+|x|)^{−s}dμ < ∞ and μ is diffuse at infinity").

## 5. Literature

**Part B.**
1. *The question itself.* No answer to Question 10.4 of Jaye–Nazarov II was found, for all large R or along a sequence. Searches (29 December 2026): reflectionless measures + growth at infinity / Question 10.4 / monotonicity formula / inner variations; the 2026 papers on reflectionless measures (arXiv:2609.32179, which assumes a lower growth bound; Tolsa's ICM survey arXiv:2607.16457, Question 4.10, flatness still open) do not treat it. So the statements B1–B3 are new as far as I can tell.
2. ***The positivity in Step 1 is known and must be credited.*** S. Eilertsen, *On weighted fractional integral inequalities*, J. Funct. Anal. **185** (2001), 342–366, DOI 10.1006/jfan.2001.3777, studies exactly the inequality
 −∫((−Δ)^λu)(x·∇u)|x|^{2λ−n}dx > 0, 0 ≠ u ∈ C_0^∞(ℝⁿ) real ((6) = (41) there),
 which is Q_0 > 0 with n = d, λ = σ. He diagonalizes it by spherical harmonics and the Fourier–Laplace transform in log|x|, with the same quotient of Gamma functions. Introduction, verbatim up to notation: "We show in Section 5 that (6) holds for all λ ∈ (0,2] ∪ [n/2−2, n/2) but not for λ ∈ (2+ε, n/2−2−ε), if ε > 0 is given and n is large. We also provide the exact condition". The range is s ≥ d−3 or s ≤ 5, the hypothesis of Theorem A. The exact condition (Remark at the end of Section 5) is a sign condition on the imaginary part of the Gamma quotient for the degree 0 alone, that is, P_0 ∈ [0,π]; higher degrees follow from the maximum principle. (Read in a machine-read full text; the number of the theorem in Section 5 was not legible, and I could not open the PDF.) For λ = 2: V. Maz'ya, B. Plamenevskii (1981); V. Kozlov, V. Maz'ya, J. Rossmann, *Spectral problems associated with corner singularities* (2001).
 What remains new in Part B: the use of this inequality as a monotonicity formula for reflectionless measures, the lower bound by ν(B(p,t)), the localization and iteration (Steps 2–4), the fields |x−p|^{−κ}(x−p) with κ < s−1 and condition (∗), and, as far as I can see, the explicit bound d ≤ 19 (not found in the paper of Eilertsen). Our paper `paper/riesz-square-function` cites Eilertsen's earlier paper (Ark. Mat. 38 (2000)), not this one.
3. *Related:* monotonicity formulas for higher order fractional equations: M. Fazly, J. Wei (arXiv:1410.5400, 1 < σ < 2); S. Luo, J. Wei, W. Zou (arXiv:1609.00705, 2 < σ < 3; polyharmonic case with restrictions on n). They concern Lane–Emden equations, not measures.

**Part C.**
1. No statement on reflectionless measures with a continuous or bounded field for d−1 < s < d beyond Jaye–Nazarov II, Proposition 3.3 (nice measures) was found. C1–C3 are new as far as I can tell.
2. *The mechanism is known and should be credited.* (i) K. Bogdan, T. Kulczycki, M. Kwaśnicki (2008), as in the text; for cones also R. Bañuelos, K. Bogdan, *Symmetric stable processes in cones*, Potential Anal. 21 (2004), 263–288 (unique non-negative homogeneous α-harmonic function of a cone). (ii) "A boundary Harnack inequality at infinity makes all directional derivatives proportional, so the solution depends on one variable" is the classification of global solutions in L. Caffarelli, X. Ros-Oton, J. Serra, *Obstacle problems for integro-differential operators: regularity of solutions and free boundaries*, Invent. Math. 208 (2017), 1155–1211, Theorem 4.1 (there for convex solutions, u ≥ 0, |∇u| ≤ CR^{s+α}). (iii) The eigenvalue argument on the weighted half-sphere for homogeneous solutions of degree < 2: L. Caffarelli, S. Salsa, L. Silvestre, Invent. Math. 171 (2008), 425–461, Section 5 (there with convexity and the first eigenvalue; here the second eigenvalue and no convexity or sign).
3. *Classical relative:* the global solutions of the obstacle problem for the Laplacian have half-spaces, ellipsoids, paraboloids and cylinders over them as contact sets (null quadrature domains; S. Eberle, A. Figalli, G. Weiss, Ann. of Math. 201 (2025), 167–224). There a uniform background is present and the gradient grows linearly. In Part C restricted growth gives F = o(|x|) in the mean, so limits of this kind (for example measures on paraboloids) are not counterexamples.

## 6. What the results settle on the two sheets

**N055** (open list of the sheet: (i) exponent s/2+ε for all large R; (ii) the same along a sequence R_j → ∞ for integer s and for non-integer 3 < s < d−3, d ≥ 12; (iii) μ(B(0,R)) ≥ cR^s). Always 1 < s < d−1, μ ≠ 0 nice and reflectionless.
- *Settled:* item (ii) for 2 < s < 8 (every d), for s ≥ d−7, s > 2, and for all s > 2 if d ≤ 19; integers included. Exponents (every g below): s−1 if s ≤ 5 or s ≥ d−3 or d ≤ 19; 4 if s ≥ 5; (s+1)/2 if s ≥ max(3,d−7). Checked: s−1 > s/2 ⇔ s > 2; 4 > s/2 ⇔ s < 8; for 2 < s < 3, s ≥ d−7, Theorem A (s ≤ 5) applies. ✓
- *Open in item (ii):* s = 2 (d ≥ 4), and 8 ≤ s < d−7 with d ≥ 20. For 20 ≤ d ≤ 37 only the numerical check of (∗) is missing a certificate; for d ≥ 38 condition (∗) fails for some s (numerically d = 38, s ≈ 18.5–20).
- *Not touched:* items (i) and (iii) for every s. The first headline of the sheet (Question 10.4 itself, which asks for all large R) keeps its present ranges. For non-integer s ≤ 11/3 and for 4 < s ≤ 13/3 the older exponent 2⌈s⌉/3 (where the sheet proves it) is at least as good.
- *Wording for the sheet:* the result answers the version of Question 10.4 "for a sequence of radii", not Question 10.4.

**N060** (d−1 < s < d; the full description is asked).
- *Settled:* a reflectionless μ ≠ 0 whose renormalized field is continuous (normalized to be 0 on supp μ) is c·m_d if the field is bounded, and c·m_d or a half-space measure c·(x_d)_+^{(s−d+1)/2}dx (up to a rigid motion) if (G) holds or if μ is homogeneous. With Fix C-4, the statement for bounded fields does not need continuity.
- So, for the last open item ("structure of non-product reflectionless measures beyond the concentric spheres"): a non-product example must have a discontinuous (possibly unbounded) field or violate (G), and it is not homogeneous if its field is continuous.
- *Open:* the description of product measures with atoms; discontinuous fields (parts on hypersurfaces); continuous fields that violate (G) (no example known); full support without continuity of the field (with a continuous field it is trivial: F = 0 everywhere, so μ = c·m_d).
- The sentence in the text "no cone gives a new example with a continuous field" is correct.
- *Suggestion (not proved, not part of the verdict): how (G) could be removed.* (G) holds as soon as no component F·e changes sign. If F·e changes sign, let u be its extension to ℝ^{d+1}_+ (weight z^{1−α}); u^± are subsolutions with disjoint supports, and F = o(|x|) in the mean gives u = o(|X|). The Alt–Caffarelli–Friedman argument excludes this if a(λ₁(Ω₊))+a(λ₁(Ω₋)) ≥ 2 for all disjoint open Ω_± in the half-sphere (weight z^{1−α}, no condition on the part of the equator that Ω_± touch), where a(a+d−α) = λ. The min–max argument of Section 3.2 gives only max(a₊,a₋) ≥ 1. Without a weight, Friedland–Hayman inequalities with Neumann conditions are known for convex cones (T. Beck, D. Jerison, J. Math. Phys. 62 (2021), 101504, Theorem I.2); here the weight z^{1−α}, 1−α ∈ (−1,0), is singular and not log-concave. This inequality would be the missing lemma for a classification without (G).

## 7. List of fixes

**Part B** (none changes a statement)
- B-1 (Step 1, general ν): write out the approximation: remove B(p,δ), convolve with φ_ε, uniform bound C_δΛδ′ν(ℝ^d) for the pairs |x−y| < δ′, Fatou on the right (text in Section 1 above).
- B-2 (**credit, mandatory**): S. Eilertsen, J. Funct. Anal. 185 (2001), 342–366, Section 5, for the positivity of Q_0 if σ ≤ 2 or τ ≤ 2 and for the exact phase condition; also Maz'ya–Plamenevskii (1981) for σ = 2. Say that the d ≤ 19 bound is an explicit consequence of that condition.
- B-3 (notation): κ is used both for the constant in (−Δ)^σU = κν and for the exponent of the test field; rename one.
- B-4 (Step 2): replace "∫(1+|x|)^{−s}dμ < ∞ and μ is diffuse at infinity" by "∫(1+|x|)^{−s}dμ < ∞, and every nice measure is uniformly diffuse at infinity"; add the cut-off of X_p near p (it is only in the long version).
- B-5 (Step 1, l ≥ 1): add the line V̂_{lm}(0) = U_{lm}(∞)−U_{lm}(0) = 0, which removes the pole of A_l(ξ)/ξ at ξ = 0.

**Part C**
- C-1 (hypotheses): "μ ≠ 0 locally finite" (not nice, not necessarily diffuse).
- C-2 (step (5)): either prove that ν is reflectionless (mollification, one line) before quoting items (17), (19), or use the elementary argument of Section 3 (Fix C-2), which needs neither item.
- C-3 (credits): Caffarelli–Ros-Oton–Serra 2017 (Theorem 4.1), Caffarelli–Salsa–Silvestre 2008 (Section 5), Bañuelos–Bogdan 2004.
- C-4 (second proof, (b)): replace (b) by the uniform decay of densities (Jaye–Nazarov I, Corollary 8.5) and the localized Collapse Lemma (I, Lemma 6.4, Corollaries 6.5, 6.6), Section 3.1; say why λ₀ ≥ 0. Without this fix call it a sketch and do not state the result without continuity.
- C-5 (Corollary): add the Caccioppoli argument that places the trace in the form domain (Section 3.2).

**Blind statements**
- S-1 (**must be corrected before the blind reconstruction of C1–C3 counts**): "nice" → "locally finite" in the hypotheses before C1.
- S-2: in "Notation", separate "uniformly diffuse at infinity" (automatic for nice μ) from ∫(1+|x|)^{−s}dμ < ∞.
