# Referee report (paper auditor 2)

**Paper:** "Analyticity in time and backward uniqueness for a degenerate evolution equation", by Paata Ivanisvili.
**Files audited:** `paper/smooth-backward-uniqueness/main.tex` (671 lines, md5 `aff93d69fd2257ce995347348cdfdbf4`) and `main.pdf` (15 pages). All line numbers refer to `main.tex`.
**Date:** 6 December 2026.

## Verdict: PASS WITH MINOR REVISIONS

The results are correct as stated: Theorem A, Corollaries B, B′ and C, Theorem L, and Propositions 6.1 and 6.4. To establish this, I:

- checked every proof line by line against an outline I wrote before reading the proofs;
- recomputed every numerical constant by hand;
- checked every cited statement of Nazarov–Zumbrun (below "NZ") against its TeX source, and every cited statement of the companion paper against its TeX source;
- compiled a copy of the paper and reran the constants script;
- tested Theorem A numerically.

I found one gap, in an auxiliary lemma of Section 5. It is closed by a one-phrase change and affects no result. It is the only required revision.

### Required revision

**R1 (Lemma 5.1, lines 480 and 484; used at lines 518–522).** The statement allows M = 0: line 480 reads "for some constants M, C, c ≥ 0". The proof, at line 484, says "Choose R₀ > 0 such that |F_ε| ≤ M on Σ ∩ {|z| ≥ R₀}". For M = 0 this step fails, because F_ε → 0 at infinity does not make F_ε vanish outside a disc. The case M = 0 can occur in the proof of Theorem L: there M := δ⁻¹‖f‖_{L¹} (line 518), and f = ψ′Ae vanishes whenever Ae = 0 on [a, 2a], for instance when e = 0 there.

Fix, in line 484: "Given η > 0, choose R₀ > 0 such that |F_ε| ≤ M + η on Σ ∩ {|z| ≥ R₀}". Then carry M + η through the next two sentences, and let η → 0 together with ε → 0. Alternatively, prove the lemma for M > 0 and obtain M = 0 by applying it with every M′ > 0. Nothing else changes.

### Optional revisions (recommended, not required)

**O1 (lines 59–61 and 182): NZ's "for all k".** The paper's (1.2) asks for sup‖D^l𝒢‖ < ∞ only for l ≥ 2, and line 182 says that the hypotheses of NZ Theorem 1.3 are "exactly" (1.2) together with the conditions on A and x. NZ's hypothesis (gprop) instead says "sup‖D^k_x𝒢‖ < +∞ for all k" (NZ TeX lines 437–440). Read literally with k = 0, that also requires 𝒢 to be bounded.

The paper's reading is faithful. The constants in NZ Theorem 1.3 depend only on sup‖D^j𝒢‖ for j = 1, …, k+1 (NZ line 493). The only information about 𝒢 itself (as opposed to its derivatives) that NZ use is 𝒢(0) = 0 together with the Lipschitz bound ‖𝒢(x)‖ ≤ γ‖x‖ (see their footnote, lines 471–475).

The point matters because the paper does apply NZ to unbounded maps: linear 𝒢, giving Q = 40 (line 104), and the cut-off 𝒢̃ = Lz + φ𝒩 of Corollary C and Remark 4.3 when ℓ₀ > 0 (lines 442–462 and 468–473). A one-sentence footnote would head off the objection. It could say that boundedness of 𝒢 is not used in NZ's proof and can in any case be arranged: replace 𝒢 by 𝒢∘π_R, where π_R(z) = h(‖z‖)z/‖z‖ is a smooth radial retraction with h(r) = r for r ≤ R, 0 ≤ h′ ≤ 1 and h bounded. Then ‖Dπ_R‖ ≤ max(h′, h(r)/r) ≤ 1, so 𝒢∘π_R still satisfies (1.2), it is bounded, and it equals 𝒢 on the values of any solution with ‖x‖_∞ ≤ R.

**O2 (line 64).** NZ attribute the "further reductions" to [PZ1, Z1] (NZ line 1744), but the paper cites only [PZ]. Consider citing the second work as well, or writing "see [NZ, §4] and the references there".

**O3 (lines 660–661).** The Pazy entry lacks the publisher and the place of publication.

## 1. Scope and method

- I read `targets/ROLES.md` first and ran no git write command.
- The only file I wrote in the repository is this one. Scratch work is in `/tmp/sbu-audit2-6a79/`; early runs were in `/tmp/audit2/`.
- I did not open `AUDIT_paper_1.md`.
- I wrote the outline in Section 2 before reading Sections 2–6 of the paper, then compared it with the paper's proofs (Section 3).
- I verified the cited NZ statements against `data/src/P134/main.tex` and the arXiv v1 PDF (Section 4), and the companion citations against `paper/backward-uniqueness/main.tex` (Section 5).
- I also checked the credits, caveats and bibliography (Section 6), the writing rules and compilation (Section 7), the constants script (Section 8), and ran numerical tests (Section 9).

## 2. Independent outline (written before reading the proofs)

### 2.1 Theorem A

Notation: z_k = x^{(k)}, γ = sup‖D𝒢‖ ≤ 1/4, K = (1+γ)/(1−γ).

1. **Qualitative input from NZ.** By NZ Theorem 1.3, x is C^∞ on (0,∞) and all its derivatives decay exponentially. Hence E_k(t) = ∫_t^∞‖z_k‖² is finite and ⟨Az_k, z_k⟩(T) → 0 as T → ∞. The equation Az_1 = −x + 𝒢(x) holds pointwise and can be differentiated.
2. **Differentiated equation.** By Faà di Bruno, Az_{k+1} = −(I − D𝒢(x))z_k + R_k, where R_k is the sum over m ≥ 2 and over j_1 + ⋯ + j_m = k of (1/m!)·k!/(j_1!⋯j_m!)·D^m𝒢(x)[z_{j_1}, …, z_{j_m}]. So R_k involves only z_1, …, z_{k−1}.
3. **Controlling x^{(k)}, not only (Ax)^{(k)}.** Pair the level-k equation with z_k. Since A is self-adjoint, φ_k = ⟨Az_k, z_k⟩ satisfies φ_k′ = 2⟨Az_{k+1}, z_k⟩ ≤ −2(1−γ)‖z_k‖² + 2‖R_k‖‖z_k‖.
   - The coercive term is ‖z_k‖². It sees every spectral component of z_k, including ker A and the spectrum near 0.
   - A enters only through the boundary term φ_k(s) ≤ ‖Az_k(s)‖‖z_k(s)‖.
   - Az_k is of lower order by the equation at level k − 1: ‖Az_k‖ ≤ (1+γ)‖z_{k−1}‖ + ‖R_{k−1}‖.
   - So A is never inverted, and its sign is never used.
