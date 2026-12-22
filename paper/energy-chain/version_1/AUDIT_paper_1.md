# Paper audit 1: `paper/energy-chain/main.tex`

**Verdict: PASS WITH MINOR REVISIONS.**

No mathematical error found. I re-derived every proof line by line and replayed the four scripts; their output is byte-identical to the stored output. The paper contains every fix of the verified record (F1, E1–E7, and the missing steps found by the blind reconstructions) and claims nothing beyond it. The quotation of the problem is verbatim, the credit matches `targets/energy-chain/literature.md`, and all 24 references are bibliographically correct. Two one-line wording errors must be fixed (R1, R2). Everything else below is optional.

Audited version:

- `main.tex`: md5 `463501c49621f1c2ac7c7f7783b8c582`
- `main.pdf`: md5 `1ff73134556baca4eb6776ff7664ce80`, 23 pages

Line numbers below refer to this version of `main.tex`.

## Required revisions

**R1. Lines 178 and 180: the parameter range of [CFP2] is misstated.**

The paper twice says that Cheskidov, Friedlander and Pavlović prove their results "for λ>1". In fact [CFP2] fixes λ = 2^{5/2} throughout:

- arXiv math/0610815, §2, says "We fix λ=2^{5/2}".
- The proofs use this value. For example, the relative-energy inequality needs α = 2 − λ^{3/8} > 0, and the source says "Since λ=2^{5/2}, we have that α∈(0,1)".
- The published abstract (DCDS 26 (2010), 781–794) describes the system as modelling "the 3-dimensional scaling of the quadratic nonlinearity", and the H^{5/6} threshold it cites is specific to that scaling.
- The companion paper [CFP1] has the same restriction: [BMR] notes that its existence proof "is given for β=5/2".

Make these replacements:

- Line 178: replace "which is stated there as an inequality, for `$\lambda>1$` and data in `~$\ell^2$`" with "which is stated there as an inequality, for `$\lambda=2^{5/2}$` (the three-dimensional scaling) and data in `~$\ell^2$`".
- Line 180: replace "For `$\lambda>1$`, exponential convergence to the fixed point is proved in `~\cite{CFP2}`" with "For `$\lambda=2^{5/2}$`, exponential convergence to the fixed point is proved in `~\cite{CFP2}`".

The attribution itself is correct and should stay: the case θ_k ≡ 1 of Theorem C, and the first assertions of Theorem E(d), are constant-coefficient forms of the CFP estimate. The imprecision is inherited from `literature.md`, row C3 ("λ > 1 analogue").

**R2. Line 36 (abstract): the missing statement is mislabelled "time-averaged".**

The abstract says: "We isolate the smallest missing statement, a time-averaged bound for a window functional". But the statement isolated in §8.1, ML-Ψ (line 788), is a uniform-in-time bound Ψ(t) ≤ K_Ψ, and line 186 says the same. The only time-averaged statement in the paper is Proposition 6.7 (lines 715–722), which bounds local time averages of u_j², not a window functional.

Replace the phrase with: "We isolate the smallest missing statement, a uniform-in-time bound for a window functional, and …". Line 791's remark that a proof of ML-Ψ must average over time can stay where it is.

## Optional revisions

**O1. Line 70: range of [BM] and [BMR].** The sentence "For `$\lambda>1$`, weighted sup bounds have been derived … `~\cite{BM,BMR}`" overstates the range.

- [BM] proves its invariant-region result for coefficients 2^{βn} with β ≥ 1, that is λ = 2^β ≥ 2 (arXiv 1201.2693: "for all β≥1 the region A is an invariant region").
- [BMR] proves its results for λ_n = 2^n with β = 5/2, that is λ = 2^{5/2}. A closing remark extends the invariant-region bound to β ∈ (2, 5/2].

Neither paper covers 1 < λ < 2. Suggested wording: "For geometrically growing coefficients (`$\lambda=2^\beta$` with `$\beta\ge1$` in `~\cite{BM}`, `$\beta=\frac52$` in `~\cite{BMR}`)".

**O2. Line 176: [BFM10, Corollary 2.4] covers more than stated.** The paper describes it as covering "unforced data of finite energy with nonnegative entries". The corollary actually covers H⁺, the ℓ² data with at most finitely many negative entries. Suggested wording: "with at most finitely many negative entries".

**O3. Lines 178, 533 and 593: applying Theorem F with g ≡ c².** These lines apply Theorem F(b) to v ≡ c with forcing g ≡ c². But Theorem F (line 156) assumes forcings with values in [0,1], so this covers only c ≤ 1, while Theorem C allows any c > 0 (line 110). The proof of Theorem F uses only that f and g are bounded and measurable. Either say so, or add "(for c ≤ 1)". Theorem C is proved directly, so nothing depends on this.

