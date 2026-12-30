Curated by Paata Ivanisvili

# N129, measurable sets (target (M)): constructor B

Problem sheet: `problems/N129-sharp-constant-in-tur-n-s-lemma/`; related: N234. Started 11:05 AM PT, Tuesday 29 December 2026. First version 3:28 PM PT, last mathematical change 3:42 PM PT, edited 7:05 PM PT, 29 December 2026.

**Relation to later reports.** Theorems 2 and 3 below are contained in the later Theorem A′ of `targets/turan-measurable-sharp/constructor_A.md` (all measurable sets, |E|/|I| → 0). They are kept because their proof is different (induction over clusters, no counting of zeros, other input). Theorem 1 (every ratio) is not contained in the other reports. The second report `constructor_B2.md` has the results with the exact constant 4: small spread of the frequencies (all ratios) and small sets (all frequencies).

**Status: PARTIAL.** (M) is not settled. For disconnected sets we prove sharp statements that are uniform in all real frequencies. Theorem 3 (main result): for measurable sets E that can be covered by N intervals of total length ≤ K|E| (for example unions of N intervals) the constant is 4 + o(1) as |E|/|I| → 0 and n → ∞, uniformly for fixed N, K. So for small sets of bounded complexity no arrangement of frequencies (resonances, clusters at several scales, few far frequencies) beats the polynomials. Theorem 1: if |p| reaches its maximum value also in every gap of E, then the Remez rate ρ(|I|/|E|) holds, for every ratio; so for two intervals ρ is the exact rate whenever the maximum lies between them. The results use the exact interval theorem of `targets/turan-exact-l2/constructor_A.md` and (Theorem 3 only) the ∂̄-proof in `targets/turan-sharp-constant/constructor_A.md`, both in check; claims are tagged accordingly. Not claimed: (M) for fixed ratio |I|/|E| and general E, or uniformity in the number N of intervals.

## 0. Notation and input

For a list Λ of n real numbers H_Λ is the span of e^{iλt}, λ ∈ Λ (with t^k e^{iλt} for repeated λ). m = n − 1. ρ(r) = 2r − 1 + 2√(r² − r) = (√r + √(r−1))², increasing, ρ(r) ≤ 4r, ρ(1) = 1. conv = convex hull; |·| = length or measure.

Input from the exact paper (its Theorem 2, Theorem 3, Corollary 4, for real frequencies):
* **(T1)** If J is a bounded interval, x ∈ ℝ, L = |conv(J ∪ {x})|, then |p(x)| ≤ n ρ(L/|J|)^m sup_J |p| (p ∈ H_Λ).
* **(T2)** Let b > 0, p ∈ H_Λ. There is a polynomial q, deg q ≤ m, with q(0) = p(0) and ∫_a^b |q|² ≤ ∫_a^b |p|² for all a ∈ [0, b). (By reflection the same with [−b, 0].)
* **(T3)** For polynomials of degree ≤ m: sup_J |q|² ≤ (n²/|J|)∫_J |q|².

## 1. Claims

> **Theorem 1 (full gaps).** Let p ∈ H_Λ, let E be a finite union of disjoint compact intervals of positive length and x ∈ ℝ∖E, L = |conv(E ∪ {x})|. Suppose that sup_G |p| ≥ |p(x)| for every bounded component G of ℝ∖E that lies in conv(E ∪ {x}). Then
>  |p(x)| ≤ n ρ(L/|E|)^{n−1} sup_E |p|.
> In particular, if E = J_1 ∪ J_2 ⊂ I and |p| attains its maximum over I at a point between J_1 and J_2, then sup_I |p| ≤ n ρ(|I|/|E|)^{n−1} sup_E |p|.

> **Theorem 2 (small separated intervals).** For all N ≥ 1 and η ∈ (0, 1) there are K = K(N, η) and n_0 = n_0(N, η) such that the following holds for n ≥ n_0 and all Λ ∈ ℝ^n. Let J_1, …, J_N be intervals in an interval I with dist(J_i, J_j) ≥ K max_k |J_k| for i ≠ j, and E = J_1 ∪ … ∪ J_N. Then
>  sup_I |p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E |p| for all p ∈ H_Λ.
> The constant 4 is optimal here.

> **Theorem 3 (small sets of bounded complexity; statement in Section 6).** For all N, K ≥ 1, η ∈ (0, 1) there are r_0, n_0 such that for n ≥ n_0, all Λ ∈ ℝ^n, every interval I and every measurable E ⊂ I with 0 < |E| ≤ |I|/r_0 that is covered by N intervals of total length ≤ K|E|: sup_I |p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E |p| for all p ∈ H_Λ. The constant 4 is optimal.

> **Lemma 7 (few outliers; Section 6.1).** If all but η_0n of the frequencies lie in an interval of length κ_0n/|I| then, for every measurable E ⊂ I with |I|/|E| ≤ r_*, sup_I|p| ≤ ((1 + ε)ρ(|I|/|E|))^{n−1} sup_E|p|, κ_0, η_0 depending on r_*, ε only.

> **Proposition S (reduction to one side).** Let W: (0, ∞) → (0, ∞). If for all p ∈ H_Λ, all R > 0 and measurable E ⊂ (0, R], |p| ≤ s^m on E implies |E| ≤ R W(s/|p(0)|^{1/m}), then for all measurable E ⊂ I and x ∈ I, |p| ≤ s^m on E implies |E| ≤ |I| W(s/|p(x)|^{1/m}).

## 2. Claim ledger

| claim | tag |
|---|---|
| Theorem 1 | [proved], conditional on (T1) |
| Theorem 2 | [proved], conditional on (T1), (T2) |
| Lemma 4 (polynomials with a small interval) | [proved] |
| Theorem 3 | [proved], conditional on (T1), (T2), and on Lemma 8 (proof in `turan-sharp-constant`, one factor kept); uses (T4), (N1), (N2) |
| Lemma 7 (few outliers) | [proved], uses (T1), (T4), (N1), (N2) |
| Lemma 8, Corollary 9 (concentration) | [conditional on the check of `turan-sharp-constant/constructor_A.md`] |
| Proposition S | [proved] |
| (M) for fixed ratio |I|/|E|; uniformity in N (all measurable sets) | open |
| Section 7, numerical landscape | [numerical] |
| Section 8, argument bound (H′): proved for sums without zeros in a half-plane; general case numerical; it does not imply (M) | [proved] / [numerical] |
| "one-step Rolle inequality", "(H′) ⟹ (M)", refined angular-variation bound | [failed], Section 8 |

## 3. Proof of Theorem 1 and Proposition S