4. **Riccati comparison (as in NZ Section 2).**
   - Integrating from s to ∞ gives (1−γ)E_k(s) ≤ φ_k(s) + (1−γ)⁻¹∫_s^∞‖R_k‖², with φ_k(s) ≤ ‖Az_k(s)‖(−E_k′(s))^{1/2}.
   - A Riccati argument for 1/E_k and Cauchy–Schwarz then give, for t'' < t, E_k(t) ≲ (1−γ)⁻²∫_{t''}^∞‖R_k‖² + (1−γ)⁻²(t−t'')⁻²∫_{t''}^t‖Az_k‖².
5. **Base case.** ‖Az_1‖ ≤ (1+γ)ε, so E_1(t) ≲ K²ε²/t.
6. **Induction.** Take t − t'' = t/k at level k. Each level costs a factor of order k, with bounded losses (1 − 1/k)^{−k}, and the product gives k!. The target is E_k(t)^{1/2} ≤ C·k!·Q^{k−1}k^{−2}t^{−k+1/2}.
7. **Pointwise bounds.** ‖z_k(t)‖² = −2∫_t^∞⟨z_k, z_{k+1}⟩ ≤ 2E_k^{1/2}E_{k+1}^{1/2}, which gives ‖z_k(t)‖ ≲ k!·Q^{k−1/2}k^{−3/2}t^{−k}.
8. **Nonlinear terms.**
   - Use the Cauchy estimates ‖D^m𝒢‖ ≤ C_𝒢·m!·ρ^{−m} on the ball, and the Taylor coefficients z_j/j! with majorant weights j^{−2} (L² norms) and j^{−3/2} (pointwise norms).
   - In each product, estimate the factor with the largest index in L² and the others pointwise.
   - The sums over m converge once εKQ^{−1/2}/ρ is small, which forces Q ≳ K²(ε/ρ)²(1 + C_𝒢/ρ)².
9. **Index bookkeeping.**
   - At level k ≥ 3, pointwise bounds are needed only for z_j with j ≤ k/2, hence L² bounds up to ⌊k/2⌋ + 1 ≤ k − 1.
   - Level 2 is circular: R_2 = D²𝒢[z_1, z_1] needs sup‖z_1‖, which needs E_2.
   - Close level 2 by absorption. This is legitimate because E_2 is finite a priori by NZ.
10. **Analyticity.** The Taylor remainder is at most sup‖x^{(n)}‖·|h|^n/n! ≤ C(Q|h|/(t − |h|))^n, which tends to 0 for |h| ≤ t/(4Q).

Points I planned to check in the paper:
- the real versus complex Hilbert space;
- the boundary term at ∞ and the finiteness of E_k;
- the limit t'' → 0 at k = 1;
- that the ball contains x(t) for every t, not only for almost every t;
- the Faà di Bruno constants and the losses (1 − 1/k)^{−k};
- the absorption at k = 2;
- the degenerate cases C_𝒢 = 0 and ε = 0.

### 2.2 Theorem L

1. Complexify ℋ; the norms of A and L do not change.
2. Cut off near 0: take ψ = 0 on (−∞, a] and ψ = 1 on [2a, ∞). Then w = ψe vanishes outside [a, t′] and solves (Aw)′ + (I − L)w = f := ψ′Ae, with f supported in [a, 2a].
3. Take the Fourier–Laplace transform: (I + iζA − L)ŵ = f̂.
   - I + iζA is normal, and |1 + iζλ| ≥ |cos arg ζ| for real λ, so ‖(I + iζA)⁻¹‖ ≤ 1/|cos arg ζ| whatever the sign of A.
   - Hence a Neumann series works in the double sector |cos arg ζ| ≥ ‖L‖ + δ.
4. g(ζ) = e^{2iaζ}ŵ(ζ) is bounded on the part of that double sector in the upper half-plane. In the remaining sector, whose opening is less than π, it is of exponential type. By Phragmén–Lindelöf, g is bounded on the closed upper half-plane.
5. Split off the part of w on [a, 2a]. The transform of the remainder is bounded in both half-planes, hence constant by Liouville, hence 0. So e = 0 on (2a, ∞); then let a → 0.

Points I planned to check:
- the complexification;
- applying scalar Phragmén–Lindelöf to ⟨g, h⟩;
- the growth bound in the middle sector;
- the integration by parts (Ae is absolutely continuous);
- the continuity of f.

### 2.3 Comparison with the paper

The proof of Theorem A has exactly this architecture. Its "Ideas of the proofs" paragraph (line 150) states the same mechanism for controlling x^{(k)}: the coercive term ‖z_k‖², with A entering only through the boundary term ‖Az_k‖. The differences are technical:

- The paper fixes a base point t₀ > 0, proves all bounds with t − t₀ in place of t, and lets t₀ ↓ 0 at the end (line 395). This removes my concern about the limit t'' → 0.
- It takes t − t'' = s/2 at k = 2 and t − t'' = s/k for k ≥ 3, where s = t − t₀.
- It works with normalized L² quantities ι_k and explicit pointwise constants m_a, so all constants are explicit.

The proof of Theorem L follows my outline step by step. The only difference is that it concludes with Plancherel instead of Riemann–Lebesgue; both work.

Every item on my checklist is handled correctly; Section 3 gives the details.

## 3. Line-by-line check

### Section 1 (lines 49–164)

- **Setting, (1.1), weak solutions, ill-posedness (lines 52–56):** these agree with NZ (Section 4).
- **(1.2) (lines 59–61):** see O1.
- **NZ summary (line 62):** an accurate paraphrase of NZ Theorem 1.3 and Remark 1.2, including that the extension to γ < 1 is only sketched in a footnote.
- **Boltzmann paragraph and (1.3) (lines 64–68):** these agree with NZ §4 and NZ Remark 1.1, and ‖D𝒢(z)‖ ≤ 2‖B‖‖z‖ ✓. See O2 for the citation.
- **Quote (lines 70–73):** verbatim from NZ lines 1785–1786. It is in the second paragraph of NZ §5, on page 18 of arXiv:2203.14862v1, which I checked on the PDF ✓.
- **Question (lines 76–78):** a faithful formalization of the quote ✓.
- **Companion summary (line 80):** verified in Section 5 ✓.
- **Theorem A (lines 88–102) and the remarks at line 104:**
  - Q depends only on ε/ρ, C_𝒢/ρ and γ ✓.
  - Scaling: y(s) = x(λs) solves d/ds(λ⁻¹Ay) = −y + 𝒢(y), and t^k‖x^{(k)}(t)‖ is invariant ✓.
  - Linear 𝒢 gives C_𝒢 = 0 and Q = 40 ✓.
  - The comparison with NZ's constant is accurate ✓.
- **Corollaries B, B′ and C, and Theorem L (lines 106–142):** the statements match their proofs ✓. For the remarks at lines 134 and 144, see Section 6.
- **Counterexample summary (line 147):** matches Section 6 of the paper ✓.
- **Ideas of the proofs (lines 150 and 152):** accurate ✓.
- **Related work, novelty and the range of γ (lines 155–161):** see Section 6.

### Section 2

