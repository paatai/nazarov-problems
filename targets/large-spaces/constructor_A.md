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

## §4. Structure of the two problems (new, elementary) [proved]

**Proposition 4.1 (completeness is essential in Q3).** [proved] If X is only required to be a normed space, the
conjecture of Q3 is false. Let {ψ_j}_{j∈ℕ} be orthonormal and X = span{ψ_j} (finite linear combinations) with
‖·‖_X = ‖·‖_2. Then (D_c) holds for every c < 1, but X is not large.
*Proof.* Given b ∈ S_+, pick N with Σ_{j≤N} b_j² ≥ c² and f = Σ_{j≤N} b_jψ_j/(Σ_{j≤N}b_j²)^{1/2}: ‖f‖_X = 1 and
Σ_j b_j|(f,ψ_j)| = (Σ_{j≤N}b_j²)^{1/2} ≥ c. Every F ∈ X has (F,ψ_j) = 0 for all but finitely many j, while every
a ∈ S_+ has all a_j > 0. ∎
The same X is finitely 1-large, so Q4 also needs completeness (as N142 states). From now on X is a Banach space in Q3.
(The precise restatement in N141, "X a normed space", is literally false for this trivial reason.)

**Lemma 4.2 (mixed-strategy form of (D)).** [proved] For compact symmetric convex K ⊂ B_2^m and c > 0 the following are
equivalent: (i) d(K) ≥ c; (ii) for every a ∈ S_+ there is a finitely supported probability measure ν on K with
∫|v_j| dν(v) ≥ c a_j for all j; (iii) c·{a ≥ 0 : ‖a‖_2 ≤ 1} ⊂ conv(Sol|K|), Sol|K| = {u : 0 ≤ u ≤ |v|, v ∈ K}.
*Proof.* (ii)⟹(iii) is clear and (iii)⟹(i): for b ∈ S_+, ⟨b,ca⟩ with a = b is ≤ max over conv(Sol|K|) of ⟨b,·⟩ =
max_{v∈K}⟨b,|v|⟩. (i)⟹(iii): W = conv(Sol|K|) is compact, convex and solid in ℝ^m_+; if ca ∉ W, separate as in the
proof of Prop. 2.2(a) to get θ^+ ≥ 0, θ^+ ≠ 0, with max_W⟨θ^+,u⟩ < c‖θ^+‖_2, contradicting (i) (max over W equals
max_{v∈K}⟨θ^+,|v|⟩). (iii)⟹(ii) by Carathéodory and the definition of Sol. ∎
So (D) = domination of c·a by a *convex combination* of the |v|, v ∈ K; largeness = domination by one |v|.

**Proposition 4.3 (how Q3, Q4 and FD-Q3 are related).** [proved] Restrict Q3 to Banach X and orthonormal {ψ_j}.
(a) Finitely C-large ⟹ (D_c) with c = 1/C (for any normed X). Hence every counterexample to Q4 is a counterexample
to Q3, and "Q3 true" ⟹ "Q4 true".
(b) "Q3 true" ⟹ "FD-Q3 true" (Prop. 2.1(a)), and "FD-Q3 true" + "Q4 true" ⟹ "Q3 true" (Prop. 2.1(b)).
So **Q3 ⟺ FD-Q3 ∧ Q4**, i.e. Q3 = [(D) ⟹ closure of K is large] followed by [closure of K large ⟹ K large].
*Proof of (a).* Let b ∈ S_+(I), ε ∈ (0,1). Pick a finite J with Σ_{j∈J} b_j² ≥ (1−ε)², and apply finite largeness to
b_J/‖b_J‖_2: there is F, ‖F‖_X ≤ C, |(F,ψ_j)| ≥ b_j/‖b_J‖ ≥ b_j on J. Then f = F/C satisfies
Σ_j b_j|(f,ψ_j)| ≥ Σ_{j∈J} b_j²/C ≥ (1−ε)²/C. ∎
*Second formulation.* With K = Φ(B_X) and cl K its ℓ²-closure (= weak closure; weakly compact): X finitely C-large ⟺
cl K is C-large (Lemma 3.2 applied to cl K, and density of K in cl K on finitely many coordinates). Since
v ↦ Σ b_j|v_j| is ℓ²-continuous, (D) for K ⟺ (D) for cl K. So: FD-Q3 ⟺ "(D) ⟹ cl K large" (for all K) and
Q4 ⟺ "cl K large ⟹ K large" (for all K that are balls of Banach spaces Y ⊂ ℓ² with ‖·‖_2 ≤ ‖·‖_Y).