*Proof of Theorem 1.* Let M = sup_E|p|, A = |p(x)|/(nM). If A ≤ 1 there is nothing to prove, because ρ ≥ 1. Let A > 1 and let R > 1 be defined by ρ(R)^m = A (for m = 0 (T1) gives A ≤ 1). By (T1), and because ρ is increasing:

 (3.1) if J is a component of E and |p(y)| ≥ |p(x)|, then |conv(J ∪ {y})| ≥ R|J|.

*One side.* Let x lie to the left of E = ∪_{i=1}^N [a_i, b_i], a_1 < b_1 < a_2 < … < b_N. Put y_0 = x and let y_i ∈ [b_i, a_{i+1}], 1 ≤ i ≤ N − 1, be a point with |p(y_i)| = sup |p| over [b_i, a_{i+1}]; by hypothesis |p(y_i)| ≥ |p(x)|. (3.1) for the pairs ([a_i,b_i], y_{i−1}), 1 ≤ i ≤ N, and ([a_i,b_i], y_i), 1 ≤ i ≤ N − 1, gives

 R|J_i| ≤ b_i − y_{i−1} (i ≤ N), R|J_i| ≤ y_i − a_i (i ≤ N − 1).

Add these 2N − 1 inequalities. The points y_1, …, y_{N−1} cancel. With S = |E|, L = b_N − x:

 R(2S − |J_N|) ≤ b_N − x + Σ_{i<N}(b_i − a_i) = L + S − |J_N|,

that is (2R − 1)S ≤ L + (R − 1)|J_N|. As R|J_N| ≤ b_N − y_{N−1} ≤ L, we get (2R − 1)S ≤ L + (R − 1)L/R = (2R − 1)L/R, so S ≤ L/R. Hence ρ(L/|E|)^m ≥ ρ(R)^m = A.

*Two sides.* If x lies between components of E, let E_−, E_+ be the parts of E to the left and to the right of x and L_±= |conv(E_± ∪ {x})|, L = L_− + L_+. The first part (and its reflection; the frequencies −λ_j are again real) gives |E_±| ≤ L_±/R, so |E| ≤ L/R. For N = 2 and the maximum point x between J_1 and J_2 there is no other gap in conv(E ∪ {x}), and L ≤ |I|. ∎

*Proof of Proposition S.* Split E into E ∩ (x, ∞) and E ∩ (−∞, x), apply the hypothesis to t ↦ p(x + t) with R = sup E − x, and to t ↦ p(x − t), and add; the two lengths have sum ≤ |I|. ∎

*Remark.* For compact E of positive measure the hypothesis of Theorem 1 (with |p(x)| > sup_E|p|) forces E to have only finitely many gaps, because p is uniformly continuous. So Theorem 1 covers all compact sets with full gaps.

## 4. A lemma on polynomials

**Lemma 4.** For K ≥ 1 and η_1 ∈ (0, 1) there is Λ_0 = Λ_0(K, η_1) ≥ 1 such that: let q be a polynomial of degree ≤ m (m ≥ 1), q(0) ≠ 0, 0 < ℓ < b, and |q| ≤ (Kℓ/b)^m |q(0)| on [b − ℓ, b]. Then for every A ∈ [Λ_0 ℓ, b]

 sup_{[b−A, b]} |q| ≥ ((1 − η_1)A/b)^m |q(0)|.

(So q behaves like (1 − t/b)^m at all scales larger than Λ_0ℓ. For the Chebyshev polynomial of a long interval this is false; the hypothesis says that q is as small near b as the sharp Remez inequality permits, up to a constant factor per degree.)

*Proof.* Let q(0) = 1, q = cΠ_{k=1}^d (z − z_k), d ≤ m, ζ_k = z_k − b, N(ϱ) = #{k: |ζ_k| ≤ ϱ}, and

 I(ϱ) = (1/2π)∫_0^{2π} log|q(b + ϱe^{iθ})|dθ = log|c| + Σ_k log max(ϱ, |ζ_k|).

If |z − b| ≤ ℓ, then w = (z − b + ℓ/2)/(ℓ/2) satisfies |w| ≤ 3, |w + √(w² − 1)| ≤ 3 + √10 < 7, and the Bernstein–Walsh inequality for the interval [b − ℓ, b] gives |q(z)| ≤ 7^m(Kℓ/b)^m. So I(ℓ) ≤ m log(7Kℓ/b). Next 0 = log|q(0)| ≤ log|c| + Σ log(b + |ζ_k|) ≤ I(b) + m log 2. Therefore

 I(b) − I(ℓ) ≥ m log(b/ℓ) − m log(14K).

Since I(b) − I(ℓ) = ∫_ℓ^b N(ϱ)dϱ/ϱ, this means ∫_ℓ^b (m − N(ϱ))dϱ/ϱ ≤ m log(14K). m − N(ϱ) is nonnegative and nonincreasing. So for ϱ_0 = ℓ(14K)^{1/η_2} ≤ b, η_2 ∈ (0, 1/4),

 m − N(ϱ_0) ≤ m log(14K)/log(ϱ_0/ℓ) = η_2 m.

Let Λ_0 = (14K)^{1/η_2}/η_2 and A ∈ [Λ_0ℓ, b], so that ϱ_0 ≤ η_2A. Let J′ = [b − A, b − (1 − η_2)A]. For y ∈ J′ and a zero with |ζ_k| ≤ ϱ_0 we have |y − z_k| ≥ (1 − 2η_2)A and |z_k| ≤ (1 + η_2)b. The remaining zeros, at most η_2m in number, form a polynomial q_2 of degree d_2 ≤ η_2m; since |J′| = η_2A and conv(J′ ∪ {0}) has length ≤ b, Chebyshev's inequality gives a point y ∈ J′ with |q_2(y)| ≥ (η_2A/(4b))^{d_2}|q_2(0)|. At this point, as A ≤ b and d ≤ m,

 |q(y)| = |q(y)/q(0)| ≥ ((1 − 2η_2)A/((1 + η_2)b))^{N(ϱ_0)} (η_2A/(4b))^{d_2} ≥ [ (1 − 2η_2)(1 + η_2)^{−1}(η_2/4)^{η_2} ]^m (A/b)^m.

The bracket tends to 1 as η_2 → 0; choose η_2 = η_2(η_1) with bracket ≥ 1 − η_1. ∎

## 5. Proof of Theorem 2

*Normalization.* For N = 1 the theorem is (T1). Let N ≥ 2, 0 < η < 1, p ∈ H_Λ, p ≢ 0 on E, s > 0 with sup_E|p| = s^m, and let x ∈ I be a point with |p(x)| = sup_I|p|; we may assume |p(x)| = 1. If s ≥ 1/4 we have |E| ≤ |I| ≤ 4s|I|, so let s < 1/4; then x ∉ E. As in Proposition S it is enough to prove for the part of E on the right of x (after a translation x = 0) that

 (5.1) |E| ≤ (4 + η) s R if E ⊂ (0, R], |p(0)| = 1, |p| ≤ s^m on E,

