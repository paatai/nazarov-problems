# Paper audit 2 — `paper/dilation-transport/`

Referee: paper auditor 2 (independent of paper auditor 1). Audited version: `main.tex` md5 6f24414e7b71a8e40f8cc98910e6951e,
`main.pdf` md5 a9f5bea754e6f686de9204cd40b48072 (15 pp.). Line numbers refer to `main.tex`.

Status of this file: complete. First round: **PASS WITH MINOR REVISIONS** (required changes R1–R3, optional O1–O5;
section "Verdict"). Re-review (round 1) of the revised version (`main.tex` md5 1cb4b446…): **PASS** (last section).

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

## Part 2. Comparison with the paper's proofs of items 8–11, and verdicts

### Item 8 — Corollary 7.2 (lines 502–512): **VALID** (one optional precision, O1)
The paper's proof follows the same route as mine: log-concave density eˣq(y)1_{x<0} [Bor75]; μ̂_Ĉ = μ_C⊗λ; the Knothe map
built recursively from conditional laws (independence of x and y under both measures, same λ-conditionals for the
y-coordinates), giving T on x and the identity on y for every ordering; T̂ = ∇Φ with Φ(x,y) = ∫_{x₁}^x T + |y|²/2 and the
Brenier–McCann uniqueness for the absolutely continuous source; the segment [T(x),x]×{y}; masses. Checked each step; all
correct. Two tacit points, both standard and harmless: (i) "q is the log-concave density of λ" uses Borell's theorem (a
log-concave measure with a density has a log-concave density); (ii) Φ is defined on (log m,0)×ℝ^{n−1} only, whereas
McCann's theorem is about convex functions on ℝⁿ; Φ extends (e.g. by +∞ for x < log m and by Φ(0,y) for x ≥ 0, since
T(0−) = 0 and T is integrable at log m) to a convex function on ℝⁿ with the same gradient on a set of full measure, so the
uniqueness applies. The formal point noted in 1.8 (Ĉ = C×ℝ^{n−1} and Â = A×ℝ^{n−1} are not subsets of the supporting set
K×L of μ̂ when the density of λ is not positive everywhere, while (H_T) at line 421 is defined for C, A ⊂ K) does not affect
the corollary as stated, but it does affect its use as an instance of (H_T) at lines 429 and 514 and in Problem 9.2; see O1.

### Item 9 — Proposition 8.1 (lines 521–537): **VALID**
Same argument as mine. Step 1 lifts only segments with endpoint P(x) (choose x″ ∈ K with P(x″) = s′; [x,x″] ⊂ K) and then
splits a general segment of I at s — this is the correct "endpoint form" (a segment through x in a fixed direction may leave
K). Step 2: absolute continuity, ν(ℝ∖I) = 0, positivity on open subintervals of I, and κ-concavity of μ∘P⁻¹ via compact
subsets Z of tP⁻¹(X)+(1−t)P⁻¹(Y) (P(Z) compact, μ₁(P(Z)) ≥ μ(Z), inner measure = sup over compact subsets) — correct. The
identification "its supporting interval is I" is left to the reader ("by the properties of μ₁ just shown"); the two-line
argument is in 1.9, step 3 (I ⊂ K′ because K′ cannot miss a subinterval of I of positive mass; K′ ⊂ I because ν(ℝ∖I) = 0
and the density is positive on K′). Acceptable as written. Step 3: measurability of A_δ via [BN, p. 57]; E_δ is Borel by
Lemma 3.1 applied in I (not said, but immediate); μ(A) = μ₁(E) because μ(ℝⁿ∖K) = 0. Correct.

### Item 10 — Proposition 8.2 (lines 542–568): **VALID** (one optional precision, O2)
The paper treats T″(x′) < 0 directly, with the criterion for points to the left of the removed interval, and reflects for
T″(x′) > 0 — the mirror image of my proof (I did the convex case on the right and reflected), consistent with my computation
that for concave T the failure is on the left. I checked every line:
- Criterion (line 547): the three cases z ≤ y₁, y₁ < z ≤ y₂ (ratio (y₁−w)/(z−w), nonincreasing in w and z, so ≥ (y₁−x)/(y₂−x)),
  z > y₂ (ratio 1−(y₂−y₁)/(z−w) ≥ (y₁−x)/(y₂−x)); attained at [x,y₂]. Correct, both directions.
- Taylor: T(x′+h)−T(x′) = a₁h − ½a₂h² + r(h) with r(h) = ½(T″(ξ)−T″(x′))h², |r(h)| ≤ ω(L)h². Correct.
- With θ = a₂δ/(4a₁), α = (1−δ)(1−θL): x′ ∉ A′_δ since α < 1−δ; N−(1−δ)D = a₁L(α−(1−δ)) + ½a₂L²((1−δ)−α²) + r(αL) − (1−δ)r(L)
  (I re-expanded it), α−(1−δ) = −(1−δ)θL, (1−δ)−α² ≥ δ(1−δ), |r(αL)|+(1−δ)|r(L)| ≤ 2ω(L)L², and
  −a₁(1−δ)θ + ½a₂δ(1−δ) = ¼a₂δ(1−δ); so N−(1−δ)D ≥ L²(¼a₂δ(1−δ) − 2ω(L)) > 0 by the choice ω(L) < a₂δ(1−δ)/8. Correct.
- Reflection: (T⁻)⁻¹(z) = −T⁻¹(−z), (−X)_δ = −(X_δ); both identities at line 567 check out, and −A⁻ is again the complement
  of an open interval. Correct.
- O2: ω(L) at line 549 is defined as a supremum over |s| ≤ L, which uses T″ at x′+s for s < 0, i.e. at points that need
  not lie in U when only [x′,x′+L] ⊂ U is required (line 553). Only 0 ≤ s ≤ L is used.
