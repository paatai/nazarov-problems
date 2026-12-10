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

- **Fresh build** in `/tmp/pbfp_aud1v2/build`, with four passes of the LaTeX engine with `-interaction=nonstopmode -halt-on-error`, each returning 0.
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

## Confirmation round (version 2, revision 1)

**Verdict: PASS.**

Revision 1 applies every one of my required fixes F1–F10, verbatim or in a correct merged edit. The other audit's fixes and the merged edits introduce no new error, every changed number reproduces, and the build and the formalities are clean.

Two quoted statements have no source in `code/`:
- the value "28.57 at n = 80" in Table 1;
- the claim at line 978 that only 11 digits of ψ(0) for S₄ are reliable.

Both are correct, and both are reproducible from files committed in the repository, so neither meets the FAIL criterion. But the paper gives no source for either, and §9 suggests that none exists. R1 and R2 below close this with Old/New text or files to copy; no new mathematics and no new code are involved. The first is my own error: my F5 variant B text quoted a number that only my script produces, although I offered variant B as needing no new code.

### C.0 Objects checked

- **md5s.** All three match the brief, at the start and at the end of this round.
  - `main.tex`: `1da317262eed20984af1016e97b22659`, 1108 lines, identical to commit `deec54b7`.
  - Working-tree `main.pdf`: `a0ae18d31ab6c0b9380e22bcb23852f0`, 28 pages.
  - `STATUS.md`: `2f9104c41311ceb12966a9accbbccef1`.
- **Comparison with `git show f932f7f7:…/main.tex`.** Both files have 1108 lines. They differ exactly in lines 70, 106, 187, 198, 689, 722, 740, 772, 823, 856, 936, 948, 949, 955, 956, 964, 970–973, 978, 980, 991, 1019, 1020 and 1041, as `STATUS.md` says.
- **Read:** the revision-1 section of `STATUS.md`, and `AUDIT_paper_2_v2.md` in full.
- **As before:** no git writes. I edited only this report and `code_audit1_v2/`, where `fixes_v2r1.py` is new.

### C.1 My required fixes

