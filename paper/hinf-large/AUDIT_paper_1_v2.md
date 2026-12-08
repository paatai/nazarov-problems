# Paper audit 1 (version 2) — paper/hinf-large

**Status: PASS WITH FIXES.** No mathematical, scope or citation error was found. Three presentation fixes are required (P1–P3); none changes a statement, a proof or a constant.

Audited: `main.tex` md5 de8f32928bd39f44741b6f163efc6544 (974 lines), `main.pdf` md5 cd0c7e0de3134eb4cd6f42dfa189a020 (22 pages); both agree with the version-2 values in `STATUS.md`.
Baseline: version 1 FINAL at commit 87ee307 (`main.tex` md5 df07c301…, 680 lines).
Verified scope: the coordinator's verdict "on the second pass" at the end of `targets/hinf-large/AUDIT.md`, with the sources `constructor_B.md`, `audit_hostile_B.md` and `blind_reconstruction_B.md`.
Independent code: `code_audit1_v2/constants_audit1_v2.py`, with output in `constants_audit1_v2_output.txt` (single-threaded, 8.8 s, 20 KB).

## Required fixes

### Mathematical

None.

### Scope

None.

### Citation

None.

### Presentation

| # | Location | Problem | Exact replacement text |
|---|----------|---------|------------------------|
| P1 | §9.3, display at `main.tex` line 730 | Three values are rounded up in their last digit, but the paper's "…" means truncation everywhere else (`13.33754…`, `13.54238…`, `24.1813…`, `0.0257…`). The true values are m_{3/4} = 2.6220575543, q_{3/4}(1) = 0.4524819862 and 2m_{3/4}(2σ_{3/4})^{1/2} = 27.0847689536. | `m_{3/4}=2.622057\ldots,\quad q_{3/4}(1)=0.452481\ldots,\quad\sigma_{3/4}=13.33754\ldots,\quad 2m_{3/4}(2\sigma_{3/4})^{1/2}=27.08476\ldots,` |
| P2 | §1.5, `main.tex` line 208 | In "the functionals Φ_{α,s}(z) = φ(\|z\|), φ″(r) = (1+r²/s²)^{−α}" the letter φ is reused, although φ is the fixed profile of Section 3 (φ′ = arctan, line 269). §9.1 (lines 631–633) correctly writes φ_{α,s}. | Text P2 below (it contains vertical bars, so it is given as a code block) |
| P3 | Remark 10.2, `main.tex` line 894 | "for such r the function u is not a minimizer" says less than the proof gives, and less than the remark needs. In the remark u is the common modulus of g and g′ (V = (u₁²+u₂²)^{1/2} with u₁ = u₂ = u), and the bound ∫(\|g\| arctan\|g\|)² ≤ π²/2 concerns \|g\|. The precise conclusion is that no minimizer has modulus u. | Text P3 below (it contains vertical bars, so it is given as a code block) |

Text P2. Replace

```latex
the functionals $\Phi_{\alpha,s}(z)=\varphi(|z|)$, $\varphi''(r)=(1+r^2/s^2)^{-\alpha}$, $\frac12<\alpha<1$;
```

by

```latex
the functionals $\Phi_{\alpha,s}(z)=\varphi_{\alpha,s}(|z|)$, where $\varphi_{\alpha,s}(0)=\varphi_{\alpha,s}'(0)=0$ and $\varphi_{\alpha,s}''(r)=(1+r^2/s^2)^{-\alpha}$, $\frac12<\alpha<1$;
```

Text P3. Replace

```latex
for such $r$ the function $u$ is not a minimizer.
```

by

```latex
for such $r$ no minimizer $g=f+k_\lambda(f)$ with $\|f\|_2\le1$ has $|g|=u$.
```

Not a fix to the paper: `STATUS.md` repeats the rounded values of P1 (`m_{3/4} = 2.622058…`, `q_{3/4}(1) = 0.452482…`, `27.08477…`) and should follow P1 if P1 is applied.

