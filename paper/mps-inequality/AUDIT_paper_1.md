# Referee report 1 on `paper/mps-inequality/main.tex`

**Verdict: PASS WITH MINOR REVISIONS.**

The audit covers `main.tex` (461 lines; last changed in commit 93ff685, 6 Dec 2026) and the committed `main.pdf` (9 pages). It is the
work of referee 1, done independently; the second audit file was not opened. Line numbers below refer to `main.tex`.

## Summary

Every theorem, proposition and lemma in the paper is correct; the only false mathematical statement is Remark 2.1 (R1). I
re-derived all proofs line by line: Proposition 1.1, Theorem 1.2, Lemmas 3.1, 3.2, 4.2 and 5.1, Theorem 4.3 and
Proposition 5.2. All constants were recomputed to high precision, and all tables
were reproduced from the stored configurations.

Nazarov's question is quoted verbatim, attributed correctly, and stated to be open in the abstract (l. 50), in §1 (l. 73) and in §7.
Nothing in the paper claims to answer it. The numerical sections are labelled as evidence and are not used in any proof.

The required revisions are: one false remark (Remark 2.1, l. 160, with the matching sentence at l. 366); numbers presented as upper
bounds that are rounded to nearest, one of them wrongly; two inaccurate sentences in §6; an ambiguous phrase in the abstract and in
Proposition 1.1(c); and two bibliography entries. None affects a theorem, a lemma or a proposition.

## Required revisions

**R1. Remark 2.1 (l. 160) is false, and l. 366 must be reworded accordingly.**
The remark says that left-continuity may fail and that the computations of §6.3 suggest that C_32 jumps at Δ = 2 and Δ = 4. In fact
every C_N is continuous on [1, ∞).

*Proof.* Let 1 ≤ Δ < Δ' and κ = Δ'/Δ. If Λ is a Δ-separated N-point set and a ≠ 0, then κΛ is Δ'-separated with the same ranks.
Moreover

∫_I |f_{κΛ,a}| = κ⁻¹ ∫_{−κ/2}^{κ/2} |f_{Λ,a}| ≤ κ⁻¹ ∫_I |f_{Λ,a}| + (1 − κ⁻¹) Σ_j |a_j|,

because |f_{Λ,a}| ≤ Σ_j |a_j| on the added set, which has length κ − 1. Since Σ_j |a_j| ≤ N·W(a), this gives