- **Conventions (lines 168–174):** ✓
  - ℋ is real; the complex case is reduced to it via Re⟨·,·⟩, which preserves self-adjointness and norms.
  - The Taylor formula (2.1) with the sup bound is correct, as is the definition of real-analyticity.
- **Theorem 2.1 (lines 178–180):** this is the qualitative part of NZ Theorem 1.3 ✓.
- **Line 182:** correct up to O1. The paper says it does not use NZ's t^{−k} bound, and indeed it does not ✓.
- **Lemma 2.2 (lines 184–202):** ✓
  - (a) follows from continuity and the ball being closed.
  - (b) For smooth x, the weak derivative of Ax is Az_1, the equation holds everywhere by continuity, and it can be differentiated.
  - (c) follows from NZ's exponential decay.
- **Lemma 2.3, Faà di Bruno (lines 207–223):** I re-derived the coefficient identity and the o(|h|^k) bookkeeping ✓.
- **R_k (lines 226–233):** ✓
  - R_1 = 0, and (2.2) and (2.3) hold.
  - max a_i ≤ k − 1 for l ≥ 2.
  - R_k is continuous, bounded and in L²((t₀, ∞)).
- **Lemma 2.4 (lines 239–252):** this is NZ Lemma 2.1 with Corollary 2.2, written with a weight μ and on a half-line. I re-derived it ✓:
  - g = μ/(‖Az‖² + δ) gives F′ ≤ −gF² + f;
  - the Riccati case analysis is complete;
  - (t − t'')² ≤ ∫g·∫g⁻¹;
  - F(T) → 0 because z(T) → 0;
  - the limit δ → 0 is justified.
- **Lemma 2.5 (lines 256–268):** ✓
  - F′ = 2⟨Az_{k+1}, z_k⟩ holds for the C¹ function F = ⟨Az_k, z_k⟩ (line 263); no energy identity for weak solutions is needed.
  - ⟨D𝒢(x)z_k, z_k⟩ ≤ γ‖z_k‖², and the AM–GM step is correct.
  - Lemma 2.4 with μ = 1 − γ and f = ‖R_k‖²/(1 − γ) gives (2.4).
- **Lemma 2.6 (lines 271–276):** ‖z(t)‖² = −2∫_t^∞⟨z, z′⟩ because z(T) → 0, then Cauchy–Schwarz ✓.

### Section 3 (Theorem A)

- **Setup and k = 1 (lines 280–303):** ✓
  - ε > 0 may be assumed, and x(t) ∈ B̄ for every t.
  - The definitions of ι_k, r_j, b_k and m_a are consistent.
  - (3.1): m_a = √2·εK·Q^{a−1/2}a⁻¹(a+1)^{−1/2}.
  - Pointwise bound: ‖c_a‖² ≤ 2(a+1)ι_aι_{a+1}.
  - (H₁) follows with t'' = t₀ and ‖Az_1‖ ≤ (1+γ)ε.
- **Lemma 3.1 (lines 306–316):** ✓
  - a_{i*} ≥ j/l, and a ↦ (a_{i′})_{i′≠i} is injective.
  - Hence S(j, l) ≤ l³ζ^{l−1}j^{−2}.
- **Lemma 3.2 (lines 322–347):** ✓
  - Every entry other than a_{i*} is at most min{a_{i*}, j − a_{i*}} ≤ j/2.
  - The exponent of Q is j − 1 − (l−1)/2, and the factor is b_j·j²·(√2εK/√Q)^{l−1}.
  - Minkowski's inequality is applied correctly.
  - Σ_{l≥2} l³x^{l−2} = ((1+4x+x²)(1−x)⁻⁴ − 1)/x = 9.9716… at x = 1/16.
- **Lemma 3.3 (lines 349–358):** ✓
  - (Q2) is equivalent to Q ≥ 512ζ²K²ε²/ρ².
  - (Q3) is equivalent to Q ≥ 12800ζ²K²ε²C_𝒢²/ρ⁴.
  - (Q4) holds because 12800ζ² = 87 354 > 87 000 > 256·16/9.
- **k = 2 (lines 360–377):** ✓
  - N < ∞ by Lemma 2.2(c); this is the a priori finiteness the absorption needs.
  - With t'' = t − s/2: ‖Az_2‖ ≤ (1+γ)‖z_1‖, r_2 ≤ C_𝒢ρ⁻²·sup‖z_1‖·ι_1, and ‖z_1(σ)‖² ≤ 4b_1N(σ − t₀)⁻².
  - The constants 32 and 2 are right.
  - The quadratic inequality gives N ≤ α/(1−γ)² + β^{1/2}/(1−γ) ≤ εKQ/8 + εKQ/8. This uses (Q4) and 8√2K ≤ 40√2/3 = 18.86 < 19 < Q.
- **k ≥ 3 (lines 379–392):** ✓
  - t'' = t − s/k, and ‖Az_k‖² ≤ 2(1+γ)²‖z_{k−1}‖² + 2‖R_{k−1}‖²; (3.6) follows.
  - Lemma 3.2 is applied to r_k and r_{k−1}; this needs (H_a) only for a ≤ ⌊k/2⌋ + 1 ≤ k − 1.
  - I re-derived both series that show the monotonicity of (k/(k−1))^{2k−1} and (k/(k−1))^{2k−3}.
  - b_{k−1}/b_k ≤ 4/Q.
  - The bracket times e² is (2/64 + 32·1.578125/1600)·e² = 0.0628125·e² = 0.46412… < 9/16. It is monotone in γ, η and 1/Q, so the extreme values suffice.
- **Conclusion (lines 394–401):** ✓
  - The limit t₀ ↓ 0 is legitimate, and M = √2εKQ^{−1/2}.
  - σ ≥ 159t/160 by (Q1), so Q|h|/σ ≤ 0.2516 ≤ 1/2, and the remainder is at most M·2^{−n}.
- **Remark 3.4 (lines 404–410):** ✓
  - sup_s s^{−k}e^{−t/s} = (k/(et))^k for k > t, and k! ≤ e√k(k/e)^k.
  - The lower bound via x₀ ≡ 1 on [t/k, t(k+1)/k²] is correct, as is the radius of analyticity t.
- **Remark 3.5 (lines 412–418):** the polarization constant l^l/l! ≤ e^l gives ρ = R/e ✓.
- **Remark 3.6 (lines 420–422):** accurate ✓. γ ≤ 1/4 is used in exactly the places I found: (Q4) in Lemma 3.3, the k = 2 step, and the constant 0.46412 < 9/16 at k ≥ 3.

### Section 4

- **Lemma 4.1 (lines 426–432) and Corollary B (lines 434–436):** ✓
- **Corollary B′ (lines 438–440):** ✓
  - T_* < ∞ by the decay.
  - The shifted solutions take values in B̄.
  - The limit t₀ ↓ T_* is legitimate.
