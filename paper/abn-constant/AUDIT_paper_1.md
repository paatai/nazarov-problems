# Referee audit #1: `paper/abn-constant/main.tex` (and `main.pdf`)

**Paper:** Paata Ivanisvili, *On the exponent in the Amrein–Berthier–Nazarov uncertainty inequality*, 7 pages.
**Auditor:** paper auditor #1. This audit was done independently; `AUDIT_paper_2.md` was not read.

## Verdict: PASS WITH MINOR REVISIONS

I found no mathematical error. I re-derived every statement and proof by hand, and I also checked the key identities and inequalities numerically (§3).

The following are in order:

- credit for the failure of π/2 for intervals,
- the claim about Jaming's conjecture,
- the Nazarov quotation and its location,
- the references,
- the writing rules,
- the compile.

The items below are citation and wording fixes.

### Requested revisions (minor)

1. **Which Turán lemma (Remark 4.6, l. 244; §5, l. 265).**
   - **Problem.** The paper calls `[Na, Theorem I]` "his Turán lemma" and cites it as the tool needed for general Σ. But Nazarov's proof of his Theorem 2.2 invokes **Theorem 1.4**: "Now a special case of the Turan lemma (Theorem 1.4) implies…" (`data/pdf/arch_paper.tex`, l. 2037).
   - **What the two results are.**
     - Theorem 1.4 (l. 1114–1126) is "the Turan lemma for polynomials on the unit circumference". It covers arbitrary integer frequencies m₁<…<mₙ and gives a Wiener-norm bound with the explicit constant 16e/π. That constant is exactly what produces w = inf_α (2/α) log((16e/π)/(1−α)).
     - Theorem I (l. 411–423) is the general version for exponential polynomials with complex frequencies. Its absolute constant A is unspecified, so it cannot produce w.
   - **Fix.**
     - Remark 4.6: cite `[Na, Theorem 1.4]`, optionally adding "(the circle case of [Na, Theorem I])".
     - §5: replace "an estimate of Turán type for exponential sums with arbitrary frequencies [Na, Theorem I]" with "…for trigonometric polynomials with arbitrary integer frequencies [Na, Theorem 1.4]".
2. **Remark 4.7, l. 256: "the sharp bound C(E,Σ) ≤ 2e^{πT}+3/2".**
   - **Problem.** This bound is not sharp. For two intervals, C ∼ e^{πT}/(π√(2T)) (Proposition 1.1); only the exponent is optimal.
   - **Suggested wording.** "…give C(E,Σ) ≤ C(I,Σ) ≤ 2e^{πT}+3/2, i.e. the optimal exponent without the polynomial factor of (1.5), whenever…".
   - The similar phrase in Question 5.3 ("the sharp form C(E,Σ) ≤ C(I,J) ≤ …") is fine, because there the sharp part is the comparison with C(I,J).
3. **Remark 4.7, l. 256: "For two intervals C′ ≍ T^{−1/2}e^{πT}".**
   - **Problem.** This holds only for T bounded below. As T→0, C′ ∼ T. For example, at T = 0.05, C′ ≈ 0.052 while T^{−1/2}e^{πT} ≈ 5.2.
   - **Fix.** Add "for T ≥ 1" (or "as T→∞").

### Optional nits

4. **Lemma 4.3 (l. 197).** State that a > 0. The proof uses P > 1/a; the case a = 0 is trivial.
5. **Notation clash.** λ₀ denotes both the top prolate eigenvalue λ₀(c) (§§1–3, 5) and a point λ₀ ∈ ℝ in the proof of Lemma 4.3 (l. 203, 207, 216). Rename the point, e.g. ξ₀.
6. **The convention C(E,Σ) ∈ [1,∞] (l. 47).** This convention is what makes "C = 1/(1−γ)" (Lemma 2.1) and "C = 1" (proof of Theorem 1.2, l. 226) correct when |E| = |Σ| = 0; the unrestricted infimum would then be 1/2. The text is correct as written, but readers may miss that the bracket carries this convention. Writing "the smallest constant in [1,∞]" would make it explicit.
7. **English page of the quotation.** I verified the quotation verbatim against the English translation source and against the Russian version of record (p. 28); see §6. I could not access the printed *St. Petersburg Math. J.* pages. The paper gives no English page number, which is the safe choice. If one is added, take it from the printed SPMJ.

---

## 1. Compilation, PDF, numbering

- **Compile.** I copied the directory with `cp -r paper/abn-constant /tmp/audit_p1/compile`, deleted the shipped PDF, and ran `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex`.
  - Exit code 0.
  - `main.log` has no LaTeX or package warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
  - The output has 7 pages.
- **Shipped PDF is current.** The `pdftotext` output of the fresh build is identical, after whitespace normalisation, to that of the shipped `main.pdf`.
- **Rendering.** The rendered pages look clean.
- **Numbering in the PDF:**
  - Proposition 1.1 and Theorem 1.2 (the main theorem);
  - Lemmas 2.1–2.3;
  - Remark 3.1;
  - Theorem 4.1 (Tikhonov–Yuditskii, "TY" below), Lemmas 4.2–4.3, Remarks 4.4–4.7;
  - Conjecture 5.1, Remark 5.2, Question 5.3;
  - equations (1.1)–(3.3).

  All cross-references resolve.

## 2. Mathematics, line by line

### 2.1 Set-up (§1)

