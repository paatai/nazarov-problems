# Paper audit 2 — `paper/exp-sum-zeros/`

Auditor 2 (independent: `AUDIT_paper_1.md` was not read, nor were the lines added to `STATUS.md` after this audit
started). Audited version: `main.tex` md5 b6dc0a4bf599e4f1ad8bcb1e5e4db289 (776 lines), `main.pdf` md5
f1149ceaa6b569151be3a6b123802421 (15 pp.), `STATUS.md` (as of the start of the audit), `code/`. Both md5 sums were
rechecked at the end of the audit and had not changed. Scratch work is in `/tmp/aud2` (not part of the repository).
Line numbers below refer to `main.tex`.

## 1. Summary

The paper proves partial results on Nazarov's 1992 Problem 1 (at most l+n−2 zeros of p(z) = Σ_{k≤n} c_k e^{iλ_k z},
|λ_k| ≤ 1, in discs of radius δl). It proves:

- Theorem A: any n zeros have RMS spread > 0.26, refined to 0.3358 through SU(n).
- Theorem B: for an (n−1)-fold zero at a, N_p(D(a,R)) ≤ (n−1)+eR; no other zero in D(a,0.29√n) for n ≥ 64; no other
  zero in D(a,n/40) for n ≥ 117, and the order n is sharp.
- Theorem C: if n−1 zeros have RMS spread ≤ 0.1, then N_p(D(ā,R)) ≤ (n−1)+eR+0.28, refined to 0.0904.
- Theorem D: N_p(D(z_0,r)) ≤ (1+ε)(n−1)+C(ε)r.
- Theorem E: an HCIZ zero criterion.

§8 discusses what is missing.

I re-derived every proof and recomputed every constant. The six scripts reproduce their committed outputs byte for
byte, and my own interval-arithmetic and quadrature checks agree with them. **I found no mathematical error.** Every
theorem, proposition, lemma and remark is proved correctly, and every numerical constant is a valid certified bound.

All six STATUS items that are beyond the verified list are correct:

- Theorem 7.1(b), constant 0.0904.
- Remark 6.2(1), radius 0.29√n for every n ≥ 2.
- Proposition 8.1 and the §8 implications.

My derivations for these, written before I read the paper's arguments, are in §4 and agree with the paper.

The problem is quoted verbatim, the paper states in three places that Problem 1 remains open, and the novelty claims are
hedged and consistent with `targets/exp-sum-zeros/AUDIT.md`. The references are bibliographically correct. The build is
clean, the committed PDF is current, and the metadata and acknowledgment line are as prescribed.

Four wording or literature corrections are required (§5):

- **R1:** read literally, the statement of Theorem 5.8 asserts a bound (0.127) that is not proved at 0.3358.
- **R2:** a sentence in §8 (line 691) misstates how far the paper's own lower bound for |g(0)| reaches. The bound
  holds up to 0.3358, not 0.267.
- **R3:** Theorem B(b) is stated with an unnecessary restriction n ≥ 64. The paper itself proves it for every n ≥ 2,
  and its Theorem 5.8 even gives a larger radius. The introduction and abstract should say so.
- **R4:** the literature remark on Rahman–Stankiewicz (line 114) is incomplete. Their Theorem 6′, inserted into
  Hayman's own deduction, improves Hayman's 0.025 to 0.0359. The paper's 0.26 is unaffected.

## 2. FINAL VERDICT: **PASS WITH MINOR REVISIONS**

## 3. Detailed checks

### 3.1 Task 1 — mathematics (independent re-derivation)

**§2 Preliminaries.**
- Lemma 2.1: correct (Vandermonde argument; merging of frequencies).
- Lemma 2.2, (P) ⟺ (P′): correct.
  - For open discs, finitely many zeros lie in D(z_0,r′) with r′ < δl, and integrality gives ≤ l+n−2.
  - Conversely, take l = ⌈r/δ⌉; the inequality < (n−1)+r/δ is strict.
- Proposition 2.3 (n = 2): correct.
  - The zeros form an arithmetic progression of simple zeros with step 2π/|μ| ≥ π.
  - If m zeros lie on an open chord of length ≤ 2r, then (m−1)π < 2r, so m ≤ ⌈2r/π⌉. This also holds when 2r/π is an
    integer.
  - sin z attains the bound, and (P) holds for n = 2 iff δ ≤ π/2.
  - The n = 2 form of Theorem E, Φ = sin w/w, I recomputed: (UΛU*)₂₂ − (UΛU*)₁₁ = (λ₂−λ₁)(1−2|U₁₂|²) with
    |U₁₂|² uniform on [0,1].