- **Corollary C (lines 442–462):** ✓
  - 2r₁ < r₀ is arranged, and the Taylor bounds for 𝒩 are correct.
  - A cut-off χ with |χ′| ≤ 1/2 on [1, 4] exists, and ‖Dφ‖ ≤ 2/r₁.
  - ‖D𝒢̃‖ ≤ ℓ₀ + 8C_𝒢ρ⁻²r₁ + 4C_𝒢ρ⁻²r₁ = ℓ₀ + 12C_𝒢ρ⁻²r₁ ≤ 1/4.
  - 𝒢̃ is smooth with bounded higher derivatives, and 𝒢̃ = 𝒢₀ on the open r₁-ball (line 459).
  - Bilinear case: C_𝒢 = ‖B‖, ρ = 1, ℓ₀ = 0 and r₁ = 1/(48‖B‖), with non-symmetric B allowed.
- **Remark 4.2 (lines 464–466):** ✓
- **Remark 4.3 (lines 468–473):** the m!/(m−l)! count and the binomial bound are correct ✓.

### Section 5

- **Lemma 5.1 (lines 479–485):** correct for M > 0; the case M = 0 is R1. The principal branch of z^α is continuous on the rotated sector, and Re z^α ≥ cos(αω/2)|z|^α ✓.
- **Proof of Theorem L (lines 487–527):**
  - Complexification preserves ‖L‖, since ‖L(u + iv)‖² = ‖Lu‖² + ‖Lv‖² ✓.
  - Step 1: Aw is absolutely continuous with support in [a, t′], (5.1) holds, and f is continuous with support in [a, 2a] ✓.
  - Step 2: the transforms are entire, the integration by parts is valid, and (5.3) holds ✓.
  - Step 3 ✓:
    - |1 + iμe^{iφ}|² = 1 − 2μ sin φ + μ² ≥ cos²φ, with the minimum at μ = sin φ;
    - the norm of the inverse of a normal operator is bounded accordingly;
    - the Neumann series gives (|cos φ| − ℓ)⁻¹ ≤ δ⁻¹.
  - Step 4, valid once R1 is fixed:
    - ‖V‖ ≤ M on S_δ ∩ {Im ζ ≥ 0};
    - the sector Σ has opening π − 2φ₁ < π and its boundary lies in S_δ;
    - V has exponential type (t′ − 2a)|ζ|;
    - Phragmén–Lindelöf is applied to ⟨V, h⟩.
  - Step 5: the bounds for W_±, Liouville, Plancherel, and the reduction to a countable dense set of h are correct ✓.
- **Remark 5.2 (lines 529–531):** ✓

### Section 6

- **Proposition 6.1 (lines 536–561):** ✓
  - t_* > 0.
  - (a) Vanishing to infinite order follows from (2.1); the difference is non-zero on (t_* − δ, t_*).
  - (b) follows from Corollary B′.
  - (c) P is smooth with ‖P‖ ≤ γ, and P = D𝒢(x₁) for t ≥ t_*.
  - The abstract's phrase "no closed ball centred at 0 whose interior contains the values of the two solutions after the extinction time" is equivalent to the radius condition at line 147. This is because sup_{t≥t_*}‖x₁(t)‖ is attained: x₁ is continuous and tends to 0 ✓.
- **Remark 6.2 (lines 564–566):** consistent with companion Theorem 5.5, where ‖x(t)‖ = (√3/2)ε(1 − t/t′)^{1/μ} for 0 ≤ t < t′, with 1/μ = 256/γ² ✓.
- **Problem 6.3 and Proposition 6.4 (lines 570–587):** ✓ Part (i) is direct; part (ii) applies Theorem L to the shifted difference.
- **Remark 6.5 (lines 588–596):**
  - (a) ✓
  - (b) The hypotheses of companion Lemma 6.5 are as stated: P of class C¹, self-adjoint, with ∫‖P′‖ < ∞ ✓.
  - (c) The reformulation of Miller's examples is the one in companion §1.4 ✓.
  - (c) The Del Santo–Prizzi claim is accurate: their uniqueness theorems assume an Osgood modulus of continuity in time, and their counterexample theorem covers every non-Osgood modulus, so "sharp" is right (checked against the published abstract and summary) ✓.
  - (d) ✓

### Section 7 (lines 598–605)

This section is accurate ✓:
- the general smooth case is stated as open;
- the list of known cases is correct: companion Theorem 1.3 and Corollary 6.7, Theorem L, and Corollaries B and B′;
- the constant 48 is not claimed to be optimal.

## 4. Nazarov–Zumbrun statements used (`data/src/P134/main.tex`)

NZ number theorems, lemmas, corollaries and remarks with one counter per section (lines 181–193). The cited items are at the following lines:

| NZ item | TeX line |
|---|---|
| Remark 1.1 | 455 |
| Remark 1.2 | 466 |
| Theorem 1.3 | 481 |
| Lemma 2.1 | 569 |
| Corollary 2.2 | 589 |
| Lemma 2.3 | 612 |
| Lemma 3.5 | 1415 |
| Remark 3.6 | 1514 |

§4 starts at line 1723 and §5 at line 1773. Every number the paper cites is correct.

- **Theorem 1.3 (lines 481–493).**
  - Hypotheses: A is bounded and self-adjoint, 𝒢 ∈ C^∞ satisfies (gprop) (lines 437–440), and x ∈ L^∞ is a weak L²_loc solution.
  - Conclusions: x is C^∞, all its derivatives decay exponentially, and ‖x^{(k)}(t)‖ ≤ Ct^{−k} on (0, 1). Here C depends on ‖x‖_∞, ‖A‖, k and sup‖D^j𝒢‖ for j = 1, …, k+1.
  - The paper's Theorem 2.1 and lines 62, 104 and 182 describe this accurately, up to O1.
- **Remark 1.2 (lines 466–477).** The constant 1/4 "can be weakened to … γ < 1, with essentially no change in the arguments"; the footnote (lines 471–475) is a two-line sketch. The paper's line 62, line 161 and Remark 3.6 describe it accurately, as a sketch.
- **Lemma 2.3 (lines 612–619).** This is the energy identity d/dt⟨Ax, x⟩ = 2⟨(Ax)′, x⟩ for weak solutions. The paper neither cites nor needs it: it uses the identity only for the C^∞ functions z_k (line 263), where it is immediate. What the paper does cite is NZ Lemma 2.1 and Corollary 2.2 (lines 150 and 237). Its Lemma 2.4 is a correct weighted, half-line version of them.
- **Remark 1.1 (lines 455–463).** NZ note that the bilinear case fits their framework for small sup|x|; the paper's line 68 says the same ✓.
- **§3 and the credit for L = 0.** NZ §3 shows that the Cauchy problem is ill-posed for indefinite A (paper line 56). NZ Lemma 3.5 and Remark 3.6 give the spectral representation, with uniqueness on the stable and unstable parts. This supports the credit for L = 0 at paper line 144 ✓.
- **§4 (lines 1723–1771).** A = ξ₁/⟨ξ⟩ with a bounded bilinear Q, cited to [MZ1] (line 1735); the further reductions are cited to [PZ1, Z1] (line 1744). See O2.
- **§5.** The quoted sentence (lines 1785–1786) is in the second paragraph. The Lipschitz "preliminary question" (lines 1795–1796) is in the next paragraph, as paper line 80 says ✓.

