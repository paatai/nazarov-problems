# Paper audit 1, version 2 — `paper/quasisymmetry-scale/main.tex` / `main.pdf`

Auditor: paper auditor 1 (independent; did not read `AUDIT_paper_2_v2.md`).
Audited files: `main.tex` md5 8980155f1b81fc4c17b6fa508e216ef5 (1190 lines), `main.pdf` md5 62a9038816bc6bf38d777a3aa66d0d2a
(28 pp.); both equal to the committed HEAD versions.
Sources: `STATUS.md` (version-2 section, flagged items 1–10), `targets/quasisymmetry-scale/AUDIT.md` (coordinator's verdicts,
both passes), `constructor_B.md`, `audit_hostile_B.md` (F1–F8, cosmetic item, literature §4), `blind_reconstruction_B.md`
(W1–W5), version 1 (commit 44ccab1) and its paper audits.
Scratch: `paper/quasisymmetry-scale/code_audit1_v2/` (`constants_check.py` + `constants_check_output.txt`; `jump_S_copy.py`
+ `rerun_jump_S_A1.5.txt`, a byte-for-byte rerun of `code/jump_S.py`).

Status: FINAL (2026-12-08).

## 0. Verdict

**PASS.** There are no required fixes.

- No mathematical error found. I re-derived every new statement and proof (§§2.3, 6–8, 10.2–10.4, Remarks 7.5, 8.7, 8.8, 10.2,
  10.10) and every numerical constant in them, partly by an independent 30-digit computation.
- Every result stated as proved is either verified by hostile audit B and blind reconstruction B (coordinator's second-pass
  verdict) or fully proved in the paper; everything beyond the verified list is flagged in STATUS items 1–10, and I confirm each
  item (§2). Nothing unproved is stated as proved; expectations are marked "we expect, but have not proved" or "heuristic".
- F1–F8 and the cosmetic item are applied correctly (§4).
- Scope and credit match the coordinator's verdict (N083 PARTIAL) and the literature check of hostile audit B (§5).
- Bibliography correct (all DOIs and arXiv identifiers checked online; all new DLMF locators checked) (§6).
- Author line, acknowledgment line and writing rule satisfied (§7).
- `main.tex` compiles in a /tmp copy with no warnings on the final passes; with the timestamp pinned to the PDF's CreationDate
  the rebuild is byte-identical to `main.pdf` (md5 62a90388…, as in STATUS.md) (§8).

Two optional, non-blocking notes (code comment value 1.71; one missing issue number) are in §9.

## 1. Line-by-line check of the mathematics

### 1.1 Sections 1–5 (version-1 material, Theorems A, A′)
- Diffed against version 1 (`git show 44ccab1:paper/quasisymmetry-scale/main.tex`, md5 027c8ed2…, = the FINAL v1 of
  STATUS.md). Sections 3–5 (Definition 3.1 to Lemma 5.3): 275 lines each; the only changes are A → I for I₀(2c) in
  §4.2 (definition, (R3), (N4)), Step 3 of Proposition 4.8 and (4.13), and one added last sentence in Remark 4.12
  ("The constructions of Sections 7 and 8 avoid this zonal term …"), which is correct (the polynomials f_n of (7.1) and
  (8.4) vanish at 0, so Lemma 3.5 has no P_n term). §§2.1–2.2: identical. §9: statements and proofs identical to v1
  Proposition B, Corollary B′, Lemma C (only moved from §1 to §9 and unlettered). Propositions 10.1 and 10.8: identical up
  to A → I. These parts passed two paper audits in version 1; I re-read them and found nothing new.
- §2.3 (new): Lemma 2.8 (uniform Mehler–Heine for F_{n,j}; Λ_j decreasing on [0, j_{j,1}]) re-derived: majorant
  |a_m| ≤ (c²/2)^m/(m!)² from (−n)_m(n+1)_m = (−1)^m∏(λ_n − i(i+1)) and λ_nξ ≤ (1+1/n)y²/4 ≤ c²/2; termwise limits;
  Λ_j′ = −j!2^j y^{−j}J_{j+1} (DLMF 10.6.6), J_{j+1} > 0 on (0, j_{j,1}] since j_{j,1} < j_{j+1,1}. Correct.
  Lemma 2.9 (i)–(iii): correct (the identity G = erfc via G′ = erfc′ and G(0) = 1; the two bounds on ∫e^{−2tX−t²};
  ∫₀^∞ y erfc y dy = 1/4 by parts).
- The Bessel facts quoted in §2.3 are correct as stated (j_{ν,1} > ν, monotonicity/continuity in ν, McMahon-type
  asymptotics j_{ν,1} = ν + 1.8557571ν^{1/3} + O(ν^{−1/3}), DLMF 10.21.40).
- §1 statements (Theorems B, B_k, Corollaries C, D, Proposition E) agree exactly with what §§7, 8, 10.2 prove (constants
  4.04, 8.1, 4.04k, 8.1k, k(c) ≤ max{1, ⌈c⌉}, c_n = j_{k_n,1} − 1, α_* = min{α, π}, a_n = (n/c)sin(c/n) with
  a_n ≥ 1 − c²/(6n²)).

### 1.2 Section 6 (the jump function, Lemma 6.7)
- (6.3): Re Z = 2A cosh(x/2) sin(y/2), Re(Z²) = 2A²(1 − cosh x cos y). Symmetries of s. Correct.
- Cut-off (F3, gluing length): the transition interval has length 2π/3 > 1; the explicit mollified piecewise-linear χ has
  slope 1/(2π/3 − 0.2) = 0.52787 < 0.53. Correct.
