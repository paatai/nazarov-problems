Curated by Paata Ivanisvili

# Blind reconstruction A — target `jlm-constants-2` (problem N076)

Level 1: only the rules file and the statements file were read. The proofs below were found from the statements; the literature was opened afterwards, for §9.

## Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Z_p = \|∫_p^q x log x dx\| with the stated q, Z_0 = e²/4 | VALID | §1 |
| Theorem 1: both one-sided limits exist and equal −(2/3)δ³, for all 1 < α < 2 and δ > 0 | VALID | §2–§5 |
| Theorem 1: L(α,δ) = −(2/3)δ³ | VALID | §5 |
| Theorem 2: tails with constant −Z_p, p ∈ [0,1) and p > 1 | VALID | §2–§4, §6 |
| Theorem 2: L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}) for 0 < δ < 1 and −Z_{1+δ} for δ ≥ 1 | VALID, can be simplified | §6 |

**Corrections:** none are needed. **Simplification:** Z_{1+δ} < Z_{1−δ} for every 0 < δ < 1, so L(2,δ) = −Z_{1+δ} for every δ > 0 (§1(e)).

**By-products** (§7): log P{±(n(r) − r²) > δr^α} = −r⁴ Z_{1±δr^{α−2}} + O(r^α log r) for every 1 < α ≤ 2; and the point probabilities P{n(r) = ⌊r² + br^α⌋} = exp(−(2|b|³/3 + o(1)) r^{3α−2}) for every b ≠ 0 and every 1 < α < 2, including 1 < α ≤ 4/3.

The proof is self-contained: Jensen's formula, Jensen's inequality, the Gaussian density, Rouché, Stirling. The two theorems of Ghosh and Nishry are not used.

## Route

Let R = r², b_k² = R^k/k!, and let U(t) be the mean of log|F| on |z| = t.

1. By Jensen's formula between the radii r and √N, the event n(r) ≥ N (N > R) or n(r) ≤ N (N < R) forces U(r) ≤ (R/2)(1 − ψ(N/R)) + O(log r), outside an event of probability at most 3exp(−r⁶/2).
2. **Key lemma.** E exp(−(2−η)mU(r)) ≤ E ∏_{j<m} |F(re^{2πij/m})|^{−(2−η)}, by convexity of exp and rotation invariance. No net of rotations is needed. The right side is explicit, because the covariance matrix of the m values is circulant with determinant at least ∏_{k∈W} m b_k² for every window W of m consecutive integers.
3. Markov's inequality with W = {k : ψ(k/R) < ψ(N/R)} gives the upper bound exp(−R² Z_{N/R} + O(m log r)).
4. For the lower bound, the N-th Taylor term is made dominant on |z| = r, and only the m coefficients with b_k² ≥ r^{−20} b_N² (up to powers of r) are suppressed. The cost is R² Z_{N/R} + O(m log r).
5. If N − R = ±X with X = δr^α, then m = O(r^α) and R² Z_{N/R} ~ Σ_{|j|≤X} (X² − j²)/(2R) ~ (2/3)X³/R = (2/3)δ³ r^{3α−2}. The error r^α log r is of lower order exactly when α > 1.

## 0. Notation

R := r². b_k := r^k/√(k!), so log b_k² = k log R − log k!. ψ(x) = x log x − x + 1 for x > 0 and ψ(0) = 1. Since ψ′(x) = log x, ψ is convex, decreasing on [0,1], increasing on [1,∞), ψ(1) = 0, and ψ(x)/x → ∞. For y ≥ 0 let

ℓ(y) := |{x ≥ 0 : ψ(x) ≤ y}|,  G(y) := ∫_0^∞ (y − ψ(x))_+ dx = ∫_0^y ℓ(v) dv.

So Z_p = G(ψ(p)). Almost surely F is entire and F(0) = ζ_0 ≠ 0. Put U(t) := (1/2π)∫_0^{2π} log|F(te^{iθ})| dθ for t > 0 and U(0) := log|F(0)|. Jensen's formula reads

(0.1) U(t) − U(s) = ∫_s^t n(x) dx/x for 0 ≤ s < t.

Stirling's bounds (k/e)^k ≤ k! ≤ e√k (k/e)^k (k ≥ 1) and the identity R(1 − ψ(k/R)) = k log R − k log k + k give, for all integers k ≥ 0,

