# Paper 94, version 2 — Paper Audit 2 (independent, adversarial)

Paper: `paper/projection-body-fixed-points/` (N108, fixed points of the projection body operator Π in ℝ³), version 2.

## Header

| item | value |
|---|---|
| `main.tex` md5 | `aec7a7849665ad031c7edced2b862d2d`, equal to the md5 given in the assignment (**match**); commit `f932f7f7`; 1108 lines |
| working-tree `main.pdf` md5 | `271f9130d81bdc95104e984ca43233fc`, equal to the md5 given in the assignment (**match**, re-checked at the end of the audit); 28 pages; not overwritten, not deleted |
| date | 2026-12-10 |
| auditor | Paper Auditor 2 (version 2) |
| scratch folder | `paper/projection-body-fixed-points/code_audit2_v2/` (my own scripts and outputs); reruns of the paper's `code/` from copies in `/tmp/a2v2/` |
| version control | no writes of any kind (no commits, no pushes); `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` not edited (`code/` checked unchanged at the end) |
| other report | `AUDIT_paper_1_v2.md` and `code_audit1_v2/` **not read** |

**Read.**
- `main.tex` (v2) in full, line by line.
- `STATUS.md`, version 2 section, and the v1 record below it.
- Version 1 `main.tex` (commit `f9b78dd2`, md5 `5551037452e18bcca0cd0db5039bd6e1`, 632 lines), with a full diff against v2.
- `AUDIT_paper_1.md` and `AUDIT_paper_2.md` (the version-1 audits), to check that their fixes survive.
- The record: `targets/projection-body-fixed-points/AUDIT.md`, especially "Coordinator's verdict, second pass".
  - Its md5 at `f932f7f7` is `9c4b1ed5f7b4d8471f09339d60bbdb9a`, as recorded in STATUS.
  - The current file (md5 `e8f2bfcb…`) differs only by 10 appended lines, the "Third pass (constructor C) — UNAUDITED" note, added after the paper. The paper correctly contains nothing from that pass.
- The hostile audit (`audit_hostile_B.md`) and the blind reconstruction (`blind_reconstruction_B.md`), where the paper relies on them.
- All scripts and stored outputs in `code/`.
- The cited literature listed in §4 below (primary sources where accessible).

## Verdict

**PASS WITH FIXES.**

No mathematical error changes a theorem. I checked every result added in version 2 line by line, and each holds as stated. That includes the five items marked ‡ (written for this paper and checked by neither pass), which I verified independently (§1.4).

There are 11 required fixes, all local:
- **Abstract and introduction overstatements (F1–F3).** The abstract states the numerical sign-changing solutions as a theorem, and two statements drop the hypothesis ψ ∈ L^p, p > 2 (or continuity and positivity).
- **Radii factor (F4).** "Principal radii πU, πW" should be 2πU, 2πW.
- **Attribution (F5).** In ℝ³ the trace identity is Blaschke's, as Goodey and Weil themselves say.
- **Remark 6.5(c) (F6).** The last step tacitly uses Petty's inequality. A preprint-free argument gives the same conclusion.
- **Missing symmetry hypothesis (F7)** in the polynomial restatement after Theorem 6.17.
- **Jacobian at the ball (F8).** The eigenvalues carry a sign: (−1)^k(1−2P_{2k}(0)), not 1−2P_{2k}(0). The quoted condition number depends on N.
- **Wrong value for S₄ (F9, ‡ item).** ψ(0) is 28.58014789312917. The quoted 28.5801478930871 is a double-precision value that is wrong from the 12th significant digit, although it is "stable to 13 digits".
- **"Essential" (F10).** Positivity is not shown to be essential for Theorem F(b),(c).
- **Reproducibility statement (F11).** "Differences of at most 10⁻¹³" in §9 is inaccurate.

The build is clean, the author line, the PDF Author field and the acknowledgment are exactly as required, and there are no other company, AI-product or tool names, no e-mail addresses and no affiliations.

## 1. Mathematics

I read all 1108 lines and diffed against version 1.
- **Version-1 fixes.** All fixes required by the two version-1 audits survive in version 2. Of their 16 New texts, 11 occur verbatim. The other 5 were reworded or superseded without losing their content:
  - Theorem A, now stronger;
  - line 140, still labelled numerical;
  - line 102 on Ortega-Moreno–Schuster;
  - the first sentence of §9;
  - audit 1's F4, replaced by audit 2's F7.
- **Version-1 material.** I re-read it; it is unchanged except where version 2 adds statements. The new material is checked below.

### 1.1 New material in Section 4

- **Lemma 4.6** (`lem:projection`, Π(K₁+C′)|n^⊥ = ΠK₁|n^⊥ + 4h_{K₁}(n)R_nC′). Correct: adding a segment of length 2h_{C′}(e) in direction e to K₁|x^⊥ adds 2h_{C′}(e) times the width 2h_{K₁}(n).
- **Lemma 4.7 (face lemma, ‡, line 465).** Correct. Expanding ν∧ν bilinearly:
  - (s₀δ_{±n})∧(s₀δ_{±n}) = 0.
  - The n–ν₁ and ν₁–ν₁ terms are atoms at the pole ±p₁ of ℓ₁ ∋ n. This uses Lemma 2.6(b) (π_n maps ℓ₁∖{±n} to ±p₁) and Lemma 2.6(a); also p₁ ∈ G because p₁ ⊥ n.
  - ρ = 2(s₀δ_{±n})∧ν₂ is carried by G, has no atoms and generates 2·2s₀R_n(Z(ν₂)|n^⊥) (Lemma 2.6(b)).
  - ν₁∧ν₂ and ν₂∧ν₂ give G no mass. Φ(v,w) ∈ G iff n ∈ span(v,w), so by Fubini this reduces to ν₂ charging no great circle through n, and ν₁ having no atoms, since a circle through n and v ∉ ℓ₁ meets ℓ₁ only at ±n.
- **Proof of Theorem B, Case B (‡, line 496).** Correct.
  - The atom of ν at ±n has mass |C| + 4ah_C(e) = |C+I|.
  - ν₁ = 2(aδ_{±w})∧μ lives on w^⊥ ∋ n, and C″ = 4aR_w(Z|w^⊥).
  - The face lemma with ℓ₁ = w^⊥ gives L₂|n^⊥ = σR_nC, using R_n⁻¹C = R_nC for symmetric C.
  - Comparing the non-atomic parts and the atoms of planar zonoids in n^⊥ gives ΠZ|n^⊥ = (σ−t)R_nC, hence σ > t, and h_{C″}(e) = ta.
  - Then |L|n^⊥| = σ²|C| + 4taσh_C(e) and c·h_K(n) = σt(|C| + 4ah_C(e)). So σ(σ−t)|C| = 0, a contradiction.
- **Theorem 4.10 and Corollary 4.11.** Correct.
  - Step 1: a rich circle of ν through n is either w^⊥ for an atom w ∈ ℓ, so w = ±z by (i), or the circle through n and the pole of a rich circle m ≠ ℓ. The latter is the polar circle of ℓ∩m = ±z by (ii). So U_n(ν) ⊆ z^⊥.
  - Steps 2–4 repeat Case B with the extra atom ±z. The final identity σ(σ−t)|C| + 4σ(a − tm_*)h_C(e) = 0 is right, and γ^na ≠ 0 because μ_d∧μ_d charges no great circle.
- **Proposition 4.13 (‡, line 573: β > 0).** Correct.
  - By Lemma 4.2(1), the generating measure of ΠK₁ has an atom at n₀ of mass ≥ |C_{L₀}|.
  - n₀ and n_m are both ⊥ q, so the projection of n₀ to n_m^⊥ lies in n_m^⊥ ∩ q^⊥ = ℝRq. It is nonzero because n₀ ≠ ±n_m.
  - Hence the generating measure of ΠK₁|n_m^⊥ has an atom at ±Rq.
- Lemma M, i.e. type (𝒫_n), is stated as open (§8, lines 1004–1008), with only necessary conditions proved. This matches the record.

### 1.2 Section 6 (zonoids of revolution) and §6.9

- **Proposition 6.1, Lemma 6.2.** Correct.
  - D²H(x) = 2|x|⁻¹∫_{x^⊥} g v⊗v dλ, by moving the boundary of the hemisphere.
  - ∇²h + hI = 2M_g, and the trace gives (Δ+2)h = 2𝓕g. Lemma 6.2 holds for signed continuous g, as stated, which Corollary 6.13 uses.
- **Corollary 6.3** (determinant form f = det A, A = π⁻¹M_f). Correct; the converse needs h_K ∈ C², as stated.
- **Theorem 6.4 (Theorem G).** Correct.
  - ν₁ + ν₂ = π⁻¹λ_{u^⊥}, each νᵢ a probability measure. Jensen gives log λᵢ ≥ ∫log f dνᵢ, and AM–GM gives √f ≤ (2π)⁻¹𝓕f.
  - Integrating gives ∫log f ≥ 2∫log f.
  - Equality case: f is constant on every great circle, so f ≡ κ = κ², κ = 1, and Minkowski's uniqueness theorem applies.
  - The extension to ΠK = cK by scaling is correct.