- **Normalisation.** f̂(λ) = ∫ f e^{−2πiλx} is unitary on L²(ℝ).
- **Definitions (1.1), (1.2).** C ≥ 1 automatically whenever |E| > 0 or |Σ| > 0: test with f ∈ L²(E) or f ∈ PW_Σ. See nit 6 for the case where both are null.
- **History.**
  - Amrein–Berthier give C < ∞ and Benedicks gives uniqueness; both are correctly attributed.
  - "C ≤ 130e^{66T} [Na, Theorem 2.2]" is correct. It is in the draft at l. 1970–1974 and on printed p. 26 of the Russian original.

### 2.2 Lemma 2.1 (two-projection / angle formulas)

- **C′ = γ²/(1−γ²).** For f ∈ L²(E), the ratio is t/(1−t) with t = ‖P_Σ̂ f‖²/‖f‖². This is increasing in t, and sup t = γ².
- **C = 1/(1−γ).** This is Nazarov's formula. The draft (l. 1882–1938) writes "C′ = ctg²α, C = 1/(2 sin²(α/2)) = 1/(1−cos α)", exactly as the paper reports.
  - Upper bound: sin²β + sin²γ ≥ 2 sin²(α/2).
  - Lower bound: test with f = (g+h)/2.
- **C = 1 + C′ + √(C′(1+C′)).** Substitute γ = √(C′/(1+C′)) into (1+γ)/(1−γ²). Together with √(x(1+x)) ≤ x + ½ this gives 1 + C′ ≤ C ≤ 2C′ + 3/2.
- **Sampling form.** For g ∈ PW_Σ, ∫_{ℝ∖E}|g|² = ‖g‖² − ‖P_E g‖² ≥ (1−γ²)‖g‖², and this is sharp.

### 2.3 Lemma 2.2, Lemma 2.3 and (2.2)

- **Lemma 2.2(a).** Translation, modulation and the L²-dilation s^{−1/2}f(·/s) are unitary and map the subspaces as stated.
- **Lemma 2.2(b).** 𝓕(L²(E)) = PW_{−E}, because \hat{\hat f}(x) = f(−x), and 𝓕(PW_Σ) = L²(Σ). Conjugating by 𝓕 gives γ(E,Σ) = γ(Σ,−E).
  - Numerically, γ(E,Σ) = γ(Σ,−E) to 1e−15 for an E with 3 components and a Σ with 2 components.
- **Lemma 2.3.** On L²(E), the kernel of P_Σ̂ is sin 2πb(x−y)/(π(x−y)). The unitary map f ↦ a^{1/2}f(a·) carries it to sin c(s−t)/(π(s−t)) with c = 2πab = (π/2)|E||Σ|.
  - Numerically, a direct Nyström discretisation of γ²([−a,a],[−b,b]) equals λ₀(2πab) to 1e−15 for four pairs (a,b).
- **(2.2)** follows.

### 2.4 Proposition 1.1

**Asymptotics.**

- From (2.2): C ∼ 2/(1−λ₀) and C′ ∼ 1/(1−λ₀).
- With c = πT/2, the Fuchs–Slepian formula 1−λ₀ ∼ 4√π c^{1/2} e^{−2c} becomes 2π√(2T) e^{−πT}.
- Hence C ∼ e^{πT}/(π√(2T)) and C′ ∼ e^{πT}/(2π√(2T)).

**Translation to Reznikov's notation.**

- Reznikov uses f̂ = (2π)^{−1/2}∫ f e^{iξt} with spectrum in [−σ,σ]. In Nazarov's normalisation this is the band [−σ/2π, σ/2π]. So T = 2R·σ/π, i.e. πT = 2Rσ.
- His C(R,σ) is the sampling constant, which equals 1 + C′ by the last part of Lemma 2.1.
- His Theorem 2.1, eq. (8), C(R,σ) = e^{2Rσ}/(4√(πRσ))·(1+O(1/(Rσ))), becomes e^{πT}/(2π√(2T)). This agrees with the Fuchs route.

**Upper bound (Hardy-space argument).** Every step checks.

- **Branch.** On Ω = ℂ∖((−∞,−b]∪[b,∞)), b² − z² never lies in (−∞,0], so the branch r = √(b²−z²) with Re r > 0 is holomorphic.
- **(3.1).** We have p² − q² = b² − x² + y² and pq = −xy. If p ≤ |y|, then |q| ≥ |x|, so p² − q² ≤ y² − x², a contradiction.
- **Laplace representations.** Both representations of F e^{±iσz} are correct (substitute s = a − x and s = x + a). [Ru, Theorem 19.2] is the H² Paley–Wiener theorem.
- **G is in H² on both sides.** On ℂ_±, |e^{−σ(r±iz)}| = e^{−σ(Re r ∓ Im z)} < 1. Hence G ∈ H²(ℂ₊) ∩ H²(ℂ₋).
- **Boundary values.** On (−b,b), g_± = F e^{−σ√(b²−t²)}. For |t| > b, |g_±| = |F|.
- **Cauchy formulas** ([Ga, Ch. II]).
  - In ℂ₊: the Cauchy integral of g₊ reproduces G, and that of g₋ gives 0.
  - In ℂ₋: the Cauchy integral of g₊ gives 0, and that of g₋ gives −G.
  - So the Cauchy integral of φ = g₊ − g₋ reproduces G on ℂ∖ℝ.
