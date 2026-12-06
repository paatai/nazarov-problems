# Audit #2: "On the exponent in the Amrein–Berthier–Nazarov uncertainty inequality"

Audited files: `paper/abn-constant/main.tex` and `main.pdf` (7 pages). This is an independent referee audit based only on the paper, the cited literature (downloaded and read), and my own calculations. I did not read `AUDIT_paper_1.md` or anything under `targets/`. Line numbers refer to `main.tex`. Theorem and equation numbers refer to the compiled PDF.

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical error. I checked every statement and proof line by line and recomputed every explicit constant. I also tested the main inequality numerically by discretizing the time–frequency limiting operator for many sets, compared each cited statement against its source, and compiled the paper cleanly. The revisions below concern how novelty is presented, one overstated word ("sharp"), and the precision of some citations.

### Minor revisions requested

1. **Mention [AS] where novelty is claimed** (line 94, and ideally the abstract). The sentence "We have not found Theorem 1.2 in the literature" is accurate as far as I can tell. However, the reader only learns in Remark 4.7 that the Abreu–Speckbacher preprint [AS, Theorem 1.1], if correct, implies a *stronger* statement for exactly the same class of pairs: C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2. Please add one sentence after line 94 saying this, and present Theorem 1.2 as an unconditional short proof that is independent of [AS].
2. **"Sharp bound" in Remark 4.7** (line 256). The bound 2e^{πT}+3/2 is sharp only in the exponent. For two intervals, C ∼ e^{πT}/(π√(2T)) (Proposition 1.1), so the bound is too large by a factor of about 2π√(2T). Suggested wording: "…give C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2, the first inequality being sharp, whenever one of the two sets is an interval." Question 5.3 already uses this correct form.
3. **Cite Donoho–Stark directly** (Remark 4.7 and Question 5.3). The conjecture that [AS] attributes to Donoho and Stark is Conjecture 1 in D. L. Donoho and P. B. Stark, *Uncertainty principles and signal recovery*, SIAM J. Appl. Math. 49 (1989), no. 3, 906–931: "max ‖P_W P_T‖, where W is an interval and T ranges over measurable sets with |T||W| = C, is attained when both W and T are intervals." They proved it for |W||T| ≤ 0.8 in IEEE Trans. Inform. Theory 39 (1993), no. 1, 257–260. Cite both. Question 5.3 is the natural two-set version of that conjecture and could be described that way.
4. **Cite the correct Turán lemma** (Remark 4.6, line 243; Section 5, line 264). The paper says Nazarov's proof of Theorem 2.2 uses "his Turán lemma [Na, Theorem I]". In the original, that proof invokes "the Turán lemma for polynomials on the circle", which is **[Na, Theorem 1.4]** (p(z) = Σ c_k z^{m_k} with arbitrary integers m_1 < … < m_n). Theorem I is the version for exponential polynomials on an interval. Line 264 has the same issue: in the periodized argument the obstruction is a set of sparse *integer* frequencies, so again the relevant statement is [Na, Theorem 1.4]. Suggested replacement: "[Na, Theorem 1.4] (the circle version of [Na, Theorem I])".
5. **Attribute the identity in Lemma 2.1** (line 112). The proof says "Eliminating γ gives the identity in (2.1)". Nazarov states C = C′+1+√(C′(C′+1)) ≤ 2C′+3/2 himself (Russian original, §2.2, p. 26). Write "as noted in [Na, §2.2]".
6. **Verify the English wording of the Nazarov quotation** (lines 59–63). The content matches the Russian original exactly; see §4 below. I could not access the printed English translation, because the AMS site returned 403, so the verbatim English wording remains unverified. Please check the quotation against St. Petersburg Math. J. 5 (1994) and add the English page number next to "[Na, p. 28]".
7. **Clarify the wording in Remark 5.2** (line 271). "It would give the exponent π+κ₁ and no better" can be read as saying that π+κ₁ would be optimal. Suggested: "this route gives the exponent π+κ₁".
8. **Optional additions:**
   - (a) In Remark 4.4, note that the earlier non-sharp Remez constants for trigonometric polynomials quoted in [TY, §1] would give only exponents 8π and 4π in Theorem 1.2 by the same argument. These are Erdélyi's C(n,s) ≤ e^{4ns} and Ganzburg's C(n,s) ≤ e^{2ns}. This shows why the sharp constant of [TY] is essential.
   - (b) In Remark 5.2, cite P. Jaming, *Nazarov's uncertainty principles in higher dimension*, J. Approx. Theory 149 (2007), no. 1, 30–41. Jaming's derivation in [Ja] that his Conjecture 5.3 implies "bounds of Nazarov type in every dimension" relies on the convex case proved in that 2007 paper.
   - (c) Optionally mention that D. Zelent, arXiv:2610.01299 (2026), already builds on [AS, Theorem 1.1]. It is also unrefereed.

None of these items affects the validity of any stated result.

---

## 1. Mathematical correctness, line by line

### 1.1 Setup and Section 2

