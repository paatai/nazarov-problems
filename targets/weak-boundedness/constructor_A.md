# Constructor A — target `weak-boundedness` (N036 / P030-Q2)

Version 4 (2026-12-07). Notation and the precise statement are those of `NOTE.md` §2. Throughout, for bounded Borel sets E, F,
P_ε(E,F) := ⟨T_εχ_E, χ_F⟩ = ∫_F ∫_E 1_{|x−y|>ε} K(x,y) dμ(y) dμ(x), and Φ_ε(E) := P_ε(E,E).
(Absolutely convergent: |K| ≤ C_Kε^{−d} on the domain and μ(E), μ(F) < ∞.)

## 0. Summary of results (tags as in ROLES.md)

| # | Statement | Tag |
|---|-----------|-----|
| F1 | Two-sided truncations T_{r,ε} give the same four conditions; the two halves of (W2),(W4) may use one A | [proved] §1 |
| F2 | K antisymmetric ⇒ Φ_ε(E) = 0 for every bounded E; so (W1),(W3) hold with C = 0 | [proved] §1 |
| P1 | Separated-interaction lemma for d > N−1 (hyperplanes and spheres) | [proved] §2 |
| P2 | d > N−1 ⇒ (W1)⇔(W2)_a and (W3)⇔(W4)_a, every a > 1, every μ, K | [proved] §2 |
| P3 | N = 1 ⇒ all four conditions are equivalent | [proved] §2 |
| E1 | N = 2, d = 1, every a > 1: explicit μ and smooth antisymmetric CZ kernel K with (W1),(W3) but not (W2)_a, not (W4)_a. Hence (W1)⇏(W2), (W1)⇏(W4), (W3)⇏(W2), (W3)⇏(W4) | [proved] §3 |
| S | N = 2, d = 1, every a > 1: explicit μ and smooth symmetric CZ kernel with (W3),(W4)_a but not (W1), not (W2)_a. Hence (W3)⇏(W1), (W4)⇏(W1), (W4)⇏(W2) | [proved] §4 |
| S′ | N = 2, d = 1, every a > 1: S with diagonal layers and no spine: (W1),(W2)_a but not (W3), not (W4)_a. Hence (W1)⇏(W3), (W2)⇏(W3), (W2)⇏(W4) | [proved] §5 |
| Q | Lemma Q (dyadic martingale model of "(W2)-quantity bounded, (W1)-quantity large"), growth ≥ 7·10^{−4}n^{1/4}; and n^{1/4} is optimal | [proved] §6 |
| R | N = 2, d = 1, every a > 1: symmetric smooth CZ kernel and μ with (W2)_a but not (W1) (built on Lemma Q). Hence (W2)⇏(W1) | [proved] §6.2 |
| R′ | N = 2, d = 1, every a > 1: R with diagonal layers: (W4)_a but not (W3). Hence (W4)⇏(W3) | [proved] §5.1 |

Diagram for N = 2, d = 1 (every a > 1). The four trivial pairs (Wi)⇒(Wi) hold. All 12 other ordered pairs fail:
E1 gives (W1)⇏(W2), (W1)⇏(W4), (W3)⇏(W2), (W3)⇏(W4); S gives (W3)⇏(W1), (W4)⇏(W1), (W4)⇏(W2); S′ gives (W1)⇏(W3),
(W2)⇏(W3), (W2)⇏(W4); R gives (W2)⇏(W1); R′ gives (W4)⇏(W3). [proved] So in ℝ² with d = 1 no non-trivial implication holds,
for any fixed a > 1. For d > N−1 the implications (W1)⇔(W2), (W3)⇔(W4) hold (P2), and cubes vs balls is open there. For general
N ≥ 2 and d ≤ N−1 we have not written the examples (see §8).

Main mechanism of E1: two parallel segments at distance 2η straddling a face of a cube (or the boundary of a huge ball), and a
"lacunary" antisymmetric kernel whose cross interaction between the two segments is a Hadamard-lacunary sine series with
≈ log₂(1/η) terms; the inner segment is placed where that series is positive, which gives ≳ (log(1/η))^{1/2}.

## 1. Basic facts

**F1.** (a) If 0 < ε < r and T_{r,ε} integrates over ε < |x−y| ≤ r, then P^{(r,ε)} = P_ε − P_r, so a bound C μ(·) for all T_ε
gives 2C μ(·) for all T_{r,ε}. Conversely, for bounded E, F and r > diam(E ∪ F), P^{(r,ε)}(E,F) = P_ε(E,F). Hence each (Wi) for the
family {T_ε} is equivalent to (Wi) for {T_{r,ε}} (same A, constant changes by a factor ≤ 2).
(b) μ(AQ) ≤ μ(A·aQ); so (W2)_a holds iff ∃A', C: max(|P_ε(aQ,Q)|, |P_ε(Q,aQ)|) ≤ Cμ(A'Q) (take A' = Aa one way, A = A' the
other way). Same for balls. [proved]

**F2.** If K(y,x) = −K(x,y), then Φ_ε(E) = ∫∫_{E×E} 1_{|x−y|>ε}K(x,y) dμ(y)dμ(x) equals its own negative after the change of
variables (x,y) ↦ (y,x) (Fubini; the integrand is bounded and E×E has finite μ⊗μ-measure). So Φ_ε(E) = 0. Also
P_ε(F,E) = −P_ε(E,F). [proved]

## 2. Positive results: d > N−1 and N = 1

**Lemma P1 (separated interaction).** Let N−1 < d ≤ N and μ(B(x,r)) ≤ r^d for all x ∈ ℝ^N, r > 0. Let Σ be a hyperplane or a
sphere ∂B(c,ρ), and s(x) := dist(x,Σ). Let E, F be Borel sets with |x−y| ≥ s(x)+s(y) for all x ∈ E, y ∈ F. (This holds if E
and F lie in the two closed half-spaces bounded by Σ, or if E ⊂ B̄(c,ρ) and F ⊂ ℝ^N \ B(c,ρ): in the second case
|x−y| ≥ |y−c|−|x−c| = s(y)+s(x).) Then
  ∫_E ∫_F |x−y|^{−d} 1_{x≠y} dμ(y) dμ(x) ≤ C₀ (μ(E)+μ(F)),  C₀ = C₀(N,d) := C₂(N)·2^{N−1}/(1−2^{−(d−N+1)}),
where C₂(N) is the covering constant below.

*Proof.* (i) μ(Σ) = 0: covering Σ ∩ B(0,R) by balls B(z_i, r_i) gives μ(Σ ∩ B(0,R)) ≤ Σ r_i^d, and H^d(Σ) = 0 because
dim Σ = N−1 < d. So we may assume s(x) > 0 and s(y) > 0.
(ii) Covering bound: for s > 0 and R ≥ s, the set Slab_s := {z : s(z) ≤ s} satisfies μ(Slab_s ∩ B(y,R)) ≤ C₂(N)(R/s)^{N−1}s^d.
Indeed take a maximal s-separated set {z_i} in Slab_s ∩ B(y,R); the balls B(z_i, s/2) are disjoint and contained in
{s(z) ≤ 3s/2} ∩ B(y, 2R), whose Lebesgue measure is ≤ 3s·c_N(2R)^{N−1} (for a sphere: integrate the area of
∂B(c,u) ∩ B(y,2R) ≤ c_N(2R)^{N−1} over u ∈ [ρ−3s/2, ρ+3s/2]); so #{z_i} ≤ C₂(N)(R/s)^{N−1}, the balls B(z_i,s) cover, and each has
μ-measure ≤ s^d.
(iii) Split E×F into R₁ = {s(x) ≤ s(y)} and R₂ = {s(x) > s(y)}. Fix y ∈ F, s := s(y). Every x ∈ E with s(x) ≤ s lies in Slab_s
and has |x−y| ≥ s. Splitting into the annuli 2^k s ≤ |x−y| < 2^{k+1}s (k ≥ 0) and using (ii) with R = 2^{k+1}s,
  ∫_{x∈E, s(x)≤s} |x−y|^{−d} dμ(x) ≤ Σ_{k≥0} (2^k s)^{−d} C₂(N) 2^{(k+1)(N−1)} s^d = C₀.
Integrating over y ∈ F gives ∫∫_{R₁} ≤ C₀μ(F). Symmetrically ∫∫_{R₂} ≤ C₀μ(E). ∎ [proved]

**Proposition P2.** Let N−1 < d ≤ N, a > 1, μ, K as in NOTE §2. Then (W1) ⇔ (W2)_a and (W3) ⇔ (W4)_a.

*Proof.* Cubes. Q = c+[−ℓ/2,ℓ/2]^N. Partition aQ\Q into F_{i,±} := {y ∈ aQ\Q : i = min{m : |y_m−c_m| > ℓ/2}, ±(y_i−c_i) > ℓ/2}.
Q lies in the closed half-space {±(x_i−c_i) ≤ ℓ/2} and F_{i,±} in the complementary closed half-space, so Lemma P1 applies:
|P_ε(F_{i,±},Q)| ≤ C_K C₀(μ(Q)+μ(F_{i,±})). Summing over the 2N pieces,
  |P_ε(aQ\Q, Q)| + |P_ε(Q, aQ\Q)| ≤ 4N C_K C₀ μ(aQ).                    (2.1)
Since P_ε(aQ,Q) = Φ_ε(Q) + P_ε(aQ\Q,Q) and P_ε(Q,aQ) = Φ_ε(Q) + P_ε(Q,aQ\Q):
(W1) with (A,C) ⇒ max(|P_ε(aQ,Q)|,|P_ε(Q,aQ)|) ≤ (C+4NC_KC₀) μ(max(A,a)Q) ⇒ (W2)_a by F1(b);
(W2)_a with (A,C) ⇒ |Φ_ε(Q)| ≤ (C+4NC_KC₀) μ(max(A,a)Q) ⇒ (W1).
Balls: B = B̄(c,r), aB\B ⊂ ℝ^N\B(c,r), B ⊂ B̄(c,r); Lemma P1 with Σ = ∂B(c,r) gives (2.1) for balls; same argument. ∎ [proved]

