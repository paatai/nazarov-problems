# Hostile audit (with literature duty) — target nodal-concentration (P040-Q1 = P067-Q15), constructor A, pass 1

Auditor: hostile auditor (with literature duty), 2026-12-06. Version audited: `constructor_A.md` (43 049 bytes, mtime 2026-12-06 18:26 UTC),
`code_A/multiplicity.py` and its four JSON outputs (18:11–18:12 UTC), `NOTE.md` (18:24 UTC). Sources re-read: NS 2009 TeX
(`data/src/P040/main.tex`, §§2, 4, 5), Sodin's lecture notes (2012/2016), Priya (arXiv:2012.10302, TeX), the openness block.
Scratch code: `/tmp/audit/` (not kept in the repository).

## 0. Verdict summary

| claim (constructor A numbering) | verdict | novelty |
|---|---|---|
| Lemma 2 (local stability, flow box) | VALID | local form of NS Claim 4.4; the ingredient itself is standard |
| Lemma 3 (θn² points meet ≤ C₇θ^{1/3}n² components) | VALID | elementary (length + Faber–Krahn) |
| Lemma 4 (bad cells of a perturbation) | VALID | as in NS §4.3 |
| Proposition 5 (exceptional set, exponent δ³/log²(e/δ)) | VALID WITH FIXES (F1, F4) | new as far as we can tell (NS have δ⁵) |
| Lemma 6 + **Theorem A** (c(ε) ≥ c₀ε⁹/log²(e/ε), uniform around the median) | **VALID WITH FIXES** (F1, F4) | **NEW AS FAR AS WE CAN TELL** |
| Lemma J (zeros on a circle) | VALID | KNOWN (Jensen's formula + two-constants theorem) |
| Lemma 7 ("local Bezout": K₀ ≤ C₁₀ + C₁₁ log(sup_{D(z,36/n)}\|u\|/s_A)) | VALID WITH FIXES (F2) | the technique (Jensen count of zeros after complexification) is classical; this statement is new as far as we can tell |
| Lemma 8 (P{s_A ≤ η} ≤ C_m η^m) | VALID | standard technique (Gaussian density + positive definiteness of J₀) |
| Lemmas 9, 10 (Lévy for small-annulus cells; concentration for large-amplitude cells) | VALID | — |
| Proposition 11 (multiplicity lemma) | VALID | NEW AS FAR AS WE CAN TELL |
| **Theorem C** (c(ε) = c_γ ε^{3+γ} for every γ > 0) | **VALID WITH FIXES** (F1, F2, F4, F5) | **NEW AS FAR AS WE CAN TELL** |
| **Corollary 13** (Var N(f_n) ≤ C_γ n^{10/3+γ}) | **VALID WITH FIXES** (F3) | **NEW AS FAR AS WE CAN TELL** (improves the project's n^{7/2}) |
| §8 (power 3 is the limit of the one-sided route) | heuristic, not a claim; consistent with NOTE §5 | — |
| §9 numerics | REPRODUCED (and extended, §4 below) | evidence only |

**No fatal error found.** All fixes are minor and fully specified in §5. The proofs are complete at the level of detail needed to
check every inequality, and I re-derived each one (§2). Per `ROLES.md`, the claims stay "audit pending" until an independent blind
reconstruction also rates them VALID. This audit is one of the two required checks.

## 1. Architecture (what the proof actually does)
The NS architecture is kept intact. (a) One-sided stability: for f ∉ E and every g ∈ H_n with ‖g‖ ≤ ρ, N(f+g) ≥ N(f) − εn².
(b) Lévy's concentration of Gaussian measure, applied to **sets**: (F₊∖E)_{+ρ/2} ⊂ {N > a_n n²} and (F₋)_{+ρ/2} ⊂ {N < a_n n²} ∪ E.
Hence P{|N/n² − a_n| > ε} ≤ 4e^{−c_Lρ²n/4} + 4P(E).
**N is never treated as a Lipschitz function.** The Lipschitz form of Gaussian concentration (Tsirelson–Ibragimov–Sudakov) is applied
only to the auxiliary local-amplitude functionals Ψ(u) = ‖(H^{(r)}_u − K/2)₊‖_{L²(σ)}, which are 1- (resp. r/2-) Lipschitz on (H_n, L²).
The three improvements over NS are genuine and independent. (i) Stability is local, on the 1/n-neighbourhood of each component
(no disks of radius R/n, no discarding of large components, no condition α/β < R). (ii) The Hessian bound on most near-critical cells
is K ≍ √log(1/δ), from Lipschitz concentration, instead of NS's δ^{−1/2} from deterministic L² counting. (iii) The multiplicity loss
is removed by a Jensen-type zero count plus a small-ball event that is robust under perturbation and is therefore fed to Lévy.

## 2. Line-by-line re-derivation

### 2.1 Cited tools (exact statements checked)
- (MV) = NS Claim 2.2, with σ(S²) = 1: |u| ≤ C₀H_u, |∇u| ≤ C₀nH_u, |∇∇u| ≤ C₀n²H_u, where H_u(x)² = n²∫_{D(x,1/n)}u² dσ. Consistent
  normalisation: E f(x)² = 1 and E H_f(x)² = n² sin²(1/(2n)) ≈ 1/4.
- (2.1) σ(D(x,r)) = sin²(r/2) ∈ [(r/π)², r²/4] (Jordan's inequality). Net multiplicities: #{i : d(x,z_i) < r/n} ≤ (π(r+½))², giving
  M₀ = 61 (r = 2), M₁ = 890 (r = 9), M₄ = 199 (r = 4), 22 (r = 1); #I ≤ 4π²n². All checked.
- (A1)–(A4), (2.3): checked. In particular ‖H^{(2)}_u‖² = n² sin²(1/n)‖u‖² ≤ ‖u‖², and ‖H^{(R)}_u‖ ≤ (R/2)‖u‖.
- (Ind): E|∇f|² = n(n+1) (from Δ∑Y_k² = 0), so |∇f(x)|² ~ Exp(mean n(n+1)) and P(|∇f| ≤ Bn) = 1 − e^{−B²n/(n+1)} ≤ B². Checked.
- (GC): for X ~ N(0, s²I) and L-Lipschitz Φ, P{Φ ≥ EΦ + t} ≤ exp(−t²/(2s²L²)). Here s² = 1/(2n+1), and ξ ↦ f is an isometry. Correct.
- **"Lévy" = NS Claim 2.9 (Sudakov–Tsirelson/Borell isoperimetry), not Lévy's maximal inequality.** No symmetric independent
  increments are involved anywhere. The only hypotheses are: F Borel and P(F_{+ρ}) < 3/4. Derivation: let A be the complement of
  F_{+ρ}, so γ(A) > 1/4 and F is disjoint from the open ρ-neighbourhood of A. Then P(F) ≤ 1 − Φ(ρ√(2n+1) − 0.675) ≤ 2e^{−c_Lρ²n},
  with c_L absolute. All sets to which it is applied are Borel; see F4.

### 2.2 Lemma 2 (local stability) — VALID
What is perturbed: f ∈ H_n (random, non-exceptional) by an arbitrary deterministic g ∈ H_n. Only sup|g| on W_Γ enters; no C¹ bound on g
is needed. Hypotheses: on W_Γ = {d(·,Γ) < μ/ν}, every point has |F| > μ or |∇F| > ν, and sup_{W_Γ}|G| < μ.
Checked steps.
1. On V = W_Γ ∩ {|F| < μ} the field X = ∇F/|∇F|² is smooth, |X| < 1/ν and XF = 1. Flow lines from p ∈ Γ satisfy F(φ_p(s)) = s and
   have length < |s|/ν. If s₊ < μ, the limit point q exists (finite length, compact S²), satisfies |F(q)| = s₊ < μ and
   d(q,Γ) ≤ s₊/ν < μ/ν, so q ∈ V and the flow extends. Contradiction, so s₊ = μ, and likewise s₋ = −μ.
2. Ψ: Γ × (−μ,μ) → V is injective (apply F, then uniqueness of integral curves) and is a local diffeomorphism (∂_sΨ = X is
   transversal to the level curve). Hence A_Γ is open, connected, and A_Γ ∩ Z(F) = Γ.
3. A_Γ is relatively closed in {|F| < μ} (compactness of Γ, continuity of Ψ). So it is a connected component of {|F| < μ}, and the A_Γ
   are pairwise disjoint.
4. s ↦ s + G(Ψ(p,s)) changes sign on (−μ,−μ′) versus (μ′,μ), so a zero component of F+G meets A_Γ. Any such component C satisfies
   C ∩ A_Γ = C ∩ K_Γ (K_Γ compact), which is clopen in C, so C ⊂ A_Γ.

Destroyed versus created: Γ can be neither destroyed nor merged. Components created by g are irrelevant to the one-sided inequality.
The reverse inequality comes from applying the lemma at the perturbed point, which must itself be non-exceptional; this is the
F₋ branch, and it is handled correctly.
Failure modes tried and excluded: flow leaving W_Γ before reaching ±μ; A_Γ not closed (merging with another zero component);
large or non-simply-connected W_Γ. The argument is purely along flow lines and needs no topology of W_Γ.

### 2.3 Lemma 3 (counting) — VALID
- (i) Injectivity of Γ ↦ Ω(Γ) (inner nodal domain) is correct. The Schoenflies step is fine.
- (ii) A closed curve has length ≥ 2·diam.
- (iii) Each z contributes ≤ (L+2)²/(4c_FK) components.
- (iv) With L = (n²/m)^{1/3} and (L+2)² ≤ 9L²: mL² = n²/L = m^{1/3}n^{4/3}. For n ≥ 3, (L+2)/n ≤ π/2; for n ≤ 2, Courant's bound applies.

The constant C₇ = max(9, c_FK^{−1}, 9/(4c_FK) + C₁/2) is correct.

### 2.4 Lemma 4 — VALID
y ∈ D̄(z_i,1/n) ⇒ |g(y)| ≤ C₀H_g(y) ≤ C₀H^{(2)}_g(z_i), then sum using (2.3).

### 2.5 Proposition 5 (exceptional set) — VALID WITH FIXES (F1, F4)
All constants were re-derived.
- **Step 1.** Ψ is 1-Lipschitz (via |a₊ − b₊| ≤ |a − b|, (A2), (A3)). On E_A, Ψ ≥ √δ′K₂/(2π) (disjoint disks D(y_j,1/n),
  σ ≥ 1/(π²n²)). H = ‖Tζ‖ with ‖T‖_op ≤ ‖T‖_HS = (n²σ(D(x₀,2/n)))^{1/2} ≤ 1, so P(H ≥ 1+t) ≤ e^{−t²/2}. Next,
  E(H−s)₊² ≤ 2e^{−(s−1)²/2} for s ≥ 1, and (K₂/2 − 1)²/4 ≥ ¼ + log(e/δ′), so EΨ ≤ √2·e^{−5/4}δ′ ≤ 0.41δ′ ≤ √δ′K₂/(4π).
  Hence P(E_A) ≤ e^{−(2n+1)δ′K₂²/(32π²)} ≤ e^{−c₂δn/(4π²)}. Correct; in fact this is e^{−cδ log(1/δ) n}, far smaller than needed.
- **Step 2.** The greedy 9/n-separation loses a factor ≤ M₁, so m ≥ c₂δn² points pairwise ≥ 7/n apart. The maximisers for J₁ are
  pairwise ≥ 5/n apart, so u ∉ E_A gives |J₁| < δ′n². Off J₁, |∇∇u| ≤ C₀K₂n² = Kn² on D̄(x_j,1/n). Correct.
- **Step 3.** By (A4), |J₂| ≤ n²τ²/η₀² = c₂δn²/4. Off J₂, |h| < η and |∇h| < ηn on D̄(x_j,1/n). Correct.
- **Step 4.** The Taylor expansion along the geodesic stays in D̄(x_j,1/n), giving
  |u(y)| ≤ α + αγ + Kγ²/2 and |∇u(y)| ≤ (α + Kγ)n. The measure of the set is ≥ c₃δγ². Correct.
- **Step 5.** 2η ≤ λ (since x/(3K) ≤ x ≤ √x for x = c₃δ/(18K) ≤ 1), so B ≤ 2λ. Also
  A ≤ 3η + λ²/(2K) = c₃δ/(36K²) + c₃δ/(36K²) = c₃δ/(18K²), hence AB² ≤ (2/9)c₃δγ² and P(U) ≤ 2/9 < 3/4.
  Exponent: τ² = c₃²c₂δ³/(216²C₀²K⁴) ≍ δ³/log²(e/δ). Correct.
- The only gap: F = E_nd ∖ E_A is not closed (E_A is closed), so "F_{+τ} ⊂ U" needs, for each v with dist(v,F) ≤ τ, some u ∈ F with
  ‖v − u‖ ≤ τ, and that distance need not be attained. **F1** fixes this; it changes constants only.

### 2.6 Lemma 6 and Theorem A — VALID WITH FIXES (F1, F4)
- B = B_f ∪ B_g has |B| < δn² + θn²/2 = θn².
- Every x ∈ W_Γ lies in some D_i with d(z_i,Γ) < 2/n, so i ∉ B. Hence x is not α-critical and |g(x)| ≤ max_{D_i}|g| < α. A finite
  cover gives sup_{W_Γ}|g| < α.
- Lemma 2 applies with μ = α, ν = αn (so μ/ν = 1/n). Lemma 3 bounds the remaining components by C₇θ^{1/3}n² = εn².
- The Lévy step (ρ/2 neighbourhoods, both branches, the case P(E) ≥ 1/4) is correct.

Bookkeeping (verified):

| quantity | value |
|---|---|
| θ | (ε/C₇)³ |
| δ | θ/2 |
| α | α_*(δ) ≍ δ/log(e/δ) |
| ρ² | α²θ/(2M₀C₀²) ≍ ε⁹/log² |
| τ² | ≍ δ³/log² ≍ ε⁹/log² |
| result | c(ε) ≍ ε⁹/log²(e/ε) |

The prefactor is absolute (C_* = 16) and the bound holds for all n ≥ 1 around the median.
NS's 15 decomposes exactly as the constructor says: δ ≃ ε³ from multiplicity, α ≪ δ² ≃ ε⁶ from the δ^{−1/2} Hessian loss, and
ρ² ≃ ε³α² (NS TeX lines 750–790).

### 2.7 Lemma J — VALID (standard)
- D(w_j,R) ⊂ 𝒜, since 2 − e^{−2s} < e^{2s}.
- Jensen on D(w*,3R/4) with radius ratio 2 gives ≤ log(M/μ_j)/log 2 zeros in D(w*,3R/8) ⊃ D(w_j,R/8).
- The two-constants theorem gives log(M/μ_j) ≤ ω₀^{−1}log(M/m), with ω₀ > 0 by rotation invariance and compactness.
  This also shows G(w*) ≠ 0, as Jensen requires.
- The covering by k = ⌈16π/R⌉ + 1 disks is correct; R = 1 − e^{−0.02} ≈ 0.0198 gives k = 2540.

So C_J = k/(ω₀ log 2) ≥ 3664 is absolute but not explicit (ω₀ is not computed). It is sharp in form: G = w^k − 1 has k zeros on the
circle and log(M/m) ≈ 2sk, so C_J ≥ 1/(2s) = 50 is necessary.

### 2.8 Lemma 7 ("local Bezout") — VALID WITH FIXES (F2)
Despite the name, no Bezout theorem is used. The bound counts zeros on ∂D(z,r) of the trigonometric polynomial
φ ↦ u(γ(φ)) of degree ≤ n, continued to the strip |Im φ| < 0.02, where it is a Laurent polynomial on 𝒜.
- (i) At most (9/4)/c_FK components lie inside D(z,r).
- (ii) Every other component meeting D(z,2/n) ⊂ D(z,r) meets ∂D(z,r).
- (iii) Constants checked: |y| = sin r·|sinh φ₂| ≤ 3·sinh(0.02)/n = 0.0600/n < 0.061/n, and |x − γ(φ₁)| ≤ 0.0006/n. Evans
  §2.2 Thm 7 in R³ gives C_k = (2⁴·3·k)^k/α(3), i.e. |∂_e^kP| ≤ (48k/ρ)^k sup_{B(x,ρ)}|P|. With k^k/k! ≤ e^k and ρ = 16/n,
  48e·0.061/16 = 0.497 < ½, so |P(x+iy)| ≤ 2 sup_{B(x,16/n)}|P|. Next, t ≤ 1 + 17/n gives t^n ≤ e^{17}.
- Resulting constants: C₁₀ = (9/4)c_FK^{−1} + C_J(17 + log 2) and C₁₁ = C_J. They are absolute.

The step "d(ω,γ(φ₁)) ≤ 33/n" is asserted without proof but is true with room to spare; see F2.
Remark checked: deterministically K₀ ≍ n is possible (perturbed sectoral harmonic near a pole). There the ratio
sup_{D(z,36/n)}|u|/s_A ≈ (36/3)^n, so log-ratio ≍ n, which is consistent with the lemma.

### 2.9 Lemma 8 (small ball) — VALID
- Mehler–Heine gives n·d(x_j,x_k) → |x̃_j − x̃_k| and Σ_n → Σ_∞ = (J₀(|x̃_j − x̃_k|)).
- Strict positive definiteness: the quadratic form equals (2π)^{−1}∫|F(ψ)|²dψ. The analytic continuation ψ = ψ₀ + it, t → ∞, with
  distinct projections ⟨x̃_j,(sin ψ₀, −cos ψ₀)⟩ kills the leading coefficient; induction finishes.
- The density bound gives P ≤ (2η)^m(2π)^{−m/2}d_m^{−1/2}. Uniformity in z holds by rotation invariance.
- Numerical check of the constant: det Σ_∞ and C_m = 2^m(2π)^{−m/2}(det Σ_∞/2)^{−1/2}, computed in 60-digit arithmetic:

| m | 3 | 6 | 8 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| det Σ_∞ | 0.530 | 0.0266 | 2.3e−3 | 2.8e−6 | 1.7e−11 | 3.5e−30 | 1.4e−61 |
| C_m | 0.99 | 2.24 | 4.83 | 88 | 2.3e4 | 2.0e13 | 4.1e28 |

C_m is finite for every m, as the lemma needs. It explodes super-exponentially once m exceeds about 10 (log C_m ≈ 4.5, 10, 31, 66 at
m = 10, 12, 16, 20; asymptotically like exp(c·m² log m)), because the Fourier–Bessel eigenvalues J_k(5/2)² of the kernel restricted
to the circle decay like (1.25^k/k!)². Consequently c_γ → 0 extremely fast as γ → 0, and n_m is not effective; see F5.

### 2.10 Lemmas 9 and 10 — VALID
- Lemma 9: (2η)^m = θ′/(16π²C_m), so P(U) ≤ 4π²C_m(2η)^m/(θ′/2) = ½. The perturbation count uses D(y,1/n) ⊂ D(z_i,4/n) for
  y ∈ D̄(z_i,3/n), with M₄ = 199, so τ² = θ′η²/(2M₄C₀²) leaves ≥ θ′n²/2 cells with s_A(u+h) < 2η. E_small is closed, so the
  distance is attained.
- Lemma 10: 2Ψ/R is 1-Lipschitz. Multiplicity 22 gives Ψ ≥ K√θ′/(10π). Since (K−R)²/(4R²) = log(45/θ′), we get
  EΨ ≤ (R/√2)θ′/45 ≤ K√θ′/(20π). Hence P ≤ exp(−(2n+1)θ′K²/(200π²R²)) ≤ e^{−θ′n/(100π²)}. Correct.

### 2.11 Proposition 11 (multiplicity lemma) — VALID
- |Bad| < 2θ³n².
- For i ∈ S∖Bad: s_A > η > 0 and sup_{D(z_i,36/n)}|u| < C₀K₃(θ³), so Lemma 7 gives K₀ ≤ k₀ ≤ C″_m log(e/θ), using
  log(1/η) = (3/m)log(1/θ) + O_m(1) and K₃(θ³) ≤ C√log(e/θ).
- Bad cells: Lemma 3 gives C₇(2θ³n²)^{1/3}n^{4/3} = 2^{1/3}C₇θn². Choosing the cube θ³ to match Lemma 3's exponent 1/3 is the key
  point, and it is right.
- The bound is deterministic and uniform over all S with |S| ≤ θn²; the quantifiers are correct.
- Probability: Lemma 9 has τ² ≍_m θ^{3+6/m}; Lemma 10 has θ³.

### 2.12 Theorem C — VALID WITH FIXES (F1, F2, F4, F5)
- θ = ε/(A log(e/ε)) with log(e/θ) ≤ (2 + log A)log(e/ε), so C^{ML}_m θ log(e/θ) ≤ ε for A = A(m) large.
- Stability: the same argument as Lemma 6, with Prop. 11 (S = B, |B| < θn²) replacing Lemma 3.
- Exponents:

| quantity | order |
|---|---|
| ρ² | ≍ θ³/log²(e/θ) ≍ ε³/log⁵(e/ε) |
| τ² from Prop. 5 | ≍ δ³/log²(e/δ) ≍ ε³/log⁵ |
| multiplicity event | θ^{3+6/m} ≥ A^{−5}ε^{3+6/m}/log⁵ for m ≥ 3 |
| result | c(ε) ≍ ε^{3+6/m}/log⁵(e/ε) ≥ c_γε^{3+γ} for m > 6/γ |

- Small n (n < max(n₀,n_m)) is absorbed by C′_m = e^{c_m max(n₀,n_m)}.
- The prefactor around the median is uniform in ε (it depends on m only). This uniformity matters for Corollary 13.

### 2.13 From the median a_n to the mean a — correct
NS §5 (TeX lines 795–801) uses concentration only to identify lim a_n with lim E N/n². The Cauchy property of the means is proved
independently of §4's parameters. With Theorem A or C, |E N/n² − a_n| ≤ ε + c_FK^{−1}C′e^{−c(ε)n} → 0. So |a_n − a| ≤ ε/2 for
n ≥ n₀(ε), and P{|N/n² − a| > ε} ≤ P{|N/n² − a_n| > ε/2}. Halving ε changes only constants; C(ε) absorbs n < n₀(ε).

### 2.14 Corollary 13 (variance) — VALID WITH FIXES (F3)
- Var N ≤ E(N − a_n n²)² = n⁴∫₀^{1/c_FK} 2ε P{|N/n² − a_n| > ε} dε ≤ n⁴ε₀² + C′n⁴e^{−cε₀^p n}/c_FK².
- With ε₀ = (5 log n/(cn))^{1/p}: Var N ≲ n^{4−2/p}(log n)^{2/p}.
- For p = 3 + γ: 4 − 2/p = 10/3 + 2γ/(3(3+γ)) ≤ 10/3 + 2γ/9. So Var N ≤ C_γ n^{10/3+γ} follows (p = 3 + γ/2 as written; any p ∈ (3, 3+3γ) also works, since then
  4 − 2/p < 10/3 + γ strictly and the logarithm is absorbed).
- This needs exactly what Theorem C provides: concentration around the median with a prefactor independent of ε. A version around a
  with an arbitrary C(ε) would not suffice.
- 10/3 < 7/2, so this improves `paper/nodal-variance/` (n^{7/2}, proved by a different, interpolation-based method; no conflict).
  Theorem A alone gives n^{4−2/9}(log n)^{2/3}, which does not improve n^{7/2}. The remark "beats 7/2 only if p < 4" is right.

## 3. Attempts to break (summary of what was tried)
- **Adversarial perturbations.** g only needs sup|g| < α off B_g. Concentrating ‖g‖² on few cells is exactly what Lemma 4 counts
  (|B_g| ≤ M₀C₀²n²‖g‖²/α²). The NOTE §5 example (‖g‖² ≍ ε³ destroying ≍ εn² components) is consistent with ρ² ≍ ε³, not a
  counterexample.
- **Hidden quantifiers.** ρ, E and the net are independent of f. Prop. 11 is uniform over S. The constants in Lemma 7 do not depend
  on u. n₀ and n_m depend on nothing but m.
- **Wrong constants.** Every explicit constant was recomputed (§2). Only harmless slack was found (e.g. 0.0600 < 0.061, and
  2√22 < 10).
- **Consistency with known bounds.** ε^{3+γ} lies below the heuristic upper limit c(ε) ≲ √ε (zonal cap, NOTE §5). Var ≤ n^{10/3+γ}
  is compatible with Var ≥ n^σ (NS 2020) and with the Monte Carlo order n². Priya's sharpness (Theorem 1.8) concerns only the
  κ-lower tail at fixed κ. No contradiction.
- **Measurability.** N is Borel, being locally constant on the open full-measure set H_n ∖ E_sing (E_sing is closed). E_nd, E_A,
  E_small, E_big are closed (compactness), and F₊∖E, F₋, E_nd∖E_A are Borel.

## 4. Numerics (evidence only; not used in any proof)
1. **Reproduction of §9.** I copied `multiplicity.py` to /tmp and ran n = 40, 4 samples, seed 11. Results: N/n² ∈ [0.056, 0.068],
   tree defect 0, max K₀ = 3, greedy T(10⁻²)/n² = 0.0263 versus top-k 0.0300. This matches the table.
2. **Independent test of the Lemma 7/8 mechanism** (`/tmp/audit/test_lemma7.py`). Same grid and component labels; Fibonacci net of
   ⌊4πn²⌉ points. Computed K₀(z), s_A(z) = max |f| on the grid annulus 2/n ≤ d ≤ 3/n, and S₃₆(z) = max |f| over grid local maxima in
   D(z,36/n). Sizes: n = 40 with 4 samples (80 424 disks), n = 80 with 4 samples (321 700 disks).

   | n | P(K₀=2) | P(K₀=3) | max K₀ | log(S₃₆/s_A) when K₀=3 (min/median/max) | P(s_A≤0.6) | P(s_A≤0.5) | P(s_A≤0.4) | min s_A |
   |---|---|---|---|---|---|---|---|---|
   | 40 | 0.229 | 0.0035 | 3 | 0.32 / 0.88 / 2.00 | 1.5e−3 | 5.2e−4 | 6.2e−5 | 0.363 |
   | 80 | 0.230 | 0.0038 | 3 | 0.04 / 0.85 / 1.93 | 2.3e−4 | 2.8e−5 | 6.2e−6 | 0.380 |

   The log-ratio stays in [0, 2.2] everywhere, so the "Bad" set of Prop. 11 is empty in practice and k₀ is reached only through the
   additive constant. The small-ball tail of s_A decays much faster than any fixed power η^m, as Lemma 8 predicts. No disk met ≥ 4
   components; with the constructor's 1.6·10⁶ disks, about 2·10⁶ disks have now been examined.
3. **Lemma 8 constants:** see the table in §2.9.

## 5. Required fixes (all minor, fully specified)
- **F1 (Prop. 5, Step 5: Lévy radius).** F = E_nd∖E_A is not closed, so a nearest point at distance ≤ τ may not exist.
  Fix: set τ := η₀√(c₂δ)/4 and apply Claim 2.9 with radius τ. Every v ∈ F_{+τ} has some u ∈ F with ‖v−u‖ ≤ 2τ, and Step 3
  gives |J₂| ≤ n²(2τ)²/η₀² = c₂δn²/4 as before. Alternatively, use the open-neighbourhood form of the isoperimetric lemma, as in
  Sodin's notes. Exponents unchanged (τ² changes by a factor 4).
- **F2 (Lemma 7, geometry).** Add the line: for p ∈ B(x,16/n), |p − γ(φ₁)| ≤ 16.001/n, so the angle between p and the unit vector
  γ(φ₁) is ≤ arcsin(16.001/(n − 17)) ≤ 17/n for n ≥ n₀. Hence d(p/|p|, z) ≤ 20/n ≤ 36/n.
- **F3 (Cor. 13).** Theorem C is stated for ε ∈ (0,1), while the integral runs to 1/c_FK (possibly > 1). For ε ≥ 1 use
  P{|X| > ε} ≤ P{|X| > ½} ≤ C′e^{−c2^{−p}n}. This adds O(n⁴e^{−cn}) to the variance.
- **F4 (measurability).** State once that N, E_nd, E_A, E_small, E_big, E_sing are Borel (as in §3), so Claim 2.9 applies.
- **F5 (wording, Theorem C and NOTE C6).** "c(ε) = c_γε^{3+γ} for every γ > 0" is correct as stated. It must not be paraphrased as
  "ε^{3+o(1)}", because c_γ and n_m are non-effective and c_γ decays super-exponentially in 1/γ (§2.9). Remark (1) of the
  constructor already says this. Keep the [heuristic] tag on §8.

## 6. Literature (novelty check)
Searches (2026-12-06):
- NS 2009 (TeX) and ICM 2010: ε^{15}.
- Sodin's lecture notes (St. Petersburg 2012, publ. 2016), full text: the same disk-based proof with α = β and no power stated.
- Sodin's slides (Ascona 2010; Les Diablerets 2020): "c(ε) ≳ ε^{15}" and "Var ≲ n^{4−2/15}".
- NS 2016 (arXiv:1507.02017): no rate for other ensembles.
- Rozenshein, IMRN 2017 (arithmetic waves): ε^{15}, as quoted by Priya.
- Priya, Ann. IHP Probab. Stat. 2026 (arXiv:2012.10302, TeX grep): ε^{15.625} locally and ε^{16} for growing balls and the global
  union bound.
- Rivera–Vanneuville, "Quasi-independence for nodal lines" (arXiv:1711.05009): lower concentration only for planar fields with
  positive, fast-decaying correlations. Does not apply.
- Beliaev–McAuley–Muirhead (PTRF 2020; Ann. IHP 2025): variance and density results; they quote Priya's R^{4−1/8}. No concentration
  rate.
- McAuley, arXiv:2601.04002: no better ε-dependence.
- Gass (Bernoulli 2023 and others): no component-count concentration.
- OpenAlex: all 38 works citing NS 2009 (W2082444183, 205 citations) published since 2024-01-01; titles scanned, none relevant.
- arXiv API: `all:"nodal domains" AND all:concentration`, `all:"nodal components" AND all:concentration`,
  `abs:"Nazarov-Sodin" AND abs:concentration`, `all:nodal AND all:"Gaussian isoperimetry"`,
  `all:"number of nodal" AND all:"spherical harmonics"`, `all:"nodal domains" AND all:"large deviations"`. Nothing beyond the above.
- Web searches (5 queries, listed in this session) found nothing new.

**Verdict:** Theorem A (power 9 + o(1)), Theorem C (power 3 + γ), Proposition 11 and Corollary 13 (n^{10/3+γ}) are **NEW AS FAR AS
WE CAN TELL**. The ingredients are individually standard: NS Claim 4.4 localized, Lipschitz Gaussian concentration, Jensen zero
counting after complexification, Gaussian small-ball estimates. The value is in their combination and the bookkeeping. An expert
might regard Theorem A as a routine re-optimization of NS. Theorem C needs the genuinely additional multiplicity mechanism
(Lemma 7 + Lemma 8 + Lévy).

## 7. Residual risks and notes for the blind reconstructor
- Black-box inputs: (MV) constant C₀ (NS Claim 2.2), length bound C₁, Faber–Krahn c_FK, Mehler–Heine, harmonic-measure positivity in
  Lemma J. All are standard; constants are absolute but some are non-explicit (C_J, n₀, n_m, C_m). So c_γ, C′_γ in Theorem C are
  non-effective, while Theorem A's constants are effective modulo C₀, C₁, c_FK.
- Points to re-derive independently:
  1. Step 2 of Lemma 2 (A_Γ is a full component of {|F| < μ}).
  2. The constants in Prop. 5, Step 5.
  3. The exponent match θ³ ↔ Lemma 3 in Prop. 11.
  4. That the Lévy step for E_small uses only sup|h| on D̄(z_i,3/n).
- One-sided route: power 3 is plausibly optimal for this architecture (§8, heuristic). Nothing here bears on the true order of c(ε).
