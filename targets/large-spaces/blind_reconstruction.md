# Blind reconstruction — large spaces (P014-Q3 / N141, P014-Q4 / N142)

Role: blind reconstructor, **level 2** (statements of the claims R1–R6 only, no proofs).
Read: `targets/ROLES.md`, `NOTE.md` §§1–3 only, `catalog/papers/P014.md`, `problems/N141-*/problem.tex`,
`problems/N142-*/problem.tex`. Not read: `constructor_A.md`, `audit_hostile.md`, `AUDIT.md`, NOTE.md §§4–6.
So this file reconstructs the claims independently; it cannot compare line by line with the written proofs. Scratch code:
`/tmp/br/check.py` (numerical sanity checks only, §9).

## 0. Conventions

NOTE §2 notation: (T, μ) probability space; {ψ_j}_{j∈I} Bessel, I countable; X ⊂ L² normed with ‖f‖_2 ≤ ‖f‖_X;
Φf = ((f,ψ_j))_j, so ‖Φf‖_2 ≤ ‖f‖_X; K = Φ(B_X); K̄ = its ℓ²(I)-closure; S_+(J), *large*, *C-large*, (D_c),
*finitely C-large*, d(K), L(K) as in NOTE §2. My own notation:

- For finite-dimensional compact K and a ∈ S_+: λ_a(K) := inf{λ > 0 : ∃ v ∈ λK, |v_j| ≥ a_j ∀ j}, so L(K) = sup_a λ_a(K).
  If K is compact the infimum is attained. λ_a is (−1)-homogeneous in K, and λ_{ta}(K) = t λ_a(K) when we allow
  unnormalized positive targets.
- h_K = support function, ‖·‖_K = gauge. P_J = coordinate projection onto ℝ^J. For a set J, "the J-section" is K̄ ∩ ℝ^J
  (vectors of K̄ vanishing off J). "The J-projection" is P_J K.
- E := Φ(X) with the quotient norm ‖v‖_E = inf{‖f‖_X : Φf = v}. This is isometric to X/ker Φ, so it is Banach when X is.
  Its open unit ball is contained in K, and K is contained in its closed unit ball. So all largeness questions about X are
  questions about E, up to factors (1+ε).

## 1. Verdicts

| claim | verdict |
|---|---|
| R1 (large ⟹ C-large, any normed X) | **VALID** |
| R2 (Q3 ⟺ FD-Q3 ∧ Q4; finitely C-large ⟹ (D_c); gluing) | **VALID** (minor precisions D1, D2) |
| R3 (FD-Q3 for unconditional bodies / ellipsoids / L^p images) | **VALID** (precise statements in §4; D3) |
| R4 (Q4 for lattice norms / L²-closed balls / ℓ²-sums) | **VALID** with my own definition of "lattice norm" (D4) |
| R5 (sections principle ⟹ 8M-large; bounded projections ⟹ Q4) | read with sections by **all finite intervals**: **VALID** (even (1+ε)M). Read literally, with **only initial segments [1,N]**: **UNABLE TO DECIDE**. The "in particular" clause is **VALID** (D5) |
| R6 (normed reading of Q3 trivially false) | **VALID** (needs I infinite) |

## 2. R1 — largeness is automatically uniform

**Claim.** X any linear space of functions with any norm (no completeness, no comparison with L² needed). If X is large,
then X is C-large for some C < ∞.

**Proof.** Suppose not. Put w_n = 2^{−n}, C_n = n·2^{n/2}. For each n pick a^{(n)} ∈ S_+(I) such that no F with
‖F‖_X ≤ C_n satisfies |(F,ψ_j)| ≥ a^{(n)}_j ∀ j. Define a_j := (Σ_n w_n (a^{(n)}_j)²)^{1/2}. Then a_j > 0, and by Tonelli
Σ_j a_j² = Σ_n w_n Σ_j (a^{(n)}_j)² = 1, so a ∈ S_+(I). Largeness gives F ∈ X with |(F,ψ_j)| ≥ a_j ≥ √w_n a^{(n)}_j for
all j and n. Take n ≥ ‖F‖_X. Then G = F/√w_n has |(G,ψ_j)| ≥ a^{(n)}_j for all j and ‖G‖_X = 2^{n/2}‖F‖_X ≤ C_n, a
contradiction. ∎