My proof (strict convexity of T on a short interval; no Taylor estimate) is shorter; the paper's quantitative version is
also correct.

### Item 11 — Corollary 8.3 (lines 570–585): **VALID**
The written proof contains exactly the points of my derivation: Lemma 3.3 of [BN] reduces to K = (0,1), open B and
κ-concave ν concentrated on (0,1); point masses (x ∈ B ⊂ B^δ, or ν(B) = 0); the supporting interval K′ ⊂ (0,1); Theorem 1.2
on K′ and the direction (1.5) ⟹ (2.3) of [BN, p. 59] (I re-derived it for κ > 0, κ = 0, κ < 0 in 1.11, including the range
condition b < 1−(1−δ)^{1/κ} for κ > 0); the case ν(A′_δ) = 0; B′^δ (in K′) ⊂ B^δ (in (0,1)); ν(B′) = ν(B). The way back from
(8.1) in ℝⁿ to (1.4) is the equivalence stated before the corollary (lines 571–576, [BN, p. 59]); the trivial cases
δ ∈ {0,1} are covered by line 67 ([BN, pp. 57–58]). The citations check against the source: B^δ on p. 58, (2.1), (2.2)
and the properties of R (p. 58), Theorem 2.1 (pp. 58–59), the equivalence (p. 59), Lemma 3.3 (p. 61, statement quoted in
1.11). The remark after the proof (line 585) correctly says that the reduction rests on the Lovász–Simonovits lemma and is
not a transport argument.

---

## Part 3. The verified core, line by line

### Theorem 1.2 and its lemmas (lines 105–110, 130–394): correct as written
- Lemma 2.1 (138–153): φ′ = δ(φ/u)^{1−κ} and φ/u = (δ+(1−δ)u^{−κ})^{1/κ} re-derived; monotonicity of φ/u in both cases
  0<κ<1 and κ<0; continuity at 0 via the definition of φ(0); (b) superadditivity from χ(u) ≤ (u/U)χ(U). Correct.
- Lemma 2.2 (162–179): S′ = −p_κ; (b) from S^κ affine; (c) from (b) with η = 0, t = δ; (d) the ratio (z−a)/(z−y)
  increases in z and y, infimum (x−a)/x (not attained, which is fine for "≥ 1−δ for all y"), A_δ = [a/δ,c_κ). Agrees with
  [BN, (6.1), p. 71] and [BN, p. 72] ("A_δ = (a,c)_δ = [a/δ,c)").
- Lemma 2.3 (190–212): π-system of half-lines (x,β) plus total mass; (b) uses (1.2) only for (a,β),(b,β); (c) w > 0 by the
  supporting-line inequality; (d) agreement on compact subintervals. Correct. The comparison with [BN, proof of Lemma 6.1]
  (line 214: T(0+) = 0, T(δξ) ≥ δT(ξ), (6.2)) matches the source (p. 72, (6.2)–(6.3)).
- Lemma 2.4 (218–232): (μ_J)_*(S) ≥ μ_*(S∩J)/μ(J) and homogeneity of M_κ. Correct.
- Lemma 3.1 (241–255): (b) the endpoint case with Δ_j = [min{x_j,y},z]; (c) lower density ≥ 1−δ on Ã and the density theorem.
  Correct.
- Lemma 3.2, Lemma 3.3 (261–285): correct; the translation of [BN, Lemma 4.2] (line 273: u − ψ(u) = χ(u)) checked against
  the source (p. 63: closed F, components I_j of (0,1)∖F_δ, ψ(u) = φ(1−u) − (1−u)).
- Lemma 4.1 (289–309): f = 1/w is positive, bounded by 1/w(ξ₀), nondecreasing, right-continuous on [η,ξ₀]; f(ξ) =
  f(η)+σ((η,ξ]); Tonelli gives (4.2); hypothesis (4.1) at η and at every ζ (no atoms, so (ζ,ξ₀) vs [ζ,ξ₀) is immaterial);
  (4.2) for X = (η,ξ₀) closes the estimate; monotone convergence as η ↓ 0. Correct.
- Lemma 4.3 (317–323): correct (if ∫_I ρ = ∞ the claim is trivial; in the application ρ = p_κ ≤ 1).
- Proposition 4.4 (327–347): W(E∩(η,ξ₀)) = |B′∩(T(η),x₀)| by Lemma 2.3(d); Lemma 4.1; bathtub with ℓ = δξ₀ < c_κ; Lemma 2.2(c);
  reflection for the symmetric part (−B′ satisfies (4.3) at −x₀ for μ̌); equality case for ν_κ. Correct.
- Proposition 5.1 (355–374): s(1−v) − u = v(1−u−v) > 0; F(z) = u/s, G(z) = v/s; μ_R((b,β)) = v/(v/s) = s and
  μ_L((α,a)) = s; Proposition 4.4 for μ_R at x₀ = b and its symmetric part for μ_L at x₀ = a; the two bounds add to
  (u/s+v/s)(1−φ(s)) = χ(μ((a,b))). Correct.
- §6 (386–394): the three gap types exhaust the possibilities (Lemma 3.2: no gap is K); Lemma 3.3 concludes. Correct.

### Theorem 1.3 and the scope remark (lines 118–124, 418–498): correct as written
- Step 1: μ_C((x₀,x)) = (eˣ−m)/(1−m) = e^{T(x)}; T(x) < x ⟺ eˣ < 1.
- Step 2: for T(x) < x₀, e^{T(x)} = me^{−y} gives x = x₀ + log(1+(1−m)e^{−y}) and x−T(x) = h(y); B∩[T(x),x] =
  x₀−(B′∩(0,y]). Correct.