(0.2) R(1 − ψ(k/R)) − 1 − ½log(k+1) ≤ log b_k² ≤ R(1 − ψ(k/R)).

**Sums versus integrals.** For y ≥ 0 and R > 0,

(0.3) |Σ_{k≥0} R(y − ψ(k/R))_+ − R² G(y)| ≤ 2Ry.

*Proof.* Let f(x) = (y − ψ(x))_+; it increases on [0,1], decreases on [1,∞), and 0 ≤ f ≤ y. Let I_k = R∫_{k/R}^{(k+1)/R} f and K = ⌊R⌋. For k < K, f(k/R) ≤ I_k ≤ f((k+1)/R); for k > K the two inequalities are reversed; and 0 ≤ I_K ≤ y. Summation gives |Σ_k f(k/R) − Σ_k I_k| ≤ 2y. Multiply by R. ∎

## 1. Elementary facts about Z_p

(a) *Formula.* For p ≠ 1 the set {x ≥ 0 : ψ(x) < ψ(p)} is an interval with endpoints a < b, and {a,b} = {p,q} with q as in the statement: ψ(q) = ψ(p) is the equation q(log q − 1) = p(log p − 1); for p = 0 its solution is q = e; for p ≥ e one has ψ(p) ≥ 1 = ψ(0), so the interval starts at 0 and q = 0. Integrating by parts,
Z_p = ∫_a^b (ψ(p) − ψ(x)) dx = [x(ψ(p) − ψ(x))]_a^b + ∫_a^b x log x dx = ∫_a^b x log x dx,
because the boundary term vanishes at b, and at a either ψ(a) = ψ(p) or a = 0. So Z_p = |∫_p^q x log x dx|, and Z_0 = ∫_0^e x log x dx = e²/2 − e²/4 = e²/4.

(b) *Continuity.* G is continuous and strictly increasing, G(0) = 0. So p ↦ Z_p is continuous on [0,∞), and Z_p > 0 for p ≠ 1.

(c) *Behaviour at p = 1.* From ψ(1+s) = (s²/2)(1+o(1)) as s → 0 we get, as y → 0, ℓ(y) = 2√(2y)(1+o(1)) and G(y) = ∫_0^y ℓ = (4√2/3) y^{3/2}(1+o(1)). With y = ψ(p) = ½(p−1)²(1+o(1)) this is

(1.1) Z_p = (2/3)|p−1|³(1+o(1)) as p → 1.

(d) *Number of integers.* At most Rℓ(y) + 1 integers k ≥ 0 satisfy ψ(k/R) ≤ y, and at least Rℓ(y) − 1 satisfy ψ(k/R) < y, because these sets come from an interval of length Rℓ(y).

(e) *The minimum in Theorem 2.* For 0 < δ < 1, ψ(1−δ) − ψ(1+δ) = −∫_0^δ log(1−s²) ds > 0. As G is strictly increasing, Z_{1+δ} < Z_{1−δ}.

## 2. Two estimates for U

**Lemma 1 (U is not large).** For t ≥ 0 and B ≥ 0, P{U(t) ≥ t²/2 + B} ≤ 3exp(−½e^{2B}).

*Proof.* By concavity of log and Parseval, 2U(t) ≤ log((1/2π)∫|F(te^{iθ})|²dθ) = t² + log S, where S = Σ_k a_k|ζ_k|², a_k = e^{−t²}t^{2k}/k!, Σa_k = 1. The |ζ_k|² are independent exponential variables of mean 1, so E e^{S/2} = ∏(1 − a_k/2)^{−1} ≤ exp(Σa_k) = e, because (1 − a/2)e^a ≥ (1 − a/2)(1 + a) ≥ 1 for 0 ≤ a ≤ 1. By Markov, P{S ≥ e^{2B}} ≤ exp(1 − ½e^{2B}). ∎

**Lemma 2 (key lemma: U is not small).** Let r > 0, 0 < η ≤ 1, and let W be a set of m ≥ 1 consecutive non-negative integers. Then

(2.1) E exp(−(2−η)mU(r)) ≤ exp(−Σ_{k∈W} log b_k² + ½mηR + m log Γ(η/2)).

Consequently, for every real u,

(2.2) log P{U(r) ≤ u} ≤ −Σ_{k∈W}(log b_k² − 2u) + mη(R/2 − u) + m log Γ(η/2).

