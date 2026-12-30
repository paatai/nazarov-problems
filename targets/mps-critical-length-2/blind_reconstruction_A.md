Curated by Paata Ivanisvili

# Blind reconstruction, N138 (Nazarov's L1 inequality on an interval of length exactly 1)

Started 29 December 2026, 5:24 PM Pacific; finished 6:03 PM Pacific. **Level 1**: only `EX/blind_inputs/n138_blind_statements.md` (and the two rule files) was read. Nothing else about this problem, in the repository or in EX, was opened (a directory listing of EX showed me the names of other N138 files, not their contents); no level 2 information was requested.

| Claim | Verdict | Where |
|---|---|---|
| 1 (no constant c > 0 for Δ = 1) | **PROVED** (the claim is true) | Sections 1–7 |
| 2 (rate C(log log N)^{−1/6}) | **PROVED**, with the better rate C(log log log N)^{1/2}(log log N)^{−1/4} | Section 8 |
| 3 (real a_j; rational λ_j) | **PROVED** (both at once, in Claim 1 and in Claim 2) | Section 9 |
| 4 (c(Δ) ≤ C(log log 1/(Δ−1))^{−1/6}) | **PROVED**, with the corresponding better rate | Section 10 |

**Main idea.** Look at f near the end points t = ±1/2. For real coefficients it is enough to control 0 ≤ t ≤ 1/2; put t = 1/2 − u. With λ = n − (β/π) log n and coefficients (−1)^n A(n), f(1/2−u) is Σ A(n) n^{−iβ(1−2u)} e(−nu), whose phase has no stationary point, so it is smaller than expected by the factor e^{−πβ} (exact Gamma integral). But these λ have gaps slightly below 1. Cure: keep the shift constant on runs of consecutive integers and drop one integer at the beginning of each run; then all gaps are 1 or between 1 and 2. This costs (i) a "hole" (missing frequency) per run and (ii) small phase steps. With A(n) ≈ 1/log n and about K log n runs in every dyadic block, the holes have ℓ² norm (K log log N)^{1/2} by orthogonality, the phase steps cost βK^{−1/2} log log N by the large sieve on dyadic ranges of u, and Σ|a_j|/j is of order log log N. So the quotient is at most C(β^{1/2}e^{−πβ} + βK^{−1/2} + (K/log log N)^{1/2} + …), which is as small as we like.

## 0. Conventions and the order of the parameters

e(x) = e^{2πix}, log is the natural logarithm. C, C_0, C_1, … are absolute positive constants (C may change from line to line); they never depend on β, K, x_0, R, N, u, σ, τ, i. The parameters are chosen in this order:

1. a real β ≥ 1; 2. a real K ≥ β; 3. x_0 = x_0(K) := the least integer x ≥ 2 with 2^x ≥ 8Kx; 4. an integer R > x_0.

Put M_0 = 2^{x_0}, M = 2^R, ℓ = log(R/x_0) > 0. As K ≥ 1, the condition 2^x ≥ 8Kx fails for x = 2,3,4,5, so x_0 ≥ 6. Since 2^x/x increases for x ≥ 2, we have 2^x ≥ 8Kx for all x ≥ x_0, and by minimality 2^{x_0−1} < 8K(x_0−1). Hence

(0.1) 48β ≤ 8Kx_0 ≤ M_0 < 16Kx_0.

"Block x" means the integers in [2^x, 2^{x+1}), x_0 ≤ x < R.

## 1. The frequencies and the coefficients

**Runs.** For x_0 ≤ x < R let D_x = 2^{⌈log_2(Kx)⌉} and L_x = 2^x/D_x. Then

(1.1) Kx ≤ D_x < 2Kx, and L_x is a power of 2 with L_x > 2^x/(2Kx) ≥ 4; L_x is non-decreasing in x

(K(x+1) ≤ 2Kx, so ⌈log_2(Kx)⌉ grows by at most 1 when x grows by 1). Cut block x into the D_x intervals ("runs") [p, p+L_x), p = 2^x + rL_x, 0 ≤ r < D_x. Let H be the set of all left ends p (all blocks), and for an integer n ∈ [M_0, M) let p(n) ∈ H be the left end of the run containing n. For p ∈ H in block x let p⁺ = p + L_x ∈ H ∪ {M} be the next left end. As log(1+v) ≤ v,

(1.2) 0 ≤ log(n/p(n)) ≤ log(p⁺/p) ≤ L_x/2^x = 1/D_x ≤ 1/(Kx) for n in the run [p,p⁺) of block x.

**Frequencies.** 𝒩 = {n ∈ ℤ : M_0 ≤ n < M, n ∉ H} (one integer, a "hole", is removed at the beginning of each run), and

(1.3) λ(n) = n − (β/π) log p(n), n ∈ 𝒩.