- Bounds for g: on 𝓛, cos y ≤ −1/2 and sin(y/2) ≥ √3/2, so Re Z ≥ √3A, Re(Z²) ≥ 2A² + A² cosh x ≥ 3A² + A²x²/2, and
  Lemma 2.9(i) gives |g| ≤ e^{−3A²}e^{−A²x²/2}/(2√(3π)A). Correct.
- (6.8), recomputed (`constants_check_output.txt`): 1/(2√(3π)) = 0.1628675 < 0.16288; ‖g‖₁ coefficient
  (4π/3)(0.16288)√(2π) = 1.710198 ≤ 1.72 (exact value of the chain (2π/3)√(2/3) = 1.710066); ‖wg‖_∞ coefficient
  0.16288(e^{−1/2} + 4π/3) = 0.781062 ≤ 0.782; ‖wg‖₁ coefficient (4π/3)(0.16288)(2 + (4π/3)√(2π)) = 8.528199 ≤ 8.53
  (A ≥ 1 used for 1/A³ ≤ 1/A²). Correct.
- (6.9): |v| ≤ 2‖g‖_∞ + ‖g‖₁/π gives 0.873493 ≤ 0.88; |ζv| ≤ ‖g‖₁/π + 2‖wg‖_∞ + ‖wg‖₁/π gives 4.826676 ≤ 4.9. Correct.
- Holomorphy: ∂_ζ̄[χ(Im ζ)] = (i/2)χ′, so ∂_ζ̄G = g; v continuous; Cauchy–Pompeiu sign checked; Weyl's lemma. Correct.
- Symmetries (F3): g(w̄) = −conj g(w) and g(−w) = g(w) checked from χ′ odd, s odd, s(w̄) = −conj s(w); hence v and S odd and
  S(ζ̄) = −conj S(ζ); Taylor coefficients purely imaginary. Correct.
- (S1): case y ≥ 4π/3 (S − 1 = −v) and case π/2 ≤ y ≤ 4π/3 (Re(Z²) ≥ 2A², Re Z ≥ √2A cosh(x/2)); 2 max_{u≥0} u/cosh u =
  1.3254868 < 1.3255; (1.3255 + 4π/3)/√(2π) = 2.199884 ≤ 2.2. Tight but correct.
- (S2): sin(y/2) ≥ y/π on [0, π], erfc decreasing, |v| ≤ 0.88e^{−3A²}/A ≤ 0.9e^{−3A²}/A. Correct.
- (S3): |sinh(ζ/2)|² = sinh²(x/2) + sin²(y/2) ≤ cosh²(x/2); 4A/√π + 1.05 ≤ 5A for A ≥ 1 (0.88e^{−3} = 0.0438). Correct.
- (S4): r_j = log j − log log j − log(4kA²), 4kA²e^{r_j} = j/log j, e^{r_j} ≤ j, Cauchy's inequality, (9/8)(3/2) = 27/16. Correct.

### 1.3 Section 7 (Theorem B, Proposition 7.3, Remark 7.5)
- Parameters: (A1), (A2) attainable since η_A, X_A → 0; ω_n = 6.4ρ_n(27/32)^n equals ρΣ_{m≥n}(27/32)^m; (B1)–(B4) hold for
  large n ((B3) by Lemma 2.8 and Λ₁ ≥ μ₁ on [0, c]). Tail (7.2): uses (S4) for m ≥ n ≥ j₁(1, A) and ρ ≤ ½ log m. Correct.
- Construction: coefficients iS_{j−1}(ρ/ε)^j real (Lemma 6.7); f_n(0) = 0 and deg f_n ≤ n give u ∈ 𝓗_n, u(𝐧) = 0.
- Proposition 7.3: T_n[q](z) = −2|Im ζ₁|F_{n,1}(ξ) ≤ −πμ₁/2 by (B3) and |Im ζ₁| ≥ π/2. Endpoint term ≤ 2η_A + 2ω_n.
  Path Γ = [0, iσπ/2] ∪ [iσπ/2, ζ₁] ⊂ D̄(0, |ζ₁|) (convexity), so |t − z| ≤ 2ε and Lemma 3.8 (valid for all z, t) with (B2)
  gives |R_z′| ≤ λ_nεI. First segment: ∫₀^{π/2} y|S(iσy) − σ| dy ≤ (π/(2A))²·¼ + (0.9e^{−3A²}/A)(π²/8) = X_A. Second segment:
  σ Im ζ ≥ π/2 (monotone), (S1), length ≤ ρ + π/2. Total length ≤ ρ + π. Sum:
  [2 + (1 + π/2)c²I]η_A + c²I X_A + [2 + (1 + π)c²I]ω_n ≤ πμ₁/8 + πμ₁/8 + πμ₁/16 = 5πμ₁/16 by (A1), (A2), (B4), ρ > 1.
  The two-sided bound is exactly |u − T_n[q]| ≤ 5πμ₁/16, and u ≤ −πμ₁/2 + 5πμ₁/16 = −3πμ₁/16. Correct.
