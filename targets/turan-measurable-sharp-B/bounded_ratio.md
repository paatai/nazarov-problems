Curated by Paata Ivanisvili

# Item 2: is A = 4 for all ratios and all n? Working notes (started 4:35 PM PT, 29 December 2026)

Known: intervals, all n, all ratios: A = 4 (exact paper, Theorem 3). Measurable E: n = 2 exact; δ → 0, n → ∞: 4 (constructor A, Theorem A′).
Reduction (exact paper, Theorem 6(c), L² form): enough x = 0, |p| < |p(0)| on (0, T].

Open: (a) fixed δ, n → ∞; (b) all n.

## 5:15 PM. First observations

1. *Precision needed.* The constant 4 at ratio r = e^γ/4 has the slack ρ(r)/(4r), 1 − ρ/(4r) ≈ 2e^{−γ}. So for large bounded γ an approximate argument (errors α(L)) cannot give A = 4; one needs an argument in which the factor 4 comes out exactly.
2. *For polynomials the factor 4 has a two-line proof valid at all ratios* (not the Remez inequality): all zeros t_k ∈ [0,T], so |lead|/|p(0)| = Π t_k^{−1} ≥ T^{−m}; Pólya: |{|p| ≤ c}| ≤ 4 (c/|lead|)^{1/m} ≤ 4 T (c/|p(0)|)^{1/m}. So look for a functional 𝓛(p) ("leading coefficient") for exponential sums with (i) |E| ≤ 4 (c/𝓛)^{1/m}, (ii) 𝓛 ≥ |p(0)| T^{−m}.
3. *Fekete reduction* (loses only a factor n): (M) for (Λ, E, T) follows if sup_E|p| ≥ (|E|/4T)^{m}|p(0)| for those p ∈ H_Λ that vanish at m = n − 1 points t_k ∈ E (Fekete points of E for H_Λ). Then p(t)/p(0) = Π(1 − t/t_k)·φ(t)/φ(0), φ(t) = φ_Λ(t, t_2, …, t_n) the unitary (HCIZ) integral. As ∫log|t − t_k|dμ_E ≥ log(|E|/4) (μ_E = equilibrium measure of E), it is enough that ∫log|φ|dμ_E ≥ log|φ(0)| − o(n). (★)
4. The power trick p ↦ p^k needs |kΛ| ≈ k|Λ|, so it works only for n = 2 and progressions. No use in general.

## 6:00 PM. Theorem C (small spread, ALL ratios, constant exactly 4): plan

**Theorem C (aim).** There are absolute κ_0 > 0, C such that for all n, all measurable E ⊂ I and all n-term sums with real frequencies in an interval of length κ_0(n−1)/|I|: sup_I|p| ≤ C n (4|I|/|E|)^{n−1} sup_E|p|.
(The paper turan-small-sets has 4e^{6.3√κ} in place of 4.)

Proof idea. I = [0,1], p(0) maximal, tr Λ = 0. Fekete points t_1..t_n ∈ E of H_Λ; ℓ = Lagrange function with the largest |ℓ(0)|, zeros t' = (t_i), m = n − 1 of them, |ℓ| ≤ 1 on E. ℓ(t)/ℓ(0) = Π(1 − t/t_i)·φ(t)/φ(0), φ(t) = HCIZ integral of (Λ; t, t'). Integrate log|ℓ| against the equilibrium measure μ_E:
 log|ℓ(0)| ≤ m log(4/|E|) − Σ log(1/t_i) − ∫log|φ(t)/φ(0)| dμ_E(t).
*Lemma H (needed):* for κ ≤ κ_0, log|φ(t)/φ(0)| = m[½s²(2t̄t − t²) + O(κ s² t)] + O(1), s² = Σλ_j²/(n m²), t̄ = mean of the t_i. (Second cumulant of the HCIZ integral; the rest from the uniform small-coupling expansion: J. Novak, arXiv:2006.04304 — check the statement: non-vanishing and genus expansion uniformly for complex coupling |z| ≤ ε.)
Then with Jensen Σlog(1/t_i) ≥ m log(1/t̄): the bracket log(1/t̄) + ½s²∫t(2t̄ − t − Cκ)dμ_E is ≥ 0: if t̄ ≥ (1+Cκ)/2 the second term is ≥ 0; otherwise log(1/t̄) ≥ 0.59 > ½s²(1 + Cκ). ∎
No condition on E, no gaps, no loss e^{o(n)}: only the factor Cn.

