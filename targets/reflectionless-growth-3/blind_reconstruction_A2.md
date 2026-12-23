Curated by Paata Ivanisvili

# Blind reconstruction A2 (level 1): blow-down of light sequences and uniqueness on the whole line (N060)

## 1. Verdict table

| Claim | Verdict | Where |
|---|---|---|
| Theorem 1, blow-down (J = {0,1,2,…} and J = ℤ) | VALID | Section 4 |
| Theorem 2, uniqueness on the whole line for light sequences | VALID | Section 6 |
| Corollary 3, periodic weights | VALID | Section 7 |
| Corollary 4, unweighted families of parallel hyperplanes | VALID | Section 7 |

No correction of the statements is needed. The proofs use the allowed facts (V), (S), (L), the statements of `blind_statements_A.md`, and lemmas of my own report `blind_reconstruction_A.md` (quoted as A-3.2, A-4.1, …).

**Status and times** (Pacific time, 22 December 2026). Statements file read 11:45 (md5 78df3cf2151a930a4344f395cd4ded2e). Level 1 throughout: `blind_hints_A2.md`, the constructor's reports, the sketch, audits, code of the folder and `reflectionless-growth-2` were not opened. The route was complete before any literature search. First version with complete proofs 12:14; final version 12:37.

**Route in a few lines.** (1) Between two consecutive atoms the field differs from its constant value on the atoms only by the fields of the two neighbours. Integrated over the gaps this gives an L¹ estimate that tends to 0 after rescaling a light solution, because light sequences have relatively small gaps. So every rescaled limit has a constant field almost everywhere; this forces full support and no mass at infinity, and (V), (S) identify the limit. (2) If all atoms to the left of −m are removed from a whole-line solution, the gaps grow, and the growth factor is monotone in the index. Letting m → ∞ one gets one whole-line solution D* such that D*_i/d_i is nonincreasing in i for every solution d. By the blow-down both solutions distribute the mass symmetrically at infinity, and a monotone quotient with equal averages at both ends is constant.

## 2. Notation

As in report A: gaps d_i = x_{i+1} − x_i, φ(D;s) = D^{−β} − (D+s)^{−β}, F_i(d) = Σ_jw_j[k(x_{i+1}−x_j) − k(x_i−x_j)]. For a measure ν of restricted growth, Φ_ν(x) − Φ_ν(y) := ∫[k(x−t) − k(y−t)]dν(t); at an atom x the atom itself contributes 0 to k(x−t). The integral converges absolutely for almost all x, y, and at all atoms if ν is a sum of point masses without finite accumulation points. Φ_ν is defined up to an additive constant.

## 3. The L¹ estimate in the gaps

**Lemma 3.1.** Let ν = Σ_{j∈Λ}w_jδ_{x_j} (Λ an interval of ℤ, x_j increasing, no finite accumulation points, restricted growth) and let Φ_ν(x_i) = c + λx_i for all i ∈ Λ with some λ ≥ 0, c ∈ ℝ. If l, l+1 ∈ Λ and x_l < x < x_{l+1}, then
(3.1) |Φ_ν(x) − c − λx| ≤ 2[w_l(x−x_l)^{−β} + w_{l+1}(x_{l+1}−x)^{−β}],
and hence ∫_{x_l}^{x_{l+1}}|Φ_ν(x) − c − λx|dx ≤ C_β(w_l + w_{l+1})(x_{l+1}−x_l)^{1−β}.

Proof. Let g = x_{l+1}−x_l and let Ψ(x) be Φ_ν(x) − c − λx minus the contributions of the atoms l, l+1. All other atoms lie outside (x_l,x_{l+1}) and k decreases on (−∞,0) and on (0,∞), so Ψ is nonincreasing on [x_l,x_{l+1}]. The equations at x_l and x_{l+1} say Ψ(x_l) = w_{l+1}g^{−β} and Ψ(x_{l+1}) = −w_lg^{−β}. So |Ψ| ≤ (w_l+w_{l+1})g^{−β}, and Φ_ν(x) − c − λx = Ψ(x) + w_l(x−x_l)^{−β} − w_{l+1}(x_{l+1}−x)^{−β}. ∎