- **Normalization** (line 46). With f̂(λ) = ∫ f e^{−2πiλx} dx, the Fourier transform is unitary, and transforming twice sends f(x) to f(−x). Every later constant is consistent with this choice: the kernel sin 2πb(x−y)/(π(x−y)), c = 2πab, σ = 2πa, and the Gaussian e^{−πx²} being its own transform. ✓
- **Lemma 2.1 (angle formulas).** I checked these against Nazarov §2.2 (Russian original, pp. 25–26), where they appear as C′ = ctg²α and C = 1/(2 sin²(α/2)) with cos α = γ. In terms of γ they are C′ = γ²/(1−γ²) and C = 1/(1−γ). I re-derived both from the two-projection identity. For unit f, ‖P_{E^c}f‖² + ‖P_{Σ̂^c}f‖² = 2 − ⟨(P_E+P_Σ̂)f,f⟩, so its infimum is 2 − ‖P_E+P_Σ̂‖ = 1 − ‖P_E P_Σ̂‖, using ‖P+Q‖ = 1+‖PQ‖ for orthogonal projections. The infimum is approached by f = g+h with g ∈ L²(E), h ∈ PW_Σ unit vectors and Re⟨g,h⟩ ≈ γ. Likewise ∫_Σ|f̂|² ≤ γ²‖f‖² on L²(E) gives the formula for C′. Eliminating γ gives C = 1+C′+√(C′(1+C′)), and √(C′(1+C′)) ≤ C′+1/2 by AM–GM, so 1+C′ ≤ C ≤ 2C′+3/2. ✓ The sampling statement also holds: ‖g‖² − ‖P_E g‖² ≥ (1−γ²)‖g‖² on PW_Σ, with equality approached, since sup ‖P_E g‖² = ‖P_E P_Σ̂‖². ✓ The formula C = 1/(1−γ) needs no extra assumption. Nazarov's extra assumption, that each subspace contains vectors at angles near π/2 to the other, is used only to describe the image of the unit ball. ✓
- **Lemma 2.2.** Translation, modulation and dilation are unitary and map the subspaces as stated. Part (b): F(L²(E)) = PW_{−E} and F(PW_Σ) = L²(Σ), so γ(E,Σ) = γ(Σ,−E). ✓ Numerically, γ²(E,Σ) and γ²(Σ,−E) agree to 8.9·10⁻¹⁶ for an asymmetric pair of multi-interval sets.
- **Lemma 2.3.** For f ∈ L²(E), P_Σ̂ f(x) = ∫ f(y) sin(2πb(x−y))/(π(x−y)) dy, and the substitution x = as, y = at yields the kernel sin(c(s−t))/(π(s−t)) on L²(−1,1) with c = 2πab = (π/2)|E||Σ|. ✓
- **(2.2):** C′ = λ₀/(1−λ₀) = 1/(1−λ₀) − 1 and C = 1/(1−√λ₀). ✓

### 1.2 Proposition 1.1 (two intervals)

- **Asymptotics.** C = (1+√λ₀)/(1−λ₀) ∼ 2/(1−λ₀). Substituting c = πT/2 into the Fuchs–Slepian formula 4√π c^{1/2} e^{−2c} gives 2π√(2T) e^{−πT}. Hence C ∼ e^{πT}/(π√(2T)) and C′ ∼ e^{πT}/(2π√(2T)). ✓ The translation to Reznikov's normalization (angular frequency, spectrum in [−σ,σ], hence Σ = [−σ/2π, σ/2π] and πT = 2Rσ) is correct. His sharp constant C(R,σ) is 1+C′ by the last part of Lemma 2.1, and his formula (8), e^{2Rσ}/(4√(πRσ))·(1+O(1/(Rσ))), equals e^{πT}/(2π√(2T)). ✓ I checked this against Reznikov, C. R. Acad. Sci. Paris 348 (2010), Theorem 2.1, eqs. (5) and (8).
- **Upper bound (3.1 and the Hardy-space argument).** I re-derived each step.
  - Write r = p+iq. Then p² − q² = b² − x² + y² and pq = −xy. If p ≤ |y|, then |q| ≥ |x|, so p² − q² ≤ y² − x², a contradiction. ✓
  - Fe^{±iσz} are Fourier transforms of L² functions on [0,2a], so they lie in H²(ℂ±) by [Ru, Thm 19.2]. ✓
  - |e^{−σ(r±iz)}| = e^{−σ(Re r ∓ Im z)} < 1 by (3.1), hence G ∈ H²(ℂ±). ✓
  - Boundary values: g₊ = g₋ = F e^{−σ√(b²−t²)} on (−b,b), and |g±| = |F| on |t| > b. ✓
  - Adding the two Cauchy formulas, using the zero-integral identity in the opposite half-plane, gives (1/2πi)∫ φ/(t−z) = G off ℝ. ✓
  - On (−b,b) this reads G = (i/2)Hφ. The sign is irrelevant because H is unitary. ✓
  - ∫_{−b}^{b}|G|² ≤ ‖φ‖²/4 ≤ ∫_{|t|>b}|F|², and |F| ≤ e^{σb}|G| on (−b,b), with 2σb = 4πab = πT. ✓ Hence C′ ≤ e^{πT} and C ≤ 2e^{πT}+3/2. ✓