- **Remark 6.5.**
  - (a) h_K = (2π)⁻¹h_{Z(f)}, ∫h_K = ∫f = S(K) (because ∫_{𝕊²}|u₃| = 2π), and (∫h)² ≥ 4πS is exactly W₂² ≥ W₁W₃ in ℝ³. Correct.
  - (b) Ω⁴ ≤ 3⁴κ₃²|K|² gives ⟨f^{3/4}⟩ ≤ (|K|/|B³|)^{1/2}, and P(K) = π³/|K|, P(B³) = 3π²/4. Correct.
  - (c) The last step needs |K| ≤ |B³|, i.e. Petty's inequality from the unrefereed preprints, contrary to "nothing else in this paper uses it". The conclusion still holds by a direct convexity argument → **F6**.
- **Proposition 6.6, Theorem 6.7 (Theorem E(i)), Proposition 6.8(a)–(d).** Correct. The eigenvalues of M_g are πU (meridional) and πW (latitudinal), so the principal radii are 2πU, 2πW; I confirmed this pairing numerically (§2.4). Line 198 mislabels πU, πW as radii → **F4**.
- **Lemma 6.9** (supplied by the hostile audit; the record asks the paper audits to check it). Correct.
  - The gradient formula holds by dominated convergence.
  - |∇h_K − ∇h_{K′}| ≤ 2π∫|ψ−ψ′|t^{−1/2}, and |W − W′| ≤ (2/π)s^{−1/2}∫|ψ−ψ′|t^{−1/2}.
  - Shadow of the cap: 4π³∫_{1−s}^1ψ = πr_K² = 4π³sW².
  - The automatic integrability remark is correct.
- **Theorem 6.10 (regularity).** Correct.
  - Step 1: c_p = (2/π)B(1−p′/2, 1−p′/2)^{1/p′} is right, as are A₀ = c_p²2^{2/p}‖ψ‖_p² and the continuity chain.
  - Step 2: V = π^{−1/2}𝓘^{1/2}[y^{−1/2}ψ] and W = π^{−1/2}s⁻¹𝓘^{3/2}[y^{−1/2}ψ]. The Hardy–Littlewood theorem is applied within its range: to functions vanishing near 0, and through derivatives when γ + ½ > 1.
  - Step 3 uses kernels of integral 1 and d/ds ψ(sx) = xψ′(sx). Step 4 bootstraps from 𝓘^{1/2}: L^∞ → C^{0,1/2}.
  - Step 5 (positivity via t₀ = inf{ψ > 0}) and Step 6 are correct.
- **Remark 6.12** (critical exponent p = 2; open cases marked). Correct.
- **Corollary 6.13.** Correct. It matches Ivaki's theorem exactly (§4): h_K ∈ C², Π²K = 8π⁶K, and ‖h_{φK} − 1‖_{C²} ≤ (c/2π)‖ψ−1‖_∞ with φ = (2π)⁻¹I. The compactness step uses the C¹ bound of Theorem 6.10, and the ellipsoids of revolution with ΠE = 2π²E reduce to 2πB³.
- **Remark 6.14 (‡, line 823).** Correct.
  - The John ellipsoid of a body of revolution is unique, hence of the form D_jB³ with D_j = diag(α_j, α_j, β_j). X_j = D_j⁻¹K_j has John ellipsoid B³.
  - The sandwich F_j ⊆ X_j ⊆ (1+δ_j)F_j with |F_j| ≤ |B³| bounds the semi-axes between (1+δ_j)⁻¹ and (1+δ_j)², so X_j → B³.
  - ΠX_j = 2π²|det D_j|⁻¹D_j²X_j = 2π²diag(β_j⁻¹, β_j⁻¹, β_jα_j⁻²)X_j. Evaluating at e₁ and e₃ gives β_j → 2π and α_j → 2π.
  - So K_j → 2πB³, and Corollary 6.13 applies. Stating it as a remark is consistent with the record.
- **Theorem 6.15 (monotone running mean).** Correct: (6.16) follows from (E′) at s = 1 and s = 1−τ, and W = 𝓔[A_ψ] (checked on monomials) is monotone with A_ψ.
- **Theorem 6.17 (polynomials, no positivity).** Correct: b_k = (2/π)B(k+½, 3/2) = C_k/4^k and U[t^k] = (2k+1)b_k s^k (checked for k ≤ 3), and the degree count 2n+1 = n+1 forces n = 0. The "Equivalently" sentence after it needs rotational symmetry → **F7**.
- **Proposition 6.18, Corollary 6.19.** Correct. Symmetrizing the Cauchy product of U = Σ(2k+1)b_k a_k s^k and W = Σ b_k a_k s^k gives a′_j = (j+1)Σ b_k b_l a_k a_l, and orders 0, 1, 2 check by hand. The diagonal 2(j+1)b_jψ(0) is right, and ψ′(1) = −ψ(0)ψ′(0) gives Corollary 6.19.
- **§6.9.** Correct. The exact saddle coefficients −3/20, 1/576, −3/1024 and λ_k = π/2, −π/12, π/32 (degrees 2, 4, 6) are reproduced by a different method (§2.4). The dynamical reformulation states the lemma on finite ω-limit sets. The pointwise consequences (i), (ii) are stated as consequences only.

### 1.3 Statement-level problems found

- The abstract states the sign-changing solutions without a numerical label (**F1**) and drops the hypothesis ψ ∈ L^p, p > 2, in the Lemma S* sentence (**F2**).
- Line 187 applies Theorem G to "a body as in Theorem E", which need not have a continuous positive curvature function (**F3**).
- Line 198 calls πU, πW "principal radii" (**F4**).
- The trace identity is attributed to Goodey and Weil, who credit Blaschke for d = 3 (**F5**).
- Line 856 states the polynomial result for arbitrary zonoids (**F7**).
- Line 936 gives the eigenvalues of one factor of the Jacobian as those of the composition (**F8**).
- Line 978 says positivity is "essential" in Theorem F(b),(c), which the numerics do not show (**F10**).

### 1.4 The ‡ items

| line | item | outcome |
|---|---|---|
| 465 | Lemma 4.7, face lemma | verified (§1.1) |
| 496 | proof of Theorem B, Case B, bookkeeping in generating measures | verified (§1.1) |
| 573 | Proposition 4.13, β > 0 | verified (§1.1) |
| 823 | Remark 6.14, Banach–Mazur form | verified (§1.2); keeping it as a remark is consistent with the record |
| 978 | S₄: ∫ψ and the signs of U and W | ∫ψ = 0.79808721 and the signs (W > 0, U changes sign exactly where ψ does) confirmed by an independent solver and by a projection-area check (§2.3). The ψ(0) of S₄ in the same row of Table 2 is wrong → **F9** |

## 2. Numerics

### 2.1 Reruns of `code/`

I reran every script in `code/` (version 1 and version 2) from copies in `/tmp/a2v2/`, at reduced priority, on one thread, with a 15-minute limit per run. **None was skipped.**
- There were 57 runs, taking 846 s in total.
- The longest was `r8_search.py` at N = 48 with 3000 starts (108 s), followed by `R7_two_step_long.py` (88 s) and `R7_operator.py` (78 s).
- The 43 runs of scripts added in version 2 took 587 s on one thread. This is consistent with §9 ("about two minutes" for the longest run, "about seven minutes" in total, with up to two threads).

Every stored output was reproduced exactly, except:
- timing lines, including the timing field of `newton_search_n40.json`, and the preparation time in `test_rev.txt`;
- file paths in warning messages;
- `signed_solution.json`, which differs by at most 1.6×10⁻¹⁵;
- the output of `jensen_pair.py`, which the paper says is not reproduced;
- `r8_refine_N32_seed0.txt`, which differs by more than the "at most 10⁻¹³" claimed in §9: up to 8×10⁻¹³ in ψ(1)−ψ(0)², and up to 1.4×10⁻³ in the rounding-dominated jet residuals, which the paper does not use (**F11**).

### 2.2 Values quoted in Table 2 and §7.4

All of them are confirmed except ψ(0) of S₄:
- the 22-digit values ψ(0) of S₁, S₂, S₃, and their zeros, minima, integrals, ρ and σ_min;
- the jet errors 8×10⁻¹⁸, 2×10⁻²¹, 2×10⁻⁸ (`r8_hp_jets.txt`: 8.47e−18, 1.86e−21, 2.27e−8);
- ψ(1) = ψ(0)² to at most 4×10⁻¹⁴ relative;
- the double-precision residuals at 20001 points (4.0e−12, 2.5e−13, 2.1e−11, 2.3e−9);
- the minimizers t ≈ 0.5201, 0.1835, 0.9872;
- the spectral data at the ball (`r4_spectrum.txt`);
- every number in the Jensen example (§2.5).