*Proof.* Let ω = e^{2πi/m}, z_j = rω^j (0 ≤ j < m).

*Step 1 (averaging over rotations).* For each j, U(r) = (1/2π)∫_0^{2π} log|F(z_je^{iτ})| dτ. Hence −(2−η)mU(r) = (1/2π)∫_0^{2π} g(τ) dτ with g(τ) = −(2−η)Σ_j log|F(z_je^{iτ})|, which is a.s. integrable in τ. Jensen's inequality for exp gives exp(−(2−η)mU(r)) ≤ (1/2π)∫_0^{2π} ∏_j|F(z_je^{iτ})|^{−(2−η)} dτ. Since (ζ_ke^{ikτ})_k has the law of (ζ_k)_k, the vector (F(z_je^{iτ}))_j has the law of w := (F(z_j))_j for each τ. By Tonelli,
E exp(−(2−η)mU(r)) ≤ E ∏_{j<m}|w_j|^{−(2−η)}.

*Step 2 (the covariance matrix).* w is a centred complex Gaussian vector with covariance Σ_{jl} = E w_j w̄_l = Σ_{k≥0} b_k²ω^{(j−l)k}. The vectors (ω^{js})_j, 0 ≤ s < m, are orthogonal eigenvectors of Σ with eigenvalues λ_s = mΣ_{k≡s (mod m)} b_k² > 0. Every λ_s is at most Λ := mΣ_k b_k² = me^R. Since W contains exactly one element of each residue class mod m, det Σ = ∏_sλ_s ≥ ∏_{k∈W} m b_k².

*Step 3 (the integral).* The density of w on ℂ^m is π^{−m}(det Σ)^{−1}exp(−w*Σ^{−1}w), and w*Σ^{−1}w ≥ |w|²/Λ. Hence
E∏_j|w_j|^{−(2−η)} ≤ (det Σ)^{−1}∏_j π^{−1}∫_ℂ|w_j|^{−2+η}e^{−|w_j|²/Λ}dA(w_j) = (det Σ)^{−1}(∫_0^∞ s^{η/2−1}e^{−s/Λ}ds)^m = (det Σ)^{−1}(Λ^{η/2}Γ(η/2))^m.
The logarithm of the right side is at most −Σ_{k∈W}log b_k² − (1 − η/2)m log m + ½mηR + m log Γ(η/2). The second term is ≤ 0. This is (2.1).

(2.2) follows from Markov's inequality: P{U(r) ≤ u} ≤ exp((2−η)mu) E exp(−(2−η)mU(r)). ∎

## 3. Upper bound for the probabilities

**Proposition 3.** Let r > 0, let N ≥ 0 be real, N ≠ R, p := N/R, y := ψ(p). Let E_N := {n(r) ≥ N} if N > R, and E_N := {n(r) ≤ N} if N < R. Let W := {k ∈ ℤ_{≥0} : ψ(k/R) < y}, m := |W|, k_W := max W. If m ≥ 1 and Ry ≥ 1, then for every B ≥ 0

P(E_N) ≤ 3exp(−½e^{2B}) + exp(−R²Z_p + 2Ry + m[2 + 2B + ½log(k_W+1) + log(2Ry)]).

*Proof.* *From n to U.* On E_N,

(3.1) U(r) ≤ U(√N) + (N/2)log(R/N) (with 0·log(R/0) := 0).

If N > R, then n(x) ≥ N for x ≥ r and (0.1) gives U(√N) − U(r) ≥ N log(√N/r). If 0 < N < R, then n(x) ≤ N for x ≤ r and (0.1) gives U(r) − U(√N) ≤ N log(r/√N). If N = 0, then n = 0 on (0,r) and U(r) = U(0).

By Lemma 1 with t = √N, outside an event of probability at most 3exp(−½e^{2B}) we have U(√N) < N/2 + B. Then (3.1) gives U(r) ≤ u with

u := N/2 + (N/2)log(R/N) + B = (R/2)(p − p log p) + B = (R/2)(1 − y) + B.

