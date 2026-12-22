Curated by Paata Ivanisvili

# N148, hostile audit A of `targets/beurling-sharp/constructor_A.md`

Audited file: md5 `4e77d7081b645e1c95d400187c09113a` (unchanged during the audit). Monday 21 December 2026, started 16:54 PT; first version with verdicts saved 17:09 PT, this version 17:22 PT. Blind reconstruction not opened.

Notation: [BC] = `targets/beurling-constructive/constructor_A.md`; [BNS] = the source (part II, arXiv:math/0301217); [NSV] = part I (arXiv:math/0208233). Both papers were opened (TeX of the arXiv versions).

---

## 1. Verdicts

| Item | Verdict | Novelty |
|---|---|---|
| Lemma 2.1 (disc lemma) | VALID | method known: two constants with the equilibrium measure of the set; the same comparison is in our solution of N146 |
| Theorem 1(a), (b) | VALID | NEW AS FAR AS WE CAN TELL as an inequality with explicit threshold for all N, s. (a) is a quantitative form of the comparison lemma [BNS, Section 3] |
| Lemma 4.1 | VALID | elementary |
| Theorem 2 (upper bound under (R)) and its Remez form | VALID | **KNOWN IN SUBSTANCE.** It follows from Theorem B of [NSV] and Bernstein's inequality for *every* sequence with (R); full proof in Section 3. New are the direct proof and the formulation by S |
| Theorem 3 (lower bound under (R')) | VALID | NEW AS FAR AS WE CAN TELL. It shows that the exponent in Theorem B of [NSV] is of the right order for these classes, up to the constant in the defining sum |
| "log(1/M(Λ)) ≍ Λ/Λ_*" (Section 1) | MISLEADING, fix F1 | |
| Corollary 4 | VALID | known in substance (Bang's theorem = [NSV, Theorem A]) |
| Theorem 5 | VALID | rate NEW AS FAR AS WE CAN TELL; it is not the sharp rate for n′/n > m^{−1/2} (Section 6) |
| Corollary 6 = Theorem A of [BNS] | VALID; hypotheses agree with the source | KNOWN (this is its purpose) |
| Proposition 7 | VALID | = (1.1) of [BC], second proof (not constructive) |
| Section 9: interval, examples | VALID WITH FIX F2 | |
| "In which sense this is a sharp form" | VALID WITH FIXES F1, F3, F4, F5 | |

No mathematical error was found. All fixes concern wording, credits and the claim of sharpness.

**Recommended label: SOLVED, in the sense printed in Section 5.** If the label SOLVED is reserved for a two-sided bound for each single sequence, irregular ones included, then it is PARTLY SOLVED, and exactly this is missing for small level sets.

---

## 2. Fixes (all minor; exact replacement texts)

**F1 (the symbol ≍, end of the paragraph after Theorem 3).** Λ₀ (S = large constant) and Λ₁ (S = small constant) need not be comparable: for λ_n = βn, Λ₀/Λ₁ = e^{C/β}; for n/log n it is a power of n₀. So "≍" is wrong as usually read. Replace "So, if (R) and (R′) hold, ... the lower bound with a small one." by
> Let M(Λ) be the supremum of |E_Λ(f)| over all admissible f. If (R) and (R′) hold, S(Λ₀) ≥ C and S(Λ₁) ≤ c₃, then cΛ/Λ₀ ≤ log(1/M(Λ)) ≤ Λ/Λ₁ for all Λ ≥ Λ₀. So M(Λ) decreases exponentially in Λ, and the rate is 1/Λ_*, where S(Λ_*) = const; it is determined up to the value of this constant. A change of the constant may change Λ_* by a large factor (e^{C/β} for λ_n = βn, a power of n₀ for λ_n = n/log n). If S(5) > c₃, then n₀ ≤ 10/c₃, and cos^{2n₀}(x/2) gives log(1/M(Λ)) ≤ Λ/(2n₀).

(Check of the last sentence: S(5) ≤ 5·2/n₀; |{cos^{2n₀}(x/2) ≤ e^{−Λ}}| ≥ 4e^{−Λ/(2n₀)}.)

**F2 (interval).** Replace the last line of Section 1 by
> Theorems 2 and 3, Corollary 4 and Proposition 7 hold for C[−1,1] and algebraic polynomials after a change of constants (Section 9). Theorems 1 and 5 hold there if the length |B| of a set B ⊂ [−1,1] is replaced by 2∫_B dx/√(1−x²); for the length itself one loses by (7.1).

Reason: (7.1) loses a square root near ±1, so "everything" is not correct word for word (Theorem 5 on the interval needs m ≤ cβ⁴ and has m^{−1/4}).

**F3 (credit for Theorem 2).** Add after Theorem 2:
> Theorem 2 is known in substance. By Bernstein's inequality an admissible function belongs to a regular Denjoy–Carleman class whose Bang degree is less than Λ₀ if S(Λ₀) ≥ C(A), and Theorem B of part I (see also its Corollary 5.5.1) gives the Remez form with a constant C(A) in place of C′ in the base. New are the proof without derivatives, from an inequality that holds for all sequences, and the lower bound of Theorem 3.

Replace item (1) of the last section by
> (1) For sequences with (R) and (R′) the bound for |E_Λ(f)| is two-sided for all Λ ≥ Λ₀, in the sense stated after Theorem 3. The upper bound has the order of Theorem B of part I and follows from it; the lower bound is new as far as we can tell.

**F4 (sharpness for lacunary sequences).** Replace in item (2) of the last section "with an explicit rate (Theorem 5)" by
> with an explicit rate (Theorem 5); we do not claim that the rate is sharp.

It is not: see Section 6.

**F5 (method, item (4) of the last section).** Replace "(4) All three follow from one inequality" by "(4) The upper bounds in (1)–(3) follow from one inequality" (the lower bounds do not). Add at the end of item (4):
> The proof of Theorem 1 uses potential theory (equilibrium measure, maximum principle), not constructive function theory. The proof of Beurling's theorem by constructive methods is the one in [BC].

**F6 (credit for the method).** Add to Section 2:
> The comparison of log|P| with the potential of the equilibrium measure of the small set is the classical two-constants argument. The source suggests potential theory for the comparison of two levels (Section 6.2 there), and the same argument was used in our solution of that problem (N146).

**F7 (small points, no consequence for the proofs).**
- After Proposition 7 add: "Here log⁺log t = max(0, log log t) for t > e and log⁺log t = 0 for t ≤ e."
- Section 7, replace "contribute at least β/4 for every j" by "contribute at least β/4 for every j, because Σ_{k=n}^{2n}k^{−2} ≥ 1/n − 1/(2n+1) > 1/(2n)". (The bound 1/(4n) of Section 6 would give β/8 only.)
- Section 5, replace "(the smallest value is at ε_j = 1, t_j = 5)" by "(q_j increases with t_j and decreases with ε_j, and 79/14 is its value for ε_j = 1, t_j = 5; here t_j ≥ 80)".
- E_n(f) (error of approximation) and E_s(f) (level set) are written with the same letter. Write L_s(f) for the level set throughout, as in the sheet text.

---

## 3. Theorem 2 follows from Theorem B of part I

**Theorem B of [NSV], exact form.** Let A*: [1,∞) → (0,∞) be nondecreasing and C¹, M₀ = 1, M_j = M_{j−1}A*(j), γ = sup_{s≥1} sA*′(s)/A*(s), Γ = 4e^{4+γ}. If g is real, ‖g^{(j)}‖_{[0,1]} ≤ M_j for all j ≥ 0, and 𝔫 is the largest N with Σ_{log(1/‖g‖)<j≤N} M_{j−1}/M_j < e, then ‖g‖_{[0,1]} ≤ (Γ/|E|)^{2𝔫} sup_E|g| for measurable E ⊂ [0,1]. No quasianalyticity is assumed.

**Claim.** Let λ satisfy (R), a = 4 log A, and let f be admissible. There are C₁, C₂ depending on A only such that S(Λ₀) ≥ C₁ implies 1 ≤ (C₂/|E|)^{Λ₀/a} sup_E|f| for all measurable E ⊂ 𝕋, |E| > 0. Moreover, S(Λ₀) ≥ C(A) implies |E_Λ(f)| ≤ e^{−Λ/Λ₀} for all Λ ≥ Λ₀, that is, Theorem 2 with c = 1.

*Proof.* (i) *Derivatives.* Let s_i = 5·2^i, N_i = N(s_i) (N₀ = n₀, N_{i+1} ≤ AN_i), P_i ∈ 𝒯_{N_i}, ‖f−P_i‖ ≤ e^{−s_i}. By Bernstein's inequality, applied to P₀ and P_{i+1}−P_i, ‖f^{(j)}‖ ≤ 2n₀^j + 2Σ_{i≥0} N_{i+1}^j e^{−s_i} for j ≥ 1. Let i(j) be the first i with s_i ≥ aj. The terms with i < i(j) add up to at most 0.007·N_{i(j)}^j. For i = i(j)+r, r ≥ 0, N_{i+1}^j e^{−s_i} ≤ N_{i(j)}^j A^{j(r+1)−4·2^r j} ≤ N_{i(j)}^j 8^{−2^r}. So ‖f^{(j)}‖ ≤ 3N_{i(j)}^j. As s_{i(j)} ≤ 2aj (note 2a > 5), we get ‖f^{(j)}‖ ≤ 3B(j)^j with B(t) = N(2at), t ≥ 1.

(ii) *A regular class.* B is nondecreasing and B(2t) ≤ AB(t). Let B₁(t) = ∫₁²B(tu)du, B₂(t) = ∫₁²B₁(tu)du. Then B₂ is C¹ and nondecreasing, B ≤ B₂ ≤ A²B, and tB₂′(t) = 2B₁(2t) − B₁(t) − B₂(t) ≤ 2A²B₂(t). Let α = log₂A and A*(t) = 2πAe^α B₂(t). For i ≤ j, B(j) ≤ A(j/i)^α B(i); so Π_{i≤j}B(i) ≥ B(j)^j A^{−j}(j!/j^j)^α ≥ B(j)^j(Ae^α)^{−j}, and M_j = Π_{i≤j}A*(i) ≥ (2π)^jB(j)^j. Let f(x*) = e^{iθ} be a value of modulus 1 and g(t) = ⅓Re(e^{−iθ}f(2πt)), 0 ≤ t ≤ 1. Then ‖g‖ = 1/3, ‖g^{(j)}‖ ≤ M_j for all j ≥ 0, and γ ≤ 2A². Theorem B gives 1 ≤ (2πΓ/|E|)^{2𝔫}sup_E|f|, Γ = 4e^{4+2A²}.

(iii) *The Bang degree.* min(λ_n,Λ) = |{s ∈ (0,Λ) : N(s) ≤ n}| with N(s) = n₀ for s ≤ 5. So S(Λ) ≤ ∫₀^Λ Σ_{n≥N(s)}n^{−2}ds ≤ 2∫₀^Λ ds/N(s), and for integers J ≥ 2, S(2aJ) ≤ 4a∫₀^J dt/N(2at) ≤ 4a(2 + Σ_{j=2}^{J−1}1/B(j)). Let C₁ = 4a(2 + 2πA³e^{1+α}), S(Λ₀) ≥ C₁, J = ⌈Λ₀/(2a)⌉. Then Σ_{j=2}^{J−1}1/A*(j) ≥ (2πA³e^α)^{−1}Σ_{j=2}^{J−1}1/B(j) ≥ e. As log(1/‖g‖) = log 3 ∈ (1,2), this says 𝔫 ≤ J−2 < Λ₀/(2a). This is the first claim with C₂ = 2πΓ.

(iv) *The form of Theorem 2.* By (iii), |E_Λ| ≤ C₂e^{−aΛ/Λ₀} for all Λ > 0. Let K = log C₂ and C(A) = C₁ + log K + 3. Since S(Λ₀) − S(Λ₀/K) ≤ Σ_{Λ₀/K<n≤Λ₀}1/n + Λ₀Σ_{n>Λ₀}n^{−2} ≤ log K + 3, S(Λ₀) ≥ C(A) allows Λ₀/K in place of Λ₀. So |E_Λ| ≤ exp(K − aKΛ/Λ₀) ≤ e^{−Λ/Λ₀} for Λ ≥ Λ₀ (a > 2.7, K > 1). ∎

(The derivative bounds, the product bound and the comparison with S were also tested numerically for βn, n/log n, 7√n, ∞: `check_partI_and_lacunary.py`.)

*Consequences.* (1) For sequences with (R) the upper bound is not new; the authors of the source knew it in the language of derivatives. They write about [NSV, Corollary 5.5.1], which is the same statement solved for ‖f‖, that it is new "already in the logarithmic Denjoy–Carleman class". (2) No convexity of λ in log n is needed for this; (R) is enough. (3) What [NSV] does not contain: the lower bound (Theorem 3), and anything for sequences without (R).

---

## 4. Line-by-line check

**(BW), (Cap).** Correct. Ransford: Theorem 3.3.4 (Frostman), Theorem 5.3.2(c) (capacity ≥ length/4). Sign: his potential is −p_ν, so p_ν ≤ log(1/cap K) ≤ log(4/a) everywhere.

**Lemma 2.1.** v = log|P| + κ(p_ν − log(2/h)) is subharmonic in D∖K because p_ν is harmonic off K, and bounded above. *At K*: p_ν ≤ log(4/a) holds at every point of ℂ, so limsup v ≤ log 2 − Λ + κlog(2h/a) = Nh at *every* point of K; no exceptional set and no regularity of K is needed, and it is the upper bound for p_ν that is used with κ > 0. *At ∂D*: |z−w| ≥ h−b ≥ 3h/4, so p_ν ≤ log(2/h). *At y*: |y−w| ≤ b gives the lower bound p_ν(y) ≥ log(1/b); y ∉ K since 2e^{−Λ} < e^{−s−1}. All directions are right. b = h/4 gives log(h/(2b)) = log 2 > 0. The quotient (Λ−log 2+x)/(s+1.01+x) is nonincreasing because Λ − log 2 ≥ s+1.3 > s+1.01; at x = εs/4 ≥ Nh it is ≥ p. Complex P: log|P| is subharmonic for entire P; nothing else is used. K is lifted to ℝ with an arc of length ≤ h/4.

**Theorem 1.** p ≤ 1: x = 2|E_s|/h ≤ 1/2, so x^p ≥ x; correct. For p > 1, Λ > s+3, hence E_Λ ⊂ F ⊂ E_s. |P|² − e^{−2s−2} is a real trigonometric polynomial of degree ≤ 2N, not zero because ‖P‖ > e^{−s−1}; so F has finitely many components. Components that are points, or with |E_Λ∩H| = 0, contribute nothing to |E_Λ|. |P| = e^{−s−1} at end points of H since F ≠ 𝕋 is closed. Σ|H|^p ≤ (Σ|H|)^p needs p ≥ 1; it is used only then. |E_s| = 0 gives |E_Λ| = 0. (b): p ≥ 2 forces Λ > s+3. Both alternatives are right: 2h·8^{−p} ≤ h/32.

**Lemma 4.1.** N′(s) ≥ max(N(s), s). The blocks N′(s_k) ≤ n < N′(s_{k+1}), k ≤ K (the last block extended to infinity) cover all n with μ_n ≥ 5, because μ_n ≤ n < ∞; this is where λ_n > n and λ_n = ∞ are harmless. If N(s_{k+1}) = ∞ the next blocks are empty and h_k = 0. For Λ < s₁ only k = 0 occurs and S ≤ 42. One can take C₀ = 2048. Tested on 3000 irregular sequences (largest quotient 0.13).

**Theorem 2.** Step 1: the sum telescopes, 2π ≥ c₁Σh_k ≥ 8π; if no k with s_{k+1} ≤ Λ₀ exists, S(Λ₀) ≤ C₀ < C(A). Theorem 1(b) is applied with N = N(s_{k+1}) < ∞ and p_k > 5. Step 2: g₀ ≥ h_k/A₁, θ₀ ≤ 2A₁c₁ = 1/(4eA₁) = e^{−L−1}; g_{j+1} ≥ g_j/A₁. (5.1) is used only if θ_j ≤ 1/2, and the induction gives x_j ≥ Q_j ≥ 1 > log 2. G_j = 0 means x_j = ∞, consistent. The factors q_i/16 are < 1 and the product over all i is ≥ c₂ = 0.20 since t_i ≥ 80·16^i. Quantifiers: c₁, C depend on A only; c₂, c are absolute. Remez form: C′ absolute, all cases covered (σ = 0, Λ < Λ₀, |E| up to 2π).

**Theorem 3.** Reduction: λ′ = max(λ, n/M) keeps (R′) because A ≥ 2, keeps n₀, and S′(Λ₁) ≤ c₃ + o(1). min(m,n) ≤ 4nS ≤ 8c₃n < n forces m ≤ 8c₃n; so 5 ≤ 8c₃n₀ and Λ₁ ≤ N₁/(25K). [BC, Theorem 2(a)] is stated for λ with values in [5,∞] and Λ ∈ [5,∞], so λ* = ∞ from N₁ on is allowed; its proof then takes the partial sum of degree N₁−1. Hypothesis: Σmin(λ*_n, KΛ₁, n)/n² ≤ KS(Λ₁) ≤ 1/100. T: X ~ Bin(4d−1, cos²(x/2)), Hoeffding with deviation ≥ d+1/2; T ≤ 2^{4d−1}(1−y)^d; degree 4d−1 < N₁ (12/25 < 1). Admissibility for *all* n ≥ n₀: n₀ ≤ n < N₁ (4e^{−Kλ_n} ≤ e^{−λ_n}), N₁ ≤ n ≤ 2N₁−2 (λ_n ≤ A²λ_{N₁−1} < A²Λ₁, here N₁−1 ≥ n₀ is needed and holds; f−g/ρ is what is estimated, g ∈ 𝒯_{N₁} ⊂ 𝒯_n), n ≥ 2N₁−1 (E_n = 0). Level sets: 2d ≥ 4KΛ₁ ≥ Λ₁. All constants confirmed.

**Corollary 4.** Correct; the bracket needs S(∞) > C(A), which gives a finite Λ₀.

**Theorem 5.** s = max(ℓ, 8n′m^{1/2}) ≤ Λ/8 ≤ n′/4, h = s/(4n′) ≥ 2m^{1/2}, 2|E_s|/h ≤ m^{1/2}, p ≥ Λ/(3s) (0.975/2.8 > 1/3). Correct. n enters only through ℓ ≤ 2n.

**Corollary 6 against the source.** [BNS], Theorem A, verbatim: "Suppose f is a Bernstein quasianalytic function satisfying condition (1.1) with sufficiently lacunar sequence {n_j}: lim n_{j+1}/n_j = +∞. Then lim |log m_f(E*_{n_{j+1}}(f))| / |log m_f(E*_{n_j}(f))| = +∞", where (1.1) is E_n(f) ≤ e^{−βn}, n ∈ {n_j}, for some β > 0, m_f(t) = |{x ∈ [−1,1] : |f(x)| ≤ t}| and E*_n(f) = max(E_n(f), e^{−n}). Corollary 6 has the same hypotheses. Its extra condition m_f(E*_{n_j}) > 0 is implicit in the source: if m_f = 0 for one j, it is 0 for all larger j and the quotient is not defined. Normalization: ℓ_j = log(‖f‖/E*_{n_j}) ∈ [βn_j/2, 2n_j] for large j; ℓ_j is nondecreasing; m̃_j → |{F = 0}| = 0. Passage to the interval by (7.1): log(1/m_j) ≤ 2log(1/m̃_j) + C. Correct.

**Proposition 7.** Type I: telescoping, 64π. Type II: Y > 32, X ≤ Y^{1/2} in both cases; for two consecutive type II indices of one dyadic class, G_{k_{l+1}+1} ≥ G_{k_l} needs only k_{l+1}+1 ≤ k_l, so levels of other classes or of type I in between do no harm; Y_{l+1} ≤ 2X_l ≤ Y_l^{3/4} since 2 < 32^{1/4}; Y₁ ≤ 1/a. The count r ≤ 1 + C log⁺log(1/a) is uniform in the class and in finite subsets, so Λ = ∞ is allowed. Correct.

**Examples.** (i)–(iii) recomputed; correct. A = 2, 3, 4 works for βn, n/log n, K√n.

**Numerics (evidence only).** `check_two_levels.py`: 1048 admissible tests of (a) and 1511 of (b) for products of sines with multiple and clustered zeros, with the worst perturbation of size e^{−Λ}: no violation (largest log-ratio −1.8; smallest quotient in (b) 1.54). `check_counting.py`: Lemma 4.1, the constants of Section 5. `check_theorem3.py`: the factor T for d = 80, 81, 120.

**Theorem 2 against known extremal functions.**
- λ_n = ∞ for n ≥ n₀: S(Λ) = log(Λ/n₀) + O(1), Λ₀ = Cn₀, and |{cos^{2n₀}(x/2) ≤ e^{−Λ}}| ≈ 4e^{−Λ/(2n₀)}: Remez's inequality with the right order.
- λ_n = βn: Λ₀ = βn₀e^{C/β}. A function with these errors is at most (C/β)e^{βn₀/2} in the strip |Im z| < β/2, and the harmonic measure of a small set E seen from distance ≤ π is e^{−O(1/β)}/log(1/|E|): the two-constants theorem gives the same.
- λ_n = n/log n: Λ₀ = n₀^C. The Bang degree of the Denjoy class A(j) = j log(ej) is also a power of the starting index [Rainer, arXiv:2606.08183, Proposition A.3].
- λ_n = K√n: the flat function e^{−b/|sin(x/2)|}, divided by its maximum e^{−b}, has E_n of the order exp(b − c√(bn)) (saddle point heuristics). It is admissible only if b ≥ c′K² and b ≤ c²n₀, that is, only if K² ≤ C′n₀. This agrees with Theorem 2, which excludes zeros of infinite order for K² ≥ C″n₀ (Λ₀ = Cn₀).

---

## 5. Is "sharp form" fair, and the label

The source, verbatim: "Beurling's proof uses the Laplace transform combined with the harmonic estimation in the 'if part' and the Paley–Wiener theorem in the 'only if part'. One can extract a quantitative estimate from his proof which however is essentially weaker than Theorem A above and Theorem B from the part I [NSV] of this work. It seems to be interesting to obtain another proof of Beurling's theorem by means of the constructive function theory and to get its quantitative version in a sharp form."

*Answer in short.* "Sharp form" is fair for sequences with (R) and (R′) (two-sided, up to the constant in S(Λ_*) = const), for level sets of measure π (two-sided, every sequence), and for bounds that hold for all sequences at once (the double logarithm). It is not fair as a statement about each irregular sequence and small level sets; the audited file says this in its last sentence ("Not claimed").

*For.* The source measures a quantitative version by two theorems. Theorem 1 holds for every sequence, and it yields Beurling's theorem with the double-logarithmic bound for every sequence (Proposition 7), Theorem A with a rate (Theorem 5, Corollary 6) and, for sequences with (R), the order of Theorem B of part I (Theorem 2). For regular sequences it is two-sided (Theorem 3). For level sets of measure π [BC] is two-sided for every sequence. The audit of [BC] (its Section 7) named a bound with these properties as the step that is needed for the label SOLVED.

*Against.* (1) For regular sequences the upper bound was known (Section 3). (2) For irregular sequences and small level sets no lower bound is given; in particular the rate in Theorem 5 is not sharp. (3) "Sharp form" is not defined in the source.

*Recommendation.* The request is programmatic, it has its own yardstick, and this yardstick is reached by one inequality for all sequences. So the label can be

> SOLVED in the following sense: a constructive proof of Beurling's theorem for all sequences, and a quantitative version for all sequences that contains Theorem A of the source with a rate, has the order of Theorem B of part I for regular sequences, and is two-sided for regular sequences (up to the value of a constant) and, for level sets of measure π, for all sequences.

The words "sharp for every sequence" must not be used. The sheet text prints the sense and says what remains.

---

## 6. Optional strengthening: the very lacunary range (proved here; not covered by the blind reconstruction)

**S1 (better rate).** In Theorem 5 (0 < m ≤ cβ², m′ > 0) one has also log(1/m′) ≥ (β/(24e))·min(n′/n, 1/m).
*Proof.* Take s = max(ℓ, 8en′m), Λ = ℓ′, N = n′, ε = 1. If c ≤ 1/(64e), then 8en′m ≤ βn′/8 ≤ ℓ′/8, so 5 ≤ s ≤ Λ/8 ≤ n′/4, h = s/(4n′) ≤ 1/16, h ≥ 2em, |E_s| ≤ m ≤ h/4 and 2|E_s|/h ≤ 1/e. Theorem 1(a) gives m′ ≤ 2he^{−p} ≤ e^{−p}, p ≥ Λ/(3s) and Λ/s ≥ min(βn′/(2n), β/(8em)). ∎
For n′/n ≥ 1/m the bound is β/(24em); Theorem 5 gives only cβm^{−1/2}log(1/m).

**S2 (this rate is sharp for very lacunary sequences).** Let 0 < β ≤ 1, n₁ ≥ 480, βn₁ ≥ 5, ρ₀ = 1, d_j = ⌊ρ_{j−1}n_j/48⌋, ρ_j = (ρ_{j−1}/17)exp(−(βn_j+2)/(2d_j)), and let n_{j+1} ≥ max(2n_j, 144βn_j/ρ_j) for all j. Then ρ_j ≥ (ρ_{j−1}/17)exp(−68β/ρ_{j−1}), and there is a real even f ∈ C(𝕋), ‖f‖ = 1, with E_n(f) ≤ e^{−βn_j} for n ≥ n_j and |f| ≤ e^{−βn_j} for |x| ≤ ρ_j, for all j ≥ 1.

So, if M_j is the largest possible measure of {|f| ≤ e^{−βn_j}} for this sequence, S1 gives M_{j+1} ≤ exp(−cβ/M_j) as soon as M_j ≤ cβ² and n_{j+1}/n_j ≥ 1/M_j (for each f use min(n_{j+1}/n_j, 1/m_j) ≥ 1/M_j), while S2 gives M_j ≥ 2ρ_j with ρ_{j+1} ≥ exp(−C/ρ_j). For fixed β both bounds are iterated exponentials of height j.

*Lemma T.* For 0 < ρ ≤ 1 and d ≥ 1 there is a real even T ∈ 𝒯_n, n ≤ 24d/ρ, with 0 ≤ T ≤ 1, 1−T ≤ e^{−d/2} for ρ ≤ |x| ≤ π, and T ≤ (17|x|/ρ)^{2d}. *Proof.* Let M = ⌈5/ρ⌉ ≤ 6/ρ, K(x) = (sin((M+1)x/2)/((M+1)sin(x/2)))² ∈ 𝒯_M, q = 1−K. Then 0 ≤ q ≤ 1; q ≤ M²x²/2, because the Fourier coefficients of K are nonnegative with sum 1; and K ≤ (π/((M+1)|x|))² ≤ 1/2 for |x| ≥ ρ. Let T = ℙ(X ≥ d), X ~ Bin(4d−1, q). As in Section 6 of the audited file, 1−T ≤ e^{−d/2} where q ≥ 1/2, and T ≤ (16q)^d ≤ (8M²x²)^d ≤ (17|x|/ρ)^{2d}. The degree is ≤ (4d−1)M ≤ 24d/ρ. ∎

*Proof of S2.* Let T_j be the function of Lemma T for ρ_{j−1}, d_j; its degree is ≤ n_j/2. Let f_j = T₁⋯T_j ∈ 𝒯_{n_j} (as n_{i+1} ≥ 2n_i). For |x| ≤ ρ_j, |f_j| ≤ T_j ≤ e^{−βn_j−2}. As d_{j+1} ≥ ρ_jn_{j+1}/48 − 1 ≥ 3βn_j − 1 ≥ 2βn_j + 4, we have |f_{j+1}−f_j| = f_j(1−T_{j+1}) ≤ e^{−βn_j−2} on all of 𝕋: for |x| ≤ ρ_j by the bound for f_j, for the other x by the bound for 1−T_{j+1}. So f_j → F uniformly, ‖F−f_j‖ ≤ Σ_{i≥j}e^{−βn_i−2} ≤ 1.01e^{−2}e^{−βn_j} ≤ 0.14e^{−βn_j}, and F(π) ≥ Π(1−e^{−d_j/2}) ≥ 0.99 because d₁ ≥ 10, d_{j+1} ≥ 2βn_j+4 ≥ 14. The function f = F/‖F‖ has the stated properties: E_n(f) ≤ 0.14e^{−βn_j}/0.99 for n ≥ n_j, and |f| ≤ (e^{−2}+0.14)e^{−βn_j}/0.99 for |x| ≤ ρ_j. Finally d_j ≥ ρ_{j−1}n_j/96 and βn_j+2 ≤ 1.4βn_j give (βn_j+2)/(2d_j) ≤ 68β/ρ_{j−1}. ∎

With S1, S2 the source's own case (very lacunary sequences) has a two-sided form in the range n_{j+1}/n_j ≥ C/ρ_j. This would strengthen the label. It is not in the sheet text, because it has not been checked by a second person (the first two steps were tested numerically, `check_partI_and_lacunary.py`).

**Remark (heuristic, not proved).** For general irregular sequences one should not expect that the iteration of Theorem 1 is sharp. If N(s_{k+1})/s_k is about |E_{s_k}|^{−1/2} for all k, Theorem 1 multiplies log(1/|E_s|) by about 8 when s is multiplied by 16. But a zero of fixed order gives the factor 16, and on the scales between |E_s| and h = s/N the best approximation is not only bounded by 1 but close to the previous one, which is not used in Theorem 1. So "What remains" must not say that only a lower bound is missing.

---

## 7. Literature

**Opened.** [BNS] and [NSV] (all statements and proofs that are compared here); Jaye–Mitkovski, arXiv:1808.02149 (Theorem 1.3, Section 2.1, Proposition 3.1); Rainer, arXiv:2606.08183 (introduction, Appendix A) and arXiv:2208.04006; S. Sodin, J. Math. Phys. Anal. Geom. 16 (2020) (zeros in analytic quasianalytic classes of the disc); the sheets N145 and N146 of this project.

**Is Theorem 2 known?** Yes in substance, see Section 3: [NSV, Theorem B, Corollary 5.5.1] and Bernstein's inequality. Jaye–Mitkovski use the same route (weight → Denjoy–Carleman class → Theorem B) for L² and weights with log W(e^s) convex. Rainer's papers extend Theorem B to several variables and tame sets, with two-sided estimates of the *Bang degree* for special weights, but no lower bounds for functions, and nothing for best approximation.

**What is new, as far as we can tell.** (1) Theorem 1: a two-level inequality with explicit threshold h ≈ εs/N, valid when s/N → 0. The comparison lemma of [BNS] has unspecified thresholds and needs δ ≥ δ₀ > 0 (s ≥ δ₀N). Our N146 result has the sharp power of the logarithm, but also needs δ ≥ δ₀. (2) Theorem 3, that is, the sharpness of the upper bound for each regular sequence. [NSV] does not discuss sharpness; for the *infinite-order* case see Matsaev–Sodin and Gaisin (rate of decrease near a zero of infinite order in non-quasianalytic classes), which is a different extremal problem. (3) The rate in Theorem A. (4) The derivation of all three regimes from one inequality.

**Searches.** Seven web searches (sharpness of the Bang degree, of Bang's theorem and of the Remez inequality in Denjoy–Carleman classes; comparison of sublevel sets of polynomials, two levels, Cartan and Remez estimates; quantitative forms of Beurling's theorem 2024–2026; optimal constants in the Jaye–Mitkovski theorem), in addition to the searches recorded in the audit of [BC]. Nothing found that contains Theorem 1, 3 or 5. Not seen: Beurling's lectures, Mergelyan's monograph (as in the audit of [BC]).

---

## 8. Sheet text

`code_audit_A/n148_text.tex` merges the first part (which is already on the sheet) with the new results: header line, item "Regular sequences" (one new sentence), section "Our progress"; the four bibliography entries are already on the sheet. It contains fixes F1–F7 and nothing from Section 6. Compiled in a copy of the present sheet under /tmp: no error, no warning, no overfull line; the section takes about 2.6 pages, the sheet 6 pages. LABEL, the disclosure sentence and the audit record are left to the coordinator. If the label is PARTLY SOLVED, two words have to be changed (see the header of the file).