*5:55 PM. Reference check.* Novak's Theorem 1.4 (arXiv:2006.04304v1) states exactly what is needed (complex z, |z| ≤ ε, spectra ≤ 1, error o(N^{2−2k}) uniform), but the preprint is "preliminary", unpublished since 2020, and its Theorem 4.4 is only sketched. Do not rely on it. Own proof of Lemma H (at the exponential scale, error o(m)):
 (1) *a priori:* if φ has no zeros in |z| ≤ R, then (1/m)log|φ| varies by ≤ C_R/log(1/κ) on |z| ≤ R/2 (growth (F7) up to |z| = κ^{−1/2} + Jensen + Blaschke).
 (2) B(s) = ω(s)·i∫_0^∞ p(τ)e^{−isτ}dτ along the ray where e^{−isτ} = e^{−|s||τ|}: Laplace's method gives B ≠ 0 on C/R ≤ |s|/m ≤ c_1.
 (3) continuity in ϑ for ϑΛ, ϑ ∈ [0,1], zeros t' fixed: winding number of B on the circle is constant = 0, so B has no zeros in |s| ≤ c_1m; then p(z) = (1/2πi)∮B e^{isz}/ω ds ≠ 0 for C ≤ |z| ≤ c/κ by Laplace again; so no zero of φ can enter |z| ≤ R.
 (4) in the limit n → ∞: g = 𝒢_τ(z) + H(z), z = 𝒢_ν(g) + β(g), H = h′ analytic in |z| < R/2, β analytic in |g| < c_1, 𝒢_τ(z) = ∫dτ(t)/(z−t), 𝒢_ν(g) = ∫dν(x)/(g − ix). Moment relations: (1/(k+1))(1/2πi)∮ g^{k+1} dz = i^k∫x^k dν (k ≥ 0). Linear part gives H = −s²(z − t̄) + O(κs²).

*5:31 PM: numerical check of the second-order formula* (`code_B/hciz_check.py`, n = 8, 14, 20, κ = 0.3, 0.6, 1.2, random Λ and zeros): the ratio of (1/m)log|φ(t)/φ(0)| to ½s²(2t̄t − t²) is (n−1)/(n+1) within 1–2 %, even for κ = 1.2. So Lemma H is right and κ_0 is not tiny in practice.

## 5:50 PM. Route chosen (answer to the coordinator's message of 5:31 PM)