for unions E of at most N intervals whose mutual distances are at least K times the maximal length. Let v = |p|^{1/m}, δ = sR, and let n be so large that n^{1/m} ≤ 5/4 and more (see below).

*Light intervals.* By (T1) every component J of E satisfies |J| ≤ 4n^{1/m}sR ≤ 5δ. Put c_1 = η/(4N). The components with |J| < c_1δ have total length ≤ ηδ/4. Let J_i = [a_i, b_i] (i = 1, …, N′, from left to right) be the other ones. If N′ = 0 or 1, (5.1) follows from (T1) for large n. Let N′ ≥ 2. The distance of two intervals J_i is at least K max|J_k| ≥ Kc_1δ; in particular R ≥ Kc_1sR, s ≤ 1/(Kc_1).

*Step 1 (heavy property).* Let η_1 = η/(100N), K_* = 5/(2c_1), and let Λ_0 = Λ_0(K_*, η_1/2) be the number of Lemma 4. **Claim:** let y ∈ [0, R], y ∉ E, let J_k lie to the right of y, R_y = b_k − y, and suppose R_y ≤ 2R v(y). Then for every A with 5Λ_0δ ≤ A ≤ R_y

 (5.2) sup_{[b_k − A, b_k]} v ≥ (1 − η_1) v(y) A/R_y.

Proof. Apply (T2) to t ↦ p(y + t) on (0, R_y): there is a polynomial q of degree ≤ m with |q(0)| = v(y)^m and ∫_α^{R_y}|q|² ≤ ∫_α^{R_y}|p(y + t)|²dt for all α ∈ [0, R_y). Let ℓ = |J_k| ∈ [c_1δ, 5δ]. By (T3) and |p| ≤ s^m on J_k, |q| ≤ n s^m on [R_y − ℓ, R_y]. As n^{1/m}s/v(y) ≤ (5/4)s·2R/R_y = (5/2)δ/R_y ≤ K_* ℓ/R_y, the hypothesis of Lemma 4 holds with b = R_y, K = K_*. (ℓ < R_y because y ∉ E.) For A ≥ 5Λ_0δ ≥ Λ_0ℓ the lemma gives sup_{[R_y − A, R_y]}|q| ≥ ((1 − η_1/2)v(y)A/R_y)^m. By (T3) sup_{[α,R_y]}|q|² ≤ n²(R_y − α)^{−1}∫_α^{R_y}|q|² ≤ n² sup_{[α, R_y]}|p(y + ·)|². So the left side of (5.2) is at least n^{−1/m}(1 − η_1/2)v(y)A/R_y, and n^{−1/m}(1 − η_1/2) ≥ 1 − η_1 for n ≥ n_0. The same holds, by reflection, for intervals J_k to the left of y.

*Step 2 (binary splitting).* Let θ = (1 + η_1)/(1 − η_1); then θ^N ≤ 1 + η/10 ≤ 2. Let K be so large that Kc_1 ≥ 5Λ_0 and Kc_1 ≥ 5/η_1 (so Kc_1 > 4). **Claim:** let y ∈ [0, R], y ∉ E, let J_{j+1}, …, J_{j+k} (k ≥ 1) be consecutive intervals on the right of y, R_y = b_{j+k} − y, and R_y ≤ θ^{N′−k}R v(y). Then

 (5.3) Σ_{i=1}^k |J_{j+i}| ≤ 4n^{1/m} θ^{k−1} s R_y/v(y).

The same for intervals on the left of y, with R_y = y − a_{j+1}.

Proof by induction on k. For k = 1 this is (T1). Let k ≥ 2 and A = b_{j+k} − b_{j+1} ≥ Kc_1δ ≥ 5Λ_0δ. Since R_y ≤ 2Rv(y), (5.2) gives a point y′ ∈ [b_{j+1}, b_{j+k}] with v(y′) ≥ (1 − η_1)v(y)A/R_y ≥ (1 − η_1)A/(2R) ≥ (1 − η_1)Kc_1s/2 > s. So y′ ∉ E, and y′ lies between J_{j+i} and J_{j+i+1} for some 1 ≤ i ≤ k − 1. Let R′ = y′ − a_{j+1}, R″ = b_{j+k} − y′; then R′ + R″ = A + |J_{j+1}| ≤ (1 + 5δ/(Kc_1δ))A ≤ (1 + η_1)A, and

 (R′ + R″)/v(y′) ≤ (1 + η_1)A R_y/((1 − η_1)v(y)A) = θR_y/v(y) ≤ θ^{N′−k+1}R.

So the induction hypothesis applies to y′ with the i intervals J_{j+1}, …, J_{j+i} on its left and with the k − i intervals on its right (i, k − i ≤ k − 1), and the sum in (5.3) is at most

 4n^{1/m}θ^{k−2}s(R′ + R″)/v(y′) ≤ 4n^{1/m}θ^{k−1}sR_y/v(y). ∎(claim)

*End.* For y = 0, k = N′ we have v(0) = 1 and R_y = b_{N′} ≤ R. By (5.3) and the bound for the light intervals

 |E| ≤ (4n^{1/m}(1 + η/10) + η/4) sR ≤ (4 + η)sR for n ≥ n_0(N, η).

*Optimality of 4.* Exponential sums with frequencies kε, ε → 0, approximate polynomials of degree m locally uniformly. Let I = [0, T], J_N = [T − ℓ, T], let t_1 < … < t_{N−1} be points of I with mutual distances and distances from 0 and J_N at least T/(2N), and q(t) = Π_{k<N}(t − t_k)·T_{m−N+1}(1 + 2(T − ℓ − t)/ℓ) (T_j Chebyshev polynomials; the argument runs over [−1, 1] on J_N). Let J_k ∋ t_k be so small that |q| ≤ sup_{J_N}|q| on J_k. For fixed N, T/ℓ ≥ 4NK and m → ∞ the m-th root of |q(0)|/sup_E|q| tends to ρ(T/ℓ), and ρ(T/ℓ)ℓ/T → 4 as T/ℓ → ∞, |E|/ℓ → 1. ∎

*Remark (what the proof uses about frequencies).* Nothing is assumed about the frequencies. In particular the intervals J_i may be in resonance (all e^{i(t_i − t_j)λ} equal), so that p has a zero of multiplicity m in each of them; then the gaps have full height and Step 2 is Theorem 1. If the frequencies are nearly equal, only one J_i can be heavy. The heavy property (5.2) interpolates between the two cases.

## 6. Small sets of bounded complexity: Theorem 3