- Step 3: μ(B) = m∫_{B′}e^{−z}dz.
- Step 4: h′ = (1+(1−m)e^{−y})^{−1} ∈ (0,1); g strictly decreasing with g(0) = δlog(2−m) > 0; r_j ∈ (0,δτ); disjointness;
  N(c_j) = δh(c_j). Correct.
- Step 5: the three cases, using that h is increasing and 1-Lipschitz. Correct.
- Step 6: r_je^{−c_j} ≥ δe^{−τ}∫_{c_{j−1}}^{c_j}h′e^{−z}; I = ∫M′e^{−z} = ∫Me^{−z} (boundary terms vanish since 0 ≤ M(z) ≤ z);
  M = δz + D; log(1+(1−m)v) ≥ v/2 − v²/8 ≥ 3v/8 ≥ 3/(8e) for v ∈ [e^{−1},1]; ∫₀¹ze^{−z} = 1−2/e. Correct.
- Step 7: 1−(1−m)^δ ≤ δm + 2δ(1−δ)m² (Lagrange remainder, (1−θ)^{δ−2} ≤ 2^{2−δ} ≤ 4); 2δ(1−δ)m ≤ ε_δ/4;
  e^{−τ} ≥ 1−τ = (δ+ε_δ/2)/(δ+ε_δ); the chain of inequalities at lines 483–485, with strictness from ε_δ/2 > ε_δ/4. Correct.
- §7.3(a) (494): μ(A_δ) < μ(C) by Theorem 1.2 and strict monotonicity of φ_{0,δ}; |A∩[x₀−y₀,x]| = x−x₀ and
  x−x₀ < (1−δ)(x−x₀+y₀) ⟺ x−x₀ < (1−δ)y₀/δ. Correct (this is `STATUS.md` item 7: VALID).
- Remark 7.1 numbers: recomputed independently (mpmath, 30 digits): ε_{1/2} = 0.0182266640, m = 0.0091133320,
  τ = 0.0175856100, μ(C)^δ = 0.9954329048, proof lower bound 7.33496·10⁻⁵; μ(A) = 0.9943436 and the m = 0.3 values match
  `code/p7_check_output.txt` (`STATUS.md` item 6: VALID as numbers). See O4 for the wording "illustrate a proved statement".

## Part 4. Every other proof and claim (items 1–7 of `STATUS.md`, remarks)

The other referee derives items 1–7; I checked them as written.
- Item 1, Remark 4.2(b) (line 314): w is nondecreasing; for η < 1, (1−η)/10 + 1/20 < ½((1−η)/10 + 1) ⟺ 1−η < 9; for
  1 ≤ η < 21/20, 1/20 < 19/40; |E| = 21/20 > 1. VALID.
- Item 2, Remark 5.2(b) (line 379): the two-sided model gives mass u/s = F(z) to (−c_κ,0), so 0 ↦ z; restrictions are the
  monotone maps ν_κ → μ_R and ν̌_κ → μ_L, the latter equal to ξ ↦ −Ť_L(−ξ) (increasing; pushes ν̌_κ to μ_L). VALID.
- Item 3, Remark 5.2(c) (line 381): F(z′)φ(u/F(z′)) = M_κ(u,F(z′);δ); M_κ(·,·;δ) is concave and 1-homogeneous on [0,∞)² for
  κ ≤ 1 (power mean of order ≤ 1; for κ < 0 with the convention M = 0 on the axes), hence superadditive, so the bound is
  ≥ 1−M_κ(s,1;δ) = χ(μ(J)). VALID.
- Item 4, sentence after §6 (line 396): only Ã ≠ ∅ is used in Lemmas 3.2–3.3 and Propositions 4.4–5.1; φ(0) = (1−δ)^{1/κ} for
  κ > 0. VALID.
- Item 5, Remark 6.2 (lines 402–411): the extension needs F, G homeomorphisms (true when the density is positive a.e.), the
  first inequality of (6.1) for Lemma 2.3(b), the second via reflection, and the tails G/G(z), F/F(z) of μ_R, μ_L; all
  hold. Example: c = (1+(1−cos5)/50)^{−1} ≈ 0.98588 ≥ 10/11; |p′| ≤ c/2; p² ≥ 0.81c² ≥ (81/110)c; (log G)″ =
  −(p′G+p²)/G² ≤ (|p′|−p²)/G² < 0 (using G ≤ 1), similarly for F; at 3π/10 ≈ 0.942: p = 0.9c, p′ = 0, p″ = 2.5c, so
  (log p)″ > 0; p increases on (0,π/10), decreases on (π/10,3π/10), increases on (3π/10,1): not unimodal. VALID. Wording
  issue at line 403 ("common endpoint at infinity"): see R3.
- Item 6: see Part 3 (VALID as numbers).
- Item 7: see Part 3 (VALID).
- Remark 6.3 (line 415): the equivalence "T concave ⟺ first inequality of (6.1)" holds (the converse direction: concavity
  of T gives S(tξ+(1−t)η) = M_κ(G(a),G(b);t) ≤ G(ta+(1−t)b)). Correct.
- §7.1 (lines 421–429): if C ⊂ A_δ then (H_T) holds (the segment [x,T(x)] lies in K and contains x). Correct.
- §7.3(b) (line 496): "the segments [y,x₀] anchored at an endpoint x₀ of a gap … which are not transport segments of the
  plan T: μ_Ã → μ" — for a gap (a,b) the plan sends a and b to one point z*; when z* lies in the gap, [a,z*] and [z*,b] are
  transport segments and are among the anchored segments used. "In general not" is accurate; see O3.