- Proof of Theorem B: u(iε) < 0 (ρ ≥ π/2 by log n ≥ π); {u > 0} ∩ B(𝐧, r) ⊂ {|z| ≤ ε, |Im z| < πε/(2ρ)} of area ≤ 2πε²/ρ;
  area element ≤ 4 dm; Area B(𝐧, r) = 4πε²/(1+ε²); ratio ≤ 4(1+ε²)/log n ≤ 4.04/log n. The step 4.04 log λ_n ≤ 8.08 log n +
  4.04/n ≤ 8.1 log n is equivalent to n log n ≥ 202 (0.02/4.04 = 1/202), now part of (B1) (cosmetic item). Correct.
- Remark 7.5 (F6): s(x) = −i erfi(2A sinh(x/2)), log erfi y ~ y², e^ρ = √n, so |f(ε)| = ρ|S(ρ)| = exp((1+o(1))A²√n)
  (S − s = −v bounded on ℝ). |F_{n,j}| ≤ I₀(√2c) ≤ I from the majorant of Lemma 2.8. Cauchy's inequality on
  |ζ| = ρ + 1/log n with (S3) gives |u| ≤ exp((4+o(1))A²√n) (e^{ρ+1/log n} = √n(1 + o(1)); prefactors e^{o(√n)}). Off the
  strip |u| ≤ 2ρI + 5πμ₁/16 ≤ 2ρI + 1 (μ₁ ≤ 1). The size exp((1+o(1))A²√n) of max|u| is stated as expected, not proved.
  Correct.

### 1.4 Section 8 (Theorem B_k, Corollaries C, D, Remarks 8.7, 8.8)
- Geometry: k ≤ s₀ ≤ πk/2. Lemma 8.1(i): P_j lies on the bisector at distance s₀ sin(π/2k) = π/2 from both bounding lines;
  the nearest line L_l to a point of V_j is a bounding line; hence O ∩ V_j = T_j and O = ∪T_j. (ii) Re(e^{−i(j+½)π/k}(P_j + w))
  ≥ s₀. (iii) α ≥ π/(2r), sin kα ≥ (2/π)kα ≥ k/r, sign (−1)^j. Correct (k = 1 checked separately: T₀ = {Im ζ ≥ π/2}).
- Lemma 8.2: the reflection identity uses S odd (F3) and e^{iπl/k} = −e^{−iπ(k−l)/k}; S_k(ζ̄) = −conj S_k(ζ) re-derived;
  ∏_l sin(θ − πl/k) = (−1)^{k−1}2^{1−k} sin kθ (checked by hand for k = 2, 3); telescoping bound with |a_m| ≤ 1 + η_A. Correct.
- Parameters: (A_k) attainable; (B1_k)–(B5_k) hold for large n (M_k is a finite number depending on k, A). Tail (8.5): for
  m ≥ n − k + 1 ≥ j₁(k, A), ρ ≤ ½·1.0074 log m and 27·1.0074/32 = 0.84999375 < 0.85; Σ_{m≥N} 0.85^m = 0.85^N/0.15 ≤ 7·0.85^N.
  Correct.
- Proposition 8.6: T_n[q](z) = 2Re(iσ_jζ₁^k)F_{n,k} = −2|Im ζ₁^k|F_{n,k}(ξ) ≤ −kμ_kr₁^{k−1} (Lemma 8.1(iii), (B3_k)).
  Endpoint 2kr₁^{k−1}η′_A + 2ω_{k,n}; Γ = [0, P_j] ∪ [P_j, ζ₁] ⊂ D̄(0, r₁) since |P_j| = s₀ ≤ r₁; on [0, P_j] the integrand is
  ≤ s₀^k(M_k + 1) over length s₀; [P_j, ζ₁] ⊂ T_j ∩ D̄(0, r₁) (convex), integrand ≤ kr₁^{k−1}η′_A over length ≤ 2r₁; truncation
  ≤ ω_{k,n}·3ρ. Total 2(1 + c²I)kr₁^{k−1}η′_A + (c²I/ρ)s₀^{k+1}(M_k + 1) + (2 + 3c²I)ω_{k,n} ≤ (¼ + ⅛ + ⅛)kμ_kr₁^{k−1} by (A_k),
  (B5_k), (B4_k), r₁ ≥ 1. Two-sided bound and u ≤ −(k/2)μ_kr₁^{k−1} follow. Correct.
- Theorem B_k: ρe^{iπ/2k} = P₀ + (ρ − s₀)e^{iπ/2k} ∈ T₀ (ρ ≥ s₀ by (B1_k)), so u ≢ 0; k strips, each in a 2ε × πε/ρ rectangle;
  ratio ≤ 4k(1+ε²)/log n ≤ 4.04k/log n ≤ 8.1k/log λ_n. Correct.
- Corollary C: j_{k,1} > k ≥ c for k = max{1, ⌈c⌉} (DLMF 10.21.3); r = cλ_n^{−1/2} < c/n; Question (b) with C = 8.1k(c),
  K = max{c, 1/c}. Correct.
- Remark 8.7: j_{k,1} − j_{k−1,1} = O(1), so c = k + ak^{1/3} + O(1) and k(c) = c − ac^{1/3} + O(1). Correct.
- Corollary D (F2): c′_k = j_{k,1} − 1 ∈ (0, j_{k,1}); N_k nondecreasing; k_n exists for n ≥ N₁; if n ≥ N_K and log log n ≥ K
  then k_n ≥ K, so k_n → ∞; n ≥ N_{k_n} ≥ n₀(k_n, c_n); ratio ≤ 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n. Correct.
- Remark 8.8 (flagged item 3): see §2.