- **Lower bound.**
  - The Rayleigh quotient (3.2) is correct with 𝒢(ξ) = ∫ g e^{−iξt}, since ⟨Q_c g,g⟩ = (2π)⁻¹∫_{−c}^{c}|𝒢|². ✓
  - The Kaiser–Bessel identity (3.3) is proved correctly: Φ is entire on ℂ³ and equals 4πS(ζ·ζ) on ℝ³, dσ = dt dθ in the stated coordinates, and ζ = (c,0,−iξ) gives ζ·ζ = c² − ξ². ✓ It also agrees numerically to 12 digits at six values of ξ (c = 3).
  - In and Out integrals: the substitutions are correct. Splitting at 1 and c gives Out ≤ 8(1/2 + log c + 1)/c = 8(log c + 3/2)/c. ✓ For In, on w ∈ [c/2, c]: sinh w ≥ ½e^w(1−e^{−c}), and c² − w² = (c−w)(c+w) ≤ 2c(c−w). With s = c − w this gives the stated bound, and ∫_0^{c/2} e^{−2s}s^{−1/2} ds = √(π/2)·erf(√c), which leads to the displayed formula. ✓
  - Numerical facts: (log c + 3/2)c^{−1/2} is decreasing for c > e^{1/2}, and its value at c = 2 is 1.550789 < 1.56. ✓ (1−e^{−2})² erf(√2) = 0.713627 > 0.71, and the expression is increasing as a product of increasing positive functions. ✓ (8/√π)·1.56/0.71 = 9.917023 < 9.92 ≤ 10. ✓ Finally 2c = πT and 10c = 5πT. ✓
- **Remark 3.1.** ‖e^{−πx²}‖² = 2^{−1/2}, and each tail equals 2^{−1/2} erfc(√(2π)a), so C ≥ 1/(2 erfc(√(2π)a)) with exponent π/2, since T = 4a². ✓ The equality claim for f = ψ + P_Σ̂ψ/‖P_Σ̂ψ‖ also holds: ‖f‖² = 2+2γ, each tail equals 1−γ², and the ratio is 1/(1−γ). ✓

### 1.3 Theorem 4.1 compared with Tikhonov–Yuditskii

I downloaded arXiv:1809.09726 (published as Constr. Approx. 52 (2020), 233–246). Theorem 4.1 in the paper reproduces **[TY, Theorem 1.1]** exactly. The class 𝒩_n consists of *complex* trigonometric polynomials of degree at most n, n ∈ ℕ. The hypothesis is (1.1) of [TY], |{x ∈ [0,2π): |Q(x)| ≤ 1}| ≥ 2π − s with 0 < s < 2π. The conclusion is ‖Q‖_{C[0,2π)} ≤ T_{2n}(sec(s/4)), with the same equality case e^{ic₁}T_{2n}(sec(s/4) cos((x−c₀)/2)). ✓ The sentence about [TY, Theorem 1.2] (algebraic polynomials of degree n on the circle, bound T_n(sec(s/4))) is also accurate, as is the remark that this confirms a conjecture of Erdélyi (TY, p. 3). ✓ Complex coefficients matter here, because the periodized function G in Lemma 4.3 is complex-valued, and [TY] allows them.

### 1.4 Lemmas 4.2 and 4.3, Remark 4.4

- **Lemma 4.2.** arccosh(sec u) = log(sec u + tan u) = ∫_0^u sec t dt ≤ u sec u, and T_k = cosh(k·arccosh) is increasing on [1,∞). ✓
- **Lemma 4.3.** Each step checks out.
  - κ_ε is the Fourier transform of the triangle function, with κ_ε ≤ min{1, (πελ)⁻²}. ✓
  - h = f∗τ_ε is continuous and supported in [−a−ε, a+ε]. Φ ∈ L¹ and inversion holds pointwise. ✓
  - Periodization error: Σ_{j≠0} 4‖f‖₁/(π²ε²j²P²) = 4‖f‖₁/(3ε²P²), using Σ_{j≠0} j⁻² = π²/3. ✓
  - The Fourier coefficients are c_m = P⁻¹h(−m/P) by Fubini, and they vanish for |m| > ⌊(a+ε)P⌋. Since G is continuous, Q is a trigonometric polynomial everywhere, and N ≥ 1 because P > 1/a. ✓
  - s = 2π|U|/P ∈ (0, 2π) because P > |U|. The exceptional θ-set has measure at most s. ✓
  - 2N·s/4 = Nπ|U|/P ≤ π(a+ε)|U|, and s/4 < π/2. ✓
  - |λ₀| < P/2 places λ₀ in the fundamental domain. Letting P → ∞ and then ε → 0 gives the claim. ✓
- **Remark 4.4.**
  - |cos(2π(a−ε)√(z²−r²))| ≤ e^{2π(a−ε)(|z|+r)} and |κ_ε(z)| ≤ e^{2πε|z|}, which gives the stated bound. ✓
  - Ψ ∈ L²(ℝ), |Ψ| ≤ 1 off (−r,r), and Ψ(0) = cosh(2π(a−ε)r). ✓
  - [Ru, Thm 19.3] is the correct Paley–Wiener theorem; Rudin's numbering is 19.2 for the half-plane H² theorem and 19.3 for the exponential-type theorem. ✓
  - The equivalence with the entire-function form (type σ = 2πa, so σ|U|/2 = πa|U|) and the equality case cos(σ√(z²−r²)) on U = (−r,r) are correct. ✓

### 1.5 Proof of Theorem 1.2 and its constants