---------------------------------------------------------------------------------------------------------------------

## §5. A positive principle for Q4: finite *sections* of the closure [proved]

Fix an enumeration of I = ℕ. For an interval B = (p, q] ∩ ℕ write ℝ^B for the vectors supported in B.

**Theorem 5.1 (sections principle).** [proved] Let X be a Banach space with ‖·‖_2 ≤ ‖·‖_X, {ψ_j} a Bessel system,
K = Φ(B_X) and cl K its ℓ²-closure. Suppose there is M < ∞ such that for every finite interval B the *section*
cl K ∩ ℝ^B is M-large in ℝ^B (for every a ∈ S_+(B) some w ∈ M·cl K with w_j = 0 off B has |w_j| ≥ a_j on B).
Then X is 8M-large.

*Proof.* Step 0 (localized solutions). Let B be a finite interval, α ∈ ℝ^B with all α_j > 0, η > 0. Put
α̂ = α/‖α‖_2 and take w ∈ 2M·cl K supported in B with |w_j| ≥ 2α̂_j on B (hypothesis applied to α̂, scaled by 2).
Since w/(2M) lies in the ℓ²-norm closure of K = Φ(B_X), there is G_0 ∈ B_X with
‖ΦG_0 − w/(2M)‖_2 ≤ min(η/‖α‖_2, min_B α̂_j)/(2M); put G = 2M G_0, so ‖G‖_X ≤ 2M and
‖ΦG − w‖_2 ≤ min(η/‖α‖_2, min_B α̂_j). Then F = ‖α‖_2 G satisfies
  (L1) ‖F‖_X ≤ 2M‖α‖_2;  (L2) |(F,ψ_j)| ≥ ‖α‖_2(|w_j| − min_B α̂) ≥ ‖α‖_2(2α̂_j − α̂_j) = α_j for j ∈ B;
  (L3) ‖P_{ℕ∖B} ΦF‖_2 = ‖α‖_2‖P_{ℕ∖B}(ΦG − w)‖_2 ≤ η, in particular |(F,ψ_j)| ≤ η for every j ∉ B.
Step 1 (recursion). Fix a ∈ S_+. Put M_0 = 0, r^{(0)} = 0. For n ≥ 1, given M_{n−1} and F_1,…,F_{n−1} with
r^{(n−1)} = Σ_{k<n} ΦF_k ∈ ℓ²:
 - choose M_n > M_{n−1} with ‖a·1_{(M_n,∞)}‖_2 ≤ 4^{−n} and ‖r^{(n−1)}·1_{(M_n,∞)}‖_2 ≤ 4^{−n};
 - B_n = (M_{n−1}, M_n]; α_j = 2a_j + |r^{(n−1)}_j| (j ∈ B_n);
 - η_n = 2^{−n} min({a_j : j ≤ M_{n−1}} ∪ {1}) (for n = 1: η_1 = 1/2);
 - F_n := the function of Step 0 for (B_n, α, η_n).
Step 2 (estimates). (i) Norms: for n ≥ 2, B_n ⊂ (M_{n−1},∞) and r^{(n−1)} = r^{(n−2)} + ΦF_{n−1} with
‖P_{ℕ∖B_{n−1}}ΦF_{n−1}‖ ≤ η_{n−1} ≤ 2^{−(n−1)}, so
‖α‖_2 ≤ 2‖a 1_{(M_{n−1},∞)}‖ + ‖r^{(n−2)}1_{(M_{n−1},∞)}‖ + η_{n−1} ≤ 3·4^{−(n−1)} + 2^{−(n−1)};
for n = 1, ‖α‖_2 = 2‖a 1_{B_1}‖ ≤ 2. Hence Σ_n ‖F_n‖_X ≤ 2M(2 + Σ_{n≥2}(3·4^{1−n} + 2^{1−n})) = 2M(2+1+1) = 8M,
so y := Σ_n F_n converges absolutely in X (X is complete), ‖y‖_X ≤ 8M, and Φy = Σ_n ΦF_n in ℓ² (Φ: X → ℓ² is
bounded).
(ii) Lower bound on the current block: for j ∈ B_n, by (L2), |r^{(n)}_j| ≥ |(F_n,ψ_j)| − |r^{(n−1)}_j| ≥ 2a_j.
(iii) Later perturbations: for k > n and j ∈ B_n we have j ≤ M_n ≤ M_{k−1}, j ∉ B_k, so by (L3)
|(F_k,ψ_j)| ≤ η_k ≤ 2^{−k}a_j; hence Σ_{k>n}|(F_k,ψ_j)| ≤ a_j.
Therefore for j ∈ B_n: |(y,ψ_j)| = |r^{(n)}_j + Σ_{k>n}(F_k,ψ_j)| ≥ 2a_j − a_j = a_j. As ∪B_n = ℕ, X is
8M-large. ∎