Corollary (the trivial direction of Q3). If X is C-large it satisfies (D_{1/C}): take a = b and f = F/C. Then
Σ b_j|(f,ψ_j)| ≥ Σ b_j²/C = 1/C.

## 3. R2 — the reduction Q3 ⟺ FD-Q3 ∧ Q4, and gluing

Throughout, "Q3 holds" means: for every probability space, every orthonormal system and every Banach X, (D_c) for some
c > 0 implies X large. "Q4 holds" means the same quantification over NOTE's Q4 (I infinite). FD-Q3 is as in NOTE §2.

**Lemma 3.1 (finitely C-large ⟹ dual condition).** If X is finitely C-large, then (D_c) holds for every c < 1/C.
*Proof.* Let b ∈ S_+(I) and c < 1/C. Choose finite J with ‖b1_J‖_2 ≥ cC, put a = b1_J/‖b1_J‖ ∈ S_+(J), and take F with
‖F‖ ≤ C and |(F,ψ_j)| ≥ a_j on J. Then Σ_{j∈I} b_j|(F,ψ_j)| ≥ Σ_J b_j a_j = ‖b1_J‖ ≥ cC, so f = F/C works. ∎
(When I is infinite and the elements are only finitely supported in the target, c = 1/C itself need not be reached. This
is harmless; see D1.)

**Lemma 3.2 ((D_c) passes to projections).** If X satisfies (D_c) and J ⊂ I is finite, then d(cl P_J K) ≥ c.
*Proof.* Let b ∈ S_+(J) and ε ∈ (0,1). If J = I there is nothing to prove. Otherwise set b' = √(1−ε²) b ⊕ ε e with
e ∈ S_+(I∖J). (D_c) gives f ∈ B_X with Σ_I b'_j|(f,ψ_j)| ≥ c. By Cauchy–Schwarz, ε Σ_{I∖J} e_j|(f,ψ_j)| ≤ ε‖Φf‖_2 ≤ ε.
Hence Σ_J b_j|(f,ψ_j)| ≥ (c − ε)/√(1−ε²). Let ε → 0. ∎