- **τ > 0.** f has finite-measure support, so f ∈ L¹, and F extends to an entire function. If F vanished on a set of positive measure, then F ≡ 0. ✓
- **Chebyshev step.** |A| ≤ δ|Σ| and |U| ≤ (1+δ)|Σ|. Lemma 4.3 applied to f/√λ_* with a = |E|/2 gives sup|F|² ≤ λ_* cosh²(π(1+δ)T/2). Then ∫_Σ |F|² ≤ |Σ|λ_* cosh²(…) = δ⁻¹τ cosh²(…), which is (1.5). ✓
- **Case Σ an interval.** This reduces to the first case via Lemma 2.2(b). If E is unbounded, it is now the frequency-side set, which is allowed. ✓
- **Constants.** δ = η/π gives C′ ≤ (π/η)e^{(π+η)T}, hence C ≤ 2C′+3/2 ≤ (2π/η+3/2)e^{(π+η)T}. δ = 1/(πT) gives C′ ≤ πT·e^{πT+1}. ✓ Sharpness of the exponent follows from (1.4). ✓
- **Remark 4.5 (sampling form):** 1 + C′ ≤ 1 + eπT·e^{πT}. ✓

### 1.6 Remarks 4.6 and 4.7, Section 5

- **Remark 4.6 (second proof sketch).** I re-derived the stated bound.
  - With v uniform on (1, 1+δ), the lattice-averaging computation gives E_v‖q‖² ≤ (1+δ)(1+2δ)δ⁻¹∫_{ℝ∖Σ}|f̂|². The m-sum for x ≥ ε is bounded by (1+δ) + (1+δ)²/δ. The paper's factor 2 corresponds to choosing a good v. ✓
  - The measure count is 1 − (1+δ)ρ − δρ = 1 − β. ✓
  - The degree is at most T/ρ, and [TY, Thm 1.2] with s = 2πβ together with Lemma 4.2 gives the exponent π(1+2δ)sec(πβ/2)T. Dividing by εv ≥ ρ/|E| and integrating over Σ gives exactly the displayed bound. ✓
  - With δ ≍ η and ρ ≍ η^{1/2}, the prefactor is O(Tη⁻³), and absorbing the factor T costs one more η⁻¹, so A_η is of order η⁻⁴. ✓
  - The only citation issue is the "Theorem I" reference; see revision 4.
- **Remark 4.7.** The description of [AS, Theorem 1.1] is accurate. For Ω a bounded interval and |E| = s, the maximal L²-concentration in PW_Ω on E is attained when E is an interval; that is, γ(E,J) ≤ γ(I,J). [AS] attribute this to Donoho–Stark. The deduction for C via Lemma 2.2(b) is correct. Only the word "sharp" needs changing; see revision 2.
- **Conjecture 5.1 and the following paragraph** are correctly hedged.
- **Remark 5.2.** I checked this against the published Ann. Inst. Fourier 61 (2011) paper.
  - The displayed inequality is [Ja, Conjecture 5.3] (with "ϕ supported in S" and the factor κ_d e^{κ_d(|S||Σ|)^{1/d}}). ✓
  - The statement that it would imply Nazarov-type bounds in every dimension matches [Ja, Conjecture 5.4] and the derivation that follows it. ✓
  - The note that the original formulation is false matches [Ja, p. 72]. ✓
  - The one-dimensional computation is correct: |φ|* ∈ L²(S*) and ∫_{ℝ∖Σ*}|FT(|φ|*)|² ≥ (1−λ₀(c))‖φ‖², which gives C′ ≤ κ₁e^{κ₁T}/(1−λ₀) − 1 ≤ κ₁e^{κ₁T}(1+e^{πT}). ✓
- **Question 5.3** follows correctly from Lemma 2.1 and Proposition 1.1. ✓

---

## 2. Numerical tests

**Method.** I used a Nyström discretization of P_E P_Σ̂ P_E on L²(E), for E and Σ finite unions of intervals. On each component of E I placed Gauss–Legendre nodes, at least 1.6·(2π·max_{λ∈Σ}|λ|·length + 40) of them, with kernel K_Σ(u) = Σ_{[α,β]⊂Σ} e^{iπ(α+β)u}(β−α)·sinc((β−α)u). I report γ² as the largest eigenvalue. Comparing two resolutions, the values agree to ≤ 1.4·10⁻¹⁴. For two intervals I used an independent mpmath computation at 60 digits with n = 48 and n = 64 nodes, which agree to all printed digits. The values λ₀(1) = 0.5725818, λ₀(2) = 0.8805599 and λ₀(4) = 0.99588549 agree with the classical tabulated values.

### 2.1 Two intervals (Proposition 1.1)

| c | T = 2c/π | 1 − λ₀(c) | ratio to 4√π c^{1/2}e^{−2c} | C′/e^{πT} | C/(2e^{πT}+3/2) | (1−λ₀)/(10c e^{−2c}) | (1+C′)/(e^{πT}/(5πT)) |
|---|---|---|---|---|---|---|---|
| 1 | 0.6366 | 4.27418e−1 | 0.4455 | 0.181 | 0.252 | 0.316 | 3.17 |
| 2 | 1.2732 | 1.19440e−1 | 0.6504 | 0.135 | 0.147 | 0.326 | 3.07 |
| 3 | 1.9099 | 2.41714e−2 | 0.7941 | 0.100 | 0.102 | 0.325 | 3.08 |
| 5 | 3.1831 | 6.47595e−4 | 0.8998 | 0.070 | 0.070 | 0.285 | 3.51 |
| 8 | 5.0930 | 2.12500e−6 | 0.9417 | 0.053 | 0.053 | 0.236 | 4.24 |
| 12 | 7.6394 | 8.92009e−10 | 0.9621 | 0.042 | 0.042 | 0.197 | 5.08 |
| 20 | 12.732 | 1.31688e−16 | 0.9776 | 0.032 | 0.032 | 0.155 | 6.45 |