> **Theorem 3.** For all N ≥ 1, K ≥ 1 and η ∈ (0, 1) there are r_0 and n_0 (depending on N, K, η only) such that for n ≥ n_0 and all Λ ∈ ℝ^n the following holds. Let I be an interval and E ⊂ I a measurable set with 0 < |E| ≤ |I|/r_0 that can be covered by N intervals of total length at most K|E| (for example, a union of N intervals, K = 1). Then
>  sup_I |p| ≤ ((4 + η)|I|/|E|)^{n−1} sup_E |p| for all p ∈ H_Λ.

No separation of the intervals and no condition on the frequencies is assumed. Additional input:

* **(T4)** (`paper/turan-small-sets`, Theorem B.) If p has at most n frequencies, lying in an interval of length κ(n − 1)/|I|, 0 < κ ≤ ¼, and E ⊂ I is measurable, r = |I|/|E|, then sup_I|p| ≤ exp{(n − 1)[(1 + √κ/2π) log ρ(r) + 6.32√κ + 1.17κ]} sup_E|p|.
* **(N1)** (Nazarov 1993, Theorem 1.5.) sup_I|p| ≤ (316|I|/|E|)^{n−1} sup_E|p| for measurable E ⊂ I.
* **(N2)** (Nazarov 1993, Lemma 1.6.) Let g be a sum of k exponentials with frequencies 0 = ν_1 < … < ν_k = ν, ν > k − 1. Then |{t ∈ [−½, ½]: |g′(t)/g(t)| > y}| ≤ 29ν/y for y > 0.
* **(G)** Growth with spread, Lemma 8 below; its proof is that of `targets/turan-sharp-constant/constructor_A.md`, Sections 1–6, with one factor kept.

By continuity we may always assume that the frequencies are distinct. C denotes absolute constants.

### 6.1. Two lemmas on complex neighbourhoods and outliers

**Lemma 6.** Let g ∈ H_Λ, Λ ⊂ [−S/2, S/2], |I| = 1. For t ∈ I and σ ∈ ℝ: |g(t + iσ)| ≤ n exp(S|σ|/2 + 2√2 m√|σ|) sup_I|g|.

*Proof.* Let sup_I|g| = 1, σ > 0. e^{iSz/2}g(z) is bounded and holomorphic in the upper half-plane; so log|g(t + iσ)| ≤ Sσ/2 + ∫P_σ(t − x) log|g(x)|dx, P_σ(x) = σ/(π(x² + σ²)). By (T1), log|g(x)| ≤ log n + m log ρ(1 + dist(x, I)) = log n + 2m arsinh√dist(x, I) ≤ log n + 2m√|x − t|. Finally ∫P_σ(u)√|u|du = √σ/cos(π/4) = √(2σ). The case σ < 0 is the same. ∎

**Lemma 7 (few outliers).** For r_* ≥ 1 and ε ∈ (0, 1) there are κ_0 ∈ (0, ¼], η_0 ∈ (0, ¼) and n_0 such that for n ≥ n_0: if E ⊂ I is measurable, r = |I|/|E| ≤ r_*, and some interval of length κ_0m/|I| contains at least (1 − η_0)n of the n real frequencies, then sup_I|p| ≤ ((1 + ε)ρ(r))^m sup_E|p| for all p ∈ H_Λ.

*Proof.* We may assume |I| = 1, sup_E|p| = 1, and that the interval is W = [−κ_0m/2, κ_0m/2] (multiply p by an exponential). Let μ_1, …, μ_k be the frequencies outside W, |μ_1| ≥ … ≥ |μ_k|; k ≤ η_0n ≤ 2η_0m. Put w_j = max(|μ_j|, m), ∂ = d/dt, f_0 = p, f_j = w_j^{−1}(∂ − iμ_j)f_{j−1}, g = f_k. So g has only frequencies in W.

*Step 1: g is small on most of E.* **Claim:** if f ≢ 0 has at most n frequencies, all in [−M, M], and |μ| ≤ M, then |{t ∈ I: |f′/f − iμ| > y}| ≤ 290 max(M, m)/y. Let ν_0 be the smallest frequency of f, S″ = 2M + n + 1, f_ϵ = f + ϵe^{i(ν_0+S″)t}. f_ϵ has at most n + 1 terms and spread S″ > n; (N2) for e^{−iν_0t}f_ϵ and ϵ → 0 (Fatou) give |{|f′/f − iν_0| > y}| ≤ 29S″/y. For y ≥ 4M we have {|f′/f − iμ| > y} ⊂ {|f′/f − iν_0| > y/2}, of measure ≤ 58S″/y ≤ 58(2M + 3m)/y; for y < 4M the claim is trivial.
 The frequencies of f_{j−1} lie in [−|μ_j|, |μ_j|]. So φ_j = |f_j/f_{j−1}| satisfies |{φ_j > τ}| ≤ 290/τ for τ > 0, as long as f_{j−1} ≢ 0. (If some f_j ≡ 0, then p is a combination of at most k exponentials and (N1) gives sup_I|p| ≤ (316r)^k, which is enough for small η_0.) Let ψ_j = log⁺(φ_j/290); |{ψ_j > u}| ≤ e^{−u}. For α > 0, ∫_I(ψ_j − α)_+ ≤ e^{−α}, so |{Σψ_j > (α + 1)k}| ≤ |{Σ(ψ_j − α)_+ > k}| ≤ e^{−α}. With e^{−α} = ε_1/r we get E′ ⊂ E, |E′| ≥ (1 − ε_1)|E|, with
  |g| ≤ Πφ_j ≤ (290e r/ε_1)^k on E′.

*Step 2: g on I.* Let r′ = 1/|E′| ≤ r/(1 − ε_1). By (T4), sup_I|g| ≤ G_0 := exp{m[(1 + √κ_0) log ρ(r′) + 8√κ_0]}(290e r/ε_1)^k.