**Lemma 3.3 (scaling; φ may be taken nonincreasing).** For t ∈ (0,1], d(tK) = t d(K) and L(tK) = L(K)/t. Hence FD-Q3 holds
iff φ*(c) := sup{L(K) : d(K) ≥ c} < ∞ for every c ∈ (0,1].
*Proof.* The identities are immediate from the definitions. If FD-Q3 holds with some φ and d(K) ≥ c, put K' = (c/d(K))K.
Then d(K') = c and L(K) = (c/d(K)) L(K') ≤ L(K') ≤ φ(c). The converse is trivial. ∎

**Lemma 3.4 (realization of a block).** Let K_0 ⊂ B_2^m be compact, symmetric and convex, possibly lower-dimensional, with
V = span K_0. Let φ_1, …, φ_m be orthonormal in L²(T). Put X_0 = {Σ v_jφ_j : v ∈ V} with ‖Σ v_jφ_j‖ := ‖v‖_{K_0}. Then
X_0 is a finite-dimensional normed space, ‖·‖_2 ≤ ‖·‖_{X_0} (because K_0 ⊂ B_2^m), and Φ(B_{X_0}) = K_0 (because K_0 is
closed). ∎

**Proposition 3.5 (gluing).** Let K_n ⊂ B_2^{m_n} be compact, symmetric and convex with d(K_n) ≥ c > 0 and L(K_n) → ∞
(values +∞ allowed). Let {ψ_j} be orthonormal in L²[0,1], split into disjoint finite blocks I_n with |I_n| = m_n. Realize
X_n on block n by Lemma 3.4, and let X be the ℓ²-sum: X = {Σ f_n : f_n ∈ X_n, Σ‖f_n‖² < ∞}, ‖f‖_X = (Σ‖f_n‖²)^{1/2}. Then
X is a (reflexive) Banach space with ‖·‖_2 ≤ ‖·‖_X that satisfies (D_c) and is not large.
*Proof.* The blocks are mutually orthogonal, so ‖f‖_2² = Σ‖f_n‖_2² ≤ ‖f‖_X², and the decomposition f = Σ f_n is unique.
Completeness holds because X is isometric to the ℓ²-sum of finite-dimensional spaces.
(D_c): given b ∈ S_+(I), write β_n = ‖b1_{I_n}‖. Choose v^{(n)} ∈ K_n with Σ_{I_n} b_j|v^{(n)}_j| ≥ cβ_n (apply
d(K_n) ≥ c to b1_{I_n}/β_n), and let f = Σ_n β_n f_n, where f_n ↔ v^{(n)}. Then ‖f‖_X² ≤ Σβ_n² = 1 and
Σ b_j|(f,ψ_j)| ≥ cΣβ_n² = c.
Not large: if X were large it would be C-large (R1). Fix ε with (1−ε²)^{−1/2} < 2 and choose n with L(K_n) > 2C, then
a^{(n)} with λ_{a^{(n)}}(K_n) > 2C. Let a = √(1−ε²)a^{(n)} ⊕ εe ∈ S_+(I) and take F ∈ CB_X with |(F,ψ_j)| ≥ a_j. Its block
component f_n has ‖f_n‖ ≤ ‖F‖ ≤ C, and its coefficient vector v ∈ CK_n has |v_j| ≥ √(1−ε²)a^{(n)}_j. Hence
λ_{a^{(n)}}(K_n) ≤ C/√(1−ε²) < 2C, a contradiction. ∎

**Theorem 3.6.** Q3 ⟺ (FD-Q3 and Q4).
*(⇐)* Let X be Banach with (D_c). By Lemmas 3.2 and 3.3, L(cl P_J K) ≤ φ*(c) for every finite J. Fix ε ∈ (0,1). For
a ∈ S_+(J) there is v ∈ φ*(c)·cl P_J K with |v_j| ≥ a_j (compactness). Hence there is f ∈ φ*(c)B_X with
|(f,ψ_j)| ≥ (1−ε)a_j on J, so f/(1−ε) works. Thus X is finitely φ*(c)/(1−ε)-large. If I is infinite, Q4 gives largeness;
if I is finite, take J = I.
*(⇒)* Q3 ⟹ Q4 by Lemma 3.1. Q3 ⟹ FD-Q3: if FD-Q3 fails, Lemma 3.3 gives c and K_n as in Proposition 3.5, which produces a
Banach counterexample to Q3. ∎
In particular a counterexample to Q4 is a counterexample to Q3 (Lemma 3.1). The glued counterexamples of 3.5 have L²-closed
balls, so for them Q4 holds automatically (R4(b)): the two halves of the reduction are genuinely different.
Bessel versus orthonormal: replacing X by E realized on an orthonormal system leaves K unchanged up to (1+ε), so nothing
changes.

## 4. R3 — classes where FD-Q3 holds (precise statements)

**Proposition 4.1 (general lower bound).** For every compact symmetric convex K ⊂ B_2^m, L(K)·d(K) ≥ 1.
*Proof.* If v ∈ λK and |v_j| ≥ a_j, then max_{w∈K} Σ a_j|w_j| ≥ Σ a_j|v_j|/λ ≥ 1/λ. Hence
max_K Σ a_j|w_j| ≥ 1/λ_a(K) ≥ 1/L(K). Take the infimum over a. ∎

**Proposition 4.2 (unconditional bodies: L = 1/d exactly).** Let K be unconditional (invariant under every coordinate sign
change) with d(K) > 0. Then K is full-dimensional and L(K) = 1/d(K) = 1/r(K), where r(K) is the inradius.
*Proof.* For a convex unconditional K, v ∈ K implies that the whole box {w : |w_j| ≤ |v_j|} lies in K, since the box is the
convex hull of the sign flips of v. Full-dimensionality: d(K) > 0 forces each j to have v ∈ K with v_j ≠ 0. Averaging the
sign flips of v in all coordinates except j gives v_j e_j ∈ K, so K contains a cross-polytope.
Hence λ_a(K) = ‖a‖_K, because a lies in the box of any admissible v, and v = a is admissible. So
L(K) = sup_{a∈S_+}‖a‖_K = sup_{|a|=1}‖a‖_K = 1/r(K), using continuity of the gauge and ‖v‖_K = ‖|v|‖_K.
Similarly, for b ≥ 0, max_{v∈K} Σ b_j|v_j| = h_K(b), because |v| ∈ K. So d(K) = inf_{|b|=1} h_K(b) = r(K), by the standard
fact that rB ⊂ K ⟺ h_K ≥ r on the sphere. ∎

**Lemma 4.3 (Bang's lemma, symmetric form).** Let u_1, …, u_m be unit vectors in a real Hilbert space and b_j > 0. Then
there are signs ε_j such that x = Σ ε_j b_j u_j satisfies |⟨x,u_i⟩| ≥ b_i for every i.
*Proof.* Take ε maximizing |x(ε)|². Flipping ε_i gives x' = x − 2ε_i b_i u_i with
|x'|² = |x|² − 4ε_i b_i⟨x,u_i⟩ + 4b_i² ≤ |x|². Hence ε_i⟨x,u_i⟩ ≥ b_i. ∎

**Proposition 4.4 (ellipsoids: L ≤ d^{−2}, and this order is sharp).** Every centred compact ellipsoid in B_2^m, possibly
degenerate, is K = A B_2^k with ‖A‖ ≤ 1. Equivalently, its rows r_j = A^T e_j form a Bessel family in ℝ^k. Then:
(i) d(K) = min_j |r_j|;
(ii) L(K) ≤ (min_j |r_j|)^{−2} = d(K)^{−2};
(iii) for the m-direction example below, L(K) ≥ (2√2/π) d(K)^{−2}. So φ(d) = C/d is false for ellipsoids; the correct
order is d^{−2}.
*Proof.* (i) We have max_{v∈K} Σ b_j|v_j| = max_ε |Σ ε_j b_j r_j|. This is ≥ (E_ε|Σ ε_j b_j r_j|²)^{1/2}
= (Σ b_j²|r_j|²)^{1/2} ≥ min|r_j|, and → |r_j| as b → e_j.
(ii) Let β = min|r_j| > 0. Apply Lemma 4.3 with u_j = r_j/|r_j| and b_j = a_j/|r_j|. Then
x = Σ ε_j (a_j/|r_j|²) r_j = A^T c with |c| ≤ β^{−2}, so |x| ≤ β^{−2} (Bessel), and v = Ax ∈ β^{−2}K has
|v_i| = |r_i||⟨u_i,x⟩| ≥ a_i.
(iii) Take r_j = √(2/m)(cos θ_j, sin θ_j) with θ_j = πj/m and m ≥ 2. Then A^TA = I, d = √(2/m), and for a ≡ m^{−1/2}
every x = ρ(cos φ, sin φ) has min_j|cos(φ − θ_j)| ≤ sin(π/2m) ≤ π/2m. So λ_a ≥ √2 m/π = (2√2/π)d^{−2}. ∎

**Proposition 4.5 (images of L^p balls, 2 ≤ p ≤ ∞).** Let (T, μ) be a probability space, ψ_1, …, ψ_m ∈ L²(μ) Bessel, and
1/p + 1/q = 1. Put K = {((f,ψ_j))_{j≤m} : ‖f‖_p ≤ 1}. Then K ⊂ B_2^m is compact, symmetric and convex (weak or weak*
compactness of the ball). Moreover h_K(e_j) = ‖ψ_j‖_q, so d(K) ≤ β := min_j‖ψ_j‖_q, and
  L(K) ≤ (3π/2)^{1−2/p} β^{−2} ≤ (3π/2)^{1−2/p} d(K)^{−2} ≤ 5 d(K)^{−2}.
*Proof.* This is Nazarov's theorem (NOTE §3.2: probability space, Bessel system — finite systems allowed — and
‖ψ_j‖_q ≥ β) applied to the finite system, together with d(K) ≤ h_K(e_j) (limit b → e_j). For p = 2 the class is exactly
the ellipsoids, and Proposition 4.4 is an independent proof with constant 1. ∎
Remarks.
(a) For p ∈ [2, ∞), I reproved only the case p = 2; the rest is a citation.
(b) "p ≥ 2" is essential: for p = 1 the images Φ(B_{L¹}) ⊂ B_2^m are all compact symmetric convex bodies, so FD-Q3 for
them would be FD-Q3 itself.
(c) With the Bessel hypothesis weakened to K ⊂ B_2^m, the citation does not apply directly. For p = ∞ one can presumably
reduce to the Bessel case by a change of density (little Grothendieck / Maurey factorization) at a constant cost. I did not
check this.

## 5. R4 — classes where Q4 holds

**Definition (own; NOTE §§1–3 has none).** X has a *lattice norm* (with respect to ψ) if its coefficient body is solid:
v ∈ K and |w_j| ≤ |v_j| ∀ j imply w ∈ K. For X ⊂ closed span{ψ_j} with ψ orthonormal, this says that E = Φ(X) is a Banach
sequence lattice, i.e. ‖f‖_X depends monotonically on (|(f,ψ_j)|)_j.

**(a) Lattice norms.** If X is Banach, has a lattice norm, and is finitely C-large, then ℓ²(I) ⊂ E with
‖x‖_E ≤ C‖x‖_2. In particular X is (C+ε)-large for every ε > 0 (C-large if the infimum is attained).
*Proof.* For finite J and a ∈ S_+(J), take F with ‖F‖ ≤ C and |(F,ψ_j)| ≥ a_j on J. By solidity a1_J ∈ E with
‖a1_J‖_E ≤ ‖ΦF‖_E ≤ C. So ‖x‖_E ≤ C‖x‖_2 on finitely supported x (use J = supp x; solidity also gives ‖x‖_E = ‖|x|‖_E).
Now let x ∈ ℓ² and x^{(N)} = x1_{[1,N]}. The sequence x^{(N)} is Cauchy in ℓ², hence in E. Its E-limit y is also its
ℓ²-limit (since ‖·‖_2 ≤ ‖·‖_E), so y = x and ‖x‖_E ≤ C‖x‖_2. ∎
(Only completeness is used, not any Fatou property. If "lattice" is meant as a Banach *function* lattice (an ideal in
L⁰(μ)), the Fatou case is covered by (b): the Fatou property makes B_X L²-closed, via a.e.-convergent subsequences and
inf_{k≥n}|f_k| ↑ |f|. Function lattices without the Fatou property, e.g. order-continuous parts of non-Δ₂ Orlicz spaces,
are not covered by anything I proved.)

**(b) Unit ball closed in L².** Let X be finitely C-large with C·B_X L²-closed (completeness not needed). Given a ∈ S_+(I),
I = ℕ, take F_N ∈ CB_X with |(F_N,ψ_j)| ≥ a_j for j ≤ N (target a1_{[1,N]}/‖a1_{[1,N]}‖ ≥ a). Then ‖F_N‖_2 ≤ C. A
subsequence converges weakly in L² to F, and F ∈ CB_X by Mazur (convex and closed ⟹ weakly closed). Since (F,ψ_j) is the
limit of (F_N,ψ_j), we get |(F,ψ_j)| ≥ a_j for all j. So X is C-large. ∎

**(c) ℓ²-sums of finite-dimensional blocks.** Let I = ⊔I_n with finite blocks, X_n ⊂ L² finite-dimensional and mutually
orthogonal, Φ(X_n) ⊂ ℝ^{I_n}, ‖·‖_2 ≤ ‖·‖_{X_n}, and X the ℓ²-sum (as in 3.5). Then B_X is L²-closed. Indeed, if f^k → f
in L² with f^k ∈ B_X, then the orthogonal projections Q_n f^k → Q_n f in the finite-dimensional X_n, f = ΣQ_n f, and
Fatou's lemma for sums gives Σ‖Q_n f‖² ≤ liminf_k Σ‖Q_n f^k‖² ≤ 1. Hence Q4 holds by (b). ∎

## 6. R5 — sections principle

Hypothesis (S_𝒥): for every J in a family 𝒥 of finite intervals of I = ℕ and every b ∈ S_+(J), there is v ∈ M·(K̄ ∩ ℝ^J)
with |v_j| ≥ b_j on J. Reading A: 𝒥 = all finite intervals (p, q]. Reading B (literal): 𝒥 = initial segments [1, N].

**Remark 6.0.** Under either reading, "finitely C-large" is implied with C = M(1+ε): extend a target on J ⊂ [1,N] by tiny
entries, then approximate the section element in ℓ² (only finitely many coordinates matter). So that hypothesis is
redundant, though harmless.

**Theorem 6.1 (reading A).** Let X be Banach, Φ: X → ℓ²(ℕ) with ‖Φf‖_2 ≤ ‖f‖_X (Bessel is enough), and assume (S_𝒥)
for all finite intervals. Then X is M(1+2ε)-large for every ε ∈ (0,1]; in particular it is 8M-large.
*Proof.* Fix a ∈ S_+(ℕ). Inductively choose N_k, f_k ∈ X, v_k and r_k := Φf_k − v_k, with B_k = (N_{k−1}, N_k],
α_k = ‖a1_{B_k}‖, m_k = min_{j≤N_k} a_j, η_k = εm_k2^{−k−2}. At step k:
1. Choose N_k > N_{k−1} with ‖a1_{(N_k,∞)}‖ ≤ ε2^{−k−1} and ‖r_l 1_{(N_k,∞)}‖ ≤ 2^{−k}η_l for all l < k.
2. Put e^{(k)} = Σ_{l<k} r_l (known) and target b^{(k)} = (1+ε/2)a1_{B_k} + |e^{(k)}|1_{B_k} (positive on B_k).
3. By (S_𝒥), pick v_k ∈ M‖b^{(k)}‖·(K̄ ∩ ℝ^{B_k}) with |v_{k,j}| ≥ b^{(k)}_j. By the definition of the closure, pick
   f_k ∈ M‖b^{(k)}‖B_X with ‖r_k‖_2 ≤ η_k.

Norms: Σ_k α_k ≤ 1 + ε/2. Also ‖e^{(k)}1_{B_k}‖ ≤ η_{k−1} + 2^{−(k−1)}Σ_l η_l, so Σ_k ‖e^{(k)}1_{B_k}‖ ≤ 2Σ_l η_l ≤ ε/2.
Hence Σ‖f_k‖ ≤ M[(1+ε/2)² + ε/2] ≤ M(1+2ε). So F = Σf_k converges in X, and ΦF = ΣΦf_k.
Coefficients: for j ∈ B_k, (ΦF)_j = v_{k,j} + e^{(k)}_j + Σ_{l≥k} r_{l,j}, because the v_l are supported on the B_l. Here
|Σ_{l≥k} r_{l,j}| ≤ Σ_{l≥k} η_l ≤ εm_k 2^{−k−1} ≤ εa_j/4 (using m_l ≤ m_k ≤ a_j). So
|(ΦF)_j| ≥ (1+ε/2)a_j + |e^{(k)}_j| − |e^{(k)}_j| − εa_j/4 ≥ a_j. ∎
Two mechanisms make this work. Shifted targets are absorbed at ℓ² cost: |e_j + v_j| ≥ a_j as soon as |v_j| ≥ a_j + |e_j|.
And errors falling on earlier, finitely many coordinates can be made coordinatewise small.
Remark: every requirement on N_k is of the form "N_k large enough". So 6.1 already holds if (S_𝒥) is assumed only for the
intervals (N, N'] with N, N' ∈ 𝒩 ∪ {0}, for some infinite set 𝒩 of breakpoints. Example: the block boundaries of an ℓ²-sum.

**Corollary 6.2 (the "in particular" clause; VALID).** Suppose the initial-segment coordinate projections are uniformly
bounded on the coefficient space: ‖P_N v‖_E ≤ B‖v‖_E for all N and v ∈ E (equivalently, operators R_N on X/ker Φ with
ΦR_N = P_NΦ and ‖R_N‖ ≤ B). Suppose also X is finitely C-large. Then every interval section is 2BC-large:
v = (P_q − P_p)ΦF has ‖v‖_E ≤ 2BC, and v ∈ 2BC·(K̄ ∩ ℝ^{(p,q]}) by compactness. So by 6.1, X is 2BC(1+2ε)-large, and Q4
holds for such X. (The claimed 8M with M = BC is weaker than this and also true.)

**Example 6.3 (reading B does not give reading A).** Fix p ≥ 2. Let n_j = 2^j/(Σ_{i≤p}4^i)^{1/2} (a unit vector in ℝ^p),
r = n_1 = ((4^p−1)/3)^{−1/2} ≤ 2^{1−p}, S = {x ∈ ℝ^p : |x| ≤ 1, |⟨n,x⟩| ≤ r}, u = (n,1)/√2, and
K_p = conv(S×{0} ∪ {±u}) ⊂ B_2^{p+1}.
(i) K_p ∩ ℝ^{[1,N]} = S ∩ ℝ^{[1,N]} for N ≤ p. L = 1 for N = 1, and L ≤ Λ := √(61/12) < 2.26 for 2 ≤ N ≤ p.
Witness: x_j = a_j for j ≤ N−2; ρ = −Σ_{j≤N−2}n_ja_j/n_N; A = max(a_{N−1}, 2a_N); x_{N−1} = −sgn(ρ)A;
x_N = ρ + sgn(ρ)A/2. Then ⟨n,x⟩ = 0 (using n_{N−1} = n_N/2), |x_j| ≥ a_j, and |x|² ≤ 61/12 (using |ρ| ≤ s/√12, where s
is the ℓ²-norm of a on [1,N−2]).
(ii) L(K_p) ≤ 4Λ < 9.02. Witness: P = (μ/2)[(w,0) + ζu] with ζ = 1/(√2Λ), μ = 4Λ, and w ∈ S from (i) for the target
b = 2a/μ + ζ|n|/√2, which has |b| ≤ 1/Λ.
(iii) K_p ∩ ℝe_{p+1} = [−t*, t*]e_{p+1} with t* = r/(1+√2 r). Zero head forces w ∥ n with |⟨n,w⟩| ≤ r. So the interval
section (p, p+1] has L = 1/t* ≥ 2^{p−1}.

Gluing the K_p (p = 2, 3, …) as an ℓ²-sum gives an infinite-dimensional, reflexive example. Its initial-segment sections
are uniformly < 9.02-large (an ℓ²-sum of M-large bodies is M-large), while its interval sections are not uniformly large.
That X is itself large, so this does **not** refute reading B. It shows only that Theorem 6.1 cannot be invoked under
reading B.

**Why I could not prove reading B.** Elements of initial sections vanish (approximately) after N, but are uncontrolled
before N. Any forward construction therefore perturbs the earlier blocks by vectors of ℓ²-size about the tail mass τ_N of
a. Absorbing these perturbations coordinatewise needs roughly τ_N ≲ min_{j≤N}a_j, which fails, e.g., for
a_j² ∝ 1/(j log²(j+1)). Here the head ℓ²-cost of exact cancellation, about τ_N/r_N with r_N the inradius of the N-th
section, can blow up as in 6.3.
A reverse-order construction works for every finite horizon but needs compactness in X to pass to the limit, which is
exactly the Q4 difficulty.
Note that under reading B the ℓ²-closure K̄ is M-large (weak compactness), so reading B is a special case of "K̄ M-large ⟹
K large". A counterexample would also be a counterexample to Q4. Reading B's conclusion holds (with constant M) whenever
K is ℓ²-closed, e.g. by R4(b), so a counterexample would need a non-closed K, as for C(T) or U(𝕋).
**Verdict on reading B: UNABLE TO DECIDE.**

## 7. R6 — the normed reading of Q3 is trivially false

Let I be infinite, ψ orthonormal, X = span{ψ_j} (finite combinations) with ‖·‖_2.
(D_c) holds for every c < 1: choose N with ‖b1_{[1,N]}‖ ≥ c and f = Σ_{j≤N} b_jψ_j/‖b1_{[1,N]}‖. Then ‖f‖ = 1 and
Σ b_j|(f,ψ_j)| = ‖b1_{[1,N]}‖ ≥ c.
X is not large: every F ∈ X has only finitely many nonzero coefficients, while a_j > 0 for all j.
X is even finitely 1-large (F = Σ_J a_jψ_j), so it also refutes the normed reading of Q4. This is consistent with NOTE's
choice to read both questions for Banach X. (For finite I the counterexample disappears.) ∎

## 8. Discrepancies

- **D1 (R2).** Finitely C-large gives (D_c) for every c < 1/C, not necessarily c = 1/C. This is immaterial.
- **D2 (R2).** "L(K) ≤ φ(d(K))" yields a bound uniform on {d ≥ c} only after the scaling remark (Lemma 3.3). Projections
  P_J K need not be closed, so FD-Q3 is applied to cl P_J K, at a loss of a factor (1+ε).
- **D3 (R3).** "L = 1/d" holds only for unconditional bodies. For ellipsoids the true order is L ≍ d^{−2}: L ≤ d^{−2}, and
  L ≥ 0.90·d^{−2} in an explicit example. For L^p images the precise statement needs 2 ≤ p ≤ ∞ and a Bessel system;
  except for p = 2 it rests on Nazarov's theorem (cited, not reproved).
- **D4 (R4).** NOTE §§1–3 does not define "lattice norm". With my definition (solid coefficient body) the proof uses only
  completeness. Function lattices are covered only under the Fatou property.
- **D5 (R5).** The hypothesis is ambiguous. With sections by all finite intervals the claim is true with constant
  (1+ε)M < 8M. With initial segments only, I could not decide it, and Example 6.3 shows the initial-segment hypothesis
  does not imply interval-section largeness (exponential gap). "Finitely C-large" is a redundant hypothesis. The
  bounded-projection corollary is true with constant 2BC(1+ε).
- **D6 (R6).** Requires I infinite.

## 9. Numerics (evidence only; `/tmp/br/check.py`, seed 1)

- Lemma 4.3 / Proposition 4.4(ii): 300 random Bessel row families (m ≤ 10, brute force over signs). The witness always
  satisfied |v_i| ≥ a_i, and max |x|β² = 0.956 ≤ 1.
- Proposition 4.4(iii): λ_a·d² = 0.924, 0.906, 0.902, 0.901, 0.901 for m = 4, …, 64, against 2√2/π = 0.9003.
- Example 6.3, p = 4, 8, 12, 20: the (i) witnesses gave λ ≤ 2.240 (bound 2.255); the (ii) witnesses were valid with μ ≈ 9;
  the interval-section half-length matched r/(1+√2 r) (1.6·10^{−6} at p = 20).