- Lead-in of §8.2 (line 540): the inclusion for affine T holds with equality; a C² map with T″ ≡ 0 is affine. Correct.
- Remark 8.4 (line 588): Klartag's Theorem 1.2 is stated for weighted Riemannian manifolds (smooth positive density) and
  functions with ∫|f|d(x₀,x)dμ < ∞, as the paper says; ν_{−1} has no first moment. Correct; the route is explicitly not
  claimed.
- Problems 9.1–9.3 (lines 593–603): stated as open; the deduction in Problem 9.1 ("by Theorem 1.3, such a proof must use …")
  is right, because a proof that used only (H_T) for C = Ã would apply verbatim to the pairs (A,C) of Theorem 1.3.

## Part 5. Wording versus status

- Theorem 1.2: novelty hedged ("As far as we can tell, this proof is new", line 114); the sense of "transport" is defined in
  §1.4 (MT) with both disclaimers (not a single global plan; in dimension one a transport is a change of variables), and
  repeated in the abstract, line 100 and Remark 6.3. Credits to [BN] are explicit: the reduction is [BN, Lemma 4.2], the
  monotone map, its concavity and the half-line bound are [BN, Lemma 6.1 and its proof], the integration by parts is that of
  [NSV, Appendix] and [BN, (4.6)–(4.7)] (lines 112–114, 214, 273, 312, 350). Good.
- Theorem 1.3: hedged ("As far as we can tell", line 126), with the scope stated right after the theorem (line 126) and in
  §7.3 (C ⊄ A_δ; only arguments using (H_T) alone are excluded). Good. However, the abstract (line 35), line 93 and line 494
  say that the information "does not imply the sharp inequality" / "(H_T) … do[es] not imply (1.4)", and the abstract says
  the constructed sets "violate the inequality". Read literally, that is a counterexample to Theorem 1.1, which holds for
  every set. What is proved is that (H_T) and log-concavity do not imply μ(A) ≥ φ_{0,δ}(μ(C)), that is, (1.4) with μ(A_δ)
  replaced by the mass of the source set C of the plan (§7.1, lines 425–427, states it correctly). See R2.
- n ≥ 2: Corollary 8.3 is labelled [BN, Theorem 1.1]; line 128 and line 585 say that localization is not transport and that
  Corollary 8.3 is not a transport proof in ℝⁿ; Remark 8.4 explicitly does not claim the needle route. Good.
- Hostile-only results (Corollary 7.2, Propositions 8.1–8.2): the paper calls them "complete but elementary" (line 128) and
  carries no verification labels; no paper under `paper/` labels verification status in the text (searched), and
  `STATUS.md` labels them correctly. With this audit, items 8–11 now have an independent derivation (Part 1), all VALID.
- Open problems: §9 and line 100 state them as open; line 514 says the extension of Theorem 1.3 to κ ≠ 0 and to convex
  bodies was not attempted. Good.

## Part 6. Citations and quotations

Checked against the source texts (BN: `data/pdf/P051_bobkov.txt`; NSV: `data/src/P020/main.tex`, `data/pdf/P020_arxiv.txt`;
Bob03, Bob07, Fra, Kla, Tsu, McC: PDFs/text extractions in /tmp, outside the repository).
- [BN] quote (lines 73–77): verbatim, both paragraphs, §1, p. 56 (source lines 92–105, between the page headers 56 and
  57). Reference numbers [1], [2], [5], [12], [15] = Bob03, Bob07, Bou, Kno, NSV (BN reference list, p. 77). (1.2), (1.3),
  (1.5), (1.6) identified correctly (line 78).
- [BN] locations: definition and example p. 54; (1.4) and "1/n-concave" p. 55; Theorem 1.1 p. 55; closed/degenerate segments,
  endpoint remark, measurability p. 57; δ ∈ {0,1} pp. 57–58; B^δ, (2.1), (2.2), Theorem 2.1 p. 58; equivalence p. 59;
  Borell's description and Lemma 3.1 p. 59; Lemmas 3.2–3.3 pp. 60–61; Proposition 4.1 and Lemma 4.2 p. 63; (4.6)–(4.7)
  p. 64 (generalization p. 65); surgery (exceptional case) pp. 65–66; §5 rearrangement, Lemma 5.3; (6.1) p. 71; A_δ =
  [a/δ,c) p. 72; Lemma 6.1, (6.2), (6.3) p. 72. All as cited.
- [Bob03] Remark 2.3, p. 156 (journal pp. 151–175): the quoted sentence is verbatim and is preceded by the NSV lemma and
  Guédon's inequality (2.10), as line 80 says. Remark 2.2 (Brenier map) and Theorem 2.1 as cited.
- [Bob07] (vol. 12, paper no. 39, pp. 1072–1100): Theorem 4.1 = (1.3) of the paper (0 ≤ c ≤ 1−δ, t = δ/(1−c)); the quote
  verbatim on p. 1080; the tensorization remark for convex F on p. 1080; (4.4)–(4.7) on p. 1081 with B(t) = {x ∈ A:
  T_t(x) ∈ G}; "with y = T(x)" on p. 1082.
- [NSV]: arXiv title as in the bibliography; the quote is verbatim on p. 4 of the arXiv PDF, in §1 (§1 = pp. 1–7); the
  Remark on endpoint segments and the Claim (with the inclusion proved by endpoint lifting) in §1; the log-concave remark on
  p. 7 (in §1); the Appendix (regular intervals, at most one exceptional interval, surgery, decreasing rearrangement,
  comparison with an exponential) as described on line 69. Minor nuance, no change needed: NSV only say that monotonicity
  "is enough to ensure the desired estimate" for regular intervals; the integration by parts is written out in [BN,
  (4.6)–(4.7)].