C_N(Δ') ≤ (Δ/Δ') C_N(Δ) + N (1 − Δ/Δ').

Letting Δ ↑ Δ' and using monotonicity (Proposition 1.1(b)) shows that C_N is left-continuous. Together with Proposition 1.1(c), C_N
is continuous. The error term grows with N, so the argument says nothing about C = inf_N C_N.

*Numerical check.* For N = 32, the dilations g·{0,…,31} with optimized coefficients give

| g | 1.95 | 1.96 | 1.97 | 1.98 | 1.99 | 1.995 | 2 |
|---|---|---|---|---|---|---|---|
| ρ | 0.37895 | 0.39929 | 0.42524 | 0.45550 | 0.48799 | 0.50428 | 0.52015 |

I used the authors' coefficient optimizer, checked against my own zero-aware quadrature; the two agree to 10⁻⁵. The stored
configuration at 0.43095 has gaps in [3.726, 3.931], so it is admissible for every Δ ≤ 3.726. Together with the table above, the best
values found are continuous in Δ, with a kink near Δ ≈ 1.97 and no jump at Δ = 2.

*Required change.* Replace l. 160 by, for example:

> Each C_N is also left-continuous, hence continuous: for 1 ≤ Δ < Δ', dilating a Δ-separated set by Δ'/Δ and using
> |f_{Λ,a}| ≤ Σ_j|a_j| ≤ N·W(a) on the added part of the interval gives C_N(Δ') ≤ (Δ/Δ')C_N(Δ) + N(1 − Δ/Δ').
> We do not know whether C is left-continuous, for instance whether lim_{Δ↑2} C(Δ) = C(2).

At l. 366, replace "The apparent jumps near Δ=2 and Δ=4 match the mechanism of Lemma 3.1: steps slightly below 2m stop being
admissible when Δ reaches 2m." by "The steep increases just below Δ=2 and Δ=4 match the mechanism of Lemma 3.1: steps slightly below
2m stop being admissible as Δ approaches 2m." Optionally, add the dilation values above as evidence.

**R2. Numbers presented as upper bounds are rounded to nearest (l. 335, l. 366, Tables 1 and 2).**
Line 335 says that every value "is attained by an explicit configuration and is therefore an upper bound". I recomputed the values
from the stored configurations with a composite Gauss–Legendre rule that places breakpoints at the zeros and near-zeros of f and
grades the panels geometrically toward them. The 20-point and 40-point rules agree to 10⁻⁹ for every entry of both tables.

*Table 1, best ρ found*, N = 8, 16, 24, 32, 48, 64, 96, 128:
0.427094867, 0.359073137, 0.331018012, 0.314743409, 0.295704840, 0.284389188, 0.270852039, 0.262634080.
The printed values at N = 8, 16, 32, 48, 96 and 128 lie below these.

*Table 1, consecutive integers*, same N:
0.625598594, 0.564356395, 0.536840604, 0.520149430, 0.499861659, 0.487381081, 0.472003453, 0.462416772.
The printed values at N = 24, 48, 64 and 96 lie below these.

*Table 2, best found*, N = 8, 16, 32, 64, 128, 256:
1.333540440, 1.464904425, 1.599286676, 1.750777954, 1.891966217, 2.031414563.
- The printed values at N = 8, 16 and 256 lie below these.
- The N = 128 entry 1.89196 (l. 381) is also mis-rounded; the nearest five-decimal value is 1.89197.
- Line 335 reports that two resolutions agree only "within 10⁻⁵" for Table 2. For real coefficient sums, |f| has 14 to 490 kinks on
  I, and that quadrature does not place breakpoints at them, so it cannot support five decimals.

*Line 366.* "C_32(Δ) ≤ 0.31474" does not follow from the configuration, which attains 0.3147434.

*Required change.* Round every upper bound up in the last digit:
- Table 1, best ρ: 0.42710, 0.35908, 0.33102, 0.31475, 0.29571, 0.28439, 0.27086, 0.26264.
- Table 1, consecutive integers: 0.62560, 0.56436, 0.53685, 0.52015, 0.49987, 0.48739, 0.47201, 0.46242.
- Table 2, best found: 1.33355, 1.46491, 1.59929, 1.75078, 1.89197, 2.03142.
- Line 366: 0.31475.
- Treat the other §6.3 values and the best-dilation column of Table 2 the same way.

Alternatively, add "up to rounding in the last digit shown" after "upper bound" at l. 335; even then, correct the N = 128 entry of
Table 2 and the bound at l. 366. The ratio columns, the "best − (2/π²) log N" column and the ‖D_N‖₁ column are unaffected.

**R3. §6.5 (l. 390): the "Ingham-type sets" are the same sets as Λ_{N/2}^{1/2}.**
Translating {±(n + 3/4) : 0 ≤ n < N/2} by N/2 − 1/4 gives {0, …, N/2 − 1} ∪ {N/2 + 1/2, …, N − 1/2} = Λ_{N/2}^{1/2}. Translation
changes neither |f| nor the ranks, so the agreement "to three decimals" is automatic and is not a finding. Moreover, (1+α)/2 = 3/4
means α = 1/2, which is outside the range 0 < α < 1/2 of Remark 4.5 (l. 282) and of [JS, §2.2].

*Required change.* Either say that these sets are translates of Λ_{N/2}^{1/2}, or replace them by a genuine Ingham family. The stored
output `code/fam_ingham60.txt` covers the sets {±(n + 0.6)}, that is α = 0.2, which are translates of Λ_{N/2}^{0.2}. It gives
0.55793, 0.51778, 0.48633 and 0.46281 for N = 16, 32, 64 and 128, so r_N = 0.989, 0.995, 0.998 and 1.001. These values support the
conclusion of the paragraph.

**R4. §6.4 (l. 369): the interior gaps are misdescribed.**
"Between 1.8 and 1.98 inside" is false for the stored Littlewood configurations. Dropping N/8 gaps at each end, the interior gaps lie
in [1.797, 1.828] for N = 8, [1.801, 1.942] for N = 64, [1.755, 1.960] for N = 128 and [1.798, 1.973] for N = 256. The N = 128
profile dips to 1.755 in the middle (gaps 54–72).

*Required change.* Write "between 1.75 and 1.98 inside".

**R5. The phrase "Nazarov's constants" (l. 50 and l. 110) is ambiguous.**
The constants produced by Nazarov's proof tend to 0 as Δ ↓ 1. [JKS, §1] says so: "one may follow the computations to show that
C_T → 0 when T → 1". A reader of the abstract can therefore take "the answer is positive if and only if Nazarov's constants stay
bounded away from zero" to refer to those constants, which would wrongly suggest a negative answer.

*Required change.* Write "the best constants c(Δ) in Nazarov's inequality" at l. 50 and at l. 110.

**R6. Two bibliography entries are inaccurate.**
- [Na] (l. 455). Math-Net.Ru lists the paper as Algebra i Analiz 7:2 (1995), 106–120, with English translation "On a proof of the
  Littlewood conjecture by McGehee, Pigno and Smith", St. Petersburg Math. J. 7:2 (1996), 265–275. [JKS], [JKSW] and [JS] cite it
  under this title. The title used in the paper, "Some remarks on the Smith–Pigno–McGehee proof of Littlewood's conjecture", is
  the title of the posted TeX file (spelled "Smith-Pinio-McGehee" there, l. 27) and of the zbMATH record Zbl 0846.42002.
  *Required change:* use the published title, and add one clause at l. 71 saying that the TeX file bears the other title.
- [Du] (l. 437). The publisher is missing. *Required change:* "Academic Press, New York and London, 1970".

## Detailed checks

### 1. Introduction, set-up and Proposition 1.1

- **The quotation (l. 63–69)** matches Nazarov's English TeX file verbatim (`data/pdf/arch_smith.tex`, l. 73–93), including the
  original spellings "Koniagin" and "Pinio". The file's references [1] and [2] are Konyagin and McGehee–Pigno–Smith (l. 877–881),
  as l. 71 says.
- **Provenance.** The file is Nazarov's `smith.tex` from his MSU web page, archived by the Wayback Machine (repository `CATALOG.md`,
  l. 501), so the provenance note at l. 71 is accurate.
- **Scaling (1.1) and c(Δ) = ΔC(Δ)** are correct: Λ ↦ ΔΛ is a rank-preserving bijection from 1-separated onto Δ-separated sets.
- **Known results (l. 97–101)** were checked against the sources:
  - [JKS], Theorem 1.1(iii): T ≥ 72, constant 1/122, weights 1/(k+1), normalized mean. Since 1/(j+1) ≥ 1/(2j), this gives
    C(Δ) ≥ 1/244.
  - [JS], Theorem 4.2: δ^{15/2}. The source has 0 < δ < δ_*; the paper's "≤" follows from monotonicity (see suggestion S2).
  - [HL], with the same constant: [JKS], Theorem D.
  - Ingham's (1.2): the formulation is in [JKSW, §1], with A₁ = 1/2 at T = 1/γ.
  - Ingham's L² counterexample: [JS, §2.2], Proposition 2.4.
- **A numerical sanity check of (1.2).** Minimizing ∫_I|f|/max|a_j| over 1-separated sets with N ≤ 6 (Nelder–Mead, 60 starts per N)
  gave smallest values 0.954, 0.781, 0.760, 0.754 and 0.728 for N = 2, …, 6. All are above 1/2.
- **Proposition 1.1.**
  - (a) follows from (1.2) and W(a) ≤ H_N max|a_j|.
  - (b) Appending a frequency with coefficient 0 changes neither f nor W. Integer dilation k ≥ Δ preserves ∫_I|f| by periodicity.
  - (c) The limit argument is correct: for Δ > Δ₀, C(Δ) ≥ c₊ by monotonicity, and f_{(Δ/Δ₀)Λ,a}(t) is jointly continuous in (Δ, t).
- **Remark 1.3** is correct in all three cases:
  - ⌊g⌋/g ≥ 1/2 for g ≥ 1;
  - Nazarov's theorem;
  - |e(λt) − e(mt)| ≤ π|λ − m| on I.

### 2. Arithmetic progressions (§3, Theorem 1.2)

- **Lemma 3.1** (dilation identity, step g = 2m − 2ε, 0 < ε ≤ 1/2). The substitution and the decomposition of [−m+ε, m−ε] are
  correct. As an independent check, direct quadrature of ∫_I|D_N(gt)| agrees with the formula to 10⁻¹⁴ for N ∈ {8, 50, 300},
  m ∈ {1, 2, 3} and ε ∈ {0.07, 0.25, 0.5}.
- **Lemma 3.2.**
  - κ₀ = 3 − 2/π + (4/π²)(1 − log 2) = 2.4877429911110382371 (multiprecision arithmetic).
  - Every step of the proof checks: the bound 2 from [0, 1/N]; the monotonicity of r via F(x) = sin x tan x − x²; the contribution
    1 − 2/π; the sum Σ_{k ≤ ⌈N/2⌉−1} 2/(kπ) ≤ (2/π)(1 + log(N/2)), which also holds for N = 2 (empty sum); and the tail
    (2/π) log cot(πε/2).
  - Numerically, ‖D_N‖₁ ≤ (4/π²) log N + κ₀ holds for all 2 ≤ N ≤ 3000, with smallest slack 1.4954 at N = 2. The difference
    ‖D_N‖₁ − (4/π²) log N tends to 0.98943, which is the classical constant. The tail bound holds in every case tested.
- **The choice ε = 1/log N.** The condition ε ≤ 1/2 holds iff N ≥ e² ≈ 7.389, so N ≥ 8 suffices. The condition g ≥ Δ holds iff
  N ≥ e^{2/(2−Δ)}, as stated.
- **Constants in (1.3).** κ₀/2 + (1/π) log(2/π) = 1.1001282560 < 1.101 < 1.11, so (1.3) follows. Numerically, (1.3) holds for
  8 ≤ N ≤ 10⁵; for example, at N = 10⁵ the integral is 3.53735, the intermediate bound 4.61146, and the right side of (1.3) 4.62227.
- **Theorem 1.2(a)** for general m: the limit (2m−1)/(2m)·4/π² is correct.
- **Remark 3.3** is correct, and the Zygmund citation is to Ch. II, §12, p. 67 (see suggestion S3).

### 3. The diagonal-dominance step (§4)

- **§4.1 against the TeX file.**
  - The window (TeX l. 100–106) is correctly read as φ = (π/2)(c∗ψ). The paper flags the misprint "φ = (π/2)φ∗ψ" at l. 216.
  - The formula ĉ(λ) = (2/π)cos(πλ)/(1 − 4λ²) was checked.
  - Condition (4.1) matches TeX l. 109–114, the quantity R_{j0} matches l. 166–170, the bound |Fφ| ≤ π/(2ε) matches l. 263, and
    the final constant 2εη/(3π(J_δ+1)) matches l. 270–273.
  - At Δ = 1, |ŵ(k)| = 1/(4k² − 1) and Σ_{k≠0} 1/(4k² − 1) = 1, so the margin is 0 on long integer blocks.
- **Definition 4.1** is (4.1) with j = J + i, and ‖φ dt‖ ≤ ‖φ‖_∞ since |I| = 1.
- **Lemma 4.2** (endpoint lemma) is correct line by line:
  - the decomposition with the endpoint atoms;
  - the alternating sum Σ_{n≤N}(−1)ⁿ v̂(n) = S_N v(1/2) − v̂(0);
  - the bound by ‖D_{N+1}‖₁ = O(log N);
  - the argument forcing β = 0;
  - the conclusion |μ̂(0)| ≤ Σ_{k≠0}|μ̂(k)|.
  The hypotheses used are exactly summability at the integers and at n + θ.
- **Theorem 4.3.**
  - (a) The weak-* compactness step is correct: C(I) is separable and bounded sets of measures are sequentially compact. The middle
    row i₀ = ⌈M/2⌉ gives the bound over the integer differences, and the last row of the first block gives the bound over the
    shifted differences. Together with Lemma 4.2, they contradict η > 0. The order of limits (n → ∞, then K → ∞ or L → ∞) is
    correct.
  - (b) follows from (a), since ‖φ dt‖ ≤ ‖φ‖_∞.
  - (c) follows from linear independence of e(ξt) on I for distinct ξ.
  - The quantifiers in the statement and in the abstract match the proof.
- **Remark 4.4** (one block: the margin of 1_I tends to −∞) and **Remark 4.5** (Schur test; Gram identity
  Σ a_i ā_k φ̂(λ_k − λ_i) = ∫_I φ|f|²) are correct. On the wording at l. 282, see suggestion S4.

### 4. The Hardy family (§5)

- **Lemma 5.1.**
  - (i) and (ii) are immediate.
  - (iii): the regrouping S_N = Σ_{p,q≤N} 1/(√(pq)(p+q−1)), the monotonicity of F, the substitution y = xu, the arctan identity,
    and the final 8(1 − (N+1)^{−1/2}) are all correct.
  - (iv): the Abel-summation weights are nonnegative and sum to x₀ = 1, |E_m| ≤ 1/sin π|s|, and the tail is at most (2/π)cot πε.
- **Proposition 5.2.**
  - (a) The denominator π log(N+1) − 8 is positive from N = 12 on (0.0580 at N = 12, −0.1934 at N = 11), so N ≥ 13 is safe.
  - (b) The limits N → ∞ and then ε ↓ 0 are correct, and (2m−1)/(2mπ) = (π/4)(4/π²)(1 − 1/(2m)).
- **Remark 5.3**, recomputed (FFT for N = 10⁶, exact double sums and multiprecision quadrature for N = 64):
  - N = 64: S_N = 9.783694436021, ρ(a) = 0.48488, ρ(b) = 0.30124 at g = 1.8, tail 0.5612075643.
  - N = 10⁶: S_N = 39.411770, ρ(a) = 0.36519, ρ(b) = 0.20401 at g = 1.9.
  - 1/(1.9π) = 0.16753.
  All printed values agree.

### 5. Numerics (§6), apart from R1–R4

- **Method (l. 338).** The alternation between the cone program and the update of b cannot increase ρ: W(a) ≥ Re Σ b̄_j a_j/j = 1
  at the optimum, and a/W(a) is feasible for the updated b.
- **Table 1.** All entries, gap ranges and ratios reproduce. Two further statements also reproduce:
  - the phase spread is at most 4.2·10⁻³ by the authors' definition (l. 363 says 5·10⁻³);
  - the maximum of j|a_j| lies at j/N ≈ 0.625–0.641.
- **Table 2.** The ‖D_N‖₁ column agrees exactly with multiprecision quadrature. The best-dilation column (1.40175 at g = 1.7879,
  1.57016 at 1.7731, 1.73520 at 1.7636, 1.89672 at 1.7879, 2.05518 at 1.8003, 2.21151 at 1.8142) is the global minimum over a
  2000-point grid on [1, 2), refined locally. The "best − (2/π²) log N" column agrees.
- **Table 3.**
  - The B = 1 column is exact: −0.05851, −0.47133, −0.91021, −1.35751, −1.80558, −2.25213.
  - An independent linear program gives the same values: M = 4 with B = 1.5, 2, 8 gives 0.67653, 0.68191, 0.71816; M = 8, B = 2
    gives 0.47333; M = 16, B = 2 gives 0.32538.
  - The decay is about M^{−1/2}: successive ratios at B = 2 are 0.69–0.71.
- **§6.3 and §6.5.**
  - The §6.3 values agree with `code/delta_profile_N32.txt`.
  - The §6.5 values of r_N recompute from the stored outputs: two-block 1.001, 1.009, 1.010, 1.011; dyadic 0.993, 1.019, 0.924,
    0.923; dilation 1.8: 0.674, 0.645, 0.627, 0.614.

### 6. Questions (§7)

The three questions are stated as questions. The comments are correct:
- Question 7.2 together with Nazarov's theorem would answer his question.
- The bounds 1/2 ≤ L_N(1) ≤ (2/π²) log N + O(log log N) follow from (1.2) and Theorem 1.2(b).
- L_N(Δ) ≥ C(Δ)H_N for Δ > 1.

## Attribution, credits, bibliography

- **Credits.**
  - MPS and Konyagin are credited for Littlewood's conjecture (l. 57–61), and Nazarov for real frequencies.
  - Ingham [In2] is credited for (1.2), which is the uniform-minimality inequality behind C_N(1) ≥ 1/(2H_N); l. 104 says that
    Proposition 1.1(a) is a direct consequence of it. Ingham [In1] is credited for the L² failure.
  - Hardy's inequality is cited to [Du], Corollary to Theorem 3.15, p. 48 (verified).
- **Open status.** The question is stated as open in [JKS] ("the question of the validity of this result when T = 1 is open"), in
  [JKSW] ("its validity for T = 1/γ is an open question", said of Nazarov's inequality) and in [JS, §5, Question 2]. This matches
  l. 73.
- **Bibliographic data** for [HL], [In1], [In2], [JKS], [JKSW], [JS], [Ko], [MPS] and [Zy] were checked against Crossref and
  Math-Net.Ru and are correct, including volumes, issues and pages. [Na] and [Du] need the corrections in R6.

## Novelty

Searches up to 6 Dec 2026 found no work that answers or addresses the Δ = 1 question, and no prior source for:
- the arithmetic-progression bound C(Δ) ≤ (4/π²)(1 − 1/(2m));
- the bounds 2/π² and 1/(2π) at the critical length;
- the failure of the diagonal-dominance step.

The searches covered arXiv, OpenAlex (all works citing [JKS], [JKSW] and [JS]), zbMATH and general web searches. The 2026 items
found (arXiv:2602.16482, arXiv:2610.14981 and arXiv:2603.15193) concern integer frequencies, use [JKS], or treat L² problems; none
bears on Δ = 1.

The bound C_Z ≤ 1/π is classical: it is equivalent to the sharpness of π in Hardy's inequality, which l. 288 acknowledges (see
suggestion S1).

## Openness, labelling, writing rules, compilation

- **Openness and labelling.**
  - The question is stated as open at l. 50, l. 73 and in §7.
  - The numerics are labelled at l. 335 ("Nothing in this section is used in the proofs") and l. 363 ("compatible both with
    C(1) > 0 and with C(1) = 0").
  - Theorem 4.3 is explicitly limited to one step of one proof (l. 138).
- **Writing rules.**
  - The sole author is Paata Ivanisvili (l. 44).
  - The acknowledgment sentence (l. 433), the last line of the text before the bibliography, is the only place where tools are
    named. A search of `main.tex`, of `code/` and of the text of `main.pdf` found no other occurrence, and the PDF Creator and
    Producer fields are empty.
- **Compilation.** A copy compiled in /tmp with three pdflatex passes has no warnings and no undefined references. It has 9 pages
  and its text is identical to the committed `main.pdf`. A copy with `\Hardyfalse` compiles cleanly to 8 pages.

## Optional suggestions

- **S1 (l. 132, l. 288).** Say that C_Z ≤ 1/π restates the classical sharpness of π in Hardy's inequality, and give a source for
  the sharpness. The family G_N² with x_k = (k+1)^{−1/2} is the standard extremal sequence of Hilbert's inequality.
- **S2 (l. 97).** [JS, Theorem 4.2] has 0 < δ < δ_*. Either write "<" or note that "≤" follows from Proposition 1.1(b).
- **S3 (l. 208).** Zygmund's (12.1) concerns the kernel 1/2 + Σ_{k≤n} cos kx, which has 2n+1 frequencies. Even N follows from
  ||D_{N+1}| − |D_N|| ≤ 1; one clause would make this explicit.
- **S4 (l. 282).** "Which Ingham's example rules out uniformly in Λ" is vague. Suggested wording: "which, by Ingham's example,
  cannot hold for all 1-separated Λ with a fixed η > 0 and a fixed bound on ‖φ‖_∞".
- **S5 (l. 319).** The rank of n is n+1 because Λ = {0, …, 2N−2}. Positivity of the coefficients is what gives W(a) = S_N.
- **S6 (l. 338).** The stored `code/continuation.txt` covers only N = 48–128. The continuation runs for N = 16, 24 and 32 are not
  logged, although `configs/mps_N32.txt` records the source `cont_N32.json`. Store these logs or shorten the sentence.
- **S7 (l. 363).** "To within 5·10⁻³ radians" could be 4.2·10⁻³, the maximum over Table 1.
- **S8 (context, optional).**
  - The 2023 conference note of Jaming, Kellay and Saba (SampTA 2023) calls 4/π² the conjectured best constant in the MPS theorem;
    the sentence follows a remark about coefficients in {0, 1}, so its scope is ambiguous. Remark 3.3 could note that, for general
    coefficients, C_Z ≤ 1/π < 4/π² rules this out, while the case of coefficients in {0, 1} remains open.
  - After l. 129, the paper could mention that an unrefereed December 2026 preprint (arXiv:2612.03970) claims
    ∫_T|Σ_{a∈A} e(at)| ≥ ‖D_N‖₁ for all N-element A ⊂ Z and large N. If that holds, Theorem 1.2(b) shows that at the critical
    length 1-separated real frequencies beat every integer set by a factor tending to 2.

## Reproducibility of this audit

The scratch scripts are in `/tmp/audit1/num`; they are not part of the repository.
- `consts.py`: κ₀, Lemma 3.1 and Lemma 3.2.
- `hardy.py`: Lemma 5.1 and Remark 5.3.
- `quad.py`, `tables.py`, `t1only.py`, `t1only40.py` and `t2only.py`: zero-aware quadrature and Tables 1–2.
- `misc.py`: §6.4 gap profiles, best dilations and Table 3, including the linear program.
- `dilate_profile.py`: the R1 profile.
- `ingham_check.py`: the check of (1.2).

All runs used at most 2 CPU cores.

## Re-review of the revision

**Final verdict: PASS WITH MINOR REVISIONS.** The six required revisions R1–R6 and the optional suggestions S1–S7 are all
correctly carried out, and every changed number that I re-ran or recomputed is reproduced. The revision introduces one new
inconsistency, M1 below: two table entries, a one-line fix. Once it is fixed the paper passes without another round.

The re-review covers the revised `main.tex` (454 lines, md5 fbb5600deead59df7f04ba4a34bc4ee5), the committed `main.pdf` (10 pages,
md5 f630d1d4d782c6379c19e38ab2680f61) and the changed files in `code/`. All md5s agree with `REVISIONS.md`. I read the full diff
against commit 93ff685 (25 hunks). Line numbers in this section refer to the revised `main.tex`. The second audit file was not
opened.

### Remaining required item

**M1. The ‖D_N‖₁ column of Table 2 (l. 370 and l. 372) contradicts the new rounding convention at l. 328.**
Line 328 states that every value of ρ or of ∫_I|f_{Λ,a}| reported in §6 is attained by an explicit configuration and is rounded up
in the last digit shown. ‖D_N‖₁ is such a value (Λ = {0, …, N−1}, a = (1, …, 1)), but the column is rounded to nearest. The exact
values, computed in multiprecision with breakpoints at the zeros of D_N, are:

| N | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| ‖D_N‖₁ | 1.8323840768 | 2.1131659711 | 2.3940528382 | 2.6749660280 | 2.9558858034 | 3.2368072255 |

The printed 1.83238 (N = 8) and 2.39405 (N = 32) therefore lie below the true values; the other four entries are rounded up.
My first report said this column was unaffected by R2. That was true of the old wording; the new blanket sentence at l. 328 now
covers it.

*Required change:* print 1.83239 at l. 370 and 2.39406 at l. 372. Alternatively, add to l. 328 that the exact values ‖D_N‖₁ in
Table 2 are rounded to nearest.

### The six required items

**R1: resolved.** Remark 2.1 (l. 146–156) now proves that, for 1 ≤ Δ < Δ′,

C_N(Δ) ≤ C_N(Δ′) ≤ (Δ/Δ′) C_N(Δ) + N(1 − Δ/Δ′) ≤ C_N(Δ) + N(Δ′ − Δ).

I checked the proof step by step.
- The first inequality is the monotonicity stated in Proposition 1.1(b) (l. 98).
- For the second, κΛ is Δ′-separated with the same ranks, and ∫_I|f_{κΛ,a}| = κ⁻¹∫_{−κ/2}^{κ/2}|f_{Λ,a}|. The added set has length
  κ − 1, and on it |f_{Λ,a}| ≤ Σ_j|a_j| ≤ N·W(a), because every rank is at most N. Dividing by W(a) and taking the infimum gives
  the bound.
- The third inequality uses C_N(Δ) ≥ 0 and 1 − Δ/Δ′ = (Δ′ − Δ)/Δ′ ≤ Δ′ − Δ, which holds because Δ′ > 1.

Hence |C_N(Δ′) − C_N(Δ)| ≤ N|Δ′ − Δ|, so "Lipschitz" is justified. The closing sentence, that left-continuity of C is open, is
accurate. Line 359 now says "The steep increases just below Δ=2 and Δ=4 …" and adds "By Remark 2.1, C_32 itself is continuous";
both are correct.

**R2: resolved, apart from M1.** Line 328 states the rounding convention and says that the 10-node and 20-node graded rules agree to
within 10⁻¹². The old "within 10⁻⁵" claim is gone.
- *Re-run.* I re-ran `verify_tables.py` on a copy in /tmp; its output is byte-identical to the stored `verify_tables.txt`. The
  largest 10-node versus 20-node difference is 6·10⁻¹³.
- *Independent check.* The configurations behind Tables 1 and 2 are unchanged since the audited commit; only the §6.3 and two-block
  configurations were added. My first-audit recomputation of Tables 1 and 2, with zero-aware quadrature at 20 and 40 nodes,
  agrees with the new output to the 9 digits recorded. In this re-review the same quadrature, together with multiprecision for
  the dilations, agrees with it to 12 digits for every §6.3 value, every two-block value and the best-dilation column.
- *Table 1 (l. 342–349).* Both ρ columns are the recomputed values rounded up, exactly as requested.
- *Table 2 (l. 370–375).* The "best found" column is rounded up, including N = 128, now 1.89197 (exact 1.8919662166).
- *Best dilation in Table 2.* It is now evaluated at the printed three-decimal step (l. 362). My multiprecision values at those
  steps are 1.401749163, 1.570156066, 1.735208002, 1.896724008, 2.055190150 and 2.211526585, in agreement with `verify_tables.txt`
  to 12 digits. The printed 1.40175, 1.57016, 1.73521, 1.89673, 2.05520 and 2.21153 are correctly rounded up.
- *Remark 5.3 (l. 322–323).* I re-ran `hardy_family.py`; its output is identical to the stored `hardy_family.txt`. The printed
  0.3652, 0.2041, 0.4849 and 0.3013 are rounded up from 0.3651885, 0.204006, 0.4848773 and 0.301244.
- *§6.3.* "C_32(Δ) ≤ 0.31475" (l. 359) is rounded up from 0.3147434089.

**R3: resolved.** Line 383 says that Ingham's sets {±(n + (1+α)/2) : 0 ≤ n < N/2} are translates of Λ_{N/2}^α. This is correct:
translating by N/2 − 1 + (1+α)/2 gives {0, …, N/2 − 1} ∪ {N/2 + α, …, N − 1 + α}. For the new α = 0.2 values I re-ran
`families.py ingham 16,32,64,128 0.6`, and its output is identical to the stored `fam_ingham60.txt`. Divided by the integer values
of Table 1, it gives r_N = 0.98861, 0.99545, 0.99784 and 1.00085, printed as 0.989, 0.995, 0.998 and 1.001.

**R4: resolved.** Line 362 now says "between 1.75 and 1.98 inside". Dropping N/8 gaps at each end, the interior gaps of the stored
configurations lie in [1.755, 1.973].

**R5: resolved.** Lines 39 and 99 now say "the best constants c(Δ) in Nazarov's inequality".

**R6: resolved.**
- [Na] (l. 448) has the published title, with Algebra i Analiz 7:2 (1995), 106–120, and St. Petersburg Math. J. 7:2 (1996),
  265–275.
- The new clause at l. 60 quotes the title of the posted TeX file verbatim, including its spelling "Smith-Pinio-McGehee".
- [Du] (l. 430) adds "Academic Press, New York and London, 1970".

### Other changed passages

- **New values of Δ in §6.3 (l. 359).** I re-ran `delta_profile.py configs/mps_N32.txt 32 1.96 1.97 1.98 1.99` on a copy in /tmp.
  - The four output lines are identical to those in `delta_profile_N32.txt`, and the four configurations it writes are
    byte-identical to the stored `configs/delta_N32_D1.96.txt` to `configs/delta_N32_D1.99.txt`.
  - The script bounds gap − 1 by [Δ − 1, max{3, 2Δ}], which matches the gap range [Δ, 1 + max{3, 2Δ}] stated in the paper.
  - Computing gaps exactly from the stored decimals, the configurations for Δ = 1.95, 1.96 and 1.97 are the arithmetic
    progressions with step Δ, as stated. Their ρ are 0.3789628395, 0.3993029495 and 0.4252415450, printed rounded up as 0.37897,
    0.39931 and 0.42525. They agree to within 2·10⁻⁵ with the optimizer-based dilation values in my R1 above.
  - The configuration with gaps in [3.7256, 3.9305] has ρ = 0.4309530330 and is admissible for every Δ ≤ 3.7255. "For 1.98 ≤ Δ ≤ 3
    the best value found is 0.43096" is therefore correct in the sense used by `verify_tables.py`, namely the best over all stored
    Δ-separated configurations. The searches started at Δ = 1.99, 2.1 and 2.5 by themselves ended at 0.4316709.
  - The other values also check: 0.31476, 0.31695 and 0.32547 at Δ = 1.65, 1.75 and 1.85 (from 0.3147597, 0.3169418 and
    0.3254640); 0.43894 at Δ = 3.9 (0.4389389); and 0.46424 at Δ = 4 (0.4642389).
- **Two-block optima (l. 383).** I re-ran `two_block.py`. Its log is identical to the stored `two_block.txt` apart from timings, and
  the four configurations it writes are byte-identical to `configs/twoblock_N*.txt`. Exact rational arithmetic confirms that each
  stored frequency set is exactly Λ_{N/2}^{1/2}. Recomputed with my own quadrature:

| N | ρ found | ρ for {0, …, N−1} | r_N | printed |
|---|---|---|---|---|
| 16 | 0.536448517 | 0.564356395 | 0.950549 | ≤ 0.9506 |
| 32 | 0.498550345 | 0.520149430 | 0.958475 | ≤ 0.9585 |
| 64 | 0.469535394 | 0.487381081 | 0.963385 | ≤ 0.9634 |
| 128 | 0.447145403 | 0.462416772 | 0.966975 | ≤ 0.9670 |

  - The median phase steps are 0.891π, 0.945π, 0.973π and 0.987π in absolute value, matching "between 0.89π and 0.99π".
  - The explanation is correct: Λ_{N/2}^{1/2} ⊂ ½Z makes f_{Λ,a} 2-periodic, and the factors e(λ_j/2) turn ∫_I into ∫_{I+1/2}.
  - The three basic starts give r_N = 1.001, 1.009, 1.010 and 1.011. Dividing the values in the stored `fam_ingham75.txt` by the
    integer values gives 1.00084, 1.00936, 1.00983 and 1.01086.
  - The conclusions "all values found for them have r_N > 0.95" and "the ratios in Table 1 are below 0.64 for N ≥ 16" hold; the
    largest such ratio is 0.636.
- **Removed switch.** `\newif\ifHardy` and every `\ifHardy`, `\else` and `\fi` are gone. Section 5 and its references at l. 120 and
  l. 282 are now unconditional and resolve.
- **S1–S7.** All seven are applied correctly: S1 at l. 120 and l. 282, S2 at l. 86, S3 at l. 203, S4 at l. 277, S5 at l. 313, S6 at
  l. 331 and S7 at l. 356.
  - S3: the even case follows from |‖D_{N+1}‖₁ − ‖D_N‖₁| ≤ 1, which holds because |D_{N+1} − D_N| = 1 pointwise.
  - S6: the sentence is now limited to logged or stored results. The best multi-start values after polishing are 0.31653,
    0.30523 and 0.29576 for N = 32, 48 and 64. The stored continuation configurations attain 0.3147434, 0.2957048 and 0.2843892.
    Their recorded sources are `cont_N*.json`; the N = 32 run log is not stored, as `REVISIONS.md` says.
  - S7: the largest phase spread in Table 1 is 4.2·10⁻³, at N = 24.
- **Compilation.** A copy compiled in /tmp with three pdflatex passes has no warnings, no overfull boxes and no undefined
  references. It has 10 pages, its text is identical to the committed `main.pdf`, and the new references to Remarks 2.1 and 5.3
  resolve. The author is Paata Ivanisvili, and the PDF Creator and Producer fields are empty.
- **Writing rules.** These are unchanged. The tools are named only in the acknowledgment sentence (now l. 426), and nowhere in
  `code/`.

### Optional

- **O1.** `delta_profile.py` (its l. 71) prints its search-quadrature value after "C_N(Delta) <=". In `delta_profile_N32.txt` these
  values lie up to 9·10⁻⁶ below the verified ρ of the stored configurations, for example 0.378954 against 0.3789628 at Δ = 1.95,
  and 0.399294 against 0.3993029 at Δ = 1.96. The "≤" in that log is therefore not established by the configuration. The paper
  itself uses the verified values. Printing "≈" in the log, or the value from `verify_tables.py`, would remove the discrepancy.

### Reproducibility of the re-review

All scratch work is in `/tmp/audit1`:
- `rev_code`: a copy of `code/`, run with bytecode caching disabled;
- `rev_verify.out`, `rev_hardy.out`, `rev_twoblock.out`, `rev_delta196.out`, `rev_delta197.out` and `rev_ingham60.out`: the
  re-runs;
- `num/rev_checks.py`, with output `num/rev_checks.out`: the independent quadrature, exact-separation and dilation checks;
- `rev_build`: the compiled copy.

Nothing in the repository was changed except the addition of this section. All runs used at most 2 CPU cores.

## Re-review, round 2

**Final verdict: PASS.** The one remaining item, M1, is fixed correctly. Nothing else in the paper or its code has changed since the
re-review above.

- **Scope.** `main.tex` is now md5 9980951a197184913c0e87d32b3b3211 (454 lines), and `main.pdf` is md5
  3d8b3789ded0198878f903ca5cae95ab (10 pages). Line numbers refer to this version.
- **The change.** Against the re-reviewed version (md5 fbb5600deead59df7f04ba4a34bc4ee5), the diff is exactly two lines:
  - l. 370 now prints ‖D_8‖₁ = 1.83239;
  - l. 372 now prints ‖D_32‖₁ = 2.39406.

  The exact values are 1.8323840768 and 2.3940528382, so both entries are correctly rounded up. All six entries of the column
  (1.83239, 2.11317, 2.39406, 2.67497, 2.95589, 3.23681) now follow the rule at l. 328, which is itself unchanged.
- **Nothing else changed.** Since the re-reviewed commit, the paper directory has gained only:
  - the new "Second round" section of `REVISIONS.md`, which describes exactly this change;
  - the recompiled `main.pdf`;
  - this report;
  - the second audit file, which I did not open.

  `code/` is identical to my copy from the re-review.
- **Compilation.** I compiled a copy in /tmp with three pdflatex passes.
  - The log has no warnings, overfull boxes or undefined references, and the text has no "??".
  - It has 10 pages, the author is Paata Ivanisvili, and the Creator and Producer fields are empty.
  - Its text is identical to the committed `main.pdf`, and differs from my previous build only in the two Table 2 entries.
- **Optional, unchanged.** O1 above still applies to `delta_profile_N32.txt`. In the same spirit, `verify_tables.txt` still prints
  the ‖D_N‖₁ column rounded to nearest, giving 1.83238 and 2.39405 at N = 8 and 32. Printing the exact values, as that file does for
  its other columns, would let a reader match Table 2 to its source directly. Neither point affects the paper.

The scratch build for this round is in `/tmp/audit1/rev2_build`. Nothing in the repository was changed except the addition of this
section.