*Use of Lemma 2.* W is a set of consecutive integers because ψ is convex. By (0.2), for k ∈ W,
log b_k² − 2u ≥ R(y − ψ(k/R)) − 1 − 2B − ½log(k_W+1).
Also R/2 − u ≤ Ry/2. Take η := 1/(Ry) ≤ 1; then mη(R/2 − u) ≤ m/2, and log Γ(η/2) ≤ log(2/η) = log(2Ry), because Γ(x) = Γ(1+x)/x ≤ 1/x on (0,1]. By (2.2) and (0.3),
log P{U(r) ≤ u} ≤ −Σ_{k≥0}R(y − ψ(k/R))_+ + m[2 + 2B + ½log(k_W+1) + log(2Ry)]
≤ −R²Z_p + 2Ry + m[2 + 2B + ½log(k_W+1) + log(2Ry)]. ∎

## 4. Lower bound for the probabilities

**Proposition 4.** For every P ≥ 1 there is r_0(P) such that for all r ≥ r_0(P) and all integers N with 0 ≤ N ≤ PR, with p := N/R, y := ψ(p),

−log P{n(r) = N} ≤ R²Z_p + 2Ry + |J|(1 + ½log(N+1) + log(8|J|²)) + 2,

where J := {k ∈ ℤ_{≥0}, k ≠ N : R(ψ(k/R) − y) ≤ 20 log r} (and the third term is 0 if J = ∅). Moreover |J| ≤ Rℓ(y + 20R^{−1}log r) + 1.

*Proof.* The bound for |J| is §1(d). Put A := 1 + ½log(N+1). By (0.2), for all k ≥ 0,

(4.1) log(b_k²/b_N²) ≤ R(y − ψ(k/R)) + A.

Let J′ be the set of all k ≥ 0 with k ≠ N, k ∉ J. Consider the event Ω given by
|ζ_N| ≥ 1; |ζ_k| ≤ b_N/(2|J|b_k) for k ∈ J; |ζ_k| ≤ r(k+1) for k ∈ J′.

*On Ω we have n(r) = N if r ≥ r_0(P).* First, Σ_{k∈J}|ζ_k|b_k ≤ ½b_N. Next, Σ_{k∈J′}|ζ_k|b_k ≤ σb_N with σ := Σ_{k∈J′}r(k+1)b_k/b_N. Choose x_0 = x_0(P) ≥ 1 with ψ(x) ≥ x + sup_{[0,P]}ψ for x ≥ x_0. By (4.1), b_k²/b_N² ≤ e^Ar^{−20} for k ∈ J′, and b_k²/b_N² ≤ e^{A−k} for k ≥ x_0R. As e^{A/2} ≤ 2(PR+1)^{1/4},
σ ≤ 2(PR+1)^{1/4}[r·(x_0R+1)²·r^{−10} + Σ_{k≥x_0R}r(k+1)e^{−k/2}] → 0 as r → ∞, uniformly in N ≤ PR.
So σ < ½ for r ≥ r_0(P), and Σ_{k≠N}|ζ_k|b_k < b_N ≤ |ζ_N|b_N. On |z| = r this says |F(z) − ζ_Nz^N/√(N!)| < |ζ_Nz^N/√(N!)|. By Rouché's theorem F has exactly N zeros in {|z| < r}.

*Probability of Ω.* The conditions are independent. (i) P{|ζ_N| ≥ 1} = e^{−1}. (ii) ∏_{k∈J′}P{|ζ_k| ≤ r(k+1)} ≥ 1 − Σ_{k≥0}e^{−r²(k+1)²} ≥ 1 − 1/(e^{r²}−1) ≥ ½ if r² ≥ log 3. (iii) For s > 0, P{|ζ_k| ≤ s} = 1 − e^{−s²} ≥ ½min(1,s²), so −log P{|ζ_k| ≤ s} ≤ log 2 + (log s^{−2})_+. With s^{−2} = 4|J|²b_k²/b_N² and (4.1), for k ∈ J,
−log P{|ζ_k| ≤ b_N/(2|J|b_k)} ≤ log(8|J|²) + (log(b_k²/b_N²))_+ ≤ log(8|J|²) + A + R(y − ψ(k/R))_+.
Adding everything and using (0.3) and 1 + log 2 < 2 gives the claim. ∎

## 5. Proof of Theorem 1

Fix 1 < α < 2 and δ > 0; r → ∞. For N = R ± δr^α + O(1) we have p = N/R = 1 ± δr^{α−2}(1+o(1)), because r^{−2} = o(r^{α−2}). So by §1