**Lemma 3.2 (relative size of the gaps).** Let ν = Σ_{j∈J}w_jδ_{p_j} be as in Theorem 1. For n ≥ 1 let r_n = (p_{n+1}−p_n)/(p_n−p_0). Then r_n^β[1 − (1+r_n)^{−β}] ≤ (w_n+w_{n+1})/(w_0+…+w_{n−1}). If (w_j) is light, then r_n → 0.

Proof. F_n = 0 and φ(D;g) decreases in D, so with g = p_{n+1}−p_n, (w_n+w_{n+1})g^{−β} ≥ Σ_{0≤j<n}w_jφ(p_n−p_j;g) ≥ (w_0+…+w_{n−1})φ(p_n−p_0;g). Multiply by g^β. If W_n = w_0+…+w_n and w_n/W_n → 0, then W_{n−1}/W_n → 1, so w_n/W_{n−1} → 0 and w_{n+1}/W_{n−1} → 0. ∎

## 4. Proof of Theorem 1 (blow-down)

Let ν_R(E) = ν(RE)/c(R). Then ∫(1+|t|)^{−1−β}dν_R = 1, and ν_R is k-reflectionless. Let R_n → ∞. After passing to a subsequence, ν_n := ν_{R_n} → ν_* vaguely, and ∫_{|t|>A}|t|^{−1−β}dν_n → τ(A) for all A in a dense set; let τ = lim_{A→∞}τ(A) ≥ 0. Then
(4.1) ∫(1+|t|)^{−1−β}dν_* + τ = 1.
Let 𝒥 = (0,∞) if J = {0,1,…} and 𝒥 = ℝ if J = ℤ.

*Step 1: the limit field.* Let I ⊂ 𝒥 be a compact interval. In the variable x/R_n the atoms p_j/R_n have gaps that tend to 0 uniformly on I: for J = ℤ_{≥0} this is Lemma 3.2 (and p_j/R_n → 0 for fixed j), for J = ℤ use Lemma 3.2 also for the reflected sequence. So for large n every point of I lies in a gap with both end points in the 1-neighbourhood I′ of I, and by Lemma 3.1 (λ = 0; Φ_n := Φ_{ν_n} with the constant value c_n on the atoms)
∫_I|Φ_n(x) − c_n|dx ≤ C_β(max gap)^{1−β}·2ν_n(I′) → 0.
On the other hand, for x, y ∈ I and A large,
Φ_n(x) − Φ_n(y) = ∫_{|t|≤A}[k(x−t) − k(y−t)]dν_n − (1+O_I(1/A))β(x−y)∫_{|t|>A}|t|^{−1−β}dν_n
(k(x−t) − k(y−t) = −β(x−y)|t|^{−1−β}(1+O(1/|t|)) for both signs of t). Since k is locally integrable, the first integral converges in L¹(I×I) to the same expression with ν_* (if ν_*({±A}) = 0). Letting n → ∞, then A → ∞, we get for almost all x, y ∈ 𝒥
(4.2) Φ_{ν_*}(x) − Φ_{ν_*}(y) − βτ(x−y) = 0.

*Step 2: τ = 0.* For a measure σ of restricted growth and fixed y, (1/A)∫_A^{2A}|Φ_σ(x) − Φ_σ(y)|dx = o(A) for almost every y: we have σ([−4A,4A]) = o(A^{1+β}) and ∫_{1<|t|≤4A}|t|^{−β}dσ = o(A) by restricted growth; for |t| ≤ 4A use ∫_A^{2A}|x−t|^{−β}dx ≤ CA^{1−β}, and for |t| > 4A use |k(x−t) − k(y−t)| ≤ CA|t|^{−1−β}. So (4.2) with x ∈ (A,2A) ⊂ 𝒥 gives βτA ≤ o(A), that is τ = 0.

*Step 3: supp ν_* is the closure of 𝒥.* By (4.1) ν_* ≠ 0. Suppose ν_*(I) = 0 for an open interval I ⊂ 𝒥. On I the function Φ_{ν_*} is smooth with the derivative −β∫|x−t|^{−1−β}dν_*(t) < 0, which contradicts (4.2). For J = ℤ_{≥0}, supp ν_* ⊂ [0,∞), because all but the finitely many atoms p_j < 0 lie in [0,∞) and those tend to 0 after rescaling.

