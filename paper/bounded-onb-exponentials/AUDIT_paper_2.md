# Paper audit 2 — paper/bounded-onb-exponentials

- Paper: `main.tex` / `main.pdf`, "Bounded orthonormal bases of exponential sums after a change of density: arithmetic
  progressions", 13 pages, commit 187843e7.
- md5 checked at the start and again at the end of the audit: `main.tex` f22458014a4df7d41ef8b71992c1bff0, `main.pdf`
  acb2bf8fe593d7e49be9d59e1bf52c09 (both match `STATUS.md`; the files were not modified).
- Independent of paper audit 1 (not read).
- Status: **COMPLETE**

## Verdict: **PASS WITH FIXES** (1 required fix)

No mathematical error found. I re-derived Theorems A, B and C, Proposition 4.10 (the constant (9/8)^{1/4}) and every
lemma they use, from the statements in the paper and without the upstream reports, and checked them with my own scripts
(`code_audit2/audit2_checks.py`, output `audit2_checks.txt`). The four flagged one-proof items (Proposition 4.10,
Lemma 4.8(b), Lemma 4.9(iv), Theorem C) now have an independent second check. The build, PDF metadata, author line,
acknowledgment, quotation, citations, scope statements and `STATUS.md` are in order.

The one required fix (G1) is a wording correction: the abstract, §1.4 and §6 call the two-cluster problem the "smallest"
open case. That is not accurate, because a strictly smaller configuration (one cluster of n frequencies plus a single
frequency at distance comparable to n) is not covered by the paper's results either.

## A. Build, metadata, author line, acknowledgment, code