## 5. Companion paper (`paper/backward-uniqueness/main.tex`)

The companion also uses one counter per section (lines 7–15). Each item cited by the paper is at the expected place and says what the paper says it does:

| Cited item | Line | Content as cited |
|---|---|---|
| Theorem 1.1 | 72 | Lipschitz counterexample for a positive compact diagonal A |
| Theorem 1.2 | 94 | Counterexamples for every operator containing multiplication by s on some L²(0, η), including the kinetic multiplier |
| Theorem 1.3 | 108–117 | (a) A has closed range, or (b) A ≤ 0, each with Lip(𝒢) < 1; (c) A ≥ 0 injective and 𝒢 linear with ‖𝒢‖ < 1; (d) A ≥ 0 injective and 𝒢 ∈ C² with self-adjoint derivative of norm < 1, among C¹ solutions |
| §1.4 | 136 | Discussion of the classical theorems and of Miller's examples |
| Theorem 5.5 | 492 | Transport solution with finite-order extinction |
| Proposition 6.4 | 691 | Proof of Theorem 1.3(c) via a holomorphic semigroup for A^{1/2}e |
| Lemma 6.5 | 722 | Log-convexity (frequency-function) lemma |
| Corollary 6.7 | 748 | Consequence for NZ nonlinearities with self-adjoint derivative |
| Proposition 7.4 | 799 | Non-differentiability at 0 for the first construction |
| §7.3 | 858 | Open problems, with the two obstructions: indefinite A and non-self-adjoint D𝒢 |

The paper's citations of these items, at lines 80, 144, 147, 157, 159, 565, 591–595, 599 and 601, are all accurate. The companion's title matches the bibliography entry [Iv] ✓.

## 6. Credits, caveats and bibliography

- **Credits.**
  - The case L = 0 is credited to NZ §3 (Lemma 3.5 and Remark 3.6), and the case A ≥ 0 injective to [Iv, Theorem 1.3(c)] (line 144). Both credits are repeated in the novelty paragraph (line 159) ✓.
  - The Boltzmann application in Corollary C is credited to the reduction in NZ §4 ✓.
- **General smooth case stated as open:** in the abstract (line 44), at line 80, in §1.4 (line 147), in Problem 6.3 and Remark 6.5, and in Section 7 (lines 598–605) ✓.
- **γ > 1/4 caveat:** stated at line 161 and in Remark 3.6 (line 421). Every result that depends on NZ is stated under (1.2), with the constant 1/4. Theorem L does not use NZ and holds for every ‖L‖ < 1 ✓.
- **Other caveats:**
  - The Boltzmann reduction is used as stated in NZ and has not been re-examined (line 134) ✓.
  - The constant 48 is not optimized (line 134) ✓.
  - Large solutions of the bilinear model remain open (Section 7) ✓.
  - The novelty claim is hedged with "as far as we can tell" (line 159). I also found no works citing NZ in an online citation index.
- **Bibliography (lines 610–669).** There are 19 entries; every entry is cited, and every citation resolves (the compile reports no undefined references). I checked:
  - NZ: Kinet. Relat. Models 15 (2022), no. 4, 729–752; arXiv:2203.14862 ✓.
  - Del Santo–Prizzi: J. Math. Pures Appl. 84 (2005) ✓.
  - Stein–Shakarchi, Chapter 4, §3, is the Phragmén–Lindelöf section ✓.
  - Pazy §2.5 covers analytic semigroups ✓; the entry lacks a publisher (O3).
  - The remaining entries agree with standard bibliographic data as far as I checked. They are the classical backward-uniqueness papers, Diestel–Uhl, Favini–Yagi, Kato–Masuda, Miller, Métivier–Zumbrun and Pogan–Zumbrun.

## 7. Writing rules and compilation

- **Authorship:** Paata Ivanisvili is the sole author (line 38). In the PDF metadata of both the shipped PDF and my compiled copy, the Author field is "Paata Ivanisvili" and the Creator and Producer fields are empty.
- **Mentions of the tools:** they appear only in the mandated acknowledgment sentence (line 608), which is the last line of text before the bibliography. There is no other mention in `main.tex`, in the PDF text or in `code/`. Per `targets/ROLES.md`, I do not reproduce the names here.
- **Compilation:** I compiled a byte-identical copy of `main.tex` in `/tmp/sbu-audit2-6a79/build`.
  - Three pdflatex runs gave no errors, no warnings, and no overfull or underfull boxes.
  - The output has 15 pages.
  - Its pdftotext output is identical to that of the shipped `main.pdf`.

## 8. Constants script

I reran `code/check_constants.py`. Its output is identical to the shipped output file and ends with "All checks passed." Its numbers agree with my hand computations: 9.9716…, 87 354 > 87 000, 18.86 < 19, 0.46412… < 0.5625, and 159/160.

## 9. Numerical test of Theorem A (evidence only)

### Models

A = diag(λ_n) on ℝ^N. A few positive eigenvalues are "excited": their modes carry the free data, with decay rates μ_j = 1/λ_j. All other modes are slaved: the remaining positive eigenvalues, negative eigenvalues accumulating at 0, and a kernel. In every case I take the worst value γ = 1/4 (so K = 5/3) when computing Q.

**Models A and B.**
- The nonlinearity is 𝒢(x) = bW((Ux)∘(Vx)) + c₃W₃((U₃x)∘(V₃x)∘(Z₃x)), where U, V, W, … are random orthogonal matrices and ∘ is the entrywise product, with b = 1/4 and c₃ = 1/10. The quadratic part is a non-symmetric bilinear map, as in NZ's model.
- To satisfy (1.2) globally, I use 𝒢̃(z) = χ(‖z‖/ε)𝒢(z), with χ = 1 on [0, 1], χ = 0 on [4, ∞) and |χ′| ≤ 1/2. It agrees with 𝒢 on the ball that contains the orbit, and ‖D𝒢̃‖ ≤ 16bε + 80c₃ε², which is 0.145–0.155 here (the theorem needs at most 1/4).
- Cauchy constants: ρ = 1 and C_𝒢 = max(b + 3c₃ε, c₃).

**Model C.**
- The nonlinearity is 𝒢(x) = (1/8)W(sin(Ux) − Ux). It is entire, with 𝒢(0) = 0 and D𝒢(0) = 0.
- sup‖D𝒢‖ ≤ 1/4 holds globally, so no cut-off is needed, and ‖D^l𝒢‖ ≤ 1/8 for l ≥ 2, so ρ = 1 and C_𝒢 = 1/16.
- This allows amplitudes ε of order 1–3.

### Solutions