*Step 4: identification.* Since τ = 0, sup_n∫_{|t|>A}|t|^{−1−β}dν_n → 0 as A → ∞ (for each single n this holds by restricted growth). By (V) ν_* is k-reflectionless, and by (S) ν_* = b·m_1 if J = ℤ and ν_* = b·t_+^{β/2}dt if J = ℤ_{≥0}. By (4.1) with τ = 0 the constant b is determined by ∫(1+|t|)^{−1−β}dν_* = 1. So the limit does not depend on the subsequence, and ν_R → ν_* as R → ∞.

*Step 5: the ratios.* The limits have no atoms, so ν_R([0,s]) → ν_*([0,s]) and ν_R([−1,0]) → ν_*([−1,0]), and the denominators ν_*([0,1]), ν_*([−1,0]) (for J = ℤ) are positive. This gives s^{1+β/2} and s. ∎

## 5. Removing the atoms on one side

**Lemma 5.1.** Let Λ = {a, …, b} be finite, let v^r, v^l > 0 be functions of i ∈ {a, …, b−1}, v^r nondecreasing and v^l nonincreasing. Let d, e > 0 satisfy F_i(d) = (v_i^r + v_i^l)d_i and F_i(e) = v_i^re_i for a ≤ i ≤ b−1. Then e_i/d_i is nonincreasing in i.

Proof. We use the path and the notation of the proof of A-4.1: v_i(t) = v_i^r + (1−t)v_i^l, 0 ≤ t ≤ 1, d(0) = d; as there, d(t) exists, is C¹, and d(1) = e by uniqueness (A-3.2). With ρ_i = (log d_i)′,
(5.1) Σ_{l≠i}a_{il}(ρ_l−ρ_i) = −v_i^l + (1+β)v_i(t)ρ_i.
At an index where ρ is minimal the left side is ≥ 0, so ρ > 0 everywhere. At an index where ρ is maximal the left side is ≤ 0, so
(5.2) (1+β)(1−t)ρ_i ≤ (1−t)max_lv_l^l/v_l(t) ≤ 1 for all i.
Suppose that ρ is not nonincreasing, and let M = max{ρ_{i′}−ρ_i : i ≤ i′} > 0 be attained at i < i′. Step 4 of the proof of A-4.1, applied to −ρ, uses only the properties (4.4) of the rates and gives Σ_la_{i′l}(ρ_l−ρ_{i′}) ≤ Σ_la_{il}(ρ_l−ρ_i). By (5.1), −v_{i′}^l + (1+β)v_{i′}(t)ρ_{i′} ≤ −v_i^l + (1+β)v_i(t)ρ_i. But
[−v_{i′}^l + (1+β)v_{i′}(t)ρ_{i′}] − [−v_i^l + (1+β)v_i(t)ρ_i]
= (1+β)v_{i′}(t)(ρ_{i′}−ρ_i) + (v_i^l − v_{i′}^l)[1 − (1+β)(1−t)ρ_i] + (1+β)(v_{i′}^r − v_i^r)ρ_i ≥ (1+β)v_{i′}(t)M > 0
by (5.2), a contradiction. So ρ(t) is nonincreasing in i for every t, and so is log(e_i/d_i) = ∫_0^1ρ_idt. ∎

**Lemma 5.2.** Let (w_j)_{j∈ℤ} be positive with Σ_{j<0}w_j = Σ_{j>0}w_j = ∞, let Σw_jδ_{p_j} be k-reflectionless, p_j increasing, p_j → ±∞, with gaps d_i. For m ≥ 1 let D^{(m)} be the gaps of the half-line solution for the weights (w_j)_{j≥−m} (Theorem 1 of `blind_statements_A.md`). Then D_i^{(m)}/d_i is nonincreasing in i ≥ −m.