The upper bounds (1.3) hold with a wide margin: C′/e^{πT} ≤ 0.182 over c ∈ [0.25, 20]. The lower bound (1.4) holds for c ≥ 2, where the minimum ratio is 3.04, attained at c = 2.5. The Fuchs–Slepian ratio tends to 1, roughly like 1 − 0.44/c. The intermediate bounds In ≥ … and Out ≤ … hold at c = 2, 3, 5, 8. The Gaussian lower bound of Remark 3.1 gives log(bound)/T = 1.787, 1.665, 1.624 at T = 4, 16, 36, approaching π/2.

### 2.2 Theorem 1.2 with one non-interval set (E = [−½,½], |Σ| = T, unless stated otherwise)

Theorem bound means min over δ of δ⁻¹cosh²(π(1+δ)T/2).

| T | C′(interval, interval) | C′ range over 6 non-interval Σ\* | C′ for E = 3 intervals, Σ interval | Theorem bound for C′ |
|---|---|---|---|---|
| 1 | 3.616 | 0.668 – 3.091 | 0.790 | 5.10e1 |
| 2 | 5.176e1 | 3.78 – 15.5 | 3.01 | 2.29e3 |
| 4 | 1.747e4 | 68.2 – 464 | 32.8 | 2.45e6 |
| 6 | 7.418e6 | 400 – 5.24e4 | 427 | 1.97e9 |

\*The six sets Σ are: two equal intervals with gap 0.05, 0.3, 1 or 3; two intervals of length T/2 placed asymmetrically; and a random union of 6 intervals. At T = 6 the asymmetric pair becomes contiguous, so it is excluded from that row; it reproduces the interval value exactly, which is a built-in consistency check.

Further stress tests:
- **Near-interval Σ** with gaps of 10⁻³ and 10⁻², and an interval with one piece moved to distance 10. At T = 2, 4, 6 every γ² stays below the interval value; for example, at T = 2 they are 0.98020, 0.97264, 0.97518 against 0.98105.
- **Unbounded-type Σ** = ⋃_{k=1}^{14}[4k, 4k+T·2^{−k}]. C′ = 3.68, 57.2, 1.24e3 at T ≈ 2, 4, 6, against interval values 51.7, 1.75e4, 7.41e6 and theorem bounds 2.29e3, 2.45e6, 1.96e9.
- **The C bounds (1.6)** hold for every tested pair, comparing the true C = 1/(1−γ) with the smaller of the two forms in (1.6). Separately, I checked numerically that (1.5) implies (1.6): 2·[(1.5) with δ = η/π]+3/2 ≤ (2π/η+3/2)e^{(π+η)T}, and 2·[(1.5) with δ = 1/(πT)]+3/2 ≤ 2eπT·e^{πT}+3/2, at T = 0.1, 1, 5, 20 and η = 0.01, 0.5, 2.
- **Exploratory, outside Theorem 1.2: both sets non-intervals** (4 cases). γ² is always below the two-interval value, which is consistent with a positive answer to Question 5.3.

In every case C′ never exceeds the two-interval value, which is consistent with [AS]. The two-interval value is itself 14 to 265 times below the Theorem 1.2 bound for T = 1 to 6. That ratio grows like T^{3/2}, as Remark 4.7 predicts.

### 2.3 Individual proof steps

- **Hilbert-transform step of the upper bound**, ∫_{−b}^{b}|G|² ≤ ∫_{|t|>b}|F|². At T = 1, 2, 4, 6 the ratio is 0.34–0.37 for the prolate extremal and at most 0.15 over 200 random f.
- **Lemma 4.3.** I took 300 random polynomial f on [−½,½], each normalized to sup|F| = 1.5, 4 and 30 (900 cases), with U = {|F| > 1}. The maximum of sup|F|/cosh(πa|U|) is 0.815. For the extremal family Ψ of Remark 4.4 the ratio is 0.972, 0.940, 0.883 at ε = 0.01 for r = 0.5, 1, 2. This tends to 1 as ε → 0, with deficit ≈ e^{−2πεr}, which confirms optimality.
- **Nazarov's w:** min over α of (2/α)log(16e/(π(1−α))) = 10.58907, attained at α ≈ 0.811, so w < 10.6. ✓

---

## 3. Novelty (does the note overclaim?)

On the whole, no. The note is careful, apart from revision 1.