Bounded solutions are computed as convergent exponential sums x(t) = Σ_α c_α e^{−σ_α t}, with σ_α = Σ_j α_jμ_j; this is the stable-manifold expansion.
- For |α| ≥ 2 the coefficients solve (1 − λ_nσ_α)c_{α,n} = [𝒢(x)]_{α,n}. I solve this by Picard iteration, using FFT convolutions on the multi-index grid.
- Derivatives of all orders are then exact finite sums.
- Accuracy is checked in two ways: by the residual ‖Ax′ + x − 𝒢(x)‖ on 4002 times in [0, 10³], including t = 0, and by the decay of the coefficient mass with degree.

A first attempt with b = 1 and c₃ = 1/2 violated the cut-off condition (16bε + 80c₃ε² ≈ 0.93). Its expansion also failed to converge at t = 0 (residual 4·10⁻²), because of near-resonances between the fastest mode and powers of the slowest one, so I discarded it.

### Quantities measured

- R_k := sup_t t^k‖x^{(k)}(t)‖/k!, over 2401 log-spaced times in [10⁻⁹, 10³]. Theorem A gives R_k ≤ √2εKQ^{k−1/2}k^{−3/2}.
- The same quantity restricted to the kernel components ("kernel") and to the negative-eigenvalue components ("negative"), and the same quantity for (Ax)^{(k)}.
- S_k := sup_t t^{k−1/2}(∫_t^∞‖x^{(k)}‖²)^{1/2}/k!, computed with an exact Gram-matrix formula. Theorem A gives S_k ≤ εKQ^{k−1}k^{−2}.

### Model A: four time scales, N = 14

- Excited λ: 1, 1/10.5, 1/109.7 and 1/1047.3, with amplitudes 0.01, 0.015, 0.02 and 0.03.
- Slaved modes: 3 positive eigenvalues (down to 3·10⁻³), 5 negative eigenvalues (from −0.5 to −10⁻⁵), and a 2-dimensional kernel.
- Expansion: 3059 exponentials up to degree 14; the coefficient mass at degree 14 is 1.8·10⁻¹⁴.
- Residual ≤ 3.3·10⁻¹⁶, ε = 0.0339, and Q = 482.

| k | R_k/ε | (R_k/ε)^{1/k} | kernel/ε | negative/ε | (Ax)^{(k)}/ε | S_k/ε | pointwise bound/ε | L² bound/ε |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.236 | 0.236 | 1.5e-4 | 3.3e-4 | 0.109 | 0.212 | 51.7 | 1.67 |
| 2 | 0.169 | 0.411 | 1.1e-4 | 2.1e-4 | 0.080 | 0.091 | 8.8e3 | 2.0e2 |
| 5 | 0.109 | 0.642 | 6.1e-5 | 1.3e-4 | 0.052 | 0.035 | 2.5e11 | 3.6e9 |
| 10 | 0.078 | 0.775 | 4.3e-5 | 9.5e-5 | 0.037 | 0.018 | 2.3e24 | 2.3e22 |
| 20 | 0.055 | 0.865 | 3.1e-5 | 6.8e-5 | 0.026 | 0.0088 | 5.4e50 | 3.9e48 |
| 40 | 0.039 | 0.922 | 2.2e-5 | 4.8e-5 | 0.019 | 0.0043 | 8.6e103 | 4.4e101 |

### Model B: uniformity in A, N = 26

- Excited rates: 1 and Λ ∈ {10.5, 100.5, 1000.5, 10000.5}.
- Slaved modes: 8 positive eigenvalues (down to 2.8·10⁻⁸), 12 negative eigenvalues (from −0.5 to −10⁻⁹), and a 4-dimensional kernel.
- Amplitudes about 0.02 (slow mode) and 0.03 (fast mode).

| Λ | ε | Q | residual | max_k R_k/ε | max_k (R_k/ε)^{1/k} | R_40/ε | max kernel/ε | max negative/ε | max S_k/ε |
|---|---|---|---|---|---|---|---|---|---|
| 10.5 | 0.0361 | 542 | 4.6e-17 | 0.310 | 0.9289 | 0.052 | 1.7e-4 | 5.8e-4 | 0.266 |
| 100.5 | 0.0361 | 542 | 3.0e-17 | 0.306 | 0.9289 | 0.052 | 1.8e-4 | 5.5e-4 | 0.254 |
| 1000.5 | 0.0361 | 542 | 3.3e-17 | 0.306 | 0.9289 | 0.052 | 1.8e-4 | 5.2e-4 | 0.253 |
| 10000.5 | 0.0362 | 545 | 5.9e-17 | 0.307 | 0.9289 | 0.052 | 1.8e-4 | 5.0e-4 | 0.253 |

### Model C: strong nonlinearity and large amplitude, N = 19

- Excited rates: 1, 5.37 and 31.23, with equal amplitudes a.
- Slaved modes: 5 positive eigenvalues (down to 10⁻⁴), 8 negative eigenvalues (from −0.5 to −10⁻⁹), and a 3-dimensional kernel.
- Expansions: up to 8435 exponentials (odd degrees only, up to degree 35); the coefficient mass at the truncation degree is at most 1.3·10⁻¹⁴.

| a | ε | sup_t‖D𝒢(x(t))‖ | Q | residual | max_k R_k/ε | max_k (R_k/ε)^{1/k} | R_40/ε | max kernel/ε | max negative/ε |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 0.868 | 0.013 | 2.1e5 | 9.4e-16 | 0.232 | 0.9205 | 0.036 | 1.8e-4 | 4.6e-4 |
| 1.0 | 1.745 | 0.049 | 8.3e5 | 2.6e-15 | 0.234 | 0.9208 | 0.037 | 7.2e-4 | 1.8e-3 |
| 1.5 | 2.643 | 0.101 | 1.9e6 | 4.8e-15 | 0.237 | 0.9212 | 0.038 | 1.6e-3 | 4.1e-3 |

### Interpretation

- **The k!·t^{−k} factor is attained.** In every run, R_k ≤ 0.31ε for 1 ≤ k ≤ 40, and R_k decays only like k^{−1/2}. This is the profile of a single decaying exponential, for which sup_t (μt)^k e^{−μt}/k! = k^k e^{−k}/k! ≈ (2πk)^{−1/2}, independently of μ. So these solutions really do grow like k!·t^{−k}; Remark 3.4 shows that this factor cannot be improved in general.
- **The geometric factor Q^k does not appear.** The empirical rate (R_k/ε)^{1/k} stays below 0.93, while Q ranges from 482 to 1.9·10⁶. The bounds of Theorem A hold with large margins: the ratio of actual to bound is at most 6·10⁻³ at k = 1 and decreases geometrically.
- **The bound is on x^{(k)} itself.** The tables measure x^{(k)}, not only (Ax)^{(k)}, which is smaller in every run. The kernel and negative-mode components follow the same k!·t^{−k} law with small constants, since these components are slaved and quadratically small.
- **No dependence on A.** Across Model B, the fastest time scale varies over four decades, the spectrum accumulates at 0 from both sides, and there is a kernel. Even so, max_k R_k/ε changes by less than 2% and the growth rate by less than 10⁻⁴.
- **Limitations.** These are finite-dimensional diagonal models, and the solutions are exponential sums. For such sums, R_k ≤ Σ‖c_α‖/√(2πk) holds automatically. So the test cannot probe the constant Q or the hard parts of the proof, such as the absorption at k = 2 or infinite-dimensional, non-normal couplings. What it does confirm is consistency with the theorem, the k!·t^{−k} rate, and the absence of any dependence on A across a nontrivial multiscale family.

