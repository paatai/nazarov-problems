Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `cantor-sums-pisot`, problem N190, part (b)

Monday 21 December 2026, started 16:17 PT; first version 16:21 PT; final version 16:34 PT.
Read: the brief `blind_statements_A.md`, `targets/ROLES.md`, the sheet `problems/N190-*/problem.tex`, and the literature named in §7. Nothing else in the target folder was listed or opened, and no git command was used. The sheet contains a short proof of P1 for *integers* 1/a, 1/b; I read it before writing §2. Everything that concerns non-integer Pisot numbers (Lemmas 1 and 2, P2–P4) and P5 is my own.

## 0. Verdicts

| Claim | Verdict | Where |
|---|---|---|
| P1 (main claim) | **VALID** (complete proof, self-contained) | §2 |
| P1′ (integer digit sets) | **VALID** (complete proof, self-contained) | §2 |
| P2 (i), (ii), (iii) | **VALID** | §3 |
| P3 (i), (ii), (iii) | **VALID** | §4 |
| P4 | **VALID** | §6 |
| P5 | **VALID** (complete proof, self-contained; no citation needed) | §5 |
| P6 (literature) | **VALID as far as my searches show**; three additions to the wording are recommended (Salem 1948 for the localization step; the anonymous preprint already contains P1′ for integers; exact reference for P5) | §7 |

No correction to the statements P1–P5 is needed. P1 and P5 do not cover all Pisot pairs: see §8.5 for explicit pairs to which neither applies.

**Route of the main claim.** With ξ = 1/P′(θ) every number ξθ^k, k ∈ ℤ, is an integer minus the Laurent coefficient p_{−k−1} of 1/P. So ξθ^nK is contained, modulo 1, in an interval of length wΛ(P), for every n. If λ is such that ξ_1θ_1^{n}λ and ±ξ_2θ_2^{m} are close for arbitrarily large n, m (a dense G_δ set of λ, by Kronecker and Baire), then K_1+λK_2, dilated by ξ_1θ_1^n, misses modulo 1 an interval of fixed length for arbitrarily large n, and the Lebesgue density theorem gives measure 0.

External facts used in the proofs: Kronecker/Weyl density of {mα mod 1} for irrational α, the Lebesgue density theorem, the Baire category theorem, Rouché's theorem, and Hutchinson's/Moran's dimension formula for self-similar sets with separated pieces (only for P4 and for d_a = dim_H C_a, which is part of the setting).

## 1. Conventions

For an absolutely convergent Laurent series f(z) = Σ_{n∈ℤ} f_n z^n on |z| = 1 put ‖f‖ = Σ|f_n|. The coefficients are the Fourier coefficients of f, so they are determined by f on the circle, and

- (1.1) ‖fg‖ ≤ ‖f‖‖g‖;
- (1.2) if all f_n have one sign (all ≥ 0 or all ≤ 0), then ‖f‖ = |f(1)|; the product of two such series is again such a series.

So Λ(P) = ‖1/P‖. For |ρ| < 1 < θ (ρ complex, θ real) and |z| = 1:

- (1.3) 1/(z−ρ) = Σ_{k≥0} ρ^k z^{−k−1}, norm 1/(1−|ρ|);  1/(z−θ) = −Σ_{k≥0} θ^{−k−1} z^k, norm 1/(θ−1).

Throughout, P is the minimal polynomial of a Pisot number θ, D = deg P ≥ 1, the roots of P are θ = θ^{(1)}, θ^{(2)}, …, θ^{(D)}; they are distinct because P is irreducible over ℚ; |θ^{(i)}| < 1 for i ≥ 2. Put ξ = 1/P′(θ).

## 2. Claims P1′ and P1

### Lemma 1 (the numbers ξθ^k modulo 1)
ξ > 0, and for **every** k ∈ ℤ

  ξθ^k = t_k − p_{−k−1} with t_k ∈ ℤ, and t_k = 0 for k ≤ −1.

*Proof.* P′(θ) = Π_{i≥2}(θ−θ^{(i)}) (empty product = 1 if D = 1). Real factors are positive since θ > 1 > |θ^{(i)}|, and non-real factors come in complex conjugate pairs with product |θ−θ^{(i)}|² > 0. So ξ > 0.
Partial fractions (simple roots, D ≥ 1): 1/P(z) = Σ_{i=1}^{D} c_i/(z−θ^{(i)}), c_i = 1/P′(θ^{(i)}), c_1 = ξ. By (1.3) and uniqueness of the coefficients,

  p_n = −ξθ^{−n−1} for n ≥ 0,  p_{−k−1} = Σ_{i=2}^{D} c_i(θ^{(i)})^k for k ≥ 0.

For k ≤ −1 take n = −k−1 ≥ 0 in the first formula: ξθ^k = −p_{−k−1}, so t_k = 0. For k ≥ 0 the second formula gives ξθ^k + p_{−k−1} = Σ_{i=1}^{D} c_i(θ^{(i)})^k =: t_k. For |z| > θ all terms can be expanded in powers of 1/z, 1/P(z) = Σ_{k≥0} t_k z^{−k−1}; on the other hand, since P is monic with integer coefficients, 1/P(z) = z^{−D}(1+c z^{−1}+…)^{−1} is z^{−D} times a power series in 1/z with integer coefficients. So t_k ∈ ℤ. ∎