- **Continuation across (−b,b).** Since φ = 0 on (−b,b), the Cauchy integral continues holomorphically across that interval, and there G = (i/2)Hφ. The sign checks: −1/(2i) = i/2.
- **Estimate.** H is unitary, so ∫_{−b}^{b}|G|² ≤ ¼‖φ‖² ≤ ∫_{|t|>b}|F|². Also |F| ≤ e^{σb}|G| on (−b,b), and 2σb = 4πab = πT. This gives C′ ≤ e^{πT}, and then C ≤ 2C′ + 3/2 by (2.1).

**Lower bound (Kaiser–Bessel window).**

- **(3.2)** is the Rayleigh-quotient bound, written on the Fourier side.
- **(3.3)** via the sphere S².
  - On ℝ³, Φ(ζ) = 4π S(ζ·ζ); by analytic continuation this holds on ℂ³.
  - Archimedes: dσ = dt dθ.
  - With ζ = (c, 0, −iξ) one gets ζ·ζ = c² − ξ² and Φ = 2π𝒢.
  - Numerically, 𝒢(ξ) = 2S(c²−ξ²) to 1e−15 at c = 3 for five values of ξ on both sides of c.
- **In/Out.** Both changes of variables are correct.
- **Out ≤ 8(log c + 3/2)/c.** Splitting at 1 and at c gives 1/(2c) + (log c)/c + 1/c.
- **Lower bound on In.**
  - On [c/2, c]: sinh w ≥ ½ e^w (1−e^{−c}), 1/w ≥ 1/c, and c² − w² ≤ 2c(c−w).
  - ∫₀^{c/2} e^{−2s} s^{−1/2} ds = √(π/2)·erf(√c).
  - Combining gives the stated √π (1−e^{−c})² erf(√c) e^{2c}/c^{3/2}.
- **Final ratio.** The algebra is correct. The three numerical facts hold:
  - d/dc[(log c + 3/2)c^{−1/2}] = c^{−3/2}(¼ − ½ log c) < 0 for c > e^{1/2}, and the value at c = 2 is 1.55079 < 1.56;
  - (1−e^{−2})² erf(√2) = 0.71363 > 0.71;
  - (8/√π)(1.56/0.71) = 9.9170 < 9.92.
- **Bookkeeping.** 2c = πT and 10c = 5πT, and T ≥ 4/π ⇔ c ≥ 2.

### 2.5 Remark 3.1 (Nazarov's example)

- **Gaussian bound.**
  - ‖e^{−πx²}‖² = 2^{−1/2}, and the two tails sum to √2·erfc(√(2π)a).
  - Hence C ≥ 1/(2 erfc(√(2π)a)) = e^{(π/2+o(1))T}, where T = 4a².
  - Numerically, T^{−1} log of this bound is 1.787, 1.665, 1.624 and 1.605 at T = 4, 16, 36 and 64, decreasing towards π/2.
- **Extremal function f = ψ + P_Σ̂ψ/γ.**
  - ‖f‖² = 2 + 2γ.
  - ∫_{E^c}|f|² = 1 − γ², because P_E P_Σ̂ ψ = γ²ψ.
  - ∫_{Σ^c}|f̂|² = 1 − γ².
  - The ratio is 1/(1−γ), as stated.

### 2.6 Section 4 (one interval)

**Theorem 4.1 against TY.** I compared it with the arXiv v2 TeX source of arXiv:1809.09726.