**O4. Line 409: description of the root-isolation method.** The paper says "Exact real-root isolation (Sturm sequences, with rational isolating intervals)". In fact sympy isolates the real roots with the continued-fraction (Vincent–Akritas–Strzeboński) method, and counts the roots in [0,1] with Sturm sequences (`count_roots`). The certificate is valid. Suggested wording: "Exact real-root isolation over ℚ (rational isolating intervals; the count in [0,1] is confirmed with Sturm sequences)".

**O5. Line 418: value of B.** "B = 0.73250…" should read "B = 0.73249…". The root of 2B² − B = z_* is 0.732495168…, so the truncated form is wrong in the fifth decimal.

**O6. Line 186: "is very generous".** Replace "so the constant 100 in Nazarov's question is very generous" with "… appears to be very generous". The value 1.4461 is numerical (§7), and the question is open (line 36).

**O7. Lines 36 and 130: 6800 versus 6801.** The proof gives u_k ≤ 100 for all k ≤ 6801, since 1 + 1.2√6806 = 99.998, and `constants_check.py` prints 6801. The paper states k ≤ 6800, which is correct but conservative. No change is needed unless the authors want to match the script.

**O8. `code/identities_sympy.py` lines 132–145 (block "C6").** This block checks a one-coordinate perturbation of constant data 1/2, not the {0,1} data used in the proof of Proposition 6.6 (lines 696–707). `code/commands.txt`, however, says the script checks "every algebraic identity of Sections 2-6". Either add the two-line check of the paper's data, or relabel the block as an alternative argument. The check is:

- case ε_1 = ε_0: h′(0) = −ε_0ε_1 = −1;
- case ε_1 = −ε_0: h′(0) = ε_1ε_0 = −1.

**O9. Lines 415, 726 and 754: where the scripts are.** The paper calls the scripts "accompanying" but does not say where they can be obtained. Add one sentence, for example "available as ancillary files" or "available from the author".

---

## 1. Mathematics, line by line

### 1.1 Section 2 and Theorem A (lines 75–82, 197–264, 331–335)

- **Definition 2.1** (lines 199–201). Solutions are locally bounded, with absolutely continuous coordinates satisfying the equations a.e. The integral form is equivalent. For j ≥ 1 the integrand is continuous, so u_j is C¹; only u_0 sees the measurable f. Correct.
- **Proposition 2.2 (local existence).** Take R = ‖a‖ + 1 and τ = 1/(8R²), and the closed unit ball around a in C([t_0, t_0+τ]; ℓ^∞).
  - On this ball |F_j| ≤ 2R². This includes j = 0, where |f − u_0u_1| ≤ 1 + R².
  - The Picard map therefore sends the ball into itself, since 2R²τ = 1/4.
  - Its Lipschitz constant is 4R, so it contracts with factor 4Rτ = 1/(2R) ≤ 1/2.
  - Measurability in t enters only through f.

  Correct.