*Step 3: a particular solution F of Π_j w_j^{−1}(∂ − iμ_j)F = g on I.* Let β ∈ (0, 1), C_b = 5/β, 𝒩 = {j: |μ_j| ≤ C_bm}, ℱ = {j: |μ_j| > C_bm}; w_j = |μ_j| for j ∈ ℱ. Let ξ_j (j ∈ ℱ) be independent exponential random variables with means 1/|μ_j|, σ = Σ_{j∈ℱ} sgn(μ_j)ξ_j, and
  F_1(t) = i^{Σ_ℱ sgn μ_j} 𝔼 g(t − iσ).
 For one factor, μ > 0: f(t) = iμ∫_0^∞ e^{−μσ}h(t − iσ)dσ satisfies, by partial integration (h′(t − iσ) = i∂_σh(t − iσ)), f′ = iμf + μh; for μ < 0 f(t) = −i|μ|∫_0^∞e^{−|μ|σ}h(t + iσ)dσ satisfies f′ = iμf + |μ|h. Since |g(t − iσ)| ≤ const·e^{κ_0m|σ|/2} and |μ_j| > C_bm, everything converges absolutely, and iteration gives Π_{j∈ℱ}w_j^{−1}(∂ − iμ_j)F_1 = g. By Lemma 6 and 2√2√|σ| ≤ β + 2|σ|/β, for t ∈ I
  |F_1(t)| ≤ nG_0e^{βm}𝔼 exp((κ_0/2 + 2/β)m Σξ_j) = nG_0e^{βm}Π_{j∈ℱ}(1 − (κ_0/2 + 2/β)m/|μ_j|)^{−1} ≤ n2^kG_0e^{βm},
 because (κ_0/2 + 2/β)m ≤ C_bm/2. For the other factors let k_2 = |𝒩| and let 𝓔(u) = ∫_{Δ}u^{k_2−1}e^{iuΣθ_jμ_j}dθ (Δ = {θ_j ≥ 0, Σθ_j = 1}, a set of measure 1/(k_2 − 1)!) be the solution of Π_𝒩(∂ − iμ_j)𝓔 = 0 with 𝓔^{(l)}(0) = 0 (l < k_2 − 1), 𝓔^{(k_2−1)}(0) = 1 (Hermite–Genocchi). If I = [t_0, t_0 + 1], F(t) = Π_𝒩w_j ∫_{t_0}^t𝓔(t − s)F_1(s)ds (F = F_1 if k_2 = 0) solves Π_𝒩w_j^{−1}(∂ − iμ_j)F = F_1 on I, hence the full equation, and
  sup_I|F| ≤ ((C_bm)^{k_2}/k_2!) sup_I|F_1| ≤ (eC_b/(2η_0))^{2η_0m} n2^kG_0e^{βm},
 since x ↦ (eC_bm/x)^x increases for x ≤ C_bm and k_2 ≤ 2η_0m. (*The factorial is essential:* solving the equations one after the other costs a factor of order m each time.)

*Step 4.* h = p − F satisfies Π(∂ − iμ_j)h = 0 on I; so h is a combination of e^{iμ_jt}, j ≤ k. On E′, |h| ≤ 1 + sup_I|F|; by (N1) sup_I|h| ≤ (316r′)^k(1 + sup_I|F|). Together
  sup_I|p| ≤ 4(316r′)^k(eC_b/(2η_0))^{2η_0m} n2^ke^{βm}G_0.
 The m-th root of the right side is at most ρ(r′)·exp{√κ_0 log ρ(r′) + 8√κ_0 + β + 2η_0[log(632r′) + log(eC_b/(2η_0)) + log(290e r/ε_1)] + m^{−1}log(4n)}. Choose first ε_1 and β (so C_b), then κ_0, then η_0, then n_0, such that this is at most (1 + ε)ρ(r) for all r ≤ r_*. ∎

### 6.2. Near-maximal growth forces concentration of the frequencies

**Lemma 8 (growth with spread).** There is an absolute constant C with the following property. Let n ≥ 2, R ≥ 2, 0 < κ ≤ 1, let λ_1, …, λ_n be distinct real numbers and 1 ≤ k ≤ n an integer such that every closed interval of length κm/2 contains at most n − k of the λ_j. Then for p ∈ H_Λ
 |p(R)| ≤ C(nR)^C (2R)^m min{1, (C/(κR))^{k−1}} sup_{[−1,1]}|p|.

*Proof.* We follow `targets/turan-sharp-constant/constructor_A.md` (called [A] here), Sections 1–6, with its notation: N = m, x_0 = (R² − 1)^{−1/2}, η_0 = Nx_0, E = arcosh R, S = {−η_0(1 + N^{−1/2}) ≤ Im s ≤ −η_0}, Φ(s) = Σ_{j≤N}φ_0((s − λ_j)/N) (real frequencies), and Θ(s) = exp{−(Φ(s) − Nφ_0(−i|y|/N))} ≤ 1, y = Im s. In [A] only Θ ≤ 1 and an integral bound are used; we use the supremum of Θ over S. By [A, Lemma 1(e)] Θ(s) is a product of N factors, the j-th one at most min{1, e(η/√(x_j² + η²) + η)} with η = |y|/N ∈ [x_0, 2x_0] and x_j = (Re s − λ_j)/N. As R ≥ 2, x_0 ≤ 1.16/R. If |Re s − λ_j| > κm/4, the factor is at most e(8x_0/κ + 2x_0) ≤ 10e x_0/κ ≤ 32/(κR). By hypothesis at least k of the n frequencies, so at least k − 1 of λ_1, …, λ_N, satisfy this. Hence Θ ≤ Θ_* := min{1, (32/(κR))^{k−1}} on S.
 Changes in [A]: (4.1) is unchanged. In (4.2) estimate Θ² ≤ Θ_*² and ∫_ℝ|k(x + iy)|²dx ≤ Cn^C ([A, Lemma 4], y < 0); since S has height η_0N^{−1/2} and 1/η_0 = √(R² − 1)/N ≤ R, ∫|f|²e^{−2Φ}dA ≤ C(nR)^Ce^{2NE}Θ_*². So (4.3) and (4.4) hold with the additional factor (nR)^CΘ_*² on the right. In [A, Lemma 6] the second and the third term are estimated by (4.3) and (4.2); in the first term |a − z| ≥ η_0 for z ∈ S and Θ ≤ Θ_*, which gives |u(a)| ≤ C(nR)^Ce^{V(a)+NE}Θ_*. So |g(a)| ≤ C(nR)^Ce^{Φ(a)+NE}Θ_*. [A, Lemma 7] is unchanged. The function F = F_1 + g(a)G then satisfies ∫_{0<y<1}|F|²dA ≤ C(nR)^Ce^{2NE}Θ_*², and as in [A, Section 6]
  |p(R)| ≤ C(nR)^Ce^{NE(R)}Θ_* sup_{[−b,b]}|p|, b = 1 + 3n^{−2}.
 Apply this to p(t/b), whose frequencies λ_j/b satisfy the hypothesis with κ/b ≥ κ/2, at the point bR; e^{NE(bR)} ≤ (2bR)^N ≤ C(2R)^N. ∎

**Corollary 9 (concentration).** For c_0, κ_0, η_0 ∈ (0, 1) there are K_3 and n_0 such that for n ≥ n_0: if J is an interval, x ∈ ℝ, L = |conv(J ∪ {x})| ≥ K_3|J|, p ∈ H_Λ and |p(x)| ≥ (c_0L/|J|)^m sup_J|p| > 0, then some interval of length κ_0m/|J| contains more than (1 − η_0)n of the n frequencies.