- Corollary 2.4 (Langer's lemma after a rotation, strip of width 2r): correct.
- Example 2.5: correct. The zeros of p_n are π(n−1)ℤ, each of order n−1. A disc of radius π(n−1)/2+ε contains
  2(n−1) zeros, so with l = n−1, (P) fails for every δ > π/2 and every n.

**§3 Theorem D.**
- Lemma 3.1 is Nazarov's (1.2) (checked in the archived source).
- Lemma 3.2: correct. I rechecked:
  - t_{m+1} ≥ α ⟺ (m+1)h ≥ d(n−1);
  - m+n−1 ≤ (n−1)|I|/|J|;
  - |z_k| ≥ 1;
  - S_j = e^{σt_j} q(t_j);
  - the final factor e^{σ(β−t_0)} ≤ e^{σ|I|}.
- Theorem 3.3: correct.
  - Turán step with I = [−r,R], J = [−r,r]: 4e|I|/|J| = 2e(K+1) and σ ≤ 1.
  - Blaschke step: |Z−ξ′|/|1−ξ̄′Z| ≤ (|Z|+|ξ′|)/(1+|Z||ξ′|) ≤ 2K/(K²+1).
  - The two steps combine as stated.
- The two slips in Nazarov's proof of Lemma 4.2 (line 270) are confirmed in the archived file. "Equal to" should be "at
  most", and the displayed factor {log(2rR/(R²+r²))}^{−1} is negative. Neither slip affects Nazarov's conclusion.
- Corollary 3.4: correct.
  - K(K+1)/(K²+1) = 1+(K−1)/(K²+1) ≤ 1.2072 (maximum at K = 1+√2).
  - log(4e)+log 1.21 = 2.577 < 2.8, and (K²+1)/(2K) > K/2.
  - Part (b) follows.
- Remark 3.5(1): correct.
  - K = 6: g = 3.2318125, C = 6.2166341.
  - K = 25: g = 1.9590829, C = 10.287547.
  - Voorhoeve's 4/π is indeed better at ε = 1.

**§4 Theorem E.**
- (D1)–(D4): correct.
- Lemma 4.1 (Newton–Hermite), including the multiplicity statement: correct. The smallest-j₀ argument gives the exact
  order at x_{j₀}.
- Lemma 4.2 (HCIZ with complex arguments): correct. The real case is McSwiggen (1.3), extended by the identity theorem
  (an entire function vanishing on ℝ^{2n}). I checked n = 2 by hand (c₂ = 1; sign conventions consistent).
- Theorem 4.3: correct. N(x) = L(x)F(x), det L = 1/Δ(x), Δ(ix) = i^{n(n−1)/2}Δ(x), which gives κ_Λ. Multiplicities in
  (b) and (c) are handled through Lemma 4.1.
- Remark 4.4: correct.
- Lemma 4.5: correct (cofactor expansion; one-dimensional kernel; N_a C = 0 via repeated rows; Newton formula with n−1
  nodes).
- Lemma 4.6: correct.
  - Dirichlet moments: 1/n, 2/(n(n+1)), 1/(n(n+1)), and 1/(n²−1) for j≠j′, k≠k′ (from the row-sum identity).
  - E|Y|² = ‖w‖²‖μ‖²/(n²−1) ≤ (4/3)s².
  - Lipschitz constant 2√n·s in the Hilbert–Schmidt metric.
  - Part (c).

**§5 Theorem A.**
- Lemma 5.2: correct.
  - Chebyshev bound.
  - Meckes–Meckes Corollary 17 on U(N), e^{−Nt²/(12L²)}, with L = 2√n·s gives e^{−t²/(48s²)}.
  - E|Y| ≤ m₁.
  - |e^{iy}−1−iy+y²/2| ≤ ψ(|y|), and the layer-cake formulas.
- Lemma 5.1: correct.
  - Script outputs reproduced:
    - β(0.26) ≥ 0.12739737;
    - β(0.1) ≥ 0.97553870 and B₂(0.1) ≤ 1.28550973;
    - β(0.05) ≥ 0.99653052 and B₂(0.05) ≤ 1.12469071.
  - My independent adaptive quadrature of the exact τ_s (floating point):

    | s | β(s) | B₂(s) |
    |---|---|---|
    | 0.26 | 0.127422 | 2.706106 |
    | 0.1 | 0.975539 | 1.285509 |
    | 0.05 | 0.996531 | 1.124690 |
    | 0.267 | 0.00521 | — |
    | 0.268 | −0.0135 | — |

    These values are consistent with the certified bounds.
  - I reviewed the script:
    - the piecewise bounds are valid for any split points;
    - the Riemann sums are upper sums of monotone integrands (decreasing Gaussian factor beyond t* ≥ m₁, increasing
      exponential factor);
    - the tail condition (t−m₁)² ≥ 96s²t is rechecked at the last grid point.
- Theorem 5.3 and Corollary 5.4: correct.
- Corollary 5.5: correct (the s(x)² identity; 0.1√(n−1) < 0.24√n; 0.0576n²/(n−1) > 0.0576n).
- Proposition 5.6: correct. The divided-difference approximation of z^j e^{iωz} uses nodes that are distinct for small
  h and stay in the closed disc, and Hurwitz's theorem applies on a circle free of zeros.
- Proposition 5.7: correct.
  - Meckes–Meckes Lemma 16: e^{iϑ}V is Haar on U(n).
  - Log-Sobolev constant 2/n on SU(n) (Bakry–Émery, Meckes–Meckes proof of Theorem 15), with Lipschitz bounds in the
    HS metric. The Herbst argument gives e^{4θ²s²}.
  - Poincaré gives Var|Y|² ≤ 32s²E|Y|².
  - In (c): the bound ½|y|²e^{(−Im y)₊}, Cauchy–Schwarz, e^{2x₊} ≤ 1+e^{2x}, and ½√(16/9+128/3) = 10/3.
- Theorem 5.8: the mathematics is correct (B(0.3358) = 0.99977931 < 0.99978, and B(0.33583) > 1). For the wording, see
  R1.

**§6 Theorem B.**
- Theorem 6.1(i): correct (Vandermonde kernel b*_k; Hermite–Genocchi; density (n−1)! on Σ_n).
- Theorem 6.1(ii): correct (Jensen with |φ(u)| ≤ e^{|u|}, φ(0) = 1).
- Theorem 6.1(iii): correct.
  - ρ = (n−1)/r > 2.
  - The series for h uses Σμ_k = 0, and |h| ≤ n/(2ρ²(1−2/ρ)) = H.
  - The contour identity, and the circle mean of |e^{iuζ}| = I₀(rρ).
  - Robbins' bound and I₀(x) ≤ e^x√(π/(8x)) (via 1−cos θ ≥ 2θ²/π²) give the factor (π/2)e^{1/(12(n−1))}.
  - H < H̄_n, F is decreasing, and F(64) ≤ 0.0754356 < 0.0755.
- Remark 6.2: see §3.2.
- Theorem 6.3: every step checked.
  - Rouché on |τ| = 2c needs c < 1/12.
  - Σ1/r_k = 1, the bounds on |r_k|, and |Im r_k| ≤ 3cn.
  - Re s* ≥ n(1−2c) > cn ≥ max Re ζ_k, and the deformation to the vertical line.
  - v_lo and v_hi.
  - x₀, the bound |R(z)| ≤ |z|³/(3(1−|z|)), and γ.
  - 12c ≤ v_lo/(4n²γ), i.e. 0.3 ≤ 0.328125.
  - ∫|y|³e^{−ay²}dy = 1/a², which gives E₁.
  - |r_k+iy|² ≥ |r_k|²+y²/2; log(1+x) ≥ x/2 on [0,1]; the Gaussian tail bound; ∫(1+y²/B²)^{−1} = πB. These give E₃
    and E₄.
  - J₀ = (2πV)^{−1/2}, |J₀| ≥ (n/(2πv_hi))^{1/2}, and E₂.
  - m(n) is monotone for n ≥ 3.
  - Script reproduced: m(116) = −0.000687 < 0 < m(117) = 0.032423. My independent evaluation of the printed formulas
    agrees, and m is increasing on 3, …, 399.
- Remark 6.4: correct.
  - X = 2T−1 with T ~ Beta(n/2,n/2). From the Poisson integral, φ = Γ((n+1)/2)(u/2)^{(1−n)/2}J_{(n−1)/2}(u); I
    re-derived this.
  - Numerically j_{(n−1)/2,1} − n/2 ≈ 1.42·n^{1/3} for n = 64, …, 1000, so the O(n^{1/3}) claim holds.
  - The Hurwitz argument is correct.

**§7 Theorem C.**
- Theorem 7.1(a): correct. Taking s = s_a is legitimate because ‖w‖² = (n−1)s_a² ≤ n·s_a². log(1.2856/0.9755) =
  0.27603 < 0.28 (script: 0.27592). For s_a ≤ 0.05 the constant is 0.12098 < 0.13.
- Theorem 7.1(b): correct (§3.2 and §4).
- Remark after Theorem 7.1 (constant 3.06): correct. log(2.7062/0.1273) = 3.0567 < 3.06 (script: ≤ 3.0559642).
- Corollary 7.2: correct. (2e+0.28/0.26)^{−1} = 0.153528 > 0.1535, and D(z_0,r) ⊂ D(ā,2r).

**§8.1 numerical observations.**
- ρ₂ = π/2.
- P₃ = 3Σ(iz)^{3m}/(3m)!, and the zero equation 2cos(√3t/2)+e^{−3t/2} = 0: re-derived.
- P₄ = 2cos z+2cosh z vanishes at (π/2)(±1±i) (checked by hand), so ρ₄ ≤ π/√2.

**Code.** I reran all six scripts (`concentration_constants.py`, `contour_constants.py`, `saddle_margin.py`,
`sun_constants.py`, `turan_constants.py`, `evidence_checks.py`) from a copy in `/tmp`. All exited with status 0, and
every output is byte-identical to the committed `.txt` file.

### 3.2 Task 2 — STATUS items beyond the verified list

1. **Theorem 5.8 and Proposition 5.7 (0.3358).** The mathematics is correct (§3.1). The literal wording of the theorem
   needs fixing (R1).
2. **Theorem 7.1(b) (0.0904).** Correct. My derivation (§4, 2(a)), written before I read the proof, is the same as the
   paper's proof at line 651:
   - |g(0)| ≥ 1−B(0.1);
   - |g(w)| ≤ e^{|w|}E e^{−Im Y_a} ≤ e^{|w|+0.04};
   - Jensen on the circle of radius eR.

   0.04 − log(1−B(0.1)) = 0.09039136 < 0.0904. The margin is 8.6·10⁻⁶, certified in interval arithmetic both by
   `sun_constants.py` and by me.
3. **Proposition 5.6 (quasi-polynomials).** Correct (§3.1).
4. **Remark 6.2(1) (0.29√n for every n ≥ 2).** Correct (§4, 2(b)). The paper's argument at line 559 is the same as
   mine:
   - n = 2: Proposition 2.3 gives spacing ≥ π > 0.29√2.
   - n ≥ 3: the proof of 6.1(iii) needs ρ > 2, which follows from 2c√n < n−1, and F(n) ≤ F(3) ≤ 0.34286616 < 1.

   The monotonicity of F that this uses is proved at line 553 (see O4).
5. **Corollary 5.5, Remark 6.2(2)–(3), and the remark after Theorem 7.1.** All correct.
   - Remark 6.2(2):
     - n = 5: 0.26·5/2 = 0.65 > 0.29√5 = 0.6485.
     - n = 6: 0.26·6/√5 = 0.6977 < 0.29√6 = 0.7103.
     - 0.3358n/√(n−1) ≥ 0.3358√n > 0.29√n for all n.
   - Remark 6.2(3): D(z_0,r) ⊂ D(a,2r).
   - Remark after Theorem 7.1: constant 3.06 (above).
6. **Proposition 8.1 and the implications Question 8.2 → (8.2) and → (P), and the Jensen remark.**
   - The proposition and both implications are correct as stated.
   - The Jensen remark is correct as an implication, but it contains one false sub-claim ("fails for s_a > 0.267";
     R2).

   Details and the comparison with my pre-reading derivation are in §4.

### 3.3 Task 3 — problem statement, openness, novelty

- **Quotation (lines 68–90).** I compared the Russian text with the archived verbatim transcription in
  `catalog/papers/P004.md`, which was checked against page images of the original. They are identical up to LaTeX
  spacing. The inequality (∗) and the page references (pp. 119 and 120) match, and the English translation is accurate.
- **(P) and (P′).** (P) (lines 97–98) correctly encodes "no p can have l+n−1 zeros in a disc of radius δl" as
  N_p(D) ≤ l+n−2 for open discs; the closed-disc variant is discussed after Proposition 2.3. (P′) and Lemma 2.2 are
  correct.
- **Openness.** The paper says Problem 1 is open in:
  - the abstract ("The problem remains open", plus the closing sentence on the unit-disc excess);
  - §1.2, line 116 ("We found no solution of Problem 1 in the literature, and it remains open");
  - §8, line 666 ("Problem 1 remains open").

  This is consistent with `targets/exp-sum-zeros/AUDIT.md`.
- **Novelty (line 168).** The claims are hedged ("as far as we can tell"). Known material is attributed: n = 2, the
  collinear and path-length bounds, Theorem 6.1(i) (Hermite–Genocchi), Theorem 3.3 (Nazarov), Theorem D (called routine
  and weaker than Voorhoeve at ε = 1), and HCIZ (classical). This matches the target audit. Two corrections to the
  comparison with prior and in-paper results are R3 and R4.
- **"despite the remark in [Na1]" (line 114).** Accurate. Hayman (1973) settles l = 1 with δ = 0.025, while Nazarov
  wrote that the case is unclear even for l = 1.

### 3.4 Task 4 — references

All 21 entries were checked against Crossref (DOI) or zbMATH.

| Key | Identifier | Notes |
|---|---|---|
| [Ca] | 10.1016/0021-9045(91)90006-V | |
| [dB] | Zbl 1071.65027 | Surv. Approx. Theory 1 (2005), 46–69 |
| [DLMF] | — | 10.9.4 (Poisson integral) and 10.21.40 (asymptotics of j_{ν,1}) are the right equations |
| [Fr] | arXiv:2606.24823 | Exists; title and author match; the characterization (unspecified absolute factors in front of n) is accurate |
| [Ha] | 10.2140/pjm.1973.44.117 | |
| [HC] | 10.2307/2372387 | pp. 87–120 |
| [IZ] | 10.1063/1.524438 | |
| [KY] | 10.1007/BF02259625 | |
| [La] | 10.1090/S0002-9904-1931-05133-8 | |
| [Le] | 10.1090/surv/089 | Print edition 2001 |
| [MBN] | 10.1016/j.jde.2021.03.003 | |
| [McS] | 10.4171/LEM/1017 | |
| [MM] | 10.1214/ECP.v18-2551 | |
| [Na1] | 10.1007/BF02366034 | J. Math. Sci. 78 (1996), no. 2, 195–198, as cited |
| [Na2] | Zbl 0801.42001 (original); Zbl 0822.42001 (translation) | St. Petersburg Math. J. 5 (1994), 663–717 |
| [RS] | 10.2140/pjm.1974.54.165 | |
| [Ro] | 10.2307/2308012 | |
| [Ti] | 10.1016/S1385-7258(71)80003-3 | |
| [Tu] | Zbl 0052.04601 | Budapest, 1953 |
| [Vo] | 10.1007/BF01214940 | |

Statements attributed to sources were checked in the sources themselves:
- Hayman: Theorem 7 and its deduction on p. 130; Theorem A (Tijdeman); Tijdeman's 3(n−1)+4rΔ on p. 118.
- Khovanskii–Yakovenko: Theorem 2, §3.3 (3.4), §3.4.
- Nazarov [Na2]: Lemma 1.3, (1.2), §4.1, Lemma 4.2 and its proof.
- Meckes–Meckes: Theorem 15, Lemma 16, Corollary 17.
- McSwiggen: (1.2) and (1.3).
- Rahman–Stankiewicz: Theorems A′, 4′ and 6′ (see R4).

There are no company names in the bibliography.

### 3.5 Task 5 — build, PDF, metadata, writing rule

- **Build.** Three pdflatex passes on a copy in `/tmp` produced 15 pages with no warnings, no undefined references or
  citations, and no overfull or underfull boxes. The only "warning" string in the log is the `infwarerr` package
  banner.
- **PDF currency.** pdftotext output of the rebuilt PDF and of the committed PDF is identical, so the committed PDF is
  current.
- **Metadata.** The PDF title matches `\hypersetup`. Author is exactly "Curated by Paata Ivanisvili"; Creator and
  Producer are empty. Line 47 is `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, and the running heads are not
  capitalized.
- **Acknowledgment.** Line 710 is the last line before the bibliography (under `\subsection*{Acknowledgments}`). It is
  exactly the acknowledgment sentence prescribed in the audit instructions, character for character. Under the writing
  rule, this report does not reproduce it.
- **No other names.** A case-insensitive search of `main.tex` and of the PDF text for company, AI-lab, product and agent
  names finds no other occurrence. The one extra hit, "Mathematical" in the DLMF entry, is a false positive.

## 4. My derivations for 2(a)–(c), written before reading the paper's arguments, and comparison

The text from "### 2(a)" through the end of "Jensen-type remark (expected form)" was written, and saved in this file,
after I had read only the statements of Theorem 7.1(b), Remark 6.2(1) and §8, not their arguments. It is reproduced
unchanged. The comparison with the paper follows in §4.4.

### 2(a) Theorem 7.1(b): cluster constant 0.0904

Setting: n ≥ 2, p ∈ 𝓔_n vanishes on a = (a_1,…,a_{n−1}), s_a ≤ 0.1. By Lemma 2.1(b), p = p_c = Σ c_k e^{iλ_k z}, c ≠ 0,
with distinct λ_k in the closed unit disc. Put g(w) = Φ_Λ(a_1,…,a_{n−1},w).

Centring at ā: Σ_{j<n} a_j d_j + w d_n = ā·tr Λ + Σ_{j<n}(a_j−ā)d_j + (w−ā)d_n, so with ζ = w − ā,

  g(ā+ζ) = e^{inā λ̄} · E exp(i Y_a + i ζ d_n),  Y_a = Σ_j w_j d_j,  w = (a_1−ā,…,a_{n−1}−ā, 0).

Here Σ_j w_j = 0 and ‖w‖² = (n−1)s_a² ≤ n s_a², so Lemma 4.6 / Proposition 5.7 apply with s = s_a.

* Lower bound at the centre: Prop. 5.7(c) gives |E e^{iY_a}| ≥ 1 − B(s_a), B(s) = (10/3)s²(1+e^{16s²})^{1/2}, so
  |g(ā)| ≥ |e^{inā λ̄}|(1 − B(0.1)) > 0 (B is increasing in s). In particular g ≢ 0, and Lemma 4.5 gives
  p(w) = C ∏_{j<n}(w−a_j) g(w), C ≠ 0. Hence N_p(D(ā,R)) ≤ (n−1) + N_g(D(ā,R)).
* Upper bound on |ζ| = eR: d_n is a convex combination of the λ_k, so |d_n| ≤ 1 and
  |exp(iY_a + iζd_n)| = exp(−Im Y_a − Im(ζ d_n)) ≤ e^{|ζ|} e^{−Im Y_a}. By Prop. 5.7(a) (ω = i, θ = 1),
  E e^{−Im Y_a} ≤ e^{4s_a²}. So max_{|ζ|=eR}|g(ā+ζ)| ≤ |e^{inā λ̄}| e^{eR+4s_a²}.
* Jensen's formula for g on the circle |w−ā| = eR (g(ā) ≠ 0): each zero in D(ā,R) contributes log(eR/|z−ā|) > 1, zeros
  in the annulus contribute ≥ 0, so

  N_g(D(ā,R)) ≤ log( max_{|w−ā|=eR}|g| / |g(ā)| ) ≤ eR + 4s_a² − log(1 − B(s_a)) ≤ eR + 0.04 − log(1 − B(0.1)).

Interval arithmetic (mpmath.iv, 40 digits; `/tmp/aud2/my_constants.py`): B(0.1) = 0.04914277…, and
0.04 − log(1 − B(0.1)) = 0.09039136 < 0.0904. Hence N_p(D(ā,R)) ≤ (n−1) + eR + 0.0904 for every R > 0. **Theorem 7.1(b) is
correct** (it rests on Prop. 5.7, which I check separately below). Margin: 8.6·10⁻⁶ — tight but rigorous.
For comparison, the same Jensen argument with Lemma 5.2 instead of Prop. 5.7 gives log(B_2(0.1)/β(0.1)) <
log(1.2856/0.9755) = 0.27605 < 0.28 (Theorem 7.1(a)), and log(1.1247/0.9965) = 0.12103 < 0.13 for s_a ≤ 0.05.

### 2(b) Remark 6.2(1): no other zero in D(a, 0.29√n) for every n ≥ 2

* n = 2: p ∈ 𝓔_2 with a zero; after merging, p has two frequencies (one frequency gives no zeros), and its zeros form an
  arithmetic progression of simple zeros with step 2π/|λ_1−λ_2| ≥ π (proof of Prop. 2.3). So the nearest other zero is at
  distance ≥ π > 0.29√2 ≈ 0.410. (The contour bound itself fails for n = 2: F(2) ≈ 2.64 > 1.)
* n ≥ 3: Theorem 6.1(i) gives p(a+u) = C u^{n−1} φ(u); the other zeros are the zeros of φ_0(u) = e^{−iuλ̄}φ(u). The proof of
  6.1(iii) uses only n ≥ 3 at one place: ρ = (n−1)/r > 2, which holds since 2c√n < n−1 for n ≥ 3 (c = 0.29: 1.0046 < 2
  at n = 3, and (n−1)/√n increases). Every other step (|μ_k| ≤ 2 < ρ, Σμ_k = 0, Σ|μ_k|² ≤ n, the series for h,
  |e^h−1| ≤ e^{|h|}−1, the Bessel average I_0(rρ), Robbins' bound and I_0(x) ≤ e^x√(π/(8x))) is valid for every n ≥ 2.
  I re-derived: (n−1)!(n−1)^{1−n}I_0(n−1) ≤ √(2πm)e^{−m}e^{1/(12m)}·e^m√(π/(8m)) = (π/2)e^{1/(12m)}, m = n−1; and
  1−cos θ = 2sin²(θ/2) ≥ 2θ²/π² on [0,π] (Jordan). So |φ_0(u)−1| < F(n) for 0 < |u| < 0.29√n, n ≥ 3.
* Monotonicity: for n ≥ 3, n/(n−1) and √n/(n−1) decrease (d/dn[√n/(n−1)] = −(n+1)/(2√n(n−1)²) < 0) and
  1 − 2c√n/(n−1) > 0, so H̄_n and F(n) decrease. Interval arithmetic: F(3) = 0.342866… < 0.343 < 1 (also F(4) = 0.2093,
  F(63) = 0.07553 > 0.0755 > F(64) = 0.07544, consistent with the threshold n ≥ 64 in 6.1(iii)).
* Hence φ_0(u) ≠ 0 for 0 < |u| < 0.29√n (and φ_0(0) = 1). **Remark 6.2(1) is correct for every n ≥ 2** (the
  quantitative bound |φ_0 − 1| < 0.0755 of 6.1(iii) of course still needs n ≥ 64; for 3 ≤ n ≤ 63 one gets < F(n) ≤ 0.343).

### 2(c) §8: Proposition 8.1, (8.2), Question 8.2 (statements read; arguments not yet read)

**Proposition 8.1** (fixed ε > 0; (P′) for some δ ⟺ ∃K: N_p(D(z_0,r)) ≤ (n−1)+Kr for all n, p, z_0 and 1 ≤ r ≤ εn).
"⟹": K = 1/δ. "⟸": split r > 0 into four cases.
1. r < 0.26: N_p ≤ n−1 by Corollary 5.4 (Hayman's 0.025 would also do, with 0.025 in place of 0.26 below).
2. r > εn: then n−1 < r/ε, and Voorhoeve's bound (or Corollary 3.4(a) with ε′ = 1, or Nazarov's 4(n−1)+7r) gives
   N_p ≤ 2(n−1) + C_1 r < (n−1) + (1/ε + C_1) r.
3. 1 ≤ r ≤ εn: the hypothesis.
4. 0.26 ≤ r < 1 and r ≤ εn: if εn ≥ 1, monotonicity in the radius and the hypothesis at radius 1 give
   N_p ≤ (n−1) + K ≤ (n−1) + (K/0.26) r. **If εn < 1 the hypothesis says nothing at radius 1** (the range [1, εn] is
   empty); then n < 1/ε and N_p ≤ 2(n−1) + C_1 r < (n−1) + 1/ε + C_1 r ≤ (n−1) + (1/(0.26ε) + C_1) r.
So δ^{-1} = max{K/0.26, 1/(0.26ε) + C_1} works; **Proposition 8.1 is true**. A proof must treat n < 1/ε (equivalently
handle 0.26 ≤ r < 1 without using the hypothesis at r = 1 when εn < 1) — to be compared with the paper.

**(8.2) is necessary for (P)**: (P′) at r = 1 gives excess ≤ 1/δ. Also (8.1) ⟹ (8.2): r = 1 for n ≥ 1/ε, and excess
≤ (n−1) + 4/π < 1/ε + 2 for n < 1/ε (Voorhoeve). Correct ("weakest case" is informal but fine).

**Question 8.2 ⟹ (8.2)**: let N_p(D(z_0,1)) ≥ n (n ≥ 2; for n = 1 there are no zeros). Take n−1 of these zeros (with
multiplicity) as a. Then s_a² ≤ (1/(n−1))Σ|a_j − z_0|² < 1 and |ā − z_0| < 1, so D(z_0,1) ⊂ D(ā,2) and
N_p(D(z_0,1)) ≤ N_p(D(ā,2)) ≤ (n−1) + 3K. So the supremum in (8.2) is ≤ 3K. **Correct.**

**Question 8.2 ⟹ (P)?** I do not see such an implication: for r ≫ 1 a disc with (n−1)+m zeros, m ≤ n−1, need not
contain n−1 zeros of RMS spread ≤ 1 (zeros spread with uniform density in D(z_0,r) give spread ≍ r for any n−1 of them),
and covering D(z_0,r) by unit discs multiplies n−1 by the number of discs. Question 8.2 gives (P′) only for r ≤ 1
(with Theorem A for r < 0.26: N_p ≤ (n−1)+3K ≤ (n−1)+(3K/0.26)r for 0.26 ≤ r ≤ 1). Whether the paper claims more is
checked below.

**Jensen-type remark (expected form)**: for s_a ≤ 1, Prop. 5.7(a) gives the *uniform upper* bound
max_{|w−ā|=ρ}|g(w)| ≤ |e^{inā λ̄}| e^{ρ+4} (no use of the cluster being small beyond s_a ≤ 1). So by Lemma 4.5 and Jensen
centred at a point w_0 ∈ D̄(ā,1), a lower bound |g(w_0)| ≥ e^{−K′}|e^{inā λ̄}| would give
N_p(D(ā,R)) ≤ (n−1) + e(R+1) + 4 + K′, i.e. Question 8.2, whenever g ≢ 0 (Lemma 4.5 needs g ≢ 0). As an implication this
is correct. Caveat to compare with the paper: such an absolute lower bound cannot hold near configurations a with
g ≡ 0 (if any exist with s_a < 1), since g depends continuously on a; so the remark can only be a sufficient condition.

### 4.4 Comparison with the paper's arguments (written after reading them)

- **2(a), Theorem 7.1(b), line 651.** Same argument and same constants as mine. The paper cites the upper bound
  E e^{−Im Y_a} ≤ e^{4s²} through "e^{|w|+0.04}", which is exactly my bound at s = 0.1. Agreement. A minor slip in my
  own text: in the last sentence of 2(a), the two logarithms are 0.27603 and 0.12102, not 0.27605 and 0.12103. The
  conclusions (< 0.28 and < 0.13) are unchanged.
- **2(b), Remark 6.2(1), line 559.** Same argument as mine: n = 2 through Proposition 2.3, and n ≥ 3 through
  ρ > 2 ⟸ 2c√n < n−1 together with F(3) < 0.343. The paper does not repeat at line 559 that F is decreasing for n ≥ 3,
  which it proved at line 553 (O4). Agreement.
- **2(c), Proposition 8.1, line 676.** The paper handles the case εn < 1, which I flagged, correctly. Its "otherwise"
  branch is εn < max{r,1} ≤ r/0.26 (valid since r ≥ 0.26), and there Corollary 3.4(a) gives
  N_p < (n−1)+εn+C(ε)r ≤ (n−1)+(1/0.26+C(ε))r. Together with the case "εn ≥ 1 and r ≤ εn", this gives
  1/δ = max{K,1}/0.26+C(ε). I used Voorhoeve's bound instead of Corollary 3.4(a); the two routes are equivalent.
  Agreement.
- **(8.2), line 679.** Correct as a necessary condition. "Weakest case of (8.1)" is informal, but (8.1) ⟹ (8.2) holds
  as shown in my derivation.
- **Question 8.2 ⟹ (8.2), line 689.** Identical to my argument, with 3K. Agreement.
- **Question 8.2 and (P).** The paper does **not** claim that Question 8.2 implies (P). It claims this for the
  strengthened question (s_a ≤ r and K(r+R), for all r ≥ 1). That claim is correct:
  - If D(z_0,r), r ≥ 1, contains n zeros, choose n−1 of them as a. Then s_a < r and D(z_0,r) ⊂ D(ā,2r), so
    N_p(D(z_0,r)) ≤ (n−1)+3Kr.
  - This gives (8.1), and hence (P) by Proposition 8.1.

  My pre-reading doubt concerned only the unstrengthened question, so it does not apply to the paper. Note that the
  strengthened question is equivalent to (P′), since (P′) gives it with K = 1/δ. It is therefore a reformulation rather
  than a reduction (O1).
- **"Positive for s_a ≤ 0.26" (line 689).** Correct, with K = 3.06 from the remark after Theorem 7.1. Proposition 5.7
  gives more (O1).
- **Jensen remark, line 691.** As an implication it is correct. |g(w)| ≤ B₂(1)e^{|w|} for s_a ≤ 1 (B₂ is increasing in
  s). Jensen is applied centred at w₀ on the circle of radius e(R+1), with D(0,R) ⊂ D(w₀,R+1). Lemma 4.5 needs g ≢ 0,
  which follows from g(w₀) ≠ 0. Three points:
  - (i) "What fails for s_a > 0.267 is our lower bound for |g(0)|" is inaccurate. Proposition 5.7(c), which the paper
    itself uses in Theorem 7.1(b), gives |g(0)| ≥ 1−B(s_a) > 0 for all s_a ≤ 0.3358 (B(0.3358) = 0.99977931). The
    value 0.267 is only how far Lemma 5.2 reaches: β(0.267) > 0.0051 is certified, and numerically β(0.268) < 0. This
    is R2.
  - (ii) The remark takes w₀ ∈ D(0,1) but asks for a lower bound on max_{|w|≤1}|g|, which is attained on |w| = 1. The
    Jensen bound holds verbatim for |w₀| ≤ 1 (O2).
  - (iii) The caveat I anticipated is not mentioned in the paper. Suppose some configuration has g ≡ 0 and s_a < 1. g
    depends continuously on (a, λ), uniformly for |w| ≤ 1. So max_{|w|≤1}|g| would be arbitrarily small for nearby
    nondegenerate configurations, and the hoped-for absolute lower bound would be false. Restricting to "a for which
    g ≢ 0" does not avoid this.
    - For n = 3 no such configuration exists. g ≡ 0 forces e^{iλ_k(a₂−a₁)} to be independent of k, hence
      |a₂−a₁| ≥ 2π and s_a ≥ π; and a₁ = a₂ is impossible.
    - Numerical probe (evidence only; Nelder–Mead, 25 random starts each, s_a ≤ 1): the smallest values of
      max_{|w|≤1}|g| found were 0.84 for n = 3, 0.72 for n = 4 and 0.77 for n = 5. So the route is not obviously
      blocked for small n. (O2)

## 5. Required changes

**R1 — Theorem 5.8 statement (lines 503–505).**

Problem: Read literally, "Theorem 5.3 … hold[s] with 0.3358 in place of 0.26" includes the quantitative claim
|Φ_Λ(x)| > 0.127|e^{in x̄ λ̄}| for s(x) ≤ 0.3358. That claim is not proved. The proof gives only
|e^{−in x̄ λ̄}Φ_Λ(x) − 1| < 0.99978, i.e. |Φ_Λ(x)| > 2.2·10⁻⁴|e^{in x̄ λ̄}|. The route through Lemma 5.2 fails beyond
s ≈ 0.2675 (numerically β(0.268) < 0).

Replace line 504 by:
```latex
Let $n\ge2$, let $\lambda\in\CC^n$ have distinct entries with $|\lambda_k|\le1$, and let $x\in\CC^n$ with $s(x)\le0.3358$. Then $|e^{-in\bar x\bar\lambda}\Phi_\Lambda(x)-1|<0.99978$; in particular $|\Phi_\Lambda(x)|>2.2\cdot10^{-4}\,|e^{in\bar x\bar\lambda}|>0$. Consequently, the second statement of Theorem~\ref{thm:rms}, Corollary~\ref{cor:disc} and the displayed inequality of Corollary~\ref{cor:further} hold with $0.3358$ in place of $0.26$.
```
The proof (lines 507–508) can stay as it is.

**R2 — §8, line 691.**

Problem: The clause "what fails for $s_a>0.267$ is our lower bound for $|g(0)|$" contradicts Proposition 5.7(c). The
paper uses that result in Theorem 7.1(b), and it gives |g(0)| ≥ 1−B(s_a) > 0 for all s_a ≤ 0.3358.

Replace that clause by:
```latex
what fails for larger $s_a$ is our lower bound for $|g(0)|$: Lemma~\ref{lem:conc} gives $|g(0)|\ge\beta(s_a)>0$ only for $s_a\le0.267$, and Proposition~\ref{prop:sun}(c) gives $|g(0)|\ge1-B(s_a)>0$ only for $s_a\le0.3358$
```
The rest of the sentence is unchanged. For a consistent extension of line 689, see O1(b).

**R3 — Theorem B(b) is stated with an unnecessary restriction and is superseded by the paper's own Theorem 5.8
(abstract line 53; Theorem B lines 131 and 135; insertion before line 140).**

Problem: The abstract and Theorem B(b) state "no other zero in D(a,0.29√n)" only for n ≥ 64. Remark 6.2(1) proves it
for every n ≥ 2. Moreover, Theorem 5.8 with Corollary 5.5 gives the larger radius 0.3358n/√(n−1) for every n ≥ 2
(Remark 6.2(2)). The introduction presents (b) as a separate main result without saying either. Changes:
- Line 53 (abstract): change "moreover $p$ has no other zero in $D(a,0.29\sqrt n)$ when $n\ge64$, and none in
  $D(a,n/40)$ when $n\ge117$" to "moreover $p$ has no other zero in $D(a,0.29\sqrt n)$, and none in $D(a,n/40)$ when
  $n\ge117$".
- Line 135: change to `\item[(b)] $p$ has no zero in $D(a,0.29\sqrt n)$ other than $a$;`.
- Line 131: change the theorem's attribution to
  `[Theorems~\ref{thm:fold}, \ref{thm:saddle} and Remark~\ref{rem:smalln}]`.
- Insert before line 140:
```latex
Part~(b) is Theorem~\ref{thm:fold}(iii) for $n\ge64$ and Remark~\ref{rem:smalln}(1) for $2\le n\le63$. It also follows from the refinement of Theorem~A: by Theorem~\ref{thm:sun} and Corollary~\ref{cor:further}, $p$ has no zero other than $a$ in $D(a,0.3358\,n/\sqrt{n-1})\supset D(a,0.29\sqrt n)$ (Remark~\ref{rem:smalln}(2)). What the contour argument adds is the quantitative bound $|e^{-iu\bar\lambda}\varphi(u)-1|<0.0755$ of Theorem~\ref{thm:fold}(iii).
```

**R4 — literature remark on Rahman–Stankiewicz (line 114; also line 129).**

Problem: The paper says "we did not find an improvement of Theorem 7 of [Ha]". However, Hayman derives the constant
0.025 of his Theorem 7 (the case n > 36) from his Theorem 6 [Ha, p. 130]: the radius is n^{1/2}t₀/(e√20) with
t₀ = α/(2Δn^{1/2}), α = (√5−1)/2, which gives α/(4e√5) ≈ 0.02542 ≈ 1/39.34. Rahman and Stankiewicz
[RS, pp. 166–167] explicitly replace Hayman's Theorem 6 by their Theorem 6′, which has the same hypotheses and the
radius t₀√n/(e√10).
Hayman's own deduction then gives (√5−1)/(4e√10) = 0.035949… > 0.0359 (I certified this value in interval
arithmetic). RS do not state this improvement explicitly, but it is immediate. The paper's 0.26 still improves on it,
by a factor of about 7.

- At the end of line 114, replace "Rahman and Stankiewicz \cite{RS} improved several constants of \cite{Ha} by a factor
  of about $\sqrt2$; we did not find an improvement of Theorem~7 of \cite{Ha}." by:
```latex
Rahman and Stankiewicz \cite{RS} improved several constants of \cite{Ha} by a factor of $\sqrt2$; in particular, their Theorem~6$'$ has $e\sqrt{10}$ in place of $e\sqrt{20}$ in \cite[Theorem~6]{Ha}, and Hayman's deduction of the constant $0.025$ from his Theorem~6 \cite[p.~130]{Ha} then gives $(\sqrt5-1)/(4e\sqrt{10})>0.0359$ in place of $(\sqrt5-1)/(8e\sqrt5)\approx0.0254$. We did not find a further improvement of Theorem~7 of \cite{Ha}.
```
- Line 129: change "Hayman's Theorem~7 gives $0.025$." to "Hayman's Theorem~7 gives $0.025$, and $0.0359$ with the
  refinement of Rahman and Stankiewicz (Section~\ref{sec:known})."

The abstract's "This improves the constant $0.025$ in a theorem of Hayman (1973)" remains true and may stay (see O7).

## 6. Optional suggestions

- **O1 (line 689).**
  - (a) Note that the strengthened version of Question 8.2 (s_a ≤ r, K(r+R), for all r ≥ 1) is equivalent to (P′),
    since the converse holds with K = 1/δ. It is a reformulation of (P), not a reduction.
  - (b) After "the answer is positive for $s_a\le0.26$", add: "and the argument of Theorem 7.1(b) with s = s_a gives
    $N_p(D(\bar a,R))\le(n-1)+eR+4s_a^2-\log(1-B(s_a))\le(n-1)+eR+8.87$ for $s_a\le0.3358$". The value is
    4(0.3358)²−log(1−B(0.3358)) = 8.86978…, which I certified in interval arithmetic. It could be added to
    `sun_constants.py`.
- **O2 (line 691).**
  - Write w₀ ∈ D̄(0,1), to match the maximum over |w| ≤ 1.
  - Add the caveat from §4.4(iii): an absolute lower bound for max_{|w|≤1}|g| over nondegenerate configurations with
    s_a ≤ 1 can hold only if no configuration with g ≡ 0 and s_a < 1 exists. For n = 3 there is none, since degeneracy
    forces s_a ≥ π.
- **O3 (line 654).** With Proposition 5.7 instead of Lemma 5.2, the constant 3.06 for s_a ≤ 0.26 improves to 0.865:
  4(0.26)²−log(1−B(0.26)) = 0.86426, with B(0.26) = 0.44781 already printed by `sun_constants.py`.
- **O4 (line 559).** Write "since $F$ is decreasing on $n\ge3$ (proof of (iii)), $F(n)\le F(3)<0.343<1$" to make the
  monotonicity step explicit.
- **O5 (line 417 and §9, line 701).** The script applies the Riemann sums up to the last dyadic grid point T_end ≤ 40,
  and the tail bound e^{−T_end} from there, after rechecking the tail condition. The text says "beyond t = 40". The
  difference is harmless, but "beyond the last grid point (at most 40)" would be exact. §9 could also say that
  `concentration_constants.py` certifies β(0.267) > 0 and the constant 3.06 of the remark after Theorem 7.1.
- **O6 (line 289).** "and $C(\eps)$ grows exponentially in $1/\eps$" → "and in this method $C(\eps)$ grows
  exponentially in $1/\eps$".
- **O7 (abstract, line 53).** Optionally mention the refinement 0.3358 in item (1), and the Rahman–Stankiewicz value
  0.0359 in the comparison with Hayman.
- **O8 (line 168, novelty).** After R3, the novelty sentence could add that part (b) of Theorem B is also a
  consequence of Theorem 5.8.

## Re-review (round 1)

Version checked: `main.tex` md5 ecc1437b8fcde7c068700461dcb888a8 (778 lines) and `main.pdf` md5
15d16723649ff1c37d212d75e5812386 (15 pp.), as committed. `code/` has not changed since the audited commit, and all 12
md5 sums are as before. I compared the revised `main.tex` with the audited version (md5 b6dc0a4b…, 776 lines) by a
line diff and read every changed passage in context. I also read `REVISIONS.md` and `AUDIT_paper_1.md`. Line numbers
in this section refer to the revised `main.tex`; theorem numbers are those of the compiled PDF (Corollary 5.4 is the
disc statement, Corollary 5.5 the displayed inequality). Scratch work is in `/tmp/aud2/rr1`.

### Verdict: **PASS WITH MINOR REVISIONS**

R1–R3 and audit 1's R1 are applied correctly. The optional changes are correct, and no new mathematical claim was
added. The build, the PDF, the metadata and the writing rule are in order.

One change remains required, R4′ below. It corrects the value 0.0359 that I supplied in R4. Hayman's proof with the
refinements of Rahman and Stankiewicz gives 0.0508, not 0.0359, because their Lemma A′ also applies to the coefficient
bound in Hayman's deduction.

### R1–R4

- **R1 (Theorem 5.8, l. 506; proof, l. 510): applied correctly.**
  - The statement now claims three things for s(x) ≤ 0.3358: |e^{−in x̄ λ̄}Φ_Λ(x) − 1| < 0.99978 and
    |Φ_Λ(x)| > 2.2·10⁻⁴|e^{in x̄ λ̄}|; the non-vanishing statement; and Corollary 5.4 and the displayed inequality of
    Corollary 5.5 with 0.3358.
  - The first claim is Proposition 5.7(c) with s = 0.3358, applied to the Y of (4.2). There Σ_j(x_j − x̄) = 0 and
    ‖x − x̄‖² = n s(x)² ≤ n(0.3358)². The rest follows exactly as for Theorem 5.3 and Corollaries 5.4 and 5.5.
  - The unproved bound 0.127 is no longer claimed.
  - I reran `code/sun_constants.py` from a copy, and its output is byte-identical to `sun_constants.txt`. It gives
    B(0.3358) ∈ [0.9997793067, 0.9997793067] < 0.99978, so 1 − B(0.3358) > 2.2069·10⁻⁴ > 2.2·10⁻⁴.
  - The other places that cite Theorem 5.8 (l. 129, 140, 563, 693, 696) use only the radius 0.3358 or the bound
    1 − B(0.3358).
- **R2 (§8, l. 693): applied correctly.**
  - The new text says that "what we lack for $s_a>0.3358$ is a lower bound for $|g(0)|$". It then gives
    |g(0)| ≥ β(0.267) > 0 for s_a ≤ 0.267 (Lemma 5.2) and |g(0)| ≥ 1 − B(0.3358) > 2.2·10⁻⁴ for s_a ≤ 0.3358
    (Proposition 5.7(c)).
  - Both bounds hold. With ā = 0, g(0) = E e^{iY} for w = (a_1, …, a_{n−1}, 0), where Σ_j w_j = 0 and
    ‖w‖² = (n−1)s_a² ≤ n s². This holds with s = 0.267 and with s = 0.3358, so no monotonicity in s is needed.
  - `concentration_constants.txt` prints β(0.267) > 0.
  - "What we lack" is accurate: B(s) < 1 holds slightly beyond 0.3358, and the text claims nothing there.
- **R3 (Theorem B(b)): applied correctly at all four places.**
  - The four places are the abstract (l. 53), the attribution (l. 131, "Theorem 6.1, Remark 6.2, Theorem 6.3"),
    part (b) (l. 135), and the new paragraph after Theorem B (l. 140).
  - "n ≥ 64" now occurs only together with the quantitative bound 0.0755 (l. 140 and l. 526), which needs it.
  - The new paragraph is correct. φ is the function of Theorem 6.1(i), φ(u) = E e^{iu⟨t,λ⟩}, so φ(0) = 1, and λ̄ is
    the mean of the frequencies, as at l. 362.
  - For the larger radius, take s_a = 0 in the displayed inequality of Corollary 5.5 with 0.3358. A zero w ≠ a then
    needs |w − a| > 0.3358 n/√(n−1) ≥ 0.3358√n > 0.29√n, as stated in Remark 6.2(2).
- **R4 (l. 53, 114, 129): applied as I specified, but my value 0.0359 is too small; see R4′.**
  - The statements in the revised text are literally true, and no improvement factor is overstated. The paper states
    no factor for its own constants, and "by a factor of about √2" for the constants of [RS] is accurate.
  - However, Hayman's deduction can use both refinements of [RS], not only Theorem 6′. I checked the steps below on
    the page images of both papers.
  - [Ha, p. 129]: Hayman bounds the coefficients of P(D) = ∏(D − ω′_ν) by his Lemma 1: |b_k| ≤ Δ′^k n^{k/2} for
    k ≥ 2, where Δ′ ≤ 2Δ and b₁ = 0. On p. 130 he takes t₀ = α/(2Δn^{1/2}) with α = (√5−1)/2, so that
    Σ t₀^k|b_k| < Σ_{k≥2} α^k = 1. Theorem 6 then gives the radius n^{1/2}t₀/(e√20) = α/(4e√5Δ).
  - [RS, p. 166]: their Lemma A, (1.3)–(1.4), is Hayman's Lemma 1 word for word. Their Lemma A′, (1.5), improves the
    conclusion to |b_k| ≤ (√(n/2))^k ρ₀^k for k > 1. It is proved in [RS] as Theorem 1 (the equivalent form (1.8),
    p. 167), by induction on k with a separate argument for n = 2, 3, and it is sharp for k = 2.
  - So on p. 129 one may use |b_k| ≤ (2Δ)^k(n/2)^{k/2} = (Δ√(2n))^k and take t₀ = α/(Δ√(2n)). Theorem 6′, with
    radius t₀√n/(e√10), then gives at most n − 1 zeros in |z − z₀| ≤ α/(e√20Δ) = (√5−1)/(4e√5Δ).
  - In interval arithmetic (mpmath.iv, 40 digits), (√5−1)/(4e√5) = 0.0508396883… > 0.0508. This is exactly twice
    Hayman's (√5−1)/(8e√5) = 0.0254198…. Either refinement alone gives (√5−1)/(4e√10) = 0.0359490…, the value now
    in the paper.
  - Consequently "We did not find a further improvement of Theorem 7 of [Ha]" (l. 114) is inaccurate, because the
    further factor √2 is in [RS] itself. The abstract and l. 129 present 0.0359 as the value obtained with the
    refinement of [RS], while the same paper gives 0.0508.
  - RS's Theorem 2 also has sharp bounds for k ≤ 4: |b₂| ≤ n/2, |b₃| ≤ n/3, |b₄| ≤ (n² ± 2n)/8. Inserting them as
    well would improve the deduced value slightly; my numerical estimate is about 0.055 for n ≥ 37. That would be a
    new optimization rather than one of RS's stated refinements. So the replacement text below names the two results
    it inserts and claims no optimality.

### Audit 1's R1

Applied correctly (l. 693). It is the same point as my R2. The threshold is now 0.3358, Proposition 5.7(c) is cited,
and the β-bound of Lemma 5.2 is named with its range. This also settles audit 1's O5.

### Optional changes

- **O1(a) (l. 691): correct.** (P′) gives N_p(D(ā,R)) ≤ (n−1) + R/δ ≤ (n−1) + (r+R)/δ for every a, so the
  strengthened question follows from (P′) with K = 1/δ. Together with the direction already in the text, this makes
  it a reformulation of (P). The added "to Question 8.2" removes an ambiguity that the new clause would otherwise
  create.
- **O2(i) (l. 693): correct.** For |w₀| ≤ 1, D(0,R) ⊂ D(w₀,R+1). Jensen's formula on |w − w₀| = e(R+1), where
  |g| ≤ B₂(1)e^{1+e(R+1)}, gives the displayed bound unchanged.
- **O4 (l. 561): correct.** F is decreasing for n ≥ 3, because n/(n−1), √n/(n−1) and e^{1/(12(n−1))} decrease and
  1 − 2c√n/(n−1) > 0. Also F(3) ≤ 0.34286616 (`contour_constants.txt`).
- **O5 (l. 419 and l. 703): correct, and matches the script.**
  - The last grid point is T = t* + 8 + ⌊256(32 − t*)⌋/256 ∈ (40 − 1/256, 40], and the grid is dyadic.
  - The tail bound ∫_T^∞ e^{−t}dt is used after the tail condition is rechecked at T.
  - The script prints every check listed at l. 703: β(0.267) > 0, 3.06 at s = 0.26, 0.28 at s = 0.1, 0.13 at
    s = 0.05, and δ > 0.1535.
- **O6 (l. 291): correct.**
- **O7, second half (abstract, l. 53):** the form is correct, but the value must become 0.0508 (R4′). The first half
  was not applied, and the reason given is acceptable.
- **Audit 1's O3 (l. 701): correct.** `concentration_constants.py` used 32.1 s of CPU time here (55 s of wall time on
  a loaded machine). The other five scripts took 0.2–5.1 s each.
- The suggestions not applied (my O1(b), O2(ii), O3 and O8; audit 1's O1, O2 and O4) are optional, and the reasons
  given in `REVISIONS.md` are acceptable.
- **No new mathematical claim.** Every changed statement restates, or follows immediately from, results already proved
  in the paper:
  - the explicit bound in Theorem 5.8;
  - the paragraph after Theorem B;
  - the two lower bounds for |g(0)| in §8;
  - F(n) ≤ F(3) in Remark 6.2(1);
  - the converse in §8.

  The one exception is the literature consequence δ = 0.0359 (l. 114). It is true, but R4′ must update it.

### Build, PDF, metadata, writing rule

- **Build.** Three pdflatex passes on a copy in `/tmp/aud2/rr1/build` each exit with 0 and give 15 pages. There are
  no warnings, no undefined references or citations, and no overfull or underfull boxes. The only "warning" string in
  the log is the `infwarerr` banner, and the PDF text contains no "??".
- **PDF currency.** The pdftotext outputs of the rebuilt PDF and of the committed PDF are identical. The two files are
  byte-identical once /CreationDate, /ModDate and /ID are removed. So the committed PDF is current.
- **Metadata.** The Title is unchanged. The Author is exactly "Curated by Paata Ivanisvili", and Creator and Producer
  are empty.
- **Writing rule.** A case-insensitive search of `main.tex` and of the PDF text finds only two hits: the prescribed
  acknowledgment sentence, and the false positive "Mathematical" in the DLMF entry. The acknowledgment is at l. 712,
  the last line before the bibliography (which starts at l. 714); this report does not reproduce it. `REVISIONS.md`
  and `STATUS.md` contain only generic words.
- **Code.** All six scripts were rerun from a copy. Each exits with 0, and every output is byte-identical to the
  committed `.txt` file.

### Required change R4′ (replaces the value 0.0359 from my R4)

- **l. 114.** Replace the text from "They do not discuss Theorem~7 of \cite{Ha}, but" to the end of the item
  ("…improvement of Theorem~7 of \cite{Ha}.") by:
```latex
They do not discuss Theorem~7 of \cite{Ha}. Hayman deduces the constant $0.025$ \cite[pp.~129--130]{Ha} from his Lemma~1 and his Theorem~6. Their Lemma~A$'$ is \cite[Lemma~1]{Ha} with $(n/2)^{k/2}$ in place of $n^{k/2}$, and their Theorem~6$'$ has the same hypotheses as \cite[Theorem~6]{Ha}, with $e\sqrt{10}$ in place of $e\sqrt{20}$. With these two results, Hayman's deduction gives $(\sqrt5-1)/(4e\sqrt5)>0.0508$ in place of $(\sqrt5-1)/(8e\sqrt5)\approx0.0254$. So the case $l=1$ holds with $\delta=0.0508$. We did not find a further improvement of Theorem~7 of \cite{Ha}.
```
- **l. 129.** Change "or $0.0359$ with the refinement of Rahman and Stankiewicz" to "or $0.0508$ with the
  refinements of Rahman and Stankiewicz".
- **l. 53 (abstract).** Change "and the value $0.0359$ that his proof gives with a refinement of Rahman and
  Stankiewicz (1974)" to "and the value $0.0508$ that his proof gives with the refinements of Rahman and Stankiewicz
  (1974)".
- **Afterwards.**
  - Recompile with three pdflatex passes and commit the new `main.pdf`.
  - In `STATUS.md` (l. 22, 30 and 76), replace 0.0359 by 0.0508 and mention Lemma A′ next to Theorem 6′.
  - Nothing else needs to change. The paper's 0.26 and 0.3358 still improve on 0.0508, and the paper states no
    improvement factor and need not state one.

## Re-review (round 2)

Version checked: `main.tex` md5 2b9e69e521b93df3c9033f6daef94595 (778 lines, commit a3be133) and `main.pdf` md5
6596f0f401912ec412d92a49c2451482 (15 pp.). I compared it with the round-1 version (md5 ecc1437b…, commit a5f798f) by a
line diff and a word-level diff. Scratch work is in `/tmp/aud2/rr2`.

### Verdict: **PASS**

### R4′ is the only change, and it is worded correctly

- **Only R4′ changed.** The diff consists of exactly three changed lines, l. 53, 114 and 129. No line was added or
  removed, and "0.0359" no longer occurs in `main.tex`. In the paper directory, `code/` did not change in round 2.
- **l. 53 (abstract)** now reads "This improves the constant $0.025$ in a theorem of Hayman (1973), and the value
  $0.0508$ that his proof gives with the refinements of Rahman and Stankiewicz (1974)." This is correct.
- **l. 114** is correct.
  - It quotes Lemma A′ [RS, (1.5)] exactly: |b_k| ≤ (√(n/2))^k ρ₀^k for k > 1. It presents the lemma as the
    improvement of the coefficient bound of [Ha, Lemma 1] that Hayman uses on p. 129.
  - Theorem 6′ is described as before (the same hypotheses as [Ha, Theorem 6], with e√10 in place of e√20).
  - The value is stated correctly: "With both refinements, Hayman's deduction … [Ha, pp. 129–130] gives
    (√5−1)/(4e√5) > 0.0508 in place of (√5−1)/(8e√5) ≈ 0.0254", with δ = 0.0508.
  - This agrees with the page images of [Ha, pp. 129–130] and [RS, pp. 166–167], and with my interval-arithmetic
    value (√5−1)/(4e√5) = 0.0508396883… (round 1).
  - "We did not find a further improvement of Theorem 7 of [Ha]" is now accurate.
- **l. 129** now reads "or $0.0508$ with the refinements of Rahman and Stankiewicz". This is correct.
- **No overstated improvement factor.** The only factor in the text is RS's "about √2" for their own constants, which
  is accurate. The paper states no factor for its own constants. The factors 5.1 and 6.6 in `REVISIONS.md` are
  correct and do not appear in the paper.
- **Typesetting.** The rendered page 2 shows the new sentence correctly typeset.
- **`STATUS.md`.** Rows l. 22, 30 and 76 now say 0.0508, with Lemma A′. The value 0.0359 remains only in dated
  audit-log entries.

### Build, PDF, metadata

- **Build.** Three pdflatex passes on a copy in `/tmp/aud2/rr2/build` each exit with 0 and give 15 pages. There are
  no warnings, no undefined references or citations, and no overfull or underfull boxes. The only "warning" string in
  the log is the `infwarerr` banner, and the PDF text contains no "??".
- **PDF currency.** The pdftotext outputs of the rebuilt PDF and of the committed PDF are identical. The two files are
  byte-identical once /CreationDate, /ModDate and /ID are removed. So the committed PDF is current.
- **Metadata unchanged.** The Title is as before. The Author is exactly "Curated by Paata Ivanisvili", Creator and
  Producer are empty, and there is no XMP stream.
- **Writing rule.** The only hits are the prescribed acknowledgment line and the false positive "Mathematical" in the
  DLMF entry. The acknowledgment is still at l. 712, the last line before the bibliography (which starts at l. 714).

### Optional (no change needed)

At l. 114, b_k and ρ₀ are the notation of [Ha, Lemma 1] and are not defined in the paper. Writing "with $(n/2)^{k/2}$
in place of $n^{k/2}$" instead of the displayed bound would avoid the undefined symbols.

## Re-review (round 3)

Version checked: `main.tex` md5 a7c76bdf591eba4a3a9462ac78e475ba (778 lines, commit b0f9b5b) and `main.pdf` md5
b6c307ecd5df2ee9f61fec7c58a9cfa8 (15 pp.). I compared it with the round-2 version (md5 2b9e69e5…, commit a3be133) by a
line diff and a word-level diff. Scratch work is in `/tmp/aud2/rr3`.

### Verdict: **PASS**

- **Only change.** The only changed line is l. 114, and no line was added or removed. Within that line, only one
  clause changed: "improves the coefficient bound of \cite[Lemma~1]{Ha} that Hayman uses on p.~129 of \cite{Ha} to
  $|b_k|\le(\sqrt{n/2})^k\rho_0^k$ for $k>1$" became "sharpens the coefficient bound of \cite[Lemma~1]{Ha} that
  Hayman uses on p.~129 of \cite{Ha} by the factor $2^{-k/2}$ in the $k$-th coefficient ($k\ge2$)". `code/` did not
  change in round 3.
- **The wording is accurate.**
  - Hayman's Lemma 1, as used on p. 129 with ρ₀ = Δ′ = max|ω′_ν|, gives |b_k| ≤ Δ′^k n^{k/2} for k ≥ 2.
  - Lemma A′ [RS, (1.5)] has the same hypotheses and gives |b_k| ≤ (√(n/2))^k ρ₀^k = 2^{−k/2}·Δ′^k n^{k/2} for k > 1,
    that is, for k ≥ 2.
  - So the bound for the k-th coefficient is multiplied by exactly 2^{−k/2}. That is what the new clause says, and it
    uses no undefined symbol.
  - The difference between "<" in Lemma 1 and "≤" in Lemma A′ does not affect the statement.
  - The rest of the sentence is unchanged and still follows: the factor 2^{−k/2} allows t₀ = α/(Δ√(2n)), and Theorem 6′
    then gives (√5−1)/(4e√5) > 0.0508.
- **Typesetting.** The rendered page 2 shows the clause correctly typeset.
- **Build.** Three pdflatex passes on a copy in `/tmp/aud2/rr3/build` each exit with 0 and give 15 pages. There are
  no warnings, no undefined references or citations, and no overfull or underfull boxes. The only "warning" string in
  the log is the `infwarerr` banner, and the PDF text contains no "??".
- **PDF currency.** The pdftotext outputs of the rebuilt PDF and of the committed PDF are identical. The two files are
  byte-identical once /CreationDate, /ModDate and /ID are removed. So the committed PDF is current.
- **Metadata unchanged.** The Title is as before. The Author is exactly "Curated by Paata Ivanisvili", Creator and
  Producer are empty, and there is no XMP stream.
- **Writing rule.** The change adds no names. The acknowledgment line is still l. 712, the last line before the
  bibliography.