| Check | Result |
|---|---|
| Fresh build in `/tmp` (only `main.tex` copied), four `pdflatex -interaction=nonstopmode` passes, pdfTeX 1.40.25 (TeX Live 2023) | clean log: no warnings, no undefined references or citations, no overfull or underfull boxes, no "Label(s) may have changed" after the fourth pass |
| Page count | 13 (fresh build and committed `main.pdf`) |
| Fresh PDF against committed `main.pdf` | byte-identical after masking /CreationDate, /ModDate and /ID |
| Author line | `main.tex` l. 39 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; page 1 and the running heads read exactly "Curated by Paata Ivanisvili"; no affiliation, address or e-mail |
| PDF metadata | Author "Curated by Paata Ivanisvili"; Title is the paper title; Subject, Keywords, Creator and Producer are empty |
| Software agents | mentioned only in the final acknowledgment line (`main.tex` l. 555, the unnumbered acknowledgment just before the bibliography); nowhere else in `main.tex` or in the PDF text |
| `code/` rerun (copies in `/tmp`, `nice -n 10`, one thread per script) | all four outputs reproduce the committed outputs exactly, except the timing fields; script-reported totals 4.8 s, 0.8 s, 64.4 s, 166.3 s (`STATUS.md`: 4.3, 0.9, 63.0, 166.2 s) |
| Numbers quoted from `code/` | Table 1 (all 40 entries, row by row; the paper's "opt" is the fine-grid column), Remark 4.11(b) (C_δ = 1.029884 at δ = 10^{−4}, 1.000000 at δ = 2.09439), Remark 5.5(b) (largest column sum 0.1949 ≤ 0.195; largest supremum 1.0551 ≤ 1.056) and the η(D = n) and D_* values of §6 all appear in the reproduced outputs |

## B. Literature, quotation and credit

- **Quotation.** I compared §1.1 with page 530 of the published version (Math. Res. Lett. 17 (2010), no. 3; publisher's
  open-access PDF, read in `/tmp`). The quoted paragraph is verbatim, from "The exponents of N in this theorem are
  optimal." to "… to circumvent the need for it.", including "C_ε N^{1−ε}|I|^{−1}" and the dashes around "or an appropriate
  perturbation of the Hilbert space". The description of Theorem 1.1 and conditions (2)–(5), the Borwein–Erdélyi estimate
  (9) (= (1.1) of the paper, with constant 1), the method quoted from §3 after (13), and the normalisation e^{2πiξx} in
  §§2–4 all match the published version. The arXiv paragraph (arXiv:0912.3010v1) differs as §1.1 says: H is a subspace of
  L²(I), and it asks for "a perturbation of the inner product of H …".
- **Separated and localized cases.** The source has only the one-sentence claims in the quoted paragraph. Its §4.1
  ("Frequency separated case") concerns the maximal-function estimate, not the basis, so "No proof of the separated or of
  the localized construction is given in [NOT]" (§1.2) is correct. In §1.4 and Remark 3.3, a progression of step δ lies
  in the localized case only if (N − 1)δ ≤ C_ε N^{1−ε}, and in the separated case only if δ > 2π (normalisation
  e^{2πiξx}) or δ > 1 (literal reading). Both readings are correct and stated fairly.
- **Geronimus measure.**
  - [Si2] (arXiv:math/0502485): equations (2.2), (2.4), (2.6), (2.9), (2.17), (2.20) and (3.2), Theorem 2.3 (Verblunsky)
    and Theorem 3.1 (Geronimus) are where the paper cites them.
  - [Si1]: Theorem 1.7.11 is one of the proofs of Verblunsky's theorem listed in [Si2]. §3.1 is "Verblunsky's Viewpoint:
    Proofs of Verblunsky's and Geronimus' Theorems" (table of contents of the book). Example 1.6.12 is the Geronimus
    example, as cited in [Si2]. I did not check (1.3.30).
  - [GNV] (arXiv:math/9510211): p. 7 displays the density with a reference to Geronimus (XI.26)–(XI.27). The displayed
    density has total mass 1 − a (computed numerically, D(1)), so the paper's remark about the missing factor (1 − a)^{−1}
    is correct. (21)–(22) give |φ̂_n| ≤ C min(n, v_α(θ)), and v_α is of order δ^{−1} on the middle third, as §1.4 says.
  - [Sm] (arXiv:1708.05781v1): Theorem 3.1 is the formula, and the translation into (4.7) in the paragraph after
    Lemma 4.5 is correct; §3 contains the general constant coefficient (support on the arc plus possibly one point).
- **Bessel and Legendre facts.**
  - Watson, 1922 edition, §13.74, pp. 446–447 (scan): inequality (1), J_ν² + Y_ν² ≤ 2/(π(x² − ν²)^{1/2}) for x > ν ≥ 1/2,
    is proved through the monotonicity of (x² − ν²)^{1/2}(J_ν² + Y_ν²) obtained from Nicholson's formula. An elementary
    proof is attributed to Schafheitlin. This is exactly as in the proof of Lemma 5.4(a). I could not access the 1944
    edition, so the page number is confirmed for 1922 only (suggestion S1).
  - Landau's inequality |J_ν(x)| ≤ c_L|x|^{−1/3} with c_L = 0.7857468704…, for all ν > 0, is in the abstract of [La]
    (read through an open bibliographic database).
  - DLMF (10.9.2), (10.6.1) and (18.14.7) (Lorch's inequality, λ = 1/2) are as used.
- **Bibliography.** I checked all twelve entries. The ten DOIs resolve to records whose title, journal, volume, issue,
  pages and year agree with the entries. The four arXiv identifiers and versions exist with the stated titles. [Wa] and
  [DLMF] have no DOI, which is appropriate. The version notes ("page numbers cited refer to this version", "refer to the
  published version") are correct for every number I checked.
- **Own literature search** (web and arXiv searches; queries on NOT's question, "bounded orthonormal basis" with
  "exponential sums" and "change of density", and uniform bounds for Geronimus polynomials on an arc). I found no
  construction of bounded orthonormal bases after a change of density for
  arithmetic progressions, and no solution of the question. Uniform bounds for Geronimus polynomials in the literature are
  of the [GNV, (21)] type, not uniform in the arc length on the middle third. The credit statements in §1.4 ("new as far
  as we can tell" for Theorems A and C, "classical" for Lemmas 4.1 and 4.5, Theorem B = the source's easy separated case
  with new constants, Propositions 3.1, 3.2, 5.1, Lemma 2.7 and Remark 6.1 known) are consistent with what I found.

## C. Independent re-derivation

I worked each step out myself before comparing with the paper's text.

**§2 (reductions).**
- Lemma 2.2 (rescaling by λ = (mM)^{−1/2}) and Remark 2.3: on I, (4/(3π))(8/9)^{1/2} = 0.40014 ≤ W_0 ≤ 0.42441, so the
  unrescaled W_0 is C-admissible only for C ≥ 2.499 > 2.49.
- Lemma 2.4, Lemma 2.5 (translation, reflection x ↦ 1 − x, affine rescaling) and Remark 2.6 are correct.
- Lemma 2.7 is correct. For Hermitian E the 1→1 and ∞→∞ norms agree, so the Schur test gives ‖E‖_{2→2} ≤ η. Also
  (−1)^n binom(−1/2, n) = binom(2n, n)4^{−n} > 0, so ‖G^{−1/2}‖_{1→1} ≤ Σ|c_n|η^n = (1 − η)^{−1/2}.
- Proposition 2.8 is correct.
  - Φ_η is the companion-matrix flow, continuous in (η, v, x).
  - c_0 > 0 follows from compactness and real-analyticity.
  - The admissible set 𝒜 is weakly compact in L²(3I).
  - The limit of the Gram entries uses u_j ū_l ∈ L²(3I).
- Corollary 2.9 is correct: rounding to q^{−1}ℤ in (a), and dσ = dx/3 with the factor 3 in (b), as stated after F2.
- Remark 2.10 is correct: P_n(1) = 1 gives K_{1_{3I}}(2, 2) = Σ(2n + 1)/3 = N²/3.

**§3.**
- Proposition 3.1: Lorch's inequality with λ = 1/2 gives (n + 1/2)^{1/2}(1 − t²)^{1/4}|P_n(t)| < (2/π)^{1/2}, and
  (2/3)^{1/2}(2/π)^{1/2}(9/8)^{1/4} = (2/π²)^{1/4} = (√2/π)^{1/2} = 0.670938 < 0.671.
- Proposition 3.2: L = mT ∈ [1, 3] and (ξ − ξ′)L ∈ 2πℤ ∖ {0}.
- Theorem B is correct.
  - w_T is the density of 1/2 + V_1 + V_2: a triangle on [−1, 2] with peak 2/3, equal to 4/9 at x = 0 and x = 1, with
    Fourier transform e^{iτ/2}(sin(3τ/4)/(3τ/4))².
  - |G_jk| ≤ 16/(9(ξ_k − ξ_j)²), and 2Σ_m 16/(9γ_0²m²) = 16π²/(27γ_0²) = 1/2 for γ_0² = 32π²/27.
  - Lemma 2.7 with S = ℝ gives the bound 2^{1/2}, and C = max{1.224745, 2^{1/2}(8/27)^{1/4} = 1.043390}.
- Remark 3.3: for x ∈ 3I, |sin(σ(x − x_0)/2)| ≥ cos(3σ/4) when σ < 2π/3, and 3/cos²(3/4) = 5.6039 < 5.61.

**Theorem A (§4).**
- Setup: θ(x) = π + δ(x − 1/2) maps 3I onto Γ and I onto Γ_0, and e^{ijδx} = e^{ij(δ/2−π)}z^j.
- Lemma 4.1:
  - The fixed point of the Schur step, f = (−a + zf)/(1 − azf), is azf² − (1 − z)f − a = 0, so g = zf solves (4.3).
  - The substitution g = −ie^{iθ/2}Y/a turns (4.3) into −(e^{iθ}/a)(Y² − 2sY + a²) = 0.
  - The branch at z = −1 is g(−1) = (1 − ρ)/a, and g = 1 only at z = 1, where g(1) = −1.
  - With Δ = s − S, the identities a² + Δ² = 2sΔ and a² − Δ² = 2SΔ give Re F = S/((1 − a)s).
  - Geronimus' and Verblunsky's theorems then identify μ = μ_a. With a = cos(3δ/4), the support is exactly Γ.
- Lemma 4.5 / (4.7):
  - The transfer matrix of the recursion with α_n = −a is ρ^{−1}[[z, a], [az, 1]] = ζS, with det S = 1 and
    tr S = 2cos(θ/2)/ρ = 2cos κ.
  - Cayley–Hamilton gives S^n = U_{n−1}S − U_{n−2}.
  - (S𝟙)_1 = (1 + a)cos κ + i(1 − a)s/ρ, which gives (4.7). This agrees with [Sm, Theorem 3.1] after
    U_n(cos κ) = cos nκ + cot κ sin nκ.
- Lemma 4.8:
  - P² = a²(1 − s²)/(s² − a²), Q² = (1 − a)²s²/(s² − a²), τ = 2(1 − a)s²/(s² − a²) and
    τ² − 4Q² = 4a²(1 − a)²s²/(s² − a²)², so λ_max = (1 − a)s/(s − a). This is (b).
  - (a): on Γ_0, |cos κ| ≤ sin(δ/4)/sin(3δ/4) = 1/(3 − 4sin²(δ/4)) ≤ 1/2, and h′(a) ≤ 0 because a(1 + a)² ≤ 4.
  - (c): 1 − a = 2sin²(3δ/8), c − a = 4c sin²(δ/4), and sin(3x)/sin(2x) = 2u − 1/(2u) < 3/2 with u = cos x, x = δ/8.
- Lemma 4.9:
  - (ii) w_a ≤ ρ/(1 − a) = cot(3δ/8) < 8/(3δ).
  - (iii) c² − a² = sin δ sin(δ/2), 1 − a < 9δ²/32, and the chord bounds sin δ, sin(δ/2) ≥ 3√3δ/(4π) give
    m_δ > 4√3/(3π²).
  - (iv) a = c(4c² − 3) gives 1 − a² = (1 − y)(4y − 1)² and c² − a² = 8y(1 − y)(2y − 1) (identities also checked to
    10^{−40}). Hence (M_δ/m_δ)² = (4y − 1)²/(8(2y − 1)), whose derivative is 2(4y − 1)(4y − 3)/(8(2y − 1)²) > 0 on
    (3/4, 1), with supremum 9/8 at y = 1, not attained.
  - Since cot(3δ/8)(1 − a) = ρ, B_δ²M_δ = (δ/2π)ρc/(c − a) < π/(3√3), using ρ < 3δ/4 and sin(δ/4) ≥ 3δ/(4π).
- Proof of Theorem A:
  - m = 4√3/(3π²) and M = 4/(3π) give C = max{(π/√3)^{1/2} = 1.346774, (7/3)^{1/2}(mM)^{1/4} = 0.857503}.
  - The Gram–Schmidt identification follows from the positive leading coefficient of φ_n.
  - For δ ≥ 2π/3, Proposition 3.2 gives C = 1.
- Proposition 4.10 is correct.
  - C_δ = max{(M_δ/m_δ)^{1/2}, B_δ(m_δM_δ)^{1/4}}.
  - The second term is at most (B_δ²M_δ)^{1/2} < (π/(3√3))^{1/2} = 0.777560, and the first is < (9/8)^{1/4}.
  - So C_δ < (9/8)^{1/4} for every δ ∈ (0, 2π/3), and (9/8)^{1/4} is the supremum (δ → 0).
- Remark 4.11:
  - (a): as δ → 0, √(s² − a²) ≈ (3δ/4)(1 − t²)^{1/2} and 1 − a ≈ 9δ²/32, so W → (4/(3π))(1 − t²)^{1/2}. Also
    cos κ → −t and e^{inθ/2} → i^n, so u_n → i^n U_n(−t) = (−i)^n U_n(t). As δ → 2π/3, a → 0, W → 1/3 and |u_n| → 1.
  - (b): correct; see also suggestion S3.
  - (c): correct.

**Theorem C (§5).**
- Proposition 5.1 is correct.
- Lemma 5.2:
  - (a) holds because (1 − t²)^{−1/2} ≤ (9/8)^{1/2} for |t| ≤ 1/3.
  - (b): the product-to-sum step, DLMF (10.9.2) in the form ∫_0^π e^{iΛcos φ}cos(mφ)dφ = πi^m J_m(Λ), the telescoping,
    and DLMF (10.6.1) give (5.3). The degree identity is Σ_{j≤μ}(|k − l| + 2j + 1) = (μ + 1)(|k − l| + μ + 1) =
    (k + 1)(l + 1).
- Lemma 5.4:
  - (a): Λ² − ν² ≥ (3/4)Λ² for Λ ≥ 2ν gives K_W = (2/π)^{1/2}(4/3)^{1/4} = 0.8573827581. This constant is
    asymptotically sharp at Λ = 2ν, where my numerical ratio reaches 0.999992.
  - (b) is Landau's inequality.
- Proof of Theorem C:
  - |Λ_{ii′}| ≥ (3/2)g|i − i′| ≥ 6.9n_*² > 2(2n_* − 1) ≥ 2ν.
  - The column bound is 2K_W n_*³ Σ_{i≠i′}((3/2)g|i − i′|)^{−3/2} ≤ 4K_W ζ(3/2)(2/3)^{3/2} n_*³ g^{−3/2}
    = 4.876783 n_*³ g^{−3/2}, which equals 0.494307 at g = 4.6n_*².
  - The bound on I is 2^{1/2}(9/8)^{1/2} = 3/2.
  - m = 8√2/(9π) = 0.400141 and M = 4/(3π) give C = max{1.029884, 1.5(mM)^{1/4} = 0.962923}.
  - Each decimal bound in the chain holds: 0.857383, 2.61238, 0.544332, 9.8659, 4.877 and 0.4944.
- Remark 5.5(a): 4c_L ζ(4/3)(2/3)^{4/3} = 6.591282, and 6.591282 · 7^{−4/3} = 0.492235 < 0.4923.
- Lemma 5.6 and Corollary 5.7 are correct; the neighbourhoods are not explicit, as the paper says.

**§6.**
- Remark 6.1 is correct: by (2.1), K_w(x, x) = Σ|u_j(x)|², and (1.1) is exactly K_{1_{3I}} ≤ N on I.
- The discussion of Problem 2 is correct:
  - D ≥ 4.6n² is covered by Theorem C, and D → 0 by Proposition 3.1.
  - A negative answer to Problem 2 gives a negative answer to Problem 1, via Proposition 2.8 and Corollary 2.9(a).
  - A positive answer alone does not settle Problem 1.
- The heuristic is labelled as such, and Table 1 is presented as evidence only.
- The word "smallest" is not justified (G1). For n ≥ 2, the multiset with 0 of multiplicity n and one point D ≍ n is not
  covered:
  - It is not a progression, and not a limit of progressions.
  - It is not separated.
  - Theorem C, Remark 5.5(a) and Corollary 5.7 need D ≥ 4.6n² (or 7n^{9/4}), since n_* = n.
  - The gluing criterion fails: the column of the single exponential has sum (2/Λ)Σ_{k<n}(k + 1)|J_{k+1}(Λ)|, which is
    of order Λ^{1/2} for Λ ≍ n.
  - It is a sub-multiset of the configuration of Problem 2 with n + 1 < 2n points, and C-good pairs do not pass to
    subspaces, so it is a separate, smaller open case.
- For n = 1, Problem 2 is the two-term progression {0, D}, which Theorem A covers (suggestion S5).

## D. Own numerical spot checks (`code_audit2/audit2_checks.py`, 19.3 s; Python 3.12, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0)

These are independent of `code/`: I wrote my own quadrature, orthogonalisation and constants. All checks pass.

1. **Lemma 4.1.** Mass and Verblunsky coefficients of μ_a from its moments (Szegő recursion, 50–160 digits) at δ = 0.05,
   0.7 and 1.9: |mass − 1| ≤ 6e−51 and max |α_n + a| ≤ 1e−28. The GNV display has mass exactly 1 − a, which confirms the
   normalisation remark.
2. **Formula (4.7)** agrees with the orthonormal polynomials built from the moments (Gram–Cholesky, n ≤ 16) to 1e−18 or
   better (between 1e−18 and 1e−51 depending on δ).
3. **Lemma 4.8** on the middle third (n < 4000): sup|φ_n|² stays below B_δ² and approaches it (for example 1.12382813
   against 1.12382842 at δ = 0.2). |φ_n|² ≤ λ_max holds to 2e−10, and 1 + P² + Q² ≤ h(a) ≤ 7/3.
4. **Constants** on 200 000 values of δ (cancellation-free formulas) plus mpmath margins at δ = 1e−8 … 2π/3 − 1e−12: all
   bounds of Lemma 4.9, Proposition 4.10 and Theorem A hold strictly. For example, at δ = 1e−8, 9/8 − (M/m)² = 4.7e−18 and
   (9/8)^{1/4} − C_δ = 1.1e−18. C_δ is monotone decreasing on the grid.
5. **Theorem A end to end.** Gram–Schmidt of e_{jδ}, j < 24, in L²(W) with 120-digit quadrature: sup_I is at most B_δ,
   and the rescaled constants are 1.029455, 1.019716 and 1.000376 at δ = 0.2, 1, 2, all below (9/8)^{1/4}.
6. **Theorem B.** Löwdin bases for γ_0-separated sets (N up to 500): column sums ≤ 0.2275, ‖G^{−1/2}‖_{1→1} ≤ 1.107 and
   sup_I ≤ 1.0523.
7. **Theorem C.**
   - (5.3) agrees with quadrature to 2e−15.
   - Watson's monotone quantity is < 1 and increasing, on a grid with ν ≤ 100 and x ≤ 11ν (scipy) and at
     x = 11ν … 10⁴ν (mpmath).
   - Unequal clusters ([5,1,3,5,2,4], [7,7,1,7], [4,2,4,1,3,4,4]) at gaps 4.6n_*²: column sums ≤ 0.0447, sup_I ≤ 1.0399
     and final C = 1.029884.
8. **Proposition 3.1.** Legendre bound: the supremum over n < 3000 is 0.6709381277 < (√2/π)^{1/2} = 0.6709382670.
9. **Remark 6.1.** K_{1_{3I}}(x, x)/N ≤ 0.37 on I for random sets (80 digits).

## E. Name and address scan

I scanned `main.tex`, the PDF text, `STATUS.md`, all files in `code/`, and my own `code_audit2/` and this report. The
scan used a list of technology-company, AI-lab and AI-product names and an e-mail pattern, all case-insensitive. The only
hit is the acknowledgment line (`main.tex` l. 555 and its PDF rendering), which is the permitted mention; I do not repeat
it here. There are no e-mail addresses anywhere. The PDF metadata contain no such names.

## F. `STATUS.md`, item by item

- **Target and quotation.**
  - Source details and p. 530 are correct.
  - The quotation is verbatim, and the arXiv differences are described correctly.
  - Every cited number of [NOT] is a printed number of the published version.
- **Scope.** N187 is recorded as PARTIAL, and the paper states this consistently:
  - The abstract's last sentence says the general question remains open.
  - §1.4 l. 121 says "We do not solve Problem 1. Its general case, the localized case of [NOT] beyond arithmetic
    progressions, and the two-cluster case of Problem 2 below remain open."
  - The closing list of §6 gives Problem 1, the localized case beyond progressions, separation between 1 and γ_0, and
    Problem 2.
  - The general case and the two-cluster case are stated to be open, and the numerics are labelled as evidence
    (caption of Table 1; "This is evidence, not proof"; Remark 5.5(b); Remark 4.11(b)).
- **Paper facts.** md5s, 13 pages, author line, metadata, hyperref options, preamble, MSC, the clean four-pass build and
  the reproducible PDF are all confirmed (section A). The acknowledgment is as described (section E).
- **Numbering and structure.** The item numbers in the compiled PDF match the numbering map and the structure list. The
  coincidences (§1.1 and (1.1), etc.) are cosmetic.
- **Upstream files.** The md5s of `constructor_A.md`, `audit_hostile.md` and `blind_reconstruction.md` match, and commits
  ab08ea2, 95065593 and 187843e7 exist with the stated subjects.
- **Fixes.** All six hostile-audit fixes are applied where stated:
  - F1: Remark 2.3 and §1.2(b).
  - F2: Corollary 2.9(b), "up to a factor 3".
  - F3: Proposition 3.1 with DLMF (18.14.7), λ = 1/2, and 0.671.
  - F4: Lemma 5.4(b) and Remark 5.5(a).
  - F5: Theorem C unconditional, and Lemma 5.4(a) with Watson §13.74 (1).
  - F6: first sentence of §4, Remark 4.11(a), and the localized-case sentence in §1.4.

  The hostile audit lists F1–F6. The coordinator's verdict in `AUDIT.md` mentions only "F1–F5", and F6 is applied as
  well.
- **Flagged items.**
  - 1 (one proof only): Proposition 4.10, Lemma 4.8(b), Lemma 4.9(iv), Theorem C (4.6n_*²) and Lemma 4.8(a) were
    re-derived independently and are correct (section C).
  - 2 (hostile only): Lemma 2.5, Remark 2.10, Proposition 5.1, Lemma 5.6 / Corollary 5.7 and Remark 6.1 are correct.
  - 3 (writer's additions): all are correct, including the 5.61 bound, the closed form of B_δ², and the numbers of §6.
  - 4 (citations): I extended the checks (section B). [Si1] §3.1 and Theorem 1.7.11 are confirmed through the table of
    contents and [Si2]. [Si1] (1.3.30) and the 1944 Watson page remain unchecked by me.
  - 5 (novelty): consistent with my own search.
  - 6 (Table 1): recomputed, identical.
- **References and reproducibility.** Twelve references, with DOIs and arXiv identifiers correct. The `code/` directory is
  64 KB, the library versions agree, and the outputs reproduce. My runtimes are within 1.5 s of those recorded.
- **Wording outside the paper.** `STATUS.md` (l. 31) and `AUDIT.md` (coordinator's verdict, "the smallest open test
  case") carry the same "smallest" wording as G1. The writer may want to adjust them when applying G1. This is not a
  paper fix.

## G. Fixes

### Required

**G1. "Smallest open case" is not justified (three places).** One cluster of n frequencies together with a single
frequency at distance comparable to n is a strictly smaller configuration that the paper's results do not cover either
(section C, §6). Replace the superlative as follows; any wording without the superlative is acceptable.

1. Abstract, `main.tex` l. 46 (PDF p. 1).
   - Old: `and isolate the smallest open case, two clusters of $n$ frequencies at distance comparable to $n$, for which we report numerical evidence.`
   - New: `and isolate a basic open case, two clusters of $n$ frequencies at distance comparable to $n$, for which we report numerical evidence.`
2. §1.4, `main.tex` l. 119 (PDF p. 3).
   - Old: `whereas the smallest open case concerns gaps of order $n_*$ (Section~\ref{sec:open}).`
   - New: `whereas the open case of Problem~\ref{prob:two} concerns gaps of order $n_*$ (Section~\ref{sec:open}).`
3. §6, `main.tex` l. 522 (PDF p. 11).
   - Old: `The smallest configuration not covered by them is the following.`
   - New: `A basic configuration not covered by them is the following (already the point $0$ with multiplicity $n\ge2$ together with the single point $D=n$ is not covered).`

### Optional suggestions

- **S1.** Lemma 5.4(a), `main.tex` l. 473: the page number refers to the 1922 edition (`STATUS.md` says so, the paper
  does not). Suggested text: `\cite[\S13.74, inequality (1), p.~447 of the 1922 edition]{Wa}`. Alternatively, add "page
  numbers refer to the 1922 edition" to the [Wa] entry.
- **S2.** §6, `main.tex` l. 530: "$\eta(n)=1.040$, …" means η(D) at D = n. Suggested text: "$\eta(D)$ at $D=n$ equals
  $1.040$, …". The letter η is also used for the column-sum bound (Lemma 2.7, Proposition 5.1), for a frequency
  (Proposition 3.1, Lemma 5.2), for cluster centres η_i (Theorem C) and for multisets (Proposition 2.8).
- **S3.** Remark 4.11(b), l. 421: "to $1$ at $\delta=2\pi/3$". The construction of §4 assumes δ < 2π/3 (Lemma 4.1 needs
  0 < a < 1), and the script evaluates δ = 2.09439. Suggested text: "and tends to $1$ as $\delta\to2\pi/3$". Optionally
  add that C_δ is decreasing on the whole range (it is on my 200 000-point grid).
- **S4.** §1.4 or §6 could mention the configuration of G1 (n frequencies at one point plus one frequency at distance
  ≍ n) as a further open test case, not implied by Problem 2.
- **S5.** §6, "What is known about Problem 2": add "For $n=1$ the multiset $\{0,D\}$ is a progression, covered by
  Theorem~\ref{thm:A}."

## Final verdict

**PASS WITH FIXES.** One required fix (G1, the same wording correction at three locations). All main results (Theorems
A, B and C with the stated constants, including Proposition 4.10's (9/8)^{1/4}) are correct.

## Confirmation round (revision 1)

- Revision checked: commit d89c7c5b, `main.tex` md5 294b91b8c3804a7ecb828d002659f1e2, `main.pdf` md5
  5ee41c453300803c76b3bce33ba244b6. Both match `REVISIONS.md` and `STATUS.md`, both were checked at the start and at the
  end of this round, and the paper has 13 pages.
- Read for this round: `REVISIONS.md` and `git diff 187843e7 d89c7c5b -- paper/bounded-onb-exponentials/`. Of the
  other auditor's report, I read only what `REVISIONS.md` quotes.
- **Verdict: PASS.** No remaining problem.

### 1. G1 and the adopted suggestions S1–S5

- **G1** is applied verbatim at all three places: the abstract (l. 46, p. 1), §1.4 (l. 119, p. 3) and §6 (l. 522,
  p. 11). The removed claim no longer occurs. The two remaining uses of "smallest" are correct mathematical uses: "smallest
  eigenvalue" (Remark 3.3, l. 259) and "the smallest D_*" (§6, l. 530).
- **S1** (l. 473, p. 10): the citation now reads "p. 447 of the 1922 edition".
- **S2** (l. 530): "η(D) at D = n equals …", and the definition adds "(the quantity η of Proposition 5.1 for these two
  blocks)". This is correct: for two blocks the matrix is X = [[0, Y], [Y*, 0]], and |Y_kl| is symmetric in k and l, so
  ‖X‖_{1→1} is the largest column sum of |Y|. That is what the script computes.
- **S3** (l. 421, p. 9): "C_δ decreases from 1.029884 at δ = 10^{−4} along these steps and tends to 1 as δ → 2π/3" is
  correct. As a → 0, M_δ/m_δ = ρc/(c² − a²)^{1/2} → 1 and B_δ² = (1 − a)c/(c − a) → 1, while
  B_δ(m_δM_δ)^{1/4} → 3^{−1/2}. Hence C_δ → 1.
- **S4** (l. 552, p. 12): the reviser wrote "not an instance of Problem 2" instead of my "not implied by Problem 2". This
  deviation is an improvement. For n ≥ 2 the multiset with 0 of multiplicity n and one further point is literally not of
  the form in Problem 2, and no implication between the two questions is known in either direction. My wording could
  have been read as asserting that Problem 2 does not imply it.
- **S5** (l. 528, p. 12): "For n = 1 the multiset {0, D} is a progression, covered by Theorem A." This is correct (a
  two-term progression of step D).
- **Not adopted** (renaming η elsewhere; the optional monotonicity sentence in S3): the reasons given in `REVISIONS.md`
  are acceptable.
- **Correction to my report:** the last item of §F said that `STATUS.md` l. 31 used the "smallest" wording. It did not;
  only the coordinator's `AUDIT.md`, which is outside the paper directory, does. `REVISIONS.md` is right on this point, and
  no action is needed.

### 2. The other changes

- **R1** (Remark 6.1, l. 519, p. 11) is correct. Since λ_{1_{3I}} ≤ 1 by (1.1), bases bounded by a constant multiple of
  the barrier give a positive answer to the fixed-weight version. The converse needs a uniform lower bound for the
  barrier, which is not proved. The sentence now states only the sufficient direction and says so explicitly; nothing is
  overclaimed.
- **R2** (§6, l. 530, p. 12), rerun of the script:
  - I reran `code/check_clusters.py` on a copy in `/tmp` (`nice -n 10`, one thread): exit 0, 80.3 s.
  - Its output is identical to the committed `check_clusters_output.txt` except for the total time (80.3 s against
    79.3 s). Parts (1)–(5) are identical to revision 0.
  - The paper's ten numbers are exactly the script's: η at D = n is 1.040, 1.496, 1.983, 2.720, 3.669, and
    D_* = 0.905, 0.840, 0.733, 0.714, 0.698 times n², for n = 2, 4, 8, 16, 32.
- **R2, independent check.** I wrote my own script (in `/tmp`): (5.3) summed term by term, mpmath at 30 digits for η at
  D = n, and a scipy scan of [0.25, 3]n² with step 0.02, bisection for the crossing and fine refinement of local maxima.
  - η at D = n: 1.040208, 1.496393, 1.982551, 2.720215, 3.668521.
  - D_*/n²: 0.90516, 0.84043, 0.73328, 0.71447, 0.69806 (mpmath gives η(D_*) = 0.5 to nine digits).
  - Largest local maxima after D_*: 0.36561, 0.42469, 0.49756, 0.49644, 0.49887, all below 1/2.

  All of these agree with the script, with `REVISIONS.md` and with the paper.
- **New code in part (6)** is correct.
  - The step-2 prefix sums give exactly the sums in (5.3), with a printed deviation of 5.6e−17 against the old function.
  - η is evaluated at D = n itself.
  - Local maxima above 0.45 are refined and the crossing is found by bisection. Both steps are sound, since local maxima
    of a maximum of sums of absolute values are smooth maxima.
  - The printed check that Dg < 3n² and 3Dg/2 ≥ 2(2n − 1) makes the analytic bound K_W n²(n + 1)(3D/2)^{−3/2} ≤ 1/2
    cover every D beyond the scan (Dg = 1.252, 1.108, 1.033, 0.994, 0.975 times n²).
- **O1, first part** ("So, numerically, the scale …"): appropriate.
- **O2** (abstract, l. 46): "after an appropriate perturbation of the Hilbert space, here a bounded change of density on
  the tripled interval" is the source's own phrase followed by the paper's reading (§1.2(b)). It is correct.
- **O4** ("§§2–5" at l. 85 and l. 259, pp. 2 and 6): correct. The published [NOT] has five sections, and §5 ("The L^p
  bound", pp. 541–542) uses e^{−2πiξ_ω x}, as §§2–4 use e^{2πiξx}.
- **No other changes.** `main.tex` has 597 lines before and after, and the word diff contains only the changes listed in
  `REVISIONS.md`. All revised passages render on the pages stated there. In `code/`, only `check_clusters.py` and its
  output changed. The `STATUS.md` updates are consistent with the paper (md5s, §§2–5, scope paragraph, table rows,
  flagged items, [Wa] line, reproducibility, audit record, status).

### 3. Build, metadata, author line, acknowledgment

- **Build.** I built revision 1 of `main.tex` in a fresh `/tmp` directory with four `pdflatex -interaction=nonstopmode`
  passes (pdfTeX 1.40.25, TeX Live 2023).
  - The log is clean: no warnings, no undefined references or citations, no overfull or underfull boxes.
  - The PDF has 13 pages.
  - It is byte-identical to the committed `main.pdf` after masking /CreationDate, /ModDate and /ID.
- **Metadata and author line.** Title is the paper title and Author is "Curated by Paata Ivanisvili"; Subject, Keywords,
  Creator and Producer are empty. The author line (l. 39) is unchanged, and p. 1 reads "Curated by Paata Ivanisvili".
- **Name and address scan** of `main.tex`, the PDF text, `STATUS.md`, `REVISIONS.md` and `code/`: the only hit is the
  unchanged acknowledgment line (l. 555). It is still the only mention of software agents, and there are no e-mail
  addresses.

**Confirmation verdict: PASS** (revision 1, `main.tex` 294b91b8c3804a7ecb828d002659f1e2, `main.pdf`
5ee41c453300803c76b3bce33ba244b6).