*Proof.* Let J = [−1, 1] and x = R, so R + 1 = 2L/|J| (a dilation multiplies the frequencies by |J|/2, and the length κ_0m/|J| becomes κ_0m/2). If the conclusion fails, Lemma 8 with k = ⌈η_0n⌉ gives (c_0(R + 1)/2)^m ≤ C(nR)^C(2R)^m(C/(κ_0R))^{k−1}. If R ≥ (C/κ_0)², then (c_0/4)^m ≤ Cn^CR^{C−(η_0n−1)/2} ≤ Cn^CR^{−η_0n/4} for n ≥ n_0(η_0), so R ≤ (Cn^C)^{4/(η_0n)}(4/c_0)^{4/η_0} ≤ 2(4/c_0)^{4/η_0} for large n. So K_3 = (C/κ_0)² + 2(4/c_0)^{4/η_0} + 2 is sufficient. ∎

### 6.3. A set seen from a far point

**Lemma 10.** For K ≥ 1, η ∈ (0, 1) there are K_0 = K_0(K, η) ≥ 1 and n_0 such that for n ≥ n_0, p ∈ H_Λ, Y > 0, 0 < d ≤ Y/K_0: if E ⊂ [Y − d, Y] is measurable, |E| ≥ d/K, s > 0 and |p| ≤ s^m on E, then |E| ≤ 4(1 + η)sY/|p(0)|^{1/m}. The same for E ⊂ [Y, Y + d] with Y + d in place of Y on the right side, and for the reflected situations.

*Proof.* The second case is the first one with Y + d in place of Y. Let p(0) = 1 and suppose |E| > 4(1 + η)sY; then s < d/(4Y). Let ϱ = K_2d, where K_2 = Λ_0(80K, η/8) from Lemma 4, and I_ϱ = [Y − ϱ, Y]; let K_0 = K_2K_3, K_3 ≥ 1 to be chosen.
 (a) By (N1), sup_{I_ϱ}|p|^{1/m} ≤ 316(ϱ/|E|)s ≤ 316KK_2d/(4Y) = 79Kϱ/Y.
 (b) So |p(0)| = 1 ≥ (c_0Y/ϱ)^m sup_{I_ϱ}|p| with c_0 = 1/(79K). Let κ_0, η_0 be the numbers of Lemma 7 for r_* = KK_2 and ε = η/8, and K_3 the number of Corollary 9 for c_0, κ_0, η_0. As Y/ϱ ≥ K_3, more than (1 − η_0)n frequencies lie in an interval of length κ_0m/ϱ. Since ϱ/|E| ≤ KK_2, Lemma 7 gives
  sup_{I_ϱ}|p|^{1/m} ≤ (1 + η/8)ρ(ϱ/|E|)s ≤ (1 + η/8)·4ϱs/|E|.
 (c) By (T2) there is a polynomial q of degree ≤ m with q(0) = 1, ∫_a^Y|q|² ≤ ∫_a^Y|p|² for 0 ≤ a < Y. By (N1), sup_{[Y−d,Y]}|p| ≤ (316Ks)^m; so by (T3) |q| ≤ n(316Ks)^m ≤ (80Kd/Y)^m on [Y − d, Y] for large n. Lemma 4 with ℓ = d, A = ϱ = Λ_0(80K, η/8)d gives sup_{I_ϱ}|q| ≥ ((1 − η/8)ϱ/Y)^m, and by (T3) sup_{I_ϱ}|p| ≥ n^{−1}sup_{I_ϱ}|q|.
 (b) and (c) give |E| ≤ 4(1 + η/8)(1 − η/8)^{−1}n^{1/m}sY < 4(1 + η)sY for large n, a contradiction. ∎

### 6.4. Proof of Theorem 3

*Constants.* Let c_1 = η/(8N), c_2 = c_1/5000, η_1 = η/(100N), θ = (1 + η_1)/(1 − η_1). For u ≥ 1 let Ψ(u) ≥ 2u be a number with

 (6.1) c_2Ψ(u) ≥ Nu · max{ K_0(Nu/c_1, η_1), Λ_0(790/c_1, η_1/2), 1/η_1 }

(K_0 from Lemma 10, Λ_0 from Lemma 4), u_0 = 316K, u_{j+1} = Ψ(u_j), and r_0 = u_N. The numbers u_0 < … < u_N depend only on N, K, η. n_0 is so large that n^{1/m} ≤ 5/4, n^{−1/m}(1 − η_1/2) ≥ 1 − η_1 and Lemma 10 holds with (Nu_j/c_1, η_1), j < N, for n ≥ n_0.

*Set-up.* Let v = |p|^{1/m}, sup_E v = s > 0, let x ∈ I with v(x) = sup_I v; we may assume v(x) = 1, x = 0. Suppose |E| > (4 + η)s|I|. Put δ = s|I|. By (N1) |E| ≤ 316δ, and s < |E|/(4|I|) ≤ 1/(4u_N). Let E be covered by N intervals in I of total length ≤ K|E| ≤ 316Kδ = u_0δ. Let R be the distance from 0 to the right end of I and E_+ = E ∩ (0, R]. We show

 (6.2) |E_+| ≤ 4(1 + η/8)sR + ηδ/8.

By reflection the same holds on the left side; adding, |E| ≤ 4(1 + η/8)δ + ηδ/4 ≤ (4 + η)δ, a contradiction.

*Clusters.* The covering intervals (cut to [0, R]) leave at most N − 1 gaps between them. So for some j < N no gap has length in (u_jδ, u_{j+1}δ]. Let τ = u_jδ, τ⁺ = u_{j+1}δ. Join intervals whose gap is ≤ τ. We get at most N closed intervals ("clusters") of length ≤ u_0δ + (N − 1)τ ≤ Nτ with mutual distances > τ⁺, which cover E_+. By (6.1) Nτ ≤ η_1c_2τ⁺. Clusters C with |E ∩ C| < c_1δ contain together at most Nc_1δ = ηδ/8 of E_+. Let C_i = [a_i, b_i], 1 ≤ i ≤ M, be the others, from left to right, d_i = b_i − a_i ≤ Nτ, E_i = E ∩ C_i, |E_i| ≥ c_1δ. By (N1)

 (6.3) sup_{C_i} v ≤ 316d_is/|E_i| ≤ 316d_i/(c_1|I|).

*(i) High points are far from the clusters.* If y ∈ [0, R] and v(y) ≥ τ⁺/(3|I|), then dist(y, C_i) ≥ c_2τ⁺ for all i. Indeed, with D = dist(y, C_i), (T1) and (6.3) give v(y) ≤ (5/4)·4(1 + D/d_i)·316d_i/(c_1|I|) = 1580(d_i + D)/(c_1|I|), so D ≥ c_1τ⁺/4740 − Nτ ≥ c_2τ⁺. We call such y *high*. The point 0 is high, because v(0) = 1 and τ⁺ ≤ u_Nδ = u_Ns|I| ≤ |I|.