- **Proposition 2.3 (uniqueness).** A continuation argument, with R the larger of the two local bounds (the blind reconstruction's fix). On [t_1, t_1+δ] with δ ≤ 1/(8R), the supremum m of the difference satisfies m ≤ m/2, so m = 0. No sign assumption. Correct.
- **Lemma 2.4 (positivity).** With E_j = exp∫u_{j+1}, one has (E_j u_j)′ = E_j u_{j−1}² ≥ 0 and (E_0 u_0)′ = E_0 f ≥ 0, a.e. Correct.
- **Proposition 2.5 (maximal solution and blow-up alternative).** Uses that τ depends only on ‖a‖. Correct.
- **Lemma 2.6 (bound 1/(1−t)) and Lemma 2.7 (scaling).** The scaling is v(s) = λu(λs), with forcing λ²f(λs). Both correct.
- **Theorem A.**
  - (i) Apply Theorem 3.1 to the rescaled solution with ρ = max{1, ‖a‖}. This excludes blow-up and gives the bound ρ(1+ρt).
  - (ii) is weaker than (i) with ρ = 1, because (1+t)(1−t) ≤ 1.

  Correct.

### 1.2 Theorem B (lines 87–105, 266–466)

- **Window identities (W1), (W2)** (Lemma 2.8). Residual 0 in `identities_sympy.py` and by hand. They hold a.e., and at every t if i ≥ 1.
- **Lemma 2.9 (Dini lemma).** An upper Lipschitz bound plus D⁺g ≤ c gives g(t) ≤ g(0) + ct, by the supremum argument. Correct.
- **Theorem 3.1 (B(i)).**
  - Upper Lipschitz bound: 𝒮(t₂) ≤ 𝒮(t₁) + 2M³(t₂ − t₁).
  - The near-maximal window is chosen at the later time t+h, with η = h².
  - D⁺√(1+𝒮) ≤ 1, then ε → 0 and T′ < T arbitrary.

  Correct. This is also what gives global existence.
- **Lemma 3.2 (production identity L + R − ½Σ(u_k − u_{k+1})²).** Residual 0.
- **Lemma 3.3 (approximate maximality, (i)–(iii)).** Uses the infinite right tail (item E4 of `audit_hostile.md`) and the 3^n recursion. Correct.
- **Lemma 3.4 (end bounds, (a)–(c)).** All numeric constants confirmed:
  - w_max/2 = 0.700694 ≤ 0.7007;
  - positive root 0.892534 < 0.893;
  - maxima 0.6007 and 0.8007;
  - grid check of the single-site bound gives at most 1.
- **Lemma 3.5 (the constant c_*).**
  - Identity: 4√s·g′ = √s(1−8z) + 3 + 3z − 8z².
  - The quartic P has four real roots and exactly one, z_* = 0.3406…, in [0,1].
  - g(0) = 0, g(1) = −1/2 and g(1/3) = 0.12181 > 0, so C_R = g(z_*).
  - Squaring is handled correctly: only roots in [0,1] matter, and z_* satisfies the unsquared equation (residual −5·10⁻⁵¹).
  - The script's interval C_R ∈ [0.1218706108374151035821704339075081625196, …5198] lies inside the paper's 38-digit enclosure (lines 402–404), which is correctly rounded outward.
  - Interval branch-and-bound gives max g ≤ 0.121870611837409.
  - Exact certificate: p > 0 on [0,1], with no roots in [0,1] and p(0) = 3721/250000, which gives c_* < 1.122. The minimum of p is about 3.95·10⁻⁵.
- **Theorem 3.6 (B(ii)).** Steps 1–4 are correct:
  - the compact nested sets K^♯_{τ,h} give upper semicontinuity of the maximum;
  - the four window types I–IV are all handled;
  - the conclusion follows from Ψ ≤ Ψ(0) + c_*t.
- **Corollary 3.7.** Crossover at 1.0833864; M(5) < 3.2345, M(10) < 4.1826, M(100) < 11.369. Part (b) via scaling and part (c) (plateau bound) are correct.

### 1.3 Theorem C (lines 107–123, 468–538)

- **Decomposition and telescoping.** The decomposition of q_θ, the telescoping with Φ̃_k = a_k(ca_k + 2ca_{k+1} + 2a_ka_{k+1}), and the exact partial-sum identity with remainder −χ_NΦ̃_N (E1) all have residual 0.
- **Limit N → ∞.** On [0,T] the remainder is O(χ_N) uniformly, the integrated partial sums converge uniformly, and the integrands are dominated. Hence W_χ is locally Lipschitz and the identity holds a.e. Correct.
- **Sign of q_θ.** For θ ∈ [1/2, 1] and x, y ≥ 0, each of the three terms is nonnegative.
- **Corollary 4.2 and Remark 4.3** (ratios below 1/2) are correct. The numerical site ratios 0.3636 and 0.3083 reproduce.

### 1.4 Theorem D (lines 124–139, 540–561)

- **(d).** The source bound and the case analysis give W* = 4F²/c² for θ ≤ 2/3 and W* = F²/(κ(c−κ)) for θ > 2/3. The barrier argument is sound: W_θ is continuous, and W_θ′ < 0 a.e. where W_θ > W*. Also W_θ(0) ≤ m²/(1−θ). Correct.
- **(a)–(c).**
  - The parameter choices check out, and √(e/2) = 1.16582 < 1.2.
  - The cases k = 0, 1, 2 are handled directly. For k ≥ 3 the minimum margin is 0.3896, at k = 3.
  - The conclusion k ≤ 6800 holds (6801 would also do).

  Correct for every measurable forcing with values in [0,1].

### 1.5 Theorem E (lines 141–153, 563–577)

- **(a).** W_{1/2}′ ≤ −cW_{1/2} a.e., and e^{ct}W_{1/2} is locally Lipschitz, so the quantity "decays at least like e^{−ct}" (E7). For general θ the rate is κ.
- **(b).** The wording required by F1 is present verbatim at lines 144–146 and in the abstract:
  - exponential convergence is claimed only on cones j ≤ vt with v < c/ln 2;
  - for j ≤ ct/ln 2 only |u_j − c| ≤ √2·m is claimed.

  The cone speed c(s−1)/ln s, with s = 1/θ ∈ (1,2], is increasing in s, so it is maximal at θ = 1/2 with value c/ln 2. Correct.
- **(c).** With the flat-then-halving weight, W_χ(0) ≤ m²(K+2). For f ≡ 1 this gives u_j ≤ 1 + √(j+2), and the bound 100 holds for j ≤ 9799. Correct.
- **(d).**
  - K → ∞ by monotone convergence.
  - A nonnegative, integrable, Lipschitz function tends to 0; combined with Cauchy–Schwarz, a_j² ≤ (j+1)g, this gives u_j(t) → c.
  - General forcing: 2a_0(f − c²) − ca_0² ≤ (f − c²)²/c.
  - Data above 1 are covered by Theorem A(i), which rests on the scaling lemma (line 573, item E3).

  Correct.

### 1.6 Theorem F (lines 155–170, 579–594)

- The difference identity uses e = u − v, σ = (u+v)/2, and the convention 2σ_{−1}e_{−1} = f − g. The partial-sum remainder is at most 2M³χ_N, and (a) follows as in Step 4 of the proof of Theorem C.
- (b) is the case θ ≡ 1/2. The integrated form (E6) comes from √(E + ε). Correct.

### 1.7 Section 6

- **Proposition 6.1 (wake lemma, lines 600–616).** The sites u_{p+i} solve the chain with forcing u_{p−1}², rescaled by Q.
  - The forcing is extended by 0 past QT, and Theorem A with Proposition 2.3 identifies the two solutions on [0, QT].
  - The bound holds at distance k+1, with k an integer.
  - The consequence uses p = i+1 ≥ 1.

  Correct; the missing steps for C2′ are present.
- **Proposition 6.2 (no-drop contraction, lines 619–637).**
  - The coefficients γ_0, γ_k and γ_K are correct.
  - The boundary term γ_K = σ_{K−1}/2 − σ_{K+1} ≤ 0, because σ_{K+1} ≥ (σ_K + σ_{K−1})/2 ≥ σ_{K−1}/2.
  - The case K = 1 is covered.
  - K → ∞ by monotone convergence.

  Correct (C4(c)).
- **Proposition 6.3 (derivative functional, lines 639–659).**
  - For constant forcing, u_k and z_k = u_k′ are both C¹.
  - Bounds: |z_k| ≤ M², |z_k′| ≤ 4M³, and the derivative terms are at most 2^{−k}·8M⁵.
  - Termwise differentiation is justified by uniform convergence, and the cancellation after the index shift is correct.
  - Z(0) ≤ 2·sup u_j′(0)².
  - The alternative proof (time translates plus dominated convergence) is also correct.

  Correct (C4(d)).
- **Lemma 6.4 (dam regress, lines 663–675).** s_0 is well defined since u_m(0) ≤ 1 < V/2, and u_m(s_0) = V/2 by continuity. Steps (1)–(4) give V³/(16W²). Correct.
- **Proposition 6.5 (records, lines 677–684).** Gives 𝒜 ≥ U²/16; the unaudited U²/8 is not claimed. Correct.
- **Proposition 6.6 (no orthant order, lines 688–711).**
  - Orders defined through φ_j reduce to orthant orders, via sgn(φ_j(a) − φ_j(b)) = s_j·sgn(a − b). No regularity of φ_j is used.
  - The data have entries in {0,1}, and h′(0) = −1 in both cases.
  - h is C¹: at site 0 because the forcing cancels, at site 1 because j ≥ 1.

  Correct. The Kamke remark (line 710) is correctly presented as an instance of the finite-dimensional theorem in [Smi].
- **Proposition 6.7 (ML-T, lines 715–722).** The bound max{2, C + √C} and the converse are correct.

### 1.8 Limit interchanges and measurable forcing

- **Series of weighted and window functionals.** Every series has summable weights or finite windows. Solutions are bounded on compact time intervals (Theorem A), so the partial sums converge uniformly there. Used in the proofs of Theorem 4.1, Corollary 4.2, Theorem F(a) and Proposition 6.2.
- **N → ∞ in partial-sum identities.** Justified by dominated convergence in the integrated form; the resulting identities are claimed only a.e.
- **K → ∞.** Monotone convergence (Theorem E(d), Proposition 6.2).
- **Termwise differentiation** (Proposition 6.3), and **h ↓ 0** in the remark after it (dominated convergence).
- **Suprema over windows (𝒮 and Ψ).** Handled through the Dini lemma with an upper Lipschitz bound, so the supremum never has to be differentiated. Upper semicontinuity in B(ii) comes from the compact nested sets.
- **ε ↓ 0** in Theorem 3.1 and in Theorem F(b).
- **Measurable f** enters only through u_0′ = f − u_0u_1 a.e.
  - Every identity involving u_0 is stated a.e., and each functional is shown to be locally Lipschitz before integrating.
  - Proposition 6.6 uses ũ_0 − u_0, in which f cancels.
  - Lemma 6.4 with m = 0 uses only the pointwise bound on √f.
  - Proposition 6.3 assumes constant f.

No gaps.

### 1.9 Script replay (copies in /tmp)

All four scripts ran with the environment listed in `code/commands.txt`. Every output is byte-identical to the stored `*_output.txt`.

- **`cstar_certify.py`:** the values in §1.2. It also gives w(z_*) = 1.3968227611 and B = 0.732495167974.
- **`identities_sympy.py`:** every residual is 0.
- **`constants_check.py`:**
  - √(e/2) = 1.165822;
  - largest k is 6801, largest j is 9799;
  - maximal cone speed 1/ln 2 at θ = 1/2;
  - θ ≥ 0.342899, with cone speed 1.79041c there;
  - 2√2;
  - the constant 1.83559 for ML-Ψ.
- **`chain_numerics.py`** reproduces every value marked (†):
  - 1.4461429 at j = 10, t = 5.11849;
  - front peak 1.4006910;
  - zero-closure artefact 9.4406 and 8.03·10¹⁸ (N = 30), and 7.7071 and 4.80·10⁹ (N = 60), against ratio 1 for the copy closure;
  - largest step increment of G is +3.5·10⁻¹⁴ (round-off), and H is always decreasing;
  - max 𝒮 = 1.4854.

### 1.10 Labelling of numerics and heuristics

- §7 says the numerics "are evidence only and are not used in any proof" (line 726).
- The remarks in §8 are titled "heuristic", and inline numerical statements are tagged [numerical].
- The question is stated as open (abstract line 36; §1.5).

## 2. Consistency with the verified record (`targets/energy-chain/AUDIT.md`)

| Record item | In the paper | Status |
|---|---|---|
| A0: "existence and uniqueness", not "well-posedness" | Theorem A (line 75), abstract | present |
| A0 blind fix: uniqueness uses the larger of the two bounds | Proposition 2.3 (lines 220–230) | present |
| A/B edits: Lemma 3.3(ii) uses the infinite right tail; sharpness heuristic labelled | lines 356–375; §8 | present |
| F1: cone wording | Theorem E(b) (lines 144–146), abstract | present, verbatim |
| E1: exact partial-sum identity | line 120, Theorem 4.1 | present |
| E2: C2′ "at distance k+1" | Proposition 6.1 (line 606) | present |
| E3: scaling cited for data that may exceed 1 | Theorem E(d) (line 147), proof (line 573) | present |
| E4: one-coordinate argument for C6, no C¹ | Proposition 6.6 (lines 689–707) | present |
| E5: C7 retagged as heuristic | Remarks 8.1–8.3 | present |
| E6: ‖e(t)‖_* ≤ ‖e(0)‖_* + ∫\|f−g\| | Theorem F(b) (line 166) | present |
| E7: "decays at least like e^{−ct}" | Theorem E(a) (line 144) | present |
| Blind C2′: forcing extended by 0 past QT; k an integer | lines 602, 610 | present |
| Blind C4(c): boundary term at K, absorbed since σ_{K+1} ≥ σ_{K−1}/2 | lines 630–632 | present |
| Blind C4(d): C¹ regularity and termwise differentiation | lines 643–651 | present |
| C5: U²/16 (U²/8 unaudited) | line 679 | U²/16 only |
| C6: no C¹ assumption; explicit data in [0,1]^ℕ | lines 689, 696–707 | present, with {0,1} data |
| ML-T | lines 715–722 | present |

**Nothing beyond the record is claimed as proved.** Theorems A–F and Propositions 6.1–6.7 correspond one to one with A0, B1, B2, C1–C6, C2′ and ML-T. There are only two additions:

- an exact Sturm certificate for c_* < 1.122, which independently confirms an already verified bound (replayed here);
- the alternative proof of Proposition 6.3 through Theorem F(b), which `literature.md` row C4 records and which I checked above.

## 3. Quotation, credit and bibliography

### 3.1 Quotation of the problem

- The quote at lines 45–48 is verbatim against the archived page (`data/pdf/W001/unsolvedbody_20080828.html`, Problem 7). This includes the heading "7) L^∞-bound for an energy-preserving chain" and the period that ends the question.
- The archive's capture index lists the capture 20080828193020 cited in [Naz]. The three stored captures are byte-identical.

### 3.2 Nazarov's note [NazK]

- Nazarov's papers page lists the title "Global well-posedness of Katz-Pavlovich dyadic model" and links an "AMS-TeX file" `nets.tex`. The archived copy 20060903140804 matches the citation.
- The model in the note is du_j/dt = A^j u_{j−1}² − A^{j+1} u_j u_{j+1} − δa^j u_j, as stated at line 70.
- The quoted sentence "For A close to 1, the L^∞-norm is not quite the right thing to consider with respect to time because of the 'Gibbs effect'" is verbatim.
- "The note proves its bounds only for large A" agrees with both the note and the page, which says "under the assumptions that a>A^{2/3} and that A is large enough".
- The note's commented preamble shows that it was written for N. Katz.
- The report of Nazarov's C^k result in [KP] and the footnote in [Tao] ("an unpublished argument of Nazarov") are quoted correctly.

### 3.3 Credit, compared against `literature.md`

- **A0 (partly known).** Line 176 credits positivity to [BFM10, Lemma 2.2] and [KZ, Proposition 2.2], and the known unforced finite-energy theory to [BFM10, Corollary 2.4]. Novelty is claimed only for bounded data of infinite energy with forcing, hedged "as far as we can tell". Consistent; see O2 for the scope of Corollary 2.4.
- **C1 (partly known).** At line 178:
  - θ ≡ 1/2 is credited to [BFM10] through Theorem F(b);
  - θ ≡ 1 is credited as the constant-coefficient form of the [CFP2] estimate;
  - novelty is claimed only for general ratios in [1/2, 1] and the decomposition (q).

  Consistent, apart from the range "λ>1" (R1).
- **Theorem F(b) (known from [BFM10]).** The theorem is titled "after Barbato–Flandoli–Morandin", and line 170 cites the proof of [BFM10, Theorem 2.1]. Both match the published text: coefficients 0 ≤ k_n ≤ C2^n, unforced, weight 2^{−i}. Consistent.
- **Theorem E.** Part (a) and the first assertions of (d) are credited as consequences of known identities (lines 153, 180). Novelty is claimed only for the cones in (b) and the site bounds in (c). Consistent with row C3, apart from R1.
- **Kamke.** Proposition 6.6 is presented as an instance of Kamke's sign condition [Smi] (lines 180 and 710) and is not listed as new. Consistent.

### 3.4 Bibliography: all 24 entries correct

Each entry was checked against DOI registry metadata, zbMATH or the primary source:

| Key | Data in the paper | Verified against |
|---|---|---|
| BFM10 | C. R. Math. 348 (2010), no. 9–10, 525–528 | 10.1016/j.crma.2010.03.007; published text |
| BFM | Trans. AMS 363 (2011), no. 4, 1925–1946 | 10.1090/S0002-9947-2010-05302-4 |
| BM | NoDEA 20 (2013), no. 3, 1105–1123 | 10.1007/s00030-012-0200-3 |
| BMR | Nonlinearity 24 (2011), no. 11, 3083–3097 | 10.1088/0951-7715/24/11/004 |
| Bif | Annu. Rev. Fluid Mech. 35 (2003), 441–468 | 10.1146/annurev.fluid.35.101101.161122 |
| Ch | Trans. AMS 360 (2008), no. 10, 5101–5120 | 10.1090/S0002-9947-08-04494-2 |
| CDF | J. Math. Fluid Mech. 25 (2023), no. 3, Paper No. 62 | 10.1007/s00021-023-00799-3 |
| CFP1 | J. Math. Phys. 48 (2007), no. 6, 065503 | 10.1063/1.2395917 |
| CFP2 | DCDS 26 (2010), no. 3, 781–794 | 10.3934/dcds.2010.26.781; published abstract |
| CZ | Proc. AMS 144 (2016), no. 1, 73–85 | 10.1090/proc/12494 |
| DN | J. Appl. Math. Mech. 38 (1974), no. 3, 468–475; Prikl. Mat. Mekh. 38, 507–513 | DOI registry record; zbMATH 0318.76038 |
| DG | Phys. D 111 (1998), no. 1–4, 265–287 | 10.1016/S0167-2789(97)80015-2 |
| FP | CPAM 57 (2004), no. 6, 705–725 | 10.1002/cpa.20017 |
| JL | CMP 337 (2015), no. 2, 1027–1034 | 10.1007/s00220-015-2295-y |
| KP | Trans. AMS 357 (2005), no. 2, 695–708 | 10.1090/S0002-9947-04-03532-9 |
| KZ | IMRN 2005, no. 38, 2315–2339 | 10.1155/IMRN.2005.2315; zbMATH 1109.35083 |
| Mai | Phys. Rev. E 85 (2012), no. 6, 066317 | 10.1103/PhysRevE.85.066317 |
| Naz | web page, Problem 7; capture 20080828193020 | archived capture and capture index (§3.1) |
| NazK | unpublished note `nets.tex`; capture 20060903140804 | archived capture and papers page (§3.2) |
| Ob | Izv. AN SSSR Fiz. Atmos. Okeana 7 (1971), no. 7, 695–704 | not in DOI or zbMATH records; matches the citations in [W] and [CDF] |
| Smi | Math. Surveys Monogr. 41, AMS, 1995 | 10.1090/surv/041 |
| SCOHKH | Stud. Appl. Math. 153 (2024), no. 4, e12767 | 10.1111/sapm.12767 |
| Tao | J. AMS 29 (2016), no. 3, 601–674 | 10.1090/jams/838 |
| W | Proc. AMS 134 (2006), no. 10, 2913–2922 | 10.1090/S0002-9939-06-08293-1 |

Authors and titles match the records for every entry.

## 4. Writing rules and compilation

- **Authorship.** `\author{Paata Ivanisvili}` (line 29), and the PDF metadata author is Paata Ivanisvili. There is no other author, address or thanks.
- **Tool mention.** The acknowledgment at line 815 is the only line in `main.tex`, `code/` and `STATUS.md` that names the tools used. It is the final line of text before the bibliography. No other company or product names appear.
- **Compilation.** I compiled a copy in /tmp with three pdflatex passes. There were no errors, warnings, overfull boxes or undefined references. The result has 23 pages, and its extracted text is identical to that of the stored `main.pdf`.

## 5. Audit trail

- **Read:** `targets/ROLES.md`; `targets/energy-chain/AUDIT.md`, `audit_hostile.md`, `audit_hostile_C.md`, `NOTE.md`, `STATUS.md` and `literature.md`.
- **Primary sources checked:** the archived problem page and the note `nets.tex`; the published C. R. text of [BFM10]; arXiv sources of [CFP1], [CFP2], [KZ], [BM], [BMR] and [Tao]; the published abstract of [CFP2]; a quotation of [KP] through the second author's web page.
- **Scope:** only this file was written in the repository, and no git write command was run. `AUDIT_paper_2.md` was not read; it does not exist at the time of writing. I used no other auditor's scratch files.

## Re-review of the revision

**Final verdict: PASS.**

Both required revisions are made correctly, every other changed passage is correct, and the two changed scripts reproduce their stored output. The revised paper compiles cleanly. No new error was found.

Re-reviewed version:

- `main.tex`: md5 `b7029bb41170705fb21bcfc3c0e6a904`, 939 lines
- `main.pdf`: md5 `230c75d14a48fc22acbbae279a6a9f9b`, 23 pages

I read `REVISIONS.md`. I still did not read `AUDIT_paper_2.md`.

### Scope of the changes

A word-level diff against my copy of the audited `main.tex` (md5 `463501c4…`) shows changes on exactly the 15 lines listed in `REVISIONS.md`: 36, 70, 130, 147, 176, 178, 180, 186, 188, 409, 418, 533, 593, 734 and 806. Nothing else changed. No line was added or removed, so the line numbers in the report above still apply.

### Required revisions

- **R1: done.** Line 178 now reads "for λ=2^{5/2} (the three-dimensional scaling) and data in ℓ²". Line 180 now reads "For λ=2^{5/2} (the three-dimensional scaling), exponential convergence to the fixed point is proved in [CFP2]". No other "λ>1" attribution to [CFP2] remains.
- **R2: done.** Line 36 now reads "a uniform-in-time bound for a window functional", consistent with lines 186 and 788. The one remaining "time-averaged" (line 798) describes the proof method, which is correct.

### Other changed passages

**Remark 8.3 (line 806), rewritten.** The new text is correct. I checked it by hand, in closed form with sympy, and numerically.

- Take the admissible data (c, 0, 0, …), with f ≡ c² and weights θ^k. Then q_θ(c,0) = θc³, q_θ(0,0) = (1−θ)c³ and W_θ(0) = c²θ/(1−θ). So identity (C) gives W_θ′(0) = −2θc³ = −2c(1−θ)W_θ(0).
- The chain gives the same value directly, since u₀′ = u₁′ = c² and u_k′ = 0 for k ≥ 2.
- For constant forcing W_θ is C¹, so evaluating at t = 0 is legitimate.
- Therefore any bound W_θ(t) ≤ e^{−rt}W_θ(0) that holds for all data forces r ≤ 2c(1−θ). For θ < ½ this is smaller than κ = c(1−θ)/θ, so the rate used in the proof of Theorem E(b) is indeed unavailable.
- Such a rate gives cone speed r/ln(1/θ) ≤ 2c(1−θ)/ln(1/θ).
- The function φ(θ) = (1−θ)/ln(1/θ) is increasing on (0,1). Its derivative has the sign of ψ(θ) = ln θ + 1/θ − 1, and ψ decreases to ψ(1) = 0. Hence 2cφ(θ) < 2cφ(½) = c/ln 2 for θ < ½, and c/ln 2 ≈ 1.4427c < 2c.
- Numerically, on the grid θ = k/10⁵ < ½ the maximum of 2φ is 1.4426823 < 1/ln 2.
- At θ = ½ the bound equals c, the rate of Theorem E(a), so the remark is consistent with the theorems.

The old text said that ratios θ < ½ "would give faster cones". That claim was false, and my first audit missed it because I checked only its arithmetic. The rewrite removes the claim, and the remark is still labelled heuristic.

**The other changed lines.**

- **Line 418 (value of B).** Recomputed at 60 digits: B = (1 + √(1+8z_*))/4 = 0.7324951679738421986…, with 2B² − B − z_* ≈ 10⁻⁶². "B = 0.732495…" is correct. Also w(z_*) = 1.3968227611, which confirms "1.39682…".
- **Lines 36 and 130 (6801).** 1 + 1.2√6806 = 99.998 ≤ 100 < 100.005 = 1 + 1.2√6807. So 6801 is the largest admissible site, as `constants_check.py` also prints.
- **Line 734 (u₅₉(60)).** The 60-site chain has sites u₀, …, u₅₉. The stored output gives "N=60 closure=zero: u_{N-1}(60) = 7.7071", so "u₅₉(60) = 7.71" is correct.
- **Line 70 ([BM] and [BMR] ranges).**
  - "λ = 2^β with β ≥ 1 in [BM]" matches arXiv 1201.2693: "for all β≥1 the region A is an invariant region".
  - "β ∈ (2, 5/2] in [BMR]" matches arXiv 1007.3401. Its invariant-region lemma holds "for every β∈(2,5/2] and ν≥0", and its viscous Theorem A begins "Let β∈(2,5/2]".
  - This range is correct, and more accurate than my O1 suggestion "β = 5/2". Only the inviscid Theorem B of [BMR] is at β = 5/2, so my O1 description of [BMR] was too narrow.
  - The paper's λ is the coefficient ratio in its equation (2), so λ = 2^β is the right translation.
- **Line 70 (Nazarov's note).** The new text, "It is formally the case A=1, δ=0 … the note itself assumes A>1 and δ>0", matches `nets.tex` ("Fix A>1 …, a≥1 …, δ>0").
- **Line 176 (H₊).** "With at most finitely many negative entries" matches the definition of H⁺ in [BFM10] and the scope of its Corollary 2.4.
- **Lines 178, 533 and 593 ("c ≤ 1").** Theorem F assumes forcings with values in [0,1], so g ≡ c² is admissible exactly when c ≤ 1. The qualifier is placed correctly at all three lines. The other uses of Theorem F need no qualifier: Theorem E has c ∈ (0,1], and the remark after Proposition 6.3 has c ∈ [0,1].
- **Line 147.** "On the whole region j ≤ ct/ln 2" is correct and keeps the F1 wording.
- **Line 186.** "Appears to be very generous" is correct. The only blemish is cosmetic: "appears" now occurs twice in that sentence.
- **Line 188.** The new sentence names exactly the three scripts that the paper cites (lines 415, 501 and 726).
- **Line 409.** The new description of the root isolation is accurate for the script.

### Scripts

`constants_check.py` and `identities_sympy.py` changed. I re-ran both from a /tmp copy, and both outputs are byte-identical to the stored output files.

- **New heuristic block in `constants_check.py`.**
  - It computes W′/W at (c, 0, 0, …) both from the chain and from identity (C), for c ∈ {1, 0.7} and θ ∈ {0.1, 0.3, 0.45, 0.49}. In every case both equal −2c(1−θ).
  - It checks that 2(1−θ)/ln(1/θ) increases on the grid θ = i/2000 < ½, with maximum 1.442056 < 1/ln 2.
  - The retracted value 1.79041c no longer appears.
- **New block "C6 (Proposition 6.6)" in `identities_sympy.py`.**
  - It uses exactly the {0,1} data of the proof (lines 697 and 703), in all four sign patterns.
  - It asserts that the data are ordered and that h(0) = 0, and gives h′(0) + 1 = 0 with symbolic f.
  - All 73 residuals are 0. The old check is kept, relabelled "not used in the paper".

`cstar_certify.py`, `chain_numerics.py`, their outputs and `commands.txt` are byte-identical to the audited copies.

### Compilation and writing rules

- **Compilation.** I compiled a copy in /tmp with three pdflatex passes. There were no errors, warnings or undefined references, and no overfull or underfull boxes. The result has 23 pages, and its extracted text is identical to that of the stored `main.pdf`. The new Remark 8.3 typesets correctly, on pages 21–22.
- **Writing rules.** `\author{Paata Ivanisvili}` and the PDF author metadata are unchanged. Line 815 is still the only line that names the tools used.

### Remaining items

Nothing is required. The only optional item is the repeated "appears" at line 186.

For this re-review only this section was appended, and no git write command was run.