Proof. Let n > 0, Λ_n = {−m, …, n}. As F_i = 0 for the full sequence, F_i^{Λ_n}(d) = (v_i^r + v_i^l)d_i with
v_i^r = βΣ_{j>n}w_javg_{y∈[p_i,p_{i+1}]}(p_j−y)^{−1−β}, v_i^l = βΣ_{j<−m}w_javg_{y∈[p_i,p_{i+1}]}(y−p_j)^{−1−β}.
v^r > 0 is nondecreasing and v^l > 0 is nonincreasing in i. Let e^{(n)} solve F_i^{Λ_n}(e) = v_i^re_i (it exists by the path in Lemma 5.1). By Lemma 5.1, e_i^{(n)}/d_i is nonincreasing in −m ≤ i ≤ n−1. Let ε^{(n)} = e^{(n)}/e_0^{(n)}. Then F_i^{Λ_n}(ε^{(n)}) = λ_i^{(n)}ε_i^{(n)}, λ_i^{(n)} = (e_0^{(n)})^{1+β}v_i^r. Here λ_0^{(n)} ≤ w_0+w_1, and λ_i^{(n)}/λ_0^{(n)} = v_i^r/v_0^r → 1 as n → ∞ for fixed i, because p_n → ∞. By A-5.1 the quotients of neighbouring gaps are bounded above and below uniformly in n. So the proof of A-5.2 applies without change (with λ_N replaced by λ_i^{(n)}, whose limit does not depend on i): along a subsequence ε^{(n)} → D with F_i(D) = λD_i for i ≥ −m, λ ≥ 0, restricted growth and points tending to ∞. By A-6.1 λ = 0. By the uniqueness on half-lines D is a multiple of D^{(m)}. So D_i^{(m)}/d_i is nonincreasing. ∎

## 6. Proof of Theorem 2

*The solution D\*.* Let ε^{(m)} = D^{(m)}/D_0^{(m)}. By A-5.1 (F_i(D^{(m)}) = 0 for i ≥ −m) and the argument of A-5.2, along a subsequence of m → ∞, ε^{(m)} → D* ∈ (0,∞)^ℤ, the corresponding points q_j* satisfy q_j* → ±∞, there is restricted growth, and F_i(D*) = λD_i* for all i ∈ ℤ with λ ≥ 0; λ = 0 by A-6.1. So Σw_jδ_{q_j*} is k-reflectionless. The sequence D* depends only on w and on the chosen subsequence. By Lemma 5.2, for every solution p of Theorem 2 with gaps d,
(6.1) r_i := D_i*/d_i is nonincreasing in i ∈ ℤ.

*r is constant.* For j > 0 let A_j = (q_j*−q_0*)/(p_j−p_0), and for j < 0 let B_j = (q_0*−q_j*)/(p_0−p_j). A_j is the average of r_0, …, r_{j−1} with the weights d_l, and B_j is the average of r_j, …, r_{−1} with the weights d_l. By (6.1), A_j ≤ r_0 ≤ r_{−1} ≤ B_{j′} for j > 0 > j′; A_j is nonincreasing in j, and B_{j′} is nonincreasing in j′. For R > 0 let j(R) = max{j : p_j ≤ p_0+R} and j′(R) = min{j : p_j ≥ p_0−R}. By Lemma 3.2, p_{j(R)}−p_0 ~ R and p_0−p_{j′(R)} ~ R as R → ∞. By Theorem 1 for p (a translation does not matter), the masses M_+ = Σ_{0≤l≤j(R)}w_l and M_− = Σ_{j′(R)≤l<0}w_l satisfy M_+/M_− → 1. Let Y = q*_{j(R)}−q_0*, Y′ = q_0*−q*_{j′(R)}. For ν* = Σw_jδ_{q_j*−q_0*} we have M_+ = ν*([0,Y]) and M_− = ν*([−Y′,0)). By Theorem 1 for ν*, ν*([−sY,0))/ν*([0,Y]) → s for every s > 0. If Y′ ≥ (1+η)Y for arbitrarily large R, then limsup M_−/M_+ ≥ 1+η, and if Y′ ≤ (1−η)Y for arbitrarily large R, then liminf M_−/M_+ ≤ 1−η. Hence Y′/Y → 1, that is B_{j′(R)}/A_{j(R)} → 1. But B_{j′(R)}/A_{j(R)} is ≥ 1 and nondecreasing in R. So it is identically 1 for all R ≥ max(p_1−p_0, p_0−p_{−1}), and A_j = r_0 = B_{j′} for all j > 0 > j′. Hence r_i = r_0 for all i ∈ ℤ.

*Conclusion.* The gaps of every solution are a constant multiple of D*. So for two solutions p, q there is b > 0 with q_{j+1}−q_j = b(p_{j+1}−p_j) for all j, that is q_j = a + bp_j. ∎