- [Fra]: Theorem 1 (equivalent form, s-concave); "Bobkov and Nazarov [BN] simultaneously and independently proved Theorem 1"
  is in the source; §4: the NSV argument "extends directly to the case s ≤ 1", and for s ≤ 1/2 the shorter proof "only
  use[s] the monotonicity of the density" of an s-affine ν — line 69 is accurate.
- [Kla, Theorem 1.2], [Tsu, §1 and Remark 4.2] ("the decreasing rearrangement used in [25] and [6]"), [McC] (Main Theorem:
  source vanishing on (d−1)-dimensional sets; ∇ψ unique a.e.) as cited. [McC] bibliographic data confirmed from the scan
  header (Duke Math. J. 80, no. 2, November 1995); [Bre] data agree with [Bob03]'s reference list.
- Bibliographic data of [Bor74], [Bor75], [Bou], [FG], [Kno], [LS], [NSV] agree with [BN]'s reference list.

## Part 7. Build, metadata, code

- Three `pdflatex` passes on a scratch copy (`/tmp/audit2_build`): exit 0; no LaTeX warnings, no undefined references, no
  over-/underfull boxes; **but one pdfTeX warning in every pass**:
  `pdfTeX warning (ext4): destination with the same identifier (name{equation.7.1}) has been already used, duplicate
  ignored` (at the shipout of page 10). Cause: line 422 `\begin{equation}\label{eq:HT}\tag{H$_T$}` steps the equation
  counter with hyperref and creates the anchor `equation.7.1`; amsmath then undoes the step for the tag, so (7.1) =
  \eqref{eq:Ncond} (line 443) creates `equation.7.1` again and its anchor is dropped (the in-PDF link for "(7.1)" points to
  the (H_T) display). `STATUS.md` says "no warnings". Fix tested (R1): `equation*` at lines 422 and 424 — after three passes
  the log has no warning of any kind, and `pdftotext` output is identical to the committed PDF.
- Committed PDF is current: the rebuilt PDF has the same size (428621 bytes), differs in 70 bytes (timestamps/ID only), and
  `pdftotext -layout` output is identical.
- `pdfinfo`: Author "Curated by Paata Ivanisvili", Creator and Producer empty, 15 pages, title as stated. Source:
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, `pdfauthor={Curated by Paata Ivanisvili}`, `pdfcreator={}`,
  `pdfproducer={}`; the rendered title block and running heads show "Curated by Paata Ivanisvili".
- Acknowledgments (lines 605–606): one line, identical to the standard closing line used in 33 other papers under `paper/`;
  no other company, laboratory or product name occurs in `main.tex` (searched).
- Code spot check: `code/p7_check.py` rerun on one core (`taskset -c 0`, 29 s); output byte-identical to
  `code/p7_check_output.txt`.

---

## Verdict: **PASS WITH MINOR REVISIONS**

### Per-item verdicts (`STATUS.md`, statements beyond the verified list)

| Item | Statement | Verdict |
|---|---|---|
| 8 | Corollary 7.2 (product extension of Theorem 1.3; Knothe and Brenier plans) | VALID (optional O1, O5) |
| 9 | Proposition 8.1 (sets P⁻¹(E) in ℝⁿ via Theorem 1.2 for μ∘P⁻¹) | VALID |
| 10 | Proposition 8.2 (only affine increasing C² maps preserve the δ-property) | VALID (optional O2) |
| 11 | Corollary 8.3 (details of the reduction to [BN, Lemma 3.3]) | VALID |
| 1–7 | Remarks 4.2(b), 5.2(b)(c), sentence after §6, Remark 6.2, Remark 7.1, §7.3(a) (checked as written) | VALID (item 6 as numbers; optional O4) |

Verified core: Theorem 1.2 with Lemmas 2.1–4.3, Propositions 4.4 and 5.1 and §6, and Theorem 1.3 with Steps 1–7 and §7.3(a),
are correct as written (Part 3). Citations and quotations check against the sources (Part 6). The committed PDF is current,
the metadata and author line are as required, the acknowledgment is the standard closing line, and `code/p7_check.py`
reproduces its output (Part 7).

### Required changes (minor; no statement or proof changes)

**R1 (build warning).** In `main.tex`, line 422, replace `\begin{equation}\label{eq:HT}\tag{H$_T$}` by
`\begin{equation*}\label{eq:HT}\tag{H$_T$}`, and line 424, replace `\end{equation}` by `\end{equation*}`. Reason: the current
build gives, in every pdflatex pass, `pdfTeX warning (ext4): destination with the same identifier (name{equation.7.1}) has
been already used, duplicate ignored`, and the link of "(7.1)" points to the (H_T) display. Tested on a scratch copy: after
three passes the log has no warning of any kind, (H_T) gets its own anchor (`AMS.1`), (7.1) keeps `equation.7.1`, and the
`pdftotext` output is identical to the committed PDF. Then rebuild (three passes, auxiliary files removed), replace
`main.pdf` and update the md5 sums in `STATUS.md` line 28; the claim "no warnings" in `STATUS.md` line 24 is false for the
audited version and becomes true after R1.

**R2 (what Theorem 1.3 shows).** For the sets of Theorem 1.3, (1.4) itself holds (Theorem 1.1, and §7.3(a)); what fails is
μ(A) ≥ φ_{0,δ}(μ(C)), i.e. (1.4) with μ(A_δ) replaced by μ(C), as Theorem 1.3 and §7.1 (lines 425–427) state correctly.
Three sentences say more than this and, read literally, contradict Theorem 1.1:
- (a) Line 35 (abstract), last sentence: replace "does not imply the sharp inequality: for the exponential measure on a
  half-line and every $\delta\in(0,1)$ we construct sets that satisfy this information and violate the inequality." by
  "does not imply the sharp inequality with $\mu(A_\delta)$ replaced by the measure of the source set $C$ of the plan, which
  is the form these arguments would need: for the exponential measure on a half-line and every $\delta\in(0,1)$ we construct
  sets $A\supset C$ and plans that satisfy this information, while $\mu(A)<\mu(C)^\delta$."
