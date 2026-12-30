Curated by Paata Ivanisvili

# N132, Statements 1–4 (A5: two sets of characters with common pair sums): blind reconstruction, second reader

Started 30 December 2026, 12:45 Pacific time. Only source: `blind_inputs/n132_A5_blind_statements.md` (md5 f9053d87ee3c25582fc283b4f74d9c99).
File name: the name given in the task, `n132_A5_blind_reconstruction.md`, was already taken by a file of another author (written 00:55 Pacific time, before my run). I did not open it and did not overwrite it; this is why my report has the suffix `_2`.

## Verdict table (final, 30 December 2026, 12:54 Pacific time)

| Statement | Verdict | Level | Result |
|---|---|---|---|
| 1 (finite fields), (i)–(v) | PROVED | 1 | c(p) = (p−1)/2; r(d) ≤ (p+1)/2; exactly ‖α²−β²‖² = 2/n, so C(p) = 2 instead of 2p² |
| 2 (infinite sets in ℤ) | PROVED | 1 | free construction |
| 3 (popular differences) | REFUTED as stated (A = B, η < 1/4); PROVED if A∩B = ∅, or if only d ≠ 0 are counted | 1 | then even 1/2+o(1) instead of 1/2+2η+o(1), and 1/2 is best possible for η ≤ 1/2 |
| 4 (what ℤ gives) | PROVED | 1 | C = 40, linear in ε+1/n |

All proofs are elementary and complete; no theorem from the literature is quoted.
What was checked: a second reading line by line; small programs (not saved in this folder): Statement 1 by brute force for (p,D) with p = 3 (D ≤ 4), 5 (D ≤ 3), 7, 11 (D ≤ 2), 13 (D = 2); Statement 2: 170 steps of the construction; Statement 3: the extremal examples; Statement 4: each inequality in exact arithmetic on 12 examples. Not checked: whether the author meant A∩B = ∅ in Statement 3 (I have not seen any other file on this subject); novelty.

## Plan
- 1: representations of a rank-2 matrix M = UJUᵀ correspond to the finite orthogonal group of J; the rank ≤ 1 matrices are counted directly. This gives ‖α²−β²‖² exactly.
- 2: free construction: add pairs {x, s−x}, {x, x+d} with x very large, keeping one additional invariant (no 2a in B+B, no 2b in A+A).
- 3: the sets A_d are almost disjoint, a pair belongs to A_d × A_{−d}; then xy ≤ (x+y)²/4. The class d = 0 has to be excluded.
- 4: second moments: compare Σ r(d)²d² with Σ r(d)r(−d)d².

## Statement 1: PROVED, with C(p) = 2 (equality ‖α²−β²‖² = 2/n)
**Notation.** χ = quadratic character of 𝔽_p (χ(0) = 0), so χ(ν) = −1. "Representation" = ordered pair. For c ≠ 0 let J_c = diag(1,−c).

**1.1 (binary forms).** For c, m ≠ 0 the equation x²−cy² = m has p−χ(c) solutions in 𝔽_p². *Proof.* If c = e², it is (x−ey)(x+ey) = m: p−1 solutions. If c is a non-square, x²−cy² is the norm of x+y√c from 𝔽_{p²} to 𝔽_p, a surjective homomorphism of the multiplicative groups: (p²−1)/(p−1) = p+1 solutions. ∎

**1.2 (rank 2).** Let c ≠ 0 and let M ∈ V have rank 2. Then the number of D×2 matrices U with UJ_cUᵀ = M is 0 or 2(p−χ(c)).
*Proof.* Let U be one solution. It has rank 2, and its column space is that of M (rank M = 2 and col M ⊂ col U). For another solution U' the same holds, so U' = Uh with h ∈ GL_2(𝔽_p), and U(hJ_chᵀ)Uᵀ = UJ_cUᵀ. As U has a left inverse, this means hJ_chᵀ = J_c. For the rows (x,y), (z,w) of h this says x²−cy² = 1, xz−cyw = 0, z²−cw² = −c. By 1.1 there are p−χ(c) choices of (x,y); the second equation gives (z,w) = t(cy,x), and then z²−cw² = −ct²(x²−cy²) = −ct², so t = ±1. Total 2(p−χ(c)). ∎
The columns u, v of such a U are linearly independent, and the four matrices with columns ±u, ±v give the same pair (uuᵀ,vvᵀ). Since uuᵀ = u'u'ᵀ ≠ 0 only for u' = ±u [same column space, u' = su, s² = 1], the number of pairs (uuᵀ,vvᵀ) with uuᵀ−c·vvᵀ = M is
 (1) 0 or (p−χ(c))/2, for rank M = 2.