(5.1) y = ψ(p) = ½δ²r^{2α−4}(1+o(1)), Ry = O(r^{2α−2}), Rℓ(y) = 2δr^α(1+o(1)), R²Z_p = (2/3)δ³r^{3α−2}(1+o(1)).

**Upper bounds.** Let N := R + δr^α for the upper tail and N := R − δr^α for the lower tail (N > 0 for large r). The events {n(r) − r² > δr^α} and {n(r) − r² < −δr^α} are contained in E_N. In Proposition 3, Ry → ∞, m = 2δr^α(1+o(1)), k_W ≤ 2R. Take B := 3 log r. Then

P(E_N) ≤ 3e^{−r⁶/2} + exp(−R²Z_p + O(r^{2α−2}) + O(r^α log r)).

Since α > 1, both error terms are o(r^{3α−2}); since 3α − 2 < 4, the first term is negligible. So the limsup of r^{−(3α−2)}log P is at most −(2/3)δ³ for both tails.

**Lower bounds.** Let N_+ := ⌊R + δr^α⌋ + 1 and N_− := ⌈R − δr^α⌉ − 1 (≥ 0 for large r). Then {n(r) = N_+} ⊂ {n(r) − r² > δr^α} and {n(r) = N_−} ⊂ {n(r) − r² < −δr^α}. Apply Proposition 4 with P = 2. As 2α − 4 > −2, we have R^{−1}log r = o(y), so |J| ≤ Rℓ(y(1+o(1))) + 1 = O(r^α). Hence, by (5.1),

−log P{n(r) = N_±} ≤ R²Z_p + O(r^{2α−2}) + O(r^α log r) = (2/3)δ³r^{3α−2}(1+o(1)).

So both one-sided limits exist and equal −(2/3)δ³. The two-sided probability is the sum of the two one-sided ones, so it lies between their maximum and twice their maximum, and L(α,δ) = −(2/3)δ³. ∎

## 6. Proof of Theorem 2

**Tails.** Let p ∈ [0,1) or p > 1, and y := ψ(p) > 0. *Upper bound:* Proposition 3 with N := pR and B := 3 log r. Here m = O(r²) and Ry = O(r²), so P(E_N) ≤ 3e^{−r⁶/2} + exp(−Z_pr⁴ + O(r² log r)), where E_N = {n(r) ≤ pr²} for p < 1 and E_N = {n(r) ≥ pr²} for p > 1. *Lower bound:* let N := ⌊pR⌋ if p < 1 and N := ⌈pR⌉ if p > 1. Then {n(r) = N} ⊂ E_{pR}. Proposition 4 (with P := p + 1, |J| = O(r²)) gives −log P{n(r) = N} ≤ r⁴Z_{N/R} + O(r² log r), and Z_{N/R} → Z_p by §1(b). So r^{−4}log P(E_{pR}) → −Z_p.

**L(2,δ).** Let 0 < δ < 1. The event {|n(r) − r²| > δr²} is the disjoint union of {n(r) > (1+δ)r²} and {n(r) < (1−δ)r²}. Each is contained in the corresponding non-strict tail event, and each contains a point event, {n(r) = ⌊(1+δ)R⌋ + 1} or {n(r) = ⌈(1−δ)R⌉ − 1}, whose N/R tends to 1 ± δ. The argument above gives probabilities exp(−(Z_{1±δ} + o(1))r⁴) for the two strict events. Their sum gives L(2,δ) = −min(Z_{1−δ}, Z_{1+δ}), which is −Z_{1+δ} by §1(e). If δ ≥ 1, then {n(r) < (1−δ)r²} is empty, because n(r) ≥ 0 ≥ (1−δ)r², and only the upper tail remains: L(2,δ) = −Z_{1+δ}. ∎

## 7. By-products, and where the hypotheses are used

**(i) One formula with an error term.** For fixed 1 < α ≤ 2, δ > 0 (δ < 1 for the lower tail if α = 2), §5–§6 prove

log P{±(n(r) − r²) > δr^α} = −r⁴Z_{1±δr^{α−2}} + O(r^α log r).

(Replacing N_±/R by 1 ± δr^{α−2} changes R²Z by O(Rℓ(y)|log p|), which is O(r^{2α−2}) for α < 2 and O(r²) for α = 2.) Expanding ψ at 1 gives Z_{1±ε} = (2/3)ε³ ∓ (1/3)ε⁴ + O(ε⁵). So for 4/3 < α < 2 there is a second-order term, of opposite sign for the two tails:

