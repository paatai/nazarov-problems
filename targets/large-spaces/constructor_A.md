# Constructor A — large spaces (P014-Q3 / N141 and P014-Q4 / N142)

Mechanism assigned: finite-dimensional reformulation (coefficient bodies), exact finite-dimensional analysis, gluing.
Notation as in `NOTE.md` §2. All vectors are real. For a set K ⊂ ℝ^I, |v| = (|v_j|)_j, and "u ≤ w" is coordinatewise.
Throughout, K = Φ(B_X) is the coefficient body; ‖·‖_K is its gauge.

Status summary (updated as the file grows): §1–§3 [proved] (elementary, but they fix the reductions used later);
§4 onward = main attack.

---------------------------------------------------------------------------------------------------------------------

## §1. Basic lemmas

**Lemma 1.1 (largeness is automatically uniform).** [proved] Let X be any normed space (no completeness) with
‖·‖_2 ≤ ‖·‖_X and {ψ_j} any system. If X is large, then there is C < ∞ such that X is C-large.

*Proof.* For a positive a ∈ ℓ²(I) put N(a) = inf{‖F‖_X : |(F,ψ_j)| ≥ a_j ∀ j} ∈ [0,∞]. Then
(i) N(ta) = tN(a) for t > 0 (scale F), (ii) a' ≤ a ⟹ N(a') ≤ N(a) (an F admissible for a is admissible for a').
Suppose sup_{a∈S_+} N(a) = ∞; choose a^{(k)} ∈ S_+ with N(a^{(k)}) ≥ 4^k and put ã = Σ_{k≥1} 2^{−k} a^{(k)}
(convergent in ℓ², all entries positive, 1/2 ≤ ‖ã‖_2 ≤ 1). Let a = ã/‖ã‖_2 ∈ S_+. Since ‖ã‖_2 ≤ 1,
a ≥ ã ≥ 2^{−k}a^{(k)}, so by (ii),(i) N(a) ≥ 2^{−k}N(a^{(k)}) ≥ 2^k for every k, i.e. N(a) = ∞: no F ∈ X works for a,
contradicting largeness. Hence C_0 := sup N < ∞ and X is C-large for every C > C_0. ∎

**Corollary 1.2.** [proved] Large ⟹ (D_c) with c = 1/C: given b ∈ S_+ take F with ‖F‖_X ≤ C, |(F,ψ_j)| ≥ b_j; then
f = F/‖F‖_X has Σ b_j|(f,ψ_j)| ≥ Σ b_j²/C = 1/C.

**Lemma 1.3 (everything depends only on the coefficient body).** [proved] With K = Φ(B_X) ⊂ B_{ℓ²(I)}:
X is C-large ⟺ ∀ a ∈ S_+ ∃ v ∈ CK, |v| ≥ a; (D_c) ⟺ ∀ b ∈ S_+: sup_{v∈K} Σ b_j|v_j| ≥ c (sup attained if K is
compact; in the source's formulation "one can find f" we use the sup, which only matters up to ε);
finitely C-large ⟺ ∀ finite J ∀ a ∈ S_+(J) ∃ v ∈ CK with |v_j| ≥ a_j (j ∈ J). (Immediate from the definitions.)

**Lemma 1.4 (realization).** [proved] Let I be countable, V ⊂ ℓ²(I) a linear subspace with a norm ‖·‖_V such that
‖v‖_2 ≤ ‖v‖_V, and let {ψ_j}_{j∈I} be any orthonormal system in L²[0,1] (e.g. Rademacher functions). Put
X = {Σ_j v_jψ_j : v ∈ V} (series convergent in L²), ‖Σ v_jψ_j‖_X := ‖v‖_V. Then X ⊂ L²[0,1], ‖F‖_2 = ‖v‖_2 ≤ ‖F‖_X,
(F,ψ_j) = v_j, so Φ(B_X) = B_V. X is a Banach space iff (V, ‖·‖_V) is complete.

*Proof.* The map v ↦ Σ v_jψ_j is a linear isometry ℓ²(I) → L²[0,1] (orthonormality), hence injective, and
(Σ_k v_kψ_k, ψ_j) = v_j. The rest is transport of structure. ∎

So both problems are statements about pairs (V, ‖·‖_V) with V ⊂ ℓ²(I), ‖·‖_2 ≤ ‖·‖_V; "Bessel" vs "orthonormal" makes no
difference (a Bessel system only produces some K ⊂ B_{ℓ²}, and every such K is produced by an orthonormal one).

---------------------------------------------------------------------------------------------------------------------

## §2. Reduction of Q3 to finite dimensions, and classes where it holds

For a compact symmetric convex K ⊂ B_2^m (not necessarily full-dimensional) define
d(K) = inf_{b∈S_+} max_{v∈K} Σ b_j|v_j| and L(K) = sup_{a∈S_+} inf{λ > 0 : ∃ v ∈ λK, |v| ≥ a} ∈ [1/d(K), ∞].
(L(K) ≥ 1/d(K): if v ∈ λK, |v| ≥ b then Σ b_j|v_j|/λ ≥ 1/λ.)

**FD-Q3.** Is there φ: (0,1] → (0,∞) with L(K) ≤ φ(d(K)) for all m and all such K?

**Proposition 2.1.** [proved]
(a) If FD-Q3 has a negative answer, then Q3 is false: there are a Banach space X ⊂ L²[0,1] with ‖·‖_2 ≤ ‖·‖_X and an
orthonormal system {ψ_j} such that (D_c) holds for some c > 0 and X is not large.
(b) If FD-Q3 has a positive answer with function φ, then every normed X satisfying (D_c) is finitely C-large for every
C > φ(c); hence it is large whenever Q4 holds for X — in particular whenever B_X is closed in L² (Lemma 3.2).

*Proof of (a).* Negative answer means: there are c > 0 and compact symmetric convex K_n ⊂ B_2^{m_n} with d(K_n) ≥ c and
L(K_n) ≥ n. (If some K_n is degenerate we may keep it: nothing below needs interior.) Let I = ⊔_n I_n, |I_n| = m_n, and
V = {y = (y_n): y_n ∈ span K_n, Σ_n ‖y_n‖²_{K_n} < ∞}, ‖y‖_V = (Σ_n‖y_n‖²_{K_n})^{1/2}
(ℓ²-sum of finite-dimensional normed spaces: complete). Since K_n ⊂ B_2, ‖y_n‖_2 ≤ ‖y_n‖_{K_n}, so ‖y‖_2 ≤ ‖y‖_V.
(D_c): let b ∈ S_+(I) with blocks b_n ≠ 0. Pick w_n ∈ K_n with Σ_{j∈I_n} b_j|w_{n,j}| ≥ c‖b_n‖_2 (definition of d(K_n)
applied to b_n/‖b_n‖_2, max attained by compactness) and put y_n = ‖b_n‖_2 w_n. Then ‖y‖_V² ≤ Σ‖b_n‖² = 1 and
Σ_j b_j|y_j| = Σ_n‖b_n‖_2 Σ_{I_n} b_j|w_{n,j}| ≥ c Σ_n ‖b_n‖² = c.
Not large: if it were, it would be C-large for some C (Lemma 1.1). Fix n, choose a^{(n)} ∈ S_+(I_n) with
inf{λ : ∃ v ∈ λK_n, |v| ≥ a^{(n)}} ≥ n − 1, δ ∈ (0,1), a positive unit vector e on I∖I_n, and
α = ((1−δ²)^{1/2}a^{(n)}, δe) ∈ S_+(I). A y ∈ C·B_V with |y| ≥ α has block y_n with ‖y_n‖_{K_n} ≤ C and
|y_n| ≥ (1−δ²)^{1/2}a^{(n)}, so n − 1 ≤ C(1−δ²)^{−1/2}; letting n → ∞ gives a contradiction.
Finally realize (V,‖·‖_V) by Lemma 1.4. ∎

*Proof of (b).* Let J be finite and K_J = closure of P_J(K) ⊂ B_2(J) (compact, symmetric, convex). Claim d(K_J) ≥ c.
Let b ∈ S_+(J), δ ∈ (0,1), and (if I ≠ J) e a positive unit vector on I∖J; b^δ = ((1−δ²)^{1/2}b, δe) ∈ S_+(I).
By (D_c) there is v ∈ K with Σ_I b^δ_j|v_j| ≥ c − δ; since ‖v‖_2 ≤ 1, Σ_J b_j|v_j| ≥ c − 2δ, and P_Jv ∈ K_J. So
d(K_J) ≥ c. By FD-Q3, for a ∈ S_+(J) and C > φ(c) there is w ∈ φ(c)K_J with |w| ≥ a; approximating w by points
of φ(c)P_J(K) and rescaling slightly (all a_j > 0 and J is finite) gives v ∈ CK with |v_j| ≥ a_j on J. ∎

So Q3 ⟺ FD-Q3 up to the Q4 issue. The two targets are linked: "FD-Q3 positive + Q4 positive" ⟹ "Q3 positive".

**Proposition 2.2 (classes where FD-Q3 holds).** [proved]
(a) If K is unconditional ((v_j) ∈ K ⟹ (ε_jv_j) ∈ K for all signs), then L(K) = 1/d(K).
(b) If K is an ellipsoid, K = A(B_2^N) with ‖A‖ ≤ 1, then L(K) ≤ d(K)^{−2}.
(c) If K = Φ(B_{L^p(μ)}) for a Bessel system in L²(μ), μ a probability measure, 2 ≤ p ≤ ∞, then L(K) ≤ 5 d(K)^{−2}.

*Proof.* (a) K_+ := K ∩ ℝ^m_+ is compact, convex, and solid (0 ≤ u ≤ w ∈ K_+ ⟹ u ∈ K_+: writing u_j = t_jw_j,
t_j ∈ [0,1], u is the expectation of (ε_jw_j) with independent ε_j ∈ {±1}, P(ε_j = 1) = (1+t_j)/2). For
a ∈ S_+ suppose ca ∉ K_+, c = d(K). Separate: ⟨θ, ca⟩ > max_{K_+}⟨θ,u⟩ for some θ. With θ^+ = max(θ,0) and
solidity, max_{K_+}⟨θ,u⟩ = max_{K_+}⟨θ^+,u⟩ (replace u by u·1_{θ>0}); and ⟨θ,ca⟩ ≤ ⟨θ^+,ca⟩ ≤ c‖θ^+‖_2. So
θ^+ ≠ 0 and max_{K_+}⟨θ^+,u⟩ < c‖θ^+‖_2, contradicting the definition of d(K) (by continuity in b the inf over
S_+ equals the inf over nonnegative unit b, and max_{v∈K}⟨b,|v|⟩ = max_{K_+}⟨b,u⟩ by unconditionality).
Hence ca ∈ K_+, i.e. v = ca ∈ K has |v| = ca: L(K) ≤ 1/c; with L ≥ 1/d this is equality.
(b) Let φ_j = A^Te_j ∈ ℝ^N, so K = {(⟨x,φ_j⟩)_j : |x| ≤ 1} and max_K |v_j| = |φ_j| ≥ d(K) (take b → e_j). On
T = {1..N} with uniform μ, put ψ_j = √N φ_j and identify x ∈ ℝ^N with F = √N x ∈ L²(μ) (‖F‖_2 = |x|). Then
(F,ψ_j) = ⟨x,φ_j⟩, ‖Σc_jψ_j‖_2 = |A^Tc| ≤ |c| (Bessel) and ‖ψ_j‖_2 = |φ_j| ≥ d(K). Nazarov's theorem for p = 2
(NOTE §3 item 2: ‖F‖_2 ≤ β^{−2} when ‖ψ_j‖_2 ≥ β) gives L(K) ≤ d(K)^{−2}.
(c) max_K|v_j| = ‖ψ_j‖_q ≥ d(K); apply Nazarov's L^p theorem (‖F‖_p ≤ 5β^{−2}). ∎

Remark. In (b),(c) the product L·d can be ≍ 1/d (Nazarov's Remark 1, example T = {1,2}), so FD-Q3 only asks for *some*
φ, not L·d = O(1).

---------------------------------------------------------------------------------------------------------------------

## §3. Easy positive cases of Q4

**Lemma 3.1 (lattices).** [proved] If ‖·‖_V is a lattice norm on an ideal V ⊂ ℓ²(I) (|y| ≤ |z|, z ∈ V ⟹ y ∈ V and
‖y‖_V ≤ ‖z‖_V), V complete, and V is finitely C-large, then V is C-large.
*Proof.* For finite J and z ≥ 0 supported in J with ‖z‖_2 = 1, perturb to a ∈ S_+(J) (a ≥ z after scaling by
1+ε); any admissible y has |y| ≥ z on J, so ‖z‖_V ≤ ‖y‖_V ≤ C(1+ε). Thus ‖z‖_V ≤ C‖z‖_2 on finitely supported z, so for
a ∈ S_+ the truncations a·1_{[1,N]} are Cauchy in V; the V-limit equals a (‖·‖_2 ≤ ‖·‖_V), so a ∈ V, ‖a‖_V ≤ C. ∎

**Lemma 3.2 (L²-closed balls).** [proved] If B_X is closed in L² and X is finitely C-large, X is C-large.
*Proof.* (Openness-check argument.) Given a ∈ S_+, let F_N ∈ C·B_X be admissible for J = {1..N} and the normalized
truncation of a (so |(F_N,ψ_j)| ≥ a_j, j ≤ N). ‖F_N‖_2 ≤ C, so a subsequence converges weakly in L² to some F; C·B_X is
convex and norm-closed in L², hence weakly closed, so F ∈ C·B_X, and |(F,ψ_j)| = lim|(F_N,ψ_j)| ≥ a_j. ∎

**Lemma 3.3 (ℓ²-sums of finite-dimensional blocks).** [proved] If V = (⊕_n V_n)_{ℓ²} with dim V_n < ∞ (coordinates
I = ⊔ I_n, I_n finite) is finitely C-large then it is C-large: each block ball K_n = P_{I_n}(B_V) is C-large (take
J = I_n); for a ∈ S_+ take y_n ∈ C‖a_n‖_2 K_n with |y_n| ≥ a_n; then ‖y‖_V ≤ C. ∎

Consequently a Q4 counterexample needs coupling between infinitely many coordinates which is neither a lattice structure,
nor an ℓ²-sum of finite pieces, nor L²-closed (cf. disc algebra, U(𝕋), C_Λ).

---------------------------------------------------------------------------------------------------------------------

## §4. Main attack (in progress)