Scripts and outputs: `/tmp/sbu-audit2-6a79/numerics2.py`, `numA.txt`, `numB.txt`, `numC1.txt` and `numC15.txt`. I stopped a further run at a = 2.0 before it finished, because its L² step needs about 7 GB and the shared machine was already under memory pressure.

## 10. Summary of revisions

- **Required:** R1, the case M = 0 in Lemma 5.1 (lines 480, 484 and 518).
- **Optional:** O1, a footnote on NZ's "for all k" (lines 59–61 and 182); O2, the citation for the Boltzmann reductions (line 64); O3, the Pazy publisher (lines 660–661).

## Re-review of the revision

**Files re-reviewed:** `main.tex` (677 lines, md5 `0889e701ab1c2731b65bf4085c5af603`) and `main.pdf` (16 pages, md5 `65124772bad531376d4419b53af88080`). Both checksums match `REVISIONS.md`. In this section, line numbers refer to the revised `main.tex`. I located the changes from `REVISIONS.md` and from a word-by-word comparison with my saved copy of the audited version, and I read every changed passage. I did not read the other audit report.

### Final verdict: PASS

All four items of my report are resolved correctly. The other changed passages are correct, the new credits and locators match the cited sources, the new bibliographic data are right, and the paper compiles cleanly. I found no new errors and request no further revisions.

### My items

- **R1 (Lemma 5.1): resolved.** Line 484 now chooses R₀ with |F_ε| ≤ M + η on Σ ∩ {|z| ≥ R₀}. Such an R₀ exists for every η > 0, including when M = 0, because F_ε → 0 at infinity in Σ.
  - The maximum principle on Σ ∩ {|z| < R}, for R ≥ R₀, gives |F_ε| ≤ M + η there, and hence on all of Σ.
  - The resulting bound does not involve R₀, so letting η → 0 and then ε → 0 is legitimate.
  - The statement (line 480) still allows M ≥ 0. So Step 4 of the proof of Theorem L (lines 518–522) is now covered; there M = δ⁻¹‖f‖_{L¹} vanishes when f = ψ′Ae = 0.
- **O1 (footnote to line 182): resolved.** The footnote does four things:
  - it quotes NZ's "for all k";
  - it notes that the case k = 0 would also require 𝒢 to be bounded;
  - it says that the constants of NZ Theorem 1.3 depend only on sup‖D^j𝒢‖ for 1 ≤ j ≤ k+1 (NZ TeX line 493);
  - it replaces 𝒢 by 𝒢∘π_R, where π_R(z) = h(‖z‖)z/‖z‖, with h(r) = r for r ≤ R, 0 ≤ h′ ≤ 1, and h constant for large r.

  I checked its claims:
  - Dπ_R(z) is self-adjoint. Writing r = ‖z‖, it has eigenvalue h′(r) in the radial direction and h(r)/r on the orthogonal complement. Since h(r) ≤ r, its norm is at most 1.
  - Because h is constant for large r, π_R has bounded derivatives of all orders.
  - So 𝒢∘π_R vanishes at 0, satisfies ‖D(𝒢∘π_R)‖ ≤ 1/4, and has bounded higher derivatives.
  - 𝒢∘π_R is bounded, because π_R has bounded range and 𝒢 is Lipschitz.
  - 𝒢∘π_R agrees with 𝒢 on the ball of radius R ≥ ‖x‖_{L^∞}.
- **O2 (line 64): resolved.** The reductions are now credited to [PZ, Z1]. The new entry [Z1] (line 672) agrees with NZ's own entry for this work (NZ TeX line 2107) and with the online records. Those records give arXiv:1612.06489 and publication in the proceedings of the XVI International Conference on Hyperbolic Problems (Aachen, 2016), "Theory, Numerics and Applications of Hyperbolic Problems II", volume 237 of a proceedings series, 2018, pages 691–714.
- **O3 (line 664): resolved.** The Pazy entry now gives the series (Applied Mathematical Sciences 44), the publisher, the place (New York) and the year (1983). These are the standard data for this monograph.

### Other changed passages

- **Abstract (line 44).** NZ's hypothesis now reads "𝒢 is smooth with bounded derivatives, 𝒢(0) = 0 and sup‖D𝒢‖ ≤ 1/4". This agrees with (1.2) and the new footnote. The linear result is now attributed to "the Fourier–Laplace transform method of Lyubič and of Agmon and Nirenberg" ✓.
- **Line 80 and Remark 6.2 (line 565).**
  - The new sentence on the companion's constructions matches its source. For the construction of [Iv, Theorem 1.1], [Iv, Proposition 7.4] concludes that no continuous nonlinearity for which the curve is a solution is differentiable at 0. That proposition is at companion TeX line 799, the fourth numbered item of its Section 7 ✓.
  - Remark 6.2 now treats all three cases of [Iv, Theorem 1.2]:
    - Case (a): the norm (√3/2)ε(1 − t/t′)^{256/γ₀²} is that of the solution in [Iv, Theorem 5.5] ✓.
    - Case (b): [Iv, Corollary 5.6] is the time-rescaled solution, with norm ‖x(t/η)‖ at time t ✓.
    - Case (c): the proof of [Iv, Theorem 5.11] gives ‖x(t)‖² ≥ ½‖X(Θ(t))‖². By [Iv, §5.1 and Lemma 5.1(c)], ‖X(Θ(t))‖ = b₀δ^{1/2}‖χ‖e^{−Θ(t)} with e^{−Θ(t)} = (1 − t/t′)^{1/μ}. So ‖x(t)‖ ≥ c(1 − t/t′)^{1/μ} with c = b₀δ^{1/2}‖χ‖/√2 ✓.
  - So in each case the solution vanishes only to finite order. Proposition 6.1(a) excludes such solutions, and so does NZ Theorem 1.3 directly. If x were C^∞ at t′, all its derivatives there would vanish, since x ≡ 0 after t′. That would force ‖x(t)‖ = o((t′ − t)^N) for every N ✓.
  - The added phrase "by a classical method" agrees with the new credits.