log P{±(n(r) − r²) > δr^α} = −(2/3)δ³r^{3α−2} ± (1/3)δ⁴r^{4α−4} + O(r^{5α−6} + r^α log r).

**(ii) Point probabilities, uniform version.** Let N = N(r) ≥ 0 be integers with |N − r²| ≤ C_0r² and |N − r²|/(r√(log r)) → ∞. Then log P{n(r) = N} = −(1+o(1))r⁴Z_{N/r²}, and the same holds for P(E_N).
*Proof.* Let X = |N − R|, p = N/R, y = ψ(p). For p ∈ [0, C_0+1], ψ(p)/(p−1)² lies between two positive constants, and so do ℓ(y)/y^{1/2} and G(y)/y^{3/2} for bounded y > 0. So Ry ≍ X²/R → ∞, Ry = O(X), m ≍ X, cX³/R ≤ R²Z_p = O(r⁴), and |J| ≤ CR(X²/R² + R^{−1}log r)^{1/2} + 1 = O(X). Propositions 3 (with B = 3 log r) and 4 give −log P = R²Z_p + O(X log r), and X log r = o(X³/R). ∎
In particular P{n(r) = ⌊r² + br^α⌋} = exp(−(2|b|³/3 + o(1))r^{3α−2}) for all b ≠ 0 and 1 < α < 2.

**(iii) Role of α > 1.** It is used twice: r^α log r = o(r^{3α−2}), and R^{−1}log r = o(ψ(p)). At α = 1 the main term and the error are r and r log r, so nothing follows there. This agrees with the section "Not claimed".

**(iv) Why 4/3 does not appear.** Both propositions involve only the m ≈ 2δr^α coefficients whose Taylor terms compete with the N-th one. An argument that pays O(log r) for each of about r² coefficients has error r² log r, which is o(r^{3α−2}) only for α > 4/3. The error term O(r² log² r) in the published Theorem 6 (§9) has this size.

## 8. Checks

**Special and degenerate cases.**
- p = 0 (hole): Z_0 = e²/4, the known hole constant (Nishry, arXiv:0903.4970v2). *Remark for the match:* the ICM survey prints 3e²/4 in Section 1.4.3. That is the value in version 1 of the same paper; version 2 (2016) corrects it to e²/4, in agreement with Theorem 2.
- p = e: both descriptions of q give q = 0, and Z_e = Z_0 = e²/4, because ψ(e) = ψ(0) = 1.
- p → ∞: Z_p = p²(2 log p − 1)/4. With p = γr^{α−2}, α > 2, this gives formally r⁴Z_p ~ (α/2 − 1)γ²r^{2α}log r, which is Krishnapur's overcrowding constant.
- p → 1: Theorem 2 with 1 ± δ replaced by 1 ± δr^{α−2} reproduces Theorem 1, by (1.1). The exponent 3α − 2 is that of Nazarov, Sodin and Volberg.
- δ = 1, α = 2: the hole {n(r) = 0} is not in {|n(r) − r²| > r²}. Including it would change nothing, because Z_2 = 0.4496 < Z_0 = 1.8473.
- The statements are not trivial: the limits are finite and non-zero, and n(r) − r² has typical size r^{1/2}, much smaller than r^α.

**Numerics** (folder `code_blind_A/`; the proofs do not depend on them).

Notation: S_r(N) := Σ_k(log b_k² − log b_N²)_+, the exact discrete form of R²Z_{N/R}.

1. *Constants* (`constants.py`). The two formulas for Z_p agree to 14 digits for ten values of p between 0 and 5. Z_{1+δ} < Z_{1−δ} on a grid of 2000 values of δ. S_r(N)/(δ³r^{3α−2}) → 2/3: for r = 3000 and both tails it is between 0.6663 and 0.6673 for α ∈ {1.1, 1.2}, δ ∈ {0.5, 1}, and 0.6651 / 0.6683 (upper / lower tail) for α = 4/3, δ = 1. For p ∈ {0, 0.5, 1.5, 2, 3}, S_r(⌊pr²⌋)/r⁴ agrees with Z_p to within 3·10⁻⁵ at r = 1000.

2. *Two-sided bounds for finite r* (`squeeze.py`). Lemma 1, Lemma 2 and the Rouché event, with numerically optimized parameters, give explicit bounds for log P{n(r) − r² > δr^α}/(δ³r^{3α−2}). They close in on −2/3 also for α ≤ 4/3:

