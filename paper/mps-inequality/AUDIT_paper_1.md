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