## 7. The corollaries

**Corollary 3.** Periodic positive weights are light in both directions. If p is a solution, then so is q_j = p_{j+n} (the same measure, and w_{j+n} = w_j). By Theorem 2 p_{j+n} = a + bp_j =: T(p_j), b > 0. If b < 1, then p_{j+kn} = T^k(p_j) → a/(1−b) as k → ∞, against p_j → ∞; if b > 1, then p_{j+kn} → a/(1−b) as k → −∞, against p_j → −∞. So b = 1 and p_{j+n} = p_j + P with P = a > 0. For equal weights take n = 1. ∎

**Corollary 4.** Let the hyperplanes be L_0 + p_jv, where {p_j} ⊂ ℝ is a nonempty locally finite set, and ν = Σδ_{p_j}. As in Corollary 3 of report A, the sum of the surface measures is reflectionless if and only if ν is k-reflectionless.
- Finite set: ν is k-reflectionless if and only if it is a single atom (a single atom satisfies the criterion trivially; the converse is the quoted fact). This is {L}.
- Infinite set, bounded below: all weights are 1 and their sum is infinite. By Theorem 1 of `blind_statements_A.md`, ν is k-reflectionless if and only if p_j = a + hP_j(1,1,1,…), h > 0. This is {L + hP_jv}.
- Infinite set, bounded above: reflect; this is the same family with −v instead of v.
- Unbounded in both directions: number the points by ℤ in increasing order. By Corollary 3 with n = 1, k-reflectionless implies p_j = a + jh; the converse is (L). This is {L + jhv}. ∎

## 8. Numerical checks (evidence only, no part of a proof)

`code_blind_A/check_A2.py`, output `check_A2.txt`.
- Lemma 5.1 with 15 gaps, random weights, random nondecreasing v^r and nonincreasing v^l (log-uniform in [e^{−3}, e^{3}]), β = 0.2 and 0.7: e_i/d_i is strictly decreasing in all 20 cases. Control with the values v_i^l in random order: the monotonicity fails (largest increase by a factor 7 for β = 0.2 and 1.5 for β = 0.7).
- Lemma 5.2 for w = 1 (one whole-line solution is ℤ, so the gaps of P(1,1,1,…) have to be nonincreasing), β = 0.3, 0.5, 0.8: all quotients of consecutive gaps are < 1 (100 gaps; the atoms beyond are replaced by the density of the blow-down limit).
- Theorem 1 for w = 1: the local exponents of the mass of [0,R] increase towards 1+β/2: 1.097, 1.120, 1.133 → 1.15; 1.174, 1.205, 1.223 → 1.25; 1.277, 1.323, 1.351 → 1.40.

## 9. Literature

Searched 12:35–12:36, after the proofs of the three reports had been written; four searches and the texts they returned. No text from a copy of this repository appeared in the results.

Verdict: I did not find the statements in the literature (a short search, not a proof of novelty). The closest texts:
- B. Jaye, F. Nazarov, M. C. Reguera, X. Tolsa, The Riesz transform of codimension smaller than one and the Wolff energy, arXiv:1602.02821: for s ∈ (d−1,d) the measures m_d, ℋ^{d−1}|_L and Σ_{j∈ℤ}ℋ^{d−1}|_{L+jv} are given as examples of reflectionless measures, and a full description of the reflectionless measures is called "an interesting open problem".
- A. Georgakopoulos, M. N. Kolountzakis, On particles in equilibrium on the real line, Proc. Amer. Math. Soc. 145 (2017): identical particles on the whole line, repelling force a strictly decreasing function of the distance, finite one-sided forces. If a gap of maximal or minimal length exists, the configuration is an arithmetic progression (Theorem 1). This is the maximum principle for the gaps, here (P2) of report A.
- arXiv:2610.06944 (October 2026): identical particles, force |t|^{−s} with 1 < s ≤ 2: every equilibrium is an arithmetic progression. The proof uses recurrence of a random walk with long-range jumps. The paper says that s ≤ 1 is not covered.
In our problem 0 < β < 1: already for equally spaced points the one-sided forces are infinite and only their differences converge, and the corresponding random walk on equally spaced points is transient (jump probabilities of order |j|^{−1−β}). So Theorem 2 and Corollary 3 are not contained in these results, already for equal masses.