- **Classical prolate asymptotics (Fuchs 1964, Slepian 1965).** The note explicitly says "Proposition 1.1 is not new" and derives the asymptotics from 1 − λ₀ ∼ 4√π c^{1/2}e^{−2c}. ✓ The explicit non-asymptotic inequalities (1.3) and (1.4) are presented as elementary, which is fair.
- **Reznikov 2010.** Theorem 2.1 gives exactly the two-interval sampling constant, with asymptotics (5) and (8). The note credits it, and its conversion between the two normalizations is correct. Reznikov's other results (Lemma 2.2, Theorems 2.3–2.5) concern periodic sets S and do not anticipate Theorem 1.2. ✓
- **Kulikov, arXiv:2603.07407.** Remark 6.2 says that the truncated-Gaussian test function gives e^{−(π/2)c}, "twice worse than the estimate of Fuchs which gives e^{−πc}". The note's paraphrase is accurate. ✓
- **Jaming 2007** (J. Approx. Theory 149, 30–41; arXiv math/0612367, which has a single version). It proves Nazarov-type bounds in ℝ^d with the factor e^{C min(|S||Σ|, |S|^{1/d}w(Σ), w(S)|Σ|^{1/d})}. It mentions only that balls with a Gaussian are "thought to be" the optimal *form* e^{C(|S||Σ|)^{1/d}}, and its "essentially sharp" example concerns the mean-width factor. It says nothing about the constant π versus π/2 or about intervals, so nothing in the note is anticipated there. The note does not cite it; it could, for Remark 5.2 (revision 8b). **Jaming 2011 (AIF)** is cited correctly.
- **Theorem 1.2.** I searched the web and arXiv, and read [TY], [Re], [Na], Hartmann–Jaming–Kellay (arXiv:1707.07880, sampling constants in model spaces) and Eichinger–Yuditskii (arXiv:2007.01607, pointwise Remez). I found no prior statement of Theorem 1.2. I also found no prior statement of the entire-function form of the sharp Remez inequality in Remark 4.4; [TY] does not state it, and earlier entire-function Remez bounds (Ganzburg, Erdélyi) are not sharp. The note's hedging ("we have not found", "we make no claim of novelty") is appropriate. The one calibration issue is that [AS], if correct, gives a stronger result; this is disclosed, but only in Remark 4.7 (revision 1).

## 4. Nazarov's conjecture: the quotation

I checked the source, F. L. Nazarov, Algebra i Analiz 5:4 (1993), from Math-Net.Ru. The remark immediately follows the proof of Theorem 2.2 (§2.2) and runs across pp. 27–28, ending on p. 28. Theorem 2.2 itself gives C ≤ 130e^{66T}. ✓ The Russian reads:

> «Разумеется, постоянный множитель в показателе экспоненты оценен очень грубо. Тщательный анализ доказательства позволяет заметить, что на нашем пути можно получить оценку констант C и C′ вида ≤ A_δ e^{(w+δ)μ(E)μ(Σ)}, где δ > 0 — произвольное число, A_δ — постоянная, зависящая лишь от δ, w := inf_{α∈(0,1)}((2/α) log((16e/π)·1/(1−α))) < 10.6, что, однако, все еще далеко от гипотетического неравенства C ≤ A_δ e^{(π/2+δ)μ(E)μ(Σ)} (неулучшаемость последнего следует из примера f = e^{−πx²}, E = Σ = [−a, a], a → +∞).»

I transcribed the text from the scan and checked the formulas, including w, against the rendered page images. Every mathematical element of the paper's quotation matches: the formula for w, the bound 10.6, the conjectured inequality with exponent π/2+δ, and the Gaussian example with E = Σ = [−a,a], a → +∞. The paper's claim that "the Russian original [Na, p. 28] states the same inequality, with the same example" is correct. The literal Russian says "still far from the hypothetical inequality" where the English quotation says "very far from the conjectured inequality", and "an arbitrary number" where it says "an arbitrary small positive number". These are plausible translator's choices, but I could not see the printed translation (revision 6). The note's mathematical reading of the remark is also correct: the parenthetical claim is true (Remark 3.1), and the inequality fails for every δ < π/2 (Proposition 1.1).

## 5. References

I checked all bibliographic data against Crossref, Math-Net.Ru, arXiv, or the bibliographies of other papers.

| Key | Status |
|---|---|
| [AS] Abreu–Speckbacher, *Optimal concentration in the Paley–Wiener space*, arXiv:2607.19192 (2026) | ✓ title and authors; content of Thm 1.1 as described |
| [AB] J. Funct. Anal. 24 (1977), no. 3, 258–267 | ✓ |
| [Be] J. Math. Anal. Appl. 106 (1985), no. 1, 180–183 | ✓ |
| [Fu] J. Math. Anal. Appl. 9 (1964), 317–330 | ✓ (issue no. 3) |
| [Ga] Garnett, Bounded Analytic Functions, rev. 1st ed., GTM 236, 2007 | ✓ (publisher name omitted, consistent with the writing rule) |
| [Ja] Ann. Inst. Fourier 61 (2011), no. 1, 53–77 | ✓ Conjecture 5.3 and the falsity note verified in the published version |
| [Ku] arXiv:2603.07407 (2026) | ✓ title; Remark 6.2 |
| [Na] Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717 | ✓ (English pages agree with the bibliography of Jaming 2007) |
| [Re] C. R. Math. Acad. Sci. Paris 348 (2010), no. 3–4, 141–144 | ✓ |
| [Ru] Rudin, Real and Complex Analysis, 3rd ed., 1987 | ✓ Theorems 19.2 and 19.3 are the two Paley–Wiener theorems used |
| [Sl] J. Math. and Phys. 44 (1965), 99–140 | ✓ |
| [TY] Constr. Approx. 52 (2020), no. 2, 233–246; arXiv:1809.09726 | ✓ (DOI 10.1007/s00365-019-09473-2) |