- (b) Line 93: replace "and show that it does not imply \eqref{eq:main}." by "and show that it does not imply the inequality
  $\mu(A)\ge\varphi_{\kappa,\delta}(\mu(C))$, which is what this argument would need in order to give \eqref{eq:main}."
- (c) Line 494 (§7.3(a)), sentence right after "Thus Theorem~\ref{thm:P7} does not contradict \eqref{eq:main}.": replace
  "It shows that \eqref{eq:HT} and log-concavity do not imply \eqref{eq:main}, and so" by "It shows that \eqref{eq:HT} and
  log-concavity do not imply $\mu(A)\ge\varphi_{0,\delta}(\mu(C))$, and so".

The sentence on line 126 ("no way of combining the times $t$ … can give (1.4) for κ = 0 from the information it uses") and
line 514 are correct as they stand (the argument would reach (1.4) only through a bound in terms of μ(C)).

**R3 (Remark 6.2, line 403).** Replace "for pairs of half-lines with a common endpoint at infinity, that is, through the
inequalities" by "for pairs of intervals $(x,\beta),(y,\beta)$ or $(\alpha,x),(\alpha,y)$ that share an endpoint of
$K=(\alpha,\beta)$, that is, through the inequalities". Reason: the remark is stated for a general open interval K, and its own
example has K = (0,1), where these sets are bounded intervals with a common finite endpoint; "half-lines with a common
endpoint at infinity" is correct only for K = ℝ. The display (6.1) and the rest of the remark are correct.

### Optional improvements

- **O1 (Corollary 7.2, lines 503, 505, 511).** (H_T) at line 421 is defined for C ⊂ K, A ⊂ K and T: C → K, with K the
  supporting convex set of the measure. If the density q of λ is not positive on all of ℝ^{n−1}, then Ĉ = C×ℝ^{n−1} and
  Â = A×ℝ^{n−1} are not subsets of the supporting set of μ̂. Let L be the interior of {q > 0} (open, convex, of full
  λ-measure) and use Ĉ = C×L, Â = A×L and T̂ on (log m,0)×L (also in the display at line 505). Nothing else changes, and the
  corollary is then literally an instance of (H_T), as used at lines 429 and 514 and in Problem 9.2.
- **O2 (Proposition 8.2, line 549).** Define ω(L) with `\sup_{0\le s\le L}` instead of `\sup_{|s|\le L}`: only 0 ≤ s ≤ L is
  used, and for s < 0 the point x′+s need not lie in U, since line 553 only requires [x′,x′+L] ⊂ U.
- **O3 (§7.3(b), line 496).** "which are not transport segments of the plan" → "which in general are not transport segments
  of the plan": when the point z* to which the plan sends both endpoints of a gap lies in the gap, the segments from the
  endpoints to z* are transport segments and are among the anchored segments used.
- **O4 (Remark 7.1, line 490).** The last sentence says the numbers "illustrate a proved statement". This is true for the
  parameters of Theorem 1.3. For m = 0.3, τ = 0.002, Steps 2–6 still apply (they use only 0 < m ≤ 1/2 and τ > 0), but the
  comparison of Step 7 needs 2δ(1−δ)m ≤ ε_δ/4 and gives nothing here (m e^{−τ}(δ+ε_δ) − (1−(1−m)^δ) ≈ −0.008), so
  μ(A) < μ(C)^δ for these parameters is a numerical observation. Suggested ending: "The numbers for the parameters of
  Theorem~\ref{thm:P7} illustrate a proved statement; for $m=0.3$ the properties of Steps 2--6 still hold, and the
  inequality $\mu(A)<\mu(C)^\delta$ is a numerical observation. None of these numbers is used in the proof."
- **O5 (proof of Corollary 7.2, line 511).** Two standard points are left tacit: λ has a log-concave density q by Borell's
  theorem [Bor75]; and the uniqueness theorem of McCann is stated for convex functions on ℝⁿ, while Φ is defined on
  (log m,0)×ℝ^{n−1}; Φ extends to a convex function on ℝⁿ (value +∞ for x < log m, the integral formula on [log m,0], and
  Φ(0,y) for x > 0, since T is integrable at log m and T(0−) = 0) with the same gradient on (log m,0)×ℝ^{n−1}. One clause
  each would make the proof self-contained.

### Notes for the coordinator (not changes to the paper)

- `STATUS.md` line 24 ("no warnings") is not true for the audited build; see R1.
- Items 8–11 now have an independent derivation written before reading the paper's proofs (Part 1), all VALID, as
  assigned in `STATUS.md` line 157 (items 1–7 are assigned to the other referee; I checked them as written, Part 4).
- No file other than this report was written in the repository; scratch work is in `/tmp` (`audit2_build`, `audit2_p7`,
  `audit2_src`).

---

## Re-review (round 1)

Re-reviewed version: `main.tex` md5 1cb4b446291fb7ff155a27298c0f71fb, `main.pdf` md5 2fae769811e112e16974f1b6c09cbb2c
(15 pp.), with `REVISIONS.md` and the updated `STATUS.md`. I compared it with the audited version (md5 6f24414e…, taken from
the commit history) by a line and word diff. Exactly 24 lines changed (35, 93, 98, 100, 112, 114, 312, 399, 403, 407, 415,
422, 424, 490, 494, 496, 498, 503, 505, 511, 549, 594, 614, 638), the line count is 642 in both versions, and these are
exactly the lines listed in `REVISIONS.md`; nothing else changed. In `code/`, only the docstring of `p7_check.py` changed.