Remarks. (1) Only the spill-over onto *earlier* blocks has to be small (L3); the spill-over onto later blocks is absorbed
by choosing the later blocks after the fact and adding |r^{(n−1)}| to the target — this is what plain finite largeness
cannot do, because it gives no control at all on the coefficients off J.
(2) Sections vs projections: Q4's hypothesis is uniform largeness of the *projections* P_J(cl K); Theorem 5.1 needs it for
the *sections* cl K ∩ ℝ^B (smaller sets), but only for intervals of one enumeration.

**Corollary 5.2.** [proved] If X is finitely C-large and, for some enumeration of I, the initial-segment coordinate
projections are uniformly bounded on the closure, P_{[1,N]}(cl K) ⊂ M_1·cl K for all N, then X is 16M_1C-large.
*Proof.* P_{(p,q]} = P_{[1,q]} − P_{[1,p]} maps cl K into 2M_1·cl K (cl K is convex and symmetric). Given an interval
B and a ∈ S_+(B), finite largeness gives v ∈ C·K with |v_j| ≥ a_j on B; then P_B v ∈ 2M_1C·cl K ∩ ℝ^B dominates a on
B. Apply Thm 5.1 with M = 2M_1C. ∎

**Consequence for counterexamples.** [proved] A counterexample to Q4 (hence the "Q4 route" to disproving Q3) must have,
for *every* enumeration of the index set, interval sections of cl K that are not uniformly large; in particular no
enumeration may make the coordinate projections uniformly bounded on cl K. (For X = C(T) or the disc algebra with the
trigonometric system, cl K is the L^∞ / H^∞ coefficient body and the sections are trigonometric / analytic polynomials with
spectrum in an interval — compare N139/N140.)

---------------------------------------------------------------------------------------------------------------------

## §6. Routes for FD-Q3: what works, what cannot work