### Lemma 2 (localization modulo 1)
Let 𝒟 ⊂ ℤ be finite and non-empty, w = max 𝒟 − min 𝒟, K = {Σ_{j≥0} d_jθ^{−j} : d_j ∈ 𝒟}. For every n ≥ 0 there is a compact interval I_n with |I_n| ≤ wΛ(P) and ξθ^n K ⊂ I_n + ℤ.

*Proof.* Let x = Σ_{j≥0} d_jθ^{−j} ∈ K and μ = min 𝒟. By Lemma 1 (absolutely convergent series)

  ξθ^n x = Σ_{j≥0} d_j ξθ^{n−j} = Σ_{0≤j≤n} d_j t_{n−j} − Σ_{j≥0} d_j p_{j−n−1}.

The first sum is a finite sum of integers. The second is μΣ_{j≥0}p_{j−n−1} + Σ_{j≥0}(d_j−μ)p_{j−n−1}; its first term does not depend on x, and since 0 ≤ d_j−μ ≤ w its second term lies in the interval [−wΣ_{j≥0}(p_{j−n−1})^−, wΣ_{j≥0}(p_{j−n−1})^+], whose length is wΣ_{j≥0}|p_{j−n−1}| ≤ wΛ(P). ∎

### Lemma 3 (sets that miss an interval modulo 1 at arbitrarily large scales)
Let E ⊂ ℝ be Lebesgue measurable, η ∈ (0,1), T_j → +∞, c_j ∈ ℝ, and T_jE ∩ (c_j+(0,η)+ℤ) = ∅ for all j. Then Leb(E) = 0.

*Proof.* Let x ∈ ℝ. There is an integer m with c_j+m ∈ [T_jx, T_jx+1); then c_j+m+(0,η) ⊂ [T_jx, T_jx+2] is disjoint from T_jE. Hence Leb(E ∩ [x, x+2/T_j]) ≤ (1−η/2)·(2/T_j) for all j. By the Lebesgue density theorem Leb(E ∩ [x,x+h])/h → 1 as h ↓ 0 for a.e. x ∈ E. So Leb(E) = 0. ∎

### Lemma 4 (the parameters)
Let θ_1, θ_2 > 1 with log θ_1/log θ_2 irrational and let ξ_1, ξ_2 > 0. Then

  G = ⋂_{M≥1} ⋃_{n,m≥M} {λ ∈ ℝ∖{0} : |ξ_1θ_1^n|λ| − ξ_2θ_2^m| < 1/M}

is a dense G_δ subset of ℝ∖{0}.

*Proof.* For fixed M the union is open and contains all ±(ξ_2/ξ_1)θ_2^mθ_1^{−n} with n, m ≥ M. These points are dense in ℝ∖{0}: with α = log θ_2/log θ_1 ∉ ℚ it is enough that {mα−n : n, m ≥ M} is dense in ℝ. Given r ∈ ℝ and ε ∈ (0,1), the density of {mα mod 1 : m ≥ M_0} for every M_0 gives infinitely many m with |mα−n−r| < ε for some n = n(m) ∈ ℤ, and n(m) > mα−r−1 → ∞, so n(m) ≥ M for large m. Since ℝ∖{0} is locally compact, Baire's theorem shows that G is dense. ∎

### Lemma 5
For compact K_1, K_2 ⊂ ℝ the set Z = {λ ≠ 0 : Leb(K_1+λK_2) = 0} is a G_δ subset of ℝ∖{0}.

*Proof.* Let ε > 0 and Leb(K_1+λ_0K_2) < ε. Take an open set U ⊃ K_1+λ_0K_2 with Leb(U) < ε. By compactness the ρ-neighbourhood of K_1+λ_0K_2 is contained in U for some ρ > 0, so K_1+λK_2 ⊂ U if |λ−λ_0|max_{K_2}|y| < ρ. Hence {λ ≠ 0 : Leb(K_1+λK_2) < ε} is open, and Z is the intersection of these sets over ε = 1/k. ∎

### Proof of P1′
K_1 and K_2 are compact (continuous images of the product spaces D_i^{ℕ_0}). Let ξ_i = 1/P_i′(θ_i) > 0 (Lemma 1), G as in Lemma 4, λ ∈ G and σ = sign λ. There are n_j, m_j → ∞ with

  δ_j := ξ_1θ_1^{n_j}λ − σξ_2θ_2^{m_j} → 0.

Let T_j = ξ_1θ_1^{n_j} → ∞, R = max_{y∈K_2}|y|. For x ∈ K_1, y ∈ K_2

  T_j(x+λy) = ξ_1θ_1^{n_j}x + σξ_2θ_2^{m_j}y + δ_jy.