### 1.5 Sections 9–10 (obstructions), §11, Appendix
- §9, Propositions 10.1 and 10.8: version-1 text (see 1.1).
- Remark 10.2 (flagged item 5): the error bound of Proposition 7.3 used only (A1), (A2), (B1), (B2), (B4) and (S1)–(S4), not
  (B3) or the sign of μ₁; with F_{n,1} ≤ −m₁/2 on y₁ ≤ nϑ ≤ y₂ (Lemma 2.8), u_n ≥ πm₁/2 − 5πm₁/16 = 3πm₁/16 there off the
  strip; strip relative area ≤ 2(1+ε_n²)/ρ_n → 0; j_{1,2} ≈ 7.0156. Correct.
- Lemma 10.3 (Barta): strong minimum principle, |∇φ|² = w²|∇ψ|² + ∇w·∇(wψ²), integration by parts. Correct.
- Lemma 10.4 (F1): in geodesic polar coordinates |∇φ|²dA = (aφ_t² + φ_φ²/(at²))t dt dφ ≤ a^{−1}(Euclidean), φ²dA = aφ²t dt dφ,
  with a_n ≤ a(t) = sin t/t ≤ 1 for 0 < t < c/n < π; factor a_n^{−2}; λ₁^D(U/n) = n²λ₁^D(U). Correct.
- Lemma 10.5: test function J_ν(κt)cos νθ, ν = π/α, positive on V (|νθ| < π/2, κt < j_{ν,1}); (φ − δ)₊ and mollification;
  Bessel equation (th′)′ + (κ²t − ν²/t)h = 0 integrated against h, boundary term δh(δ)h′(δ) = O(δ^{2ν}) → 0; α = 2π included.
  Correct.
- Proposition E: Q + W ∩ N_w = ∅ (signed distances to the bounding lines are linear and W is convex because α_* ≤ π);
  V ⊂ (Q + W) ∩ D(0, c); n² < λ_n ≤ (n²/a_n²)(j_{π/α_*,1}/(c − |Q|))². Correct; the w-term carries no factor 1/a_n, which is
  right because the metric comparison is applied to V ⊂ D(0, c) itself (slightly stronger than blind W4).
- Corollary 10.6: (i) α = α_* = π/k; (ii) both cases α ≤ π and α > π, monotonicity of ν ↦ j_{ν,1}; (iii) α_* = π;
  (iv) Lemma 10.5 gives λ₁^D(slit disc) ≤ (π/c′)² < 1, hence a test function with Rayleigh quotient q < 1 whose support has
  positive distance from R, and n² < λ_n ≤ n²q/a_n² is impossible for large n; (v) Y = h(|z|)z, h ≤ 2n, nε_n ≤ c (tan τ ≤ 2τ on [0, 1]). The paragraph after it (threshold j_{k,1}
  unimprovable for the pattern, about 2c veins, one thin vein reaches at most (π + o(1))/n) follows. Remark 10.7 is labelled
  heuristic ("The following is not a statement"). Correct.
- Proposition 10.9 (F7): (i) G_n = n²Ψ*g → δ in C^∞, Δ_{G_n} = n^{−2}Δ, weak form passes to the L¹ limit, b(Y)e^{y₃} harmonic
  in distributions, Weyl's lemma, ∂_{y₃}B = B; (ii) Chebyshev, area factor n^{−2} sin(|Y|/n)/(|Y|/n) ∈ [n^{−2}a_n, n^{−2}],
  Area B(x, c/n) ≤ πc²/n², liminf ≥ β/(2πc²); (iii) maximum principle and Green's identity against J₀(|Y|). Correct.
- Remark 10.10: |Im ζ₁|/ρ_n → |Im Y|/c, F_{n,1}(sin²(|Y|/2n)) → Λ₁(|Y|), error 5πμ₁/16 divided by ρ_n → 0; limit
  −(4/c)J₁(|Y|)|sin φ|; the Im Y-derivative jumps by ∓(4/c)J₁(|Y₁|)/|Y₁| ≠ 0 (J₁ > 0 on (0, c)); hence no L¹ limit by
  Proposition 10.9(i); for j_{0,1} < c < j_{1,1} the hypothesis b ∈ C²(B_K) of Proposition 10.8 cannot be dropped (all other
  hypotheses hold with K = c, V = D(0, c) ∩ ℝ, M_n = ρ_n); the B_k limit −2^{k+1}k!c^{−k}J_k(|Y|)|sin kφ| (error ≤ (k/2)μ_k/ρ).
  Correct.
- §10.4 opens with "Nothing in this subsection is proved"; the factual statements in it are correct (b = −J_{1/2}(|y|)sin(φ/2)
  solves Δb + b = 0 and is negative off the slit for |y| < π; strips of width π and squares of side √2π have first Dirichlet
  eigenvalue 1; such networks are compatible with Proposition 9.1). §11: the comments are correct ([NPS, Theorem 1.4] applies for all K and n ≥ 2 since λ_n ≥ 6 and K/n ≤ 1 < π;
  a positive answer to Problem 3 with K = nr_n → ∞ would force ratios ≫ 1/log n, i.e. a negative answer to the first part of
  Problem 1).
- Appendix (a)–(f), Table 1: version-1 text. (g), (h), Table 2: see flagged item 9 in §2.

## 2. Flagged items of STATUS.md (version 2, items 1–10)

