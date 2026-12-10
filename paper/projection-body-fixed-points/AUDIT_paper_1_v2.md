# Paper audit 1, version 2 — Paper 94, `paper/projection-body-fixed-points/` (N108)

Auditor 1. I worked independently of the second auditor, and adversarially, as the brief asks.

## Header

- **Audited objects.**
  - `main.tex`, version 2: md5 `aec7a7849665ad031c7edced2b862d2d` (commit `f932f7f7`, 1108 lines). I checked the md5 at the start, during the audit and at the end; it matches each time.
  - `main.pdf` in the working tree: md5 `271f9130d81bdc95104e984ca43233fc`, 28 pages; it matches. This file is not committed (the committed PDF is version 1). I did not overwrite or delete it.
  - `STATUS.md`, the Version 2 section.
- **Date.** 10 December 2026 (UTC).
- **Version 1, for comparison.** The source of commit `5107f789` (md5 `5551037452e18bcca0cd0db5039bd6e1`, 15 pp.) and its audits `AUDIT_paper_1.md` and `AUDIT_paper_2.md`.
- **What I read.**
  - All of `main.tex` v2, line by line, and its diff against version 1.
  - `STATUS.md`.
  - The verified record in `targets/projection-body-fixed-points/`:
    - `AUDIT.md` (the verdicts of both passes);
    - `audit_hostile_B.md`, in full;
    - `constructor_B.md` (summary, Remark 2.4, the search table, the novelty table, the sufficient lemmas);
    - `blind_reconstruction_B.md` (the spectral remark, the numerics, the file table);
    - `NOTE.md` §7;
    - `code_B/README.md`, and the folders `code_B/`, `code_hostile_B/` and `code_blind_B/`, compared file by file with `code/`.
  - The later third pass (commit `d96384c6`, and the untracked `constructor_D.md` and `code_D/`) is not part of the verified record. I checked only that the paper does not use it.
- **Literature consulted (nothing saved in the repository).**
  - GW92: Proposition 2.1 and the sentence before it.
  - SZ17 (arXiv 1511.03381).
  - Iva18 (arXiv 1610.03796v2).
  - MS26 (arXiv 2609.13517).
  - CFLXX26: the preprint, and its Zenodo and MathSciDoc records.
  - Gar26, Version 3.0.
  - MSY25, Appendix A.
  - The first page of the d ≥ 4 preprint.
- **Scratch.** Runs in `/tmp/pbfp_aud1v2/`. My code and outputs are in `code_audit1_v2/` (list at the end).
- **No git writes.** I edited nothing except this report and `code_audit1_v2/`.
- **Independence.** I did not read `AUDIT_paper_2_v2.md` or `code_audit2_v2/`; both appeared in the directory during the audit.

## Verdict: PASS WITH FIXES

No theorem is wrong, and no fix changes the statement of a theorem. Ten fixes are required. F1–F4 concern mathematics, F5–F8 numbers, and F9–F10 literature.

| fix | lines | what is wrong |
|---|---|---|
| F1 | 722 | Remark 6.5(c) has a gap. The step from F(3/4) = 0 to "equality holds in the affine isoperimetric inequality" needs \|K\| ≤ \|B³\|, which is the unrefereed Petty input, and (c) does not assume it. The conclusion is true: a short convexity argument closes the gap without any conditional input. |
| F2 | 722, 198 | Remark 6.5(b) says that nothing else uses its conditional bound, but (c) and §8 do. Line 198 calls the bounds of Remark 6.5 "Known", although (b) ends with a conditional bound and (c) is a one-pass argument. |
| F3 | 856 | The sentence after Theorem 6.17 drops the hypothesis of revolution and says "Equivalently". |
| F4 | 936 | The Jacobian of (E) at ψ ≡ 1 has eigenvalues (−1)^k(1 − 2P₂ₖ(0)), not 1 − 2P₂ₖ(0); the moduli are right. The condition number 15.7 depends on N, which is not stated. |
| F5 | 948, 949 (961) | In Table 1, "ψ(0) changes by 86" is the change in the sup norm; ψ(0) itself changes by 1.1. The deflated search ran at n = 48, not 40. Of the three "spurious" solutions, two (one in each search) are under-resolved copies of S₄, and only the third is spurious. |
| F6 | 955, 956 | Two bounds in Table 1 are rounded the wrong way: the minima are 0.4686 and 0.4389. |
| F7 | 972 | The last two printed digits of ψ(0) for S₃ are not converged. |
| F8 | 1019 | §9 understates the rerun differences in `r8_refine_N32_seed0.txt`. |
| F9 | 689 | GW92 credit the case d = 3 of the trace identity to Blaschke. |
| F10 | 106, 991 | "Proved" is not neutral wording for unrefereed preprints; the third preprint, by contrast, "claims". |

All five ‡ items are correct (§1.2). All thirteen † labels match the record (§3), although F1 replaces the argument of one † item. Every script reran within the limits and none was skipped (§2.1). Every quoted number I checked reproduces, except those in F4–F8. The build is clean and the formalities are met (§5). All fourteen required fixes of the two version-1 audits are preserved.

## 1. Mathematics

### 1.1 Scope

- **Unchanged from version 1.** I compared this material with version 1 by diff; both version-1 audits had checked it. I rechecked the places where version 2 edits it: §1, Theorem A(iii), Remark 4.5, §4.7 and §5.2.
- **Added in version 2.** I read all of it line by line:
  - Lemmas 4.6–4.7, Theorem 4.10, Corollary 4.11 and Proposition 4.13;
  - all of §6;
  - §§7.4–7.5, §8 and §9.