- **Line 104.** Two additions, both correct ✓: "and λ > 0" in the scaling remark, and "letting ρ → ∞ in (1.5), one can take Q = 40" for linear 𝒢, which agrees with my earlier check of (1.5).
- **Credits for Theorem L (line 144) and related passages (lines 152, 157, 159 and 477).**
  - **Special cases.** The case L = 0 follows from NZ §3 (Lemma 3.5 and Remark 3.6). The cases of closed range and A ≤ 0 follow from [Iv, Theorem 1.3(a),(b)], which the companion states for every 𝒢 with Lipschitz constant less than 1, without assuming bounded solutions (companion line 119). The case A ≥ 0 injective is [Iv, Theorem 1.3(c)], proved by the semigroup argument of [Iv, Proposition 6.4] ✓.
  - **The method** is credited to Lyubič [Ly] and to [AN1, §1]. I checked this against a scanned copy of the journal version of AN1.
    - Section 1 ("Finite Cauchy problem", p. 130) introduces its Theorem 1.1 as "essentially the same as a result of Yu. I. Lyubič".
    - Theorem 1.1 concerns Lu = (1/i)u′ − Au = 0 on [0, T] with u(T) = 0. It assumes that R(λ) = (λ − A)⁻¹ exists on a simple Jordan arc going to infinity inside a closed angle in the open upper half-plane, with ‖R(λ)‖ = O(e^{a Im λ}) for some a ≥ 0. If T > a, then u = 0 for t ≥ a.
    - The proof extends u by 0, takes the Fourier transform, and applies the Phragmén–Lindelöf and Paley–Wiener theorems.

    So the description at line 157 is accurate. Moving AN1 out of the list of logarithmic-convexity papers there is a correction.
  - **The deduction for injective A (line 144) is correct.**
    - From (Ae)′ = −(I − L)e, the function v := Ae satisfies (1/i)v′ = i(I − L)A⁻¹v. This is AN1's convention, with D = (1/i)d/dt and L = D − 𝒜.
    - The operator 𝒜 = i(I − L)A⁻¹, with domain ran A, is closed, since A⁻¹ is closed and I − L is invertible.
    - A direct computation confirms that (λ − 𝒜)·iA(I − L + iλA)⁻¹ = I on H and that iA(I − L + iλA)⁻¹(λ − 𝒜) = I on ran A.
    - By Step 3, ‖(I − L + iλA)⁻¹‖ ≤ δ⁻¹ when |cos arg λ| ≥ ‖L‖ + δ. So the resolvent is bounded by ‖A‖/δ on each such ray in the upper half-plane, and AN1's Theorem 1.1 applies with a = 0.
    - AN1 state the theorem for regular solutions: u(t) lies in the domain and Du is piecewise continuous. A mollification in time commutes with the constant-coefficient equation and supplies such solutions. Injectivity of A then gives e = 0 ✓.
  - **Novelty (line 159).** The paragraph now says that Theorem L "is new, if at all, only in the generality stated" and lists the known special cases, consistently with line 144 ✓.
- **Line 155.** [AN1, Chapter IV, Theorem 4.4] lies in §12 ("Sufficient conditions") of Chapter IV ("Regularity of solutions").
  - Hypothesis: the resolvent exists in a double sector |arg(±λ)| ≤ α < π/2, |λ| ≥ N₀, with ‖R(λ)‖ = O(exp{A|Im λ| + ε|λ|}) for every ε > 0.
  - Conclusion: a C¹ solution of Lu = f with values in the domain, where f is analytic on |t| < a, is analytic on |t| < a − A.

  The paper summarizes this accurately. Its application is also right. Under the hypotheses of Theorem A with 𝒢 = L, NZ make x, and hence v = Ax, smooth. Step 3 gives a bounded resolvent in a double sector, so A = 0. Hence v is analytic, and so is x = −(I − L)⁻¹v′ ✓. The added sentence on what Theorem A gives beyond this (nonlinear 𝒢, non-injective A, a radius independent of A) is accurate.
- **Line 409.** The citation "[NZ, Remark 2.4]" is right ✓.
  - NZ's Section 2 contains Lemma 2.1, Corollary 2.2 and Lemma 2.3 (TeX lines 569, 589 and 612), and then this remark (TeX line 1147).
  - The remark uses the diagonal flow Ax′ = −x on ℓ², with initial data e_n evaluated at t = a_n, to show that t^{−k} cannot be improved as t → 0⁺.
  - It says that the maximum of z^{−k}e^{−t/z} is e^{−1}t^{−k}, attained at z = t. The maximum is in fact (k/(et))^k, attained at z = t/k. But the value at z = t is a valid lower bound, so NZ's conclusion and the paper's citation stand. The paper's own Remark 3.4 uses the correct value.
- **Line 421.** "the constant 48 in the bilinear case by 12/γ" is right, since 48 = 12/(1/4) ✓.
- **Remark 5.2 (line 530).** The new observation that a bound on a single ray in the open upper half-plane suffices is correct ✓. On the real axis ‖V(ζ)‖ ≤ ‖w‖_{L¹}. So Lemma 5.1 applies in each of the two sectors between the real axis and the ray, both of opening less than π, with the exponential-type bound of Step 4.
- **New entry [Ly] (lines 648–649).** Yu. I. Lyubič, "Conditions for the uniqueness of the solution to Cauchy's abstract problem", Dokl. Akad. Nauk SSSR 130 (1960), no. 5, 969–972; English translation in Soviet Math. Dokl. 1 (1960), 110–113 ✓.
  - The original data match the online contents of that journal issue and an online index of the author's papers.
  - The translation data match AN1's own bibliography and a later journal citation.
- **Entry [AN1].** It is unchanged (Comm. Pure Appl. Math. 16 (1963), 121–239), and it agrees with the journal ✓.

### Compilation, metadata and writing rules

- **Compilation.** I compiled a copy of the revised `main.tex` in `/tmp/sbu-audit2-6a79/rebuild`.
  - Three pdflatex runs exited normally, with no warnings, no undefined or multiply defined references, and no overfull or underfull boxes.
  - The output has 16 pages and no Type 3 fonts.
  - Its pdftotext output is identical to that of the shipped `main.pdf`. The PDF checksums differ only because the two files carry different creation dates.
- **Bibliography.** There are 21 entries. Each is cited, and every citation resolves. [Ly] and [Z1] are numbered [13] and [21], as `REVISIONS.md` states.
- **Authorship and metadata.** Paata Ivanisvili is the sole author (line 38). In both the shipped and the rebuilt PDF, the title is correct, the Author field is "Paata Ivanisvili", and the Creator and Producer fields are empty.
- **Mentions of the tools.** They still appear only in the mandated acknowledgment sentence (line 608). No company names appear in `main.tex` apart from publishers in bibliography entries, which the naming rule does not cover.
- **Constants script.** `code/` is unchanged, and rerunning `code/check_constants.py` reproduces the shipped output exactly.

### Note on a declined item of the other audit

According to `REVISIONS.md`, a suggestion of the other audit was not applied: dropping the locator "lines 1785–1786 of its source file" (line 70). The reason given is that the brief specifies that location. The locator is accurate, since NZ's TeX lines 1785–1786 contain the backward-uniqueness question, and it does not affect correctness.

### Summary

Final verdict: **PASS**. No revisions are required.