By Lemma 2 the first term lies in I_j + ℤ with |I_j| ≤ w_1Λ(P_1), the second in σI′_j + ℤ with |I′_j| ≤ w_2Λ(P_2), and the third in [−R|δ_j|, R|δ_j|]. So T_j(K_1+λK_2) ⊂ L_j + ℤ with a compact interval L_j of length

  |L_j| ≤ w_1Λ(P_1)+w_2Λ(P_2)+2R|δ_j|.

Put η = (1−w_1Λ(P_1)−w_2Λ(P_2))/2 > 0. For all large j we have |L_j| ≤ 1−η, and then T_j(K_1+λK_2) is disjoint from c_j+(0,η)+ℤ, where c_j is the right end-point of L_j. By Lemma 3, Leb(K_1+λK_2) = 0.
So G ⊂ Z. By Lemma 4, Z is dense in ℝ∖{0}; by Lemma 5 it is a G_δ. ∎

### Proof of P1
Take θ_1 = 1/a, θ_2 = 1/b, D_1 = D_2 = {0,1}, w_1 = w_2 = 1. Then C_a = (1−a)K_1, C_b = (1−b)K_2 and C_a+λC_b = (1−a)(K_1+κλK_2) with κ = (1−b)/(1−a) > 0. Multiplication by κ is a homeomorphism of ℝ∖{0}, so P1 follows from P1′. ∎

## 3. Claim P2

**(i)** P(z) = (z−θ)Π_{i≥2}(z−θ^{(i)}) with 0 < θ^{(i)} < 1. By (1.3), 1/(z−θ) has only coefficients ≤ 0 and every 1/(z−θ^{(i)}) has only coefficients ≥ 0. By (1.2) all p_n are ≤ 0 and Λ(P) = |1/P(1)| = 1/|P(1)|. (P(1) ≠ 0.) For θ = N ∈ ℤ, N ≥ 2: P = x−N and 1/|P(1)| = 1/(N−1). ∎

**(ii)** The roots are θ = (A+Δ)/2 and θ′ = (A−Δ)/2 < 0 (as Δ > A), so |θ′| = (Δ−A)/2, and P′(θ) = Δ, P′(θ′) = −Δ. By the formulas in the proof of Lemma 1, p_n = −θ^{−n−1}/Δ (n ≥ 0), p_{−k−1} = −θ′^k/Δ (k ≥ 0). So

  ΔΛ(P) = 1/(θ−1)+1/(1−|θ′|) = 2/(Δ+A−2)+2/(A+2−Δ) = 4A/(A²−(Δ−2)²) = 4A/(4Δ−4B−4) = A/(Δ−B−1),

because Δ² = A²+4B. All denominators are positive since |θ′| < 1 < θ. ∎
(Remark: for A, B ≥ 1 the hypothesis "minimal polynomial of a Pisot number" is equivalent to B ≤ A: |θ′| < 1 iff P(−1) = 1+A−B > 0; and for 1 ≤ B ≤ A we have A² < A²+4B < (A+2)² and A²+4B ≠ (A+1)² by parity, so P is irreducible.)

**(iii)** On |z| = 1 write Q(z) = −Az^{D−1}(1−u(z)), u(z) = A^{−1}(z+Σ_{j=0}^{D−2}a_jz^{j−D+1}). The exponents 1, −1, …, −(D−1) are distinct, so ‖u‖ = (1+s)/A < 1.
*Zeros.* |z^D+Σa_jz^j| ≤ 1+s < A = |Az^{D−1}| on |z| = 1. By Rouché Q has exactly D−1 zeros in |z| < 1, none on |z| = 1, hence exactly one zero θ with |z| > 1 (with multiplicity). Since Q(1) = 1−A+Σa_j ≤ 1−A+s < 0 and Q(x) → +∞ as x → +∞, this zero is real and > 1.
*Irreducibility.* If Q = RS with monic R, S ∈ ℤ[x] of positive degree (Gauss), one of them, say S, has all its zeros in |z| < 1. Then |S(0)| < 1, so S(0) = 0 and a_0 = Q(0) = 0, a contradiction. So Q is the minimal polynomial of θ, and θ is a Pisot number of degree D.
*Position.* Dividing Q(θ) = 0 by θ^{D−1}: θ−A = −Σ_{j≤D−2}a_jθ^{j−D+1}, and j−D+1 ≤ −1, θ > 1, so |θ−A| ≤ s/θ.
*Norm.* 1/Q = −A^{−1}z^{−(D−1)}Σ_{k≥0}u^k, convergent in ‖·‖, so Λ(Q) ≤ A^{−1}(1−(1+s)/A)^{−1} = 1/(A−1−s). If all a_j ≥ 0, all coefficients of u, hence of Σu^k, are ≥ 0, so Λ(Q) = 1/|Q(1)| = 1/(A−1−s) by (1.2). ∎

## 4. Claim P3

**Lemma 6.** If θ is a Pisot number and n ≥ 1 then ℚ(θ^n) = ℚ(θ), and θ^n is a Pisot number whose conjugates are (θ^{(i)})^n. If θ_1, θ_2 are Pisot numbers and log θ_1/log θ_2 ∈ ℚ, then ℚ(θ_1) = ℚ(θ_2).