- **TY Theorem 1.1** (their eq. (1.4), Erdélyi's conjecture) states:
  - hypothesis: Q ∈ 𝔑ₙ and |{x ∈ [0,2π) : |Q(x)| ≤ 1}| ≥ 2π − s;
  - conclusion: max|Q| ≤ 𝔗_{2n}(sec(s/4));
  - equality holds iff Q = e^{ic₁}𝔗_{2n}(sec(s/4) cos((x−c₀)/2)).

  This matches the paper's Theorem 4.1 exactly, including 0 < s < 2π, complex coefficients and the equality case.
- **TY Theorem 1.2** (eq. (1.5)/(1.6)): if P is an algebraic polynomial of degree n with |P| ≤ 1 on B ⊂ 𝕋 and |B| ≥ 2π − s, then sup_𝕋 |P| ≤ 𝔗ₙ(sec(s/4)). This matches the paper's paraphrase.
- **Deduction.** TY deduce Theorem 1.1 from Theorem 1.2 by applying it to e^{inx}Q, an algebraic polynomial of degree 2n. Saying that this "confirms a conjecture of Erdélyi" is accurate.
- **Publication data.** Crossref gives Constr. Approx. 52(2) (2020), 233–246.

**Lemma 4.2.** arccosh(sec u) = ∫₀^u sec t dt ≤ u sec u.

**Lemma 4.3, step by step.**

- **Preliminary reductions.** Enlarging U by a null set is legitimate. The case |U| = 0 follows from the continuity of F.
- **Fejér smoothing.** τ̂_ε = (sin πελ/(πελ))². The function h is continuous and supported in [−a−ε, a+ε]. Φ = Fκ_ε is in L¹, and inversion holds pointwise.
- **Periodisation error.** For j ≠ 0, |λ + jP| ≥ |j|P/2, and Σ_{j≠0} j^{−2} = π²/3. This gives ϑ_P = 4‖f‖₁/(3ε²P²).
- **G is a trigonometric polynomial.**
  - Unfolding gives c_m = P^{−1}h(−m/P), which vanishes for |m| > N = ⌊(a+ε)P⌋.
  - A continuous function with finitely many nonzero Fourier coefficients equals its finite Fourier sum, so G is a trigonometric polynomial.
  - N ≥ 1 because P > 1/a.
- **TY hypotheses.** s = 2π|U|/P lies in (0, 2π) because P > |U|. |Q| ≤ 1 + ϑ_P outside a set of θ-measure at most s. TY is stated on [0,2π); periodicity handles [−π,π).
- **Applying Lemma 4.2.** Take u = s/4 < π/2; then 2N·u ≤ π(a+ε)|U|.
- **Limits.** Let P→∞ (so ϑ_P→0 and sec→1), then ε→0 (so κ_ε(λ₀)→1). This gives sup|f̂| ≤ cosh(πa|U|).

**Remark 4.4 (sharpness).**

- Ψ is entire.
- Growth bound: |cos(σ′w)| ≤ e^{σ′|w|}, |√(z²−r²)| ≤ |z| + r and |κ_ε(z)| ≤ e^{2πε|z|}. Together these give the stated bound.
- Ψ ∈ L²(ℝ), |Ψ| ≤ 1 outside (−r,r), and Ψ(0) = cosh(2π(a−ε)r).
- [Ru, Theorem 19.3] with type 2πa gives support in [−a,a] in this normalisation.
- In the entire-function form, cos(σ√(z²−r²)) gives equality.
- The equivalence with Lemma 4.3 via κ_ε is standard.
- Novelty is explicitly disclaimed.

**Proof of Theorem 1.2.**

- **Degenerate case.** Correct; see nit 6.
- **Setting up the Remez step.**
  - τ > 0 by analyticity.
  - The Chebyshev set A has |A| ≤ δ|Σ|, so |U| ≤ (1+δ)|Σ|.
  - |F|² ≤ λ_* everywhere outside U.
- **Applying Lemma 4.3.** Apply it to f/√λ_*, which is in L¹ because E is bounded. Since 2a = |E|, πa|U| ≤ (π/2)(1+δ)T.
- **Conclusion (1.5).** ∫_Σ|F|² ≤ |Σ| sup|F|² = (τ/δ) cosh²(…), which is (1.5).
- **Case Σ an interval.** This follows from Lemma 2.2(b), which transfers C′; (1.5) is a statement about C′.
- **Constants.**
  - δ = η/π gives C′ ≤ (π/η)e^{(π+η)T}.
  - δ = 1/(πT) gives C′ ≤ eπT·e^{πT}.
  - Then C ≤ 2C′ + 3/2, and (2π/η)e^{…} + 3/2 ≤ (2π/η + 3/2)e^{…}.
- **Sharpness of the exponent.** This follows from (1.4).

**Remark 4.5.** Correct: 1 + C′ is the sampling constant.

**Remark 4.6 (second proof, a sketch).** I re-derived the displayed bound.

- **Periodised function g.**
  - ĝ_m = (εv)^{1/2} f̂(mεv).
  - g vanishes on a set of measure at least 1 − (1+δ)ρ.
  - {m : mεv ∈ Σ} is a block of at most T/ρ + 1 consecutive integers containing 0.
- **Lattice averaging** with v uniform on (1, 1+δ). My computation gives 𝔼‖q‖² ≤ (1+δ)(1+2δ)δ^{−1}∫_{ℝ∖Σ}|f̂|². The paper's extra factor 2 is a safe over-estimate.
- **Chebyshev step.** The good set has measure at least 1 − β.
- **Remez step.** TY Theorem 1.2 plus Lemma 4.2, with n ≤ T/ρ and u = πβ/2, give the exponent π(1+2δ)sec(πβ/2)T.
- **Integration over Σ.** |f̂(0)|² ≤ ε^{−1} sup|p|². Integrating over y ∈ Σ produces the factor |E||Σ| = T.
- **The bound on C′ is correct.** With δ ≍ η and ρ ≍ η^{1/2} one gets A_η ≍ η^{−4}: η^{−2}·η^{−1} from the prefactor, and one more η^{−1} from absorbing T.
- **Only issue.** The citation of Nazarov's Turán lemma (revision 1).

**Remark 4.7.** The Abreu–Speckbacher ("AS" below) statement is reported accurately (§7). The deduction through Lemma 2.2(b) and (1.3) is correct. Only the wording needs fixing (revisions 2 and 3).

### 2.7 Section 5

- **Conjecture 5.1** is consistent with Proposition 1.1 and Theorem 1.2. "We do not know … unions of two intervals" and "not aware of an exponent better than w < 10.6" are suitably hedged.
- **Remark 5.2.**
  - Jaming's conjecture is stated accurately (§5 below).
  - The derivation is correct:
    - |φ|* ∈ L²(S*);
    - ∫_{ℝ∖Σ*}|\widehat{|φ|*}|² ≥ (1−λ₀(c))‖φ‖², by the definition of γ and Lemma 2.3;
    - hence C′ ≤ κ₁e^{κ₁T}/(1−λ₀) − 1 ≤ κ₁e^{κ₁T}(1+e^{πT}).
  - "Exponent π + κ₁ and no better" correctly describes what this route can give.
  - Replacing κ₁e^{κ₁T} by A_δ e^{δT} would indeed give Conjecture 5.1.
- **Question 5.3.**
  - A positive answer gives C(E,Σ) ≤ C(I,J), because C = 1/(1−γ) is increasing in γ.
  - No prior source covers two arbitrary sets:
    - Donoho–Stark Conjecture 1 fixes W to be an interval (restated in Baeza-Guasch, arXiv:2307.04558);
    - AS also treat only the case where one set is an interval.
  - Posing it as a question without attribution is therefore appropriate.

## 3. Independent numerics

**Method.** mpmath at 60 digits; Nyström discretisation with 44 Gauss–Legendre nodes on [0,1] after the even-mode reduction. Agreement with 32 nodes is at least 14 digits.

| T | 1−λ₀(πT/2) | C′·e^{−πT} | C/(2e^{πT}+3/2) | (1+C′)·5πT·e^{−πT} | C·π√(2T)·e^{−πT} |
|---|---|---|---|---|---|
| 0.05 | 0.95003 | 0.0450 | 0.335 | n/a | 1.093 |
| 0.3 | 0.70724 | 0.161 | 0.329 | n/a | 2.066 |
| 1 | 0.21663 | 0.156 | 0.182 | n/a | 1.671 |
| 4/π | 0.11944 | 0.135 | 0.147 | 3.07 | 1.490 |
| 2 | 1.8954e−2 | 0.0967 | 0.0979 | 3.10 | 1.232 |
| 3 | 1.1077e−3 | 0.0728 | 0.0728 | 3.43 | 1.121 |
| 5 | 2.8161e−6 | 0.0535 | 0.0535 | 4.20 | 1.063 |
| 8 | 2.9461e−10 | 0.0413 | 0.0413 | 5.19 | 1.037 |
| 12 | 1.2745e−15 | 0.0333 | 0.0333 | 6.27 | 1.024 |

**How to read the table.**

- The 3rd and 4th columns are at most 1, which confirms (1.3).
- The 5th column is at least 1 for T ≥ 4/π, which confirms (1.4).
- The last column tends to 1, which confirms the asymptotics. The analogous ratio for C′ is also 1.024 at T = 12.

**Further checks.**

- **Kaiser–Bessel Rayleigh bound against 10c·e^{−2c}.**

  | c | Kaiser–Bessel bound | 10c·e^{−2c} | true 1−λ₀ |
  |---|---|---|---|
  | 2 | 0.121 | 0.366 | 0.1194 |
  | 3 | 0.0255 | 0.0744 | 0.0242 |
  | 6 | 1.20e−4 | 3.69e−4 | 9.81e−5 |
  | 12 | 1.28e−9 | 4.53e−9 | 8.92e−10 |

- **Theorem 1.2 on random configurations.**
  - Set-up: 40 configurations with E = [−a,a] and Σ a union of 1–3 random intervals, each also run in the dual orientation (time set a union, band an interval).
  - Bounds tested: (1.5) with the best δ, (1.6) with η = ½, and the second bound in (1.6).
  - Result: the largest ratio of actual value to bound is 0.245. There are no violations.
- **Nazarov's w.** min_α (2/α) log(16e/(π(1−α))) = 10.5891 < 10.6.

Scripts: `/tmp/audit_p1/check_intervals.py` and `/tmp/audit_p1/check_misc.py` (outside the repository).

## 4. Credit and novelty

**The failure of π/2 for intervals is explicitly not claimed as new.**

- **Abstract.** It "follows from the classical asymptotics of the first prolate spheroidal eigenvalue and is essentially contained in a paper of Reznikov."
- **§1.** "Proposition 1.1 is not new, and we include it only to make the record precise." The paper credits:
  - Fuchs [Fu] and Slepian [Sl] for 1−λ₀ ∼ 4√π c^{1/2}e^{−2c};
  - Reznikov [Re, Theorem 2.1] for the asymptotics of the sharp sampling constant;
  - Kulikov [Ku, Remark 6.2] for the observation that a truncated-Gaussian test function gives only half the exponent.
- **Each attribution checks out against its source.**
  - Fuchs's formula appears as eq. (2.9), "Fuchs asymptotic formula", in Bonami–Jaming–Karoui.
  - Reznikov's (8): see §2.4.
  - Kulikov's Remark 6.2 reads: "e^{−πTW/2} corresponds to e^{−πc/2}, which is twice worse than the estimate of Fuchs which gives e^{−πc}."
  - Kulikov does not mention Nazarov's conjecture, so the one-sentence credit to him is proportionate.

**The new results are presented modestly.**

- **Theorem 1.2.** "We have not found Theorem 1.2 in the literature. However, once [TY] is available it is a short consequence, and we present it as such."
- **Limiting form of TY (Remark 4.4).** "we make no claim of novelty for it."
- **AS preprint.** It is described as a "recent unrefereed preprint" that "announces" its result, and the paper states that its own proof does not use it.

The only claimed contributions are the one-interval theorem, (1.5)/(1.6), and the observation that the corrected exponent is π. Both are fairly described.

## 5. Jaming's conjecture

The paper's claim is accurate.

- **Published version: [Ja] = Ann. Inst. Fourier 61 (2011), no. 1, 53–77, Conjecture 5.3 (p. 71).**
  - **Text of the conjecture:** "there exists a constant κ_d such that, for every set S, Σ ⊂ ℝ^d of finite positive measure and every φ ∈ L²(ℝ^d) with support in S, ∫_{ℝ^d∖Σ*}|\widehat{|φ|*}|² ≤ κ_d e^{κ_d(|S||Σ|)^{1/d}} ∫_{ℝ^d∖Σ}|φ̂|²."
  - **Match.** Remark 5.2 matches this, including the support hypothesis and the extra factor, which for d = 1 is κ₁e^{κ₁T}.
  - **Consequences.** Jaming shows that Conjecture 5.3 implies Conjecture 5.4, i.e. Nazarov-type bounds in every dimension.
  - **Correction note (pp. 72–73):** "Our original statement of Conjecture 5.3 was without the extra assumption of φ being of support of finite measure and the extra e^{κ_d(|S||Σ|)^{1/d}} term. This fact is obviously false." He credits Aline Bonami for pointing this out.
- **arXiv version: 0809.0604v1, "Conjecture 1".**
  - **Text:** "for every set Σ ⊂ ℝ^d of finite positive measure and every φ ∈ L²(ℝ^d)", with a bare constant κ_d.
  - **Match.** This is exactly the "earlier formulation without the support assumption and without the exponential factor" that the paper says is false "as noted in [Ja]."
  - *Optional addition.* The arXiv text already remarks that it is enough to treat φ supported in S and that one can allow κ_d = Ce^{C(|S||Σ|)^{1/d}}.
- **"Jaming 2007 (J. Approx. Theory)".**
  - This paper, *Nazarov's uncertainty principles in higher dimension* (arXiv:math/0612367), contains no rearrangement conjecture.
  - It proves the Nazarov-type bound when one set is convex. It is reference [13] of [Ja] and is used in the proof that 5.3 implies 5.4.
  - So the paper cites the right Jaming paper (AIF 2011) for the conjecture.
  - *Optional.* Also cite Jaming 2007 next to "He showed that this would imply bounds of Nazarov type … in every dimension", since that implication relies on it.

## 6. Nazarov's quotation and its location

- **Wording.** The quotation (l. 59–61) matches `data/pdf/arch_paper.tex` l. 2065–2078 verbatim. The macros `\dl`, `\Si`, `\al` and `\defeq` render as δ, Σ, α and "=" with "def" above it.
  - That file is the TeX source of the English (AMS) translation; it uses the TMM macros.
- **Location.** "the remark that follows the proof of [Na, Theorem 2.2] (Chapter 2, §2.2)" is correct. Theorem 2.2 is at l. 1970, its proof ends at l. 2063, and the remark follows immediately.
- **Russian version of record** (Algebra i Analiz 5:4 (1993); a scan of the published issue).
  - Theorem 2.2, with 130e^{66μ(E)μ(Σ)}, is on printed p. 26.
  - The remark is on printed p. 28. It contains the conjectured C ≤ A_δ e^{(π/2+δ)μ(E)μ(Σ)} and the example f = e^{−πx²}, E = Σ = [−a,a]. A rendered image of the page confirms that the exponent is π/2.
  - So "[Na, p. 28]" is correct.
- **St. Petersburg Math. J. 5:4 (1994), 663–717.** zbMATH and Math-Net.Ru both confirm these bibliographic data. I could not access the printed English pages, so I could not verify an English page number; the paper rightly gives none (nit 7).
- **Claims about the remark.**
  - "The parenthetical claim is correct" is verified (Remark 3.1).
  - "The conjectured inequality itself is false" is verified (Proposition 1.1).

## 7. References

All exist, their metadata are correct, and each supports the use made of it.

| Key | As cited | Verification | Supports the claim |
|---|---|---|---|
| AS | Abreu–Speckbacher, arXiv:2607.19192 (2026) | arXiv abstract page; title matches | Yes. Theorem 1.1: ‖P_Ω M_E‖ ≤ ‖P_Ω M_I‖ for an interval Ω and \|I\| = \|E\|. The authors say it "confirms the interval extremal conjecture formulated by Donoho and Stark in 1989 [6, Conjecture 1]". |
| AB | J. Funct. Anal. 24 (1977), no. 3, 258–267 | Crossref, DOI 10.1016/0022-1236(77)90056-8 | Yes (C < ∞ for sets of finite measure) |
| Be | J. Math. Anal. Appl. 106 (1985), no. 1, 180–183 | Crossref, DOI 10.1016/0022-247X(85)90140-4 | Yes (uniqueness) |
| Fu | J. Math. Anal. Appl. 9 (1964), 317–330 | Crossref, DOI 10.1016/0022-247X(64)90017-4 (issue 3) | Yes. The asymptotic formula is as quoted in the literature, e.g. Bonami–Jaming–Karoui (2.9). |
| Ga | Garnett, *Bounded Analytic Functions*, GTM 236 (2007) | Standard | Yes. Ch. II: H^p on the half-plane and the Cauchy representation. |
| Ja | Ann. Inst. Fourier 61 (2011), no. 1, 53–77 | Crossref, DOI 10.5802/aif.2597; published PDF | Yes (Conjecture 5.3 on p. 71; correction note on pp. 72–73) |
| Ku | Kulikov, arXiv:2603.07407 (2026) | arXiv abstract page; title matches | Yes (Remark 6.2, quoted above) |
| Na | Algebra i Analiz 5 (1993), no. 4, 3–66; St. Petersburg Math. J. 5 (1994), no. 4, 663–717 | zbMATH; Math-Net.Ru; Russian scan | Yes (Theorem 2.2; the remark on p. 28). See note on the title below. |
| Re | C. R. Math. Acad. Sci. Paris 348 (2010), no. 3–4, 141–144 | Crossref, DOI 10.1016/j.crma.2009.10.029 | Yes (Theorem 2.1, eq. (8)) |
| Ru | Rudin, *Real and Complex Analysis*, 3rd ed. (1987) | Standard | Yes. Theorem 19.2 is the H² Paley–Wiener theorem; Theorem 19.3 is the Paley–Wiener theorem for entire functions. |
| Sl | J. Math. and Phys. 44 (1965), 99–140 | Crossref, DOI 10.1002/sapm196544199 | Yes |
| TY | Constr. Approx. 52 (2020), no. 2, 233–246; arXiv:1809.09726 | Crossref, DOI 10.1007/s00365-019-09473-2; arXiv source | Yes (Theorems 1.1 and 1.2, §2.6) |

Note on the [Na] title. The paper's wording, "Local estimates **for** exponential polynomials … of the uncertainty principle type", is the Math-Net.Ru English title and is how Jaming and TY cite the paper. zbMATH and the translation's TeX source use "Local estimates **of** exponential polynomials…". Either is acceptable.

## 8. Writing rules

- **Author.** `\author{Paata Ivanisvili}` is the only author.
- **PDF metadata.**
  - Author: "Paata Ivanisvili"; Creator and Producer are empty; there is no XMP stream.
  - The only other metadata is the standard `/PTEX.Fullbanner` (pdfTeX, TeX Live 2023/Debian), which names no company.
- **Company names.** I searched `main.tex` and the PDF text for company and product names. The only hits are in the acknowledgment line, "This work was done with Grok Bot and Cursor agents.", which is exactly the required sentence.
- **Publishers.** The bibliography names only journals. The book entries give "New York" and omit the publisher.

## 9. Bottom line

The note is mathematically correct and its credit is honest. Classical prolate asymptotics, Reznikov and Kulikov are credited for the interval counterexample to the π/2 conjecture. The main theorem is presented as a short consequence of Tikhonov–Yuditskii. Jaming's conjecture is reported accurately, and Nazarov's remark is quoted verbatim at the correct location. The paper is ready after the three small edits in revisions 1–3; the nits are optional.

---

# Re-review of revised version

## Final verdict: PASS

All three of my required revisions have been made correctly, and I found no new error. One optional wording nit is listed at the end.

**What I re-read.** I diffed the revised `main.tex` sentence by sentence against the version I first audited. Every change matches `REVISIONS.md`, and there are no unlisted edits. I checked each changed passage against its source.

## My three required revisions

1. **Turán lemma citation: fixed.**
   - Remark 4.6 (l. 244) now cites "his Turán lemma for polynomials on the unit circle [Na, Theorem 1.4], the circle version of [Na, Theorem I]".
   - §5 (l. 267) now cites "trigonometric polynomials with arbitrary integer frequencies [Na, Theorem 1.4]".
   - The introduction (l. 95) is made consistent.
   - All three agree with the draft (l. 1114–1126, and l. 2037: "a special case of the Turan lemma (Theorem 1.4)"). "Circle version" is fair: the draft introduces Theorem 1.4 by "Substituting z = e^{2πit}".
2. **"Sharp bound" in Remark 4.7: fixed.**
   - The remark now displays C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2, with I and J intervals of the same lengths. It says the first inequality is an equality for intervals, and the second is sharp only in the exponent, because C(I,J) ∼ e^{πT}/(π√(2T)).
   - The deduction is correct.
     - If Σ is an interval: Abreu–Speckbacher give γ(E,Σ) ≤ γ(I,Σ). Then C = 1/(1−γ) is increasing in γ (Lemma 2.1), and Lemma 2.2(a) lets us replace Σ by any J with |J| = |Σ|.
     - If E is an interval: apply Lemma 2.2(b), γ(E,Σ) = γ(Σ,−E), and then Lemma 2.2(b) again.
     - Then (1.3) bounds C(I,J).
   - "Removes the polynomial factor in (1.6)" is correct.
   - Question 5.3 now reads "C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2, and hence Conjecture 5.1", which is correct.
3. **C′ ≍ T^{−1/2}e^{πT}: fixed.**
   - The remark now says "for T ≥ 1 by Proposition 1.1 and the continuity of λ₀". This is correct.
   - On [1,∞) the ratio C′/(T^{−1/2}e^{πT}) is continuous and positive, and tends to 1/(2π√2) ≈ 0.113.
   - My earlier numerics give values between about 0.115 and 0.156 at T = 1, 4/π, 2, 3, 5, 8 and 12.

## New or changed passages, checked against sources

- **Quotation provenance (l. 63).** "We quote from the English TeX file of [Na] that the author posted on his web page" is accurate.
  - `catalog/papers/P005.md` records the file as Nazarov's `paper.tex` from `users.math.msu.edu/users/fedja/Published/`, his MSU page, via the Wayback Machine.
  - The file itself carries the AMS translation metadata, commented out: `\rcvol{5}`, `\rcvolyear{1993}`, `\rcvolno{4}` for the Russian original and `\cvol{5}`, `\cyear{1994}`, `\cvolno{4}` for the translation, plus the received date 28/DEC/1992. So calling it the English translation of the Russian original is justified.
  - "We could not compare it with the printed translation, so we give no page number there" is honest, and resolves my nit 7.
  - "there called hypothetical" is verified on the scan of Russian p. 28: "…все еще далеко от гипотетического неравенства C ≤ A_δ e^{(π/2+δ)μ(E)μ(Σ)} (неулучшаемость последнего следует из примера f = e^{−πx²}, E = Σ = [−a,a], a → +∞)". The inequality and the example are the same as in the English.
- **The abstract** now paraphrases instead of quoting: "far from the conjectured inequality C ≤ A_δ e^{(π/2+δ)|E||Σ|} for every δ > 0". This is accurate; Nazarov's δ > 0 is arbitrary.
- **Abreu–Speckbacher sentences in the introduction (l. 95) and Remark 4.7.**
  - The introduction says the preprint "if correct, implies a stronger result for the same pairs of sets, namely C(E,Σ) ≤ C(I,J) ≤ 2e^{πT}+3/2". This is correct, and stronger for every T: Theorem 1.2 applies to the pair (I,J), so C(E,Σ) ≤ C(I,J) implies every bound of Theorem 1.2.
  - "Our proof … is unconditional and does not depend on [AS]" is true.
  - "This is Conjecture 1 of Donoho and Stark [DS1, p. 921], who proved it when |E||Σ| ≤ 0.8 [DS2]" is consistent with both Abreu–Speckbacher ("[6, Conjecture 1]", "|Ω||E| ≤ 0.8 [7]") and Baeza-Guasch ("Conjecture 1.1 (Donoho and Stark, Conj. 1)"). Baeza-Guasch uses the same e^{−2πiwt} normalisation, so the threshold 0.8 refers to the same product.
  - The page "p. 921" lies inside the article's range (906–931). I could not see the scan, and no open-access copy exists according to Unpaywall, so I did not verify that page myself.
  - Crossref confirms [DS1]: SIAM J. Appl. Math. 49(3), 906–931 (1989), DOI 10.1137/0149053.
  - Crossref confirms [DS2]: IEEE Trans. Inform. Theory 39(1), 257–260 (1993), DOI 10.1109/18.179370.
- **Remark 4.4, new last sentence.** It is correctly sourced: TY §1 (arXiv source, l. 230–231) says that "Erdélyi proved that C(n,s) ≤ exp(4ns), s ≤ π/2", improved in [ga] to exp(2ns). There C(n,s) is the Remez constant for Q_n ∈ 𝔑_n with |B| = s, the setting of Theorem 4.1.
  - The arithmetic is right: in Lemma 4.3, 4Ns ≤ 8π(a+ε)|U| and 2Ns ≤ 4π(a+ε)|U|.
  - Squaring in the proof of Theorem 1.2 then gives exponents 8π(1+δ)T and 4π(1+δ)T, i.e. 8π and 4π, against π for the sharp constant.
  - The condition s ≤ π/2 holds for large P.
- **Lemma 2.1, "as noted in [Na, §2.2]".** Verified: the draft l. 1966 reads "C = C′+1+√(C′(C′+1)) ≤ 2C′+3/2", just before Theorem 2.2.
- **Remark 5.2.**
  - "using the case where one of the sets is convex, proved in [Ja1]" matches [Ja2], pp. 72–73. There Jaming applies the "particular case of Conjecture 5.4 … proved in [13]" to the ball S*.
  - [Ja1] = J. Approx. Theory 149 (2007), no. 1, 30–41 agrees with reference [13] of [Ja2].
  - "This route gives the exponent π+κ₁" is accurate.
  - The labels render correctly: [Ja1] is the 2007 paper and [Ja2] the 2011 paper.
- **Optional nits adopted.**
  - Lemma 4.3 now assumes a > 0. This is harmless: the proof of Theorem 1.2 uses it only after the degenerate case has been removed, so |E| > 0 and a = |E|/2 > 0.
  - The point λ₀ was renamed ξ₀ at all three occurrences, with no leftovers.
  - The definitions now read "smallest constant C ∈ [1,∞]" and "C′ ∈ [0,∞]".
- **Question 5.3, "a two-set version of Conjecture 1 of Donoho and Stark … in which one of the sets is an interval; that case is announced in [AS]".** This is correct.

## Compilation of a temporary copy

- **Build.** I copied the directory to `/tmp/audit_p1/recompile`, deleted the old auxiliary files and PDF, and ran `latexmk -gg -pdf -interaction=nonstopmode -halt-on-error main.tex`. It exited with code 0.
- **Log.** There are no warnings, no undefined or multiply defined references or citations, and no overfull or underfull boxes.
- **Output.** 7 pages, no "??", and the rendered pages look clean.
- **Writing rules.**
  - The PDF metadata give Author "Paata Ivanisvili", with Creator and Producer empty.
  - The only company or product names, in `main.tex` and in the PDF text, are in the required line "This work was done with Grok Bot and Cursor agents."
  - The new bibliography entries contain the journal titles *SIAM J. Appl. Math.* and *IEEE Trans. Inform. Theory*. These name learned societies as part of a journal title, which I regard as acceptable.

## Remaining optional nit (not required)

- **Abstract, "implies the stronger bound C(E,Σ) ≤ 2e^{π|E||Σ|}+3/2".** As a bound this is stronger than both bounds in (1.6) only when T ≥ 1/(eπ) ≈ 0.117. For smaller T the second bound in (1.6), 2eπTe^{πT}+3/2, is smaller; for example at T = 0.01 it is 1.68, against 3.56.
- **Suggested wordings:**
  - "implies C(E,Σ) ≤ C(I,J) ≤ 2e^{π|E||Σ|}+3/2 for intervals I and J of the same lengths", as in the introduction;
  - or "implies the bound C(E,Σ) ≤ 2e^{π|E||Σ|}+3/2, without the loss η".