Target (T): rate ≤ log ρ(|I|/|E|) (interval of the same measure), all ratios. **Route: Fekete points of E for H_Λ + the unitary (HCIZ) integral; the zero measure τ of the Lagrange function is compared with the equilibrium measure of E.** It never uses the potential theory of E as an upper bound for the growth (which is false, periodic sets), only ∫∫log|t − z| dμ_E dτ ≥ log(|E|/4).
* It should give (T) completely when the frequencies lie in an interval of length κ_0(n−1)/|I|, κ_0 absolute, for ALL measurable E and ALL ratios (Theorem C below; being written).
* *Where it stops:* when φ = φ_Λ(·, t') gets zeros near I (possible from κ ≈ 1 on; for progressions κ = 2π means period = |I|). Then p has more than m zeros in I, and Pólya's inequality must be applied to each group of zeros separately (as for progressions).
* Remark on the exact conjecture sup_I|p| ≤ T_{n−1}(2|I|/|E| − 1) sup_E|p|: it is FALSE for every n ≥ 3, already for intervals (paper turan-constant, Proposition H, r close to 1). The exact form that survives is the L² statement (X), or (4|I|/|E|)^{n−1}.
* (T) for all spreads and |I|/|E| → 1 contains problem N234 (open for unbounded spread), so (T) in full is at least as hard as N234.

*6:01 PM.* Theorem C is written completely in `theoremC.md` (Sections C.1–C.7). Zero count (`code_B/zero_count.py`): for κ ≤ 1 exactly m zeros in |z| ≲ 1/κ; for two clusters of frequencies and κ ≥ 2 extra zeros appear near I.
Next steps (plan, being written as C.8, C.9):
* **Theorem C′**: E ⊂ V ⊂ I, spread ≤ κ_1m/|V|, I arbitrary: rate ≤ log ρ(|I|/|E|). For a base point at distance X|V|, X ≥ X_2, bound (3.2) along the horizontal line Im σ = a, a ≈ 1/(X + t̄): |σ − x| ≥ a and the gain ½∫log(1 + (ξ−x)²/a²)dν ≥ c log(X_2)(ξ² + s²) beats the errors C(ξ² + s²) of b and h. So even the rate ≤ G_E(x) (Green function of E) holds for far base points.
* **Theorem D**: for every η > 0 there is δ_0(η): for |E|/|I| = δ ≤ δ_0 and spread ≤ m δ^{−1+η}/|I| the constant is exactly 4 (no 4 + η, no loss) for n ≥ n_0(δ). Proof: near-extremal ⟹ (constructor A) one centre y, frequencies concentrated (all but o(m) in an interval of length o(m)); eliminate the o(m) others at the crude cost e^{o(γ)m}; then Langer's lemma leaves no zeros for a second cluster, so |E ∖ V| ≤ e^{−3γ} for a short interval V, and Theorem C′ on V gives |E ∩ V| ≤ 4e^{−γ}/(1 + e^{−γ})² + o(1); the slack 8e^{−2γ} beats e^{−3γ}.

*6:25 PM.* C.8 (Theorem C′) and C.9 (Theorem D) are written in `theoremC.md`. Theorem D has the restriction spread ≤ (n−1)(|I|/|E|)^{1−ϵ}/|I|; the problem beyond it are few outliers with |λ| ≈ m/|E|.

**A better test measure.** Let χ : [0,|E|] → E be the monotone measure preserving map and μ = χ_*(arcsine law of [0,|E|]). Then ∫log|t − z|dμ(t) ≥ log(|E|/4) for ALL z ∈ ℂ (|χ(x) − χ(x′)| ≥ |x − x′|), and μ(F) ≤ C(|F|/|E|)^{1/2} for F ⊂ E. So weak type estimates can be integrated without loss of measure.

**Idea for all ratios and all n (induction by removing an extreme frequency).** (K-ratio) Is min_{λ = λ_max, λ_min} K_{Λ,E}(0,0)/K_{Λ∖λ,E}(0,0) ≤ (4T/δ)²? It would give K_{Λ,E}(0,0) ≤ δ^{−1}(4T/δ)^{2(n−1)}, that is A = 4 for all n. For progressions removing an extreme frequency gives exactly the n = 2 inequality; middle frequencies are worse. To be tested numerically (n = 3, 4, 5).

*6:35 PM. Result of the test of (K-ratio)* (`code_B/kratio.py`): n = 2: sup = 0.75, n = 3: sup = 0.9375 (exactly the coalesced values c_{n−1}/c_{n−2}, c_k = (2k+1)C(2k,k)²16^{−k}); but n = 4: 1.0557 (two double frequencies at distance 4.67/T, E a tiny interval), and for n = 6 it is unbounded (0 can be a node of H_{Λ∖λ}). With sup_{x∈[0,T]}K(x,x) for Λ∖λ the failure is only by a bounded factor, but it does not disappear: for two clusters the growth *per degree* increases when n grows with Λ fixed. So no step by step induction with the constant 4; a potential function would be needed. [failed]

*Removing extreme frequencies when κ is large.* With X = p′/p − iλ_e, λ_e the extreme frequency for which |Im X(0)| ≥ S/2: one step costs ∫log|X|dμ − log|X(0)| ≤ log(C_μ(1/π + 2/κ)T/|E|) (Langer: ≤ m + ST/2π zeros; weak type (1,1) with constant 4, or 2 for real zeros). For κ → ∞ this is < log(4T/|E|) if C_μ < 4π. For the Lebesgue measure on E C_μ = 4e (fine), but then the base case has 4e^{η} instead of 4. So "(T) for κ ≤ κ_*" would give A ≤ 5.9 for all κ, not 4. [partial, not used]

*Improvement of Theorem C:* all relations hold for finite n with errors O(1/m), so the loss is only a factor Cn: sup_I|p| ≤ Cn(4|I|/|E|)^{n−1}sup_E|p| for every n. Being put into `theoremC.md`.

*6:36 PM. Plan for Theorem D without a restriction on the spread* (constant exactly 4 for |E|/|I| ≤ δ_0, all real frequencies). Steps 1–3 of C.9 hold for all spreads: E ⊂ V up to e^{−3γ}, |V| ≤ 10e^{−(1−2κ′)γ}, all but o(m) frequencies in [−cm, cm].
 (i) Cut Λ at K ≈ e^{(1−3κ′)γ}: Λ_3 = {|λ| > Km}, o_3 = |Λ_3|. By pigeonhole over the scales K the number of frequencies near the cut is ≤ γ^{1/2}o_3 + e^{−2γ}m.
 (ii) Test measure μ′ = (φ^{−1})_*(harmonic measure from x of the interval of length |E_V| at the far end), φ(t) = T − |E ∩ [t,T]|: ∫log(|t − z|/|x − z|)dμ′(t) ≥ −log ρ(T/|E_V|) for ALL z ∈ ℂ (replace z by x + |z − x| and use |φ(t) − φ(z)| ≤ |t − z|, φ(z) ≥ z), and μ′(F) ≤ C(|F|/|E_V|)^{1/2}. So f = A_3(D)p satisfies ∫log|f|dμ′ ≤ −γm + 4κ′γo_3: no loss of measure.
 (iii) p_3 = the part of p with frequencies in Λ_3 is tiny at x (order o(m), and small on E because p_c is ≤ e^{−(1−3κ′)γm} on V).
 (iv) needed: Theorem C′ in the integral form log|f(x)| ≤ ∫log|f|dμ′ + (order of f)·log ρ for f ∈ H_{Λ_c} with arbitrary zeros: every zero missing from V costs at most C and gains ≥ κ′γ; the relations of C.5, C.6 with d zeros of B inside |s| < q_0m have an extra error O(d/m).
 Then γ ≤ (1 − θ_3)log ρ + 5κ′γθ_3 + …, and the slack log(4/δ) − log ρ ≈ 2e^{−γ} absorbs the rest.

*6:45 PM. The plan works: Theorem D for ALL real frequencies.* Main points found:
 (1) Instead of the integral form of C′ for general f use *weighted Fekete points*: after the elimination of the far frequencies (|λ| > Km, K = e^{(1−4κ′)γ}, o_3 of them) |f| ≤ e^{−γm + 7κ′γo_3} on E_g, |f| ≤ e^{−γm + 3γo_3} on E′_0 ∖ E_g, |E′_0 ∖ E_g| ≤ 2e^{−κ′γ}|E_0|, |E_0 ∖ E′_0| ≤ 2e^{−2γ}|E_0| (the mean of Σlog(1 + X_i) over a set F of relative size ε is ≤ o_3(4κ′γ + log(1/ε) + C)). Fekete points with the weight 1 on E_g, e^{−3γo_3} on the rest give ℓ with N zeros in E′_0 and log|ℓ| ≤ 3γo_3·1_{bad}; tested against μ′ the bad set costs only 3γo_3·C e^{−κ′γ/2}.
 (2) *Lower bound for f:* maximise |f_i(t)|e^{mW(t)}, W = −log d(t) + smooth penalties at d = d_0 = e^{−γ/4} and d = 2, d(t) = distance to the far end of V. At a maximum point t_0 the function is controlled on both sides by a C^{1,1} weight, so |f_i′(t_0)/f_i(t_0)| ≤ Cm(1/d_0 + K_l) + tiny ≤ |μ|/4 for the next eliminated μ; hence one elimination lowers the maximum at most by the factor 3/4. Total cost o_3·log(4/3).
 (3) *The part of f_i with frequencies > K_lm, K_l = e^{γ/2}, is ≤ e^{−γm/3} on [−1,2]* (eliminate it, use Nazarov's lemma on the interval of length ≈ 1/K_l around V, go back by a contour integral, then Nazarov's lemma for o(m) terms).
 (4) Balance: 0 ≤ −o_3γ(¾ − 7κ′) + 2o_3 − 0.7e^{−γ}m + C log m, a contradiction for all o_3 ≥ 0.

## 7:10 PM. Summary: which route, where it stops

*Route:* Fekete points + zero counting + resolvent polynomial B (small spread), elimination of far frequencies with an absolutely continuous test measure (small sets), removal of extreme frequencies with harmonic measure (well spread frequencies). Final texts: `constructor_B2.md` (Theorems C, C′, D), `constructor_B3.md` (Theorem E). This file is only the working diary.

*What is proved of (T)* (constant 4, all measurable E):
| frequencies | ratio δ = |E|/|I| | loss | where |
|---|---|---|---|
| in an interval of length κ_0(n−1)/|I| | all | Cn | Theorem C |
| in an interval of length κ_1(n−1)/|V|, E ⊂ V ⊂ I | all | Cn^{3/2} | Theorem C′ |
| all real | δ ≤ δ_0, n ≥ n_0(δ) | none | Theorem D (conditional on A′) |
| at most η_1(n−1) in each interval of length K_1(n−1)/|I| | δ ≤ ½ | gain e^{−c_1n} | Theorem E |

*Where it stops:* δ_0 < δ < 1 and a fixed proportion of the frequencies, but not almost all, at the scale (n−1)/|I|. There p can have more than n − 1 zeros near I; the best known competitors have 8/π (two-sided) in place of 4, so a crude but uniform bound with a loss of a factor 1.5 per degree would be enough. We have none: (T1), (T2) alone give 6.28 for two intervals; removing extreme frequencies costs 4e^{0.5}(2/κ + 1/π) or more.

*Check of Proposition C8* (`code_B/prop_c8.py`, n = 8, 14, κ = 0.1, 0.3, 1, X = 3 … 2000): (1/m)[log|φ(−X)| − mean of log|φ| over [0,1]] is negative in all 60 cases (−0.005 … −7), as (8.0) predicts.

*All n (question (b)):* no power trick (n = 2 and progressions only); induction by one frequency with the constant 4 per step fails for n = 4 (factor 1.056) because the growth per degree of two clusters increases with n. The exact statement for all n remains (X).