*Proof.* Let σ: ℚ(θ) → ℂ be a field embedding fixing θ^n. Then σ(θ)^n = θ^n > 1, so |σ(θ)| > 1 and σ(θ) = θ. So ℚ(θ) has exactly one embedding over ℚ(θ^n), i.e. [ℚ(θ):ℚ(θ^n)] = 1. The conjugates of θ^n are the σ(θ)^n = (θ^{(i)})^n. If log θ_1/log θ_2 = m/n with positive integers m, n, then θ_1^n = θ_2^m and ℚ(θ_1) = ℚ(θ_1^n) = ℚ(θ_2^m) = ℚ(θ_2). ∎

All polynomials x^D−Ax^{D−1}±1 below have s = 1 and A ≥ 4 > 1+s, so P2(iii) applies: there is exactly one root θ outside the unit disc, it is a Pisot number of degree D ≥ 2, |θ−A| ≤ 1/θ and Λ ≤ 1/(A−2). In particular θ > A−1 ≥ 3 > 2 (as θ > 1), so b < 1/2; also 3, 4, (3+√13)/2, 2+√5 > 2.

**(i)** Λ(x−3) = 1/2, Λ(x^D−5x^{D−1}±1) ≤ 1/3, sum ≤ 5/6 < 1. Irrationality: ℚ(3) = ℚ ≠ ℚ(1/b), which has degree D ≥ 2 (Lemma 6). Dimension: 1/b ≤ 5+b, so 1/b < 5.2 (if 1/b ≥ 5.2 then 5+b ≤ 5+1/5.2 < 5.2). From 2⁵ = 32 > 27 = 3³ we get d_a = log_3 2 > 3/5, and from 2⁵ = 32 > 27.04 = 5.2² we get d_b > 2/5. So d_a+d_b > 1.
**(ii)** Λ(x−4) = 1/3, Λ(x^D−4x^{D−1}+1) = 1/2 (here a_0 = 1 ≥ 0), sum 5/6 < 1. Irrationality as in (i). d_a = 1/2, and 1/b = 4−b^{D−1} < 4, so d_b > 1/2.
**(iii)** (3+√13)/2 is the root > 1 of x²−3x−1, other root (3−√13)/2 ∈ (−1,0), and 2+√5 of x²−4x−1, other root 2−√5 ∈ (−1,0): Pisot numbers. By P2(ii) with B = 1, Δ = √13 resp. √20: Λ(x²−3x−1) = 3/(13−2√13) < 3/(13−7.22) < 0.5191 (√13 < 3.61), Λ(x²−4x−1) = 4/(20−2√20) = 1/(5−√5) < 1/2.76 < 0.3624 (√5 < 2.24). Sums: < 0.882 < 1 for the first pair; ≤ 0.5191+1/3 < 0.853 < 1 for the second.
Irrationality: ℚ(√13) ≠ ℚ(√5); for the second pair the degrees 2 and D differ if D ≥ 3, and for D = 2 the root of x²−5x+1 generates ℚ(√21) ≠ ℚ(√13).
Dimension: 1/a < 3.31 and 3.31⁴ < 121 < 128 = 2⁷, so d_a > 4/7. First pair: 1/b < 4.24 and 4.24³ < 77 < 2⁷, so d_b > 3/7. Second pair: 1/b < 5 and 5³ = 125 < 2⁷, so d_b > 3/7. In both cases d_a+d_b > 1.
In all cases P1 applies. ∎

## 5. Claim P5

**Equivalence of the two conditions.** With u = 1/a > 2, v = 1/b > 2: a/(1−a)+b/(1−b) = 1/(u−1)+1/(v−1) ≥ 1 ⟺ (u−1)+(v−1) ≥ (u−1)(v−1) ⟺ uv−2u−2v+3 ≤ 0 ⟺ (u−2)(v−2) ≤ 1 ⟺ ab ≥ (1−2a)(1−2b). (5.1)

**Notation.** For r ∈ (0,1/2) and a compact interval I = [p,p+L], L > 0, let C_r(I) = p+L·C_r. The children of I are I′ = [p,p+rL], I″ = [p+(1−r)L,p+L]; they are separated by an open gap of length (1−2r)L. Since C_r = rC_r ∪ (1−r+rC_r), we have C_r(I) = C_r(I′) ∪ C_r(I″), and C_r(I) is the set of the points ⋂I_k over all sequences I = I_0 ⊃ I_1 ⊃ … in which I_{k+1} is a child of I_k. Since 1−C_r = C_r (replace ω_j by 1−ω_j), we have t−C_r(J) = C_r(t−J).

**Lemma 7.** Let ab ≥ (1−2a)(1−2b) and let I, J be compact intervals of positive length with

  (5.2) (1−2a)|I| ≤ |J| and (1−2b)|J| ≤ |I|.

If I ∩ J ≠ ∅ then C_a(I) ∩ C_b(J) ≠ ∅. Consequently C_a(I)+C_b(J) = I+J.