1. **Two-sided error bounds (Props 7.3, 8.6) and the ⅝|b| claim.** Correct. Both proofs bound |u − T_n[q]| and T_n[q] = b
   exactly (b = −2|Im ζ₁^k|F_{n,k}(ξ)), so the two-sided bounds are what the proofs establish. ⅝|b| (§1.4): for k = 1,
   |b| ≥ 2·(π/2)·(μ₁/2) = πμ₁/2 and (5πμ₁/16)/(πμ₁/2) = 5/8 exactly; for k ≥ 1 in Proposition 8.6, |b| ≥ kμ_kr₁^{k−1} and the
   ratio is ≤ ½ ≤ ⅝. The width 2π tan(r/2)/log n = πε/ρ of the strips is right. Uses in Remarks 10.2, 10.10 and Appendix A(h)
   are consistent.
2. **Barta part (§10.2).** Correct; details in 1.5 (Lemmas 10.3–10.5, Proposition E with α_*, Corollary 10.6 (i)–(v), the
   paragraph after it).
3. **M_k.** Correct. k = 1: on [0, ±iπ/2], S(iy) = erf(2A sin(y/2)) − v(iy) with |erf| < 1, so M₁ ≤ 1 + 0.88e^{−3} = 1.0438
   ≤ 1.05. k = 2: P₀ = (π/2)(1 + i), the two factors have equal modulus, χ = 1, Re Z ≥ 0, Re(Z²) = 2A²(1 − cosh x cos x) ≥ 0
   (derivative cosh x cos x(tanh x − tan x) ≤ 0), Lemma 2.9(i) gives |erfc Z| ≤ 1, so M₂ ≤ (2.0438)² ≤ 2.05² = 4.2025 < 4.3.
   Numerically max|s(x + ix)| on (0, π/2] is 1.219, 1.279, 1.325, 1.338 for A = 1, 1.5, 3, 6 (bound 2). k = 3: I computed
   max_{[0,P₀]} 2(cosh x′ cos y′ − 1) = 1.151914 (factor l = 0, at |ζ| = 2.0436), so "about 1.15" is right (k = 4: 4.60,
   k = 5: 12.78); the angle claim (every direction within π/2k < π/4 of a line) and the entry into {cosh x′ cos y′ > 1} (second-
   order expansion 1 + t²(cos²α − sin²α)/2) are correct; the exponential size of M_k for k ≥ 3 is stated as expected, not proved.
4. **Remark 8.7.** Correct (1.4).
5. **Remark 10.2.** Correct (1.5).
6. **Remark 7.5 (F6).** Correct (1.3). The paper proves exp((1+o(1))A²√n) only for |f(ε)| and exp((4+o(1))A²√n) as an upper
   bound for |u|, and labels the size of max|u| as expected — no overclaim.
7. **Proposition 10.9 and Remark 10.10 (F7).** Correct (1.5); the sentence "Limits that are singular across V do occur
   (Remark 10.10 below)" is justified by Remark 10.10.
8. **Text.** Abstract, §§1.1–1.8, comments after Problems 1–3, §10.4: no overclaim; heuristics labelled. Checked statements
   in §1 against the proofs (1.1).