**Corollary P3 (N = 1).** For N = 1 (then 0 < d ≤ 1 = N, and d > N−1 = 0 always), closed cubes and closed balls coincide
([c−ℓ/2, c+ℓ/2] = B̄(c, ℓ/2), with aQ = aB, AQ = AB), so (W1) ≡ (W3) and (W2)_a ≡ (W4)_a literally, and by P2 all four are
equivalent, for every μ, K, a. (In N = 1 the constant is explicit: C₀ = 1/(1−2^{−d}) since μ(Slab_s ∩ B(y,R)) ≤ μ(B(p,s)) ≤ s^d.)
[proved]

Consequence: every counterexample needs N ≥ 2 and d ≤ N−1. The model case is N = 2, d = 1.

## 3. Example E1 (N = 2, d = 1): (W1) ∧ (W3) ∧ ¬(W2)_a ∧ ¬(W4)_a

Fix a > 1.

### 3.1 The kernel
Fix χ ∈ C_c^∞((1/2,2)), χ ≥ 0, χ ≢ 0, and put Ψ(z) := z₁χ(|z|) (z ∈ ℝ²): smooth, odd, supported in {1/2 ≤ |z| ≤ 2}.
Fix an integer m ≥ 3 and β := 2π·2^{−m}; put φ_j(x) := cos(2^jβx₁) and
  K(x,y) := Σ_{j∈ℤ} 2^j [φ_j(x)+φ_j(y)] Ψ(2^j(x−y)),  x ≠ y.
* For fixed x ≠ y only the j with 1/2 ≤ 2^j|x−y| ≤ 2 contribute: at most 3 values, all with 2^j ≤ 2/|x−y|. So K is well defined
  and C^∞ off the diagonal.
* Antisymmetry: K(y,x) = Σ 2^j[φ_j(y)+φ_j(x)]Ψ(2^j(y−x)) = −K(x,y) since Ψ is odd.
* Size: |K(x,y)| ≤ 3·(2/|x−y|)·2‖Ψ‖_∞ = 12‖Ψ‖_∞/|x−y|.
* Smoothness: |∇_xK(x,y)| ≤ Σ_{3 terms} 2^{2j}(β‖Ψ‖_∞ + 2‖∇Ψ‖_∞) ≤ 12(β‖Ψ‖_∞+2‖∇Ψ‖_∞)/|x−y|². For |x−x'| ≤ |x−y|/2 every point
  z of the segment [x,x'] has |z−y| ≥ |x−y|/2, so |K(x,y)−K(x',y)| ≤ 48(β‖Ψ‖_∞+2‖∇Ψ‖_∞)|x−x'|/|x−y|². The bound in the second
  variable follows from antisymmetry.
So K is a smooth antisymmetric Calderón–Zygmund kernel of dimension d = 1 on ℝ² (Hölder exponent α = 1). [proved]

### 3.2 Exact cross interaction of two parallel lines
Let η > 0, ρ := 2^{j+1}η, and γ(ρ) := ∫_ℝ s sin(βs) χ(√(s²+ρ²)) ds. Let j₀ := min{j ≥ m : 2^{1−j} ≤ (a−1)/2}.

**Lemma 3.1.** For t ∈ [−1/2,1/2], h ∈ ℝ, and every j ≥ j₀,
  I_j(t) := ∫_{−a/2}^{a/2} 2^j[φ_j(t,h−η)+φ_j(u,h+η)] Ψ(2^j((t,h−η)−(u,h+η))) du = γ(2^{j+1}η) sin(2^jβt).
*Proof.* The integrand vanishes unless 2^j|t−u| ≤ 2, i.e. u ∈ [t−2^{1−j}, t+2^{1−j}] ⊂ [−a/2,a/2]; so we may integrate over ℝ.
Substitute u = t − 2^{−j}s: I_j(t) = ∫_ℝ [cos(2^jβt) + cos(2^jβt − βs)] sχ(√(s²+ρ²)) ds. The weight sχ(√(s²+ρ²)) is odd in s, so
the terms cos(2^jβt) and cos(2^jβt)cos(βs) integrate to 0, leaving sin(2^jβt)∫ sin(βs) s χ(√(s²+ρ²)) ds. ∎ [proved]

Facts on γ: γ(ρ) = 0 for ρ ≥ 2; |γ(ρ)| ≤ γ_∞ := 8‖χ‖_∞; γ(0) = 2∫_{1/2}^{2} s sin(βs)χ(s) ds > 0 because 0 < βs ≤ 2β ≤ π/2 there
(m ≥ 3); and for ρ ≤ 1/8, since χ(√(s²+ρ²)) or χ(|s|) ≠ 0 forces |s| ≥ (1/4−ρ²)^{1/2} ≥ 0.48 and then
0 ≤ √(s²+ρ²)−|s| ≤ ρ²/(2·0.48), we get |γ(ρ)−γ(0)| ≤ 1.05ρ²‖χ'‖_∞∫_{|s|≤2}|s|ds = 4.2‖χ'‖_∞ρ². [proved]

### 3.3 A lacunary L¹ bound
**Lemma 3.2.** For integers i₀ ≥ 0, k ≥ 1 and F(t) := Σ_{i=i₀}^{i₀+k−1} sin(2π2^i t): ∫_0^1 F = 0, ∫_0^1F² = k/2,
∫_0^1 F⁴ ≤ (3/4)k², hence ∫_0^1 |F| ≥ (∫F²)^{3/2}/(∫F⁴)^{1/2} ≥ (k/6)^{1/2}.
*Proof.* Expand sin θ = (e^{iθ}−e^{−iθ})/(2i). ∫F⁴ = 16^{−1}Σ ε₁ε₂ε₃ε₄ over the tuples (i_r, ε_r)_{r≤4} with Σ ε_r2^{i_r} = 0
(the factor is Π(ε_r/2i) = Πε_r/16). Sort i₁ ≥ i₂ ≥ i₃ ≥ i₄ and normalise ε₁ = +1. Then 2^{i₁} ≤ 3·2^{i₂} so i₁ ≤ i₂+1.
If i₁ = i₂ the solutions are pairings (two cancelling pairs, or i₁=…=i₄ with two signs of each kind). If i₁ = i₂+1 then ε₂ = −1
(else 3·2^{i₂} ≤ 2·2^{i₂}), whence 2^{i₂} = −ε₃2^{i₃}−ε₄2^{i₄} forces ε₃ = ε₄ = −1 and i₃ = i₄ = i₂−1. So the non-pairing solutions
are the arrangements of {(i+1,+),(i,−),(i−1,−),(i−1,−)} and their negatives: 24 per admissible i, at most 24(k−2) in total, each
with Πε = −1. Pairing solutions number 12k² − 6k (3 matchings × (2k)² choices, minus 6k double counts for all-equal tuples), each
with Πε = +1. Hence ∫F⁴ = (12k² − 6k − 24 max(k−2,0))/16 ≤ (3/4)k². Orthogonality gives ∫F² = k/2, oddness ∫F = 0 on a period.
Hölder: ∫F² ≤ (∫|F|)^{2/3}(∫F⁴)^{1/3}. ∎ [proved; numerics in §6 agree]

### 3.4 The measure
For k ≥ 1 put J_k := j₀+k−1, η_k := 2^{−J_k−4}, and choose heights Y_1 := 0, Y_{k+1} := Y_k + k/η_{k+1}. Let
F_k(t) := Σ_{j=j₀}^{J_k} sin(2^jβt) = Σ_{i=j₀−m}^{j₀−m+k−1} sin(2π2^i t) and G_k := {t ∈ [−1/2,1/2] : F_k(t) > 0} (a finite union
of intervals). Define the segments
  S_k^− := G_k × {Y_k − η_k},  S_k^+ := [−a/2, a/2] × {Y_k + η_k},  μ₀ := Σ_{k≥1} H¹|_{S_k^−∪S_k^+}.