*Proof.* Step. J is a closed interval that meets I and whose length is at least the length of the open gap of I. If J met neither child of I, then J, being connected and meeting I, would be contained in the open gap, so |J| < (1−2a)|I|, a contradiction. So J meets a child I* of I, |I*| = a|I|. In the same way I meets a child J* of J, |J*| = b|J|.
The pair (I*,J) satisfies the first inequality of (5.2), and the second one iff (1−2b)|J| ≤ a|I|. The pair (I,J*) satisfies the second inequality, and the first one iff (1−2a)|I| ≤ b|J|. If both conditions failed, then a/(1−2b) < |J|/|I| < (1−2a)/b, so ab < (1−2a)(1−2b), a contradiction. So we can replace I by a child or J by a child and keep both "the intervals meet" and (5.2).
Iterate: this gives pairs (I_k,J_k), nested in each coordinate, with I_k ∩ J_k ≠ ∅ and (5.2). In each step one of the two intervals shrinks by the factor a or b; the ratio |J_k|/|I_k| stays in [1−2a, 1/(1−2b)], so both lengths tend to 0 and both intervals are replaced infinitely often. Hence ⋂I_k = {x} with x ∈ C_a(I), ⋂J_k = {y} with y ∈ C_b(J), and |x−y| ≤ |I_k|+|J_k| → 0, so x = y.
Consequence: "⊂" is clear. If t ∈ I+J, then I ∩ (t−J) ≠ ∅, |t−J| = |J|, so C_a(I) ∩ (t−C_b(J)) = C_a(I) ∩ C_b(t−J) ≠ ∅, i.e. t ∈ C_a(I)+C_b(J). ∎

**Proof of P5.** λC_b is C_b(J) for an interval J with |J| = ℓ := |λ| > 0 (for λ < 0 use C_b = 1−C_b). Also C_a = C_a([0,1]).
*Case 1:* (1−2a) ≤ ℓ and (1−2b)ℓ ≤ 1. By Lemma 7, C_a+λC_b = [0,1]+J is one interval of length 1+ℓ.
*Case 2:* ℓ < 1−2a. Let i ≥ 1 be the least integer with (1−2a)a^i ≤ ℓ. Then ℓ < (1−2a)a^{i−1}, so (1−2b)ℓ < (1−2a)(1−2b)a^{i−1} ≤ ab·a^{i−1} < a^i. So (5.2) holds for J and each of the 2^i intervals I of generation i of C_a (|I| = a^i). C_a is the union of the 2^i sets C_a(I), so C_a+λC_b is the union of the 2^i intervals I+J of length a^i+ℓ.
*Case 3:* (1−2b)ℓ > 1. Let j ≥ 1 be the least integer with (1−2b)b^jℓ ≤ 1. Then b^{j−1}ℓ > 1/(1−2b), so b^jℓ > b/(1−2b) ≥ (1−2a)/a > 1−2a. So (5.2) holds for [0,1] and each of the 2^j intervals of generation j of λC_b (length b^jℓ), and C_a+λC_b is a union of 2^j intervals of length 1+b^jℓ. ∎

**The example.** 1/a = 1+√2 (minimal polynomial x²−2x−1, conjugate 1−√2 ∈ (−1,0)), 1/b = (3+√5)/2 (minimal polynomial x²−3x+1, conjugate (3−√5)/2 ∈ (0,1)) are Pisot numbers > 2. (1/a−2)(1/b−2) = (√2−1)(√5−1)/2 < 0.42·0.62 < 1. log a/log b is irrational by Lemma 6, since ℚ(√2) ≠ ℚ(√5). Both 1/a and 1/b are < 4, so d_a, d_b > 1/2 and d_a+d_b > 1. ∎

So for this pair Leb(C_a+λC_b) > 0 for every λ ≠ 0: being an independent Pisot pair with d_a+d_b > 1 is not sufficient for the conclusion of P1, and question (b) read for *all* Pisot pairs has the answer "no".

## 6. Claim P4

Let P_{i,n} be the minimal polynomial of θ_i^n. By Lemma 6, θ_i^n is a Pisot number and P_{i,n}(z) = Π_l(z−(θ_i^{(l)})^n), l = 1,…,D_i. By (1.1) and (1.3)

  Λ(P_{i,n}) ≤ (θ_i^n−1)^{−1}Π_{l≥2}(1−|θ_i^{(l)}|^n)^{−1}, so limsup_{n→∞} θ_i^nΛ(P_{i,n}) ≤ 1.

Let m_i = m_i(n) = ⌊θ_i^n/3⌋, which is ≥ 1 for large n. Then w_i = m_i and limsup_n (m_1Λ(P_{1,n})+m_2Λ(P_{2,n})) ≤ 2/3 < 1. Also log θ_1^n/log θ_2^n = log θ_1/log θ_2 is irrational. So P1′, applied to θ_1^n, θ_2^n and the digit sets {0,…,m_i}, gives the statement about Leb for all large n.
Dimension: K_i is the attractor of the maps x ↦ θ_i^{−n}x+d, d = 0,…,m_i. Its convex hull is [0,m_i/(1−θ_i^{−n})], and the images of the hull are intervals of length m_i/(θ_i^n−1) < 1 with left end-points d ∈ ℤ, so they are pairwise disjoint. Hence dim_H K_i = log(m_i+1)/(n log θ_i) ≥ log(θ_i^n/3)/(n log θ_i) = 1−log 3/(n log θ_i) → 1. So dim_H K_1+dim_H K_2 > 2−ε for large n. ∎

