Curated by Paata Ivanisvili

# Blind statements A — target `basin-far-area` (problems N066, N063)

Level 1: hypotheses and claims only. Prove or refute each claim from this file alone.

## Setting
f(z) = Σ_{k≥0} ξ_k z^k/√(k!), ξ_k independent standard complex Gaussian (density π^{−1}e^{−|u|²} on ℂ); U = U_f = log|f| − ½|z|². For a zero a of f the basin B(a) consists of a and of all points z whose gradient curve (the solution of dZ/dτ = −∇U(Z), Z(0) = z) ends at a. B_z is the basin that contains z, a_z its zero (almost surely defined). |A| is the area of A, D(w,R) a disc. C, c are positive absolute constants.

*Sampling.* For m ∈ ℤ² let Q_m = m+[0,1)², and let u_m be uniformly distributed in Q_m; all u_m and f are independent. X_z = #{m ∈ ℤ²: u_m ∈ B_z}. (Given f, the events u_m ∈ B_z are independent with the probabilities |B_z ∩ Q_m|.)

## Claims

**Theorem 1.** For all z ∈ ℂ, R ≥ 2 and 1 ≤ T ≤ R²/log R,

c·exp(−C R⁴T^{−3/2}) ≤ P{ |B_z ∖ D(a_z,R)| ≥ e^{−T} } ≤ C·exp(−c R⁴T^{−3/2}).

**Theorem 2.** For all z ∈ ℂ and N ≥ 1: c·exp(−C N^{7/5}) ≤ P{X_z ≥ N} ≤ C·exp(−c N^{7/5}).

**Lemma 3 (deep curves).** There is an absolute constant C_0 such that for R ≥ 2, D ≥ C_0 log R and √D ≤ L ≤ 2R the following holds. The probability that there is a compact connected set 𝒦 ⊂ D(0,R) with diameter ≥ L and U ≤ −D on 𝒦 is at most C·exp(−c L D^{3/2}).

## Facts that may be used without proof
1. ([NSV] = F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007), 887–935.) Theorem 1.2: almost surely all basins have the area π and cover ℂ up to a null set. Theorem 1.3: P{diam B_z > R} ≤ C exp(−cR(log R)^{3/2}) for R ≥ 1.
2. Translation: for w ∈ ℂ, f(z+w)e^{−zw̄−|w|²/2} has the law of f, and its U-function is U_f(z+w).
3. Shift inequality: if F = Σa_kz^k/√k! with Σ|a_k|² < ∞ and ℬ = −ℬ is a Borel set of entire functions, then P{f ∈ F+ℬ} ≥ e^{−Σ|a_k|²}P{f ∈ ℬ}.
4. Small balls: let compact sets S_j be given (finitely many), S_j covered by q_j discs of radius ϱ_j ≥ 1, and 0 < ε_j < 1, ϱ_j² ≥ log(1/ε_j). Then P{|f(z)|e^{−|z|²/2} ≤ ε_j on S_j for all j} ≥ exp(−CΣ_jq_jϱ_j⁴). (Lemma 10.1 of the target `neighbour-tail-lower`.)
5. (Hypothesis, only for the lower bound in Theorem 2; it is a by-product of the proof of Theorem 2 of the target `neighbour-tail-lower`.) For every n ≥ 1, with N = 2^n−1, there are an entire function F, finitely many compact sets S_j and ε_j ∈ (0,1) such that π^{−1}∫|F|²e^{−|z|²}dA ≤ CN^{7/5}; S_j is covered by q_j discs of radius ϱ_j ≥ 1, ϱ_j² ≥ log(1/ε_j), Σq_jϱ_j⁴ ≤ CN^{7/5}; and if f is entire with |f−F|e^{−|z|²/2} ≤ ε_j on S_j for all j, then f has a zero a with 0 ∈ B(a), and there are points P_1,…,P_N with mutual distances ≥ 8 such that |B(a) ∩ D(P_k,2)| ≥ exp(−CN^{2/5}) for all k.
6. Any standard theorem of analysis, geometry or probability, with a precise citation.

## Not claimed
Nothing about the number N_z of neighbouring basins itself (Question 12.4 of [NSV]); X_z is a different random variable.

## Questions for the match
(a) [NSV], Theorems 1.3, 1.5, 1.6 give the exponents 1 (diameter), 8/5 (distance to the sink), 4 (|B_z∖D(a_z,R)| ≥ ε for fixed ε). Say how they are related to Theorem 1. (b) Say in what sense X_z is a model for N_z, and what is missing to pass from X_z to N_z.
