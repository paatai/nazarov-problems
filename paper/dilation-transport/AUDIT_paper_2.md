# Paper audit 2 — `paper/dilation-transport/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited version: `main.tex` md5 6f24414e7b71a8e40f8cc98910e6951e,
`main.pdf` md5 a9f5bea754e6f686de9204cd40b48072 (15 pp.). Line numbers refer to `main.tex`.

Status of this file: in progress (saved incrementally).

---

## Part 1. Independent derivations of items 8–11 of `STATUS.md` (written before reading the paper's proofs)

For each item I read only the statement in `main.tex` (Corollary 7.2 at lines 502–509, Proposition 8.1 at 521–523,
Proposition 8.2 at 542–544, Corollary 8.3 at 577–579) and the primary sources ([BN] text `data/pdf/P051_bobkov.txt`). The
derivations below were written before I opened the paper's proofs (lines 510–512, 525–537, 546–568, 581–583). The comparison
with the paper's proofs is in Part 2.

### 1.8 Corollary 7.2 (product extension of Theorem 1.3) — own derivation

Setting: n ≥ 2, λ a log-concave probability measure on ℝ^{n−1} with a density; μ = eˣdx on K = (−∞,0), x₀ = log m,
C = [x₀,0), A = K∖B and T(x) = log((eˣ−m)/(1−m)) on (x₀,0) as in Theorem 1.3; μ̂ = μ⊗λ, Ĉ = C×ℝ^{n−1}, Â = A×ℝ^{n−1},
T̂(x,y) = (T(x),y).

1. *μ̂ is log-concave.* Since λ has a density, its affine supporting subspace is ℝ^{n−1}, so by Borell's theorem
   ([BN, Lemma 3.1] with κ = 0) λ has a log-concave density q, positive on an open convex set L. Then μ̂ has the log-concave
   density eˣ1_{x<0}q(y), and a measure with a log-concave density is log-concave (Prékopa–Leindler, or the converse half of
   [BN, Lemma 3.1]). (Equivalently: products of log-concave measures are log-concave.)
2. *Push-forward.* μ̂_Ĉ = μ̂(·∩Ĉ)/μ̂(Ĉ) = μ_C⊗λ (check on rectangles X×Y: μ((X∩C))λ(Y)/μ(C)). The point x₀ is μ_C-null, so
   T̂ is defined μ̂_Ĉ-a.e., and (T×id)_#(μ_C⊗λ) = (T_#μ_C)⊗λ = μ⊗λ = μ̂ (again on rectangles, then by uniqueness of
   measures agreeing on a π-system).
3. *Knothe map for every ordering.* Fix an ordering of the coordinates in which x occupies position k, preceded by the
   y-coordinates y_{i_1},…,y_{i_{k−1}} and followed by the others. The Knothe map from ρ = μ_C⊗λ to σ = μ⊗λ is built
   recursively: its j-th component is the increasing map pushing the conditional law of the j-th coordinate under ρ, given
   the previous coordinates, to the conditional law of the j-th coordinate under σ given the images of the previous
   coordinates. Under both ρ and σ the coordinate x is independent of y, and ρ, σ have the same y-marginal λ. Hence:
   for j < k the two conditional laws coincide (they are conditionals of λ given the same, unchanged, previous
   y-coordinates), they are atomless for a.e. value of the condition because λ has a density, and the increasing map from
   an atomless law to itself is the identity a.e.; for j = k the conditional laws are μ_C and μ (independence), and the
   increasing map is T; for j > k the conditional laws are the conditionals of λ given the same earlier y-coordinates (the
   x-value, T(x) for σ, is irrelevant by independence), so the component is again the identity. Thus the Knothe map is
   (x,y) ↦ (T(x),y) a.e., for every ordering. (Alternatively: T̂ is triangular with increasing diagonal entries for every
   ordering, and the increasing triangular map between two measures is unique a.e. when the source is absolutely
   continuous.)