### 1.2 The five ‡ items (written for this paper, checked by neither pass)

1. **Face lemma, Lemma 4.7 (lines 452–465). Correct.**
   - Expanding ν∧ν by bilinearity gives atoms at ±p₁ (rules (a) and (b)).
   - ρ = 2(s₀δ_{±n})∧ν₂ is carried by G, and Z(ρ) = 4s₀R_n(Z(ν₂)|n^⊥).
   - The Fubini argument shows that ν₁∧ν₂ and ν₂∧ν₂ give G no mass. It uses only two facts: ν₂ charges no great circle through n, and ν₁ has no atoms.
2. **Theorem 4.10, Case B (lines 484–496). Correct; I rechecked each identity.**
   - The atom at ±n has mass 4a h_C(e), and |C| + 4a h_C(e) = |C+I|.
   - Lemma 4.7 gives L₂|n^⊥ = σR_nC with σ = c/(4|C′|).
   - Lemma 4.6 applies with t = 4h_K(n).
   - The non-atomic parts give σ > t, using the strict convexity of ΠZ by rule (c); the atoms give h_{C″}(e) = ta.
   - Evaluating h_{ΠL}(n) in two ways gives σ(σ − t)|C| = 0, which contradicts σ > t.
3. **Proposition 4.13, β > 0 (line 573). Correct.**
   - n₀ and n_m are both orthogonal to q, so the projection of n₀ to n_m^⊥ lies in q^⊥ ∩ n_m^⊥ = ℝRq. It is nonzero because L₀ ≠ m.
   - The atom of the generating measure of ΠK₁ at n₀ has mass at least |C_{L₀}| (Lemma `lem:nu`(1)), so it projects to an atom at ±Rq.
4. **Remark 6.14 (lines 822–824). Correct.**
   - The John ellipsoid is unique, hence symmetric under the rotations about the axis.
   - X_j = D_j⁻¹K_j has John ellipsoid B³.
   - For F_j ⊆ X_j ⊆ (1+δ_j)F_j: |F_j| ≤ |B³| and (1+δ_j)⁻¹B³ ⊆ F_j, so the semi-axes lie between (1+δ_j)⁻¹ and (1+δ_j)², and X_j → B³.
   - The affine rule gives ΠX_j = 2π²|det D_j|⁻¹D_j²X_j = 2π² diag(β_j⁻¹, β_j⁻¹, β_jα_j⁻²)X_j. Then ΠX_j → πB³, and evaluation at e₁ and e₃ gives β_j → 2π and α_j² → 2πβ_j → 4π².
   - Corollary 6.13 then applies.
   - The paper says correctly that this completion was checked by neither pass. Its locator in SZ17 is imprecise (S1).
5. **S₄: ∫ψ and the signs of U and W (line 978). Reproduced independently (§2.3).** ∫ψ = 0.7980872140. W > 0 on [0,1]. U changes sign exactly at s = 1 − tᵢ for the four zeros tᵢ.

### 1.3 Remark 6.5 (F1, F2)

**The gap in (c).**
- Convexity of F with F(0) = 0 gives F(α₀) ≤ (4/3)α₀F(3/4). With the hypotheses F(α₀) ≥ 0 and F(3/4) ≤ 0, this gives F(3/4) = 0, that is ⟨f^{3/4}⟩ = 1.
- The affine isoperimetric inequality reads ⟨f^{3/4}⟩ ≤ (|K|/|B³|)^{1/2}. From ⟨f^{3/4}⟩ = 1 it gives only |K| ≥ |B³|.
- Equality in the affine isoperimetric inequality also needs |K| ≤ |B³|. That is Petty's inequality for K, the input that (b) labels \[conditional\], and (c) does not assume it.

**Where the gap comes from.**
- The record's version took |K| ≤ |B| from Mielke-Sulz as known (`constructor_B.md` lines 88–90; hostile audit H15, "which then forces equality in the affine isoperimetric inequality").
- Version 2 made that input conditional, as the brief requires, but kept the argument and labelled (c) only †.
- So (c), read as the unconditional implication it states, is not proved as written. Its conclusion is true.

**The fix (F1).**
- From 0 ≤ F(α₀) ≤ (4/3)α₀F(3/4) ≤ 0 we get F(α₀) = F(3/4) = 0.
- A convex function that vanishes at 0, α₀ and 3/4 vanishes on [0, 3/4]. For x ∈ (0, α₀), the chord from 0 to α₀ gives F(x) ≤ 0. Writing α₀ as a convex combination of x and 3/4 gives F(x) ≥ 0. The interval (α₀, 3/4) is treated in the same way.
- Hence F′(0) = ⟨log f⟩ = 0, and K = B³ by the equality case of Theorem 6.4.
- Petty's inequality is then needed only to obtain the hypothesis F(3/4) ≤ 0, which is exactly how §8 (line 1002) uses (c).
- The new argument is written for this paper and has been checked only by this audit, so my New text marks it ‡. The coordinator may choose another label.

**F2.**
- (b) ends "nothing else in this paper uses it". But (c) uses "F(3/4) ≤ 0, as in (b)", and §8 uses (c) "granted Petty's conjectured inequality for bodies of revolution \[conditional\]".
- Line 198 lists "the bounds of Remark 6.5" as Known. The record classified Remark 2.4 as "KNOWN (combination)" (hostile table, line 488) because it counted Mielke-Sulz as known; version 2 no longer does.