| α | δ | r = 10³ | r = 10⁴ | largest r |
|---|---|---|---|---|
| 1.2 | 2 | [−1.046, −0.189] | [−0.847, −0.413] | [−0.751, −0.542], r = 10⁵ |
| 4/3 | 2 | [−0.720, −0.557] | [−0.681, −0.637] | [−0.672, −0.656], r = 6·10⁴ |
| 1.5 | 1 | [−0.681, −0.611] | [−0.666, −0.657] | |
| 1.8 | 1 | [−0.594, −0.592] | | |

The last row converges slowly because of the term (1/3)δr^{α−2} of §7(i); for the lower tail the interval is [−0.765, −0.764]. For α = 1.2, δ = 1 the closed forms of Propositions 3 and 4 alone, with m and |J| replaced by their asymptotic values, give [−2/3 − 0.018, −2/3 + 0.035] at r = 10^{10} (`props.py`). The same script checks −(Prop. 4) ≤ optimized lower bound ≤ optimized upper bound ≤ (Prop. 3) in 16 cases.

3. *Key lemma* (`lemma2.py`). For r ∈ {1, 1.5, 2}, m ≤ 4 and η ∈ {0.6, 1}, simulation confirms each step: E e^{−(2−η)mU(r)} ≤ E∏|F(z_j)|^{−(2−η)} ≤ (det Σ)^{−1}(Λ^{η/2}Γ(η/2))^m ≤ the bound (2.1). For m = 1 the second quantity is known exactly and agrees within the sampling error.

4. *Rare events* (`splitting_table.py`, `combine_splitting.py`). Multilevel splitting estimates the true tail probabilities P{n(r) ≥ N} (N > r²) and P{n(r) ≤ N} (N < r²). All values are natural logarithms.

| r | N | N − r² | log P (runs combined) | single runs | explicit bounds | −S_r(N) |
|---|---|---|---|---|---|---|
| 2 | 0 | −4 | −17.6 | −18.0 … −17.3 (4) | [−52.2, −1.5] | −13.8 |
| 2 | 14 | +10 | −82.5 | −86.1 … −81.8 (4) | [−142.9, −12.4] | −83.0 |
| 3 | 0 | −9 | −106.8 | −116.2 … −106.1 (4) | [−207.1, −28.4] | −102.7 |
| 3 | 3 | −6 | −24.1 | −24.5 … −23.8 (4) | [−88.5, 0.0] | −18.2 |
| 3 | 18 | +9 | −44.3 | −44.6 … −44.0 (4) | [−125.9, −1.1] | −42.1 |
| 3 | 22 | +13 | −114.3 | −117.5 … −113.1 (4) | [−210.8, −11.7] | −105.6 |
| 4 | 4 | −12 | −111.1 | −112.1 … −110.2 (4) | [−250.5, −12.3] | −104.2 |
| 4 | 8 | −8 | −30.7 | −31.1 … −30.4 (4) | [−127.7, 0.0] | −23.2 |
| 4 | 28 | +12 | −63.4 | −65.4 … −62.2 (4) | [−185.9, −1.7] | −59.0 |
| 4 | 32 | +16 | −136.3 | −165.3 … −135.0 (4) | [−278.4, −10.8] | −125.0 |
| 6 | 18 | −18 | −137.8 | −149.0 … −137.1 (2) | [−371.2, −9.0] | −133.1 |
| 6 | 54 | +18 | −103.6 | −108.5 … −102.9 (2) | [−312.5, −2.8] | −93.7 |

Every estimate lies between the explicit bounds. The ratio −log P/S_r(N) is between 0.99 and 1.11 in the nine cases with S_r(N) > 40, and about 1.3 in the three cases with S_r(N) < 25. The single runs scatter by a few percent, and by more for r = 4, N = 32, where a run can stay in a less likely configuration; the combined value is the logarithm of the mean of the estimates of P. This is a plausibility check of the leading term, not a precise measurement.

## 9. The question on the sheet, and the literature

**Which α are answered.** Nazarov and Sodin (ICM 2010, Section 1.4.3) ask, for α ≤ 2 and δ > 0, whether lim r^{−φ(α)} log P{|n(r) − r²| > δr^α} exists, and for its value. Theorems 1 and 2 answer this completely for **1 < α ≤ 2**: the limit is −(2/3)δ³ for 1 < α < 2 and −Z_{1+δ} for α = 2. They give nothing for α ≤ 1.