*They are 1-separated.* Let n < n' be consecutive elements of 𝒩. If they lie in the same run, then n' = n+1 and λ(n') − λ(n) = 1. Otherwise n+1 = p⁺ ∈ H is the hole of the next run and n' = n+2 (runs have length ≥ 4), so by (1.2) and K ≥ β
 λ(n') − λ(n) = 2 − (β/π) log(p⁺/p) ≥ 2 − β/(πKx) ≥ 1.

**Coefficients.** For y ≥ 1 put A(y) = ∫_0^{1/2} y^{−σ} dσ. A is positive and decreasing, A(1) = 1/2, and for y > 1 A(y) = (1 − y^{−1/2})/log y; so

(1.4) A(y) ≤ min(1/2, 1/log y) (y > 1), A(y) ≥ 3/(4 log y) (y ≥ 16).

Let a(n) = (−1)^n A(n) (real!) and f(t) = Σ_{n∈𝒩} a(n) e(λ(n)t). Write I = ∫_{−1/2}^{1/2}|f| and S = Σ_j |a_j|/j, where j numbers the elements of 𝒩 in increasing order.

**(1.5) S ≥ ℓ/4.** The element n ∈ 𝒩 has number j = #{m ∈ 𝒩 : m ≤ n} ≤ n, so S ≥ Σ_{n∈𝒩} A(n)/n. If p ∈ H then p+1 ∈ 𝒩 and p^{−1−σ} ≤ (1+1/p)^{3/2}(p+1)^{−1−σ} ≤ 2(p+1)^{−1−σ} for 0 ≤ σ ≤ 1/2, so A(p)/p ≤ 2A(p+1)/(p+1). Hence Σ_{M_0≤n<M} A(n)/n ≤ 3Σ_{n∈𝒩} A(n)/n. The function A(y)/y decreases and M_0 ≥ 16, so by (1.4)
 Σ_{M_0≤n<M} A(n)/n ≥ ∫_{M_0}^{M} A(y) dy/y ≥ (3/4)∫_{M_0}^M dy/(y log y) = (3/4) log(log M/log M_0) = (3/4)ℓ. ∎

## 2. Passage to the end point and decomposition

The a(n) are real, so f(−t) is the complex conjugate of f(t) and I = 2∫_0^{1/2} |f(1/2 − u)| du. For 0 ≤ u ≤ 1/2 put β_u = β(1−2u) ∈ [0,β]. For n ∈ 𝒩, by (1.3),
 a(n)e(λ(n)(1/2−u)) = (−1)^n A(n) e(n/2) e(−nu) exp(−2πi(β/π)(1/2−u) log p(n)) = A(n) p(n)^{−iβ_u} e(−nu).
Therefore f(1/2−u) = 𝓜(u) + 𝓙(u) − 𝓗(u) with

(2.1) 𝓜(u) = Σ_{M_0≤n<M} A(n) n^{−iβ_u} e(−nu) (main term),
 𝓙(u) = Σ_{M_0≤n<M} A(n) (p(n)^{−iβ_u} − n^{−iβ_u}) e(−nu) (phase steps),
 𝓗(u) = Σ_{p∈H} A(p) p^{−iβ_u} e(−pu) (holes).

Two identities, for y > 0 and for 0 < p ≤ n (the second one because d/dy y^{−iβ_u} = −iβ_u y^{−1−iβ_u}):

(2.2) y^{−iβ_u} e(−nu) = y^{−iβ} e(−(n − (β/π) log y)u),
(2.3) p^{−iβ_u} − n^{−iβ_u} = iβ_u ∫_0^1 (n−p) y_τ^{−1−iβ_u} dτ, y_τ = p + τ(n−p).

By (2.2) the dependence of the coefficients on u is only a shift of the frequencies.

## 3. Tools

**Lemma 1 (large sieve).** Let ω_1,…,ω_m be real with |ω_j − ω_k| ≥ δ > 0 for j ≠ k, and J a bounded interval. Then ∫_J |Σ_j c_j e(ω_j u)|² du ≤ (π²/4)(|J| + 1/δ) Σ_j |c_j|².

*Proof.* Let s(v) = (sin πv/(πv))². Then s ≥ 4/π² on [−1/2,1/2] and ∫_ℝ s(v)e(−ωv)dv = max(1−|ω|,0). For an interval J' of length 1/δ with centre c,
 ∫_{J'} |Σ c_j e(ω_j u)|² du ≤ (π²/4) ∫_ℝ s(δ(u−c)) |Σ c_j e(ω_j u)|² du = (π²/4) δ^{−1} Σ_{j,k} c_j c̄_k e((ω_j−ω_k)c) max(1 − |ω_j−ω_k|/δ, 0) = (π²/4) δ^{−1} Σ|c_j|².
J is covered by at most δ|J| + 1 such intervals. ∎

**Lemma 2 (sum and integral).** Let a < b be integers, w ≥ 0 a decreasing C¹ function on [a,b], φ a real C¹ function on [a,b] with φ' monotone and |φ'| ≤ 3/4. Then |Σ_{a<n≤b} w(n)e(φ(n)) − ∫_a^b w(y)e(φ(y))dy| ≤ 10 w(a).

*Proof.* (A form of van der Corput's lemma, cf. Titchmarsh, The Theory of the Riemann Zeta-Function, Lemma 4.8.) Let g = w·e(φ) and ψ(y) = y − ⌊y⌋ − 1/2. Euler's summation formula gives
 Σ_{a<n≤b} g(n) = ∫_a^b g dy + (g(b) − g(a))/2 + ∫_a^b ψ g' dy, g' = w'e(φ) + 2πi φ' w e(φ).
The middle term is at most w(a), and |∫ψw'e(φ)| ≤ w(a)/2. For the rest use ψ(y) = −Σ_{k≥1} sin(2πky)/(πk); the partial sums are uniformly bounded, so we may integrate term by term. With sin(2πky) = (e(ky)−e(−ky))/(2i),
 |∫_a^b sin(2πky) 2πiφ'w e(φ)dy| ≤ π Σ_± |∫_a^b w φ' e(φ±ky) dy| = (1/2) Σ_± |∫_a^b w h_± d(e(φ±ky))|, h_± = φ'/(φ'±k).
Here |φ'±k| ≥ k − 3/4 > 0, |h_±| ≤ (3/4)/(k−3/4) ≤ 3/k, and h_± is monotone because φ' is. Integration by parts bounds each integral by 2 sup|wh_±| + Var(wh_±) ≤ w(a)(6/k + 3/k + 6/k) = 15w(a)/k. So the k-th term contributes at most 15w(a)/(πk²), in total ≤ (15/π)(π²/6)w(a) < 8w(a). Sum: 1 + 1/2 + 8 < 10. ∎

**Lemma 3 (the exponential decay).** Let 0 < σ ≤ 1/2, b ≥ 0, u > 0 and 1 ≤ a < Y. Then
 |∫_a^Y y^{−σ−ib} e(−uy) dy| ≤ g(b)(2πu)^{σ−1} + 2a + Y^{−σ}/u, where g(b) = (π(1+2πb))^{1/2} e^{−πb}.

*Proof.* (i) *The complete integral.* For Re α > 0, Re z > 0 one has ∫_0^∞ y^{z−1}e^{−αy}dy = Γ(z)α^{−z} (principal branch). Let z = 1−σ−ib, so 1/2 ≤ Re z < 1, and α = δ + 2πiu with δ ↓ 0. Integration by parts gives for Y_1 ≥ 1
 |∫_{Y_1}^∞ y^{z−1}e^{−αy}dy| ≤ |α|^{−1}(1 + |z−1|/(1−Re z)) Y_1^{Re z−1},
uniformly in δ > 0, and for δ = 0 as an improper integral; so we may let δ → 0 and get
 ∫_0^∞ y^{−σ−ib}e(−uy)dy = Γ(z)(2πu)^{−z}e^{−iπz/2}, of modulus |Γ(1−σ−ib)| (2πu)^{σ−1} e^{−πb/2},
because |e^{−iπz/2}| = e^{(π/2)Im z} and Im z = −b.
(ii) *The Gamma factor.* From |Γ(x+iy)|² = Γ(x)² Π_{k≥0}(1+y²/(x+k)²)^{−1} each factor increases with x > 0. So for 1/2 ≤ x ≤ 1, using Γ(x) ≤ Γ(1/2) = √π there (Γ is convex and Γ(1) = 1) and |Γ(1+ib)|² = πb/sinh(πb),
 |Γ(x−ib)|² ≤ π · πb/sinh(πb) ≤ π(1+2πb)e^{−πb}.
The last step with w = 2πb is w ≤ (1+w)(1−e^{−w}), i.e. (1+w)e^{−w} ≤ 1. Hence |Γ(1−σ−ib)|e^{−πb/2} ≤ g(b).
(iii) *The two ends.* |∫_0^a y^{−σ−ib}e(−uy)dy| ≤ a^{1−σ}/(1−σ) ≤ 2a. For the tail let F(y) = 2πuy + b log y, so F' = 2πu + b/y ≥ 2πu (both parts have the same sign: there is no stationary point), and G(y) = y^{−σ}/F'(y) = y^{1−σ}/(2πuy+b). Then ∫_Y^{Y'} y^{−σ}e^{−iF}dy = i∫_Y^{Y'} G d(e^{−iF}) is at most 2 sup G + Var(G). The sign of G' is the sign of (1−σ)b − 2πσuy, so G increases up to at most one point and decreases afterwards, and Var(G) ≤ 2 sup G. As G ≤ Y^{−σ}/(2πu) on [Y,∞), the tail is at most 4Y^{−σ}/(2πu) ≤ Y^{−σ}/u. ∎

## 4. The holes

**Lemma 4.** ∫_0^{1/2} |𝓗(u)| du ≤ C K^{1/2}(1+ℓ)^{1/2}.

*Proof.* By (2.2) 𝓗(u) = Σ_{p∈H} A(p)p^{−iβ} e(−ω_p u), ω_p = p − (β/π)log p. For neighbours p < p⁺ in H, (1.1) and (1.2) give ω_{p⁺} − ω_p ≥ L_x − β/(πKx) ≥ 4 − 1 > 2. So Lemma 1 (|J| = 1/2, δ = 2) and Cauchy–Schwarz give ∫_0^{1/2}|𝓗| ≤ 2^{−1/2}(π/2)(Σ_{p∈H}A(p)²)^{1/2}. Block x contains D_x < 2Kx holes and A(p) ≤ 1/log p ≤ 1/(x log 2) there, so
 Σ_{p∈H} A(p)² ≤ Σ_{x=x_0}^{R−1} 2Kx/(x log 2)² ≤ 5K Σ_{x=x_0}^{R−1} 1/x ≤ 5K(1+ℓ). ∎

(This is the point of the choice |a(n)| ≈ 1/log n: the number of holes in block x may grow like Kx and still the ℓ² norm of all holes is only of order (K log R)^{1/2}, while S is of order log R.)

## 5. The phase steps

**Lemma 5.** ∫_0^{1/2} |𝓙(u)| du ≤ C β K^{−1/2}(1+ℓ).

*Proof.* Write c_n(u) = A(n)(p(n)^{−iβ_u} − n^{−iβ_u}), so c_p = 0 for p ∈ H. By (2.3) and (1.2), |c_n(u)| ≤ βA(n)/D_x ≤ 2β/(Kx²) in block x (A(n) ≤ 1/(x log 2) ≤ 2/x).

**5.0. Very small u.** For 0 < u ≤ 2^{−R}: |𝓙(u)| ≤ Σ_{x<R} 2^x·2β/(Kx²) ≤ Cβ2^R/(KR²), so ∫_0^{2^{−R}}|𝓙| ≤ Cβ/K.

**5.1. Dyadic ranges.** Let 1 ≤ i ≤ R−1 and U_i = [2^{−i−1}, 2^{−i}]; these cover [2^{−R}, 1/2]. Let y_i be the least integer x ≥ x_0 with L_x ≥ 2^i (extend the definitions of D_x and L_x to all x ≥ x_0). By (1.1):
 (5.1) L_x ≥ 2^i for all x ≥ y_i; 2^{y_i} = L_{y_i}D_{y_i} ≥ K y_i 2^i, in particular y_i ≥ max(i, x_0);
 (5.2) if y_i > x_0, then L_{y_i−1} < 2^i, so 2^{y_i} = 2L_{y_i−1}D_{y_i−1} < 4K y_i 2^i.
Split 𝓙 = J_1 + J_2, J_1 = the sum over n < 2^{y_i}, J_2 = the sum over n ≥ 2^{y_i} (J_1 is empty if y_i = x_0, J_2 is empty if y_i ≥ R).

**5.2. J_1.** Let y_i > x_0. By (2.3) and (2.2), with y_τ(n) = p(n) + τ(n−p(n)),
 J_1(u) = iβ_u ∫_0^1 Σ_n b_n(τ) e(−ω_n(τ)u) dτ, ω_n(τ) = n − (β/π) log y_τ(n), b_n(τ) = A(n)(n−p(n)) y_τ(n)^{−1−iβ}, |b_n(τ)| ≤ A(n)(n−p(n))/p(n) ≤ A(n)/D_x.
For fixed τ the ω_n(τ) are 1/2-separated: if n, n+1 are in the same run, y_τ grows by τ ≤ 1 and ω_{n+1} − ω_n ≥ 1 − β/(πM_0) ≥ 1/2 by (0.1); if n+1 = p(n)⁺, then y_τ(n+1)/y_τ(n) ≤ p(n)⁺/p(n) and ω_{n+1} − ω_n ≥ 1 − β/(πKx) ≥ 1/2. By Minkowski's inequality and Lemma 1 (|J| ≤ 1/4, δ = 1/2),
 ‖J_1‖²_{L²(U_i)} ≤ β²·6·Σ_{n<2^{y_i}} A(n)²/D_x² ≤ Cβ²K^{−2} Σ_{1≤x<y_i} 2^x/x⁴ ≤ Cβ²K^{−2} 2^{y_i}/y_i⁴.
By Cauchy–Schwarz and (5.2),
 ∫_{U_i}|J_1| ≤ 2^{−i/2}‖J_1‖_{L²(U_i)} ≤ CβK^{−1} 2^{(y_i−i)/2} y_i^{−2} ≤ CβK^{−1/2} y_i^{−3/2}.

**5.3. J_2.** Let y_i < R. Put c_n = 0 for n ≥ M (and for n < 2^{y_i}; note c_n = 0 at n = 2^{y_i} ∈ H). Then
 (1 − e(−u)) J_2(u) = Σ_{2^{y_i} < n ≤ M} (c_n − c_{n−1}) e(−nu), and |1 − e(−u)| = 2 sin πu ≥ 4u ≥ 2^{1−i} on U_i.
If n = p⁺ ∈ H ∪ {M} (p ∈ H, p ≥ 2^{y_i}), then c_n − c_{n−1} = −A(p⁺−1)(p^{−iβ_u} − (p⁺−1)^{−iβ_u}). For all other n we have p(n) = p(n−1) and
 c_n − c_{n−1} = (A(n) − A(n−1))(p(n)^{−iβ_u} − n^{−iβ_u}) + A(n−1)((n−1)^{−iβ_u} − n^{−iβ_u}).
Correspondingly (1 − e(−u))J_2 = −S_1 + S_2 + S_3, where S_1 is the sum over the p⁺, S_2 and S_3 the sums with the two summands of the last line. We estimate T_k := ∫_{U_i}|S_k|/|1−e(−u)| du ≤ 2^{i−1}∫_{U_i}|S_k| du.

*The steps, S_1.* By (2.3) and (2.2), S_1(u) = iβ_u ∫_0^1 Σ_{p⁺} d(p⁺,τ) e(−ω(p⁺,τ)u) dτ with
 d(p⁺,τ) = A(p⁺−1)(p⁺−1−p) y^{−1−iβ}, ω(p⁺,τ) = p⁺ − (β/π) log y, y = p + τ(p⁺−1−p) ∈ [p, p⁺),
 |d(p⁺,τ)| ≤ A(p⁺−1)L_x/p ≤ A(p⁺−1)/D_x ≤ 2/(xD_x) (p in block x ≥ y_i).
For consecutive left ends p_1 < p_2 < p_3 the two values of y belonging to p_2 = p_1⁺ and p_3 = p_2⁺ satisfy 1 ≤ y'/y ≤ p_3/p_1, so by (1.2) (β/π)log(y'/y) ≤ 2β/(πKx_0) ≤ 1. Since p_3 − p_2 = L_x ≥ 4 (p_2 in block x) and L_x ≥ 2^i, the frequencies ω(·,τ) are separated by at least L_x − 1 ≥ L_x/2 ≥ 2^{i−1}. Lemma 1 (|J| = 2^{−i−1}, δ = 2^{i−1}) and Minkowski give
 ‖S_1‖²_{L²(U_i)} ≤ β²·7·2^{−i} Σ_{x≥y_i} D_x·4/(xD_x)² ≤ Cβ²2^{−i} Σ_{x≥y_i} 1/(Kx³) ≤ Cβ²2^{−i}/(K y_i²),
since block x contains D_x left ends and D_x ≥ Kx. Hence
 T_1 ≤ 2^{i−1}·2^{−i/2}‖S_1‖_{L²(U_i)} ≤ CβK^{−1/2}/y_i.

*S_2.* A is monotone, so Σ_{n>2^{y_i}}|A(n)−A(n−1)| ≤ A(2^{y_i}) ≤ 2/y_i, and |p(n)^{−iβ_u}−n^{−iβ_u}| ≤ β/D_x ≤ β/(K y_i). So |S_2| ≤ 2β/(K y_i²) and T_2 ≤ 2^{i−1}|U_i| sup|S_2| ≤ β/(K y_i²).

*S_3.* By (2.3), (n−1)^{−iβ_u} − n^{−iβ_u} = iβ_u∫_0^1 (n−1+τ)^{−1−iβ_u}dτ; the frequencies n − (β/π)log(n−1+τ) are 1/2-separated (β/(πM_0) ≤ 1/2). By Lemma 1 (|J| ≤ 1/4, δ = 1/2), Minkowski and n − 1 ≥ 2^{y_i},
 ‖S_3‖²_{L²(U_i)} ≤ 6β² Σ_{m≥2^{y_i}} A(m)²/m² ≤ 6β²(2/y_i)²·2·2^{−y_i},
so by (5.1) T_3 ≤ 2^{i−1}2^{−i/2}‖S_3‖_{L²(U_i)} ≤ Cβ 2^{(i−y_i)/2}/y_i ≤ Cβ K^{−1/2} y_i^{−3/2}.

**5.4. Sum.** For 1 ≤ i ≤ R−1 we have shown ∫_{U_i}|𝓙| ≤ CβK^{−1/2}/y_i (K ≥ 1, y_i ≥ 1). As y_i ≥ max(i, x_0),
 Σ_{i=1}^{R−1} 1/y_i ≤ x_0·(1/x_0) + Σ_{x_0<i<R} 1/i ≤ 1 + log(R/x_0) = 1 + ℓ.
Together with 5.0 this proves Lemma 5. ∎

## 6. The main term

**Lemma 6.** ∫_0^{1/2} |𝓜(u)| du ≤ C( β^{1/2}e^{−πβ}(1 + log R) + K ).

*Proof.* **6.1. The part n < M_0.** 𝓜(u) = 𝓜_1(u) − 𝓜_0(u), where 𝓜_1 is the same sum over 1 ≤ n < M and 𝓜_0 the sum over 1 ≤ n < M_0. By (1.4) |𝓜_0(u)| ≤ Σ_{n<M_0} A(n) ≤ C M_0/log M_0, and by (0.1) M_0/log M_0 < 16Kx_0/(x_0 log 2) ≤ CK.

**6.2. Pointwise bound.** Let 1/M ≤ u ≤ 1/2. As A(n) = ∫_0^{1/2} n^{−σ}dσ,
 𝓜_1(u) = ∫_0^{1/2} Σ_{1≤n≤M−1} n^{−σ−iβ_u} e(−nu) dσ.
Let a = ⌈2β/π⌉ ≤ 2β; by (0.1) a < M_0 ≤ M − 1. The terms n ≤ a contribute at most a. For a < n ≤ M−1 apply Lemma 2 with w(y) = y^{−σ} and φ(y) = −uy − (β_u/2π) log y: φ'(y) = −u − β_u/(2πy) is monotone, and for y ≥ a ≥ 2β/π it lies in [−1/2 − 1/4, 0]. Then use Lemma 3 with b = β_u, Y = M−1. For 0 < σ ≤ 1/2:
 |Σ_{1≤n≤M−1} n^{−σ−iβ_u} e(−nu)| ≤ a + 10 + g(β_u)(2πu)^{σ−1} + 2a + (M−1)^{−σ}/u.
Integration over σ gives, with h(u) = ∫_0^{1/2}(2πu)^{σ−1}dσ,
 (6.1) |𝓜_1(u)| ≤ g(β_u)h(u) + A(M−1)/u + 6β + 10.

**6.3. Integration in u.** On [0,1/M] we use |𝓜_1| ≤ Σ_{n<M}A(n) ≤ M/2, which gives at most 1/2. On [1/M, 1/2]:
 (a) the constants give at most 3β + 5, and ∫_{1/M}^{1/2} A(M−1)du/u ≤ log M/log(M−1) ≤ 2.
 (b) *The integral of h.* For 0 < v < 1, ∫_0^{1/2} v^{σ−1}dσ = v^{−1}(1−v^{1/2})/log(1/v) ≤ v^{−1}min(1/2, 1/log(1/v)); for 1 ≤ v ≤ π the integral is ≤ 1/2. With v = 2πu,
 ∫_{1/M}^{1/2} h(u)du ≤ (1/2π)( ∫_{2π/M}^{1/e} dv/(v log(1/v)) + ∫_{1/e}^1 dv/(2v) + (π−1)/2 ) ≤ log log M + 1 ≤ log R + 1.
 (c) *Range u ≤ 1/(2β).* There β_u = β − 2βu ≥ β − 1, so g(β_u) ≤ (π(1+2πβ))^{1/2}e^{π}e^{−πβ} ≤ Cβ^{1/2}e^{−πβ}; by (b) this range contributes at most Cβ^{1/2}e^{−πβ}(1 + log R).
 (d) *Range 1/(2β) ≤ u ≤ 1/2.* There g(β_u) ≤ (π(1+2πβ))^{1/2} ≤ Cβ^{1/2} and h(u) ≤ (1/2)max(1, 1/(2πu)) ≤ 1/2 + 1/(4πu), so ∫ h ≤ 1/4 + (1/(4π))log β, and this range contributes at most Cβ^{1/2}(1+log β) ≤ Cβ.
As β ≤ K, the sum of all contributions is at most C(β^{1/2}e^{−πβ}(1+log R) + K). ∎

## 7. The theorem, and Claim 1

**Theorem A.** There is an absolute constant C_0 such that for all β, K, x_0, R as in Section 0 the 1-separated frequencies (1.3) and the real coefficients a(n) = (−1)^nA(n) satisfy
 (7.1) I/S ≤ (C_0/ℓ) · [ β^{1/2}e^{−πβ}(1 + log R) + K + K^{1/2}(1+ℓ)^{1/2} + βK^{−1/2}(1+ℓ) ], ℓ = log(R/x_0(K)).

*Proof.* I = 2∫_0^{1/2}|𝓜 + 𝓙 − 𝓗| du by Section 2; insert Lemmas 4, 5, 6 and S ≥ ℓ/4. ∎

**Claim 1 is TRUE.** Let 0 < ε < 1. Choose first β ≥ 1 with C_0β^{1/2}e^{−πβ} ≤ ε/8; then K ≥ β with C_0βK^{−1/2} ≤ ε/8; this fixes x_0 = x_0(K). Now let R → ∞. Then ℓ → ∞, (1+log R)/ℓ → 1 and (1+ℓ)/ℓ → 1, while K/ℓ → 0 and K^{1/2}(1+ℓ)^{1/2}/ℓ → 0. So the right side of (7.1) tends to a limit ≤ ε/4, and I/S ≤ ε for all large R. ∎

## 8. Claim 2, with a better exponent

**Theorem B.** There are absolute constants C, N_* such that for every N ≥ N_* there are 1-separated λ_1 < … < λ_N and real a_1,…,a_N, not all 0, with
 (8.1) ∫_{−1/2}^{1/2}|Σ_j a_j e(λ_j t)|dt ≤ C (log log log N)^{1/2}(log log N)^{−1/4} Σ_j |a_j|/j.

*Proof.* Let R = ⌊log_2 N⌋ and Λ = log R; N ≥ N_* makes Λ as large as we like. Put
 β = log Λ, K = Λ^{1/2} log Λ (so K ≥ β ≥ 1), x_0 = x_0(K).
*Size of x_0.* By (0.1) 2^{x_0} < 16Kx_0, and x_0 ≤ 2^{x_0/2} for x_0 ≥ 4, so 2^{x_0/2} < 16K and x_0 < 2 log_2(16K) ≤ C log Λ. Hence, for Λ large, x_0 < R and log x_0 ≤ Λ/2, that is Λ/2 ≤ ℓ = Λ − log x_0 ≤ Λ.
*The four terms of (7.1),* each divided by ℓ ≥ Λ/2:
 β^{1/2}e^{−πβ}(1+Λ)/ℓ ≤ C(log Λ)^{1/2}Λ^{−π}; K/ℓ ≤ 2Λ^{−1/2} log Λ;
 K^{1/2}(1+ℓ)^{1/2}/ℓ ≤ C Λ^{1/4}(log Λ)^{1/2}Λ^{−1/2} = C(log Λ)^{1/2}Λ^{−1/4};
 βK^{−1/2}(1+ℓ)/ℓ ≤ C (log Λ)Λ^{−1/4}(log Λ)^{−1/2} = C(log Λ)^{1/2}Λ^{−1/4}.
So I/S ≤ C(log Λ)^{1/2}Λ^{−1/4}.
*Exactly N frequencies.* 𝒩 has N_0 < 2^R ≤ N elements. For N_0 < j ≤ N put λ_j = λ_{N_0} + (j − N_0) and a_j = 0; neither side changes. (If one wants all a_j ≠ 0, take instead tiny real values; both sides depend continuously on them.)
Finally R > log_2 N − 1, so (1/2) log log N ≤ Λ ≤ 2 log log N for N ≥ N_*, and (8.1) follows. ∎

**Claim 2 is TRUE.** For N ≥ N_* the right side of (8.1) is at most C'(log log N)^{−1/6}Σ|a_j|/j, because (log s)^{1/2}s^{−1/4} ≤ C''s^{−1/6} for s ≥ 2. For 20 ≤ N < N_* take λ_j = j, a_1 = 1, a_j = 0 for j ≥ 2: then both sides of the inequality in Claim 1 (without ε) are 1, and 1 ≤ C(log log N)^{−1/6} if C ≥ (log log N_*)^{1/6} (note log log 20 > 1). ∎

## 9. Claim 3

All coefficients used above are real, so *Claims 1 and 2 hold with real a_j*. *Rational frequencies:* let λ_1 < … < λ_N be 1-separated, a_j as above, and let 0 < δ ≤ 1. Choose rational λ'_j with |λ'_j − (1+δ)λ_j| ≤ δ/2. Then λ'_{j+1} − λ'_j ≥ (1+δ) − δ = 1, and for |t| ≤ 1/2
 |Σ_j a_j e(λ'_j t) − Σ_j a_j e(λ_j t)| ≤ π Σ_j |a_j||λ'_j − λ_j| ≤ πδ Σ_j |a_j|(|λ_j| + 1/2) → 0 as δ → 0.
So the integral changes by as little as we like while Σ|a_j|/j stays the same. Hence Claim 1 holds with rational λ_j (and real a_j at the same time); the same argument gives this also in Claim 2, with 2C instead of C. ∎
(A direct choice: replace −(β/π) log p(n) in (1.3) by a non-increasing function of the run with values in q^{−1}ℤ, q large.)

## 10. Claim 4

Let Δ = 1+δ, 0 < δ ≤ 1/100. Testing the inequality with a single exponential (N = 1, a_1 = 1) gives c(Δ) ≤ Δ ≤ 2.

*Case δ > 1/400.* Then 1 < log log(1/δ) < 2, so c(Δ) ≤ 2 ≤ 2·2^{1/6}(log log(1/δ))^{−1/6}.

*Case δ ≤ 1/400.* Let N = ⌊δ^{−1/2}⌋ ≥ 20 and take λ_j, a_j from Claim 2 for this N; let f = Σ a_j e(λ_j t), S = Σ|a_j|/j > 0. The two intervals 1/2 ≤ |t| ≤ Δ/2 have total length δ and |f| ≤ Σ|a_j| ≤ N S there. So by the definition of c(Δ)
 (10.1) c(Δ)S ≤ ∫_{−Δ/2}^{Δ/2}|f| ≤ ∫_{−1/2}^{1/2}|f| + δNS ≤ (C(log log N)^{−1/6} + δ^{1/2})S.
As N ≥ δ^{−1/2} − 1 ≥ δ^{−1/3} (δ ≤ 1/400), log log N ≥ log log(1/δ) − log 3 ≥ c_1 log log(1/δ) with an absolute c_1 > 0 (log log 400 > 1.79 > log 3), and δ^{1/2} ≤ C(log log(1/δ))^{−1/6}. So c(Δ) ≤ C(log log(1/(Δ−1)))^{−1/6}. **Claim 4 is TRUE**; c(Δ) → 0 as Δ ↓ 1. ∎

With Theorem B instead of Claim 2 the same lines give, for Δ close to 1,
 c(Δ) ≤ C(log log log(1/(Δ−1)))^{1/2}(log log(1/(Δ−1)))^{−1/4}.

## 11. Numerical sanity checks (not used in the proof)

(a) Direct summation, R = 16, K = 2, β = 2 (N = 65,152): on every range U_i the phase steps satisfied i·K^{1/2}β^{−1}∫_{U_i}|𝓙| ≤ 0.02 and the holes stayed below the bound of Lemma 4.
(b) Lemma 3 against the exact polylogarithm Li_{σ+ib}(e^{−2πiu}), e.g. σ = 0.2, b = 1.5, u = 10^{−6}: exact 367.6, Gamma term 367.4, bound g(b)(2πu)^{σ−1} = 745.6.
(c) The whole example with N about 2^R up to R = 1024 (sampling u through random binary digits, coefficients constant on runs). For the part 𝓜 + 𝓙 the increment of ∫_0^{1/2}|𝓜+𝓙| per unit of log R between R = 128 and R = 512 was 0.114, 0.046, 0.018 for K = 0.5, 2, 8 (β = 1.5), i.e. it decreases like K^{−1/2}, as Lemma 5 says. The quotient I/S itself decreases very slowly, as it must (e.g. K = 0.12, β = 0.7: 0.448 for R = 256, 0.422 for R = 1024).
(d) Section 5 with the exact definitions of the text, (β,K,R) = (1,1,14), (1.5,2,15), (3,3,15), (2,8,16): minimal gap of the λ(n) equal to 1; f = 𝓜+𝓙−𝓗 and (1−e(−u))J_2 = −S_1+S_2+S_3 hold up to rounding (10^{−10}); (5.1), (5.2) hold for all i; the constants in the bounds for J_1, S_1, S_2, S_3 were at most 0.05, 0.04, 0.001, 0.02.
Programs: folder `n138_blind_reconstruction_code/` (pieces.c for (a), lem3.py for (b), bigR.c for (c), sec5.py for (d), weight.c for Remark 5).

## 12. Remarks

1. *Why |a_n| ≈ 1/log n.* Heuristically, an isolated hole costs its amplitude in L1. With constant amplitude on all dyadic blocks the costs of holes and phase steps in this construction balance at order 1, and no small quotient results. The harmonic sum Σ_x 1/x over the blocks x ≈ log_2 n is what makes the squares (Σ_x Kx·x^{−2}) of the same order as the sum Σ_x 1/x itself. This is the source of the double logarithm.
2. *Constants.* In Theorem A one may take β ≥ 1 and K ≥ β arbitrary; nothing was optimised.
3. *What the theorem does not say.* It gives no lower bound for the best constant with N terms, so the true rate is not determined here.
4. *Consistency.* For integer λ_j the inequality on an interval of length 1 is the theorem of McGehee, Pigno and Smith; here the runs lie in many different cosets of ℤ (about Kx runs in block x). There is also no contradiction to Nazarov's theorem for fixed Δ > 1: on the additional pieces 1/2 < |t| < Δ/2, i.e. u < 0, the main term has a stationary point and is not small.
5. *A possible improvement (heuristic, NOT proved here).* Multiply a(n) in the run [p,p⁺) by |2 sin(π(n−p)/L_x)|^{−κ}, πκ = β log(p⁺/p). Since (1−e(−s))^{−κ} has only one-sided Fourier coefficients and exactly the phase jump πκ, the phase steps should cancel to first order; then K of order β would be enough, which suggests the rate (log log log N/log log N)^{1/2}. A small numerical test (R = 21, K = 0.5, β = 1.5) showed the expected reduction of the step costs. Nothing in Sections 0–10 depends on this.