Missing but recommended: Donoho–Stark 1989 and 1993 (revision 3) and Jaming 2007 (revision 8b). Every `\cite` resolves and every bibliography entry is cited.

## 6. Writing rules

- The only author is "Paata Ivanisvili", in both `\author` and the PDF metadata (`pdfauthor`). Creator and producer metadata are empty. ✓
- Company names appear only in the final acknowledgment line, which reads exactly "This work was done with Grok Bot and Cursor agents." (line 278). I grepped for Cursor, Grok, xAI, OpenAI, Anthropic, Google, Microsoft, Meta, DeepMind, Springer, Elsevier, McGraw, Wiley and AMS. Publisher names are deliberately omitted from [Ga] and [Ru]. ✓

## 7. Compilation

I copied the paper with `cp -r paper/abn-constant /tmp/abn_compile` and ran `latexmk -pdf`. It exited 0 after two passes, with no LaTeX warnings, no undefined references or citations, and no overfull or underfull boxes. The output is 7 pages. The text of the fresh PDF is identical to the committed `main.pdf`; only the binary differs, because of timestamps and IDs. Theorem, remark and equation numbering in this report follows that PDF: Remarks 4.4–4.7 are sharpness, sampling form, second proof and polynomial factor; equations run (1.1)–(1.6), (2.1)–(2.2) and (3.1)–(3.3).

---

### Appendix: core of the discretization used in §2.2

```python
import numpy as np
from numpy.polynomial.legendre import leggauss

def kernel(u, S):          # ∫_S e^{2πiλu} dλ for S a finite union of intervals
    return sum(np.exp(1j*np.pi*(a+b)*u)*(b-a)*np.sinc((b-a)*u) for a, b in S)

def gamma2(E, S, dens=1.6, nmin=60):   # largest eigenvalue of P_E P_Σ^ P_E
    fmax = max(max(abs(a), abs(b)) for a, b in S)
    xs, ws = [], []
    for a, b in E:
        n = int(max(nmin, np.ceil(dens*(2*np.pi*fmax*(b-a) + 40))))
        x, w = leggauss(n)
        xs.append(a + (x+1)*(b-a)/2); ws.append(w*(b-a)/2)
    x, w = np.concatenate(xs), np.concatenate(ws)
    A = np.sqrt(w)[:, None]*kernel(x[:, None]-x[None, :], S)*np.sqrt(w)[None, :]
    return np.linalg.eigvalsh((A + A.conj().T)/2)[-1]
# C' = g/(1-g), C = 1/(1-sqrt(g)) with g = gamma2(E, S)
```

---

## Re-review of revised version

Reviewed: the revised `main.tex` (35,110 bytes, SHA-1 prefix 908168aa7f73) and `REVISIONS.md`. As before, I did not read `AUDIT_paper_1.md` or anything under `targets/`. Line numbers below refer to the revised `main.tex`. Theorem, remark and equation numbers are unchanged from the first report.

### Final verdict: PASS

Every revision I required has been made correctly, and two of my three optional suggestions were adopted. I found no new error. I compared the revised file sentence by sentence with the version I audited, re-derived every new mathematical statement, and checked every new citation against its source. The paper compiles cleanly. The three suggestions at the end are optional polish and do not affect the verdict.

### My revisions, one by one

1. **[AS] next to the novelty claim: done.** Line 95 follows "We have not found Theorem 1.2 in the literature" with a statement that [AS], if correct, implies the stronger result C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2 for the same pairs. It points to Remark 4.7 and says that the proof of Theorem 1.2 is unconditional and does not depend on [AS]. The abstract (line 40) carries the same disclosure. ✓
2. **"Sharp" in Remark 4.7: done.** Lines 256–258 now say that the first inequality in C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2 is an equality for two intervals. They say the second "is sharp only in the exponent", for the correct reason C(I,J) ∼ e^{πT}/(π√(2T)). Question 5.3 (line 276) no longer says "sharp form". I re-checked the deduction. If Σ is an interval, [AS, Theorem 1.1] and translation invariance give γ(E,Σ) ≤ γ(I,J). If E is an interval, the same argument applies to (Σ,−E) by Lemma 2.2(b). Lemma 2.1 and (1.3) then finish it. The new qualifier "C′ ≍ T^{−1/2}e^{πT} for T ≥ 1 by Proposition 1.1 and the continuity of λ₀" is also correct: C′√T·e^{−πT} is continuous and positive on [1,∞) and tends to 1/(2π√2). ✓
3. **Donoho–Stark cited: done.** Remark 4.7 and Question 5.3 now cite [DS1, p. 921] and [DS2]. I checked the 1989 paper itself. Conjecture 1 is on p. 921: W is an interval, T ranges over measurable sets, and the maximum of ‖P_W P_T‖ is attained when T is also an interval. The same page announces the proof for |W||T| ≤ 0.8 in a sequel, and [AS] also credit [DS2] with that case. Donoho and Stark use the paper's normalization: e^{−2πiwt}, ‖P_W P_T‖²_HS = |W||T|, and c = (π/2)|W||T| in their Table 1, whose values λ₀ = 0.57258, 0.88056, 0.99589 match mine. So the threshold 0.8 applies to |E||Σ| without rescaling. Their interval W is a frequency band and corresponds to Σ, and their time set T corresponds to E. The conjecture is therefore exactly γ(E,Σ) ≤ γ(I,Σ), as the paper states. Both bibliography entries are correct. ✓
4. **Theorem 1.4: done.** Remark 4.6 (line 244), Section 5 (line 267) and the introduction (line 95) now cite [Na, Theorem 1.4]. In Nazarov's text, Theorem 1.4 is "the Turán lemma for polynomials on the unit circumference", for p(z) = Σ c_k z^{m_k} with arbitrary integers m₁ < … < m_n. Its constant contains the same 16e/π that appears in w. Theorem I is the version for exponential polynomials on an interval, so "the circle version of [Na, Theorem I]" is accurate. ✓
5. **Attribution of the identity in Lemma 2.1: done** (line 112). Nazarov §2.2 states "C = C′+1+√(C′(C′+1)) ≤ 2C′+3/2" in exactly this form. ✓
6. **Provenance of the quotation: done, differently from my suggestion but acceptably.** Instead of an English page number, lines 63–65 state three things. The quotation is taken from the English TeX file that Nazarov posted on his web page. It was not compared with the printed translation. The English wording is a translation of the Russian original [Na, p. 28], where the inequality is called hypothetical. I checked each claim.
   - The Internet Archive holds `math.msu.edu/~fedja/Published/paper.tex`, with identical snapshots from 2002 onward. It is the AMS-TeX file of this paper.
   - After normalizing macro names (`\dl`, `\Si`, `\al`, `\defeq`), the quotation in lines 59–61 agrees with that file word for word. The only difference is a line break inside the formula for w.
   - Russian p. 28 says "гипотетического неравенства" ("hypothetical inequality") and gives the same Gaussian example.

   This resolves the open point of my first report: the English wording now comes from a source that can be checked. ✓
