# Constructor A — target `weak-boundedness` (N036 / P030-Q2)

Version 1 (2026-12-07). Notation and the precise statement are those of `NOTE.md` §2. Throughout, for bounded Borel sets E, F,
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
| — | the other 8 ordered pairs (W2↔W4, and every implication whose conclusion is (W1) or (W3)) | open; see §4–§5 |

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

## 4. Status of the remaining pairs (work in progress, see next version)
* (W2)⇔(W4)? Expected false both ways; candidate constructions in §4 of the next version.
* Implications with conclusion (W1) or (W3) need kernels with a non-trivial symmetric part (F2). Under study.

## 6. Numerics (evidence only)
See `code_A/` (to be added).