Growth: a disc of radius r ≤ 1 meets at most one block (consecutive Y's differ by ≥ 1/η_2 ≥ 16), hence at most two segments,
so μ₀(B(x,r)) ≤ 4r. A disc of radius r > 1 meets at most 1+(2r+2)/16 ≤ r+1 blocks, each of mass ≤ 1+a, so
μ₀(B(x,r)) ≤ 2(1+a)r. Put C_μ := max(4, 2(1+a)) and μ := μ₀/C_μ; then μ(B(x,r)) ≤ r. All quantities below are computed for
μ₀; for μ the left sides of (W1)–(W4) scale by C_μ^{−2} and the right sides by C_μ^{−1}, which only changes constants. [proved]

### 3.5 Verification
**(W1), (W3) hold** with C = 0 and any A, by F2. [proved]

**(W2)_a fails.** Let Q_k := [−1/2,1/2] × [Y_k−1, Y_k]. For k ≥ k₀(a) (so that (k−1)/η_k > a+2), Q_k ∩ supp μ₀ = S_k^− and
(aQ_k\Q_k) ∩ supp μ₀ = S_k^+: the vertical range of aQ_k is [Y_k − (1+a)/2, Y_k + (a−1)/2] ∋ Y_k+η_k because
η_k ≤ 2^{−j₀−4} < 2^{1−j₀} ≤ (a−1)/2, its horizontal range is [−a/2,a/2], and the other blocks are at vertical distance
≥ (k−1)/η_k > a+2. For 0 < ε < 2η_k all pairs
(x,y) ∈ S_k^−×S_k^+ have |x−y| ≥ 2η_k > ε, so by F2
  P_ε(aQ_k, Q_k) = Φ_ε(Q_k) + P_ε(aQ_k\Q_k, Q_k) = ∫_{G_k} I(t) dt,  I(t) := Σ_j I_j(t)
(I_j as in Lemma 3.1 with h = Y_k, η = η_k; the sum is locally finite). Now:
* j ≥ J_k+4: ρ_j = 2^{j+1}η_k ≥ 2 so 2^j|x−y| ≥ 2 on S^−×S^+ and I_j = 0.
* J_k < j ≤ J_k+3: |I_j| ≤ γ_∞ by Lemma 3.1 (three terms).
* j₀ ≤ j ≤ J_k: I_j(t) = γ(ρ_j) sin(2^jβt) with ρ_j = 2^{j−J_k−3} ≤ 1/8, and Σ_j|γ(ρ_j)−γ(0)| ≤ 4.2‖χ'‖_∞ Σ_{i≥3}4^{−i} ≤ 0.1‖χ'‖_∞.
* j < j₀: the u-support of the integrand has length ≤ 2^{2−j}, so |I_j| ≤ 2^j·2‖Ψ‖_∞·2^{2−j} = 8‖Ψ‖_∞; and I_j ≠ 0 forces
  2^j(a+1) ≥ 2^j|x−y| ≥ 1/2, so at most N_a := j₀ + log₂(2(a+1)) + 2 such j.
Hence I(t) = γ(0)F_k(t) + E_k(t) with |E_k(t)| ≤ E* := 8‖Ψ‖_∞N_a + 3γ_∞ + 0.1‖χ'‖_∞, independent of k and t. Therefore, using
∫_{−1/2}^{1/2}F_k = 0 (F_k is odd), ∫F_k^+ = ½∫|F_k|, and Lemma 3.2 (1-periodicity: the frequencies 2^jβ = 2π2^{j−m} are integer
multiples of 2π because j ≥ j₀ ≥ m),
  P_ε(aQ_k, Q_k) ≥ γ(0)∫_{−1/2}^{1/2}F_k^+ − E* ≥ ½γ(0)(k/6)^{1/2} − E*.
Fix A ≥ 1. For k with Y_k − Y_{k−1} ≥ (k−1)/η_k > 2A, the cube AQ_k meets no other block, so μ₀(AQ_k) ≤ μ₀(S_k^−∪S_k^+) ≤ 1+a.
So |P_ε(aQ_k,Q_k)|/μ₀(AQ_k) ≥ (½γ(0)(k/6)^{1/2} − E*)/(1+a) → ∞: no (A,C) works, (W2)_a fails (both halves fail, since
P_ε(Q_k,aQ_k) = −P_ε(aQ_k,Q_k) by F2 and μ₀(A·aQ_k) ≤ 1+a for large k as well). [proved]

**(W4)_a fails.** Let R_k := 1/(4η_k) and B_k := B̄((0, Y_k − R_k), R_k). The chord of B_k at height Y_k−η_k has half-length
(2R_kη_k − η_k²)^{1/2} = (1/2 − η_k²)^{1/2} ≥ 1/2, so S_k^− ⊂ B_k; the top point of B_k has height Y_k < Y_k+η_k, so
B_k ∩ S_k^+ = ∅; and for |u| ≤ a/2, |(u, Y_k+η_k) − (0, Y_k−R_k)|² = u² + (R_k+η_k)² ≤ (aR_k)² as soon as
(a²−1)R_k² ≥ a²/4 + 1/2 + η_k², i.e. for all k ≥ k₁(a); then S_k^+ ⊂ aB_k. For fixed A and k large, AB_k (radius A/(4η_k)) meets
no other block, because the distance to the other blocks is ≥ min(Y_{k+1}−Y_k, Y_k−Y_{k−1}) − 2 ≥ (k−1)/η_k − 2. So
B_k ∩ supp μ₀ = S_k^−, (aB_k\B_k) ∩ supp μ₀ = S_k^+, P_ε(aB_k,B_k) = P_ε(aQ_k,Q_k) for ε < 2η_k (the same integral), and
μ₀(AB_k) ≤ 1+a. Hence (W4)_a fails. [proved]

**Conclusion E1.** For every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth antisymmetric CZ kernel K (d = 1) such that
(W1) and (W3) hold (with C = 0) while (W2)_a and (W4)_a fail. Therefore (W1)⇏(W2), (W1)⇏(W4), (W3)⇏(W2), (W3)⇏(W4), and even
(W1)∧(W3) ⇏ (W2)∨(W4). [proved]

Remarks. (i) The growth of the ratio is only (log₂(1/η_k))^{1/2} = (J_k+4)^{1/2}; any growth suffices. (ii) The example must
have T_ε1 unbounded in BMO (NOTE §5); here T_ε1 restricted to the inner segment is essentially γ(0)F_k. (iii) Huge balls
(radius ≈ 1/η) mimic the cube face; this is why the same block kills (W4).

## 4. Example S (N = 2, d = 1, symmetric kernel): (W3) ∧ (W4)_a ∧ ¬(W1) ∧ ¬(W2)_a

By F2 a counterexample whose conclusion is (W1) or (W3) needs a non-antisymmetric kernel. Here K is symmetric. The idea:
two parallel layers at distance 2η carry *complementary* densities χ_G and χ_{G^c}, so that every set containing both layers
over an interval J sees the density 1_J, on which the kernel is neutral, while a cube face between the layers sees χ_G
alone. A sparse-scale "digit" kernel and an exact periodisation identity make B(χ_G, χ_G) computable.

### 4.1 Periodisation and the digit kernel
Fix ω ∈ C_c^∞((−1/8,1/8)), ω ≥ 0, ∫ω = 1, and put g := ω * 1_{[3/4,7/4]}. Then g ∈ C_c^∞((5/8,15/8)), 0 ≤ g ≤ 1, ∫g = 1 and
Σ_{n∈ℤ} g(s+n) = (ω * Σ_n 1_{[3/4,7/4]}(·+n))(s) = 1 for all s. Put Θ(z) := g(|z|) (z ∈ ℝ², smooth since g = 0 near 0) and, on ℝ,
θ_j(s) := 2^j g(2^j|s|); ∫θ_j = 2.

**Lemma 4.1 (periodisation).** If P: ℝ → ℝ is bounded, measurable and 2^{−j}-periodic, then (θ_j * P)(t) = 2·2^j∫_0^{2^{−j}}P
for every t.
*Proof.* ∫θ_j(s)P(t−s)ds = ∫_0^{2^{−j}} P(t−s) Σ_n θ_j(s+n2^{−j}) ds, and Σ_n θ_j(s+n2^{−j}) = 2^j Σ_n [g(2^js+n) + g(−2^js−n)] = 2^{j+1}
(g vanishes on (−∞,0], so g(|x|) = g(x)+g(−x)). ∎ [proved; checked numerically in §7]

*Digits.* For t ∈ ℝ let b_1b_2… be the binary digits of frac(t) (a.e. unique). Fix an integer M ≥ 6 and an odd k ≥ 3. For
1 ≤ i ≤ k put s_i(t) := +1 if (b_{Mi+1}, b_{Mi+2}) ∈ {00, 11} and −1 otherwise (so s_i = sign cos(2π2^{Mi}t) a.e.),
S := Σ_i s_i, G := {t ∈ [−1/2,1/2): S(t) > 0}. Under Lebesgue measure on [−1/2,1/2) the digits are i.i.d. fair bits, so the s_i
are i.i.d. uniform signs (disjoint digit pairs). Write c_i(t) := cos(2π2^{Mi}t), θ_i := θ_{Mi}, θ_i^ε := θ_i 1_{|s|>ε}, and
  B^ε(f,f') := Σ_{i=1}^k [∫ c_i f' (θ_i^ε * f) + ∫ c_i f (θ_i^ε * f')]   (B := B^0).
This is the bilinear form ∫∫ f'(t)f(u)K₁(t,u)1_{|t−u|>ε}, K₁(t,u) := Σ_i 2^{Mi}[c_i(t)+c_i(u)]g(2^{Mi}|t−u|).

**Lemma 4.2 (main term).** B(χ_G, χ_G) ≥ √k/(2√2 π) − k(8π+256)2^{−M} and B(1_I, χ_G) ≥ (√2/π)√k − k(8π+144)2^{−M}, I := [−1/2,1/2).

*Proof.* (1) Let x_i := Σ_{i'<i}s_{i'}; it is constant on dyadic intervals of length 2^{−(M(i−1)+2)}. Let Good_i be the set of
t ∈ I such that [t−2^{1−Mi}, t+2^{1−Mi}] ⊂ I lies in one such dyadic interval; |I\Good_i| ≤ 2^{M(i−1)+3}·2^{2−Mi} = 2^{5−M}.
(2) For t ∈ Good_i and |s| ≤ 2^{1−Mi}, χ_G(t−s) = P_t(t−s) with P_t(v) := 1{x_i(t) + Σ_{i'≥i}s_{i'}(v) > 0}, which is
2^{−Mi}-periodic (s_{i'}(v), i' ≥ i, depends on frac(2^{Mi}v) only). By Lemma 4.1, (θ_i*χ_G)(t) = 2m_i(t), where
m_i := P(x_i + ς_i + … + ς_k > 0) with fresh i.i.d. signs ς (the mean of P_t over a period). Also |θ_i*χ_G| ≤ 2 everywhere.
Hence T_i := ∫c_iχ_G(θ_i*χ_G) = 2∫_I c_iχ_G m_i + R_i, |R_i| ≤ 4·2^{5−M}.
(3) Let 𝔅 be the σ-algebra of all block digits (b_{Mi'+1}, b_{Mi'+2})_{i'≤k}; χ_G and m_i are 𝔅-measurable. Write
frac(2^{Mi}t) = q/4 + W + 2^{−M}F', q := 2b_{Mi+1}+b_{Mi+2}, W := Σ_{l=3}^{M} b_{Mi+l}2^{−l}, F' := frac(2^{M(i+1)}t). The digits in W are not
block digits, so given (𝔅, F'), W is uniform on {n2^{−M} : 0 ≤ n < 2^{M−2}}, and E[c_i | 𝔅, F'] is a Riemann sum (mesh 2^{−M}, one
point per cell) of 4∫_{q/4}^{(q+1)/4}cos(2πv)dv = (2/π)s_i. So |E[c_i|𝔅] − (2/π)s_i| ≤ 2π2^{−M} and
∫_I c_iχ_Gm_i = (2/π)E[s_iχ_Gm_i] + r_i, |r_i| ≤ 2π2^{−M}.
(4) s_i is independent of (x_i, (s_{i'})_{i'>i}), and E[s 1{y+s>0}] = ½1{y ∈ {0,1}} for an integer y and a uniform sign s. With
S'_i := S − s_i (a sum of k−1 signs, even because k is odd): E[s_iχ_Gm_i] = ½E[m_i 1{S'_i = 0}].
(5) If x_i ≥ 0 then m_i ≥ P(ς_i+…+ς_k > 0) ≥ 1/4. Flipping all s_{i'}, i' ≠ i, preserves {S'_i = 0} and maps x_i ↦ −x_i, so
P(x_i ≥ 0, S'_i = 0) ≥ ½P(S'_i=0) = ½·C(k−1,(k−1)/2)2^{−(k−1)} ≥ ½(2k)^{−1/2}. Hence E[m_i1{S'_i=0}] ≥ (8√(2k))^{−1}.
(6) T_i ≥ (4/π)·½·(8√(2k))^{−1} − 4π2^{−M} − 2^{7−M}, and B(χ_G,χ_G) = 2Σ_iT_i gives the first bound.
(7) For B(1_I, χ_G) = Σ_i[∫c_iχ_G(θ_i*1_I) + ∫_I c_i(θ_i*χ_G)]: θ_i*1_I = 2 except on a set of measure ≤ 2^{3−Mi}, and
∫c_iχ_G = (2/π)E[s_iχ_G] + O(2π2^{−M}) = (1/π)P(S'_i = 0) + O(2π2^{−M}) ≥ (π√(2k))^{−1} − 2π2^{−M}; by (2)–(3),
∫_I c_i(θ_i*χ_G) = 2(2/π)E[s_im_i] + O(4π2^{−M} + 2^{7−M}) = O(4π2^{−M} + 2^{7−M}) since m_i is independent of s_i. Sum over i. ∎ [proved]

**Lemma 4.3 (neutral intervals, size, adjacency).** For every ε ≥ 0:
(a) |B^ε(1_J,1_J)| ≤ 37|J| for every interval J;
(b) |B^ε(f,f')| ≤ 4·n(ℓ)·min(‖f‖₁,‖f'‖₁) if 0 ≤ f,f' ≤ 1 are supported in an interval of length ℓ, n(ℓ) := #{i ≤ k : 2^{−Mi} < 2ℓ};
(c) |B^ε(1_E,1_F)| ≤ 66ℓ if F is an interval, E is a union of at most two intervals, E ∩ F = ∅, and E ∪ F ⊂ an interval of length ℓ.
*Proof.* Only scales with 2^{−Mi}/2 < (diameter of the supports) contribute, since g(2^{Mi}|t−u|) = 0 for |t−u| ≤ 2^{−Mi}/2; and
Σ_{i: 2^{−Mi}<2ℓ}2^{−Mi} ≤ 2.04ℓ. (a) For t ∈ J at distance ≥ 2^{1−Mi} from ∂J, θ_i^ε*1_J(t) = ∫θ_i^ε ∈ [0,2] is independent of t;
|∫_{J'}c_i| ≤ 2^{−Mi}/π on any interval J'; the rest has measure ≤ 2^{2−Mi} and integrand ≤ 2. So each of the two terms is
≤ 9·2^{−Mi}. (b) |∫c_if'(θ_i^ε*f)| ≤ ∫|f'|(θ_i*|f|) = ∫|f|(θ_i*|f'|) ≤ 2min(‖f‖₁,‖f'‖₁). (c) For t ∈ F, θ_i^ε*1_E(t) ≠ 0 only
within 2^{1−Mi} of the ≤ 2 common endpoints, a set of measure ≤ 2^{3−Mi}; so each term is ≤ 2^{4−Mi}. ∎ [proved]

*The kernel.* Let M_k be the least integer ≥ 6 with 2^{M_k} ≥ 1200k, η_k := 2^{−2M_kk}, Y_k := 10k², for odd k ≥ 3. Fix
ζ ∈ C_c^∞((−1/4,1/4)) with 0 ≤ ζ ≤ 1 and ζ = 1 on [−1/8,1/8]. Let G_k, c_{k,i}, B_k^ε denote the objects above with (M,k) = (M_k,k),
and
  K(x,y) := Σ_{k odd ≥3} Σ_{i=1}^{k} 2^{M_ki}[φ_{k,i}(x)+φ_{k,i}(y)] Θ(2^{M_ki}(x−y)),  φ_{k,i}(x) := ζ(x₂−Y_k)cos(2π2^{M_ki}x₁).
The (k,i) term vanishes unless 2^{−M_ki}/2 < |x−y| < 2^{1−M_ki} (≤ 1/32) and min(|x₂−Y_k|,|y₂−Y_k|) < 1/4; the annuli for
different i are disjoint (2^{M_k} > 4), and the horizontal strips for different k are disjoint. So at each (x,y) at most one term
is non-zero, K is C^∞ off the diagonal, symmetric, |K(x,y)| ≤ 2·2^{M_ki}·‖g‖_∞ ≤ 4/|x−y|, and
|∇_xK| + |∇_yK| ≤ 2·2^{2M_ki}(‖ζ'‖_∞ + 2π + 2‖g'‖_∞) ≤ C₁/|x−y|²; hence the Hölder (here Lipschitz) CZ condition. [proved]

### 4.2 The measure
Block k: inner layer L_k^− := G_k × {Y_k−η_k}, outer layer L_k^+ := (I\G_k) × {Y_k+η_k}, spine V_k := {0} × [Y_k−k−1, Y_k−1]. Put
μ₀ := Σ_k H¹|_{L_k^−∪L_k^+∪V_k}, U_k := L_k^−∪L_k^+∪V_k. Consecutive blocks are at distance ≥ 39k > 2. Growth: a disc of radius
r ≤ 1 meets one block, with μ₀-mass ≤ 2r+2r+2r; a disc of radius r > 1 meets the line {x₁ = 0} (all spines) in length ≤ 2r and the
layers (mass 1 per block) of at most 1+r blocks; so μ₀(B(x,r)) ≤ 6r and μ := μ₀/6 has μ(B(x,r)) ≤ r. [proved]

*Where K lives.* If (x,y) ∈ supp μ₀ × supp μ₀ and K(x,y) ≠ 0, then both points are within vertical distance 1/4+1/32 of some
Y_k, hence both lie in L_k^−∪L_k^+. So the spines are invisible to K and different blocks do not interact. On a horizontal line
at height Y_k ± η_k, K(x,y) = K₁(x₁,y₁) (ζ = 1 there). [proved]

**Lemma 4.4 (offset).** Let E^−, E^+ ⊂ I be Borel and write x = (t, Y_k−η_k), y = (u, Y_k+η_k). Then
  |∫_{E^−}∫_{E^+} 1_{|x−y|>ε}K(x,y) du dt − ∫_{E^−}∫_{E^+} 1_{|t−u|>ε}K₁(t,u) du dt| ≤ (‖g'‖_∞+1)·min(|E^−|,|E^+|),
i.e. the interaction of the two layers equals the 1D form B_k^ε evaluated on the projected densities, up to this error.
*Proof.* φ_{k,i}(x) = c_{k,i}(t) and φ_{k,i}(y) = c_{k,i}(u); |g(2^{M_ki}((t−u)²+4η_k²)^{1/2}) − g(2^{M_ki}|t−u|)| ≤ 2‖g'‖_∞2^{M_ki}η_k,
non-zero only for |t−u| ≤ 2^{1−M_ki}; summing, ≤ Σ_i 2^{M_ki}·2·2‖g'‖2^{M_ki}η_k·2^{3−M_ki}·min ≤ 64‖g'‖η_k2^{M_kk}·min ≤ ‖g'‖·min.
The truncations differ only where ε²−4η_k² < (t−u)² ≤ ε², which matters only if ε ≥ 2^{−M_kk}/4 (otherwise K = 0 there); that set
has u-measure ≤ 8η_k²/ε for fixed t and |K| ≤ 8/ε there, giving ≤ 64η_k²ε^{−2}·min ≤ min. ∎ [proved]

Consequently, for a Borel set E, writing f_E^− := projection density of E ∩ L_k^− (i.e. χ_{G_k ∩ {t : (t,Y_k−η_k) ∈ E}}),
f_E^+ likewise, and f_E := f_E^− + f_E^+:
  Φ_ε(E ∩ (L_k^−∪L_k^+)) = B_k^ε(f_E, f_E) + O(2(‖g'‖+1)μ₀(E∩U_k)),  P_ε(F, E)|_{block k} = B_k^ε(f_F, f_E) + O(2(‖g'‖+1)μ₀((E∪F)∩U_k)).   (4.1)

### 4.3 Verification
**¬(W1) and ¬(W2)_a.** Q_k := [−1/2,1/2] × [Y_k−1, Y_k]. Then Q_k ∩ supp μ₀ = L_k^− ∪ {(0,Y_k−1)}, so for ε < 2^{−M_kk}/2,
Φ_ε(Q_k) = B_k(χ_{G_k}, χ_{G_k}) ≥ √k/(2√2π) − 1/4 by Lemma 4.2 (k(8π+256)2^{−M_k} ≤ 1/4). For k ≥ k₀(a) (η_k ≤ (a−1)/2),
aQ_k ∩ supp μ₀ = L_k^−∪L_k^+ ∪ (a piece of V_k), so by (4.1) P_ε(aQ_k, Q_k) = B_k(1_I, χ_{G_k}) + O(1) ≥ (√2/π)√k − O(1). For every
fixed A ≥ 1 and k large, μ₀(AQ_k) ≤ μ₀(A·aQ_k) ≤ 1 + Aa (one block, the spine contributes ≤ Aa). Both ratios → ∞, so (W1) and
(W2)_a fail for every choice of A, C (both halves of (W2): K is symmetric). [proved]

**(W3) holds with A = 3.** Let B = B̄(z,R), ε > 0. Φ_ε(B) = Σ_k Φ_ε(B∩(L_k^−∪L_k^+)); fix k with B ∩ (L_k^−∪L_k^+) ≠ ∅; it suffices
to show |Φ_ε(B∩(L_k^−∪L_k^+))| ≤ C·μ₀(3B ∩ U_k) with C independent of k, B, ε (the sets U_k are disjoint).
* If R < 2^{−M_kk}/4, then diam B < 2^{−M_kk}/2 and K = 0 on B×B: Φ_ε = 0.
* Otherwise let C_± := {t ∈ I : (t, Y_k±η_k) ∈ B}; these are concentric intervals (centre z₁) intersected with I, so one
  contains the other. Put D := C_−∩C_+ and O := (C_−∪C_+)\D. Then f_B = 1_D + f_O with 0 ≤ f_O ≤ 1_O (on D the two layers have
  complementary densities). By (4.1) and Lemma 4.3(a),(b),
    |Φ_ε(B∩(L_k^−∪L_k^+))| ≤ 37|D| + 12k|O| + 2(‖g'‖+1)μ₀(B∩U_k).
  Here |D| ≤ μ₀(B∩U_k). If w_± are the half-chords of the full disc at heights Y_k±η_k (0 if empty), |w_−−w_+|² ≤ |w_−²−w_+²| =
  4|z₂−Y_k|η_k ≤ 4(R+η_k)η_k (also when one chord is empty), so |O| ≤ min(1, 4((R+η_k)η_k)^{1/2}).
  - R ≥ 4: pick x₀ ∈ B on a layer; 3B ⊃ B̄(x₀,2R) ⊃ {0}×[Y_k−min(2R−1, k+1), Y_k−1], so μ₀(3B∩U_k) ≥ min(R, k). Then
    12k|O|/min(R,k) ≤ 12·max(4√2·k√η_k, 1) = 12.
  - 2^{−M_kk}/4 ≤ R < 4: R ≥ 2η_k, so every t ∈ I with |t−x₀,₁| ≤ R gives a layer point (exactly one of the two layers lies over t)
    within distance 2R of x₀: μ₀(3B∩U_k) ≥ min(R, 1/2). With |O| ≤ 4(2Rη_k)^{1/2}: for R ≤ 1/2,
    12k|O|/R ≤ 48√2·k(η_k/R)^{1/2} ≤ 96√2·k(η_k2^{M_kk})^{1/2} = 96√2·k2^{−M_kk/2}; for 1/2 < R < 4, 24k|O| ≤ 192√2·k η_k^{1/2}.
    Both are ≤ 1 because M_k ≥ 12 (2^{M_k} ≥ 1200k ≥ 3600).
  So |Φ_ε(B)| ≤ (52 + 2‖g'‖_∞)μ₀(3B) for all B, ε. [proved]

**(W4)_a holds for every a > 1 with A = 3a.** By symmetry of K the two halves coincide; P_ε(aB,B) = Φ_ε(B) + P_ε(aB\B, B). Fix k
as above; if B misses the layers of block k, its contribution is 0. With D ⊂ D_a and O, O_a the sets above for B and aB,
f_{aB\B} = f_{aB} − f_B = 1_{D_a\D} + f_{O_a} − f_O, and by (4.1)
  P_ε(aB\B,B)|_{block k} = B_k^ε(1_{D_a\D}, 1_D) + B_k^ε(1_{D_a\D}, f_O) + B_k^ε(f_{O_a}−f_O, f_B) + O(μ₀(aB∩U_k)).
D_a\D is a union of ≤ 2 intervals adjacent to D, so the first term is ≤ 66|D_a| ≤ 66μ₀(aB∩U_k) (Lemma 4.3(c)); the others are
≤ 16k(|O|+|O_a|) by Lemma 4.3(b), and |O_a| ≤ min(1, 4((aR+η_k)η_k)^{1/2}). The two cases above, applied to B (normaliser
μ₀(3B∩U_k) ≤ μ₀(3aB∩U_k)) and to the disc aB of radius aR (normaliser μ₀(3·aB∩U_k)), bound these by Cμ₀(3aB∩U_k), C
independent of k, when R ≥ 2^{−M_kk}/4. If R < 2^{−M_kk}/4, then Φ_ε(B) = 0 and all pairs in B × aB are at distance
< (1+a)2^{−M_kk}/4, so for k ≥ k₀(a) only the finest scale i = k can act; Lemma 4.3(b) with n = 1 and min(‖f‖₁,‖f'‖₁) ≤ ‖f_B‖₁
gives |P_ε(aB\B,B)|_{block k}| ≤ 4μ₀(B∩U_k) + O(μ₀(aB∩U_k)). (For the finitely many k < k₀(a) every bound holds with a constant
depending on a.) [proved]

**Conclusion S.** For every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth symmetric CZ kernel (d = 1) with (W3) and
(W4)_a but neither (W1) nor (W2)_a. Hence (W3)⇏(W1), (W4)⇏(W1), (W4)⇏(W2) (and again (W3)⇏(W2)). [proved]

Remark. The spine is what kills (W3)/(W4) for huge balls, which mimic the flat face (as in E1): such a ball contains
L_k^− only, but 3B contains a spine of length ≈ k, while the self-interaction of one layer is at most 4k (Lemma 4.3(b)).

## 5. Example S′ (diagonal layers, no spine): (W1) ∧ (W2)_a ∧ ¬(W3) ∧ ¬(W4)_a

Idea: rotate the layers of §4 to the direction e := (1,1)/√2. Faces of axis-parallel cubes then cross the layers at 45°, so a
cube contains one layer without the other only over a parameter set of length ≤ 4η; but huge balls can still contain exactly
one layer (as in E1). The 1D calculus of §4 is unchanged, because Θ is radial and everything else is written in the coordinates
along and across the layers.

*Data.* e^⊥ := (−1,1)/√2. For odd k ≥ 3 let M_k, η_k, G_k, c_{k,i} be as in §4, and let p_k := (0, Y'_k) with Y'_3 := 0,
Y'_{k+2} := Y'_k + k/η_{k+2}. Block coordinates: t_k(x) := ⟨x−p_k, e⟩, s_k(x) := ⟨x−p_k, e^⊥⟩. Kernel: K as in §4.1 with
φ_{k,i}(x) := ζ(s_k(x)) cos(2π2^{M_ki}t_k(x)). Measure: block k consists of the inner layer L_k^− := {p_k + te − η_ke^⊥ : t ∈ I}
with density χ_{G_k}(t)dt and the outer layer L_k^+ := {p_k + te + η_ke^⊥ : t ∈ I} with density χ_{I\G_k}(t)dt; no spine;
μ₀ := sum over k, U_k := L_k^−∪L_k^+.
The lines {s_k = 0} are parallel, at mutual distance |Y'_k − Y'_{k'}|/√2 ≥ 3/η_5 > 1, so the strips {|s_k| < 1/4} are disjoint and
the CZ verification of §4.1 applies verbatim. Different blocks are at distance > 2, so μ₀(B(x,r)) ≤ 4r (radius r ≤ 1: one
block, two segments of density ≤ 1; r > 1: at most 1+r blocks of mass 1). "Where K lives", Lemma 4.4 and (4.1) hold verbatim
in the coordinate t_k, since the rigid motion x ↦ (t_k(x), s_k(x)) carries block k, its strip and its kernel terms onto those
of §4 (with Y_k replaced by 0). [proved]

**¬(W3) and ¬(W4)_a.** R_k := 1/(4η_k), B_k := B̄(p_k − R_ke^⊥, R_k). In block coordinates the centre is (0, −R_k). Then
(t, −η_k) ∈ B_k iff t² ≤ 2R_kη_k − η_k² = 1/2 − η_k², so L_k^− ⊂ B_k; the top of B_k has s = 0 < η_k, so B_k ∩ L_k^+ = ∅; and
L_k^+ ⊂ aB_k for k ≥ k₁(a), exactly as in §3.5. For fixed A and k large, AB_k ⊂ B̄(p_k, (A+1)R_k) meets no other block, since
the other blocks are at distance ≥ (k−2)/η_k − 2 from p_k. Hence, for ε < 2^{−M_kk}/2, Φ_ε(B_k) = B_k(χ_{G_k},χ_{G_k}) ≥
√k/(2√2π) − 1/4 and P_ε(aB_k,B_k) = B_k(1_I,χ_{G_k}) + O(1) ≥ (√2/π)√k − O(1) (Lemma 4.2 and (4.1)), while μ₀(AB_k) ≤
μ₀(A·aB_k) ≤ 1. So (W3) and (W4)_a fail for every A, C. [proved]

**Crossing bound.** Let Q be a closed square of side ℓ, and C_± := {t ∈ I : p_k + te ± η_ke^⊥ ∈ Q}. Then C_± are intervals and
|C_+ΔC_−| ≤ 4η_k. Indeed, if Q − p_k = [α,α+ℓ]×[β,β+ℓ], then p_k + te + σηe^⊥ − p_k = ((t−ση)/√2, (t+ση)/√2), so the point lies in
Q iff t ∈ [u_σ, v_σ] with u_σ := max(√2α+ση, √2β−ση) and v_σ := min(√2(α+ℓ)+ση, √2(β+ℓ)−ση). Changing σ moves u_σ and v_σ by
≤ 2η each, so |[u_+,v_+]Δ[u_−,v_−]| ≤ 4η (also when one of them is empty: the other then has length < 4η), and intersecting
with I does not increase the symmetric difference. [proved]

**Normaliser.** If Q contains a layer point x₀ = p_k + t₀e ± η_ke^⊥ and ℓ ≥ 4η_k, then B̄(x₀,ℓ) ⊂ 3Q contains both layers over
[t₀−ℓ/2, t₀+ℓ/2] ∩ I (distance ≤ (ℓ²/4 + 4η_k²)^{1/2} ≤ ℓ), so μ₀(3Q∩U_k) ≥ min(ℓ/2, 1/2). [proved]

**(W1) holds with A = 3.** Fix Q, ε and a block k met by Q. Put D := C_−∩C_+, O := C_+ΔC_−, so f_Q = 1_D + f_O with
0 ≤ f_O ≤ 1_O and |O| ≤ 4η_k. If √2ℓ < 2^{−M_kk}/2, K = 0 on Q×Q. Otherwise ℓ ≥ 2^{−M_kk}/(2√2) ≥ 4η_k, and by (4.1) and
Lemma 4.3(a),(b),
  |Φ_ε(Q∩U_k)| ≤ 37|D| + 12k|O| + 2(‖g'‖+1)μ₀(Q∩U_k),
with |D| ≤ μ₀(Q∩U_k) and 12k|O| ≤ 48kη_k ≤ 48kη_k·4√2·2^{M_kk}·min(ℓ/2,1/2) = 192√2·k2^{−M_kk}·min(ℓ/2,1/2) ≤ μ₀(3Q∩U_k).
Summing over the disjoint U_k: |Φ_ε(Q)| ≤ (40+2‖g'‖_∞)μ₀(3Q) for all Q and ε. [proved]

**(W2)_a holds with A = 3a.** By symmetry the two halves coincide, and P_ε(aQ,Q) = Φ_ε(Q) + P_ε(aQ\Q,Q). With D ⊂ D_a (both
intervals) and O, O_a the sets above for Q and aQ (|O_a| ≤ 4η_k by the crossing bound applied to aQ), f_{aQ\Q} =
1_{D_a\D} + f_{O_a} − f_O, and as in the proof of (W4)_a in §4.3,
  |P_ε(aQ\Q,Q)|_{block k}| ≤ 66|D_a| + 16k(|O|+|O_a|) + O(μ₀(aQ∩U_k)) ≤ 66μ₀(aQ∩U_k) + 128kη_k + O(μ₀(aQ∩U_k)).
If √2ℓ ≥ 2^{−M_kk}/2, then 128kη_k ≤ μ₀(3Q∩U_k) as above. If √2ℓ < 2^{−M_kk}/2, then Φ_ε(Q∩U_k) = 0, all pairs in Q × aQ are at
distance < (1+a)2^{−M_kk}/4, so for k ≥ k₀(a) only the scale i = k acts, and Lemma 4.3(b) gives ≤ 4μ₀(Q∩U_k) + O(μ₀(aQ∩U_k)).
(For the finitely many k < k₀(a), Lemma 4.3(b) gives the bound 4k·μ₀(Q∩U_k) + O(μ₀(aQ∩U_k)).) [proved]

**Conclusion S′.** For every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth symmetric CZ kernel (d = 1) with (W1) and
(W2)_a but neither (W3) nor (W4)_a. Hence (W1)⇏(W3), (W2)⇏(W3), (W2)⇏(W4) (and again (W1)⇏(W4)). [proved]

### 5.1 Example R′ (diagonal version of R): (W4)_a ∧ ¬(W3)
*Data.* For n ≥ 2^{10} take M_n, η_n, θ, λ_i, Λ_i as in §6.2, p_n := (0, Y'_n) with Y'_{2^{10}} := 0, Y'_{n+1} := Y'_n + n/η_{n+1},
block coordinates t_n, s_n as above, φ_{n,i}(x) := ζ(s_n(x))Λ_i(t_n(x))cos(2π2^{M_ni}t_n(x)), and block n consisting of
L_n^− := {p_n + te − η_ne^⊥ : t ∈ I} with density θ(t)dt and L_n^+ := {p_n + te + η_ne^⊥ : t ∈ I} with density (1−θ(t))dt. As
above, K is a smooth symmetric CZ kernel, μ₀(B(x,r)) ≤ 4r, and the 1D calculus of §6.2 (Lemmas 4.3, 4.4, (4.1), R1, R2) holds
verbatim in the coordinate t_n. Write θ_− := θ, θ_+ := 1−θ. [proved]

**¬(W3).** B_n := B̄(p_n − R_ne^⊥, R_n), R_n := 1/(4η_n), contains L_n^− and misses L_n^+ (as above), and AB_n meets no other
block for n large. So for ε < 2^{−M_nn}/2, Φ_ε(B_n) = B(θ,θ) ≥ (8/π)·7·10^{−4}n^{1/4} − 1/4 (Lemmas R1 with J = I, and Q(b)),
while μ₀(AB_n) ≤ 1. [proved]

**(W4)_a holds with A = 3a.** Fix B = B̄(z,R), ε > 0, and a block n met by B. Write z = p_n + t_ze + s_ze^⊥, h_σ := |s_z − ση_n|,
w_σ := ((R² − h_σ²)_+)^{1/2}, w_σ^a := ((a²R² − h_σ²)_+)^{1/2}. Then C_σ := {t ∈ I : p_n + te + ση_ne^⊥ ∈ B} = [t_z−w_σ, t_z+w_σ] ∩ I
(empty if R < h_σ), and C_σ^a likewise. These are concentric, so D := C_−∩C_+ is an interval and O := C_−ΔC_+ = C_{σ*}\C_{−σ*}
(σ* the index with the longer chord) is a union of ≤ 2 intervals; f_B = 1_D + θ_{σ*}1_O, and likewise f_{aB} = 1_{D_a} + θ_{σ_a}1_{O^a}.
As in §4.3, |w_− − w_+|² ≤ |h_+² − h_−²| = 4|s_z|η_n ≤ 4(R+η_n)η_n, and the same holds for w^a_±.
* Case R < 2^{−M_nn}/4: Φ_ε(B∩U_n) = 0, and for n ≥ n₀(a) only the scale i = n acts on B × aB, so Lemma 4.3(b) and (4.1) give
  |P_ε(aB,B)|_n| ≤ 4μ₀(B∩U_n) + O(μ₀(aB∩U_n)).
* Case R ≥ 2^{−M_nn}/4. For n ≥ n₀(a), (a−1)R ≥ 2η_n. If t ∈ C_σ, the point x := p_n + te + ση_ne^⊥ lies in B, and
  |x − 2ση_ne^⊥ − z| ≤ R + 2η_n ≤ aR, so t ∈ C_σ^a ∩ C_{−σ}^a. Hence D ∪ O ⊂ D_a. By (4.1),
  P_ε(aB,B)|_n = B^ε(1_{D_a},1_D) + B^ε(1_{D_a},θ_{σ*}1_O) + B^ε(θ_{σ_a}1_{O^a}, f_B) + O(2(‖g'‖+1)μ₀(aB∩U_n)).
  (T1) B^ε(1_{D_a},1_D) = B^ε(1_D,1_D) + B^ε(1_{D_a\D},1_D), and D_a\D is a union of ≤ 2 intervals adjacent to D, so
  |T1| ≤ 44|D| + 66|D_a| (Lemmas R2 and 4.3(c)).
  (T2) For each of the ≤ 2 intervals O' of O: B^ε(1_{D_a},θ_{σ*}1_{O'}) = B^ε(1_{O'},θ_{σ*}1_{O'}) + B^ε(1_{D_a\O'},θ_{σ*}1_{O'}). The
  first term is ≤ 33|O'| for θ and ≤ (33+44)|O'| for 1−θ (Lemma R2), the second is ≤ 66|D_a| (Lemma 4.3(c), with weight
  θ_{σ*} ∈ [0,1] on O' as allowed in §6.2, since D_a\O' is a union of ≤ 2 intervals adjacent to O'). So |T2| ≤ 286|D_a|.
  (T3) f_B lives on {|t−t_z| ≤ w_max} and O^a ⊂ {|t−t_z| > w^a_min} (w_max := max_σ w_σ, w^a_min := min_σ w^a_σ). Since B meets a
  layer, min_σ h_σ ≤ R, so h_σ ≤ R + 2η_n for both σ, and (w^a_σ)² − w_σ² ≥ min((a²−1)R², a²R² − (R+2η_n)²) ≥ (a²−1)R²/2 once
  R ≥ 16η_n/(a²−1) (true for n ≥ n₀(a)). Thus w^a_σ − w_σ ≥ (a²−1)R²/(2(a+1)R) = (a−1)R/2, and
  w^a_min − w_max ≥ (a−1)R/2 − 2(2Rη_n)^{1/2} ≥ (a−1)R/4 for n ≥ n₀(a). If (a−1)R/4 ≥ 2^{1−M_n}, the supports are farther apart
  than the range 2^{1−M_ni} of every scale, so T3 = 0. Otherwise R < R_a := 2^{3−M_n}/(a−1) ≤ 1/2 (n ≥ n₀(a)), and Lemma 4.3(b)
  gives |T3| ≤ 4n|O^a| ≤ 8n|w^a_− − w^a_+| ≤ 16n(2aRη_n)^{1/2}.
  Normalisers: |D| ≤ |D_a| ≤ μ₀(aB∩U_n) (both layers over D_a lie in aB, total density 1), and, as in §4.3,
  μ₀(3aB∩U_n) ≥ μ₀(3B∩U_n) ≥ min(R, 1/2). In the last subcase, |T3|/min(R,1/2) ≤ 16n(2aη_n/R)^{1/2} ≤ 16n(8a)^{1/2}2^{−M_nn/2} ≤ 1
  for n ≥ n₀(a).
Hence |P_ε(aB,B)|_n| ≤ C_aμ₀(3aB∩U_n) for n ≥ n₀(a), and for the finitely many n < n₀(a), Lemma 4.3(b) gives
|P_ε(aB,B)|_n| ≤ 4nμ₀(B∩U_n) + O(μ₀(aB∩U_n)). Summing over n, and by symmetry for P_ε(B,aB), (W4)_a holds. [proved]

**Conclusion R′.** For every a > 1 there are μ on ℝ² with μ(B(x,r)) ≤ r and a smooth symmetric CZ kernel (d = 1) with (W4)_a
but not (W3). Hence (W4)⇏(W3). [proved]

Remark. Two concentric circles (the disc B̄(c,ρ₀) separates them, while a cube face can lie between them only over arclength
O((ρ₀η)^{1/2})) would serve the same purpose, but they need curved versions of Lemmas 4.3–4.4. The diagonal layers avoid this.

## 6. The pairs (W2)⇒(W1) and (W4)⇒(W3): a dyadic lemma and Example R

### 6.1 Reduction and Lemma Q

In §4 the failure of (W1) came together with the failure of (W2), because with complementary layers the (W2) quantity is
B(1_I, θ) (θ := inner density) and the (W1) quantity is B(θ,θ). With the digit calculus of Lemma 4.2, a density θ that is a
function of the block signs, and kernel amplitudes λ_i(x) (functions of the coarser block signs, smoothed at scale
2^{3−Mi}, so |∇λ_i| ≲ 2^{Mi}) inserted into φ_{k,i}, one gets on every dyadic "node" interval J at level l (an atom of the
first l block signs), with θ_i := E[θ | s_1..s_i], θ_i − θ_{i−1} = d_is_i:
  B(1_J, θ1_J) = (4/π)|J|·E_J[Σ_{i>l} λ_i d_i] + small,  B(θ1_J, θ1_J) = (8/π)|J|·E_J[Σ_{i>l} λ_i θ_{i−1} d_i] + small.
For cubes and flat complementary layers (no spine needed), (W2) reduces to the first quantity being O(|J|) uniformly over node
intervals (general intervals: Lemma R2 below), and ¬(W1) to the second being unbounded. This leads to:

**Lemma Q (dyadic model).** For every n ≥ 2^{10} there are a martingale θ_i = E[θ|F_i] (F_i := σ(s_1..s_i), s_l i.i.d. fair
signs) with θ ∈ [0,1], θ_i − θ_{i−1} = d_is_i, and F_{i−1}-measurable λ_i ∈ [−1,1], such that
  (a) |E[Σ_{i>l}λ_id_i | F_l]| ≤ 1 for all l and all atoms of F_l,  (b) E[Σ_{i=1}^n λ_iθ_{i−1}d_i] ≥ 7·10^{−4}·n^{1/4}.

*Proof.* Let d := 1/(16√n), r := ⌊16√n⌋ (so rd ≤ 1 and r ≤ n/2), W_m := Σ_{l≤m}s_l, τ := min{m : |dW_m| ≥ ¼} (min ∅ := ∞),
θ_m := ½ + dW_{m∧τ}. Then θ_m ∈ [¼−d, ¾+d] ⊂ [0,1] is a martingale with d_m = d·1{τ ≥ m}, and {τ ≥ m} ∈ F_{m−1}.
For i > r put X_i := r^{−1/2}Σ_{l=1}^{r}s_{i−l}, λ'_i := clip(X_i, [−1,1]), b_i := E[λ'_id_i|F_{i−1−r}]/E[d_i|F_{i−1−r}]
(b_i := 0 where the denominator vanishes; then d_i = 0 there), λ_i := (λ'_i − b_i)/2; for i ≤ r put λ_i := 0. Since b_i is a
d_i-weighted average of λ'_i, |b_i| ≤ 1 and |λ_i| ≤ 1; and E[λ_id_i | F_{i−1−r}] = 0.
(a) For i > l + r, E_l[λ_id_i] = E_l[E[λ_id_i|F_{i−1−r}]] = 0. So |E_lΣ_{i>l}λ_id_i| ≤ Σ_{i=l+1}^{l+r}d = rd ≤ 1.
(b) Since E[θ_{i−1−r}λ_id_i] = 0, the sum equals Σ_{i>r}E[(θ_{i−1}−θ_{i−1−r})λ_id_i]. On {τ ≥ i} (where d_i ≠ 0),
θ_{i−1}−θ_{i−1−r} = d√r X_i. So the sum is ½d²√r Σ_{i>r}(E[1{τ≥i}X_i clip X_i] − E[1{τ≥i}X_ib_i]). Now
X clip X = min(X²,|X|) ≥ X² − X⁴/4 and E X_i² = 1, E X_i⁴ = 3 − 2/r, so E[X_i clip X_i] ≥ ¼, and
E[1{τ<i}X_i clip X_i] ≤ E[1{τ<i}|X_i|] ≤ p^{1/2} with p := P(τ ≤ n). Also E[1{τ≥i}X_i | F_{i−1−r}] = −E[1{τ<i}X_i | F_{i−1−r}]
(E[X_i|F_{i−1−r}] = 0), so |E[1{τ≥i}X_ib_i]| ≤ E[1{τ<i}|X_i|] ≤ p^{1/2}. By the maximal inequality for the simple random walk,
p = P(max_{m≤n}|W_m| ≥ 1/(4d)) ≤ 2exp(−1/(32nd²)) = 2e^{−8}, so p^{1/2} ≤ 0.026. Hence the sum is
≥ ½d²√r(n−r)(¼ − 0.052) ≥ 0.099·(256n)^{−1}·(16√n−1)^{1/2}·(n/2) ≥ 7·10^{−4}n^{1/4}. ∎ [proved]

### 6.2 Example R (N = 2, d = 1, symmetric kernel): (W2)_a ∧ ¬(W1)

*Data.* For each integer n ≥ 2^{10} take (θ, λ_i, d_i) from Lemma Q (on n signs). Let M_n be the least integer ≥ 12 with
2^{M_n} ≥ 2^{14}n, η_n := 2^{−2M_nn}, Y_n := 10n². With M = M_n and the digit signs s_i(t) of §4.1 (i ≤ n), put
θ(t) := θ(s_1(t),…,s_n(t)) ∈ [0,1] and λ_i(t) := λ_i(s_1(t),…,s_{i−1}(t)). A *level-l node* is a dyadic interval of length
2^{−(Ml+2)} (l ≥ 1), or a unit interval (l = 0); λ_i is constant on level-(i−1) nodes. Let Λ_i := λ_i * ρ_{w_i}, w_i := 2^{3−Mi},
ρ_w := w^{−1}ρ(·/w), ρ ∈ C_c^∞((−1,1)), ρ ≥ 0, ∫ρ = 1. Then |Λ_i| ≤ 1, |Λ_i'| ≤ 2‖ρ‖_∞/w_i ≤ ‖ρ‖_∞2^{Mi}, and Λ_i = λ_i outside
the w_i-neighbourhood of the level-(i−1) node endpoints.
*Kernel.* K(x,y) := Σ_nΣ_{i=1}^{n} 2^{M_ni}[φ_{n,i}(x)+φ_{n,i}(y)]Θ(2^{M_ni}(x−y)), φ_{n,i}(x) := ζ(x₂−Y_n)Λ_i(x₁)cos(2π2^{M_ni}x₁).
The verification of §4.1 applies (|∇φ_{n,i}| ≤ (‖ζ'‖_∞+‖ρ‖_∞+2π)2^{M_ni}): K is a smooth symmetric CZ kernel, d = 1. [proved]
*Measure.* μ₀ := Σ_n [θ(t)dt ⊗ δ_{Y_n−η_n} + (1−θ(t))dt ⊗ δ_{Y_n+η_n}], t ∈ I (no spine). Each layer has density ≤ 1 and each
block mass 1, so μ₀(B(x,r)) ≤ 4r. [proved]
*1D calculus.* B^ε(f,f') := Σ_i[∫Λ_ic_if'(θ_i^ε*f) + ∫Λ_ic_if(θ_i^ε*f')]. Lemma 4.3 holds verbatim, with f' = θ1_F allowed in
(c), since its proof only uses |Λ_ic_i| ≤ 1 and 0 ≤ θ ≤ 1. Lemma 4.4 and (4.1) hold with f_E^− := θ·1{t : (t,Y_n−η_n) ∈ E},
f_E^+ := (1−θ)·1{t : (t,Y_n+η_n) ∈ E}. [proved]

**Lemma R1 (main terms).** Let J be a level-l node in I. For ε < 2^{−M n}/2,
  B(1_J, θ1_J) = (4/π)|J|E_J[Σ_{i>l}λ_id_i] + e₁,  B(θ1_J, θ1_J) = (8/π)|J|E_J[Σ_{i>l}λ_iθ_{i−1}d_i] + e₂,  |e₁|,|e₂| ≤ n2^{12−M}|J|,
where E_J is the average over J (on J the block signs of levels > l are i.i.d. fair). For general ε the first identity holds
with Σ_{i>l} replaced by the sum over untruncated scales (2^{−Mi}/2 > ε) and an extra error ≤ 4|J| from the (at most one)
partially truncated scale (Lemma 4.3(b)).
*Proof.* Scales i ≤ l do not act inside J (|t−u| < |J| ≤ 2^{−Mi}/2). Fix i > l. Let Good be the set of t ∈ J such that
[t−2^{1−Mi}, t+2^{1−Mi}] ⊂ J lies in one level-(i−1) node and dist(t, level-(i−1) endpoints) ≥ w_i. There are
≤ 2|J|2^{M(i−1)+2} such endpoints in J̄, each excluding measure ≤ 20·2^{−Mi}, so |J\Good| ≤ 2^{8−M}|J|. On Good: Λ_i = λ_i,
θ_i*1_J = 2, and θ_i*(θ1_J) = 2θ_{i−1} by Lemma 4.1 (on the window, θ(t−s) = P(t−s) with P 2^{−Mi}-periodic, and the mean of P
over a period is E[θ|F_{i−1}] = θ_{i−1}). All integrands are ≤ 2, so up to errors ≤ 4·2^{8−M}|J| each,
∫Λ_ic_iθ1_J(θ_i*1_J) ≈ 2∫_Jλ_ic_iθ, ∫Λ_ic_i1_J(θ_i*(θ1_J)) ≈ 2∫_Jλ_ic_iθ_{i−1}, ∫Λ_ic_iθ1_J(θ_i*(θ1_J)) ≈ 2∫_Jλ_ic_iθθ_{i−1}.
By step (3) of Lemma 4.2, E[c_i | all block digits] = (2/π)s_i + O(2π2^{−M}); λ_i, θ, θ_{i−1} are functions of block digits, and
E[s_iθ|F_{i−1}] = d_i, E[s_i|F_{i−1}] = 0. Hence the three integrals equal (2/π)|J|E_J[λ_id_i], 0, (2/π)|J|E_J[λ_iθ_{i−1}d_i],
each up to 2π2^{−M}|J|. Per scale the total error is ≤ (8π + 2^{11})2^{−M}|J| ≤ 2^{12−M}|J|. ∎ [proved]

**Lemma R2 (all intervals).** For every interval J ⊂ I and every ε > 0: |B^ε(1_J,θ1_J)| ≤ 33|J| and |B^ε(1_J,1_J)| ≤ 44|J|.
*Proof.* (i) J a node: partial tail sums obey |E_J Σ_{l<i<m}λ_id_i| ≤ |E_JΣ_{i>l}λ_id_i| + |E_J E[Σ_{i≥m}λ_id_i | F_{m−1}]| ≤ 2 by
Lemma Q(a); with Lemma R1 and n2^{12−M_n} ≤ 1/4, |B^ε(1_J,θ1_J)| ≤ (8/π + 1/4 + 4)|J| ≤ 8|J|.
(ii) General J: let 𝒫 be the maximal nodes contained in J and l* their least level. A level-l piece (l > l*) has a parent that
meets J without being contained in it, hence contains an endpoint of J; so level-l pieces have total length
≤ 2·2^{−(M(l−1)+2)} ≤ 2^{1−M(l−1−l*)}|J| (J contains a level-l* node). Also |J| < 2^{−M(l*−1)} (J contains no level-(l*−1) node).
By bilinearity B^ε(1_J,θ1_J) = Σ_P B^ε(1_P,θ1_P) + Σ_P B^ε(1_{J\P},θ1_P). The first sum is ≤ 8|J| by (i). In the second,
for scales with |P|/4 ≤ 2^{−Mi} < 2|J| (at most l_P − l* + 1 of them) Lemma 4.3(b) gives ≤ 4|P| each, and for finer scales
only the ≤ 2 endpoints of P matter, giving ≤ Σ_i 2^{5−Mi} ≤ 16|P|. Summing level by level (levels l*, l*+1 have total length
≤ |J|), the second sum is ≤ 24|J| + |J|. So |B^ε(1_J,θ1_J)| ≤ 33|J|.
(iii) B^ε(1_J,1_J) = Σ_i 2∫Λ_ic_i1_J(θ_i^ε*1_J). Away from the 2^{1−Mi}-neighbourhood of ∂J, θ_i^ε*1_J is a constant κ ∈ [0,2],
and integration by parts gives |∫_{J'}Λ_ic_i| ≤ (π2^{Mi})^{−1}(2 + ∫_{J'}|Λ_i'|) ≤ (π2^{Mi})^{−1}(4 + 8|J|2^{M(i−1)}). So each scale
contributes ≤ 21.1·2^{−Mi} + 10.2·2^{−M}|J|, and summing over 2^{−Mi} < 2|J| gives ≤ 44|J|. ∎ [proved]

**Verification.** *¬(W1):* Q_n := I × [Y_n−1, Y_n] contains exactly the inner layer of block n, so for small ε
Φ_ε(Q_n) = B(θ,θ) ≥ (8/π)·7·10^{−4}n^{1/4} − 1/4 (Lemmas R1, Q), while μ₀(AQ_n) ≤ 1 for fixed A and n large. [proved]
*(W2)_a with A = 1:* fix a cube Q (side ℓ, horizontal projection J_Q) and a block n; put J := J_Q ∩ I, J_a := aJ_Q ∩ I.
(α) Q contains neither layer of block n: contribution 0. (β) Q contains both layers: so does aQ, f_Q = 1_J, f_{aQ} = 1_{J_a},
and by (4.1) and Lemmas R2, 4.3(c), |P_ε(aQ,Q)|_n| ≤ 44|J| + 66|J_a| + O(μ₀(aQ∩U_n)). (γ) Q contains exactly one layer: if
ℓ < 4η_n/(a−1), all pairs of aQ × Q are closer than 2^{−M_nn}/2 for n ≥ n₀(a) and the contribution is 0; otherwise aQ extends
≥ 2η_n beyond Q vertically, so it contains both layers over J_a, f_Q ∈ {θ1_J, (1−θ)1_J}, f_{aQ} = 1_{J_a}, and
B^ε(1_{J_a}, θ1_J) = B^ε(1_J,θ1_J) + B^ε(1_{J_a\J},θ1_J) is ≤ 33|J| + 66|J_a| (also with 1−θ, adding Lemma R2's 44|J|).
In (β), (γ), |J_a| ≤ μ₀(aQ∩U_n) (both layers over J_a lie in aQ, total density 1). Summing over n,
|P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ Cμ₀(aQ) with C depending only on a. [proved]

**Conclusion R.** (W2)_a ⇏ (W1) for every a > 1 (N = 2, d = 1, symmetric smooth kernel). [proved]
With diagonal layers in place of horizontal ones, the same construction gives (W4)_a ∧ ¬(W3) (Example R′, §5.1). [proved]
The growth is only ≈ (log(1/η))^{1/4}; by the upper bound below this is the best this mechanism can give.

**Upper bound (n^{1/4} is optimal for this mechanism).** Under (a), |E Σ_{i=1}^nλ_iθ_{i−1}d_i| ≤ 1 + ½(1+2√n)^{1/2}.
*Proof.* A_m := Σ_{i≤m}λ_id_i is predictable, A_0 = 0. Abel summation and E[A_m(θ_m−θ_{m−1})] = 0 give
E Σθ_{m−1}(A_m−A_{m−1}) = E[θ_nA_n]. Let N_m := E_m[A_n] and R_m := N_m − A_m = E_m[A_n−A_m], so |R_m| ≤ 1 by (a). Then
E[θ_nN_n] − θ_0N_0 = Σ_mE[Δθ_mΔN_m] ≤ (Var θ_n)^{1/2}(E(N_n−N_0)²)^{1/2} ≤ ½(E(N_n−N_0)²)^{1/2}, and |θ_0N_0| ≤ |E A_n| ≤ 1.
Since ΔA_m is F_{m−1}-measurable, E[ΔN_mΔA_m] = 0, so E(N_n−N_0)² = ΣE[ΔN_mΔR_m] = ΣE[ΔA_mΔR_m] + ΣE[(ΔR_m)²]. Here
|ΣE[ΔA_mΔR_m]| ≤ 2EΣ|d_m|, and from R_n² − R_0² = Σ[(ΔR_m)² + 2R_{m−1}ΔR_m] with E[R_{m−1}ΔR_m] = −E[R_{m−1}ΔA_m]:
ΣE[(ΔR_m)²] ≤ 1 + 2EΣ|d_m|. Finally EΣ|d_m| ≤ (nΣE d_m²)^{1/2} ≤ (n/4)^{1/2}. ∎ [proved]
So with n ≈ log₂(1/η)/M active scales, any example of this type has ratio O((log 1/η)^{1/4}); Lemma Q attains this order.

## 7. Numerics (evidence only)
* `code_A/check_E1.py` (2 s): Lemma 3.1 identity I_j(t) = γ(2^{j+1}η)sin(2^jβt) matches quadrature to 3·10^{−12} (30 random
  (j,t), a = 1.5, η = 2^{−12}); γ(0) = 0.2711 > 0 for χ = exp(−1/((r−½)(2−r))). Lemma 3.2: the exact formula
  ∫F⁴ = (12k²−6k−24(k−2))/16 agrees with brute-force enumeration for k = 1..8, and ∫|F| ≥ (k/6)^{1/2} for k ≤ 16 (the rows k = 32,
  64 printed by the script are aliased by the 2^{20}-point grid and must be ignored). [numerical]
* `code_A/check_S.py` (90 s, 2^{21}-point grid): for k = 3, M = 5 the three per-scale contributions 2T_i to B(χ_G,χ_G) are
  0.3074, 0.3180, 0.3191 versus the predicted main term (4/π)E[m_i1{S'_i=0}] = 0.3183 (the first scale also feels the interval
  ends); the periodisation identity holds to 5 digits. [numerical]
* `code_A/check_geom.py` (90 s): over 4000 random squares and diagonal layers (t sampled on a 2·10^5-point grid, independent of
  the closed formula), max (|C_+ΔC_−| − 4dt)/(4η) = 0.9999, so the crossing bound of §5 is attained and not exceeded; over
  2·10^5 random discs, min (w^a_min − w_max)/((a−1)R/4) = 3.96 ≥ 1 (term T3 of §5.1). [numerical]

## 8. Open sub-questions
* (W1) vs (W3) for N−1 < d < N (P2 links cubes to cubes and balls to balls only). Not studied.
* Examples for general N ≥ 2 and d ≤ N−1: E1, S, S′, R, R′ use N = 2, d = 1. For integer d ≤ N−1 one expects the same constructions with
  layers L × ℝ^{d−1}-pieces (products with unit cubes) and kernels acting in the first coordinate; for non-integer d ≤ N−1 one
  needs d-dimensional "layers" (e.g. a segment times a self-similar set). Not done.

## Post-audit fixes (applied by the coordinator, 2026-12-07 00:19 PT; from `audit_hostile_1.md`)
- **(a) §2, after Corollary P3 (l. 82).** Read "Consequence: every counterexample needs N ≥ 2 and d ≤ N−1." as: "Consequence: every
  counterexample to (W1)⇔(W2)_a or (W3)⇔(W4)_a needs N ≥ 2 and d ≤ N−1; every counterexample to any of the twelve implications needs N ≥ 2."
  (P2 does not link cubes with balls.)
- **(b) §8 (l. 513).** Read "(W1) vs (W3) for N−1 < d < N" as "(W1) vs (W3) for N−1 < d ≤ N".
- **Recommended (§0).** Cubes are axis-parallel throughout (as in `NOTE.md` §2); Example S′ fails for squares rotated by 45°, while E1 and S do
  not depend on this.

## Post-audit fixes (applied by the coordinator, 2026-12-07 00:26 PT; verbatim from `audit_hostile_2.md`)
- **R-1 (§6.2, Example R).** Replace "(W2)_a with A = 1" by "(W2)_a with A = a". The proof establishes |P_ε(aQ,Q)| = |P_ε(Q,aQ)| ≤ C_aμ₀(aQ),
  which is (W2)_a with A = a; with A = 1 the first half is false (explicit family in `audit_hostile_2.md` §4: |P_ε(aQ,Q)|/μ₀(Q) ≳ n/2).
- **R-2 (§6.2, case (γ)).** Add, for the finitely many blocks n < n₀(a) with ℓ < 4η_n/(a−1):
  |P_ε(aQ,Q)|_n| ≤ 4n₀(a)μ₀(Q∩U_n) + 2(‖g′‖+1)μ₀(aQ∩U_n) (Lemma 4.3(b) and (4.1)).
- **R-3 (§6.2 and §5.1).** Replace "Lemma 4.3 holds verbatim … since its proof only uses |Λ_ic_i| ≤ 1" by "Lemma 4.3(b),(c) hold verbatim
  (also with a [0,1]-weight on F in (c)); Lemma 4.3(a) is replaced by Lemma R2(iii)". (No proof uses 4.3(a) for the Λ-kernel.)
- **R-4 (optional, §6.2, Lemma R2(ii)).** Write |J| < 2^{−M(l*−1)−1} and "scale i acts only if (5/8)2^{−Mi} < |J|", or replace 33 by 37.
- **Lemma Q (§6.1).** The sentence "any example of this type has ratio O((log 1/η)^{1/4})" is a heuristic remark (optimality is proved only within
  the dyadic model). The growth constant recomputes as 7.73·10⁻⁴ n^{1/4} ≥ 7·10⁻⁴ n^{1/4}.
- **Cosmetic (§5, Example S′).** The diagonal lines are 3/(√2η₅) apart, not 3/η₅. S′ uses axis-parallel cubes (as `NOTE.md` §2 requires).