### 2.3 S₄ (‡ item) and its ψ(0)

- **∫ψ, zeros, minimum, signs of U and W.** My independent solver (§2.4) gives:
  - ∫ψ = 0.798087213942;
  - zeros 0.0039975, 0.0991213, 0.8325804, 0.9932235;
  - min ψ = −14.3227918 at t = 0.98725;
  - W ∈ [0.8764, 28.58], so W > 0 on [0,1];
  - U changing sign exactly at s = 1 − (zeros of ψ).

  All agree with Table 2 and line 978. The projection-area check confirms independently that the generalized zonoid of S₄ satisfies ΠK = 2π²K (relative error 5.6×10⁻¹²).
- **ψ(0) of S₄ is wrong in Table 2.** The value 28.5801478930871 is the double-precision Newton solution of `r8_refine.py` (`r8_refine_osc_N96_seed22.txt`: 28.5801478930875 at N = 256 and 28.5801478930871 at N = 320). The paper's own 40-digit script `code/r8_highprec.py`, run unchanged on the stored solution `code/r8_search_osc_N96_seed22_sol1_N320.npy`, gives the values below. It took 195 s for N = 256 and 320 together and 242 s for N = 384, on one thread.

  | N | ψ(0), 40-digit refinement | final residual | Chebyshev tail |
  |---|---|---|---|
  | 256 | 28.58014789312891271849905 | 1.5e−36 | 4.5e−9 |
  | 320 | 28.58014789312916846410053 | 1.4e−36 | 6.7e−12 |
  | 384 | 28.58014789312916853643417 | 4.0e−37 | 8.8e−15 |

  N = 320 and N = 384 agree to 7×10⁻¹⁷, so ψ(0) = 28.580147893129169 (to about 16 digits). The quoted value is off by 4.2×10⁻¹¹ and correct only to 11 significant digits (28.580147893).

  The cause: at N = 320 the double-precision operator differs from the 40-digit one by 3.7×10⁻⁹ at the double-precision solution (output of `r8_highprec.py`), and σ_min = 3.7×10⁻⁴. The N = 256 and N = 320 double-precision runs share this systematic error. So "stable to 13 digits between N = 256 and N = 320" (line 978) reflects self-consistency, not accuracy. My independent double-precision solver gives 28.58014789304 (N = 320, 384), again correct to 11 digits. Outputs: `code_audit2_v2/S4_highprec_N256_N320.txt`, `S4_highprec_N384.txt` → **F9**.

### 2.4 Independent checks by different methods