**Checked and correct in Remark 6.5.**
- (a): ∫h_K = ∫f = S(K), since ∫|⟨u,v⟩| dv = 2π. With Minkowski's inequality this gives ⟨f⟩ ≥ 1.
- (b): the constant in (∫f^{3/4})⁴ ≤ 3⁴κ₃²|K|² gives equality for the ball, and dividing by (4π)⁴ gives ⟨f^{3/4}⟩ ≤ (|K|/κ₃)^{1/2}. Also P(K) = π³/|K| when ΠK = πK, and P(B³) = 3π²/4.

### 1.4 The sentence after Theorem 6.17 (F3)

**What is wrong.**
- Theorem 6.17 concerns the one-variable density ψ, possibly signed, of a zonoid of revolution, satisfying (E′).
- The next sentence drops the revolution hypothesis: "if K = Z(g) solves ΠK = 2π²K and g is the restriction to S² of a polynomial". For a general polynomial g this is not proved anywhere in the paper; it would be a new case of the problem.

**Why the corrected sentence follows from the theorem.**
- Let K be a zonoid of revolution. A zonal polynomial restricted to S² is a polynomial in v₃, because v₁² + v₂² = 1 − v₃². It is even, because generating measures are even. So g = ψ(v₃²) with ψ a polynomial.
- ΠK = 2π²K is equivalent to (E′) by Theorem 6.7.
- The right connective is "In particular", not "Equivalently", because the theorem also covers signed ψ.

**The proof of Theorem 6.17 is correct.** b_k = (2/π)B(k + 1/2, 3/2) = C_k/4^k, which equals 1, 1/4, 1/8 for k = 0, 1, 2, and the degree count compares 2n + 1 with n + 1.

### 1.5 The Jacobian at the ball (F4)

**Derivation.**
- At ψ ≡ 1, U[1] = W[1] = 1, so the derivative of ψ ↦ ψ(1−·) − UW is J = R − A, with Rφ(s) = φ(1−s) and A = U + W.
- By (`eq:UW`), A[t^k] = (2k+2)b_k s^k = 2|P₂ₖ(0)| s^k, and R[t^k] = (1−s)^k = (−1)^k s^k + (lower terms).
- So J is upper triangular in the basis 1, s, s², …, with diagonal (−1)^k − 2|P₂ₖ(0)| = (−1)^k(1 − 2P₂ₖ(0)). For k = 0, 1, 2, … this gives −1, −2, 1/4, −13/8, 29/64, −191/128, ….

**What the paper says, and what is right.**
- The paper's values 1 − 2P₂ₖ(0) are the eigenvalues of RJ = I − π⁻¹𝓕. The paper itself describes J as "the reflection composed with I − π⁻¹𝓕", and composing with the reflection changes the sign of the eigenvalues for odd k.
- The modulus claim (at least 1/4, attained at degree 4) and the invertibility are unaffected.