## 7. Claim P6 (literature)

Searches of 21 December 2026: arXiv (API queries on Pisot/Cantor/sum/projection/zero length/sets of uniqueness, and the 2025–2026 listings on sums of Cantor sets and projections of self-similar sets), Crossref, DataCite, general web searches. Citation databases for the papers citing [NPS] were not available (rate limits), so "not in print" below means "not found by these searches".
[NPS] = F. Nazarov, Y. Peres, P. Shmerkin, *Convolutions of Cantor measures without resonance*, Israel J. Math. 187 (2012), 93–116; numbering of arXiv:0905.3850.

**7.1. Integers.** I could not find the text of J. Branch's preprint (1 December 2026). The anonymous preprint 2612.02339 (7 December 2026, version 3; this is [An26] of the sheet, with the URL given there; it is not an arXiv number), which I read completely, describes its Theorem 1(1): for multiplicatively independent integers p, q ≥ 2 and digits 0,…,d in base p, 0,…,e in base q with 1 ≤ d < p, 1 ≤ e < q and d/(p−1)+e/(q−1) < 1, the positive slopes giving zero-length sums form a dense G_δ set. For d = e = 1 this is P1 for integers 1/a = p, 1/b = q (λ > 0; λ < 0 follows from the symmetry C_b = 1−C_b, Remark 6.2 there). Theorem 3.2 of the anonymous preprint (compact A, B with aA ⊂ A+ℤ, bB ⊂ B+ℤ, a, b multiplicatively independent integers, A+B not onto ℝ/ℤ; then Leb(A+tB) = 0 for t in a dense G_δ set) also contains **P1′ for integers θ_1, θ_2 and all digit sets**: apply it to A = θ_1^{−1}K_1, B = θ_2^{−1}K_2, whose hulls have lengths w_i/(θ_i−1). So the first sentence of P6 is correct (in both cases on the authority of unrefereed preprints; the proof in §2 is independent of them).

**7.2. Pairs of Pisot numbers that are not both integers.** Not found. In [NPS] (Section 5) the statement is an open question; [NPS, Theorem 4.1] gives singularity of the natural measure only. The anonymous preprint treats integer dilations only. R. Salem, *Algebraic numbers and Fourier analysis* (1963), "Some unsolved problems", no. 3, considers E(ξ_1)+E(ξ_2) for two Pisot numbers 1/ξ_1, 1/ξ_2, but asks only about the Fourier transform of the natural measure for λ = 1 (answered by Senge and Straus, see §8.4) and mentions measure zero only for "small enough" ξ_1, ξ_2. The following papers were checked (abstract, and text search for "Pisot", "measure zero", "zero length" and similar) and do not contain it: arXiv:2411.14861, 2609.03400 (integer bases, radial projections), 2609.04684, 2609.24623, 2610.17005, 2610.26119, 2611.12607 (its Theorem 1.3 is void for two homogeneous systems, see its Remark 1.4, so there is no conflict with P4), 2611.04956 (arithmetic *products*), 2612.25562, 2612.30267, 2602.22002 (survey).