## Details

### 1. Hygiene

- **md5.** `main.tex` and `main.pdf` agree with `STATUS.md` (version 2), and so do the four version-2 code files (`constants_v2.py`, `constants_v2_output.txt`, `check_v2.py`, `check_v2_output.txt`).
- **Clean build.** A copy of `main.tex` in `/tmp/audit1v2/build` was built with four pdflatex passes; every pass exited with code 0. The log has no warnings, no undefined references or citations, and no overfull or underfull boxes; the only match for "warning" is the name of the `infwarerr` package. The result has 22 pages and 530175 bytes, and `pdftotext` of the fresh PDF is identical to that of the repository PDF.
- **Labels.** The compiled numbering (Theorems 1.8, 1.9, Proposition 1.10, Lemmas 9.1–9.4, Corollary 9.5, Lemmas 9.6, 9.7, Theorems 9.8, 9.9, Lemma 9.10, Corollary 9.11, Lemma 9.12, Remarks 10.2, 10.3, 10.5, 10.6) agrees with `STATUS.md` and with the bookmark strings "Proof of Theorem 1.8" and "An L2 bound and the proof of Theorem 1.9".
- **Author.** The author line is exactly `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and renders as "Curated by Paata Ivanisvili" on page 1 and in the running heads. The PDF Author field is "Curated by Paata Ivanisvili"; the Creator and Producer fields are empty.
- **Acknowledgment.** The acknowledgment is the single required line, byte-identical to version 1.
- **Names.** A case-insensitive search of `main.tex`, the PDF text and `code/` for a long list of company, lab and product names finds only the required acknowledgment line. The other hits are false positives inside an ordinary English word (line 486 of `main.tex` and the same word in the PDF text).
- **Unchanged since version 1.** The preamble (lines 1–40), the author lines and the bibliography are byte-identical to version 1.

### 2. Diff against version 1 (`git diff 87ee307`, 314 insertions, 20 deletions)

The new material is §1.4 (Theorems 1.8, 1.9, Proposition 1.10 and their discussion, v2 lines 155–195), the second paragraph of §1.5 (v2 202–208), the proof of Proposition 1.10 (v2 614–622), Section 9 (v2 623–856), Remark 10.6, and the new paragraph "Section 9" of Appendix A. Outside the new material the hunks are:

| Location (v2) | Change | Assessment |
|---|---|---|
| Abstract (line 44) | Adds the refinement 27.09β⁻², the bound π√6β⁻², the non-uniform form, and the optimality of β⁻² for the real-part form | Supported by Theorems 1.8, 1.9 and Proposition 1.10. The new non-uniform statement (π√6/2, ‖ψ_j‖²/2) implies the old one (π/2 and ‖ψ_j‖⁴/91 after scaling), so this is a strengthening with proof. |
| §1.3 after Prop. 1.6 (141) | "does not show that 3πβ⁻² is admissible", plus a pointer to Theorem 1.9 | Consistency edit. |
| After Prop. 1.7 (153) | Adds a pointer to §1.4 | Consistency edit. |
| §1.7 (216) | The sentence on Proposition 1.10 being known in substance | Credit (see §5). |
| Remark 4.10 (482) | The attainment of the infimum for ‖f‖₂ ≤ 1 is now proved, from the uniform L² bound of Corollary 9.5 and weak lower semicontinuity of I; "We do not use this." | Proof checked (see §3). v1 said "we do not know whether…"; the new claim is proved. |
| Remark 6.1(a) (551) | Adds "or π√6 < 7.70 by Theorem 1.9" | Correct. |
| Remark 6.2 (563) | Adds the bound Cβ⁻²log²(e/β) via Theorem 1.8 | Correct: replace β by cβ/log(e/β) in the order-β⁻² bound. |
| Remark 7.2 (601) | Wording only | Unchanged meaning. |
| §10 intro, display, Problem 10.1, next paragraph (858–867) | New display 1.144β⁻¹ < C_* ≤ C_*^Re ≤ π√6β⁻², C_*^Re > 0.675β⁻² − 0.451; the problem now asks whether β²C_*(β) → 0 and whether βC_*(β) is bounded | Consistent with the verified scope: the modulus-form exponent is open in [1, 2]. |
| Remark 10.2 (894) | "We do not know whether functions like u can occur as minimizers" is replaced by a proof that they cannot when ε ≤ 0.008 | Proof checked (see §3); wording fix P3. |
| Remark 10.3 (897) | Title changed; "We do not know whether such an S exists" is replaced by S = 16 + 2c₂ (Cor. 9.5) and S = 6 (Cor. 9.11) | Checked (see §3). |
| Remark 10.5 (906) | 143 is improved to 27.09 and 7.70 | Correct; the strict inequality \|φ(z_j)\| > w_j survives because 27.0848 < 27.09 and 7.6953 < 7.70 (scale by a factor slightly above 1). |
| Appendix A, "Minimizers" (925) | "weak evidence" is replaced by consistency with Corollary 9.11 | Consistency edit. |

No version-1 claim is weakened, and no version-1 claim is strengthened without proof.

### 3. New proofs, line by line

All of these were checked by hand with their constants; no error was found.

- **Lemma 9.1.** Smoothness and the gradient formula; φ′_{α,s} is increasing and below M = s m_α; Hessian eigenvalues lie in [ω(r), 1]; Lipschitz and Bregman bounds; q_α(x) ≥ q_α(1)min(x, x²). All correct, by the same arguments as for Lemma 3.1.
- **Lemma 9.2.** The transfer of Lemmas 3.2(i)–(iii), 4.2, 4.3, 4.4 and 4.5 with π/2 replaced by M and the weight replaced by 1/ω_{α,s}(V) ≤ 1 + V²/s². Correct; the limit argument uses only \|G_i\| ≤ M and ‖P₋G_i‖₂ → 0.
- **Lemma 9.3 (Euler–Lagrange identity (9.1)).** The proof is ⟨k, F_λw⟩ = 0 for k ∈ K̄ and F_λw ∈ H², followed by expansion with g k̄ = f k̄ + \|k\|². The λ-terms with f k̄ w̄ cancel exactly; v = gḠ = \|g\|φ′(\|g\|) ≥ 0.
- **Lemma 9.4(a) (weak-L² tail).** Take w = O − 1 with \|O\| = min(1, R/\|g\|). The left side is a sum of two nonnegative terms, so the λ-term can be dropped. With ‖1 − O‖² ≤ 2(1 − O(0)) ≤ 2∫log⁺(\|g\|/R) ≤ 2X_R/R and φ′(R)X_R ≤ ∫v(1 − Re O), this gives X_R ≤ 2M²‖f‖²/(φ′(R)²R). Correct and shorter than the constructor's Lemma B.1.
- **Lemma 9.4(b) (L² identity).** With w = zⁿ, n ≥ 0, we get Ŵ(n) = (fḠ)^(n). Since W is real and integrable, Σ\|Ŵ(n)\|² = 2‖P₊(fḠ)‖² − (∫W)², so W ∈ L², and v ≤ W gives ∫v² ≤ 2M²‖f‖². Correct.
- **Corollary 9.5.** On {\|g\| < 1} the bound is 𝒜(\|g\|) ≤ c₂; on {\|g\| ≥ 1}, \|g\| ≤ 4v/π gives (16/π²)(π²/2) = 8. Hence ‖g‖² ≤ 8 + c₂ = 9.1394. Correct.
- **§9.3 definitions.** The finiteness argument is correct (Ψ″ ≤ 2αx^{2α−2}, b_α ≤ 2m²/(p(1)²x), 2α − 3 < −1). The formula (log Ψ″_α)′ = 2(α−1)x(3+(2α−1)x²)/((1+x²)(1+(2α−1)x²)) was rederived. Since Ψ″ and b_α are decreasing, left Riemann sums are upper bounds.
- **Lemma 9.6 (moment bound).** Step (i) is (9.4). In step (ii), Y_x = s⁻¹X_{sx} ≤ s⁻²b_α(x), with φ′(sx) = s p_α(x). Step (iii) integrates by parts with the dropped boundary term −Ψ′(X)Y_X ≤ 0. In the bookkeeping, (2^α−1)(∫y² + N(1)) + α2^αY₁ ≤ (2^α−1)s⁻²A + (1 − (1−α)2^α)Y₁ ≤ α2^αs⁻²A, using 0 < 1 − (1−α)2^α ≤ 1 for ½ < α < 1. Correct.
- **Lemma 9.7 (key estimate).** The test function is the plain norming function ν_ψ; y ↦ (1+y)^α − 1 is subadditive, so 1/ω(V) ≤ 1 + Ψ(\|g\|/s) + Ψ(\|g′\|/s); Lemma 9.6 applied to f and f′ gives 1 + 2σ_α/s². The bound Br ≥ t²b²/(2(1 + 2σ_α/s²)) follows.
- **Theorem 9.8.** With t = 2ε̄_j a_j, Br ≥ 2a_j²b_j²/Δ, and Lemma 4.4 gives ε̄_j Re⟨F_λ, ψ_j⟩ ≥ a_jb_j²/Δ; the limit is taken with π/2 replaced by s m_α. Correct.
- **Theorem 9.9.** The three changes to the proof of Theorem 5.1 are consistent: the dilations are contractions of H², ‖D_{r_k}ψ_j‖_* ≥ (1−η)β, and ã_jT_{k(j)} = (1−2θ)^{1/2}a_j. Correct.
- **Proof of Theorem 1.8.** With s = (2σ)^{1/2}, Δ = 2. Part (a) uses Lemma 4.9 with C = s m_α and c_j = ½a_j‖ψ_j‖_*². Part (b) uses 2β⁻²F, with 27.0848 < 27.09 leaving room for θ and η. The α = 0.8407 variant needs 12.09070 < 12.091 and 24.1814 < 24.19. Correct.
- **Lemma 9.10.** E′ = 2γ, and γ is increasing in a. Case (i) uses a ≥ r/q, the factorization r(q−1)/q·((4/π²)(1+1/q)² − 1), and 1 + 1/q > π/2 for q ≤ 1.745 < 1.751938. Case (ii) uses a ≥ π/2 − δ; I re-derived the displayed simplification, and it agrees to 1e−30 at three values of δ. The last expression is decreasing in δ, and G(1/1.43) = 0.025798 > 0. Correct. Numerically, γ(r) > 0 and E(r) ≥ 0 on 2801 log-spaced points in [1e−6, 1e8] at 30 digits, with E ~ 0.2386 r⁴ near 0 and E ~ 1.87 r at infinity.
- **Corollary 9.11.** 2I(g) ≤ ‖f‖² and (4/π²)(π²/2)‖f‖² = 2‖f‖² give ‖g‖² ≤ 3‖f‖². Correct.
- **Lemma 9.12.** With τ = ν_ψ, ∫(1 + V²) ≤ 1 + 6ρ². Correct.
- **Proof of Theorem 1.9.** With â_j = a_j/√6, the norms ‖f_ε‖ and ‖f_j′‖ are at most 6^{−1/2} because f_j′ is another sign sum; 1 + 6ρ² = 2. Then Br ≥ â_j²b_j² and ε̄_j Re⟨F_λ, ψ_j⟩ ≥ a_jb_j²/(2√6), and F = √6F* or F = 2√6β⁻²F*. In the disc-algebra part, Br ≥ ã_j²(1−η)²β²/6 gives the factor (1−2θ)^{1/2}(1−η)²/(2√6). Finally π√6 = 7.695299 < 7.70 and π√6/2 = 3.847649 < 3.848. Correct and complete.
- **Proposition 1.10.** n = ⌊3/(2β²)⌋ ≥ 2. The frame identity Σu_ju_jᵀ = (n/2)I gives (B_ℝ); I checked it numerically for n ≤ 100. The dual-norm bound is (3/(2n))^{1/2}. If u ≥ 2v, the constant function gives u ≥ 2/√5. If u < 2v, the Möbius map with ξ = u/(2v) has ĥ(0) = σ₁ξ and ĥ(1) = σ₂(1−ξ²), and ξu + (1−ξ²)v = (3/4)v + 1/(4v) ≥ √3/2 by AM–GM. I compared this with the exact dual norm max_x(\|c₀\|x + \|c₁\|(1−x²)) for all j and n ≤ 100. The lower bound repeats Nazarov's sign argument on x = (Re F̂(0), Re F̂(1)), with ‖F‖_∞ ≥ ‖F‖₂ ≥ \|x\| ≥ √2n/π and n > 3/(2β²) − 1. The constants are 3/(√2π) = 0.675237 > 0.675 and √2/π = 0.450158 < 0.451. Correct.
- **Remark 4.10 (attainment).** It requires ‖f‖ ≤ 1. Corollary 9.5 bounds k_λ uniformly; K̄ is weakly closed; I(f+k₀) ≤ liminf I(f+k_λ) ≤ I(f+k) + 0 for every k ∈ K̄. Correct.
- **Remark 10.2 (new sentences).** H ≥ 1/(πℓ) from φ(H) ≤ (π/2)H. The bound ℓ(H arctan H)² ≥ arctan²(1/(πℓ))/(π²ℓ) is decreasing in ℓ and equals 5.29480 at ℓ = 1/25, which exceeds both 5.29 and π²/2 = 4.9348. ε log(1/ε) = 0.03863 at ε = 0.008; the exact threshold is ε ≈ 0.00836. Correct; wording fix P3.
- **Remark 10.3.** Lemma 4.5 with τ = ν_{ψ_j} gives Br ≥ 2a_j²β²/(1+S), and Lemma 4.4 gives a_jβ²/(1+S). S = 16 + 2c₂ = 18.2788 gives (π/2)(17 + 2c₂) = 30.2831 < 30.3, and S = 6 gives 7π/2 = 10.9956 < 11. Rescaling the amplitudes by c gives (π/2)(c + 6/c), whose minimum at c = √6 is π√6. Correct.
- **Remark 10.6.** r_j ≥ 0 follows from a_j Re((1−η̄)r_j) ≥ Br ≥ 0 for all η ∈ 𝕋. Re((1−η̄)r) = ½\|1−η\|²r for real r. The test lemma holds for complex t, and Q(ψ, V) ≤ ‖ψ‖₂² by Cauchy–Schwarz. Finally 2/n < 4β²/(3−2β²) ⟺ n > 3/(2β²) − 1. Correct. The remark says "suggests, but does not prove", which is appropriately hedged.

### 4. Constants

| Quantity | Paper | Paper's script (rerun) | Independent (this audit) |
|---|---|---|---|
| m_{3/4} | 2.622058… (P1) | 2.6220575543 | 2.62205755429 (Γ formula) |
| q_{3/4}(1) | 0.452482… (P1) | 0.4524819862 | 0.452481986175 |
| σ_{3/4} (quadrature) | 13.33754… | 13.337543 | 13.3375433167 |
| σ_{3/4} upper bound | < 13.3377 | 13.337686 | 13.337638 |
| 2m(2σ)^{1/2}, α = 3/4 | 27.08477… (P1); < 27.085 < 27.09 | 27.084769; ≤ 27.084914 | 27.0847689536; ≤ 27.084865 |
| m(2σ)^{1/2}, α = 3/4 | 13.54238…; < 13.543 | ≤ 13.542457 | 13.5423844768; ≤ 13.542432 |
| 2m(2σ)^{1/2}, α = 0.8407 | 24.1813…; < 24.1815 < 24.19 | 24.181326; ≤ 24.181449 | 24.1813257547; ≤ 24.181391 |
| m(2σ)^{1/2}, α = 0.8407 | < 12.091 | ≤ 12.090725 | 12.0906628774; ≤ 12.090695 |
| minimum over α | "close to the minimum" | — | α ≈ 0.840668, 24.1813254 |

- **The paper's scripts.** Both version-2 scripts, rerun in a /tmp copy, reproduce their output files byte for byte.
- **The independent route.** It shares no code with `constants_v2.py` and does not use the incomplete beta function. p_α is computed by cumulative 10-point Gauss–Legendre in y = log x, with p(1) by Gauss–Legendre, and checked against the binomial-series tail to 1e−11. The integral is written as ∫₀^∞ g(y)dy with g(y) = Ψ″(e^y)·2m²/p(e^y)², which is decreasing (checked on the grid), so left sums are upper bounds. The parameters are Y = 40 and N = 4·10⁶, with relative margins 1e−11 on p and 1e−12 on q(1), and the paper's tail bound.
- **High-precision values.** These come from mpmath at 25 digits, with p computed by quadrature and binomial series.
- **The Riemann sums at α = 0.8407.** These are beyond the double-verified list. They are confirmed independently, with room to spare for both claims: 24.18139 < 24.1815 and 12.09070 < 12.091.

### 5. Credits

- **The L^p profile.** "[Na, Part 2, lines 410–442]" (§1.5 line 208, §9.1 line 637) was checked in the archived source of Nazarov's notes. Line 410 is "General case"; Φ″(x) = (1+x²)^{2/p−1} is at 411–412; the bound \|Φ′(x)\| ≤ (π/2)^{1−2/p}\|x\|^{2/p} is at 416–420; Hölder's inequality against ∫\|ψ_j\|^q is at 428–432; and the conclusion is at 442. With α = 1 − 2/p, −α = 2/p − 1. The paper's description ("used, through the bound … and Hölder's inequality, against ‖ψ_j‖_q") is accurate. The paper also explains how its use differs: α ∈ (½, 1), a bounded gradient, and integrability against weak-L² tails.
- **Proposition 1.10.** It is credited in §1.7 and §10 to "Nazarov's lower bound for real L^∞ [Na, Part 2, Remark 1, lines 335–370]". Remark 1 starts at line 335 and ends at line 370, with the two-point system ψ_j = √(2/n)(cos πj/n, sin πj/n), (B_p) with β = √(1/(2n)), a_j = √(1/n), and the sign argument giving ‖F‖_p ≥ 2n/π. The transfer is credited to the proof of Proposition 1.7(b), and that proof does the same transfer. The credit is correct and sufficient.
- **Other locators.** Lines 326–334 are the main theorem, lines 353–370 the sign argument, and Part 1 lines 205–248 the minor-corrections passage; all are unchanged from version 1 and still correct.
- **Sources.** The new results are in the sources: the weak-L² tail is constructor B.1, with a shorter proof in the paper; the moment bound is B.2; the key estimate with the plain norming function is B.4; the exponent-2 theorems are B.3 and B.5; the real-part lower bound is B.10; the L² bound ‖g‖² ≤ 3‖f‖² and K = π√6 come from the blind reconstruction. The paper does not claim that the L² route was in the hostile audit, and the coordinator's verdict allows it with a complete proof. The proof in the paper is complete (§3).

### 6. Scope

The paper claims an answer to Nazarov's question with explicit constants. The bounds are 27.09β⁻² (disc algebra), 24.19β⁻² (optimized α), π√6β⁻² in H^∞ and 7.70β⁻² in the disc algebra; the non-uniform forms are 13.543, 12.091 and π√6/2. The real-part constant is sharp in order: C_*^Re(β) > 0.675β⁻² − 0.451.

The modulus form is stated as open between β⁻¹ and β⁻²: the §10 display, Problem 10.1, the paragraph after it, Remark 10.6 ("suggests, but does not prove"), and the abstract ("for the conclusion \|Re(F, ψ_j)\| ≥ a_j … the order β⁻² is optimal"). Nowhere is optimality claimed for C_*(β). The variant constant of Remark 4.11 remains marked as not reproduced and not verified. Everything agrees with the verified scope.

### 7. References

The bibliography (12 items) is byte-identical to version 1, which was audited for DOI, arXiv and zbMATH data. Version 2 adds no bibliography item. Its only new citation locators are the two Nazarov locators checked in §5; every other citation in the changed lines was only re-set in a rewritten sentence.

### 8. Appendix A

- **The `check_v2.py` numbers.** The numbers 0.15, 0.65, 4·10⁻¹¹, 4·10⁻⁴, about 5·10⁻², 0.055 and 0.46 agree with `check_v2_output.txt`; the worst values are 0.149, 0.642, 5.0·10⁻², 0.054 and 0.453.
- **The pipeline numbers.** The numbers 512, λ = 10⁻⁴, n = 6, 64 patterns, s ∈ {1, 5.165}, five families, 1.1·10⁻¹⁰ and 1.97 agree with constructor §8.2. The ratio 1.97 is computed from the actual gradient, so it does not depend on the test function used in the constructor's intermediate checks. Appendix A states that no statement of the paper depends on these computations, which is true.

### 9. Items beyond the double-verified list (checked completely)

1. **Theorem 1.9 and its proof**, with Lemma 9.10, Corollary 9.11, Lemma 9.12 and the disc-algebra step: correct (§3).
2. **The shorter proofs of the weak-L² bound (Lemma 9.4(a)) and the key estimate (Lemma 9.7)**: correct (§3).
3. **The L² bound (Lemma 9.4(b), Corollaries 9.5 and 9.11) and Remark 10.3**: correct.
4. **The attainment note in Remark 4.10**: correct.
5. **Remarks 10.2 (new sentences) and 10.6**: correct; wording fix P3 in Remark 10.2.
6. **The Riemann-sum bound at α = 0.8407**: confirmed independently (§4).

Read-only git commands only; the paper was not edited.

## Re-review of version 2, revision 1

**Verdict: PASS.**

Re-reviewed: `main.tex` md5 e86566b1d24d79d03f6ebcb61f5829cc (974 lines) and `main.pdf` md5 0f1474f1a8e23fddfb81a784bb72ea80 (22 pages). The comparison is against the audited draft in commit 41b2fce (`main.tex` md5 de8f32928bd39f44741b6f163efc6544). I read `REVISIONS.md` ("Version 2, revision 1") and the revised paper, but not the other version-2 audit report.

1. **Only the listed passages changed.**
   - `git diff 41b2fce -- paper/hinf-large/main.tex` changes 12 lines: 208, 726, 728, 730, 732, 737, 748, 750, 752, 756, 771 and 894. These are exactly the lines listed in `REVISIONS.md`.
   - Applying the rename Ψ_α → Υ_α to the audited draft leaves only lines 208, 730, 732 and 894 different from revision 1. So lines 726, 728, 737, 748, 750, 752, 756 and 771 are pure renames.
   - The draft has 27 occurrences of Ψ_α on 9 lines. Revision 1 has 28 occurrences of Υ_α: the 27 renamed ones and one in the new text of line 732.
   - Υ occurs nowhere else, and every remaining Ψ is Ψ_λ. The rename therefore removes the clash with Ψ_λ and creates no new one.
   - The preamble, the author lines, the acknowledgment and the bibliography are byte-identical to the audited draft.
2. **My fixes are correctly applied.**
   - P1 (line 730) is exactly my replacement text. Its values 2.622057…, 0.452481…, 13.33754… and 27.08476… are correct truncations of 2.6220575543, 0.4524819862, 13.3375433167 and 27.0847689536.
   - P2 (line 208): my replacement text appears verbatim from "the functionals" on.
   - P3 (line 894) is exactly my replacement text.
3. **The other auditor's fixes introduce no error.** I checked them against the revised text and `REVISIONS.md` only.
   - *The rename (2-P1)* is mechanical (item 1).
   - *The §1.5 sentence (2-P2, line 208)* now reads: "With these bounds the norming function ν_ψ itself serves as test function for the Bregman term, and no cutoff is needed: for Theorem 1.9 we combine the L² bound with the functional Φ, and for Theorem 1.8 the weak-L² bound with the functionals Φ_{α,s} …". This is correct. Lemma 9.12 (for Theorem 1.9) uses τ = ν_ψ with Corollary 9.11 for Φ = Φ_{1,1}. Lemma 9.7 (for Theorem 1.8) uses τ = ν_ψ with Lemma 9.6, which rests on the weak-L² bound of Lemma 9.4(a). Neither uses a cutoff. The old sentence suggested that only Theorem 1.9 avoids the cutoff, so the new one is more accurate, and the merged sentence (audit 2's text, then mine) reads correctly.
   - *The §9.3 numerical description (2-P3, line 732)*: each claim holds.
     - Υ_α''b_α is decreasing, so left sums on a geometric grid in [1, X] bound the integral over [1, X] from above.
     - For the tail I recomputed ∫_X^∞ 2αx^{2α−2}·2m_α²/(p_α(X)²x) dx = 2αm_α²X^{2α−2}/((1−α)p_α(X)²). This agrees with the text; the two bounds used are those on line 728, together with the monotonicity of p_α.
     - (1−t)(1+t²)^{−α} is decreasing on [0, 1], so right sums bound q_α(1) from below, and hence A_α from above.
     - The description matches `sigma_upper` in `code/constants_v2.py`. The script uses X = 10¹⁶ and a geometric grid with 4·10⁶ cells. It evaluates p_α through the complementary regularized incomplete beta function, multiplied by 1 − 10⁻⁹. It takes right sums for q_α(1), with an extra margin of 10⁻¹² that the text need not mention. The bounds σ_{3/4} < 13.3377, 27.085, 24.1813… and 24.1815 are unchanged.
4. **No statement or constant changed.**
   - No theorem, lemma, proposition or corollary statement is in the diff.
   - The only numbers on changed lines are the four values of line 730, which are the same values now truncated, and the unchanged bounds of line 732.
   - All 72 labels have the same numbers and pages as in the build of the audited draft.
5. **The PDF compiles cleanly.**
   - Four pdflatex passes of a /tmp copy all exit with code 0. There are no warnings, no undefined references and no overfull or underfull boxes, and the PDF has 22 pages.
   - The PDF Author is "Curated by Paata Ivanisvili", and the Creator and Producer fields are empty.
   - `pdftotext` of the fresh PDF is identical to that of `main.pdf`, and no auxiliary files are left in the paper directory.
6. **Code.**
   - `constants_v2.py` and `check_v2.py` changed only in comments, one docstring line and the local variable `Psi2` → `Ups2`.
   - Rerun in /tmp, both reproduce their output files byte for byte.
   - The md5 values are `constants_v2.py` 0d38ea22…, `check_v2.py` 2f84f5f9…, and the unchanged outputs 31e2e6c0… and b2cd7ac1…, as in `REVISIONS.md` and `STATUS.md`.
7. **`STATUS.md`.**
   - Its revision-1 md5 values (`main.tex` e86566b1d24d79d03f6ebcb61f5829cc, 974 lines; `main.pdf` 0f1474f1a8e23fddfb81a784bb72ea80; 22 pp.) match the files.
   - Its constants row has the truncated values, and it uses Υ_α.
8. **Names.** The changed lines contain no company, lab or product names. The only such occurrence in `main.tex` is still the required acknowledgment line.

Read-only git commands only; the paper was not edited.