7. **Remark 5.2 wording: done** (line 272). It now reads "this route gives the exponent π+κ₁", without "and no better". ✓
8. **Optional items.**
   - (a) Adopted in Remark 4.4 (line 222). [TY, §1] quotes Erdélyi's C(n,s) ≤ exp(4ns) for s ≤ π/2 and Ganzburg's C(n,s) ≤ exp(2ns), exactly as the remark states. In Lemma 4.3, n ≈ aP and s = 2π|U|/P → 0, so the restriction s ≤ π/2 is harmless. These bounds replace πa|U| by 8πa|U| and 4πa|U|, which gives the exponents 8π and 4π in Theorem 1.2. ✓
   - (b) Adopted. Remark 5.2 now credits the convex case to [Ja07], and the bibliography entry is correct. ✓
   - (c) Not adopted, which is fine.

### Other changes and new errors

The sentence-level diff contains only the changes listed in `REVISIONS.md`. The proof of Lemma 4.3 changed only by renaming λ₀ to ξ₀, which removes a clash with the eigenvalue λ₀(c), and by adding "Let a > 0". No other proof changed, so my line-by-line checks and numerical tests from the first report still apply. I also checked the remaining new statements:
- the definitions now say "C ∈ [1,∞]" and "C′ ∈ [0,∞]";
- Question 5.3 now says "and hence Conjecture 5.1", which holds because 2e^{πT}+3/2 ≤ A_δe^{(π+δ)T};
- Question 5.3 calls itself "a two-set version of Conjecture 1 of Donoho and Stark".

All are correct. I found no new error.

### Optional polish (not required)

- **Abstract (line 40), "implies the stronger bound C(E,Σ) ≤ 2e^{π|E||Σ|}+3/2".** Taken on its own, this bound beats (1.6) only when |E||Σ| ≥ 1/(eπ) ≈ 0.12. In that range it is below both forms of (1.6) for every η, because e^{x/e} ≥ x. For smaller |E||Σ|, the second form of (1.6), 2eπT·e^{πT}+3/2, is smaller. Line 95 avoids the issue, because the stronger statement there is C(E,Σ) ≤ C(I,J). Either of these would make the abstract exact: "implies C(E,Σ) ≤ C(I,J) ≤ 2e^{π|E||Σ|}+3/2, where I and J are intervals of the same lengths", or "implies the bound C(E,Σ) ≤ 2e^{π|E||Σ|}+3/2, without the subexponential factor".
- **Line 63, "the English TeX file of [Na] that the author posted on his web page".** In a single-author paper, "the author" reads as Ivanisvili, so "that Nazarov posted" is clearer. The address could also be given; it is now reachable only through the Internet Archive.
- **Remark 4.7.** Following [AS], one could add that Baeza–Guasch (arXiv:2307.04558) extended the Donoho–Stark range to |E||Σ| ≤ 1.

### Compilation and writing rules

I copied `main.tex` to a fresh directory, `/tmp/abn_compile_rev`; the paper has no other input files. I ran `latexmk -pdf` there. It exited 0 after three passes with no LaTeX warnings, no undefined references or citations, and no overfull or underfull boxes. The output has 7 pages, and all fonts are embedded. All 15 bibliography entries are cited, and every citation resolves. The text of the fresh PDF is identical to the committed `main.pdf`. The PDF metadata give the author as "Paata Ivanisvili" and leave the creator and producer fields empty. "Paata Ivanisvili" is the only author. Company names appear only in the acknowledgment line, which still reads exactly "This work was done with Grok Bot and Cursor agents." (line 280). ✓