4. *Brenier map.* Let Ψ(x) = ∫_{x₁}^{x} T(s)ds on (x₀,0) (x₁ ∈ (x₀,0) fixed). T is increasing, T(x) ~ log(m(x−x₀)/(1−m)) is
   integrable at x₀ and T(0−) = 0, so Ψ extends to a convex function ℝ → ℝ∪{+∞} (Ψ = +∞ on (−∞,x₀), Ψ = Ψ(0) on [0,∞)).
   Then ψ(x,y) = Ψ(x) + |y|²/2 is convex on ℝⁿ and ∇ψ(x,y) = (T(x),y) on (x₀,0)×ℝ^{n−1}, a set of full ρ-measure. Since ρ is
   absolutely continuous, McCann's theorem (Duke Math. J. 80 (1995), Main Theorem) says that a gradient of a convex function
   pushing ρ forward to σ is unique ρ-a.e.; so T̂ is the Brenier (Brenier–McCann) map. (Here both measures even have finite
   second moments, so Brenier's quadratic-cost theorem also applies.)
5. *Segments.* Ĉ ⊂ Â because C ⊂ A. For z = (x,y), x ∈ (x₀,0), the segment [z,T̂(z)] is the horizontal segment
   [T(x),x]×{y}, and Â∩[z,T̂(z)] = (A∩[T(x),x])×{y}; so mes(Â∩[z,T̂z]) = |A∩[T(x),x]| ≥ (1−δ)(x−T(x)) = (1−δ)|z−T̂z| by
   Theorem 1.3.
6. *Masses.* μ̂(Â) = μ(A)λ(ℝ^{n−1}) = μ(A) < μ(C)^δ = μ̂(Ĉ)^δ.

Observation (formal, minor): the supporting convex set of μ̂ is K̂ = K×L, and L ≠ ℝ^{n−1} is allowed (e.g. λ uniform on a
convex body). The framework of §7.1 (line 421) requires C ⊂ K̂, A ⊂ K̂ and T: C → K̂. With Ĉ = C×ℝ^{n−1} and Â = A×ℝ^{n−1}
literally, these inclusions fail when L ≠ ℝ^{n−1}; replacing ℝ^{n−1} by L (or intersecting with K̂) changes no measure and
no segment estimate (for y ∈ L the segment [T(x),x]×{y} lies in K̂). The statement of Corollary 7.2 itself is true as
written; only its use in §7.1/after the proof as an instance of (H_T) needs this.

*My verdict before reading the proof:* the statement is correct; derivation complete.

### 1.9 Proposition 8.1 (cylindrical sets) — own derivation

Setting: μ κ-concave on ℝⁿ with a density positive on the open convex set K and zero outside K; P a nonzero linear
functional; I = P(K); E ⊂ I Borel; A = K∩P⁻¹(E); δ ∈ (0,1); μ(A_δ) > 0 (A_δ computed in K). Let ν = μ∘P⁻¹.

1. *I is an open interval.* P(K) is convex (an interval) and open (a nonzero linear functional is an open map).
2. *ν is κ-concave.* Let X,Y ⊂ ℝ be Borel with ν(X)ν(Y) > 0 and t ∈ (0,1). By linearity
   P(tP⁻¹X + (1−t)P⁻¹Y) ⊂ tX + (1−t)Y. For every compact Q ⊂ tP⁻¹(X)+(1−t)P⁻¹(Y), P(Q) is a compact subset of
   tX+(1−t)Y, so ν_*(tX+(1−t)Y) ≥ ν(P(Q)) = μ(P⁻¹(P(Q))) ≥ μ(Q). By inner regularity of the finite Borel measure μ,
   μ_*(S) = sup{μ(Q): Q ⊂ S compact} for every S ⊂ ℝⁿ; hence
   ν_*(tX+(1−t)Y) ≥ μ_*(tP⁻¹X+(1−t)P⁻¹Y) ≥ M_κ(μ(P⁻¹X),μ(P⁻¹Y);t) = M_κ(ν(X),ν(Y);t).
   (Compact sets are needed because the image P(D) of a Borel set D need not be Borel.)
3. *ν has supporting interval I.* ν is absolutely continuous (P⁻¹ of a null set is null, by Fubini in coordinates with
   P = first coordinate), so it is not a point mass, and by Borell's description it has a supporting interval K′ with a
   positive density there. ν(ℝ∖I) = μ(ℝⁿ∖P⁻¹(I)) ≤ μ(ℝⁿ∖K) = 0, and every nonempty open interval J ⊂ I has
   ν(J) ≥ μ(K∩P⁻¹J) > 0 (K∩P⁻¹J is a nonempty open set and the density is positive on K). If some s ∈ I were not in K′,
   the interval K′ would lie on one side of s and miss a small open interval inside I, of positive ν-measure: impossible;
   so I ⊂ K′. If K′∖Ī ≠ ∅, it would be a nonempty open set of positive ν-measure outside I: impossible; so K′ ⊂ Ī and,
   being open, K′ ⊂ I. Thus K′ = I.
4. *A_δ ⊂ K∩P⁻¹(E_δ)*, with E_δ computed in I. Let x ∈ A_δ. Then x ∈ A, so P(x) ∈ E. Let s′ ∈ I, s′ > P(x). Pick u ∈ K
   with P(u) = s′ (possible as s′ ∈ P(K)); the segment [x,u] lies in K and P maps it affinely onto [P(x),s′]:
   P(x+r(u−x)) = P(x)+r(s′−P(x)). Since [x,u] ⊂ K, A∩[x,u] = {x+r(u−x): P(x)+r(s′−P(x)) ∈ E}, hence
   mes(A∩[x,u])/mes([x,u]) = |E∩[P(x),s′]|/(s′−P(x)). As x ∈ A_δ the left side is ≥ 1−δ. The same for s′ < P(x). So
   P(x) ∈ E and P(x) has the δ-property for all segments of I having P(x) as an endpoint; adding the two one-sided
   inequalities gives it for every segment of I containing P(x). Hence P(x) ∈ E_δ. (Only endpoint segments are lifted:
   a segment through x in a fixed direction may leave K before its image covers a given segment of I.) In fact equality
   A_δ = K∩P⁻¹(E_δ) holds (if P(u) = P(x), the segment [x,u] lies in P⁻¹(P(x)) ⊂ P⁻¹(E)), but only ⊂ is needed.
5. *Conclusion.* E_δ is Borel (Lemma 3.1(c) in I), so μ(A_δ) ≤ μ(P⁻¹(E_δ)) = ν(E_δ), and ν(E_δ) > 0. Theorem 1.2 for ν
   (κ-concave, supporting interval I) and E ⊂ I gives ν(E) ≥ φ(ν(E_δ)). Since μ(ℝⁿ∖K) = 0, μ(A) = μ(P⁻¹E) = ν(E), and φ
   is nondecreasing: μ(A) ≥ φ(ν(E_δ)) ≥ φ(μ(A_δ)).
   Remark: for n ≥ 2 and κ > 1/n there is no κ-concave μ with a density (Borell), so the statement is vacuous there.

*My verdict before reading the proof:* the statement is correct; derivation complete.

### 1.10 Proposition 8.2 (naive transfer fails) — own derivation

Setting: T: U → V an increasing C² diffeomorphism of open intervals, T″(x′) ≠ 0, δ ∈ (0,1).

1. *A_δ for the complement of an interval.* Let a < b in V, ℓ = b−a, A = V∖(a,b). For y ∈ V with y > b and every segment
   Δ = [s,s″] ⊂ V with s ≤ y ≤ s″: |(a,b)∩Δ| ≤ |(a,b)∩[s,y]| and |Δ| ≥ y−s; if s ≤ a the ratio is ≤ ℓ/(y−a); if a < s < b it
   is ≤ (b−s)/(y−s), which decreases in s, so ≤ ℓ/(y−a); if s ≥ b it is 0. The segment [a,y] attains ℓ/(y−a). So, for
   y > b: y ∈ A_δ ⟺ y−a ≥ ℓ/δ. Symmetrically, for y < a: y ∈ A_δ ⟺ b−y ≥ ℓ/δ (as long as the relevant points are in V).
2. *Case T″(x′) > 0.* By continuity choose r > 0 with [x′,x′+r] ⊂ U and T″ > 0 on [x′,x′+r]. Put h = δr, a = T(x′),
   b = T(x′+h), A = V∖(a,b), y = a+(b−a)/δ. Strict convexity of T on [x′,x′+r] makes the secant slope from x′ strictly
   increasing in the length, so (T(x′+δr)−T(x′))/(δr) < (T(x′+r)−T(x′))/r, i.e. y < T(x′+r); also y > b. So y ∈ V, y ∈ A,
   and y ∈ A_δ by step 1 (y−a = ℓ/δ). Let x = T⁻¹(y) ∈ (x′+h, x′+r). In U, T⁻¹(A) = U∖(x′,x′+h) and the segment [x′,x] ⊂ U
   contains x with |T⁻¹(A)∩[x′,x]| = x−x′−h < (1−δ)(x−x′), because δ(x−x′) < δr = h. So x ∈ T⁻¹(A_δ)∖(T⁻¹A)_δ.
3. *Case T″(x′) < 0.* T⁻(x) = −T(−x) is an increasing C² diffeomorphism −U → −V with (T⁻)″(−x′) = −T″(x′) > 0. Reflection
   x ↦ −x maps segments of V (resp. U) onto segments of −V (resp. −U) preserving lengths, so (−X)_δ = −(X_δ) and
   (T⁻)⁻¹(Z) = −T⁻¹(−Z). If A⁻ ⊂ −V is the set given by step 2 for T⁻, then A = −A⁻ is the complement in V of an open
   interval and (T⁻)⁻¹(A⁻_δ) = −T⁻¹(A_δ), ((T⁻)⁻¹A⁻)_δ = −(T⁻¹A)_δ, so the non-inclusion transfers to T. (Directly: for
   concave T the left-hand side of the gap fails, by the mirror computation.)
4. *Remark on the lead-in (line 540).* For affine increasing T the inclusion holds with equality (segments correspond and
   lengths scale by the same factor), and a C² map with T″ ≡ 0 is affine; so "fails for every other C² map" means: for every
   non-affine increasing C² diffeomorphism there is some A for which the inclusion fails. The map T of Lemma 2.3 is concave,
   so for it the failure occurs on the left of the removed interval.

*My verdict before reading the proof:* the statement is correct; the proof only needs strict convexity (or concavity) on a
small interval, no quantitative Taylor estimate.

### 1.11 Corollary 8.3 (reduction to [BN, Lemma 3.3]) — own derivation

Source facts used (checked in `data/pdf/P051_bobkov.txt`): [BN, §2, p. 58] B^δ = union of all segments Δ ⊂ K (degenerate
included, with the Dirac measure) with m_Δ(B) > δ; (2.1) K∖A_δ = (K∖A)^δ; (2.2) R^{(κ)}_δ; Theorem 2.1 (μ(B^δ) ≥ R(μ(B)));
p. 59: "The equivalence of Theorem 1.1 and 2.1 is obvious for κ ≤ 0 … Similarly, one can go in the opposite direction from
(2.3) to (1.5)." [BN, Lemma 3.3, p. 61]: if, for every δ ∈ (0,1) and every open B ⊂ (0,1), (3.5) μ(B^δ) ≥ R(μ(B)) holds for
an arbitrary κ-concave probability measure supported on (0,1), then it holds for every δ ∈ (0,1) and every Borel B ⊂ K for
every κ-concave probability measure μ on ℝⁿ supported on a convex set K. In its proof the one-dimensional case is applied to
κ-needles on subintervals (a,b) ⊂ K after an affine change of variables, with the enlargement computed in (a,b).

Derivation of the hypothesis of Lemma 3.3 from Theorem 1.2. Let ν be a κ-concave probability measure supported on (0,1)
(read: ν((0,1)) = 1), B ⊂ (0,1) open, δ ∈ (0,1), R = R^{(κ)}_δ.

1. *Point masses.* A Dirac mass is κ-concave for every κ (in the paper's definition the condition with ν(X)ν(Y) > 0 forces
   c ∈ X∩Y, hence c ∈ tX+(1−t)Y). If ν = δ_c with c ∈ B then c ∈ B^δ (degenerate segment), so ν(B^δ) = 1 ≥ R(1); if c ∉ B
   then ν(B) = 0 and R(0) = 0. Theorem 1.2 does not cover this case, so it must be treated separately.
2. *Otherwise* ν has a supporting interval K′ ⊂ (0,1) (an open interval of full measure with positive density). Put
   B′ = B∩K′ and A′ = K′∖B′; enlargements/cores in K′ are marked with a subscript. By (2.1) in K′,
   B′^δ_{K′} = K′∖A′_{δ,K′}. If ν(A′_{δ,K′}) = 0, then ν(B′^δ_{K′}) = 1 ≥ R(ν(B′)). If ν(A′_{δ,K′}) > 0, Theorem 1.2 gives
   ν(A′) ≥ φ(ν(A′_δ)); writing b = ν(B′), β = ν(B′^δ_{K′}) = 1−ν(A′_δ):
   κ > 0: (1−b)^κ ≥ δ(1−β)^κ + 1−δ > 1−δ, so b < 1−(1−δ)^{1/κ} (formula range of (2.2)) and
   1−β ≤ (((1−b)^κ−(1−δ))/δ)^{1/κ}, i.e. β ≥ R(b);
   κ < 0: raising to the power κ < 0 reverses inequalities: (1−b)^κ ≤ δ(1−β)^κ+1−δ, so (1−β)^κ ≥ ((1−b)^κ−(1−δ))/δ ≥ 1 > 0,
   and the power 1/κ < 0 gives 1−β ≤ (((1−b)^κ−(1−δ))/δ)^{1/κ}, i.e. β ≥ R(b);
   κ = 0: 1−b ≥ (1−β)^δ gives β ≥ 1−(1−b)^{1/δ} = R^{(0)}(b).
   This is the direction (1.5) ⟹ (2.3) of [BN, p. 59], applied in K′.
3. *From K′ to (0,1).* Every segment Δ ⊂ K′ is a segment of (0,1) and mes(B∩Δ) ≥ mes(B′∩Δ); so B′^δ_{K′} ⊂ B^δ_{(0,1)}. Since
   ν((0,1)∖K′) = 0, ν(B) = ν(B′), hence ν(B^δ) ≥ ν(B′^δ_{K′}) ≥ R(ν(B′)) = R(ν(B)). (Measurability: B^δ is the complement in
   (0,1) of ((0,1)∖B)_δ, Borel by Lemma 3.1(b),(c), whose proof uses only Lebesgue measure on the open interval.)
4. *Lemma 3.3 and back.* By Lemma 3.3, (2.3) holds for all κ-concave μ on ℝⁿ, Borel B ⊂ K and δ ∈ (0,1). The direction
   (2.3) ⟹ (1.5): if μ(A_δ) > 0 then μ(B^δ) = 1−μ(A_δ) < 1; for κ > 0 this forces b = μ(B) < 1−(1−δ)^{1/κ} (otherwise
   R(b) = 1), and inverting the formula (2.2) as in step 2 gives μ(A) ≥ φ(μ(A_δ)); for κ ≤ 0, R is a strictly increasing
   bijection of [0,1] and the inversion is direct. The cases δ ∈ {0,1} are trivial [BN, pp. 57–58]. So Theorem 1.1 holds
   in ℝⁿ with Theorem 1.2 (plus the trivial point-mass case) as the only one-dimensional input.

*My verdict before reading the proof:* the statement is correct; the reduction needs exactly the four points listed in
`STATUS.md` item 11 (point masses, K′ ⊂ (0,1), (1.5) ⟹ (2.3), monotonicity of the enlargement), plus (2.3) ⟹ (1.5) and the
trivial cases δ ∈ {0,1} at the end. Localization is not a transport step.

---