*(ii) One cluster.* If y is high and C_i lies to the right of y, then |E_i| ≤ 4(1 + η_1)s(b_i − y)/v(y); if C_i lies to the left of y, then |E_i| ≤ 4(1 + η_1)s(y − a_i)/v(y). This is Lemma 10 with d = d_i, K = Nu_j/c_1 ≥ d_i/|E_i|: the distance from y to the far end of C_i is at least c_2τ⁺ ≥ K_0(Nu_j/c_1, η_1)Nτ ≥ K_0d_i.

*(iii) Heavy property.* Let y be high, C_i to the right of y, R_y = b_i − y ≤ 2|I|v(y) and τ⁺ ≤ A ≤ R_y. Then sup_{[b_i−A, b_i]} v ≥ (1 − η_1)v(y)A/R_y. Proof: (T2) with base point y and right end b_i gives a polynomial q, deg q ≤ m, |q(0)|^{1/m} = v(y). By (T3) and (6.3), on the interval [R_y − d_i, R_y],
 |q|^{1/m} ≤ n^{1/m}·316d_is/|E_i| ≤ 395d_i/(c_1|I|) ≤ (790/c_1)(d_i/R_y)v(y).
As A ≥ τ⁺ ≥ Λ_0(790/c_1, η_1/2)Nτ ≥ Λ_0d_i, Lemma 4 applies, and we finish as in the proof of (5.2). The same on the left side.

*(iv) Induction.* **Claim.** Let y be high, let C_{j+1}, …, C_{j+k} (k ≥ 1) be consecutive clusters to the right of y, R_y = b_{j+k} − y and R_y ≤ θ^{M−k}|I|v(y). Then Σ_{i≤k}|E_{j+i}| ≤ 4(1 + η_1)θ^{k−1}sR_y/v(y). The same for clusters to the left, with R_y = y − a_{j+1}.

For k = 1 this is (ii). Let k ≥ 2, A = b_{j+k} − b_{j+1} > τ⁺. As θ^N ≤ 2, (iii) gives y′ ∈ [b_{j+1}, b_{j+k}] with v(y′) ≥ (1 − η_1)v(y)A/R_y ≥ (1 − η_1)A/(2|I|) ≥ τ⁺/(3|I|). So y′ is high, by (i) it lies in none of the C_i, hence between C_{j+i} and C_{j+i+1} for some 1 ≤ i ≤ k − 1. Let R′ = y′ − a_{j+1}, R″ = b_{j+k} − y′. Then R′ + R″ = A + d_{j+1} ≤ A + Nτ ≤ (1 + η_1)A and (R′ + R″)/v(y′) ≤ θR_y/v(y) ≤ θ^{M−(k−1)}|I|. So the claim holds for y′ with the i clusters on its left and with the k − i clusters on its right, and the sum is at most 4(1 + η_1)θ^{k−2}s(R′ + R″)/v(y′) ≤ 4(1 + η_1)θ^{k−1}sR_y/v(y).

*End.* For y = 0 and k = M we have R_y = b_M ≤ R ≤ |I| = |I|v(0). So Σ|E_i| ≤ 4(1 + η_1)θ^NsR ≤ 4(1 + η/8)sR, and (6.2) follows. ∎

*Remark.* Theorem 3 contains Theorem 2 except for the case |E|/|I| > 1/r_0, which does not occur there for large K. We keep Theorem 2 because its proof is short and shows the mechanism; it does not use (T4), (N1), (N2) and Lemma 8.

## 7. Numerical landscape (code_B)

* `core.py`, `optlam.py`, `local_prog.py`: L² extremal value K_{Λ,E}(x,x) = 𝟙*W^{−1}𝟙, W the Gram matrix over E, 200–1500 bit arithmetic, analytic gradients. For E = two intervals (equal or not) and n = 8, 10, 14 the largest value over Λ found from 15 starting points of different types is always attained by an arithmetic progression with step 2π/h (h = distance of the intervals, up to their lengths) or by coinciding frequencies; the best progression is a local maximum up to finite-n corrections of relative size 10^{−2} per degree. Random starts end in worse local maxima (0.2–0.6 per degree below).
* `joint.py`: joint maximization over E, |E| = δ, and Λ (one-sided problem): the only configurations found with |E|/|I|·growth above 2 are polynomial-like. The best other local maxima are progressions with two arcs, |E|/T·e^γ ≈ 1.6–1.73 (one-sided), 8/π (two-sided), as predicted by folding.
* So for a given E the extremal Λ seems to be a progression (h = ∞ allowed). We did not find a counterexample. For K_{Λ,E} itself (not its exponential rate) it is false: for E = [−1, 3] and the evaluation at the point 0 of E, frequencies (2π/h){0, …, k−1} with multiplicity 2 and h slightly larger than 1 give K/n = 0.391 (n = 160, h = 1.02 and 1.05), more than simple progressions (0.325; limit 1/3) and polynomials (limit 1/(π√3) = 0.184) [numerical, `mult2.py`]; the limit for h → 1+ seems to be 5/12 (heuristic).

## 8. A second approach: the argument of the outer part (what is proved, what failed)

For p ∈ H_Λ let v_p be the argument on ℝ of the outer part of e^{−iλ_1z}p(z) in the upper half-plane ℂ₊ (zeros in ℂ₊ reflected); so v_p is the conjugate function of log|p|, and for a < b: v_p(a) − v_p(b) = Σ_k θ_k(a,b) − (λ_n − λ_1)(b − a)/2, θ_k = angle under which [a,b] is seen from the zero z_k. Consider

 **(H′)** osc_ℝ v_p ≤ π(n − 1).

This is Langer's zero counting lemma with harmonic measure instead of vertical strips.

**Lemma 11 [proved].** (H′) holds if p has no zeros in ℂ₊ (or none in the open lower half-plane).