9. **Appendix A (g), (h), Table 2.** All numbers agree with the shipped outputs. (g): `jump_S.py 1.5` rerun from a scratch copy
   (157 s) reproduces `jump_S_A1.5_output.txt` exactly; 6.774e−6 → "6.8×10⁻⁶" (bound 6.869e−4 → 6.9×10⁻⁴), 2.282e−5 → 2.3×10⁻⁵
   (bound 3.825e−3 → 3.8×10⁻³), circle tests ≤ 7.05e−10 vs ≤ 3.07e−6, symmetries 3.22e−20 < 4×10⁻²⁰, (S1) ratio 0.211 ≤ 0.22,
   (S2) ratio 0.9993, |S − s| 8.119e−6 / 5.429e−5, step-halving 4.34e−11 < 5×10⁻¹¹, max|χ′| = 2/(2π/3) = 0.955. (h): all 25 rows
   of Table 2 match `sign_check_*_output.txt`; N = 518, 1242, 520, 1248, 1294; tails ≤ 2.9e−15 < 3×10⁻¹⁵; DFT cross-check
   1.7e−55 < 2×10⁻⁵⁵; grid 20 radii + rim × 176 angles (`sign_check.py` line 114); strip fractions 0.5089–0.9181 ("51 to 92 per
   cent"); `kinked_sign.py` sign changes in [3.75, 4.0], [3.8, 3.9], [5.0, 5.4]; |u − b| ≤ 0.1786 ≤ 0.18 for k = 1, 2;
   intervals [3.82, 3.83] ∋ j_{1,1} = 3.8317 and [5.12, 5.16] ∋ j_{2,1} = 5.1356; rim background at c = 3.83 ≈ −2·3·Λ₁(3.83)
   ≈ −0.002; deviation ratio 0.1036/0.0333 = 3.1 vs (2.5/1.5)² = 2.8 ("roughly"); positivity fractions 0.19–0.42; k = 3 rows
   positive and far from b. The entry +0.0072 is correctly declared unresolved.
10. **Renaming and moves.** Confirmed by diff (1.1): A → I only, no value changed; §9 identical to v1 B, B′, C.

## 3. Proved-vs-verified ledger

| Result in the paper | Verification | Status |
|---|---|---|
| Theorems A, A′, Props 9.1, 10.1, 10.8, Cor 9.2, Lemma 9.3, Lemma 5.3, §§3–5 | version 1 (hostile + blind + two paper audits); text unchanged up to A → I | OK |
| Lemma 2.8, Lemma 2.9 | Lemma 2.8: hostile B §2.1 (constructor Lemma 1.1); Lemma 2.9: classical, proved in full in the paper; both re-derived here | OK |
| Lemma 6.7 (S, (S1)–(S4), oddness) | hostile B (with F3), blind B W1 (own jump function); all constants recomputed here | OK |
| Theorem B, Prop 7.3 (sign) | coordinator VERIFIED (hostile B + blind W1) | OK |
| Prop 7.3 two-sided bound, ⅝|b| | not in the verified list; flagged item 1; proved in the paper | OK |
| Theorem B_k, Cor C, Lemmas 8.1, 8.2, Prop 8.6 (sign) | coordinator VERIFIED (hostile B + blind W2) | OK |
| Prop 8.6 two-sided bound; M_k over [0, P_j]; M₁, M₂ bounds | flagged items 1, 3; proved in the paper (M_k finiteness suffices for B_k) | OK |
| Cor D | coordinator VERIFIED with F2 (hostile B + blind W3, different c_n); proof in the paper checked | OK |
| Remark 8.7 | flagged item 4; proved | OK |
| Remark 8.8 (k ≥ 3 size of M_k; n₀ doubly exponential) | flagged item 3; stated as expected, not proved | OK |
| Prop E, Lemmas 10.3–10.5, Cor 10.6 | coordinator VERIFIED (Prop 5.3 / Cor 5.4 with F1, F4; blind W4); details flagged item 2 | OK |
| Remark 10.2 | flagged item 5; proved | OK |
| Prop 10.9 | coordinator VERIFIED (Prop 5.5 with F7; blind W5); flagged item 7 | OK |
| Remark 10.10 | flagged item 7; proved | OK |
| Remark 7.5 | flagged item 6 (F6); upper bound proved, size labelled expected | OK |
| Remarks 4.13, 10.7, §10.4, Problems 1–3 | heuristics / questions, labelled | OK |
| Appendix A | evidence only, stated as such; numbers checked (item 9) | OK |

No result is stated as proved without verification or a complete proof in the paper.

## 4. Fixes F1–F8 and the cosmetic item

| Fix | Required change | Where in v2 | Status |
|---|---|---|---|
| F1 | n > c/√6, or a_n = (n/c)sin(c/n) | a_n defined in §1.5 before Prop E; Lemma 10.4 (n > c/π, factor a_n^{−2}); Prop E and Cor 10.6 with j/a_n | applied, correct |
| F2 | Cor D: ≤ 4.04k_n/log n ≤ 4.04 max{1, log log n}/log n | Cor D statement (§1) and proof (§8.3) | applied, correct |
| F3 | S odd; gluing length | Lemma 6.7 ("entire and odd", proof via g(−w) = g(w)); §6 "length 2π/3 > 1"; used in Lemma 8.2 | applied, correct |
| F4 | Cor 5.4(ii): gaps > π; one ray | α_* = min{α, π} in Prop E; Cor 10.6(ii), (iii); (iv) slit disc, c ≤ π; Remark 10.7 "vein width; heuristic" | applied, correct |
| F5 | code docstring: surrogate s, |S − s| figures, not the theorem's u | `code/kinked_sign.py` docstring (lines 9–14); also `sign_check.py` docstring and Appendix A(h) | applied, correct |
| F6 | Remark (2) of §3: "at most exp(4A²√n) by (S3); in fact ≈ exp((1+o(1))A²√n)" | Remark 7.5, with the second part correctly downgraded to "we expect, but have not proved" for max|u| | applied, correct |
| F7 | Prop 5.5: regularity automatic; new last sentence | Prop 10.9(i); paragraph after Prop 10.9 ("every L¹ limit of every normalization … is 0"; "only locally uniformly off the diameters"); Remark 10.10 | applied, correct |
| F8 | numerics evidence only for k = 1, 2 | Appendix A(h) last sentence "So these experiments are evidence for k = 1 and k = 2 only"; Remark 8.8; k = 3 rows of Table 2 | applied, correct |
| cosmetic | n log n ≥ 202 | (B1) and (B1_k) | applied, correct |

## 5. Scope and credit

- Question (b) answered (Theorem A already; Cor C with K = max{c, 1/c}); Question (b_c) answered for every c > 0 (Cor C, with
  C = 8.1k(c) growing linearly); Question (a) with a fixed constant beyond the wavelength scale, and the optimal rate, stated as
  open (abstract, §1.4 after Cor D, §1.7 Scope, §11). This is exactly the coordinator's verdict (N083 PARTIAL).
- "As far as we know, Theorems A, A′, B and B_k and Corollaries C and D are new" (§1.6) — matches hostile audit B §4 (54 citing
  works screened). The ∂̄-gluing is credited to [NPS, §6.1], the transplantation to [NPS, §6.2]; Wang [Wa] and Muirhead–Wigman
  [MW] are described accurately and marked as not refereed / proof not checked.
- Barta's inequality credited: Lemma 10.3 is "Barta's inequality [Bar], in the form for positive supersolutions due to
  Allegretto, Piepenbrink, and Moss and Piepenbrink [Al, Pi, MP]" (§1.6 and §10.2); Prop E and Cor 10.6 "new as far as we know,
  but routine consequences of Barta's inequality, domain monotonicity and the Dirichlet eigenvalues of circular sectors";
  Prop 10.9 "combines standard ingredients". Matches hostile audit B §4 (Lemma 5.1 KNOWN; Prop 5.3/Cor 5.4 new but routine;
  Prop 5.5 partly known).
- "Sharp up to the factor √(log log λ) and the value of the constant" (§1.6) is justified for A–B_k because [NPS, Theorem 1.4]
  holds on caps centred at zeros of every radius below π (§1.2).
- No overclaim found anywhere (abstract included).

## 6. Bibliography

16 entries, all cited, no missing keys. The 12 version-1 entries are unchanged (diff). Checked online:
- DOIs (title, authors, journal, volume, issue, pages, year all match): Al 10.2140/pjm.1974.55.319 (Pacific J. Math. 55(2),
  319–328, 1974); MP 10.2140/pjm.1978.75.219 (75(1), 219–226, 1978); Pi 10.1016/0022-0396(74)90072-2 (J. Differential
  Equations 15(3), 541–550, 1974); NPS 10.1353/ajm.2005.0030 (127(4), 879–910, 2005); DF 10.1007/BF01393691 (93(1), 161–183,
  1988); Na 10.5802/aif.1256 (41(1), 259–265, 1991); BR 10.1007/BFb0103468 (LNM 791, 1980).
- arXiv: 2604.22567v2 = Muirhead, Wigman, "Sign-balance of random Laplace eigenfunctions" (2026); 2609.11444v2 = Zhehui Wang,
  "Sharp lower bounds for the volumes of nodal and positivity sets of harmonic functions" (2026); math/0402412v2 = NPS.
- [Bar] J. Barta, C. R. Acad. Sci. Paris 204 (1937), 472–473: the standard citation of Barta's inequality (no DOI).
- New DLMF locators verified against the DLMF pages: 10.2.2 (power series of J_ν), 10.6.6 ((z^{−1}d/dz)^k(z^{−ν}𝒞_ν) =
  (−1)^k z^{−ν−k}𝒞_{ν+k}, k = 1 gives the formula used), 10.21.2 (j_{ν,1} < j_{ν+1,1} < …), 10.21.3 (ν ≤ j′_{ν,1} < … < j_{ν,1}),
  §10.21(iv) (Monotonicity Properties), 10.21.40 (j_{ν,1} ~ ν + 1.8557571ν^{1/3} + …), 10.16.1 (J_{1/2}), 7.2.1, 7.2.2 (erf,
  erfc). Version-1 locators (14.x, 15.x) and all [NPS] locators are unchanged from version 1.

## 7. Author line, acknowledgment, writing rule

- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` (line 50) and `pdfauthor={Curated by Paata Ivanisvili}`, `pdfcreator={}`,
  `pdfproducer={}` (line 5). PDF metadata (both the shipped PDF and my rebuild): Author "Curated by Paata Ivanisvili", Creator
  and Producer empty.
- The required acknowledgment line is line 1136 of `main.tex`, under `\subsection*{Acknowledgments}`, and matches the text
  specified in the task byte for byte (checked by exact string comparison). A case-insensitive search for company, product and
  AI-lab names in `main.tex` (including comments and metadata), in the text extracted from the PDF, in `code/`, `STATUS.md`,
  `REVISIONS.md` and the version-1 audits finds that line as the only mention.
- This report contains no such names.

## 8. Compilation and md5

- `main.tex` copied to /tmp/a1v2_build; four pdflatex passes, all exit 0. The final passes have 0 warnings (no undefined
  references or citations, no over/underfull boxes, no rerun request); passes 1–2 show only the usual first-pass
  undefined-citation and rerun notices. 28 pages, 590405 bytes (same size as the shipped PDF).
- A plain rebuild differs from `main.pdf` only in its timestamps. Rebuilt with SOURCE_DATE_EPOCH = 1796735953
  (= 2026-12-08 13:19:13 UTC, the shipped CreationDate) and FORCE_SOURCE_DATE=1: md5 62a9038816bc6bf38d777a3aa66d0d2a, identical
  to `main.pdf` and to STATUS.md (same /ID, `cmp` reports 0 differing bytes). So `main.pdf` is exactly the output of `main.tex`.

## 9. Optional notes (non-blocking; no change to the paper is required)

- O1 (code only). `code/jump_S.py` line 114 prints the reference bound for ‖g‖₁ as `1.71*e3/A` (= 1.71e^{−3A²}/A²); the exact
  coefficient of the chain in (6.8) is 1.710066 > 1.71, so the reference value should be 1.72 as in the paper. The paper never
  quotes 1.71, and the measured ‖g‖₁ (3.573e−5 at A = 1.5) is 25 times below either value. If desired: replace `1.71*e3/A` by
  `1.72*e3/A` on that line; the only change in `jump_S_A1.5_output.txt` is "(bound 8.899e-04)" → "(bound 8.951e-04)".
- O2 (bibliography consistency). [Pi] could carry its issue number like [Al], [MP], [DF], [Na], [NPS]: in `main.tex` line 1177
  replace "J. Differential Equations \textbf{15} (1974), 541--550" by "J. Differential Equations \textbf{15} (1974), no.~3,
  541--550".

## Re-review of version 2, revision 1

Date: 2026-12-08. Revision: `main.tex` md5 ba78288bd008a1f1d3719bb80039b0c3 (1190 lines), `main.pdf` md5
8592ac02a074bf792f73fe5448fa506b (28 pp.), against the audited draft of commit d746bf2 (`main.tex` 8980155f…). Read:
`REVISIONS.md` ("Version 2, revision 1") and `STATUS.md`; not read: `AUDIT_paper_2_v2.md`. Scratch:
`code_audit1_v2/rereview_r1_check.py` and its output.

**Verdict: PASS.**

- **Scope of the changes.** `git diff d746bf2 -- paper/quasisymmetry-scale/main.tex paper/quasisymmetry-scale/code/` changes
  exactly five lines. In `main.tex` they are lines 1006 (Remark 10.10), 1133 (Appendix A(h), the paragraph after Table 2) and
  1177 (the [Pi] entry). In `code/` they are line 114 of `jump_S.py` and line 1 of `jump_S_A1.5_output.txt`. Nothing else
  changed: Table 2 and all statements, proofs, labels and constants are untouched. The extracted PDF text differs only in these
  passages and in the resulting reflow of running heads, and the numbering of every statement is identical.
- **My optional notes.** O1 is applied as worded: `1.71*e3/A` became `1.72*e3/A`, and the only output change is "(bound
  8.899e-04)" → "(bound 8.951e-04)", which equals 1.72e^{−6.75}/2.25 = 8.95072·10⁻⁴. All other output lines are identical to my
  own rerun. O2 is applied as worded ("\textbf{15} (1974), no.~3, 541--550").
- **The other auditor's fix 1 (Appendix A(h)).** Correct. The new first sentence ("negative at the tabulated values
  c ≤ j_{k,1} − 0.03 and positive at those with c ≥ j_{k,1} + 0.03") agrees with all 22 rows for k = 1, 2 of Table 2. The
  boundaries are 3.80171/3.86171 and 5.10562/5.16562, and the rows inside them (3.82 for A = 1.5; 3.82, 3.83, 5.12 and 5.16 for
  A = 2.5) carry no claim. The k = 1 sign change in (3.82, 3.83) is indeed "just below j_{1,1} ≈ 3.8317", and j_{2,1} = 5.13562
  lies in (5.12, 5.16). On the rim at c = 3.83 and n = 2000, F_{2000,1}(sin²(3.83/4000)) = 1.5742·10⁻⁴, so with |Im ζ₁| ≤ ρ = 3
  the background has |b| ≤ 9.45·10⁻⁴ < 10⁻³. The entries +0.0072 (c = 3.82, A = 1.5) and +0.0018 (c = 3.83, A = 2.5) are below
  j_{1,1} and within max|u − b| (0.1036, resp. 0.0334) of 0, so calling them unresolved is right. The paragraph remains
  evidence only and no constant changed.
- **The other auditor's fix 2 (Remark 10.10).** Correct. With K = c ∈ (j_{0,1}, j_{1,1}), V = D(0, c) ∩ ℝ (relatively closed,
  null) and M_n = ρ_n, the example satisfies every other hypothesis of Proposition 10.8. The measure of {F_n > 0} tends to 0,
  F_n → b₁ locally uniformly on B_K∖V, and b₁ = −(4/c)(J₁(|Y|)/|Y|)|Im Y| lies in C(B_K) ∩ C²(B_K∖V) (it is real analytic on
  each half-disc) with Δb₁ + b₁ = 0 on B_K∖V. Yet b₁ ≢ 0. So the hypothesis "b ∈ C²(B_K) with Δb + b = 0 on B_K" indeed cannot
  be weakened in the stated way. The new sentence is more precise than the old one, and the statement of Proposition 10.8 is
  unchanged.
- **Correction to my first-round report (§2, item 9).** Three of my checks there were wrong, all on evidence-only sentences of
  Appendix A(h) that fix 1 now corrects. First, I wrote "[3.82, 3.83] ∋ j_{1,1} = 3.8317", but j_{1,1} = 3.83171 > 3.83. Second,
  I did not notice that the positive entry +0.0018 at c = 3.83 < j_{1,1} contradicted the old "negative below the Bessel zero".
  Third, I accepted "about −0.002" for the rim background, but my estimate used the limit Λ₁(3.83) = 3.59·10⁻⁴ instead of
  F_{2000,1} = 1.57·10⁻⁴. My first-round findings on the mathematics are unaffected.
- **Compilation.** In a /tmp copy, four pdflatex passes exit 0. Passes 3 and 4 have no warnings and the log has no over- or
  underfull boxes. The result has 28 pages and 590848 bytes. With SOURCE_DATE_EPOCH = 1796738813 (the shipped CreationDate,
  2026-12-08 14:06:53 UTC) and FORCE_SOURCE_DATE=1 the rebuild is byte-identical to `main.pdf` (md5 8592ac02…).
- **md5 values in STATUS.md.** All match the files: `main.tex` ba78288b…, `main.pdf` 8592ac02…, `jump_S.py` d4c37c4b…
  (1e946ef0… before), `jump_S_A1.5_output.txt` f6428187… (15c20cae… before), and `sign_check.py` 7f683a24… and `kinked_sign.py`
  3fe02f9a… (unchanged). The md5 recorded for my first-round report (95d8071c…) is also correct.
- **Author line, metadata, acknowledgment, writing rule.** None changed. The PDF Author is "Curated by Paata Ivanisvili" and
  Creator and Producer are empty. The required acknowledgment line is still the only such mention in `main.tex`.