- **Independent solver** (`code_audit2_v2/my_scalar_solver.py`, `check_S1_S4.py`). It uses collocation at first-kind Chebyshev nodes, with U and W from Gauss–Legendre quadrature in the angle (not the paper's Gauss–Jacobi rules or its Lobatto grid), and damped Newton from truncated starts. It reproduces:

  | solution | my ψ(0) | N | paper's 40-digit value |
  |---|---|---|---|
  | S₁ | 5.07003478702926 | 192 | 5.0700347870292955 |
  | S₂ | −1.52509871749156 | 160 | −1.5250987174915949 |
  | S₃ | −10.98848329505876 | 256 | −10.988483295058898 |

  These agree to 1.3×10⁻¹³ or better. The relative residuals of (E) at 20001 points are ≤ 2.5×10⁻¹⁴. The zeros, minima, integrals and sign changes of U, W of all four solutions match Table 2 and line 961.
- **Projection areas** (`projection_areas.py`). Computing |K|u^⊥| = ½∫(p² − p′²)dφ from the support function of K (a quadratic form, valid for signed densities):
  - It confirms the support-function formula and ΠK = 2π²K for S₁–S₄ as generalized zonoids (relative errors 8.0e−13, 1.9e−13, 2.5e−12, 5.6e−12).
  - It matches the formula of Theorem 6.7 for three non-solutions, exp(t)(1.3+sin 5t), 1/(0.2+t) and an ellipsoid (≤ 1.7e−13).
  - It confirms the pairing of the radii: meridional = 2πU (≤ 1.2e−9) and latitudinal = 2πW (≤ 5.3e−12). The swapped pairing fails by O(1).
- **Saddle coefficients by the disc method** (`saddle_disc_method.py`). The volume is computed as ∫πr²(h+h″)sinθ dθ with r = h sinθ + h′cosθ, instead of the paper's mixed-volume computation. It gives coefficients −0.14999999999995, 0.00173611111112, −0.00292968749999, i.e. −3/20, 1/576, −3/1024 to 5×10⁻¹², and λ_k/π = 0.5, −0.083333, 0.03125.
- **Jacobian at ψ ≡ 1** (`jacobian_ball.py`, using the paper's discretization read-only). The spectrum is (−1)^k(1−2P_{2k}(0)), and the condition number is 15.49 (N = 24), 15.74 (N = 40) and 16.72 (N = 256) → **F8**.

### 2.5 Jensen example (line 980)

Confirmed from `jensen_pair_bump.json`, both stored and rerun identically:
- oscillation 26.86, ℓ(0) = 9.999976, ℓ(1) = 19.999951;
- margin min (i) = 4.134 and min relative (ii) = 4705 on [0,½], at 11000 and 46000 points;
- the negative residual (i) = −5.86×10⁻¹⁰ at t = 0.99979.

The same file also records a negative relative residual −3.1×10⁻¹⁵ for (ii) at t = 0.9999999, so "the only negative residuals" is slightly incomplete (suggestion S5).

## 3. Claims vs record

Checked against "Coordinator's verdict, second pass" (AUDIT.md at `f932f7f7`).
- Each VERIFIED item appears with the right status:
  - (E)/(E′) and the shadow form: Theorem E, Theorem 6.7, Proposition 6.8(d);
  - log f ≥ π⁻¹𝓡(log f) and ∫log f ≤ 0: Theorem G;
  - regularity for L^p, p > 2, near-ball uniqueness via Ivaki, monotone running mean, polynomials without positivity: Theorems E(ii), F, 6.10, 6.15, 6.17, Corollary 6.13;
  - impossibility of (𝒞_n) for every n ≥ 2: Theorem 4.10, Corollary 4.11, Theorem A;
  - necessary conditions for (𝒫_n): Proposition 4.13.
- The novelty labels match the record ("new as far as we can tell", "known in substance": Weil 1976, Mielke-Sulz).
- [numerical] items are labelled numerical in the body (lines 145, 177, 196 and 980, and line 911 for all of §7). The abstract is the exception: it labels the spectral radius at the cylinder but not the sign-changing solutions (**F1**).
- Open problems are stated as open: Lemma S, Lemma S*, Lemma M (type (𝒫_n)), infinitely many atoms, and the full classification (§8, `\open` markers).
- The corrections required by the record (hostile audit and blind reconstruction) that I checked in `main.tex` are all applied:
  - the example of §7.4 is replaced by the hostile one (line 980);
  - the exact saddle coefficients (§6.9);
  - the corrected integrals of S₁, S₂ and values of S₃ (line 978);
  - the converse of Corollary 6.3 needs h_K ∈ C² (hostile audit H5);
  - Lemma 6.9, for densities with ∫ψt^{−1/2} < ∞;
  - the lemma on finite ω-limit sets (line 900), and α₀ ∈ (0, ¾) (lines 722, 1002);
  - Ivaki 2018 is the only Ivaki citation, and Schneider is credited for P(ΠK) ≤ P(K) (line 97);
  - the unrefereed preprints are mentioned neutrally with nothing depending on them, except the tacit use in Remark 6.5(c), fixed by F6.
- The Banach–Mazur version remains a remark.
- Nothing from the unaudited third pass appears.
- One discrepancy is inherited from the record. AUDIT.md line 88 gives ψ(0) = 28.5801478930871 for S₄, with the same double-precision error as the paper (§2.3).
- The condition number 15.7 of line 936 also comes from the record (`blind_reconstruction_B.md` line 461). The record does not state the eigenvalues of the composed Jacobian (F8).

## 4. Literature

| citation | what I checked | result |
|---|---|---|
| GW92 | J. Differential Geom. 35 (1992) 675–688; Proposition 2.1 | data correct. Proposition 2.1 is the trace identity, introduced as observed by Blaschke when d = 3 → **F5** |
| Wei76 | Math. Z. 148 (1976) 71–84 | data correct. SZ17 §2 recalls Weil [W2]: the surface area density of ΠK is proportional to a determinant integral of f_K. Line 703 is correct |
| MS26 | arXiv:2609.13517 (2026) | unrefereed. Cited neutrally at lines 106, 192, 196, 198, 722, 740, 772 and 991: for priority ("known in substance") and as context in §8. Every result of the paper is proved independently of it. In line 772 the α_g of MS26 are eigenvalues of the curvature tensor, matching (a) in substance (suggestion S3) |
| CFLXX26 | authors, title, date, archive identifier and DOI | correct. The preprint is dated "Aug 7, 2026" and was uploaded to the archive under the cited identifier on 7 August 2026. The DOI resolves to the same preprint, in a record dated 6 August 2026. It proves \|ΠK\| ≥ (3π²/4)\|K\|² in ℝ³ with equality only for ellipsoids. Unrefereed; mentioned neutrally; after F6 nothing depends on it |
| n ≥ 4 preprint (no bibitem) | title and date | cited by title and date only, as in the record; the paper names no organization. Neutral |
| Iva18 | Mathematika 64 (2018) 1–19; Theorem of §1; Theorem 4.3 | data correct. The theorem is quoted verbatim (d ≥ 3, Π²K = cK, h_K ∈ C², ‖h_{φK} − 1‖_{C²} ≤ ε for some φ ∈ GL(d) ⇒ origin-centred ellipsoid), and it is proved as Theorem 4.3 |
| SZ17 | J. Funct. Anal. 272 (2017) 613–630; §1, §2, Theorem 1.3 | correct as described: Schneider's inequality, "[Sch1] or [Sc2, pp 570]" (§1); Weil's result that the surface area density of ΠK is proportional to a determinant integral of f_K (§2); Theorem 1.3. The "remark after Theorem 1.3" is an unnumbered paragraph after its proof, and its content (closeness to the ball in the Banach–Mazur distance does not control f_K) is reported accurately (suggestion S4) |
| MSY25 | Invent. Math. 241 (2025) 509–558; Appendix A, §9.2 | the appendix ("Regularity of spherical Radon transform", Theorem A.1) proves a priori C^∞ regularity for I²K = cK, so "analogous" is fair. §9.2 ("Inaccessible results") calls the classification of solutions of (P2) "very interesting" and recalls Schneider's inequality and Weil's classification of the polytopes, as line 97 says |
| SKM93 | Gordon and Breach, 1993; §3.1 | book not accessible to me. As the book is usually cited, its §3 treats fractional integrals of Hölder functions (the Hardy–Littlewood theorem), consistent with "§3.1". Theorem 6.10 uses the theorem within its hypotheses: functions vanishing near the endpoint, and γ + ½ ∈ {¾, 5/4}, never 1 |
| FBF15 | SIAM J. Sci. Comput. 37 (2015) A2026–A2045 | correct |
| Sch14 locators | §1.7, §2.5, §§2.5, 4.2, §3.5, Ch. 7, Thm 8.1.1, Ch. 10, pp. 570–571 | book not accessible to me. The section topics used (support function §1.7, curvature §2.5, area measures §4.2, zonoids §3.5, mixed-volume inequalities Ch. 7, uniqueness §8.1, affine inequalities Ch. 10) agree with the second edition's table of contents. pp. 570–571 is the range used by MSY25 §9.2 and Gar26 |
| Gar26 | Version 3.0, 14 September 2026 | correct. Its report on Problem 4.4 lists Saroglou–Zvavitch, Ivaki and Ortega-Moreno–Schuster (line 97), and its report on Problem 9.1 states the ℝ³ result of Chen, Feng, Li, Xi and Xu (line 106) |

The version-1 citations were checked by the version-1 audits and are unchanged.

## 5. Build and formalities

- **Fresh build.** I copied `main.tex` to `/tmp/a2v2/build/` (no other inputs are needed) and ran four passes of the LaTeX engine with `-interaction=nonstopmode -halt-on-error`. All four passes exit with code 0.
  - **28 pages**.
  - **0 warnings**; no undefined references or citations, no multiply defined labels, **no overfull boxes**.
  - 7 underfull `\hbox` messages, at lines 1024–1030 (the §9 file list, long `\texttt` names inside `sloppypar`). The rendered pages look acceptable.
  - No "??" in the text extraction.
  - All fonts embedded.
- **Comparison.** The text extraction of my build is identical to that of the working-tree `main.pdf`. The PDFs differ only in timestamps.
- **Author.** Line 64 is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. The PDF metadata Author field is exactly "Curated by Paata Ivanisvili" (set by `pdfauthor` in line 6). The Creator and Producer fields are empty.
- **Acknowledgment** (line 1044, `\subsection*{Acknowledgments}`). It matches the required sentence exactly, character for character, and appears once in the PDF. It is not quoted here.
- **Names, e-mails, affiliations.** A case-insensitive search of `main.tex`, `code/` and the PDF text for company, AI-product and tool names found only the acknowledgment. The other hits were false positives: substrings of ordinary words, subscripts merged by text extraction, and bytes in binary `.npy` files. There are no e-mail addresses and no affiliations.
- **The patched copy.** All required fixes, applied to a copy (`code_audit2_v2/check_fixes.py`, option A of F9), compile in four passes with 0 warnings, 28 pages and no "??".

## 6. Required fixes

Line numbers refer to `main.tex` at `f932f7f7` (md5 `aec7a784…`). `code_audit2_v2/check_fixes.py` holds the Old/New pairs below. It verifies that each Old text occurs exactly once and writes the patched copy, which compiles cleanly (§5). F1 and F2 are on the same line (70), and so are F9b, F9c and F10 (978). They do not overlap, so they can be applied in any order.

### F1. Abstract (line 70): the sign-changing solutions are numerical

Line 70; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
The scalar equation has nonconstant real-analytic solutions that change sign, so positivity is essential.
```

New:

```tex
Numerically, the scalar equation has nonconstant real-analytic solutions that change sign, so positivity is essential.
```

The solutions $S_1,\dots,S_4$ are numerical (Table 2). The body (lines 177 and 196, and line 911 for all of §7) and the record ("[numerical] the scalar equation has real-analytic sign-changing … solutions") label them so, but the abstract states them as a theorem. Minor.

### F2. Abstract (line 70): missing hypothesis $\psi\in L^p$, $p>2$

Line 70; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
for zonoids of revolution the reverse inequality would imply that only ellipsoids occur.
```

New:

```tex
for zonoids of revolution with generating density in $L^p$, $p>2$, the reverse inequality would imply that only ellipsoids occur.
```

Lemma S$^*$ yields $\psi\equiv1$ only through Theorem E(ii), i.e. for densities in $L^p$, $p>2$. Line 187 and §8 (lines 993–1002) say so, and Remark 6.12(ii) leaves the regularity of the other zonoids of revolution open. The abstract drops the hypothesis. Minor, but it is an overclaim in the abstract.

### F3. Line 187: Theorem G needs a continuous positive curvature function

Line 187; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
For a body $K$ as in Theorem~\ref{thmE} with $\Pi K=2\pi^2K$, the curvature function of $K/2\pi$ is $\psi(v_3^2)$,
```

New:

```tex
For a body $K$ as in Theorem~\ref{thmE} with $\Pi K=2\pi^2K$ and $\psi$ continuous and positive (for instance $\psi\in L^p$, $p>2$, by Theorem~\ref{thmE}(ii)), the curvature function of $K/2\pi$ is $\psi(v_3^2)$,
```

Theorem G assumes a continuous positive density $f$. "A body $K$ as in Theorem E" only has a measurable $\psi\ge0$. The hypothesis holds after a null-set correction when $\psi\in L^p$, $p>2$, by Theorem E(ii), which is the case used afterwards. Minor.

### F4. Line 198: the principal radii are $2\pi U$, $2\pi W$, not $\pi U$, $\pi W$

Line 198; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
the principal radii $\pi U$, $\pi W$ and the relation $U=W+2sW'$
```

New:

```tex
the eigenvalues $\pi U$, $\pi W$ of $M_g$, which give the principal radii $2\pi U$, $2\pi W$, and the relation $U=W+2sW'$
```

By Proposition 6.6, $\pi U$ and $\pi W$ are the eigenvalues of $M_g$. By Lemma 6.2 ($\nabla^2h+hI=2M_g$), Theorem E(i) and Theorem 6.7, the principal radii of $K$ are $2\pi U$, $2\pi W$ ($U$, $W$ for $K/2\pi$). The abstract and Theorem E are correct, but this sentence is off by a factor $2$. Minor.

### F5. Line 689: attribution of the trace identity

Line 689; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
The trace identity is due to Goodey and Weil \cite{GW92}, and the lemma is known in substance; see also \cite{Wei76}.
```

New:

```tex
The trace identity is \cite[Proposition~2.1]{GW92}, where Goodey and Weil note that for $d=3$ it was observed by Blaschke; the lemma is known in substance; see also \cite{Wei76}.
```

Goodey and Weil introduce their Proposition 2.1 (the identity $\frac{\Delta+d-1}{2\omega_{d-1}}\,T=R$ for the cosine transform $T$ and the spherical Radon transform $R$, i.e. the trace identity) as "the following proposition which, in case $d=3$, was observed by Blaschke [3]". The paper works in $\mathbb R^3$, so "due to Goodey and Weil" misattributes it. The New text credits Blaschke through GW92, so no new bibliography entry is needed. Minor.

### F6. Line 722, Remark 6.5(c): the last step uses Petty's inequality implicitly

Line 722; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)$, so $F(\frac34)=0$, equality holds in the affine isoperimetric inequality, $K$ is an ellipsoid, and the only ellipsoid with $\Pi E=\pi E$ is $B^3$.
```

New:

```tex
then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)\le0$, so the convex function $F$ vanishes at $0$, $\alpha_0$ and $\frac34$, hence on $[0,\frac34]$; then $F'(0)=0$, and $K=B^3$ by Theorem~\ref{thm:jensen}.
```

From $F(\frac34)\le0$ and $F(\alpha_0)\ge0$, convexity gives $F(\frac34)=0$, i.e. $\langle f^{3/4}\rangle=1$. This is equality in the affine isoperimetric inequality only if, in addition, $|K|\le|B^3|$, since (b) only gives $\langle f^{3/4}\rangle\le(|K|/|B^3|)^{1/2}$. That is Petty's inequality from the unrefereed preprints, yet (b) says "nothing else in this paper uses it". The New text closes the gap without any preprint: a convex $F$ vanishing at $0<\alpha_0<\frac34$ and at $\frac34$ vanishes on $[0,\frac34]$, so $F'(0)=\langle\log f\rangle=0$, and the equality case of Theorem 6.4 gives $K=B^3$. The conclusion is unchanged. Line 1002 stays correct as written, because $F(\frac34)\le0$ itself still needs Petty's inequality. Minor (the argument as written has a gap, but the claim stands).

### F7. Line 856: the polynomial equivalence needs rotational symmetry

Line 856; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
Equivalently, if $K=Z(g)$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.
```

New:

```tex
Equivalently, if a zonoid of revolution $K=Z(g)$ about $\R e_3$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.
```

Theorem 6.17 concerns zonal densities $\psi(v_3^2)$. For a non-zonal polynomial $g$ the fixed-point equation is the determinant equation of Corollary 6.3, not (E), and nothing in the paper proves the statement. For a zonoid of revolution, $g$ is zonal (uniqueness of even generating measures), and a zonal polynomial restricted to $\mathbb S^2$ is a polynomial in $v_3^2$, so the equivalence holds. Minor.

### F8. Line 936: eigenvalues of the Jacobian at the ball, and the condition number

Line 936; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
is invertible, with eigenvalues $1-2P_{2k}(0)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number $15.7$.
```

New:

```tex
is invertible: both factors preserve the polynomials of degree at most $k$, on which the reflection acts on the top degree by $(-1)^k$ and $I-\pi^{-1}\cF$ by $1-2P_{2k}(0)$, so the eigenvalues are $(-1)^k(1-2P_{2k}(0))$, of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number about $16$ ($15.5$ to $16.7$ for $24\le N\le256$).
```

Both factors preserve the polynomials of degree $\le k$. On the top coefficient the reflection acts by $(-1)^k$ and $I-\pi^{-1}\mathcal F$ by $1-2P_{2k}(0)$. So the Jacobian is triangular with eigenvalues $(-1)^k(1-2P_{2k}(0))=-1,-2,\frac14,-\frac{13}8,\frac{29}{64},\dots$, not $1-2P_{2k}(0)=-1,2,\frac14,\frac{13}8,\dots$. The record (`blind_reconstruction_B.md` lines 455–461) gives $\ell_k-1$, $\ell_k=2P_k(0)$, as the eigenvalues of $\frac1\pi\mathcal R-I$ alone; for the composition it states only the smallest modulus, $0.25$. With the paper's own discretization (`code/r8_solver.py`), the spectrum contains $(-1)^k(1-2P_{2k}(0))$, $k<12$, to $4.9\times10^{-12}$ ($N=24$) and $2.4\times10^{-10}$ ($N=40$). The unsigned values miss by more than $1$ for every $N$ (`code_audit2_v2/jacobian_ball.out`). Invertibility and the bound $\frac14$ are unaffected. The condition number grows slowly with $N$: $15.49$, $15.74$, $16.00$, $16.72$ at $N=24,40,64,256$. No stored output in `code/` contains the value $15.7$; it comes from the record (`blind_reconstruction_B.md` line 461) and corresponds to $N\approx40$. An alternative fix keeps the eigenvalues $1-2P_{2k}(0)$ and describes instead the Jacobian of $\psi\mapsto\psi-(UW)(1-\cdot)$, which is $I-\pi^{-1}\mathcal F$ itself. Minor.

### F9a. Table 2 (line 973): $\psi(0)$ of $S_4$ (‡ item)

Line 973; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
$S_4$ & $28.5801478930871$ &
```

New:

```tex
$S_4$ & $28.58014789312917$ &
```

### F9b. Line 978: source of the digits

Line 978; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
The digits of $\psi(0)$ for $S_1$, $S_2$, $S_3$ come from the $40$-digit refinement,
```

New:

```tex
The digits of $\psi(0)$ come from the $40$-digit refinement (for $S_4$ at $N=320$ and $N=384$, which agree to $10^{-16}$),
```

### F9c. Line 978: "stable to 13 digits"

Line 978; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
; $S_4$ is stable to $13$ digits between $N=256$ and $N=320$.
```

New:

```tex
; in double precision $\psi(0)$ of $S_4$ is $28.5801478930875$ at $N=256$ and $28.5801478930871$ at $N=320$, stable to $13$ digits but correct only to $11$.
```

### F9d. Line 1026, §9: what `r8_highprec.py` was run on

Line 1026; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients
```

New:

```tex
the $40$-digit refinement of $S_1,\dots,S_4$, with the Chebyshev coefficients of $S_1,S_2,S_3$
```

### F10. Line 978: "essential" is not supported for Theorem F(b),(c)

Line 978; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
the positivity of $\psi$ is essential in Theorems~\ref{thmE} and~\ref{thmF}(b),(c).
```

New:

```tex
the positivity of $\psi$ is used in Theorems~\ref{thmE} and~\ref{thmF}(b),(c).
```

None of $S_1,\dots,S_4$ satisfies the hypotheses of Theorem F(b) or (c). For each of them $\psi-A_\psi$ takes both signs: on $4\times10^5$ points the minima are $-1.48,-0.16,-2.78,-14.1$ and the maxima $24.9,3.29,120.0,816.0$. Since $A_\psi'=(\psi-A_\psi)/\tau$, no running mean is monotone, and none of the four is a convex body or near the ball. So these solutions do not show that positivity is essential there; Theorem 6.17 shows that (a) needs none, and line 177 says so. Positivity is a hypothesis used in the proofs (Lemma 6.9, Step 5 of Theorem 6.10, Theorem 6.15). Minor.

### F11. Line 1019, §9: the reproducibility statement

Line 1019; Old occurs exactly once in `main.tex` (count 1).

Old:

```tex
differences of at most $10^{-13}$ in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt},
```

New:

```tex
rounding-level differences in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt} (at most $10^{-13}$ in $\psi(0)$ and $10^{-12}$ in $\psi(1)-\psi(0)^2$; the jet residuals of the latter, which are not used, are rounding-dominated and change by up to $1.4\times10^{-3}$),
```

Rerunning `r8_refine.py` on `r8_search_N32_seed0.npz` (one thread) changes `r8_refine_N32_seed0.txt` by up to $10^{-13}$ in $\psi(0)$ (consistent with the paper), by $8\times10^{-13}$ in $\psi(1)-\psi(0)^2$ (S$_3$ at $N=256$: $-4.3\times10^{-12}$ stored, $-3.5\times10^{-12}$ rerun), and by up to $1.4\times10^{-3}$ in the jet residuals (S$_3$, $N=256$: jet2 $=3.0\times10^{-3}$ stored, $1.6\times10^{-3}$ rerun; S$_1$: $-8.3\times10^{-4}$ vs $-7.9\times10^{-4}$). These are rounding-dominated diagnostics, and the paper quotes none of them (the jet identities in the text come from the 40-digit `r8_hp_jets.txt`). Still, "at most $10^{-13}$" is false as stated. `signed_solution.json` differs by at most $1.6\times10^{-15}$. Minor.

### F9 (rationale for F9a–F9d): ψ(0) of S₄

The quoted 28.5801478930871 is a double-precision value, correct to 11 significant digits only. The paper's own 40-digit script, run on the stored S₄ solution, gives 28.58014789312917, with N = 320 and N = 384 agreeing to 7×10⁻¹⁷ (§2.3).

**Option A (preferred).** Apply F9a–F9d, and store the S₄ run in `code/`, for example as `r8_highprec_S4.txt`. The run is the paper's script with arguments `r8_search_osc_N96_seed22_sol1_N320.npy 320 384`, which takes a few minutes on one thread. My outputs are in `code_audit2_v2/S4_highprec_N256_N320.txt` and `S4_highprec_N384.txt`. With the file stored, §9 is accurate.

**Option B (if `code/` is not to be changed).** Instead of F9a–F9d:
- Use the same Old as F9a, with New `$S_4$ & $28.580147893$ &`.
- Skip F9b and F9d.
- Use the same Old as F9c, with New `; in double precision $\psi(0)$ of $S_4$ is stable to $13$ digits between $N=256$ and $N=320$, but only the $11$ digits shown in Table~\ref{tab:signed} are reliable.`

Moderate (a wrong quoted number in a ‡ item; no conclusion depends on it).

## 7. Optional suggestions

- **S1 (line 70).** "Without any symmetry assumption, an origin-symmetric solution…" uses "symmetry" in two senses. Suggest "Without rotational symmetry, an origin-symmetric solution…".
- **S2 (line 70).** "Its solutions with $\psi\in L^p$, $p>2$, are smooth and positive": the sign-changing S₁–S₄ are L^p solutions that are not positive. Positivity is implicit because ψ is a density; "Its nonnegative solutions…" would be exact.
- **S3 (line 772).** "the radii $\alpha_g$ and $\alpha_g+t\alpha_g'$ of \cite{MS26}": in this paper the radii are 2πU, 2πW, and MS26's α_g are eigenvalues of the curvature tensor. "the quantities … of \cite{MS26}" avoids a factor-2 confusion (compare F4).
- **S4 (line 823).** "in the remark after Theorem~1.3 of \cite{SZ17}" → "in the paragraph after the proof of Theorem~1.3 of \cite{SZ17}". The numbered Remark 1.4 there is about zonoids and centroid bodies.
- **S5 (line 980).** "the only negative residuals, $-5.9\times10^{-10}$ near $t=1$" omits the relative residual −3.1×10⁻¹⁵ of (ii) near t = 1. Suggest "the only negative residuals, $-5.9\times10^{-10}$ for (i) and $-3\times10^{-15}$ (relative) for (ii), near $t=1$, …".
- **S6 (line 961/978).** σ_min in Table 2 is quoted without N. For S₄ it is 3.70×10⁻⁴ at N = 320 (`r8_refine_osc_N96_seed22.txt`); adding "(at the largest N of the refinement)" to the caption would help.
- **S7 (§9).** The 7 underfull boxes in the file list could be removed with `\raggedright` inside the list. This is cosmetic.

## 8. Items for the coordinator to decide

1. **F9, option A or B.** Option A adds one 40-digit S₄ output to `code/` (a few minutes of computation) and quotes 28.58014789312917. Option B leaves `code/` unchanged and quotes 11 digits. Either way, the record's value 28.5801478930871 (AUDIT.md line 88) carries the same error; whether to annotate the record is the coordinator's call (I did not edit `targets/`).
2. **F6.** The corrected Remark 6.5(c) needs no preprint, but it is a new argument, short and elementary. It could be marked ‡ (written for this paper). Line 1002 needs no change, since F(¾) ≤ 0 still needs Petty's inequality.
3. **F8.** The condition-number range in the New text (15.5 to 16.7 for 24 ≤ N ≤ 256) comes from my run of the paper's discretization (`code_audit2_v2/jacobian_ball.out`); no stored output in `code/` contains it. Alternatively drop the number and keep "of modulus at least ¼".

## Confirmation round (version 2, revision 1)

| item | value |
|---|---|
| `main.tex` md5 | `1da317262eed20984af1016e97b22659`, equal to the md5 given for this round (**match**); commit `deec54b7`; 1108 lines |
| working-tree `main.pdf` md5 | `a0ae18d31ab6c0b9380e22bcb23852f0` (**match**, re-checked at the end); 28 pages |
| `STATUS.md` md5 | `2f9104c41311ceb12966a9accbbccef1` (**match**) |
| other report | `AUDIT_paper_1_v2.md` (md5 `590ae1ecd1b999758def0dbca8e4b3ee`), read in full; `code_audit1_v2/` read, one script rerun. During this round, commit `4be483b9` appended the other audit's own confirmation round (md5 now `cb311bd14c86151937c6c1a579bcdc3b`); I read that too (§8). It changed nothing in `main.tex`, `main.pdf`, `STATUS.md` or `code/` |
| comparison | word-level diff of every line against `main.tex` at `f932f7f7`: exactly 26 lines changed (70, 106, 187, 198, 689, 722, 740, 772, 823, 856, 936, 948, 949, 955, 956, 964, 970–973, 978, 980, 991, 1019, 1020, 1041), the lines listed in `STATUS.md` |
| `code/` | unchanged since `f932f7f7` (no file added, removed or edited); re-checked at the end |
| version control | no writes; `main.tex`, `main.pdf`, `STATUS.md`, `code/` and `targets/` not edited; one file added to `code_audit2_v2/` (§6 below) |
| scratch | `/tmp/a2v2r1/` |

### Verdict

**PASS.**

- All 11 required fixes of this audit are applied. F1–F5, F9 (option B) and F10 are verbatim. F6, F7, F8 and F11 are applied in a merged or ruled form that is equivalent or better.
- The other audit's ten fixes and the merged edits are correct. I found no new error.
- Every number changed in this revision is reproducible from the repository, and all but one from `code/` itself.
- Still needed (not a FAIL condition): "28.57 at n = 80" in Table 1 has no source in `code/`, although §9 assigns the searches of Table 1 to `code/`. §7 gives two exact remedies, both test-built.
- The other audit, which also passes this revision, additionally asks for a source for the 11 reliable digits of S₄ (line 978). I consider that sentence acceptable as it stands. If its preferred remedy is chosen, line 1019 needs one more edit, given exactly in §8.

### 1. This audit's required fixes

| fix | line | applied as | result |
|---|---|---|---|
| F1 | 70 | verbatim | correct |
| F2 | 70 | verbatim | correct |
| F3 | 187 | verbatim | correct |
| F4 | 198 | verbatim, inside the sentence merged with the other audit's F2(b) | correct |
| F5 | 689 | verbatim (identical to the other audit's F9) | correct |
| F6 | 722 | the other audit's F1: my New with "thus" for "then", marked ‡ by ruling | equivalent |
| F7 | 856 | the other audit's F3: "In particular, if $K=Z(g)$ is a zonoid of revolution about $\R e_3$ …" | equivalent, and more accurate than my "Equivalently" |
| F8 | 936 | ruled form: the eigenvalues and their reason kept, the condition number dropped | correct |
| F9 | 973, 978 | option B verbatim; F9b and F9d correctly not applied (line 978 keeps "for $S_1$, $S_2$, $S_3$", and line 1026 stays accurate) | correct |
| F10 | 978 | verbatim | correct |
| F11 | 1019 | merged with the other audit's F8, plus "and the Chebyshev tails" | correct (§4(d)) |

- **F6.** I rechecked the new argument. From $F(\alpha_0)\ge0$ and $F(\alpha_0)\le\frac43\alpha_0F(\frac34)\le0$, both $F(\alpha_0)$ and $F(\frac34)$ vanish. By convexity, F then vanishes on $[0,\frac34]$, so $F'(0)=\langle\log f\rangle=0$, and the equality case of Theorem 6.4 gives $K=B^3$. Part (c) no longer uses $|K|\le|B^3|$; its only conditional input is the stated hypothesis $F(\frac34)\le0$.
- **F7.** Theorem 6.17 covers every real polynomial $\psi\not\equiv0$ satisfying (E′), signed or not. The statement about zonoids is therefore a consequence, not an equivalent. $\psi\not\equiv0$ holds because K is a body.
- **F8.** The Jacobian $R\circ(I-\pi^{-1}\mathcal F)$ is triangular on polynomials in s. Its eigenvalues are $(-1)^k(1-2P_{2k}(0))=-1,-2,\frac14,-\frac{13}8,\frac{29}{64},\dots$, of modulus at least ¼. Line 936 states exactly this, with the reason.

### 2. The other audit's fixes and the merged edits

- **A1 F2(a), line 722.** "This bound is used only as the hypothesis $F(\frac34)\le0$ in (c) and in the conditional remark after Lemma S$^*$ in §8." This is correct. Remark 6.5 is cited only at line 198 (novelty) and at line 1002, the remark after Lemma S$^*$, which is marked [conditional] and uses (c). No other line uses $\langle f^{3/4}\rangle\le1$ or $|K|\le|B^3|$. The other occurrences of ¾ (lines 797, 801, 863, 906) are Hölder exponents and Taylor coefficients.
- **A1 F2(b) with my F4, line 198.** Correct (§4(e)).
- **A1 F5 (variant B), lines 948–949; A1 F6, lines 955–956; A1 F7, line 972.** Correct; the numbers are checked in §3.
- **A1 F8 with my F11, line 1019.** Correct (§4(d)).
- **A1 F10, lines 106 and 991.** The wording is now neutral ("gives a proof of", "give one", "The main theorem of the preprint … concerns"). Correct.
- **Line 740** (a consequence of my S3). "These eigenvalues are computed … by Mielke-Sulz" now matches Proposition 6.6, which concerns the eigenvalues πU, πW of $M_g$. Correct.

### 3. Numbers changed in this revision, against the stored outputs

| line | quoted | source | stored value |
|---|---|---|---|
| 948 | 136, 20, 25, 17, 2; ψ(0) = 27.46 | `code/newton_search_n40.json` | classes 136 (ball), 20 (zero), 25 (not converged), 19 other: 17 with ψ(0) = 5.0700347561, 2 with ψ(0) = 27.461416 |
| 948 | 28.57 at n = 80 | not in `code/`; in `code_audit1_v2/check_spurious_is_S4.json` | 28.574715384808883 (key `newton_search_n40`, `start 10`, entry n = 80) |
| 949 | n = 48, 400 starts; S₂, S₃, 2 unresolved | `code/signed_solution.json`, key `deflation` | n 48, starts 400; S₂ (start 1), S₃ (start 11), and two with `stable_in_n` false (ψ(0) = 28.324 and −82.20) |
| 955 | 2962 + 2957 to ψ ≡ 1, the rest stall at ≥ 0.46 | `code/r8_positive_lm_N32_seed12_d0.txt`, `r8_positive_lm_N48_seed14_d0.txt` | minima over the failed runs 0.489 and 0.469 (unrounded 0.48942 and 0.46860, from the `.npz` arrays the script writes on rerun; these are not stored) |
| 956 | none closer than 0.43 | `code/r8_positive_lm_N32_seed11_d1.txt`, `r8_positive_lm_N48_seed13_d1.txt` | 0.439 and 0.449 (unrounded 0.43894 and 0.44857) |
| 970–972 | σ_min 0.014, 0.097, 0.0024 | `code/r8_refine_N32_seed0.txt`, N = 256 (the largest N) | 1.37×10⁻², 9.73×10⁻², 2.36×10⁻³ |
| 973 | σ_min 0.00037 | `code/r8_refine_osc_N96_seed22.txt`, N = 320 (the largest N) | 3.70×10⁻⁴ |
| 972 | ψ(0) of S₃ = −10.988483295058898331 | `code/r8_highprec.txt`, N = 128 and N = 160 | −10.98848329505889833097627 and −10.9884832950588983309497; both round to the 20 digits quoted, and they first differ at the 22nd |
| 973 | ψ(0) of S₄ = 28.580147893 | `code/r8_refine_osc_N96_seed22.txt`, N = 256 and N = 320 | 28.5801478930875 and 28.5801478930871; the 40-digit value 28.58014789312917 also rounds to the quoted value |

The unchanged 22-digit values of S₁ and S₂ agree with `r8_highprec.txt` at N = 96, 128 and 160.

### 4. The writer's flagged points

**(a) Table 2, σ_min (my S6, modified).** Correct. N = 256 (S₁–S₃) and N = 320 (S₄) are the largest N in the two refinement outputs, and the caption says so. Quoting all values at one N is an improvement, since σ_min drifts with N: for S₃ it is 2.08×10⁻³ at N = 48 and 2.36×10⁻³ at N = 256.

**(b) Table 1, "28.57 at n = 80".**
- The value is correct: ψ(0) = 28.574715 for both starts (10 and 138) after re-solving at n = 80.
- It is reproducible from the repository, so this is not a FAIL condition. The value is stored in `code_audit1_v2/check_spurious_is_S4.json`, which the committed `check_spurious_is_S4.py` produces, and `check_spurious_n40.py` prints it.
- It is not in `code/`. `newton_search.py` re-solves at 2n but stores only `diff_n_2n` = 85.912338, the maximum of |ψ₈₀ − ψ₄₀| over 401 points (script line 106). §9 assigns "the searches of Table 1" to `newton_search.py` and `newton_search_n40.json`, so the number needs a source there. The other audit's variant B ("needs no new code") overlooked this.
- **Decision:** either copy the script and its output into `code/` and cite them in §9 (R1 in §7), or reword the cell using the stored diagnostic (R2).
- I ran R1's script, unchanged, from a fresh copy of `code/`. It imports `newton_search.py` from its own directory, which is on the import path; its extra path entry `../code` is then either `code/` itself or absent. It takes 0.5 s with two threads, and its two output lines are identical to the other audit's. §9's statements about reruns and timing therefore stay true.

**(c) Line 978, "only the 11 digits shown … are reliable".** Acceptable as is; nothing needs to be copied.
- The quoted value 28.580147893 is reproducible from `code/`: both double-precision values in `r8_refine_osc_N96_seed22.txt` round to it.
- The sentence withholds digits. It claims no precision beyond what `code/` shows.
- Its basis is reproducible from the repository. `code/r8_highprec.py`, run on the stored `code/r8_search_osc_N96_seed22_sol1_N320.npy`, gives 28.58014789312917. My committed outputs `code_audit2_v2/S4_highprec_N256_N320.txt` and `S4_highprec_N384.txt` contain this, and the writer's rerun at N = 320 agrees. At N = 320 the double-precision operator differs from the 40-digit one by 3.7×10⁻⁹ at the double-precision solution. That is why the 12th and 13th digits are stable but wrong.
- Storing that run in `code/` would make it the longest run in §9: about four minutes on one thread, against "about two minutes". The timing sentence would then have to change too. That is the option-A route the ruling declined, and this sentence does not need it.

**(d) §9, "and the Chebyshev tails".** Correct. My one-thread rerun of `r8_refine.py` on `r8_search_N32_seed0.npz` differs from the stored file as follows:
- 1.0×10⁻¹³ in ψ(0);
- 8×10⁻¹⁵ in the Chebyshev tails;
- 8×10⁻¹³ in ψ(1) − ψ(0)²;
- 6×10⁻⁸ in jet1 and 1.4×10⁻³ in jet2.

Every other field (convergence flags, iteration counts, roots, minima, residuals, σ_min) is identical, and `signed_solution.json` differed by at most 1.6×10⁻¹⁵. The sentence at line 1019 states exactly this.

**(e) Line 198.** Correct. The principal radii are now 2πU, 2πW. The bounds (a) and (b) are attributed to Minkowski's inequality and the affine isoperimetric inequality, and the conditional bound in (b) to the unrefereed preprints. The clause "(c) is elementary and was written for this paper" sits inside the "Known:" list, but it states its own status, so it does not mislead. No change is needed.

**(f) Line 936 and the abstract, read as a whole.**
- Line 936 is correct (see F8). "(degree 4)" means harmonic degree 4, i.e. k = 2, as in "the mode of degree 2 (the ellipsoids)" earlier in the paragraph. The same sentence then uses "degree at most k" for polynomials in s, and at k = 4 the modulus would be 29/64. O1 in §7 removes this ambiguity; it is optional.
- The four changes to the abstract fit together, and each sentence matches the body:
  - regularity and positivity of nonnegative $L^p$ solutions: Theorem E(ii);
  - the polynomial, monotone and near-ball cases: Theorem 6.17, Theorem 6.15 and Corollary 6.13;
  - $\int\log f\le0$ without rotational symmetry: Theorem 6.4;
  - the conditional consequence for densities in $L^p$: §8 together with Theorem E(ii);
  - the numerical sign-changing solutions: Table 2.
- "So positivity is essential" refers to the scalar equation as a whole, as at line 1002. It is consistent with F10's change at line 978, which concerns Theorems E and F(b),(c) only.

**(g) The applied suggestions.** All are correct:
- S1 and S2 (abstract);
- S3 (line 772, with line 740);
- S4 (line 823);
- S5 (line 980): "interpolation and rounding errors" fits the relative −3.1×10⁻¹⁵;
- S6 (see (a));
- S7: a `\raggedright` group, giving 0 underfull boxes.

The writer's reasons for skipping the other audit's S2 and S4 are sound.

**(h) Records.**
- The fix table at the top of `STATUS.md` matches the diff row by row.
- The annotation in `targets/projection-body-fixed-points/AUDIT.md` is accurate. It gives 28.58014789312917, with N = 320 and N = 384 agreeing to 7×10⁻¹⁷, and the Remark 6.5(c) note.

### 5. Build and formalities

- **Fresh build.** Only `main.tex` was copied to `/tmp/a2v2r1/build/`. I ran four passes of the LaTeX engine in non-stop mode with halt on error; each pass exited with code 0.
- **Log.**
  - 0 errors.
  - 0 warnings: no undefined or multiply defined references and no rerun request.
  - 0 overfull and 0 underfull boxes (version 2 had 7 underfull).
- **PDF.**
  - 28 pages; 27 fonts, all embedded; no "??" in the text extraction.
  - PDF metadata: Title unchanged, Author exactly "Curated by Paata Ivanisvili", Creator and Producer empty.
  - The text extraction of the fresh build is identical to that of the working-tree `main.pdf`.
- **Fixed lines.** Lines 6 (PDF metadata), 64 (author line) and 1044 (acknowledgment) are unchanged from `f932f7f7`. The acknowledgment appears once in the PDF.
- **Names, e-mails.** There are no e-mail addresses in `main.tex` or in the PDF text. Outside the acknowledgment, a case-insensitive search for company, AI-product and tool names finds nothing; the only hits are the word "mathematical" and the vectors $a_i$.

### 6. Note on the audit folders

The repository's ignore rules exclude `*.out` files outside `targets/`, so the `.out` outputs in both audit folders were never committed. For this audit, this affects only `code_audit2_v2/jacobian_ball.out`, which F8 cites for the condition number. The paper no longer contains that number. I stored an identical copy as `code_audit2_v2/jacobian_ball.txt`. My other outputs already have committed `.json` or `.txt` versions.

### 7. Remaining changes

No change is required for PASS.

**Still needed: a source in `code/` for "28.57 at n = 80" (Table 1, line 948).** Apply one of the following.

**R1 (preferred; keeps the number).**
1. Copy `code_audit1_v2/check_spurious_n40.py` to `code/check_spurious_n40.py`, unchanged (or with the other audit's line-13 change, §8).
2. Run it inside `code/` with standard output redirected to `code/check_spurious_n40.txt`. Use `.txt`, because an `.out` file would be excluded from the repository. The file must contain exactly these two lines:

```text
start 10: n=40 psi(0)=27.461416 psi(1)=729.8160 | n=80 psi(0)=28.574715 psi(1)=815.7284 | change of psi(0) +1.1133; sup-change 85.9123 at t=1.0000; converged at 2n: True
start 138: n=40 psi(0)=27.461416 psi(1)=729.8160 | n=80 psi(0)=28.574715 psi(1)=815.7284 | change of psi(0) +1.1133; sup-change 85.9123 at t=1.0000; converged at 2n: True
```

3. Edit §9, line 1024; the Old text occurs exactly once (count 1).

Old:

```tex
the searches of Table~\ref{tab:searches}, the solutions $S_1,S_2,S_3$ and the jet identities.
```

New:

```tex
the searches of Table~\ref{tab:searches}, the solutions $S_1,S_2,S_3$ and the jet identities. \texttt{check\_spurious\_n40.py}, output \texttt{check\_spurious\_n40.txt} (paper audit of this version): the unresolved solution of the first row of Table~\ref{tab:searches} at $n=40$ and at $n=80$.
```

The statement in `STATUS.md` that `code/` is unchanged would then need updating.

**R2 (no new code; drops the number).** Edit line 948; the Old text occurs exactly once (count 1).

Old:

```tex
($\psi(0)=27.46$; $28.57$ at $n=80$)
```

New:

```tex
($\psi(0)=27.46$; $\max|\psi_{80}-\psi_{40}|=86$)
```

The source is `diff_n_2n` = 85.912338 in `code/newton_search_n40.json`.

I test-built each variant, and R1 together with O1, from scratch copies with four passes each. Every build had 1108 lines and 28 pages, with 0 errors, 0 warnings, 0 overfull and 0 underfull boxes, and no "??".

**Optional.**
- **O1 (line 936).** Replace "of modulus at least $\frac14$ (degree $4$)" with "of modulus at least $\frac14$ (harmonic degree $4$, $k=2$)". The Old text occurs exactly once (count 1).

### 8. Relation to the other audit's confirmation round

The other audit's confirmation (commit `4be483b9`) is also **PASS**. It lists two documentation changes, R1 and R2, and an optional C1; its strings are in `code_audit1_v2/fixes_v2r1.py`.

- **Table 1, "28.57 at n = 80" (its R1, my R1 or R2).** We agree that the number needs a source in `code/`. Any of the four options closes the gap; the coordinator should apply exactly one.
  - Its R1a drops the value. My R2 replaces it with the stored $\max|\psi_{80}-\psi_{40}|=86$.
  - Its R1b copies the script with line 13 changed to import from the script's own directory, which is cleaner than my unchanged copy; both work. R1b adds a separate §9 item after line 1022, where my R1 extends the item at line 1024.
- **Line 978, the 11 reliable digits of S₄ (its R2).** Here we disagree. It requires a source; I consider the sentence acceptable as it stands (§4(c)).
  - Its R2b, which drops the clause, is also acceptable to me, though the information that the 12th digit of the double-precision value is wrong is then lost.
  - Its R2a is correct in content. The two files are byte-identical to my committed outputs, and the quoted 28.58014789312917 and "correct to 11 digits" are right. But it needs one more edit, given next.
- **Its C1 (optional, line 198).** "(c) is elementary; its present argument was written for this paper" is accurate. I have no objection.

**If R2a is applied, line 1019 must change too.** R2a's own text says the 40-digit runs of S₄ took about three and four minutes, but line 1019 says the longest run took about two minutes. The Old text occurs exactly once (count 1).

Old:

```tex
none was skipped, the longest run (\texttt{r8\_search.py} at $N=48$ with $3000$ starts) took about two minutes, and all reruns together about seven minutes.
```

New:

```tex
none was skipped. Not counting the two $40$-digit runs of $S_4$ described below (about three and four minutes on one thread), the longest run (\texttt{r8\_search.py} at $N=48$ with $3000$ starts) took about two minutes, and all reruns together about seven minutes.
```

R2a together with this change builds cleanly: 1108 lines, 28 pages, 0 errors, 0 warnings, 0 overfull and 0 underfull boxes, no "??".

## Confirmation round (version 2, revision 2)

| item | value |
|---|---|
| `main.tex` md5 | `bc6f42de47097d7a4aa83b31e541c8c9`, equal to the md5 given for this round (**match**) and to commit `54c968b9`; 1108 lines |
| working-tree `main.pdf` md5 | `95bab6a5698412a8788ecbd8e75bf81e` (**match**, re-checked at the end); 28 pages |
| `STATUS.md` md5 | `6af5b134a5a0e788c6ee5c37ae38e98c`; its revision-2 table matches the changes below |
| new files in `code/` | `r8_highprec_S4_N256_N320.txt` (md5 `9adc7a326ffd82cb50298554d73f929d`) and `r8_highprec_S4_N384.txt` (md5 `14c4c685198eb9e11951f9c67dd18c5f`), as listed in `STATUS.md` |
| version control | no writes; nothing edited except this report |
| scratch | `/tmp/a2v2r2/` |

### Verdict

**PASS.** No change remains.

### Checks

- **Exactly the stated changes.** Against `main.tex` at `deec54b7`, exactly five lines differ: 198, 948, 978, 1019 and 1026. I applied the following to the revision-1 file and compared the result with revision 2: the other audit's R1a, R2a.1, R2a.2 and C1, using the strings in `code_audit1_v2/fixes_v2r1.py`, and my §8 edit of line 1019. The two files are byte-identical. In `code/`, the only change is the two added files.
- **The copied files.** Both are byte-identical to my `code_audit2_v2/S4_highprec_N256_N320.txt` and `S4_highprec_N384.txt`, which are unchanged since revision 1.
- **Reproduction.** From a fresh copy of `code/`, I reran the unchanged `r8_highprec.py` on the stored `r8_search_osc_N96_seed22_sol1_N320.npy`, at N = 256, 320 and at N = 384, one thread per run.
  - Both outputs are byte-identical to the new stored files, so §9's "reproduced exactly" covers them.
  - The runs took 198 s and 222 s, which fits "about three and four minutes on one thread" (lines 1019 and 1026) and is within the 15-minute limit.
- **The new text.**
  - Line 948: "(ψ(0) = 27.46)" rests on `code/newton_search_n40.json`.
  - Lines 978 and 1026: the stored files give ψ(0) = 28.58014789312916846… at N = 320 and 28.58014789312916854… at N = 384; both round to the quoted 28.58014789312917. The double-precision value 28.5801478930871 agrees with it to 11 significant digits and differs in the 12th, so "correct to 11 digits" and "only the 11 digits shown … are reliable" are right. The N = 256 run (28.580147893128913, Chebyshev tail 4.5×10⁻⁹) is listed as run but not quoted, which is correct.
  - Line 1019 is consistent with line 1026.
  - Line 198 (C1) is accurate.
- **Fresh build.**
  - Only `main.tex` was copied to `/tmp/a2v2r2/build/`. I ran four passes of the LaTeX engine in non-stop mode with halt on error; each exited with code 0.
  - The log shows 0 errors, 0 warnings, and 0 overfull and 0 underfull boxes.
  - The PDF has 28 pages, with 27 fonts, all embedded, and no "??".
  - PDF metadata: Title unchanged, Author exactly "Curated by Paata Ivanisvili", Creator and Producer empty.
  - The text extraction is identical to that of the working-tree `main.pdf`, and the five changed passages render as intended.
- **Formalities.** Lines 6, 64 and 1044 are unchanged, and the acknowledgment appears once in the PDF. There are no e-mail addresses. Outside the acknowledgment there are no company, AI-product or tool names.
- **Not applied, and not needed.** My optional O1 was not applied. For the record, its Old text as given in §7 of the previous round, `of modulus at least $\frac14$ (degree $4$)` in TeX form, does occur once; only the plain-text form "(degree 4)" does not.
- **Cosmetic, `STATUS.md` only.** The revision-2 status line sits under the heading "Revision 1 of version 2" (line 3).