**Numerical confirmation** (`check_jacobian.py`, using the blind reconstruction's operators):
- the eigenvalues of J equal (−1)^k(1 − 2P₂ₖ(0)) to within 3.6×10⁻¹¹ (N = 24) to 2.6×10⁻⁷ (N = 96);
- those of PJ, where P is the reflection on the nodes, equal 1 − 2P₂ₖ(0) to within 10⁻¹³;
- the paper's list is at distance 1.1–1.2 from the spectrum of J.

**Origin.** The record (`blind_reconstruction_B.md`, lines 459–461) says only "smallest |eigenvalue| = 0.25 and condition number 15.7", which is correct. The formula entered in the version-2 write-up.

**The condition number depends on N.** It is 15.49, 15.62, 15.74, 15.84, 16.00 and 16.22 for N = 24, 32, 40, 48, 64 and 96. The value 15.7 is the one at N = 40; it is not in any stored output.

### 1.6 Other version-2 mathematics checked (correct)

- **Lemma 6.2.**
  - The derivative of the hemisphere integral.
  - D²H(x) = 2|x|⁻¹∫_{x^⊥} g v⊗v.
  - The trace identity (Δ + 2)h = 2𝓕g.
- **Theorem 6.4.**
  - The νᵢ are probability measures, since ∫_{u^⊥}⟨v,e⟩² dλ = π.
  - Jensen's inequality and the AM–GM step.
  - Integration gives ∫log f ≥ 2∫log f, since ∫𝓕φ = 2π∫φ.
  - The equality case, and the normalization (π/c)K.
- **Proposition 4.13, the rest.** I checked the identity and the two inequalities against the blind reconstruction's identity. Within the proof, only β > 0 is new (‡).
- **§8.** The identity ∫₀¹ log ψ · t^{−1/2} dt = (2π)⁻¹∫_{S²} log f follows from ∫_{S²} φ(v₃²) = 2π∫₀¹ φ(t) t^{−1/2} dt. Lemma S, Lemma S\* and Lemma M are stated as open.

## 2. Numerics

### 2.1 Reruns (nothing skipped)

**Setup.**
- The driver is `code_audit1_v2/rerun_v2.sh`.
- There are three queues, each in its own copy of the code (`/tmp/pbfp_aud1v2/run{A,B,V1}/code`).
- Every process ran single-threaded under `nice -n 10` and `timeout 900`, with at most two processes at a time.

**Queues.**
- Queue A: the 21 runs of `code/` from the second write-up, the hostile audit and `writer_checks_v2.py`. The longest was `jensen_pair.py`, 55 s.
- Queue B: the 20 runs of the blind reconstruction's scripts. The longest was `r8_search.py 48 3000 1`, 107 s.
- Queue V1: the 14 version-1 scripts. The longest was `R7_two_step_long.py`, 90 s.
- Every run returned 0.

**Comparison with the stored files** (`compare_outputs.py`):
- Byte-identical: every output not listed below.
- Only timing lines or the path in a warning message differ: `newton_search_n40.json` (its `seconds` field), the `r8_search*.txt` files, and three of the four `r8_positive_lm*.txt` files.
- `signed_solution.json`: the largest absolute difference is 1.6×10⁻¹⁵.
- `r8_refine_N32_seed0.txt`, the reason for F8:
  - ψ(0) differs by 1.0×10⁻¹³;
  - ψ(1) − ψ(0)² by up to 8.0×10⁻¹³;
  - jet1 by 6×10⁻⁸;
  - jet2 by 1.4×10⁻³ (3.0×10⁻³ against 1.6×10⁻³ for S₃).
- `jensen_pair.json` is not reproduced (the optimizer takes a different path), as §9 says; no number from it is used.

The other statements of §9 are accurate: none skipped, the longest run about two minutes, about seven minutes in all, and four one-line path edits.

### 2.2 Quoted numbers checked

All numbers in Tables 1–2 and §§7.4–7.5 reproduce from the stored outputs and the reruns, except those in F4–F8. In particular:

- **ψ(0) digits.**
  - S₁ is stable to 24 digits from N = 96 to N = 160, and S₂ from N = 64 (`r8_highprec.txt`).
  - S₄ is stable to 13 digits between N = 256 and N = 320.
  - S₃: see F7.
- **Other Table 2 entries.** The zeros, the minima and their locations (0.5201, 0.1835, 0.9872), the integrals, ρ (including 2.26–2.39 for S₂) and σ_min.
- **Identities.**
  - ψ(1) = ψ(0)² holds to at most 4×10⁻¹⁴.
  - The jet identities hold to 8×10⁻¹⁸, 2×10⁻²¹ and 2×10⁻⁸ (`r8_hp_jets.txt`).
- **Residuals.**
  - The 40-digit residuals are 1.3×10⁻²⁸ and 3.7×10⁻³¹.
  - The trapezoidal residuals are 4.0×10⁻¹², 2.5×10⁻¹³, 2.1×10⁻¹¹ and 2.3×10⁻⁹, at most 3×10⁻¹⁴ in relative terms (`writer_checks_v2.json`).
- **Spectrum.** The agreements 10⁻¹², 10⁻⁶ and 10⁻¹⁵ (degrees up to 20).
- **Corrected values.** The second write-up's values listed as corrected in line 978.
- **The Jensen-pair example.**
  - The margins 4.134 and 4705, at 46000 points.
  - The oscillation 26.86.
  - The negative residual −5.86×10⁻¹⁰ at t = 0.99979.
- **Table 1 counts.** All rows other than those of F5 and F6, from `newton_search_n40.json`, `positive_search.json`, the hostile audit's `*_independent.json`, and the blind reconstruction's `r8_search*.txt` and `r8_positive_lm*.txt`.
- **§7.5** (Lemma M) **and the jets.**

### 2.3 Independent checks (my code, `code_audit1_v2/`)

**(i) An independent solver for (E)** (`indep_E_solver.py`).
- The discretization differs from all three passes:
  - collocation at Gauss–Legendre nodes, with Legendre interpolation;
  - double-exponential quadrature in x for W and U, with the endpoint singularities in complementary form;
  - Newton's method from perturbed interpolants of the stored solutions;
  - off-grid residuals by adaptive quadrature with algebraic endpoint weights.
- Results:

| | ψ(0), this check | ψ(0), Table 2 | zeros | ∫ψ | min (at t) |
|---|---|---|---|---|---|
| S₁ (N = 64) | 5.0700347870332 | 5.070034787029295… | 0.12940693, 0.7933869 | 0.8410462815 | −0.8231288127 (0.520085) |
| S₂ (N = 64) | −1.5250987174922 | −1.525098717491594… | 0.4467721 | 0.6282242437 | −1.9040458211 (0.183482) |
| S₃ (N = 96–160) | −10.988483295182 to −10.988483295500 | −10.98848329505889… | 0.02394774, 0.42022968, 0.96079748 | 0.7555467930 | at t = 0 |
| S₄ (N = 256–320) | 28.5801478719 to 28.5801479237 | 28.5801478930871 | 0.00399754, 0.09912128, 0.83258036, 0.99322355 | 0.7980872140 | −14.3227918 (0.987247) |

- ψ(0) agrees to about 10⁻¹² relative for S₁ and S₂, to 4×10⁻¹¹ for S₃ and to 2×10⁻⁹ for S₄. This is consistent with their small σ_min in this discretization (2.5×10⁻³ and 4×10⁻⁴).
- For all four, W keeps the sign of ψ(0) on [0,1], and U changes sign exactly at 1 − tᵢ (for S₁ at 0.206613 and 0.870593; for S₂ at 0.553228).
- The Table 2 entries for ∫ψ, the zeros and the minima agree to all printed digits.

**(ii) Residuals of the stored solutions with a different quadrature** (`indep_stored_residuals.py`).
- (E): maximal residuals 3.9×10⁻¹², 2.3×10⁻¹³, 2.1×10⁻¹¹ and 1.5×10⁻⁹. Relative to max|ψ|², these are 5.9×10⁻¹⁵, 2.4×10⁻¹⁴, 1.4×10⁻¹⁵ and 2.2×10⁻¹⁵.
- (E′): maximal residuals 1.4×10⁻¹³, 1.2×10⁻¹³, 2.1×10⁻¹³ and 2.2×10⁻¹¹; at most 1.3×10⁻¹⁴ in relative terms.
- These are consistent with the paper's trapezoidal values.

**(iii) The Jacobian at ψ ≡ 1** (`check_jacobian.py`): see §1.5.

**(iv) The "spurious" solutions** (`check_spurious_n40.py`, `check_spurious_is_S4.py`, `check_deflation_n48.py`): see §2.4.

### 2.4 Two of the second write-up's three "spurious" solutions are an under-resolved S₄ (F5)

**The Newton search** (`newton_search.py 40 200`).
- Starts 10 and 138 converge at n = 40 to the same function, with ψ(0) = 27.461416 and ψ(1) = 729.816. So ψ(1) = ψ(0)² fails by 3%.
- Re-solved at n = 80: ψ(0) = 28.574715 and ψ(1) = 815.728.
- The stored value `diff_n_2n` = 85.912 is max|ψ₈₀ − ψ₄₀| over 401 points (line 106 of the script). It is attained at t = 1, where 815.728 − 729.816 = 85.91. ψ(0) changes by only 1.11.
- The paper's "ψ(0) changes by 86" comes from the hostile audit's reading of that field (`audit_hostile_B.md`, lines 180 and 191).

**Continuation with the same discretization class.**

| n | ψ(0) |
|---|---|
| 160 | 28.5801452 |
| 240 | 28.58014794 |
| 320 | 28.58014797 |

- At n = 320 the zeros are 0.003998, 0.099121, 0.832580 and 0.993224, the minimum is −14.3228 at t = 0.9872, ∫ψ = 0.79808721, and the Chebyshev tail is 3×10⁻¹³.
- This is S₄ of Table 2.

**The deflated search** (`signed_solution.py`, part (2)).
- It runs at n = 48: see line 111 of the script, and `"deflation": {"n": 48, ...}` in the JSON.
- Its four solutions are S₂ (start 1), S₃ (start 11), one with ψ(0) = 28.324 (start 87) and one with ψ(0) = −82.20 (start 185).
- Start 87, continued, gives S₄ (ψ(0) = 28.57863, 28.5801452, 28.58014794, 28.58014797 and 28.58014782 at n = 96, 160, 240, 320 and 400).
- Start 185 is spurious: Newton fails at n = 96, 160 and 240, and ψ(0) runs to −186, −333 and −523 with ever more zeros.

**Conclusion.** Both searches of the second write-up reached S₄ without resolving it, and so did the blind reconstruction's interrupted oscillatory search at N = 64 (`blind_reconstruction_B.md`, line 507; `r8_search_osc_N64_seed21.txt`, start 45: ψ(0) = 28.566). Only the blind reconstruction resolved S₄ (N = 96, refined to 320), as the paper says.

## 3. Claims versus the record, and the labels

**Status of the problem.**
- The paper follows the second-pass verdict of `AUDIT.md`: the problem is not solved, and the abstract, §1 and §8 say so.
- Lemma S, Lemma S\* (marked \[open\]) and Lemma M (type (𝒫ₙ) only) are stated as open in §8.
- The configurations (𝒞ₙ) are excluded by Theorem 4.10, which both passes verified.

**Line 196** ("Both passes verified: …") matches the second-pass verdict and the two reports.

**Line 198** (novelty) matches the hostile audit's §6.2 table, except Remark 6.5 (F2).

**‡ (five items: lines 465, 496, 573, 823 and 978).** All are correct (§1.2, §2.3), and the record confirms that neither pass checked them.

**† (thirteen items).**

| line | item | origin in the record | status |
|---|---|---|---|
| 543 | proof of Theorem 4.10 | the blind reconstruction | matches |
| 586 | identity of Proposition 4.13 | the blind reconstruction | matches |
| 673 | Proposition 6.1 | one pass | matches |
| 722 | Remark 6.5(c) | second write-up and hostile H15 | F1 replaces the argument |
| 772 | Proposition 6.8(c) | one pass | matches |
| 782 | Lemma 6.9 | supplied by the hostile audit | matches |
| 809 | Remark 6.12 | one pass | matches |
| 840 | remark after Theorem 6.15 | one pass | matches |
| 898 | saddle | one pass | matches |
| 900 | dynamics | one pass | matches |
| 906 | pointwise inequalities | one pass | matches |
| 961 | S₄ | the blind reconstruction | resolved by it only; see F5 |
| 980 | example | the hostile audit | matches |

**Other labels.**
- \[numerical\] is on every numerical statement of §6.9 and §§7.4–7.5.
- \[conditional\] is on Remark 6.5(b), the dynamics paragraph of §6.9 and the remark in §8.
- \[open\] is used as stated in line 192.

**`NOTE.md` §7** is consistent with §1 of the paper.

**Dependence on the 2026 preprints.** No result depends on them. Their uses are:
- attributions (lines 740 and 772: the radii and the representation (16) are in MS26, "known in substance");
- the conditional bound in Remark 6.5(b);
- the conditional remark in §8.

The only hidden dependence is the gap in Remark 6.5(c), which F1 removes.

**`STATUS.md`** is consistent with `main.tex`, but it repeats two errors: "differs ≤ 10⁻¹³" for `r8_refine_N32_seed0.txt` (F8), and "SZ17 remark located (after their Thm 1.3)" (S1). I checked each of its "Items for the paper auditors" (§§1–4 of this report).

**Version-1 fixes.** All six of audit 1 and all eight of audit 2 are present. Examples: "nonzero zonoid"; the matroid credit on line 190; "do not cover Π itself" (OMS21); Basterfield–Kelly on line 346; the Sar15 dimensions; the timing-line exception.

## 4. Literature

- **GW92** (J. Differential Geom. 35 (1992), 675–688).
  - Proposition 2.1 is the identity DT = R, "which, in case d = 3, was observed by Blaschke".
  - The paper's "The trace identity is due to Goodey and Weil" omits this credit (F9). The bibliographic data are correct.
- **Schneider, P(ΠK) ≤ P(K)**, with equality if and only if Π²K is homothetic to K (\[Sch14, pp. 570–571\], line 97; unchanged from version 1).
  - Correct. SZ17 §1 cite the same page ("[Sc2, pp 570]"), Ivaki cites "[19, p. 570]", and Gardner cites pp. 570–1.
- **Iva18** (line 102). Quoted exactly. It is the Theorem in §1 (n ≥ 3; Π²K = cK; h_K ∈ C²; ‖h_{φK} − 1‖_{C²} ≤ ε; an origin-centred ellipsoid), and it is proved as the "in particular" clause of Theorem 4.3.
- **SZ17.**
  - §2 recalls Weil's result that the curvature function of ΠK is proportional to 𝒬(f_K), whose kernel is det². So "as recalled in \[SZ17, §2\]" (line 703) is correct.
  - The point quoted in Remark 6.14 ("the fact that K is close to B₂ᵈ does not guarantee that f_K is close to f_{B₂ᵈ}") is in the unnumbered paragraph after the proof of Theorem 1.3. Remark 1.4, the remark after Theorem 1.3, is about zonoids and centroid bodies (S1).
- **MS26** (arXiv:2609.13517, 11 September 2026, single author).
  - It proves the conjecture for convex bodies of revolution in ℝⁿ, n ≥ 3, including the equality cases.
  - Its (16) is the fractional-integral representation z^{(n−1)/2}α_g(√z) = C_n∫₀^z(z−u)^{(n−2)/2}u^{−1/2}g((1−u)^{(n−1)/2}) du, which supports line 772.
  - α_g(t) and α_g(t) + tα_g′(t) are the transverse and axial eigenvalues of M_H(g), which supports lines 740 and 772. With t² = s, they correspond to W and W + 2sW′.
- **CFLXX26.**
  - The title, the authors and the date (7 August 2026) are correct.
  - MathSciDoc 2608.23001 and the version DOI 10.5281/zenodo.21828435 (concept DOI …434) are correct.
  - The main theorem is P(K) ≥ 3π²/4 for every convex body in ℝ³, with equality exactly for ellipsoids.
- **Gar26** (Version 3.0, 14 September 2026).
  - It reports CFLXX26 under Problem 9.1 (line 106 is correct).
  - Its report on Problem 4.4 lists SZ17, two papers of Ivaki and Ortega-Moreno–Schuster, and Saroglou's inclusions, which it says "do not bear directly". So "lists only the local results" (line 97) is correct.
- **The d ≥ 4 preprint.** The title and the date (24 September 2026) match a public preprint. The paper cites it by title and date only and says it "claims" the result; this is neutral, and no author is named.
- **Neutral wording.** Line 106 adds "2026 preprints which, as far as we know, have not been refereed; no result of this paper depends on them", but it still says "proved" for two of them and "claims" for the third (F10). Line 991 says "the result of Mielke-Sulz … identifies the minimizers".
- **SKM93, §3.1** (Hardy–Littlewood theorem for fractional integrals of Hölder functions). The locator is correct at section level (S2).
- **MSY25, Appendix A.** It is a regularity bootstrap for I²K = cK (Sobolev gain of the spherical Radon transform, with H^s ∩ L^∞ an algebra). "The technique is analogous" (line 809) is correct.
- **FBF15.** The bibliographic data are correct.

## 5. Build and formalities

- **Fresh build** in `/tmp/pbfp_aud1v2/build`, with four passes of `pdflatex -interaction=nonstopmode -halt-on-error`, each returning 0.
  - 28 pages.
  - 0 errors and 0 warnings: no undefined references or citations, and no multiply defined labels.
  - 0 overfull boxes, and 7 underfull boxes, all in the §9 file list (S5).
  - No "??" in the text.
- **Comparison with the working-tree PDF.** The fresh PDF (md5 `13518c55…`) differs from the working-tree PDF (md5 `271f9130…`) only in metadata; their text extractions are identical.
- **Author line** (line 64): `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`. `pdfauthor` (line 6) and the Author field of the PDF are exactly "Curated by Paata Ivanisvili".
- **Acknowledgment** (line 1044): exactly the sentence the brief requires.
- **No other names.** There are no other company, AI-product or tool names, no e-mail addresses (no "@" in `main.tex`), and no affiliations, `\address` or `\thanks`.
- **Build with the fixes applied.** With all fixes (either variant of F5), the paper still builds with 28 pages, 0 warnings, 0 overfull boxes and the same 7 underfull boxes (`fixes_v2.py apply`, then four passes).

## Required fixes

Each Old string occurs exactly once in `main.tex`, on the line given. `code_audit1_v2/fixes_v2.py check` verifies this, and the strings below are copied from that file.

### F1. Line 722, Remark 6.5(c): close the gap without the conditional input

The step "F(3/4) = 0, so equality holds in the affine isoperimetric inequality" needs |K| ≤ |B³| (§1.3). The convexity argument needs nothing beyond the stated hypotheses. The label becomes ‡ because the argument is new; alternatively, keep the old argument and mark (c) \[conditional\].

Old (line 722):
```latex
then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)$, so $F(\frac34)=0$, equality holds in the affine isoperimetric inequality, $K$ is an ellipsoid, and the only ellipsoid with $\Pi E=\pi E$ is $B^3$. \onepass
```
New:
```latex
then convexity gives $0\le F(\alpha_0)\le\frac43\alpha_0F(\frac34)\le0$, so the convex function $F$ vanishes at $0$, $\alpha_0$ and $\frac34$, hence on $[0,\frac34]$; thus $F'(0)=0$, and $K=B^3$ by Theorem~\ref{thm:jensen}. \newinpaper
```

### F2. Lines 722 and 198: where the conditional bound of Remark 6.5(b) is used, and how it is classified

(a) Old (line 722):
```latex
Granted it, $\langle f^{3/4}\rangle\le1$ \conditional; nothing else in this paper uses it.
```
New:
```latex
Granted it, $\langle f^{3/4}\rangle\le1$ \conditional; this bound is used only as the hypothesis $F(\frac34)\le0$ in (c) and in the conditional remark after Lemma~S$^*$ in \S\ref{sec:open}.
```

(b) Old (line 198):
```latex
and the bounds of Remark~\ref{rem:moments}, which combine Minkowski's inequality, the affine isoperimetric inequality and \cite{MS26} or \cite{CFLXX26}.
```
New:
```latex
and the bounds of Remark~\ref{rem:moments}(a),(b), which combine Minkowski's inequality and the affine isoperimetric inequality; the bound $\langle f^{3/4}\rangle\le1$ in (b) is conditional on the unrefereed preprints \cite{MS26,CFLXX26}, and (c) is elementary.
```

### F3. Line 856: the sentence after Theorem 6.17 needs the hypothesis of revolution

Old (line 856):
```latex
Equivalently, if $K=Z(g)$ solves $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.
```
New:
```latex
In particular, if $K=Z(g)$ is a zonoid of revolution about $\R e_3$ with $\Pi K=2\pi^2K$ and $g$ is the restriction to $\Sp$ of a polynomial, then $K=2\pi B^3$.
```

### F4. Line 936: the eigenvalues of the Jacobian at ψ ≡ 1, and the resolution of the condition number

See §1.5. The values with N come from `code_audit1_v2/check_jacobian.py`. If the coordinator prefers not to add that script to `code/`, the condition-number clause can be dropped instead.

Old (line 936):
```latex
is invertible, with eigenvalues $1-2P_{2k}(0)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian has condition number $15.7$.
```
New:
```latex
is invertible, with eigenvalues $(-1)^k\big(1-2P_{2k}(0)\big)$ of modulus at least $\frac14$ (degree $4$); the discrete Jacobian of the blind reconstruction has condition number $15.7$ at $N=40$ ($15.5$ to $16.2$ for $24\le N\le96$).
```

### F5. Lines 948–949 (and 961 in variant A): the "spurious" solutions of the second write-up

See §2.4. In both variants, "changes by 86" is replaced by the actual values of ψ(0), and n = 40 by n = 48 in the deflated row. The coordinator chooses between them:
- **Variant A** identifies the solutions as an under-resolved S₄. This rests on my continuation scripts, which would then go into `code/`, with §9 updated.
- **Variant B** uses neutral wording and needs no new code.

**Variant A.**

Old (line 948):
```latex
&&& $2$ to a spurious solution ($\psi(0)$ changes by $86$ under $n\mapsto2n$)\\
```
New:
```latex
&&& $2$ to an under-resolved $S_4$ ($\psi(0)=27.46$; $28.57$ at $n=80$)\\
```
Old (line 949):
```latex
second write-up, deflated Newton & $n=40$ & $400$ & $S_2$, $S_3$, and $2$ spurious solutions\\
```
New:
```latex
second write-up, deflated Newton & $n=48$ & $400$ & $S_2$, $S_3$, under-resolved $S_4$, $1$ spurious\\
```
Old (line 961):
```latex
The first three were found by all three passes, and $S_4$ by the blind reconstruction only \onepass.
```
New:
```latex
The first three were found by all three passes. $S_4$ was resolved by the blind reconstruction only \onepass; searches of the second write-up reached it without resolving it (Table~\ref{tab:searches}), as did an interrupted oscillatory search of the blind reconstruction at $N=64$.
```

**Variant B** (line 961 unchanged).

Old (line 948):
```latex
&&& $2$ to a spurious solution ($\psi(0)$ changes by $86$ under $n\mapsto2n$)\\
```
New:
```latex
&&& $2$ to one unresolved solution ($\psi(0)=27.46$; $28.57$ at $n=80$)\\
```
Old (line 949):
```latex
second write-up, deflated Newton & $n=40$ & $400$ & $S_2$, $S_3$, and $2$ spurious solutions\\
```
New:
```latex
second write-up, deflated Newton & $n=48$ & $400$ & $S_2$, $S_3$, $2$ unresolved solutions\\
```

### F6. Lines 955–956: two bounds in Table 1 are rounded the wrong way

The minima over the failed runs are 0.468596 (undeflated runs) and 0.438944 (deflated runs). They come from the `finals` arrays in `code/r8_positive_lm_*.npz`; the `.txt` files print them as 0.469 and 0.439.

Old (line 955):
```latex
the rest stall at $\ge0.47$\\
```
New:
```latex
the rest stall at $\ge0.46$\\
```
Old (line 956):
```latex
none converges; none closer than $0.44$\\
```
New:
```latex
none converges; none closer than $0.43$\\
```

### F7. Line 972: ψ(0) of S₃ is printed with two unconverged digits

`r8_highprec.txt` gives −10.98848329505889833097627 at N = 128 and −10.9884832950588983309497 at N = 160. These agree to 20 significant digits; at 22 digits they round to …33098 and …33095.

Old (line 972):
```latex
$S_3$ & $-10.98848329505889833098$
```
New:
```latex
$S_3$ & $-10.988483295058898331$
```

### F8. Line 1019: the rerun differences in `r8_refine_N32_seed0.txt`

See §2.1. `STATUS.md` repeats the same statement.

Old (line 1019):
```latex
differences of at most $10^{-13}$ in double-precision diagnostics of \texttt{signed\_solution.json} and \texttt{r8\_refine\_N32\_seed0.txt},
```
New:
```latex
differences of at most $10^{-13}$ in \texttt{signed\_solution.json} and in the values of $\psi(0)$ in \texttt{r8\_refine\_N32\_seed0.txt}, whose round-off-dominated diagnostics $\psi(1)-\psi(0)^2$ and jet residuals at $N=256$ differ by up to $8\times10^{-13}$ and $1.4\times10^{-3}$ and are not used,
```

### F9. Line 689: the credit for the trace identity

Old (line 689):
```latex
The trace identity is due to Goodey and Weil \cite{GW92}, and the lemma is known in substance; see also \cite{Wei76}.
```
New:
```latex
The trace identity is \cite[Proposition~2.1]{GW92}, where Goodey and Weil note that for $d=3$ it was observed by Blaschke; the lemma is known in substance; see also \cite{Wei76}.
```

### F10. Lines 106 and 991: neutral wording for the unrefereed preprints

Old (line 106):
```latex
Mielke-Sulz \cite{MS26} proved Petty's conjecture, with its equality cases, for bodies of revolution, and Chen, Feng, Li, Xi and Xu \cite{CFLXX26} proved it for $d=3$
```
New:
```latex
Mielke-Sulz \cite{MS26} gives a proof of Petty's conjecture, with its equality cases, for bodies of revolution, and Chen, Feng, Li, Xi and Xu \cite{CFLXX26} give one for $d=3$
```
Old (line 991):
```latex
The result of Mielke-Sulz \cite{MS26} identifies the minimizers of $P$ among bodies of revolution but does not settle Lemma~S
```
New:
```latex
The main theorem of the preprint \cite{MS26} concerns the minimizers of $P$ among bodies of revolution and does not settle Lemma~S
```

## Suggestions

- **S1 (line 823), the SZ17 locator.** Replace `in the remark after Theorem~1.3 of \cite{SZ17}` by `in the paragraph after the proof of Theorem~1.3 of \cite{SZ17}`. Remark 1.4 there is about zonoids and centroid bodies. Correct `STATUS.md` (H10 row) to match.
- **S2 (line 797), the SKM93 locator.** Optionally add to `\cite[\S3.1]{SKM93}` the theorem number of the Hardy–Littlewood theorem within §3.1. The section-level locator is already correct.
- **S3 (line 980), the Jensen-pair residuals.** Inequality (ii) also has a negative relative residual, −3.1×10⁻¹⁵, at t = 0.9999999. A possible wording: "the only negative residuals, $-5.9\times10^{-10}$ in (i) and $-3.1\times10^{-15}$ relative in (ii), both near $t=1$, are interpolation and rounding errors".
- **S4 (Table 1), the N = 64 run.** Optionally add the blind reconstruction's interrupted oscillatory run at N = 64 (46 starts; start 45 gave an under-resolved S₄). It is already listed in §9 and was rerun.
- **S5 (§9), underfull boxes.** The 7 underfull boxes in the file list are cosmetic; a `\raggedright` list would remove them.
- **S6 (`STATUS.md`).** When the fixes are applied, also update the rows of the code table that repeat F8, and the H3 row, which quotes "changes by 86" (F5).

## Decisions for the coordinator

1. **F1.** Adopt the convexity argument, which makes (c) unconditional (recommended), or keep the old argument and mark (c) \[conditional\]. Also decide the label: my New text uses ‡, because the argument is new.
2. **F5.** Choose variant A, which identifies S₄ and needs my continuation scripts in `code/` with §9 updated, or variant B, which uses neutral wording and needs no new code.
3. **F4.** Keep the condition number with its N (the source would be my `check_jacobian.py`), or drop the clause.
4. **F9 and F10.** These are an attribution and wording. I list them as required because the brief asks for exact attributions and neutral wording, but they change no claim.

## Files in `code_audit1_v2/`

- `rerun_v2.sh`: the rerun driver (queues A, B and V1).
- `compare_outputs.py`: compares the regenerated outputs with `code/`.
- `indep_E_solver.py` (`.json`, `.out`): the independent solver for (E) (§2.3(i)).
- `indep_stored_residuals.py` (`.json`, `.out`): residuals of (E) and (E′) for the stored S₁–S₄ with a different quadrature (§2.3(ii)).
- `check_jacobian.py` (`.out`): the spectrum and the condition number of the Jacobian at ψ ≡ 1 (§1.5).
- `check_spurious_n40.py` (`.out`): the n = 40 "spurious" solution at n and at 2n (§2.4).
- `check_spurious_is_S4.py` (`.json`, `.out`): its continuation to n = 320 (§2.4).
- `check_deflation_n48.py` (`.json`, `.out`): the two unidentified solutions of the n = 48 deflated search (§2.4).
- `fixes_v2.py`: the Old/New pairs of F1–F10; `check` verifies uniqueness, and `apply` writes a patched copy outside the paper folder.