**6.1 Zonoid criterion (positive direction).** [proved, via Nazarov] Call Z ⊂ ℝ^m a *Bessel zonoid* if
Z = {∫ g ψ dμ : |g| ≤ 1} for a probability space (Ω, μ) and ψ: Ω → ℝ^m with ∫⟨θ,ψ⟩² dμ ≤ |θ|² for all θ. If K ⊃ Z
and ∫|ψ_j| dμ ≥ β for all j, then L(K) ≤ 5β^{−2} (Nazarov's L^∞ theorem applied to ψ_j = ⟨e_j,ψ⟩, whose
coefficient body is Z). Unconditional bodies with d ≥ c contain cB_2 (proof of Prop 2.2(a) plus unconditionality),
hence the Rademacher zonoid {E[g(ε)cε]} (Ω = {±1}^m, ψ = cε; β = c). An ellipsoid K = A(B_2^N), ‖A‖ ≤ 1, contains
{E[g(ε)Aε]} (Bessel since ‖A‖ ≤ 1; widths E|⟨φ_j,ε⟩| ≥ |φ_j|/√2 ≥ d(K)/√2 by Szarek's sharp Khintchine inequality).
L^∞-images are Bessel zonoids by definition. (For L^p-images, 2 < p < ∞, I did not check (ZS).)
**Smallest missing lemma (ZS, zonoid selection):** d(K) ≥ c ⟹ K contains a Bessel zonoid with all widths
∫|ψ_j|dμ ≥ β(c). (ZS) ⟹ FD-Q3 with φ(c) = 5β(c)^{−2}. A counterexample to FD-Q3 must be a body with (D_c) containing
no Bessel zonoid of uniformly large widths.

**6.2 Why (D) does not give (ZS) directly.** [proved] Lemma 4.2 gives, for a target a, a probability ν on K with
∫|v_j|dν ≥ c a_j, and Z_ν = {∫ g(v) v dν(v) : |g| ≤ 1} ⊂ K is a Bessel zonoid (v ∈ B_2). But its widths satisfy
Σ_j (∫|v_j|dν)² ≤ ∫|v|²dν ≤ 1, so they cannot be uniformly large, and the *target-adapted* condition
"widths ≥ c a_j" is not sufficient even for L^∞: on [0,1] take ψ_0 = 1, ψ_j = (c/√(2n)) r_j (Rademacher, j = 1..n;
Bessel since c ≤ 1) and a_0 = 1/√2, a_j = 1/√(2n). Then ‖ψ_j‖_1 = c a_j, but |∫ g ψ_j| ≥ a_j forces |∫ g r_j| ≥ 1/c
for j = 1..n, hence ‖g‖_∞ ≥ ‖g‖_2 ≥ √n/c → ∞. So any proof of FD-Q3 must combine the measures for different b.

**6.3 Disjoint supports defeat sign tricks.** [proved, trivial] If every a ∈ S_+ satisfies a ≤ Σ_i t_i|w^{(i)}| with
w^{(i)} ∈ K pairwise disjointly supported and Σ t_i ≤ T, then L(K) ≤ T (v = Σ t_i w^{(i)} has |v| = Σ t_i|w^{(i)}|).
E.g. if K ⊃ {s_A ∘ 1_A/√|A| : A ⊂ [m]} for *arbitrary* fixed sign patterns s_A, then splitting a into dyadic level sets
(after replacing a_j by max(a_j, 1/m), cost ≤ √2) gives L(K) ≤ C√(log m), while this family alone only has
d ≍ 1/√(log m) (harmonic b_j ∝ j^{−1/2}). So adversarial signs only help a counterexample if the (D)-witnesses of
every decomposition of the hard target are forced to overlap; random sign patterns on exponentially many witnesses
tend to produce large Euclidean-ball-like hulls (heuristic, not proved here).

**6.4 Ratio L·d.** In the known classes L ≤ C d^{−2} (Prop 2.2). Nazarov's Remark 1 says ‖F‖_p ≤ 5β^{−2} is sharp in
β = min_j‖ψ_j‖_q (example with T = {1,2}, not reconstructed here); since d ≤ β this gives L·d unbounded only if d ≍ β in
that example — not checked (the two-function examples on T = {1,2} that I tried give L·d = O(1)). No family with
L·d² → ∞ was found. [open]

---------------------------------------------------------------------------------------------------------------------

## §7. Summary for the coordinator

Statements attacked: Q3 for Banach X (the normed reading is trivially false, Prop 4.1) and Q4 as in N142.

[proved, unaudited] (1) Large ⟺ uniformly large (Lemma 1.1). (2) Coefficient-body reduction and realization (Lemma 1.4).
(3) Q3 ⟺ FD-Q3 ∧ Q4 (Props 2.1, 4.3); every Q4 counterexample is a Q3 counterexample; an FD-Q3 counterexample family
glues (ℓ²-sum) into a Banach Q3 counterexample with an orthonormal system. (4) FD-Q3 holds for unconditional bodies
(L = 1/d), ellipsoids and L^p-images (Prop 2.2). (5) Q4 holds for lattices, L²-closed balls, ℓ²-sums of finite pieces
(§3) and — new — whenever the interval sections of the closed coefficient body are uniformly large (Thm 5.1), in
particular when coordinate projections are uniformly bounded on it (Cor 5.2).

[failed] No counterexample to FD-Q3 or Q4 was found; no proof either.

Smallest missing lemmas: for Q3 in the positive direction, (ZS) of §6.1 (implies FD-Q3); for a disproof, a family of
bodies K_n ⊂ B_2^{m_n} with d(K_n) ≥ c, L(K_n) → ∞, which must contain no Bessel zonoid of uniformly large widths and
must force overlapping supports (§6.3). For Q4, a counterexample must have non-uniformly-large interval sections of
cl K in *every* enumeration (Thm 5.1); natural test case: X = disc algebra or U(𝕋) with a Bessel system for which H^∞
(resp. the L^∞-type closure) is large.