*Proof.* Induction on n; n = 1 is trivial. Let c_1c_n ≠ 0, p ≠ 0 in ℂ₊, σ = λ_1 + λ_n, y_0 > h > 0, q(z) = p(z + iy_0), q^*(z) = conj q(z̄). R(z) = e^{iσz}q^*(z)/q(z) is holomorphic in ℂ₊ and continuous on its closure, |R| = 1 on ℝ. It is bounded: for Im z → ∞, q ~ c e^{iλ_1z}, q^* ~ c′e^{−iλ_nz}, so |R| is bounded for Im z ≥ Y; and |q| is bounded below on 0 ≤ Im z ≤ Y (otherwise a sequence of horizontal translates converges to an exponential sum Q ≢ 0 with a zero in Im z ≥ 0 > −y_0, and by Hurwitz' theorem q has zeros in Im z > −y_0). By the Phragmén–Lindelöf principle |R| ≤ 1 in ℂ₊, that is |p(x + i(y_0 − h))| ≤ e^{σh}|p(x + i(y_0 + h))|. So ∂_y log|p| ≥ −σ/2, which is Im(p′/p) ≤ (λ_1 + λ_n)/2 in ℂ₊. Hence p_1 = p′ − iλ_np satisfies Im(p_1/p) ≤ (λ_1 − λ_n)/2 < 0. So p_1, a sum with the n − 1 frequencies λ_1, …, λ_{n−1}, has no zeros in ℂ₊, and arg p_1 − arg p has a branch with values in (−π, 0). ∎

*Reduction [proved].* For fixed Λ, a, b the functional p ↦ v_p(a) − v_p(b) is pluriharmonic in the coefficients where p has no real zeros; so its supremum is attained at sums with n − 1 real zeros.
*[numerical]* (`herglotz_real.py`, `herglotz_local.py`, `selfsimilar.py`) For sums with zeros on both sides (n ≤ 10, degree ≤ 60; also self-similar sums with one term per scale, the worst case for large n) the supremum of osc v_p/π is n − 1, never above, and it is approached only when n − 1 real zeros coalesce. (H′) seems to be true, but we have no proof.

*Failed.* (a) (H′) does not imply (M): it is symmetric under log|p| → −log|p| and does not exclude high peaks (example u = −log⁺(κ|t|)). It gives only |E| ≤ 4s e^{−u(z)} max_{[0,T]}|z − t|²/Im z, u = m^{−1}log|p°|, z ∈ ℂ₊. (b) The one-step inequality osc v_p ≤ π + osc v_{p′−iμp} is false in general (1.0547π for n = 4). (c) |v_p| ≤ ½Σ|arg(c_{j+1}/c_j)| is false.

## 9. What is missing for (M)

1. *Many intervals, |E|/|I| → 0.* In Theorems 2 and 3 the constants depend on N, because each splitting costs a factor 1 + O(η_1). The scenario that is not excluded by our inequalities for N → ∞ is an envelope (1 − t/R)^m multiplied by a full resonance; (T1), (T2) allow for it a gain log N. It is excluded by counting zeros and frequencies: this is done in constructor_A.md (Theorem A′). So this point is settled there.
2. *Bounded ratio.* For two intervals and growth γ = m^{−1}log(|p(0)|/sup_E|p|) the constraints used here (T1 from 0 and from the maximum point of the gap, T2 from 0) give |E| ≤ c(γ)|I|/cosh²(γ/2) with c(1) = 1.09, c(2) = 1.24, c(4) = 1.46 [numerical, `two_int_bound.c`]; this proves (M) (4e^{−γ}) for γ ≤ 2 up to a rigorous evaluation, not for larger γ.
3. *Status of (M) after the later reports:* true for |E|/|I| ≤ δ_0 and n ≥ n_0(|E|/|I|) with the constant exactly 4 (constructor_B2.md, Theorem D), true for all ratios if the frequencies lie in an interval of length κ_0(n − 1)/|I| (Theorem C there). Open: ratios |E|/|I| ∈ (δ_0, 1) with a larger spread.
4. *Uniformity (item (3) of the task).* The reduction from all E, n to a limit problem is replaced by the theorems just quoted: the region |E|/|I| → 0 is covered by constructor_A.md and Theorem D, the region κ → 0 by Theorem C. In the remaining region (|E|/|I| ≥ δ_0, κ_0 ≤ κ ≤ K) limits of (1/n)log|p_n| exist along subsequences (NOTE.md, remark 1), and (M) is a statement about limit functions. For κ → ∞ we have no reduction with the constant 4 (constructor_B2.md, N.5).
5. *Are progressions extremal for a given E (item (1) of the task)?* Numerically yes for the exponential rate (Section 7), for two intervals; there is no proof. For the L² kernel itself it is false (last item of Section 7). The deduction "extremal Λ = progression ⟹ (M)" is correct for a single progression with step 2π/h: fold E modulo h and use the Remez inequality on the circle; this gives the constants 4 (h → ∞) and 8/π (h ≤ 2|I|), NOTE.md, remark 3.

## 10. Literature

Read: Nazarov 1993 (Chapter 1: Lemmas 1.2, 1.3, 1.6, Theorems 1.4, 1.5; the author's preprint file), the sheets N129 and N234, the exact paper of this project (statements, Section 3). For intervals and for measurable sets see the sheet. Searched on 29 December 2026 (arXiv API: Remez and exponential sums / exponential polynomials, Turán–Nazarov inequality): no sharp statement for disconnected sets and arbitrary real frequencies; the closest recent paper, O. Friedland, arXiv:2606.24823, states that no sharpness is claimed for the constant. Verdict for Theorems 1–3: NEW AS FAR AS WE CAN TELL (Theorems 2, 3 now superseded inside the project). Credit: the induction by splitting at the highest point of the gaps and the heavy property are new as far as we can tell; everything rests on the exact interval theorem.

## 11. Steps an auditor should attack hardest

1. Theorem 1: the telescoping sum of the 2N − 1 inequalities (3.1) and the hypothesis on *all* gaps in conv(E ∪ {x}).
2. (5.2): the use of (T2) with the end point b_k and the choice of K_*; the invariant R_y ≤ θ^{N′−k}R v(y) in Step 2; Lemma 4 (Jensen's formula, the exponent d ≤ m); the claim that y′ is not in a light interval.
3. Theorem 3: Lemma 7 (the factorial gain in the particular solution), Lemma 8 (the change of the proof in `turan-sharp-constant`, one factor kept), Lemma 10, and the order of the constants u_j, r_0, n_0 in 6.4.
4. Lemma 11: the boundedness of R(z) before the Phragmén–Lindelöf principle is used.

## 12. Proposed sheet text (LaTeX)

Only Theorem 1 is proposed here; for the other results see constructor_A.md and constructor_B2.md.

```latex
\item \emph{Sets with high gaps, every ratio.} Let $E\subset I$ be compact, $|E|>0$, let $|p(x)|=\sup_I|p|$ and suppose that $|p|$ reaches the value $|p(x)|$ in every gap of $E$
that lies in the convex hull of $E\cup\{x\}$. Then $\sup_I|p|\le n\,\rho(|I|/|E|)^{n-1}\sup_E|p|$, $\rho(r)=2r-1+2\sqrt{r^2-r}$, for all real frequencies and every ratio $|I|/|E|$.
In particular this holds if $E$ is a union of two intervals and the maximum of $|p|$ over $I$ is attained between them. (Apply the exact interval theorem to each component of $E$ and to the maximum points of
$|p|$ in the two adjacent gaps, and add the inequalities.)
```