### Corollary 7.2 (changed statement, ll. 503, 505, 511): **VALID**
I re-derived the new statement and proof step by step.
1. *Ω.* By [BN, Lemma 3.1] (p. 59; κ = 0 in dimension n−1), an absolutely continuous log-concave λ is concentrated on an
   open convex set Ω ⊂ ℝ^{n−1} and has there a positive density q with q(tx+(1−t)y) ≥ q(x)^t q(y)^{1−t}, i.e. q is
   log-concave. (I checked this against the source: "concentrated on an open convex set K in ℝⁿ and has there a positive
   density p" satisfying (3.1), and "the log-concavity of the measure amounts to the log-concavity of its density".) The
   definite article is justified. If Ω₁ and Ω₂ both qualify, a point of Ω₁ outside cl Ω₂ has a ball in Ω₁ disjoint from
   Ω₂, and this ball has positive λ-measure, which is impossible. So Ω₁ ⊂ cl Ω₂, hence Ω₁ ⊂ int cl Ω₂ = Ω₂, and
   symmetrically.
2. *Log-concavity and supporting set.* μ̂ is concentrated on the open convex set K×Ω, and has there the positive density
   eˣq(y), whose logarithm x + log q(y) is concave. The converse half of [BN, Lemma 3.1] (κ = 0, dimension n) gives
   log-concavity. By the uniqueness in step 1, K×Ω is the supporting convex set, in the sense of [BN] that Theorem 1.1 and
   l. 421 use.
3. *Push-forward.* μ̂(Ĉ) = μ(C)λ(Ω) = μ(C) > 0. Since λ(Ω) = 1, the measures μ̂_Ĉ and μ_C⊗λ agree on products, so they are
   equal. T̂ is defined on (log m,0)×Ω, which has full μ̂_Ĉ-measure, and it maps into K×Ω. Finally
   T̂_#(μ_C⊗λ) = (T_#μ_C)⊗λ = μ̂.
4. *Knothe.* Under both measures, x is independent of y and y has law λ. So, for every ordering of the coordinates, each
   step of the recursion maps the conditional law of a y-coordinate to the same law (identity), and maps μ_C to μ in the
   x-coordinate (map T). Replacing ℝ^{n−1} by Ω changes nothing here.
5. *Brenier.* Ψ is finite and continuous on [log m, ∞). Near log m, T(x) ≥ log(m(x−log m)/(1−m)) (from e^h − 1 ≥ h) and
   T ≤ 0, so T is integrable at log m. On (log m,0), Ψ′ = T is increasing, and at 0 both one-sided derivatives are 0
   (T(0−) = 0). So Ψ is a proper lower semicontinuous convex function on ℝ, and Φ is convex on ℝⁿ. Φ is finite and
   differentiable on (log m,∞)×ℝ^{n−1} ⊃ (log m,0)×Ω, with ∇Φ = T̂ there. McCann's Main Theorem applies: the source is
   absolutely continuous, and the gradient is unique μ̂_Ĉ-a.e.
6. *Segments and masses.* For z = (x,y) with y ∈ Ω, Â ∩ [z,T̂(z)] = (A∩[T(x),x])×{y}, so the estimate is that of
   Theorem 1.3, which holds for every x ∈ (log m,0). Also Ĉ ⊂ Â, and μ̂(Â) = μ(A)λ(Ω) = μ(A) < μ(C)^δ = μ̂(Ĉ)^δ.

The corollary is now literally an instance of (H_T), with supporting convex set K×Ω, as it is used at ll. 429 and 514 and
in Problem 9.2 (l. 598). No fix is needed.

### (a) Required changes of both reports: all applied correctly and completely
- **A2 R1 = A1 R1 (ll. 422, 424).** The display is now `equation*`, and (H_T) keeps its tag with its own anchor (`AMS.1`).
  (7.1) (`eq:Ncond`) and (7.2) (`eq:massgoal`) have anchors `equation.7.1` and `equation.7.2`. The numbering is unchanged,
  and the duplicate-destination warning appears in no pass (see (d)).
- **A2 R2(a), (b), merged with A1 R2 (ll. 35, 93).** Both sentences now restrict the claim to κ = 0, as in Theorem 1.3, and
  name the inequality that fails, μ(A) ≥ φ_{0,δ}(μ(C)). Neither says any longer that the sets violate (1.4). "Log-concavity"
  in the abstract is consistent with κ = 0. The reference to Problem 9.3 resolves, and Problem 9.3 asks exactly about the
  other values of κ. Correct.
- **A2 R2(c) (l. 494).** Applied verbatim.
- **A2 R3 (l. 403).** Applied verbatim. The matching edit at l. 112 ("for pairs of intervals that share an endpoint of K") is
  also correct. Lemma 2.3(b) uses (a,β),(b,β), and the reflection uses (α,·). The tails of μ_R and μ_L are intervals (x,β)
  in K_R = (z,β) and intervals (α,x) in K_L = (α,z). The other uses of "half-lines" (ll. 69, 114, 201, 203, 350) either name
  the intervals (x,β) explicitly or refer to [BN, §6], and none says anything about endpoints at infinity. No change needed.
- **A1 R3 (l. 407).** Correct, including the reviser's "with a supporting interval": point masses are κ-concave for every κ
  but have no density. For κ = 1, (6.1) makes F and G = 1−F concave, so F is affine; then F maps K onto (0,1) only if K is
  bounded, and μ is uniform. Conversely, a uniform measure on a bounded interval satisfies (6.1) with equality, and these
  are exactly the 1-concave measures with a supporting interval (Borell's description, l. 53). For κ = 0, (1.2) on the
  pairs of intervals of l. 403 gives (6.1) for every log-concave measure with a supporting interval, and the example of the
  remark is in the class but is not log-concave.
- **A1 R4 (ll. 100, 415).** Applied as A1 specified, and correct. The nondecreasing map pushing an atomless measure forward is
  unique a.e. In dimension one the Knothe map is this map by definition, and the Brenier map is a nondecreasing gradient, so
  it is this map too.
- **A1 R5 (l. 399).** Applied. The reviser's prefix "Apart from the closedness of Ã (Lemma 3.1(b))" is accurate: the proof of
  Lemma 3.1(b) uses the defining property of the points x_j ∈ Ã for arbitrary intervals Δ ∋ x and Δ_j ∋ x_j.
- **A1 R6 (l. 498).** Applied, and correct. By Step 2, x − x₀ = log(1+(1−m)e^{−y}), which tends to log(2−m) as y ↓ 0.
- **A1 R7 (ll. 35, 98, 112, 399, 415).** Applied. The lists of maps now match the proof:
  - a left boundary gap uses ν_κ → μ;
  - a right boundary gap uses ν_κ → μ̌, with the set reflected;
  - an interior gap uses ν_κ → μ_R and ν_κ → μ̌_L.

  The maps to the reflected measures are concave by Lemma 2.3 applied to those (κ-concave) measures. Dropping "to μ" at
  ll. 35 and 415 is correct.

### (b) Applied optional changes: correct, and none adds a claim
- **A2 O2 (l. 549), and A2 O3 = A1 O1 first part (l. 496).** As proposed.
- **A2 O4 (l. 490).** Steps 2–6 are written for every m ≤ 1/2 and τ > 0: "Fix τ > 0" is in Step 4, and "m ≤ 1/2" is all
  Step 6 needs. I recomputed the case δ = 1/2, m = 0.3, τ = 0.002: m e^{−τ}(δ+ε_δ) ≈ 0.15516, which is less than
  1 − 0.7^{1/2} ≈ 0.16334. So Step 6 does not give (7.2) = `eq:massgoal` there, as the new text says.
- **A2 O1 and O5.** Covered under Corollary 7.2 above.
- **A1 O2.** The citation is now [McC, Main Theorem].
- **A1 O3 (ll. 114, 312).** The attribution to [NSV] is weaker than before, which agrees with Part 6 of this report.
- **A1 O4 (l. 594).** The statement is weaker than before.
- **A1 O5.** [Bob07] "paper no. 39" was checked against the journal header in the first round. [Tsu] vol. 9, no. 1,
  pp. 219–253 (2021) is confirmed by the DOI record of 10.1515/agms-2020-0128.
- **A1 O6 (l. 100).** This is a cross-reference that restates Remark 5.2(b). The right map is the restriction of the
  two-sided map to (0,c_κ). The left map Ť_L is conjugate under x ↦ −x to the restriction ξ ↦ −Ť_L(−ξ). So "up to
  reflections" is accurate, and the label `rem:centre` resolves to Remark 5.2.
- **A1 O8.** Only the docstring changed. I reran the script on one core (29 s), and its output is byte-identical to
  `code/p7_check_output.txt`.

### (c) Declined items: the reasons are sound
- **A1 R3's κ < 1 add-on, A1 O6's concavity claim, A1 O7's uniqueness claim.** Each would be a new claim whose proof is not
  in the paper and which the paper does not use. Declining them is right.
- **A1 O1, second part.** The reviser's objection is correct. The plan T = F⁻¹∘F_Ã is continuous, because μ has a positive
  density and μ_Ã has no atoms. So at a gap endpoint a that is a limit of points of Ã where (H_T) holds, passing to the limit
  gives |A∩[a,T(a)]| ≥ (1−δ)|T(a)−a|. "(H_T) says nothing about them" is therefore not accurate in general.

### (d) Build, PDF, metadata, writing rule
- **Build.** I built a fresh copy in `/tmp` with three pdflatex passes on one core; each exited with code 0. Pass 1 reports
  the undefined references, as expected, and pass 2 reports only "Label(s) may have changed". Pass 3 and the final
  `main.log` have no warning of any kind: no LaTeX, package or pdfTeX warning, no undefined reference or citation, and no
  over- or underfull box. The duplicate-destination warning occurs in no pass. The output has 15 pages. I deleted the scratch
  build afterwards, and the paper directory contains no auxiliary files.
- **Committed PDF.** It is current. The rebuilt PDF has the same size (433535 bytes) and is byte-identical to it once
  CreationDate, ModDate and the document ID are normalized; the `pdftotext` output is also identical.
- **Metadata.** `pdfinfo` gives Author "Curated by Paata Ivanisvili", empty Creator and Producer, and the title unchanged. The
  preamble (ll. 1–33, including `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` and `pdfauthor`) is unchanged.
- **Writing rule.** The acknowledgment line (l. 606) is unchanged and is the project's standard closing line. No other
  company, laboratory or product name occurs in `main.tex`, the PDF text, `REVISIONS.md` or `STATUS.md` (searched).
- **STATUS.md.** The md5 sums and the corrected build statement in `STATUS.md` match what I found.

### Verdict of the re-review: **PASS**
No required change remains. Corollary 7.2, in its changed statement, is VALID. All required changes of both reports are
applied correctly and completely, the applied optional changes are correct and add no claim, the declined items have sound
reasons, and the build is clean with the committed PDF current.