**7.3. The localization step is classical and should be credited.** R. Salem, *Rectifications to the papers: Sets of uniqueness and sets of multiplicity, I and II*, Trans. Amer. Math. Soc. 63 (1948), 595–598, considers for one Pisot number θ (minimal polynomial P, conjugates α_i) and T ∈ ℤ[x] the numbers λ = T(θ)/P′(θ), μ_i = T(α_i)/P′(α_i), λθ^m = c_m+δ_m with c_m ∈ ℤ, δ_m = −Σμ_iα_i^m, and shows: if Σ_{m≥0}|δ_m|+λ/(θ−1) < 1 (his condition (1)), then the points λθ^my, y in the Cantor set {Σ_{j≥1}ε_jθ^{−j}}, ε_j ∈ {0,1}, miss modulo 1 an interval of fixed length, so the set is of type H. For T = 1 the left side of his condition is exactly Λ(P) (Lemma 1: δ_m = −p_{−m−1}, λ/(θ−1) = Σ_{n≥0}|p_n|). (I read this note through the extracts of a search service that reproduce the formulas; the publisher's page was not accessible to me. Somebody with access should confirm the wording and equation number.) So Lemma 2 for one set is Salem's; the resonance set G is [NPS, Lemma 4.2] with error tending to 0 (this form is Lemma 2.2 of the anonymous preprint); the "missing interval" argument is the standard proof that H-sets are null. What appears to be new is the combination for two independent Pisot numbers not both integers, i.e. P1, P1′, P3, P4.
Related work on one Pisot Cantor set modulo 1: Y. Bugeaud, *Distribution modulo one and Diophantine approximation* (2012), Problem 10.61 (Mendès France), and R. Stephan, *Criteria for the non-equidistribution of (ξα^n) on the Cantor set C(α)*, preprint, September 2026, DOI 10.13140/RG.2.2.13923.52001 (for α = 2+√5 an interval is missed by all orbits). No sums of two sets there.

**7.4. P5.** Known in substance; correct. S. Astels, *Cantor sets and numbers with restricted partial quotients*, Trans. Amer. Math. Soc. 352 (2000), 133–170, Theorem 2.2(1): if C_j is a Cantor set derived from the interval I_j with a gap O_j of maximal size, j = 1, 2, |O_1| ≤ |I_2|, |O_2| ≤ |I_1| and τ(C_1)τ(C_2) ≥ 1, then C_1+C_2 = I_1+I_2. For C_a(I), C_b(J) we have τ = a/(1−2a), b/(1−2b), |O| = (1−2a)|I|, (1−2b)|J|, so this is Lemma 7 (with the same case of equality), and P5 follows after cutting into pieces of equal generation as in §5. Astels derives part (1) from Newhouse's theorem (his Theorem 2.3, stated for product > 1, with the remark that ≥ 1 suffices). The sentence "if the product of the thicknesses is greater than one, the sum is a finite union of intervals" is in the introduction of arXiv:2610.17005.

**7.5. Size of the exceptional set.** P. Shmerkin, B. Solomyak, *Absolute continuity of self-similar measures, their projections and convolutions*, Trans. Amer. Math. Soc. 368 (2016), 5125–5151, Theorem E (numbering of arXiv:1406.0204): if A_1, A_2 ⊂ ℝ are self-similar and dim_H A_1+dim_H A_2 > 1, then dim_H{u : Leb(A_1+uA_2) = 0} = 0. So for d_a+d_b > 1 the dense G_δ set of P1 has Hausdorff dimension 0; "dense G_δ" cannot be replaced by a statement about measure.

## 8. Tests of the statements

**8.1. No conflict between P1′ and P5.** *Lemma 8. For every Pisot number θ, Λ(P) ≥ min{1, 1/(θ−1)}.*
*Proof.* (z−θ)/P(z) = Π_{i≥2}(z−θ^{(i)})^{−1} = z^{−(D−1)}(1+c z^{−1}+…). Comparing coefficients, p_{n−1}−θp_n = 0 for n > −(D−1) and = 1 for n = −(D−1). Put u = |p_{−(D−1)}|, v = |p_{−D}|. Then Σ_{n≥−(D−1)}|p_n| = uθ/(θ−1) and 1 ≤ v+θu, so Λ(P) ≥ v+uθ/(θ−1). If θ ≥ 2, then (θ−1)Λ(P) ≥ (θ−1)v+θu ≥ v+θu ≥ 1. If θ ≤ 2, then Λ(P) ≥ v+θu ≥ 1. ∎
So the hypothesis of P1′ forces θ_1, θ_2 > 2 and w_1/(θ_1−1)+w_2/(θ_2−1) < 1. In particular (a, b) as in P1 satisfy a/(1−a)+b/(1−b) < 1, the exact opposite of the hypothesis of P5, and P1′ says nothing for θ ≤ 2, where K_i may be an interval.

**8.2. The condition of P1′ is sharp for integers and consecutive digits.** Let D_i = {0,…,w_i} and c_i = w_i/(θ_i−1) (any real θ_i > 1). If c_1+c_2 ≥ 1, then K_1+λK_2 is a finite union of non-degenerate intervals for every λ ≠ 0. The proof is that of P5: if c_i ≥ 1, K_i is itself an interval; if both c_i < 1, the pieces and the gaps of the first generation of K_i have lengths c_i and 1−c_i, and in Lemma 7 "both replacements fail" gives c_1c_2 < (1−c_1)(1−c_2), i.e. c_1+c_2 < 1. For integers θ_i we have c_i = w_iΛ(P_i). So for independent integers θ_1, θ_2 and consecutive digits, there is λ ≠ 0 with Leb(K_1+λK_2) = 0 **if and only if** w_1Λ(P_1)+w_2Λ(P_2) < 1. For P1 with integers 1/a ≠ 1/b, both ≥ 3, the condition always holds (1/2+1/3 < 1).

**8.3. Not trivially true.** If d_a+d_b < 1, then Leb(C_a+λC_b) = 0 for all λ, so P1 has content only for d_a+d_b ≥ 1; P3 gives infinitely many pairs with d_a+d_b > 1, and P4 pairs K_1, K_2 with dimension sum close to 2.

**8.4. Stronger conclusion, and why C_a+C_b is out of reach.** For λ ∈ G the set E = K_1+λK_2 is an H-set (after the contraction x ↦ x/M with a large integer M, which puts it into one period), hence a set of uniqueness (Rajchman): by Lemma 1, T_j = ξ_1θ_1^{n_j} = t_{n_j}−p_{−n_j−1} with t_{n_j} ∈ ℤ and p_{−n_j−1} → 0, so the integers t_{n_j} → ∞ also dilate E into a set that misses modulo 1 an interval of fixed length; pass to a subsequence for which the position c_j converges modulo 1. On the other hand, by a theorem of Senge and Straus, quoted in the introduction of [NPS] (*PV-numbers and sets of multiplicity*; journal version Period. Math. Hungar. 3 (1973), 93–100), the Fourier transform of ν = μ_a∗μ_b tends to 0 at infinity if log a/log b is irrational. Then for every smooth 1-periodic f and T_j → ∞ we have ∫f(T_jx)dν(x) → ∫_0^1f, so T_j(C_a+C_b), which carries the image of ν, cannot miss an interval of fixed length modulo 1 (take f ≥ 0, f ≠ 0, supported in a limit position of these intervals). So this method cannot show Leb(C_a+C_b) = 0 for an independent pair; it says nothing about part (a) of the problem.

**8.5. Range, and a weaker sufficient condition.** For 1/a = 1+√2 (Λ = (2+√2)/4 = 0.8535…) and an integer 1/b = N: P5 applies for N = 3, 4; P1 applies for N ≥ 8, and d_a+d_b > 1 for N ≤ 25; for N = 5, 6, 7 neither applies. So P1 and P5 together do not settle question (b) for all Pisot pairs.
The proof of P1′ uses only the following. For real ξ ≠ 0 put N(ξ,θ) = Σ_{k∈ℤ}‖ξθ^k‖, where ‖·‖ is the distance to the nearest integer. *P1′ holds with the hypothesis replaced by: w_1N(ξ_1,θ_1)+w_2N(ξ_2,θ_2) < 1 for some real ξ_1, ξ_2 ≠ 0* (write ξθ^k = t_k+e_k with t_k ∈ ℤ, |e_k| = ‖ξθ^k‖; t_k = 0 for k ≤ k_0 because ξθ^k → 0 as k → −∞, so Lemma 2 and the rest of the proof go through; one may take ξ_i > 0 because N(−ξ,θ) = N(ξ,θ)). Lemma 1 gives N(1/P′(θ),θ) ≤ Λ(P). With ξ = T(θ)/P′(θ), T = ΣT_mx^m ∈ ℤ[x], P ∤ T, one has N(ξ,θ) ≤ ‖T/P‖: by Lemma 1, ξθ^k = Σ_mT_m(t_{k+m}−p_{−k−m−1}) is an integer minus the coefficient of z^{−k−1} in T/P (for deg T < deg P, ‖T/P‖ is the left side of Salem's condition (1), see §7.3).
Example: θ = (3+√5)/2, P = x²−3x+1: Λ(P) = 1, p_n = −θ^{−|n+1|}/√5. The coefficients of (z−1)/P are p_{n−1}−p_n, and the sum of their absolute values is the total variation of a unimodal sequence with maximum 1/√5 and limits 0, i.e. 2/√5 < 0.895. So the pair 1/a = (3+√5)/2, 1/b = 11 has the conclusion of P1 (0.895+0.1 < 1), with d_a+d_b = 0.7202…+0.2890… > 1, although Λ(P_1)+Λ(P_2) > 1.
(I did not try to optimize these conditions.)

**8.6. Degenerate cases checked.** D = 1 (empty products; Lemma 1 gives p_n = −N^{−n−1}, p_{−k−1} = 0); λ < 0 (sign σ in the main step); digit sets with negative or large minimum (μ only translates I_n); θ < 2 in P4 (only powers θ^n are used); equality (1/a−2)(1/b−2) = 1 in P5, e.g. a = b = 1/3 (Lemma 7 needs only ≥).

## 9. Numerics (evidence only; no proof uses them)

`code_blind_A/check_lambda.py` (8 s): ξθ^k+p_{−k−1} is an integer to 90 digits for ten polynomials of degree 1–5 and k ≤ 40; the formulas of P2 agree with ‖1/P‖ computed by a discrete Fourier transform of 1/P on the circle (all 1 ≤ B ≤ A ≤ 7; 400 random polynomials of degree 2–7 for (iii), including the equality case, |θ−A| ≤ s/θ and Lemma 8); all pairs of P3 for D ≤ 12 and D = 20, 40, 60 satisfy Λ-sum < 1 and d_a+d_b > 1 (largest Λ-sum 0.8800, for (3+√13)/2 and 2+√5).
`code_blind_A/check_mechanism.py` (18 s): for six pairs, both signs of λ and (n,m) up to (40,41), 60 points of K_1+λK_2 per case (random and extremal digit sequences) lie modulo 1, after dilation by T, in the predicted interval, and the extremal sequences come within 0.003 of its full length, so Lemma 2 is sharp; the descent of Lemma 7 found x ∈ C_a, y ∈ λC_b with x+y = t for 600 random (λ,t) in four parameter pairs, two of them with equality in (5.1); ‖(z−1)/(z²−3z+1)‖ = 2/√5 to 10 digits.