| fix | line | in revision 1 | check |
|---|---|---|---|
| F1 | 722 | verbatim; ‡ as ruled | correct (§1.3) |
| F2(a) | 722 | verbatim | correct |
| F2(b) | 198 | merged with audit 2's F4: my text plus "and was written for this paper" | correct; optional wording in C1 |
| F3 | 856 | verbatim | correct |
| F4 | 936 | merged: my eigenvalues, audit 2's reason, the condition number dropped as ruled | correct (below) |
| F5 | 948, 949 | verbatim, variant B; line 961 unchanged, as variant B prescribes | wording correct; the n = 80 value needs a source (R1) |
| F6 | 955, 956 | verbatim | correct |
| F7 | 972 | verbatim | correct |
| F8 | 1019 | merged with audit 2's F11, plus "and the Chebyshev tails" | correct (below) |
| F9 | 689 | verbatim (identical to audit 2's F5) | correct |
| F10 | 106, 991 | verbatim | correct |

**Line 936, checked by hand.**
- Both factors of J = R(I − π⁻¹𝓕) preserve the polynomials of degree at most k.
- R[t^k] = (−1)^k t^k + lower terms.
- π⁻¹𝓕[t^k] = 2(k+1)b_k(1 − t)^k = 2|P₂ₖ(0)|(1 − t)^k, whose top coefficient is 2P₂ₖ(0).
- So the diagonal is (−1)^k(1 − 2P₂ₖ(0)), as the sentence says.
- Line 906 is consistent with this. There 𝒯 = (2π)⁻¹𝓕, so I − 2𝒯 = I − π⁻¹𝓕 involves no reflection, and its eigenvalues are indeed 1 − 2P₂ₖ(0).
- No mention of the condition number remains in the paper.

**Line 1019, checked against my rerun.** I compared my rerun of `r8_refine.py` on `r8_search_N32_seed0.npz` with the stored `r8_refine_N32_seed0.txt`, field by field.
- ψ(0) differs by at most one unit in the last printed digit (10⁻¹³), and the Chebyshev tails by at most 8×10⁻¹⁵.
- ψ(1) − ψ(0)² differs by up to 8×10⁻¹³, jet1 by up to 6×10⁻⁸ and jet2 by up to 1.4×10⁻³.
- The roots, minima, residuals and σ_min are identical.
- "are not used" is accurate:
  - the relative error 4×10⁻¹⁴ for ψ(1) = ψ(0)² in §7.4 comes from `writer_checks_v2.json`, computed from the stored solutions (9.8×10⁻¹⁵, 4.4×10⁻¹⁵, 2.9×10⁻¹⁴, 3.7×10⁻¹⁴);
  - the jet identities come from `r8_hp_jets.txt`.

### C.2 The other audit's fixes and the merged edits

All are applied and correct, and none introduces an error.
- **Abstract** (audit 2's F1, F2, S1, S2). Read as a whole, it is accurate.
  - "so positivity is essential" concerns the uniqueness of ψ ≡ 1 for the scalar equation, which the sign-changing solutions do show (as line 1002 also says).
  - It does not conflict with line 978, which now says that positivity is "used in" Theorems E and F(b),(c).
- **Line 187** (audit 2's F3). Theorem E(ii) gives a positive C^∞ representative when ψ ∈ L^p, p > 2, so the parenthetical is right.
- **Line 198** (audit 2's F4). πU and πW are the eigenvalues of M_g (Proposition 6.6), and the radii are 2πU and 2πW, by ∇²h + hI = 2M_g (Lemma 6.2) and Theorem 6.7.
- **Table 2 and line 978** (audit 2's F9, option B, and F10). The value 28.580147893 is right (C.3, item 5), and so is "used in".
- **Lines 772 and 740** (audit 2's S3). Proposition 6.6 states eigenvalues of M_g, so line 740's "These eigenvalues are computed …" and line 772's "the quantities α_g and α_g + tα_g′" are right.
- **Lines 823, 980 and §9** (my S1, S3, S5, which are audit 2's S4, S5, S7). Correct. The `\raggedright` group removes all underfull boxes.
- **Markers.**
  - ‡ is now on six items (lines 465, 496, 573, 722, 823 and 978) and † on twelve. Their definitions (line 200) are unchanged.
  - §8 (line 1002) uses Remark 6.5(c) consistently: Petty's inequality is needed only for F(3/4) ≤ 0.
  - The other references to Remark 6.5 (lines 196 and 198) are consistent too.

### C.3 The writer's flagged points

1. **Remark 6.5(c) and line 198.** The ‡ argument is my F1 text, checked in §1.3. The phrase "(c) is elementary and was written for this paper" is right about the argument. But the statement of (c), and its first case, come from the second write-up (Remark 2.4 of the record). C1 makes this precise; it is optional.
2. **Line 936.** Correct (C.1).
3. **Table 2, σ_min.** Correct.
   - 0.014, 0.097 and 0.0024 are 1.37×10⁻², 9.73×10⁻² and 2.36×10⁻³ at N = 256 in `r8_refine_N32_seed0.txt`.
   - 0.00037 is 3.70×10⁻⁴ at N = 320 in `r8_refine_osc_N96_seed22.txt`.
   - My reruns of `r8_refine.py` reproduce both columns exactly, and the new caption describes them correctly.
4. **Table 1, "28.57 at n = 80".**
   - The value is correct: my script and the writer's rerun both give 28.574715.
   - It is reproducible from the repository: `code_audit1_v2/check_spurious_n40.py` is committed and runs in under a second against `code/newton_search.py`.
   - But no file in `code/` contains it, and §9 does not mention it. The row is labelled "second write-up", and nothing indicates that the value comes from this audit's script.
   - **Decision: not acceptable as it stands; see R1.** I prefer dropping the value. The word "unresolved" is already supported by `newton_search_n40.json`. For both starts:
     - max|ψ₂ₙ − ψₙ| = 85.9 (`diff_n_2n`);
     - the Chebyshev tail is 4.8 (`coef_tail`);
     - ψ(1)/ψ(0)² = 0.968 instead of 1.
5. **Line 978, "only the 11 digits shown … are reliable".**
   - The claim is correct. I reran the paper's own `code/r8_highprec.py`, unchanged, on the stored `code/r8_search_osc_N96_seed22_sol1_N320.npy`, one thread per run: N = 256 and 320 together took 196 s, and N = 384 took 221 s.
   - Both outputs are byte-identical to audit 2's committed `code_audit2_v2/S4_highprec_N256_N320.txt` and `S4_highprec_N384.txt`.
   - They give ψ(0) = 28.58014789312917 at N = 320 and at N = 384. The two values differ by 7×10⁻¹⁷, and the Chebyshev tail at N = 384 is 8.8×10⁻¹⁵.
   - So 28.580147893 is right, and the 12th digit of the double-precision value 28.5801478930871 is not.
   - But the paper gives no source, and §9 (line 1026) says that the 40-digit refinement covers S₁, S₂, S₃. Inside the paper the claim is therefore unsupported. The double-precision outputs in `code/` show only self-consistency (13 stable digits), not accuracy.
   - **Decision: not acceptable as it stands; see R2.** I prefer storing the two outputs in `code/`. They are outputs of an existing script on an existing input, so no new code is involved.
6. **§9, "and the Chebyshev tails".** Correct (C.1).
7. **Line 740.** Correct (C.2).
8. **The abstract.** Correct as a whole (C.2).

The two suggestions that were not applied, my S2 (the SKM93 theorem number) and my S4 (the N = 64 run in Table 1), were skipped for adequate reasons.

### C.4 Build and formalities

- **Fresh build** in `/tmp/pbfp_aud1v2/build_r1`: four passes of the LaTeX engine with `-interaction=nonstopmode -halt-on-error`, each returning 0.
  - 28 pages, 0 warnings, 0 overfull and 0 underfull boxes, no "??", all fonts embedded.
  - The text extraction is identical to that of the working-tree PDF; the two PDF files differ only in metadata.
- **Author.** Line 64 and `pdfauthor` (line 6) are exact. The PDF Author field is exactly "Curated by Paata Ivanisvili", and the Creator and Producer fields are empty.
- **Acknowledgment** (line 1044). It is exactly the sentence the brief requires, and it appears once in the PDF.
- **No other names.** There are no other company, AI-product or tool names; the only scan hit is the word "mathematical". There are no e-mail addresses (the only "@" are the `@{}` column specifications) and no affiliations.
- **With the remaining changes applied.** Three combinations of the options below (R1a+R2a+C1, R1b+R2a+C1, R1a+R2b+C1) each build in four passes with 28 pages, 0 warnings, 0 overfull and 0 underfull boxes.

### C.5 Remaining required changes (documentation only)

Each Old occurs exactly once in revision 1, on the line given; `code_audit1_v2/fixes_v2r1.py check` verifies this, and the strings below are copied from that file.

#### R1. Table 1, line 948: the value at n = 80

Choose one option.

**R1a (preferred).** It leaves `code/` unchanged, as the variant-B ruling intended.

Old (line 948):
```latex
&&& $2$ to one unresolved solution ($\psi(0)=27.46$; $28.57$ at $n=80$)\\
```
New:
```latex
&&& $2$ to one unresolved solution ($\psi(0)=27.46$)\\
```

**R1b (keep the value).** Leave line 948 as it is, and do the following.
1. Copy `code_audit1_v2/check_spurious_n40.py` to `code/check_spurious_n40.py`, changing its line 13 to `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`.
2. In `code/`, run `python3 -B check_spurious_n40.py > check_spurious_n40.txt`. It takes under a second and prints two lines (starts 10 and 138), each with `n=80 psi(0)=28.574715`. I tested exactly this in a copy of `code/`.
3. Add the §9 item below.

Old (line 1022):
```latex
the exact saddle coefficients and the numbers $b_k$.
```
New:
```latex
the exact saddle coefficients and the numbers $b_k$.
\item \texttt{check\_spurious\_n40.py}, output \texttt{check\_spurious\_n40.txt} (this paper). The two starts of the $n=40$ Newton search of \texttt{newton\_search.py} that reach the unresolved solution of Table~\ref{tab:searches}, re-solved at $n=80$.
```

#### R2. Line 978 and §9: the source of the 11 reliable digits of S₄

Choose one option.

**R2a (preferred).** First copy two files. They are the unchanged output of `python3 r8_highprec.py r8_search_osc_N96_seed22_sol1_N320.npy 256 320` and `python3 r8_highprec.py r8_search_osc_N96_seed22_sol1_N320.npy 384`, run in `code/`:
- `code_audit2_v2/S4_highprec_N256_N320.txt` → `code/r8_highprec_S4_N256_N320.txt`
- `code_audit2_v2/S4_highprec_N384.txt` → `code/r8_highprec_S4_N384.txt`

Then make two edits.

Old (line 978):
```latex
but only the $11$ digits shown in Table~\ref{tab:signed} are reliable.
```
New:
```latex
but a $40$-digit refinement of $S_4$ (\S\ref{sec:code}) shows that only the $11$ digits shown in Table~\ref{tab:signed} are reliable.
```
Old (line 1026):
```latex
the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients, and the jet identities to order $6$.
```
New:
```latex
the $40$-digit refinement of $S_1,S_2,S_3$ with their Chebyshev coefficients, and the jet identities to order $6$. For this paper \texttt{r8\_highprec.py} was also run on the stored solution $S_4$ (\texttt{r8\_search\_osc\_N96\_seed22\_sol1\_N320.npy}) at $N=256$, $320$ and $384$, with outputs \texttt{r8\_highprec\_S4\_N256\_N320.txt} and \texttt{r8\_highprec\_S4\_N384.txt} (about three and four minutes on one thread); it gives $\psi(0)=28.58014789312917$ at $N=320$ and $N=384$, so the double-precision value of $S_4$ is correct to $11$ digits.
```

**R2b (no files).** Drop the clause, so that Table 2 gives the 11 digits without comment. This option loses the information that the 12th digit of the stored double-precision value is wrong.

Old (line 978):
```latex
; in double precision $\psi(0)$ of $S_4$ is stable to $13$ digits between $N=256$ and $N=320$, but only the $11$ digits shown in Table~\ref{tab:signed} are reliable.
```
New:
```latex
.
```

#### C1 (optional). Line 198: what was written for this paper

Old (line 198):
```latex
and (c) is elementary and was written for this paper.
```
New:
```latex
and (c) is elementary; its present argument was written for this paper.
```

If R1b or R2a is chosen, `STATUS.md` should no longer say that `code/` is unchanged. The new §9 text is already part of R1b and R2a.

### C.6 For the coordinator to decide

1. R1a (drop the n = 80 value) or R1b (copy my script into `code/` and cite it).
2. R2a (copy the two 40-digit outputs into `code/` and cite them) or R2b (drop the reliability clause).
3. Whether to apply C1.

### C.7 Files of this round

- `code_audit1_v2/fixes_v2r1.py`: the Old/New pairs of R1, R2 and C1, with `check` and `apply` as in `fixes_v2.py`.
- Scratch in `/tmp/pbfp_aud1v2/`: `runC` (the S₄ 40-digit reruns), `runD` (the R1b test), `build_r1` (the fresh build) and `fixR1_*` (the patched builds). The S₄ outputs are byte-identical to audit 2's committed files, so I do not duplicate them here.

## Confirmation round (version 2, revision 2)

**Verdict: PASS.**

Revision 2 makes exactly the announced changes and nothing else. The two statements of the previous round now have sources in `code/`. The build is clean and the formalities hold.

**md5s.** Both match the brief, at the start and at the end of this round.
- `main.tex`: `bc6f42de47097d7a4aa83b31e541c8c9`, 1108 lines, identical to commit `54c968b9`.
- Working-tree `main.pdf`: `95bab6a5698412a8788ecbd8e75bf81e`, 28 pages.
- `STATUS.md` (no md5 was given in the brief): `6af5b134a5a0e788c6ee5c37ae38e98c`.

**The changes, against `git show deec54b7:…/main.tex`.** Exactly lines 198, 948, 978, 1019 and 1026 differ, and the line count is unchanged. I applied R1a, R2a.1, R2a.2 and C1 from `code_audit1_v2/fixes_v2r1.py` to the revision-1 text and compared the result with revision 2.
- Lines 198, 948, 978 and 1026 are identical to the result, so all four pairs were applied verbatim.
- Line 1019 differs only by the other auditor's companion edit, which inserts ". Not counting the two $40$-digit runs of $S_4$ described below (about three and four minutes on one thread)" after "none was skipped". It is correct:
  - the two runs are the ones described at line 1026;
  - they took 196 s (N = 256 and 320) and 221 s (N = 384) in my rerun, and 195 s and 242 s in the other audit's;
  - "about two minutes" and "about seven minutes" still describe the remaining reruns;
  - both outputs were reproduced exactly, as the next sentence of line 1019 requires.
- The optional "(harmonic degree 4, k = 2)" was not applied, which is acceptable. It would remove a small ambiguity at line 936, where "(degree $4$)" is a harmonic degree but "polynomials of degree at most $k$" is a polynomial degree in t. It is not required.

**The copied files.** `code/` gains exactly two files.
- `code/r8_highprec_S4_N256_N320.txt` (md5 `9adc7a326ffd82cb50298554d73f929d`) and `code/r8_highprec_S4_N384.txt` (md5 `14c4c685198eb9e11951f9c67dd18c5f`).
- They are byte-identical to `code_audit2_v2/S4_highprec_N256_N320.txt` and `S4_highprec_N384.txt`, and to my reruns of `code/r8_highprec.py` on `code/r8_search_osc_N96_seed22_sol1_N320.npy`. Their md5s match `STATUS.md`.
- They give ψ(0) = 28.58014789312916846… at N = 320 and 28.58014789312916854… at N = 384 (Chebyshev tails 6.7×10⁻¹² and 8.8×10⁻¹⁵). Both round to the quoted 28.58014789312917.
- They also support "correct to 11 digits" for the double-precision value 28.5801478930871, which agrees with 28.5801478931292 in 28.580147893 and differs in the 12th digit.

**Build and formalities.**
- **Fresh build** in `/tmp/pbfp_aud1v2/build_r2`: four passes of the LaTeX engine with `-interaction=nonstopmode -halt-on-error`, each returning 0.
  - 28 pages, 0 warnings, 0 overfull and 0 underfull boxes, no "??", all fonts embedded.
  - The text extraction is identical to that of the working-tree PDF.
- **Author.** Line 64 and `pdfauthor` are exact, and the PDF Author field is exactly "Curated by Paata Ivanisvili".
- **Acknowledgment** (line 1044). It is exactly the required sentence, and it appears once in the PDF.
- **No other names.** There are no other company, AI-product or tool names (the only scan hit is the word "mathematical"), no e-mail addresses and no affiliations.

**Nothing further is required.** One cosmetic note: the first heading of `STATUS.md` still reads "Revision 1 of version 2", although the text under it describes revision 2.