In particular #A = #B = (p^D−1)/2.

**(i)** uuᵀ = νwwᵀ, u, w ≠ 0, gives u = sw and s² = ν, impossible. So A∩B = ∅.

**(ii)** Let M ≠ 0, M = uuᵀ−vvᵀ. If rank M = 2, (1) with c = 1 gives at most (p−1)/2 representations. If rank M = 1, M = m·zzᵀ, then u, v are linearly dependent (otherwise rank M = 2), so uuᵀ = S·zzᵀ, vvᵀ = S'·zzᵀ with non-zero squares S, S' and S−S' = m; S determines S', so there are at most (p−1)/2 representations. Hence **c(p) = (p−1)/2**. Multiplication by ν is an automorphism of V with νA = B, so B has the same bound.
For p = 3: c(3) = 1, every M ≠ 0 has at most one representation. If a+a' = a''+a''' and a ≠ a'', then a−a'' = a'''−a' ≠ 0, so a = a''' and a'' = a'; if a = a'', then a' = a'''. So A and B are B_2-sets.
*Normalization of R(A).* −A = A for p ≡ 1 (mod 4), −A = B for p ≡ 3 (mod 4). For D ≥ 2 the number (p−1)/2 is attained (M = uuᵀ−vvᵀ, u, v independent). So in the normalization of the file R(A) = R(B) = (p−1)/4 for p ≡ 1 and (p−1)/2 for p ≡ 3 (mod 4).

**(iii)** d = 0 is not represented, by (i). If rank d = 2, (1) with c = ν gives r(d) ∈ {0,(p+1)/2}. If rank d = 1, d = m·zzᵀ, then as in (ii) a = S·zzᵀ, b = N·zzᵀ, S a non-zero square, S−N = m, so r(d) ≤ (p−1)/2. So r(d) ≤ (p+1)/2 for all d (attained for D ≥ 2).

**(iv)** Let U = (u,v), M = uuᵀ+vvᵀ = UUᵀ, of rank 2. (1) with c = −1: M has exactly (p−χ(−1))/2 representations a+a'. The representations M = νwwᵀ+νzzᵀ are those of ν⁻¹M = wwᵀ+zzᵀ, so by (1) their number is 0 or (p−χ(−1))/2. It is not 0: by 1.1 (c = −1) there are s, t with s²+t² = ν⁻¹; for h with the rows (s,t), (−t,s) we have hhᵀ = ν⁻¹·Id, so M = ν(Uh)(Uh)ᵀ. Both numbers are equal; since rank M = 2, the two summands are always different, so this holds for unordered representations as well.

**(v)** Let s_A(M) = #{(a,a') ∈ A² : a+a' = M}, s_B(M) similarly. Then α² = n⁻¹Σ_M s_A(M)e_M, β² = n⁻¹Σ_M s_B(M)e_M, so
 (2) ‖α²−β²‖² = n⁻²Σ_M(s_A(M)−s_B(M))².
Every M with s_A(M)+s_B(M) > 0 has rank ≤ 2.
 – *rank M = 2:* s_A(M) = s_B(M). If M = uuᵀ+vvᵀ, then u, v are independent and (iv) applies. If M = ν(wwᵀ+zzᵀ), then ν⁻¹M has rank 2 and is a sum of two elements of A; by (iv), ν⁻¹M = ν(xxᵀ+yyᵀ) for some x, y, so M = (νx)(νx)ᵀ+(νy)(νy)ᵀ ∈ A+A, and (iv) applies to M. Otherwise both numbers are 0.
 – *M = 0:* a+a' = 0 means a' = −a. −1 is a square iff −A = A, −B = B, and then s_A(0) = s_B(0) = n; otherwise −A = B, −B = A, and s_A(0) = s_B(0) = 0.
 – *rank M = 1:* M = m·zzᵀ, m ≠ 0. As in (ii) the summands are multiples of zzᵀ, so s_A(M) = #{(S,S') : S, S' non-zero squares, S+S' = m}. By 1.1, s²+t² = m has p−χ(−1) solutions; those with s = 0 are 1+χ(m) many, those with t = 0 as well (never both), and each pair (S,S') comes from 4 of the remaining solutions: s_A(M) = (p−χ(−1)−2−2χ(m))/4. For non-squares: s_B(M) = the same number for ν⁻¹m, i.e. (p−χ(−1)−2+2χ(m))/4. So s_A(M)−s_B(M) = −χ(m) = ±1.
The matrices of rank 1 are exactly the elements of A∪B (m = 1 or ν after scaling z), 2n in number. Hence, exactly,
 (3) **‖α²−β²‖² = 2n/n² = 2/n = 4/(p^D−1).**
So the claim holds with C(p) = 2 ≤ 2p². ‖α‖ = ‖β‖ = 1 is clear and α ⊥ β by (i); 2/n → 0 as D → ∞. ∎

## Statement 4: PROVED, with C = 40
**4.0 Set-up.** For n = 1 the sum is 0; let n ≥ 2. A common translation of A and B (by a real number) changes neither r(d) nor the relations a+a' = b+b' nor the hypotheses; so let A∪B ⊂ [−X,X] ⊂ ℝ. Put p = Σa, q = Σb, p_2 = Σa², q_2 = Σb². All pairs are ordered. In a B_2-set every d ≠ 0 has at most one representation as a difference (b−b' = c−c' ≠ 0 gives b+c' = c+b', so b = c, b' = c').
Ω = {(a,a') ∈ A² : a ≠ a', a+a' = b+b' for some b ≠ b' in B}, Ω_B = {(b,b') ∈ B² : b ≠ b', b+b' = a+a' for some a ≠ a' in A}. By the B_2-property {a,a'} ↔ {b,b'} is a bijection, so |Ω| = |Ω_B| =: (1−θ)n². At most n unordered pairs {a,a'}, a ≠ a', have a sum 2b. So |Ω| ≥ 2((1−ε)n(n−1)/2−n) ≥ (1−ε)n²−3n, that is
 (4) 0 ≤ θ ≤ ε+3/n.

**4.1 (moments).** Σ_{A²}(a+a')² = 2np_2+2p², Σ_{B²}(b+b')² = 2nq_2+2q², and Σ_Ω(a+a')² = Σ_{Ω_B}(b+b')². The remaining θn² pairs of A² contribute at most 4X² each, those of B² at least 0. So
 (5) n(p_2−q_2)+p²−q² ≤ 2θn²X².

**4.2 (the sum with r(d)r(−d)).** Σ_d r(d)r(−d)d² = Σ(a−b)² over all (a,b,a',b') with a+a' = b+b' (put d = a−b = −(a'−b')).
 – Those with (a,a') ∈ Ω: each (a,a') has the two orders (b,b'), (b',b), and
 (a−b)²+(a−b')² = 2a²−2a(a+a')+(a+a')²−2bb' = a²+a'²−2bb'.
 Since Σ_Ω(a²+a'²) ≤ 2np_2 and Σ_Ω2bb' = Σ_{Ω_B}2bb' = 2q²−Σ_{B²∖Ω_B}2bb' ≥ 2q²−2θn²X², they contribute at most 2np_2−2q²+2θn²X².
 – a = a', b ≠ b' (2a = b+b'): at most 2n quadruples, |a−b| = |b−b'|/2 ≤ X. a ≠ a', b = b': at most 2n, |a−b| = |a−a'|/2 ≤ X. a = a', b = b': then a = b, no contribution. Together ≤ 4nX².
So (6) Σ_d r(d)r(−d)d² ≤ 2np_2−2q²+2θn²X²+4nX².

**4.3 (r(d) and r(−d) are close).** Σ_d r(d)² = #{(a,b,a',b') : a−a' = b−b'}. For a = a' these are n² quadruples (b = b'); for each of the n(n−1) pairs a ≠ a' there is at most one (b,b'). So Σ_d r(d)² ≤ 2n². Each (a,a') ∈ Ω gives two quadruples with a+a' = b+b', so Σ_d r(d)r(−d) ≥ 2|Ω| = 2(1−θ)n². Hence
 Σ_d(r(d)−r(−d))² = 2Σ_d r(d)²−2Σ_d r(d)r(−d) ≤ 4θn².
As |d| ≤ 2X whenever r(d) or r(−d) is not 0:
 (7) Σ_d(r(d)−r(−d))²d² ≤ 16θn²X².

**4.4 (end).** Σ_d r(d)²d² = Σ_d r(d)r(−d)d²+½Σ_d(r(d)−r(−d))²d², and Σ_d r(d)d² = Σ_{a,b}(a−b)² = np_2+nq_2−2pq. By (6), (7), then 2pq−2q² = p²−q²−(p−q)², then (5) and (4):
 Σ_d r(d)(r(d)−1)d² ≤ 2np_2−2q²+2θn²X²+4nX²+8θn²X²−np_2−nq_2+2pq
  = [n(p_2−q_2)+p²−q²]−(p−q)²+10θn²X²+4nX²
  ≤ 12θn²X²+4nX² ≤ (12ε+40/n)n²X² ≤ **40(ε+1/n)n²X²**. ∎

*Remarks.* (i) The proof uses only that ℤ has a non-trivial homomorphism to ℝ. The same proof gives, for B_2-sets A, B in any abelian group G and any homomorphism φ: G → ℝ with φ(A∪B) in an interval of length 2X: Σ_d r(d)(r(d)−1)φ(d)² ≤ 40(ε+1/n)n²X². (Only φ(2a) = φ(2b) ⇒ φ(a) = φ(b) is needed in 4.2.) The groups of Statement 1 have no such φ ≠ 0; there Σ_d r(d)(r(d)−1) is of order n² with ε = 0 (p = 3).
(ii) The estimate is linear in ε. My first attempt was analytic (f = Σe_a, g = Σe_b, f²−g² small in L², so f ≈ ±g locally, then Hölder) and gave only (ε+1/n)^{1/2}; the algebraic identities avoid this loss.
(iii) Numerical test (exact arithmetic, 12 examples: A = B, independent random B_2-sets, sets A_1∪A_2 against (A_1−d)∪(A_2+d), sets with a common part): each of the inequalities (4)–(7) and the final one holds.

## Statement 3: REFUTED as stated (A = B); PROVED for A∩B = ∅, even with 1/2+o(1) instead of 1/2+2η+o(1)
**3.0 Counterexample to the literal statement.** The hypotheses do not exclude A = B. Let A = B = {4,4²,…,4ⁿ} ⊂ ℤ, a B_2-set (digits in base 4). For every pair a ≠ a' take b = a, b' = a'. Then a+a' = b+b' and a−b = 0, r(0) = n ≥ ηn. So all n(n−1)/2 pairs are counted, but for η < 1/4 the claimed bound is (1/2+2η+o(1))n²/2 with 1/2+2η < 1. For η ≥ 1/4 the statement is trivial.
**Two repairs, each sufficient:** (a) add the hypothesis A∩B = ∅ (the setting of two *disjoint* sets of characters; #(A∩B) ≤ 2n/3 is enough, see 3.4); or (b) count only the pairs for which one of the four differences is a popular d **≠ 0**; then no hypothesis on A∩B is needed. In the proof below r(0) = 0 is used only to exclude the class {0}, so it proves both versions, with the same bound.

**Statement 3' (proved).** Let A, B be disjoint B_2-sets [or: any B_2-sets, and only popular d ≠ 0 are counted] with n elements in an abelian group without elements of order 2, 0 < η < 1, n ≥ 9/(2η²). Then the number 𝒫 of the pairs of Statement 3 satisfies
 𝒫 ≤ ¼(n+8/η²)² = (1/2+o(1))·n²/2 (n → ∞, η fixed; o(1) depends only on n and η).

**3.1 (almost disjoint sets).** For d ≠ d': #(A_d∩A_{d'}) ≤ 1. Indeed a ∈ A_d∩A_{d'} gives (a−d)−(a−d') = d'−d ≠ 0 with a−d, a−d' ∈ B; B is a B_2-set, so a−d and hence a is determined. As #A_d = r(d), for ℓ different elements d_1,…,d_ℓ: n ≥ #∪A_{d_i} ≥ Σr(d_i)−ℓ(ℓ−1)/2, that is
 (8) Σ_{i≤ℓ}r(d_i) ≤ n+ℓ²/2.

**3.2 (number of popular d).** Let 𝒟 = {d : r(d) ≥ ηn}. Then #𝒟 ≤ 2/η. Otherwise take ℓ = ⌊2/η⌋+1 elements of 𝒟; 2/η < ℓ ≤ 3/η, and (8) gives 2n < ℓηn ≤ n+9/(2η²), a contradiction to n ≥ 9/(2η²).

**3.3 (count).** Let {a,a'} be one of the pairs, a+a' = b+b' ({b,b'} is unique). Put d_1 = a−b, d_3 = a−b'. Then a'−b' = −d_1, a'−b = −d_3. So a ∈ A_{d_1}, a' ∈ A_{−d_1} and a ∈ A_{d_3}, a' ∈ A_{−d_3}. Hence: if d is one of the four differences, then one of the elements a, a' is in A_d and the other one in A_{−d}. For a class {d,−d} with d ≠ −d there are therefore at most r(d)r(−d) such pairs.
Let 𝒦 be the set of all classes {d,−d}, d ∈ 𝒟. r(0) = #(A∩B) = 0, so 0 ∉ 𝒟 [in version (b): the class {0} is left out by definition], and d ≠ −d because there are no elements of order 2. So the 2#𝒦 ≤ 4/η elements ±d are pairwise different, and by (8) with ℓ = 2#𝒦
 𝒫 ≤ Σ_𝒦r(d)r(−d) ≤ ¼Σ_𝒦(r(d)+r(−d))² ≤ ¼(Σ_𝒦(r(d)+r(−d)))² ≤ ¼(n+8/η²)². ∎

**3.4 (what happens for A∩B ≠ ∅; sharpness).** Let #(A∩B) = tn. The class {0} contributes only pairs with a, a' ∈ A_0 = A∩B, at most (tn)²/2, and now ℓ ≤ 1+4/η ≤ 5/η in (8). The same proof gives
 𝒫 ≤ (tn)²/2+¼(n−tn+25/(2η²))² = (t²+(1−t)²/2+o(1))·n²/2,
where the term t² is absent if t < η. As t²+(1−t)²/2 = 1/2+t(3t−2)/2, the bound (1/2+o(1))n²/2 holds whenever #(A∩B) ≤ 2n/3, and the bound claimed in Statement 3 whenever 3t²−2t ≤ 4η.
*Example.* Let A = C∪A_1∪A_2 consist of n different powers 10^j, j ≥ 2, #C = tn, #A_1 = #A_2 = (1−t)n/2, and B = C∪(A_1−1)∪(A_2+1). B is a B_2-set: its elements are 10^j+e_j, |e_j| ≤ 1; if two sums are equal, then 10^i+10^j−10^k−10^l is a multiple of 100 of modulus ≤ 4, so it is 0 and {i,j} = {k,l}. Here A∩B = C, r(0) = tn, r(1), r(−1) ≥ (1−t)n/2, and all pairs inside C and all pairs in A_1×A_2 [a_1+a_2 = (a_1−1)+(a_2+1)] are counted if η ≤ min(t,(1−t)/2) (for t = 0: η ≤ 1/2). Their number is (t²+(1−t)²/2−o(1))n²/2. So 1/2 is the best constant for disjoint sets if η ≤ 1/2, and 3.4 is sharp for every such t. (A program confirmed these numbers for n = 80,…,160.)
If the group has elements of order 2, d = −d is possible and B = A+d has all pair sums of A; so that hypothesis is needed too.

## Statement 2: PROVED (free construction)
For S ⊂ ℤ let S+S = {s+s' : s, s' ∈ S} (s = s' allowed). A pair (A,B) of finite subsets of ℤ is called *good* if
 (H1) A and B are B_2-sets; (H2) 2a ∉ B+B for all a ∈ A and 2b ∉ A+A for all b ∈ B.
(H2) contains A∩B = ∅ (if c ∈ A∩B, then 2c ∈ B+B). Goodness is symmetric in A and B.

**2.1 Lemma.** Let (A,B) be good, L ≥ 1, A∪B ⊂ [−L,L], x = 10L. Then the following pairs are good:
 (S) (A, B∪{x,s−x}), if s = a+a', a ≠ a' in A, and s ∉ B+B;
 (D) (A, B∪{x,x+d}), if d = a−a', a ≠ a' in A, and d ∉ B−B;
 (N) (A, B∪{x}).
*Proof.* Let B' be the new second set. *B' is a B_2-set*: we show that different unordered pairs from B' have different sums. Note |s|, |d| ≤ 2L.
 (S): the sums are of the types: old+old ∈ [−2L,2L]; x+b ∈ [9L,11L]; 2x = 20L; (s−x)+b ∈ [−13L,−7L]; 2(s−x) ∈ [−24L,−16L]; x+(s−x) = s ∈ [−2L,2L]. The five ranges are disjoint. Inside a type the sums are different (B is a B_2-set; b is determined by x+b and by (s−x)+b), and s is not a sum old+old, because s ∉ B+B.
 (D): old+old ∈ [−2L,2L]; x+b, (x+d)+b ∈ [7L,13L]; 2x, 2x+d, 2x+2d ∈ [16L,24L]. The ranges are disjoint. x+b = (x+d)+b' would give d = b−b' ∈ B−B; 2x, 2x+d, 2x+2d are different since d ≠ 0.
 (N): old+old, x+b ∈ [9L,11L], 2x = 20L.
*(H2)*: the doubles of the new elements have modulus ≥ 16L, but A+A ⊂ [−2L,2L]; for the old b nothing changes. Let a_0 ∈ A; 2a_0 ∈ [−2L,2L] is not in B+B. In (D) and (N) all new sums are > 2L. In (S) the only new sum in [−2L,2L] is s = a+a' with a ≠ a', and 2a_0 = a+a' is impossible, because A is a B_2-set. So 2a_0 ∉ B'+B'. ∎
By symmetry the same holds with the roles of A and B exchanged.

**2.2 Construction.** Start with the good pair A_0 = {0,1}, B_0 = ∅. Let (A_j,B_j) be good. *Round j:* go through the finitely many unordered pairs {u,u'}, u ≠ u', of A_j and of B_j, one after another. For a pair of A_j, with the current good pair (A,B) ⊃ (A_j,B_j): if u+u' ∉ B+B, make step (S); then, if u−u' ∉ B−B, make step (D). For a pair of B_j do the same with exchanged roles. At the end make step (N) once for each of the two sets. The result is (A_{j+1},B_{j+1}), a good pair by 2.1, with A_j ⊂ A_{j+1}, B_j ⊂ B_{j+1}.
After round j, for u ≠ u' in A_j: u+u' ∈ B_{j+1}+B_{j+1}, say u+u' = b+b'. Here b ≠ b', since u+u' = 2b would contradict (H2). And u−u' ∈ B_{j+1}−B_{j+1}, so u'−u as well. The same with A and B exchanged.

**2.3 End.** A = ∪A_j, B = ∪B_j. Both are infinite by the steps (N). They are disjoint B_2-sets, because a violation would involve at most four elements and so would be visible in some (A_j,B_j). For a ≠ a' in A there is a j with a, a' ∈ A_j, so a+a' = b+b' with b ≠ b' in B and a−a' = b''−b''' with b'', b''' ∈ B; for a = a' the difference is 0 = b−b. The same holds with A and B exchanged. ∎

*Remark.* The program check (2 complete rounds, sizes 40 and 14, and a part of the third, 170 steps) confirmed (H1) and (H2) after every step. Statement 2 does not contradict Statement 4: the latter is about finite sets A, B of equal size with a share ≥ 1−ε, and nothing of this kind is claimed here for finite pieces of A and B.