**What is in print** (read in the arXiv versions 1609.00084v2 and 1810.03268).

| Range | Point probability | Tail version |
|---|---|---|
| α = 2 | Ghosh–Nishry, CPAM, Theorem 6 | in print inside the proof of that theorem, not as a stated theorem |
| 4/3 < α < 2 | stated: CPAM (8.1); Constr. Approx., Theorem 5.2; no written proof in either place | not stated for the GEF |
| 1 < α ≤ 4/3, lower bound for P | asserted without proof in both papers for all of (1,2) | Krishnapur 2006, Theorem 4: upper tail, with constant 1 instead of 2/3 |
| 1 < α ≤ 4/3, upper bound for P | called "plausible" in both papers | not found |

*Details.* (a) For α = 2, Section 4.4 of the CPAM paper bounds P{n(r) ≤ pr²}, p ∈ [0,1), by exp(−Z_pr⁴ + O(r² log² r)). It says that the bounds for {n(r) ≥ pr²}, p > 1, "are obtained in a similar way" and leaves the details for the reader. With the lower bound of its Section 6 for the point probability, this is the tail version. I did not find the formula for L(2,δ) stated as an answer to the question.
(b) For 4/3 < α < 2, both papers only announce the point asymptotics ("Our methods allows us to also consider smaller fluctuations"; "Using the results of [32], together with the approach of [40] it is possible to establish finer asymptotics"). The tail statement in the Constr. Approx. paper (Theorem 6.1) concerns finite β-Ginibre ensembles, not the GEF.
(c) For 1 < α ≤ 4/3, the CPAM paper writes "It is plausible the result (8.1) holds in the whole range b ∈ (1,2)", and the Constr. Approx. paper says the same. Nazarov, Sodin and Volberg (2008) have the exponent only, with r^{±ε} losses. I went through the titles of the works citing the two Ghosh–Nishry papers (25 and 32 entries in a public citation index, December 2026) and searched the full text of eight related papers (among them Nishry–Wennman 2024, Mor Waknin 2025, Nishry–Yakir 2025, Dinh–Ghosh–Wu 2024) for this law. None proves the sharp upper bound in this range. Nishry and Yakir (2025), who treat a hierarchical plasma, quote the Constr. Approx. paper for α ∈ (4/3,2) only.

**Literature verdict.** For 1 < α ≤ 4/3 Theorem 1 appears to be new: the sharp upper bound for P, hence the existence and the value of the limit. For 4/3 < α < 2 the constant is in print for point probabilities, without a written proof; the tail version follows from the same kind of argument but is not stated. For α = 2 the result is in print in substance. This rests on a search, not on a complete survey.

**References.** F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, ICM 2010, arXiv:1003.4237. F. Nazarov, M. Sodin, A. Volberg, Comm. Math. Phys. 284 (2008) 833–865, arXiv:0707.3863. M. Krishnapur, J. Stat. Phys. 124 (2006) 1399–1423, arXiv:math/0510588. S. Ghosh, A. Nishry, Comm. Pure Appl. Math. 72 (2019) 3–62, arXiv:1609.00084. S. Ghosh, A. Nishry, Constr. Approx. 48 (2018) 101–136, arXiv:1810.03268. A. Nishry, *Asymptotics of the hole probability for zeros of random entire functions*, arXiv:0903.4970 (v1 2009, v2 2016). A. Nishry, O. Yakir, Prob. Math. Phys. 6 (2025) 1245–1290, arXiv:2403.03603.

## 10. Files

`constants.py` (Z_p, minimum, sums S_r(N)); `bounds.py`, `squeeze_core.py`, `squeeze.py` (explicit bounds from Lemma 1, Lemma 2 and Rouché, for finite r); `props.py` (closed forms of Propositions 3 and 4 against the optimized bounds); `lemma2.py` (direct test of Lemma 2); `splitting.c`, `splitting_table.py`, `combine_splitting.py` (rare-event Monte Carlo); `splitting.py` (independent first implementation, used to cross-check the C code). Outputs: `out_*.txt`. Every script runs as a single process.

Completed on Monday 21 December 2026, 23:28 PT.
